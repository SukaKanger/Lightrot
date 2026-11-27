# ============================================================
#  VN3 • 主菜单 + 右下发行区
#  ------------------------------------------------------------
#  096 双切·沙金磨砂版：沙金夜校底，大字流金 logo + 副标题小字，
#  左侧沙金磨砂玻璃菜单条，右侧半透明玻璃进度卡，右下发行区与群号。
# ============================================================

init offset = 1

define VN3_QQ_GROUP_URL = (
    "https://qun.qq.com/universal-share/share?ac=1&authKey=5Q69Rmy6XI3lLsq47j9PWIvTMA%2BHuabx8YWqCGA0bNz6n%2FEvUFEgG7t1SNlyRhUT"
    "&busi_data=eyJncm91cENvZGUiOiIxMTM0MjQwMTIyIiwidG9rZW4iOiJSWlN3VDMvUzhUcW9wV2R5c2tibmpYcFZpR242WlU5NVplN2JERzZQdjd6TkNjTStqWjFEMDNLa0NSOTVKMzVsIiwidWluIjoiMjc5MDYyMzIxMiJ9"
    "&data=gGL0V2YnhmORcwB8pjgnguQnORuaNpEp6Oztip7PG5KluRSHMZiagasbsZRPvs90HGq6QkBTBAyDO76-D8aKwQ"
    "&svctype=4&tempid=h5_group_info")


screen vn3_menu_row(mtxt, mact, mok=True, delay=0.0, tstyle="vn3_menu_button_text"):
    textbutton mtxt:
        action mact
        sensitive mok
        style "vn3_menu_button"
        text_style tstyle
        at vn3_slide_left(delay), vn3_nudge(12), vn3_press


screen main_menu():
    tag menu

    $ day = vn3_is_day() and vn3_day_bg_ok()
    $ m_sub = "#F3ECE0" if day else "#DCCDBC"
    $ m_gold = VN3_GOLD
    $ m_faint = "#A8886F" if day else "#9E8571"

    if day:
        if persistent.reduce_motion:
            add Transform("images/bg/day_classroom_096.jpg", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
        else:
            add Transform("images/bg/day_classroom_096.jpg", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover") at vn3_main_bg_zoom

        add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.30
        add Solid("#2B1B1233", xysize=(FV_VIEW_W, FV_VIEW_H))

        add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.52), FV_VIEW_H), fit="fill") alpha 0.62
    else:
        if persistent.reduce_motion:
            add Transform("images/bg/night_classroom_096.jpg", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
        else:
            add Transform("images/bg/night_classroom_096.jpg", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover") at vn3_main_bg_zoom

        if persistent.reduce_motion:
            add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at vn3_static_lamp
        else:
            add Transform("images/ui/light_warm.png", alpha=0.46, blend="add") xpos 0.075 ypos 0.665 zoom 0.34 at vn3_lamp_flicker
        add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill")
        if not persistent.reduce_motion:
            add Solid("#000000") at vn3_blackout

        add Transform("images/ui/scrim_left.png", xysize=(int(FV_VIEW_W * 0.44), FV_VIEW_H), fit="fill") alpha 0.50

    # 底色冷暖呼吸：每隔一段时间缓慢升温再退回，不闪不跳。
    if not persistent.reduce_motion:
        add Solid("#C08A4A") at vn3_bg_tone_cycle

    # —— 主标居中偏上：只保留大字流金 ——
    add "vn3_title_logo" xalign 0.45 ypos 0 zoom 1.52 at vn3_title_breathe

    # —— 左侧菜单列：雾线式全透明，无底板、无边框，只有文字 ——
    vbox:
        xpos 136
        ypos 470
        spacing 6
        xsize 286

        use vn3_menu_row("开始新游戏", Show("vn3_name_entry"), True, 0.04)
        use vn3_menu_row("继续游戏", Continue(), renpy.newest_slot() is not None, 0.07)
        use vn3_menu_row("读取存档", ShowMenu("load"), True, 0.10)
        use vn3_menu_row("章节选择", ShowMenu("vn3_chapter_select"), True, 0.13)
        use vn3_menu_row("CG 画廊", ShowMenu("gallery"), True, 0.16)
        use vn3_menu_row("设置", ShowMenu("preferences"), True, 0.19)

    # 左下：关于 / 退出
    hbox:
        xpos 140
        ypos 934
        spacing 44

        textbutton "关于":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            text_size 22
            action ShowMenu("about")

        textbutton "退出":
            style "vn3_quick_button"
            text_style "vn3_quick_button_text"
            text_size 22
            action Quit(confirm=True)

    # 右侧：雾线式透明进度，无卡片、无边框，仅标题与细分隔线
    $ ch_n, cg_n, end_n = vn3_progress()

    vbox:
        xpos 1508
        ypos 132
        xsize 330
        spacing 16

        text "进　度":
            size 17
            color VN3_GOLD
            kerning 8
            outlines [(1, "#0B0806B3", 0, 1)]

        add Solid("#C9A46C") xysize (330, 1) alpha 0.72

        hbox:
            xsize 330
            text "正文章节":
                size 18
                color "#F0E6D6"
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                spacing 5
                yalign 0.5
                text "[ch_n]":
                    size 31
                    color VN3_GOLD_SOFT
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_CHAPTER_TOTAL]":
                    size 14
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (330, 1) alpha 0.45

        hbox:
            xsize 330
            text "CG":
                size 18
                color "#F0E6D6"
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                spacing 5
                yalign 0.5
                text "[cg_n]":
                    size 31
                    color VN3_GOLD_SOFT
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_CG_TOTAL]":
                    size 14
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

        add Solid("#C9A46C") xysize (330, 1) alpha 0.45

        hbox:
            xsize 330
            text "结局":
                size 18
                color "#F0E6D6"
                yalign 0.5
                outlines [(1, "#0B0806B3", 0, 1)]
            hbox:
                xalign 1.0
                spacing 5
                yalign 0.5
                text "[end_n]":
                    size 31
                    color VN3_GOLD_SOFT
                    outlines [(1, "#0B0806B3", 0, 1)]
                text "/ [VN3_ENDING_TOTAL]":
                    size 14
                    color "#B7A184"
                    yalign 0.5
                    yoffset 9

    use promo_tab

    text "SukaKanger Produced。":
        size 20
        color "#E0D0B8"
        kerning 1
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -58

    text "[config.version]":
        size 14
        color "#D8C8AE"
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -26


