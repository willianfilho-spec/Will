@echo off
rem Cria um atalho na pasta Inicializar do usuario atual (nao precisa de administrador)
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\DIOAC Intelligence.lnk'); $s.TargetPath='%~dp0iniciar.bat'; $s.WorkingDirectory='%~dp0.'; $s.WindowStyle=7; $s.Save()" || (echo Falha ao criar o atalho. & pause & exit /b 1)
echo Pronto. O DIOAC Intelligence vai iniciar quando voce entrar no Windows.
pause
