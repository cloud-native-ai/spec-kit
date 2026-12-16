# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `128-requirements-sc-acceptance` |
| **基准** | `fe42d3166f78b200eacf8036fc195ba8566817b8` (`fe42d3166`) |
| **目标** | `db1e4ecbdea4caa8091ae28126308365f3f0605f` (`db1e4ecbd`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-16T11:08:16Z` |

## 变更概览

```
 .specify/features.md                               |     4 +-
 .../features/128-requirements-sc-acceptance.md     |     7 +-
 .specify/scripts/python/validate-requirements.py   |    64 +-
 .../declarations/facts/driver-gate-roster.yaml     |     1 +
 .../shared/guidelines/requirements-guidelines.md   |    53 +-
 .specify/shared/workflow/acceptance-hardening.md   |    18 +
 .specify/shared/workflow/expression-gates.md       |     4 +-
 .specify/skills/internal/create-plan/SKILL.md      |     9 +-
 .../skills/internal/create-requirements/SKILL.md   |    24 +-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   |   133 +
 .../baseline-failed.txt                            |   285 +
 .../checklists/requirements.md                     |     7 +
 .../128-requirements-sc-acceptance/data-model.md   |     2 +-
 .../specs/128-requirements-sc-acceptance/plan.md   |     2 +-
 .../specs/128-requirements-sc-acceptance/tasks.md  |    92 +-
 .../test-evidence/affected-suite-failed.names.txt  |    10 +
 .../test-evidence/affected-suite-run.txt           |   363 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/distribution-check.txt           |    73 +
 .../test-evidence/e2-baseline-run.txt              | 11421 +++++++++++++++++++
 .../test-evidence/implement.jsonl                  |     1 +
 .../test-evidence/mirror-parity-final.txt          |    48 +
 .../test-evidence/mirror-refresh-verify.txt        |    64 +
 .../test-evidence/pre-change-measurements.md       |   208 +
 .../test-evidence/quickstart-run.md                |   399 +
 .../test-evidence/red-first-2026-12-16.txt         |   798 ++
 .../test-evidence/red-first-evidence.md            |    15 +
 .../test-evidence/scope-closure.txt                |   309 +
 .../test-evidence/smoke-2026-12-16.txt             |    21 +
 .../test-evidence/stage-evidence-index.md          |    45 +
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
 .../test-evidence/zero-new-mechanism.txt           |    81 +
 .../128-requirements-sc-acceptance/verification.md |   429 +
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
 .../test_requirements_sc_scope_contract.py         |   425 +
 .../test_requirements_sections_contract.py         |   430 +
 tests/contract/test_sc_acceptance_gate_contract.py |   597 +
 .../test_tech_agnostic_exception_contract.py       |   334 +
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
 98 files changed, 19234 insertions(+), 92 deletions(-)
```

---

## Review 意见


### 🔴 [BLOCKING] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 1571)

> The new blocking plan-stage check sc-acceptance-coverage (invoked here at if args.stage == "plan") breaks 4 existing unit tests in tests/unit/test_pre_analyze_clause_form.py: their _spec() plan fixtures define SC-001 with no acceptance-scenario link, so _run(spec, "plan") returns decision=fail errors=1 (sc-acceptance-coverage: SC-001 has no acceptance-scenario coverage link) and the four returncode == 0 assertions fail. None of the 4 failing names is in the frozen baseline baseline-failed.txt (285 names); the review targeted-set-v1 run (245 files, stage_base=db1e4ecbd) reports all 4 as NEW failures. Update the fixture helper or callers in the same trip (C-308 fixture compatibility) or narrow the check scope so existing plan-stage unit fixtures stay green; blocking.

<sub>19:08:22</sub>


### 🔴 [BLOCKING] shared/workflow/expression-gates.md (Line 48)

> The G-plan-fact operator cell now contains the word Coverage via the pointer text "Success Criteria Acceptance Coverage". tests/contract/test_isomorphism_map.py CODE_OPERATORS includes "coverage" (line 84), so the C-11 guard test_gate_operator_column_carries_no_code_type_operator and the real-tree test_engine_reports_eight_stages_six_gates_and_zero_findings both fail with code-operator-in-expression-gates for the plan row. Neither test name is in the frozen baseline baseline-failed.txt; the review targeted-set-v1 run reports both as NEW failures. Reword the pointer so the gate-owner operator column carries no code-type operator token while still pointing at the semantics owner and roster; blocking.

<sub>19:08:22</sub>


### 🟠 [IMPORTANT] .specify/specs/128-requirements-sc-acceptance/checklists/requirements.md (Line 44)

> The T040 notes quote the fixture example id SC-999 inside the spec directory. pre-analyze-check.py dangling-id scans every markdown file under the spec dir for SC-\d{3}; on the reviewed tree --stage plan / requirements / tasks return decision=fail errors=1 (checklists/requirements.md line 44 references SC-999 which is not defined), contradicting verification.md SC-003 claim 本 spec --stage plan decision=pass. Reword the note to avoid an undefined SC-NNN literal, then re-run pre-analyze-check and refresh the SC-003 reading. important; answer: agreed (fix before seal).

<sub>19:08:22</sub>


### 🟢 [SUGGESTION] tests/contract/test_tech_agnostic_exception_contract.py (Line 245)

> The per-line helper _class_scoped accepts any line containing generic words such as owner, exception, scope or requirements-guidelines.md, so an unconditional sentence that merely mentions a pointer would pass the C-205 scan. Restricting the accepted tokens to class-scoped wording (expression, execution, class-scoped, 类作用域, 按类) would make the guard test the wording rather than the presence of a pointer; non-blocking.

<sub>19:08:22</sub>


### 🟢 [SUGGESTION] tests/contract/test_requirements_sc_scope_contract.py (Line 244)

> test_c404_fresh_init_distribution_shape_covers_both_templates only asserts that copy_local_templates mentions templates and shutil.copy2 and that source/mirror template files exist; it does not exercise a fresh init copy or assert that the new sections arrive. The actual fresh-init run lives only in test-evidence/distribution-check.txt (dated evidence). A fixture-level assertion (copy via copy_local_templates into tmp_path and assert the new headings) would make the distribution leg regression-proof; non-blocking.

<sub>19:08:22</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 1420)

> valid_scenario_cell implements the C-301 decidable predicate faithfully: the US<n> 场景 <m> locator resolving every US<n> against an existing ### User Story <n> heading, else ordered whole-word Given/When/Then. check_sc_acceptance_coverage judges duplicate rows, prose-only mentions and no-SC definitions as specified, and the 9-pair fixture matrix pins each failure class with named SC ids.

<sub>19:08:22</sub>


### 👍 [PRAISE] scripts/python/validate-requirements.py (Line 463)

> check_assumptions_required reuses the declaration-only scope predicate of path-marker (undeclared legacy specs exempt) and reads fence-stripped raw lines via clause_extract for the H2/H3 Assumptions section. The seventh label is registered in LABELS, the module docstring and the REQUIREMENTS_CHECKS pin in the same trip; six fixtures cover missing, empty, explicit None, H3 and legacy.

<sub>19:08:22</sub>


> **未提交范围（未评审）**: 7 个未提交路径未计入本次评审对象（.specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.json, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.stdout.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-code-review-steps.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-new-failures.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-selection.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.names.txt, .specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=fe42d3166f78b200eacf8036fc195ba8566817b8
head=db1e4ecbdea4caa8091ae28126308365f3f0605f
base_source=explicit
renderer=text
changed_files=98
judged_files=69
skipped_files=29
gap_files=0
lines_added=3777
lines_deleted=92
file.01.path=.specify/features.md
file.01.verdict=reviewed
file.02.path=.specify/features/128-requirements-sc-acceptance.md
file.02.verdict=reviewed
file.03.path=.specify/scripts/python/validate-requirements.py
file.03.verdict=reviewed
file.04.path=.specify/shared/declarations/facts/driver-gate-roster.yaml
file.04.verdict=reviewed
file.05.path=.specify/shared/guidelines/requirements-guidelines.md
file.05.verdict=reviewed
file.06.path=.specify/shared/workflow/acceptance-hardening.md
file.06.verdict=reviewed
file.07.path=.specify/shared/workflow/expression-gates.md
file.07.verdict=reviewed
file.08.path=.specify/skills/internal/create-plan/SKILL.md
file.08.verdict=reviewed
file.09.path=.specify/skills/internal/create-requirements/SKILL.md
file.09.verdict=reviewed
file.10.path=.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py
file.10.verdict=reviewed
file.11.path=.specify/specs/128-requirements-sc-acceptance/baseline-failed.txt
file.11.verdict=skipped
file.11.reason=generated
file.12.path=.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md
file.12.verdict=reviewed
file.13.path=.specify/specs/128-requirements-sc-acceptance/data-model.md
file.13.verdict=reviewed
file.14.path=.specify/specs/128-requirements-sc-acceptance/plan.md
file.14.verdict=reviewed
file.15.path=.specify/specs/128-requirements-sc-acceptance/tasks.md
file.15.verdict=reviewed
file.16.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-failed.names.txt
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-run.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/closure-verdict.json
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/distribution-check.txt
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/e2-baseline-run.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/implement.jsonl
file.21.verdict=skipped
file.21.reason=generated
file.22.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-parity-final.txt
file.22.verdict=skipped
file.22.reason=generated
file.23.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/mirror-refresh-verify.txt
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/pre-change-measurements.md
file.24.verdict=skipped
file.24.reason=generated
file.25.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/quickstart-run.md
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-2026-12-16.txt
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/red-first-evidence.md
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/scope-closure.txt
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/stage-evidence-index.md
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us1-guard-run.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us2-guard-run.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-guard-run.txt
file.33.verdict=skipped
file.33.reason=generated
file.34.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us3-non-retroactive.txt
file.34.verdict=skipped
file.34.reason=generated
file.35.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-osot-check.txt
file.35.verdict=skipped
file.35.reason=generated
file.36.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us4-scope-readings.txt
file.36.verdict=skipped
file.36.reason=generated
file.37.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-corpus-safety.txt
file.37.verdict=skipped
file.37.reason=generated
file.38.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us5-repin-check.txt
file.38.verdict=skipped
file.38.reason=generated
file.39.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-closed-set-claim.txt
file.39.verdict=skipped
file.39.reason=generated
file.40.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-plan-boundary.txt
file.40.verdict=skipped
file.40.reason=generated
file.41.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/us6-writing-compliance.txt
file.41.verdict=skipped
file.41.reason=generated
file.42.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check-implement.txt
file.42.verdict=skipped
file.42.reason=generated
file.43.path=.specify/specs/128-requirements-sc-acceptance/test-evidence/zero-new-mechanism.txt
file.43.verdict=skipped
file.43.reason=generated
file.44.path=.specify/specs/128-requirements-sc-acceptance/verification.md
file.44.verdict=reviewed
file.45.path=.specify/templates/plan-template.md
file.45.verdict=reviewed
file.46.path=.specify/templates/requirements-template.md
file.46.verdict=reviewed
file.47.path=docs/reference/commands/requirements.md
file.47.verdict=reviewed
file.48.path=scripts/python/validate-requirements.py
file.48.verdict=reviewed
file.49.path=shared/declarations/facts/driver-gate-roster.yaml
file.49.verdict=reviewed
file.50.path=shared/guidelines/requirements-guidelines.md
file.50.verdict=reviewed
file.51.path=shared/workflow/acceptance-hardening.md
file.51.verdict=reviewed
file.52.path=shared/workflow/expression-gates.md
file.52.verdict=reviewed
file.53.path=skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
file.53.verdict=reviewed
file.54.path=skills/internal/create-plan/SKILL.md
file.54.verdict=reviewed
file.55.path=skills/internal/create-requirements/SKILL.md
file.55.verdict=reviewed
file.56.path=templates/plan-template.md
file.56.verdict=reviewed
file.57.path=templates/requirements-template.md
file.57.verdict=reviewed
file.58.path=tests/contract/test_checker_form.py
file.58.verdict=reviewed
file.59.path=tests/contract/test_expected_artifact_set_contract.py
file.59.verdict=reviewed
file.60.path=tests/contract/test_expression_gate_wiring.py
file.60.verdict=reviewed
file.61.path=tests/contract/test_requirements_checker.py
file.61.verdict=reviewed
file.62.path=tests/contract/test_requirements_sc_scope_contract.py
file.62.verdict=reviewed
file.63.path=tests/contract/test_requirements_sections_contract.py
file.63.verdict=reviewed
file.64.path=tests/contract/test_sc_acceptance_gate_contract.py
file.64.verdict=reviewed
file.65.path=tests/contract/test_tech_agnostic_exception_contract.py
file.65.verdict=reviewed
file.66.path=tests/fixtures/acceptance-hardening/inherited-clean/plan.md
file.66.verdict=reviewed
file.67.path=tests/fixtures/acceptance-hardening/inherited-mutation/plan.md
file.67.verdict=reviewed
file.68.path=tests/fixtures/acceptance-hardening/positive/plan.md
file.68.verdict=reviewed
file.69.path=tests/fixtures/acceptance-hardening/premise-mutation/plan.md
file.69.verdict=reviewed
file.70.path=tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md
file.70.verdict=reviewed
file.71.path=tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md
file.71.verdict=reviewed
file.72.path=tests/fixtures/expression_line/requirements.md
file.72.verdict=reviewed
file.73.path=tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md
file.73.verdict=reviewed
file.74.path=tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md
file.74.verdict=reviewed
file.75.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/plan.md
file.75.verdict=reviewed
file.76.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/requirements.md
file.76.verdict=reviewed
file.77.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/plan.md
file.77.verdict=reviewed
file.78.path=tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/requirements.md
file.78.verdict=reviewed
file.79.path=tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/plan.md
file.79.verdict=reviewed
file.80.path=tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/requirements.md
file.80.verdict=reviewed
file.81.path=tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/plan.md
file.81.verdict=reviewed
file.82.path=tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/requirements.md
file.82.verdict=reviewed
file.83.path=tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/plan.md
file.83.verdict=reviewed
file.84.path=tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/requirements.md
file.84.verdict=reviewed
file.85.path=tests/fixtures/requirements-sc-acceptance/gate/missing-sc/plan.md
file.85.verdict=reviewed
file.86.path=tests/fixtures/requirements-sc-acceptance/gate/missing-sc/requirements.md
file.86.verdict=reviewed
file.87.path=tests/fixtures/requirements-sc-acceptance/gate/no-sc/plan.md
file.87.verdict=reviewed
file.88.path=tests/fixtures/requirements-sc-acceptance/gate/no-sc/requirements.md
file.88.verdict=reviewed
file.89.path=tests/fixtures/requirements-sc-acceptance/gate/prose-only/plan.md
file.89.verdict=reviewed
file.90.path=tests/fixtures/requirements-sc-acceptance/gate/prose-only/requirements.md
file.90.verdict=reviewed
file.91.path=tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/plan.md
file.91.verdict=reviewed
file.92.path=tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/requirements.md
file.92.verdict=reviewed
file.93.path=tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md
file.93.verdict=reviewed
file.94.path=tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md
file.94.verdict=reviewed
file.95.path=tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md
file.95.verdict=reviewed
file.96.path=tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md
file.96.verdict=reviewed
file.97.path=tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md
file.97.verdict=reviewed
file.98.path=tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md
file.98.verdict=reviewed
<!-- coverage-receipt:end -->
