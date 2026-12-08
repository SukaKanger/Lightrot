# ============================================================================
# SUPERSEDED by 1.28.21 -- superseded by 1.28.21, kept for rollback.
# 本旧脚本已被 1.28.21 版本取代；活跃脚本: build_1.28.21_master.ps1。
# 本文件仅作回滚留档, 禁止在出包流程中调用; 内部版本串保持 1.28.19 原样未改。
# ============================================================================
# build_1.28.19_master.ps1
# ---------------------------------------------------------------------------
# 1.28.19-Beta 主打包脚本（放行后执行；预热阶段不跑）。
#
# 阶段：Pre 门禁 -> distribute(win+linux) -> android_build -> 整理改名
#       -> SFX 重建 -> Linux zip 权限修复 -> SHA256 旁证 -> Post 门禁
#
# 硬性约束：
#   - 任一阶段失败即停（exit 1），不 --force、不覆盖已有产物。
#   - 不跑 mac / ios；不联网上传（itch 推送在独立发布步骤）。
#   - SDK 写死 8.5.2；Android SDK 写死 R 盘。
#
# 用法（放行后）：
#   pwsh tools\build_1.28.19_master.ps1
#   pwsh tools\build_1.28.19_master.ps1 -Destination "<另一目录>"
# ---------------------------------------------------------------------------
param(
    [string]$Destination = 'L:\AI\FurryVN\VN3_光蚀之处\release\publish_20261128_0520_1.28.19'
)

$ErrorActionPreference = 'Stop'

# ---- 固定路径与环境 ----
$PROJ     = 'L:\AI\FurryVN\VN3_光蚀之处'
$SDK      = 'D:\renpy-8.5.2-sdk'
$PY       = Join-Path $SDK 'lib\py3-windows-x86_64\python.exe'
$RENPY_PY = Join-Path $SDK 'renpy.py'
$RENPY    = Join-Path $SDK 'renpy.exe'
$TOOLS    = Join-Path $PROJ 'tools'
$LOG_DIR  = Join-Path $PROJ 'qa\p0_logs'

$env:JAVA_HOME        = 'C:\Program Files\Eclipse Adoptium\jdk-21.0.8.9-hotspot\'
$env:PATH             = "$env:JAVA_HOME\bin;$env:PATH"
$env:ANDROID_HOME     = 'R:\soft\android202422\sdk_home'
$env:ANDROID_SDK_ROOT = 'R:\soft\android202422\sdk_home'

$EXPECT_VERSION = '1.28.19-Beta'
$Canonical = @(
    'LIGHTROT-1.28.19.apk',
    'LIGHTROT-Setup-1.28.19.exe',
    'LIGHTROT-Linux-1.28.19.zip',
    'LIGHTROT-Fanpack.zip'
)

function Step([string]$Name, [scriptblock]$Action) {
    Write-Host "`n===== $Name ====="
    & $Action
    if ($LASTEXITCODE -ne 0) { throw "阶段失败：$Name（exit=$LASTEXITCODE）" }
    Write-Host "----- $Name OK -----"
}

function Assert-NoCanonical {
    foreach ($f in $Canonical) {
        if (Test-Path (Join-Path $Destination $f)) {
            throw "目标产物已存在，禁止覆盖: $f（如需重跑请换带后缀的新目录）"
        }
    }
}

# ---- 0. 目录与前置检查 ----
# 桌面 1.28.17 参考包为用户自存只读件，禁止作为 destination
if ($Destination -like '*Desktop*' -or $Destination -like '*LIGHTROT-1.28.17*') {
    throw "destination 指向桌面参考/旧版目录，禁止出包: $Destination"
}
if (-not (Test-Path $Destination)) { New-Item -ItemType Directory -Force -Path $Destination | Out-Null }
Assert-NoCanonical
New-Item -ItemType Directory -Force -Path $LOG_DIR | Out-Null
$staging = Join-Path $Destination '_staging'
New-Item -ItemType Directory -Force -Path $staging | Out-Null

