---
asset_id: PF-GLB-EA-EKAM-0001
asset_class: controlled_manual
title: Enterprise Knowledge Architecture Manual
country_scope:
- GLB
domain:
- EA
sector_scope:
- GENERAL
revision: Rev 0
status: approved
classification: internal_strategic
owner_role: Project Falcon Programme Director
custodian_role: Enterprise Architecture / Knowledge Lead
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
downstream_assets:
- PF-GLB-EA-EDSM-0001
- PF-GLB-EA-PWBS-0001
supersedes:
- Issues 0.1-0.4
keywords:
- knowledge architecture
- modules
- evidence
- stewardship
schema_version: PF-META-1.0
approval_reference: Gate F0
confidence: null
file_paths:
  markdown: 02_Enterprise_Architecture/EKAM/source/PF-GLB-EA-EKAM-0001.md
  docx: 13_Publications/DOCX/PF-GLB-EA-EKAM-0001_Enterprise_Knowledge_Architecture_Manual_Rev0.docx
  pdf: 13_Publications/PDF/PF-GLB-EA-EKAM-0001_Enterprise_Knowledge_Architecture_Manual_Rev0.pdf
  xlsx: null
  csv: null
  figures: null
  sidecar: 11_Data/Asset_Catalogue/sidecars/PF-GLB-EA-EKAM-0001.yaml
---

**PROJECT FALCON**

**Enterprise Engineering Operating System (EEOS)**

# PF-GLB-EA-EKAM-0001

## Enterprise Knowledge Architecture Manual

**Revision 0 - Controlled Baseline**

**Status:** Controlled Baseline - Issued for Approval

**Issue Date:** 16 July 2026

**Parent Documents:** PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0

**Supersedes:** EKAM Issues 0.1, 0.2, 0.3 and 0.4

---

# Document Control

| Document Number | PF-GLB-EA-EKAM-0001 |
| --- | --- |
| Title | Enterprise Knowledge Architecture Manual |
| Revision | Rev 0 |
| Status | Controlled Baseline - Issued for Approval |
| Classification | Internal Strategic |
| Document Owner | Project Falcon Programme Director |
| Custodian | Enterprise Architecture / Knowledge Lead |
| Parent Documents | PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0 |
| Downstream Interfaces | PF-GLB-EA-EDSM-0001; PF-GLB-EA-PWBS-0001; UAE and KSA controlled libraries |
| Supersedes | Issues 0.1, 0.2, 0.3 and 0.4 |

## Development and Revision History

| Issue | Date | Description | Status |
| --- | --- | --- | --- |
| Issue 0.1 | 16 July 2026 | Initial authored issue defining the foundation knowledge architecture, asset taxonomy, lifecycle, evidence model, knowledge module pattern, controlled views, retrieval patterns, access controls and downstream interfaces. | For stakeholder review |
| Issue 0.2 | 16 July 2026 | Cumulative issue adding detailed knowledge-domain profiles, module catalogue and registration rules, publication and view architecture, competency-question design, cross-domain decision packages and implementation validation. | For stakeholder review |
| Issue 0.3 | 16 July 2026 | Cumulative issue adding quantitative knowledge assets, dataset and metric controls, analytical model governance, staged validation, dependency and change-impact assessment, and scenario, assumption and sensitivity management. | For stakeholder review |
| Issue 0.4 | 16 July 2026 | Cumulative issue adding implementation profiles and conformance, controlled taxonomy crosswalks, stewardship and decision rights, release and responsible-AI assurance, and Revision 0 baseline closure requirements. | For stakeholder review |
| Rev 0 | 17 July 2026 | Consolidated controlled baseline integrating Issues 0.1 to 0.4, correcting publication controls and establishing the authoritative EKAM baseline for implementation. | Issued for approval |
| Rev 0 | 16 July 2026 | Consolidated baseline incorporating Issues 0.1–0.4, finalised status, and improved figure presentation for controlled issue. | Issued for approval |

## Approval Matrix

| Role | Name | Action | Status |
| --- | --- | --- | --- |
| Prepared by | Project Falcon Authoring Team | Prepare and self-check | Complete |
| Enterprise architecture review | To be nominated | Review knowledge architecture and manual interfaces | Pending |
| Business review | To be nominated | Confirm practical relevance to UAE/KSA objectives | Pending |

## Document Purpose

This manual defines how Project Falcon knowledge is organised from authoritative evidence through to reusable enterprise knowledge, controlled publications, decision support and future AI-assisted use. It converts the shared language established by the Enterprise Ontology Manual into an operating knowledge architecture without defining physical data tables or detailed procedures.

# Table of Contents

This contents list is compiled for Revision 0. Page references are based on the issued PDF pagination.

| Section | Title | Page |
| --- | --- | --- |
| 1 | Executive Summary | 5 |
| 2 | Purpose, Scope and Boundaries | 8 |
| 3 | Governing Knowledge Architecture Principles | 9 |
| 4 | Foundation Manual Interfaces | 10 |
| 5 | Enterprise Knowledge Architecture Model | 11 |
| 6 | Knowledge Asset Taxonomy | 12 |
| 7 | Knowledge Domains and Ownership | 13 |
| 8 | Controlled Knowledge Lifecycle | 14 |
| 9 | Evidence, Provenance and Assertion Architecture | 15 |
| 10 | Enterprise Knowledge Module Standard | 17 |
| 11 | Knowledge Views and Publications | 18 |
| 12 | Search, Retrieval and Access Patterns | 19 |
| 13 | Security, Classification and Access | 20 |
| 14 | Knowledge Quality and Governance | 21 |
| 15 | Downstream Manual Interfaces | 22 |
| 16 | Foundation Implementation Priorities | 23 |
| 17 | Detailed Knowledge-Domain Profiles | 24 |
| 18 | Enterprise Knowledge Module Catalogue and Registration | 26 |
| 19 | Controlled Publication and View Architecture | 28 |
| 20 | Competency Questions and Retrieval Design | 30 |
| 21 | Cross-Domain Decision Packages | 32 |
| 22 | Issue 0.2 Implementation and Validation | 34 |
| 23 | Quantitative Knowledge Assets and Datasets | 35 |
| 24 | Analytical Models and Model Governance | 37 |
| 25 | Validation and Quality Assurance Rules | 39 |
| 26 | Dependency and Change-Impact Controls | 41 |
| 27 | Scenario, Assumption and Sensitivity Management | 43 |
| 28 | Issue 0.3 Implementation and Validation | 45 |
| 29 | Implementation Profiles and Conformance | 46 |
| 30 | External Taxonomy Crosswalks and Mapping Control | 49 |
| 31 | Knowledge Stewardship and Decision Rights | 51 |
| 32 | Operational Release, Access and Responsible AI Assurance | 53 |
| 33 | Revision 0 Baseline Preparation and Closure | 55 |
| 34 | Issue 0.4 Implementation and Validation | 57 |
| Appendix A | Initial Knowledge Asset Register | 58 |
| Appendix B | Knowledge Domain Register | 59 |
| Appendix C | Issue 0.1 Acceptance Checklist | 60 |
| Appendix D | Detailed Knowledge-Domain Profile Register | 61 |
| Appendix E | Initial Enterprise Knowledge Module Register | 62 |
| Appendix F | Controlled Publication and View Register | 63 |
| Appendix G | Initial Competency Question Register | 64 |
| Appendix H | Issue 0.2 Acceptance Checklist | 65 |
| Appendix I | Quantitative Knowledge Asset Register | 66 |
| Appendix J | Initial Analytical Model Register | 67 |
| Appendix K | Validation Rule Register | 68 |
| Appendix L | Change-Impact Control Matrix | 69 |
| Appendix M | Initial Assumption and Scenario Register | 70 |
| Appendix N | Issue 0.3 Acceptance Checklist | 71 |
| Appendix O | Initial Implementation Profile Register | 72 |
| Appendix P | Initial Crosswalk Register | 73 |
| Appendix Q | Stewardship and Decision-Rights Matrix | 74 |
| Appendix R | Release and Assurance Gate Register | 75 |
| Appendix S | Revision 0 Closure Matrix | 76 |
| Appendix T | Issue 0.4 Acceptance Checklist | 77 |


# 1. Executive Summary

## 1.1 Purpose and business relevance

Project Falcon requires a practical method to convert fragmented external information, internal analysis and engineering experience into governed knowledge that can support market entry, business planning, project delivery and future AI-assisted work. The Enterprise Knowledge Architecture Manual establishes that method at an architectural level.

The architecture is deliberately business-first. It is designed to answer recurring questions about where to establish the business, which clients and projects to target, how UAE and KSA regulatory environments differ, which delivery model is commercially viable, and how engineering knowledge can be reused without losing evidence, context or professional accountability.

## 1.2 Issue 0.1 outcomes

- A six-layer enterprise knowledge architecture linking authoritative sources to decision and AI use.
- A controlled taxonomy for knowledge assets, including sources, evidence, assertions, modules, findings, decisions, publications and lessons learned.
- A lifecycle for discovering, capturing, validating, structuring, publishing, using, reviewing and retiring knowledge.
- A minimum evidence and provenance architecture consistent with the EOM entity-role-relationship model.
- A reusable Enterprise Knowledge Module standard that supports single-source authoring without forcing every document into a database.
- Rules for publications and dashboards to act as governed views of underlying knowledge rather than uncontrolled duplicate repositories.
- Initial quality, classification, access and ownership controls suitable for the foundation phase.
*Figure 1 - Project Falcon enterprise knowledge architecture*

## 1.3 Foundation manual sequence

The EKAM is the third of five foundation manuals. The MDR establishes programme governance; the EOM establishes shared meaning; the EKAM defines how knowledge is organised and governed; the EDSM will define physical records and schemas; and the PWBS will define the work required to create and maintain the approved assets.

*Figure 2 - Foundation manual interfaces*

Issue 0.1 Decision The knowledge architecture shall remain technology-neutral. Database products, document platforms, graph technologies, search engines and AI tools are implementation choices and shall not be embedded in the architectural baseline unless a verified business requirement demands them.

## 1.4 Issue 0.2 extensions

Issue 0.2 converts the foundation architecture into a more implementable knowledge design. It defines what each priority domain must contain, how reusable modules are registered and related, how controlled publications are assembled, and how competency questions test whether the knowledge base can support actual decisions.

- Detailed profiles for the approved top-level knowledge domains and their UAE/KSA and sector overlays.
- An initial module portfolio with ownership, dependencies, review triggers and intended consumers.
- Publication rules that distinguish authoritative modules, static issues, managed views and decision briefs.
- Competency questions that connect business decisions to required evidence, knowledge assets and controlled answers.
- Cross-domain decision packages for country entry, sector prioritisation, client opportunity and business-model selection.
- Implementation and acceptance controls that the EDSM and PWBS must support.
Issue 0.2 Control Point Domain profiles and module registers define the minimum useful structure for implementation. They do not author the UAE or KSA market conclusions themselves; those conclusions remain downstream controlled assets.

## 1.5 Issue 0.3 extensions

Issue 0.3 adds the controls required where Project Falcon knowledge becomes quantitative, model-driven or materially dependent on assumptions. It establishes:

- Quantitative knowledge asset classes and lineage requirements for datasets, measures, metrics, parameters, benchmarks and model outputs.
- Model governance proportionate to the consequence of the decision supported.
- Validation rules spanning source, structure, semantics, numeric integrity, temporal validity, comparison basis and release approval.
- Dependency and change-impact controls so that material changes propagate to affected modules, publications and decisions.
- Scenario, assumption and sensitivity rules for commercial, strategic, operational and technical analysis.

These controls remain architecture-level. Physical tables, field types, software implementation and automated workflows remain within the EDSM, PWBS and later implementation decisions.

## 1.6 Issue 0.4 extensions

Issue 0.4 completes the architecture needed to prepare the EKAM for Revision 0 consolidation. It does not introduce a new enterprise layer or software platform. It establishes:

- Implementation profiles that select and specialise the applicable knowledge controls for a country, sector, business model, project or decision use.
- Conformance levels and assessment rules so that assets and publications can be accepted, conditionally accepted, remediated or rejected against a declared profile.
- Controlled crosswalks between Project Falcon concepts and external taxonomies, authority classifications, standards, client structures and supplier terminology.
- A practical stewardship operating model with explicit ownership, decision rights, escalation and review cadence.
- Operational release, access and responsible-AI assurance controls for controlled knowledge products.
- Revision 0 closure gates, residual-action controls and consolidation requirements.

Physical schemas, software configuration, workflow automation and platform selection remain downstream responsibilities of the EDSM, PWBS and later implementation decisions.

# 2. Purpose, Scope and Boundaries

## 2.1 Purpose

The purpose of this manual is to define the controlled structure through which Project Falcon knowledge is acquired, organised, validated, reused, presented and governed. It creates a consistent bridge between the ontology defined by the EOM and the physical data implementation to be defined by the EDSM.

## 2.2 Objectives

| Objective | Required Outcome |
| --- | --- |
| Decision support | Relevant, current and evidenced knowledge can be assembled into country, sector, client, project and business-model decisions. |
| Single source of truth | Authoritative assertions and modules are maintained once and reused through controlled views. |
| Traceability | Published conclusions can be traced to assertions, evidence and source records. |
| Maintainability | Knowledge can be reviewed, updated, superseded or retired without rewriting the entire library. |
| Practical reuse | The same governed knowledge can support reports, business plans, proposals, training and future AI-assisted retrieval. |
| Scalability | UAE and KSA structures can extend to other countries and sectors without fundamental redesign. |

## 2.3 In scope

- Knowledge architecture layers and information flow.
- Knowledge asset classes and their control expectations.
- Knowledge lifecycle, status and review concepts.
- Evidence, provenance, assertion, finding and decision patterns.
- Enterprise Knowledge Modules and publication views.
- Search, retrieval, classification, access and quality principles.
- Interfaces with the EOM, EDSM, PWBS and country libraries.
## 2.4 Exclusions

- Physical database tables, fields, indexes and API structures - governed by the EDSM.
- Detailed research, authoring, approval or publishing procedures - deferred to implementation SOPs only where required.
- Software selection, cloud architecture and cybersecurity design.
- Detailed AI-agent architecture, model selection, prompt libraries or autonomous workflows.
- Discipline-level engineering knowledge content and country-specific market conclusions.
## 2.5 Architecture boundary

The EKAM controls how knowledge should be structured and related. It does not require that all knowledge be stored in one software product. During the foundation phase, controlled Markdown, Word, PDF, spreadsheets and structured registers may coexist provided each asset has a clear owner, purpose, status, evidence basis and authoritative location.

# 3. Governing Knowledge Architecture Principles

| Principle | Application |
| --- | --- |
| Business value first | Knowledge is captured and structured only where it supports an approved business, engineering, commercial, regulatory or operational need. |
| Evidence before conclusion | Claims and recommendations shall retain sufficient evidence and provenance for independent review. |
| One authoritative identity | Objects such as organisations, projects, authorities and standards use the persistent identities defined by the EOM. |
| Reference rather than duplicate | Controlled publications may summarise or quote knowledge but shall reference the authoritative assertion or module where practical. |
| Minimum sufficient structure | The architecture shall capture enough structure to answer approved competency questions without over-engineering unused detail. |
| Context is mandatory | Country, jurisdiction, sector, time, status and confidence shall be retained where they materially affect meaning. |
| Human accountability | AI and automation may assist retrieval or synthesis, but accountable people own approval, interpretation and use. |
| Separation of meaning and storage | The ontology and knowledge architecture govern meaning; the EDSM governs physical storage. |
| Lifecycle control | Knowledge must be reviewable, supersedable and retireable, not treated as permanently current. |
| Technology neutrality | Architecture shall not depend on a specific vendor, database, model or platform unless approved through a controlled decision. |

## 3.1 Practical interpretation

These principles do not require every note or working file to be heavily controlled. Control intensity shall be proportionate to the consequence of error and the intended reuse. A strategic market-entry assumption used in a financial model requires stronger evidence and review than a temporary research lead that has not yet been validated.

Anti-pattern Project Falcon shall not become a repository where every downloaded file is treated as knowledge. A file is a source or working artefact; it becomes governed enterprise knowledge only after relevant facts, context, evidence and status are captured.

# 4. Foundation Manual Interfaces

## 4.1 MDR interface

The MDR defines programme purpose, document numbering, workstreams, controlled asset classes and governance. The EKAM applies those controls to knowledge assets and shall not create new programme workstreams or foundational manuals.

## 4.2 EOM interface

The EOM provides the shared entity classes, contextual roles, relationships, controlled vocabularies and persistent identities used by the knowledge architecture. The EKAM may define knowledge asset classes and flow, but it shall not redefine the semantic meaning of Organisation, Project, Authority, Standard, Evidence or other EOM concepts.

## 4.3 EDSM interface

The EDSM will translate the knowledge architecture into physical records, fields, validation rules and exchange structures. The EKAM specifies what must be represented and controlled; the EDSM specifies how the information is stored and exchanged.

## 4.4 PWBS interface

