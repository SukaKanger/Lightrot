# ============================================================
#  VN3 • 历史回想（对齐 VN2 ui2/70_history.rpy）
#  ------------------------------------------------------------
#  深色底板 + 金框；旁白缩进，角色台词带说话人名；空列表中文提示。
# ============================================================

init offset = 1


screen history():

    tag menu

    use game_menu(_("回想"), scroll=None):

        frame:
            xalign 0.5
            yalign 0.5
            xsize 1320
            ysize 720
            background "vn3_slice_section"
            padding (28, 20, 28, 20)

            viewport:
                yinitial 1.0
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    spacing 16

                    if not _history_list:
                        text "还没有可回看的文本记录。":
                            size 22
                            color VN3_DIM
                            xalign 0.5
                            yalign 0.5
                    else:
                        for d in _history_list:

                            $ _h_what = renpy.filter_text_tags(d.what, allow=gui.history_allow_tags)

                            if d.who:
                                hbox:
                                    spacing 12
                                    text d.who:
                                        size 20
                                        color VN3_GOLD
                                        yalign 0.5
                                    text _h_what:
                                        size 21
                                        color VN3_INK
                                        line_spacing 5
                            else:
                                hbox:
                                    spacing 12
                                    null width 34
                                    text _h_what:
                                        size 21
                                        color "#B9B2A0"
                                        line_spacing 5
