# Run from any working directory: prepare analysis outputs, then start Streamlit.
$ErrorActionPreference = "Stop"

$pythonCommand = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonCommand) {
    throw "Python was not found. Install Python 3.10+ and add it to PATH."
}

Push-Location $PSScriptRoot
try {
    Write-Host "Installing project requirements..." -ForegroundColor Cyan
    & python -m pip install -r Python/requirements.txt
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed with exit code $LASTEXITCODE." }

    Write-Host "Preparing cleaned data and analysis outputs..." -ForegroundColor Cyan
    & python Python/analyze_students.py
    if ($LASTEXITCODE -ne 0) { throw "The analysis pipeline failed with exit code $LASTEXITCODE." }

    Write-Host "Starting the Streamlit dashboard..." -ForegroundColor Cyan
    & python -m streamlit run app.py
    if ($LASTEXITCODE -ne 0) { throw "Streamlit stopped with exit code $LASTEXITCODE." }
}
finally {
    Pop-Location
}
