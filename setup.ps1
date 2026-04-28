# CEX Setup -- run once after cloning, then 'cex' works from any terminal
# Usage: .\setup.ps1
#   --uninstall   Remove cex from profile and env var
#
# After setup, these commands are available from any directory:
#   cex          N07 Orchestrator (main entry point)
#   cex-n01      N01 Intelligence (research, analysis)
#   cex-n02      N02 Marketing (copy, brand, campaigns)
#   cex-n03      N03 Engineering (build artifacts)
#   cex-n04      N04 Knowledge (docs, RAG, indexing)
#   cex-n05      N05 Operations (test, deploy, CI/CD)
#   cex-n06      N06 Commercial (pricing, sales, monetization)
#
# Run multiple nuclei in parallel by opening separate terminals.

param([switch]$Uninstall)

$cexHome = $PSScriptRoot
$markerStart = "# --- CEX-AUTO-SETUP-BEGIN ---"
$markerEnd = "# --- CEX-AUTO-SETUP-END ---"
$profilePath = $PROFILE.CurrentUserAllHosts  # works across PS 5.1 + PS 7

# --- Uninstall mode ---
if ($Uninstall) {
    [Environment]::SetEnvironmentVariable("CEX_HOME", $null, "User")
    if (Test-Path $profilePath) {
        $lines = Get-Content $profilePath
        $inBlock = $false
        $clean = @()
        foreach ($line in $lines) {
            if ($line -match "CEX-AUTO-SETUP-BEGIN") { $inBlock = $true; continue }
            if ($line -match "CEX-AUTO-SETUP-END") { $inBlock = $false; continue }
            if (-not $inBlock) { $clean += $line }
        }
        $clean | Set-Content $profilePath -Encoding utf8
    }
    Write-Host "[OK] CEX removed from profile and environment." -ForegroundColor Green
    Write-Host "     Restart your terminal to apply." -ForegroundColor DarkGray
    return
}

# --- Install mode ---

# 1. Set persistent env var (survives reboots)
$existing = [Environment]::GetEnvironmentVariable("CEX_HOME", "User")
if ($existing -and $existing -ne $cexHome) {
    Write-Host "[WARN] CEX_HOME was: $existing" -ForegroundColor Yellow
    Write-Host "       Updating to: $cexHome" -ForegroundColor Yellow
}
[Environment]::SetEnvironmentVariable("CEX_HOME", $cexHome, "User")
$env:CEX_HOME = $cexHome

# 2. Ensure $PROFILE exists
if (-not (Test-Path $profilePath)) {
    $profileDir = Split-Path $profilePath
    if (-not (Test-Path $profileDir)) {
        New-Item -Path $profileDir -ItemType Directory -Force | Out-Null
    }
    New-Item -Path $profilePath -ItemType File -Force | Out-Null
    Write-Host "[OK] Created profile: $profilePath" -ForegroundColor Green
}

# 3. Remove old block if present (idempotent re-run)
$profileContent = Get-Content $profilePath -Raw -EA SilentlyContinue
if ($profileContent -and $profileContent.Contains("CEX-AUTO-SETUP")) {
    $lines = Get-Content $profilePath
    $inBlock = $false
    $clean = @()
    foreach ($line in $lines) {
        if ($line -match "CEX-AUTO-SETUP-BEGIN|CEX-AUTO-SETUP ---$") { $inBlock = $true; continue }
        if ($line -match "CEX-AUTO-SETUP-END|CEX-AUTO-SETUP ---$") {
            if ($inBlock) { $inBlock = $false; continue }
        }
        if (-not $inBlock) { $clean += $line }
    }
    $clean | Set-Content $profilePath -Encoding utf8
}

# 4. Write fresh setup block
$block = @"

$markerStart
`$env:CEX_HOME = "$cexHome"
function cex     { & "`$env:CEX_HOME\boot\cex.ps1" }
function cex-n01 { & "`$env:CEX_HOME\boot\n01.ps1" }
function cex-n02 { & "`$env:CEX_HOME\boot\n02.ps1" }
function cex-n03 { & "`$env:CEX_HOME\boot\n03.ps1" }
function cex-n04 { & "`$env:CEX_HOME\boot\n04.ps1" }
function cex-n05 { & "`$env:CEX_HOME\boot\n05.ps1" }
function cex-n06 { & "`$env:CEX_HOME\boot\n06.ps1" }
$markerEnd
"@
Add-Content -Path $profilePath -Value $block -Encoding utf8
Write-Host "[OK] CEX commands added to profile." -ForegroundColor Green

# 5. Summary
Write-Host ""
Write-Host "  CEX_HOME = $cexHome" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Commands available after restart:" -ForegroundColor White
Write-Host "    cex          N07 Orchestrator (main)" -ForegroundColor Cyan
Write-Host "    cex-n01      N01 Intelligence" -ForegroundColor DarkCyan
Write-Host "    cex-n02      N02 Marketing" -ForegroundColor DarkCyan
Write-Host "    cex-n03      N03 Engineering" -ForegroundColor DarkCyan
Write-Host "    cex-n04      N04 Knowledge" -ForegroundColor DarkCyan
Write-Host "    cex-n05      N05 Operations" -ForegroundColor DarkCyan
Write-Host "    cex-n06      N06 Commercial" -ForegroundColor DarkCyan
Write-Host ""
Write-Host "  Restart your terminal, then type 'cex' from anywhere." -ForegroundColor White
Write-Host "  Run nuclei in parallel: open separate terminals." -ForegroundColor DarkGray
Write-Host "  To remove: cd `"$cexHome`"; .\setup.ps1 -Uninstall" -ForegroundColor DarkGray
