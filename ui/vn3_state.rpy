# ============================================================
#  VN3《光蚀之处》• 核心状态层
#  ------------------------------------------------------------
#  跨章进度、界面偏好、字号档位与存档元数据的单一真值。
#  规则对齐 VN2《雾线》core/00_state.rpy：
#   1) 跨章状态一律 default 声明（存档兼容）
#   2) 字号三档：小 26 / 标准 30 / 大 34，默认标准，落 persistent
#   3) 存档：自动 5 槽，手动 9 页 × 6 槽
# ============================================================

define vn3_linmo = Character("[vn3_player]", what_color="#5A3A28")

init -6 python:

    VN3_CHAPTER_TOTAL = 28
    VN3_CG_IDS = ["cg%02d" % i for i in range(1, 25)]
    VN3_CG_TOTAL = len(VN3_CG_IDS)
    VN3_ENDING_TOTAL = 7

    # 字号三档（小 / 标准 / 大），对白与人名字号实时读这里。
    VN3_TEXT_SCALES = [
        ("小", 26),
        ("标准", 30),
        ("大", 34),
    ]

    # 存档元数据（skeleton 阶段占位，进正文后由剧情回调回填）
    VN3_DEFAULT_VALUES = {
        "vn3_chapter_id":    "ch01",
        "vn3_chapter_no":   0,
        "vn3_chapter_title": "",
        "vn3_player":        "林默",
    }


# ---------- 跨章状态（default，存档兼容） ----------

default vn3_chapter_id    = VN3_DEFAULT_VALUES["vn3_chapter_id"]
default vn3_chapter_no    = VN3_DEFAULT_VALUES["vn3_chapter_no"]
default vn3_chapter_title = VN3_DEFAULT_VALUES["vn3_chapter_title"]
default vn3_player        = VN3_DEFAULT_VALUES["vn3_player"]
default vn3_name_input    = "默"
default vn3_notice_shown  = False


# ---------- 界面偏好（落 persistent） ----------

default persistent.vn3_ambience   = "auto"      # auto / day / night
default persistent.vn3_chapters   = set()
default persistent.vn3_cg         = set()
default persistent.vn3_endings   = set()
default persistent.vn3_text_scale = 1           # 0 小 / 1 标准 / 2 大
default persistent.notice_ack     = False
default persistent.notice_hide    = False
default persistent.notice_menu_closed = False
default persistent.vn3_pending_given = "默"
default persistent.vn3_last_given = "默"
default persistent.reduce_motion = False
# 对白 HUD 皮肤：new=096 暗金界面（默认）；legacy=067 米色阅读面板（保留可切，未删除）
default persistent.vn3_hud_skin = "new"


