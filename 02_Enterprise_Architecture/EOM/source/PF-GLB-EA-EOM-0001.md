---
asset_id: PF-GLB-EA-EOM-0001
asset_class: controlled_manual
title: Enterprise Ontology Manual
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
downstream_assets:
- PF-GLB-EA-EKAM-0001
- PF-GLB-EA-EDSM-0001
- PF-GLB-EA-PWBS-0001
supersedes:
- Issues 0.1-0.4
keywords:
- ontology
- entities
- relationships
- PFID
schema_version: PF-META-1.0
approval_reference: Gate F0
confidence: null
file_paths:
  markdown: 02_Enterprise_Architecture/EOM/source/PF-GLB-EA-EOM-0001.md
  docx: 13_Publications/DOCX/PF-GLB-EA-EOM-0001_Enterprise_Ontology_Manual_Rev0.docx
  pdf: 13_Publications/PDF/PF-GLB-EA-EOM-0001_Enterprise_Ontology_Manual_Rev0.pdf
  xlsx: null
  csv: null
  figures: null
  sidecar: 11_Data/Asset_Catalogue/sidecars/PF-GLB-EA-EOM-0001.yaml
---

**PROJECT FALCON**

**Enterprise Engineering Operating System (EEOS)**

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>PF-GLB-EA-EOM-0001<br />
Enterprise Ontology Manual<br />
Revision 0 - Controlled Baseline</strong></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

| **Volume**          | II - Enterprise Architecture Series     |
|---------------------|-----------------------------------------|
| **Status**          | Baseline Issue - Issued for Approval |
| **Classification**  | Internal Strategic                      |
| **Issue Date**      | 16 July 2026                            |
| **Parent Document** | PF-GLB-GOV-MDR-0001 Rev 0               |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Issue Scope<br />
Issue 0.4 retains the cumulative ontology developed through Issues 0.1 to 0.3 and adds implementation profiles, controlled external mappings, query and derived-assertion rules, stewardship responsibilities and baseline-closure controls. It confirms how the ontology may be applied consistently to UAE and KSA market intelligence without prescribing physical database schemas, application architecture or detailed operating procedures.</strong></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# Document Control

| **Document Number**       | PF-GLB-EA-EOM-0001                                                            |
|---------------------------|-------------------------------------------------------------------------------|
| **Title**                 | Enterprise Ontology Manual                                                    |
| **Revision**              | Rev 0                                                                         |
| **Status**                | Baseline Issue - Issued for Approval                                         |
| **Classification**        | Internal Strategic                                                            |
| **Document Owner**        | Project Falcon Programme Director                                             |
| **Custodian**             | Enterprise Architecture / Knowledge Lead                                      |
| **Parent Document**       | PF-GLB-GOV-MDR-0001 Rev 0                                                     |
| **Dependencies**          | Approved Project Falcon architecture decisions and MDR controlled terminology |
| **Downstream Interfaces** | PF-GLB-EA-EKAM-0001; PF-GLB-EA-EDSM-0001; PF-GLB-EA-PWBS-0001                 |

## Revision and Issue History

| **Issue** | **Date**     | **Description**                                                                                                                                                                                                                            | **Status**             |
|-----------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Issue 0.1 | 15 July 2026 | Initial authored issue defining the foundation ontology, core entity taxonomy, role model, relationship taxonomy, identifier principles and controlled vocabulary.                                                                         | For stakeholder review |
| Issue 0.2 | 15 July 2026 | Cumulative issue adding enterprise domain profiles, UAE and KSA jurisdiction extensions, target-sector ontologies, contextual role catalogue, relationship constraints and competency questions.                                           | For stakeholder review |
| Issue 0.3 | 15 July 2026 | Cumulative issue adding detailed class and relationship definition standards, ontology-level property rules, validation controls, change and migration governance, detailed registers and Revision 0 readiness assessment.                 | For stakeholder review |
| Issue 0.4 | 16 July 2026 | Cumulative issue adding implementation profiles, external mapping and crosswalk controls, query and derived-assertion rules, stewardship responsibilities, detailed implementation registers and Revision 0 baseline-closure requirements. | For stakeholder review |
| Rev 0 | 16 July 2026 | Consolidated controlled baseline integrating Issues 0.1 to 0.4, resolving transitional wording, confirming ontology interfaces and establishing the authoritative semantic reference for UAE/KSA implementation and downstream architecture development. | Issued for approval |

## Approval Matrix

| **Role**                       | **Name**                      | **Action**                                          | **Status** |
|--------------------------------|-------------------------------|-----------------------------------------------------|------------|
| Prepared by                    | Project Falcon Authoring Team | Prepare and self-check                              | Complete   |
| Enterprise architecture review | To be nominated               | Review ontology structure and downstream interfaces | Pending    |
| Business review                | To be nominated               | Confirm practical relevance to UAE/KSA objectives   | Pending    |

## Document Purpose

This manual establishes the authoritative language and conceptual model used to represent the people, organisations, projects, assets, regulations, commercial events, technical systems and knowledge required by Project Falcon. It prevents the same organisation or project from being modelled inconsistently across country reports, databases, financial models and future AI-assisted applications.

# Table of Contents

*This contents list is compiled for Revision 0. Page references are based on the controlled PDF pagination.*

**1. Executive Summary** 9

> 1.1 Purpose and business relevance 9
>
> 1.2 Foundation ontology outcomes 9
>
> 1.3 Foundation manual sequence 9
>
> 1.4 Country, sector and role extensions 9
>
> 1.5 Detailed registers, validation and change controls 10
>
> 1.6 Implementation profiles and baseline controls 10

**2. Purpose, Scope and Boundaries** 11

> 2.1 Purpose 11
>
> 2.2 Objectives 11
>
> 2.3 In-scope ontology components 11
>
> 2.4 Exclusions 11
>
> 2.5 Interfaces with other Project Falcon manuals 11
>
> 2.6 Ontology extension levels 11

**3. Governing Ontology Principles** 13

> 3.1 Business-first and minimum sufficient structure 13
>
> 3.2 One persistent identity, multiple contextual roles 13
>
> 3.3 Explicit relationships and evidence 13
>
> 3.4 Controlled terminology and aliases 13
>
> 3.5 Temporal and jurisdictional context 13
>
> 3.6 Human accountability and maintainability 13

**4. Foundation Ontology Model** 14

> 4.1 Core components 14
>
> 4.2 Concepts, instances and assertions 14
>
> 4.3 Knowledge assertion pattern 14
>
> 4.4 Status and lifecycle 14
>
> 4.5 Domain extensions 14

**5. Core Entity Taxonomy** 15

> 5.1 Geographic and jurisdictional entities 15
>
> 5.2 Organisations and organisational units 15
>
> 5.3 People, positions and teams 15
>
> 5.4 Programmes, projects, packages and assets 15
>
> 5.5 Sectors, services and capabilities 15
>
> 5.6 Regulatory, standard and document entities 16
>
> 5.7 Commercial and procurement entities 16
>
> 5.8 Technical systems and equipment 16
>
> 5.9 Knowledge, evidence and decision entities 16
>
> 5.10 Events and milestones 16

**6. Entity and Role Rules** 18

> 6.1 Roles are contextual 18
>
> 6.2 Multiple concurrent roles 18
>
> 6.3 Time-bound and jurisdiction-bound roles 18
>
> 6.4 Role hierarchy and specialisation 18
>
> 6.5 Common modelling errors 19

**7. Relationship Taxonomy** 19

> 7.1 Relationship design rules 19
>
> 7.2 Geographic and jurisdictional relationships 19
>
> 7.3 Ownership, control and funding 19
>
> 7.4 Project delivery and procurement 19
>
> 7.5 Regulatory and compliance 19
>
> 7.6 Supply chain and technical relationships 20
>
> 7.7 Commercial and knowledge relationships 20
>
> 7.8 Temporal validity and relationship confidence 20

**8. Persistent Identifiers and Naming** 21

> 8.1 Persistent Falcon Identifier 21
>
> 8.2 PFID structure 21
>
> 8.3 Document numbers versus object identifiers 21
>
> 8.4 Names, aliases and multilingual records 21
>
> 8.5 Duplicate, merger and succession handling 21

**9. Controlled Vocabulary and Classification** 22

> 9.1 Controlled term requirements 22
>
> 9.2 Status vocabularies 22
>
> 9.3 Country, sector and project-stage vocabularies 22
>
> 9.4 Evidence and confidence vocabularies 22
>
> 9.5 Vocabulary change control 22

**10. Initial Foundation Class Register** 23

> 10.1 Geographic and jurisdiction classes 23
>
> 10.2 Organisation and person classes 23
>
> 10.3 Project and asset classes 23
>
> 10.4 Business, commercial and procurement classes 24
>
> 10.5 Technical and engineering classes 24
>
> 10.6 Knowledge, evidence and governance classes 25

**11. Governance, Validation and Extension** 26

> 11.1 Ownership and decision rights 26
>
> 11.2 Ontology quality tests 26
>
> 11.3 New class and relationship approval 26
>
> 11.4 Country and sector extensions 26
>
> 11.5 Review triggers and supersession 26
>
> 11.6 Anti-patterns 27

**12. Downstream Manual Interfaces** 27

> 12.1 Interface with EKAM 27
>
> 12.2 Interface with EDSM 27
>
> 12.3 Interface with PWBS 27
>
> 12.4 Issue 0.1 completion statement 27

**13. Enterprise Domain Profiles** 28

> 13.1 Purpose and profile rules 28
>
> 13.2 Geography and jurisdiction profile 28
>
> 13.3 Organisation and people profile 28
>
> 13.4 Programme, project and asset profile 29
>
> 13.5 Market, business and commercial profile 29
>
> 13.6 Regulation, standards and approvals profile 29
>
> 13.7 Engineering systems, equipment and products profile 30
>
> 13.8 Knowledge, evidence and governance profile 30

**14. UAE and KSA Country Extensions** 31

> 14.1 Country extension design rules 31
>
> 14.2 UAE geographic and jurisdiction classes 31
>
> 14.3 UAE organisation, licensing and authority classes 31
>
> 14.4 KSA geographic and jurisdiction classes 32
>
> 14.5 KSA organisation, licensing and authority classes 32
>
> 14.6 Cross-country normalisation rules 32
>
> 14.7 Country extension implementation priorities 32

**15. Target-Sector Ontology Extensions** 33

> 15.1 Sector extension design rules 33
>
> 15.2 Data centres and mission-critical facilities 33
>
> 15.3 Healthcare 33
>
> 15.4 Airports 34
>
> 15.5 Metro and rail 34
>
> 15.6 District cooling and central energy plants 34
>
> 15.7 Commercial, mixed-use and hospitality 34
>
> 15.8 Infrastructure, industrial and government facilities 35

**16. Contextual Role Catalogue** 36

> 16.1 Role categories and assignment pattern 36
>
> 16.2 Corporate, ownership and investment roles 36
>
> 16.3 Client, developer, operator and user roles 36
>
> 16.4 Design, advisory and assurance roles 37
>
> 16.5 Construction and delivery roles 37
>
> 16.6 Regulatory and authority roles 37
>
> 16.7 Supply-chain and service roles 37
>
> 16.8 Commercial and procurement roles 38
>
> 16.9 Role assignment minimum information 38

**17. Relationship Constraints and Qualifiers** 39

> 17.1 Relationship instance requirements 39
>
> 17.2 Direction and inverse relationships 39
>
> 17.3 Domain and range constraints 39
>
> 17.4 Cardinality guidance 39
>
> 17.5 Relationship qualifiers 39
>
> 17.6 Temporal validity and succession 39
>
> 17.7 Evidence and confidence 40
>
> 17.8 Invalid relationship patterns 40

**18. Competency Questions and Practical Use Cases** 41

> 18.1 Purpose 41
>
> 18.2 Market-entry and country questions 41
>
> 18.3 Client, ownership and relationship questions 41
>
> 18.4 Project pipeline and procurement questions 41
>
> 18.5 Regulatory and standards questions 41
>
> 18.6 Commercial and business-model questions 42
>
> 18.7 Technical and sector questions 42
>
> 18.8 Ontology sufficiency tests 42
>
> 18.9 Issue 0.2 completion statement 42

**19. Controlled Class Definition Standard** 43

> 19.1 Purpose and scope 43
>
> 19.2 Class definition record 43
>
> 19.3 Parent-child and specialisation rules 43
>
> 19.4 Class naming and code rules 44
>
> 19.5 Definition quality tests 44
>
> 19.6 Class lifecycle and retirement 44
>
> 19.7 Class-definition minimum acceptance criteria 44

**20. Controlled Relationship Definition Standard** 45

> 20.1 Purpose 45
>
> 20.2 Relationship definition record 45
>
> 20.3 Direction, inverse and symmetry 45
>
> 20.4 Domain, range and role constraints 46
>
> 20.5 Cardinality and uniqueness 46
>
> 20.6 Qualifiers, time and evidence 46
>
> 20.7 Asserted and derived relationships 46
>
> 20.8 Relationship retirement and reinterpretation 46

**21. Properties, Classifications and Measurement Concepts** 47

> 21.1 Boundary with the EDSM 47
>
> 21.2 Intrinsic and contextual properties 47
>
> 21.3 Identity, names and external identifiers 47
>
> 21.4 Status and classification concepts 47
>
> 21.5 Dates, periods and temporal precision 47
>
> 21.6 Quantities, units and currencies 47
>
> 21.7 Provenance, confidence and verification 47
>
> 21.8 Unknown, unavailable, estimated and not applicable 48
>
> 21.9 Multilingual terminology and transliteration 48

**22. Ontology Validation and Quality Assurance** 49

> 22.1 Quality objectives 49
>
> 22.2 Structural validation 49
>
> 22.3 Semantic validation 49
>
> 22.4 Contextual, temporal and jurisdictional validation 49
>
> 22.5 Evidence and provenance validation 49
>
> 22.6 Duplicate and identity resolution 50
>
> 22.7 Competency-question validation 50
>
> 22.8 Severity, disposition and waiver 50
>
> 22.9 Validation record 50

**23. Change, Versioning, Deprecation and Migration** 51

> 23.1 Change categories 51
>
> 23.2 Change lifecycle 51
>
> 23.3 Backward compatibility 51
>
> 23.4 Migration planning 51
>
> 23.5 Deprecation and supersession 52
>
> 23.6 Emergency change 52
>
> 23.7 Version and release identification 52
>
> 23.8 Change record minimum information 52

**24. Revision 0 Preparation and Implementation Priorities** 53

> 24.1 Issue 0.3 outcomes 53
>
> 24.2 Minimum viable ontology for implementation 53
>
> 24.3 Deliberately deferred detail 53
>
> 24.4 Revision 0 readiness gates 54
>
> 24.5 Implementation sequence after Revision 0 54
>
> 24.6 Issue 0.3 completion statement 54

**25. Ontology Implementation Profiles** 55

> 25.1 Purpose 55
>
> 25.2 Profile conformance principle 55
>
> 25.3 Core identity profile 55
>
> 25.4 Country intelligence profile 56
>
> 25.5 Sector intelligence profile 56
>
> 25.6 Business planning profile 56
>
> 25.7 Minimum conformance levels 56
>
> 25.8 Profile selection and extension 56

**26. External Mapping and Crosswalk Rules** 57

> 26.1 Purpose 57
>
> 26.2 Mapping types 57
>
> 26.3 Minimum crosswalk record 57
>
> 26.4 Priority mapping domains 58
>
> 26.5 Mapping governance 58
>
> 26.6 Prohibited practices 58

**27. Query and Derived-Assertion Rules** 59

> 27.1 Purpose 59
>
> 27.2 Direct and derived assertions 59
>
> 27.3 Approved derivation rule 59
>
> 27.4 Evidence inheritance 59
>
> 27.5 Query patterns 60
>
> 27.6 Query-result controls 60
>
> 27.7 Derived-assertion retirement 60

**28. Ontology Stewardship and Operational Accountability** 61

> 28.1 Purpose 61
>
> 28.2 Stewardship roles 61
>
> 28.3 Responsibility matrix 61
>
> 28.4 Release cadence and backlog 62
>
> 28.5 Quality measures 62
>
> 28.6 Escalation triggers 62

**29. Revision 0 Baseline Closure** 63

> 29.1 Revision 0 outcomes 63
>
> 29.2 Controlled baseline package 63
>
> 29.3 Closure criteria 63
>
> 29.4 Accepted deferred scope 64
>
> 29.5 Transition after baseline 64
>
> 29.6 Revision 0 baseline statement 64

**Appendix A - Abbreviations** 65

**Appendix B - Initial Relationship Register** 66

**Appendix C - Worked Ontology Examples** 67

> Example 1 - Multi-role data-centre organisation 67
>
> Example 2 - Consultant appointment 67
>
> Example 3 - Regulatory requirement 67
>
> Example 4 - Market-intelligence finding 67

**Appendix D - Detailed Role Register** 68

**Appendix E - Country Extension Class Register** 70

**Appendix F - Target-Sector Extension Class Register** 71

**Appendix G - Competency Question Register** 72

**Appendix H - Detailed Class Definition Register** 73

**Appendix I - Detailed Relationship Definition Register** 77

**Appendix J - Controlled Vocabulary Register** 79

**Appendix K - Ontology Validation Rule Register** 80

**Appendix L - Ontology Change and Migration Record Standard** 82

**Appendix M - Revision 0 Readiness Matrix** 83

**Appendix N - Implementation Profile Register** 84

**Appendix O - External Mapping Record Standard** 85

**Appendix P - Query and Derived Assertion Register** 86

**Appendix Q - Stewardship Responsibility Matrix** 87

**Appendix R - Revision 0 Closure Checklist** 88

# 1. Executive Summary

## 1.1 Purpose and business relevance

Project Falcon will accumulate market, regulatory, commercial and technical information from multiple countries, sectors and sources. Without a common ontology, the same real-world party may be classified differently in separate reports, a role may be mistaken for a legal identity, and relationships such as ownership, operation, design responsibility or approval authority may be recorded ambiguously. These inconsistencies would weaken market analysis, business planning, due diligence and future AI retrieval.

The Enterprise Ontology Manual establishes the minimum shared language required to prevent that outcome. It defines what object classes exist, how persistent identities are distinguished from contextual roles, how relationships are expressed, and how claims remain connected to evidence, time and jurisdiction.

## 1.2 Foundation ontology outcomes

- A foundation entity taxonomy covering geography, organisations, people, projects, assets, sectors, commercial activities, technical systems and knowledge.

- A formal separation between persistent entities and the roles those entities perform in a specific project, contract, market or time period.

- An initial relationship taxonomy for ownership, funding, procurement, delivery, regulation, supply chain, technical systems and evidence.

- Persistent identifier and naming principles suitable for UAE and KSA records, multilingual names, aliases, mergers and organisational change.

- Controlled vocabulary rules for statuses, sectors, project stages, evidence levels and confidence assessments.

- Defined interfaces to the EKAM, EDSM and PWBS without attempting to duplicate their scope.

## 1.3 Foundation manual sequence

<img src="/mnt/data/eom04_source/media/image1.png" style="width:6.85in;height:3.19667in" alt="Image: image1.png" />

*Figure 1 - Position of the EOM within the five approved Project Falcon foundation manuals.*

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Executive Position<br />
</strong>The EOM is not a database specification and is not intended to catalogue every possible engineering term. It defines the stable core language needed to make the UAE and KSA intelligence and business-planning work consistent, searchable and reusable.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

## 1.4 Country, sector and role extensions

Issue 0.2 converts the foundation ontology into a practical extension model for the two initial countries and the target sectors identified in the MDR. It does not attempt to complete detailed discipline taxonomies. Instead, it defines the minimum additional classes, roles and relationships required to conduct market analysis, identify projects and clients, map related organisations, assess regulatory context and compare business opportunities.

- Enterprise domain profiles that group the ontology into maintainable business and engineering areas.

- UAE and KSA extension classes for geography, authorities, legal and licensing context, and local market classifications.

- Target-sector extensions for data centres, healthcare, airports, rail, district cooling, commercial developments and infrastructure.

- A controlled catalogue of contextual roles used to represent owners, affiliates, clients, consultants, contractors, operators, suppliers and regulators.

- Relationship constraints and competency questions that test whether the ontology can answer practical market-entry and engineering questions.

## 1.5 Detailed registers, validation and change controls

Issue 0.3 formalises how ontology content is defined, validated, revised and prepared for implementation. The issue remains deliberately technology-neutral. It defines semantic records and assurance rules that the EDSM will later translate into physical schemas and that the EKAM will place within the wider knowledge operating model.

- Controlled definition standards for classes, relationships, properties and classification vocabularies.

- Validation rules covering structure, meaning, context, temporal validity, evidence and competency-question performance.

- Change, versioning, deprecation, supersession and migration principles that protect persistent identity and historical meaning.

- Detailed registers for foundation classes, relationships, vocabularies and validation rules.

- A Revision 0 readiness assessment confirming what is sufficient to begin UAE/KSA implementation and what remains deliberately deferred.

## 1.6 Implementation profiles and baseline controls

The Revision 0 baseline closes the semantic implementation questions required to begin controlled use. It defines how teams select an ontology profile, map external terms to Falcon concepts, distinguish direct facts from derived conclusions, assign stewardship accountability and demonstrate readiness to support UAE and KSA research records.

- Implementation profiles that define minimum conformance for core identity, country intelligence, sector intelligence and business planning.

- Controlled crosswalk rules for external taxonomies, authority terminology, units, currencies, identifiers and project-stage classifications.

- Query and derived-assertion controls that preserve evidence, rule provenance, temporal validity and confidence.

- Stewardship responsibilities separating proposal, semantic approval, data implementation and independent release verification.

- A baseline-closure checklist confirming the content, registers, interfaces and deferred items applicable to Revision 0.

# 2. Purpose, Scope and Boundaries

## 2.1 Purpose

The purpose of the EOM is to define a governed enterprise ontology for Project Falcon. The ontology shall provide a consistent basis for describing real-world entities, assigning contextual roles, recording relationships, classifying knowledge and maintaining traceability between findings and evidence.

## 2.2 Objectives

- Provide a single, controlled definition for common enterprise concepts.

- Support reliable comparison across UAE, KSA, sectors, business models and time periods.

- Reduce duplicate records and inconsistent naming.

- Preserve the difference between an entity, its role, its attributes and the claims made about it.

- Support downstream structured data, knowledge retrieval and document generation.

- Remain practical for a small market-entry team while scaling to a larger regional engineering organisation.

## 2.3 In-scope ontology components

| **Component**               | **EOM scope**                                                                                                     |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Entity classes**          | Stable categories of things that exist, such as organisation, project, asset, authority, standard or risk.        |
| **Roles**                   | Contextual functions performed by an entity, such as owner, operator, client, consultant, contractor or supplier. |
| **Relationships**           | Typed connections between entities, such as owns, designs, regulates, supplies, funds or is located in.           |
| **Attributes**              | Properties of an entity or relationship, such as status, capacity, value, date, jurisdiction or confidence.       |
| **Events**                  | Time-bound occurrences, including tender issue, award, approval, commissioning, completion or ownership change.   |
| **Assertions**              | Traceable statements connecting a subject, relationship and object/value to evidence and valid time.              |
| **Controlled vocabularies** | Approved terms for recurring classifications and statuses.                                                        |
| **Persistent identifiers**  | Immutable references used to distinguish one object from another over time.                                       |

## 2.4 Exclusions

- Physical database tables, column types, keys and validation constraints, which belong in the EDSM.

- Document chunking, search, retrieval and knowledge-lifecycle implementation, which belong in the EKAM.

- Programme activities, resources, schedule and deliverable sequencing, which belong in the PWBS.

- Detailed design ontologies for every HVAC, electrical, fire, ICT or construction object during the foundation phase.

- Custom software, user interfaces, APIs, production knowledge graphs or autonomous AI agents.

- Normative legal interpretations or substitution for local professional advice.

## 2.5 Interfaces with other Project Falcon manuals

| **Controlled document** | **Interface**                                                                                                         |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------|
| **PF-GLB-GOV-MDR-0001** | Defines programme governance, scope, controlled assets and decision rights. The EOM must remain within that baseline. |
| **PF-GLB-EA-EKAM-0001** | Uses EOM classes and relationships to organise knowledge, sources, findings and reusable modules.                     |
| **PF-GLB-EA-EDSM-0001** | Translates the ontology into physical schemas, mandatory fields, keys, validation and reference data.                 |
| **PF-GLB-EA-PWBS-0001** | Maps ontology development, population, review and maintenance into executable work packages.                          |

