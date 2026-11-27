# VN3《光蚀之处》BGM 许可账（Audio License Ledger）

- 工程：`L:\AI\FurryVN\VN3_光蚀之处`（Ren'Py 8.5.3）
- 建账日期：2026-11-26（16 首扩档重写版）
- 范围：VN3 正式 BGM 16 首；旧两批曲目（VN2 对位旧 7 首 + 第一轮暖调替换 7 首）均已退出工程并隔离记账。
- 许可准入：仅收录 **Kenney 或明确标注 CC0** 的曲目；不接受 CC-BY、CC-BY-SA、NC、ND、Pixabay 及任何需署名或带使用限制的来源。未使用 `L:\AI\music1` 的 Eric Matyas（soundimage.org）曲目。
- 声学准入（本轮用户判定标准）：暖调、舒缓、可循环、长听不烦；**不要**恐怖 drone、突然 stinger、压抑低频、刺耳高频、鼓点突进。悬疑只靠节奏与信息密度。
- 原始下载文件与页面快照：`assets\audio_src\<条目slug>\`；终稿文件：`game\audio\bgm\`；机器映射表：`tools\bgm_map_vn3.json`。

## 一、16 首终稿对照（一表十六行）

| 曲目 key | 场景 / 情绪层 | 终稿文件 | 曲名 | 作者（账号 slug） | 来源 URL | 许可证 | 时长 | 格式 / 规格 | SHA256 | 听感标签 |
|---|---|---|---|---|---|---|---|---|---|---|
| `campus` | 校园 / 车站日常 | `campus.ogg` | Sunset Plains | Yoiyami（`yoiyami`） | https://opengameart.org/content/sunset-plains | CC0 1.0 | 329.680 s | Ogg Vorbis，48000 Hz，立体声，~160 kbps vbr | `8BD89F177FB19AB553B5302903D5AE42F43C3215C829A10AFAC1C252406A7A8A` | 木吉他 / 软 pad / 开阔田园，暖而松弛 |
| `day` | 白天日常 / 教室活动 | `day.ogg` | Day in the Park | SterlingRay（`sterlingray`） | https://opengameart.org/content/day-in-the-park | CC0 1.0 | 72.100 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `2D2F0210D9C4A75C2F4A0246AC1B5E94FE1A8A4744DB3AA059CD9156E3F77F5D` | 键盘轻快，公园日常，节奏平稳 |
| `investigate` | 调查 / 线索 | `investigate.mp3` | JRPG Piano | Joth（`joth`） | https://opengameart.org/content/jrpg-piano | CC0 1.0 | 24.896 s | MP3，44100 Hz，立体声，192 kbps | `E1A511FAA171F1C7B12F223F7195BA4B98078669702CFEF1C4066D5D8BB7BBD9` | 软钢琴短句，克制内省，无打击乐 |
| `night` | 夜间 | `night.mp3` | Starfield Romance | Yoiyami（`yoiyami`） | https://opengameart.org/content/starfield-romance-%E2%80%93-cc0-ambient-emotional-space-theme-yoiyami-blue-series-%E2%80%93-no3 | CC0 1.0 | 218.960 s | MP3，48000 Hz，立体声，192 kbps | `BE2F10772C88B7E36890530D2981228ED2B431E1DA56331DB4F906554F6AF7B5` | 钢琴 + 空气 pad，夜间温柔怀旧 |
| `reveal` | 对峙 / 揭露 | `reveal.ogg` | Yoiyami Core Theme | Yoiyami（`yoiyami`） | https://opengameart.org/content/yoiyami-core-theme-%E2%80%93-deep-blue-ambient-piano | CC0 1.0 | 234.960 s | Ogg Vorbis，48000 Hz，立体声，~160 kbps vbr | `36A551E53D1F501C6286247ED75EB5661D7DAD3E6A61A5C4B1B99DC33F59FE15` | 钢琴主导 + 暖贝斯 + 吉他回声，冷静流动 |
| `memory` | 回忆 / 往事 | `memory.ogg` | Forget Me Not | Kistol（`kistol`） | https://opengameart.org/content/forget-me-not | CC0 1.0 | 124.100 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `FB8F5EFCE26B20A1D78841B8B435FEAB1144D7F56C6C28D9A6C5F145E3826CE0` | F 大调柔板钢琴，怀旧不哀恸 |
| `warm` | 温情 / 人物羁绊 | `warm.ogg` | First Light Particles | Yoiyami（`yoiyami`） | https://opengameart.org/content/first-light-particles-%E2%80%93-cc0-atmospheric-pianoambient-track | CC0 1.0 | 131.720 s | Ogg Vorbis，48000 Hz，立体声，~160 kbps vbr | `2D0A994F5DDB63B1B75FD2C7BFF73DAAD41476C72ABE1069B92DDA8305A1D62E` | 柔闪钢琴 + 晨雾 pad，宁静内省 |
| `lonely` | 孤独 / 低潮 | `lonely.ogg` | Minor Piano + Strings Loop | hornpipe2（`hornpipe2`） | https://opengameart.org/content/minor-piano-strings-loop | CC0 1.0 | 23.501 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `C46BCD718D8FC0BD73F0BE553FEFB8D0FDF28A4A20E3680F52EBA8BFFB10D8FE` | 小调钢琴 + 垫弦，低落但不恐怖 |
| `suspense` | 悬疑（低强度） | `suspense.ogg` | Emotional piano loop | extenz（`extenz`） | https://opengameart.org/content/emotional-piano-loop | CC0 1.0 | 27.835 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `FA674AF5AD2179EE303441DFB7C3AD8CCE4EF466B2B3B23481E458D7F886808C` | 稀疏钢琴循环，留白制造密度，无 drone 突刺 |
| `urgent` | 追逐 / 紧迫（非恐怖） | `urgent.ogg` | Loop Town | Fupi（`fupi`） | https://opengameart.org/content/loop-town | CC0 1.0 | 118.470 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `FDAECE56FF776D5ED362648622606D669397FF0DFC0A38F4186DBAA30DE6D01C` | 行进速度感，中段有平缓呼吸；无重鼓爆发、无刺耳高频 |
| `ending_true` | TRUE 结局 | `ending_true.ogg` | The Budding of Consciousness | Yoiyami（`yoiyami`） | https://opengameart.org/content/the-budding-of-consciousness-%E2%80%93-cc0-ambient-minimalist-theme-yoiyami-blue-series-%E2%80%93-no4 | CC0 1.0 | 223.960 s | Ogg Vorbis，48000 Hz，立体声，~160 kbps vbr | `803CF289B781C2236FF012C0F3A7610A25567EA8107CE9E2F5FD8953CCFA4E8C` | 极简钢琴 + 水光 pad，脆弱安静的舒展 |
| `ending_bad` | BAD 结局 | `ending_bad.ogg` | Emotional Deluge | Joth（`snabisch` / 账号 `joth`） | https://opengameart.org/content/emotional-deluge | CC0 1.0 | 40.490 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `45B7A7CD64573B6006BDDAFDA07CD8FBA7BC617A6776A1BA0EA2041014581D14` | 短情绪循环，低沉柔和，落在遗憾而非惊悚 |
| `ending_hidden` | HIDDEN 结局 | `ending_hidden.ogg` | Emotional Piano | Centurion_of_war（`centurionofwar`） | https://opengameart.org/content/emotional-piano-0 | CC0 1.0 | 76.800 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `D58927099B019AB8A648A388EF7DF025925FB007986B89DFA656D7CC58DE4705` | 慢速独奏钢琴，轻而克制，留有余韵 |
| `title` | 主菜单 / 标题 | `title.mp3` | Medieval: The Old Tower Inn | RandomMind（`randommind`） | https://opengameart.org/content/medieval-the-old-tower-inn | CC0 1.0 | 49.951 s | MP3，44100 Hz，立体声，192 kbps | `813AE6AAF40B4E64B799A0AEB8DC8DFC2C3DC5B4316FB8384DEE53929BAEF4B5` | 大调正向民谣 loop，轻快平和 |
| `rain` | 雨 / 环境氛围 | `rain.mp3` | Waking States | Tsorthan Grove（`tsorthan-grove`） | https://opengameart.org/content/waking-states | CC0 1.0 | 153.600 s | MP3，48000 Hz，立体声，192 kbps | `FCFF9EBE688D912C3D73EDD38C5B7D737834A0A9FBA41D3DA3E384E3BACAB6EE` | 梦幻 ambient 循环，铺底透气 |
| `coda` | 尾声 / 收束 | `coda.ogg` | Sunrise Over Water | SterlingRay（`sterlingray`） | https://opengameart.org/content/sunrise-over-water | CC0 1.0 | 110.656 s | Ogg Vorbis，44100 Hz，立体声，~160 kbps vbr | `2B6CBB6FC7EF5270F3D779E72D41A4D3A4EC344DA5B71C05441DE725296E34B4` | 键盘 + 氛围铺底，水面晨光般平缓 |

> 终稿落位：`game\audio\bgm\`（上表 16 个文件名）。
> 编码：mp3 走 libmp3lame 192 kbps；ogg 走 libvorbis q5；循环边界做了 1.5 s 等功率交叉淡化（tail→head），写入终稿文件。

## 二、许可证原文与取证

### 2.1 许可证类型
16 首曲目在 OpenGameArt 条目页的 **License(s)** 许可块中均只挂接单一许可：

- 许可名称：`CC0`
- 许可链接：`http://creativecommons.org/publicdomain/zero/1.0/`
- 许可性质：CC0 1.0 Universal（CC0 1.0 公有领域贡献声明），作者已放弃著作权，可商用、可修改、可再分发，无需署名。

