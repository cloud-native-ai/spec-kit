# Quickstart — 133-loop-state-recovery 快速验证路径

**Spec**: `.specify/specs/133-loop-state-recovery/requirements.md`
**Plan**: `.specify/specs/133-loop-state-recovery/plan.md`
**Date**: 2026-12-18

## 读法约定

- **执行验证规则**（Post-Generation Quality Gate）：本文件每条命令示例都标注验证路径。**S-1 基线**在 plan 阶段已实际执行并贴出真实读数；**S-2…S-10 计划场景**是 implement 阶段才存在的行为示例，逐例声明 **Premises** 与 **Verification route (b)**（实现阶段由具名契约测试钉住该示例的命令、前置条件与期望退出码/字段；本阶段不执行它们）。
- 所有命令假定从仓库根运行；`loop-state.py` 位于 `skills/external/sdd-loop-driver/scripts/loop-state.py`（执行前不需要安装，Python ≥ 3.8 标准库即可）。
- 测试唯一入口：`bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）。

## S-1 已执行基线（plan 阶段，2026-12-18）

**Premises**：worktree `133-loop-state-recovery` 位于 feature base `3ee961a171565325fbab611b25f612746aa9c0ed` 之上；`requirements.md` 已 clarify。

**Verification route (a) 已执行**：

| 命令 | 实测读数 |
|------|----------|
| `python3 .specify/scripts/python/validate-requirements.py .specify/specs/133-loop-state-recovery/requirements.md` | `status: ok`；7 项 check 全 pass；`scanned: 403 lines, 30 definition rows, 8 shared strings`；`0 error(s), 0 warning(s)`；exit 0 |
| `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/133-loop-state-recovery --stage plan --repo .` | `decision=pass errors=0 advisories=81`（64 external-clause + 17 missing-path）；`fr=20 sc=10 tasks=0 clauses=70 files=11`；exit 0 |
| `python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/133-loop-state-recovery` | `status: ok`；6 项 check 全 pass；`scanned: 437 lines, 2 record(s)`；`0 error(s), 0 warning(s)`；exit 0 |
| `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` | `ok    skills/external/ == .specify/skills/ (35 files, byte-identical)`；exit 0 |
| `python3 skills/external/sdd-loop-driver/scripts/loop-state.py --version` | `loop-state.py 0.0.22`（单行）；exit 0 |
| `bash skills/external/sdd-loop-driver/scripts/watch-target.sh --help` | 含 `Defaults: window=200s, interval=3s, start-grace=30s, deadline-grace=120s, heartbeat-max-age=120s`（阈值 owner 读数） |

plan 阶段的门读数（`pre-analyze-check --stage plan`、`validate-decision-tensions.py`、`validate-requirements.py`、`clause_extract`）逐字记录于 `test-evidence/plan-gates.txt`；本节不叠加第二份期望值。

## S-2 `check-spine`：合法/违规与退出码阶梯（planned）

**Status**: planned（implement 阶段后生效）
**Premises**：夹具状态脊含独立 fence `<!-- loop-state:begin -->` … `<!-- loop-state:end -->`，段内 `spine_schema: v1` 与全 `spine_` 前缀键；`--line-id demo-line` 指向该脊（显式 `--spine` 或 Registry）；`--repo` 可选；违规夹具（缺 fence / 重复键 / 裸 `state:` / 非法枚举 / 缺必填字段 / salvage 不一致 / 状态判定矛盾 / 身份不符）各一份。
**Verification route (b)**：`tests/contract/test_loop_state_check_spine_contract.py::test_check_spine_pass_fail_and_exit_ladder` 钉住本示例全部命令形态、信封字段与退出码。

```bash
# 合法脊 → exit 0, result=pass, reason=valid, violations=[]
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine \
  --line-id demo-line --spine /tmp/demo/spine.md --state-dir /tmp/demo --repo /tmp/demo/repo

