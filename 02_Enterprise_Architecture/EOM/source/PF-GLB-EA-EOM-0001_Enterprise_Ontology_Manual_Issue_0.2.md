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
Issue 0.2 - Country, Sector and Role Extensions</strong></th>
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
</strong>Issue 0.2 retains the approved foundation ontology and adds the
country, sector and role extensions required for practical UAE and KSA
market intelligence, business planning and target-sector analysis. It
defines domain profiles, jurisdiction extension classes, sector
concepts, contextual role registers, relationship constraints and
competency questions without prescribing physical database tables.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# Document Control

| **Document Number**       | PF-GLB-EA-EOM-0001                                                            |
|---------------------------|-------------------------------------------------------------------------------|
| **Title**                 | Enterprise Ontology Manual                                                    |
| **Issue**                 | Issue 0.2                                                                     |
| **Status**                | Authored Issue - For Stakeholder Review                                       |
| **Classification**        | Internal Strategic                                                            |
| **Document Owner**        | Project Falcon Programme Director                                             |
| **Custodian**             | Enterprise Architecture / Knowledge Lead                                      |
| **Parent Document**       | PF-GLB-GOV-MDR-0001 Rev 0                                                     |
| **Dependencies**          | Approved Project Falcon architecture decisions and MDR controlled terminology |
| **Downstream Interfaces** | PF-GLB-EA-EKAM-0001; PF-GLB-EA-EDSM-0001; PF-GLB-EA-PWBS-0001                 |

## Revision and Issue History

| **Issue** | **Date**     | **Description**                                                                                                                                                                                  | **Status**             |
|-----------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------|
| Issue 0.1 | 15 July 2026 | Initial authored issue defining the foundation ontology, core entity taxonomy, role model, relationship taxonomy, identifier principles and controlled vocabulary.                               | For stakeholder review |
| Issue 0.2 | 15 July 2026 | Cumulative issue adding enterprise domain profiles, UAE and KSA jurisdiction extensions, target-sector ontologies, contextual role catalogue, relationship constraints and competency questions. | For stakeholder review |

## Approval Matrix

| **Role**                       | **Name**                      | **Action**                                          | **Status** |
|--------------------------------|-------------------------------|-----------------------------------------------------|------------|
| Prepared by                    | Project Falcon Authoring Team | Prepare and self-check                              | Complete   |
| Enterprise architecture review | To be nominated               | Review ontology structure and downstream interfaces | Pending    |
| Business review                | To be nominated               | Confirm practical relevance to UAE/KSA objectives   | Pending    |

## Document Purpose

This manual establishes the authoritative language and conceptual model
used to represent the people, organisations, projects, assets,
regulations, commercial events, technical systems and knowledge required
by Project Falcon. It prevents the same organisation or project from
being modelled inconsistently across country reports, databases,
financial models and future AI-assisted applications.

# Table of Contents

This contents list is compiled for Issue 0.2. Page references are based
on the issued PDF pagination.

**1. Executive Summary** **6**

> 1.1 Purpose and business relevance 6
>
> 1.2 Issue 0.1 outcomes 6
>
> 1.3 Foundation manual sequence 6
>
> 1.4 Issue 0.2 extensions 6

**2. Purpose, Scope and Boundaries** **8**

> 2.1 Purpose 8
>
> 2.2 Objectives 8
>
> 2.3 In-scope ontology components 8
>
> 2.4 Exclusions 8
>
> 2.5 Interfaces with other Project Falcon manuals 8
>
> 2.6 Ontology extension levels 8

**3. Governing Ontology Principles** **10**

> 3.1 Business-first and minimum sufficient structure 10
>
> 3.2 One persistent identity, multiple contextual roles 10
>
> 3.3 Explicit relationships and evidence 10
>
> 3.4 Controlled terminology and aliases 10
>
> 3.5 Temporal and jurisdictional context 10
>
> 3.6 Human accountability and maintainability 10

**4. Foundation Ontology Model** **11**

> 4.1 Core components 11
>
> 4.2 Concepts, instances and assertions 11
>
> 4.3 Knowledge assertion pattern 11
>
> 4.4 Status and lifecycle 11
>
> 4.5 Domain extensions 11

**5. Core Entity Taxonomy** **12**

> 5.1 Geographic and jurisdictional entities 12
>
> 5.2 Organisations and organisational units 12
>
> 5.3 People, positions and teams 12
>
> 5.4 Programmes, projects, packages and assets 12
>
> 5.5 Sectors, services and capabilities 12
>
> 5.6 Regulatory, standard and document entities 13
>
> 5.7 Commercial and procurement entities 13
>
> 5.8 Technical systems and equipment 13
>
> 5.9 Knowledge, evidence and decision entities 13
>
> 5.10 Events and milestones 13

