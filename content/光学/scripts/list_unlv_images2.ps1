$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
$pages = @(
  'https://www.physics.unlv.edu/~jeffery/astro/optics/refraction_prism.html',
  'https://www.physics.unlv.edu/~jeffery/astro/optics/refraction_prism_2.html'
)
foreach ($p in $pages) {
  try {
    $resp = Invoke-WebRequest -Uri $p -TimeoutSec 45 -UseBasicParsing -Headers @{ 'User-Agent' = $UA }
    $c = $resp.Content
    Write-Output "=== PAGE: $p (length $($c.Length)) ==="
    $ms = [regex]::Matches($c, '(?i)src\s*=\s*["'']([^"'']+)["'']')
    foreach ($m in $ms) {
      $src = $m.Groups[1].Value
      if ($src -match '\.(png|jpe?g|gif|svg)') { Write-Output ("  IMG: " + $src) }
    }
  } catch { Write-Output ("ERR [" + $p + "]: " + $_.Exception.Message) }
}
