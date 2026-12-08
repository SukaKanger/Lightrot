# -*- coding: utf-8 -*-
"""
VN3 C-P1 静态门禁：旁白行禁止挂 voice。

口径复用 tools/voice_parse_rules.py 的 match_speaker 规则（角色名 + 冒号/开引号
才算对白）；本脚本在 rpy 稿本侧配对 `voice "..."` 与其后第一条 say：
  - 角色 say（SPEAKER_VARS 前缀）→ 放行，rule=matched_speaker；
  - 裸字符串旁白 → 违规，rule=narration，退出码非 0，阻断出包；
  - 探针桩（zzqa_*）单独记 rule=probe_stub，不计入正文违规。

输出：
  qa/fix_abcd_<ts>/LOGS/voice_audit_C.jsonl 追加 source=rpy 静态行；
  qa/fix_abcd_<ts>/LOGS/voice_static_summary.json 汇总计数。

用法：python audit_voice_narration.py [--project ROOT]
退出码：正文旁白挂 voice 数 > 0 → 1，否则 0。
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import sys
import datetime

SPEAKER_VARS = {
    "vn3_linmo": "linmo", "linmo": "linmo",
    "ziyu": "ziyu", "chenlang": "chenlang", "songci": "songci",
    "fangyuan": "fangyuan", "linyuan": "linyuan",
    "principal": "principal", "zheng": "zheng",
}

SKIP = {"if", "elif", "else", "jump", "scene", "hide", "show", "play", "stop",
        "voice", "menu", "call", "return", "label", "with", "queue", "image",
        "define", "default", "screen", "textbutton", "text", "null", "bar",
        "use", "action", "style", "xsize", "selected", "variant",
        "sensitive", "idle", "hover", "insensitive"}

voice_re = re.compile(r'^\s*voice\s+"([^"]+)"')
dialog_re = re.compile(r'^\s*([A-Za-z_][A-Za-z0-9_]*)(?:\s+([A-Za-z_][A-Za-z0-9_]*))?\s+"(.*)"\s*$')
narr_re = re.compile(r'^\s*"(.*)"\s*$')


def classify_audio_suffix(audio_path: str, speaker_id: str) -> str:
    """返回 suffix_mismatch / suffix_ok：文件名末段应含角色 id。"""
    base = os.path.splitext(os.path.basename(audio_path))[0]
    tail = base.split("_")[-1]
    return "suffix_ok" if speaker_id and speaker_id in base else "suffix_mismatch"


def scan_file(path: str, rel: str, rows: list, is_probe: bool) -> dict:
    stats = {"voice": 0, "dialog": 0, "narration": 0, "narration_voice": 0, "suffix_bad": 0}
    lines = io.open(path, encoding="utf-8").read().split("\n")
    pend: list[str] = []
    for idx, line in enumerate(lines, start=1):
        v = voice_re.match(line)
        if v:
            pend.append(v.group(1))
            stats["voice"] += 1
            continue
        s = line.strip()
        if s == "" or s.startswith("#") or s.startswith("$"):
            continue
        first = s.split()[0].rstrip(":") if s.split() else ""
        if first in SKIP:
            continue
        dm = dialog_re.match(line)
        if dm and dm.group(1) in SPEAKER_VARS:
            sid = SPEAKER_VARS[dm.group(1)]
            for ap in pend:
                suffix_rule = classify_audio_suffix(ap, sid)
                if suffix_rule == "suffix_mismatch":
                    stats["suffix_bad"] += 1
                rows.append({
                    "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
                    "source": "rpy", "file": rel, "line": idx,
                    "speaker": sid, "injected": True, "audio_path": ap,
                    "rule": "matched_speaker", "note": suffix_rule,
                })
            stats["dialog"] += 1
            pend = []
            continue
        if narr_re.match(line):
            if pend:
                stats["narration_voice"] += len(pend)
                for ap in pend:
                    rows.append({
                        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
                        "source": "rpy", "file": rel, "line": idx,
                        "speaker": None, "injected": False, "audio_path": ap,
                        "rule": "probe_stub" if is_probe else "narration",
                        "note": "voice_before_narration",
                    })
            stats["narration"] += 1
            pend = []
            continue
        pend = []
    return stats


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", default=None)
    ap.add_argument("--ts", default=None)
    ap.add_argument("--game-dir", default=None, help="覆盖 game 目录（基线快照对照用）")
    ap.add_argument("--out-jsonl", default=None, help="覆盖静态 jsonl 输出路径")
    ap.add_argument("--out-summary", default=None, help="覆盖汇总 json 输出路径")
    ap.add_argument("--label", default="after", help="before / after 对照标记")
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    root = args.project or os.path.dirname(here)
    game_dir = args.game_dir or os.path.join(root, "game")

    if args.out_jsonl and args.out_summary:
        deliver = os.path.dirname(args.out_jsonl)
    else:
        ts = args.ts
        if ts is None:
            try:
                with open(os.path.join(root, "qa", "fix_abcd_ts.txt"), encoding="utf-8") as f:
                    ts = f.read().replace("﻿", "").strip()
            except Exception:
                ts = ""
        deliver = os.path.join(root, "qa", "fix_abcd_" + ts, "LOGS") if ts else os.path.join(root, "qa", "fix_abcd_unknown", "LOGS")
    os.makedirs(deliver, exist_ok=True)

    rows: list[dict] = []
    total = {"voice": 0, "dialog": 0, "narration": 0, "narration_voice": 0, "suffix_bad": 0}
    probe_narration_voice = 0
    body_narration_voice = 0

    for dirpath, _dirs, files in os.walk(game_dir):
        for fn in sorted(files):
            if not fn.endswith(".rpy"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root)
            is_probe = fn.startswith("zzqa_")
            st = scan_file(full, rel, rows, is_probe)
            for k in total:
                total[k] += st[k]
            if is_probe:
                probe_narration_voice += st["narration_voice"]
            else:
                body_narration_voice += st["narration_voice"]

    # 静态行写入 jsonl（追加；运行时行由探针后续追加）
    jsonl_path = args.out_jsonl or os.path.join(deliver, "voice_audit_C.jsonl")
    with io.open(jsonl_path, "a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    summary = {
        "label": args.label,
        "checked_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "game_dir": game_dir,
        "total_voice": total["voice"],
        "total_dialog": total["dialog"],
        "total_narration": total["narration"],
        "body_narration_voice": body_narration_voice,
        "probe_narration_voice": probe_narration_voice,
        "suffix_mismatch": total["suffix_bad"],
        "body_violation_count": body_narration_voice,
        "gate_pass": body_narration_voice == 0,
    }
    summary_path = args.out_summary or os.path.join(deliver, "voice_static_summary.json")
    io.open(summary_path, "w", encoding="utf-8").write(
        json.dumps(summary, ensure_ascii=False, indent=2))
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if body_narration_voice == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
