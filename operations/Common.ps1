$ErrorActionPreference = 'Stop'
$SapoRoot = Split-Path -Parent $PSScriptRoot
if (-not $EnvFile) { $EnvFile = Join-Path $SapoRoot '.env' }
$EnvFile = (Resolve-Path -LiteralPath $EnvFile).Path
$ComposeArgs = @('compose', '--project-directory', $SapoRoot, '--env-file', $EnvFile)
if ($ProjectName) { $ComposeArgs += @('--project-name', $ProjectName) }
function Invoke-SapoCompose {
    & docker @ComposeArgs @args
    if ($LASTEXITCODE -ne 0) { throw "Docker falhou / Docker failed ($LASTEXITCODE)" }
}
function Read-SapoDatabase {
    $line = Get-Content -LiteralPath $EnvFile | Where-Object { $_ -match '^MARIADB_DATABASE=' }
    if (@($line).Count -ne 1) { throw 'MARIADB_DATABASE ausente ou duplicado / Missing or duplicate MARIADB_DATABASE' }
    $name = $line.Substring(17)
    if ($name -notmatch '^[a-zA-Z_][a-zA-Z0-9_]{0,62}$') { throw 'Nome do banco inválido / Invalid database name' }
    return $name
}
function Write-SapoEnvironment([string]$Content) {
    $temporary = $EnvFile + '.write-' + [guid]::NewGuid().ToString('N')
    $previousFile = $EnvFile + '.previous-' + [guid]::NewGuid().ToString('N')
    try {
        [IO.File]::WriteAllText($temporary, $Content, [Text.UTF8Encoding]::new($false))
        [IO.File]::Replace($temporary, $EnvFile, $previousFile)
    } finally {
        if (Test-Path -LiteralPath $temporary) { Remove-Item -LiteralPath $temporary }
        if (Test-Path -LiteralPath $previousFile) { Remove-Item -LiteralPath $previousFile }
    }
}
