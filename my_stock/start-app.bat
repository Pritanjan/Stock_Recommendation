@echo off
title AlphaPulse Portfolio Launcher
echo ===================================================================
echo   Launching AlphaPulse Groww Stock and Bond Portfolio Tracker
echo ===================================================================
echo.
echo [1/2] Starting FastAPI Backend on http://127.0.0.1:8000...
start "AlphaPulse Backend" powershell -NoExit -ExecutionPolicy Bypass -Command "& '%~dp0start-backend.ps1'"

ping 127.0.0.1 -n 3 > nul

echo [2/2] Starting Port 3000 Web Bridge...
start "AlphaPulse Port 3000" powershell -NoExit -ExecutionPolicy Bypass -Command "& '%~dp0backend\.venv\Scripts\python.exe' '%~dp0backend\server_3000.py'"

echo.
echo Opening http://localhost:3000 in your browser...
ping 127.0.0.1 -n 3 > nul
start http://localhost:3000
