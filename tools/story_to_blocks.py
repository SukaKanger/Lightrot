# -*- coding: utf-8 -*-
"""把 game/vn3_story.rpy（已定稿正文）反向同步为 project.fluff.json 的 scenes[].script 积木。

用途：让 project.fluff.json 成为 FluffVN 唯一源——每个场景的剧本都以 FluffVN 积木保存，
FluffVN 编译器（fluff_compile.dart）可据此重新产出等价的正文 rpy。

映射规则（无损优先）：
  label X:                     -> label_mark   (name=X)
  if COND: / elif COND: / else -> if_expr / elif_branch / else_branch（子块递归）
  menu: + "选项": 子树        -> menu（options[].text + options[].children）
  jump X                       -> jump_label   (labelName=X)
  "旁白"                        -> narrate      (text=反转义后的原文)
  其他一切（$、voice、对白、scene/hide、return、注释…）-> raw_script（原文逐字保留）

用法（无参数，幂等）：
  python tools/story_to_blocks.py [--dry]
写回前把旧 project.fluff.json 备份到 snapshots/final3_<日期>_before/。
"""
import io
import json
import os
import re
import shutil
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RPY = os.path.join(ROOT, "game", "vn3_story.rpy")
PROJ = os.path.join(ROOT, "project.fluff.json")

LABEL_RE = re.compile(r"^label\s+(\S+)\s*:\s*$")
STR_LIT_RE = re.compile(r'^"(?:[^"\\]|\\.)*"$')
MENU_OPT_RE = re.compile(r'^"((?:[^"\\]|\\.)*)"\s*:\s*(?:#.*)?$')


def unescape_rpy(inner: str) -> str:
    """把 rpy 字符串字面量内部转成真文本（\\" -> \"，\\\\ -> \\，\\n -> 换行）。"""
    out = []
    i = 0
    while i < len(inner):
        c = inner[i]
        if c == "\\" and i + 1 < len(inner):
            n = inner[i + 1]
            if n == "n":
                out.append("\n")
            elif n == "t":
                out.append("\t")
            elif n == '"':
                out.append('"')
            elif n == "\\":
                out.append("\\")
            else:
                out.append("\\" + n)
            i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def escape_rpy(text: str) -> str:
    """与 FluffVN compiler_rpy.dart _escapeText 同口径。"""
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


class Conv:
    def __init__(self, sid):
        self.sid = sid
        self.n = 0

    def bid(self):
        self.n += 1
        return "b-%s-%03d" % (self.sid, self.n)

    def blk(self, btype, params, children=None):
        return {
            "id": self.bid(),
            "type": btype,
            "params": params,
            "children": children or [],
            "locked": False,
        }


