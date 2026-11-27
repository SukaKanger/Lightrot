# ============================================================
#  VN3 • 启动序列与加载屏
#  ------------------------------------------------------------
#  顺序对齐 design/43 启动序列：
#    S1 制作方白卡 → S2 FluffVN 引擎白卡 → S3 主菜单。
#  0.8s 硬隔离后任意点击可跳过；阶段时长在 script.rpy 的 splashscreen 控制。
# ============================================================

init offset = 1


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

    add Transform("images/bg/night_classroom_096.jpg", xysize=(FV_VIEW_W, FV_VIEW_H), fit="cover")
    add Solid("#07090ADD")
    add Transform("images/ui/vignette.png", xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha 0.5

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text "光蚀之处":
            size 42
            color VN3_GOLD_SOFT
            kerning 5
            xalign 0.5

        add Transform("images/ui/hairline.png", xysize=(300, 1)) alpha 0.6 xalign 0.5

        bar value AnimatedValue(0, 1, 1.2) style "vn3_bar" xsize 560

        text "正在载入资源…":
            size 17
            color VN3_DIM
            xalign 0.5

    text "[config.version]":
        size 14
        color VN3_FAINT
        xalign 1.0
        yalign 1.0
        xoffset -58
        yoffset -26

