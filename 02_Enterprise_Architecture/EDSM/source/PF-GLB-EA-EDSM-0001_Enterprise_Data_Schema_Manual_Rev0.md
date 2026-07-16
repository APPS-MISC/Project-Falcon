**PROJECT FALCON**

**Enterprise Engineering Operating System (EEOS)**
# PF-GLB-EA-EDSM-0001

## Enterprise Data Schema Manual

**Revision 0 - Consolidated Controlled Baseline**

**Status:** Controlled Baseline - Issued for Approval

**Revision Date:** 16 July 2026

**Parent Documents:** PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0; PF-GLB-EA-EKAM-0001 Rev 0

**Supersedes:** Issues 0.1, 0.2, 0.3 and 0.4 upon approval

---
## Repository note

The DOCX is the editable controlled publication, the PDF is the issued publication, and this Markdown file is the Revision 0 repository source reference. Figures are stored in the accompanying `figures` folder.
## Document structure
- 1. Executive Summary
- 2. Purpose, Scope and Boundaries
- 3. Governing Data Architecture Principles
- 4. Foundation Manual Interfaces
- 5. Enterprise Data Architecture Model
- 6. Logical Record and Dataset Taxonomy
- 7. Identifier and Key Architecture
- 8. Controlled Record Standard
- 9. Common Data Types, Formats and Units
- 10. Temporal, Geographic and Jurisdictional Dimensions
- 11. Data Quality and Validation Framework
- 12. Provenance and Evidence Traceability
- 13. Status, Versioning and Change Control
- 14. Relationship and Reference Integrity
- 15. Exchange, Import and Export Architecture
- 16. Security, Classification and Access
- 17. Ownership, Stewardship and Accountability
- 18. Initial Logical Record Catalogue
- 19. Downstream Manual Interfaces
- 20. Foundation Implementation Priorities
- 21. Detailed Record-Class Profiles
- 22. Relationship Patterns and Association Records
- 23. Code-List and Reference-Data Governance
- 24. Pilot Exchange Schemas
- 25. Expanded Validation and Release Controls
- 26. Detailed Record Profile Pilot and Validation
- 27. Dataset Profiles and Structured Analytical Inputs
- 28. Analytical Model Schemas and Execution Records
- 29. Schema Evolution, Migration and Backward Compatibility
- 30. Automated Validation Specifications and Machine-Readable Rules
- 31. Quantitative Schema Pilot and Validation
- 32. Implementation Profiles and Conformance
- 33. Security, Classification and Context-Aware Access
- 34. Operational Stewardship and Data Product Accountability
- 35. Schema Publication, Release and Consumer Change Control
- 36. Responsible AI Data Use and Automated Processing Assurance
- 37. Baseline Closure and Ongoing Control
- 38. Revision 0 Acceptance and Implementation
- Appendix A. Initial Record Class Register
- Appendix B. Common Data Element Register
- Appendix C. Validation Rule Register
- Appendix D. Initial Code List Register
- Appendix E. Issue 0.1 Acceptance Checklist
- Appendix F. Detailed Record Profile Register
- Appendix G. Relationship Pattern Register
- Appendix H. Code-List Governance Register
- Appendix I. Pilot Exchange Schema Register
- Appendix J. Issue 0.2 Acceptance Checklist
- Appendix K. Initial Dataset Profile Register
- Appendix L. Analytical Model Schema Register
- Appendix M. Migration Rule Register
- Appendix N. Automated Validation Specification Register
- Appendix O. Issue 0.3 Acceptance Checklist
- Appendix P. Implementation Profile Register
- Appendix Q. Security and Access Rule Register
- Appendix R. Stewardship and Publication Responsibility Matrix
- Appendix S. Schema Release Package Register
- Appendix T. Responsible AI Data Use Register
- Appendix U. Revision 0 Closure Matrix
- Appendix V. Revision 0 Acceptance Checklist

## Foundation decision

The EDSM defines technology-neutral logical records, fields, identifiers, relationships, validation and exchange controls. It does not select a database product or create detailed operating procedures.

