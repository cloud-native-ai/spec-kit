---
id: "20261216T080410Z-speckit-requirements"
unit_id: "/speckit.requirements"
unit_type: "command"
run_id: "r20261216T075246Z-129a"
scope: "local"
probe: "speckit-requirements-wrapup"
kind: "internal"
slice: "commands"
feature: "129-docs-evidence-gate"
feature_id: "129"
partial: false
created: "2026-12-16T08:04:10Z"
summary: "Requirements stage for line 129-docs-evidence-gate: 20 FR / 10 SC written covering doc-consistency evidence face defects (inline-code marker detection, untracked not-evaluated deadlock, pointer-only c"
---

## Review
Requirements stage for line 129-docs-evidence-gate: 20 FR / 10 SC written covering doc-consistency evidence face defects (inline-code marker detection, untracked not-evaluated deadlock, pointer-only commit resetting the as-of baseline), docs-utils validate exemption/baseline mechanism and lifecycle, expression-gates.md wiring and gate-then-commit order/readings, CLI/JSON compatibility and source+mirror dual identity. Readings: validate-requirements status ok (0 error / 0 warning; 342 lines / 30 definition rows / 0 shared strings); pre-analyze --stage requirements decision=pass (0 error / 0 advisory); flow-class lookup execution / - / source=declaration; Input carries both backlog originals verbatim against the brief (161 + 193 chars). Defects measured with read-only probes before drafting. Deviation: create-new-requirements.sh skipped because the driver pre-built branch 129-docs-evidence-gate and the script would derive 130 and checkout a new branch — spec dir scaffolded manually from the template (same friction class as lines 123/124/125).

## Optimization Points
- create-new-requirements.sh derives the next feature number from spec dirs plus branch names; when the driver pre-creates the line branch and fixed identity, the script would derive a NEW number and git checkout -b a different branch, conflicting with the dispatch identity. Stage must scaffold the spec dir manually from the template; the script needs a no-branch/pre-numbered mode for driver-dispatched runs (observed again on line 129; same class as 123/124/125).
- Driver-dispatched stage prompts carry no session-file/token/elapsed source args, so run-determination reports all four quantities not_evaluated for the stage run; the dispatch recipe could pass the known run identity fields it already holds (observed again on line 129).
