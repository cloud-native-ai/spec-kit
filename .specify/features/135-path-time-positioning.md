# Feature Detail: Path-Time Positioning（文件路径的时空定位）

**Feature ID**: 135
**Name**: Path-Time Positioning（文件路径的时空定位）
**Description**: 在整个框架中引入文件路径的时空定位机制：文件路径提供空间定位，Git 版本标识提供时间定位，只有两者结合才能明确指向一个文件或内容。建立单一概念 owner（`shared/definitions/path-time-positioning-definitions.md`）定义术语、组成（空间组件 + 时间组件，可选内容锚点与独立内容标识）、活路径引用 vs 时间冻结引用边界、规范形态与可接受变体/转义/往返、时间与对象类型语义、只读确定性引擎（`parse`/`format`/`resolve`/`check`，封闭结果类别与退出码，离线零写盘、不联网、不 fetch、不改 Git 状态）对非 Git/浅克隆缺对象/脏工作区/重命名不跟随/路径安全的如实失败、框架各面 MUST/MAY/MUST NOT 采用义务与兼容/迁移范围；复用-first，不新增第二套机制/存储/注册表/运行时/调度器/依赖/命令/技能。
**Status**: Draft
**Created**: 2026-12-22
**Last Updated**: 2026-12-22（requirements 落盘：FR-001…FR-023 / SC-001…SC-010 / Shared Strings 6 条 / A-01…A-17 / RS-001…RS-008 / EP-001…EP-006；validator status ok 0 error / 0 warning；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass；E3 not-run-docs-only（stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b）；候选绑定扫描留 clarify 复扫）

