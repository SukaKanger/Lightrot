#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VN3 20:9 原生 SD 扩图（侧板 inpaint + 接缝分层重绘，8GB 显存安全）。

流程（中心 1920px 始终回贴原图，只生成左右各 240px）：
  Stage 1  左右各一条 512x1024 侧板 inpaint：原图边缘 RETAIN px 作为锁定上下文带，
           其余区域由本地 SD WebUI (GhostMix_V2.0) 原生补画；生成侧缩到 240x1080 贴回。
  Stage 2  分层重绘收口：以接缝两侧 240px 条（原图侧 120px 锁定、生成侧 120px 重绘）
           再做一次低 denoise inpaint，对齐接缝处的透视/光照/材质，消除色偏与涂抹带。

禁止手段：镜像翻转、拉伸填充、整边高斯虚化、aicolor 边缘晕开。最终接缝仅做 RAMP px
线性列混合，不糊整条边。

可调参数集中在下方 CONFIG 区；不改 game/ 内代码与已引用正式背景。
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import time
from pathlib import Path

import requests
from PIL import Image, ImageFilter

ROOT = Path(r"L:\AI\FurryVN\VN3_光蚀之处")
API = "http://127.0.0.1:7861"

# ----------------------------- CONFIG（可调参数） -----------------------------
FINAL_W, FINAL_H = 2400, 1080
ORIG_W = 1920
SIDE = 240
PANEL_W, PANEL_H = 512, 1024

RETAIN = 192          # Stage1 锁定上下文带：从原图边缘保留多少 px 给模型参考
RAMP = 18             # 最终接缝线性混合宽度（px），只融接缝，不糊整条边
MASK_BLUR1 = 14       # Stage1 SD mask 羽化
MASK_BLUR2 = 16       # Stage2 分层重绘 mask 羽化

STAGE1_STEPS = 26
STAGE1_DENOISE = 0.75
REFINE_STEPS = 20
REFINE_DENOISE = 0.45
CFG = 7.0
SAMPLER = "DPM++ 2M Karras"

NEG = (
    "people, person, human, hands, text, watermark, logo, "
    "corrugated metal fence, tarp, hoarding, plywood wall, wooden panel, "
    "vent grille, air conditioner, bright daylight outdoor, "
    "blurry, lowres, cropped, border, frame, duplicate, mirror, "
    "motion smear, stretched texture, hard vertical seam"
)

JOBS = [
    {
        "name": "gate_day",
        "src": ROOT / "game/images/bg/gate_day.png",
        "prompt": (
            "anime visual novel background, school front entrance gate, red brick gate "
            "pillars, black iron bar fence, rusty metal gate, dense green trees behind, "
            "overcast pale grey sky, concrete sidewalk and grass verge, flat overcast "
            "daylight, soft even lighting, consistent perspective, detailed anime "
            "background art, no people, no text, no signage"
        ),
    },
    {
        "name": "classroom_day",
        "src": ROOT / "game/images/bg/classroom_day.png",
        "prompt": (
            "anime visual novel background, empty old high school classroom, worn green "
            "painted walls, rows of wooden school desks and chairs, pale daylight from "
            "side windows, dusty floor, soft indoor daylight, consistent perspective, "
            "detailed anime background art, no people, no text"
        ),
    },
    {
        "name": "corridor_night",
        "src": ROOT / "game/images/bg/corridor_night.png",
        "prompt": (
            "anime visual novel background, empty school corridor at night, cream upper "
            "walls and green lower wall panels, brown lockers and classroom doors, "
            "handrail along the wall, polished linoleum floor reflecting fluorescent "
            "ceiling lights, dim warm lighting, one-point perspective down the hallway, "
            "detailed anime background art, no people, no text"
        ),
    },
]
# -----------------------------------------------------------------------------


