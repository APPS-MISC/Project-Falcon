#!/usr/bin/env python3
"""Validate Project Falcon programme state and canonical registers.

The validator intentionally uses only the Python standard library so it can run
locally and in GitHub Actions without installing dependencies.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE_PATH = ROOT / "PROJECT_STATE.json"
ROADMAP_PATH = ROOT / "00_Programme_Management/Programme_Control/ROADMAP.csv"
ASSET_PATH = ROOT / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv"
SOURCE_PATH = ROOT / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv"
USAGE_PATH = ROOT / "14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv"
FIGURE_PATH = ROOT / "14_Miscellaneous_Data/UAE_Research_References/DERIVED_FIGURE_INDEX.csv"

errors: list[str] = []
warnings: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def warn(message: str) -> None:
    warnings.append(message)


def read_csv(path: Path, required: set[str]) -> list[dict[str, str]]:
    if not path.is_file():
        fail(f"Missing required CSV: {path.relative_to(ROOT)}")
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = sorted(required - fields)
        if missing:
            fail(f"{path.relative_to(ROOT)} is missing columns: {', '.join(missing)}")
        return [{key: (value or "").strip() for key, value in row.items()} for row in reader]


def check_unique(rows: list[dict[str, str]], field: str, label: str, allow_blank: bool = False) -> None:
    values = [row.get(field, "") for row in rows]
    if not allow_blank and any(not value for value in values):
        fail(f"{label} contains blank {field} values")
    duplicates = sorted(value for value, count in Counter(v for v in values if v).items() if count > 1)
    if duplicates:
        fail(f"{label} contains duplicate {field} values: {', '.join(duplicates)}")


def split_ids(value: str) -> list[str]:
    return [item.strip() for item in value.split("|") if item.strip()]


def main() -> int:
    if not STATE_PATH.is_file():
        fail("Missing PROJECT_STATE.json")
        state: dict = {}
    else:
        try:
            state = json.loads(STATE_PATH.read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, OSError) as exc:
            fail(f"PROJECT_STATE.json is invalid: {exc}")
            state = {}

    assets = read_csv(ASSET_PATH, {"asset_id", "title", "status", "metadata_validation", "sidecar_path"})
    sources = read_csv(SOURCE_PATH, {"source_id", "title", "publisher", "canonical_url", "snapshot_status", "review_trigger", "used_by_assets"})
    usage = read_csv(USAGE_PATH, {"source_id", "asset_id", "local_source_id"})
    figures = read_csv(FIGURE_PATH, {"derived_file", "asset_id", "sha256"})
    roadmap = read_csv(ROADMAP_PATH, {"sequence", "asset_id", "title", "status", "geography", "next_action"})

    check_unique(assets, "asset_id", "Asset manifest")
    check_unique(sources, "source_id", "Source manifest")
    check_unique(figures, "derived_file", "Derived figure index")
    check_unique(roadmap, "sequence", "Roadmap")

    asset_ids = {row["asset_id"] for row in assets if row.get("asset_id")}
    source_ids = {row["source_id"] for row in sources if row.get("source_id")}

    for row in usage:
        if row.get("source_id") and row["source_id"] not in source_ids:
            fail(f"Usage map references unknown source {row['source_id']}")
        if row.get("asset_id") and row["asset_id"] not in asset_ids:
            fail(f"Usage map references unknown asset {row['asset_id']}")

    for row in figures:
        if row.get("asset_id") and row["asset_id"] not in asset_ids:
            fail(f"Figure {row.get('derived_file')} references unknown asset {row['asset_id']}")
        sha = row.get("sha256", "")
        if sha and (len(sha) != 64 or any(char not in "0123456789abcdefABCDEF" for char in sha)):
            fail(f"Figure {row.get('derived_file')} has an invalid SHA-256 value")

    for row in sources:
        for asset_id in split_ids(row.get("used_by_assets", "")):
            if asset_id not in asset_ids:
                warn(f"Source {row['source_id']} names unregistered/future asset {asset_id}")
        if not row.get("review_trigger"):
            warn(f"Source {row['source_id']} has no review trigger")
        if not row.get("canonical_url") and not row.get("file_name"):
            fail(f"Source {row['source_id']} has neither a canonical URL nor an archived file")

    for row in assets:
        for path_field in ("markdown_path", "docx_path", "pdf_path", "xlsx_path", "sidecar_path", "csv_path"):
            value = row.get(path_field, "")
            if value and not (ROOT / value).is_file():
                warn(f"Asset {row['asset_id']} references missing path: {value}")

    snapshot = state.get("portfolio_snapshot", {}) if isinstance(state, dict) else {}
    expected_counts = {
        "controlled_assets": len(assets),
        "evidence_sources": len(sources),
        "source_relationships": len(usage),
        "derived_figures": len(figures),
    }
    for key, actual in expected_counts.items():
        expected = snapshot.get(key)
        if expected != actual:
            fail(f"PROJECT_STATE portfolio_snapshot.{key} is {expected!r}; canonical register count is {actual}")

    registered_status = Counter(row.get("status", "").lower().replace(" ", "_") for row in assets)
    declared_status = snapshot.get("asset_status", {}) if isinstance(snapshot, dict) else {}
    for status in ("approved", "published", "stakeholder_review"):
        if declared_status.get(status) != registered_status.get(status, 0):
            fail(
                f"PROJECT_STATE asset_status.{status} is {declared_status.get(status)!r}; "
                f"asset manifest count is {registered_status.get(status, 0)}"
            )

    next_asset = state.get("current_work", {}).get("next_controlled_asset", {}).get("asset_id") if isinstance(state, dict) else None
    roadmap_next = [row for row in roadmap if row.get("status", "").lower() == "next"]
    if len(roadmap_next) != 1:
        fail(f"Roadmap must contain exactly one next asset; found {len(roadmap_next)}")
    elif roadmap_next[0].get("asset_id") != next_asset:
        fail(f"PROJECT_STATE next asset {next_asset!r} does not match roadmap next asset {roadmap_next[0].get('asset_id')!r}")

    if state.get("programme", {}).get("active_geography") != "UAE":
        warn("Active geography is no longer UAE; confirm this is an approved programme decision")

    print("Project Falcon repository validation")
    print(f"  Assets: {len(assets)}")
    print(f"  Sources: {len(sources)}")
    print(f"  Source relationships: {len(usage)}")
    print(f"  Derived figures: {len(figures)}")
    print(f"  Roadmap rows: {len(roadmap)}")
    print(f"  Warnings: {len(warnings)}")
    for message in warnings:
        print(f"WARNING: {message}")
    if errors:
        print(f"  Errors: {len(errors)}")
        for message in errors:
            print(f"ERROR: {message}")
        return 1
    print("PASS: canonical registers and programme state are consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())

