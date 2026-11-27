# -*- coding: utf-8 -*-
"""VN3 图标重建（2026-11-27 最终源图：F:\\下载\\IMG_20261127_002234.png, 1532x1532）。
产出（工程根）：
  android-icon-mdpi/hdpi/xhdpi/xxhdpi/xxxhdpi.png  48/72/96/144/192
  android-icon_foreground.png 432（自适应前景，源自源图）
  android-icon_background.png 432（自适应背景，源图压暗，深色无蓝）
  icon.ico（16/24/32/48/64/128/256 多尺寸）
  game/gui/window_icon.png 256
说明：旧工程缺 android-icon_background.png，rapt 回退模板浅蓝底 RGB(170,204,221)，
本脚本补齐深色背景层，根治蓝底。
"""
import os
from PIL import Image, ImageEnhance

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
SRC = r"F:\下载\IMG_20261127_002234.png"

DENSITIES = {
    "mdpi": 48,
    "hdpi": 72,
    "xhdpi": 96,
    "xxhdpi": 144,
    "xxxhdpi": 192,
}
FG_SIZE = 432
BG_SIZE = 432
WINDOW_ICON = 256
ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]


def load_src():
    im = Image.open(SRC).convert("RGBA")
    if im.size != (1532, 1532):
        im = im.resize((1532, 1532), Image.LANCZOS)
    return im


def save_png(im, size, dst):
    out = im.resize((size, size), Image.LANCZOS)
    out.save(dst, "PNG")
    print(f"  -> {os.path.relpath(dst, ROOT)} {size}x{size}")


def main():
    src = load_src()

    # 1. Android 五密度 launcher 图标
    for dpi, size in DENSITIES.items():
        save_png(src, size, os.path.join(ROOT, f"android-icon-{dpi}.png"))

    # 2. 自适应前景（全幅源图）
    fg = src.resize((FG_SIZE, FG_SIZE), Image.LANCZOS)
    fg.save(os.path.join(ROOT, "android-icon_foreground.png"), "PNG")
    print(f"  -> android-icon_foreground.png {FG_SIZE}x{FG_SIZE}")

    # 3. 自适应背景（源图压暗，保证深色、无蓝）
    bg = ImageEnhance.Brightness(src).enhance(0.72)
    bg = bg.resize((BG_SIZE, BG_SIZE), Image.LANCZOS)
    bg.save(os.path.join(ROOT, "android-icon_background.png"), "PNG")
    print(f"  -> android-icon_background.png {BG_SIZE}x{BG_SIZE}")

    # 4. Windows ico（多尺寸内嵌）
    ico_src = src.resize((256, 256), Image.LANCZOS)
    ico_src.save(os.path.join(ROOT, "icon.ico"), format="ICO",
                 sizes=[(s, s) for s in ICO_SIZES])
    print(f"  -> icon.ico sizes={ICO_SIZES}")

    # 5. 窗口标题栏图标
    win = src.resize((WINDOW_ICON, WINDOW_ICON), Image.LANCZOS)
    win.save(os.path.join(ROOT, "game", "gui", "window_icon.png"), "PNG")
    print(f"  -> game/gui/window_icon.png {WINDOW_ICON}x{WINDOW_ICON}")


if __name__ == "__main__":
    main()
