@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
powershell.exe -NoProfile -NonInteractive -Command ^
  "$ErrorActionPreference='Stop';" ^
  "try {" ^
  "$dir=Join-Path $env:LOCALAPPDATA 'MonitorPC';" ^
  "$exe=Join-Path $dir 'MonitorPC.exe';" ^
  "$startup=[Environment]::GetFolderPath('Startup');" ^
  "if (!$startup) { throw 'Pasta de inicializacao indisponivel.' };" ^
  "$link=Join-Path $startup 'MonitorPC.lnk';" ^
  "$shell=New-Object -ComObject WScript.Shell;" ^
  "if ((Test-Path -LiteralPath $link) -and ($shell.CreateShortcut($link).TargetPath -ne $exe)) { throw 'Atalho MonitorPC pertence a outro programa.' };" ^
  "if (Test-Path -LiteralPath $link) { Remove-Item -LiteralPath $link -Force };" ^
  "$apps=@(Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $exe });" ^
  "foreach ($app in $apps) { if (!$app.HasExited) { $app.Kill() } };" ^
  "foreach ($app in $apps) { if (!$app.WaitForExit(10000)) { throw 'MonitorPC ainda em uso.' } };" ^
  "Write-Host 'Inicializacao desativada. Arquivos preservados.'" ^
  "} catch { Write-Host ('Erro: '+$_) -ForegroundColor Red; exit 1 };"
if errorlevel 1 goto erro
popd
if /i not "%~1"=="/quiet" pause
exit /b 0
:erro
popd
if /i not "%~1"=="/quiet" pause
exit /b 1
