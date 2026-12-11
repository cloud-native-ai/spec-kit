---
id: "20261207T103458Z-skill-code-review"
unit_id: "skill:code-review"
unit_type: "skill"
run_id: "r20261207T103418Z-117-review"
scope: "local"
probe: "skill-code-review-wrapup"
kind: "internal"
slice: "skills"
feature: "117-plan-fact-impact"
feature_id: "117"
disposition: "processed"
partial: false
created: "2026-12-07T10:34:58Z"
summary: "receipt defaults every changed file to verdict=reviewed when no --skip-with-reason is given, so a caller that read only the code paths still emits a full-coverage receipt; and because any legal skip s"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
receipt defaults every changed file to verdict=reviewed when no --skip-with-reason is given, so a caller that read only the code paths still emits a full-coverage receipt; and because any legal skip sets segment_verdict=not-evaluated (C-37), a delta containing evidence or record files can never reach pass, which makes not-evaluated the normal outcome rather than a signal

## Optimization Points
- the correct order is: run receipt once to see the default, then re-run with explicit --skip-with-reason selectors; the script silently carries the first run's reviewed verdicts forward