def b64(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


def decode(s: str) -> Image.Image:
    return Image.open(io.BytesIO(base64.b64decode(s.split(",", 1)[-1]))).convert("RGB")


def call(canvas: Image.Image, mask: Image.Image, prompt: str,
         steps: int, denoise: float, mask_blur: int) -> Image.Image:
    payload = {
        "init_images": [b64(canvas)],
        "mask": b64(mask),
        "prompt": prompt,
        "negative_prompt": NEG,
        "steps": steps,
        "cfg_scale": CFG,
        "denoising_strength": denoise,
        "width": PANEL_W,
        "height": PANEL_H,
        "sampler_name": SAMPLER,
        "resize_mode": 0,
        "mask_blur": mask_blur,
        "inpaint_full_res": False,
        "inpainting_mask_invert": False,
        "inpainting_fill": 1,
        "batch_size": 1,
        "n_iter": 1,
    }
    r = requests.post(f"{API}/sdapi/v1/img2img", json=payload, timeout=600)
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    imgs = r.json().get("images") or []
    if not imgs:
        raise RuntimeError("no image")
    return decode(imgs[0])


def _edge_seed(base: Image.Image, side: str, width: int) -> Image.Image:
    """用边缘 16px 的平均列做种子延展（非单列拉伸、非镜像），避免竖条纹偏置。"""
    if side == "left":
        edge = base.crop((0, 0, 16, PANEL_H)).resize((1, PANEL_H), Image.LANCZOS)
    else:
        edge = base.crop((1904, 0, 1920, PANEL_H)).resize((1, PANEL_H), Image.LANCZOS)
    return edge.resize((width, PANEL_H), Image.LANCZOS)


def stage1(src: Image.Image, side: str, prompt: str) -> Image.Image:
    base = src.resize((ORIG_W, PANEL_H), Image.LANCZOS)
    canvas = Image.new("RGB", (PANEL_W, PANEL_H))
    mask = Image.new("L", (PANEL_W, PANEL_H), 255)
    gen_w = PANEL_W - RETAIN
    if side == "left":
        strip = base.crop((0, 0, RETAIN, PANEL_H))
        canvas.paste(strip, (PANEL_W - RETAIN, 0))
        canvas.paste(_edge_seed(base, side, gen_w), (0, 0))
        mask.paste(0, (PANEL_W - RETAIN, 0, PANEL_W, PANEL_H))
    else:
        strip = base.crop((ORIG_W - RETAIN, 0, ORIG_W, PANEL_H))
        canvas.paste(strip, (0, 0))
        canvas.paste(_edge_seed(base, side, gen_w), (RETAIN, 0))
        mask.paste(0, (0, 0, RETAIN, PANEL_H))
    mask = mask.filter(ImageFilter.GaussianBlur(MASK_BLUR1))
    out = call(canvas, mask, prompt, STAGE1_STEPS, STAGE1_DENOISE, MASK_BLUR1)
    if side == "left":
        gen = out.crop((0, 0, gen_w, PANEL_H))
    else:
        gen = out.crop((RETAIN, 0, PANEL_W, PANEL_H))
    return gen.resize((SIDE, FINAL_H), Image.LANCZOS)


def refine(composite: Image.Image, side: str, prompt: str) -> None:
    """分层重绘接缝两侧条；原图侧半幅锁定，生成侧低 denoise 重绘对齐。"""
    seam = SIDE if side == "left" else FINAL_W - SIDE
    a, b = seam - 120, seam + 120
    crop = composite.crop((a, 0, b, FINAL_H))
    panel_in = crop.resize((PANEL_W, PANEL_H), Image.LANCZOS)
    lock = PANEL_W // 2
    mask = Image.new("L", (PANEL_W, PANEL_H), 255)
    if side == "left":
        mask.paste(0, (lock, 0, PANEL_W, PANEL_H))   # 右半幅 = 原图上下文
    else:
        mask.paste(0, (0, 0, lock, PANEL_W))         # 左半幅 = 原图上下文
    mask = mask.filter(ImageFilter.GaussianBlur(MASK_BLUR2))
    panel_out = call(panel_in, mask, prompt, REFINE_STEPS, REFINE_DENOISE, MASK_BLUR2)
    back = panel_out.resize((b - a, FINAL_H), Image.LANCZOS)

    for x in range(b - a):
        abs_x = a + x
        if side == "left":
            if abs_x >= seam:
                continue  # 不碰原图中心
            if abs_x < seam - RAMP:
                composite.paste(back.crop((x, 0, x + 1, FINAL_H)), (abs_x, 0))
            else:
                alpha = (abs_x - (seam - RAMP)) / RAMP
                col = Image.blend(
                    composite.crop((abs_x, 0, abs_x + 1, FINAL_H)),
                    back.crop((x, 0, x + 1, FINAL_H)), alpha)
                composite.paste(col, (abs_x, 0))
        else:
            if abs_x <= seam:
                continue
            if abs_x > seam + RAMP:
                composite.paste(back.crop((x, 0, x + 1, FINAL_H)), (abs_x, 0))
            else:
                alpha = 1 - (abs_x - seam) / RAMP
                col = Image.blend(
                    back.crop((x, 0, x + 1, FINAL_H)),
                    composite.crop((abs_x, 0, abs_x + 1, FINAL_H)), alpha)
                composite.paste(col, (abs_x, 0))


def run(job: dict, outdir: Path) -> Path:
    src = Image.open(job["src"]).convert("RGB")
    t0 = time.time()

    left = stage1(src, "left", job["prompt"])
    right = stage1(src, "right", job["prompt"])

    out = Image.new("RGB", (FINAL_W, FINAL_H))
    out.paste(left, (0, 0))
    out.paste(src.resize((ORIG_W, FINAL_H), Image.LANCZOS), (SIDE, 0))
    out.paste(right, (FINAL_W - SIDE, 0))

    refine(out, "left", job["prompt"])
    refine(out, "right", job["prompt"])

    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{job['name']}_20x9_sd.png"
    out.save(path, optimize=True)
    meta = {
        "name": job["name"],
        "width": FINAL_W,
        "height": FINAL_H,
        "method": "native_sd_side_panels_512x1024 + two-pass seam refine",
        "model": "GhostMix_V2.0.safetensors",
        "api": API,
        "sampler": SAMPLER,
        "stage1": {"steps": STAGE1_STEPS, "denoise": STAGE1_DENOISE, "mask_blur": MASK_BLUR1},
        "refine": {"steps": REFINE_STEPS, "denoise": REFINE_DENOISE, "mask_blur": MASK_BLUR2},
        "overlap_retain_px": RETAIN,
        "seam_ramp_px": RAMP,
        "cfg": CFG,
        "prompt": job["prompt"],
        "negative_prompt": NEG,
        "elapsed_s": round(time.time() - t0, 1),
    }
    (outdir / f"{job['name']}_20x9_sd.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "qa/20x9_sd_final_20261126"))
    ap.add_argument("--one", default="")
    args = ap.parse_args()
    outdir = Path(args.out)
    for job in [j for j in JOBS if not args.one or j["name"] == args.one]:
        try:
            print(f"[ok] {run(job, outdir)}", flush=True)
        except Exception as e:
            print(f"[fail] {job['name']}: {e}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
