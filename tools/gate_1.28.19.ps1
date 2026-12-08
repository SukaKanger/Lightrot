# ============================================================================
# SUPERSEDED by 1.28.21 -- superseded by 1.28.21, kept for rollback.
# 本旧脚本已被 1.28.21 版本取代；活跃脚本: gate_1.28.21.ps1。
# 本文件仅作回滚留档, 禁止在出包流程中调用; 内部版本串保持 1.28.19 原样未改。
# ============================================================================
# gate_1.28.19.ps1
# ---------------------------------------------------------------------------
# 1.28.19-Beta 出包门禁脚本（方案 B 加强版）。任一检查 FAIL 即退出码 1。
#
#   -Phase Pre   出包前：双 SDK lint（仅排除文件的 Unreachable 可豁免）/ classify 规则在位 / 版本串一致
#   -Phase Post  出包后：aapt 实测 / 许可四项 / inventory 对比 / 双端 RPA 版本串 /
#                产物级探针 0 条实证 / 源码与 rpa 哈希快照
#
# 口径红线：
#   - lint 出现落在生产剧本/生产 UI 文件的 error / Traceback / expected statement / 告警 -> 立刻 FAIL。
#   - 探针不进包以 Post 产物级实证为准（scripts.rpa entry 列表 0 条 zzqa_*/testcases/zz_*），
#     Pre 阶段只核对 classify 规则在位，不要求探针物理移出 game\。
# ---------------------------------------------------------------------------
param(
    [ValidateSet('Pre', 'Post', 'All')][string]$Phase = 'All',
    [string]$Destination = 'L:\AI\FurryVN\VN3_光蚀之处\release\publish_20261128_0520_1.28.19'
)

$ErrorActionPreference = 'Stop'

# ---- 固定口径 ----
$PROJ            = 'L:\AI\FurryVN\VN3_光蚀之处'
$SDK             = 'D:\renpy-8.5.2-sdk'
$SDK3            = 'D:\renpy-8.5.3-sdk'
$PY              = Join-Path $SDK 'lib\py3-windows-x86_64\python.exe'
$RENPY_PY        = Join-Path $SDK 'renpy.py'
$AAPT            = 'R:\soft\android202422\sdk_home\build-tools\36.1.0\aapt.exe'
$EXPECT_VERSION  = '1.28.19-Beta'
$EXPECT_CODE     = 12819
$EXPECT_INTERNAL = 20260019
$EXPECT_DIRNAME  = 'LIGHTROT-1.28.19-Beta'
$LOG_DIR         = Join-Path $PROJ 'qa\p0_logs'

$script:Results = @()
function Add-Result([string]$Name, [bool]$Ok, [string]$Detail) {
    $script:Results += [pscustomobject]@{ Name = $Name; Ok = $Ok; Detail = $Detail }
    $tag = if ($Ok) { 'PASS' } else { 'FAIL' }
    Write-Host "[$tag] $Name -- $Detail"
}

# 排除文件判定：zzqa_* / testcases.rpy(.rpyc)（classify None，不进包）
function Test-ExcludedFile([string]$Rel) {
    $bn = Split-Path $Rel -Leaf
    return ($bn -like 'zzqa_*') -or ($bn -like 'zz_*') -or ($bn -eq 'testcases.rpy') -or ($bn -eq 'testcases.rpyc')
}

# ---- 基线 inventory（1.28.17 实测，见就绪报告 §9.6）----
$Baseline = @{
    'win.zip'    = @{ entries = 3965; compressed = 284619329; uncompressed = 337994438 }
    'linux.zip'  = @{ entries = 3744; compressed = 280671550; uncompressed = 328162840 }
    'apk'        = @{ entries = 2670; compressed = 311085548; uncompressed = 386816363 }
    'fanpack'    = @{ entries = 68;   compressed = 22892576;  uncompressed = 23993041 }
}

