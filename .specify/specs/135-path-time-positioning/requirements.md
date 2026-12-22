# Requirements Specification: Path-Time Positioning（文件路径的时空定位）

**Requirement Branch**: `135-path-time-positioning`
**Created**: 2026-12-22
**Status**: Draft
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
<!-- 这两行是特性线类别的唯一声明处，由 /speckit.requirements 语义判定后自动写入，作者可改：
     Flow Class = execution | expression；Flow Type 仅 expression 线有效（owner 的封闭集：
     technique-document / user-manual / reference / runbook / design-note），execution 线写 `-`。
     特性索引与详情至多留指向本行的指针，不复制取值。 -->
**Readers**: spec-kit 维护者、框架代理与贡献者、以及需要核对「文件路径的时空定位」机制定义、规范形态、解析/校验语义与框架采用边界的下游项目读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「文件路径的时空定位是什么、空间组件/时间组件/内容锚点/内容标识如何定义、规范形态与可接受变体及转义规则、只读确定性引擎的动作/结果/退出码、非 Git/浅克隆/脏工作区/重命名/路径安全等情形如何如实失败、框架各面（活路径 vs 时间冻结引用）的 MUST/MAY/MUST NOT 义务、以及复用-first 落点与兼容边界」时打开本规格，据 FR-001…FR-023 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "在整个框架中引入"文件路径的时空定位"机制,传统上 一个文件通过文件路径进行定位(空间定位),但是基于git进行版本管理的项目中的文件还有一个git版本的标识(时间定位), 只有这两个结合在一起才能真正的明确定位一个文件或内容."

## Related Feature *(mandatory)*

**Feature ID**: 135
**Feature Name**: Path-Time Positioning（文件路径的时空定位）

**Binding basis（requirements 阶段按派发简报 §0 固定身份登记；clarify 2026-12-22 已按 reuse-first 门复扫并裁定保留独立 Feature 135、不改绑（Draft 不迁移），见 A-03、§ Clarifications 与 `test-evidence/clarify-binding-rescan.txt`）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（requirements 实测 127 行，最大 ID 134；clarify 复扫 128 数据行、`**Total Features**: 128`、119 个详情文件）与 `.specify/features/*.md`（2026-12-22 实测，见 `test-evidence/candidate-binding.txt` 与 `test-evidence/clarify-binding-rescan.txt`），与本特性范围相关的候选如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `120` Pinning Methodology | Ready for Review | 钉住方法论三件套与 `path#Heading` locator 语义（`shared/definitions/pinning-definitions.md` § 定位符，line 168-170） | 边界/复用：`path#Heading` 是空间-only 活定位符，pin 方法论与 locator 语法不变；`heading` 锚点精确匹配语义与之对齐 | 不改绑 |
| `132` Pinning Audit | Ready for Review | 只读确定性 `pin-audit.py` 与 4 份 pinning 声明事实 | 边界：pin-audit 原样保留，不定义也不扫描「路径 + Git 版本」组合定位符；本特性不复用其事实 | 不改绑 |
| `083` 元技能治理：机制/策略分离与技能引用归一化 | Ready for Review | 技能引用语法、归一化与失败语义 owner（`skill-reference-definitions.md`） | 边界：技能引用与技能路径是活引用，不携带时间组件 | 不改绑 |
| `038` Evidence Infrastructure | Implemented | 证据五泳道、findings.json 合同、`evidence-utils.py` 与 `evidenceRefs`（仓库相对路径或不可逆哈希） | 边界/引用 owner：证据合同与引擎不变；时间敏感证据引用可按本机制组合定位 | 不改绑 |
| `096` SDD Observer Agent | Ready for Review | observer 实例、线级 journal 与 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 指针文法（`journal-format.yaml`、`journal-utils.py`） | 边界：journal 指针文法不变；`persistent:commit:<sha>` 是时间-only 指针，不重定义为时空定位符 | 不改绑 |
| `099` Speckit Seal | Ready for Review | 封装回执与 `pinned_commit`（40 字符小写十六进制提交） | 边界：`pinned_commit` 是时间-only 身份字段，可作为记录级时间上下文 | 不改绑 |
| `058` 无人值守 SDD 循环驱动机制 | Implemented | 状态脊 `stage_base_commit` / `spine_stage_base_commit`、评审区间 `REVIEW_BASE` / `REVIEW_HEAD` 约定 | 边界/引用 owner：既有记录级时间字段不变，可作为上下文绑定 | 不改绑 |
| `124` Documentation Pattern Discipline | Ready for Review | `docs/` R1 内容纪律与 `Source:` pointer grammar（路径 + 可选 `#anchor`，无时间） | 边界：活 owner 指针保持无时间；本特性不复述其规则 | 不改绑 |
| `105` Runtime Store Layout | Ready for Review | `.specify/` 一等存储根布局与 `runtime-store-layout.yaml` | 边界：不新增存储根；机器封闭值域落既有声明层 | 不改绑 |
| `123` Commission Fidelity | Implemented | 委托原文即准与保真台账 | 引用 owner：本规格 `**Input**` 逐字承载用户委托原文 | 不改绑 |
| `129` Docs Evidence Gate | Ready for Review | 文档证据门禁 | 边界：文档活引用不被强制冻结；本特性不改其门禁 | 不改绑 |

裁定理由（requirements 阶段记录）：无候选 Feature 以「文件路径 + Git 版本的时空定位概念、规范形态与转义、离线只读确定性解析/校验、隐私与安全边界、框架各面采用义务与兼容策略」为职责。既有候选各自拥有相邻机制（pinning、证据、journal、seal、状态脊、docs 指针），均不拥有组合定位语义。按固定身份在 `.specify/features.md` 登记独立 Feature 135（`Total Features` 127 → 128，Status `Draft`）并创建详情 `.specify/features/135-path-time-positioning.md`；状态迁移的唯一权威是 `.specify/features.md` 的 `Status` 列（owner：`shared/workflow/feature-integration.md` § Status State Machine / `acceptance-hardening.md` § Feature Status），本文件不另立状态表。**clarify 2026-12-22 复扫确认（Q-03 resolved）**：按 reuse-first 门重扫 128 个注册行与 119 个详情文件，主题关键词命中仅本特性自身与两处无关中文片段（`069` line 94、`071` lines 30/32/34），保留标识符检索 0 命中，11 个候选均无同主题 sibling 先例，裁定**保留独立 Feature 135（`Draft`，clarify 无状态迁移）、不改绑**；读数见 `test-evidence/clarify-binding-rescan.txt`。

## Overview

用户委托（逐字承载于 `**Input**`）要求在整个框架中引入「文件路径的时空定位」机制：传统上一个文件通过文件路径进行**空间定位**，而在基于 Git 进行版本管理的项目中，文件还有 Git 版本的标识即**时间定位**；只有空间定位与时间定位结合在一起，才能真正、明确地定位一个文件或内容。

**委托保真台账（Commission Fidelity, 宪法 XXV）**：

- **范围量词**「整个框架中」→ 以框架面分类表与 MUST/MAY/MUST NOT 义务覆盖（FR-013、FR-014），不限于某一个命令或单个脚本。
- **质量约束**「真正的明确定位」「只有这两个结合在一起才能」→ 定义要求空间组件与时间组件缺一不可（FR-003），不可判定情形必须如实失败/降级、不得伪造成功（FR-008）。
- **受众与受益** → 框架维护者、代理、下游项目读者均能按同一 owner 页与确定性引擎获得可复现的定位语义（Overview、FR-002）。
- **情态与顺序**「引入……机制」→ 以单一概念 owner + 最小声明事实 + 只读确定性引擎 + 既有面指针接线的方式复用-first 落地，不新建第二套机制（FR-018、FR-019）。

问题背景（2026-12-22 本仓实测，详见 § 现状锚点）：框架同时受 Git 版本管理，其产物（`.specify/`、文档、证据、历史、评审记录等）也保存在 Git 仓库中，但「定位」分散为仅空间形态（仓库相对路径、`path:line`、`path#Heading` pinning locator、`Source:` pointer、技能引用路径）与仅时间形态（提交 SHA、`base..head` 区间、`REVIEW_BASE` / `REVIEW_HEAD`、状态脊 `stage_base_commit`、journal `persistent:commit:<sha>`、seal `pinned_commit`）；既有引用/证据指针各用 `path`、`persistent:<kind>:<target>`、`runtime:<kind>:<target>` 等前缀，缺少统一的、可解析可验证的「路径 + Git 版本」组合定义与判定语义。

本特性把委托收敛为七条可判定主线：

1. **概念、术语与相邻边界**：定义「时空定位（Path-Time Positioning）」的规范术语（中英双语）、最小组成（空间组件 + 时间组件，可选内容锚点与独立内容标识）、活路径引用与时间冻结引用的区分，以及普通路径/链接、`path#Heading` pinning locator、`path:line`、技能引用、证据指针、提交/区间引用、依赖版本 pin、seal `pinned_commit`、状态脊/journals 指针、Anchor/Goal、`git rev-parse`/`blame` 等相邻概念的边界与 owner 指针（FR-003、FR-004）。
2. **规范形态、可接受变体与转义**：定义规范文本形态与结构化等价形态、可接受的时间输入变体（完整/缩写提交、tag、branch、`HEAD`）、锚点形态（`line` / `heading` / `symbol`）、路径与分隔符转义规则、往返一致性，以及与既有 `path#Heading` locator 的兼容关系（FR-005、FR-006）。
3. **时间与空间语义**：可变 ref 与不可变提交的区分、解析后归一化为提交对象 ID、对象类型限定（时间组件为 commit；路径目标为常规文件 blob）、区间引用排除、内容标识作为独立可选组件不得替代定位（FR-005、FR-010）。
4. **只读确定性解析/校验**：一个离线、只读、确定性、零副作用引擎，动作封闭为 `parse` / `format` / `resolve` / `check`，结果类别与退出码封闭；覆盖路径不存在、版本不可解析/歧义、锚点不可解析、内容标识不匹配、非 Git、浅克隆缺对象、脏工作区、重命名不跟随、大小写/规范化与路径安全等情形，不可判定必须如实失败（FR-007…FR-012）。
5. **框架各面采用义务与兼容**：区分活路径引用（保持空间-only，不强制冻结）与时间冻结引用（必须组合两组件或绑定同记录内显式时间上下文）；给出各面 MUST/MAY/MUST NOT 表与既有载体兼容/迁移范围，不回溯重写历史记录（FR-013…FR-017）。
6. **复用-first 落点与零第二机制**：单一概念 owner 文档 + 最小声明事实 + 只读引擎 + 既有面指针接线 + 框架地图登记 + 镜像与守卫；不新增第二套存储、注册表、数据库、常驻服务、调度器、缓存、命令、技能或新依赖；不联网、不 fetch、不改 Git 历史、不 push（FR-018…FR-022）。
7. **阶段产物与范围闭合**：本阶段落盘 requirements、质量清单、Feature 135 注册（Draft）与 test-evidence；范围闭合作为可判定的包含性声明给出（FR-023、SC-010）。

## 现状锚点（2026-12-22 本仓只读实测；dated record，仅作可行性输入，非运行时保证）

以下读数全部来自本 worktree 的只读实测，逐项命令与计数字面量见 `test-evidence/measurements-2026-12-22.txt`：

- **隔离与身份**：worktree 分支 `135-path-time-positioning`；feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；HEAD `024d3f71d8fb63435dd8ae8cfaaed6a1d4a2b774`（上一阶段 observer instance 创建提交）；宪法 v1.23.0；`.specify/specs/135-path-time-positioning/requirements.md` 由本阶段从 `.specify/templates/requirements-template.md` 手工 scaffold 后就地填写（按固定身份纪律不运行 `create-new-requirements.sh`）。写声明前 `flow-class-check.py --action lookup --unit-id "spec:135-path-time-positioning"` 读得 `declaration-malformed`（模板占位行，rc 1；见 `test-evidence/flow-class-lookup-before.txt`）；派发四元组为 `flow_class=execution; source=default; marker=; error=owner-unavailable`。
- **委托原文读数**：brief §1.1 payload 为 114 个 Unicode 字符（UTF-8 306 字节），SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`（`test-evidence/verbatim-check.txt`）。
- **Feature 注册现状**：`.specify/features.md` 含 127 个数据行（最大 ID 134；133 绑定 Feature 065 无独立行），`**Total Features**: 127`；无「时空定位」相关 Feature 行。
- **空间-only 与时间-only 引用现状（regex 实测，范围见 measurements）**：
  - `path#anchor` 形态的 Markdown 内引用：框架源（`shared/`、`skills/`、`templates/`、`docs/`、`scripts/` 的 `*.md`）59 处 / 22 文件；`.specify/` 运行时镜像 39 处 / 17 文件；`.specify/specs/*.md` 3223 处 / 153 文件。
  - backtick `path:line` 形态：框架源 38 处 / 6 文件；`.specify/specs/*.md` 14273 处 / 710 文件（`shared/guidelines/checklist-methodology.md` line 202-204 的 `file-line` 规则当前只校验路径存在与行号范围）。
  - `REVIEW_BASE` 166 处 / 87 文件、`REVIEW_HEAD` 207 处 / 87 文件；`stage_base_commit` 115 处 / 55 文件；`pinned_commit` 87 处 / 34 文件（`.` 全工作树 md/py/json 扫描）。
  - journal 指针（`.specify/specs/**/*.md`）：`persistent:<kind>:` 2724 处 / 13 文件，其中 `persistent:commit:` 2583 处 / 13 文件、`persistent:checkpoint:` 77 处 / 10 文件；`runtime:<kind>:` 415 处 / 12 文件。
  - `git rev-parse` 84 处 / 37 文件；`git show <rev>:<path>` 12 处 / 7 文件；框架源 md 中区间样式 token 61 处 / 34 文件（如 `base..head`）。
- **既有 owner 与机制锚点（行号为 2026-12-22 实测）**：
  - Pinning：`shared/definitions/pinning-definitions.md`（224 行）§ 定位符 `path#Heading` 位于 line 168，解析规则 line 170；`scripts/python/pin-audit.py`（841 行）只读运行得 `declarations: []`、`findings: []`、`exit_scope: clean`（rc 0）；`<!-- pin` 在 `shared/`+`skills/`+`templates/` 的 2 处命中均为 owner 页中的文档示例（pin-audit 解析 0 条真实声明）。
  - 技能引用：`shared/definitions/skill-reference-definitions.md`（133 行；§ Accepted forms line 9、§ Normalization line 24、§ Failure semantics line 99）。
  - 证据：`shared/workflow/evidence-step.md`（64 行）；`skills/internal/collect-evidence/references/evidence-contract.md` line 40 规定 `evidenceRefs` 为「不可逆哈希 或 仓库相对路径」；`scripts/python/evidence-utils.py`（889 行）。
  - Journal 指针：`shared/declarations/facts/journal-format.yaml`（`pointer_kinds`: spine / log / status / pid / heartbeat / meta / checkpoint / artifact / commit / triplet；`retention_classes`: persistent / runtime）；`scripts/python/journal-utils.py`（879 行；`pointer()` line 183、`parse_pointers()` line 308、`_resolves()` line 466——commit 指针用 `git cat-file -e <target>^{commit}`，其余只检查文件存在）。
  - 文档指针：`docs/concepts/documentation-model.md`（136 行）§ Source Pointer Grammar 位于 line 96（`Source: \`<repo-relative path>[#<anchor>]\``，无时间）；`scripts/python/doc-consistency-check.py`（1993 行；`_show_blob()` line 552、`evidence_baseline()` line 559 使用 `git show <rev>:<path>` 与 `git log`）。
  - Seal：`scripts/python/seal-utils.py`（4717 行）`pinned_commit` 要求 40 字符小写十六进制提交（lines 511 / 710-713 / 3604 / 4174）。
  - SDD 驱动：`skills/external/sdd-loop-driver/references/stage-prompts.md` line 23（`REVIEW_BASE=<sha>；REVIEW_HEAD=<sha>`）、`state-awareness.md` lines 92-93 / 171（`stage_base_commit` / `spine_stage_base_commit` 校验）、`scripts/python/loop-state.py` 写/读状态脊 `stage_base_commit` 字段。
  - 验收：`shared/workflow/acceptance-hardening.md`（870 行）`base..head` 位于 line 731-733。
- **声明层与镜像**：`shared/declarations/facts/` 含 52 份 `.yaml` 事实；`scripts/python/declaration_reader.py`（496 行）提供 `load_fact` / `find_repo` 等入口；`shared/declarations/contract.yaml` 121 行。`python3 .specify/scripts/python/sync-mirrors.py --check` rc 0（`shared/ == .specify/shared/` 150 文件、`scripts/ == .specify/scripts/` 145 文件逐字节一致）。
- **测试面**：`tests/` 共 750 个 Python 文件，其中 `tests/contract/` 466 个；与本特性相邻的既有守卫文件在位：`test_pin_audit_{engine,declarations,owner,wiring}.py`、`test_pinning_{owner_page,distribution}.py`、`test_evidence_{findings_schema,utils_cli,step_conformance}.py`、`test_journal_engine.py`、`test_skill_reference_grammar.py`、`test_doc_consistency_checker.py`、`test_seal_engine_contract.py` 等。
- **保留标识符检查**：在框架源树（`shared/`、`skills/`、`templates/`、`scripts/`、`src/`、`docs/` 及 `.specify/` 对应运行时镜像）检索 `spatiotemporal|spatio-temporal|path-time|path_time|时空定位` 为 0 命中（本线上一阶段创建的 observer instance 文件 `.specify/agents/instances/sdd-observer-135-path-time-positioning.agent.md` 与 `.qoder/agents/` 对应副本不计入框架源）。词汇表 `.specify/glossary.md` 无时空定位词条，已有 `Pinning (钉住)`、`指针形态重复`、`历史/记忆` 等相邻词条。

## 既有约束（按指针引用）

