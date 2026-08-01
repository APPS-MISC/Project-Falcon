#!/usr/bin/env python3
"""Validate Project Falcon repository controls using the Python standard library only."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from html import unescape
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "PROJECT_STATE.json"
ROADMAP = ROOT / "00_Programme_Management/Programme_Control/ROADMAP.csv"
MANIFEST = ROOT / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv"
PROFILE = ROOT / "11_Data/Asset_Catalogue/profile/project_falcon_metadata_profile.yaml"
SIDECARS = ROOT / "11_Data/Asset_Catalogue/sidecars"
SOURCE_MANIFEST = ROOT / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv"
SOURCE_USAGE = ROOT / "14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv"
FIGURE_INDEX = ROOT / "14_Miscellaneous_Data/UAE_Research_References/DERIVED_FIGURE_INDEX.csv"
PORTAL = ROOT / "13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html"
OUTLOOK_BASE = (
    ROOT / "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis"
)
OUTLOOK_REGISTERS = OUTLOOK_BASE / "registers/csv"
MOBILISATION_BASE = ROOT / "00_Programme_Management/Phase_1_Mobilisation"
MOBILISATION_REGISTERS = MOBILISATION_BASE / "registers/csv"

ERRORS: list[str] = []
WARNINGS: list[str] = []

REQUIRED_SIDECAR_FIELDS = {
    "asset_id", "asset_class", "title", "country_scope", "domain", "revision",
    "status", "classification", "owner_role", "custodian_role", "issue_date",
    "language", "schema_version", "file_paths",
}


def fail(message: str) -> None:
    ERRORS.append(message)


def warn(message: str) -> None:
    WARNINGS.append(message)


def validate_case_insensitive_paths() -> None:
    """Reject tracked paths that collide on Windows or default macOS filesystems."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        paths = [item for item in result.stdout.split("\0") if item]
    except (FileNotFoundError, subprocess.CalledProcessError):
        paths = [
            path.relative_to(ROOT).as_posix()
            for path in ROOT.rglob("*")
            if path.is_file() and ".git" not in path.relative_to(ROOT).parts
        ]

    seen: dict[str, str] = {}
    for path in sorted(paths):
        folded = path.casefold()
        previous = seen.get(folded)
        if previous is not None and previous != path:
            fail(f"Case-insensitive path collision: {previous} <-> {path}")
        else:
            seen[folded] = path


def read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    if not path.is_file():
        fail(f"Missing required CSV: {path.relative_to(ROOT)}")
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = sorted(required - fields)
        if missing:
            fail(f"{path.relative_to(ROOT)} missing columns: {', '.join(missing)}")
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]


def unique(rows: list[dict[str, str]], field: str, label: str, allow_blank: bool = False) -> None:
    values = [row.get(field, "") for row in rows]
    if not allow_blank and any(not value for value in values):
        fail(f"{label} contains blank {field}")
    duplicates = sorted(v for v, n in Counter(v for v in values if v).items() if n > 1)
    if duplicates:
        fail(f"{label} contains duplicate {field}: {', '.join(duplicates)}")


def split_ids(value: str) -> list[str]:
    return [item.strip() for item in value.split("|") if item.strip()]


def top_level_yaml_keys(text: str) -> set[str]:
    keys: set[str] = set()
    for line in text.splitlines():
        if not line or line.startswith((" ", "\t", "#", "-")):
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):", line)
        if match:
            keys.add(match.group(1))
    return keys


def yaml_scalar(text: str, key: str) -> str:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*['\"]?([^\n'\"]*)", text)
    return match.group(1).strip() if match else ""


def validate_sidecar(path: Path, manifest_row: dict[str, str]) -> None:
    if not path.is_file():
        fail(f"Missing sidecar: {path.relative_to(ROOT)}")
        return
    text = path.read_text(encoding="utf-8-sig")
    keys = top_level_yaml_keys(text)
    missing = sorted(REQUIRED_SIDECAR_FIELDS - keys)
    if missing:
        fail(f"{path.name} missing canonical fields: {', '.join(missing)}")
    if "paths" in keys:
        fail(f"{path.name} uses non-canonical 'paths'; use 'file_paths'")
    asset_id = yaml_scalar(text, "asset_id")
    if asset_id != manifest_row.get("asset_id"):
        fail(f"{path.name} asset_id {asset_id!r} disagrees with manifest {manifest_row.get('asset_id')!r}")
    for key in ("title", "status", "classification"):
        side_value = yaml_scalar(text, key).lower().replace(" ", "_")
        manifest_value = manifest_row.get(key, "").lower().replace(" ", "_")
        if side_value and manifest_value and side_value != manifest_value:
            fail(f"{path.name} {key} disagrees with manifest")
    asset_class = yaml_scalar(text, "asset_class")
    if asset_class in {"market_intelligence_report", "sector_intelligence_report", "decision_package"}:
        for required in ("evidence_cutoff", "source_register"):
            if required not in keys:
                fail(f"{path.name} requires {required} for {asset_class}")



