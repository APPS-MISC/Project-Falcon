#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(scriptDir, "..");
const registerDir = path.join(root, "00_Programme_Management/Phase_1_Mobilisation/registers/csv");
const outputPath = path.join(
  root,
  "00_Programme_Management/Phase_1_Mobilisation/registers/PF-GLB-PLN-MOB-0001_Phase_1_Mobilisation_Intelligence_Registers_Issue_0.2.xlsx",
);
const previewDir = "/private/tmp/falcon-mob-xlsx-preview";
const figurePath = path.join(
  root,
  "00_Programme_Management/Phase_1_Mobilisation/figures/PFDERV-PF-GLB-PLN-MOB-0001__figure_1_90_day_validation_sequence.png",
);

const FOREST = "#1F5A44";
const GOLD = "#C9A227";
const DARK = "#242B28";
const GREY = "#66706B";
const LIGHT_GREY = "#F2F4F3";
const PALE_GREEN = "#EAF3EE";
const PALE_GOLD = "#F7F0D5";
const WHITE = "#FFFFFF";

await fs.mkdir(path.dirname(outputPath), { recursive: true });
await fs.mkdir(previewDir, { recursive: true });

const workbook = Workbook.create();
const readMe = workbook.worksheets.add("Read Me");
const dashboard = workbook.worksheets.add("Dashboard");

const imports = [
  ["Workstreams", "workstream_register.csv"],
  ["Project Queue", "validation_action_register.csv"],
  ["Evidence", "evidence_requirements_register.csv"],
  ["Gate M1", "gate_m1_readiness_register.csv"],
  ["Cadence", "cadence_register.csv"],
  ["Risks", "risk_register.csv"],
  ["Decisions", "decision_register.csv"],
  ["Claims", "claims_register.csv"],
  ["Sources", "source_register.csv"],
];

for (const [sheetName, fileName] of imports) {
  const csvText = await fs.readFile(path.join(registerDir, fileName), "utf8");
  const imported = await Workbook.fromCSV(csvText, { sheetName });
  const importedSheet = imported.worksheets.getItem(sheetName);
  const values = importedSheet.getUsedRange(true).values;
  const sheet = workbook.worksheets.add(sheetName);
  if (values.length && values[0]?.length) {
    const lastCol = columnLetter(values[0].length - 1);
    sheet.getRange(`A1:${lastCol}${values.length}`).values = values;
  }
}

function styleTitleBand(sheet, title, subtitle) {
  sheet.showGridLines = false;
  sheet.getRange("A1:H1").merge();
  sheet.getRange("A1").values = [[title]];
  sheet.getRange("A1:H1").format = {
    fill: FOREST,
    font: { name: "Aptos", bold: true, color: WHITE, size: 18 },
    rowHeight: 34,
    verticalAlignment: "center",
  };
  sheet.getRange("A2:H2").merge();
  sheet.getRange("A2").values = [[subtitle]];
  sheet.getRange("A2:H2").format = {
    fill: PALE_GREEN,
    font: { name: "Aptos", bold: true, color: DARK, size: 10 },
    rowHeight: 26,
    verticalAlignment: "center",
  };
}

function styleSectionLabel(range) {
  range.format = {
    fill: GOLD,
    font: { name: "Aptos", bold: true, color: WHITE, size: 10 },
    verticalAlignment: "center",
  };
}

function headerIndex(values) {
  const headers = values[0] ?? [];
  const result = new Map();
  headers.forEach((value, index) => result.set(String(value), index));
  return result;
}

function columnLetter(index) {
  let number = index + 1;
  let result = "";
  while (number > 0) {
    const remainder = (number - 1) % 26;
    result = String.fromCharCode(65 + remainder) + result;
    number = Math.floor((number - 1) / 26);
  }
  return result;
}

