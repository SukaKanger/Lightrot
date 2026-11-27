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
        # Ren'Py layout 内置长句（00layout.rpy layout.MAIN_MENU / QUIT 等）
        "Are you sure you want to return to the main menu?\nThis will lose unsaved progress.":
            "确定要回到主菜单吗？未保存的进度将会丢失。",
        "Are you sure you want to quit?":
            "确定要退出游戏吗？未保存的进度将会丢失。",
        "Loading will lose unsaved progress.\nAre you sure you want to do this?":
            "读取存档将丢失未保存的进度，确定继续吗？",
        "Are you sure you want to delete this save?":
            "确定要删除这个存档吗？",
        "Are you sure you want to overwrite your save?":
            "确定要覆盖这个存档吗？",
        "Are you sure you want to continue where you left off?":
            "确定要从上次离开处继续吗？",
        "Are you sure you want to end the replay?":
            "确定要结束本次回放吗？",
        "Are you sure you want to begin skipping?":
            "确定要开始快进吗？",
        "Are you sure you want to skip to the next choice?":
            "确定要快进到下一个选项吗？",
        "Are you sure you want to skip unseen dialogue to the next choice?":
            "确定要连未读文本一起快进到下一个选项吗？",
        "Are you sure?": "确定要继续吗？",
    }

    VN3_NOTIFY_MAP = {
        "Quick saved": "已快速存档",
        "Quick loaded": "已快速读取",
    }

    # 显示名 → 立绘 tag 兜底映射（vn3_speaker 缺失时按名字反查）。
    VN3_NAME_TO_TAG = {
        "林默": "linmo",
        "周叙": "ziyu",
        "陈朗": "chenlang",
        "宋辞": "songci",
        "方远": "fangyuan",
        "林渊": "linyuan",
        "贺明远": "principal",
        "郑老师": "zheng",
    }

    # 胸像裁切表（1024×1024 全身立绘上的正方形头肩区域，源像素 crop=(x, y, w, h)）。
    # 300 方窗贴着头顶下缘起裁，头上移、脸在卡内占比更大；x 以头部 80px 窄带中心对齐。
    VN3_BUST_CROP = {
        "linmo":     (498, 72, 300, 300),
        "ziyu":      (498, 72, 300, 300),
        "chenlang":  (359, 57, 300, 300),
        "fangyuan":  (383, 90, 300, 300),
        "linyuan":   (328, 30, 300, 300),
        "principal": (344, 0, 300, 300),
        "songci":    (374, 45, 300, 300),
        "zheng":     (342, 55, 300, 300),
    }

    def vn3_bust_crop(tag):
        """按 tag 取头肩正方形裁切框；未知 tag 回退居中偏上的通用方窗。"""
        return VN3_BUST_CROP.get(tag, (212, 0, 600, 600))

    def vn3_avatar_path(tag, expr):
        """按 tag+expr 找立绘；缺差分图回退 neutral；再缺返回 None（占位）。"""
        if not tag:
            return None
        expr = expr or "neutral"
        candidates = [
            "images/chr/%s/%s_%s.png" % (tag, tag, expr),
            "images/chr/%s/%s_neutral.png" % (tag, tag),
        ]
        for p in candidates:
            if renpy.loadable(p):
                return p
        return None

    def vn3_resolve_avatar(who):
        """头像与舞台同源：优先 vn3_speaker tag，回退名字映射；返回图片路径或 None。
        旁白 / 无说话人（who 为 None）一律返回 None，走统一占位空槽。
        主角是第一人称视角，永不返回头像（配合 HUD 整卡隐藏，不露占位块）。"""
        if who is None:
            return None
        tag = store.vn3_speaker
        if not tag:
            tag = VN3_NAME_TO_TAG.get(who)
        if not tag or tag == "linmo":
            return None
        expr = store.vn3_stage_expr.get(tag, "neutral")
        return vn3_avatar_path(tag, expr)

    def vn3_confirm_text(msg):
        if msg in VN3_CONFIRM_MAP:
            return VN3_CONFIRM_MAP[msg]
        # 兜底：任何未命中的英文一律给通用中文句，不许英文原样漏出；
        # 已经是中文（无拉丁字母）的消息原样返回。
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "操作需要确认：确定后将执行该操作，未保存的进度可能丢失。"
        return msg

    def vn3_notify_text(msg):
        if msg in VN3_NOTIFY_MAP:
            return VN3_NOTIFY_MAP[msg]
        if msg and any((c.isascii() and c.isalpha()) for c in str(msg)):
            return "提示：界面消息。"
        return msg

    # 回主菜单确认框的文案常量（与 layout.MAIN_MENU 同源），用于区分按钮文案
    VN3_MAINMENU_CONFIRM = "Are you sure you want to return to the main menu?\nThis will lose unsaved progress."

    def vn3_is_mainmenu_confirm(msg):
        return msg == VN3_MAINMENU_CONFIRM


