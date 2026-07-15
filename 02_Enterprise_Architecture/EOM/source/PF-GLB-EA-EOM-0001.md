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
Issue 0.1 - Foundation Ontology</strong></th>
</tr>
</thead>
<tbody>
</tbody>
</table>

| **Volume**          | II - Enterprise Architecture Series     |
|---------------------|-----------------------------------------|
| **Status**          | Authored Issue - For Stakeholder Review |
| **Classification**  | Internal Strategic                      |
| **Issue Date**      | 15 July 2026                            |
| **Parent Document** | PF-GLB-GOV-MDR-0001 Rev 0               |

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Issue Scope<br />
</strong>Issue 0.1 establishes the minimum enterprise ontology required to support the Project Falcon foundation manuals, UAE and KSA intelligence, business planning and future engineering operations. It defines core entity classes, contextual roles, relationship categories, persistent identifiers and controlled terminology without prescribing the physical database schema.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# Document Control

| **Document Number**       | PF-GLB-EA-EOM-0001                                                            |
|---------------------------|-------------------------------------------------------------------------------|
| **Title**                 | Enterprise Ontology Manual                                                    |
| **Issue**                 | Issue 0.1                                                                     |
| **Status**                | Authored Issue - For Stakeholder Review                                       |
| **Classification**        | Internal Strategic                                                            |
| **Document Owner**        | Project Falcon Programme Director                                             |
| **Custodian**             | Enterprise Architecture / Knowledge Lead                                      |
| **Parent Document**       | PF-GLB-GOV-MDR-0001 Rev 0                                                     |
| **Dependencies**          | Approved Project Falcon architecture decisions and MDR controlled terminology |
| **Downstream Interfaces** | PF-GLB-EA-EKAM-0001; PF-GLB-EA-EDSM-0001; PF-GLB-EA-PWBS-0001                 |

## Revision and Issue History

| **Issue** | **Date**     | **Description**                                                                                                                                                    | **Status**             |
|-----------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Issue 0.1 | 15 July 2026 | Initial authored issue defining the foundation ontology, core entity taxonomy, role model, relationship taxonomy, identifier principles and controlled vocabulary. | For stakeholder review |

## Approval Matrix

| **Role**                       | **Name**                      | **Action**                                          | **Status** |
|--------------------------------|-------------------------------|-----------------------------------------------------|------------|
| Prepared by                    | Project Falcon Authoring Team | Prepare and self-check                              | Complete   |
| Enterprise architecture review | To be nominated               | Review ontology structure and downstream interfaces | Pending    |
| Business review                | To be nominated               | Confirm practical relevance to UAE/KSA objectives   | Pending    |

## Document Purpose

This manual establishes the authoritative language and conceptual model used to represent the people, organisations, projects, assets, regulations, commercial events, technical systems and knowledge required by Project Falcon. It prevents the same organisation or project from being modelled inconsistently across country reports, databases, financial models and future AI-assisted applications.

# Table of Contents

This contents list is compiled for Issue 0.1. Page references are based on the issued PDF pagination.

**1. Executive Summary** **5**

> 1.1 Purpose and business relevance 5
>
> 1.2 Issue 0.1 outcomes 5
>
> 1.3 Foundation manual sequence 5

**2. Purpose, Scope and Boundaries** **6**

> 2.1 Purpose 6
>
> 2.2 Objectives 6
>
> 2.3 In-scope ontology components 6
>
> 2.4 Exclusions 6
>
> 2.5 Interfaces with other Project Falcon manuals 6
>
> 2.6 Ontology extension levels 6

**3. Governing Ontology Principles** **8**

> 3.1 Business-first and minimum sufficient structure 8
>
> 3.2 One persistent identity, multiple contextual roles 8
>
> 3.3 Explicit relationships and evidence 8
>
> 3.4 Controlled terminology and aliases 8
>
> 3.5 Temporal and jurisdictional context 8
>
> 3.6 Human accountability and maintainability 8

**4. Foundation Ontology Model** **9**

> 4.1 Core components 9
>
> 4.2 Concepts, instances and assertions 9
>
> 4.3 Knowledge assertion pattern 9
>
> 4.4 Status and lifecycle 9
>
> 4.5 Domain extensions 9

**5. Core Entity Taxonomy** **10**

> 5.1 Geographic and jurisdictional entities 10
>
> 5.2 Organisations and organisational units 10
>
> 5.3 People, positions and teams 10
>
> 5.4 Programmes, projects, packages and assets 10
>
> 5.5 Sectors, services and capabilities 10
>
> 5.6 Regulatory, standard and document entities 11
>
> 5.7 Commercial and procurement entities 11
>
> 5.8 Technical systems and equipment 11
>
> 5.9 Knowledge, evidence and decision entities 11
>
> 5.10 Events and milestones 11