- **宪法**：I Specification-Driven Development、IV Test-First & Contract-Driven、VI Continuous Quality & Observability（根因修复、症状抑制不是修复、版本控制是备份）、VII Specification-Plan-Task-Implementation Workflow、IX Framework Scope Discipline（零过度工程：框架是提示/文档/脚本框架，不是多代理运行时平台）、XI Dogfooding（两顶帽子：框架源 vs 客户运行时；修复落机制侧）、XIV One Source of Truth（owner 与指针纪律）、XV User-Facing Comprehension、XVI Fast Fail（修正 vs 决策的二元分诊；子代理派发注入）、XVII Directory Governance、XVIII Grounded Naming、XIX Self-Explanatory Structure、XXI Script Interface Contract（`-h`/`--help`/`--version`/未声明选项非零退出/零副作用）、XXV Commission Fidelity（委托原文即准与保真台账）、XXVI Gitignore Discipline——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`；`.specify/shared/guidelines/user-facing-output.md`；`.specify/shared/guidelines/requirements-guidelines.md`（三节契约与类作用域技术无关例外）。
- **既有机制 owner（只读边界）**：pinning 方法论与 `path#Heading` locator 归 `shared/definitions/pinning-definitions.md` 与 `scripts/python/pin-audit.py`（132 / 120）；技能引用语法归 `shared/definitions/skill-reference-definitions.md`（083）；证据层与 `evidenceRefs` 归 `shared/workflow/evidence-step.md`、`skills/internal/collect-evidence/references/evidence-contract.md` 与 `scripts/python/evidence-utils.py`（038）；journal 指针归 `shared/declarations/facts/journal-format.yaml` 与 `scripts/python/journal-utils.py`（096）；seal `pinned_commit` 归 `scripts/python/seal-utils.py`（099）；状态脊与评审区间出处于 `skills/external/sdd-loop-driver/references/{state-awareness,stage-prompts}.md` 与 `scripts/python/loop-state.py`（058）；docs `Source:` pointer 归 `docs/concepts/documentation-model.md`（124）；`path:line` 校验归 `shared/guidelines/checklist-methodology.md`（127）；验收/SC `Path`/closed-set claims 归 `shared/workflow/acceptance-hardening.md` 与 `shared/guidelines/closed-set-claims.md`。
- **声明层与脚本契约**：`shared/declarations/contract.yaml`（事实登记与必填键）；`scripts/python/declaration_reader.py`（唯一读取入口）；`shared/definitions/script-interface-definitions.md`；`shared/definitions/harness-triple-definitions.md`；`shared/definitions/flow-class-definitions.md`。
- **双身份与分发**：`.specify/shared/definitions/dogfooding-definitions.md` § 2.1（framework source vs client runtime）；`scripts/python/sync-mirrors.py`（唯一镜像生成器，禁止手改镜像）；`scripts/python/regen-command-copies.py`（per-tool 命令副本）。
- **目录、临时文件与提交**：`.specify/shared/guidelines/directory-governance.md`；`.specify/shared/guidelines/temp-directory-discipline.md`；`.specify/shared/guidelines/gitignore-discipline.md`；`.specify/shared/guidelines/confirmation-gates.md`；`.specify/shared/guidelines/fast-fail.md`；`.specify/shared/workflow/artifact-commit-step.md`；`.specify/workflow/git.md`（不 push）。
- **测试与验收**：AGENTS.md § Testing（唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`）；`.specify/shared/guidelines/test-execution-efficiency.md`；`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict、SC `Path`）。
- **既有守卫不回退**：§ 现状锚点列出的 pinning/evidence/journal/skill-reference/doc-consistency/seal 守卫并存；本线 MUST NOT 削弱既有断言。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 打开一页即可判定「时空定位是什么」并划清相邻概念 (Priority: P1)

框架维护者、代理或下游读者要判断「某个引用是不是文件路径的时空定位、它由哪些组件构成、哪些既有机制不是它」时，只打开唯一概念 owner 页即可得到可判定的答案：时空定位由空间组件（仓库根相对路径 + 可选内容锚点）与时间组件（可解析为唯一提交对象的 Git 版本标识）两者共同构成，缺一不可；活路径引用与时间冻结引用被明确区分；普通路径/链接、`path#Heading` pinning locator、`path:line`、技能引用、证据指针、journal 指针、提交/区间引用、依赖版本 pin、seal `pinned_commit`、状态脊时间字段、Anchor/Goal 与既有 `git` 用法各有边界行与 owner 指针；其他位置只以指针抵达，不产生第二定义点。

**Why this priority**: 没有唯一且可判定的定义与相邻边界，规范形态、引擎与采用义务都会失去判据来源，既有 `path#Heading` / 证据 / journal 语义也容易被误改。

**Independent Test**: 对 owner 文档跑结构守卫：定义、组件、活/冻结区分与相邻边界表逐行在场且带 owner 指针；检索既有 owner 文本确认无第二定义点或闭集复述；对关键行做删除变异使守卫转红。

**Acceptance Scenarios**:

1. **Given** 新建的 owner 文档 [[STR-001]]，**When** 查找时空定位定义、最小构成（空间组件、时间组件、可选内容锚点、独立内容标识）与「两者缺一不可」规则，**Then** 定义与组成均在该页唯一定义，其他文档只以路径/节锚引用，无第二定义点（承载：FR-002、FR-003；SC-001）。
2. **Given** 一份待判定的引用（普通路径或 Markdown 链接、`Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用、证据 `evidenceRefs`、journal `persistent:`/`runtime:` 指针、`commit:<sha>`、`base..head` 区间、依赖版本 pin、seal `pinned_commit`、状态脊 `stage_base_commit`、Anchor/Goal 定义、`git rev-parse`/`git show`/`git blame` 用法），**When** 对照相邻概念边界表，**Then** 每类都有「是否时空定位」的可判定判据与既有 owner 指针，无模糊措辞（承载：FR-004；SC-001）。
3. **Given** 一个只给出路径（空间）或只给出提交（时间）的引用，**When** 判定它是否构成时空定位，**Then** 按定义判为否：纯路径是活路径引用或空间-only 引用，纯提交是时间-only 身份；两者都不被提升为文件/内容定位（承载：FR-003、FR-013；SC-001）。
4. **Given** 既有 owner 文档（`pinning-definitions.md`、`skill-reference-definitions.md`、`evidence-step.md`、`documentation-model.md`、`journal-format.yaml` 等），**When** 检索时空定位语义与闭集的定义点，**Then** 不出现第二定义点或闭集复述，仅出现指向 [[STR-001]] 的指针或既有语义保持原样（承载：FR-002、FR-020；SC-001、SC-009）。

---

### User Story 2 - 规范形态、可接受变体、转义与往返解析可判定 (Priority: P1)

作者、工具或测试需要写出、解析或格式化一个时空定位符时，有一套形式化但不过度设计的语法：规范文本形态把完整提交对象 ID、仓库根相对路径与可选内容锚点组合成单一可判定 token；可接受输入变体（缩写提交、tag、branch、`HEAD`）在解析时被识别并归一化；`line` / `heading` / `symbol` 三种内容锚点有明确语法与解析规则；路径含 `@`、`#`、`:`、空格、Unicode 时有封闭的转义与解码后校验规则；结构化字段形态与文本形态可往返；既有 `path#Heading` locator 保持兼容、不被无依据打破。

**Why this priority**: 形态与转义是解析/校验/格式化可重复执行的唯一前提；若 `#`/`:`/转义规则含糊，同一字符串会产生多种读法或丢失可定位性。

**Independent Test**: 用夹具矩阵覆盖合法/非法/边界输入，断言 parse、format、结构化字段形态与还原往返；对历史 `path#Heading` 夹具运行既有 pin-audit 断言行为不变。

**Acceptance Scenarios**:

1. **Given** 规范形态 `<完整提交对象ID>:<仓库根相对路径>[#<锚点>]`，**When** 解析一个合法定位符并格式化回文本，**Then** 输出与规范形态逐字符一致，且 `parse(format(x)) == x` 成立（承载：FR-006；SC-002）。
2. **Given** 可接受输入变体（完整/缩写提交 ID、tag、branch、`HEAD`），**When** 执行解析与解析归一化，**Then** 解析器识别其类别，解析结果把时间组件归一化为完整小写提交对象 ID，且格式化只接受规范不可变时间组件、拒绝把可变 ref 或缩写写成规范形态（承载：FR-006、FR-010；SC-002、SC-004）。
3. **Given** 路径包含 `@`、`:`、空格、Unicode，或包含 `#`、`%` 等分隔符字符，**When** 按封闭转义规则编码后解析，**Then** 分隔符被当作数据、解码后校验路径、往返保持字节一致；非法转义序列被拒绝（承载：FR-006、FR-012；SC-002）。
4. **Given** 三种内容锚点 [[STR-004]]（`#line=<n>`）、[[STR-005]]（`#heading=<text>`）、[[STR-006]]（`#symbol=<name>`）的合法与非法样例（空值、未知锚点种类、多个锚点），**When** 解析并校验，**Then** 合法样例被解析为对应种类与值，非法样例返回对应封闭失败类别（空值/未知种类/多锚点 `invalid-locator`，非空非法值 `anchor-unresolvable`）；`heading` 锚点的精确匹配唯一语义与既有 `path#Heading` 对齐（承载：FR-005、FR-006；SC-002）。
5. **Given** 一条既有 `path#Heading` pinning locator 与既有 pin 声明夹具，**When** 运行既有 `pin-audit.py` 并对照新文法边界，**Then** pin-audit 行为与 findings 完全不变，`path#Heading` 不被当作时空定位符也不被要求携带时间组件（承载：FR-006、FR-017；SC-002）。

---

### User Story 3 - 只读确定性引擎对正常与失败路径给出如实结果 (Priority: P1)

维护者、代理或守卫需要确定性地解析、格式化、解析到具体提交对象并校验时空定位符：一个离线、只读、确定性的引擎提供 `parse` / `format` / `resolve` / `check` 封闭动作，对目标存在且锚点可解析给出 `resolved`；对路径在该版本不存在、版本 ref 不可解析/歧义、对象类型不符、内容锚点不可解析、内容标识不匹配、缺失 Git 对象（浅克隆）、非 Git 仓库、路径越界等情形返回封闭的具名结果并在退出码上如实失败，绝不伪造成功；引擎不联网、不 fetch、不写盘、不改 Git 状态，双跑输出逐字节一致。

**Why this priority**: 「只有结合在一起才能明确定位」必须由可复算的机器判定兑现；若失败被静默降级为成功，定位机制会传播错误前提。

**Independent Test**: 构造覆盖成功与每一失败类别的仓库/夹具，逐动作调用引擎断言结果标签、退出码、只读探针与双跑确定性；注入不可判定条件（浅克隆缺对象、非 Git 目录）断言如实失败。

**Acceptance Scenarios**:

1. **Given** 一个含目标文件与唯一锚点的 Git 夹具仓库，**When** 用规范定位符运行 `resolve` 与 `check`，**Then** 结果为 `resolved`，携带归一化完整提交对象 ID、文件 blob 对象 ID 与锚点解析结果，退出码为 0（承载：FR-007、FR-008、FR-009；SC-003）。
2. **Given** 路径在该提交不存在、路径指向目录/符号链接/子模块、锚点不存在或不唯一、版本 ref 不存在或缩写歧义、内容标识不匹配等失败夹具，**When** 运行引擎，**Then** 每类返回其封闭失败结果标签（`path-absent` / `not-a-file` / `anchor-unresolvable` / `revision-unresolvable` / `content-mismatch`），退出码为 1，不输出 `resolved`（承载：FR-008、FR-009；SC-003）。
3. **Given** 非 Git 目录、不可读仓库或浅克隆缺失对象，**When** 运行引擎，**Then** 非 Git/不可读按输入/环境错误退出 2（`not-a-git-repo` / `unreadable`），浅克隆缺失对象按定位器失败退出 1（`object-missing`）；引擎不执行 fetch、不回退到工作树或 HEAD 猜测（承载：FR-008、FR-011；SC-003、SC-004）。
4. **Given** 同一仓库状态与同一批定位符，**When** 连续运行引擎两次并检查文件系统与 Git 状态，**Then** 两次输出逐字节一致（含排序稳定），仓库工作树、索引、refs、对象库零写入，无网络访问（承载：FR-007、FR-009；SC-003）。
5. **Given** `-h` / `--help`、`--version` 与未声明选项（含裸 `--` 之后的选项），**When** 调用引擎，**Then** 前两者零副作用成功回答，未声明选项在读取任何输入前非零退出，满足既有 Script Interface Contract（承载：FR-007；SC-003）。

---

### User Story 4 - 时间语义、对象类型与仓库状态边界可判定 (Priority: P1)

对时间组件与目标对象，机制给出封闭取值与归一化规则：不可变定位是完整提交对象 ID，可接受输入还包括缩写提交、tag、branch、`HEAD` 等可变 ref；解析后一律归一化为提交对象 ID 并披露输入类别；annotated tag 被剥离到其指向的提交；时间组件必须解析为 commit 对象，路径目标必须是常规文件 blob；区间引用（`base..head`）不是单文件定位符；内容标识是独立可选组件，不能替代定位；文件在版本间移动/重命名不跟随；大小写与 Unicode 不做折叠或规范化；工作区有未提交改动时，解析永远针对 Git 对象，并把工作区状态作为观察披露而非静默等同。

**Why this priority**: 时间组件是委托中新增的「Git 版本的标识」；可变/不可变混淆、对象类型不设限或脏工作区被当作提交内容，都会让「明确」失真。

**Independent Test**: 构造提交/标签/分支/脏工作区/重命名/大小写/Unicode 路径夹具与区间输入夹具，断言归一化输出、类别披露、对象类型拒绝与失败标签。

**Acceptance Scenarios**:

1. **Given** 完整提交 ID、缩写提交 ID、tag（轻量/annotated）、branch 与 `HEAD` 作为时间组件，**When** 解析并解析到仓库，**Then** 全部归一化为完整小写提交对象 ID；结果披露输入属于不可变提交、缩写还是可变 ref；annotated tag 被剥离到提交（承载：FR-010；SC-004）。
2. **Given** 时间组件指向 tree/blob 对象，或路径指向目录、符号链接、gitlink 子模块，**When** 运行 `resolve`/`check`，**Then** 时间对象类型不符记 `revision-unresolvable`，非普通文件路径记 `not-a-file`，不返回 `resolved`（承载：FR-010、FR-011；SC-004）。
3. **Given** 输入使用 `base..head` 区间或相对版本表达式（如 `HEAD~1`）作为时间组件，**When** 解析，**Then** 按封闭值域拒绝（`invalid-locator`），并保持区间引用归既有 diff/review 语义；给定只有内容标识而无空间+时间组件，**Then** 不能构成定位（承载：FR-003、FR-005、FR-010；SC-004）。
4. **Given** 时间组件为 `HEAD`/branch 且目标路径在工作区有未提交改动（脏），或无该文件的未跟踪状态，**When** 运行 `resolve`，**Then** 解析针对解析出的提交对象之 blob，结果披露工作区状态（如 clean / dirty / absent），绝不把未提交内容声称为该提交内容；给定完整提交 ID 时不作工作区等同声明（承载：FR-010、FR-011；SC-004）。
5. **Given** 文件在后续提交被移动/重命名、或树内路径大小写/Unicode 组合与输入不同，**When** 在指定提交解析新/旧路径，**Then** 只按该提交树内的精确路径匹配：不跟随重命名历史（`path-absent`），不做大小写折叠或 Unicode 归一化（承载：FR-011、FR-012；SC-004）。

---

### User Story 5 - 框架各面的采用义务与活/冻结边界可判定 (Priority: P1)

框架维护者与代理需要知道哪些面 MUST 使用时空定位、哪些面只应保留活路径引用、哪些既有形态保持兼容：活路径引用（`shared/definitions/` 与 `shared/guidelines/` 的 owner 指针、docs 链接与 `Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用、glossary、framework-map、instructions、Anchor/Goal 定义）保持空间-only，不被强迫冻结；时间敏感的冻结引用（评审记录、验证记录、证据记录、状态脊/checkpoint、seal 回执、dated 注册表/历史记录等）必须组合空间与时间，采用自包含规范定位符或同记录内显式时间上下文（如 `REVIEW_BASE`/`REVIEW_HEAD`、`baseline_commit`、`stage_base_commit`、`pinned_commit`）；既有载体格式与指针文法不变，不回溯重写历史记录；写入这些内容的既有框架面以指针方式接入机制。

**Why this priority**: 委托要求「在整个框架中引入」；若不分面别地要求所有路径带版本，会造成大规模破坏性改写；若只在引擎层存在而无采用义务，机制无法在框架内落地。

**Independent Test**: 检查 owner 文档的采用分类表逐行齐备（MUST/MAY/MUST NOT + 既有 owner 指针）；在夹具载体上验证活引用与时间冻结引用的判定规则；对照既有格式与守卫断言兼容性不变。

**Acceptance Scenarios**:

1. **Given** owner 文档中的框架面采用分类表，**When** 逐行核对活引用面、时间敏感面、既有载体与指令面，**Then** 每行给出 MUST/MAY/MUST NOT、判据与既有 owner 指针，且不存在「所有路径都必须带版本」的无差别要求（承载：FR-013、FR-014；SC-005）。
2. **Given** 一个 docs 链接、`Source:` pointer、`path#Heading` pinning locator、`path:line` 或 owner 交叉引用，**When** 按采用规则判定，**Then** 判为活路径引用：保持无时间组件，不得被要求或自动改写为冻结形态（承载：FR-013、FR-017；SC-005）。
3. **Given** 一个时间冻结声明（如评审 finding 指出某提交下的文件内容、验证记录声称基线内容、seal 回执列出 pin 提交下的文件），**When** 判定其定位方式，**Then** 必须为自包含规范定位符，或同记录内存在显式不可变/归一化提交字段的时间上下文绑定；无显式时间上下文而暗示「当前 HEAD」或 mtime 的写法被判不合格（承载：FR-013、FR-016；SC-005）。
4. **Given** 既有载体（`verification.md`、`review.md`、证据 `findings.json`、journal、状态脊、checkpoint、feature 注册表/详情、seal 回执、history/memory 记录）与其指针/字段文法，**When** 检查兼容与迁移规则，**Then** 既有字段与格式不被破坏性重定义，历史记录不回溯重写，新建/改动的载体按新规则组合定位（承载：FR-015、FR-017；SC-005、SC-006）。

---

### User Story 6 - 复用-first 落点、接线、守卫与范围闭合可判定 (Priority: P2)

本特性只新增一个概念 owner 文档、一份最小声明事实与一个只读确定性引擎，并在既有作者/消费面上做最小指针式接线：不新增第二套存储、注册表、数据库、服务、调度器、缓存、命令、技能或依赖；不联网、不 fetch、不改 Git 历史、不 push；框架源与 `.specify/` 镜像一致；框架地图登记可解析；确定性守卫覆盖全部新增行为并带红绿夹具与变异演练；范围闭合可复算。

**Why this priority**: 复用-first 与零第二机制是宪法 IX/XIV 与简报 §3.6 的硬约束；把机制做成第二套系统会违反框架范围纪律。

**Independent Test**: 做变更集归类与结构化搜索确认无第二机制/存储/依赖；检查镜像 `--check` 与框架地图；经唯一测试入口运行新增守卫与既有相邻守卫；执行一次变异演练并记录转红。

**Acceptance Scenarios**:

