## This file contains options that can be changed to customize your
## game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't
## uncomment them. Lines beginning with a single '#' mark are
## commented-out code, and you may want to uncomment them when
## appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default
## window title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("光蚀之处")


## Determines if the title given above is shown on the main menu
## screen. Set this to False to hide the title.

define gui.show_name = True


## The version of the game.
## 版本号集中定义在 game/core/05_version.rpy（单一真值），本文件不重复赋值。
## 界面一律用 [config.version] 插值，不得硬编码版本串。


## Text that is placed on the game's about screen. Place the text between
## the triple-quotes, and leave a blank line between paragraphs.

define gui.about = _p("""
""")


## A short name for the game used for executables and directories in the
## built distribution. This must be ASCII-only, and must not contain
## spaces, colons, or semicolons.
## 单一真值见 game/core/05_version.rpy（build.name = "LIGHTROT"），本文件不再重复定义。
## 注意：玩家存档目录由下方 config.save_directory = "GuangshiVN3-1" 独立指定，
## 与 build.name 无关，本次统一短名不改动存档路径。

# define build.name = "LIGHTROT"


## Sounds and music ############################################################

## These three variables control, among other things, which mixers are
## shown to the player by default. Setting one of these to False will
## hide the appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## Uncomment the following line to set an audio file that will be played
## while the player is at the main menu. This file will continue playing
## into the game, until it is stopped or another file is played.

define config.main_menu_music = "audio/bgm/title.mp3"


## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that
## no transition should be used.

## Entering or exiting the game menu.

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## Between screens of the game menu.

define config.intra_transition = dissolve


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = None


## A variable to set the transition used when the game starts
## does not exist. Instead, use a with statement after showing
## the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again
## once dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any
## other number is the number of characters per second to type out.

default preferences.text_cps = 28


## The default auto-forward delay. Larger numbers lead to longer waits,
## with 0 to 30 being the valid range.

default preferences.afm_time = 15


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save
## files for this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "GuangshiVN3-1"


## 默认显示模式 ################################################################
##
## laneB 返工（2026-11-26 第二轮）：
## 上一轮把默认窗口写成 1600×900 窗口化，但设计画布仍由 gui.init(1920,1080)
## 定在 1920×1080；渲染器把整张 1920 画布等比缩到 1600（缩放系数 0.8333），
## 字体位图 / 立绘被二次采样缩小，导致对白文字发虚、窗口边界与末行被裁。
## 默认显示模式：窗口化，不要全屏。
## 设计画布仍是 1920×1080；窗口模式由 SDL 等比缩放，玩家可在设置里切全屏。

default preferences.fullscreen = False


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution
## files.

