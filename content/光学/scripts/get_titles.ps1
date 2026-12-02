$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0'
$titles = @(
  'File:Bauernfeind-Prism angles 60deg.svg',
  'File:Ablenkwinkel.Prisma.Prismenwinkel60.ueber.Einfallswinkel.png',
  'File:D de i prisme.jpg',
  'File:Minimum Deviation.jpg',
  'File:Minimum deviation.png'
)
$enc = [uri]::EscapeDataString(($titles -join '|'))
$uri = "https://commons.wikimedia.org/w/api.php?action=query&titles=$enc&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=960&format=json"
$r = Invoke-RestMethod -Uri $uri -TimeoutSec 45 -Headers @{ 'User-Agent' = $UA }
New-Item -ItemType Directory -Force -Path 'figures\_commons' | Out-Null
foreach ($p in $r.query.pages.PSObject.Properties) {
  $pg = $p.Value
  if (-not $pg.imageinfo) { Write-Output ("NOINFO: " + $pg.title); continue }
  $ii = $pg.imageinfo[0]
  $lic = ''
  if ($ii.extmetadata.LicenseShortName) { $lic = $ii.extmetadata.LicenseShortName.value }
  Write-Output ("TITLE: " + $pg.title)
  Write-Output ("  URL: " + $ii.url)
  Write-Output ("  THUMB: " + $ii.thumburl)
  Write-Output ("  LIC: " + $lic)
}
