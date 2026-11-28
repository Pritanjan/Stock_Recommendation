Write-Host "===================================================================" -ForegroundColor Cyan
Write-Host "  Launching AlphaPulse Groww Stock & Bond Portfolio Tracker" -ForegroundColor Yellow
Write-Host "===================================================================" -ForegroundColor Cyan

Write-Host "`n[1/2] Starting FastAPI Backend on http://127.0.0.1:8000..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit -ExecutionPolicy Bypass -Command `"& '$PSScriptRoot\start-backend.ps1'`""

Start-Sleep -Seconds 2

Write-Host "[2/2] Starting Port 3000 Web Bridge..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit -ExecutionPolicy Bypass -Command `"& '$PSScriptRoot\backend\.venv\Scripts\python.exe' '$PSScriptRoot\backend\server_3000.py'`""

Start-Sleep -Seconds 2

Write-Host "`nOpening http://localhost:3000 in your browser..." -ForegroundColor Yellow
Start-Process "http://localhost:3000"
