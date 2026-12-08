# ============================================================
#  VN3 售后 20261202 · 过渡 / CG 入场效果 / 光圈开合（净室实现，不抄外部代码）
#  ------------------------------------------------------------
#  1) 统一黑场：进 CG / 进场景 / 章节切入共用一套「渐黑 → 渐亮」，时长曲线可调；
#     快进 / 跳过由引擎层自动置空过渡（renpy.transition 检测 config.skipping），
#     不会卡在黑场；读档 after_load 不挂黑场。
#  2) 逐张 CG 专属入场效果：预设 push_slow / slide_h / breathe / iris；
#     每张 CG 一个配置键，未配走默认黑场（静态 cover，不运动）。
#  3) 分辨率适配：20:9 全画幅不裁；16:9 按逐张锚点重心裁两侧，不居中硬裁；
#     锚点读离线测量表 VN3_CG_ANCHOR（见 vn3_cg_anchor_data.rpy），运行时不现算。
#  4) 光圈开合：径向遮罩 ImageDissolve，中心 / 时长 / 缓动可调，一行调用；
#     完全不依赖闭眼差分素材。
#  约束：只动 alpha / offset / zoom / crop，不拉伸、不糊、不裁主体。
# ============================================================

init offset = 1

# ---------- 黑场时长 / 曲线（可调） ----------
define VN3_BLACK_OUT = 0.28
define VN3_BLACK_HOLD = 0.06
define VN3_BLACK_IN = 0.28
define VN3_BLACK_COLOR = "#000000"

# ---------- 逐张 CG 入场效果配置键（未列出的走默认黑场静态 cover） ----------
# push_slow 缓慢推镜 / slide_h 横向滑入 / breathe 轻微呼吸缩放 / iris 光圈开合
define VN3_CG_EFFECT = {
    "cg01": "push_slow",
    "cg02": "slide_h",
    "cg08": "slide_h",
    "cg09": "iris",
    "cg11": "push_slow",
    "cg15": "breathe",
    "cg16": "push_slow",
    "cg19": "push_slow",
    "cg21": "slide_h",
    "cg22": "push_slow",
    "cg18": "push_slow",
}

# CG 源全画幅尺寸（与 vn3_cg.rpy 头注一致：2400×1080 / 20:9）
define VN3_CG_SRC_W = 2400
define VN3_CG_SRC_H = 1080


# ---------- 入场运动 transform（只动 zoom / offset / alpha，不裁不拉伸） ----------

# 缓慢推镜：1.02 → 1.05
transform eff_push_slow(dur=1.2):
    zoom 1.02
    easeout dur zoom 1.05

# 横向滑入：从左外 60px 滑回，淡入叠加
transform eff_slide_h(dur=0.8, dx=-60):
    alpha 0.0
    xoffset dx
    parallel:
        ease dur alpha 1.0
    parallel:
        easeout dur xoffset 0

# 轻微呼吸缩放：落定后 1.02 ↔ 1.04 缓慢往复
transform eff_breathe(lo=1.02, hi=1.04, dur=2.4):
    zoom lo
    block:
        ease dur zoom hi
        ease dur zoom lo
        repeat


