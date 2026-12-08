# Android 重打 · NoTransition 崩溃修复 + epoch 版本号（2026-12-06）

- 范围：**只重打 Android**；Windows、Linux 本轮未动、未重打包。
- 边界：未安装到手机/模拟器，未推 itch/GitHub、未上传；未删除任何文件；未新建密钥；未启动 TTS、未调用云端或付费能力。安装与设备验证由另一路执行，本轮不抢设备。

## 1. 本轮修复背景

- 模拟器实测崩溃：跳过 / 快进分支里 `NoTransition()` 缺 8.5.3 必传的 `delay` 参数，切第 2 章场景时抛 `TypeError`。
- 修复行（`game/ui/vn3_aftersales_trans.rpy` 第 99 行）：
  ```
  return renpy.display.transition.NoTransition(0)
  ```
- 本轮出包前已轮询确认该行到位；全工程排查无其它裸调 `NoTransition()`。
- 改前备份目录：`K:\VN3_Backups\20261206_20261206_035757\`（`game_options.rpy`、`android.json`、`game_core_05_version.rpy`、`vn3_aftersales_trans.rpy`）。

## 2. 版本号口径

| 项 | 值 |
|---|---|
| `android.json` `numeric_version`（versionCode） | **1796500713**（构建时刻 epoch 秒；大于上一版 1796497959） |
| `android.json` `version`（versionName） | `"2.28.1"`（不变） |
| `package` | `com.sukakanger.lightrot`（不变） |
| `VN3_VERSION_PATCH` | 1（外显第三位不变） |
| `VN3_VERSION_BUILD` | **4**（内部构建序号） |
| 内部构建号 `VN3_VERSION_INTERNAL` | **20260004** |
| `config.version` / `build.version` / `build.directory_name` | 仍为 `2.28.1` / `2.28.1` / `LIGHTROT-2.28.1` |

- RAPT 侧复核：版本号以 `android.json` 的 `numeric_version` 直通，未被 epoch 时间戳回写覆盖。
- 签名继续使用 `C:\Users\Administrator\.keys\android-default.keystore`（alias `android`）；未使用 `guangshi-release.jks`，未新建密钥。

## 3. 打包排除规则（沿用上一版，未回退）

`game/options.rpy` 内部目录排除块保留五条：

```
build.classify('promo/**', None)
build.classify('dist/**', None)
build.classify('android.json', None)
build.classify('KNOWN_ISSUES.md', None)
build.classify('VN3_交接文档_20261203.md', None)
```

## 4. lint

- 命令：SDK Python 直调 `renpy.py <工程> lint`。
- **退出码 0**；统计 **4,501** 对话块 / **37** 菜单 / **201** 图 / **73** 界面，与基线一致。

## 5. 打包过程

- 打包前将工程根 `dist/` 临时移出工程树，出包后原样移回；包内无 Windows/Linux 安装器残留。
- 上一版 1796497959 APK 已复制进 `dist\2.28.1\_prev\` 留证，未删除。

## 6. 体积与包内分组（压缩后实测）

| 包 | 体积（字节） | MiB | x-promo / x-dist 条目 |
|---|---|---|---|
| 上一版 1796497959 | 314,896,897 | 300.31 | 0 / 0 |
| 本版 1796500713 | **314,896,760** | **300.31** | **0 / 0** |

本版主要分组：

| 分组 | 文件数 | 压缩后（MiB） | 判定 |
|---|---|---|---|
| x-game（游戏本体） | 2422 | 248.72 | 正常必带 |
| lib（原生库） | 3 | 38.65 | 正常必带 |
| private.mp3 | 1 | 6.57 | 引擎模板件，旧包同款 |
| x-renpy | 109 | 2.40 | 引擎脚本/资源 |
| classes.dex / res / META-INF / kotlin 等 | — | 约 3.5 | 正常 |
| x-promo / x-dist | **0** | **0** | 已归零 |

体积仍在约 300 MB 量级，与去 promo 后固定载荷基准（约 300.4 MiB）对得上。

## 7. 自证结果

### 7.1 badging（APK 复制到全 ASCII 路径后用 aapt2 dump）

| 项 | 值 |
|---|---|
| package | `com.sukakanger.lightrot` |
| versionCode | **1796500713** |
| versionName | **2.28.1** |
| minSdk / targetSdk | 21 / 36 |

### 7.2 签名（apksigner verify --print-certs，verify exit=0）

| 指纹 | 值 |
|---|---|
| 证书 DN | `CN=Guangshi, OU=VN3, O=Guangshi, L=NA, ST=NA, C=NA` |
| SHA-256 | `a8161d49b25d8552908d1025360aa9e0a9591e5f9d4947f914c7944e79fb710d`（与指定 keystore 逐位一致） |
| SHA-1 | `c5d67fb2c49d46a0ece57185373ea7bb6111b616` |

### 7.3 新包体积与哈希

- 路径：`dist\2.28.1\Lightrot-2.28.1-android.apk`
- 体积：**314,896,760 字节（300.31 MiB / 314.90 MB 十进制）**
- SHA-256：`71C8166C77B6710CA0E35D3B4EA2C98A98E1628BE0D47CF20BAD026C193A60A7`

### 7.4 留证包（未删除）

| 包 | 体积（字节） | SHA-256 |
|---|---|---|
| `_prev\..._prev-versionCode22801.apk` | 349,665,946 | `57F1A5FD8599EEACDC3D80A384EB18ACBDF96B9A9E7CB9CF3905E1A18A8A7F7C` |
| `_prev\..._prev-versionCode22802.apk` | 474,281,632 | `32C322196E9CECB743118EC2746AFA4C21EE07477E0FC6145B095903A2CF8C54` |
| `_prev\..._prev-versionCode1796497959.apk` | 314,896,897 | `753E2E4D05C71A4DE63DA0F78D68FAA9CD7A4CF5488170AF268D6049D554596A` |

## 8. 遗留说明（沿用上一版，engine 强制）

- `assets/x-android.json`（272 B）仍在包内：引擎早期规则先于工程侧规则把 `android.json` 归入 android 平台组，工程侧 `None` 规则无法抢先命中；文件仅含构建元数据，不含密钥或口令。彻底剔除需在 RAPT 打包阶段做后置移除，超出本轮分类配置改动范围。

## 9. 未实机验证说明

- 本机无 adb，本轮**未做实机覆盖安装**；覆盖安装与设备验证由另一路执行。
- 覆盖安装条件：同包名 + 同签名 + versionCode 更高（1796500713 > 1796497959）即可覆盖升级；若仍装不上，大概率是旧安装签名不同，需先卸载一次再装。

## 10. 其它平台状态

- `Lightrot-2.28.1-linux.zip`、`Lightrot-2.28.1-windows-setup.exe` 本轮未重打，哈希沿用上一轮记录，未改动。
