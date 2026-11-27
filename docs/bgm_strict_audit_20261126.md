# VN3《光蚀之处》BGM 严格筛选审计（2026-11-26）

## 0. 结论

- **当前 16 首不能全部保留。** 按硬门槛只过 5 首：`memory / warm / ending_true / ending_hidden / coda`；`rain` 为有条件保留；其余 10 首淘汰。
- **现有候选池也不足以硬凑 16 首。** 外部候选里硬过 5 首（`Peaceful Town / Exploration Theme / Lonely Echoes / At the End of Hope / Heavy Rain`），另有 3 首条件过（`Infiltration / Calm and Simple Title / Mysterious Ambience`）。
- **严格结论：应做 12～15 首，不要为 16 首塞不合格曲。** 目前真实缺口是 `urgent`（追逐/紧迫）和 `reveal`（对峙/揭露）；这两层没有一首同时过许可、时长、频谱和语义四道门。
- 下列“通过”只代表客观筛选通过；**最终仍需 3 场景替换试听**：CH1 车站、CH26 玻璃隔间、TRUE 结局。

## 1. 硬门槛

1. **许可**：CC0 或条目明确给出 CC0 选项；不接受仅 CC-BY / CC-BY-SA / NC / ND。
2. **时长**：日常/调查/夜间/结局 ≥ 60 秒；标题/悬疑/紧迫允许 45～60 秒，但必须有可用 loop 版本。
3. **频谱**：低频 <120 Hz 占比 <0.25；高频 >6 kHz 占比 <0.25；峰值/ RMS（crest）<9；瞬态密度 ≤1.5 次/秒。
4. **语义**：曲名/作者描述不能和场景直接冲突。`Medieval / Park / Starfield Romance / Town` 这类字面错位直接淘汰。
5. **作者集中度**：同一作者不超过 2 首，避免整张 OST 一个底色。
6. **循环**：优先 loop 版本；无 loop 版本必须能做 1.5 秒等功率交叉淡化，且首尾不能有突变/静音断层。
7. **试听**：同一首在 CH1 车站、CH26 对峙、TRUE 结局三段各放 30 秒；任一段出戏即淘汰。

## 2. 当前 16 首逐首判定

| key | 曲目 | 时长 | 判定 | 原因 |
|---|---|---:|---|---|
| campus | Sunset Plains | 329.7s | 淘汰 | 田园木吉他，语义与“现代校园/车站”冲突 |
| day | Day in the Park | 72.1s | 淘汰 | 字面公园，过于轻快；不是校园日常 |
| investigate | JRPG Piano | 24.9s | 淘汰 | 时长不足 60s，循环重复感重 |
| night | Starfield Romance | 219.0s | 淘汰 | 太空浪漫，和夜间校园/车站无关 |
| reveal | Yoiyami Core Theme | 235.0s | 淘汰 | 低频占比 0.307，偏重；且是 ambient，不是对峙 |
| memory | Forget Me Not | 124.1s | 通过 | F 大调钢琴，怀旧克制；频谱干净 |
| warm | First Light Particles | 131.7s | 通过 | 柔钢琴 + 晨雾 pad，人物羁绊适配 |
| lonely | Minor Piano + Strings | 23.5s | 淘汰 | 时长不足 60s |
| suspense | Emotional piano loop | 27.8s | 淘汰 | 时长不足 60s |
| urgent | Loop Town | 118.5s | 淘汰 | 高频 0.264 偏亮；城镇循环，没有追逐感 |
| ending_true | The Budding of Consciousness | 224.0s | 通过 | 极简钢琴 + 水光 pad，收束成立 |
| ending_bad | Emotional Deluge | 40.5s | 淘汰 | 时长不足 60s |
| ending_hidden | Emotional Piano | 76.8s | 通过 | 慢速独奏，留白足够 |
| title | Medieval: The Old Tower Inn | 50.0s | 淘汰 | 中世纪酒馆，语义冲突；时长不足 |
| rain | Waking States | 183.6s | 有条件 | 频谱干净，但不是雨声；可作夜间环境，不建议占 rain 槽 |
| coda | Sunrise Over Water | 110.7s | 通过 | 键盘 + 氛围，晨光收束 |

