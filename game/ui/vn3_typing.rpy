# ============================================================
#  VN3 • 打字音（20261201 售后返工）
#  · 逐字慢速显示时播极短 tick；打断/快进/瞬显/静音/语音播放中立刻停。
#  · 换音效只改 VN3_TYPE_SOUND 配置（通道/音量/tick 列表），不动逻辑。
#  · 素材仅限工程内本地 wav 或本机 CC0，不接在线模型。
# ============================================================

init offset = 1

default vn3_type_active = False
default vn3_type_next = 0.0
default vn3_type_interval = 0.30
default persistent.vn3_type_sound = True


init python:

    # ---- 作品换音效只改这张表 ----
    VN3_TYPE_SOUND = {
        "channel": "vn3_type",
        "mixer": "sfx",
        "volume": 0.22,
        "ticks": [
            "audio/ui/type_1.wav",
            "audio/ui/type_2.wav",
            "audio/ui/type_3.wav",
        ],
    }

    if not renpy.music.channel_defined(VN3_TYPE_SOUND["channel"]):
        renpy.music.register_channel(
            VN3_TYPE_SOUND["channel"], mixer=VN3_TYPE_SOUND["mixer"],
            loop=False, stop_on_mute=True)

    def vn3_type_now():
        import time
        return time.monotonic()

    def vn3_voice_playing():
        """语音通道播报中返回 True；打字音让位，不与语音叠播。"""
        try:
            return bool(renpy.music.get_playing(channel="voice"))
        except Exception:
            try:
                return bool(renpy.audio.channel("voice").get_playing())
            except Exception:
                return False

    def vn3_type_allowed():
        try:
            if renpy.is_skipping():
                return False
            if renpy.config.skipping == "fast":
                return False
        except Exception:
            return False
        if not getattr(persistent, "vn3_type_sound", True):
            return False
        if vn3_voice_playing():
            return False
        cps = renpy.game.preferences.text_cps
        if cps is None or cps <= 0:
            return False
        return True

    def vn3_type_play():
        try:
            path = renpy.random.choice(VN3_TYPE_SOUND["ticks"])
            if renpy.loadable(path):
                renpy.sound.play(path, channel=VN3_TYPE_SOUND["channel"])
                renpy.sound.set_volume(VN3_TYPE_SOUND["volume"],
                                       channel=VN3_TYPE_SOUND["channel"])
                return True
        except Exception:
            pass
        return False

    def vn3_type_off():
        store.vn3_type_active = False
        try:
            renpy.sound.stop(channel=VN3_TYPE_SOUND["channel"])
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
