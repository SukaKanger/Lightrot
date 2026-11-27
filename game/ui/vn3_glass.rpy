# ============================================================
#  VN3《光蚀之处》• 全屏霜化玻璃层（laneC · 任务1）
#  ------------------------------------------------------------
#  可复用 screen：vn3_glass_bg(strength=1.0)
#  整屏覆盖到画面四边，不再是左半屏局部 scrim：
#    1) 预生成静态磨砂纹理 images/ui/glass_blur.png（单次贴图，不在每帧重算模糊）
#    2) 全屏半透明深墨蓝黑 scrim（铺满四边，不留半屏）
#    3) 边缘 vignette
#  背板霜化：vn3_glass_frost(on) 给 master 层挂/摘单次 blur 变换，
#  与菜单外壳原有 frost 机制同一套，避免每帧重复模糊重算。
#  性能：模糊只在层切换时挂一次；静态纹理 + Solid 不做逐帧滤镜。
# ============================================================

init offset = 1

# 全屏霜化玻璃底的深墨蓝黑 scrim。旧版 HUD 恢复后该常量在精简主题里缺失，
# 这里补回唯一真值，避免 confirm / load 等菜单屏 NameError。
define VN3_BG_DEEP = "#0B1016"

# master 层单次模糊变换（背板场景/立绘整体霜化）
transform vn3_glass_blur_transform:
    blur 12

init python:

    def vn3_glass_frost(on):
        """给 master 层挂（on=True）/ 摘（on=False）背板霜化模糊。"""
        if on:
            renpy.show_layer_at([vn3_glass_blur_transform], layer="master")
        else:
            renpy.show_layer_at([], layer="master")


# 全屏玻璃底：供主菜单外壳、各菜单屏、确认框、通知条统一压在这层之上。
# strength 0.0~1.0：scrim / 纹理 / 暗角整体强度系数。
screen vn3_glass_bg(strength=1.0):

    # 1) 预生成静态磨砂纹理（冷调细颗粒 + 中央柔光），整屏 fill
    add Transform("images/ui/glass_blur.png",
                  xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha (0.18 * strength)

    # 2) 全屏深墨蓝黑 scrim：四边铺满，不再只盖左半屏
    add Solid(VN3_BG_DEEP) xysize (FV_VIEW_W, FV_VIEW_H) alpha (0.55 * strength)

    # 3) 边缘 vignette，压住四角亮度
    add Transform("images/ui/vignette.png",
                  xysize=(FV_VIEW_W, FV_VIEW_H), fit="fill") alpha (0.38 * strength)

    # 4) 离线烘焙细颗粒砖（静态平铺，不做实时噪点/模糊）
    add Tile("gui/vn3_ui_20261127/grain_tile.png",
             xysize=(FV_VIEW_W, FV_VIEW_H)) alpha (0.10 * strength)
