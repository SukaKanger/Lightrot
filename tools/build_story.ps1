# ============================================================
#  VN3《光蚀之处》正文构建链（幂等，可重复运行）
#  1. 主稿 → project.fluff.json 积木真源（tools/import_manuscript.js）
#  2. FluffVN 编译通道 → build/game/script.rpy（dart run tool/fluff_compile.dart）
#  2.5 舞台与配音接线（tools/wire_vn3_stage.py）
#  2.6 CG 素材落位（tools/stage_vn3_cg_assets.py，幂等拷贝/重采样 + 台账）
#  2.7 CG 接线（tools/wire_vn3_cg.py，show/hide/画廊解锁/结局入口黑屏）
#  3. 后处理 → game/vn3_story.rpy + 接入口 jump ch1（tools/story_postprocess.js）
#  4. Ren'Py lint → docs/reports/artifacts/lint_raw.txt
#
#  所有子进程隐藏窗口；不发布、不 push、不打包。
# ============================================================

$ErrorActionPreference = 'Stop'
$ROOT = 'L:\AI\FurryVN\VN3_光蚀之处'
$APP  = 'L:\AI\FurryVN\FluffVN\fluffvn_app'
$NODE = 'C:\Users\Administrator\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\node\node.exe'
$DART = 'R:\flutter\bin\dart.bat'
$RENPY = 'D:\renpy-8.5.3-sdk\renpy.exe'
$PY = 'C:\Users\Administrator\AppData\Local\Doubao\User Data\sandbox_runtime\bases\fa694f517e5995233c80a9a8db5212c2\python\python.exe'
$ART  = Join-Path $ROOT 'docs\reports\artifacts'
New-Item -ItemType Directory -Force -Path $ART | Out-Null

Write-Host '[1/4] 主稿导入 project.fluff.json'
& $NODE (Join-Path $ROOT 'tools\import_manuscript.js')
if ($LASTEXITCODE -ne 0) { throw 'import_manuscript.js 失败' }

Write-Host '[2/4] FluffVN 编译通道（--out，不落 game/ 故事层）'
$compileOut = Join-Path $ART 'compile_stdout.json'
$compileErr = Join-Path $ART 'compile_stderr.txt'
$p = Start-Process -FilePath $DART -ArgumentList @(
  'run', 'tool\fluff_compile.dart',
  '--project', (Join-Path $ROOT 'project.fluff.json'),
  '--out', (Join-Path $ROOT 'build\game'),
  '--json'
) -WorkingDirectory $APP -WindowStyle Hidden -Wait -PassThru `
  -RedirectStandardOutput $compileOut -RedirectStandardError $compileErr
if ($p.ExitCode -ne 0) { throw "fluff_compile.dart 退出码 $($p.ExitCode)，见 $compileErr" }
Get-Content $compileOut -Raw

Write-Host '[2.5/5] 舞台与配音接线（scene bg / vn3_focus / voice）'
& $PY (Join-Path $ROOT 'tools\wire_vn3_stage.py')
if ($LASTEXITCODE -ne 0) { throw 'wire_vn3_stage.py 失败' }

Write-Host '[2.6/5] CG 素材落位（拷贝 / fix 两张重采样 + 哈希台账）'
& $PY (Join-Path $ROOT 'tools\stage_vn3_cg_assets.py')
if ($LASTEXITCODE -ne 0) { throw 'stage_vn3_cg_assets.py 失败' }

Write-Host '[2.7/5] CG 接线（show/hide / 画廊解锁 / 结局入口黑屏）'
& $PY (Join-Path $ROOT 'tools\wire_vn3_cg.py')
if ($LASTEXITCODE -ne 0) { throw 'wire_vn3_cg.py 失败' }

Write-Host '[3/5] 后处理落地 game/vn3_story.rpy 并接入口'
& $NODE (Join-Path $ROOT 'tools\story_postprocess.js')
if ($LASTEXITCODE -ne 0) { throw 'story_postprocess.js 失败' }

Write-Host '[4/5] 生成覆盖账报告'
& $NODE (Join-Path $ROOT 'tools\coverage_report.js')
if ($LASTEXITCODE -ne 0) { throw 'coverage_report.js 失败' }

Write-Host '[5/5] Ren''Py lint'
$lintOut = Join-Path $ART 'lint_stdout.txt'
$lintErr = Join-Path $ART 'lint_stderr.txt'
Push-Location 'D:\renpy-8.5.3-sdk'
& $RENPY $ROOT lint 1> $lintOut 2> $lintErr
$lintExit = $LASTEXITCODE
Pop-Location
Start-Sleep -Seconds 2
Copy-Item $lintOut (Join-Path $ART 'lint_raw.txt') -Force
Get-Content $lintOut -Raw

$errCount = (Select-String -Path $lintOut -Pattern 'error' -AllMatches).Count
Write-Host "lint exit=$lintExit error-line=$errCount"
if ($lintExit -ne 0) { throw "Ren'Py lint 退出码 $lintExit，见 $lintOut / $lintErr" }
