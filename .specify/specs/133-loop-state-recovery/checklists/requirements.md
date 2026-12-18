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

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-16 裁决，原 Q-01（Feature 绑定）已由 2026-12-18 clarify 裁定为绑定 Feature 065（`Planned`），`## Clarifications` Session 2026-12-18 追加 5 条裁决
- [x] Requirements are testable and unambiguous — FR-001…FR-020 每条带「可复算判据」并指向承载 SC；SC-001…SC-010 均可判定；clarify 已补齐 check-spine 信封/违规码词表、动作阶梯插入点、recover 旗标语义、隔离/上送件命名、锁与恢复记录取值域
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = 仓库根相对路径变更集（`git diff --name-only <base>..HEAD` ∪ `git ls-files --others --exclude-standard`）逐路径归类；允许差异集 = `plan.md` § Expected Artifact Set 具名成员 ∪ 本规格子树证据类（`test-evidence/`、`notes/`、`checklists/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt`、`requirements.md`）；允许集之外变更路径数为 0 + 允许集之内结构不变量；无未定义聚合词；含推翻/失败条件与可复算命令
- [x] Success criteria are measurable — SC-001…SC-010 每条给出可判定判据与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 均为可测结果（退出码、文件系统计数、提交路径集合、违规清单、节点断言），技术载体仅用于验收面
- [x] All acceptance scenarios are defined — 6 个用户故事共 27 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 22 条边界情形（心跳停跳与 timeout、生命周期违规排除条件、多形态并存、legacy 脊分工、`--out` 边界、状态脊字段严格性、salvage 一致性/门边界、resume 脏树/冲突/无变更、implement 特例、retry 隔离、stop 不杀进程、watch 刷新、verify/none、锁竞争/陈旧锁、两线并发、恢复写脊、无真实 run 身份、缺失证据、快照回归、CLI 选项契约）
- [x] Scope is clearly bounded — 显式排除项 8 条 + FR-020 + FR-016 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-16（A-03/A-06/A-07/A-08/A-10/A-11/A-12 已记 clarify 裁定）；RS-001…RS-007；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01 已记 `resolved`（2026-12-18 clarify 绑定 Feature 065，见 § Related Feature）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 每段均标注 FR 编号或显式约束（A-16、A-05），不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有「可复算判据」并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 两类形态（US1）、`check-spine`（US2）、`recover` 动作（US3）、锁与幂等（US4）、文档与镜像（US5）、兼容与范围闭合（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；违规码拼写已由 clarify 裁定沿用 ah 089 词表；辅助函数命名、模块布局等留给 plan（A-06）

## Notes

- Deterministic checker run（requirements 阶段，verbatim 记录于 `../test-evidence/requirements-validator.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 395 lines, 30 definition rows, 8 shared strings`；`0 error(s), 0 warning(s)`，rc 0。
- Clarify 回写后的确定性门（2026-12-18，verbatim 见 `../test-evidence/clarify-gates.txt`）：`validate-requirements.py` `status: ok`，全 7 项 check pass，`scanned: 403 lines, 30 definition rows, 8 shared strings`，`0 error(s), 0 warning(s)` rc 0；`pre-analyze-check --stage requirements --repo .` `decision=pass`（`errors=0` / `advisories=0`，`fr: 20, sc: 10`）rc 0；`overlap-check.py --spec-dir ... --repo .` `decision=clear` / `overlaps=0` rc 0。
- Flow-class lookup（requirements：`../test-evidence/flow-class-lookup.txt`；clarify 复读 `../test-evidence/clarify-flow-class-lookup.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0；写声明前读数为 `declaration-malformed` rc 1（模板占位，见 `../test-evidence/flow-class-lookup-before.txt`）；requirements 派发四元组为 `execution / default / owner-unavailable` 降级形态，clarify 派发四元组为 `execution / declaration / -`。
- Pre-analyze gate（requirements：`../test-evidence/pre-analyze.txt`）：`decision=pass`，`errors=0` / `advisories=0`（`fr: 20, sc: 10`）。
- 测试预算：本阶段为文档型阶段（无代码/测试路径变更），E3 行 `status=not-run-docs-only`（requirements：`../test-evidence/requirements.jsonl`，stage_base=`3ee961a171565325fbab611b25f612746aa9c0ed`；clarify：`../test-evidence/clarify.jsonl`，stage_base=`eaffe93ac`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（brief §1.1 两条原文均逐字符命中 `**Input**` 载荷——`**Input**` 与 `**Input (follow-up, same commission, verbatim)**` 两条 `**Input**` 字段行的文本，定义见 FR-001；clarify 未改 `**Input**`）；现状读数与实测锚点见 `../test-evidence/measurements-2026-12-18.txt`。
- 绑定裁决（2026-12-18 clarify，Mode A 无人值守；见 `../test-evidence/clarify-facts.txt`）：绑定既有 Feature 065（`Planned`）作为剩余切片（065b/065c）演化规格，不新建 Feature 133 行/详情；绑定义务落 `.specify/features.md` 065 行 Last Updated 与 `.specify/features/065-loop-interruption-recovery.md`（Related Specifications + Latest Review）；Feature 状态保持 `Planned`。候选事实记录于 `../test-evidence/candidate-binding.txt`。
- Clarify 会话（2026-12-18，Mode A）：`## Clarifications` 追加 `### Session 2026-12-18` 5 条裁决（绑定 / check-spine 契约 / 两类中断形态与动作阶梯 / recover 旗标与零写 / resume-retry-stop-锁-钉值-文档边界）；同-author gate 不触发（requirements.md 由上一阶段独立子代理撰写，非本会话作者）；派生计数按实测刷新：FR 20 / SC 10 / STR 8 / 22 edge cases / 27 scenarios / 6 stories / 16 assumptions。
- 范围与语义来源：065 requirements B/C 区与 LS/RC/SP/SN/NR 契约直接消费；ai-harness 089/090 与 `ah-sdd-loop-driver/scripts/loop-state.py` 为只读移植证据；不引入第二套状态感知/恢复机制。
