$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
python --version
if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.11 or newer first.' }
python -m venv .venv
if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed.' }
& .\.venv\Scripts\python.exe -m unittest discover -s tests
if ($LASTEXITCODE -ne 0) { throw 'Tests failed.' }
