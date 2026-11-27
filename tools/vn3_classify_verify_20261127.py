# -*- coding: utf-8 -*-
"""离线验证 build.classify 规则命中（首条命中优先，对齐 distribute.rpy 语义）。
顺序：options.rpy(init 0) 先于 00_build_config.rpy(init 10)。
"""
import os, re, io, sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
FILES = [
    os.path.join(ROOT, "game", "options.rpy"),
    os.path.join(ROOT, "game", "00_build_config.rpy"),
]

RULE_RE = re.compile(r"build\.classify\(\s*['\"]([^'\"]+)['\"]\s*,\s*['\"]?([^'\"\)]*)['\"]?\s*\)")
rules = []
for fp in FILES:
    for line in open(fp, encoding="utf-8"):
        m = RULE_RE.search(line)
        if m:
            pat, val = m.group(1), m.group(2).strip()
            rules.append((pat, None if val == "None" else val, os.path.basename(fp)))


def pat_to_regex(p):
    out = ["^"]
    i = 0
    while i < len(p):
        if p[i:i+2] == "**":
            out.append(".*"); i += 2
        elif p[i] == "*":
            out.append("[^/]*"); i += 1
        else:
            out.append(re.escape(p[i])); i += 1
    out.append("$")
    return re.compile("".join(out), re.IGNORECASE)


COMPILED = [(pat_to_regex(p), v, p, src) for p, v, src in rules]


def classify(rel):
    for rx, v, p, src in COMPILED:
        if rx.match(rel) or rx.match("/" + rel):
            return v, p, src
    return "all", "<default>", "-"


INCLUDE_TARGETS = [
    "README.md",
    "LICENSE",
    "LICENSE-ASSETS.txt",
    "docs/80_许可与合规清单_v0.1.md",
]
EXCLUDE_TARGETS = [
    "game/zz_store.rpy", "game/zz_store.rpyc",
    "game/zz_notice_cap.rpy", "game/zz_notice_cap.rpyc",
    "game/zz_cgprobe2.rpy", "game/zz_cgprobe2.rpyc",
]
SANITY = [
    "docs/10_开发路线_v0.2.md",   # 仍应 None
    "game/script.rpy",           # 不得 None
    "game/images/cg/cg01.mp4",    # 入包 all
]

print("=== 入包目标（期望 all）===")
for rel in INCLUDE_TARGETS:
    v, p, src = classify(rel)
    ok = v == "all"
    print(f"  [{'OK' if ok else 'FAIL'}] {rel} -> {v}  <- {p} ({src})")

print("=== 排除目标（期望 None）===")
for rel in EXCLUDE_TARGETS:
    v, p, src = classify(rel)
    ok = v is None
    print(f"  [{'OK' if ok else 'FAIL'}] {rel} -> {v}  <- {p} ({src})")

print("=== 抽样安全核对 ===")
for rel in SANITY:
    v, p, src = classify(rel)
    print(f"  {rel} -> {v}  <- {p} ({src})")