1. **Given** 实现后的变更集，**When** 检查落点，**Then** 恰有一个新概念 owner（[[STR-001]]）、一份最小声明事实（[[STR-002]]）、一个只读引擎（[[STR-003]]）与既有面的最小指针接线；无第二套存储/注册表/运行时/调度器/缓存/命令/技能/新依赖（承载：FR-018、FR-019；SC-007）。
2. **Given** owner 文档、声明事实与引擎，**When** 检查双身份与分发，**Then** owner 文档框架源与 `.specify/` 镜像逐字节一致且 `sync-mirrors.py --check` 零漂移；`framework-map.md` 登记行路径可解析；引擎遵守 Script Interface Contract 且 `script-interface-check.py` 零新增违规（承载：FR-007、FR-019、FR-022；SC-007、SC-009）。
3. **Given** 新增守卫与既有相邻守卫，**When** 经唯一入口 `scripts/bash/run-tests.sh` 运行并做一次变异演练，**Then** 新增夹具全绿、变异后至少一条具名守卫转红、既有 pinning/evidence/journal/skill-reference/doc-consistency/seal 守卫未被削弱，相对冻结失败名基线 `comm -13` 为空（承载：FR-021；SC-008）。
4. **Given** 本阶段 requirements 产物与用户委托原文，**When** 复算包含性声明，**Then** `**Input**` payload 与 canonical 原文逐字节相等（114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`）；变更集相对 feature base 落在允许差异集内、之外为 0，且无 push（承载：FR-001、FR-023；SC-010）。

---

### Edge Cases

- 路径包含 `@`、`:`、空格或 Unicode 字符：合法，按字面保留为数据并可往返（第一个 `:` 之后路径中的 `:` 为字面数据、不需转义；`@`、空格、Unicode 同样字面保留）；`%` 与 `#` 必须分别编码为 `%25` 与 `%23`（大写十六进制），其他 `%XX` 或孤立 `%` 一律 `invalid-locator`，不做静默规范化。
- 路径含畸形转义（孤立 `%`、小写或非封闭 `%XX` 如 `%2f`/`%2e`）、未转义 `#`、原始锚点值空、缺 `:` 或空时间/空路径：解析判 `invalid-locator`（编码为 `%25`/`%23` 后的非法段、绝对路径、前导 `./`、`..` 段、空段、尾斜杠、反斜杠形态、NUL 或控制字符判 `unsafe-path`），不静默清理或访问仓库外文件。
- 时间组件为缩写提交但前缀在对象库中歧义、ref 不存在、或 ref 指向非 commit 对象（tree/blob/tag 剥离后仍非 commit）：判 `revision-unresolvable`，不任取其一；完整 ID 形状（40 或 64 位小写十六进制）的长度与仓库对象格式不符（如 SHA-256 仓库收到 40 位、SHA-1 仓库收到 64 位）同样判 `revision-unresolvable`，不回退为缩写或 ref 解释；缩写提交形状（长度 ≥4 且非 40/64 位小写十六进制）不短于仓库完整 ID 长度时（如 SHA-1 仓库收到 41–63 位）同样判 `revision-unresolvable`，在 SHA-256 仓库按缩写前缀唯一性解析；大写或混合大小写十六进制不属提交 ID 类，`parse` 按 `mutable-ref` 候选披露，`resolve`/`check` 仅按 ref/tag/branch 名解析（无同名 ref 判 `revision-unresolvable`），不按完整/缩写提交 ID 解释。
- 时间组件为 annotated tag：剥离到其指向的提交并归一化；tag 指向 tree/blob 或剥离链后仍非 commit 时判 `revision-unresolvable`。
- 时间组件使用区间（`base..head`）、相对表达式（`HEAD~1`、`main^`）、reflog 选择符或 `rev:path` 组合：不属本机制封闭时间值域，按 `invalid-locator` 拒绝；既有区间语义归 diff/review 等既有 owner。
- 时间组件为可变 ref（`HEAD`/branch/tag）时，解析出的提交写入结果并在冻结载体中必须落为完整提交 ID；若把 branch/`HEAD`/缩写提交直接写入时间冻结记录，判不合格；可变 ref 只作查询/活解析输入，解析在调用时一次完成、结果写入完整提交 ID 后不再改变。
- 工作区脏/状态观察：解析永远针对提交对象的树/blob（不读工作树/索引内容）。工作区观察仅在「输入类别为可变 ref 且解析出的提交等于当前 HEAD 提交且上下文有工作树」时计算：`clean` = 工作树常规文件字节等于解析 blob 字节且索引以同一 blob ID 跟踪；`dirty` = 内容不同、索引不同/未跟踪、已暂存改动或该路径在工作树非普通文件；`absent` = 工作树中该路径无目录项（未检出/已删除/稀疏）；其余（不可变提交输入、可变 ref 解析结果不等于 HEAD、bare 仓库）记 `not-applicable`；绝不以未提交内容冒充提交内容。
- 仓库为浅克隆或 partial clone 且缺少所需 commit/tree/blob 对象：判 `object-missing`（退出 1），不 fetch、不回退工作树/HEAD/空值。
- 评估上下文不是 Git 仓库、不是工作树根、或不可读：判 `not-a-git-repo` / `unreadable`（退出 2）；仓库上下文只取显式路径参数并按只读 Git 发现解析，禁止从引擎自身路径或 `.specify/` 祖先搜索自定位（避免自匹配嵌套 worktree/外层仓库）；嵌套 worktree 必须解析为其自身 gitdir/HEAD/对象库；bare 仓库可作解析上下文（观察 `not-applicable`）。
- 目标路径在指定提交不存在（包括文件在后续/先前提交被移动、重命名或删除）：判 `path-absent`；不跟随重命名历史、不做 `git log --follow` 猜测。
- 目标路径在该提交是树（目录）、符号链接（mode 120000）或 gitlink 子模块（mode 160000）：判 `not-a-file`；只有常规文件 blob（100644/100755）可通过。
- 路径大小写或 Unicode 组合与树条目不同：不做大小写折叠、不做 NFC/NFD 归一化，按字节/码点精确匹配；不匹配即 `path-absent`。
- 内容锚点 `line` 为 0、负数、非十进制、前导零、含空白或超过该 blob 行数：判 `anchor-unresolvable`；blob 按 LF（`\n`）切行，末尾换行不产生额外空行，空 blob 行数为 0 因而任何 line 锚点不可解析；空值 `#line=` 属 `invalid-locator`。
- 内容锚点 `heading` 在目标 blob 中 0 次或多次出现（含相同标题重复、标题文本含 `#` 或特殊字符）：判 `anchor-unresolvable`；匹配规则与既有 `path#Heading` locator 同源（行首 `#` 运行加空白后的标题文本去首尾空白后与 `<text>` 逐字相等、区分大小写、恰一次命中；owner `pinning-definitions.md` § 定位符 / `pin-audit.py::_heading_texts`），标题文本中的 `#`/`%` 分别以 `%23`/`%25` 转义；空值 `#heading=` 属 `invalid-locator`。
- 内容锚点 `symbol` 在目标 blob 中 0 次或多次出现、非 ASCII 标识符形态（`[A-Za-z_][A-Za-z0-9_]*`）或空值：非空值判 `anchor-unresolvable`、空值 `#symbol=` 判 `invalid-locator`；匹配为最大连续 `[A-Za-z0-9_]` 片段的整标识符字面出现，全文（含注释/字符串）计数须恰为 1，不做语言语义解析、作用域判断或注释/字符串排除。
- 目标 blob 为二进制或非 UTF-8（严格 UTF-8 解码失败或含 NUL 字节）且带内容锚点：锚点判 `anchor-unresolvable`；不带锚点时仍可解析路径并回报 blob 对象 ID。
- 一个定位符携带多个内容锚点（含锚点值中未转义 `#`）、未知锚点种类、缺 `=` 或空锚点值：判 `invalid-locator`；规范形态至多一个内容锚点，非空但不合种类判据的锚点值判 `anchor-unresolvable`。
- 独立内容标识（Git blob 对象 ID）：格式非法（长度/字符不符完整小写十六进制）的结构化输入属输入错误退出 2（与 schema 级畸形结构化输入区分，均不走结果类别）；格式合法但与解析出的 blob 不一致判 `content-mismatch`；只提供内容标识而无空间+时间组件时按 `invalid-locator` 拒绝（FR-008 畸形结构化输入的具名例外，退出 1），不构成定位；内容标识不进入规范文本语法也不参与 `parse(format(x)) == x`，绝不替代位置定位。
- 既有 `path#Heading` pinning locator 送入新解析器：缺时间组件，不被当作时空定位符（拒绝为 `invalid-locator`）；其既有 pin-audit 处理与 finding 集不变，也不被要求追加时间组件。
- 既有 journal 指针 `persistent:commit:<sha>` 与 `persistent:checkpoint:<path>` 并列出现：是既有两种单组件指针，不是新时空定位符；journal 文法不重定义；`persistent:commit:<sha>` 单独使用只是时间-only。
- 同一记录混用多个提交（如 `REVIEW_BASE` 与 `REVIEW_HEAD`、多提交范围）并引用路径：单靠单一记录级时间上下文不足，每个路径引用 MUST 显式绑定到对应提交（逐引用显式提交字段/限定小节或自包含规范定位符）。
- 冻结载体只写裸路径、不写提交上下文，或写「当前版本 / 最新 HEAD / 最新版本 / mtime」等相对措辞：按采用规则判不合格，不得视为时空定位；混合载体（如 feature 注册表/详情同时含当前态字段与 dated 注记）按字段/行分别归类，当前态字段是活引用、dated 内容主张是时间冻结引用。
- 既有指针前缀与文法（`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）不得被重定义或复制为第二套文法；它们可作自包含定位符或记录级时间上下文的宿主，但原语义保持不变。
- `format` 收到可变 ref、缩写提交或大写/混合大小写十六进制作为非规范时间组件（或非法锚点/非法路径）：拒绝输出规范形态（规范形态要求完整小写提交 ID、合法路径与规范锚点）；非规范时间组件与非法锚点归 `invalid-locator`、非法路径归 `unsafe-path`（退出 1），不静默升级、解析或降级；`parse` 可接受时间变体并按 FR-006 无仓库词法规则披露输入类别（不归一化），但 `format` 仅在时间组件已为完整小写提交 ID 时输出规范文本。
- 批量 `check` 输入为空集或含重复定位符：空集（零条定位符）退出 2 且不得报告任何「已定位/成功」结果；含重复项时按输入顺序稳定输出并携带索引，重复项各自给出独立结果，去重不改变判定；任何按内容排序的清单按 UTF-8 字节序稳定排序。
- 镜像双身份下从 `.specify/` 运行时路径调用引擎或校验 owner 文档：行为与框架源一致，镜像不被手改。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载派发简报 §1.1 的用户委托原文：唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与行末闭引号 `"` 之间的 payload（前缀与闭引号显式排除在窗口外）；该 payload MUST 与持久化 canonical 参照逐字节相等——114 个 Unicode 字符（UTF-8 306 字节）、SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`，已提交快照与复算命令见 `test-evidence/verbatim-check.txt`；含原语言、原标点（ASCII 引号、逗号、括号与句点）与原空格，不翻译、不改写、不概括；原文及其语言为 canonical，本规格的 FR/SC 是其可判定解读而非替代；任何行动前转述按 Commission Fidelity 纪律记录保真台账（宪法 XXV；`shared/definitions/commission-fidelity-definitions.md`）。
- **FR-002**: 「文件路径的时空定位」概念 MUST 有唯一权威定义点：新建 owner 文档 [[STR-001]]（框架源；`.specify/shared/definitions/` 为镜像投影）拥有术语与定义、组成与活/冻结区分、规范形态与可接受变体/转义/往返规则、时间与空间及锚点/内容标识值域、解析与校验语义（封闭结果类别、退出码、离线只读确定性）、相邻概念边界表、框架各面采用义务与分类表、兼容/迁移范围与非目标；其他位置 MUST 只按路径/节锚引用，MUST NOT 复述其闭集、表格或判据；任何新的闭集值域 MUST 由该 owner 或其登记的唯一声明事实单一声明。
- **FR-003**: owner 文档 MUST 定义时空定位（Path-Time Positioning）：一个时空定位把**空间组件**（仓库根相对的 POSIX 文件路径，可带一个可选的内容锚点以指向文件 blob 内的具体位置）与**时间组件**（在 Git 仓库中可解析为恰好一个提交对象 ID 的 Git 版本标识）结合在一起，用以明确指向一个文件或内容；二者缺一不可且合起来才构成定位——只有路径是活路径引用/空间-only 引用，只有提交或区间是时间-only 身份/区间引用，均不是时空定位；定位的「明确」以对 Git 对象库的确定性解析为准，不以文件系统当前内容、mtime 或「最新 HEAD」猜测；内容标识是可选独立组件，不构成定位也不替代任一组件；仓库身份不内嵌于定位符，而由调用/评估上下文（所属 Git 仓库根）解析。
- **FR-004**: owner 文档 MUST 以可判定判据划清至少以下相邻概念边界（每行：概念、是否时空定位、判据、既有 owner 指针）：普通文件路径与 Markdown 相对链接（活引用）；docs `Source:` pointer grammar（`docs/concepts/documentation-model.md` § Source Pointer Grammar）；`path#Heading` pinning locator（`shared/definitions/pinning-definitions.md` § 定位符；空间-only 活定位符，pin-audit 语义不变）；`path:line` 文件行引用（`shared/guidelines/checklist-methodology.md` § file-line）；技能引用（`shared/definitions/skill-reference-definitions.md`；名称/路径归一化，非文件定位）；证据指针与 `evidenceRefs`（`skills/internal/collect-evidence/references/evidence-contract.md`；仓库相对路径或不可逆哈希）；journal 指针形态 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>`（`shared/declarations/facts/journal-format.yaml`、`journal-utils.py`）；提交与区间引用 `base..head`、`REVIEW_BASE` / `REVIEW_HEAD`（既有 diff/review 语义）；依赖版本 pin（`pyproject.toml` 版本约束）；seal 的 `pinned_commit`（`scripts/python/seal-utils.py`）；状态脊的 `stage_base_commit` / `spine_stage_base_commit`；Anchor/Goal 定义（`.specify/anchoring/`、`.specify/goals/` 的活撰写定义）；既有 `git rev-parse` / `git show <rev>:<path>` / `git blame` 用法（工具操作，不因本机制改变语义）；内容标识/摘要（独立可选校验件，不能替代定位）。该表 MUST NOT 推翻既有 owner 的语义或把既有活引用强行重定义为时空定位。
- **FR-005**: 内容锚点 MUST 为可选且每定位符至多一个，种类取封闭集：[[STR-004]]（`#line=<n>`）、[[STR-005]]（`#heading=<text>`）、[[STR-006]]（`#symbol=<name>`）。锚点值 MUST 先按 FR-006 的封闭转义规则解码后再判定；空值（`#line=`/`#heading=`/`#symbol=`）、缺失 `=`、未知种类、多个锚点或未转义的 `#` 属语法违规记 `invalid-locator`，非空但不满足下列种类判据或无法唯一命中记 `anchor-unresolvable`（FR-008 的「空锚点值」即本条的空值语法违规）。`line`：`<n>` MUST 为无符号、无前导零的 ASCII 十进制正整数（`[1-9][0-9]*`，1-based）；目标 blob 按 LF（`\n`）切行，末尾换行不产生额外空行，空 blob 行数为 0；`0`、负数、非十进制、前导零、含空白或 `n` 超过行数均记 `anchor-unresolvable`。`heading`：匹配规则 MUST 与既有 `path#Heading` locator 同源（owner：`shared/definitions/pinning-definitions.md` § 定位符；执行实现：`scripts/python/pin-audit.py::_heading_texts`）——逐行取行首 `#` 运行加空白后的标题文本（按既有标题匹配规则取标题文本并去首尾空白），与解码后的 `<text>` 逐字相等（区分大小写、不做 Unicode 归一化），在目标 blob 中恰出现一次，否则（0 次或多次）记 `anchor-unresolvable`；MUST NOT 另立第二套标题判据。`symbol`：解码后的 `<name>` MUST 为 ASCII 标识符形态 `[A-Za-z_][A-Za-z0-9_]*`；匹配 MUST 为整标识符字面匹配——`<name>` 作为最大连续 `[A-Za-z0-9_]` 片段的完整出现（两侧不紧邻 `[A-Za-z0-9_]`），在目标 blob 全文（含注释与字符串文本）恰出现一次；0 次、多次或非标识符形态均记 `anchor-unresolvable`；MUST NOT 做语言特定解析、作用域判定或注释/字符串排除。任何种类的内容锚点都要求目标 blob 可严格解码为 UTF-8 且不含 NUL 字节；二进制或非 UTF-8（严格解码失败或含 NUL）时带锚点记 `anchor-unresolvable`，不带锚点时仍可解析路径并回报 blob 对象 ID。内容标识 MUST 为可选独立组件，取 Git blob 对象 ID（完整小写十六进制，长度随仓库对象格式）；它 MUST NOT 出现在规范文本定位符的定位语法内、MUST NOT 参与 `parse(format(x)) == x` 比较、MUST NOT 替代空间或时间组件；结构化输入只提供内容标识而无空间+时间组件时不构成定位（按 `invalid-locator` 拒绝；FR-008 畸形结构化输入的具名例外，不归畸形结构化输入）；仅在显式提供且格式合法时与解析出的 blob 对象 ID 比对，不等记 `content-mismatch`；格式非法的内容标识属结构化输入错误（退出 2），未提供时不做任何内容一致声称；`format` 不访问仓库，对非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符等语法/种类/形状违规）按 FR-008 记 `invalid-locator`，不使用 `anchor-unresolvable`。
- **FR-006**: 规范形态与可接受变体 MUST 固定如下语义边界（精确 token 正则与 CLI 呈现归 plan，Q-01）：规范文本形态为 `<commit-id>:<path>[#<anchor>]`。**分段与消歧顺序** MUST 固定为：(1) 在第一个 `:` 处切分——其左为时间组件、其右为路径短语（时间组件 MUST 非空；`HEAD`/branch/tag 名不含 `:`，故路径中的 `:` 是合法字面数据、无需转义也不产生歧义；缺 `:`、时间组件为空或路径短语为空记 `invalid-locator`）；(2) 在路径短语的第一个未转义 `#` 处切分路径与可选锚点短语（路径短语 MUST 非空，至多一个锚点）；(3) 在锚点短语的第一个 `=` 处切分种类与值（仅此第一个 `=` 为分隔符，值中的 `=` 是字面数据）；(4) 按封闭转义规则解码路径与锚点值；(5) 对解码后的路径做 FR-012 的路径安全校验；(6) 判定锚点种类与值（空值/未知种类/缺 `=` 记 `invalid-locator`，非空值的语义判据归 FR-005）。**封闭转义字符集**：百分号编码 MUST 且仅 MAY 用于 `%`（`%25`）与 `#`（`%23`）两个分隔/保留字符，十六进制数字 MUST 为大写；`%` 与 `#` 在路径和锚点值中都 MUST 以该编码出现，锚点值中未转义的 `#` 视为额外锚点分隔符并按 `invalid-locator` 拒绝；其他任何 `%XX`（含小写十六进制、解码为其他字符）与孤立 `%` 等畸形转义 MUST 归 `invalid-locator`，MUST NOT 静默规范化或二次解码；路径中的 `/`、`@`、`:`、空格、Unicode 与锚点值中的 `@`、`:`、空格、Unicode、`=` 均按字面保留并可往返，不做大小写折叠或 Unicode 归一化。**可接受时间输入变体与 `parse` 无仓库词法输入类别**封闭为（`parse` 不访问仓库，仅按下列词法规则分类，不做对象格式核对、唯一性解析或归一化；对象格式核对、唯一性解析与归一化归 `resolve`/`check`/FR-010）：(a) `full-commit` 形状 = 恰 40 或 64 位小写 ASCII 十六进制（与目标仓库实际对象格式无关；长度与仓库对象格式不符由 `resolve`/`check` 判 `revision-unresolvable`）；(b) `abbreviated-commit` 形状 = 长度 ≥4 且非 40/64 位的小写 ASCII 十六进制（由 `resolve`/`check` 按仓库完整 ID 长度与对象库唯一性解析：不短于仓库完整 ID 长度、不存在或歧义判 `revision-unresolvable`）；(c) `mutable-ref` = 其余可接受时间输入（`HEAD`、branch 名、轻量或 annotated tag 名（剥离到提交），以及大写或混合大小写十六进制等不属提交 ID 类的可接受 token）；区间（`base..head`）、相对 revision 表达式（`~`、`^` 等）、reflog 选择符及其他 revision 表达式 MUST 按 `invalid-locator` 拒绝，不属封闭值域；大写或混合大小写十六进制不属提交 ID 类（`parse` 按 `mutable-ref` 候选披露，`resolve`/`check` 仅按 ref/tag/branch 名解析，无同名 ref 判 `revision-unresolvable`；`format` 拒绝为 `invalid-locator`）。**锚点语法**封闭为 `#line=<n>` / `#heading=<text>` / `#symbol=<name>`（[[STR-004]]、[[STR-005]]、[[STR-006]]）。**结构化字段形态**与文本等价：必填时间组件与路径字段，可选单一锚点对象（种类 + 已解码值），可选内容标识字段（独立于文本定位语法，见 FR-005）；`resolve` 结构化输入仅提供内容标识字段而缺时间/路径字段时是 FR-008 畸形结构化输入的具名例外（按 `invalid-locator` 退出 1 拒绝，不按畸形结构化输入退出 2）。**往返与 format 边界**：`x` 指规范结构化位置值（时间组件为完整小写提交对象 ID、已解码合法路径、可选规范锚点；**不含内容标识**）——MUST 满足 `parse(format(x)) == x`，`format` 输出规范文本形态（最小必要转义，路径与锚点值仅 `%`/`#` 编码为 `%25`/`%23`，`line` 为无前导零十进制），且对以规范时间组件构成的合法输入 `s`，`format(parse(s))` 产生规范文本形态；`format` MUST 只接受规范时间组件并拒绝缩写提交、大写/混合大小写十六进制、`HEAD`/branch/tag 与非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符等形状违规）归 `invalid-locator`、非法路径归 `unsafe-path`（退出 1），MUST NOT 静默升级、解析或降级为完整提交 ID；`format` 不访问仓库，不使用 `anchor-unresolvable`；对含可变时间变体的合法输入 `parse` 成功并按上述无仓库词法类别披露输入类别（不归一化），但 `format` 拒绝，须先 `resolve` 归一化为完整提交 ID 后再格式化。仓库身份不内嵌；既有 `path#Heading` pinning locator 语法与行为 MUST 保持兼容、不被改写、不因本机制被要求携带时间组件；仅含 `path#Heading` 而无时间组件的输入不是合法时空定位（归 pinning owner 处理）。
- **FR-007**: 框架源 MUST 提供一个单一、离线、只读、确定性的引擎 [[STR-003]]（由 `scripts/python/sync-mirrors.py` 的 strict 对镜像到 `.specify/scripts/python/`，不手改镜像），动作封闭为四个且语义如下：`parse`（单条文本定位符 → 规范结构化组件：保留原始时间输入文本并按 FR-006 无仓库词法规则披露输入类别（不做提交归一化）、已解码路径、可选锚点种类与已解码值；执行语法、分段与转义校验以及解码后路径安全校验；不访问仓库，不判定 ref/对象/锚点是否可解析；合法退出 0，`invalid-locator`/`unsafe-path` 退出 1）；`format`（规范结构化位置值 → 规范文本；只接受完整小写提交 ID、合法路径与规范锚点，拒绝非规范时间组件与非法锚点归 `invalid-locator`、非法路径归 `unsafe-path`（退出 1），畸形结构化输入退出 2；不访问仓库、不使用 `anchor-unresolvable`）；`resolve`（一条定位符 + 显式仓库上下文 [+ 可选内容标识] → 归一化解析结果，含完整小写提交 ID、时间输入类别、目标 blob 对象 ID、适用时的锚点解析位置与适用时的工作区观察；合法退出 0，定位符级失败类退出 1，环境/输入错误退出 2）；`check`（一条或多条定位符 + 显式仓库上下文 → 逐项封闭结果与聚合退出判定，按输入顺序稳定输出且每项携带输入索引，重复项各自给结果不去重）。`resolve`/`check` 的仓库上下文 MUST 为显式输入（不依赖引擎自身路径自定位）；带内容标识时只接受合法完整 blob 对象 ID 并在解析后比对。引擎 MUST 仅依赖 CPython 标准库，零写盘（含禁用字节码缓存）、零网络、不 fetch、不写/不改 Git 状态（工作树、索引、refs、对象库）、不留持久缓存/索引/锁/临时文件，只经只读 Git 对象查询解析，子进程调用使用 argv 数组而非 shell；同一仓库状态与输入 MUST 产出逐字节相同的输出（无 mtime/时间戳/随机/时区/区域设置/环境变量顺序依赖）；封闭结果类别 MUST 与声明事实 [[STR-002]] 一致（启动时经 `scripts/python/declaration_reader.py` 读取，缺/坏/失配退出 2，MUST NOT 在代码内保留第二份封闭元组或静默默认）；引擎 MUST 满足 Script Interface Contract（`shared/definitions/script-interface-definitions.md`：`-h`/`--help` 与 `--version` 零副作用回答，未声明选项含裸 `--` 之后在任何读取前非零退出）且 `scripts/python/script-interface-check.py` 零新增违规。
- **FR-008**: 解析/校验结果 MUST 使用封闭结果类别集（单一语义 owner 为 [[STR-001]]，机器值域 owner 为 [[STR-002]]）：`resolved`（时间解析为提交、路径为该提交树中的常规文件 blob、可选锚点唯一可解析、可选内容标识一致）；`invalid-locator`（定位符语法/转义/封闭值域违规：缺 `:` 或空时间/空路径、畸形或非封闭转义、未转义 `#`、未知锚点种类、缺 `=`、多个锚点、空锚点值、不被接受的时间表达式、仅含内容标识而无空间+时间组件的输入、`format` 收到的非规范时间组件与非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符））；`unsafe-path`（解码后不满足路径规范化/包含约束：绝对路径、前导 `/`、前导 `./`、`.`/`..` 段、空段、尾斜杠、反斜杠形态、NUL/控制字符等）；`revision-unresolvable`（时间组件无法唯一解析为提交：未知/歧义 ref 或缩写、完整 ID 长度与仓库对象格式不符、非提交对象类型、剥离 tag 后仍非 commit）；`path-absent`（该提交树无该路径）；`not-a-file`（路径存在但不是常规文件 blob：树、符号链接、gitlink 子模块）；`anchor-unresolvable`（锚点语法合法但无法唯一解析：非空锚点值不合种类判据（如行号非法/前导零、符号名非标识符）、行越界或空 blob 行号、标题/符号 0 或多次命中、二进制或非 UTF-8 blob（严格 UTF-8 解码失败或含 NUL））；`content-mismatch`（显式提供且格式合法的内容标识与解析出的 blob 不一致）；`object-missing`（仓库对象库缺少所需对象，如浅克隆/部分克隆）；`not-a-git-repo`（评估上下文不是可用的 Git 仓库或无法解析其顶级目录）；`unreadable`（仓库/文件/对象存储不可读）。任何非 `resolved` 类别 MUST 作为失败呈现，MUST NOT 伪造成功、静默降级为 `resolved` 或回退猜测；语法失败（`invalid-locator`/`unsafe-path`）与合法输入但不可解析（`revision-unresolvable`/`path-absent`/`not-a-file`/`anchor-unresolvable`/`content-mismatch`）MUST 可区分；畸形结构化输入封闭为 schema 级错误（非 JSON、非 JSON 对象、未知键、字段类型错误、缺必填字段，以及 `format` 携带 `content_identity`）；`resolve` 结构化输入仅提供内容标识而无空间+时间组件是具名例外，归 `invalid-locator`（退出 1），不归畸形结构化输入；畸形结构化输入与格式非法内容标识不走结果类别而按输入错误退出 2。
- **FR-009**: 引擎退出码 MUST 固定为三值语义且多值冲突时优先级为 `2` > `1` > `0`：`0` = 请求的全部操作成功（`check` 全部条目 `resolved`，或 `parse`/`format` 合法）；`1` = 至少一个输入产生定位符级失败结果（`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`；`format` 对非规范时间组件与非法锚点的拒绝落 `invalid-locator`、对非法路径的拒绝落 `unsafe-path`）；`2` = 用法/输入/环境错误（未声明选项、缺失或非法参数、畸形结构化输入（schema 级：非 JSON、非 JSON 对象、未知键、类型错误、缺必填字段，含 `format` 携带 `content_identity`）与格式非法内容标识（与畸形结构化输入区分，均不走结果类别；仅含内容标识而无空间+时间组件的结构化输入按 `invalid-locator` 退出 1，不属此类）、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）。存在未解析或失败项时 MUST NOT 退出 0；空输入集合（零条定位符）MUST 退出 2 且 MUST NOT 报告任何「已定位/成功」结果，不得输出 `resolved`；批量 `check` 结果 MUST 按输入顺序稳定输出并携带输入索引，重复定位符各自给出独立结果（去重不改变判定，输出顺序确定；任何按内容排序的清单按 UTF-8 字节序稳定排序）；环境/输入错误不得伪造逐项 `resolved`；对可变 ref 的解析反映调用时仓库状态并把归一化完整提交 ID 写入结果，返回后不再改变。
- **FR-010**: 时间语义 MUST 闭环：可接受时间输入封闭为 FR-006 所列变体并按 FR-006 的无仓库词法规则归入封闭输入类别（`full-commit` / `abbreviated-commit` / `mutable-ref`）；十六进制对象 ID MUST 为小写 ASCII，完整提交 ID 长度 MUST 与仓库对象格式一致（SHA-1 40 位、SHA-256 64 位），完整 ID 形状但长度与仓库对象格式不符判 `revision-unresolvable`，不回退解释为缩写或 ref；缩写提交形状（长度 ≥4、非 40/64 位小写十六进制）由 `resolve`/`check` 在仓库对象库中无唯一歧义地解析为提交（不短于仓库完整 ID 长度、歧义或不存在判 `revision-unresolvable`，不任取其一）；大写或混合大小写十六进制不属提交 ID 类，按 `mutable-ref` 候选解析（无同名 ref/tag 判 `revision-unresolvable`），`format` 拒绝为 `invalid-locator`；`resolve`/`check` MUST 将任一可接受输入归一化为完整小写提交对象 ID 并在结果中披露输入类别（`parse` 只做无仓库词法分类、不归一化）；annotated tag 剥离到其指向的提交（剥离链至提交），指向非 commit 对象（tree/blob）或剥离后仍非 commit 的 tag 判 `revision-unresolvable`；区间引用（`base..head`）、相对版本表达式（`~`、`^` 等）、reflog 选择符及其他 revision 表达式 MUST NOT 被接受为时间组件（按 `invalid-locator` 拒绝），既有区间语义归 diff/review 既有 owner；时间组件 MUST 解析为提交对象，非提交对象判 `revision-unresolvable`；路径目标 MUST 解析为该提交树中的常规文件 blob（mode 100644/100755），树/符号链接/gitlink 判 `not-a-file`；可变 ref 的解析在调用时对当前仓库状态解析一次并把归一化完整提交 ID 写入结果，返回后不再改变；写入时间冻结载体的时间组件 MUST 为完整提交对象 ID（不可变），可变 ref、缩写提交与任何非完整提交 ID 仅作查询/活解析输入且 MUST NOT 持久化为冻结锚点。
- **FR-011**: 仓库与历史状态 MUST 如实处理：解析永远针对解析出的提交对象的 Git 树/blob，不从文件系统或索引同路径读取内容，工作区状态只作观察披露、不改变解析结果；**工作区观察**封闭值及判据：`not-applicable` = 输入为不可变提交（完整或缩写提交 ID），或输入为可变 ref 但解析出的提交不等于当前仓库 `HEAD` 提交，或评估上下文为无工作树的仓库（如 bare）；仅当输入类别为可变 ref、解析出的提交等于当前 `HEAD` 提交且上下文有工作树时才计算以下三值：`absent` = 工作树中该路径无目录项（未检出、已删除或稀疏）；`clean` = 工作树该路径为常规文件、其字节内容等于解析提交 blob 字节、且索引以同一 blob 对象 ID 跟踪该路径（无暂存差异）；`dirty` = 其余情形（内容字节不同、索引对象不同或未跟踪、该路径在工作树为非普通文件、已暂存改动等）；未提交内容 MUST NOT 被声称为该提交内容，解析结果 MUST 永不读取工作树/索引内容作为解析来源；浅克隆/部分克隆缺少所需 commit/tree/blob 对象时判 `object-missing`（退出 1）且 MUST NOT fetch 或回退到工作树/HEAD/空结果；非 Git 目录/不可读仓库判 `not-a-git-repo` / `unreadable`（退出 2）；文件在版本间移动/重命名时只按指定提交树内精确路径匹配，MUST NOT 跟随重命名历史（缺失即 `path-absent`）；缩写/ref 歧义判 `revision-unresolvable`。
- **FR-012**: 路径规范化、安全与仓库上下文 MUST 可判定：路径 MUST 为仓库根相对 POSIX 路径；`:` 在第一个 `:` 之后是合法字面字符（见 FR-006），解码转义后校验并拒绝绝对路径、前导 `/`、前导 `./`、`.`/`..` 段、空段、尾斜杠、反斜杠形态、NUL 与控制字符（违者 `unsafe-path`，语法层即畸形则 `invalid-locator`）；MUST NOT 静默折叠大小写、不做 Unicode NFC/NFD 归一化、不做路径清理后继续，按提交树条目逐字节/逐组件精确匹配；路径匹配只经 Git 树对象（不遍历文件系统、不跟随符号链接），因此符号链接无法越界逃逸；子进程调用 MUST 使用 argv 数组而非 shell 插值；仓库上下文 MUST 由显式路径参数（工作目录或仓库根）提供并只对该显式路径执行只读 Git 仓库发现：MUST NOT 从引擎自身文件路径向上搜索、MUST NOT 搜索 `.specify/` 或任何祖先目录向上启发式（避免自匹配嵌套 worktree 或外层仓库）；嵌套 worktree 路径 MUST 解析为该 worktree 自身的 gitdir/HEAD/对象库而非外层仓库；上下文非 Git 仓库或顶级目录不可解析时判 `not-a-git-repo`；bare 仓库可作解析上下文，其工作区观察按 FR-011 记 `not-applicable`。

