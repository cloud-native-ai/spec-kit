# E3 test-run rows — Feature 117 implement stage

Every middle verification run below is `selection_basis=targeted-set-v1` and goes through the single entry `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/local/bin/python3`. The single full-suite baseline is the E2 row in the state spine (`.specify/state/117-plan-fact-impact.md`); no second full run was made.

| seq | slot | stage | selection_basis | command | rc | passed/failed | failed_names_path | evidence_ptr |
|-----|------|-------|-----------------|---------|----|---------------|-------------------|--------------|
| 2 | t010-red | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q --names-out …/red-t010-names.txt` | 1 | 5/11 | `test-evidence/red-t010-names.txt` | `test-evidence/red-t010.txt` |
| 3 | seeded-fixture | implement | targeted-set-v1 | `run-tests.sh tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py -q` | 0 | 3/0 | — | `test-evidence/seeded-fixture.txt` |
| 4 | t014-red | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_expected_artifact_set_contract.py -q --names-out …/red-t014-names.txt` | 1 | 8/11 | `test-evidence/red-t014-names.txt` | `test-evidence/red-t014.txt` |
| 5 | t019-red | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_planned_delivery_projection_contract.py -q --names-out …/red-t019-names.txt` | 1 | 3/6 | `test-evidence/red-t019-names.txt` | `test-evidence/red-t019.txt` |
| 6 | t023-red | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_plan_stage_workflow_contract.py -q --names-out …/red-t023-names.txt` | 1 | 0/4 | `test-evidence/red-t023-names.txt` | `test-evidence/red-t023.txt` |
| 7 | t010-green | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q` | 0 | 16/0 | — | `test-evidence/us1-green.txt` |
| 8 | t018-green | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_expected_artifact_set_contract.py -q` | 0 | 19/0 | — | `test-evidence/us2-green.txt` |
| 9 | t022-green | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_planned_delivery_projection_contract.py -q` | 0 | 9/0 | — | `test-evidence/us3-green.txt` |
| 10 | t026-green | implement | targeted-set-v1 | `run-tests.sh tests/contract/test_plan_stage_workflow_contract.py -q` | 0 | 4/0 | — | `test-evidence/us-workflow-green.txt` |
| 11 | touched-regression | implement | targeted-set-v1 | `run-tests.sh <29 paths: 24 existing owner-referencing modules + 4 new contract modules + seeded fixture test> -q --names-out …/current-touched-failed-names.txt` | 1 | 568/19 | `test-evidence/current-touched-failed-names.txt` | `test-evidence/touched-regression.txt` |
| 12 | review-smoke | review | targeted-set-v1 | `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py -q` | 0 | 19/0 | — | `test-evidence/review-smoke.txt` |
| 13 | review-touched-regression | review | targeted-set-v1 | `run-tests.sh <same 29 paths as row 11> -q --names-out …/review-touched-failed-names.txt` | 1 | 568/19 | `test-evidence/review-touched-failed-names.txt` | `test-evidence/review-touched-regression.txt` |

Rows 12–13 are the review stage's own re-measurement at HEAD `6e2a7493a` (`stage_base=3c66a23db`). Row 12 re-runs the feature's recorded smoke command verbatim; row 13 re-runs row 11's exact 29-path selection so the regression reading is re-measured rather than assumed unchanged. Row 13's failing-name set is byte-identical to row 11's (`diff` on the two sorted lists is empty) and `comm -13 baseline-failed.txt review-touched-failed-names.txt` is empty — 0 new names against the same 226-name E2 baseline.

Row 2/4/5/6 are the red phases (test modules authored before the implementation edits; the template/skill sections and step were absent). Rows 7–10 are the green phases that claim the green points.

Row 11's 19 failing names are **all pre-existing**: `comm -13 baseline-failed.txt current-touched-failed-names.txt` is empty (0 new names against the E2 full-suite baseline of 226) and the six recorded pre-change names of the touched subset are all still present. The 19 names live in modules that already failed on the baseline tree (`test_expression_compatibility`, `test_gate_wiring_081`, `test_run_skills_wiring`, `test_seal_boundaries`, plus the six-name subset); no failure names this feature's spec or template sections.