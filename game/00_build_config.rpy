# ============================================================
#  VN3《光蚀之处》候选包构建配置 · cand_20261127_v5（安卓优先）
#  ------------------------------------------------------------
#  本文件仅出包用覆盖；正文版本号单一真值见 game/core/05_version.rpy。
#  边界：不改 options.rpy 与其他 vn3_*.rpy；签名材料在工程外私有路径。
# ============================================================

init 10 python:

    # 界面展示版本串（对外版本号 · 2026-11-28 收尾版 1.28.16-Beta）
    config.version = "1.28.16-Beta"

    # 构建用版本（Android versionName / 发布目录名取这个）· 与外版同串，均带 -Beta
    build.version = "1.28.16-Beta"
    build.name = "LIGHTROT"
    build.executable_name = "LIGHTROT"
    build.directory_name = "LIGHTROT-1.28.16-Beta"

    # 出包排除：旧件归档 / 测试截图 / 根存档 / 网盘上传临时配置
    # （options.rpy 已排除 design/docs/qa/tools/build/release/drafts/
    #  snapshots/ui/assets/_backup_*；此处补齐 options 未列的目录）
    build.classify('archive/**', None)
    build.classify('tests/**', None)
    build.classify('saves/**', None)
    # 玩家侧运行时数据绝不入包：存档 / persistent / 解锁记录 / 缓存 / 日志
    build.classify('game/saves', None)
    build.classify('game/saves/**', None)
    build.classify('game/cache', None)
    build.classify('game/cache/**', None)
    build.classify('game/persistent', None)
    build.classify('game/log.txt', None)
    build.classify('game/traceback.txt', None)
    build.classify('game/**.save', None)
    build.classify('**.save', None)
    build.classify('**.persistent', None)
    build.classify('**.baiduyun.uploading.cfg', None)

init 10 python:
    # 诊断已结束（崩溃根因是百度网盘同步进程锁住 gui.rpyc，与 mp4 无关）。
    # CG 视频与封面恢复入包；但 mp4 必须排在 cg/** 的 'all' 之前（classify 首条命中优先）
    build.classify('game/images/cg/*.mp4', None)
    build.classify('game/images/cg/_probe/**', None)
    build.classify('game/images/cg/**', 'all')
    build.classify('game/images/cg_cover/**', 'all')
    # 临时抓图脚手架不入包
    build.classify('game/zz_sweep.rpy', None)
    build.classify('game/zz_sweep.rpyc', None)

init 10 python:
    # 2026-11-27 P0 取证件（CG 实拍探针 / 抽检探针）不入包
    build.classify('game/zz_pick.rpy', None)
    build.classify('game/zz_pick.rpyc', None)
    build.classify('game/zz_cgtest.rpy', None)
    build.classify('game/zz_cgtest.rpyc', None)
    build.classify('game/zz_cgreal.rpy', None)
    build.classify('game/zz_cgreal.rpyc', None)
    build.classify('game/zz_cap_ui.rpy', None)
    build.classify('game/zz_cap_ui.rpyc', None)

init 10 python:
    # 2026-11-27 收尾补排除：flag 门控的 A/B 探针（会改 label_overrides 劫持 start）
    #   与它们的测试视频目录，均不得进包（全工程外部引用 0 条，已核）
    build.classify('game/zz_tiny.rpy', None)
    build.classify('game/zz_tiny.rpyc', None)
    build.classify('game/zz_cgaudiotest.rpy', None)
    build.classify('game/zz_cgaudiotest.rpyc', None)
    build.classify('game/images/cg/_probe/**', None)

init 10 python:
    # 2026-11-27 出包闸门：zz* / zzqa_* 是各线在用的取证脚本，允许留在工程里，
    #   但一律不入包（这批会改 label_overrides 劫持 start，进包等于换了个开局）
    build.classify('game/zz_*.rpy', None)
    build.classify('game/zz_*.rpyc', None)
    build.classify('game/zzqa_*.rpy', None)
    build.classify('game/zzqa_*.rpyc', None)

init 10 python:
    # 2026-11-27 字体口径：正文一律思源宋体（NotoSerifCJKsc 三档子集，约 11.8MB）。
    #   旧的 SourceHanSansLite.ttf 已无任何引用（全工程 grep 0 命中），明文排除，
    #   防止源工程里留着的历史文件又被带进包。
    build.classify('game/fonts/SourceHanSansLite.ttf', None)

init 10 python:
    # 2026-11-27 CG 根因闭环后：运行时解不了 h264/mp4，CG 一律走 VP9/webm
    # 只带 webm，mp4 原档留在工程与备份里（省约 200MB）
    build.classify('game/images/cg/*.mp4', None)
    # 立绘滑台探针（上游仍在用，保留在工程内但不入包）
    build.classify('game/zz_spriteprobe.rpy', None)
    build.classify('game/zz_spriteprobe.rpyc', None)
    # 2026-11-27 补齐：其余临时取证探针不入包
    build.classify('game/zz_store.rpy', None)
    build.classify('game/zz_store.rpyc', None)
    build.classify('game/zz_notice_cap.rpy', None)
    build.classify('game/zz_notice_cap.rpyc', None)
    build.classify('game/zz_cgprobe2.rpy', None)
    build.classify('game/zz_cgprobe2.rpyc', None)


init 10 python:
    # 1.28.8 出包硬闸门：mp4 原档 107.7MB 一律不进任何包；根部抓图 cap_dialogue.png 也不进包。
    # 放最后一条，避免被后续 cg/** 'all' 规则覆盖。
    build.classify('**.mp4', None)
    build.classify('cap_dialogue.png', None)
    build.classify('game/images/cg/_probe/**', None)
    build.classify('game/saves/**', None)