The PWBS will allocate work packages, sequencing, ownership and effort for creating the knowledge assets and country libraries. It shall use the domains, lifecycle stages and asset classes defined in this manual.

| Manual | Primary Question | EKAM Dependency |
| --- | --- | --- |
| MDR | What is governed and why? | Provides programme scope, authority and controlled asset rules. |
| EOM | What exists and what does it mean? | Provides entities, roles, relationships, vocabulary and identity. |
| EKAM | How is enterprise knowledge organised and governed? | Defines the knowledge operating architecture. |
| EDSM | How is knowledge physically represented and exchanged? | Implements EKAM requirements in schemas and records. |
| PWBS | What work creates and maintains the knowledge system? | Uses EKAM domains, assets and lifecycle as work packages. |

# 5. Enterprise Knowledge Architecture Model

## 5.1 Architecture layers

| Layer | Name | Purpose |
| --- | --- | --- |
| L1 | Authoritative sources | Government portals, laws, standards, client publications, corporate filings, project documents, manufacturer information and verified interviews. |
| L2 | Capture and intake | Source records, research notes, document extracts, data imports, meeting records and working hypotheses. |
| L3 | Semantic organisation | EOM identities, classes, roles, relationships, vocabularies, jurisdiction and temporal context. |
| L4 | Curated enterprise knowledge | Validated assertions, modules, findings, assumptions, decisions, recommendations and lessons learned. |
| L5 | Controlled views and publications | Country and sector reports, business plans, manuals, registers, dashboards, briefing notes and proposal content. |
| L6 | Decision and AI use | Human analysis, management decisions, structured search, retrieval, synthesis and future AI-assisted workflows. |

## 5.2 Architecture flow

Information may enter through many channels, but it shall not bypass the validation and semantic layers when it is used for consequential decisions. A market estimate copied directly from a third-party report into a financial model without source, date, geographic boundary or confidence would violate this architecture.

## 5.3 Federated physical implementation

The architecture permits a federated implementation. Documents may remain in the repository, structured registers may be maintained in spreadsheets or databases, and published outputs may be Word, PDF or dashboards. Federation is acceptable only where authoritative ownership and cross-references remain clear.

## 5.4 Controlled transformation

Transformations between layers shall preserve meaning and traceability. Extracting a project value from a source, converting currency, deriving an estimate or combining multiple sources shall be identifiable as a transformation rather than presented as an original fact.

# 6. Knowledge Asset Taxonomy

| Asset Class | Definition |
| --- | --- |
| Source Record | Controlled reference to an external or internal source, including publisher, date, location and authority. |
| Evidence Item | The specific excerpt, table, image, observation or record supporting an assertion. |
| Knowledge Assertion | A discrete claim expressed using an EOM entity, relationship or property, with evidence and validity context. |
| Working Hypothesis | A provisional proposition requiring validation before consequential use. |
| Assumption | A stated condition adopted for analysis where evidence is incomplete or unavailable. |
| Finding | A reviewed interpretation arising from one or more assertions. |
| Recommendation | A proposed course of action supported by findings, assumptions and constraints. |
| Decision | An approved choice with owner, rationale, date and consequences. |
| Lesson Learned | A validated insight arising from completed work or observed outcomes. |
| Knowledge Module | A reusable governed package combining related assertions, context and narrative for repeated use. |
| Controlled Register | A structured collection of related records maintained under defined ownership and lifecycle. |
| Controlled Publication | A curated view prepared for a defined audience and purpose, including reports, manuals, business plans and briefings. |
| Dataset / Model | A controlled quantitative or structured analytical asset with defined inputs, assumptions and version. |
| Dashboard / View | A current presentation of governed records, not a separate source of truth. |

## 6.1 Control intensity

Knowledge assets shall be assigned a control level proportionate to their intended use. Working hypotheses may be lightly controlled; recommendations supporting capital commitment, regulatory submissions or business establishment decisions require stronger evidence, review and approval.

| Control Level | Typical Use | Minimum Control |
| --- | --- | --- |
| K0 - Working | Unverified leads, temporary notes, early hypotheses | Owner and source location; clearly marked unverified. |
| K1 - Referenced | Reusable facts and extracted evidence | Source, date, context, status and basic validation. |
| K2 - Reviewed | Findings, assumptions, modules and analytical inputs | Named reviewer, confidence, jurisdiction/time validity and dependencies. |
| K3 - Approved | Decisions, approved methodologies, baseline manuals and consequential business inputs | Formal approval, revision control, impact assessment and supersession rules. |

# 7. Knowledge Domains and Ownership

| Domain | Coverage | Accountable Steward |
| --- | --- | --- |
| Programme Governance | Purpose, scope, architecture decisions, controlled documents and programme status | Programme Director / Document Control |
| Market Intelligence | Countries, sectors, clients, developers, projects, competitors and market conditions | Market Intelligence Lead |
| Business Establishment | Legal structures, licensing, tax, employment, banking, insurance and local-content obligations | Business Establishment Lead |
| Commercial and Financial | Fees, costs, salaries, margins, capital, cash flow, financial models and benchmarks | Commercial / Finance Lead |
| Engineering and Technical | Standards, systems, design methods, technology, suppliers and technical lessons | Technical Director / Discipline Leads |
| Procurement and Delivery | Procurement routes, prequalification, contracts, tendering, project delivery and commissioning | Delivery / Commercial Lead |
| Operations and Corporate Capability | Quality, people, digital delivery, business development and operational controls | Operations Lead |
| AI and Digital Enablement | Approved automation, retrieval, model use, validation and future agents | AI / Digital Lead |

## 7.1 Domain boundaries

Domains are stewardship boundaries, not organisational departments. A single knowledge object may be relevant to several domains, but one steward shall be accountable for its authoritative definition and quality. Cross-domain use shall be managed through references and relationships rather than duplicated ownership.

## 7.2 Country and sector overlays

UAE, KSA and future country libraries are jurisdictional overlays across the knowledge domains. Data centres, healthcare, airports, rail, district cooling and other target sectors are sector overlays. Country and sector classifications shall therefore be represented as context on governed knowledge, not as independent copies of the same organisation, standard or technology.

# 8. Controlled Knowledge Lifecycle

*Figure 3 - Controlled knowledge lifecycle*

| Stage | Purpose | Minimum Exit Condition |
| --- | --- | --- |
| Discover | Identify a source, question, gap or potential knowledge item. | Lead or source reference exists. |
| Capture | Create a source record, extract evidence and retain relevant context. | Publisher, date, location and basic classification recorded. |
| Validate | Check authority, relevance, duplication, currency and consistency. | Validation status and reviewer recorded where required. |
| Structure | Assign EOM identities, relationships, vocabularies and knowledge asset class. | Required context and evidence linked. |
| Publish | Create a controlled module, register entry, report section or other approved view. | Audience, purpose, issue and owner defined. |
| Use | Apply knowledge in analysis, design, planning or decisions. | Intended use compatible with control level and confidence. |
| Review | Revalidate at scheduled or event-driven intervals. | Review date, disposition and changes recorded. |
| Retire / Supersede | Withdraw invalid or obsolete knowledge while preserving history. | Replacement, reason and effective date identified. |

## 8.1 Review triggers

- Regulatory or standards change.
- New official project or corporate information.
- Material contradiction between authoritative sources.
- Change in company ownership, project status, procurement route or programme.
- Use of the knowledge in a new country, sector or decision context.
- Scheduled review date reached.
- Error or quality concern identified by a user.
## 8.2 Retention

Superseded knowledge shall normally be retained for auditability and trend analysis. It shall not remain discoverable as current without an explicit superseded status and a reference to the replacement where one exists.

# 9. Evidence, Provenance and Assertion Architecture

*Figure 4 - Evidence-to-decision architecture*

## 9.1 Source hierarchy

| Tier | Source Type | Typical Authority |
| --- | --- | --- |
| S1 | Government, regulator, legislation, standards body or formal authority publication | Primary source for legal, regulatory and standards requirements. |
| S2 | Official client, operator, developer or corporate publication | Primary source for organisation, project and announced investment facts. |
| S3 | Contract, project document, verified meeting record or direct written confirmation | Project-specific or commercial primary evidence subject to confidentiality. |
| S4 | Peer-reviewed research, recognised industry association or audited market dataset | Strong supporting evidence for technical or market analysis. |
| S5 | Reputable industry intelligence, professional media or conference material | Supporting evidence requiring corroboration for consequential decisions. |
| S6 | Vendor marketing, informal commentary, social media or unverified lead | Discovery input only unless independently validated. |

## 9.2 Assertion pattern

A knowledge assertion shall identify the subject, relationship or property, object or value, source evidence, effective date or period, jurisdiction where relevant, confidence and verification status. Assertions may be direct, calculated, estimated or derived, but the method shall be explicit.

## 9.3 Findings and recommendations

A finding is not a source fact. It is an accountable interpretation that may combine several assertions. A recommendation is a proposed response that may additionally depend on assumptions, constraints, risk appetite and business objectives. The architecture shall preserve these distinctions so that judgement is not presented as evidence.

## 9.4 Confidence

| Code | Meaning | Use |
| --- | --- | --- |
| C4 - Confirmed | Supported by current authoritative evidence with no material contradiction. | May support approved decisions within its stated scope. |
| C3 - High | Supported by strong evidence, with minor uncertainty or incomplete detail. | Suitable for planning with stated limitations. |
| C2 - Moderate | Plausible and partly supported, but material verification remains outstanding. | Scenario analysis or provisional planning only. |
| C1 - Low | Weak, indirect or conflicting evidence. | Discovery and risk identification only. |
| C0 - Unknown | No defensible confidence assigned. | Must not support consequential conclusions. |

# 10. Enterprise Knowledge Module Standard

*Figure 5 - Enterprise Knowledge Module pattern*

## 10.1 Purpose

An Enterprise Knowledge Module (EKM) is a governed, reusable unit of curated knowledge that can be incorporated into several controlled publications without creating independent versions of the same underlying content. Modules are appropriate for stable concepts such as programme purpose, market-entry assumptions, business-model descriptions, standard methodologies, client profiles or approved technical positions.

## 10.2 Minimum module content

| Field | Requirement |
| --- | --- |
| Module ID | Persistent module identifier distinct from document number. |
| Title and purpose | Clear description of the knowledge and intended reuse. |
| Scope and exclusions | Country, sector, time period, service or technical boundaries. |
| Owner and steward | Accountability for meaning, quality and review. |
| Authoritative assertions | The governed facts or positions expressed by the module. |
| Evidence and sources | Traceable support and verification status. |
| Context and validity | Jurisdiction, effective period, confidence and assumptions. |
| Dependencies | Required ontology terms, modules, datasets or decisions. |
| Consumers | Manuals, reports, business plans, proposals or applications that use the module. |
| Status and revision | Working, reviewed, approved, superseded or retired. |

## 10.3 Module granularity

A module shall be large enough to express one coherent reusable concept and small enough to review and revise without affecting unrelated content. Entire manuals shall not be treated as modules. Conversely, individual words or isolated data points should normally remain vocabulary terms or assertions rather than modules.

## 10.4 Incorporation into publications

A publication may reproduce module content where readability requires it, but it shall record the module ID and revision or maintain another reliable reference to the authoritative module. Publication-specific commentary may be added, provided it is clearly distinguishable from the underlying controlled knowledge.

# 11. Knowledge Views and Publications

| View Type | Purpose |
| --- | --- |
| Country Library View | All governed knowledge relevant to a jurisdiction, organised across market, business, regulatory, commercial and sector domains. |
| Sector View | Projects, clients, technologies, standards, competitors and opportunities relevant to a defined sector within one country. |
| Organisation / Client View | Identity, ownership, roles, projects, procurement patterns, relationships and strategic assessment. |
| Project View | Location, status, sector, parties, capacity, value, procurement, standards, evidence and opportunity status. |
| Regulatory View | Authorities, instruments, approvals, obligations, applicability and effective dates. |
| Business-Planning View | Assumptions, scenarios, costs, risks, target clients, staffing and financial outputs. |
| Technical View | Standards, systems, design methods, equipment, suppliers, performance data and lessons learned. |
| Executive View | Concise decision-focused summary of current findings, risks, recommendations and confidence. |

## 11.1 Publication rule

A controlled publication is a curated view prepared for an audience and decision purpose. It may combine current assertions, findings, modules, tables and diagrams. The publication does not become the sole authoritative source for every embedded fact unless it is specifically designated as such.

## 11.2 Snapshot versus live view

PDF and issued Word documents are controlled snapshots. Dashboards and database views may be live. Both are legitimate, but the user shall be able to determine the currency, source and status of the information displayed.

## 11.3 Country and sector separation

UAE and KSA publications shall remain distinct where regulations, commercial practice, licensing, costs or procurement differ. Shared international technical knowledge may be reused through common modules, with country-specific applicability stated in the view.

# 12. Search, Retrieval and Access Patterns

## 12.1 Retrieval modes

| Mode | Example | Architecture Requirement |
| --- | --- | --- |
| Exact / keyword | Find a document number, project name, company alias or standard reference. | Controlled names, aliases and identifiers. |
| Faceted | Filter KSA data-centre projects by city, status, capacity or developer. | Consistent classification and mandatory context fields. |
| Relationship | Find projects designed by a consultant and regulated by a particular authority. | Explicit EOM relationships with direction and validity. |
| Semantic | Find knowledge conceptually related to liquid cooling, market-entry barriers or healthcare licensing. | Well-defined modules, descriptions and controlled terminology. |
| Evidence trace | Show the sources supporting a market-size figure or recommendation. | Assertion-to-evidence and source links. |
| Temporal | Show only current requirements or changes since a specified date. | Effective dates, review dates, supersession and status. |

## 12.2 Search result requirements

Where practical, retrieved knowledge shall expose identity, title, asset type, owner, current status, country or jurisdiction, sector, verification status, review date and evidence link. Search convenience shall not obscure whether a result is current, superseded, estimated or unverified.

## 12.3 AI-assisted retrieval

Future retrieval-augmented generation may use governed knowledge, but the architecture requires the system to preserve source attribution, status and scope. AI output shall remain a generated response, not a new authoritative assertion, until reviewed and promoted through the controlled lifecycle.

## 12.4 Access patterns

- Executive decision support and board briefings.
- Market and business-development research.
- Technical and regulatory review.
- Commercial estimating and financial modelling.
- Proposal and tender preparation.
- Project mobilisation, design and commissioning support.
- Training, onboarding and lessons learned.
# 13. Security, Classification and Access

| Classification | Typical Content | Control |
| --- | --- | --- |
| Public | Information intended for public distribution or derived entirely from public sources. | No special restriction beyond accuracy and copyright compliance. |
| Internal | General internal knowledge not intended for unrestricted external issue. | Access to authorised Project Falcon participants. |
| Internal Strategic | Market-entry, financial, competitor, client-targeting and enterprise architecture knowledge. | Need-to-know access; controlled external release. |
| Confidential Project | Client, tender, project, contract or partner information subject to confidentiality. | Access and use governed by project or contractual restrictions. |
| Restricted | Highly sensitive legal, financial, personal, security or commercial information. | Explicit approval, limited access and enhanced controls. |

## 13.1 Least privilege

Access shall be proportionate to role and business need. A single-source architecture does not imply universal access. Knowledge may be authoritative and reusable while remaining restricted to approved users and views.

## 13.2 Source restrictions

Copyright, licence, confidentiality, personal information and contractual restrictions shall remain attached to source records and flow into derived assets where required. A public conclusion may be supported by confidential evidence, but the confidential source shall not be exposed in an uncontrolled publication.

## 13.3 AI restrictions

Restricted or confidential knowledge shall not be submitted to external AI systems unless the platform, contractual terms, data controls and authorisation are approved for that classification.

# 14. Knowledge Quality and Governance

| Quality Dimension | Test |
| --- | --- |
| Accuracy | The content is factually and technically correct within its stated confidence and scope. |
| Authority | Sources and reviewers are appropriate to the consequence of use. |
| Completeness | Required context, evidence, status, dates and relationships are present. |
| Consistency | The content uses EOM identities, vocabulary and definitions without contradiction. |
| Currency | The knowledge is current or clearly identified as historical or superseded. |
| Traceability | Users can follow conclusions back to assertions, evidence and sources. |
| Relevance | The knowledge supports an approved business, engineering or decision need. |
| Usability | The knowledge is understandable, searchable and reusable by the intended audience. |
| Security | Classification, confidentiality and access restrictions are applied correctly. |

## 14.1 Roles

| Role | Core Accountability |
| --- | --- |
| Programme Director | Approves architecture baseline and consequential enterprise decisions. |
| Knowledge Architecture Lead | Owns EKAM interpretation, architecture integrity and cross-domain consistency. |
| Domain Steward | Owns the meaning, quality and review of knowledge within a domain. |
| Asset Owner | Maintains a specific module, register, publication, dataset or model. |
| Reviewer | Independently checks evidence, interpretation, technical quality or business relevance. |
| Document Controller | Maintains controlled issue, revision, publication and archive status. |
| User | Applies knowledge within its stated scope and reports errors or changed conditions. |

## 14.2 Quality disposition

