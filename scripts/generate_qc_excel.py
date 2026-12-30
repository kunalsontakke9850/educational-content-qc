#!/usr/bin/env python3
"""
Generate a formatted, multi-sheet Excel (.xlsx) QC Issue Report from a JSON payload.

Usage:
    python scripts/generate_qc_excel.py --input issues.json --output report.xlsx

Requires:
    openpyxl (pip install openpyxl)
"""

import argparse
import json
import sys
from datetime import date
from pathlib import Path

try:
    import openpyxl
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    sys.exit("Error: openpyxl is required. Install with: pip install openpyxl")


SEVERITIES = ("Critical", "High", "Medium", "Low")

SEV_COLORS = {
    "Critical": ("FEE2E2", "991B1B"),
    "High":     ("FFEDD5", "9A3412"),
    "Medium":   ("FEF3C7", "92400E"),
    "Low":      ("E2E8F0", "334155"),
}

STATUS_COLORS = {
    "Passed":         ("DCFCE7", "166534"),
    "Failed":         ("FEE2E2", "991B1B"),
    "Not applicable": ("E2E8F0", "475569"),
    "Unverifiable":   ("FEF3C7", "92400E"),
}

NAVY = "1B365D"
DARK = "0F172A"
SLATE = "475569"
ZEBRA = "F8FAFC"
BORDER_COLOR = "CBD5E1"

thin_side = Side(border_style="thin", color=BORDER_COLOR)
header_bottom = Side(border_style="medium", color=NAVY)
CELL_BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
HDR_BORDER = Border(left=thin_side, right=thin_side, top=thin_side, bottom=header_bottom)


def style_header_row(ws, row_idx, headers, fill_hex=NAVY):
    fill = PatternFill("solid", fgColor=fill_hex)
    font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for col_idx, text in enumerate(headers, 1):
        c = ws.cell(row=row_idx, column=col_idx, value=text)
        c.fill = fill
        c.font = font
        c.alignment = align
        c.border = HDR_BORDER
    ws.row_dimensions[row_idx].height = 28