function styleDataSheet(sheet, widths = {}) {
  sheet.showGridLines = false;
  sheet.freezePanes.freezeRows(1);
  const used = sheet.getUsedRange(true);
  const values = used.values;
  const rowCount = values.length;
  const colCount = values[0]?.length ?? 0;
  if (!rowCount || !colCount) return;
  const lastCol = columnLetter(colCount - 1);
  const full = sheet.getRange(`A1:${lastCol}${rowCount}`);
  full.format = {
    font: { name: "Aptos", size: 9, color: DARK },
    verticalAlignment: "top",
    wrapText: true,
  };
  const header = sheet.getRange(`A1:${lastCol}1`);
  header.format = {
    fill: FOREST,
    font: { name: "Aptos", bold: true, color: WHITE, size: 9 },
    rowHeight: 30,
    verticalAlignment: "center",
    wrapText: true,
    borders: { preset: "outside", style: "thin", color: FOREST },
  };
  if (rowCount > 1) {
    sheet.getRange(`A2:${lastCol}${rowCount}`).format.borders = {
      insideHorizontal: { style: "thin", color: "#D6DEDA" },
      bottom: { style: "thin", color: "#D6DEDA" },
    };
    for (let row = 3; row <= rowCount; row += 2) {
      sheet.getRange(`A${row}:${lastCol}${row}`).format.fill = LIGHT_GREY;
    }
  }
  const headers = headerIndex(values);
  for (const [name, widthPx] of Object.entries(widths)) {
    if (!headers.has(name)) continue;
    const letter = columnLetter(headers.get(name));
    sheet.getRange(`${letter}1:${letter}${rowCount}`).format.columnWidthPx = widthPx;
  }
  for (let col = 0; col < colCount; col += 1) {
    const letter = columnLetter(col);
    if (![...headers.keys()].some((key) => columnLetter(headers.get(key)) === letter && widths[key])) {
      sheet.getRange(`${letter}1:${letter}${rowCount}`).format.columnWidthPx = 120;
    }
  }
  sheet.getRange(`A1:${lastCol}${rowCount}`).format.autofitRows();

  const statusNames = ["status", "current_status", "residual_status"];
  for (const statusName of statusNames) {
    if (!headers.has(statusName) || rowCount < 2) continue;
    const letter = columnLetter(headers.get(statusName));
    const range = sheet.getRange(`${letter}2:${letter}${rowCount}`);
    range.dataValidation = {
      rule: { type: "list", values: ["Not started", "In progress", "Complete", "Open", "Closed", "Pending", "HOLD", "Accepted", "Conditional"] },
    };
    range.conditionalFormats.add("containsText", { text: "Open", format: { fill: PALE_GOLD, font: { bold: true, color: DARK } } });
    range.conditionalFormats.add("containsText", { text: "Not started", format: { fill: LIGHT_GREY, font: { color: GREY } } });
    range.conditionalFormats.add("containsText", { text: "In progress", format: { fill: PALE_GOLD, font: { bold: true, color: DARK } } });
    range.conditionalFormats.add("containsText", { text: "Complete", format: { fill: PALE_GREEN, font: { bold: true, color: FOREST } } });
    range.conditionalFormats.add("containsText", { text: "Closed", format: { fill: PALE_GREEN, font: { bold: true, color: FOREST } } });
    range.conditionalFormats.add("containsText", { text: "Pending", format: { fill: PALE_GOLD, font: { bold: true, color: DARK } } });
    range.conditionalFormats.add("containsText", { text: "HOLD", format: { fill: "#FADBD8", font: { bold: true, color: "#8A1C13" } } });
  }
}

styleTitleBand(readMe, "PF-GLB-PLN-MOB-0001 · Issue 0.2", "Phase 1 UAE 90-Day HVAC/MEP Market Validation Programme · Stakeholder review");
readMe.getRange("A4:B12").values = [
  ["Control", "Value"],
  ["Purpose", "Control buyer, package, procurement, relationship, capability and partner evidence closure before Gate M1."],
  ["Evidence cut-off", "2026-07-24; no new external research introduced."],
  ["Issue date", "2026-08-02"],
  ["Status", "Stakeholder review; T0 not activated by publication."],
  ["Core scope", "DC, DCL, AP, RLT, HC, CMR, INF and IND."],
  ["Conditional", "PWR only for direct HVAC/MEP, resilience, central-energy or data-centre relevance."],
  ["Reference-only", "WAT and PML; no refresh, prioritisation, watchlist or autonomous research."],
  ["Non-authorisation", "No outreach, pursuit, bid, credential or partner commitment, investment, Gate M1 approval, business-plan feasibility or turnkey release."],
];
readMe.getRange("A4:B4").format = { fill: FOREST, font: { name: "Aptos", bold: true, color: WHITE, size: 10 } };
readMe.getRange("A5:B12").format = { font: { name: "Aptos", size: 10, color: DARK }, wrapText: true, verticalAlignment: "top" };
readMe.getRange("A5:A12").format = { fill: LIGHT_GREY, font: { name: "Aptos", bold: true, size: 10, color: FOREST } };
readMe.getRange("A4:B12").format.borders = { preset: "inside", style: "thin", color: "#D6DEDA" };
readMe.getRange("A1:A12").format.columnWidthPx = 180;
readMe.getRange("B1:B12").format.columnWidthPx = 760;
readMe.getRange("A4:B12").format.autofitRows();

