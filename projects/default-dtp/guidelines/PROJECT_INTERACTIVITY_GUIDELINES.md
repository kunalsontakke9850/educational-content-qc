# Project Interactivity Guidelines (Default DTP)

**Workflow:** **Workflow B (Interactivity Generation & QC)**  
**Status:** Active (`v1.0-public` — 2026-12-30)  
**Confirmed Writers:** `Mansi`, `Ashisha`, `Sneha`, `Priya`

> Inherits every rule in [GLOBAL_INTERACTIVITY_STANDARDS.md](../../../global-standards/GLOBAL_INTERACTIVITY_STANDARDS.md) (including the **7% True/False cap** in `GI-KC-15`). The rules below capture the team's practical house-style checks learned from real post-development QC so issues are caught **before** developer handoff.

---

## Mandatory Team House-Style Rules

| Rule ID | Requirement | Severity |
| --- | --- | --- |
| `PROJ-KC-01` | **Standardized question-stem opener:** Start procedural practical questions cleanly and simply with **`"Which ..."`** (e.g., *"Which steps will you follow to..."*) unless a different format is explicitly needed (MCQ conceptual, T/F, FLB, Matching). | Low |
| `PROJ-KC-02` | **Explicit quoted input values in the Question stem:** Whenever a practical activity requires typing a specific text string, filename, copy count, or numeric value (e.g., `"Design01"`, `"Bleed value = 1"`, `"Stroke Weight = 20 pt"`, RGB values, number of sides/copies), state it explicitly (in quotes for text inputs) inside the Question stem so learners can reach 100% score without guessing. | Medium / High |
| `PROJ-KC-03` | **US English spelling consistency:** Use **`color`** / **`colors`** / **`center`** consistently across Question, Scenario, Answer, Hints, and Feedback — flag UK **`colour`** / **`colours`** / **`centre`**. | Low |
| `PROJ-KC-04` | **Uniform Hint wording:** Write step hints cleanly using **`"Click on ..."`** (avoid mixing `"Click File"`, `"Point to"`, or `"i.e."` inside learner-facing hints). | Low |
| `PROJ-KC-05` | **Complete end punctuation:** End every Question stem and every complete Scenario sentence with proper punctuation (`.` or `?`). Run `scripts/precheck_excel.py` to catch every missing final period automatically. | Low |
| `PROJ-KC-06` | **Zero leaked AI prompt text or dev notes in learner cells:** Strip raw prompt headers (`Role:`, `Goal:`) and internal developer instructions out of Question/Scenario cells (move developer notes to comments). | High |
| `PROJ-KC-07` | **Cross-language parity (Marathi/Hindi columns):** When translated columns are populated, confirm software names, font names, numeric values, and actions match the English row verbatim. | Critical |
| `PROJ-KC-08` | **Required metadata completeness & unique IDs:** Populate `Session & File Name` (no duplicates, no sub-topic text pasted in ID column), `Topic`, `Sub Topic`, `Writer` (`Mansi` / `Ashisha` / `Sneha` / `Priya`), `Theory or Practical`, `Status`, and keep `QC` vs `QC Implementation Status` consistent. | Medium |
| `PROJ-KC-09` | **Run automated pre-check before manual review:** Run `python scripts/precheck_excel.py --input <workbook.xlsx>` first to catch mechanical defects across every row in seconds. | Process |

---

## Confirmed Writer Scope
- **`Mansi`**
- **`Ashisha`**
- **`Sneha`**
- **`Priya`**

*(If additional writer names or blank/placeholder values like `\` appear in a workbook, flag them separately as unassigned/out-of-scope until confirmed.)*
