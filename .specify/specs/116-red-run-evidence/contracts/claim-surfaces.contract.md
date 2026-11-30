# Contract: 声称面、载体与门禁项的接线（claim-surfaces）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**FR 覆盖**: FR-004, FR-005, FR-006, FR-007, FR-011
**载体**: `templates/verification-log-template.md`（声明式载体）；`templates/tasks-template.md` § Completion Gate（GATE-5 行）；`skills/internal/create-tasks/SKILL.md`、`skills/internal/implement-feature/SKILL.md`、`skills/internal/review-feature-quality/SKILL.md`（三个生产/审计面）。记录 schema 的唯一 owner 是 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，本契约只规定各面如何抵达它。

本契约规定「谁在什么条件下必须携带或引用 red-run 记录，门禁如何机器核验，审计如何拒绝无证据声称」。它不复述字段定义（归 `red-run-record.contract.md` C-01…C-10）。

## 条款

- **C-11** (tasks emission duty): when Tests Mode is ON and at least one new-behavior test is red-first (tests declared as migration/regression exceptions excluded), the generated `tasks.md` MUST carry the red-first evidence obligation phrased by pointer to the owner section, and MUST emit the red-run Completion Gate item from `templates/tasks-template.md` § Completion Gate. The emission condition and the Tests Mode baseline live in `skills/internal/create-tasks/SKILL.md`; the template carries the row skeleton and restates no threshold. (FR-004, FR-006, FR-011)
- **C-12** (tasks landing point): the `create-tasks` § Runtime-evidence landing points bullet for `<spec-dir>/notes/red-first-evidence.md` MUST require the entry to be the red-run record captured at the moment of the run, by pointer to the owner; the bullet MUST NOT restate the field set. The existing gate-binding rule (quote the gate row verbatim — id, name, check command) is retained unchanged. (FR-004, FR-011)
- **C-13** (implement observation): the `implement-feature` TDD section MUST require that, for a test intended to be red-first, the run that observes its red state records the red-run record at that moment, into `<spec-dir>/notes/red-first-evidence.md` and the feature's `verification.md` block, by pointer to the owner; backfilling after the implementation lands, or re-running a changed tree to manufacture a record, MUST NOT produce red-first evidence. (FR-003, FR-004, FR-011)
- **C-14** (carrier block): `templates/verification-log-template.md` MUST carry the labeled-block form — the label line `## Red-run record — <test-set label>` followed by the five `red_run_*` keys (STR-001…STR-005), exactly once each per block — in the same `key=value` shape as the smoke record, MUST state the presence condition (one block per red-first observation, present exactly when the feature claims red-first, zero blocks otherwise), the names' sorted/de-duplicated comma-separated form, the none-reported case, and MUST point at the owner for the field definitions, the block grammar and the validity rule. The carrier is a declared projection: it may not widen a value domain. (FR-005)
- **C-15** (gate item): `templates/tasks-template.md` § Completion Gate MUST carry a red-run gate row whose emission condition is the feature's red-first claim (a feature making no claim deletes the row). The row MUST name machine-checkable commands that exist in the project, are repeatable and do not use the network, and MUST cite the owner for the condition set without restating the schema. (FR-006)
- **C-16** (gate checks): the gate row's check MUST verify, over the feature's `verification.md`: (A) a block scan (one `awk` pass) proving every `## Red-run record — ` block carries each of the five keys exactly once, that a key outside a labeled block is rejected, and that at least one block exists; (B) every `red_run_exit_code` line matches a non-zero integer pattern; (C) every `red_run_failing_count` line matches a positive integer pattern; (D) every `red_run_evidence_path` resolves to an existing, non-empty file; (E) every `red_run_command` line carries a non-empty value (the count of key lines equals the count of lines whose value part is non-empty). The implement gate function's RUN→READ step MUST then confirm the facts a pattern cannot judge — the names/count agreement when names are reported (or the `none reported:` sentinel with its basis), and that every red-first claim cites a label that exists and covers the same test set — and, on failure, MUST name the missing or invalid element. (FR-006)
- **C-17** (closure blocking): a missing or invalid record MUST fail the gate item and block implement closure; the failure MUST name the missing or invalid element, and MUST NOT be downgraded to a self-disclosure. (FR-006, FR-007)
- **C-18** (audit duty): `review-feature-quality`'s Acceptance honesty dimension MUST treat a red-first claim that does not resolve to a complete record per the owner as a P0 by pointer. The owner's claim rule binds every review conclusion, status flip and seal read; a non-compliant claim MUST be withdrawn (marked `unsupported`) or re-pointed to a record that exists, never silently consumed as evidence. (FR-002, FR-007)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-11 | FR-004, FR-006, FR-011 | `test_red_run_record.py::test_tasks_and_implement_pointers`; `::test_gate_row_present_and_conditional` |
| C-12 | FR-004, FR-011 | `test_red_run_record.py::test_tasks_and_implement_pointers` |
| C-13 | FR-003, FR-004, FR-011 | `test_red_run_record.py::test_tasks_and_implement_pointers` |
| C-14 | FR-005 | `test_red_run_record.py::test_carrier_keys_and_presence_condition` |
| C-15 | FR-006 | `test_red_run_record.py::test_gate_row_present_and_conditional` |
| C-16 | FR-006 | `test_red_run_record.py::test_gate_row_present_and_conditional`; quickstart S-2 command form（已执行，含空命令 E 腿） |
| C-17 | FR-006, FR-007 | `test_red_run_record.py::test_gate_row_present_and_conditional`（失败语义条款在场） |
| C-18 | FR-002, FR-007 | `test_red_run_record.py::test_review_pointer` |

## 守卫义务

- C-11…C-13 are content assertions over the two skill files: each MUST carry the owner pointer (path + `§ Verification Vocabulary`) in the named section, and the field definition MUST NOT be restated there (C-08's scan covers this).
- C-14 is asserted by reading the carrier template: the label line, the five anchored keys, the presence-condition sentence and the owner pointer; a reverse sample under `tests/fixtures/red-run-evidence/no-claim/verification.md` proves the absence case is representable without an empty block, and `two-blocks/verification.md` proves the repeating form is representable.
- C-15/C-16 are asserted by extracting the GATE-5 row and running its check commands (as written) against the `complete`, `two-blocks` and `none-reported` fixtures (must pass) and against each shell-checkable invalid fixture — `two-blocks-missing-key`, the five per-field-missing samples, `empty-command`, `exit-zero`, `zero-failing`, `unresolved-evidence-path`, `duplicate-key`, `orphan-key` — (must fail); the extraction-then-execute form follows `tests/contract/test_gate_wiring_081.py`. The names-leg negatives (`names-count-mismatch`, `names-unsorted`, `names-duplicated`) are judged by the fixture matrix's classifier (C-04), not by the shell checks, whose RUN→READ reading step carries the names/count duty and the failure naming (C-17).
- C-18 is asserted by reading the review skill's Acceptance honesty sentence: the red-first clause MUST carry the owner pointer; the sentence MUST NOT restate the field set.