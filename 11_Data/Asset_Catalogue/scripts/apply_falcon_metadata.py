#!/usr/bin/env python3
r"""
Project Falcon metadata application utility.

Applies canonical YAML sidecar metadata to:
- Markdown YAML front matter
- DOCX core and custom properties
- PDF document information metadata
- CSV asset manifest and SHA-256 fields

Dependencies:
    pip install -r requirements.txt

Examples:
    python apply_falcon_metadata.py --repo-root "C:\Users\EHaykal\Documents\Project Falcon" \
        --metadata "../sidecars/PF-UAE-MKT-GEN-0001.yaml" --apply --update-manifest

    python apply_falcon_metadata.py --repo-root . --metadata-dir "../sidecars" \
        --apply-all --update-manifest

The script does not alter visible DOCX/PDF body text. It should not be used on
digitally signed PDFs. Backups are created before file modification unless
--no-backup is specified.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

import yaml
from pypdf import PdfReader, PdfWriter

ASSET_ID_PATTERN = re.compile(r"^PF-[A-Z0-9]+-[A-Z0-9]+-[A-Z0-9]+-[0-9]{4}$")
WP_PATTERN = re.compile(r"^WP-P[0-5]-WS[0-9]{2}-[0-9]{3}$")
CUSTOM_FMTID = "{D5CDD505-2E9C-101B-9397-08002B2CF9AE}"

NS_CORE = {
    "cp": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
    "dc": "http://purl.org/dc/elements/1.1/",
    "dcterms": "http://purl.org/dc/terms/",
    "dcmitype": "http://purl.org/dc/dcmitype/",
    "xsi": "http://www.w3.org/2001/XMLSchema-instance",
}
NS_CUSTOM = {
    "cp": "http://schemas.openxmlformats.org/officeDocument/2006/custom-properties",
    "vt": "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes",
}
NS_REL = {"r": "http://schemas.openxmlformats.org/package/2006/relationships"}
NS_CT = {"ct": "http://schemas.openxmlformats.org/package/2006/content-types"}

def _xml_text(value) -> str:
    return escape(flatten(value), {'"': '&quot;', "'": '&apos;'})


def _replace_or_insert_xml_element(xml_text: str, tag: str, value: str, root_close: str,
                                   attributes: str = "") -> str:
    pattern = re.compile(rf"<{re.escape(tag)}(?:\s[^>]*)?>.*?</{re.escape(tag)}>", re.DOTALL)
    replacement = f"<{tag}{attributes}>{_xml_text(value)}</{tag}>"
    if pattern.search(xml_text):
        return pattern.sub(replacement, xml_text, count=1)
    if root_close not in xml_text:
        raise ValueError(f"Cannot find XML root close tag {root_close}")
    return xml_text.replace(root_close, replacement + root_close, 1)


def load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Metadata file is not a mapping: {path}")
    return data


def flatten(value) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "|".join(str(x) for x in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return str(value)


def validate_metadata(meta: dict, profile: dict, vocabularies: dict) -> list[str]:
    errors: list[str] = []
    for field in profile.get("required_core_fields", []):
        if field not in meta or meta[field] in (None, "", []):
            errors.append(f"Missing required field: {field}")

    asset_id = meta.get("asset_id", "")
    if asset_id and not ASSET_ID_PATTERN.match(asset_id):
        errors.append(f"Invalid asset_id format: {asset_id}")

    wp = meta.get("work_package_id")
    if wp and not WP_PATTERN.match(wp):
        errors.append(f"Invalid work_package_id format: {wp}")

    checks = {
        "asset_class": "asset_class",
        "status": "asset_status",
        "classification": "classification",
        "language": "language",
        "confidence": "confidence",
    }
    for field, vocab_name in checks.items():
        value = meta.get(field)
        if value:
            allowed = set(vocabularies.get(vocab_name, {}).keys())
            if value not in allowed:
                errors.append(f"{field} value '{value}' is not in vocabulary '{vocab_name}'")

    list_checks = {
        "country_scope": "country_scope",
        "domain": "domain",
        "sector_scope": "sector_scope",
    }
    for field, vocab_name in list_checks.items():
        values = meta.get(field) or []
        allowed = set(vocabularies.get(vocab_name, {}).keys())
        for value in values:
            if value not in allowed:
                errors.append(f"{field} value '{value}' is not in vocabulary '{vocab_name}'")

    if meta.get("asset_class") in {
        "market_intelligence_report", "sector_intelligence_report", "decision_package"
    }:
        for field in ("evidence_cutoff", "source_register"):
            if not meta.get(field):
                errors.append(f"{field} is required for {meta.get('asset_class')}")

    if meta.get("status") in {"approved", "published"}:
        for field in ("effective_date", "approval_reference"):
            if not meta.get(field):
                errors.append(f"{field} is required for status {meta.get('status')}")

    if meta.get("asset_class") == "controlled_register":
        file_paths = meta.get("file_paths") or {}
        if not file_paths.get("xlsx") and not file_paths.get("csv"):
            errors.append("controlled_register requires file_paths.xlsx or file_paths.csv")

    return errors


def make_backup(path: Path) -> None:
    backup = path.with_suffix(path.suffix + ".bak")
    if not backup.exists():
        shutil.copy2(path, backup)


def update_markdown(path: Path, meta: dict, backup: bool) -> None:
    if not path.exists():
        raise FileNotFoundError(path)
    if backup:
        make_backup(path)
    text = path.read_text(encoding="utf-8")
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            body = text[end + 5 :]
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True).rstrip()
    path.write_text(f"---\n{front}\n---\n\n{body.lstrip()}", encoding="utf-8")


def ensure_docx_custom_plumbing(root: Path) -> None:
    content_types = root / "[Content_Types].xml"
    ct_text = content_types.read_text(encoding="utf-8")
    custom_part = "/docProps/custom.xml"
    if custom_part not in ct_text:
        entry = (
            '<Override PartName="/docProps/custom.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.custom-properties+xml"/>'
        )
        ct_text = ct_text.replace("</Types>", entry + "</Types>", 1)
        content_types.write_text(ct_text, encoding="utf-8")

    rels_path = root / "_rels" / ".rels"
    rels_text = rels_path.read_text(encoding="utf-8")
    rel_type = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties"
    if rel_type not in rels_text:
        ids = [int(x) for x in re.findall(r'Id="rId(\d+)"', rels_text)]
        next_id = max(ids or [0]) + 1
        entry = (
            f'<Relationship Id="rId{next_id}" Type="{rel_type}" '
            'Target="docProps/custom.xml"/>'
        )
        rels_text = rels_text.replace("</Relationships>", entry + "</Relationships>", 1)
        rels_path.write_text(rels_text, encoding="utf-8")


def _read_existing_custom_properties(custom_path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not custom_path.exists():
        return values
    try:
        root = ET.fromstring(custom_path.read_bytes())
        for prop in root:
            name = prop.get("name")
            if name and len(prop):
                values[name] = prop[0].text or ""
    except ET.ParseError:
        pass
    return values


def _write_custom_properties(custom_path: Path, values: dict[str, str]) -> None:
    lines = [
        "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>",
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
    ]
    pid = 2
    for name, value in values.items():
        safe_name = escape(str(name), {'"': '&quot;', "'": '&apos;'})
        safe_value = _xml_text(value)
        lines.append(
            f'<property fmtid="{CUSTOM_FMTID}" pid="{pid}" name="{safe_name}">'
            f'<vt:lpwstr>{safe_value}</vt:lpwstr></property>'
        )
        pid += 1
    lines.append("</Properties>")
    custom_path.write_text("".join(lines), encoding="utf-8")


def update_docx(path: Path, meta: dict, backup: bool) -> None:
    if not path.exists():
        raise FileNotFoundError(path)
    if backup:
        make_backup(path)

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        with zipfile.ZipFile(path, "r") as z:
            z.extractall(td_path)

        core_path = td_path / "docProps" / "core.xml"
        core_text = core_path.read_text(encoding="utf-8")
        values = {
            "dc:title": meta.get("title", ""),
            "dc:subject": f"{meta.get('asset_id', '')} | {meta.get('revision', '')}",
            "dc:creator": meta.get("owner_role", ""),
            "cp:keywords": ", ".join(meta.get("keywords") or []),
            "cp:category": meta.get("asset_class", ""),
            "cp:contentStatus": meta.get("status", ""),
            "dc:description": (
                f"Project Falcon controlled asset {meta.get('asset_id', '')}; "
                f"classification {meta.get('classification', '')}; schema {meta.get('schema_version', '')}"
            ),
        }
        for tag, value in values.items():
            core_text = _replace_or_insert_xml_element(
                core_text, tag, flatten(value), "</cp:coreProperties>"
            )
        modified = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
        core_text = _replace_or_insert_xml_element(
            core_text,
            "dcterms:modified",
            modified,
            "</cp:coreProperties>",
            ' xsi:type="dcterms:W3CDTF"',
        )
        core_path.write_text(core_text, encoding="utf-8")

        ensure_docx_custom_plumbing(td_path)
        custom_path = td_path / "docProps" / "custom.xml"
        custom_values = _read_existing_custom_properties(custom_path)
        custom_values.update({
            "ProjectFalconAssetID": flatten(meta.get("asset_id")),
            "AssetClass": flatten(meta.get("asset_class")),
            "CountryScope": flatten(meta.get("country_scope")),
            "Domain": flatten(meta.get("domain")),
            "SectorScope": flatten(meta.get("sector_scope")),
            "Revision": flatten(meta.get("revision")),
            "LifecycleStatus": flatten(meta.get("status")),
            "Classification": flatten(meta.get("classification")),
            "OwnerRole": flatten(meta.get("owner_role")),
            "CustodianRole": flatten(meta.get("custodian_role")),
            "WorkPackageID": flatten(meta.get("work_package_id")),
            "IssueDate": flatten(meta.get("issue_date")),
            "EffectiveDate": flatten(meta.get("effective_date")),
            "EvidenceCutoff": flatten(meta.get("evidence_cutoff")),
            "ReviewDue": flatten(meta.get("review_due")),
            "Language": flatten(meta.get("language")),
            "SourceRegister": flatten(meta.get("source_register")),
            "ParentAssets": flatten(meta.get("parent_assets")),
            "DownstreamAssets": flatten(meta.get("downstream_assets")),
            "SchemaVersion": flatten(meta.get("schema_version")),
            "ApprovalReference": flatten(meta.get("approval_reference")),
            "Confidence": flatten(meta.get("confidence")),
        })
        _write_custom_properties(custom_path, custom_values)

        temp_docx = path.with_suffix(path.suffix + ".tmp")
        with zipfile.ZipFile(temp_docx, "w", zipfile.ZIP_DEFLATED) as z:
            for item in td_path.rglob("*"):
                if item.is_file():
                    z.write(item, item.relative_to(td_path))
        temp_docx.replace(path)


def update_pdf(path: Path, meta: dict, backup: bool) -> None:
    if not path.exists():
        raise FileNotFoundError(path)
    if backup:
        make_backup(path)

    reader = PdfReader(str(path))
    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    existing = dict(reader.metadata or {})
    existing.update({
        "/Title": meta.get("title", ""),
        "/Author": meta.get("owner_role", ""),
        "/Subject": f"{meta.get('asset_id', '')} | {meta.get('revision', '')}",
        "/Keywords": ", ".join(meta.get("keywords") or []),
        "/Creator": "Project Falcon Metadata Implementation Pack",
        "/PFAssetID": meta.get("asset_id", ""),
        "/PFAssetClass": meta.get("asset_class", ""),
        "/PFCountryScope": flatten(meta.get("country_scope")),
        "/PFDomain": flatten(meta.get("domain")),
        "/PFSectorScope": flatten(meta.get("sector_scope")),
        "/PFRevision": meta.get("revision", ""),
        "/PFStatus": meta.get("status", ""),
        "/PFClassification": meta.get("classification", ""),
        "/PFWorkPackageID": meta.get("work_package_id") or "",
        "/PFSchemaVersion": meta.get("schema_version", ""),
        "/PFApprovalReference": meta.get("approval_reference") or "",
    })
    writer.add_metadata({k: str(v) for k, v in existing.items() if v is not None})
    temp_pdf = path.with_suffix(path.suffix + ".tmp")
    with temp_pdf.open("wb") as f:
        writer.write(f)
    temp_pdf.replace(path)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def update_manifest(manifest_path: Path, meta: dict, repo_root: Path) -> None:
    rows = []
    fieldnames = []
    if manifest_path.exists():
        with manifest_path.open("r", newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)

    default_fields = [
        "asset_id", "asset_class", "title", "country_scope", "domain", "sector_scope",
        "revision", "status", "classification", "owner_role", "custodian_role",
        "work_package_id", "issue_date", "effective_date", "evidence_cutoff", "review_due",
        "language", "source_register", "parent_assets", "downstream_assets", "supersedes",
        "keywords", "schema_version", "approval_reference", "confidence",
        "markdown_path", "docx_path", "pdf_path", "xlsx_path", "sidecar_path",
        "sha256_markdown", "sha256_docx", "sha256_pdf", "sha256_xlsx",
        "csv_path", "sha256_csv",
        "metadata_validation", "last_metadata_sync"
    ]
    if not fieldnames:
        fieldnames = default_fields

    fp = meta.get("file_paths") or {}
    row = {
        "asset_id": meta.get("asset_id", ""),
        "asset_class": meta.get("asset_class", ""),
        "title": meta.get("title", ""),
        "country_scope": flatten(meta.get("country_scope")),
        "domain": flatten(meta.get("domain")),
        "sector_scope": flatten(meta.get("sector_scope")),
        "revision": meta.get("revision", ""),
        "status": meta.get("status", ""),
        "classification": meta.get("classification", ""),
        "owner_role": meta.get("owner_role", ""),
        "custodian_role": meta.get("custodian_role", ""),
        "work_package_id": meta.get("work_package_id") or "",
        "issue_date": meta.get("issue_date", ""),
        "effective_date": meta.get("effective_date") or "",
        "evidence_cutoff": meta.get("evidence_cutoff") or "",
        "review_due": meta.get("review_due") or "",
        "language": meta.get("language", ""),
        "source_register": meta.get("source_register") or "",
        "parent_assets": flatten(meta.get("parent_assets")),
        "downstream_assets": flatten(meta.get("downstream_assets")),
        "supersedes": flatten(meta.get("supersedes")),
        "keywords": flatten(meta.get("keywords")),
        "schema_version": meta.get("schema_version", ""),
        "approval_reference": meta.get("approval_reference") or "",
        "confidence": meta.get("confidence") or "",
        "markdown_path": fp.get("markdown") or "",
        "docx_path": fp.get("docx") or "",
        "pdf_path": fp.get("pdf") or "",
        "xlsx_path": fp.get("xlsx") or "",
        "sidecar_path": fp.get("sidecar") or "",
        "csv_path": fp.get("csv") or "",
        "metadata_validation": "Valid",
        "last_metadata_sync": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
    }
    for kind, key in (("markdown", "sha256_markdown"), ("docx", "sha256_docx"),
                      ("pdf", "sha256_pdf"), ("xlsx", "sha256_xlsx"),
                      ("csv", "sha256_csv")):
        rel = fp.get(kind)
        file_path = repo_root / rel if rel else None
        if file_path and file_path.exists():
            if kind == "csv" and file_path.resolve() == manifest_path.resolve():
                row[key] = "SELF_REFERENCE_EXCLUDED"
            else:
                row[key] = sha256(file_path)
        else:
            row[key] = ""

    replaced = False
    for index, existing in enumerate(rows):
        if existing.get("asset_id") == meta.get("asset_id"):
            rows[index] = {**existing, **row}
            replaced = True
            break
    if not replaced:
        rows.append(row)

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with manifest_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in rows:
            writer.writerow({key: item.get(key, "") for key in fieldnames})


def process_one(meta_path: Path, args, profile: dict, vocabs: dict) -> dict:
    meta = load_yaml(meta_path)
    errors = validate_metadata(meta, profile, vocabs)
    result = {
        "metadata_file": str(meta_path),
        "asset_id": meta.get("asset_id"),
        "valid": not errors,
        "errors": errors,
        "actions": [],
    }
    if errors or not args.apply:
        return result

    fp = meta.get("file_paths") or {}
    for kind, updater in (("markdown", update_markdown), ("docx", update_docx), ("pdf", update_pdf)):
        rel = fp.get(kind)
        if not rel:
            continue
        path = args.repo_root / rel
        if path.exists():
            updater(path, meta, not args.no_backup)
            result["actions"].append(f"Updated {kind}: {rel}")
        else:
            result["actions"].append(f"Skipped missing {kind}: {rel}")

    if args.update_manifest:
        update_manifest(args.manifest, meta, args.repo_root)
        result["actions"].append(f"Updated manifest: {args.manifest}")

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply Project Falcon canonical metadata.")
    parser.add_argument("--repo-root", type=Path, required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--metadata", type=Path)
    group.add_argument("--metadata-dir", type=Path)
    parser.add_argument("--profile", type=Path, default=Path("../profile/project_falcon_metadata_profile.yaml"))
    parser.add_argument("--vocab", type=Path, default=Path("../vocabularies/project_falcon_controlled_vocabularies.yaml"))
    parser.add_argument("--manifest", type=Path, default=Path("../manifest/project_falcon_asset_manifest.csv"))
    parser.add_argument("--apply", action="store_true", help="Modify files. Without this flag, validation only.")
    parser.add_argument("--apply-all", action="store_true", help="Required acknowledgement for metadata-dir modification.")
    parser.add_argument("--update-manifest", action="store_true")
    parser.add_argument("--no-backup", action="store_true")
    parser.add_argument("--report", type=Path, default=Path("../logs/metadata_application_report.json"))
    args = parser.parse_args()

    args.repo_root = args.repo_root.resolve()
    script_dir = Path(__file__).resolve().parent
    args.profile = (script_dir / args.profile).resolve() if not args.profile.is_absolute() else args.profile
    args.vocab = (script_dir / args.vocab).resolve() if not args.vocab.is_absolute() else args.vocab
    args.manifest = (script_dir / args.manifest).resolve() if not args.manifest.is_absolute() else args.manifest
    args.report = (script_dir / args.report).resolve() if not args.report.is_absolute() else args.report

    if args.metadata_dir and args.apply and not args.apply_all:
        parser.error("--apply-all is required when modifying an entire metadata directory")

    profile = load_yaml(args.profile)
    vocabs = load_yaml(args.vocab)

    if args.metadata:
        paths = [args.metadata.resolve()]
    else:
        paths = sorted(args.metadata_dir.resolve().glob("*.yaml"))

    results = [process_one(path, args, profile, vocabs) for path in paths]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(results, indent=2), encoding="utf-8")

    for result in results:
        marker = "PASS" if result["valid"] else "FAIL"
        print(f"[{marker}] {result.get('asset_id') or result['metadata_file']}")
        for error in result["errors"]:
            print(f"  ERROR: {error}")
        for action in result["actions"]:
            print(f"  {action}")

    return 0 if all(r["valid"] for r in results) else 2


if __name__ == "__main__":
    raise SystemExit(main())