**6. Entity and Role Rules** **15**

> 6.1 Roles are contextual 15
>
> 6.2 Multiple concurrent roles 15
>
> 6.3 Time-bound and jurisdiction-bound roles 15
>
> 6.4 Role hierarchy and specialisation 15
>
> 6.5 Common modelling errors 16

**7. Relationship Taxonomy** **16**

> 7.1 Relationship design rules 16
>
> 7.2 Geographic and jurisdictional relationships 16
>
> 7.3 Ownership, control and funding 16
>
> 7.4 Project delivery and procurement 16
>
> 7.5 Regulatory and compliance 16
>
> 7.6 Supply chain and technical relationships 17
>
> 7.7 Commercial and knowledge relationships 17
>
> 7.8 Temporal validity and relationship confidence 17

**8. Persistent Identifiers and Naming** **18**

> 8.1 Persistent Falcon Identifier 18
>
> 8.2 PFID structure 18
>
> 8.3 Document numbers versus object identifiers 18
>
> 8.4 Names, aliases and multilingual records 18
>
> 8.5 Duplicate, merger and succession handling 18

**9. Controlled Vocabulary and Classification** **19**

> 9.1 Controlled term requirements 19
>
> 9.2 Status vocabularies 19
>
> 9.3 Country, sector and project-stage vocabularies 19
>
> 9.4 Evidence and confidence vocabularies 19
>
> 9.5 Vocabulary change control 19

**10. Initial Foundation Class Register** **20**

> 10.1 Geographic and jurisdiction classes 20
>
> 10.2 Organisation and person classes 20
>
> 10.3 Project and asset classes 20
>
> 10.4 Business, commercial and procurement classes 21
>
> 10.5 Technical and engineering classes 21
>
> 10.6 Knowledge, evidence and governance classes 22

**11. Governance, Validation and Extension** **23**

> 11.1 Ownership and decision rights 23
>
> 11.2 Ontology quality tests 23
>
> 11.3 New class and relationship approval 23
>
> 11.4 Country and sector extensions 23
>
> 11.5 Review triggers and supersession 23
>
> 11.6 Anti-patterns 24

**12. Downstream Manual Interfaces** **24**

> 12.1 Interface with EKAM 24
>
> 12.2 Interface with EDSM 24
>
> 12.3 Interface with PWBS 24
>
> 12.4 Issue 0.1 completion statement 24

**13. Enterprise Domain Profiles** **25**

> 13.1 Purpose and profile rules 25
>
> 13.2 Geography and jurisdiction profile 25
>
> 13.3 Organisation and people profile 25
>
> 13.4 Programme, project and asset profile 26
>
> 13.5 Market, business and commercial profile 26
>
> 13.6 Regulation, standards and approvals profile 26
>
> 13.7 Engineering systems, equipment and products profile 27
>
> 13.8 Knowledge, evidence and governance profile 27

**14. UAE and KSA Country Extensions** **28**

> 14.1 Country extension design rules 28
>
> 14.2 UAE geographic and jurisdiction classes 28
>
> 14.3 UAE organisation, licensing and authority classes 28
>
> 14.4 KSA geographic and jurisdiction classes 29
>
> 14.5 KSA organisation, licensing and authority classes 29
>
> 14.6 Cross-country normalisation rules 29
>
> 14.7 Country extension implementation priorities 29

**15. Target-Sector Ontology Extensions** **30**

> 15.1 Sector extension design rules 30
>
> 15.2 Data centres and mission-critical facilities 30
>
> 15.3 Healthcare 30
>
> 15.4 Airports 31
>
> 15.5 Metro and rail 31
>
> 15.6 District cooling and central energy plants 31
>
> 15.7 Commercial, mixed-use and hospitality 31
>
> 15.8 Infrastructure, industrial and government facilities 32

**16. Contextual Role Catalogue** **33**

> 16.1 Role categories and assignment pattern 33
>
> 16.2 Corporate, ownership and investment roles 33
>
> 16.3 Client, developer, operator and user roles 33
>
> 16.4 Design, advisory and assurance roles 34
>
> 16.5 Construction and delivery roles 34
>
> 16.6 Regulatory and authority roles 34
>
> 16.7 Supply-chain and service roles 34
>
> 16.8 Commercial and procurement roles 35
>
> 16.9 Role assignment minimum information 35

**17. Relationship Constraints and Qualifiers** **36**

> 17.1 Relationship instance requirements 36
>
> 17.2 Direction and inverse relationships 36
>
> 17.3 Domain and range constraints 36
>
> 17.4 Cardinality guidance 36
>
> 17.5 Relationship qualifiers 36
>
> 17.6 Temporal validity and succession 36
>
> 17.7 Evidence and confidence 37
>
> 17.8 Invalid relationship patterns 37

**18. Competency Questions and Practical Use Cases** **38**

