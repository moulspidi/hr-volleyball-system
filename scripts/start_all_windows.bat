@echo off
start "VolleyOS API" cmd /k "%~dp0start_backend_windows.bat"
timeout /t 3 >nul
start "VolleyOS Web" cmd /k "%~dp0start_frontend_windows.bat"
timeout /t 7 >nul
start http://localhost:3000
