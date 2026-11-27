# VN3 设置页毛玻璃统一 · 20261125

## 问题

设置页有两套观感：

- `vn3_set_frame` 用的是 `images/ui/skin096/card_glass.png`。这张是奶油色、近乎实心的羊皮纸纹理，盖在深色菜单上就是“实体纸卡”。
- 左下返回键、音量提示等用 `panel_glass.png` 深色半透明玻璃。
- `game_menu` 从游戏内打开时只压了 `Solid("#0B0806A6")`，没有真正模糊背后的场景，所以“毛玻璃”只有半透明，没有磨砂。

## 改动

- `game/ui/vn3_settings_skin.rpy`
  - `vn3_set_frame` 改为 `panel_glass.png`，设置分区、底栏、档案头统一深色磨砂玻璃。
  - `vn3_paper_text` / `vn3_paper_small` / `vn3_set_btn_text` 改浅色，保证深底上的对比度。
- `game/ui/vn3_preferences.rpy`
  - 分区标题改沙金浅色，说明文字统一 `#C9B68F`。
  - 通栏底栏从 `vn3_slice_paper`（奶油纸）改为 `vn3_set_frame`（深色玻璃）。
- `game/ui/vn3_shell.rpy`
  - 新增 `transform vn3_menu_blur: blur 16` 与 `vn3_menu_frost(on)`。
  - `game_menu` 进/出菜单时对 `master` 层挂/摘模糊；主菜单底图 `add Transform(..., blur=16)`。
  - 这样设置页卡片后面是真正模糊过的场景，而不是清晰场景上盖一张半透明纸。

## 验证

- `renpy.exe L:\AI\FurryVN\VN3_光蚀之处 lint`：exit 0。
- `renpy.exe ... test vn3cap`：PASSED，主菜单设置页截图 `docs/screens/accept_20261122/03_设置页.png`。
- 临时 testcase 从游戏内打开设置：PASSED，截图 `docs/screens/accept_20261122/03b_设置页_游戏内.png`；临时 testcase 已删除。
- 备份：`qa/backups/ui_glass_20261125/`（三份 rpy + 三张玻璃素材 + 改动前 03 设置页截图）。

## 保留

`vn3_slice_paper`（`card_glass.png`）仍用于 CG 画廊已解锁卡、免责声明等“纸质档案”场景，不跟着设置页改成深色玻璃；设置页不再使用它。
