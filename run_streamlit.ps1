# Run this script from the project root folder in PowerShell.
$ErrorActionPreference = "Stop"

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    Write-Host "Python launcher 'py' was not found. Install Python and add it to PATH." -ForegroundColor Red
    exit 1
}

py -m pip install -r Python/requirements.txt
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

py -m streamlit run app.py
