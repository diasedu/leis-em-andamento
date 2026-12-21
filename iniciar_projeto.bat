@echo off
cd /d "%~dp0"

start "Backend" cmd /k "cd /d %~dp0backend && call venv\Scripts\activate && python api.py"
start "Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"