TARGET_SECTOR_ASSETS = {
    "PF-UAE-DCL-MKT-0001", "PF-UAE-AP-MKT-0001", "PF-UAE-RLT-MKT-0001",
    "PF-UAE-HC-MKT-0001", "PF-UAE-CMR-MKT-0001", "PF-UAE-INF-MKT-0001",
    "PF-UAE-IND-MKT-0001",
}
ROW_LINEAGE_TABLES = {
    "claims_register.csv": "source_refs",
    "pipeline_register.csv": "source_refs",
    "standards_register.csv": "source_refs",
    "technical_baseline.csv": "source_refs",
    "capacity_benchmarks.csv": "source_ref",
    "ecosystem_register.csv": "source_refs",
}
CLAIM_TYPES = {"sourced_fact", "transformation", "assumption", "inference", "recommendation", "decision"}
CLAIM_FIELDS = {
    "claim_id", "claim", "claim_type", "source_refs", "transformation_logic",
    "as_of_date", "confidence", "confidence_basis", "limitation",
    "review_status", "accountable_owner",
}
PUBLICATION_SECTIONS = [
    "Purpose, Scope and Evidence Cut-off",
    "Executive Decision",
    "Key Findings",
    "Named Projects, Parties, Unknowns and Sources",
    "Evidenced Relationships",
    "Procurement and Access Routes",
    "Regulatory and Technical Baseline",
    "HVAC/MEP-Specific Technical Implications",
    "Capability and Partner Boundaries",
    "Risks, Conflicts and Evidence Gaps",
    "Point-of-Action Validation Actions",
    "Controlled Source Table",
    "Non-Authorisation Statement",
]
PUBLICATION_ALIASES = {
    "Purpose, Scope and Evidence Cut-off": ["Purpose, Scope and Evidence Cut-off", "Evidence cut-off"],
    "Executive Decision": ["Executive Decision"],
    "Key Findings": ["Key Findings"],
    "Named Projects, Parties, Unknowns and Sources": ["Named Projects, Parties, Unknowns and Sources", "Named projects and evidenced parties"],
    "Evidenced Relationships": ["Evidenced Relationships", "Relationships, procurement and access"],
    "Procurement and Access Routes": ["Procurement and Access Routes", "Relationships, procurement and access"],
    "Regulatory and Technical Baseline": ["Regulatory and Technical Baseline", "Regulatory baseline"],
    "HVAC/MEP-Specific Technical Implications": ["HVAC/MEP-Specific Technical Implications", "HVAC/MEP implications and capability boundaries"],
    "Capability and Partner Boundaries": ["Capability and Partner Boundaries", "HVAC/MEP implications and capability boundaries"],
    "Risks, Conflicts and Evidence Gaps": ["Risks, Conflicts and Evidence Gaps"],
    "Point-of-Action Validation Actions": ["Point-of-Action Validation Actions", "Point-of-action validation"],
    "Controlled Source Table": ["Controlled Source Table", "Controlled sources"],
    "Non-Authorisation Statement": ["Non-Authorisation Statement", "Non-authorisation"],
}

OUTLOOK_PUBLICATION_ALIASES = {
    "Executive Summary": ["Executive Summary"],
    "Controlled Decision": ["Controlled Decision"],
    "Scope and Evidence Boundary": [
        "Scope and Evidence Boundary",
        "Scope, evidence and data-quality controls",
    ],
    "Data Quality and Conflict Resolution": [
        "Data Quality and Conflict Resolution",
        "data-quality controls",
        "Conflict resolution",
    ],
    "Transparent Prioritisation Method": ["Transparent Prioritisation Method"],
    "Core-Sector Validation Priorities": ["Core-Sector Validation Priorities"],
    "Top-20 Project Validation Queue": ["Top-20 Project Validation Queue"],
    "Award-Network and Relationship Findings": ["Award-Network and Relationship Findings"],
    "HVAC/MEP Service Focus and Capability Boundaries": [
        "HVAC/MEP Service Focus and Capability Boundaries",
        "HVAC/MEP focus and capability boundaries",
    ],
    "Recommended 90-Day Validation Programme": ["Recommended 90-Day Validation Programme"],
    "Risks, Evidence Gaps and Further Questions": [
        "Risks, Evidence Gaps and Further Questions",
        "Risks, gaps and further questions",
    ],
    "Controlled Claims": ["Controlled Claims"],
    "Controlled Source Table": ["Controlled Source Table", "Controlled sources"],
    "Non-Authorisation Statement": ["Non-Authorisation Statement", "Non-authorisation"],
}


def sidecar_file_path(text: str, key: str) -> str:
    in_paths = False
    for line in text.splitlines():
        if line.strip() == "file_paths:" and not line.startswith((" ", "\\t")):
            in_paths = True
            continue
        if in_paths and line and not line.startswith("  "):
            break
        if in_paths:
            match = re.match(rf"^  {re.escape(key)}:\s*(.+?)\s*$", line)
            if match:
                return match.group(1).strip().strip("'\\\"")
    return ""


def normalise_publication_text(value: str) -> str:
    value = unescape(re.sub(r"<[^>]+>", " ", value))
    return re.sub(r"\s+", " ", value).casefold()


