#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》全量本地配音生成器（BreezeTTS 2 / CUDA）

原则：
- 只用本地 BreezeTTS 2，不碰云端。
- 林默 661 条不配音；其余 7 角色 1,799 条。
- 按“角色 + 建议情绪”分批，同一批内用同一个 voice_ref / instruct / seed。
- 先生成 24 kHz WAV，再统一转 48 kHz 单声道 OGG（峰值 -3 dBFS 左右）。
- 可断点续跑：已有合格 OGG 的行跳过；组内重跑会覆盖该组 raw。

用法：
  python tools/generate_voice_full.py --dry-run
  python tools/generate_voice_full.py --roles 郑老师
  python tools/generate_voice_full.py
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from collections import OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(r"L:\AI\FurryVN\VN3_光蚀之处")
GAME = ROOT / "game"
CSV_PATH = ROOT / "design" / "44_配音台词清单_v0.1.csv"
BREEZE = Path(r"C:\Users\Administrator\Doubao\chats\2026-11-17\new-chat-5\BreezeTTS")
CLI = BREEZE / "bin" / "audiocpp_cli.exe"
MODEL = BREEZE / "breeze-tts-2-q8_0.gguf"
FFMPEG = Path(r"C:\Users\Administrator\tools\ffmpeg\x\ffmpeg-9.0.2-essentials_build\bin\ffmpeg.exe")
FFPROBE = Path(r"C:\Users\Administrator\tools\ffmpeg\x\ffmpeg-9.0.2-essentials_build\bin\ffprobe.exe")
RAW_ROOT = ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261123_全量_raw"
LOG_ROOT = ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261123_全量_logs"
STATUS_PATH = ROOT / "design" / "44_配音生成账_20261123.json"
REPORT_PATH = ROOT / "design" / "44_配音生成报告_20261123.md"
COMFY_QUEUE = "http://127.0.0.1:8188/queue"
COMFY_FREE = "http://127.0.0.1:8188/free"

ROLES = OrderedDict({
    "郑老师": {
        "tag": "zheng",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261122" / "试音_郑老师_01.wav",
        "ref_text": "留。",
        "instruct": "中年教师，干直课堂腔，语速中等，句尾收住，不朗读腔，不播音腔",
        "seed": 20261127,
    },
    "贺明远": {
        "tag": "principal",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261123_克隆验收" / "参考" / "锚点_贺明远_B.wav",
        "ref_text": "我记这些，不是因为我狠。是因为账要有数。……人可以说谎，账不会。",
        "instruct": "45到50岁校长，冷、薄、慢，中年男中音偏冷薄，句尾下沉，不怒自威，不靠吼，不低音炮，不纪录腔",
        "seed": 20261136,
    },
    "林渊": {
        "tag": "linyuan",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261122" / "试音_林渊_01.wav",
        "ref_text": "路线是我选的。选错了，不赖路。",
        "instruct": "青年男声，低沉压嗓，克制，收着说，不全程低音炮，不播音腔",
        "seed": 20261125,
    },
    "方远": {
        "tag": "fangyuan",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261122" / "试音_方远_01.wav",
        "ref_text": "数据不会骗人。人会。",
        "instruct": "年轻男声，平直库存表腔，数字句清楚，情感句短，不拖腔，不播音腔",
        "seed": 20261124,
    },
    "周叙": {
        "tag": "ziyu",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261122" / "试音_周叙_01.wav",
        "ref_text": "转学生。为什么来我们学校？",
        "instruct": "年轻男声，礼貌克制，吐字清楚，交底时尾音下沉，崩溃不靠破嗓，不播音腔",
        "seed": 20261122,
    },
    "宋辞": {
        "tag": "songci",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261123_克隆验收" / "参考" / "锚点_宋辞_C.wav",
        "ref_text": "求来的都不准。准的是看出来的。……你别回头。",
        "instruct": "17到18岁病弱文学社男生，薄、轻，气声包字，语速慢，断句多，不女化，不朗诵腔",
        "seed": 20261134,
    },
    "陈朗": {
        "tag": "chenlang",
        "ref": ROOT / "design" / "试音" / "outbox" / "BreezeTTS_20261123_克隆验收" / "参考" / "锚点_陈朗_B.wav",
        "ref_text": "新来的，规矩——最后一块归跑得最快的！……看什么？我又没说不给你留。",
        "instruct": "16到17岁大型犬系体育生，明亮偏高的少年男中音，语速快，句子连珠炮，句尾自然上扬，不低音炮，不奶音",
        "seed": 20261130,
    },
})

