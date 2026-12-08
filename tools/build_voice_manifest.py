#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》配音台词清单生成 / 校验器（配音清单生成逻辑的单一真源）。

背景：
  旧清单由一次性临时脚本从主稿提取，speaker 判定口径与 import_manuscript.js
  同样偏松——句首出现角色名、句中任意位置有冒号就绑 speaker 并挂配音，
  把第三人称叙述句（如「陈朗的第一句话是：…」「宋辞的账本一页分三栏：…」）
  误判成角色台词。

口径（与 tools/import_manuscript.js 的 classifySpeaker、tools/voice_parse_rules.py
完全一致）：一行正文只有在「句首角色名 + 明确对白格式」时才算台词：
  A. 名字：台词（全/半角冒号；名字与冒号之间允许一个动作括注（…））
  B. 名字「台词」/ 名字"台词"（紧跟开引号）
  其余一律旁白：不绑 speaker、不挂 voice。

用法：
  python tools/build_voice_manifest.py --audit                # 只出审计表与报告，不改 CSV
  python tools/build_voice_manifest.py --audit --apply       # 按判定清洗 CSV：旁白行清空 speaker/tag/建议音频
  python tools/build_voice_manifest.py --audit --out-dir qa\\voice_audit_12821_<ts>
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANUSCRIPT = r"C:\Users\Administrator\Doubao\chats\2026-11-21\new-chat\VN3_文稿收口_20261122\光蚀之处_交付_2026-11-22\00_主稿_manuscript_full.md"
CSV_PATH = os.path.join(ROOT, "design", "44_配音台词清单_v0.1.csv")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voice_parse_rules import match_speaker, MAIN_SPEAKERS  # noqa: E402

PUNCT = "，。！？、：；“”‘’…—·（）()《》〈〉「」\"'!?,.:;"
HEAD_RE = re.compile(r"^(#{2,3})\s+(CH[\w-]+)(?:\s+(.*))?$")
COND_RE = re.compile(r"^（(?:若|否则)")


def norm(s: str) -> str:
    s = (s or "").replace("%%", "%")
    for ch in PUNCT:
        s = s.replace(ch, "")
    return re.sub(r"\s+", "", s)


def load_manuscript_nodes() -> dict[str, list[str]]:
    with open(MANUSCRIPT, encoding="utf-8") as f:
        raw = [l.rstrip("\n") for l in f]
    heads = []
    for i, line in enumerate(raw):
        m = HEAD_RE.match(line)
        if m:
            heads.append({"line": i, "id": m[2]})
    nodes: dict[str, list[str]] = {}
    for idx, h in enumerate(heads):
        nxt = heads[idx + 1]["line"] if idx + 1 < len(heads) else len(raw)
        nodes.setdefault(h["id"], []).extend(raw[h["line"] + 1:nxt])
    return nodes


def source_candidates(nodes: dict[str, list[str]], chapter: str) -> list[tuple[str, str]]:
    pool = [(chapter, x) for x in nodes.get(chapter, [])]
    if not pool:
        pref = chapter.split("-")[0]
        for nid, body in nodes.items():
            if nid.startswith(pref):
                pool += [(nid, x) for x in body]
    return pool


def _remainder(line: str) -> str:
    """取对白行第一个冒号后的正文（配角行同理）。"""
    for sep in ("：", ":"):
        if sep in line:
            return line.split(sep, 1)[1]
    return ""


def find_source(nodes, chapter: str, text: str):
    nt = norm(text)
    if not nt:
        return None, "empty"
    exact, contain_long, contain_short = [], [], []
    short = len(nt) <= 4
    for nid, line in source_candidates(nodes, chapter):
        nl = norm(line)
        if not nl:
            continue
        rem = norm(_remainder(line))
        if nl == nt or rem == nt:
            exact.append((nid, line))
            continue
        # 长句：整行或冒号后文包含即可
        if (nt in nl or nt in rem) and len(nt) > 4:
            contain_long.append((nid, line))
        # 短句：只允许命中「对白行的冒号后文」，避免错配进第三人称叙述整行
        elif short and nt in rem and match_speaker(line):
            contain_short.append((nid, line))
    if exact:
        return exact[0], "exact"
    pool = contain_long or contain_short
    if pool:
        pool.sort(key=lambda x: len(norm(x[1])))
        return pool[0], "contain"
    return None, "no_match"


