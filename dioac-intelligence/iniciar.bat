@echo off
rem Acesso somente neste computador
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Execute instalar.bat primeiro. & pause & exit /b 1)
.venv\Scripts\python.exe -m app.auth existe || .venv\Scripts\python.exe -m app.auth adicionar
echo Abra no navegador: http://127.0.0.1:8000
rem abre o navegador alguns segundos depois, quando o servidor ja subiu
start "" /b cmd /c "curl.exe -s -o nul --retry 60 --retry-delay 2 --retry-connrefused http://127.0.0.1:8000 && start http://127.0.0.1:8000"
.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
pause
