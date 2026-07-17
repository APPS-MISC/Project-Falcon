param(
    [string]$RepoRoot
)

$ScriptDir = $PSScriptRoot
if ([string]::IsNullOrWhiteSpace($RepoRoot)) {
    $RepoRoot = (Resolve-Path (Join-Path $ScriptDir "..\..\..")).Path
}

python (Join-Path $ScriptDir "apply_falcon_metadata.py") `
  --repo-root $RepoRoot `
  --metadata-dir (Join-Path $ScriptDir "..\sidecars") `
  --profile (Join-Path $ScriptDir "..\profile\project_falcon_metadata_profile.yaml") `
  --vocab (Join-Path $ScriptDir "..\vocabularies\project_falcon_controlled_vocabularies.yaml") `
  --manifest (Join-Path $ScriptDir "..\manifest\project_falcon_asset_manifest.csv") `
  --report (Join-Path $ScriptDir "..\logs\metadata_application_report.json") `
  --apply --apply-all --update-manifest
