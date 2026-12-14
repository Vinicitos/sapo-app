$ErrorActionPreference = 'Stop'
$sapoFolder = Join-Path $PSScriptRoot 'backups/demo'
New-Item -ItemType Directory -Force -Path $sapoFolder | Out-Null
$sapoEnv = Join-Path $sapoFolder '.env'
if (-not (Test-Path -LiteralPath $sapoEnv)) {
    function New-DemoSecret {
        $bytes = New-Object byte[] 24
        $generator = [System.Security.Cryptography.RandomNumberGenerator]::Create()
        $generator.GetBytes($bytes)
        $generator.Dispose()
        return ([BitConverter]::ToString($bytes)).Replace('-', '').ToLowerInvariant()
    }
    $sapoPassword = New-DemoSecret
    @('MARIADB_USER=sapo', "MARIADB_PASSWORD=$(New-DemoSecret)", 'MARIADB_DATABASE=sapo_demo', "MARIADB_ROOT_PASSWORD=$(New-DemoSecret)",
      'COOKIE_SECURE=false', 'SAPO_WEB_PORT=5175', 'SAPO_API_PORT=8002', 'SAPO_DB_PORT=15435',
      "SAPO_DEMO_PASSWORD=$sapoPassword") | Set-Content -LiteralPath $sapoEnv -Encoding utf8
    @('SAPO · demonstração fictícia', 'http://localhost:5175', 'E-mail: demo@example.test',
      "Senha: $sapoPassword", 'Este arquivo é privado e pertence somente à demonstração.') |
      Set-Content -LiteralPath (Join-Path $sapoFolder 'ACESSO.txt') -Encoding utf8
}
docker compose --project-directory $PSScriptRoot --env-file $sapoEnv --project-name sapo-demo -f (Join-Path $PSScriptRoot 'compose.yaml') -f (Join-Path $PSScriptRoot 'compose.demo.yaml') up --build -d --wait
if ($LASTEXITCODE -ne 0) { throw 'Não foi possível iniciar a demonstração. Consulte o Docker Desktop.' }
Write-Host 'Demonstração SAPO: http://localhost:5175'
Write-Host "Acesso privado: $(Join-Path $sapoFolder 'ACESSO.txt')"