def validate_uae_closeout(
    assets: list[dict[str, str]],
    sources: list[dict[str, str]],
    usage: list[dict[str, str]],
    state: dict,
) -> None:
    master_by_id = {row.get("source_id", ""): row for row in sources}
    usage_keys = {
        (row.get("asset_id", ""), row.get("local_source_id", ""), row.get("source_id", ""))
        for row in usage
    }
    assets_by_id = {row.get("asset_id", ""): row for row in assets}
    for asset_id in sorted(TARGET_SECTOR_ASSETS):
        asset = assets_by_id.get(asset_id)
        if not asset:
            fail(f"Missing close-out asset {asset_id}")
            continue
        sidecar_path = ROOT / asset.get("sidecar_path", "")
        sidecar_text = sidecar_path.read_text(encoding="utf-8-sig")
        source_register_value = yaml_scalar(sidecar_text, "source_register")
        source_register_path = ROOT / source_register_value
        csv_dir = source_register_path.parent / "csv"
        local_sources = read_csv(
            csv_dir / "source_register.csv",
            {"local_ref", "source_id", "title", "publisher"},
        )
        local_map = {row["local_ref"]: row["source_id"] for row in local_sources}
        for local_id, programme_id in local_map.items():
            if programme_id not in master_by_id:
                fail(f"{asset_id} source {local_id} maps to absent programme source {programme_id}")
            if (asset_id, local_id, programme_id) not in usage_keys:
                fail(f"{asset_id} source {local_id} -> {programme_id} is absent from the source-usage map")
        for filename, ref_field in ROW_LINEAGE_TABLES.items():
            required = {ref_field}
            if filename == "claims_register.csv":
                required |= CLAIM_FIELDS
            rows = read_csv(csv_dir / filename, required)
            all_refs: list[list[str]] = []
            for index, row in enumerate(rows, 2):
                refs = split_ids(row.get(ref_field, ""))
                all_refs.append(refs)
                if not refs:
                    fail(f"{asset_id} {filename}:{index} has no source reference")
                for local_id in refs:
                    if local_id not in local_map:
                        fail(f"{asset_id} {filename}:{index} references absent local source {local_id}")
                if filename == "claims_register.csv":
                    claim_type = row.get("claim_type", "")
                    if claim_type not in CLAIM_TYPES:
                        fail(f"{asset_id} {filename}:{index} has invalid claim type {claim_type!r}")
                    for field in CLAIM_FIELDS:
                        if not row.get(field, ""):
                            fail(f"{asset_id} {filename}:{index} has blank claim-control field {field}")
            if len(rows) > 1 and all(refs == [f"{asset_id.split('-')[2]}-S001"] for refs in all_refs):
                fail(f"{asset_id} {filename} has a blanket S001 mapping")

        markdown_value = sidecar_file_path(sidecar_text, "markdown")
        html_value = sidecar_file_path(sidecar_text, "html")
        docx_value = sidecar_file_path(sidecar_text, "docx")
        markdown_text = (ROOT / markdown_value).read_text(encoding="utf-8-sig")
        html_text = (ROOT / html_value).read_text(encoding="utf-8-sig")
        try:
            with zipfile.ZipFile(ROOT / docx_value) as zf:
                docx_text = zf.read("word/document.xml").decode("utf-8", errors="replace")
        except (OSError, zipfile.BadZipFile, KeyError) as exc:
            fail(f"{asset_id} DOCX content cannot be inspected: {exc}")
            docx_text = ""
        md_norm = normalise_publication_text(markdown_text)
        html_norm = normalise_publication_text(html_text)
        docx_norm = normalise_publication_text(docx_text)
        for section in PUBLICATION_SECTIONS:
            needles = [normalise_publication_text(item) for item in PUBLICATION_ALIASES[section]]
            for form, publication in (("Markdown", md_norm), ("HTML", html_norm), ("DOCX", docx_norm)):
                if not any(needle in publication for needle in needles):
                    fail(f"{asset_id} {form} is missing required section {section!r}")

    stale = "integration remains uncommitted"
    for path in (ROOT / "11_Data/Asset_Catalogue/logs").glob("*_metadata_validation.md"):
        if stale in path.read_text(encoding="utf-8-sig").casefold():
            fail(f"{path.relative_to(ROOT)} contains stale integration wording")

    opportunity_path = (
        ROOT / "03_UAE/01_Country_Intelligence/"
        "Client_Developer_Consultant_and_Opportunity_Register/registers/csv/opportunity_register.csv"
    )
    opportunities = read_csv(
        opportunity_path,
        {
            "opportunity_id", "sector", "market_attractiveness", "access_readiness",
            "qualification_status", "live_procurement_evidence", "confirmed_relationship",
        },
    )
    for row in opportunities:
        if (
            row["live_procurement_evidence"] == "No"
            and row["confirmed_relationship"] == "No"
            and row["qualification_status"] == "Pursuit candidate"
        ):
            fail(f"{row['opportunity_id']} is an unsupported Pursuit candidate")
        if row["sector"] in {"WAT", "PML"} and row["qualification_status"] != "Reference only":
            fail(f"{row['opportunity_id']} in {row['sector']} is not marked Reference only")
        if not row["market_attractiveness"] or not row["access_readiness"]:
            fail(f"{row['opportunity_id']} does not preserve separate attractiveness and access scores")

    policy = state.get("sector_portfolio_policy", {}) if isinstance(state, dict) else {}
    if policy.get("core_active") != ["DC", "DCL", "AP", "RLT", "HC", "CMR", "INF", "IND"]:
        fail("PROJECT_STATE has an incorrect core active sector scope")
    if policy.get("supporting_conditional", {}).get("sectors") != ["PWR"]:
        fail("PROJECT_STATE must define PWR as supporting conditional")
    if policy.get("reference_only", {}).get("sectors") != ["WAT", "PML"]:
        fail("PROJECT_STATE must define WAT and PML as reference-only")


