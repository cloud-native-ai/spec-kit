# closure-repair-r1 — closure-slot new failure repaired

- Trigger: E2 closure slot full suite (`final-failed.txt`, 283 entries) reported **1 new failure name** vs the frozen baseline (285):
  `tests/contract/test_requirements_sc_scope_contract.py::test_c406_zero_new_mechanism_structural_checks`
  (`comm -13 baseline-failed.txt final-failed.txt` → 1; fixed 3).
- Root cause: the new owner document `shared/definitions/pre-action-structure-review-definitions.md` Boundaries bullet used the literal phrase "confirmation gates remain authoritative"; the confirmation-gate scanner's closed blocking pattern `confirmation gate` matched that line and counted an extra blocking gate (30 → 31, `destructive: 22 → 23`), while the existing contract test pins the count at 30 (test C-406).
- Repair (gate neutrality by wording — no scanner pattern widened, no pinned test weakened):
  - reworded that one Boundaries bullet to "the gate criteria and destructive list stay owned there ..." (the path `shared/guidelines/confirmation-gates.md` and the pointer obligation stay in place);
  - mirror re-generated with `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` (never hand-edited); `--check` rc 0; source/mirror `cmp` identical;
  - reading after fix: `scan-confirmation-gates.py --summary` → blocking confirmation gates: 30 (destructive 22 / governance_kept 7 / reversible 1), violations 0;
  - guards re-run via the sole test entry: `test_requirements_sc_scope_contract.py::test_c406_zero_new_mechanism_structural_checks` + `test_structure_review_owner.py` + `test_structure_review_declarations.py` → 21 passed;
  - `verification.md` SC-008_value updated to the restored reading (30).
- Evidence: `.specify/specs/131-pre-action-structure-review/test-evidence/closure-repair-r1.txt`
