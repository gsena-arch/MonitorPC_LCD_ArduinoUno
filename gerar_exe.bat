@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
set "PY=%CD%\.venv\Scripts\python.exe"
if not exist monitor.py goto erro
if not exist requirements.txt goto erro
if not exist requirements-build.txt goto erro
echo Preparando ambiente Python...
if exist "%PY%" "%PY%" -V && goto instalar
py -3 -m venv .venv || python -m venv .venv || goto erro
:instalar
"%PY%" -m pip install --disable-pip-version-check -r requirements-build.txt || goto erro
"%PY%" -c "import serial.tools.list_ports, psutil, wmi, win32timezone, PyInstaller" || goto erro
"%PY%" versao.py || goto erro
"%PY%" -m PyInstaller --noconfirm --clean --onefile --noconsole --name MonitorPC --version-file build\versao.txt --hidden-import win32timezone monitor.py || goto erro
if not exist "dist\MonitorPC.exe" goto erro
echo Gerado: "%CD%\dist\MonitorPC.exe"
echo Execute instalar_inicializacao.bat para instalar ou atualizar.
popd
if /i not "%~1"=="/quiet" pause
exit /b 0
:erro
echo Falha na compilacao. Confira o Python 3, os arquivos do projeto e as mensagens acima.
popd
if /i not "%~1"=="/quiet" pause
exit /b 1
