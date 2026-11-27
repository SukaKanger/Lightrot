# ============================================================
#  VN3《光蚀之处》· 背景运镜（D3）
#  ------------------------------------------------------------
#  边界：
#   - 本文件只定义【背景】运镜；CG 运镜参数（cg_push_slow /
#     cg_push_deep / cg_pan_h / cg_pan_h_l / cg_pan_diag /
#     cg_pan_diag_l）在 game/vn3_cg.rpy，冻结不动。
#   - 仅情绪场景（紧张 / 离别 / 独处 / 揭示）通过 scene 行 `at` 挂载；
#     日常场景保持静态，不全片动。
#   - 镜头在背景 cover 余量内运动，不裁穿安全区。
# ============================================================

## ① 慢推 Ken Burns：1.00 → 1.04，12 秒，缓入缓出（ease = easeInOutQuad 类）
transform bg_push_slow:
    zoom 1.00
    ease 12.0 zoom 1.04

## ② 横移：水平 ±30px（合计 60px），14 秒，缓入缓出
transform bg_pan_h:
    xoffset -30
    ease 14.0 xoffset 30