# ===========================================================================
# Pre 阶段
# ===========================================================================
function Invoke-Lint([string]$Sdk, [string]$Tag) {
    $ts = Get-Date -Format 'yyyyMMdd_HHmmss'
    $rep = Join-Path $LOG_DIR "lint_1.28.19_${Tag}_$ts.txt"
    $py = Join-Path $Sdk 'lib\py3-windows-x86_64\python.exe'
    $renpyPy = Join-Path $Sdk 'renpy.py'
    & $py $renpyPy $PROJ lint $rep --error-code 2>&1 | Out-Null
    $code = $LASTEXITCODE
    $parse = @'
import re, json, sys
rep = sys.argv[1]
lines = open(rep, encoding='utf-8', errors='replace').read().splitlines()
hard, unreach, other = [], {}, []
section, cur = None, None
hdr = re.compile(r'^([\w./\\-]+\.(?:rpy|rpyc)):\s*$')
bullet = re.compile(r'^\*\s*line\s+\d+')
for line in lines:
    s = line.strip()
    if s == 'Unreachable Statements:':
        section = 'unreach'; continue
    if hdr.match(s):
        cur = hdr.match(s).group(1); continue
    if bullet.match(s):
        if section == 'unreach':
            unreach.setdefault(cur, []).append(s)
        else:
            other.append((cur, s))
        continue
    if re.search(r'expected statement|Traceback|\berror\b', s, re.I):
        hard.append(s)
print(json.dumps({"hard": hard, "unreach": unreach, "other": other}, ensure_ascii=False))
'@
    $json = & $PY -c $parse $rep
    $parsed = $json | ConvertFrom-Json
    return [pscustomobject]@{ Code = $code; Report = $rep; Hard = $parsed.hard; Unreach = $parsed.unreach; Other = $parsed.other }
}

