# ============================================================
#  VN3《光蚀之处》• 版本号单一真值
#  ------------------------------------------------------------
#  规则见 docs/70_版本号规则_v0.1.md。
#  本文件是 config.version / build.version 的唯一赋值点；
#  其他文件一律用 [config.version] 插值，不得硬编码版本串。
#
#  内部版本：年份 + 补丁号（各四位，无分隔符），形如 20260006
#            内部号末四位 = 外部补丁号，必须同步递增，不再单独计数。
#  外部版本：<大版本>.<已完成章节数>.<补丁号>[-<阶段>]，形如 1.28.4-Beta；
#            GA 转正阶段不追加后缀，显示串恰好为 <大版本>.<章节>.<补丁>
#            （2026-11-23 起按用户口径去掉 V 前缀与空格）
# ============================================================

init -6 python:

    # ---- 常量（每次发版只改下面几行）----
    VN3_VERSION_MAJOR     = 2      # 大版本，只有推翻重做才动
    VN3_VERSION_YEAR      = 2026   # 内部版本年份
    VN3_VERSION_CHAPTERS  = 28     # 已完成章节数（ch01–ch28）；每完成一章 +1
    VN3_VERSION_PATCH     = 13      # 补丁号：修 bug / 小改 +1（外显第三位）
    VN3_VERSION_BUILD     = 13      # 内部号末四位：与补丁号同步，永远等于 PATCH
    VN3_VERSION_STAGE     = "GA"   # Dev 开发 / Demo 试玩 / Beta 公测 / GA 转正

    # ---- 拼合（不要手改）----
    VN3_VERSION_INTERNAL = ("%04d%04d" % (VN3_VERSION_YEAR, VN3_VERSION_BUILD))
    # GA 转正阶段不追加阶段后缀；其余阶段才拼 -<阶段>
    _stage_suffix = "" if VN3_VERSION_STAGE == "GA" else "-%s" % VN3_VERSION_STAGE
    config.version = "%d.%d.%d%s" % (
        VN3_VERSION_MAJOR,
        VN3_VERSION_CHAPTERS,
        VN3_VERSION_PATCH,
        _stage_suffix,
    )

    # 构建版本与发行目录名在下方用 define 计算，不走 store 赋值。


## 构建用纯数字点分版本（Android versionName 必须数字点分，不带阶段后缀）
define build.version = "%d.%d.%d" % (
    VN3_VERSION_MAJOR,
    VN3_VERSION_CHAPTERS,
    VN3_VERSION_PATCH,
)

## 包标识（ASCII 短名；对外可执行名与发行目录名均由此处单一真值给出）
define build.name = "LIGHTROT"
define build.executable_name = "LIGHTROT"
define build.directory_name = "LIGHTROT-%d.%d.%d" % (
    VN3_VERSION_MAJOR,
    VN3_VERSION_CHAPTERS,
    VN3_VERSION_PATCH,
)

## 引擎标识（FluffVN = 内部项目编号 ProjV1，遵循同一套双版本号规则）
## 对齐 ProjV1 pubspec 唯一事实源：1.0.0-beta+20260014
##   外部 V1.0.0 Beta ↔ 1.0.0-beta；内部 20260014 ↔ +build 20260014。
define FV_ENGINE_NAME = "FluffVN"
define FV_ENGINE_VERSION = "V1.0.0 Beta"
define FV_ENGINE_INTERNAL = "20260014"
define FV_ENGINE_TAGLINE = "深度定制视觉小说引擎"


