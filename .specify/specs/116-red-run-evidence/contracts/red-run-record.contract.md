# Contract: 红跑记录的 schema、有效性与声称规则（red-run-record）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-009, FR-010
**载体**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary（唯一 owner；新子节 "The red-run record — five fields, one labeled block per red-first observation"）；`templates/verification-log-template.md`（声明式载体，仅投影字段）；字段名由共享字符串 STR-001…STR-005 固定。

本契约规定「red-run 记录由哪些字段构成、块如何界定、什么算一次有效的红跑、一条 red-first 声称何时成立、捕获与重建的边界」。它不规定任务/实现/评审三个生产面各自的触发句子（归 `claim-surfaces.contract.md`），也不规定加法性与分发的验收（归 `additivity-distribution.contract.md`）。

## 条款

- **RR-01** (single definition point and block grammar): the red-run record MUST be defined exactly once, in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary, as a five-field record named verbatim `red_run_command`, `red_run_exit_code`, `red_run_failing_count`, `red_run_failing_names`, `red_run_evidence_path` (STR-001…STR-005), carried as one **labeled block per red-first observation**: the label line `## Red-run record — <test-set label>` followed by each of the five keys exactly once before the next heading. The label names the test file(s)/selection the observation covers; a key outside a labeled block, a duplicated key inside one block, and a block missing any key are invalid. The block grammar is defined at this same owner and nowhere else. The framework-source file and its `.specify/shared/` mirror MUST carry the definition byte-identically. (FR-001, FR-005, FR-009)
- **RR-02** (executed command, verbatim): `red_run_command` MUST be the command actually executed, verbatim, as one shell command; a rewritten, normalized or composite-after-the-fact command MUST NOT be recorded. (FR-001)
- **RR-03** (validity rule): a block is a valid red run only when all hold: its label line is present and all five keys appear exactly once; `red_run_command` is non-empty; `red_run_exit_code` is non-zero; `red_run_failing_count` is a positive integer; `red_run_evidence_path` resolves to an existing, non-empty file. A block whose exit code is 0, whose failing list is empty, or which fails any field-shape leg MUST NOT be recorded or accepted as a red run. (FR-001)
- **RR-04** (failing names): when the runner reports failing names, `red_run_failing_names` MUST list them sorted and de-duplicated, comma-separated, and the number of entries MUST equal `red_run_failing_count`; when the runner reports none, the field MUST state that fact together with its basis (for example a crash with no node id), and the record MUST NOT thereby be exempted from the triple. (FR-001, A-01)
- **RR-05** (claim rule): a red-first claim is established only by resolving to a block valid under RR-03 whose label names the same test set as the claim. A claim with no such block — including an incomplete block, a block from a green run, or a reconstruction — is `unsupported` and MUST NOT be read, counted or reported as red-first evidence by tasks, implement, review, a status flip or a seal read. (FR-002)
- **RR-06** (capture at the moment): the record MUST be captured at the moment the red run happens — command, exit status and the complete failing list in one capture — and MUST NOT be written after the implementation has landed. A green run, or a re-run against a tree changed since the observation, MUST NOT produce a red-first record. (FR-003)
- **RR-07** (dated teeth-check is not temporal evidence): a reconstruction run against a pre-change tree MAY be kept as a **dated teeth-check record** proving the test is capable of going red; it MUST be marked as such and MUST remain distinguishable from the red-run record; it MUST NOT be referenced by any claim as temporal red-first evidence. (FR-003, A-06)
- **RR-08** (closed claim surfaces, pointer form): every surface that claims or requires red-first evidence MUST embed the record or reference the record that carries it, and MUST reach this schema by pointer — the repo-relative path `shared/workflow/acceptance-hardening.md` plus the anchor `§ Verification Vocabulary` — and MUST NOT restate the field set. The claim surfaces are the closed four: (i) tasks-generated red-first evidence obligations and Tests Mode ON ordering claims; (ii) implement run red observations and test-run records; (iii) the feature `verification.md` record; (iv) prose claims in review, feature detail and stage summaries. (FR-004, FR-011)
- **RR-09** (presence condition and cardinality): labeled blocks exist exactly when the feature claims red-first (Tests Mode ON with at least one non-exception red-first test), one block per observation. A feature with Tests Mode OFF, or whose only tests are declared migration/regression exceptions, carries zero blocks and owes no record; for such a feature the absence is correct and is not an empty block. For a claiming feature, a missing or invalid block is a **completeness failure** (it fails the gate), never an input error of the judging program. (FR-005, FR-006, A-04)
- **RR-10** (forward-only): dated red-run notes that predate this schema MUST NOT be rewritten into the new form; they are cited as dated records only. (FR-010)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| RR-01 | FR-001, FR-005, FR-009 | `test_red_run_record.py::test_owner_definition_elements_present_once`; `::test_owner_mirror_identity` |
| RR-02 | FR-001 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（要素与规则在场） |
| RR-03 | FR-001 | `test_red_run_record.py::test_fixture_matrix_classification`; `::test_fixture_misaccept_zero`（`exit-zero`、`zero-failing`、`duplicate-key`、`orphan-key` 夹具被拒） |
| RR-04 | FR-001 | `test_red_run_record.py::test_fixture_matrix_classification`（names 排序去重与计数相等；none-reported 形态） |
| RR-05 | FR-002 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`; `::test_review_pointer` |
| RR-06 | FR-003 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（捕获时点条款在场） |
| RR-07 | FR-003 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（teeth-check 可区分条款在场） |
| RR-08 | FR-004, FR-011 | `test_red_run_record.py::test_claim_surface_pointers`; `::test_tasks_and_implement_pointers` |
| RR-09 | FR-005, FR-006 | `test_red_run_record.py::test_carrier_keys_and_presence_condition`; `::test_gate_row_present_and_conditional` |
| RR-10 | FR-010 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（前向适用条款在场） |

## 守卫义务

- RR-01's structural half is a content assertion over the owner file (fields, block grammar, claim/capture/teeth-check/forward-only sentences); its mirror half is `cmp` plus the mirror engine (AD-06).
- RR-03/RR-04 are exercised by the fixture matrix under `tests/fixtures/red-run-evidence/` (13 samples): `complete` and `two-blocks` accepted; `two-blocks-missing-key` rejected by the per-block scan (one block complete, the other missing a key); `missing-command`, `missing-exit-code`, `missing-failing-count`, `missing-failing-names`, `missing-evidence-path` each rejected naming the missing field; `exit-zero` and `zero-failing` rejected naming the invalid element; `duplicate-key` (a key twice, another absent — a flat count still totals five) and `orphan-key` (keys outside any labeled block) rejected by the block scan; `no-claim` produces no block and no rejection. Mis-accept count MUST be 0.
- RR-05/RR-06/RR-07/RR-10 are content assertions in the same guard: the owner's claim, capture-time, teeth-check and forward-only sentences MUST be present, and the block-scan command form (CS-06) MUST reject the invalid fixtures.
- A mutation of the owner (delete or weaken one field, one validity leg or the block grammar) MUST turn the guard red; restoration MUST turn it green (SC-001 drill, recorded in `test-evidence/`).