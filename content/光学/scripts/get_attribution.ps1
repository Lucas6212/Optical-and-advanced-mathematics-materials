$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0'
$titles = @(
  'File:Prismaoptica.svg',
  'File:Minimum Deviation.jpg',
  'File:Minimum deviation.png',
  'File:Prism-with-angles.svg'
)
$enc = [uri]::EscapeDataString(($titles -join '|'))
$uri = "https://commons.wikimedia.org/w/api.php?action=query&titles=$enc&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=1200&format=json"
$r = Invoke-RestMethod -Uri $uri -TimeoutSec 45 -Headers @{ 'User-Agent' = $UA }
foreach ($p in $r.query.pages.PSObject.Properties) {
  $pg = $p.Value
  if (-not $pg.imageinfo) { continue }
  $ii = $pg.imageinfo[0]
  $md = $ii.extmetadata
  $artist = ''
  if ($md.Artist) { $artist = ($md.Artist.value -replace '<[^>]+>', '').Trim() }
  $lic = ''
  if ($md.LicenseShortName) { $lic = $md.LicenseShortName.value }
  Write-Output ("TITLE: " + $pg.title)
  Write-Output ("  ARTIST: " + $artist)
  Write-Output ("  LICENSE: " + $lic)
  Write-Output ("  DESC: " + $ii.descriptionurl)
  Write-Output ("  THUMB: " + $ii.thumburl)
}
