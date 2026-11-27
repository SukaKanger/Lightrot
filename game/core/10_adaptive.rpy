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

        try:
            pw, ph = renpy.get_physical_size()
        except Exception:
            pw, ph = 0, 0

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


init 1 python:

    FV_VIEW_W, FV_VIEW_H = fv_pick_view_size()
    FV_VIEW_RATIO = float(FV_VIEW_W) / float(FV_VIEW_H)

    # 与 FV_VIEW_W/H 对齐刷新 config 画布；16:9 默认即 1920×1080，零变化。
    config.screen_width = FV_VIEW_W
    config.screen_height = FV_VIEW_H

    # 启动后二次探测，兜底 init 阶段取不到物理尺寸的情况。
    config.display_start_callbacks.append(fv_reprobe_view)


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
