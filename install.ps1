<#
.SYNOPSIS
    Installs all 6 Educational Content QC MIT skills + slash command into
    Claude Code, OpenAI Codex, and/or Google Antigravity on Windows.

.EXAMPLE
    powershell -ExecutionPolicy Bypass -File .\install.ps1
    powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude
    powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all -Force
#>
param(
    [ValidateSet("all", "claude", "codex", "antigravity")]
    [string]$Target = "all",
    [switch]$Force
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillsSrc = Join-Path $RepoRoot ".agents\skills"
$CmdSrc = Join-Path $RepoRoot ".claude\commands\qc.md"

if (-not (Test-Path $SkillsSrc)) {
    throw "Skills directory not found: $SkillsSrc"
}

function Install-SkillsTo {
    param([string]$Label, [string]$DestRoot)
    Write-Host "`n[$Label] -> $DestRoot" -ForegroundColor Cyan
    New-Item -ItemType Directory -Force -Path $DestRoot | Out-Null
    Get-ChildItem -Path $SkillsSrc -Directory | ForEach-Object {
        $dstSkill = Join-Path $DestRoot $_.Name
        if ((Test-Path $dstSkill) -and (-not $Force)) {
            Write-Host "  SKIP  $($_.Name) (already exists; pass -Force to update)" -ForegroundColor Yellow
        } else {
            if (Test-Path $dstSkill) { Remove-Item -Recurse -Force $dstSkill }
            Copy-Item -Recurse -Force $_.FullName $dstSkill
            Write-Host "  OK    $($_.Name)" -ForegroundColor Green
        }
    }
}

$HomeDir = [Environment]::GetFolderPath("UserProfile")

if ($Target -in @("all", "claude")) {
    Install-SkillsTo -Label "Claude Code Skills" -DestRoot (Join-Path $HomeDir ".claude\skills")
    $ClaudeCmdDir = Join-Path $HomeDir ".claude\commands"
    New-Item -ItemType Directory -Force -Path $ClaudeCmdDir | Out-Null
    $CmdDst = Join-Path $ClaudeCmdDir "qc.md"
    if ((Test-Path $CmdDst) -and (-not $Force)) {
        Write-Host "  SKIP  /qc command (already exists; pass -Force to update)" -ForegroundColor Yellow
    } else {
        Copy-Item -Force $CmdSrc $CmdDst
        Write-Host "  OK    /qc command -> $CmdDst" -ForegroundColor Green
    }
}

if ($Target -in @("all", "codex")) {
    Install-SkillsTo -Label "OpenAI Codex Skills" -DestRoot (Join-Path $HomeDir ".codex\skills")
}

if ($Target -in @("all", "antigravity")) {
    Install-SkillsTo -Label "Google Antigravity Skills" -DestRoot (Join-Path $HomeDir ".gemini\config\skills")
}

Write-Host "`nVerifying bundled skill SHA-256 digests..." -ForegroundColor Cyan
$py = Get-Command python -ErrorAction SilentlyContinue
if ($py) {
    & python (Join-Path $RepoRoot "scripts\verify_skills.py")
    Write-Host "`nChecking openpyxl (needed for Excel .xlsx reports)..." -ForegroundColor Cyan
    $hasOpx = & python -c "import openpyxl; print('OK')" 2>$null
    if ($hasOpx -eq "OK") {
        Write-Host "  OK    openpyxl installed" -ForegroundColor Green
    } else {
        Write-Host "  WARN  openpyxl missing. Run: pip install openpyxl" -ForegroundColor Yellow
    }
} else {
    Write-Host "  WARN  Python not found on PATH. Install Python 3.9+ and openpyxl for .xlsx reports." -ForegroundColor Yellow
}

Write-Host "`nDone! Open this folder in Claude Code, Codex, or Antigravity and share your file." -ForegroundColor Green
