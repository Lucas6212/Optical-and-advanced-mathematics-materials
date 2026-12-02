Get-ChildItem '*.md' | Where-Object { $_.Name -match '^(1[4-9])' } | ForEach-Object {
  $lines = (Get-Content $_.FullName).Count
  Write-Output ($_.Name + '  lines=' + $lines + '  KB=' + [math]::Round($_.Length/1KB,1))
}
