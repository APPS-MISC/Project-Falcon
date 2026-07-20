# Project Falcon - Reusable Deliverable Acceptance Checklist

Use this checklist for every controlled asset before stakeholder review. Record `Pass`, `Fail` or `N/A` with a short evidence reference in the pull request or asset QA record.

## 1. Identity and control

- [ ] Asset ID, title, issue/revision and status agree across source, sidecar, manifest and publications.
- [ ] Repository paths follow the approved workstream structure.
- [ ] Classification, owner, custodian, reviewer and approval state are present.
- [ ] Parent, downstream and supersession relationships are recorded.
- [ ] Superseded outputs remain traceable and are not silently overwritten.

## 2. Scope and decision use

- [ ] Purpose, scope, audience and decision use are explicit.
- [ ] The asset answers its approved business or programme questions.
- [ ] Executive conclusions are supported by the detailed evidence.
- [ ] Assumptions, exclusions, limitations, uncertainty and hold points are visible.
- [ ] The asset does not claim approval, access, revenue or opportunity beyond the evidence.

## 3. Evidence and claims

- [ ] Every material claim maps to one or more registered sources.
- [ ] Primary and authoritative sources are preferred and authority tiers are recorded.
- [ ] Publisher, title, publication/access date, URL or archive path and review trigger are populated.
- [ ] Decision-critical or volatile originals are archived where licensing permits.
- [ ] Time-sensitive legal, procurement, institutional, economic and pipeline claims have been revalidated.
- [ ] Conflicting evidence is reconciled or clearly disclosed.

## 4. Data, figures and calculations

- [ ] Tables and figures have unique identifiers, titles, units, sources and derivation notes.
- [ ] Calculations are reproducible from retained data and assumptions.
- [ ] Derived figures are registered in `DERIVED_FIGURE_INDEX.csv`.
- [ ] Numbers agree between narrative, tables, figures, registers and executive summary.
- [ ] Announced capital and pipeline values are not represented as addressable revenue.

## 5. Metadata and lineage

- [ ] Asset manifest row is complete.
- [ ] YAML sidecar validates against `PF-META-1.0` or the declared successor profile.
- [ ] Sidecar uses canonical field names including `file_paths`.
- [ ] Source manifest and source-usage map are updated.
- [ ] Relationships to upstream and downstream assets are valid.
- [ ] Evidence cut-off, review triggers and next-review dates are present where required.
- [ ] Checksums and metadata-validation status are current.

## 6. Publication quality

- [ ] DOCX and PDF open correctly and use controlled naming.
- [ ] Page layout, headings, tables, figures, contents and cross-references have been visually checked.
- [ ] No draft notes, placeholders, broken links or hidden authoring artefacts remain.
- [ ] The publication status agrees with the operative approval or gate record.
- [ ] Accessibility basics are present: logical headings, readable contrast and useful alternative text where applicable.

## 7. Repository release

- [ ] `PROJECT_STATE.json`, `ROADMAP.csv` and `CHANGELOG.md` reflect the new state.
- [ ] Stakeholder HTML portal has been refreshed when progress changed.
- [ ] `python tools/validate_project_falcon.py` reports no errors.
- [ ] `git lfs status` shows intended binary files under LFS.
- [ ] Branch contains only the intended deliverable or control scope.
- [ ] Pull request explains what changed, why, evidence, limitations, impact and validation.

## Acceptance decision

- [ ] **Ready for stakeholder review** - all mandatory checks pass.
- [ ] **Conditional** - named non-critical actions, owners and due dates are recorded.
- [ ] **Not ready** - blocking gaps remain; do not issue or merge the controlled asset.
