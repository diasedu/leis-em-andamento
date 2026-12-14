@echo off
cd /d "%~dp0"
call venv\Scripts\activate
python -m src.pipeline_votacao_senado
pause
