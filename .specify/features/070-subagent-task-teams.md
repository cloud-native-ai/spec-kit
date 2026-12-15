# Feature Detail: 驱动子代理的任务拆解与配合机制（Task Decomposition & Team Coordination for Subagent-Driven SDD）

**Feature ID**: 070
**Name**: 驱动子代理的任务拆解与配合机制（Task Decomposition & Team Coordination for Subagent-Driven SDD）
**Description**: 在无人值守 SDD 驱动的阶段边界增加一等的工作拆解与配合层——把阶段拆成有界工作包并用确定性门校验，映射到既有团队席位与协作模式，按依赖图派发、独立验证、确定性集成；阶段哨兵、U4 与全部质量门不变，改进以相对基线的墙钟时间、返工率、并行效率与人工干预数度量。
**Status**: Implemented
**Created**: 2026-10-24
**Last Updated**: 2026-11-22 (implement: 39/39 tasks, analyze rerun READY, review P0=0 with P1 resolved; closure full suite 18 failed / 0 new; SC-001/SC-002 waived by the user; merged at `ca8040f5`; no push)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 070（驱动子代理的任务拆解与配合机制（Task Decomposition & Team Coordination for Subagent-Driven SDD））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 070（驱动子代理的任务拆解与配合机制（Task Decomposition & Team Coordination for Subagent-Driven SDD））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Feature 058 的无人值守循环在阶段边界是串行且整体的：一个子代理执行整个阶段，驱动等待，然后一次性校验。2026-10-24 的测量记录显示，成本集中在最长的 `plan` 与 `review` 阶段，以及 review 之后的单体修复（064 的 review 后修复为 156 分钟）；同时每个规范阶段被重复执行（063 达 2.6 次/阶段，064 为 1.4 次/阶段）。本特性不增加另一个 watcher，而是引入工作拆解与配合层：阶段被拆成有界工作包（输入、输出、写属、依赖、预算、验收证据），经确定性门校验后按依赖图派发；只读包可并行，写包在行工作区内串行；每个包由独立验证者核验，驱动在阶段 U4 之前完成聚合与确定性集成。

边界是严格的：驱动仍是唯一协调者，阶段命令不透明，阶段哨兵 + U4 + checklist/analyze/review 门不变，Feature 064 的线路登记/归属/worktree/集成语义是既有原语而非本特性范围，Feature 067 的 implement part brief 与测试经济学被扩展而非替换。首片只允许只读包并行；并行写包需要 Feature 064 的后续扩展，明确不在本特性。

## Latest Review

- 2026-11-22 implementation audit: WP DAG, output coverage, write ownership, slot and retry gates are delivered, with driver scheduling, independent verification, deterministic integration, and reporting. SC-001/SC-002 are waived and SC-006 is not_evaluated, so no full-benefit claim is made.

