$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$UA = 'StudyNotesFetcher/1.0'
function Search($q) {
  $enc = [uri]::EscapeDataString($q)
  $uri = "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=$enc&gsrnamespace=6&gsrlimit=20&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=960&format=json"
  try {
    $r = Invoke-RestMethod -Uri $uri -TimeoutSec 45 -Headers @{ 'User-Agent' = $UA }
    Write-Output "=== $q ==="
    if ($r.query.pages) {
      foreach ($p in $r.query.pages.PSObject.Properties) {
        $pg = $p.Value
        $ii = $pg.imageinfo[0]
        if ($null -eq $ii) { continue }
        if ($pg.title -match '\.(pdf|djvu|ogg|gif)$') { continue }
        $lic = ''
        if ($ii.extmetadata.LicenseShortName) { $lic = $ii.extmetadata.LicenseShortName.value }
        Write-Output ("T: " + $pg.title + " | " + $lic)
        Write-Output ("   " + $ii.url)
      }
    }
  } catch { Write-Output ("ERR " + $_.Exception.Message) }
}
Search 'intitle:prism filemime:image/svg+xml'
Search 'intitle:prisma filemime:image/svg+xml'
Search 'prism refraction filemime:image/svg+xml'
