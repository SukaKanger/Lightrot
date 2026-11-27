<#
.SYNOPSIS
    VN3《光蚀之处》FluffVN 通道验收工装（编排脚本）。

.DESCRIPTION
    流程（按开关裁剪）：
      1. (可选) Dart CLI 编译 / 安装（fluff_compile.dart，契约第 4 节）
      2. renpy lint：捕获退出码 + 完整 stdout/stderr 落盘，统计 error / warning 行数
      3. renpy test vn3cap：在临时工程副本里改截图目录，原 game/ 下 .rpy 一字不动
      4. img_diff.py 逐屏像素比对，落 JSON + 并排拼图 + 差异热图
      5. 汇总 markdown 验收报告（命令原文、退出码、耗时、逐屏表、sha256）

    硬约束遵守：
      - 不修改 game/ 下任何 .rpy；截图重定向只发生在 tools\_tmp_proj 临时副本里
      - 不写、不覆盖、不移动、不改名 docs/screens/accept_20261122
      - 编译 CLI 本轮可能不存在；缺 CLI 记为 skipped_missing，不伪造通过

.PARAMETER ProjectDir
    VN3 工程根目录（默认脚本上两级的 VN3 根）。

.PARAMETER ShotDir
    本轮候选截图落图目录（基线轮：docs/screens/_verify_baseline_20261122；
    终验轮：docs/screens/accept_fluff_20261122）。

.PARAMETER BaselineDir
    视觉基准目录（默认 docs/screens/accept_20261122，禁止改动）。

.PARAMETER SkipCompile
    跳过 Dart CLI 编译/安装阶段（基线轮使用）。

.PARAMETER SkipShots
    跳过 renpy test vn3cap 截图阶段（只跑 lint + 已有候选图比对时使用）。

.PARAMETER Install
    编译后把产物 --install 进真实 game/（契约第 4 节；终验按统筹方指令开启）。

.PARAMETER Force
    安装时绕过清单守卫（对应 CLI --force）。

.PARAMETER ReportPath
    markdown 报告输出路径。

.PARAMETER CliProject
    project.fluff.json 路径（编译阶段用）。

.PARAMETER RenpyExe / DartExe
    工具链可执行文件路径（默认按契约口径）。

.PARAMETER KeepTemp
    保留临时工程目录便于排查（默认跑完清理）。

.EXAMPLE
    # 基线轮：跳过编译，lint + 截图到基线目录 + 比对 + 基线报告
    .\fluff_verify.ps1 -SkipCompile `
        -ShotDir "L:\AI\FurryVN\VN3_光蚀之处\docs\screens\_verify_baseline_20261122" `
        -ReportPath "L:\AI\FurryVN\VN3_光蚀之处\docs\reports\验收工具链基线_20261122.md"
#>

[CmdletBinding()]
param(
    [string]$ProjectDir = (Split-Path -Parent (Split-Path -Parent $PSCommandPath)),
    [string]$ShotDir,
    [string]$BaselineDir,
    [switch]$SkipCompile,
    [switch]$SkipShots,
    [switch]$Install,
    [switch]$Force,
    [string]$ReportPath,
    [string]$CliProject,
    [string]$RenpyExe = "D:\renpy-8.5.3-sdk\renpy.exe",
    [string]$DartExe  = "R:\flutter\bin\dart.bat",
    [switch]$KeepTemp
)

$ErrorActionPreference = "Continue"
Set-StrictMode -Version Latest

# ---------------------------------------------------------------------------
# 路径解析
# ---------------------------------------------------------------------------
$ProjectDir = (Resolve-Path -LiteralPath $ProjectDir).Path
if (-not $BaselineDir)  { $BaselineDir  = Join-Path $ProjectDir "docs\screens\accept_20261122" }
if (-not $ShotDir)      { $ShotDir      = Join-Path $ProjectDir "docs\screens\_verify_baseline_20261122" }
if (-not $ReportPath)   { $ReportPath   = Join-Path $ProjectDir "docs\reports\验收报告_$(Get-Date -Format yyyyMMdd_HHmmss).md" }
if (-not $CliProject)   { $CliProject   = Join-Path $ProjectDir "project.fluff.json" }