def classify_source(line: str) -> str:
    """返回 dialog_keep / cond_keep / narration_demote / action_colon_demote。"""
    if COND_RE.match(line.strip()):
        return "cond_keep"  # 条件/否则括注内对白：引擎落 if 块旁白文本，本就不挂 voice
    if match_speaker(line):
        return "dialog_keep"
    # 名字 + 叙述/动作短语 + 冒号：白名单外，按规则收紧归旁白
    for name, _ in sorted(MAIN_SPEAKERS, key=lambda x: len(x[0]), reverse=True):
        if line.strip().startswith(name):
            rest = line.strip()[len(name):]
            if "：" in rest or ":" in rest:
                return "action_colon_demote"
            return "narration_demote"
    return "narration_demote"


DEMOTE_VERDICTS = {"narration_demote", "action_colon_demote", "extra_demote"}

# 人工回源复核确认的额外降级行：主稿对应行是第三人称叙述或配角旁白，
# 因 CSV 台词为节选/改写变体，自动匹配未命中，按确认结论一并清出 speaker/voice。
EXTRA_DEMOTE = {
    "1075": "记事本旁白（菜单罗列），非角色台词",
    "1128": "白名单外动作短语+冒号（林默回：…），按规则收紧归旁白",
    "1092": "第三人称叙述（把两种纸条并排看…），非角色台词",
    "1289": "配角旁白行（宿管：帽子摘了…），误绑主角",
    "1290": "配角旁白行（宿管：帽子摘了…），误绑主角（重复行）",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audit", action="store_true", help="执行全量审计")
    ap.add_argument("--apply", action="store_true", help="把判定结果写回 CSV（旁白行清空 speaker/tag/音频）")
    ap.add_argument("--out-dir", default=os.path.join(ROOT, "qa", "voice_audit_work"))
    args = ap.parse_args()

    nodes = load_manuscript_nodes()
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    results = []
    for r in rows:
        src, how = find_source(nodes, r["章节"], r["台词"])
        verdict = "unmatched_keep"
        source = ""
        if src:
            nid, line = src
            source = f"{nid}: {line[:50]}"
            verdict = classify_source(line)
        if r["序号"] in EXTRA_DEMOTE:
            verdict = "extra_demote"
            source = EXTRA_DEMOTE[r["序号"]]
        results.append({"row": r, "verdict": verdict, "source": source, "match": how})

    hits = [x for x in results if x["verdict"] in DEMOTE_VERDICTS]
    summary = {
        "csv_rows": len(rows),
        "dialog_keep": sum(x["verdict"] == "dialog_keep" for x in results),
        "cond_keep": sum(x["verdict"] == "cond_keep" for x in results),
        "narration_demote": sum(x["verdict"] == "narration_demote" for x in results),
        "action_colon_demote": sum(x["verdict"] == "action_colon_demote" for x in results),
        "extra_demote": sum(x["verdict"] == "extra_demote" for x in results),
        "unmatched_keep": sum(x["verdict"] == "unmatched_keep" for x in results),
        "total_demote": len(hits),
    }

    os.makedirs(args.out_dir, exist_ok=True)
    # 命中清单（审计表）
    hit_csv = os.path.join(args.out_dir, "manifest_audit_hits.csv")
    with open(hit_csv, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["序号", "章节", "原speaker", "角色tag", "台词前20字", "判定", "来源行", "匹配方式"])
        for x in hits:
            r = x["row"]
            w.writerow([r["序号"], r["章节"], r["角色"], r["角色tag"], r["台词"][:20],
                        x["verdict"], x["source"], x["match"]])

    if args.apply:
        cleared = 0
        for x in results:
            if x["verdict"] not in DEMOTE_VERDICTS:
                continue
            r = x["row"]
            r["角色"] = ""
            r["角色tag"] = ""
            r["建议音频"] = ""
            r["状态"] = "旁白·不配音（解析规则收紧 v0.2）"
            cleared += 1
        with open(CSV_PATH, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, lineterminator="\r\n")
            w.writeheader()
            w.writerows(rows)
        summary["cleared_rows"] = cleared

    with open(os.path.join(args.out_dir, "manifest_audit_summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("hit_list:", hit_csv)
    return 0


if __name__ == "__main__":
    sys.exit(main())