# ---- 1. Pre 门禁（lint / zzqa 移出 / 版本串一致）----
Step '1. Pre 门禁' {
    & (Join-Path $TOOLS 'gate_1.28.19.ps1') -Phase Pre -Destination $Destination
}

# ---- 2. distribute：win + linux 分开打包（禁止 mac；--no-update 对齐 1.28.17 基线产物形态）----
$ts = Get-Date -Format 'yyyyMMdd_HHmmss'

function Invoke-Distribute([string]$Pkg) {
    $log = Join-Path $LOG_DIR "distribute_1.28.19_${Pkg}_$ts.log"
    for ($attempt = 1; $attempt -le 2; $attempt++) {
        Write-Host "  [$Pkg] 尝试 $attempt -> $log"
        # distribute/android_build 命令由 launcher/game 注册，basedir 必须指向 SDK，工程目录作位置参数
        & $PY $RENPY_PY $SDK distribute $PROJ --package $Pkg --no-update --destination $Destination *> $log
        if ($LASTEXITCODE -eq 0) { return }
        Write-Host "  [$Pkg] attempt $attempt exit=$LASTEXITCODE，3s 后重试"
        Start-Sleep -Seconds 3
    }
    throw "distribute $Pkg 两次均失败，见 $log"
}

Step '2a. distribute win'  { Invoke-Distribute 'win' }
Step '2b. distribute linux' { Invoke-Distribute 'linux' }

# ---- 3. android_build（单实例）----
$apkLog = Join-Path $LOG_DIR "android_build_1.28.19_$ts.log"
Step '3. android_build' {
    # 清上一轮 SDK tmp 残留（单实例规则）
    $tmpProj = Join-Path $SDK 'tmp\VN3_光蚀之处'
    if (Test-Path $tmpProj) { Remove-Item -LiteralPath $tmpProj -Recurse -Force }
    & $PY $RENPY_PY $SDK android_build $PROJ --destination $Destination *> $apkLog
}

# ---- 4. 定位原始产物并改名为固定四文件（不覆盖）----
Step '4. 产物定位与改名' {
    # 4.1 APK
    $srcApk = Get-ChildItem $Destination -Filter '*.apk' -File | Select-Object -First 1
    if (-not $srcApk) { throw '未找到 android_build 产出的 apk' }
    $dstApk = Join-Path $Destination 'LIGHTROT-1.28.19.apk'
    if (Test-Path $dstApk) { throw '目标 APK 已存在，禁止覆盖' }
    Move-Item $srcApk.FullName $dstApk

    # 4.2 win zip（供 SFX 解包；不直接作为交付 zip）
    $srcWin = Get-ChildItem $Destination -Filter '*-win.zip' -File | Select-Object -First 1
    if (-not $srcWin) { throw '未找到 win.zip' }

    # 4.3 linux tar.bz2（待重打包为 zip）
    $srcLtb = Get-ChildItem $Destination -Filter '*-linux.tar.bz2' -File | Select-Object -First 1
    if (-not $srcLtb) { throw '未找到 linux.tar.bz2' }

    # 4.4 fanpack（独立通道预出；缺则 Post 门禁报 FAIL）
    $fanpack = Get-ChildItem $Destination -Filter '*Fanpack*' -File | Select-Object -First 1
    if ($fanpack) {
        $dstFp = Join-Path $Destination 'LIGHTROT-Fanpack.zip'
        if (-not (Test-Path $dstFp)) { Move-Item $fanpack.FullName $dstFp }
    }

    # 暂存原始产物路径供后续阶段使用
    $script:SrcWin = $srcWin.FullName
    $script:SrcLtb  = $srcLtb.FullName
}