styleTitleBand(dashboard, "UAE 90-Day Validation Control Dashboard", "Formula-backed status view · evidence-gated completion · accountable human Gate M1");
dashboard.showGridLines = false;
dashboard.getRange("A4:H4").values = [["Top-20 queue", "", "", "Not started", "", "", "Gate criteria open", ""]];
dashboard.getRange("A5:H5").values = [["", "", "", "", "", "", "", ""]];
dashboard.getRange("A4:B4").merge(); dashboard.getRange("D4:E4").merge(); dashboard.getRange("G4:H4").merge();
dashboard.getRange("A5:B5").merge(); dashboard.getRange("D5:E5").merge(); dashboard.getRange("G5:H5").merge();
dashboard.getRange("A5").formulas = [["=COUNTA('Project Queue'!$A$2:$A$21)"]];
dashboard.getRange("D5").formulas = [["=COUNTIF('Project Queue'!$P$2:$P$21,\"Not started\")"]];
dashboard.getRange("G5").formulas = [["=COUNTIF('Gate M1'!$E$2:$E$13,\"Open\")"]];

dashboard.getRange("A7:H7").values = [["Live procurement", "", "", "Confirmed relationships", "", "", "Programme sources", ""]];
dashboard.getRange("A8:H8").values = [["", "", "", "", "", "", "", ""]];
dashboard.getRange("A7:B7").merge(); dashboard.getRange("D7:E7").merge(); dashboard.getRange("G7:H7").merge();
dashboard.getRange("A8:B8").merge(); dashboard.getRange("D8:E8").merge(); dashboard.getRange("G8:H8").merge();
dashboard.getRange("A8").formulas = [["=COUNTIF('Project Queue'!$L$2:$L$21,\"Yes\")"]];
dashboard.getRange("D8").formulas = [["=COUNTIF('Project Queue'!$M$2:$M$21,\"Yes\")"]];
dashboard.getRange("G8").formulas = [["=COUNTIF('Sources'!$C$2:$C$80,\"programme_source\")"]];

dashboard.getRange("A10:H10").values = [["Pursuit candidates", "", "", "Evidence items open", "", "", "Human decisions pending / hold", ""]];
dashboard.getRange("A11:H11").values = [["", "", "", "", "", "", "", ""]];
dashboard.getRange("A10:B10").merge(); dashboard.getRange("D10:E10").merge(); dashboard.getRange("G10:H10").merge();
dashboard.getRange("A11:B11").merge(); dashboard.getRange("D11:E11").merge(); dashboard.getRange("G11:H11").merge();
dashboard.getRange("A11").formulas = [["=COUNTIF('Project Queue'!$K$2:$K$21,\"Pursuit candidate\")"]];
dashboard.getRange("D11").formulas = [["=COUNTIF('Evidence'!$G$2:$G$15,\"Open\")"]];
dashboard.getRange("G11").formulas = [["=COUNTIF('Decisions'!$E$2:$E$9,\"Pending\")+COUNTIF('Decisions'!$E$2:$E$9,\"HOLD\")"]];

for (const row of [4, 7, 10]) {
  for (const range of [`A${row}:B${row}`, `D${row}:E${row}`, `G${row}:H${row}`]) {
    dashboard.getRange(range).format = { fill: FOREST, font: { name: "Aptos", bold: true, color: WHITE, size: 10 }, rowHeight: 24, verticalAlignment: "center" };
  }
}
for (const row of [5, 8, 11]) {
  for (const range of [`A${row}:B${row}`, `D${row}:E${row}`, `G${row}:H${row}`]) {
    dashboard.getRange(range).format = { fill: PALE_GREEN, font: { name: "Aptos", bold: true, color: FOREST, size: 19 }, rowHeight: 36, verticalAlignment: "center", horizontalAlignment: "center", borders: { preset: "outside", style: "thin", color: "#C9D5D0" } };
  }
}

dashboard.getRange("A13:H13").merge();
dashboard.getRange("A13").values = [["CONTROL POSITION · Validate, do not pursue. T0 and all external actions require accountable human approval. Business-plan feasibility and turnkey delivery remain on HOLD."]];
dashboard.getRange("A13:H13").format = { fill: PALE_GOLD, font: { name: "Aptos", bold: true, color: DARK, size: 10 }, wrapText: true, rowHeight: 40, verticalAlignment: "center" };

