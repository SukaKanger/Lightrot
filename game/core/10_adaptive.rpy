# ============================================================
#  FluffVN 运行时 · 设备自适应画布
#  ------------------------------------------------------------
#  规则：
#   - Windows / Linux / macOS：auto 走 16:9 安全默认（1920×1080）；
#     设置显式 20:9 时给 2400×1080，显式 16:9 回 1920×1080。
#   - Android：auto 按物理屏幕比例自适应（夹在 16:9–21:9），
#     20:9 为 2400×1080；显式档位与电脑一致。
#   - 夹在 16:9 与 21:9 之间，避免超宽屏把 UI 拉散
#  背景用 fv_bg cover 填充；设计稿 1920 宽的内容用 fv_safe 居中安全区。
# ============================================================

init -100 python:

    FV_BASE_W = 1920
    FV_BASE_H = 1080
    FV_WIDE_W = 2400
    FV_MIN_RATIO = 16.0 / 9.0
    FV_MAX_RATIO = 21.0 / 9.0

    FV_VIEW_W = FV_BASE_W
    FV_VIEW_H = FV_BASE_H
    FV_VIEW_RATIO = FV_MIN_RATIO

    def fv_is_android():
        try:
            return bool(renpy.android)
        except Exception:
            try:
                return bool(renpy.variant("android"))
            except Exception:
                return False

    def fv_aspect_pref():
        try:
            mode = getattr(persistent, "vn3_aspect", "auto")
        except Exception:
            mode = "auto"
        return mode if mode in ("auto", "16:9", "20:9") else "auto"

    def fv_probe_physical():
        """取物理屏像素尺寸 (宽, 高)；取不到返回 (0, 0)。

        renpy.get_physical_size() 依赖 renpy.display.draw，而 init 阶段 draw
        还没建（Interface.start() 要等首次 interact）→ 调用必抛异常。
        init 阶段改用 SDL 显示信息（pygame_sdl2.display）读屏幕像素尺寸，
        让 auto 档能在建窗口前就按物理屏比例定好画布。
        """
        try:
            pw, ph = renpy.get_physical_size()
            if pw and ph:
                return int(pw), int(ph)
        except Exception:
            pass
        try:
            import pygame_sdl2 as _pg
            _pg.display.init()
            info = _pg.display.Info()
            cw, ch = int(info.current_w or 0), int(info.current_h or 0)
            if cw > 0 and ch > 0:
                return cw, ch
        except Exception:
            pass
        return 0, 0

    def fv_pick_view_size():
        """按设备/设置挑虚拟画布。

        电脑：auto/16:9 → 1920×1080 安全默认；显式 20:9 → 2400×1080。
        安卓：auto 按物理屏比例夹在 16:9–21:9；显式档位同电脑。
        """
        mode = fv_aspect_pref()

        # 桌面端一律 1920×1080：20:9 只用于安卓，不许 PC 起 2400 画布。
        # 背景与 CG 仍可用 fv_bg 铺满，但 UI/菜单全部按 1920 设计带。
        if not fv_is_android():
            return FV_BASE_W, FV_BASE_H

        if mode == "16:9":
            return FV_BASE_W, FV_BASE_H
        if mode == "20:9":
            return FV_WIDE_W, FV_BASE_H

        # mode == "auto"

        pw, ph = fv_probe_physical()

        if not pw or not ph:
            return FV_WIDE_W, FV_BASE_H

        # Android 可能以竖屏返回物理尺寸；横屏游戏取长短边比。
        ratio = float(max(pw, ph)) / float(min(pw, ph))
        ratio = max(FV_MIN_RATIO, min(FV_MAX_RATIO, ratio))

        vw = int(round(FV_BASE_H * ratio / 2.0) * 2)
        return vw, FV_BASE_H


    def fv_reprobe_view():
        """显示启动后二次探测，刷新布局缓存，并同步 config 画布尺寸。"""
        global FV_VIEW_W, FV_VIEW_H, FV_VIEW_RATIO
        vw, vh = fv_pick_view_size()
        FV_VIEW_W, FV_VIEW_H = vw, vh
        FV_VIEW_RATIO = float(vw) / float(vh)
        # 二次探测路径同样把 config 画布与 FV_VIEW_* 对齐刷新。
        config.screen_width = FV_VIEW_W
        config.screen_height = FV_VIEW_H


    def fv_sync_display_size():
        """显示启动（draw 已建、首次 interact 之前）按真实物理尺寸校正画布。

        init 阶段拿不到物理尺寸（renpy.display.draw 还是 None），SDL 的
        Info() 在安卓给的是尚未全屏的临时窗口（真机实测 2298×984：扣掉了
        左侧 90px 挖孔列和系统栏），比例 2.335 被 21:9 夹成 2520×1080，
        和全屏窗口 2388×1080 对不上，画面上下各留 29px 黑边。
        Interface.start() 末尾 draw 已经建好，renpy.get_physical_size()
        直接给出全屏窗口真实像素；这里仅在 auto 档且与 init 画布不一致时，
        改 config 画布并用 interface.set_mode() 按新虚拟尺寸重建渲染器
        （与引擎切换渲染器同一路径），再重启交互让各屏按新尺寸重排。
        """
        if not fv_is_android():
            return
        if fv_aspect_pref() != "auto":
            return
        try:
            pw, ph = renpy.get_physical_size()
        except Exception:
            return
        if not pw or not ph:
            return

        global FV_VIEW_W, FV_VIEW_H, FV_VIEW_RATIO
        ratio = float(max(pw, ph)) / float(min(pw, ph))
        ratio = max(FV_MIN_RATIO, min(FV_MAX_RATIO, ratio))
        vw = int(round(FV_BASE_H * ratio / 2.0) * 2)
        vh = FV_BASE_H
        if vw == FV_VIEW_W and vh == FV_VIEW_H:
            return

        FV_VIEW_W, FV_VIEW_H = vw, vh
        FV_VIEW_RATIO = float(vw) / float(vh)
        config.screen_width = vw
        config.screen_height = vh
        try:
            renpy.display.interface.set_mode()
        except Exception:
            pass
        try:
            renpy.restart_interaction()
        except Exception:
            pass