> 18.1 Purpose 38
>
> 18.2 Market-entry and country questions 38
>
> 18.3 Client, ownership and relationship questions 38
>
> 18.4 Project pipeline and procurement questions 38
>
> 18.5 Regulatory and standards questions 38
>
> 18.6 Commercial and business-model questions 39
>
> 18.7 Technical and sector questions 39
>
> 18.8 Ontology sufficiency tests 39
>
> 18.9 Issue 0.2 completion statement 39

**Appendix A - Abbreviations** **40**

**Appendix B - Initial Relationship Register** **41**

**Appendix C - Worked Ontology Examples** **42**

**Appendix D - Detailed Role Register** **43**

**Appendix E - Country Extension Class Register** **45**

**Appendix F - Target-Sector Extension Class Register** **46**

**Appendix G - Competency Question Register** **47**

# 1. Executive Summary

## 1.1 Purpose and business relevance

Project Falcon will accumulate market, regulatory, commercial and
technical information from multiple countries, sectors and sources.
Without a common ontology, the same real-world party may be classified
differently in separate reports, a role may be mistaken for a legal
identity, and relationships such as ownership, operation, design
responsibility or approval authority may be recorded ambiguously. These
inconsistencies would weaken market analysis, business planning, due
diligence and future AI retrieval.

The Enterprise Ontology Manual establishes the minimum shared language
required to prevent that outcome. It defines what object classes exist,
how persistent identities are distinguished from contextual roles, how
relationships are expressed, and how claims remain connected to
evidence, time and jurisdiction.

## 1.2 Issue 0.1 outcomes

- A foundation entity taxonomy covering geography, organisations,
  people, projects, assets, sectors, commercial activities, technical
  systems and knowledge.

- A formal separation between persistent entities and the roles those
  entities perform in a specific project, contract, market or time
  period.

- An initial relationship taxonomy for ownership, funding, procurement,
  delivery, regulation, supply chain, technical systems and evidence.

- Persistent identifier and naming principles suitable for UAE and KSA
  records, multilingual names, aliases, mergers and organisational
  change.

- Controlled vocabulary rules for statuses, sectors, project stages,
  evidence levels and confidence assessments.

- Defined interfaces to the EKAM, EDSM and PWBS without attempting to
  duplicate their scope.

## 1.3 Foundation manual sequence

<img src="media/image1.png"
style="width:6.85in;height:3.19667in" alt="Image: image1.png" />

*Figure 1 - Position of the EOM within the five approved Project Falcon
foundation manuals.*

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Executive Position<br />
</strong>The EOM is not a database specification and is not intended to
catalogue every possible engineering term. It defines the stable core
language needed to make the UAE and KSA intelligence and
business-planning work consistent, searchable and reusable.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

## 1.4 Issue 0.2 extensions

Issue 0.2 converts the foundation ontology into a practical extension
model for the two initial countries and the target sectors identified in
the MDR. It does not attempt to complete detailed discipline taxonomies.
Instead, it defines the minimum additional classes, roles and
relationships required to conduct market analysis, identify projects and
clients, map related organisations, assess regulatory context and
compare business opportunities.

- Enterprise domain profiles that group the ontology into maintainable
  business and engineering areas.

- UAE and KSA extension classes for geography, authorities, legal and
  licensing context, and local market classifications.

- Target-sector extensions for data centres, healthcare, airports, rail,
  district cooling, commercial developments and infrastructure.

- A controlled catalogue of contextual roles used to represent owners,
  affiliates, clients, consultants, contractors, operators, suppliers
  and regulators.

- Relationship constraints and competency questions that test whether
  the ontology can answer practical market-entry and engineering
  questions.

# 2. Purpose, Scope and Boundaries

## 2.1 Purpose

The purpose of the EOM is to define a governed enterprise ontology for
Project Falcon. The ontology shall provide a consistent basis for
describing real-world entities, assigning contextual roles, recording
relationships, classifying knowledge and maintaining traceability
between findings and evidence.

## 2.2 Objectives

- Provide a single, controlled definition for common enterprise
  concepts.

- Support reliable comparison across UAE, KSA, sectors, business models
  and time periods.

- Reduce duplicate records and inconsistent naming.

- Preserve the difference between an entity, its role, its attributes
  and the claims made about it.

- Support downstream structured data, knowledge retrieval and document
  generation.

- Remain practical for a small market-entry team while scaling to a
  larger regional engineering organisation.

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

- Physical database tables, column types, keys and validation
  constraints, which belong in the EDSM.

- Document chunking, search, retrieval and knowledge-lifecycle
  implementation, which belong in the EKAM.

- Programme activities, resources, schedule and deliverable sequencing,
  which belong in the PWBS.

- Detailed design ontologies for every HVAC, electrical, fire, ICT or
  construction object during the foundation phase.

