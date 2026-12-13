@echo off
setlocal
cd /d "%~dp0" || exit /b 1
title MonitorPC - Instalacao e Execucao

echo [1/5] Criando ambiente virtual...
if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 -m venv .venv
        if errorlevel 1 goto :erro
    ) else (
        python -m venv .venv
        if errorlevel 1 goto :erro
    )
)

echo [2/5] Ativando ambiente virtual...
call ".venv\Scripts\activate.bat"
if errorlevel 1 goto :erro
set "PYTHON=%~dp0.venv\Scripts\python.exe"

echo [3/5] Atualizando pip...
"%PYTHON%" -m pip install --upgrade pip
if errorlevel 1 goto :erro

echo [4/5] Instalando dependencias...
if exist "requirements.txt" (
    "%PYTHON%" -m pip install -r requirements.txt
) else (
    "%PYTHON%" -m pip install pyserial psutil wmi pywin32
)
if errorlevel 1 goto :erro
"%PYTHON%" -c "import serial, psutil, wmi, win32com.client; print('Dependencias verificadas com sucesso!')"
if errorlevel 1 goto :erro

echo [5/5] Iniciando monitor.py...
if not exist "monitor.py" (
    echo Arquivo monitor.py nao encontrado na pasta do projeto.
    goto :erro
)
"%PYTHON%" "monitor.py"
if errorlevel 1 goto :erro

echo.
echo Monitoramento encerrado.
pause
exit /b 0

:erro
echo.
echo Falha na instalacao ou execucao. Verifique a mensagem acima.
pause
exit /b 1

