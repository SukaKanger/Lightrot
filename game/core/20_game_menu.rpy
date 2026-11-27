# ============================================================
#  VN3 · 游戏内菜单入口（对话中 Esc / 鼠标右键）
#  ------------------------------------------------------------
#  Ren'Py 8.5 机制（SDK 静态核对，非猜测）：
#  - 00keymap.rpy:43  game_menu = [K_ESCAPE, K_MENU, K_PAUSE, mouseup_3]
#    即 Esc 与右键（mouseup_3）都触发 game_menu 动作。
#  - 00gamemenu.rpy `_invoke_game_menu` → call_in_new_context('_game_menu')。
#  - 同文件 label _game_menu：`if not _game_menu_screen: return`；
#    之后 `renpy.has_screen(_game_menu_screen)` 命中才以 transient 屏体展示。
#  - 8.5.3 config.py 不存在 game_menu_screen 配置项；生效项是 store 级变量
#    `_game_menu_screen`（SDK launcher/options.rpy 同款写法：init python 内赋值）。
#  本工程此前全工程 0 命中该变量，默认 None → _game_menu 直接 return，
#  表现为对话中按 Esc / 右键不开菜单、直接回到对话。
#  这里把它指向自家菜单壳层（vn3_game_menu）；壳层「返回」按钮 Return()
#  退出新上下文，回到对话现场。
# ============================================================

init python:

    # 指向本文件下方的薄包装屏（壳层要求必填 title，包装屏补中文标题）。
    # 写法对齐 SDK launcher/game/options.rpy:202（init python 内直接赋值 store 变量）。
    store._game_menu_screen = "vn3_esc_menu"


screen vn3_esc_menu():
    # 回到 Ren'Py 原生 game_menu 版式（左侧导航 + 右侧内容），
    # 不再依赖今天临时搭的 vn3_game_menu 壳层。
    use game_menu(_("菜单"))
