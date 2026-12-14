# Checkpoint 07-implement — implement

## 1. Artifact verification
- sentinel: `IMPLEMENT-DONE`（integrator log 最后非空行，exit=0 sentinel=1）
- U4: pass — 状态脊 § U4 implement（哨兵 / 产物 / 纪律 / Wrap-up 记账补跑 / 114 两载体 / 115 硬门读数）
- artifacts: 30/30 tasks `[X]`；pkg1–pkg3 + 集成器提交链（pkg1 `e722c5e77`→`2a29384e0`；pkg2 `66c2db13d`→`4c4d3c383`；pkg3 `0ff36846b`/`6e25183f8`）；收尾提交 `1ad36eefc`（closure-verdict.json + stage-evidence-index.md + HARD_GATE 两行）；U4 记录 `8b374a1e5`（END 重写为 `1ad36eefc` + u4-rerun.json）；三包 verifier verdict 均 pass
- 门读数：closure-acceptance-check `verdict=accept`（claimed_status=Implemented, final 3/3）；U4 独立复跑 `accept`；closure 守卫 `14 passed / 2 failed`（2 失败均为 baseline-failed.txt 281 名内既有名，`comm -13` 空）；`audit-test-budget --stage-check implement`：`slots=baseline:1 closure:0`、`stages=6 complete=5`（唯一 fail 为 review 证据待位，预期）
- anomaly: 具名披露——① 两载体 Implemented 于 `6e25183f8` 先于 closure 读数翻转（同 124 pkg3 先例；`claimed_status=Implemented`）；② 驱动侧补跑 implement Wrap-up 记账（三包/集成器提示词未携带 Wrap-up 步骤）；③ 集成器 fast-fail 纠正类披露：HARD_GATE_BASE_SHA 采用 feature base `aaccec31d`（非 `9d22d75d3^`=`9a88ae97a`），与 SC-009/scope-closure/measurements 一致

## 2. Goal progress
- n/a（未绑定 Goal；`goal_slug: -`）

## 3. Team configuration review
- n/a（未绑定 team）

## 4. Next stage concurrency / roster
- requested: 24; effective: not_evaluated (single-unit at review); effective_reason: single-unit
- stage max_parallel: 1; verifier reserve: 1
- roster: review stage（四段 + ARC）
- REVIEW_BASE=64960108e（implement 阶段基点 = checkpoint 06）；REVIEW_HEAD=1ad36eefc（implement 收尾提交）

## 5. Direction audit
- reload tier: T0+T1
- Q1 rules: 全部在 force；plan 约束 active（implement 阶段零 PLAN-EDIT；repair-r1/r2 已有记录）
- Q2 process: implement 阶段按规则完成：3 包串行 + 三包独立 verifier + 集成器收尾 + U4（115 硬门两读数 + END 重写 + 守卫）
- Q3 next action: 下一阶段 review（U2 派发；REVIEW_BASE=64960108e；REVIEW_HEAD=1ad36eefc；只读四段评审 + ARC）
- Q4 spine freshness: 状态脊已写入 implement fence / E2 记账 / 各包与硬门记录（本节随 driver record 提交）
- Q5 territory/workspace: 产物仅本线特性与证据；worktree clean；`workspace-guard.py --check workspace-implement.json` → clean
- verdict: on-track

## 5b. Published-state check
- scope: n/a — no history correction
- trunk / expected: n/a
- published heads: n/a
- disposition: n/a
- re-read after convergence: not applicable
