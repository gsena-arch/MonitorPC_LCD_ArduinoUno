$ErrorActionPreference = 'Stop'
try {
    $startup = [Environment]::GetFolderPath('Startup')
    if (-not $startup) { throw 'Pasta de inicializacao nao encontrada.' }
    $shortcutPath = Join-Path $startup 'MonitorPC.lnk'
    if (Test-Path -LiteralPath $shortcutPath) { Remove-Item -LiteralPath $shortcutPath -Force }
    $exe = Join-Path $env:LOCALAPPDATA 'MonitorPC\MonitorPC.exe'
    Get-Process -Name MonitorPC -ErrorAction SilentlyContinue | ForEach-Object {
        if ($_.Path -eq $exe) { Stop-Process -Id $_.Id -Force -ErrorAction Stop }
    }
    Write-Host 'Inicializacao desativada. Executavel e logs preservados.'
    exit 0
} catch { Write-Host "Erro: $_" -ForegroundColor Red; exit 1 }
