# Checkpoint 02 — clarify

## 1. Artifact verification
- sentinel: CLARIFY-DONE（`exit=0 sentinel=1 progress=stream detached=yes`）
- U4: pass — 四条件齐备：哨兵 ✓；产物 ✓（`requirements.md` 写回 + 提交 `86ba8fb54`）；纪律 ✓（无 push、无越阶段、未提交/还原他人脏文件）；Wrap-up 记账 ✓（`b5859315a`：session run-determination + feedback + exec-quant）
- artifacts: `.specify/specs/122-super-sub-channel/requirements.md`（+47/-13；FR 31 / SC 13 未变）、`.specify/features.md`（Binding basis 行更新）、`.specify/features/122-super-sub-channel.md`、`test-evidence/{clarify-gates.txt,clarify.jsonl}`、`journal.md`（观察者 w1，22 行）
- commits: 86ba8fb54（clarify 写回）、b5859315a（wrap-up 记账）、d8021a663（driver records）
- anomaly: 阶段回传 `未发现异常`；观察者 w1 回传 4 条 `ANOMALY:`（框架事实观察，见 §Observations）
- 确定性门（驱动侧独立复跑）: `validate-requirements.py` → 0 error / 0 warning（343 行 / 44 definition rows）；`pre-analyze-check.py --stage requirements` → `decision=pass errors=0 advisories=0`（fr=31 sc=13）；`overlap-check.py` → `decision=clear overlaps=0`（note: current feature has no declaration artifact）
- 澄清结论（5 条 + 1 条规范化动作）: ① 特性绑定 **保留新建 Feature 122**（Mode A 扫描 095 / 019 / 060 / 061 / 023 / 104 逐条裁定）；② 通道分类 owner = 就地扩展既有 `shared/definitions/superagent-definitions.md`，**不新建平行定义页**；③ 通道分类只管辖结构化回传与消息分类的载体，完成判定路径（哨兵 + 最后非空行 + 退出记录）与通道无关且零改动，会移除该路径的协议形态 MUST NOT 采用；④ 「支持」读数只来自确定性探测，既有 owner 声明的能力事实（如 061 的 CLI 能力矩阵）只能作探测输入或候选面，不一致时以探测为准；⑤ 「不引入常驻服务」边界：随派发起止、不留跨运行持久状态、不成为守护进程/调度器/队列/第二状态面的一次性进程或本地套接字对**通道** admissible，对**探测**不 admissible（探测零副作用、MUST NOT 占用端口）；⑥ 术语规范化：本规格「通道」= 通信通道（Communication Channel），MUST NOT 与词汇表既有「反馈通道（Feedback Channel）」（068）混同
- 已知偏差（记录，不阻塞）: ① 观察者 w1 退出记录 `sentinel=0`（末行非 `OBSERVER-DONE`，但 journal 22 行已写入、显式异常行齐备）——观察者非阻塞，按 lifecycle 记为窗口已结算并披露；② clarify 阶段 wrap-up 引擎结算了**另一条线**的记录（`.specify/session/20261204T044956Z-run-determination-speckit-clarify-r20261204t042000z-121a.md` 的 `settled_at` 与 `reason`），该文件在本线 worktree 内被改，已随 `d8021a663` 具名提交；③ 两项待办由 clarify 记为越出本阶段写域（邻近特性详情文件的反向交叉引用；`.specify/glossary.md` 词汇表登记——本线对该文件只读）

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
- requested: 24；effective: 1（planned）；reason: `single-unit`（plan 阶段的可表示单元图是一条链：research → design artifacts → registry/verification；无两个写域互斥且时间重叠的独立单元，WG-13 收益测试不成立）
- stage max_parallel: 1；verifier reserve: 1
- roster: `stage-worker`（单包路径；阶段 U4 由驱动执行）
- 承载: fork（qodercli 子进程经 `stage-runner.sh`）
- 本阶段附加: plan 必须产出 `research.md`（A2A / ACP 等协议事实，每条带 URL、发布/更新日期、访问日期），并按 clarify 的 ⑤ 边界说明所选形态如何满足「不引入常驻服务 / 探测零副作用」

## 5. Direction audit
- reload tier: T0 + T1（阶段边界）
- Q1 rules: `unattended`（无审批请求）/ U4→next（clarify 四条件 + 三门实跑通过后才放行 plan）/ spine-before-acting（派发前、终止、U4 均先写状态脊）/ `workspace-guard`（派发前 snapshot + 阶段后 check）/ fast-fail（门与偏差均具名记录，未静默放行）/ 门禁纪律（validate / pre-analyze / overlap 三门实跑）/ 预算（E2 baseline 槽位未消耗，clarify 为 docs-only）/ 报告纪律（已给进度）— 全部在 force
- Q2 process: verdict = 符合 — 观察者 `sentinel=0` 未被当作阶段失败，也未被当作完成；跨线记录改动已具名提交而非静默还原
- Q3 next action: verdict = 符合 — 下一动作是派发 `plan`（阶段链顺序），与 U0 阶段计划一致
- Q4 spine freshness: verdict = 符合 — 状态脊含 requirements/repair1/checkpoint01/observer-w1/clarify 全部记录，晚于最后提交 d8021a663
- Q5 territory/workspace: verdict = 符合 — 写动作落在本线 worktree 与本线状态脊；跨线记录改动为引擎结算行为且已具名披露；`workspace-guard --check` 待 plan 派发前复核
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no pushable correction in this checkpoint
- re-read after convergence: not applicable

## Observations
- statement: `overlap-check.py` 在 clarify U4 返回 `decision=clear`，但 `checked_specs` 只含当前特性自身，note 为「current feature has no declaration artifact」——交付面声明载体 `feature-ref.md` 是 plan 阶段产物，故 clarify 时点的跨特性重叠预检在结构上无法发现重叠
- framework_location: `skills/external/sdd-loop-driver/scripts/overlap-check.py` + `references/efficiency-model.md` §7.2（当前特性交付面取自 `feature-ref.md`，无声明时回退 `tasks.md` / `plan.md`）
- recurrence: 1
- disposition: none
- evidence: 本 checkpoint §1 的 overlap-check 读数（`checked_specs=["122-super-sub-channel"]`，`note: current feature has no declaration artifact`）

- statement: 阶段 Wrap-up 引擎会结算**其它线**的 run-determination 记录（写入 `settled_at` 并把 `reason` 由 `pending_next_turn` 改为 `no_user_input`），在多线共享树形态下构成跨线写面
- framework_location: `scripts/python/run-determination.py`（结算既有记录）+ `scripts/python/exec-quant.py`（`--action collect` 的 settle 面）
- recurrence: 1
- disposition: none
- evidence: `.specify/session/20261204T044956Z-run-determination-speckit-clarify-r20261204t042000z-121a.md` 的 diff（提交 d8021a663 具名披露）

- statement: 观察者执行在 journal 已写入、显式异常行齐备的情况下仍以 `sentinel=0` 结束（末行是「未发现异常以外的状态不符。」而非约定的 `OBSERVER-DONE`）
- framework_location: `skills/external/sdd-loop-driver/references/observer-lifecycle.md` § Return contract（只要求显式异常行，未定义完成哨兵）与 driver 侧为观察者窗口自定的哨兵之间无契约
- recurrence: 1
- disposition: none
- evidence: `.specify/.tmp/sdd-loop/tmp/122-super-sub-channel/status-122-super-sub-channel-observer-w1`（`exit=0 sentinel=0`）与 `log-122-super-sub-channel-observer-w1.log` 末行
