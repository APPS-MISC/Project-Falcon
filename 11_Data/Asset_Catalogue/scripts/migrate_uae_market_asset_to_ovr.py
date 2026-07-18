#!/usr/bin/env python3
"""Migrate the obsolete PF-UAE-MKT-GEN-0001/0002 assets to PF-UAE-MKT-OVR-0001.

Dry-run by default. Use --apply to archive obsolete files and patch the authoritative
CSV manifest. Replacement OVR files and sidecars must already have been copied into
the repository from the controlled correction package.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

import yaml

OLD_IDS = ("PF-UAE-MKT-GEN-0001", "PF-UAE-MKT-GEN-0002")
NEW_ID = "PF-UAE-MKT-OVR-0001"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def flatten(value) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "|".join(str(x) for x in value)
    return str(value)


def candidate_old_files(repo: Path) -> list[Path]:
    patterns = [
        "03_UAE/01_Country_Intelligence/Market_Baseline/**/*PF-UAE-MKT-GEN-0001*",
        "03_UAE/01_Country_Intelligence/Market_Baseline/**/*PF-UAE-MKT-GEN-0002*",
        "13_Publications/DOCX/PF-UAE-MKT-GEN-0001*",
        "13_Publications/PDF/PF-UAE-MKT-GEN-0001*",
        "11_Data/Asset_Catalogue/sidecars/PF-UAE-MKT-GEN-0001*",
        "11_Data/Asset_Catalogue/sidecars/PF-UAE-MKT-GEN-0002*",
        "11_Data/Asset_Catalogue/examples/PF-UAE-MKT-GEN-0001*",
        "11_Data/Asset_Catalogue/examples/PF-UAE-MKT-GEN-0002*",
    ]
    found: set[Path] = set()
    for pattern in patterns:
        found.update(p for p in repo.glob(pattern) if p.is_file())
    return sorted(found)


def archive_file(repo: Path, path: Path, archive_root: Path) -> Path:
    rel = path.relative_to(repo)
    dest = archive_root / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path), str(dest))
    return dest


def build_manifest_row(meta: dict, repo: Path, fieldnames: list[str]) -> dict[str, str]:
    fp = meta.get("file_paths") or {}
    row = {key: "" for key in fieldnames}
    mapping = {
        "asset_id": meta.get("asset_id"),
        "asset_class": meta.get("asset_class"),
        "title": meta.get("title"),
        "country_scope": flatten(meta.get("country_scope")),
        "domain": flatten(meta.get("domain")),
        "sector_scope": flatten(meta.get("sector_scope")),
        "revision": meta.get("revision"),
        "status": meta.get("status"),
        "classification": meta.get("classification"),
        "owner_role": meta.get("owner_role"),
        "custodian_role": meta.get("custodian_role"),
        "work_package_id": meta.get("work_package_id"),
        "issue_date": meta.get("issue_date"),
        "effective_date": meta.get("effective_date"),
        "evidence_cutoff": meta.get("evidence_cutoff"),
        "review_due": meta.get("review_due"),
        "language": meta.get("language"),
        "source_register": meta.get("source_register"),
        "parent_assets": flatten(meta.get("parent_assets")),
        "downstream_assets": flatten(meta.get("downstream_assets")),
        "supersedes": flatten(meta.get("supersedes")),
        "keywords": flatten(meta.get("keywords")),
        "schema_version": meta.get("schema_version"),
        "approval_reference": meta.get("approval_reference"),
        "confidence": meta.get("confidence"),
        "markdown_path": fp.get("markdown"),
        "docx_path": fp.get("docx"),
        "pdf_path": fp.get("pdf"),
        "xlsx_path": fp.get("xlsx"),
        "csv_path": fp.get("csv"),
        "sidecar_path": fp.get("sidecar"),
        "metadata_validation": "Valid",
        "last_metadata_sync": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
    }
    for key, value in mapping.items():
        if key in row:
            row[key] = flatten(value)
    for kind, key in (("markdown", "sha256_markdown"), ("docx", "sha256_docx"),
                      ("pdf", "sha256_pdf"), ("xlsx", "sha256_xlsx"),
                      ("csv", "sha256_csv")):
        rel = fp.get(kind)
        target = repo / rel if rel else None
        if key in row and target and target.exists():
            row[key] = sha256(target)
    return row


def patch_manifest(repo: Path, meta: dict, dry_run: bool) -> dict:
    manifest = repo / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv"
    result = {"manifest": str(manifest), "exists": manifest.exists(), "removed_rows": [], "updated_references": 0}
    if not manifest.exists():
        result["warning"] = "Authoritative CSV manifest not found; no manifest patch was applied."
        return result

    with manifest.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    kept = []
    for row in rows:
        if row.get("asset_id") in OLD_IDS:
            result["removed_rows"].append(row.get("asset_id"))
            continue
        for key, value in list(row.items()):
            if not isinstance(value, str):
                continue
            new_value = value.replace(OLD_IDS[0], NEW_ID).replace(OLD_IDS[1], NEW_ID)
            if new_value != value:
                result["updated_references"] += 1
                row[key] = new_value
        kept.append(row)

    new_row = build_manifest_row(meta, repo, fieldnames)
    replaced = False
    for index, row in enumerate(kept):
        if row.get("asset_id") == NEW_ID:
            kept[index] = new_row
            replaced = True
            break
    if not replaced:
        insert_at = next((i for i, r in enumerate(kept) if r.get("asset_id") == "PF-GLB-EA-DAT-0001"), len(kept))
        kept.insert(insert_at, new_row)

    result["new_asset_present"] = True
    result["row_count_after"] = len(kept)
    if not dry_run:
        backup = manifest.with_suffix(".csv.pre_ovr_migration.bak")
        if not backup.exists():
            shutil.copy2(manifest, backup)
        with manifest.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows({k: row.get(k, "") for k in fieldnames} for row in kept)
        result["backup"] = str(backup)
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="Apply changes. Without this flag, report only.")
    args = parser.parse_args()
    repo = args.repo_root.resolve()
    dry_run = not args.apply

    sidecar = repo / "11_Data/Asset_Catalogue/sidecars/PF-UAE-MKT-OVR-0001.yaml"
    if not sidecar.exists():
        raise SystemExit(f"Replacement sidecar not found: {sidecar}")
    meta = yaml.safe_load(sidecar.read_text(encoding="utf-8"))

    old_files = candidate_old_files(repo)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    archive_root = repo / "99_Archive/Superseded_UAE_Market_Baseline_GEN" / stamp
    moved = []
    if args.apply:
        for path in old_files:
            moved.append({"from": str(path), "to": str(archive_file(repo, path, archive_root))})

    manifest_result = patch_manifest(repo, meta, dry_run)
    report = {
        "mode": "apply" if args.apply else "dry-run",
        "repo_root": str(repo),
        "replacement_asset": NEW_ID,
        "obsolete_assets": list(OLD_IDS),
        "obsolete_files_found": [str(p) for p in old_files],
        "files_archived": moved,
        "archive_root": str(archive_root) if args.apply else None,
        "manifest": manifest_result,
        "next_step": "Run full metadata validation, then apply metadata to synchronise front matter, file properties and checksums.",
    }
    log_dir = repo / "11_Data/Asset_Catalogue/logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log = log_dir / "uae_market_ovr_migration_report.json"
    log.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(json.dumps(report, indent=2))
    if dry_run:
        print("\nDRY RUN ONLY. Re-run with --apply after reviewing the report.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
