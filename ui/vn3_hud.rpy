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
    # 沿用 1.28.15 的原始裁切位置：y=0、320 方窗；只缩显示尺寸，不再改裁切框。
    VN3_BUST_CROP = {
        "linmo":     (381, 0, 320, 320),
        "ziyu":      (493, 0, 320, 320),
        "chenlang":  (367, 0, 320, 320),
        "fangyuan":  (364, 0, 320, 320),
        "linyuan":   (352, 0, 320, 320),
        "principal": (364, 0, 320, 320),
        "songci":    (347, 0, 320, 320),
        "zheng":     (344, 0, 320, 320),
    }

    def vn3_avatar_expr(tag):
        """头像表情与舞台同源：统一取 stage_expr，缺省 neutral。
        头像路径与裁切框都走这一个取值口，避免脸换了头像还是旧表情。"""
        if not tag:
            return "neutral"
        return store.vn3_stage_expr.get(tag, "neutral")

    def vn3_bust_crop(tag, expr="neutral"):
        """按 tag+表情取离线实测的头肩方窗裁切框；缺表情回退 neutral/首行；
        无表再回退旧固定 320 方窗。tweak_dx/dy 为人工微调预留，默认 0。"""
        row = VN3_AVATAR_CROP.get(tag)
        if row:
            r = row.get(expr) or next(iter(row.values()))
            x, y, w, h = r["crop_xywh"]
            dx = int(r.get("tweak_dx", 0) or 0)
            dy = int(r.get("tweak_dy", 0) or 0)
            side_ov = r.get("side_ov")
            if side_ov:
                w = h = int(side_ov)
            return (x + dx, y + dy, w, h)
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
        旁白 / 无说话人（who 为 None）一律返回 None，走统一占位空槽。"""
        if who is None:
            return None
        tag = store.vn3_speaker
        if not tag:
            tag = VN3_NAME_TO_TAG.get(who)
        if not tag:
            return None
        expr = vn3_avatar_expr(tag)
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

# 新版暗金皮肤下的工具栏文字：奶油/暗部层级，描深边保证玻璃上可读。
# 常态提亮到 PAPER（DIM 在深玻璃上偏灰、与正文第四行贴得过近时辨识不足）。
style vn3_hud_tool_text_dark is vn3_hud_tool_text:
    color VN3_PAPER
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI
    insensitive_color VN3_FAINT
    outlines [(1, "#0B0806CC", 0, 1)]

style vn3_067_body is say_dialogue:
    color "#5A3A28"


screen vn3_hud_tool_row():

    $ _hud_skip = bool(config.skipping)
    $ _hud_afm = bool(preferences.afm_enable)
    $ _tool_ts = "vn3_hud_tool_text_dark" if not vn3_hud_is_legacy() else "vn3_hud_tool_text"

    hbox:
        spacing 16

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("history")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/history.png" xysize (32, 32)
                text "回想" style _tool_ts

        button:
            style "vn3_hud_tool_button"
            selected _hud_skip
            action Skip()
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/skip_hover.png" if _hud_skip else "gui/vn3_067/icons/skip.png") xysize (32, 32)
                text "跳过" style _tool_ts

        button:
            style "vn3_hud_tool_button"
            selected _hud_afm
            action Preference("auto-forward", "toggle")
            hbox:
                spacing 9
                add ("gui/vn3_067/icons/auto_hover.png" if _hud_afm else "gui/vn3_067/icons/auto.png") xysize (32, 32)
                text "自动" style _tool_ts

        button:
            style "vn3_hud_tool_button"
            action Rollback()
            hbox:
                spacing 9
                add "gui/vn3_067/icons/back.png" xysize (32, 32)
                text "回退" style _tool_ts

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("save")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/save.png" xysize (32, 32)
                text "存档" style _tool_ts

        button:
            style "vn3_hud_tool_button"
            action ShowMenu("preferences")
            hbox:
                spacing 9
                add "gui/vn3_067/icons/config.png" xysize (32, 32)
                text "设置" style _tool_ts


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
    # 所有说话人统一走卡位：主角用档案占位，配角用立绘胸像。
    $ _laneB_show_card = _laneB_has_who
    $ _laneB_body_w = 1320 if _laneB_show_card else 1560

    # 皮肤分支：new=096 暗金（默认）；legacy=067 米色阅读面板（旧实现保留可切）。
    $ _legacy = vn3_hud_is_legacy()
    $ _body_color = "#5A3A28" if _legacy else VN3_PAPER_HI
    $ _name_color = "#5B3A28" if _legacy else VN3_GOLD_SOFT
    $ _card_img = "gui/vn3_067/portrait_card_270.png" if _legacy else "vn3_card_dark"
    $ _ph_img = "gui/vn3_067/portrait_placeholder_232.png" if _legacy else None
    $ _ov_img = "gui/vn3_067/portrait_overlay_270.png" if _legacy else None
    $ _name_outline = [(3, "#F1E4CEE6", 0, 0), (1, "#5B3A28", 1, 1)] if _legacy else [(1, "#0B0806CC", 0, 1)]
    $ _body_outline = [] if _legacy else [(1, "#0B0806B3", 0, 1)]

    $ _laneB_portrait = None
    if _laneB_has_portrait:
        # 先按头肩方窗裁出胸像，再 cover 缩放到 228×228（四周内缩 6px），超出部分裁掉，
        # 头像子画面被严格约束在 240×240 卡框内，不外溢到正文区。
        $ _laneB_portrait = Transform(
            _laneB_avatar,
            crop=vn3_bust_crop(_laneB_tag, vn3_avatar_expr(_laneB_tag)),
            # 与蒙版槽位同尺寸 232：旧版先缩到 258 再被蒙版压到 232，
            # 胸像被二次缩小、人物在卡里显得很小。这里一次缩到槽位尺寸。
            xysize=(232, 232),
            fit="cover",
        )

    window:
        id "window"
        xalign 0.5
        yalign 1.0
        yoffset -18
        xsize 1680
        ysize 270
        background (Transform(Frame("gui/vn3_067/textbox_glass.png", 24, 24), alpha=0.88)
                    if _legacy else Transform("vn3_slice_section", alpha=0.86))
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

                    add _card_img xysize (270, 270)

                    if _laneB_has_portrait:
                        add AlphaMask(_laneB_portrait, "gui/vn3_067/portrait_mask_232.png") xpos 19 ypos 19 xysize (232, 232)
                    elif _legacy:
                        add _ph_img xpos 19 ypos 19 xysize (232, 232)
                    else:
                        # 新版：缺立绘时用深褐占位块，不铺旧米色档案图。
                        add Solid(VN3_PANEL_HI) xpos 19 ypos 19 xysize (232, 232)

                    if _ov_img:
                        add _ov_img xysize (270, 270)

                    # 名字落卡底独立条带：先压半透明深色底，再写名，
                    # 避免金字直接叠在胸像脸/胸口上；条带收在卡底 54px 内，不压面部。
                    fixed:
                        xpos 8
                        ypos 208
                        xsize 254
                        ysize 52

                        add Solid("#0B0806B8") xysize (254, 52)
                        text who id "who":
                            size 40
                            color _name_color
                            outlines _name_outline
                            xalign 0.5
                            yalign 0.5
                            text_align 0.5

            # 正文：有头像时宽 1320 避让右卡；旁白回到 1560 铺开。
            text what id "what":
                style "vn3_067_body"
                size _laneB_body_size
                color _body_color
                outlines _body_outline
                xpos 56
                ypos (26 if _laneB_show_card else 38)
                xsize _laneB_body_w
                line_spacing 8
                text_align 0.0

            # 工具栏：正文框左下，下缘留一档间距，长文第四行不压工具行。
            fixed:
                xpos 44
                ypos 220
                use vn3_hud_tool_row()


# ---------- quick_menu 置空：导航由自家工具栏承担 ----------

screen quick_menu():
    pass

screen quick_menu() variant "touch":
    pass


# ---------- 系统确认框（中文 · 复用模态母版壳） ----------
# 旧版独立面板实现见同目录 vn3_hud.rpy.bak_20261202（保留未启用，未删除）。

screen confirm(message, yes_action, no_action):
    $ _msg = vn3_confirm_text(message)
    $ _no_label = "返回" if vn3_is_mainmenu_confirm(message) else "取消"

    use vn3_modal_shell(title=_msg, panel_w=640, cancel_action=no_action):

        hbox:
            spacing 20
            xalign 0.5

            textbutton "确定":
                style "vn3_modal_btn"
                text_style "vn3_modal_btn_text"
                action [Play("sound", "audio/ui/confirm.wav"), yes_action]

            textbutton _no_label:
                style "vn3_modal_ghost"
                text_style "vn3_modal_ghost_text"
                action no_action

    key "K_RETURN" action yes_action


# ---------- 跳过指示（中文） ----------

screen skip_indicator():
    # 跳过指示条必须落在内容安全区内：安卓顶部状态栏/系统条会留出黑边，
    # 旧版固定 ypos 36 会钻进顶部黑边；下移到与通知条同一档（88），避开上下黑边。
    # 对比度按“暗光场景一眼可见”重做：深底 + 上下金线 + 亮奶油字 + 黑描边。
    # 选项/确认弹窗自带全屏遮罩，跳过条会被压暗成灰字；这两类弹窗打开时直接不画，
    # 避免玩家误以为“跳过失效”或看到一条几乎看不清的残条。
    if renpy.get_screen("choice") is None and renpy.get_screen("confirm") is None:
        fixed:
            xalign 0.5
            ypos 88
            xsize 360
            ysize 52

            add Solid("#080604F2")
            add Solid(VN3_GOLD_SOFT) xysize (360, 2) ypos 0
            add Solid(VN3_GOLD_SOFT) xysize (360, 2) ypos 50

            text "跳过中…":
                xalign 0.5
                yalign 0.5
                size 22
                color "#FFF3D2"
                bold True
                outlines [(2, "#000000", 0, 1)]


# ---------- 通知浮层（英文消息映射为中文） ----------

screen notify(message):
    if message:
        zorder 120

        frame:
            xalign 0.5
            ypos 148
            background "vn3_slice_section"
            padding (22, 12, 22, 12)

            text vn3_notify_text(message):
                size 19
                color VN3_GOLD_SOFT

        # 通知条自动隐藏：3 秒后收起，避免与标题 / 分页条叠住不走
        timer 3.0 action Hide("notify")


# ---------- 选项屏（复用模态母版壳；压在当前场景上，不切场景） ----------

screen choice(items):

    use vn3_modal_shell(panel_w=720, panel_yalign=0.72, mask_alpha=0.58, cancel_action=None):

        vbox:
            spacing 18
            xalign 0.5

            for i, (caption, action, kw) in enumerate(items):
                textbutton caption:
                    action action
                    style "vn3_modal_btn"
                    text_style "vn3_modal_btn_text"
                    xsize 640
                    text_size 26
                    text_xalign 0.5
                    at vn3_row_in(vn3_stagger(i)), vn3_nudge(12)

