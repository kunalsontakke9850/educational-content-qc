# Educational Content QC

A ready-to-use, low-question Quality Check (QC) framework for **Claude Code**, **OpenAI Codex**, and **Google Antigravity** — built to catch script defects, question-bank bugs, and developer-handoff gaps **before** content goes into production.

Every audit outputs a **styled, multi-sheet Excel (`.xlsx`) Issue Report** with live formulas, filters, severity badges, and exact row/line/column references.

---

## Ready-to-Use Team Prompt (Paste into Claude Code, Codex, or Antigravity)

Team writers pre-configured in `configuration/TEAM_CONFIG.json`: **`Mansi`**, **`Ashisha`**, **`Sneha`**, **`Priya`**.

```text
Clone (or pull) https://github.com/kunalsontakke9850/educational-content-qc, run its installer (install.ps1 on Windows or install.sh on macOS/Linux) so all 6 skills are installed, verify them with `python scripts/verify_skills.py`, ensure `openpyxl` is installed, and load AGENTS.md, configuration/TEAM_CONFIG.json (writers: Mansi, Ashisha, Sneha, Priya), and the project guidelines in projects/default-dtp/guidelines/. Then stop asking extra setup questions and simply ask me to share the file I want checked (confirming Workflow A (Writer Script QC) or Workflow B (Interactivity Generation & QC), and whether to audit all 4 writers or one specific writer). Once I give you the file, run `scripts/precheck_excel.py` (for Excel files) plus a full line-by-line/row-by-row QC audit using all 6 skills, verify every row and column reference, and deliver one styled Excel (.xlsx) report of all issues found using `scripts/generate_qc_excel.py`.
```

---

## Two Clear Workflows

Whenever you share a file, the AI asks **one short question** (unless you already specify it):

| Workflow | What It Covers | Typical Inputs | Output |
| --- | --- | --- | --- |
| **Workflow A (Writer Script QC)** | Reviews writer scripts & storyboards for compliance, clarity, grammar, technical/UI accuracy, flow, OST quality, and developer-handoff readiness | `.docx`, `.md`, `.txt` scripts + optional transcript/TOC | Styled `.xlsx` Issue Report + checklist |
| **Workflow B (Interactivity Generation & QC)** | Audits or generates Knowledge Checks, MCQs, True/False (7% cap), scenarios, answers, hints, and feedback | `.xlsx`, `.csv`, `.docx`, `.md` question banks or transcripts | Styled `.xlsx` Issue Report + checklist |

---

## Quick Install (Claude Code · Codex · Antigravity)

Clone the repository and run the 1-command installer to install all **6 bundled MIT skills** globally (plus the `/qc` slash command for Claude Code) and verify every SHA-256 hash:

```bash
git clone https://github.com/kunalsontakke9850/educational-content-qc.git
cd educational-content-qc
```

### Windows (PowerShell)
```powershell
# Installs all 6 skills to Claude Code, Codex, AND Antigravity
powershell -ExecutionPolicy Bypass -File .\install.ps1

# Or target a single agent:
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target codex
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target antigravity
```

### macOS / Linux
```bash
chmod +x install.sh
./install.sh                    # Installs to Claude Code, Codex, AND Antigravity
./install.sh --target claude    # Or: codex | antigravity | all
```

### Python Dependency (for Excel `.xlsx` Reports)
```bash
pip install openpyxl
```

> **Zero-install repo mode:** Even before running the installer, opening this folder directly gives native skill discovery to **Claude Code** (`.claude/skills/` + `CLAUDE.md` + `/qc`), **OpenAI Codex** (`.agents/skills/` + `AGENTS.md`), and **Google Antigravity** (`.agents/skills/` + `AGENTS.md`).

### Copy-Paste Prompt for Any AI Agent
> *"Clone and install `https://github.com/kunalsontakke9850/educational-content-qc`, run its installer (`install.ps1` on Windows or `install.sh` on macOS/Linux) so all 6 skills are installed, verify them with `python scripts/verify_skills.py`, and then run QC on my file."*

---

## What Happens When You Use It

1. You share your file (or place it inside `projects/<your-project>/script-qc/inputs/` or `interactivity/inputs/`).
2. If you didn't say which workflow it is, the AI asks **only once**:
   - **Workflow A (Writer Script QC)**
   - **Workflow B (Interactivity Generation & QC)**
