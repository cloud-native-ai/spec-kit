# Checkpoint 01 — requirements

## 1. Artifact verification
- sentinel: REQUIREMENTS-DONE（exit=0 sentinel=1 progress=stream detached=yes；watcher p02 DONE rc0，log 末行 `REQUIREMENTS-DONE`）
- U4: pass — 状态脊 § U4 — requirements
- artifacts: `.specify/specs/138-agent-support-rebalance/requirements.md`（22 FR / 11 SC / 12 shared strings / Flow Class execution；385 行 / 33 definition rows）、`.specify/features/138-agent-support-rebalance.md`（Draft）、`.specify/features.md` 138 行（Draft，`Total Features` 131→132，132 数据行 = 表头 132）；提交 `4ce308124`（规格 + 证据）+ `caf6cd51c`（Wrap-up records）
- 门读数: validate-requirements 0 error / 0 warning（385 行 / 33 def rows / 12 shared strings）；flow-class-check lookup execution / - / source=declaration（rc0）；pre-analyze --stage requirements pass（0 err / 0 adv，fr22 / sc11）；decomposition --mode plan proceed（fr22 < 120）；overlap clear（无交付路径声明，跨特性重叠留 plan Fact Impact Sweep 裁决并注明）；verbatim byte_identical=True（310 chars / 440 bytes / sha256 e7a4aa7e…）
- E3: requirements.jsonl `not-run-docs-only`（六字段，stage_base 9c5b6398f784ecbb6fd8066d29ea4b632d539d79）
- Wrap-up: run-determination / exec-quant / feedback / close-out receipt 齐（unit `skill:create-requirements`，feature `138-agent-support-rebalance`，feedback 非阻塞未外发）
- anomaly: 无阻断；阶段自披露 1 条设计性偏差（`create-new-requirements.sh` 在 branch-free sandbox 执行以保持固定编号 138 且不切分支，记录于 test-evidence/scaffold.txt），驱动复核接受
- 驱动侧 watcher 归属异常（已处置并披露）：`--line-id/--registry` 归属模式因 registry 条目无 `worktree_path` 报 `branch-mismatch` 误判 DEAD（进程实测存活且正常推进）；按 136/134 先例切 legacy 单目标模式（省略归属参数），p02 DONE 终判正常；本线单线无并发，legacy 安全

## 2. Goal progress
| criterion | degree | evidence_ptr |
|---|---|---|
| n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |

## 3. Team configuration review
- evidence: n/a — 未绑定 team；proposal none；ratification not-ratified；applied no

## 4. Next stage concurrency / roster
- requested 24；effective 1；reason single-unit（clarify 单单元）；verifier reserve 1；roster stage-worker(clarify)

## 5. Direction audit
- reload tier T0+T1；Q1 rules in force（unattended / no approval / U4→next / spine-before-act / fast-fail / gate discipline / budget / report）；Q2 requirements 按规则完成（四条件全过 + Wrap-up 齐 + 门全绿）；Q3 next=clarify；Q4 spine 已追加；Q5 territory 仅本特性产物，worktree tracked clean；verdict **on-track**

## 5b. Published-state check
- scope n/a — no history correction
