**PROJECT FALCON**

**Enterprise Engineering Operating System (EEOS)**

# PF-GLB-EA-EKAM-0001

## Enterprise Knowledge Architecture Manual

**Issue 0.2 - Domain Profiles, Modules, Publications and Competency Questions**

**Status:** Authored Issue - For Stakeholder Review

**Issue Date:** 16 July 2026

**Parent Documents:** PF-GLB-GOV-MDR-0001 Rev 0; PF-GLB-EA-EOM-0001 Rev 0

---

# Document Control

| Document Number | PF-GLB-EA-EKAM-0001 |
| --- | --- |
| Title | Enterprise Knowledge Architecture Manual |
| Issue | Issue 0.2 |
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
| Issue 0.2 | 16 July 2026 | Cumulative issue adding detailed knowledge-domain profiles, module catalogue and registration rules, publication and view architecture, competency-question design, cross-domain decision packages and implementation validation. | For stakeholder review |

## Approval Matrix

| Role | Name | Action | Status |
| --- | --- | --- | --- |
| Prepared by | Project Falcon Authoring Team | Prepare and self-check | Complete |
| Enterprise architecture review | To be nominated | Review knowledge architecture and manual interfaces | Pending |
| Business review | To be nominated | Confirm practical relevance to UAE/KSA objectives | Pending |

## Document Purpose

This manual defines how Project Falcon knowledge is organised from authoritative evidence through to reusable enterprise knowledge, controlled publications, decision support and future AI-assisted use. It converts the shared language established by the Enterprise Ontology Manual into an operating knowledge architecture without defining physical data tables or detailed procedures.

# Table of Contents

This contents list is compiled for Issue 0.2. Page references are based on the issued PDF pagination.

| Section | Title | Page |
| --- | --- | --- |
| 1 | Executive Summary | 4 |
| 2 | Purpose, Scope and Boundaries | 7 |
| 3 | Governing Knowledge Architecture Principles | 8 |
| 4 | Foundation Manual Interfaces | 9 |
| 5 | Enterprise Knowledge Architecture Model | 10 |
| 6 | Knowledge Asset Taxonomy | 11 |
| 7 | Knowledge Domains and Ownership | 12 |
| 8 | Controlled Knowledge Lifecycle | 13 |
| 9 | Evidence, Provenance and Assertion Architecture | 14 |
| 10 | Enterprise Knowledge Module Standard | 16 |
| 11 | Knowledge Views and Publications | 17 |
| 12 | Search, Retrieval and Access Patterns | 18 |
| 13 | Security, Classification and Access | 19 |
| 14 | Knowledge Quality and Governance | 20 |
| 15 | Downstream Manual Interfaces | 21 |
| 16 | Foundation Implementation Priorities | 22 |
| 17 | Detailed Knowledge-Domain Profiles | 23 |
| 18 | Enterprise Knowledge Module Catalogue and Registration | 25 |
| 19 | Controlled Publication and View Architecture | 27 |
| 20 | Competency Questions and Retrieval Design | 29 |
| 21 | Cross-Domain Decision Packages | 31 |
| 22 | Issue 0.2 Implementation and Validation | 33 |
| Appendix A | Initial Knowledge Asset Register | 34 |
| Appendix B | Knowledge Domain Register | 35 |
| Appendix C | Issue 0.1 Acceptance Checklist | 36 |
| Appendix D | Detailed Knowledge-Domain Profile Register | 37 |
| Appendix E | Initial Enterprise Knowledge Module Register | 38 |
| Appendix F | Controlled Publication and View Register | 39 |
| Appendix G | Initial Competency Question Register | 40 |
| Appendix H | Issue 0.2 Acceptance Checklist | 41 |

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
