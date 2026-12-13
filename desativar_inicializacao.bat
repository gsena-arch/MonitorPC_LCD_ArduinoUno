@echo off
setlocal
title MonitorPC - Desativar inicializacao
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; try { $startup=[Environment]::GetFolderPath('Startup'); if (-not $startup) { throw 'Pasta de inicializacao nao encontrada.' }; $shortcut=Join-Path $startup 'MonitorPC.lnk'; if (Test-Path -LiteralPath $shortcut) { Remove-Item -LiteralPath $shortcut -Force }; $exe=Join-Path $env:LOCALAPPDATA 'MonitorPC\MonitorPC.exe'; Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | ForEach-Object { if ($_.Path -eq $exe) { Stop-Process -Id $_.Id -Force -ErrorAction Stop } }; Write-Host 'Inicializacao desativada. Executavel e logs preservados.'; exit 0 } catch { Write-Host ('Erro: '+$_) -ForegroundColor Red; exit 1 }"
set "RESULTADO=%ERRORLEVEL%"
pause
exit /b %RESULTADO%