def indent_of(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def parse_script(lines, i, indent, conv):
    """解析 [i, ...) 中缩进 >= indent 的语句，遇到更浅缩进停止。"""
    out = []
    n = len(lines)
    while i < n:
        raw = lines[i]
        if raw.strip() == "":
            i += 1
            continue
        ind = indent_of(raw)
        if ind < indent:
            break
        if ind > indent:
            # 不该出现：比当前层更深却不在块的子体里。降级为 raw_script 保底（带原文缩进差）。
            out.append(conv.blk("raw_script", {"text": raw.strip()}))
            i += 1
            continue
        s = raw.strip()

        # ---- label ----
        m = re.match(r"^label\s+([A-Za-z0-9_]+)\s*:(.*)$", s)
        if m:
            i += 1
            children, i = collect_children(lines, i, indent, conv)
            # FluffVN 编译器对 label_mark 不输出 children（积木定义无 hasChildren），
            # 这里把子行提升为同级积木：Ren'Py 里 label 后空块也合法，语义等价。
            out.append(conv.blk("label_mark", {"name": m.group(1)}, []))
            out.extend(children)
            continue

        # ---- menu ----
        if s == "menu:":
            i += 1
            i, options = parse_menu(lines, i, indent, conv)
            out.append(conv.blk("menu", {"options": options}, []))
            continue

        # ---- if / elif / else ----
        if s.startswith("if ") and s.endswith(":"):
            cond = s[3:-1].strip()
            i += 1
            children, i = collect_children(lines, i, indent, conv)
            out.append(conv.blk("if_expr", {"condition": cond}, children))
            continue
        if s.startswith("elif ") and s.endswith(":"):
            cond = s[5:-1].strip()
            i += 1
            children, i = collect_children(lines, i, indent, conv)
            out.append(conv.blk("elif_branch", {"condition": cond}, children))
            continue
        if s == "else:":
            i += 1
            children, i = collect_children(lines, i, indent, conv)
            out.append(conv.blk("else_branch", {}, children))
            continue

        # ---- jump ----
        m = re.match(r"^jump\s+([A-Za-z0-9_]+)\s*(?:#.*)?$", s)
        if m:
            out.append(conv.blk("jump_label", {"labelName": m.group(1)}))
            i += 1
            continue

        # ---- return：用 raw_command（编译器认它收尾，避免再补一条兜底 return）----
        if s == "return" or s.startswith("return "):
            out.append(conv.blk("raw_command", {"line": s}))
            i += 1
            continue

        # ---- 旁白 ----
        if STR_LIT_RE.match(s):
            inner = s[1:-1]
            text = unescape_rpy(inner)
            if escape_rpy(text) == inner:
                out.append(conv.blk("narrate", {"text": text}))
                i += 1
                continue

        # ---- 其他：raw_script 原文保留 ----
        out.append(conv.blk("raw_script", {"text": s}))
        i += 1
    return out, i


def collect_children(lines, i, parent_indent, conv):
    """如果下一条非空行缩进 > parent_indent，解析为子块并返回 (孩子, 新游标)。"""
    n = len(lines)
    j = i
    while j < n and lines[j].strip() == "":
        j += 1
    if j < n and indent_of(lines[j]) > parent_indent:
        return parse_script(lines, i, indent_of(lines[j]), conv)
    return [], i


def parse_menu(lines, i, menu_indent, conv):
    """解析 menu: 之后的选项（"文字": + 缩进子体）。"""
    n = len(lines)
    options = []
    # 先找第一个非空行的缩进作为选项层
    j = i
    while j < n and lines[j].strip() == "":
        j += 1
    if j >= n or indent_of(lines[j]) <= menu_indent:
        return i, options
    opt_indent = indent_of(lines[j])
    k = i
    while k < n:
        raw = lines[k]
        if raw.strip() == "":
            k += 1
            continue
        ind = indent_of(raw)
        if ind < opt_indent:
            break
        if ind > opt_indent:
            # 不该出现：选项体没有挂在选项下
            k += 1
            continue
        s = raw.strip()
        m = MENU_OPT_RE.match(s)
        if not m:
            # 非选项行（如旁白 caption）——menu 积木不支持，降级：丢弃并告警由调用方统计
            raise ValueError("menu 中出现非选项行: %r" % s)
        text_inner = m.group(1)
        text = unescape_rpy(text_inner)
        if escape_rpy(text) != text_inner:
            raise ValueError("menu 选项文字反转义不闭合: %r" % s)
        k += 1
        children, k = collect_children(lines, k, ind, conv)
        options.append({"text": text, "children": children})
    return k, options


def clean_label_suffix(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "_", name)


def main():
    dry = "--dry" in sys.argv
    with io.open(RPY, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    with io.open(PROJ, "r", encoding="utf-8") as f:
        proj = json.load(f)

    # 顶格 label 切场景
    starts = [(i, LABEL_RE.match(l).group(1)) for i, l in enumerate(lines) if LABEL_RE.match(l)]
    scenes_by_suffix = {}
    for sc in proj["scenes"]:
        scenes_by_suffix[clean_label_suffix(sc["name"])] = sc

    report = []
    matched = 0
    for si, (start, label) in enumerate(starts):
        end = starts[si + 1][0] if si + 1 < len(starts) else len(lines)
        suffix = label.split("_", 2)[2] if label.count("_") >= 2 else label
        sc = scenes_by_suffix.get(suffix)
        if sc is None:
            report.append(("UNMATCHED", label))
            continue
        conv = Conv(sc["id"].replace("sc-", ""))
        body = lines[start + 1:end]
        blocks, _ = parse_script(body, 0, 4, conv)
        sc["script"] = blocks
        matched += 1
        report.append(("OK", sc["id"], len(blocks)))

    for r in report:
        print(r)
    print("matched scenes: %d / %d" % (matched, len(proj["scenes"])))
    if matched != len(proj["scenes"]):
        print("场景数不匹配，终止写入")
        sys.exit(1)
    if dry:
        print("dry-run，不写回")
        return

    snap = os.path.join(ROOT, "snapshots", "final3_%s_before" % time.strftime("%Y%m%d"), "project.fluff.json")
    os.makedirs(os.path.dirname(snap), exist_ok=True)
    if not os.path.exists(snap):
        shutil.copy2(PROJ, snap)
        print("已备份旧 project.fluff.json ->", snap)
    with io.open(PROJ, "w", encoding="utf-8", newline="\n") as f:
        json.dump(proj, f, ensure_ascii=False, indent=2)
    print("已写回", PROJ, os.path.getsize(PROJ), "bytes")


if __name__ == "__main__":
    main()