def estimate_row_height(values, col_widths, min_h=22, line_h=14.5):
    max_lines = 1
    for val, w in zip(values, col_widths):
        if val is None:
            continue
        s = str(val)
        usable = max(8, int(w * 1.15))
        lines = 0
        for part in s.split("\n"):
            lines += max(1, (len(part) + usable - 1) // usable)
        if lines > max_lines:
            max_lines = lines
    return min(220, max(min_h, max_lines * line_h + 8))


def build_report(data: dict, output_path: Path):
    meta = data.get("metadata", {})
    issues = data.get("issues", [])
    checklist = data.get("checklist", [])
    notes = data.get("notes", [])

    wb = openpyxl.Workbook()

    # ------------------------------------------------------------------
    # Sheet 1: Summary (KPI Dashboard with LIVE Excel formulas)
    # ------------------------------------------------------------------
    ws_sum = wb.active
    ws_sum.title = "Summary"
    ws_sum.views.sheetView[0].showGridLines = False

    ws_sum.merge_cells("A1:G1")
    t = ws_sum["A1"]
    t.value = meta.get("title", "Educational Content QC — Issue Report")
    t.font = Font(name="Calibri", size=18, bold=True, color=NAVY)
    t.alignment = Alignment(horizontal="left", vertical="center")
    ws_sum.row_dimensions[1].height = 34

    ws_sum.merge_cells("A2:G2")
    sub = ws_sum["A2"]
    sub.value = f"{meta.get('workflow', 'Workflow A/B')}  |  Date: {meta.get('date', date.today().isoformat())}  |  Source: {meta.get('source_file', 'N/A')}"
    sub.font = Font(name="Calibri", size=11, italic=True, color=SLATE)
    ws_sum.row_dimensions[2].height = 20

    # Metadata block
    meta_rows = [
        ("Project", meta.get("project", "—")),
        ("Workflow", meta.get("workflow", "—")),
        ("Source File(s)", meta.get("source_file", "—")),
        ("Standards Applied", meta.get("standards", "Global Standards + advisory MIT skills")),
        ("Report Date", meta.get("date", date.today().isoformat())),
        ("Scope / Exclusions", meta.get("scope", "All supplied items inspected")),
    ]
    style_header_row(ws_sum, 4, ["Report Field", "Details"], fill_hex=SLATE)
    ws_sum.merge_cells("B4:G4")
    for idx, (k, v) in enumerate(meta_rows, 5):
        ws_sum.cell(idx, 1, k).font = Font(name="Calibri", size=10, bold=True, color=DARK)
        ws_sum.cell(idx, 1).fill = PatternFill("solid", fgColor=ZEBRA if idx % 2 else "FFFFFF")
        ws_sum.cell(idx, 1).border = CELL_BORDER
        ws_sum.merge_cells(start_row=idx, start_column=2, end_row=idx, end_column=7)
        vc = ws_sum.cell(idx, 2, v)
        vc.font = Font(name="Calibri", size=10, color=DARK)
        vc.alignment = Alignment(wrap_text=True, vertical="center")
        vc.fill = PatternFill("solid", fgColor=ZEBRA if idx % 2 else "FFFFFF")
        for col in range(2, 8):
            ws_sum.cell(idx, col).border = CELL_BORDER
        ws_sum.row_dimensions[idx].height = 22

    # Issue Severity Breakdown (live formulas referencing 'QC Issues')
    last_issue_row = max(2, len(issues) + 1)
    sev_start = 13
    ws_sum.merge_cells(f"A{sev_start - 1}:G{sev_start - 1}")
    sec1 = ws_sum.cell(sev_start - 1, 1, "Issue Counts by Severity (Live Formulas)")
    sec1.font = Font(name="Calibri", size=13, bold=True, color=NAVY)
    ws_sum.row_dimensions[sev_start - 1].height = 26

    style_header_row(ws_sum, sev_start, ["Severity", "Count", "% of Total", "Meaning"], fill_hex=DARK)
    ws_sum.merge_cells(start_row=sev_start, start_column=4, end_row=sev_start, end_column=7)

    sev_meanings = {
        "Critical": "Factual/assessment invalidity, wrong answer/tool/value, scenario mismatch, duplicate pair, or release blocker.",
        "High":     "Major logical/step error, missing required element, leaked prompt text, or serious standards breach.",
        "Medium":   "Localized clarity, formatting, metadata, or sequence issue requiring correction.",
        "Low":      "Minor typo, spacing, casing, or punctuation polish item.",
    }
    for i, sev in enumerate(SEVERITIES):
        r = sev_start + 1 + i
        bg, fg = SEV_COLORS[sev]
        c_sev = ws_sum.cell(r, 1, sev)
        c_sev.fill = PatternFill("solid", fgColor=bg)
        c_sev.font = Font(name="Calibri", size=10, bold=True, color=fg)
        c_sev.alignment = Alignment(horizontal="center", vertical="center")
        c_sev.border = CELL_BORDER

        c_cnt = ws_sum.cell(r, 2, f"=COUNTIF('QC Issues'!$G$2:$G${last_issue_row},A{r})")
        c_cnt.font = Font(name="Calibri", size=11, bold=True, color=DARK)
        c_cnt.alignment = Alignment(horizontal="center", vertical="center")
        c_cnt.border = CELL_BORDER

        c_pct = ws_sum.cell(r, 3, f"=IF($B${sev_start+5}=0,0,B{r}/$B${sev_start+5})")
        c_pct.number_format = "0.0%"
        c_pct.alignment = Alignment(horizontal="center", vertical="center")
        c_pct.border = CELL_BORDER

        ws_sum.merge_cells(start_row=r, start_column=4, end_row=r, end_column=7)
        c_desc = ws_sum.cell(r, 4, sev_meanings[sev])
        c_desc.font = Font(name="Calibri", size=10, color=SLATE)
        c_desc.alignment = Alignment(wrap_text=True, vertical="center")
        for col in range(4, 8):
            ws_sum.cell(r, col).border = CELL_BORDER
        ws_sum.row_dimensions[r].height = 24

    tr = sev_start + 5
    ws_sum.cell(tr, 1, "TOTAL").font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    ws_sum.cell(tr, 1).alignment = Alignment(horizontal="center", vertical="center")
    ws_sum.cell(tr, 1).fill = PatternFill("solid", fgColor="E2E8F0")
    ws_sum.cell(tr, 1).border = HDR_BORDER
    tc = ws_sum.cell(tr, 2, f"=SUM(B{sev_start+1}:B{sev_start+4})")
    tc.font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    tc.alignment = Alignment(horizontal="center", vertical="center")
    tc.fill = PatternFill("solid", fgColor="E2E8F0")
    tc.border = HDR_BORDER
    tp = ws_sum.cell(tr, 3, f"=IF(B{tr}=0,0,SUM(C{sev_start+1}:C{sev_start+4}))")
    tp.number_format = "0.0%"
    tp.font = Font(name="Calibri", size=11, bold=True, color=NAVY)
    tp.alignment = Alignment(horizontal="center", vertical="center")
    tp.fill = PatternFill("solid", fgColor="E2E8F0")
    tp.border = HDR_BORDER
    ws_sum.merge_cells(start_row=tr, start_column=4, end_row=tr, end_column=7)
    ws_sum.cell(tr, 4, "See 'QC Issues' tab for full numbered, filterable defect log.").fill = PatternFill("solid", fgColor="E2E8F0")
    ws_sum.cell(tr, 4).font = Font(name="Calibri", size=10, italic=True, color=NAVY)
    for col in range(4, 8):
        ws_sum.cell(tr, col).border = HDR_BORDER
    ws_sum.row_dimensions[tr].height = 24

    # Breakdown by Writer / Owner
    owners = sorted({str(it.get("owner") or "Unassigned").strip() for it in issues}) or ["Unassigned"]
    ow_start = tr + 3
    ws_sum.merge_cells(f"A{ow_start - 1}:G{ow_start - 1}")
    sec2 = ws_sum.cell(ow_start - 1, 1, "Issue Counts by Writer / Owner (Live Formulas)")
    sec2.font = Font(name="Calibri", size=13, bold=True, color=NAVY)
    ws_sum.row_dimensions[ow_start - 1].height = 26

    style_header_row(ws_sum, ow_start, ["Writer / Owner", "Critical", "High", "Medium", "Low", "Total", "Open Items"], fill_hex=NAVY)
    for idx, owner in enumerate(owners):
        r = ow_start + 1 + idx
        bg = ZEBRA if idx % 2 else "FFFFFF"
        c1 = ws_sum.cell(r, 1, owner)
        c1.font = Font(name="Calibri", size=10, bold=True, color=DARK)
        c1.fill = PatternFill("solid", fgColor=bg)
        c1.border = CELL_BORDER
        for si, sev in enumerate(SEVERITIES, 2):
            cs = ws_sum.cell(r, si, f"=COUNTIFS('QC Issues'!$E$2:$E${last_issue_row},$A{r},'QC Issues'!$G$2:$G${last_issue_row},\"{sev}\")")
            cs.alignment = Alignment(horizontal="center", vertical="center")
            cs.fill = PatternFill("solid", fgColor=bg)
            cs.border = CELL_BORDER
        ct = ws_sum.cell(r, 6, f"=SUM(B{r}:E{r})")
        ct.font = Font(name="Calibri", size=10, bold=True, color=NAVY)
        ct.alignment = Alignment(horizontal="center", vertical="center")
        ct.fill = PatternFill("solid", fgColor=bg)
        ct.border = CELL_BORDER
        co = ws_sum.cell(r, 7, f"=COUNTIFS('QC Issues'!$E$2:$E${last_issue_row},$A{r},'QC Issues'!$M$2:$M${last_issue_row},\"Open\")")
        co.alignment = Alignment(horizontal="center", vertical="center")
        co.fill = PatternFill("solid", fgColor=bg)
        co.border = CELL_BORDER
        ws_sum.row_dimensions[r].height = 22

    sum_widths = [26, 13, 13, 13, 13, 13, 14]
    for i, w in enumerate(sum_widths, 1):
        ws_sum.column_dimensions[get_column_letter(i)].width = w

    # ------------------------------------------------------------------
    # Sheet 2: QC Issues (Numbered, Filterable, Color-Coded)
    # ------------------------------------------------------------------
    ws_iss = wb.create_sheet("QC Issues")
    headers = [
        "Issue #", "File / Sheet", "Row / Line", "Column / Anchor",
        "Writer / Owner", "Workflow", "Severity", "Category",
        "Issue & Verbatim Evidence", "Rule / Skill Basis",
        "Recommended Fix", "Verification Status", "QC Status"
    ]
    col_widths = [9, 20, 12, 16, 15, 16, 11, 22, 46, 26, 38, 16, 12]
    style_header_row(ws_iss, 1, headers, fill_hex=NAVY)

    for idx, it in enumerate(issues, 1):
        r = idx + 1
        sev = str(it.get("severity", "Medium")).strip().capitalize()
        if sev not in SEV_COLORS:
            sev = "Medium"
        vals = [
            it.get("id", idx),
            it.get("file_or_sheet", ""),
            it.get("row_or_line", ""),
            it.get("column_or_anchor", ""),
            it.get("owner", "Unassigned"),
            it.get("workflow", meta.get("workflow", "")),
            sev,
            it.get("category", ""),
            it.get("description", ""),
            it.get("rule_basis", ""),
            it.get("recommended_fix", ""),
            it.get("verification_status", "Verified"),
            it.get("qc_status", "Open"),
        ]
        base_bg = ZEBRA if idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(vals, 1):
            c = ws_iss.cell(row=r, column=c_idx, value=val)
            c.border = CELL_BORDER
            if c_idx == 7:
                sbg, sfg = SEV_COLORS[sev]
                c.fill = PatternFill("solid", fgColor=sbg)
                c.font = Font(name="Calibri", size=10, bold=True, color=sfg)
                c.alignment = Alignment(horizontal="center", vertical="center")
            elif c_idx in (1, 6, 12, 13):
                c.fill = PatternFill("solid", fgColor=base_bg)
                c.font = Font(name="Calibri", size=10, bold=(c_idx == 1), color=NAVY if c_idx == 1 else DARK)
                c.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
            else:
                c.fill = PatternFill("solid", fgColor=base_bg)
                c.font = Font(name="Calibri", size=10, bold=(c_idx in (3, 4)), color=DARK)
                c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        ws_iss.row_dimensions[r].height = estimate_row_height(vals, col_widths)

    for i, w in enumerate(col_widths, 1):
        ws_iss.column_dimensions[get_column_letter(i)].width = w
    ws_iss.freeze_panes = "A2"
    ws_iss.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{max(1, len(issues) + 1)}"

    # ------------------------------------------------------------------
    # Sheet 3: Checklist (Requirement Compliance)
    # ------------------------------------------------------------------
    ws_chk = wb.create_sheet("Checklist")
    chk_headers = ["Rule ID", "Source Standard", "Requirement Summary", "Status", "Notes / Anchors"]
    chk_widths = [14, 28, 46, 18, 40]
    style_header_row(ws_chk, 1, chk_headers, fill_hex=DARK)
    for idx, ch in enumerate(checklist, 1):
        r = idx + 1
        st = str(ch.get("status", "Unverifiable")).strip()
        vals = [ch.get("rule_id", ""), ch.get("source", ""), ch.get("requirement", ""), st, ch.get("notes", "")]
        base_bg = ZEBRA if idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(vals, 1):
            c = ws_chk.cell(r, c_idx, val)
            c.border = CELL_BORDER
            if c_idx == 4 and st in STATUS_COLORS:
                sbg, sfg = STATUS_COLORS[st]
                c.fill = PatternFill("solid", fgColor=sbg)
                c.font = Font(name="Calibri", size=10, bold=True, color=sfg)
                c.alignment = Alignment(horizontal="center", vertical="center")
            else:
                c.fill = PatternFill("solid", fgColor=base_bg)
                c.font = Font(name="Calibri", size=10, bold=(c_idx == 1), color=DARK)
                c.alignment = Alignment(horizontal="left", vertical="top", wrap_text=True)
        ws_chk.row_dimensions[r].height = estimate_row_height(vals, chk_widths)
    for i, w in enumerate(chk_widths, 1):
        ws_chk.column_dimensions[get_column_letter(i)].width = w
    ws_chk.freeze_panes = "A2"
    ws_chk.auto_filter.ref = f"A1:E{max(1, len(checklist) + 1)}"

    # ------------------------------------------------------------------
    # Sheet 4: Notes & Scope
    # ------------------------------------------------------------------
    ws_n = wb.create_sheet("Notes & Scope")
    style_header_row(ws_n, 1, ["Topic", "Details"], fill_hex=SLATE)
    n_widths = [28, 92]
    all_notes = notes or [
        {"topic": "Limitations", "details": "Mark UI/transcript claims without live software or video transcripts as [VERIFY]."},
        {"topic": "Confidentiality", "details": "Do not commit confidential client files or generated QC reports to public repositories."},
    ]
    for idx, n in enumerate(all_notes, 1):
        r = idx + 1
        bg = ZEBRA if idx % 2 == 0 else "FFFFFF"
        c1 = ws_n.cell(r, 1, n.get("topic", ""))
        c2 = ws_n.cell(r, 2, n.get("details", ""))
        c1.font = Font(name="Calibri", size=10, bold=True, color=NAVY)
        c2.font = Font(name="Calibri", size=10, color=DARK)
        c1.fill = PatternFill("solid", fgColor=bg)
        c2.fill = PatternFill("solid", fgColor=bg)
        c1.alignment = Alignment(vertical="top", wrap_text=True)
        c2.alignment = Alignment(vertical="top", wrap_text=True)
        c1.border = CELL_BORDER
        c2.border = CELL_BORDER
        ws_n.row_dimensions[r].height = estimate_row_height([c1.value, c2.value], n_widths)
    for i, w in enumerate(n_widths, 1):
        ws_n.column_dimensions[get_column_letter(i)].width = w
    ws_n.freeze_panes = "A2"

    # Print setup (landscape fit-to-width)
    for ws in (ws_sum, ws_iss, ws_chk, ws_n):
        ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    print(f"Generated QC Excel report: {output_path} ({output_path.stat().st_size:,} bytes, {len(issues)} issues)")


def main():
    parser = argparse.ArgumentParser(description="Generate a styled Excel (.xlsx) QC issue report from JSON.")
    parser.add_argument("--input", required=True, help="Path to input JSON file")
    parser.add_argument("--output", required=True, help="Path to output .xlsx file")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        sys.exit(f"Input file not found: {in_path}")
    data = json.loads(in_path.read_text(encoding="utf-8"))
    build_report(data, Path(args.output))


if __name__ == "__main__":
    main()
