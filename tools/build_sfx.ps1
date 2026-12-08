# build_sfx.ps1
# ---------------------------------------------------------------------------
# 用 Bandizip SFX 把打包好的 win 目录做成双击自解压 Setup exe。
# 已在 1.28.17 基线载荷上验证：①生成 exe ②stub GUI 自解压出完整目录树
# ③解出的 game/scripts.rpa 可读出版本串（验证记录见
#   qa\build_readiness_1.28.30_*.md 附录 SFX 段）。
#
# 用法：
#   pwsh tools\build_sfx.ps1 `
#     -PayloadDir "release\...\LIGHTROT-1.28.30-Beta-win" `
#     -OutExe     "release\...\LIGHTROT-Setup-1.28.30.exe" `
#     -VerifyExtract
#
# 注意：
#   - PayloadDir 的目录名会成为归档根目录；1.28.30 必须命名
#     LIGHTROT-1.28.30-Beta-win（与 build_config.directory_name 一致）。
#   - -VerifyExtract 用 Bandizip 引擎通道解包到临时目录做结构/版本串探针，
#     不等同 stub GUI；stub GUI 行为以 1.28.17 基线实测为准（目标路径 +
#     Overwrite + Start 按钮，进度 100/100 后完成）。
#   - 备选打包器：Inno Setup 7（ISCC.exe 已装），需另写 .iss；本轮未验证，
#     仅作 Bandizip SFX 不可用时的退路。
# ---------------------------------------------------------------------------
param(
    [Parameter(Mandatory = $true)][string]$PayloadDir,
    [Parameter(Mandatory = $true)][string]$OutExe,
    [string]$Bz = 'C:\Program Files\Bandizip\bz.exe',
    [string]$Stub = 'C:\Program Files\Bandizip\bdzsfx.x86.sfx',
    [switch]$VerifyExtract
)

$ErrorActionPreference = 'Stop'

if (-not (Test-Path $Bz))    { throw "Bandizip bz.exe 不存在: $Bz" }
if (-not (Test-Path $Stub))  { throw "SFX stub 不存在: $Stub" }
if (-not (Test-Path $PayloadDir)) { throw "载荷目录不存在: $PayloadDir" }

$outParent = Split-Path $OutExe -Parent
if ($outParent -and -not (Test-Path $outParent)) { New-Item -ItemType Directory -Force -Path $outParent | Out-Null }

Write-Host "[1/3] 生成 SFX exe: $OutExe"
& $Bz c -r -fmt:exe -sfx:"$Stub" "$OutExe" "$PayloadDir"
if ($LASTEXITCODE -ne 0) { throw "Bandizip 打包失败，exit=$LASTEXITCODE" }

Write-Host "[2/3] 归档清单校验:"
& $Bz l "$OutExe"
if ($LASTEXITCODE -ne 0) { throw "归档清单读取失败，exit=$LASTEXITCODE" }

if ($VerifyExtract) {
    $probe = Join-Path $env:TEMP ("sfx_probe_" + [guid]::NewGuid().ToString('N').Substring(0, 8))
    New-Item -ItemType Directory -Force -Path $probe | Out-Null
    Write-Host "[3/3] 探针解包到: $probe"
    & $Bz x -aoa -o:"$probe" "$OutExe"
    if ($LASTEXITCODE -ne 0) { throw "探针解包失败，exit=$LASTEXITCODE" }

    # 结构核对：根目录、game/、game/scripts.rpa 必须存在
    $root = Get-ChildItem $probe -Directory | Select-Object -First 1
    if (-not $root) { throw "探针解包后无根目录" }
    $rpa = Join-Path $root.FullName 'game\scripts.rpa'
    if (-not (Test-Path $rpa)) { throw "探针内未找到 game\scripts.rpa: $rpa" }
    Write-Host "      根目录: $($root.Name)"
    Write-Host "      scripts.rpa: $((Get-Item $rpa).Length) B"

    # 版本串核对（二进制正则；期望 1.28.30-Beta）
    $bytes = [System.IO.File]::ReadAllBytes($rpa)
    $text = [System.Text.Encoding]::ASCII.GetString($bytes)
    $vers = [regex]::Matches($text, '1\.28\.\d+(?:-Beta)?') | ForEach-Object { $_.Value } | Sort-Object -Unique
    Write-Host "      rpa 内版本串: $($vers -join ', ')"
    if ($vers -notcontains '1.28.30-Beta') {
        Write-Warning "警告：rpa 内未检出 1.28.30-Beta，确认源码版本串已重编译进 scripts.rpa"
    }
}

Write-Host "DONE: $OutExe"