init python:

    # 运动预设注册表（iris 走过渡层，不在此挂 sprite 运动）
    VN3_EFF_MOTION = {
        "push_slow": eff_push_slow,
        "slide_h": eff_slide_h,
        "breathe": eff_breathe,
    }

    def _vn3_warper(name):
        """缓动曲线：linear / easein / easeout。返回 time_warp 可调用对象。"""
        if name == "easein":
            return lambda t: t * t
        if name == "easeout":
            return lambda t: 1.0 - (1.0 - t) * (1.0 - t)
        return lambda t: t

    # ---- 跳过 / 快进静音判定：处于跳过或快进时，过渡瞬时到位，不卡黑场 ----
    def _vn3_skip_muted():
        try:
            if renpy.is_skipping():
                return True
            if renpy.config.skipping == "fast":
                return True
        except Exception:
            pass
        return False

    def _vn3_no_trans():
        return renpy.display.transition.NoTransition(0)

    # ---- 统一黑场过渡工厂（跳过 / 快进时置空过渡，瞬时到位） ----
    def vn3_black_trans(out=None, hold=None, inn=None):
        if _vn3_skip_muted():
            return _vn3_no_trans()
        return Fade(
            out if out is not None else VN3_BLACK_OUT,
            hold if hold is not None else VN3_BLACK_HOLD,
            inn if inn is not None else VN3_BLACK_IN,
            color=VN3_BLACK_COLOR,
        )

    # ---- 章节切入：与进场景 / 进 CG 共用同一套黑场过渡 ----
    def vn3_chapter_cut():
        return vn3_black_trans()

    # ---- 锚点感知的 cover 底变换：20:9 不裁，16:9 按重心裁两侧 ----
    def vn3_cg_base(key):
        sw, sh = VN3_CG_SRC_W, VN3_CG_SRC_H
        tw, th = FV_VIEW_W, FV_VIEW_H
        anchor = VN3_CG_ANCHOR.get(key, {})
        fx = float(anchor.get("fx", 0.5))
        fy = float(anchor.get("fy", 0.5))
        s = max(float(tw) / sw, float(th) / sh)
        scaled_w, scaled_h = sw * s, sh * s
        cw, ch = tw / s, th / s
        max_x = max(0.0, scaled_w - cw)
        max_y = max(0.0, scaled_h - ch)
        x = max(0.0, min(max_x, max_x * fx))
        y = max(0.0, min(max_y, max_y * fy))
        return Transform(crop=(x, y, cw, ch), zoom=s, xalign=0.5, yalign=0.5)

    def vn3_cg_at_list(key):
        lst = [vn3_cg_base(key)]
        preset = VN3_CG_EFFECT.get(key)
        if preset in VN3_EFF_MOTION:
            lst.append(VN3_EFF_MOTION[preset])
        return lst

    def vn3_cg_preset(key):
        return VN3_CG_EFFECT.get(key, "black")

    # ---- CG 进出辅助（剧情一行调用）----
    def vn3_show_cg(key, zorder=100):
        renpy.show(key, at_list=vn3_cg_at_list(key), zorder=zorder)
        preset = vn3_cg_preset(key)
        if preset == "iris":
            renpy.transition(vn3_iris_trans(VN3_IRIS_DUR, VN3_IRIS_EASE, reverse=False))
        else:
            renpy.transition(vn3_black_trans())

    def vn3_hide_cg(key):
        renpy.hide(key)
        renpy.transition(vn3_black_trans())

    # ---- 场景 / 章节切入辅助（统一黑场）----
    def vn3_scene(bg, at_list=None):
        renpy.scene()
        renpy.show(bg, at_list=at_list or [fv_bg])
        renpy.transition(vn3_black_trans())

    # ---- 光圈 / 径向遮罩开合（睁眼；不依赖闭眼素材）----
    VN3_IRIS_DUR = 0.6
    VN3_IRIS_EASE = "easeout"

    def vn3_iris_trans(dur=None, easing=None, reverse=False):
        if _vn3_skip_muted():
            return _vn3_no_trans()
        dur = VN3_IRIS_DUR if dur is None else float(dur)
        easing = VN3_IRIS_EASE if easing is None else easing
        return ImageDissolve(
            "branding/iris_radial.png",
            dur,
            reverse=reverse,
            time_warp=_vn3_warper(easing),
        )

    def vn3_open_eye(center=(0.5, 0.5), dur=None, easing=None):
        """一行调用：光圈由中心向外展开（睁眼）。
        center=(cx,cy) 为归一化中心；当前径向遮罩以屏幕中心生成，偏心中心预留，
        待非对称遮罩素材接入后生效。时长 / 缓动可调。"""
        store.vn3_iris_center = (float(center[0]), float(center[1]))
        renpy.transition(vn3_iris_trans(dur, easing, reverse=False))

    def vn3_iris_close(center=(0.5, 0.5), dur=None, easing="easein"):
        """一行调用：光圈由外向中心收拢（闭眼/压暗）。不播放任何闭眼差分帧。"""
        store.vn3_iris_center = (float(center[0]), float(center[1]))
        renpy.transition(vn3_iris_trans(dur, easing, reverse=True))

    # ---- 读档 / 回滚兜底：不挂持久黑场 ----
    # config.after_load_transition 已在 options.rpy 置 None，读档不回放过渡；
    # 本回调再兜底隐藏可能残留的黑场层，保证回滚后不停在黑场。
    def _vn3_after_load_clear_black():
        try:
            renpy.hide("vn3_black_overlay")
        except Exception:
            pass

    config.after_load_callbacks.append(_vn3_after_load_clear_black)
