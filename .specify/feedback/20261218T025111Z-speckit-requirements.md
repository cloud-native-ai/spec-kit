---
id: "20261218T025111Z-speckit-requirements"
unit_id: "/speckit.requirements"
unit_type: "command"
run_id: "r20261218T024000Z-133a"
scope: "local"
probe: "speckit-requirements-wrapup"
kind: "internal"
slice: "commands"
feature: "133-loop-state-recovery"
feature_id: "133"
partial: false
created: "2026-12-18T02:51:11Z"
summary: "Requirements stage for line 133-loop-state-recovery: 20 FR / 10 SC written covering 065b (heartbeat-stalled + lifecycle-spine-violation detection, deterministic check-spine validator, lifecycle/watchb"
---

## Review
Requirements stage for line 133-loop-state-recovery: 20 FR / 10 SC written covering 065b (heartbeat-stalled + lifecycle-spine-violation detection, deterministic check-spine validator, lifecycle/watchbeat documentation) and 065c (recover dry-run default + --apply, closed action set, resume/salvage/retry isolation/stop handoff/watch refresh/verify-none, spine recovery record fields, per-line lock + --break-lock, idempotence) aligned with Feature 065 requirements B/C and LS/RC/SP/SN/NR contracts; 065a snapshot/probe/derived compatibility preserved; framework source + runtime mirror dual identity; tests + mutation drills. Readings: validate-requirements status ok (0 error / 0 warning; 395 lines / 30 definition rows / 8 shared strings); pre-analyze --stage requirements decision=pass (0 error / 0 advisory); flow-class lookup execution / - / source=declaration; Input carries both brief §1.1 originals verbatim (63 + 119 chars). Candidate binding Feature 065 recorded only; binding deferred to clarify (template defaults preserved; no feature row/detail created). Deviation: create-new-requirements.sh skipped because branch/spec dir were pre-built by dispatch — spec dir/template edited in place (fixed identity discipline).

## Optimization Points
- create-new-requirements.sh derives the next feature number from spec dirs plus branch names; when the driver pre-creates the line branch and fixed identity, the script would derive a NEW number and git checkout -b a different branch, conflicting with the dispatch identity. Stage must scaffold the spec dir manually from the template; the script needs a no-branch/pre-numbered mode for driver-dispatched runs (observed again on line 133; same class as 123/124/125/129).
- Driver-dispatched stage prompts carry no session-file/token/elapsed source args, so run-determination reports all four quantities not_evaluated for the stage run; the dispatch recipe could pass the known run identity fields it already holds (observed again on line 133).
