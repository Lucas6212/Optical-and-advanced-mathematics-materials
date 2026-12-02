$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
$pages = @(
  'https://phys.libretexts.org/Bookshelves/Optics/Geometric_Optics_%28Tatum%29/01%253A_Reflection_and_Refraction/1.06%253A_Refraction_by_a_Prism'
)
foreach ($p in $pages) {
  try {
    $resp = Invoke-WebRequest -Uri $p -TimeoutSec 60 -UseBasicParsing -Headers @{ 'User-Agent' = $UA }
    $c = $resp.Content
    Write-Output ("PAGE OK length=" + $c.Length)
    $ms = [regex]::Matches($c, '(?i)src\s*=\s*["'']([^"'']+)["'']')
    $seen = @{}
    foreach ($m in $ms) {
      $src = $m.Groups[1].Value
      if ($src -notmatch '\.(png|jpe?g|gif|svg)') { continue }
      if ($src -match 'logo|icon|badge|avatar|spinner') { continue }
      if ($seen.ContainsKey($src)) { continue }
      $seen[$src] = 1
      Write-Output ("IMG: " + $src)
    }
  } catch { Write-Output ("ERR: " + $_.Exception.Message) }
}