## Core principles
- **Meaning before structure:** Every record class and field must trace to an approved EOM concept or an explicitly governed EDSM extension.
- **Business use before data accumulation:** A dataset must support a named decision, publication, model, control or work package.
- **Stable identity:** Persistent identifiers must remain stable when labels, locations or classifications change.
- **Explicit context:** Country, jurisdiction, sector, project, time and source context must be represented rather than assumed.
- **Traceable provenance:** Material values and assertions must retain their source, evidence and verification state.
- **Controlled vocabulary:** Enumerated values must use approved code lists where comparability matters.
- **Validation by intended use:** Quality thresholds must reflect the decision risk and use class.
- **Human accountability:** Automated checks may identify errors, but accountable owners approve material data and waivers.
- **Technology neutrality:** Logical requirements shall not be distorted to suit a preferred product.
- **Minimum sufficient complexity:** The schema shall be no more complex than required to maintain reliable meaning, control and reuse.

## Initial record classes

| ID | Class | Family | Parent mapping | Purpose |
|---|---|---|---|---|
| RC-001 | Organisation | Identity and organisation | EOM Organisation | Legal and operating entity. |
| RC-002 | Person | Identity and organisation | EOM Person | Named individual where operationally required. |
| RC-003 | Geographic Area | Geography | EOM Location | Country, region, city, zone or site. |
| RC-004 | Jurisdiction | Geography/regulatory | EOM Jurisdiction | Area or regime of legal or professional applicability. |
| RC-005 | Project / Programme | Market/project | EOM Project / Programme | Target, active or reference delivery initiative. |
| RC-006 | Opportunity | Market/commercial | EKAM Opportunity module | Potential engagement or revenue opportunity. |
| RC-007 | Authority | Regulatory | EOM Authority role | Regulator, municipality, utility or approval body. |
| RC-008 | Standard / Regulation | Regulatory | EOM Standard | Controlled source of normative requirements. |
| RC-009 | Requirement | Regulatory/technical | EOM Requirement | Specific obligation, threshold or approval condition. |
| RC-010 | Source Record | Evidence | EKAM Source Record | Identity and authority of a source. |
| RC-011 | Evidence Item | Evidence | EKAM Evidence Item | Precise supporting extract or observation. |
| RC-012 | Knowledge Assertion | Knowledge | EKAM Assertion | Supported statement, relationship or value. |
| RC-013 | Knowledge Module | Knowledge | EKAM EKM | Reusable curated knowledge unit. |
| RC-014 | Dataset | Quantitative | EKAM Dataset | Controlled collection with schema and snapshot. |
| RC-015 | Analytical Model | Quantitative | EKAM Model | Method and controlled calculation logic. |
| RC-016 | Model Output | Quantitative | EKAM Model Output | Result tied to model, scenario and inputs. |
| RC-017 | Decision | Decision | EOM Decision | Controlled choice, rationale and owner. |
| RC-018 | Risk / Opportunity | Commercial/control | EOM Risk / Opportunity | Uncertainty requiring ownership and response. |
| RC-019 | Controlled Document | Programme control | MDR Document | Controlled publication or manual metadata. |
| RC-020 | Relationship | Semantic/control | EOM Relationship | Typed, contextual and evidenced link. |

## Common data elements

| ID | Element | Type | Cardinality | Definition |
|---|---|---|---|---|
| CDE-001 | record_id | Identifier | 1 | Persistent Falcon Identifier. |
| CDE-002 | record_class | Code | 1 | Approved record-class code. |
| CDE-003 | preferred_label | Text | 1 | Primary human-readable name. |
| CDE-004 | aliases | Text | 0..n | Alternative names, spellings or identifiers. |
| CDE-005 | country_scope | Code | 0..n | GLB, UAE, KSA or approved country code. |
| CDE-006 | jurisdiction_id | Identifier | 0..n | Applicable jurisdiction record. |
| CDE-007 | sector_code | Code | 0..n | Controlled sector classification. |
| CDE-008 | project_id | Identifier | 0..n | Related project/programme. |
| CDE-009 | status_code | Code | 1 | Controlled lifecycle status. |
| CDE-010 | effective_from | Date/time | 0..1 | Start of applicability. |
| CDE-011 | effective_to | Date/time | 0..1 | End of applicability. |
| CDE-012 | observed_at | Date/time | 0..1 | When the fact or measurement occurred. |
| CDE-013 | source_id | Identifier | 0..n | Supporting source record. |
| CDE-014 | evidence_id | Identifier | 0..n | Supporting evidence item. |
| CDE-015 | owner_id | Identifier | 1 | Accountable owner. |
| CDE-016 | created_at | Date/time | 1 | Record creation timestamp. |
| CDE-017 | created_by | Identifier | 1 | Creating person or process. |
| CDE-018 | verified_at | Date/time | 0..1 | Latest verification timestamp. |
| CDE-019 | verified_by | Identifier | 0..1 | Verifier. |
| CDE-020 | review_due | Date | 0..1 | Next scheduled review. |
| CDE-021 | access_class | Code | 1 | Information classification. |
| CDE-022 | schema_version | Text | 1 | Logical schema version. |
| CDE-023 | record_version | Integer | 1 | Record version sequence. |
| CDE-024 | supersedes_id | Identifier | 0..1 | Prior authoritative record/version. |
| CDE-025 | notes | Text | 0..1 | Controlled explanatory note. |

