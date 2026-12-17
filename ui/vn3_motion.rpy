# ============================================================
#  VN3 • 动效层（对齐 VN2 ui2/90_motion.rpy 标尺）
#  ------------------------------------------------------------
#  统一时长 / 缓动，避免每个界面各写一套：
#    入场：淡入 + 位移 / 微缩放（错峰用 delay 累加）
#    交互：hover 抬升 + 微缩放、行内右推、金条亮起
#  约束：只动 alpha / offset / zoom，不动布局属性（xysize / xalign），
#  所以不会把面板挤歪，也不引起滚动条。
#
#  标尺：
#    入场 0.36–0.40s ease / easeout；位移 ±100px 或行内 ±26px；
#    同组错峰 0.03–0.05s；hover 推 12px / 0.18s；按钮 hover 微缩放 1.03。
#  减少动画档位：统一降到 0.12s 纯淡入（由调用点选 flat 变换）。
# ============================================================

init offset = 1

define VN3_M_FAST = 0.16
define VN3_M_BASE = 0.36
define VN3_M_SLOW = 0.54


# ---------- 入场 ----------

# 纯淡入（面板、标题、状态文字）
transform vn3_fade(delay=0.0, dur=0.34):
    alpha 0.0
    pause delay
    linear dur alpha 1.0

# 从左侧滑入（菜单行、章节行、列表项）；起点推到屏外 dx=-100，不在屏边露半张
transform vn3_slide_left(delay=0.0, dx=-100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 同一条滑入，但起点 alpha 保持 1.0。
# 主菜单冷启动时，alpha 0 起手的 ATL 在部分机型/窗口焦点下不会推进，
# 菜单行会永久停在透明态；改用常显版本，只保留位移，不再有“空白左栏”。
transform vn3_slide_left_visible(delay=0.0, dx=-100, dur=0.40):
    xoffset dx
    pause delay
    easeout dur xoffset 0

# 右组统计区从右外划入
transform vn3_slide_right(delay=0.0, dx=100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 底部页码条 / 底栏从下方托入
transform vn3_rise_in(delay=0.0, dy=100, dur=0.40):
    alpha 0.0
    yoffset dy
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur yoffset 0

# 章节行从左外划入
transform vn3_row_in(delay=0.0, dx=-100, dur=0.40):
    alpha 0.0
    xoffset dx
    pause delay
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 减少动画时的纯淡入兜底（0.12s）
transform vn3_flat(delay=0.0):
    alpha 1.0
    zoom 1.0


# ---------- 交互 ----------

# hover 抬升 + 微缩放：卡片上浮并放大一点，移开落回
transform vn3_lift(dy=-12, dur=0.18):
    on idle:
        easeout dur yoffset 0
        easeout dur zoom 1.0
    on hover:
        easeout dur yoffset dy
        easeout dur zoom 1.02
    on selected_idle:
        easeout dur yoffset -5
        easeout dur zoom 1.0
    on selected_hover:
        easeout dur yoffset dy
        easeout dur zoom 1.02

# 按钮按下回弹；hover 微缩放 1.03
transform vn3_press:
    on idle:
        ease VN3_M_FAST zoom 1.0
    on hover:
        ease VN3_M_FAST zoom 1.03
    on selected_idle:
        ease VN3_M_FAST zoom 1.0
    on insensitive:
        ease VN3_M_FAST zoom 1.0

# 菜单行：hover 向右轻推 12px / 0.18s（配合左侧金条）
transform vn3_nudge(dx=12):
    on idle:
        easeout 0.18 xoffset 0
    on hover:
        easeout 0.18 xoffset dx

# 标题 / 金线呼吸
transform vn3_breathe(lo=0.55, hi=1.00, dur=1.8):
    alpha lo
    block:
        ease dur alpha hi
        ease dur alpha lo
        repeat
