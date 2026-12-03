param(
    [ValidatePattern('^[A-Za-z0-9_-]+$')][string]$ReviewProfile = 'manual-review',
    [ValidatePattern('^[A-Za-z0-9_-]+$')][string]$CandidateName = 'agreement-refinement-20261127'
)
# Launch only the separate candidate with process-local, disposable preferences/acceptance.
$ErrorActionPreference = 'Stop'
$candidateRoot = Join-Path $PSScriptRoot "vendor/$CandidateName"
$candidateExe = Join-Path $candidateRoot 'output/AudioScribe/AudioScribe.exe'
if (-not (Test-Path -LiteralPath $candidateExe -PathType Leaf)) { throw 'Build the separate candidate first.' }
$profileRoot = Join-Path $candidateRoot "profiles/$ReviewProfile"
$isolatedLocal = Join-Path $profileRoot 'local'
$isolatedRoaming = Join-Path $profileRoot 'roaming'
New-Item -ItemType Directory -Force -Path $isolatedLocal, $isolatedRoaming | Out-Null
$savedLocal = $env:LOCALAPPDATA
$savedRoaming = $env:APPDATA
$savedPath = $env:PATH
try {
    $env:LOCALAPPDATA = $isolatedLocal
    $env:APPDATA = $isolatedRoaming
    $env:PATH = Join-Path $env:SystemRoot 'System32'
    $process = Start-Process -FilePath $candidateExe -WorkingDirectory (Join-Path $candidateRoot 'unrelated-cwd') -WindowStyle Normal -PassThru
    Write-Output "Started isolated review process $($process.Id). Profile: $profileRoot"
} finally {
    $env:LOCALAPPDATA = $savedLocal
    $env:APPDATA = $savedRoaming
    $env:PATH = $savedPath
}
