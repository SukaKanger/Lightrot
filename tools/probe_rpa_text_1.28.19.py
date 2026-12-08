# ============================================================================
# SUPERSEDED by 1.28.21 -- superseded by 1.28.21, kept for rollback.
# 本旧脚本已被 1.28.21 版本取代；活跃脚本: probe_rpa_text_1.28.21.py。
# 本文件仅作回滚留档, 禁止在出包流程中调用; 内部版本串保持 1.28.19 原样未改。
# ============================================================================
# -*- coding: utf-8 -*-
"""
1.28.19 新文案 rpa 探针（只读，不改产物）。
解析 RPA-3.0 索引（含 XOR 解混淆 + prefix 拼接 + zlib 解压），
在 win / linux scripts.rpa 全量 entry 内 grep 指定模式：
  必须命中: CharlieWalter / MIT License
  必须 0 命中: V1.0.0 Beta / 条款待补
用法: python probe_rpa_text_1.28.19.py <scripts.rpa> <tag>
"""
import sys, os, zlib, pickle, re

HIT = ["CharlieWalter", "MIT License"]
MISS = ["V1.0.0 Beta", "条款待补"]


def read_index(data):
    header = data[:40]
    offset = int(header[8:24], 16)
    key = int(header[25:33], 16)
    index = pickle.loads(zlib.decompress(data[offset:]))
    for k in list(index.keys()):
        t = index[k][0]
        if len(t) == 2:
            index[k] = [(o ^ key, d ^ key) for o, d in index[k]]
        else:
            index[k] = [(o ^ key, d ^ key, s if isinstance(s, bytes) else s.encode("latin-1"))
                        for o, d, s in index[k]]
    return index


def read_entry(data, entry):
    # RPA-3.0 条目为原始存储（索引本身 zlib 压缩，条目 blob 不压缩）。
    if len(entry) == 3:
        o, d, prefix = entry
        return prefix + data[o:o + d]
    o, d = entry
    return data[o:o + d]


def main():
    rpa, tag = sys.argv[1], sys.argv[2]
    data = open(rpa, "rb").read()
    index = read_index(data)
    print(f"[{tag}] {os.path.basename(rpa)}  entries={len(index)}")

    blobs = {}
    for name, entries in sorted(index.items()):
        try:
            blobs[name] = read_entry(data, entries[0])
        except Exception as e:
            print(f"  !! 解压失败 {name}: {e}")

    for pat in HIT + MISS:
        hits = []
        for name, blob in blobs.items():
            if pat.encode("utf-8") in blob:
                hits.append(name)
        status = "HIT " if (pat in HIT) == bool(hits) else ("MISS" if not hits else "UNEXPECTED")
        expect = "应命中" if pat in HIT else "应 0 命中"
        print(f"  [{status}] 模式={pat!r} ({expect})  命中 {len(hits)} 条: {hits}")

    # 抽 about / notice 内命中片段原文
    for name in sorted(blobs):
        if "about" in name or "notice" in name:
            text = blobs[name].decode("utf-8", "replace")
            for pat in HIT:
                if pat.encode("utf-8") in blobs[name]:
                    for m in re.finditer(re.escape(pat), text):
                        s = max(0, m.start() - 60)
                        e = min(len(text), m.end() + 80)
                        snip = text[s:e].replace("\n", " / ")
                        print(f"  片段 {name} :: ...{snip}...")

    # 旧串片段（若有，打印上下文）
    for name, blob in blobs.items():
        for pat in MISS:
            if pat.encode("utf-8") in blob:
                text = blob.decode("utf-8", "replace")
                m = re.search(re.escape(pat), text)
                s = max(0, m.start() - 60)
                e = min(len(text), m.end() + 60)
                print(f"  !! 残留 {pat!r} @ {name}: ...{text[s:e].replace(chr(10),' / ')}...")


if __name__ == "__main__":
    main()