$ArtifactDir = Join-Path (Split-Path -Parent $ReportPath) "artifacts"
$DiffArtDir  = Join-Path $ShotDir "_diff_art"
$DiffJson    = Join-Path $ArtifactDir "diff.json"
$LintRaw     = Join-Path $ArtifactDir "lint_raw.txt"
$TmpProj     = Join-Path $ProjectDir "tools\_tmp_proj"

foreach ($d in @($ShotDir, $ArtifactDir, (Split-Path -Parent $ReportPath))) {
    New-Item -ItemType Directory -Force -Path $d | Out-Null
}

# ---------------------------------------------------------------------------
# 记录结构
# ---------------------------------------------------------------------------
$stageResults = [System.Collections.Generic.List[object]]::new()
$stopwatchAll = [System.Diagnostics.Stopwatch]::StartNew()

function Add-Stage {
    param([string]$Name, [string]$Command, [int]$ExitCode, [double]$ElapsedSec,
          [string]$Status, [string]$Note = "")
    $stageResults.Add([pscustomobject]@{
        Name = $Name; Command = $Command; ExitCode = $ExitCode
        ElapsedSec = [math]::Round($ElapsedSec, 2); Status = $Status; Note = $Note
    }) | Out-Null
}

function Invoke-Capture {
    param(
        [string]$Exe,
        [string[]]$ArgumentList,
        [string]$OutFile,
        [string]$ErrFile,
        [int]$TimeoutSec = 300,
        [string]$WorkDir = $ProjectDir
    )
    $psi = [System.Diagnostics.ProcessStartInfo]::new()
    $psi.FileName = $Exe
    foreach ($a in $ArgumentList) { [void]$psi.ArgumentList.Add($a) }
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError  = $true
    $psi.UseShellExecute = $false
    $psi.WorkingDirectory = $WorkDir
    $proc = [System.Diagnostics.Process]::Start($psi)
    $outTask = $proc.StandardOutput.ReadToEndAsync()
    $errTask = $proc.StandardError.ReadToEndAsync()
    $timedOut = $false
    if (-not $proc.WaitForExit($TimeoutSec * 1000)) {
        $timedOut = $true
        try { $proc.Kill() } catch { }
    }
    $stdout = $outTask.Result
    $stderr = $errTask.Result
    [System.IO.File]::WriteAllText($OutFile, $stdout, [System.Text.UTF8Encoding]::new($false))
    [System.IO.File]::WriteAllText($ErrFile, $stderr, [System.Text.UTF8Encoding]::new($false))
    return [pscustomobject]@{
        ExitCode = if ($timedOut) { -1 } else { $proc.ExitCode }
        Stdout   = $stdout
        Stderr   = $stderr
        TimedOut = $timedOut
    }
}

function Get-Sha256 {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return "" }
    return (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLower()
}