Quality findings shall be classified as critical, major, minor or observation based on the potential effect on decisions, regulatory compliance, technical integrity or financial exposure. Critical and major findings shall prevent approval or consequential use unless formally waived by the appropriate authority.

## 14.3 Metrics

- Percentage of approved knowledge assets with current review status.
- Percentage of consequential findings traceable to evidence.
- Duplicate or conflicting identity rate.
- Critical and major validation findings open beyond target period.
- Search success against approved competency questions.
- Use of superseded knowledge in active publications or models.
# 15. Downstream Manual Interfaces

## 15.1 EDSM requirements

The EDSM shall provide implementable structures for the asset classes and minimum information defined by this manual, including identity, status, owner, source, evidence, validity, confidence, classification, relationships, revisions and consumers. It shall preserve the distinction between source records, assertions, findings, modules and publications.

## 15.2 PWBS requirements

The PWBS shall allocate work to establish the knowledge domains, populate country and sector libraries, define ownership, perform validation, produce controlled publications and maintain the lifecycle. It shall distinguish one-time foundation work from recurring research and review.

## 15.3 UAE and KSA implementation

Initial implementation shall prioritise the knowledge required to compare UAE and KSA entry options, assess consultancy and D&C business models, understand data-centre and major-infrastructure opportunities, establish regulatory and commercial feasibility, and develop defensible business plans.

## 15.4 Deliberately deferred items

- Detailed platform and software architecture.
- Automated content-component publishing.
- Full knowledge graph implementation.
- Advanced AI agents and autonomous workflows.
- Enterprise-wide SOP library.
- Discipline-level technical knowledge schemas beyond verified initial use cases.
# 16. Foundation Implementation Priorities

| Priority | Action | Outcome |
| --- | --- | --- |
| P1 | Approve the architecture layers, asset taxonomy and lifecycle as the foundation for the EDSM. | Foundation decision |
| P2 | Confirm the initial knowledge domains and nominate provisional stewards. | Governance |
| P3 | Use the EOM identifiers and vocabularies when building the first UAE and KSA registers. | Semantic consistency |
| P4 | Create minimum source, evidence, assertion, module and publication structures in the EDSM. | Data architecture |
| P5 | Select a limited set of competency questions to test retrieval and traceability during implementation. | Validation |
| P6 | Populate priority country, sector, client, project and regulatory knowledge only after the EDSM and PWBS establish the required controls. | Execution sequence |

## 16.1 Minimum viable knowledge architecture

Issue 0.1 is sufficient to proceed to detailed data-schema development because it defines what knowledge assets must exist, how they relate to evidence and controlled publications, what lifecycle states are required, and which quality and access concepts must be represented. It intentionally avoids creating a comprehensive technology solution before the UAE and KSA implementation needs are tested.

## 16.2 Foundation issue completion statement

Issue 0.1 Foundation Completion The foundation Enterprise Knowledge Architecture established in Issue 0.1 remains the governing base for this cumulative Issue 0.2. Chapters 17-22 and Appendices D-H provide the detailed implementation extensions required for domain, module, publication and competency-question control.

# 17. Detailed Knowledge-Domain Profiles

## 17.1 Purpose of a domain profile

A knowledge-domain profile translates a broad subject area into an implementable control boundary. It states the decisions supported, scope, exclusions, authoritative asset types, ownership, review expectations, competency questions and interfaces. Profiles prevent the domain register from becoming a list of labels with no operational meaning.

*Figure 6 - Knowledge domain profile structure*

## 17.2 Required profile elements

| Element | Requirement |
| --- | --- |
| Identity | Domain code, name, purpose and accountable steward. |
| Decision use | Named business, technical, commercial or governance decisions supported. |
| Scope | Subjects, object types and relationships included. |
| Exclusions | Subjects governed elsewhere or deliberately deferred. |
| Core assets | Required source records, assertions, modules, registers, models and publications. |
| Context overlays | Country, jurisdiction, sector, client, project and time dimensions that change meaning. |
| Quality controls | Evidence, confidence, freshness, completeness and conflict checks. |
| Review triggers | Scheduled cadence and event-driven changes requiring reassessment. |
| Competency questions | Questions that the domain must be able to answer with traceable evidence. |
| Interfaces | Dependencies on other domains, EOM concepts, EDSM records and PWBS work packages. |

## 17.3 Primary domain profiles

| Code | Domain | Profile Scope | Steward | Priority Assets |
| --- | --- | --- | --- | --- |
| KD-GOV | Programme Governance | Controlled scope, decisions, issues, document status and architecture baselines. | Programme Director | MDR, architecture decisions, approval records, change logs. |
| KD-MKT | Market Intelligence | Country demand, sectors, clients, projects, competitors, partners and opportunity signals. | Market Intelligence Lead | Country modules, sector modules, project/client registers, pipeline views. |
| KD-BUS | Business Establishment | Legal form, licensing, ownership, employment, banking, tax, insurance and establishment obligations. | Business Establishment Lead | Regulatory pathway modules, requirement registers, establishment decision papers. |
| KD-COM | Commercial and Financial | Fees, salaries, costs, margins, working capital, cash flow, risk allowances and investment assumptions. | Commercial / Finance Lead | Cost benchmarks, financial models, commercial assumptions and scenario outputs. |
| KD-ENG | Engineering and Technical | Applicable standards, engineering methods, sector requirements, products, systems and technical lessons. | Technical Director | Standards register, technical basis modules, compliance matrices and lessons learned. |
| KD-PRC | Procurement and Delivery | Procurement routes, contracts, tendering, subcontracting, supervision, commissioning and delivery risk. | Delivery / Commercial Lead | Procurement profiles, contract registers, delivery model modules and bid controls. |
| KD-OPS | Operations and Corporate Capability | People, quality, business development, digital systems, knowledge operations and corporate capability. | Operations Lead | Operating model modules, capability matrix, resource plan and operating controls. |
| KD-AI | AI and Digital Enablement | Approved retrieval, automation and analytical assistance with human accountability and access control. | AI / Digital Lead | Use-case register, approved tool records, restrictions, evaluations and monitoring evidence. |

## 17.4 Country, sector and decision overlays

Country and sector are overlays rather than independent copies of the entire architecture. A UAE data-centre module and a KSA data-centre module may share the same sector structure while retaining separate jurisdiction, evidence, dates, risks and conclusions. Decision overlays assemble the relevant domains for a named decision without transferring ownership of the underlying knowledge.

| Overlay | Examples | Mandatory Context |
| --- | --- | --- |
| Country | UAE, KSA and future jurisdictions | Local law, market conditions, authorities, currency, language and effective dates. |
| Sector | Data centres, healthcare, airports, rail, district cooling, commercial and infrastructure | Sector demand, technical expectations, procurement routes, participants and evidence sources. |
| Organisation | Client, authority, partner, competitor, supplier | Roles, relationships, capability, reputation, opportunity relevance and temporal status. |
| Project / Opportunity | Named asset, programme, tender or lead | Scope, stage, value, procurement, stakeholders, probability and next action. |
| Decision | Country entry, business model, sector priority, partner choice or bid/no-bid | Decision owner, criteria, alternatives, evidence cut-off, assumptions, risks and outcome. |

## 17.5 Domain stewardship and conflicts

A domain steward is accountable for the architecture and quality of the domain, not for authoring every record. Where two domains make conflicting claims, the conflict shall be recorded and resolved through evidence and accountable review. Publication authors shall not silently select the preferred claim or overwrite a contradictory source.

# 18. Enterprise Knowledge Module Catalogue and Registration

## 18.1 Module catalogue purpose

The module catalogue identifies reusable knowledge components that should be maintained once and consumed by multiple publications, models and decisions. It is not a requirement to split every document into small fragments. A module is justified when the content has a stable purpose, a clear owner, a distinct review cycle and more than one credible consumer.

*Figure 7 - Knowledge module portfolio and dependency model*

## 18.2 Module identifier and registration

Initial module identifiers shall use the pattern EKM-<DOMAIN>-<SUBJECT>-<NNN>. Country or sector qualifiers may be included where they materially change the knowledge. Persistent identifiers shall not encode temporary status, revision or owner names.

| Registration Field | Minimum Requirement |
| --- | --- |
| Module ID | Persistent controlled identifier. |
| Title and purpose | Plain-language description of the knowledge maintained. |
| Domain and steward | Primary domain and accountable owner. |
| Scope and exclusions | Boundary of the module and content governed elsewhere. |
| Context | Country, jurisdiction, sector, organisation, project or decision context. |
| Inputs | Source records, evidence, assertions, registers, models and upstream modules. |
| Outputs | Findings, reusable content, assumptions, tables, conclusions or decision criteria. |
| Consumers | Publications, models, views, competency questions and decisions that use the module. |
| Dependencies | Required upstream modules and controlled vocabularies. |
| Status and revision | Draft, review, approved, superseded or retired, with revision record. |
| Validity and review | Effective date, review date, expiry or event-driven trigger. |
| Quality and access | Confidence, validation state, classification and restrictions. |

## 18.3 Module design rules

- A module shall answer a coherent set of related competency questions or support a named decision component.
- A module shall not combine UAE and KSA conclusions where jurisdiction materially changes the answer.
- Quantitative assumptions shall reference a controlled dataset, model or assumption record rather than being embedded only in prose.
- A module shall identify upstream dependencies so that changes can be assessed without searching every publication manually.
- A module may contain approved narrative, tables, calculations and diagrams, but its authoritative content and status must be unambiguous.
- Duplicate modules shall be merged, deprecated or clearly differentiated by scope; aliases shall not create parallel authorities.
- A publication-specific introduction or formatting text is not normally a reusable module.
## 18.4 Initial portfolio

| Module ID | Title | Domain | Context | Purpose |
| --- | --- | --- | --- | --- |
| EKM-GOV-BASE-001 | Programme Governance Baseline | KD-GOV | Global | MDR status, architecture decisions and programme controls. |
| EKM-CNT-UAE-001 | UAE Country Operating Context | KD-MKT/KD-BUS | UAE | Country structure, jurisdictions, authorities, market context and establishment implications. |
| EKM-CNT-KSA-001 | KSA Country Operating Context | KD-MKT/KD-BUS | KSA | Country structure, authorities, market context, localisation and establishment implications. |
| EKM-MKT-DEM-001 | Market Demand and Pipeline Method | KD-MKT | Global method | Demand drivers, pipeline definitions, evidence and confidence method. |
| EKM-SEC-DC-001 | Data Centre Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Demand, participants, procurement, technical requirements and qualification expectations. |
| EKM-SEC-HC-001 | Healthcare Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Demand, authorities, technical expectations and procurement environment. |
| EKM-SEC-AP-001 | Airport Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Airport programmes, stakeholders, systems, compliance and delivery routes. |
| EKM-SEC-RLT-001 | Rail and Metro Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Rail programmes, authorities, systems, standards and delivery environment. |
| EKM-SEC-DCL-001 | District Cooling Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Developers, utilities, technologies, concessions, procurement and technical criteria. |
| EKM-REG-PATH-001 | Business Establishment Regulatory Pathway | KD-BUS | UAE or KSA | Legal and licensing pathway, dependencies, time, evidence and open matters. |
| EKM-COM-BM-001 | Business Model Economics | KD-COM | UAE/KSA scenarios | Consultancy and D&C cost, fee, margin, capital, cash-flow and risk assumptions. |
| EKM-ENG-STD-001 | Engineering Standards Basis | KD-ENG | Country/sector-specific | Local mandatory requirements and approved international supporting standards. |
| EKM-PRC-DLV-001 | Procurement and Delivery Environment | KD-PRC | Country/sector-specific | Tendering, contracts, delivery models, payment, risk and partner implications. |
| EKM-OPS-CAP-001 | Operating Capability Model | KD-OPS | Business model-specific | Roles, competencies, systems, quality and resource requirements. |
| EKM-RSK-ENTRY-001 | Market Entry Risk Register and Treatment | Cross-domain | UAE/KSA | Strategic, legal, commercial, delivery, technical and operational risks. |
| EKM-DEC-ENTRY-001 | Country and Business Model Decision Package | Cross-domain | Comparative | Decision criteria, alternatives, evidence, scenarios, risks and recommendation. |

## 18.5 Dependency and change impact

The catalogue shall record which publications, models and decisions consume each module. When a module changes materially, the steward shall assess whether downstream assets require update, reapproval or explicit confirmation that the change does not affect them. This dependency assessment is an architectural requirement; the EDSM will define the physical records and the PWBS will define the work steps.

# 19. Controlled Publication and View Architecture

## 19.1 Publications as governed compositions

A controlled publication is an approved composition of knowledge modules, registers, models, evidence references and publication-specific narrative. The publication is authoritative for its issued purpose and date, but it does not become the sole owner of the underlying reusable knowledge.

*Figure 8 - Controlled publication composition*

## 19.2 Publication classes

| Code | Publication Class | Purpose | Primary Control |
| --- | --- | --- | --- |
| PUB-MAN | Manual | Governing architecture, standard or controlled method. | Formal issue and revision. |
| PUB-MIR | Market Intelligence Report | Country, market or comparative findings for planning. | Fixed evidence cut-off and reviewed conclusions. |
| PUB-SBR | Sector Brief | Focused sector demand, participants, standards and opportunity position. | Country and date-specific. |
| PUB-ORG | Organisation Profile | Client, authority, partner, competitor or supplier intelligence. | Role and time-qualified. |
| PUB-PRJ | Project / Opportunity Profile | Named project, programme, tender or lead. | Stage, probability, source and next action. |
| PUB-REG | Regulatory Guide | Requirements, authorities, pathways and evidence. | Jurisdiction and effective-date controlled. |
| PUB-BPL | Business Plan | Integrated market, operating and financial plan. | Scenario, assumptions and approval controlled. |
| PUB-DEC | Decision Paper | Alternatives, evidence, criteria, risks and recommended action. | Named decision owner and evidence cut-off. |
| PUB-ENG | Engineering Guide / Basis | Technical requirements, standards, methods and design basis. | Professional review and applicability controlled. |
| PUB-VIEW | Managed View / Dashboard | Current filtered presentation of governed records. | Refresh logic and access controlled. |

## 19.3 Minimum publication metadata

| Metadata | Requirement |
| --- | --- |
| Document identity | Number, title, owner, status, issue/revision and classification. |
| Purpose and audience | Decision or use supported and intended readers. |
| Scope and exclusions | Countries, sectors, periods, objects and matters not covered. |
| Evidence cut-off | Date/time boundary for sources, data and conclusions. |
| Dependencies | Modules, registers, models, vocabularies and upstream publications used. |
| Assumptions and limitations | Material conditions, uncertainty, missing evidence and non-reliance boundaries. |
| Approval and accountability | Preparer, reviewers, approver and professional accountability where relevant. |
| Update model | Static issue, periodic refresh, event-driven update or managed view. |
| Supersession | Assets replaced and downstream assets requiring review. |
| Access and distribution | Classification, restrictions and approved audience. |

## 19.4 Static issue, managed view and decision brief

| Type | Purpose | Mandatory Control | Example |
| --- | --- | --- | --- |
| Static issue | Fixed snapshot issued for reference or approval. | PDF plus editable source; evidence cut-off and revision fixed. | Country report, manual, business plan. |
| Managed view | Current presentation generated from governed records. | Refresh rule, owner, access, filters and last-updated timestamp. | Opportunity pipeline, client map, document register. |
| Decision brief | Time-bounded synthesis prepared for a named choice. | Decision criteria, alternatives, evidence cut-off, confidence and accountable owner. | Country selection, partner choice, bid/no-bid. |

## 19.5 Publication reuse and change rules

- Publications shall reference authoritative modules and datasets rather than reproduce them as uncontrolled copies where practical.
- Where content is copied for a static issue, the source module and revision or snapshot date shall be recorded.
- A change to formatting, narrative flow or executive emphasis does not automatically change the underlying module.
- A material change to a module shall trigger impact assessment for each active publication and decision package that consumes it.
- Managed views shall identify the data refresh time and shall not imply approval of records that remain in draft or unvalidated status.
- Externally issued material shall pass the applicable confidentiality, legal, commercial and technical review before release.
## 19.6 Publication assembly matrix

| Publication | Required Composition | Mode | Primary Decision |
| --- | --- | --- | --- |
| UAE Country Intelligence Report | UAE context, market demand, establishment, regulation, commercial, sector summaries and risks. | Static issue | Country-entry decision and business plan. |
| KSA Country Intelligence Report | KSA context, market demand, establishment, localisation, regulation, commercial, sector summaries and risks. | Static issue | Country-entry decision and business plan. |
| UAE/KSA Comparative Decision Paper | Comparable criteria, scenarios, risks and recommendation from both country libraries. | Decision brief | Country and business-model selection. |
| Sector Opportunity Brief | Country-specific sector profile, clients, projects, qualification, competition and technical requirements. | Static issue / periodic refresh | Sector prioritisation and BD plan. |
| Priority Client Profile | Organisation identity, roles, relationships, procurement behaviour and active opportunities. | Managed profile | Account planning and engagement. |
| Establishment Business Plan | Operating model, legal pathway, capability, staffing, financial model, risk and implementation roadmap. | Static issue | Investment and mobilisation approval. |
| Opportunity Pipeline View | Projects, stage, value, probability, relationships, source and next action. | Managed view | Business development management. |

