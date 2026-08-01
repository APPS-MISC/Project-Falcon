#!/usr/bin/env python3
"""Generate PF-GLB-PLN-MOB-0001 Issue 0.2 from controlled repository inputs.

The asset is a governed execution package for the 90-day UAE HVAC/MEP market
validation programme. It reuses the PF-UAE-MKT-OUT-0001 Issue 0.2 evidence
cut-off and introduces no new external research.
"""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import html
import io
import json
import textwrap
from pathlib import Path
from typing import Any, Iterable


ASSET_ID = "PF-GLB-PLN-MOB-0001"
TITLE = "Phase 1 Mobilisation and Intelligence Register Package"
SUBTITLE = "UAE 90-Day HVAC/MEP Market Validation Programme"
ISSUE = "Issue 0.2"
STATUS = "Stakeholder review"
CLASSIFICATION = "Internal Strategic"
CONTROL_DATE = "2026-08-02"
EVIDENCE_CUTOFF = "2026-07-24"
REVIEW_DUE = "2026-10-31"

FOREST = "1F5A44"
GREEN = "2F7A42"
GOLD = "C9A227"
DARK = "242B28"
GREY = "66706B"
LIGHT_GREY = "F2F4F3"
PALE_GREEN = "EAF3EE"
PALE_GOLD = "F7F0D5"
WHITE = "FFFFFF"
FONT = "Aptos"

