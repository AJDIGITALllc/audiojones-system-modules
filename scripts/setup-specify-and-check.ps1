if (-not (Test-Path ".specify")) { New-Item -ItemType Directory -Path ".specify" | Out-Null }
if (-not (Test-Path ".specify\specs")) { New-Item -ItemType Directory -Path ".specify\specs" | Out-Null }

specify check --format json > .specify\.out\check.json
Write-Host "✅ Specify check complete." -ForegroundColor Green