# 违规脊 → exit 1, result=failed, reason=spine-invalid, violations[] 含 code/field/detail
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine \
  --line-id demo-line --spine /tmp/demo/bad-spine.md --state-dir /tmp/demo --repo /tmp/demo/repo

# 必需输入不可读 / --out 落保护目录内 → exit 2（不留文件）
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine \
  --line-id demo-line --spine /tmp/demo/no-such-spine.md --state-dir /tmp/demo \
  --out /tmp/demo/snap.json
```

## S-3 两类新中断形态与动作裁决（planned）

**Status**: planned
**Premises**：`heartbeat-stalled` 夹具 = 存在 pid 记录 + 心跳 mtime 年龄 > 解析后的 `heartbeat-max-age`（显式 `--heartbeat-max-age` 或 watcher `--help`）+ 无退出记录；`lifecycle-spine-violation` 夹具 = `spine_state: running` + 无存活进程/新鲜心跳/新鲜 watchbeat + 无退出记录与末行哨兵（或 `spine_last_verdict` 与 running 矛盾）。
**Verification route (b)**：`tests/unit/test_loop_state_spine_recovery.py::test_heartbeat_stalled_warning_and_inverse_samples`、`::test_lifecycle_spine_violation_and_exclusions`、`::test_interruption_order_i1_i8_and_ladder_insertion` 与 `tests/integration/test_loop_state_recovery_matrix.py::test_065a_snapshot_regression_control` 钉住。

```bash
# 心脏停跳：interruptions 含 heartbeat-stalled（detector=065b），loop_state 保持 RUNNING
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action snapshot \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine-heartbeat.md \
  --heartbeat-max-age 1 --deadline-grace 0 --start-grace 0

# 生命周期脊违规：interruptions 含 lifecycle-spine-violation，recovery_action=stop
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action snapshot \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine-running.md
```

## S-4 `recover` 默认 dry-run（planned）

**Status**: planned
**Premises**：夹具状态脊（或 Registry 条目）携带真实 `run_id`（非空且非占位 `run-unknown`）；快照可求值；无 `--apply`。
**Verification route (b)**：`tests/contract/test_loop_state_recovery_contract.py::test_recover_dry_run_zero_write_and_envelope` 钉住（写入/提交/移动/加锁次数均为 0；`result=dry-run`；含 `steps[]`）。

```bash
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md
# 期望：exit 0；result=dry-run；applied=false；零写；steps[] 为将执行的计划
```

## S-5 `resume` 提交与 salvage 门（planned）

**Status**: planned
**Premises**：临时 git 仓库内 spec 目录有阶段归属未提交产物（如 `plan.md` / `contracts/`）；`--apply`；缺哨兵时带 `--salvage --evidence <相对 spec_dir/repo 或绝对的可定位路径>`；`implement` 阶段代码路径未提交时动作应改写为 `retry`。
**Verification route (b)**：`tests/integration/test_loop_state_recovery_matrix.py::test_resume_explicit_path_commit_and_refusals`、`::test_salvage_gate_writes_before_commit`、`::test_implement_uncommitted_code_rewrites_to_retry` 钉住。

```bash
# 产物齐备 + 末行哨兵 + 仅缺提交：只按显式路径提交；提交消息含 run/attempt
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/repo/.specify/specs/demo \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md

# 产物齐备无哨兵：无 --salvage 时动作为 retry；带 --salvage --evidence 时先写脊再提交
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply --salvage \
  --evidence notes/salvage-evidence.md \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/repo/.specify/specs/demo \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md
