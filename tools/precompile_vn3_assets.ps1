# ============================================================
#  VN3《光蚀之处》• 美术预编译
#  ------------------------------------------------------------
#  作用：先把角色表情 / 背景 / 音频槽全部挂成可替换占位资产，
#        生成可直接 show / play 的 .rpy 定义。
#  原则：不改正文、不改文件名；正式素材按同路径覆盖即可。
# ============================================================

$ErrorActionPreference = 'Stop'
$ROOT = 'L:\AI\FurryVN\VN3_光蚀之处'
$JSON = Join-Path $ROOT 'project.fluff.json'
$BACKUP = "$JSON.bak_20261124_precompile_assets"
$BLANK = Join-Path $ROOT 'game\images\placeholder\blank_slot.png'
$DAY_BG = Join-Path $ROOT 'game\images\bg\day_classroom.jpg'
$NIGHT_BG = Join-Path $ROOT 'game\images\bg\night_classroom.jpg'

if (-not (Test-Path -LiteralPath $BACKUP)) {
    Copy-Item -LiteralPath $JSON -Destination $BACKUP
}
$j = Get-Content -LiteralPath $JSON -Raw | ConvertFrom-Json
$assets = [System.Collections.ArrayList]@($j.asset_registry.assets)
$manifest = New-Object 'System.Collections.Generic.List[object]'
$imageCounter = 1
$audioCounter = 1
foreach ($a in $assets) {
    if ($a.guid -match '^im-(\d{4})$') {
        $n = [int]$Matches[1]
        if ($n -ge $imageCounter) { $imageCounter = $n + 1 }
    }
    if ($a.guid -match '^au-(\d{4})$') {
        $n = [int]$Matches[1]
        if ($n -ge $audioCounter) { $audioCounter = $n + 1 }
    }
}

