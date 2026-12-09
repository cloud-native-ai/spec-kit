# Specification Quality Checklist: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-09
**Feature**: `.specify/specs/122-super-sub-channel/requirements.md`

**Checker run (source of every count below)**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/122-super-sub-channel/requirements.md` → `status: ok`, 0 error(s), 0 warning(s), `scanned: 417 lines, 48 definition rows, 0 shared strings`（417 = 当前 `wc -l` 416 + 1，校验器口径）; transcript at `test-evidence/requirements-repair4-gates.txt`. This checklist was re-stamped **after** the analyze 第 3 轮回环修复（run `r20261209T035636Z-122a` stage_attempt 3，2026-12-09）：本轮对 `requirements.md` 的修复已落盘，因此下列计数按修复后的重跑读数更新；此前记录的 `scanned: 408 lines`、`scanned: 386 lines` 与「FR-012 / FR-022 / FR-024 / FR-025 / FR-029 无验收出口」读数均已失效并被本行取代。

## Content Quality

- [x] No implementation details (languages, frameworks, APIs) — 需求只规定 WHAT / WHY；协议选型、探测手段与引擎形态均显式留给 plan 阶段（FR-030、A-01、A-02）
- [x] Focused on user value and business needs — 五条用户故事均以维护者/父方视角描述可获得答案与可判定行为
- [x] Written for non-technical stakeholders — 读者基准按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定；术语在首次出现处给出中英对照
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 活跃标记计数 0（checker `marker-count` pass）；开放点以 8 条 Assumptions 与 Clarifications Session 2026-12-09 的自裁决记录承载
- [x] Requirements are testable and unambiguous — 35 条 FR 均为 MUST 句式并给出可判定对象（owner 唯一性、字段非空、零副作用、零改动、计数为零）
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set — 「零改动」「零新增」「计数为零」类声明均给出判据与证据指针（SC-006 / SC-007 / SC-008 / SC-009），baseline referent 为 `BASELINE`（本规格首次落盘提交的第一父提交；判据一律 `BASELINE..HEAD`，与 `requirements.md` § Success Criteria 的度量口径同源）
- [x] Success criteria are measurable — 13 条 SC 各带判据与证据指针
- [x] Success criteria are technology-agnostic (no implementation details) — SC 以读数、计数、diff 与记录字段判据表述，不指定协议、引擎或语言
- [x] All acceptance scenarios are defined — 5 个故事共 24 条 Given/When/Then 场景（US1 3 / US2 5 / US3 4 / US4 4 / US5 8；US4 AS2–AS4 为「本线不执行」的条件义务）
- [x] Edge cases are identified — 13 条边界（探测缺失 / 超时或不可解析 / 探测后协议面不可用 / 载体形态不可采纳 / 运行中途失效 / 双侧记录不一致 / 重试 / runner 不支持该形态 / legacy 记录 / 并发写者 / 协议形态替换完成判定路径 / 随派发起止进程或套接字 / 既有能力声明与探测不一致）
- [x] Scope is clearly bounded — `### 显式排除项（Out of Scope）` 列出 8 类不做项；`## 边界：与既有特性的关系` 逐项写明 023 / 060 / 061 / 095 / 104 的继承、不改与不重复拥有
- [x] Dependencies and assumptions identified — 8 条 Assumptions（A-01…A-08）+ 现状锚点（实测事实）+ 7 条调研问题

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 归属一个分组（五个用户故事分组 + analyze 上游修复新增的「通道判定与记录的补充承载」分组），并均有验收出口（35 / 35）：其中 27 条被 SC-001…SC-013 的 `承载：` 引用（机械去重复算），其余 8 条（FR-010 / FR-012 / FR-018 / FR-019 / FR-022 / FR-024 / FR-025 / FR-029）由用户故事验收场景承载（US2 验收场景 3 / 5、US5 验收场景 4 / 5–8）
- [x] User scenarios cover primary flows — 通道定义与选择（US1）、派发前探测（US2）、协议优先与回退（US3）、语义同一与载体证据（US4）、既有纪律与迁移兼容（US5）
- [x] Feature meets measurable outcomes defined in Success Criteria — 7 条 `final` 路径（SC-001…SC-007）覆盖主旅程，6 条 `supporting`（SC-008…SC-013）覆盖纪律与兼容面
- [x] No implementation details leak into specification — 协议名 A2A / ACP 只作为候选与调研对象出现，未指定采用哪一种

## Notes

- `Related Feature` 已按派发简报绑定 `122`，但该绑定**不是** reuse-first 门的结论；`/speckit.clarify` MUST 重新扫描候选（至少 095、019）并裁定保留或改绑（A-06）。
- 本阶段为文档型阶段：TEST BUDGET 记 `not-run-docs-only`（`test-evidence/requirements.jsonl`）。
- Items marked incomplete require spec updates before `/speckit.clarify` or `/speckit.plan` — 无未完成项。
