# Checkpoint 01 — requirements

## 1. Artifact verification
- sentinel: REQUIREMENTS-DONE（exit=0 sentinel=1 progress=stream detached=yes；watcher w03 DONE rc0，log 末行 `REQUIREMENTS-DONE`）
- U4: pass — 状态脊 § U4 — requirements
- artifacts: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`（24 FR / 10 SC / Flow Class execution；403 行 / 34 definition rows / 0 shared strings）、`.specify/features/140-legacy-cleanup-boundaries.md`（Draft）、`.specify/features.md` 140 行（Draft，`Total Features` 133→134，134 数据行）；提交 `d721c8f1b`（规格 + 证据）+ `9a04577d8`（Wrap-up records）
- 门读数（驱动独立复跑一致）：validate-requirements 0 error / 0 warning（403 行 / 34 def rows / 0 shared strings）；flow-class-check lookup execution / - / source=declaration（rc0）；pre-analyze --stage requirements pass（0 err / 0 adv，fr24 / sc10）；decomposition --mode plan proceed（fr24 < 120）；overlap clear（无交付路径声明，跨特性重叠留 plan Fact Impact Sweep 裁决）；verbatim 100 chars / 202 bytes / sha256 94348a69… 三项全等（驱动独立复算一致）
- E3: requirements.jsonl `not-run-docs-only`（六字段，stage_base 4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c）
- Wrap-up: run-determination / exec-quant / feedback / close-out receipt 齐（unit `skill:create-requirements`，feature `140-legacy-cleanup-boundaries`，feedback 非阻塞未外发）
- anomaly: 未发现异常（stage 自披露 scaffold 固定身份经 gitignored sandbox 校正，不改变产品路径；无阻塞）
- 重试披露：attempt-1 一次通过（watcher w01/w02 RUNNING → w03 DONE；DONE 前 elapsed ~528s）；watcher 为 legacy 单目标模式（单活动线，watch-model §11 允许；--deadline-grace 0 保持有界窗口）

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 未绑定 team；proposal none；ratification not-ratified；applied no

## 4. Next stage concurrency / roster
- requested 24；effective 1；reason single-unit（clarify 单单元）；verifier reserve 1；roster stage-worker(clarify)

## 5. Direction audit
- reload tier T0+T1；Q1 rules in force（unattended / no approval / U4→next / spine-before-act / fast-fail / gate discipline / budget / report）；Q2 requirements 按规则完成（四条件全过 + Wrap-up 齐 + 门全绿，四类缺口与取代边界落 FR）；Q3 next=clarify；Q4 spine 已追加；Q5 territory 仅本特性产物，worktree tracked clean；verdict **on-track**

## 5b. Published-state check
- scope n/a — no history correction
