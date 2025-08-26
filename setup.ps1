# NetChat PowerShell Setup Script
# Multi-Client Chat Application - Computer Networks Project

Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "              NetChat - Multi-Client Chat Application" -ForegroundColor Yellow
Write-Host "                   Computer Networks Project" -ForegroundColor Green  
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Blue
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python 3") {
        Write-Host "✅ Found: $pythonVersion" -ForegroundColor Green
    } else {
        Write-Host "❌ Python 3 not found. Please install Python 3.6+" -ForegroundColor Red
        exit 1
    }
} catch {
    Write-Host "❌ Python not found. Please install Python 3.6+" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Check required files
Write-Host "Checking project files..." -ForegroundColor Blue
$requiredFiles = @("server.py", "client.py", "gui_client.py", "config.py")
$allFilesExist = $true

foreach ($file in $requiredFiles) {
    if (Test-Path $file) {
        Write-Host "✅ Found: $file" -ForegroundColor Green
    } else {
        Write-Host "❌ Missing: $file" -ForegroundColor Red
        $allFilesExist = $false
    }
}

if (-not $allFilesExist) {
    Write-Host "❌ Some required files are missing!" -ForegroundColor Red
    exit 1
}

Write-Host "✅ All required files present!" -ForegroundColor Green
Write-Host ""

# Display menu
Write-Host "🎮 NetChat Launcher Menu" -ForegroundColor Yellow
Write-Host "=========================" -ForegroundColor Yellow
Write-Host "1. Start Server" -ForegroundColor White
Write-Host "2. Start GUI Client" -ForegroundColor White  
Write-Host "3. Start CLI Client" -ForegroundColor White
Write-Host "4. Run Tests" -ForegroundColor White
Write-Host "5. View Documentation" -ForegroundColor White
Write-Host "6. Exit" -ForegroundColor White
Write-Host ""

while ($true) {
    $choice = Read-Host "Enter your choice (1-6)"
    
    switch ($choice) {
        "1" {
            Write-Host "🖥️  Starting NetChat Server..." -ForegroundColor Green
            Start-Process -FilePath "python" -ArgumentList "server.py" -WindowStyle Normal
            Write-Host "✅ Server started in new window!" -ForegroundColor Green
            break
        }
        "2" {
            Write-Host "🎨 Starting GUI Client..." -ForegroundColor Green
            Start-Process -FilePath "python" -ArgumentList "gui_client.py" -WindowStyle Normal
            Write-Host "✅ GUI Client started!" -ForegroundColor Green
            break
        }
        "3" {
            Write-Host "💻 Starting CLI Client..." -ForegroundColor Green
            Start-Process -FilePath "python" -ArgumentList "client.py" -WindowStyle Normal  
            Write-Host "✅ CLI Client started in new window!" -ForegroundColor Green
            break
        }
        "4" {
            Write-Host "🧪 Running Tests..." -ForegroundColor Blue
            python test_netchat.py
            Write-Host ""
            Read-Host "Press Enter to continue"
            break
        }
        "5" {
            Write-Host "📚 Opening README.md..." -ForegroundColor Blue
            if (Test-Path "README.md") {
                Start-Process "README.md"
            } else {
                Write-Host "❌ README.md not found!" -ForegroundColor Red
            }
            break
        }
        "6" {
            Write-Host "👋 Goodbye!" -ForegroundColor Yellow
            exit 0
        }
        default {
            Write-Host "❌ Invalid choice. Please enter 1-6." -ForegroundColor Red
        }
    }
    
    Write-Host ""
    Write-Host "Menu Options:" -ForegroundColor Yellow
    Write-Host "1. Start Server | 2. GUI Client | 3. CLI Client | 4. Tests | 5. Docs | 6. Exit"
    Write-Host ""
}

Write-Host ""
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "                     NetChat Project Complete!" -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Cyan
