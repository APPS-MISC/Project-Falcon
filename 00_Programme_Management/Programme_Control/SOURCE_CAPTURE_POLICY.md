# Project Falcon - Source Capture and Preservation Policy

## Purpose

This policy keeps Project Falcon evidence traceable, refreshable and usable by future people and agents while respecting licensing, confidentiality and access restrictions.

## Minimum record for every source

Record the source ID, publisher, controlled title, publication date, access date, authority tier, canonical URL or local path, preservation status, purpose, affected asset, claim relationship and review trigger.

## What to archive

Archive a permitted local original or controlled extract where the source is:

- decision-critical to a recommendation, opportunity score or gate decision;
- authoritative legal, regulatory, procurement, budget or statistical evidence;
- volatile, frequently revised, session-bound or likely to move;
- a dataset used for a material calculation or figure;
- difficult to retrieve consistently; or
- required for audit, challenge or reproducibility.

Where redistribution is restricted, retain only what is permitted: metadata, citation, retrieval instructions, licensed extract, checksum or internal access reference.

## Preservation classes

| Class | Meaning | Required treatment |
|---|---|---|
| A | Archived original | Store the permitted original, checksum, retrieval date and complete metadata |
| B | Controlled extract | Store a permitted extract with scope, provenance and usage limitation |
| C | Link and metadata | Store canonical link, complete metadata and review trigger |
| D | Access-restricted | Store metadata and internal retrieval instructions; do not copy restricted content |

## Source reuse and `14_Miscellaneous_Data`

Every deliverable must update the source lineage under `14_Miscellaneous_Data`, even where it introduces no new external source. A synthesis asset may reference upstream source IDs rather than duplicate files, but it must record:

- upstream source IDs and evidence register;
- source additions, if any;
- transformations, scoring and derived figures;
- evidence cut-off;
- affected claims and decisions; and
- confirmation that no unregistered evidence was introduced.

## Review triggers

Use a specific event where possible: new law or amendment, government reorganisation, new budget, statistics release, project award, procurement change, source URL failure, controlled issue or scheduled review.

## Quality rules

- Prefer authoritative primary sources over commentary.
- Use secondary sources to triangulate, not replace, authoritative evidence.
- Do not overwrite an archived original when a new revision appears; add a new version and relate it to the prior record.
- Keep downloaded filenames controlled and map them to the source register.
- Revalidate live URLs before controlled issue.
- Record unresolved contradictions and do not manufacture consensus.
- Treat downloaded files as sources, not automatically as governed enterprise knowledge.