## 2.6 Ontology extension levels

| **Extension level**                | **Rule**                                                                                                                                          |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| **Level 1 - Enterprise Core**      | Stable concepts used across all countries and sectors, such as organisation, project, contract, asset, source and decision.                       |
| **Level 2 - Country Extension**    | Jurisdiction-specific entities and roles, including emirates, Saudi regions, free zones, authorities, licences and local-content classifications. |
| **Level 3 - Sector Extension**     | Sector-specific concepts for data centres, healthcare, airports, rail, district cooling, commercial and infrastructure projects.                  |
| **Level 4 - Discipline Extension** | Detailed engineering concepts introduced only when required for delivery, analysis or AI-supported workflows.                                     |

# 3. Governing Ontology Principles

## 3.1 Business-first and minimum sufficient structure

The ontology shall contain only the structure needed to support decisions, analysis, controlled knowledge and foreseeable implementation. New concepts shall not be added solely because they are academically interesting or technically possible.

## 3.2 One persistent identity, multiple contextual roles

A real-world entity receives one persistent identity. Owner, client, operator, consultant, contractor, supplier and similar concepts are normally roles attached to that identity within a stated context.

## 3.3 Explicit relationships and evidence

Important connections shall be represented as typed relationships rather than implied by narrative text. Strategic claims shall remain traceable to evidence, valid dates, assumptions and confidence.

## 3.4 Controlled terminology and aliases

Each approved concept shall have one preferred term and definition. Alternative names, abbreviations, legacy names, trading names and Arabic transliterations may be recorded as aliases without creating duplicate identities.

## 3.5 Temporal and jurisdictional context

Roles, relationships, licences, project statuses and regulatory requirements may change. The ontology shall allow a valid-from date, valid-to date and governing jurisdiction where these affect meaning.

## 3.6 Human accountability and maintainability

The ontology must remain understandable and maintainable by business, engineering and research staff. Automated classification may assist, but approval of new core concepts and material relationships remains a human governance responsibility.

<img src="/mnt/data/eom04_source/media/image2.png" style="width:6.85in;height:3.19667in" alt="Image: image2.png" />

*Figure 2 - Foundation ontology components and the evidence-linked assertion pattern.*

# 4. Foundation Ontology Model

## 4.1 Core components

| **Component**       | **Definition**                                                                                             |
|---------------------|------------------------------------------------------------------------------------------------------------|
| **Entity**          | A persistent thing that can be uniquely identified, such as a company, project, standard, asset or person. |
| **Entity type**     | The class used to describe what kind of entity it is.                                                      |
| **Role**            | A contextual function performed by an entity in relation to another entity, event or jurisdiction.         |
| **Relationship**    | A named, directional connection between entities.                                                          |
| **Attribute**       | A property of an entity, role, relationship, event or assertion.                                           |
| **Event**           | A dated occurrence that may change state, role or relationship.                                            |
| **Assertion**       | A claim that a relationship or attribute is true within a defined context.                                 |
| **Evidence**        | The source or observation supporting an assertion.                                                         |
| **Vocabulary term** | An approved value used to classify recurring attributes and statuses.                                      |

## 4.2 Concepts, instances and assertions

The ontology distinguishes between a concept and an instance. Organisation is a concept; a named legal entity is an instance. Data Centre Operator is a role concept; an organisation performing that role at a specific facility is a contextual role assignment. The statement that the organisation operates the facility is an assertion that should carry source, date and confidence metadata.

## 4.3 Knowledge assertion pattern

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Assertion Pattern<br />
</strong>Subject entity + typed relationship + object entity or value + role/context + valid time + jurisdiction + evidence + confidence.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

| **Assertion element** | **Example**                                           |
|-----------------------|-------------------------------------------------------|
| **Subject**           | ORG-UAE-000123 - example organisation                 |
| **Relationship**      | operates                                              |
| **Object**            | AST-UAE-000456 - example data centre facility         |
| **Context**           | Operations role under a named agreement               |
| **Valid time**        | 1 January 2025 to current                             |
| **Jurisdiction**      | Abu Dhabi, UAE                                        |
| **Evidence**          | Official company publication and project announcement |
| **Confidence**        | High - independently corroborated                     |

## 4.4 Status and lifecycle

Entities are not deleted merely because they cease operating or a project completes. Their status changes, and historical names, relationships and valid periods are retained. This is essential for competitor analysis, project history, lessons learned, corporate succession and regulatory traceability.

## 4.5 Domain extensions

The enterprise core shall remain small. Country, sector and discipline extensions may add specialised classes, attributes and relationship types, but they shall inherit the enterprise identity, evidence and governance rules. An extension shall not redefine an approved core concept under a different name.

# 5. Core Entity Taxonomy

## 5.1 Geographic and jurisdictional entities

| **Class**                 | **Foundation definition**                                           |
|---------------------------|---------------------------------------------------------------------|
| **GeographicArea**        | General superclass for physical or administrative areas.            |
| **Country**               | Sovereign state or recognised jurisdiction.                         |
| **AdministrativeRegion**  | Emirate, Saudi region, province or equivalent first-level division. |
| **City**                  | Municipality or urban area.                                         |
| **District**              | Named urban, development or administrative district.                |
| **FreeZone**              | Legally defined special economic or free-zone jurisdiction.         |
| **Site**                  | Specific plot, campus or project location.                          |
| **AuthorityJurisdiction** | Area within which an authority exercises powers.                    |

## 5.2 Organisations and organisational units

| **Class**            | **Foundation definition**                                                                    |
|----------------------|----------------------------------------------------------------------------------------------|
| **Organisation**     | Persistent legal, public, commercial or institutional entity.                                |
| **LegalEntity**      | Registered entity capable of contracting or holding assets.                                  |
| **BusinessUnit**     | Controlled organisational subdivision without a separate identity unless legally registered. |
| **JointVenture**     | Organisation or contractual venture formed by multiple parties.                              |
| **GovernmentBody**   | Ministry, agency, municipality or public institution.                                        |
| **ProfessionalBody** | Organisation responsible for professional registration or industry representation.           |
| **Consortium**       | Group acting jointly for a defined opportunity or project.                                   |

## 5.3 People, positions and teams

| **Class**                  | **Foundation definition**                                               |
|----------------------------|-------------------------------------------------------------------------|
| **Person**                 | Individual human identity.                                              |
| **Position**               | Defined organisational office or job position.                          |
| **Team**                   | Named group with a purpose or accountability.                           |
| **ContactPoint**           | Business contact channel linked to a person, position or organisation.  |
| **ProfessionalCredential** | Licence, registration, certification or qualification held by a person. |

## 5.4 Programmes, projects, packages and assets

| **Class**          | **Foundation definition**                                                     |
|--------------------|-------------------------------------------------------------------------------|
| **Programme**      | Coordinated collection of related projects or initiatives.                    |
| **Project**        | Time-bound undertaking delivering a defined outcome.                          |
| **ProjectPackage** | Procurement, design, construction or work package within a project.           |
| **Asset**          | Physical or digital item with value and lifecycle.                            |
| **Facility**       | Operational physical asset such as a data centre, hospital, airport or plant. |
| **Building**       | Constructed occupied structure.                                               |
| **Plant**          | Central utility or process plant.                                             |
| **System**         | Interacting components delivering a function.                                 |
| **Equipment**      | Maintainable physical item forming part of a system.                          |

## 5.5 Sectors, services and capabilities

| **Class**         | **Foundation definition**                                                       |
|-------------------|---------------------------------------------------------------------------------|
| **Sector**        | Market grouping such as data centres, healthcare, airports or district cooling. |
| **Subsector**     | More specific market classification.                                            |
| **Service**       | Defined offering supplied to a client.                                          |
| **Capability**    | Ability of the enterprise or another organisation to perform an outcome.        |
| **Discipline**    | Engineering or professional domain.                                             |
| **BusinessModel** | Commercial model through which services or projects are delivered.              |

## 5.6 Regulatory, standard and document entities

| **Class**              | **Foundation definition**                                                                           |
|------------------------|-----------------------------------------------------------------------------------------------------|
| **Authority**          | Organisation exercising regulatory, approval or utility authority as a role.                        |
| **Regulation**         | Legally binding requirement issued by an authorised body.                                           |
| **Code**               | Published set of technical or statutory requirements.                                               |
| **Standard**           | Consensus or organisational requirement used to establish conformity or practice.                   |
| **Guideline**          | Non-mandatory guidance or recommended practice.                                                     |
| **Specification**      | Project or organisational technical requirement.                                                    |
| **ControlledAsset**    | Governed document, dataset, template, model, register, procedure or other managed enterprise asset. |
| **ControlledDocument** | Version-controlled enterprise or project document.                                                  |
| **PermitApproval**     | Formal licence, permit, approval or no-objection record.                                            |

## 5.7 Commercial and procurement entities

| **Class**           | **Foundation definition**                                              |
|---------------------|------------------------------------------------------------------------|
| **Opportunity**     | Potential commercial engagement before formal procurement.             |
| **Tender**          | Formal invitation or competitive procurement event.                    |
| **Proposal**        | Offer submitted in response to an opportunity or tender.               |
| **Contract**        | Legally enforceable agreement.                                         |
| **ContractPackage** | Defined portion of contractual scope.                                  |
| **Variation**       | Approved or proposed change to contractual scope, price or time.       |
| **CostItem**        | Identifiable cost component.                                           |
| **Fee**             | Professional or service charge.                                        |
| **Budget**          | Approved or planned financial allowance.                               |
| **PaymentEvent**    | Invoice, certification, receipt, retention or other payment milestone. |
| **Risk**            | Uncertain event or condition affecting objectives.                     |
| **OpportunityRisk** | Uncertainty with potential beneficial outcome.                         |

## 5.8 Technical systems and equipment

| **Class**                 | **Foundation definition**                                                          |
|---------------------------|------------------------------------------------------------------------------------|
| **TechnicalSystem**       | General engineered system.                                                         |
| **MechanicalSystem**      | HVAC, hydraulic, thermal or mechanical system.                                     |
| **ElectricalSystem**      | Power, lighting, earthing or electrical distribution system.                       |
| **ControlsSystem**        | BMS, automation or control system.                                                 |
| **FireLifeSafetySystem**  | Fire detection, suppression, smoke control or life-safety system.                  |
| **ICTSystem**             | Information, communications or digital infrastructure system.                      |
| **CoolingPlant**          | Chiller, heat-rejection and pumping plant.                                         |
| **DataHallCoolingSystem** | System serving IT spaces, including air or liquid cooling.                         |
| **UtilityConnection**     | Connection to electrical, water, district cooling or other utility infrastructure. |

## 5.9 Knowledge, evidence and decision entities

| **Class**           | **Foundation definition**                                                                   |
|---------------------|---------------------------------------------------------------------------------------------|
| **Source**          | Document, webpage, dataset, interview, correspondence or observation providing information. |
| **EvidenceItem**    | Specific source content supporting or challenging an assertion.                             |
| **Finding**         | Evidence-based conclusion from research or analysis.                                        |
| **Assumption**      | Unverified premise used to progress analysis.                                               |
| **Constraint**      | Condition limiting options or actions.                                                      |
| **Recommendation**  | Proposed course of action supported by analysis.                                            |
| **Decision**        | Approved choice with owner, date and rationale.                                             |
| **Issue**           | Matter requiring resolution or monitoring.                                                  |
| **Action**          | Assigned task with owner and due date.                                                      |
| **LessonLearned**   | Validated knowledge derived from experience.                                                |
| **KnowledgeModule** | Reusable governed unit of enterprise knowledge.                                             |

## 5.10 Events and milestones

| **Class**            | **Foundation definition**                                                    |
|----------------------|------------------------------------------------------------------------------|
| **Event**            | Time-bound occurrence affecting entities or relationships.                   |
| **ProjectMilestone** | Planned or actual project-stage event.                                       |
| **ProcurementEvent** | EOI, prequalification, tender, award or cancellation event.                  |
| **RegulatoryEvent**  | Submission, review, approval, rejection or inspection event.                 |
| **CorporateEvent**   | Formation, merger, acquisition, rebranding or dissolution event.             |
| **MarketEvent**      | Announcement, policy change, investment or other market-relevant occurrence. |

# 6. Entity and Role Rules

## 6.1 Roles are contextual

Owner, developer, client, operator, consultant, contractor, manufacturer, distributor, investor and authority shall normally be represented as roles assigned to an organisation in relation to a project, asset, contract, jurisdiction or event. This preserves one organisation identity while allowing different responsibilities to be recorded accurately.

## 6.2 Multiple concurrent roles

An organisation may simultaneously perform several roles. A hyperscale cloud company may fund a project, lease the site, act as client for the construction contract and operate the completed facility. These roles shall not be collapsed into separate organisation records or reduced to a single label.

<img src="/mnt/data/eom04_source/media/image3.png" style="width:6.85in;height:3.74467in" alt="Image: image3.png" />

*Figure 3 - One organisation identity with multiple contextual role assignments.*

## 6.3 Time-bound and jurisdiction-bound roles

A role assignment shall permit valid-from and valid-to dates. Where relevant, it shall also identify the applicable project, asset, contract or jurisdiction. An organisation may cease being the operator while remaining the owner, or may hold an approved-consultant status in one authority jurisdiction but not another.

## 6.4 Role hierarchy and specialisation

| **Role family**         | **Examples**                                                                              |
|-------------------------|-------------------------------------------------------------------------------------------|
| **ProjectDeliveryRole** | Owner, developer, client, consultant, contractor, subcontractor, commissioning authority. |
| **SupplyChainRole**     | Manufacturer, distributor, supplier, service agent, system integrator.                    |
| **CapitalRole**         | Investor, lender, funder, guarantor.                                                      |
| **RegulatoryRole**      | Authority, utility, approving body, professional registrar.                               |
| **OperatingRole**       | Operator, facility manager, maintenance provider, asset manager.                          |
| **KnowledgeRole**       | Source author, reviewer, approver, subject-matter expert.                                 |

## 6.5 Common modelling errors

- Creating separate organisation records for the same company because it performs different roles.

- Treating a trading name, brand or business unit as a new legal entity without evidence.

- Assigning a role without identifying the project, asset, contract or jurisdiction that gives it meaning.

- Recording an unverified market rumour as a permanent role or relationship.

- Failing to close or supersede a role when the operator, consultant or contractor changes.

# 7. Relationship Taxonomy

## 7.1 Relationship design rules

- Relationships shall be directional and named using an active verb or clear predicate.

- The inverse relationship shall be defined where it improves retrieval, for example owns / is owned by.

- Material relationships shall carry valid time, source and confidence where the relationship may change or is not self-evident.

- A relationship shall not be used as a substitute for an entity, role or event.

- New relationship types shall be reused across domains where the meaning is genuinely identical.

## 7.2 Geographic and jurisdictional relationships

| **Relationship**       | **Meaning**                                                    |
|------------------------|----------------------------------------------------------------|
| **locatedIn**          | Asset, project or organisation location.                       |
| **withinJurisdiction** | Entity is subject to a stated regulatory jurisdiction.         |
| **servesArea**         | Authority, utility or operator serves an area.                 |
| **adjacentTo**         | Site or geographic area is adjacent to another.                |
| **connectedTo**        | Site or asset is physically or digitally connected to another. |

## 7.3 Ownership, control and funding

| **Relationship** | **Meaning**                                                         |
|------------------|---------------------------------------------------------------------|
| **owns**         | Entity holds ownership of another entity or asset.                  |
| **controls**     | Entity has controlling influence without necessarily holding title. |
| **funds**        | Entity provides capital for a project, asset or organisation.       |
| **investsIn**    | Entity holds an investment interest.                                |
| **operates**     | Entity performs operational control of a facility or system.        |
| **leases**       | Entity leases an asset or site.                                     |
| **partOf**       | Entity forms part of a larger entity or organisation.               |

## 7.4 Project delivery and procurement

| **Relationship**   | **Meaning**                                                     |
|--------------------|-----------------------------------------------------------------|
| **develops**       | Organisation develops a project or asset.                       |
| **clientsFor**     | Organisation acts as client for a project, package or contract. |
| **designs**        | Organisation or person performs design.                         |
| **reviews**        | Organisation or person reviews a deliverable or design.         |
| **constructs**     | Organisation constructs a project or package.                   |
| **supervises**     | Organisation provides construction supervision.                 |
| **commissions**    | Organisation performs commissioning or verification.            |
| **tendersFor**     | Organisation submits or intends to submit for a tender.         |
| **awardedTo**      | Tender or contract is awarded to an organisation.               |
| **subcontractsTo** | Contractor delegates scope to another organisation.             |

## 7.5 Regulatory and compliance

| **Relationship**   | **Meaning**                                                      |
|--------------------|------------------------------------------------------------------|
| **regulates**      | Authority regulates an entity, activity or jurisdiction.         |
| **approves**       | Authority or approver approves a submission, design or activity. |
| **requires**       | Regulation, code or specification requires a condition.          |
| **compliesWith**   | Entity or deliverable complies with a requirement.               |
| **registeredWith** | Person or organisation holds registration with a body.           |
| **licensedFor**    | Entity is licensed for a service, activity or jurisdiction.      |
| **inspectedBy**    | Asset or work is inspected by an authority or reviewer.          |

## 7.6 Supply chain and technical relationships

| **Relationship** | **Meaning**                                           |
|------------------|-------------------------------------------------------|
| **manufactures** | Organisation manufactures equipment or a product.     |
| **distributes**  | Organisation distributes a product in a territory.    |
| **supplies**     | Organisation supplies equipment, material or service. |
| **services**     | Organisation provides maintenance or service support. |
| **contains**     | Asset or system contains another object.              |
| **connectsTo**   | System or equipment connects to another.              |
| **serves**       | System or equipment serves a space, asset or process. |
| **dependsOn**    | Entity depends on another entity or input.            |
| **replaces**     | Entity supersedes or replaces another entity.         |

## 7.7 Commercial and knowledge relationships

| **Relationship** | **Meaning**                                                       |
|------------------|-------------------------------------------------------------------|
| **partyTo**      | Organisation is party to a contract or agreement.                 |
| **pricedBy**     | Cost, fee or proposal is priced by an entity or method.           |
| **supports**     | Evidence supports a finding, assertion or recommendation.         |
| **contradicts**  | Evidence contradicts a finding or assertion.                      |
| **derivedFrom**  | Finding, calculation or document is derived from a source.        |
| **references**   | Document or knowledge module references another controlled asset. |
| **supersedes**   | Controlled asset or decision replaces an earlier one.             |
| **approvedBy**   | Decision or asset is approved by a role or person.                |
| **assignedTo**   | Action, risk or responsibility is assigned to a person or role.   |

## 7.8 Temporal validity and relationship confidence

| **Relationship**       | **Meaning**                                     |
|------------------------|-------------------------------------------------|
| **validFrom**          | Date from which a relationship or role applies. |
| **validTo**            | Date after which it no longer applies.          |
| **observedOn**         | Date evidence or status was observed.           |
| **announcedOn**        | Date a public announcement was made.            |
| **confidenceLevel**    | Controlled assessment of reliability.           |
| **verificationStatus** | Controlled assessment of verification progress. |

# 8. Persistent Identifiers and Naming

## 8.1 Persistent Falcon Identifier

Every governed ontology instance shall receive a Persistent Falcon Identifier (PFID). The identifier is immutable and remains attached to the real-world entity even if its name, ownership, status or role changes. Display names are editable; identity is not.

## 8.2 PFID structure

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>PFID Pattern<br />
</strong>PF-&lt;CLASS&gt;-&lt;JURISDICTION&gt;-&lt;SEQUENCE&gt;</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

| **Example**           | **Interpretation**                                                        |
|-----------------------|---------------------------------------------------------------------------|
| **PF-ORG-UAE-000123** | Organisation primarily registered or first catalogued in the UAE.         |
| **PF-PRJ-KSA-001275** | Project in the Kingdom of Saudi Arabia.                                   |
| **PF-AST-UAE-000456** | Physical asset or facility in the UAE.                                    |
| **PF-STD-GLB-000090** | Global standard or code record.                                           |
| **PF-KNW-GLB-000018** | Reusable knowledge module.                                                |
| **PF-REL-GLB-000742** | Relationship instance where a separate relationship identity is required. |

## 8.3 Document numbers versus object identifiers

| **Identifier type**     | **Example**                                        | **Rule**                                                                             |
|-------------------------|----------------------------------------------------|--------------------------------------------------------------------------------------|
| **Document number**     | PF-GLB-EA-EOM-0001                                 | Identifies a controlled publication or asset within the MDR.                         |
| **PFID**                | PF-ORG-UAE-000123                                  | Identifies a real-world or knowledge object represented by the ontology.             |
| **Revision / issue**    | Issue 0.1                                          | Identifies the state of a controlled document; it is not part of object identity.    |
| **External identifier** | Trade licence number, CR number, LEI, project code | Retained as an attribute or alternate identifier and never substituted for the PFID. |

## 8.4 Names, aliases and multilingual records

- Preferred English name: controlled display name used in English-language publications.

- Official legal name: name recorded in the relevant registration or statutory source.

- Arabic name: official or verified Arabic-script name where available.

- Transliteration: standardised Latin-script representation of an Arabic name.

- Trading name or brand: recorded as an alias linked to the legal entity.

- Former name: retained with valid dates and succession references.

- Common abbreviation: retained for search but not treated as the sole identifier.

## 8.5 Duplicate, merger and succession handling

Potential duplicates shall be flagged and reviewed rather than automatically merged. Where two records represent the same entity, one PFID is retained and the other is redirected as a deprecated duplicate. Mergers, acquisitions, demergers and legal succession are recorded as events and relationships; historical identities are not overwritten.

# 9. Controlled Vocabulary and Classification

## 9.1 Controlled term requirements

A controlled vocabulary term shall have a unique code, preferred label, definition, status, owner and effective date. Synonyms may be recorded, but downstream assets shall use the preferred label unless an official source is being quoted.

## 9.2 Status vocabularies

| **Vocabulary**          | **Initial values**                                                                                                          |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **Entity status**       | Active; Inactive; Dormant; Dissolved; Merged; Unknown                                                                       |
| **Project status**      | Proposed; Announced; Planning; Design; Procurement; Construction; Commissioning; Operational; On Hold; Cancelled; Completed |
| **Opportunity status**  | Identified; Qualifying; Pursuing; Prequalified; Tendering; Submitted; Negotiating; Won; Lost; No Bid; Withdrawn             |
| **Document status**     | Planned; In Development; For Review; For Approval; Approved; Superseded; Archived                                           |
| **Verification status** | Unverified; Partially Verified; Verified; Disputed; Superseded                                                              |

## 9.3 Country, sector and project-stage vocabularies

| **Classification**         | **Foundation rule**                                                                                                                                                                                |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Country / jurisdiction** | Use ISO country codes where appropriate and Project Falcon country codes for document control. Country extensions may add emirates, Saudi regions, cities, free zones and authority jurisdictions. |
| **Sector**                 | Data Centres; Healthcare; Airports; Metro and Rail; District Cooling; Commercial; Infrastructure; Industrial; Hospitality; Government.                                                             |
| **Project stage**          | Strategy; Feasibility; Concept; Schematic; Detailed Design; Procurement; Construction; Commissioning; Handover; Operations; Upgrade; Decommissioning.                                              |
| **Business model**         | Consultancy; Construction Supervision; Owner's Engineer; Technical Due Diligence; Commissioning; EPCM; Design and Construct; Turnkey MEP; Joint Venture; Specialist Advisory.                      |

## 9.4 Evidence and confidence vocabularies

| **Term**                | **Definition**                                                                                                           |
|-------------------------|--------------------------------------------------------------------------------------------------------------------------|
| **Evidence class A**    | Primary official evidence: legislation, authority source, audited filing, executed contract or direct project record.    |
| **Evidence class B**    | Official organisational evidence: annual report, corporate announcement, technical publication or formal correspondence. |
| **Evidence class C**    | Independent reputable evidence: peer-reviewed research, recognised industry association or reliable market reporting.    |
| **Evidence class D**    | Supporting evidence: trade press, vendor statements, conference material or secondary database.                          |
| **Evidence class E**    | Unverified intelligence: informal advice, market rumour or inference requiring validation.                               |
| **Confidence - High**   | Multiple consistent sources including at least one primary or authoritative source.                                      |
| **Confidence - Medium** | Credible evidence exists but material uncertainty or incomplete corroboration remains.                                   |
| **Confidence - Low**    | Limited, indirect, conflicting or time-sensitive evidence.                                                               |