- Custom software, user interfaces, APIs, production knowledge graphs or
  autonomous AI agents.

- Normative legal interpretations or substitution for local professional
  advice.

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

The ontology shall contain only the structure needed to support
decisions, analysis, controlled knowledge and foreseeable
implementation. New concepts shall not be added solely because they are
academically interesting or technically possible.

## 3.2 One persistent identity, multiple contextual roles

A real-world entity receives one persistent identity. Owner, client,
operator, consultant, contractor, supplier and similar concepts are
normally roles attached to that identity within a stated context.

## 3.3 Explicit relationships and evidence

Important connections shall be represented as typed relationships rather
than implied by narrative text. Strategic claims shall remain traceable
to evidence, valid dates, assumptions and confidence.

## 3.4 Controlled terminology and aliases

Each approved concept shall have one preferred term and definition.
Alternative names, abbreviations, legacy names, trading names and Arabic
transliterations may be recorded as aliases without creating duplicate
identities.

## 3.5 Temporal and jurisdictional context

Roles, relationships, licences, project statuses and regulatory
requirements may change. The ontology shall allow a valid-from date,
valid-to date and governing jurisdiction where these affect meaning.

## 3.6 Human accountability and maintainability

The ontology must remain understandable and maintainable by business,
engineering and research staff. Automated classification may assist, but
approval of new core concepts and material relationships remains a human
governance responsibility.

<img src="media/image2.png"
style="width:6.85in;height:3.19667in" alt="Image: image2.png" />

*Figure 2 - Foundation ontology components and the evidence-linked
assertion pattern.*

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

The ontology distinguishes between a concept and an instance.
Organisation is a concept; a named legal entity is an instance. Data
Centre Operator is a role concept; an organisation performing that role
at a specific facility is a contextual role assignment. The statement
that the organisation operates the facility is an assertion that should
carry source, date and confidence metadata.

## 4.3 Knowledge assertion pattern

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Assertion Pattern<br />
</strong>Subject entity + typed relationship + object entity or value +
role/context + valid time + jurisdiction + evidence + confidence.</th>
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

Entities are not deleted merely because they cease operating or a
project completes. Their status changes, and historical names,
relationships and valid periods are retained. This is essential for
competitor analysis, project history, lessons learned, corporate
succession and regulatory traceability.

## 4.5 Domain extensions

The enterprise core shall remain small. Country, sector and discipline
extensions may add specialised classes, attributes and relationship
types, but they shall inherit the enterprise identity, evidence and
governance rules. An extension shall not redefine an approved core
concept under a different name.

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

Owner, developer, client, operator, consultant, contractor,
manufacturer, distributor, investor and authority shall normally be
represented as roles assigned to an organisation in relation to a
project, asset, contract, jurisdiction or event. This preserves one
organisation identity while allowing different responsibilities to be
recorded accurately.

## 6.2 Multiple concurrent roles

An organisation may simultaneously perform several roles. A hyperscale
cloud company may fund a project, lease the site, act as client for the
construction contract and operate the completed facility. These roles
shall not be collapsed into separate organisation records or reduced to
a single label.

<img src="media/image3.png"
style="width:6.85in;height:3.74467in" alt="Image: image3.png" />

*Figure 3 - One organisation identity with multiple contextual role
assignments.*

## 6.3 Time-bound and jurisdiction-bound roles

A role assignment shall permit valid-from and valid-to dates. Where
relevant, it shall also identify the applicable project, asset, contract
or jurisdiction. An organisation may cease being the operator while
remaining the owner, or may hold an approved-consultant status in one
authority jurisdiction but not another.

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

- Creating separate organisation records for the same company because it
  performs different roles.

- Treating a trading name, brand or business unit as a new legal entity
  without evidence.

- Assigning a role without identifying the project, asset, contract or
  jurisdiction that gives it meaning.

- Recording an unverified market rumour as a permanent role or
  relationship.

- Failing to close or supersede a role when the operator, consultant or
  contractor changes.

# 7. Relationship Taxonomy

## 7.1 Relationship design rules

- Relationships shall be directional and named using an active verb or
  clear predicate.

- The inverse relationship shall be defined where it improves retrieval,
  for example owns / is owned by.

- Material relationships shall carry valid time, source and confidence
  where the relationship may change or is not self-evident.

- A relationship shall not be used as a substitute for an entity, role
  or event.

- New relationship types shall be reused across domains where the
  meaning is genuinely identical.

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

Every governed ontology instance shall receive a Persistent Falcon
Identifier (PFID). The identifier is immutable and remains attached to
the real-world entity even if its name, ownership, status or role
changes. Display names are editable; identity is not.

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

- Preferred English name: controlled display name used in
  English-language publications.

