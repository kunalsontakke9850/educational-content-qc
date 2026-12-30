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

### Step 1 — Ask ONLY the Workflow (if not already stated)
If the user provides a file (or starts a QC run) without naming the workflow, ask **one short question**:

> Which workflow is this file for?
> 1. **Workflow A (Writer Script QC)** — script / storyboard review
> 2. **Workflow B (Interactivity Generation & QC)** — question bank / MCQ / interactivity audit or generation

If the user already named Workflow A/B or it is unmistakably clear from the request, skip Step 1 and proceed immediately.

### Step 2 — Run Silent Preflight
1. Read `configuration/SETUP_STATUS.json` and `configuration/GUIDELINE_HIERARCHY.md`.
2. Load the matching standard:
   - For **Workflow A (Writer Script QC):** `global-standards/GLOBAL_SCRIPT_STANDARDS.md` + project `guidelines/PROJECT_SCRIPT_GUIDELINES.md` (if present).
   - For **Workflow B (Interactivity Generation & QC):** `global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md` + project `guidelines/PROJECT_INTERACTIVITY_GUIDELINES.md` (if present).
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
- For Excel workbooks, inspect **all** sheets, merged cells, comments (including threaded XML comments), and trailing columns before reporting.
- Ask a follow-up question **only** if a blocker genuinely prevents progress (e.g., missing transcript for generation, or selecting specific writers in a multi-writer workbook when requested).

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
