# VN3《光蚀之处》剧情打磨记录（2026-11-25）

## 硬约束

- 24 张 CG 已定稿，全部为独立生成的一整张母图。
- 不新增第 25 张，不裁切、不调色、不黑白、不拼合、不复用。
- 48 张角色立绘不再重画。
- 本轮只改文本、结构和演出用法，没有触碰任何 CG 文件。

## 已落改动

### 1. CH22 时间桥收紧为“通知”一段

位置：`00_主稿_manuscript_full.md`，CH22 开头。

最终只保留：

> 学校发了一张通知。白纸，黑字，只有两行：关于我校学生方远意外受伤的情况说明。下面没有盖章，只有班主任的签字。

并把原来的“方远出事的第三天”改为“方远出事后第三天”。

读者视角原因：初版按 12/13、12/14、12/15 逐日列了 6 段，反而把原来的留白填死了；12/13 在 CH21 记事本里已经是方远出事当天，逐日桥接会撞日。收紧后只留制度性冷细节，不再替读者算日历。

### 2. CH15 时间锚点并入记事本动作

位置：CH15 开头。

最终写法：

> 晚自习散场，操场只剩跑道灯。灯把塑胶跑道照成一条暗红的河。
>
> 林默在记事本上划掉一格：离家的第十个月零十四天。

作用：与自检表里的“CH15＝十个月零十四天”对齐，同时把裸日期变成林默的记事本动作，不再是章节脚注。

### 3. CH23 末尾补双人余韵

位置：CH23 天台、周叙说完“画了就不会忘”之后，选项之前。

最终保留 3 段林默旁白：

- 周叙没再说母亲，也没说十三岁那年的事。
- 天台上只剩两个人，他把围巾往下压，颈侧的疤露出来，又盖回去。
- 林默没问疼不疼；问了，他也会说早不疼了。

作用：把设计文档要求的“周叙私人戏”落到已有天台双人场景里，不新增 CG、不新增立绘、不新增配音（全为林默旁白）。初版有一句“那些话白天在器材室已经说过了，像在念别人的档案”，读者视角太像作者解释，已删。

### 4. CH22 默认背景修正

`tools/vn3_scene_map.json` 中 `ch22` 默认背景由 `old_school_int_night` 改为 `activity_night`。

原因：CH22 正文开场是活动室，旧默认背景与文本不符。改动只影响舞台接线，不涉及 CG。

### 5. 设计文档与 CG-15 对齐

`docs/10_开发路线_v0.2.md` 原“硬改 #4：围巾只遮疤、删 U 盘”与已锁定的 CG-15 冲突。

现改为：围巾夹层 U 盘保留，作为周叙的关键物证；围巾同时遮颈侧烧伤疤；档案编号、照片文件名、借阅卡序列作为并行制度线索，不替代 U 盘。

### 6. FluffVN 无头编译 CLI 修复

`dart run tool/fluff_compile.dart` 曾因 core 模型层被 Flutter `dart:ui` 污染而报错，导致 `build_story.ps1` 第 2 步失败。

处理：

- 新增 `lib/core/block_model.dart`：`ParamKind` / `ParamSpec` / `BlockDef` 纯 Dart 模型。
- 新增 `lib/core/block_ui.dart`：`blockColor` 与 `def.color` 兼容扩展，只给 UI 用。
- `plugin_runtime.dart` 的 manifest 颜色由 `Color` 改为 ARGB `int`，core 不再 import Flutter。
- `blocks.dart` 保持纯 Dart，只保留注册表与插件加载。
- UI 侧 `workbench.dart`、`mobile_workbench.dart`、`script_canvas.dart` 补 `block_ui.dart` 导入。
- `plugin_runtime_test.dart` 颜色断言改为 `0xFFA07AD0`。

结果：官方 `build_story.ps1` 第 2 步恢复，整条构建链可重复运行。

## 验证

- `build_story.ps1` 全链通过：
  - 主稿导入：46 scenes / 44 storyNodes / 5,265 readableLines / 5,300 blocks。
  - 舞台接线：47 scenes / 2,461 dialog / 1,799 voice / `voice_miss=0` / `voice_nofile=0`。
  - 后处理：`game/vn3_story.rpy` 10,464 行，127 defaults。
  - 覆盖账：`residual=0`，7 endings。
  - Ren'Py lint：`lint exit=0`、`error-line=0`。构建链的 lint 调用由 `Start-Process` 改为直接 `&` 后，未再出现 `0xC0000005` 退出。
- `dart analyze lib test`：0 error（318 条 info/warning）。
- `flutter test` 全量：693 通过 / 1 失败；唯一失败是 D-09 1000 块渲染性能 6,874ms 超过 3,000ms，单独重跑通过，属并行负载下的性能抖动。
- `game/vn3_story.rpy` 中 `cg_` 引用仍为 0：24 张 CG 一张没接、一张没动，保持原生 24 张。

## 待拍板

- 24 张 CG 是否现在按“一张对应一个独立场景”的方式接进脚本；接的话需要单独的 CG 接线步骤，不能复用、不能拆图。
