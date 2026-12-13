@echo off
setlocal
cd /d "%~dp0" || exit /b 1
title MonitorPC - Inicializacao automatica
set "MONITORPC_SOURCE=%~dp0dist\MonitorPC.exe"
if not exist "%MONITORPC_SOURCE%" (
    echo Execute gerar_exe.bat primeiro.
    goto :erro
)
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; try { $dest=Join-Path $env:LOCALAPPDATA 'MonitorPC'; $exe=Join-Path $dest 'MonitorPC.exe'; $startup=[Environment]::GetFolderPath('Startup'); if (-not $startup) { throw 'Pasta de inicializacao nao encontrada.' }; New-Item -ItemType Directory -Path $dest -Force | Out-Null; Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | ForEach-Object { if ($_.Path -eq $exe) { Stop-Process -Id $_.Id -Force -ErrorAction Stop; Wait-Process -Id $_.Id -ErrorAction SilentlyContinue } }; Copy-Item -LiteralPath $env:MONITORPC_SOURCE -Destination $exe -Force; $shell=New-Object -ComObject WScript.Shell; $shortcut=$shell.CreateShortcut((Join-Path $startup 'MonitorPC.lnk')); $shortcut.TargetPath=$exe; $shortcut.WorkingDirectory=$dest; $shortcut.Description='MonitorPC - Arduino'; $shortcut.Save(); Start-Process -FilePath $exe -WorkingDirectory $dest; Write-Host 'MonitorPC instalado e configurado para iniciar no login.'; Write-Host ('Executavel: '+$exe); exit 0 } catch { Write-Host ('Erro: '+$_) -ForegroundColor Red; exit 1 }"
if errorlevel 1 goto :erro
echo.
pause
exit /b 0
:erro
echo Falha na instalacao. Confira a mensagem acima.
pause
exit /b 1
