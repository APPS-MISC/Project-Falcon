# PF-UAE-MKT-ECO-0001 - UAE Economy and Investment Outlook

## Repository placement

Copy the package folders into the root of the Project Falcon repository and allow Windows to merge them.

```text
03_UAE/01_Country_Intelligence/Economy_Investment_Outlook/
11_Data/Asset_Catalogue/sidecars/
13_Publications/DOCX/
13_Publications/PDF/
```

## Metadata validation

From `11_Data\Asset_Catalogue\scripts` run:

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata "..\sidecars\PF-UAE-MKT-ECO-0001.yaml" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\PF-UAE-MKT-ECO-0001_metadata_validation.json"
```

After a PASS result, apply the metadata and append/update the authoritative CSV manifest:

```powershell
python .\apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" --metadata "..\sidecars\PF-UAE-MKT-ECO-0001.yaml" --profile "..\profile\project_falcon_metadata_profile.yaml" --vocab "..\vocabularies\project_falcon_controlled_vocabularies.yaml" --manifest "..\manifest\project_falcon_asset_manifest.csv" --report "..\logs\PF-UAE-MKT-ECO-0001_metadata_application.json" --apply --update-manifest
```

The managed XLSX asset catalogue is not replaced by this package because the local repository may contain newer checksums and application records. Refresh that managed view from the authoritative CSV at the next catalogue issue.

## Git commit

```powershell
git status
git add .
git commit -m "Issue UAE economy and investment outlook 0.1"
```
