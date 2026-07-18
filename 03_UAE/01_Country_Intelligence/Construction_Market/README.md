# PF-UAE-MKT-CON-0001 - UAE Construction Market

**Issue:** 0.1  
**Status:** For Stakeholder Review  
**Evidence cut-off:** 18 July 2026

## Repository placement

Copy the `03_UAE`, `11_Data` and `13_Publications` folders into the Project Falcon repository root and allow Windows to merge them.

The evidence workbook is a component of the same controlled asset. It is not assigned a separate document number.

## Validate the new sidecar

Open PowerShell in `11_Data\Asset_Catalogue\scripts` and run:

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata "..\sidecars\PF-UAE-MKT-CON-0001.yaml" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\PF-UAE-MKT-CON-0001_validation.json"
```

## Apply metadata and update the authoritative CSV manifest

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata "..\sidecars\PF-UAE-MKT-CON-0001.yaml" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\PF-UAE-MKT-CON-0001_application.json" --apply --update-manifest
```

## Commit

```powershell
git status
git add .
git commit -m "Issue UAE construction market 0.1"
```

## Controlled position

The asset supports continued UAE construction-market research, particularly in Dubai and Abu Dhabi. It does not authorise establishment, capital commitment, broad turnkey entry or bidding without named project, client, procurement, qualification and commercial evidence.
