# Closure Repair Record — `133-loop-state-recovery` · closure-repair-r1

- **Line**: `133-loop-state-recovery` · **Stage**: U6 closure → `closure-repair-r1` · **Date**: 2026-12-18
- **Harness**: `harness=.specify/instructions.md`（`AGENTS.md` → `.specify/instructions.md`）
- **Write surface**: `tests/contract/test_driver_gate_batch_containment.py`、`tests/contract/test_migration_distribution.py`、`.specify/specs/133-loop-state-recovery/test-evidence/closure-repair-r1.md`。未写 `journal.md`/状态脊；未写 worktree 之外路径；未切分支、未 push。
- **Anomalies**: 未发现异常

## 1. Closure slot readings being repaired

closure 全量运行（`test-evidence/closure-full-run.txt`）产出的失败名清单 `final-failed.txt`（284 名）对比冻结基线 `baseline-failed.txt`（285 名，sorted-unique 后 `LC_ALL=C comm -13`）得到 2 条 NEW failures（`test-evidence/closure-new-failures.txt`）：

1. `tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline`
   - 失败信息：`guard suite modified versus 1d6a6a8e9: tests/unit/test_loop_state_engine.py`（同因还有 `tests/contract/test_loop_state_contract.py`）。
   - 根因：Feature 119 的 containment 守卫把 7 个 guard suite 永久钉为与 `1d6a6a8e9` 逐字节相同；133 按已批准规格合法更新了其中两份守卫套件 —— T041 / C-61 单点重钉 `test_loop_state_contract.py::test_not_implemented_action_refusal_envelope`（提交 `ca08f78d8`，披露于 133 实现提交与 `verification.md`），以及 `implement-repair-r1`（`6f7df7bb7`）仅 +2 行 `ws.write_watchbeat()` 夹具对齐 `test_loop_state_engine.py`（断言零改动）→ 该守卫拒绝。同模块的 test_b / test_c 已在冻结基线 285 名内（历史累积失配，不改、不属本修复）。
2. `tests/contract/test_migration_distribution.py::test_skills_never_call_a_new_action`
   - 失败信息：`skills must not register the new actions as call sites (contract C-1/C-3): ['skills/external/sdd-loop-driver/references/stage-prompts.md']`。
   - 根因：069b 守卫 `NEW_ACTION_CALL_RE = re.compile(r"--action\s+(?:check|delegation|faces|isomorphism)\b")` 的 `\b` 把 `--action check-spine`（133 T036 在 stage-prompts 加的 `loop-state.py` 调用点；文件另处含 `flow-class-check.py` 字样）误判为 `flow-class-check.py --action check` 调用点（`\b` 在 `check` 与 `-` 之间成立）。`check-spine` 不是 069b C-3 四个新动作之一。

## 2. Changes

### 2.1 `tests/contract/test_driver_gate_batch_containment.py`

- 新增带日期的 `DECLARED_GUARD_UPDATES` 映射（仿 `DECLARED_TEST_EDIT` 风格与 119 clause-map 风格），含两条 133 事实与提交/条款指针：
  - `tests/contract/test_loop_state_contract.py` — 2026-12-18 Feature 133 T041 / C-61（FR-016）：`test_not_implemented_action_refusal_envelope` 单点重钉；披露于 133 实现提交 `ca08f78d8` 与 verification。
  - `tests/unit/test_loop_state_engine.py` — 2026-12-18 Feature 133 `implement-repair-r1`（`6f7df7bb7`）C-51/C-52 夹具对齐：+2 行 `ws.write_watchbeat()`，断言零改动。
- `test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline`：
  - 新增声明键 ⊆ `GUARD_SUITES` 断言（防止拼写漂移使声明被静默忽略）；
  - 对允许集内路径仍断言 baseline 可读、工作树文件存在，并改断言为**确与 baseline 不同**（正向核验声明更新存在；若更新被回退为基线 bytes 则转红）；
  - 其余 5 个 guard suite 保持逐字节相等断言不变。
- test_b / test_c 断言、`BASELINE_COMMIT`、其余断言/常量未改。

### 2.2 `tests/contract/test_migration_distribution.py`

- `NEW_ACTION_CALL_RE` 收紧为 `r"--action\s+(?:check|delegation|faces|isomorphism)(?![\w-])"`：负向前查排除 `check-spine` 等带连字符后缀的 action token，同时保留四个 069b 新动作作为独立 token 的检出面（`--action check` / `delegation` / `faces` / `isomorphism` 后接空白、引号或行尾仍命中）。
- 加一行注释记录 133 `--action check-spine` 误报成因。
- 其它测试/常量/断言未改。

## 3. Verification readings（唯一入口，定向）

| # | Command | Reading |
|---|---------|---------|
| 1 | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_driver_gate_batch_containment.py -q` | rc 1；`2 failed, 3 passed in 6.32s`。`test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline` PASS；`test_b_the_working_tree_is_clean_under_the_six_source_roots`、`test_added_driver_reference_text_hits_zero_blocking_gate_patterns` PASS；FAILED = `test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots`、`test_c_only_additions_and_the_one_declared_test_edit_appear_under_tests`（两名字均在 `baseline-failed.txt` L85–86 内，历史累积失配，非 NEW） |
| 2 | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_migration_distribution.py -q` | rc 0；`18 passed in 6.51s` |

Supplemental name-level readings（同一入口，定向）：

- 定向显式复跑两条原 NEW 失败名：
  - `tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline` → `1 passed in 6.36s`（PASSED）
  - `tests/contract/test_migration_distribution.py::test_skills_never_call_a_new_action` → `1 passed in 6.45s`（PASSED）
- containment 模块 `--names-out` 名字级对比：失败名 2 条 == `baseline-failed.txt` 中该模块既有 2 条（`test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots`、`test_c_only_additions_and_the_one_declared_test_edit_appear_under_tests`）；`LC_ALL=C comm -13 <(sort -u baseline-failed.txt) <(sort -u 本次失败名)` → 空输出（0 NEW failures）。

### Old vs new failure names

| | Failure names |
|---|---|
| Pre-repair NEW（`closure-new-failures.txt`，2） | `tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline`；`tests/contract/test_migration_distribution.py::test_skills_never_call_a_new_action` |
| Post-repair targeted failures | containment 仅剩 `test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots`、`test_c_only_additions_and_the_one_declared_test_edit_appear_under_tests`（均在 `baseline-failed.txt` 285 名内）；migration 模块 0 失败 |
| Post-repair NEW（`comm -13`） | 空（0 条） |

## 4. PLAN-EDIT

none — 零触碰 plan-owned 制品（`plan_constraint=active`，`approved_baseline_commit=1bfd5b04a`）。