# 20. Competency Questions and Retrieval Design

## 20.1 Purpose

Competency questions are decision-oriented tests of the knowledge architecture. They specify what the system must be able to answer, not merely what documents should exist. A question is satisfied only when the answer is current enough for the stated use, traceable to evidence, clear about uncertainty and available to the authorised user.

*Figure 9 - Competency question traceability*

## 20.2 Competency-question record

| Field | Requirement |
| --- | --- |
| Question ID and wording | Stable identifier and unambiguous decision-oriented question. |
| Decision and owner | Decision or action supported and accountable user. |
| Scope and context | Country, sector, organisation, project, period and scenario. |
| Required evidence | Minimum source types, authority and coverage. |
| Required assets | Assertions, modules, registers, datasets, models and publications. |
| Answer method | Filters, relationship traversal, comparison, calculation or reviewed interpretation. |
| Freshness and validity | Maximum age, effective date and event-driven triggers. |
| Output form | Narrative, table, map, ranking, model result or decision brief. |
| Confidence and caveats | Minimum confidence, unresolved conflicts and limitations. |
| Access and review | Permitted audience and required reviewer or approver. |

## 20.3 Question classes

| Class | Question Focus | Typical Use |
| --- | --- | --- |
| Strategic | Where and how should the business enter and grow? | Country selection, business model, sector priority. |
| Market | Where is demand, who controls it and what is the credible pipeline? | Sector demand, client map, project pipeline. |
| Regulatory | What must be licensed, approved, certified or complied with? | Establishment, professional practice, technical compliance. |
| Commercial | What revenue, cost, margin, capital and cash-flow outcomes are credible? | Financial model and commercial risk. |
| Technical | What standards, systems, capabilities and evidence are required? | Engineering basis, compliance and prequalification. |
| Delivery | How are opportunities procured, contracted, resourced and delivered? | Procurement route, partner need, programme and delivery risk. |
| Operational | What people, systems, governance and knowledge capability are needed? | Operating model and mobilisation plan. |
| Change detection | What material evidence or conclusion has changed since the last approved decision? | Review and reapproval trigger. |

## 20.4 Retrieval and answer requirements

- Answers shall retain the question scope and shall not silently broaden from one jurisdiction, sector or period to another.
- Where multiple authoritative sources conflict, the answer shall expose the conflict and the basis for any preferred interpretation.
- Calculated answers shall identify the model, scenario, assumptions, units, currency, date basis and sensitivity where material.
- AI-assisted retrieval may propose candidate evidence or summaries, but high-consequence answers require human review and controlled source links.
- A question may return “insufficient evidence” where the minimum evidence threshold is not met; unsupported certainty is not an acceptable answer.
- Repeated questions should consume maintained modules and registers rather than initiate a new uncontrolled research exercise each time.
## 20.5 Initial competency-question set

| ID | Question | Class | Primary Answer Asset | Freshness |
| --- | --- | --- | --- | --- |
| CQ-001 | Which of UAE and KSA provides the stronger initial entry case for the approved business objectives and risk appetite? | Strategic | Comparative decision paper | Quarterly / material change |
| CQ-002 | Which consultancy, supervision or D&C legal and licensing pathways are available in each target jurisdiction? | Regulatory | Country establishment modules | On regulatory change |
| CQ-003 | Which sectors have the strongest evidence-backed demand and accessible pipeline over the next 24-36 months? | Market | Sector briefs and pipeline view | Monthly / quarterly |
| CQ-004 | Which clients, authorities, developers and delivery partners control the priority opportunities? | Market | Organisation profiles and relationship register | Monthly |
| CQ-005 | What local ownership, localisation, professional registration and staffing obligations affect each business model? | Regulatory / Operations | Establishment and capability modules | On legal change |
| CQ-006 | What fee levels, margins, payment terms, working-capital exposure and cost bases are credible? | Commercial | Commercial benchmarks and financial model | Quarterly |
| CQ-007 | What minimum capital and cash runway are required under base, downside and growth scenarios? | Commercial | Establishment financial model | At scenario revision |
| CQ-008 | What standards, authority requirements and technical accreditations apply to each priority sector? | Technical | Engineering standards basis and compliance register | On requirement change |
| CQ-009 | What delivery and procurement models dominate the target opportunities, and where is a local partner required? | Delivery | Procurement environment modules | Quarterly |
| CQ-010 | What evidence demonstrates capability for data-centre and mission-critical work? | Technical / Operations | Capability matrix and project evidence | At prequalification |
| CQ-011 | Which named projects are credible, current, addressable and aligned with our capability and timing? | Market | Opportunity pipeline view | Monthly |
| CQ-012 | What are the principal strategic, legal, commercial, technical and delivery risks, and who owns treatment? | Cross-domain | Entry risk register | Monthly / decision gate |
| CQ-013 | How do the consultancy and D&C models compare on capital, risk, margin, control, speed and capability requirements? | Strategic / Commercial | Business model decision package | At business-plan revision |
| CQ-014 | What roles, competencies, systems and governance are required for the first 12, 24 and 36 months? | Operations | Operating capability and resource plan | Quarterly |
| CQ-015 | What material evidence, assumption or conclusion has changed since the last approved recommendation? | Change detection | Change impact report | At each review |

# 21. Cross-Domain Decision Packages

## 21.1 Purpose

A decision package is a controlled, time-bounded synthesis of the knowledge needed for a named choice. It is not a replacement for the underlying domain modules. Its purpose is to make the decision basis transparent, comparable and reviewable while preserving traceability to the authoritative knowledge.

*Figure 10 - Cross-domain decision package*

## 21.2 Minimum decision-package structure

| Component | Requirement |
| --- | --- |
| Decision statement | The exact choice, owner, authority and required decision date. |
| Alternatives | Viable options, including a no-action or defer option where relevant. |
| Criteria and weighting | Approved comparison criteria, thresholds and any weighting logic. |
| Evidence cut-off | Date and scope of information considered. |
| Knowledge inputs | Modules, registers, models, assumptions, external advice and unresolved conflicts. |
| Analysis | Comparable facts, calculations, sensitivities, scenarios and interpretation. |
| Risks and dependencies | Threats, opportunities, dependencies, mitigations and owners. |
| Recommendation | Preferred option, rationale, confidence and limitations. |
| Decision record | Outcome, conditions, dissent, owner and effective date. |
| Change triggers | Events or evidence that require review or reapproval. |

## 21.3 Priority decision packages

| ID | Package | Decision | Owner | Core Inputs |
| --- | --- | --- | --- | --- |
| DP-ENTRY-001 | Country Entry and Sequencing | UAE, KSA, dual entry or defer. | Programme sponsor | Country, market, establishment, commercial, capability and risk modules. |
| DP-BMODEL-001 | Business Model Selection | Consultancy/supervision, D&C, staged hybrid or partner-led approach. | Programme sponsor | Commercial, legal, delivery, capability, financial and risk modules. |
| DP-SECTOR-001 | Priority Sector Portfolio | Sectors to target, monitor or defer. | Business leadership | Sector demand, client/project pipeline, capability, competition and qualification. |
| DP-PARTNER-001 | Strategic Partner Selection | Partner, alliance or independent route. | Business leadership | Organisation due diligence, opportunity access, capability, legal and commercial risk. |
| DP-OPP-001 | Opportunity Bid / No-Bid | Pursue, partner, monitor or decline a named opportunity. | Bid authority | Project profile, client, scope, capability, commercial, programme and risk. |
| DP-TECH-001 | Technical Compliance Basis | Adopted local and supporting international requirements. | Technical authority | Standards, authority guidance, project requirements and professional judgment. |

## 21.4 Comparative consistency

Comparative packages shall use consistent definitions, currencies, base dates, confidence scales and evaluation periods. Differences between UAE and KSA shall be represented explicitly rather than normalised away. Where data quality differs, the comparison shall show the asymmetry and shall not assign false numerical precision.

## 21.5 Decision reuse and revalidation

A decision may be reused only within its stated scope, validity and assumptions. Reuse outside that boundary requires review. A material change to law, project pipeline, client access, cost base, capital availability, partner status or technical requirement shall trigger reassessment of the affected decision package.

# 22. Issue 0.2 Implementation and Validation

## 22.1 Implementation sequence

| Step | Action | Outcome |
| --- | --- | --- |
| I1 | Approve domain profiles and provisional stewards. | Governance baseline for implementation. |
| I2 | Confirm the initial module portfolio and remove modules without a credible consumer. | Minimum useful catalogue. |
| I3 | Define EDSM records for domains, modules, publications, competency questions and dependencies. | Physical schema readiness. |
| I4 | Map PWBS work packages to module production, review and publication activities. | Execution ownership and sequence. |
| I5 | Pilot the UAE and KSA country-context modules and one priority sector module. | Test country separation and sector reuse. |
| I6 | Assemble one comparative decision package using controlled modules and a documented evidence cut-off. | Traceability and decision usefulness test. |
| I7 | Test the initial competency questions and record unanswered or weakly evidenced questions. | Architecture validation and research backlog. |
| I8 | Review control burden and simplify fields or processes that do not improve decision quality. | Proportionate operating model. |

## 22.2 Validation tests

| Test | Acceptance Evidence |
| --- | --- |
| Profile completeness | Each approved domain has purpose, scope, owner, core assets, questions, interfaces and review triggers. |
| Module legitimacy | Each module has a clear purpose, owner, consumer and distinct review boundary. |
| Traceability | A published conclusion can be followed to modules, assertions, evidence and sources. |
| Question answerability | The pilot knowledge base can answer approved competency questions or state why it cannot. |
| Country separation | UAE and KSA evidence and conclusions remain distinguishable and jurisdiction-correct. |
| Dependency impact | A material module change identifies affected publications, models and decisions. |
| Publication control | Static issues and managed views show status, cut-off or refresh time, dependencies and approval. |
| Access control | Restricted evidence and outputs are not exposed to unauthorised users or tools. |
| Proportionality | The control effort is justified by consequence, reuse and decision value. |
| Human accountability | No consequential conclusion is approved solely because it was generated or summarised by AI. |

## 22.3 Issue 0.2 completion statement

Issue 0.2 Completion The knowledge architecture now defines the detailed domain profiles, reusable module catalogue, publication composition rules, competency questions and decision packages required to proceed with physical data-schema design and work-package planning. The next issue should address quantitative datasets and models, validation rules, change-impact controls and implementation conformance before Revision 0 consolidation.

# 23. Quantitative Knowledge Assets and Datasets

## 23.1 Purpose

Project Falcon will rely on quantitative information to compare markets, sectors, business models, partners, projects and delivery strategies. Quantitative precision does not by itself establish authority. A dataset or metric becomes controlled knowledge only when its source, meaning, scope, transformation, effective date, owner and quality disposition are explicit.

Quantitative knowledge assets include both externally acquired values and internally derived values. The architecture shall preserve the distinction between observation, assumption, calculation and judgement so that decision makers can understand what is known, what is estimated and what remains uncertain.

*Figure 11 - Quantitative knowledge asset lifecycle*

## 23.2 Quantitative asset classes

| Class | Definition | Typical examples | Primary control concern |
| --- | --- | --- | --- |
| Dataset | A governed collection of related observations or records. | Project pipeline, fee benchmarks, salary data, authority approvals, sector capacity. | Scope, lineage, completeness and freshness. |
| Measure | A directly observed or reported quantity with unit and context. | Project value, cooling capacity, staffing number, approval duration. | Unit, effective date and source authority. |
| Metric | A defined indicator derived from one or more measures. | Conversion rate, weighted sector score, utilisation, gross margin. | Formula, denominator, comparability and interpretation. |
| Parameter | A controlled value used by a model or decision method. | Tax rate, escalation rate, payment period, productivity factor. | Basis, owner, validity period and scenario assignment. |
| Benchmark | A reference range or comparator used to assess performance or plausibility. | Market fee range, salary band, margin range, programme duration. | Peer basis, sample quality and applicability. |
| Assumption | An explicit proposition accepted for analysis where evidence is incomplete or future-oriented. | Win rate, mobilisation timing, office cost, recruitment lead time. | Rationale, uncertainty, owner and sensitivity. |
| Scenario | A coherent set of assumptions representing a possible operating condition. | Base, downside, upside, delayed-entry or stress case. | Internal consistency and decision relevance. |
| Model output | A calculated result produced by a controlled model. | NPV, cash requirement, sector ranking, resource forecast. | Model version, input set and approval status. |

## 23.3 Minimum metadata

Every controlled quantitative asset shall carry, directly or by reference, the following information:

- Persistent identifier and human-readable title.
- Asset class, knowledge domain and country or sector context.
- Source or derivation method, including the transformation chain.
- Owner, steward and authorised users.
- Unit, currency, price basis and time basis where applicable.
- Geographic, organisational, project and sample scope.
- Observation date, effective date, review date and supersession status.
- Quality status, confidence, limitations and any approved waiver.
- Dependencies on assumptions, datasets, models, modules and publications.

The EDSM shall define the implementable fields and datatypes. The EKAM establishes the information that must remain visible and traceable regardless of software platform.

## 23.4 Units, currencies and normalisation

Quantitative comparison shall be made on a declared basis. Values shall not be combined or ranked until differences in unit, currency, exchange-rate date, inflation basis, tax basis, nominal or real terms, and measurement period have been resolved or disclosed.

| Normalisation dimension | Required treatment |
| --- | --- |
| Units | Store or reference the reported unit and the normalised unit; retain the conversion method. |
| Currency | Record source currency, reporting currency, exchange rate, provider and effective date. |
| Price basis | Distinguish current, constant, nominal and real values; identify the base date. |
| Tax basis | State whether values include VAT, corporate tax, withholding, duties or other charges. |
| Time basis | Distinguish point-in-time, monthly, annual, cumulative and forecast periods. |
| Capacity or scale | State denominator and operating basis before comparing rates or unit costs. |
| Geography | Record country, emirate or region and explain any transfer of benchmarks. |

## 23.5 Dataset states and control levels

Datasets may be exploratory, qualified, controlled or archived. Exploratory datasets may support research but shall not silently feed approved publications. Qualified datasets have sufficient provenance for analysis but may retain limitations. Controlled datasets have passed applicable validation and are authorised for named uses. Archived datasets remain available for audit but shall not be presented as current.

Control intensity shall be proportionate to consequence. A high-consequence financial model input, licensing requirement or safety-related engineering benchmark requires stronger independent review than an early market-research estimate.

## 23.6 Derived metrics and aggregation

A derived metric shall have a named definition, formula, inclusion and exclusion rules, denominator, rounding rule and interpretation. Aggregation shall preserve enough detail to reproduce the result and identify outliers or missing data. Composite scores shall not conceal materially different risk or evidence profiles behind a single number.

Weighted scores are permitted for structured comparison, but the weight source, scoring scale, treatment of missing values and sensitivity to weight changes shall be disclosed. Decision makers shall retain access to the underlying evidence and not rely only on the aggregate score.

# 24. Analytical Models and Model Governance

## 24.1 Purpose and definition

A model is a controlled representation used to calculate, estimate, rank, forecast, simulate or otherwise support a decision. Models may be spreadsheets, scripts, engineering calculations, scoring methods, statistical analyses or structured qualitative methods. The governance requirement follows the decision consequence, not the software used.

*Figure 12 - Model governance and assurance*

## 24.2 Model classes

| Model class | Purpose | Examples | Typical assurance focus |
| --- | --- | --- | --- |
| Arithmetic or calculation model | Apply defined equations to controlled inputs. | Fee build-up, staffing cost, energy calculation, working-capital requirement. | Formula, units, sign convention and implementation. |
| Financial model | Represent revenues, costs, cash flows, tax and funding. | Establishment plan, scenario cash flow, NPV and runway. | Accounting logic, timing, tax basis and scenario integrity. |
| Scoring or ranking model | Compare alternatives against defined criteria. | Country selection, sector attractiveness, partner ranking, bid/no-bid. | Weighting, scale, missing data and sensitivity. |
| Forecast model | Estimate future demand, workload or resources. | Opportunity pipeline, staffing plan, revenue forecast. | Historical basis, assumptions, uncertainty and back-testing. |
| Engineering model | Represent physical or technical performance. | HVAC load, plant staging, energy, capacity and compliance analysis. | Standards basis, boundary conditions, units and independent technical check. |
| Geospatial or network model | Analyse location, proximity, connectivity or relationships. | Client maps, project clusters, authority networks, district-cooling service areas. | Data completeness, coordinate basis and interpretation. |
| Decision method | Structure evidence and judgement without implying mathematical certainty. | Risk matrix, option assessment, readiness review. | Definitions, consistency, reviewer judgement and limitations. |

## 24.3 Model criticality tiers

