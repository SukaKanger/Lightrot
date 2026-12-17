# ============================================================
#  VN3 • 首启须知 / 重读须知
#  ------------------------------------------------------------
#  文案唯一真值：design/42_玩家须知_v0.1.md（十节，逐字对齐）。
#  唯一改动：第六节「移动端」一句替换为 Windows 桌面版说明（硬约束）。
#  免责声明常量读本文件之外的 vn3_disclaimer.rpy，不抄第二份。
#  圆角毛玻璃：离线烘焙 1280×800，运行时零 blur；面板叠在主菜单上。
# ============================================================

init offset = 1

init python:
    from renpy.display.behavior import Adjustment


define NOTICE_BODY = u"""一、虚构声明 / FICTION

《光蚀之处》是虚构作品。故事中的学校、兽人角色、失踪案件、档案与机构，全部为原创或虚构；与现实中的任何个人、团体、地点、事件无关。如有雷同，纯属巧合。

二、内容提示 / CONTENT WARNING

全男兽人群像悬疑 AVG。主线围绕学生失踪展开，涉及制度性压迫（名额与档案交易）、家庭暴力的离屏描写、药物与疾病、长期的自我怀疑与同伴间的信任动摇。
轻度暴力一律离屏处理：只写响声、事后与名单，不写行凶过程。
不含露骨性内容；本作没有恋爱线，没有告白，没有角色攻略。
主要角色为高中生设定，建议 16 岁以上游玩。

三、AI 参与说明 / AI DISCLOSURE

本版本的立绘、表情差分、背景与 CG 使用 AI 生成，经人工筛选、修型、调色与排版；引擎、界面、剧本结构与文本由人编写。AI 输出存在手指、透视、文字等细节偏差，属于制作条件所限，不影响剧情与玩法的完整。

四、免费与开源 / FREE & OPEN SOURCE

本作永久免费：没有付费墙、没有内购、没有广告、没有赞助解锁。
• 代码：MIT License（见 LICENSE），可商用、可修改、可再分发，保留版权声明即可。
• 原创剧情、角色设定、文本：CC BY 4.0（见 LICENSE-ASSETS.txt），注明来源即可使用。
• AI 生成的图像素材：随作品一并开放，供二创使用。
作者不向任何玩家收取费用，也不会对免费内容设置付费门槛。

五、关于引擎 FluffVN / ENGINE

本作由 FluffVN 深度定制引擎开发。FluffVN 是自研的视觉小说引擎与工具链：工程管理、代码查看、一键启动，支持导入社区包（.fvnpkg）；本版本面向 Windows 桌面发行，导入就能进库、备注、收藏、启动。

引擎不是一次做成的。这一版暴露的问题，会在引擎下一版修掉；作品迭代和引擎迭代是同一件事。
FluffVN 对个人开发者开放，做出来的作品可以直接打包分发。

六、玩法须知 / HOW TO PLAY

- 推进：左键或空格；右键隐藏界面；滚轮上滚回溯；Esc 开系统菜单；N 开观察笔记；按住 Ctrl 快进已读文本。本版本为 Windows 桌面版，移动端操作说明暂不适用。
- 观察笔记是本作的主要系统。线索按 人物 / 地点 / 物证 / 时间 四栏归档，另设情报、任务、交换记录与终局拼图板。食堂菜单、门禁登记、档案编号、课表、体检表自动入账，不需要玩家背。
- 每条线索标来源：物证 ＞ 证言 ＞ 传闻。来源类型决定可信度，由玩家自己判断该信谁。
- 终局拼图板把线索拖进对应格：拼错不惩罚，不掉证据，只多一句林默的自嘲；拼对解锁一段额外对白。剧情选项选错不会 Game Over，代价是掉证据、改人物命运。
- 界面不显示好感度、不显示数值、不显示路线门槛；不存在"还差几点"式提示。
- 通关真结局后进入二周目：已解锁的人物资料继承，情报需要重新收集；食堂会多出一个一周目没有的入口。

七、免责 / NO WARRANTY

本作按"现状"提供，不附带任何明示或默示担保。因游玩、安装、分发本作，或无法游玩本作而产生的任何直接或间接损失，作者不承担责任。
请从 itch.io、GitHub 或作者本人发布的渠道获取；第三方二次打包的版本，其安全性与完整性由该发布者负责。

八、二创与转载 / FAN WORK

欢迎二创、翻译、实况、同人、二次分发：不必先问授权，注明"原作：光蚀之处 / Where the Light Corrodes / SukaKanger"即可。
唯一不允许的两件事：把改过的版本冒充官方原版；把本作本体拿去售卖。
（代码本身按 MIT 允许商用，但请诚实标注你改了什么。）

九、首次启动 / FIRST LAUNCH

第一次进游戏会强制弹出这份须知，必须读到底部才能开始。
• 复选框「下次不再弹出」默认勾选；勾选后下次启动直接进主菜单，不勾选则每次启动都再弹一次。
• A「我已知晓，开始游戏」：记录已读，进入游戏。
• B「我不同意，退出游戏」：立即退出，不写入任何存档。
• 设置里可随时重新阅读本须知。

十、联系 / CONTACT

作者：SukaKanger
玩家交流群（QQ）：1134240122
itch.io：https://sukakanger.itch.io/lightrot （待开）
GitHub：https://github.com/SukaKanger/Lightrot （待开）
FluffVN：https://github.com/SukaKanger/FluffVN （待开）
聚合页：https://vlink.cc/sukakanger
"""


