# ============================================================
#  VN3《光蚀之处》• CG 层（24 段动态 CG，手维护侧车）
#  ------------------------------------------------------------
#  - 源：2400×1080 / 20:9 / 60fps / 9.900s 无缝循环 / 无音。
#  - 正文仍 `show cgNN at cg_push_* zorder 100 with dissolve`；
#    尺寸在 show 时由 cg_* transform 按 FV_VIEW_W/H 现算，
#    16:9 桌面自动裁两侧 240px，20:9 手机正好铺满。
#  - 画廊封面走独立目录 images/cg_cover/cgNN.jpg（缩略用，不加载视频）。
# ============================================================

init offset = 1

# ---------- 24 段动态 CG ----------
image cg01:
    Movie(play="images/cg/cg01.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg02:
    Movie(play="images/cg/cg02.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg03:
    Movie(play="images/cg/cg03.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg04:
    Movie(play="images/cg/cg04.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg05:
    Movie(play="images/cg/cg05.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg06:
    Movie(play="images/cg/cg06.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg07:
    Movie(play="images/cg/cg07.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg08:
    Movie(play="images/cg/cg08.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg09:
    Movie(play="images/cg/cg09.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg10:
    Movie(play="images/cg/cg10.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg11:
    Movie(play="images/cg/cg11.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg12:
    Movie(play="images/cg/cg12.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg13:
    Movie(play="images/cg/cg13.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg14:
    Movie(play="images/cg/cg14.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg15:
    Movie(play="images/cg/cg15.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg16:
    Movie(play="images/cg/cg16.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg17:
    Movie(play="images/cg/cg17.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg18:
    Movie(play="images/cg/cg18.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg19:
    Movie(play="images/cg/cg19.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg20:
    Movie(play="images/cg/cg20.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg21:
    Movie(play="images/cg/cg21.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg22:
    Movie(play="images/cg/cg22.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg23:
    Movie(play="images/cg/cg23.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
image cg24:
    Movie(play="images/cg/cg24.webm", loop=True)
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"

# ---------- 运镜 transform（尺寸在 show 时按真实画布现算） ----------
# 慢推：1.03 → 1.06，群像/低幅度场景用。
transform cg_push_slow:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.03
    easeout 5.0 zoom 1.06

# 深推：1.06 → 1.10，聚焦道具/面部用。
transform cg_push_deep:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 5.0 zoom 1.10

# 横向慢移：底缩放 1.06，左右 36px。
transform cg_pan_h:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset 36.0

transform cg_pan_h_l:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset -36.0

# 斜向慢移：底缩放 1.06，横 30px / 纵 24px。
transform cg_pan_diag:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset 30.0
    easeout 6.0 yoffset -24.0

transform cg_pan_diag_l:
    xysize (FV_VIEW_W, FV_VIEW_H)
    fit "cover"
    xalign 0.5
    yalign 0.5
    zoom 1.06
    easeout 6.0 xoffset -30.0
    easeout 6.0 yoffset 24.0