## Validation rules

| ID | Rule | Layer | Severity |
|---|---|---|---|
| VR-001 | All controlled records have a valid PFID. | Structural | Error |
| VR-002 | Record class exists in the approved class register. | Semantic | Error |
| VR-003 | Required common and class-specific fields are populated. | Completeness | Error |
| VR-004 | Code values exist in the referenced code-list version. | Semantic | Error |
| VR-005 | Referenced PFIDs exist or are explicitly unresolved. | Referential | Error |
| VR-006 | Effective-to is not earlier than effective-from. | Temporal | Error |
| VR-007 | Date-time values include a time zone where required. | Temporal | Warning |
| VR-008 | Numeric values include required unit and basis. | Contextual | Error |
| VR-009 | Financial values include currency and price date. | Contextual | Error |
| VR-010 | Material assertions link to source or evidence. | Evidence | Error |
| VR-011 | Approved records identify owner and verifier. | Control | Error |
| VR-012 | Review-due date satisfies the class profile. | Freshness | Warning |
| VR-013 | Duplicate candidate score exceeds review threshold. | Uniqueness | Warning |
| VR-014 | Restricted records have valid access attributes. | Security | Critical |
| VR-015 | Schema-breaking imports are quarantined. | Exchange | Critical |
| VR-016 | Waivers identify owner, rationale, expiry and affected use. | Control | Error |
| VR-017 | Superseded records link to successor where known. | Lifecycle | Warning |
| VR-018 | Relationship validity overlaps linked record validity. | Semantic | Warning |
| VR-019 | Released datasets include schema and snapshot versions. | Release | Error |
| VR-020 | Export contains no prohibited fields for recipient/use. | Security | Critical |

## Issue 0.2 detailed profiles

The cumulative issue adds detailed priority record profiles, reusable association records, code-list governance, pilot exchange schemas and expanded validation rules.

## Relationship patterns

| ID | Pattern | Source | Target | Control |
|---|---|---|---|---|
| RP-001 | Organisation acts in role on Project | Organisation | Project/Programme | Role assignment with validity. |
| RP-002 | Authority regulates Jurisdiction | Authority | Jurisdiction | Regulatory remit. |
| RP-003 | Requirement derives from Standard | Requirement | Standard/Regulation | Normative traceability. |
| RP-004 | Requirement applies to Sector/Project | Requirement | Project/Programme or sector context | Applicability and conditions. |
| RP-005 | Opportunity concerns Project/Client | Opportunity | Project/Programme or Organisation | Pursuit context. |
| RP-006 | Evidence supports Assertion | Evidence Item | Knowledge Assertion | Evidence traceability. |
| RP-007 | Module depends on Module/Dataset | Knowledge Module | Knowledge Module or Dataset | Reuse and change impact. |
| RP-008 | Model consumes Dataset | Analytical Model | Dataset | Input dependency and version compatibility. |
| RP-009 | Decision uses Module/Output | Decision | Knowledge Module or Model Output | Decision-basis traceability. |
| RP-010 | Record supersedes Record | Any compatible class | Same class | Lifecycle succession. |

## Pilot exchange schemas

| ID | Schema | Format | Purpose | Status |
|---|---|---|---|---|
| XS-001 | Package manifest | CSV/JSON | Package control and checksums. | Required |
| XS-002 | Organisation register | CSV/JSON | Clients, partners, authorities and external identifiers. | Required |
| XS-003 | Project and opportunity register | CSV/JSON | Pipeline and project intelligence. | Required |
| XS-004 | Authority and jurisdiction register | CSV/JSON | Regulatory remit and geography. | Required |
| XS-005 | Standard and requirement register | CSV/JSON | Normative source and obligation traceability. | Required |
| XS-006 | Source and evidence index | CSV/JSON | Provenance and controlled source locations. | Required |
| XS-007 | Relationship register | CSV/JSON | Typed PFID associations. | Required |
| XS-008 | Reference-data package | CSV/JSON | Code-list versions and mappings. | Required |
| XS-009 | Validation report | CSV/PDF/JSON | Failures, waivers and approval. | Required |
| XS-010 | Attachment manifest | CSV/JSON | Referenced files and checksums. | Conditional |

