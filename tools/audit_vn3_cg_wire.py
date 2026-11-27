# -*- coding: utf-8 -*-
"""CG 接线自检：逐条 show/hide/黑屏 归属、二段节拍间距、id 章节唯一性。"""
import re, json, os, sys

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
STORY = os.path.join(ROOT, "game", "vn3_story.rpy")
lines = open(STORY, encoding="utf-8").read().split("\n")

label_re = re.compile(r"^\s*label\s+(ch\d+[a-z0-9_]*)\s*:")
show_re = re.compile(r"show\s+(cg\d{2})\s+at\s+(\S+)")
hide_re = re.compile(r"hide\s+(cg\d{2})")
black_re = re.compile(r"scene black with")

cur = None
labels = []  # (line0, name)
for i, ln in enumerate(lines):
    m = label_re.match(ln)
    if m:
        cur = m.group(1)
        labels.append((i, cur))

def label_of(line_idx):
    name = None
    for li, ln in labels:
        if li <= line_idx:
            name = ln
        else:
            break
    return name

shows, hides, blacks = [], [], []
for i, ln in enumerate(lines):
    m = show_re.search(ln)
    if m:
        shows.append((i + 1, label_of(i), m.group(1), m.group(2)))
    m = hide_re.search(ln)
    if m:
        hides.append((i + 1, label_of(i), m.group(1)))
    if black_re.search(ln):
        blacks.append((i + 1, label_of(i)))

by_id = {}
for ln_no, lab, cid, tf in shows:
    by_id.setdefault(cid, []).append((ln_no, lab, tf))

print("=== SHOW 逐条（%d 条）===" % len(shows))
for ln_no, lab, cid, tf in shows:
    print("%s | %-12s | line %5d | %s" % (cid, lab, ln_no, tf))

print("\n=== 二段节拍核对 ===")
for cid, rows in sorted(by_id.items()):
    labs = {r[1] for r in rows}
    if len(rows) == 2:
        d = rows[1][0] - rows[0][0]
        same = len(labs) == 1
        print("%s 段数=2 label=%s 间距=%d 行 同label=%s" % (cid, ",".join(labs), d, same))
    else:
        print("%s 段数=%d label=%s" % (cid, len(rows), ",".join(labs)))

print("\n=== id 章节归属（唯一性）===")
bad = []
for cid, rows in sorted(by_id.items()):
    labs = sorted({r[1] for r in rows})
    if len(labs) > 1:
        bad.append((cid, labs))
print("跨 label 复用: %s" % (bad if bad else "无"))

print("\n=== HIDE 逐条（%d 条）===" % len(hides))
hide_ids = [h[2] for h in hides]
show_ids = [s[2] for s in shows if s[2] not in [x[2] for x in shows[shows.index(s)+1:] or []]]
print("hide ids: %d，缺 hide: %s" % (len(hides), sorted(set(s[2] for s in shows) - set(hide_ids))))

print("\n=== 黑屏入口（%d 个）===" % len(blacks))
for ln_no, lab in blacks:
    print("%-12s line %5d" % (lab, ln_no))

print("\n=== 汇总 ===")
print("show_total=%d show_unique_ids=%d hide_total=%d black=%d" % (
    len(shows), len(by_id), len(hides), len(blacks)))
