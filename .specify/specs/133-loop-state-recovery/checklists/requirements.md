# Specification Quality Checklist: Loop-State Recovery（循环状态恢复 — 补齐 Feature 065 的 065b/065c 剩余切片）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-18
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外) — 本线声明为 `execution`（`**Flow Class**: execution` / `**Flow Type**: -`），FR/SC 只在机器可观测验收面点名载体（`loop-state.py`、状态脊机读段 fence、`check-spine`、`recover`、`violations[]`、`result` 封闭集、退出码），不规定内部数据结构或模块布局（归 plan）
- [x] Focused on user value and business needs — 核心价值：补齐 065b（两类剩余中断形态 + 确定性 `check-spine` 校验器）与 065c（默认 dry-run、`--apply` 才落盘的安全恢复程序），驱动者不必人工逐一排查 pid/status/log/heartbeat/状态脊
- [x] Written for non-technical stakeholders — 按全局基准读者写作；关键术语在首次出现处用中文解释并给 owner 指针（中断形态、状态脊机读段、salvage、隔离而非删除、上送件、同线锁）
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources、Shared Strings、Open Questions、Architecture

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-16 裁决，唯一非阻塞开放问题在 Open Questions 记 `deferred`（Q-01，Feature 绑定由 clarify 裁定）
- [x] Requirements are testable and unambiguous — FR-001…FR-020 每条带「可复算判据」并指向承载 SC；SC-001…SC-010 均可判定
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = `plan.md` 声明的产物类（框架源脚本、owner 文档/引用、测试模块、规格产物/证据类）；允许差异集 = plan 声明的 Expected Artifact Set 具名成员 ∪ 本特性规格子树证据类；允许集之外逐字节一致 + 允许集之内结构不变量；无未定义聚合词
- [x] Success criteria are measurable — SC-001…SC-010 每条给出可判定判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 均为可测结果（退出码、文件系统计数、提交路径集合、违规清单、节点断言），技术载体仅用于验收面
- [x] All acceptance scenarios are defined — 6 个用户故事共 24 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 23 条边界情形（心跳停跳与 timeout、生命周期违规排除条件、多形态并存、legacy 脊分工、`--out` 边界、状态脊字段严格性、salvage 一致性/门边界、resume 脏树/冲突/无变更、implement 特例、retry 隔离、stop 不杀进程、watch 刷新、verify/none、锁竞争/陈旧锁、两线并发、恢复写脊、无真实 run 身份、缺失证据、快照回归、CLI 选项契约）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-020 + FR-016 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-16；RS-001…RS-007；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01 记 `deferred`（owner: `/speckit.clarify`，timing: clarify 阶段）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 每段均标注 FR 编号或显式约束（A-16、A-05），不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 两类形态（US1）、`check-spine`（US2）、`recover` 动作（US3）、锁与幂等（US4）、文档与镜像（US5）、兼容与范围闭合（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；具体违规码拼写、辅助函数命名、模块布局等留给 plan（A-06）

## Notes

- Deterministic checker run（verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 395 lines, 30 definition rows, 8 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Flow-class lookup（`../test-evidence/flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0；写声明前读数为 `declaration-malformed` rc 1（模板占位，见 `../test-evidence/flow-class-lookup-before.txt`）；派发四元组为 `execution / default / owner-unavailable` 降级形态，按 U4 约定记录降级观测并保持执行类门禁集。
- Pre-analyze gate（`../test-evidence/pre-analyze.txt`）：`decision=pass`，`errors=0` / `advisories=0`（`fr: 20, sc: 10`）。
- 测试预算：本阶段为文档型阶段（无代码/测试路径变更），E3 行 `status=not-run-docs-only`（`../test-evidence/requirements.jsonl`，stage_base=`3ee961a171565325fbab611b25f612746aa9c0ed`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（brief §1.1 两条原文均逐字符命中 `**Input**` 载荷）；现状读数与实测锚点见 `../test-evidence/measurements-2026-12-18.txt`。
- 候选绑定（不预设结论）：Feature 065（`Planned`）为候选绑定对象；requirements 阶段按 `create-requirements` 技能规则只登记候选事实与引用（`../test-evidence/candidate-binding.txt`），不创建/修改 `.specify/features.md` 行或 133 详情文件；裁定归 `/speckit.clarify`（Q-01、A-03）。
- 范围与语义来源：065 requirements B/C 区与 LS/RC/SP/SN/NR 契约直接消费；ai-harness 089/090 与 `ah-sdd-loop-driver/scripts/loop-state.py` 为只读移植证据；不引入第二套状态感知/恢复机制。
