# Project Falcon — Reusable Deliverable Acceptance Checklist

Use this checklist for every controlled asset before stakeholder review. Record `Pass`, `Fail` or `N/A` with a short evidence reference in the pull request or asset QA report.

## 1. Identity and control

- [ ] Asset ID, title, issue/revision and status agree across the source, publication, manifest and metadata sidecar.
- [ ] Repository paths follow the approved workstream structure.
- [ ] Classification, owner, reviewer and approval state are present.
- [ ] Superseded outputs remain traceable and are not silently overwritten.

## 2. Scope and narrative

- [ ] Purpose, scope, audience and decision use are explicit.
- [ ] The deliverable answers its approved business questions.
- [ ] Executive conclusions are supported by the detailed evidence.
- [ ] Assumptions, exclusions, limitations and uncertainties are visible.

## 3. Evidence and claims

- [ ] Every material claim maps to one or more registered sources.
- [ ] Primary and authoritative sources are preferred and source tiers are recorded.
- [ ] Publication/access dates, publisher, title, URL or archive path and review trigger are populated.
- [ ] Decision-critical or volatile originals are archived where licensing permits.
- [ ] Time-sensitive legal, procurement, institutional, economic and pipeline claims have been revalidated.
- [ ] Conflicting evidence is reconciled or clearly disclosed.

## 4. Data, figures and calculations

- [ ] Tables and figures have unique identifiers, titles, units, sources and derivation notes.
- [ ] Calculations are reproducible from retained data and assumptions.
- [ ] Derived figures are registered in `DERIVED_FIGURE_INDEX.csv`.
- [ ] Numbers agree between narrative, tables, figures and executive summary.

## 5. Metadata and lineage

- [ ] Asset manifest row is complete.
- [ ] Metadata sidecar validates against the applicable schema/profile.
- [ ] Source manifest and source-usage map are updated.
- [ ] Relationships to upstream and downstream assets are recorded.
- [ ] Review triggers and next-review dates are present where required.

## 6. Publication quality

- [ ] DOCX and PDF open correctly and use controlled naming.
- [ ] Page layout, headings, tables, figures, contents and cross-references have been visually checked.
- [ ] No draft notes, placeholders, broken links or hidden authoring artefacts remain.
- [ ] Accessibility basics are present: logical headings, readable contrast and useful alternative text where applicable.

## 7. Repository release

- [ ] `PROJECT_STATE.json`, `ROADMAP.csv` and `CHANGELOG.md` reflect the new state.
- [ ] Stakeholder HTML portal has been refreshed when progress changed.
- [ ] `python tools/validate_project_falcon.py` reports no errors.
- [ ] Branch contains only the intended deliverable scope.
- [ ] Pull request explains what changed, why, impact, evidence and validation.

## Acceptance decision

- [ ] **Ready for stakeholder review** — all required checks pass.
- [ ] **Conditional** — named non-critical actions and owners are recorded.
- [ ] **Not ready** — blocking gaps remain; do not issue the controlled publication.