init python:

    import datetime
    import re

    # ---------- 主角命名（姓氏锁定「林」） ----------

    def vn3_stage_player_name(given):
        given = (given or "").strip()
        given = re.sub(r"[^\u4e00-\u9fffA-Za-z0-9_-]", "", given)
        if given.startswith("林"):
            given = given[1:]
        given = given[:4] or "默"
        persistent.vn3_pending_given = given

    def vn3_apply_player_name():
        given = getattr(persistent, "vn3_pending_given", "") or "默"
        given = re.sub(r"[^\u4e00-\u9fffA-Za-z0-9_-]", "", given)[:4] or "默"
        store.vn3_player = "林" + given
        persistent.vn3_last_given = given

    # ---------- 进度统计 ----------

    def vn3_progress():
        valid_ch = {"ch%02d" % i for i in range(1, VN3_CHAPTER_TOTAL + 1)}
        ch = len((persistent.vn3_chapters or set()) & valid_ch)
        cg = len((persistent.vn3_cg or set()) & set(VN3_CG_IDS))
        end = len(persistent.vn3_endings or set())
        return (min(ch, VN3_CHAPTER_TOTAL),
                min(cg, VN3_CG_TOTAL),
                min(end, VN3_ENDING_TOTAL))

    # ---------- 章节 / 结局解锁记录（set 去重，老存档兼容） ----------

    def vn3_unlock_chapter(ch_id):
        """记录已读章节，并把当前章节元数据写回 store，存档卡才能显示章号。"""
        bag = getattr(persistent, "vn3_chapters", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(ch_id)
        persistent.vn3_chapters = bag

        store.vn3_chapter_id = ch_id
        try:
            store.vn3_chapter_no = int(str(ch_id)[2:])
        except Exception:
            store.vn3_chapter_no = 0
        store.vn3_chapter_title = ""

    def vn3_unlock_ending(end_id):
        """记录已达成结局。set 语义：重复达成 / 读档重进不会重复 +1。"""
        bag = getattr(persistent, "vn3_endings", None)
        if not isinstance(bag, set):
            bag = set()
        bag.add(end_id)
        persistent.vn3_endings = bag

    # ---------- 主菜单氛围（白天 / 夜晚 / 跟随时间） ----------

    def vn3_is_day():
        mode = getattr(persistent, "vn3_ambience", "auto")
        if mode == "day":
            return True
        if mode == "night":
            return False
        return 6 <= datetime.datetime.now().hour < 18

    def vn3_day_bg_ok():
        return renpy.loadable("images/bg/day_classroom.png")

    def vn3_cycle_ambience():
        cur = getattr(persistent, "vn3_ambience", "auto")
        persistent.vn3_ambience = {"auto": "day", "day": "night", "night": "auto"}[cur]
        renpy.restart_interaction()

    def vn3_ambience_label():
        return {"auto": "跟随时间", "day": "白天", "night": "夜晚"}[
            getattr(persistent, "vn3_ambience", "auto")]

    # ---------- 字号 ----------

    def vn3_dialogue_size():
        try:
            return VN3_TEXT_SCALES[persistent.vn3_text_scale][1]
        except Exception:
            return 30

    def vn3_name_size():
        return vn3_dialogue_size()

    def vn3_set_text_scale(index):
        persistent.vn3_text_scale = max(0, min(len(VN3_TEXT_SCALES) - 1, int(index)))
        renpy.restart_interaction()

    # ---------- 减少动画 ----------

    def vn3_toggle_reduce_motion():
        persistent.reduce_motion = not bool(persistent.reduce_motion)

    def vn3_reduce():
        return bool(persistent.reduce_motion)

    # ---------- 对白 HUD 皮肤开关（新版默认 / 旧米色面板可切回） ----------

    def vn3_hud_is_legacy():
        return getattr(persistent, "vn3_hud_skin", "new") == "legacy"

    def vn3_toggle_hud_skin():
        persistent.vn3_hud_skin = "legacy" if vn3_hud_is_legacy() else "new"
        renpy.restart_interaction()

    def vn3_hud_skin_label():
        return "旧米色面板" if vn3_hud_is_legacy() else "新版暗金"

    # ---------- 错峰工具 ----------

    def vn3_stagger(i, step=0.04, cap=0.40):
        """第 i 项的入场延迟，带封顶，避免长列表末尾等太久。"""
        return min(cap, max(0, i) * step)

    # ---------- 存档配置：自动 5 槽，手动 9 页 × 6 槽 ----------

    config.autosave_slots = 5
    config.has_autosave = True
    config.autosave_on_choice = True
    # 退出时自动存档会拍到主菜单 / 启动页，覆盖章节缩略图；关掉。
    config.autosave_on_quit = False

    def vn3_save_json(d):
        """存档时回填章节上下文，供存档卡显示。"""
        d["vn3_chapter_no"] = int(getattr(store, "vn3_chapter_no", 0) or 0)
        d["vn3_chapter"] = getattr(store, "vn3_chapter_title", "") or ""
        d["vn3_player"] = getattr(store, "vn3_player", "林默") or "林默"

    if vn3_save_json not in config.save_json_callbacks:
        config.save_json_callbacks.append(vn3_save_json)

