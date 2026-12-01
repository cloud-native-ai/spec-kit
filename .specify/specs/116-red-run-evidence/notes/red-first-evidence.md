# Red-first evidence — 116-red-run-evidence

Schema owner (pointer; the definition is never restated here): `shared/workflow/acceptance-hardening.md` § Verification Vocabulary.
This file carries the observation entries: for each planned test group, the red-run record captured at the moment
that leg first ran red — verbatim command, actual exit code, failing count and failing names — plus, in slots that
bind a claim to the gate, the GATE-5 row quoted verbatim below.

Capture-time rule: every entry is written in the same run that produced its capture; the entries MUST NOT be backfilled.

## Gate binding（逐字引文：id + 名称 + 检查命令，引自 `tasks.md` § Completion Gate）

- GATE-5: 红跑记录完整且有效 — check: 对 `.specify/specs/116-red-run-evidence/verification.md`: (A) 单次块扫描 `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/116-red-run-evidence/verification.md` exit 0（每个 `## Red-run record — ` 块恰含五键各一次、无块外键、至少一块）; (B) `grep -cE '^red_run_exit_code='` 与 `grep -cE '^red_run_exit_code=[1-9][0-9]*$'` 计数相等; (C) `grep -cE '^red_run_failing_count='` 与 `grep -cE '^red_run_failing_count=[1-9][0-9]*$'` 计数相等; (D) 每条 `grep -oE '^red_run_evidence_path=.*'` 的值指向存在且非空的文件; (E) `grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等（命令值非空）; 随后 RUN→READ 确认失败名条目数与计数相等（或 `none reported:` 哨兵 + 依据）、每条 red-first 声称引用的标签存在且覆盖同一测试集合，并在失败时点名缺失或无效要素；缺失或无效即本项失败并阻断收口（条件集 owner：`shared/workflow/acceptance-hardening.md` § Verification Vocabulary；本行只给检查，不复制 schema）。

## Slot A — owner definition leg

- Selection: `tests/contract/test_red_run_record.py` — `test_owner_definition_elements_present_once`, `test_owner_mirror_identity`, `test_owner_validity_rule_and_claim_rule`.
- Status: **RED at T006** (same-moment capture below). Failing names observed: `test_owner_definition_elements_present_once`（owner 无定义子节，assert 0 == 1）, `test_owner_mirror_identity`（两树均无定义子节）, `test_owner_validity_rule_and_claim_rule`（规则句不在场）.
- **GREEN at T009**: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -k "owner or fixture" -q` → `5 passed`（owner 3 + fixture 2），full output `test-evidence/us1-green.txt`；SC-003 扫描 `test-evidence/sc003-pointer-scan.txt`（`duplicate_definition_count=0`）.

## Slot B — fixture matrix leg（已知非红，按 § Tests 的例外声明）

- Selection: `tests/contract/test_red_run_record.py` — `test_fixture_matrix_classification`, `test_fixture_misaccept_zero`.
- Declared first-run-green exception: this leg tests the test-local classifier (the projection of the owner validity
  rule, V1); its subject is the test itself, not a production artifact, so it is green on its first run and makes no
  red-first claim.
- First-run reading: **GREEN at T006** — 2 passed (`test_fixture_matrix_classification`, `test_fixture_misaccept_zero`).
  Disclosure: the very first module run (kept as `test-evidence/red-first-guard-run-attempt1.txt`) had these two legs
  red because the classifier failed to reject the `orphan-key` fixture when a complete block also existed — a
  test-side assertion defect, fixed in-step (orphan keys now rejected unconditionally); the production tree was
  unchanged between the two runs, and the valid observation below is the one the record carries.

## Slot C — carrier / gate / pointer leg

- Selection: `tests/contract/test_red_run_record.py` — `test_carrier_keys_and_presence_condition`, `test_gate_row_present_and_conditional`, `test_claim_surface_pointers`, `test_tasks_and_implement_pointers`.
- Status: **RED at T006** (same-moment capture below). Failing names observed: `test_carrier_keys_and_presence_condition`（载体无 red_run 键行）, `test_gate_row_present_and_conditional`（模板无 GATE-5 行），`test_claim_surface_pointers`（技能面缺 owner 指针），`test_tasks_and_implement_pointers`（落点与发射义务句不在场）.
- **GREEN at T016**: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -k "carrier or gate or pointers" -q` → `4 passed`（gate leg 从模板 GATE-5 行逐字抽取命令并对 3 个完整夹具放行、对 12 个 shell 可判定无效夹具全拒），full output `test-evidence/us2-green.txt`；镜像 `test-evidence/us2-mirror.txt`（四对 `cmp` identical，`sync-mirrors --check` rc 0）.

## Slot D — review pointer leg

- Selection: `tests/contract/test_red_run_record.py` — `test_review_pointer`.
- Status: **RED at T006** (same-moment capture below). Failing name observed: `test_review_pointer`（Acceptance honesty 条款无 owner 指针）.
- **GREEN at T019**: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -k review -q` → `1 passed`（clause 在场、owner 指针可解析、无字段集复述），full output `test-evidence/us3-green.txt`；post-T017 SC-003 扫描 `test-evidence/sc003-pointer-scan-post-review.txt`（`duplicate_definition_count=0`，review 指针计入 class (iv) 载体）.

## Same-moment capture (T006)

Executed `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py`
before any story implementation; raw capture (command, complete output, exit status) at
`test-evidence/red-first-guard-run.txt`. The same labelled block was written into `verification.md` in the same step:

## Red-run record — tests/contract/test_red_run_record.py
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py
red_run_exit_code=1
red_run_failing_count=8
red_run_failing_names=tests/contract/test_red_run_record.py::test_carrier_keys_and_presence_condition, tests/contract/test_red_run_record.py::test_claim_surface_pointers, tests/contract/test_red_run_record.py::test_gate_row_present_and_conditional, tests/contract/test_red_run_record.py::test_owner_definition_elements_present_once, tests/contract/test_red_run_record.py::test_owner_mirror_identity, tests/contract/test_red_run_record.py::test_owner_validity_rule_and_claim_rule, tests/contract/test_red_run_record.py::test_review_pointer, tests/contract/test_red_run_record.py::test_tasks_and_implement_pointers
red_run_evidence_path=.specify/specs/116-red-run-evidence/test-evidence/red-first-guard-run.txt