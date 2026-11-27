# ============================================================
#  VN3 • 新生入学登记（主角命名）
#  ------------------------------------------------------------
#  姓氏锁死「林」，只让玩家改后面的名。
#  输入清洗在 vn3_state.rpy，离屏期间用 persistent 暂存，
#  Start() 之后由 label start 第一行回写 vn3_player。
# ============================================================

screen vn3_name_entry():
    modal True
    zorder 90

    on "show" action SetVariable("vn3_name_input", persistent.vn3_last_given)

    add Solid("#0E0A08CC")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 530
        background "vn3_slice_section"
        padding (54, 44, 54, 34)

        vbox:
            spacing 14

            text "NIGHT SCHOOL / ADMISSION" size 14 color VN3_GOLD_SOFT kerning 4
            text "入学登记" size 38 color VN3_PAPER kerning 6
            add Solid(VN3_GOLD) xsize 96 ysize 2

            null height 6

            text "你将以「林」这个姓入学。后面的名字，自己写。" size 20 color VN3_INK line_spacing 6
            text "限 1–4 个字符；中文、英文、数字、下划线都行。留空就默认「默」。" size 15 color VN3_DIM

            null height 4

            hbox:
                spacing 10
                yalign 0.5

                frame:
                    xysize (78, 66)
                    background Solid("#221E1A")
                    text "林" size 38 color VN3_GOLD xalign 0.5 yalign 0.5 kerning 2

                frame:
                    xysize (566, 66)
                    background Solid("#161310")
                    padding (18, 8)
                    input:
                        value VariableInputValue("vn3_name_input")
                        length 4
                        copypaste True
                        color VN3_PAPER_HI
                        size 34
                        xalign 0.0
                        yalign 0.5

            null height 8

            hbox:
                spacing 20
                textbutton "确认，推门进去":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    action [Function(vn3_stage_player_name, vn3_name_input), Hide("vn3_name_entry"), Start()]
                    text_size 22
                textbutton "再想想":
                    style "vn3_quick_button"
                    text_style "vn3_quick_button_text"
                    action Hide("vn3_name_entry")
                    text_size 19

    key "game_menu" action Hide("vn3_name_entry")
    key "K_ESCAPE" action Hide("vn3_name_entry")






