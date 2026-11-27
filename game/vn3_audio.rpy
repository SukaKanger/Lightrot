# ============================================================
#  VN3《光蚀之处》• 音效 / BGM 槽预编译
#  使用方式：play audio.sfx_<slot> / play audio.bgm_<slot>
#  正式音频同路径覆盖即可。
# ============================================================

init offset = 1

# 当前 BGM 槽位跟随存档；读档后由 after_load 重放，避免读档进游戏后音乐通道是空的。
default vn3_bgm_key = None
default vn3_last_bgm_error = None

define audio.sfx_door_open = "audio/sfx/door_open.wav"
define audio.sfx_door_slam = "audio/sfx/door_slam.wav"
define audio.sfx_lock_turn = "audio/sfx/lock_turn.wav"
define audio.sfx_footsteps = "audio/sfx/footsteps.wav"
define audio.sfx_paper_rustle = "audio/sfx/paper_rustle.wav"
define audio.sfx_phone_vibrate = "audio/sfx/phone_vibrate.wav"
define audio.sfx_recording_noise = "audio/sfx/recording_noise.wav"
define audio.sfx_impact = "audio/sfx/impact.wav"
define audio.sfx_glass_crack = "audio/sfx/glass_crack.wav"
define audio.sfx_wind = "audio/sfx/wind.wav"
define audio.sfx_rain = "audio/sfx/rain.wav"
define audio.sfx_heartbeat = "audio/sfx/heartbeat.wav"
define audio.sfx_chair_scrape = "audio/sfx/chair_scrape.wav"
define audio.sfx_keys_jingle = "audio/sfx/keys_jingle.wav"
define audio.sfx_alarm = "audio/sfx/alarm.wav"
define audio.sfx_breath = "audio/sfx/breath.wav"

# 2026-11-26：VN3 正式 BGM 槽，16 首全部为 CC0 / 公有领域曲目。
# 曲目表与章节映射见 tools/bgm_map_vn3.json；来源、许可原文与哈希台账见 docs/audio_license_ledger.md。
define audio.bgm_campus        = "audio/bgm/campus.ogg"
define audio.bgm_day           = "audio/bgm/day.ogg"
define audio.bgm_investigate   = "audio/bgm/investigate.mp3"
define audio.bgm_night         = "audio/bgm/night.mp3"
define audio.bgm_reveal        = "audio/bgm/reveal.ogg"
define audio.bgm_memory         = "audio/bgm/memory.ogg"
define audio.bgm_warm          = "audio/bgm/warm.ogg"
define audio.bgm_lonely        = "audio/bgm/lonely.ogg"
define audio.bgm_suspense      = "audio/bgm/suspense.ogg"
define audio.bgm_urgent        = "audio/bgm/urgent.ogg"
define audio.bgm_ending_true   = "audio/bgm/ending_true.ogg"
define audio.bgm_ending_bad    = "audio/bgm/ending_bad.ogg"
define audio.bgm_ending_hidden = "audio/bgm/ending_hidden.ogg"
define audio.bgm_title         = "audio/bgm/title.mp3"
define audio.bgm_rain          = "audio/bgm/rain.mp3"
define audio.bgm_coda          = "audio/bgm/coda.ogg"


init python:

    # 场景 → 曲目。相同场景沿用同一首；章节切换才换曲，避免整部游戏一首循环。
    VN3_BGM = {
        "campus":        "audio/bgm/campus.ogg",
        "day":           "audio/bgm/day.ogg",
        "investigate":   "audio/bgm/investigate.mp3",
        "night":         "audio/bgm/night.mp3",
        "reveal":        "audio/bgm/reveal.ogg",
        "memory":        "audio/bgm/memory.ogg",
        "warm":          "audio/bgm/warm.ogg",
        "lonely":        "audio/bgm/lonely.ogg",
        "suspense":      "audio/bgm/suspense.ogg",
        "urgent":        "audio/bgm/urgent.ogg",
        "ending_true":   "audio/bgm/ending_true.ogg",
        "ending_bad":    "audio/bgm/ending_bad.ogg",
        "ending_hidden": "audio/bgm/ending_hidden.ogg",
        "title":         "audio/bgm/title.mp3",
        "rain":          "audio/bgm/rain.mp3",
        "coda":          "audio/bgm/coda.ogg",
    }

    def vn3_bgm(key, fade=1.8):
        """切 BGM：同一首不重开；缺文件静默跳过；交叉淡入淡出。"""
        path = VN3_BGM.get(key, key)
        if not path:
            return False
        try:
            if not renpy.loadable(path):
                alt = path[:-4] + (".mp3" if path.lower().endswith(".ogg") else ".ogg")
                if renpy.loadable(alt):
                    path = alt
                else:
                    return False
            store.vn3_bgm_key = key
            cur = renpy.music.get_playing(channel="music")
            if cur:
                norm = str(cur).replace("\\", "/")
                if norm == path or norm.endswith("/" + path) or norm.endswith(path):
                    return True
            renpy.music.play(path, channel="music", loop=True,
                             fadein=fade, fadeout=fade)
            return True
        except Exception as e:
            store.vn3_last_bgm_error = "%r (%r)" % (path, e)
            return False

    def vn3_bgm_resume():
        """读档后恢复当前章节 BGM；没有记录（老存档 / 主菜单）则不动。"""
        key = getattr(store, "vn3_bgm_key", None)
        if key:
            return vn3_bgm(key, fade=0.0)
        return False

    def vn3_bgm_stop(fade=1.5):
        """静默 BGM 通道：当前在播才淡出停止；无在播曲目时静默跳过。
        供结局场景尾部收尾使用，不参与同曲幂等判断。"""
        try:
            if renpy.music.get_playing(channel="music"):
                renpy.music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    # 读档时 Ren'Py 不保证 music 通道恢复到存档时的曲目；按存档里的 vn3_bgm_key 重放。
    $ vn3_bgm_resume()
    return
