param([string]$Directory, [string]$EnvFile, [string]$ProjectName)
. "$PSScriptRoot/operations/Common.ps1"
if (-not $Directory) { $Directory = Join-Path $SapoRoot 'backups' }
$null = New-Item -ItemType Directory -Force -Path $Directory
$Directory = (Resolve-Path -LiteralPath $Directory).Path
$id = [guid]::NewGuid().ToString('N')
$name = 'sapo-' + (Get-Date -Format 'yyyyMMdd-HHmmss') + '-' + $id.Substring(0,8) + '.sql'
$containerFile = "/tmp/sapo-$id.sql"
$destination = Join-Path $Directory $name
$partial = "$destination.partial"
$database = Read-SapoDatabase
try {
    Invoke-SapoCompose exec -T db sh -c 'umask 077; MYSQL_PWD="$MARIADB_PASSWORD" mariadb-dump -u "$MARIADB_USER" --single-transaction --quick --skip-lock-tables --hex-blob --default-character-set=utf8mb4 --result-file="$2" "$1"' sh $database $containerFile
    # docker cp preserves binary bytes, including on Windows PowerShell 5.1.
    Invoke-SapoCompose cp "db:$containerFile" $partial
    $checksum = (Get-FileHash -LiteralPath $partial -Algorithm SHA256).Hash.ToLowerInvariant()
    $manifest = [ordered]@{ format_version=2; application='SAPO'; created_at=(Get-Date).ToUniversalTime().ToString('o'); database_engine='mariadb'; mariadb_series='11.4'; sha256=$checksum; file=$name }
    Move-Item -LiteralPath $partial -Destination $destination
    [IO.File]::WriteAllText("$destination.json", ($manifest | ConvertTo-Json), [Text.UTF8Encoding]::new($false))
    Write-Host "Backup: $destination"
    Write-Host 'Guarde o .sql e seu .json juntos / Keep the .sql and .json together'
} finally {
    Invoke-SapoCompose exec -T db rm -f -- $containerFile
}