CLAIM_FIELDS = [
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
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, rows: list[dict[str, Any]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def paths(root: Path) -> dict[str, Path]:
    base = root / "00_Programme_Management/Phase_1_Mobilisation"
    stem = "PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_and_Intelligence_Register_Package_Issue_0.2"
    return {
        "root": root,
        "base": base,
        "source": base / "source" / f"{stem}.md",
        "registers": base / "registers" / "csv",
        "xlsx": base / "registers" / "PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_Intelligence_Registers_Issue_0.2.xlsx",
        "evidence": base / "evidence" / "PF-GLB-PLN-MOB-0001_evidence_pack_Issue_0.2.json",
        "figure": base / "figures" / "PFDERV-PF-GLB-PLN-MOB-0001__figure_1_90_day_validation_sequence.png",
        "html": root / "13_Publications/HTML" / f"{stem}.html",
        "docx": root / "13_Publications/DOCX" / f"{stem}.docx",
        "pdf": root / "13_Publications/PDF" / f"{stem}.pdf",
        "sidecar": root / "11_Data/Asset_Catalogue/sidecars/PF-GLB-PLN-MOB-0001.yaml",
        "metadata_log": root / "11_Data/Asset_Catalogue/logs/PF-GLB-PLN-MOB-0001_metadata_validation.md",
        "out_project_queue": root / "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis/registers/csv/project_priority_register.csv",
        "out_sources": root / "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis/registers/csv/source_register.csv",
        "asset_manifest": root / "11_Data/Asset_Catalogue/manifest/project_falcon_asset_manifest.csv",
        "master_sources": root / "14_Miscellaneous_Data/UAE_Research_References/MASTER_SOURCE_MANIFEST.csv",
        "source_usage": root / "14_Miscellaneous_Data/UAE_Research_References/SOURCE_USAGE_MAP.csv",
        "figure_index": root / "14_Miscellaneous_Data/UAE_Research_References/DERIVED_FIGURE_INDEX.csv",
        "file_manifest": root / "14_Miscellaneous_Data/UAE_Research_References/PACKAGE_FILE_MANIFEST.csv",
        "project_state": root / "PROJECT_STATE.json",
        "roadmap": root / "00_Programme_Management/Programme_Control/ROADMAP.csv",
        "readme": root / "readme.md",
        "changelog": root / "CHANGELOG.md",
        "portal": root / "13_Publications/HTML/Project_Falcon_Stakeholder_Portal.html",
    }


def split_refs(value: str) -> list[str]:
    return [item for item in value.split("|") if item]


def build_model(p: dict[str, Path]) -> dict[str, Any]:
    project_rows = read_csv(p["out_project_queue"])
    out_source_rows = read_csv(p["out_sources"])
    master_rows = read_csv(p["master_sources"])
    master_by_id = {row["source_id"]: row for row in master_rows}

    programme_source_ids = sorted(
        {source_id for row in project_rows for source_id in split_refs(row["programme_source_ids"])}
    )
    local_by_programme = {
        source_id: f"MOB-S{index:03d}" for index, source_id in enumerate(programme_source_ids, start=1)
    }

    owner_by_sector = {
        "DC": "Sector Intelligence / Mission Critical Lead",
        "DCL": "Sector Intelligence / District Energy Lead",
        "AP": "Sector Intelligence / Aviation Lead",
        "RLT": "Sector Intelligence / Rail Lead",
        "HC": "Sector Intelligence / Healthcare Lead",
        "CMR": "Client Development / Built Environment Lead",
        "INF": "Market Intelligence / Infrastructure Lead",
        "IND": "Sector Intelligence / Industrial Lead",
    }

    queue: list[dict[str, str]] = []
    for row in project_rows:
        rank = int(row["rank"])
        window = "Days 0-30" if rank <= 6 else "Days 31-60" if rank <= 14 else "Days 61-90"
        programme_ids = split_refs(row["programme_source_ids"])
        local_refs = [local_by_programme[source_id] for source_id in programme_ids]
        required_output = (
            "Dated buyer, package, procurement, relationship, capability and partner evidence; "
            "unresolved fields remain explicit."
        )
        queue.append(
            {
                "rank": row["rank"],
                "active_project_id": row["active_project_id"],
                "sector_code": row["sector_code"],
                "project_or_signal": row["project_or_signal"],
                "lead_organisation": row["lead_organisation"],
                "stage": row["stage"],
                "target_window": window,
                "accountable_owner": owner_by_sector[row["sector_code"]],
                "market_priority_score": row["market_priority_score"],
                "access_readiness_score": row["access_readiness_score"],
                "current_qualification_status": row["current_qualification_status"],
                "live_procurement_evidence": row["live_procurement_evidence"],
                "confirmed_relationship": row["confirmed_relationship"],
                "next_validation_action": row["next_validation_action"],
                "required_output": required_output,
                "status": "Not started",
                "source_refs": "|".join(local_refs),
                "programme_source_ids": row["programme_source_ids"],
                "upstream_source_refs": row["source_refs"],
                "limitation": row["limitation"],
            }
        )

    workstreams = [
        {
            "workstream_id": "MOB-WS-01",
            "workstream": "Buyer validation",
            "objective": "Identify the accountable buyer and decision role for each validated package.",
            "days_0_30": "Name buyer roles for ranks 1-6.",
            "days_31_60": "Extend to ranks 7-14 and resolve role conflicts.",
            "days_61_90": "Close remaining gaps and confirm dated evidence.",
            "accountable_owner": "Market Intelligence / Client Development Lead",
            "acceptance_evidence": "Named organisation, buyer role, date, source and confidence.",
            "hold_point": "No outreach without accountable human approval.",
        },
        {
            "workstream_id": "MOB-WS-02",
            "workstream": "Package validation",
            "objective": "Decompose public signals into named HVAC/MEP packages and residual scope.",
            "days_0_30": "Map scope, stage and owner for ranks 1-6.",
            "days_31_60": "Map ranks 7-14 and key interfaces.",
            "days_61_90": "Close or formally retain unknown package fields.",
            "accountable_owner": "Sector Intelligence Leads",
            "acceptance_evidence": "Package name, scope, stage, owner, interfaces and residual-scope status.",
            "hold_point": "Programme value is never treated as accessible scope or revenue.",
        },
        {
            "workstream_id": "MOB-WS-03",
            "workstream": "Procurement validation",
            "objective": "Confirm current procurement route, prequalification path and timing.",
            "days_0_30": "Validate portals and qualification routes for ranks 1-6.",
            "days_31_60": "Extend to ranks 7-14; record invitation constraints.",
            "days_61_90": "Confirm live events or retain Validate/Watch status.",
            "accountable_owner": "Commercial / Procurement Intelligence Lead",
            "acceptance_evidence": "Dated procurement evidence, portal or buyer confirmation and next trigger.",
            "hold_point": "No Pursuit candidate label without live procurement or a confirmed relationship.",
        },
        {
            "workstream_id": "MOB-WS-04",
            "workstream": "Relationship validation",
            "objective": "Confirm Climatech access and contextual project-team relationships without inference.",
            "days_0_30": "Verify existing internal relationship claims and owners.",
            "days_31_60": "Map consultants, PMCs, main contractors and MEP routes.",
            "days_61_90": "Record confirmed access or explicit absence of evidence.",
            "accountable_owner": "Client Development / Relationship Intelligence Lead",
            "acceptance_evidence": "Contextual relationship record with parties, role, project, date, source and owner.",
            "hold_point": "Historical awards do not establish current access or repeat-award probability.",
        },
        {
            "workstream_id": "MOB-WS-05",
            "workstream": "Capability validation",
            "objective": "Evidence accountable people, references, registration, insurance and specialist competence.",
            "days_0_30": "Set role and evidence requirements by sector.",
            "days_31_60": "Verify credentials and gaps for priority packages.",
            "days_61_90": "Close, condition or hold each capability claim.",
            "accountable_owner": "Engineering Capability Lead",
            "acceptance_evidence": "Named role, evidence, eligibility, liability boundary and reviewer.",
            "hold_point": "No credential commitment or accountable specialist role without evidence and approval.",
        },
        {
            "workstream_id": "MOB-WS-06",
            "workstream": "Partner validation",
            "objective": "Select local and specialist partner options against explicit gaps and boundaries.",
            "days_0_30": "Define partner needs and diligence criteria.",
            "days_31_60": "Build package-specific options and conflict checks.",
            "days_61_90": "Complete shortlist and recommended boundaries.",
            "accountable_owner": "Programme Director / Engineering Capability Lead",
            "acceptance_evidence": "Diligence record, role boundary, commercial route, conflicts and approval owner.",
            "hold_point": "No exclusivity, external representation or partner commitment without approval.",
        },
        {
            "workstream_id": "MOB-WS-07",
            "workstream": "M1 assurance",
            "objective": "Reconcile evidence, gaps, commercial assumptions and human decision readiness.",
            "days_0_30": "Baseline registers, owners and unresolved conflicts.",
            "days_31_60": "Run midpoint assurance and corrective actions.",
            "days_61_90": "Prepare readiness recommendation and decision record inputs.",
            "accountable_owner": "Programme Director / Programme Governance",
            "acceptance_evidence": "Validated registers, exception log, readiness checklist and decision pack inputs.",
            "hold_point": "Only the accountable human Gate M1 authority may release Phase 2.",
        },
    ]

    evidence_requirements = [
        ("MOB-EVR-001", "Buyer identity", "Named buyer organisation and accountable decision role", "Authoritative public evidence or dated buyer confirmation", "Buyer validation", "Critical", "Open"),
        ("MOB-EVR-002", "Package identity", "Named package, project boundary, stage and package owner", "Procurement record, owner publication or dated confirmation", "Package validation", "Critical", "Open"),
        ("MOB-EVR-003", "Residual HVAC/MEP scope", "Explicit open, awarded, unknown or not applicable status", "Package documents or dated accountable confirmation", "Package validation", "Critical", "Open"),
        ("MOB-EVR-004", "Procurement route", "Portal, framework, invitation or direct route with current status", "Official portal, policy or dated buyer evidence", "Procurement validation", "Critical", "Open"),
        ("MOB-EVR-005", "Procurement timing", "Current event or bounded validation window", "Dated official notice or buyer evidence", "Procurement validation", "Critical", "Open"),
        ("MOB-EVR-006", "Project team", "Consultant, PMC, main contractor and MEP role where disclosed", "Project-specific source with role and date", "Relationship validation", "Major", "Open"),
        ("MOB-EVR-007", "Climatech relationship", "Named internal owner and externally confirmed relationship context", "Controlled internal evidence plus date and scope", "Relationship validation", "Critical", "Open"),
        ("MOB-EVR-008", "Relevant references", "Sector- and service-relevant projects with accountable verifier", "Controlled credential records", "Capability validation", "Critical", "Open"),
        ("MOB-EVR-009", "Professional eligibility", "Required corporate and individual eligibility for proposed role", "Current authority requirements and verified credentials", "Capability validation", "Critical", "Open"),
        ("MOB-EVR-010", "Specialist competence", "Named accountable expertise for mission-critical, healthcare, aviation or rail scope", "CV, project record, competence review and approval", "Capability validation", "Critical", "Open"),
        ("MOB-EVR-011", "Insurance and liability", "Insurance availability and proposed liability boundary", "Broker/insurer evidence and reviewed commercial position", "M1 assurance", "Critical", "Open"),
        ("MOB-EVR-012", "Partner diligence", "Legal identity, capability, conflicts, role and commercial boundary", "Dated diligence pack and accountable review", "Partner validation", "Critical", "Open"),
        ("MOB-EVR-013", "Fee and payment basis", "Real package fee/payment evidence or explicitly bounded assumption", "Dated package data, quote or controlled assumption", "M1 assurance", "Major", "Open"),
        ("MOB-EVR-014", "Working-capital exposure", "Payment timing, mobilisation and liability assumptions for chosen route", "Controlled commercial analysis using validated package terms", "M1 assurance", "Major", "Open"),
    ]
    evidence_rows = [
        {
            "requirement_id": row[0],
            "evidence_domain": row[1],
            "minimum_acceptance": row[2],
            "acceptable_evidence": row[3],
            "workstream": row[4],
            "criticality": row[5],
            "current_status": row[6],
            "accountable_owner": next(
                ws["accountable_owner"] for ws in workstreams if ws["workstream"] == row[4]
            ),
            "limitation": "Unverified or incomplete evidence remains an explicit gap and cannot be inferred.",
        }
        for row in evidence_requirements
    ]

    gate_rows = [
        ("MOB-M1-001", "Portfolio scope", "Core-active sector scope accepted; PWR conditional; WAT/PML reference-only", "Mandatory", "Open", "Programme Sponsor", "Scope decision record"),
        ("MOB-M1-002", "Project queue", "Every top-20 row has a current status, owner, evidence and next action", "Mandatory", "Open", "Market Intelligence Lead", "Validated project queue"),
        ("MOB-M1-003", "Buyer coverage", "Named buyer role or explicit unresolved gap for every decision candidate", "Mandatory", "Open", "Client Development Lead", "Buyer register"),
        ("MOB-M1-004", "Package coverage", "Named package and residual HVAC/MEP scope evidenced for any candidate considered beyond Validate", "Mandatory", "Open", "Sector Intelligence Leads", "Package register"),
        ("MOB-M1-005", "Procurement evidence", "Live procurement evidence or confirmed relationship before Pursuit candidate", "Mandatory", "Open", "Commercial / Procurement Intelligence Lead", "Procurement register"),
        ("MOB-M1-006", "Relationship evidence", "Climatech relationship claims have named owner, context, date and confirmation", "Mandatory", "Open", "Relationship Intelligence Lead", "Relationship register"),
        ("MOB-M1-007", "Capability evidence", "Named people, references, eligibility and specialist gaps reviewed", "Mandatory", "Open", "Engineering Capability Lead", "Capability matrix"),
        ("MOB-M1-008", "Partner boundaries", "Partner options have diligence, role, conflict and commercial boundaries", "Mandatory", "Open", "Programme Director", "Partner diligence register"),
        ("MOB-M1-009", "Commercial basis", "Fee, payment, liability and working-capital assumptions use real package evidence or labelled assumptions", "Mandatory", "Open", "Commercial Lead", "Commercial validation record"),
        ("MOB-M1-010", "Risk and conflict closure", "Critical contradictions closed; residual risks assigned and accepted", "Mandatory", "Open", "Programme Governance", "Exception and risk log"),
        ("MOB-M1-011", "Publication and lineage", "Registers, source lineage, metadata and publications validate", "Mandatory", "Open", "Document Control", "Repository validation record"),
        ("MOB-M1-012", "Human decision", "Accountable Gate M1 authority signs proceed, condition, hold or stop decision", "Mandatory", "Open", "Programme Sponsor", "Signed Gate M1 decision record"),
    ]
    gate_m1 = [
        {
            "criterion_id": row[0],
            "criterion": row[1],
            "acceptance_threshold": row[2],
            "mandatory": row[3],
            "current_status": row[4],
            "accountable_owner": row[5],
            "acceptance_evidence": row[6],
            "decision_effect": "Remain HOLD where mandatory evidence is not accepted.",
        }
        for row in gate_rows
    ]

    cadence_focus = [
        "Baseline owners, T0 and evidence conflicts",
        "Buyer and package sprint for ranks 1-3",
        "Buyer and package sprint for ranks 4-6",
        "Day-30 control review and exception reset",
        "Procurement and relationship mapping for ranks 7-10",
        "Project-team mapping for ranks 11-14",
        "Capability requirements and credential evidence",
        "Midpoint assurance and corrective actions",
        "Partner needs, diligence and conflict checks",
        "Commercial evidence and liability boundaries",
        "Close ranks 15-20 and residual gaps",
        "Gate M1 readiness rehearsal and independent challenge",
        "Day-90 closure recommendation to accountable authority",
    ]
    cadence = [
        {
            "review_id": f"MOB-REV-{week:02d}",
            "relative_week": f"Week {week}",
            "focus": focus,
            "required_attendees": "Programme Director; relevant workstream owners; Document Control",
            "mandatory_inputs": "Updated registers, source evidence, decisions, gaps and risks",
            "controlled_output": "Dated review note, accepted changes, owners and next actions",
            "escalation_rule": "Escalate contradictions, missing critical evidence or scope change before action.",
        }
        for week, focus in enumerate(cadence_focus, start=1)
    ]

    risks = [
        ("MOB-RSK-001", "Public signal mistaken for accessible opportunity", "High", "Keep qualification at Validate/Watch until hard gates are evidenced.", "Market Intelligence Lead"),
        ("MOB-RSK-002", "Outreach occurs without approval", "High", "Use explicit human approval checkpoint before any external contact.", "Programme Director"),
        ("MOB-RSK-003", "Buyer or package role inferred", "High", "Require project-specific source or dated accountable confirmation.", "Client Development Lead"),
        ("MOB-RSK-004", "Historical award treated as current relationship", "High", "Retain project, role, date and source qualifiers; prohibit continuity inference.", "Relationship Intelligence Lead"),
        ("MOB-RSK-005", "Capability claim exceeds evidence", "High", "Name accountable people, eligibility, references and liability boundary.", "Engineering Capability Lead"),
        ("MOB-RSK-006", "Partner commitment precedes diligence", "High", "No exclusivity or representation before legal, capability and conflict review.", "Programme Director"),
        ("MOB-RSK-007", "WAT/PML re-enter active scope", "Medium", "Apply the binding scope filter at each weekly review.", "Programme Governance"),
        ("MOB-RSK-008", "Turnkey scope reactivated by implication", "High", "Keep consultancy-led model active and turnkey on HOLD.", "Programme Sponsor"),
        ("MOB-RSK-009", "Stale evidence drives M1", "High", "Revalidate time-sensitive procurement and relationship evidence at point of action.", "Document Control"),
        ("MOB-RSK-010", "Schedule completion mistaken for evidence readiness", "High", "M1 is evidence-gated, not time-gated; unresolved mandatory criteria remain HOLD.", "Programme Governance"),
    ]
    risk_rows = [
        {
            "risk_id": row[0],
            "risk": row[1],
            "inherent_rating": row[2],
            "control": row[3],
            "accountable_owner": row[4],
            "residual_status": "Open",
            "review_trigger": "Weekly review; immediate on contradiction or proposed external action.",
        }
        for row in risks
    ]

    decisions = [
        ("MOB-DEC-001", "Activate programme T0 and confirm owners", "Programme Sponsor / Programme Director", "Before Day 0", "Pending", "No execution baseline without approval."),
        ("MOB-DEC-002", "Approve any external outreach", "Programme Director", "Before each outreach", "Pending", "No agent or analyst may contact external parties autonomously."),
        ("MOB-DEC-003", "Accept any Climatech relationship as confirmed", "Client Development Lead", "Before status change", "Pending", "Named internal owner and dated evidence required."),
        ("MOB-DEC-004", "Accept any record as Pursuit candidate", "Programme Director", "Before qualification change", "Pending", "Live procurement or confirmed relationship required; other gates still apply."),
        ("MOB-DEC-005", "Approve use of credentials or specialist role", "Engineering Capability Lead", "Before representation", "Pending", "Evidence, consent, eligibility and liability boundary required."),
        ("MOB-DEC-006", "Approve partner engagement or exclusivity", "Programme Sponsor / Programme Director", "Before commitment", "Pending", "Diligence, conflict and commercial boundaries required."),
        ("MOB-DEC-007", "Accept Gate M1 readiness recommendation", "Programme Sponsor", "Day 90 or later", "Pending", "Mandatory criteria and residual risk must be explicit."),
        ("MOB-DEC-008", "Release business-plan feasibility", "Programme Sponsor", "Only after M1", "HOLD", "Requires signed Gate M1 decision; turnkey remains separately controlled."),
    ]
    decision_rows = [
        {
            "decision_id": row[0],
            "decision": row[1],
            "decision_authority": row[2],
            "required_timing": row[3],
            "current_status": row[4],
            "minimum_basis": row[5],
        }
        for row in decisions
    ]

    claims = [
        {
            "claim_id": "MOB-CLM-001",
            "claim": "PF-UAE-MKT-OUT-0001 Issue 0.2 establishes a controlled top-20 validation queue and does not qualify any opportunity.",
            "claim_type": "sourced_fact",
            "source_refs": "MOB-A001|MOB-A002",
            "transformation_logic": "Direct controlled-asset statement and retained queue fields.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Current controlled Issue 0.2 publication and register.",
            "limitation": "The queue is a validation sequence, not a bid list or revenue forecast.",
            "review_status": "validated",
            "accountable_owner": "Market Intelligence Lead",
        },
        {
            "claim_id": "MOB-CLM-002",
            "claim": "Zero top-20 records currently have live procurement evidence and zero have a confirmed Climatech relationship.",
            "claim_type": "transformation",
            "source_refs": "MOB-A002",
            "transformation_logic": "Count the two hard-gate fields across all 20 controlled project-queue rows.",
            "as_of_date": EVIDENCE_CUTOFF,
            "confidence": "C4",
            "confidence_basis": "Complete controlled 20-row input and deterministic count.",
            "limitation": "Status may change only after dated validation evidence is recorded.",
            "review_status": "validated",
            "accountable_owner": "Market Intelligence / Data Lead",
        },
        {
            "claim_id": "MOB-CLM-003",
            "claim": "The active decision scope comprises DC, DCL, AP, RLT, HC, CMR, INF and IND; PWR is conditional and WAT/PML are reference-only.",
            "claim_type": "decision",
            "source_refs": "MOB-A004|MOB-A005",
            "transformation_logic": "Apply the binding programme scope decision without reopening excluded research.",
            "as_of_date": "2026-07-27",
            "confidence": "C4",
            "confidence_basis": "Canonical programme state and agent operating controls agree.",
            "limitation": "A directly requested HVAC cold-chain case remains classed under IND or CMR, not PML.",
            "review_status": "validated",
            "accountable_owner": "Programme Director",
        },
        {
            "claim_id": "MOB-CLM-004",
            "claim": "The 90-day programme should validate buyer, package, procurement, relationship, capability and partner evidence before Gate M1.",
            "claim_type": "recommendation",
            "source_refs": "MOB-A001|MOB-A003|MOB-A004",
            "transformation_logic": "Convert the controlled OUT actions and open readiness gaps into sequenced workstreams.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Direct alignment with the roadmap and current programme state.",
            "limitation": "T0, owners and external actions require accountable human approval.",
            "review_status": "stakeholder_review",
            "accountable_owner": "Programme Director",
        },
        {
            "claim_id": "MOB-CLM-005",
            "claim": "A record must remain Validate or Watch unless live procurement evidence or a confirmed relationship is evidenced.",
            "claim_type": "decision",
            "source_refs": "MOB-A001|MOB-A005",
            "transformation_logic": "Apply the controlled opportunity-qualification hard gate.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Binding repository control and current OUT qualification logic.",
            "limitation": "Passing this gate does not override capability, commercial, partner or human approval gates.",
            "review_status": "validated",
            "accountable_owner": "Programme Director",
        },
        {
            "claim_id": "MOB-CLM-006",
            "claim": "Gate M1 is evidence-gated and requires an accountable human decision; elapsed time alone cannot close it.",
            "claim_type": "decision",
            "source_refs": "MOB-A004|MOB-A005|MOB-A010",
            "transformation_logic": "Apply programme lifecycle, PWBS gate and AI-accountability controls.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Aligned governance and programme controls.",
            "limitation": "This package supplies decision inputs but cannot approve the gate.",
            "review_status": "validated",
            "accountable_owner": "Programme Sponsor",
        },
        {
            "claim_id": "MOB-CLM-007",
            "claim": "Business-plan feasibility and turnkey delivery remain on HOLD pending Gate M1 and any separate delivery-model authority.",
            "claim_type": "decision",
            "source_refs": "MOB-A004|MOB-A005",
            "transformation_logic": "Carry forward current binding launch-model and gate decisions.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "Canonical programme state and repository operating controls.",
            "limitation": "Gate M1 may release only the explicitly approved next scope.",
            "review_status": "validated",
            "accountable_owner": "Programme Sponsor",
        },
        {
            "claim_id": "MOB-CLM-008",
            "claim": "The programme reuses the 2026-07-24 evidence cut-off and introduces no new external research.",
            "claim_type": "sourced_fact",
            "source_refs": "MOB-A001|MOB-A002",
            "transformation_logic": "Retain the parent asset cut-off and project-source lineage unchanged.",
            "as_of_date": CONTROL_DATE,
            "confidence": "C4",
            "confidence_basis": "All project and programme-source references are inherited from controlled registers.",
            "limitation": "Time-sensitive claims require point-of-action revalidation during execution.",
            "review_status": "validated",
            "accountable_owner": "Document Control",
        },
    ]

    asset_sources = [
        ("MOB-A001", "PF-UAE-MKT-OUT-0001", "UAE Market Outlook and Opportunity Synthesis Issue 0.2", "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis/source/PF-UAE-MKT-OUT-0001.md", "Decision scope, hard gates, top-20 queue and 90-day actions."),
        ("MOB-A002", "PF-UAE-MKT-OUT-0001", "Controlled project priority register", "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis/registers/csv/project_priority_register.csv", "Row-level top-20 validation queue and source lineage."),
        ("MOB-A003", "PF-UAE-MKT-OUT-0001", "Controlled action register", "03_UAE/01_Country_Intelligence/Market_Outlook_and_Opportunity_Synthesis/registers/csv/action_register.csv", "Approved action themes and human decision gates."),
        ("MOB-A004", "PROJECT_STATE.json", "Project Falcon programme state", "PROJECT_STATE.json", "Binding programme status, scope, gaps and next activity."),
        ("MOB-A005", "AGENTS.md", "Project Falcon agent operating instructions", "AGENTS.md", "Binding sector, qualification, AI and release controls."),
        ("MOB-A006", "PF-GLB-GOV-MDR-0001", "Master Document Register and Programme Governance Manual", "01_Governance/MDR/source/PF-GLB-GOV-MDR-0001.md", "Identity, lifecycle, accountability and gate governance."),
        ("MOB-A007", "PF-GLB-EA-EOM-0001", "Enterprise Ontology Manual", "02_Enterprise_Architecture/EOM/source/PF-GLB-EA-EOM-0001.md", "Contextual identity, relationship and evidence semantics."),
        ("MOB-A008", "PF-GLB-EA-EKAM-0001", "Enterprise Knowledge Architecture Manual", "02_Enterprise_Architecture/EKAM/source/PF-GLB-EA-EKAM-0001.md", "Knowledge lifecycle, validation and release quality."),
        ("MOB-A009", "PF-GLB-EA-EDSM-0001", "Enterprise Data Schema Manual", "02_Enterprise_Architecture/EDSM/source/PF-GLB-EA-EDSM-0001.md", "Structured registers, metadata and mandatory field controls."),
        ("MOB-A010", "PF-GLB-EA-PWBS-0001", "Programme Work Breakdown Structure", "02_Enterprise_Architecture/PWBS/source/PF-GLB-EA-PWBS-0001.md", "Phase, gate, dependency and accountability controls."),
    ]
    source_register: list[dict[str, str]] = [
        {
            "local_source_id": item[0],
            "reference_id": item[1],
            "reference_type": "controlled_asset",
            "title": item[2],
            "publisher_or_owner": "Project Falcon",
            "reference_date": CONTROL_DATE,
            "source_tier": "Repository",
            "canonical_path_or_url": item[3],
            "controlled_use": item[4],
            "review_trigger": "Upstream controlled issue, programme decision or material evidence change.",
            "confidence": "C4",
        }
        for item in asset_sources
    ]

    out_source_by_programme = {
        row["reference_id"]: row for row in out_source_rows if row["reference_type"] == "programme_source"
    }
    for source_id in programme_source_ids:
        source = master_by_id[source_id]
        inherited = out_source_by_programme.get(source_id, {})
        source_register.append(
            {
                "local_source_id": local_by_programme[source_id],
                "reference_id": source_id,
                "reference_type": "programme_source",
                "title": source["title"],
                "publisher_or_owner": source["publisher"],
                "reference_date": source["publication_date"],
                "source_tier": source["source_tier"],
                "canonical_path_or_url": source["canonical_url"],
                "controlled_use": "Supports the inherited top-20 project signal and validation action only.",
                "review_trigger": source["review_trigger"],
                "confidence": inherited.get("confidence") or source.get("confidence") or "C3",
            }
        )

    return {
        "project_queue": queue,
        "workstreams": workstreams,
        "evidence_requirements": evidence_rows,
        "gate_m1": gate_m1,
        "cadence": cadence,
        "risks": risk_rows,
        "decisions": decision_rows,
        "claims": claims,
        "sources": source_register,
        "local_by_programme": local_by_programme,
        "programme_source_ids": programme_source_ids,
    }


def generate_figure(model: dict[str, Any], path: Path) -> None:
    from PIL import Image, ImageDraw, ImageFont

    width, height = 1800, 1020
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)

    font_paths = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    bold_paths = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]

    def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
        for candidate in bold_paths if bold else font_paths:
            if Path(candidate).exists():
                return ImageFont.truetype(candidate, size)
        return ImageFont.load_default()

    draw.text((80, 55), "UAE 90-day market validation sequence", fill=f"#{FOREST}", font=font(46, True))
    draw.text(
        (80, 120),
        "Relative schedule from approved T0. Evidence gates - not elapsed time - control completion.",
        fill=f"#{GREY}",
        font=font(24),
    )

    left, top = 470, 230
    timeline_width = 1220
    row_height = 88
    phases = [(0, 30, "Days 0-30"), (30, 60, "Days 31-60"), (60, 90, "Days 61-90")]
    for start, end, label in phases:
        x0 = left + int(timeline_width * start / 90)
        x1 = left + int(timeline_width * end / 90)
        fill = f"#{PALE_GREEN}" if start != 30 else f"#{PALE_GOLD}"
        draw.rectangle((x0, top - 54, x1, top + row_height * 7), fill=fill)
        label_box = draw.textbbox((0, 0), label, font=font(22, True))
        label_width = label_box[2] - label_box[0]
        draw.text(((x0 + x1 - label_width) / 2, top - 42), label, fill=f"#{DARK}", font=font(22, True))

    for day in (0, 30, 60, 90):
        x = left + int(timeline_width * day / 90)
        draw.line((x, top - 58, x, top + row_height * 7), fill="#B9C4BF", width=2)

    bars = [
        (0, 90),
        (0, 90),
        (0, 90),
        (0, 90),
        (0, 90),
        (0, 90),
        (0, 90),
    ]
    colours = [FOREST, GREEN, GOLD, FOREST, GREEN, GOLD, DARK]
    for index, (workstream, span, colour) in enumerate(zip(model["workstreams"], bars, colours)):
        y = top + index * row_height
        label = workstream["workstream"]
        draw.text((80, y + 20), f"{index + 1:02d}", fill=f"#{GOLD}", font=font(22, True))
        draw.text((135, y + 17), label, fill=f"#{DARK}", font=font(24, True))
        x0 = left + int(timeline_width * span[0] / 90) + 12
        x1 = left + int(timeline_width * span[1] / 90) - 12
        draw.rounded_rectangle((x0, y + 18, x1, y + 58), radius=14, fill=f"#{colour}")
        for day in (30, 60):
            x = left + int(timeline_width * day / 90)
            draw.ellipse((x - 8, y + 30, x + 8, y + 46), fill="white", outline=f"#{colour}", width=3)

    draw.rounded_rectangle((80, 880, 1690, 965), radius=16, fill=f"#{PALE_GOLD}")
    draw.text((110, 900), "Hard gate", fill=f"#{GOLD}", font=font(22, True))
    draw.text(
        (265, 900),
        "No pursuit, outreach, credential commitment, partner commitment, bid or business-plan release without accountable human approval.",
        fill=f"#{DARK}",
        font=font(22, True),
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)


