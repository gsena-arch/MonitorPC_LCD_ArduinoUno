$ErrorActionPreference = 'Stop'
try {
    $source = Join-Path $PSScriptRoot 'dist\MonitorPC.exe'
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { throw 'Execute gerar_exe.bat primeiro.' }
    $dest = Join-Path $env:LOCALAPPDATA 'MonitorPC'
    $exe = Join-Path $dest 'MonitorPC.exe'
    $startup = [Environment]::GetFolderPath('Startup')
    if (-not $startup) { throw 'Pasta de inicializacao nao encontrada.' }
    $shortcutPath = Join-Path $startup 'MonitorPC.lnk'
    New-Item -ItemType Directory -Path $dest -Force | Out-Null
    # Stop only the current user's installed copy before updating.
    Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Path -eq $exe) { Stop-Process -Id $_.Id -Force -ErrorAction Stop; Wait-Process -Id $_.Id -ErrorAction SilentlyContinue }
    }
    Copy-Item -LiteralPath $source -Destination $exe -Force
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut($shortcutPath)
    $shortcut.TargetPath = $exe
    $shortcut.WorkingDirectory = $dest
    $shortcut.Description = 'MonitorPC - monitoramento do Arduino'
    $shortcut.Save()
    Start-Process -FilePath $exe -WorkingDirectory $dest
    Write-Host "Instalado: $exe"
    Write-Host 'Inicializacao automatica configurada para o login do usuario atual.'
    Write-Host "Logs: $dest\monitor.log"
    Write-Host 'Se instalou a versao anterior com tarefas agendadas, remova-as separadamente.'
    exit 0
} catch { Write-Host "Erro: $_" -ForegroundColor Red; exit 1 }