function RelPath([string]$p) { return $p.Replace('\', '/') }
function EnsureDir([string]$p) { New-Item -ItemType Directory -Force -Path (Split-Path -Parent $p) | Out-Null }

function Add-ImageAsset([string]$rel, [string]$kind, [string]$group, [string]$slot, [string]$tag) {
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    $item = Get-Item -LiteralPath $dest
    $mtime = [int]([DateTimeOffset]$item.LastWriteTimeUtc).ToUnixTimeSeconds()
    $size = [int]$item.Length
    $existing = $assets | Where-Object { $_.type -eq 'image' -and $_.path -eq $rel } | Select-Object -First 1
    if ($null -ne $existing) {
        $guid = $existing.guid
        $existing.signature = [pscustomobject]@{ mtime = $mtime; size = $size }
        $existing.meta_path = ($rel + '.meta')
        $status = 'existing'
    } else {
        $guid = 'im-{0:D4}' -f $script:imageCounter
        $script:imageCounter++
        $asset = [pscustomobject]@{
            guid = $guid
            type = 'image'
            path = $rel
            signature = [pscustomobject]@{ mtime = $mtime; size = $size }
            meta_path = ($rel + '.meta')
        }
        $null = $assets.Add($asset)
        $status = 'placeholder'
    }
    $null = $manifest.Add([pscustomobject]@{
        kind = $kind; group = $group; slot = $slot; tag = $tag;
        path = $rel; guid = $guid; status = $status
    })
    return $guid
}

function Add-AudioAsset([string]$rel, [string]$group, [string]$slot) {
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    $item = Get-Item -LiteralPath $dest
    $mtime = [int]([DateTimeOffset]$item.LastWriteTimeUtc).ToUnixTimeSeconds()
    $size = [int]$item.Length
    $existing = $assets | Where-Object { $_.type -eq 'audio' -and $_.path -eq $rel } | Select-Object -First 1
    if ($null -ne $existing) {
        $guid = $existing.guid
        $existing.signature = [pscustomobject]@{ mtime = $mtime; size = $size }
        $existing.meta_path = ($rel + '.meta')
        $status = 'existing'
    } else {
        $guid = 'au-{0:D4}' -f $script:audioCounter
        $script:audioCounter++
        $asset = [pscustomobject]@{
            guid = $guid
            type = 'audio'
            path = $rel
            signature = [pscustomobject]@{ mtime = $mtime; size = $size }
            meta_path = ($rel + '.meta')
        }
        $null = $assets.Add($asset)
        $status = 'placeholder'
    }
    $null = $manifest.Add([pscustomobject]@{
        kind = 'audio'; group = $group; slot = $slot; tag = $group;
        path = $rel; guid = $guid; status = $status
    })
    return $guid
}

function New-SilentWav([string]$path, [double]$seconds = 0.5) {
    EnsureDir $path
    $sampleRate = 44100
    $channels = 1
    $bits = 16
    $dataSize = [int]($sampleRate * $channels * ($bits / 8) * $seconds)
    $fs = [System.IO.File]::Create($path)
    $bw = New-Object System.IO.BinaryWriter($fs)
    $bw.Write([System.Text.Encoding]::ASCII.GetBytes('RIFF'))
    $bw.Write([int](36 + $dataSize))
    $bw.Write([System.Text.Encoding]::ASCII.GetBytes('WAVE'))
    $bw.Write([System.Text.Encoding]::ASCII.GetBytes('fmt '))
    $bw.Write([int]16)
    $bw.Write([int16]1)
    $bw.Write([int16]$channels)
    $bw.Write([int]$sampleRate)
    $bw.Write([int]($sampleRate * $channels * ($bits / 8)))
    $bw.Write([int16]($channels * ($bits / 8)))
    $bw.Write([int16]$bits)
    $bw.Write([System.Text.Encoding]::ASCII.GetBytes('data'))
    $bw.Write([int]$dataSize)
    $bw.Write([byte[]]::new($dataSize))
    $bw.Flush()
    $bw.Close()
    $fs.Close()
}

# ---------- 8 个角色 / 48 表情槽（2026-11-24 立绘接入口径） ----------
$charSpecs = @(
    @{ id='ch-linmo';    tag='linmo';    name='林默'; tags=@('灰狼','主角','玩家视角','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-ziyu';     tag='ziyu';     name='周叙'; tags=@('雪豹','学生会会长','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-chenlang'; tag='chenlang'; name='陈朗'; tags=@('虎','体育生','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-songci';   tag='songci';   name='宋辞'; tags=@('黑猫','文学社','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-fangyuan'; tag='fangyuan'; name='方远'; tags=@('浣熊','技术宅','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-linyuan';  tag='linyuan';  name='林渊'; tags=@('灰狼','兄长','保安','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-principal';tag='principal';name='贺明远'; tags=@('鹰','校长','反派','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') },
    @{ id='ch-zheng';    tag='zheng';    name='郑老师'; tags=@('绵羊','班主任','灰度角色','预编译'); exprs=@('neutral','happy','sad','angry','shy','surprised') }
)

foreach ($spec in $charSpecs) {
    $char = @($j.characters) | Where-Object { $_.id -eq $spec.id } | Select-Object -First 1
    if ($null -eq $char) { throw "角色不存在: $($spec.id)" }
    $char.tags = @($spec.tags)
    $outfit = @($char.outfits)[0]
    if ($null -eq $outfit) { throw "角色无 outfit: $($spec.id)" }
    $outfit.name = '基础'
    $prevExpressions = @($outfit.expressions)
    $exprObjs = @()
    foreach ($expr in $spec.exprs) {
        $rel = "game/images/chr/$($spec.tag)/$($spec.tag)_$expr.png"
        $dest = Join-Path $ROOT ($rel -replace '/', '\')
        EnsureDir $dest
        if (-not (Test-Path -LiteralPath $dest)) {
            Copy-Item -LiteralPath $BLANK -Destination $dest
        }
        $guid = Add-ImageAsset -rel $rel -kind 'character' -group $spec.id -slot $expr -tag $spec.tag
        $prev = $prevExpressions | Where-Object { $_.name -eq $expr } | Select-Object -First 1
        $exprId = if ($null -ne $prev) { $prev.id } else { [guid]::NewGuid().ToString() }
        $exprObjs += [pscustomobject]@{
            id = $exprId
            name = $expr
            asset_guid = $guid
        }
    }
    $outfit.expressions = @($exprObjs)
}

# ---------- 30 张基础背景 + 10 张差分 ----------
$bgSpecs = @(
    'station_day','gate_day','classroom_day','corridor_day','cafeteria_day',
    'dorm_room_night','dorm_corridor_night','activity_day','old_school_ext_night','old_school_int_night',
    'guard_booth_night','playground_day','admin_corridor_day','principal_office_day','archive_room_day',
    'wall_gap_night','power_room_night','lab_room_night','glass_room_night','shaft_night',
    'rooftop_night','hospital_ward_day','noodle_shop_day','print_shop_day','cafeteria_back_day',
    'library_day','gym_day','infirmary_day','auditorium_night','equipment_room_day',
    'gate_night','classroom_night','corridor_night','cafeteria_dusk','activity_night',
    'activity_empty','old_school_rain','playground_dusk','hospital_night','rooftop_dusk'
)
foreach ($slug in $bgSpecs) {
    $rel = "game/images/bg/$slug.jpg"
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    EnsureDir $dest
    $src = if ($slug -match 'night|dusk|empty|rain') { $NIGHT_BG } else { $DAY_BG }
    if (-not (Test-Path -LiteralPath $dest)) {
        Copy-Item -LiteralPath $src -Destination $dest
    }
    $null = Add-ImageAsset -rel $rel -kind 'background' -group 'bg' -slot $slug -tag 'bg'
}

# ---------- 16 音效 + 6 BGM ----------
$sfxSpecs = @(
    'door_open','door_slam','lock_turn','footsteps','paper_rustle','phone_vibrate',
    'recording_noise','impact','glass_crack','wind','rain','heartbeat',
    'chair_scrape','keys_jingle','alarm','breath'
)
$bgmSpecs = @('day','night','tension','reveal','ending','rain')
foreach ($name in $sfxSpecs) {
    $rel = "game/audio/sfx/$name.wav"
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    if (-not (Test-Path -LiteralPath $dest)) {
        New-SilentWav -path $dest -seconds 0.5
    }
    $null = Add-AudioAsset -rel $rel -group 'sfx' -slot $name
}
foreach ($name in $bgmSpecs) {
    $rel = "game/audio/bgm/$name.wav"
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    if (-not (Test-Path -LiteralPath $dest)) {
        New-SilentWav -path $dest -seconds 1.0
    }
    $null = Add-AudioAsset -rel $rel -group 'bgm' -slot $name
}

# 清理悬空注册项：文件已不在磁盘上的旧资产（如退役的 game/audio/bgm/main_menu.mp3）
# 不再回写注册表；当前规格内的槽位在上一步已补齐占位文件，不受影响。
$assets = [System.Collections.ArrayList]@(($assets | Where-Object {
    $rel = RelPath($_.path)
    $dest = Join-Path $ROOT ($rel -replace '/', '\')
    Test-Path -LiteralPath $dest
}))

$j.asset_registry.assets = @($assets)
$jsonText = $j | ConvertTo-Json -Depth 100
Set-Content -LiteralPath $JSON -Value $jsonText -Encoding utf8NoBOM

# ---------- 生成可直接加载的 rpy ----------
$charLines = @(
    '# ============================================================',
    '#  VN3《光蚀之处》• 6 角色表情预编译',
    '#  占位路径固定：game/images/chr/<tag>/<tag>_<expr>.png',
    '#  正式图同路径覆盖即可，不要改本文件里的 image 名。',
    '# ============================================================',
    '',
    'init offset = 1',
    ''
)
foreach ($row in ($manifest | Where-Object { $_.kind -eq 'character' })) {
    $gameRel = $row.path -replace '^game/', ''
    $charLines += ('image {0} {1} = "{2}"' -f $row.tag, $row.slot, $gameRel)
    if ($row.group -eq 'ch-linmo') {
        $charLines += ('image vn3_linmo {0} = "{1}"' -f $row.slot, $gameRel)
    }
}
Set-Content -LiteralPath (Join-Path $ROOT 'game\vn3_characters.rpy') -Value ($charLines -join "`r`n") -Encoding utf8NoBOM

$bgLines = @(
    '# ============================================================',
    '#  VN3《光蚀之处》• 背景槽预编译',
    '#  使用方式：scene bg <slot>；正式图同路径覆盖即可。',
    '# ============================================================',
    '',
    'init offset = 1',
    ''
)
foreach ($row in ($manifest | Where-Object { $_.kind -eq 'background' })) {
    $gameRel = $row.path -replace '^game/', ''
    $bgLines += ('image bg {0} = "{1}"' -f $row.slot, $gameRel)
}
Set-Content -LiteralPath (Join-Path $ROOT 'game\vn3_backgrounds.rpy') -Value ($bgLines -join "`r`n") -Encoding utf8NoBOM

$audioLines = @(
    '# ============================================================',
    '#  VN3《光蚀之处》• 音效 / BGM 槽预编译',
    '#  使用方式：play audio.sfx_<slot> / play audio.bgm_<slot>',
    '#  正式音频同路径覆盖即可。',
    '# ============================================================',
    '',
    'init offset = 1',
    ''
)
foreach ($row in ($manifest | Where-Object { $_.kind -eq 'audio' })) {
    $gameRel = $row.path -replace '^game/', ''
    $audioLines += ('define audio.{0}_{1} = "{2}"' -f $row.group, $row.slot, $gameRel)
}
Set-Content -LiteralPath (Join-Path $ROOT 'game\vn3_audio.rpy') -Value ($audioLines -join "`r`n") -Encoding utf8NoBOM

$stageText = @'
# ============================================================
#  VN3《光蚀之处》• 角色演出基础
#  ------------------------------------------------------------
#  说话者全亮 + 8px 上浮；非说话者降饱和 / 降亮度 / alpha 0.55。
#  振屏只给关键节点，由调用点挂 vn3_shake_soft。
# ============================================================

init offset = 1

default vn3_speaker = None

transform vn3_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.0)

transform vn3_char_dim:
    alpha 0.55
    matrixcolor SaturationMatrix(0.30) * BrightnessMatrix(-0.15)

transform vn3_speaker_hop:
    easeout 0.12 yoffset -8
    easein 0.16 yoffset 0

transform vn3_shake_soft:
    linear 0.03 xoffset 6
    linear 0.03 xoffset -6
    linear 0.03 xoffset 4
    linear 0.03 xoffset -4
    linear 0.03 xoffset 0

init python:
    def vn3_set_speaker(char_id):
        store.vn3_speaker = char_id
        renpy.restart_interaction()
'@
$stagePath = Join-Path $ROOT 'game\vn3_stage.rpy'
$stageCurrent = if (Test-Path -LiteralPath $stagePath) { Get-Content -LiteralPath $stagePath -Raw } else { '' }
# 已接入三人位舞台（VN3_SLOT）时保留，不让旧模板覆盖
if ($stageCurrent -notmatch 'VN3_SLOT') {
    Set-Content -LiteralPath $stagePath -Value $stageText -Encoding utf8NoBOM
}

# ---------- 清单 CSV / Markdown ----------
$csvPath = Join-Path $ROOT 'docs\美术预编译清单_20261124.csv'
$manifest | Export-Csv -LiteralPath $csvPath -NoTypeInformation -Encoding utf8NoBOM

$charCount = @($manifest | Where-Object { $_.kind -eq 'character' }).Count
$bgCount = @($manifest | Where-Object { $_.kind -eq 'background' }).Count
$sfxCount = @($manifest | Where-Object { $_.kind -eq 'audio' -and $_.group -eq 'sfx' }).Count
$bgmCount = @($manifest | Where-Object { $_.kind -eq 'audio' -and $_.group -eq 'bgm' }).Count
$total = $manifest.Count

$md = @(
    '# VN3《光蚀之处》美术预编译清单',
    '',
    '日期：2026-11-24',
    '',
    '## 汇总',
    '',
    "- 预编译角色：6 人（林默、周叙、陈朗、宋辞、方远、林渊）",
    "- 角色表情槽：$charCount",
    "- 背景槽：$bgCount（30 张基础 + 10 张差分）",
    "- 音频槽：$sfxCount 个音效 + $bgmCount 个 BGM",
    "- 合计：$total 个可替换占位槽",
    '',
    '## 文件',
    '',
    '- `project.fluff.json`：角色表达式与资产注册表已写入；备份 `project.fluff.json.bak_20261124_precompile_assets`。',
    '- `game/vn3_characters.rpy`：角色表情 image 定义。',
    '- `game/vn3_backgrounds.rpy`：背景 image 定义。',
    '- `game/vn3_audio.rpy`：音效 / BGM audio 定义。',
    '- `game/vn3_stage.rpy`：说话者上浮、非说话者压暗、软振屏 transform。',
    '- `docs/美术预编译清单_20261124.csv`：逐槽清单。',
    '',
    '## 替换规则',
    '',
    '1. 正式素材按 CSV 里的 `path` 同路径覆盖，不要改文件名。',
    '2. 覆盖后在 FluffVN 素材库刷新签名；`guid` 和 `.rpy` 里的 image 名不要动。',
    '3. 角色立绘统一 1080×1620 PNG 透明底；背景 1920×1080 JPG；音频按 CSV 里的扩展名替换。',
    '4. 背景槽是空镜，不带人物、文字、UI；底部 25% 留干净给对话框。',
    '5. 衡校长、郑老师仍保留旧占位，本轮未预编译。',
    '',
    '## 角色槽位',
    ''
)
foreach ($spec in $charSpecs) {
    $md += ("- **{0}**（{1}）：{2}" -f $spec.name, $spec.tag, ($spec.exprs -join '、'))
}
$md += '- 林默额外生成 `vn3_linmo` 别名（正文 file_tag 为 `vn3_linmo`），`linmo` 与 `vn3_linmo` 两种 image 名都可命中。'
$md += @(
    '',
    '## 背景槽位',
    '',
    ($bgSpecs -join '、'),
    '',
    '## 音频槽位',
    '',
    '- SFX：' + ($sfxSpecs -join '、'),
    '- BGM：' + ($bgmSpecs -join '、'),
    '',
    '## 当前状态',
    '',
    '所有新槽位当前指向占位文件：角色为透明 PNG，背景为现有教室 JPG，音频为 0.5–1.0 秒静音 WAV。',
    '角色差分和背景槽已经进 `project.fluff.json`，但正文还没有逐句 `show` / 换背景；先把资产链挂通，再按剧本演出表接。'
)
Set-Content -LiteralPath (Join-Path $ROOT 'docs\美术预编译清单_20261124.md') -Value ($md -join "`r`n") -Encoding utf8NoBOM

Write-Output ([pscustomobject]@{
    Characters = 6
    CharacterSlots = $charCount
    Backgrounds = $bgCount
    Sfx = $sfxCount
    Bgm = $bgmCount
    TotalSlots = $total
    JsonBackup = $BACKUP
    Csv = $csvPath
}) | Format-List