const figureBytes = await fs.readFile(figurePath);
const figureData = `data:image/png;base64,${figureBytes.toString("base64")}`;
dashboard.images.add({
  dataUrl: figureData,
  anchor: { from: { row: 14, col: 0 }, extent: { widthPx: 1060, heightPx: 600 } },
});
for (const col of ["A", "B", "C", "D", "E", "F", "G", "H"]) dashboard.getRange(`${col}1:${col}32`).format.columnWidthPx = 132;

styleDataSheet(workbook.worksheets.getItem("Workstreams"), {
  workstream_id: 105, workstream: 150, objective: 260, days_0_30: 220, days_31_60: 220, days_61_90: 220, accountable_owner: 210, acceptance_evidence: 260, hold_point: 250,
});
styleDataSheet(workbook.worksheets.getItem("Project Queue"), {
  rank: 60, active_project_id: 100, sector_code: 70, project_or_signal: 300, lead_organisation: 190, stage: 200, target_window: 100, accountable_owner: 210, market_priority_score: 90, access_readiness_score: 90, current_qualification_status: 130, live_procurement_evidence: 95, confirmed_relationship: 95, next_validation_action: 300, required_output: 300, status: 100, source_refs: 170, programme_source_ids: 230, upstream_source_refs: 170, limitation: 320,
});
styleDataSheet(workbook.worksheets.getItem("Evidence"), {
  requirement_id: 110, evidence_domain: 150, minimum_acceptance: 310, acceptable_evidence: 300, workstream: 150, criticality: 95, current_status: 100, accountable_owner: 220, limitation: 300,
});
styleDataSheet(workbook.worksheets.getItem("Gate M1"), {
  criterion_id: 110, criterion: 160, acceptance_threshold: 360, mandatory: 95, current_status: 100, accountable_owner: 210, acceptance_evidence: 210, decision_effect: 250,
});
styleDataSheet(workbook.worksheets.getItem("Cadence"), {
  review_id: 100, relative_week: 90, focus: 280, required_attendees: 240, mandatory_inputs: 260, controlled_output: 260, escalation_rule: 300,
});
styleDataSheet(workbook.worksheets.getItem("Risks"), {
  risk_id: 105, risk: 270, inherent_rating: 100, control: 330, accountable_owner: 220, residual_status: 105, review_trigger: 310,
});
styleDataSheet(workbook.worksheets.getItem("Decisions"), {
  decision_id: 110, decision: 290, decision_authority: 230, required_timing: 150, current_status: 100, minimum_basis: 350,
});
styleDataSheet(workbook.worksheets.getItem("Claims"), {
  claim_id: 110, claim: 390, claim_type: 110, source_refs: 180, transformation_logic: 340, as_of_date: 105, confidence: 95, confidence_basis: 300, limitation: 330, review_status: 120, accountable_owner: 220,
});
styleDataSheet(workbook.worksheets.getItem("Sources"), {
  local_source_id: 110, reference_id: 150, reference_type: 125, title: 360, publisher_or_owner: 260, reference_date: 120, source_tier: 90, canonical_path_or_url: 460, controlled_use: 330, review_trigger: 340, confidence: 90,
});

for (const sheetName of ["Read Me", "Dashboard", ...imports.map(([name]) => name)]) {
  const image = await workbook.render({ sheetName, autoCrop: "all", scale: 1, format: "png" });
  const fileName = sheetName.toLowerCase().replaceAll(" ", "_").replaceAll("/", "_") + ".png";
  await fs.writeFile(path.join(previewDir, fileName), new Uint8Array(await image.arrayBuffer()));
}

const summary = await workbook.inspect({
  kind: "workbook,sheet,formula",
  maxChars: 8000,
  tableMaxRows: 6,
  tableMaxCols: 8,
  options: { maxResults: 80 },
});
await fs.writeFile(path.join(previewDir, "workbook_inspect.txt"), summary.ndjson ?? String(summary), "utf8");

const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 100 },
  maxChars: 4000,
});
await fs.writeFile(path.join(previewDir, "formula_error_scan.txt"), errors.ndjson ?? String(errors), "utf8");

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(outputPath);

console.log(`Saved ${outputPath}`);
console.log(`Rendered previews to ${previewDir}`);