# ---------------------------------------------------------------------------
# 阶段 1：Dart CLI 编译 / 安装（可选）
# ---------------------------------------------------------------------------
$compileStatus = "skipped"
$compileExit = $null
$compileNote = ""
if (-not $SkipCompile) {
    $cli = "L:\AI\FurryVN\FluffVN\fluffvn_app\tool\fluff_compile.dart"
    $compileCmdLine = "$DartExe run $cli --project $CliProject --out `"$ProjectDir\build\game`" --json"
    if ($Install) { $compileCmdLine += " --install `"$ProjectDir\game`"" }
    if ($Force)   { $compileCmdLine += " --force" }

    if (-not (Test-Path -LiteralPath $cli)) {
        $compileStatus = "skipped_missing"
        $compileNote = "CLI 编译器不存在：$cli（契约第 4 节；本轮不阻断基线）"
        Add-Stage "compile" $compileCmdLine 0 0 "skipped_missing" $compileNote
        Write-Warning $compileNote
    }
    else {
        $cliArgs = @("run", $cli, "--project", $CliProject, "--out", (Join-Path $ProjectDir "build\game"), "--json")
        if ($Install) { $cliArgs += @("--install", (Join-Path $ProjectDir "game")) }
        if ($Force)   { $cliArgs += "--force" }
        $sw = [System.Diagnostics.Stopwatch]::StartNew()
        $r = Invoke-Capture -Exe $DartExe -ArgumentList $cliArgs `
            -OutFile (Join-Path $ArtifactDir "compile_stdout.txt") `
            -ErrFile (Join-Path $ArtifactDir "compile_stderr.txt") -TimeoutSec 300
        $sw.Stop()
        $compileExit = $r.ExitCode
        $compileStatus = if ($r.ExitCode -eq 0) { "ok" } else { "failed" }
        $compileNote = if ($r.TimedOut) { "超时被杀" } else { "" }
        Add-Stage "compile" $compileCmdLine $r.ExitCode $sw.Elapsed.TotalSeconds $compileStatus $compileNote
    }
}
else {
    Add-Stage "compile" "(已跳过 -SkipCompile)" 0 0 "skipped" "基线轮不调用 CLI"
}

# ---------------------------------------------------------------------------
# 阶段 2：renpy lint
# ---------------------------------------------------------------------------
$lintCmdLine = "`"$RenpyExe`" `"$ProjectDir`" lint"
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$lint = Invoke-Capture -Exe $RenpyExe -ArgumentList @($ProjectDir, "lint") `
    -OutFile $LintRaw -ErrFile (Join-Path $ArtifactDir "lint_stderr.txt") -TimeoutSec 300
$sw.Stop()

$lintText = $lint.Stdout
if ([string]::IsNullOrWhiteSpace($lintText)) { $lintText = $lint.Stderr }
$lintLines = $lintText -split "`r?`n"
$errorLines = @($lintLines | Where-Object { $_ -match "(?i)\berror\b" })
$warningLines = @($lintLines | Where-Object { $_ -match "(?i)\bwarning\b" })
$lintStatus = if ($lint.ExitCode -eq 0 -and $errorLines.Count -eq 0) { "ok" } else { "failed" }
Add-Stage "lint" $lintCmdLine $lint.ExitCode $sw.Elapsed.TotalSeconds $lintStatus `
    ("error 行数={0}，warning 行数={1}" -f $errorLines.Count, $warningLines.Count)