## 9.5 Vocabulary change control

New values shall be added only when an existing term cannot represent the required distinction without material loss of meaning. Renaming a preferred term shall retain the former label as an alias. Deleting a value is prohibited where historical records use it; values are instead deprecated and mapped to a successor where appropriate.

# 10. Initial Foundation Class Register

## 10.1 Geographic and jurisdiction classes

| **Code** | **Class**                 | **Use**                                                             |
|----------|---------------------------|---------------------------------------------------------------------|
| **GEO**  | **GeographicArea**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **COU**  | **Country**               | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ADM**  | **AdministrativeRegion**  | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CTY**  | **City**                  | Enterprise core class; detailed attributes to be specified in EDSM. |
| **DST**  | **District**              | Enterprise core class; detailed attributes to be specified in EDSM. |
| **FZN**  | **FreeZone**              | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SIT**  | **Site**                  | Enterprise core class; detailed attributes to be specified in EDSM. |
| **JUR**  | **AuthorityJurisdiction** | Enterprise core class; detailed attributes to be specified in EDSM. |

## 10.2 Organisation and person classes

| **Code** | **Class**                  | **Use**                                                             |
|----------|----------------------------|---------------------------------------------------------------------|
| **ORG**  | **Organisation**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **LEG**  | **LegalEntity**            | Enterprise core class; detailed attributes to be specified in EDSM. |
| **BUN**  | **BusinessUnit**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **JVT**  | **JointVenture**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **GOV**  | **GovernmentBody**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PBD**  | **ProfessionalBody**       | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CSM**  | **Consortium**             | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PER**  | **Person**                 | Enterprise core class; detailed attributes to be specified in EDSM. |
| **POS**  | **Position**               | Enterprise core class; detailed attributes to be specified in EDSM. |
| **TEM**  | **Team**                   | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CNT**  | **ContactPoint**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CRD**  | **ProfessionalCredential** | Enterprise core class; detailed attributes to be specified in EDSM. |

## 10.3 Project and asset classes

| **Code** | **Class**            | **Use**                                                             |
|----------|----------------------|---------------------------------------------------------------------|
| **PGM**  | **Programme**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PRJ**  | **Project**          | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PKG**  | **ProjectPackage**   | Enterprise core class; detailed attributes to be specified in EDSM. |
| **AST**  | **Asset**            | Enterprise core class; detailed attributes to be specified in EDSM. |
| **FAC**  | **Facility**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **BLD**  | **Building**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PLT**  | **Plant**            | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SYS**  | **System**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **EQP**  | **Equipment**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **EVT**  | **Event**            | Enterprise core class; detailed attributes to be specified in EDSM. |
| **MSL**  | **ProjectMilestone** | Enterprise core class; detailed attributes to be specified in EDSM. |

## 10.4 Business, commercial and procurement classes

| **Code** | **Class**           | **Use**                                                             |
|----------|---------------------|---------------------------------------------------------------------|
| **SEC**  | **Sector**          | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SBS**  | **Subsector**       | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SRV**  | **Service**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CAP**  | **Capability**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **DSC**  | **Discipline**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **BMO**  | **BusinessModel**   | Enterprise core class; detailed attributes to be specified in EDSM. |
| **OPP**  | **Opportunity**     | Enterprise core class; detailed attributes to be specified in EDSM. |
| **TND**  | **Tender**          | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PRP**  | **Proposal**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CTN**  | **Contract**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CPK**  | **ContractPackage** | Enterprise core class; detailed attributes to be specified in EDSM. |
| **VAR**  | **Variation**       | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CST**  | **CostItem**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **FEE**  | **Fee**             | Enterprise core class; detailed attributes to be specified in EDSM. |
| **BDG**  | **Budget**          | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PAY**  | **PaymentEvent**    | Enterprise core class; detailed attributes to be specified in EDSM. |
| **RSK**  | **Risk**            | Enterprise core class; detailed attributes to be specified in EDSM. |

## 10.5 Technical and engineering classes

| **Code** | **Class**                 | **Use**                                                             |
|----------|---------------------------|---------------------------------------------------------------------|
| **TSY**  | **TechnicalSystem**       | Enterprise core class; detailed attributes to be specified in EDSM. |
| **MSY**  | **MechanicalSystem**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ESY**  | **ElectricalSystem**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CSY**  | **ControlsSystem**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **FSY**  | **FireLifeSafetySystem**  | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ISY**  | **ICTSystem**             | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CLP**  | **CoolingPlant**          | Enterprise core class; detailed attributes to be specified in EDSM. |
| **DHC**  | **DataHallCoolingSystem** | Enterprise core class; detailed attributes to be specified in EDSM. |
| **UTC**  | **UtilityConnection**     | Enterprise core class; detailed attributes to be specified in EDSM. |
| **PRT**  | **Product**               | Enterprise core class; detailed attributes to be specified in EDSM. |
| **RGL**  | **Regulation**            | Enterprise core class; detailed attributes to be specified in EDSM. |
| **COD**  | **Code**                  | Enterprise core class; detailed attributes to be specified in EDSM. |
| **STD**  | **Standard**              | Enterprise core class; detailed attributes to be specified in EDSM. |
| **GDL**  | **Guideline**             | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SPC**  | **Specification**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **APR**  | **PermitApproval**        | Enterprise core class; detailed attributes to be specified in EDSM. |

## 10.6 Knowledge, evidence and governance classes

| **Code** | **Class**                | **Use**                                                             |
|----------|--------------------------|---------------------------------------------------------------------|
| **CAS**  | **ControlledAsset**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **DOC**  | **ControlledDocument**   | Enterprise core class; detailed attributes to be specified in EDSM. |
| **SRC**  | **Source**               | Enterprise core class; detailed attributes to be specified in EDSM. |
| **EVD**  | **EvidenceItem**         | Enterprise core class; detailed attributes to be specified in EDSM. |
| **FND**  | **Finding**              | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ASM**  | **Assumption**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **CNS**  | **Constraint**           | Enterprise core class; detailed attributes to be specified in EDSM. |
| **REC**  | **Recommendation**       | Enterprise core class; detailed attributes to be specified in EDSM. |
| **DEC**  | **Decision**             | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ISS**  | **Issue**                | Enterprise core class; detailed attributes to be specified in EDSM. |
| **ACT**  | **Action**               | Enterprise core class; detailed attributes to be specified in EDSM. |
| **LSN**  | **LessonLearned**        | Enterprise core class; detailed attributes to be specified in EDSM. |
| **KNW**  | **KnowledgeModule**      | Enterprise core class; detailed attributes to be specified in EDSM. |
| **REL**  | **RelationshipInstance** | Enterprise core class; detailed attributes to be specified in EDSM. |
| **VOC**  | **VocabularyTerm**       | Enterprise core class; detailed attributes to be specified in EDSM. |

# 11. Governance, Validation and Extension

## 11.1 Ownership and decision rights

| **Role**                                     | **Accountability**                                                                                    |
|----------------------------------------------|-------------------------------------------------------------------------------------------------------|
| **Programme Director**                       | Approves changes with material impact on scope, governance, business reporting or downstream manuals. |
| **Enterprise Architecture / Knowledge Lead** | Owns the ontology, definitions, class register, relationship register and extension review.           |
| **Country or Sector Lead**                   | Proposes extensions and validates practical relevance within the relevant market or sector.           |
| **Technical or Commercial Reviewer**         | Confirms domain meaning, avoids misleading classification and identifies implementation consequences. |
| **Document Controller / Data Custodian**     | Maintains identifiers, status, revision, aliases and controlled publication records.                  |

## 11.2 Ontology quality tests

| **Quality test**      | **Question**                                                                                    |
|-----------------------|-------------------------------------------------------------------------------------------------|
| **Uniqueness**        | Does the concept represent a distinct meaning not already covered?                              |
| **Clarity**           | Can a business, engineering or research user apply the definition consistently?                 |
| **Identity**          | Is the proposal an entity, role, relationship, attribute, event or vocabulary term?             |
| **Business value**    | Does it support an approved Project Falcon decision, deliverable or foreseeable implementation? |
| **Scalability**       | Can the concept be reused across countries, sectors or projects where appropriate?              |
| **Evidence**          | Can instances and relationships be supported by traceable evidence?                             |
| **Maintainability**   | Can the concept be governed without disproportionate administrative burden?                     |
| **Downstream impact** | Have EDSM fields, EKAM organisation and PWBS work packages been considered?                     |

## 11.3 New class and relationship approval

A proposed core addition shall identify the business problem, proposed term, definition, examples, parent concept, relationships, expected data fields and impact on existing records. Additions that only affect one country, sector or discipline should normally be implemented as extensions rather than changes to the enterprise core.

## 11.4 Country and sector extensions

UAE and KSA extensions may define local authority types, legal structures, registration classes, procurement mechanisms and geographic hierarchies. Sector extensions may define data-centre capacity, hospital classification, airport asset types, district-cooling plants or rail systems. Extensions shall retain the enterprise core identity, evidence and role rules.

## 11.5 Review triggers and supersession

- Approval or revision of the EKAM or EDSM exposes a conflict with the ontology.

- A country or sector workstream repeatedly requires a concept that cannot be represented clearly.

- Duplicate records, ambiguous roles or inconsistent relationship usage become material.

- A new business model or service line introduces genuinely new enterprise concepts.

- A regulatory or corporate change requires new jurisdictional classifications.

- A core term is found to be misleading, overlapping or impractical in implementation.

## 11.6 Anti-patterns

- Creating a new class for every source-specific label.

- Using free text where a controlled relationship or status is required.

- Treating a role as a separate company identity.

- Embedding current organisational charts into permanent class definitions.

- Assigning certainty to unverified intelligence because it appears in multiple copied sources.

- Building detailed equipment taxonomies before a business or engineering use case exists.

- Changing PFIDs when display names, ownership or status changes.

# 12. Downstream Manual Interfaces

## 12.1 Interface with EKAM

The EKAM shall use EOM entity classes, roles, relationships, assertions and evidence categories to define how knowledge is captured, structured, reviewed, linked and reused. It shall not redefine ontology terms.

## 12.2 Interface with EDSM

The EDSM shall translate the conceptual ontology into implementable schemas. It shall define mandatory and optional attributes, data types, primary and foreign keys, relationship tables, validation rules, controlled vocabularies and migration requirements. Where a physical design cannot implement an EOM requirement without material complexity, the issue shall be returned for architecture review rather than silently reinterpreted.

## 12.3 Interface with PWBS

The PWBS shall identify the work packages required to extend, populate, validate and maintain ontology-controlled content during UAE, KSA, sector and business-planning work. It shall also define the sequence in which country and sector extensions are developed.

## 12.4 Issue 0.1 completion statement

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Foundation Ontology Status<br />
</strong>Issue 0.1 establishes the foundation ontology and is complete for stakeholder review. It is sufficient to commence the EKAM architecture while detailed physical schemas remain deferred to the EDSM. Future EOM issues may expand controlled vocabularies and sector extensions, but shall not alter the core entity-role-relationship model without an approved architecture decision.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 13. Enterprise Domain Profiles

## 13.1 Purpose and profile rules

Domain profiles organise related ontology classes without creating separate or competing ontologies. Every profile uses the enterprise core rules for identity, roles, relationships, evidence, time and jurisdiction. A profile may define specialised child classes and preferred relationships only where these support an approved Project Falcon use case.

<img src="/mnt/data/eom04_source/media/image4.png" style="width:6.85in;height:3.88167in" alt="Image: image4.png" />

*Figure 4 - Enterprise ontology domain profiles used to organise country, sector and business extensions.*

## 13.2 Geography and jurisdiction profile

The geography and jurisdiction profile distinguishes physical location from administrative, regulatory and service boundaries. A project may be physically located in one city, subject to a municipal planning area, served by a utility territory and regulated by a separate civil-defence or sector authority. These boundaries shall be represented as separate entities and relationships rather than compressed into one location field.

| **Sub-profile**              | **Ontology rule**                                                                             |
|------------------------------|-----------------------------------------------------------------------------------------------|
| **Physical geography**       | Country, first-level administrative area, city, district, site and coordinates.               |
| **Administrative geography** | Municipality, governorate, development area and planning boundary.                            |
| **Economic geography**       | Free zone, economic zone, industrial city, concession area and investment zone.               |
| **Authority jurisdiction**   | Defined territory or activity over which an authority exercises a function.                   |
| **Utility territory**        | Service area for electricity, water, sewerage, district cooling or telecommunications.        |
| **Market region**            | Analytical grouping used for market comparison; it is not automatically a legal jurisdiction. |

## 13.3 Organisation and people profile

The organisation and people profile represents legal entities, organisational units, brands, joint ventures, consortiums, people, positions and teams. Corporate ownership and affiliation are explicit relationships. Market labels such as developer, consultant, contractor, operator or supplier are contextual roles and shall not replace the organisation class.

| **Class group**                | **Purpose**                                                                                                        |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Legal entity**               | Persistent organisation registered or constituted under a legal regime.                                            |
| **Organisational unit**        | Branch, division, department, office or business unit belonging to an organisation.                                |
| **Joint venture / consortium** | Structured collaboration represented as an organisation or arrangement according to its legal and commercial form. |
| **Brand / trading name**       | Alias or market identity linked to the legal entity that owns or uses it.                                          |
| **Person**                     | Persistent human identity with privacy and access restrictions appropriate to the use case.                        |
| **Position and team**          | Organisational context for responsibilities, approvals and public decision-maker mapping.                          |

## 13.4 Programme, project and asset profile

Programmes, projects, packages and physical assets are separate concepts. A programme may contain projects; a project may contain contract packages; a package may deliver or modify assets; and assets may contain systems and equipment. Project status and asset operational status shall not be treated as the same state.

| **Class**               | **Definition focus**                                                                             |
|-------------------------|--------------------------------------------------------------------------------------------------|
| **Programme**           | Coordinated set of projects or initiatives pursuing a strategic outcome.                         |
| **Project**             | Time-bound undertaking that creates, changes or studies an asset or service.                     |
| **Package**             | Defined scope within a project, including design, construction, supply or commissioning package. |
| **Asset**               | Persistent physical or digital item with lifecycle, ownership and operating context.             |
| **Facility / building** | Asset designed for a defined operational or occupancy purpose.                                   |
| **System / equipment**  | Functional technical objects contained within or serving an asset.                               |

## 13.5 Market, business and commercial profile

This profile supports market sizing, opportunity qualification, sales planning, contracting and financial modelling. A market opportunity may exist before a formal tender. A tender, proposal and contract are separate entities with distinct dates, parties, values, statuses and evidence.

| **Concept**              | **Use**                                                                                               |
|--------------------------|-------------------------------------------------------------------------------------------------------|
| **Market / segment**     | Analytical scope defined by geography, sector, service or client type.                                |
| **Capability / service** | What the enterprise can perform or offer; independent of current organisational structure.            |
| **Opportunity**          | Potential engagement or project pursuit that has not necessarily entered procurement.                 |
| **Tender / proposal**    | Procurement request and the response submitted by an organisation or consortium.                      |
| **Contract / package**   | Binding or controlled commercial arrangement and its defined scope.                                   |
| **Cost / fee / budget**  | Financial concepts retained as separate records where comparison, versioning or evidence is required. |

## 13.6 Regulation, standards and approvals profile

Regulations, codes, standards, guidelines, specifications, licences, registrations, permits and approvals are distinct. An authority may issue, administer, enforce or approve under a regulatory instrument. A project or organisation may be subject to several instruments with different jurisdictions, versions and effective dates.

| **Class group**            | **Distinction**                                                                          |
|----------------------------|------------------------------------------------------------------------------------------|
| **Regulatory instrument**  | Legislation, regulation, code or mandatory requirement.                                  |
| **Standard / guideline**   | Technical or professional reference that may be mandatory through adoption or contract.  |
| **Specification**          | Project, client or authority requirement applied to a defined scope.                     |
| **Licence / registration** | Permission or recognised status held by an organisation or person.                       |
| **Permit / approval**      | Decision authorising a submission, activity, construction stage, occupancy or operation. |
| **Requirement**            | Atomic obligation or condition derived from an instrument or specification.              |

## 13.7 Engineering systems, equipment and products profile

Engineering concepts are introduced at a level that supports market intelligence, scope definition and technical comparison. The enterprise core shall represent discipline, system, subsystem, equipment, product, performance requirement, design criterion, test and commissioning result. Detailed equipment and calculation ontologies are deferred until a specific engineering workflow requires them.

| **Concept**               | **Rule**                                                                                                         |
|---------------------------|------------------------------------------------------------------------------------------------------------------|
| **Discipline**            | Mechanical, electrical, fire and life safety, controls, ICT, hydraulics, structural and related technical areas. |
| **System / subsystem**    | Functional assembly serving an asset, space or process.                                                          |
| **Equipment / component** | Physical item forming part of a system.                                                                          |
| **Product / model**       | Commercially supplied product and model information, separated from installed equipment instances.               |
| **Design criterion**      | Required or adopted performance basis.                                                                           |
| **Test / result**         | Inspection, test or commissioning activity and the resulting evidence.                                           |

## 13.8 Knowledge, evidence and governance profile

Findings, assumptions, constraints, recommendations, decisions, risks, issues, actions and lessons learned shall remain distinct. Each may reference source evidence, responsible roles, dates and supersession relationships. A knowledge module assembles governed content for reuse but does not erase the underlying source or decision history.

# 14. UAE and KSA Country Extensions

## 14.1 Country extension design rules

Country extensions shall add jurisdiction-specific concepts only where the enterprise core cannot represent the required meaning. They shall not duplicate common concepts such as organisation, project, contract, authority or licence. Legal and regulatory terms shall be represented conservatively and linked to dated authoritative evidence; the ontology is not a substitute for legal advice.

<img src="/mnt/data/eom04_source/media/image5.png" style="width:6.85in;height:3.65333in" alt="Image: image5.png" />

*Figure 5 - UAE and KSA extensions add local classifications while retaining the enterprise core.*

## 14.2 UAE geographic and jurisdiction classes

| **UAE extension class**                 | **Purpose**                                                                                                      |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------------|
| **Emirate**                             | First-level UAE administrative area used for location, market analysis and authority context.                    |
| **Municipality / local authority area** | Administrative or development-control boundary associated with local approvals.                                  |
| **City / district / community**         | Physical and analytical geography below emirate level.                                                           |
| **Free zone / economic zone**           | Defined economic or regulatory zone; the zone entity is separate from its operating authority.                   |
| **Development-control area**            | Master development, special planning or property-management boundary affecting approvals or technical standards. |
| **Utility service area**                | Territory or customer boundary for electricity, water, sewerage, district cooling or telecommunications.         |
| **Civil-defence jurisdiction**          | Boundary or activity context for fire and life-safety review and approval.                                       |

## 14.3 UAE organisation, licensing and authority classes

| **UAE class**                      | **Ontology treatment**                                                                                          |
|------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| **Mainland legal entity**          | Country extension classification applied to an organisation record; not a separate role.                        |
| **Free-zone legal entity**         | Organisation classification linked to the relevant zone and registration evidence.                              |
| **Branch / representative office** | Organisational unit or legal presence linked to the parent organisation.                                        |
| **Trade / professional licence**   | Licence entity linked to holder, issuing authority, activity, jurisdiction and validity period.                 |
| **Engineering registration**       | Professional or organisational registration relevant to engineering practice.                                   |
| **Contractor classification**      | Classification or approval relevant to construction scope and tender eligibility.                               |
| **Authority organisation**         | Organisation that may hold municipality, utility, civil-defence, planning, licensing or sector-regulator roles. |
| **Local-content classification**   | Country-specific classification retained as a controlled term with period and source.                           |

## 14.4 KSA geographic and jurisdiction classes

| **KSA extension class**                     | **Purpose**                                                                                                       |
|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Region**                                  | First-level KSA administrative area used for geography, market analysis and authority context.                    |
| **Governorate**                             | Administrative geography below regional level where required by the use case.                                     |
| **Municipality / municipal area**           | Local administrative or development-control boundary.                                                             |
| **City / district**                         | Physical location and market-analysis geography.                                                                  |
| **Economic city / special economic zone**   | Defined investment or economic area linked to the responsible organisation and applicable regime.                 |
| **Industrial city / royal-commission area** | Special development or industrial jurisdiction represented separately from its operating or regulatory authority. |
| **Utility service area**                    | Territory or customer boundary for power, water, wastewater, district cooling or telecommunications.              |
| **Development / giga-programme boundary**   | Programme or master-development geography, not automatically an administrative jurisdiction.                      |

## 14.5 KSA organisation, licensing and authority classes

| **KSA class**                                     | **Ontology treatment**                                                                                       |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Foreign-investment legal presence**             | Organisation classification linked to the applicable registration and investment evidence.                   |
| **Commercial registration**                       | Registration entity or external identifier linked to a legal organisation.                                   |
| **Professional engineering registration**         | Registration held by a person or organisation and linked to scope and validity.                              |
| **Contractor classification**                     | Classification relevant to construction activity or procurement eligibility.                                 |
| **Local-content classification**                  | Controlled classification linked to programme, period, evidence and calculation method where known.          |
| **Workforce localisation classification**         | Controlled status or metric linked to the relevant organisation, activity and reporting period.              |
| **Authority organisation**                        | Organisation acting in municipal, utility, civil-defence, licensing, professional or sector-regulator roles. |
| **Royal commission / development authority role** | Contextual authority or developer role assigned to the relevant organisation and jurisdiction.               |

## 14.6 Cross-country normalisation rules

- Use enterprise classes for common meaning and country subclasses only for genuinely local distinctions.

- Retain official local terms and Arabic names as labels or aliases while mapping them to a common enterprise concept.

- Do not assume that similarly named licences, classifications or authority roles are equivalent across countries.

- Separate legal presence, professional registration, tender prequalification and project-specific approval.

- Record effective dates and source evidence because local requirements and organisational responsibilities may change.

- Use comparative categories for analysis only after the underlying country-specific records are preserved.

## 14.7 Country extension implementation priorities

| **Priority**   | **Scope**                                                                                                                                                   |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Priority 1** | Country, first-level geography, city, authority, organisation legal presence, licence and project location.                                                 |
| **Priority 2** | Free/economic zones, utility territories, professional registrations, contractor classifications and local-content terms.                                   |
| **Priority 3** | Detailed permit pathways, activity codes, profession grades and authority-specific submission objects when required by a live business or project use case. |

# 15. Target-Sector Ontology Extensions

## 15.1 Sector extension design rules

Sector extensions provide the minimum classes and controlled terms needed to identify opportunities, compare delivery experience, classify technical solutions and understand project stakeholders. A sector term shall not be introduced where an existing project, asset, system or role class can express the same meaning through attributes or relationships.

<img src="/mnt/data/eom04_source/media/image6.png" style="width:6.85in;height:3.88167in" alt="Image: image6.png" />

*Figure 6 - Target-sector profiles specialise the enterprise core without creating isolated ontologies.*

## 15.2 Data centres and mission-critical facilities

| **Data-centre concept**                 | **Definition focus**                                                                               |
|-----------------------------------------|----------------------------------------------------------------------------------------------------|
| **DataCentreCampus**                    | Multi-facility development or operational campus.                                                  |
| **DataCentreFacility**                  | Building or facility containing mission-critical IT and supporting infrastructure.                 |
| **DataHall**                            | White-space operational area containing IT equipment or allocated IT capacity.                     |
| **ITLoad / CriticalCapacity**           | Performance concept used to express installed, available, contracted or planned critical capacity. |
| **AvailabilityTarget**                  | Target resilience or service-availability classification; retain the source framework and version. |
| **CriticalPowerSystem**                 | Electrical system serving critical IT or mission-critical loads.                                   |
| **DataHallCoolingSystem**               | Cooling system serving data halls, including air and liquid cooling architectures.                 |
| **LiquidCoolingLoop / CDU**             | Sector extension for direct liquid cooling interfaces and coolant distribution units.              |
| **CommissioningLevel / IntegratedTest** | Mission-critical testing and commissioning concepts linked to scope and evidence.                  |
| **DataCentreOperator / CloudProvider**  | Contextual roles assigned to organisation entities.                                                |

