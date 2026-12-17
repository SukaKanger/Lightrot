# ============================================================
#  VN3 • 启动序列与加载屏
#  ------------------------------------------------------------
#  顺序对齐 design/43 启动序列：
#    S1 制作方白卡 → S2 FluffVN 引擎白卡 → S3 主菜单。
#  0.8s 硬隔离后任意点击可跳过；阶段时长在 script.rpy 的 splashscreen 控制。
# ============================================================

init offset = 1

# 加载进度（0–100）：由启动序列阶段回填；加载屏读同一变量画真实读条。
default vn3_load_pct = 0

# 加载屏循环光点：错峰呼吸；减少动画档下不挂该变换，静止常亮。
transform vn3_dot_pulse(delay=0.0):
    alpha 0.25
    pause delay
    block:
        ease 0.5 alpha 1.0
        ease 0.5 alpha 0.25
        repeat


# ---------- S1：制作方白卡 ----------

screen prod_card():
    add Solid("#FFFFFF")
    add "branding/suka_products.png" xalign 0.5 yalign 0.5


# ---------- S2：FluffVN 引擎白卡 ----------

screen fv_splash():
    add Solid("#FFFFFF")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 4

        add "branding/fluffvn_logo.png" xalign 0.5 zoom 0.46

        text "深度定制视觉小说引擎":
            size 20
            color "#3A362E"
            kerning 3
            xalign 0.5
            yoffset -74

        text "游戏由 FluffVN 深度定制引擎开发":
            size 15
            color "#8A8478"
            kerning 2
            xalign 0.5
            yoffset -76
            at vn3_breathe(lo=0.55, hi=1.0, dur=1.8)


# ---------- S3：加载屏（进主菜单前的过渡） ----------

screen vn3_loading():

    $ _lm = vn3_reduce()

    add Transform("images/bg/classroom_night.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
    add Solid("#07090ADD")
    add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W + 96, FV_VIEW_H + 96), fit="fill") xoffset -48 yoffset -48 alpha 0.5
    add Transform("images/ui/scrim_right.png", xysize=(int(FV_VIEW_W * 0.58), FV_VIEW_H), fit="fill", alpha=0.55) xpos (FV_VIEW_W - int(FV_VIEW_W * 0.58))

    # 阶段里程碑回填真实进度（白卡/引擎卡已过 → 资源装载 → 进主菜单前）；
    # 减少动画档下不挂定时器，进度仍由启动序列在完成时置 100。
    if not _lm:
        timer 0.30 action SetVariable("vn3_load_pct", 25)
        timer 0.80 action SetVariable("vn3_load_pct", 55)
        timer 1.30 action SetVariable("vn3_load_pct", 85)

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text "光蚀之处":
            size 42
            color VN3_GOLD_SOFT
            kerning 5
            xalign 0.5
            if not _lm:
                at vn3_breathe(lo=0.72, hi=1.0, dur=1.6)

        add Transform("images/ui/hairline.png", xysize=(300, 1)) alpha 0.6 xalign 0.5

        hbox:
            spacing 16
            xalign 0.5
            yalign 0.5

            bar value VariableValue("vn3_load_pct", min=0, max=100) style "vn3_bar" xsize 520

            text "[int(vn3_load_pct)]%":
                size 18
                color VN3_DIM
                xalign 0.0
                yalign 0.5

        hbox:
            spacing 6
            xalign 0.5
            # 循环光点：非死图；减少动画档下静止常亮。
            for _i in range(3):
                text "·":
                    size 26
                    color VN3_GOLD_SOFT
                    if not _lm:
                        at vn3_dot_pulse(_i * 0.22)

    text "[config.version]":
        size 14
        color VN3_FAINT
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -26

