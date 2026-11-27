# ============================================================
#  VN3 • 存档 / 读档（对齐 VN2 ui2/30_saveload.rpy）
#  ------------------------------------------------------------
#  自动：单页 5 槽；手动：9 页 × 每页 6 槽（3 列 × 2 行）。
#  中文页名、中文空槽文案、中文日期格式；卡面读存档元数据回填章节。
# ============================================================

init offset = 1

style vn3_card_button is button:
    xsize 470
    ysize 380
    idle_background "vn3_card_dark"
    hover_background "vn3_card_dark_hover"
    selected_background "vn3_card_dark_select"

style vn3_card_title is text:
    size 22
    color "#F3ECE0"
    text_align 0.0

style vn3_card_sub is text:
    size 16
    color VN3_DIM

style vn3_card_meta is text:
    size 15
    color VN3_FAINT

style vn3_slot_delete_button is button:
    xsize 34
    ysize 34
    idle_background Solid("#221E1A")
    hover_background Solid(VN3_GOLD)

style vn3_slot_delete_button_text is button_text:
    size 18
    color VN3_DIM
    hover_color VN3_PAPER_HI
    xalign 0.5
    yalign 0.5

style vn3_page_bar_button is button:
    background None
    hover_background None
    selected_background None
    insensitive_background None
    xpadding 12
    ypadding 6

style vn3_page_bar_button_text is vn3_text:
    size 18
    color VN3_DIM
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD
    xalign 0.5
    yalign 0.5

style vn3_page_label_text is vn3_text:
    size 18
    color VN3_DIM
    xalign 0.5
    yalign 0.5

define VN3_SAVE_PER_PAGE = 6
define VN3_SAVE_PAGE_COUNT = 9


screen vn3_save_slot(slot, is_load=False, delay=0.0):
    $ exist = FileLoadable(slot)
    $ fn = FileTime(slot, format="%Y-%m-%d  %H:%M")
    $ meta = FileJson(slot) if exist else None
    $ ch_title = (meta.get("vn3_chapter", "") if meta else "") or "——"
    $ ch_no = (meta.get("vn3_chapter_no", 0) if meta else 0) or 0

    button:
        action (FileLoad(slot) if is_load else
                Confirm([Play("sound", "audio/ui/save.wav"),
                         FileSave(slot, newest=True)],
                        confirm="确认覆盖这个存档位？"))
        sensitive True
        style "vn3_card_button"
        padding (26, 22, 22, 18)
        at vn3_row_in(delay)

        vbox:
            spacing 8

            if exist:
                if FileScreenshot(slot):
                    add Transform(FileScreenshot(slot), xysize=(418, 234), fit="cover")
                else:
                    add Solid("#221E1A") xysize (418, 234)
                    text "无缩略图" xalign 0.5 yalign 0.5 color VN3_FAINT

                $ card_title = ("第 %02d 章　%s" % (ch_no, ch_title)) if ch_no else ch_title
                text card_title:
                    style "vn3_card_title"

                text fn:
                    style "vn3_card_sub"

                text "[meta.get('vn3_player', '林默')]　　[config.version]":
                    style "vn3_card_meta"

            else:
                add Solid("#221E1A") xysize (418, 234)
                text ("空存档位" if not is_load else "空存档位（无可读取）"):
                    xalign 0.5
                    yalign 0.5
                    size 20
                    color VN3_FAINT
                $ empty_hint = "尚未写入" if not is_load else "——"
                text empty_hint:
                    style "vn3_card_sub"
                    xalign 0.5


screen vn3_slot_page_bar(is_auto):
    hbox:
        spacing 8
        xalign 0.5

        textbutton "上一页":
            style "vn3_page_bar_button"
            text_style "vn3_page_bar_button_text"
            action FilePagePrevious()
            sensitive not is_auto

        if is_auto:
            text "自动存档":
                style "vn3_page_label_text"
                xalign 0.5
                yalign 0.5
        else:
            for p in range(1, VN3_SAVE_PAGE_COUNT + 1):
                textbutton "%d" % p:
                    style "vn3_page_bar_button"
                    text_style "vn3_page_bar_button_text"
                    selected FilePageName() == str(p)
                    action FilePage(p)

        textbutton "下一页":
            style "vn3_page_bar_button"
            text_style "vn3_page_bar_button_text"
            action FilePageNext()
            sensitive not is_auto


screen vn3_slot_grid(is_load=False, is_auto=False):
    # 自动页 5 槽；手动页 6 槽（3 列 × 2 行）
    $ per_page = 5 if is_auto else VN3_SAVE_PER_PAGE

    grid 3 2:
        xalign 0.5
        spacing 18

        for i in range(per_page):
            $ slot = ("auto-%d" % (i + 1)) if is_auto else ("%s-%d" % (FilePageName(), i + 1))
            use vn3_save_slot(slot, is_load=is_load, delay=vn3_stagger(i))


screen save():
    use game_menu(_("存档"), scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1430

            use vn3_slot_page_bar(False)
            use vn3_slot_grid(is_load=False, is_auto=False)


screen load():
    use game_menu(_("读取"), scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1430

            use vn3_slot_page_bar(True)
            use vn3_slot_grid(is_load=True, is_auto=True)

            null height 10

            use vn3_slot_page_bar(False)
            use vn3_slot_grid(is_load=True, is_auto=False)
