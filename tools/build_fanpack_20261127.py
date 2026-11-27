from pathlib import Path
import csv, shutil, zipfile
from PIL import Image, ImageDraw, ImageFont
import soundfile as sf
import numpy as np

ROOT = Path(r"L:\AI\FurryVN\VN3_光蚀之处")
SPRITE_SRC = Path(r"L:\AI\VN3_48立绘_拆图")
VOICE_SRC = ROOT / "game" / "voice"
OUT = ROOT / "release" / "fanpack_20261127" / "VN3_二创资源包_48差分_7音色"
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "立绘差分").mkdir(exist_ok=True)
(OUT / "角色音色").mkdir(exist_ok=True)

# 旧拆图文件名 -> 游戏内正式角色名
NAME_MAP = {
    "01_林墨": "01_林墨",
    "02_林远": "02_林渊",
    "03_陈朗": "03_陈朗",
    "04_周子恒": "04_周叙",
    "05_宋词": "05_宋辞",
    "06_方远": "06_方远",
    "07_衡校长": "07_贺明远",
    "08_郑老师": "08_郑老师",
}
CHAR_ID = {
    "01_林墨": "linmo", "02_林渊": "linyuan", "03_陈朗": "chenlang",
    "04_周叙": "ziyu", "05_宋辞": "songci", "06_方远": "fangyuan",
    "07_贺明远": "principal", "08_郑老师": "zheng",
}
EXPR_CN = {"neutral": "平静", "happy": "开心", "sad": "难过",
           "angry": "生气", "shy": "害羞", "surprised": "惊讶"}

# ---------- 48 张差分 ----------
rows = []
for p in sorted(SPRITE_SRC.glob("*.png")):
    stem = p.stem
    pre, expr = stem.split("_", 1)[0] + "_" + stem.split("_")[1], stem.rsplit("_", 1)[1]
    old_name = stem.rsplit("_", 1)[0]
    new_name = NAME_MAP[old_name]
    cid = CHAR_ID[new_name]
    out_name = f"{new_name}_{expr}.png"
    shutil.copy2(p, OUT / "立绘差分" / out_name)
    with Image.open(p) as im:
        rows.append({
            "file": f"立绘差分/{out_name}",
            "character_id": cid,
            "character": new_name.split("_", 1)[1],
            "expression": expr,
            "expression_cn": EXPR_CN.get(expr, expr),
            "width": im.width,
            "height": im.height,
            "format": "PNG RGBA",
            "license": "MIT",
            "source": p.name,
        })

# ---------- 7 段角色音色 ----------
VOICE_PICKS = {
    "linyuan":  ("林渊",  r"ch22\ch22_1281_linyuan.ogg"),
    "chenlang": ("陈朗",  r"ch1\ch1_0009_chenlang.ogg"),
    "songci":   ("宋辞",  r"ch1\ch1_0010_songci.ogg"),
    "fangyuan": ("方远",  r"ch1\ch1_0008_fangyuan.ogg"),
    "ziyu":     ("周叙",  r"ch1\ch1_0024_ziyu.ogg"),
    "principal":("贺明远", r"ch7\ch7_0334_principal.ogg"),
    "zheng":    ("郑老师", r"ch7\ch7_0307_zheng.ogg"),
}
voice_rows = []
for i, (cid, (name, rel)) in enumerate(VOICE_PICKS.items(), 1):
    src = VOICE_SRC / rel
    data, sr = sf.read(src, dtype="float32")
    if data.ndim > 1:
        data = data.mean(axis=1)
    # 轻量首尾淡入淡出，避免试听爆音
    fade = min(int(sr * 0.03), len(data) // 4)
    if fade:
        data[:fade] *= np.linspace(0, 1, fade)
        data[-fade:] *= np.linspace(1, 0, fade)
    peak = float(np.max(np.abs(data))) if len(data) else 0.0
    if peak > 0.98:
        data = data / peak * 0.98
    base = f"{i:02d}_{cid}"
    sf.write(OUT / "角色音色" / f"{base}.wav", data, sr, subtype="PCM_16")
    shutil.copy2(src, OUT / "角色音色" / f"{base}.ogg")
    voice_rows.append({
        "file_wav": f"角色音色/{base}.wav",
        "file_ogg": f"角色音色/{base}.ogg",
        "character_id": cid,
        "character": name,
        "duration_sec": round(len(data) / sr, 2),
        "sample_rate": sr,
        "source": rel,
        "note": "游戏内语音试听片段；不代表全部台词",
    })

# ---------- 预视图 ----------
try:
    font = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)
except Exception:
    font = ImageFont.load_default()
