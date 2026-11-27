#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""VN3 20:9 原生 SD 扩图（本地 WebUI API，非镜像/非边缘虚化）。

输入 1920x1080 原图，输出 2400x1080：左右各扩 240px。
- 优先直接让 SD 在 2400x1080 画布上 inpaint（原生扩图）。
- 若显存不足，自动退回 1600x720 原生生成，再把两侧条带放大到 240px；
  中心 1920px 始终回贴原图，不损失原画细节。
"""
from __future__ import annotations

import argparse
import base64
import io
import json
import os
import sys
import time
from pathlib import Path

import requests
from PIL import Image, ImageFilter

ROOT = Path(r"L:\AI\FurryVN\VN3_光蚀之处")
API = "http://127.0.0.1:7861"

JOBS = [
    {
        "name": "gate_day",
        "src": ROOT / "game/images/bg/gate_day.png",
        "prompt": "anime visual novel background, school front gate, red brick pillars, rusty iron gate, green trees, overcast daylight sky, detailed, no people, no text",
    },
    {
        "name": "classroom_day",
        "src": ROOT / "game/images/bg/classroom_day.png",
        "prompt": "anime visual novel background, empty high school classroom, rows of desks and chairs, windows with daylight, detailed, no people, no text",
    },
    {
        "name": "corridor_night",
        "src": ROOT / "game/images/bg/corridor_night.png",
        "prompt": "anime visual novel background, empty school corridor at night, dim fluorescent ceiling lights, lockers and classroom doors, detailed, no people, no text",
    },
]

NEG = "people, person, human, hands, text, watermark, logo, blurry, lowres, cropped, border, frame, duplicate, mirror"


def b64(im: Image.Image) -> str:
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


def decode(s: str) -> Image.Image:
    return Image.open(io.BytesIO(base64.b64decode(s.split(",", 1)[-1]))).convert("RGB")


def build_canvas(src: Image.Image, width: int) -> tuple[Image.Image, Image.Image]:
    """原图居中，左右用边缘列延展作为 init；mask 白色为待生成区域。"""
    h = 1080
    if width == 2400:
        orig_w = 1920
        canvas = Image.new("RGB", (width, h), (24, 24, 24))
        canvas.paste(src.resize((orig_w, h), Image.LANCZOS), (240, 0))
        left = src.crop((0, 0, 8, src.height)).resize((240, h), Image.LANCZOS)
        right = src.crop((src.width - 8, 0, src.width, src.height)).resize((240, h), Image.LANCZOS)
        canvas.paste(left, (0, 0))
        canvas.paste(right, (2160, 0))
    else:
        # fallback: 1280x576, center 1024, sides 128
        orig_w = 1024
        canvas = Image.new("RGB", (width, 576), (24, 24, 24))
        mid = src.resize((orig_w, 576), Image.LANCZOS)
        canvas.paste(mid, (128, 0))
        left = src.crop((0, 0, 8, src.height)).resize((128, 576), Image.LANCZOS)
        right = src.crop((src.width - 8, 0, src.width, src.height)).resize((128, 576), Image.LANCZOS)
        canvas.paste(left, (0, 0))
        canvas.paste(right, (1152, 0))

    mask = Image.new("L", (width, canvas.height), 255)
    side = (width - orig_w) // 2
    mask.paste(0, (side, 0, side + orig_w, canvas.height))
    mask = mask.filter(ImageFilter.GaussianBlur(10))
    return canvas, mask


def call_img2img(canvas: Image.Image, mask: Image.Image, prompt: str, width: int, height: int) -> Image.Image:
    payload = {
        "init_images": [b64(canvas)],
        "mask": b64(mask),
        "prompt": prompt,
        "negative_prompt": NEG,
        "steps": 28,
        "cfg_scale": 7.0,
        "denoising_strength": 0.72,
        "width": width,
        "height": height,
        "sampler_name": "DPM++ 2M Karras",
        "resize_mode": 0,
        "mask_blur": 12,
        "inpaint_full_res": False,
        "inpainting_mask_invert": False,
        "inpainting_fill": 1,
        "batch_size": 1,
        "n_iter": 1,
    }
    r = requests.post(f"{API}/sdapi/v1/img2img", json=payload, timeout=600)
    if r.status_code != 200:
        raise RuntimeError(f"img2img HTTP {r.status_code}: {r.text[:300]}")
    data = r.json()
    imgs = data.get("images") or []
    if not imgs:
        raise RuntimeError("img2img returned no image")
    return decode(imgs[0])


def compose(final: Image.Image, src: Image.Image, generated_width: int) -> Image.Image:
    """回贴原图中心；两侧条带从 SD 输出映射到目标 240px，边缘微羽化。"""
    target = Image.new("RGB", (2400, 1080))
    if generated_width == 2400:
        side_src = 240
        center = final.crop((240, 0, 2160, 1080))
        left = final.crop((0, 0, 240, 1080))
        right = final.crop((2160, 0, 2400, 1080))
    else:
        side_src = 128
        center = final.crop((128, 0, 1152, 576)).resize((1920, 1080), Image.LANCZOS)
        left = final.crop((0, 0, 128, 576)).resize((240, 1080), Image.LANCZOS)
        right = final.crop((1152, 0, 1280, 576)).resize((240, 1080), Image.LANCZOS)

    # 中心一律用原图，避免 SD 重绘损失原画。
    orig = src.resize((1920, 1080), Image.LANCZOS)
    target.paste(orig, (240, 0))
    target.paste(left, (0, 0))
    target.paste(right, (2160, 0))

    # 24px 羽化，只融接缝，不模糊整条边。
    feather = 24
    for x0, x1, side in ((240 - feather, 240, "left"), (2160, 2160 + feather, "right")):
        strip_orig = target.crop((x0, 0, x1, 1080))
        # 用相邻 1px 的颜色做线性渐变即可，避免重绘原图。
        if side == "left":
            edge = target.crop((x1 - 1, 0, x1, 1080)).resize((1, 1080), Image.LANCZOS)
            grad = Image.new("RGB", (feather, 1080))
            for x in range(feather):
                a = int(255 * (x / max(1, feather - 1)))
                col = Image.blend(strip_orig.crop((x, 0, x + 1, 1080)), edge, a / 255.0)
                grad.paste(col, (x, 0))
            target.paste(grad, (x0, 0))
        else:
            edge = target.crop((x0, 0, x0 + 1, 1080)).resize((1, 1080), Image.LANCZOS)
            grad = Image.new("RGB", (feather, 1080))
            for x in range(feather):
                a = int(255 * (1 - x / max(1, feather - 1)))
                col = Image.blend(edge, strip_orig.crop((x, 0, x + 1, 1080)), a / 255.0)
                grad.paste(col, (x, 0))
            target.paste(grad, (x0, 0))
    return target


def run(job: dict, outdir: Path, width: int = 2400) -> Path:
    src = Image.open(job["src"]).convert("RGB")
    height = 1080 if width == 2400 else 576
    canvas, mask = build_canvas(src, width)
    t0 = time.time()
    final = call_img2img(canvas, mask, job["prompt"], width, height)
    if final.size != (width, height):
        final = final.resize((width, height), Image.LANCZOS)
    out = compose(final, src, width)
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{job['name']}_20x9_sd.png"
    out.save(path, optimize=True)
    meta = {
        "name": job["name"],
        "width": out.width,
        "height": out.height,
        "generated_width": width,
        "elapsed_s": round(time.time() - t0, 1),
        "prompt": job["prompt"],
    }
    (outdir / f"{job['name']}_20x9_sd.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "qa/20x9_sd_preview_20261126"))
    ap.add_argument("--width", type=int, default=2400, choices=[1280, 1600, 2400])
    ap.add_argument("--one", default="")
    args = ap.parse_args()
    outdir = Path(args.out)
    jobs = [j for j in JOBS if not args.one or j["name"] == args.one]
    for job in jobs:
        try:
            p = run(job, outdir, args.width)
            print(f"[ok] {p}")
        except Exception as e:
            print(f"[fail] {job['name']}: {e}")
            if args.width == 2400:
                try:
                    p = run(job, outdir, 1600)
                    print(f"[ok-fallback] {p}")
                except Exception as e2:
                    print(f"[fail-fallback] {job['name']}: {e2}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
