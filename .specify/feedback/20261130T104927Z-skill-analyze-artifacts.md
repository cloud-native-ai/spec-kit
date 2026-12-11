---
id: "20261130T104927Z-skill-analyze-artifacts"
unit_id: "skill:analyze-artifacts"
unit_type: "skill"
run_id: "r20261130T104902Z-115an"
scope: "local"
probe: "skill-analyze-artifacts-wrapup"
kind: "internal"
slice: "skills"
feature: "115-closure-hard-gate"
feature_id: "115"
disposition: "processed"
partial: false
created: "2026-11-30T10:49:27Z"
summary: "Analyze round 1 (read-only) delivered a FAIL gate verdict: a 3-domain detection wave (W2 attempt 1 hit the model output limit and was killed; re-dispatched as W2a/W2b, both complete), then 6 fresh-con"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Analyze round 1 (read-only) delivered a FAIL gate verdict: a 3-domain detection wave (W2 attempt 1 hit the model output limit and was killed; re-dispatched as W2a/W2b, both complete), then 6 fresh-context read-only validators — all 6 HIGH confirmed (0 downgrade / 0 reject). Findings cluster on the measurement instruments (SC-001 / SC-002 / SC-003, FR-005's guard anchor) and on the containment fan-out (SC-005 / C-204 / E-7 baseline referent and class completeness). The coverage accountant returned baseline-missing and was surfaced as a phase-visible problem with both recorded owner readings. Read-only proof held: git status --porcelain empty across both waves.

## Optimization Points
- Fix `.specify/skills/internal/analyze-artifacts/SKILL.md:109`: it invokes `account-clause-coverage.py --spec <spec-dir>`, but the engine rejects `--spec` and accepts a positional target or `--spec-dir` (in-passing correction applied this run). token-efficiency
- Pre-split analyze design domains to <=3 artifact files by default and pass an explicit output-token budget in the brief: the 6-file design domain hit stop_reason=max_tokens, stalled, and needed a split re-dispatch (one worker run lost). token-efficiency
- Launch a settle-monitor at dispatch time instead of polling status files: repeated status reads consumed turns without new information. token-efficiency
- Align the coverage-baseline freeze timing across owner texts: analyze-artifacts expects a tasks-frozen `<spec-dir>/coverage-baseline.txt` while create-tasks (runtime-evidence landing points) and implement-feature Step 0 place the freeze at implement entry (scheduled as tasks T003).
- Feature 115 repair targets from the analyze report: SC-005 / C-204 / E-7 fan-out enumeration + baseline referent; SC-001 fixture classes and stale-class decidability; SC-002 U4 refusal measurement; SC-003 module-set closure; C-103 green-point timing (T009 -> after T011).
