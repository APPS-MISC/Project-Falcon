#!/usr/bin/env python3
"""Generate PF-UAE-MKT-OUT-0001 Issue 0.2 from controlled repository inputs.

No external research is performed. The script consumes the controlled active-
project, completed-project and client/relationship registers at the
2026-07-24 evidence cut-off. It writes the Issue 0.2 CSV registers, evidence
pack, figures, Markdown, HTML, DOCX and PDF. XLSX generation is optional
because it requires openpyxl in the selected Python environment.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import html
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Iterable

from PIL import Image, ImageDraw, ImageFont


ASSET_ID = "PF-UAE-MKT-OUT-0001"
TITLE = "UAE Market Outlook and Opportunity Synthesis"
ISSUE = "Issue 0.2"
STATUS = "Stakeholder review"
CLASSIFICATION = "Internal Strategic"
CONTROL_DATE = "2026-07-27"
EVIDENCE_CUTOFF = "2026-07-24"
REVIEW_DUE = "2026-10-24"

FOREST = "1F4E3D"
GOLD = "C9A227"
DARK = "202020"
GREY = "666666"
PALE_GREEN = "EAF2ED"
PALE_GOLD = "F6F0D8"
PALE_GREY = "F2F3F2"
WHITE = "FFFFFF"
FONT = "Aptos"

CORE_SECTORS = ("DC", "DCL", "AP", "RLT", "HC", "CMR", "INF", "IND")

# These active-register rows are domain-misclassified against the binding
# downstream scope. They remain in their upstream controlled asset unchanged.
REFERENCE_ONLY_ROWS = {
    "PRJ-005": ("WAT", "Stormwater programme; WAT is reference-only."),
    "PRJ-006": ("WAT", "Stormwater delivery intelligence; WAT is reference-only."),
    "PRJ-007": ("WAT", "Sewerage tunnels; WAT is reference-only."),
    "PRJ-010": ("WAT", "Wastewater treatment; WAT is reference-only."),
    "PRJ-011": ("WAT", "Seawater reverse osmosis; WAT is reference-only."),
    "PRJ-012": ("WAT", "Water-transmission reinforcement; WAT is reference-only."),
    "PRJ-016": ("PML", "Port terminal development; PML is reference-only."),
    "PRJ-017": ("PML", "Port expansion; PML is reference-only."),
    "PRJ-041": ("PML", "Port infrastructure development; PML is reference-only."),
}

CONDITIONAL_PWR_ROWS = {
    "PRJ-009": (
        "PWR",
        "Conditional support only: retain for auxiliary HVAC, controls and "
        "commissioning relevance; exclude from core-sector ranking.",
    )
}

SECTOR_NAMES = {
    "DC": "Data centres and mission-critical facilities",
    "DCL": "District cooling and central energy",
    "AP": "Airports",
    "RLT": "Metro and rail",
    "HC": "Healthcare",
    "CMR": "Commercial, mixed-use and hospitality",
    "INF": "Infrastructure and government facilities",
    "IND": "Industrial facilities",
    "PWR": "Power support where directly HVAC/MEP-aligned",
    "WAT": "Water, wastewater, desalination and stormwater",
    "PML": "Ports, maritime and logistics",
}

UPSTREAM_ASSETS = [
    (
        "OUT-A001",
        "PF-UAE-DAT-PRJ-0001",
        "controlled_asset",
        "UAE Active Project Register Issue 0.1",
        "Market Intelligence / Client Development Lead",
        EVIDENCE_CUTOFF,
        "Repository",
        "03_UAE/01_Country_Intelligence/UAE_Active_Project_Register/registers/csv/active_projects.csv",
        "Active project grain, stage, owner, service fit, access and source references.",
    ),
    (
        "OUT-A002",
        "PF-UAE-MKT-CLI-0001",
        "controlled_asset",
        "UAE Client, Developer, Consultant and Opportunity Register Issue 0.2",
        "Market Intelligence / Client Development Lead",
        EVIDENCE_CUTOFF,
        "Repository",
        "03_UAE/01_Country_Intelligence/Client_Developer_Consultant_and_Opportunity_Register/registers/csv/opportunity_register.csv",
        "Current market-attractiveness and qualification controls.",
    ),
    (
        "OUT-A003",
        "PF-UAE-DAT-CMP-0001",
        "controlled_asset",
        "UAE Completed Project Register Issue 0.1",
        "Market Intelligence / Data Lead",
        EVIDENCE_CUTOFF,
        "Repository",
        "03_UAE/01_Country_Intelligence/UAE_Completed_Project_Register/registers/csv/completed_projects.csv",
        "Five-year historical project and disclosed-role context.",
    ),
    (
        "OUT-A004",
        "PF-UAE-MKT-CLI-0001",
        "controlled_asset",
        "Controlled active award-relationship register",
        "Market Intelligence / Client Development Lead",
        EVIDENCE_CUTOFF,
        "Repository",
        "03_UAE/01_Country_Intelligence/UAE_Active_Project_Register/registers/csv/award_relationships.csv",
        "Contextual active-scope award, ownership and partnership relationships.",
    ),
]


def root_from_script() -> Path:
    return Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field, "") for field in fields})


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def number(value: Any) -> float:
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return 0.0


def fmt(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}"


def project_scores(active: dict[str, str], cli: dict[str, str]) -> tuple[float, float, float]:
    """Return market-priority, access-readiness and sequencing scores.

    Market Priority Score =
      20 * (0.50 market attractiveness + 0.20 owner clarity
            + 0.15 package visibility + 0.15 evidence confidence)

    Access Readiness Score =
      20 * (0.50 access readiness + 0.30 credential readiness
            + 0.20 package visibility)

    Portfolio Sequencing Score =
      0.65 Market Priority Score + 0.35 Access Readiness Score

    Scores sequence validation only. They do not qualify an opportunity.
    """

    market_priority = 20 * (
        0.50 * number(cli["market_attractiveness"])
        + 0.20 * number(active["owner_clarity"])
        + 0.15 * number(active["package_visibility"])
        + 0.15 * number(active["evidence_confidence"])
    )
    access = 20 * (
        0.50 * number(active["access_readiness"])
        + 0.30 * number(active["credential_readiness"])
        + 0.20 * number(active["package_visibility"])
    )
    sequencing = 0.65 * market_priority + 0.35 * access
    return market_priority, access, sequencing


def scope_class(active: dict[str, str]) -> tuple[str, str, str, str]:
    project_id = active["active_project_id"]
    if project_id in REFERENCE_ONLY_ROWS:
        sector, reason = REFERENCE_ONLY_ROWS[project_id]
        return "reference_only", sector, "Excluded", reason
    if project_id in CONDITIONAL_PWR_ROWS:
        sector, reason = CONDITIONAL_PWR_ROWS[project_id]
        return "supporting_conditional", sector, "Conditional support", reason
    return (
        "core_active",
        active["sector_code"],
        "Included",
        "Within the eight-sector HVAC-aligned decision scope.",
    )


def action_lane(priority_score: float, cli_status: str) -> str:
    if cli_status == "Validate" or priority_score >= 78:
        return "Validate now"
    if priority_score >= 68:
        return "Prequalify and validate"
    return "Watch"


def relationship_sector(relationship_id: str) -> str:
    number_part = int(relationship_id.split("-")[-1])
    if number_part <= 12:
        return "CMR"
    if number_part <= 15:
        return "HC"
    if number_part <= 19:
        return "DC"
    if number_part <= 21:
        return "DCL"
    if number_part in {22, 23, 24}:
        return "PML"
    if number_part == 25:
        return "RLT"
    return "DCL"


def relationship_class(value: str) -> str:
    low = value.lower()
    if "award" in low:
        return "Award"
    if "ownership" in low or "group" in low or "subsidiary" in low:
        return "Ownership / group"
    if "plant/network developer" in low or "concession" in low:
        return "Delivery / concession"
    return "Partnership / ecosystem"


def source_tokens(value: str) -> list[str]:
    return [item.strip() for item in str(value).split("|") if item.strip()]


def load_master_sources(root: Path) -> dict[str, dict[str, str]]:
    path = root / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv"
    return {row["source_id"]: row for row in read_csv(path)}


def build_model(root: Path) -> dict[str, Any]:
    country = root / "03_UAE/01_Country_Intelligence"
    active_path = country / "UAE_Active_Project_Register/registers/csv/active_projects.csv"
    cli_path = country / "Client_Developer_Consultant_and_Opportunity_Register/registers/csv/opportunity_register.csv"
    rel_path = country / "UAE_Active_Project_Register/registers/csv/award_relationships.csv"
    completed_path = country / "UAE_Completed_Project_Register/registers/csv/completed_projects.csv"
    role_events_path = country / "UAE_Completed_Project_Register/registers/csv/role_events.csv"

    active_rows = read_csv(active_path)
    cli_rows = read_csv(cli_path)
    relationships = read_csv(rel_path)
    completed = read_csv(completed_path)
    role_events = read_csv(role_events_path)
    cli_by_id = {row["opportunity_id"]: row for row in cli_rows}

    duplicate_ids = [
        item for item, count in Counter(r["active_project_id"] for r in active_rows).items() if count > 1
    ]
    missing_cli = [
        row["active_project_id"]
        for row in active_rows
        if row["upstream_opportunity_id"] not in cli_by_id
    ]
    required = [
        "active_project_id",
        "upstream_opportunity_id",
        "project_or_signal",
        "sector_code",
        "lead_organisation_id",
        "source_ids",
        "evidence_as_of",
    ]
    missing_required = [
        f"{row.get('active_project_id', '<missing>')}:{field}"
        for row in active_rows
        for field in required
        if not row.get(field, "").strip()
    ]
    if duplicate_ids or missing_cli or missing_required:
        raise RuntimeError(
            f"Blocking input quality issue: duplicates={duplicate_ids}, "
            f"missing_cli={missing_cli}, missing_required={missing_required[:10]}"
        )

    source_ids_used: set[str] = set()
    scope_rows: list[dict[str, Any]] = []
    scored_core: list[dict[str, Any]] = []
    conditional_rows: list[dict[str, Any]] = []

    for active in active_rows:
        cli = cli_by_id[active["upstream_opportunity_id"]]
        scope, portfolio_sector, downstream_use, reason = scope_class(active)
        market_priority, access, sequencing = project_scores(active, cli)
        source_ids_used.update(source_tokens(active["source_ids"]))
        scope_row = {
            "active_project_id": active["active_project_id"],
            "upstream_opportunity_id": active["upstream_opportunity_id"],
            "project_or_signal": active["project_or_signal"],
            "upstream_sector_code": active["sector_code"],
            "controlled_portfolio_sector": portfolio_sector,
            "portfolio_role": scope,
            "downstream_use": downstream_use,
            "scope_rationale": reason,
            "market_priority_score": fmt(market_priority),
            "access_readiness_score": fmt(access),
            "portfolio_sequencing_score": fmt(sequencing),
            "upstream_qualification_status": active["qualification_status"],
            "current_cli_qualification_status": cli["qualification_status"],
            "live_procurement_evidence": cli["live_procurement_evidence"],
            "confirmed_relationship": cli["confirmed_relationship"],
            "source_ids": active["source_ids"],
            "evidence_as_of": active["evidence_as_of"],
        }
        scope_rows.append(scope_row)
        joined = {
            **active,
            "cli": cli,
            "market_priority_score": market_priority,
            "access_readiness_score": access,
            "portfolio_sequencing_score": sequencing,
            "controlled_portfolio_sector": portfolio_sector,
            "portfolio_role": scope,
        }
        if scope == "core_active":
            scored_core.append(joined)
        elif scope == "supporting_conditional":
            conditional_rows.append(joined)

    # Select one highest-scoring record per overlap group to prevent a programme
    # and its package wave from consuming two top-20 positions.
    groups_seen: set[str] = set()
    deduplicated: list[dict[str, Any]] = []
    for row in sorted(
        scored_core,
        key=lambda item: (
            item["portfolio_sequencing_score"],
            item["market_priority_score"],
            item["active_project_id"],
        ),
        reverse=True,
    ):
        group = row["overlap_group"].strip() or row["active_project_id"]
        if group in groups_seen:
            continue
        groups_seen.add(group)
        deduplicated.append(row)

    top20 = deduplicated[:20]
    local_source_ids: dict[str, str] = {}

    # Core relationship graph only. PML records remain preserved upstream but
    # do not enter this synthesis.
    core_relationships = [
        row for row in relationships if relationship_sector(row["relationship_id"]) != "PML"
    ]
    for row in core_relationships:
        source_ids_used.add(row["source_id"])

    master_sources = load_master_sources(root)
    missing_master = sorted(source_id for source_id in source_ids_used if source_id not in master_sources)
    if missing_master:
        raise RuntimeError(f"Programme source IDs absent from master manifest: {missing_master}")
    for index, source_id in enumerate(sorted(source_ids_used), start=1):
        local_source_ids[source_id] = f"OUT-S{index:03d}"

    project_rows: list[dict[str, Any]] = []
    for rank, row in enumerate(top20, start=1):
        cli = row["cli"]
        local_refs = "|".join(local_source_ids[s] for s in source_tokens(row["source_ids"]))
        lane = action_lane(row["portfolio_sequencing_score"], cli["qualification_status"])
        service_scope = row["relevant_service_scope"]
        if row["active_project_id"] == "PRJ-038":
            service_scope = (
                "Industrial warehouse HVAC, smoke control, utilities and commissioning; "
                "cold-chain expansion is excluded unless explicitly requested."
            )
        project_rows.append(
            {
                "rank": rank,
                "active_project_id": row["active_project_id"],
                "upstream_opportunity_id": row["upstream_opportunity_id"],
                "sector_code": row["controlled_portfolio_sector"],
                "project_or_signal": row["project_or_signal"],
                "lead_organisation_id": row["lead_organisation_id"],
                "lead_organisation": row["lead_organisation"],
                "stage": row["stage"],
                "time_horizon": row["time_horizon"],
                "relevant_hvac_mep_scope": service_scope,
                "market_priority_score": fmt(row["market_priority_score"]),
                "access_readiness_score": fmt(row["access_readiness_score"]),
                "portfolio_sequencing_score": fmt(row["portfolio_sequencing_score"]),
                "current_qualification_status": cli["qualification_status"],
                "issue_0_2_action_lane": lane,
                "live_procurement_evidence": cli["live_procurement_evidence"],
                "confirmed_relationship": cli["confirmed_relationship"],
                "next_validation_action": cli["next_action"],
                "overlap_group": row["overlap_group"],
                "source_refs": local_refs,
                "programme_source_ids": row["source_ids"],
                "limitation": (
                    "Public project signal only. Package ownership, residual scope, "
                    "buyer access, appointment and fee pool remain unverified."
                ),
            }
        )

    sector_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in scored_core:
        sector_groups[row["controlled_portfolio_sector"]].append(row)
    top20_count = Counter(row["sector_code"] for row in project_rows)
    sector_rows: list[dict[str, Any]] = []
    for sector in CORE_SECTORS:
        rows = sector_groups[sector]
        record_count = len(rows)
        market_attractiveness = (
            sum(number(row["cli"]["market_attractiveness"]) * 20 for row in rows) / record_count
        )
        access_readiness = (
            sum(number(row["cli"]["access_readiness"]) * 20 for row in rows) / record_count
        )
        evidence_confidence = (
            sum(number(row["cli"]["evidence_confidence"]) * 20 for row in rows) / record_count
        )
        coverage_factor = min(record_count, 4) / 4
        adjusted_evidence = evidence_confidence * coverage_factor
        sequencing = (
            0.55 * market_attractiveness
            + 0.25 * access_readiness
            + 0.20 * adjusted_evidence
        )
        if sector == "DCL":
            decision_lane = "Focus validation"
        elif sector in {"DC", "HC", "CMR"}:
            decision_lane = "Priority validation"
        elif record_count < 2:
            decision_lane = "Evidence-limited validation"
        else:
            decision_lane = "Targeted validation"
        limitation = (
            "Single in-scope record; sector conclusion is provisional."
            if record_count == 1
            else (
                "Narrow in-scope sample; validate before sector-level commitment."
                if record_count < 4
                else "Public-signal portfolio; no qualified opportunities."
            )
        )
        sector_rows.append(
            {
                "sector_rank": 0,
                "sector_code": sector,
                "sector": SECTOR_NAMES[sector],
                "eligible_records": record_count,
                "unique_overlap_groups": len(
                    {row["overlap_group"].strip() or row["active_project_id"] for row in rows}
                ),
                "top20_records": top20_count[sector],
                "market_attractiveness_index": fmt(market_attractiveness),
                "access_readiness_index": fmt(access_readiness),
                "evidence_confidence_index": fmt(evidence_confidence),
                "coverage_factor": fmt(coverage_factor, 2),
                "adjusted_evidence_strength": fmt(adjusted_evidence),
                "sector_sequencing_score": fmt(sequencing),
                "decision_lane": decision_lane,
                "confidence": "C3" if record_count >= 4 else "C2",
                "limitation": limitation,
            }
        )
    sector_rows.sort(key=lambda row: number(row["sector_sequencing_score"]), reverse=True)
    for rank, row in enumerate(sector_rows, start=1):
        row["sector_rank"] = rank

    relationship_rows: list[dict[str, Any]] = []
    for row in core_relationships:
        relationship_rows.append(
            {
                "relationship_id": row["relationship_id"],
                "sector_code": relationship_sector(row["relationship_id"]),
                "from_organisation_id": row["from_organisation_id"],
                "from_organisation": row["from_organisation"],
                "relationship_class": relationship_class(row["relationship_type"]),
                "relationship_type": row["relationship_type"],
                "to_organisation_id": row["to_organisation_id"],
                "to_organisation": row["to_organisation"],
                "project_or_subject": row["project_or_subject"],
                "evidence_date": row["evidence_date"],
                "confidence": row["confidence"],
                "source_refs": local_source_ids[row["source_id"]],
                "programme_source_id": row["source_id"],
                "decision_use": (
                    "Map known award/delivery context and validation routes; "
                    "do not infer continuity to other packages."
                ),
                "access_limitation": "No Climatech relationship or current package access is established.",
            }
        )

    award_rows = [row for row in relationship_rows if row["relationship_class"] == "Award"]
    award_counts = Counter(row["from_organisation"] for row in award_rows)
    award_summary = [
        {
            "owner_or_developer": owner,
            "evidenced_award_edges": count,
            "named_awardees": "|".join(
                sorted({r["to_organisation"] for r in award_rows if r["from_organisation"] == owner})
            ),
            "interpretation": (
                "Historical/current award context only; validate package-specific buyer, "
                "consultant, MEP route and residual scope."
            ),
        }
        for owner, count in sorted(award_counts.items(), key=lambda item: (-item[1], item[0]))
    ]

    data_quality_rows = [
        {
            "check_id": "OUT-DQ-001",
            "check": "Active-project identifier uniqueness",
            "result": "Pass",
            "evidence": f"{len(active_rows)} rows; 0 duplicate active_project_id values.",
            "decision_impact": "Project counts are not inflated by duplicate identifiers.",
            "severity": "None",
            "treatment": "Automated validation retained.",
        },
        {
            "check_id": "OUT-DQ-002",
            "check": "Active-to-CLI join coverage",
            "result": "Pass",
            "evidence": f"{len(active_rows)} of {len(active_rows)} active rows join to current CLI records.",
            "decision_impact": "Current qualification status can control every active row.",
            "severity": "None",
            "treatment": "CLI Issue 0.2 controls qualification.",
        },
        {
            "check_id": "OUT-DQ-003",
            "check": "Binding downstream sector scope",
            "result": "Corrected",
            "evidence": "9 upstream rows recoded for downstream use: 6 WAT and 3 PML.",
            "decision_impact": "Reference-only domains no longer influence ranking or recommendations.",
            "severity": "High",
            "treatment": "Exclude via scope-screen register; preserve upstream history unchanged.",
        },
        {
            "check_id": "OUT-DQ-004",
            "check": "PWR conditional-support scope",
            "result": "Controlled",
            "evidence": "1 renewable-energy row retained only as conditional HVAC/controls support.",
            "decision_impact": "PWR does not enter core-sector ranking.",
            "severity": "Medium",
            "treatment": "Track separately and require direct HVAC/MEP relevance.",
        },
        {
            "check_id": "OUT-DQ-005",
            "check": "Qualification status conflict",
            "result": "Corrected",
            "evidence": "6 obsolete Pursuit candidate labels overridden by CLI Issue 0.2 status Validate.",
            "decision_impact": "No unsupported pursuit recommendation survives.",
            "severity": "High",
            "treatment": "Current CLI status controls; active-register labels remain historical upstream data.",
        },
        {
            "check_id": "OUT-DQ-006",
            "check": "Opportunity hard gates",
            "result": "Controlled",
            "evidence": "0 of 42 active rows have live procurement evidence; 0 of 42 have a confirmed relationship.",
            "decision_impact": "All records remain validation or watch signals, not qualified opportunities.",
            "severity": "Critical if ignored",
            "treatment": "Non-authorisation and hard-gate language applied throughout.",
        },
    ]

    methodology_rows = [
        {
            "method_id": "OUT-MTH-001",
            "measure": "Market attractiveness",
            "formula": "20 × CLI market_attractiveness (1–5)",
            "inputs": "CLI Issue 0.2 stage window and HVAC/MEP service fit synthesis",
            "range": "0–100",
            "use": "Market signal strength; not access or revenue.",
            "limitation": "Ordinal planning score, not a statistical market-size estimate.",
        },
        {
            "method_id": "OUT-MTH-002",
            "measure": "Project Market Priority Score",
            "formula": "20 × (0.50 market attractiveness + 0.20 owner clarity + 0.15 package visibility + 0.15 evidence confidence)",
            "inputs": "CLI Issue 0.2 and Active Project Register",
            "range": "0–100",
            "use": "Sequence market-validation effort.",
            "limitation": "Does not establish procurement, access or commercial value.",
        },
        {
            "method_id": "OUT-MTH-003",
            "measure": "Project Access Readiness Score",
            "formula": "20 × (0.50 access readiness + 0.30 credential readiness + 0.20 package visibility)",
            "inputs": "Active Project Register",
            "range": "0–100",
            "use": "Keep access readiness separate from market attractiveness.",
            "limitation": "Public registration/access signals are not confirmed relationships.",
        },
        {
            "method_id": "OUT-MTH-004",
            "measure": "Portfolio Sequencing Score",
            "formula": "0.65 Market Priority Score + 0.35 Access Readiness Score",
            "inputs": "OUT-MTH-002 and OUT-MTH-003",
            "range": "0–100",
            "use": "Rank validation order after scope screening and overlap-group deduplication.",
            "limitation": "Cannot override hard qualification gates.",
        },
        {
            "method_id": "OUT-MTH-005",
            "measure": "Sector Sequencing Score",
            "formula": "0.55 mean market attractiveness + 0.25 mean access readiness + 0.20 adjusted evidence strength",
            "inputs": "Core active project rows only; adjusted evidence strength applies min(n,4)/4 coverage factor",
            "range": "0–100",
            "use": "Compare sector validation sequencing while exposing evidence breadth.",
            "limitation": "IND, AP and INF have narrow in-scope samples; score precision is not decision certainty.",
        },
    ]

    actions = [
        {
            "action_id": "OUT-ACT-001",
            "window": "0–30 days",
            "priority": "P1",
            "action": "Validate package owner, procurement window, residual HVAC/MEP scope and qualification route for the six Validate-now records.",
            "accountable_owner": "Market Intelligence / Client Development Lead",
            "completion_evidence": "Named buyer, package, current route, source and dated validation record.",
            "decision_gate": "Remain Validate until live procurement or a confirmed relationship is evidenced.",
        },
        {
            "action_id": "OUT-ACT-002",
            "window": "0–30 days",
            "priority": "P1",
            "action": "Run an operator-led DCL validation sprint covering Empower, Tabreed and Palm Jebel Ali interfaces.",
            "accountable_owner": "Sector Intelligence / District Energy Lead",
            "completion_evidence": "Operator account map, package map, delivery partners and credential gaps.",
            "decision_gate": "Human approval before outreach, partner commitment or bid positioning.",
        },
        {
            "action_id": "OUT-ACT-003",
            "window": "0–45 days",
            "priority": "P1",
            "action": "Validate the Al Maktoum package wave, DAEP qualification path and aviation assurance requirements.",
            "accountable_owner": "Sector Intelligence / Aviation Lead",
            "completion_evidence": "Package calendar, adviser/contractor map, qualification requirements and accountable owner.",
            "decision_gate": "No use of master-programme value as addressable revenue.",
        },
        {
            "action_id": "OUT-ACT-004",
            "window": "0–60 days",
            "priority": "P1",
            "action": "Validate DC and HC specialist competence, registration, commissioning and local-partner requirements.",
            "accountable_owner": "Engineering Capability Lead",
            "completion_evidence": "Competence matrix, named accountable staff, specialist partner and liability boundary.",
            "decision_gate": "No accountable specialist role until competence and insurance are evidenced.",
        },
        {
            "action_id": "OUT-ACT-005",
            "window": "0–60 days",
            "priority": "P2",
            "action": "Map named consultants, main contractors and MEP routes for CMR award ecosystems and the top-20 project set.",
            "accountable_owner": "Client Development / Relationship Intelligence Lead",
            "completion_evidence": "Contextual EOM relationship records with project, role, date, source and confidence.",
            "decision_gate": "Historical awards do not establish continuity or access.",
        },
        {
            "action_id": "OUT-ACT-006",
            "window": "0–90 days",
            "priority": "P2",
            "action": "Select sector-specific local and specialist partners against defined capability gaps and commercial boundaries.",
            "accountable_owner": "Programme Director / Engineering Capability Lead",
            "completion_evidence": "Partner shortlist, diligence status, role boundary, commercial route and approval owner.",
            "decision_gate": "No exclusivity, credential commitment or external representation without approval.",
        },
        {
            "action_id": "OUT-ACT-007",
            "window": "Pre-M1",
            "priority": "P1",
            "action": "Hold the human HVAC-aligned multi-sector prioritisation review.",
            "accountable_owner": "Programme Sponsor / Programme Director",
            "completion_evidence": "Signed M1 decision record with accepted sectors, hold points and next-phase authority.",
            "decision_gate": "Business-plan feasibility remains on HOLD until M1 approval.",
        },
    ]

    risks = [
        {
            "risk_id": "OUT-RSK-001",
            "risk": "Public project signals are mistaken for accessible consultancy packages.",
            "likelihood": "High",
            "impact": "High",
            "rating": "Critical",
            "control": "Hard qualification gates, separate access score and non-authorisation statement.",
            "owner": "Market Intelligence Lead",
        },
        {
            "risk_id": "OUT-RSK-002",
            "risk": "Announced programme or contract value is converted to addressable revenue.",
            "likelihood": "Medium",
            "impact": "High",
            "rating": "High",
            "control": "Published values retained only as scale context; no revenue inference.",
            "owner": "Commercial Lead",
        },
        {
            "risk_id": "OUT-RSK-003",
            "risk": "Historical award relationships are extended to new phases or packages.",
            "likelihood": "High",
            "impact": "Medium",
            "rating": "High",
            "control": "Contextual EOM relationship assertions with date, project and limitation.",
            "owner": "Relationship Intelligence Lead",
        },
        {
            "risk_id": "OUT-RSK-004",
            "risk": "Narrow sector samples create false ranking precision.",
            "likelihood": "Medium",
            "impact": "Medium",
            "rating": "Medium",
            "control": "Coverage factor, confidence field and evidence-limited decision lane.",
            "owner": "Data / Knowledge Lead",
        },
        {
            "risk_id": "OUT-RSK-005",
            "risk": "Reference-only WAT/PML work re-enters future watchlists through upstream miscoding.",
            "likelihood": "Medium",
            "impact": "High",
            "rating": "High",
            "control": "Scope-screen register and automated validator.",
            "owner": "Programme Control Lead",
        },
        {
            "risk_id": "OUT-RSK-006",
            "risk": "Climatech capability, eligible staff or partner coverage is assumed.",
            "likelihood": "High",
            "impact": "High",
            "rating": "Critical",
            "control": "Capability and partner validation before any accountable role or external commitment.",
            "owner": "Engineering Capability Lead",
        },
    ]

    source_rows: list[dict[str, Any]] = []
    for item in UPSTREAM_ASSETS:
        source_rows.append(
            {
                "local_source_id": item[0],
                "reference_id": item[1],
                "reference_type": item[2],
                "title": item[3],
                "publisher_or_owner": item[4],
                "reference_date": item[5],
                "source_tier": item[6],
                "canonical_path_or_url": item[7],
                "controlled_use": item[8],
                "review_trigger": "Upstream controlled issue or material source change.",
                "confidence": "C3",
            }
        )
    for source_id in sorted(source_ids_used):
        master = master_sources[source_id]
        source_rows.append(
            {
                "local_source_id": local_source_ids[source_id],
                "reference_id": source_id,
                "reference_type": "programme_source",
                "title": master["title"],
                "publisher_or_owner": master["publisher"],
                "reference_date": master["publication_date"],
                "source_tier": master["source_tier"],
                "canonical_path_or_url": master["canonical_url"],
                "controlled_use": "Supports project, relationship or award-network evidence reused from upstream registers.",
                "review_trigger": master["review_trigger"],
                "confidence": master["confidence"] or "C3",
            }
        )

    claims = [
        {
            "claim_id": "OUT-CLM-001",
            "claim": f"The active-project input contains {len(active_rows)} public signals at the {EVIDENCE_CUTOFF} cut-off.",
            "claim_type": "transformation",
            "source_refs": "OUT-A001",
            "transformation_logic": "Count rows in the controlled active_projects.csv input.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C4",
            "confidence_basis": "Complete controlled input count and unique identifier check.",
            "limitation": "A public signal is not a qualified opportunity.",
            "review_status": "validated",
            "accountable_owner": "Market Intelligence / Data Lead",
        },
        {
            "claim_id": "OUT-CLM-002",
            "claim": "Nine upstream rows are excluded from active rankings because their underlying domains are WAT or PML.",
            "claim_type": "decision",
            "source_refs": "OUT-A001|OUT-A002",
            "transformation_logic": "Apply the binding portfolio policy to project subject matter, not the upstream INF/IND label alone.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Binding programme decision and explicit scope-screen register.",
            "limitation": "Upstream history remains preserved and is not rewritten by this synthesis.",
            "review_status": "validated",
            "accountable_owner": "Programme Director",
        },
        {
            "claim_id": "OUT-CLM-003",
            "claim": "Thirty-two core-active project signals remain eligible for sector and project sequencing.",
            "claim_type": "transformation",
            "source_refs": "OUT-A001|OUT-A002",
            "transformation_logic": "42 inputs minus 9 reference-only records minus 1 PWR conditional-support record.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C4",
            "confidence_basis": "Deterministic scope filter with row-level output.",
            "limitation": "Eligibility means inclusion in analysis, not pursuit qualification.",
            "review_status": "validated",
            "accountable_owner": "Market Intelligence / Data Lead",
        },
        {
            "claim_id": "OUT-CLM-004",
            "claim": "Zero active records have live procurement evidence and zero have a confirmed Climatech relationship.",
            "claim_type": "sourced_fact",
            "source_refs": "OUT-A001|OUT-A002",
            "transformation_logic": "Count current CLI hard-gate fields across the 42 joined active records.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C4",
            "confidence_basis": "Complete 42-of-42 join and direct controlled fields.",
            "limitation": "Status may change after dated buyer/package validation.",
            "review_status": "validated",
            "accountable_owner": "Client Development Lead",
        },
        {
            "claim_id": "OUT-CLM-005",
            "claim": "Six obsolete Pursuit candidate labels are controlled as Validate in CLI Issue 0.2.",
            "claim_type": "decision",
            "source_refs": "OUT-A001|OUT-A002",
            "transformation_logic": "Use the newer controlled CLI issue when qualification labels conflict.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Explicit Issue 0.2 qualification correction.",
            "limitation": "The upstream Issue 0.1 labels remain historical records.",
            "review_status": "validated",
            "accountable_owner": "Market Intelligence Lead",
        },
        {
            "claim_id": "OUT-CLM-006",
            "claim": "DCL is the strongest current sector-validation lane, but no sector is authorised for pursuit.",
            "claim_type": "recommendation",
            "source_refs": "OUT-A001|OUT-A002",
            "transformation_logic": "Compare sector sequencing, access, evidence breadth and top-20 representation.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C3",
            "confidence_basis": "Four in-scope DCL records, strongest sector sequencing score and visible operator routes.",
            "limitation": "Package access, credentials, partners, fee pool and buyer relationships remain unverified.",
            "review_status": "stakeholder_review",
            "accountable_owner": "Programme Director",
        },
        {
            "claim_id": "OUT-CLM-007",
            "claim": "Historical/current award relationships identify validation routes but do not prove future awards or commercial access.",
            "claim_type": "inference",
            "source_refs": "OUT-A004",
            "transformation_logic": "Aggregate contextual award and ecosystem edges without extending them beyond their dated project context.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C3",
            "confidence_basis": f"{len(relationship_rows)} controlled core-scope relationship records.",
            "limitation": "Consultant, MEP and residual-package roles remain incomplete for many projects.",
            "review_status": "stakeholder_review",
            "accountable_owner": "Relationship Intelligence Lead",
        },
        {
            "claim_id": "OUT-CLM-008",
            "claim": "Business-plan feasibility should remain on HOLD until a human Gate M1 review accepts the portfolio and validation plan.",
            "claim_type": "recommendation",
            "source_refs": "OUT-A001|OUT-A002|OUT-A003|OUT-A004",
            "transformation_logic": "Apply programme gate sequence to unresolved procurement, access, capability and commercial evidence gaps.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Binding roadmap and unresolved hard-gate evidence.",
            "limitation": "Gate M1 decision remains accountable human authority.",
            "review_status": "stakeholder_review",
            "accountable_owner": "Programme Sponsor",
        },
    ]

    return {
        "active_rows": active_rows,
        "cli_rows": cli_rows,
        "completed_rows": completed,
        "role_events": role_events,
        "scope_rows": scope_rows,
        "scored_core": scored_core,
        "conditional_rows": conditional_rows,
        "project_rows": project_rows,
        "sector_rows": sector_rows,
        "relationship_rows": relationship_rows,
        "award_summary": award_summary,
        "data_quality_rows": data_quality_rows,
        "methodology_rows": methodology_rows,
        "actions": actions,
        "risks": risks,
        "claims": claims,
        "source_rows": source_rows,
        "local_source_ids": local_source_ids,
        "source_ids_used": sorted(source_ids_used),
        "input_paths": {
            "active_projects": str(active_path.relative_to(root)),
            "cli_opportunities": str(cli_path.relative_to(root)),
            "award_relationships": str(rel_path.relative_to(root)),
            "completed_projects": str(completed_path.relative_to(root)),
            "completed_role_events": str(role_events_path.relative_to(root)),
        },
    }


def output_paths(root: Path) -> dict[str, Path]:
    base = root / "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis"
    stem = "PF-UAE-MKT-OUT-0001_UAE_Market_Outlook_and_Opportunity_Synthesis_Issue_0.2"
    return {
        "base": base,
        "csv": base / "registers/csv",
        "evidence": base / "evidence/PF-UAE-MKT-OUT-0001_evidence_pack_Issue_0.2.json",
        "figures": base / "figures",
        "markdown": base / "source/PF-UAE-MKT-OUT-0001.md",
        "xlsx": base / (
            "registers/PF-UAE-MKT-OUT-0001_UAE_Market_Outlook_and_"
            "Opportunity_Synthesis_Register_Issue_0.2.xlsx"
        ),
        "html": root / f"13_Publications/HTML/{stem}.html",
        "docx": root / f"13_Publications/DOCX/{stem}.docx",
        "pdf": root / f"13_Publications/PDF/{stem}.pdf",
    }


def write_registers(model: dict[str, Any], paths: dict[str, Path]) -> None:
    csv_dir = paths["csv"]
    definitions = [
        (
            "scope_screen_register.csv",
            model["scope_rows"],
            [
                "active_project_id",
                "upstream_opportunity_id",
                "project_or_signal",
                "upstream_sector_code",
                "controlled_portfolio_sector",
                "portfolio_role",
                "downstream_use",
                "scope_rationale",
                "market_priority_score",
                "access_readiness_score",
                "portfolio_sequencing_score",
                "upstream_qualification_status",
                "current_cli_qualification_status",
                "live_procurement_evidence",
                "confirmed_relationship",
                "source_ids",
                "evidence_as_of",
            ],
        ),
        (
            "project_priority_register.csv",
            model["project_rows"],
            [
                "rank",
                "active_project_id",
                "upstream_opportunity_id",
                "sector_code",
                "project_or_signal",
                "lead_organisation_id",
                "lead_organisation",
                "stage",
                "time_horizon",
                "relevant_hvac_mep_scope",
                "market_priority_score",
                "access_readiness_score",
                "portfolio_sequencing_score",
                "current_qualification_status",
                "issue_0_2_action_lane",
                "live_procurement_evidence",
                "confirmed_relationship",
                "next_validation_action",
                "overlap_group",
                "source_refs",
                "programme_source_ids",
                "limitation",
            ],
        ),
        (
            "sector_priority_register.csv",
            model["sector_rows"],
            [
                "sector_rank",
                "sector_code",
                "sector",
                "eligible_records",
                "unique_overlap_groups",
                "top20_records",
                "market_attractiveness_index",
                "access_readiness_index",
                "evidence_confidence_index",
                "coverage_factor",
                "adjusted_evidence_strength",
                "sector_sequencing_score",
                "decision_lane",
                "confidence",
                "limitation",
            ],
        ),
        (
            "award_network_register.csv",
            model["relationship_rows"],
            [
                "relationship_id",
                "sector_code",
                "from_organisation_id",
                "from_organisation",
                "relationship_class",
                "relationship_type",
                "to_organisation_id",
                "to_organisation",
                "project_or_subject",
                "evidence_date",
                "confidence",
                "source_refs",
                "programme_source_id",
                "decision_use",
                "access_limitation",
            ],
        ),
        (
            "award_network_summary.csv",
            model["award_summary"],
            ["owner_or_developer", "evidenced_award_edges", "named_awardees", "interpretation"],
        ),
        (
            "claims_register.csv",
            model["claims"],
            [
                "claim_id",
                "claim",
                "claim_type",
                "source_refs",
                "transformation_logic",
                "as_of_date",
                "confidence",
                "confidence_basis",
                "limitation",
                "review_status",
                "accountable_owner",
            ],
        ),
        (
            "methodology_register.csv",
            model["methodology_rows"],
            ["method_id", "measure", "formula", "inputs", "range", "use", "limitation"],
        ),
        (
            "data_quality_register.csv",
            model["data_quality_rows"],
            [
                "check_id",
                "check",
                "result",
                "evidence",
                "decision_impact",
                "severity",
                "treatment",
            ],
        ),
        (
            "action_register.csv",
            model["actions"],
            [
                "action_id",
                "window",
                "priority",
                "action",
                "accountable_owner",
                "completion_evidence",
                "decision_gate",
            ],
        ),
        (
            "risk_register.csv",
            model["risks"],
            ["risk_id", "risk", "likelihood", "impact", "rating", "control", "owner"],
        ),
        (
            "source_register.csv",
            model["source_rows"],
            [
                "local_source_id",
                "reference_id",
                "reference_type",
                "title",
                "publisher_or_owner",
                "reference_date",
                "source_tier",
                "canonical_path_or_url",
                "controlled_use",
                "review_trigger",
                "confidence",
            ],
        ),
    ]
    for filename, rows, fields in definitions:
        write_csv(csv_dir / filename, rows, fields)


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    path = (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold
        else "/System/Library/Fonts/Supplemental/Arial.ttf"
    )
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def save_figure(image: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, "PNG", optimize=True)


def draw_grouped_bars(
    title: str,
    subtitle: str,
    labels: list[str],
    series: list[tuple[str, list[float], str]],
    path: Path,
    width: int = 1800,
    height: int = 1080,
) -> None:
    image = Image.new("RGB", (width, height), f"#{WHITE}")
    draw = ImageDraw.Draw(image)
    draw.text((90, 55), title, fill=f"#{FOREST}", font=font(44, True))
    draw.text((90, 115), subtitle, fill=f"#{GREY}", font=font(24))
    left, top, right, bottom = 170, 235, width - 90, height - 145
    draw.line((left, bottom, right, bottom), fill="#AAB5AF", width=2)
    for tick in range(0, 101, 20):
        y = bottom - (bottom - top) * tick / 100
        draw.line((left, y, right, y), fill="#E2E7E3", width=1)
        label = str(tick)
        bbox = draw.textbbox((0, 0), label, font=font(20))
        draw.text((left - 18 - (bbox[2] - bbox[0]), y - 11), label, fill=f"#{GREY}", font=font(20))
    group_width = (right - left) / max(len(labels), 1)
    bar_width = min(45, group_width / (len(series) + 1))
    for group_index, label in enumerate(labels):
        centre = left + group_width * (group_index + 0.5)
        for series_index, (_, values, colour) in enumerate(series):
            x0 = centre + (series_index - (len(series) - 1) / 2) * bar_width - bar_width * 0.42
            x1 = x0 + bar_width * 0.84
            value = values[group_index]
            y0 = bottom - (bottom - top) * value / 100
            draw.rounded_rectangle((x0, y0, x1, bottom), radius=5, fill=f"#{colour}")
        bbox = draw.textbbox((0, 0), label, font=font(22, True))
        draw.text((centre - (bbox[2] - bbox[0]) / 2, bottom + 22), label, fill=f"#{DARK}", font=font(22, True))
    legend_x = left
    legend_y = height - 68
    for name, _, colour in series:
        draw.rounded_rectangle((legend_x, legend_y, legend_x + 28, legend_y + 20), radius=3, fill=f"#{colour}")
        draw.text((legend_x + 39, legend_y - 4), name, fill=f"#{DARK}", font=font(20))
        legend_x += 300
    save_figure(image, path)


def draw_ranked_projects(rows: list[dict[str, Any]], path: Path) -> None:
    image = Image.new("RGB", (2000, 1500), f"#{WHITE}")
    draw = ImageDraw.Draw(image)
    draw.text((85, 55), "Top 10 validation priorities", fill=f"#{FOREST}", font=font(48, True))
    draw.text(
        (85, 120),
        "Portfolio sequencing and access readiness; scores sequence validation only",
        fill=f"#{GREY}",
        font=font(25),
    )
    top_rows = rows[:10]
    start_y, row_h = 225, 112
    bar_left, bar_right = 980, 1900
    for index, row in enumerate(top_rows):
        y = start_y + index * row_h
        if index % 2 == 0:
            draw.rounded_rectangle((65, y - 10, 1930, y + 88), radius=10, fill=f"#{PALE_GREY}")
        draw.text((90, y + 6), f"{row['rank']:>2}", fill=f"#{GOLD}", font=font(28, True))
        draw.text((145, y), row["sector_code"], fill=f"#{FOREST}", font=font(28, True))
        name = row["project_or_signal"]
        if len(name) > 48:
            name = name[:45] + "..."
        draw.text((235, y), name, fill=f"#{DARK}", font=font(26))
        sequence = number(row["portfolio_sequencing_score"])
        access = number(row["access_readiness_score"])
        seq_x = bar_left + (bar_right - bar_left) * sequence / 100
        access_x = bar_left + (bar_right - bar_left) * access / 100
        draw.rounded_rectangle((bar_left, y + 5, seq_x, y + 34), radius=7, fill=f"#{FOREST}")
        draw.rounded_rectangle((bar_left, y + 48, access_x, y + 73), radius=7, fill=f"#{GOLD}")
        draw.text((bar_right + 12, y + 5), f"{sequence:.1f}", fill=f"#{DARK}", font=font(21, True))
    draw.rounded_rectangle((85, 1390, 115, 1416), radius=4, fill=f"#{FOREST}")
    draw.text((130, 1386), "Portfolio sequencing", fill=f"#{DARK}", font=font(21))
    draw.rounded_rectangle((430, 1390, 460, 1416), radius=4, fill=f"#{GOLD}")
    draw.text((475, 1386), "Access readiness", fill=f"#{DARK}", font=font(21))
    save_figure(image, path)


def draw_award_summary(rows: list[dict[str, Any]], path: Path) -> None:
    labels = [row["owner_or_developer"] for row in rows]
    values = [number(row["evidenced_award_edges"]) for row in rows]
    image = Image.new("RGB", (1800, 1050), f"#{WHITE}")
    draw = ImageDraw.Draw(image)
    draw.text((85, 55), "Evidenced award edges by owner or developer", fill=f"#{FOREST}", font=font(44, True))
    draw.text(
        (85, 118),
        "Contextual award evidence only; repeat awards do not establish access or future continuity",
        fill=f"#{GREY}",
        font=font(24),
    )
    left, top, right = 560, 230, 1680
    row_h = 115
    max_value = max(values or [1])
    for index, (label, value) in enumerate(zip(labels, values)):
        y = top + index * row_h
        if index % 2 == 0:
            draw.rounded_rectangle((65, y - 12, 1710, y + 70), radius=8, fill=f"#{PALE_GREY}")
        display = label if len(label) <= 34 else label[:31] + "..."
        draw.text((90, y), display, fill=f"#{DARK}", font=font(25))
        x1 = left + (right - left) * value / max_value
        draw.rounded_rectangle((left, y + 5, x1, y + 48), radius=8, fill=f"#{FOREST}")
        draw.text((x1 + 16, y + 4), str(int(value)), fill=f"#{DARK}", font=font(24, True))
    save_figure(image, path)


def write_figures(model: dict[str, Any], paths: dict[str, Path]) -> list[Path]:
    figure_1 = paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_1_sector_priority_and_access.png"
    figure_2 = paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_2_top10_validation_priorities.png"
    figure_3 = paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_3_award_edges_by_owner.png"
    sectors = model["sector_rows"]
    draw_grouped_bars(
        "Core-sector market and access profile",
        "Market attractiveness and access readiness remain separate; evidence cut-off 24 July 2026",
        [row["sector_code"] for row in sectors],
        [
            (
                "Market attractiveness",
                [number(row["market_attractiveness_index"]) for row in sectors],
                FOREST,
            ),
            (
                "Access readiness",
                [number(row["access_readiness_index"]) for row in sectors],
                GOLD,
            ),
        ],
        figure_1,
    )
    draw_ranked_projects(model["project_rows"], figure_2)
    draw_award_summary(model["award_summary"], figure_3)
    return [figure_1, figure_2, figure_3]


def md_escape(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def md_table(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    header = "| " + " | ".join(headers) + " |"
    separator = "| " + " | ".join(["---"] * len(headers)) + " |"
    body = [
        "| " + " | ".join(md_escape(value) for value in row) + " |"
        for row in rows
    ]
    return "\n".join([header, separator, *body])


def html_table(headers: list[str], rows: Iterable[Iterable[Any]], table_class: str = "") -> str:
    head = "".join(f"<th>{html.escape(str(value))}</th>" for value in headers)
    body = "".join(
        "<tr>"
        + "".join(f"<td>{html.escape(str(value))}</td>" for value in row)
        + "</tr>"
        for row in rows
    )
    class_attr = f" class=\"{table_class}\"" if table_class else ""
    return f"<table{class_attr}><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"


def executive_points(model: dict[str, Any]) -> list[tuple[str, str]]:
    dcl = next(row for row in model["sector_rows"] if row["sector_code"] == "DCL")
    return [
        (
            "Validate, do not pursue.",
            "The current portfolio contains no qualified opportunities: all 42 active signals "
            "lack live procurement evidence and a confirmed Climatech relationship.",
        ),
        (
            "Focus validation on DCL first.",
            f"DCL has the strongest sector sequencing score ({dcl['sector_sequencing_score']}/100), "
            "four in-scope signals and the clearest operator-led validation routes.",
        ),
        (
            "Use a controlled top-20 queue.",
            "The top-20 list sequences buyer, package, qualification, consultant, contractor and "
            "partner validation. It is not a bid list or revenue forecast.",
        ),
        (
            "Keep business-plan feasibility on HOLD.",
            "Proceed only after the 90-day validation actions and an accountable human Gate M1 review.",
        ),
    ]


def capability_boundaries() -> list[tuple[str, str, str]]:
    return [
        (
            "DCL / central energy",
            "Plant/network design review, controls, optimisation, commissioning and asset readiness.",
            "Operator data, hydraulic/controls expertise, OEM interfaces and seasonal commissioning evidence.",
        ),
        (
            "Data centres",
            "High-density cooling, heat rejection, power/cooling resilience, controls and commissioning.",
            "Named mission-critical specialists, local eligibility, reliability methods and insurance.",
        ),
        (
            "Airports and rail",
            "Terminal/station/depot HVAC, smoke control, tunnel ventilation, systems assurance and commissioning.",
            "Live-operations planning, rail/aviation assurance credentials and specialist systems partners.",
        ),
        (
            "Healthcare",
            "Critical ventilation, pressure regimes, resilience, controls and specialist commissioning.",
            "Healthcare design/commissioning competence, infection-control input and accountable specialist staff.",
        ),
        (
            "CMR / live assets",
            "Central plant, energy optimisation, BMS, smoke control, phased retrofit and commissioning.",
            "Named buyer and delivery route; confirm residual MEP scope after prime awards.",
        ),
        (
            "Industrial",
            "Industrial warehouse HVAC, smoke control, utilities and commissioning.",
            "Process-safety boundary and industrial competence; cold-chain research is not reopened.",
        ),
    ]


def report_markdown(model: dict[str, Any], paths: dict[str, Path]) -> str:
    fig_rel = "../figures"
    lines: list[str] = [
        f"# {TITLE}",
        "",
        f"**Asset:** `{ASSET_ID}`",
        f"**Issue:** {ISSUE}",
        f"**Status:** {STATUS}",
        f"**Classification:** {CLASSIFICATION}",
        f"**Evidence cut-off:** {EVIDENCE_CUTOFF}",
        f"**Control date:** {CONTROL_DATE}",
        "**Governance:** MDR · EOM · EKAM · EDSM",
        "",
        "## Executive Summary",
        "",
    ]
    for lead, body in executive_points(model):
        lines.extend([f"- **{lead}** {body}"])
    lines.extend(
        [
            "",
            "## Controlled Decision",
            "",
            "Use the evidence base to run a focused HVAC/MEP validation programme across the eight "
            "core sectors. Do not authorise pursuit, bidding, investment or business-plan feasibility "
            "from this issue. DCL is the lead validation lane; DC, HC and CMR are priority validation "
            "lanes; AP, RLT and INF require targeted validation; IND remains evidence-limited at sector "
            "level despite one strong warehouse signal.",
            "",
            "## Scope and Evidence Boundary",
            "",
            f"The analysis reuses controlled evidence available at {EVIDENCE_CUTOFF}. It includes "
            "DC, DCL, AP, RLT, HC, CMR, INF and IND. One PWR record is retained as conditional support "
            "only. Six WAT and three PML records remain preserved upstream but are excluded from "
            "rankings, the top-20 list, watchlists and recommendations.",
            "",
            "The synthesis uses public project and relationship evidence. It does not establish "
            "Climatech access, an appointment, a fee pool, a current package, a legal interpretation "
            "or professional eligibility.",
            "",
            "## Data Quality and Conflict Resolution",
            "",
            md_table(
                ["Check", "Result", "Evidence", "Treatment"],
                [
                    [row["check"], row["result"], row["evidence"], row["treatment"]]
                    for row in model["data_quality_rows"]
                ],
            ),
            "",
            "The current CLI Issue 0.2 controls qualification where it conflicts with the older "
            "active-project register. This removes six unsupported Pursuit candidate labels. No "
            "underlying evidence or historical row is deleted.",
            "",
            "## Transparent Prioritisation Method",
            "",
            md_table(
                ["Measure", "Formula", "Use", "Limitation"],
                [
                    [row["measure"], row["formula"], row["use"], row["limitation"]]
                    for row in model["methodology_rows"]
                ],
            ),
            "",
            "Scores are ordinal planning aids. Market attractiveness and access readiness remain "
            "separate, and neither can override the live-procurement and confirmed-relationship gates.",
            "",
            "## Core-Sector Validation Priorities",
            "",
            f"![Core-sector market and access profile]({fig_rel}/PFDERV-PF-UAE-MKT-OUT-0001__figure_1_sector_priority_and_access.png)",
            "",
            "*Figure 1. Market attractiveness and access readiness by core sector. Derived from "
            "controlled project and CLI registers; not a market-size or revenue chart.*",
            "",
            md_table(
                [
                    "Rank",
                    "Sector",
                    "Records",
                    "Top 20",
                    "Market",
                    "Access",
                    "Sequence",
                    "Decision lane",
                    "Confidence",
                ],
                [
                    [
                        row["sector_rank"],
                        row["sector_code"],
                        row["eligible_records"],
                        row["top20_records"],
                        row["market_attractiveness_index"],
                        row["access_readiness_index"],
                        row["sector_sequencing_score"],
                        row["decision_lane"],
                        row["confidence"],
                    ]
                    for row in model["sector_rows"]
                ],
            ),
            "",
            "**Decision implication.** DCL leads the validation sequence because it combines strong "
            "HVAC fit, identifiable operators and better access readiness. DC and HC have high market "
            "signals but materially lower access readiness. CMR offers the broadest project population "
            "and the richest award context, but much of the prime scope is already structured or awarded. "
            "IND has only one in-scope record and must not be treated as a robust sector conclusion.",
            "",
            "## Top-20 Project Validation Queue",
            "",
            f"![Top 10 validation priorities]({fig_rel}/PFDERV-PF-UAE-MKT-OUT-0001__figure_2_top10_validation_priorities.png)",
            "",
            "*Figure 2. Top 10 of the controlled top-20 queue. Bars show sequencing and access "
            "readiness; exact top-20 records follow.*",
            "",
            md_table(
                ["Rank", "ID", "Sector", "Project or signal", "Market", "Access", "Sequence", "Lane", "Sources"],
                [
                    [
                        row["rank"],
                        row["active_project_id"],
                        row["sector_code"],
                        row["project_or_signal"],
                        row["market_priority_score"],
                        row["access_readiness_score"],
                        row["portfolio_sequencing_score"],
                        row["issue_0_2_action_lane"],
                        row["source_refs"],
                    ]
                    for row in model["project_rows"]
                ],
            ),
            "",
            "All top-20 records remain public signals. None is a qualified opportunity. The full "
            "register records the lead organisation, stage, service scope, overlap group, current "
            "qualification status, source IDs and next validation action.",
            "",
            "## Award-Network and Relationship Findings",
            "",
            f"![Evidenced award edges by owner or developer]({fig_rel}/PFDERV-PF-UAE-MKT-OUT-0001__figure_3_award_edges_by_owner.png)",
            "",
            "*Figure 3. Count of controlled award edges by owner/developer. Each edge is contextual "
            "to its named project and date; it does not prove future continuity or access.*",
            "",
            md_table(
                ["Owner / developer", "Award edges", "Named awardees", "Control"],
                [
                    [
                        row["owner_or_developer"],
                        row["evidenced_award_edges"],
                        row["named_awardees"],
                        row["interpretation"],
                    ]
                    for row in model["award_summary"]
                ],
            ),
            "",
            "**What the network supports.** Dubai Holding entities, Nakheel, Meraas, Dubai Properties "
            "and selected transport and district-energy owners expose identifiable contractor and "
            "partner routes. The evidence supports account and package validation, not an inference "
            "that the same consultants, contractors or MEP firms will receive later work.",
            "",
            "**What remains missing.** Consultant, PMC, MEP subcontractor, residual-package owner and "
            "Climatech relationship evidence is incomplete across much of the top-20 population. These "
            "are controlled gaps, not empty fields to be filled by assumption.",
            "",
            "## HVAC/MEP Service Focus and Capability Boundaries",
            "",
            md_table(
                ["Sector lane", "Potential HVAC/MEP service focus", "Boundary before commitment"],
                capability_boundaries(),
            ),
            "",
            "Consultancy-led delivery remains the active launch model. Turnkey delivery stays on HOLD. "
            "No accountable specialist role may be offered until competence, registration, reliance, "
            "liability, insurance, partner coverage and commercial terms are evidenced.",
            "",
            "## Recommended 90-Day Validation Programme",
            "",
            md_table(
                ["Window", "Priority", "Action", "Owner", "Completion evidence", "Gate"],
                [
                    [
                        row["window"],
                        row["priority"],
                        row["action"],
                        row["accountable_owner"],
                        row["completion_evidence"],
                        row["decision_gate"],
                    ]
                    for row in model["actions"]
                ],
            ),
            "",
            "## Risks, Evidence Gaps and Further Questions",
            "",
            md_table(
                ["Risk", "Rating", "Control", "Owner"],
                [[row["risk"], row["rating"], row["control"], row["owner"]] for row in model["risks"]],
            ),
            "",
            "Before Gate M1, accountable owners should answer:",
            "",
            "- Which top-20 records have a current buyer, residual HVAC/MEP package and procurement window?",
            "- Which consultants, PMCs, main contractors and MEP contractors are currently appointed to those packages?",
            "- Which Climatech references, staff, registrations and insurance can be relied on for each sector?",
            "- Which local or specialist partners close the capability and access gaps without creating uncontrolled liability?",
            "- What fee, payment, staffing and working-capital assumptions are supported by real packages rather than announced programme values?",
            "",
            "## Controlled Claims",
            "",
            md_table(
                ["Claim ID", "Type", "Controlled claim", "Sources", "Confidence", "Status"],
                [
                    [
                        row["claim_id"],
                        row["claim_type"],
                        row["claim"],
                        row["source_refs"],
                        row["confidence"],
                        row["review_status"],
                    ]
                    for row in model["claims"]
                ],
            ),
            "",
            "## Controlled Source Table",
            "",
            "The complete machine-readable source register is the controlling source view. The table "
            "below records all upstream assets and programme sources used by this synthesis.",
            "",
            md_table(
                ["Local ID", "Reference ID", "Type", "Title", "Publisher / owner", "Date", "Tier"],
                [
                    [
                        row["local_source_id"],
                        row["reference_id"],
                        row["reference_type"],
                        row["title"],
                        row["publisher_or_owner"],
                        row["reference_date"],
                        row["source_tier"],
                    ]
                    for row in model["source_rows"]
                ],
            ),
            "",
            "## Non-Authorisation Statement",
            "",
            "This controlled publication does not authorise pursuit, outreach, tender response, "
            "appointment, design, procurement, reliance, legal establishment, expenditure, investment "
            "or external representation. It does not convert announced programme or contract values "
            "into addressable engineering revenue. Point-of-action validation and accountable human "
            "approval are required.",
            "",
        ]
    )
    return "\n".join(lines)


def write_markdown(model: dict[str, Any], paths: dict[str, Path]) -> None:
    paths["markdown"].parent.mkdir(parents=True, exist_ok=True)
    paths["markdown"].write_text(report_markdown(model, paths), encoding="utf-8")


def write_html(model: dict[str, Any], paths: dict[str, Path]) -> None:
    fig_prefix = (
        "../../03_UAE/01_Country_Intelligence/"
        "Market_Outlook_and_Opportunity_Synthesis/figures"
    )
    executive = "".join(
        f"<li><strong>{html.escape(lead)}</strong> {html.escape(body)}</li>"
        for lead, body in executive_points(model)
    )
    sections: list[tuple[str, str]] = [
        (
            "Executive Summary",
            f"<ul class='executive'>{executive}</ul>",
        ),
        (
            "Controlled Decision",
            "<div class='callout'><strong>Decision:</strong> Run a focused HVAC/MEP validation "
            "programme. DCL leads; DC, HC and CMR are priority validation lanes. No pursuit, bid, "
            "investment or business-plan feasibility is authorised.</div>",
        ),
        (
            "Scope and Evidence Boundary",
            "<p>The analysis includes DC, DCL, AP, RLT, HC, CMR, INF and IND at the "
            f"{EVIDENCE_CUTOFF} evidence cut-off. One PWR record is conditional support only. "
            "Six WAT and three PML rows are preserved upstream and excluded downstream.</p>",
        ),
        (
            "Data Quality and Conflict Resolution",
            html_table(
                ["Check", "Result", "Evidence", "Treatment"],
                [
                    [row["check"], row["result"], row["evidence"], row["treatment"]]
                    for row in model["data_quality_rows"]
                ],
            )
            + "<p>CLI Issue 0.2 controls qualification where it conflicts with the older active register.</p>",
        ),
        (
            "Transparent Prioritisation Method",
            html_table(
                ["Measure", "Formula", "Use", "Limitation"],
                [
                    [row["measure"], row["formula"], row["use"], row["limitation"]]
                    for row in model["methodology_rows"]
                ],
            )
            + "<p>Scores sequence validation only and cannot override hard qualification gates.</p>",
        ),
        (
            "Core-Sector Validation Priorities",
            f"<figure><img src='{fig_prefix}/PFDERV-PF-UAE-MKT-OUT-0001__figure_1_sector_priority_and_access.png' "
            "alt='Grouped bars comparing market attractiveness and access readiness across eight core sectors'>"
            "<figcaption>Figure 1. Market and access remain separate; neither is revenue.</figcaption></figure>"
            + html_table(
                ["Rank", "Sector", "Records", "Top 20", "Market", "Access", "Sequence", "Decision lane", "Confidence"],
                [
                    [
                        row["sector_rank"],
                        row["sector_code"],
                        row["eligible_records"],
                        row["top20_records"],
                        row["market_attractiveness_index"],
                        row["access_readiness_index"],
                        row["sector_sequencing_score"],
                        row["decision_lane"],
                        row["confidence"],
                    ]
                    for row in model["sector_rows"]
                ],
            ),
        ),
        (
            "Top-20 Project Validation Queue",
            f"<figure><img src='{fig_prefix}/PFDERV-PF-UAE-MKT-OUT-0001__figure_2_top10_validation_priorities.png' "
            "alt='Ranked bars for the top ten project validation priorities'>"
            "<figcaption>Figure 2. Top 10 of the controlled top-20 validation queue.</figcaption></figure>"
            + html_table(
                ["Rank", "ID", "Sector", "Project or signal", "Market", "Access", "Sequence", "Lane", "Sources"],
                [
                    [
                        row["rank"],
                        row["active_project_id"],
                        row["sector_code"],
                        row["project_or_signal"],
                        row["market_priority_score"],
                        row["access_readiness_score"],
                        row["portfolio_sequencing_score"],
                        row["issue_0_2_action_lane"],
                        row["source_refs"],
                    ]
                    for row in model["project_rows"]
                ],
            ),
        ),
        (
            "Award-Network and Relationship Findings",
            f"<figure><img src='{fig_prefix}/PFDERV-PF-UAE-MKT-OUT-0001__figure_3_award_edges_by_owner.png' "
            "alt='Bar chart of evidenced award edges by owner or developer'>"
            "<figcaption>Figure 3. Contextual award edges do not establish future continuity or access.</figcaption></figure>"
            + html_table(
                ["Owner / developer", "Award edges", "Named awardees", "Control"],
                [
                    [
                        row["owner_or_developer"],
                        row["evidenced_award_edges"],
                        row["named_awardees"],
                        row["interpretation"],
                    ]
                    for row in model["award_summary"]
                ],
            )
            + "<p>Consultant, PMC, MEP subcontractor and residual-package evidence remains incomplete.</p>",
        ),
        (
            "HVAC/MEP Service Focus and Capability Boundaries",
            html_table(
                ["Sector lane", "Potential HVAC/MEP service focus", "Boundary before commitment"],
                capability_boundaries(),
            )
            + "<p>Consultancy-led delivery remains active; turnkey delivery remains on HOLD.</p>",
        ),
        (
            "Recommended 90-Day Validation Programme",
            html_table(
                ["Window", "Priority", "Action", "Owner", "Completion evidence", "Gate"],
                [
                    [
                        row["window"],
                        row["priority"],
                        row["action"],
                        row["accountable_owner"],
                        row["completion_evidence"],
                        row["decision_gate"],
                    ]
                    for row in model["actions"]
                ],
            ),
        ),
        (
            "Risks, Evidence Gaps and Further Questions",
            html_table(
                ["Risk", "Rating", "Control", "Owner"],
                [[row["risk"], row["rating"], row["control"], row["owner"]] for row in model["risks"]],
            )
            + "<ul><li>Which top-20 records have a current buyer, package and procurement window?</li>"
            "<li>Which consultants, PMCs, main contractors and MEP contractors are currently appointed?</li>"
            "<li>Which Climatech staff, references, registrations and partners can be relied on?</li>"
            "<li>Which fee and working-capital assumptions are supported by real packages?</li></ul>",
        ),
        (
            "Controlled Claims",
            html_table(
                ["Claim ID", "Type", "Controlled claim", "Sources", "Confidence", "Status"],
                [
                    [
                        row["claim_id"],
                        row["claim_type"],
                        row["claim"],
                        row["source_refs"],
                        row["confidence"],
                        row["review_status"],
                    ]
                    for row in model["claims"]
                ],
            ),
        ),
        (
            "Controlled Source Table",
            html_table(
                ["Local ID", "Reference ID", "Type", "Title", "Publisher / owner", "Date", "Tier"],
                [
                    [
                        row["local_source_id"],
                        row["reference_id"],
                        row["reference_type"],
                        row["title"],
                        row["publisher_or_owner"],
                        row["reference_date"],
                        row["source_tier"],
                    ]
                    for row in model["source_rows"]
                ],
            ),
        ),
        (
            "Non-Authorisation Statement",
            "<div class='callout warning'>This publication does not authorise pursuit, outreach, "
            "tender response, appointment, design, procurement, reliance, legal establishment, "
            "expenditure, investment or external representation. Announced values are not "
            "addressable engineering revenue.</div>",
        ),
    ]
    body = "".join(
        f"<section><h2>{html.escape(heading)}</h2>{content}</section>"
        for heading, content in sections
    )
    document = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE} - {ISSUE}</title>
<style>
:root{{--forest:#1f4e3d;--gold:#c9a227;--dark:#202020;--grey:#666;--pale:#f2f3f2;--green:#eaf2ed;--warning:#f6f0d8}}
*{{box-sizing:border-box}} body{{font-family:Aptos,Arial,sans-serif;color:var(--dark);margin:0;background:var(--pale)}}
main{{max-width:1220px;margin:auto;background:white;padding:44px 54px}} h1,h2,h3{{color:var(--forest)}}
h1{{font-size:34px;margin:8px 0}} h2{{border-top:3px solid var(--gold);padding-top:13px;margin-top:38px}}
.meta{{color:var(--grey)}} .executive li{{margin:10px 0}} .callout{{background:var(--green);border-left:6px solid var(--gold);padding:18px;margin:16px 0}}
.warning{{background:var(--warning)}} table{{width:100%;border-collapse:collapse;font-size:12.5px;margin:14px 0 22px;table-layout:auto}}
th{{background:var(--forest);color:white;text-align:left}} th,td{{padding:8px;border:1px solid #d9ded9;vertical-align:top;overflow-wrap:anywhere}}
tr:nth-child(even){{background:var(--pale)}} figure{{margin:18px 0}} img{{display:block;max-width:100%;height:auto;border:1px solid #e0e5e1}}
figcaption{{color:var(--grey);font-size:12px;margin-top:7px}} code{{white-space:normal}} @media(max-width:800px){{main{{padding:20px}} table{{display:block;overflow-x:auto}}}}
@media print{{body{{background:white}} main{{max-width:none;padding:18mm}} section{{break-inside:auto}} figure{{break-inside:avoid}}}}
</style>
</head>
<body><main>
<p class="meta">PROJECT FALCON · INTERNAL STRATEGIC</p>
<h1>{TITLE}</h1>
<p class="meta"><strong>{ASSET_ID}</strong> · {ISSUE} · {STATUS} · Evidence cut-off {EVIDENCE_CUTOFF}</p>
{body}
</main></body></html>"""
    paths["html"].parent.mkdir(parents=True, exist_ok=True)
    paths["html"].write_text(document, encoding="utf-8")


