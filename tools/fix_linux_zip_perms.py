# -*- coding: utf-8 -*-
"""
fix_linux_zip_perms.py
----------------------
Ren'Py Linux 包在 Windows 侧打 zip 时会丢失 Unix 可执行位（基线实证：3744 entries
external_attr 全 0）。本脚本在**不重新压缩内容**的前提下逐 entry 重建 zip：
  - 目录项：保留尾斜杠，Unix mode 0o040755
  - 可执行条目（.sh / .so* / lib 下无扩展名启动器与 python 工具）：0o100755
  - 普通文件：0o100644
  - 保留 entry 顺序、压缩方式、日期时间。

用法：
  python fix_linux_zip_perms.py <in.zip> <out.zip> [--report]

说明：
  - 不修改 in.zip；out.zip 与 in.zip 条目一一对应。
  - --report 打印每个 entry 的 Unix mode 分类摘要（不逐行刷 3000+ 条目）。
  - 1.28.21 出包固定工序：distribute 出 linux 产物 -> 本脚本修权限 -> 校验 755/644。
"""
import sys
import os
import stat
import zipfile

EXEC_BASENAMES = {"python", "pythonw", "zsync", "zsyncmake", "LIGHTROT"}


def classify(name: str):
    """返回 (kind, mode)。kind: dir / exe / file。"""
    if name.endswith("/"):
        return "dir", 0o040755
    base = name.rsplit("/", 1)[-1]
    if name.endswith(".sh"):
        return "exe", 0o100755
    if base.endswith(".so") or ".so." in base:
        return "exe", 0o100755
    # Ren'Py linux 原生目录：lib/py3-linux-x86_64/ 下无扩展名的可执行程序
    if "/lib/py3-linux-x86_64/" in name and "." not in base:
        return "exe", 0o100755
    if base in EXEC_BASENAMES:
        return "exe", 0o100755
    return "file", 0o100644


def build_attr(mode: int) -> int:
    return mode << 16


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    in_zip, out_zip = argv[1], argv[2]
    report = "--report" in argv

    if not os.path.isfile(in_zip):
        print(f"[ERR] input not found: {in_zip}")
        return 1

    counts = {"dir": 0, "exe": 0, "file": 0}
    exe_entries = []
    sample_files = []

    with zipfile.ZipFile(in_zip, "r") as zin:
        infos = zin.infolist()
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zout:
            for old in infos:
                kind, mode = classify(old.filename)
                counts[kind] += 1
                data = zin.read(old.filename)

                new = zipfile.ZipInfo(old.filename, date_time=old.date_time)
                new.compress_type = old.compress_type
                new.create_system = 3  # Unix，告知读取方 high 16 位是 Unix mode
                new.external_attr = build_attr(mode)
                new.internal_attr = old.internal_attr
                new.comment = old.comment

                zout.writestr(new, data)

                if kind == "exe":
                    exe_entries.append((old.filename, oct(mode)))
                elif kind == "file" and len(sample_files) < 5:
                    sample_files.append((old.filename, oct(mode)))

    print(f"[OK] {in_zip}")
    print(f"     -> {out_zip}")
    print(f"     entries: dir={counts['dir']} exe={counts['exe']} file={counts['file']}")

    if report:
        print("\n=== executable entries (expect 755) ===")
        for n, m in exe_entries:
            print(f"  {m}  {n}")
        print("\n=== sample regular files (expect 644) ===")
        for n, m in sample_files:
            print(f"  {m}  {n}")

    # 回读校验
    with zipfile.ZipFile(out_zip, "r") as zchk:
        bad = []
        for i in zchk.infolist():
            mode = i.external_attr >> 16
            kind, want = classify(i.filename)
            if mode != want:
                bad.append((i.filename, oct(mode), oct(want)))
        if bad:
            print("\n[FAIL] mode mismatch:")
            for row in bad:
                print("  ", row)
            return 1
        print("\n[VERIFY] all entries mode match expectation.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