def validate_market_outlook_issue_0_2(
    assets: list[dict[str, str]],
    sources: list[dict[str, str]],
    usage: list[dict[str, str]],
    figures: list[dict[str, str]],
    state: dict,
) -> None:
    asset_id = "PF-UAE-MKT-OUT-0001"
    assets_by_id = {row.get("asset_id", ""): row for row in assets}
    asset = assets_by_id.get(asset_id)
    if not asset:
        fail(f"Missing controlled asset {asset_id}")
        return
    if asset.get("revision") != "Issue 0.2":
        fail(f"{asset_id} manifest revision must be Issue 0.2")
    if asset.get("status") != "stakeholder_review":
        fail(f"{asset_id} must remain stakeholder_review until accountable human approval")

    required_manifest_paths = {
        "markdown_path": ".md",
        "docx_path": ".docx",
        "pdf_path": ".pdf",
        "xlsx_path": ".xlsx",
        "csv_path": ".csv",
    }
    paths: dict[str, Path] = {}
    for field, suffix in required_manifest_paths.items():
        value = asset.get(field, "")
        path = ROOT / value
        paths[field] = path
        if not value or path.suffix.lower() != suffix or not path.is_file():
            fail(f"{asset_id} has invalid or missing {field}: {value!r}")
        elif "Issue_0.2" not in path.name and field not in {"markdown_path", "csv_path"}:
            fail(f"{asset_id} {field} does not identify Issue 0.2")

    scope = read_csv(
        OUTLOOK_REGISTERS / "scope_screen_register.csv",
        {
            "active_project_id", "controlled_portfolio_sector", "portfolio_role",
            "downstream_use", "live_procurement_evidence", "confirmed_relationship",
            "source_ids", "evidence_as_of",
        },
    )
    unique(scope, "active_project_id", f"{asset_id} scope screen")
    roles = Counter(row.get("portfolio_role", "") for row in scope)
    if len(scope) != 42:
        fail(f"{asset_id} scope screen must contain 42 active inputs; found {len(scope)}")
    if roles != Counter({"core_active": 32, "reference_only": 9, "supporting_conditional": 1}):
        fail(f"{asset_id} scope-screen portfolio roles are incorrect: {dict(roles)}")
    for row in scope:
        role = row.get("portfolio_role")
        sector = row.get("controlled_portfolio_sector")
        use = row.get("downstream_use")
        if role == "reference_only" and (sector not in {"WAT", "PML"} or use != "Excluded"):
            fail(f"{asset_id} {row.get('active_project_id')} has invalid reference-only treatment")
        if role == "supporting_conditional" and (sector != "PWR" or use != "Conditional support"):
            fail(f"{asset_id} {row.get('active_project_id')} has invalid PWR treatment")
        if row.get("evidence_as_of") != "2026-07-24":
            fail(f"{asset_id} {row.get('active_project_id')} has an incorrect evidence cut-off")

    projects = read_csv(
        OUTLOOK_REGISTERS / "project_priority_register.csv",
        {
            "rank", "active_project_id", "sector_code", "current_qualification_status",
            "live_procurement_evidence", "confirmed_relationship", "overlap_group",
            "source_refs", "programme_source_ids", "market_priority_score",
            "access_readiness_score", "portfolio_sequencing_score",
        },
    )
    unique(projects, "active_project_id", f"{asset_id} top-20")
    ranks: list[int] = []
    for row in projects:
        try:
            ranks.append(int(row.get("rank", "")))
        except ValueError:
            fail(f"{asset_id} top-20 has a non-integer rank {row.get('rank')!r}")
        if row.get("sector_code") not in {"DC", "DCL", "AP", "RLT", "HC", "CMR", "INF", "IND"}:
            fail(f"{asset_id} top-20 includes out-of-scope sector {row.get('sector_code')!r}")
        if row.get("current_qualification_status") == "Pursuit candidate":
            fail(f"{asset_id} top-20 contains unsupported Pursuit candidate")
        if row.get("live_procurement_evidence") != "No" or row.get("confirmed_relationship") != "No":
            fail(f"{asset_id} top-20 hard-gate values disagree with controlled inputs")
        for score in ("market_priority_score", "access_readiness_score", "portfolio_sequencing_score"):
            if not row.get(score):
                fail(f"{asset_id} {row.get('active_project_id')} has blank {score}")
    if len(projects) != 20 or sorted(ranks) != list(range(1, 21)):
        fail(f"{asset_id} must contain exactly ranks 1-20")
    overlap_counts = Counter(row["overlap_group"] for row in projects if row.get("overlap_group"))
    duplicates = sorted(group for group, count in overlap_counts.items() if count > 1)
    if duplicates:
        fail(f"{asset_id} top-20 repeats overlap groups: {', '.join(duplicates)}")

    local_sources = read_csv(
        OUTLOOK_REGISTERS / "source_register.csv",
        {
            "local_source_id", "reference_id", "reference_type", "title",
            "publisher_or_owner", "reference_date", "controlled_use", "review_trigger",
        },
    )
    unique(local_sources, "local_source_id", f"{asset_id} source register")
    local_ids = {row["local_source_id"] for row in local_sources}
    master_ids = {row.get("source_id", "") for row in sources}
    usage_keys = {
        (row.get("asset_id", ""), row.get("local_source_id", ""), row.get("source_id", ""))
        for row in usage
    }
    programme_rows = [row for row in local_sources if row.get("reference_type") == "programme_source"]
    if len(programme_rows) != 70:
        fail(f"{asset_id} must map 70 programme sources; found {len(programme_rows)}")
    for row in programme_rows:
        local_id = row["local_source_id"]
        source_id = row["reference_id"]
        if source_id not in master_ids:
            fail(f"{asset_id} {local_id} maps to absent programme source {source_id}")
        if (asset_id, local_id, source_id) not in usage_keys:
            fail(f"{asset_id} {local_id} -> {source_id} is absent from the source-usage map")
    for row in projects:
        for local_id in split_ids(row.get("source_refs", "")):
            if local_id not in local_ids:
                fail(f"{asset_id} {row.get('active_project_id')} references absent local source {local_id}")
        for source_id in split_ids(row.get("programme_source_ids", "")):
            if source_id not in master_ids:
                fail(f"{asset_id} {row.get('active_project_id')} references absent programme source {source_id}")

    claims = read_csv(OUTLOOK_REGISTERS / "claims_register.csv", CLAIM_FIELDS)
    unique(claims, "claim_id", f"{asset_id} claims")
    for index, row in enumerate(claims, 2):
        if row.get("claim_type") not in CLAIM_TYPES:
            fail(f"{asset_id} claims_register.csv:{index} has invalid claim type")
        for field in CLAIM_FIELDS:
            if not row.get(field):
                fail(f"{asset_id} claims_register.csv:{index} has blank {field}")
        for local_id in split_ids(row.get("source_refs", "")):
            if local_id not in local_ids:
                fail(f"{asset_id} claim {row.get('claim_id')} references absent local source {local_id}")

    award_rows = read_csv(
        OUTLOOK_REGISTERS / "award_network_register.csv",
        {
            "relationship_id", "sector_code", "relationship_type", "source_refs",
            "programme_source_id", "access_limitation",
        },
    )
    for row in award_rows:
        if row.get("sector_code") in {"WAT", "PML", "PWR"}:
            fail(f"{asset_id} award network contains excluded sector {row.get('sector_code')}")
        if not row.get("source_refs") or not row.get("access_limitation"):
            fail(f"{asset_id} award relationship {row.get('relationship_id')} lacks evidence control")
        for local_id in split_ids(row.get("source_refs", "")):
            if local_id not in local_ids:
                fail(f"{asset_id} award relationship references absent local source {local_id}")
        if row.get("programme_source_id") not in master_ids:
            fail(
                f"{asset_id} award relationship references absent programme source "
                f"{row.get('programme_source_id')}"
            )

    if all(path.is_file() for path in paths.values()):
        markdown = paths["markdown_path"].read_text(encoding="utf-8-sig")
        html_text = paths["docx_path"].with_suffix(".html")
        if not html_text.is_file():
            html_text = ROOT / (
                "13_Publications/HTML/"
                "PF-UAE-MKT-OUT-0001_UAE_Market_Outlook_and_Opportunity_Synthesis_Issue_0.2.html"
            )
        html_value = html_text.read_text(encoding="utf-8-sig") if html_text.is_file() else ""
        try:
            with zipfile.ZipFile(paths["docx_path"]) as archive:
                docx_value = archive.read("word/document.xml").decode("utf-8", errors="replace")
        except (OSError, zipfile.BadZipFile, KeyError) as exc:
            fail(f"{asset_id} DOCX cannot be inspected: {exc}")
            docx_value = ""
        publications = {
            "Markdown": normalise_publication_text(markdown),
            "HTML": normalise_publication_text(html_value),
            "DOCX": normalise_publication_text(docx_value),
        }
        for section, aliases in OUTLOOK_PUBLICATION_ALIASES.items():
            needles = [normalise_publication_text(alias) for alias in aliases]
            for form, value in publications.items():
                if not any(needle in value for needle in needles):
                    fail(f"{asset_id} {form} is missing substantive section {section!r}")

        pdf_bytes = paths["pdf_path"].read_bytes()
        if not pdf_bytes.startswith(b"%PDF") or len(pdf_bytes) < 100_000:
            fail(f"{asset_id} PDF is missing or implausibly small")
        page_count = len(re.findall(rb"/Type\s*/Page\b", pdf_bytes))
        if page_count < 10:
            fail(f"{asset_id} PDF page structure is implausible: {page_count} pages")
        try:
            with zipfile.ZipFile(paths["xlsx_path"]) as archive:
                sheets = [
                    name for name in archive.namelist()
                    if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", name)
                ]
                if len(sheets) != 11:
                    fail(f"{asset_id} XLSX must contain 11 register sheets; found {len(sheets)}")
                if any(name.startswith("xl/externalLinks/") for name in archive.namelist()):
                    fail(f"{asset_id} XLSX contains uncontrolled external links")
        except (OSError, zipfile.BadZipFile) as exc:
            fail(f"{asset_id} XLSX cannot be inspected: {exc}")

    figure_rows = [row for row in figures if row.get("asset_id") == asset_id]
    if len(figure_rows) != 3:
        fail(f"{asset_id} must have exactly three indexed figures; found {len(figure_rows)}")
    for row in figure_rows:
        figure_path = OUTLOOK_BASE / "figures" / row.get("derived_file", "")
        if not figure_path.is_file():
            fail(f"{asset_id} indexed figure is missing: {row.get('derived_file')}")
        elif hashlib.sha256(figure_path.read_bytes()).hexdigest() != row.get("sha256"):
            fail(f"{asset_id} figure checksum mismatch: {row.get('derived_file')}")

    portal_text = PORTAL.read_text(encoding="utf-8-sig") if PORTAL.is_file() else ""
    for needle in (asset_id, "32 core-active", str(len(usage)), str(len(figures)), "Validate, do not pursue"):
        if needle not in portal_text:
            fail(f"Stakeholder portal is missing Issue 0.2 control text {needle!r}")


