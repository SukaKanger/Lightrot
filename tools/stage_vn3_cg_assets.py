#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VN3《光蚀之处》CG 素材落位（幂等）。

- 源图按审定版本表拷贝/重采样到 game/images/cg/cgNN.png。
- fix 两张（CG-09、CG-21b）为 2048x1152，等比重采样回 1920x1080（Lanczos，不裁切/不改色/不加字）。
- 台账写 tools/cg_assets_manifest.json：路径 + SHA256 + 源/落位尺寸 + 是否重采样。
- 重复运行结果一致：先清空 game/images/cg 下 cg*.png 再落位。
"""

import hashlib
import json
import os
import shutil

from PIL import Image

ROOT = r"L:\AI\FurryVN\VN3_光蚀之处"
FINAL = r"D:\Desktop\VN3_成品_临时\NEW_IN\final"
FIX = r"D:\Desktop\VN3_成品_临时\NEW_IN\fix"
CG_DIR = os.path.join(ROOT, "game", "images", "cg")
MANIFEST = os.path.join(ROOT, "tools", "cg_assets_manifest.json")

TARGET = (1920, 1080)

# cgNN -> (源文件相对目录, 源文件名, 是否重采样)
VERSION = {
    "cg01": ("final", "CG01.png", False),
    "cg02": ("final", "CG02.png", False),
    "cg03": ("final", "CG03.png", False),  # 审定：fix 版书页下缘有涂抹白块，用 final
    "cg04": ("final", "CG04.png", False),
    "cg05": ("final", "CG05.png", False),
    "cg06": ("final", "CG06.png", False),
    "cg07": ("final", "CG07.png", False),
    "cg08": ("final", "CG08.png", False),
    "cg09": ("fix", "CG-09.png", True),
    "cg10": ("final", "CG10.png", False),
    "cg11": ("final", "CG11.png", False),
    "cg12": ("final", "CG12.png", False),
    "cg13": ("final", "CG13.png", False),
    "cg14": ("final", "CG14.png", False),
    "cg15": ("final", "CG15.png", False),
    "cg16": ("final", "CG16.png", False),
    "cg17": ("final", "CG17.png", False),
    "cg18": ("final", "CG18.png", False),
    "cg19": ("final", "CG19.png", False),
    "cg20": ("final", "CG20.png", False),
    "cg21": ("fix", "CG-21b.png", True),
    "cg22": ("final", "CG22.png", False),
    "cg23": ("final", "CG23.png", False),
    "cg24": ("final", "CG24.png", False),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    os.makedirs(CG_DIR, exist_ok=True)

    # 幂等：清掉旧落位
    for old in os.listdir(CG_DIR):
        if old.lower().startswith("cg") and old.lower().endswith(".png"):
            os.remove(os.path.join(CG_DIR, old))

    manifest = {"target_size": list(TARGET), "images": []}

    for cg, (bucket, fname, resample) in VERSION.items():
        src_dir = FINAL if bucket == "final" else FIX
        src = os.path.join(src_dir, fname)
        if not os.path.exists(src):
            raise SystemExit("源图缺失: %s" % src)
        dst = os.path.join(CG_DIR, cg + ".png")

        with Image.open(src) as im:
            src_size = list(im.size)
        src_hash = sha256_file(src)

        if resample:
            with Image.open(src) as im:
                if im.size != TARGET:
                    if im.size[0] / im.size[1] != TARGET[0] / TARGET[1]:
                        raise SystemExit("比例不一致，禁止裁切: %s %s" % (src, im.size))
                    im = im.convert("RGB").resize(TARGET, Image.LANCZOS)
                    im.save(dst, "PNG")
                else:
                    shutil.copy2(src, dst)
        else:
            shutil.copy2(src, dst)

        with Image.open(dst) as im:
            dst_size = list(im.size)
        dst_hash = sha256_file(dst)

        manifest["images"].append({
            "id": cg,
            "source": src,
            "source_sha256": src_hash,
            "source_size": src_size,
            "dest": dst,
            "dest_sha256": dst_hash,
            "dest_size": dst_size,
            "resampled": resample,
        })

    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(json.dumps({"ok": True, "dir": CG_DIR, "count": len(manifest["images"]),
                      "manifest": MANIFEST}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
