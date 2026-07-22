param([string]$Destination = "$HOME\opsforge")
$Source = Split-Path -Parent $PSScriptRoot
if (-not (Test-Path $Destination)) { throw "OpsForge destination not found: $Destination" }
Get-ChildItem $Source -Force | Where-Object { $_.Name -notin @('scripts') } | ForEach-Object {
  Copy-Item $_.FullName -Destination $Destination -Recurse -Force
}
Copy-Item "$Source\scripts\*" -Destination "$Destination\scripts" -Recurse -Force
Write-Host "OpsForge v2 features applied to $Destination"
Write-Host 'Next: cd $Destination; python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -e ".[dev,queues]"; pytest -q'
