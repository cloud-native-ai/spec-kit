---
id: "20261204T063103Z-speckit-analyze"
unit_id: "/speckit.analyze"
unit_type: "command"
run_id: "r20261204T042000Z-121a"
scope: "local"
probe: "speckit-analyze-wrapup"
kind: "internal"
slice: "commands"
disposition: "processed"
partial: false
created: "2026-12-04T06:31:03Z"
summary: "Read-only cross-artifact analyze for 121-stateful-skills (round 1). Prerequisite script + flow-class lookup (execution, declaration) -> five deterministic gates green (validate-requirements 0/0; valid"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Read-only cross-artifact analyze for 121-stateful-skills (round 1). Prerequisite script + flow-class lookup (execution, declaration) -> five deterministic gates green (validate-requirements 0/0; validate-tasks PASS 0/0; validate-decision-tensions 0/0 with 1 record; account-clause-coverage FR 13/13, 0 uncovered beyond the frozen 785-name baseline; pre-analyze --stage tasks pass, 72 planned-path advisories). Same-author condition fired: detection delegated to 3 fresh-context read-only detectors over disjoint file pairs; 25 raw findings deduped to 24 in the main table plus 1 rejected appendix entry; 6 CRITICAL/HIGH candidates went to an independent read-only validator wave (5 confirm / 0 downgrade / 1 reject; F-01 rejected on contextual reading of SC-002 as an attribute scan). Final verdict: 0 CRITICAL / 5 HIGH / 11 MEDIUM / 8 LOW; HIGH set = E-01 (T023 templates mirror unsynced), F-02 (SC-003 carrier-content over-claim), F-03 (T024 --only skills matches no mirror pair), F-05 (SC-005 scanner baseline unnamed/unscheduled), G-01 (checklist stage unrecorded in Feature 013). CHK accountability 40/40 (6 raised / 33 covered-by / 1 deferred / 0 undispositioned). Zero artifact writes; git status byte-identical before/after the waves.

## Optimization Points
- 1) dispatch.sh resolves PROMPT_FILE only at CLI launch, after `cd "${WORKDIR}"`; external-dispatch-recipes.md Recipe 7 shows a brief path that reads as workdir-relative, but with an absolute workdir a relative path fails at `cat` and the worker exits 42 (observed twice). Recipe 7 should require an absolute brief path, or dispatch.sh should resolve it before cd.
- 2) The analyze skill mandates one external process per finding but ships no launcher; concurrent/overlapping waves then collide because the artifact-triplet label derives only from the finding id, so a relaunch clobbers a still-running wave's .jsonl/.live.log/.status. A reference launcher with a per-wave label prefix plus a concurrency cap (3 workers completed cleanly; 6-way concurrency did not terminate cleanly) would remove both failure modes.
- 3) token-efficiency: gate readings were captured once and reused, and detector/validator raw streams are the retained evidence (single-run evidence discipline). Avoidable spend was concentrated in the two aborted validator launches (relative-brief-path bug; duplicated overlapping wave) — a pre-dispatch path-existence probe and a one-wave-per-label guard would have caught both.
