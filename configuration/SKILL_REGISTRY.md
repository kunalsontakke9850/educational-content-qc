# Skill Registry

The six baseline educational and instructional-design skills are approved for **advisory use** in both **Workflow A (Writer Script QC)** and **Workflow B (Interactivity Generation & QC)**. Approved Global Standards and Project Guidelines always take precedence over skill advice.

## Pinned Baseline Skills

Upstream: [scibly-dev/skills](https://github.com/scibly-dev/skills) at commit `bbed194ef880cbf308f6b6c8b025d2f3a928d9d3` (MIT License, Copyright © 2026 Scibly). Each skill directory includes its unmodified `SKILL.md` and `LICENSE`.

| Skill Path (relative to repo root) | Advisory Role | `SKILL.md` SHA-256 |
| --- | --- | --- |
| `.agents/skills/content-editing/SKILL.md` | Evidence gaps (`[VERIFY]`), terminology, clarity, tone, structure | `9add9f15a0779c4d165b0079106f76d1970204d4fb9175b588255c8a439a3a21` |
| `.agents/skills/assessment-design/SKILL.md` | Bloom's level, plausible distractors, feedback, no giveaways | `63cdaa73f7650d7283ff6eeedf9b5e50e4a9c902d9664e7e7c9dc9cfcd39495d` |
| `.agents/skills/learning-objectives/SKILL.md` | Observable action verbs & ABCD objective alignment | `36d67fddb1738b075b5ff855e8b7f1549975202d78359621888716a2d972201f` |
| `.agents/skills/didactic-reduction/SKILL.md` | Essential core focus without removing mandated detail | `fc4eeb45712a9c680a9094c3591ab4c2b77109be42e9052d2e5cc6884d91f78f` |
| `.agents/skills/microlearning-design/SKILL.md` | Pacing, relevance, immediate practice, decisions vs. manuals | `04c90cf070796fc8f451bcdbda8d7604cc6d4d9bc31162c1ef48322ecf140849` |
| `.agents/skills/storyboard/SKILL.md` | Visual/media justification & developer handoff clarity | `de7184a98f0aeb836708846b79fe8f4ba32c9074e409e6d0f51527e75381ac3e` |

`LICENSE` SHA-256 (all 6 folders): `785cc3795d200258364045b327eb51dd900d7eedcf8882833482ff6b2157b4e1`

## Integrity Verification

Run the cross-platform verifier from the repository root:

```bash
python scripts/verify_skills.py
```

All 12 file digests (`6 × SKILL.md` + `6 × LICENSE`) must report `PASS`.

## Scope Limits
- Skill advice cannot override approved Global or Project standards.
- `didactic-reduction` never authorizes deleting mandatory requirements.
- `storyboard` does not mandate external media tools or additional installs.
