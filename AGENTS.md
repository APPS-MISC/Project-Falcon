# Project Falcon - Agent Operating Instructions

These instructions apply to the entire repository. They enable future human or AI contributors to continue Project Falcon from controlled repository evidence rather than chat history or personal memory.

## Mandatory starting sequence

Read these files in order before changing anything:

1. `PROJECT_STATE.json`
2. `readme.md`
3. `00_Programme_Management/Programme_Control/ROADMAP.csv`
4. `11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv`
5. the applicable asset sidecar in `11_Data/Asset_Catalogue/sidecars`
6. `14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv`
7. `14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv`
8. `00_Programme_Management/Programme_Control/DELIVERABLE_ACCEPTANCE_CHECKLIST.md`

Where controlled sources conflict, stop and record the conflict. Do not silently select the most convenient value or invent a new programme state.

## Current binding programme decisions

- Gate `F0 - Foundation Ready` is closed under the operative closure decision record.
- Phase `P1 - Country and Sector Evidence` is active.
- UAE is the active geography.
- KSA is deferred until the UAE evidence package completes stakeholder review and Gate M1 readiness checks.
- The active UAE decision portfolio comprises eight core HVAC-aligned sectors: `DC`, `DCL`, `AP`, `RLT`, `HC`, `CMR`, `INF` and `IND`, supported by `PF-UAE-MKT-CLI-0001` Issue 0.2, the completed/active project registers and `PF-UAE-MKT-OUT-0001` Issue 0.2.
- `PWR` is supporting only where directly relevant to HVAC, MEP, resilience, central energy or data-centre infrastructure; it is not a standalone research or ranking scope.
- `WAT` and `PML` are reference-only: preserve their controlled assets and historical rows, perform no new research or refresh, and exclude them from `PF-UAE-MKT-OUT-0001` Issue 0.2 rankings, the top-20 list, opportunity prioritisation, watchlists, decision recommendations and autonomous-agent research. A directly relevant cold-chain HVAC opportunity may be classified under `IND` or `CMR` only when explicitly requested; it does not reopen `PML` research.
- `PF-UAE-MKT-OUT-0001` Issue 0.2 is the current multi-sector decision asset under stakeholder review. Its top-20 queue and award-network view sequence validation only; no opportunity, outreach, bid, investment, business-plan feasibility or turnkey decision is authorised.
- The next controlled activity is the 90-day buyer, package, procurement, relationship, capability and partner validation programme followed by an accountable human Gate M1 review. Do not invent a new Gate M1 asset identity before it is registered through MDR.
- Work on one controlled asset at a time unless the programme owner explicitly approves parallel delivery.
- Controlled sector codes are distinct: `DC` means data centres and mission-critical facilities; `DCL` means district cooling and central energy. Never use standalone `DC` for district cooling.
- When electrical notation is required, qualify `GWdc` as photovoltaic direct-current nameplate capacity and do not confuse it with the `DC` sector code.
- The repository and stakeholder portal remain private Internal Strategic material.
- Consultancy-led delivery is the active launch model; turnkey delivery remains on HOLD.
- Opportunity qualification, outreach, credential commitment, registration acceptance and bid/no-bid decisions require accountable human approval.

## Delivery contract

Every controlled deliverable must update the applicable layers in the same pull request:

- working source, claim, evidence, register and figure files in the correct workstream;
- DOCX and PDF controlled publications where required;
- YAML sidecar, asset manifest and metadata validation evidence;
- master source manifest, source-usage map, local evidence pack and derived-figure index;
- `PROJECT_STATE.json`, `ROADMAP.csv`, `CHANGELOG.md` and stakeholder portal when programme status changes.

Never treat a publication file alone as a complete deliverable.

## Evidence and research rules

- Prefer current authoritative primary sources.
- Map every material claim to one or more source records.
- Record publisher, title, publication/access date, URL or local archive path, authority tier, affected asset, purpose and review trigger.
- Preserve decision-critical, volatile and revision-prone originals where licensing permits.
- Distinguish sourced fact, transformation, assumption, inference, recommendation and decision.
- Revalidate time-sensitive legal, procurement, institutional, economic and project-pipeline claims before controlled issue.
- Do not fabricate citations, dates, identifiers, approval states, checksums or evidence.

## AI and automation boundary

AI and agents may support discovery, extraction, classification, comparison, drafting, checking, monitoring and portal generation. They may not own, approve or accept controlled work; substitute for statutory or professional judgement; or convert announced market value into addressable revenue without evidence.

Every agent-produced material conclusion must retain its evidence, transformation logic, confidence, applicable date and accountable human owner.

## Repository hygiene

- Use Git LFS for PDF, DOCX, XLSX and PPTX files.
- Use `main` as the integration branch.
- Use a focused branch and pull request for each deliverable or repository-control change.
- Preserve unrelated user work and published history.
- Do not delete or rewrite controlled evidence without an approved replacement path.
- Do not leave package-specific root README or handoff content as the programme landing page.
- Run `python tools/validate_project_falcon.py` before requesting review.

## Definition of done

A controlled asset is ready only when:

1. the reusable acceptance checklist passes;
2. the repository validator returns zero errors;
3. source lineage and review triggers are complete;
4. sidecar, manifest, source and publications agree on identity and control state;
5. publications open and have been visually checked;
6. the branch contains only the intended scope; and
7. the pull request records the decision use, evidence basis, limitations and validation performed.
