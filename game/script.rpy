# ============================================================
#  VN3《光蚀之处》• 流程入口
#  ------------------------------------------------------------
#  启动序列：制作方白卡 → FluffVN 引擎白卡 → 主菜单。
#  前 0.8s 硬隔离不可跳过，之后任意点击可跳过剩余阶段。
#  首启须知：未读过 / 勾选了每次再弹 时，开局强制阅览，读到底才能开始。
# ============================================================

init python:

    # 关闭 Ren'Py 自带的 self-voicing（系统 TTS 自动朗读），
    # 并移除 v 键快捷键，避免误触后又开始朗读。
    config.keymap["self_voicing"] = []

    def finish_notice(dont_show):
        """首启须知读完后的落点：记录已读；勾选不再弹出则持久化。"""
        persistent.notice_ack = True
        persistent.notice_hide = bool(dont_show)


default persistent.vn3_window_migrated_v4 = False


# ---------- 启动序列 ----------

label before_main_menu:

    # 玩家须知只在真正开始游戏时弹出，不再拦住启动/主菜单。
    return


label splashscreen:

    python:
        import os as _zz_os
        if _zz_os.environ.get("CLONE_QA") == "1":
            renpy.jump("zz_qa_boot")

    $ preferences.self_voicing = False
    if not persistent.vn3_window_migrated_v4:
        $ preferences.fullscreen = False
        $ preferences.maximized = False
        $ preferences.physical_size = (1920, 1080)
        $ persistent.vn3_window_migrated_v4 = True

    # S1 制作方白卡：前 0.8s 不可跳过，之后点击可跳过
    show screen prod_card
    with None
    $ renpy.pause(0.8, hard=True)
    $ renpy.pause(0.8)
    hide screen prod_card

    # S2 FluffVN 引擎白卡：同样先 0.8s 硬隔离
    show screen fv_splash
    with Dissolve(0.85)
    $ renpy.pause(0.8, hard=True)
    $ renpy.pause(1.0)
    hide screen fv_splash
    with Dissolve(0.65)

    # S3 加载屏过渡：假读条也要走满，别 0% 直接跳主菜单
    $ vn3_load_pct = 0
    show screen vn3_loading
    $ renpy.pause(0.25, hard=True)
    $ renpy.pause(1.45)
    $ vn3_load_pct = 100
    $ renpy.pause(0.2)
    hide screen vn3_loading

    return


# ---------- 正文入口 ----------

label start:

    # 玩家须知放在“开始游戏”之后：进主菜单不弹，点开始/推门时才读。
    # 已读且勾选“不再弹出”的玩家直接进入正文。
    if not persistent.notice_ack or not persistent.notice_hide:
        call screen first_run_notice(mode="boot")

    $ vn3_apply_player_name()

    scene black with Fade(0.5, 0.0, 0.5)

    # 正文入口：跳进 CH1（别名 label ch1 见 vn3_story.rpy）
    jump ch1

    return