function Run-Pre {
    Write-Host "`n===== Pre 门禁 ====="

    # G1. 双 SDK lint：无 error/Traceback/expected statement；Unreachable 仅允许落在排除文件
    $lint22 = Invoke-Lint $SDK  '852'
    $lint23 = Invoke-Lint $SDK3 '853'

    $g1Ok = $true; $g1Detail = @()
    foreach ($pair in @(@('8.5.2', $lint22), @('8.5.3', $lint23))) {
        $tag = $pair[0]; $r = $pair[1]
        if ($r.Hard.Count -gt 0) {
            $g1Ok = $false
            $g1Detail += "[$tag] 硬错误: $($r.Hard -join ' | ')"
        }
        # Unreachable 逐条核对归属
        foreach ($prop in $r.Unreach.PSObject.Properties) {
            $f = $prop.Name
            if (-not (Test-ExcludedFile $f)) {
                $g1Ok = $false
                $g1Detail += "[$tag] 生产文件 Unreachable: $f -> $($prop.Value -join ', ')"
            }
        }
        # 其它类别告警：生产文件即 FAIL；排除文件仅记录
        foreach ($o in $r.Other) {
            $f = $o[0]
            if (-not (Test-ExcludedFile $f)) {
                $g1Ok = $false
                $g1Detail += "[$tag] 生产文件其它告警: $f $($o[1])"
            }
        }
        $g1Detail += "[$tag] exit=$($r.Code) 报告=$($r.Report)"
    }

    # 收集豁免告警原文（排除文件）供报告粘贴
    $exAlerts = @()
    foreach ($r in @($lint22, $lint23)) {
        foreach ($prop in $r.Unreach.PSObject.Properties) {
            if (Test-ExcludedFile $prop.Name) { $exAlerts += "$($prop.Name): $($prop.Value -join ', ')" }
        }
    }
    if ($exAlerts.Count -gt 0) {
        $g1Detail += "豁免告警（classify 排除文件，不进包）: $($exAlerts -join ' | ')"
    }
    Add-Result 'G1 双 SDK lint（生产文件零错误/告警）' $g1Ok ($g1Detail -join '；')

    # G2. classify 规则在位（探针不进包的前置；产物级实证见 Post G8）
    $bcFile = Join-Path $PROJ 'game\00_build_config.rpy'
    $opFile = Join-Path $PROJ 'game\options.rpy'
    $rules = @()
    $rules += (Select-String -Path $bcFile -Pattern "build\.classify\('game/zzqa_\*\.rpy', None\)").Line.Trim()
    $rules += (Select-String -Path $bcFile -Pattern "build\.classify\('game/zzqa_\*\.rpyc', None\)").Line.Trim()
    $rules += (Select-String -Path $opFile -Pattern "build\.classify\('game/testcases\.rpy', None\)").Line.Trim()
    $rules += (Select-String -Path $opFile -Pattern "build\.classify\('game/testcases\.rpyc', None\)").Line.Trim()
    $rules += (Select-String -Path $opFile -Pattern "build\.classify\('game/zzqa_\*\.rpy', None\)").Line.Trim()
    $rules += (Select-String -Path $opFile -Pattern "build\.classify\('game/zzqa_\*\.rpyc', None\)").Line.Trim()
    $g2Ok = ($rules.Count -ge 4) -and (-not ($rules -contains $null))
    Add-Result 'G2 classify 排除规则在位' $g2Ok ("规则原文: " + ($rules -join ' || '))

    # G3. 四处版本串一致
    $vOk = $true; $details = @()
    $vFile = Join-Path $PROJ 'game\core\05_version.rpy'
    $maj = [int]((Select-String -Path $vFile -Pattern 'VN3_VERSION_MAJOR\s*=\s*(\d+)').Matches.Groups[1].Value)
    $chap = [int]((Select-String -Path $vFile -Pattern 'VN3_VERSION_CHAPTERS\s*=\s*(\d+)').Matches.Groups[1].Value)
    $patch = [int]((Select-String -Path $vFile -Pattern 'VN3_VERSION_PATCH\s*=\s*(\d+)').Matches.Groups[1].Value)
    $stage = (Select-String -Path $vFile -Pattern 'VN3_VERSION_STAGE\s*=\s*"([^"]+)"').Matches.Groups[1].Value
    $built = "$maj.$chap.$patch-$stage"
    if ($built -ne $EXPECT_VERSION) { $vOk = $false; $details += "05_version 拼合=$built != $EXPECT_VERSION" } else { $details += "05_version=$built" }

    $bcFile2 = Join-Path $PROJ 'game\00_build_config.rpy'
    $bcConfig = (Select-String -Path $bcFile2 -Pattern 'config\.version\s*=\s*"([^"]+)"').Matches.Groups[1].Value
    $bcBuild  = (Select-String -Path $bcFile2 -Pattern 'build\.version\s*=\s*"([^"]+)"').Matches.Groups[1].Value
    $bcDir    = (Select-String -Path $bcFile2 -Pattern 'build\.directory_name\s*=\s*"([^"]+)"').Matches.Groups[1].Value
    if ($bcConfig -ne $EXPECT_VERSION) { $vOk = $false; $details += "build_config.config.version=$bcConfig" }
    if ($bcBuild  -ne $EXPECT_VERSION) { $vOk = $false; $details += "build_config.build.version=$bcBuild" }
    if ($bcDir    -ne $EXPECT_DIRNAME) { $vOk = $false; $details += "build_config.directory_name=$bcDir" }
    $details += "build_config: config=$bcConfig build=$bcBuild dir=$bcDir"

    $aj = Get-Content (Join-Path $PROJ 'android.json') -Raw | ConvertFrom-Json
    if ("$($aj.version)" -ne $EXPECT_VERSION) { $vOk = $false; $details += "android.json.version=$($aj.version)" }
    if ([int]$aj.numeric_version -ne $EXPECT_CODE) { $vOk = $false; $details += "android.json.numeric_version=$($aj.numeric_version)" }
    $details += "android.json: version=$($aj.version) numeric=$($aj.numeric_version)"

    $fj = Get-Content (Join-Path $PROJ 'project.fluff.json') -Raw | ConvertFrom-Json
    if ("$($fj.versions.external)" -ne $EXPECT_VERSION) { $vOk = $false; $details += "fluff.external=$($fj.versions.external)" }
    if ([int]$fj.versions.internal -ne $EXPECT_INTERNAL) { $vOk = $false; $details += "fluff.internal=$($fj.versions.internal)" }
    $details += "fluff.json: external=$($fj.versions.external) internal=$($fj.versions.internal)"

    Add-Result 'G3 版本串四处一致' $vOk ($details -join '; ')
}

