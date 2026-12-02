$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
function Show-Search($q, $limit = 14) {
  $enc = [uri]::EscapeDataString($q)
  $uri = "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=$enc&gsrnamespace=6&gsrlimit=$limit&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=1000&format=json"
  try {
    $r = Invoke-RestMethod -Uri $uri -TimeoutSec 45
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
        Write-Output ("  DESC: " + $ii.descriptionurl)
        Write-Output ("  LIC: " + $lic)
      }
    } else { Write-Output '  (no results)' }
  } catch { Write-Output ("ERR [" + $q + "]: " + $_.Exception.Message) }
}
function Show-Category($cat) {
  $enc = [uri]::EscapeDataString($cat)
  $uri = "https://commons.wikimedia.org/w/api.php?action=query&list=categorymembers&cmtitle=$enc&cmtype=file&cmlimit=30&format=json"
  try {
    $r = Invoke-RestMethod -Uri $uri -TimeoutSec 45
    Write-Output "=== CATEGORY: $cat ==="
    foreach ($m in $r.query.categorymembers) { Write-Output ("  " + $m.title) }
  } catch { Write-Output ("ERR [" + $cat + "]: " + $_.Exception.Message) }
}
Show-Search 'prism ray diagram refraction'
Show-Search 'prism angle of deviation'
Show-Search 'thin prism'
Show-Category 'Category:Prisms (optics)'
Show-Category 'Category:Prism diagrams'
