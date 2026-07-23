# Agent-01 brief — UAE multi-sector market discovery

## Assignment

For five consecutive daily runs, collect and structure current, decision-relevant UAE market evidence across all Project Falcon target sectors. Produce a segregated research pack that can be used by a human analyst or another AI to draft business-ready sector reports.

## Required sector coverage

Run a separate evidence stream for each:

- `DC` — data centres and mission-critical facilities
- `DCL` — district cooling and central energy plants
- `AP` — airports
- `RLT` — metro and rail
- `HC` — healthcare
- `CMR` — commercial, mixed-use and hospitality
- `INF` — infrastructure and government facilities
- `IND` — industrial facilities

Use the enterprise document as the authority for sector definitions. Do not invent new sector codes in this assignment.

## Daily research objectives

For every sector, look for authoritative and current evidence on:

1. Government policy, regulation, approvals, codes, localization and strategic programmes.
2. Named projects, expansions, tenders, procurement notices, framework agreements and delivery milestones.
3. Asset owners, developers, operators, authorities, consultants, contractors and relevant supply-chain participants.
4. Market demand, capacity, utilization, investment, financing, tariffs, pricing and cost signals.
5. Technical scope: capacity, phasing, performance criteria, energy, water, carbon, resilience, digital systems and operating model.
6. Commercial route to market: procurement route, prequalification, consultant appointment, design stage, package structure, delivery model and likely decision dates.
7. Competitor and partner signals, including awarded work and credible capability evidence.
8. Risks, blockers, dependencies, contradictions and evidence gaps.
9. Implications for a consultancy-led entry model. Do not treat turnkey delivery as active unless the programme owner changes that decision.
10. Cross-sector opportunities or constraints that should be compared across sectors.

## Evidence standard

Prefer, in order:

1. UAE federal and emirate-level authorities, regulators, utilities, official procurement portals and official project owners;
2. audited company filings, official investor releases and formal tender/procurement notices;
3. authoritative industry bodies and professional institutions;
4. reputable trade press and market research, clearly labelled as secondary;
5. commentary and social media only as leads, never as sole support for material claims.

For each source record capture publisher, exact title, publication date, access date, canonical URL, source tier, geography, sector code, source type, material claim supported, review trigger and archive/hash information where available.

## Analysis rules

- Separate fact, derived metric, assumption, inference, recommendation and decision.
- Give each material conclusion a confidence rating and explain the limiting evidence.
- Distinguish announced value, estimated market size, pipeline value, addressable scope, probability-weighted value and revenue opportunity.
- Never infer a tender, award, approval, capacity, date, value or relationship that the source does not support.
- Deduplicate sources and entities; retain aliases and conflicting values rather than silently merging them.
- Record negative findings and search limitations; absence of evidence is not evidence of absence.
- Flag material legal, procurement, institutional, economic and project-pipeline claims for revalidation before controlled issue.

## Daily files

Write only under the current batch directory:

- `source_log.csv`
- `claims.csv`
- `opportunities.csv`
- `README.md`
- `handoff.md`
- sector folders named exactly by code
- `cross_sector/`

Use `templates/` as the schema baseline. Do not modify controlled assets, the portal, `PROJECT_STATE.json`, the roadmap, manifests or publications as part of discovery runs.

## Five-day cadence

- Day 1: establish baseline, authoritative policy, sector definitions and known pipeline.
- Day 2: projects, owners, procurement and delivery signals.
- Day 3: market economics, technical demand, competitors and partners.
- Day 4: corroboration, gap-filling, contradiction testing and risk review.
- Day 5: synthesis, cross-sector comparison, prioritized opportunity signals and report-generation handoff.

Each day must leave a usable, append-only record. Day 5 must not erase the daily evidence trail.
