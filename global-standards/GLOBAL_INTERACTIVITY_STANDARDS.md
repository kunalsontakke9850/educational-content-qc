# Global Interactivity Standards

**Workflow:** **Workflow B (Interactivity Generation & QC)**  
**Status:** Active Default (`v2.0-public-sanitized` — 2026-12-30)

> Customize or extend rules per project via `projects/<project-id>/guidelines/PROJECT_INTERACTIVITY_GUIDELINES.md`.

---

## Knowledge Check / Question Bank Rules

| Rule ID | Requirement |
| --- | --- |
| `GI-KC-01` | Use sentence case for options (capitalize the first letter of the first word) unless a unit/symbol requires lowercase (e.g., `gm`, `cm`, `inches`). |
| `GI-KC-02` | For Fill-in-the-Blank (FLB) blanks mid-sentence, lowercase options are acceptable unless proper nouns. |
| `GI-KC-03` | Target ~20% image-based questions in large banks (≈20 per 100 questions, or 5–7 per learning hour) where visual context helps. *(Mark `AMBIG-KC-02` for small or non-visual banks.)* |
| `GI-KC-04` | Keep Multiple-Response (MCM) stems plural (*"What options..."*) and single-select (MCQ) stems singular (*"What option..."*). |
| `GI-KC-05` | Prefer MCQ and MCM as core standardized assessment formats unless the project LMS explicitly supports Drag-and-Drop / Matching / typing FLB. |
| `GI-KC-06` | When building FLB or True/False questions for MCQ-based LMS utilities, ensure the item type metadata remains `MCQ` (or match your project's LMS schema). |
| `GI-KC-07` | *(Superseded by `GI-KC-15`)* — Governing True/False cap is **7%**. |
| `GI-KC-08` | Provide **4 options** for every MCQ/MCM question (except True/False). |
| `GI-KC-09` | Do **not** use `"All of the above"`, `"None of the above"`, `"All of these"`, `"Both"`, etc. as options. |
| `GI-KC-10` | Keep options concise and parallel in length/tone. |
| `GI-KC-11` | Use the **`>`** symbol to separate sequential steps inside step-based options (e.g., `File > Export > Save`). *(Avoid mixing `→` or `-`.)* |
| `GI-KC-12` | Short, realistic scenarios are encouraged in question stems — keep character names, objects, values, and context 100% consistent across Question, Scenario, Answer, and Feedback. |
| `GI-KC-13` | Always include proper ending punctuation on every question stem (and complete scenario sentences). |
| `GI-KC-14` | Do **not** put trailing punctuation marks at the end of options, even if they are full statements. *(Note `AMBIG-KC-01`: confirm override if a project requires periods on full-sentence step options.)* |
| `GI-KC-15` | **7% cap:** Questions using `True/False` or `Correct/Incorrect` options must **not exceed 7%** of the total question bank. |
| `GI-KC-16` | All images used across options in a single item must share consistent resolution and dimensions. |
| `GI-KC-17` | Every Knowledge Check must be directly grounded in the taught content. Out-of-scope or factually wrong items are invalid (**Critical**). |
| `GI-KC-18` | Include engaging variety (including image-based items) and attach/link reference assets clearly for developers. |
| `GI-KC-19` | Populate required tracking metadata clearly (KC type, status, Theory/Practical, QC status) so items transfer cleanly into authoring utilities/LMS. |
| `GI-KC-20` | Provide unique Question IDs, short crisp titles/tags, and aligned Topic/Sub-Topic metadata with zero duplicates or copy-paste shifts. |
| `GI-KC-21` | Keep language simple, unambiguous, and easy to understand for the target learner. |
| `GI-KC-22` | Proofread every Question, Scenario, Option, Answer, Hint, Feedback, and Explanation for spelling, grammar, spacing, casing, and pronoun errors. |
| `GI-KC-23` | Tool-based questions must explicitly name the software/tool in the question stem. |
| `GI-KC-24` | Difficulty balance guideline: **Low (Level 1): 40%**, **Medium (Level 2): 30%**, **High (Level 3): 30%**. *(Define project-specific Bloom's/rubric criteria in project guidelines — `AMBIG-KC-03`.)* |

---

## Optional Project-Level House-Style Extensions (Enable per Project)

Lessons from real-world pre-dev QC show teams often enforce these rules informally — enable them explicitly in `PROJECT_INTERACTIVITY_GUIDELINES.md` if your authoring team expects them:
1. **Standardized question-stem opener:** e.g., begin procedural practical questions with `"Which steps..."` for consistency.
2. **Explicit quoted input values in stems:** Always quote/state exact text inputs, filenames, copy counts, and numeric values (e.g., `"Design01"`, `"Bleed value = 1"`, `"Stroke Weight = 20 pt"`, RGB values) in the Question stem so learners can reach 100% score without guessing.
3. **Regional English spelling consistency:** Lock one standard (`US English`: `color`, `center` — or `UK English`: `colour`, `centre`) across Question, Scenario, Hint, and Feedback.
4. **Uniform Hint phrasing:** Maintain a dedicated `Hints` column using consistent verbs (e.g., `"Click on ..."` rather than mixing `"Click"`, `"Point to"`, or `"i.e."`).
5. **Cross-language localization parity:** Whenever translated columns exist, verify software names, values, and tool labels match the source English item verbatim.

---

## Known Open Ambiguities (Flag During QC)
- **`AMBIG-KC-01`:** `GI-KC-11` step-option examples sometimes include trailing periods vs. `GI-KC-14` banning option punctuation.
- **`AMBIG-KC-02`:** `GI-KC-03` 20% image ratio on small (`<100` items) or purely conceptual banks.
- **`AMBIG-KC-03`:** `GI-KC-24` Level 1–3 rubric definitions.
- **`AMBIG-KC-04`:** Utility Excel column schema varies by team; map dynamically to submitted workbook columns.
