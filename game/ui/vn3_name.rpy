# ============================================================
#  VN3 • 新生入学登记（主角命名）· 复用模态母版壳
#  ------------------------------------------------------------
#  姓氏锁死「林」，只让玩家改后面的名。输入清洗在 vn3_state.rpy，
#  离屏期间用 persistent 暂存，Start() 之后由 label start 第一行回写 vn3_player。
#  旧版独立面板实现见 vn3_name.rpy.bak_20261202（保留未启用，未删除）。
#  输入框无 mask、不禁 IME、允许粘贴；键盘 Esc 走母版 cancel_action 取消。
# ============================================================

screen vn3_name_entry():
    modal True
    zorder 90

    on "show" action SetVariable("vn3_name_input", persistent.vn3_last_given)

    use vn3_modal_shell(
        title="入学登记",
        subtitle="你将以「林」这个姓入学。后面的名字，自己写。限 1–4 个字符；中文、英文、数字、下划线都行。留空就默认「默」。",
        panel_w=820,
        panel_padding=(44, 54, 34, 54),
        cancel_action=Hide("vn3_name_entry"),
    ):

        # 主确认按钮与输入框同行：安卓弹起系统键盘后底部被遮挡，旧版按钮
        # 落在输入框下方一排，会被键盘整块盖住。把主操作提到与输入框同一行，
        # 留在面板垂直中部，键盘弹起后仍可点到；次级「再想想」放第二排。
        hbox:
            spacing 10
            yalign 0.5

            frame:
                xysize (78, 66)
                background Solid("#221E1A")
                text "林" size 38 color VN3_GOLD xalign 0.5 yalign 0.5 kerning 2

            frame:
                xysize (420, 66)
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

            textbutton "确认":
                style "vn3_modal_btn"
                text_style "vn3_modal_btn_text"
                action [Function(vn3_stage_player_name, vn3_name_input), Hide("vn3_name_entry"), Start()]
                text_size 22

        null height 8

        hbox:
            spacing 20
            xalign 0.5

            textbutton "再想想":
                style "vn3_modal_ghost"
                text_style "vn3_modal_ghost_text"
                action Hide("vn3_name_entry")
                text_size 19