EMOTION_HINT = {
    "日常": "日常态，放松自然，像当场说话",
    "问句/试探": "问句语气，试探，不逼问，句尾别飘",
    "低声/压情绪": "压低音量，情绪压住，不吼，气口真实",
    "强语气": "语气加重，句子短促，别喊口号",
    "迟疑/压低": "迟疑半拍，压低，像话没说完",
    "强语气转压低": "先强后压，尾音收住，别拖",
}


def log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def read_rows() -> list[dict]:
    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def safe_text(s: str) -> str:
    s = s.replace("\r", " ").replace("\n", " ").strip()
    s = re.sub(r"[ \t]+", " ", s)
    return s


def comfy_state() -> tuple[int, int]:
    try:
        with urllib.request.urlopen(COMFY_QUEUE, timeout=4) as r:
            data = json.load(r)
        return len(data.get("queue_running", [])), len(data.get("queue_pending", []))
    except Exception:
        return 0, 0


def free_vram_mb() -> int:
    out = subprocess.check_output(
        ["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"],
        text=True,
        encoding="utf-8",
        errors="ignore",
    ).strip().splitlines()[0]
    return int(out.strip())


def ensure_vram(min_free_mb: int = 6000, wait_s: int = 30) -> None:
    """不杀 ComfyUI；只在它空闲时请求卸载模型，等显存够再跑。"""
    while True:
        running, pending = comfy_state()
        free = free_vram_mb()
        if running == 0 and pending == 0 and free < min_free_mb:
            try:
                req = urllib.request.Request(
                    COMFY_FREE,
                    data=json.dumps({"unload_models": True, "free_memory": True}).encode(),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                urllib.request.urlopen(req, timeout=8).read()
                log(f"ComfyUI 空闲，已请求卸载模型；显存 {free} MiB")
            except Exception as e:
                log(f"请求 ComfyUI 卸载失败（忽略）：{e}")
            time.sleep(5)
            continue
        if running or pending:
            log(f"ComfyUI 还在跑（running={running}, pending={pending}），等它结束；当前空闲 {free} MiB")
            time.sleep(wait_s)
            continue
        if free >= min_free_mb:
            log(f"显存就绪：{free} MiB 空闲")
            return
        log(f"显存不足（{free} MiB），等待 {wait_s}s")
        time.sleep(wait_s)


def run_cmd(args: list[str], log_path: Path, timeout: int = 3600) -> subprocess.CompletedProcess:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("w", encoding="utf-8", errors="replace") as f:
        f.write(" ".join(args) + "\n\n")
        f.flush()
        p = subprocess.run(args, stdout=f, stderr=subprocess.STDOUT, timeout=timeout)
    return p


def probe_ogg(path: Path) -> dict:
    out = subprocess.check_output(
        [str(FFPROBE), "-v", "error", "-show_entries",
         "stream=codec_name,sample_rate,channels", "-show_entries",
         "format=duration,size", "-of", "json", str(path)],
        text=True, encoding="utf-8", errors="replace",
    )
    data = json.loads(out)
    st = (data.get("streams") or [{}])[0]
    fm = data.get("format") or {}
    return {
        "codec": st.get("codec_name"),
        "sample_rate": int(st.get("sample_rate") or 0),
        "channels": int(st.get("channels") or 0),
        "duration": float(fm.get("duration") or 0),
        "size": int(fm.get("size") or 0),
    }


def convert(raw: Path, out: Path, log_path: Path) -> dict:
    out.parent.mkdir(parents=True, exist_ok=True)
    af = (
        "highpass=f=55,"
        "equalizer=f=3200:t=q:w=1:g=-1.5,"
        "equalizer=f=4800:t=q:w=1:g=-2,"
        "deesser=i=0.25,"
        "acompressor=threshold=-18dB:ratio=2:attack=10:release=100,"
        "alimiter=limit=0.707945"
    )
    args = [
        str(FFMPEG), "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(raw), "-ar", "48000", "-ac", "1", "-af", af,
        "-c:a", "libopus", "-b:a", "96k", str(out),
    ]
    p = run_cmd(args, log_path, timeout=120)
    if p.returncode != 0 or not out.exists() or out.stat().st_size < 1000:
        raise RuntimeError(f"ffmpeg 失败: {raw} -> {out}")
    info = probe_ogg(out)
    if info["codec"] != "opus" or info["sample_rate"] != 48000 or info["channels"] != 1 or info["duration"] < 0.3:
        raise RuntimeError(f"OGG 验收失败: {out} {info}")
    return info


def status_write(status: dict) -> None:
    STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATUS_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(status, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(STATUS_PATH)


def dry_run(rows: list[dict], roles: list[str]) -> None:
    print(f"rows total={len(rows)}, voiced={sum(1 for r in rows if r['角色'] in roles)}")
    for role in roles:
        rr = [r for r in rows if r['角色'] == role]
        by = defaultdict(list)
        for r in rr:
            by[r.get("建议情绪", "")].append(r)
        print(f"\n{role}: {len(rr)} 条, ref={ROLES[role]['ref'].name}, exists={ROLES[role]['ref'].exists()}")
        for emo, group in by.items():
            print(f"  {emo or '未标'}: {len(group)}")
    print("\nall refs:")
    for role, cfg in ROLES.items():
        print(f"  {role}: {cfg['ref']} exists={cfg['ref'].exists()}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--roles", default="", help="逗号分隔；默认全部 7 个配音角色")
    ap.add_argument("--backend", default="cuda", choices=["cuda", "cpu"])
    ap.add_argument("--limit", type=int, default=0, help="只跑前 N 条（调试用）")
    args = ap.parse_args()

    for p in (CLI, MODEL, FFMPEG, FFPROBE):
        if not p.exists():
            raise SystemExit(f"缺少工具: {p}")

    rows = read_rows()
    roles = [x.strip() for x in args.roles.split(",") if x.strip()] or list(ROLES.keys())
    for role in roles:
        if role not in ROLES:
            raise SystemExit(f"未知角色: {role}")
        if not ROLES[role]["ref"].exists():
            raise SystemExit(f"缺少参考音频: {ROLES[role]['ref']}")

    # Remove 林默 regardless; don't voice protagonist.
    work_rows = [r for r in rows if r["角色"] != "林默" and r["角色"] in roles]
    if args.limit:
        work_rows = work_rows[: args.limit]

    if args.dry_run:
        dry_run(work_rows, roles)
        return 0

    RAW_ROOT.mkdir(parents=True, exist_ok=True)
    LOG_ROOT.mkdir(parents=True, exist_ok=True)
    total = len(work_rows)
    status = {
        "started_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "backend": args.backend,
        "total": total,
        "done": 0,
        "skipped": 0,
        "failed": 0,
        "current": "",
        "outputs": {},
    }
    # load previous status if resume
    if STATUS_PATH.exists():
        try:
            old = json.loads(STATUS_PATH.read_text(encoding="utf-8"))
            if old.get("outputs"):
                status["outputs"] = old["outputs"]
        except Exception:
            pass

    ensure_vram(min_free_mb=5600)

    done = 0
    skipped = 0
    failed = 0
    for role in roles:
        rr_all = [r for r in work_rows if r["角色"] == role]
        if not rr_all:
            continue
        by_emotion = defaultdict(list)
        for r in rr_all:
            by_emotion[r.get("建议情绪", "未标")].append(r)
        log(f"角色 {role}: {len(rr_all)} 条 / {len(by_emotion)} 个情绪组")

        for emo, group in by_emotion.items():
            # skip group if every final OGG is already valid
            pending = []
            for r in group:
                out = GAME / r["建议音频"]
                if out.exists() and out.stat().st_size >= 1000:
                    try:
                        info = probe_ogg(out)
                        if info["duration"] >= 0.3:
                            status["outputs"][r["序号"]] = {
                                "role": role, "emotion": emo, "out": str(out),
                                **info,
                            }
                            skipped += 1
                            continue
                    except Exception:
                        pass
                pending.append(r)
            if not pending:
                log(f"{role}/{emo}: 已齐，跳过 {len(group)} 条")
                continue
            if len(pending) < len(group):
                log(f"{role}/{emo}: 续跑，已有 {len(group)-len(pending)}，待生成 {len(pending)}")

            status["current"] = f"{role}/{emo}"
            status["done"] = skipped + done
            status["skipped"] = skipped
            status_write(status)

            gdir = RAW_ROOT / role / re.sub(r'[\\/:*?"<>|]', "_", emo or "未标")
            gdir.mkdir(parents=True, exist_ok=True)
            lines_path = gdir / "lines.txt"
            with lines_path.open("w", encoding="utf-8", newline="\n") as f:
                for r in pending:
                    f.write(safe_text(r["台词"]) + "\n")

            ensure_vram(min_free_mb=5600)
            outdir = gdir / "out"
            if outdir.exists():
                shutil.rmtree(outdir)
            outdir.mkdir(parents=True, exist_ok=True)
            manifest = gdir / "manifest.json"
            log_path = LOG_ROOT / f"{ROLES[role]['tag']}_{re.sub(r'[\\/:*?\"<>|]', '_', emo or '未标')}.log"
            instruct = ROLES[role]["instruct"] + "；" + EMOTION_HINT.get(emo, "自然表演")
            cmd = [
                str(CLI), "--task", "clon", "--family", "breeze_tts",
                "--model", str(MODEL), "--backend", args.backend,
                "--voice-ref", str(ROLES[role]["ref"]),
                "--reference-text", ROLES[role]["ref_text"],
                "--batch-text-file", str(lines_path),
                "--out-dir", str(outdir),
                "--batch-manifest-out", str(manifest),
                "--request-option", f"instruct={instruct}",
                "--request-option", f"seed={ROLES[role]['seed']}",
                "--metrics",
            ]
            log(f"{role}/{emo}: 生成 {len(pending)} 条 -> {outdir}")
            p = run_cmd(cmd, log_path, timeout=3600)
            if p.returncode != 0:
                failed += len(pending)
                status["failed"] = failed
                status_write(status)
                log(f"批次失败 rc={p.returncode}，看 {log_path}")
                return 2

            raws = sorted(outdir.glob("line_*.wav"), key=lambda x: int(re.search(r"line_(\d+)", x.name).group(1)))
            if len(raws) != len(pending):
                failed += len(pending)
                status["failed"] = failed
                status_write(status)
                log(f"输出数不对: raw={len(raws)} expected={len(pending)}")
                return 3

            for r, raw in zip(pending, raws):
                out = GAME / r["建议音频"]
                try:
                    info = convert(raw, out, LOG_ROOT / "ffmpeg.log")
                    done += 1
                    status["outputs"][r["序号"]] = {
                        "role": role, "emotion": emo, "out": str(out), **info,
                        "raw": str(raw),
                    }
                except Exception as e:
                    failed += 1
                    log(f"转换失败 {r['序号']} {r['建议音频']}: {e}")
                    status["failed"] = failed
                    status_write(status)
                    return 4
                if (done + skipped) % 10 == 0:
                    status["done"] = skipped + done
                    status["skipped"] = skipped
                    status_write(status)
                    log(f"进度 {skipped + done}/{total}（{role}/{emo}）")

            status["done"] = skipped + done
            status["skipped"] = skipped
            status["failed"] = failed
            status_write(status)
            log(f"{role}/{emo}: 完成，累计 {skipped + done}/{total}")

    status["status"] = "done" if failed == 0 else "partial"
    status["finished_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
    status["done"] = skipped + done
    status["skipped"] = skipped
    status["failed"] = failed
    status_write(status)

    # report
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_PATH.open("w", encoding="utf-8") as f:
        f.write("# VN3 全量本地配音生成报告（2026-11-23）\n\n")
        f.write(f"- 生成器：BreezeTTS 2 本地 CUDA / `{MODEL.name}`\n")
        f.write(f"- 角色：{', '.join(roles)}\n")
        f.write(f"- 目标：{total} 条；完成 {done}，续跑跳过 {skipped}，失败 {failed}\n")
        f.write(f"- 状态：`{status['status']}`\n")
        f.write("- 规格：48 kHz / 单声道 / Opus OGG / 96 kbps / 峰值限幅 -3 dBFS\n")
        f.write(f"- 明细账：`{STATUS_PATH}`\n")
        f.write("\n## 角色/情绪批次\n\n")
        for role in roles:
            f.write(f"### {role}\n\n")
            rr = [r for r in work_rows if r["角色"] == role]
            emos = defaultdict(int)
            for r in rr:
                emos[r.get("建议情绪", "未标")] += 1
            for e, n in emos.items():
                f.write(f"- {e or '未标'}：{n}\n")
            f.write("\n")
    log(f"全部完成：{skipped + done}/{total}，失败 {failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
