# ============================================================
#  VN3 售后 20261201 · 追加接口（净室实现，不抄外部代码）
#  朝向反转 / 纯享等待 / 震屏 / 睁眼眨眼 预留接口。
#  眨眼/睁眼依赖专用帧素材，当前素材未到位，接口先占位，待素材接入后补全。
# ============================================================

default persistent.vn3_logo_flow = True
default vn3_flip_map = {}

init python:

    # ---- 朝向反转 ----
    def vn3_set_flip(tag, on=True):
        store.vn3_flip_map[tag] = bool(on)

    def vn3_get_flip(tag):
        return bool(store.vn3_flip_map.get(tag, False))

    # ---- 演出：纯享等待（无 UI 停留；可选极慢推镜由剧情另挂 bg_push_slow）----
    def vn3_pure_wait(dur=2.0):
        renpy.pause(float(dur), hard=True)

    # ---- 主菜单流光开关 ----
    def vn3_toggle_logo_flow():
        persistent.vn3_logo_flow = not bool(persistent.vn3_logo_flow)
        renpy.restart_interaction()

    # ---- 演出：震屏（返回既有震屏 transform 名，剧情对当前立绘重挂）----
    def vn3_shake(level="soft"):
        return "vn3_shake_hard" if level == "hard" else "vn3_shake_soft"

    # ---- 眨眼 / 闭眼：【已弃用，待 Gen2 素材换真帧】----
    # 旧“眼神位移 + 轻微缩放”的闭眼近似本轮下线：代码保留、默认关闭、不再被剧情/探针调用。
    # 待 Gen2 闭眼 / 半睁专用帧补齐后，再在此接入真帧差分；当前一律返回 None，不做闭眼演出。
    def vn3_blink():
        return None

    # ---- 睁眼：改走光圈 / 径向遮罩开合（实现见 vn3_aftersales_trans.rpy）----
    # 不依赖任何闭眼差分素材；此处仅保留兼容包装，转发到光圈实现。
    def vn3_open_eye(center=(0.5, 0.5), dur=None, easing=None):
        store.vn3_open_eye(center=center, dur=dur, easing=easing)

transform vn3_flip_x:
    xzoom -1.0
