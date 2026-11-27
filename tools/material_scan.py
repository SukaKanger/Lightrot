#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""素材层边界统计：扫描 ui 源屏里的 images/ gui/ 引用，核对 game/ 下存在性。"""
import json
import os
import re
import sys

PROJ = r"L:\AI\FurryVN\VN3_光蚀之处"
UI = os.path.join(PROJ, "ui")
GAME = os.path.join(PROJ, "game")
OUT = os.path.join(PROJ, "docs", "reports", "artifacts", "material_refs.json")

# 引号内出现 images/xxx 或 gui/xxx 的串（Ren'Py File 相对 game/ 解析）
pat = re.compile(r'["\']((?:images|gui)/[^"\']+)["\']')

refs = []  # (file, path)
for name in sorted(os.listdir(UI)):
    if not name.endswith(".rpy"):
        continue
    fp = os.path.join(UI, name)
    with open(fp, encoding="utf-8-sig") as f:
        for ln, line in enumerate(f, 1):
            for m in pat.finditer(line):
                refs.append({"file": name, "line": ln, "path": m.group(1)})

unique = sorted({r["path"] for r in refs})
missing, placeholder, present = [], [], []
for p in unique:
    if "[" in p:
        placeholder.append(p)
    elif os.path.exists(os.path.join(GAME, p.replace("/", os.sep))):
        present.append(p)
    else:
        missing.append(p)

IMG_EXT = (".png", ".jpg", ".jpeg", ".webp", ".gif")

def dir_stat(sub):
    d = os.path.join(GAME, sub)
    if not os.path.isdir(d):
        return {"files": 0, "image_files": 0, "bytes": 0}
    all_files, img_files = [], []
    for root, _, names in os.walk(d):
        for n in names:
            fp = os.path.join(root, n)
            all_files.append(fp)
            if n.lower().endswith(IMG_EXT):
                img_files.append(fp)
    return {"files": len(all_files), "image_files": len(img_files),
            "bytes": sum(os.path.getsize(x) for x in all_files)}

gui_stat = dir_stat("gui")
img_stat = dir_stat("images")
audio_stat = dir_stat("audio")
fonts_stat = dir_stat("fonts")

report = {
    "reference_occurrences": len(refs),
    "unique_paths": len(unique),
    "present_under_game": present,
    "placeholder_template_paths": placeholder,
    "literal_missing_under_game": missing,
    "by_dir": {
        "game/gui": gui_stat,
        "game/images": img_stat,
        "game/audio": audio_stat,
        "game/fonts": fonts_stat,
    },
    "occurrences_sample": refs[:20],
}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print(f"occurrences={len(refs)} unique={len(unique)} present={len(present)} "
      f"placeholder={len(placeholder)} literal_missing={len(missing)}")
print(f"gui: {gui_stat['image_files']} PNG/图 / {gui_stat['files']} 文件 / {gui_stat['bytes']/1024/1024:.2f} MB")
print(f"images: {img_stat['image_files']} 图 / {img_stat['files']} 文件 / {img_stat['bytes']/1024/1024:.2f} MB")
if missing:
    print("LITERAL MISSING:")
    for m in missing:
        print("  -", m)
