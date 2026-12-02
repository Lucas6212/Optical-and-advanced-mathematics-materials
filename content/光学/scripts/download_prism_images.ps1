$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
New-Item -ItemType Directory -Force -Path 'figures\_commons' | Out-Null
$items = @(
  @{ n = 'A_deflection.png';      u = 'https://upload.wikimedia.org/wikipedia/commons/9/98/Deflection_of_light_ray_passing_through_prism.png' },
  @{ n = 'B_min_deflection.png';  u = 'https://upload.wikimedia.org/wikipedia/commons/e/e0/Minimum_deflection_of_light_ray_passing_through_prism.png' },
  @{ n = 'C_min_deviation.png';   u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/0/04/Minimum_deviatiation_of_a_prism.svg/960px-Minimum_deviatiation_of_a_prism.svg.png' },
  @{ n = 'D_glass_prism.png';     u = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/4/42/Light-refraction-glass-prism.svg/960px-Light-refraction-glass-prism.svg.png' },
  @{ n = 'E_eb1911.png';          u = 'https://upload.wikimedia.org/wikipedia/commons/f/fd/EB1911_Refraction_Fig._2.png' }
)
foreach ($it in $items) {
  try {
    Invoke-WebRequest -Uri $it.u -OutFile ('figures\_commons\' + $it.n) -TimeoutSec 60
    $info = Get-Item ('figures\_commons\' + $it.n)
    Write-Output ("OK " + $it.n + "  bytes=" + $info.Length)
  } catch {
    Write-Output ("ERR " + $it.n + " : " + $_.Exception.Message)
  }
}
