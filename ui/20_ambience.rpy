# ============================================================
#  VN3 • 夜教室氛围层
#  ------------------------------------------------------------
#  一张底图 + 两盏会呼吸的灯 + 定时跳闸。
#  纯 Transform / Solid 实现，不额外占显存，也不依赖视频。
#
#  节奏原则（主菜单常态，静置也一直在动）：
#  · 推镜极慢、全程连续缓动，不会动一下就停住；
#  · 月光缓慢漂移，亮度带呼吸感；暖灯只是轻微不稳；
#  · 坠黑短而稀，恢复平滑，不抢画面。
# ============================================================

image vn3_night = "images/bg/night_classroom.jpg"

# 极慢的推镜：36s 一个来回，linear 全程匀速缓动，repeat 永不静止。
transform vn3_night_zoom:
    zoom 1.04
    xalign 0.5
    yalign 0.5
    block:
        linear 36.0 zoom 1.11 xoffset 6
        linear 36.0 zoom 1.04 xoffset -6
    repeat

# 月光：横向缓慢漂移，亮度一呼一吸，纵向也轻轻挪一点。
# 三条轨道并行，周期一致，回到起点后 repeat 继续循环。
transform vn3_light_drift:
    alpha 0.18
    xoffset -30
    yoffset 0
    block:
        parallel:
            linear 11.0 alpha 0.55
            linear 11.0 alpha 0.18
        parallel:
            linear 11.0 xoffset 34
            linear 11.0 xoffset -30
        parallel:
            linear 11.0 yoffset -8
            linear 11.0 yoffset 0
    repeat

# 主菜单底图：极慢推镜，42s 一个来回，不静止也不抢戏。
transform vn3_main_bg_zoom:
    zoom 1.02
    xalign 0.5
    yalign 0.5
    block:
        linear 42.0 zoom 1.075
        linear 42.0 zoom 1.02
    repeat

# 底色冷暖呼吸：每 70s 左右缓慢升温 10s、停留 18s、再 12s 退回。
# 只做很轻的整体色温渐变，不换场景、不闪烁。
transform vn3_bg_tone_cycle:
    alpha 0.0
    pause 16.0
    block:
        linear 10.0 alpha 0.14
        pause 18.0
        linear 12.0 alpha 0.0
        pause 28.0
    repeat

# 安全指示灯：低幅度、不规则的轻微闪烁，只是“不稳”，不刺眼。
transform vn3_lamp_flicker:
    alpha 0.50
    block:
        linear 2.6 alpha 0.70
        linear 3.4 alpha 0.44
        linear 1.8 alpha 0.62
        linear 2.2 alpha 0.48
    repeat

# 跳闸：很稀地来一下，短暂压暗再平滑回到全亮。
# 间隔 42s、压暗峰值 0.58、停留 0.35s、1.1s 缓出，不喧宾夺主。
transform vn3_blackout:
    alpha 0.0
    pause 42.0
    block:
        easein 0.18 alpha 0.58
        pause 0.35
        easeout 1.10 alpha 0.0
        pause 42.0
    repeat