# 主按钮：与母版弹窗同一套玻璃语汇——常态玻璃底 / 悬停沙金玻璃 / 按下金压，奶油字描深边。
style notice_action_button is button:
    xsize 260
    ysize 48
    background Frame("images/ui/skin096/btn_glass_idle.png", 12, 10, 12, 10)
    hover_background Frame("images/ui/skin096/btn_glass_hover.png", 12, 10, 12, 10)
    selected_background Frame("images/ui/skin096/btn_glass_pressed.png", 12, 10, 12, 10)
    insensitive_background None
    xpadding 18
    ypadding 6

style notice_action_button_text is button_text:
    font gui.text_font
    size 18
    color VN3_PAPER_HI
    hover_color VN3_GOLD_SOFT
    outlines [(1, "#0B0806CC", 0, 1)]
    xalign 0.5
    yalign 0.5

screen first_run_notice(mode="first", scroll=0):
    modal True
    zorder 100

    default notice_dont_show = True
    default notice_y_adj = Adjustment(scroll, 0, 0, 20)

    # 背景就是主界面夜校空镜，不再用纯黑底；上面再压一层暗罩保证正文可读。
    add Transform("images/bg/classroom_night.png",
                  xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
    add Solid("#0E0A08CC", xysize=(FV_VIEW_W, FV_VIEW_H))

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1280
        ysize 900
        background "vn3_slice_section"
        padding (56, 40, 64, 32)

        vbox:
            spacing 9

            text "PLAYER NOTICE / FIRST LAUNCH" size 13 color VN3_GOLD_SOFT kerning 4
            text "玩家须知" size 40 color VN3_PAPER kerning 6
            text "首次启动　读到底，再推门" size 15 color VN3_DIM
            add Solid(VN3_GOLD) xsize 96 ysize 2
            null height 6

            # 探针/复现用：布局完成后把视口滚到指定初值（默认 scroll=0，正常首启不受影响）。
            if scroll > 0:
                timer 0.25 action notice_y_adj.change(scroll)

            viewport:
                yadjustment notice_y_adj
                ysize 530
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 11
                    xsize 1130
                    text NOTICE_BODY size 20 color VN3_PAPER line_spacing 7

                    null height 10
                    add Solid("#6A563C") xsize 1130 ysize 1
                    null height 8

                    text "[VN3_DISCLAIMER_TITLE]（全文十节）" size 22 color VN3_PAPER kerning 2
                    for dnum, dsum in enumerate(VN3_DISCLAIMER_SUMMARY, 1):
                        text "[dnum]. [dsum]" size 18 color VN3_DIM line_spacing 5
                    null height 6
                    textbutton "阅读《使用条款与免责声明》全文":
                        action Show("vn3_disclaimer_view")
                        text_size 18
                        text_color VN3_GOLD
                        text_hover_color "#F2DFA8"

                    null height 12
                    textbutton "读完了，继续 ▶":
                        action Function(lambda: notice_y_adj.change(notice_y_adj.range))
                        text_size 19
                        text_color VN3_DIM
                        text_hover_color "#D8C796"

            null height 14
            add Solid("#5A3E2E") xsize 1130 ysize 1
            null height 24

            fixed:
                xsize 1130
                ysize 48

                hbox:
                    xalign 0.0
                    yalign 0.5
                    spacing 18

                    button:
                        action ToggleVariable("notice_dont_show")
                        background None
                        padding (0, 0)

                        hbox:
                            spacing 9
                            frame:
                                xysize (20, 20)
                                yalign 0.5
                                background (Solid(VN3_GOLD) if notice_dont_show else Solid("#3E3A32"))
                                if not notice_dont_show:
                                    frame:
                                        xysize (14, 14)
                                        xalign 0.5
                                        yalign 0.5
                                        background Solid("#121411")
                            text "下次不再弹出" size 18 color VN3_INK yalign 0.5

                    button:
                        action Function(vn3_toggle_reduce_motion)
                        selected persistent.reduce_motion
                        background None
                        padding (0, 0)

                        hbox:
                            spacing 9
                            frame:
                                xysize (20, 20)
                                yalign 0.5
                                background (Solid(VN3_GOLD) if persistent.reduce_motion else Solid("#3E3A32"))
                                if not persistent.reduce_motion:
                                    frame:
                                        xysize (14, 14)
                                        xalign 0.5
                                        yalign 0.5
                                        background Solid("#121411")
                            text "减少动画" size 18 color VN3_INK yalign 0.5

                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 12

                    if mode == "review":
                        button:
                            style "notice_action_button"
                            action Hide("first_run_notice")
                            text "关闭" style "notice_action_button_text" color VN3_PAPER
                    elif mode == "menu":
                        button:
                            style "notice_action_button"
                            action Hide("first_run_notice")
                            text "关闭" style "notice_action_button_text" color VN3_PAPER
                        button:
                            style "notice_action_button"
                            action [Function(finish_notice, notice_dont_show), Hide("first_run_notice")]
                            text "我已知晓，进入主菜单" style "notice_action_button_text" color VN3_GOLD_SOFT
                    else:
                        button:
                            style "notice_action_button"
                            action Quit(confirm=True)
                            text "我不同意，退出游戏" style "notice_action_button_text" color "#C0605A"
                        button:
                            style "notice_action_button"
                            action [Function(finish_notice, notice_dont_show), Return()]
                            text "我已知晓，开始游戏" style "notice_action_button_text" color VN3_GOLD_SOFT

    # 模态须知：Esc / 右键不关闭，只能走确认或关闭；不要用 dismiss 拦鼠标，
    # 否则鼠标左键会被当成“跳过对话”，正文区和底部按钮都点不动。
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()