**Readers**: spec-kit 维护者、框架代理与贡献者、下游项目读者——需要核对 Feature 135（Path-Time Positioning（文件路径的时空定位））的问题范围、需求契约、当前状态与交付面的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 135 的定义、规范形态、解析/校验语义、框架采用义务、阶段状态与证据，或追溯其 requirements 阶段裁决时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `135-path-time-positioning` (2026-12-22, per the dispatch brief's fixed identity 135 / slug `path-time-positioning`; `create-new-requirements.sh` intentionally not run).

Motivation: Spec Kit and its artifacts (`.specify/` runtime, docs, evidence, history, review records) live under Git, yet current positioning is split into spatial-only forms (repo-relative paths, `path:line`, `path#Heading` pinning locators, docs `Source:` pointers, skill reference paths) and temporal-only forms (commit SHAs, `base..head` ranges, `REVIEW_BASE`/`REVIEW_HEAD`, state spine `stage_base_commit`, journal `persistent:commit:<sha>`, seal `pinned_commit`). The commission asks the whole framework to introduce a path + Git-version composite positioning mechanism.

The feature lands one concept owner document (`shared/definitions/path-time-positioning-definitions.md` + runtime mirror), one minimal declaration fact (`shared/declarations/facts/path-time-positioning.yaml`), one read-only deterministic engine (`scripts/python/path-time-positioning.py` + mirror), and minimal pointer-level wiring into existing carriers and authoring/consumption surfaces; it introduces no second storage, registry, runtime, scheduler, dependency, command or skill, and does not rewrite existing records.

## Latest Review

Requirements 阶段（2026-12-22，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字承载派发简报 §1.1 的用户委托原文（114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`；Commission Fidelity XXV；FR-001、SC-010）；逐字符比对记录见 `test-evidence/verbatim-check.txt`。
- **概念与相邻边界（US1）**：定义时空定位 = 空间组件（仓库根相对路径 + 可选内容锚点）+ 时间组件（解析为唯一提交对象的 Git 版本标识），缺一不可；区分活路径引用与时间冻结引用；相邻概念边界表覆盖普通路径/链接、`path#Heading`、`path:line`、技能引用、证据指针、journal 指针、提交/区间引用、依赖版本 pin、seal `pinned_commit`、状态脊时间字段、Anchor/Goal、git 用法与内容标识（FR-002…FR-004、SC-001）。
- **规范形态与转义（US2）**：规范文本形态 `<完整提交对象ID>:<仓库根相对路径>[#<锚点>]`；可接受时间输入变体（完整/缩写提交、tag、branch、`HEAD`）解析归一化；锚点封闭集 `line` / `heading` / `symbol`（`path#Heading` 语义对齐）；路径含 `@`/`#`/`:`/空格/Unicode 有封闭转义与解码后校验；结构化等价形态与往返一致性；既有 `path#Heading` pin-audit 不变（FR-005、FR-006、SC-002）。
- **只读确定性引擎与如实失败（US3）**：动作封闭 `parse`/`format`/`resolve`/`check`；11 类封闭结果与退出码 0/1/2；离线、只读（零写盘、不联网、不 fetch、不改 Git 状态）、双跑输出一致；非 Git/浅克隆缺对象/路径不存在/非普通文件/锚点不可解析/内容不一致/路径越界等如实失败，不伪造成功（FR-007…FR-012、SC-003、SC-004）。
- **时间语义与仓库状态（US4）**：不可变完整提交 vs 可变 ref；annotated tag 剥离；对象类型限定为 commit 与常规文件 blob；区间/相对 revision 表达式拒绝；脏工作区以观察值披露、不等同提交内容；重命名不跟随；大小写/Unicode 精确匹配（FR-010…FR-012、SC-004）。
- **采用义务与兼容（US5）**：活路径引用保持空间-only 不被强制冻结；时间冻结引用须自包含规范定位符或同记录显式时间上下文（`REVIEW_BASE`/`REVIEW_HEAD`、`baseline_commit`、`stage_base_commit`、`pinned_commit` 等）；既有载体/指针文法不变，不回溯重写；作者/消费面指针式接线（FR-013…FR-017、FR-020、SC-005、SC-006）。
- **复用-first 与闭合（US6）**：单一 owner + 最小事实 + 只读引擎 + 最小指针接线；零第二机制/存储/注册表/运行时/依赖/命令/技能；声明事实登记并读取；双身份镜像、framework-map、glossary 提案、守卫与变异演练、委托保真与范围闭合（FR-018…FR-023、SC-007…SC-010）。

门读数：`validate-requirements.py` status ok（0 error / 0 warning；431 行 / 33 definition rows / 6 shared strings；七项检查全 pass）；`flow-class-check.py --action lookup --unit-id "spec:135-path-time-positioning"` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error；missing-path advisory 为 plan/implement 交付路径）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`）。

## Key Changes

1. 概念 owner 文档 `shared/definitions/path-time-positioning-definitions.md`（+ `.specify/shared/` 镜像）：术语与定义、组成、活路径 vs 时间冻结区分、相邻概念边界表、规范形态与可接受变体/转义/往返、时间/锚点/内容标识值域、解析与校验语义（封闭结果与退出码）、框架面采用分类表、兼容与非目标（FR-002…FR-006、FR-013、FR-014）。
2. 最小声明事实 `shared/declarations/facts/path-time-positioning.yaml` + `shared/declarations/contract.yaml` 登记：封闭机器值域（锚点种类、结果类别、时间输入类别、规范形态 token）经 `declaration_reader.py` 读取（FR-019）。
3. 只读确定性引擎 `scripts/python/path-time-positioning.py`（+ `.specify/` 镜像）：`parse`/`format`/`resolve`/`check`；封闭结果类别与退出码 0/1/2；离线、零写盘、不联网、不 fetch、不改 Git 状态；脚本接口契约（FR-007…FR-012）。
4. 既有载体的最小指针式接线（作者/消费面、共享 workflow/guideline、模板/技能/指令面）与 `framework-map.md` 登记、glossary 术语提案（经既有协议）、docs-sync 评估（FR-016、FR-022）。
5. 兼容边界保持：`path#Heading`/pin-audit、证据合同/`evidenceRefs`、journal 指针文法、技能引用、docs `Source:` pointer、`path:line`、seal `pinned_commit`、`base..head`/`REVIEW_*`、`stage_base_commit` 语义与格式不变、不回溯重写（FR-015、FR-017、FR-020）。
6. 确定性守卫与变异演练：文法/转义/往返夹具、引擎结果与退出码、只读/确定性、时间/仓库状态/路径安全、事实登记漂移、接线与镜像一致；经唯一入口 `scripts/bash/run-tests.sh` 运行（FR-021）。
7. 复用-first 与范围闭合：零第二存储/注册表/运行时/依赖/命令/技能；框架源与 `.specify/` 镜像经 `sync-mirrors.py` 零漂移；包含性声明按五要件判定（FR-018、SC-007…SC-010）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/135-path-time-positioning.md
- Requirements: .specify/specs/135-path-time-positioning/requirements.md
- Quality Checklist: .specify/specs/135-path-time-positioning/checklists/requirements.md
- Evidence: .specify/specs/135-path-time-positioning/test-evidence/（flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / measurements-2026-12-22.txt / candidate-binding.txt / requirements.jsonl）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-22 | requirements | Draft | FR-001…FR-023 / SC-001…SC-010 / Shared Strings 6 / A-01…A-17 / RS-001…RS-008 / EP-001…EP-006；`validate-requirements.py` status ok（0 error / 0 warning；431 行 / 33 definition rows / 6 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error；missing-path advisory 为 plan/implement 交付路径）；E3 `not-run-docs-only`（stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b）；Feature 135 注册为 Draft（Total Features 127 → 128）；候选绑定留 clarify 复扫（A-03 / Q-03） |
