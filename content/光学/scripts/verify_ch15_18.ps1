$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$chapters = @(
  '15-光线矩阵与高斯光束-保姆级版.md',
  '16-光学谐振腔-保姆级版.md',
  '17-光场与物质的相互作用-保姆级版.md',
  '18-连续激光器的运行特性-保姆级版.md'
)
foreach ($f in $chapters) {
  if (-not (Test-Path $f)) { Write-Output ("MISSING: " + $f); continue }
  $lines = (Get-Content $f).Count
  $text = Get-Content $f -Raw
  $svgRefs = ([regex]::Matches($text, '!\[\[(fig-\d+-baby-[^\|\]]+)')).Count
  $forbidden = ([regex]::Matches($text, '显然|易得|众所周知|不难看出|读一遍就明白')).Count
  $fences = ([regex]::Matches($text, '(?m)^\$\$')).Count
  Write-Output ("FILE: " + $f)
  Write-Output ("  lines=" + $lines + "  svgRefs=" + $svgRefs + "  forbidden=" + $forbidden + "  $$lines=" + $fences)
}
Write-Output '--- SVG XML parse ---'
Get-ChildItem 'figures\fig-1[5-8]-baby-*.svg' | ForEach-Object {
  try {
    $x = New-Object System.Xml.XmlDocument
    $x.Load($_.FullName)
    Write-Output ("OK  " + $_.Name)
  } catch {
    Write-Output ("BAD " + $_.Name + " : " + $_.Exception.Message)
  }
}
