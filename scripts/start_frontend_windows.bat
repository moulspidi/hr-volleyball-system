@echo off
setlocal
cd /d "%~dp0\..\apps\web"
if not exist .env.local copy .env.local.example .env.local >nul
call npm install
call npm run dev