## Issue 0.3 extensions

Issue 0.3 adds controlled dataset profiles, analytical model definitions and execution records, schema-evolution and migration controls, and machine-readable validation specifications. The issue establishes the minimum implementation chain from versioned evidence and datasets through model runs, assured outputs and named decisions.

### Dataset profile requirements

A released dataset used for comparison, modelling or decision support requires:

- persistent dataset and snapshot identifiers;
- a declared grain and uniqueness key;
- controlled fields, data types, units, currencies and code lists;
- source lineage and transformation records;
- observation, effective, snapshot and refresh dates;
- quality thresholds and reconciliation requirements;
- access, permitted-use and retention rules; and
- a validation report linked to the released snapshot.

### Analytical model schema

The model architecture separates the approved model definition from each execution:

| Record | Purpose | Required traceability |
|---|---|---|
| ModelDefinition | Approved purpose, method, owner, criticality and input/output contract. | Model ID and version. |
| ModelRun | One execution of a model version. | Input snapshots, parameters, scenario, software version and operator. |
| ModelOutput | Released measure, table, chart or artefact. | Run ID, unit, confidence, diagnostics and checksum. |
| VerificationRecord | Confirms logic was implemented correctly. | Test case, expected/actual results and reviewer. |
| ValidationRecord | Confirms suitability for intended use. | Use class, evidence, limitations and approval. |
| DecisionUse | Records reliance on outputs. | Decision ID, output IDs, owner and date. |

### Schema migration controls

Schema changes are classified as backward compatible, conditionally compatible, breaking, emergency or deferred. Breaking and conditionally compatible changes require an approved migration package containing source/target versions, mappings, transformation rules, tests, reconciliation, exception handling, rollback and consumer-impact notice.

### Automated validation specification

Each machine-readable validation rule records:

| Field | Requirement |
|---|---|
| rule_id | Persistent rule identifier. |
| target | Record class, dataset profile, field, relationship or package component. |
| expression | Technology-neutral rule and executable implementation where available. |
| severity | Information, warning, error or critical. |
| message | Human-readable failure and corrective guidance. |
| evidence_required | Inputs or reference data needed to evaluate the rule. |
| waiver_eligibility | Whether a waiver is permitted and by whom. |
| effective_version | Applicable schema and rule versions. |
| test_case | Valid and invalid examples with expected outcomes. |
| owner | Accountable owner for meaning and implementation. |

## Initial dataset profile register

| ID | Dataset profile | Grain | Primary use |
|---|---|---|---|
| DS-PROF-001 | Country and Market Indicator Dataset | One indicator per country, period and source basis. | Country-entry and market comparison. |
| DS-PROF-002 | Project and Client Pipeline Dataset | One opportunity observation per project/client/date. | Pipeline prioritisation and pursuit planning. |
| DS-PROF-003 | Authority and Requirement Dataset | One requirement per jurisdiction, source and effective period. | Regulatory pathway and compliance planning. |
| DS-PROF-004 | Sector Benchmark Dataset | One benchmark per sector, geography, metric and basis. | Sector attractiveness and technical benchmarking. |
| DS-PROF-005 | Commercial Cost and Fee Dataset | One cost or fee observation per category, location and price date. | Business-model and commercial planning. |
| DS-PROF-006 | Capability and Accreditation Dataset | One capability or credential per organisation/person and validity period. | Partner and delivery-capability assessment. |
| DS-PROF-007 | Workforce and Resource Dataset | One role/resource observation per location, period and employment basis. | Staffing and mobilisation planning. |
| DS-PROF-008 | Supplier and Partner Dataset | One organisation profile per review date. | Partner selection and procurement planning. |
| DS-PROF-009 | Risk and Assumption Dataset | One risk or assumption per context and review cycle. | Scenario and decision control. |
| DS-PROF-010 | Source and Evidence Index | One evidence item per source location and version. | Provenance and audit. |

## Initial analytical model schema register