| Tier | Decision consequence | Minimum controls |
| --- | --- | --- |
| M1 - Exploratory | Low-consequence research or working analysis. | Named author, source references, basic reasonableness check and version. |
| M2 - Controlled | Supports a controlled module, publication or management decision. | Model record, input/output lineage, peer verification, scenario check and approval. |
| M3 - Critical | Supports investment, legal, regulatory, major commercial or high-consequence engineering decisions. | Independent verification, formal validation, sensitivity and stress testing, approval authority and controlled release. |

A model may be elevated to a higher tier by the document owner, reviewer or decision authority. Downgrading requires recorded rationale and shall not be used to avoid appropriate assurance.

## 24.4 Model definition record

Before controlled use, each M2 or M3 model shall have a model definition record containing:

- Model identifier, title, version and owner.
- Intended decision use and prohibited uses.
- Scope, boundaries, time horizon and material exclusions.
- Inputs, sources, assumptions and dependencies.
- Equations, logic, algorithms or decision rules at a reproducible level.
- Outputs, units, precision and interpretation.
- Verification and validation method.
- Known limitations, uncertainty and required user competence.
- Approval, release, review and retirement status.

## 24.5 Verification and validation

Verification confirms that the model has been built correctly against its defined logic. Validation determines whether that logic is fit for the intended use. Both are required for M2 and M3 models, but the evidence may be proportionate.

Verification methods include formula review, unit checks, independent recalculation, code review, spreadsheet inspection, boundary testing and reconciliation to known cases. Validation methods include comparison with authoritative benchmarks, historical outcomes, alternative methods, supplier data, engineering standards, expert judgement and decision-maker acceptance of limitations.

## 24.6 Independence and review

For M3 models, the verifier shall be sufficiently independent from the original build to challenge logic and assumptions. Independence does not always require an external consultant, but self-check alone is insufficient. The reviewer shall have the technical, commercial or financial competence relevant to the model.

## 24.7 Model release and operation

Only an approved version may feed an approved publication or decision package. The released model shall be read-only or otherwise protected against uncontrolled change to the extent practical. Working copies shall be clearly distinguished from the approved baseline.

A model shall be revalidated when its purpose changes, material logic changes, a critical input definition changes, a significant error is identified, authoritative requirements change, or observed outcomes demonstrate that the model no longer performs adequately.

# 25. Validation and Quality Assurance Rules

## 25.1 Validation architecture

Validation is a staged control, not a single final check. Each stage addresses a different failure mode and may produce pass, conditional pass, fail or not-applicable status. A conditional pass requires an explicit limitation, owner and review trigger.

*Figure 13 - Validation pipeline and quality gates*

## 25.2 Validation layers

| Layer | Core question | Example controls |
| --- | --- | --- |
| Source validation | Is the evidence authentic, authoritative and permitted for use? | Publisher, edition, access date, rights, source hierarchy and corroboration. |
| Structural validation | Is the required information present and correctly formed? | Mandatory fields, identifier pattern, data type, duplicate and completeness checks. |
| Semantic validation | Does the information mean what the architecture says it means? | EOM class, relationship, role, unit, geography, status and controlled vocabulary checks. |
| Numeric validation | Are values plausible, internally consistent and reproducible? | Range, unit, totals, reconciliation, formula and outlier checks. |
| Temporal validation | Is the information current for the intended decision? | Effective date, expiry, observation period, supersession and review trigger. |
| Comparative validation | Are alternatives being compared on a like-for-like basis? | Scope, currency, tax, capacity, risk, time period and scenario basis. |
| Release validation | Has a competent person accepted the asset for the named use? | Reviewer, status, limitations, waiver, approval date and publication version. |

## 25.3 Severity and disposition

Validation findings shall be classified by consequence:

- Critical: could materially invalidate a decision, create legal or safety exposure, or misstate a controlled conclusion. Release is prohibited until resolved or formally rejected by the authorised decision owner.
- Major: materially reduces reliability or comparability. Release requires correction or a time-bound approved waiver.
- Minor: does not materially change the conclusion but should be corrected in the current or next issue.
- Observation: improvement opportunity or clarification with no current nonconformance.

A waiver shall identify the finding, reason, affected use, residual risk, owner, expiry and required follow-up. A waiver does not convert poor evidence into authoritative evidence.

## 25.4 Automated and manual checks

Automated checks are preferred for repeatable structural, range, duplicate, formula and reconciliation rules. Manual review remains necessary for context, applicability, source credibility, judgement and interpretation. Automation shall not remove the requirement for a named accountable reviewer.

## 25.5 Reconciliation and reasonableness

Where totals, subtotals or parallel sources exist, the controlled asset shall state the reconciliation method and tolerance. Differences outside tolerance require explanation. Reasonableness checks shall use an appropriate benchmark or independent method rather than intuition alone.

## 25.6 Missing, estimated and conflicting information

Missing values shall not be silently treated as zero. Estimated values shall be flagged and linked to their basis. Conflicting authoritative sources shall be retained with their effective dates and applicability, then resolved through a recorded judgement or escalation. The selected value shall not erase the existence of the conflict.

## 25.7 Publication acceptance

Before a publication is issued, the publication owner shall confirm that critical source assets, modules, datasets and models are in an acceptable state for the intended decision. This does not require every underlying research item to be perfect; it requires material limitations to be visible and the residual uncertainty to be acceptable to the named decision authority.

# 26. Dependency and Change-Impact Controls

## 26.1 Purpose

Project Falcon knowledge is intentionally reusable. Reuse creates efficiency but also creates propagation risk: a changed source, assumption, dataset or model can affect multiple modules, publications and decisions. Change-impact control ensures that the effect is identified before stale or inconsistent outputs remain in circulation.

*Figure 14 - Dependency and change-impact propagation*

## 26.2 Dependency types

| Dependency type | Meaning | Example |
| --- | --- | --- |
| Evidential | An assertion or module relies on a source or evidence item. | Licensing conclusion relies on authority regulation. |
| Quantitative | A metric or model uses a dataset, parameter or assumption. | Cash runway uses salary, rent and payment-period inputs. |
| Semantic | An asset relies on an ontology definition or controlled vocabulary. | Organisation role classification uses the EOM role register. |
| Compositional | A publication incorporates a module, register or view. | Country report incorporates sector and regulatory modules. |
| Decision | A recommendation or approval relies on a publication or model output. | Entry approval relies on comparative decision package. |
| Operational | A process, work package or review task relies on a controlled asset. | PWBS research task relies on source and validation requirements. |

## 26.3 Material change triggers

A change-impact review is required when:

- An authoritative source is replaced, withdrawn or materially amended.
- A dataset is refreshed and the change exceeds the defined tolerance.
- A key assumption or scenario input changes.
- A model formula, method, weight or boundary changes.
- An ontology definition or relationship rule changes.
- A validation finding identifies a material defect.
- A publication or decision passes its review date.
- Actual outcomes materially diverge from forecast or model expectations.

## 26.4 Impact classification

| Impact class | Description | Required response |
| --- | --- | --- |
| I0 - None | No affected controlled output. | Record assessment; no reissue. |
| I1 - Editorial | Wording or presentation changes without changing meaning or result. | Correct in next issue or controlled correction. |
| I2 - Local | One asset or publication is affected; conclusion remains materially unchanged. | Update, review and reissue affected item. |
| I3 - Cross-asset | Multiple modules, datasets, views or publications may change. | Trace dependencies, revalidate affected outputs and notify owners. |
| I4 - Decision material | Existing recommendation, approval, risk treatment or investment case may change. | Escalate to decision owner, suspend reliance where necessary and issue a revised decision package. |

## 26.5 Change-impact assessment record

The assessment shall identify the originating change, affected dependencies, impact class, required actions, owners, due dates, interim controls and final disposition. For I3 and I4 changes, the assessment shall include a before-and-after summary and identify whether prior decisions require confirmation, amendment or withdrawal.

## 26.6 Publication and notification rules

A changed underlying asset does not automatically require immediate republication of every dependent document. The owner shall consider materiality, current use and decision timing. However, a controlled publication shall not continue to present a conclusion known to be materially misleading. Interim notices may be used while a full reissue is prepared.

## 26.7 Supersession and audit trail

Superseded assets shall retain their identifier, version, status and relationship to the replacement. The audit trail shall allow a reviewer to reconstruct which sources, assumptions, datasets and model versions supported a decision at the time it was made.

# 27. Scenario, Assumption and Sensitivity Management

## 27.1 Purpose

Market entry and business establishment decisions necessarily involve future-oriented assumptions. The objective is not to eliminate uncertainty but to make it explicit, controlled and testable. Scenario analysis shall distinguish evidence from management choice and shall show which uncertainties can change the recommendation.

*Figure 15 - Scenario, assumption and sensitivity traceability*

## 27.2 Assumption record

Each material assumption shall include:

- Identifier, statement and category.
- Rationale and available supporting evidence.
- Owner and approving role.
- Base value or condition, range and unit.
- Country, sector, business model and time applicability.
- Confidence and uncertainty description.
- Scenario assignment and model dependencies.
- Sensitivity classification and review trigger.

## 27.3 Scenario design

A scenario is a coherent combination of assumptions, not an arbitrary collection of optimistic or pessimistic values. Project Falcon shall normally maintain:

| Scenario | Purpose | Typical characteristics |
| --- | --- | --- |
| Base | Most supportable planning case. | Evidence-weighted central assumptions and approved implementation sequence. |
| Downside | Test resilience to credible adverse conditions. | Slower awards, lower fees, delayed payment, higher mobilisation cost. |
| Upside | Understand capacity and funding implications of stronger performance. | Faster pipeline conversion, higher utilisation, improved margin. |
| Stress | Test survival or decision limits. | Severe delay, major bad debt, regulatory constraint or resource shortfall. |
| Alternative strategy | Compare a different operating choice. | Consultancy-first versus D&C, partner-led versus direct establishment. |

## 27.4 Sensitivity analysis

Sensitivity analysis shall identify inputs that materially affect the output or recommendation. The method may be one-at-a-time, multi-variable, threshold, break-even, probabilistic or scenario-based, depending on consequence and available data.

For critical decisions, the analysis shall identify at least:

- The variables with the greatest effect on cash, margin, timing, risk or ranking.
- The threshold at which the preferred option changes.
- Whether variables are independent or correlated.
- Which uncertainties can be reduced through further research or negotiation.
- Which residual uncertainties require contingency, staged commitment or governance control.

## 27.5 Assumption ownership and expiry

Every material assumption shall have an owner and review trigger. Assumptions expire when their applicability period ends, a better source becomes available, the scenario changes or actual performance provides replacement evidence. Expired assumptions shall not remain embedded in active models without explicit renewal.

## 27.6 Presentation to decision makers

Decision packages shall present the base recommendation together with the most decision-relevant downside, sensitivity and break-even information. Large volumes of scenario output shall not obscure the principal drivers. The narrative shall explain why the preferred course remains acceptable or what condition would cause it to change.

# 28. Issue 0.3 Implementation and Validation

## 28.1 Implementation sequence

Issue 0.3 shall be implemented through a limited set of architecture tasks before full-scale market intelligence production:

1. Register the initial quantitative asset types and priority datasets.
2. Assign model criticality to the initial financial, market, operational and engineering models.
3. Create model definition records for M2 and M3 models.
4. Configure the validation rule register and identify which checks can be automated.
5. Establish dependency records between priority sources, datasets, modules, publications and decisions.
6. Create the initial assumption and scenario register for the UAE/KSA comparative analysis.
7. Pilot the controls on one country decision package and one technical or commercial model.
8. Record lessons for the EDSM and PWBS without adding further foundation manuals.

## 28.2 Validation tests

The issue is considered implemented when the programme can demonstrate that:

- A published metric can be traced to its observations, units, transformations and owner.
- A model output can be reproduced from an approved model version and approved input set.
- A material assumption can be located, challenged, changed and propagated to dependent outputs.
- A validation failure prevents or conditions release according to severity.
- A changed source can be traced to affected modules, publications and decisions.
- A decision package presents comparable scenarios and identifies its material sensitivities.
- The EDSM and PWBS have clear requirements without premature software selection.

## 28.3 Issue 0.3 completion statement

Issue 0.3 completes the principal architecture controls for quantitative assets, models, validation, dependency and change impact. Remaining pre-baseline work is limited to implementation profiles, stewardship closure, final crosswalks and consolidation into Revision 0. Detailed physical schemas and operational workflows remain downstream.

# 29. Implementation Profiles and Conformance

## 29.1 Purpose

The EKAM defines a common architecture broad enough to support multiple countries, sectors, business models and decision types. Not every control applies at the same intensity to every asset. An implementation profile is a controlled selection and specialisation of EKAM requirements for a declared operating context and intended use.

Profiles prevent two opposite failures: applying the entire manual mechanically to low-consequence work, and omitting critical controls from high-consequence work. A profile shall therefore state which requirements are mandatory, conditional or optional, what evidence demonstrates conformance, and who may accept a limitation.

*Figure 16 - Knowledge implementation profile stack*

## 29.2 Profile types

| Profile type | Purpose | Typical scope | Relationship to other profiles |
| --- | --- | --- | --- |
| Core profile | Establishes the minimum control set for all governed knowledge assets. | Identity, classification, provenance, ownership, lifecycle, status and access. | Always applicable. |
| Country profile | Applies country-specific context and control requirements. | UAE or KSA authority, legal, market, geographic, currency and regulatory context. | Extends the core profile; does not replace it. |
| Sector profile | Applies sector-specific terminology, evidence, risks and competency questions. | Data centres, healthcare, airports, metro and rail, district cooling, commercial and infrastructure sectors. | Composes with a country profile where relevant. |
| Business-model profile | Applies controls related to the operating and delivery model. | Consultancy, construction supervision, design-and-construct, joint venture or partner-led delivery. | May change risk, commercial and assurance intensity. |
| Project profile | Applies requirements to a named pursuit or delivery project. | Client structure, contract form, design basis, programme, risk and deliverable controls. | References applicable country, sector and business-model profiles. |
| Decision profile | Defines the evidence package for a named decision class. | Country entry, partner selection, bid/no-bid, investment, technical option or operating decision. | Specifies required modules, models, validations and approvals. |

## 29.3 Profile definition record

Every controlled implementation profile shall include:

- Profile identifier, title, version, status and owner.
- Purpose, intended users and authorised decisions.
- Applicable jurisdiction, sector, business model, project or decision class.
- Parent profiles and any precedence rule.
- Mandatory, conditional and optional requirements.
- Required knowledge modules, datasets, models, publications and competency questions.
- Minimum source authority, validation, review and approval requirements.
- Access classification, permitted AI use and external-sharing restrictions.
- Conformance criteria, waiver authority, review date and supersession rule.

A profile shall not silently redefine canonical concepts. Where a profile requires a specialised definition, the relationship to the EOM concept shall be explicit.

## 29.4 Requirement applicability

| Applicability | Meaning | Treatment |
| --- | --- | --- |
| Mandatory | Required for all assets or uses within the profile. | Must be satisfied before controlled release unless a formally authorised exception exists. |
| Conditional | Required when a stated trigger or circumstance applies. | Trigger shall be tested and the result recorded. |
| Optional | Permitted but not required for conformance. | May be adopted where it improves utility or assurance. |
| Not applicable | Explicitly outside the profile scope. | Reason shall be stated where the base EKAM requirement would otherwise appear relevant. |
| Prohibited | Not permitted within the profile. | Use requires profile revision or higher authority; it cannot be waived locally. |

## 29.5 Conformance levels

Conformance is assessed against the declared profile and intended use. It shall not be inferred from the existence of a file, a completed template or a software status field.

| Level | Definition | Release consequence |
| --- | --- | --- |
| Full conformance | All applicable mandatory and conditional requirements are satisfied. | May be released for the authorised use. |
| Conditional conformance | Material requirements are satisfied and remaining gaps have approved actions, owners and dates that do not invalidate the intended use. | May be released with visible conditions and expiry. |
| Partial conformance | Significant requirements remain unmet, but the asset may support limited research or internal exploration. | Not authoritative; restricted to named uses. |
| Non-conforming | One or more critical requirements are unmet or evidence is materially unreliable. | Shall not support the declared controlled decision or publication. |
| Not assessed | Conformance has not been evaluated. | Treated as uncontrolled for the intended use. |

*Figure 17 - Profile conformance assessment*

## 29.6 Conformance assessment record

A conformance assessment shall identify the profile and version assessed, the asset or publication, intended use, requirement results, evidence references, gaps, waivers, residual risks, assessor, approver, assessment date and expiry or review trigger. The result shall be reproducible by another competent reviewer.

Profile conformance does not replace technical, legal, financial or professional judgement. It demonstrates that the declared architecture controls were applied to the intended use.

## 29.7 Profile inheritance and conflict

A specialised profile inherits requirements from its parent unless it explicitly adds, strengthens or declares a justified non-applicability. A lower-level profile shall not weaken a mandatory control imposed by the core profile or a governing country requirement without approval from the authority that owns the parent profile.

Where profiles conflict, the more authoritative requirement governs. Legal, regulatory, contractual and safety requirements take precedence over internal convenience. Conflicts shall be escalated rather than resolved by deleting the inconvenient requirement.