cell_w, cell_h = 240, 300
cols, rows_n = 6, 8
sheet = Image.new("RGB", (cell_w * cols, cell_h * rows_n), (24, 26, 31))
draw = ImageDraw.Draw(sheet)
for idx, r in enumerate(rows):
    x = (idx % cols) * cell_w
    y = (idx // cols) * cell_h
    with Image.open(OUT / r["file"]) as im:
        im.thumbnail((220, 220), Image.LANCZOS)
        px = x + (cell_w - im.width) // 2
        py = y + 10
        sheet.paste(im, (px, py), im if im.mode == "RGBA" else None)
    label = f"{r['character']} · {r['expression_cn']}"
    draw.text((x + 10, y + 238), label, font=font, fill=(230, 232, 238))
    draw.text((x + 10, y + 266), f"{r['width']}×{r['height']} RGBA", font=ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 15) if font else font, fill=(150, 156, 168))
sheet.save(OUT / "预览_48差分.jpg", quality=88)

# ---------- 清单 ----------
with open(OUT / "manifest_立绘.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader(); w.writerows(rows)

with open(OUT / "manifest_音色.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(voice_rows[0]))
    w.writeheader(); w.writerows(voice_rows)

# ---------- README ----------
README = """# 《光蚀之处》二创资源包 · 48 差分 + 7 角色音色

## 内容
- `立绘差分/`：48 张透明 PNG，8 名角色 × 6 表情（平静/开心/难过/生气/害羞/惊讶），1024×1024 RGBA。
- `角色音色/`：7 名角色的游戏内语音试听片段，每名角色 1 段；同时提供 `.ogg` 原文件与 `.wav` 48kHz/16-bit 转码。
- `预览_48差分.jpg`：48 张差分总览。
- `manifest_立绘.csv` / `manifest_音色.csv`：文件、角色、表情、尺寸、时长、来源清单。
- `LICENSE-MIT.txt`：48 张立绘差分单独适用的 MIT 许可全文。

## 角色
立绘：林墨、林渊、陈朗、周叙、宋辞、方远、贺明远、郑老师。
音色：林渊、陈朗、宋辞、方远、周叙、贺明远、郑老师。
说明：林墨为无语音主角，因此音色为 7 人而非 8 人。

## 使用许可
- **立绘差分（48 张 PNG）：MIT License**，允许使用、复制、修改、合并、发布、再分发、商业使用，只需保留版权声明与许可文本。完整文本见 `LICENSE-MIT.txt`。
- 音色试听片段：仅限非商业同人创作与二次配布，需注明素材来自《光蚀之处》/ SukaKanger；不得单独售卖或用于商业游戏、广告、NFT、AI 训练集。
- 角色设定、名称、世界观与游戏本体的版权仍归 SukaKanger；MIT 只授权 PNG 文件本身，不授予角色商标或官方身份。
- 禁止冒充官方、违法或严重歪曲角色的内容。

## 备注
- 立绘文件名已按游戏内正式角色名校正；旧拆图中的“林远/周子恒/宋词/衡校长”分别对应“林渊/周叙/宋辞/贺明远”。
- 音色为试听片段，不代表全部台词；完整语音请以游戏本体为准。
- 本包不含 CG、背景、BGM、剧本全文。
"""
(OUT / "README.md").write_text(README, encoding="utf-8")
(OUT / "LICENSE.txt").write_text(
    "《光蚀之处》二创资源包使用许可\n\n"
    "立绘差分（48 张 PNG）：MIT License，允许使用、复制、修改、合并、发布、再分发、商业使用，只需保留版权声明与许可文本。完整文本见 LICENSE-MIT.txt。\n"
    "音色试听片段：仅限非商业同人创作与二次配布，需注明素材来自《光蚀之处》/ SukaKanger；不得单独售卖或用于商业游戏、广告、NFT、AI 训练集。\n"
    "角色设定、名称、世界观与游戏本体的版权仍归 SukaKanger；MIT 只授权 PNG 文件本身，不授予角色商标或官方身份。\n"
    "禁止冒充官方、违法或严重歪曲角色的内容。\n",
    encoding="utf-8",
)
(OUT / "LICENSE-MIT.txt").write_text(
    "MIT License\n\n"
    "Copyright (c) 2026 SukaKanger\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    "of this software and associated documentation files (the \"Software\"), to deal\n"
    "in the Software without restriction, including without limitation the rights\n"
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n"
    "copies of the Software, and to permit persons to whom the Software is\n"
    "furnished to do so, subject to the following conditions:\n\n"
    "The above copyright notice and this permission notice shall be included in all\n"
    "copies or substantial portions of the Software.\n\n"
    "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\n"
    "IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\n"
    "FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\n"
    "AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\n"
    "LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\n"
    "OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\n"
    "SOFTWARE.\n",
    encoding="utf-8",
)

# ---------- 打包 ----------
zip_path = OUT.parent / "VN3_二创资源包_48差分_7音色_20261127.zip"
if zip_path.exists():
    zip_path.unlink()
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in OUT.rglob("*"):
        if p.is_file():
            z.write(p, p.relative_to(OUT.parent))

print("OUT", OUT)
print("ZIP", zip_path, zip_path.stat().st_size)
print("sprites", len(rows), "voices", len(voice_rows))
