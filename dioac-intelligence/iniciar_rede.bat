@echo off
rem Acesso pela rede interna. Antes: autorizacao da STI e regra de firewall (ver README).
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Execute instalar.bat primeiro. & pause & exit /b 1)
.venv\Scripts\python.exe -m app.auth existe || .venv\Scripts\python.exe -m app.auth adicionar
echo ATENCAO: conexao sem HTTPS. Use apenas para testes autorizados na rede interna.
echo Acesso: http://IP-DESTE-COMPUTADOR:8000  (veja o IP com ipconfig)
.venv\Scripts\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000
pause
