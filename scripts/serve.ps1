$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)
Write-Host "Preview: http://localhost:8000" -ForegroundColor Green
py -m http.server 8000 --directory docs
