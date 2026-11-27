# ============================================================
#  VN3 • 关于
#  ------------------------------------------------------------
#  版式参考 VN2：品牌 / 进度 / 免责 / 作者说 / 发行社交 / 操作与许可。
#  文案只复用现有须知与设计稿，不另编作者经历。
# ============================================================

init offset = 1

define VN3_ANNOUNCE = [
    ("虚构", "《光蚀之处》是虚构作品；学校、兽人角色、失踪案件、档案与机构均为原创或虚构，与现实无关。"),
    ("内容", "全男兽人群像悬疑 AVG，涉及失踪、制度性压迫、家庭暴力离屏描写与药物疾病；无露骨性内容、无恋爱线，建议 16 岁以上。"),
    ("AI", "立绘、表情差分、背景与 CG 使用 AI 生成，经人工筛选、修型、调色与排版；手指、透视等细节偏差属制作条件所限。"),
    ("开源与二创", "代码 MIT，可商用、修改、再分发；原创剧情、设定与文本 CC BY 4.0。欢迎二创、翻译、实况，注明原作者即可。"),
    ("发行", "永久免费，无付费墙、无内购、无广告、无赞助解锁；请从 itch.io、GitHub 或作者本人渠道获取。"),
    ("数据", "无遥测回传；存档、工程与设置默认留在本机。"),
]

define VN3_AUTHOR_NOTE = (
    "一个人做的免费群像悬疑 AVG：虚构、开源、没有内购。\n"
    "记什么比选什么更重要；想改的自己改。\n"
    "界面、引擎与剧本结构由人写；立绘、背景与 CG 使用 AI 生成，再经人工筛选、修型、调色与排版。\n"
    "这一版暴露的问题会在下一版修掉——作品迭代和引擎迭代是同一件事。"
)

define VN3_ABOUT_LINKS = [
    ("VLink 聚合", "https://vlink.cc/sukakanger"),
    ("itch.io", "https://sukakanger.itch.io/lightrot"),
    ("GitHub", "https://github.com/SukaKanger/Lightrot"),
    ("FluffVN", "https://github.com/SukaKanger/FluffVN"),
]

style vn3_about_heading is vn3_text:
    size 23
    color VN3_GOLD

style vn3_about_link is button_text:
    font gui.text_font
    size 18
    kerning 1.2
    color VN3_GOLD
    hover_color VN3_PAPER_HI

style vn3_about_link_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 0
    ypadding 0


