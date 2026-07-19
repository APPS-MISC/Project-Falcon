# Project Falcon

Project Falcon is an enterprise market-intelligence and market-entry programme. It turns country and sector research into a governed, traceable and reusable knowledge base for enterprise decisions.

## Current programme position

- Gate F0 Foundation: **closed**
- Active phase: **P1 — Country and Sector Evidence**
- Active geography: **UAE**
- KSA: **deferred until the UAE evidence package completes review**
- Next controlled deliverable: **PF-UAE-MKT-INV-0001 — Infrastructure Investment Pipeline**

The machine-readable current state is maintained in `PROJECT_STATE.json`.

## How the repository works

Project Falcon maintains one controlled chain:

`source → claim → working asset → controlled publication → decision → review trigger`

The repository is therefore more than a publication store. Each deliverable includes its supporting evidence, figures, metadata, lineage, QA records and updates to the shared programme registers.

## Repository map

| Area | Purpose |
|---|---|
| `00_Programme_Management` | Programme controls, mobilisation, roadmap and acceptance gates |
| `01_Governance` | Master Document Register and governance controls |
| `02_Enterprise_Architecture` | Ontology, knowledge architecture, data schemas and PWBS |
| `03_UAE` | UAE country and sector intelligence workstreams |
| `11_Data/Asset_Catalogue` | Canonical controlled-asset metadata and validation evidence |
| `13_Publications` | Controlled DOCX, PDF and stakeholder HTML outputs |
| `14_Miscellaneous_Data` | Evidence packs, source registers, usage maps and derived-figure indexes |
| `tools` | Repository validation and stakeholder-portal generation |

## Starting a new deliverable

1. Read `AGENTS.md` and `PROJECT_STATE.json`.
2. Confirm the next asset in `00_Programme_Management/Programme_Control/ROADMAP.csv`.
3. Create a focused branch for one asset.
4. Build the evidence pack and register sources before drafting conclusions.
5. Produce working and controlled outputs using the canonical schemas.
6. Update asset, source, figure, roadmap and programme-state registers together.
7. Run `python tools/validate_project_falcon.py` and the reusable acceptance checklist.
8. Submit the change through a pull request for review.

## Stakeholder presentation

The portable presentation is `13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html`. It is a self-contained HTML file that can be opened locally in a browser. The private hosted portal presents the same programme narrative with interactive filters and presentation mode.

## Important evidence limitation

The repository is sufficient for a future agent to continue under the programme controls, but it is not yet a complete raw-data archive. Most registered sources are currently preserved as links and metadata. Decision-critical, volatile and authoritative originals should be archived where licensing permits.

## Classification

Internal strategic programme material. Keep the repository and hosted portal private unless the programme owner explicitly approves wider access.