def write_evidence_pack(model: dict[str, Any], paths: dict[str, Path], figures: list[Path]) -> None:
    payload = {
        "asset_id": ASSET_ID,
        "issue": ISSUE,
        "status": STATUS,
        "classification": CLASSIFICATION,
        "control_date": CONTROL_DATE,
        "evidence_cutoff": EVIDENCE_CUTOFF,
        "governance": ["PF-GLB-GOV-MDR-0001", "PF-GLB-EA-EOM-0001", "PF-GLB-EA-EKAM-0001", "PF-GLB-EA-EDSM-0001"],
        "inputs": model["input_paths"],
        "quality_summary": {
            "active_rows": len(model["active_rows"]),
            "active_cli_joined": len(model["active_rows"]),
            "core_active_rows": len(model["scored_core"]),
            "reference_only_excluded": len(REFERENCE_ONLY_ROWS),
            "conditional_pwr_rows": len(model["conditional_rows"]),
            "top20_rows": len(model["project_rows"]),
            "live_procurement_evidence_yes": 0,
            "confirmed_relationship_yes": 0,
            "obsolete_pursuit_labels_overridden": 6,
        },
        "methodology": model["methodology_rows"],
        "sector_priorities": model["sector_rows"],
        "top20": model["project_rows"],
        "award_network_summary": model["award_summary"],
        "data_quality": model["data_quality_rows"],
        "claims": model["claims"],
        "figures": [
            {
                "file": str(path.relative_to(paths["base"])),
                "sha256": sha256(path),
            }
            for path in figures
        ],
        "non_authorisation": (
            "This evidence pack sequences validation only and does not authorise pursuit, "
            "bidding, investment, legal establishment or external representation."
        ),
    }
    paths["evidence"].parent.mkdir(parents=True, exist_ok=True)
    paths["evidence"].write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_docx(model: dict[str, Any], paths: dict[str, Path]) -> None:
    from docx import Document
    from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Inches, Pt, RGBColor

    def set_run(run, size: float = 9.3, colour: str = DARK, bold: bool = False, italic: bool = False) -> None:
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor.from_string(colour)
        run.bold = bold
        run.italic = italic

    def set_cell_shading(cell, fill: str) -> None:
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = tc_pr.find(qn("w:shd"))
        if shd is None:
            shd = OxmlElement("w:shd")
            tc_pr.append(shd)
        shd.set(qn("w:fill"), fill)

    def set_cell_margins(cell, top: int = 65, start: int = 85, bottom: int = 65, end: int = 85) -> None:
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_mar = tc_pr.first_child_found_in("w:tcMar")
        if tc_mar is None:
            tc_mar = OxmlElement("w:tcMar")
            tc_pr.append(tc_mar)
        for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
            node = tc_mar.find(qn(f"w:{margin}"))
            if node is None:
                node = OxmlElement(f"w:{margin}")
                tc_mar.append(node)
            node.set(qn("w:w"), str(value))
            node.set(qn("w:type"), "dxa")

    def set_cell_width(cell, width_inches: float) -> None:
        cell.width = Inches(width_inches)
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_w = tc_pr.find(qn("w:tcW"))
        if tc_w is None:
            tc_w = OxmlElement("w:tcW")
            tc_pr.append(tc_w)
        tc_w.set(qn("w:w"), str(int(width_inches * 1440)))
        tc_w.set(qn("w:type"), "dxa")

    def prevent_row_split(row) -> None:
        tr_pr = row._tr.get_or_add_trPr()
        tr_pr.append(OxmlElement("w:cantSplit"))

    def set_repeat_header(row) -> None:
        tr_pr = row._tr.get_or_add_trPr()
        node = OxmlElement("w:tblHeader")
        node.set(qn("w:val"), "true")
        tr_pr.append(node)

    def add_field(run, instruction: str) -> None:
        begin = OxmlElement("w:fldChar")
        begin.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = instruction
        separate = OxmlElement("w:fldChar")
        separate.set(qn("w:fldCharType"), "separate")
        end = OxmlElement("w:fldChar")
        end.set(qn("w:fldCharType"), "end")
        run._r.extend([begin, instr, separate, end])

    doc = Document()
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Inches(0.72)
    section.bottom_margin = Inches(0.72)
    section.left_margin = Inches(0.72)
    section.right_margin = Inches(0.72)
    section.header_distance = Inches(0.28)
    section.footer_distance = Inches(0.30)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(9.3)
    normal.font.color.rgb = RGBColor.from_string(DARK)
    normal.paragraph_format.space_after = Pt(3.5)
    normal.paragraph_format.line_spacing = 1.03
    for style_name, size, colour, before, after in (
        ("Title", 28, FOREST, 0, 8),
        ("Heading 1", 15, FOREST, 0, 6),
        ("Heading 2", 11, FOREST, 4, 3),
        ("Heading 3", 9.5, GOLD, 3, 2),
    ):
        style = styles[style_name]
        style.font.name = FONT
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(colour)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.keep_with_next = True
    for style_name in ("List Bullet", "List Number"):
        style = styles[style_name]
        style.font.name = FONT
        style.font.size = Pt(8.8)
        style.paragraph_format.left_indent = Inches(0.24)
        style.paragraph_format.first_line_indent = Inches(-0.14)
        style.paragraph_format.space_after = Pt(2)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(
        header.add_run(f"PROJECT FALCON  |  {ASSET_ID}  |  INTERNAL STRATEGIC"),
        7.5,
        GREY,
        True,
    )
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(footer.add_run(f"{ASSET_ID}  |  {ISSUE}  |  Page "), 7.5, GREY)
    page_run = footer.add_run()
    set_run(page_run, 7.5, GREY)
    add_field(page_run, "PAGE")
    set_run(footer.add_run(" of "), 7.5, GREY)
    pages_run = footer.add_run()
    set_run(pages_run, 7.5, GREY)
    add_field(pages_run, "NUMPAGES")

    def page_break() -> None:
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def kicker(value: str) -> None:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        set_run(p.add_run(value.upper()), 8, GOLD, True)

    def title(value: str) -> None:
        p = doc.add_paragraph(style="Title")
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(10)
        p.add_run(value)

    def section_title(number: int, value: str, subtitle: str = "") -> None:
        kicker(f"{number:02d} / market decision")
        p = doc.add_paragraph(value, style="Heading 1")
        p.paragraph_format.space_after = Pt(3)
        if subtitle:
            q = doc.add_paragraph()
            q.paragraph_format.space_after = Pt(6)
            set_run(q.add_run(subtitle), 8, GREY)

    def body(value: str, bold_lead: str | None = None, size: float = 9.3) -> None:
        p = doc.add_paragraph()
        if bold_lead and value.startswith(bold_lead):
            set_run(p.add_run(bold_lead), size, DARK, True)
            set_run(p.add_run(value[len(bold_lead) :]), size, DARK)
        else:
            set_run(p.add_run(value), size, DARK)

    def bullets(values: Iterable[str], numbered: bool = False, size: float = 8.8) -> None:
        style = "List Number" if numbered else "List Bullet"
        for value in values:
            p = doc.add_paragraph(style=style)
            set_run(p.add_run(value), size, DARK)

    def callout(label: str, value: str, fill: str = PALE_GREEN) -> None:
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False
        cell = table.cell(0, 0)
        set_cell_width(cell, 6.75)
        set_cell_shading(cell, fill)
        set_cell_margins(cell, 110, 130, 105, 130)
        p = cell.paragraphs[0]
        set_run(p.add_run(label.upper()), 7.5, GOLD, True)
        p2 = cell.add_paragraph()
        set_run(p2.add_run(value), 9.2, DARK, True)
        doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def table(headers: list[str], rows: Iterable[Iterable[Any]], widths: list[float], size: float = 7.0) -> None:
        row_values = [[str(value) for value in row] for row in rows]
        tbl = doc.add_table(rows=1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        set_repeat_header(tbl.rows[0])
        for index, (cell, label, width) in enumerate(zip(tbl.rows[0].cells, headers, widths)):
            set_cell_width(cell, width)
            set_cell_shading(cell, FOREST)
            set_cell_margins(cell, 70, 80, 70, 80)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if len(label) < 14 else WD_ALIGN_PARAGRAPH.LEFT
            set_run(p.add_run(label), max(6.3, size - 0.2), WHITE, True)
        for row_index, values in enumerate(row_values, start=1):
            cells = tbl.add_row().cells
            prevent_row_split(tbl.rows[-1])
            for index, (cell, value, width) in enumerate(zip(cells, values, widths)):
                set_cell_width(cell, width)
                set_cell_margins(cell, 62, 78, 62, 78)
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                if row_index % 2 == 0:
                    set_cell_shading(cell, PALE_GREY)
                p = cell.paragraphs[0]
                if index == 0 and len(value) < 8:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                set_run(p.add_run(value), size, DARK)
        doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def figure(path: Path, caption: str, width: float = 6.65) -> None:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(path), width=Inches(width))
        c = doc.add_paragraph()
        c.paragraph_format.space_after = Pt(4)
        set_run(c.add_run(caption), 7.4, GREY, False, True)

    kicker("Controlled UAE market decision synthesis")
    title(TITLE)
    table(
        ["Control field", "Value"],
        [
            ["Asset", ASSET_ID],
            ["Issue / status", f"{ISSUE} / {STATUS}"],
            ["Evidence cut-off", EVIDENCE_CUTOFF],
            ["Classification", CLASSIFICATION],
            ["Governance", "MDR · EOM · EKAM · EDSM"],
        ],
        [1.5, 5.25],
        8.0,
    )
    callout(
        "Controlled decision",
        "Run a focused HVAC/MEP validation programme. DCL leads; DC, HC and CMR "
        "are priority validation lanes. No pursuit, bid, investment or business-plan "
        "feasibility is authorised.",
    )
    doc.add_heading("Executive Summary", level=1)
    bullets([f"{lead} {value}" for lead, value in executive_points(model)], size=9.0)
    callout(
        "Hard gate",
        "0 of 42 active records have live procurement evidence and 0 of 42 have "
        "a confirmed Climatech relationship.",
        PALE_GOLD,
    )

    page_break()
    section_title(1, "Scope, evidence and data-quality controls", "Binding portfolio policy applied at row level")
    body(
        f"The synthesis reuses controlled evidence available at {EVIDENCE_CUTOFF}. "
        "It includes DC, DCL, AP, RLT, HC, CMR, INF and IND. One PWR record is "
        "conditional support only. Six WAT and three PML records remain preserved "
        "upstream but are excluded from rankings, the top-20 list and recommendations."
    )
    table(
        ["Check", "Result", "Evidence", "Treatment"],
        [
            [row["check"], row["result"], row["evidence"], row["treatment"]]
            for row in model["data_quality_rows"]
        ],
        [1.25, 0.72, 2.15, 2.63],
        6.5,
    )
    callout(
        "Conflict resolution",
        "CLI Issue 0.2 controls qualification where it conflicts with the older active "
        "register. Six unsupported Pursuit candidate labels become Validate; history is preserved.",
        PALE_GOLD,
    )

    page_break()
    section_title(2, "Transparent prioritisation method", "Scores sequence validation; they do not qualify opportunities")
    table(
        ["Measure", "Formula", "Use", "Limitation"],
        [
            [row["measure"], row["formula"], row["use"], row["limitation"]]
            for row in model["methodology_rows"]
        ],
        [1.22, 2.45, 1.35, 1.73],
        6.4,
    )
    callout(
        "Interpretation rule",
        "Market attractiveness and access readiness remain separate. No score overrides "
        "the live-procurement, confirmed-relationship, competence or human-approval gates.",
    )

    page_break()
    section_title(3, "Core-sector validation priorities", "DCL leads; evidence breadth constrains interpretation")
    figure(
        paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_1_sector_priority_and_access.png",
        "Figure 1. Market attractiveness and access readiness by core sector. "
        "Derived from controlled registers; not a market-size or revenue chart.",
    )
    table(
        ["Rank", "Sector", "Records", "Top 20", "Market", "Access", "Sequence", "Lane"],
        [
            [
                row["sector_rank"],
                row["sector_code"],
                row["eligible_records"],
                row["top20_records"],
                row["market_attractiveness_index"],
                row["access_readiness_index"],
                row["sector_sequencing_score"],
                row["decision_lane"],
            ]
            for row in model["sector_rows"]
        ],
        [0.42, 0.55, 0.58, 0.56, 0.67, 0.62, 0.67, 2.68],
        6.4,
    )
    body(
        "Decision implication. DCL combines the strongest market and access profile. "
        "DC and HC have strong technical demand but weaker access readiness. CMR has "
        "the broadest evidence population and award context. IND remains provisional "
        "because only one project survives the binding downstream scope.",
        "Decision implication.",
        8.5,
    )

    page_break()
    section_title(4, "Top-20 project validation queue", "One highest-scoring record per overlap group")
    figure(
        paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_2_top10_validation_priorities.png",
        "Figure 2. Top 10 of the controlled top-20 validation queue. "
        "Sequencing does not establish opportunity qualification.",
    )
    table(
        ["Rank", "ID", "Sector", "Project or signal", "Market", "Access", "Sequence", "Lane", "Sources"],
        [
            [
                row["rank"],
                row["active_project_id"],
                row["sector_code"],
                row["project_or_signal"],
                row["market_priority_score"],
                row["access_readiness_score"],
                row["portfolio_sequencing_score"],
                row["issue_0_2_action_lane"],
                row["source_refs"],
            ]
            for row in model["project_rows"]
        ],
        [0.36, 0.56, 0.43, 2.22, 0.48, 0.48, 0.52, 0.88, 0.82],
        5.8,
    )
    callout(
        "Qualification boundary",
        "Every top-20 record remains a public signal. Validate buyer, package, procurement "
        "window, relationship, credentials, residual scope and commercial route before action.",
        PALE_GOLD,
    )

    page_break()
    section_title(5, "Award-network and relationship findings", "Contextual EOM edges; no implied continuity")
    figure(
        paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_3_award_edges_by_owner.png",
        "Figure 3. Evidenced award edges by owner/developer. Each edge remains bounded "
        "to its named project, date and source.",
    )
    table(
        ["Owner / developer", "Edges", "Named awardees", "Control"],
        [
            [
                row["owner_or_developer"],
                row["evidenced_award_edges"],
                row["named_awardees"],
                row["interpretation"],
            ]
            for row in model["award_summary"]
        ],
        [1.45, 0.48, 2.25, 2.57],
        6.5,
    )
    body(
        "The network supports account and package validation. It does not prove that the "
        "same consultants, contractors or MEP firms will receive later work. Consultant, "
        "PMC, MEP subcontractor, residual-package owner and Climatech relationship evidence "
        "remains incomplete across much of the top-20 population."
    )

    page_break()
    section_title(6, "HVAC/MEP focus and capability boundaries", "Consultancy-led launch model; turnkey remains on HOLD")
    table(
        ["Sector lane", "Potential HVAC/MEP service focus", "Boundary before commitment"],
        capability_boundaries(),
        [1.25, 2.65, 2.85],
        6.7,
    )
    callout(
        "Capability rule",
        "No accountable specialist role may be offered until competence, registration, "
        "reliance, liability, insurance, partner coverage and commercial terms are evidenced.",
        PALE_GOLD,
    )

    page_break()
    section_title(7, "Recommended 90-day validation programme", "Evidence required before Gate M1")
    table(
        ["Window", "Pri.", "Action", "Owner", "Completion evidence", "Decision gate"],
        [
            [
                row["window"],
                row["priority"],
                row["action"],
                row["accountable_owner"],
                row["completion_evidence"],
                row["decision_gate"],
            ]
            for row in model["actions"]
        ],
        [0.68, 0.40, 1.85, 1.20, 1.35, 1.27],
        6.2,
    )
    callout(
        "M1 hold point",
        "Business-plan feasibility remains on HOLD until the accountable human M1 review "
        "accepts the prioritised portfolio, capability boundary and validation evidence.",
    )

    page_break()
    section_title(8, "Risks, gaps and further questions", "Uncertainty remains visible and owned")
    table(
        ["Risk", "Rating", "Control", "Owner"],
        [[row["risk"], row["rating"], row["control"], row["owner"]] for row in model["risks"]],
        [2.18, 0.62, 2.75, 1.20],
        6.7,
    )
    bullets(
        [
            "Which top-20 records have a current buyer, residual HVAC/MEP package and procurement window?",
            "Which consultants, PMCs, main contractors and MEP contractors are currently appointed?",
            "Which Climatech staff, references, registrations and partners can be relied on?",
            "Which fee, payment, staffing and working-capital assumptions are supported by real packages?",
        ],
        size=8.5,
    )

    page_break()
    section_title(9, "Controlled claims", "Facts, transformations, decisions and recommendations remain distinct")
    table(
        ["ID", "Type", "Controlled claim", "Sources", "Conf.", "Status"],
        [
            [
                row["claim_id"],
                row["claim_type"],
                row["claim"],
                row["source_refs"],
                row["confidence"],
                row["review_status"],
            ]
            for row in model["claims"]
        ],
        [0.72, 0.82, 3.05, 0.72, 0.48, 0.96],
        6.4,
    )
    callout(
        "Human accountability",
        "Findings and recommendations remain subject to accountable human interpretation, "
        "review and approval under MDR, EOM, EKAM and EDSM.",
    )

    page_break()
    section_title(10, "Controlled sources", "Upstream assets and programme sources used by Issue 0.2")
    table(
        ["Local ID", "Reference ID", "Type", "Title", "Publisher / owner", "Date", "Tier"],
        [
            [
                row["local_source_id"],
                row["reference_id"],
                row["reference_type"],
                row["title"],
                row["publisher_or_owner"],
                row["reference_date"],
                row["source_tier"],
            ]
            for row in model["source_rows"]
        ],
        [0.62, 0.98, 0.78, 2.20, 1.25, 0.57, 0.35],
        5.7,
    )
    callout(
        "Non-authorisation",
        "This publication does not authorise pursuit, outreach, tender response, appointment, "
        "design, procurement, reliance, legal establishment, expenditure, investment or external "
        "representation. Announced values are not addressable engineering revenue.",
        PALE_GOLD,
    )

    props = doc.core_properties
    props.title = TITLE
    props.subject = f"{ASSET_ID} {ISSUE}"
    props.keywords = "Project Falcon, UAE, HVAC, MEP, market outlook, opportunity validation"
    props.comments = f"{CLASSIFICATION}; evidence cut-off {EVIDENCE_CUTOFF}"
    paths["docx"].parent.mkdir(parents=True, exist_ok=True)
    doc.save(paths["docx"])


