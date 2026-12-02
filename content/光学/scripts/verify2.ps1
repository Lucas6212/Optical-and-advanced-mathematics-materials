$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
foreach ($n in 15, 16, 17, 18) {
  $cand = Get-ChildItem ("$n-*.md") | Sort-Object Length -Descending | Select-Object -First 1
  if ($null -eq $cand) { Write-Output ("MISSING chapter " + $n); continue }
  $text = Get-Content $cand.FullName -Raw
  $lines = (Get-Content $cand.FullName).Count
  $svgRefs = ([regex]::Matches($text, '!\[\[(fig-\d+-baby-[^\|\]]+)')).Count
  $forbidden = ([regex]::Matches($text, '\u663e\u7136|\u6613\u5f97|\u4f17\u6240\u5468\u77e5|\u4e0d\u96be\u770b\u51fa|\u8bfb\u4e00\u904d\u5c31\u660e\u767d|\u5982\u524d\u6240\u8ff0')).Count
  $dd = ([regex]::Matches($text, '(?m)^\$\$')).Count
  Write-Output ("FILE: " + $cand.Name)
  Write-Output ("  lines=" + $lines + "  svgRefs=" + $svgRefs + "  forbidden=" + $forbidden + "  ddLines=" + $dd)
  $heads = [regex]::Matches($text, '(?m)^# .*') | ForEach-Object { $_.Value }
  Write-Output ("  topHeadings=" + ($heads -join ' | '))
}