## 15.3 Healthcare

| **Healthcare concept**                  | **Definition focus**                                                                                       |
|-----------------------------------------|------------------------------------------------------------------------------------------------------------|
| **HealthcareCampus**                    | Campus containing one or more healthcare facilities and shared infrastructure.                             |
| **Hospital / Clinic**                   | Healthcare facility class with service and acuity classifications.                                         |
| **ClinicalDepartment**                  | Functional clinical unit such as surgery, imaging, emergency or inpatient care.                            |
| **CriticalClinicalSpace**               | Operating theatre, isolation room, protective environment, pharmacy cleanroom or similar controlled space. |
| **MedicalGasSystem**                    | Sector-specific technical system supplying clinical gases and vacuum.                                      |
| **InfectionControlRequirement**         | Requirement or design criterion associated with pressure, filtration, airflow or segregation.              |
| **HealthcareOperator**                  | Contextual role assigned to the operating organisation.                                                    |
| **HealthAuthority / AccreditationBody** | Authority or assurance role assigned to an organisation.                                                   |

## 15.4 Airports

| **Airport concept**              | **Definition focus**                                                     |
|----------------------------------|--------------------------------------------------------------------------|
| **AirportCampus**                | Airport development and operational campus.                              |
| **Terminal**                     | Passenger-processing building and associated systems.                    |
| **AirsideAsset**                 | Runway, taxiway, apron, airside support or restricted operational asset. |
| **LandsideAsset**                | Public-access, transport, parking, commercial or support asset.          |
| **BaggageHandlingSystem**        | Sector-specific material-handling and controls system.                   |
| **Hangar / MaintenanceFacility** | Aircraft maintenance or storage facility.                                |
| **AirportOperator**              | Contextual operating role.                                               |
| **AviationAuthority**            | Regulatory or approval role linked to jurisdiction and activity.         |

## 15.5 Metro and rail

| **Rail concept**                      | **Definition focus**                                                                                      |
|---------------------------------------|-----------------------------------------------------------------------------------------------------------|
| **RailProgramme / Line**              | Programme and operational line concepts.                                                                  |
| **Station**                           | Passenger station asset, including underground, elevated or at-grade classification.                      |
| **Depot / OperationsControlCentre**   | Operational support and control assets.                                                                   |
| **Tunnel / Viaduct**                  | Civil infrastructure assets linked to line and package.                                                   |
| **RailSystemsPackage**                | Integrated package covering signalling, communications, traction, platform systems or other rail systems. |
| **TractionPowerSystem**               | Sector-specific electrical system.                                                                        |
| **StationEnvironmentalControlSystem** | Mechanical system serving station, tunnel or emergency ventilation requirements.                          |
| **RailOperator / TransportAuthority** | Contextual roles assigned to organisation entities.                                                       |

## 15.6 District cooling and central energy plants

| **District-energy concept** | **Definition focus**                                                       |
|-----------------------------|----------------------------------------------------------------------------|
| **DistrictCoolingScheme**   | Commercial and technical scheme linking production, network and customers. |
| **ProductionPlant**         | Central cooling plant asset.                                               |
| **DistributionNetwork**     | Piping network and hydraulic zones.                                        |
| **ThermalEnergyStorage**    | Storage asset or system linked to plant and operating strategy.            |
| **EnergyTransferStation**   | Customer interface or plant-side heat-exchange asset.                      |
| **CustomerConnection**      | Contractual and physical connection serving a customer asset.              |
| **ConcessionArea**          | Jurisdictional or commercial service area.                                 |
| **DistrictCoolingOperator** | Contextual role assigned to an organisation.                               |

## 15.7 Commercial, mixed-use and hospitality

| **Commercial concept**                    | **Definition focus**                                                              |
|-------------------------------------------|-----------------------------------------------------------------------------------|
| **MasterDevelopment**                     | Coordinated development containing multiple projects or assets.                   |
| **MixedUseDevelopment**                   | Development combining multiple occupancy or commercial functions.                 |
| **OfficeTower / ResidentialTower**        | Building asset classifications.                                                   |
| **RetailMall**                            | Retail and public-assembly asset.                                                 |
| **Hotel / Resort**                        | Hospitality asset with operating and brand relationships.                         |
| **CentralPlant**                          | Shared technical plant serving multiple buildings or components.                  |
| **Tenant / HotelOperator / MallOperator** | Contextual roles assigned to organisations.                                       |
| **OwnerStandard / BrandStandard**         | Specification or guideline linked to the relevant organisation and project scope. |

## 15.8 Infrastructure, industrial and government facilities

| **Infrastructure concept**               | **Definition focus**                                                                 |
|------------------------------------------|--------------------------------------------------------------------------------------|
| **InfrastructureProgramme**              | Programme delivering transport, utility or public infrastructure.                    |
| **UtilityCorridor / NetworkAsset**       | Linear or network infrastructure asset.                                              |
| **Water / WastewaterFacility**           | Treatment, pumping, storage or distribution facility.                                |
| **IndustrialFacility**                   | Manufacturing, processing, logistics or warehousing facility.                        |
| **EnergyCentre**                         | Central energy-generation or distribution facility not limited to district cooling.  |
| **GovernmentFacility**                   | Public-sector operational, administrative or service-delivery facility.              |
| **IndustrialOperator / UtilityOperator** | Contextual roles assigned to organisations.                                          |
| **ProcessRequirement**                   | Sector-specific technical or operational requirement linked to process and evidence. |

# 16. Contextual Role Catalogue

## 16.1 Role categories and assignment pattern

A role describes what an entity does within a defined context; it does not create a second identity. The role assignment shall identify the entity, role type, context, valid dates, evidence and confidence. A single organisation may hold several roles concurrently or different roles across projects and countries.

<img src="/mnt/data/eom04_source/media/image7.png" style="width:6.85in;height:3.47067in" alt="Image: image7.png" />

*Figure 7 - Contextual role assignment preserves one identity while representing several business functions.*

## 16.2 Corporate, ownership and investment roles

- Parent Company

- Subsidiary

- Affiliate

- Shareholder

- Beneficial Owner

- Investor

- Sponsor

- Financier / Lender

- Fund Manager

- Joint-Venture Partner

- Consortium Member

## 16.3 Client, developer, operator and user roles

- Owner

- Developer

- Client / Employer

- Asset Operator

- Facility Manager

- Tenant

- End User

- Concessionaire

- Master Developer

- Programme Sponsor

- Cloud Provider

- Data-Centre Operator

- Healthcare Operator

- Airport Operator

- Rail Operator

- District-Cooling Operator

## 16.4 Design, advisory and assurance roles

- Lead Consultant

- Architect

- MEP Consultant

- Mechanical Consultant

- Electrical Consultant

- Fire Engineer

- ICT / Security Consultant

- Specialist Designer

- Owner's Engineer

- Technical Advisor

- Project Management Consultant

- Cost Consultant

- Independent Reviewer

- Commissioning Authority

- Sustainability Consultant

- BIM / Digital Engineering Lead

## 16.5 Construction and delivery roles

- Main Contractor

- MEP Contractor

- Specialist Subcontractor

- Construction Manager

- Design-and-Construct Contractor

- EPCM Contractor

- Supervision Consultant

- Contract Administrator

- Commissioning Contractor

- Testing and Inspection Agency

- Systems Integrator

- Temporary Works Designer

## 16.6 Regulatory and authority roles

- Regulator

- Municipality / Planning Authority

- Utility Authority

- Civil-Defence Authority

- Licensing Authority

- Professional Registration Body

- Standards Body

- Sector Authority

- Accreditation Body

- Inspection Authority

## 16.7 Supply-chain and service roles

- Manufacturer / OEM

- Distributor

- Supplier

- Equipment Vendor

- Service Provider

- Maintenance Provider

- Authorised Service Agent

- Rental Provider

- Logistics Provider

- Technology Provider

- Software Provider

## 16.8 Commercial and procurement roles

- Procuring Entity

- Tenderer / Bidder

- Prime Consultant

- Subconsultant

- Prime Contractor

- Subcontractor

- Nominated Supplier

- Framework Supplier

- Preferred Vendor

- Commercial Advisor

- Insurance Provider

- Legal Advisor

## 16.9 Role assignment minimum information

| **Information**        | **Rule**                                                                                  |
|------------------------|-------------------------------------------------------------------------------------------|
| **Entity PFID**        | Persistent identity of the organisation or person performing the role.                    |
| **Role term**          | Approved role from the controlled role register.                                          |
| **Context**            | Project, contract, asset, organisation, jurisdiction or market in which the role applies. |
| **Valid from / to**    | Dates or best-known time boundaries.                                                      |
| **Status**             | Proposed, announced, appointed, active, completed, terminated, superseded or unknown.     |
| **Evidence**           | Source or evidence item supporting the assignment.                                        |
| **Confidence**         | High, medium or low assessment consistent with the evidence vocabulary.                   |
| **Notes / qualifiers** | Scope limitation, package, shareholding percentage, territory or other necessary context. |

# 17. Relationship Constraints and Qualifiers

## 17.1 Relationship instance requirements

A material relationship instance shall identify its subject, relationship type, object, context, valid time, source and confidence. Where a relationship carries commercial value, ownership percentage, package scope, territory or capacity, those are qualifiers on the relationship rather than attributes of either entity alone.

## 17.2 Direction and inverse relationships

| **Forward**    | **Inverse**   | **Typical direction**                                                   |
|----------------|---------------|-------------------------------------------------------------------------|
| **owns**       | ownedBy       | Organisation -\> organisation or asset                                  |
| **develops**   | developedBy   | Organisation -\> project or asset                                       |
| **operates**   | operatedBy    | Organisation -\> asset or system                                        |
| **designs**    | designedBy    | Organisation/person -\> project, package, system or document            |
| **constructs** | constructedBy | Organisation -\> project, package or asset                              |
| **supplies**   | suppliedBy    | Organisation -\> product, equipment, service or project                 |
| **regulates**  | regulatedBy   | Authority-role entity -\> activity, organisation, asset or jurisdiction |
| **supports**   | supportedBy   | Evidence item -\> assertion, finding or recommendation                  |

## 17.3 Domain and range constraints

Each controlled relationship shall define allowed subject and object classes. These constraints prevent statements such as a project manufacturing equipment or a city being party to a contract unless the specific use case has been modelled deliberately. Extensions may narrow the permitted classes but shall not silently broaden a core relationship.

## 17.4 Cardinality guidance

| **Pattern**               | **Guidance**                                                                                                |
|---------------------------|-------------------------------------------------------------------------------------------------------------|
| **One-to-one**            | Use only where the real-world relationship is intrinsically singular for the stated time and context.       |
| **One-to-many**           | Typical for a parent organisation with subsidiaries or a project containing packages.                       |
| **Many-to-many**          | Typical for projects with multiple consultants, contractors, authorities, standards or suppliers.           |
| **Qualified cardinality** | Use context, package, share percentage, jurisdiction or valid time to distinguish concurrent relationships. |
| **Unknown cardinality**   | Do not infer exclusivity from incomplete sources; record known relationships and verification status.       |

## 17.5 Relationship qualifiers

- Contract or package scope

- Jurisdiction or territory

- Ownership or investment percentage

- Appointment status

- Award value or commercial value

- Capacity or quantity

- Exclusive / non-exclusive status

- Source-specific role label

- Valid-from and valid-to dates

- Confidence and verification status

## 17.6 Temporal validity and succession

Appointments, ownership, operating responsibility, licences, project statuses and supplier relationships may change. The earlier relationship shall remain in history with a valid-to date. Replacement, novation, acquisition or succession shall be recorded as an event and explicit relationship rather than by overwriting the earlier record.

## 17.7 Evidence and confidence

The evidence for a relationship shall be assessed independently from the confidence in the identity of the entities. An organisation may be confidently identified while its reported role on a project remains uncertain. Contradictory evidence shall be retained and linked rather than removed to produce a single convenient narrative.

## 17.8 Invalid relationship patterns

- Using an organisation name as a relationship instead of a typed predicate.

- Recording a role without a context.

- Treating an announced intention as an active appointment.

- Treating one project award as evidence of an enterprise-wide preferred-supplier relationship.

- Using a current corporate structure to overwrite historical ownership.

- Assigning an approval relationship without identifying the submission, activity, jurisdiction or date.

- Inferring exclusivity because only one consultant or contractor is publicly known.

# 18. Competency Questions and Practical Use Cases

## 18.1 Purpose

Competency questions are business and engineering questions that the ontology should be capable of representing and answering once populated with sufficient evidence. They are not promises that all information is currently available. They test whether the ontology contains the necessary concepts, relationships and context before the EDSM and country intelligence databases are developed.

<img src="/mnt/data/eom04_source/media/image8.png" style="width:6.85in;height:3.47067in" alt="Image: image8.png" />

*Figure 8 - Competency questions connect business decisions to ontology terms, evidence and reproducible answers.*

## 18.2 Market-entry and country questions

- Which legal-presence, registration and licence concepts must be tracked for consultancy, supervision and design-and-construct business models in each country?

- Which authorities, utility territories and development-control jurisdictions apply to a target project location?

- Which target sectors and cities contain the strongest identifiable project pipelines?

- Which country-specific classifications cannot be compared directly and require a normalised analytical category?

## 18.3 Client, ownership and relationship questions

- Which target organisations are owners, developers, operators, investors or clients for relevant projects?

- Which organisations share a parent, affiliate, investment or management relationship that could support market access?

- Which consultants, contractors and suppliers have recurring relationships with a target client or developer?

- Which public decision-makers or organisational positions are associated with procurement, engineering or asset operations, based only on appropriate and lawful sources?

## 18.4 Project pipeline and procurement questions

- Which projects are announced, in design, procurement, construction, commissioning or operation?

- Which packages are likely to require MEP design, supervision, construction or commissioning services?

- Which appointments and awards are verified, and which remain inferred or unconfirmed?

- Which procurement route, framework, prequalification or consortium structure applies to an opportunity?

## 18.5 Regulatory and standards questions

- Which authority roles and jurisdictions apply to a proposed service or project?

- Which regulations, codes, standards and client specifications apply, and for what version and effective period?

- Which licences, registrations, contractor classifications or approvals are required or commercially expected?

- Which evidence supports the conclusion and what uncertainty remains?

## 18.6 Commercial and business-model questions

- Which opportunities suit consultancy, construction supervision, owner's engineering, commissioning or turnkey MEP delivery?

- Which organisations could act as local partners, joint-venture members, subconsultants, subcontractors or preferred suppliers?

- Which project values, fee benchmarks, contract forms and payment terms are linked to comparable engagements?

- Where do ownership, client, operator and procurement roles sit within a corporate group?

## 18.7 Technical and sector questions

- Which data-centre projects use air cooling, chilled-water cooling, district cooling or direct liquid cooling?

- Which facilities require mission-critical commissioning, integrated systems testing or specialist reliability assurance?

- Which healthcare, airport, rail or district-energy assets align with the enterprise capability profile?

- Which equipment manufacturers, distributors and service providers have relevant products and local support relationships?

## 18.8 Ontology sufficiency tests

| **Test**              | **Question**                                                                                          |
|-----------------------|-------------------------------------------------------------------------------------------------------|
| **Representability**  | Can every entity, role and relationship in the question be represented without free-text workarounds? |
| **Traceability**      | Can each answer remain linked to sources, dates, jurisdiction and confidence?                         |
| **Comparability**     | Can UAE and KSA records be compared without erasing local distinctions?                               |
| **Temporal accuracy** | Can appointments, ownership, project status and requirements change without overwriting history?      |
| **Scalability**       | Can the same structure be reused for future countries and sectors?                                    |
| **Practicality**      | Can a small team populate and maintain the required information?                                      |

## 18.9 Issue 0.2 completion statement

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Country, Sector and Role Extension Status<br />
</strong>Issue 0.2 establishes the practical country, sector and role extension model needed to proceed with the EKAM and to define the initial EDSM schemas. It is sufficient for stakeholder review and for preparation of the detailed data model. Further discipline-level ontology shall be deferred until a live engineering or intelligence use case demonstrates the requirement.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 19. Controlled Class Definition Standard

## 19.1 Purpose and scope

This chapter defines the minimum semantic information required before a concept may be admitted as a controlled ontology class. It applies to enterprise, country and sector classes. It does not define physical database columns, user-interface fields or software implementation details; those matters belong to the EDSM and future application specifications.

<img src="/mnt/data/eom04_source/media/image9.png" style="width:6.85in;height:4.01867in" alt="Image: image9.png" />

*Figure 9 - Minimum components of a controlled ontology class definition.*

## 19.2 Class definition record

| **Definition element**      | **Requirement**                                                                                 |
|-----------------------------|-------------------------------------------------------------------------------------------------|
| **Class identifier**        | Persistent ontology identifier or approved class code. It shall not be reused after retirement. |
| **Preferred name**          | Unique enterprise label using approved naming conventions.                                      |
| **Definition**              | Positive statement of meaning that enables consistent classification.                           |
| **Scope note**              | Business context, intended uses and material limitations.                                       |
| **Exclusions**              | Nearby concepts that shall not be classified as this class.                                     |
| **Parent class**            | Approved broader concept under which the class is specialised.                                  |
| **Class nature**            | Abstract, concrete, contextual, external-reference or controlled classification concept.        |
| **Applicable contexts**     | Countries, sectors, workstreams or use cases for which the class is approved.                   |
| **Permitted relationships** | Principal relationship types used by instances of the class.                                    |
| **Governance**              | Owner, status, evidence, issue, effective date, review triggers and supersession information.   |

## 19.3 Parent-child and specialisation rules

- A child class shall inherit the essential meaning of its parent and add a genuine distinguishing condition.

- A child class shall not exist solely to reproduce a report heading, folder name, temporary market segment or one organisation's internal terminology.

- Multiple inheritance shall be avoided in the foundation ontology. Where several contexts apply, use classifications or relationships unless a reviewed semantic need justifies otherwise.

- Abstract classes organise meaning and shall not receive direct instance records. Concrete classes may receive instances.

- Country and sector specialisations shall preserve a mapping to the enterprise parent so that cross-country and cross-sector analysis remains possible.

## 19.4 Class naming and code rules

| **Rule**           | **Requirement**                                                                                                   |
|--------------------|-------------------------------------------------------------------------------------------------------------------|
| **Preferred name** | Singular noun or noun phrase, concise and unambiguous.                                                            |
| **Code**           | Short stable code used in controlled registers; code changes require migration review.                            |
| **Capitalisation** | PascalCase for technical class names; title case for human-readable preferred labels.                             |
| **Abbreviations**  | Permitted only where widely recognised or formally controlled; full preferred name remains authoritative.         |
| **Country prefix** | Used only when the concept is genuinely country-specific, not merely located in that country.                     |
| **Sector prefix**  | Used only where required to distinguish meaning from an enterprise concept.                                       |
| **Reserved terms** | Project Falcon document codes, PFIDs and publication classifications shall not be reused as ontology class codes. |

## 19.5 Definition quality tests

- Necessity: the class supports an approved competency question, business decision or downstream control.

- Uniqueness: the meaning is not already represented by an existing class, role, classification or relationship.

- Clarity: independent users can reach the same classification decision from the definition and exclusions.

- Stability: the concept is expected to remain useful beyond one project, source or reporting cycle.

- Evidence: authoritative or sufficiently reliable sources support the meaning where it is jurisdictional or technical.

- Maintainability: ownership and review triggers can be assigned without disproportionate administration.

## 19.6 Class lifecycle and retirement

A class progresses through proposed, reviewed, approved, deprecated and retired states. Deprecation prevents new use while retaining historical records. Retirement shall not delete prior instances or silently reclassify them. The approved change shall state the replacement class, mapping rule and migration treatment, or explain why no replacement exists.

## 19.7 Class-definition minimum acceptance criteria

| **Disposition**                 | **Acceptance rule**                                                                                                          |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **Mandatory before approval**   | Identifier, preferred name, definition, parent, scope, exclusions, owner and at least one approved use case.                 |
| **Conditional before approval** | Country/sector mapping, permitted relationships, controlled terms and evidence where relevant.                               |
| **May be deferred**             | Detailed attributes, user-interface presentation and physical storage design, provided no ambiguity results.                 |
| **Reject**                      | Duplicate concept, role masquerading as class, source-specific label without stable meaning, or class with no practical use. |

# 20. Controlled Relationship Definition Standard

## 20.1 Purpose

Relationships carry much of the business meaning in Project Falcon. This chapter defines the minimum controls required to introduce and use a relationship type consistently across market intelligence, project, regulatory, commercial and technical knowledge.

<img src="/mnt/data/eom04_source/media/image10.png" style="width:6.85in;height:3.79033in" alt="Image: image10.png" />

*Figure 10 - A controlled relationship definition separates semantic rules from individual relationship assertions.*

## 20.2 Relationship definition record

| **Definition element**       | **Requirement**                                                                                     |
|------------------------------|-----------------------------------------------------------------------------------------------------|
| **Relationship ID and name** | Stable code and preferred active-voice verb phrase.                                                 |
| **Definition**               | Meaning of the relationship and material exclusions.                                                |
| **Domain**                   | Permitted subject class or approved class family.                                                   |
| **Range**                    | Permitted object class or approved class family.                                                    |
| **Inverse**                  | Approved inverse relationship where one is meaningful.                                              |
| **Characteristics**          | Directed, symmetric, transitive, functional or otherwise constrained, where explicitly approved.    |
| **Cardinality guidance**     | Expected minimum and maximum occurrences where this is a semantic rule rather than database design. |
| **Required qualifiers**      | Role, scope, package, jurisdiction, ownership percentage, value, status or other context.           |
| **Temporal rule**            | Whether valid-from, valid-to or event dates are mandatory.                                          |
| **Evidence rule**            | Minimum source and confidence requirements for material assertions.                                 |
| **Derivation rule**          | Whether the relationship may be inferred or must be directly asserted.                              |
| **Governance**               | Owner, version, status, review trigger and supersession record.                                     |

## 20.3 Direction, inverse and symmetry

Relationship names shall be written from subject to object. The inverse shall be separately named where it improves query clarity, but the inverse does not create a second independent fact. Symmetric relationships shall be used sparingly and only where reversing the entities does not change meaning. Transitivity shall never be assumed solely because it appears intuitive.

| **Example**          | **Rule**                                                                                                                    |
|----------------------|-----------------------------------------------------------------------------------------------------------------------------|
| **owns / ownedBy**   | Directed inverse pair. Ownership of a parent organisation does not automatically imply ownership of every project or asset. |
| **affiliatedWith**   | Symmetric only where the relationship intentionally carries no direction or control implication.                            |
| **partOf / hasPart** | Directed inverse pair; transitivity may be permitted for containment but shall be constrained by class and context.         |
| **appointedAs**      | Directed contextual relationship requiring role, scope, appointing party and time.                                          |
| **compliesWith**     | Directed relationship that does not imply approval unless an approval decision is separately recorded.                      |

## 20.4 Domain, range and role constraints

- Domain and range shall be broad enough to support valid use but narrow enough to reject category errors.

- Contextual roles shall be represented by a role assignment or qualified relationship, not by changing the base class of the organisation or person.

- A relationship between organisations shall not be used when the actual assertion concerns a project, package, contract, asset or position.

- Country and sector extensions may narrow permitted classes but shall not contradict the enterprise definition.

## 20.5 Cardinality and uniqueness

Cardinality guidance expresses semantic expectations, not a physical database constraint. One project may have several owners, consultants, contractors or operators across time and scope. A relationship shall be treated as unique only after its context, valid period, scope and qualifiers are considered. Apparent duplicates may represent separate packages, stages or appointments.

## 20.6 Qualifiers, time and evidence

Material relationships shall carry the context necessary to avoid misleading conclusions. Ownership may require percentage and ownership date; appointment may require role, package, stage and contract period; approval may require approval type, authority, submission and date; supply may require product, package and delivery scope. Evidence is linked to the relationship assertion, not only to the participating entities.

## 20.7 Asserted and derived relationships