# 30. External Taxonomy Crosswalks and Mapping Control

## 30.1 Purpose

Project Falcon will encounter authority classifications, standards, client taxonomies, cost codes, sector classifications, supplier terminology and legacy structures that do not use the same concepts or boundaries. A controlled crosswalk records how an external concept relates to a Project Falcon canonical concept without pretending that the two are identical where they are not.

Crosswalks support search, import, reporting, comparison and migration. They do not transfer the authority of the external source to Project Falcon, and they do not permit an internal definition to override a legal, regulatory or contractual meaning.

*Figure 18 - Controlled crosswalk and mapping architecture*

## 30.2 Mapping classes

| Mapping class | Meaning | Permitted use |
| --- | --- | --- |
| Exact | Concepts are equivalent for the declared scope and version. | Automated translation may be permitted after validation. |
| Close | Concepts substantially overlap but retain a material difference. | Retrieval and assisted comparison; difference must remain visible. |
| Broader | External concept is broader than the Project Falcon concept. | Hierarchical navigation and controlled aggregation. |
| Narrower | External concept is narrower than the Project Falcon concept. | Detailed retrieval and controlled roll-up. |
| Related | Concepts are associated but not hierarchical or equivalent. | Search expansion and contextual navigation only. |
| Composite | One concept maps to a defined combination of other concepts. | Transformation only through an approved rule. |
| No match | No defensible mapping exists. | Retain as an external concept or create a governed ontology-change request. |
| Deprecated | Mapping is no longer current but retained for history or migration. | Audit and legacy interpretation only. |

## 30.3 Minimum crosswalk record

Each mapping shall record:

- Mapping identifier, owner, reviewer and status.
- External source, publisher, jurisdiction, version and effective date.
- External code, term and source definition.
- Project Falcon identifier, term and canonical definition.
- Mapping class, direction and confidence.
- Scope limitation, rationale and known semantic difference.
- Transformation rule where the mapping is composite or conditional.
- Review trigger, supersession link and affected assets or interfaces.
- Rights, licence or redistribution restriction where applicable.

## 30.4 Authority and precedence

A crosswalk is an interpretation aid. For compliance, contract or professional practice, the governing source shall be consulted directly. Where an external authority changes a classification or definition, the internal mapping shall be reviewed before continued automated or manual use.

The Project Falcon concept remains stable where possible. A source change shall normally update the mapping record rather than force an unnecessary change to the canonical concept. Where the external change reveals that the internal concept is wrong or incomplete, an EOM change request shall be initiated.

## 30.5 Crosswalk validation

Validation shall address:

- Correct source and version.
- Accurate capture of the external definition and code.
- Appropriate mapping class and direction.
- Absence of hidden many-to-one or one-to-many loss.
- Treatment of units, jurisdictions, exclusions and effective dates.
- Consistency with other mappings to the same canonical concept.
- Test cases representing normal, boundary and exception conditions.

Exact and composite mappings used in automated transformation require independent review proportionate to consequence. A high-confidence label shall not be assigned merely because the terms look similar.

## 30.6 Change and migration

A source-version change shall trigger an impact assessment covering imported records, queries, dashboards, reports, models and decisions that rely on the mapping. Migrations shall retain the old code, new code, transformation date, method and any records requiring manual review.

Crosswalk history shall remain auditable. Superseded mappings shall not be deleted where they are needed to interpret earlier publications or decisions.

# 31. Knowledge Stewardship and Decision Rights

## 31.1 Purpose

Knowledge stewardship makes ownership operational. It assigns responsibility for meaning, quality, authorised use, review, change and retirement. Stewardship is not limited to filing documents or maintaining metadata. It includes the authority to reject weak evidence, stop an invalid release, escalate conflict and require remediation.

*Figure 19 - Knowledge stewardship operating model*

## 31.2 Stewardship roles

| Role | Primary accountability | Typical decisions |
| --- | --- | --- |
| Knowledge governance forum | Enterprise consistency, material exceptions, cross-domain conflict and baseline approval. | Approve policy, accept material residual risk, resolve precedence and close releases. |
| EKAM owner | Integrity and controlled revision of the knowledge architecture. | Approve profile structure, stewardship rules and EKAM interpretation. |
| Domain steward | Meaning, boundaries, terminology, competency questions and quality within a knowledge domain. | Accept domain definitions, resolve semantic conflict and approve domain rules. |
| Asset owner | Business purpose, authorised use, lifecycle and value of a knowledge asset. | Approve use, review frequency, access and retirement. |
| Source or evidence steward | Source qualification, rights, provenance and refresh. | Accept source status, replace withdrawn evidence and disclose limitations. |
| Data or model steward | Structure, lineage, formula, validation, version and change control. | Approve technical release, remediation and recalculation. |
| Publication owner | Composition, audience, release, withdrawal and supersession of a publication or view. | Approve publication issue, distribution and correction. |
| Decision owner | Accountability for the business or technical decision supported. | Accept evidence sufficiency, uncertainty and residual risk. |
| Access owner | Information classification, permission and external disclosure. | Approve access, sharing, restriction and removal. |
| AI-use approver | Permitted AI processing for a defined asset class and use case. | Approve model class, data boundary, human review and output restrictions. |

One person may perform more than one role in a small team, but the accountabilities shall remain distinct. High-consequence models, publications and decisions should separate authoring from independent review.

## 31.3 Decision-right categories

Decision rights shall be classified as:

- **Propose:** create or recommend a new asset, mapping, profile, model or change.
- **Own:** remain accountable for purpose, value and lifecycle.
- **Steward:** maintain meaning, quality, lineage and controlled change.
- **Review:** independently assess correctness, fitness and compliance.
- **Approve:** authorise a controlled state or use.
- **Use:** apply the asset within an authorised purpose.
- **Publish:** release to a defined audience.
- **Withdraw:** stop use, revoke access or supersede an issue.
- **Escalate:** refer unresolved conflict or unacceptable risk to the governing authority.

Approval shall not be inferred from silence, access to a folder, participation in a meeting or authorship of the source material.

## 31.4 Stewardship assignment

Every controlled asset shall have an asset owner and an appropriate steward. Domain, source, data, model, publication and access stewardship shall be assigned where relevant. Assignments shall identify the role and the named person or organisational position responsible at the time.

Temporary assignment is permitted during mobilisation, but the expiry date and transfer plan shall be recorded. Unowned assets shall not be treated as authoritative merely because they were inherited from an earlier project or employee.

## 31.5 Operating cadence

| Cadence or trigger | Minimum stewardship activity |
| --- | --- |
| Continuous | Correct critical errors, access incidents, withdrawn sources and invalid releases. |
| Monthly during mobilisation | Review new assets, unresolved quality findings, profile gaps and priority dependencies. |
| Quarterly | Review high-value domains, source freshness, model performance, access, AI use and decision outcomes. |
| At decision gate | Confirm evidence package, conformance, model status, uncertainty and approval. |
| At publication issue | Confirm assembly, references, access, revision, supersession and distribution. |
| At country or sector change | Review affected profiles, mappings, modules, models and competency questions. |
| At Revision 0 or major baseline | Reconcile architecture, registers, residual actions and downstream interfaces. |

## 31.6 Conflict and escalation

Conflicts may concern definitions, ownership, source authority, model method, access, commercial sensitivity, legal interpretation or release timing. The initial resolver is the applicable steward. Cross-domain or high-consequence conflict shall be escalated to the knowledge governance forum and, where required, to legal, technical, commercial or executive authority.

An escalation record shall state the issue, affected assets, options considered, interim control, decision, authority, date and follow-up action. A publication shall not hide an unresolved conflict that could change the decision.

## 31.7 Stewardship performance

Stewardship effectiveness may be measured using a limited set of decision-relevant indicators, such as overdue reviews, unowned controlled assets, critical validation findings, unresolved mapping conflicts, unauthorised releases, stale high-consequence sources and time to correct a material error. Measures shall support improvement rather than create superficial scoring activity.

# 32. Operational Release, Access and Responsible AI Assurance

## 32.1 Purpose

Controlled knowledge becomes operational when it is released to users, systems, publications or decision processes. Release assurance confirms that the asset is fit for the declared use, appropriately protected and accompanied by the information needed to interpret it correctly.

## 32.2 Release classes

| Release class | Intended use | Minimum control |
| --- | --- | --- |
| Working | Authoring, investigation and collaboration. | Visible working status, owner and access boundary. |
| Qualified internal | Internal analysis with known limitations. | Provenance, quality disposition, intended use and review date. |
| Controlled internal | Authoritative internal decision or operational use. | Applicable profile conformance, approval, version and supersession control. |
| Restricted decision | High-sensitivity executive, commercial, legal or partner decision. | Named access, enhanced logging, explicit distribution and withdrawal authority. |
| External controlled | Issued to a client, authority, partner or supplier. | Publication approval, contractual or legal review where needed, exact issue record and external recipient basis. |
| Public | Approved for unrestricted release. | Executive or delegated communication approval and rights clearance. |

## 32.3 Release gate

Before controlled release, the publication owner shall confirm:

- Correct asset, profile, version and intended use.
- Applicable validation and conformance results.
- Current sources, assumptions, models and dependencies.
- Named owner, reviewer and approver.
- Access classification and permitted audience.
- Rights, licence, confidentiality and contractual restrictions.
- Human-readable limitations, uncertainty and expiry.
- Supersession, withdrawal and correction mechanism.
- AI-use status and any restriction on input, training, retrieval or generation.

A release gate may reference completed evidence rather than duplicate it. The gate shall not become a checklist detached from the underlying review.

## 32.4 Access architecture

Access shall follow least privilege and business need. Access rules may be applied by domain, asset class, country, project, client, commercial sensitivity, personal information, legal privilege, security classification or contractual obligation.

Access permission does not confer authority to modify, approve, publish or externally disclose an asset. Those rights shall be assigned separately where the platform permits. Shared links and exports shall preserve classification and expiry controls where practicable.

## 32.5 Responsible AI assurance

AI may support retrieval, classification, extraction, comparison, drafting and analysis, but it shall not become an unrecorded source of authority. For each controlled AI use case, the following shall be defined:

- Approved model or service class and hosting boundary.
- Permitted input classifications and prohibited data.
- Retrieval sources and grounding method.
- Human reviewer competence and decision accountability.
- Output status, citation and uncertainty requirements.
- Protection against prompt injection, data leakage and unauthorised tool action.
- Logging, reproducibility and incident response proportionate to risk.
- Restrictions on training, retention and secondary use by the service provider.

AI-generated statements shall be treated as unverified until supported by controlled evidence or independently checked. Fluent wording, a confidence score or apparent citation format does not establish correctness.

## 32.6 AI use classes

| Class | Example | Control position |
| --- | --- | --- |
| A0 - No AI processing | Legally privileged, prohibited or exceptionally sensitive material. | AI processing not permitted. |
| A1 - Assistive low risk | Formatting, summarising non-sensitive working text, controlled search. | Human review; no autonomous release. |
| A2 - Grounded analytical support | Evidence extraction, comparison and draft decision packages using approved sources. | Source grounding, traceability, validation and competent review required. |
| A3 - High-consequence support | Financial models, regulatory interpretation, engineering or bid decisions. | Independent verification, strict data boundary and decision-owner approval. |
| A4 - Autonomous action | System changes, external issue, approval or binding commitment. | Not authorised by the EKAM baseline unless separately governed and explicitly approved. |

## 32.7 Correction and withdrawal

A material error, source withdrawal, access breach or invalid assumption may require correction, reissue or immediate withdrawal. The publication owner shall assess consequence, stop further use where necessary, notify affected users, preserve the audit trail and issue a corrected or superseding version.

Corrections shall distinguish typographical changes from changes that affect interpretation or decision. A silent file replacement is not acceptable for a controlled publication.

# 33. Revision 0 Baseline Preparation and Closure

## 33.1 Purpose

Revision 0 will be the first consolidated EKAM baseline. It shall convert the cumulative development issues into one coherent manual without expanding the foundation architecture beyond the approved scope. Consolidation shall remove development repetition, reconcile terminology and place registers and appendices in a final controlled order.

*Figure 20 - Revision 0 baseline closure gates*

## 33.2 Consolidation principles

Revision 0 consolidation shall:

- Preserve the substantive controls accepted through Issues 0.1 to 0.4.
- Remove duplicate completion statements and issue-by-issue narrative from the normative body.
- Retain development history in the revision record or a dedicated appendix.
- Reconcile terminology with the EOM Revision 0 baseline.
- Confirm that all identifiers, roles, registers, figures and cross-references are unique and consistent.
- Distinguish normative requirements from examples, guidance and implementation notes.
- Keep physical schemas, software decisions and detailed procedures outside the EKAM.
- Compile the final Table of Contents, list of figures, list of tables and PDF navigation.
- Record unresolved actions with owner, due date, risk and closure authority.

## 33.3 Baseline closure gates

| Gate | Closure requirement | Evidence |
| --- | --- | --- |
| B1 - Content completeness | Required principles, architecture, profiles, registers and interfaces are present. | Completeness matrix and document review. |
| B2 - Internal consistency | Definitions, identifiers, roles, statuses, lifecycle and precedence rules are reconciled. | Terminology, numbering and cross-reference audit. |
| B3 - Implementability | The EDSM and PWBS can implement the architecture without inventing missing control intent. | Downstream interface review and pilot test cases. |
| B4 - Assurance | Validation, access, release, AI-use, correction and stewardship controls are accepted. | Assurance checklist, residual issues and approvals. |
| B5 - Approval | Named authority accepts Revision 0 and its residual actions. | Signed approval or controlled electronic approval record. |

A gate may remain open only where the issue is explicitly recorded and Revision 0 is issued as a draft for approval rather than as an approved baseline.

## 33.4 Cross-manual reconciliation

Revision 0 shall be checked against:

- The MDR for document identity, status, programme scope and controlled-asset rules.
- The EOM for classes, roles, relationships, terminology and identifier principles.
- The developing EDSM for required records, fields, relationships, validation and exchange needs.
- The developing PWBS for implementation activities, deliverables, gates and acceptance evidence.

Where a conflict exists, it shall be resolved through the authority assigned in the MDR rather than by independent local editing.

## 33.5 Residual-action register

A residual action is permitted only where it does not invalidate the baseline purpose. It shall include an identifier, description, source, consequence, interim control, owner, due date, closure evidence and closure authority. Critical unresolved issues shall prevent approved-baseline status.

Residual actions shall not be used to defer core definitions, decision rights or controls that downstream manuals require to proceed.

## 33.6 Revision 0 issue status

Unless all approval information is available at consolidation, the initial compiled document should be issued as **Draft Revision 0 - For Approval**. After approval, the controlled status may be updated to **Revision 0 - Approved Baseline** without changing substantive content, provided the approval record and issue metadata are updated through controlled document management.

## 33.7 Supersession and archive

Revision 0 will supersede Issues 0.1 to 0.4 for operational use. Development issues shall remain in Git history or the controlled archive. They shall not remain in active publication folders in a manner that could be mistaken for the current baseline.

# 34. Revision 0 Implementation and Validation

## 34.1 Implementation sequence

The following sequence shall prepare the EKAM for Revision 0:

1. Register the initial implementation profiles and identify the first UAE, KSA, sector and decision-profile pilots.
2. Test profile applicability and conformance against representative knowledge assets and publications.
3. Create priority crosswalks only where needed for current market, regulatory, sector or project work.
4. Assign interim stewards and decision rights for the foundation domains, assets, models and publications.
5. Apply release, access and AI-use controls to a small set of controlled knowledge products.
6. Complete the Revision 0 closure matrix and residual-action register.
7. Consolidate the cumulative issues into Draft Revision 0 for review and approval.

## 34.2 Validation tests

| Test | Expected result |
| --- | --- |
| Profile composition | A UAE data-centre market profile can inherit core and country controls without duplicating canonical definitions. |
| Conformance assessment | A representative publication can be rated full, conditional, partial or non-conforming with traceable evidence. |
| Crosswalk fidelity | External codes map to canonical concepts without hiding broader, narrower or close differences. |
| Stewardship accountability | Every controlled pilot asset has a named owner, steward, reviewer and release authority. |
| Release control | Working, internal controlled and external publications follow distinct release requirements. |
| AI-use assurance | An AI-assisted evidence extraction use case identifies permitted inputs, grounding, reviewer and output status. |
| Change propagation | A source-version or mapping change identifies affected datasets, models, modules and publications. |
| Baseline closure | Each Revision 0 gate has evidence, an authorised residual action or an open status that prevents approval. |

## 34.3 Issue 0.4 completion statement

Revision 0 consolidates the planned EKAM development content and establishes the first authoritative baseline. Further changes shall follow the approved change, assurance and release controls in this manual.

# Appendix A - Initial Knowledge Asset Register