Historical registration — 2026-10-24 由 `/speckit.requirements`（无人值守）创建设本 Feature 并绑定；`requirements.md` 30 个 FR 定义行 / 8 个 SC / 5 个用户故事，确定性校验器 exit 0（0 error / 0 warning），大特性拆解门 `decision=proceed`（实测行数恰在上限 30），`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0, advisories=0），质量清单 16/16。Feature 绑定与分支创建两处偏离按规格 Clarifications 显式记录。
- 2026-10-24 `/speckit.clarify`（无人值守）：9 项裁定全部落地——stage-team preset 的位置与 schema（驱动侧模板、不进 create-team 目录、不持久化团队）、WP plan/ledger 的 spine 围栏与 canonical plan_hash、wp-gate 接口与退出码、调度/槽位/本地-远端派发拓扑、独立验证者与 verdict 证据、每包重试 delta 与 U5 升级、指标/报告/基准方法与 `not_evaluated`、opt-out 字段与优先级、跨特性重叠裁决。30 个 FR 未增加，无 070b 延期项；`overlap-check.py` 返回 `clear`（plan 前无声明文件，另附 064/067/068 实际交付面人工裁决），`validate-requirements.py` 重跑 exit 0。详见 `notes/clarify-decisions.md`。
- 2026-10-24 `/speckit.plan`（无人值守）：Draft → **Planned**。设计契约落盘——13 实体 / 91 条校验规则、7 份契约（110 条款）、7 个 quickstart 场景、feature-ref 的 30 FR / 8 SC 追溯与完整交付面。设计细化 12 项（DR1–DR12，均不新增 FR/SC、无 070b 延期项），关键为按尝试分离的证据文件名、可机械判定的收益规则、哨兵渲染规则、implement-off 与 067 part 纪律的和解。确定性预检 `pre-analyze-check.py --stage plan` 通过（0 error / 66 条 missing-path advisory，全部为 planned 新交付物）；`overlap-check.py` 返回 21 条关系（15 same-path + 6 nested-path），对 11 个已合入基线的先序特性逐组裁决，无 live writer、无归属转移，记录于 `notes/overlap-adjudication-plan.md`；镜像基线 clean（28 files）；定向既有驱动测试 65 passed。任务预算 35 步（上限 40）。
- 2026-10-25 **implement / review / closure**：`/speckit.implement` 完成 T001–T039（39/39 `[x]`，0 deferred）；analyze 第二轮 **READY**（0 CRITICAL / 0 HIGH）；`/speckit.review` 报告 P0=0——P1 F1/F2 已解决、P2 F3 已回填，F4/F5 记为框架后续项；review 后 closure 全量套件 18 failed / 5674 passed / 1 skipped，`comm -13` 对 19-failure 基线 = 0 新增；用户于 2026-10-25 豁免 SC-001/SC-002（`notes/waiver-070.md`，机制/功能门已绿、可比基准延后），两项仍为 `not_evaluated` 且不声称达成，SC-006 仍为 `not_evaluated`；测试预算审计 `status=ok`；已合入 master `ca8040f5`（ff；未 push；worktree 保留）。状态 Planned → **Implemented**。

## Key Changes

1. **工作包模型（Work Package）**：定义有界、可独立验证的包单元，字段覆盖 id、阶段、目标、输入、输出、写属/只读路径、依赖、并行安全、预算、验收与证据；implement 的包是既有 067 part brief 的扩展，不引入第二种 brief 格式。
2. **确定性拆解门**：DAG 无环、阶段必需输出全覆盖且无孤儿、并发写属不相交且落在行 Ownership Manifest 内、包大小有界、模式与图兼容；任一项失败即阻断派发，只能拆分、串行化或单包回退。
3. **阶段团队 preset + 薄适配器**：复用 create-team 的 Role × Stage × Type 席位与 parallel/serial/iteration/continuous 模式词汇，新增 schema 兼容的席位 preset 与驱动侧薄适配器；不持久化每阶段 team.md，不修改 create-team/run-team。
4. **按图派发与失败隔离**：依赖满足才派发；只读包可在声明的槽位上限内并行；写包串行；单包失败/预算耗尽不影响无关包；每包至多一次重试且必须改变范围、预算或拓扑；第二次失败升级到既有 U5 阶段重试。
5. **独立验证与确定性集成**：每包由非执行子代理验证并留证据指针；驱动检测缺失/矛盾输出后按 DAG 顺序集成；冲突即停止，不得把部分集成提交成完整阶段产物；阶段哨兵与 U4 仍是最终权威。
6. **可观测与度量**：状态脊记录包台账（派发顺序、起止、尝试、预算、裁决、证据、输出路径），阶段报告给出关键路径、墙钟、并行效率、返工率；验收按相对基线与零门回归，未测指标记 `not_evaluated`。

## Implementation Notes

- 首片阶段范围：`plan` / `implement` / `review` 在门通过时默认拆解；`analyze` / `clarify` 仅在显式启用时使用只读调查包；`requirements` / `tasks` / `checklist` 保持单子代理。
- 并行写包在本特性首片明确排除；只读包并行必须声明端口/临时目录/缓存隔离或只读共享资源，槽位数不得超过该行剩余并发额度（064 的并发上限为唯一 owner）。
- 重试语义：每包至多一次自动重试，重试必须改变范围（更小的包）、预算（附派发级证据）或派发拓扑；相同预算的原地重跑禁止。第二次失败先判阶段门失败，再进入既有 U5（默认两次阶段重试）。
- 团队复用裁定：采用 schema 兼容的 stage-team preset + 驱动侧薄适配器，而不是每阶段持久化 `.specify/teams/<slug>/team.md`；后者需要 goal 建立与绑定、每次运行报告与 summary 刷新，生命周期远超一个阶段。
- 度量定义：阶段墙钟 = 首个包派发到阶段 U4 完成；关键路径 = 时长加权的最长 DAG 路径；并行效率 = 各包时长之和 ÷（墙钟 × 最大并发包数）；返工率 = 阶段派发尝试数 ÷ 规范阶段数；人工干预 = 每次运行的 continue/retry/status 类用户消息数。
- 交付面：sdd-loop-driver 技能源（SKILL、references、templates、scripts）、其 docs 页、以及本特性规格与证据；不新增运行时服务、守护进程、外部依赖、模型 API，或第二套注册表/账本。
- 证据来源缺口：简报命名的原始证据文件（macOS 家目录 digest、`/private/tmp` 状态脊、桌面/CLI 会话转录）在本执行环境不可达；基线按简报的 2026-10-24 dated record 采用，未重新测量，已在规格 A9 与 `## Measured Baseline` 披露，后续复测必须替换该记录而不是混用来源。
- 绑定与脚手架偏离：本 Feature 在 requirements 阶段先行绑定（默认协议为 clarify 时绑定）；分支 `070-subagent-task-teams` 已存在，故跳过脚手架脚本的 `git checkout -b`，规格目录以同一模板手工落盘；两项均记录在规格 Clarifications。
- Plan 设计裁定（2026-10-24）：WP 记录 = 067 part brief 的扩展（一个 brief、一个 dispatch log）；plan/ledger 仍是既有 line state spine 的围栏，无第二账本；调度器是驱动提示词逻辑（宪法 IX），`wp-gate.py` 只做确定性校验并输出层/序，不派发；派发复用本地原生 subagent 与远端 detached `stage-runner.sh`，无新派发机制；每包一个 fresh-context 验证者，verdict 缺失即 fail；每 decomposed stage attempt 一个 integrator、一次 closing commit、阶段 U4 不变；包哨兵永不提升为阶段哨兵；重试计数从 ledger 派生，attempt 2 必须有 scope/budget/topology delta，attempt 3 升级 U5；所有metric 缺失即 `not_evaluated`；opt-out 优先级为 feature-off（硬）> stage-attempt > stage map > defaults。
- Plan 细化与边界：证据文件名按 attempt 分离（`-a<N>w<M>`），避免 U5 重试覆盖旧证据；`single-package` 仍写一个合成包与 gate verdict（SC-005）；implement 在 070 off 时保留 067 part 纪律（FR-025 优先，DR12）；decomposed stage 不执行单体阶段命令，但 package acceptance + required-output inventory + integrator assembly 必须覆盖其 artifact contract，否则回退 single-package；overlap 的字面 `clear` 对已交付 skill 的增量修改不可得，按 21 条关系逐组裁决并记录（非忽略）。
- 交付面（plan 确认）：`skills/external/sdd-loop-driver/{SKILL.md,references/decomposition-model.md,templates/stage-team-preset.md,scripts/wp-gate.py,scripts/wp-report.py}`、`docs/reference/skills/sdd-loop-driver.md`、两个脚本的单元/契约/集成/非回归/变异测试与 `tests/contract/test_sdd_loop_driver_skill.py` 的 pin 更新；镜像由 `sync-mirrors.py` 生成。无新命令、agent role、服务、依赖、注册表、所有权模型、集成队列、second ledger、team 目录。

