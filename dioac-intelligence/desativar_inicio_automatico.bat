@echo off
powershell -NoProfile -Command "Remove-Item ([Environment]::GetFolderPath('Startup')+'\DIOAC Intelligence.lnk') -ErrorAction SilentlyContinue"
echo Inicio automatico desativado.
pause
