$ErrorActionPreference = 'Continue'
Set-Location 'E:\快速传输\839-波动光学与激光原理'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
if (!(Test-Path $edge)) { $edge = 'C:\Program Files\Microsoft\Edge\Application\msedge.exe' }
$prof = 'C:\Users\Administrator\AppData\Local\Temp\edge_pv'
New-Item -ItemType Directory -Force -Path $prof | Out-Null

$figs = @(
  @('fig-00A-baby-emwave.svg', 700),
  @('fig-03-baby-four.svg', 900),
  @('fig-18-baby-threshold.svg', 900),
  @('fig-spectrum-full.svg', 900)
)
$i = 0
foreach ($p in $figs) {
  $i++
  $f = $p[0]
  $w = $p[1]
  $srcPath = (Resolve-Path (Join-Path 'figures' $f)).Path
  $u = ([uri]$srcPath).AbsoluteUri
  $html = '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:#fff}img{display:block;width:' + $w + 'px}</style></head><body><img src="' + $u + '"></body></html>'
  $h = "scripts\_pv$i.html"
  Set-Content -LiteralPath $h -Value $html -Encoding utf8
  $hp = (Resolve-Path $h).Path
  $hu = ([uri]$hp).AbsoluteUri
  & $edge --headless=new --disable-gpu --user-data-dir=$prof --screenshot="scripts\_pv$i.png" --window-size=$w,600 $hu 2>$null | Out-Null
}
Get-ChildItem scripts\_pv*.png -ErrorAction SilentlyContinue | Select-Object Name, Length