- **FR-013**: 活路径引用与时间冻结引用 MUST 被明确区分并各自约束，判据 MUST 可判定（判据与面类映射见 `### 采用分类判据与面类映射`）：**活路径引用**（指向当前 owner、当前定义或当前文件位置、预期随文件演化继续指向当前内容的引用）MUST 保持空间-only，MUST NOT 被要求、自动改写或追溯加上时间组件；**时间冻结引用**（对某一提交下文件或内容的声明，或载体为 dated 记录/评审/验证/checkpoint/状态脊/seal 回执/历史与会话记录等对过去状态的主张）MUST 组合空间与时间，且只能以两种形态之一表达——(a) 自包含规范定位符（或等价结构化字段）；(b) 上下文绑定形态：同一记录或同一明确限定的小节内存在唯一显式时间上下文（既有字段如 `REVIEW_BASE` / `REVIEW_HEAD`、`baseline_commit`、`stage_base_commit` / `spine_stage_base_commit`、`pinned_commit` 或 dated 记录显式提交字段），且该字段为不可变完整提交 ID（或其已归一化完整提交 ID），该范围内的路径按该提交解析；多提交记录（如 base/head 双区间、多提交范围或同时出现 base 与 head 字段）中单一记录级上下文不足以绑定，每个路径引用 MUST 显式绑定到对应提交（自包含规范定位符或逐引用显式提交字段/限定小节）；无显式时间上下文而暗示「当前 HEAD」「最新版本」「mtime」的写法 MUST NOT 被接受为时空定位；冻结记录 MUST NOT 持久化可变 ref、缩写提交或非完整提交 ID 作为时间锚点；内容标识可选且独立，不替代。
- **FR-014**: owner 文档 MUST 拥有框架面采用分类表（每行：面类、MUST / MAY / MUST NOT、判据、既有 owner 指针），并 MUST 与本节下方 `### 采用分类判据与面类映射` 的判据一致，至少覆盖：活交叉引用与链接（`shared/definitions/`、`shared/guidelines/`、`shared/workflow/`、docs 链接、`Source:` pointer、glossary、framework-map、instructions）；`path#Heading` pinning locator 与 pin-audit；`path:line`；技能引用；证据指针与 `evidenceRefs`；journal 指针；提交/区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE` / `REVIEW_HEAD`）；依赖版本 pin；seal 回执与 `pinned_commit`；状态脊与 checkpoint；评审与验证记录；feature 注册表/详情与 register 的 dated 记录；history / session / knowledge 记录；Anchor / Goal 定义；写入或核验冻结引用的命令/模板/技能/代理指令面。分类表 MUST NOT 与 FR-013 矛盾，MUST NOT 要求冻结活引用，也 MUST NOT 禁止对时间敏感面使用上下文绑定形态；既有指针前缀与文法（`path`、`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）保持原样，MUST NOT 重定义或发明第二套指针文法。
- **FR-015**: 既有载体与格式 MUST 保持兼容：`verification.md` 的 `baseline_commit` 与 SC 行、`review.md` 的 `REVIEW_BASE` / `REVIEW_HEAD`、状态脊 `stage_base_commit` / `spine_stage_base_commit`、seal `pinned_commit`、journal 的 `persistent:` / `runtime:` 指针文法与封闭 `pointer_kinds`、证据 `findings.json` 与 `evidenceRefs` 合同、feature 注册表列结构、history/memory 布局、docs `Source:` pointer 文法、pinning `path#Heading`、`path:line` 与技能引用语法 MUST NOT 被破坏性重定义或复制为第二套文法；它们 MAY 作为显式记录级时间上下文或自包含定位符的宿主，任何新增钩子 MUST 为最小加法并由 plan 实测（Fact Impact Sweep）确定；既有 `base..head` 区间语义与 review/acceptance 归属不变。
- **FR-016**: 写入或核验时间冻结引用的既有框架面 MUST 以指针方式接入本机制：相关共享 workflow/guideline、命令模板、技能与代理指令只需增补指向 [[STR-001]] 的指针（及在确定性校验适用处对引擎 [[STR-003]]/`check` 的引用），MUST NOT 复制 owner 判据或新增第二套说明；plan MUST 以实测 Fact Impact Sweep 确定需接线的最小既有面清单，接线集合 MUST 覆盖时间敏感载体族（评审/验证/证据/状态脊/checkpoint/seal/feature 注册 dated 记录/history-memory 记录）且 MUST NOT 触碰活引用面强加冻结；本特性 MUST NOT 新增 `/speckit.*` 命令、技能、守护进程或强制工作流门，引擎只作为只读解析/校验工具被既有流程或守卫采用。
- **FR-017**: 兼容与迁移 MUST 范围最小：既有纯路径引用、`path#Heading` locator、`path:line`、`evidenceRefs`、journal 指针、技能引用、`Source:` pointer、`base..head` / `REVIEW_*`、`stage_base_commit`、`pinned_commit` 全部继续有效且语义不变；MUST NOT 对既有 spec、docs、features、history、memory、evidence、journal 及 dated 记录做全仓重写或回溯回填；新义务只适用于新建或修改的内容；模板/指令接线更新后使未来输出自然合规；既有守卫断言 MUST NOT 被削弱，必要断言更新须在同一改动中完成并披露。
- **FR-018**: 复用-first 落点与零第二机制 MUST 成立：全部新增落点恰为一个概念 owner 文档（[[STR-001]]，框架源 + 镜像）、一份最小声明事实（[[STR-002]]）、一个只读确定性引擎（[[STR-003]]）、既有面的最小指针接线、`framework-map.md` 登记行与守卫；MUST NOT 新增第二套存储、注册表、数据库、常驻服务、调度器、队列、缓存、持久索引/账本或第三方运行时依赖；MUST NOT 联网、自动 fetch、修改 Git 历史或 push；MUST NOT 新增 `/speckit.*` 命令或技能；MUST NOT 改变既有 pinning 方法论、pin-audit、证据引擎、技能引用、feedback/wrap-up、SDD 阶段链、observer/journal 等机制语义（仅允许最小、可兼容的指针式接线）；不得创建未登记目录或未忽略临时文件。
- **FR-019**: 引擎使用的封闭机器值域 MUST 由声明层单一拥有：最小声明事实 [[STR-002]]（`shared/declarations/facts/path-time-positioning.yaml`；封闭值域至少含锚点种类、结果类别、时间输入类别与规范形态 token）MUST 在 `shared/declarations/contract.yaml` 的 append-only 事实登记块登记，按声明层 schema（必填键 `fact` / `kind` / `statement` / `consumers` / `former_carriers`）经 `scripts/python/declaration_reader.py` 读取；引擎 MUST NOT 在代码内保留第二份封闭元组（启动时从事实读取并与自身条件表比对，失配、缺失或损坏 MUST 作为输入错误退出 2，绝不静默默认或返回成功）；精确键名、文件切分与 schema 细节归 plan（Q-01），但语义 owner 始终为 [[STR-001]] 与 [[STR-002]]。
- **FR-020**: 既有 owner 边界 MUST 保持：pinning 方法论与 `path#Heading` locator 归 `shared/definitions/pinning-definitions.md` 与 `pin-audit.py`（不改其语法、4 份事实或 finding 集）；技能引用归 `skill-reference-definitions.md`；证据层归 `evidence-step.md` / `evidence-contract.md` / `evidence-utils.py`；journal 指针归 `journal-format.yaml` / `journal-utils.py`；seal 归 `seal-utils.py`；docs pointer 归 `documentation-model.md` 的 `Source:` pointer grammar；`path:line` 归 `checklist-methodology.md`；feedback/wrap-up 引擎与纪律（`feedback-utils.py` / `run-determination.py` / `exec-quant.py` 及 `feedback-step.md`）归既有 feedback owner；SDD 阶段链与状态脊归 `skills/external/sdd-loop-driver/references/{state-awareness,stage-prompts}.md` 与驱动脚本；observer/journal 归既有 096 owner；上述 owner 自身 MUST NOT 被重定义或复述，名称、节锚与语义 MUST 保持不变，仅允许最小 additive 指针句并在同一改动中同步镜像与守卫（文件名与节锚不变）。
- **FR-021**: 确定性守卫与不回归 MUST 成立：新增 contract/unit 守卫 MUST 覆盖 owner 文档（定义、组件、活/冻结区分、相邻边界表、采用分类表）、文法与转义与往返夹具（含 `@`/`#`/`:`/空格/Unicode、`%25`/`%23` 封闭转义闭集、非法/小写/其他 `%XX` 与孤立 `%`、首冒号切分与路径内 `:`）、内容锚点夹具（line 边界/空 blob/前导零、heading 与 `path#Heading`/pin-audit 同源唯一命中、symbol ASCII 标识符整词唯一、空锚点值 `invalid-locator` vs 非法非空值 `anchor-unresolvable`、二进制/NUL/非 UTF-8）、引擎（`parse`/`format`/`resolve`/`check`、全部封闭结果类别与红绿夹具、`format` 拒绝缩写/可变 ref/大写十六进制/非法锚点、退出码 0/1/2 与优先级、批量输入序/重复项/空输入退出 2、双跑确定性、只读零写盘、`-h`/`--help`/`--version`、未声明选项、事实缺失/损坏/失配退出 2）、仓库与路径情形（非 Git、显式仓库上下文与嵌套 worktree 不误匹配、浅克隆缺对象、脏工作区四值观察 `clean`/`dirty`/`absent`/`not-applicable`、重命名不跟随、大小写/Unicode、路径越界）、声明事实登记与漂移、既有面接线与镜像一致；每类检查 MUST 带红 fixture 与绿 fixture，并至少做一次变异演练使至少一条具名守卫转红；全部测试经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行；既有相邻守卫（pinning/evidence/journal/skill-reference/doc-consistency/seal/feedback/wrap-up 等）不得削弱；相对 implement 起点冻结失败名基线的 `comm -13` MUST 为空；新增引擎在 `script-interface-check.py` 下零新增违规。
- **FR-022**: 文档、双身份与术语 MUST 一致：[[STR-001]] 的框架源（`shared/definitions/`）与运行时镜像（`.specify/shared/definitions/`）MUST 逐字节一致且经 `scripts/python/sync-mirrors.py` 生成（不手改镜像）；`shared/definitions/framework-map.md` MUST 以指针行登记 owner 文档、声明事实与引擎（路径可解析、客户端中性）；docs-sync 评估按既有流程执行；术语按 glossary 协议以双语（`Path-Time Positioning（文件路径的时空定位）`）在 implement 收尾以 `origin=auto` / `status=proposed` 提案登记并指向 owner（unattended 下无用户确认，不使用 `user`/`confirmed`；不得与 Pinning / Anchor / History / Memory 等既有词条合并同义），不复制其闭集；新增规范正文遵守 Bilingual Expression、User-Facing Comprehension 与 Closed-Set Claims；除非 plan 有证据表明必要并同步更新既有字节/节计数守卫，否则不新增常驻 instructions 节。
- **FR-023**: requirements 阶段 MUST 落盘并留痕（只做本阶段）：就地填写的 `.specify/specs/135-path-time-positioning/requirements.md`（声明行 `**Flow Class**: execution` / `**Flow Type**: -`）；质量清单 `.specify/specs/135-path-time-positioning/checklists/requirements.md`（检查计数由校验器复跑读取）；`.specify/features.md` 新增 135 行（Status `Draft`）并把 `**Total Features**` 127 → 128、同步必要表头与 Last Updated，且不修改其他 Feature 行；新建 `.specify/features/135-path-time-positioning.md`（Status `Draft`）；`test-evidence/` 含 `flow-class-lookup.txt`、`requirements-validator.txt`、`pre-analyze.txt`、`measurements-2026-12-22.txt`、`candidate-binding.txt`、`requirements.jsonl`（E3 `stage-status` 行，docs-only `not-run-docs-only`）与 `verbatim-check.txt`；本阶段 MUST NOT 实现引擎/声明事实/模板接线/测试，MUST NOT 触碰他线 worktree/状态脊、既有 spec 目录、主仓脏文件；只提交本特性产物且不 push。**clarify 阶段（Mode A，2026-12-22）**MUST 在 `## Clarifications` 追加 `### Session 2026-12-22` 裁决（append-only）、同步受影响 FR/SC/Assumptions/Open Questions 与 `checklists/requirements.md`、落 `test-evidence/` 的 `clarify-binding-rescan.txt`、`clarify-taxonomy-scan.txt`、`clarify-gates.txt`、`clarify.jsonl`（E3 docs-only `not-run-docs-only`），只更新 Feature 135 详情与索引 135 行 Last Updated（Status 保持 `Draft`，不迁移），不改 `**Input**`、不实现引擎/声明事实/模板接线/测试、不触碰他线与脏文件、不 push。

