param(
    [ValidateSet('User','Project')]
    [string]$Scope = 'User',
    [string]$Destination,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Skills = @('paper-director', 'research-council')

if (-not $Destination) {
    if ($Scope -eq 'Project') {
        $Destination = Join-Path (Get-Location) '.codex\skills'
    } elseif ($env:CODEX_HOME) {
        $Destination = Join-Path $env:CODEX_HOME 'skills'
    } else {
        $Destination = Join-Path $env:USERPROFILE '.codex\skills'
    }
}

New-Item -ItemType Directory -Path $Destination -Force | Out-Null

foreach ($skill in $Skills) {
    $src = Join-Path $RepoRoot (Join-Path 'skills' $skill)
    if (-not (Test-Path -LiteralPath (Join-Path $src 'SKILL.md'))) {
        throw "Source skill not found or missing SKILL.md: $src"
    }
    $dst = Join-Path $Destination $skill
    if (Test-Path -LiteralPath $dst) {
        if (-not $Force) {
            Write-Host "Skipping existing skill (use -Force to overwrite): $dst" -ForegroundColor Yellow
            continue
        }
        Remove-Item -LiteralPath $dst -Recurse -Force
    }
    Copy-Item -LiteralPath $src -Destination $dst -Recurse -Force
    Write-Host "Installed: $skill -> $dst" -ForegroundColor Green
}

Write-Host ""
Write-Host "Done. Start a new Codex session and ask for paper-director." -ForegroundColor Cyan
Write-Host "Optional specialist skills: see docs/DEPENDENCIES.md" -ForegroundColor DarkGray