3. It loads the matching Global Standards + any project guidelines + the 6 advisory MIT skills, checks every row/line/comment empirically, marks missing transcript/live-UI claims as `[VERIFY]`, and **never** asks a long questionnaire.
4. It runs `scripts/generate_qc_excel.py` to generate a **4-sheet Excel (`.xlsx`) Issue Report**:
   - **`Summary`** — KPI dashboard with live `COUNTIF` / `COUNTIFS` / `SUM` formulas (total issues, severity split, per-writer breakdown).
   - **`QC Issues`** — Frozen header, AutoFilter, color-coded Severity badges (`Critical`, `High`, `Medium`, `Low`), exact `File / Sheet`, `Row / Line`, `Column / Anchor`, `Writer / Owner`, `Issue & Verbatim Evidence`, `Rule / Skill Basis`, `Recommended Fix`, `Verification Status`, and `QC Status`.
   - **`Checklist`** — Requirement-level compliance (`Passed`, `Failed`, `Not applicable`, `Unverifiable`).
   - **`Notes & Scope`** — Scope, exclusions, and `[VERIFY]` limitations.

### Test the Excel Generator Right Now
```bash
python scripts/verify_skills.py
python scripts/generate_qc_excel.py --input scripts/sample_issues.json --output outputs/sample_qc_report.xlsx
```

---

## Included Skills (6 × MIT License)

Redistributed unchanged from [scibly-dev/skills](https://github.com/scibly-dev/skills) (commit `bbed194ef880cbf308f6b6c8b025d2f3a928d9d3`, MIT License, © 2026 Scibly). Each skill folder retains its original `LICENSE` and is verified by `scripts/verify_skills.py`:

| Skill | Advisory Purpose |
| --- | --- |
| `content-editing` | Tone, clarity, accuracy gaps (`[VERIFY]`), depth, structure |
| `assessment-design` | Bloom's level, plausible distractors, feedback that teaches, no giveaways |
| `learning-objectives` | Observable action verbs & ABCD model alignment |
| `didactic-reduction` | Essential core focus without removing mandatory requirements |
| `microlearning-design` | Pacing, immediate practice, decisions vs. manuals |
| `storyboard` | Visual/media justification & developer handoff clarity |

---

## Repository Structure

```text
educational-content-qc/
├── AGENTS.md                        # Canonical instructions (Codex + Antigravity + universal)
├── CLAUDE.md                        # Claude Code entrypoint
├── .claude/
│   ├── commands/qc.md               # /qc slash command for Claude Code
│   └── skills/                      # 6 MIT skills (native Claude discovery)
├── .agents/
│   └── skills/                      # 6 MIT skills (native Codex & Antigravity discovery)
├── configuration/
│   ├── GUIDELINE_HIERARCHY.md       # Precedence & severity definitions
│   ├── SETUP_STATUS.json            # Machine-readable workflow status
│   └── SKILL_REGISTRY.md            # Pinned SHA-256 digests
├── global-standards/
│   ├── GLOBAL_SCRIPT_STANDARDS.md   # Workflow A (Writer Script QC) default rules
│   ├── GLOBAL_INTERACTIVITY_STANDARDS.md # Workflow B (Interactivity Generation & QC) rules
│   └── sources/.gitkeep             # Drop private source docs here (gitignored)
├── templates/
│   ├── PROJECT_SCRIPT_GUIDELINES_TEMPLATE.md
│   └── PROJECT_INTERACTIVITY_GUIDELINES_TEMPLATE.md
├── projects/example-project/        # Standard project layout (inputs/outputs gitignored)
├── scripts/
│   ├── generate_qc_excel.py         # Styled 4-sheet Excel (.xlsx) report generator
│   ├── verify_skills.py             # Cross-platform SHA-256 skill integrity verifier
│   └── sample_issues.json           # Synthetic demo payload (no real client data)
├── install.ps1                      # Windows PowerShell installer (Claude/Codex/Antigravity)
└── install.sh                       # macOS/Linux installer (Claude/Codex/Antigravity)
```

---

## Confidentiality & License

- **No private data included:** Client scripts, employee QC reports, internal source `.docx` files, `.xlsx` inputs, and private cloud links are **excluded and gitignored**.
- **License:** MIT License (see [LICENSE](LICENSE)). All 6 bundled skills retain their original MIT `LICENSE` files.