## Future Evolution Suggestions

- 在 Feature 064 的 worktree/ownership 语义显式扩展之后，评估文件写属不相交的并行写包（plan 设计件、独立实现分支）。
- 将迭代模式用于 review 后修复闭环的进一步收敛（当前仅作为有界修复包的候选模式）。
- 在积累可比运行后，细化不同阶段规模档位的并行槽位与包大小默认值。
- 跨线（多特性）调度仍由 Feature 064 的线路层拥有；若未来需要，另立特性而不是扩大本特性。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/070-subagent-task-teams.md
- Specification: .specify/specs/070-subagent-task-teams/requirements.md
- Quality Checklist: .specify/specs/070-subagent-task-teams/checklists/requirements.md
- Clarify Decisions: .specify/specs/070-subagent-task-teams/notes/clarify-decisions.md
- Evidence: .specify/specs/070-subagent-task-teams/test-evidence/requirements.jsonl
- Driver source (delivery surface): skills/external/sdd-loop-driver/
- Referenced owners: .specify/shared/definitions/agent-definitions.md, .specify/shared/definitions/subagent-definitions.md, skills/internal/create-team/, skills/internal/run-team/, skills/internal/create-agent/, skills/internal/run-agent/

## Related Specifications/Requirements

- Specification: .specify/specs/070-subagent-task-teams/requirements.md
- Quality Checklist: .specify/specs/070-subagent-task-teams/checklists/requirements.md
- Clarify Decisions: .specify/specs/070-subagent-task-teams/notes/clarify-decisions.md
- Plan: .specify/specs/070-subagent-task-teams/plan.md
- Research: .specify/specs/070-subagent-task-teams/research.md
- Data Model: .specify/specs/070-subagent-task-teams/data-model.md
- Contracts: .specify/specs/070-subagent-task-teams/contracts/
- Quickstart: .specify/specs/070-subagent-task-teams/quickstart.md
- Feature Reference: .specify/specs/070-subagent-task-teams/feature-ref.md
- Overlap Adjudication: .specify/specs/070-subagent-task-teams/notes/overlap-adjudication-plan.md
- Evidence: .specify/specs/070-subagent-task-teams/test-evidence/requirements.jsonl
- Plan evidence: .specify/specs/070-subagent-task-teams/test-evidence/{pre-analyze-plan.json,overlap-plan.json,mirror-baseline-plan.txt,targeted-baseline-plan.txt,plan-artifact-counts.txt}
- Reference-only predecessors: 058 (loop driver), 060 (subagent dispatch decomposition), 063 (loop efficiency), 064 (subagent concurrency), 067 (loop efficiency hardening), 068 (exec-quant feedback channel).