# ---- 5. SFX 重建（Bandizip）----
Step '5. Windows Setup SFX 重建' {
    # 5.1 解 win.zip 到 staging
    $winStage = Join-Path $staging 'win_tree'
    if (Test-Path $winStage) { Remove-Item $winStage -Recurse -Force }
    New-Item -ItemType Directory -Force -Path $winStage | Out-Null
    Expand-Archive -LiteralPath $script:SrcWin -DestinationPath $winStage -Force
    $winTree = Get-ChildItem $winStage -Directory | Select-Object -First 1
    if (-not $winTree) { throw 'win.zip 解包后无根目录' }

    $setupExe = Join-Path $Destination 'LIGHTROT-Setup-1.28.19.exe'
    if (Test-Path $setupExe) { throw '目标 Setup exe 已存在，禁止覆盖' }
    & (Join-Path $TOOLS 'build_sfx.ps1') -PayloadDir $winTree.FullName -OutExe $setupExe -VerifyExtract
    if ($LASTEXITCODE -ne 0) { throw 'SFX 构建失败' }
}

# ---- 6. Linux tar.bz2 -> zip -> 修可执行位 ----
Step '6. Linux zip 重建与权限修复' {
    $linStage = Join-Path $staging 'linux_tree'
    if (Test-Path $linStage) { Remove-Item $linStage -Recurse -Force }
    New-Item -ItemType Directory -Force -Path $linStage | Out-Null

    # 6.1 解 tar.bz2（Python tarfile，避免 bsdtar 差异）
    $unzipCode = @"
import tarfile, os, sys
with tarfile.open(sys.argv[1], 'r:bz2') as t:
    t.extractall(sys.argv[2])
"@
    & $PY -c $unzipCode $script:SrcLtb $linStage
    if ($LASTEXITCODE -ne 0) { throw 'linux.tar.bz2 解压失败' }

    # 6.2 打成临时 zip（权限随后由修复脚本统一设定）
    $linTree = Get-ChildItem $linStage -Directory | Select-Object -First 1
    if (-not $linTree) { throw 'linux 解包后无根目录' }
    $rawZip = Join-Path $staging 'linux_raw.zip'
    if (Test-Path $rawZip) { Remove-Item $rawZip -Force }
    $zipCode = @"
import zipfile, os, sys
root, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for dirpath, _, files in os.walk(root):
        for fn in files:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, os.path.dirname(root)).replace(os.sep, '/')
            z.write(full, rel)
"@
    & $PY -c $zipCode $linTree.FullName $rawZip
    if ($LASTEXITCODE -ne 0) { throw 'linux 临时 zip 打包失败' }

    # 6.3 修权限并回读校验
    $fixedZip = Join-Path $Destination 'LIGHTROT-Linux-1.28.19.zip'
    if (Test-Path $fixedZip) { throw '目标 Linux zip 已存在，禁止覆盖' }
    & $PY (Join-Path $TOOLS 'fix_linux_zip_perms.py') $rawZip $fixedZip --report
    if ($LASTEXITCODE -ne 0) { throw 'Linux 权限修复/校验失败' }
}

# ---- 7. SHA256 旁证 ----
Step '7. 生成 SHA256 旁证' {
    foreach ($f in $Canonical) {
        $p = Join-Path $Destination $f
        if (-not (Test-Path $p)) { throw "缺少交付产物: $f" }
        $hash = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
        "$hash  $f" | Out-File "$p.sha256" -Encoding ascii
        Write-Host "  $f  $hash"
    }
}

# ---- 8. Post 门禁 ----
Step '8. Post 门禁（aapt / 许可 / inventory / RPA 断言）' {
    & (Join-Path $TOOLS 'gate_1.28.19.ps1') -Phase Post -Destination $Destination
}

# ---- 9. 四文件顺序校验 ----
Step '9. 交付清单与顺序校验' {
    $present = Get-ChildItem $Destination -File | Where-Object { $_.Name -in $Canonical } | ForEach-Object { $_.Name }
    foreach ($f in $Canonical) {
        if ($f -notin $present) { throw "交付清单缺: $f" }
    }
    Write-Host '  交付四文件（固定顺序）:'
    for ($i = 0; $i -lt $Canonical.Count; $i++) { Write-Host ("  {0}. {1}" -f ($i + 1), $Canonical[$i]) }
}

Write-Host "`n全部阶段完成：$Destination"
Write-Host '注意：本脚本不含上传/发布；itch 公开化按 release_runbook_1.28.19.md §4 执行。'
