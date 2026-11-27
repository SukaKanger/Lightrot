#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》舞台 / 配音接线（幂等，作用在编译产物 build/game/script.rpy 上）

做三件事：
  1. 每个章节 label 开头插入 `scene bg <bg>` + `$ vn3_stage_reset()`
  2. 每条对白前插入 `$ vn3_focus("tag")`（首次出场的角色由 vn3_focus 自动上台）
  3. 每条对白前插入 `voice "voice/<ch>/<ch>_<序号>_<tag>.ogg"`，按 CSV 台词清单精确匹配
  4. 章节内按“移动词 + 地点词”保守切背景，默认每章最多 6 次
  5. 场景入口按章节/背景接 `play music`（campus/investigation/night/reveal/ending/rain），
     结局分支 return 前 `stop music` 淡出；缺文件不引用悬空路径。

不修改 project.fluff.json，不手改 game/vn3_story.rpy；每次 build_story.ps1 重新编译后跑一遍。
"""

import csv
import json
import os
import re
import sys
import shutil
from collections import defaultdict

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
BUILT = os.path.join(ROOT, "build", "game", "script.rpy")
CSV_PATH = os.path.join(ROOT, "design", "44_配音台词清单_v0.1.csv")
MAP_PATH = os.path.join(ROOT, "tools", "vn3_scene_map.json")
REPORT = os.path.join(ROOT, "tools", "wire_report.json")
GAME = os.path.join(ROOT, "game")

MARK = "[vn3-wire]"

# rpy 里的角色变量 → (立绘 tag, CSV 角色tag)；立绘 tag 为 None 表示无立绘，只挂配音不上台
SPEAKERS = {
    "vn3_linmo": ("linmo", "vn3_linmo"),
    "ziyu": ("ziyu", "ziyu"),
    "chenlang": ("chenlang", "chenlang"),
    "songci": ("songci", "songci"),
    "fangyuan": ("fangyuan", "fangyuan"),
    "linyuan": ("linyuan", "linyuan"),
    "principal": ("principal", "principal"),
    "zheng": ("zheng", "zheng"),
}

PUNCT = "，。！？、：；“”‘’…—·（）()《》〈〉「」\"'!?,.:;"

# 场景 BGM 接线（2026-11-26 扩档）：曲目表与章节映射由 tools/bgm_map_vn3.json 单一真源；
# key → game/ 下相对路径，与 game/vn3_audio.rpy 的 VN3_BGM 表一致。
BGM_MAP_PATH = os.path.join(ROOT, "tools", "bgm_map_vn3.json")
with open(BGM_MAP_PATH, "r", encoding="utf-8") as _f:
    _BGM_MAP = json.load(_f)
BGM_FILES = {k: "audio/bgm/" + v["file"] for k, v in _BGM_MAP["tracks"].items()}
BGM_CHAPTERS = _BGM_MAP["chapters"]


def bgm_key_for(label: str, bg: str) -> str:
    """章节 label → 曲目 key；映射表未覆盖时按 bg 后缀兜底，最后回落到 campus。"""
    if label in BGM_CHAPTERS:
        return BGM_CHAPTERS[label]["track"]
    if bg.endswith("_night"):
        return "night"
    if "rain" in bg:
        return "rain"
    return "campus"


def norm(s: str) -> str:
    s = s.replace("%%", "%")
    for ch in PUNCT:
        s = s.replace(ch, "")
    return re.sub(r"\s+", "", s)


def chapter_key(label: str) -> str:
    m = re.match(r"^ch(\d+)(?:_([a-z0-9]+))?$", label)
    if not m:
        return ""
    num = int(m.group(1))
    suffix = m.group(2)
    if suffix:
        return "CH%d-%s" % (num, suffix.upper())
    return "CH%d" % num


def tone_of(bg: str) -> str:
    for t in ("night", "dusk", "rain"):
        if bg.endswith("_" + t):
            return t
    if bg.endswith("_lit") or bg.endswith("_warm"):
        return "day"
    return "day"


def pick_variant(family, tone):
    for bg in family:
        if tone in bg:
            return bg
    return family[0]


def main():
    if not os.path.exists(BUILT):
        print(json.dumps({"ok": False, "error": "编译产物不存在: %s" % BUILT}, ensure_ascii=False))
        return 1

    with open(BUILT, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    if MARK in "\n".join(lines[:5]):
        print(json.dumps({"ok": True, "skipped": "already wired", "file": BUILT}, ensure_ascii=False))
        return 0

    with open(MAP_PATH, "r", encoding="utf-8") as f:
        smap = json.load(f)
    labels_map = smap["labels"]
    families = smap["cue_families"]
    move_words = smap["move_words"]
    max_sw = smap["limits"]["max_switches_per_label"]
    min_gap = smap["limits"]["min_lines_between"]

    # ---- 配音索引：chapter + tag → 有序行 ----
    rows = defaultdict(list)
    with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            ch = (r.get("章节") or "").strip()
            tag = (r.get("角色tag") or "").strip()
            rows[(ch, tag)].append(r)

    label_re = re.compile(r"^(\s*)label\s+(ch\d+[a-z0-9_]*)\s*:")
    dialog_re = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*)(?:\s+([A-Za-z_][A-Za-z0-9_]*))?\s+\"(.*)\"\s*$")
    narr_re = re.compile(r"^(\s*)\"(.*)\"\s*$")

    out = []
    misses = []
    stats = {
        "labels": 0, "scenes": 0, "cues": 0, "focus": 0,
        "voice": 0, "voice_miss": 0, "voice_nofile": 0, "dialog": 0, "no_portrait": 0,
        "bgm": 0, "bgm_stop": 0, "bgm_missing": 0,
    }

    cur_label = None
    cur_chapter = ""
    cur_bg = ""
    bgm_stopped = False
    ptr = defaultdict(int)
    switches = 0
    since_switch = 10 ** 6
    in_label = False
    label_indent = 4

    def emit_stage(indent, bg=None, reset=True):
        nonlocal out
        pad = " " * indent
        if reset:
            out.append(pad + '$ vn3_stage_reset()  # ' + MARK)
        if bg:
            out.append(pad + "scene bg " + bg + "  # " + MARK)

    for line in lines:
        if line.startswith(MARK):
            continue

        m = label_re.match(line)
        if m:
            label_indent = len(m.group(1))
            cur_label = m.group(2)
            cur_chapter = chapter_key(cur_label)
            cur_bg = labels_map.get(cur_label, "classroom_day")
            switches = 0
            since_switch = 10 ** 6
            in_label = True
            bgm_stopped = False
            ptr.clear()
            out.append(line)
            emit_stage(label_indent + 4, cur_bg, reset=True)
            # BGM 接线：每个场景块入口接一首；曲目文件缺失则静默跳过并记账，不引用悬空路径。
            bgm_key = bgm_key_for(cur_label, cur_bg)
            bgm_path = BGM_FILES.get(bgm_key)
            if bgm_path and os.path.exists(os.path.join(GAME, bgm_path)):
                out.append((" " * (label_indent + 4)) +
                           'play music "%s" fadein 1.8 loop  # %s bgm:%s' % (bgm_path, MARK, bgm_key))
                stats["bgm"] += 1
            else:
                stats["bgm_missing"] += 1
            stats["labels"] += 1
            stats["scenes"] += 1
            continue

        if not in_label:
            out.append(line)
            continue

        # 段内切换背景（只认旁白里的“移动词 + 地点词”）
        nm = narr_re.match(line) if line.startswith("    ") or line.startswith("        ") else None
        if nm:
            text = nm.group(2).replace("%%", "%")
            if switches < max_sw and since_switch >= min_gap:
                for place, fam in families.items():
                    if place in text and any(w in text for w in move_words):
                        cand = pick_variant(fam, tone_of(cur_bg))
                        if cand != cur_bg:
                            emit_stage(len(nm.group(1)), cand, reset=True)
                            cur_bg = cand
                            switches += 1
                            since_switch = 0
                            stats["scenes"] += 1
                            stats["cues"] += 1
                        break
            since_switch += 1

        dm = dialog_re.match(line)
        if dm and dm.group(2) in SPEAKERS:
            tag, csv_tag = SPEAKERS[dm.group(2)]
            text = dm.group(4)
            indent = len(dm.group(1))
            pad = " " * indent
            expr = dm.group(3)

            # 配音
            voice_rel = None
            if csv_tag != "vn3_linmo" and cur_chapter:
                bucket = rows.get((cur_chapter, csv_tag), [])
                i = ptr[(cur_chapter, csv_tag)]
                nt = norm(text)
                found = -1
                for k in range(i, min(i + 7, len(bucket))):
                    raw_c = (bucket[k].get("台词") or "").strip()
                    candidate = norm(raw_c)
                    if candidate:
                        if candidate == nt or nt.endswith(candidate) or candidate.endswith(nt):
                            found = k
                            break
                    elif raw_c and raw_c == text.strip():
                        # 纯省略号/标点行：归一化后为空，退回原文比较
                        found = k
                        break
                if found >= 0:
                    r = bucket[found]
                    ptr[(cur_chapter, csv_tag)] = found + 1
                    rel = (r.get("建议音频") or "").strip().replace("/", os.sep)
                    if rel and os.path.exists(os.path.join(GAME, rel)):
                        voice_rel = rel.replace(os.sep, "/")
                    else:
                        stats["voice_nofile"] += 1
                else:
                    stats["voice_miss"] += 1
                    if len(misses) < 50:
                        misses.append({"chapter": cur_chapter, "tag": csv_tag, "text": text[:40]})

            if voice_rel:
                out.append(pad + 'voice "' + voice_rel + '"  # ' + MARK)
                stats["voice"] += 1

            if tag:
                if expr:
                    out.append(pad + '$ vn3_focus("%s", "%s")  # %s' % (tag, expr, MARK))
                else:
                    out.append(pad + '$ vn3_focus("%s")  # %s' % (tag, MARK))
                stats["focus"] += 1
            else:
                stats["no_portrait"] += 1
            stats["dialog"] += 1
            out.append(line)
            continue

        # 结局分支收尾：return 前淡出停乐，避免结局曲残留到主菜单；每个结局标签只停一次。
        if (not bgm_stopped and cur_label
                and (cur_label.startswith("ch28") or cur_label == "ch27_neutral")
                and re.match(r"^\s*return\b", line)):
            stop_indent = len(line) - len(line.lstrip())
            out.append(" " * stop_indent + "stop music fadeout 1.5  # " + MARK + " bgm:ending-out")
            stats["bgm_stop"] += 1
            bgm_stopped = True

        # 下一层 label 结束当前
        if re.match(r"^\s*label\s+\S+\s*:", line) and not label_re.match(line):
            in_label = False

        out.append(line)

    if not os.path.exists(BUILT + ".prewire.bak"):
        shutil.copy2(BUILT, BUILT + ".prewire.bak")

    header = [
        "# " + MARK + " 舞台与配音接线由 tools/wire_vn3_stage.py 注入；重跑 build_story.ps1 会重新生成",
        "# " + MARK + " 注入内容：scene bg / vn3_stage_reset / vn3_focus / voice / play music / stop music",
        "# " + MARK + " wired voice=%d focus=%d scenes=%d cues=%d bgm=%d bgm_stop=%d" % (
            stats["voice"], stats["focus"], stats["scenes"], stats["cues"],
            stats["bgm"], stats["bgm_stop"]),
        "",
    ]

    with open(BUILT, "w", encoding="utf-8") as f:
        f.write("\n".join(header + out))

    report = {"ok": True, "file": BUILT, **stats, "voice_rows": len(rows), "misses": misses}
    with open(REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
