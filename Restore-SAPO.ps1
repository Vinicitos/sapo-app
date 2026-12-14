param([Parameter(Mandatory=$true)][string]$BackupFile, [switch]$ValidateOnly, [string]$EnvFile, [string]$ProjectName)
. "$PSScriptRoot/operations/Common.ps1"
$BackupFile = (Resolve-Path -LiteralPath $BackupFile).Path
$manifest = Get-Content -Raw -LiteralPath "$BackupFile.json" | ConvertFrom-Json
if ($manifest.format_version -ne 2 -or $manifest.application -ne 'SAPO' -or $manifest.database_engine -ne 'mariadb' -or $manifest.mariadb_series -ne '11.4') { throw 'Formato incompatível; use backup MariaDB do SAPO / Incompatible backup format' }
$checksum = (Get-FileHash -LiteralPath $BackupFile -Algorithm SHA256).Hash.ToLowerInvariant()
if ($checksum -ne $manifest.sha256) { throw 'Checksum diferente; restauração recusada / Checksum mismatch; restore refused' }
$stream = [IO.File]::OpenRead($BackupFile)
try { $header = New-Object byte[] 2048; $count = $stream.Read($header,0,2048) } finally { $stream.Dispose() }
if ([Text.Encoding]::UTF8.GetString($header,0,$count) -notmatch 'MariaDB dump') { throw 'Arquivo MariaDB inválido / Invalid MariaDB dump' }
$previous = Read-SapoDatabase
$staging = 'sapo_restore_' + [guid]::NewGuid().ToString('N')
$containerFile = "/tmp/$staging.sql"
$created = $false
$validated = $false
try {
    Invoke-SapoCompose cp $BackupFile "db:$containerFile"
    $created = $true
    # Names are generated here; the login name is separately restricted before SQL interpolation.
    Invoke-SapoCompose exec -T db sh -c 'case "$MARIADB_USER" in ""|*[!a-zA-Z0-9_]*) exit 2;; esac; q=$(printf "\047"); MYSQL_PWD="$MARIADB_ROOT_PASSWORD" mariadb -u root -e "CREATE DATABASE $1 CHARACTER SET utf8mb4 COLLATE utf8mb4_bin; GRANT ALL PRIVILEGES ON $1.* TO ${q}$MARIADB_USER${q}@${q}%${q};"' sh $staging
    Invoke-SapoCompose exec -T db sh -c 'MYSQL_PWD="$MARIADB_PASSWORD" mariadb -u "$MARIADB_USER" --default-character-set=utf8mb4 "$1" < "$2"' sh $staging $containerFile
    Invoke-SapoCompose exec -T backend python -m app.operations prepare-restored $staging
    $validated = $true
    if ($ValidateOnly) {
        Write-Host "Backup validado no banco $staging. Banco atual preservado / Current database unchanged."
        return
    }
    $content = [IO.File]::ReadAllText($EnvFile)
    $updated = [regex]::Replace($content, '(?m)^MARIADB_DATABASE=[^\r\n]*', "MARIADB_DATABASE=$staging")
    # Keep the former database intact; rollback metadata contains no credentials.
    $state = [ordered]@{ previous_database=$previous; restored_database=$staging; restored_at=(Get-Date).ToUniversalTime().ToString('o') }
    try {
        Invoke-SapoCompose stop frontend backend
        [IO.File]::WriteAllText((Join-Path (Split-Path -Parent $EnvFile) '.restore.json'), ($state | ConvertTo-Json), [Text.UTF8Encoding]::new($false))
        Write-SapoEnvironment $updated
        Invoke-SapoCompose up -d --wait
    } catch {
        if ([IO.File]::ReadAllText($EnvFile) -ne $content) { Write-SapoEnvironment $content }
        try { Invoke-SapoCompose up -d --wait } catch { throw 'Ativação falhou; configuração anterior reposta. Inicie o SAPO novamente / Previous configuration restored; start SAPO again' }
        throw 'Ativação falhou; banco anterior reativado / Activation failed; former database reactivated'
    }
    Write-Host "Restauração ativada. Banco anterior preservado: $previous / Former database preserved."
    Write-Host 'Entre novamente com a senha do backup / Sign in with the password from the backup'
} finally {
    Invoke-SapoCompose exec -T db rm -f -- $containerFile
    if ($created -and (-not $validated -or $ValidateOnly)) {
        Invoke-SapoCompose exec -T db sh -c 'MYSQL_PWD="$MARIADB_ROOT_PASSWORD" mariadb -u root -e "DROP DATABASE IF EXISTS $1;"' sh $staging
    }
}
