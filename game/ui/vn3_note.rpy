# ============================================================
#  VN3 • 观察笔记 v1（人物 / 地点 / 物证 / 时间 四栏）
#  ------------------------------------------------------------
#  数据源：直接挂正文现有 know_* 标志位，不另建平行数据、不写持久化解锁表；
#  标志位随存档自然保存，本屏只读派生。
#  v1 收录 9 条终局门控线索（know_novel / know_usb 当前不计入门控，暂不展示）。
#  入口：N 键开合（全局键捕手挂 config.always_shown_screens）；外壳导航另挂一行。
#  布局按 1920 设计带书写；宽幅画布由外壳居中，不写死 2400。
#  缺口提示只报条数，不剧透结局。
#  时间栏：按“入账章节”聚合正文自带章节名，不写正文没有的日期。
# ============================================================

init offset = 2

init python:

    import re

    # 四栏顺序（固定，不随内容缺省而变）
    VN3_NOTE_COLUMNS = ["人物", "地点", "物证", "时间"]

    # 线索台账：
    #   flag  —— 正文现有标志位（vn3_story.rpy 内 default 声明）
    #   name  —— v1 展示名（与正文称呼核对过；存疑措辞待剧情部终稿对齐）
    #   col   —— 主归类：人物 / 地点 / 物证（时间栏为章节聚合视图，不挂主归类）
    #   src   —— 入账章节（标志位在正文落入的章节；卡片右列标“第 N 章”，
    #            不代表该物件/人物在正文首次出现的章节）
    #   kind  —— 来源可信度：物证 / 证言 / 传闻
    #   note  —— 补充说明（可为空串）
    #   place —— 该线索在正文里明确出现的到场地点（可为空串；地点栏据此派生）
    VN3_NOTE_CLUES = [
        {
            "flag": "know_watch",
            "name": "怀表",
            "col": "物证",
            "src": "第 22 章",
            "kind": "物证",
            "note": "",
            "place": "活动室",
        },
        {
            "flag": "know_note",
            "name": "日历纸册子",
            "col": "物证",
            "src": "第 22 章",
            "kind": "物证",
            "note": "",
            "place": "活动室墙板夹层",
        },
        {
            "flag": "know_scarf",
            "name": "灰围巾",
            "col": "物证",
            "src": "第 23 章",
            "kind": "物证",
            "note": "",
            "place": "天台",
        },
        {
            "flag": "know_pen",
            "name": "豁口老钢笔",
            "col": "物证",
            "src": "第 23 章",
            "kind": "物证",
            "note": "纸条钢笔字，笔尖一道豁口",
            "place": "",
        },
        {
            "flag": "know_nose",
            "name": "陈朗的鼻炎",
            "col": "人物",
            "src": "第 23 章",
            "kind": "证言",
            "note": "",
            "place": "",
        },
        {
            "flag": "know_abstract",
            "name": "抽象画",
            "col": "物证",
            "src": "第 24 章",
            "kind": "物证",
            "note": "",
            "place": "",
        },
        {
            "flag": "know_menu",
            "name": "食堂菜单与进货单",
            "col": "物证",
            "src": "第 24 章",
            "kind": "物证",
            "note": "",
            "place": "食堂",
        },
        {
            "flag": "know_wrist",
            "name": "左腕三道旧疤",
            "col": "人物",
            "src": "第 24 章",
            "kind": "证言",
            "note": "第 25 章再次确认",
            "place": "",
        },
        {
            "flag": "know_edu_bureau",
            "name": "教育局",
            "col": "地点",
            "src": "第 26 章",
            "kind": "物证",
            "note": "教育专项 · 沈仲文",
            "place": "监控室（旧校舍）",
        },
    ]

    def vn3_note_flag(flag):
        """读现有标志位；缺失/未定义按未记录处理，不抛错。"""
        return bool(getattr(store, flag, False))

    def vn3_note_got():
        return sum(1 for c in VN3_NOTE_CLUES if vn3_note_flag(c["flag"]))

    def vn3_note_by_column(col):
        return [c for c in VN3_NOTE_CLUES if c["col"] == col]

    def vn3_note_places():
        """地点栏：主归类为地点，或正文明确绑了到场地点的线索；按台账章节顺序。"""
        return [c for c in VN3_NOTE_CLUES
                if c["col"] == "地点" or (c.get("place") or "")]

    def vn3_note_chapter_no(src):
        m = re.search(r"\d+", src or "")
        return int(m.group()) if m else 999

    def vn3_note_chapters():
        """时间栏聚合：只收已入账线索，按入账章节分组、按章号先后排序；
        章节名取自正文台账 src，不另造日期。未入账线索不进入本列表。"""
        groups = []
        seen = {}
        for c in VN3_NOTE_CLUES:
            if not vn3_note_flag(c["flag"]):
                continue
            s = c["src"]
            if s not in seen:
                seen[s] = {"src": s, "names": []}
                groups.append(seen[s])
            seen[s]["names"].append(c["name"])
        groups.sort(key=lambda g: vn3_note_chapter_no(g["src"]))
        return groups

    def vn3_note_chunks(seq, n=2):
        return [seq[i:i + n] for i in range(0, len(seq), n)]

    # N 键：键捕手屏挂 config.always_shown_screens 全局常开（overlay 通道在本工程
    # 对话/测试上下文被 suppress_overlay 抑制，always_shown 不受其影响）；
    # N 当前未被既有绑定占用。
    config.always_shown_screens.append("vn3_note_keycatch")


