# Specification Quality Checklist: Path-Time Positioning（文件路径的时空定位）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-22
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外) — 本线声明为 `execution`（`**Flow Class**: execution` / `**Flow Type**: -`），FR/SC 只在机器可观测验收面点名既有载体（owner 文档路径、声明事实路径、引擎路径、封闭结果类别、退出码 0/1/2、既有 owner 指针），不规定 CLI 旗标细节、内部数据结构或脚本模块布局（归 plan，Q-01）
- [x] Focused on user value and business needs — 核心价值：把「文件路径的时空定位」从分散的空间-only/时间-only 引用收敛为统一、可判定、可复算的机制（定义、文法、只读确定性解析/校验、采用义务、兼容范围），使框架与下游项目能明确指向某一 Git 版本下的文件或内容
- [x] Written for non-technical stakeholders — 按全局基准读者写作；关键术语（时空定位、空间组件、时间组件、内容锚点、内容标识、活路径引用、时间冻结引用、封闭结果类别）在首次出现处给出解释或 owner 指针
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、相邻概念边界表、采用分类判据与面类映射表（clarify 新增）、显式排除项、Key Entities、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources、Shared Strings、Open Questions、Architecture、Clarifications（Session 2026-12-22 追加 9 条裁决）

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-17 裁决，`## Open Questions`（Q-03/Q-04 已由 clarify 2026-12-22 裁定为 `resolved`；Q-01/Q-02 保持 `deferred` 并具名 owner `/speckit.plan` 与 timing plan）；`## Clarifications` Session 2026-12-22 追加 9 条裁决，无阻塞项
- [x] Requirements are testable and unambiguous — FR-001…FR-023 每条带 MUST 判据并指向承载 SC；SC-001…SC-010 均可判定；clarify 2026-12-22 已钉死规范形态分段与封闭转义闭集 `%25`/`%23`（首冒号切分、路径 `:` 字面）、`parse(format(x)) == x` 边界与 `format` 拒绝语义、三类锚点判据（line LF 行计数、heading 与 `path#Heading`/pin-audit 同源、symbol ASCII 标识符整词）、空锚点值 vs 非法值错误分区、二进制/NUL/非 UTF-8 判定、时间与工作区观察四值及显式仓库上下文、采用分类判据与面类映射表、引擎动作/结果类别/退出码优先级 `2>1>0`/批量输入序与空输入退出 2、既有 owner 与指针文法兼容边界
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-010 按五要件书写：基线参照物 = feature base 提交 `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；比较单元 = 仓库根相对路径变更集逐路径归类；允许差异集（单一公式）= plan Expected Artifact Set 具名成员（已提交快照 `eas-snapshot-<sha>.txt` 固定）∪ 规格子树证据类 ∪ 阶段 wrap-up 记录类 ∪ declared existing-guard updates；允许集之外变更路径数为 0 + 允许集内不变量（无新命令/技能、无第二机制、镜像不手改、无 push、脏文件不提交/不还原）；含推翻/失败条件与可复算命令
- [x] Success criteria are measurable — SC-001…SC-010 每条给出可判定结果与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）；clarify 同步收紧 SC-002…SC-005 的转义/锚点/退出码/工作区观察/采用分类判据而保持 ID、顺序与 `Path` 标记不变
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 为可测结果（章节/表格定位、夹具断言、退出码、结果类别、镜像 `--check`、变更集归类），技术载体只在验收面出现
- [x] All acceptance scenarios are defined — 6 个用户故事共 27 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 26 条边界情形（特殊字符与转义闭集、路径越界/规范化、缩写歧义/对象格式长度不符、tag 剥离、区间/相对表达式拒绝、可变 ref 冻结拒绝、脏工作区四值观察、浅克隆缺对象、非 Git 与祖先/自定位陷阱、重命名不跟随、非普通文件目标、大小写/Unicode、三类锚点不可解析/空值 vs 非法值分区、二进制/NUL/非 UTF-8、多/未知锚点、内容标识、既有 `path#Heading`/journal/指针前缀、多提交记录、无上下文冻结、format 拒绝非规范输入、空/重复 check、镜像双身份）
- [x] Scope is clearly bounded — 显式排除项 9 条 + FR-018 + FR-023 + SC-007 + SC-010
- [x] Dependencies and assumptions identified — A-01…A-17（clarify 同步 A-03 绑定复扫、A-05 转义/分段/往返、A-06 时间/对象格式、A-07 锚点判据、A-08 内容标识、A-09 引擎动作/退出码、A-10 工作区观察/仓库上下文、A-11 采用判据、A-16 glossary 落点、A-17 clarify 边界）；RS-001…RS-008；EP-001…EP-006；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-03/Q-04 `resolved`（2026-12-22 clarify）；Q-01/Q-02 `deferred`（owner `/speckit.plan`；仅余 CLI/JSON/文案/事实键名 与 Fact Impact Sweep 精确接线集合）
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 每段标注 FR 编号或显式约束，不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有 MUST 判据并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 概念与边界（US1）、文法与转义（US2）、引擎与如实失败（US3）、时间与仓库状态（US4）、采用义务与活/冻结（US5）、复用-first/接线/守卫/闭合（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-010 与 FR 的承载关系逐条注明
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；clarify 固定了需求级语义边界（封闭转义、锚点判据、工作区观察、采用分类判据、动作/结果/退出码与批量语义），CLI 旗标、输出 JSON schema 键名、错误消息文案与声明事实精确键名仍明确归 plan（Q-01），且未在 FR/SC 中引入实现细节

