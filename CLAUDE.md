# CLAUDE.md — Claude Code Entrypoint

Follow **`AGENTS.md`** as the single canonical specification for this repository.

## First-Time Install (When Called by URL)
If this repo is freshly cloned or called from GitHub, run `./install.sh --target claude` (macOS/Linux) or `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude` (Windows) so all 6 skills and the `/qc` slash command are installed globally. (Inside this folder, `.claude/skills/` and `.claude/commands/qc.md` are already ready.)

## Quick Rules (Zero Extra Questions)
1. **First question only (if not already clear):** Ask whether the supplied file(s) are for:
   - **Workflow A (Writer Script QC)** — script / storyboard review
   - **Workflow B (Interactivity Generation & QC)** — question bank / MCQ / interactivity audit or generation
2. **Load standards + skills automatically:**
   - Standards: `global-standards/GLOBAL_SCRIPT_STANDARDS.md` (Workflow A) or `global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md` (Workflow B) + any project guidelines under `projects/<project-id>/guidelines/`.
   - Skills (advisory): `.agents/skills/{content-editing,assessment-design,learning-objectives,didactic-reduction,microlearning-design,storyboard}/SKILL.md` (also available via `/qc` slash command and `install.sh` / `install.ps1`).
3. **Never fabricate evidence.** Mark video/transcript/live-UI checks lacking local proof as `[VERIFY]`.
4. **Always deliver a styled Excel (`.xlsx`) Issue Report** by preparing a structured JSON payload and running:
   ```bash
   python scripts/generate_qc_excel.py --input <issues.json> --output <report.xlsx>
   ```
   *(Requires `openpyxl`. Verify the generated `.xlsx` opens cleanly before reporting completion.)*
5. **Keep questions minimal.** Do not run long intake interviews — start auditing immediately once the workflow and file are provided.