# ---------- 全局键捕手：N 键开合观察笔记；命名输入框内不触发 ----------

screen vn3_note_keycatch():
    # 全局常驻；N 切换开合：已在屏则返回关闭，未在屏则打开。
    key "n" action If(
        renpy.get_screen("vn3_name_entry") is None,
        If(renpy.get_screen("vn3_note") is not None,
           Return(),
           ShowMenu("vn3_note")),
        NullAction())


# ---------- 单条线索卡片 ----------

screen vn3_note_card(entry, delay=0.0):
    $ on = vn3_note_flag(entry["flag"])

    button:
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 695
        padding (0, 0)
        action NullAction()
        at vn3_row_in(delay)

        frame:
            background None
            xsize 695
            padding (22, 16)

            hbox:
                spacing 16

                if on:

                    vbox:
                        xsize 525
                        spacing 3

                        text entry["name"]:
                            size 22
                            color VN3_PAPER_HI

                        if entry["note"]:
                            text entry["note"]:
                                style "vn3_card_sub"
                                size 15

                    vbox:
                        xsize 110
                        spacing 2

                        text entry["src"]:
                            size 16
                            color VN3_DIM
                            xalign 1.0

                        text entry["kind"]:
                            size 14
                            color VN3_FAINT
                            xalign 1.0

                else:

                    text "？？？":
                        size 22
                        color VN3_FAINT
                        xsize 525

                    text "尚未记录":
                        style "vn3_card_sub"
                        size 16
                        xsize 110


# ---------- 地点卡片：标题为正文到场地点，副题为对应线索 ----------

screen vn3_note_place_card(entry, delay=0.0):
    $ on = vn3_note_flag(entry["flag"])

    button:
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 695
        padding (0, 0)
        action NullAction()
        at vn3_row_in(delay)

        frame:
            background None
            xsize 695
            padding (22, 16)

            hbox:
                spacing 16

                if on:

                    vbox:
                        xsize 525
                        spacing 3

                        text (entry["place"] or entry["name"]):
                            size 22
                            color VN3_PAPER_HI

                        text entry["name"]:
                            style "vn3_card_sub"
                            size 15

                    vbox:
                        xsize 110
                        spacing 2

                        text entry["src"]:
                            size 16
                            color VN3_DIM
                            xalign 1.0

                        text entry["kind"]:
                            size 14
                            color VN3_FAINT
                            xalign 1.0

                else:

                    text "？？？":
                        size 22
                        color VN3_FAINT
                        xsize 525

                    text "尚未记录":
                        style "vn3_card_sub"
                        size 16
                        xsize 110


# ---------- 时间卡片：按入账章节聚合，副题为对应线索 ----------

screen vn3_note_time_card(group, delay=0.0):

    button:
        background "vn3_card_dark"
        hover_background "vn3_card_dark_hover"
        xsize 695
        padding (0, 0)
        action NullAction()
        at vn3_row_in(delay)

        frame:
            background None
            xsize 695
            padding (22, 16)

            vbox:
                spacing 3
                xfill True

                text group["src"]:
                    size 22
                    color VN3_PAPER_HI

                text "、".join(group["names"]):
                    style "vn3_card_sub"
                    size 15


# ---------- 观察笔记主屏 ----------

screen vn3_note():

    tag menu

    # 屏内关闭兜底：再按 N 或 Esc / 右键 返回（菜单上下文 overlay 捕手被抑制）。
    key "n" action Return()
    key "game_menu" action Return()

    $ total = len(VN3_NOTE_CLUES)
    $ got = vn3_note_got()

    use game_menu("观察笔记", scroll="viewport"):

        vbox:
            spacing 22
            xalign 0.5
            xsize 1430

            # 进度 + 缺口提示（只报条数，不剧透结局）
            fixed:
                xsize 1430
                ysize 56

                hbox:
                    yalign 0.5
                    spacing 22

                    text "已入账 [got] / [total] 条":
                        size 24
                        color VN3_GOLD_SOFT

                    text ("卷宗已合拢。" if got >= total
                          else "其余线索仍散落在过往章节里，继续推进便能补齐。"):
                        style "vn3_card_sub"
                        size 18

            for col in VN3_NOTE_COLUMNS:

                if col == "时间":
                    $ rows = vn3_note_chapters()
                    $ mode = "time"
                elif col == "地点":
                    $ rows = vn3_note_places()
                    $ mode = "place"
                else:
                    $ rows = vn3_note_by_column(col)
                    $ mode = "clue"

                vbox:
                    spacing 18
                    xsize 1430

                    text col:
                        size 21
                        color VN3_GOLD
                        kerning 3

                    if rows:

                        $ indexed_rows = list(enumerate(rows))

                        for row in vn3_note_chunks(indexed_rows, 2):

                            hbox:
                                spacing 16
                                xsize 1430

                                for idx, entry in row:
                                    if mode == "time":
                                        use vn3_note_time_card(entry, delay=vn3_stagger(idx, step=0.02, cap=0.20))
                                    elif mode == "place":
                                        use vn3_note_place_card(entry, delay=vn3_stagger(idx, step=0.02, cap=0.20))
                                    else:
                                        use vn3_note_card(entry, delay=vn3_stagger(idx, step=0.02, cap=0.20))

                    else:

                        frame:
                            background "vn3_card_dark"
                            xsize 1430
                            padding (22, 16)

                            text "暂无[col]类记录。":
                                style "vn3_card_sub"