# ---------------------------------------------------------------------------
# 阶段 3：renpy test vn3cap（临时工程副本，截图重定向到 ShotDir）
# ---------------------------------------------------------------------------
$shotStatus = "skipped"
$shotExit = $null
$shotNote = ""
$producedShots = @()
if (-not $SkipShots) {
    # 清理并搭建临时工程
    if (Test-Path -LiteralPath $TmpProj) { Remove-Item -LiteralPath $TmpProj -Recurse -Force }
    New-Item -ItemType Directory -Force -Path (Join-Path $TmpProj "game") | Out-Null

    $realGame = Join-Path $ProjectDir "game"
    # 纯资产目录用 junction（不写回真实目录）
    foreach ($d in @("audio", "fonts", "gui", "images", "libs")) {
        $src = Join-Path $realGame $d
        $link = Join-Path $TmpProj "game\$d"
        if (Test-Path -LiteralPath $src) {
            New-Item -ItemType Junction -Path $link -Target $src | Out-Null
        }
    }
    # 源码目录复制到临时副本（避免 .rpyc 写回真实 game/）
    foreach ($d in @("core", "ui")) {
        $src = Join-Path $realGame $d
        if (Test-Path -LiteralPath $src) {
            Copy-Item -LiteralPath $src -Destination (Join-Path $TmpProj "game\$d") -Recurse
        }
    }
    # 顶层文件复制，排除验收驱动本身
    Get-ChildItem -LiteralPath $realGame -File |
        Where-Object { $_.Name -notlike "zz_accept_cap.*" } |
        ForEach-Object { Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $TmpProj "game") }

    # 修改副本里的 screenshot_directory 为绝对候选目录（原件不动）
    $capSrc = Join-Path $realGame "zz_accept_cap.rpy"
    $capDst = Join-Path $TmpProj "game\zz_accept_cap.rpy"
    $capText = [System.IO.File]::ReadAllText($capSrc, [System.Text.UTF8Encoding]::new($false))
    $shotFwd = $ShotDir -replace '\\', '/'
    $capText = [regex]::Replace(
        $capText,
        '_test\.screenshot_directory\s*=\s*"[^"]*"',
        "_test.screenshot_directory = `"$shotFwd`""
    )
    [System.IO.File]::WriteAllText($capDst, $capText, [System.Text.UTF8Encoding]::new($false))

    $savedir = Join-Path $TmpProj "saves"
    $shotCmdLine = "`"$RenpyExe`" `"$TmpProj`" test vn3cap --overwrite-screenshots --savedir `"$savedir`""
    $sw = [System.Diagnostics.Stopwatch]::StartNew()
    $shot = Invoke-Capture -Exe $RenpyExe -ArgumentList @(
        $TmpProj, "test", "vn3cap", "--overwrite-screenshots", "--savedir", $savedir
    ) -OutFile (Join-Path $ArtifactDir "shots_stdout.txt") `
      -ErrFile (Join-Path $ArtifactDir "shots_stderr.txt") -TimeoutSec 300
    $sw.Stop()
    $shotExit = $shot.ExitCode
    $producedShots = @(Get-ChildItem -LiteralPath $ShotDir -Filter "*.png" -File | Sort-Object Name)
    $shotStatus = if ($shot.ExitCode -eq 0 -and $producedShots.Count -gt 0) { "ok" } else { "failed" }
    $shotNote = if ($shot.TimedOut) { "超时被杀" } else { "落图 $($producedShots.Count) 张" }
    Add-Stage "shots" $shotCmdLine $shot.ExitCode $sw.Elapsed.TotalSeconds $shotStatus $shotNote

    if (-not $KeepTemp) {
        if (Test-Path -LiteralPath $TmpProj) {
            # 先单独移除 junction（rmdir 只删链接，不触达目标），再清剩余临时文件
            Get-ChildItem -LiteralPath (Join-Path $TmpProj "game") -Directory -Force -ErrorAction SilentlyContinue |
                Where-Object { $_.LinkType -eq "Junction" } |
                ForEach-Object { cmd /c rmdir "`"$($_.FullName)`"" | Out-Null }
            Remove-Item -LiteralPath $TmpProj -Recurse -Force -ErrorAction SilentlyContinue
        }
    }
}
else {
    Add-Stage "shots" "(已跳过 -SkipShots)" 0 0 "skipped" "不跑 renpy test"
}

# ---------------------------------------------------------------------------
# 阶段 4：像素比对
# ---------------------------------------------------------------------------
$diffCmdLine = "python `"$PSScriptRoot\img_diff.py`" --baseline `"$BaselineDir`" --candidate `"$ShotDir`" --json `"$DiffJson`" --art-dir `"$DiffArtDir`""
$sw = [System.Diagnostics.Stopwatch]::StartNew()
$diff = Invoke-Capture -Exe "python" -ArgumentList @(
    (Join-Path $PSScriptRoot "img_diff.py"),
    "--baseline", $BaselineDir,
    "--candidate", $ShotDir,
    "--json", $DiffJson,
    "--art-dir", $DiffArtDir
) -OutFile (Join-Path $ArtifactDir "diff_stdout.txt") `
  -ErrFile (Join-Path $ArtifactDir "diff_stderr.txt") -TimeoutSec 300
$sw.Stop()
$diffStatus = if ($diff.ExitCode -eq 0) { "ok" } else { "failed" }
Add-Stage "diff" $diffCmdLine $diff.ExitCode $sw.Elapsed.TotalSeconds $diffStatus $diff.Stdout.Trim()

$diffReport = $null
if (Test-Path -LiteralPath $DiffJson) {
    $diffReport = Get-Content -LiteralPath $DiffJson -Raw -Encoding UTF8 | ConvertFrom-Json
}

# ---------------------------------------------------------------------------
# 阶段 5：汇总报告
# ---------------------------------------------------------------------------
$stopwatchAll.Stop()
$totalSec = [math]::Round($stopwatchAll.Elapsed.TotalSeconds, 2)

$baselinePngs = @(Get-ChildItem -LiteralPath $BaselineDir -Filter "*.png" -File -ErrorAction SilentlyContinue | Sort-Object Name)
$candidatePngs = @(Get-ChildItem -LiteralPath $ShotDir -Filter "*.png" -File -ErrorAction SilentlyContinue | Sort-Object Name)

$sb = [System.Text.StringBuilder]::new()
function W { param([string]$Line) [void]$sb.AppendLine($Line) }

W "# VN3《光蚀之处》验收工具链基线报告"
W ""
W "- 生成时间：$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss zzz')"
W "- 工程目录：``$ProjectDir``"
W "- 视觉基准：``$BaselineDir``（只读对照，未改动）"
W "- 候选截图：``$ShotDir``"
W "- 工装脚本：``$PSCommandPath``"
W "- 比对工具：``$PSScriptRoot\img_diff.py``"
W "- 总耗时：**$totalSec s**"
W ""

W "## 1. 阶段执行结果"
W ""
W "| 阶段 | 命令原文 | 退出码 | 耗时(s) | 状态 | 备注 |"
W "|---|---|---:|---:|---|---|"
foreach ($s in $stageResults) {
    W ("| {0} | ``{1}`` | {2} | {3} | {4} | {5} |" -f $s.Name, ($s.Command -replace "\|", "\|"), $s.ExitCode, $s.ElapsedSec, $s.Status, ($s.Note -replace "\|", "\|"))
}
W ""

W "## 2. Lint 结果"
W ""
W "- 退出码：**$($lint.ExitCode)**"
W "- error 行数：**$($errorLines.Count)**；warning 行数：**$($warningLines.Count)**"
W "- 原始输出文件：``$LintRaw``（sha256：$(Get-Sha256 $LintRaw)）"
W ""
W "### lint 原文"
W ""
W "``````"
W $lintText.TrimEnd()
W "``````"
W ""

W "## 3. 候选截图清单"
W ""
W "共 $($candidatePngs.Count) 张："
W ""
W "| 文件名 | 字节数 | sha256 |"
W "|---|---:|---|"
foreach ($f in $candidatePngs) {
    W ("| {0} | {1} | `{2}` |" -f $f.Name, $f.Length, (Get-Sha256 $f.FullName))
}
W ""

W "## 4. 逐屏像素比对"
W ""
if ($diffReport) {
    $o = $diffReport.overall
    W "- 配对成功：**$($o.paired)**；基准缺候选：$($o.baseline_only.Count)；候选多出：$($o.candidate_only.Count)"
    W "- 整体一致度：**$($o.consistency_pct)%**；整体 mean_abs：$($o.mean_abs)；max_diff：$($o.max_diff)；差异像素比例：$($o.diff_pixel_ratio)"
    W ""
    W "| 屏 | mean_abs | max_diff | 差异像素比例 | 一致度% | 状态 | 拼图 | 热图 |"
    W "|---|---:|---:|---:|---:|---|---|---|"
    foreach ($s in $diffReport.screens) {
        W ("| {0} | {1} | {2} | {3} | {4} | {5} | {6} | {7} |" -f `
            $s.name, $s.mean_abs, $s.max_diff, $s.diff_pixel_ratio, $s.consistency_pct, `
            $s.status, $s.pair_art, $s.heat_art)
    }
    if ($o.baseline_only.Count -gt 0) {
        W ""
        W "### 基准有、候选缺失"
        foreach ($n in $o.baseline_only) { W "- $n" }
    }
    if ($o.candidate_only.Count -gt 0) {
        W ""
        W "### 候选多出"
        foreach ($n in $o.candidate_only) { W "- $n" }
    }
}
else {
    W "> 未生成 diff.json（比对阶段失败，见上）。"
}
W ""

W "## 5. 基准文件哈希（只读对照）"
W ""
W "| 文件名 | 字节数 | sha256 |"
W "|---|---:|---|"
foreach ($f in $baselinePngs) {
    W ("| {0} | {1} | `{2}` |" -f $f.Name, $f.Length, (Get-Sha256 $f.FullName))
}
W ""

W "## 6. 遇到的问题与结论"
W ""
W "### 6.1 口径说明与已知偏差"
W ""
W "- 分辨率口径：基准与候选若尺寸不一致，img_diff 按口径将候选等比缩放到基准尺寸后再算指标，差异像素含缩放与字体抗锯齿伪影；并排拼图用于目视核对控件/文案/位置是否对应。"
if ($diffReport) {
    $sizeMismatch = @($diffReport.screens | Where-Object { $_.resized })
    if ($sizeMismatch.Count -gt 0) {
        $b0 = $diffReport.screens[0].baseline_size
        $c0 = $diffReport.screens[0].candidate_size
        W ("  - 本轮实测：基准 {0}×{1}，候选 {2}×{3}（{4}/{5} 屏发生缩放对齐）。" -f $b0[0], $b0[1], $c0[0], $c0[1], $sizeMismatch.Count, $diffReport.screens.Count)
    }
}
if ($SkipCompile) {
    W "- 编译阶段：本轮 -SkipCompile（CLI fluff_compile.dart 未就绪或按基线安排跳过），比对对象为当前工程 game/ 现有产物；终验轮由 CLI 编译/安装后复测。"
}
W "- 截图隔离：本轮候选落图全部在候选目录内，accept_20261122 基准目录未被写入、覆盖、移动或改名。"
W ""
$problems = @()
if ($lint.ExitCode -ne 0) { $problems += "lint 退出码非 0（$($lint.ExitCode)），需查 lint 原文。" }
if ($errorLines.Count -gt 0) { $problems += "lint 检出 $($errorLines.Count) 行 error 文本。" }
if ($shotStatus -eq "failed") { $problems += "截图阶段失败或落图为空，见 shots_stdout/stderr。" }
if ($diffReport -and $diffReport.overall.baseline_only.Count -gt 0) {
    $problems += "存在基准屏未在候选中复现：$($diffReport.overall.baseline_only -join "、")。"
}
if ($problems.Count -eq 0) {
    W "- 本轮未阻断性问题。"
}
else {
    foreach ($p in $problems) { W "- $p" }
}
W ""
if ($diffReport) {
    W ("**结论**：工装可跑；当前工程与验收截图整体一致度 **{0}%**（配对 {1} 屏）。" -f `
        $diffReport.overall.consistency_pct, $diffReport.overall.paired)
}
else {
    W "**结论**：比对未完成，结论待复测。"
}
W ""

[System.IO.File]::WriteAllText($ReportPath, $sb.ToString(), [System.Text.UTF8Encoding]::new($false))
Write-Host "[fluff_verify] report -> $ReportPath"
Write-Host "[fluff_verify] total $totalSec s; lint=$lintStatus shots=$shotStatus diff=$diffStatus"
