---
asset_id: PF-GLB-EA-DAT-0001
asset_class: implementation_pack
title: Project Falcon Metadata Implementation Pack
country_scope:
- GLB
domain:
- EA
- DAT
sector_scope:
- GENERAL
revision: Issue 0.1
status: stakeholder_review
classification: internal_strategic
owner_role: Enterprise Architecture / Data Lead
custodian_role: Programme Management / Document Control
work_package_id: null
issue_date: '2026-07-17'
effective_date: null
evidence_cutoff: null
review_due: null
language: en-AU
source_register: null
parent_assets:
- PF-GLB-GOV-MDR-0001
- PF-GLB-EA-EOM-0001
- PF-GLB-EA-EKAM-0001
- PF-GLB-EA-EDSM-0001
downstream_assets:
- PF-GLB-EA-DAT-0002
- All future controlled assets
supersedes: []
keywords:
- metadata
- asset catalogue
- YAML
- semantic implementation
schema_version: PF-META-1.0
approval_reference: null
confidence: null
file_paths:
  markdown: 11_Data/Asset_Catalogue/source/PF-GLB-EA-DAT-0001_Project_Falcon_Metadata_Implementation_Pack_Issue_0.1.md
  docx: 13_Publications/DOCX/PF-GLB-EA-DAT-0001_Project_Falcon_Metadata_Implementation_Pack_Issue_0.1.docx
  pdf: 13_Publications/PDF/PF-GLB-EA-DAT-0001_Project_Falcon_Metadata_Implementation_Pack_Issue_0.1.pdf
  xlsx: null
  csv: null
  figures: null
  sidecar: 11_Data/Asset_Catalogue/sidecars/PF-GLB-EA-DAT-0001.yaml
---

# Project Falcon Metadata Implementation Pack

## 1. Purpose

This implementation pack converts the approved Project Falcon ontology, knowledge architecture and logical data schema into a compact metadata operating layer. It does not introduce a new governance framework. It defines one canonical machine-readable metadata source and provides repeatable tools for synchronising that metadata across repository assets.

## 2. Operating decision

The YAML sidecar is the authoritative metadata record for each controlled asset. Markdown front matter, DOCX properties, PDF properties and the asset manifest are derived views. Human-readable document-control tables remain part of the publication but shall not be the only metadata source.

## 3. Included components

- Canonical YAML metadata profile.
- JSON Schema for platform-neutral validation.
- Controlled vocabulary YAML and CSV.
- YAML and Markdown templates.
- Initial sidecars for the five foundation manuals, Gate F0, Phase 1 mobilisation, the UAE Country and Market Overview (including its companion evidence workbook), the asset catalogue, and this pack.
- CSV and XLSX asset catalogues.
- Python metadata application and validation utility.
- PowerShell wrappers for validation and controlled batch application.
- Repository copy structure and usage instructions.

## 4. Metadata flow

![Canonical metadata flow](../figures/figure_1_canonical_metadata_flow.png)

The sidecar is maintained once and propagated to the controlled representations. File checksums and application timestamps are written to the asset manifest.

## 5. Canonical metadata profile

Required core fields are:

| Field group | Required content |
|---|---|
| Identity | asset ID, asset class and title |
| Context | country scope, domain and sector scope |
| Control | revision, lifecycle status and classification |
| Accountability | owner and custodian roles |
| Time | issue date and relevant effective/review dates |
| Architecture | schema version, parent and downstream assets |
| Files | repository-relative source and publication paths |

Research and decision assets additionally require an evidence cut-off and source register. Approved or published assets require an effective date and approval reference.

## 6. Controlled vocabularies

Controlled vocabularies are provided for asset class, lifecycle status, classification, country scope, domain, sector, confidence, source authority tier and language. New codes should not be introduced directly in sidecars. They should first be added to the vocabulary register and reviewed for compatibility with the EOM and EDSM.

## 7. Asset manifest

The CSV manifest is the primary machine-oriented catalogue. The XLSX workbook is a readable managed view. Each asset row includes identity, context, lifecycle, accountability, relationships, component paths, SHA-256 checksums and metadata synchronisation status.

## 8. DOCX and PDF implementation

The utility updates standard DOCX core properties and a set of custom Project Falcon properties. It updates the PDF document information dictionary with standard and custom Project Falcon keys. It does not alter visible title-page or document-control text, and it should not be applied to digitally signed PDFs.

## 9. Validation and exception handling

Validation checks mandatory fields, identifier patterns, vocabulary membership and conditional rules. Missing component files are reported but do not invalidate a correctly formed sidecar. Errors prevent file modification. Application reports are retained in JSON form.

## 10. Backfill and future issue process

The initial sidecars provide a controlled backfill starting point for existing foundation and Phase 1 assets. For new assets, the sidecar should be created when the work package is mobilised, not after publication. The manifest should then remain current throughout the asset lifecycle.

## 11. Semantic implementation path

![Semantic implementation path](../figures/figure_2_semantic_implementation_path.png)

The pack preserves a direct future migration route to Microsoft Fabric, a lakehouse catalogue, a semantic model or an ontology service. The EOM defines meaning, the EKAM defines governed knowledge, the EDSM defines structured records, and this pack makes those controls discoverable at file and asset level.

## 12. Repository placement

```text
11_Data/Asset_Catalogue/
├── source/
├── profile/
├── vocabularies/
├── templates/
├── manifest/
├── sidecars/
├── scripts/
├── examples/
├── logs/
└── figures/

13_Publications/
├── DOCX/
└── PDF/
```

## 13. Acceptance checklist

- Metadata profile and JSON Schema present.
- Controlled vocabulary YAML and CSV present.
- Initial asset manifest present in CSV and XLSX.
- Initial sidecars present and validated.
- Metadata application utility executes in validation mode.
- Markdown, DOCX and PDF metadata application tested on a representative controlled asset.
- Backup, checksum and application-report functions tested.
- Repository placement and usage instructions verified.
