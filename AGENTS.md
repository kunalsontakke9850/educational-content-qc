# Educational Content QC — Agent Instructions

This repository provides a reusable, low-friction Quality Check (QC) framework for **Claude Code**, **OpenAI Codex**, and **Google Antigravity**.

It supports two distinct workflows:
- **Workflow A (Writer Script QC)** — audit writer scripts/storyboards (`.docx`, `.md`, `.txt`) for compliance, clarity, grammar, technical accuracy, developer handoff, and formatting.
- **Workflow B (Interactivity Generation & QC)** — audit or generate Knowledge Checks, MCQs, True/False, scenarios, and interactive question banks (`.xlsx`, `.docx`, `.csv`, `.md`).

---

## First-Time Install (When Called by Repo URL)
If a user asks you to use or install this repository from GitHub, run the installer first so all 6 skills are installed into their agent(s) automatically:
- **Windows (PowerShell):** `powershell -ExecutionPolicy Bypass -File .\install.ps1` (supports `-Target claude|codex|antigravity|all`)
- **macOS / Linux:** `./install.sh` (supports `--target claude|codex|antigravity|all`)
Then verify with `python scripts/verify_skills.py`, and proceed straight to **Step 1** below.

## Low-Question Operating Flow (MANDATORY)

Keep user interaction **minimal**. Do **not** ask long questionnaires or repeat questions already answered.

### Step 1 — Ask ONLY for the File & Workflow (if not already provided)
Do **not** ask a long setup questionnaire. Ask **one short prompt**:

> Please share the file you want me to check, and confirm:
> 1. **Workflow A (Writer Script QC)** — script / storyboard review
> 2. **Workflow B (Interactivity Generation & QC)** — question bank / MCQ / interactivity audit or generation
> *(For multi-writer Excel files, let me know if I should check all 4 team writers — **Mansi, Ashisha, Sneha, Priya** — or a specific writer.)*

If the user already provided the file and workflow, skip Step 1 and start auditing immediately.

### Step 2 — Run Silent Preflight
1. Read `configuration/SETUP_STATUS.json`, `configuration/TEAM_CONFIG.json`, and `configuration/GUIDELINE_HIERARCHY.md`.
2. Load the matching standards:
   - For **Workflow A (Writer Script QC):** `global-standards/GLOBAL_SCRIPT_STANDARDS.md` + `projects/default-dtp/guidelines/PROJECT_SCRIPT_GUIDELINES.md`.
   - For **Workflow B (Interactivity Generation & QC):** `global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md` + `projects/default-dtp/guidelines/PROJECT_INTERACTIVITY_GUIDELINES.md`.
3. Load the relevant advisory skills from `.agents/skills/` (never modify them; they remain subordinate to approved global/project standards):
   - `content-editing` (tone, clarity, accuracy gaps `[VERIFY]`, structure)
   - `assessment-design` (Bloom's level, plausible distractors, feedback, no giveaways)
   - `learning-objectives` (observable action verbs, ABCD alignment)
   - `didactic-reduction` (essential core without deleting mandatory rules)
   - `microlearning-design` (pacing, immediate practice, decisions vs. manuals)
   - `storyboard` (visual/media justification & developer handoff clarity)
4. Run `python scripts/verify_skills.py` only on first setup or if integrity is in doubt.

### Step 3 — Audit Thoroughly & Empirically
- Never fabricate rules, quotes, UI labels, transcript facts, or row numbers.
- Separate **verified facts**, **assumptions**, and **unverifiable checks** (mark missing video/transcript/live-UI claims as `[VERIFY]`).
- For **Workflow B Excel workbooks**, run the automated mechanical pre-check first:
  ```bash
  python scripts/precheck_excel.py --input <workbook.xlsx> --writers "Mansi,Ashisha,Sneha,Priya" --output precheck.json
  ```
  Then inspect **all** sheets, merged cells, comments (including threaded XML comments), trailing columns, Marathi/Hindi parity, technical/UI accuracy, scenario-to-question consistency, duplicates, and answer keys manually/semantically before merging everything into one numbered JSON report.
- Team writers configured in `configuration/TEAM_CONFIG.json`: **`Mansi`**, **`Ashisha`**, **`Sneha`**, **`Priya`**. Flag any other writer names or blank/placeholder values separately.
- Ask a follow-up question **only** if a blocker genuinely prevents progress.

### Step 4 — Generate the Styled Excel (`.xlsx`) Issue Report (MANDATORY)
After scanning the supplied file(s), **always create a formatted Excel (`.xlsx`) report** of **every issue found** using the bundled generator:

```bash
python scripts/generate_qc_excel.py --input <issues.json> --output <output_report.xlsx>
```

Save outputs under:
- **Workflow A (Writer Script QC):** `projects/<project-id>/script-qc/outputs/<report-name>.xlsx`
- **Workflow B (Interactivity Generation & QC):** `projects/<project-id>/interactivity/outputs/<report-name>.xlsx`

*(If no project folder is specified, save to `./outputs/<report-name>.xlsx` or ask once only if ambiguous.)*

The Excel workbook automatically includes 4 sheets:
1. **`Summary`** — KPI dashboard with live `COUNTIF`/`COUNTIFS`/`SUM` formulas (total issues, severity counts, per-writer/section breakdown).
2. **`QC Issues`** — Numbered, filterable, color-coded table with exact `File / Sheet`, `Row / Line`, `Column / Anchor`, `Writer / Owner`, `Workflow`, `Severity`, `Category`, `Issue & Verbatim Evidence`, `Rule / Skill Basis`, `Recommended Fix`, `Verification Status`, and `QC Status`.
3. **`Checklist`** — Requirement compliance matrix (`Passed`, `Failed`, `Not applicable`, `Unverifiable`).
4. **`Notes & Scope`** — Scope, standards applied, exclusions, and `[VERIFY]` limitations.

### Step 5 — Concise Final Reply
Provide:
1. Compact summary table (total issues + Critical/High/Medium/Low counts).
2. Complete numbered issue summary with exact row/line/column references (or top blockers if >100 items, pointing to the Excel file for full detail).
3. Link/path to the generated `.xlsx` report.
4. Any `[VERIFY]` limitations or unresolved conflicts.

---

## Confidentiality Rule
- Never commit client scripts, employee QC reports, private SharePoint/Drive links, or original `.docx`/`.xlsx` inputs to this public repository.
- Keep `.gitignore` intact and treat all supplied project files as confidential task data.
