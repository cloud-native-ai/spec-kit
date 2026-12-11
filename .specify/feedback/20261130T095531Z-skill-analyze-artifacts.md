---
id: "20261130T095531Z-skill-analyze-artifacts"
unit_id: "skill:analyze-artifacts"
unit_type: "skill"
run_id: "r20261130T095516Z-539b"
scope: "local"
probe: "skill-analyze-artifacts-wrapup"
kind: "internal"
slice: "skills"
feature: "117-plan-fact-impact"
feature_id: "117"
disposition: "processed"
partial: false
created: "2026-11-30T09:55:31Z"
summary: "Analyze round 1 (unattended) for Feature 117 — strictly read-only cross-artifact analysis over requirements/plan/research/contracts/data-model/quickstart/feature-ref/tasks/checklists plus the feature "
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Analyze round 1 (unattended) for Feature 117 — strictly read-only cross-artifact analysis over requirements/plan/research/contracts/data-model/quickstart/feature-ref/tasks/checklists plus the feature registry and constitution. Detection was delegated to four fresh-context read-only detectors (scopes a/b/c/H); two were terminated by the harness parent-task limit and re-dispatched (exit 0). Nine CRITICAL/HIGH candidates went through one read-only validator wave: 6 confirm, 1 downgrade (hit-count record shape, HIGH→MEDIUM), 2 reject (projection affected-count contradiction; outside addition/deletion escape) — rejected rows are kept in the report appendix with the validators' evidence boundaries. Deterministic checks: account-clause-coverage status ok (43/43 clauses, FR 12/12, 0 beyond the frozen baseline), validate-decision-tensions status ok (0 records, 0 findings). Final verdict: 2 CRITICAL (both validated constitution findings: plan row IV Pass vs the template-only partial gate; owner-held facts restated — Shared Strings literals in 8 task rows and the scanner baseline 30 in tasks/feature-ref) and 4 HIGH (SC-005 allowed set self-authorizing; reduced-set omission vs the review union rule; SC-005 equality unsatisfiable as written; C-213/C-214 tasks-side fixture legs uncarriered), plus 17 MEDIUM and 9 LOW. H pass: 15/15 unchecked [Gap] items dispositioned (4 raised as findings, 11 covered-by). No artifact was written; git status --porcelain stayed empty. Execution-shape deviation disclosed: the validation wave ran 9 concurrent units against a declared bound of min(slot_cap 6, ceiling 4) = 4 — the reading engine recorded a bound-violation (effective 9 > 4).

## Optimization Points
- token-efficiency: the analyze skill fixed coverage step documents `account-clause-coverage.py --spec <spec-dir>` while the engine declares `--spec-dir` (skills/internal/analyze-artifacts/SKILL.md:109 + its .specify mirror + templates/commands/analyze.md:54); a deterministic cross-check against the engine interface would catch stale flag pointers.
- concurrency: Recipe 7 says one external process per finding, all in parallel, while concurrency-slot-and-reserve plus the wp-gate ceiling bound a wave at min(6,4)=4; this run dispatched 9 validators and the reading engine measured a bound-violation (effective 9 > 4). The recipe and the bound conflict — state the cap in the recipe or give read-only fan-out its own declared budget.
- process: two detection units were terminated (exit 143) when the harness stopped the parent background task around 12 minutes and were re-dispatched; the analyze skill should state a per-unit time bound or batching rule for external detection so a wave is not lost to the parent-task limit.
- detection-quality: 2 of 9 validated findings were rejected (projection affected-count contradiction; outside addition/deletion escape) and 1 downgraded (hit-count record shape), showing severity over-rating where a qualified reading existed (复述/restated qualifiers, the equality clause covering A/D entries); tighten the propagation-surface derivation for claims that quote a qualified prohibition.
- brief-premise: one validator caught an inaccurate orchestrator brief premise (the brief said 5 files hit by multiple patterns; the evidence shows 4 such files and 5 extra occurrences) — derive counted units explicitly when briefing detectors.
