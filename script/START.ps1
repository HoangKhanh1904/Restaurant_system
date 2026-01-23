#!/usr/bin/env powershell
# Restaurant POS System - Startup Script

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "Restaurant Order System - Startup" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

$location = "c:\Restaurant_system"
cd $location

# Kill existing processes on ports 5000 and 8000
Write-Host "🔧 Cleaning up old processes..." -ForegroundColor Yellow
Get-NetTCPConnection -LocalPort 5000 -State Listen -ErrorAction SilentlyContinue | ForEach-Object {
    Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue
}
Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue | ForEach-Object {
    Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue
}
Start-Sleep -Seconds 1

# Start Flask API Server
Write-Host ""
Write-Host "🚀 Starting Flask API Server on port 5000..." -ForegroundColor Green
$flaskProcess = Start-Process -FilePath "C:\Restaurant_system\.venv\Scripts\python.exe" `
    -ArgumentList "api/main.py" `
    -NoNewWindow -PassThru
Write-Host "✅ Flask API started (PID: $($flaskProcess.Id))" -ForegroundColor Green

Start-Sleep -Seconds 2

# Start HTTP Server
Write-Host ""
Write-Host "🚀 Starting HTTP Server on port 8000..." -ForegroundColor Green
$httpProcess = Start-Process -FilePath "C:\Restaurant_system\.venv\Scripts\python.exe" `
    -ArgumentList "-m", "http.server", "8000", "--bind", "127.0.0.1" `
    -NoNewWindow -PassThru
Write-Host "✅ HTTP Server started (PID: $($httpProcess.Id))" -ForegroundColor Green

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "🎉 Web application is ready!" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "📍 Access the application at:" -ForegroundColor Yellow
Write-Host "   http://127.0.0.1:8000/login.html" -ForegroundColor Yellow
Write-Host ""
Write-Host "🔑 Login credentials:" -ForegroundColor Yellow
Write-Host "   Username: admin" -ForegroundColor White
Write-Host "   Password: admin123" -ForegroundColor White
Write-Host ""
Write-Host "📡 API Server:" -ForegroundColor Yellow
Write-Host "   http://localhost:5000/api/..." -ForegroundColor White
Write-Host ""
Write-Host "⏹️  To stop servers, press Ctrl+C in their windows or close them" -ForegroundColor Cyan
Write-Host ""

# Keep script running
try {
    while ($true) {
        Start-Sleep -Seconds 10
        
        # Check if processes are still running
        if (-not (Get-Process -Id $flaskProcess.Id -ErrorAction SilentlyContinue)) {
            Write-Host "⚠️  Flask API process died!" -ForegroundColor Red
            break
        }
        if (-not (Get-Process -Id $httpProcess.Id -ErrorAction SilentlyContinue)) {
            Write-Host "⚠️  HTTP Server process died!" -ForegroundColor Red
            break
        }
    }
} catch {
    Write-Host "Startup complete. Servers are running." -ForegroundColor Green
}
