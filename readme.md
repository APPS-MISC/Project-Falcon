# Project Falcon UAE OVR Controlled Correction Package

## Control decision

`PF-UAE-MKT-GEN-0001` and `PF-UAE-MKT-GEN-0002` were interim identifiers that duplicated the MDR-planned asset `PF-UAE-MKT-OVR-0001 - UAE Country and Market Overview`.

This package corrects the active repository to one controlled asset:

```text
PF-UAE-MKT-OVR-0001
UAE Country and Market Overview
Issue 0.1 - Initial Country Market Baseline
```

The evidence workbook is a governed component of `PF-UAE-MKT-OVR-0001`; it is not a second controlled asset.

## Package effects

- Adds the corrected OVR Markdown, DOCX, PDF, XLSX and figures.
- Adds the corrected OVR YAML sidecar and example.
- Updates the Phase 1 mobilisation sidecar downstream reference.
- Replaces the managed XLSX asset catalogue with the corrected ten-asset view.
- Corrects the Metadata Implementation Pack example and existing-asset inventory.
- Provides a safe migration script that archives the obsolete GEN files and patches the authoritative CSV manifest without discarding existing checksum data.

## Repository placement

Extract this ZIP and copy all folders into the root of:

```text
C:\Users\EHaykal\Documents\Project Falcon
```

Allow Windows to merge and replace files when prompted.

The active UAE asset will be located at:

```text
03_UAE\01_Country_Intelligence\Market_Overview\
├── source\
├── figures\
├── registers\
└── evidence\
```

## Migration sequence

Open PowerShell in:

```text
C:\Users\EHaykal\Documents\Project Falcon\11_Data\Asset_Catalogue\scripts
```

### 1. Dry-run the migration

```powershell
python .\migrate_uae_market_asset_to_ovr.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon"
```

Review the JSON output and this file:

```text
11_Data\Asset_Catalogue\logs\uae_market_ovr_migration_report.json
```

### 2. Apply the migration

```powershell
python .\migrate_uae_market_asset_to_ovr.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --apply
```

The obsolete GEN files are moved to:

```text
99_Archive\Superseded_UAE_Market_Baseline_GEN\<timestamp>\
```

The authoritative CSV manifest is backed up before modification.

### 3. Validate all active metadata

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata-dir "..\sidecars" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\metadata_validation_report.json"
```

All active sidecars should return `[PASS]`.

### 4. Reapply canonical metadata and refresh checksums

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata-dir "..\sidecars" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\metadata_application_report.json" --apply --apply-all --update-manifest
```

### 5. Confirm the correction

```powershell
git status
```

Confirm that:

- `PF-UAE-MKT-OVR-0001` is active.
- No `PF-UAE-MKT-GEN-0001` or `PF-UAE-MKT-GEN-0002` file remains in an active folder.
- The obsolete files appear only under `99_Archive` and Git history.
- The CSV manifest contains one OVR row and no GEN rows.
- The managed XLSX catalogue lists ten controlled assets.

### 6. Commit

```powershell
git add .
git commit -m "Correct UAE market overview asset numbering and metadata"
```

## Next programme item

After this correction is committed, continue the UAE path with:

```text
PF-UAE-MKT-ECO-0001 - UAE Economy and Investment Outlook
```