- Official legal name: name recorded in the relevant registration or
  statutory source.

- Arabic name: official or verified Arabic-script name where available.

- Transliteration: standardised Latin-script representation of an Arabic
  name.

- Trading name or brand: recorded as an alias linked to the legal
  entity.

- Former name: retained with valid dates and succession references.

- Common abbreviation: retained for search but not treated as the sole
  identifier.

## 8.5 Duplicate, merger and succession handling

Potential duplicates shall be flagged and reviewed rather than
automatically merged. Where two records represent the same entity, one
PFID is retained and the other is redirected as a deprecated duplicate.
Mergers, acquisitions, demergers and legal succession are recorded as
events and relationships; historical identities are not overwritten.

# 9. Controlled Vocabulary and Classification

## 9.1 Controlled term requirements

A controlled vocabulary term shall have a unique code, preferred label,
definition, status, owner and effective date. Synonyms may be recorded,
but downstream assets shall use the preferred label unless an official
source is being quoted.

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

New values shall be added only when an existing term cannot represent
the required distinction without material loss of meaning. Renaming a
preferred term shall retain the former label as an alias. Deleting a
value is prohibited where historical records use it; values are instead
deprecated and mapped to a successor where appropriate.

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

A proposed core addition shall identify the business problem, proposed
term, definition, examples, parent concept, relationships, expected data
fields and impact on existing records. Additions that only affect one
country, sector or discipline should normally be implemented as
extensions rather than changes to the enterprise core.

## 11.4 Country and sector extensions

UAE and KSA extensions may define local authority types, legal
structures, registration classes, procurement mechanisms and geographic
hierarchies. Sector extensions may define data-centre capacity, hospital
classification, airport asset types, district-cooling plants or rail
systems. Extensions shall retain the enterprise core identity, evidence
and role rules.

## 11.5 Review triggers and supersession

- Approval or revision of the EKAM or EDSM exposes a conflict with the
  ontology.

- A country or sector workstream repeatedly requires a concept that
  cannot be represented clearly.

- Duplicate records, ambiguous roles or inconsistent relationship usage
  become material.

- A new business model or service line introduces genuinely new
  enterprise concepts.

- A regulatory or corporate change requires new jurisdictional
  classifications.

- A core term is found to be misleading, overlapping or impractical in
  implementation.

## 11.6 Anti-patterns

- Creating a new class for every source-specific label.

- Using free text where a controlled relationship or status is required.

- Treating a role as a separate company identity.

- Embedding current organisational charts into permanent class
  definitions.

- Assigning certainty to unverified intelligence because it appears in
  multiple copied sources.

- Building detailed equipment taxonomies before a business or
  engineering use case exists.

- Changing PFIDs when display names, ownership or status changes.

# 12. Downstream Manual Interfaces

## 12.1 Interface with EKAM

The EKAM shall use EOM entity classes, roles, relationships, assertions
and evidence categories to define how knowledge is captured, structured,
reviewed, linked and reused. It shall not redefine ontology terms.

## 12.2 Interface with EDSM

The EDSM shall translate the conceptual ontology into implementable
schemas. It shall define mandatory and optional attributes, data types,
primary and foreign keys, relationship tables, validation rules,
controlled vocabularies and migration requirements. Where a physical
design cannot implement an EOM requirement without material complexity,
the issue shall be returned for architecture review rather than silently
reinterpreted.

## 12.3 Interface with PWBS

The PWBS shall identify the work packages required to extend, populate,
validate and maintain ontology-controlled content during UAE, KSA,
sector and business-planning work. It shall also define the sequence in
which country and sector extensions are developed.

## 12.4 Issue 0.1 completion statement

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<thead>
<tr class="header">
<th><strong>Issue 0.1 Status<br />
</strong>Issue 0.1 establishes the foundation ontology and is complete
for stakeholder review. It is sufficient to commence the EKAM
architecture while detailed physical schemas remain deferred to the
EDSM. Future EOM issues may expand controlled vocabularies and sector
extensions, but shall not alter the core entity-role-relationship model
without an approved architecture decision.</th>
</tr>
</thead>
<tbody>
</tbody>
</table>

# 13. Enterprise Domain Profiles

## 13.1 Purpose and profile rules

Domain profiles organise related ontology classes without creating
separate or competing ontologies. Every profile uses the enterprise core
rules for identity, roles, relationships, evidence, time and
jurisdiction. A profile may define specialised child classes and
preferred relationships only where these support an approved Project
Falcon use case.

<img src="media/image4.png"
style="width:6.85in;height:3.88167in" alt="Image: image4.png" />

*Figure 4 - Enterprise ontology domain profiles used to organise
country, sector and business extensions.*

## 13.2 Geography and jurisdiction profile

