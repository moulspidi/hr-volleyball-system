@echo off
setlocal
cd /d "%~dp0\..\apps\api"
if not exist .venv py -3.11 -m venv .venv
call .venv\Scripts\activate
python -m pip install -r requirements.txt
if not exist .env copy .env.example .env >nul
python -m app.seed
uvicorn app.main:app --reload --port 8000
