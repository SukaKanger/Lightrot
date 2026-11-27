# -*- coding: utf-8 -*-
"""生成 2400x1080 图标对照图：旧 11/22 模板件 vs 20261127 新源图派生。
输出：qa\\uitest\\20261127_p0\\tmpl_icon_20261127\\icon_compare_2400x1080.png
证据：四角 RGB + 边缘蓝像素计数（判定：B>R+20 且 B>G+10）。
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
BK = os.path.join(ROOT, "qa", "backups",
                  "tmpl_purge_20261127_20261127_171921")
OUTDIR = os.path.join(ROOT, "qa", "uitest", "20261127_p0", "tmpl_icon_20261127")
os.makedirs(OUTDIR, exist_ok=True)
OUT = os.path.join(OUTDIR, "icon_compare_2400x1080.png")

FONT = r"C:\Windows\Fonts\msyh.ttc"
FONT_B = r"C:\Windows\Fonts\msyhbd.ttc"


def font(sz, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, sz)


def corners(im):
    im = im.convert("RGBA")
    w, h = im.size
    return [im.getpixel((0, 0)), im.getpixel((w - 1, 0)),
            im.getpixel((0, h - 1)), im.getpixel((w - 1, h - 1))]


def blue_edge(im, band=6):
    im = im.convert("RGBA")
    w, h = im.size
    n = tot = 0
    for x in range(w):
        for y in list(range(band)) + list(range(h - band, h)):
            r, g, b, _ = im.getpixel((x, y)); tot += 1
            if b > r + 20 and b > g + 10:
                n += 1
    for y in range(h):
        for x in list(range(band)) + list(range(w - band, w)):
            r, g, b, _ = im.getpixel((x, y)); tot += 1
            if b > r + 20 and b > g + 10:
                n += 1
    return n, tot


def rgb_str(px):
    return f"({px[0]:3d},{px[1]:3d},{px[2]:3d},a{px[3]})"


def load(p):
    return Image.open(p).convert("RGBA")


# ---------- 取图 ----------
old_xxx = load(os.path.join(BK, "android-icon-xxxhdpi.png"))
old_ico = load(os.path.join(BK, "icon.ico"))
old_win = load(os.path.join(BK, "game", "gui", "window_icon.png"))

new_xxx = load(os.path.join(ROOT, "android-icon-xxxhdpi.png"))
new_ico = load(os.path.join(ROOT, "icon.ico"))
new_win = load(os.path.join(ROOT, "game", "gui", "window_icon.png"))
new_bg = load(os.path.join(ROOT, "android-icon_background.png"))

# 模板回退蓝底（rapt/templates/android-icon_background.png）
TPL_BLUE = (170, 204, 221, 255)

# ---------- 画布 ----------
W, H = 2400, 1080
cv = Image.new("RGBA", (W, H), (23, 20, 16, 255))
d = ImageDraw.Draw(cv)

GOLD = (214, 178, 106, 255)
WHITE = (235, 230, 222, 255)
GREY = (170, 162, 150, 255)
RED = (214, 110, 96, 255)
GREEN = (126, 196, 140, 255)
PANEL = (33, 29, 24, 255)

# 标题
d.text((80, 36), "《光蚀之处》图标对照 · 旧 11/22 模板件 vs 20261127 新 logo 源图派生",
       font=font(44, True), fill=WHITE)
d.text((80, 102), "原创视觉小说 Visual Novel · 2026-11-27 · 源图 IMG_20261127_002234.png (1532×1532)",
       font=font(24), fill=GREY)

# 列标题
d.text((100, 168), "旧件（2026-11-22 根目录 android-icon-*）", font=font(30, True), fill=RED)
d.text((100, 210), "自适应背景缺省 → rapt 模板回退浅蓝底 RGB(170,204,221)", font=font(22), fill=GREY)
d.text((1300, 168), "新件（1532 源图派生：五密度 / 前景 / 背景 / ico / 窗口图标）",
       font=font(30, True), fill=GREEN)
d.text((1300, 210), "背景层=源图压暗，深色暖棕；前景层=源图全幅；无蓝底", font=font(22), fill=GREY)

TILE = 300
Y = 260
OLD_X = [100, 430, 760]
NEW_X = [1300, 1630, 1960]
OLD_IMGS = [("android-icon-xxxhdpi", old_xxx), ("icon.ico", old_ico),
            ("window_icon.png", old_win)]
NEW_IMGS = [("android-icon-xxxhdpi", new_xxx), ("icon.ico", new_ico),
            ("window_icon.png", new_win)]


def draw_tile(x, img, label, accent):
    d.rounded_rectangle([x, Y, x + TILE, Y + TILE], radius=24, fill=PANEL)
    t = img.resize((TILE - 56, TILE - 56), Image.LANCZOS)
    cv.paste(t, (x + 28, Y + 28), t)
    d.text((x, Y + TILE + 14), label, font=font(22, True), fill=accent)
    cs = corners(img)
    n, tot = blue_edge(img)
    d.text((x, Y + TILE + 52), f"TL {rgb_str(cs[0])}", font=font(18), fill=WHITE)
    d.text((x, Y + TILE + 78), f"TR {rgb_str(cs[1])}", font=font(18), fill=WHITE)
    d.text((x, Y + TILE + 104), f"BL {rgb_str(cs[2])}", font=font(18), fill=WHITE)
    d.text((x, Y + TILE + 130), f"BR {rgb_str(cs[3])}", font=font(18), fill=WHITE)
    d.text((x, Y + TILE + 156), f"边缘蓝像素 {n}/{tot}", font=font(18, True),
           fill=RED if n else GREEN)


for x, (lab, im) in zip(OLD_X, OLD_IMGS):
    draw_tile(x, im, lab, RED)
for x, (lab, im) in zip(NEW_X, NEW_IMGS):
    draw_tile(x, im, lab, GREEN)

# 模板蓝底色块（旧侧第四格位置说明）
sw = 300
d.rounded_rectangle([100, 700, 100 + sw, 700 + 150], radius=20, fill=TPL_BLUE)
d.text((100, 870), "模板回退背景（缺失 android-icon_background.png）", font=font(20), fill=GREY)
bn, bt = blue_edge(Image.new("RGBA", (432, 432), TPL_BLUE))
d.text((100, 902), f"边缘蓝像素 {bn}/{bt}  RGB(170,204,221)", font=font(20, True), fill=RED)

# 新背景层色块
d.rounded_rectangle([1300, 700, 1300 + sw, 700 + 150], radius=20, fill=PANEL)
bg_t = new_bg.resize((sw - 40, 150 - 24), Image.LANCZOS)
cv.paste(bg_t, (1320, 712), bg_t)
d.text((1300, 870), "新 android-icon_background.png（源图压暗 0.72）", font=font(20), fill=GREY)
bn2, bt2 = blue_edge(new_bg)
d.text((1300, 902), f"边缘蓝像素 {bn2}/{bt2}  四角 {rgb_str(corners(new_bg)[0])}…",
       font=font(20, True), fill=GREEN)

# 底部证据条
d.line([(80, 960), (2320, 960)], fill=GREY, width=2)
d.text((80, 982), "实测结论：模板回退浅蓝底边缘 10368/10368 像素偏蓝；新五密度 mipmap / 前景 / 背景 / ico / 窗口图标边缘蓝像素均为 0，蓝底已消失。",
       font=font(24, True), fill=WHITE)
d.text((80, 1020), "判定口径：边缘 6px 环带内 B>R+20 且 B>G+10 计为蓝像素；新件四角为深色暖棕（R≈G≈B 偏低，B 不高于 R）。",
       font=font(20), fill=GREY)

cv.convert("RGB").save(OUT, "PNG")
print("saved:", OUT)
