# Checkpoint 01 — requirements

## 1. Artifact verification
- sentinel: REQUIREMENTS-DONE（attempt 1；`exit=0 sentinel=1 progress=stream detached=yes`；watcher `attribution=legacy` iter=r20261209T035636Z-122a-req-w01）
- U4: pass（先 fail 后 pass）— 第一次 U4 判**未完成**：`pre-analyze-check.py --stage requirements` 退出码 2（`requirements.md carries no § Runtime Stack & Dependency Ownership`）；经有界修复 `repair1`（sentinel REPAIR1-DONE，commit 069c191e5，+35 行、零删除）后驱动侧复跑同一门 → `decision=pass errors=0 advisories=0 waived=0`，`fr=31 sc=13`
- artifacts: `.specify/specs/122-super-sub-channel/requirements.md`（含 `### Runtime Stack & Dependency Ownership` 10 行 RS、`### Execution Premises` 7 行 EP、`### Inherited Blockers`）、`.specify/features/122-super-sub-channel.md`、`.specify/features.md`（122 行）、`checklists/requirements.md`、`test-evidence/{requirements-validator.txt,flow-class-lookup.txt,requirements.jsonl,requirements-repair1-gates.txt,workspace-requirements.json}`
- commits: 1b1174e5f（observer instance）、d0a5cc745（requirements 31 FR / 13 SC）、069c191e5（requirements 强制节补齐）
- anomaly: 未发现异常（两次派发回传均含显式异常行位）
- 纪律: worktree clean；无 push（`git branch -r` 无 122 远端引用）；无越阶段；未提交/还原他人脏文件；Wrap-up 三步记账齐备（session run-determination + feedback + exec-quant）
- flow-class: 载荷 `error=owner-unavailable` → 走 `owner-unavailable` 分支（记降级观测、保持执行类门禁集、未按表达类四项校验）；post-stage lookup `flow_class=execution / source=declaration / marker=null / error=-`，与载荷 class 一致
- 其它确定性门: `decomposition-check.py --mode plan` → `proceed`（fr_count=31 ≤ 120）；`workspace-guard.py --check` → `clean`（branch=122-super-sub-channel，specs 含 122）
- 已知偏差（记录，不阻塞）: 阶段提交内含运行时记账文件（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/`）——本线为仓内唯一写线且记录落在本 worktree，与 121 先例同形；`checklists/requirements.md` 由 requirements 阶段提前创建，checklist 阶段仍须新增本阶段清单文件

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 Goal（`goal_slug=-`；直接执行运行不创建 goal，见 `shared/declarations/facts/goal-team-handoff-threshold.yaml`） | not_evaluated | `.specify/state/122-super-sub-channel.md` § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 本线未绑定 team（`team_slug=-`），本阶段为 `single-package` 决策，无 package ledger，`wp-report.py` 无输入
- symptom: none
- proposal: none
- ratification: not-ratified
- applied: no

## 4. Next stage concurrency / roster
- requested: 24；effective: 1（planned）；reason: `single-unit`（clarify 阶段可表示单元集为 requirements.md 的一次澄清写回，size=1）
- stage max_parallel: 1；verifier reserve: 1
- roster: `stage-worker`（单包路径；无 `stage-verifier` / `stage-integrator` 席位——single-package 路径下阶段 U4 由驱动执行）
- 承载: fork（qodercli 子进程经 `stage-runner.sh`）；宿主 in-process 路径 BANNED

## 5. Direction audit
- reload tier: T0 + T1（阶段边界）
- Q1 rules: `unattended`（未请求审批，两次派发均直接执行）/ U4→next（门失败时未放行 plan，改派有界修复）/ spine-before-acting（U2 派发前、U3 终止、U4 判定均先写状态脊）/ `workspace-guard --check`（clean）/ fast-fail（门失败即具名上送并修复，未静默放行）/ 门禁纪律（pre-analyze + decomposition 两门均实跑）/ 预算（E2 baseline 槽位未消耗，requirements 为 docs-only）/ 报告纪律（每 15 分钟内已给进度）— 全部在 force，证据 = 状态脊各段与本文件 §1
- Q2 process: verdict = 符合 — 无「以报告代替执行」；repair1 未被当作阶段完成；子代理 turn-limit 未出现
- Q3 next action: verdict = 符合 — 下一动作是本 checkpoint 之后派发 `clarify`（阶段链顺序：requirements → clarify），与 U0 阶段计划一致
- Q4 spine freshness: verdict = 符合 — 状态脊含 requirements 尝试结果、门读数、repair1 派发记录与两条框架观察，晚于最后一次提交 069c191e5
- Q5 territory/workspace: verdict = 符合 — 全部写动作落在本线 worktree 与 `.specify/state/122-super-sub-channel.md`；未触碰其它线的 worktree / spec 目录 / 状态脊；`workspace-guard --check` clean
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no pushable correction in this checkpoint
- re-read after convergence: not applicable

## Observations
- statement: `/speckit.requirements` 阶段自跑的 requirements validator 报 `status ok / 0 error / 0 warning`，而驱动侧确定性门 `pre-analyze-check.py --stage requirements` 以退出码 2 判 input error（缺 `§ Runtime Stack & Dependency Ownership` 与 `§ Execution Premises`）
- framework_location: `scripts/python/validate-requirements.py`（六项检查面）与 `.specify/shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership · § Execution Premises · § Inherited Blockers · § Schema Uniqueness（强制节集合）之间无交叉检查
- recurrence: 1
- disposition: none
- evidence: `.specify/specs/122-super-sub-channel/test-evidence/requirements-validator.txt`（0 error）与 `.specify/specs/122-super-sub-channel/test-evidence/requirements-repair1-gates.txt`（修复前 exit_code=2 记录）
