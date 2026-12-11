# Requirements Specification: Documentation Pattern Discipline（文档模式化与索引纪律）

**Requirement Branch**: `124-docs-pattern-discipline`
**Created**: 2026-12-11
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: 框架维护者（撰写 `docs/concepts/documentation-model.md` 中 R1/R2 规范正文、`templates/commands/docs.md`、`skills/external/create-docs` / `skills/external/improve-docs` 与 `tests/contract/` 守卫的作者）与在文档空间写作、维护或导航的开发人员与 Agent——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「文档空间里能写什么、什么只能指针引用、具体信息如何判红、Readers/Purpose 与索引可达如何要求、单一机器可读索引归谁、既有机制与既有语料如何处置」时打开本规格，据 FR-001…FR-023 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "优化speckit.docs命令和相关技能, 需要确定如下规则: 文档中只写抽象的设计模式不应该包含具体的信息,具体的信息应该交由代码自己记录而不是通过文档再记录一份; 文档的主要读者应该是项目的开发人员和各自Agent,因此文档之间的链接信息和索引很关键;"

## Related Feature *(mandatory)*

**Feature ID**: 124
**Feature Name**: Documentation Pattern Discipline（文档模式化与索引纪律）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-09）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `037` Docs Command | Implemented | docs 空间的收敛引擎（create-docs / improve-docs 的能力、生命周期、审计与链接修复） | R1/R2 是在该引擎规则之上**新增**的内容纪律与索引纪律；引擎身份与既有流程不变（FR-018） | 不改绑 |
| `087` 架构图为核心的文档空间 | Completed | 图义务（每份正式文档配套图或具名豁免）、资产落点与追溯记录 | 与本条正交：`087` 管图载体，R1/R2 管内容形态与索引导航 | 不改绑 |
| `051` 面向用户可理解性纪律 | Implemented | 面向用户的**输出措辞**纪律（XV 的执行面） | `051` 管输出读者；本条管文档内容与导航结构 | 不改绑 |
| `113` Surface Interface Classification | Ready for Review | 命令与技能接口朝向分类 | 与 R1/R2 正交 | 不改绑 |
| `120` Pinning Methodology | Ready for Review | 钉住/披露位置方法论 | 与 R1/R2 正交 | 不改绑 |
| `079` 双语表述 | Ready for Review | 中英双语表达形态 | 与 R1/R2 正交 | 不改绑 |

