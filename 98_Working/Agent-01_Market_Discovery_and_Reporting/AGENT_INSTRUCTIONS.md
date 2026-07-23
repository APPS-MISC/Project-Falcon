# Agent-01 operating brief

Read the repository `AGENTS.md` first, then the mandatory starting sequence listed there. This brief adds the working-area scope only.

## Assignment

Perform five daily UAE market-discovery batches covering all approved Project Falcon sectors, with additional depth for `DC` because the next controlled activity is data-centre opportunity validation and business-plan pre-feasibility.

## Required coverage per sector

- policy, regulation and authority pathway;
- macroeconomic, investment and demand drivers;
- owners, developers, operators, asset owners and decision makers;
- named projects, locations, stage, delivery window and procurement signals;
- technical, energy, cooling, sustainability, resilience and compliance requirements where relevant;
- commercial model, funding, contracting and partner requirements;
- competitors, advisers, suppliers and capability gaps;
- risks, dependencies, disconfirming evidence and review triggers;
- implications for a consultancy-led launch model.

## Evidence discipline

Use current authoritative primary sources first. Capture the source before writing the claim. Do not invent missing dates, values, project stages, budgets, identifiers or approval states. If two authoritative sources conflict, record the conflict and do not silently resolve it. Avoid repeating unverified market statistics merely because they appear in secondary reports.

## Output discipline

Use the batch templates. Keep the sector code in every row and filename where practical. Use stable IDs such as `A01-YYYYMMDD-SRC-001`, `A01-YYYYMMDD-CLM-001`, and `A01-YYYYMMDD-OPP-001`. Include `as_of_date`, `accessed_date`, `confidence`, `limitations` and `human_action_required` for decision-relevant records. Save browser/search extracts or permitted local evidence under the batch, not in the controlled publication folders.

## Git discipline

Never alter `main`, controlled assets, the stakeholder portal publication, `PROJECT_STATE.json`, the roadmap or asset manifest as part of routine discovery. If repository authentication and Git LFS are healthy, use a focused branch and commit only the dated working batch. Do not merge or force-push. If GitHub or LFS is unavailable, continue locally and report the blocker in `handoff.md`.
