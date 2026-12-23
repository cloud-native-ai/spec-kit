---
id: "20261216T080817Z-speckit-requirements"
unit_id: "/speckit.requirements"
unit_type: "command"
run_id: "r20261216T075306Z-127a"
scope: "local"
probe: "speckit-requirements-wrapup"
kind: "internal"
slice: "commands"
feature: "127-deterministic-checklist-gate"
feature_id: "127"
partial: false
created: "2026-12-16T08:08:17Z"
summary: "Requirements stage for line 127-deterministic-checklist-gate: 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs; Flow Class execution / Flow Type -; Input (authorization line + 4 backlog originals) v"
---

## Review
Requirements stage for line 127-deterministic-checklist-gate: 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs; Flow Class execution / Flow Type -; Input (authorization line + 4 backlog originals) verified verbatim against the dispatch brief; validator status ok 0 error / 0 warning (391 lines / 37 definition rows / 5 shared strings); flow-class lookup execution/-/declaration; pre-analyze --stage requirements pass (0 error / 0 advisory); E3 not-run-docs-only (stage_base=3152eaa216f281b881e5df14ca68180fac3e142c); Feature 127 row + detail registered (Draft, Total 120->121). Deviations: create-new-requirements.sh skipped because the driver pre-created the line branch and spec dir scaffold (fixed identity 127, same friction as 123/124/125); wrap-up engines had no session/token/elapsed sources so all four axes recorded not_evaluated.

## Optimization Points
- create-new-requirements.sh derives next number from dirs+branches and would conflict with a driver pre-created line branch/spec dir; a no-branch/pre-numbered mode is still needed for driver-dispatched runs. | run-determination ARG_MANIFEST.determine.source omits --feature/--feature-id, so every compiled Wrap-up line lacks the feature key that driver U4 requires when a spec dir exists; the generating manifest/renderer should carry it (stage also recorded this as backlog row 372). | Driver-dispatched stage prompts still carry no session-file/token/elapsed sources, so run-determination reports all four quantities not_evaluated for every stage run.
