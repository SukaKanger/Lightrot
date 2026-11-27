#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》验收逐屏像素比对工具（工装组件）

口径（契约第 7 节）：
- 基准目录 = docs/screens/accept_20261122（验收视觉基准，禁止覆盖/移动/改名）
- 候选目录 = 本轮 renpy test vn3cap 落图目录
- 按文件名逐屏配对；尺寸不一致时候选等比缩放到基准尺寸（LANCZOS）
- 指标：
    mean_abs        三通道绝对差的均值（0-255）
    max_diff        单通道最大差（0-255）
    diff_pixel_ratio 任一通道差 > threshold 的像素占比
    consistency_pct 100 * (1 - diff_pixel_ratio)
- 产物：并排拼图（基准 | 候选）、差异热图；汇总 JSON 供验收报告引用。

仅依赖 Pillow + numpy，不读写基准目录。
"""

import argparse
import datetime
import json
import os
import sys

import numpy as np
from PIL import Image

DEFAULT_THRESHOLD = 8
GUTTER = 8  # 并排拼图中间留缝（像素）


def load_rgb(path):
    im = Image.open(path)
    if im.mode != "RGB":
        im = im.convert("RGB")
    return im


def compare_pair(base_path, cand_path, threshold, art_dir, stem):
    base = load_rgb(base_path)
    cand = load_rgb(cand_path)
    bsize = list(base.size)
    csize = list(cand.size)
    resized = False

    if csize != bsize:
        cand = cand.resize(tuple(bsize), Image.LANCZOS)
        resized = True

    base_arr = np.asarray(base, dtype=np.int16)
    cand_arr = np.asarray(cand, dtype=np.int16)
    diff = np.abs(base_arr - cand_arr)

    mean_abs = float(diff.mean())
    max_diff = int(diff.max())
    mask = (diff > threshold).any(axis=2)
    diff_ratio = float(mask.mean())
    consistency_pct = (1.0 - diff_ratio) * 100.0

    # 并排拼图：基准 | 候选
    w, h = base.size
    pair = Image.new("RGB", (w * 2 + GUTTER, h), (32, 32, 32))
    pair.paste(base, (0, 0))
    pair.paste(cand, (w + GUTTER, 0))
    pair_path = os.path.join(art_dir, f"{stem}_pair.png")
    pair.save(pair_path)

    # 差异热图：红通道 = 最大通道差，暗橙陪衬
    m = diff.max(axis=2).astype(np.uint8)
    heat = np.zeros((h, w, 3), dtype=np.uint8)
    heat[..., 0] = m
    heat[..., 1] = (m // 4).astype(np.uint8)
    heat_path = os.path.join(art_dir, f"{stem}_heat.png")
    Image.fromarray(heat, "RGB").save(heat_path)

    return {
        "baseline_size": bsize,
        "candidate_size": csize,
        "resized": resized,
        "mean_abs": round(mean_abs, 4),
        "max_diff": max_diff,
        "diff_pixel_ratio": round(diff_ratio, 6),
        "consistency_pct": round(consistency_pct, 3),
        "pair_art": os.path.relpath(pair_path, art_dir) if art_dir else pair_path,
        "heat_art": os.path.relpath(heat_path, art_dir) if art_dir else heat_path,
        "status": "ok",
    }


def main():
    ap = argparse.ArgumentParser(description="VN3 acceptance screenshot pixel diff")
    ap.add_argument("--baseline", required=True, help="基准截图目录（accept_20261122）")
    ap.add_argument("--candidate", required=True, help="候选截图目录（本轮落图）")
    ap.add_argument("--json", required=True, help="汇总 JSON 输出路径")
    ap.add_argument("--art-dir", default=None, help="拼图/热图输出目录，缺省 <candidate>/_diff_art")
    ap.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD, help="通道差阈值（默认 8）")
    args = ap.parse_args()

    baseline_dir = os.path.abspath(args.baseline)
    candidate_dir = os.path.abspath(args.candidate)
    art_dir = os.path.abspath(args.art_dir) if args.art_dir else os.path.join(candidate_dir, "_diff_art")
    os.makedirs(art_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.json)), exist_ok=True)

    def png_names(d):
        if not os.path.isdir(d):
            return {}
        return {
            n: os.path.join(d, n)
            for n in os.listdir(d)
            if n.lower().endswith(".png") and os.path.isfile(os.path.join(d, n))
        }

    base_files = png_names(baseline_dir)
    cand_files = png_names(candidate_dir)

    paired_names = sorted(set(base_files) & set(cand_files))
    baseline_only = sorted(set(base_files) - set(cand_files))
    candidate_only = sorted(set(cand_files) - set(base_files))

    screens = []
    # 汇总用像素加权累计
    total_pixels = 0
    sum_mean_abs = 0.0
    diff_pixels = 0
    overall_max = 0

    for name in paired_names:
        stem = os.path.splitext(name)[0]
        result = compare_pair(base_files[name], cand_files[name], args.threshold, art_dir, stem)
        result["name"] = name
        result["baseline_file"] = os.path.relpath(base_files[name], baseline_dir)
        result["candidate_file"] = os.path.relpath(cand_files[name], candidate_dir)
        screens.append(result)

        h, w = result["baseline_size"][1], result["baseline_size"][0]
        px = h * w
        total_pixels += px
        sum_mean_abs += result["mean_abs"] * px
        diff_pixels += round(result["diff_pixel_ratio"] * px)
        overall_max = max(overall_max, result["max_diff"])

    overall = {
        "paired": len(paired_names),
        "baseline_only": baseline_only,
        "candidate_only": candidate_only,
        "mean_abs": round(sum_mean_abs / total_pixels, 4) if total_pixels else None,
        "max_diff": overall_max,
        "diff_pixel_ratio": round(diff_pixels / total_pixels, 6) if total_pixels else None,
        "consistency_pct": round((1.0 - diff_pixels / total_pixels) * 100.0, 3) if total_pixels else None,
    }

    report = {
        "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "baseline_dir": baseline_dir,
        "candidate_dir": candidate_dir,
        "threshold": args.threshold,
        "art_dir": art_dir,
        "overall": overall,
        "screens": screens,
    }

    with open(args.json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    # 控制台一行摘要，便于脚本抓取
    print(
        f"[img_diff] paired={overall['paired']} baseline_only={len(baseline_only)} "
        f"candidate_only={len(candidate_only)} consistency={overall['consistency_pct']}% "
        f"mean_abs={overall['mean_abs']} max_diff={overall['max_diff']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