# ---------- 右下发行区：外链按钮（仅链接，不涉及发布动作） ----------

screen vn3_bob_text(s, size=20, color=VN3_GOLD, step=0.10, total=2.0):
    hbox:
        spacing 0
        for i, ch in enumerate(s):
            text ch:
                size size
                color color
                kerning 1.0
                at vn3_char_hop(i * step, total)


screen promo_tab():
    zorder 5

    $ p_day = vn3_is_day() and vn3_day_bg_ok()
    $ p_gold = VN3_GOLD
    $ p_dim = "#C9B6A3" if p_day else "#B39A85"

    vbox:
        xsize 570
        xalign 1.0
        xoffset -12
        yalign 1.0
        yoffset -78
        spacing 18

        hbox:
            spacing 34
            xalign 0.5

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, "https://sukakanger.itch.io/lightrot")
                use vn3_bob_text("下载最新版", 26, p_gold, 0.09, 1.9)

            button:
                background None
                hover_background None
                padding (0, 0)
                action Function(renpy.open_url, "https://vlink.cc/sukakanger")
                use vn3_bob_text("赞助我们", 26, p_gold, 0.09, 1.9)

        vbox:
            spacing 9
            xalign 0.5

            hbox:
                spacing 24
                xalign 0.5
                textbutton "itch.io 发行页":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://sukakanger.itch.io/lightrot")
                textbutton "VLink 聚合":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://vlink.cc/sukakanger")

            hbox:
                spacing 20
                xalign 0.5
                textbutton "B站":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://space.bilibili.com/")
                textbutton "爱发电":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://afdian.com/a/sukakanger")
                textbutton "GitHub":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://github.com/SukaKanger")
                textbutton "抖音":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 18
                    text_color p_dim
                    action Function(renpy.open_url, "https://www.douyin.com/")

            hbox:
                xalign 0.5
                textbutton "玩家交流群　QQ 1134240122（点击加入）":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    text_size 17
                    text_color p_gold
                    action Function(renpy.open_url, VN3_QQ_GROUP_URL)