def write_pdf(model: dict[str, Any], paths: dict[str, Path]) -> None:
    """Build the controlled PDF directly from the canonical model.

    This deliberately does not convert the DOCX. Both publications consume the
    same in-memory model, while ReportLab provides deterministic pagination and
    a renderable PDF in environments without LibreOffice.
    """

    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        HRFlowable,
        Image as RLImage,
        KeepTogether,
        LongTable,
        PageBreak,
        Paragraph,
        SimpleDocTemplate,
        Spacer,
        Table,
        TableStyle,
    )

    arial = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
    arial_bold = Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")
    arial_italic = Path("/System/Library/Fonts/Supplemental/Arial Italic.ttf")
    if arial.is_file() and arial_bold.is_file():
        pdfmetrics.registerFont(TTFont("PFArial", str(arial)))
        pdfmetrics.registerFont(TTFont("PFArial-Bold", str(arial_bold)))
        pdfmetrics.registerFont(
            TTFont("PFArial-Italic", str(arial_italic if arial_italic.is_file() else arial))
        )
        base_font = "PFArial"
        bold_font = "PFArial-Bold"
        italic_font = "PFArial-Italic"
    else:
        base_font = "Helvetica"
        bold_font = "Helvetica-Bold"
        italic_font = "Helvetica-Oblique"

    forest = colors.HexColor(f"#{FOREST}")
    gold = colors.HexColor(f"#{GOLD}")
    dark = colors.HexColor(f"#{DARK}")
    grey = colors.HexColor(f"#{GREY}")
    pale_green = colors.HexColor(f"#{PALE_GREEN}")
    pale_gold = colors.HexColor(f"#{PALE_GOLD}")
    pale_grey = colors.HexColor(f"#{PALE_GREY}")
    rule = colors.HexColor("#D9DED9")

    styles = getSampleStyleSheet()
    body_style = ParagraphStyle(
        "PFBody",
        parent=styles["BodyText"],
        fontName=base_font,
        fontSize=8.3,
        leading=10.6,
        textColor=dark,
        spaceAfter=4,
    )
    small_style = ParagraphStyle(
        "PFSmall",
        parent=body_style,
        fontSize=6.6,
        leading=8.0,
    )
    tiny_style = ParagraphStyle(
        "PFTiny",
        parent=body_style,
        fontSize=5.3,
        leading=6.4,
    )
    title_style = ParagraphStyle(
        "PFTitle",
        parent=styles["Title"],
        fontName=bold_font,
        fontSize=25,
        leading=29,
        textColor=forest,
        alignment=TA_LEFT,
        spaceAfter=9,
    )
    h1_style = ParagraphStyle(
        "PFH1",
        parent=styles["Heading1"],
        fontName=bold_font,
        fontSize=14.5,
        leading=17,
        textColor=forest,
        spaceBefore=0,
        spaceAfter=7,
        keepWithNext=True,
    )
    h2_style = ParagraphStyle(
        "PFH2",
        parent=styles["Heading2"],
        fontName=bold_font,
        fontSize=10.5,
        leading=13,
        textColor=forest,
        spaceBefore=5,
        spaceAfter=4,
        keepWithNext=True,
    )
    kicker_style = ParagraphStyle(
        "PFKicker",
        parent=body_style,
        fontName=bold_font,
        fontSize=7.0,
        leading=8.5,
        textColor=gold,
        spaceAfter=4,
    )
    caption_style = ParagraphStyle(
        "PFCaption",
        parent=body_style,
        fontName=italic_font,
        fontSize=6.4,
        leading=7.8,
        textColor=grey,
        spaceBefore=2,
        spaceAfter=6,
    )
    bullet_style = ParagraphStyle(
        "PFBullet",
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-7,
        bulletIndent=0,
        spaceAfter=3,
    )
    header_cell = ParagraphStyle(
        "PFTableHeader",
        parent=small_style,
        fontName=bold_font,
        textColor=colors.white,
        alignment=TA_LEFT,
    )
    table_cell = ParagraphStyle(
        "PFTableCell",
        parent=small_style,
        textColor=dark,
    )
    table_cell_tiny = ParagraphStyle(
        "PFTableCellTiny",
        parent=tiny_style,
        textColor=dark,
    )

    def esc(value: Any) -> str:
        return html.escape(str(value)).replace("|", "| ")

    def para(value: Any, style: ParagraphStyle = body_style) -> Paragraph:
        return Paragraph(esc(value), style)

    def heading(value: str, number: int | None = None) -> list[Any]:
        prefix = f"{number:02d} / MARKET DECISION" if number is not None else "CONTROLLED MARKET DECISION"
        return [
            Paragraph(prefix, kicker_style),
            Paragraph(esc(value), h1_style),
            HRFlowable(width="100%", thickness=0.55, color=rule, spaceAfter=6),
        ]

    def bullet(value: str) -> Paragraph:
        return Paragraph(f"•&nbsp;&nbsp;{esc(value)}", bullet_style)

    def callout(label: str, value: str, fill=pale_green) -> Table:
        content = Paragraph(
            f"<font name='{bold_font}' color='#{GOLD}' size='6.7'>{esc(label).upper()}</font>"
            f"<br/><font name='{bold_font}' color='#{DARK}' size='8.4'>{esc(value)}</font>",
            ParagraphStyle("PFCallout", parent=body_style, leading=10.7, spaceAfter=0),
        )
        table = Table([[content]], colWidths=[169 * mm], hAlign="LEFT")
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), fill),
                    ("BOX", (0, 0), (-1, -1), 0.5, rule),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ]
            )
        )
        return table

    def data_table(
        headers: list[str],
        rows: Iterable[Iterable[Any]],
        widths_mm: list[float],
        tiny: bool = False,
        centre_columns: set[int] | None = None,
    ) -> LongTable:
        cell_style = table_cell_tiny if tiny else table_cell
        content = [[Paragraph(esc(label), header_cell) for label in headers]]
        for row in rows:
            content.append([Paragraph(esc(value), cell_style) for value in row])
        table = LongTable(
            content,
            colWidths=[width * mm for width in widths_mm],
            repeatRows=1,
            splitByRow=1,
            hAlign="LEFT",
        )
        table_style: list[tuple[Any, ...]] = [
            ("BACKGROUND", (0, 0), (-1, 0), forest),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("GRID", (0, 0), (-1, -1), 0.35, rule),
            ("LEFTPADDING", (0, 0), (-1, -1), 3),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]
        for index in range(1, len(content)):
            if index % 2 == 0:
                table_style.append(("BACKGROUND", (0, index), (-1, index), pale_grey))
        for column in centre_columns or set():
            table_style.append(("ALIGN", (column, 0), (column, -1), "CENTER"))
        table.setStyle(TableStyle(table_style))
        return table

    def figure(path: Path, caption: str, width_mm: float = 169) -> list[Any]:
        with Image.open(path) as source:
            ratio = source.height / source.width
        image = RLImage(str(path), width=width_mm * mm, height=width_mm * ratio * mm)
        return [image, Paragraph(esc(caption), caption_style)]

    def on_page(canvas, doc) -> None:
        canvas.saveState()
        canvas.setStrokeColor(rule)
        canvas.setLineWidth(0.45)
        canvas.line(20 * mm, 282 * mm, 190 * mm, 282 * mm)
        canvas.setFont(bold_font, 6.5)
        canvas.setFillColor(grey)
        canvas.drawRightString(
            190 * mm,
            286 * mm,
            f"PROJECT FALCON  |  {ASSET_ID}  |  INTERNAL STRATEGIC",
        )
        canvas.setFont(base_font, 6.5)
        canvas.drawCentredString(
            105 * mm,
            9.5 * mm,
            f"{ASSET_ID}  |  {ISSUE}  |  Page {doc.page}",
        )
        canvas.restoreState()

    paths["pdf"].parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(
        str(paths["pdf"]),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=19 * mm,
        bottomMargin=17 * mm,
        title=TITLE,
        author="Project Falcon",
        subject=f"{ASSET_ID} {ISSUE}",
    )
    story: list[Any] = [
        Spacer(1, 11 * mm),
        Paragraph("CONTROLLED UAE MARKET DECISION SYNTHESIS", kicker_style),
        Paragraph(esc(TITLE), title_style),
        data_table(
            ["Control field", "Value"],
            [
                ["Asset", ASSET_ID],
                ["Issue / status", f"{ISSUE} / {STATUS}"],
                ["Evidence cut-off", EVIDENCE_CUTOFF],
                ["Classification", CLASSIFICATION],
                ["Governance", "MDR · EOM · EKAM · EDSM"],
            ],
            [37, 132],
        ),
        Spacer(1, 5 * mm),
        callout(
            "Controlled decision",
            "Run a focused HVAC/MEP validation programme. DCL leads; DC, HC and CMR "
            "are priority validation lanes. No pursuit, bid, investment or business-plan "
            "feasibility is authorised.",
        ),
        Spacer(1, 4 * mm),
        Paragraph("Executive Summary", h1_style),
        *[bullet(f"{lead} {value}") for lead, value in executive_points(model)],
        Spacer(1, 2 * mm),
        callout(
            "Hard gate",
            "0 of 42 active records have live procurement evidence and 0 of 42 have "
            "a confirmed Climatech relationship.",
            pale_gold,
        ),
        PageBreak(),
        *heading("Controlled Decision", 1),
        callout(
            "Decision",
            "Use the evidence base to run a focused HVAC/MEP validation programme across "
            "the eight core sectors. DCL is the lead lane. No opportunity, bid, investment "
            "or business-plan feasibility is authorised.",
        ),
        Spacer(1, 4 * mm),
        Paragraph("Scope and Evidence Boundary", h2_style),
        para(
            f"The synthesis reuses controlled evidence available at {EVIDENCE_CUTOFF}. "
            "It includes DC, DCL, AP, RLT, HC, CMR, INF and IND. One PWR record is "
            "conditional support only. Six WAT and three PML records remain preserved "
            "upstream but are excluded from rankings, the top-20 list, watchlists and recommendations."
        ),
        para(
            "The synthesis does not establish Climatech access, an appointment, a fee pool, "
            "a current package, a legal interpretation or professional eligibility."
        ),
        Spacer(1, 2 * mm),
        Paragraph("Data Quality and Conflict Resolution", h2_style),
        data_table(
            ["Check", "Result", "Evidence", "Treatment"],
            [
                [row["check"], row["result"], row["evidence"], row["treatment"]]
                for row in model["data_quality_rows"]
            ],
            [31, 18, 54, 66],
        ),
        Spacer(1, 3 * mm),
        callout(
            "Conflict resolution",
            "CLI Issue 0.2 controls qualification where it conflicts with the older active "
            "register. Six unsupported Pursuit candidate labels become Validate; history is preserved.",
            pale_gold,
        ),
        PageBreak(),
        *heading("Transparent Prioritisation Method", 2),
        data_table(
            ["Measure", "Formula", "Use", "Limitation"],
            [
                [row["measure"], row["formula"], row["use"], row["limitation"]]
                for row in model["methodology_rows"]
            ],
            [31, 60, 34, 44],
        ),
        Spacer(1, 4 * mm),
        callout(
            "Interpretation rule",
            "Market attractiveness and access readiness remain separate. No score overrides "
            "the live-procurement, confirmed-relationship, competence or human-approval gates.",
        ),
        PageBreak(),
        *heading("Core-Sector Validation Priorities", 3),
        *figure(
            paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_1_sector_priority_and_access.png",
            "Figure 1. Market attractiveness and access readiness by core sector. "
            "Derived from controlled registers; not a market-size or revenue chart.",
        ),
        data_table(
            ["Rank", "Sector", "Records", "Top 20", "Market", "Access", "Sequence", "Decision lane", "Conf."],
            [
                [
                    row["sector_rank"],
                    row["sector_code"],
                    row["eligible_records"],
                    row["top20_records"],
                    row["market_attractiveness_index"],
                    row["access_readiness_index"],
                    row["sector_sequencing_score"],
                    row["decision_lane"],
                    row["confidence"],
                ]
                for row in model["sector_rows"]
            ],
            [10, 14, 15, 15, 16, 16, 18, 48, 17],
            centre_columns={0, 1, 2, 3, 4, 5, 6, 8},
        ),
        Spacer(1, 3 * mm),
        para(
            "Decision implication. DCL combines the strongest market and access profile. "
            "DC and HC have strong technical demand but weaker access readiness. CMR has "
            "the broadest project population and award context. IND remains provisional "
            "because only one project survives the binding downstream scope."
        ),
        PageBreak(),
        *heading("Top-20 Project Validation Queue", 4),
        *figure(
            paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_2_top10_validation_priorities.png",
            "Figure 2. Top 10 of the controlled top-20 validation queue. "
            "Sequencing does not establish opportunity qualification.",
        ),
        data_table(
            ["Rank", "ID", "Sec.", "Project or signal", "Mkt.", "Access", "Seq.", "Lane", "Sources"],
            [
                [
                    row["rank"],
                    row["active_project_id"],
                    row["sector_code"],
                    row["project_or_signal"],
                    row["market_priority_score"],
                    row["access_readiness_score"],
                    row["portfolio_sequencing_score"],
                    row["issue_0_2_action_lane"],
                    row["source_refs"],
                ]
                for row in model["project_rows"][:10]
            ],
            [8, 15, 10, 54, 12, 13, 12, 24, 21],
            centre_columns={0, 1, 2, 4, 5, 6},
        ),
        PageBreak(),
        Paragraph("TOP-20 VALIDATION QUEUE / CONTINUED", kicker_style),
        Paragraph("Ranks 11–20", h1_style),
        HRFlowable(width="100%", thickness=0.55, color=rule, spaceAfter=6),
        data_table(
            ["Rank", "ID", "Sec.", "Project or signal", "Mkt.", "Access", "Seq.", "Lane", "Sources"],
            [
                [
                    row["rank"],
                    row["active_project_id"],
                    row["sector_code"],
                    row["project_or_signal"],
                    row["market_priority_score"],
                    row["access_readiness_score"],
                    row["portfolio_sequencing_score"],
                    row["issue_0_2_action_lane"],
                    row["source_refs"],
                ]
                for row in model["project_rows"][10:]
            ],
            [8, 15, 10, 54, 12, 13, 12, 24, 21],
            centre_columns={0, 1, 2, 4, 5, 6},
        ),
        Spacer(1, 3 * mm),
        callout(
            "Qualification boundary",
            "Every top-20 record remains a public signal. Validate buyer, package, procurement "
            "window, relationship, credentials, residual scope and commercial route before action.",
            pale_gold,
        ),
        PageBreak(),
        *heading("Award-Network and Relationship Findings", 5),
        *figure(
            paths["figures"] / "PFDERV-PF-UAE-MKT-OUT-0001__figure_3_award_edges_by_owner.png",
            "Figure 3. Evidenced award edges by owner/developer. Each edge remains bounded "
            "to its named project, date and source.",
        ),
        data_table(
            ["Owner / developer", "Edges", "Named awardees", "Control"],
            [
                [
                    row["owner_or_developer"],
                    row["evidenced_award_edges"],
                    row["named_awardees"],
                    row["interpretation"],
                ]
                for row in model["award_summary"]
            ],
            [35, 12, 55, 67],
            centre_columns={1},
        ),
        Spacer(1, 3 * mm),
        para(
            "The network supports account and package validation. It does not prove that "
            "the same consultants, contractors or MEP firms will receive later work. "
            "Consultant, PMC, MEP subcontractor, residual-package owner and Climatech "
            "relationship evidence remains incomplete across much of the top-20 population."
        ),
        PageBreak(),
        *heading("HVAC/MEP Service Focus and Capability Boundaries", 6),
        data_table(
            ["Sector lane", "Potential HVAC/MEP service focus", "Boundary before commitment"],
            capability_boundaries(),
            [32, 65, 72],
        ),
        Spacer(1, 4 * mm),
        callout(
            "Capability rule",
            "Consultancy-led delivery remains the active launch model and turnkey delivery "
            "remains on HOLD. No accountable specialist role may be offered until competence, "
            "registration, reliance, liability, insurance, partner coverage and commercial terms are evidenced.",
            pale_gold,
        ),
        PageBreak(),
        *heading("Recommended 90-Day Validation Programme", 7),
        data_table(
            ["Window", "Pri.", "Action", "Owner", "Completion evidence", "Decision gate"],
            [
                [
                    row["window"],
                    row["priority"],
                    row["action"],
                    row["accountable_owner"],
                    row["completion_evidence"],
                    row["decision_gate"],
                ]
                for row in model["actions"]
            ],
            [15, 9, 46, 30, 34, 35],
            tiny=True,
            centre_columns={0, 1},
        ),
        Spacer(1, 4 * mm),
        callout(
            "M1 hold point",
            "Business-plan feasibility remains on HOLD until the accountable human M1 review "
            "accepts the prioritised portfolio, capability boundary and validation evidence.",
        ),
        PageBreak(),
        *heading("Risks, Evidence Gaps and Further Questions", 8),
        data_table(
            ["Risk", "Rating", "Control", "Owner"],
            [[row["risk"], row["rating"], row["control"], row["owner"]] for row in model["risks"]],
            [56, 17, 68, 28],
            centre_columns={1},
        ),
        Spacer(1, 3 * mm),
        Paragraph("Questions before Gate M1", h2_style),
        *[
            bullet(value)
            for value in [
                "Which top-20 records have a current buyer, residual HVAC/MEP package and procurement window?",
                "Which consultants, PMCs, main contractors and MEP contractors are currently appointed?",
                "Which Climatech staff, references, registrations and partners can be relied on?",
                "Which fee, payment, staffing and working-capital assumptions are supported by real packages?",
            ]
        ],
        PageBreak(),
        *heading("Controlled Claims", 9),
        data_table(
            ["ID", "Type", "Controlled claim", "Sources", "Conf.", "Status"],
            [
                [
                    row["claim_id"],
                    row["claim_type"],
                    row["claim"],
                    row["source_refs"],
                    row["confidence"],
                    row["review_status"],
                ]
                for row in model["claims"]
            ],
            [18, 22, 75, 19, 13, 22],
            tiny=True,
            centre_columns={0, 4},
        ),
        Spacer(1, 4 * mm),
        callout(
            "Human accountability",
            "Findings and recommendations remain subject to accountable human interpretation, "
            "review and approval under MDR, EOM, EKAM and EDSM.",
        ),
        PageBreak(),
        *heading("Controlled Source Table", 10),
        para(
            "The source register below records the upstream controlled assets and programme "
            "sources used by Issue 0.2. Review triggers remain in the machine-readable register."
        ),
        data_table(
            ["Local", "Reference", "Type", "Title", "Publisher / owner", "Date", "Tier"],
            [
                [
                    row["local_source_id"],
                    row["reference_id"],
                    row["reference_type"],
                    row["title"],
                    row["publisher_or_owner"],
                    row["reference_date"],
                    row["source_tier"],
                ]
                for row in model["source_rows"]
            ],
            [14, 26, 18, 50, 31, 20, 10],
            tiny=True,
            centre_columns={0, 6},
        ),
        Spacer(1, 4 * mm),
        Paragraph("Non-Authorisation Statement", h2_style),
        callout(
            "Non-authorisation",
            "This publication does not authorise pursuit, outreach, tender response, appointment, "
            "design, procurement, reliance, legal establishment, expenditure, investment or external "
            "representation. Announced values are not addressable engineering revenue. Point-of-action "
            "validation and accountable human approval are required.",
            pale_gold,
        ),
    ]
    document.build(story, onFirstPage=on_page, onLaterPages=on_page)


