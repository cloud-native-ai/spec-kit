# Implement Repair Record — `133-loop-state-recovery` · implement-repair-r2

- **Line**: `133-loop-state-recovery` · **Stage**: implement → `implement-repair-r2` (pkg2 independent-verification `verdict=fail`, P1 defect `PKG2-F001` repair) · **Date**: 2026-12-18
- **Harness**: `harness=.specify/instructions.md`（`AGENTS.md` → `.specify/instructions.md`）
- **Write surface**: `skills/external/sdd-loop-driver/scripts/loop-state.py` ＋ `tests/integration/test_loop_state_recovery_matrix.py` ＋ `.specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r2.md` ＋ `.specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl`。未写 `journal.md`、状态脊、契约/spec 制品、其他测试/文件；未写 worktree 之外路径；未切分支、未 push。
- **Anomalies**: 未发现异常

## 1. Defect (PKG2-F001)

`do_recover()` 中 `resume` 的已知 attempt 前置检查（原 L4197–4203）运行在 `--salvage` 重分类块（原 L4205–4222）之前：快照裁决 `retry(salvage-not-recorded)`（`blocked_by=[]`）且 `spine_attempt` 缺失时，`--salvage --evidence <locatable>` 把动作重分类为 `resume(salvage-accepted)` 后未复检 attempt，导致：

- dry-run 规划 resume commit（违反 C-27/C-28/C-30：`resume` 仅当 attempt 已知才成立，attempt 未知 ⇒ 降级 `retry(attempt-unknown)`）；
- `--apply` 先写 `spine_recovery_result: pending` 与 `spine_recovery_attempt: None`（违反 C-37：attempt 必须为数字字符串），随后在提交消息 `'docs(...) resume ... attempt=%d' % None` 处抛未捕获 `TypeError`，无 JSON 信封、脊留 `pending`（违反 C-19/C-42 失败可见性）。

## 2. Fix points

1. `skills/external/sdd-loop-driver/scripts/loop-state.py` — `do_recover()` L4231–4238：在 `--salvage` 重分类块之后、`--window`/run 身份/证据可定位性检查与任何动作分支之前，重新执行 resume 的已知 attempt 前置检查：
   `if action == "resume" and attempt is None: action = "retry"; reason = "attempt-unknown"; detail["rewritten_from"] = "resume"`。
   该检查位于动作分发之前，dry-run 与 `--apply` 走同一变换；降级后进入既有 `retry` 分支（既有 retry 语义），不产生 resume commit、不写 resume `pending`/`spine_salvage*`、不崩溃。
2. `skills/external/sdd-loop-driver/scripts/loop-state.py` — 新增 `recovery_attempt_text()` L4120–4125（C-37：`isinstance(int)` 且非 bool ⇒ `str(attempt)`，否则 `"0"`），并替换三处 `spine_recovery_attempt` 写入：resume pending L4377、retry pending L4477、stop pending L4575。resume 分支经前置复检后仅可能在 attempt 已知时到达；任何写入均为十进制数字字符串，绝不 `None`/空。
3. `tests/integration/test_loop_state_recovery_matrix.py` L1055 — 新增回归测试 `test_salvage_reclassification_rechecks_attempt_unknown`（仅新增断言，既有断言零改动/零削弱）：快照 `retry(salvage-not-recorded)` + `spine_attempt` 缺失 + `--salvage --evidence notes/salvage.md`：
   - dry-run：`schema_version=1`、`operation=recover`、`action=retry`、`reason=attempt-unknown`、`result=dry-run`、`applied=false`、`requires_salvage=false`、steps 无 commit；HEAD/脊字节/`attempts/` 零写；
   - `--apply`：`schema_version=1`、`action=retry`、`reason=attempt-unknown`、`result=applied`、`applied=true`、HEAD 不变（无 commit）；脊 `spine_state: retrying` / `spine_attempt: 1` / `spine_retry_reason: attempt-unknown` / `spine_recovery_action: retry` / `spine_recovery_result: applied`（无残留 `pending`）/ `spine_recovery_attempt: 0`（`^\d+$`）/ `spine_recovery_reason: attempt-unknown`；无 `spine_salvage*` 写入；`check-spine` 通过。

