# ============================================================
#  VN3《光蚀之处》• 角色演出层（舞台）
#  ------------------------------------------------------------
#  同框最多三人：left / center / right。
#  说话者全亮 alpha 1.0 + 亮度 +5%；换人时上浮 8px（0.12s 起 / 0.16s 回）。
#  非说话者实心压暗：alpha 1.0 + 低饱和 + 降亮度 + 冷色微染，不再透明透底。
#  由 tools/wire_vn3_stage.py 在编译产物里插入 $ vn3_focus("tag") 调用。
#  正式立绘按 game/images/chr/<tag>/<tag>_<expr>.png 同名覆盖即可。
#
#  站位规则（laneB 第二轮返工，2026-11-26）：
#   · 三人同框：主角林默固定最左；陈朗居中、周叙居右，其余配角按优先级填。
#   · 两人同框：主角 + 另一人排 左 + 中；无主角两人排 中 + 右，不留空位。
#   · 单人场景：居中（沿用既有美术构图）。
#   · 退场一人后，剩余角色自动重排槽位。
#
#  归一化规则（2026-11-27 返工，取代旧的统一 zoom 0.78）：
#   · 每角色取全部表情的 alpha 并集包围盒（本地脚本实测，见下表），裁掉透明边；
#   · 裁后人物可见高度统一到 VN3_TARGET_H = 864px（介于 768 与 960 之间，脚部下压 32px 可被对话框/隐藏 UI 盖住），宽高比不变，脚底贴屏底；
#   · 不再使用统一 zoom；缩放系数由包围盒高度反推，各角色独立。
#
#  残影 / 叠层加固：
#   · 同一 tag 换表情前先 hide 旧 entry，再 show 新图，杜绝旧图残留。
#   · 立绘统一 zorder 0（CG 为 100，压在立绘之上，不与立绘争层）。
#   · show 每次重建 at_list，不沿用旧 transform 的 alpha / 色彩状态。
#   · scene 语句 / 章节切换经 scene_callback 强制 reset：清旧 tag、旧表情、重复 entry。
# ============================================================

init offset = 1

default vn3_speaker = None
default vn3_stage_slots = {}
default vn3_stage_expr = {}

transform vn3_slot_left:
    xcenter 0.16
    yalign 1.0

transform vn3_slot_center:
    xcenter 0.50
    yalign 1.0

transform vn3_slot_right:
    xcenter 0.84
    yalign 1.0

transform vn3_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.05)

transform vn3_char_dim:
    # 实心压暗：不透明，低饱和 + 降亮度 + 冷色微染，杜绝透明鬼影。
    alpha 1.0
    matrixcolor SaturationMatrix(0.45) * BrightnessMatrix(-0.20) * TintMatrix("#D9E2EC")

transform vn3_speaker_hop:
    easeout 0.12 yoffset -8
    easein 0.16 yoffset 0

transform vn3_shake_soft:
    linear 0.03 xoffset 6
    linear 0.03 xoffset -6
    linear 0.03 xoffset 4
    linear 0.03 xoffset -4
    linear 0.03 xoffset 0

transform vn3_shake_hard:
    linear 0.02 xoffset 10 yoffset 3
    linear 0.02 xoffset -10 yoffset -3
    linear 0.02 xoffset 7 yoffset 2
    linear 0.02 xoffset -7 yoffset -2
    linear 0.02 xoffset 0 yoffset 0

