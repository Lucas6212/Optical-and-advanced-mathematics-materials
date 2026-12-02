$root = 'E:\快速传输\839-波动光学与激光原理'
Set-Location $root
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$prof = 'C:\Users\Administrator\AppData\Local\Temp\edge_pv2'
$name = 'fig-14-baby-inversion.svg'
$src = (Resolve-Path (Join-Path 'figures' $name)).Path
$u = ([uri]$src).AbsoluteUri
$html = '<!DOCTYPE html><html><head><meta charset="utf-8"><style>html,body{margin:0;padding:0;background:#fff;overflow:hidden}img{display:block;width:720px}</style></head><body><img src="' + $u + '"></body></html>'
$hp = Join-Path $root 'scripts\_pv14.html'
Set-Content -LiteralPath $hp -Value $html -Encoding utf8
$hu = ([uri]$hp).AbsoluteUri
$out = Join-Path $root 'scripts\_pv14.png'
& $edge --headless=new --disable-gpu --user-data-dir=$prof --screenshot=$out --window-size=780,600 $hu 2>$null | Out-Null
Write-Output ($out + ' -> ' + (Test-Path $out))

