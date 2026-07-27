#!/usr/bin/env python3
"""Validate Project Falcon repository controls using the Python standard library only."""

from __future__ import annotations

import csv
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
