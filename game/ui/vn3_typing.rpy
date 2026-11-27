# ============================================================
#  VN3 • 打字音（对齐 VN2 ui2/95_typing.rpy 周期回调方案）
#  ------------------------------------------------------------
#  只在台词逐字慢速显示时播极短 tick，跟随文字速度；打断 / 快进 /
#  瞬时文本 / 静音时立刻停，不残留、不循环、不抢 BGM。
#  走 config.periodic_callbacks，不依赖 screen，避免 transient 屏被清掉。
# ============================================================

init offset = 1

default vn3_type_active = False
default vn3_type_next = 0.0
default vn3_type_interval = 0.30


init python:

    if not renpy.music.channel_defined("vn3_type"):
        renpy.music.register_channel(
            "vn3_type", mixer="sfx", loop=False, stop_on_mute=True)

    VN3_TYPE_TICKS = [
        "audio/ui/type_1.wav",
        "audio/ui/type_2.wav",
        "audio/ui/type_3.wav",
    ]

    def vn3_type_now():
        import time
        return time.monotonic()

    def vn3_type_allowed():
        try:
            if renpy.is_skipping():
                return False
            if renpy.config.skipping == "fast":
                return False
        except Exception:
            return False
        cps = renpy.game.preferences.text_cps
        if cps is None or cps <= 0:
            return False
        return True

    def vn3_type_play():
        try:
            path = renpy.random.choice(VN3_TYPE_TICKS)
            if renpy.loadable(path):
                renpy.sound.play(path, channel="vn3_type")
                return True
        except Exception:
            pass
        return False

    def vn3_type_off():
        store.vn3_type_active = False
        try:
            renpy.sound.stop(channel="vn3_type")
        except Exception:
            pass

    def vn3_type_periodic():
        if not getattr(store, "vn3_type_active", False):
            return
        if not vn3_type_allowed():
            vn3_type_off()
            return

        now = vn3_type_now()
        if now < getattr(store, "vn3_type_next", 0.0):
            return

        vn3_type_play()
        interval = getattr(store, "vn3_type_interval", 0.30)
        store.vn3_type_next = now + max(0.06, interval)

    def vn3_type_start():
        cps = float(renpy.game.preferences.text_cps)
        interval = 3.0 / cps
        interval = min(max(interval, 0.06), 0.60)
        store.vn3_type_interval = interval
        store.vn3_type_active = True
        store.vn3_type_next = vn3_type_now()
        vn3_type_periodic()

    def vn3_type_cb(event, interact=True, **kwargs):
        try:
            if event == "begin":
                vn3_type_off()
            elif event == "show":
                if interact and vn3_type_allowed():
                    vn3_type_start()
            elif event in ("slow_done", "interact_done", "end"):
                vn3_type_off()
        except Exception:
            vn3_type_off()

    if vn3_type_cb not in config.all_character_callbacks:
        config.all_character_callbacks.append(vn3_type_cb)

    if vn3_type_off not in config.fast_skipping_callbacks:
        config.fast_skipping_callbacks.append(vn3_type_off)

    if vn3_type_periodic not in config.periodic_callbacks:
        config.periodic_callbacks.append(vn3_type_periodic)
