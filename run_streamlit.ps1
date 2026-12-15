# Backward-compatible launcher. The shared project runner prepares the data,
# then starts Streamlit.
$ErrorActionPreference = "Stop"
$runner = Join-Path $PSScriptRoot "run_project.ps1"
& $runner