```

## S-6 `retry` 旧信号隔离（planned）

**Status**: planned
**Premises**：旧 `status/pid/heartbeat/hook/watchbeat` 载体存在；`<state-dir>/attempts/` 可写；`--apply`；部分失败夹具通过只读目录注入。
**Verification route (b)**：`tests/integration/test_loop_state_recovery_matrix.py::test_retry_isolation_dir_and_partial_failure` 钉住（隔离目录 `<attempt>-<run-id>-<epoch>`、删除数 0、部分失败 `failed` + `moved[]`/`remaining[]` 且不递增、重复返回 `already-applied`）。

```bash
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md
# 期望：exit 0；result=applied；attempts/<attempt>-run-demo-1-<epoch>/ 含旧载体；spine_state=retrying、attempt+1
```

## S-7 `stop` 上送件与不杀进程（planned）

**Status**: planned
**Premises**：快照动作为 `stop`（如 `lifecycle-spine-violation`、`attempts-exhausted`、`stale-unisolated`）；`--apply`；进程桩仅用于断言 `process_action=none` 与零信号。
**Verification route (b)**：`tests/integration/test_loop_state_recovery_matrix.py::test_stop_handoff_four_elements_and_rebuild` 钉住（`handoff-<line>-<epoch>.md` 四要素 + watcher 字段 + `process_action=none`；`spine_handoff_path`；重复 stop `already-applied`/缺失重建；不 kill/删/worktree/push）。

```bash
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine-stop.md
# 期望：exit 0；result=applied；spine_state=stalled；上送件 process_action=none
```

## S-8 `watch` 刷新与 `verify`/`none` 零写（planned）

**Status**: planned
**Premises**：动作分别为 `watch`（有存活证据）/ `verify`（`DONE` 且齐备）/ `none`（`not-dispatched`）；state dir 可写；窗口值来自 `--window` 或快照 `thresholds.window`（watcher `--help`）。
**Verification route (b)**：`tests/contract/test_loop_state_recovery_contract.py::test_watch_verify_none_zero_write_matrix` 钉住（watch 只写 `watchbeat-<line>-<stage>` 的 `event=watch-return`；新鲜已存在 `already-applied`；窗口未知 `refused(window-unknown)`；verify/none 带 `--apply` 返回 `already-applied` 且零写）。

```bash
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply --window 200 \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine-watch.md
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine-done.md
```

## S-9 锁竞争、`--break-lock` 与动作漂移（planned）

**Status**: planned
**Premises**：同线 `<state-dir>/recover-<line>.lock` 由另一写者持有（合法 JSON holder）；`--lock-wait` 可为小数秒；陈旧锁不自动清理；`--apply` 下在取锁后改变文件使动作漂移。
**Verification route (b)**：`tests/integration/test_loop_state_recovery_matrix.py::test_lock_contention_break_lock_and_action_changed` 钉住。

```bash
# 锁被持有且 --lock-wait 内未释放 → exit 1, result=locked, detail.holder
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply --lock-wait 0.2 \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md

# --break-lock：旧锁移入 <state-dir>/attempts/lock-<epoch>-<line>/ 后重新获取（绝不 unlink）
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --action recover --apply --break-lock \
  --line-id demo-line --stage plan --state-dir /tmp/demo --spec-dir /tmp/demo/spec \
  --repo /tmp/demo/repo --spine /tmp/demo/spine.md
```

## S-10 双身份镜像与文档守卫（planned，implement 阶段执行）

**Status**: planned
**Premises**：框架源编辑完成（`skills/external/sdd-loop-driver/scripts/loop-state.py`、`references/state-awareness.md`、`SKILL.md`、`references/stage-prompts.md` 最小指针与 `docs/reference/skills/sdd-loop-driver.md`）；`sync-mirrors.py` 在位。
**Verification route (b)**：`tests/contract/test_loop_state_recovery_contract.py::test_mirror_and_docs_owner_pins` 钉住零漂移与文档锚点；`tests/contract/test_sdd_loop_driver_skill.py` 既有镜像断言保持通过。

```bash
python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver
python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver   # 期望：byte-identical, rc 0
python3 skills/external/sdd-loop-driver/scripts/loop-state.py --help | grep -E -- '--apply|--salvage|--evidence|--window|--lock-wait|--break-lock'
```

## 测试入口（implement 阶段）

```bash
bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py
```

（测试路径集合是本 plan 的 Expected Artifact Set 成员；既有 `watch-target.sh --self-test` 与 065a 快照/Registry 兼容测试经同一入口运行并保持绿色。）
