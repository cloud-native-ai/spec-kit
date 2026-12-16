# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `128-requirements-sc-acceptance` |
| **基准** | `fe42d3166f78b200eacf8036fc195ba8566817b8` (`fe42d3166`) |
| **目标** | `6dba1bc73bac982f349678cd14b484878067d320` (`6dba1bc73`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-16T11:29:19Z` |

## 变更概览

```
 .../records/20261216T111028558635Z-afad5882.json   |     1 +
 .specify/features.md                               |     4 +-
 .../features/128-requirements-sc-acceptance.md     |     7 +-
 .../feedback/20261216T111036Z-speckit-review.md    |    26 +
 ...Z-128a-128-requirements-sc-acceptance-review.md |    32 +
 .specify/scripts/python/validate-requirements.py   |    64 +-
 ...nation-speckit-review-r20261216t075252z-128a.md |   202 +
 .../declarations/facts/driver-gate-roster.yaml     |     1 +
 .../shared/guidelines/requirements-guidelines.md   |    53 +-
 .specify/shared/workflow/acceptance-hardening.md   |    18 +
 .specify/shared/workflow/expression-gates.md       |     4 +-
 .specify/skills/internal/create-plan/SKILL.md      |     9 +-
 .../skills/internal/create-requirements/SKILL.md   |    24 +-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   |   133 +
 .../baseline-failed.txt                            |   285 +
 .../checklists/requirements.md                     |     7 +
 .../checkpoints/07-implement.md                    |    49 +
 .../128-requirements-sc-acceptance/code-review.md  |   410 +
 .../128-requirements-sc-acceptance/data-model.md   |     2 +-
 .../specs/128-requirements-sc-acceptance/plan.md   |    10 +-
 .../specs/128-requirements-sc-acceptance/review.md |   403 +
 .../specs/128-requirements-sc-acceptance/tasks.md  |    94 +-
 .../test-evidence/affected-suite-failed.names.txt  |    10 +
 .../test-evidence/affected-suite-run.txt           |   363 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/distribution-check.txt           |    73 +
 .../test-evidence/e2-baseline-run.txt              | 11421 +++++++++++++++++++
 .../test-evidence/implement.jsonl                  |     2 +
 .../test-evidence/mirror-parity-final.txt          |    48 +
 .../test-evidence/mirror-refresh-verify.txt        |    64 +
 .../test-evidence/pre-change-measurements.md       |   208 +
 .../test-evidence/quickstart-run.md                |   399 +
 .../test-evidence/red-first-2026-12-16.txt         |   798 ++
 .../test-evidence/red-first-evidence.md            |    15 +
 .../test-evidence/review-arc.json                  |    38 +
 .../test-evidence/review-arc.stdout.txt            |     6 +
 .../test-evidence/review-code-review-steps.txt     |   301 +
 .../test-evidence/review-new-failures.txt          |     6 +
 .../test-evidence/review-p0-validation.txt         |    54 +
 .../test-evidence/review-repair-gates.txt          |    85 +
 .../test-evidence/review-repair-r1.md              |    69 +
 .../test-evidence/review-repair-selection.txt      |   481 +
 .../test-evidence/review-repair-targeted.names.txt |   206 +
 .../test-evidence/review-repair-targeted.txt       |  8801 ++++++++++++++
 .../test-evidence/review-selection.txt             |   263 +
 .../test-evidence/review-targeted.names.txt        |   173 +
 .../test-evidence/review-targeted.txt              |  7647 +++++++++++++
 .../test-evidence/review.jsonl                     |     1 +
 .../test-evidence/scope-closure.txt                |   309 +
 .../test-evidence/smoke-2026-12-16.txt             |    21 +
 .../test-evidence/stage-evidence-index.md          |    45 +
 .../test-evidence/test-budget-audit-implement.txt  |     5 +
 .../test-evidence/u4-guard-run.txt                 |   116 +
 .../test-evidence/u4-rerun.json                    |    38 +
 .../test-evidence/us1-guard-run.txt                |    49 +
 .../test-evidence/us2-guard-run.txt                |   112 +
 .../test-evidence/us3-guard-run.txt                |   145 +
 .../test-evidence/us3-non-retroactive.txt          |    48 +
 .../test-evidence/us4-osot-check.txt               |   172 +
 .../test-evidence/us4-scope-readings.txt           |    75 +
 .../test-evidence/us5-corpus-safety.txt            |   137 +
 .../test-evidence/us5-repin-check.txt              |   112 +
 .../test-evidence/us6-closed-set-claim.txt         |    76 +
 .../test-evidence/us6-plan-boundary.txt            |    94 +
 .../test-evidence/us6-writing-compliance.txt       |   235 +
 .../test-evidence/verbatim-check-implement.txt     |    23 +
 .../test-evidence/workspace-implement.json         |   298 +
 .../test-evidence/zero-new-mechanism.txt           |    81 +
 .../128-requirements-sc-acceptance/verification.md |   477 +
 .specify/templates/plan-template.md                |    21 +
 .specify/templates/requirements-template.md        |    43 +-
 docs/reference/commands/requirements.md            |     6 +-
 scripts/python/validate-requirements.py            |    64 +-
 shared/declarations/facts/driver-gate-roster.yaml  |     1 +
 shared/guidelines/requirements-guidelines.md       |    53 +-
 shared/workflow/acceptance-hardening.md            |    18 +
 shared/workflow/expression-gates.md                |     4 +-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   |   133 +
 skills/internal/create-plan/SKILL.md               |     9 +-
 skills/internal/create-requirements/SKILL.md       |    24 +-
 templates/plan-template.md                         |    21 +
 templates/requirements-template.md                 |    43 +-
 tests/contract/test_checker_form.py                |    10 +-
 .../test_expected_artifact_set_contract.py         |     1 +
 tests/contract/test_expression_gate_wiring.py      |     6 +-
 tests/contract/test_requirements_checker.py        |    17 +-
 .../test_requirements_sc_scope_contract.py         |   443 +
 .../test_requirements_sections_contract.py         |   430 +
 tests/contract/test_sc_acceptance_gate_contract.py |   597 +
 .../test_tech_agnostic_exception_contract.py       |   331 +
 .../acceptance-hardening/inherited-clean/plan.md   |     7 +
 .../inherited-mutation/plan.md                     |     7 +
 .../fixtures/acceptance-hardening/positive/plan.md |     7 +
 .../acceptance-hardening/premise-mutation/plan.md  |     7 +
 .../runtime-gap-mutation/plan.md                   |     7 +
 .../acceptance-hardening/runtime-zero-row/plan.md  |     7 +
 tests/fixtures/expression_line/requirements.md     |     4 +
 .../class/execution-sample/requirements.md         |    28 +
 .../class/expression-sample/requirements.md        |    28 +
 .../gate/covered-source-a/plan.md                  |     3 +
 .../gate/covered-source-a/requirements.md          |    36 +
 .../gate/covered-source-b/plan.md                  |    24 +
 .../gate/covered-source-b/requirements.md          |    37 +
 .../gate/duplicate-invalid/plan.md                 |    25 +
 .../gate/duplicate-invalid/requirements.md         |    37 +
 .../gate/empty-evidence/plan.md                    |    24 +
 .../gate/empty-evidence/requirements.md            |    37 +
 .../gate/empty-scenario/plan.md                    |    24 +
 .../gate/empty-scenario/requirements.md            |    37 +
 .../gate/missing-sc/plan.md                        |    23 +
 .../gate/missing-sc/requirements.md                |    37 +
 .../requirements-sc-acceptance/gate/no-sc/plan.md  |    17 +
 .../gate/no-sc/requirements.md                     |    28 +
 .../gate/prose-only/plan.md                        |    17 +
 .../gate/prose-only/requirements.md                |    34 +
 .../gate/unknown-sc/plan.md                        |    24 +
 .../gate/unknown-sc/requirements.md                |    36 +
 .../sections/empty-assumptions.md                  |    28 +
 .../sections/h3-assumptions.md                     |    28 +
 .../sections/legacy-undeclared.md                  |    22 +
 .../sections/missing-assumptions.md                |    24 +
 .../sections/none-assumptions.md                   |    28 +
 .../sections/valid-declared.md                     |    28 +
 tests/unit/test_pre_analyze_clause_form.py         |     6 +-
 124 files changed, 39020 insertions(+), 97 deletions(-)
```

---

## Review 意见


### 👍 [PRAISE] tests/unit/test_pre_analyze_clause_form.py (Line 68)

> Review round-1 blocking F1 closed: the _spec() plan fixture now appends a valid ## Success Criteria Acceptance Coverage row covering SC-001 (ordered Given/When/Then scenario + non-empty evidence cell, C-301 predicate satisfied). The four returncode==0 assertions are unchanged between db1e4ecbd and 6dba1bc73 (diff touches only the fixture). Independent re-runs via scripts/bash/run-tests.sh: fixed modules 40 passed (rc 0, names empty); round-2 targeted-set-v1 53-file set (stage_base=6dba1bc73) 39 failed / 748 passed, all 39 failed names in the frozen 285 baseline, comm -13 = 0, FIXED 6 / NEW 0.

<sub>19:29:30</sub>


### 👍 [PRAISE] shared/workflow/expression-gates.md (Line 48)

> Review round-1 blocking F2 closed: the G-plan-fact operator cell points at the coverage-semantics owner section without restating its title (shared/workflow/acceptance-hardening.md 的覆盖语义章节（标题与锚由 owner 持有，不复写）) and keeps the check-name roster pointer (shared/declarations/facts/driver-gate-roster.yaml); no code-type operator token (coverage) remains in the cell. Mirror byte-identical (cmp rc 0) and sync-mirrors.py --check rc 0; tests/contract/test_isomorphism_map.py 27 passed. C-304 assertion in test_sc_acceptance_gate_contract.py:459 tracks owner path + semantics wording, within the C-304 contract boundary (owner pointer + roster pointer, no roster copy).

<sub>19:29:30</sub>


### 👍 [PRAISE] tests/contract/test_tech_agnostic_exception_contract.py (Line 238)

> Round-1 suggestion 1 applied: SCOPE_WORDS now carries class-scoped wording only (expression / execution / flow class / flow_class / class-scoped / class scoped / class-scope / 类作用域 / 按类); generic owner / exception / scope / requirements-guidelines.md tokens and the \bclass\b fallback were removed, so the C-205 scan tests the wording rather than mere pointer presence. Module stays green in the round-2 targeted run.

<sub>19:29:30</sub>


### 👍 [PRAISE] tests/contract/test_requirements_sc_scope_contract.py (Line 261)

> Round-1 suggestion 2 applied: C-404 now calls copy_local_templates(tmp_path / 'fresh-init', 'qoder', 'sh') and asserts the fresh copies of plan-template.md (coverage heading) and requirements-template.md (three new section headings) arrive, making the distribution leg regression-proof. Module stays green in the round-2 targeted run.

<sub>19:29:30</sub>


> **未提交范围（未评审）**: 9 个未提交路径未计入本次评审对象（.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc.json, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc.stdout.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-code-review-steps.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-fixed-modules.names.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-fixed-modules.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-new-failures.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-selection.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-targeted.names.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=fe42d3166f78b200eacf8036fc195ba8566817b8
head=6dba1bc73bac982f349678cd14b484878067d320
base_source=explicit
renderer=text
changed_files=124
judged_files=70
skipped_files=54
gap_files=0
lines_added=3851
lines_deleted=97
file.001.path=.specify/exec-quant/records/20261216T111028558635Z-afad5882.json
file.001.verdict=skipped
file.001.reason=generated
file.002.path=.specify/features.md
file.002.verdict=reviewed
file.003.path=.specify/features/128-requirements-sc-acceptance.md
file.003.verdict=reviewed
file.004.path=.specify/feedback/20261216T111036Z-speckit-review.md
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.specify/retention/closeout/20261216T111049Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-review.md
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.specify/scripts/python/validate-requirements.py
file.006.verdict=reviewed
file.007.path=.specify/session/20261216T111028Z-run-determination-speckit-review-r20261216t075252z-128a.md
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.specify/shared/declarations/facts/driver-gate-roster.yaml
file.008.verdict=reviewed
file.009.path=.specify/shared/guidelines/requirements-guidelines.md
file.009.verdict=reviewed
file.010.path=.specify/shared/workflow/acceptance-hardening.md
file.010.verdict=reviewed
file.011.path=.specify/shared/workflow/expression-gates.md
file.011.verdict=reviewed
file.012.path=.specify/skills/internal/create-plan/SKILL.md
file.012.verdict=reviewed
file.013.path=.specify/skills/internal/create-requirements/SKILL.md
file.013.verdict=reviewed
file.014.path=.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py
file.014.verdict=reviewed
file.015.path=.specify/specs/128-requirements-sc-acceptance/baseline-failed.txt
file.015.verdict=skipped
file.015.reason=generated
file.016.path=.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md
file.016.verdict=reviewed
file.017.path=.specify/specs/128-requirements-sc-acceptance/checkpoints/07-implement.md
file.017.verdict=skipped
file.017.reason=non-code-file
file.018.path=.specify/specs/128-requirements-sc-acceptance/code-review.md
file.018.verdict=skipped
file.018.reason=non-code-file
file.019.path=.specify/specs/128-requirements-sc-acceptance/data-model.md
file.019.verdict=reviewed
file.020.path=.specify/specs/128-requirements-sc-acceptance/plan.md
file.020.verdict=reviewed
file.021.path=.specify/specs/128-requirements-sc-acceptance/review.md
file.021.verdict=skipped
file.021.reason=non-code-file
file.022.path=.specify/specs/128-requirements-sc-acceptance/tasks.md
file.022.verdict=reviewed
file.023.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-failed.names.txt
file.023.verdict=skipped
file.023.reason=generated
file.024.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-run.txt
file.024.verdict=skipped
file.024.reason=generated
file.025.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/closure-verdict.json
file.025.verdict=skipped
file.025.reason=generated
file.026.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/distribution-check.txt
file.026.verdict=skipped
file.026.reason=generated
file.027.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/e2-baseline-run.txt
file.027.verdict=skipped
file.027.reason=generated
file.028.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/implement.jsonl
file.028.verdict=skipped
file.028.reason=generated
file.029.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-parity-final.txt
file.029.verdict=skipped
file.029.reason=generated
file.030.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-refresh-verify.txt
file.030.verdict=skipped
file.030.reason=generated
file.031.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/pre-change-measurements.md
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/quickstart-run.md
file.032.verdict=skipped
file.032.reason=generated
file.033.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt
file.033.verdict=skipped
file.033.reason=generated
file.034.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-evidence.md
file.034.verdict=skipped
file.034.reason=generated
file.035.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.json
file.035.verdict=skipped
file.035.reason=generated
file.036.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.stdout.txt
file.036.verdict=skipped
file.036.reason=generated
file.037.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-code-review-steps.txt
file.037.verdict=skipped
file.037.reason=generated
file.038.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-new-failures.txt
file.038.verdict=skipped
file.038.reason=generated
file.039.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-p0-validation.txt
file.039.verdict=skipped
file.039.reason=generated
file.040.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-gates.txt
file.040.verdict=skipped
file.040.reason=generated
file.041.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-r1.md
file.041.verdict=skipped
file.041.reason=generated
file.042.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-selection.txt
file.042.verdict=skipped
file.042.reason=generated
file.043.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-targeted.names.txt
file.043.verdict=skipped
file.043.reason=generated
file.044.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-targeted.txt
file.044.verdict=skipped
file.044.reason=generated
file.045.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-selection.txt
file.045.verdict=skipped
file.045.reason=generated
file.046.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.names.txt
file.046.verdict=skipped
file.046.reason=generated
file.047.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.txt
file.047.verdict=skipped
file.047.reason=generated
file.048.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/review.jsonl
file.048.verdict=skipped
file.048.reason=generated
file.049.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/scope-closure.txt
file.049.verdict=skipped
file.049.reason=generated
file.050.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt
file.050.verdict=skipped
file.050.reason=generated
file.051.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/stage-evidence-index.md
file.051.verdict=skipped
file.051.reason=generated
file.052.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/test-budget-audit-implement.txt
file.052.verdict=skipped
file.052.reason=generated
file.053.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/u4-guard-run.txt
file.053.verdict=skipped
file.053.reason=generated
file.054.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/u4-rerun.json
file.054.verdict=skipped
file.054.reason=generated
file.055.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us1-guard-run.txt
file.055.verdict=skipped
file.055.reason=generated
file.056.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us2-guard-run.txt
file.056.verdict=skipped
file.056.reason=generated
file.057.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-guard-run.txt
file.057.verdict=skipped
file.057.reason=generated
file.058.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-non-retroactive.txt
file.058.verdict=skipped
file.058.reason=generated
file.059.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-osot-check.txt
file.059.verdict=skipped
file.059.reason=generated
file.060.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-scope-readings.txt
file.060.verdict=skipped
file.060.reason=generated
file.061.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-corpus-safety.txt
file.061.verdict=skipped
file.061.reason=generated
file.062.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-repin-check.txt
file.062.verdict=skipped
file.062.reason=generated
file.063.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-closed-set-claim.txt
file.063.verdict=skipped
file.063.reason=generated
file.064.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-plan-boundary.txt
file.064.verdict=skipped
file.064.reason=generated
file.065.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-writing-compliance.txt
file.065.verdict=skipped
file.065.reason=generated
file.066.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check-implement.txt
file.066.verdict=skipped
file.066.reason=generated
file.067.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/workspace-implement.json
file.067.verdict=skipped
file.067.reason=generated
file.068.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/zero-new-mechanism.txt
file.068.verdict=skipped
file.068.reason=generated
file.069.path=.specify/specs/128-requirements-sc-acceptance/verification.md
file.069.verdict=reviewed
file.070.path=.specify/templates/plan-template.md
file.070.verdict=reviewed
file.071.path=.specify/templates/requirements-template.md
file.071.verdict=reviewed
file.072.path=docs/reference/commands/requirements.md
file.072.verdict=reviewed
file.073.path=scripts/python/validate-requirements.py
file.073.verdict=reviewed
file.074.path=shared/declarations/facts/driver-gate-roster.yaml
file.074.verdict=reviewed
file.075.path=shared/guidelines/requirements-guidelines.md
file.075.verdict=reviewed
file.076.path=shared/workflow/acceptance-hardening.md
file.076.verdict=reviewed
file.077.path=shared/workflow/expression-gates.md
file.077.verdict=reviewed
file.078.path=skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
file.078.verdict=reviewed
file.079.path=skills/internal/create-plan/SKILL.md
file.079.verdict=reviewed
file.080.path=skills/internal/create-requirements/SKILL.md
file.080.verdict=reviewed
file.081.path=templates/plan-template.md
file.081.verdict=reviewed
file.082.path=templates/requirements-template.md
file.082.verdict=reviewed
file.083.path=tests/contract/test_checker_form.py
file.083.verdict=reviewed
file.084.path=tests/contract/test_expected_artifact_set_contract.py
file.084.verdict=reviewed
file.085.path=tests/contract/test_expression_gate_wiring.py
file.085.verdict=reviewed
file.086.path=tests/contract/test_requirements_checker.py
file.086.verdict=reviewed
file.087.path=tests/contract/test_requirements_sc_scope_contract.py
file.087.verdict=reviewed
file.088.path=tests/contract/test_requirements_sections_contract.py
file.088.verdict=reviewed
file.089.path=tests/contract/test_sc_acceptance_gate_contract.py
file.089.verdict=reviewed
file.090.path=tests/contract/test_tech_agnostic_exception_contract.py
file.090.verdict=reviewed
file.091.path=tests/fixtures/acceptance-hardening/inherited-clean/plan.md
file.091.verdict=reviewed
file.092.path=tests/fixtures/acceptance-hardening/inherited-mutation/plan.md
file.092.verdict=reviewed
file.093.path=tests/fixtures/acceptance-hardening/positive/plan.md
file.093.verdict=reviewed
file.094.path=tests/fixtures/acceptance-hardening/premise-mutation/plan.md
file.094.verdict=reviewed
file.095.path=tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md
file.095.verdict=reviewed
file.096.path=tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md
file.096.verdict=reviewed
file.097.path=tests/fixtures/expression_line/requirements.md
file.097.verdict=reviewed
file.098.path=tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md
file.098.verdict=reviewed
file.099.path=tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md
file.099.verdict=reviewed
file.100.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/plan.md
file.100.verdict=reviewed
file.101.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/requirements.md
file.101.verdict=reviewed
file.102.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/plan.md
file.102.verdict=reviewed
file.103.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/requirements.md
file.103.verdict=reviewed
file.104.path=tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/plan.md
file.104.verdict=reviewed
file.105.path=tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/requirements.md
file.105.verdict=reviewed
file.106.path=tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/plan.md
file.106.verdict=reviewed
file.107.path=tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/requirements.md
file.107.verdict=reviewed
file.108.path=tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/plan.md
file.108.verdict=reviewed
file.109.path=tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/requirements.md
file.109.verdict=reviewed
file.110.path=tests/fixtures/requirements-sc-acceptance/gate/missing-sc/plan.md
file.110.verdict=reviewed
file.111.path=tests/fixtures/requirements-sc-acceptance/gate/missing-sc/requirements.md
file.111.verdict=reviewed
file.112.path=tests/fixtures/requirements-sc-acceptance/gate/no-sc/plan.md
file.112.verdict=reviewed
file.113.path=tests/fixtures/requirements-sc-acceptance/gate/no-sc/requirements.md
file.113.verdict=reviewed
file.114.path=tests/fixtures/requirements-sc-acceptance/gate/prose-only/plan.md
file.114.verdict=reviewed
file.115.path=tests/fixtures/requirements-sc-acceptance/gate/prose-only/requirements.md
file.115.verdict=reviewed
file.116.path=tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/plan.md
file.116.verdict=reviewed
file.117.path=tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/requirements.md
file.117.verdict=reviewed
file.118.path=tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md
file.118.verdict=reviewed
file.119.path=tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md
file.119.verdict=reviewed
file.120.path=tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md
file.120.verdict=reviewed
file.121.path=tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md
file.121.verdict=reviewed
file.122.path=tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md
file.122.verdict=reviewed
file.123.path=tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md
file.123.verdict=reviewed
file.124.path=tests/unit/test_pre_analyze_clause_form.py
file.124.verdict=reviewed
<!-- coverage-receipt:end -->
