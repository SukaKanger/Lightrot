# ============================================================
#  VN3 • 存档 / 读档（对齐 VN2 ui2/30_saveload.rpy）
#  ------------------------------------------------------------
#  自动：单页 5 槽；手动：9 页 × 每页 6 槽（3 列 × 2 行）。
#  中文页名、中文空槽文案、中文日期格式；卡面读存档元数据回填章节。
# ============================================================

init offset = 1

style vn3_card_button is button:
    xsize 474
    ysize 380
    # 096「双切·沙金」高级玻璃卡：与画廊同一套卡面（左右斜切角 + 细沙金边）。
    idle_background "vn3_card_dark"
    hover_background "vn3_card_dark_hover"
    selected_background "vn3_card_dark"
    insensitive_background "vn3_card_dark"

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

# 读档页只显示一组槽位：手动 6 槽/页，自动 5 槽单独一页。
# 旧版把自动 5 槽和手动 6 槽上下同时铺开，读档页会一次出现 11 张卡。
default vn3_load_tab = "manual"


screen vn3_save_slot(slot, is_load=False, delay=0.0):
    $ exist = FileLoadable(slot, slot=True)
    $ fn = FileTime(slot, format="%Y-%m-%d  %H:%M", slot=True)
    $ meta = FileJson(slot, slot=True) if exist else None
    $ ch_title = (meta.get("vn3_chapter", "") if meta else "") or "——"
    $ ch_no = (meta.get("vn3_chapter_no", 0) if meta else 0) or 0

    button:
        action (FileLoad(slot, slot=True, confirm=False) if is_load else
                Confirm("确认覆盖这个存档位？",
                        [Play("sound", "audio/ui/save.wav"),
                         FileSave(slot, slot=True)]))
        sensitive True
        style "vn3_card_button"
        padding (26, 22, 22, 18)
        at vn3_row_in(delay)

        vbox:
            spacing 8

            if exist:
                fixed:
                    xysize (426, 240)
                    if FileScreenshot(slot, slot=True):
                        add Transform(FileScreenshot(slot, slot=True), xysize=(426, 240), fit="cover")
                    else:
                        add Solid("#221E1A") xysize (426, 240)
                        text "无缩略图" xalign 0.5 yalign 0.5 color VN3_FAINT
                    # 与画廊首帧缩略图同一条沙金描边，存档/读档不再裸图直贴。
                    add "images/ui/thumb_border_426x240.png"

                $ card_title = (("第 %02d 章　%s" % (ch_no, ch_title)) if ch_title
                                else ("第 %02d 章" % ch_no)) if ch_no else (ch_title or "未命名章节")
                text card_title:
                    style "vn3_card_title"

                text fn:
                    style "vn3_card_sub"

                text "[meta.get('vn3_player', '林默')]　　[config.version]":
                    style "vn3_card_meta"

            else:
                fixed:
                    xysize (426, 240)
                    add Solid("#221E1A") xysize (426, 240)
                    add "images/ui/thumb_border_426x240.png"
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
    # 与其余菜单屏一致挂 tag menu：ShowMenu 切屏时按 tag 替换旧屏，
    # 否则存档屏不被清场，叠到设置/画廊等屏下面形成文字与页码重影。
    tag menu

    use game_menu(_("存档"), scroll="viewport"):

        vbox:
            spacing 16
            xalign 0.5
            xsize 1460

            use vn3_slot_page_bar(False)
            use vn3_slot_grid(is_load=False, is_auto=False)


screen load():
    # 同 save：挂 tag menu，跨屏跳转时旧读档屏被彻底替换，不残留卡片/页码。
    tag menu

    use game_menu(_("读取"), scroll="viewport"):

        vbox:
            spacing 12
            xalign 0.5
            xsize 1460

            hbox:
                spacing 6
                xalign 0.5

                textbutton "手动存档":
                    style "vn3_page_bar_button"
                    text_style "vn3_page_bar_button_text"
                    selected vn3_load_tab == "manual"
                    action SetVariable("vn3_load_tab", "manual")

                textbutton "自动存档":
                    style "vn3_page_bar_button"
                    text_style "vn3_page_bar_button_text"
                    selected vn3_load_tab == "auto"
                    action SetVariable("vn3_load_tab", "auto")

            if vn3_load_tab == "auto":
                use vn3_slot_page_bar(True)
                use vn3_slot_grid(is_load=True, is_auto=True)
            else:
                use vn3_slot_page_bar(False)
                use vn3_slot_grid(is_load=True, is_auto=False)

