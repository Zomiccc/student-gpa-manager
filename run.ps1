Write-Host "Student GPA Manager - Starting..." -ForegroundColor Cyan
Write-Host ""

# Function to find Python
function Find-Python {
    # Try python command
    $python = Get-Command python -ErrorAction SilentlyContinue
    if ($python) {
        return $python.Source
    }
    
    # Try py launcher
    $py = Get-Command py -ErrorAction SilentlyContinue
    if ($py) {
        return $py.Source
    }
    
    # Try common installation paths
    $paths = @(
        "$env:LOCALAPPDATA\Programs\Python\Python*\python.exe",
        "C:\Python*\python.exe",
        "$env:USERPROFILE\AppData\Local\Microsoft\WindowsApps\python.exe"
    )
    
    foreach ($path in $paths) {
        $found = Get-Item $path -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($found) {
            # Skip Windows Store stub
            if ($found.FullName -notlike "*WindowsApps*") {
                return $found.FullName
            }
        }
    }
    
    return $null
}

$pythonExe = Find-Python

if (-not $pythonExe) {
    Write-Host "❌ Python not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please try:" -ForegroundColor Yellow
    Write-Host "1. Close and reopen this terminal window" -ForegroundColor White
    Write-Host "2. Restart Cursor completely" -ForegroundColor White
    Write-Host "3. Or install Python from https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "   (Make sure to check 'Add Python to PATH')" -ForegroundColor White
    Write-Host ""
    Write-Host "After installing/restarting, run this script again." -ForegroundColor Cyan
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Found Python at: $pythonExe" -ForegroundColor Green
Write-Host ""

# Check if we're in the right directory
if (-not (Test-Path "requirements.txt")) {
    Write-Host "⚠️  Not in project directory. Changing to project root..." -ForegroundColor Yellow
    Set-Location $PSScriptRoot
}

# Install dependencies
Write-Host "Installing dependencies..." -ForegroundColor Cyan
& $pythonExe -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Failed to install dependencies" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "✅ Dependencies installed!" -ForegroundColor Green
Write-Host ""

# Run the application
Write-Host "Starting Flask application..." -ForegroundColor Cyan
Write-Host "Server will be available at: http://localhost:5000" -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host ""

Set-Location backend
& $pythonExe app.py

