$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
$p = 'https://phys.libretexts.org/Bookshelves/Optics/Geometric_Optics_%28Tatum%29/01%253A_Reflection_and_Refraction/1.06%253A_Refraction_by_a_Prism'
$resp = Invoke-WebRequest -Uri $p -TimeoutSec 60 -UseBasicParsing -Headers @{ 'User-Agent' = $UA }
$c = $resp.Content
$txt = [regex]::Replace($c, '<script[\s\S]*?</script>', ' ')
$txt = [regex]::Replace($txt, '<[^>]+>', ' ')
$txt = [System.Net.WebUtility]::HtmlDecode($txt)
$txt = [regex]::Replace($txt, '\s+', ' ')
foreach ($kw in @('thin prism', 'FIGURE I.14', 'FIGURE I.13', 'FIGURE I.11')) {
  $i = $txt.IndexOf($kw, [System.StringComparison]::OrdinalIgnoreCase)
  Write-Output ("=== " + $kw + " at " + $i + " ===")
  if ($i -ge 0) {
    $start = [Math]::Max(0, $i - 300)
    $len = [Math]::Min(800, $txt.Length - $start)
    Write-Output $txt.Substring($start, $len)
  }
}