**当前保留：5 首硬过 + 1 首条件。**

## 3. 外部候选池严格筛选

| 候选 | 时长 | 频谱（低频/高频/crest/瞬态） | 判定 | 用途 |
|---|---:|---|---|---|
| Peaceful Town | 116.4s | 0.084 / 0.028 / 8.6 / 0.52 | 通过 | 校园/白天日常，替代 campus + day |
| Exploration Theme | 134.4s | 0.110 / 0.002 / 8.2 / 0.84 | 通过 | 夜间/调查，现代 synth+piano；需做循环处理 |
| Lonely Echoes | 76.8s | 0.157 / 0.002 / 6.2 / 0.52 | 通过 | 孤独/低潮，替代 lonely |
| At the End of Hope | 183.0s | 0.158 / 0.182 / 6.0 / 1.41 | 通过 | BAD 结局，电子钢琴遗憾感 |
| Heavy Rain | 134.5s | 0.144 / 0.239 / 4.9 / 1.21 | 通过 | 雨/环境，替代 rain |
| Infiltration | 190.3s | 0.129 / 0.279 / 5.7 / 0.71 | 条件 | 对峙/紧迫；高频偏高，必须试听 |
| Calm and Simple Title Music | 57.6s | 0.037 / 0.036 / 4.5 / 1.75 | 条件 | 标题；时长差 2.4 秒，瞬态偏密 |
| Mysterious Ambience | 42.9s | 0.153 / 0.010 / 5.8 / 0.72 | 条件 | 悬疑；短循环，必须确认接缝 |
| Action Theme Song | 48.9s | 0.272 / 0.130 / 6.6 / 1.25 | 淘汰 | 时长不足；低频偏重 |
| Artifact Room | 38.4s | 0.009 / 0.011 / 6.0 / 0.60 | 淘汰 | 时长不足 60s |
| Remembrance Loop | 18.7s | 0.087 / 0.219 / 5.1 / 0.96 | 淘汰 | 时长严重不足 |
| The Old Tower Inn | 50.0s | 0.076 / 0.190 / 7.6 / 1.08 | 淘汰 | 语义冲突 + 时长不足 |

## 4. 建议的严格曲目表（15 个 key，14 首唯一曲）

| key | 曲目 | 状态 |
|---|---|---|
| campus / day | Peaceful Town | 通过，日常层共用 |
| investigate | Exploration Theme | 通过 |
| night | Waking States | 条件保留，夜间环境 |
| suspense | Mysterious Ambience | 条件，42.9s 短循环 |
| reveal | Infiltration | 条件，需试听高频 |
| urgent | Infiltration | 条件，与 reveal 共用紧张层；当前无第二首合格曲 |
| memory | Forget Me Not | 通过 |
| warm | First Light Particles | 通过 |
| lonely | Lonely Echoes | 通过 |
| ending_true | The Budding of Consciousness | 通过 |
| ending_bad | At the End of Hope | 通过 |
| ending_hidden | Emotional Piano | 通过 |
| title | Calm and Simple Title Music | 条件，57.6s |
| rain | Heavy Rain | 通过 |
| coda | Sunrise Over Water | 通过 |

> `urgent` 和 `reveal` 目前共用 `Infiltration`，不符合“关键节点不共用”的严格标准。若必须 16 首，需要再找一首真正的紧迫曲和一首对峙曲；否则建议压到 13～14 首，不硬凑。

## 5. 下一步

1. 先试听 `Infiltration / Mysterious Ambience / Calm and Simple Title Music` 三首条件曲，决定是否保留。
2. 补找 1 首 `urgent`、1 首 `reveal`，要求 ≥60s、CC0、无 horror drone、无 chiptune、无突然 stinger。
3. 全部通过后，再改 `tools/bgm_map_vn3.json` 与 `docs/audio_license_ledger.md`；未试听前不接线。
4. 旧 16 首先不删，标记为 `pending_strict_replace`，避免回滚困难。
