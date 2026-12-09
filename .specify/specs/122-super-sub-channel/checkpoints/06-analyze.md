# Checkpoint 06 — analyze

## 1. Artifact verification
- sentinel: ANALYZE-DONE（第 4 轮 integrator；`exit=0 sentinel=1`）
- U4: **pass** — 四轮并发波 + 每轮验证波 + 确定性归并；门判据「新增 CRITICAL/HIGH = 0 且前轮 C/H unresolved = 0」满足
- 轮次读数（收敛轨迹）:

| 轮次 | 新增 C/H | 上一轮 C/H 判定 | 门 |
|---|---|---|---|
| 1（stage_attempt 1） | C1 / H31 | — | fail |
| 2（修复后） | C0 / H15 | 32 → resolved 25 / partially 7 / unresolved 0 | fail |
| 3（修复后） | C0 / H3 | 15 → resolved 14 / partially 1 / unresolved 0 | fail |
| 4（修复后） | **C0 / H0** | 3 → resolved 3 / partially 0 / unresolved 0 | **pass** |

- 每轮回环修复: requirements（3 次）、plan 重审（2 次，含 research + 契约）、tasks（2 次，含契约+任务联合 1 次）
- 证据: `test-evidence/analyze/merged-report{,-r2,-r4}.md` + `r{2,3,4}-wp0N-findings.md` + `wp/…verdict.json`
- commits（回环期间）: 670e51165 / e14962e04 / ba8b400e2 / 863ad2a3c / 4d6177909 / 221529246 / cf4147b0b / 2cbba42df
- anomaly: 各轮 worker/integrator 回传均含显式异常行位；无阶段级 ANOMALY
- 遗留（不入门判据，转入 implement 关注）: 新增 MEDIUM 1 / LOW 4（第 4 轮）+ 历史 MEDIUM/LOW 清单（merged-report-r4 §3）；`A-11`（run-agent/SKILL.md:131-135 七字段载体的消除义务）**明确落在 implement 阶段**

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 Goal | not_evaluated | `.specify/state/122-super-sub-channel.md` § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a（未绑定 team）；proposal: none；ratification: not-ratified；applied: no

## 4. Next stage concurrency / roster
- 下一阶段 `implement`：62 任务 / tests mode **ON**；按分解契约 MUST 切成有界包（~10 任务/包，每包 ≤16 → **7 包**）；多写包声明 `write_isolation=worktree`（child line + 独立 worktree）或按 shared-tree 写-独规则串行
- requested: 24；effective: 依槽位与写隔离形态重算（slot_cap 6 − verifier_reserve 1 = 5）
- roster: `stage-planner`（驱动）/ `stage-worker` ×7 / `stage-verifier` ×7 / `stage-integrator` ×1
- **环境前提（不可绕过）**: `SPECKIT_PYTHON=/usr/bin/python3`（tasks.md § Environment Prerequisites；`run-tests.sh` 的 resolve 在本 worktree 失败）
- **收口硬门（115）**: implement 结尾 MUST 产出 `closure-verdict.json`（`closure-acceptance-check.py`），U4 复跑同一引擎并比对读数身份；`verification.md` 的 `HARD_GATE_END_SHA` 须重写为收尾提交并在 `base..end` 上跑 `tests/contract/test_closure_hard_gate.py`

## 5. Direction audit
- reload tier: T0 + T1（阶段边界）
- Q1 rules: `unattended` / U4→next / spine-before-acting / workspace-guard / fast-fail / 门禁纪律 / 预算（E2 baseline 槽位**仍未消耗**——implement 起点即消耗）/ 报告纪律 — 全部在 force
- Q2 process: verdict = 符合 — 四轮回环全部按门判据客观收敛，无静默放行；两处 §7.4 偏差已具名
- Q3 next action: verdict = 符合 — 下一动作 = `implement`
- Q4 spine freshness: verdict = 符合 — 状态脊含第 1–4 轮全部读数与回环提交
- Q5 territory/workspace: verdict = 符合 — 写动作只在 worktree + 本线状态脊
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction；disposition: n/a

## Observations
- statement: analyze 的「门判据」只度量 CRITICAL/HIGH，不度量 MEDIUM/LOW；四轮回环中 MEDIUM 从 58 → 31 → 若干 → 1，但始终有遗留，门仍可判 pass
- framework_location: `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 质量门编排（analyze 门判据）+ `skills/internal/analyze-artifacts/SKILL.md`
- recurrence: 1
- disposition: none
- evidence: `merged-report-r4.md` §0.4 门判定与 §3 遗留清单