init 1 python:

    FV_VIEW_W, FV_VIEW_H = fv_pick_view_size()
    FV_VIEW_RATIO = float(FV_VIEW_W) / float(FV_VIEW_H)

    # 与 FV_VIEW_W/H 对齐刷新 config 画布；16:9 默认即 1920×1080，零变化。
    config.screen_width = FV_VIEW_W
    config.screen_height = FV_VIEW_H

    # 不再在显示启动后只改 config.screen_width 而不重建渲染器（2.28.8 右侧
    # 露出 24 虚拟像素原色条的根因）。改为 fv_sync_display_size：物理尺寸
    # 与 init 画布不一致时，config、FV_VIEW_* 与 draw 虚拟尺寸一起按新值重建。
    config.display_start_callbacks.append(fv_sync_display_size)


## 背景铺满：等比放大到覆盖整个虚拟画布，多出来的部分裁掉。
transform fv_bg(fit_w=None, fit_h=None):
    xysize ((fit_w or FV_VIEW_W), (fit_h or FV_VIEW_H))
    fit "cover"


## 安全区：所有菜单/设置内容按 1920 设计带居中；2400 画布上两侧各留 240 余量。
## 旧版这里写 FV_BASE_W=2400，在 1920 画布上会把整块内容居中后左右各裁掉 240，
## 左侧导航因此只剩最右一个字（“游戏/章/画”）。现锁 min(FV_VIEW_W, FV_BASE_W)。
transform fv_safe:
    xalign 0.5
    xsize min(FV_VIEW_W, FV_BASE_W)
    ysize FV_VIEW_H


## 右锚点元素（xalign 1.0）：整体左移半幅余量，贴回居中设计带右缘。
## 1920 画布 offset=0；2400 画布 offset=-(2400-1920)/2=-240。
transform fv_right:
    xoffset -(FV_VIEW_W - FV_BASE_W) / 2.0
