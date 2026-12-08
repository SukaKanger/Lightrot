# ============================================================
#  VN3 • CG 画廊
#  ------------------------------------------------------------
#  24 张 CG 位；4 页 × 每页 6 张（3 列 × 2 行）。
#  已解锁：images/cg_thumb/cgNN.png（426×240，R 角/描边已烘焙）直贴，
#          不 fit cover、不裁剪、不再缩放，避免变形。
#  未解锁：vn3_card_dark 同底 + 暗色图片区 + 锁图标 + “未解锁”。
#  翻页按钮纯文字（本地样式覆盖，不挂图片底板）。
#  布局按 1920 设计带书写；宽幅画布由外壳 fv_safe 居中，不写死 2400。
# ============================================================

init offset = 1

init python:

    VN3_GALLERY = [
        {"id": "cg%02d" % i}
        for i in range(1, VN3_CG_TOTAL + 1)
    ]

    VN3_GALLERY_PER_PAGE = 6


# ---------- 本地纯文字翻页按钮（覆盖共享样式可能带的图片底板） ----------

style vn3_gallery_page_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 14
    ypadding 6

style vn3_gallery_page_button_text is vn3_text:
    size 18
    color VN3_DIM
    hover_color VN3_GOLD_SOFT
    insensitive_color VN3_FAINT
    xalign 0.5
    yalign 0.5

style vn3_gallery_page_label is vn3_text:
    size 18
    color VN3_DIM
    xalign 0.5
    yalign 0.5


screen vn3_gallery_card(entry, index, delay=0.0):
    $ unlocked = entry["id"] in (persistent.vn3_cg or set())
    $ thumb_path = "images/cg_thumb/%s.png" % entry["id"]

    button:
        # 096「双切·沙金」高级玻璃卡：左右斜切角 + 细沙金边。
        # 画廊、存档、读档统一这一套卡面，不再用 gcard / card 的平直细框版。
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 462
        ysize 360
        padding (0, 0)
        # 已解锁：点开全屏查看（静帧封面）；未解锁仍不可点开。
        action (Show("vn3_gallery_viewer", cg_id=entry["id"]) if unlocked else NullAction())
        at vn3_row_in(delay)

        fixed:
            xsize 462
            ysize 360

            # 图片区：426×240，左上角 (18, 20)；缩略图同尺寸直贴。
            fixed:
                xpos 18
                ypos 20
                xsize 426
                ysize 240

                if unlocked:
                    add thumb_path xysize (426, 240)
                else:
                    add Solid("#120F0C") xysize (426, 240)
                    add "gui/icons/lock_hover.png":
                        xysize (56, 48)
                        xalign 0.5
                        ypos 80
                        alpha 0.5

            if not unlocked:
                text "未解锁":
                    style "vn3_card_sub"
                    xalign 0.5
                    ypos 314


screen gallery():

    tag menu

    default gallery_page = 0
    $ pages = (len(VN3_GALLERY) + VN3_GALLERY_PER_PAGE - 1) // VN3_GALLERY_PER_PAGE
    $ lo = gallery_page * VN3_GALLERY_PER_PAGE
    $ hi = min(lo + VN3_GALLERY_PER_PAGE, len(VN3_GALLERY))

    use game_menu("CG 画廊", scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1430

            hbox:
                spacing 10
                xalign 0.5

                textbutton "上一页":
                    style "vn3_gallery_page_button"
                    text_style "vn3_gallery_page_button_text"
                    sensitive gallery_page > 0
                    action SetScreenVariable("gallery_page", max(0, gallery_page - 1))

                text "第 [gallery_page + 1] / [pages] 页":
                    style "vn3_gallery_page_label"
                    xalign 0.5
                    yalign 0.5

                textbutton "下一页":
                    style "vn3_gallery_page_button"
                    text_style "vn3_gallery_page_button_text"
                    sensitive gallery_page < pages - 1
                    action SetScreenVariable("gallery_page", min(pages - 1, gallery_page + 1))

            grid 3 2:
                xalign 0.5
                spacing 18

                for i, entry in enumerate(VN3_GALLERY[lo:hi]):
                    use vn3_gallery_card(entry, lo + i, delay=vn3_stagger(i))


# ---------- 全屏查看器：静帧封面居中，点击 / Esc 关闭；不改动 4 页布局 ----------

screen vn3_gallery_viewer(cg_id):
    zorder 150
    modal True

    add Solid("#0B0806F2") xysize (FV_VIEW_W, FV_VIEW_H)

    fixed:
        xalign 0.5
        yalign 0.5
        add Transform("images/cg_cover/%s.jpg" % cg_id,
                      xysize=(FV_VIEW_W, FV_VIEW_H), fit="contain")

    fixed:
        xalign 0.5
        ypos 36
        text cg_id:
            size 20
            color VN3_DIM

    key K_ESCAPE action Hide("vn3_gallery_viewer")

    button:
        background None
        hover_background None
        xysize (FV_VIEW_W, FV_VIEW_H)
        action Hide("vn3_gallery_viewer")