**6. Entity and Role Rules** **13**

> 6.1 Roles are contextual 13
>
> 6.2 Multiple concurrent roles 13
>
> 6.3 Time-bound and jurisdiction-bound roles 13
>
> 6.4 Role hierarchy and specialisation 13
>
> 6.5 Common modelling errors 14

**7. Relationship Taxonomy** **14**

> 7.1 Relationship design rules 14
>
> 7.2 Geographic and jurisdictional relationships 14
>
> 7.3 Ownership, control and funding 14
>
> 7.4 Project delivery and procurement 14
>
> 7.5 Regulatory and compliance 14
>
> 7.6 Supply chain and technical relationships 15
>
> 7.7 Commercial and knowledge relationships 15
>
> 7.8 Temporal validity and relationship confidence 15

**8. Persistent Identifiers and Naming** **16**

> 8.1 Persistent Falcon Identifier 16
>
> 8.2 PFID structure 16
>
> 8.3 Document numbers versus object identifiers 16
>
> 8.4 Names, aliases and multilingual records 16
>
> 8.5 Duplicate, merger and succession handling 16

**9. Controlled Vocabulary and Classification** **17**

> 9.1 Controlled term requirements 17
>
> 9.2 Status vocabularies 17
>
> 9.3 Country, sector and project-stage vocabularies 17
>
> 9.4 Evidence and confidence vocabularies 17
>
> 9.5 Vocabulary change control 17

**10. Initial Foundation Class Register** **18**

> 10.1 Geographic and jurisdiction classes 18
>
> 10.2 Organisation and person classes 18
>
> 10.3 Project and asset classes 18
>
> 10.4 Business, commercial and procurement classes 19
>
> 10.5 Technical and engineering classes 19
>
> 10.6 Knowledge, evidence and governance classes 20

**11. Governance, Validation and Extension** **21**

> 11.1 Ownership and decision rights 21
>
> 11.2 Ontology quality tests 21
>
> 11.3 New class and relationship approval 21
>
> 11.4 Country and sector extensions 21
>
> 11.5 Review triggers and supersession 21
>
> 11.6 Anti-patterns 22

**12. Downstream Manual Interfaces** **22**

> 12.1 Interface with EKAM 22
>
> 12.2 Interface with EDSM 22
>
> 12.3 Interface with PWBS 22
>
> 12.4 Issue 0.1 completion statement 22

**Appendix A - Abbreviations** **23**

**Appendix B - Initial Relationship Register** **24**

**Appendix C - Worked Ontology Examples** **25**

# 1. Executive Summary

## 1.1 Purpose and business relevance

Project Falcon will accumulate market, regulatory, commercial and technical information from multiple countries, sectors and sources. Without a common ontology, the same real-world party may be classified differently in separate reports, a role may be mistaken for a legal identity, and relationships such as ownership, operation, design responsibility or approval authority may be recorded ambiguously. These inconsistencies would weaken market analysis, business planning, due diligence and future AI retrieval.

The Enterprise Ontology Manual establishes the minimum shared language required to prevent that outcome. It defines what object classes exist, how persistent identities are distinguished from contextual roles, how relationships are expressed, and how claims remain connected to evidence, time and jurisdiction.

## 1.2 Issue 0.1 outcomes

- A foundation entity taxonomy covering geography, organisations, people, projects, assets, sectors, commercial activities, technical systems and knowledge.

- A formal separation between persistent entities and the roles those entities perform in a specific project, contract, market or time period.

- An initial relationship taxonomy for ownership, funding, procurement, delivery, regulation, supply chain, technical systems and evidence.

- Persistent identifier and naming principles suitable for UAE and KSA records, multilingual names, aliases, mergers and organisational change.

- Controlled vocabulary rules for statuses, sectors, project stages, evidence levels and confidence assessments.

- Defined interfaces to the EKAM, EDSM and PWBS without attempting to duplicate their scope.

## 1.3 Foundation manual sequence

<img src="/mnt/data/eom01_repo_source/media/image1.png" style="width:6.85in;height:3.19667in" alt="Image: image1.png" />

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

<img src="/mnt/data/eom01_repo_source/media/image2.png" style="width:6.85in;height:3.19667in" alt="Image: image2.png" />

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

<img src="/mnt/data/eom01_repo_source/media/image3.png" style="width:6.85in;height:3.74467in" alt="Image: image3.png" />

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
<th><strong>Issue 0.1 Status<br />
</strong>Issue 0.1 establishes the foundation ontology and is complete for stakeholder review. It is sufficient to commence the EKAM architecture while detailed physical schemas remain deferred to the EDSM. Future EOM issues may expand controlled vocabularies and sector extensions, but shall not alter the core entity-role-relationship model without an approved architecture decision.</th>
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