def md_table(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    safe_rows = [[str(value).replace("|", "\\|").replace("\n", " ") for value in row] for row in rows]
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    lines.extend("| " + " | ".join(row) + " |" for row in safe_rows)
    return "\n".join(lines)


def write_markdown(model: dict[str, Any], p: dict[str, Path]) -> None:
    source_table = md_table(
        ["Local ID", "Reference", "Title", "Controlled use"],
        ([row["local_source_id"], row["reference_id"], row["title"], row["controlled_use"]] for row in model["sources"]),
    )
    project_table = md_table(
        ["Rank", "Sector", "Project / signal", "Window", "Status", "Next action", "Source IDs"],
        (
            [row["rank"], row["sector_code"], row["project_or_signal"], row["target_window"], row["status"], row["next_validation_action"], row["source_refs"]]
            for row in model["project_queue"]
        ),
    )
    workstream_table = md_table(
        ["ID", "Workstream", "Objective", "Owner", "Acceptance evidence", "Hold point"],
        (
            [row["workstream_id"], row["workstream"], row["objective"], row["accountable_owner"], row["acceptance_evidence"], row["hold_point"]]
            for row in model["workstreams"]
        ),
    )
    evidence_table = md_table(
        ["ID", "Domain", "Minimum acceptance", "Criticality", "Status", "Owner"],
        (
            [row["requirement_id"], row["evidence_domain"], row["minimum_acceptance"], row["criticality"], row["current_status"], row["accountable_owner"]]
            for row in model["evidence_requirements"]
        ),
    )
    gate_table = md_table(
        ["ID", "Criterion", "Acceptance threshold", "Status", "Owner", "Evidence"],
        (
            [row["criterion_id"], row["criterion"], row["acceptance_threshold"], row["current_status"], row["accountable_owner"], row["acceptance_evidence"]]
            for row in model["gate_m1"]
        ),
    )
    risk_table = md_table(
        ["ID", "Risk", "Rating", "Control", "Owner"],
        ([row["risk_id"], row["risk"], row["inherent_rating"], row["control"], row["accountable_owner"]] for row in model["risks"]),
    )
    claim_table = md_table(
        ["ID", "Claim", "Type", "Sources", "Confidence", "Limitation", "Owner"],
        (
            [row["claim_id"], row["claim"], row["claim_type"], row["source_refs"], row["confidence"], row["limitation"], row["accountable_owner"]]
            for row in model["claims"]
        ),
    )
    cadence_table = md_table(
        ["Review", "Week", "Focus", "Output", "Escalation"],
        ([row["review_id"], row["relative_week"], row["focus"], row["controlled_output"], row["escalation_rule"]] for row in model["cadence"]),
    )

    text = f"""---
asset_id: {ASSET_ID}
asset_class: implementation_pack
title: {TITLE}
country_scope:
- UAE
domain:
- PLN
- MKT
- DAT
- COM
- ENG
sector_scope:
- GENERAL
- DC
- DCL
- AP
- RLT
- HC
- CMR
- INF
- IND
revision: {ISSUE}
status: stakeholder_review
classification: internal_strategic
owner_role: Project Falcon Programme Director
custodian_role: Programme Management / Document Control
work_package_id: null
issue_date: '{CONTROL_DATE}'
effective_date: null
evidence_cutoff: '{EVIDENCE_CUTOFF}'
review_due: '{REVIEW_DUE}'
language: en-AU
source_register: 00_Programme_Management/Phase_1_Mobilisation/registers/csv/source_register.csv
parent_assets:
- PF-GLB-GOV-MDR-0001
- PF-GLB-EA-EOM-0001
- PF-GLB-EA-EKAM-0001
- PF-GLB-EA-EDSM-0001
- PF-GLB-EA-PWBS-0001
- PF-GLB-GOV-MDR-0002
- PF-UAE-MKT-OUT-0001
downstream_assets:
- Gate-M1
- Business-plan-pre-feasibility
supersedes:
- PF-GLB-PLN-MOB-0001 Issue 0.1
keywords:
- Phase 1
- UAE
- 90-day validation
- HVAC
- MEP
- Gate M1
schema_version: PF-META-1.0
approval_reference: F0 authorised Phase 1; Issue 0.2 activation pending accountable human approval
confidence: C3
---

# PROJECT FALCON

## {ASSET_ID} - {TITLE}

### {SUBTITLE}

**Issue:** {ISSUE}
**Status:** {STATUS}
**Phase:** P1 - Country and Sector Evidence
**Exit Gate:** M1 - Market Evidence Ready
**Issue Date:** {CONTROL_DATE}
**Evidence Cut-off:** {EVIDENCE_CUTOFF}
**Classification:** {CLASSIFICATION}

## Executive decision

Proceed to stakeholder review of one controlled 90-day UAE HVAC/MEP validation programme. The programme converts the existing top-20 queue into evidence-closure work; it does not activate outreach, qualify an opportunity, approve a bid, release business-plan feasibility or change the consultancy-led launch decision.

### Hard-gate position

- Zero top-20 records have live procurement evidence.
- Zero top-20 records have a confirmed Climatech relationship.
- No record may be labelled **Pursuit candidate** unless live procurement evidence or a confirmed relationship is evidenced; all other gates remain applicable.
- Gate M1 is evidence-gated and requires an accountable human decision.

## 1. Purpose, scope and evidence cut-off

This issue supersedes Issue 0.1 for operational mobilisation control. It narrows Phase 1 execution to the active UAE decision pathway and establishes relative-day controls for buyer, package, procurement, relationship, capability and partner validation before Gate M1.

The evidence cut-off remains {EVIDENCE_CUTOFF}. No new external research is introduced. Time-sensitive claims must be revalidated at point of action during authorised execution.

### Binding sector scope

- Core active: DC, DCL, AP, RLT, HC, CMR, INF and IND.
- Conditional support: PWR only where directly relevant to HVAC, MEP, resilience, central energy or data-centre infrastructure.
- Reference-only: WAT and PML. Preserve controlled history; no refresh, ranking, prioritisation, watchlist or autonomous research.
- Consultancy-led delivery remains active; turnkey delivery remains on HOLD.

## 2. Operating decision and success standard

The programme succeeds only when decision-critical evidence is accepted or the residual gap is explicitly retained with an owner and decision effect. Completion of 90 calendar days does not itself establish readiness.

![Figure 1 - UAE 90-day validation sequence](../figures/{p['figure'].name})

## 3. Controlled workstreams

{workstream_table}

## 4. Top-20 project validation queue

The queue preserves separate market-priority and access-readiness scores from PF-UAE-MKT-OUT-0001 Issue 0.2. It is a validation sequence, not a bid list or revenue forecast.

{project_table}

## 5. Evidence requirements

{evidence_table}

## 6. Procurement, access and qualification rules

1. Use project-specific evidence for buyer, package and procurement status.
2. Do not infer an open scope from a public project announcement or historical award.
3. Retain **Validate** or **Watch** until the hard gate is evidenced.
4. Require accountable human approval before outreach, prequalification response, credential use, partner engagement or external representation.
5. Revalidate volatile procurement and relationship evidence at the point of action.

## 7. Capability and partner boundaries

- Capability claims require named people, relevant references, eligibility, specialist competence, insurance and a clear liability boundary.
- Partner options require identity, capability, conflicts, role boundary, commercial route, diligence status and an approval owner.
- No exclusivity, credential commitment or representation is authorised by this package.
- Any capability or partner gap that affects safety, statutory responsibility or contractual liability remains a blocking condition.

## 8. Gate M1 readiness criteria

{gate_table}

## 9. Governance, review cadence and accountability

The programme operates from an approved **T0**. Issue publication does not itself activate T0. Weekly reviews reconcile evidence, decisions, gaps, conflicts and risks. EOM contextual relationship rules, EKAM knowledge-quality controls, EDSM schemas and PWBS gate/accountability controls apply throughout.

{cadence_table}

## 10. Risks and controls

{risk_table}

## 11. Claims control

{claim_table}

The machine-readable claims register retains transformation logic, dates, confidence bases, review status and accountable owners.

## 12. Controlled sources

{source_table}

The source register and programme source-usage map are authoritative for URLs, review triggers and local-to-programme source lineage.

## 13. Point-of-action validation actions

1. Obtain accountable human approval for T0 and nominate all workstream owners.
2. Validate ranks 1-6 in Days 0-30 and record buyer, package, procurement and relationship evidence.
3. Extend project-team, capability and procurement validation to ranks 7-14 in Days 31-60.
4. Close ranks 15-20, capability gaps, partner diligence and commercial boundaries in Days 61-90.
5. Reconcile contradictions and residual gaps; do not force a positive conclusion.
6. Prepare Gate M1 inputs and submit them to the accountable human authority.

## Non-authorisation statement

This package is issued for stakeholder review. It does not activate external outreach; qualify any opportunity; authorise a prequalification response, bid, credential commitment, partner commitment, legal establishment, capital commitment, business-plan feasibility or turnkey delivery; or approve Gate M1. Those decisions remain with the named accountable human authorities.
"""
    p["source"].parent.mkdir(parents=True, exist_ok=True)
    p["source"].write_text(text, encoding="utf-8")


def html_table(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    body = []
    for row in rows:
        body.append("<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in row) + "</tr>")
    head = "<tr>" + "".join(f"<th>{html.escape(header)}</th>" for header in headers) + "</tr>"
    return f"<div class='table-wrap'><table><thead>{head}</thead><tbody>{''.join(body)}</tbody></table></div>"


def write_html(model: dict[str, Any], p: dict[str, Path]) -> None:
    image_data = base64.b64encode(p["figure"].read_bytes()).decode("ascii")
    workstreams = html_table(
        ["ID", "Workstream", "Objective", "Owner", "Acceptance", "Hold point"],
        ([row["workstream_id"], row["workstream"], row["objective"], row["accountable_owner"], row["acceptance_evidence"], row["hold_point"]] for row in model["workstreams"]),
    )
    projects = html_table(
        ["Rank", "Sector", "Project / signal", "Window", "Status", "Next action", "Sources"],
        ([row["rank"], row["sector_code"], row["project_or_signal"], row["target_window"], row["status"], row["next_validation_action"], row["source_refs"]] for row in model["project_queue"]),
    )
    evidence = html_table(
        ["ID", "Domain", "Minimum acceptance", "Criticality", "Status", "Owner"],
        ([row["requirement_id"], row["evidence_domain"], row["minimum_acceptance"], row["criticality"], row["current_status"], row["accountable_owner"]] for row in model["evidence_requirements"]),
    )
    gates = html_table(
        ["ID", "Criterion", "Acceptance threshold", "Status", "Owner"],
        ([row["criterion_id"], row["criterion"], row["acceptance_threshold"], row["current_status"], row["accountable_owner"]] for row in model["gate_m1"]),
    )
    cadence = html_table(
        ["Week", "Focus", "Output", "Escalation"],
        ([row["relative_week"], row["focus"], row["controlled_output"], row["escalation_rule"]] for row in model["cadence"]),
    )
    risks = html_table(
        ["ID", "Risk", "Rating", "Control", "Owner"],
        ([row["risk_id"], row["risk"], row["inherent_rating"], row["control"], row["accountable_owner"]] for row in model["risks"]),
    )
    claims = html_table(
        ["ID", "Claim", "Type", "Sources", "Confidence", "Limitation"],
        ([row["claim_id"], row["claim"], row["claim_type"], row["source_refs"], row["confidence"], row["limitation"]] for row in model["claims"]),
    )
    sources = html_table(
        ["Local ID", "Reference", "Title", "Controlled use"],
        ([row["local_source_id"], row["reference_id"], row["title"], row["controlled_use"]] for row in model["sources"]),
    )

    document = f"""<!doctype html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{ASSET_ID} - {TITLE} - {ISSUE}</title>
<style>
:root{{--forest:#{FOREST};--gold:#{GOLD};--dark:#{DARK};--grey:#{GREY};--pale:#{LIGHT_GREY};--green:#{PALE_GREEN};--warning:#{PALE_GOLD};}}
*{{box-sizing:border-box}} body{{font-family:Aptos,Arial,sans-serif;color:var(--dark);margin:0;background:#eef2f0;font-size:17px;line-height:1.55}}
main{{max-width:1220px;margin:0 auto;background:#fff;padding:44px 54px 80px;box-shadow:0 0 28px #cbd4d0}}
.kicker{{color:var(--gold);font-weight:800;letter-spacing:.08em;text-transform:uppercase}} h1{{font-size:42px;line-height:1.08;color:var(--forest);margin:10px 0 8px}}
h2{{color:var(--forest);border-top:3px solid var(--gold);padding-top:14px;margin-top:42px}} h3{{color:var(--forest)}}
.meta,.callout{{padding:18px 22px;background:var(--green);margin:20px 0;border-left:6px solid var(--forest)}} .warning{{background:var(--warning);border-left-color:var(--gold)}}
.table-wrap{{overflow-x:auto;margin:16px 0 26px}} table{{width:100%;border-collapse:collapse;font-size:14px;line-height:1.35}} th{{background:var(--forest);color:#fff;text-align:left;padding:10px}} td{{padding:9px 10px;border-bottom:1px solid #d8dfdc;vertical-align:top}} tr:nth-child(even) td{{background:#f7f9f8}}
figure{{margin:26px 0}} figure img{{width:100%;height:auto;border:1px solid #d5ddda}} figcaption{{color:var(--grey);font-size:14px;margin-top:8px}}
code{{font-size:.9em}} .status{{display:inline-block;background:var(--warning);padding:4px 9px;border-radius:6px;font-weight:700}}
@media(max-width:800px){{main{{padding:24px 18px}} h1{{font-size:32px}} body{{font-size:16px}}}}
</style></head><body><main>
<div class="kicker">Controlled Phase 1 execution package</div><h1>{TITLE}</h1><h3>{SUBTITLE}</h3>
<div class="meta"><strong>{ASSET_ID}</strong> · {ISSUE} · <span class="status">{STATUS}</span><br>Evidence cut-off: {EVIDENCE_CUTOFF} · Classification: {CLASSIFICATION}<br>Governance: MDR · EOM · EKAM · EDSM · PWBS</div>
<div class="callout"><strong>Executive decision.</strong> Proceed to stakeholder review of one controlled 90-day UAE HVAC/MEP validation programme. No outreach, pursuit, bid, investment, business-plan feasibility or turnkey delivery is authorised.</div>
<div class="callout warning"><strong>Hard gate.</strong> Zero top-20 records have live procurement evidence and zero have a confirmed Climatech relationship. Gate M1 remains an accountable human decision.</div>
<h2>1. Purpose, scope and evidence cut-off</h2><p>This issue supersedes Issue 0.1 for operational mobilisation control. It narrows Phase 1 execution to the active UAE pathway and establishes relative-day controls for buyer, package, procurement, relationship, capability and partner validation.</p><p>No new external research is introduced. The {EVIDENCE_CUTOFF} evidence cut-off is retained; volatile claims require point-of-action revalidation.</p>
<ul><li>Core active: DC, DCL, AP, RLT, HC, CMR, INF and IND.</li><li>PWR: conditional support only where directly HVAC/MEP relevant.</li><li>WAT and PML: reference-only; no refresh or prioritisation.</li><li>Consultancy-led delivery active; turnkey remains on HOLD.</li></ul>
<h2>2. Operating decision and success standard</h2><p>Success requires accepted evidence or an explicit residual gap with an owner and decision effect. Completion of 90 calendar days does not itself establish readiness.</p>
<figure><img alt="Seven validation workstreams across a relative 90-day schedule" src="data:image/png;base64,{image_data}"><figcaption>Figure 1. Relative sequence from an approved T0. Evidence gates, not elapsed time, control completion.</figcaption></figure>
<h2>3. Controlled workstreams</h2>{workstreams}
<h2>4. Top-20 project validation queue</h2><p>The queue preserves separate market-priority and access-readiness scores. It is not a bid list or revenue forecast.</p>{projects}
<h2>5. Evidence requirements</h2>{evidence}
<h2>6. Procurement, access and qualification rules</h2><ol><li>Use project-specific evidence for buyer, package and procurement status.</li><li>Do not infer open scope from announcements or historical awards.</li><li>Retain Validate or Watch until the hard gate is evidenced.</li><li>Require human approval before any external action or credential use.</li><li>Revalidate volatile evidence at point of action.</li></ol>
<h2>7. Capability and partner boundaries</h2><p>Capability claims require named people, relevant references, eligibility, specialist competence, insurance and a liability boundary. Partner options require identity, capability, conflicts, role boundary, commercial route, diligence and an approval owner. No exclusivity or external representation is authorised.</p>
<h2>8. Gate M1 readiness criteria</h2>{gates}
<h2>9. Governance, cadence and accountability</h2><p>The programme begins only from an approved T0. Weekly reviews apply MDR lifecycle and accountability, EOM contextual relationship rules, EKAM knowledge-quality controls, EDSM schemas and PWBS gate controls.</p>{cadence}
<h2>10. Risks and controls</h2>{risks}
<h2>11. Claims control</h2>{claims}<p>The machine-readable register retains transformation logic, dates, confidence bases, review status and accountable owners.</p>
<h2>12. Controlled sources</h2>{sources}<p>The source register and programme source-usage map govern URLs, review triggers and lineage.</p>
<h2>13. Point-of-action validation actions</h2><ol><li>Approve T0 and nominate owners.</li><li>Validate ranks 1-6 in Days 0-30.</li><li>Validate ranks 7-14 and capability requirements in Days 31-60.</li><li>Close ranks 15-20, partner diligence and commercial boundaries in Days 61-90.</li><li>Reconcile contradictions without forcing a positive conclusion.</li><li>Submit Gate M1 inputs to the accountable human authority.</li></ol>
<div class="callout warning"><strong>Non-authorisation.</strong> This stakeholder-review package does not activate outreach; qualify any opportunity; authorise prequalification, bid, credential or partner commitment; release business-plan feasibility or turnkey delivery; or approve Gate M1.</div>
</main></body></html>"""
    p["html"].parent.mkdir(parents=True, exist_ok=True)
    p["html"].write_text(document, encoding="utf-8")


def write_docx(model: dict[str, Any], p: dict[str, Path]) -> None:
    from docx import Document
    from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Inches, Pt, RGBColor

    def set_run(run, size: float = 9.2, colour: str = DARK, bold: bool = False, italic: bool = False) -> None:
        run.font.name = FONT
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor.from_string(colour)
        run.bold = bold
        run.italic = italic

    def shade(cell, fill: str) -> None:
        tc_pr = cell._tc.get_or_add_tcPr()
        node = tc_pr.find(qn("w:shd"))
        if node is None:
            node = OxmlElement("w:shd")
            tc_pr.append(node)
        node.set(qn("w:fill"), fill)

    def margins(cell, value: int = 75) -> None:
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_mar = tc_pr.first_child_found_in("w:tcMar")
        if tc_mar is None:
            tc_mar = OxmlElement("w:tcMar")
            tc_pr.append(tc_mar)
        for name in ("top", "start", "bottom", "end"):
            node = tc_mar.find(qn(f"w:{name}"))
            if node is None:
                node = OxmlElement(f"w:{name}")
                tc_mar.append(node)
            node.set(qn("w:w"), str(value))
            node.set(qn("w:type"), "dxa")

    def width(cell, inches: float) -> None:
        cell.width = Inches(inches)
        tc_pr = cell._tc.get_or_add_tcPr()
        tc_w = tc_pr.find(qn("w:tcW"))
        if tc_w is None:
            tc_w = OxmlElement("w:tcW")
            tc_pr.append(tc_w)
        tc_w.set(qn("w:w"), str(int(inches * 1440)))
        tc_w.set(qn("w:type"), "dxa")

    def no_split(row) -> None:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))

    def repeat_header(row) -> None:
        node = OxmlElement("w:tblHeader")
        node.set(qn("w:val"), "true")
        row._tr.get_or_add_trPr().append(node)

    def field(run, instruction: str) -> None:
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
    section.top_margin = Inches(0.70)
    section.bottom_margin = Inches(0.70)
    section.left_margin = Inches(0.70)
    section.right_margin = Inches(0.70)
    section.header_distance = Inches(0.28)
    section.footer_distance = Inches(0.30)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(9.2)
    normal.font.color.rgb = RGBColor.from_string(DARK)
    normal.paragraph_format.space_after = Pt(3.5)
    normal.paragraph_format.line_spacing = 1.03
    for name, size, colour in (("Title", 27, FOREST), ("Heading 1", 15, FOREST), ("Heading 2", 11, FOREST), ("Heading 3", 9.5, GOLD)):
        style = doc.styles[name]
        style.font.name = FONT
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(colour)
        # Heading 1 paragraphs already start on controlled pages. Allow the
        # following long table to split independently so Word/LibreOffice does
        # not push the heading above the top margin.
        style.paragraph_format.keep_with_next = name != "Heading 1"
        style.paragraph_format.space_before = Pt(4)
        style.paragraph_format.space_after = Pt(5)

    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_run(header.add_run(f"PROJECT FALCON  |  {ASSET_ID}  |  INTERNAL STRATEGIC"), 7.5, GREY, True)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_run(footer.add_run(f"{ASSET_ID}  |  {ISSUE}  |  Page "), 7.5, GREY)
    page = footer.add_run()
    set_run(page, 7.5, GREY)
    field(page, "PAGE")
    set_run(footer.add_run(" of "), 7.5, GREY)
    pages = footer.add_run()
    set_run(pages, 7.5, GREY)
    field(pages, "NUMPAGES")

    def page_break() -> None:
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def body(value: str, size: float = 9.2) -> None:
        para = doc.add_paragraph()
        set_run(para.add_run(value), size, DARK)

    def bullets(values: Iterable[str]) -> None:
        for value in values:
            para = doc.add_paragraph(style="List Bullet")
            set_run(para.add_run(value), 8.9, DARK)

    def callout(label: str, value: str, fill: str = PALE_GREEN) -> None:
        tbl = doc.add_table(rows=1, cols=1)
        tbl.autofit = False
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        width(cell, 6.75)
        shade(cell, fill)
        margins(cell, 115)
        para = cell.paragraphs[0]
        set_run(para.add_run(label.upper()), 7.5, GOLD, True)
        para2 = cell.add_paragraph()
        set_run(para2.add_run(value), 9.1, DARK, True)
        doc.add_paragraph().paragraph_format.space_after = Pt(0)

    def table(headers: list[str], rows: Iterable[Iterable[Any]], widths: list[float], size: float = 6.7) -> None:
        values = [[str(value) for value in row] for row in rows]
        tbl = doc.add_table(rows=1, cols=len(headers))
        tbl.autofit = False
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        repeat_header(tbl.rows[0])
        for cell, label, col_width in zip(tbl.rows[0].cells, headers, widths):
            width(cell, col_width)
            shade(cell, FOREST)
            margins(cell, 68)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_run(cell.paragraphs[0].add_run(label), max(6.1, size - 0.1), WHITE, True)
        for row_index, row in enumerate(values, start=1):
            cells = tbl.add_row().cells
            no_split(tbl.rows[-1])
            for cell, value, col_width in zip(cells, row, widths):
                width(cell, col_width)
                margins(cell, 62)
                if row_index % 2 == 0:
                    shade(cell, LIGHT_GREY)
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                set_run(cell.paragraphs[0].add_run(value), size, DARK)
        doc.add_paragraph().paragraph_format.space_after = Pt(0)

    kicker = doc.add_paragraph()
    set_run(kicker.add_run("CONTROLLED PHASE 1 EXECUTION PACKAGE"), 8, GOLD, True)
    title = doc.add_paragraph(style="Title")
    title.add_run(TITLE)
    sub = doc.add_paragraph()
    set_run(sub.add_run(SUBTITLE), 14, FOREST, True)
    table(
        ["Control field", "Value"],
        [
            ["Asset", ASSET_ID],
            ["Issue / status", f"{ISSUE} / {STATUS}"],
            ["Phase / exit gate", "P1 / M1 - Market Evidence Ready"],
            ["Evidence cut-off", EVIDENCE_CUTOFF],
            ["Classification", CLASSIFICATION],
            ["Governance", "MDR · EOM · EKAM · EDSM · PWBS"],
        ],
        [1.55, 5.20],
        8.0,
    )
    callout(
        "Executive decision",
        "Proceed to stakeholder review of one controlled 90-day UAE HVAC/MEP validation programme. No outreach, pursuit, bid, investment, business-plan feasibility or turnkey delivery is authorised.",
    )
    doc.add_heading("Executive Summary", level=1)
    bullets(
        [
            "Validate, do not pursue. The top-20 queue contains public project signals, not qualified opportunities.",
            "Zero top-20 records have live procurement evidence and zero have a confirmed Climatech relationship.",
            "Run buyer, package, procurement, relationship, capability and partner workstreams from an approved T0.",
            "Gate M1 is evidence-gated and remains an accountable human decision; elapsed time alone cannot close it.",
        ]
    )
    callout("Hard gate", "Business-plan feasibility and turnkey delivery remain on HOLD pending Gate M1 and any separately approved delivery-model authority.", PALE_GOLD)

    page_break()
    doc.add_heading("1. Purpose, scope and evidence cut-off", level=1)
    body("Issue 0.2 supersedes Issue 0.1 for operational mobilisation control. It narrows Phase 1 execution to the active UAE pathway and converts the current top-20 validation queue into controlled evidence-closure work before Gate M1.")
    body(f"The evidence cut-off remains {EVIDENCE_CUTOFF}. No new external research is introduced. Time-sensitive procurement and relationship claims require point-of-action revalidation during authorised execution.")
    doc.add_heading("Binding sector scope", level=2)
    bullets([
        "Core active: DC, DCL, AP, RLT, HC, CMR, INF and IND.",
        "PWR: conditional support only for direct HVAC, MEP, resilience, central-energy or data-centre-infrastructure relevance.",
        "WAT and PML: reference-only; preserve history but do not refresh, rank, prioritise, watch or research autonomously.",
        "Consultancy-led delivery remains active; turnkey delivery remains on HOLD.",
    ])
    callout("Success standard", "Evidence must be accepted or the residual gap must remain explicit with an owner and decision effect. Day 90 is not automatic readiness.")

    page_break()
    doc.add_heading("2. Operating model and 90-day sequence", level=1)
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.add_run().add_picture(str(p["figure"]), width=Inches(6.65))
    cap = doc.add_paragraph()
    set_run(cap.add_run("Figure 1. Relative sequence from an approved T0. Evidence gates, not elapsed time, control completion."), 7.4, GREY, italic=True)
    table(
        ["Window", "Primary outcome", "Control review"],
        [
            ["Days 0-30", "Approve T0 and owners; validate ranks 1-6; baseline capability and partner requirements.", "Day-30 exception and evidence review."],
            ["Days 31-60", "Validate ranks 7-14; map project teams; verify credentials and procurement routes.", "Midpoint assurance and corrective actions."],
            ["Days 61-90", "Close ranks 15-20; complete partner, commercial and residual-risk evidence; prepare M1 inputs.", "Day-90 closure recommendation."],
        ],
        [1.10, 3.60, 2.05],
        7.3,
    )

    page_break()
    doc.add_heading("3. Controlled workstreams", level=1)
    table(
        ["ID", "Workstream", "Objective", "Owner", "Acceptance / hold"],
        ([row["workstream_id"], row["workstream"], row["objective"], row["accountable_owner"], f"{row['acceptance_evidence']} HOLD: {row['hold_point']}"] for row in model["workstreams"]),
        [0.62, 0.90, 1.70, 1.40, 2.13],
        6.2,
    )

    for page_index, rows in enumerate((model["project_queue"][:10], model["project_queue"][10:]), start=1):
        page_break()
        doc.add_heading(f"4. Top-20 project validation queue ({'1-10' if page_index == 1 else '11-20'})", level=1)
        if page_index == 1:
            body("The queue preserves separate market-priority and access-readiness scores from PF-UAE-MKT-OUT-0001 Issue 0.2. It is a validation sequence, not a bid list or revenue forecast.", 8.7)
        table(
            ["Rank", "Sector", "Project / signal", "Window", "Status", "Next validation action", "Sources"],
            ([row["rank"], row["sector_code"], row["project_or_signal"], row["target_window"], row["status"], row["next_validation_action"], row["source_refs"]] for row in rows),
            [0.38, 0.47, 2.15, 0.78, 0.72, 1.62, 0.63],
            6.0,
        )

    page_break()
    doc.add_heading("5. Evidence requirements", level=1)
    table(
        ["ID", "Domain", "Minimum acceptance", "Evidence", "Criticality", "Status"],
        ([row["requirement_id"], row["evidence_domain"], row["minimum_acceptance"], row["acceptable_evidence"], row["criticality"], row["current_status"]] for row in model["evidence_requirements"]),
        [0.68, 0.88, 2.15, 2.12, 0.52, 0.40],
        6.0,
    )

    page_break()
    doc.add_heading("6. Procurement, access and qualification rules", level=1)
    bullets([
        "Use project-specific evidence for buyer, package and procurement status.",
        "Do not infer an open scope from a public announcement or historical award.",
        "Retain Validate or Watch until live procurement evidence or a confirmed relationship is evidenced.",
        "Passing the qualification hard gate does not override capability, partner, commercial or human approval gates.",
        "Require accountable human approval before outreach, prequalification response, credential use, partner engagement or external representation.",
        "Revalidate volatile procurement and relationship evidence at point of action.",
    ])
    doc.add_heading("7. Capability and partner boundaries", level=1)
    bullets([
        "Capability claims require named people, relevant references, professional eligibility, specialist competence, insurance and a clear liability boundary.",
        "Partner options require identity, capability, conflicts, role boundary, commercial route, diligence status and an approval owner.",
        "No exclusivity, credential commitment or external representation is authorised by this package.",
        "Safety, statutory responsibility and contractual-liability gaps remain blocking conditions.",
    ])
    callout("Interpretation control", "Historical project delivery and public award relationships guide validation routes only. They do not prove future awards, access, package availability or commercial fit.", PALE_GOLD)

    page_break()
    doc.add_heading("8. Gate M1 readiness criteria", level=1)
    table(
        ["ID", "Criterion", "Acceptance threshold", "Status", "Owner", "Evidence"],
        ([row["criterion_id"], row["criterion"], row["acceptance_threshold"], row["current_status"], row["accountable_owner"], row["acceptance_evidence"]] for row in model["gate_m1"]),
        [0.68, 0.82, 2.35, 0.48, 1.27, 1.15],
        5.9,
    )
    callout("Decision rule", "Any unresolved mandatory criterion remains HOLD unless the accountable authority records a controlled, time-bound exception and residual risk.", PALE_GOLD)

    page_break()
    doc.add_heading("9. Governance, cadence and accountability", level=1)
    body("The programme operates only from an approved T0. Weekly reviews reconcile evidence, claims, decisions, risks and gaps. MDR lifecycle and decision rights, EOM contextual relationship rules, EKAM knowledge-quality controls, EDSM structured fields and PWBS gate controls apply throughout.")
    table(
        ["Week", "Focus", "Controlled output", "Escalation rule"],
        ([row["relative_week"], row["focus"], row["controlled_output"], row["escalation_rule"]] for row in model["cadence"]),
        [0.52, 2.10, 2.07, 2.06],
        6.2,
    )

    page_break()
    doc.add_heading("10. Risks and decision controls", level=1)
    table(
        ["ID", "Risk", "Rating", "Control", "Owner"],
        ([row["risk_id"], row["risk"], row["inherent_rating"], row["control"], row["accountable_owner"]] for row in model["risks"]),
        [0.68, 1.55, 0.52, 2.55, 1.45],
        6.2,
    )
    doc.add_heading("Human decision checkpoints", level=2)
    table(
        ["ID", "Decision", "Authority", "Timing", "Status"],
        ([row["decision_id"], row["decision"], row["decision_authority"], row["required_timing"], row["current_status"]] for row in model["decisions"]),
        [0.72, 2.35, 1.55, 1.15, 0.70],
        6.3,
    )

    page_break()
    doc.add_heading("11. Claims control", level=1)
    table(
        ["ID", "Claim", "Type", "Sources", "Confidence", "Limitation"],
        ([row["claim_id"], row["claim"], row["claim_type"], row["source_refs"], row["confidence"], row["limitation"]] for row in model["claims"]),
        [0.72, 2.40, 0.80, 0.82, 0.55, 1.46],
        6.0,
    )
    body("The machine-readable claims register retains transformation logic, as-of date, confidence basis, review status and accountable owner for every material claim.", 8.4)

    # Keep source tables below the stable full-page height of the DOCX
    # renderer so headings, headers and footers remain inside the page frame.
    source_chunks = [model["sources"][:18], model["sources"][18:36], model["sources"][36:]]
    for index, rows in enumerate(source_chunks, start=1):
        page_break()
        doc.add_heading(f"12. Controlled sources ({index}/{len(source_chunks)})", level=1)
        if index == 1:
            body("Controlled assets govern programme logic; inherited programme sources support row-level project signals. The machine-readable source register and source-usage map govern URLs, review triggers and lineage.", 8.5)
        table(
            ["Local ID", "Reference", "Title", "Controlled use"],
            ([row["local_source_id"], row["reference_id"], row["title"], row["controlled_use"]] for row in rows),
            [0.78, 1.15, 2.55, 2.27],
            6.0,
        )

    page_break()
    doc.add_heading("13. Point-of-action validation actions", level=1)
    bullets([
        "Obtain accountable human approval for T0 and nominate all workstream owners.",
        "Validate ranks 1-6 in Days 0-30 and record buyer, package, procurement and relationship evidence.",
        "Extend project-team, capability and procurement validation to ranks 7-14 in Days 31-60.",
        "Close ranks 15-20, capability gaps, partner diligence and commercial boundaries in Days 61-90.",
        "Reconcile contradictions and residual gaps; do not force a positive conclusion.",
        "Prepare Gate M1 inputs and submit them to the accountable human authority.",
    ])
    callout(
        "Non-authorisation statement",
        "This stakeholder-review package does not activate outreach; qualify any opportunity; authorise a prequalification response, bid, credential commitment, partner commitment, legal establishment, capital commitment, business-plan feasibility or turnkey delivery; or approve Gate M1.",
        PALE_GOLD,
    )

    p["docx"].parent.mkdir(parents=True, exist_ok=True)
    doc.save(p["docx"])


def write_pdf(model: dict[str, Any], p: dict[str, Path]) -> None:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
    from reportlab.lib.units import mm
    from reportlab.platypus import Image, LongTable, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    forest = colors.HexColor(f"#{FOREST}")
    gold = colors.HexColor(f"#{GOLD}")
    dark = colors.HexColor(f"#{DARK}")
    grey = colors.HexColor(f"#{GREY}")
    pale_green = colors.HexColor(f"#{PALE_GREEN}")
    pale_gold = colors.HexColor(f"#{PALE_GOLD}")
    light_grey = colors.HexColor(f"#{LIGHT_GREY}")

    styles = getSampleStyleSheet()
    body = ParagraphStyle("PFBody", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.2, leading=10.2, textColor=dark, spaceAfter=4)
    small = ParagraphStyle("PFSmall", parent=body, fontSize=6.1, leading=7.2)
    title = ParagraphStyle("PFTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=forest, alignment=TA_LEFT, spaceAfter=8)
    heading = ParagraphStyle("PFHeading", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=14, leading=17, textColor=forest, spaceBefore=4, spaceAfter=7, keepWithNext=0)
    heading2 = ParagraphStyle("PFHeading2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10, leading=12, textColor=forest, spaceBefore=5, spaceAfter=4, keepWithNext=0)
    caption = ParagraphStyle("PFCaption", parent=small, textColor=grey, alignment=TA_CENTER, spaceAfter=4)
    table_head = ParagraphStyle("PFTableHead", parent=small, fontName="Helvetica-Bold", textColor=colors.white)
    table_text = ParagraphStyle("PFTableText", parent=small, textColor=dark)
    callout_text = ParagraphStyle("PFCallout", parent=body, fontName="Helvetica-Bold", fontSize=8.4, leading=10.7)

    p["pdf"].parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(p["pdf"]), pagesize=A4, rightMargin=15 * mm, leftMargin=15 * mm, topMargin=16 * mm, bottomMargin=17 * mm,
        title=f"{ASSET_ID} {TITLE} {ISSUE}", author="Project Falcon",
    )

    def esc(value: Any) -> str:
        return html.escape(str(value)).replace("\n", "<br/>")

    def pdf_table(headers: list[str], rows: Iterable[Iterable[Any]], widths_mm: list[float], font_size: float = 5.8) -> LongTable:
        local_text = ParagraphStyle("LocalTable", parent=table_text, fontSize=font_size, leading=font_size + 1.2)
        data = [[Paragraph(esc(header), table_head) for header in headers]]
        for row in rows:
            data.append([Paragraph(esc(value), local_text) for value in row])
        tbl = LongTable(data, colWidths=[value * mm for value in widths_mm], repeatRows=1, hAlign="LEFT")
        commands = [
            ("BACKGROUND", (0, 0), (-1, 0), forest),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
            ("TOPPADDING", (0, 0), (-1, -1), 3.2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
            ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#D5DDDA")),
        ]
        for index in range(2, len(data), 2):
            commands.append(("BACKGROUND", (0, index), (-1, index), light_grey))
        tbl.setStyle(TableStyle(commands))
        return tbl

    def callout(label: str, value: str, fill=pale_green) -> Table:
        content = Paragraph(f"<font color='#{GOLD}' size='7'><b>{esc(label).upper()}</b></font><br/>{esc(value)}", callout_text)
        tbl = Table([[content]], colWidths=[177 * mm])
        tbl.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), fill), ("BOX", (0, 0), (-1, -1), 0, fill), ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
        return tbl

    def bullet(value: str) -> Paragraph:
        return Paragraph(f"• {esc(value)}", body)

    def header_footer(canvas, document) -> None:
        canvas.saveState()
        canvas.setFillColor(grey)
        canvas.setFont("Helvetica-Bold", 6.5)
        canvas.drawRightString(A4[0] - 15 * mm, A4[1] - 9 * mm, f"PROJECT FALCON  |  {ASSET_ID}  |  INTERNAL STRATEGIC")
        canvas.setFont("Helvetica", 6.5)
        canvas.drawCentredString(A4[0] / 2, 9 * mm, f"{ASSET_ID}  |  {ISSUE}  |  Page {document.page}")
        canvas.restoreState()

    story: list[Any] = []
    story.append(Paragraph("CONTROLLED PHASE 1 EXECUTION PACKAGE", ParagraphStyle("Kicker", parent=body, fontName="Helvetica-Bold", fontSize=7.5, textColor=gold)))
    story.append(Paragraph(TITLE, title))
    story.append(Paragraph(SUBTITLE, ParagraphStyle("Sub", parent=heading, fontSize=13, leading=15)))
    story.append(pdf_table(["Control field", "Value"], [["Asset", ASSET_ID], ["Issue / status", f"{ISSUE} / {STATUS}"], ["Phase / exit gate", "P1 / M1 - Market Evidence Ready"], ["Evidence cut-off", EVIDENCE_CUTOFF], ["Classification", CLASSIFICATION], ["Governance", "MDR · EOM · EKAM · EDSM · PWBS"]], [42, 135], 7.5))
    story.append(Spacer(1, 5 * mm))
    story.append(callout("Executive decision", "Proceed to stakeholder review of one controlled 90-day UAE HVAC/MEP validation programme. No outreach, pursuit, bid, investment, business-plan feasibility or turnkey delivery is authorised."))
    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("Executive Summary", heading))
    for value in [
        "Validate, do not pursue. The top-20 queue contains public signals, not qualified opportunities.",
        "Zero top-20 records have live procurement evidence and zero have a confirmed Climatech relationship.",
        "Run buyer, package, procurement, relationship, capability and partner workstreams from an approved T0.",
        "Gate M1 is evidence-gated and remains an accountable human decision.",
    ]:
        story.append(bullet(value))
    story.append(callout("Hard gate", "Business-plan feasibility and turnkey delivery remain on HOLD pending Gate M1 and any separately approved delivery-model authority.", pale_gold))

    story.append(PageBreak())
    story.append(Paragraph("1. Purpose, scope and evidence cut-off", heading))
    story.append(Paragraph("Issue 0.2 supersedes Issue 0.1 for operational mobilisation control. It narrows Phase 1 execution to the active UAE pathway and converts the current top-20 queue into controlled evidence-closure work before Gate M1.", body))
    story.append(Paragraph(f"The evidence cut-off remains {EVIDENCE_CUTOFF}. No new external research is introduced. Time-sensitive procurement and relationship claims require point-of-action revalidation.", body))
    story.append(Paragraph("Binding sector scope", heading2))
    for value in ["Core active: DC, DCL, AP, RLT, HC, CMR, INF and IND.", "PWR: conditional support only where directly HVAC/MEP relevant.", "WAT and PML: reference-only; no refresh or prioritisation.", "Consultancy-led delivery active; turnkey remains on HOLD."]:
        story.append(bullet(value))
    story.append(callout("Success standard", "Evidence must be accepted or the residual gap must remain explicit with an owner and decision effect. Day 90 is not automatic readiness."))

    story.append(PageBreak())
    story.append(Paragraph("2. Operating model and 90-day sequence", heading))
    img = Image(str(p["figure"]), width=177 * mm, height=100 * mm)
    story.append(img)
    story.append(Paragraph("Figure 1. Relative sequence from an approved T0. Evidence gates, not elapsed time, control completion.", caption))
    story.append(pdf_table(["Window", "Primary outcome", "Control review"], [["Days 0-30", "Approve T0 and owners; validate ranks 1-6; baseline capability and partner requirements.", "Day-30 exception and evidence review."], ["Days 31-60", "Validate ranks 7-14; map project teams; verify credentials and procurement routes.", "Midpoint assurance and corrective actions."], ["Days 61-90", "Close ranks 15-20; complete partner, commercial and residual-risk evidence; prepare M1 inputs.", "Day-90 closure recommendation."]], [28, 94, 55], 7.0))

    story.append(PageBreak())
    story.append(Paragraph("3. Controlled workstreams", heading))
    story.append(pdf_table(["ID", "Workstream", "Objective", "Owner", "Acceptance / hold"], ([row["workstream_id"], row["workstream"], row["objective"], row["accountable_owner"], f"{row['acceptance_evidence']} HOLD: {row['hold_point']}"] for row in model["workstreams"]), [17, 24, 43, 37, 56], 5.5))

    for index, rows in enumerate((model["project_queue"][:10], model["project_queue"][10:]), start=1):
        story.append(PageBreak())
        story.append(Paragraph(f"4. Top-20 project validation queue ({'1-10' if index == 1 else '11-20'})", heading))
        if index == 1:
            story.append(Paragraph("The queue preserves separate market-priority and access-readiness scores. It is a validation sequence, not a bid list or revenue forecast.", body))
        story.append(pdf_table(["Rank", "Sector", "Project / signal", "Window", "Status", "Next validation action", "Sources"], ([row["rank"], row["sector_code"], row["project_or_signal"], row["target_window"], row["status"], row["next_validation_action"], row["source_refs"]] for row in rows), [10, 12, 50, 20, 19, 46, 20], 5.2))

    story.append(PageBreak())
    story.append(Paragraph("5. Evidence requirements", heading))
    story.append(pdf_table(["ID", "Domain", "Minimum acceptance", "Evidence", "Criticality", "Status"], ([row["requirement_id"], row["evidence_domain"], row["minimum_acceptance"], row["acceptable_evidence"], row["criticality"], row["current_status"]] for row in model["evidence_requirements"]), [18, 25, 54, 55, 14, 11], 5.3))

    story.append(PageBreak())
    story.append(Paragraph("6. Procurement, access and qualification rules", heading))
    for value in ["Use project-specific evidence for buyer, package and procurement status.", "Do not infer open scope from a public announcement or historical award.", "Retain Validate or Watch until live procurement evidence or a confirmed relationship is evidenced.", "Passing the hard gate does not override capability, partner, commercial or human approval gates.", "Require human approval before outreach, prequalification response, credential use, partner engagement or external representation.", "Revalidate volatile evidence at point of action."]:
        story.append(bullet(value))
    story.append(Paragraph("7. Capability and partner boundaries", heading))
    for value in ["Capability claims require named people, relevant references, eligibility, specialist competence, insurance and a liability boundary.", "Partner options require identity, capability, conflicts, role boundary, commercial route, diligence and an approval owner.", "No exclusivity, credential commitment or external representation is authorised.", "Safety, statutory responsibility and contractual-liability gaps remain blocking conditions."]:
        story.append(bullet(value))
    story.append(callout("Interpretation control", "Historical delivery and award relationships guide validation routes only. They do not prove future awards, access, package availability or commercial fit.", pale_gold))

    story.append(PageBreak())
    story.append(Paragraph("8. Gate M1 readiness criteria", heading))
    story.append(pdf_table(["ID", "Criterion", "Acceptance threshold", "Status", "Owner", "Evidence"], ([row["criterion_id"], row["criterion"], row["acceptance_threshold"], row["current_status"], row["accountable_owner"], row["acceptance_evidence"]] for row in model["gate_m1"]), [18, 24, 68, 13, 34, 20], 5.1))
    story.append(callout("Decision rule", "Any unresolved mandatory criterion remains HOLD unless the accountable authority records a controlled, time-bound exception and residual risk.", pale_gold))

    story.append(PageBreak())
    story.append(Paragraph("9. Governance, cadence and accountability", heading))
    story.append(Paragraph("The programme operates only from an approved T0. Weekly reviews apply MDR lifecycle and decision rights, EOM relationship context, EKAM quality controls, EDSM schemas and PWBS gate controls.", body))
    story.append(pdf_table(["Week", "Focus", "Controlled output", "Escalation"], ([row["relative_week"], row["focus"], row["controlled_output"], row["escalation_rule"]] for row in model["cadence"]), [17, 52, 52, 56], 5.5))

    story.append(PageBreak())
    story.append(Paragraph("10. Risks and decision controls", heading))
    story.append(pdf_table(["ID", "Risk", "Rating", "Control", "Owner"], ([row["risk_id"], row["risk"], row["inherent_rating"], row["control"], row["accountable_owner"]] for row in model["risks"]), [18, 42, 15, 66, 36], 5.4))
    story.append(Paragraph("Human decision checkpoints", heading2))
    story.append(pdf_table(["ID", "Decision", "Authority", "Timing", "Status"], ([row["decision_id"], row["decision"], row["decision_authority"], row["required_timing"], row["current_status"]] for row in model["decisions"]), [20, 65, 46, 28, 18], 5.6))

    story.append(PageBreak())
    story.append(Paragraph("11. Claims control", heading))
    story.append(pdf_table(["ID", "Claim", "Type", "Sources", "Confidence", "Limitation"], ([row["claim_id"], row["claim"], row["claim_type"], row["source_refs"], row["confidence"], row["limitation"]] for row in model["claims"]), [19, 62, 22, 22, 17, 35], 5.2))
    story.append(Paragraph("The machine-readable claims register retains transformation logic, as-of date, confidence basis, review status and accountable owner.", body))

    for index, rows in enumerate((model["sources"][:25], model["sources"][25:]), start=1):
        story.append(PageBreak())
        story.append(Paragraph(f"12. Controlled sources ({index}/2)", heading))
        if index == 1:
            story.append(Paragraph("Controlled assets govern programme logic; inherited programme sources support row-level project signals. The machine-readable source register and usage map govern URLs, review triggers and lineage.", body))
        story.append(pdf_table(["Local ID", "Reference", "Title", "Controlled use"], ([row["local_source_id"], row["reference_id"], row["title"], row["controlled_use"]] for row in rows), [20, 32, 66, 59], 5.2))

    story.append(PageBreak())
    story.append(Paragraph("13. Point-of-action validation actions", heading))
    for value in ["Approve T0 and nominate owners.", "Validate ranks 1-6 in Days 0-30.", "Validate ranks 7-14 and capability requirements in Days 31-60.", "Close ranks 15-20, partner diligence and commercial boundaries in Days 61-90.", "Reconcile contradictions without forcing a positive conclusion.", "Submit Gate M1 inputs to the accountable human authority."]:
        story.append(bullet(value))
    story.append(callout("Non-authorisation statement", "This stakeholder-review package does not activate outreach; qualify any opportunity; authorise prequalification, bid, credential or partner commitment; release business-plan feasibility or turnkey delivery; or approve Gate M1.", pale_gold))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)


