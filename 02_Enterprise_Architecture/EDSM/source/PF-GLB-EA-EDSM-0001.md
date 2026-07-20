---
asset_id: PF-GLB-EA-EDSM-0001
asset_class: controlled_manual
title: Enterprise Data Schema Manual
country_scope:
- GLB
domain:
- EA
- DAT
sector_scope:
- GENERAL
revision: Rev 0
status: approved
classification: internal_strategic
owner_role: Project Falcon Programme Director
custodian_role: Enterprise Architecture / Data Lead
work_package_id: null
issue_date: '2026-07-16'
effective_date: '2026-07-17'
evidence_cutoff: null
review_due: '2027-07-17'
language: en-AU
source_register: null
parent_assets:
- PF-GLB-GOV-MDR-0001
- PF-GLB-EA-EOM-0001
- PF-GLB-EA-EKAM-0001
downstream_assets:
- PF-GLB-EA-PWBS-0001
supersedes:
- Issues 0.1-0.4
keywords:
- data schema
- records
- validation
- metadata
schema_version: PF-META-1.0
approval_reference: Gate F0
confidence: null
file_paths:
  markdown: 02_Enterprise_Architecture/EDSM/source/PF-GLB-EA-EDSM-0001.md
  docx: 13_Publications/DOCX/PF-GLB-EA-EDSM-0001_Enterprise_Data_Schema_Manual_Rev0_Corrected.docx
  pdf: 13_Publications/PDF/PF-GLB-EA-EDSM-0001_Enterprise_Data_Schema_Manual_Rev0_Corrected.pdf
  xlsx: null
  csv: null
  figures: null
  sidecar: 11_Data/Asset_Catalogue/sidecars/PF-GLB-EA-EDSM-0001.yaml
---

# Enterprise Data Schema Manual

## Controlled source index

This repository source binds the approved logical data architecture to its controlled DOCX and corrected PDF publications. The full authored Revision 0 baseline is maintained in the publication files referenced in the metadata above.

The EDSM defines the minimum technology-neutral record, field, identifier, relationship, provenance, validation, exchange, versioning, security, stewardship and responsible-AI data controls required by Project Falcon.

## Control position

- The EOM governs semantic meaning.
- The EKAM governs knowledge organisation and evidence use.
- The EDSM governs logical records and exchange structures.
- The PWBS governs implementation work, ownership and acceptance.
- Physical platform selection, database design and UI configuration remain downstream implementation decisions.

## Initial implementation rule

Controlled Markdown, YAML, CSV, XLSX, DOCX and PDF may coexist. Conformance depends on preserving identity, context, provenance, validation, status, ownership and controlled relationships, not on selecting a particular software platform.

## Authoritative publication

Use the corrected Revision 0 DOCX/PDF listed in `file_paths` for the complete manual content. This Markdown file is the canonical repository index and metadata-bearing source for automated validation and discovery.