# ---------- 工具栏（底栏左下，图标 + 文字） ----------
# 参考 067 斜角·细线：每个功能都必须是可点的按钮，图标在前、文字在后，
# 不是一排裸文字。图标 32px，文字 24px，命中区由 padding 撑开。

style vn3_hud_tool_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    padding (10, 7, 10, 7)

style vn3_hud_tool_text is button_text:
    font gui.text_font
    size 24
    kerning 1
    color "#6D4B37"
    hover_color "#3E2A1F"
    selected_color "#3E2A1F"
    insensitive_color "#A99585"

style vn3_067_body is say_dialogue:
    color "#5A3A28"


screen vn3_hud_tool_row():

    $ _hud_skip = bool(config.skipping)
    $ _hud_afm = bool(preferences.afm_enable)

    hbox:
        spacing 16

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("history")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/history.png" xysize (32, 32)
                text "回想" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            selected _hud_skip
            action Skip()
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/skip_hover.png" if _hud_skip else "gui/vn3_067/icons/skip.png") xysize (32, 32)
                text "跳过" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            selected _hud_afm
            action Preference("auto-forward", "toggle")
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/auto_hover.png" if _hud_afm else "gui/vn3_067/icons/auto.png") xysize (32, 32)
                text "自动" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action Rollback()
            hbox:
                spacing 9
                add "gui/vn3_067/icons/back.png" xysize (32, 32)
                text "回退" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("save")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/save.png" xysize (32, 32)
                text "存档" style "vn3_hud_tool_text"

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("preferences")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/config.png" xysize (32, 32)
                text "设置" style "vn3_hud_tool_text"


# ---------- 对白窗（v4 · 240 头像卡垂直居中 + 卡底文字层名牌 + 粗边液态玻璃） ----------
# 正文框 1680×270；右侧头像卡 240×240（xpos 1416, ypos 15，框内垂直居中）；
# 头像内容 228×228（四周内缩 6px）；名字直接压在卡底文字层，无独立气泡框。
# 玻璃底 / 描边 / 占位块全部为离线烘焙静态贴图，运行时只做铺放，不做实时模糊。