| **Assertion type**       | **Control**                                                                                                                                      |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Asserted**             | Directly supported by an identified source or approved internal record.                                                                          |
| **Derived**              | Calculated or inferred from approved rules and traceable source assertions.                                                                      |
| **Assumed**              | Working relationship used for analysis but not verified; shall be visibly distinguished and time-limited.                                        |
| **Prohibited inference** | A relationship that shall not be inferred, including preferred-supplier status from a single project or approval from a statement of compliance. |

## 20.8 Relationship retirement and reinterpretation

A relationship definition may be deprecated where its meaning is ambiguous or replaced. Existing relationship instances shall retain their original semantic version or be migrated through an approved mapping. A revised definition shall not retroactively change the meaning of historical assertions without an explicit migration decision.

# 21. Properties, Classifications and Measurement Concepts

## 21.1 Boundary with the EDSM

The ontology defines the meaning and governance of properties, classifications and measurements. The EDSM will define physical fields, data types, constraints, tables, graph structures and exchange formats. Accordingly, this chapter states what information means and when it is required, not how a software system stores it.

## 21.2 Intrinsic and contextual properties

| **Property category**       | **Ontology treatment**                                                                                                        |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| **Intrinsic property**      | Describes the entity independent of a specific relationship, such as legal name or equipment model designation.               |
| **Contextual property**     | Applies only within a role, relationship, project, jurisdiction or time period, such as project role or local classification. |
| **Derived property**        | Calculated from other governed values and linked to method and inputs.                                                        |
| **Observed property**       | Measured, inspected or reported for a defined time and method.                                                                |
| **Declared property**       | Provided by an organisation or source but not independently verified.                                                         |
| **Administrative property** | Supports governance, access, status, ownership and lifecycle rather than business meaning.                                    |

## 21.3 Identity, names and external identifiers

- PFID is the persistent enterprise identity; names and external identifiers are attributes or linked identifier records.

- Legal names, trading names, brands, former names, Arabic names and transliterations shall remain distinguishable.

- External identifiers shall record issuing system, jurisdiction, identifier type, validity and source where applicable.

- An identifier match is evidence of possible identity, not automatic proof that two records represent the same entity.

## 21.4 Status and classification concepts

Statuses describe lifecycle condition; classifications place an entity within an approved analytical or regulatory category. They shall not be conflated. A project may be active while its procurement status is tendering and its evidence status is unverified. Country-specific classifications shall retain the issuing authority or methodology and applicable date.

## 21.5 Dates, periods and temporal precision

| **Temporal concept** | **Definition**                                                                           |
|----------------------|------------------------------------------------------------------------------------------|
| **Effective date**   | Date from which a rule, status, classification or relationship is valid.                 |
| **Recorded date**    | Date on which Project Falcon captured the information.                                   |
| **Published date**   | Date stated by the source.                                                               |
| **Observed date**    | Date of measurement, inspection or confirmed event.                                      |
| **Valid period**     | Start and end of the assertion's validity where known.                                   |
| **Date precision**   | Exact date, month, quarter, year or estimated period; precision shall not be overstated. |

## 21.6 Quantities, units and currencies

A quantity consists of value, unit, measurement concept, time or operating condition where relevant, and source. Capacity values shall distinguish thermal, electrical, IT, contractual, installed, available and planned capacity. Financial values shall record currency, price basis, tax basis, date, escalation basis and whether the value is actual, estimated or announced.

## 21.7 Provenance, confidence and verification

Provenance is attached at the level necessary to reproduce a material conclusion. Confidence does not replace source information. It summarises the reviewer's assessment of source authority, corroboration, recency, ambiguity and consistency. Verification status records whether the assertion has been checked against the applicable review requirement.

## 21.8 Unknown, unavailable, estimated and not applicable

| **State**              | **Meaning**                                                                             |
|------------------------|-----------------------------------------------------------------------------------------|
| **Unknown**            | The value exists conceptually but is not known.                                         |
| **Unavailable**        | The value may be known externally but is not accessible or disclosed.                   |
| **Not yet determined** | The value will be established through a future process or project stage.                |
| **Estimated**          | A value has been derived or approximated; method, basis and uncertainty are required.   |
| **Not applicable**     | The property does not apply to the entity or context.                                   |
| **Conflicting**        | Credible sources disagree; both evidence sets and the unresolved conflict are retained. |

## 21.9 Multilingual terminology and transliteration

English may be used as the working enterprise language, but official Arabic names and terms shall be retained where material. Transliteration shall not replace the official-language label. Country vocabularies may include recognised English equivalents, local preferred forms and search aliases, each with language and source metadata.

# 22. Ontology Validation and Quality Assurance

## 22.1 Quality objectives

Ontology quality is judged by its ability to support reliable business and engineering decisions with proportionate administrative effort. Completeness alone is not the objective. The ontology shall be coherent, traceable, maintainable and sufficient for the approved competency questions.

<img src="/mnt/data/eom04_source/media/image11.png" style="width:6.85in;height:3.74467in" alt="Image: image11.png" />

*Figure 11 - Validation progresses from structural checks to practical business usefulness and release approval.*

## 22.2 Structural validation

- Every approved class and relationship has a unique identifier, preferred name, definition, owner and status.

- Parent classes, domains, ranges and referenced controlled terms exist and are approved.

- No retired identifier or code is reused.

- Mandatory definition elements are present and internally consistent.

- Country and sector extensions map to an enterprise parent or approved extension point.

## 22.3 Semantic validation

- Definitions are non-circular, materially distinct and sufficiently precise for independent classification.

- Roles are not represented as permanent entity types unless they have independent identity.

- Relationships do not collapse several meanings into one generic term.

- Class distinctions are based on meaning, not merely source format or report structure.

- Derived conclusions cannot be mistaken for source assertions.

## 22.4 Contextual, temporal and jurisdictional validation

Validation shall test whether the assertion is valid for the stated country, jurisdiction, sector, project stage and time. A valid UAE licence concept may be inapplicable in KSA; a project role may have ended; an authority responsibility may have transferred; and a standard edition may have been superseded. Context is therefore part of meaning, not optional metadata.

## 22.5 Evidence and provenance validation

| **Impact level** | **Evidence expectation**                                                                            |
|------------------|-----------------------------------------------------------------------------------------------------|
| **Critical**     | Authoritative evidence or documented internal approval required before publication or decision use. |
| **High**         | Primary or strong secondary evidence and corroboration expected.                                    |
| **Moderate**     | Reliable source with reasonable context; disclose material uncertainty.                             |
| **Low**          | Exploratory record permitted only when clearly marked and excluded from decisive conclusions.       |
| **Rejected**     | No identifiable source, materially contradictory evidence or definition that cannot be reproduced.  |

## 22.6 Duplicate and identity resolution

Potential duplicates shall be investigated using names, identifiers, jurisdiction, ownership, addresses, websites, project context and source evidence. Records shall not be merged solely on name similarity. Where identity remains uncertain, retain separate records linked by a potentialSameAs relationship or equivalent review status until resolved.

## 22.7 Competency-question validation

A release shall demonstrate that priority competency questions can be answered using controlled entities, roles, relationships and evidence without undocumented interpretation. Failure may indicate a missing class, relationship, qualifier or vocabulary term, but the preferred correction is the smallest change that resolves the business need.

## 22.8 Severity, disposition and waiver

| **Severity** | **Required disposition**                                                                                                 |
|--------------|--------------------------------------------------------------------------------------------------------------------------|
| **Critical** | Creates materially false identity, legal, regulatory, financial or technical meaning. Must be corrected before release.  |
| **Major**    | Prevents a priority competency question or causes inconsistent classification. Correct or formally defer before release. |
| **Moderate** | Reduces clarity, completeness or maintainability but does not invalidate core decisions. Correct in planned update.      |
| **Minor**    | Editorial, naming or non-material consistency issue. May be bundled with routine maintenance.                            |
| **Waiver**   | Time-limited approval to release with a known issue, owner, risk statement and closure date.                             |

## 22.9 Validation record

A validation record shall identify the item tested, applicable rule, result, evidence, reviewer, date, severity, disposition and follow-up action. The EDSM may later specify the physical representation of these records. The EOM requires only that the assurance trail remains reproducible and linked to the released ontology version.

# 23. Change, Versioning, Deprecation and Migration

## 23.1 Change categories

| **Change type** | **Definition**                                                                                  |
|-----------------|-------------------------------------------------------------------------------------------------|
| **Editorial**   | Clarifies wording without changing meaning.                                                     |
| **Additive**    | Introduces a new class, relationship, term or approved extension.                               |
| **Restrictive** | Narrows permitted meaning, domain, range or use.                                                |
| **Semantic**    | Changes the meaning of an existing item and therefore requires impact and migration assessment. |
| **Deprecation** | Prevents future use while retaining historical records.                                         |
| **Retirement**  | Removes an item from active use after migration or formal closure.                              |
| **Emergency**   | Addresses an immediate material error or regulatory/business risk under accelerated review.     |

## 23.2 Change lifecycle

<img src="/mnt/data/eom04_source/media/image12.png" style="width:6.85in;height:3.74467in" alt="Image: image12.png" />

*Figure 12 - Controlled ontology changes include impact assessment, migration preparation and post-release monitoring.*

Every material change shall state the business need, affected concepts, competency questions, records, documents and downstream manuals. Approval authority is proportionate to impact. Changes that affect country-specific legal or regulatory meaning require review by an appropriately competent person and dated evidence.

## 23.3 Backward compatibility

- Additive changes should preserve existing meaning and identifiers wherever practicable.

- Editorial improvements shall not alter historical interpretation.

- Restrictive or semantic changes shall identify affected records and queries.

- Published documents and analyses shall remain reproducible against the ontology version used at issue.

- A later preferred term may supersede a label without replacing the underlying persistent class identity where meaning remains equivalent.

## 23.4 Migration planning

| **Migration element** | **Requirement**                                                             |
|-----------------------|-----------------------------------------------------------------------------|
| **Source item**       | Class, relationship, term or version being changed.                         |
| **Target item**       | Approved replacement or revised interpretation.                             |
| **Affected records**  | Population requiring review, conversion or retention under legacy version.  |
| **Mapping rule**      | One-to-one, split, merge, reclassification, manual review or no migration.  |
| **Validation**        | Checks proving that migrated records retain intended meaning.               |
| **Rollback**          | Method for restoring the prior baseline if material defects are discovered. |
| **Communication**     | Affected documents, owners, users and downstream systems to be notified.    |

## 23.5 Deprecation and supersession

Deprecated items remain visible with a reason, replacement and effective date. New records shall not use them unless an approved legacy exception applies. Supersession may apply to labels, classes, relationships or vocabularies; it shall not erase prior source evidence or released interpretations.

## 23.6 Emergency change

An emergency change may be used where continued use of an ontology item creates a material regulatory, legal, safety, financial or strategic risk. The change may be released under accelerated approval, but it shall record the reason, temporary controls, affected items and a date for full retrospective review.

## 23.7 Version and release identification

Development issues use the controlled issue sequence established by the MDR. Revision 0 establishes the first approved ontology baseline. Subsequent revisions shall identify semantic changes, compatibility impact, migration requirements and affected competency questions. Individual classes and relationships may also carry effective versions where their meaning changes independently of the manual issue.

## 23.8 Change record minimum information

- Change ID and requested date.

- Requester, owner and approving authority.

- Business justification and alternatives considered.

- Affected ontology items, records, documents and queries.

- Risk, compatibility and migration assessment.

- Decision, effective date and implementation owner.

- Validation result and closure evidence.

# 24. Revision 0 Preparation and Implementation Priorities

## 24.1 Issue 0.3 outcomes

The detailed-register and validation package completes the semantic control layer incorporated into Revision 0. The manual now defines the foundation model, enterprise domains, UAE/KSA extensions, target-sector extensions, contextual roles, relationship constraints, competency questions, class and relationship definition standards, ontology-level property rules, validation and change governance.

<img src="/mnt/data/eom04_source/media/image13.png" style="width:6.85in;height:3.74467in" alt="Image: image13.png" />

*Figure 13 - Revision 0 readiness depends on semantic sufficiency, governance, validation and clear downstream interfaces.*

## 24.2 Minimum viable ontology for implementation

| **Capability**              | **Revision 0 minimum**                                                                                         |
|-----------------------------|----------------------------------------------------------------------------------------------------------------|
| **Identity and naming**     | PFID principles, preferred labels, aliases and external identifiers.                                           |
| **Foundation classes**      | Geography, organisation, person, project, asset, commercial, regulatory, technical and knowledge classes.      |
| **Country extensions**      | Minimum UAE and KSA jurisdiction, licence, registration and classification concepts.                           |
| **Sector extensions**       | Priority data-centre, healthcare, airport, rail, district-cooling, commercial and infrastructure classes.      |
| **Contextual roles**        | Owner, client, developer, operator, consultant, contractor, regulator, supplier and commercial roles.          |
| **Relationships**           | Ownership, control, location, appointment, delivery, compliance, supply, evidence and knowledge relationships. |
| **Controlled vocabularies** | Status, evidence, confidence, project stage, source authority and key business classifications.                |
| **Validation**              | Structural, semantic, contextual, evidence and competency-question rules.                                      |
| **Change control**          | Addition, deprecation, migration, supersession and release controls.                                           |

## 24.3 Deliberately deferred detail

- Physical database schemas, data types, indexing, graph implementation and exchange formats - EDSM scope.

- Document chunking, retrieval, knowledge-module assembly and publication architecture - EKAM scope.

- Detailed work packages, resource sequencing and production schedule - PWBS scope.

- Full engineering discipline ontologies for every HVAC, electrical, fire, hydraulic, ICT and controls component until a live workflow requires them.

- Exhaustive legal or authority taxonomies before country research establishes the verified local requirements.

- Application-specific user-interface fields and automation logic.

## 24.4 Revision 0 readiness gates

| **Gate**                           | **Acceptance criterion**                                                                         |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| **Gate 1 - Semantic integrity**    | No unresolved critical definition, duplication or identity defects.                              |
| **Gate 2 - Business sufficiency**  | Priority competency questions are answerable or have documented, non-blocking gaps.              |
| **Gate 3 - Country readiness**     | Minimum UAE and KSA extension concepts are approved for initial research population.             |
| **Gate 4 - Sector readiness**      | Priority sector profiles support project and stakeholder classification.                         |
| **Gate 5 - Governance readiness**  | Owners, change rules, validation requirements and controlled registers are established.          |
| **Gate 6 - Interface readiness**   | EKAM, EDSM and PWBS dependencies and exclusions are explicit.                                    |
| **Gate 7 - Publication readiness** | TOC, registers, terminology, cross-references and issue records are consolidated and QA checked. |

## 24.5 Implementation sequence after Revision 0

- Populate the first controlled country, authority, organisation, project and source records from verified UAE and KSA research.

- Test priority competency questions against real market-intelligence records.

- Record gaps as controlled ontology change requests rather than expanding classes pre-emptively.

- Use EKAM to govern knowledge modules, retrieval and publication relationships.

- Use EDSM to define physical schemas and exchange structures for the approved semantic model.

- Use PWBS to schedule population, review, business-plan and market-intelligence work packages.

## 24.6 Issue 0.3 completion statement

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Semantic Control Layer Status<br />
</strong>The Enterprise Ontology Manual has been consolidated into Revision 0 and is issued for approval. The detailed registers provide a controlled starting point, not an instruction to populate every possible class before market work begins. Revision 0 shall preserve the business-first, minimum-sufficient approach and record remaining gaps without delaying UAE and KSA implementation.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 25. Ontology Implementation Profiles

## 25.1 Purpose

Implementation profiles convert the enterprise ontology into bounded, practical subsets for a defined business use. They prevent every user, report or application from attempting to implement the entire ontology while still preserving a common identity, relationship and evidence model.

## 25.2 Profile conformance principle

A profile is conformant when it reuses the approved enterprise classes and relationships, declares its required and optional concepts, identifies any authorised extensions and satisfies the minimum evidence and validation rules applicable to its decision context. A profile shall not redefine a foundation concept merely to suit a local spreadsheet, report or software tool.

<img src="/mnt/data/eom04_source/media/image14.png" style="width:6.7in;height:3.27229in" alt="Image: image14.png" />

*Figure 14 - Approved implementation profiles reuse the enterprise core and add only the concepts required for their business context.*

## 25.3 Core identity profile

The Core Identity Profile is mandatory for every implementation. It provides persistent identity, names and aliases, entity type, contextual roles, jurisdiction, temporal validity, evidence, confidence and lifecycle status. It is the minimum mechanism required to prevent duplicate organisations, projects, authorities, standards and assets across the UAE and KSA libraries.

| **Required component**    | **Minimum requirement**                                                     | **Business purpose**                                          |
|---------------------------|-----------------------------------------------------------------------------|---------------------------------------------------------------|
| **Persistent identity**   | One PFID or approved external identity key per controlled entity.           | Supports deduplication and cross-document reuse.              |
| **Entity classification** | Approved foundation class and lifecycle status.                             | Provides stable semantic meaning.                             |
| **Name and aliases**      | Preferred name plus verified aliases and multilingual forms where relevant. | Supports retrieval across English and Arabic source material. |
| **Contextual role**       | Role assignment with jurisdiction and effective period where applicable.    | Distinguishes what an entity is from what it does.            |
| **Evidence**              | At least one traceable evidence item for material assertions.               | Maintains auditability and confidence.                        |

## 25.4 Country intelligence profile

The Country Intelligence Profile extends the core with countries, emirates or provinces, cities, free zones, authorities, professional registrations, licensing regimes, local-content classifications and country-specific project stages. The UAE and KSA profiles shall share normalised enterprise concepts while retaining the local terminology required for accurate regulatory and commercial analysis.

## 25.5 Sector intelligence profile

The Sector Intelligence Profile adds facility type, operating model, capacity measures, technical systems, applicable standards, delivery roles and sector-specific milestones. A data-centre profile may require IT load, resilience target and cooling topology; a district-cooling profile may require plant capacity, network status, concession area and operator role. These additions specialise the enterprise core without creating isolated sector silos.

## 25.6 Business planning profile

The Business Planning Profile connects market entities to service offerings, business models, capabilities, cost categories, revenue assumptions, risks, opportunities and decisions. It supports comparison of consultancy, construction-supervision and turnkey design-and-construction options without converting the ontology into a financial model.

## 25.7 Minimum conformance levels

| **Level** | **Designation**  | **Minimum capability**                                                              | **Permitted use**                                            |
|-----------|------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------|
| **L0**    | Identification   | Persistent identity, preferred name and entity class.                               | Temporary capture and intake only.                           |
| **L1**    | Contextual       | L0 plus roles, jurisdiction, status and key relationships.                          | Controlled registers and descriptive reporting.              |
| **L2**    | Evidence-linked  | L1 plus evidence, source date, confidence and temporal validity.                    | Market intelligence and regulatory analysis.                 |
| **L3**    | Decision-support | L2 plus tested competency questions, approved derivation rules and quality metrics. | Business planning, prioritisation and AI-assisted retrieval. |

## 25.8 Profile selection and extension

- Select the smallest profile that satisfies the approved business use and decision risk.

- Add an existing country or sector extension before proposing a new class or relationship.

- Record profile-specific mandatory fields in the EDSM rather than creating duplicate ontology concepts.

- Escalate semantic gaps through the approved ontology change process.

- Reassess profile sufficiency when a competency question cannot be answered from evidence-linked records.

# 26. External Mapping and Crosswalk Rules

## 26.1 Purpose

Project Falcon will consume terminology and identifiers from government authorities, international standards, industry databases, clients, suppliers and market-intelligence sources. Controlled crosswalks preserve interoperability without allowing external classifications to silently redefine the Falcon ontology.

<img src="/mnt/data/eom04_source/media/image15.png" style="width:6.7in;height:3.15393in" alt="Image: image15.png" />

*Figure 15 - External terms are assessed, crosswalked and governed before being associated with an approved Falcon concept.*

## 26.2 Mapping types

| **Mapping type** | **Meaning**                                                                | **Use condition**                                                     |
|------------------|----------------------------------------------------------------------------|-----------------------------------------------------------------------|
| **Exact**        | The external concept has the same intended meaning and scope.              | Use only where definitions and boundaries are materially equivalent.  |
| **Close**        | The concepts are substantially similar but differ in a documented respect. | Use with a mapping note and no automatic substitution.                |
| **Broader**      | The external concept contains the Falcon concept plus additional scope.    | Use for hierarchical retrieval, not identity.                         |
| **Narrower**     | The external concept is a specialisation of the Falcon concept.            | Use where local or sector detail is retained.                         |
| **Related**      | The concepts are associated but not semantically equivalent.               | Use for navigation only.                                              |
| **No mapping**   | No defensible correspondence exists.                                       | Create or propose an extension only when a business need is verified. |

## 26.3 Minimum crosswalk record

| **Field**                   | **Requirement**                                                                |
|-----------------------------|--------------------------------------------------------------------------------|
| **Mapping identifier**      | Persistent controlled identifier for the mapping record.                       |
| **External source**         | Organisation, standard, dataset or authority that owns the external term.      |
| **Source version**          | Edition, release, effective date or retrieval date.                            |
| **External code and label** | Code, preferred label and language exactly as published.                       |
| **Falcon concept**          | PFID or approved controlled term being mapped.                                 |
| **Mapping type**            | Exact, close, broader, narrower, related or no mapping.                        |
| **Jurisdiction and scope**  | Countries, sectors, project stages or applications where the mapping is valid. |
| **Rationale**               | Concise evidence-based explanation of the correspondence.                      |
| **Owner and reviewer**      | Named steward and independent reviewer.                                        |
| **Validity**                | Effective date, review date and supersession status.                           |

## 26.4 Priority mapping domains

- Country, emirate, province, city and jurisdiction codes.

- Authority, ministry, municipality, free-zone and regulatory-body identifiers.

- Currencies, units of measure and capacity conventions.

- Project stage, procurement status and construction status classifications.

- Sector, facility and asset classifications used by official sources or clients.

- Organisation identifiers, trade names, registrations and merger or succession records.

- Standards, codes, editions and authority-adopted amendments.

## 26.5 Mapping governance

Mappings shall be reviewed when the external source changes, when a jurisdiction adopts a new classification, when a competency question produces ambiguous results or when two source systems assign materially different meanings to the same label. Crosswalks may be deprecated without deleting historical mappings.

## 26.6 Prohibited practices

- Treating identical labels as exact mappings without comparing definitions.

- Replacing the Falcon preferred term with a vendor or authority label globally.

- Removing source-version information from a mapping.

- Using a close or related mapping as if it establishes identity.

- Creating local spreadsheet codes that cannot be traced to either a Falcon concept or an approved external source.

# 27. Query and Derived-Assertion Rules

## 27.1 Purpose

The ontology must support practical questions without obscuring the difference between observed facts, interpreted findings and machine- or rule-derived conclusions. This chapter establishes the semantic controls required for traceable queries and derived assertions.

<img src="/mnt/data/eom04_source/media/image16.png" style="width:6.7in;height:3.41536in" alt="Image: image16.png" />

*Figure 16 - Competency questions and derived assertions remain connected to source evidence, direct assertions and approved rules.*

## 27.2 Direct and derived assertions

| **Assertion type**      | **Definition**                                                               | **Minimum controls**                                                                      |
|-------------------------|------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| **Direct**              | A statement explicitly supported by a source or verified observation.        | Source, retrieval date, quoted or paraphrased evidence, context and confidence.           |
| **Interpreted finding** | A professional interpretation of one or more direct assertions.              | Author, rationale, evidence set, assumptions and review status.                           |
| **Derived**             | A conclusion produced by an approved rule, calculation or relationship path. | Rule identifier, input assertions, execution date, output confidence and reproducibility. |
| **Forecast**            | A time-bound estimate about a future event or state.                         | Method, scenario, forecast date, uncertainty and review trigger.                          |

## 27.3 Approved derivation rule

A derivation rule shall define its business purpose, inputs, semantic preconditions, calculation or logical expression, temporal treatment, output class or relationship, confidence method, owner, version and validation examples. The EOM defines these semantic requirements; executable syntax belongs to the EDSM or application implementation.

## 27.4 Evidence inheritance

A derived assertion does not replace its source evidence. It shall retain links to every material input assertion and shall not carry a confidence higher than the governing rule and weakest critical input permit. Where contradictory evidence exists, the output shall expose the conflict or remain unresolved.

## 27.5 Query patterns

