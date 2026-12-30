# CLAUDE.md — Claude Code Entrypoint

Follow **`AGENTS.md`** as the single canonical specification for this repository.

## First-Time Install (When Called by URL)
If this repo is freshly cloned or called from GitHub, run `./install.sh --target claude` (macOS/Linux) or `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude` (Windows) so all 6 skills and the `/qc` slash command are installed globally. (Inside this folder, `.claude/skills/` and `.claude/commands/qc.md` are already ready.)

## Quick Rules (Zero Extra Questions)
1. **First question only (if not already provided):** Ask the user to share the file and confirm:
   - **Workflow A (Writer Script QC)** — script / storyboard review
   - **Workflow B (Interactivity Generation & QC)** — question bank / MCQ / interactivity audit or generation
   - *(Multi-writer Excel default team from `configuration/TEAM_CONFIG.json`: **Mansi, Ashisha, Sneha, Priya**.)*
2. **Load standards + skills automatically:**
   - Standards: `global-standards/GLOBAL_SCRIPT_STANDARDS.md` + `projects/default-dtp/guidelines/PROJECT_SCRIPT_GUIDELINES.md` (Workflow A) OR `global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md` + `projects/default-dtp/guidelines/PROJECT_INTERACTIVITY_GUIDELINES.md` (Workflow B).
   - Skills (advisory): `.claude/skills/{content-editing,assessment-design,learning-objectives,didactic-reduction,microlearning-design,storyboard}/SKILL.md`.
3. **For Excel workbooks, run the fast pre-check first:** `python scripts/precheck_excel.py --input <workbook.xlsx> --writers "Mansi,Ashisha,Sneha,Priya" --output precheck.json`, then complete full semantic/technical review across every row, merged cell, and threaded comment.
4. **Never fabricate evidence.** Mark video/transcript/live-UI checks lacking local proof as `[VERIFY]`.
5. **Always deliver a styled Excel (`.xlsx`) Issue Report** using `python scripts/generate_qc_excel.py --input <issues.json> --output <report.xlsx>` (and a Word `.docx` summary too if the user asks for one).