The geography and jurisdiction profile distinguishes physical location
from administrative, regulatory and service boundaries. A project may be
physically located in one city, subject to a municipal planning area,
served by a utility territory and regulated by a separate civil-defence
or sector authority. These boundaries shall be represented as separate
entities and relationships rather than compressed into one location
field.

| **Sub-profile**              | **Ontology rule**                                                                             |
|------------------------------|-----------------------------------------------------------------------------------------------|
| **Physical geography**       | Country, first-level administrative area, city, district, site and coordinates.               |
| **Administrative geography** | Municipality, governorate, development area and planning boundary.                            |
| **Economic geography**       | Free zone, economic zone, industrial city, concession area and investment zone.               |
| **Authority jurisdiction**   | Defined territory or activity over which an authority exercises a function.                   |
| **Utility territory**        | Service area for electricity, water, sewerage, district cooling or telecommunications.        |
| **Market region**            | Analytical grouping used for market comparison; it is not automatically a legal jurisdiction. |

## 13.3 Organisation and people profile

The organisation and people profile represents legal entities,
organisational units, brands, joint ventures, consortiums, people,
positions and teams. Corporate ownership and affiliation are explicit
relationships. Market labels such as developer, consultant, contractor,
operator or supplier are contextual roles and shall not replace the
organisation class.

| **Class group**                | **Purpose**                                                                                                        |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Legal entity**               | Persistent organisation registered or constituted under a legal regime.                                            |
| **Organisational unit**        | Branch, division, department, office or business unit belonging to an organisation.                                |
| **Joint venture / consortium** | Structured collaboration represented as an organisation or arrangement according to its legal and commercial form. |
| **Brand / trading name**       | Alias or market identity linked to the legal entity that owns or uses it.                                          |
| **Person**                     | Persistent human identity with privacy and access restrictions appropriate to the use case.                        |
| **Position and team**          | Organisational context for responsibilities, approvals and public decision-maker mapping.                          |

## 13.4 Programme, project and asset profile

Programmes, projects, packages and physical assets are separate
concepts. A programme may contain projects; a project may contain
contract packages; a package may deliver or modify assets; and assets
may contain systems and equipment. Project status and asset operational
status shall not be treated as the same state.

| **Class**               | **Definition focus**                                                                             |
|-------------------------|--------------------------------------------------------------------------------------------------|
| **Programme**           | Coordinated set of projects or initiatives pursuing a strategic outcome.                         |
| **Project**             | Time-bound undertaking that creates, changes or studies an asset or service.                     |
| **Package**             | Defined scope within a project, including design, construction, supply or commissioning package. |
| **Asset**               | Persistent physical or digital item with lifecycle, ownership and operating context.             |
| **Facility / building** | Asset designed for a defined operational or occupancy purpose.                                   |
| **System / equipment**  | Functional technical objects contained within or serving an asset.                               |

## 13.5 Market, business and commercial profile

This profile supports market sizing, opportunity qualification, sales
planning, contracting and financial modelling. A market opportunity may
exist before a formal tender. A tender, proposal and contract are
separate entities with distinct dates, parties, values, statuses and
evidence.

| **Concept**              | **Use**                                                                                               |
|--------------------------|-------------------------------------------------------------------------------------------------------|
| **Market / segment**     | Analytical scope defined by geography, sector, service or client type.                                |
| **Capability / service** | What the enterprise can perform or offer; independent of current organisational structure.            |
| **Opportunity**          | Potential engagement or project pursuit that has not necessarily entered procurement.                 |
| **Tender / proposal**    | Procurement request and the response submitted by an organisation or consortium.                      |
| **Contract / package**   | Binding or controlled commercial arrangement and its defined scope.                                   |
| **Cost / fee / budget**  | Financial concepts retained as separate records where comparison, versioning or evidence is required. |

## 13.6 Regulation, standards and approvals profile

Regulations, codes, standards, guidelines, specifications, licences,
registrations, permits and approvals are distinct. An authority may
issue, administer, enforce or approve under a regulatory instrument. A
project or organisation may be subject to several instruments with
different jurisdictions, versions and effective dates.

| **Class group**            | **Distinction**                                                                          |
|----------------------------|------------------------------------------------------------------------------------------|
| **Regulatory instrument**  | Legislation, regulation, code or mandatory requirement.                                  |
| **Standard / guideline**   | Technical or professional reference that may be mandatory through adoption or contract.  |
| **Specification**          | Project, client or authority requirement applied to a defined scope.                     |
| **Licence / registration** | Permission or recognised status held by an organisation or person.                       |
| **Permit / approval**      | Decision authorising a submission, activity, construction stage, occupancy or operation. |
| **Requirement**            | Atomic obligation or condition derived from an instrument or specification.              |

## 13.7 Engineering systems, equipment and products profile