| **Query family**         | **Illustrative question**                                                                                             | **Required ontology coverage**                                                               |
|--------------------------|-----------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| **Market pipeline**      | Which active UAE and KSA data-centre projects exceed a defined capacity and are expected to procure within 18 months? | Project, location, sector, capacity, status, milestone, evidence and confidence.             |
| **Client relationships** | Which target organisations own, fund, operate or procure projects in the selected sectors?                            | Organisation identity, contextual roles, ownership, funding and procurement relationships.   |
| **Regulatory**           | Which authority and adopted requirement apply to a facility in a specific jurisdiction and stage?                     | Jurisdiction, authority role, regulation, edition, adoption and applicability relationships. |
| **Commercial**           | Which opportunities fit the approved service model, capability and risk thresholds?                                   | Opportunity, service, capability, cost, risk, evidence and decision criteria.                |
| **Technical**            | Which cooling technologies and suppliers are associated with comparable facilities?                                   | Facility, technical system, equipment, supplier role, capacity and project evidence.         |

## 27.6 Query-result controls

- Identify the question, filters, effective date and jurisdiction.

- Distinguish missing data from a negative result.

- Expose source coverage and confidence limitations.

- Return persistent identifiers with names to prevent ambiguity.

- Provide relationship paths or derivation records for material conclusions.

- Prevent an AI-generated narrative from becoming an authoritative assertion without review and evidence.

## 27.7 Derived-assertion retirement

A derived assertion shall be recalculated, invalidated or superseded when an input assertion, rule version, mapping or temporal condition changes. Historical outputs may be retained for audit purposes but shall not remain active without a valid derivation chain.

# 28. Ontology Stewardship and Operational Accountability

## 28.1 Purpose

Ontology quality depends on clear accountability rather than centralising every decision with one specialist. Project Falcon therefore separates domain knowledge, semantic approval, data implementation and independent assurance while retaining one accountable ontology owner.

<img src="/mnt/data/eom04_source/media/image17.png" style="width:6.7in;height:3.28464in" alt="Image: image17.png" />

*Figure 17 - Stewardship distributes preparation, domain review, implementation and assurance while retaining a single semantic approval authority.*

## 28.2 Stewardship roles

| **Role**                   | **Primary accountability**                                                      | **May not independently approve**                                |
|----------------------------|---------------------------------------------------------------------------------|------------------------------------------------------------------|
| **Programme Director**     | Confirms strategic relevance, priority and baseline approval.                   | Detailed semantic changes without ontology-owner recommendation. |
| **Ontology Owner**         | Approves classes, relationships, controlled meanings and releases.              | Business priority or country facts outside approved evidence.    |
| **Domain Steward**         | Validates meaning within a country, sector or business domain.                  | Enterprise-wide changes outside the assigned domain.             |
| **Data Steward**           | Implements approved concepts, mappings and quality controls in data structures. | Semantic redefinition through field or database design.          |
| **Submitter / Researcher** | Proposes changes and supplies evidence and examples.                            | The submitted change.                                            |
| **Independent Reviewer**   | Verifies conformance, impacts, migration and closure.                           | A change for which the reviewer was the primary author.          |

## 28.3 Responsibility matrix

| **Activity**                    | **Programme Director** | **Ontology Owner** | **Domain Steward** | **Data Steward** | **Reviewer** |
|---------------------------------|------------------------|--------------------|--------------------|------------------|--------------|
| **Approve baseline**            | A                      | R                  | C                  | C                | C            |
| **Approve semantic change**     | C                      | A/R                | C                  | C                | C            |
| **Validate domain definition**  | I                      | A                  | R                  | C                | C            |
| **Implement schema or mapping** | I                      | A                  | C                  | R                | C            |
| **Run validation suite**        | I                      | A                  | C                  | R                | R            |
| **Approve emergency release**   | A                      | R                  | C                  | C                | C            |
| **Close migration**             | I                      | A                  | C                  | R                | R            |

R = Responsible; A = Accountable; C = Consulted; I = Informed.

## 28.4 Release cadence and backlog

Ontology changes shall be maintained in a controlled backlog with business priority, affected profiles, evidence, dependencies and target release. Routine changes should be grouped into planned releases. Urgent legal, regulatory or identity corrections may follow the emergency-change path defined in Chapter 23.

## 28.5 Quality measures

| **Measure**                 | **Intent**                                                                    | **Illustrative threshold for baseline**                          |
|-----------------------------|-------------------------------------------------------------------------------|------------------------------------------------------------------|
| **Definition completeness** | Ensures required fields are populated for active classes and relationships.   | 100% for foundation register.                                    |
| **Validation pass rate**    | Measures structural and semantic conformance.                                 | No unresolved critical or major findings.                        |
| **Duplicate rate**          | Tests persistent identity and resolution controls.                            | No known active duplicates in baseline test data.                |
| **Evidence linkage**        | Measures traceability of material assertions.                                 | 100% for priority competency-question examples.                  |
| **Query sufficiency**       | Tests whether approved questions can be answered without semantic workaround. | All minimum viable questions pass or have bounded accepted gaps. |
| **Change closure**          | Measures whether migration and downstream impacts are completed.              | 100% for baseline-affecting changes.                             |

## 28.6 Escalation triggers

- A proposed change alters the meaning or identity of a foundation concept.

- Two country or sector stewards require conflicting definitions.

- A regulatory mapping may affect legal or professional compliance conclusions.

- A derived assertion cannot be reproduced or produces materially different results.

- A downstream schema or application constrains the ontology rather than implementing it.

- A critical business question cannot be answered without an undocumented workaround.

# 29. Revision 0 Baseline Closure

## 29.1 Revision 0 outcomes

Revision 0 establishes the first controlled Enterprise Ontology Manual baseline. It consolidates the semantic model, detailed registers, conformance profiles, external mappings, traceable query and derivation rules, stewardship responsibilities and closure criteria into an implementable governance reference.

<img src="/mnt/data/eom04_source/media/image18.png" style="width:6.7in;height:2.67143in" alt="Image: image18.png" />

*Figure 18 - Revision 0 is issued only after semantic coverage, validation, register completeness, downstream interfaces and baseline approval are closed.*

## 29.2 Controlled baseline package

- Consolidated manual content from Issues 0.1 to 0.4.

- Approved foundation, country, sector, role, class, relationship and vocabulary registers.

- Validated implementation profiles and competency-question set.

- Controlled crosswalk, derivation, stewardship and change-record templates.

- Resolved internal cross-references, figures, tables, terminology and issue history.

- Recorded deferred items with an owner, destination manual or implementation release and review trigger.

## 29.3 Closure criteria

| **Closure area**          | **Required condition**                                                                                   | **Disposition if not achieved**                              |
|---------------------------|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| **Semantic scope**        | Minimum viable UAE/KSA market-entry ontology is complete and bounded.                                    | Record a critical gap; do not baseline affected profile.     |
| **Registers**             | Foundation classes, relationships, roles, vocabularies and mappings are complete for the baseline scope. | Assign owner and closure date.                               |
| **Validation**            | No unresolved critical or major semantic findings.                                                       | Resolve or formally reject the release.                      |
| **Competency questions**  | Priority questions pass with traceable evidence and no undocumented workaround.                          | Accept bounded gap only with business-owner approval.        |
| **Downstream interfaces** | EKAM, EDSM and PWBS inputs are explicit and internally consistent.                                       | Issue interface action before baseline.                      |
| **Governance**            | Owner, stewards, change path and release controls are nominated.                                         | Baseline may be issued for approval but not operational use. |

## 29.4 Accepted deferred scope

Revision 0 does not require exhaustive engineering component ontologies, software-specific schemas, automated reasoning engines or complete country and sector datasets. These items remain valid future extensions only when driven by verified implementation needs. The baseline must be sufficient to begin controlled research and data population, not to anticipate every future use.

## 29.5 Transition after baseline

- Approve the Revision 0 semantic baseline and issue controlled copies.

- Use the EKAM to define knowledge-module, retrieval and publication architecture.

- Use the EDSM to implement identifiers, entities, relationships, attributes, validation and exchange schemas.

- Use the PWBS to sequence UAE and KSA population, review, market-intelligence and business-planning work.

- Test the ontology with real priority records before expanding lower-value domains.

- Manage all subsequent changes through controlled releases and migration records.

## 29.6 Revision 0 baseline statement

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Completion statement<br />
</strong>Revision 0 consolidates the complete authored development of the Enterprise Ontology Manual. The baseline is issued for approval and is sufficient to commence controlled UAE and KSA ontology population and downstream EKAM, EDSM and PWBS development. Future changes shall be managed as controlled revisions against this baseline.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# Appendix A - Abbreviations

| **Abbreviation** | **Meaning**                                              |
|------------------|----------------------------------------------------------|
| **EDSM**         | Enterprise Data Schema Manual                            |
| **EEOS**         | Enterprise Engineering Operating System                  |
| **EKAM**         | Enterprise Knowledge Architecture Manual                 |
| **EOM**          | Enterprise Ontology Manual                               |
| **KSA**          | Kingdom of Saudi Arabia                                  |
| **MDR**          | Master Document Register and Programme Governance Manual |
| **PFID**         | Persistent Falcon Identifier                             |
| **PWBS**         | Programme Work Breakdown Structure                       |
| **UAE**          | United Arab Emirates                                     |

# Appendix B - Initial Relationship Register

| **Relationship**       | **Domain**                 | **Range**                            | **Family**       |
|------------------------|----------------------------|--------------------------------------|------------------|
| **locatedIn**          | Entity                     | GeographicArea                       | Geographic       |
| **withinJurisdiction** | Entity                     | AuthorityJurisdiction                | Regulatory       |
| **owns**               | Organisation               | Asset / Organisation                 | Ownership        |
| **controls**           | Organisation               | Organisation / Asset                 | Ownership        |
| **funds**              | Organisation               | Project / Organisation               | Capital          |
| **investsIn**          | Organisation               | Project / Organisation               | Capital          |
| **operates**           | Organisation               | Facility / System                    | Operating        |
| **leases**             | Organisation               | Asset / Site                         | Operating        |
| **develops**           | Organisation               | Project / Asset                      | Project delivery |
| **clientsFor**         | Organisation               | Project / Contract                   | Project delivery |
| **designs**            | Organisation / Person      | Project / System / Document          | Project delivery |
| **constructs**         | Organisation               | Project / Package / Asset            | Project delivery |
| **supervises**         | Organisation               | Construction / Contract              | Project delivery |
| **commissions**        | Organisation / Person      | Asset / System                       | Project delivery |
| **regulates**          | Authority role             | Entity / Activity / Jurisdiction     | Regulatory       |
| **approves**           | Organisation / Person      | Submission / Decision / Asset        | Regulatory       |
| **requires**           | Regulation / Standard      | Condition / Attribute                | Compliance       |
| **compliesWith**       | Entity / Document          | Requirement                          | Compliance       |
| **registeredWith**     | Person / Organisation      | ProfessionalBody / Authority         | Compliance       |
| **licensedFor**        | Organisation / Person      | Service / Jurisdiction               | Compliance       |
| **manufactures**       | Organisation               | Equipment / Product                  | Supply chain     |
| **distributes**        | Organisation               | Equipment / Product                  | Supply chain     |
| **supplies**           | Organisation               | Equipment / Service / Project        | Supply chain     |
| **services**           | Organisation               | Asset / Equipment                    | Supply chain     |
| **contains**           | Asset / System             | Asset / System / Equipment           | Technical        |
| **connectsTo**         | System / Equipment         | System / Equipment / Utility         | Technical        |
| **serves**             | System / Equipment         | Space / Asset / Process              | Technical        |
| **partyTo**            | Organisation               | Contract                             | Commercial       |
| **awardedTo**          | Tender / Contract          | Organisation                         | Commercial       |
| **subcontractsTo**     | Organisation               | Organisation                         | Commercial       |
| **supports**           | EvidenceItem               | Assertion / Finding / Recommendation | Knowledge        |
| **contradicts**        | EvidenceItem               | Assertion / Finding                  | Knowledge        |
| **derivedFrom**        | Finding / Document         | Source / Evidence                    | Knowledge        |
| **references**         | ControlledAsset            | ControlledAsset / Source             | Knowledge        |
| **supersedes**         | ControlledAsset / Decision | ControlledAsset / Decision           | Governance       |
| **approvedBy**         | Decision / Asset           | Person / Role                        | Governance       |
| **assignedTo**         | Action / Risk              | Person / Role                        | Governance       |

# Appendix C - Worked Ontology Examples

## Example 1 - Multi-role data-centre organisation

A named cloud organisation is represented once as an Organisation entity. It may hold Owner, Investor, Client and Operator roles for a named facility during specified periods. The facility is a separate Asset / Facility entity. Each role assignment is supported by evidence and may have different valid dates.

## Example 2 - Consultant appointment

A consultant organisation designs a project package under a contract. The relationship designs links the organisation to the package; partyTo links the organisation to the contract; the Consultant role provides context. A later novation or replacement is represented as an event and new time-bound role assignment rather than overwriting history.

## Example 3 - Regulatory requirement

An authority organisation acts in an Authority role within a defined jurisdiction. A regulation or code requires a design condition. A project submission is approved by the authority on a dated regulatory event. Evidence consists of the official regulation and approval record.

## Example 4 - Market-intelligence finding

A Finding states that a project is likely to enter procurement within twelve months. Evidence items support or contradict the finding. The finding carries an observation date, confidence level and assumptions. When an official tender is issued, a ProcurementEvent is added and the earlier finding is superseded rather than deleted.

# Appendix D - Detailed Role Register

| **Family**              | **Role**                          | **Permitted entity**      | **Context**                                               |
|-------------------------|-----------------------------------|---------------------------|-----------------------------------------------------------|
| **Corporate**           | Parent Company                    | Organisation              | Corporate group context                                   |
| **Corporate**           | Subsidiary                        | Organisation              | Controlled or majority-owned entity                       |
| **Corporate**           | Affiliate                         | Organisation              | Common ownership or control relationship                  |
| **Corporate**           | Shareholder                       | Organisation / Person     | Equity holding context                                    |
| **Corporate**           | Investor                          | Organisation / Person     | Investment context                                        |
| **Corporate**           | Financier / Lender                | Organisation              | Debt or financing context                                 |
| **Corporate**           | Joint-Venture Partner             | Organisation              | JV or incorporated collaboration context                  |
| **Corporate**           | Consortium Member                 | Organisation              | Tender or delivery consortium context                     |
| **Client and asset**    | Owner                             | Organisation              | Ownership of project or asset                             |
| **Client and asset**    | Developer                         | Organisation              | Development responsibility                                |
| **Client and asset**    | Client / Employer                 | Organisation              | Procurement or appointment context                        |
| **Client and asset**    | Operator                          | Organisation              | Operational responsibility                                |
| **Client and asset**    | Facility Manager                  | Organisation              | Facilities-management responsibility                      |
| **Client and asset**    | Tenant                            | Organisation / Person     | Occupancy or lease context                                |
| **Client and asset**    | End User                          | Organisation / Person     | Use of asset or service                                   |
| **Client and asset**    | Concessionaire                    | Organisation              | Concession delivery or operating context                  |
| **Client and asset**    | Master Developer                  | Organisation              | Master-development responsibility                         |
| **Design and advisory** | Lead Consultant                   | Organisation              | Lead design or consultancy appointment                    |
| **Design and advisory** | Architect                         | Organisation / Person     | Architectural design role                                 |
| **Design and advisory** | MEP Consultant                    | Organisation              | Multidiscipline building-services design role             |
| **Design and advisory** | Mechanical Consultant             | Organisation / Person     | Mechanical engineering design role                        |
| **Design and advisory** | Electrical Consultant             | Organisation / Person     | Electrical engineering design role                        |
| **Design and advisory** | Fire Engineer                     | Organisation / Person     | Fire-engineering role                                     |
| **Design and advisory** | ICT / Security Consultant         | Organisation / Person     | ICT, ELV or security design role                          |
| **Design and advisory** | Owner's Engineer                  | Organisation              | Technical representation of owner or investor             |
| **Design and advisory** | Technical Advisor                 | Organisation / Person     | Independent technical advice                              |
| **Design and advisory** | Project Management Consultant     | Organisation              | Programme or project management role                      |
| **Design and advisory** | Cost Consultant                   | Organisation              | Cost planning and commercial advice                       |
| **Design and advisory** | Independent Reviewer              | Organisation / Person     | Independent technical review                              |
| **Design and advisory** | Commissioning Authority           | Organisation / Person     | Independent commissioning governance                      |
| **Design and advisory** | BIM / Digital Lead                | Organisation / Person     | Digital information-management role                       |
| **Construction**        | Main Contractor                   | Organisation              | Principal construction delivery role                      |
| **Construction**        | MEP Contractor                    | Organisation              | MEP construction delivery role                            |
| **Construction**        | Specialist Subcontractor          | Organisation              | Specialist construction package                           |
| **Construction**        | D&C Contractor                    | Organisation              | Design-and-construct delivery role                        |
| **Construction**        | EPCM Contractor                   | Organisation              | Engineering, procurement and construction-management role |
| **Construction**        | Construction Manager              | Organisation / Person     | Construction-management role                              |
| **Construction**        | Supervision Consultant            | Organisation              | Construction supervision role                             |
| **Construction**        | Contract Administrator            | Organisation / Person     | Contract administration role                              |
| **Construction**        | Commissioning Contractor          | Organisation              | Testing and commissioning delivery role                   |
| **Construction**        | Testing Agency                    | Organisation              | Independent testing or inspection role                    |
| **Construction**        | Systems Integrator                | Organisation              | Controls or systems integration role                      |
| **Authority**           | Regulator                         | Organisation              | Regulatory oversight                                      |
| **Authority**           | Municipality / Planning Authority | Organisation              | Planning and local approval role                          |
| **Authority**           | Utility Authority                 | Organisation              | Utility connection and service approval role              |
| **Authority**           | Civil-Defence Authority           | Organisation              | Fire and life-safety approval role                        |
| **Authority**           | Licensing Authority               | Organisation              | Business or professional licensing role                   |
| **Authority**           | Professional Body                 | Organisation              | Professional registration or discipline governance        |
| **Authority**           | Standards Body                    | Organisation              | Standards publication or adoption role                    |
| **Authority**           | Accreditation Body                | Organisation              | Accreditation or certification role                       |
| **Supply chain**        | Manufacturer / OEM                | Organisation              | Manufacturing responsibility                              |
| **Supply chain**        | Distributor                       | Organisation              | Territorial distribution role                             |
| **Supply chain**        | Supplier                          | Organisation              | Supply of product, equipment or service                   |
| **Supply chain**        | Equipment Vendor                  | Organisation              | Commercial equipment offering                             |
| **Supply chain**        | Service Provider                  | Organisation              | Professional or technical service                         |
| **Supply chain**        | Maintenance Provider              | Organisation              | Maintenance and lifecycle service                         |
| **Supply chain**        | Authorised Service Agent          | Organisation              | Manufacturer-authorised service role                      |
| **Supply chain**        | Technology Provider               | Organisation              | Technology platform or solution role                      |
| **Commercial**          | Procuring Entity                  | Organisation              | Entity issuing procurement                                |
| **Commercial**          | Tenderer / Bidder                 | Organisation / Consortium | Procurement response role                                 |
| **Commercial**          | Prime Consultant                  | Organisation              | Primary consultancy contracting role                      |
| **Commercial**          | Subconsultant                     | Organisation              | Subordinate consultancy role                              |
| **Commercial**          | Prime Contractor                  | Organisation              | Primary construction contracting role                     |
| **Commercial**          | Subcontractor                     | Organisation              | Subordinate construction role                             |
| **Commercial**          | Framework Supplier                | Organisation              | Framework agreement role                                  |
| **Commercial**          | Preferred Vendor                  | Organisation              | Client-specific preferred status supported by evidence    |
| **Commercial**          | Commercial Advisor                | Organisation / Person     | Commercial or transaction advice                          |
| **Commercial**          | Legal Advisor                     | Organisation / Person     | Legal advice role                                         |

# Appendix E - Country Extension Class Register

| **Country** | **Family** | **Class**                           | **Parent**     | **Definition focus**                                  |
|-------------|------------|-------------------------------------|----------------|-------------------------------------------------------|
| **UAE**     | GEO        | Emirate                             | GeographicArea | First-level administrative geography                  |
| **UAE**     | GEO        | MunicipalityArea                    | GeographicArea | Local administrative or development-control geography |
| **UAE**     | GEO        | FreeZone                            | EconomicZone   | Defined economic or regulatory zone                   |
| **UAE**     | GEO        | DevelopmentControlArea              | Jurisdiction   | Master-development or special-control boundary        |
| **UAE**     | GEO        | UtilityServiceArea                  | Jurisdiction   | Utility service territory                             |
| **UAE**     | GEO        | CivilDefenceJurisdiction            | Jurisdiction   | Fire and life-safety approval context                 |
| **UAE**     | ORG        | MainlandLegalEntity                 | Organisation   | Country classification of legal presence              |
| **UAE**     | ORG        | FreeZoneLegalEntity                 | Organisation   | Country classification linked to a free zone          |
| **UAE**     | REG        | TradeLicence                        | Licence        | Business activity licence                             |
| **UAE**     | REG        | EngineeringRegistration             | Registration   | Engineering professional or organisation registration |
| **UAE**     | REG        | ContractorClassification            | Classification | Construction eligibility or capability classification |
| **UAE**     | REG        | LocalContentClassification          | Classification | Country-specific local-content status or score        |
| **KSA**     | GEO        | Region                              | GeographicArea | First-level administrative geography                  |
| **KSA**     | GEO        | Governorate                         | GeographicArea | Administrative geography below region                 |
| **KSA**     | GEO        | MunicipalityArea                    | GeographicArea | Municipal or development-control geography            |
| **KSA**     | GEO        | EconomicCity                        | EconomicZone   | Defined economic development area                     |
| **KSA**     | GEO        | IndustrialCity                      | EconomicZone   | Industrial development area                           |
| **KSA**     | GEO        | RoyalCommissionArea                 | Jurisdiction   | Special development or industrial jurisdiction        |
| **KSA**     | GEO        | SpecialEconomicZone                 | EconomicZone   | Defined special economic area                         |
| **KSA**     | REG        | InvestmentLicence                   | Licence        | Investment or foreign legal-presence context          |
| **KSA**     | REG        | CommercialRegistration              | Registration   | Commercial legal registration                         |
| **KSA**     | REG        | EngineeringRegistration             | Registration   | Engineering professional or organisation registration |
| **KSA**     | REG        | ContractorClassification            | Classification | Construction eligibility or capability classification |
| **KSA**     | REG        | LocalContentClassification          | Classification | Local-content status or score                         |
| **KSA**     | REG        | WorkforceLocalisationClassification | Classification | Workforce localisation status for period and activity |

# Appendix F - Target-Sector Extension Class Register