# ===========================================================================
# Post 阶段
# ===========================================================================
function Find-Tree([string]$StageRel) {
    $stage = Join-Path $Destination $StageRel
    if (Test-Path $stage) {
        $d = Get-ChildItem $stage -Directory | Select-Object -First 1
        if ($d) { return $d.FullName }
    }
    $cand = Get-ChildItem $Destination -Directory -Recurse -Depth 3 -EA SilentlyContinue |
        Where-Object { $_.Name -like '*-win' -or $_.Name -like '*-linux' -or $_.Name -eq $EXPECT_DIRNAME }
    return ($cand | Select-Object -First 1).FullName
}

function Read-RpaIndex([string]$RpaPath) {
    $code = @'
import zlib, pickle, sys, json, re, hashlib
rp = sys.argv[1]
data = open(rp, "rb").read()
parts = data[:64].split()
off = int(parts[1], 16)
idx = zlib.decompress(data[off:])
d = pickle.loads(idx)
probe = [k for k in d if re.search(r"zzqa|testcases|^zz_", k)]
print(json.dumps({"entries": len(d), "probe": probe,
                  "sha256": hashlib.sha256(data).hexdigest()}, ensure_ascii=False))
'@
    $j = & $PY -c $code $RpaPath
    return ($j | ConvertFrom-Json)
}