def write_registers(model: dict[str, Any], p: dict[str, Path]) -> None:
    write_csv(p["registers"] / "workstream_register.csv", model["workstreams"], list(model["workstreams"][0]))
    write_csv(p["registers"] / "validation_action_register.csv", model["project_queue"], list(model["project_queue"][0]))
    write_csv(p["registers"] / "evidence_requirements_register.csv", model["evidence_requirements"], list(model["evidence_requirements"][0]))
    write_csv(p["registers"] / "gate_m1_readiness_register.csv", model["gate_m1"], list(model["gate_m1"][0]))
    write_csv(p["registers"] / "cadence_register.csv", model["cadence"], list(model["cadence"][0]))
    write_csv(p["registers"] / "risk_register.csv", model["risks"], list(model["risks"][0]))
    write_csv(p["registers"] / "decision_register.csv", model["decisions"], list(model["decisions"][0]))
    write_csv(p["registers"] / "claims_register.csv", model["claims"], CLAIM_FIELDS)
    write_csv(p["registers"] / "source_register.csv", model["sources"], list(model["sources"][0]))


def write_evidence_pack(model: dict[str, Any], p: dict[str, Path]) -> None:
    payload = {
        "asset_id": ASSET_ID,
        "issue": ISSUE,
        "status": "stakeholder_review",
        "classification": CLASSIFICATION,
        "control_date": CONTROL_DATE,
        "evidence_cutoff": EVIDENCE_CUTOFF,
        "governance": ["PF-GLB-GOV-MDR-0001", "PF-GLB-EA-EOM-0001", "PF-GLB-EA-EKAM-0001", "PF-GLB-EA-EDSM-0001", "PF-GLB-EA-PWBS-0001"],
        "inputs": ["PF-UAE-MKT-OUT-0001 Issue 0.2", "PF-UAE-MKT-OUT-0001 project priority register", "PF-UAE-MKT-OUT-0001 action register", "PROJECT_STATE.json", "AGENTS.md"],
        "quality_summary": {
            "top20_rows": len(model["project_queue"]),
            "live_procurement_evidence_yes": sum(row["live_procurement_evidence"] == "Yes" for row in model["project_queue"]),
            "confirmed_relationship_yes": sum(row["confirmed_relationship"] == "Yes" for row in model["project_queue"]),
            "workstreams": len(model["workstreams"]),
            "evidence_requirements": len(model["evidence_requirements"]),
            "m1_criteria": len(model["gate_m1"]),
            "programme_sources_reused": len(model["programme_source_ids"]),
            "new_external_sources": 0,
        },
        "workstreams": model["workstreams"],
        "project_queue": model["project_queue"],
        "evidence_requirements": model["evidence_requirements"],
        "gate_m1": model["gate_m1"],
        "claims": model["claims"],
        "non_authorisation": "This package does not activate outreach, qualify opportunities, authorise bids or investment, release business-plan feasibility or approve Gate M1.",
    }
    p["evidence"].parent.mkdir(parents=True, exist_ok=True)
    p["evidence"].write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def prepare(root: Path) -> None:
    p = paths(root)
    model = build_model(p)
    write_registers(model, p)
    generate_figure(model, p["figure"])
    write_evidence_pack(model, p)
    write_markdown(model, p)
    write_html(model, p)
    write_docx(model, p)
    write_pdf(model, p)