裁定理由：无候选 Feature 以「文档只写抽象模式、具体信息指针化」或「文档索引与链接纪律」为范围。本特性需要一组新规则正文（落在文档空间模型 owner 页）、对 `/speckit.docs` 与 create-docs / improve-docs 的**增补式**接线，以及一个新建的 `tests/contract/` 定向契约测试（封闭五面守卫；FR-006 载体裁定，analyze 联合修复收编「既有守卫」滞后表述）；它不修订任何既有 owner 页的语义，也不重写既有流程。注册义务：`.specify/features.md` 的 `124` 行与 `.specify/features/124-docs-pattern-discipline.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

## Overview

文档空间今天已有结构与生命周期治理：create-docs 的静态基线与收敛循环、notes 生命周期、图义务（`087`）、链接修复与审计。缺的是两条**内容与导航纪律**，用户委托正是要求确定它们：

- **R1 — 文档只写抽象设计模式，具体信息由代码自记录**：文档承载「为什么与怎么做」的抽象层（问题、方案形态、适用条件、权衡、边界、何时不用、概念、导航）；可被代码或机器工件权威记录的具体事实（枚举清单、计数、阈值、字段/配置字面量、版本号、文件清单、schema 细节）在已有 owner 时不得在文档中复制，只能按路径/锚点指针引用；无法指认 owner 的具体事实不得入文。
- **R2 — 主要读者是开发人员与各自 Agent，链接与索引是一等公民**：每个文档开头声明 Readers 与 Purpose；每个文档可被根入口或所属区域 `index.md` 到达（不允许孤儿文档）；跨文档引用路径可解析、断链在 `/speckit.docs` 的 reconcile 中被检出；存在**单一 owner 的机器可读索引**供 Agent 导航；索引由 reconcile 维护并有机械检查。

本特性把这两条从习惯变成可判定规则与守卫：规范正文唯一落位 `docs/concepts/documentation-model.md`（或其明确声明的子 owner，FR-017），`/speckit.docs` 与 create-docs / improve-docs 按指针引用并在 reconcile 的 desired state / verification 中承担索引维护与检查（FR-016、FR-018）；一个新建的 `tests/contract/` 定向契约测试（`tests/contract/test_docs_pattern_discipline.py`）以**封闭五面**锁住 R1 指针面与 R2 可机械部分（链接可解析 / 索引覆盖 / Readers+Purpose 声明 / `Source:` 指针 / owner 地标；FR-006、FR-020）。不新增 linter 服务或常驻进程，不重写既有流程。

明确不做：不实现全文「具体信息」检查器或评分器；不收敛既有语料（以冻结基线记录缺口，收敛由后续 `/speckit.docs` 运行执行，FR-023）；不改本线范围外的命令与技能；不手改 per-tool 副本、镜像与 `docs/.speckit/` 运行工件（FR-019）。

## 规则正文 R1 / R2（逐字自派发简报）

> 本节逐字承载派发简报 §2 的 R1 / R2 规范正文（SC-009 校验逐字命中）。下文 Functional Requirements 是对这两条规则的**可判定解读**；解读不替代正文，两者冲突时以本节正文为准。规范正文落位后，运行时 owner 是 `docs/concepts/documentation-model.md` 中的落位正文（FR-017）；本节作为本特性的设计来源（dated design source，A-12）不回写。

### R1 — 文档只写抽象设计模式，具体信息由代码自记录

- **文档承载什么**：设计**模式**（问题、方案形态、适用条件、权衡、边界、何时不用）、概念与导航。文档是"为什么与怎么做"的抽象层。
- **文档不承载什么**：可被代码或机器工件权威记录的具体事实——枚举清单、计数、阈值、字段/配置字面量、版本号、文件清单、schema 细节——当这些事实已有一个 owner（代码、生成的声明、带日期的记录）时，文档 MUST NOT 复制一份；MUST 按路径/锚点**指针引用**。
- **允许的引用形态**：路径、标识符、命令名、指向 owner 的链接句；**禁止的复制形态**：会被漂移的列表/值/计数/枚举正文。
- **边界（必须写进需求，避免与既有机制冲突）**：
  1. `shared/definitions/` 等 **owner 文档** 本身不受本条约束（它们就是 owner）；
  2. **带日期的记录**（evidence、verification、review、history）是 OSOT 合法重复，不受本条约束；
  3. 测试中的字面量 pin 是 OSOT 合法重复，不受本条约束；
  4. 本条约束的是 **`docs/` 文档空间**（以及 `/speckit.docs` 与 create-docs/improve-docs 的产出）。
- **可判定性要求**：需求阶段须为"具体信息"给出**可复算的判别规则**（例如：文档中的表格/枚举若来自某 owner，必须带 `Source:` 指针；无法指认 owner 的具体事实不得入文），并给出至少一条可机械检查的守卫方向（不要求本线实现全部检查器）。

### R2 — 主要读者是开发人员与 Agent：链接与索引是一等公民

- 每个文档 MUST 在开头声明 **Readers（读者）** 与 **Purpose（目的）**（文档空间既有惯例的显式化）。
- 每个文档 MUST **可被至少一个索引到达**：根索引（`docs/index.md` 或既有根入口）或所属区域的 `index.md`；新增文档 MUST 在同一次变更中被挂到索引上——**不允许孤儿文档**。
- 跨文档引用 MUST **路径可解析**（相对链接、稳定锚点）；引用断裂 MUST 在 `/speckit.docs` 的 reconcile 中被检出。
- **面向 Agent 的入口**：存在一个**单一 owner 的机器可读索引**（谁拥有它必须在需求中裁决：建议沿用 docs 根索引或 instructions 的 Documentation Map，二选一，不得两份）；Agent 通过它导航，而非整树扫描。
- 索引由 `/speckit.docs` 的 reconcile 维护（而非人工记忆）；索引一致性 MUST 有机械检查。

## 既有约束（按指针引用）

本节逐条指向既有约束的 owner，只声明「本线遵守」，不复述其规则正文。

- **宪法**：X（Documentation Naming & Location Conventions）、XIV（One Source of Truth）、XV（User-Facing Comprehension）、XVII（Directory Governance）、XVIII（Grounded Naming）、XIX（Self-Explanatory Structure）——`.specify/constitution.md` § Core Principles 各条；本线的规则只做引用与增量。
- **OSOT 纪律**：`.specify/shared/guidelines/one-source-of-truth.md`（owner 选择次序、三类合法重复、例外程序归它）。
- **文档空间模型 owner**：`docs/concepts/documentation-model.md` —— R1/R2 规范正文的唯一落点（FR-017）。
- **既有守卫**：`tests/contract/test_directory_governance.py` 与 docs 相关契约测试（`test_docs_command_template.py`、`test_docs_utils_cli.py`、`test_doc_consistency_checker.py`、`test_docs_gate_driver.py`、`test_docs_step_injection.py`、`test_docs_target_structure_declaration.py`、`test_document_structure_gate.py`）；本线新增守卫 MUST NOT 削弱它们。
- **两顶帽子**：命令模板改动经 `scripts/python/regen-command-copies.py` 再生成 per-tool 副本；技能源与 `.specify/` 镜像经 `scripts/python/sync-mirrors.py` 同步（FR-019）。
- **既有流程不重写**：`improve-docs` / `create-docs` 的既有流程只做增补（FR-018）。
- **派发硬约束（简报 §5）**：不新增 linter 服务/常驻进程；守卫是既有 pytest 测试；不改本线范围外的命令与技能；本线交付文档自身遵守 R1/R2（FR-021）；新增/修改脚本须满足脚本接口契约（owner：`.specify/shared/definitions/script-interface-definitions.md`，本文件不复述）。

## 现状锚点（2026-12-11 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **语料规模**：`find docs -name '*.md' | wc -l` → **99**；正式六类目录 **91**（concepts 13 / tutorials 2 / tasks 1 / reference 68 / decisions 6 / contribute 1），notes 7，archive 1。**两套分母（analyze 修复：显式声明换算）**：A-03 正式文档集 = 六类目录递归 91 + 根保留入口 4 = **95**；Readers 声明现状 = 1/95（六类内 1/91）。三个分母的关系：99（`docs/` 全量）= 91（六类）+ 7（notes）+ 1（archive）；95（A-03 主体集）= 91 + 4（根保留入口）。
- **Readers 声明现状**：`grep -rln '\*\*Readers\*\*' docs --include='*.md' | wc -l` → **1**（`docs/decisions/0004-two-track-strategy.md`）；`**Reading scenario**` 同数（1）——既有语料对 R2 声明规则大体未合规，需冻结基线（FR-023）。
- **索引现状**：`index.md` 存在 **4** 处（`docs/decisions`、`docs/notes`、`docs/reference/history`、`docs/tasks`）；`docs/concepts`、`docs/tutorials`、`docs/reference`（根）、`docs/contribute` 无 `index.md`；根入口 `README.md` 以「Documentation Navigation」表按区域指路。
- **既有机械面**：`skills/external/create-docs/scripts/docs-utils.py --action validate` 已产出 `broken-link`（目标文件缺失；锚点在检查中被剥离）与保留文件名/根条目一行屏等 finding；`scripts/python/doc-consistency-check.py` 有 reader / evidence / duplicate / count 四面，reader 面基线标记对为 `**Readers**:` / `**Reading scenario**:`（前 40 非空行窗口），duplicate 面默认 owner 集 9 条路径且支持 `--owner-path`。
- **既有生成器**：`scripts/python/regen-command-copies.py`（`--check` 只读）与 `scripts/python/sync-mirrors.py` 在位；docs 命令的 per-tool 副本 4 份（`.claude/commands/speckit.docs.md`、`.github/prompts/speckit.docs.prompt.md`、`.qoder/commands/speckit.docs.md`、`.opencode/command/speckit.docs.md`）。
- **技能镜像**：`.specify/skills/create-docs/`、`.specify/skills/improve-docs/` 存在。
- **注册表**：`.specify/features.md` 现有 118 行；本阶段新增 `124` 行（合计 119）。
- 以上读数记录于 `test-evidence/measurements-2026-12-11.txt`（可复算）。

## 边界：与既有特性与原则的关系（引用，不复述）

- **与 `037`（Docs Command）**：`037` 拥有收敛引擎与生命周期；本线只在文档空间模型 owner 页增补 R1/R2 正文，并为 reconcile 增加索引维护与检查义务——增补，不重写。判定：SC-008 变更集 ⊆ 允许差异集；FR-018。
- **与 `087`（图义务）**：`087` 拥有图载体集合与追溯记录；R1 的 [[STR-001]] 指针与 R2 的索引链接都是**链接形态**，不引入第二资产机制；本线变更集不含 `docs/assets/`。
- **与 XV（User-Facing Comprehension）**：XV 管面向用户的**输出措辞**；本条管**文档内容与导航**。判定：评审——本线不以规范语气复述 XV 白/黑名单与上下文上下限。
- **与 XIV（One Source of Truth）**：R1 是 OSOT 在文档空间的正向投影；R2 的单一索引 owner 是「事实只有一个 owner」在索引导航上的应用。判定：SC-001 / SC-002 / SC-006 的规范正文与所有权计数 = 1。
- **与 X / XVII / XVIII / XIX**：命名与目录治理、Grounded Naming、不言自明是既有约束；本线只引用，索引与声明不新建目录（FR-022）。
- **与 `051` / `079` / `113` / `120`**：输出措辞、双语形态、接口朝向、钉住方法论与 R1/R2 正交，不复用其规则正文。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - R1 判别规则与指针形态（可复算）(Priority: P1)

一个文档作者（人或 Agent）在 `docs/` 下写内容前先判定：这是设计模式（问题、方案形态、适用条件、权衡、边界、何时不用——可写），还是某个 owner 已权威记录的具体事实（枚举、计数、阈值、字面量、版本、清单、schema——只可指针引用，或作为带 [[STR-001]] 指针的派生投影）。判别规则由两问与**唯一三态判定表**构成且可复算（FR-004）：两个独立复核者按同一张表逐单元得出同一结论；owner 不存在或 owner 无法判定的具体事实不得入文。

**Why this priority**: R1 是委托的第一条正文，也是文档空间从「事实的第二副本」退化为「抽象层」的分水岭；没有可复算判别，规则退化为口号。

**Independent Test**: 对三个样例应用 FR-004 两问——(a) 复制自某 owner 的枚举表且无 [[STR-001]] 指针 → 判违规；(b) 纯模式段落（不重述 owner 具体事实）→ 判允许；(c) 无法指认 owner 的具体事实 → 判定不得入文（承载：FR-003、FR-004、FR-005；判据：SC-001、SC-003）。

**Acceptance Scenarios**:

1. **Given** 一段复制某 owner 枚举、未携带 [[STR-001]] 指针的表格，**When** 应用 FR-004 的两问，**Then** 判为违规（承载：FR-003、FR-004、FR-005）。
2. **Given** 一段描述问题/方案形态/适用条件/权衡/边界/何时不用的模式段落，**When** 应用 FR-004，**Then** 判为允许（承载：FR-003）。
3. **Given** 一个无法指认唯一 owner 的具体事实（owner 不存在或 owner 无法判定），**When** 应用 FR-004 的三态判定表，**Then** 判 S2 / S3 且不得入文——事实留在机器工件中（承载：FR-004）。
4. **Given** 一个为可读性必须展示的派生投影（Projection）表且携带 [[STR-001]] 指针，**When** 应用 FR-004 / FR-005，**Then** 判为允许（承载：FR-005）。

---

### User Story 2 - R1 边界四例（封闭且可判定）(Priority: P1)

一个维护者要确认 R1 不误伤既有机制的四类边界：owner 文档本身、带日期的记录、测试字面量 pin 三类不受约束；约束对象是 `docs/` 文档空间与本线命令/技能产出。四例在 owner 正文中作为封闭四元组成文，每条都可独立判定。

**Why this priority**: 边界不写进需求，R1 会与 OSOT 的三类合法重复和既有 owner 机制冲突，规则无法落地。

**Independent Test**: 对四例逐一执行边界判定（FR-008…FR-011），每例得到豁免或适用的可复算结论；对 owner 正文解析边界列表恰四项（承载：FR-007、FR-008、FR-009、FR-010、FR-011；判据：SC-001）。

**Acceptance Scenarios**:

1. **Given** 一份 owner 文档（如 `shared/definitions/` 下的定义页），**When** 应用 R1，**Then** 豁免——它就是 owner（承载：FR-008）。
2. **Given** 一条带日期的记录（`test-evidence/`、`.specify/history/` 等），**When** 应用 R1，**Then** 豁免——OSOT 合法重复（承载：FR-009）。
3. **Given** 测试中的字面量 pin，**When** 应用 R1，**Then** 豁免——OSOT 合法重复（承载：FR-010）。
4. **Given** 一份 `docs/` 文档或 `/speckit.docs` / create-docs / improve-docs 的产出，**When** 应用 R1，**Then** 在主体集内、按判别规则判定（承载：FR-011）。
5. **Given** owner 正文的边界列表，**When** 解析其成员，**Then** 恰为四项且每项可判定（承载：FR-007）。

---

### User Story 3 - R2 Readers/Purpose 声明与索引覆盖（无孤儿）(Priority: P1)

一个读者或 Agent 打开任一正式文档，开头能看到 Readers 与 Purpose；任一文档都能经索引链到达（源集 = 根入口 `README.md` 与各区域 `index.md`，按传递闭包判定，FR-013）；新增文档在同一次变更中被挂到索引上，不存在孤儿文档。

**Why this priority**: 读者是开发人员与各自 Agent——入口声明决定「这份文档为谁写、为何而读」，索引可达决定「能不能被找到」；没有这两条，文档空间的读者面不可导航。

**Independent Test**: 本线交付/修改的文档过既有 reader 面零 finding；无声明 fixture 判 `reader-declaration-missing`；未被任何索引直达的孤儿 fixture 被判红（承载：FR-012、FR-013、FR-016；判据：SC-003、SC-004、SC-005）。

**Acceptance Scenarios**:

1. **Given** 本线交付或修改的文档，**When** 运行既有 reader 面，**Then** 零 finding（承载：FR-012；判据：SC-004）。
2. **Given** 一份没有 Readers / Purpose 声明的文档，**When** 运行 reader 面，**Then** 被判 `reader-declaration-missing`（承载：FR-012；判据：SC-004）。
3. **Given** 一个不在索引链传递闭包内（源集 = 根入口与全部 `index.md`）的 fixture 文档，**When** 运行索引守卫，**Then** 被判为孤儿（红）（承载：FR-013；判据：SC-003、SC-005）。
4. **Given** reconcile 新增一份文档，**When** 该次变更完成，**Then** 该文档已在同一次变更中挂到索引上（承载：FR-013、FR-016）。

---

### User Story 4 - R2 链接可解析与 reconcile 检出断链（Priority: P1）

一个作者引用另一份文档时使用相对链接与稳定标题锚点；引用断裂会被 `/speckit.docs` 的 reconcile 检出（既有 broken-link 检出是机械最低面）；文档移动或标题改名时，入站链接的修复沿用既有 reconcile / improve-docs 的修复动作。

**Why this priority**: 链接是第一等公民；断链不被检出，索引与交叉引用就会随文档演进静默腐烂。

**Independent Test**: 一个指向不存在文件的相对链接 fixture 经 reconcile 路径被检出（`broken-link`）；受检文档的相对链接全部可解析（承载：FR-014；判据：SC-003）。

**Acceptance Scenarios**:

1. **Given** 一个指向不存在目标的相对链接 fixture，**When** 运行 reconcile 路径的验证，**Then** 产出 `broken-link` 检出（承载：FR-014；判据：SC-003）。
2. **Given** 受检文档中的跨文档引用，**When** 解析链接，**Then** 相对路径全部指向存在的目标，锚点指向稳定标题（承载：FR-014）。
3. **Given** 一次移动或标题改名，**When** reconcile / improve-docs 运行，**Then** 入站链接的修复沿用既有动作（`fix-links` / collateral repair，owner 按指针），不引入第二套修复机制（承载：FR-014、FR-018）。

---

### User Story 5 - R2 单一机器可读索引的 owner 裁决（Priority: P2）

一个维护者要确认全仓只有**一个**「全量机器可读索引」的 owner：本线裁决为 docs 根索引层（根入口 `README.md` 的分层导航 + 各区域 `index.md`）；R2 规则的规范正文 owner 唯一落 `docs/concepts/documentation-model.md` 的 R2 节（C-17），create-docs 的 Desired-State Baseline 只是「根入口 = `README.md`、覆盖全部 `docs/`」这一**事实**的指针目标（不是第二 owner），维护者为 `/speckit.docs` 的 reconcile（维护者不是 owner）；`.specify/instructions.md` 的 Documentation Map 保留为环境级关键文档指针表，不被维护为第二份全量索引。索引一致性有机械检查。

**Why this priority**: 同一导航事实出现两套索引就会漂移（XIV）；先裁决 owner，索引的维护与检查才有落点。

**Independent Test**: owner 正文含裁决句且恰点名一个索引；按 § 度量口径 SC-006 计数对象（正面指派句、句子级、含描述式裁决句）的「全量机器可读索引」所有权声明计数 = 1；Documentation Map 的非第二索引角色句可定位（承载：FR-015、FR-016；判据：SC-002、SC-006）。

**Acceptance Scenarios**:

1. **Given** owner 正文，**When** 读取裁决句，**Then** 恰点名一个机器可读索引（docs 根索引层），并显式写明 Documentation Map 不是第二份全量索引（承载：FR-015；判据：SC-002、SC-006）。
2. **Given** 全仓检索「全量机器可读索引」的所有权声明，**When** 按度量口径计数，**Then** 计数 = 1（承载：FR-015；判据：SC-006）。
3. **Given** reconcile 的 desired state 与 verification，**When** 检查索引义务，**Then** 新增/移动文档挂索引与孤儿检查在其中（承载：FR-016；判据：SC-005）。

---

### User Story 6 - 守卫、镜像与自指验收（Priority: P2）

框架的测试套件用一个契约测试以**封闭五面**锁住 R1 指针面与 R2 可机械部分（链接可解析 / 索引覆盖 / Readers+Purpose 声明 / `Source:` 指针 / owner 地标；R1 载体已由 FR-006 裁定为定向契约测试）；命令模板改动经再生成、技能与镜像经同步；本线交付的文档自身遵守 R1/R2；既有语料的既有缺口以冻结基线记录，不以「全绿」冒充合规。

**Why this priority**: 规则不引入运行时机制（Principle IX），测试与 reconcile 检查是它唯一的机械守卫；没有守卫，正文会随措辞漂移；没有基线诚实，守卫会因既有语料而永远红或被静默缩小主体集。

**Independent Test**: 五面守卫（链接 / 孤儿 / 声明 / `Source:` 指针 / owner 地标）各自的反例分别判红（三个核心反例：复制枚举 / 孤儿 / 断链）；`regen-command-copies.py --check` 与 `sync-mirrors.py --check` 相对冻结基线零新增；本线交付文档通过本线检查（承载：FR-006、FR-019、FR-020、FR-021、FR-023；判据：SC-003、SC-007、SC-010）。

**Acceptance Scenarios**:

1. **Given** 一个复制 owner 枚举且无 [[STR-001]] 指针的反例，**When** R1 守卫载体运行，**Then** 判红且可复跑（承载：FR-006、FR-020；判据：SC-003）。
2. **Given** 命令模板与技能源的改动，**When** 运行 `regen-command-copies.py --check` 与 `sync-mirrors.py --check`，**Then** docs 副本零漂移、镜像失败对集合相对冻结基线零新增（承载：FR-019；判据：SC-007）。
3. **Given** 本线交付/修改的文档，**When** 运行本线 R1/R2 检查，**Then** 通过且不新增孤儿或无声明文档（承载：FR-021；判据：SC-010）。
4. **Given** 既有语料的 R2 违规读数，**When** 建立冻结基线，**Then** 基线记录在 `test-evidence/`，语料级判据为「零新增」而非「全绿」（承载：FR-023；判据：SC-004、SC-010）。

### Edge Cases

- **无 owner 的具体事实**：指认不出唯一 owner 的具体事实（如临时统计、尚未落代码的口径）不得入文；先在代码/生成声明中给它一个 owner，再以指针引用（FR-004）。
- **表格混合两种单元**：一张表既有概念说明又有 owner 派生值 → 逐单元格判定；只有 owner 派生单元需要 [[STR-001]] 指针，概念单元不受影响（FR-004、FR-005）。
- **Source 指针自身失效**：`Source:` 行指向不存在路径 → 属指针缺陷，由 R1 机械守卫（仓库根路径解析）判红；markdown 链接断开 → 由 reconcile 的 broken-link 检出捕获（FR-014）；锚点失效不宣称已机械保证（A-07）。三者同属指针缺陷类，不引入第二套修复机制。
- **索引循环但无索引起点**：A 链 B、B 链 A，但二者均不在任何索引链（源集 = 根入口与全部 `index.md`）的传递闭包内 → 仍判孤儿（FR-013）。
- **规则落位前的正文载体**：R1/R2 正文在落位前仅存在于本规格（设计来源，例外集成员）；落位后 owner = documentation-model 正文，本规格不回写（A-12、FR-017）。
- **Documentation Map 与根索引不一致**：以根索引为到达性判据；Map 的过期行按指针缺陷处理（不解析即为缺陷），不构成第二索引（FR-015）。
- **notes 与正式文档的差异**：notes 由其既有 frontmatter 与生命周期治理，Readers/Purpose 不适用；其可达性经 `docs/notes/index.md` 检查（A-03、FR-013）。
- **既有语料已不合规**：不以全绿作判据；缺口冻结为基线并具名记录，零新增为判据（FR-023）。
- **自指**：documents-model 新增节自身描述 R1/R2 时必须用指针引用 owner 事实（例如不重列六类目录——指向 create-docs 基线），不得以复述规避自身规则（FR-021）。
- **锚点完整性未纳入机械检查**：机械最低面是路径解析（既有 broken-link）；「锚点 MUST 指向稳定标题」的义务由评审维度验证（plan 已裁定不纳入机械检查，A-07），MUST NOT 把它宣称为已机械保证（FR-014）。

## Requirements *(mandatory)*

### Functional Requirements

#### R1 判别与行文（US1）

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的委托原文（一处引文），MUST NOT 改写、摘要或翻译。**可复算判据**：引文逐字出现在 `**Input**` 行内且无增删改（SC-009）。
- **FR-002**: 本规格 MUST 逐字承载派发简报 §2 的 R1 与 R2 规范正文（§ 规则正文 的逐条内容），作为 FR 解读的规范基准；MUST NOT 在承载时改写、合并或删减条目。**可复算判据**：§R1 / §R2 各行与简报逐字一致（SC-009）。
- **FR-003**: `docs/` 文档空间中的文档 MUST 承载**抽象设计模式**（问题、方案形态、适用条件、权衡、边界、何时不用）、概念与导航——文档是「为什么与怎么做」的抽象层。可被代码或机器工件（代码、生成的声明、带日期的记录）权威记录的**具体事实**——枚举清单、计数、阈值、字段/配置字面量、版本号、文件清单、schema 细节——当已有一个 owner 时 MUST NOT 在文档中复制一份，MUST 按路径/锚点指针引用；判别与形态由 FR-004、FR-005 给出。**可复算判据**：按 FR-004 输出三态，模式段落判允许、复制具体事实判违规。
- **FR-004**: 「具体信息」的判别 MUST 可复算，由**适用范围句 + 两问 + 唯一三态判定表**构成（analyze 联合修复，2026-12-11：消除 owner=none 分支上「禁止」与「允许」并存的二义）。**适用范围**：判别只作用于**取值陈述单元**——主张或复现 FR-003 所列具体事实类（枚举清单 / 计数 / 阈值 / 字面量 / 版本号 / 文件清单 / schema 细节）之一的文本单元；单元粒度 = 表格 → 单元格（混合表格逐单元格）、列表 → 列表项、其余散文 → 段落。不主张这类取值的模式论述（问题、方案形态、适用条件、权衡、边界、何时不用、概念、导航）不在判别范围，直接判**非具体事实（允许）**。**问 1（Owner question）**：按 OSOT owner 选择次序（按指针；带日期的记录不是 owner，从记录复制的事实按其真实 owner 判定），该取值是否存在唯一可指认的 owner？三值：**找到** / **不存在** / **无法判定**（存在并列候选且 OSOT 次序不能裁决，或既有信息不足）。**问 2（Drift question）**：仅在问 1 = 找到时求值——owner 内容变化而本文档不变时，该文本是否会过时？**三态判定表（唯一表体；requirements / 契约 / 任务三处只引用本表、不另立分支；S1 的派生投影 MUST 携带 [[STR-001]] 指针，见 FR-005）**：

| 判定态 | 条件 | 处置 |
|--------|------|------|
| S1 具体事实（owner 找到） | 问 1 = 找到 且 问 2 = 是 | 只可指针引用（FR-005）；为可读性展示的派生投影 MUST 携带 [[STR-001]] 指针。问 2 = 否（单元不复现 owner 当前取值）→ 非具体事实（允许） |
| S2 无 owner 的具体事实（owner 不存在） | 问 1 = 不存在 | **MUST NOT 入文**——先在代码 / 机器工件中建立 owner，再以指针引用 |
| S3 无法判定（owner 无法判定） | 问 1 = 无法判定 | **MUST NOT 入文**（按 S2 保守处置）；owner 裁定后重判 |

**复核程序**：两个独立复核者（至少一名非该文本作者）按本表逐单元独立判定并记录；判定不一致 → 该单元按 S3 处置并记录分歧（落评审记录，不进 pytest），直至第三方按本表裁定。**可复算判据**：对样例逐单元输出 S1 / S2 / S3 三态且与预期一致；三处（requirements / 契约 C-04 / 任务 T007）引用同一表体、无第二份分支定义。
- **FR-005**: 引用形态 MUST 封闭：**允许**——路径、标识符、命令名、指向 owner 的链接句、带 [[STR-001]] 指针的派生投影表；**禁止**——会被漂移的列表/值/计数/枚举正文（不附带可解析指针的复制形态）。**[[STR-001]] 指针行文法（clarify 2026-12-11；analyze 联合修复：行级解析封闭，2026-12-11）**：(a) **形态**：独立一行（允许 `>` 引用前缀），行首字面量 `Source:`（区分大小写），标记后为单个空格，随后是**恰一个**反引号包裹的仓库根相对路径 token（可选 `#<anchor>` 片段）。(b) **路径形 token 计数**：行内反引号 token 中形如仓库根相对路径（含可选锚点）者 MUST 恰为 1；自由说明 MAY 含反引号包裹的标识符/命令名，MUST NOT 含第二个路径形 token；两个及以上路径形 token → 违规（多 owner MUST 用多行 `Source:`）。(c) **目标**：路径 MUST 按仓库根解析存在且为**文件**（目录路径 → 违规）；锚点若给出 SHOULD 指向稳定标题（锚点完整性不宣称机械保证，评审维度，A-07）。(d) **放置**：与派生投影紧邻——表格用表正前或正后一行（两者之间无空行）；段落/枚举用同段末尾；**表格列不是允许形态**。(e) **投影完备性**：派生投影的每个 owner MUST 被至少一行 `Source:` 点名；缺任一 owner 行 → 违规。(f) **示例形态**：文法示例与反例示范 MUST 置于 fenced code block（围栏）内，围栏内同形行不参与行级判定；围栏外出现的 `Source:` 行即受检指针行。(g) **投影新鲜度**：指针只保证 owner 可指认与路径可解析；投影值的新鲜度不在本线机械保证范围（评审与 reconcile 承担），过期投影的发现通道 = R1 语义评审与后续 reconcile 运行。`Source:` 路径解析失败由 R1 机械守卫判红，markdown 链接断链仍由 reconcile 的 broken-link 承担——两者同属 FR-014 的指针缺陷类，不引入第二套机制。**可复算判据**：文法按 (a)–(f) 行级解析；缺失指针反例判红、(b)/(c) 任一不满足判红（SC-003）。
- **FR-006**: R1 MUST 有可机械检查的守卫，且载体已**终裁**（clarify 2026-12-11；analyze 联合修复收编残留三选一）：唯一载体 = `tests/contract/` 下的定向契约测试 `tests/contract/test_docs_pattern_discipline.py`（与 FR-020 同一模块），对「复制 owner 枚举且无 [[STR-001]]」反例判红。既有 duplicate 面（`scripts/python/doc-consistency-check.py --owner-path`）保留为**可选的补充消费**，不单独承担判红义务，也不构成并列候选。守卫 MUST 足以让 SC-003 的反例判红。**可复算判据**：载体路径在 plan 的 Expected Artifact Set 中具名（单一具名路径）；反例判红可复跑。FR-020 的五面守卫与本条同属一个模块，不存在「至少一个方向」的替代路径。

