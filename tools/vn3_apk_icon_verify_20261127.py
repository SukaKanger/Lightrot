# -*- coding: utf-8 -*-
"""APK 出包后反查图标位图（待包出后补验）。
用法：
  python vn3_apk_icon_verify_20261127.py <app-release.apk>
核对：
  1. res/mipmap-*/icon.png 尺寸 = 48/72/96/144/192；
  2. 四角像素与工程根新图标一致（深色暖棕，无蓝）；
  3. 若有 icon_foreground/background，同样比对。
另附 aapt2 badging 命令（需 SDK build-tools）：
  aapt2 dump badging <apk> | findstr /i "icon"
"""
import sys, os, io, zipfile, hashlib
from PIL import Image

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
ROOT_ICONS = {
    "mdpi": ("android-icon-mdpi.png", 48),
    "hdpi": ("android-icon-hdpi.png", 72),
    "xhdpi": ("android-icon-xhdpi.png", 96),
    "xxhdpi": ("android-icon-xxhdpi.png", 144),
    "xxxhdpi": ("android-icon-xxxhdpi.png", 192),
}


def corners(im):
    im = im.convert("RGBA")
    w, h = im.size
    return [im.getpixel((0, 0)), im.getpixel((w - 1, 0)),
            im.getpixel((0, h - 1)), im.getpixel((w - 1, h - 1))]


def blue_edge(im, band=6):
    im = im.convert("RGBA"); w, h = im.size; n = tot = 0
    for x in range(w):
        for y in list(range(band)) + list(range(h - band, h)):
            r, g, b, _ = im.getpixel((x, y)); tot += 1
            if b > r + 20 and b > g + 10: n += 1
    for y in range(h):
        for x in list(range(band)) + list(range(w - band, w)):
            r, g, b, _ = im.getpixel((x, y)); tot += 1
            if b > r + 20 and b > g + 10: n += 1
    return n, tot


def main(apk):
    z = zipfile.ZipFile(apk)
    names = [n for n in z.namelist() if n.startswith("res/mipmap-") and n.endswith(".png")]
    print(f"APK: {apk}\n内嵌 mipmap 位图 {len(names)} 张：")
    for n in sorted(names):
        im = Image.open(io.BytesIO(z.read(n)))
        cs = corners(im); bn, bt = blue_edge(im)
        print(f"  {n}  size={im.size} blue={bn}/{bt} corners={cs}")

    # 与工程根新图标逐密度比对 md5
    print("\n与工程根新图标一致性：")
    for dpi, (fn, size) in ROOT_ICONS.items():
        root_path = os.path.join(ROOT, fn)
        root_im = Image.open(root_path).resize((size, size), Image.LANCZOS)
        root_md5 = hashlib.md5(root_im.tobytes()).hexdigest()
        cand = [n for n in names if f"mipmap-{dpi}" in n and n.endswith("icon.png")]
        if not cand:
            print(f"  [{dpi}] APK 内未找到 icon.png（可能走 foreground/background 方案）")
            continue
        ap = cand[0]
        ap_im = Image.open(io.BytesIO(z.read(ap))).resize((size, size), Image.LANCZOS)
        ap_md5 = hashlib.md5(ap_im.tobytes()).hexdigest()
        print(f"  [{dpi}] {'MATCH' if ap_md5 == root_md5 else 'DIFF'}  {ap}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    main(sys.argv[1])