| **Sector**           | **Code** | **Class**                   | **Parent**         |
|----------------------|----------|-----------------------------|--------------------|
| **Data Centres**     | DCC      | DataCentreCampus            | Asset              |
| **Data Centres**     | DCF      | DataCentreFacility          | Facility           |
| **Data Centres**     | DHL      | DataHall                    | Space              |
| **Data Centres**     | ITL      | ITLoad                      | PerformanceConcept |
| **Data Centres**     | AVT      | AvailabilityTarget          | Requirement        |
| **Data Centres**     | CPS      | CriticalPowerSystem         | ElectricalSystem   |
| **Data Centres**     | DHC      | DataHallCoolingSystem       | MechanicalSystem   |
| **Data Centres**     | LCL      | LiquidCoolingLoop           | MechanicalSystem   |
| **Data Centres**     | CDU      | CoolantDistributionUnit     | Equipment          |
| **Data Centres**     | IST      | IntegratedSystemsTest       | CommissioningTest  |
| **Healthcare**       | HCC      | HealthcareCampus            | Asset              |
| **Healthcare**       | HSP      | Hospital                    | Facility           |
| **Healthcare**       | CLD      | ClinicalDepartment          | OrganisationalUnit |
| **Healthcare**       | CCS      | CriticalClinicalSpace       | Space              |
| **Healthcare**       | MGS      | MedicalGasSystem            | MechanicalSystem   |
| **Healthcare**       | ICR      | InfectionControlRequirement | Requirement        |
| **Airports**         | APC      | AirportCampus               | Asset              |
| **Airports**         | TRM      | Terminal                    | Facility           |
| **Airports**         | AAS      | AirsideAsset                | Asset              |
| **Airports**         | LAS      | LandsideAsset               | Asset              |
| **Airports**         | BHS      | BaggageHandlingSystem       | TechnicalSystem    |
| **Airports**         | HGR      | Hangar                      | Facility           |
| **Rail**             | RLP      | RailProgramme               | Programme          |
| **Rail**             | RLN      | RailLine                    | Asset              |
| **Rail**             | STN      | Station                     | Facility           |
| **Rail**             | DPT      | Depot                       | Facility           |
| **Rail**             | TNL      | Tunnel                      | Asset              |
| **Rail**             | RSP      | RailSystemsPackage          | Package            |
| **Rail**             | TPS      | TractionPowerSystem         | ElectricalSystem   |
| **Rail**             | ECS      | EnvironmentalControlSystem  | MechanicalSystem   |
| **District Cooling** | DCS      | DistrictCoolingScheme       | Asset              |
| **District Cooling** | DCP      | ProductionPlant             | Facility           |
| **District Cooling** | DCN      | DistributionNetwork         | MechanicalSystem   |
| **District Cooling** | TES      | ThermalEnergyStorage        | Asset              |
| **District Cooling** | ETS      | EnergyTransferStation       | Facility           |
| **District Cooling** | CCN      | CustomerConnection          | Asset              |
| **District Cooling** | CNA      | ConcessionArea              | Jurisdiction       |
| **Commercial**       | MSD      | MasterDevelopment           | Programme          |
| **Commercial**       | MUD      | MixedUseDevelopment         | Asset              |
| **Commercial**       | OFT      | OfficeTower                 | Facility           |
| **Commercial**       | RTL      | RetailMall                  | Facility           |
| **Commercial**       | HTL      | Hotel                       | Facility           |
| **Commercial**       | CPL      | CentralPlant                | Facility           |
| **Infrastructure**   | IFP      | InfrastructureProgramme     | Programme          |
| **Infrastructure**   | UTC      | UtilityCorridor             | Asset              |
| **Infrastructure**   | WTF      | WaterTreatmentFacility      | Facility           |
| **Infrastructure**   | WWF      | WastewaterFacility          | Facility           |
| **Infrastructure**   | INF      | IndustrialFacility          | Facility           |
| **Infrastructure**   | ENC      | EnergyCentre                | Facility           |
| **Infrastructure**   | GVF      | GovernmentFacility          | Facility           |

# Appendix G - Competency Question Register

| **ID**     | **Domain**       | **Competency question**                                                                                  |
|------------|------------------|----------------------------------------------------------------------------------------------------------|
| **CQ-001** | Country entry    | Which entity, licence, registration and classification concepts are required for each business model?    |
| **CQ-002** | Country entry    | Which authority and utility jurisdictions apply to a target location?                                    |
| **CQ-003** | Country entry    | Which country-specific terms require normalisation before comparison?                                    |
| **CQ-004** | Market           | Which cities and sectors have the strongest verified project pipeline?                                   |
| **CQ-005** | Market           | Which project statuses and dates are supported by authoritative evidence?                                |
| **CQ-006** | Client           | Which organisations own, develop, operate or procure relevant assets?                                    |
| **CQ-007** | Client           | Which target companies share parent, affiliate or investment relationships?                              |
| **CQ-008** | Client           | Which consultants and contractors recur across a target client portfolio?                                |
| **CQ-009** | Client           | Which supplier or advisor relationships are evidenced as preferred, framework or repeat appointments?    |
| **CQ-010** | Projects         | Which projects are at design, procurement, construction or commissioning stage?                          |
| **CQ-011** | Projects         | Which packages are relevant to consultancy, supervision, D&C or commissioning services?                  |
| **CQ-012** | Projects         | Which appointments are verified and which remain unconfirmed?                                            |
| **CQ-013** | Procurement      | Which organisations are procuring entities, bidders, consortium members or awardees?                     |
| **CQ-014** | Procurement      | Which framework, prequalification or classification applies to an opportunity?                           |
| **CQ-015** | Regulatory       | Which authority role is responsible for each approval activity?                                          |
| **CQ-016** | Regulatory       | Which regulation, code, standard or client specification applies and for what period?                    |
| **CQ-017** | Regulatory       | Which registrations or licences are held by an organisation and when do they expire?                     |
| **CQ-018** | Commercial       | Which business model best fits each opportunity and risk profile?                                        |
| **CQ-019** | Commercial       | Which local partners could act as JV partner, subconsultant or subcontractor?                            |
| **CQ-020** | Commercial       | Which comparable contracts provide fee, cost or payment benchmarks?                                      |
| **CQ-021** | Data Centres     | Which facilities use chilled water, DX, district cooling or liquid cooling?                              |
| **CQ-022** | Data Centres     | Which projects include integrated systems testing or specialist commissioning?                           |
| **CQ-023** | Healthcare       | Which projects contain critical clinical spaces relevant to specialist HVAC capability?                  |
| **CQ-024** | Airports         | Which terminal, airside or support packages include material MEP scope?                                  |
| **CQ-025** | Rail             | Which stations, depots, tunnels or systems packages align with enterprise capability?                    |
| **CQ-026** | District Cooling | Which plants, networks, ETSs or customer connections are planned or under construction?                  |
| **CQ-027** | Supply chain     | Which manufacturers have distributors, service providers and installed references in the target country? |
| **CQ-028** | Evidence         | What sources support each material assertion and what confidence is assigned?                            |
| **CQ-029** | Change           | What has changed since the last review and which records were superseded?                                |
| **CQ-030** | Governance       | Can the answer be reproduced without relying on undocumented personal knowledge?                         |

# Appendix H - Detailed Class Definition Register

| **Class ID**        | **Preferred class**        | **Parent / family**   | **Nature** | **Definition**                                                                                             | **Scope / exclusion note**                                                     |
|---------------------|----------------------------|-----------------------|------------|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| **CLS-GEO-001**     | GeographicArea             | Geography             | Abstract   | Defined physical or administrative area used for location and analysis.                                    | Geographic areas with no material business use may remain external references. |
| **CLS-GEO-002**     | Country                    | GeographicArea        | Concrete   | Sovereign country used for location, jurisdiction and market scope.                                        | Do not use for commercial region or nationality.                               |
| **CLS-GEO-003**     | AdministrativeArea         | GeographicArea        | Abstract   | Government-defined subnational administrative area.                                                        | Not a utility territory unless separately related.                             |
| **CLS-GEO-004**     | City                       | GeographicArea        | Concrete   | Recognised urban locality used for project and market location.                                            | Not equivalent to municipality where boundaries differ.                        |
| **CLS-GEO-005**     | District                   | GeographicArea        | Concrete   | Sub-city or development locality used for location and analysis.                                           | Not automatically a legal jurisdiction.                                        |
| **CLS-GEO-006**     | Site                       | GeographicArea        | Concrete   | Defined physical land or campus location for an asset or project.                                          | Not a project or asset.                                                        |
| **CLS-GEO-007**     | Jurisdiction               | Geography             | Abstract   | Scope within which an authority or regime applies to an activity, location or entity.                      | Not necessarily a physical boundary.                                           |
| **CLS-GEO-008**     | AuthorityJurisdiction      | Jurisdiction          | Concrete   | Jurisdiction in which an organisation exercises a defined authority role.                                  | Must identify role and applicable activity.                                    |
| **CLS-GEO-009**     | UtilityTerritory           | Jurisdiction          | Concrete   | Service territory for a utility or network operator.                                                       | Not proof of exclusivity unless evidenced.                                     |
| **CLS-GEO-010**     | EconomicZone               | Jurisdiction          | Concrete   | Defined economic, free-zone, industrial or special investment area.                                        | Zone entity is separate from its operating authority.                          |
| **CLS-ORG-001**     | Organisation               | Organisation          | Abstract   | Persistent organised legal, public, commercial or institutional entity.                                    | Developer, client and contractor are usually roles, not subclasses.            |
| **CLS-ORG-002**     | LegalEntity                | Organisation          | Concrete   | Organisation with recognised legal identity under a jurisdiction.                                          | Do not use for an informal team or brand.                                      |
| **CLS-ORG-003**     | GovernmentBody             | Organisation          | Concrete   | Public-sector organisation established by law, decree or government authority.                             | Authority role must still be explicit.                                         |
| **CLS-ORG-004**     | OrganisationalUnit         | Organisation          | Concrete   | Branch, division, department, office or unit belonging to an organisation.                                 | No independent legal identity unless separately recorded.                      |
| **CLS-ORG-005**     | JointVenture               | Organisation          | Concrete   | Joint undertaking represented as an organisation or formal arrangement.                                    | Legal status and participants must be stated.                                  |
| **CLS-ORG-006**     | Consortium                 | Organisation          | Concrete   | Group formed for a pursuit, tender or delivery purpose.                                                    | Do not infer a continuing corporate relationship.                              |
| **CLS-ORG-007**     | Brand                      | Organisation          | Concrete   | Market identity or trading name linked to the organisation that owns or uses it.                           | Not a substitute for the legal entity.                                         |
| **CLS-PER-001**     | Person                     | People                | Concrete   | Persistent human identity used only where a legitimate business need exists.                               | Apply privacy and access controls.                                             |
| **CLS-PER-002**     | Position                   | People                | Concrete   | Named organisational position carrying responsibilities or decision authority.                             | Not the person occupying the position.                                         |
| **CLS-PER-003**     | Team                       | People                | Concrete   | Group of people organised for a function, project or decision.                                             | Membership and period may vary.                                                |
| **CLS-PRJ-001**     | Programme                  | Project               | Concrete   | Coordinated set of projects or initiatives pursuing a strategic outcome.                                   | Not merely a marketing label for one project.                                  |
| **CLS-PRJ-002**     | Project                    | Project               | Concrete   | Time-bound undertaking to create, modify, study or commission an asset or service.                         | Separate from the persistent asset.                                            |
| **CLS-PRJ-003**     | Package                    | Project               | Concrete   | Defined procurement or delivery scope within a project.                                                    | Package boundaries require source or approved definition.                      |
| **CLS-PRJ-004**     | Opportunity                | Business              | Concrete   | Potential engagement or project pursuit before or during procurement.                                      | Not equivalent to an awarded contract.                                         |
| **CLS-AST-001**     | Asset                      | Asset                 | Abstract   | Persistent physical or digital item with lifecycle, ownership and operating context.                       | Project activities are not assets.                                             |
| **CLS-AST-002**     | Facility                   | Asset                 | Concrete   | Physical asset supporting an operational or occupancy purpose.                                             | Can contain buildings, systems and equipment.                                  |
| **CLS-AST-003**     | Building                   | Facility              | Concrete   | Enclosed or substantially enclosed constructed facility.                                                   | Campus and site are broader concepts.                                          |
| **CLS-AST-004**     | Space                      | Asset                 | Concrete   | Defined functional or physical area within a facility.                                                     | Use only when spatial granularity is required.                                 |
| **CLS-AST-005**     | TechnicalSystem            | Asset                 | Abstract   | Functional assembly of equipment, controls and interfaces serving a defined purpose.                       | Not a product model.                                                           |
| **CLS-AST-006**     | Equipment                  | Asset                 | Concrete   | Installed or planned physical item forming part of a technical system.                                     | Commercial product data is represented separately.                             |
| **CLS-AST-007**     | ProductModel               | Asset                 | Concrete   | Manufacturer-defined commercial model or product family.                                                   | Not the installed equipment instance.                                          |
| **CLS-BUS-001**     | Sector                     | Business              | Concrete   | Controlled industry or asset-sector classification used for analysis.                                      | Not a legal entity or project role.                                            |
| **CLS-BUS-002**     | Capability                 | Business              | Concrete   | What an enterprise can perform, manage or deliver.                                                         | Independent of current organisational chart.                                   |
| **CLS-BUS-003**     | Service                    | Business              | Concrete   | Market-facing activity or deliverable offered to a client.                                                 | May draw on several capabilities.                                              |
| **CLS-BUS-004**     | BusinessModel              | Business              | Concrete   | Structured way the enterprise creates and captures value and accepts risk.                                 | Not a project delivery role.                                                   |
| **CLS-COM-001**     | Tender                     | Commercial            | Concrete   | Formal procurement request or invitation for defined scope.                                                | Separate from opportunity, proposal and contract.                              |
| **CLS-COM-002**     | Proposal                   | Commercial            | Concrete   | Offer submitted in response to an opportunity or tender.                                                   | Status and submitting entity required.                                         |
| **CLS-COM-003**     | Contract                   | Commercial            | Concrete   | Binding or controlled commercial arrangement between parties.                                              | May cover one or more packages.                                                |
| **CLS-COM-004**     | FrameworkAgreement         | Contract              | Concrete   | Standing arrangement governing future call-offs or appointments.                                           | Individual call-offs remain separate records.                                  |
| **CLS-COM-005**     | CostRecord                 | Commercial            | Concrete   | Governed cost, fee, budget or commercial value with basis and date.                                        | Do not store an unqualified number.                                            |
| **CLS-REG-001**     | Authority                  | Organisation          | Contextual | Organisation acting with regulatory, approval, licensing or statutory responsibility.                      | Model as a role assignment to an organisation.                                 |
| **CLS-REG-002**     | RegulatoryInstrument       | Regulatory            | Abstract   | Legislation, regulation, code or mandatory instrument.                                                     | Guidance and standards may require separate treatment.                         |
| **CLS-REG-003**     | Standard                   | Regulatory            | Concrete   | Technical or professional standard with identifiable edition and publisher.                                | Mandatory status depends on adoption or contract.                              |
| **CLS-REG-004**     | Specification              | Regulatory            | Concrete   | Client, project or authority requirement applied to a defined scope.                                       | Not automatically a public standard.                                           |
| **CLS-REG-005**     | Requirement                | Regulatory            | Concrete   | Atomic obligation, criterion or condition derived from an instrument or specification.                     | Source and applicability required.                                             |
| **CLS-REG-006**     | Licence                    | Regulatory            | Concrete   | Permission held by an organisation or person for defined activity and period.                              | Separate from registration or project approval.                                |
| **CLS-REG-007**     | Registration               | Regulatory            | Concrete   | Recognised recorded status held by an organisation or person.                                              | Scope and issuer required.                                                     |
| **CLS-REG-008**     | Permit                     | Regulatory            | Concrete   | Authorisation for defined activity, construction stage or operation.                                       | Separate from an approval decision where needed.                               |
| **CLS-REG-009**     | ApprovalDecision           | Regulatory            | Concrete   | Recorded decision approving, rejecting or conditionally accepting a submission or activity.                | Must identify authority, subject and date.                                     |
| **CLS-KNO-001**     | Source                     | Knowledge             | Concrete   | Identifiable evidence source used to support assertions.                                                   | Not equivalent to the assertion itself.                                        |
| **CLS-KNO-002**     | Assertion                  | Knowledge             | Concrete   | Structured statement connecting entities, classes or values with evidence and context.                     | May be asserted, derived, assumed or disputed.                                 |
| **CLS-KNO-003**     | Finding                    | Knowledge             | Concrete   | Reviewed conclusion derived from evidence and analysis.                                                    | Not a recommendation or decision.                                              |
| **CLS-KNO-004**     | Assumption                 | Knowledge             | Concrete   | Explicit proposition accepted temporarily for analysis or planning.                                        | Requires basis, owner and review trigger.                                      |
| **CLS-KNO-005**     | Constraint                 | Knowledge             | Concrete   | Condition limiting available decisions or solutions.                                                       | Source and scope required.                                                     |
| **CLS-KNO-006**     | Recommendation             | Knowledge             | Concrete   | Proposed action or preferred course supported by analysis.                                                 | Not an approved decision.                                                      |
| **CLS-KNO-007**     | Decision                   | Knowledge             | Concrete   | Approved selection, direction or determination with accountable authority.                                 | Decision rationale and date required.                                          |
| **CLS-KNO-008**     | Risk                       | Knowledge             | Concrete   | Uncertain event or condition affecting objectives.                                                         | Probability, consequence and treatment may be linked.                          |
| **CLS-KNO-009**     | Issue                      | Knowledge             | Concrete   | Current problem or unresolved condition requiring disposition.                                             | Distinct from a risk.                                                          |
| **CLS-KNO-010**     | Action                     | Knowledge             | Concrete   | Assigned task with owner, due date and status.                                                             | Not a decision or recommendation.                                              |
| **CLS-KNO-011**     | LessonLearned              | Knowledge             | Concrete   | Validated learning from experience intended for reuse.                                                     | Requires context and applicability.                                            |
| **CLS-KNO-012**     | KnowledgeModule            | Knowledge             | Concrete   | Governed reusable content assembled for approved use.                                                      | Does not replace underlying sources or decisions.                              |
| **CLS-EVT-001**     | Event                      | Event                 | Concrete   | Time-bounded occurrence relevant to an entity, project or decision.                                        | May have uncertain date precision.                                             |
| **CLS-EVT-002**     | Milestone                  | Event                 | Concrete   | Planned or achieved significant point in a project or programme.                                           | Status and date basis required.                                                |
| **CLS-EVT-003**     | ReviewEvent                | Event                 | Concrete   | Formal review, approval, audit or validation occurrence.                                                   | Record scope and outcome.                                                      |
| **CLS-UAE-GEO-001** | Emirate                    | AdministrativeArea    | Concrete   | First-level UAE administrative area used for geography and authority context.                              | Country-specific child of AdministrativeArea.                                  |
| **CLS-UAE-GEO-002** | FreeZone                   | EconomicZone          | Concrete   | Defined UAE free-zone or economic area with specific operating or licensing context.                       | Separate from free-zone authority organisation.                                |
| **CLS-UAE-REG-001** | TradeLicence               | Licence               | Concrete   | UAE business activity licence linked to holder, issuer, jurisdiction and validity.                         | Do not use as proof of professional competence outside stated activity.        |
| **CLS-UAE-REG-002** | EngineeringRegistration    | Registration          | Concrete   | UAE engineering professional or organisational registration.                                               | Issuer, grade, scope and validity required.                                    |
| **CLS-KSA-GEO-001** | Region                     | AdministrativeArea    | Concrete   | First-level KSA administrative geography.                                                                  | Distinct from business region.                                                 |
| **CLS-KSA-GEO-002** | RoyalCommissionArea        | AuthorityJurisdiction | Concrete   | Special development or industrial jurisdiction administered by a royal commission or equivalent authority. | Authority organisation is separate.                                            |
| **CLS-KSA-REG-001** | CommercialRegistration     | Registration          | Concrete   | KSA commercial legal registration linked to organisation and jurisdiction.                                 | Separate from investment and professional licences.                            |
| **CLS-KSA-REG-002** | ContractorClassification   | Classification        | Concrete   | KSA contractor classification relevant to procurement or activity eligibility.                             | Category, grade, issuer and validity required.                                 |
| **CLS-DC-001**      | DataCentreCampus           | Asset                 | Concrete   | Campus containing one or more data-centre facilities and shared infrastructure.                            | Not every multi-building technology development is a data-centre campus.       |
| **CLS-DC-002**      | DataCentreFacility         | Facility              | Concrete   | Facility containing mission-critical IT and supporting power, cooling and controls systems.                | Sector classification and evidence required.                                   |
| **CLS-DC-003**      | DataHall                   | Space                 | Concrete   | Operational white-space area containing IT equipment or allocated IT capacity.                             | Separate from the full facility.                                               |
| **CLS-DC-004**      | ITLoad                     | PerformanceConcept    | Concrete   | Installed, available, contracted, planned or operating IT power capacity with basis.                       | Do not mix with total electrical demand.                                       |
| **CLS-DC-005**      | DataHallCoolingSystem      | TechnicalSystem       | Concrete   | Cooling architecture serving data halls or mission-critical IT.                                            | System type and served scope required.                                         |
| **CLS-DC-006**      | IntegratedSystemsTest      | ReviewEvent           | Concrete   | Coordinated test of interacting mission-critical systems under defined scenarios.                          | Test level and acceptance evidence required.                                   |
| **CLS-HC-001**      | Hospital                   | Facility              | Concrete   | Healthcare facility providing inpatient, acute or specialist clinical services.                            | Service profile and operator may be classified separately.                     |
| **CLS-HC-002**      | CriticalClinicalSpace      | Space                 | Concrete   | Clinical space with controlled environmental, infection, safety or operational requirements.               | Specific space type and requirement source required.                           |
| **CLS-APT-001**     | AirportCampus              | Asset                 | Concrete   | Airport development and operational campus.                                                                | Distinct from operator organisation.                                           |
| **CLS-APT-002**     | Terminal                   | Facility              | Concrete   | Passenger-processing facility within an airport campus.                                                    | Terminal expansions may be projects, not new terminal assets.                  |
| **CLS-RL-001**      | Station                    | Facility              | Concrete   | Passenger rail or metro station classified by alignment and function.                                      | Project station package and operational station asset are distinct.            |
| **CLS-RL-002**      | EnvironmentalControlSystem | TechnicalSystem       | Concrete   | Mechanical system controlling station or tunnel environment and emergency ventilation.                     | Scope and operating mode required.                                             |
| **CLS-DCO-001**     | DistrictCoolingScheme      | Asset                 | Concrete   | Integrated commercial and technical scheme linking production, distribution and customer connections.      | Not identical to the plant.                                                    |
| **CLS-DCO-002**     | ProductionPlant            | Facility              | Concrete   | Central cooling production facility serving a district cooling scheme.                                     | Capacity basis and network relationship required.                              |
| **CLS-DCO-003**     | EnergyTransferStation      | Facility              | Concrete   | Customer or network interface facility transferring thermal energy.                                        | Separate from customer building and connection contract.                       |

# Appendix I - Detailed Relationship Definition Register