Engineering concepts are introduced at a level that supports market
intelligence, scope definition and technical comparison. The enterprise
core shall represent discipline, system, subsystem, equipment, product,
performance requirement, design criterion, test and commissioning
result. Detailed equipment and calculation ontologies are deferred until
a specific engineering workflow requires them.

| **Concept**               | **Rule**                                                                                                         |
|---------------------------|------------------------------------------------------------------------------------------------------------------|
| **Discipline**            | Mechanical, electrical, fire and life safety, controls, ICT, hydraulics, structural and related technical areas. |
| **System / subsystem**    | Functional assembly serving an asset, space or process.                                                          |
| **Equipment / component** | Physical item forming part of a system.                                                                          |
| **Product / model**       | Commercially supplied product and model information, separated from installed equipment instances.               |
| **Design criterion**      | Required or adopted performance basis.                                                                           |
| **Test / result**         | Inspection, test or commissioning activity and the resulting evidence.                                           |

## 13.8 Knowledge, evidence and governance profile

Findings, assumptions, constraints, recommendations, decisions, risks,
issues, actions and lessons learned shall remain distinct. Each may
reference source evidence, responsible roles, dates and supersession
relationships. A knowledge module assembles governed content for reuse
but does not erase the underlying source or decision history.

# 14. UAE and KSA Country Extensions

## 14.1 Country extension design rules

Country extensions shall add jurisdiction-specific concepts only where
the enterprise core cannot represent the required meaning. They shall
not duplicate common concepts such as organisation, project, contract,
authority or licence. Legal and regulatory terms shall be represented
conservatively and linked to dated authoritative evidence; the ontology
is not a substitute for legal advice.

<img src="media/image5.png"
style="width:6.85in;height:3.65333in" alt="Image: image5.png" />

*Figure 5 - UAE and KSA extensions add local classifications while
retaining the enterprise core.*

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

- Use enterprise classes for common meaning and country subclasses only
  for genuinely local distinctions.

- Retain official local terms and Arabic names as labels or aliases
  while mapping them to a common enterprise concept.

- Do not assume that similarly named licences, classifications or
  authority roles are equivalent across countries.

- Separate legal presence, professional registration, tender
  prequalification and project-specific approval.

- Record effective dates and source evidence because local requirements
  and organisational responsibilities may change.

- Use comparative categories for analysis only after the underlying
  country-specific records are preserved.

## 14.7 Country extension implementation priorities

| **Priority**   | **Scope**                                                                                                                                                   |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Priority 1** | Country, first-level geography, city, authority, organisation legal presence, licence and project location.                                                 |
| **Priority 2** | Free/economic zones, utility territories, professional registrations, contractor classifications and local-content terms.                                   |
| **Priority 3** | Detailed permit pathways, activity codes, profession grades and authority-specific submission objects when required by a live business or project use case. |

# 15. Target-Sector Ontology Extensions

## 15.1 Sector extension design rules

Sector extensions provide the minimum classes and controlled terms
needed to identify opportunities, compare delivery experience, classify
technical solutions and understand project stakeholders. A sector term
shall not be introduced where an existing project, asset, system or role
class can express the same meaning through attributes or relationships.

<img src="media/image6.png"
style="width:6.85in;height:3.88167in" alt="Image: image6.png" />

*Figure 6 - Target-sector profiles specialise the enterprise core
without creating isolated ontologies.*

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

A role describes what an entity does within a defined context; it does
not create a second identity. The role assignment shall identify the
entity, role type, context, valid dates, evidence and confidence. A
single organisation may hold several roles concurrently or different
roles across projects and countries.

<img src="media/image7.png"
style="width:6.85in;height:3.47067in" alt="Image: image7.png" />

*Figure 7 - Contextual role assignment preserves one identity while
representing several business functions.*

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

A material relationship instance shall identify its subject,
relationship type, object, context, valid time, source and confidence.
Where a relationship carries commercial value, ownership percentage,
package scope, territory or capacity, those are qualifiers on the
relationship rather than attributes of either entity alone.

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

Each controlled relationship shall define allowed subject and object
classes. These constraints prevent statements such as a project
manufacturing equipment or a city being party to a contract unless the
specific use case has been modelled deliberately. Extensions may narrow
the permitted classes but shall not silently broaden a core
relationship.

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

Appointments, ownership, operating responsibility, licences, project
statuses and supplier relationships may change. The earlier relationship
shall remain in history with a valid-to date. Replacement, novation,
acquisition or succession shall be recorded as an event and explicit
relationship rather than by overwriting the earlier record.

## 17.7 Evidence and confidence

The evidence for a relationship shall be assessed independently from the
confidence in the identity of the entities. An organisation may be
confidently identified while its reported role on a project remains
uncertain. Contradictory evidence shall be retained and linked rather
than removed to produce a single convenient narrative.

## 17.8 Invalid relationship patterns