init python:

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base
    ## directory, with and without a leading /. If multiple patterns match,
    ## the first is used.
    ##
    ## In a pattern:
    ##
    ## / is the directory separator.
    ##
    ## * matches all characters, except the directory separator.
    ##
    ## ** matches all characters, including the directory separator.
    ##
    ## For example, "*.txt" matches txt files in the base directory, "game/**.ogg"
    ## matches ogg files in the game directory or any of its subdirectories, and
    ## "**.psd" matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**.bak*', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## 入包合规文件（build.classify 首条命中优先：本块必须排在 docs/**、**.txt 等宽排除之前）
    build.classify('README.md', 'all')
    build.classify('LICENSE', 'all')
    build.classify('LICENSE-ASSETS.txt', 'all')
    build.classify('docs/80_许可与合规清单_v0.1.md', 'all')

    ## 内部开发 / 备份 / 台账目录不随 QA 包外流。
    build.classify('design/**', None)
    build.classify('docs/**', None)
    build.classify('qa/**', None)
    build.classify('tools/**', None)
    build.classify('build/**', None)
    build.classify('release/**', None)
    build.classify('assets/**', None)
    build.classify('drafts/**', None)
    build.classify('snapshots/**', None)
    build.classify('ui/**', None)
    build.classify('_backup_*/**', None)
    build.classify('_broken_*/**', None)
    build.classify('_fluff_install_backup_*/**', None)

    ## 2026-12-06 泄漏收口：宣传物料 / 其它平台产物 / 根目录内部台账不随包外流。
    build.classify('promo/**', None)
    build.classify('dist/**', None)
    build.classify('android.json', None)
    build.classify('KNOWN_ISSUES.md', None)
    build.classify('VN3_交接文档_20261203.md', None)

    ## 发布阻断：工程根目录测试存档残留（saves/、tracesave、persistent）不入包。
    build.classify('saves/**', None)
    ## 临时取证脚本（20:9 抓图用），候选包排除；源文件保留在工程内不删除。
    build.classify('game/zz_adaptive_209.rpy', None)
    build.classify('game/zz_adaptive_209.rpyc', None)
    build.classify('game/zz_adaptive_cap.rpy', None)
    build.classify('game/zz_adaptive_cap.rpyc', None)
    # 纯测试 / 空壳 zz 文件排除（rpy + rpyc）；zz_vn3_autoread 为功能层，保留。
    build.classify('game/zz_accept_cap.rpy', None)
    build.classify('game/zz_accept_cap.rpyc', None)
    build.classify('game/zz_guangshi_ui.rpy', None)
    build.classify('game/zz_guangshi_ui.rpyc', None)
    build.classify('game/zz_laneB_ui.rpy', None)
    build.classify('game/zz_laneB_ui.rpyc', None)
    build.classify('game/zz_laneC_cap.rpy', None)
    build.classify('game/zz_laneC_cap.rpyc', None)
    build.classify('game/zz_shot_cases.rpy', None)
    build.classify('game/zz_shot_cases.rpyc', None)
    build.classify('game/zz_vn3_autoread_test.rpy', None)
    build.classify('game/zz_vn3_autoread_test.rpyc', None)
    build.classify('game/zz_vn3_progress_test.rpy', None)
    build.classify('game/zz_vn3_progress_test.rpyc', None)
    build.classify('game/zz_vn3_ui_menu_audit.rpy', None)
    build.classify('game/zz_vn3_ui_menu_audit.rpyc', None)
    build.classify('game/zz_debug_focus.rpyc', None)
    build.classify('game/zz_webm_verify.rpy', None)
    build.classify('game/zz_webm_verify.rpyc', None)

    ## 工程源数据 / 日志不随包分发；game/ 下必需的 txt 保留。
    build.classify('project.fluff.json*', None)
    build.classify('**.log', None)
    build.classify('game/cache/**', None)
    build.classify('game/errors.txt', None)
    build.classify('game/log.txt', None)
    build.classify('game/traceback.txt', None)
    build.classify('game/**.txt', 'all')
    build.classify('**.txt', None)

    ## 音频合规：bgm_cc0 源稿与 VN2 旧对位曲不入包（5 个旧占位 wav 已移出包内，隔离于 assets/audio_src/_retired_vn3_old2/placeholders/）。
    build.classify('game/audio/bgm_cc0/**', None)

    ## 动态 CG：运行时只认 VP9/WebM；mp4 原档留工程不入包（本机 Ren'Py 解 h264 失败）。
    build.classify('game/images/cg/*.mp4', None)
    build.classify('game/images/cg/**', 'all')
    build.classify('game/images/cg_cover/**', 'all')

    ## 测试脚手架不得随包分发。
    build.classify('game/testcases.rpy', None)
    build.classify('game/testcases.rpyc', None)
    build.classify('game/zzqa_*.rpy', None)
    build.classify('game/zzqa_*.rpyc', None)
    ## 2026-11-27 P0 期临时取证件：CG/抽检探针不得随包分发。
    build.classify('game/zz_pick.rpy', None)
    build.classify('game/zz_pick.rpyc', None)
    build.classify('game/zz_cgtest.rpy', None)
    build.classify('game/zz_cgtest.rpyc', None)
    build.classify('game/zz_cgreal.rpy', None)
    build.classify('game/zz_cgreal.rpyc', None)
    build.classify('game/zz_sweep.rpy', None)
    build.classify('game/zz_sweep.rpyc', None)
    build.classify('game/zz_cap_ui.rpy', None)
    build.classify('game/zz_cap_ui.rpyc', None)
    ## 2026-11-27 补齐：其余临时取证探针不入包（rpy + rpyc）
    build.classify('game/zz_store.rpy', None)
    build.classify('game/zz_store.rpyc', None)
    build.classify('game/zz_notice_cap.rpy', None)
    build.classify('game/zz_notice_cap.rpyc', None)
    build.classify('game/zz_cgprobe2.rpy', None)
    build.classify('game/zz_cgprobe2.rpyc', None)
    build.classify('game/zz_*.rpy', None)
    build.classify('game/zz_*.rpyc', None)

    ## 脚本散放，不打 scripts.rpa。
    ## Android 的 APK 资源扫描只把 .rpa 当普通文件，不会索引其中内容；
    ## 打包成 scripts.rpa 会导致启动时找不到 label 'start'。2.28.7 修复。
    # build.archive('scripts', 'all')
    build.classify('game/**.rpy', 'all')
    build.classify('game/**.rpyc', 'all')
    build.classify('game/**.rpym', 'all')
    build.classify('game/**.rpymc', 'all')

    ## Files matching documentation patterns are duplicated in a mac app
    ## build, so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')


## A Google Play license key is required to perform in-app purchases.
## It can be found in the Google Play developer console,
## under "Monetize" > "Monetization Setup" > "Licensing".

# define build.google_play_key = "..."


## The username and project name associated with an itch.io project,
## separated by a slash.

# define build.itch_project = "renpytom/test-project"

