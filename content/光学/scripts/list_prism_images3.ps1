$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0 (personal notes; contact: none)'
function Show-Search($q, $limit = 12) {
  $enc = [uri]::EscapeDataString($q)
  $uri = "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=$enc&gsrnamespace=6&gsrlimit=$limit&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=960&format=json"
  try {
    $r = Invoke-RestMethod -Uri $uri -TimeoutSec 45 -Headers @{ 'User-Agent' = $UA }
    Write-Output "=== QUERY: $q ==="
    if ($r.query.pages) {
      foreach ($p in $r.query.pages.PSObject.Properties) {
        $pg = $p.Value
        $ii = $pg.imageinfo[0]
        if ($null -eq $ii) { continue }
        if ($pg.title -match '\.(pdf|djvu)$') { continue }
        $lic = ''
        if ($ii.extmetadata.LicenseShortName) { $lic = $ii.extmetadata.LicenseShortName.value }
        Write-Output ("TITLE: " + $pg.title)
        Write-Output ("  URL: " + $ii.url)
        Write-Output ("  LIC: " + $lic)
      }
    } else { Write-Output '  (no results)' }
  } catch { Write-Output ("ERR [" + $q + "]: " + $_.Exception.Message) }
}
Show-Search 'prism incidence emergence angle diagram'
Show-Search 'prism deviation angle labelled'
Show-Search 'Prisma Brechung Winkel'
Show-Search 'prism optics angles i1 i2'
