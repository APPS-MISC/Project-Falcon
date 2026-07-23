# Agent-01 — Market Discovery and Reporting

This is a **working and evidence-capture area**, not a controlled publication area. Agent-01 may discover, extract, classify, compare, draft and quality-check market evidence here. It must not approve, issue, supersede or accept Project Falcon controlled assets.

## Purpose

Collect UAE market intelligence and report-ready inputs across the Project Falcon sector ontology, with explicit metadata segregation so a downstream agent can generate sector-specific business reports without mixing evidence between data centres, district cooling, airports, rail, healthcare and other sectors.

The five-day run is a discovery sprint. It produces dated batches, source lineage, claims, opportunity signals, sector notes, cross-sector analysis, limitations and a human-review handoff. It does not itself create a controlled deliverable or make a bid/no-bid, outreach, credential, registration or investment decision.

## Sector coverage

See `SECTOR_CODEBOOK.md`. Each record must have one primary `sector_code`. Use `cross_sector/` for sources or analysis that genuinely affect more than one sector, while listing all affected codes in the record metadata.

## Daily folders

Each daily batch belongs under `daily/YYYY-MM-DD/` and should contain:

- `BATCH_INDEX.yaml`
- `source_log.csv`
- `claims.csv`
- `opportunities.csv`
- one note or evidence file per sector touched;
- `handoff.md` with findings, gaps, confidence and human checks.

Templates are in `templates/`. Sector-specific working space is under `sectors/`; reusable analytical outputs belong under `analysis/`; draft report material belongs under `draft_reports/`; handoffs belong under `handoff/`.

## Non-negotiable controls

- Preserve publisher, title, publication date, access date, URL or local archive path, authority tier, geography, sector code, source status and review trigger.
- Map every material claim to source IDs and state whether it is sourced fact, transformation, assumption, inference, recommendation or decision.
- Separate announced, planned, tendered, awarded, under-construction and operational opportunities.
- Keep negative findings and search gaps; no search result is not proof that a market or opportunity does not exist.
- Preserve conflicts rather than selecting the convenient value.
- Do not convert announced market or investment value into addressable revenue without a documented model and human-approved assumptions.
- Do not modify controlled assets, `main`, the stakeholder portal, or programme state from this working area.
- A human must review any material conclusion before it is promoted into a controlled asset.

## Handoff contract

Every batch handoff must state: coverage period, sectors covered, sources captured, material findings, confidence, limitations, conflicts, disconfirming evidence, recommended next searches, and which conclusions require accountable human approval.
