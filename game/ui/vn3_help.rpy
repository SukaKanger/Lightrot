# ============================================================
#  VN3 • 帮助（覆盖 screens.rpy 默认英文键位说明）
#  ------------------------------------------------------------
#  Windows 桌面版：只列键盘与鼠标，去掉手柄分区。
# ============================================================

init offset = 1


screen vn3_help_row(key, desc):
    hbox:
        spacing 24
        yalign 0.5
        text key:
            size 19
            color VN3_GOLD
            xsize 220
        text desc:
            size 19
            color "#3A2C1E"


screen help():

    tag menu

    use game_menu("帮助", scroll="viewport"):

        vbox:
            spacing 20
            xalign 0.5
            xsize 1280

            use vn3_section("键盘", 0.0, w=1080, side="fade"):
                vbox:
                    spacing 10

                    use vn3_help_row("回车 / 空格", "推进文本、确认选项")
                    use vn3_help_row("右键", "隐藏界面；在菜单中返回")
                    use vn3_help_row("Esc", "打开系统菜单")
                    use vn3_help_row("Ctrl（按住）", "快进已读文本")
                    use vn3_help_row("滚轮向上", "回溯历史文本")
                    use vn3_help_row("F11 / Alt+Enter", "切换窗口 / 全屏")
                    use vn3_help_row("S", "保存当前画面截图")
                    use vn3_help_row("N", "打开观察笔记（剧情内可用）")

            use vn3_section("鼠标", 0.06, w=1080, side="fade"):
                vbox:
                    spacing 10

                    use vn3_help_row("左键", "推进文本、点选选项与按钮")
                    use vn3_help_row("滚轮", "滚动历史与列表")
                    use vn3_help_row("右键", "隐藏界面 / 返回上一级")
