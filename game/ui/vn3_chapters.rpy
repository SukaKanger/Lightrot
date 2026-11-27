# ============================================================
#  VN3 • 章节选择（对齐 VN2 ui2/60_chapters.rpy 卡片版式）
#  ------------------------------------------------------------
#  28 章；未解锁压暗，点击给提示不进入；已解锁才亮。
#  硬边切片 chap_row / chap_row_hover，不套圆角令牌。
# ============================================================

init offset = 1

init python:

    VN3_CHAPTERS = [
        {
            "id": "ch%02d" % i,
            "title": "第 %02d 章" % i,
            "label": ("ch_dispatch" if i >= 27 else ("ch%d" % i)),
        }
        for i in range(1, VN3_CHAPTER_TOTAL + 1)
    ]


screen vn3_chapter_row(entry, index, delay=0.0):
    $ unlocked = entry["id"] in (persistent.vn3_chapters or set())

    button:
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 200
        ysize 72
        left_padding 18
        action If(unlocked,
                  Confirm(
                      ("终章由第 27 章的分歧进入，将回到分歧点。\n当前未保存的进度会丢失。"
                       if index >= 27 else
                       "从第 %02d 章重新开始。\n当前未保存的进度会丢失。" % index),
                      [Start(entry["label"])]),
                  Notify("章节尚未解锁，通关后开放"))
        at vn3_row_in(delay)

        fixed:
            xsize 200
            ysize 72

            hbox:
                spacing 12
                yalign 0.5

                text "%02d" % index:
                    size 22
                    xsize 34
                    color (VN3_GOLD if unlocked else VN3_FAINT)

                text entry["title"]:
                    size 17
                    xsize 130
                    color ("#F3ECE0" if unlocked else VN3_FAINT)


screen vn3_chapter_select():

    tag menu

    $ ch_n, _cg, _end = vn3_progress()

    use game_menu("章节选择", scroll=None):

        fixed:
            xalign 0.5
            ypos 400
            xsize 1500

            vbox:
                spacing 18
                xalign 0.5
                xsize 1500

                hbox:
                    xfill True
                    text "已解锁 [ch_n] / [VN3_CHAPTER_TOTAL] 章":
                        style "vn3_card_sub"
                        color VN3_GOLD_DIM

                grid 7 4:
                    spacing 10

                    for i, entry in enumerate(VN3_CHAPTERS):
                        use vn3_chapter_row(entry, i + 1, delay=vn3_stagger(i, step=0.03, cap=0.30))
