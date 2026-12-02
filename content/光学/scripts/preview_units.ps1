$root = 'E:\快速传输\839-波动光学与激光原理'
Set-Location $root
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$prof = 'C:\Users\Administrator\AppData\Local\Temp\edge_pv'
$pairs = @(
  @('fig-04-baby-omegat.svg', 760, 520),
  @('fig-03-03.svg', 820, 520)
)
$i = 300
foreach ($p in $pairs) {
  $i++
  $src = (Resolve-Path (Join-Path 'figures' $p[0])).Path
  $u = ([uri]$src).AbsoluteUri
  $w = $p[1]
  $html = '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:#fff}img{display:block;width:' + $w + 'px}</style></head><body><img src="' + $u + '"></body></html>'
  $hp = Join-Path $root ('scripts\_pu' + $i + '.html')
  Set-Content -LiteralPath $hp -Value $html -Encoding utf8
  $hu = ([uri]$hp).AbsoluteUri
  $out = Join-Path $root ('scripts\_pu' + $i + '.png')
  & $edge --headless=new --disable-gpu --user-data-dir=$prof --screenshot=$out --window-size=$w,$p[2] $hu 2>$null | Out-Null
  Write-Output ($out + ' -> ' + (Test-Path $out))
}