### 相邻概念边界判定（FR-004 的展开；逐行可判定，owner 指针为准）

| 相邻概念 | 是否时空定位 | 可判定判据 | 既有 owner 指针 |
|----------|--------------|------------|-----------------|
| 普通文件路径 / Markdown 链接 / docs `Source:` pointer | 否（活路径引用） | 空间-only、无时间组件，指向当前 owner 或当前位置 | `docs/concepts/documentation-model.md` § Source Pointer Grammar；`shared/guidelines/one-source-of-truth.md` |
| `path#Heading` pinning locator | 否（空间-only 活定位符） | 路径 + 标题锚点，无时间组件；pin-audit 只解析声明 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` | 否（空间-only 活引用） | 路径 + 行号，校验文件存在与行范围，无时间 | `shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用（bare / slash / at / `skill:` / 路径） | 否 | 技能名/路径归一化到技能或命令面，非文件内容定位 | `shared/definitions/skill-reference-definitions.md` |
| 证据指针 / `evidenceRefs` | 否（可作时间敏感载体取值） | 仓库相对路径或不可逆哈希，无时间；需要时间时用本机制组合 | `skills/internal/collect-evidence/references/evidence-contract.md` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 否（单组件指针文法） | `persistent:commit:<sha>` 只时间、路径指针只空间；并列出现不等于组合定位符；journal 文法不变 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| `commit:<sha>` / `base..head` / `REVIEW_BASE` / `REVIEW_HEAD` | 否（时间-only 或区间） | 标识版本或区间，不指向具体路径/内容；区间不接受为时间组件，可作记录级上下文 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| 依赖版本 pin（`pyproject.toml`） | 否 | 工具/依赖版本约束，非内容定位 | `pyproject.toml` |
| seal `pinned_commit` | 否（时间-only 字段） | 封装回执的提交身份（40 字符小写 hex），可作记录级时间上下文 | `scripts/python/seal-utils.py` |
| 状态脊 `stage_base_commit` / `spine_stage_base_commit` | 否（记录级时间字段） | 阶段基线提交 ID，可作上下文绑定 | `skills/external/sdd-loop-driver/references/state-awareness.md`；`scripts/python/loop-state.py` |
| Anchor / Goal 定义 | 否（活撰写定义） | `.specify/anchoring/`、`.specify/goals/` 的活档案；引用为活路径 | `shared/definitions/anchor-definitions.md`；`shared/definitions/goal-definitions.md` |
| `git rev-parse` / `git show <rev>:<path>` / `git blame` | 否（既有 git 用法） | 既有查询操作，语义不变；引擎只复用同类只读对象查询 | git 本身；既有脚本如 `scripts/python/doc-consistency-check.py` |
| 内容标识 / 内容摘要 | 否（独立可选组件） | 只校验内容一致性，无路径/时间定位，不能单独或替代定位 | 本 owner（FR-005） |

### 采用分类判据与面类映射（FR-013、FR-014 的展开；逐面类可判定）

**判据（判定顺序固定）**：① 若引用意在指向**当前 owner / 当前定义 / 当前文件位置**，并预期随文件演化继续指向当前内容 → **活路径引用**，MUST 保持空间-only，MUST NOT 被要求、自动改写或追溯冻结；② 若引用陈述的是**某一 Git 版本下文件内容或过去状态**（dated 记录、评审/验证/checkpoint/状态脊/seal/历史等载体中的内容主张）→ **时间冻结引用**，MUST 组合空间与时间（自包含规范定位符，或同记录/同一明确限定小节内唯一显式不可变/已归一化提交上下文，或逐引用显式提交绑定）；③ 混合载体（如 feature 注册表行/详情同时含当前字段与 dated 注记）按字段/行分别归类——当前态字段是活路径引用，dated 注记中的内容主张是时间冻结引用；④ 没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为时空定位。检验问句：若目标文件在后续提交发生变化，该陈述是否仍在陈述旧内容？是 → 时间冻结；否（应继续指向当前内容）→ 活路径。

| 面类 | 分类 | 可判定判据 | 义务（MUST / MAY / MUST NOT） | 既有 owner / 指针 |
|------|------|------------|-------------------------------|--------------------|
| `shared/definitions/`、`shared/guidelines/`、`shared/workflow/`、`shared/patterns/`、`shared/declarations/`、glossary、framework-map、instructions 的交叉引用 | 活路径引用 | 指向当前 owner/节锚，应随原文演化 | MUST 空间-only；MUST NOT 被冻结/自动改写；仅在明确引用历史内容时 MAY 以时间冻结形态出现 | `shared/guidelines/one-source-of-truth.md`；FR-004 边界表 |
| docs 链接与 `Source:` pointer grammar | 活路径引用 | 路径 + 可选 `#anchor`，无时间，指当前 owner | MUST 保持无时间；MUST NOT 重定义 `Source:` 文法；历史内容主张改用本机制 | `docs/concepts/documentation-model.md` § Source Pointer Grammar |
| `path#Heading` pinning locator 与 pin 声明 / pin-audit | 活路径引用（空间-only locator） | 无时间组件；pin-audit 只解析活载体 | MUST 保持原语法/语义/4 份事实与 finding 集；MUST NOT 追加时间或用本机制重写；不作为时空定位符 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` 文件行引用 | 活路径引用 | 路径 + 行号，无时间；嵌在 dated 冻结记录中时由该记录上下文绑定 | MUST 保持既有校验与语义；MUST NOT 重定义；作为冻结主张时按 FR-013 绑定时间 | `shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用 | 活路径/名称归一化引用 | 归一化到技能或命令面，不定位文件内容 | MUST 按既有语法归一化；MUST NOT 被视为时空定位或改成冻结形态 | `shared/definitions/skill-reference-definitions.md` |
| 证据 `findings.json` / `evidenceRefs` 与 test-evidence dated 记录 | 混合：合同字段为活指针；dated 证据的内容主张为时间冻结 | `evidenceRefs` 为仓库相对路径或不可逆哈希；记录对某提交内容的断言属 dated record | 合同形状 MUST 不变；dated 证据声明某版本内容时 MUST 以自包含定位符或同记录显式提交上下文绑定；MUST NOT 回溯改写旧证据 | `skills/internal/collect-evidence/references/evidence-contract.md`；`scripts/python/evidence-utils.py` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 现有单组件指针文法不变；journal 为 dated 记录 | `persistent:commit:<sha>` 时间-only、路径指针空间-only；并列不等于组合新定位符 | MUST 保持既有指针文法与 `pointer_kinds`；journal 中的文件内容主张 MUST 以自包含定位符或该记录/条目显式提交上下文绑定；MUST NOT 重定义 journal 文法 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| 评审记录 `review.md`（`REVIEW_BASE`/`REVIEW_HEAD`）、验证记录 `verification.md`（`baseline_commit`）、checkpoint（`checkpoints/*.md`）、状态脊（`stage_base_commit`/`spine_stage_base_commit`）、seal 回执（`pinned_commit`） | 时间冻结引用（dated 记录载体） | 对某一提交下内容/状态的主张；字段为记录级显式时间上下文 | MUST 使其路径内容主张绑定到该记录唯一不可变/已归一化提交上下文或自包含规范定位符；多提交（base+head）记录 MUST 逐路径绑定对应提交；MUST NOT 把可变 ref/缩写写入冻结锚点；既有字段/格式不变 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`state-awareness.md`；`scripts/python/loop-state.py`；`scripts/python/seal-utils.py` |
| feature 注册表/详情、register 的 dated 记录与 Status Tracking 行 | 混合：当前态字段活引用；dated 记录内容主张时间冻结 | 当前 Spec Path/详情链接/owner 指针是活引用；dated 行对过去内容的主张属 dated record | 当前态字段 MUST 保持活引用；新建/修改的 dated 内容主张 MUST 按 FR-013 绑定时间；MUST NOT 回溯改写既有 dated 行 | `.specify/features.md`；`.specify/features/<ID>.md`；`shared/workflow/feature-integration.md` |
| history / session / knowledge / memory 记录 | 时间冻结引用（dated 记录） | 记录过往会话/知识/决策时对文件内容的引用 | 新建/修改的内容主张 MUST 自包含定位符或同记录显式提交上下文；布局/文法 MUST 不变；MUST NOT 回溯重写 | `.specify/history/`、`.specify/session/`、`.specify/knowledge/` |
| Anchor / Goal 定义（`.specify/anchoring/`、`.specify/goals/`） | 活路径引用 | 活撰写定义，引用当前档案 | MUST 保持活路径引用；MUST NOT 被强制冻结 | `shared/definitions/anchor-definitions.md`；`goal-definitions.md` |
| 依赖版本 pin（`pyproject.toml` 等） | 非时空定位（版本约束） | 工具/依赖版本，不是文件内容定位 | MUST NOT 被当作路径时空定位符或要求时间组件 | `pyproject.toml` |
| 提交与区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE`/`REVIEW_HEAD`） | 时间-only 身份或区间引用 | 只标识提交/区间，不指向具体路径内容；不可变提交可作记录级上下文；区间不是单文件时间组件 | MUST 保留既有 diff/review 语义；区间 MUST NOT 作为本机制时间组件（`invalid-locator`）；可作同记录上下文（FR-013） | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| commands / templates / skills / agents 指令面 | 活指令文本 | 引用 owner/路径应始终指向当前规范 | MUST 保持自身路径引用为活引用；写入/核验冻结引用的指令 MUST 以指针引用 [[STR-001]]（适用处引用引擎 [[STR-003]]/`check`），MUST NOT 复制 owner 判据或强制冻结活引用 | 模板/技能/代理 owner；FR-016 |

**兼容约束**：既有指针前缀与文法（`path`、`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）MUST 保持原样、MUST NOT 被重定义或复制为第二套文法；新义务只适用于新建或修改的内容，不回溯回填（FR-015、FR-017）。

### 显式排除项（Out of Scope）

- **不新增第二套机制**：不新增存储、注册表、数据库、常驻服务、调度器、队列、缓存、持久索引/账本、运行时平台或第三方依赖（FR-018）。
- **不联网、不改历史**：不访问网络、不自动 fetch、不修改 Git 历史、不 push（FR-007、FR-018）。
- **不新增命令/技能/门禁**：不新增 `/speckit.*` 命令或技能、不加守护进程、不设新的强制工作流门；引擎是被显式调用的只读解析/校验工具（FR-016、FR-018）。
- **不回溯重写**：不重写或回填既有 spec、docs、features、history、memory、evidence、journal 与 dated 记录（FR-017）。
- **不改变既有语义**：不改变 `path#Heading` locator、pin-audit、证据合同、journal 文法、技能引用、docs `Source:` pointer、`path:line`、seal `pinned_commit`、`base..head`/`REVIEW_*`、`stage_base_commit` 的语义与格式（FR-010、FR-015、FR-020）。
- **不做过度时间语义**：不接受区间/相对 revision 表达式作为单文件时间组件；不跟随重命名历史；不做 `git blame` 语义；不做语言特定符号解析；不以 mtime 或「最新 HEAD」作时间定位（FR-005、FR-010、FR-011）。
- **不强迫冻结活路径**：活引用（owner 指针、docs 链接、pin locator、技能引用等）不被强制添加时间组件（FR-013）。
- **内容标识非定位**：内容哈希不替代空间+时间组件，不从哈希反推路径或内容位置（FR-005）。
- **requirements 阶段不实现**：本阶段不实现引擎、声明事实、模板接线或测试，不触碰他线与既有 spec（FR-023）。