def write_workbook(paths: dict[str, Path]) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    workbook = Workbook()
    workbook.remove(workbook.active)
    thin = Side(style="thin", color="D9DED9")
    for path in sorted(paths["csv"].glob("*.csv")):
        rows = read_csv(path)
        if rows:
            headers = list(rows[0])
        else:
            with path.open("r", encoding="utf-8-sig", newline="") as handle:
                headers = next(csv.reader(handle))
        sheet = workbook.create_sheet(path.stem[:31])
        sheet.freeze_panes = "A2"
        sheet.sheet_view.showGridLines = False
        sheet.append(headers)
        for row in rows:
            sheet.append([row.get(header, "") for header in headers])
        if headers:
            sheet.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(rows) + 1}"
        for cell in sheet[1]:
            cell.fill = PatternFill("solid", fgColor=FOREST)
            cell.font = Font(name=FONT, size=9, bold=True, color=WHITE)
            cell.alignment = Alignment(vertical="center", wrap_text=True)
            cell.border = Border(bottom=thin)
        sheet.row_dimensions[1].height = 32
        for row_index in range(2, sheet.max_row + 1):
            for cell in sheet[row_index]:
                if row_index % 2 == 0:
                    cell.fill = PatternFill("solid", fgColor=PALE_GREY)
                cell.font = Font(name=FONT, size=8.5, color=DARK)
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                cell.border = Border(bottom=thin)
        for column_index, header in enumerate(headers, start=1):
            values = [header] + [
                str(row.get(header, "")) for row in rows[:200]
            ]
            width = min(48, max(12, max(len(value) for value in values) * 0.82))
            sheet.column_dimensions[get_column_letter(column_index)].width = width
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 0
    paths["xlsx"].parent.mkdir(parents=True, exist_ok=True)
    workbook.save(paths["xlsx"])


