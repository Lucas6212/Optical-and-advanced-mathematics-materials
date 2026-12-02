$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0 (personal study notes)'
New-Item -ItemType Directory -Force -Path 'figures\_commons' | Out-Null
$items = @(
  @{ n = 'F_bauernfeind.png'; u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/8/88/Bauernfeind-Prism_angles_60deg.svg/960px-Bauernfeind-Prism_angles_60deg.svg.png' },
  @{ n = 'G_ablenkwinkel.png'; u = 'https://upload.wikimedia.org/wikipedia/commons/e/ea/Ablenkwinkel.Prisma.Prismenwinkel60.ueber.Einfallswinkel.png' },
  @{ n = 'H_d_de_i.jpg'; u = 'https://upload.wikimedia.org/wikipedia/commons/8/88/D_de_i_prisme.jpg' },
  @{ n = 'I_min_dev.jpg'; u = 'https://upload.wikimedia.org/wikipedia/commons/f/fc/Minimum_Deviation.jpg' },
  @{ n = 'J_min_dev.png'; u = 'https://upload.wikimedia.org/wikipedia/commons/9/90/Minimum_deviation.png' }
)
foreach ($it in $items) {
  try {
    Invoke-WebRequest -Uri $it.u -OutFile ('figures\_commons\' + $it.n) -TimeoutSec 60 -Headers @{ 'User-Agent' = $UA }
    $info = Get-Item ('figures\_commons\' + $it.n)
    Write-Output ("OK " + $it.n + "  bytes=" + $info.Length)
    Start-Sleep -Milliseconds 800
  } catch {
    Write-Output ("ERR " + $it.n + " : " + $_.Exception.Message)
  }
}
