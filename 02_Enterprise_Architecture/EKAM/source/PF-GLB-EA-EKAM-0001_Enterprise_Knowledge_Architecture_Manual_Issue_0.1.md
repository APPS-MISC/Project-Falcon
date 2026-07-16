**PROJECT FALCON**

**Enterprise Engineering Operating System (EEOS)**

# PF-GLB-EA-EKAM-0001

## Enterprise Knowledge Architecture Manual

**Issue 0.1 - Foundation Knowledge Architecture**

**Status:** Authored Issue - For Stakeholder Review

**Issue Date:** 16 July 2026

**Parent Documents:** PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0

---

PROJECT FALCON

Enterprise Engineering Operating System (EEOS)

| Volume | III - Enterprise Architecture Series |
| --- | --- |
| Status | Authored Issue - For Stakeholder Review |
| Classification | Internal Strategic |
| Issue Date | 16 July 2026 |
| Parent Documents | PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0 |

# Document Control

| Document Number | PF-GLB-EA-EKAM-0001 |
| --- | --- |
| Title | Enterprise Knowledge Architecture Manual |
| Issue | Issue 0.1 |
| Status | Authored Issue - For Stakeholder Review |
| Classification | Internal Strategic |
| Document Owner | Project Falcon Programme Director |
| Custodian | Enterprise Architecture / Knowledge Lead |
| Parent Documents | PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0 |
| Downstream Interfaces | PF-GLB-EA-EDSM-0001; PF-GLB-EA-PWBS-0001; UAE and KSA controlled libraries |

## Revision and Issue History

| Issue | Date | Description | Status |
| --- | --- | --- | --- |
| Issue 0.1 | 16 July 2026 | Initial authored issue defining the foundation knowledge architecture, asset taxonomy, lifecycle, evidence model, knowledge module pattern, controlled views, retrieval patterns, access controls and downstream interfaces. | For stakeholder review |

## Approval Matrix

| Role | Name | Action | Status |
| --- | --- | --- | --- |
| Prepared by | Project Falcon Authoring Team | Prepare and self-check | Complete |
| Enterprise architecture review | To be nominated | Review knowledge architecture and manual interfaces | Pending |
| Business review | To be nominated | Confirm practical relevance to UAE/KSA objectives | Pending |

## Document Purpose

This manual defines how Project Falcon knowledge is organised from authoritative evidence through to reusable enterprise knowledge, controlled publications, decision support and future AI-assisted use. It converts the shared language established by the Enterprise Ontology Manual into an operating knowledge architecture without defining physical data tables or detailed procedures.

# Table of Contents

This contents list is compiled for Issue 0.1. Page references are based on the issued PDF pagination.

| Section | Title | Page |
| --- | --- | --- |
| 1 | Executive Summary | 00 |
| 2 | Purpose, Scope and Boundaries | 00 |
| 3 | Governing Knowledge Architecture Principles | 00 |
| 4 | Foundation Manual Interfaces | 00 |
| 5 | Enterprise Knowledge Architecture Model | 00 |
| 6 | Knowledge Asset Taxonomy | 00 |
| 7 | Knowledge Domains and Ownership | 00 |
| 8 | Controlled Knowledge Lifecycle | 00 |
| 9 | Evidence, Provenance and Assertion Architecture | 00 |
| 10 | Enterprise Knowledge Module Standard | 00 |
| 11 | Knowledge Views and Publications | 00 |
| 12 | Search, Retrieval and Access Patterns | 00 |
| 13 | Security, Classification and Access | 00 |
| 14 | Knowledge Quality and Governance | 00 |
| 15 | Downstream Manual Interfaces | 00 |
| 16 | Issue 0.1 Implementation Priorities | 00 |
| Appendix A | Initial Knowledge Asset Register | 00 |
| Appendix B | Knowledge Domain Register | 00 |
| Appendix C | Issue 0.1 Acceptance Checklist | 00 |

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
# 16. Issue 0.1 Implementation Priorities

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

## 16.2 Issue completion statement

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