### Key Entities *(include if requirement involves data)*

- **Path-Time Positioning（时空定位）**：空间组件 + 时间组件的组合标识；可带可选内容锚点；持有规范文本形态与结构化等价形态（FR-003、FR-006）。
- **Spatial Component（空间组件）**：仓库根相对 POSIX 文件路径（+ 可选内容锚点）；不含仓库身份（FR-003、FR-006）。
- **Temporal Component（时间组件）**：Git 版本输入（完整/缩写提交、tag、branch、`HEAD`），解析后归一化为完整提交对象 ID 并披露输入类别（FR-006、FR-010）。
- **Content Anchor（内容锚点）**：`line` / `heading` / `symbol` 封闭种类与值；可选且至多一个；解析失败记 `anchor-unresolvable`（FR-005）。
- **Content Identity（内容标识）**：可选独立 Git blob 对象 ID，仅用于内容一致性校验，不参与定位、不替代空间/时间组件（FR-005）。
- **Resolution Result（解析结果）**：封闭结果类别之一 + 归一化提交 ID + 文件 blob ID + 锚点解析位置（如有）+ 时间输入类别 + 工作区观察（如适用）（FR-008、FR-009、FR-010、FR-011）。
- **Live Path Reference / Time-Frozen Reference（活路径引用 / 时间冻结引用）**：两类引用及其采用边界；后者须自包含规范定位符或同记录显式时间上下文（FR-013、FR-014）。
- **Surface Adoption Row（采用分类行）**：owner 文档采用分类表的一行：面类、MUST/MAY/MUST NOT、判据、既有 owner 指针（FR-014）。

## Assumptions

