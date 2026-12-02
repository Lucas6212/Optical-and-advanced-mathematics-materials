<#
    sync-content.ps1
    作用：把两个 Obsidian 库镜像进本项目的 content 目录，再按需构建并发布。

    用法（在项目根目录）：
        .\sync-content.ps1              # 只镜像内容，不构建
        .\sync-content.ps1 -Publish     # 镜像 + 构建 + 推送到 GitHub

    说明：
    - 源库里的笔记不会被改动，本脚本只单向写入 content。
    - .obsidian / .smart-env / .cowork-temp / .stfolder / .trash 属于编辑器与同步缓存，不进仓库。
    - 光学库下的 scripts\_backup* 是历史备份，不进仓库。
#>
param(
    [switch]$Publish
)

$ErrorActionPreference = "Stop"

$project = $PSScriptRoot
$content = Join-Path $project "content"

$pairs = @(
    @{ Name = "数学"; Source = "E:\快速传输\高等数学" }
    @{ Name = "光学"; Source = "E:\快速传输\839-波动光学与激光原理" }
)

$excludeDirs = @(".obsidian", ".smart-env", ".cowork-temp", ".stfolder", ".trash")

foreach ($p in $pairs) {
    $src = $p.Source
    $dst = Join-Path $content $p.Name
    if (-not (Test-Path -LiteralPath $src)) {
        throw "找不到源目录：$src"
    }
    Write-Host "同步  $src"
    Write-Host "   -> $dst"
    robocopy $src $dst /MIR /XD @excludeDirs /NFL /NDL /NJH /NP /R:1 /W:1 | Out-Null
    if ($LASTEXITCODE -ge 8) {
        throw "robocopy 复制失败（退出码 $LASTEXITCODE）：$src"
    }
}

# 光学库的脚本备份目录不发布
$scripts = Join-Path $content "光学\scripts"
if (Test-Path -LiteralPath $scripts) {
    Get-ChildItem -LiteralPath $scripts -Force |
        Where-Object { $_.Name -like "_backup*" } |
        Remove-Item -Recurse -Force
}

$files = Get-ChildItem -LiteralPath $content -Recurse -File -Force
Write-Host ("内容就绪：{0} 个文件，{1:N1} MB" -f $files.Count, (($files | Measure-Object Length -Sum).Sum / 1MB))

if ($Publish) {
    $env:NODE_OPTIONS = "--max-old-space-size=8192"
    Write-Host "开始构建..."
    npx quartz build
    if ($LASTEXITCODE -ne 0) { throw "构建失败" }
    Write-Host "开始推送..."
    npx quartz sync
}