MOBILISATION_PUBLICATION_ALIASES = {
    "Executive decision": ["Executive decision"],
    "Purpose, scope and evidence cut-off": ["Purpose, scope and evidence cut-off"],
    "Operating model and 90-day sequence": ["Operating model and 90-day sequence", "Operating decision and success standard"],
    "Controlled workstreams": ["Controlled workstreams"],
    "Top-20 project validation queue": ["Top-20 project validation queue"],
    "Evidence requirements": ["Evidence requirements"],
    "Procurement, access and qualification rules": ["Procurement, access and qualification rules"],
    "Capability and partner boundaries": ["Capability and partner boundaries"],
    "Gate M1 readiness criteria": ["Gate M1 readiness criteria"],
    "Governance, cadence and accountability": ["Governance, cadence and accountability", "Governance, review cadence and accountability"],
    "Risks and controls": ["Risks and controls", "Risks and decision controls"],
    "Claims control": ["Claims control"],
    "Controlled sources": ["Controlled sources"],
    "Point-of-action validation actions": ["Point-of-action validation actions"],
    "Non-authorisation statement": ["Non-authorisation statement", "Non-authorisation"],
}


def validate_phase1_uae_validation_issue_0_2(
    assets: list[dict[str, str]],
    sources: list[dict[str, str]],
    usage: list[dict[str, str]],
    figures: list[dict[str, str]],
    state: dict,
) -> None:
    asset_id = "PF-GLB-PLN-MOB-0001"
    asset = next((row for row in assets if row.get("asset_id") == asset_id), None)
    if not asset:
        fail(f"Missing controlled asset {asset_id}")
        return
    if asset.get("revision") != "Issue 0.2":
        fail(f"{asset_id} manifest revision must be Issue 0.2")
    if asset.get("status") != "stakeholder_review":
        fail(f"{asset_id} must remain stakeholder_review until accountable human approval")
    if asset.get("evidence_cutoff") != "2026-07-24":
        fail(f"{asset_id} must retain the 2026-07-24 evidence cut-off")

    required_paths = {
        "markdown_path": ".md",
        "docx_path": ".docx",
        "pdf_path": ".pdf",
        "xlsx_path": ".xlsx",
        "csv_path": ".csv",
    }
    publication_paths: dict[str, Path] = {}
    for field, suffix in required_paths.items():
        value = asset.get(field, "")
        path = ROOT / value
        publication_paths[field] = path
        if not value or path.suffix.lower() != suffix or not path.is_file():
            fail(f"{asset_id} has invalid or missing {field}: {value!r}")
        elif "Issue_0.2" not in path.name and field not in {"markdown_path", "csv_path"}:
            fail(f"{asset_id} {field} does not identify Issue 0.2")

    workstreams = read_csv(
        MOBILISATION_REGISTERS / "workstream_register.csv",
        {"workstream_id", "workstream", "accountable_owner", "acceptance_evidence", "hold_point"},
    )
    actions = read_csv(
        MOBILISATION_REGISTERS / "validation_action_register.csv",
        {
            "rank", "active_project_id", "sector_code", "target_window", "accountable_owner",
            "current_qualification_status", "live_procurement_evidence", "confirmed_relationship",
            "status", "source_refs", "programme_source_ids", "limitation",
        },
    )
    evidence = read_csv(
        MOBILISATION_REGISTERS / "evidence_requirements_register.csv",
        {"requirement_id", "minimum_acceptance", "acceptable_evidence", "current_status", "accountable_owner"},
    )
    gate = read_csv(
        MOBILISATION_REGISTERS / "gate_m1_readiness_register.csv",
        {"criterion_id", "acceptance_threshold", "mandatory", "current_status", "accountable_owner", "decision_effect"},
    )
    cadence = read_csv(
        MOBILISATION_REGISTERS / "cadence_register.csv",
        {"review_id", "relative_week", "focus", "controlled_output", "escalation_rule"},
    )
    risks = read_csv(
        MOBILISATION_REGISTERS / "risk_register.csv",
        {"risk_id", "risk", "control", "accountable_owner", "residual_status"},
    )
    decisions = read_csv(
        MOBILISATION_REGISTERS / "decision_register.csv",
        {"decision_id", "decision", "decision_authority", "current_status", "minimum_basis"},
    )
    claims = read_csv(MOBILISATION_REGISTERS / "claims_register.csv", CLAIM_FIELDS)
    local_sources = read_csv(
        MOBILISATION_REGISTERS / "source_register.csv",
        {
            "local_source_id", "reference_id", "reference_type", "title",
            "canonical_path_or_url", "controlled_use", "review_trigger",
        },
    )

    expected_counts = {
        "workstreams": (len(workstreams), 7),
        "actions": (len(actions), 20),
        "evidence requirements": (len(evidence), 14),
        "Gate M1 criteria": (len(gate), 12),
        "weekly reviews": (len(cadence), 13),
        "risks": (len(risks), 10),
        "decisions": (len(decisions), 8),
        "claims": (len(claims), 8),
    }
    for label, (actual, expected) in expected_counts.items():
        if actual != expected:
            fail(f"{asset_id} must contain {expected} {label}; found {actual}")
    for field, rows, label in (
        ("workstream_id", workstreams, "workstreams"),
        ("active_project_id", actions, "validation actions"),
        ("requirement_id", evidence, "evidence requirements"),
        ("criterion_id", gate, "Gate M1 criteria"),
        ("review_id", cadence, "cadence"),
        ("risk_id", risks, "risks"),
        ("decision_id", decisions, "decisions"),
        ("claim_id", claims, "claims"),
        ("local_source_id", local_sources, "source register"),
    ):
        unique(rows, field, f"{asset_id} {label}")

    ranks: list[int] = []
    allowed_sectors = {"DC", "DCL", "AP", "RLT", "HC", "CMR", "INF", "IND"}
    local_ids = {row.get("local_source_id", "") for row in local_sources}
    master_ids = {row.get("source_id", "") for row in sources}
    usage_keys = {
        (row.get("asset_id", ""), row.get("local_source_id", ""), row.get("source_id", ""))
        for row in usage
    }
    for row in actions:
        try:
            ranks.append(int(row.get("rank", "")))
        except ValueError:
            fail(f"{asset_id} action has non-integer rank {row.get('rank')!r}")
        if row.get("sector_code") not in allowed_sectors:
            fail(f"{asset_id} action includes out-of-scope sector {row.get('sector_code')!r}")
        if row.get("current_qualification_status") == "Pursuit candidate":
            fail(f"{asset_id} contains an unsupported Pursuit candidate")
        if row.get("live_procurement_evidence") != "No" or row.get("confirmed_relationship") != "No":
            fail(f"{asset_id} hard-gate values disagree with the controlled top-20 input")
        for local_id in split_ids(row.get("source_refs", "")):
            if local_id not in local_ids:
                fail(f"{asset_id} {row.get('active_project_id')} references absent local source {local_id}")
        for source_id in split_ids(row.get("programme_source_ids", "")):
            if source_id not in master_ids:
                fail(f"{asset_id} {row.get('active_project_id')} references absent programme source {source_id}")
    if sorted(ranks) != list(range(1, 21)):
        fail(f"{asset_id} must contain exactly ranks 1-20")

    programme_sources = [row for row in local_sources if row.get("reference_type") == "programme_source"]
    controlled_sources = [row for row in local_sources if row.get("reference_type") == "controlled_asset"]
    if len(programme_sources) != 39 or len(controlled_sources) != 10:
        fail(
            f"{asset_id} source register must contain 39 programme and 10 controlled-asset sources; "
            f"found {len(programme_sources)} and {len(controlled_sources)}"
        )
    for row in programme_sources:
        source_id = row.get("reference_id", "")
        local_id = row.get("local_source_id", "")
        if source_id not in master_ids:
            fail(f"{asset_id} {local_id} maps to absent programme source {source_id}")
        if (asset_id, local_id, source_id) not in usage_keys:
            fail(f"{asset_id} {local_id} -> {source_id} is absent from the source-usage map")
    for row in claims:
        if row.get("claim_type") not in CLAIM_TYPES:
            fail(f"{asset_id} claim {row.get('claim_id')} has invalid type {row.get('claim_type')!r}")
        for field in CLAIM_FIELDS:
            if not row.get(field):
                fail(f"{asset_id} claim {row.get('claim_id')} has blank {field}")
        for local_id in split_ids(row.get("source_refs", "")):
            if local_id not in local_ids:
                fail(f"{asset_id} claim {row.get('claim_id')} references absent local source {local_id}")

    html_path = ROOT / "13_Publications/HTML/PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_and_Intelligence_Register_Package_Issue_0.2.html"
    if all(path.is_file() for path in publication_paths.values()) and html_path.is_file():
        markdown = publication_paths["markdown_path"].read_text(encoding="utf-8-sig")
        html_text = html_path.read_text(encoding="utf-8-sig")
        try:
            with zipfile.ZipFile(publication_paths["docx_path"]) as archive:
                docx_text = archive.read("word/document.xml").decode("utf-8", errors="replace")
        except (OSError, zipfile.BadZipFile, KeyError) as exc:
            fail(f"{asset_id} DOCX cannot be inspected: {exc}")
            docx_text = ""
        publications = {
            "Markdown": normalise_publication_text(markdown),
            "HTML": normalise_publication_text(html_text),
            "DOCX": normalise_publication_text(docx_text),
        }
        for section, aliases in MOBILISATION_PUBLICATION_ALIASES.items():
            needles = [normalise_publication_text(alias) for alias in aliases]
            for form, value in publications.items():
                if not any(needle in value for needle in needles):
                    fail(f"{asset_id} {form} is missing substantive section {section!r}")
        pdf_bytes = publication_paths["pdf_path"].read_bytes()
        if not pdf_bytes.startswith(b"%PDF") or len(pdf_bytes) < 100_000:
            fail(f"{asset_id} PDF is missing or implausibly small")
        page_count = len(re.findall(rb"/Type\s*/Page\b", pdf_bytes))
        if page_count < 12:
            fail(f"{asset_id} PDF page structure is implausible: {page_count} pages")
        try:
            with zipfile.ZipFile(publication_paths["xlsx_path"]) as archive:
                sheets = [
                    name for name in archive.namelist()
                    if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", name)
                ]
                if len(sheets) != 11:
                    fail(f"{asset_id} XLSX must contain 11 sheets; found {len(sheets)}")
                if any(name.startswith("xl/externalLinks/") for name in archive.namelist()):
                    fail(f"{asset_id} XLSX contains uncontrolled external links")
        except (OSError, zipfile.BadZipFile) as exc:
            fail(f"{asset_id} XLSX cannot be inspected: {exc}")

    figure_rows = [row for row in figures if row.get("asset_id") == asset_id]
    if len(figure_rows) != 1:
        fail(f"{asset_id} must have exactly one indexed figure; found {len(figure_rows)}")
    for row in figure_rows:
        figure_path = MOBILISATION_BASE / "figures" / row.get("derived_file", "")
        if not figure_path.is_file():
            fail(f"{asset_id} indexed figure is missing: {row.get('derived_file')}")
        elif hashlib.sha256(figure_path.read_bytes()).hexdigest() != row.get("sha256"):
            fail(f"{asset_id} figure checksum mismatch: {row.get('derived_file')}")

    current = state.get("current_work", {}) if isinstance(state, dict) else {}
    if current.get("latest_controlled_asset", {}).get("asset_id") != asset_id:
        fail(f"PROJECT_STATE latest controlled asset must be {asset_id}")
    if current.get("next_controlled_asset", {}).get("asset_id") != asset_id:
        fail(f"PROJECT_STATE next controlled asset must remain {asset_id} for evidence closure")
    portal_text = PORTAL.read_text(encoding="utf-8-sig") if PORTAL.is_file() else ""
    for needle in (asset_id, "90-Day HVAC/MEP Market Validation Programme", str(len(usage)), str(len(figures))):
        if needle not in portal_text:
            fail(f"Stakeholder portal is missing mobilisation control text {needle!r}")