def update_source_controls(model: dict[str, Any], p: dict[str, Path]) -> None:
    usage_rows = read_csv(p["source_usage"])
    usage_fields = list(usage_rows[0])
    usage_rows = [row for row in usage_rows if row["asset_id"] != ASSET_ID]
    source_by_id = {row["reference_id"]: row for row in model["sources"] if row["reference_type"] == "programme_source"}
    for source_id in model["programme_source_ids"]:
        source = source_by_id[source_id]
        usage_rows.append({
            "source_id": source_id,
            "asset_id": ASSET_ID,
            "local_source_id": source["local_source_id"],
            "title": source["title"],
            "canonical_url": source["canonical_path_or_url"],
        })
    usage_rows.sort(key=lambda row: (row["source_id"], row["asset_id"], row["local_source_id"]))
    write_csv(p["source_usage"], usage_rows, usage_fields)

    master_rows = read_csv(p["master_sources"])
    master_fields = list(master_rows[0])
    local_by_programme = model["local_by_programme"]
    for row in master_rows:
        source_id = row["source_id"]
        assets = [value for value in row["used_by_assets"].split("|") if value and value != ASSET_ID]
        refs = [value for value in row["local_source_references"].split("|") if value and not value.startswith(f"{ASSET_ID}:")]
        if source_id in local_by_programme:
            assets.append(ASSET_ID)
            refs.append(f"{ASSET_ID}:{local_by_programme[source_id]}")
        row["used_by_assets"] = "|".join(dict.fromkeys(assets))
        row["local_source_references"] = "|".join(dict.fromkeys(refs))
    write_csv(p["master_sources"], master_rows, master_fields)