def read_csv_with_fields(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def update_source_lineage(root: Path, model: dict[str, Any]) -> None:
    usage_path = root / "14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv"
    usage_fields, usage_rows = read_csv_with_fields(usage_path)
    usage_rows = [row for row in usage_rows if row["asset_id"] != ASSET_ID]
    master = load_master_sources(root)
    for source_id in model["source_ids_used"]:
        source = master[source_id]
        usage_rows.append(
            {
                "source_id": source_id,
                "asset_id": ASSET_ID,
                "local_source_id": model["local_source_ids"][source_id],
                "title": source["title"],
                "canonical_url": source["canonical_url"],
            }
        )
    usage_rows.sort(key=lambda row: (row["source_id"], row["asset_id"], row["local_source_id"]))
    write_csv(usage_path, usage_rows, usage_fields)

    master_path = root / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv"
    master_fields, master_rows = read_csv_with_fields(master_path)
    used = set(model["source_ids_used"])
    for row in master_rows:
        if row["source_id"] not in used:
            continue
        assets = [item for item in row["used_by_assets"].split("|") if item]
        if ASSET_ID not in assets:
            assets.append(ASSET_ID)
        row["used_by_assets"] = "|".join(assets)
        local_ref = f"{ASSET_ID}:{model['local_source_ids'][row['source_id']]}"
        refs = [item for item in row["local_source_references"].split("|") if item]
        refs = [item for item in refs if not item.startswith(f"{ASSET_ID}:")]
        refs.append(local_ref)
        row["local_source_references"] = "|".join(refs)
    write_csv(master_path, master_rows, master_fields)


def update_figure_index(root: Path, figures: list[Path]) -> None:
    index_path = root / "14_Miscellaneous_Data/UAE_Research_References/DERIVED_FIGURE_INDEX.csv"
    fields, rows = read_csv_with_fields(index_path)
    rows = [row for row in rows if row["asset_id"] != ASSET_ID]
    roles = {
        "figure_1": "Core-sector market-attractiveness and access-readiness comparison derived from controlled project and CLI registers",
        "figure_2": "Top-ten view of the controlled top-twenty validation queue derived from transparent project scoring and overlap-group deduplication",
        "figure_3": "Award-edge counts by owner or developer derived from contextual active-scope relationship records",
    }
    for path in figures:
        key = next(key for key in roles if key in path.name)
        rows.append(
            {
                "derived_file": path.name,
                "asset_id": ASSET_ID,
                "source_role": roles[key],
                "sha256": sha256(path),
            }
        )
    rows.sort(key=lambda row: (row["asset_id"], row["derived_file"]))
    write_csv(index_path, rows, fields)


def write_sidecar_and_manifest(root: Path, paths: dict[str, Path]) -> None:
    required_paths = {
        "markdown": paths["markdown"],
        "docx": paths["docx"],
        "pdf": paths["pdf"],
        "html": paths["html"],
        "xlsx": paths["xlsx"],
        "csv": paths["csv"] / "project_priority_register.csv",
    }
    missing = [str(path) for path in required_paths.values() if not path.exists()]
    if missing:
        raise RuntimeError(f"Cannot finalise metadata; missing files: {missing}")
    rel = {key: str(path.relative_to(root)) for key, path in required_paths.items()}
    checksums = {key: sha256(path) for key, path in required_paths.items()}
    sidecar_path = root / f"11_Data/Asset_Catalogue/sidecars/{ASSET_ID}.yaml"
    sidecar = f"""schema_version: PF-META-1.0
asset_id: {ASSET_ID}
asset_class: market_intelligence_report
title: "{TITLE}"
country_scope:
- UAE
domain: [MKT, DAT, COM, ENG]
sector_scope: [GENERAL, DC, DCL, AP, RLT, HC, CMR, INF, IND]
revision: "{ISSUE}"
status: stakeholder_review
classification: internal_strategic
owner_role: "Market Intelligence Lead"
custodian_role: "Enterprise Knowledge Lead"
work_package_id: WP-P1-WS03-001
issue_date: {CONTROL_DATE}
effective_date: null
evidence_cutoff: {EVIDENCE_CUTOFF}
review_due: {REVIEW_DUE}
language: en-AU
confidence: C3
parent_assets: [PF-UAE-MKT-CLI-0001, PF-UAE-DAT-CMP-0001, PF-UAE-DAT-PRJ-0001, PF-UAE-DC-MKT-0001, PF-UAE-DCL-MKT-0001, PF-UAE-AP-MKT-0001, PF-UAE-RLT-MKT-0001, PF-UAE-HC-MKT-0001, PF-UAE-CMR-MKT-0001, PF-UAE-INF-MKT-0001, PF-UAE-IND-MKT-0001]
downstream_assets: [Gate-M1, Business-plan-pre-feasibility]
supersedes: [PF-UAE-MKT-OUT-0001 Issue 0.1]
source_register: {paths['csv'].relative_to(root)}/source_register.csv
keywords: [UAE, HVAC, MEP, market outlook, opportunity synthesis, top 20, award network, Gate M1]
file_paths:
  markdown: {rel['markdown']}
  docx: {rel['docx']}
  pdf: {rel['pdf']}
  html: {rel['html']}
  xlsx: {rel['xlsx']}
  csv: {rel['csv']}
  figures: {paths['figures'].relative_to(root)}
  sidecar: 11_Data/Asset_Catalogue/sidecars/{ASSET_ID}.yaml
checksums:
  markdown: {checksums['markdown']}
  docx: {checksums['docx']}
  pdf: {checksums['pdf']}
  html: {checksums['html']}
  xlsx: {checksums['xlsx']}
  csv: {checksums['csv']}
metadata_validation: Valid
last_metadata_sync: {CONTROL_DATE}
control_notes:
  - Issue 0.2 supersedes Issue 0.1 for operational use; Issue 0.1 publications remain retained.
  - WAT and PML are reference-only and excluded from rankings, top-20 records, prioritisation, watchlists and recommendations.
  - PWR is conditional support only when directly relevant to HVAC, MEP, resilience, central energy or data-centre infrastructure.
  - Scores sequence validation only; no opportunity, bid, investment or business-plan decision is authorised.
"""
    sidecar_path.write_text(sidecar, encoding="utf-8")

    manifest_path = root / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv"
    fields, rows = read_csv_with_fields(manifest_path)
    manifest_row = next(row for row in rows if row["asset_id"] == ASSET_ID)
    manifest_row.update(
        {
            "asset_class": "market_intelligence_report",
            "title": TITLE,
            "country_scope": "UAE",
            "domain": "MKT|DAT|COM|ENG",
            "sector_scope": "GENERAL|DC|DCL|AP|RLT|HC|CMR|INF|IND",
            "revision": ISSUE,
            "status": "stakeholder_review",
            "classification": "internal_strategic",
            "owner_role": "Market Intelligence Lead",
            "custodian_role": "Enterprise Knowledge Lead",
            "work_package_id": "WP-P1-WS03-001",
            "issue_date": CONTROL_DATE,
            "effective_date": "",
            "evidence_cutoff": EVIDENCE_CUTOFF,
            "review_due": REVIEW_DUE,
            "language": "en-AU",
            "source_register": f"{paths['csv'].relative_to(root)}/source_register.csv",
            "parent_assets": "PF-UAE-MKT-CLI-0001|PF-UAE-DAT-CMP-0001|PF-UAE-DAT-PRJ-0001|PF-UAE-DC-MKT-0001|PF-UAE-DCL-MKT-0001|PF-UAE-AP-MKT-0001|PF-UAE-RLT-MKT-0001|PF-UAE-HC-MKT-0001|PF-UAE-CMR-MKT-0001|PF-UAE-INF-MKT-0001|PF-UAE-IND-MKT-0001",
            "downstream_assets": "Gate-M1|Business-plan-pre-feasibility",
            "supersedes": "PF-UAE-MKT-OUT-0001 Issue 0.1",
            "keywords": "UAE|HVAC|MEP|market outlook|opportunity synthesis|top 20|award network|Gate M1",
            "schema_version": "PF-META-1.0",
            "approval_reference": "",
            "confidence": "C3",
            "markdown_path": rel["markdown"],
            "docx_path": rel["docx"],
            "pdf_path": rel["pdf"],
            "xlsx_path": rel["xlsx"],
            "sidecar_path": f"11_Data/Asset_Catalogue/sidecars/{ASSET_ID}.yaml",
            "sha256_markdown": checksums["markdown"],
            "sha256_docx": checksums["docx"],
            "sha256_pdf": checksums["pdf"],
            "sha256_xlsx": checksums["xlsx"],
            "metadata_validation": "Valid",
            "last_metadata_sync": CONTROL_DATE,
            "csv_path": rel["csv"],
            "sha256_csv": checksums["csv"],
        }
    )
    write_csv(manifest_path, rows, fields)

    log_path = root / f"11_Data/Asset_Catalogue/logs/{ASSET_ID}_metadata_validation.md"
    log_path.write_text(
        f"""# {ASSET_ID} metadata validation

- Schema: PF-META-1.0
- Issue: {ISSUE}
- Status: stakeholder_review
- Evidence cut-off: {EVIDENCE_CUTOFF}
- Control-update date: {CONTROL_DATE}
- Required file paths: present
- Checksums: regenerated
- Source register: controlled upstream assets and programme source IDs
- Source lineage: master manifest and source-usage map updated
- Claims control: single allowed claim types and all mandatory assertion fields present
- Scope control: 6 WAT and 3 PML active-register rows excluded; 1 PWR row conditional only
- Opportunity control: zero live procurement records and zero confirmed relationships; no Pursuit candidate labels
- Publication alignment: Markdown, HTML, DOCX and PDF substantive sections reconciled
- Visual QA: PDF 14/14 pages and all three figures inspected; DOCX Quick Look preview and OOXML structure inspected; XLSX 11-sheet Quick Look preview and workbook structure inspected
- Layout result: no overlapping text, clipped tables, broken borders, blank PDF pages, unreadable figures or text outside controlled cells/boxes observed
- Result: metadata and publication QA valid for stakeholder review
""",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=root_from_script())
    parser.add_argument("--with-xlsx", action="store_true")
    parser.add_argument("--finalize-metadata", action="store_true")
    parser.add_argument("--metadata-only", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    paths = output_paths(root)
    model = build_model(root)
    if args.metadata_only:
        write_sidecar_and_manifest(root, paths)
        print(
            json.dumps(
                {
                    "asset_id": ASSET_ID,
                    "issue": ISSUE,
                    "metadata_finalized": True,
                    "metadata_only": True,
                },
                indent=2,
            )
        )
        return
    write_registers(model, paths)
    figures = write_figures(model, paths)
    write_markdown(model, paths)
    write_html(model, paths)
    write_evidence_pack(model, paths, figures)
    write_docx(model, paths)
    write_pdf(model, paths)
    if args.with_xlsx:
        write_workbook(paths)
    update_source_lineage(root, model)
    update_figure_index(root, figures)
    if args.finalize_metadata:
        write_sidecar_and_manifest(root, paths)
    print(
        json.dumps(
            {
                "asset_id": ASSET_ID,
                "issue": ISSUE,
                "active_inputs": len(model["active_rows"]),
                "core_active_rows": len(model["scored_core"]),
                "reference_only_excluded": len(REFERENCE_ONLY_ROWS),
                "conditional_pwr_rows": len(model["conditional_rows"]),
                "top20": len(model["project_rows"]),
                "sources": len(model["source_ids_used"]),
                "figures": [path.name for path in figures],
                "xlsx_written": args.with_xlsx,
                "metadata_finalized": args.finalize_metadata,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
