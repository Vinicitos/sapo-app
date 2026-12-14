param([string]$Email, [string]$EnvFile, [string]$ProjectName)
. "$PSScriptRoot/operations/Common.ps1"
$command = @('exec', 'backend', 'python', '-m', 'app.operations', 'recover-admin')
if ($Email) { $command += @('--email', $Email) }
Invoke-SapoCompose @command
