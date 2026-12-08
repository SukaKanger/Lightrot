# ============================================================
#  VN3 售后 20261202 · 可复用模态层母版（壳 + 内容槽，净室实现）
#  ------------------------------------------------------------
#  结构（可复制到新作）：遮罩层 → 居中面板 → 标题/副标题槽 → 内容槽(transclude)
#  → 按钮排槽 → 焦点/键盘行为（Tab/方向键移动、回车确认、Esc 取消）。
#  皮肤（VN3 专属，新作必须换掉，不复制）：面板贴图、配色、字号、圆角描边、音效。
#
#  可替换点（调用点传参；壳内不写死任何 VN3 文案 / 角色名 / 剧情变量）：
#    title            标题文本（空串即不显示标题槽）
#    subtitle         副标题/说明文本（空串即不显示）
#    panel_w          面板宽（高由内容撑开）
#    panel_padding    面板内边距 (上,右,下,左)
#    mask_color       遮罩颜色
#    mask_alpha       遮罩不透明度 0..1
#    panel_bg         面板背景贴图/Frame（皮肤槽）
#    title_color / subtitle_color  标题/副标题配色（皮肤槽）
#    zorder           层级
#    cancel_action    Esc / game_menu 触发的取消动作；None 即不绑取消键
#    modal            是否模态拦截底层交互
#  内容槽：调用方在 `use vn3_modal_shell(...)` 后的代码块内自由摆放
#          正文 / 输入框 / 选项列表 / 按钮组；头像/说话人由调用方传路径或留空。
# ============================================================

init offset = 2

# ---------- 模态弹窗共享按钮（壳内统一按钮排；皮肤件集中在母版，换肤只改这一组） ----------
# 主菜单语汇：暗面板上不挂浅色纸条，常态透明 / 悬停沙金玻璃条 / 文字奶油白描深边。
# 结构可复制；贴图与配色属 VN3 皮肤槽，新作必须整体替换。
style vn3_modal_btn is button:
    background Frame("images/ui/skin096/btn_glass_idle.png", 12, 10, 12, 10)
    hover_background Frame("images/ui/skin096/btn_glass_hover.png", 12, 10, 12, 10)
    selected_background Frame("images/ui/skin096/btn_glass_pressed.png", 12, 10, 12, 10)
    insensitive_background None
    xpadding 24
    ypadding 10
    left_margin 8
    right_margin 8

style vn3_modal_btn_text is button_text:
    font gui.text_font
    size 22
    kerning 1.0
    color VN3_PAPER_HI
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD
    insensitive_color VN3_FAINT
    outlines [(1, "#0B0806CC", 0, 1)]
    text_align 0.5
    xalign 0.5

# 次级按钮（取消 / 再想想）：同玻璃底语汇，常态玻璃条 + 悬停沙金玻璃 + 按下金压，文字用次级奶油色。
style vn3_modal_ghost is vn3_modal_btn:
    background Frame("images/ui/skin096/btn_glass_idle.png", 12, 10, 12, 10)
    hover_background Frame("images/ui/skin096/btn_glass_hover.png", 12, 10, 12, 10)
    selected_background Frame("images/ui/skin096/btn_glass_pressed.png", 12, 10, 12, 10)
    insensitive_background None

style vn3_modal_ghost_text is vn3_modal_btn_text:
    color VN3_PAPER
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD_SOFT

screen vn3_modal_shell(title="", subtitle="", panel_w=640,
                       panel_padding=(30, 26, 30, 24),
                       mask_color="#0B0806", mask_alpha=0.78,
                       panel_bg="vn3_slice_section",
                       title_color=VN3_INK, subtitle_color=VN3_DIM,
                       panel_yalign=0.5,
                       zorder=110, cancel_action=None, modal=True):

    modal modal
    zorder zorder

    # 遮罩层：压在当前主菜单 / 当前场景之上，不切场景、不黑屏回主菜单。
    add Solid(mask_color) xysize (FV_VIEW_W, FV_VIEW_H) alpha mask_alpha

    frame:
        xalign 0.5
        yalign panel_yalign
        xsize panel_w
        background panel_bg
        padding panel_padding

        vbox:
            spacing 18

            if title:
                text title:
                    size 24
                    color title_color
                    xalign 0.5

            if subtitle:
                text subtitle:
                    size 15
                    color subtitle_color
                    xalign 0.5

            # 内容槽：确认按钮组 / 选项列表 / 输入框 / 正文都从这里注入。
            transclude

    # 键盘取消：Esc 与 game_menu 键走同一取消动作；未传 cancel_action 不绑。
    if cancel_action:
        key "K_ESCAPE" action cancel_action
        key "game_menu" action cancel_action
