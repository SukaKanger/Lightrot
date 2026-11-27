#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》背景批量生成
------------------------------------------------------------
底模：Scene_LandscapeRealisticPro_5p1.safetensors（SD1.5 场景专项）
VAE：SD1.5\\vaeFtMse840000Ema_v10.safetensors
输出：L:\\AI\\FurryVN\\VN3_光蚀之处\\assets\\bg_gen_20261124\\<slot>.png
尺寸：1280x720 基础 -> 1.5x hires -> 1920x1080 PNG

用法：
  python vn3_bg_batch.py --only station_day
  python vn3_bg_batch.py --all
  python vn3_bg_batch.py --all --force
"""
import argparse
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HOST = "http://127.0.0.1:8188"
CKPT = "Scene_LandscapeRealisticPro_5p1.safetensors"
VAE = r"SD1.5\vaeFtMse840000Ema_v10.safetensors"
COMFY_OUT = Path(r"E:\ComfyUI\ComfyUI\output")
OUT_DIR = Path(r"L:\AI\FurryVN\VN3_光蚀之处\assets\bg_gen_20261124")
JOBS = Path(__file__).with_name("vn3_bg_jobs.json")

BASE = (
    "masterpiece, best quality, ultra detailed, realistic photograph, documentary photography, "
    "cinematic 35mm photo, natural lens, sharp focus, fine texture, visual novel background, "
    "old northern Chinese small town, aged surfaces, faded paint, scuffed floors, "
    "muted green-grey and warm amber palette, mixed tungsten and soft daylight, natural color grading, "
    "subtle film grain, volumetric light, atmospheric dust, wide angle, eye-level, 16:9 composition, "
    "clean lower third, no people, no characters, environment only"
)
NEG = (
    "(people:1.6), (human:1.6), (character:1.6), (animal:1.4), (face:1.4), "
    "(grayscale:1.6), (black and white:1.6), (monochrome:1.6), "
    "(vivid cyan:1.5), (neon:1.5), (clean new building:1.5), (glossy floor:1.4), "
    "text, letters, watermark, signature, logo, ui, frame, border, "
    "lowres, blurry, soft focus, smeared, low detail, painting, watercolor, oil painting, "
    "impressionism, abstract, oversaturated, hdr, plastic, dollhouse, "
    "cartoon, anime, illustration, 3d render, cgi, distorted perspective, warped architecture, "
    "duplicate furniture, paifang, archway, temple, palace, shrine, tourist gate, "
    "garage, warehouse, shed, barn, hangar, storefront, workshop, roof over gate, "
    "futuristic, fantasy, sci-fi"
)


def post(path, payload):
    req = urllib.request.Request(
        HOST + path,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    return json.load(urllib.request.urlopen(req, timeout=60))


def get(path):
    return json.load(urllib.request.urlopen(HOST + path, timeout=60))


def build(job, model, vae, width, height, hires_scale, steps, cfg, hires_steps, hires_denoise, upscale_method, decode_mode, no_hires=False, image_upscale=False, upscale_model="4x-UltraSharp.pth", image_width=1920, image_height=1080):
    seed = int(job["seed"])
    graph = {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": model}},
        "2": {"class_type": "VAELoader", "inputs": {"vae_name": vae}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": job["desc"] + ", " + BASE}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["1", 1], "text": NEG}},
        "7": {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "seed": seed, "steps": steps, "cfg": cfg,
            "sampler_name": "dpmpp_2m", "scheduler": "karras",
            "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["7", 0],
            "denoise": 1.0,
        }},
    }
    if not no_hires:
        graph["11"] = {"class_type": "LatentUpscaleBy", "inputs": {
            "samples": ["8", 0], "upscale_method": upscale_method, "scale_by": hires_scale,
        }}
        graph["12"] = {"class_type": "KSampler", "inputs": {
            "model": ["1", 0], "seed": seed + 1, "steps": hires_steps, "cfg": cfg,
            "sampler_name": "dpmpp_2m", "scheduler": "karras",
            "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["11", 0],
            "denoise": hires_denoise,
        }}
        src = ["12", 0]
    else:
        src = ["8", 0]
    if decode_mode == "full":
        graph["13"] = {"class_type": "VAEDecode", "inputs": {"samples": src, "vae": ["2", 0]}}
    else:
        graph["13"] = {"class_type": "VAEDecodeTiled", "inputs": {
            "samples": src, "vae": ["2", 0],
            "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8,
        }}
    out_src = ["13", 0]
    if image_upscale:
        graph["15"] = {"class_type": "UpscaleModelLoader", "inputs": {"model_name": upscale_model}}
        graph["16"] = {"class_type": "ImageUpscaleWithModel", "inputs": {"upscale_model": ["15", 0], "image": ["13", 0]}}
        graph["18"] = {"class_type": "ImageCrop", "inputs": {
            "image": ["16", 0], "width": width * 4 - 64, "height": height * 4 - 64, "x": 32, "y": 32,
        }}
        graph["17"] = {"class_type": "ImageScale", "inputs": {
            "image": ["18", 0], "upscale_method": "lanczos",
            "width": image_width, "height": image_height, "crop": "disabled",
        }}
        graph["19"] = {"class_type": "ImageCrop", "inputs": {
            "image": ["17", 0], "width": image_width - 64, "height": image_height - 64, "x": 32, "y": 32,
        }}
        graph["20"] = {"class_type": "ImageScale", "inputs": {
            "image": ["19", 0], "upscale_method": "lanczos",
            "width": image_width, "height": image_height, "crop": "disabled",
        }}
        out_src = ["20", 0]
    graph["14"] = {"class_type": "SaveImage", "inputs": {
        "images": out_src, "filename_prefix": "vn3bg_" + job["slot"],
    }}
    return graph


def copy_result(job, prompt_id):
    hist = get("/history/" + prompt_id)
    entry = hist.get(prompt_id)
    if not entry:
        return None
    status = entry.get("status", {})
    if status.get("status_str") == "error":
        print("ERROR " + job["slot"], flush=True)
        return None
    images = []
    for node in entry.get("outputs", {}).values():
        images.extend(node.get("images", []))
    if not images:
        print("NO_IMAGE " + job["slot"], flush=True)
    for item in images:
        src = COMFY_OUT / item.get("subfolder", "") / item["filename"]
        if not src.exists():
            print("MISSING_SRC " + str(src), flush=True)
            continue
        dst = OUT_DIR / (job["slot"] + ".png")
        shutil.copy2(src, dst)
        try:
            from PIL import Image
            with Image.open(dst) as im:
                size = im.size
        except Exception:
            size = None
        print("OK %s -> %s %s" % (job["slot"], dst, size), flush=True)
        return {"slot": job["slot"], "path": str(dst), "size": size, "seed": job["seed"], "prompt_id": prompt_id}
    return None


def wait_collect(jobs, pids, timeout=3600):
    made = []
    started = time.time()
    pending = {p: j for p, j in pids.items()}
    while pending and time.time() - started < timeout:
        for pid, job in list(pending.items()):
            try:
                hist = get("/history/" + pid)
            except urllib.error.HTTPError:
                continue
            entry = hist.get(pid)
            if not entry:
                continue
            st = entry.get("status", {})
            if st.get("completed"):
                item = copy_result(job, pid)
                if item:
                    made.append(item)
                pending.pop(pid, None)
            elif st.get("status_str") == "error":
                print("ERROR " + job["slot"], flush=True)
                pending.pop(pid, None)
        if pending:
            time.sleep(5)
    if pending:
        print("TIMEOUT remaining=" + ",".join(j["slot"] for j in pending.values()), flush=True)
    return made


def main():
    global OUT_DIR
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="single slot")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--model", default=CKPT)
    ap.add_argument("--vae", default=VAE)
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    ap.add_argument("--hires-scale", type=float, default=1.5)
    ap.add_argument("--steps", type=int, default=30)
    ap.add_argument("--cfg", type=float, default=7.0)
    ap.add_argument("--hires-steps", type=int, default=14)
    ap.add_argument("--hires-denoise", type=float, default=0.38)
    ap.add_argument("--upscale-method", default="nearest-exact")
    ap.add_argument("--decode-mode", choices=["tiled", "full"], default="tiled")
    ap.add_argument("--no-hires", action="store_true")
    ap.add_argument("--image-upscale", action="store_true")
    ap.add_argument("--upscale-model", default="4x-UltraSharp.pth")
    ap.add_argument("--image-width", type=int, default=1920)
    ap.add_argument("--image-height", type=int, default=1080)
    ap.add_argument("--out-dir", default=str(OUT_DIR))
    args = ap.parse_args()
    OUT_DIR = Path(args.out_dir)

    if not (args.only or args.all):
        ap.error("use --only <slot> or --all")

    all_jobs = json.loads(JOBS.read_text(encoding="utf-8"))
    if args.only:
        selected = [j for j in all_jobs if j["slot"] == args.only]
        if not selected:
            raise SystemExit("unknown slot: " + args.only)
    else:
        selected = all_jobs

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    todo = []
    for j in selected:
        dst = OUT_DIR / (j["slot"] + ".png")
        if dst.exists() and not args.force:
            print("SKIP " + j["slot"], flush=True)
            continue
        todo.append(j)

    print("TODO=%d TOTAL=%d" % (len(todo), len(selected)), flush=True)
    pids = {}
    for j in todo:
        print("QUEUE " + j["slot"], flush=True)
        graph = build(
            j, args.model, args.vae, args.width, args.height, args.hires_scale,
            args.steps, args.cfg, args.hires_steps, args.hires_denoise,
            args.upscale_method, args.decode_mode, args.no_hires,
            args.image_upscale, args.upscale_model, args.image_width, args.image_height,
        )
        res = post("/prompt", {"prompt": graph, "client_id": "vn3-bg-batch"})
        pids[res["prompt_id"]] = j

    made = wait_collect(todo, pids)
    manifest_path = OUT_DIR / "manifest.json"
    old = []
    if manifest_path.exists():
        try:
            old = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception:
            old = []
    merged = {x["slot"]: x for x in old if isinstance(x, dict) and "slot" in x}
    for x in made:
        merged[x["slot"]] = x
    manifest_path.write_text(json.dumps(list(merged.values()), ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE made=%d manifest=%s" % (len(made), manifest_path), flush=True)


if __name__ == "__main__":
    main()