## 3. Reproduction command and post-fix output

复现夹具（与缺陷报告一致，临时 git repo + temp state dir，`/usr/bin/python3` heredoc，不改 worktree）：`spec_dir/.specify/specs/demo/tasks.md` 未提交、`notes/salvage.md` 可定位证据、`status` `exit=0 sentinel=0`、log 末行 `working`、脊 `spine_state: running` 且**无 `spine_attempt` 行**、`spine_run_id: run-1`。命令：

```text
loop-state.py --action snapshot --line-id demo-line --stage tasks --spine <spine> --state-dir <state> --spec-dir <spec> --repo <repo> --watch-script <no-watch> --start-grace 0 --deadline-grace 0 --heartbeat-max-age 3600
loop-state.py --action recover --line-id demo-line --stage tasks ... --salvage --evidence notes/salvage.md
loop-state.py --action recover --line-id demo-line --stage tasks ... --apply --salvage --evidence notes/salvage.md
```

| Step | Reading |
|------|---------|
| Pre-fix snapshot | `action=retry reason=salvage-not-recorded blocked_by=[]`（无 `spine_attempt` 行） |
| Pre-fix dry-run | rc 0；`action=resume reason=salvage-accepted`；steps 含 `commit explicit stage artifacts: .specify/specs/demo/tasks.md` |
| Pre-fix `--apply` | rc 1；stdout 空；stderr 末行 `TypeError: %d format: a real number is required, not NoneType`；`HEAD_CHANGED=False`；脊 `spine_recovery_result: pending`、`spine_recovery_attempt: None`、`spine_salvage: accepted` |
| Post-fix snapshot | `action=retry reason=salvage-not-recorded blocked_by=[]` |
| Post-fix dry-run | rc 0；`action=retry reason=attempt-unknown result=dry-run applied=False requires_salvage=False schema=1`；steps 无 commit；`head_same=True spine_same=True attempts_dir=False`（零写） |
| Post-fix `--apply` | rc 0；`action=retry reason=attempt-unknown result=applied applied=True schema=1`；detail keys `isolation, original_reason, rewritten_from, salvage_evidence`；`APPLY_HEAD_CHANGED=False`（无 commit）；脊行：`spine_state: retrying`、`spine_attempt: 1`、`spine_retry_reason: attempt-unknown`、`spine_recovery_action: retry`、`spine_recovery_result: applied`、`spine_recovery_attempt: 0`、`spine_recovery_reason: attempt-unknown`（无 `spine_salvage*`、无 `pending`） |

## 4. Test readings

| Step | Command | Reading |
|------|---------|---------|
| Red-first regression | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py -k test_salvage_reclassification_rechecks_attempt_unknown` | `1 failed in 6.51s`：`AssertionError: assert 'resume' == 'retry'`（L1089，dry-run 仍规划 resume） |
| Post-fix single regression | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_loop_state_recovery_matrix.py -k test_salvage_reclassification_rechecks_attempt_unknown` | `1 passed in 6.72s`，rc 0 |
| Targeted set（4 guard modules） | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/unit/test_loop_state_spine_recovery.py` | `34 passed, 192 warnings in 8.20s`，rc 0（原 33 passed + 新回归 1；0 failed） |

E3 row appended: `.specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl` seq=7（`row_type=stage-status`, `stage=implement`, `status=ran`, `slot=targeted-set-v1`, `new_failures: []`, 聚合读数 `passed=34 failed=0 rc=0`, `changed_paths=[skills/external/sdd-loop-driver/scripts/loop-state.py, tests/integration/test_loop_state_recovery_matrix.py, .specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r2.md, .specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl]`）。

## 5. PLAN-EDIT

none — 零触碰 plan-owned / contract / spec 制品。