| ID | Model | Criticality | Primary output |
|---|---|---|---|
| MOD-SCH-001 | Country Entry and Sequencing Model | M3 | Ranked entry options and sequence. |
| MOD-SCH-002 | Sector Attractiveness Model | M3 | Sector priority portfolio. |
| MOD-SCH-003 | Business Model Comparison | M3 | Consultancy/supervision versus turnkey comparison. |
| MOD-SCH-004 | Opportunity Qualification Model | M2 | Pursue, monitor, partner or decline recommendation. |
| MOD-SCH-005 | Partner Evaluation Model | M2 | Partner shortlist and risk conditions. |
| MOD-SCH-006 | Resource and Capacity Model | M2 | Staffing and capacity plan. |
| MOD-SCH-007 | Bid/No-Bid Model | M3 | Controlled bid/no-bid recommendation. |
| MOD-SCH-008 | Lifecycle Commercial Model | M3 | NPV, cash flow and sensitivity outputs. |

## Initial migration rule register

| ID | Migration type | Control |
|---|---|---|
| MIG-001 | Field rename | Preserve meaning and record old/new names and effective version. |
| MIG-002 | Data-type conversion | Declare parsing, precision, rounding and invalid-value handling. |
| MIG-003 | Code replacement | Map all old values to target or controlled unmapped state. |
| MIG-004 | Class split | Apply explicit allocation rules; quarantine unresolved records. |
| MIG-005 | Class merge | Preserve provenance and resolve duplicate identity. |
| MIG-006 | Identifier remap | Preserve a controlled crosswalk and all references. |
| MIG-007 | Unit conversion | Use approved factor, precision and dimensional check. |
| MIG-008 | Currency rebasing | Record currency, exchange rate, rate date and basis. |
| MIG-009 | Date normalisation | Declare timezone, precision and partial-date rules. |
| MIG-010 | Field retirement | Confirm replacement and consumer migration. |

## Initial automated validation register

| ID | Target | Rule summary | Severity |
|---|---|---|---|
| AVS-001 | Package manifest | Declared versions exist and checksums match. | Critical |
| AVS-002 | Controlled records | PFID format valid and unique. | Error |
| AVS-003 | Dataset snapshot | Grain key has no duplicate active observation. | Error |
| AVS-004 | Measures | Unit, currency and basis are present where required. | Error |
| AVS-005 | References | Referenced records and code values resolve. | Error |
| AVS-006 | Temporal fields | Effective periods and timezone rules are valid. | Error |
| AVS-007 | Model binding | Input snapshot is compatible with model version. | Critical |
| AVS-008 | Model output | Diagnostics and verification tolerance are satisfied. | Error |
| AVS-009 | Security/export | Prohibited fields are excluded. | Critical |
| AVS-010 | Waiver | Authority, rationale, scope and expiry are valid. | Error |

## Issue 0.3 acceptance gate

At least one dataset and one analytical model shall complete controlled import, validation, execution, output reconciliation and independent repeatable re-run with full version traceability before Issue 0.3 is considered implemented.



## Issue 0.4 extensions

Issue 0.4 completes the planned authored development of the EDSM before Revision 0 consolidation. It adds implementation profiles and conformance, context-aware security and access controls, operational stewardship and publication, responsible-AI data assurance, and formal baseline closure gates.

### Implementation profile hierarchy

Every implementation applies the global logical baseline before approved overlays:

1. **Global baseline** - common identifiers, record classes, evidence, versioning, validation and control.
2. **Country overlay** - UAE or KSA jurisdiction, language, authority, currency, date and regulatory extensions.
3. **Sector overlay** - approved sector-specific measures, attributes and code lists.
4. **Use-case overlay** - the records and controls required by a named decision, model, publication, exchange or delivery process.

Conformance is reported as full, conditional, partial or non-conforming. Conditional conformance requires an authorised, risk-assessed and time-bounded exception.

![Implementation profile stack](figures/figure_18_implementation_profile_stack.png)

### Context-aware access

Access decisions consider authenticated identity, role, purpose, country and project context, classification, contractual and legal obligations, requested fields, recipient and expiry. The permitted result may be allow, conditional allow, mask, aggregate, deny or require higher approval.

![Context-aware access decision](figures/figure_19_context_aware_access.png)

Minimum access-decision fields are:

| Field | Requirement |
|---|---|
| requester_id | Authenticated person, organisation or approved automated process. |
| purpose_code | Approved decision, model, publication, project or exchange. |
| context | Country, jurisdiction, sector, project, client and effective period. |
| requested_scope | Record classes, datasets, fields, actions and export requirement. |
| classification_basis | Record, field and package classifications and obligations. |
| decision | Allow, condition, mask, aggregate, deny or require approval. |
| conditions | Recipient, location, retention, onward sharing, logging and deletion. |
| authority | Approving role or person. |
| effective_period | Start, expiry and review trigger. |
| audit_reference | Decision log, access event or release-package reference. |

### Operational stewardship

