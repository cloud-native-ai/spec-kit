# Checkpoint 03 — plan

## 1. Artifact verification
- sentinel: PLAN-DONE（`exit=0 sentinel=1 progress=stream detached=yes`；子进程运行约 24 分钟）
- U4: pass — 哨兵 ✓；产物 ✓（plan 阶段权威产物集齐备）；纪律 ✓（无 push、无越阶段、未提交/还原他人脏文件）；Wrap-up 记账 ✓（`0cb2b93f3`：session run-determination + feedback + exec-quant）
- artifacts: `plan.md`（367 行）、`data-model.md`（111）、`quickstart.md`（134）、`feature-ref.md`（122）、`research.md`（594 行 / 63 唯一来源 URL）、`contracts/`（6 份 / 79 条款）
- commits: 5876a488e（plan 产物集）、0cb2b93f3（wrap-up 记账）
- anomaly: 阶段回传未发现异常
- 确定性门（驱动侧独立复跑）:
  - `pre-analyze-check.py --stage plan` → `decision=pass errors=0 advisories=18 waived=0`（`fr=31 sc=13 clauses=79 files=13`）；18 条 advisory 全为 `missing-path`，指向 implement 阶段将创建的文件
  - `validate-decision-tensions.py` → 0 error / 0 warning（4 条 tension 记录）
  - `overlap-check.py` → `decision=overlap`（64 处 / 104 specs）→ 已裁决，见 §overlap 裁决
- 关键设计读数（子代理产出，待 analyze / review 复核）:
  - 通道维度**只落 owner 页与派发面**，协议承载不落地（T-001）
  - 能力探测用**可执行文件的静态标记扫描**，不用声明面读取或握手（T-002；理由：声明面读取的确定性不足以作探测，且握手有副作用）
  - 探测记录落既有派发日志目录的逐件文件，attempt 记录只带指针（T-003）
  - 不新增 instructions 常驻节（T-004）
  - 本机实测：`qodercli 1.1.108` 的 `--help` 声明面**不含** `--acp`，但隐藏标志 `--acp` 是可用的 ACP v1 服务端；探测方法给出三次扫描逐字节相同的确定性证据
  - 区分两个同名不同物的 ACP：Agent Client Protocol（Zed / JetBrains）与 Agent Communication Protocol（IBM / BeeAI）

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
- requested: 24；effective: 1（planned）；reason: `single-unit`（tasks 阶段的可表示单元集为 `tasks.md` 的一次成文；单元图无写域互斥且时间重叠的独立单元）
- stage max_parallel: 1；verifier reserve: 1
- roster: `stage-worker`（单包路径；阶段 U4 由驱动执行）
- 承载: fork（qodercli 子进程经 `stage-runner.sh`）
- 本阶段附加: tasks 阶段 MUST 带 `PLAN CONSTRAINT` 块（`plan_constraint=active since 2026-12-09T04:56:00Z`，`plan_commit=5876a488e`，`approved_baseline_commit=5876a488e`）；任务行须落在 `^- [ ] T[0-9]{3}` 形态，且总任务数 ≤ 160（拆分门上限）

## 5. Direction audit
- reload tier: T0 + T1（阶段边界）
- Q1 rules: `unattended`（无审批请求）/ U4→next（plan 四条件 + 三门实跑通过后才放行 tasks）/ spine-before-acting（派发前、终止、U4、裁决、plan_constraint 登记均先写状态脊）/ `workspace-guard`（派发前 snapshot）/ fast-fail（overlap 门红未静默放行，已做归属裁决并具名记录两处偏差）/ 门禁纪律（pre-analyze / validate-decision-tensions / overlap 三门实跑）/ 预算（E2 baseline 槽位未消耗，plan 为 docs-only）/ 报告纪律（已给进度）— 全部在 force
- Q2 process: verdict = 符合 — overlap 门红没有被当作「产物看起来对」放行；裁决有决定性证据（`git worktree list` 与 registry 逐条读数）
- Q3 next action: verdict = 符合 — 下一动作是派发 `tasks`（阶段链顺序），与 U0 阶段计划一致
- Q4 spine freshness: verdict = 符合 — 状态脊含 plan 结果、三门读数、`overlap_adjudication`、`plan_constraint=active`，晚于最后提交 0cb2b93f3
- Q5 territory/workspace: verdict = 符合 — 写动作落在本线 worktree 与本线状态脊；未写其它线状态脊（具名偏差，见 §1 与状态脊）
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no pushable correction in this checkpoint
- re-read after convergence: not applicable

## overlap 裁决（本 checkpoint 承载，状态脊有完整表）
- 64 处重叠全部指向**已终态/历史交付面**或**目录级 nested（非同路径）**
- 决定性证据：`git worktree list` 只有 `master` 与本线 worktree；registry 中 115 / 117 / 118 / 119 / 121 五条活动线全部无 `write_line` / `owned_paths` / `ownership_manifest_path`，且其 worktree 已不存在
- 结论：本线是这些路径当前唯一活写者；不缩减其它线范围、不把本线交付面改只读
- 两处具名偏差（U6 披露）：① 未把裁决写入对方线状态脊（对方 worktree 已不存在、driver 未运行）；② 未重跑至 `clear`（该脚本比较面是历史交付面，无法表达「历史 vs 活」；删交付路径换 `clear` 属伪造交付面）

## Observations
- statement: `overlap-check.py` 在成熟框架里对任何触及共享 owner 页的特性恒报 `overlap`（本线 64 处 / 104 specs），且比较面只有「历史实际交付面」，没有「历史 vs 活写者」维度；同一门在 clarify 时点因 `feature-ref.md` 未产出而结构性返回 `clear`
- framework_location: `skills/external/sdd-loop-driver/scripts/overlap-check.py` + `references/efficiency-model.md` §7.2–§7.4
- recurrence: 2（本线 clarify 时点的 `clear` 与 plan 时点的 `overlap` 是同一缺口的两次读数）
- disposition: none
- evidence: 本 checkpoint §1 的两次 overlap 读数 + 状态脊 §overlap_adjudication 的活写者核验

- statement: 阶段 Wrap-up 引擎会结算其它线的 run-determination 记录（clarify 与 plan 两次均命中 121 线记录）
- framework_location: `scripts/python/run-determination.py` + `scripts/python/exec-quant.py`
- recurrence: 2
- disposition: none
- evidence: 提交 d8021a663（clarify 侧）与 0cb2b93f3（plan 侧，含 `.specify/session/20261204T052455Z-run-determination-speckit-plan-r20261204t042000z-121a.md`）
