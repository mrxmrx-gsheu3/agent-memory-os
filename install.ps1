$ErrorActionPreference = "Stop"
$SkillName = "agent-memory-os"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Installing $SkillName (Starlake)..." -ForegroundColor Cyan

New-Item -ItemType Directory -Force -Path "$HOME\.agent-memory-os" | Out-Null

$Targets = @(
    "$HOME\.claude\skills\$SkillName",
    "$HOME\.gemini\skills\$SkillName",
    "$HOME\.codex\skills\$SkillName"
)

foreach ($Target in $Targets) {
    $Parent = Split-Path -Parent $Target
    New-Item -ItemType Directory -Force -Path $Parent | Out-Null
    if (Test-Path $Target) { Remove-Item -Recurse -Force $Target }
    Copy-Item -Recurse -Force -Path $ScriptDir -Destination $Target
    if (Test-Path "$Target\.git") { Remove-Item -Recurse -Force "$Target\.git" }
    Write-Host "  -> Installed to $Target" -ForegroundColor Green
}

Write-Host ""
Write-Host "Done! Try:" -ForegroundColor Cyan
Write-Host "  python `"$HOME\.claude\skills\$SkillName\scripts\memory_os.py`" stats"
Write-Host "  python `"$HOME\.claude\skills\$SkillName\scripts\memory_ui.py`" --port 8822"
