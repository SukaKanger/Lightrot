# 光蚀之处 · 发版已知问题（cand_20261127_v5 · 20:9 安卓优先）

> 口径：只记玩家可感知或有证据的遗留项；不含测试脚手架内部问题。
> 生成时间：2026-11-27 晚。判定依据均为本机实测日志/截图，路径见每条"证据"。

## 一、已修复（本版生效，需真机复验）

| 项 | 症状 | 处理 |
|---|---|---|
| **Fade() 参数非法（发版级）** | Ren'Py 的 `Fade(out, hold, in, color)` 前三个参数**必填无默认**。全片 39 处写成 `Fade(0.5)` / `Fade(0.4,"#000000")`，**任何转场走到即 TypeError 崩**（坏结局/隐藏结局/周叙线在首帧即崩是它的首批暴露） | 全部改为三参写法：`Fade(x, 0.0, x, "#000000")`；双段黑场为 `hide` 出 0.4 入 0.001、`scene` 出 0.3 入 0.3。备份 `qa\backups\text_20261127\vn3_story.rpy.pre-fadefix_20261127_1615` |
| 四处空 if/else 分支（工程无法启动） | 文本合并后 4 个空分支导致 parse 失败，全员无法启动 | 从 `vn3_story.rpy.pre-D1full_20261127_143037` 定点还原分支体；损坏件留档 `.broken_20261127_145800` |
| 主菜单/加载页/主题引用失效 jpg | 背景换 png 后 8 处 ui 仍指已删 jpg，开屏即炸 | 5 个 ui 文件 jpg→png 机械替换，备份 `qa\backups\ui_jpgfix_20261127\` |
| 出包签名前置件缺失 | 工程无 `android.json` / `android.keystore`，rapt 把签名硬编码为 `alias=android / storepass=android`，非交互构建必死在签名段 | 新建 `android.json`（package `com.guangshi.vn3`）与 `android.keystore`（备份 `C:\Users\Administrator\.keys\android-default.keystore`） |

## 二、已知问题（不影响启动，玩家可见）

1. **打字音逐字覆盖率约 76%**：`config.periodic_callbacks` 20Hz 网格 + 帧钩子口径下，高频字跑不满逐字 1 声。证据 `qa\uitest\20261127_p0\typing\`。
2. **设置页导航列在 20:9 下有溢出（A2）**：极窄长屏下面板底部一项贴边。
3. **53 张背景为脚本填充版**：其中 46 张是两侧条带填充（含 28 张高风险场景）、6 张为裁边待超分，非扩散重绘版。清单 `qa\filter_20261126\HANDOVER_scripted_fill_20261127.md`。**待用户用自己导出的 PSD 对照后决定是否整批替换**。
4. **5 条新文本未配语音**：这 5 条只有文字，无音轨（其余 1786 条语音齐备）。
5. **D1 段落合并未达标**：目标 4,444 块，实际合并粒度更细（中位段落 17 字），阅读节奏偏碎。
6. **立绘 hide 别名残影未修**：`vn3_hide("linmo")` 未按实际 image name 清 `vn3_linmo`，部分切角色场景可能留一帧残影。**本版未改动、未验证**。
7. **舞台 F1/F2 未定性**：表情换图生效性、说话者切换重绘幅度两项，量化数据在 `qa\uitest\20261127_p0\stage\`，结论未收敛。
8. **CG 6 条码率 >9Mbps**（cg02 9.23 / cg07 9.16 / cg12 9.30 / cg15 10.13 / cg18 10.41 / cg21 9.55），未到 15Mbps 红线，**本版未转 VP9**；仅在真机实测不播时才转，且先转 1 条验证。
9. **Android small 变体缺素材**：`screens.rpy:1592-1623` 的 phone bar / scrollbar / slider 三件套未备图；PC 不触发，安卓走 small 变体时可能出默认灰条。
10. **须知屏 3 个退出按钮直调 `vn3_quit_game`**（`ui\vn3_notice.rpy:220/238/255`），绕过退出确认框。首启与须知回顾可达。**属免责设计还是缺陷，待用户拍板**。
11. **`screens.rpy:332` 默认 navigation 退出按钮直退不弹确认**：项目菜单屏已全换 `vn3_game_menu`，静态未找到触达点，保留观察。
12. **签名口径**：本包用 `android.keystore`（alias `android`）签名，与 `C:\Users\Administrator\.keys\guangshi-release.jks` **不是同一把**。若后续正式分发改用后者，已装机用户需卸载重装（签名不同不可覆盖升级）。

## 三、纪律（后续接手必读）

- 判断工程能否启动：只认 `& qa\p0_logs\qa_run.ps1 -Mode test -Tag <slug>` 日志里的 `[rpytest] Status: PASSED`；**「lint 0 字节 + exit=0」永久不可作为通过证据**（GUI 进程在控制台重定向下会静默退出）。
- 出包只许**单实例**：`android_build_v5.ps1` 开头会清 `D:\renpy-8.5.2-sdk\tmp\VN3_光蚀之处`，两个实例并发会互相删临时目录，症状是"构建目录写到一半就报 `build_info.json`/资源目录缺失"。
- `0xC0000005` = 并发启动抢 GL 上下文，重试 1–2 次或 `$env:RENPY_RENDERER='sw'`，不是 bug。
- 出包前 `game\zzqa_*.rpy` 必须为 0（脚手架归置在 `qa\build_excluded_20261127\game\`）。