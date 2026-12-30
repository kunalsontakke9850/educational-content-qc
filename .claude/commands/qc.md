---
description: Run Educational Content QC — asks Workflow A (Writer Script QC) vs. Workflow B (Interactivity Generation & QC), audits the file(s), and outputs a styled Excel (.xlsx) report.
---

Follow `AGENTS.md` strictly with minimal questions:

1. If not already provided, ask **only one short prompt**: share the file to check, confirm **Workflow A (Writer Script QC)** vs. **Workflow B (Interactivity Generation & QC)**, and whether to check all 4 writers (**Mansi, Ashisha, Sneha, Priya**) or one specific writer.
2. Load `configuration/TEAM_CONFIG.json`, the matching Global Standards + `projects/default-dtp/guidelines/` project guidelines (including the house-style rules), and the 6 advisory skills in `.claude/skills/`.
3. For Excel question banks, run `python scripts/precheck_excel.py --input <file.xlsx> --writers "Mansi,Ashisha,Sneha,Priya" --output precheck.json` first, then inspect every row, merged cell, and threaded comment semantically and technically. Verify every quote, row, line, and column empirically; mark unverifiable UI/transcript checks as `[VERIFY]`.
4. Generate a formatted `.xlsx` report of all issues using `python scripts/generate_qc_excel.py --input <issues.json> --output <output.xlsx>` (plus Word `.docx` if requested).
5. Return a concise severity summary table, exact references, verification limits, and the path to the generated `.xlsx` file.
