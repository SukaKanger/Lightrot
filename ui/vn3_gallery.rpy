# ============================================================
#  VN3 • CG 画廊（对齐 VN2 ui2/50_gallery.rpy）
#  ------------------------------------------------------------
#  24 张 CG 位；未解锁占位卡（暗色底板 + 锁形 + 未解锁），已解锁才亮。
#  卡面素材复用 VN2 gcard / gcard_locked / gthumb_empty 硬边切片。
# ============================================================

init offset = 1

init python:

    VN3_GALLERY = [
        {"id": "cg%02d" % i, "title": "未解锁", "sub": ""}
        for i in range(1, VN3_CG_TOTAL + 1)
    ]

    VN3_GALLERY_PER_PAGE = 6


screen vn3_gallery_card(entry, index, delay=0.0):
    $ unlocked = entry["id"] in (persistent.vn3_cg or set())

    button:
        background ("vn3_slice_paper" if unlocked
                    else "vn3_card_dark")
        xsize 462
        ysize 360
        padding (0, 0)
        action NullAction()
        at vn3_row_in(delay)

        fixed:
            xsize 462
            ysize 360

            fixed:
                xpos 18
                ypos 20
                xsize 426
                ysize 240
                add Transform("vn3_card_dark", xysize=(426, 240))
                if not unlocked:
                    add "gui/icons/lock.png" xalign 0.5 ypos 34 alpha 0.5

            text entry["title"]:
                size 21
                xalign 0.5
                ypos 316
                color ("#3A2C1E" if unlocked else "#B7A184")

            if unlocked and entry.get("sub"):
                text entry["sub"]:
                    style "vn3_card_sub"
                    xalign 0.5
                    ypos 340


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
                    style "vn3_page_bar_button"
                    text_style "vn3_page_bar_button_text"
                    action SetScreenVariable("gallery_page", max(0, gallery_page - 1))

                text "第 [gallery_page + 1] / [pages] 页":
                    style "vn3_page_label_text"
                    xalign 0.5
                    yalign 0.5

                textbutton "下一页":
                    style "vn3_page_bar_button"
                    text_style "vn3_page_bar_button_text"
                    action SetScreenVariable("gallery_page", min(pages - 1, gallery_page + 1))

            grid 3 2:
                xalign 0.5
                spacing 18

                for i, entry in enumerate(VN3_GALLERY[lo:hi]):
                    use vn3_gallery_card(entry, lo + i, delay=vn3_stagger(i))
