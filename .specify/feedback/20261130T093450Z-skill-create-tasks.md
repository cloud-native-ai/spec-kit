---
id: "20261130T093450Z-skill-create-tasks"
unit_id: "skill:create-tasks"
unit_type: "skill"
run_id: "r20261129T183000Z-116b-tasks"
scope: "local"
probe: "skill-create-tasks-wrapup"
kind: "internal"
slice: "skills"
feature: "116-red-run-evidence"
feature_id: "116"
disposition: "processed"
partial: false
created: "2026-11-30T09:34:50Z"
summary: "/speckit.tasks for feature 116 (re-dispatch after the pre-repair attempt halted on non-canonical contract clause ids; commits 150a557cf/0147a359e repaired them to the canonical C-<n> form, verified he"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
/speckit.tasks for feature 116 (re-dispatch after the pre-repair attempt halted on non-canonical contract clause ids; commits 150a557cf/0147a359e repaired them to the canonical C-<n> form, verified here by clause_extract md-bold-closed 10/8/8). Produced .specify/specs/116-red-run-evidence/tasks.md: 26 dependency-ordered rows in the doc-feature shape (Setup 4 / Foundational 2 / US1 P1 4 / US2 P1 6 / US3 P2 3 / Polish 7) with the Tests Mode ON banner, the red-first capture duty and SC-006 dogfooding wiring, the 10 planned guard functions and 13 fixtures pinned, and the conditional GATE-5 emitted with the block-scan awk, pattern-count equalities and evidence-path checks. Verification: validate-tasks 0 errors / 4 adjudicated WARNs (1 green-cross-phase partition shape, 3 mention-level parallel-safe); pre-analyze --stage tasks decision=pass 0 errors / 19 expected missing-path advisories; account-clause-coverage status ok (26/26 clauses claimed once, FR 11/11, 0 beyond the frozen baseline); environment probes captured; smoke guard 17 passed / 0 failed names.

## Optimization Points
- 1) Coverage accounting caught what the structural validator cannot: five Polish rows carried the clause mentions without [green:] tags and validate-tasks passed (unclaimed clauses are admissible by design) while account-clause-coverage showed 18/26; running the accountant inside the create-tasks generation loop, not only as a downstream gate, would catch tag omissions before the report. 2) A contract whose clauses span two stories forces a green-cross-phase WARN when the contract file orders surface-side clauses (C-08/C-09) before the owner-side tail clause (C-10); ordering clauses by delivery phase at contract-authoring time, or declaring the intra-contract partition per phase in the contract itself, would remove a recurring adjudication. 3) The plan-stage clause-form defect surfaced only at the first consumer (tasks) and cost a full halt plus re-dispatch; a plan-stage clause count through clue_extract (or the accountant's FR lane) is a one-command early gate. 4) The write-target heuristic in validate-tasks classifies prose mentions inside a row as writes; three of four WARNs here were mention-only, so the report must adjudicate by actual write targets — accurate but costly, and a pointer-governor convention written into the tasks-template Format section would reduce the noise.
