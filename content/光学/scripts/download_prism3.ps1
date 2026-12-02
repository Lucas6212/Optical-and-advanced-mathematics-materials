$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0 (personal study notes)'
New-Item -ItemType Directory -Force -Path 'figures\_commons' | Out-Null
$items = @(
  @{ n = 'K_prism_angles.png'; u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b1/Prism-with-angles.svg/960px-Prism-with-angles.svg.png' },
  @{ n = 'L_strahlengang.png'; u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/1/12/Strahlengang_in_einem_Prisma.svg/960px-Strahlengang_in_einem_Prisma.svg.png' },
  @{ n = 'M_ray_trace.png'; u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/7/7d/Prism_ray_trace.svg/960px-Prism_ray_trace.svg.png' },
  @{ n = 'N_prismaoptica.png'; u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/9/97/Prismaoptica.svg/960px-Prismaoptica.svg.png' }
)
foreach ($it in $items) {
  try {
    Invoke-WebRequest -Uri $it.u -OutFile ('figures\_commons\' + $it.n) -TimeoutSec 60 -Headers @{ 'User-Agent' = $UA }
    $info = Get-Item ('figures\_commons\' + $it.n)
    Write-Output ("OK " + $it.n + "  bytes=" + $info.Length)
    Start-Sleep -Milliseconds 900
  } catch {
    Write-Output ("ERR " + $it.n + " : " + $_.Exception.Message)
  }
}