#### R1 边界四例（US2）

- **FR-007**: R1 的边界 MUST 在 owner 正文中以**封闭四元组**成文且逐项可判定：① owner 文档本身不受约束；② 带日期的记录不受约束；③ 测试字面量 pin 不受约束；④ 约束对象是 `docs/` 文档空间（以及 `/speckit.docs` 与 create-docs/improve-docs 的产出）。MUST NOT 增删成员。**可复算判据**：解析 owner 正文的边界列表恰四项，每项与 FR-008…FR-011 的判据一一对应。
- **FR-008**: `shared/definitions/` 等 **owner 文档**本身不受 R1 约束（它们就是 owner）；R1 主体集 MUST 排除 owner 文档路径。**可复算判据**：owner 路径样例应用判据 → 豁免；守卫主体集不含 owner 文档路径。
- **FR-009**: **带日期的记录**（evidence、verification、review、history——如各特性 `test-evidence/`、`.specify/history/`、`.specify/session/`、`.specify/feedback/`）是 OSOT 合法重复，不受 R1 约束；R1 主体集 MUST 排除它们。该豁免继承 OSOT 第三类合法重复的限定（analyze 修复，2026-12-11）：记录被**援引为现行权威**（current reality）时，其所载事实按真实 owner 判定，记录本身不是 owner——`docs/decisions/` 的 ADR 是带日期的记录，被现行援引时同此判定。**可复算判据**：dated-record 样例应用判据 → 豁免；记录内容的复制体（实入 `docs/` 正文的转录）不被豁免，按 FR-004 判定。
- **FR-010**: 测试中的字面量 pin（`tests/` 下的固定期望值）是 OSOT 合法重复，不受 R1 约束。**可复算判据**：测试文件样例应用判据 → 豁免。
- **FR-011**: R1 的约束对象 MUST 恰为 **`docs/` 文档空间**（以及 `/speckit.docs` 与 create-docs/improve-docs 的产出）；四元组第④项 MUST 以正面的主体集定义成文。**可复算判据**：owner 正文含主体集定义句；守卫主体集 ⊆ `docs/` 与两个技能产出位置；非文档空间路径（`shared/`、`.specify/`、`tests/` 等）不在主体集。