### 2.2 逐条目快照证据
每条目页面 HTML 快照保存于 `assets\audio_src\<slug>\<slug>.html`；源文件同目录留存。

| 条目 slug | 曲目 | 快照 / 源文件目录 |
|---|---|---|
| sunset-plains | Sunset Plains | `assets\audio_src\sunset-plains\` |
| day-in-the-park | Day in the Park | `assets\audio_src\day-in-the-park\` |
| jrpg-piano | JRPG Piano | `assets\audio_src\jrpg-piano\` |
| starfield-romance | Starfield Romance | `assets\audio_src\starfield-romance\` |
| yoiyami-core-theme | Yoiyami Core Theme | `assets\audio_src\yoiyami-core-theme\` |
| forget-me-not | Forget Me Not | `assets\audio_src\forget-me-not\` |
| first-light-particles | First Light Particles | `assets\audio_src\first-light-particles\` |
| minor-piano-strings-loop | Minor Piano + Strings Loop | `assets\audio_src\minor-piano-strings-loop\` |
| emotional-piano-loop | Emotional piano loop | `assets\audio_src\emotional-piano-loop\` |
| loop-town | Loop Town | `assets\audio_src\loop-town\` |
| budding-consciousness | The Budding of Consciousness | `assets\audio_src\budding-consciousness\` |
| emotional-deluge | Emotional Deluge | `assets\audio_src\emotional-deluge\` |
| emotional-piano-0 | Emotional Piano | `assets\audio_src\emotional-piano-0\` |
| old-tower-inn | The Old Tower Inn | `assets\audio_src\old-tower-inn\` |
| waking-states | Waking States | `assets\audio_src\waking-states\` |
| sunrise-over-water | Sunrise Over Water | `assets\audio_src\sunrise-over-water\` |

## 三、重合率结论（硬校验）

- 新 16 首 MD5 两两比对：**无重复（16/16 唯一）**；SHA256 两两比对：**无重复（16/16 唯一）**。
- 新 16 首与 VN2 工程目录 `L:\AI\FurryVN\20261117_uidemo\game\audio\bgm`（`common.mp3 / ending.mp3 / route_bai.mp3 / route_lan.mp3 / route_qing.mp3 / route_zhou.mp3 / station.mp3`）：MD5 交集 **0**，SHA256 交集 **0**。
- 新 16 首与隔离区 `_retired_vn3_old2` 内旧两批曲目：旧 VN2 对位 7 首 + 5 占位 wav **零重合**；`prev_warm7\` 内 3 个文件（`night.mp3 / rain.mp3 / title.mp3`）与终稿哈希相同，系本轮复用同一 CC0 源重编码的自留副本，非外部重合。
- 校验脚本与中间账：`qa\vm_tmp\verify16.json`、`qa\vm_tmp\bgm_land16_audit.json`。

## 四、循环接缝客观指标

- 自动化检查：解码各曲首 1 秒与末 1 秒 RMS、尾/首能量比、峰值、低频占比、瞬态冲击计数；未检测到首尾静音段之外的突发打击乐。
- **未做人工入耳试听**（本环境无音频回放通道）；以下为客观代理指标，不替代试听结论。

| 终稿文件 | 时长 s | 首 1s RMS | 末 1s RMS | 尾/首比 | 峰值 | 备注 |
|---|---|---|---|---|---|---|
| campus.ogg | 329.680 | 0.0025 | 0.0098 | 3.851 | 0.920 | 开头弱起淡入；边界已做 1.5 s 交叉淡化 |
| coda.ogg | 110.656 | 0.1522 | 0.1727 | 1.135 | 1.129 | 首尾能量接近 |
| day.ogg | 72.100 | 0.1038 | 0.0692 | 0.667 | 1.135 | 首尾能量接近 |
| ending_bad.ogg | 40.490 | 0.1128 | 0.0944 | 0.837 | 0.702 | 首尾能量接近 |
| ending_hidden.ogg | 76.800 | 0.0403 | 0.0244 | 0.605 | 0.283 | 弱力度独奏 |
| ending_true.ogg | 223.960 | 0.0886 | 0.0492 | 0.555 | 1.066 | 自然舒展收尾 |
| investigate.mp3 | 24.896 | 0.0589 | 0.0380 | 0.645 | 0.333 | 短循环 |
| lonely.ogg | 23.501 | 0.2167 | 0.1209 | 0.558 | 1.174 | 小调短循环 |
| memory.ogg | 124.100 | 0.0447 | 0.0446 | 0.998 | 0.675 | 首尾几乎等能 |
| night.mp3 | 218.960 | 0.0371 | 0.0337 | 0.908 | 0.933 | 首尾能量接近 |
| rain.mp3 | 153.600 | 0.0210 | 0.0325 | 1.547 | 0.640 | 边界已做交叉淡化 |
| reveal.ogg | 234.960 | 0.0376 | 0.0502 | 1.335 | 0.895 | 首尾能量接近 |
| suspense.ogg | 27.835 | 0.0451 | 0.0319 | 0.707 | 0.217 | 稀疏钢琴短循环 |
| title.mp3 | 49.951 | 0.1105 | 0.0759 | 0.687 | 0.985 | 独立 loop 变体 |
| urgent.ogg | 118.470 | 0.0671 | 0.0702 | 1.046 | 1.496 | 峰值偏高；代理瞬态计数 0–1，未见鼓点突刺，发布前建议入耳复核 |
| warm.ogg | 131.720 | 0.0533 | 0.0432 | 0.810 | 0.468 | 首尾能量接近 |

### 循环点建议
- 循环起点：`0.00 s`；循环终点：各曲时长（见表）。
- 终稿已在边界内置 1.5 s 等功率交叉淡化；Ren'Py 侧 `loop=True`，切换场景按 `fadein 1.8 / fadeout 1.5`。

## 五、被拒绝的来源及原因

- **Kenney 站内音乐**：仅余 jingles / UI / 短音效，无长篇循环 BGM；CC0 但体裁不符，未采用。
- **CC-BY / CC-BY-SA / 双许可条目**（需署名或带 SA 条款，从严拒绝）：`meadow-...`、`thought-loop-...`、`thought-...`、`snowy-cozyness-...`、`maybe-tomorrow-is-different-0`、`mysterious-calm`、`calm`（elerya）、`placid-club-ambient-music`、`contemplative-fantasy-vol-2`、`broken-kingdom-piano-version`、`serenity-soundtrack`、`soundscape-dust-ambient-guitar`、`thoughtful-piano-theme`、`forgotten-lullaby` 等。
- **体裁 / 情绪不符**：breakcore / chiptune 喧闹、金属 / 摇滚 / dubstep 战斗曲、horror piano、industrial 压抑低频条目一律拒绝；`calm-loop`（wipics，低频占比 0.604）因低频偏重未入正选，留档备用。
- **`L:\AI\music1`（Eric Matyas / soundimage.org）**：按项目纪律禁用，未取用、未转码、未引用。
- **Pixabay / 其他“可商用但无 CC0 标注”来源**：未采用。

## 六、旧资产处置

- 第一批旧 7 首（与 VN2 MD5 全同：`campus.mp3 / dusk.mp3 / ending.mp3 / investigation.mp3 / night.mp3 / reveal.mp3 / tension.mp3`）已隔离于 `assets\audio_src\_retired_vn3_old\`。
- 第二批暖调替换 7 首（含 Catmint 等）与本轮 5 个旧占位 wav（`day.wav / night.wav / rain.wav / ending.wav / tension.wav`）隔离于 `assets\audio_src\_retired_vn3_old2\`；其中第二轮 7 首在 `prev_warm7\` 子目录。占位 wav 已移出包内，源目录不留副本于 `game\audio\bgm\`。
- `game\audio\bgm_cc0\` 为早期源稿备份，已在 `options.rpy` 打包排除规则中排除，不随包分发。

## 七、逐章 / 结局映射索引

机器可读全表：`tools\bgm_map_vn3.json`；人读说明：`docs\bgm_map_vn3_20261126.md`。

- 正文章节曲目分布（`play music` 共 45 处）：campus 1、day 3、investigate 6、night 6、reveal 2、memory 3、warm 7、lonely 3、suspense 2、urgent 4、ending_true 2、ending_bad 2、ending_hidden 2、rain 1、coda 1；`title.mp3` 由 `config.main_menu_music` 在主菜单播放，不占剧情 `play music` 计数。
- 七结局节点：TRUE（`ch27_true / ch28_true`）、BAD（`ch27_bad / ch28_bad`）、HIDDEN（`ch27_hidden / ch28_hidden`）三首互不共用；支线结局 `ch27_zhou / ch27_chen / ch27_song / ch27_fang / ch28_zhou / ch28_chen / ch28_song / ch28_fang` 复用最近情绪层曲目，不与三主结局共用。

字段核对日期 2026-11-26