| Code | Asset Class | Purpose | Typical Control | Domains |
| --- | --- | --- | --- | --- |
| KA-SRC | Source Record | Reference to an authoritative or supporting source | K1 | All domains |
| KA-EVI | Evidence Item | Specific evidence extracted or observed from a source | K1 | All domains |
| KA-AST | Knowledge Assertion | Discrete evidenced fact or claim | K1/K2 | All domains |
| KA-HYP | Working Hypothesis | Unverified proposition requiring validation | K0 | Research |
| KA-ASM | Assumption | Explicit condition adopted for analysis | K2 | Business, commercial, technical |
| KA-FND | Finding | Reviewed interpretation of assertions | K2 | All analytical domains |
| KA-REC | Recommendation | Proposed action supported by findings | K2/K3 | Strategy, business, technical |
| KA-DEC | Decision | Approved choice and rationale | K3 | Governance and delivery |
| KA-LLN | Lesson Learned | Validated reusable learning | K2/K3 | Engineering and operations |
| KA-EKM | Knowledge Module | Reusable governed knowledge unit | K2/K3 | All domains |
| KA-REG | Controlled Register | Structured collection of governed records | K2/K3 | All domains |
| KA-PUB | Controlled Publication | Issued manual, report, plan or briefing | K3 | All domains |
| KA-DAT | Dataset / Model | Controlled structured or quantitative asset | K2/K3 | Commercial, market, technical |
| KA-VIEW | Dashboard / View | Current presentation of governed records | K2/K3 | Decision support |

# Appendix B - Knowledge Domain Register

| Code | Domain | Scope | Provisional Steward |
| --- | --- | --- | --- |
| KD-GOV | Programme Governance | MDR, decisions, status, controlled assets | Programme Director |
| KD-MKT | Market Intelligence | Countries, sectors, clients, projects, competitors | Market Intelligence Lead |
| KD-BUS | Business Establishment | Legal, licensing, tax, labour, banking, insurance | Business Establishment Lead |
| KD-COM | Commercial and Financial | Costs, fees, salaries, capital, cash flow, benchmarks | Commercial / Finance Lead |
| KD-ENG | Engineering and Technical | Standards, systems, methods, products, lessons | Technical Director |
| KD-PRC | Procurement and Delivery | Tendering, contracts, delivery, commissioning | Delivery / Commercial Lead |
| KD-OPS | Operations and Corporate Capability | Quality, people, BD, digital and operations | Operations Lead |
| KD-AI | AI and Digital Enablement | Approved automation, retrieval and model use | AI / Digital Lead |

# Appendix C - Issue 0.1 Acceptance Checklist

| Acceptance Item | Evidence | Status |
| --- | --- | --- |
| Architecture layers defined | Sources through decision and AI use are explicitly represented. | Complete |
| EOM alignment | Entity, role, relationship, vocabulary and identity dependencies are explicit. | Complete |
| Asset taxonomy | Minimum knowledge asset classes and control levels are defined. | Complete |
| Lifecycle | Discovery through retirement stages and review triggers are defined. | Complete |
| Evidence model | Source, evidence, assertion, finding, recommendation and decision are distinguished. | Complete |
| Knowledge modules | Purpose, minimum content, granularity and publication use are defined. | Complete |
| Views and publications | Controlled views, snapshots and country/sector separation are defined. | Complete |
| Retrieval | Keyword, faceted, relationship, semantic, evidence and temporal patterns are covered. | Complete |
| Security and access | Classification and least-privilege principles are defined. | Complete |
| Quality and governance | Dimensions, roles, dispositions and initial metrics are defined. | Complete |
| EDSM interface | Physical schema requirements are stated without prescribing implementation. | Complete |
| PWBS interface | Execution requirements and priorities are stated. | Complete |

# Appendix D - Detailed Knowledge-Domain Profile Register

| Code | Domain | Scope | Core Assets | Minimum Quality Context | Review Trigger |
| --- | --- | --- | --- | --- | --- |
| KD-GOV | Programme Governance | Programme control, document status, architecture decisions, risks and approvals. | MDR; ADR; issue/change registers; governance brief. | Approval status, superseded assets, unresolved decisions, overdue reviews. | At gate or material scope/change event. |
| KD-MKT | Market Intelligence | Country, sector, client, project, competitor, partner and market signals. | Country/sector modules; organisation/project registers; pipeline views. | Current demand, addressable pipeline, controlling stakeholders, confidence and source date. | Monthly/quarterly and major announcement. |
| KD-BUS | Business Establishment | Legal entity, licensing, tax, labour, ownership, banking, insurance and professional practice. | Requirement register; pathway modules; legal/tax advice records. | Mandatory steps, dependencies, cost/time, uncertainty and jurisdiction. | On legal or authority change. |
| KD-COM | Commercial and Financial | Fees, costs, salaries, margin, capital, cash flow, benchmarks and commercial risk. | Assumption register; datasets; models; scenario outputs. | Currency/base date, source, range, scenario and sensitivity. | Quarterly or model assumption change. |
| KD-ENG | Engineering and Technical | Standards, authority rules, sector systems, methods, products and lessons. | Standards register; basis modules; compliance matrices; lessons. | Applicability, edition, hierarchy, deviations and professional review. | On standard/authority/project change. |
| KD-PRC | Procurement and Delivery | Tendering, contracting, payment, subcontracting, supervision, commissioning and delivery risk. | Procurement profiles; contract register; delivery modules; bid controls. | Route, obligations, payment, securities, programme and partner need. | Quarterly or tender/contract change. |
| KD-OPS | Operations and Corporate Capability | Organisation, people, quality, BD, digital, knowledge operations and mobilisation. | Capability matrix; operating model; resource plan; system register. | Role, competency, capacity, owner, cost and readiness. | Quarterly or mobilisation gate. |
| KD-AI | AI and Digital Enablement | Approved AI/digital use cases, tools, controls, evaluation and monitoring. | Use-case register; tool record; evaluation; access and incident records. | Purpose, data class, human review, limitations, owner and monitoring. | On model/tool/data/control change. |

# Appendix E - Initial Enterprise Knowledge Module Register

| Module ID | Title | Domain | Context | Primary Consumers | Status | Review |
| --- | --- | --- | --- | --- | --- | --- |
| EKM-GOV-BASE-001 | Programme Governance Baseline | KD-GOV | Global | All manuals and decision packages | Planned | Quarterly / trigger |
| EKM-CNT-UAE-001 | UAE Country Operating Context | KD-MKT/KD-BUS | UAE | UAE country report; comparative decision; business plan | Planned | Quarterly / trigger |
| EKM-CNT-KSA-001 | KSA Country Operating Context | KD-MKT/KD-BUS | KSA | KSA country report; comparative decision; business plan | Planned | Quarterly / trigger |
| EKM-MKT-DEM-001 | Market Demand and Pipeline Method | KD-MKT | Global method | Country reports; sector briefs; financial scenarios | Planned | Quarterly / trigger |
| EKM-SEC-DC-001 | Data Centre Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Data-centre brief; pipeline; capability plan | Planned | Quarterly / trigger |
| EKM-SEC-HC-001 | Healthcare Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Healthcare brief; pipeline; capability plan | Planned | Quarterly / trigger |
| EKM-SEC-AP-001 | Airport Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Airport brief; pipeline; capability plan | Planned | Quarterly / trigger |
| EKM-SEC-RLT-001 | Rail and Metro Sector Profile | KD-MKT/KD-ENG | Country-specific instances | Rail brief; pipeline; capability plan | Planned | Quarterly / trigger |
| EKM-SEC-DCL-001 | District Cooling Sector Profile | KD-MKT/KD-ENG | Country-specific instances | District cooling brief; pipeline; capability plan | Planned | Quarterly / trigger |
| EKM-REG-PATH-001 | Business Establishment Regulatory Pathway | KD-BUS | UAE or KSA | Country report; establishment plan; entry decision | Planned | Quarterly / trigger |
| EKM-COM-BM-001 | Business Model Economics | KD-COM | UAE/KSA scenarios | Business plan; business-model decision | Planned | Quarterly / trigger |
| EKM-ENG-STD-001 | Engineering Standards Basis | KD-ENG | Country/sector-specific | Sector briefs; proposals; compliance bases | Planned | Quarterly / trigger |
| EKM-PRC-DLV-001 | Procurement and Delivery Environment | KD-PRC | Country/sector-specific | Country/sector reports; bid decisions | Planned | Quarterly / trigger |
| EKM-OPS-CAP-001 | Operating Capability Model | KD-OPS | Business model-specific | Operating model; staffing plan; prequalification | Planned | Quarterly / trigger |
| EKM-RSK-ENTRY-001 | Market Entry Risk Register and Treatment | Cross-domain | UAE/KSA | All entry and business-model decisions | Planned | Quarterly / trigger |
| EKM-DEC-ENTRY-001 | Country and Business Model Decision Package | Cross-domain | Comparative | Executive approval and mobilisation | Planned | Quarterly / trigger |

# Appendix F - Controlled Publication and View Register

| Document / View | Title | Class | Mode | Key Inputs | Decision Use | Status |
| --- | --- | --- | --- | --- | --- | --- |
| PF-UAE-MKT-MIR-0001 | UAE Country Intelligence Report | PUB-MIR | Static issue | Country and sector modules; project/client registers; commercial and regulatory modules | Country-entry and business planning | Planned |
| PF-KSA-MKT-MIR-0001 | KSA Country Intelligence Report | PUB-MIR | Static issue | Country and sector modules; project/client registers; commercial and regulatory modules | Country-entry and business planning | Planned |
| PF-CMP-STR-INT-0001 | UAE/KSA Comparative Entry Decision Paper | PUB-DEC | Decision brief | UAE and KSA country packages; financial model; risk register | Country/business-model decision | Planned |
| PF-GLB-BUS-BPL-0001 | Project Falcon Establishment Business Plan | PUB-BPL | Static issue | Selected country modules; operating model; financial model; risk and roadmap | Investment and mobilisation approval | Planned |
| PF-UAE-SEC-DC-0001 | UAE Data Centre Sector Brief | PUB-SBR | Periodic static issue | UAE context; data-centre module; organisations/projects; standards | Sector priority and BD | Planned |
| PF-KSA-SEC-DC-0001 | KSA Data Centre Sector Brief | PUB-SBR | Periodic static issue | KSA context; data-centre module; organisations/projects; standards | Sector priority and BD | Planned |
| PF-GLB-MKT-VIEW-0001 | Priority Opportunity Pipeline | PUB-VIEW | Managed view | Project, organisation, source and relationship records | BD management | Planned |
| PF-GLB-MKT-VIEW-0002 | Priority Client and Stakeholder Map | PUB-VIEW | Managed view | Organisation, role, relationship and opportunity records | Account planning | Planned |
| PF-GLB-COM-VIEW-0001 | Business Model Scenario Dashboard | PUB-VIEW | Managed view | Assumptions, cost/revenue datasets and financial model outputs | Scenario review | Planned |
| PF-GLB-ENG-REG-0001 | Applicable Standards and Authority Register | PUB-REG | Managed register | Standards, authorities, applicability, edition and evidence | Technical compliance | Planned |

# Appendix G - Initial Competency Question Register

| ID | Question | Class | Primary Answer Asset | Freshness |
| --- | --- | --- | --- | --- |
| CQ-001 | Which of UAE and KSA provides the stronger initial entry case for the approved business objectives and risk appetite? | Strategic | Comparative decision paper | Quarterly / material change |
| CQ-002 | Which consultancy, supervision or D&C legal and licensing pathways are available in each target jurisdiction? | Regulatory | Country establishment modules | On regulatory change |
| CQ-003 | Which sectors have the strongest evidence-backed demand and accessible pipeline over the next 24-36 months? | Market | Sector briefs and pipeline view | Monthly / quarterly |
| CQ-004 | Which clients, authorities, developers and delivery partners control the priority opportunities? | Market | Organisation profiles and relationship register | Monthly |
| CQ-005 | What local ownership, localisation, professional registration and staffing obligations affect each business model? | Regulatory / Operations | Establishment and capability modules | On legal change |
| CQ-006 | What fee levels, margins, payment terms, working-capital exposure and cost bases are credible? | Commercial | Commercial benchmarks and financial model | Quarterly |
| CQ-007 | What minimum capital and cash runway are required under base, downside and growth scenarios? | Commercial | Establishment financial model | At scenario revision |
| CQ-008 | What standards, authority requirements and technical accreditations apply to each priority sector? | Technical | Engineering standards basis and compliance register | On requirement change |
| CQ-009 | What delivery and procurement models dominate the target opportunities, and where is a local partner required? | Delivery | Procurement environment modules | Quarterly |
| CQ-010 | What evidence demonstrates capability for data-centre and mission-critical work? | Technical / Operations | Capability matrix and project evidence | At prequalification |
| CQ-011 | Which named projects are credible, current, addressable and aligned with our capability and timing? | Market | Opportunity pipeline view | Monthly |
| CQ-012 | What are the principal strategic, legal, commercial, technical and delivery risks, and who owns treatment? | Cross-domain | Entry risk register | Monthly / decision gate |
| CQ-013 | How do the consultancy and D&C models compare on capital, risk, margin, control, speed and capability requirements? | Strategic / Commercial | Business model decision package | At business-plan revision |
| CQ-014 | What roles, competencies, systems and governance are required for the first 12, 24 and 36 months? | Operations | Operating capability and resource plan | Quarterly |
| CQ-015 | What material evidence, assumption or conclusion has changed since the last approved recommendation? | Change detection | Change impact report | At each review |

# Appendix H - Issue 0.2 Acceptance Checklist

| Acceptance Item | Evidence | Status |
| --- | --- | --- |
| Issue 0.1 retained | Foundation architecture, taxonomy, lifecycle, evidence and module standard remain incorporated. | Complete |
| Domain profiles | All approved top-level domains have purpose, scope, assets, stewards, questions and review triggers. | Complete |
| Country and sector overlays | Jurisdiction and sector context are defined without duplicating the entire architecture. | Complete |
| Module registration | Identifier pattern, minimum fields, design rules, portfolio and dependency controls are defined. | Complete |
| Publication architecture | Publication classes, metadata, view types, reuse and change rules are defined. | Complete |
| Competency questions | Record structure, question classes, answer requirements and initial set are defined. | Complete |
| Decision packages | Minimum structure, priority packages and revalidation triggers are defined. | Complete |
| EDSM interface | Required domain, module, publication, question and dependency records are explicit. | Complete |
| PWBS interface | Implementation sequence, ownership and pilot validation requirements are explicit. | Complete |
| Technology neutrality | No software, database or AI platform is embedded as an architectural requirement. | Complete |
| Proportionality | Modules require a clear consumer and control intensity remains consequence-based. | Complete |
| Revision 0 preparation | Remaining work is limited to models/datasets, validation, change impact and consolidation. | Complete |

# Appendix I - Quantitative Knowledge Asset Register

| Code | Asset class | Minimum required attributes | Typical owner | Default review trigger |
| --- | --- | --- | --- | --- |
| QKA-DS | Dataset | Identifier, scope, source, fields, units, dates, steward, quality and lineage. | Domain steward | Refresh cycle or source change. |
| QKA-MEA | Measure | Value, unit, observation date, source, context and confidence. | Asset owner | New observation or correction. |
| QKA-MET | Metric | Definition, formula, denominator, basis, owner and interpretation. | Model or publication owner | Formula, input or purpose change. |
| QKA-PAR | Parameter | Value, range, unit, rationale, scenario, owner and validity period. | Model owner | Assumption or authoritative basis change. |
| QKA-BEN | Benchmark | Peer set, sample, geography, period, normalisation and applicability. | Domain steward | New market evidence or annual review. |
| QKA-ASM | Assumption | Statement, evidence, value/range, owner, scenario, sensitivity and expiry. | Decision or model owner | Better evidence, expiry or scenario change. |
| QKA-SCN | Scenario | Purpose, coherent assumptions, approval, version and applicability. | Decision owner | Strategy or decision-gate change. |
| QKA-OUT | Model output | Model version, input set, run date, units, reviewer and release status. | Model owner | Model or material input change. |

# Appendix J - Initial Analytical Model Register

| Model ID | Title | Class | Initial tier | Principal decision use | Required assurance |
| --- | --- | --- | --- | --- | --- |
| MOD-CMP-ENTRY-001 | UAE/KSA Country Entry Comparison | Scoring / decision method | M3 | Country and entry pathway selection. | Independent criteria, weight and sensitivity review. |
| MOD-COM-FIN-001 | Establishment Financial and Cash-Runway Model | Financial | M3 | Capital approval and funding plan. | Independent formula, tax, timing, downside and stress validation. |
| MOD-COM-WC-001 | Working-Capital Exposure Model | Financial | M3 | Payment terms, funding and project selection. | Contract timing, retention, tax and bad-debt checks. |
| MOD-MKT-PIPE-001 | Opportunity Pipeline Forecast | Forecast | M2 | Revenue timing and resource demand. | Probability definitions, ageing, duplicate and outcome review. |
| MOD-SEC-RANK-001 | Sector Attractiveness Assessment | Scoring | M2 | Sector prioritisation. | Evidence sufficiency, weighting and threshold sensitivity. |
| MOD-OPS-CAP-001 | Workforce and Capability Plan | Forecast | M2 | Recruitment and mobilisation planning. | Productivity, role, timing and cost validation. |
| MOD-PRC-BID-001 | Bid / No-Bid Decision Method | Decision method | M2 | Opportunity pursuit approval. | Criteria consistency, override and outcome feedback. |
| MOD-ENG-CALC-001 | Engineering Calculation Template Set | Engineering | M2 or M3 by use | Technical options, capacity and compliance decisions. | Standards basis, units, independent technical check and limitations. |
| MOD-PAR-RANK-001 | Partner Evaluation and Due-Diligence Model | Scoring | M2 | Partner shortlisting and governance. | Evidence, conflict, weighting and minimum-gate review. |
| MOD-RSK-ENTRY-001 | Entry Risk Exposure and Treatment Model | Decision method | M3 | Risk appetite and approval. | Consequence, likelihood, controls, residual risk and owner review. |