#### R2 声明与索引（US3）

- **FR-012**: docs 空间中的正式文档（A-03）MUST 在开头（复用既有 reader 面的非空行窗口；窗口常量归既有引擎 `scripts/python/doc-consistency-check.py` 的 reader 面，按指针——owner 页 R2 节 MUST 以指针表述、MUST NOT 重列窗口数值，analyze 修复）声明两条非空行——**Readers（读者）** 与 **Purpose（目的）**。具体标记形态 MUST 与既有 reader 面基线一致（`**Readers**:` 与 `**Reading scenario**:` 两行；Purpose 由 Reading scenario 行承载其目的与触发场景），MUST NOT 引入第三套并行声明形式，也**不存在「等价扩展」通道**（analyze 修复：删除与机械面互斥的开放选项）。「Readers/Purpose 两行」是本规格对上述两标记行的简称，第二个标记的逐字形为 `**Reading scenario**:`。项目根保留入口文档同受本声明义务（其既有缺口按 FR-023 冻结基线；本线不改写根入口文件）。**可复算判据**：受检文档在既有 reader 面零 finding；无声明文档被判 `reader-declaration-missing`（SC-004）。
- **FR-013**: 每个 docs 空间正式文档（A-03）MUST **可被索引到达**；**到达性的唯一判定 = 索引链传递闭包**（analyze 联合修复，2026-12-11）：**索引节点** := 根入口 `README.md` 与全部 `index.md` 文件；**源集** := 索引节点集。**可达集 R** := 源集在「索引节点文件级链接」关系下的传递闭包——最小集合满足：源集 ⊆ R；若 f ∈ R 且 f 是索引节点，且 f 中的 markdown 链接（相对路径、锚点剥离）指向仓库内**存在的文件** g，则 g ∈ R；目录链接、纯锚点与外部 URL 不产生边。**孤儿谓词**：orphan(D) ⟺ D ∈ 正式文档集 ∧ D ∉ R；A↔B 循环互链但不在任何源集链上 → 仍判孤儿。**根入口与索引节点**是源集成员（恒在 R 内，免到达性义务）；根入口以**分层导航**覆盖 `docs/`——「根入口索引全部 `docs/`」是经区域索引下游链的**覆盖义务**，不是逐文件直链义务（该事实的 owner 是 create-docs Desired-State Baseline，按指针）。新增文档 MUST 在同一次变更中被挂到索引上——**不允许孤儿文档**；本仓不新建 `docs/index.md`（FR-015）。**可复算判据**：对每份正式文档按上述谓词判定；孤儿 fixture 判红（SC-003）；变更集文档相对冻结基线零新增。
- **FR-014**: 跨文档引用 MUST 路径可解析（相对链接）且锚点 **MUST** 指向稳定标题（强度统一，analyze 修复：义务为 MUST、验证归评审——plan 已裁定锚点完整性不纳入机械检查）；引用断裂 MUST 在 `/speckit.docs` 的 reconcile 中被检出——机械最低面是既有 broken-link 检查（相对链接目标缺失即检出，锚点剥离）。锚点完整性 MUST NOT 被宣称为已机械保证。**可复算判据**：断链 fixture 经 reconcile 路径被检出（SC-003）；受检文档的相对链接全部可解析；锚点稳定性由评审维度记录（FR-020 评审维度）。
- **FR-015**: 单一机器可读索引 MUST 有且只有一个 owner。**所有权分层（唯一读法；analyze 联合修复，2026-12-11）**：**索引面 owner（唯一）= docs 根索引层**——根入口 `README.md` 的分层导航（经索引链覆盖全部 `docs/`，FR-013）加各区域 `index.md`；**R2 规则的规范正文 owner = `docs/concepts/documentation-model.md` 的 R2 节（唯一；C-17）**；create-docs 的 Desired-State Baseline 是「根入口 = `README.md`、覆盖全部 `docs/`」这一**事实**的 owner（按指针引用）——它不是 R2 规则的所有权声明，也不构成第二 owner；**维护者** = `/speckit.docs` 的 reconcile（维护者不是 owner）。`.specify/instructions.md` 的 **Documentation Map** MUST NOT 被维护为第二份全量索引；它的角色保留为环境级「关键文档指针表」，其生成/刷新归其既有生成流程。Agent 导航 MUST 经由该单一索引，而非整树扫描。**可复算判据**：owner 正文以裁决句点名唯一索引并写明 Documentation Map 的非第二索引角色；按 § 度量口径的 **SC-006 计数对象**（正面指派句、句子级、含描述式裁决句；反面角色句不计）计数「全量机器可读索引」所有权声明 = 1（SC-006）。**裁决理由与去重路径（clarify 裁决，2026-12-11）**：选择 docs 根索引层的理由——(a) 覆盖面对齐 R2 主体集，且「`README.md` → Root entry; indexes all of `docs/`」是 create-docs Desired-State Baseline 的既有 owner 事实（选它零规则变更）；(b) 维护引擎匹配 R2 的「由 reconcile 维护」要求——Documentation Map 由 `/speckit.instructions` 生成（位于生成工件层；FR-019 禁止手改生成物，docs 命令也 MUST NOT 直接编辑兼容指令别名）；(c) 单一写者——README 与区域 `index.md` 是 reconcile 写入的人工维护内容，生成式索引会随再生成漂移。去重路径（无数据迁移，只有角色约束）：(i) Map 只保留环境级关键文档行，MUST NOT 逐文件枚举 `docs/`；(ii) Map 的刷新归 `/speckit.instructions` 既有生成流程，`/speckit.docs` 仅按既有句 dispatch、不直接编辑；(iii) 角色句唯一落位 documentation-model.md 的 R2 节；(iv) SC-006 计数 = 1，不新建 `docs/index.md`。
- **FR-016**: 索引 MUST 由 `/speckit.docs` 的 reconcile 维护（而非人工记忆）：reconcile 的 desired state MUST 包含「新增/移动文档挂到根入口或其区域 index.md」与「缺失区域 index.md 的收敛动作」；索引一致性 MUST 有机械检查（孤儿检查 + 索引链接可解析 + 声明存在）。**可复算判据**：命令/技能文本含该义务的指针接线（FR-018）；机械检查存在且 fixture 判红（SC-005）。

