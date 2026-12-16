# Checkpoint 01 — requirements

## 1. Artifact verification
- sentinel: REQUIREMENTS-DONE（exit=0 sentinel=1 progress=stream detached=yes）
- U4: pass — 状态脊 § U4 — requirements；证据 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / requirements.jsonl / verbatim-check.txt / measurements-2026-12-16.txt）
- artifacts: `.specify/specs/127-deterministic-checklist-gate/requirements.md`（391 行 / 28 FR / 9 SC / 15 assumptions）、`.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md`、`.specify/features.md`（127 行）、`.specify/features/127-deterministic-checklist-gate.md`；提交 `4f3d4bfd0`（产物）+ `8c1ac6d1e`（close-out records）
- loop-state snapshot: `loop_state=DONE`, `verdict_source=derived`, `loop_state_reason=sentinel-and-artifacts`, `recovery_action=verify`（`commit-baseline-unknown`：stage_base_commit 未在本脊填写；非缺陷，阶段提交已核）
- anomaly: 未发现异常（已知摩擦披露：`create-new-requirements.sh` 未运行——branch/spec 已预建，手工 scaffold 就地填写）

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 本线未绑定 team（team_slug=-）；无 wp-report / team run report / ledger
- symptom: n/a（单单元阶段未拆解，single-package）
- proposal: none
- ratification: not-ratified
- applied: no

## 4. Next stage concurrency / roster
- requested: 24；effective: 1；reason: single-unit（clarify 可表示单元集 {clarify 单次成文}，size=1；serial_reason_code=single-unit）
- stage max_parallel: 1；verifier reserve: 1
- roster: stage-worker（单包 clarify-wp01）

## 5. Direction audit
- reload tier: T0+T1
- Q1 rules: unattended / no approval request / U4 -> next stage / spine written before acting / workspace-guard check / fast-fail / gate discipline / budget / report discipline — all in force（证据：状态脊 § Driver Contract；本 checkpoint 前 `workspace-guard --check` clean）
- Q2 process: 上一动作（requirements U4 + 独立复跑三门 + wrap-up 记账核验）按规则完成，无报告替代执行 — evidence: 状态脊 § U4 — requirements；`validate-requirements` 0/0、`pre-analyze --stage requirements` pass、`decomposition-check` proceed
- Q3 next action: clarify（阶段计划命名；按阶段链 requirements → clarify）— evidence: 状态脊 § Stage Plan
- Q4 spine freshness: 状态脊在 U4 后已追加（U2/U3/U4 记录）；本次 checkpoint 提交紧随其后 — evidence: 状态脊
- Q5 territory/workspace: 阶段提交仅本特性产物；`git status --porcelain` 空；`workspace-guard --check` clean — evidence: `test-evidence/workspace-requirements.json`
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no history correction
- re-read after convergence: n/a

## Observations
- statement: `line-registry.py register --worktree-path` 在 worktree 位于 repo 内 `.specify/.tmp/` 下时被 `worktree_path must be outside repo_root` 拒绝（需按 125 先例不带 `worktree_path` 登记，watcher 因而走 legacy 单目标）
- framework_location: `skills/external/sdd-loop-driver/scripts/line-registry.py`（register/validate_entry）
- recurrence: 1
- disposition: none
- evidence: 状态脊 § U0.5 线路登记 + lease（处置披露）
- statement: `watch-target.sh` 同时给 `--deadline-epoch` 与 `--deadline-grace>0` 时把 `window_end` 扩到 `deadline+grace`，`--window` 不再按期返回 RUNNING（本线以 `--once` 快照循环兜底）
- framework_location: `skills/external/sdd-loop-driver/scripts/watch-target.sh`（run_single）
- recurrence: 1
- disposition: none
- evidence: 状态脊 § U2 — requirements（watch 说明）；交叉引用 125 状态脊 U3 观测（仅引证，不累加）
