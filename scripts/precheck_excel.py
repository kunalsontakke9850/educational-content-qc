#!/usr/bin/env python3
"""
Fast automated pre-check scanner for Interactivity Question Bank Excel (.xlsx) files.
Catches mechanical defects before deep AI/SME review and outputs structured JSON findings.

Usage:
    python scripts/precheck_excel.py --input path/to/questions.xlsx --sheet "Interactivity Questions" --output precheck.json
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("Error: openpyxl is required. Install with: pip install openpyxl")


def detect_column(headers: dict[int, str], keywords: list[str]) -> int | None:
    for col_idx, name in headers.items():
        low = name.lower()
        if any(k in low for k in keywords):
            return col_idx
    return None


def main():
    parser = argparse.ArgumentParser(description="Automated pre-check for Excel interactivity question banks.")
    parser.add_argument("--input", required=True, help="Path to input .xlsx workbook")
    parser.add_argument("--sheet", default=None, help="Sheet name (defaults to 'Interactivity Questions' or active)")
    parser.add_argument("--writers", default=None, help="Comma-separated writer names to filter (optional)")
    parser.add_argument("--output", default=None, help="Optional JSON output path")
    args = parser.parse_args()

    xlsx = Path(args.input)
    if not xlsx.exists():
        sys.exit(f"File not found: {xlsx}")

    wb = openpyxl.load_workbook(xlsx, data_only=True)
    if args.sheet and args.sheet in wb.sheetnames:
        ws = wb[args.sheet]
    elif "Interactivity Questions" in wb.sheetnames:
        ws = wb["Interactivity Questions"]
    else:
        ws = wb.active

    # Locate header row (first 5 rows matching 'writer' or 'question')
    hdr_row = 1
    headers = {}
    for r in range(1, min(6, ws.max_row + 1)):
        row_map = {c: str(ws.cell(r, c).value).strip() for c in range(1, ws.max_column + 1) if ws.cell(r, c).value is not None}
        joined = " ".join(row_map.values()).lower()
        if "question" in joined or "writer" in joined:
            hdr_row = r
            headers = row_map
            break

    c_id = detect_column(headers, ["file name", "session &", "question id"]) or 3
    c_topic = detect_column(headers, ["topic"]) or 4
    c_sub = detect_column(headers, ["sub topic", "subtopic", "sub-topic"]) or 5
    c_writer = detect_column(headers, ["writer", "author", "owner"]) or 6
    c_q = detect_column(headers, ["questions", "question"]) or 7
    c_scen = detect_column(headers, ["new style", "scenario"]) or 8
    c_type = detect_column(headers, ["theory or practical", "kc type", "type"]) or 9

    allowed_writers = None
    if args.writers:
        allowed_writers = {w.strip().lower() for w in args.writers.split(",") if w.strip()}

    # Build merged-cell lookup
    merged_map = {}
    for rng in ws.merged_cells.ranges:
        val = ws.cell(rng.min_row, rng.min_col).value
        for rr in range(rng.min_row, rng.max_row + 1):
            for cc in range(rng.min_col, rng.max_col + 1):
                merged_map[(rr, cc)] = val

    def cell_val(r: int, c: int, use_merge: bool = False) -> str:
        v = ws.cell(r, c).value
        if v is None and use_merge:
            v = merged_map.get((r, c))
        return "" if v is None else str(v).strip()

    findings = []
    seen_ids = defaultdict(list)
    row_count = 0
    tf_rows = []
    writer_counts = Counter()

    def add(row: int, col: str, writer: str, sev: str, cat: str, desc: str, rule: str, fix: str):
        findings.append({
            "id": len(findings) + 1,
            "file_or_sheet": ws.title,
            "row_or_line": f"Row {row}",
            "column_or_anchor": col,
            "owner": writer or "Unassigned",
            "workflow": "Workflow B (Interactivity Generation & QC)",
            "severity": sev,
            "category": cat,
            "description": desc,
            "rule_basis": rule,
            "recommended_fix": fix,
            "verification_status": "Verified (Automated)",
            "qc_status": "Open",
        })

    for r in range(hdr_row + 1, ws.max_row + 1):
        q = cell_val(r, c_q)
        s = cell_val(r, c_scen)
        if not q and not s:
            continue
        writer = cell_val(r, c_writer, use_merge=True)
        if allowed_writers and writer.lower() not in allowed_writers:
            continue
        row_count += 1
        writer_counts[writer or "Unassigned"] += 1

        qid = cell_val(r, c_id)
        if qid:
            seen_ids[qid].append((r, writer))

        # Blank metadata checks
        if not cell_val(r, c_sub, use_merge=True):
            add(r, openpyxl.utils.get_column_letter(c_sub), writer, "Medium", "Blank metadata", "Sub Topic cell is blank.", "GI-KC-20; PROJ-KC-08", "Populate Sub Topic.")
        tval = cell_val(r, c_type, use_merge=True)
        if tval.lower() == "thoery":
            add(r, openpyxl.utils.get_column_letter(c_type), writer, "Low", "Typo", "Misspelled 'Thoery' instead of 'Theory'.", "GI-KC-22", "Fix spelling to 'Theory'.")

        # Missing final period in scenario
        if s and s[-1] not in ".!?:\"'”’":
            add(r, openpyxl.utils.get_column_letter(c_scen), writer, "Low", "Missing end period", "Scenario text omits a trailing period.", "PROJ-KC-05; GI-KC-22", "Add trailing period.")

        # UK 'colour/colours' / 'centre'
        uk_hits = re.findall(r"\b(?:colours?|centre)\b", f"{q}\n{s}", re.I)
        if uk_hits:
            add(r, f"{openpyxl.utils.get_column_letter(c_q)}/{openpyxl.utils.get_column_letter(c_scen)}", writer, "Low", "US/UK spelling", f"Found UK spelling ({', '.join(sorted(set(uk_hits)))}); standardize on US 'color'/'center'.", "PROJ-KC-03; GI-KC-22", "Replace with US spelling.")

        # Missing-space color* typos
        sp_hits = re.findall(r"\b(?:color|colour)(?:of|to|from|palette|guide|setting|box|and|swatch|controls|inside|library|wheel|option|by|scheme|mode|for|transition|dropdown)\b", f"{q}\n{s}", re.I)
        if sp_hits:
            add(r, f"{openpyxl.utils.get_column_letter(c_q)}/{openpyxl.utils.get_column_letter(c_scen)}", writer, "Low", "Missing space", f"Missing space in: {', '.join(sorted(set(sp_hits)))}.", "GI-KC-22", "Insert missing space(s).")

        # Raw prompt leak
        for label, txt, col_i in (("Question", q, c_q), ("Scenario", s, c_scen)):
            if re.search(r"\bRole\s*:|\bGoal\s*:|instruction for developer", txt, re.I):
                add(r, openpyxl.utils.get_column_letter(col_i), writer, "High", "Prompt / dev note leak", f"{label} contains raw prompt header ('Role:'/'Goal:') or developer instruction.", "PROJ-KC-06", "Remove prompt scaffolding; move dev notes to comments.")

        # Arrow symbol check
        if "→" in q or "->" in q:
            add(r, openpyxl.utils.get_column_letter(c_q), writer, "Low", "Arrow notation", "Uses '→'/'->' instead of '>' for step sequences.", "GI-KC-11", "Replace with '>'.")

        # Trailing periods on MCQ options
        opt_p = [ln.strip() for ln in q.splitlines() if re.match(r"^\s*[A-Da-d][\.\)\-]\s+.+\.$", ln)]
        if opt_p:
            add(r, openpyxl.utils.get_column_letter(c_q), writer, "Low", "Option punctuation", f"{len(opt_p)} MCQ option(s) end with a period (flag AMBIG-KC-01).", "GI-KC-14; AMBIG-KC-01", "Remove trailing period or confirm override.")

        # GI-KC-09 banned options
        if re.search(r"all of the above|none of the above|all of these|none of these", q, re.I):
            add(r, openpyxl.utils.get_column_letter(c_q), writer, "Medium", "Banned option", "Contains prohibited 'All/None of the above' style option.", "GI-KC-09", "Replace with a plausible distractor.")

        # True/False detection
        if re.search(r"true\s*/\s*false|true\s+or\s+false|true\s+and\s+false|correct\s+answer\s*:\s*(?:true|false)\b", f"{q}\n{s}", re.I):
            tf_rows.append(r)

    # Duplicate IDs
    for qid, occs in seen_ids.items():
        if len(occs) > 1:
            rows_str = ", ".join(f"R{x[0]} ({x[1]})" for x in occs)
            add(occs[0][0], openpyxl.utils.get_column_letter(c_id), occs[0][1], "Medium", "Duplicate ID", f"ID '{qid}' appears {len(occs)} times: {rows_str}.", "GI-KC-20; PROJ-KC-08", "Assign unique Question IDs.")

    tf_pct = (len(tf_rows) / row_count * 100) if row_count else 0.0
    print(f"Scanned {row_count} rows on sheet '{ws.title}'")
    print(f"Writers: {dict(writer_counts)}")
    print(f"True/False rows: {len(tf_rows)} ({tf_pct:.2f}% vs 7.00% cap — {'PASS' if tf_pct <= 7.0 else 'FAIL'})")
    print(f"Automated findings: {len(findings)}")

    if args.output:
        payload = {
            "metadata": {
                "title": f"Automated Pre-Check QC Report — {xlsx.name}",
                "workflow": "Workflow B (Interactivity Generation & QC)",
                "source_file": xlsx.name,
                "standards": "GLOBAL_INTERACTIVITY_STANDARDS.md + PROJECT_INTERACTIVITY_GUIDELINES.md",
                "scope": f"{row_count} rows scanned on '{ws.title}' | T/F: {len(tf_rows)} ({tf_pct:.2f}%)",
            },
            "issues": findings,
            "checklist": [
                {
                    "rule_id": "GI-KC-15",
                    "source": "GLOBAL_INTERACTIVITY_STANDARDS.md",
                    "requirement": "True/False items <= 7% of total question bank.",
                    "status": "Passed" if tf_pct <= 7.0 else "Failed",
                    "notes": f"{len(tf_rows)}/{row_count} rows = {tf_pct:.2f}%.",
                }
            ],
            "notes": [
                {"topic": "Automated Scope", "details": "Mechanical pre-check only. Pair with deep semantic/accuracy QC using the 6 bundled MIT skills."}
            ],
        }
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Saved JSON: {out_p}")


if __name__ == "__main__":
    main()
