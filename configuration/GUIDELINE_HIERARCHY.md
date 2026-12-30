# Guideline hierarchy

Apply this order within the selected workflow.

1. **Mandatory global standards.** Use the approved global standards for the selected workflow, including their scope, conditions, and exceptions.
2. **Approved project guidelines and developer requirements.** Apply them to their own project. A project rule can override a global default only when the global standards explicitly permit it. Record the global clause and the approved project exception that invoked it.
3. **Approved educational and content quality skills.** Use the reviewed guidance in the [skill registry](SKILL_REGISTRY.md) as an aid to assessment or review. Skill recommendations, including instructions worded as defaults or mandates, cannot override approved requirements.
4. **General AI knowledge and best practices.** Use these for optional improvements and for reasoning within the evidence. They create no company requirements.

If mandatory requirements conflict without an authorized exception, document the conflicting clauses, versions, applicability, evidence, and affected work. Escalate to the appropriate guideline owner for a decision and pause affected work. Exclude optional improvements from the compliance score.

## Compliance reporting

Build the checklist from unique, applicable approved requirements. Record one disposition for each requirement. For a rule that applies to multiple locations or items, cite the affected instances and use the applicable approved roll-up. In the workspace default, a confirmed failure makes the clause fail, remaining evidence gaps stay visible, and a clause passes only when all applicable instances were verified. Keep occurrence counts separate from clause counts.

| Disposition | Evidence |
| --- | --- |
| Passed | The requirement applies and the evidence demonstrates compliance. |
| Failed | The requirement applies and the evidence demonstrates a breach. |
| Not applicable | An approved scope condition excludes the requirement. Cite the condition and reason. |
| Unverifiable | The requirement may apply, but applicability or compliance cannot be established from available evidence. State what is missing. |

Use any approved weighting, rounding, coverage, or release rules that apply. Otherwise report these workspace defaults and show the raw counts:

- **Verified compliance** = `Passed / (Passed + Failed) × 100`. Mark it **Not scorable** if no clauses were verified.
- **Verification coverage** = `(Passed + Failed) / (Passed + Failed + Unverifiable) × 100`. Mark it **Not scorable** when the denominator is zero.
- Report the four counts, supporting anchors, and blocking findings alongside the percentages. A verified compliance score alone cannot establish readiness.

## Issue severity

Apply approved severity definitions when they exist. Otherwise use these workspace reporting definitions, with the basis for the assigned impact stated in each finding.

| Severity | Impact |
| --- | --- |
| Critical | Fundamental factual or assessment invalidity, serious learner harm, or an implementation error severe enough to block release. |
| High | Substantial learner misunderstanding, incorrect or blocked development, or a major approved requirement breach. |
| Medium | A localized loss of clarity, quality, or efficiency that requires correction. |
| Low | A minor mechanical or presentational problem with little effect on learning or implementation. |

Every finding states the requirement or optional improvement, location, evidence, impact, and corrective action. Mandatory open blockers and conflicts control readiness regardless of severity labels or score.
