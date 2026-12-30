# Global Script QC Standards

**Workflow:** **Workflow A (Writer Script QC)**  
**Status:** Active Default (`v2.0-public-sanitized` — 2026-12-30)

> Customize or override rules per project via `projects/<project-id>/guidelines/PROJECT_SCRIPT_GUIDELINES.md`. Where this file leaves a policy marked *optional* or *configurable*, follow the selected project's approved guideline.

---

## Core Script Writing Rules

| Rule ID | Requirement |
| --- | --- |
| `GS-SW-01` | Study the Table of Contents (TOC) thoroughly before writing or reviewing. |
| `GS-SW-02` | Create one dedicated document per topic. |
| `GS-SW-03` | Match the title verbatim to the approved TOC. |
| `GS-SW-04` | If using AI tools to draft, adapt prompts thoughtfully using simple everyday examples and verify every claim independently. |
| `GS-SW-05` | Keep pacing engaging so the learner stays interested throughout. |
| `GS-SW-06` | Keep examples inclusive and culturally neutral; follow project-specific content-sensitivity rules (avoid religious references or sensitive dietary references when restricted by the project). |
| `GS-SW-07` | Avoid unnecessary hard-coded figures, exact dates, or volatile numbers unless required by the learning objective and verified. |
| `GS-SW-08` | Verify factual claims against authoritative, current sources. *(Operational QC rule: do not upload confidential scripts or client data to public/external services.)* |
| `GS-SW-09` | Keep sentences short, clear, and crisp. |
| `GS-SW-10` | Open with an engaging hook: a realistic scenario, a surprising fact, a "did you know?", or a crisp definition. |
| `GS-SW-11` | Proofread all scripts for grammar, spelling, punctuation, and consistency. |
| `GS-SW-12` | Prefer flowing narration paragraphs over bullet dumps unless instructed otherwise. |
| `GS-SW-13` | Add clear developer comments/cues where visuals, timing, or screen actions need explanation (e.g., `Developer: ...`). |
| `GS-SW-14` | When referencing a website, place the exact verified URL in a developer comment rather than reading raw URLs in narration. |
| `GS-SW-15` | For software/simulation scripts, write strictly what is actually visible in the live app/tool — **never** include hallucinated or unverified UI features. |
| `GS-SW-16` | For image references, store approved reference images in a dedicated folder and cite them clearly (`ref image 1`, etc.) in developer comments. |
| `GS-SW-17` | **Governing bold-text rule:** Use **bold** to highlight key words, steps, or principles. Use clear transition words (*Additionally*, *Moreover*, *Alternatively*, etc.). |
| `GS-SW-18` | Keep one distinct thought per paragraph. |
| `GS-SW-19` | Maintain logical narrative flow from opening through conclusion. |
| `GS-SW-20` | Avoid cliché endings such as *"In conclusion..."*; prefer natural wrap-ups (e.g., *"So, ..."*). |
| `GS-SW-21` | Do not preview/tease the next script inside the closing lines. |
| `GS-SW-22` | End each topic cleanly as a self-contained single script (default chunk target ≤ 10 minutes unless a project guideline specifies otherwise). |

---

## On-Screen Text (OST) Guidelines

| Rule ID | Requirement | Status |
| --- | --- | --- |
| `GS-OST-01` | Inline **bold** treated as capture highlighter rather than OST | Superseded by `GS-SW-17` (configurable per project) |
| `GS-OST-02` | Inline colored text (`#4EA72E` green) designating OST phrases | Optional / developer-facing — enable per project if used |
| `GS-OST-03` | Every OST phrase must be standalone, grammatically complete, and spell-checked; place clarified OST text in comments when inline snippets are fragmentary. | Active quality check |

---

## Operational Notes
- Mark unverified software/tool UI claims, stats, or missing-transcript facts as **`[VERIFY]`** rather than guessing.
- Keep project-specific rules (learner persona, chunk duration caps, character name lists, localization parity) in `PROJECT_SCRIPT_GUIDELINES.md`.
