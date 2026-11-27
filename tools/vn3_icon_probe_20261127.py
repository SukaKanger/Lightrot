# -*- coding: utf-8 -*-
"""VN3 图标探针：对比旧根目录图标与新素材的尺寸/模式/四角像素/中心像素。
只读，不改文件。"""
import os
from PIL import Image

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
NEW_DIR = os.path.join(ROOT, "docs", "app_icon_20261127_logo")

OLD = [
    "android-icon-mdpi.png",
    "android-icon-hdpi.png",
    "android-icon-xhdpi.png",
    "android-icon-xxhdpi.png",
    "android-icon-xxxhdpi.png",
    "android-icon_foreground.png",
    "icon.ico",
]
NEW = ["vn3_icon_512.png", "vn3_icon_768.png", "vn3_icon_1024.png"]


def corners(im):
    w, h = im.size
    px = im.convert("RGBA")
    pts = {
        "TL": (0, 0),
        "TR": (w - 1, 0),
        "BL": (0, h - 1),
        "BR": (w - 1, h - 1),
        "C": (w // 2, h // 2),
    }
    return {k: px.getpixel(v) for k, v in pts.items()}


def show(tag, path):
    if not os.path.exists(path):
        print(f"[{tag}] MISSING {path}")
        return
    im = Image.open(path)
    c = corners(im)
    print(f"[{tag}] {os.path.basename(path)} size={im.size} mode={im.mode}")
    for k, v in c.items():
        print(f"    {k}: RGBA{v}")


for f in OLD:
    show("OLD", os.path.join(ROOT, f))
for f in NEW:
    show("NEW", os.path.join(NEW_DIR, f))

# 工程内既有图标
for rel in [r"game\icon.png", r"game\gui\window_icon.png"]:
    show("GAME", os.path.join(ROOT, rel))
