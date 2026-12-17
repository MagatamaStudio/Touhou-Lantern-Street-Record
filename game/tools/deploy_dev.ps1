param(
    [string]$Root = 'D:\Project\Github\类Touhou弹幕游戏'
)

# 本地开发用部署脚本：把游戏源文件复制到已下载的 Danmakufu 引擎中。
# Danmakufu ph3 [.1 pre6a open] 的脚本读取器识别 UTF-16LE 与 Shift_JIS，
# 不识别 UTF-8。本仓库的 .dnh 源文件保持 UTF-8（便于编辑），部署时转为 UTF-16LE；
# images/shotdata 等保持原样。

$game   = Join-Path $Root 'game\TSLSR'
$engine = Join-Path $Root '_danmakufu\engine\th_dnh_ph3'
$scriptRoot = [IO.Path]::GetFullPath((Join-Path $engine 'script'))

function Deploy-Tree {
    param([string]$Source, [string]$Target)
    $src = [IO.Path]::GetFullPath($Source)
    $dst = [IO.Path]::GetFullPath($Target)
    if (-not $dst.StartsWith($scriptRoot, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Refusing to deploy outside engine script directory: $dst"
    }
    if (-not (Test-Path -LiteralPath $src)) {
        throw "Source directory not found: $src"
    }
    if (Test-Path -LiteralPath $dst) {
        Remove-Item -LiteralPath $dst -Recurse -Force
    }
    New-Item -ItemType Directory -Force -Path $dst | Out-Null

    $count = 0
    Get-ChildItem -LiteralPath $src -Recurse -File -Force | ForEach-Object {
        $rel = $_.FullName.Substring($src.Length).TrimStart('\')
        $out = Join-Path $dst $rel
        $outDir = Split-Path $out -Parent
        if (-not (Test-Path -LiteralPath $outDir)) {
            New-Item -ItemType Directory -Force -Path $outDir | Out-Null
        }
        # .dnh 与「代码型 .txt」(#include 的公共实现) 都转为 UTF-16LE；
        # *shotdata.txt 是数据表保持原样（内容为 ASCII）。
        $isCode = ($_.Extension -ieq '.dnh') -or ($_.Extension -ieq '.txt' -and $_.Name -notmatch 'shotdata\.txt$')
        if ($isCode) {
            $text = Get-Content -Raw -Encoding UTF8 -LiteralPath $_.FullName
            $enc = New-Object System.Text.UnicodeEncoding($false, $true)
            [IO.File]::WriteAllText($out, $text, $enc)
        } else {
            Copy-Item -LiteralPath $_.FullName -Destination $out -Force
        }
        $count++
    }
    "deployed $count file(s): $src -> $dst"
}

# 部署完整的 TSLSR 包（Package 菜单里的入口 + 玩家 + 测试关卡）。
Deploy-Tree -Source $game -Target (Join-Path $scriptRoot 'TSLSR')

# 额外把测试自机放到引擎的 player 目录，方便用内置 Single 菜单单独测试。

# 引擎只从 script/player/ 下扫描可用自机（按 #ID 与文件名匹配），
# 所以三自机（含 Extra 用变体）也要部署到 script/player/ 对应目录。
Deploy-Tree -Source (Join-Path $game 'players\TSLSR_Reimu')   -Target (Join-Path $scriptRoot 'player\TSLSR_Reimu')
Deploy-Tree -Source (Join-Path $game 'players\TSLSR_Marisa') -Target (Join-Path $scriptRoot 'player\TSLSR_Marisa')
Deploy-Tree -Source (Join-Path $game 'players\TSLSR_Aya')    -Target (Join-Path $scriptRoot 'player\TSLSR_Aya')

# 自机公共实现：#include "../TSLSR_PlayerCommon.txt" 在 script/player/TSLSR_<自机>/ 下
# 会解析到 script/player/TSLSR_PlayerCommon.txt，所以单独放一份到 script/player/。
$commonSrc = Join-Path $game 'players\TSLSR_PlayerCommon.txt'
$commonOut = Join-Path $scriptRoot 'player\TSLSR_PlayerCommon.txt'
$commonText = Get-Content -Raw -Encoding UTF8 -LiteralPath $commonSrc
$commonEnc = New-Object System.Text.UnicodeEncoding($false, $true)
[IO.File]::WriteAllText($commonOut, $commonText, $commonEnc)
"deployed player common: $commonOut"

# 清理上一轮部署留下的旧目录（只删除本次开发自己生成的目录）。
$oldTest = Join-Path $scriptRoot 'TSLSR_Test'
if (Test-Path -LiteralPath $oldTest) {
    Remove-Item -LiteralPath $oldTest -Recurse -Force
    'removed old deployed directory: script\TSLSR_Test'
}

# 校验部署出的代码文件(.dnh 与代码型 .txt)是 UTF-16LE with BOM。
$bad = @()
$codeFiles = @()
$codeFiles += Get-ChildItem -LiteralPath (Join-Path $scriptRoot 'TSLSR') -Recurse -File -Filter '*.dnh' -ErrorAction SilentlyContinue
$codeFiles += Get-ChildItem -LiteralPath (Join-Path $scriptRoot 'TSLSR') -Recurse -File -Filter '*.txt' -ErrorAction SilentlyContinue
$codeFiles | ForEach-Object {
    if ($_.Extension -ieq '.txt' -and $_.Name -match 'shotdata\.txt$') { return }
    $b = [IO.File]::ReadAllBytes($_.FullName)
    if ($b.Length -lt 2 -or $b[0] -ne 0xFF -or $b[1] -ne 0xFE) { $bad += $_.FullName }
}
if ($bad.Count -gt 0) {
    "WARNING: deployed code file not UTF-16LE BOM:"
    $bad | ForEach-Object { "  $_" }
} else {
    "encoding ok: all deployed code files have UTF-16LE BOM"
}
