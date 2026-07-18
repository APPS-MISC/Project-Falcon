param(
    [Parameter(Mandatory=$true)]
    [string]$RepoRoot,
    [switch]$Apply
)

$Script = Join-Path $PSScriptRoot "migrate_uae_market_asset_to_ovr.py"
if ($Apply) {
    python $Script --repo-root $RepoRoot --apply
} else {
    python $Script --repo-root $RepoRoot
}
