@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
set "MONITORPC_SOURCE=%CD%\dist\MonitorPC.exe"
powershell.exe -NoProfile -NonInteractive -Command "if (!(Test-Path -LiteralPath $env:MONITORPC_SOURCE -PathType Leaf)) { exit 1 }; $date=(Get-Item -LiteralPath $env:MONITORPC_SOURCE).LastWriteTimeUtc; foreach ($file in 'monitor.py','versao.py','requirements.txt','requirements-build.txt','gerar_exe.bat') { if ([IO.File]::GetLastWriteTimeUtc((Join-Path $PWD $file)) -gt $date) { exit 1 } }"
if errorlevel 1 (
    call gerar_exe.bat /quiet
    if errorlevel 1 goto erro
)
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
  "[IO.Directory]::CreateDirectory($dir) | Out-Null;" ^
  "[IO.Directory]::CreateDirectory($startup) | Out-Null;" ^
  "Copy-Item -LiteralPath $env:MONITORPC_SOURCE -Destination ($exe+'.new') -Force;" ^
  "$apps=@(Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | Where-Object { $_.Path -eq $exe });" ^
  "foreach ($app in $apps) { if (!$app.HasExited) { $app.Kill() } };" ^
  "foreach ($app in $apps) { if (!$app.WaitForExit(10000)) { throw 'MonitorPC ainda em uso.' } };" ^
  "Move-Item -LiteralPath ($exe+'.new') -Destination $exe -Force;" ^
  "$sc=$shell.CreateShortcut($link);" ^
  "$sc.TargetPath=$exe;" ^
  "$sc.WorkingDirectory=$dir;" ^
  "$sc.Arguments='';" ^
  "$sc.Save();" ^
  "if ($shell.CreateShortcut($link).TargetPath -ne $exe) { throw 'Erro ao verificar atalho.' };" ^
  "$p=Start-Process -FilePath $exe -WorkingDirectory $dir -WindowStyle Hidden -PassThru;" ^
  "if ($p.WaitForExit(5000)) { throw 'Atalho criado, mas MonitorPC encerrou nos primeiros 5 segundos. Execute monitor.py no terminal para diagnosticar (README, secao 18).' };" ^
  "Write-Host ('MonitorPC iniciado e configurado para o login: '+$exe)" ^
  "} catch { Write-Host ('Erro: '+$_) -ForegroundColor Red; exit 1 };"
if errorlevel 1 goto erro
popd
if /i not "%~1"=="/quiet" pause
exit /b 0
:erro
popd
if /i not "%~1"=="/quiet" pause
exit /b 1
