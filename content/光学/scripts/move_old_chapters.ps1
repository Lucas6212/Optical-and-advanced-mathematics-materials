$ErrorActionPreference = 'Stop'
$dir = -join ([char]0x65E7, [char]0x7248, [char]0x7AE0, [char]0x8282)
New-Item -ItemType Directory -Force -Path $dir | Out-Null
$files = Get-ChildItem '*.md' | Where-Object {
  ($_.Name -match '^(00A|0[1-9]|1[0-8])-') -and
  (-not [regex]::IsMatch($_.Name, '\u4fdd\u59c6\u7ea7'))
}
Write-Output ("candidates=" + $files.Count)
foreach ($f in $files) {
  $target = Join-Path $dir $f.Name
  Move-Item -LiteralPath $f.FullName -Destination $target -Force
  Write-Output ("moved: " + $f.Name)
}
