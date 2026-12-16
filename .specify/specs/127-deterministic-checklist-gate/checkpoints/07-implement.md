# Checkpoint 07 — implement

## 1. Artifact verification
- sentinel: IMPLEMENT-DONE（exit=0 sentinel=1 progress=stream detached=yes）
- U4: pass — 状态脊 § U4 — implement；证据 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`（u4-rerun.json / u4-guard-run.txt / u4-implement-readings.txt / test-budget-audit-implement.txt / closure-verdict.json / closure-verdict-rerun.json / stage-evidence-index.md / workspace-implement.json）
- artifacts: 引擎 `scripts/python/validate-checklist.py` + `.specify/scripts/python/validate-checklist.py`；模板/方法指引/命令模板+副本/技能/`run-determination.py` `--feature` 全量传播（87 编译单元）/`sanitize`/`src`/`docs`/`stage-prompts.md`；3 新测试模块 + 7 受钉测试同趟更新；4 包提交链 `035b75ce7` → … → `57cd29b15` / `8977d0946` / `0b4b20ca3` / `840f4cc74` / `edcfc39c0` + integrate `629de9e2b` + U4 记录 `a27f54b51`；tasks 48/48 `[X]`；两载体 `Implemented`；`closure-verdict.json` accept（final 4/4）；`HARD_GATE_END_SHA` 已重写为 `edcfc39c0`；`closure-verdict-rerun.json` / `u4-rerun.json` accept
- 门（驱动核验）: U4 独立复跑 closure-acceptance-check（在 `edcfc39c0` 确切树）verdict=accept（claimed_status=Implemented，final 4/4，waived=[]）；`test_closure_hard_gate.py` 14 passed / 2 failed（两失败名均在 E2 baseline 285 名内，无新增失败）；`audit-plan-changes`（spec 相对路径）touched_paths=[] undeclared=false；test budget audit implement：`slots=baseline:1 closure:0 reruns=0 exceptions=0 unknown=1 environment_failures=0` / `stages=6 complete=5`（仅 review 阶段证据待位，预期）
- 四包 verifier：pkg1 pass 7/7、pkg2 pass 15/15、pkg3 pass 16/16、pkg4 pass 13/13
- 披露：① 驱动侧补跑 implement Wrap-up（各包/集成器提示词未携带 Wrap-up 步骤——驱动构造缺陷，同 125 先例）；② pkg4 T048 收口登记按证据补勾 T001–T036 行（48/48，literal zero-open=0，纠正类）；③ pkg1 verifier 只读窥视 129 线 tmp verdict 以对照 E6 字段形态（隔离项只读、未改动，已披露）
- anomaly: 未发现异常

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 本线未绑定 team（team_slug=-）；无 wp-report / team run report / ledger
- symptom: n/a
- proposal: none
- ratification: not-ratified
- applied: no

## 4. Next stage concurrency / roster
- requested: 24；effective: 1；reason: single-unit（review 阶段单一四段评审 pass；阶段内读域由同一执行体分四段完成）
- stage max_parallel: 1；verifier reserve: 1
- roster: stage-worker（review-wp01）

## 5. Direction audit
- reload tier: T0+T1
- Q1 rules: unattended / no approval request / U4 -> next stage / spine written before acting / workspace-guard check / fast-fail / gate discipline / budget / report discipline — all in force（证据：状态脊 § Driver Contract；`workspace-guard --check` clean）
- Q2 process: 上一动作（implement 4 包 + 逐包 verifier + integrate + U4 独立复跑/硬门读数/记账补跑）按规则完成 — evidence: 状态脊 § U3/U4 implement；`u4-implement-readings.txt`
- Q3 next action: review（阶段计划命名；四段评审 + 验收现实检查；sentinel REVIEW-DONE；REVIEW 区间 = REVIEW_BASE=`a5627d6b7`（checkpoint 06 末提交）→ REVIEW_HEAD=`629de9e2b`（implement-integrate 收尾提交；其后 `a27f54b51` 为 U4 记录提交，range 外推记录））— evidence: 状态脊 § Stage Plan
- Q4 spine freshness: 状态脊含 implement 各包/逐包 verifier/integrate/U4 与 test-budget ledger — evidence: 状态脊
- Q5 territory/workspace: 阶段提交仅本特性产物；`git status --porcelain` 仅余 driver 待提交件 workspace-implement.json；`workspace-guard --check` clean — evidence: `test-evidence/workspace-implement.json`
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a — no history correction
- re-read after convergence: n/a

## Observations
- statement: `audit-plan-changes.py` 的 `--plan-owned plan.md` / `research.md` 以 pathspec 匹配任意同名文件，会把 `templates/commands/plan.md`、`templates/commands/research.md` 误判为 plan-owned 触碰（需用 spec 相对路径规避误报）
- framework_location: `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py`（pathspec）
- recurrence: 1
- disposition: none
- evidence: `test-evidence/u4-implement-readings.txt`；状态脊 § U4 — implement
- statement: implement 各包/集成器阶段提示词未携带 Wrap-up 记账步骤，驱动侧需补跑 `/speckit.implement` Run Determination / Exec Quant / Feedback（同 125 先例）
- framework_location: `skills/external/sdd-loop-driver/references/dispatch-recipes.md`（implement 派发形态）
- recurrence: 1
- disposition: none
- evidence: 状态脊 § U4 — implement wrap-up 补跑记录
