# 编译 LIGHTROT 自愈启动器（Windows）
# 用法：在 PowerShell 中执行本脚本，参数为输出目录（游戏根目录）。
param(
    [Parameter(Mandatory = $true)]
    [string]$OutputDir
)

$ErrorActionPreference = 'Stop'
$csc = 'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe'
$src = Join-Path $PSScriptRoot 'LightrotLauncher.cs'
$out = Join-Path $OutputDir 'Lightrot-Launcher.exe'
$proj = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$icon = Join-Path $proj 'icon.ico'

if (-not (Test-Path -LiteralPath $csc)) { throw "找不到 csc.exe：$csc" }
if (-not (Test-Path -LiteralPath $src)) { throw "找不到源码：$src" }

$args = @('/nologo', '/target:winexe', '/optimize+', "/out:$out", '/r:System.Windows.Forms.dll')
if (Test-Path -LiteralPath $icon) { $args += "/win32icon:$icon" }
$args += $src

& $csc @args
if ($LASTEXITCODE -ne 0) { throw "编译失败，退出码 $LASTEXITCODE" }

Write-Host "已生成：$out"
