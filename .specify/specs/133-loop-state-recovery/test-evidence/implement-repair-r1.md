# Implement Repair Record — `133-loop-state-recovery` · implement-repair-r1

- **Line**: `133-loop-state-recovery` · **Stage**: implement → `implement-repair-r1` (driver fast-fail corrective dispatch) · **Date**: 2026-12-18
- **Harness**: `harness=.specify/instructions.md`（`AGENTS.md` → `.specify/instructions.md`）
- **Write surface**: `tests/unit/test_loop_state_engine.py`（两处夹具行）＋ `.specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r1.md` ＋ `.specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl`。未写 `journal.md`、状态脊、引擎 `skills/external/sdd-loop-driver/scripts/loop-state.py`、其他测试/文件；未写 worktree 之外路径；未切分支、未 push。
- **Anomalies**: 未发现异常

## 1. Adjudication applied

驱动裁定（已记录于状态脊）：保持 C-51/C-52 契约与引擎行为不动、保持两条既有 065a 测试的全部断言逐字不变，仅调整两条测试的夹具，使其不再满足 C-51 的排除前件——补入 C-51 允许的驱动者存在证据 `ws.write_watchbeat()`（helper 已存在：默认 `at=NOW`、`window=300`，写 `watchbeat-<line>-<stage>`）。`lifecycle_violation()`（`skills/external/sdd-loop-driver/scripts/loop-state.py:1960-1978`）在 `watchbeat_fresh is True` 时返回 `False`，从而不产生 `lifecycle-spine-violation`（065b, I7）→ 不再命中 C-52 的 `stop` 阶梯行。watchbeat 仅作 065 SN-34 驱动者存在条件、不列入存活证据（不改变 `loop_state` 派生）。

## 2. Fixture changes (two, fixture-only)

1. `tests/unit/test_loop_state_engine.py` — `test_terminal_states_with_unknown_commit_baseline_never_verify` 第一子用例（`ws.write_pid(pid=_dead_pid())` 之后、`ws.write_log(["working"])` 之前，L1198）新增一行：
   `ws.write_watchbeat()  # fresh driver presence: C-51 exclusion precondition`
   - pid 保持死进程（`_dead_pid()`），`loop_state==DEAD` 派生不变；新鲜 watchbeat 只使 C-51 谓词的「无新鲜 watchbeat」前件不成立，恢复原期望 `recovery_action==retry`（row 12 terminal-retry）。
   - 第二子用例（`state="stalled"`，`spine_state != running` 不匹配 C-51）与第三子用例（ANOMALY：已有存活 pid + 新鲜心跳 + status；`exit_record and anomaly_last` 派生 `ANOMALY` 不变）均不受影响。
2. `tests/unit/test_loop_state_engine.py` — `test_salvage_gate_requires_a_complete_record`（`ws.write_spine(..., salvage="accepted")` 之后、`ws.write_log(["working"])` 之前，L1388）新增一行：
   `ws.write_watchbeat()  # fresh driver presence: C-51 exclusion precondition`
   - 不完整 salvage 记录快照恢复原期望 `recovery_action==retry`（row 9 `salvage-not-recorded`）；补全 `salvage_evidence` + `salvage_at` 后恢复原期望 `recovery_action==resume`（row 8 `salvage-accepted`）。

Diff summary（`git diff -- tests/unit/test_loop_state_engine.py`）：`2 insertions(+), 0 deletions(-)`，仅上述两行新增，无任何删除/改写行。

## 3. Assertion zero-change declaration

`git diff` 对 `tests/unit/test_loop_state_engine.py` 只含 `+` 行（两处 `ws.write_watchbeat()`），没有任何 `-` 行：两条测试的全部 `assert` 语句、docstring、其余夹具语句与注释逐字未动（插入点之后行号整体 +1，仅此而已）。引擎 `skills/external/sdd-loop-driver/scripts/loop-state.py` 与其他测试/交付文件零改动。

## 4. Commands and readings

| Step | Command | Reading |
|------|---------|---------|
| Pre-fix red（确认） | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_engine.py -k "test_salvage_gate_requires_a_complete_record or test_terminal_states_with_unknown_commit_baseline_never_verify"` | `2 failed in 6.43s`；两处均为 `AssertionError: assert 'stop' == 'retry'`（命中 C-51/C-52 `lifecycle-spine-violation ⇒ stop`） |
| Post-fix explicit two-test | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_engine.py -k "test_salvage_gate_requires_a_complete_record or test_terminal_states_with_unknown_commit_baseline_never_verify" -v` | `2 passed in 6.44s`：`PASSED tests/unit/test_loop_state_engine.py::test_salvage_gate_requires_a_complete_record`、`PASSED tests/unit/test_loop_state_engine.py::test_terminal_states_with_unknown_commit_baseline_never_verify` |
| Post-fix engine module | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_engine.py` | `9 failed, 49 passed in 6.50s`（wall 8.4s），rc 1。名称级对比 `baseline-failed.txt`：当前 9 条失败名 == 基线中该文件的 9 条既有失败名（`comm` 双向差集为空：0 new failures / 0 baseline 转绿）；两条原新失败名不在基线名单中。残留 9 条均为 baseline 285 名单内既有失败，按纪律记录不改：`test_derived_deadline_overrun_with_live_process_is_timeout_watch`、`test_sentinel_must_be_the_last_nonempty_line`、`test_state_dir_falls_back_to_home_when_runtime_env_is_absent`、`test_trailing_anomaly_line_with_live_process_is_watch_not_done`、`test_state_dir_falls_back_to_runtime_dir_env`、`test_unwatched_detector_positive_expired_and_negative`、`test_missing_registry_continues_evaluation`、`test_derived_dead_no_signal_and_running`、`test_dead_no_exit_record_is_never_done` |
| Post-fix spine recovery module | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py` | `5 failed, 8 passed, 192 warnings in 6.85s`，rc 1。与 pkg1 结束读数（implement.jsonl seq=4：8 passed / 5 failed）一致；5 条失败为 T010 check-spine 矩阵预期红（`notes/red-first-evidence.md` L75–89，待 pkg2 T013 实现），本次修复未改变其状态 |

E3 row appended: `.specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl` seq=5（`row_type=stage-status`, `stage=implement`, `status=ran`, `slot=targeted-set-v1`, `new_failures: []`, 聚合读数 `passed=57 failed=14 rc=1`, `selected_paths=[tests/unit/test_loop_state_engine.py, tests/unit/test_loop_state_spine_recovery.py]`）。

## 5. PLAN-EDIT

none — 零触碰 plan-owned 制品（`plan_constraint=active`，`plan_commit=2aecb274f`，`approved_baseline_commit=1bfd5b04a`）。