function Run-Post {
    Write-Host "`n===== Post 门禁 ====="
    if (-not (Test-Path $Destination)) { Add-Result 'Post 目录存在' $false "$Destination 不存在"; return }

    # G4. APK aapt 实测 versionCode / versionName
    $apk = Get-ChildItem $Destination -Filter '*.apk' -File | Select-Object -First 1
    if (-not $apk) {
        Add-Result 'G4 APK aapt 实测' $false '未找到 apk'
    } else {
        $tmp = Join-Path $env:TEMP ("apk_gate_" + [guid]::NewGuid().ToString('N').Substring(0, 8))
        New-Item -ItemType Directory -Force -Path $tmp | Out-Null
        $tmpApk = Join-Path $tmp 'g.apk'
        Copy-Item $apk.FullName $tmpApk -Force
        $badging = & $AAPT dump badging $tmpApk 2>$null
        $pkg = ($badging | Select-String -Pattern "^package:").Line
        $vc = [regex]::Match($pkg, "versionCode='(\d+)'").Groups[1].Value
        $vn = [regex]::Match($pkg, "versionName='([^']+)'").Groups[1].Value
        Remove-Item $tmp -Recurse -Force -EA SilentlyContinue
        $ok = ($vc -eq "$EXPECT_CODE") -and ($vn -eq $EXPECT_VERSION)
        Add-Result 'G4 APK aapt 实测' $ok "versionCode=$vc versionName=$vn（期望 $EXPECT_CODE / $EXPECT_VERSION）`n      $pkg"
    }

    # G5. 包内许可四项
    $winTree = Find-Tree '_staging\win_tree'
    if (-not $winTree) {
        Add-Result 'G5 许可四项齐全' $false '未定位 win 解包树'
    } else {
        $licenses = @(
            @{ Rel = 'LICENSE';                 Desc = '代码 MIT 许可' },
            @{ Rel = 'LICENSE-ASSETS.txt';      Desc = '素材/文本许可' },
            @{ Rel = 'renpy\LICENSE.txt';       Desc = 'Ren Py 引擎第三方许可' },
            @{ Rel = 'game\fonts\OFL-NotoSerifCJK.txt'; Desc = '字体 OFL 许可' }
        )
        $missing = @()
        foreach ($lic in $licenses) {
            if (-not (Test-Path (Join-Path $winTree $lic.Rel))) { $missing += $lic.Rel }
        }
        Add-Result 'G5 许可四项齐全' ($missing.Count -eq 0) ("win 树: $winTree" + $(if ($missing) { "`n      缺: " + ($missing -join ', ') } else { '；LICENSE / LICENSE-ASSETS.txt / renpy/LICENSE.txt / OFL 均在位' }))
    }

    # G6. inventory 与 1.28.17 基准对比表
    $invCode = @'
import zipfile, os, json, sys
dest = sys.argv[1]
baseline = {
 "win.zip":   (3965, 284619329, 337994438),
 "linux.zip": (3744, 280671550, 328162840),
 "apk":       (2670, 311085548, 386816363),
 "fanpack":   (68, 22892576, 23993041),
}
def scan(path):
    z = zipfile.ZipFile(path)
    infos = z.infolist()
    return len(infos), os.path.getsize(path), sum(i.file_size for i in infos)
groups = {"win.zip": [], "linux.zip": [], "apk": [], "fanpack": []}
for f in os.listdir(dest):
    p = os.path.join(dest, f)
    if not os.path.isfile(p): continue
    lf = f.lower()
    if lf.endswith('.apk'): groups['apk'].append(p)
    elif 'fanpack' in lf: groups['fanpack'].append(p)
    elif 'linux' in lf and lf.endswith('.zip'): groups['linux.zip'].append(p)
    elif lf.endswith('.zip'): groups['win.zip'].append(p)
out = {}
for k, files in groups.items():
    if not files:
        out[k] = None; continue
    p = files[0]
    n, c, u = scan(p)
    bn, bc, bu = baseline[k]
    out[k] = dict(file=os.path.basename(p), entries=n, compressed=c, uncompressed=u,
                  base_entries=bn, base_compressed=bc, base_uncompressed=bu,
                  d_entries=n-bn, d_compressed=c-bc, d_uncompressed=u-bu)
print(json.dumps(out, ensure_ascii=False, indent=2))
'@
    $invJson = & $PY -c $invCode $Destination
    $inv = $invJson | ConvertFrom-Json
    $report = Join-Path $Destination 'inventory_report_1.28.19.md'
    $md = @('# 1.28.19 inventory 对比 1.28.17 基线', '')
    $md += '| 产物 | 文件 | entries | 压缩后字节 | 解压字节 | 基线 entries | 基线压缩 | 基线解压 | Δ entries |'
    $md += '|---|---|---:|---:|---:|---:|---:|---:|---:|'
    $allPresent = $true
    foreach ($k in 'win.zip', 'linux.zip', 'apk', 'fanpack') {
        $o = $inv.$k
        if (-not $o) { $allPresent = $false; $md += "| $k | 缺失 | - | - | - | - | - | - | - |"; continue }
        $md += "| $k | $($o.file) | $($o.entries) | $($o.compressed) | $($o.uncompressed) | $($o.base_entries) | $($o.base_compressed) | $($o.base_uncompressed) | $($o.d_entries) |"
    }
    $md | Out-File $report -Encoding utf8
    Add-Result 'G6 inventory 对比表' $allPresent "报告: $report"

    # G7. 双端 RPA 版本串断言（win Setup 树 + linux 树）
    $linTree = Find-Tree '_staging\linux_tree'
    $rpaTargets = @()
    if ($winTree) { $rpaTargets += @{ Tag = 'win'; Tree = $winTree } }
    if ($linTree) { $rpaTargets += @{ Tag = 'linux'; Tree = $linTree } }
    if ($rpaTargets.Count -eq 0) {
        Add-Result 'G7 RPA 版本串断言' $false '未定位 win/linux 解包树'
    } else {
        $g7Ok = $true; $g7Detail = @()
        foreach ($t in $rpaTargets) {
            $rpa = Join-Path $t.Tree 'game\scripts.rpa'
            if (-not (Test-Path $rpa)) { $g7Ok = $false; $g7Detail += "$($t.Tag): 缺 scripts.rpa"; continue }
            $bytes = [System.IO.File]::ReadAllBytes($rpa)
            $text = [System.Text.Encoding]::ASCII.GetString($bytes)
            $vers = [regex]::Matches($text, '1\.28\.\d+(?:-Beta)?') | ForEach-Object { $_.Value } | Sort-Object -Unique
            $hasNew = $vers -contains $EXPECT_VERSION
            $stale = $vers | Where-Object { $_ -in '1.28.17-Beta', '1.28.17', '1.28.18-Beta', '1.28.18' }
            $ok = $hasNew -and (-not $stale)
            if (-not $ok) { $g7Ok = $false }
            $g7Detail += "$($t.Tag): 检出 $($vers -join ', ')$(if ($stale) { "；残留陈旧: $($stale -join ', ')" })"
        }
        Add-Result 'G7 双端 RPA 版本串断言' $g7Ok ($g7Detail -join '；')
    }

    # G8. 产物级探针实证：win/linux scripts.rpa entry 列表 0 条 zzqa_*/testcases/zz_*
    $g8Ok = $true; $g8Detail = @()
    foreach ($t in $rpaTargets) {
        $rpa = Join-Path $t.Tree 'game\scripts.rpa'
        if (-not (Test-Path $rpa)) { $g8Ok = $false; $g8Detail += "$($t.Tag): 缺 scripts.rpa"; continue }
        $idx = Read-RpaIndex $rpa
        $g8Detail += "$($t.Tag): entries=$($idx.entries)，探针条目=$($idx.probe.Count)$(if ($idx.probe) { ' -> ' + ($idx.probe -join ', ') })"
        if ($idx.probe.Count -gt 0) { $g8Ok = $false }
    }
    Add-Result 'G8 产物探针 0 条实证（win+linux rpa）' $g8Ok ($g8Detail -join '；')

    # G9. 源码生产 rpy 哈希清单 + rpa SHA256 快照留痕
    $snapCode = @'
import os, sys, hashlib, json, re
proj, dest = sys.argv[1], sys.argv[2]
game = os.path.join(proj, "game")
rows = []
for dp, _, fs in os.walk(game):
    for f in fs:
        if not f.endswith(".rpy"): continue
        if re.match(r"zzqa_|zz_|^testcases\.rpy$", f): continue
        full = os.path.join(dp, f)
        rel = os.path.relpath(full, proj).replace(os.sep, "/")
        h = hashlib.sha256(open(full, "rb").read()).hexdigest()
        rows.append((rel, h))
rows.sort()
out = os.path.join(dest, "source_snapshot_1.28.19.txt")
with open(out, "w", encoding="utf-8") as fh:
    fh.write("# 1.28.19 出包源码快照（生产 rpy，不含 zzqa_*/zz_*/testcases）\n")
    for rel, h in rows:
        fh.write(f"{h}  {rel}\n")
print(json.dumps({"rpy_count": len(rows), "snapshot": out}, ensure_ascii=False))
'@
    $snap = & $PY -c $snapCode $PROJ $Destination | ConvertFrom-Json
    $g9Detail = "生产 rpy 清单 $($snap.rpy_count) 条 -> $($snap.snapshot)"
    foreach ($t in $rpaTargets) {
        $rpa = Join-Path $t.Tree 'game\scripts.rpa'
        if (Test-Path $rpa) {
            $h = (Get-FileHash -LiteralPath $rpa -Algorithm SHA256).Hash.ToLower()
            $g9Detail += "；$($t.Tag) scripts.rpa SHA256=$h"
        }
    }
    Add-Result 'G9 源码/rpa 哈希快照' $true $g9Detail
}

# ---- 主流程 ----
if ($Phase -in 'Pre', 'All') { Run-Pre }
if ($Phase -in 'Post', 'All') { Run-Post }

Write-Host "`n===== 汇总 ====="
$fail = @($script:Results | Where-Object { -not $_.Ok })
foreach ($r in $script:Results) { Write-Host ("{0}  {1}" -f $(if ($r.Ok) { 'PASS' } else { 'FAIL' }), $r.Name) }
if ($fail.Count -gt 0) {
    Write-Host "`n门禁未通过：$($fail.Count) 项 FAIL，禁止进入上传。"
    exit 1
}
Write-Host "`n门禁全部通过。"
exit 0
