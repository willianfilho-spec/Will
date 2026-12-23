@echo off
cd /d "%~dp0"
where python >nul 2>nul || (echo Python nao encontrado. Instale o Python 3.11 ou mais novo marcando "Add to PATH". & pause & exit /b 1)
python -c "import sys; sys.exit(sys.version_info < (3, 10))" || (echo E necessario Python 3.10 ou mais novo. & pause & exit /b 1)
if not exist .venv python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt || (echo Falha na instalacao. & pause & exit /b 1)
.venv\Scripts\python.exe -m app.auth existe || .venv\Scripts\python.exe -m app.auth adicionar
echo.
echo Instalacao concluida. Execute iniciar.bat
pause