A controlled data product comprises the approved schema/profile, governed records or snapshots, code lists, validation rules, access conditions, release status, documentation and registered consumers.

![Operational data stewardship](figures/figure_20_operational_stewardship.png)

| Role | Primary accountability |
|---|---|
| Information Owner | Purpose, risk appetite, classification and release authority. |
| Data Steward | Meaning, profiles, code lists, quality rules and defect disposition. |
| Technical Custodian | Implementation, security, backup, deployment, monitoring and recovery. |
| Producer/Contributor | Origin, completeness and compliant submission. |
| Reviewer/Verifier | Independent correctness and fitness assessment. |
| Consumer | Approved use, interpretation and defect/change reporting. |
| Programme Authority | Critical exceptions and foundation-baseline decisions. |

### Schema publication and release

An approved schema, profile, code list or validation-rule set becomes authoritative only when issued as a controlled release package. Published versions are immutable.

![Schema publication pipeline](figures/figure_21_schema_publication_pipeline.png)

A minimum release package contains a manifest and checksums, human-readable specification, machine-readable artefacts, validation report, migration guidance, release notes, approval record and consumer notice.

### Responsible AI data assurance

Data used by AI-assisted retrieval, extraction, comparison, drafting, coding or analysis remains subject to EOM meaning, EKAM knowledge control and EDSM provenance, access, validation and release requirements.

![Responsible AI data assurance](figures/figure_22_responsible_ai_assurance.png)

| Class | Meaning |
|---|---|
| A0 - Prohibited | Unauthorised use of restricted, privileged or client data. |
| A1 - Assistive internal | Search, formatting, translation or summarisation of approved internal data. |
| A2 - Analytical support | Extraction, classification, comparison, anomaly detection, drafting or model assistance. |
| A3 - Material decision support | AI output materially informs a commercial, technical, bid or market-entry decision. |
| A4 - External or operational output | Content or data supplied externally or used in recurring operation. |

AI tools do not approve data releases, accept critical validation failures, grant access, waive security controls or replace accountable professional judgement.

### Revision 0 closure

Revision 0 will consolidate Issues 0.1 to 0.4, remove development repetition, reconcile terminology and identifiers, verify all registers, compile final contents and bookmarks, and issue the authoritative technology-neutral logical data baseline.

![Revision 0 closure gates](figures/figure_23_rev0_closure_gates.png)

Closure gates are semantic alignment, structural completeness, tested quality controls, accepted security safeguards, assigned operational accountability and an end-to-end UAE/KSA pilot. Remaining exceptions must be explicit, owned, risk-assessed, time-bounded and approved.

## Initial Issue 0.4 registers

### Implementation profiles

| ID | Profile | Scope |
|---|---|---|
| IP-001 | UAE Country Intelligence | UAE jurisdiction, authority, Arabic naming, AED/VAT and country context. |
| IP-002 | KSA Country Intelligence | KSA regions, authority, Arabic naming, SAR/VAT and country context. |
| IP-003 | Data Centre Sector | Capacity, resilience, certification, power/cooling and mission-critical attributes. |
| IP-004 | Healthcare Sector | Facility type, licensing, authority and critical-service attributes. |
| IP-005 | Airport and Aviation | Airport, terminal, asset, authority and operational constraints. |
| IP-006 | Metro and Rail | Network, line, station, package, authority and systems interfaces. |
| IP-007 | District Cooling | Plant/network, capacity, load, tariff, concession and utility attributes. |
| IP-008 | Opportunity Qualification | Client, project, fit, capability, competition, risk and decision fields. |
| IP-009 | Commercial Model | Currency, tax, price date, costs, fees, scenarios and assumptions. |
| IP-010 | Decision Package | Evidence, options, criteria, outputs, risk, recommendation and decision. |

### Revision 0 closure matrix

| Gate | Requirement | Status |
|---|---|---|
| G1 Semantic | EOM/EKAM alignment and terminology reconciliation. | Pending |
| G2 Structural | Record, schema, profile, code-list, exchange and migration completeness. | Pending |
| G3 Quality | Validation, reconciliation and defect controls tested. | Pending |
| G4 Security | Access, export, retention and AI safeguards accepted. | Pending |
| G5 Operational | Owners, stewards, custodians and release authority nominated. | Pending |
| G6 Pilot | UAE/KSA end-to-end pilot accepted. | Pending |
| PUB | Contents, figures, tables, bookmarks and accessibility checked. | Pending |
| APR | Revision 0 approval and supersession recorded. | Pending |