screen say(who, what):

    style_prefix "say"

    $ _laneB_avatar = vn3_resolve_avatar(who)
    $ _laneB_body_size = max(28, min(30, vn3_dialogue_size()))
    $ _laneB_tag = store.vn3_speaker or VN3_NAME_TO_TAG.get(who)
    $ _laneB_has_who = who is not None
    $ _laneB_is_protagonist = _laneB_has_who and (_laneB_tag == "linmo")
    $ _laneB_has_portrait = bool(_laneB_avatar)
    # 主角不露头像卡：整卡不画，也不留占位块；姓名单独落在正文左上。
    $ _laneB_show_card = _laneB_has_who and not _laneB_is_protagonist
    $ _laneB_body_w = 1320 if _laneB_show_card else 1560
    $ _laneB_portrait = None
    if _laneB_has_portrait:
        # 先按头肩方窗裁出胸像，再 cover 缩放到 228×228（四周内缩 6px），超出部分裁掉，
        # 头像子画面被严格约束在 240×240 卡框内，不外溢到正文区。
        $ _laneB_portrait = Transform(
            _laneB_avatar,
            crop=vn3_bust_crop(_laneB_tag),
            xysize=(258, 258),
            fit="cover",
        )

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset -18
        xsize 1680
        ysize 270
        background Transform(Frame("gui/vn3_067/textbox_glass.png", 24, 24), alpha=0.88)
        padding (0, 0, 0, 0)

        fixed:

            if _laneB_show_card:

                # 右侧头像卡 270×270，正好占满 270 高正文框；头像内缩 6px。
                # 层序：卡底玻璃 → 胸像（258×258）→ 粗边描边高光层；
                # 有 who 但缺立绘时用同尺寸档案编号占位块，不画 "?"。
                fixed:
                    xpos 1396
                    ypos 0
                    xysize (270, 270)

                    add "gui/vn3_067/portrait_card_270.png" xysize (270, 270)

                    if _laneB_has_portrait:
                        add AlphaMask(_laneB_portrait, "gui/vn3_067/portrait_mask_258.png") xpos 6 ypos 6 xysize (258, 258)
                    else:
                        add "gui/vn3_067/portrait_placeholder_258.png" xpos 6 ypos 6 xysize (258, 258)

                    add "gui/vn3_067/portrait_overlay_270.png" xysize (270, 270)

                    # 名字压在卡底文字层，不挂独立气泡。
                    fixed:
                        xpos 8
                        ypos 200
                        xsize 254
                        ysize 54

                        text who id "who":
                            size 46
                            color "#5B3A28"
                            outlines [(3, "#F1E4CEE6", 0, 0), (1, "#5B3A28", 1, 1)]
                            xalign 0.5
                            yalign 0.5
                            text_align 0.5

            # 主角说话：不画头像卡，姓名落在正文左上，正文整幅铺开。
            if _laneB_is_protagonist:
                text who id "who":
                    size 34
                    color "#5B3A28"
                    outlines [(2, "#F1E4CEE6", 0, 0), (1, "#5B3A28", 1, 1)]
                    xpos 56
                    ypos 12

            # 正文：有头像时宽 1320 避让右卡；主角/旁白回到 1560 铺开。
            text what id "what":
                style "vn3_067_body"
                size _laneB_body_size
                color "#5A3A28"
                xpos 56
                ypos (58 if _laneB_is_protagonist else (26 if _laneB_show_card else 38))
                xsize _laneB_body_w
                line_spacing (6 if _laneB_is_protagonist else 8)
                text_align 0.0

            # 工具栏：正文框左下，紧贴下缘，不压正文。
            fixed:
                xpos 44
                ypos 212
                use vn3_hud_tool_row()


# ---------- quick_menu 置空：导航由自家工具栏承担 ----------

screen quick_menu():
    pass

screen quick_menu() variant "touch":
    pass


# ---------- 系统确认框（中文） ----------

screen confirm(message, yes_action, no_action):
    modal True
    zorder 110

    # 确认框不再是纯黑遮罩：压一层全屏霜化玻璃底
    use vn3_glass_bg(0.85)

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

                $ _no_label = "返回" if vn3_is_mainmenu_confirm(message) else "取消"

                textbutton "确定":
                    style "vn3_btn"
                    text_style "vn3_btn_text"
                    background None
                    hover_background None
                    text_color VN3_PAPER
                    text_hover_color VN3_GOLD_SOFT
                    sensitive True
                    action [Play("sound", "audio/ui/confirm.wav"), yes_action]

                textbutton _no_label:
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
    fixed:
        add Solid("#0E1418E6") xalign 0.5 xoffset -160 ypos 36 ysize 48 xsize 320
        text "跳过中…":
            xalign 0.5
            ypos 36
            yoffset 12
            size 20
            color VN3_GOLD


# ---------- 通知浮层（英文消息映射为中文） ----------

screen notify(message):
    if message:
        zorder 120

        frame:
            xalign 0.5
            ypos 96
            background "vn3_slice_section"
            padding (22, 12, 22, 12)

            text vn3_notify_text(message):
                size 19
                color VN3_GOLD_SOFT

        # 通知条自动隐藏：3 秒后收起，避免与标题 / 分页条叠住不走
        timer 3.0 action Hide("notify")


# ---------- 选项屏 ----------

screen choice(items):

    vbox:
        spacing 18
        xalign 0.5
        yalign 0.5

        for i, (caption, action, kw) in enumerate(items):
            textbutton caption:
                action action
                style "vn3_btn"
                text_style "vn3_btn_text"
                xsize 640
                text_size 26
                text_xalign 0.5
                at vn3_row_in(vn3_stagger(i)), vn3_nudge(12)

