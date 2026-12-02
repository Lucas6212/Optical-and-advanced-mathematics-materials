$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
$pages = @(
  'https://www.physics.unlv.edu/~jeffery/astro/optics/refraction_prism.html',
  'https://www.physics.unlv.edu/~jeffery/astro/optics/refraction_prism_2.html'
)
foreach ($p in $pages) {
  try {
    $html = Invoke-WebRequest -Uri $p -TimeoutSec 45 -Headers @{ 'User-Agent' = $UA }
    Write-Output "=== PAGE: $p ==="
    $imgs = $html.Images | Where-Object { $_.src }
    foreach ($img in $imgs) {
      $src = $img.src
      if ($src -notmatch '^https?://') {
        $base = [uri]$p
        $src = [uri]::new($base, $src).AbsoluteUri
      }
      Write-Output ("  IMG: " + $src)
    }
  } catch { Write-Output ("ERR [" + $p + "]: " + $_.Exception.Message) }
}