## Status Tracking

- **Draft**: requirement 070 created and bound, deterministic validator exit 0, registry row and this detail file landed (2026-10-24); clarify completed nine decisions (2026-10-24).
- **Planned**: achieved 2026-10-24 via `/speckit.plan` — plan.md, research.md, data-model.md, contracts/ (7 files), quickstart.md, feature-ref.md, and the overlap adjudication landed; Constitution Check 16/16 Pass with no unjustified Fail row.
- **Implemented**: achieved 2026-10-25 — 39/39 tasks closed and verification status rows complete; SC-001/SC-002 were explicitly waived and SC-006 remains not_evaluated.
- **Ready for Review**: pending `/speckit.review` — requires all deferred items resolved or waived and review evidence produced.
- **Completed**: human final acceptance.

### Canonical Status State Machine (single source of truth)

This is the authoritative transition table cited by `/speckit.feature`, `/speckit.plan`, `/speckit.tasks`, and `/speckit.implement`. Those commands MUST NOT paraphrase the rules — they MUST point at this section.

| From | To | Owner Command | Trigger / Definition of Done |
|------|------|----------------|------------------------------|
| (n/a) | Draft | `/speckit.feature` | Feature row first added to `.specify/memory/features.md`. |
| Draft | Planned | `/speckit.plan` | `plan.md`, `data-model.md`, `contracts/`, and `quickstart.md` exist for the requirement bound to this feature; Constitution Check has no unjustified Fail rows. |
| Planned | Implemented | `/speckit.implement` | `tasks.md` has zero `[ ]` rows (all tasks are `[X]` closed or `[~]` deferred) AND `verification.md` records a `SC-NNN_status=` row for every Success Criterion in `requirements.md`, drawn from the status vocabulary owned by `.specify/templates/verification-log-template.md` (MUST NOT be narrowed to a subset of it — an honest `partial` is a legal status, not a DoD failure). |
| Implemented | Ready for Review | `/speckit.review` (or human) | All deferred (`[~]`) tasks are resolved or explicitly waived, and review evidence has been produced. |
| Ready for Review | Completed | Human / governance | Final acceptance. |

**Critical contract**: `/speckit.plan` MUST land status `Planned` (not `Implemented`). `/speckit.implement` MUST advance `Planned → Implemented` only when the DoD above is satisfied; if any task is `[~]` deferred, append a ` (deferred: T<comma-list>)` suffix to the `Last Updated` cell in `features.md` so the deferral is visible at the index level.

**Extension slice rule**: when a later requirement plans an extension of a Feature whose status is already `Implemented`, the status is NOT regressed (`Implemented → Planned` is not a legal transition). Instead: keep the status, record the extension's planning in the Feature detail (Latest Review / Key Changes) and in the `features.md` Last Updated cell, and let the extension's own `/speckit.implement` run re-assert `Implemented` with updated evidence when it closes.
