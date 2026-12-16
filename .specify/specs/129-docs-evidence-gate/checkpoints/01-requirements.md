# Checkpoint 01-requirements — requirements

## 1. Artifact verification
- sentinel: `REQUIREMENTS-DONE`（log 最后非空行，exit=0 sentinel=1）
- U4: pass — 状态脊 § U4 requirements（哨兵 / 产物 / 纪律 / Wrap-up 记账 / 确定性门 齐备）
- artifacts: `.specify/specs/129-docs-evidence-gate/requirements.md`（20 FR / 10 SC / 342 行 / 30 definition rows）、`checklists/requirements.md`、`test-evidence/*`（measurements / flow-class-lookup / requirements-validator / pre-analyze / verbatim-check / requirements.jsonl）、`.specify/features/129-docs-evidence-gate.md`、`.specify/features.md`（129 行）
- commits: `1a4f85e7b`（artifact 11 files）· `a63e355a3`（close-out records 4 files）；worktree clean
- loop-state snapshot: `.specify/specs/129-docs-evidence-gate/test-evidence/loop-state-requirements.json` → `loop_state=DONE`
- anomaly: 未发现异常（阶段偏差已在阶段回传具名披露：`create-new-requirements.sh` 未运行——已预建分支，按固定身份手工 scaffold spec dir；run-determination 无源参数四量 `not_evaluated`）

## 2. Goal progress
- n/a（本线未绑定 Goal；`goal_slug: -`）

## 3. Team configuration review
- n/a（未绑定 team；无 team 运行证据）
- evidence: 无（不适用）

## 4. Next stage concurrency / roster
- requested: 24; effective: not_evaluated (single-unit at clarify); effective_reason: single-unit
- stage max_parallel: 1; verifier reserve: 1
- roster: single stage-worker（clarify 单一单元）

## 5. Direction audit
- reload tier: T0+T1
- Q1 rules: unattended / no approval request / U4→next / spine-before-action / workspace-guard / fast-fail / gates / budget / report discipline — 全部在 force（证据：状态脊 U2/U3/U4 记录；确定性门三绿 validate / pre-analyze / decomposition + flow-class lookup）
- Q2 process: 上一动作（requirements U4）按规则完成——哨兵 + 产物 + 独立复核（驱动复跑门）+ Wrap-up 记账齐备，无「报告替代执行」— evidence: 状态脊 § U4 requirements；`git log 1a4f85e7b a63e355a3`
- Q3 next action: 状态脊 Stage Plan 指定下一阶段 clarify（U2 派发，哨兵 CLARIFY-DONE）— evidence: 状态脊 § Stage Plan
- Q4 spine freshness: 状态脊已写入 U1/U0.5/OBSERVER/U2/U3/U4 记录，fresh 于本次 checkpoint — evidence: 状态脊 mtime 与本节
- Q5 territory/workspace: 阶段提交只含本特性产物（11 + 4 files）；worktree clean；`workspace-guard.py --check workspace-requirements.json` → clean（rc 0）— evidence: `git show --stat 1a4f85e7b a63e355a3`
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a
- re-read after convergence: not applicable
