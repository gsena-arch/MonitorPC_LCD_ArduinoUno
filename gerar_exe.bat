@echo off
setlocal
cd /d "%~dp0" || exit /b 1
title MonitorPC - Gerar executavel

if not exist "monitor.py" (
    echo Arquivo monitor.py nao encontrado.
    goto erro
)

echo [1/4] Preparando ambiente virtual...
if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 -m venv .venv
    ) else (
        python -m venv .venv
    )
    if errorlevel 1 goto erro
)
call ".venv\Scripts\activate.bat"
if errorlevel 1 goto erro
set "PY=%~dp0.venv\Scripts\python.exe"

echo [2/4] Instalando dependencias...
"%PY%" -m pip install --upgrade pip
if errorlevel 1 goto erro
if exist "requirements.txt" (
    "%PY%" -m pip install -r requirements.txt
    if errorlevel 1 goto erro
)
"%PY%" -m pip install pyserial psutil wmi pywin32 pyinstaller
if errorlevel 1 goto erro

echo [3/4] Verificando PyInstaller...
"%PY%" -m PyInstaller --version
if errorlevel 1 goto erro

echo [4/4] Compilando MonitorPC.exe...
"%PY%" -m PyInstaller --noconfirm --clean --onefile --noconsole --name MonitorPC --hidden-import win32timezone monitor.py
if errorlevel 1 goto erro
if not exist "dist\MonitorPC.exe" goto erro

echo.
echo Executavel criado: "%~dp0dist\MonitorPC.exe"
echo Agora execute instalar_inicializacao.bat normalmente, sem administrador.
pause
exit /b 0

:erro
echo.
echo Falha na instalacao ou compilacao. Verifique as mensagens acima.
pause
exit /b 1