init python:
    # ---- 每角色归一化表（本地脚本 measure_bbox.py 实测 alpha 并集包围盒） ----
    # crop = (x, y, w, h)，源图 1024×1024；zoom = 目标高 / 包围盒高，运行时反推。
    # 目标可见高 960px（1080P，约 89% 屏高），底部对齐，宽高比保持不变；三人同屏按左右槽位避让不叠脸。
    VN3_TARGET_H = 864.0

    VN3_SPRITE_NORM = {
        # tag          x    y    w    h
        "linmo":     (273,  53, 510, 938),
        "ziyu":      (311,  88, 531, 904),
        "chenlang":  (235,  73, 603, 926),
        "songci":    (254,  60, 504, 945),
        "fangyuan":  (154, 105, 537, 846),
        "linyuan":   (110,  46, 753, 948),
        "principal": (220,  11, 617,1003),
        "zheng":     (279,  71, 458, 941),
    }

    # 全部需要强制清场的 tag：归一后 key + vn3_ 前缀别名（linmo / vn3_linmo 同族）。
    VN3_ALL_TAGS = list(VN3_SPRITE_NORM.keys()) + ["vn3_" + k for k in VN3_SPRITE_NORM.keys()]

    VN3_SLOT = {"left": vn3_slot_left, "center": vn3_slot_center, "right": vn3_slot_right}
    # 显式层序：左槽在后、右槽在前，避免同 zorder 下按 show 调用顺序随机叠人。
    VN3_SLOT_Z = {"left": 0, "center": 1, "right": 2, "farleft": 0, "farright": 3}

    def _vn3_z(tag):
        return VN3_SLOT_Z.get(store.vn3_stage_slots.get(tag, "center"), 1)
    # 空位挑选顺序：左 → 中 → 右 → 最右 → 最左；多人同框先占新槽，避免回撞左槽。
    VN3_SLOT_ORDER = ["left", "center", "right", "farright", "farleft"]
    # 主角 tag：任何局面下固定占最左槽位。
    VN3_PROTAG_TAGS = {"linmo", "vn3_linmo"}
    # 配角槽位优先级：三人同框时按此表依次填 中、右。
    # 固定：陈朗(chenlang) 居中，周叙(ziyu) 居右。
    VN3_OTHER_ORDER = ["chenlang", "ziyu", "songci", "fangyuan", "linyuan", "principal", "zheng"]
    VN3_DEFAULT_EXPR = {
        "linmo": "neutral",
        "vn3_linmo": "neutral",
        "ziyu": "neutral",
        "chenlang": "neutral",
        "songci": "neutral",
        "fangyuan": "neutral",
        "linyuan": "neutral",
        "principal": "neutral",
        "zheng": "neutral",
    }

    def vn3_normalize_tag(tag):
        """别名归一：vn3_<tag> 与 <tag> 视为同一角色，避免双份立绘并存。
        数据驱动：剥掉 vn3_ 前缀后命中归一表即归一；未命中原样返回。"""
        if tag in VN3_SPRITE_NORM:
            return tag
        if tag and tag.startswith("vn3_") and tag[4:] in VN3_SPRITE_NORM:
            return tag[4:]
        return tag

    def vn3_alias_tags(tag):
        """该角色在舞台上可能占用的全部 tag（归一后 key + vn3_ 前缀别名）。
        清场时双扫：历史遗留挂在 vn3_<tag> 下的孤儿 entry 也一并藏掉，杜绝残影。"""
        n = vn3_normalize_tag(tag)
        fam = [n]
        pre = "vn3_" + n
        if pre != n:
            fam.append(pre)
        return fam

    def vn3_master_entries():
        """直接遍历 master 层在场 entry（不靠 tag 拼写猜测），返回 entry 列表。
        兜底用于清扫历史上以任意别名 / 前缀挂出、但未被 alias_tags 枚举到的挂件。"""
        try:
            sl = renpy.game.context().scene_lists
            return list(sl.layers.get("master", []))
        except Exception:
            return []

    def vn3_hide_family(tag):
        """按族系藏掉该角色全部在场 entry：
        1) 先按族系 tag（归一 key + vn3_ 前缀别名）renpy.hide；
        2) 再遍历 master 层 entry 兜底：tag 落在族系内的孤儿挂件一并藏掉。
        与具体表情名无关，只认角色族系，保证换表情是替换而非叠加。"""
        fam = set(vn3_alias_tags(tag))
        for t in fam:
            renpy.hide(t)
        for e in vn3_master_entries():
            if getattr(e, "tag", None) in fam:
                renpy.hide(e.tag)

    def _vn3_norm_transform(tag):
        """按角色包围盒裁掉透明边，并把可见高度缩到 VN3_TARGET_H；未知 tag 兜底等比。"""
        crop = VN3_SPRITE_NORM.get(tag)
        if crop is None:
            return Transform(zoom=0.8)
        x, y, w, h = crop
        return Transform(crop=(x, y, w, h), zoom=VN3_TARGET_H / h)

    def vn3_stage_reset():
        """强制清场：藏掉全部已知角色族系（含 vn3_ 前缀别名）的旧 entry，
        清空槽位 / 表情 / 说话人状态。"""
        for t in VN3_SPRITE_NORM.keys():
            vn3_hide_family(t)
        # 字典兜底：清掉历史遗留的别名 key，避免别名档残留到 relayout / focus。
        for alias in ["vn3_linmo"] + ["vn3_" + k for k in VN3_SPRITE_NORM.keys()]:
            store.vn3_stage_slots.pop(alias, None)
            store.vn3_stage_expr.pop(alias, None)
        store.vn3_stage_slots = {}
        store.vn3_stage_expr = {}
        store.vn3_speaker = None

    def _vn3_scene_cast_reset(layer):
        """scene 语句回调：master 层切场景时强制 reset，杜绝旧 tag / 旧表情漂浮残留。"""
        if layer in (None, "master"):
            vn3_stage_reset()

    # 挂到 scene 回调链：scene bg ... 之后自动清场（剧本里的 $ vn3_stage_reset() 仍保留）。
    if _vn3_scene_cast_reset not in config.scene_callbacks:
        config.scene_callbacks.append(_vn3_scene_cast_reset)

    def vn3_relayout():
        """按在场人数与主角 / 配角优先级重排槽位，结果写回 vn3_stage_slots。"""
        slots = store.vn3_stage_slots
        tags = list(slots.keys())
        prot = [t for t in tags if t in VN3_PROTAG_TAGS]
        others = [t for t in tags if t not in VN3_PROTAG_TAGS]
        # 配角按固定优先级排序：陈朗 → 周叙 → 宋辞 → 方远 ……
        others.sort(key=lambda t: VN3_OTHER_ORDER.index(t) if t in VN3_OTHER_ORDER else 99)
        layout = {}

        if len(tags) <= 1:
            if tags:
                layout[tags[0]] = "center"
        elif len(tags) == 2:
            if prot:
                layout[prot[0]] = "left"
                layout[others[0]] = "center"
            else:
                layout[others[0]] = "center"
                layout[others[1]] = "right"
        else:
            if prot:
                layout[prot[0]] = "left"
                # 主角已占左槽：配角依次填 中、右、最右，绝不再回写左槽撞主角。
                rest = others
                slot_seq = ["center", "right", "farright"]
            else:
                rest = tags
                slot_seq = ["center", "right", "left", "farright"]
            for t, s in zip(rest, slot_seq):
                layout[t] = s

        slots.update(layout)

    def vn3_pick_slot():
        used = list(store.vn3_stage_slots.values())
        for s in VN3_SLOT_ORDER:
            if s not in used:
                return s
        return "right"

    # 槽位按「居中 1920 安全带」取比例：电脑端只认 1920，安卓 2400 也把三人锁在中间 1920 内，避免左右被裁。
    VN3_SLOT_BAND = 1920
    # 槽位横向锚点：常规三人左/中/右；farleft/farright 留给第四、第五人，
    # 避免多人同框时新人落回已被占的左槽，与他人整块重叠遮挡。
    VN3_SLOT_X = {"left": 0.26, "center": 0.50, "right": 0.74, "farleft": 0.12, "farright": 0.88}

    def _vn3_slot_center(slot_name):
        sw = renpy.config.screen_width
        band = min(sw, VN3_SLOT_BAND)
        x0 = (sw - band) / 2.0
        return x0 + band * VN3_SLOT_X.get(slot_name, 0.50)

    def _vn3_bbox_row(tag, expr):
        """从实测数据表取 tag+表情的 bbox 行；缺表情回退 neutral/首行；无表返回 None。"""
        row = VN3_SPRITE_BBOX.get(tag)
        if not row:
            return None
        return row.get(expr) or next(iter(row.values()))

    def _vn3_at(tag, focus, expr=None):
        # 按实测 bbox 裁掉透明边，可见高归一到 VN3_SPRITE_TARGET_H(768)；
        # 数据表读自离线测量结果，运行时不再现算包围盒。
        slot_name = store.vn3_stage_slots.get(tag, "center")
        xc = _vn3_slot_center(slot_name)
        sh = renpy.config.screen_height
        r = _vn3_bbox_row(tag, expr)
        if r is not None:
            cx, cy, cw, ch = r["crop_xywh"]
            z = float(r["zoom_to_768"])
            base = Transform(crop=(cx, cy, cw, ch), zoom=z)
            dw, dh = cw * z, ch * z
        else:
            base = Transform(zoom=0.8)
            dw, dh = 1024 * 0.8, 1024 * 0.8
        # 槽位中心对齐；底部再下压 80px，脚掌自然落到画框外。
        base.xpos = int(xc - dw / 2.0)
        base.ypos = int(sh - dh + 80)
        base.xanchor = 0
        base.yanchor = 0
        lst = [base, vn3_char_focus if focus else vn3_char_dim]
        if vn3_get_flip(tag):
            lst.append(vn3_flip_x)
        return lst

    VN3_FACE_CUE = {
        "surprised": ["震惊", "惊讶", "吃惊", "愣", "一怔", "呆住", "瞪大", "瞪圆",
                      "瞳孔", "没料到", "没想到", "猛地", "骤然", "僵住", "惊"],
        "angry": ["怒", "吼", "咆哮", "咬牙", "厉声", "冷声", "斥", "拍桌", "攥紧",
                  "拳头", "恼", "火气", "发狠", "逼视", "滚", "闭嘴", "混蛋"],
        "sad": ["难过", "悲", "低声", "沉默", "叹", "眼圈", "红了眼", "垂下眼",
                "苦涩", "苦笑", "发白", "发颤", "喉结", "哭", "颤"],
        "happy": ["笑", "弯眼", "弯起", "轻松", "打趣", "调侃", "咧嘴", "笑意", "温和",
                  "哈", "好耶", "太棒"],
        "shy": ["脸红", "耳根", "别开脸", "别过脸", "窘", "不好意思", "羞"],
    }

    def vn3_infer_face(text):
        """从台词文本推断表情：强情绪词优先，其次终止标点/短问句。"""
        if not text:
            return None
        best, score = None, 0
        for exp, words in VN3_FACE_CUE.items():
            if any(w in text for w in words):
                s = 4 if exp in ("angry", "shy") else 3
                if s > score:
                    best, score = exp, s
        if "？！" in text or "！？" in text:
            return "surprised"
        if text.rstrip().endswith("！") or "！" in text[-3:]:
            if any(w in text for w in ["笑", "好", "太", "真", "哈"]):
                return "happy"
            if any(w in text for w in ["怒", "滚", "闭嘴", "混蛋", "别"]):
                return "angry"
            if score < 3:
                return "surprised"
        if text.startswith("……") or text.startswith("..."):
            if score < 3:
                return "sad"
        if text.rstrip().endswith("？") and len(text) <= 9:
            if score < 3:
                return "surprised"
        return best

    def _vn3_next_what():
        """取当前 $ vn3_focus(...) 之后那条 say 的台词文本。
        不碰剧本文件，用 Ren'Py 执行栈的 next 节点读 what。"""
        try:
            node = renpy.game.context().current
            nxt = getattr(node, "next", None)
            what = getattr(nxt, "what", None)
            if isinstance(what, str):
                return what
        except Exception:
            pass
        return ""

    def vn3_show(tag, expr=None, slot=None):
        raw = tag
        tag = vn3_normalize_tag(tag)
        if expr is None:
            expr = vn3_infer_face(_vn3_next_what()) or VN3_DEFAULT_EXPR.get(tag, "neutral")
        # 先撤同角色族系全部旧 entry（含历史遗留的 vn3_<tag> 孤儿挂件），避免重复叠层。
        vn3_hide_family(raw)
        store.vn3_stage_slots[tag] = slot or vn3_pick_slot()
        store.vn3_stage_expr[tag] = expr
        vn3_relayout()
        # 重排后必须把已在场的每个角色都按新槽位重建一遍：
        # 只 show 新来的那个，先前上台的角色仍停在旧槽位（典型症状就是主角被顶到中间）。
        for t in list(store.vn3_stage_slots.keys()):
            e = store.vn3_stage_expr.get(t, "neutral")
            vn3_hide_family(t)
            renpy.show("%s %s" % (t, e), at_list=_vn3_at(t, t == store.vn3_speaker, e), zorder=_vn3_z(t))

    def vn3_focus(tag, expr=None):
        raw = tag
        tag = vn3_normalize_tag(tag)
        # 第一人称叙事：主角不登台。所有 vn3_focus("linmo") 只登记说话人，
        # 不再 show 主角立绘，也不进入舞台槽位（避免占位、残影和后续重排顶位）。
        if tag == "linmo":
            store.vn3_speaker = tag
            store.vn3_stage_slots.pop(tag, None)
            store.vn3_stage_expr.pop(tag, None)
            vn3_hide_family(raw)
            vn3_hide_family(tag)
            vn3_relayout()
            for t in list(store.vn3_stage_slots.keys()):
                e = store.vn3_stage_expr.get(t, "neutral")
                vn3_hide_family(t)
                renpy.show("%s %s" % (t, e), at_list=_vn3_at(t, False, e), zorder=_vn3_z(t))
            return
        if expr is None:
            expr = vn3_infer_face(_vn3_next_what())
        if tag not in store.vn3_stage_slots:
            vn3_show(tag, expr)
        elif expr:
            # 同角色换表情：先撤掉旧 entry（族系双 tag + 在场遍历清扫），再 show 新图，避免旧图 / 旧变换残留。
            store.vn3_stage_expr[tag] = expr
            vn3_hide_family(raw)
        prev = store.vn3_speaker
        store.vn3_speaker = tag
        hop = (prev != tag)
        vn3_relayout()
        for t in list(store.vn3_stage_slots.keys()):
            e = store.vn3_stage_expr.get(t, "neutral")
            # 先清旧 entry（族系 tag + 在场遍历清扫）再按新槽位 / 表情重建，杜绝重复叠层与残影。
            vn3_hide_family(t)
            if t == tag:
                lst = _vn3_at(t, True, e) + ([vn3_speaker_hop] if hop else [])
            else:
                lst = _vn3_at(t, False, e)
            renpy.show("%s %s" % (t, e), at_list=lst, zorder=_vn3_z(t))

    def vn3_hide(tag):
        """退场：移除槽位/表情记录，藏掉立绘（归一前别名 + 归一后 key 双 tag 都清），剩余角色自动重排。"""
        raw = tag
        tag = vn3_normalize_tag(tag)
        if tag in store.vn3_stage_slots:
            del store.vn3_stage_slots[tag]
        store.vn3_stage_expr.pop(tag, None)
        # 族系清扫：别名与归一后 key 任一挂过 entry 都藏掉，与具体表情名无关。
        vn3_hide_family(raw)
        vn3_relayout()
        for t in list(store.vn3_stage_slots.keys()):
            ee = store.vn3_stage_expr.get(t, "neutral")
            vn3_hide_family(t)
            renpy.show("%s %s" % (t, ee), at_list=_vn3_at(t, False, ee), zorder=_vn3_z(t))

    def vn3_set_speaker(char_id):
        store.vn3_speaker = vn3_normalize_tag(char_id)
        renpy.restart_interaction()







