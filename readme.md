# CODE NAME: PROJECT FALCON

**Enterprise Engineering Operating System (EEOS)**  
**Private repository - Internal Strategic**

Project Falcon is a governed programme for evaluating, establishing and scaling a technically credible engineering business in the Middle East. The initial deployment covers the **United Arab Emirates and Kingdom of Saudi Arabia**, with the UAE evidence pathway currently active and KSA deliberately deferred until the UAE package reaches Gate M1 readiness.

## Current programme position

| Control item | Current position |
|---|---|
| Foundation gate | **F0 closed** - operative decision record retained in the repository |
| Active phase | **P1 - Country and Sector Evidence** |
| Active geography | **UAE** |
| KSA | Deferred until UAE stakeholder review and Gate M1 readiness |
| Latest controlled asset | `PF-GLB-PLN-MOB-0001` Issue 0.2 UAE 90-day HVAC/MEP market validation programme; `PF-UAE-MKT-OUT-0001` Issue 0.2 remains the governing market-decision input |
| Next controlled activity | Review and approve programme T0 and owners, then execute buyer, package, procurement, relationship, capability and partner evidence closure under `PF-GLB-PLN-MOB-0001` Issue 0.2 before Gate M1 |
| Integration branch | `main` |
| Required release path | Focused branch -> validation -> pull request -> review -> merge |

`PF-GLB-PLN-MOB-0001` Issue 0.2 converts the existing UAE top-20 validation queue into a controlled relative 90-day execution plan. It introduces no new external research and does not activate outreach, qualification, bidding, business-plan feasibility or turnkey delivery.

The machine-readable programme position is maintained in [`PROJECT_STATE.json`](PROJECT_STATE.json). The controlled delivery sequence is maintained in [`00_Programme_Management/Programme_Control/ROADMAP.csv`](00_Programme_Management/Programme_Control/ROADMAP.csv).

## What Project Falcon is building

Project Falcon is not only a set of market reports. It is an enterprise backbone connecting:

`authoritative source -> evidence -> assertion -> knowledge asset -> controlled publication -> decision -> review trigger`

The programme combines governance, ontology, knowledge architecture, structured data, programme control, country intelligence, sector intelligence, commercial analysis and responsible AI use. The repository is designed so future people and agents can continue the work without relying on private chat history. The eight core UAE sector baselines add market benchmarks, project-stage signals, technical and regulatory controls, capability, service-package, risk and action records with human-controlled decision gates. PWR is supporting only for direct HVAC/MEP, resilience, central-energy or data-centre relevance; WAT and PML are retained as reference-only controlled history. The completed and active project registers add a controlled five-year reference set, forward-project signals, disclosed award relationships and explicit project-team evidence gaps. `PF-UAE-MKT-OUT-0001` Issue 0.2 applies the binding sector screen, separates market priority from access readiness, and sequences 20 validation records without qualifying any opportunity.

## Repository map

| Area | Purpose |
|---|---|
| `00_Programme_Management` | Programme controls, gates, mobilisation, roadmap and acceptance records |
| `01_Governance` | Master Document Register and programme governance |
| `02_Enterprise_Architecture` | EOM, EKAM, EDSM and PWBS foundation architecture |
| `03_UAE` | UAE country, market, opportunity, sector and establishment intelligence |
| `04_KSA` | Reserved KSA pathway, deferred until the UAE Gate M1 position is established |
| `05_Comparative_Studies` | Cross-country and business-model comparison |
| `06_Engineering` | Engineering methods, systems and technical capability assets |
| `07_Business_Operations` | Organisation, commercial and operating model controls |
| `08_SOPs` | Procedures introduced only when implementation demonstrates a genuine need |
| `09_Templates` | Reusable controlled templates |
| `10_Knowledge` | Curated reusable enterprise knowledge |
| `11_Data/Asset_Catalogue` | Canonical YAML metadata, manifest, vocabularies and validation records |
| `12_References` | Shared controlled reference material |
| `13_Publications` | Controlled DOCX, PDF and stakeholder HTML outputs |
| `14_Miscellaneous_Data` | Source manifests, evidence packs, usage maps and derived-figure indexes |
| `98_Working` | Local/generated working material excluded from controlled release |
| `99_Archive` | Controlled archive boundary |
| `tools` | Repository validation and stakeholder-portal generation |

## Controlled sector abbreviations

- `DC` - data centres and mission-critical facilities.
- `DCL` - district cooling and central energy.
- `AP` - airports.
- `RLT` - metro and rail.
- `HC` - healthcare.
- `CMR` - commercial, mixed-use and hospitality.
- `INF` - infrastructure and government facilities.
- `IND` - industrial facilities.
- `WAT` - water, wastewater, desalination and stormwater.
- `PWR` - power, renewable energy, grid and storage.
- `PML` - ports, maritime, logistics and cold chain.
- `GWdc` - photovoltaic direct-current nameplate capacity; never a sector code.


## Binding UAE sector scope

- **Core active:** `DC`, `DCL`, `AP`, `RLT`, `HC`, `CMR`, `INF`, `IND`.
- **Supporting conditional:** `PWR`, only for direct HVAC, MEP, resilience, central-energy or data-centre-infrastructure relevance.
- **Reference-only:** `WAT`, `PML`; preserve history but do not refresh, rank, prioritise, watch, recommend or assign to autonomous research.
- A directly relevant cold-chain HVAC opportunity may be classified under `IND` or `CMR` only when explicitly requested; it does not reopen `PML` research.

## Starting or updating a controlled deliverable

1. Read [`AGENTS.md`](AGENTS.md), [`PROJECT_STATE.json`](PROJECT_STATE.json) and the roadmap.
2. Confirm the next asset ID, title, parent assets, work package and evidence cut-off.
3. Create one focused branch for one controlled asset or one repository-control change.
4. Update the working source, evidence, figures, registers, sidecar, manifest, publications and `14_Miscellaneous_Data` lineage in the same change.
5. Run `python tools/validate_project_falcon.py`.
6. Review `git status`, `git diff` and `git lfs status`.
7. Push the branch and open a pull request to `main`.
8. Merge only after validation and controlled review are complete.

## AI and agent readiness

The repository is designed for AI-assisted research, retrieval, synthesis and checking, while preserving human accountability.

Agents may assist with discovery, extraction, comparison, drafting, validation and monitoring. Agents may not independently approve controlled assets, make statutory determinations, commit capital or replace accountable engineering and business judgement. Canonical identities, sidecars, source relationships and review triggers provide the context needed for reliable agent execution.

## Key controls

- [`00_Programme_Management/Programme_Control/DELIVERABLE_ACCEPTANCE_CHECKLIST.md`](00_Programme_Management/Programme_Control/DELIVERABLE_ACCEPTANCE_CHECKLIST.md)
- [`00_Programme_Management/Programme_Control/SOURCE_CAPTURE_POLICY.md`](00_Programme_Management/Programme_Control/SOURCE_CAPTURE_POLICY.md)
- [`11_Data/Asset_Catalogue/profile/project_falcon_metadata_profile.yaml`](11_Data/Asset_Catalogue/profile/project_falcon_metadata_profile.yaml)
- [`tools/validate_project_falcon.py`](tools/validate_project_falcon.py)
- [`13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html`](13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html)

## Control rule

A PDF or DOCX by itself is not a complete Project Falcon deliverable. A controlled asset includes its source, evidence, metadata, lineage, validation and programme-state update.
