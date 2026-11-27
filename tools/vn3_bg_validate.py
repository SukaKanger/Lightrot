#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageStat

ROOT = Path(r"L:\AI\FurryVN\VN3_光蚀之处")
OUT = ROOT / "assets" / "bg_gen_20261124"
JOBS = json.loads((ROOT / "tools" / "vn3_bg_jobs.json").read_text(encoding="utf-8"))
SLOTS = [j["slot"] for j in JOBS]
FILES = sorted(OUT.glob("*.png"))
MANIFEST = json.loads((OUT / "manifest.json").read_text(encoding="utf-8"))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


rows = []
hashes = {}
issues = []
for slot in SLOTS:
    p = OUT / (slot + ".png")
    if not p.exists():
        issues.append("MISSING " + slot)
        continue
    with Image.open(p) as im:
        size = im.size
        rgb = im.convert("RGB")
        stat = ImageStat.Stat(rgb)
        mean = sum(stat.mean) / 3
        std = sum(stat.stddev) / 3
        h = sha(p)
        hashes.setdefault(h, []).append(slot)
        rows.append({
            "slot": slot, "path": str(p), "size": size, "bytes": p.stat().st_size,
            "mean": round(mean, 1), "std": round(std, 1), "sha256": h,
        })
        if size != (1920, 1080):
            issues.append("SIZE %s %s" % (slot, size))
        if std < 8:
            issues.append("FLAT %s std=%.1f" % (slot, std))

dups = {h: v for h, v in hashes.items() if len(v) > 1}
if len(FILES) != 40:
    issues.append("COUNT root=%d expected=40" % len(FILES))
if len(MANIFEST) != 40:
    issues.append("MANIFEST count=%d expected=40" % len(MANIFEST))
manifest_slots = {x.get("slot") for x in MANIFEST if isinstance(x, dict)}
missing_manifest = [s for s in SLOTS if s not in manifest_slots]
if missing_manifest:
    issues.append("MANIFEST missing " + ",".join(missing_manifest))

# contact sheet
cols, thw, thh, label_h = 5, 320, 180, 24
rows_n = (len(SLOTS) + cols - 1) // cols
header = 44
canvas = Image.new("RGB", (cols * thw, header + rows_n * (thh + label_h)), (18, 18, 18))
draw = ImageDraw.Draw(canvas)
try:
    font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 15)
    title_font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 22)
except Exception:
    font = ImageFont.load_default()
    title_font = font
draw.text((10, 10), "VN3 光蚀之处 - 40 background slots - 1920x1080", fill=(235, 235, 235), font=title_font)
for i, slot in enumerate(SLOTS):
    r, c = divmod(i, cols)
    x, y = c * thw, header + r * (thh + label_h)
    p = OUT / (slot + ".png")
    if not p.exists():
        draw.text((x + 6, y + 6), "MISSING " + slot, fill=(255, 80, 80), font=font)
        continue
    with Image.open(p) as im:
        thumb = im.convert("RGB")
        thumb.thumbnail((thw, thh))
        ox = x + (thw - thumb.width) // 2
        oy = y + (thh - thumb.height) // 2
        canvas.paste(thumb, (ox, oy))
    draw.text((x + 6, y + thh + 5), slot, fill=(220, 220, 220), font=font)

contact = ROOT / "docs" / "reports" / "vn3_bg_contact_20261124.jpg"
contact.parent.mkdir(parents=True, exist_ok=True)
canvas.save(contact, quality=90)

report = {
    "count_root": len(FILES),
    "manifest_count": len(MANIFEST),
    "sizes": sorted({r["size"] for r in rows}),
    "duplicates": dups,
    "issues": issues,
    "contact_sheet": str(contact),
    "min_std": min((r["std"] for r in rows), default=None),
    "max_std": max((r["std"] for r in rows), default=None),
    "rows": rows,
}
(ROOT / "docs" / "reports" / "vn3_bg_validate_20261124.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps({k: report[k] for k in ("count_root", "manifest_count", "sizes", "duplicates", "issues", "contact_sheet", "min_std", "max_std")}, ensure_ascii=False, indent=2))
