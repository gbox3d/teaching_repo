<#
make_conflict.ps1 - builds a practice repository in work/ and stops at a merge conflict.

Week 2 period 1 did the same conflict by hand (merge_conflict_demo.ps1).
This script only builds the conflict. Resolving it is the task.

Usage (run in this folder):
  powershell -ExecutionPolicy Bypass -File .\make_conflict.ps1
  pwsh -ExecutionPolicy Bypass -File .\make_conflict.ps1

Steps:
  1. git init in work/ (user name and e-mail are set inside work/ only)
  2. main: commit settings.env (4 lines)
  3. branch feature/model: change two lines, commit
  4. main: change the same two lines differently, commit
  5. git merge feature/model -> conflict, stop here

To start over: Remove-Item -Recurse -Force work, then run this script again.
This file uses ASCII only, so Windows PowerShell 5.1 and PowerShell 7 read it the same way.
#>

$ErrorActionPreference = "Continue"
if (Test-Path variable:PSNativeCommandUseErrorActionPreference) {
    $PSNativeCommandUseErrorActionPreference = $false
}

# Values of this problem (the value table)
$Branch         = "feature/model"
$HostLine       = "OLLAMA_HOST=http://localhost:11434"
$Key1           = "OLLAMA_MODEL"
$Key2           = "OLLAMA_TIMEOUT"
$Base1          = "qwen3:8b"
$Base2          = "180"
$Main1          = "qwen3:14b"
$Main2          = "300"
$Feature1       = "qwen3.5:2b"
$Feature2       = "60"
$BaseSubject    = "Add settings.env"
$FeatureSubject = "Use small model with short timeout"
$MainSubject    = "Use large model with long timeout"

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Join-Path $here "work"
$file = Join-Path $repo "settings.env"
if (Test-Path $repo) {
    Write-Host "work/ already exists: $repo"
    Write-Host "To start over: Remove-Item -Recurse -Force work"
    exit 1
}

# settings.env: 4 lines, LF line ends, UTF-8 without BOM
function Write-Settings([string]$Value1, [string]$Value2) {
    $text = "$HostLine`n$Key1=$Value1`n$Key2=$Value2`nHF_TOKEN=`n"
    [System.IO.File]::WriteAllText($file, $text, (New-Object System.Text.UTF8Encoding($false)))
}

function Write-Step([string]$Title) {
    Write-Host ""
    Write-Host ("=" * 60)
    Write-Host $Title
    Write-Host ("=" * 60)
}

Write-Step "1. git init in work/"
New-Item -ItemType Directory -Path $repo | Out-Null
Push-Location $repo
git init -q
git symbolic-ref HEAD refs/heads/main
git config user.name "student01"
git config user.email "student01@example.com"
git config core.autocrlf false
git config commit.gpgsign false
git config merge.conflictStyle merge

Write-Step "2. main: $BaseSubject"
Write-Settings $Base1 $Base2
git add settings.env
git commit -q -m $BaseSubject

Write-Step "3. ${Branch}: $FeatureSubject"
git switch -q -c $Branch
Write-Settings $Feature1 $Feature2
git add settings.env
git commit -q -m $FeatureSubject

Write-Step "4. main: $MainSubject"
git switch -q main
Write-Settings $Main1 $Main2
git add settings.env
git commit -q -m $MainSubject
git log --graph --oneline --all

Write-Step "5. git merge $Branch (a conflict is expected)"
git merge $Branch
Write-Host ""
Write-Host "--- git status --short ---"
git status --short
Write-Host ""
Write-Host "--- work/settings.env ---"
Get-Content -Path $file

Write-Step "Next"
Write-Host "1. Open work/settings.env, remove the three marker lines and keep one line per key."
Write-Host "2. In work/:  git add settings.env"
Write-Host ("3. In work/:  git commit -m `"Merge branch '" + $Branch + "'`"")
Write-Host "4. In this folder:  powershell -ExecutionPolicy Bypass -File .\export_evidence.ps1"
Write-Host "To go back to before the merge:  git merge --abort  (in work/)"
Pop-Location