- Using an organisation name as a relationship instead of a typed
  predicate.

- Recording a role without a context.

- Treating an announced intention as an active appointment.

- Treating one project award as evidence of an enterprise-wide
  preferred-supplier relationship.

- Using a current corporate structure to overwrite historical ownership.

- Assigning an approval relationship without identifying the submission,
  activity, jurisdiction or date.

- Inferring exclusivity because only one consultant or contractor is
  publicly known.

# 18. Competency Questions and Practical Use Cases

## 18.1 Purpose

Competency questions are business and engineering questions that the
ontology should be capable of representing and answering once populated
with sufficient evidence. They are not promises that all information is
currently available. They test whether the ontology contains the
necessary concepts, relationships and context before the EDSM and
country intelligence databases are developed.

<img src="media/image8.png"
style="width:6.85in;height:3.47067in" alt="Image: image8.png" />

*Figure 8 - Competency questions connect business decisions to ontology
terms, evidence and reproducible answers.*

## 18.2 Market-entry and country questions

- Which legal-presence, registration and licence concepts must be
  tracked for consultancy, supervision and design-and-construct business
  models in each country?

- Which authorities, utility territories and development-control
  jurisdictions apply to a target project location?

- Which target sectors and cities contain the strongest identifiable
  project pipelines?

- Which country-specific classifications cannot be compared directly and
  require a normalised analytical category?

## 18.3 Client, ownership and relationship questions

- Which target organisations are owners, developers, operators,
  investors or clients for relevant projects?

- Which organisations share a parent, affiliate, investment or
  management relationship that could support market access?

- Which consultants, contractors and suppliers have recurring
  relationships with a target client or developer?

- Which public decision-makers or organisational positions are
  associated with procurement, engineering or asset operations, based
  only on appropriate and lawful sources?

## 18.4 Project pipeline and procurement questions

- Which projects are announced, in design, procurement, construction,
  commissioning or operation?

- Which packages are likely to require MEP design, supervision,
  construction or commissioning services?

- Which appointments and awards are verified, and which remain inferred
  or unconfirmed?

- Which procurement route, framework, prequalification or consortium
  structure applies to an opportunity?

## 18.5 Regulatory and standards questions

- Which authority roles and jurisdictions apply to a proposed service or
  project?

- Which regulations, codes, standards and client specifications apply,
  and for what version and effective period?

- Which licences, registrations, contractor classifications or approvals
  are required or commercially expected?

- Which evidence supports the conclusion and what uncertainty remains?

## 18.6 Commercial and business-model questions

- Which opportunities suit consultancy, construction supervision,
  owner's engineering, commissioning or turnkey MEP delivery?

- Which organisations could act as local partners, joint-venture
  members, subconsultants, subcontractors or preferred suppliers?

- Which project values, fee benchmarks, contract forms and payment terms
  are linked to comparable engagements?

- Where do ownership, client, operator and procurement roles sit within
  a corporate group?

## 18.7 Technical and sector questions

- Which data-centre projects use air cooling, chilled-water cooling,
  district cooling or direct liquid cooling?

- Which facilities require mission-critical commissioning, integrated
  systems testing or specialist reliability assurance?

- Which healthcare, airport, rail or district-energy assets align with
  the enterprise capability profile?

- Which equipment manufacturers, distributors and service providers have
  relevant products and local support relationships?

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
<th><strong>Issue 0.2 Status<br />
</strong>Issue 0.2 establishes the practical country, sector and role
extension model needed to proceed with the EKAM and to define the
initial EDSM schemas. It is sufficient for stakeholder review and for
preparation of the detailed data model. Further discipline-level
ontology shall be deferred until a live engineering or intelligence use
case demonstrates the requirement.</th>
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

A named cloud organisation is represented once as an Organisation
entity. It may hold Owner, Investor, Client and Operator roles for a
named facility during specified periods. The facility is a separate
Asset / Facility entity. Each role assignment is supported by evidence
and may have different valid dates.

## Example 2 - Consultant appointment

A consultant organisation designs a project package under a contract.
The relationship designs links the organisation to the package; partyTo
links the organisation to the contract; the Consultant role provides
context. A later novation or replacement is represented as an event and
new time-bound role assignment rather than overwriting history.

## Example 3 - Regulatory requirement

An authority organisation acts in an Authority role within a defined
jurisdiction. A regulation or code requires a design condition. A
project submission is approved by the authority on a dated regulatory
event. Evidence consists of the official regulation and approval record.

## Example 4 - Market-intelligence finding

A Finding states that a project is likely to enter procurement within
twelve months. Evidence items support or contradict the finding. The
finding carries an observation date, confidence level and assumptions.
When an official tender is issued, a ProcurementEvent is added and the
earlier finding is superseded rather than deleted.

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