# Appendix K - Validation Rule Register

| Rule ID | Layer | Rule | Severity default | Disposition |
| --- | --- | --- | --- | --- |
| VAL-SRC-001 | Source | Authority, title, edition or date and access location shall be recorded. | Major | Reject or time-bound waiver. |
| VAL-SRC-002 | Source | Material regulatory or market claims require authoritative or corroborated evidence. | Critical / Major | Resolve before controlled release. |
| VAL-STR-001 | Structure | Required identifier, owner, status and review date shall be populated. | Major | Correct before release. |
| VAL-STR-002 | Structure | Duplicate controlled identifiers are prohibited. | Critical | Stop processing and resolve identity. |
| VAL-SEM-001 | Semantic | EOM class, role and relationship combinations shall be valid. | Major | Correct classification or document exception. |
| VAL-SEM-002 | Semantic | Units, currency and time basis shall use controlled values. | Major | Normalise or condition use. |
| VAL-NUM-001 | Numeric | Totals and subtotals shall reconcile within stated tolerance. | Major | Investigate and document variance. |
| VAL-NUM-002 | Numeric | Range and plausibility checks shall flag outliers for review. | Major / Minor | Confirm, correct or retain with explanation. |
| VAL-TIM-001 | Temporal | Expired or superseded assets shall not appear as current. | Critical / Major | Replace, revalidate or clearly condition. |
| VAL-CMP-001 | Comparative | Alternatives shall use comparable scope, currency, tax and period. | Critical / Major | Rebase or disclose non-comparability. |
| VAL-MOD-001 | Model | M2/M3 outputs shall identify model and input-set versions. | Critical | Prohibit controlled publication. |
| VAL-MOD-002 | Model | M3 models require independent verification and documented validation. | Critical | Prohibit approval until complete. |
| VAL-REL-001 | Release | Critical findings shall be closed before approval. | Critical | Stop release. |
| VAL-REL-002 | Release | Waivers shall have owner, expiry, residual risk and affected use. | Major | Reject incomplete waiver. |

# Appendix L - Change-Impact Control Matrix

| Originating change | Likely dependencies | Minimum assessment | Typical impact class | Required notification |
| --- | --- | --- | --- | --- |
| Authority or legal requirement changes | Regulatory module, licensing pathway, business plan, bids. | Applicability, effective date and existing commitments. | I3-I4 | Document owner, legal/regulatory reviewer, decision owner. |
| Market dataset refresh | Pipeline, sector brief, forecast, staffing and revenue model. | Variance, trend, duplicate and conclusion sensitivity. | I2-I4 | Domain steward, model owner, publication owner. |
| Exchange or tax basis changes | Financial model, fee comparison, cash runway and decision paper. | Recalculate affected scenarios and thresholds. | I2-I4 | Commercial lead, finance reviewer, decision owner. |
| Model formula or weight changes | Metrics, rankings, publications and recommendations. | Before/after results, rationale and revalidation. | I3-I4 | Model owner, verifier and decision owner. |
| Ontology definition changes | Classified assets, queries, registers and publications. | Migration set, semantic impact and compatibility. | I2-I3 | Ontology steward, data steward and asset owners. |
| Key assumption changes | Scenarios, models, forecasts and recommendations. | Sensitivity, threshold and affected decisions. | I2-I4 | Assumption owner, model owner and decision owner. |
| Source error or withdrawal | Assertions, modules, metrics and controlled publications. | Evidence replacement and conclusion validity. | I2-I4 | Source steward, publication owner and users of affected decision. |
| Actual outcome diverges from forecast | Forecast model, assumptions, risk and operating plan. | Back-test, root cause and model recalibration. | I2-I4 | Model owner, operations lead and governance forum. |

# Appendix M - Initial Assumption and Scenario Register

| ID | Assumption / scenario | Category | Base case | Sensitivity / range | Owner | Review trigger |
| --- | --- | --- | --- | --- | --- | --- |
| ASM-MKT-001 | Addressable pipeline conversion rate | Market | To be evidence-calibrated | Downside and upside conversion bands | Market lead | Quarterly outcome review. |
| ASM-COM-001 | Average fee and margin by business model | Commercial | Country and sector benchmark | Fee pressure and delivery overrun cases | Commercial lead | New bids or benchmark refresh. |
| ASM-COM-002 | Client payment period and retention | Working capital | Contract-weighted basis | Delayed-payment and bad-debt stress | Finance lead | Contract terms or collection outcome. |
| ASM-OPS-001 | Recruitment and mobilisation lead time | Operations | Role and country-specific plan | Delayed visa, scarcity and attrition cases | Operations lead | Recruitment evidence or regulatory change. |
| ASM-OPS-002 | Productive utilisation ramp | Operations | Staged mobilisation curve | Slower ramp and accelerated pipeline | Operations lead | Monthly actuals after mobilisation. |
| ASM-REG-001 | Licensing and registration duration | Regulatory | Authority pathway evidence | Delay and additional-approval case | Regulatory lead | Authority response or rule change. |
| ASM-PAR-001 | Partner scope, fee share and risk allocation | Delivery | Negotiated or benchmark case | Alternative partner structures | Programme director | Partner term sheet or due diligence. |
| SCN-BASE-001 | Base establishment case | Scenario | Evidence-weighted central case | N/A | Programme director | Decision-gate review. |
| SCN-DOWN-001 | Downside establishment case | Scenario | Slower awards, lower fees, delayed cash | Defined adverse ranges | Programme director | Decision-gate review. |
| SCN-UP-001 | Upside growth case | Scenario | Faster conversion and utilisation | Resource and funding capacity test | Programme director | Decision-gate review. |
| SCN-STR-001 | Stress survival case | Scenario | Severe delay or loss event | Liquidity and governance thresholds | Programme director | Funding or risk-appetite review. |
| SCN-ALT-001 | Alternative business-model case | Scenario | Consultancy versus D&C pathway | Capital, margin, risk and control comparison | Programme director | Business-model decision. |

# Appendix N - Issue 0.3 Acceptance Checklist

| Acceptance item | Evidence | Status |
| --- | --- | --- |
| Issues 0.1 and 0.2 retained | Foundation architecture, domains, modules, publications, questions and decision packages remain incorporated. | Complete |
| Quantitative asset taxonomy | Dataset, measure, metric, parameter, benchmark, assumption, scenario and output classes are defined. | Complete |
| Metadata and normalisation | Lineage, units, currency, time, geography, quality and dependency requirements are explicit. | Complete |
| Model governance | Model classes, criticality tiers, definition records, verification, validation and release controls are defined. | Complete |
| Validation architecture | Source, structure, semantic, numeric, temporal, comparative and release layers are defined. | Complete |
| Finding disposition | Severity, waiver and release consequences are established. | Complete |
| Change impact | Dependency types, triggers, impact classes, assessment and notification rules are defined. | Complete |
| Scenario control | Assumption records, coherent scenarios, sensitivity and expiry rules are defined. | Complete |
| Initial registers | Quantitative asset, model, validation, impact and assumption registers are included. | Complete |
| EDSM boundary | Physical schemas, field types and automation remain downstream. | Complete |
| PWBS interface | Implementation sequence and pilot tests are explicit. | Complete |
| Revision 0 preparation | Remaining work is limited to implementation profiles, stewardship closure, crosswalks and consolidation. | Complete |

# Appendix O - Initial Implementation Profile Register

| Profile ID | Title | Parent profiles | Intended use | Owner | Initial status |
| --- | --- | --- | --- | --- | --- |
| PRF-CORE-001 | Core Controlled Knowledge Profile | None | Minimum controls for all governed knowledge assets. | EKAM owner | Defined |
| PRF-UAE-001 | UAE Country Knowledge Profile | PRF-CORE-001 | UAE market, authority, regulatory, commercial and project knowledge. | UAE country steward | Pilot |
| PRF-KSA-001 | KSA Country Knowledge Profile | PRF-CORE-001 | KSA market, authority, regulatory, commercial and project knowledge. | KSA country steward | Pilot |
| PRF-SEC-DC-001 | Data Centre Sector Profile | PRF-CORE-001 plus country profile | Mission-critical market, client, technical and delivery intelligence. | Data-centre sector steward | Pilot |
| PRF-SEC-HC-001 | Healthcare Sector Profile | PRF-CORE-001 plus country profile | Healthcare authority, facility, project and technical intelligence. | Healthcare sector steward | Planned |
| PRF-BUS-CNS-001 | Consultancy and Supervision Profile | PRF-CORE-001 plus country profile | Design consultancy and construction-supervision business model. | Business-model owner | Pilot |
| PRF-BUS-DCN-001 | Design-and-Construct Profile | PRF-CORE-001 plus country profile | Turnkey MEP design and construction business model. | Business-model owner | Planned |
| PRF-DEC-ENT-001 | Country Entry Decision Profile | Country and business-model profiles | UAE or KSA establishment recommendation. | Programme director | Pilot |
| PRF-DEC-PAR-001 | Partner Selection Decision Profile | Country, sector and business-model profiles | Due diligence and selection of delivery or commercial partners. | Programme director | Pilot |
| PRF-DEC-BID-001 | Bid / No-Bid Decision Profile | Project, country, sector and business-model profiles | Pursuit qualification and approval. | Commercial lead | Planned |

# Appendix P - Initial Crosswalk Register

| Mapping ID | External source class | Project Falcon target | Mapping class | Owner | Priority / status |
| --- | --- | --- | --- | --- | --- |
| XWK-GEO-001 | UAE emirate and authority geographic codes | Geographic Entity and Jurisdiction classes | Exact / broader | UAE country steward | High / planned |
| XWK-GEO-002 | KSA region and municipality codes | Geographic Entity and Jurisdiction classes | Exact / broader | KSA country steward | High / planned |
| XWK-SEC-001 | External sector classification | Project Falcon sector classes | Exact / close / broader | Sector stewards | High / pilot |
| XWK-ORG-001 | Client and stakeholder organisation types | Organisation and contextual role classes | Close / related | Market steward | High / pilot |
| XWK-PRJ-001 | Client project-stage taxonomy | Project Stage vocabulary | Exact / close / composite | Project intelligence steward | Medium / planned |
| XWK-COM-001 | Client or partner commercial work breakdown | Commercial and service-offering classes | Close / composite | Commercial steward | Medium / planned |
| XWK-ENG-001 | Technical system or asset classification | Engineering asset and system classes | Exact / broader / narrower | Engineering steward | Medium / planned |
| XWK-CST-001 | Cost-code or estimate structure | Quantitative asset and cost-category classes | Composite / close | Finance and cost steward | Medium / planned |
| XWK-DOC-001 | Legacy document categories | MDR controlled asset categories | Exact / close | MDR owner | Low / planned |
| XWK-STD-001 | Standard or authority terminology | Canonical concept or controlled external term | Close / related / no-match | Domain steward | As required |

# Appendix Q - Stewardship and Decision-Rights Matrix

| Activity | Governance forum | EKAM owner | Domain steward | Asset owner | Data / model steward | Publication owner | Decision owner | Access / AI approver |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Approve architecture policy | A | R | C | I | I | I | C | C |
| Define domain meaning | I | C | A/R | C | C | I | I | I |
| Register controlled asset | I | C | C | A/R | C | C | I | C |
| Qualify source and evidence | I | I | C | A | R | C | I | C |
| Approve model method | C | I | C | A | R | I | C | I |
| Verify and validate model | I | I | C | C | R | I | I | I |
| Approve publication issue | I | I | C | C | C | A/R | C | C |
| Approve decision use | I | I | C | C | C | C | A/R | I |
| Approve external sharing | I | I | I | C | I | R | C | A |
| Approve AI use case | C | C | C | C | C | C | I | A/R |
| Accept material waiver | A/R | C | C | C | C | C | C | C |
| Withdraw invalid asset or issue | C | C | C | A | R | A/R | C | C |
| Approve Revision 0 baseline | A/R | R | C | I | I | I | C | C |

**Legend:** A = accountable approval; R = responsible action; C = consulted; I = informed. The matrix defines role logic. Named assignments remain implementation records.

# Appendix R - Release and Assurance Gate Register

| Gate ID | Gate | Minimum evidence | Approver | Failure consequence |
| --- | --- | --- | --- | --- |
| RLS-01 | Identity and status | Identifier, title, version, owner and lifecycle state. | Publication owner | Remains working only. |
| RLS-02 | Profile applicability | Declared profile, applicability and conformance result. | EKAM or delegated profile owner | Release scope not authorised. |
| RLS-03 | Evidence and validation | Current sources, lineage, checks, findings and waivers. | Domain or model reviewer | No controlled decision use. |
| RLS-04 | Interpretation | Purpose, limits, assumptions, uncertainty and expiry. | Asset owner | Publication must be corrected. |
| RLS-05 | Access and rights | Classification, audience, rights, licence and external-sharing basis. | Access owner | Distribution prohibited. |
| RLS-06 | AI-use assurance | Use class, input boundary, grounding, reviewer and output status. | AI-use approver | AI processing or release prohibited. |
| RLS-07 | Approval and issue | Named approver, date, issue record and distribution. | Publication owner / decision owner | No authoritative status. |
| RLS-08 | Supersession and withdrawal | Prior issue, replacement, notification and archive path. | Publication owner | Conflicting active versions remain unresolved. |

# Appendix S - Revision 0 Closure Matrix

| Closure item | Required evidence | Current disposition at Issue 0.4 | Rev 0 action |
| --- | --- | --- | --- |
| Architecture completeness | Sections 1-34 and Appendices A-T. | Complete for development issue. | Consolidate without adding new architecture. |
| EOM alignment | Terminology, roles, relationships and identifiers reconciled with EOM Rev 0. | Substantially aligned. | Final terminology audit. |
| MDR alignment | Identity, status, numbering, governance and publication controls aligned with MDR Rev 0. | Substantially aligned. | Final document-control audit. |
| Profile model | Core, country, sector, business-model, project and decision profiles defined. | Complete. | Test representative profile compositions. |
| Crosswalk control | Mapping classes, records, validation and migration defined. | Complete. | Create only priority pilot mappings. |
| Stewardship | Roles, decision rights, cadence and escalation defined. | Complete. | Assign named interim stewards. |
| Release and access | Release classes, gate, access, correction and withdrawal defined. | Complete. | Apply to selected pilot publications. |
| Responsible AI | AI use classes, boundaries, grounding and human accountability defined. | Complete. | Confirm alignment with AI policy and implementation controls. |
| EDSM interface | Record and field requirements sufficiently explicit. | Ready for downstream elaboration. | Confirm no missing architecture intent. |
| PWBS interface | Implementation sequence, tests and closure evidence defined. | Ready for downstream elaboration. | Map work packages and gates. |
| Consolidation quality | Duplicate issue narrative, repeated completion statements and appendix ordering. | Development structure remains cumulative. | Reorganise in Rev 0. |
| Approval record | Named approvers and controlled approval. | Pending. | Issue Draft Rev 0 for approval. |

# Appendix T - Issue 0.4 Acceptance Checklist

| Acceptance item | Evidence | Status |
| --- | --- | --- |
| Issues 0.1 to 0.3 retained | Foundation, domains, modules, publications, quantitative assets, models and validation controls remain incorporated. | Complete |
| Implementation profiles | Profile types, definition record, applicability, inheritance and conflict rules are defined. | Complete |
| Conformance controls | Full, conditional, partial, non-conforming and not-assessed states are defined. | Complete |
| Crosswalk architecture | Mapping classes, minimum record, authority, validation and migration rules are defined. | Complete |
| Stewardship model | Roles, decision rights, assignments, cadence, conflict and performance controls are defined. | Complete |
| Release assurance | Release classes, gates, access, correction and withdrawal controls are defined. | Complete |
| Responsible AI | AI-use boundaries, assurance requirements and use classes are defined. | Complete |
| Baseline closure | Revision 0 principles, gates, reconciliation and residual-action controls are defined. | Complete |
| Initial registers | Profile, crosswalk, stewardship, release and closure registers are included. | Complete |
| EDSM boundary | Physical schemas, datatypes, platforms and automation remain downstream. | Complete |
| PWBS interface | Implementation sequence and pilot validation tests are explicit. | Complete |
| Revision 0 readiness | Planned EKAM development content is complete; the next step is consolidation. | Complete |
