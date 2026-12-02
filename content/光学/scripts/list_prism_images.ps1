$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$queries = @(
  'prism deviation angle',
  'minimum deviation prism',
  'thin prism refraction'
)
foreach ($q in $queries) {
  $enc = [uri]::EscapeDataString($q)
  $uri = "https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=$enc&gsrnamespace=6&gsrlimit=12&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=900&format=json"
  try {
    $r = Invoke-RestMethod -Uri $uri -TimeoutSec 45
    Write-Output "=== QUERY: $q ==="
    if ($r.query.pages) {
      foreach ($p in $r.query.pages.PSObject.Properties) {
        $pg = $p.Value
        $ii = $pg.imageinfo[0]
        if ($null -eq $ii) { continue }
        $lic = ''
        if ($ii.extmetadata.LicenseShortName) { $lic = $ii.extmetadata.LicenseShortName.value }
        Write-Output ("TITLE: " + $pg.title)
        Write-Output ("  URL: " + $ii.url)
        Write-Output ("  THUMB: " + $ii.thumburl)
        Write-Output ("  DESC: " + $ii.descriptionurl)
        Write-Output ("  LIC: " + $lic)
      }
    } else {
      Write-Output '  (no results)'
    }
  } catch {
    Write-Output ("ERR [" + $q + "]: " + $_.Exception.Message)
  }
}
