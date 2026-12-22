# Specification Quality Checklist: SDD Loop Efficiency（SDD 循环效率）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-22
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外) — 本线声明为 `execution`（`**Flow Class**: execution` / `**Flow Type**: -`）；FR/SC 只在机器可观测验收面点名既有 owner 路径、脚本命令与契约（`stage-prompts.md` / `state-awareness.md` / `decomposition-model.md` / `efficiency-model.md` / `wp-gate.py` / `run-tests.sh`），具体契约编号、实现结构与脚本细节留给 plan（Q-01、Q-02）
- [x] Focused on user value and business needs — 核心价值：降低 SDD 驱动与子代理工具往返开销、消除驱动会话上下文过载与监听阻塞、让互不重叠写包按 worktree 隔离并行并收敛纯证据/文档小包的 verifier 成本、降低定向守卫测试进程启动开销
- [x] Written for non-technical stakeholders — 关键术语（工具批处理与阅读最小化、上下文预算与 `reentry-required` 交接、写包并行准入、`write_isolation=worktree`、纯证据/文档小包合并、定向测试调用约定）首次出现处给出中文解释或 owner 指针
- [x] All mandatory sections completed — Related Feature / User Scenarios & Testing / Requirements / Success Criteria 齐备；另有 Overview、现状锚点、既有约束、Edge Cases、Key Entities、显式排除项、Assumptions、Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Measurement Sources、Shared Strings、Open Questions、Architecture、Clarifications 骨架

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain — 校验器 `marker-count` pass (0)；开放点按 A-01…A-13 给出缺省裁决；非阻塞疑问记入 `## Open Questions`（Q-01/Q-02 均 `deferred` 归 `/speckit.plan`）
- [x] Requirements are testable and unambiguous — FR-001…FR-023 每条带 MUST 规范判据并标明承载 SC；SC-001…SC-008 均可判定；关键跨制品字面量（`write_isolation=worktree`、`shared-tree`、`reentry-required`、`--workers 4`、`--serial`、`run-tests.sh --full --names-out`、`SPECKIT_PYTHON`）以 Shared Strings 单一声明
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`) — SC-008 按五要件书写：基线参照物 = feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；比较单元 = 仓库根相对路径变更集（`git diff --name-only` ∪ `git ls-files --others --exclude-standard`）；允许差异集来源 = plan EAS 具名成员 ∪ 规格子树证据类 ∪ 阶段 wrap-up 记录类 ∪ plan Fact Impact Sweep 声明的既有守卫更新集；允许集之外变更路径数 MUST 为 0 + 允许集内结构不变量（无新增技能/命令/第二机制/引擎 schema 变更/镜像手改/135 改动/脏文件提交/推送）；其余 SC 均为具体可测量命题而非未定义聚合词
- [x] Success criteria are measurable — SC-001…SC-008 每条给出可判定结果与证据指针（`### Measurement Sources & Collection Methods` 逐条对应）
- [x] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外)) — 每条 SC 均为可测结果（条款守卫红绿、check-spine 读数、调度/门禁夹具、verifier 派发计数与 E6 verdict、runner 契约测试、镜像 `--check`、变更集归类），技术载体只在验收面出现
- [x] All acceptance scenarios are defined — 6 个用户故事共 20 条 Given/When/Then 场景，逐条承载 SC 链接
- [x] Edge cases are identified — 22 条边界情形（写域相交、依赖未满足、无进程承载、reserve 不足、单单元、worktree 不可用、合并越界、合并包校验失败、阈值时挂起 runner、无上下文计量、watcher 晚到/超时、driver 整读大文件、提示词缺条款/漂移、定向形态变化、畸形 worker 值、嵌套/环境差异、全量槽位命令、既有钉住冲突、镜像双身份、隔离边界、委托原文窗口）
- [x] Scope is clearly bounded — 显式排除项 6 条 + FR-022 + SC-007 + SC-008
- [x] Dependencies and assumptions identified — A-01…A-13（含四方向唯一 owner 裁决、80% 上下文阈值与既有重入复用、merger 粒度方案、仅调用约定层改测试开销、闭集不扩张、守卫与变异纪律、135 证据口径、测试预算）；RS-001…RS-007；EP-001…EP-008；Inherited Blockers 指向 plan 侧
- [x] Open Questions carries no blocking item and every entry has a disposition — Q-01（wp-gate 新/调整 WG 条款编号、finding 码与合并判据精确表达）`deferred` owner `/speckit.plan`；Q-02（调用面投影文本形态与 drift 守卫落点）`deferred` owner `/speckit.plan`
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats — Architecture 各段标注 FR/SC 或显式约束（FR-002…FR-011、FR-015、FR-019、FR-020、FR-022），不定义新 FR/SC

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria — 每条 FR 在本文件内有 MUST 判据并被至少一个 Acceptance Scenario 或 SC 承载
- [x] User scenarios cover primary flows — 方向 1（US1）、方向 2（US2）、方向 3 并行准入（US3）、方向 3 verifier/合并（US4）、方向 4（US5）、横切单一 owner/复用/闭合（US6）
- [x] Feature meets measurable outcomes defined in Success Criteria — SC-001…SC-008 与 FR 的承载关系逐条注明；final-path = SC-001…SC-005，supporting = SC-006…SC-008
- [x] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外)) — 本线为 `execution` 类；契约编号、新 WG 检查与忠实投影实现细节留给 plan（Q-01、Q-02）

## Notes

- Deterministic checker run：`python3 .specify/scripts/python/validate-requirements.py .specify/specs/136-sdd-loop-efficiency/requirements.md` → `status: ok`；`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全部 pass；`scanned: 349 lines, 31 definition rows, 7 shared strings`；`0 error(s), 0 warning(s)`，rc 0（verbatim 记录见 `../test-evidence/requirements-validator.txt`）。
- Pre-analyze gate：`python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --stage requirements --repo .` → `decision=pass`，`errors=0` / `advisories=0`，`fr: 23, sc: 8`（verbatim 记录见 `../test-evidence/pre-analyze.txt`）。
- Flow-class lookup（写声明后）：`python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:136-sdd-loop-efficiency" --format json` → `flow_class=execution`、`flow_type=-`、`source=declaration`、`error=null`，rc 0（见 `../test-evidence/flow-class-lookup.txt`；写声明前 `declaration-malformed` rc 1 见 `../test-evidence/flow-class-lookup-before.txt`）。
- 委托原文逐字校验见 `../test-evidence/verbatim-check.txt`（`**Input**` 窗口 283 字符 / 453 字节 / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`）。
- 现状读数与只读复核见 `../test-evidence/measurements-2026-12-22.txt`；候选绑定扫描见 `../test-evidence/candidate-binding.txt`。
- 测试预算：本阶段为文档型阶段（无代码/测试路径变更），E3 行 `status=not-run-docs-only`（`../test-evidence/requirements.jsonl`，stage_base=`a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`）。
- 固定身份与已知摩擦：`create-new-requirements.sh` 未运行（branch 已预建、spec 目录手工 scaffold）；本线以 `136-sdd-loop-efficiency` 就地填写；`docs/`、`shared/`、`skills/`、`scripts/`、`tests/` 在 requirements 阶段只读调研。
