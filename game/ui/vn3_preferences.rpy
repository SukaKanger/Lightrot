# ============================================================
#  VN3 • 设置面板（对齐 VN2 ui2/40_preferences.rpy 版式）
#  ------------------------------------------------------------
#  两列自然堆叠 + 通栏底栏收口；所有项即时写入 persistent / preferences。
#  字号三档落 persistent.vn3_text_scale，对白与人名实时读，不写死 init。
# ============================================================

init offset = 1

define VN3_SET_COL_W = 700


screen vn3_section(title, delay=0.0, w=None, side="fade", h=None):
    frame:
        background "vn3_set_frame"
        xsize (w if w else VN3_SET_COL_W)
        if h:
            ysize h
        padding (24, 14, 24, 8)
        if side == "left":
            at vn3_slide_left(delay)
        elif side == "right":
            at vn3_slide_right(delay)
        else:
            at vn3_fade(delay)

        vbox:
            spacing 8

            text title:
                style "vn3_text"
                font "fonts/NotoSerifCJKsc-Regular.otf"
                size 24
                color "#6B4A22"
                kerning 2.0
                yoffset 2

            add "vn3_set_divider":
                xysize (((w - 68) if w else 632), 2)

            transclude


screen preferences():

    tag menu

    $ ts = persistent.vn3_text_scale
    $ cur_size = VN3_TEXT_SCALES[ts][1]
    $ ch_n, cg_n, end_n = vn3_progress()

    use game_menu(_("设置"), scroll="viewport", menu_bg=False):

        vbox:
            spacing 16
            xsize 1460

            hbox:
                spacing 30

                # ---------- 左列：显示 / 文字 / 背景与其他 ----------
                vbox:
                    spacing 10

                    use vn3_section("显示", 0.00, side="fade"):
                        vbox:
                            spacing 8

                            text "窗口模式":
                                style "vn3_paper_small"

                            hbox:
                                spacing 12

                                textbutton "窗口":
                                    style "vn3_set_btn"
                                    text_style "vn3_set_btn_text"
                                    action Preference("display", "window")

                                textbutton "全屏":
                                    style "vn3_set_btn"
                                    text_style "vn3_set_btn_text"
                                    action Preference("display", "fullscreen")

                            text "（F11 / Alt+Enter 也能切换全屏）":
                                style "vn3_paper_small"
                                color "#5E4C37"

                    use vn3_section("文字", 0.06, side="fade"):
                        vbox:
                            spacing 4

                            text "文字速度":
                                style "vn3_paper_text"
                                size 21

                            bar value Preference("text speed") style "vn3_set_bar" xsize 628

                            $ cps_on = (preferences.text_cps or 0) > 0

                            textbutton ("逐字显示：开（打字音会响）" if cps_on else "逐字显示：关（文字瞬间出现）"):
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Preference("text speed", 0 if cps_on else 28)

                            text "关掉后文字瞬间出完，也不会播打字音":
                                style "vn3_paper_small"
                                color "#5E4C37"

                            null height 4

                            text "自动播放等待":
                                style "vn3_paper_text"
                                size 21

                            bar value Preference("auto-forward time") style "vn3_set_bar" xsize 628

                            null height 6

                            text "字号　当前 [cur_size] px":
                                style "vn3_paper_text"
                                size 21

                            hbox:
                                spacing 12

                                for i, item in enumerate(VN3_TEXT_SCALES):
                                    textbutton item[0]:
                                        style "vn3_set_btn"
                                        text_style "vn3_set_btn_text"
                                        selected (ts == i)
                                        action Function(vn3_set_text_scale, i)

                    use vn3_section("背景与其他", 0.12, side="fade"):
                        vbox:
                            spacing 8

                            hbox:
                                spacing 16
                                text "主菜单背景":
                                    style "vn3_paper_text"
                                    size 20
                                    yalign 0.5
                                textbutton "[vn3_ambience_label()]":
                                    style "vn3_set_btn"
                                    text_style "vn3_set_btn_text"
                                    action Function(vn3_cycle_ambience)

                            text "跟随时间：06:00–18:00 白天，其余夜晚":
                                style "vn3_paper_small"
                                color "#5E4C37"

                            textbutton "减少动画（晕动症友好）":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                selected persistent.reduce_motion
                                action Function(vn3_toggle_reduce_motion)

                            text ("开启后转场降到 0.12s 纯淡入，光影接近静止"):
                                style "vn3_paper_small"
                                color "#5E4C37"

                            textbutton ("对白面板：[vn3_hud_skin_label()]（点击切回旧米色阅读面板）"
                                        if not vn3_hud_is_legacy() else
                                        "对白面板：[vn3_hud_skin_label()]（点击切回新版暗金界面）"):
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Function(vn3_toggle_hud_skin)

                            text "新版为暗金磨砂玻璃；旧米色面板保留可切，不影响剧情与字号":
                                style "vn3_paper_small"
                                color "#5E4C37"

                            textbutton ("主菜单流光：开（金纹缓慢游走）" if persistent.vn3_logo_flow else "主菜单流光：关（静态金纹）"):
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                selected persistent.vn3_logo_flow
                                action Function(vn3_toggle_logo_flow)

                            text "关闭后标题金纹静止，降低低端机每帧滚动重绘":
                                style "vn3_paper_small"
                                color "#5E4C37"

                            hbox:
                                spacing 16
                                yalign 0.5

                                textbutton "跳过转场动画":
                                    style "vn3_set_btn"
                                    text_style "vn3_set_btn_text"
                                    action InvertSelected(Preference("transitions", "toggle"))

                                textbutton "重新阅读玩家须知":
                                    style "vn3_set_btn"
                                    text_style "vn3_set_btn_text"
                                    action Show("first_run_notice", mode="review")

                            textbutton "阅读免责声明全文":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Function(renpy.show_screen, "vn3_disclaimer_view")

                # ---------- 右列：音量 / 快进 / 界面反馈 ----------
                vbox:
                    spacing 10

                    use vn3_section("音量", 0.03, side="fade"):
                        vbox:
                            spacing 4

                            text "音乐":
                                style "vn3_paper_text"
                                size 21
                            bar value Preference("music volume") style "vn3_set_bar" xsize 628

                            null height 4

                            text "音效 / 环境音":
                                style "vn3_paper_text"
                                size 21
                            bar value Preference("sound volume") style "vn3_set_bar" xsize 628

                            null height 4

                            text "语音":
                                style "vn3_paper_text"
                                size 21
                            bar value Preference("voice volume") style "vn3_set_bar" xsize 628

                            null height 4

                            textbutton "角色说话时自动压低音乐":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                selected preferences.emphasize_audio
                                action Preference("emphasize audio", "toggle")

                            text ("开：音乐自动退到约 18%" if preferences.emphasize_audio else "关：音乐保持当前音量"):
                                style "vn3_paper_small"
                                color "#5E4C37"

                            null height 8

                            textbutton "全部静音":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Preference("all mute", "toggle")

                    use vn3_section("快进", 0.09, side="fade"):
                        vbox:
                            spacing 6

                            textbutton "跳过未读文本":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Preference("skip", "toggle")

                            text ("开：连没读过的也跳过" if preferences.skip_unseen else "关：只跳已读（推荐）"):
                                style "vn3_paper_small"
                                color "#5E4C37"

                            null height 4

                            textbutton "选项之后继续跳过":
                                style "vn3_set_btn"
                                text_style "vn3_set_btn_text"
                                action Preference("after choices", "toggle")

                            text "（选项本身一定会打断跳过）":
                                style "vn3_paper_small"
                                color "#5E4C37"

                    use vn3_section("界面反馈", 0.12, side="fade"):
                        vbox:
                            spacing 6

                            text "点击 / 悬停：轻量界面音":
                                style "vn3_paper_small"
                            text "返回 / 翻页 / 存档 / 确认：独立音色":
                                style "vn3_paper_small"
                            text "菜单行 hover：深色玻璃条压亮并右推 12px":
                                style "vn3_paper_small"

                            null height 8

                            text "存档与版本":
                                style "vn3_paper_text"
                                size 21
                            text "章节 [VN3_CHAPTER_TOTAL] / CG [VN3_CG_TOTAL] 张 / 结局 [VN3_ENDING_TOTAL] 个　｜　自动 5 槽 / 手动 9×6":
                                style "vn3_paper_small"

            # 20:9 窄长屏兜底：底部留一档安全距，最后一项不贴边。
            null height 36

