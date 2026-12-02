$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
$p = 'https://phys.libretexts.org/Bookshelves/Optics/Geometric_Optics_%28Tatum%29/01%253A_Reflection_and_Refraction/1.06%253A_Refraction_by_a_Prism'
$resp = Invoke-WebRequest -Uri $p -TimeoutSec 60 -UseBasicParsing -Headers @{ 'User-Agent' = $UA }
$c = $resp.Content
$ms = [regex]::Matches($c, '(?i)creativecommons\.org/licenses/[a-z\-]+/[0-9.]+')
foreach ($m in ($ms | ForEach-Object { $_.Value } | Select-Object -Unique)) { Write-Output ("LIC: " + $m) }
$ms2 = [regex]::Matches($c, '(?i)(CC[ -]BY[^<]{0,40})')
foreach ($m in ($ms2 | ForEach-Object { $_.Value } | Select-Object -Unique | Select-Object -First 8)) { Write-Output ("TXT: " + $m) }
$i = $c.IndexOf('creativecommons.org/licenses/')
if ($i -ge 0) { Write-Output ("CTX: " + $c.Substring([Math]::Max(0,$i-200), 500)) }
