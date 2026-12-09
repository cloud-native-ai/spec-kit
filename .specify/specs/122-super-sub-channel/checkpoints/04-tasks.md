# Checkpoint 04 — tasks

## 1. Artifact verification
- sentinel: TASKS-DONE（`exit=0 sentinel=1 progress=stream detached=yes`）
- U4: pass — 哨兵 ✓；产物 ✓（`tasks.md`）；纪律 ✓（无 push、无越阶段、未提交/还原他人脏文件）；Wrap-up 记账 ✓（`376fc9ed7`：session run-determination + feedback + exec-quant）
- artifacts: `.specify/specs/122-super-sub-channel/tasks.md`（**58 条任务行**，窄模式 `^- [ ] T[0-9]{3}`；79 条契约条款绿点；tests mode = **ON**）
- commits: fd391a7e9（任务清单）、376fc9ed7（wrap-up 记账）
- anomaly: 阶段回传未发现异常；`PLAN-EDIT:` 声明 = 无（`audit-plan-changes.py` 读数 `touched_paths=[] / undeclared=false / classification=none`）
- 确定性门（驱动侧独立复跑）:
  - `decomposition-check.py --mode tasks` → `proceed`（`fr_count=31 task_count=58`，上限 120 / 160）
  - `pre-analyze-check.py --stage tasks` → `decision=pass errors=0 advisories=62 waived=0`（`fr=31 sc=13 tasks=58 clauses=79 files=14`）；62 条 advisory = 61 条 `missing-path`（implement 阶段将创建的测试/脚本/夹具路径）+ 1 条 `external-clause`（`tasks.md:39` 引用外部命名空间条款 `GATE-10`）
  - `audit-plan-changes.py --base 5876a488e --head HEAD` → `touched_paths=[]`、`undeclared=false`
- 已知偏差（记录，不阻塞）: Wrap-up 引擎再次结算其它线记录（120a 与 121a 的 tasks run-determination），随 `376fc9ed7` 具名提交

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 Goal（`goal_slug=-`） | not_evaluated | `.specify/state/122-super-sub-channel.md` § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 本线未绑定 team（`team_slug=-`）；本阶段为 `single-package` 决策，无 package ledger
- symptom: none
- proposal: none
- ratification: not-ratified
- applied: no

## 4. Next stage concurrency / roster
- requested: 24；effective: 1（planned）；reason: `single-unit`（checklist 阶段的可表示单元集为一份需求质量清单的成文）
- stage max_parallel: 1；verifier reserve: 1
- roster: `stage-worker`（单包路径；阶段 U4 由驱动执行）
- 承载: fork（qodercli 子进程经 `stage-runner.sh`）
- 快车道裁决点: 入口**未**携带 `fast-lane=opt-in` → `decision=full-chain`（无 E1 准入记录），`checklist` 阶段照常执行；`analyze` 与 `review` 始终必经

## 5. Direction audit
- reload tier: T0 + T1（阶段边界）
- Q1 rules: `unattended`（无审批请求）/ U4→next（四条件 + 三门实跑通过后才放行 checklist）/ spine-before-acting（派发前、终止、U4 均先写状态脊）/ `workspace-guard`（派发前 snapshot）/ fast-fail（门与偏差具名记录）/ 门禁纪律（decomposition / pre-analyze / plan-changes 三门实跑）/ 预算（E2 baseline 槽位未消耗，tasks 为 docs-only）/ 报告纪律（已给进度）— 全部在 force
- Q2 process: verdict = 符合 — 58 条任务行未超拆分门上限，未自行改范围；plan 产物零触碰
- Q3 next action: verdict = 符合 — 下一动作是派发 `checklist`（阶段链顺序），与 U0 阶段计划一致；快车道未 opt-in，完整链不变
- Q4 spine freshness: verdict = 符合 — 状态脊含 tasks 结果与三门读数，晚于最后提交 376fc9ed7
- Q5 territory/workspace: verdict = 符合 — 写动作落在本线 worktree 与本线状态脊；跨线记录结算已具名披露
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no pushable correction in this checkpoint
- re-read after convergence: not applicable

## Observations
- statement: 阶段 Wrap-up 引擎会结算其它线的 run-determination 记录（clarify / plan / tasks 三次均命中，第三次一次命中两条：120a 与 121a）
- framework_location: `scripts/python/run-determination.py` + `scripts/python/exec-quant.py`
- recurrence: 3
- disposition: none
- evidence: 提交 d8021a663（clarify）、0cb2b93f3（plan）、376fc9ed7（tasks）
