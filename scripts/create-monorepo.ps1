param(
  [Parameter(Mandatory=$true)][string]$GlabflowPath,
  [Parameter(Mandatory=$true)][string]$ComposerPath,
  [string]$Destination = "$HOME\opsforge"
)

$ErrorActionPreference = "Stop"
$PackRoot = Split-Path -Parent $PSScriptRoot

if (-not (Test-Path $GlabflowPath)) { throw "glabflow path not found: $GlabflowPath" }
if (-not (Test-Path $ComposerPath)) { throw "Debian Composer path not found: $ComposerPath" }

New-Item -ItemType Directory -Force -Path $Destination | Out-Null
New-Item -ItemType Directory -Force -Path "$Destination\services" | Out-Null

Copy-Item $GlabflowPath "$Destination\services\glabflow" -Recurse -Force
Copy-Item $ComposerPath "$Destination\services\debian-composer" -Recurse -Force

Get-ChildItem $PackRoot -Force | Where-Object { $_.Name -notin @('scripts') } | ForEach-Object {
  Copy-Item $_.FullName $Destination -Recurse -Force
}
Copy-Item "$PackRoot\scripts" "$Destination\scripts" -Recurse -Force

Write-Host "OpsForge monorepo created at $Destination"
Write-Host "Next: cd $Destination; python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -e .[dev]; pytest"