## Notes

- Deterministic checker run（clarify 2026-12-22 复跑，verbatim 记录于 `../test-evidence/clarify-gates.txt`）：`status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 462 lines, 33 definition rows, 6 shared strings`；`0 error(s), 0 warning(s)`，rc 0（requirements 阶段读数为 431 行 / 33 definition rows / 6 shared strings，见 `../test-evidence/requirements-validator.txt`）。
- Flow-class lookup（clarify 复跑，`../test-evidence/clarify-gates.txt`）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0；写前读数见 `../test-evidence/flow-class-lookup-before.txt`（模板占位行 `declaration-malformed`，rc 1）。
- Pre-analyze gate（clarify 复跑，`../test-evidence/clarify-gates.txt`）：`decision=pass`，`errors=0`，`advisories=5`（均为 plan/implement 尚未落盘的 `missing-path` 提示：`shared/definitions/path-time-positioning-definitions.md` 与 `shared/declarations/facts/path-time-positioning.yaml`，覆盖 requirements.md 与 checklists/requirements.md），`fr: 23, sc: 10`；overlap-check `decision=clear checked=1 overlaps=0`（rc 0）。
- 本阶段（clarify）为文档型阶段：测试预算 `status=not-run-docs-only`（E3 行见 `../test-evidence/clarify.jsonl`，stage_base=`b598bbfe57bec6629b0bcb38420e874657713e1d`）；requirements 阶段 E3 行见 `../test-evidence/requirements.jsonl`（stage_base=`a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt` 与 `../test-evidence/clarify-gates.txt`（`**Input**` 未改动：114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`，brief §1.1 逐字相等）；实测读数见 `../test-evidence/measurements-2026-12-22.txt`；候选绑定扫描见 `../test-evidence/candidate-binding.txt`；clarify 复扫见 `../test-evidence/clarify-binding-rescan.txt`（Q-03 保留独立 Feature 135）；覆盖扫描见 `../test-evidence/clarify-taxonomy-scan.txt`。
- 固定身份与已知摩擦：`create-new-requirements.sh` 未运行（branch/spec 已预建，手工 scaffold 就地填写）；Feature 135 以 Draft 注册（Total Features 127 → 128）；clarify 2026-12-22 已按 reuse-first 门复扫并裁定保留独立 Feature 135（`Draft` 不迁移；A-03 / Q-03 resolved）；词汇表按 Q-04 resolved 留 implement 收尾经既有 glossary 协议提案（`origin=auto`/`status=proposed`），本阶段不写入 `.specify/glossary.md`。
