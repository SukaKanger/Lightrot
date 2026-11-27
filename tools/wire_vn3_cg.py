#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》CG 接线（幂等，作用在编译产物 build/game/script.rpy 上）。

在 wire_vn3_stage.py 之后、story_postprocess.js 之前运行：
  1. 按 tools/cg_map.json 在锚点前后注入 `show cgNN at <transform> zorder 100 with dissolve`
     与 `hide cgNN with dissolve`；揭示点补 `persistent.vn3_cg.add("cgNN")`。
  2. 多段式 CG：anchor2 处再补一条 `show cgNN at <transform2>` 做二次推/移，不新增图。
  3. 章节/时间大跳入口（black_labels）：label 首条 scene bg 前补黑屏 + 暂停，
     首条 scene bg 以 Fade 接回。
  4. 绝不 `scene cg`；底下 bg 与立绘保留。

幂等：所有注入行带 `# [vn3-cg]` 标记；重跑先剔除旧标记行再注入，结果一致。
不手改 game/vn3_story.rpy；锚点按归一化文本（去标点空白、%%→%）子串匹配。
"""

import json
import os
import re
import sys

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
BUILT = os.path.join(ROOT, "build", "game", "script.rpy")
MAP_PATH = os.path.join(ROOT, "tools", "cg_map.json")
REPORT = os.path.join(ROOT, "tools", "wire_cg_report.json")

MARK = "[vn3-cg]"
FADE = "Fade(0.45, 0.0, 0.45)"

PUNCT = "，。！？、：；“”‘’…—·（）()《》〈〉「」\"'!?,.:;"

label_re = re.compile(r"^(\s*)label\s+(ch\d+[a-z0-9_]*)\s*:")
scene_re = re.compile(r"^(\s*)scene\s+bg\s+\S+")
SKIP_PREFIX = ("$", "voice", "scene", "show", "hide", "if", "jump", "menu", "label", "return")


def norm(s: str) -> str:
    s = s.replace("%%", "%")
    for ch in PUNCT:
        s = s.replace(ch, "")
    return re.sub(r"\s+", "", s)


def inner_text(line: str) -> str:
    m = re.search(r'"(.*)"', line)
    return m.group(1) if m else line.strip()


def body_pad(body):
    for bl in body:
        st = bl.strip()
        if st and not st.startswith(SKIP_PREFIX):
            return " " * (len(bl) - len(bl.lstrip()))
    return "    "


def line_pad(bl):
    # 插入行缩进跟随锚点所在语句块自身的缩进，避免块首条件块把缩进带偏
    if not bl.strip():
        return "    "
    return " " * (len(bl) - len(bl.lstrip()))


def main():
    check_only = "--check" in sys.argv
    if not os.path.exists(BUILT):
        print(json.dumps({"ok": False, "error": "编译产物不存在: %s" % BUILT}, ensure_ascii=False))
        return 1

    with open(BUILT, "r", encoding="utf-8") as f:
        raw = f.read().split("\n")

    # 幂等：剔除上一轮注入的行与横幅
    lines = [ln for ln in raw if MARK not in ln]

    with open(MAP_PATH, "r", encoding="utf-8") as f:
        cmap = json.load(f)
    entries = cmap["cg"]
    black_labels = list(cmap.get("black_labels", []))

    # 切分 label 块
    blocks = {}
    cur = None
    start = 0
    for i, ln in enumerate(lines):
        m = label_re.match(ln)
        if m:
            if cur is not None:
                blocks[cur] = (start, i)
            cur = m.group(2)
            start = i
            blocks[cur] = (i, len(lines))
    if cur is not None:
        blocks[cur] = (start, len(lines))

    misses = []
    insertions = []  # (orig_pos, [lines]) 正序；pos 为插入位置（0-based，插到该行之前）
    show_count = {}
    second_count = {}
    hide_count = {}

    def find_anchor(body, anchor):
        na = norm(anchor)
        for j, bl in enumerate(body):
            if na in norm(inner_text(bl)):
                return j
        return -1

    for e in entries:
        cid, label = e["id"], e["label"]
        if label not in blocks:
            misses.append({"id": cid, "label": label, "reason": "label 不存在"})
            continue
        s, t = blocks[label]
        body = lines[s:t]
        pad = body_pad(body)

        ai = find_anchor(body, e["anchor"])
        if ai < 0:
            misses.append({"id": cid, "label": label, "reason": "show 锚点未命中", "anchor": e["anchor"]})
            continue
        hi = find_anchor(body, e["hide"]) if e.get("hide") else -1
        if e.get("hide") and hi < 0:
            misses.append({"id": cid, "label": label, "reason": "hide 锚点未命中", "anchor": e["hide"]})
            continue

        pad_show = line_pad(body[ai])
        insertions.append((s + ai + 1, [
            '%sshow %s at %s zorder 100 with dissolve  # %s %s' % (pad_show, cid, e["transform"], MARK, cid),
            '%s$ persistent.vn3_cg.add("%s")  # %s %s' % (pad_show, cid, MARK, cid),
        ]))
        show_count[cid] = 1

        if e.get("anchor2") and e.get("transform2"):
            a2 = find_anchor(body, e["anchor2"])
            if a2 < 0:
                misses.append({"id": cid, "label": label, "reason": "二段锚点未命中", "anchor": e["anchor2"]})
                continue
            pad2 = line_pad(body[a2])
            insertions.append((s + a2 + 1, [
                '%sshow %s at %s zorder 100 with dissolve  # %s %s' % (pad2, cid, e["transform2"], MARK, cid),
            ]))
            second_count[cid] = 1

        if hi >= 0:
            pad_hide = line_pad(body[hi])
            insertions.append((s + hi + 1, [
                '%shide %s with dissolve  # %s %s' % (pad_hide, cid, MARK, cid),
            ]))
        else:
            insertions.append((t, ['__HIDE_END__', cid, pad]))
        hide_count[cid] = 1

    # 黑屏入口
    black_banner = {}
    for label in black_labels:
        if label not in blocks:
            misses.append({"label": label, "reason": "黑屏入口 label 不存在"})
            continue
        s, t = blocks[label]
        body = lines[s:t]
        bg_idx = next((j for j in range(s, t) if scene_re.match(lines[j])), None)
        if bg_idx is None:
            misses.append({"label": label, "reason": "未找到首条 scene bg"})
            continue
        # 黑屏块与原 scene bg 同行缩进，避免 $ 单行语句被后续缩进行当成块
        pad = " " * (len(lines[bg_idx]) - len(lines[bg_idx].lstrip()))
        black_banner[label] = (s, t, bg_idx, pad)

    if misses:
        print(json.dumps({"ok": False, "misses": misses}, ensure_ascii=False, indent=2))
        return 1

    if check_only:
        print(json.dumps({
            "ok": True, "check_only": True, "cg": len(entries),
            "shows": len(show_count), "seconds": len(second_count), "hides": len(hide_count),
            "black": len(black_banner),
        }, ensure_ascii=False, indent=2))
        return 0

    out = list(lines)

    # 1) 首条 scene bg 补 Fade（改文本，行号不变）；黑屏块待统一倒序插入
    black_ins = []
    for label, (s, t, bg_idx, pad) in black_banner.items():
        bg_line = out[bg_idx]
        if FADE not in bg_line:
            cleaned = re.sub(r"\s*#.*$", "", bg_line).rstrip()
            out[bg_idx] = cleaned + " with %s  # %s" % (FADE, MARK)
        black_ins.append((bg_idx, [
            "%sscene black with %s  # %s" % (pad, FADE, MARK),
            "%s$ renpy.pause(0.6)  # %s" % (pad, MARK),
        ]))

    # 2) CG + 黑屏统一倒序插入（下标不漂移；HIDE_END 展开到 label 末行）
    resolved = []
    for pos, payload in insertions:
        if payload and payload[0] == "__HIDE_END__":
            _, cid, pad = payload
            resolved.append((pos, [
                '%shide %s with dissolve  # %s %s' % (pad, cid, MARK, cid),
            ]))
        else:
            resolved.append((pos, payload))
    resolved.extend(black_ins)
    for pos, payload in sorted(resolved, key=lambda x: -x[0]):
        out[pos:pos] = payload

    banner = [
        "# " + MARK + " CG 接线由 tools/wire_vn3_cg.py 注入；重跑 build_story.ps1 会重新生成",
        "# " + MARK + " 注入内容：show/hide cg、画廊解锁、结局入口黑屏；绝不 scene cg",
        "",
    ]
    out = banner + out

    with open(BUILT, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    report = {
        "ok": True,
        "file": BUILT,
        "cg_total": len(entries),
        "shows": len(show_count),
        "seconds": len(second_count),
        "hides": len(hide_count),
        "black_entries": len(black_banner),
    }
    with open(REPORT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