screen about():

    tag menu

    $ m_gold = VN3_GOLD
    $ m_sub = "#DCCDBC"
    $ m_faint = "#B39A85"
    $ ch_n, cg_n, end_n = vn3_progress()

    use game_menu("关于", scroll="viewport"):

        vbox:
            spacing 16
            xsize 1220

            # ---------- 品牌 / 一句话 ----------
            hbox:
                spacing 16
                text "光蚀之处":
                    size 52
                    color m_gold
                    kerning 4
                text "WHERE THE LIGHT CORRODES":
                    style "vn3_card_sub"
                    size 14
                    color m_faint
                    kerning 4
                    yalign 0.5
                    yoffset 6

            text "一所夜校，一批失踪的学生，一套把名额和档案拿来交易的制度。你要做的不是选对选项，而是记住谁在什么时候说了什么。":
                style "vn3_text"
                size 21
                color "#D8D2C2"
                xmaximum 1180
                text_align 0.0
                xalign 0.0

            text "全男兽人群像悬疑 AVG　/　共同线　/　[VN3_CHAPTER_TOTAL] 章　/　[VN3_CG_TOTAL] CG　/　[VN3_ENDING_TOTAL] 结局　/　永久免费　/　开源":
                style "vn3_card_sub"
                color m_faint

            # ---------- 进度 ----------
            frame:
                background "vn3_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                hbox:
                    spacing 0

                    vbox:
                        spacing 5
                        xsize 250
                        text "正文章节" style "vn3_card_sub" color m_faint
                        text "[ch_n] / [VN3_CHAPTER_TOTAL]" size 30 color m_gold
                        text "已读章节" style "vn3_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "CG 收集" style "vn3_card_sub" color m_faint
                        text "[cg_n] / [VN3_CG_TOTAL]" size 30 color m_gold
                        text "画廊解锁" style "vn3_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "结局" style "vn3_card_sub" color m_faint
                        text "[end_n] / [VN3_ENDING_TOTAL]" size 30 color m_gold
                        text "含真结局与二周目" style "vn3_card_sub" color m_faint

                    add Solid("#4A453A") xsize 1 ysize 78 yalign 0.5
                    null width 34

                    vbox:
                        spacing 5
                        xsize 250
                        text "当前版本" style "vn3_card_sub" color m_faint
                        text "[config.version]" size 24 color "#E9DAB0"
                        text "FluffVN [FV_ENGINE_VERSION]" style "vn3_card_sub" color m_faint

            # ---------- 免责声明 ----------
            frame:
                background "vn3_slice_section"
                xsize 1220
                padding (34, 24, 34, 26)

                vbox:
                    spacing 10

                    hbox:
                        spacing 12
                        text "免责声明" style "vn3_about_heading"
                        text "DISCLAIMER" style "vn3_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use vn3_line(1150, 2)

                    for label, body in VN3_ANNOUNCE:
                        hbox:
                            spacing 18
                            xsize 1150
                            text label:
                                style "vn3_card_sub"
                                size 15
                                color VN3_GOLD_DIM
                                min_width 106
                                xmaximum 106
                            text body:
                                style "vn3_text"
                                size 17
                                color "#D8D2C2"
                                xmaximum 1000
                                line_spacing 5

                    textbutton "阅读《使用条款与免责声明》全文":
                        style "vn3_quick_button"
                        action Show("vn3_disclaimer_view")
                        text_style "vn3_about_link"

            # ---------- 作者说 ----------
            frame:
                background "vn3_slice_section"
                xsize 1220
                padding (34, 24, 34, 26)

                vbox:
                    spacing 12

                    hbox:
                        spacing 12
                        text "作者说" style "vn3_about_heading"
                        text "FROM THE AUTHOR" style "vn3_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use vn3_line(1150, 2)

                    text VN3_AUTHOR_NOTE:
                        style "vn3_text"
                        size 18
                        color "#D8D2C2"
                        xmaximum 1110
                        line_spacing 6
                        text_align 0.0
                        xalign 0.0

                    text "—— SukaKanger":
                        style "vn3_card_sub"
                        size 16
                        color VN3_GOLD_DIM
                        xalign 1.0

            # ---------- 发行与社交 ----------
            frame:
                background "vn3_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                vbox:
                    spacing 12

                    hbox:
                        spacing 12
                        text "发行与社交" style "vn3_about_heading"
                        text "RELEASE & SOCIAL" style "vn3_card_sub" size 13 color m_faint yalign 0.5 kerning 2

                    use vn3_line(1150, 2)

                    text "下载与版本说明以 itch.io 发行页为准；其余入口是更新、源码与二创的出口。":
                        style "vn3_text"
                        size 16
                        color m_faint
                        xmaximum 1110
                        text_align 0.0
                        xalign 0.0

                    hbox:
                        spacing 10
                        for label, url in VN3_ABOUT_LINKS:
                            textbutton label:
                                style "vn3_about_link_button"
                                text_style "vn3_about_link"
                                action Function(renpy.open_url, url)

                    hbox:
                        spacing 14
                        text "玩家交流群" style "vn3_card_sub" size 16 color VN3_GOLD_DIM yalign 0.5
                        text "QQ 1134240122" style "vn3_text" size 21 color m_gold yalign 0.5
                        text "报版本号，方便定位 bug" style "vn3_card_sub" color m_faint yalign 0.5

            # ---------- 操作 / 许可 ----------
            frame:
                background "vn3_slice_section"
                xsize 1220
                padding (34, 22, 34, 24)

                hbox:
                    spacing 20

                    vbox:
                        spacing 5
                        xsize 580
                        text "操作" style "vn3_text" size 18 color VN3_GOLD_DIM
                        text "左键 / 空格　推进　　右键　隐藏界面" style "vn3_card_sub"
                        text "滚轮上滚　回溯　　Ctrl　快进已读" style "vn3_card_sub"
                        text "Esc　系统菜单　　N　观察笔记" style "vn3_card_sub"
                        text "F11 / Alt+Enter　全屏切换" style "vn3_card_sub"

                    add Solid("#4A453A") xsize 1 ysize 96 yalign 0.5

                    vbox:
                        spacing 5
                        xsize 520
                        text "版本与许可" style "vn3_text" size 18 color VN3_GOLD_DIM
                        text "版本 [config.version]　FluffVN [FV_ENGINE_VERSION]" style "vn3_card_sub"
                        text "代码 MIT　剧情与设定 CC BY 4.0" style "vn3_card_sub"
                        text "AI 图像随作品开放二创；别冒充官方原版，别拿本体售卖。" style "vn3_card_sub" color m_faint

            null height 8





