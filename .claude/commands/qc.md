---
description: Run Educational Content QC — asks Workflow A (Writer Script QC) vs. Workflow B (Interactivity Generation & QC), audits the file(s), and outputs a styled Excel (.xlsx) report.
---

Follow `AGENTS.md` strictly with minimal questions:

1. If the user has not already specified it, ask **only one question**:
   - **Workflow A (Writer Script QC)** — reviewing a writer's script or storyboard
   - **Workflow B (Interactivity Generation & QC)** — auditing or generating Knowledge Checks, MCQs, or interactive question banks
2. Load the matching Global Standards (`global-standards/GLOBAL_SCRIPT_STANDARDS.md` or `global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md`), any project guidelines, and the relevant advisory skills in `.agents/skills/`.
3. Inspect the supplied file(s) completely and verify every quote, row, line, and column empirically. Mark unverifiable UI/transcript checks as `[VERIFY]`.
4. Generate a formatted `.xlsx` report of all issues using `python scripts/generate_qc_excel.py --input <issues.json> --output <output.xlsx>`.
5. Return a concise severity summary table, exact references, verification limits, and the path to the generated `.xlsx` file.