def update_figure_index(p: dict[str, Path]) -> None:
    rows = read_csv(p["figure_index"])
    fields = list(rows[0])
    rows = [row for row in rows if not (row["asset_id"] == ASSET_ID and row["derived_file"] == p["figure"].name)]
    rows.append({
        "derived_file": p["figure"].name,
        "asset_id": ASSET_ID,
        "source_role": "Relative 90-day workstream sequence derived from the controlled mobilisation plan; evidence-gated and not an authorisation timeline",
        "sha256": sha256(p["figure"]),
    })
    rows.sort(key=lambda row: (row["asset_id"], row["derived_file"]))
    write_csv(p["figure_index"], rows, fields)


def yaml_text(p: dict[str, Path], checksums: dict[str, str]) -> str:
    return f"""schema_version: PF-META-1.0
asset_id: {ASSET_ID}
asset_class: implementation_pack
title: "{TITLE}"
country_scope:
- UAE
domain: [PLN, MKT, DAT, COM, ENG]
sector_scope: [GENERAL, DC, DCL, AP, RLT, HC, CMR, INF, IND]
revision: "{ISSUE}"
status: stakeholder_review
classification: internal_strategic
owner_role: "Project Falcon Programme Director"
custodian_role: "Programme Management / Document Control"
work_package_id: null
issue_date: {CONTROL_DATE}
effective_date: null
evidence_cutoff: {EVIDENCE_CUTOFF}
review_due: {REVIEW_DUE}
language: en-AU
confidence: C3
parent_assets: [PF-GLB-GOV-MDR-0001, PF-GLB-EA-EOM-0001, PF-GLB-EA-EKAM-0001, PF-GLB-EA-EDSM-0001, PF-GLB-EA-PWBS-0001, PF-GLB-GOV-MDR-0002, PF-UAE-MKT-OUT-0001]
downstream_assets: [Gate-M1, Business-plan-pre-feasibility]
supersedes: [PF-GLB-PLN-MOB-0001 Issue 0.1]
source_register: 00_Programme_Management/Phase_1_Mobilisation/registers/csv/source_register.csv
keywords: [Phase 1, UAE, 90-day validation, HVAC, MEP, Gate M1]
approval_reference: "F0 authorised Phase 1; Issue 0.2 activation pending accountable human approval"
file_paths:
  markdown: {p['source'].relative_to(p['root'])}
  docx: {p['docx'].relative_to(p['root'])}
  pdf: {p['pdf'].relative_to(p['root'])}
  html: {p['html'].relative_to(p['root'])}
  xlsx: {p['xlsx'].relative_to(p['root'])}
  csv: {(p['registers'] / 'validation_action_register.csv').relative_to(p['root'])}
  figures: {p['figure'].parent.relative_to(p['root'])}
  sidecar: {p['sidecar'].relative_to(p['root'])}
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
  - Issue 0.2 supersedes Issue 0.1 for operational mobilisation control; Issue 0.1 publications remain retained.
  - The programme reuses the 2026-07-24 evidence cut-off and introduces no new external research.
  - T0, outreach, qualification, credentials, partner commitments, Gate M1 and Phase 2 release remain accountable human decisions.
  - Business-plan feasibility and turnkey delivery remain on HOLD.
"""


