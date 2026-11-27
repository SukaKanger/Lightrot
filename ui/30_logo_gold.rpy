# ============================================================
#  VN3 • 书法标题（流金大理石）
#  ------------------------------------------------------------
#  蒙版：logo_guangshi_mask.png（1524×541，原稿）
#        logo_mask_762.png（762×270，显示用，降采样避免每帧重算大图）
#  金纹：gold_flow.png（4572×541，原稿）
#        gold_flow_762.png（2286×270，3 个周期 × 762px，滚动回位无缝）
#  AlphaMask(child=金纹, mask=字形)：金只在笔画里出现。
# ============================================================

init python:
    VN3_LOGO_W = 762
    VN3_LOGO_H = 270
    VN3_LOGO_PERIOD = 762
    VN3_LOGO_MASK = "images/branding/logo_mask_762.png"
    VN3_LOGO_GOLD = "images/ui/gold_flow_762.png"

# 一层：暗金大理石，10 秒走一个周期（肉眼能看出在流）
transform vn3_gold_flow_a:
    xoffset 0
    linear 10.0 xoffset -762
    repeat

# 二层：另一相位、更慢，叠出缓慢游走的高光
transform vn3_gold_flow_b:
    xoffset -320
    linear 17.0 xoffset -1082
    repeat

image vn3_logo_gold_base = Transform(
    AlphaMask(At(VN3_LOGO_GOLD, vn3_gold_flow_a), VN3_LOGO_MASK),
    crop=(0, 0, VN3_LOGO_W, VN3_LOGO_H))

image vn3_logo_gold_sheen = Transform(
    AlphaMask(At(VN3_LOGO_GOLD, vn3_gold_flow_b), VN3_LOGO_MASK),
    crop=(0, 0, VN3_LOGO_W, VN3_LOGO_H),
    alpha=0.30,
    blend="add")

image vn3_title_logo = Fixed(
    "vn3_logo_gold_base",
    "vn3_logo_gold_sheen",
    xysize=(VN3_LOGO_W, VN3_LOGO_H))

# 呼吸：只动透明度，不动缩放，避免每帧重采样
transform vn3_title_breathe:
    alpha 0.94
    linear 7.0 alpha 1.0
    linear 7.0 alpha 0.94
    repeat
