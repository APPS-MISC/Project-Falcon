#!/usr/bin/env python3
"""Validate Project Falcon repository controls using the Python standard library only."""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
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
