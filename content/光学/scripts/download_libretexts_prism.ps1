$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
New-Item -ItemType Directory -Force -Path 'figures\_commons' | Out-Null
$items = @(
  @{ n='T11.png'; u='https://phys.libretexts.org/@api/deki/files/7003/FIGURE_I.11_.png?revision=1&size=bestfit&width=800' },
  @{ n='T12.png'; u='https://phys.libretexts.org/@api/deki/files/7004/FIGURE_I.12.png?revision=1&size=bestfit&width=800' },
  @{ n='T13.png'; u='https://phys.libretexts.org/@api/deki/files/7005/FIGURE_I.13_.png?revision=1&size=bestfit&width=800' },
  @{ n='T14.png'; u='https://phys.libretexts.org/@api/deki/files/7006/FIGURE_I.14.png?revision=1&size=bestfit&width=800' }
)
foreach ($it in $items) {
  try {
    Invoke-WebRequest -Uri $it.u -OutFile ('figures\_commons\' + $it.n) -TimeoutSec 60 -Headers @{ 'User-Agent' = $UA }
    $f = Get-Item ('figures\_commons\' + $it.n)
    Write-Output ("OK " + $it.n + " bytes=" + $f.Length)
  } catch { Write-Output ("ERR " + $it.n + " : " + $_.Exception.Message) }
}
