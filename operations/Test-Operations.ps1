# End-to-end checks use a unique Compose project, volume and temporary credentials.
param([int]$ApiPort = 18003, [int]$WebPort = 15176, [int]$DatabasePort = 15433)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$id = [guid]::NewGuid().ToString('N')
$project = 'sapo-operation-tests-' + $id.Substring(0,8)
$directory = Join-Path ([IO.Path]::GetTempPath()) "sapo-operation-tests-$id"
$null = New-Item -ItemType Directory -Path $directory
$envPath = Join-Path $directory '.env'
$random = New-Object byte[] 32
$generator = [Security.Cryptography.RandomNumberGenerator]::Create()
try { $generator.GetBytes($random) } finally { $generator.Dispose() }
$password = -join ($random | ForEach-Object { $_.ToString('x2') })
[IO.File]::WriteAllText($envPath, "MARIADB_USER=sapo`nMARIADB_PASSWORD=$password`nMARIADB_DATABASE=sapo`nMARIADB_ROOT_PASSWORD=$password-root`nMATURITY_ONLY=false`nSAPO_API_PORT=$ApiPort`nSAPO_WEB_PORT=$WebPort`nSAPO_DB_PORT=$DatabasePort`n", [Text.UTF8Encoding]::new($false))
$compose = @('compose', '--project-directory', $root, '--env-file', $envPath, '--project-name', $project)
$dockerExecutable = (Get-Command docker -CommandType Application | Select-Object -First 1).Source
$operationTestFaults = @{ FailNextUp = $false }
function docker {
    if ($operationTestFaults.FailNextUp -and $args -contains 'up') {
        $operationTestFaults.FailNextUp = $false
        $global:LASTEXITCODE = 1
        return
    }
    & $dockerExecutable @args
}
function Test-Compose { & docker @compose @args; if ($LASTEXITCODE -ne 0) { throw 'Test Docker command failed' } }
function Test-Api([string]$Method, [string]$Path, $Body, $Session) {
    $parameters = @{ Uri="http://127.0.0.1:$ApiPort/api/v1$Path"; Method=$Method; Headers=@{'X-SAPO-Request'='1'}; WebSession=$Session; ContentType='application/json' }
    if ($null -ne $Body) { $parameters.Body = $Body | ConvertTo-Json -Depth 10 }
    return Invoke-RestMethod @parameters
}
try {
    Test-Compose up --build -d --wait
    $session = New-Object Microsoft.PowerShell.Commands.WebRequestSession
    $credentials = @{email='operator@example.test'; password='Operations-fixture-password-123!'}
    $null = Test-Api POST '/auth/setup' @{company='Disposable test company';name='Test operator';email=$credentials.email;password=$credentials.password} $session
    $assessment = Test-Api POST '/maturity/start' $null $session
    $base = "/organizations/$($assessment.organization_id)/assessments/$($assessment.id)"
    $question = $assessment.domains[0].questions[0]
    $answers = @($assessment.domains | ForEach-Object { $_.questions | ForEach-Object { @{question_id=$_.id;value='Não';evidence='Backup fixture evidence'} } })
    $answers[0].value = 'Parcial'
    $null = Test-Api PUT "$base/progress" @{revision=0;answers=$answers} $session
    $companyBase = "/organizations/$($assessment.organization_id)"
    $department = Test-Api POST "$companyBase/departments" @{name='Fixture department'} $session
    $person = Test-Api POST "$companyBase/employees" @{name='Fixture person';email='person@example.test';department_id=$department.id} $session
    $csv = "name,email,department,active`nImported person,imported@example.test,Fixture department,true`n"
    $preview = Test-Api POST "$companyBase/employees/import/preview" @{content=$csv} $session
    $null = Test-Api POST "$companyBase/employees/import" @{content=$csv;digest=$preview.digest} $session
    $programBody = @{title='Fixture awareness program';objectives='Review awareness gaps';audience='Test team';themes='Phishing';responsible='Fixture owner';indicators='Participation target 95%';start_date='2026-11-01';end_date='2026-11-30';assessment_id=$assessment.id;status='planned';activities=@(@{title='Workshop';theme='Phishing';date='2026-11-15';responsible='Fixture owner';indicator='Participation';target='95%'})}
    $program = Test-Api POST "$companyBase/program-plans" $programBody $session
    $recordBody = @{kind='training';title='Fixture training';date='2026-11-15';status='completed';participants=@(@{employee_id=$person.id;completed=$true});method='Fixture instrument v1';evidence='Synthetic completion record'}
    $record = Test-Api POST "$companyBase/program-records" $recordBody $session
    $action = Test-Api POST "$base/actions" @{question_id=$question.id;assessment_revision=1;title='Fixture action';description='Review the program';responsible='Fixture owner';priority='high';document_id='en-getting-started'} $session
    $proposal = Test-Api GET "$companyBase/maturity-policy/proposal" $null $session
    $policy = Test-Api POST "$companyBase/maturity-policy" @{proposal_hash=$proposal.hash;overall_method='equal_domains';reviewed_and_applicable=$true} $session
    $null = Test-Api POST "$base/submit" @{revision=1} $session
    $result = Test-Api POST "$base/complete" @{revision=2;policy_id=$policy.id} $session
    $baselineActions = Test-Api GET "$base/actions" $null $session
    & "$root/Backup-SAPO.ps1" -Directory $directory -EnvFile $envPath -ProjectName $project
    $backup = (Get-ChildItem -LiteralPath $directory -Filter '*.sql').FullName
    $null = Test-Api PUT "$base/actions/$($action.id)" @{revision=0;title='Fixture action';description='Changed after backup';responsible='Fixture owner';priority='low';status='done';evidence='Completed fixture'} $session
    $null = Test-Api PUT "$companyBase/employees/$($person.id)" @{revision=0;name='Fixture person';email='person@example.test';department_id=$department.id;active=$false} $session
    $programBody.revision = 0; $programBody.status = 'archived'
    $null = Test-Api PUT "$companyBase/program-plans/$($program.id)" $programBody $session
    $recordBody.revision=0; $recordBody.participants[0].completed=$false
    $null = Test-Api PUT "$companyBase/program-records/$($record.id)" $recordBody $session
    & "$root/Restore-SAPO.ps1" -BackupFile $backup -ValidateOnly -EnvFile $envPath -ProjectName $project
    $stillActive = Test-Api GET $base $null $session
    $activeActions = Test-Api GET "$base/actions" $null $session
    $activeAction = $activeActions | Where-Object id -eq $action.id
    if ($stillActive.status -ne 'completed' -or $activeAction.status -ne 'done') { throw "Validation changed the active database (status=$($stillActive.status), action=$($activeAction.status))" }
    & "$root/Restore-SAPO.ps1" -BackupFile $backup -EnvFile $envPath -ProjectName $project
    $revoked = $false
    try { $null = Test-Api GET '/auth/me' $null $session } catch { if ([int]$_.Exception.Response.StatusCode -ne 401) { throw }; $revoked=$true }
    if (-not $revoked) { throw 'Restored session was accepted' }
    $session = New-Object Microsoft.PowerShell.Commands.WebRequestSession
    $null = Test-Api POST '/auth/login' $credentials $session
    $restored = Test-Api GET $base $null $session
    if ($restored.domains[0].questions[0].value -ne 'Parcial' -or $restored.domains[0].questions[0].evidence -ne 'Backup fixture evidence') { throw 'Response/evidence were not restored' }
    $plans = Test-Api GET "$base/actions" $null $session
    $restoredAction = $plans | Where-Object id -eq $action.id
    $document = Test-Api GET "$base/actions/$($action.id)/document" $null $session
    if (@($plans).Count -ne $baselineActions.Count -or $restoredAction.priority -ne 'high' -or $restoredAction.status -ne 'planned' -or $document.sha256 -ne $action.document_sha256 -or -not $document.markdown) { throw 'Action/material snapshot was not restored' }
    $preservedResult = Test-Api GET "$base/result" $null $session
    $restoredPeople = Test-Api GET "$companyBase/employees" $null $session
    if ($preservedResult.hash -ne $result.hash -or -not $restoredPeople[0].active) { throw 'Result or employee snapshot was not restored' }
    $restoredPrograms = Test-Api GET "$companyBase/program-plans" $null $session
    if (@($restoredPeople).Count -ne 2 -or -not ($restoredPeople | Where-Object email -eq 'imported@example.test') -or $restoredPrograms[0].status -ne 'planned' -or $restoredPrograms[0].revision -ne 0 -or $restoredPrograms[0].activities[0].target -ne '95%') { throw 'CSV import or program schedule was not restored' }
    $restoredRecords = Test-Api GET "$companyBase/program-records" $null $session
    if (@($restoredRecords).Count -ne 1 -or $restoredRecords[0].revision -ne 0 -or $restoredRecords[0].metrics.completed.rate -ne 100 -or $restoredRecords[0].participants[0].department_name -ne 'Fixture department') { throw 'Program record snapshot or metrics were not restored' }
    $corrupt = Join-Path $directory 'corrupt.sql'
    $bytes = [IO.File]::ReadAllBytes($backup); $bytes[100] = $bytes[100] -bxor 1
    [IO.File]::WriteAllBytes($corrupt, $bytes)
    Copy-Item -LiteralPath "$backup.json" -Destination "$corrupt.json"
    $previous = [IO.File]::ReadAllText($envPath)
    $refused = $false
    try { & "$root/Restore-SAPO.ps1" -BackupFile $corrupt -EnvFile $envPath -ProjectName $project } catch { if ($_.Exception.Message -notmatch 'Checksum') { throw }; $refused=$true }
    if (-not $refused -or [IO.File]::ReadAllText($envPath) -ne $previous) { throw 'Corrupt archive guard failed' }
    $operationTestFaults.FailNextUp = $true
    $rolledBack = $false
    try { & "$root/Restore-SAPO.ps1" -BackupFile $backup -EnvFile $envPath -ProjectName $project } catch { if ($_.Exception.Message -notmatch 'former database reactivated') { throw }; $rolledBack=$true }
    if (-not $rolledBack -or [IO.File]::ReadAllText($envPath) -ne $previous) { throw 'Activation failure did not restore the prior configuration' }
    $null = Test-Api GET $base $null $session
    Write-Host 'Operation checks passed: backup, validation, activation, session revocation, snapshots, corrupt archive rejection and activation rollback.'
} finally {
    Test-Compose down -v --remove-orphans
    # Delete only the unique temporary directory created by this test.
    $resolved = [IO.Path]::GetFullPath($directory)
    $temporaryRoot = [IO.Path]::GetFullPath([IO.Path]::GetTempPath())
    if (-not $resolved.StartsWith($temporaryRoot, [StringComparison]::OrdinalIgnoreCase) -or [IO.Path]::GetFileName($resolved) -ne "sapo-operation-tests-$id") { throw 'Unexpected cleanup path' }
    Remove-Item -LiteralPath $resolved -Recurse
}