def main() -> int:
    validate_case_insensitive_paths()

    if not STATE.is_file():
        fail("Missing PROJECT_STATE.json")
        state: dict = {}
    else:
        try:
            state = json.loads(STATE.read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, OSError) as exc:
            fail(f"Invalid PROJECT_STATE.json: {exc}")
            state = {}

    if not PROFILE.is_file():
        fail("Missing canonical metadata profile")
    if not PORTAL.is_file():
        fail("Missing stakeholder portal")

    assets = read_csv(MANIFEST, {"asset_id", "title", "status", "classification", "sidecar_path"})
    roadmap = read_csv(ROADMAP, {"sequence", "asset_id", "title", "status", "geography", "next_action"})
    sources = read_csv(SOURCE_MANIFEST, {"source_id", "title", "publisher", "canonical_url", "snapshot_status", "review_trigger", "used_by_assets"})
    usage = read_csv(SOURCE_USAGE, {"source_id", "asset_id", "local_source_id"})
    figures = read_csv(FIGURE_INDEX, {"derived_file", "asset_id", "sha256"})

    unique(assets, "asset_id", "Asset manifest")
    unique(roadmap, "sequence", "Roadmap")
    unique(sources, "source_id", "Source manifest")
    unique(figures, "derived_file", "Figure index")

    asset_ids = {row["asset_id"] for row in assets if row.get("asset_id")}
    source_ids = {row["source_id"] for row in sources if row.get("source_id")}

    validate_uae_closeout(assets, sources, usage, state)
    validate_market_outlook_issue_0_2(assets, sources, usage, figures, state)
    validate_phase1_uae_validation_issue_0_2(assets, sources, usage, figures, state)

    for row in assets:
        sidecar_value = row.get("sidecar_path", "")
        if sidecar_value:
            validate_sidecar(ROOT / sidecar_value, row)
        else:
            fail(f"Asset {row.get('asset_id')} has no sidecar path")
        for field in ("markdown_path", "docx_path", "pdf_path", "xlsx_path", "csv_path"):
            value = row.get(field, "")
            if value and not (ROOT / value).is_file():
                warn(f"Asset {row['asset_id']} references missing path: {value}")

    for row in usage:
        if row.get("source_id") and row["source_id"] not in source_ids:
            fail(f"Usage map references unknown source {row['source_id']}")
        if row.get("asset_id") and row["asset_id"] not in asset_ids:
            warn(f"Usage map references future/unregistered asset {row['asset_id']}")

    for row in figures:
        if row.get("asset_id") and row["asset_id"] not in asset_ids:
            fail(f"Figure {row.get('derived_file')} references unknown asset {row['asset_id']}")
        sha = row.get("sha256", "")
        if sha and not re.fullmatch(r"[0-9a-fA-F]{64}", sha):
            fail(f"Figure {row.get('derived_file')} has invalid SHA-256")

    for row in sources:
        for asset_id in split_ids(row.get("used_by_assets", "")):
            if asset_id not in asset_ids:
                warn(f"Source {row['source_id']} names future/unregistered asset {asset_id}")
        if not row.get("review_trigger"):
            warn(f"Source {row['source_id']} has no review trigger")
        if not row.get("canonical_url") and not row.get("file_name"):
            fail(f"Source {row['source_id']} has neither URL nor archived file")

    snapshot = state.get("portfolio_snapshot", {}) if isinstance(state, dict) else {}
    for key, actual in {
        "controlled_assets": len(assets),
        "evidence_sources": len(sources),
        "source_relationships": len(usage),
        "derived_figures": len(figures),
    }.items():
        expected = snapshot.get(key)
        if expected != actual:
            fail(f"PROJECT_STATE portfolio_snapshot.{key}={expected!r}; register count={actual}")

    registered = Counter(row.get("status", "").lower().replace(" ", "_") for row in assets)
    declared = snapshot.get("asset_status", {}) if isinstance(snapshot, dict) else {}
    for status in ("approved", "published", "stakeholder_review"):
        if declared.get(status) != registered.get(status, 0):
            fail(f"PROJECT_STATE asset_status.{status}={declared.get(status)!r}; manifest={registered.get(status, 0)}")

    roadmap_next = [row for row in roadmap if row.get("status", "").lower() == "next"]
    state_next = state.get("current_work", {}).get("next_controlled_asset", {}).get("asset_id") if isinstance(state, dict) else None
    if len(roadmap_next) != 1:
        fail(f"Roadmap must contain exactly one next asset; found {len(roadmap_next)}")
    elif roadmap_next[0].get("asset_id") != state_next:
        fail(f"PROJECT_STATE next asset {state_next!r} disagrees with roadmap {roadmap_next[0].get('asset_id')!r}")

    if state.get("programme", {}).get("foundation_gate", {}).get("status") != "closed":
        fail("PROJECT_STATE must reflect the operative F0 closure decision")

    print("Project Falcon repository validation")
    print(f"  Assets: {len(assets)}")
    print(f"  Sources: {len(sources)}")
    print(f"  Source relationships: {len(usage)}")
    print(f"  Derived figures: {len(figures)}")
    print(f"  Roadmap rows: {len(roadmap)}")
    print(f"  Warnings: {len(WARNINGS)}")
    for message in WARNINGS:
        print(f"WARNING: {message}")
    if ERRORS:
        print(f"  Errors: {len(ERRORS)}")
        for message in ERRORS:
            print(f"ERROR: {message}")
        return 1
    print("PASS: programme state, registers, paths and canonical sidecars are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