#### 落点、接线与两顶帽子（US5、US6）

- **FR-017**: R1 与 R2 的**规范正文** MUST 只落在 `docs/concepts/documentation-model.md`（或其明确声明的子 owner），全仓计数 = 1；`templates/commands/docs.md`、create-docs / improve-docs 与其余位置 MUST 按路径 + 节锚点指针引用，MUST NOT 复述规范正文。**可复算判据**：按度量口径的规范正文计数 = 1；命令/技能变更只含指针句（SC-001、SC-002）。**落位纪律与 owner 页关系（clarify 2026-12-11；比较形态 analyze 修复，2026-12-11）**：落位形态为 `docs/concepts/documentation-model.md` 的**增量节**（R1 内容纪律节 + R2 导航与索引纪律节），既有节字节级保持不变（另按 FR-021 补 Readers/Purpose 两行声明）；两技能与命令的引用形态 = 仓库路径 + 节锚点（`docs/concepts/documentation-model.md#<anchor>`）。**「既有节字节级保持不变」的判定形态**（containment claim 的可判定化）：baseline referent = `BASELINE` 提交中的该文件；比较单位 = 既有六节（各 `##` 节）正文字节串；判据 = `git diff BASELINE..HEAD -- docs/concepts/documentation-model.md` 在既有节区域**零删除行、零修改行**，新增行仅允许两处——(α) 文件标题引文块之后、首个 `##` 节之前的 Readers/Purpose 两行声明（插入锚点固定）；(β) 文件末尾追加的两个新 `##` 节；**(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行**（analyze 回环 3 修复，2026-12-11）。owner 页自身作为 R1/R2 的 owner 文档受 FR-008 边界①豁免（其规则正文即 owner 内容）；但新增节 MUST NOT 重列其他 owner 的枚举/值（自指，FR-021）——**「重列」的操作判定**：只允许**纯指针句**（owner 路径 + 锚点 + 角色名）；MUST NOT 以列表/枚举/表格成组出现其他 owner 枚举的两个及以上成员名，MUST NOT 写出阈值/计数的具体数值；**「存量重复不被扩大」的比较单位** = 基线枚举成员名集合，新增节对该集合的命中 MUST 为空。**「命中」的作用域（analyze 回环 3 修复，2026-12-11）**：命中判定只针对**枚举成员名的复制**——(a) 以列表/枚举/表格成组（≥2 成员）重述他 owner 的枚举；(b) 以某个成员名作为其所属枚举的代表复列；**规则句自身的必需指称不计入命中**——R2 索引纪律句为定义源集 / 可达性 / 根入口角色而指称 `README.md`、`index.md` 是规则的构成要件（FR-013 的源集定义与 FR-015 的裁决句正需要该指称），不是对他 owner 枚举的重述；判据 = 新增节对基线枚举成员名的命中（按上述作用域）为空。指针目标按 owner 归属：保留文件名 → **宪法 X**（按指针）；六类目录 / notes 生命周期 / 根条目登记表 → create-docs Desired-State Baseline（按指针）；reader 窗口阈值 → 既有 reader 引擎（按指针）。既有节与该基线枚举的存量重复记为基线观察（2026-12-11 clarify 会话），不在本线收敛、也不被新增节扩大。
- **FR-018**: 交付接线 MUST 是**增补**：`templates/commands/docs.md` 与 create-docs / improve-docs 的既有流程结构 MUST NOT 被重写；本线只在其中加入对 R1/R2 owner 正文的指针，以及 reconcile 的索引维护 / 检查义务（FR-016）。**可复算判据**：既有节与流程步骤保留；diff 为指针与义务增量。
- **FR-019**: 两顶帽子 MUST 成立：命令模板改动经 `scripts/python/regen-command-copies.py` 再生成 per-tool 副本；技能源编辑在 `skills/external/`，`.specify/skills/` 镜像经 `scripts/python/sync-mirrors.py` 生成；MUST NOT 只手改副本或镜像。**可复算判据**：`regen-command-copies.py --check` 对 docs 副本零漂移；`sync-mirrors.py --check` 失败对集合相对冻结基线零新增（SC-007）。

#### 守卫、自指与范围（US6）

- **FR-020**: 守卫 MUST 为 `tests/contract/` 下的 pytest 契约测试 `tests/contract/test_docs_pattern_discipline.py`，MUST 承载下列**封闭五面全部**（缺一面即不满足；analyze 联合修复：取消「至少一项」的最低面表述，与切分段统一为一个封闭面集），每面至少一个反例判红、可复跑；守卫 MUST 经唯一入口 `scripts/bash/run-tests.sh` 运行；MUST NOT 新增 linter 服务、常驻进程或第二套离线扫描器；断言只判文档结构与集合，不判运行时行为。R1 的机械面是其中 face 4 / face 5（载体已由 FR-006 终裁，不再三选一）。**可复算判据**：五面各自的反例判红可复跑（SC-003、SC-005）；缺失任一面即失败。**可机械范围切分（clarify 2026-12-11；analyze 统一面集）**：(i) **链接可解析**——变更集内 docs 文档的相对 markdown 链接目标存在 + 断链反例判红；(ii) **索引覆盖/孤儿**——孤儿反例判红（按 FR-013 的传递闭包谓词）+ 变更集文档的基线相对零新增（读取 `test-evidence/` 冻结基线做名称级集合差，方向 = `current − baseline`）；(iii) **Readers/Purpose 声明**——复用既有 reader 面语义（非空行窗口常量归引擎、按指针；`**Readers**:` / `**Reading scenario**:` 两行、值非空），无声明反例判红 + 变更集文档零 finding；(iv) **R1 指针面**——派生投影缺失 [[STR-001]] 指针的反例判红 + **围栏外** `Source:` 行的仓库根路径可解析（按 FR-005 文法；目录路径、两路径形 token 判红）；(v) **owner 文本结构地标**——R1 节含两问判别、恰四项边界与无 owner 不入文；R2 节含单一索引裁决句与 Documentation Map 非第二索引角色句。**评审维度（不进 pytest）**：锚点完整性与稳定性、R1 的语义判断（模式 vs 具体事实的边界情形、混合表格逐单元判定、三态判定表的存在与三态归属）、Map 角色句之外的叙事一致性、冻结基线的诚实性、投影新鲜度。pytest 断言只判文档结构与集合，不判运行时行为。
- **FR-021**: **自指**：本线交付/修改的文档（含 documentation-model 新增节与命令/技能中的指针）MUST 自身满足 R1（模式论述与指针形态，不复制 owner 枚举）与 R2（Readers/Purpose 声明；不新增孤儿）。既有文档的既有缺口不因本线扩大；本线 MUST NOT 新造孤儿或无声明文档。**可复算判据**：对变更集内文档运行本线检查 → 通过；变更前后孤儿 / 无声明集合差为空（SC-010）。
- **FR-022**: 范围纪律：变更集 MUST ⊆ plan 的 Expected Artifact Set **∪ 证据落点类**，且该并集 MUST ⊆ requirements 的允许差异集 ①–⑩（analyze 联合修复：证据落点类 = 本 spec 子树内的证据落点——`test-evidence/` 与 `notes/` 子树，加 spec 根 `coverage-baseline.txt`（T003 覆盖基线冻结产物）——**族类，不逐件枚举**，不构成 EAS 的第三套成员枚举）；本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）亦属证据落点类（analyze 回环 4 修复）；MUST NOT 修改 `.specify/constitution.md` 与范围外的命令/技能；MUST NOT 新增功能性脚本；若必须新增/修改脚本，MUST 满足脚本接口契约（`-h/--help`、`--version`、拒绝未声明选项；owner 按指针）。**可复算判据**：变更集判定三合取成立——① 变更集 ⊆ EAS ∪ 证据落点类；② EAS ∪ 证据落点类 ⊆ 允许差异集 ①–⑩；③ 变更集 ⊆ 允许差异集 ①–⑩（SC-008）。
- **FR-023**: 读数 MUST 采用**相对基线**：既有语料的 R2 违规（无声明 / 孤儿）与镜像、测试的既有失败 MUST 在编辑前一次性冻结为基线并记录于 `test-evidence/`；比较用名称 / 集合级差，MUST NOT 以条数相等或「全绿」代替；MUST NOT 通过缩小主体集或跳过检查制造假绿。**可复算判据**：基线文件存在、比较读数可复算、零新增违规（SC-004、SC-010）。**存量处置口径（clarify 裁决，2026-12-11）**：冻结基线文件即存量缺口的**记账载体**——编辑前一次性采集并**具名列项**（孤儿清单、无声明清单、既有 broken-link 清单；名称级，非仅计数）；本线 MUST NOT 修复存量（修复会触碰允许差异集 ①–⑩ 之外的路径），也 MUST NOT 另建 TODO/parked-idea 工件（TODO 存储不在允许差异集内）；收敛由后续 `/speckit.docs` 运行按 FR-016 的 desired state 执行。

### 显式排除项（Out of Scope）

- **不实现全文检查器**：不新增 linter 服务、常驻进程、评分器或新流程步骤；R1 的机械面由定向契约测试的 face 4 / face 5 承载（FR-006、FR-020），非机械部分由评审 + checklist 承担。
- **不收敛既有语料**：91 份正式文档的声明与索引缺口不在本线收敛；缺口冻结为基线，收敛由后续 `/speckit.docs` 运行按 reconcile 执行（FR-023、A-08）。
- **不重写既有流程**：create-docs / improve-docs 的流程结构不重写，只增补指针与义务；不改范围外的命令与技能（FR-018、FR-022）。
- **不手改生成物**：per-tool 副本、技能镜像与 `docs/.speckit/` 运行工件只经既有生成器产生或由 reconcile 写入（FR-019）。
- **不新建根索引文件**：既有根入口 `README.md` 即根索引；不新建 `docs/index.md`（FR-013、FR-015）。
- **本阶段为文档型阶段**：不跑测试，测试预算 `not-run-docs-only`（A-11）。

### Key Entities *(include if requirement involves data)*

- **Design Pattern（设计模式）**：问题、方案形态、适用条件、权衡、边界、何时不用构成的抽象单元；文档的正当内容。
- **Concrete Fact（具体信息）**：由唯一 owner 设定、会随 owner 漂移的具体事实（枚举、计数、阈值、字面量、版本、清单、schema）；只可指针引用或作为带 [[STR-001]] 的派生投影。
- **Pointer（指针）**：路径、标识符、命令名或指向 owner 的链接句；[[STR-001]] 是派生投影的指针标记。
- **Owner（事实 owner）**：按 OSOT owner 选择次序确定的事实权威点。
- **Projection（派生投影）**：为可读性在文档中展示的 owner 派生表或枚举；必须携带指针。
- **Documents Space（文档空间）**：宪法 X 管理的文档空间——项目根保留入口与 `docs/` 树；R1/R2 的主体集。
- **Index（索引）**：根入口 `README.md` 与各区域 `index.md`；R2 的到达性载体。
- **Machine-Readable Index（机器可读索引）**：本线裁决的单一 owner 全量索引 = docs 根索引层。
- **Readers/Purpose Declaration（读者/目的声明）**：文档开头的两条非空声明行；形态与既有 reader 面基线一致。
- **Reconcile（收敛）**：`/speckit.docs` 的观察—差异—干跑—收敛—验证循环；索引维护与断链检出的执行位置（既有定义按指针）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文范围**：派发简报 §1 的一处引文即委托原文，逐字进入 `**Input**`（FR-001）。
- **A-02 R1/R2 正文不精化**：简报 §2 的 R1 / R2 正文逐字承载（§ 规则正文）；FR 是可判定解读，冲突时以正文为准；本线不做措辞精化。
- **A-03 R2 主体集**：FR-012…FR-016 的「每个文档」适用于**正式文档集**——`docs/` 六个正式类型目录（递归，含各 `index.md`）与项目根保留入口文档；`docs/notes/` 由其既有 frontmatter 与生命周期治理（可达性经 `docs/notes/index.md` 检查）；`docs/archive/`、`docs/assets/`、`docs/public/`、`docs/.speckit/` 为非文档 / 历史 / 生成物，不适用 Readers/Purpose 声明。**根入口与索引节点的判定**（analyze 修复，2026-12-11）：根入口 `README.md` 与全部 `index.md` 是 R2 到达性的**源集成员**，免到达性义务（自指问题不复存在）；根保留入口文档的 **Readers/Purpose 义务适用**，其既有缺口按 FR-023 冻结基线。
- **A-04 索引单一 owner 裁决**：裁决为 docs 根索引层（FR-015）；Documentation Map 保留为环境级关键文档指针表，其刷新归其既有生成流程（dispatch，不直接手改）。clarify 复确认并补裁决理由与去重路径（FR-015 对应段，2026-12-11）。
- **A-05 R1 判别规则的操作形态**：采用简报示例作操作规则——owner 集内表格 / 枚举必须带 [[STR-001]] 指针；无法指认 owner 的具体事实不得入文（FR-004、FR-005）。clarify 已把操作规则细化为 `Source:` 指针行文法与最小字段（FR-005，2026-12-11）。
- **A-06 Readers/Purpose 形态**：复用既有 reader 面基线（`**Readers**:` / `**Reading scenario**:`），Purpose 由 Reading scenario 行承载；不引入第三形式，也不存在「等价扩展」通道（C-12 的机械面只认两标记；analyze 修复，2026-12-11）（FR-012）。
- **A-07 机械守卫载体裁定（已终结，analyze 收编）**：R1 方向的载体已由 clarify 终裁为**定向契约测试**（FR-006：`tests/contract/test_docs_pattern_discipline.py`，单一具名路径，与 FR-020 同一模块），**不再是三选一开放项**；锚点检查深度已由 plan 裁定为**不纳入机械检查**（评审维度承担，A-07 的 plan 裁定已落定，见 FR-014）；五个可机械断言面与评审维度的切分见 FR-020（2026-12-11）。
- **A-08 既有语料处置**：既有语料不收敛；缺口冻结为基线（FR-023），收敛由后续 `/speckit.docs` 运行执行；baseline referent 与允许差异集见 § Success Criteria 的度量口径。clarify 已裁定记账载体 = 冻结基线文件（具名列项），不另建 TODO 工件（FR-023，2026-12-11）。
- **A-09 特性绑定**：requirements 阶段按派发简报 §0 建立 Feature 124（索引行 + 详情文件，读数 `Draft`）；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑。clarify 复扫结果：保留绑定——近期 115–123 行无重叠主题（2026-12-11，见 § Clarifications）。
- **A-10 交付面**：以派发简报 §4 为下限；plan 收敛精确路径；镜像与副本只经既有生成器产生（FR-019）。
- **A-11 测试与证据**：守卫为 pytest；本阶段为文档型阶段，测试预算 `not-run-docs-only`；SC 证据读取在后续阶段的实现树上采集（FR-020、FR-023）。
- **A-12 规则自指与设计来源**：本规格是**设计来源**（dated design source），逐字承载规则正文不构成 R1 违规（例外集 (iv) 同型）；规则落位后运行时 owner = documentation-model 正文，本规格不回写。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（守卫测试的收集与执行） | signed-contract | CPython / pytest 上游；本仓既有入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-11）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 守卫经唯一入口运行，失败名相对冻结基线零新增（SC-003、SC-010） | FR-020, FR-023 | EP-005 |
| RS-002 | 命令副本再生成（模板 → per-tool 副本） | signed-contract | 本仓既有脚本（本特性只消费，零改动） | 既有脚本在位（2026-12-11 实测）；零改动 | `scripts/python/regen-command-copies.py` | `--check` 对 docs 副本零漂移（SC-007） | FR-019 | EP-004 |
| RS-003 | 镜像同步（框架源 → `.specify/` 运行时副本） | signed-contract | 本仓既有脚本（本特性只消费，零改动） | 既有脚本在位（2026-12-11 实测）；零改动 | `scripts/python/sync-mirrors.py` | 失败对集合相对编辑前基线零新增漂移（SC-007） | FR-019 | EP-004 |
| RS-004 | 断链检出（既有 `validate` 的 broken-link 检查） | signed-contract | create-docs 既有引擎（本特性只消费，零改动） | 既有引擎在位（2026-12-11 实测）；零改动 | `skills/external/create-docs/scripts/docs-utils.py` | 断链反例经 reconcile 路径被检出（SC-003） | FR-014, FR-020 | EP-003 |
| RS-005 | 读者声明与 owner 复制检查（既有 reader / duplicate 面） | signed-contract | 既有检查器（本特性只消费，零改动） | 既有检查器在位（2026-12-11 实测）；零改动 | `scripts/python/doc-consistency-check.py` | 受检文档 reader 面零 finding；duplicate 面可作 R1 机械方向（SC-003、SC-004） | FR-006, FR-012, FR-020 | EP-003 |
| RS-006 | R1 规范正文（documentation-model 新增节） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 结构守卫与规范正文计数 = 1（SC-001） | FR-003, FR-004, FR-005, FR-007, FR-008, FR-009, FR-010, FR-011, FR-017 | EP-001, EP-002 |
| RS-007 | R2 规范正文（documentation-model 新增节） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 结构守卫、单一 owner 裁决与计数（SC-002、SC-006） | FR-012, FR-013, FR-015, FR-016, FR-017 | EP-001, EP-002 |
| RS-008 | R1/R2 机械守卫模块（`tests/contract/` 契约测试） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 三反例判红、受检文档绿、经唯一入口运行（SC-003、SC-005、SC-010） | FR-006, FR-013, FR-016, FR-020, FR-021 | EP-005, EP-006 |
| RS-009 | 命令 / 技能指针接线（docs 命令、create-docs / improve-docs 义务增量） | in-scope | 本特性 | 不适用（仓内文档交付） | — | 结构契约不削弱、指针句可定位（SC-001、SC-002、SC-007） | FR-016, FR-018 | EP-001 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`Input` 字段的逐字文本义务）、FR-002（规则正文的逐字承载义务）、FR-022（范围纪律与脚本接口契约的条件义务）均不消费任何运行时能力；它们的验收分别由 SC-009、SC-001 / SC-002 与 SC-008 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `docs/concepts/documentation-model.md` 是文档空间模型的 owner 页，能在不与其既有内容冲突的前提下承载 R1/R2 规范正文 | 本规格 § 现状锚点（页面在位、声明为 formal home，2026-12-11） | verified | — |
| EP-002 | 根入口 `README.md` 存在并以导航表索引 `docs/`（create-docs 基线 item 1 的读法），docs 根索引层可作单一机器可读索引 owner | 本规格 § 现状锚点（4 份根保留入口在位；导航表实测） | verified | — |
| EP-003 | 既有检查器提供 broken-link 检出与 reader / duplicate 面，路径可解析、接口可消费 | 本规格 § 现状锚点（`docs-utils.py --action validate` 与 `doc-consistency-check.py` 的四面与 `--help`，2026-12-11） | verified | — |
| EP-004 | `regen-command-copies.py` 与 `sync-mirrors.py` 覆盖本线触达的源（docs 命令四份 per-tool 副本；create-docs / improve-docs 镜像） | 待 plan 阶段实测：对既有副本与镜像对取证 | unverified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/` 新增守卫，且既有失败名可冻结为名字级基线 | 待 plan 阶段实测收集与基线冻结 | unverified | — |
| EP-006 | 既有语料对 R2 声明与区域索引大体未合规（Readers 1/95 A-03 正式文档集，六类内 1/91；4 处 index.md），语料级判据必须用冻结基线而非全绿 | 本规格 § 现状锚点（2026-12-11 实测；分母换算见该节「两套分母」句） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § 边界 列出的 `037` / `087` / `051` / `113` / `120` / `079`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

**度量口径（本段是 SC-001 / SC-002 / SC-006 / SC-008 / SC-010 的计数单位、扫描范围、基线 referent、判别规则与例外集的唯一 owner 句）**

- **基线 referent（`BASELINE`）**：以 `git log --format=%H --diff-filter=A -- .specify/specs/124-docs-pattern-discipline/requirements.md` 取本规格首次加入提交，其**第一父提交**即 `BASELINE`（本阶段读数 = 派发 stage_base `4b7de3a5b`）；被判定提交（`HEAD`）是被测量的那棵树。比较区间一律 `BASELINE..HEAD`，MUST NOT 用裸 `git diff` 作比较。
- **变更集（change set）**：`git diff --name-only BASELINE..HEAD` 与 `git ls-files --others --exclude-standard` 的**并集**（未跟踪文件计入）；计数单位是**文件路径**，一个路径计 1。
- **全仓扫描范围（repo scan）**：仓库根起 `git ls-files` 的全量跟踪文件，排除 `.specify/.gitignore` 声明的运行时忽略集（按该文件指向，不另列成员）。
- **「R1/R2 规范正文」判别规则与允许例外集（SC-001 / SC-002）**：一段文本构成规范正文，当且仅当**同时**满足：(a) 位于 repo scan 范围内；(b) 以规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）**自行给出** R1 的判别规则 / 引用形态 / 四例边界，或 R2 的声明规则 / 索引可达规则 / 链接规则 / 单一 owner 裁决的实质内容；(c) 未把规范内容的唯一来源让渡给 `docs/concepts/documentation-model.md`（或其明确声明的子 owner）。**允许例外集（命中亦计 0）**：(i) 机器再生成的副本——由 `scripts/python/sync-mirrors.py` 从已提交框架源逐字节生成且与源一致的文件；(ii) 测试字面量——`tests/` 下测试中的固定期望值；(iii) 带日期的记录——`.specify/history/`、`.specify/session/`、`.specify/feedback/`、各特性的 `test-evidence/` 与历史阶段记录；(iv) 本特性自身的规格与设计制品——`.specify/specs/124-docs-pattern-discipline/` 下的 requirements / plan / tasks / contracts / checklists，它们是设计来源，MUST NOT 被读作运行时 owner；(v) **特性索引与摘要**——`.specify/features.md` 的特性行与 `.specify/features/<ID>.md` 特性详情页中的摘要 / 状态 / 历史段落（索引与摘要类，MUST NOT 被读作运行时 owner；其中带日期的阶段记录同 (iii) 豁免）——analyze 修复：本线自身注册表与详情页的元数据重述因此计 0，SC-001 / SC-002 的计数 = 1 可复算。
- **「全量机器可读索引」所有权声明计数对象（SC-006 专用；analyze 修复，2026-12-11）**：计数对象 = **一句正面把一个命名面指派为「全量机器可读索引」（或其唯一 owner / 单一索引角色）的句子**。计入两类句式：(α) 规范句（MUST / MUST NOT / 恰有 / 唯一 + owner 指派）；(β) **描述式裁决句**（如 `… is the single machine-readable index.`）——规范语气**不是**计入门槛。计数单位 = **句子**（按句号 / 段落切分，一句计 1）；反面角色句（声明某面「不是第二份全量索引」）与「根入口定义」事实句（如 "Root entry; indexes all of `docs/`"——它定义根入口角色，不指派全量索引 owner）不计入。扫描范围 = repo scan；例外集同 (i)–(v)。期望读数：计数 = 1（owner 页 R2 节的裁决句）；任何第二条正面指派句即为违规。
- **允许差异集（SC-008）**：本特性允许改动的路径集合 = ① `.specify/specs/124-docs-pattern-discipline/` 子树；② `.specify/features/124-docs-pattern-discipline.md`；③ `.specify/features.md`；④ `templates/commands/docs.md`；⑤ 由既有生成器产生的四份 docs per-tool 副本（`.claude/commands/speckit.docs.md`、`.github/prompts/speckit.docs.prompt.md`、`.qoder/commands/speckit.docs.md`、`.opencode/command/speckit.docs.md`）；⑥ `skills/external/create-docs/` 子树与 `.specify/skills/create-docs/` 镜像；⑦ `skills/external/improve-docs/` 子树与 `.specify/skills/improve-docs/` 镜像；⑧ `docs/concepts/documentation-model.md`；⑨ `docs/reference/commands/docs.md`；⑩ plan 的 Expected Artifact Set 声明的 `tests/contract/` 路径集——**五条具名路径**：`tests/contract/test_docs_pattern_discipline.py`（create，五面守卫）、`tests/contract/test_expression_compatibility.py`（modify，PA7 日期化修订句，断言零变更；analyze 修复：覆盖既有 pinned test 的 modify），以及 review 修复轮（2026-12-11，REC_W1）的具名扩展——`tests/contract/test_stage_class_wiring.py`（modify，`UNCHANGED_SHA256["docs"]` 重钉为 Feature 124 编辑后的 docs 模板字节；只动常量值与日期化注释，断言形态与测试名不变）、`tests/contract/test_expression_gate_wiring.py`（modify，improve-docs 的声明检查纳入既有豁免体例；W1…W4 接线面本身不扩）、`tests/contract/test_channel_engineering.py`（modify，`_mirror_violations` 的未映射回退分支识别 `.specify/skills/<x>/…` ↔ `skills/external/<x>/…` 镜像对（含 `skills/internal/<x>/…` 候选）；保持「字节相等即可」判据，函数签名、测试名与断言消息不变）。**扩展理由（唯一撰写点；plan EAS 的同批扩展按本节指针引用）**：本线对 `templates/commands/docs.md` 的合法指针增面与两技能镜像扇出，使三条既有守卫按各自判据转红；三项修复只把守卫的授权面 / 识别面对齐到合法编辑，不改变任何守卫要断言的性质。`BASELINE` 中已存在且不在 ①–⑩ 内的路径 MUST 在 `HEAD` 与本判定时保持不变；`BASELINE..HEAD` 新增且不在 ①–⑩ 内的路径计数 MUST 为 0。集合内产物 MUST 通过结构不变量：⑥⑦ 的镜像与源逐字节一致；⑩ 是 pytest 模块（不要求脚本接口契约）；③ 的表头与数据行同趟编辑；**⑧ 的 owner 页既有节零删除 / 零修改，新增行仅限顶部两行声明与文件末尾两个新节**（FR-017 的比较形态；analyze 修复：为字节级 containment 提供机械承接；analyze 回环 3 修复：(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行——与 FR-017 同文）。
- **冻结基线（SC-004 / SC-005 / SC-007 / SC-010）**：既有语料的 R2 违规读数、镜像失败对与测试失败名基线 MUST 在编辑前一次性采集并记录于 `test-evidence/`；比较用集合差（镜像：失败对集合；测试：排序后的失败 nodeid 列表），MUST NOT 以条数相等代替名称级比较。**比较方向（analyze 修复，2026-12-11）**：所有基线比较一律单向 `current − baseline`（`current − baseline = ∅` 即零新增）；基线条目转合规（如 owner 页补 Readers/Purpose 声明使基线内「无声明」条目转合规）属**改善**、不计回归；对称差不作判据。

- **SC-001**: R1 规则落位唯一且可复算：`docs/concepts/documentation-model.md`（或其声明的子 owner）承载 R1 判别规则（两问 + 三态判定表 + [[STR-001]] 指针规则 + 无 owner 不入文）、允许/禁止形态与四例边界（恰四项）；按度量口径（repo scan + 二值判别 (a)–(c) + 例外集 (i)–(v)）的规范正文计数 = 1；docs 命令与两技能的变更只含指针句（无规范正文复述）（承载：FR-003、FR-004、FR-005、FR-007、FR-008、FR-009、FR-010、FR-011、FR-017；判据：结构守卫输出 + 计数检索；证据指针：守卫测试输出与逐命中归类记录） **Path**: final
- **SC-002**: R2 规则落位唯一且可复算：同一 owner 文本承载 Readers/Purpose 声明规则、索引可达/无孤儿规则（传递闭包谓词）、链接可解析规则与单一 owner 裁决；裁决恰点名一个机器可读索引（docs 根索引层）并显式写明 Documentation Map 不是第二份全量索引；按度量口径（repo scan + 二值判别 (a)–(c) + 例外集 (i)–(v)）的规范正文计数 = 1（承载：FR-012、FR-013、FR-014、FR-015、FR-016、FR-017；判据：结构守卫输出 + 裁决句定位 + 计数 = 1；证据指针：守卫测试输出与检索记录） **Path**: final
- **SC-003**: 三反例判红：(i) 复制 owner 枚举且无 [[STR-001]] 指针的文档单元被 R1 守卫载体判红；(ii) 未被根入口或所属区域 `index.md` 到达的孤儿文档被索引守卫判红；(iii) 指向不存在文件的相对链接被 `/speckit.docs` 的 reconcile 路径检出（broken-link）。三者的红判定与证据记录在 `test-evidence/`（承载：FR-006、FR-013、FR-014、FR-020；判据：三个反例各自判红且可复跑；证据指针：守卫输出与 reconcile 验证输出） **Path**: final
- **SC-004**: Readers/Purpose 机械面：本线交付/修改的文档在既有 reader 面上零 finding；无声明文档被判 `reader-declaration-missing`；既有语料的声明读数按冻结基线记录且零新增（承载：FR-012、FR-021、FR-023；判据：受检文档零 finding + 负例判红 + 名称级集合差为空；证据指针：检查器输出与基线文件） **Path**: supporting
- **SC-005**: 索引一致性机械面：存在机械检查（契约测试或既有引擎扩展）判定孤儿与索引链接可解析；孤儿 fixture 判红；reconcile 的 desired state / verification 包含索引维护与孤儿检查（承载：FR-013、FR-016、FR-020；判据：检查存在 + fixture 判红 + 义务接线可定位；证据指针：守卫输出与命令/技能文本定位记录） **Path**: supporting
- **SC-006**: 单一机器可读索引：按 § 度量口径的 **SC-006 计数对象**（正面指派句、句子级、含描述式裁决句；反面角色句与根入口定义事实句不计）计数全仓「全量机器可读索引」所有权声明 = 1（docs 根索引层）；Documentation Map 的角色句可定位且不被读作第二全量索引（承载：FR-015；判据：计数 = 1 + 角色句定位；证据指针：检索命令、输出与逐命中归类记录） **Path**: supporting
- **SC-007**: 镜像与副本零新增漂移：`regen-command-copies.py --check` 对 docs 副本零漂移；`sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` 的失败对集合与编辑前冻结基线（同带两个 `--only` 选择器）逐对相同（比较面必须同作用域；未加 `--only` 的裸检查不与基线同面比较；analyze 修复）；编辑发生在框架源（承载：FR-019；判据：两项检查零新增 + 编辑点归属；证据指针：编辑前后两次带相同作用域的 `--check` 输出） **Path**: supporting
- **SC-008**: 范围闭合：按度量口径的变更集定义，变更集 ⊆ 允许差异集（①–⑩），集合内结构不变量逐项成立；`.specify/constitution.md`、范围外命令/技能与 `docs/` 树中除 ⑧⑨ 外的路径均不在变更集中（承载：FR-022；判据：变更集与允许集之差 = 空 + 结构不变量逐项成立；证据指针：变更集清单与逐文件归类记录） **Path**: supporting
- **SC-009**: 逐字承载：`**Input**` 的委托原文与 § 规则正文 的 R1/R2 正文对派发简报逐字命中（无改写、无摘要、无翻译）；证据记录在 `test-evidence/`（承载：FR-001、FR-002；判据：逐行比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-010**: 自指与基线诚实：本线交付文档通过 R1 指针形态与 R2 声明检查；既有语料缺口以具名冻结基线记录（不静默缩小主体集、不以全绿作判据）；相对基线零新增违规（含测试失败名集合差；方向 = `current − baseline`）（承载：FR-021、FR-023；判据：本线文档检查通过 + 基线文件存在 + 集合差为空；证据指针：守卫输出、基线比较读数与失败名 `comm -13` 读数） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 守卫测试对 documentation-model 的 R1 节解析输出（判别规则、形态、四例边界计数）与按本 § 度量口径（repo scan + 判别 (a)–(c) + 例外集 (i)–(v)）的「规范正文」检索命令输出、逐命中归类记录。
- **SC-002 Source**: 守卫测试对 R2 节的解析输出（声明/索引/链接/裁决句）与按同一度量口径的规范正文计数检索输出。
- **SC-003 Source**: R1 守卫载体对反例的判红输出；索引守卫对孤儿 fixture（传递闭包谓词）的判红输出；reconcile 路径对断链 fixture 的 broken-link 检出输出。
- **SC-004 Source**: `doc-consistency-check.py --action verify --path <受触文档>` 的 reader 面输出；负例（无声明 fixture）输出；冻结基线文件与比较读数（方向 `current − baseline`）。
- **SC-005 Source**: 索引一致性检查（守卫模块 face 2）的孤儿/链接判红输出与命令/技能文本的义务接线定位记录（`test-evidence/sc-005-wiring.txt`）。
- **SC-006 Source**: 按本 § 度量口径 SC-006 计数对象的「全量机器可读索引」所有权声明检索命令、输出与逐命中归类记录。
- **SC-007 Source**: 编辑前 / 后的 `regen-command-copies.py --check` 与 `sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` 输出（失败对集合，作用域一致）与编辑点归属记录。
- **SC-008 Source**: `git diff --name-only BASELINE..HEAD`、未跟踪文件清单与逐文件归类记录。
- **SC-009 Source**: 委托原文与 R1/R2 正文的逐行比对命令、输出与差集读数。
- **SC-010 Source**: 受检文档的 R1/R2 检查输出；冻结基线文件；变更前后孤儿/无声明集合差读数。

## Shared Strings *(if a string literal is consumed verbatim by tests, contracts, or snippets)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `Source:` | FR-004, FR-005, FR-020, SC-003 |

**Citation convention**: FR、契约、任务与测试引用该字面量时写 `[[STR-001]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析。

## Clarifications

### Session 2026-12-11（无人值守 requirements 阶段，自行裁决并记录）

- Q: R2 的单一机器可读索引归谁？ → A: docs 根索引层（根入口 `README.md` 导航 + 各区域 `index.md`；规则 owner = create-docs Desired-State Baseline，维护 = `/speckit.docs` reconcile）；Documentation Map 保留为环境级关键文档指针表，不做第二份全量索引（FR-015、A-04）。
- Q: R2 的「每个文档」覆盖到哪里？ → A: 正式文档集（六类正式目录递归 + 根保留入口）；`docs/notes/` 按既有 frontmatter 与生命周期治理、经 `docs/notes/index.md` 可达；`archive/`、`assets/`、`public/`、`.speckit/` 非文档（A-03）。
- Q: Readers/Purpose 的具体形态如何与既有 reader 面衔接？ → A: 复用既有基线两行（`**Readers**:` / `**Reading scenario**:`），Purpose 由 Reading scenario 行或等价扩展承载，不引入第三形式（FR-012、A-06）。
- Q: R1 的机械守卫方向与载体？ → A: 至少一条可判红方向；候选 = 既有 duplicate 面 owner 收窄消费 / 定向契约测试；最终载体由 plan 在 Expected Artifact Set 裁定，缺省守卫路径 `tests/contract/test_docs_pattern_discipline.py`（FR-006、A-07）。
- Q: 既有语料不合规如何处置？ → A: 冻结基线 + 相对判据（零新增）；本线不收敛语料，收敛由后续 `/speckit.docs` 运行执行（FR-023、A-08）。
- Q: 本阶段是否跑测试？ → A: 否；测试预算 `not-run-docs-only`（A-11）。

### Session 2026-12-11（无人值守 clarify 阶段，自行裁决并记录）

- Q: 面向 Agent 的机器可读索引单一 owner 在 docs 根索引层与 `.specify/instructions.md` 的 Documentation Map 之间如何裁决，去重路径是什么？ → A: 维持 **docs 根索引层**（根入口 `README.md` + 各区域 `index.md`）。理由：职责面与 R2 主体集一致，且「README → indexes all of `docs/`」已是 create-docs 基线的 owner 事实；Map 是 `/speckit.instructions` 生成的工件（FR-019 禁手改生成物，docs 命令不编辑兼容别名）；reconcile 写人工维护的 README/index.md 才是单一写者。去重路径：Map 只保留环境级关键文档行、不逐文件枚举 `docs/`；其刷新仍归 `/speckit.instructions`；角色句唯一落位 documentation-model.md 的 R2 节；SC-006 计数 = 1；不新建 `docs/index.md`（FR-015）。
- Q: [[STR-001]]（`Source:`）指针行的文法与最小字段？ → A: 独立一行（允许 `>` 前缀）以字面量 `Source:` 开头，随后恰含一个反引号包裹的**仓库根相对路径**（可选 `#<anchor>`），其后可跟非规范自由说明；多 owner 多行；表格列不是允许形态；放置于派生投影的相邻行。路径 MUST 按仓库根解析；`Source:` 路径解析失败由 R1 机械守卫判红（markdown 链接断链仍归 reconcile broken-link），锚点完整性不宣称机械保证（FR-005、Edge Cases）。
- Q: 既有文档的存量孤儿/断链处置——本线修复还是记账为待办？ → A: **记账、不修复**。冻结基线文件即记账载体：编辑前一次性具名采集（孤儿 / 无声明 / broken-link 清单，名称级），存 `test-evidence/`；本线不创建 TODO/parked-idea 工件（不在 SC-008 允许差异集 ①–⑩ 内）；收敛由后续 `/speckit.docs` reconcile 按 FR-016 执行（FR-023）。
- Q: 守卫的可机械范围如何切分——哪些进 pytest、哪些进评审维度？ → A: pytest 契约测试（`tests/contract/test_docs_pattern_discipline.py`，经 `run-tests.sh`）承接五个可机械面：链接目标解析 + 断链反例；孤儿反例 + 基线相对零新增；Readers/Purpose 声明反例 + 变更集零 finding；`Source:` 缺失反例 + 路径解析；owner 文本结构地标（两问判别 / 恰四项边界 / 单一索引裁决句 / Map 角色句）。评审维度：锚点完整性与稳定性、R1 语义判断（模式 vs 具体事实、混合表格逐单元）、Map 叙事一致性、基线诚实性。断言只判文档结构与集合（FR-006、FR-020）。
- Q: R1/R2 正文与 `docs/concepts/documentation-model.md` owner 页的关系？ → A: 增量节落位（R1 内容纪律 + R2 导航与索引纪律），既有节字节级不变、另按 FR-021 补 Readers/Purpose 两行；命令/技能按「仓库路径 + 节锚点」引用、不复述规范句；owner 页作为 R1/R2 的 owner 文档受边界①豁免，但新增节 MUST NOT 重列其他 owner 的枚举（自指，FR-021）；既有节与 create-docs 基线枚举的存量重复记为基线观察，不收敛、不被新增节扩大（FR-017）。
- Q: Feature 绑定的 reuse-first 复扫（A-09）结果？ → A: **保留绑定 124**。复扫读数：近期 115–123 行（115 Closure Hard Gate / 116 Red-Run Evidence / 117 Plan Fact Impact Sweep / 118 Implement Declared-Branch Traceability / 119 Driver Gate Batch / 120 Pinning Methodology / 122 Super↔Sub Communication Channel / 123 Commission Fidelity）无与本条 R1/R2 文档内容与索引纪律重叠的主题；124 行与详情文件已在位（Draft）。
