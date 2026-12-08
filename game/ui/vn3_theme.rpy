# ============================================================
#  VN3《光蚀之处》• 主题层
#  ------------------------------------------------------------
#  皮肤：096「双切·沙金」半透明磨砂版。
#  深褐底 + 沙金+奶油玻璃；按钮/卡片/小窗统一低温磨砂，底图透出来。
#  动效一律缓动；减少动画时由调用点改挂 vn3_flat。
# ============================================================

init offset = 1

define VN3_GOLD      = "#C49654"
define VN3_GOLD_SOFT = "#E0B876"
define VN3_GOLD_DIM  = "#8C6A3C"
define VN3_INK       = "#F4ECDC"
define VN3_DIM       = "#D0C0A6"
define VN3_FAINT     = "#9C8A70"
define VN3_PANEL     = "#1A1610"
define VN3_PANEL_HI  = "#282218"
define VN3_PAPER     = "#F4ECDC"
define VN3_PAPER_HI  = "#FCF6EA"
define VN3_PAPER_INK = "#2C241A"

# 096 深色磨砂玻璃分区板：底图透出，细沙金边
image vn3_slice_section = Frame("images/ui/skin096/panel_glass.png", 16, 16, 16, 16)

# 096 奶油磨砂玻璃卡：主菜单进度、设置底栏、关于强调块
image vn3_slice_paper = Frame("images/ui/skin096/card_glass.png", 16, 16, 16, 16)

# 096 深色磨砂玻璃卡：存档槽 / 章节行 / 未解锁卡
image vn3_card_dark = Frame("images/ui/skin096/card_glass_dark_opaque.png", 16, 16, 16, 16)
image vn3_card_dark_hover = Frame("images/ui/skin096/card_glass_dark_hover_opaque.png", 16, 16, 16, 16)
image vn3_card_dark_select = Frame("images/ui/skin096/card_glass_dark_select_opaque.png", 16, 16, 16, 16)


# ---------- 品牌卡 / 氛围层保留变换 ----------

# 白天把原金色书法 logo 提亮成奶油纸色（081 不使用金）
transform vn3_title_cream:
    matrixcolor SaturationMatrix(0.0) * BrightnessMatrix(0.35)

# 「一个一个字往上顺序跃动」：单字上跳 0.16s，回位 0.16s，整串循环
transform vn3_char_hop(delay=0.0, total=1.8, amp=-7):
    yoffset 0
    pause delay
    ease 0.16 yoffset amp
    ease 0.16 yoffset 0
    pause (total - delay - 0.32)
    repeat

# 启动 logo：轻微上浮 + 淡入，定格
transform vn3_brand_in:
    alpha 0.0
    zoom 0.97
    yoffset 12
    ease 0.60 alpha 1.0 zoom 1.0 yoffset 0

transform vn3_brand_flat:
    alpha 1.0
    zoom 1.0

transform vn3_static_zoom:
    zoom 1.0

transform vn3_static_drift:
    alpha 0.30

transform vn3_static_lamp:
    alpha 0.50


# ---------- 全局按钮：081 四态 ----------
# 081 素材带 10px 透明外扩，Frame 边距取 14。
style button:
    background Frame("gui/button/idle_background.png", 14, 14, 14, 14)
    hover_background Frame("gui/button/hover_background.png", 14, 14, 14, 14)
    selected_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    insensitive_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    hover_sound "audio/ui/hover.wav"
    activate_sound "audio/ui/click.wav"

style button_text:
    font gui.text_font
    color VN3_PAPER_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI
    insensitive_color "#8D7A68"

style choice_button:
    background Frame("gui/choice_idle_background.png", 16, 16, 16, 16)
    hover_background Frame("gui/choice_hover_background.png", 16, 16, 16, 16)


# ---------- 常用样式 ----------

style vn3_text is default:
    font gui.text_font
    color VN3_INK
    size 24

style vn3_small is vn3_text:
    size 17
    color VN3_DIM

style vn3_card_sub is vn3_text:
    size 17
    color VN3_DIM

style vn3_title is vn3_text:
    size 46
    color VN3_GOLD_SOFT

# 主菜单竖排按钮：全透明底，选中/悬停继承 VN2 的暗玻璃条 + 左侧金线
style vn3_menu_button is button:
    background None
    hover_background "images/ui/skin096/menu_select.png"
    selected_background "images/ui/skin096/menu_select.png"
    insensitive_background None
    xsize 286
    ysize 66
    left_padding 8
    right_padding 4
    ypadding 0

style vn3_menu_button_text is button_text:
    font gui.text_font
    size 41
    kerning -1.5
    bold False
    color "#FCF6EA"
    hover_color "#FCF6EA"
    selected_color "#FCF6EA"
    insensitive_color "#8D7A68"
    outlines [(1, "#0B0806CC", 0, 1)]
    text_align 0.0
    xalign 0.0
    yalign 0.5
    yoffset -3

# 游戏内菜单导航行：选中/悬停继承 VN2 暗玻璃条 + 左侧金线，不再用金色标签块
style vn3_nav_button is button:
    background Frame("gui/menu/row_idle.png", 12, 6, 12, 6)
    hover_background "images/ui/skin096/nav_select.png"
    selected_background None
    insensitive_background None
    xsize 262
    ysize 60
    left_padding 30
    right_padding 14

style vn3_nav_button_text is button_text:
    font gui.text_font
    size 22
    kerning 1.5
    color "#D8C5B2"
    hover_color "#FCF6EA"
    selected_color "#FCF6EA"
    xalign 0.0
    yalign 0.5

# 退出：常态 / 悬停 / 选中都不挂底块，只靠文字变色，避免看起来像被选中
style vn3_nav_button_quiet is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xsize 262
    ysize 60
    left_padding 30
    right_padding 14

# 面板内的小按钮：与主菜单同一套纸橙按钮，但更矮
style vn3_btn is button:
    background Frame("gui/button/idle_background.png", 14, 14, 14, 14)
    hover_background Frame("gui/button/hover_background.png", 14, 14, 14, 14)
    selected_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    insensitive_background Frame("gui/button/pressed_background.png", 14, 14, 14, 14)
    xpadding 20
    ypadding 7

style vn3_btn_text is button_text:
    font gui.text_font
    size 19
    kerning 1.0
    color VN3_PAPER_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI
    insensitive_color "#8D7A68"

# 次级入口 / 平台链接：不挂纸条，只用橙色文字
style vn3_quick_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 2
    ypadding 2

style vn3_quick_button_text is button_text:
    font gui.text_font
    size 19
    kerning 1.6
    color "#D8C5B2"
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD
    insensitive_color "#6F5D4F"

# 滑条：081 细斜线轨 + 小纸块滑钮
style vn3_bar is bar:
    ysize 14
    left_bar Frame("gui/slider/hover_bar.png", 6, 0)
    right_bar Frame("gui/slider/idle_bar.png", 6, 0)
    thumb Transform("gui/slider/idle_thumb.png", zoom=0.55)
    thumb_offset 7

# 滚动条
style game_menu_vscrollbar:
    xsize 8
    base_bar Frame("gui/scrollbar/idle_bar.png", 4, 4)
    thumb Frame("gui/scrollbar/hover_thumb.png", 4, 4)

style vscrollbar:
    xsize 8
    base_bar Frame("gui/scrollbar/idle_bar.png", 4, 4)
    thumb Frame("gui/scrollbar/hover_thumb.png", 4, 4)


screen vn3_line(w=600, h=2, color=VN3_GOLD_DIM):
    add Solid(color) xysize (w, h) alpha 0.55 xalign 0.5