- **A-01 委托原文与语言**：派发简报 §1.1 的用户委托原文及其语言为 canonical；`**Input**` 逐字承载（FR-001），114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`；FR/SC 是可判定解读而非替代；无静默丢弃，所有裁决在本文与 Clarifications 留痕。
- **A-02 类别判定（execution）**：交付物包含机器执行的规范载体（owner 文档 + 声明事实 + 只读引擎 + 采用接线 + 守卫测试），验收由确定性引擎退出码/结果类别、夹具与守卫判定而非仅靠读者理解，按 `flow-class-definitions.md` § 判据判为 `execution`；`**Flow Type**` 写 `-`。
- **A-03 固定身份与候选绑定**：Feature ID `135`、slug `path-time-positioning`、spec 目录 `.specify/specs/135-path-time-positioning` 为派发固定身份；requirements 阶段按简报建立独立 Feature 135 行与详情（`Draft`，`Total Features` 127 → 128），并记录候选扫描事实（120 / 132 / 083 / 038 / 096 / 099 / 058 / 124 / 105 / 123 / 129 均不拥有本范围）；clarify 2026-12-22 已按 reuse-first 门复扫（128 数据行 / 119 详情文件 / 主题关键词仅自身与两处无关命中 / 保留标识符 0 命中 / 无同主题 sibling 先例）并裁定**保留独立 Feature 135、`Draft` 不迁移、不改绑**（Q-03 resolved；读数见 `test-evidence/clarify-binding-rescan.txt`）。
- **A-04 术语与保留标识符**：规范双语术语取 `Path-Time Positioning（文件路径的时空定位）`（别名 spatiotemporal positioning / 时空定位 / path-time locator）；在框架源树检索无同名概念或冲突标识符（`path-time` / `spatiotemporal` / `时空定位` 0 命中，observer instance 文件除外），故 owner 文档 [[STR-001]]、声明事实 [[STR-002]]、引擎 [[STR-003]] 路径可用；clarify 2026-12-22 确认单一概念名与别名不变、不另造第二套概念名或第二 owner，术语登记落点与 `origin`/`status` 见 A-16/Q-04；plan 可细化 CLI 旗标、输出 JSON 键名与事实内部键名。
- **A-05 规范形态与转义裁决**：规范文本形态取 `<完整提交对象ID>:<仓库根相对路径>[#<锚点>]`；以**第一个 `:`** 切分时间组件与路径短语（时间组件非空且不含 `:`；路径中的 `:`、`@`、空格、Unicode 为合法字面数据，不需转义）；路径与锚点短语以第一个未转义 `#` 分隔（至多一个锚点），锚点短语以第一个 `=` 切分种类与值（值内 `=` 为字面数据）；锚点语法取 `#line=<n>` / `#heading=<text>` / `#symbol=<name>`；**封闭转义字符集恰为 `%` → `%25`、`#` → `%23`（大写十六进制）**，`%` 与 `#` 在路径和锚点值中都必须如此编码，其他 `%XX`、孤立 `%`、小写十六进制与未转义 `#` 一律 `invalid-locator` 且不静默规范化；解码顺序按 FR-006 固定为切分→解码→路径安全校验→锚点判定；结构化等价字段形态并存（必填时间+路径、可选锚点、可选独立内容标识；`resolve` 仅含内容标识缺时间/路径为 `invalid-locator` 具名例外、不归畸形结构化输入）；内容标识不入规范文本定位语法、不参与 `parse(format(x)) == x`；`parse(format(x)) == x` 的 `x` 限规范结构化位置值（完整小写提交 ID、合法解码路径、规范锚点，不含内容标识），`format` 只接受规范时间组件并拒绝缩写/可变 ref/大写十六进制与非规范/非法锚点（`invalid-locator`）、非法路径（`unsafe-path`）；既有 `path#Heading` pinning locator 保持原语法与行为兼容。精确 token 正则与 CLI 呈现仍归 plan（Q-01）。
- **A-06 时间值域裁决**：可接受时间输入取完整小写十六进制提交 ID（SHA-1 40 位、SHA-256 64 位）、缩写提交形状（长度 ≥4 且非 40/64 位小写十六进制）、tag、branch、`HEAD`；`parse` 无仓库词法类别为 `full-commit`（40/64 位小写 hex）/`abbreviated-commit`（≥4 位非 40/64 位小写 hex）/`mutable-ref`（其余可接受输入，含大写/混合大小写十六进制），归一化只在 `resolve`/`check`；大写/混合大小写十六进制不属提交 ID 类，按 `mutable-ref` 候选解析（无同名 ref 判 `revision-unresolvable`），`format` 拒绝为 `invalid-locator`；规范/冻结形态一律完整小写提交对象 ID；完整 ID 长度与仓库对象格式不符、缩写形状不短于仓库完整 ID 长度、缩写歧义、ref 不存在或非 commit 对象判 `revision-unresolvable`；annotated tag 剥离链到提交，剥离后仍非 commit 判 `revision-unresolvable`；区间（`base..head`）与相对表达式（`~`、`^`、reflog 等）按 `invalid-locator` 拒绝；可变 ref 在调用时对当前仓库状态解析一次、归一化完整提交 ID 写入结果且返回后不再改变，可变 ref/缩写提交/non-full ID 不得持久化为冻结锚点；不自动 fetch。
- **A-07 内容锚点裁决**：封闭种类为 `line` / `heading` / `symbol`，每定位符至多一个；空锚点值/缺 `=`/未知种类/多锚点/未转义 `#` 为 `invalid-locator`，非空但不合种类判据或无法唯一命中为 `anchor-unresolvable`；`line` 为无符号无前导零 ASCII 十进制 1-based 正整数，blob 按 LF 切行（末尾换行不增空行、空 blob 行数 0），非法值/越界/空 blob 记 `anchor-unresolvable`；`heading` 匹配与既有 `path#Heading` 同源（`pinning-definitions.md` § 定位符；`pin-audit.py::_heading_texts`：行首 `#` 运行加空白后的标题文本去首尾空白后逐字相等、区分大小写、不做 Unicode 归一化、全 blob 恰命中一次），0/多次命中记 `anchor-unresolvable`；`symbol` 须为 ASCII 标识符 `[A-Za-z_][A-Za-z0-9_]*`，按最大连续 `[A-Za-z0-9_]` 片段整词字面匹配（全文含注释/字符串计数恰 1），不做语言语义解析；二进制或非 UTF-8 = 严格 UTF-8 解码失败或含 NUL，带锚点记 `anchor-unresolvable`，无锚点仍可回报 blob ID。
- **A-08 内容标识裁决**：内容标识是可选独立组件，取 Git blob 对象 ID（完整小写十六进制，长度随仓库对象格式）；不写入规范文本定位符、不参与 `parse(format(x)) == x` 比较、不替代空间/时间组件；结构化输入只给内容标识而无空间+时间组件按 `invalid-locator` 拒绝（畸形结构化输入的具名例外，不归 schema 级畸形）；仅在显式提供且格式合法时比对解析出的 blob，不匹配判 `content-mismatch`；格式非法的内容标识属结构化输入错误（退出 2）；未提供时不做任何内容一致声称。
- **A-09 引擎与声明层裁决**：需要一个正式只读确定性引擎 [[STR-003]]，动作封闭为 `parse` / `format` / `resolve` / `check`：`parse` 校验语法/分段/转义/路径安全但不访问仓库、不判可解析性；`parse` 按 FR-006 无仓库词法规则分类、不归一化；`format` 只接受规范位置值并拒绝非规范时间组件/非法锚点（`invalid-locator`）与非法路径（`unsafe-path`）退出 1 或畸形结构化输入（schema 级封闭边界，退出 2；仅含内容标识缺时间/路径按 `invalid-locator` 退出 1 的具名例外不属畸形）；`resolve`/`check` 使用显式仓库上下文、归一化完整提交 ID 并输出封闭结果；结果类别与退出码 0/1/2（优先级 2>1>0）见 FR-008/FR-009，空输入集合退出 2、批量输入序稳定且重复项各自独立；封闭机器值域落最小声明事实 [[STR-002]] 并登记 `shared/declarations/contract.yaml`，经 `declaration_reader.py` 读取，缺/坏/失配退出 2、无第二份封闭元组；计划阶段可细化 CLI 旗标、输出 JSON schema 与事实键集（Q-01），但语义与结果类别固定在本规格。
- **A-10 仓库状态裁决**：解析永远基于 Git 对象库（提交树/blob），不读工作树/索引内容；工作区观察封闭值 `not-applicable` / `clean` / `dirty` / `absent`：仅当输入为可变 ref、解析出的提交等于当前 `HEAD` 提交且上下文有工作树时计算——`clean` = 工作树常规文件字节等于解析 blob 且索引以同一 blob ID 跟踪，`dirty` = 其它差异/暂存/未跟踪/非普通文件，`absent` = 工作树无该路径目录项；不可变提交输入、可变 ref 解析结果不等于 HEAD、bare 仓库记 `not-applicable`；浅克隆缺失对象判 `object-missing`（退出 1），不 fetch、不回退；非 Git/不可读判 `not-a-git-repo`/`unreadable`（退出 2）；重命名不跟随；大小写与 Unicode 精确匹配不做折叠/归一化；仓库上下文只取显式路径参数并用只读 Git 发现解析，禁止从引擎自身路径或 `.specify/` 祖先搜索自定位/自匹配嵌套 worktree，嵌套 worktree 解析为其自身 gitdir/HEAD/对象库。
- **A-11 采用边界裁决**：按固定判据区分活路径引用与时间冻结引用（检验问句：文件后续变化后该陈述是否仍在陈述旧内容？是→冻结，否→活路径；混合载体按字段/行分别归类）：活路径引用（docs 链接、`Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用、glossary、framework-map、owner 交叉引用、instructions、Anchor/Goal 定义、commands/templates/skills/agents 指令面中的当前路径引用）保持空间-only，不被强迫冻结；时间冻结引用（评审/验证/证据 dated 记录/状态脊/checkpoint/seal 回执/feature 注册 dated 注记/history-session-knowledge 记录/dated 证据）须自包含规范定位符或使用同记录/同一限定小节唯一显式不可变或已归一化提交上下文，多提交（base+head）记录逐路径绑定对应提交；既有指针文法（`path#Heading`、`path:line`、`evidenceRefs`、journal `persistent:`/`runtime:`、`commit:<sha>`、`Source:` pointer、技能引用）与载体格式不变、不重定义、不造第二套文法。
- **A-12 复用-first 落点与接线范围**：落点恰为单一 owner 文档 [[STR-001]]（框架源 + `.specify/shared/` 镜像）、最小声明事实 [[STR-002]]（+ 镜像、`contract.yaml` append-only 登记、经 `declaration_reader.py` 读取）、只读引擎 [[STR-003]]（+ `.specify/scripts/python/` 镜像）、既有面最小 additive 指针接线、`framework-map.md` 登记行、glossary 指针提案与守卫测试；不新增第二套存储/注册表/数据库/服务/调度器/队列/缓存/索引/依赖，不新增 `/speckit.*` 命令或技能；既有 owner（pinning/pin-audit、evidence、journal、seal、skill-reference、docs pointer、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer/journal）语义与格式不变；精确接线集合由 plan 的 Fact Impact Sweep 实测确定（Q-02）；不新增常驻 instructions 节（除非 plan 有证据并同步守卫）。
- **A-13 兼容与迁移裁决**：不对既有 spec/docs/features/history/memory/evidence/journal/dated 记录做回溯重写；既有纯路径、`path#Heading`、`path:line`、`evidenceRefs`、journal 指针、技能引用、`Source:` pointer、`base..head`/`REVIEW_*`、`pinned_commit`、`stage_base_commit` 全部保持有效且语义不变；新义务只约束新写或改动的内容；模板/指令更新后使未来输出合规。
- **A-14 安全与路径规范化裁决**：路径解码后校验并拒绝绝对路径、前导 `/`、`.`/`..`、空段、尾斜杠、反斜杠形态、NUL/控制字符；`:`（第一个 `:` 之后）、`@`、空格、Unicode 合法字面保留，仅 `%`/`#` 以 `%25`/`%23` 大写转义；路径匹配只经 Git 树对象（不遍历文件系统、不跟符号链接）；子进程使用 argv 数组无 shell 插值；只读 Git 查询；仓库上下文必须显式提供（不依赖引擎自身路径或祖先 `.specify/` 搜索），嵌套 worktree 不误匹配外层仓库。
- **A-15 测试与基线裁决**：新增守卫经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行；覆盖 owner 文档/文法与封闭转义/锚点语义与错误分区/引擎动作与退出码与只读确定性/格式拒绝与往返/仓库状态与工作区观察四值/路径安全与显式仓库上下文/事实登记与接线镜像；每类检查有红/绿 fixture；至少一次变异演练；失败名相对冻结基线 `comm -13` 为空；`script-interface-check.py` 对新增引擎零新增违规；既有相邻守卫不削弱。
- **A-16 文档、双身份与术语裁决**：owner 文档改框架源后经 `sync-mirrors.py` 生成 `.specify/shared/` 镜像（不手改）；`framework-map.md` 登记 owner 文档、事实与引擎；术语 `Path-Time Positioning（文件路径的时空定位）` 按 glossary 协议在 implement 收尾以 `origin=auto` / `status=proposed` 提案登记并指向 [[STR-001]]（unattended 无用户确认，不使用 `user`/`confirmed`；不与既有词条合并同义），不复制闭集；docs-sync 评估按既有流程；双语表述、用户可理解性与封闭清单声明纪律适用。
- **A-17 阶段边界裁决**：requirements 阶段只产 requirements、checklist、Feature 135 Draft 注册与 test-evidence；clarify 阶段（Mode A，2026-12-22）只追加 `## Clarifications` 并同步受影响 FR/SC/Assumptions/Open Questions、更新 `checklists/requirements.md`、落 `test-evidence/clarify*.txt|jsonl`、更新 Feature 135 详情与索引 135 行 Last Updated（Status 保持 `Draft`，不迁移）；两阶段均不实现引擎/声明事实/模板/测试，不改框架源与其他线/既有 spec，不改 `**Input**`；只提交本特性产物、不 push、不提交/不还原既有脏文件；测试预算记为 docs-only `not-run-docs-only`（`clarify.jsonl` stage_base=`b598bbfe57bec6629b0bcb38420e874657713e1d`）。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 概念 owner 文档与既有面指针接线（[[STR-001]] 及最小修订面） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 定义/组成/活冻结区分/相邻边界表/采用分类表成文；既有 owner 仅指针与最小边界修订，无第二定义点（SC-001、SC-005、SC-006） | FR-002, FR-003, FR-004, FR-005, FR-006, FR-013, FR-014, FR-020 | EP-006 |
| RS-002 | 声明事实与只读确定性引擎（[[STR-002]]、[[STR-003]]） | in-scope | 本特性 | 不适用（仓内事实与只读引擎交付） | — | 动作/结果类别/退出码/只读确定性/时间与仓库状态/路径安全逐项由守卫与夹具验证（SC-002、SC-003、SC-004） | FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-019 | EP-001, EP-003 |
| RS-003 | 作者/消费面接线、文档与分发一致（框架地图、glossary 提案、模板/技能/指令面指针、镜像投影） | in-scope | 本特性 | 不适用（仓内接线与文档交付） | — | 接线指针-only 且覆盖时间敏感面、既有载体兼容、镜像零漂移与 framework-map 可解析（SC-006、SC-009） | FR-015, FR-016, FR-017, FR-022 | EP-004, EP-006 |
| RS-004 | 确定性守卫与测试模块（`tests/`） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 红/绿夹具、变异演练、只读/确定性断言与既有相邻守卫不回退逐项成立（SC-008） | FR-021 | EP-005 |
| RS-005 | CPython 与 pytest 运行器（守卫收集、执行与基线比较） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-22 实测）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增与既有相关守卫经唯一入口运行、失败名相对冻结基线零新增、变异演练转红（SC-008） | FR-021 | EP-002, EP-005 |
| RS-006 | 声明层读取与契约登记（`shared/declarations/contract.yaml` 与读取入口） | signed-contract | 本仓既有声明层（只消费，零 schema 破坏） | `scripts/python/declaration_reader.py` 496 行、`shared/declarations/contract.yaml` 121 行在位（2026-12-22 实测） | `scripts/python/declaration_reader.py` | 事实登记可读、缺失/损坏退出 2、引擎无第二份封闭元组（SC-007） | FR-019 | EP-003 |
| RS-007 | 镜像同步生成器（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位，`--check` rc 0（2026-12-22 实测） | `scripts/python/sync-mirrors.py` | 触达镜像 `--check` 零漂移且逐字节一致，不手改镜像（SC-007、SC-009） | FR-018, FR-022 | EP-004 |
| RS-008 | Git CLI 只读对象查询与既有 git 消费面（rev-parse / cat-file / ls-tree / show） | signed-contract | 宿主机环境 Git（外部工具）；本仓既有只读消费面只读复用 | 宿主 Git 可用（2026-12-22 实测 rev-parse / log / show）；不联网、不 fetch | `scripts/python/doc-consistency-check.py` | 正确解析提交/blob/锚点与非 Git/浅克隆/脏工作区失败类别，零 Git 状态写入（SC-003、SC-004） | FR-007, FR-010, FR-011, FR-012 | EP-001 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（委托原文逐字文本义务）、FR-023（requirements 阶段制品与证据清单）不消费新的运行时能力，分别由 SC-010 与 SC-009 / SC-010 承载；FR-013、FR-014（采用义务与分类表）、FR-008 的结果类别语义与 FR-018 零第二机制约束属规范与边界纪律，由 SC-005、SC-006、SC-007 承载。任何后续把其中之一接到新运行时能力的变更，MUST 同时补一行 RS 并补该行 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 宿主环境可用 Git CLI，可构建临时 git 夹具仓库做只读对象查询与失败情形成像 | § 现状锚点（本阶段已执行 git rev-parse/log/show 等只读命令；2026-12-22 实测） | verified | — |
| EP-002 | 可用 CPython（≥3.8）与标准库离线运行新增引擎与守卫，不需要第三方依赖 | § 现状锚点（仓内既有脚本与声明层引擎在 CPython 运行；`pyproject.toml` requires-python | verified | — |
| EP-003 | 声明层（`shared/declarations/facts/` 52 份、`declaration_reader.py` 496 行、`contract.yaml` 121 行）可在不破坏既有事实前提下新增并读取一份最小事实 | § 现状锚点（2026-12-22 实测） | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/` 等触达对子并可 `--check` / `--write` | § 现状锚点（`sync-mirrors.py --check` rc 0，shared 150 / scripts 145 文件逐字节一致；2026-12-22 实测） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-006 | 既有相邻 owner 与守卫（pinning/evidence/journal/skill-reference/doc-consistency/seal）可只读消费且无须改其语义 | § 现状锚点（相关 owner 与守卫文件在位；pin-audit rc 0；2026-12-22 实测） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的既有特性，重点为 120/132 Pinning、038 Evidence、096 Observer/journal、099 Seal、058 SDD 驱动状态脊、124 Docs `Source:` pointer、105 Runtime Store Layout 的边界关系），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 定义与相邻边界可判定：[[STR-001]] 存在并含时空定位定义（空间组件 + 时间组件缺一不可、单独不构成定位）、组成（空间/时间组件、可选内容锚点、独立内容标识）、活路径引用 vs 时间冻结引用区分、相邻概念边界表（FR-004 展开，每行含是否时空定位、判据与既有 owner 指针）及单一 owner 声明；全仓检索不存在第二定义点或闭集复述；确定性守卫断言上述章节与边界行，且删除/弱化关键行的变异使守卫转红；既有 owner 文档除最小兼容指针外未被改写语义（承载：FR-002、FR-003、FR-004；证据指针：owner 文档章节/表格检索与守卫输出） **Path**: final
- **SC-002**: 规范形态、变体、转义与往返可判定：规范文本形态 `<完整提交对象ID>:<仓库根相对路径>[#<锚点>]` 与结构化等价字段形态可解析/格式化；第一个 `:` 切分与路径内 `:` 字面保留、封闭转义闭集恰为 `%25`/`%23`（大写）且其他 `%XX`/孤立 `%`/未转义 `#` 判 `invalid-locator` 的夹具逐项通过；锚点种类恰为 [[STR-004]]、[[STR-005]]、[[STR-006]] 且各自合法/非法夹具通过（空值 `invalid-locator` vs 非法非空值/0 次或多命中/二进制 `anchor-unresolvable`，heading 匹配与 pin-audit 同源）；可接受时间输入变体（完整/缩写提交、tag、branch、`HEAD`）由 `parse` 按 FR-006 无仓库词法规则识别并披露输入类别（不归一化）、由 `resolve`/`check` 归一化为完整小写提交对象 ID；路径含 `@`、`:`、空格、Unicode 及转义/畸形转义、多锚点、未知锚点夹具往返一致或如实拒绝；对规范结构化位置值（不含内容标识）`parse(format(x)) == x` 且 `format(parse(s))` 对规范时间输入输出规范形态；`format` 只输出规范形态并拒绝缩写/可变 ref/大写十六进制与非法锚点（`invalid-locator`）、非法路径（`unsafe-path`）；既有 `path#Heading` pin-audit 夹具行为不变（承载：FR-005、FR-006；证据指针：文法/锚点/转义/往返夹具矩阵输出与既有 pin-audit 运行输出） **Path**: final
- **SC-003**: 引擎动作、封闭结果类别、退出码与只读确定性可判定：[[STR-003]] 在框架源与镜像在位，动作封闭为 `parse` / `format` / `resolve` / `check`（parse 不访问仓库；format 拒绝非规范时间/非法锚点归 `invalid-locator`、拒绝非法路径归 `unsafe-path`；resolve/check 使用显式仓库上下文）；封闭结果类别 `resolved` / `invalid-locator` / `unsafe-path` / `revision-unresolvable` / `path-absent` / `not-a-file` / `anchor-unresolvable` / `content-mismatch` / `object-missing` / `not-a-git-repo` / `unreadable` 逐类有红/绿 fixture 且发出的标签属于封闭集；退出码 0/1/2 语义与优先级 `2>1>0` 逐例断言，空输入集合退出 2 且不报告已定位、批量按输入序稳定输出带索引且重复项各自独立、畸形结构化输入（schema 级：非 JSON/非 JSON 对象/未知键/类型错误/缺必填字段，含 `format` 携带 `content_identity`）与格式非法内容标识退出 2（仅含内容标识缺时间/路径按 `invalid-locator` 退出 1 的具名例外不属畸形）；只读探针确认工作树、索引、refs、对象库零变化且无字节码/缓存/锁/临时文件、无网络；双跑输出逐字节一致；`-h` / `--help` / `--version` 零副作用、未声明选项非零退出；声明事实缺失/损坏/失配退出 2 且无第二份封闭元组；任何非 `resolved` 结果不伪造成功（承载：FR-007、FR-008、FR-009、FR-019；证据指针：引擎夹具输出、只读探针、双跑与接口契约守卫输出） **Path**: final
- **SC-004**: 时间语义、对象类型与仓库/路径状态可判定：完整小写提交 ID（40/64 位匹配仓库对象格式）与无歧义缩写提交 ID、tag、branch、`HEAD` 解析后归一化为完整小写提交对象 ID 并披露输入类别；完整 ID 长度与对象格式不符、缩写歧义、非提交对象类型、annotated tag 剥离后非 commit 判 `revision-unresolvable`；路径指向树/符号链接/gitlink 判 `not-a-file`；区间（`base..head`）与相对 revision 表达式按 `invalid-locator` 拒绝；工作区观察按定义仅对可变 ref 且解析提交等于当前 HEAD 且有工作树时计算 `clean`/`dirty`/`absent`，其余 `not-applicable`，且解析不读工作树/索引内容、不把未提交内容当提交内容；浅克隆缺对象判 `object-missing` 且无 fetch/无回退；非 Git 判 `not-a-git-repo`、不可读 `unreadable`；重命名不跟随；大小写与 Unicode 精确匹配；越界/非法路径判 `unsafe-path`；仓库上下文显式提供、嵌套 worktree 解析为自身 gitdir/HEAD/对象库且无祖先/`.specify/` 搜索自匹配；夹具逐项通过（承载：FR-005、FR-010、FR-011、FR-012；证据指针：时间/仓库状态/路径安全夹具输出与临时 git 仓探针） **Path**: final
- **SC-005**: 采用义务与活/冻结边界可判定：owner 文档采用分类表与 requirements `### 采用分类判据与面类映射` 一致，覆盖 FR-014 所列全部面类（含 dated 记录、review/verification/checkpoint、feature 注册表/详情、history/session/knowledge、evidence/journal、docs/definitions/guidelines、commands/templates/skills/agents）并逐行给出 MUST/MAY/MUST NOT、判据与既有 owner 指针；活路径引用不被要求或改写为时间冻结；时间冻结引用只以自包含规范定位符或同记录/限定小节显式不可变/归一化时间上下文（或逐引用显式提交绑定）成立；无显式时间上下文而暗示当前 HEAD/mtime/最新版本被判不合格；多提交记录的每个路径引用绑定到对应提交或自包含；冻结记录拒绝可变 ref/缩写提交；既有指针前缀/文法（`path#Heading`、`path:line`、`evidenceRefs`、journal `persistent:`/`runtime:`、`commit:<sha>`、`Source:` pointer、技能引用）不变且无第二套指针文法；夹具与结构守卫逐项通过（承载：FR-013、FR-014；证据指针：采用分类表结构守卫、活/冻结夹具与载体兼容断言输出） **Path**: final
- **SC-006**: 既有载体兼容、接线与迁移可判定：既有载体字段与文法（`verification.md` `baseline_commit` 与 SC 行、`REVIEW_BASE` / `REVIEW_HEAD`、`stage_base_commit` / `spine_stage_base_commit`、`pinned_commit`、journal `persistent:` / `runtime:` 指针、`findings.json` / `evidenceRefs`、feature 注册表、history/memory、docs `Source:` pointer、`path#Heading`、`path:line`、技能引用、`base..head`）保持原义与格式；plan 的 Fact Impact Sweep 实测接线集合为指针-only、覆盖时间敏感面且不冻结活引用、不复制 owner 判据；无新命令/技能/强制门；无回溯重写/回填；守卫断言格式、接线与无回填（承载：FR-015、FR-016、FR-017、FR-020；证据指针：Fact Impact Sweep 接线 diff、既有载体格式守卫与无回填扫描输出） **Path**: final
- **SC-007**: 复用-first 与零第二机制可判定：恰有一个概念 owner（[[STR-001]]）、一份最小声明事实 [[STR-002]]、一个只读引擎 [[STR-003]] 与既有面最小指针接线；结构化搜索与变更集归类确认不存在第二套存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/运行时依赖，无网络/fetch/Git 历史修改/push，无新增 `/speckit.*` 命令或技能；声明事实在 `shared/declarations/contract.yaml` 登记并经 `declaration_reader.py` 读取，引擎不含第二份封闭元组且事实缺失/损坏退出 2；保留标识符检索无冲突；镜像 `sync-mirrors.py --check` 零漂移且未手改；`framework-map.md` 登记行路径可解析（承载：FR-018、FR-019、FR-022；证据指针：变更集归类、结构化搜索、事实读取输出、镜像 `--check` 与登记行检索） **Path**: supporting
- **SC-008**: 守卫、变异与不回归可判定：新增 contract/unit 守卫经唯一入口 `scripts/bash/run-tests.sh` 运行全绿，覆盖 owner 文档、文法/转义、引擎动作/结果/退出码/只读确定性、仓库状态与路径安全、事实登记与漂移、接线与镜像一致；每项检查带红/绿 fixture；至少一次变异演练移除关键规则使至少一条具名守卫转红并可复原；既有相邻守卫（pinning/evidence/journal/skill-reference/doc-consistency/seal）未被削弱；失败名相对 implement 起点冻结基线的 `comm -13` 为空；新增引擎在 `script-interface-check.py` 下零新增违规；全部离线确定性运行（承载：FR-021；证据指针：唯一入口测试输出、红绿夹具读数、变异演练记录、基线差集与 script-interface 检查输出） **Path**: supporting
- **SC-009**: 文档、双身份与术语一致可判定：[[STR-001]] 框架源与 `.specify/shared/` 镜像逐字节一致，`sync-mirrors.py --check` 零漂移且镜像未手改；`framework-map.md` 登记 owner/事实/引擎行路径解析；docs-sync 评估已执行；glossary 词条提案双语并指向 owner、不与 Pinning/Anchor/History/Memory 等既有词条合并同义；新增规范正文遵守 Bilingual Expression、User-Facing Comprehension 与 Closed-Set Claims；文档一致性 reader 面 pass；未新增未授权常驻 instructions 节（若新增须有裁定并同步守卫）（承载：FR-002、FR-022；证据指针：`cmp`/`--check` 输出、framework-map 指针检索、文档一致性检查输出与 glossary 提案记录） **Path**: supporting
- **SC-010**: 委托保真与范围闭合可判定：① `**Input**` 行 MUST 在唯一比较窗口（`User description: "` 前缀与行末闭引号 `"` 之间的 payload；前缀与闭引号显式排除）内与持久化 canonical 委托原文逐字节相等——114 个 Unicode 字符（UTF-8 306 字节）、SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`，快照 `test-evidence/verbatim-check.txt`（含复算命令；含原语言、原标点与原空格，不翻译、不改写、不概括）；② 范围闭合为包含性声明（五要件见 `.specify/shared/guidelines/closed-set-claims.md`）：基线参照物 = feature base 提交 `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；比较单元 = 仓库根相对路径变更集（`git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` ∪ `git ls-files --others --exclude-standard`；前者比较基线提交与当前工作树，纳入已跟踪文件的 staged/unstaged 改动）逐路径归类；允许差异集（单一公式）= plan 的 Expected Artifact Set 具名成员（以已提交快照 `test-evidence/eas-snapshot-<sha>.txt` 固定的成员清单为准，含 `list_sha256`；不随 plan 后续编辑漂移，既有阶段注册载体 `.specify/features/135-path-time-positioning.md` 与 `.specify/features.md` 135 行/计数已作为 lifecycle-target 成员包含在内）∪ 规格子树证据类（`.specify/specs/135-path-time-positioning/` 下的 `test-evidence/`、`notes/`、`checklists/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt` 与 `requirements.md`）∪ 阶段 wrap-up 记录类（requirements / clarify / plan / tasks / checklist / analyze / implement / review 任一阶段在本线生成的 session / feedback / exec-quant / retention closeout 新文件）∪ declared existing-guard updates（仅限 plan 具名声明并带日期的既有守卫更新，若有）∪ glossary 术语登记类（仅限 FR-022/implement 收尾 glossary 协议向既有 `.specify/glossary.md` 追加的本特性术语词条；不授权修改其他既有词条或任何其他既有文件）；允许差异集之外的变更路径数 MUST 为 0；允许集之内 MUST 满足不变量：无新增技能或命令、无第二机制/存储/注册表/运行时/调度器/队列、镜像未手改、无 push（分支 `135-path-time-positioning` 无 upstream 且远端无同名分支：`git config --get branch.135-path-time-positioning.remote` 非零、`git for-each-ref 'refs/remotes/*/135-path-time-positioning'` 为空）、既有脏文件未提交/未还原（对照冻结基线清单 `test-evidence/dirty-file-baseline.txt`）；③ 推翻/失败条件：窗口提取失败、长度/哈希不符或原文逐字节比对失败、变更集出现允许差异集之外的路径、或任一结构化扫描命中禁止项；④ 可复算命令：`git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` 并入 `git ls-files --others --exclude-standard` 后按上列集合逐路径归类（违规数 0），并对照 `test-evidence/eas-snapshot-<sha>.txt`、`test-evidence/dirty-file-baseline.txt` 与 `test-evidence/verbatim-check.txt` 复算（承载：FR-001、FR-023；证据指针：上述三文件与变更集归类/结构化扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: owner 文档章节/表格定位（确定性结构检查与守卫输出）；全仓第二定义点/闭集复述检索结果；删除/弱化关键行的变异红跑记录。
- **SC-002 Source**: 文法/锚点/转义/往返夹具矩阵输出（红/绿逐项）；既有 `pin-audit.py` 夹具运行输出。
- **SC-003 Source**: 引擎夹具输出（结果类别与退出码逐项）；只读探针与双跑确定性读数；`-h`/`--help`/`--version`/未声明选项探针；`script-interface-check.py` 输出。
- **SC-004 Source**: 时间/仓库状态/路径安全夹具输出（临时 git 仓库：脏工作区、浅克隆缺对象、非 Git、重命名、大小写/Unicode、越界路径、符号链接/子模块）。
- **SC-005 Source**: 采用分类表结构守卫输出；活路径/时间冻结夹具判定输出；既有载体兼容断言输出。
- **SC-006 Source**: plan 的 Fact Impact Sweep 接线 diff 与指针检索输出；既有载体格式守卫与无回填扫描输出。
- **SC-007 Source**: 变更集路径归类与结构化搜索输出；声明事实登记/读取输出；镜像 `sync-mirrors.py --check` 输出；保留标识符检索结果。
- **SC-008 Source**: 唯一入口 `scripts/bash/run-tests.sh` 的测试输出；变异演练红跑与复原记录；冻结失败名基线 `comm -13` 读数；`script-interface-check.py` 输出。
- **SC-009 Source**: 框架源/镜像 `cmp` 与 `sync-mirrors.py --check` 输出；`framework-map.md` 指针解析检索；文档一致性检查 reader 面输出；glossary 提案记录。
- **SC-010 Source**: 委托原文复算输出（`test-evidence/verbatim-check.txt`：114 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`）、EAS 快照（`test-evidence/eas-snapshot-<sha>.txt`）、dirty-file 基线（`test-evidence/dirty-file-baseline.txt`）、相对 feature base 的工作树包含式变更集归类读数与结构化扫描输出、glossary 词条登记证据（`test-evidence/glossary-proposal.txt`）。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `shared/definitions/path-time-positioning-definitions.md` | FR-002, FR-022, SC-001, SC-009 |
| `STR-002` | `shared/declarations/facts/path-time-positioning.yaml` | FR-019, SC-007 |
| `STR-003` | `scripts/python/path-time-positioning.py` | FR-007, SC-003, SC-007 |
| `STR-004` | `line` | FR-005, FR-006, SC-002 |
| `STR-005` | `heading` | FR-005, FR-006, SC-002 |
| `STR-006` | `symbol` | FR-005, FR-006, SC-002 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析；封闭结果类别与时间输入类别的机器值域以声明事实 [[STR-002]] 为唯一 owner（语义 owner 为 [[STR-001]]），不另建字面量表。

## Open Questions

- **Q-01** 引擎的 CLI 旗标集合、文本/JSON 输出 schema 与错误消息文案，以及声明事实 [[STR-002]] 的精确键名与 schema 细节（动作/结果类别/退出码语义已在 FR-006…FR-009、FR-019 固定）如何落定？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段按复用-first、既有脚本接口契约与声明层 schema 裁定；clarify 2026-12-22 已钉死动作边界（`parse`/`format`/`resolve`/`check` 的输入输出与失败归类）、退出码优先级 `2>1>0`、空输入/批量排序/重复项、`format` 拒绝语义与 `parse(format(x)) == x` 边界；仅余 CLI 旗标集合、文本/JSON 输出 schema 键名、错误消息文案与声明事实精确键名/schema 细节归 plan；非阻塞。
- **Q-02** 需接线的既有框架面精确最小集合（命令模板/技能/代理/共享 workflow/guidelines/docs）是什么？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段以实测 Fact Impact Sweep 确定；clarify 2026-12-22 已固定采用分类判据与面类映射（`### 采用分类判据与面类映射`）、既有 owner 不变边界与兼容约束（`path#Heading`/`path:line`/`evidenceRefs`/journal 指针/`commit:<sha>`/`Source:` pointer/技能引用不重定义，时间敏感面指针-only 接线、不冻结活引用）；精确接线文件清单归 plan；非阻塞。
- **Q-03** Feature 绑定是否保持独立 Feature 135，还是按 reuse-first 门改绑既有 Feature 的演化规格？ **Disposition**: `resolved` — clarify 2026-12-22 按 `feature-integration.md` § Feature Binding Rules 复扫（128 数据行 / 119 详情文件 / 主题关键词仅自身与两处无关命中 / 保留标识符 0 命中 / 11 个候选均无同主题 sibling 先例），裁定**保留独立 Feature 135（`Draft`；clarify 无状态迁移）、不改绑**；读数见 `test-evidence/clarify-binding-rescan.txt`（参见 A-03）。
- **Q-04** 词汇表术语词条的登记时机与 `origin` / `status`（`auto`/`proposed` 还是用户确认的 `user`/`confirmed`）？ **Disposition**: `resolved` — clarify 2026-12-22 裁定：在 implement 收尾按既有 glossary 协议落盘，`origin=auto` / `status=proposed`（unattended 无用户确认，不使用 `user`/`confirmed`），双语术语 `Path-Time Positioning（文件路径的时空定位）` 指向 [[STR-001]]、不与既有词条合并同义；clarify 写线不含 `.specify/glossary.md`，本阶段不写入词汇表（参见 A-04、A-16、FR-022）。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（文件拆分、CLI 形态、事实键集、精确正则、契约文件）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：框架作者/代理（撰写活路径引用或时间冻结引用并按采用规则选择形态，FR-013、FR-014）；读者与审计者（用 owner 文档与引擎复算定位，FR-002、FR-007）；确定性只读引擎 [[STR-003]]（解析/格式化/解析/校验并输出封闭结果，FR-007…FR-012）；既有载体与 owner（pinning/evidence/journal/seal/状态脊/docs/feature 注册等，FR-015、FR-020）；守卫与测试 runner（FR-021）。
- **组件与边界**：概念 owner 文档 [[STR-001]]（定义、组成、文法与转义、封闭语义、相邻边界、采用分类表、兼容与非目标，FR-002…FR-006、FR-013、FR-014）；最小声明事实 [[STR-002]]（封闭机器值域，经 `declaration_reader.py` 读取，FR-019）；只读确定性引擎 [[STR-003]]（`parse`/`format`/`resolve`/`check`，FR-007…FR-012）；既有面的最小指针接线与 dual-identity 镜像（FR-016、FR-022）；确定性守卫（FR-021）。读边界：本阶段只读既有 owner、代码与守卫；实现阶段写边界为新增 owner 文档/声明事实/引擎、既有面的最小指针修订、框架地图与守卫（FR-018）。
- **需求级数据流**：作者判断引用属活路径还是时间冻结（FR-013）→ 若为时间冻结，生成自包含规范定位符（或结构化字段）或在同记录内绑定显式不可变/归一化提交上下文（FR-006、FR-010、FR-013）→ 需要机器判定时调用引擎 `parse`/`format`/`resolve`/`check`，引擎针对 Git 对象库做离线只读查询并输出封闭结果与退出码（FR-007…FR-012）→ 载体持久化格式保持既有语义与排版（FR-015）→ 读者/守卫可按确定性规则复算同一结果（FR-009、FR-021）。
- **约束（Constraints）**：不新增第二套存储/注册表/数据库/服务/调度器/缓存/命令/技能/依赖（FR-018）；不联网、不 fetch、不改 Git 历史、不 push（FR-007、FR-018）；不回溯重写既有记录（FR-017）；不可判定必须如实失败（FR-008、FR-011）；既有 owner 语义与守卫不回退（FR-015、FR-020、FR-021）；单一 owner 与机器值域单一声明（FR-002、FR-019）；镜像由生成器投影、不手改（FR-022）。

## Clarifications

<!-- 
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->

### Session 2026-12-22（无人值守 clarify 阶段，自行裁决并记录）

- Q: Feature 绑定（Q-03）：按 reuse-first 门复扫后，本规格保留独立 Feature 135 还是改绑既有 Feature 的演化规格？ → A: 保留独立 Feature 135（Path-Time Positioning（文件路径的时空定位），Status `Draft`）、不改绑；clarify 2026-12-22 复扫 `.specify/features.md` 128 数据行（`**Total Features**: 128`）与 119 个详情文件：135 行/详情在位且 `Draft`，主题关键词仅命中自身与 `069`/`071` 两处无关中文片段，保留标识符 `spatiotemporal|path-time|时空定位` 在框架源 0 命中，候选 120/132/083/038/096/099/058/124/105/123/129 均无同主题 sibling 先例（105 为 024 的 legacy index-only 行、无独立详情）；clarify 不拥有状态迁移，仅记录于 Related Feature、A-03、Q-03 与 Feature 135 详情/索引 135 行 Last Updated；读数见 `test-evidence/clarify-binding-rescan.txt`。
- Q: Open Questions 的处置与词汇表术语登记（Q-01/Q-02/Q-03/Q-04）如何收口？ → A: Q-01 保持 `deferred`——owner `/speckit.plan`、timing plan，仅余 CLI 旗标集合、文本/JSON 输出 schema 键名、错误消息文案与声明事实 [[STR-002]] 精确键名/schema 细节；动作/结果/退出码/格式拒绝/批量排序/空输入语义已在本次 clarify 固定。Q-02 保持 `deferred`——owner `/speckit.plan`、timing plan 以 Fact Impact Sweep 实测确定精确接线集合；采用分类判据、面类映射与既有指针兼容边界已在本次 clarify 固定。Q-03 `resolved`——保留独立 Feature 135（见上条）。Q-04 `resolved`——词汇表词条在 implement 收尾经既有 glossary 协议以 `origin=auto` / `status=proposed` 落盘（unattended 无用户确认，不用 `user`/`confirmed`），双语 `Path-Time Positioning（文件路径的时空定位）` 指向 [[STR-001]]、不与既有词条合并同义；clarify 写线不含 `.specify/glossary.md`，本阶段不写入（FR-022、A-16）。
- Q: 规范形态的分段、封闭转义字符集、路径含 `:` 的消歧、锚点值保留字符与 format/parse 往返边界如何精确化（FR-006）？ → A: 顺序固定为：第一个 `:` 切分（左时间组件非空、右路径短语；时间 token 不含 `:`，路径中的 `:`、`@`、空格、Unicode 均为合法字面数据、无需转义）→ 路径短语第一个未转义 `#` 切分路径与可选锚点（至多一个）→ 锚点第一个 `=` 切分种类与值（值内 `=` 为字面数据）→ 按封闭转义规则解码 → 解码后路径安全校验 → 锚点种类/值判定。封闭转义字符集恰为 `%` → `%25`、`#` → `%23`（大写十六进制）；`%` 与 `#` 在路径与锚点值中都必须编码，锚点值未转义 `#` 按第二锚点/语法违规 `invalid-locator`；其他 `%XX`（含小写十六进制）、孤立 `%`、二次解码一律 `invalid-locator`、不静默规范化。空锚点值 `#line=`/`#heading=`/`#symbol=`、缺 `=`、未知种类、多锚点为 `invalid-locator`；非空但不合种类判据或不可唯一命中为 `anchor-unresolvable`。`x` = 规范结构化位置值（完整小写提交 ID、已解码合法路径、可选规范锚点，不含内容标识）满足 `parse(format(x)) == x`；对规范时间输入 `s`，`format(parse(s))` 输出最小转义规范形态；`format` 只接受完整小写提交 ID 并拒绝缩写/可变 ref/大写十六进制与非法锚点（`invalid-locator`）以及非法路径（`unsafe-path`）退出 1，不静默升级或降级；`parse` 接受时间变体并按 FR-006 无仓库词法规则披露类别（不归一化）但 `format` 拒绝，须 `resolve` 后再格式化；既有 `path#Heading` pinning locator 语法/行为不变（A-05、FR-006、SC-002）。
- Q: 内容锚点 `#heading=`、`#symbol=`、`#line=` 的精确可判定语义、二进制/非 UTF-8 判定及与既有 `path#Heading` 的对齐如何定稿（FR-005）？ → A: 三类锚点均要求目标 blob 严格解码为 UTF-8 且不含 NUL 字节；二进制或非 UTF-8（解码失败或含 NUL）带锚点记 `anchor-unresolvable`，不带锚点仍回报 blob ID。`line`：无符号、无前导零 ASCII 十进制 1-based 正整数（`[1-9][0-9]*`）；blob 按 LF 切行，末尾换行不产生额外空行，空 blob 行数 0；0/负数/非十进制/前导零/含空白/越界均 `anchor-unresolvable`。`heading`：匹配与既有 `path#Heading` 同源（owner `pinning-definitions.md` § 定位符；执行实现 `pin-audit.py::_heading_texts` 与 `HEADING_RE`）：逐行取行首 `#` 运行加空白后的标题文本并去首尾空白，与解码后的 `<text>` 逐字相等（区分大小写、不做 Unicode 归一化），全 blob 恰命中一次，0/多次 `anchor-unresolvable`；标题值内 `#`/`%` 分别用 `%23`/`%25` 转义。`symbol`：解码后 `<name>` 须为 ASCII 标识符 `[A-Za-z_][A-Za-z0-9_]*`，按最大连续 `[A-Za-z0-9_]` 片段的整标识符字面出现（两侧不紧邻标识符字符）在全文（含注释/字符串）恰命中一次；0/多次/非标识符形态 `anchor-unresolvable`；不做语言特定解析、作用域判定或注释/字符串排除。空锚点值 `invalid-locator`，非空非法值 `anchor-unresolvable`；多锚点/未知种类/缺 `=` 为 `invalid-locator`；每定位符至多一个锚点（A-07、FR-005、FR-008、SC-002）。
- Q: 时间组件归一化、缩写歧义、annotated tag 剥离、非 commit 对象、工作区观察四值、浅克隆缺对象、重命名与大小写/Unicode、显式仓库上下文如何闭环（FR-010…FR-012）？ → A: 时间输入归三封闭类别（`full-commit` / `abbreviated-commit` / `mutable-ref`）：`parse` 按无仓库词法规则分类（40/64 位小写 hex → `full-commit`；≥4 位且非 40/64 位小写 hex → `abbreviated-commit`；其余可接受输入含大写/混合大小写 hex → `mutable-ref`）且不归一化，`resolve`/`check` 才归一化；十六进制 ID 必须小写 ASCII，完整 ID 长度须匹配仓库对象格式（SHA-1 40 / SHA-256 64），完整形状长度不符、缩写形状不短于仓库完整 ID 长度（如 SHA-1 收到 41–63 位）、缩写歧义、ref 不存在、非 commit 对象、annotated tag 剥离链后非 commit 均 `revision-unresolvable`，不任取其一；大写/混合大小写 hex 不属提交 ID 类、按 `mutable-ref` 候选解析（无同名 ref 判 `revision-unresolvable`），`format` 拒绝为 `invalid-locator`；区间/相对表达式/reflog 等按 `invalid-locator` 拒绝。可变 ref 在调用时对当前仓库状态解析一次、归一化完整提交 ID 写入结果且返回后不变；冻结载体只允许完整提交 ID，禁止可变 ref/缩写提交。工作区观察封闭值：`not-applicable`（不可变提交输入，或可变 ref 解析提交 != 当前 HEAD，或 bare 仓库）；仅当可变 ref 且解析提交 == 当前 HEAD 且有工作树时：`absent`=工作树无该路径目录项，`clean`=工作树常规文件字节等于解析 blob 且索引以同一 blob ID 跟踪，`dirty`=其余差异/暂存/未跟踪/非普通文件；解析永不读取工作树/索引内容作为来源，绝不把未提交内容声称为提交内容。浅克隆/partial clone 缺对象 `object-missing`（退出 1）不 fetch 不回溯；非 Git/不可读 `not-a-git-repo`/`unreadable`（退出 2）；重命名不跟随；大小写与 Unicode 按字节/码点精确匹配不折叠不归一化；仓库上下文只取显式路径参数并按只读 Git 发现解析，禁止从引擎自身路径或 `.specify/` 祖先搜索自定位，嵌套 worktree 解析为其自身 gitdir/HEAD/对象库（A-06、A-10、FR-010…FR-012、SC-004）。
- Q: 活路径 vs 时间冻结的采用分类判据、面类映射、多提交记录绑定与既有指针兼容边界如何定稿（FR-013/FR-014）？ → A: 判据固定为检验问句：若目标文件在后续提交变化，该陈述是否仍在陈述旧内容？是→时间冻结引用，否→活路径引用；混合载体按字段/行分别归类（当前态字段活引用，dated 注记内容主张时间冻结）。requirements 新增《采用分类判据与面类映射》表逐面类给出分类/判据/义务/既有 owner：docs/definitions/guidelines/glossary/framework-map/instructions、docs 链接与 `Source:` pointer、`path#Heading` 与 pin-audit、`path:line`、技能引用、Anchor/Goal、commands/templates/skills/agents 的当前路径引用为活引用（MUST 空间-only、不被冻结或自动改写）；`review.md`（`REVIEW_BASE`/`REVIEW_HEAD`）、`verification.md`（`baseline_commit`）、`checkpoints`、状态脊（`stage_base_commit`/`spine_stage_base_commit`）、seal 回执（`pinned_commit`）、dated 证据/feature 注册 dated 注记/history-session-knowledge 记录为时间冻结引用（MUST 自包含规范定位符或同记录/限定小节唯一显式不可变或已归一化提交上下文，或逐引用提交绑定）；多提交（base+head/多提交范围）记录必须逐路径绑定对应提交；evidence `findings.json`/`evidenceRefs` 与 journal `persistent:`/`runtime:` 指针文法保持既有合同不变（journal 为 dated 记录，内容主张需上下文绑定）；`commit:<sha>`/`base..head`/`REVIEW_*` 为时间-only 或区间引用，区间不作单文件时间组件；依赖版本 pin 非时空定位；既有指针前缀/文法（`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）全部保持原样、不重定义、不造第二套指针文法、不回溯重写（A-11、FR-013、FR-014、FR-015、FR-017、SC-005）。
- Q: 引擎动作、结果类别、退出码、输出确定性、只读离线与批量/空输入语义如何在 requirements 级闭合（FR-007…FR-009）？ → A: 四动作封闭：`parse` 校验语法/分段/转义/路径安全但不访问仓库；`format` 只接受完整小写提交 ID/合法路径/规范锚点，拒绝缩写/可变 ref/大写十六进制与非法锚点（`invalid-locator`）以及非法路径（`unsafe-path`）退出 1，畸形结构化输入（schema 级：非 JSON/未知键/类型错/缺必填）退出 2；`resolve` 一条定位符 + 显式仓库上下文 [+ 可选内容标识] 输出归一化完整提交 ID、输入类别、blob 对象 ID、锚点解析位置与适用时工作区观察；`check` 多条定位符逐项结果 + 聚合退出。11 类封闭结果（`resolved`/`invalid-locator`/`unsafe-path`/`revision-unresolvable`/`path-absent`/`not-a-file`/`anchor-unresolvable`/`content-mismatch`/`object-missing`/`not-a-git-repo`/`unreadable`）任何非 `resolved` 均失败、不伪造成功；退出码 `0` 全成功 / `1` 至少一个定位符级失败 / `2` 用法输入环境错误（未声明选项、非法参数、畸形结构化输入（schema 级）与格式非法内容标识（仅含内容标识而无空间+时间组件的结构化输入为 `invalid-locator` 具名例外，exit 1，不属畸形）、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配），冲突优先级 `2>1>0`；空输入集合退出 2 且不得报告已定位；批量按输入顺序稳定输出并带输入索引，重复项各自结果不去重，按内容排序的清单按 UTF-8 字节序稳定；双跑逐字节一致（无时间/随机/locale/timezone 依赖）；零写盘含禁字节码缓存/无缓存索引锁临时文件、零网络、不 fetch、不写不改 Git 状态、只读 Git 对象查询、argv 数组无 shell；`-h`/`--help`/`--version` 零副作用、未声明选项在读取前非零退出；声明事实经 `declaration_reader` 读取、无第二份封闭元组。CLI 旗标、JSON schema 键名与错误文案仍归 plan（Q-01）（A-09、FR-007…FR-009、FR-019、SC-003）。
- Q: 复用-first 落点与既有 owner 边界、守卫/镜像/glossary 义务是否保持（FR-018…FR-022）？ → A: 确认既有 owner 语义/名称/节锚/格式不变：pinning 方法论与 `path#Heading` locator、pin-audit 及其 4 份事实/finding 集、证据合同与 `evidenceRefs`/`evidence-utils.py`、journal 指针文法与 `journal-utils.py`、skill-reference 语法、docs `Source:` pointer/`documentation-model`、`path:line`/`checklist-methodology`、seal `pinned_commit`、feedback/wrap-up 引擎（`feedback-utils`/`run-determination`/`exec-quant`）、SDD 阶段链与状态脊（`stage-prompts`/`state-awareness`/`loop-state`）、observer/journal；仅允许最小 additive 指针句并在同一改动同步镜像与守卫。新增落点恰为：一个概念 owner 文档 [[STR-001]]（`shared/definitions` + `.specify` 镜像）、一份最小声明事实 [[STR-002]]（`shared/declarations/facts` + 镜像 + `contract.yaml` append-only 登记 + `declaration_reader` 读取）、一个只读引擎 [[STR-003]]（`scripts/python` + `.specify` 镜像）、既有面最小指针接线、framework-map 登记行、glossary 提案（implement 收尾 `origin=auto`/`status=proposed` 指向 owner）、守卫测试；不新增第二套存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/依赖/命令/技能，不新增常驻 instructions 节（除非 plan 证据并同步守卫）；守卫覆盖 owner 文档/文法/锚点/引擎/结果/退出码/只读确定性/仓库与路径情形/事实登记/接线镜像，每类红绿 fixture、至少一次变异演练、既有相邻守卫不削弱、失败名基线 `comm -13` 为空、`script-interface-check` 零新增违规、`sync-mirrors --check` 零漂移（A-12、FR-018…FR-022、SC-006、SC-007、SC-009）。
- Q: 澄清覆盖扫描发现的其余欠指定区域（内容标识错误归类、SHA-256 对象格式、二进制/行计数、`path#Heading` 兼容、日期记录混合载体、批次空集）如何定稿？ → A: 内容标识仅结构化字段可选携带，不进入规范文本语法、不参与 `parse(format(x)) == x`；格式非法（非完整小写十六进制或长度不符）属结构化输入错误退出 2（与 schema 级畸形结构化输入区分，均不走结果类别），格式合法不匹配 `content-mismatch`（退出 1）；只提供内容标识而无空间+时间组件按 `invalid-locator` 拒绝（不属畸形结构化输入）；未提供时不做内容一致声称（A-08、FR-005）。对象格式：完整提交 ID 40 位（SHA-1）或 64 位（SHA-256），解析/校验按仓库实际对象格式核对，长度不符 `revision-unresolvable`；`parse` 无仓库词法类别为 40/64 位小写 hex → `full-commit`、≥4 位且非 40/64 位小写 hex → `abbreviated-commit`、其余可接受输入（含大写/混合大小写 hex）→ `mutable-ref`，归一化只在 `resolve`/`check`；内容标识 blob ID 长度同样按仓库对象格式（A-06、FR-010）。二进制判定为严格 UTF-8 解码失败或含 NUL；`line` 按 LF 切行且末尾换行不增空行、空 blob 行数 0（A-07、FR-005）。`path#Heading` 既有 pin-audit 夹具行为不变且不被要求携带时间组件；journal/evidence/commit 指针等既有前缀文法不重定义；dated 记录混合载体按字段/行归类不回溯重写（A-11、A-13、FR-014、FR-015、FR-017）。批量 `check` 空集退出 2 不报告已定位、重复项各自结果、输入序稳定输出带索引（FR-009）。无遗留澄清阻塞标记或未处置占位符；A-01…A-17 与 Q-01…Q-04 均有一致处置（A-17、FR-023）。