def update_asset_manifest(p: dict[str, Path], checksums: dict[str, str]) -> None:
    rows = read_csv(p["asset_manifest"])
    fields = list(rows[0])
    target = next(row for row in rows if row["asset_id"] == ASSET_ID)
    target.update({
        "asset_class": "implementation_pack",
        "title": TITLE,
        "country_scope": "UAE",
        "domain": "PLN|MKT|DAT|COM|ENG",
        "sector_scope": "GENERAL|DC|DCL|AP|RLT|HC|CMR|INF|IND",
        "revision": ISSUE,
        "status": "stakeholder_review",
        "classification": "internal_strategic",
        "owner_role": "Project Falcon Programme Director",
        "custodian_role": "Programme Management / Document Control",
        "work_package_id": "",
        "issue_date": CONTROL_DATE,
        "effective_date": "",
        "evidence_cutoff": EVIDENCE_CUTOFF,
        "review_due": REVIEW_DUE,
        "language": "en-AU",
        "source_register": str((p["registers"] / "source_register.csv").relative_to(p["root"])),
        "parent_assets": "PF-GLB-GOV-MDR-0001|PF-GLB-EA-EOM-0001|PF-GLB-EA-EKAM-0001|PF-GLB-EA-EDSM-0001|PF-GLB-EA-PWBS-0001|PF-GLB-GOV-MDR-0002|PF-UAE-MKT-OUT-0001",
        "downstream_assets": "Gate-M1|Business-plan-pre-feasibility",
        "supersedes": "PF-GLB-PLN-MOB-0001 Issue 0.1",
        "keywords": "Phase 1|UAE|90-day validation|HVAC|MEP|Gate M1",
        "schema_version": "PF-META-1.0",
        "approval_reference": "F0 authorised Phase 1; Issue 0.2 activation pending accountable human approval",
        "confidence": "C3",
        "markdown_path": str(p["source"].relative_to(p["root"])),
        "docx_path": str(p["docx"].relative_to(p["root"])),
        "pdf_path": str(p["pdf"].relative_to(p["root"])),
        "xlsx_path": str(p["xlsx"].relative_to(p["root"])),
        "sidecar_path": str(p["sidecar"].relative_to(p["root"])),
        "sha256_markdown": checksums["markdown"],
        "sha256_docx": checksums["docx"],
        "sha256_pdf": checksums["pdf"],
        "sha256_xlsx": checksums["xlsx"],
        "metadata_validation": "Valid",
        "last_metadata_sync": CONTROL_DATE,
        "csv_path": str((p["registers"] / "validation_action_register.csv").relative_to(p["root"])),
        "sha256_csv": checksums["csv"],
    })
    write_csv(p["asset_manifest"], rows, fields)


