# ============================================================
#  VN3 • 对话 HUD 与系统浮层
#  ------------------------------------------------------------
#  对齐 VN2 ui2/10_hud.rpy：自家工具栏承担导航，quick_menu 置空，
#  不再出现 Ren'Py 原生英文皮肤。确认框 / 跳过指示 / 通知全中文。
# ============================================================

init offset = 1

init python:

    # 系统确认框文案映射：把 Ren'Py 内部英文消息翻成中文
    VN3_CONFIRM_MAP = {
        "Yes": "确定",
        "No": "取消",
        "Save?": "保存？",
        "Load?": "读取？",
        "Quit?": "退出游戏？",
        "main_menu?": "回到主菜单？",
    }

    VN3_NOTIFY_MAP = {
        "Quick saved": "已快速存档",
        "Quick loaded": "已快速读取",
    }

    def vn3_confirm_text(msg):
        return VN3_CONFIRM_MAP.get(msg, msg)

    def vn3_notify_text(msg):
        if msg in VN3_NOTIFY_MAP:
            return VN3_NOTIFY_MAP[msg]
        return msg


# ---------- 工具栏（对白窗顶栏） ----------

screen vn3_tool_row():
    hbox:
        spacing 10
        xalign 1.0

        textbutton "回想":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            action ShowMenu("history")

        textbutton "回退":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            action Rollback()

        textbutton "快进":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            selected config.skipping
            action ToggleSkip()

        textbutton "自动":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            selected preferences.auto_forward
            action ToggleAuto()

        textbutton "存档":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            action ShowMenu("save")

        textbutton "设置":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            action ShowMenu("preferences")


# ---------- 对白窗 ----------

screen say(who, what):

    style_prefix "say"

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset 56
        xsize 1320

        vbox:
            spacing 10

            use vn3_tool_row()

            hbox:
                spacing 18

                if who is not None:
                    frame:
                        xsize 220
                        background "vn3_slice_section"
                        padding (18, 14, 14, 14)
                        text who:
                            size vn3_name_size()
                            color VN3_GOLD
                            xalign 0.0

                frame:
                    xsize 1060
                    background Solid("#1A1512EC")
                    padding (22, 16, 22, 16)

                    text what:
                        size vn3_dialogue_size()
                        color VN3_INK
                        line_spacing 8


# ---------- quick_menu 置空：导航由自家工具栏承担 ----------

screen quick_menu():
    pass

screen quick_menu() variant "touch":
    pass


# ---------- 系统确认框（中文） ----------

screen confirm(message, yes_action, no_action):
    modal True
    zorder 110

    add Solid("#000000A0")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 640
        background "vn3_slice_section"
        padding (30, 26, 30, 24)

        vbox:
            spacing 22

            text vn3_confirm_text(message):
                size 22
                color VN3_INK
                xalign 0.5

            hbox:
                spacing 20
                xalign 0.5

                textbutton "确定":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background None
                    hover_background None
                    text_color VN3_PAPER
                    text_hover_color VN3_GOLD_SOFT
                    action [Play("sound", "audio/ui/confirm.wav"), yes_action]

                textbutton "取消":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background None
                    hover_background None
                    text_color VN3_PAPER
                    text_hover_color VN3_GOLD_SOFT
                    action no_action

    key "dismiss" action no_action
    key "K_RETURN" action yes_action


# ---------- 跳过指示（中文） ----------

screen skip_indicator():
    add Solid("#00000099") xalign 0.5 xoffset -160 ypos 36 ysize 48 xsize 320
    text "跳过中…":
        xalign 0.5
        ypos 36
        yoffset 12
        size 20
        color VN3_GOLD


# ---------- 通知浮层（英文消息映射为中文） ----------

screen notify(message):
    if message:
        frame:
            xalign 0.5
            ypos 120
            background "vn3_slice_section"
            padding (22, 12, 22, 12)

            text vn3_notify_text(message):
                size 19
                color VN3_GOLD_SOFT


# ---------- 选项屏 ----------

screen choice(items):

    vbox:
        spacing 16
        xalign 0.5
        yalign 0.72

        for i, (caption, action, kw) in enumerate(items):
            textbutton caption:
                action action
                style "vn3_btn"
                text_style "vn3_btn_text"
                xsize 560
                text_size 22
                at vn3_row_in(vn3_stagger(i)), vn3_nudge(12)
