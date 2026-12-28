# Renumber lane dismissal adjudication — 2026-12-28

User decision (2026-12-28, `/speckit.sanitize --lane all`): dismiss all 34
`needs-decision` local collision groups from plan
`.specify/renumber/plans/20261228T132849589918Z-plan.json`.

Rationale: all 34 groups are `local` family duplicate-definition groups
(`CHK001`–`CHK031` in the dated checklist
`.specify/specs/074-goal-team-sdd-unification/checklists/readiness-2026-10-29.md`
and `T073`–`T075` in `.specify/specs/088-speckit-visualization/tasks.md`) with
88,394 ambiguous in-scope references across historical documents. No
spec-number, register, or rec-follow collisions exist. Duplicate-only
renumbering would require an explicit reference-meaning adjudication, so the
user chose to dismiss the whole plan; the groups stay dismissed until reopened.