def update_file_manifest(p: dict[str, Path]) -> None:
    rows = read_csv(p["file_manifest"])
    fields = list(rows[0])
    generated = [
        p["source"], p["docx"], p["pdf"], p["html"], p["xlsx"], p["evidence"], p["figure"],
        *sorted(p["registers"].glob("*.csv")), p["sidecar"], p["metadata_log"],
    ]
    generated_rel = {str(path.relative_to(p["root"])) for path in generated}
    rows = [row for row in rows if row["file_name"] not in generated_rel]
    for path in generated:
        if not path.exists():
            continue
        rows.append({
            "file_name": str(path.relative_to(p["root"])),
            "extension": path.suffix,
            "size_bytes": str(path.stat().st_size),
            "sha256": sha256(path),
            "class": "Controlled asset",
            "package_issue": ISSUE,
            "updated_at": CONTROL_DATE,
        })
    rows.sort(key=lambda row: row["file_name"])
    write_csv(p["file_manifest"], rows, fields)


def update_project_controls(p: dict[str, Path]) -> None:
    state = json.loads(p["project_state"].read_text(encoding="utf-8"))
    state["as_of_date"] = CONTROL_DATE
    state["current_work"]["activity"] = "Stakeholder review and controlled activation of PF-GLB-PLN-MOB-0001 Issue 0.2, the UAE 90-day buyer, package, procurement, relationship, capability and partner validation programme before Gate M1"
    state["current_work"]["latest_controlled_asset"] = {"asset_id": ASSET_ID, "title": f"{TITLE} {ISSUE} - UAE 90-Day HVAC/MEP Market Validation Programme", "status": "stakeholder_review"}
    state["current_work"]["next_controlled_asset"] = {"asset_id": ASSET_ID, "title": f"{ISSUE} activation, evidence closure and M1-readiness recommendation", "status": "stakeholder_review"}
    manifest_rows = read_csv(p["asset_manifest"])
    status_counts: dict[str, int] = {}
    metadata_counts: dict[str, int] = {}
    for row in manifest_rows:
        status_counts[row["status"]] = status_counts.get(row["status"], 0) + 1
        metadata_counts[row["metadata_validation"].lower().replace(" ", "_")] = metadata_counts.get(row["metadata_validation"].lower().replace(" ", "_"), 0) + 1
    state["portfolio_snapshot"]["asset_status"] = status_counts
    state["portfolio_snapshot"]["metadata_status"] = metadata_counts
    state["portfolio_snapshot"]["source_relationships"] = len(read_csv(p["source_usage"]))
    state["portfolio_snapshot"]["derived_figures"] = len(read_csv(p["figure_index"]))
    state["readiness_assessment"]["priority_gaps"] = [
        "Obtain accountable human approval for programme T0 and nominate all workstream owners.",
        "Validate named buyers, packages, procurement windows, project teams and Climatech relationships across the top-20 queue.",
        "Verify Climatech sector references, accountable staff, professional eligibility, insurance and liability boundaries.",
        "Select sector-specific specialist and local partner options using controlled diligence and conflict checks.",
        "Validate fees, payment, staffing and working-capital assumptions against real packages.",
        "Close or explicitly retain all mandatory Gate M1 evidence gaps before the accountable human decision.",
    ]
    p["project_state"].write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    roadmap_rows = read_csv(p["roadmap"])
    roadmap_fields = list(roadmap_rows[0])
    for row in roadmap_rows:
        if row["asset_id"] == ASSET_ID:
            row.update({
                "title": f"{TITLE} {ISSUE} - UAE 90-Day HVAC/MEP Market Validation Programme",
                "status": "next",
                "phase": "P1 / M1 preparation",
                "depends_on": "PF-UAE-MKT-OUT-0001 Issue 0.2 and F0-authorised Phase 1 controls",
                "next_action": "Complete stakeholder review, approve T0 and owners, then execute the controlled 90-day evidence-closure programme; no external action or Phase 2 release without accountable human authority",
            })
        if row["asset_id"] == "PF-UAE-MKT-OUT-0001" and "Issue 0.2" in row["title"]:
            row["status"] = "stakeholder_review"
            row["next_action"] = "Use PF-GLB-PLN-MOB-0001 Issue 0.2 to complete the controlled 90-day validation programme and submit an evidence-based recommendation to the accountable human Gate M1 authority"
    write_csv(p["roadmap"], roadmap_rows, roadmap_fields)

    readme = p["readme"].read_text(encoding="utf-8")
    readme = readme.replace(
        "| Latest controlled asset | `PF-UAE-MKT-OUT-0001` Issue 0.2 active-scope market outlook and opportunity synthesis; PWR is conditional support and WAT/PML are reference-only |",
        "| Latest controlled asset | `PF-GLB-PLN-MOB-0001` Issue 0.2 UAE 90-day HVAC/MEP market validation programme; `PF-UAE-MKT-OUT-0001` Issue 0.2 remains the governing market-decision input |",
    )
    readme = readme.replace(
        "| Next controlled activity | Stakeholder review and the controlled 90-day buyer, package, relationship, capability and partner validation programme before the accountable human Gate M1 decision |",
        "| Next controlled activity | Review and approve programme T0 and owners, then execute buyer, package, procurement, relationship, capability and partner evidence closure under `PF-GLB-PLN-MOB-0001` Issue 0.2 before Gate M1 |",
    )
    marker = "The machine-readable programme position is maintained"
    addition = "`PF-GLB-PLN-MOB-0001` Issue 0.2 converts the existing UAE top-20 validation queue into a controlled relative 90-day execution plan. It introduces no new external research and does not activate outreach, qualification, bidding, business-plan feasibility or turnkey delivery.\n\n"
    if addition.strip() not in readme:
        readme = readme.replace(marker, addition + marker)
    p["readme"].write_text(readme, encoding="utf-8")

    changelog = p["changelog"].read_text(encoding="utf-8")
    entry = f"""## {CONTROL_DATE} - Phase 1 UAE 90-day validation programme Issue 0.2

### Added

- Issued `{ASSET_ID}` Issue 0.2 for stakeholder review as the controlled UAE 90-day buyer, package, procurement, relationship, capability, partner and Gate M1 assurance programme.
- Added a top-20 validation-action register, seven governed workstreams, evidence requirements, weekly cadence, decision checkpoints, risks and Gate M1 readiness criteria in aligned CSV, XLSX, Markdown, HTML, DOCX and PDF forms.
- Added one controlled 90-day sequence figure and an evidence pack using 39 inherited programme sources.

### Binding controls

- Programme T0, external outreach, qualification changes, credential use, partner commitments and Gate M1 remain accountable human decisions.
- Business-plan feasibility and turnkey delivery remain on HOLD.
- The package retains the 2026-07-24 evidence cut-off and introduces no new external research.

### Control note

- Issue 0.2 supersedes Issue 0.1 for operational mobilisation control; Issue 0.1 remains retained as controlled history.

"""
    if entry not in changelog:
        changelog = changelog.replace("# Project Falcon Change Log\n\n", "# Project Falcon Change Log\n\n" + entry)
    p["changelog"].write_text(changelog, encoding="utf-8")

    portal = p["portal"].read_text(encoding="utf-8")
    portal = portal.replace('<div class="metric">770</div><div>source relationships</div>', f'<div class="metric">{len(read_csv(p["source_usage"]))}</div><div>source relationships</div>')
    portal = portal.replace('<div class="metric">77</div><div>derived figures</div>', f'<div class="metric">{len(read_csv(p["figure_index"]))}</div><div>derived figures</div>')
    portal = portal.replace(
        "Business-plan feasibility, bidding, investment and turnkey delivery remain on HOLD pending the 90-day validation programme and accountable human Gate M1 review.",
        "PF-GLB-PLN-MOB-0001 Issue 0.2 now controls that 90-day programme for stakeholder review. Business-plan feasibility, bidding, investment and turnkey delivery remain on HOLD pending evidence closure and accountable human Gate M1 review.",
    )
    new_section = '<h2>90-day validation programme</h2><div class="grid"><a class="card" href="PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_and_Intelligence_Register_Package_Issue_0.2.html"><strong>PF-GLB-PLN-MOB-0001 · Issue 0.2</strong><br>UAE 90-Day HVAC/MEP Market Validation Programme<br><small>buyer · package · procurement · relationship · capability · partner · Gate M1 assurance</small></a></div>\n'
    anchor = "<h2>Programme position</h2>"
    if new_section not in portal:
        portal = portal.replace(anchor, new_section + anchor)
    portal = portal.replace(
        "<tr><td>Latest controlled asset</td><td>PF-UAE-MKT-OUT-0001 Issue 0.2 · 32 core-active signals · PWR conditional · WAT/PML reference-only</td></tr>",
        "<tr><td>Latest controlled asset</td><td>PF-GLB-PLN-MOB-0001 Issue 0.2 · UAE 90-day validation programme · stakeholder review</td></tr>",
    )
    portal = portal.replace(
        "<tr><td>Next controlled activity</td><td>Stakeholder review and the controlled 90-day buyer, package, procurement, relationship, capability and partner validation programme before Gate M1</td></tr>",
        "<tr><td>Next controlled activity</td><td>Approve T0 and owners, execute controlled evidence closure, then submit the readiness recommendation to the accountable human Gate M1 authority</td></tr>",
    )
    p["portal"].write_text(portal, encoding="utf-8")


def write_metadata_log(p: dict[str, Path], model: dict[str, Any], checksums: dict[str, str]) -> None:
    text = f"""# {ASSET_ID} metadata validation

- Schema: PF-META-1.0
- Issue: {ISSUE}
- Status: stakeholder_review
- Evidence cut-off: {EVIDENCE_CUTOFF}
- Control-update date: {CONTROL_DATE}
- Asset identity: existing MDR-controlled identifier; no new Gate M1 identifier created
- Required file paths: present
- Checksums: regenerated for Markdown, HTML, DOCX, PDF, XLSX and primary CSV
- Source lineage: {len(model['programme_source_ids'])} inherited programme sources mapped to unique local source IDs; master manifest and source-usage map updated
- Claims control: {len(model['claims'])} claims use one allowed claim type and all mandatory fields
- Opportunity control: zero top-20 live-procurement records and zero confirmed relationships; no Pursuit candidate labels
- Scope control: eight core-active sectors; PWR conditional; WAT/PML reference-only and absent from the validation queue
- Publication alignment: Markdown, HTML, DOCX and PDF use the same substantive sections
- Workbook: artifact-tool generated XLSX with formula-backed dashboard and aligned registers
- Non-authorisation: T0, outreach, opportunity qualification, credentials, partner commitments, bidding, Gate M1, business-plan feasibility and turnkey delivery remain human-controlled
- Checksum summary: {json.dumps(checksums, sort_keys=True)}
- Result: metadata and controlled-package checks valid for stakeholder review, subject to repository validation and visual QA evidence
"""
    p["metadata_log"].parent.mkdir(parents=True, exist_ok=True)
    p["metadata_log"].write_text(text, encoding="utf-8")


def finalize(root: Path) -> None:
    p = paths(root)
    required = [p["source"], p["docx"], p["pdf"], p["html"], p["xlsx"], p["figure"], p["registers"] / "validation_action_register.csv"]
    missing = [str(path) for path in required if not path.exists()]
    if missing:
        raise SystemExit(f"Missing required outputs before finalize: {missing}")
    model = build_model(p)
    update_source_controls(model, p)
    update_figure_index(p)
    checksums = {
        "markdown": sha256(p["source"]),
        "docx": sha256(p["docx"]),
        "pdf": sha256(p["pdf"]),
        "html": sha256(p["html"]),
        "xlsx": sha256(p["xlsx"]),
        "csv": sha256(p["registers"] / "validation_action_register.csv"),
    }
    p["sidecar"].write_text(yaml_text(p, checksums), encoding="utf-8")
    update_asset_manifest(p, checksums)
    update_project_controls(p)
    write_metadata_log(p, model, checksums)
    update_file_manifest(p)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["prepare", "finalize"])
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if args.phase == "prepare":
        prepare(root)
    else:
        finalize(root)


if __name__ == "__main__":
    main()
