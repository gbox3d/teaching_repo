<#
export_evidence.ps1 - saves the work/ repository as evidence after the merge commit.

  evidence/merge.bundle : every branch of work/ (git clone evidence/merge.bundle opens it)
  evidence/graph.txt    : git log --graph --oneline --all

Usage (run in this folder):
  powershell -ExecutionPolicy Bypass -File .\export_evidence.ps1
  pwsh -ExecutionPolicy Bypass -File .\export_evidence.ps1

This file uses ASCII only, so Windows PowerShell 5.1 and PowerShell 7 read it the same way.
#>

$ErrorActionPreference = "Continue"
if (Test-Path variable:PSNativeCommandUseErrorActionPreference) {
    $PSNativeCommandUseErrorActionPreference = $false
}

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$repo = Join-Path $here "work"
$evidence = Join-Path $here "evidence"
if (-not (Test-Path (Join-Path $repo ".git"))) {
    Write-Host "work/ repository not found. Run make_conflict.ps1 first."
    exit 1
}
if (Test-Path (Join-Path $repo ".git\MERGE_HEAD")) {
    Write-Host "The merge is not committed yet. In work/, run git add settings.env and git commit first."
    exit 1
}

New-Item -ItemType Directory -Force -Path $evidence | Out-Null
$bundle = Join-Path $evidence "merge.bundle"
if (Test-Path $bundle) { Remove-Item -Force $bundle }
git -C $repo bundle create $bundle --all
if ($LASTEXITCODE -ne 0) {
    Write-Host "git bundle create failed."
    exit 1
}
$graph = @(git -C $repo log --graph --oneline --all)
[System.IO.File]::WriteAllLines((Join-Path $evidence "graph.txt"), [string[]]$graph, (New-Object System.Text.UTF8Encoding($false)))

Write-Host "Saved: evidence/merge.bundle, evidence/graph.txt"
Write-Host ""
Get-Content -Path (Join-Path $evidence "graph.txt")
