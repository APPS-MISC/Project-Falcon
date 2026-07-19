# Project Falcon — Agent Operating Instructions

These instructions apply to the entire repository. They are designed so a future human or AI agent can continue Project Falcon from the repository without relying on prior chat history.

## Start here

Before changing anything, read these files in order:

1. `PROJECT_STATE.json`
2. `readme.md`
3. `00_Programme_Management/Programme_Control/ROADMAP.csv`
4. `11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv`
5. `14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv`
6. `14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv`
7. `00_Programme_Management/Programme_Control/DELIVERABLE_ACCEPTANCE_CHECKLIST.md`

If these sources conflict, stop and record the conflict in the pull request. Do not silently invent a new programme state.

## Programme decisions

- Gate F0 is closed.
- Phase P1 Country and Sector Evidence is active.
- UAE is the active geography.
- KSA is deferred until the UAE evidence package has completed stakeholder review and Gate M1 readiness checks.
- The next controlled market deliverable is `PF-UAE-MKT-INV-0001 — Infrastructure Investment Pipeline`.
- Work on one controlled asset at a time unless the programme owner explicitly approves parallel delivery.
- This repository is internally classified as strategic programme material. Do not publish it or its derived portal publicly.

## Delivery contract

Every new controlled deliverable must update all relevant layers in the same change:

- Working source, claims, evidence and figure files under the relevant workstream.
- Controlled DOCX and PDF publications under `13_Publications` when required.
- Asset catalogue, manifest row, metadata sidecar and QA evidence under `11_Data/Asset_Catalogue`.
- Master source manifest, source-usage map, local evidence pack and derived-figure index under `14_Miscellaneous_Data`.
- `PROJECT_STATE.json`, `ROADMAP.csv`, `CHANGELOG.md` and the stakeholder HTML portal when programme status changes.

Never treat a PDF or DOCX alone as a complete deliverable. The controlled asset is the document plus its evidence, metadata, lineage, validation and programme-state updates.

## Evidence rules

- Prefer authoritative primary sources: legislation, government portals, statistical agencies, official budget and procurement material, regulator publications and issuer/project-owner documents.
- Every material claim must map to at least one registered source.
- Record publisher, title, publication/access date, URL or local archive path, source tier, purpose, claim relationship and review trigger.
- Archive decision-critical, volatile or revision-prone originals where licensing permits. Keep provenance and do not replace a source file without preserving its identity and revision history.
- Revalidate time-sensitive legal, procurement, institutional, economic and project-pipeline claims immediately before controlled issue.
- Do not fabricate citations, IDs, dates, asset numbers, approval states or evidence.

## Repository hygiene

- Use Git LFS for PDF, DOCX, XLSX and PPTX files.
- Keep branch scope limited to one deliverable or one clearly defined repository-enablement change.
- Preserve unrelated user changes.
- Do not rewrite published history or delete controlled evidence without explicit approval and a recorded replacement path.
- Use `main` as the integration branch and submit changes through a pull request.
- Run `python tools/validate_project_falcon.py` before requesting review.

## Definition of done

A deliverable is ready for stakeholder review only when the reusable checklist passes, the validation script reports no errors, source lineage is complete, publication outputs open correctly, and the programme registers agree on ID, title, issue, status and paths.

