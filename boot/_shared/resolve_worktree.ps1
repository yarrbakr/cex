# boot/_shared/resolve_worktree.ps1
# Wave 2 of spec_n07_per_cell_worktrees.md
#
# Sourced by every nucleus boot script (boot/n0X.ps1, boot/n0X_codex.ps1, etc.)
# AFTER $cexRoot is computed and AFTER Set-Location $env:CEX_ROOT runs.
#
# Behavior contract:
#   - If CEX_WORKTREE_DIR is set AND points to an existing directory:
#       cd into it (Set-Location), announce path + branch.
#       Each subsequent git add / git commit operates on that worktree's
#       private .git/index, so concurrent grid cells cannot collide.
#   - If CEX_WORKTREE_DIR is set but missing: warn + stay in repo root.
#   - If CEX_WORKTREE_DIR is unset: legacy mode, operate on main repo
#     (silent -- no announcement, identical to today's behavior).
#
# Idempotent: sourcing twice is a no-op (Set-Location into the same path).
# ASCII-only (UTF-8 BOM allowed per .claude/rules/ascii-code-rule.md).

if ($env:CEX_WORKTREE_DIR) {
    $wtPath = $env:CEX_WORKTREE_DIR

    # Convert to absolute if relative (relative to current working dir, which
    # the caller has just set to $env:CEX_ROOT, i.e. repo root).
    if (-not [System.IO.Path]::IsPathRooted($wtPath)) {
        $wtPath = Join-Path (Get-Location).Path $wtPath
    }

    if (Test-Path $wtPath) {
        Set-Location $wtPath
        $branch = if ($env:CEX_WORKTREE_BRANCH) { $env:CEX_WORKTREE_BRANCH } else { "(env CEX_WORKTREE_BRANCH unset)" }
        Write-Host "[BOOT] Operating in worktree: $wtPath" -ForegroundColor Cyan
        Write-Host "[BOOT] Branch: $branch" -ForegroundColor Cyan
        Write-Host "[BOOT] Each git add/commit operates on this worktree's private .git/index" -ForegroundColor DarkCyan
    } else {
        Write-Host "[BOOT] WARN: CEX_WORKTREE_DIR set ($wtPath) but does not exist -- staying in repo root (legacy mode)" -ForegroundColor Yellow
    }
}
# else: legacy mode -- no worktree assigned, operating on main repo.
# (This is the default when dispatch.sh did NOT pass -w to grid mode.)
