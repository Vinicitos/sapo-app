$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Test-Path -LiteralPath '.env')) {
    $sapoRandom = New-Object byte[] 32
    $sapoGenerator = [System.Security.Cryptography.RandomNumberGenerator]::Create()
    $sapoGenerator.GetBytes($sapoRandom)
    $sapoPassword = ([BitConverter]::ToString($sapoRandom)).Replace('-', '').ToLowerInvariant()
    $sapoGenerator.GetBytes($sapoRandom)
    $sapoRootPassword = ([BitConverter]::ToString($sapoRandom)).Replace('-', '').ToLowerInvariant()
    $sapoGenerator.Dispose()
    @("MARIADB_USER=sapo", "MARIADB_PASSWORD=$sapoPassword", "MARIADB_DATABASE=sapo", "MARIADB_ROOT_PASSWORD=$sapoRootPassword", "COOKIE_SECURE=false", "SAPO_WEB_PORT=5173", "SAPO_API_PORT=8000") | Set-Content -LiteralPath '.env' -Encoding utf8
}
docker compose up --build -d --wait
if ($LASTEXITCODE -ne 0) { throw 'SAPO could not start. Check Docker Desktop and retry.' }
$sapoPortLine = Get-Content -LiteralPath '.env' | Where-Object { $_ -match '^SAPO_WEB_PORT=' }
$sapoPort = if ($sapoPortLine) { ($sapoPortLine -split '=', 2)[1] } else { '5173' }
Write-Host "SAPO: http://localhost:$sapoPort"