| **Relationship ID** | **Preferred**         | **Inverse**             | **Domain**                 | **Range**                          | **Definition**                                                       | **Required qualifiers**            | **Assertion** |
|---------------------|-----------------------|-------------------------|----------------------------|------------------------------------|----------------------------------------------------------------------|------------------------------------|---------------|
| **REL-GEO-001**     | locatedIn             | containsLocation        | Asset/Project/Organisation | GeographicArea                     | Places the subject in a physical or administrative location.         | valid period; location precision   | Direct        |
| **REL-GEO-002**     | subjectToJurisdiction | governsSubject          | Entity/Activity            | Jurisdiction                       | Connects an entity or activity to applicable jurisdiction.           | activity; period; basis            | Direct        |
| **REL-ORG-001**     | owns                  | ownedBy                 | Organisation/Person        | Organisation/Asset                 | Records legal or beneficial ownership.                               | percentage; ownership type; period | Direct        |
| **REL-ORG-002**     | controls              | controlledBy            | Organisation/Person        | Organisation/Asset                 | Records decision or governance control distinct from ownership.      | control basis; period              | Direct        |
| **REL-ORG-003**     | parentOf              | subsidiaryOf            | Organisation               | Organisation                       | Records corporate parent-subsidiary relationship.                    | percentage; period                 | Direct        |
| **REL-ORG-004**     | affiliatedWith        | affiliatedWith          | Organisation               | Organisation                       | Records evidenced affiliation without implying ownership or control. | affiliation type; period           | Direct        |
| **REL-ORG-005**     | hasUnit               | unitOf                  | Organisation               | OrganisationalUnit                 | Connects an organisation to branch, division or unit.                | unit type; period                  | Direct        |
| **REL-ORG-006**     | usesBrand             | brandUsedBy             | Organisation               | Brand                              | Links legal organisation to trading or market brand.                 | territory; period                  | Direct        |
| **REL-PER-001**     | holdsPosition         | positionHeldBy          | Person                     | Position                           | Records a person occupying a position.                               | start; end; status                 | Direct        |
| **REL-PER-002**     | positionIn            | hasPosition             | Position                   | Organisation/Unit                  | Places a position within an organisation.                            | period                             | Direct        |
| **REL-PRJ-001**     | partOfProgramme       | hasProject              | Project                    | Programme                          | Connects project to governing programme.                             | period; source                     | Direct        |
| **REL-PRJ-002**     | hasPackage            | packageOf               | Project                    | Package                            | Connects project to procurement or delivery package.                 | package status                     | Direct        |
| **REL-PRJ-003**     | deliversAsset         | deliveredByProject      | Project/Package            | Asset                              | Records asset created, modified or studied by project scope.         | delivery type; period              | Direct        |
| **REL-PRJ-004**     | targetsOpportunity    | opportunityFor          | Organisation               | Opportunity                        | Records business pursuit or target relationship.                     | pursuit status; owner              | Direct        |
| **REL-ROL-001**     | assignedRole          | roleAssignedTo          | Entity                     | RoleAssignment                     | Connects entity to contextual role assignment.                       | role; context; dates               | Direct        |
| **REL-ROL-002**     | roleInContext         | contextForRole          | RoleAssignment             | Project/Package/Asset/Jurisdiction | Defines where the role applies.                                      | scope; period                      | Direct        |
| **REL-COM-001**     | issuedTender          | tenderIssuedBy          | Organisation               | Tender                             | Records procuring or issuing organisation.                           | issue date; scope                  | Direct        |
| **REL-COM-002**     | submittedProposal     | proposalSubmittedBy     | Organisation/Consortium    | Proposal                           | Records proposal submission.                                         | tender; date; status               | Direct        |
| **REL-COM-003**     | respondsToTender      | hasProposal             | Proposal                   | Tender                             | Connects proposal to tender.                                         | submission round                   | Direct        |
| **REL-COM-004**     | awardedContract       | contractAwardedBy       | Organisation               | Contract                           | Records contract award decision.                                     | date; value; scope                 | Direct        |
| **REL-COM-005**     | partyToContract       | hasContractParty        | Organisation               | Contract                           | Records contractual party and role.                                  | party role; period                 | Direct        |
| **REL-COM-006**     | contractCoversPackage | coveredByContract       | Contract                   | Package                            | Connects contract to delivered package.                              | scope; exclusions                  | Direct        |
| **REL-REG-001**     | issuesInstrument      | issuedBy                | Organisation               | RegulatoryInstrument               | Records issuer or publisher.                                         | authority role; date               | Direct        |
| **REL-REG-002**     | appliesIn             | hasApplicableInstrument | Instrument/Requirement     | Jurisdiction                       | Defines geographic or activity applicability.                        | activity; effective dates          | Direct        |
| **REL-REG-003**     | derivedFrom           | hasDerivedRequirement   | Requirement                | Instrument/Specification           | Links atomic requirement to source.                                  | clause; edition                    | Direct        |
| **REL-REG-004**     | holdsLicence          | licenceHeldBy           | Organisation/Person        | Licence                            | Records holder of licence.                                           | scope; validity                    | Direct        |
| **REL-REG-005**     | issuedLicence         | licenceIssuedBy         | Organisation               | Licence                            | Records issuing authority.                                           | authority role; date               | Direct        |
| **REL-REG-006**     | approvedBy            | approvedSubject         | Submission/Activity        | ApprovalDecision                   | Links subject to approval decision.                                  | approval type; conditions          | Direct        |
| **REL-REG-007**     | decisionIssuedBy      | issuedDecision          | ApprovalDecision           | Organisation                       | Identifies approving or rejecting authority.                         | date; role                         | Direct        |
| **REL-TEC-001**     | containsSystem        | systemInAsset           | Asset/Facility             | TechnicalSystem                    | Records containment or service context.                              | scope; period                      | Direct        |
| **REL-TEC-002**     | containsEquipment     | equipmentInSystem       | TechnicalSystem            | Equipment                          | Records equipment forming part of system.                            | quantity; status                   | Direct        |
| **REL-TEC-003**     | instanceOfProduct     | hasInstalledInstance    | Equipment                  | ProductModel                       | Links installed item to commercial product model.                    | serial/model evidence              | Direct        |
| **REL-TEC-004**     | serves                | servedBy                | System/Equipment           | Asset/Space/Load                   | Records functional service relationship.                             | service type; duty                 | Direct        |
| **REL-TEC-005**     | manufacturedBy        | manufacturesProduct     | ProductModel               | Organisation                       | Records manufacturer of product model.                               | brand; period                      | Direct        |
| **REL-TEC-006**     | suppliedBy            | supplies                | Product/Equipment/Package  | Organisation                       | Records supplier for a defined scope.                                | package; date; status              | Direct        |
| **REL-TEC-007**     | testedBy              | performedTest           | System/Asset               | Organisation/Person                | Records party performing test.                                       | test; date; role                   | Direct        |
| **REL-KNO-001**     | supportedBy           | supportsAssertion       | Assertion/Finding          | Source                             | Links knowledge assertion to evidence.                               | page/clause; confidence            | Direct        |
| **REL-KNO-002**     | assertsSubject        | subjectOfAssertion      | Assertion                  | Entity                             | Identifies assertion subject.                                        | none                               | Direct        |
| **REL-KNO-003**     | assertsObject         | objectOfAssertion       | Assertion                  | Entity/Value                       | Identifies assertion object.                                         | none                               | Direct        |
| **REL-KNO-004**     | derivedFromAssertion  | supportsDerived         | Finding/Decision           | Assertion                          | Records analytical derivation.                                       | method; reviewer                   | Direct        |
| **REL-KNO-005**     | recommendsAction      | actionRecommendedBy     | Recommendation             | Action/DecisionOption              | Connects recommendation to proposed action.                          | priority; owner                    | Direct        |
| **REL-KNO-006**     | approvedByDecision    | decisionApproves        | Recommendation/Change      | Decision                           | Records approval or rejection.                                       | date; authority                    | Direct        |
| **REL-KNO-007**     | supersedes            | supersededBy            | KnowledgeItem/OntologyItem | KnowledgeItem/OntologyItem         | Records controlled replacement.                                      | effective date; reason             | Direct        |
| **REL-KNO-008**     | potentialSameAs       | potentialSameAs         | Entity                     | Entity                             | Flags possible duplicate identity pending review.                    | confidence; evidence               | Symmetric     |
| **REL-EVT-001**     | occurredOn            | dateOfEvent             | Event                      | Date/Period                        | Records event timing and precision.                                  | precision; source                  | Direct        |
| **REL-EVT-002**     | milestoneFor          | hasMilestone            | Milestone                  | Project/Programme                  | Connects milestone to scope.                                         | planned/actual; status             | Direct        |
| **REL-VAL-001**     | validatedAgainst      | hasValidation           | OntologyItem/Record        | ValidationRule                     | Records application of validation rule.                              | result; date; reviewer             | Direct        |
| **REL-CHG-001**     | changesItem           | changedBy               | ChangeRecord               | OntologyItem                       | Identifies affected ontology item.                                   | change type; version               | Direct        |
| **REL-CHG-002**     | migratesTo            | migrationFrom           | OntologyItem               | OntologyItem                       | Records approved migration target.                                   | mapping rule; effective date       | Direct        |

# Appendix J - Controlled Vocabulary Register

| **Vocabulary ID** | **Vocabulary**       | **Permitted values / structure**                                                                                                                                                                                     | **Purpose**                                       |
|-------------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| **VOC-STS-001**   | Ontology item status | Proposed; Under Review; Approved; Deprecated; Retired                                                                                                                                                                | Controls ontology lifecycle.                      |
| **VOC-VER-001**   | Verification status  | Unreviewed; Partially Verified; Verified; Disputed; Rejected                                                                                                                                                         | Describes assurance state.                        |
| **VOC-CNF-001**   | Confidence level     | High; Moderate; Low; Unknown                                                                                                                                                                                         | Summarises confidence without replacing evidence. |
| **VOC-SRC-001**   | Source authority     | Government/Regulator; Official Organisation; Standard Body; Filing/Annual Report; Peer-Reviewed; Industry Association; Market Intelligence; Manufacturer; Reputable Media; Other                                     | Supports source-ranking decisions.                |
| **VOC-AST-001**   | Assertion basis      | Asserted; Derived; Assumed; Estimated; Disputed                                                                                                                                                                      | Distinguishes source fact from analysis.          |
| **VOC-DAT-001**   | Data availability    | Known; Unknown; Unavailable; Not Yet Determined; Estimated; Not Applicable; Conflicting                                                                                                                              | Prevents silent blanks and false precision.       |
| **VOC-DPR-001**   | Date precision       | Exact Date; Month; Quarter; Year; Approximate Period; Unknown                                                                                                                                                        | Records temporal precision.                       |
| **VOC-PRJ-001**   | Project lifecycle    | Concept; Feasibility; Planning; Design; Procurement; Construction; Commissioning; Operational; On Hold; Cancelled; Completed                                                                                         | Enterprise analytical lifecycle.                  |
| **VOC-PRC-001**   | Procurement status   | Not Announced; Planned; Prequalification; EOI; Tendering; Evaluation; Awarded; Contracted; Closed; Cancelled                                                                                                         | Procurement-specific status.                      |
| **VOC-OPP-001**   | Opportunity status   | Identified; Screening; Qualified; Pursuit; Bid/No-Bid; Proposal; Negotiation; Won; Lost; Deferred; Closed                                                                                                            | Business-development lifecycle.                   |
| **VOC-BM-001**    | Business model       | Consultancy; Construction Supervision; Owner’s Engineer; Technical Advisory; Commissioning; EPCM Support; Design and Construct; Turnkey MEP; Specialist Mission Critical; Joint Venture; Subconsultancy; Subcontract | Initial Project Falcon models.                    |
| **VOC-ROL-001**   | Role category        | Ownership/Investment; Client/Developer/Operator; Design/Advisory/Assurance; Construction/Delivery; Regulatory/Authority; Supply/Service; Commercial/Procurement                                                      | Role register grouping.                           |
| **VOC-SEC-001**   | Priority sector      | Data Centres; Healthcare; Airports; Metro and Rail; District Cooling; Commercial/Mixed-Use/Hospitality; Infrastructure/Industrial/Government                                                                         | Initial target-sector grouping.                   |
| **VOC-IML-001**   | Impact level         | Critical; High; Moderate; Low                                                                                                                                                                                        | Controls validation and evidence requirements.    |
| **VOC-SEV-001**   | Validation severity  | Critical; Major; Moderate; Minor; Observation                                                                                                                                                                        | Controls issue disposition.                       |
| **VOC-CHG-001**   | Change type          | Editorial; Additive; Restrictive; Semantic; Deprecation; Retirement; Emergency                                                                                                                                       | Ontology change classification.                   |
| **VOC-MIG-001**   | Migration method     | No Migration; One-to-One; Split; Merge; Reclassify; Manual Review; Retain Legacy                                                                                                                                     | Controls mapping treatment.                       |
| **VOC-QTY-001**   | Quantity basis       | Installed; Available; Contracted; Planned; Operating; Peak; Average; Nominal; Rated; Measured; Estimated                                                                                                             | Prevents capacity ambiguity.                      |
| **VOC-FIN-001**   | Financial basis      | Actual; Budget; Forecast; Tendered; Awarded; Announced; Estimated; Benchmark                                                                                                                                         | Financial record classification.                  |
| **VOC-LNG-001**   | Label type           | Preferred; Official; Legal; Trading; Brand; Former; Acronym; Search Alias; Transliteration                                                                                                                           | Name and multilingual control.                    |

# Appendix K - Ontology Validation Rule Register

| **Rule ID**     | **Domain**   | **Severity** | **Rule**                                                                                         |
|-----------------|--------------|--------------|--------------------------------------------------------------------------------------------------|
| **VAL-STR-001** | Structural   | Critical     | Approved item shall have unique identifier, preferred name, definition, owner and status.        |
| **VAL-STR-002** | Structural   | Critical     | Retired identifiers and codes shall not be reused.                                               |
| **VAL-STR-003** | Structural   | Major        | Parent, domain, range and referenced vocabulary items shall exist and be approved.               |
| **VAL-STR-004** | Structural   | Major        | Concrete classes may receive instances; abstract classes shall not.                              |
| **VAL-STR-005** | Structural   | Major        | Country and sector classes shall map to an approved enterprise parent or extension point.        |
| **VAL-SEM-001** | Semantic     | Critical     | Definition shall not be circular or materially overlap an existing approved item.                |
| **VAL-SEM-002** | Semantic     | Major        | Role shall not be modelled as permanent entity type without independent identity.                |
| **VAL-SEM-003** | Semantic     | Major        | Relationship preferred name shall express one controlled meaning from domain to range.           |
| **VAL-SEM-004** | Semantic     | Major        | Definition shall include scope or exclusions where nearby concepts may be confused.              |
| **VAL-SEM-005** | Semantic     | Moderate     | Class shall support an approved competency question or stable business need.                     |
| **VAL-CTX-001** | Context      | Critical     | Jurisdictional assertion shall identify applicable country or jurisdiction and effective period. |
| **VAL-CTX-002** | Context      | Major        | Contextual role shall identify role, context, scope and valid dates where material.              |
| **VAL-CTX-003** | Context      | Major        | Project and asset status shall be represented separately.                                        |
| **VAL-CTX-004** | Context      | Moderate     | Country-specific term shall retain local preferred label and enterprise mapping.                 |
| **VAL-TMP-001** | Temporal     | Major        | Historical assertion shall not be overwritten by a current value where time changes meaning.     |
| **VAL-TMP-002** | Temporal     | Major        | Date precision shall be recorded and shall not be overstated.                                    |
| **VAL-TMP-003** | Temporal     | Moderate     | Superseded items shall identify effective date and replacement where applicable.                 |
| **VAL-EVD-001** | Evidence     | Critical     | Critical assertion shall have authoritative evidence or documented internal approval.            |
| **VAL-EVD-002** | Evidence     | Major        | Source shall be identifiable, dated and linked at the level needed to reproduce the assertion.   |
| **VAL-EVD-003** | Evidence     | Major        | Derived assertion shall retain method and supporting source assertions.                          |
| **VAL-EVD-004** | Evidence     | Moderate     | Confidence shall not be recorded without source and verification context.                        |
| **VAL-IDN-001** | Identity     | Critical     | Records shall not be merged solely on name similarity.                                           |
| **VAL-IDN-002** | Identity     | Major        | External identifier match shall be reviewed for issuer, jurisdiction and validity.               |
| **VAL-IDN-003** | Identity     | Major        | Potential duplicates shall remain separate and linked until identity is resolved.                |
| **VAL-QTY-001** | Quantity     | Critical     | Material quantity shall include unit, concept and basis.                                         |
| **VAL-QTY-002** | Quantity     | Major        | IT load, electrical demand and thermal capacity shall not be conflated.                          |
| **VAL-QTY-003** | Quantity     | Major        | Financial value shall include currency, date and value basis.                                    |
| **VAL-REL-001** | Relationship | Critical     | Relationship instance shall comply with approved domain and range.                               |
| **VAL-REL-002** | Relationship | Major        | Inverse relationship shall not be stored as an independent contradictory fact.                   |
| **VAL-REL-003** | Relationship | Major        | Material relationship shall include required qualifiers and evidence.                            |
| **VAL-REL-004** | Relationship | Moderate     | Transitivity or symmetry shall not be assumed unless explicitly approved.                        |
| **VAL-CQ-001**  | Competency   | Major        | Priority competency question shall be answerable or have a documented gap.                       |
| **VAL-CQ-002**  | Competency   | Moderate     | Ontology extension shall use the smallest change sufficient to answer the business question.     |
| **VAL-CHG-001** | Change       | Critical     | Semantic change shall include impact and migration assessment.                                   |
| **VAL-CHG-002** | Change       | Major        | Deprecated item shall identify reason, replacement and effective date.                           |
| **VAL-CHG-003** | Change       | Major        | Migration shall preserve source evidence and historical interpretation.                          |
| **VAL-GOV-001** | Governance   | Major        | Every active ontology item shall have an accountable owner.                                      |
| **VAL-GOV-002** | Governance   | Moderate     | Review trigger shall be defined for volatile jurisdictional or technical concepts.               |
| **VAL-GOV-003** | Governance   | Moderate     | Known waiver shall identify risk, owner and closure date.                                        |
| **VAL-PUB-001** | Publication  | Major        | Released manual shall contain aligned TOC, registers, issue history and cross-references.        |

# Appendix L - Ontology Change and Migration Record Standard

| **Record field**              | **Minimum content**                                                                 |
|-------------------------------|-------------------------------------------------------------------------------------|
| **Change ID**                 | Persistent identifier for the change request and decision.                          |
| **Requested by / date**       | Originator and date of request.                                                     |
| **Change type**               | Editorial, additive, restrictive, semantic, deprecation, retirement or emergency.   |
| **Business justification**    | Decision, competency question, defect or requirement driving the change.            |
| **Affected items**            | Classes, relationships, vocabularies, records, documents and queries.               |
| **Alternatives considered**   | Options reviewed, including no change.                                              |
| **Semantic impact**           | How meaning, classification or inference changes.                                   |
| **Compatibility impact**      | Backward compatibility and historical interpretation.                               |
| **Migration method**          | No migration, one-to-one, split, merge, reclassify, manual review or retain legacy. |
| **Validation plan**           | Rules, samples and competency questions used to prove the change.                   |
| **Decision**                  | Approved, rejected, deferred or withdrawn, with rationale.                          |
| **Approver / effective date** | Accountable approval and release date.                                              |
| **Implementation owner**      | Person or role responsible for migration and communication.                         |
| **Closure evidence**          | Validation outcome, migrated population and unresolved issues.                      |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Change-control rule<br />
</strong>No ontology change is complete when the manual wording is edited. Completion requires an approved decision, affected-record treatment, validation and communication to dependent manuals or implementations.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# Appendix M - Revision 0 Readiness Matrix

| **Readiness area**          | **Revision 0 requirement**                                                      | **Status**                 | **Action before / after baseline**                                       |
|-----------------------------|---------------------------------------------------------------------------------|----------------------------|--------------------------------------------------------------------------|
| **Foundation model**        | Classes, roles, relationships, assertions, evidence and lifecycle defined.      | Ready                      | Consolidate terminology and remove minor duplication.                    |
| **Core taxonomy**           | Enterprise classes established across principal business domains.               | Ready                      | Confirm final register codes during Rev 0 QA.                            |
| **UAE extension**           | Minimum geography, authority, licence and classification concepts defined.      | Ready with controlled gaps | Populate detailed verified authority terms during country research.      |
| **KSA extension**           | Minimum geography, authority, registration and classification concepts defined. | Ready with controlled gaps | Populate detailed verified authority terms during country research.      |
| **Sector extensions**       | Priority sector concepts defined at market-intelligence level.                  | Ready                      | Do not expand discipline detail until a live use case requires it.       |
| **Role catalogue**          | Contextual roles and assignment requirements defined.                           | Ready                      | Test against real target-company and project records.                    |
| **Relationship model**      | Core relationship definitions, qualifiers and constraints established.          | Ready                      | Validate inverse and context use during first population sprint.         |
| **Controlled vocabularies** | Initial cross-enterprise vocabularies established.                              | Ready with controlled gaps | EDSM to define code-list implementation and version storage.             |
| **Validation**              | Structural, semantic, contextual, evidence and change rules established.        | Ready                      | Run sample validation against first UAE/KSA records.                     |
| **Change governance**       | Change categories, migration and deprecation rules established.                 | Ready                      | Create first operational change register during implementation.          |
| **Competency questions**    | Thirty priority questions documented.                                           | Ready                      | Use as acceptance tests during EKAM/EDSM and market population.          |
| **EKAM interface**          | Knowledge and publication boundary identified.                                  | Ready                      | EKAM to define modules, retrieval and assembly.                          |
| **EDSM interface**          | Semantic/physical boundary identified.                                          | Ready                      | EDSM to translate approved concepts into schemas.                        |
| **PWBS interface**          | Implementation activities identified.                                           | Ready                      | PWBS to assign sequence, owners and effort.                              |
| **Publication controls**    | Cumulative issue, TOC, bookmarks, registers and QA workflow established.        | Ready for consolidation    | Perform full editorial, nomenclature and cross-reference pass for Rev 0. |

# Appendix N - Implementation Profile Register

| **Profile ID** | **Profile**          | **Required conformance**                  | **Primary use**                                                                    | **Owner**               |
|----------------|----------------------|-------------------------------------------|------------------------------------------------------------------------------------|-------------------------|
| **PROF-CORE**  | Core Identity        | L1 minimum; L2 for material intelligence. | All controlled entity and relationship records.                                    | Ontology Owner          |
| **PROF-CNTY**  | Country Intelligence | L2.                                       | UAE/KSA authorities, licences, jurisdictions and market records.                   | Country Domain Steward  |
| **PROF-SECT**  | Sector Intelligence  | L2; L3 for priority decision questions.   | Data centres, healthcare, airports, rail, district cooling and major developments. | Sector Domain Steward   |
| **PROF-BPLN**  | Business Planning    | L3.                                       | Business-model, investment, capability, risk and opportunity analysis.             | Business Domain Steward |

# Appendix O - External Mapping Record Standard

| **Field**                            | **Mandatory**   | **Description**                                                                     |
|--------------------------------------|-----------------|-------------------------------------------------------------------------------------|
| **Mapping ID**                       | Yes             | Persistent identifier for the crosswalk record.                                     |
| **External source and owner**        | Yes             | Authority, standard, dataset, client or supplier responsible for the external term. |
| **Source version / date**            | Yes             | Edition, release, effective date or retrieval date.                                 |
| **External code / label / language** | Yes             | Term exactly as published.                                                          |
| **Falcon concept PFID**              | Yes             | Approved enterprise concept.                                                        |
| **Mapping type**                     | Yes             | Exact, close, broader, narrower, related or no mapping.                             |
| **Scope and jurisdiction**           | Yes             | Where and when the mapping is valid.                                                |
| **Rationale and evidence**           | Yes             | Definition comparison and source references.                                        |
| **Owner / reviewer / status**        | Yes             | Accountability and lifecycle.                                                       |
| **Supersession record**              | When applicable | Replacement mapping and effective date.                                             |

# Appendix P - Query and Derived Assertion Register

| **Record type**         | **Minimum fields**                                                                                                                            |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **Competency question** | Question ID, business purpose, scope, filters, required classes and relationships, expected answer form, owner and test status.               |
| **Derivation rule**     | Rule ID, purpose, version, inputs, preconditions, expression or logic, temporal treatment, confidence method, output and validation examples. |
| **Derived assertion**   | Assertion ID, rule version, input assertions, execution date, result, confidence, status and invalidation trigger.                            |
| **Query result**        | Question ID, execution date, filters, result set, coverage statement, source limitations and reviewer.                                        |

# Appendix Q - Stewardship Responsibility Matrix

| **Controlled activity**         | **Accountable**          | **Responsible**            | **Consulted**                    | **Evidence of completion**                                    |
|---------------------------------|--------------------------|----------------------------|----------------------------------|---------------------------------------------------------------|
| **Foundation semantic change**  | Ontology Owner           | Assigned Domain Steward    | Data Steward; Reviewer           | Approved change record and validation result.                 |
| **Country or sector extension** | Ontology Owner           | Country / Sector Steward   | Programme Director; Data Steward | Definition, examples, competency tests and impact assessment. |
| **External mapping**            | Domain Steward           | Data Steward               | Ontology Owner; Reviewer         | Approved crosswalk record.                                    |
| **Derived rule**                | Business or Domain Owner | Rule Author / Data Steward | Ontology Owner; Reviewer         | Rule definition, test cases and release approval.             |
| **Baseline release**            | Programme Director       | Ontology Owner             | All nominated stewards           | Signed closure checklist and issued controlled package.       |

# Appendix R - Revision 0 Closure Checklist

| **Check**                   | **Acceptance evidence**                                                                  | **Status**                    |
|-----------------------------|------------------------------------------------------------------------------------------|-------------------------------|
| **Document integration**    | Issues 0.1-0.4 consolidated; duplicate and obsolete transitional text removed.          | Complete                      |
| **Terminology consistency** | Foundation terms and codes checked against the MDR and internal registers.               | Complete - internal baseline review |
| **Register completeness**   | Required class, relationship, role, vocabulary, mapping and validation records included for the Revision 0 scope. | Complete for Rev 0 scope |
| **Validation closure**      | No unresolved critical or major internal validation findings.                            | Complete - internal review    |
| **Competency questions**    | Minimum viable competency-question set defined; live data testing will occur during initial implementation. | Defined; implementation test deferred |
| **Downstream interfaces**   | EKAM, EDSM and PWBS inputs are explicit.                                                  | Complete                      |
| **Governance nominations**  | Owner and domain steward roles defined; named nominations remain an organisational decision. | Pending organisation decision |
| **Approval**                | Programme Director approves Revision 0 baseline.                                         | Pending approval              |
