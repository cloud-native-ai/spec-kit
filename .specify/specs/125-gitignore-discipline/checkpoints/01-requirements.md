# Checkpoint 01-requirements — requirements

## 1. Artifact verification
- sentinel: `REQUIREMENTS-DONE`（log 最后非空行，exit=0 sentinel=1）
- U4: pass — 状态脊 § U4 requirements（哨兵 / 产物 / 纪律 / Wrap-up 记账 / 确定性门 齐备）
- artifacts: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / 14 assumptions / 10 RS / 6 EP）、`checklists/requirements.md`、`test-evidence/*`、`.specify/features/125-gitignore-discipline.md`、`.specify/features.md`（125 行）
- commits: `9d22d75d3`（artifact）· `7821bb644`（close-out records）· `a9bee0384`（A-11 笔误）
- loop-state snapshot: `.specify/specs/125-gitignore-discipline/test-evidence/loop-state-requirements.json` → `loop_state=DONE sentinel-and-artifacts`
- anomaly: 未发现异常（阶段偏差已在阶段回传具名披露：`create-new-requirements.sh` 未运行——已预建分支避免脚本推导 126 并切分支；按固定身份手工落盘；run-determination 无源参数四量 `not_evaluated`）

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
- Q1 rules: unattended / no approval request / U4→next / spine-before-action / workspace-guard / fast-fail / gates / budget / report discipline — 全部在 force（证据：本 checkpoint 与状态脊 U2/U3/U4 记录；门读数 requirements 三绿）
- Q2 process: 上一动作（requirements U4）按规则完成——哨兵 + 产物 + 独立复核 + Wrap-up 记账齐备，无「报告替代执行」— evidence: 状态脊 § U4 requirements；`git log 9d22d75d3`
- Q3 next action: 状态脊 Stage Plan 指定下一阶段 clarify（U2 派发，哨兵 CLARIFY-DONE）— evidence: 状态脊 § Stage Plan
- Q4 spine freshness: 状态脊已写入 U1/U0.5/OBSERVER/U2/U3/U4 记录，fresh 于本次 checkpoint — evidence: 状态脊 mtime 与本节
- Q5 territory/workspace: 阶段提交只含本特性产物（10 + 4 + 1 files）；worktree clean；`workspace-guard.py --check workspace-requirements.json` → clean — evidence: `git show --stat 9d22d75d3`
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a
- re-read after convergence: not applicable
