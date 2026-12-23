# Requirements Specification: File Space-Time Coordinate（文件时空坐标）

**Requirement Branch**: `137-file-spacetime-coordinate`
**Created**: 2026-12-23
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
**Readers**: spec-kit 维护者、框架代理与贡献者、以及需要核对「文件时空坐标(File Space-Time Coordinate)」定义、`file://<filepath>@<hash>` 规范形态、文件级定位边界、解析/校验语义与框架采用边界的下游项目读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「文件时空坐标如何以双语简明术语定义、为何只定位文件而不定位内容、selector/anchor 如何被移除并拒绝、`file://<filepath>@<hash>` 如何分段/零转义往返、旧格式如何被拒绝、只读确定性引擎与声明事实如何原地演进、既有 135 交付面如何复用而不并置第二套」时打开本规格，据 FR-001…FR-022 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "需要针对这个特性进行如下优化使其更易用:1) 通过简单明了的单词使用中英文双语定义"文件的时空坐标", 协议定义就使用简单的 file:// 前缀;2) 这个特性的目的是为了定位文件而不是文件的内容,因此不应该包含 [#<selector>] 这种额外的定位符;3)             
   文件定位的格式使用更通用的格式,如golang中的 <filepath>@hash 的格式"

## Related Feature *(mandatory)*

**Feature ID**: 137
**Feature Name**: File Space-Time Coordinate（文件时空坐标）

**Binding basis（requirements 阶段按派发 brief 固定身份 137 / slug `file-spacetime-coordinate` 登记）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（2026-12-23 实测 129 数据行、`**Total Features**: 129`、最大 ID 136，137 尚未占用）与 `.specify/features/*.md`（已有 135/136 详情），与本特性范围相关的候选如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `135` Path-Time Positioning（文件路径的时空定位） | Ready for Review | 本机制上一版：owner `shared/definitions/path-time-positioning-definitions.md`、fact `shared/declarations/facts/path-time-positioning.yaml`、引擎 `scripts/python/path-time-positioning.py`、6 守卫、glossary 词条、framework-map 三行与接线 | 被本特性取代的坐标协议定义；本特性原地演进其唯一交付面，不改 135 规格树与状态（保持 Ready for Review） | 不改绑、不回退；137 取代其坐标协议定义 |
| `136` SDD Loop Efficiency（SDD 循环效率） | Ready for Review | SDD 驱动与子代理效率纪律（批处理读取、定向测试、两槽位等） | 本特性遵守其效率纪律；不修改 136 任何制品或状态 | 不改绑 |
| `120` Pinning Methodology / `132` Pinning Audit | Ready for Review | `path#Heading` 定位符语义与 pin-audit 引擎/事实 | 相邻机制：文件内部标题定位仍归 pinning/pin-audit，本协议不越界 | 不改绑 |
| `038` Evidence / `096` SDD Observer / `099` Speckit Seal | Implemented / Ready for Review | `evidenceRefs`、journal 指针文法、`pinned_commit` | 边界：既有指针/字段文法与语义不变；不重定义 | 不改绑 |
| `058` 无人值守 SDD 驱动 / `123` Commission Fidelity / `124` Documentation Pattern Discipline | Implemented / Ready for Review | 状态脊时间字段、委托原文逐字承载、docs `Source:` pointer | 边界/引用 owner：既有时间字段与文档指针不变；委托原文逐字承载按 123 纪律执行 | 不改绑 |

**绑定裁定与登记**：无既有 Feature 以「文件时空坐标协议的 `file://<filepath>@<hash>` 形态、只定位文件而非内容、selector/anchor 去除」为职责；135 是同一能力的上一版且已是 `Ready for Review`（其坐标协议定义被 137 取代，但 135 档案只读不改）。按固定身份新建独立 Feature 137（`.specify/features.md` 137 行 `Status: Draft` + `.specify/features/137-file-spacetime-coordinate.md`；`Total Features` 与数据行同趟编辑），不修改 135/136 两载体状态。clarify 阶段如按 reuse-first 门复扫需保持这一裁决（除非用户显式改判）。

## Overview

用户委托（逐字承载于 `**Input**`）要求针对该特性做三项易用性优化：1) 用简单明了的单词以中英文双语定义「文件的时空坐标」，协议使用简单的 `file://` 前缀；2) 特性目的是定位**文件**而不是文件的内容，因此不应包含 `[#<selector>]` 这类额外定位符；3) 文件定位格式使用更通用的 `<filepath>@<hash>`（如 Go 模块 `path@version` 形式）。

**委托保真台账（Commission Fidelity, 宪法 XXV）**：

- **范围量词**「这个特性」→ 指既有 Feature 135 的时空定位能力（`shared/definitions/path-time-positioning-definitions.md`、fact、engine 与守卫），本特性原地演进其唯一交付面（FR-002、FR-014）。
- **质量约束**「使其更易用」「简单明了的单词」「不应该包含」→ 首选术语使用简明双语词（FR-003）、协议前缘固定 `file://`（FR-004）、selector/anchor 从语法与模型移除并对 selector 形态与旧格式输入一律拒绝（FR-005、SC-002）、旧格式明确拒绝不静默兼容（FR-008）。
- **受众与受益** → 框架维护者、代理解析者与下游项目读者可按简单术语与统一格式理解/解析同一文件时空坐标（FR-002、FR-003、FR-006）。
- **情态与顺序**「1)…2)…3)…」→ 三项均为 MUST；术语/前缀/格式与定位对象边界先钉死（FR-002…FR-008），复用演进与守卫随后闭环（FR-014…FR-017）。
- **术语归一（renamed）**：用户原话「文件的时空坐标」规范化为简洁首选术语「文件时空坐标(File Space-Time Coordinate)」，原词保留为可检索别名（FR-003）；无 `dropped` 要件。
- **示例 vs 全集**：用户举例的 Go 风格 `<filepath>@hash` 是形态来源而非全集；本协议规范形态固定为 `file://<filepath>@<hash>`（FR-004、FR-006）。

**动机与现状（2026-12-23 只读实测，详见 `test-evidence/measurements-2026-12-23.txt`）**：Feature 135 于 2026-12-22 合入，交付了单一 owner `shared/definitions/path-time-positioning-definitions.md`（209 行 / 46,813 字节，镜像逐字节一致）、单一事实 `shared/declarations/facts/path-time-positioning.yaml`（56 行 / 1,505 字节，登记于 122 行 `shared/declarations/contract.yaml` 的第 122 行）、只读引擎 `scripts/python/path-time-positioning.py`（1,421 行 / 52,494 字节）、6 个守卫模块（5 个 contract + 1 个 integration）、`framework-map.md` 3 行、glossary 第 216 行 proposed 词条与 16 个接线源的指针句。上一版将内容锚点（`line`/`heading`/`symbol`）与 `content_identity` 作为可选维度，规范形态为 `<commit-id>:<path>[#<anchor>]`，术语为 `Path-Time Positioning（文件路径的时空定位）`；本次委托要求把它简化为只定位文件、`file://<filepath>@<hash>`、双语简明术语，且旧格式与 selector 必须明确拒绝。

本特性收敛为六条可判定主线：

1. **双语简明术语与 `file://` 前缀**：首选术语 [[STR-007]]；owner 与 glossary 双语绑定并保留可检索别名；协议前缘固定字面 [[STR-004]]（FR-002…FR-004）。
2. **只定位文件、移除 anchor/selector/content_identity**：定位对象严格为提交树中的文件条目；移除锚点/selector/内容标识维度与相关事实键/结果类别；任何 selector 形态或旧格式输入一律 [[STR-006]]；文件内部定位归既有 `path:line`/`path#Heading`（FR-005、FR-016）。
3. **通用格式 `file://<filepath>@<hash>`**：最后一个 `@` 切分（路径可含 `@`）、零转义字面路径、路径安全、往返、`format` 限制、`resolve`/`check` 归一化（FR-006、FR-007、FR-009、FR-011、FR-012）。
4. **旧格式明确拒绝**：`<40hex>:src/app.py`、带 `#line=3` 等 selector 的输入一律 [[STR-006]]（exit 1），不静默兼容（FR-008、SC-005）。
5. **原地复用演进**：owner/fact/engine 同路径演进，`contract.yaml` 保持 122 行、fact 键保持 [[STR-008]]，同步 6 守卫、glossary、framework-map 与含旧字面量接线；不并置第二套（FR-013…FR-017、SC-005、SC-008）。
6. **历史只读与范围闭合**：135/136 档案与状态只读不改；137 两载体新建 Draft；委托原文逐字、范围闭合可判定（FR-018…FR-021、SC-007、SC-009、SC-010）。

## 现状锚点（2026-12-23 本仓只读实测；dated record，仅作可行性输入，非运行时保证）

- **Base / branch**：`git rev-parse HEAD` = `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`；当前分支 `137-file-spacetime-coordinate`；工作树无已跟踪脏改动（`git status --short` 空）。
- **唯一交付面（135）**：owner 框架源与 `.specify/shared/definitions/` 镜像各 209 行 / 46,813 字节；fact 框架源与镜像各 56 行 / 1,505 字节；engine 框架源与 `.specify/scripts/python/` 镜像各 1,421 行 / 52,494 字节；`shared/declarations/contract.yaml` 122 行，第 122 行为 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`（唯一登记行）。
- **既有守卫**：`tests/contract/test_path_time_positioning_owner.py`、`test_path_time_positioning_grammar.py`、`test_path_time_positioning_engine.py`、`test_path_time_positioning_declarations.py`、`test_path_time_positioning_wiring.py`、`tests/integration/test_path_time_positioning_init.py` 六模块在位；`_declarations.py` 现钉旧事实结构（含 `anchor_kinds`、`line`/`heading`/`symbol`、11 类结果与旧 `canonical_form_tokens`），属同趟更新面。
- **文档与接线**：`.specify/glossary.md` 第 216 行存在 `Path-Time Positioning（文件路径的时空定位）` proposed 词条；`shared/definitions/framework-map.md` 第 77–79 行为 owner/fact/engine 三行，描述含 `content anchors` 与旧语义；16 个既有接线源（3 shared workflow + 3 command templates + 10 skills）仅写 `path-time-positioning` 指针/抽象概念，未实测到旧规范字面量（`<commit-id>:`/`#line=`/`#heading=`/`#symbol=`）——plan Fact Impact Sweep 须复测并列出改动/未改动集合。
- **镜像与寄存器**：`sync-mirrors.py --check` rc 0（`shared/` 152 文件与 `.specify/shared/` 逐字节一致）；`features.md` 129 数据行且 `**Total Features**: 129`（135/136 行均 `Ready for Review`）；`tests/contract/test_registry_completeness.py::test_c3_features_header_count_matches_rows` 要求表头等于数据行数。
- **声明层**：`scripts/python/declaration_reader.py` 496 行；`tests/contract/test_declaration_facts.py` 的 `POST_135_FACT_KEYS = {"path-time-positioning"}` 记录该事实按既有 additive flat-key 方式登记，保留键名可保持该守卫与 122 行登记稳定。

## 既有约束（按指针引用）

- 宪法 `.specify/constitution.md`：Specification-Driven Development、Feature-Centric、Test-First & Contract-Driven、One Source of Truth、Bilingual Expression、Closed-Set Claims、Gitignore Discipline、Commission Fidelity、Framework Scope Discipline、AI-Generated Code Review Policy。
- 类别与验收：`.specify/shared/definitions/flow-class-definitions.md`、`.specify/shared/workflow/acceptance-hardening.md`（§ Feature Status、§ Verification Vocabulary、§ Closure Verdict、§ Runtime Stack & Dependency Ownership、§ Execution Premises、§ Inherited Blockers）、`.specify/shared/declarations/facts/success-criterion-path-values.yaml`。
- 写入与纪律：`.specify/shared/guidelines/one-source-of-truth.md`、`bilingual-expression.md`、`closed-set-claims.md`、`requirements-guidelines.md`、`gitignore-discipline.md`、`fast-fail.md`、`.specify/shared/workflow/feature-integration.md`、`glossary.md`、`artifact-commit-step.md`、`.specify/shared/workflow/user-input-protocol.md`。
- 相邻 owner：`shared/definitions/pinning-definitions.md`、`shared/definitions/skill-reference-definitions.md`、`docs/concepts/documentation-model.md`、`shared/declarations/facts/journal-format.yaml`、`shared/guidelines/checklist-methodology.md`、`skills/internal/collect-evidence/references/evidence-contract.md`、`scripts/python/pin-audit.py`、`scripts/python/journal-utils.py`、`scripts/python/seal-utils.py`、`scripts/python/doc-consistency-check.py`（均按指针引用，不复制其规则）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 双语简明术语与 `file://` 协议前缀一眼可辨 (Priority: P1)

作为框架维护者、代理与下游读者，我希望用一个简单的中英文双语术语称呼该坐标，并让坐标文本以 `file://` 开头、一眼可辨，这样不需要先学晦涩复合词就能读懂和搜索它。

**Why this priority**: 委托三项中的第 1 项；术语与协议前缀是可用性的入口，也是 owner/glossary/framework-map 一致性的基础。

**Independent Test**: 检查 owner 声明/定义章、glossary 词条与 framework-map 三行是否一致包含首选术语与别名；用引擎/文档夹具确认规范文本以 `file://` 开头；删除或弱化关键术语行时守卫转红。

**Acceptance Scenarios**:

1. **Given** 更新后的 owner 文档 [[STR-001]] 与 `.specify/glossary.md`，**When** 检索首选双语术语，**Then** 二者均逐字给出 [[STR-007]]（中文「文件时空坐标」、英文「File Space-Time Coordinate」）并登记用户原话「文件的时空坐标」、「时空坐标」、「coordinate」、「file spacetime coordinate」、「spacetime coordinate」、「file coordinate」等可检索别名，旧名 `Path-Time Positioning` 仅作历史来源（承载：FR-002、FR-003、FR-015；SC-001、SC-008）。
2. **Given** 一条规范坐标文本（例如 `file://src/app.py@8824d1e9b03bd93e093583b029611e58a992ce77`），**When** 读者或守卫检查其前缀与形态，**Then** 它 MUST 以字面前缀 [[STR-004]] 开头、以 [[STR-005]] 连接 `<filepath>@<hash>` 且不含 `#` selector（承载：FR-004、FR-006；SC-001、SC-003）。
3. **Given** 框架源 owner/fact/engine 与运行时镜像、framework-map 三行，**When** 运行镜像与文档一致性检查，**Then** 镜像由生成器产出且零漂移，framework-map 三行更新为新术语与形态且路径可解析（承载：FR-015、FR-019；SC-008）。

### User Story 2 - 只定位文件，彻底移除内容锚点/selector (Priority: P1)

作为协议使用者，我希望坐标只指向 Git 提交树中的一个文件条目，不携带 `[#<selector>]`，这样定位语义单一、不会因内容锚点产生歧义；文件内部的行/标题定位继续交给既有机制。

**Why this priority**: 委托三项中的第 2 项，直接决定定位对象与语法模型，是消除歧义的核心。

**Independent Test**: 对含 `#line=3`、`#heading=...`、`#symbol=...`、`[#<selector>]` 的输入运行四动作均得 `invalid-locator` exit 1；检查 owner/fact/engine 不再含 anchor/selector/content_identity 维度与相关结果类别；验证目标准则类型分类；确认 `path#Heading`/`path:line` 行为不变。

**Acceptance Scenarios**:

1. **Given** 输入 `file://src/app.py@<完整hash>#line=3`、`#heading=Title`、`#symbol=foo` 或 `[#<selector>]`，**When** 对 `parse`、`resolve`、`check` 执行，**Then** 一律判 [[STR-006]] 且退出码 1，不解析为锚点、不忽略、不降级（承载：FR-005、FR-008、FR-010；SC-002）。
2. **Given** 更新后的 owner [[STR-001]]、声明事实 [[STR-002]] 与引擎 [[STR-003]]，**When** 检查语法/模型/事实/结果类别，**Then** 不存在 `anchor`/`selector`/`content_identity`/`anchor_kinds`/`anchor-unresolvable`/`content-mismatch`，规范文本形态恰含协议前缀、filepath、hash 三部分，结构化值恰为 `{filepath, hash}` 两键且协议前缀由协议固定、不是字段/不参与键集（承载：FR-005、FR-013；SC-002、SC-004）。
3. **Given** 路径在解析提交树中分别指向树、符号链接、gitlink 或不存在，**When** 执行 `resolve`，**Then** 前三种判 `not-a-file`、不存在判 `path-absent`（均 exit 1），仅常规文件 blob（`100644`/`100755`）可 `resolved`；既有 `path#Heading` pin-audit 与 `path:line` 行为不变（承载：FR-005、FR-011、FR-016；SC-002、SC-007）。
4. **Given** 守卫夹具与一次变异演练（重新注入 selector 解析或放行旧锚点），**When** 运行守卫，**Then** 至少一条具名守卫转红，复原后转绿（承载：FR-017；SC-002、SC-006）。

### User Story 3 - 通用 `file://<filepath>@<hash>` 格式、last-`@` 消歧与往返 (Priority: P1)

作为框架维护者与代理，我希望文件定位采用通用的 `<filepath>@<hash>` 形态并加上 `file://` 前缀，路径含 `@` 时仍无歧义，格式化/解析可往返，旧格式被明确拒绝。

**Why this priority**: 委托三项中的第 3 项；格式语法、消歧与旧格式拒绝是可机器判定的核心契约。

**Independent Test**: 对含 `@`/`#`/`:`/`%`/空格/Unicode 的路径与各种 hash 输入运行 parse/format/resolve/check 夹具；验证零转义字面往返、`parse(format(x))==x`、`format` 拒绝非规范 hash、旧格式与 selector 输入全部 `invalid-locator`。

**Acceptance Scenarios**:

1. **Given** 输入 `file://user@host/file.py@8824d1e9b03bd93e093583b029611e58a992ce77`，**When** `parse` 后 `format`，**Then** 按最后一个 `@` 切分得 filepath `user@host/file.py` 与 hash，回写结果与规范文本一致且 `parse(format(x)) == x`（承载：FR-006、FR-007；SC-003）。
2. **Given** 路径字面含 `#`/`:`/`@`/`%`/空格/Unicode（例如 `file://a#b%c.md@8824d1e9b03bd93e093583b029611e58a992ce77`、`file://user@host/中文 名.py@8824d1e9b03bd93e093583b029611e58a992ce77`），**When** 执行 `parse` 与 `format`，**Then** filepath 原样字面往返一致，不做任何百分号编码/解码（`%25`/`%23` 仅作字面字符，无解码层），`parse(format(x)) == x` 成立；非法路径（绝对路径/`./`/`..` 段/空段/尾斜杠/反斜杠/NUL/控制字符）**Then** 判 `unsafe-path`（exit 1）（承载：FR-006、FR-007；SC-003）。
3. **Given** `format` 的结构化输入为完整小写 40/64 位 commit hash + 合法 filepath，**When** 格式化，**Then** 输出 `file://<filepath>@<hash>`；若为缩写提交、可变 ref、大写/混合十六进制，或 hash 含 `#`/`[` 等非法字符（含 selector 形态），**Then** 判 [[STR-006]]（exit 1）；非法路径判 `unsafe-path`（exit 1）；畸形结构化输入退出 2（承载：FR-007、FR-010；SC-003、SC-004）。缺失 [[STR-004]] 前缀的拒绝归文本定位符动作 `parse`/`resolve`/`check`（C-01/C-06）；`format` 只收结构化 `{filepath, hash}`、无文本输入面与前缀分量，携带 `locator`/`prefix` 等未知键属畸形结构化输入退出 2（C-08/C-10/C-18/C-20）。
4. **Given** `resolve`/`check` 输入 `file://src/app.py@HEAD`、`@main`、`@v1.0`、`@8824d1e`，**When** 对显式 `--repo` 执行，**Then** 归一化为完整小写 commit hash、解析提交树中的 blob 并返回 `blob` 对象 ID 与工作区观察四值，不读取工作区内容冒充提交内容（承载：FR-009、FR-011、FR-012；SC-003、SC-004）。
5. **Given** 旧格式 `8824d1e9b03bd93e093583b029611e58a992ce77:src/app.py` 或带 `#line=3` 的旧坐标，**When** 运行 `parse`/`resolve`/`check`，**Then** 一律判 [[STR-006]]（exit 1），不静默兼容/自动转换，裁决理由记录在 owner/requirements（承载：FR-008、FR-014；SC-005）。

### User Story 4 - 引擎动作、封闭结果/退出码、只读确定性与声明事实演进 (Priority: P1)

作为代理与审计者，我希望引擎保持四个封闭动作与最小封闭结果类别/退出码，保持只读确定性，并通过原地更新声明事实三层启动校验（层 A1 CLI 用法/选项矩阵合法选项域在 fact 加载前校验、允许硬编码协议固定选项域；层 A2 schema/键集/类型与协议标量常量校验；层 B 四成员运行时词表以读取所得值域为唯一发射词汇、不硬编码第二份运行时成员表；「无第二份硬编码值域副本」专指层 B）以免两套值域漂移。

**Why this priority**: 交付物被机器执行/解析（`execution` 类），引擎契约与事实断言是验收面。

**Independent Test**: 用夹具逐个触发 9 类结果与退出码 0/1/2；只读探针检查零写入；双跑比较输出；篡改事实/contract 行数确认退出 2；确认 help/version 与未声明选项语义。

**Acceptance Scenarios**:

1. **Given** 引擎 [[STR-003]] 的四个动作，**When** 运行正常与失败夹具，**Then** 结果类别恰为 9 值闭集、退出码按 0/1/2 且优先级 `2>1>0`，空输入集合退出 2 且无 `resolved`，批量按输入序输出带 0-based `index`、重复项独立、`summary` 一致（承载：FR-009、FR-010；SC-004、SC-005）。
2. **Given** 临时 Git 仓库夹具（非 Git、不可读、浅克隆缺对象、脏/缺/净工作区、重命名、大小写/Unicode 差异、bare 仓库），**When** 执行 `resolve`/`check`，**Then** 分别给出 `not-a-git-repo`/`unreadable`/`object-missing`/`workspace_observation` 四值（`not-applicable`/`clean`/`dirty`/`absent`）或 `path-absent`，不 fetch、不写 Git 状态、不读工作树作来源（承载：FR-011、FR-012；SC-003、SC-004）。
3. **Given** 更新后的声明事实 [[STR-002]] 与 `shared/declarations/contract.yaml`，**When** 检查其结构与引擎三层启动校验，**Then** 事实键保持 [[STR-008]]、contract 恰 122 行无新增登记、`statement` 恰 6 键且移除 `anchor_kinds`、`canonical_form_tokens` 恰含 `scheme_prefix`（[[STR-004]]）与 `filepath_hash_separator`（[[STR-005]]）两键（零转义无转义 token）、`result_categories` 恰 9 值；引擎执行三层声明事实启动校验（层 A1：CLI 用法/选项矩阵 `--action {parse,format,resolve,check}` 合法选项域在 fact 加载前校验、允许硬编码协议固定选项域；层 A2：顶层/statement 键集、类型/结构与协议标量常量 `file://`/`@`、0/1/2 校验；层 B：四成员词表作为运行时发射/分类词汇仅来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表或集合/键集合相等断言；「无第二份硬编码值域副本」专指层 B），篡改/缺失/损坏/结构键集失配事实时引擎退出 2（承载：FR-013；SC-004、SC-005）。
4. **Given** 引擎只读/确定性探针，**When** 运行动作、双跑、`-h`/`--help`/`--version` 与未声明选项，**Then** 工作树/索引/refs/对象库零变化、无字节码/缓存/锁/临时文件、无网络、输出逐字节一致、help/version 零副作用、未声明选项非零退出（exit 2）（承载：FR-012；SC-004）。

### User Story 5 - 原地复用演进 135 唯一交付面，不并置第二套 (Priority: P1)

作为框架维护者，我希望本次优化直接更新 135 留下的唯一 owner/fact/engine/守卫/术语/framework-map/接线，而不是新建第二套协议或第二引擎，并同步历史只读边界。

**Why this priority**: 委托明确要求复用演进；并置第二套会导致格式混淆与漂移，违反 Constitution One Source of Truth。

**Independent Test**: 检查交付路径与 base 差异，确认同一 owner/fact/engine 原地更新、contract 122 行不变、无第二套；检查 135/136 档案与状态未变；运行 6 个更新守卫与镜像检查；执行变异演练。

**Acceptance Scenarios**:

1. **Given** 更新后的仓库，**When** 检查 owner/fact/engine 路径与内容，**Then** 仍是 [[STR-001]]、[[STR-002]]、[[STR-003]] 同路径原地更新，无第二 owner/fact/engine/协议/存储/注册表/服务/调度器/队列/缓存/持久索引/第三方依赖/新命令/新技能；owner 声明 137 取代 135 坐标协议定义（承载：FR-002、FR-014；SC-005、SC-008）。
2. **Given** 6 个既有守卫模块与 `sync-mirrors.py`，**When** 运行守卫与镜像检查，**Then** 守卫更新后通过、镜像逐字节一致且 `--check` 零漂移、无手改镜像；旧格式与 selector 拒绝的变异演练转红后复原（承载：FR-017、FR-019；SC-006、SC-008）。
3. **Given** 既有相邻 owner 与载体（`path#Heading`/pin-audit、`path:line`、`evidenceRefs`、journal 指针、seal `pinned_commit`、技能引用、docs `Source:` pointer），**When** 检查其语义与格式，**Then** 全部保持原样、不重定义、不回溯改写；仅实测含旧格式字面量的接线指针被同步更新（承载：FR-014、FR-015、FR-016；SC-007）。
4. **Given** `.specify/specs/135-path-time-positioning/`、`.specify/specs/136-sdd-loop-efficiency/` 与 `features.md` 135/136 行，**When** 对照 feature base 比较，**Then** 两规格树无内容变更、135/136 详情与索引行 `Status` 保持 `Ready for Review`（承载：FR-018；SC-007、SC-010）。

### User Story 6 - 委托保真、生命周期载体与范围闭合 (Priority: P2)

作为审计者，我希望本阶段只落 requirements 制品与两载体 Draft，委托原文逐字节保真、范围闭合可复算、证据与 wrap-up 记录齐备。

**Why this priority**: 支撑质量与过程可追溯性，非直接用户功能但为治理门必需。

**Independent Test**: 复算 `**Input**` 长度/字节/SHA；检查 features.md 137 行/详情 Draft 与 Total Features 一致性；按允许差异集归类变更路径；检查证据与 wrap-up 记录。

**Acceptance Scenarios**:

1. **Given** `.specify/specs/137-file-spacetime-coordinate/requirements.md` 的 `**Input**` 行，**When** 按唯一比较窗口提取 payload 并复算，**Then** 为 195 字符 / 423 UTF-8 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，与 canonical 逐字节一致，读数记入 `test-evidence/verbatim-check.txt`（承载：FR-001；SC-009）。
2. **Given** `.specify/features.md`、`.specify/features/137-file-spacetime-coordinate.md` 与本规格，**When** 检查生命周期载体，**Then** 137 行与详情均 `Status: Draft`、`Spec Path`/`Feature Details` 正确、`Related Feature` 为 137、`**Total Features**` 等于数据行数（base 129 行 → 加 137 行后 130，brief 的 128→129 陈旧前提已校正披露），135/136 状态未变（承载：FR-018、FR-020；SC-010）。
3. **Given** 相对 feature base 的本阶段变更集，**When** 按允许差异集逐路径归类，**Then** 允许集外路径数为 0，允许集内不变量（无第二机制/镜像未手改/无 push/既有脏文件未提交未还原）成立（承载：FR-021；SC-009）。
4. **Given** 文档与术语更新，**When** 运行镜像、doc-consistency、glossary 与 framework-map 检查，**Then** 术语一致、词条原地更新无第二冲突词条、framework-map 路径可解析、docs-sync 评估已记录（承载：FR-003、FR-015、FR-019；SC-008）。

### Edge Cases

- **路径含字面 `@`**：`file://user@host/file.py@<hash>` 按最后一个 `@` 切分；`file://a@b@c` 解析为 filepath `a@b`、hash `c`；`file://@<hash>` 空路径、`file://path@` 空 hash、无 `@` 均 [[STR-006]]（exit 1）。
- **路径字面 `#`/`%` 与 selector 形态**：零转义闭集——`<filepath>` 中的 `#`、`%`、`:`、`@`、空格、Unicode 与 `[`/`]` 均为字面字符并原样往返（`file://a#b%c.md@<hash>` 的 filepath 为 `a#b%c.md`；`%25`/`%23` 为字面三字符不解码）；任何 selector 形态（`#…` 后缀出现在 `<hash>` 位置/坐标尾部，如 `file://src/app.py@<hash>#line=3` 或 `file://src/app.py@<hash>[#<selector>]`）因 `<hash>` 含 `#`/`[` 判 [[STR-006]]（exit 1）；`#` 不作为坐标分隔符。
- **前缀异常**：缺 [[STR-004]] 前缀（含旧 `<40hex>:src/app.py`）、其他 scheme、大小写不符均 [[STR-006]]；`file:///abs@<hash>` 因路径前导 `/` 判 `unsafe-path`；`file://` 无 authority/host 语义，`file://host/path@<hash>` 中 `host/path` 即仓库根相对路径，若不存在则 `path-absent`。
- **路径安全**：绝对路径、`.`/`..` 段、空段、尾斜杠、反斜杠 `\`、NUL/控制字符判 `unsafe-path`；不做大小写折叠、Unicode 归一化或重命名跟随；精确树匹配。
- **hash token 异常**：`<40hex>:path` 类旧形态、区间 `base..head`、相对表达式 `HEAD~1`/`a^`、reflog `HEAD@{1}`（文本形式经末位 `@` 切分后 hash 为 `{1}`，因 `{`/`}` 禁用判 [[STR-006]]（`unsupported temporal expression`）；结构化 `hash` 含 `{`/`}` 同样拒绝；`file://a@{1}/b@<hash>` 的 filepath 字面 `{`/`}` 合法）、空白/控制字符、`{`/`}`、`#`、`?`/`*`/`[`/`]`/`\`、前导 `-`、前导/尾随 `/`、`//`、`.lock` 后缀判 [[STR-006]]（hash 位置含 `#`/`[` 取 `selector is not part of a file coordinate`，其余非法 token 取 `unsupported temporal expression`）；完整 ID 长度与仓库对象格式不符、缩写歧义、非 commit、annotated tag 剥离后非 commit 判 `revision-unresolvable`；大写/混合十六进制按 `mutable-ref` 候选（`format` 拒绝为 [[STR-006]]）。
- **旧格式与 selector 回归**：`<40hex>:src/app.py`、`<40hex>:src/app.py#line=3`、`<40hex>:src/app.py#heading=Intro` 均须被拒，不得作为兼容分支接受；变异演练需证明守卫能抓回旧格式/注入 selector 的回归。
- **文件/对象类型**：空文件与二进制/非 UTF-8 文件仍是可解析的文件条目（返回 blob 对象 ID；不再有锚点解析或 `anchor-unresolvable`）；树、符号链接、gitlink 子模块判 `not-a-file`；路径不存在/大小写或 Unicode 不同判 `path-absent`。
- **仓库状态**：裸仓、非当前 HEAD 的不可变输入、可变 ref 解析提交不等于 HEAD 时 `workspace_observation=not-applicable`；仅可变 ref 且解析提交等于 HEAD 且有工作树时计算 `absent`/`clean`/`dirty`；解析不读工作树/索引内容作来源；浅克隆缺失对象判 `object-missing` 不 fetch；非 Git 判 `not-a-git-repo`、不可读判 `unreadable`（exit 2）。
- **事实与登记**：`contract.yaml` 必须保持 122 行且不新增第二登记行；fact 键保持 [[STR-008]]；`statement` 不能残留 `anchor_kinds` 或已移除结果类别（事实内容义务）；引擎三层声明事实启动校验——层 A1 CLI 用法/选项矩阵合法选项域（`--action {parse,format,resolve,check}`，fact 加载前校验，允许硬编码协议固定选项域）；层 A2 schema/键集/类型与协议标量常量（`file://`/`@`、0/1/2）校验；层 B 四成员词表作为运行时发射/分类词汇来自读取结果并作为唯一发射词汇（无硬编码第二份运行时成员表、无集合/键集合相等断言；「无第二份硬编码值域副本」专指层 B）；事实缺失/损坏/结构键集失配（含 `statement` 键集滞留 `anchor_kinds`、协议标量常量失配）时引擎 exit 2；既有 `declaration_facts` 消费者/守卫不要因新增第二条事实而破坏。
- **术语与词汇表**：`.specify/glossary.md` 已有 `Path-Time Positioning` proposed 词条，MUST 原地更新而非新增冲突词条；旧名保留为历史别名；避免把复合词当首选；`detect-conflict` 先跑，无冲突直接写入（`origin=auto` / `status=proposed`）。
- **生命周期计数**：base 实测已是 129 数据行 / `**Total Features**: 129`（非 brief 所述 128）；新增 137 行后表头 MUST 为 130；删改 135/136 行或回退其 `Ready for Review` 状态均属违规。
- **135/136 历史**：两规格目录与其 dated 证据/journal/checkpoints 只读；不因 137 取代协议定义而回溯改写或回退 135 状态；requirements 自身不得写死阻挡 137 新规格的 135 不可变断言。
- **requirements 阶段边界**：本阶段为文档型，不实现引擎/事实/守卫，不修改 plan-owned 文件，不运行测试套件/`--full`（E3 记 `not-run-docs-only`），不切分支/不建删 worktree/不 push。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载用户委托原文：唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与其后闭环引号 `"` 之间的 payload（前缀与闭引号显式排除在窗口外；payload 内含一个换行及其两侧空格）；该 payload MUST 与 canonical 原文逐字节相等——195 个 Unicode 字符（UTF-8 423 字节）、SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，快照与复算读数见 `test-evidence/verbatim-check.txt`；保留原语言、原标点（ASCII 引号、冒号、逗号、括号）、`;3)` 后的 13 个连续空格、换行及其后 3 个前导空格；不翻译、不改写、不概括、不折叠空白；原文及其语言为 canonical，本规格的 FR/SC 是其可判定解读而非替代；任何行动前转述按 Commission Fidelity（宪法 XXV；`shared/definitions/commission-fidelity-definitions.md`）记录台账（见 Overview）。
- **FR-002**: 「文件时空坐标(File Space-Time Coordinate)」概念 MUST 有且仅有一个权威定义点：原地演进既有 owner 文档 [[STR-001]]（框架源；`.specify/shared/definitions/` 为镜像投影），MUST NOT 新建第二 owner 文档或第二套协议定义；该文件 MUST 拥有：首选双语术语与定义、文件条目定位对象与组成（协议前缀 + 文件路径 + Git 版本标识）、规范形态/变体/零转义字面路径/路径安全/往返规则、时间与对象与仓库语义、解析与校验语义（四动作、封闭结果类别与退出码、只读确定性）、相邻概念边界表、框架面采用分类表（定位文件而非文件内容）、兼容/迁移/非目标、声明事实与引擎指针；其他位置 MUST 只按路径/节锚引用，MUST NOT 复述其闭集、表格或判据；任何新的闭集值域 MUST 由该 owner 或其登记的唯一声明事实单一声明；owner 文档 MUST 声明本特性（Feature 137）取代 Feature 135 的坐标协议定义，同时保留 135 为历史交付记录。
- **FR-003**: 规范双语术语 MUST 以简单明了的单词确立并统一绑定：首选术语逐字为 [[STR-007]]（半角括号形态 `文件时空坐标(File Space-Time Coordinate)`，遵守 `.specify/shared/guidelines/bilingual-expression.md` 唯一形态）；中文核心词「文件时空坐标」、英文核心词「File Space-Time Coordinate」；登记可检索别名至少包含用户原话「文件的时空坐标」、「时空坐标」、「coordinate」、「file spacetime coordinate」、「spacetime coordinate」、「file coordinate」与旧特性名「Path-Time Positioning / 文件路径的时空定位」（仅作框架特性历史名与来源，不作首选坐标术语）；owner 文档的 Owner Declaration 与定义章首处 MUST 双语并列给出 [[STR-007]]，`.specify/glossary.md` MUST 更新既有 `proposed` 词条（指向 [[STR-001]]）使 canonical 与变体与该首选术语一致，MUST NOT 新建第二条冲突词条或把旧复合名作为首选；规范正文 MUST 使用该首选术语，避免晦涩复合词；术语登记遵循 `.specify/shared/workflow/glossary.md`（先 `detect-conflict`，无冲突直接写入；unattended 下 `origin=auto` / `status=proposed`）。
- **FR-004**: 协议前缀 MUST 是固定字面量 [[STR-004]]（`file://`，小写、大小写敏感），紧跟仓库根相对 `<filepath>`，MUST NOT 在其后解析 RFC file URI 的 authority/host 分量；规范坐标文本 MUST 以 [[STR-004]] 开头；任何不以该字面前缀开头的输入（含旧形态 `<commit>:<path>` 与其他 scheme）MUST 判 [[STR-006]]（exit 1）；`file:///abs...`（前缀后以 `/` 开头）按路径安全判 `unsafe-path`（exit 1）；`file://host/path` 无主机含义：前缀后至最后一个 `@` 的全部字符即仓库根相对 `<filepath>`（若仓库根确有该路径的常规文件则按普通文件处理，否则 `path-absent`）；缺失 [[STR-004]]、缺失 [[STR-005]]、空路径或空 hash MUST 判 [[STR-006]]（exit 1）。
- **FR-005**: 定位对象 MUST 严格是 Git 提交树中的一个文件条目（常规文件 blob mode `100644`/`100755`），不是文件内部某行/标题/符号/文本；规范文本形态 MUST 恰含三部分：固定协议前缀 [[STR-004]]、仓库根相对文件路径、Git 版本标识（文本分隔符 [[STR-005]]）；结构化值 MUST 恰为两键 `{filepath, hash}`——协议前缀由协议固定、不是字段/不参与键集，携带 `locator`/`prefix` 等未知键按畸形结构化输入 exit 2（C-06/C-08/C-10/C-20）；两种形态均 MUST NOT 包含 `#line=`、`#heading=`、`#symbol=`、`[#<selector>]` 或任何 `anchor` / `selector` / `content_identity` 维度；`anchor` 与 `selector` MUST 从本协议语法与模型移除；任何 selector 形态输入（`#…` 后缀出现在 `<hash>` 位置或坐标尾部、或 `[#<selector>]` 作为定位符组成部分）MUST 一律判 [[STR-006]]（exit 1），MUST NOT 被解析为锚点、忽略或降级为可选；`#` 出现在 `<filepath>` 中仅作字面文件名字符、不构成 selector；引擎 MUST 移除锚点 action 参数、锚点解析与锚点错误分支及内容标识校验选项；声明事实 MUST 移除 `anchor_kinds`，封闭结果类别 MUST 不含 `anchor-unresolvable` 与 `content-mismatch`；文件内部的行/标题定位归既有 `path:line` 与 `path#Heading` pinning 等相邻机制（语义与格式不变），本协议不越界、不复制。
- **FR-006**: 规范文本形态 MUST 为 `[[STR-004]]<filepath>[[STR-005]]<hash>`（示例 `file://src/app.py@8824d1e9b03bd93e093583b029611e58a992ce77`，示例仅作示例不构成全集）；分段 MUST 固定为：先在输入开头精确匹配固定前缀 [[STR-004]]，再在余下字符串的**最后一个 `@`（从右往左）** 处切分为 `<filepath>`（左）与 `<hash>`（右）；`<filepath>` MAY 含字面 `@`（例如 `user@host/file.py`）以及字面 `#`、`:`、`%`、空格、Unicode、`[`/`]`、`{`/`}`（零转义，原样承载），切分后 `<filepath>` 与 `<hash>` 均 MUST 非空，缺失 [[STR-005]] 或任一侧为空 MUST 判 [[STR-006]]（exit 1）；`<filepath>` MUST 为仓库根相对 POSIX 路径并保留路径安全校验：MUST NOT 为绝对路径/前导 `/`、MUST NOT 含 `.` 或 `..` 段、MUST NOT 含空段或尾斜杠、MUST NOT 含反斜杠 `\`、NUL 或控制字符（`ord < 0x20` 或 `0x7F`），违规 MUST 判 `unsafe-path`（exit 1）；不做大小写折叠与 Unicode 归一化；`:`、`@`、`#`、`%`、空格与 Unicode 在 `<filepath>` 中是合法字面字符；`<hash>` 为 Git 版本标识 token，MUST 非空、MUST NOT 含 `:`、`#`、`{`、`}`、空白或控制字符，且 MUST NOT 为区间（`base..head`）、相对 revision 表达式（`~`、`^`）、reflog 选择符（`@{...}`）或其他被拒 revision 形态、`?`、`*`、`[`、`]`、`\`、前导 `-`、前导/尾随 `/`、`//`、`.lock` 后缀；`{`/`}` 禁用使文本与结构化输入对称拒绝 reflog——文本 `file://src/app.py@HEAD@{1}` 经末位 `@` 切分得 hash `{1}`，与结构化 `hash` 值 `HEAD@{1}` 同样判 [[STR-006]]（`unsupported temporal expression`，exit 1）；filepath 侧的 `{`/`}` 为字面字符（如 `file://a@{1}/b@<hash>` 合法）；违反 MUST 判 [[STR-006]]（exit 1）。
- **FR-007**: 零转义字面路径与往返 MUST 固定：本协议不存在百分号转义层——`<filepath>` 按字面原样承载，`#`、`:`、`@`、空格、Unicode、`%`、`[`/`]` 均为普通字面字符，MUST NOT 被编码、解码、二次解码或静默规范化（`%25`/`%23` 按字面字符处理）；路径安全校验仍 MUST 拒绝绝对路径/前导 `/`、`.`/`..` 段、空段、尾斜杠、反斜杠 `\`、NUL 与控制字符（`ord < 0x20` 或 `0x7F`）→ `unsafe-path`（exit 1）；`format` MUST 原样输出规范文本形态 `[[STR-004]]<filepath>[[STR-005]]<hash>`（不做转义、归一化或路径改写）；`x` 为规范结构化位置值 `{filepath, hash}`（`hash` 为完整小写 commit 对象 ID，`filepath` 路径安全合法；不含 anchor/selector/content_identity）时 `parse(format(x)) == x` MUST 成立，对规范文本 `s`，`format(parse(s))` MUST 产出规范文本形态；`format` MUST 只接受完整小写 commit hash（恰 40 或 64 位小写 ASCII 十六进制 `[0-9a-f]`，不访问仓库）与合法 filepath，并拒绝缩写提交、可变 ref、大写/混合大小写十六进制与 hash 含 `#`/`[` 等非法字符（含 selector 形态）→ [[STR-006]]（exit 1），拒绝非法路径 → `unsafe-path`（exit 1）；畸形结构化输入（非 JSON、非 JSON 对象、缺必填字段、类型错误、未知键，含已移除的 `anchor`/`selector`/`content_identity` 以及 `locator`/`prefix` 等文本/前缀键）MUST 退出 2；`format` 只接受结构化值 `{filepath, hash}`、无文本输入面，结构化输入不含协议前缀分量，缺失 [[STR-004]] 前缀的拒绝归 `parse`/`resolve`/`check` 文本定位符动作（C-01/C-06、C-08、C-18）；`format` MUST NOT 静默升级、归一化或访问仓库。
- **FR-008**: 旧格式 MUST 明确拒绝而非静默兼容：旧形态 `<40hex>:<path>`（含 `<40hex>:src/app.py` 与带 `#line=3`/`#heading=`/`#symbol=` 的旧坐标）以及任何缺 [[STR-004]] 前缀、selector 形态（`#…` 出现在 `<hash>` 位置/坐标尾部或 `[#<selector>]` 作为定位符组成部分）的文本输入，在 `parse`、`resolve` 与 `check` 中 MUST 一律判 [[STR-006]]（exit 1），MUST NOT 自动转换、兼容接受或降级为其他类别；`format` 只接受结构化 `{filepath, hash}`、无文本输入面（无前缀分量；携带 `locator`/`prefix` 等未知键按 C-10/C-20 畸形结构化输入退出 2），其 hash 含 `#` 等非法字符（含 selector 形态）或非规范时间组件 MUST 判 [[STR-006]]（exit 1），非法路径判 `unsafe-path`（exit 1）（`<filepath>` 中的字面 `#` 属零转义合法字符，不按 selector 拒绝）；缺失 [[STR-004]] 前缀的拒绝归 `parse`/`resolve`/`check` 文本定位符动作（C-01/C-06）；裁决理由 MUST 记录在 owner 与 requirements：本能力刚合入（135 于 2026-12-22 合入，尚无历史持久坐标需要兼容），明确拒绝旧格式可避免两套格式并存造成混淆，是「不易混淆、易用」的关键；旧格式与 selector 正反守卫及变异演练见 FR-017。
- **FR-009**: 引擎 MUST 仍为单一离线只读确定性引擎 [[STR-003]]（框架源 + `.specify/scripts/python/` 镜像），动作封闭为 `parse` / `format` / `resolve` / `check` 四值，MUST NOT 有第五动作/子命令/第二引擎；`parse` MUST 为纯词法解析单条文本定位符，返回 hash 输入、`input_category`、原样字面 `filepath` 与原 `locator`，MUST NOT 含 `anchor`/`selector`/`content_identity`，MUST NOT 访问仓库或判定可解析性/归一化，合法 exit 0，语法失败 [[STR-006]]（exit 1），路径安全失败 `unsafe-path`（exit 1）；`format` MUST 为规范序列化器（见 FR-007）；`resolve` MUST 接受单条定位符（文本或结构化）+ 显式 `--repo`，只经目标仓库 Git 对象库解析并归一化为完整小写 commit 对象 ID，成功输出 `resolved`、`commit`、`input_category`、`filepath`、`blob`、`workspace_observation`（无 anchor/content_identity）；`check` MUST 接受一条或多条定位符 + 显式 `--repo`，按输入序输出逐项封闭结果与聚合摘要，全部 `resolved` exit 0，至少一项定位符级失败 exit 1；`resolve`/`check` MUST 对 `[[STR-004]]<filepath>[[STR-005]]<可变ref或缩写>` 输入归一化为完整 hash，且返回 `blob` 对象 ID 作为定位到文件本身的证明，工作区观察四值保留。
- **FR-010**: 封闭结果类别 MUST 精简为恰 9 值：`resolved`、[[STR-006]]、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`（自 135 的 11 值移除 `anchor-unresolvable` 与 `content-mismatch`）；任何非 `resolved` 类别 MUST 作为失败如实呈现，MUST NOT 伪造成功或静默降级；退出码 MUST 固定为 `0`（请求的全部操作成功）、`1`（至少一项定位符级失败：[[STR-006]]、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`，含 `format` 的定位符级拒绝）、`2`（用法/输入/环境错误：未声明选项、缺失或非法参数、畸形结构化输入、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）；多值冲突优先级 MUST 为 `2` > `1` > `0`；空输入集合 MUST 退出 2 且不输出任何 `resolved`；单条判定 MUST 按固定顺序并在首个失败停止：语法与路径安全 → 仓库上下文与时间解析 → 路径在提交树中的存在与对象类型（仅常规文件 blob 可继续）；环境/用法错误 MUST 先于逐条判定且不得输出部分逐项 `resolved`；批量 `check` MUST 按输入顺序稳定输出并携带 0-based `index` 与原始 `locator`，重复定位符各自独立不去重，`summary` 计数 MUST 一致（`total = results 长度`、`resolved + failed = total`），按内容排序的清单 MUST 按 UTF-8 字节序稳定。
- **FR-011**: 时间、对象与仓库语义 MUST 闭环：可接受时间输入封闭三类：`full-commit`（恰 40 或 64 位小写 ASCII 十六进制 `[0-9a-f]`）、`abbreviated-commit`（长度 ≥4 且不为 40/64 的小写 ASCII 十六进制串）、`mutable-ref`（其余可接受 token，含 `HEAD`、branch、轻量/annotated tag 及大写/混合大小写十六进制）；`parse` MUST 只按无仓库词法规则分类并披露、不归一化，`resolve`/`check` MUST 才归一化为完整小写 commit 对象 ID；仓库对象格式 MUST 经只读 Git 查询读取（`sha1` → 40 位、`sha256` → 64 位），完整 ID 长度与对象格式不符、缩写歧义、ref 不存在、非 commit 对象、annotated tag 剥离链后仍非 commit MUST 判 `revision-unresolvable`（exit 1）；可变 ref MUST 在调用时解析一次并归一化为完整 commit ID 写入结果，冻结载体只允许完整提交 ID；时间组件 MUST 解析为提交对象；路径目标 MUST 解析为该提交树中的常规文件 blob（mode `100644`/`100755`），树（`040000`）、符号链接（`120000`）、gitlink 子模块（`160000`）MUST 判 `not-a-file`（exit 1），路径在该提交树不存在（不跟随重命名、不做大小写/Unicode 归一化）MUST 判 `path-absent`（exit 1）；仓库上下文 MUST 只由显式 `--repo PATH` 提供，MUST NOT 从引擎自身路径或 `.specify/` 祖先搜索自定位，嵌套 worktree MUST 解析为其自身 gitdir/HEAD/对象库，bare 仓库可作上下文；非 Git 或顶级不可解析 MUST 判 `not-a-git-repo`（exit 2），仓库/对象存储不可读 MUST 判 `unreadable`（exit 2），浅克隆缺失 commit/tree/blob 对象 MUST 判 `object-missing`（exit 1）；MUST NOT fetch、访问网络或回退工作树/HEAD/空值猜测；只读 Git 查询 MUST 使用 argv 数组无 shell 插值。

- **FR-012**: 工作区观察与只读确定性 MUST 保持：`workspace_observation` 封闭四值为 `not-applicable` / `clean` / `dirty` / `absent`；`not-applicable` = 输入为不可变提交（完整或缩写），或输入为可变 ref 但解析提交不等于当前 `HEAD`，或上下文为 bare 仓库（无工作树）；仅当输入类别 `mutable-ref`、解析提交等于当前 `HEAD` 且上下文有工作树时计算：`absent` = 工作树该路径无目录项，`clean` = 工作树该路径为常规文件、字节内容等于解析 blob 字节且索引以同一 blob 对象 ID 跟踪，`dirty` = 其余情形（字节不同、索引对象不同或未跟踪、已暂存改动、非普通文件等）；观察 MUST 只读（nofollow `lstat`、字节比较、只读索引查询）且不刷新索引/不写状态，观察永不改变解析结果，解析 MUST NOT 读取工作树或索引内容作为来源；引擎 MUST 只读、离线、零写盘（含 sibling import 前设置 `sys.dont_write_bytecode = True`，不写文件/缓存/索引/锁/临时文件）、零网络、不 fetch、不修改任何 Git 状态（工作树/索引/refs/对象库）；输出 MUST 只由显式输入、引擎所属仓库的声明事实与目标仓库只读 Git 对象状态决定，MUST NOT 依赖 mtime、当前时间、随机数、时区、locale、环境变量顺序、当前工作目录或文件系统遍历顺序；同一输入与仓库状态双跑输出 MUST 逐字节一致；错误消息 MUST NOT 含绝对路径/时间戳；`-h`/`--help`/`--version` MUST 零副作用，`--version` 输出单行机器可读身份，未声明选项 MUST 在动作前以非零退出（exit 2）。
- **FR-013**: 声明事实 MUST 原地演进且保持单一声明：[[STR-002]]（框架源 + `.specify/shared/` 镜像）MUST 保留事实键 [[STR-008]]（`fact: path-time-positioning`），`shared/declarations/contract.yaml` MUST 保持恰好 122 行且不新增第二条登记（第 122 行既有登记 `[[STR-008]]: shared/declarations/facts/path-time-positioning.yaml` 原样保留，避免破坏既有 `declaration_facts` 消费者与 contract 登记）；`statement` 键集精确为 6 键：`actions`（4 值：`parse`/`format`/`resolve`/`check`）、`time_input_categories`（3 值：`full-commit`/`abbreviated-commit`/`mutable-ref`）、`result_categories`（FR-010 的 9 值闭集）、`workspace_observations`（4 值：`not-applicable`/`clean`/`dirty`/`absent`）、`canonical_form_tokens`、`exit_codes`（键 `ok: 0` / `locator-failure: 1` / `input-error: 2`），MUST NOT 含 `anchor_kinds` 或任何已移除类别；`canonical_form_tokens` 键集精确为 2 键：`scheme_prefix: "file://"`（[[STR-004]]）与 `filepath_hash_separator: "@"`（[[STR-005]]），零转义闭集下无转义 token；`consumers` 列表同步更新；引擎每次动作前（`-h`/`--help`/`--version` 除外）MUST 执行三层声明事实启动校验(declaration-fact startup validation)：层 A1（CLI 用法/选项矩阵，协议接口契约，fact 加载前按 C-17/C-18/C-19/C-28 校验）——`--action {parse,format,resolve,check}` 合法选项域与选项组合矩阵，合法选项域为协议接口固定常量，引擎 MAY 且 MUST 以硬编码合法选项域校验并输出 `invalid choice for --action: <value>`（`_validate_matrix` 选项域元组属此层，不是「第二份成员词表」；`--action bogus` + 损坏 fact 先报 usage 错误）；层 A2（经 `scripts/python/declaration_reader.py` 读取该事实后执行的 schema/键集/类型与协议标量常量校验）——顶层键集、`statement` 精确 6 键、各成员集类型与结构、`canonical_form_tokens` 恰 2 键且值为 `scheme_prefix: "file://"`（[[STR-004]]）与 `filepath_hash_separator: "@"`（[[STR-005]]）、`exit_codes` 恰 3 键且值为 `ok: 0`/`locator-failure: 1`/`input-error: 2`（这些协议标量常量由 C-01/C-02/C-25/C-27 固定，校验它们允许且必须，不构成第二份闭集成员副本）；层 B（运行时发射/分类词表）——四个封闭成员词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`）作为运行时输出/分类/动作派发词汇，其成员 MUST 仅来自该次读取结果并作为唯一发射词汇——引擎的最小发射条件表即该次读取所得的值域（单一真源），引擎代码 MUST NOT 硬编码与事实并行的运行时发射/分类成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值；「无第二份硬编码值域副本」专指层 B；该事实缺失、损坏或结构/键集不合（含必填键缺失、类型错误、`statement` 键集滞留 `anchor_kinds`、协议标量常量值不符）MUST 退出 2 且不输出结果，MUST NOT 静默默认；四成员词表的超集未实现成员不靠代码内第二份成员表检测（T-005 expected_sacrifice：超集成员不被发射、不退出 2；子集缺失所需标签由结构/键集校验与引擎控制流 fail-closed）。
- **FR-014**: 复用演进与零第二套 MUST 成立：本特性 MUST 原地更新既有唯一交付面：owner 文档 [[STR-001]]、声明事实 [[STR-002]]、引擎 [[STR-003]]、6 个既有守卫模块（FR-017）、glossary 词条（FR-003）、framework-map 描述（FR-015）与含旧格式字面量的接线指针（FR-015）；MUST NOT 并置第二套协议/owner/fact/引擎/存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/第三方依赖/新 `/speckit.*` 命令/技能/强制门；既有 owner 语义与格式（pinning 与 `path#Heading`、pin-audit、证据合同与 `evidenceRefs`、journal 指针文法、seal `pinned_commit`、技能引用、docs `Source:` pointer、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer/journal）MUST 保持不变；owner 与 137 文档 MUST 声明 137 取代 135 的坐标协议定义，135 作为历史记录保留；Feature 135 与 136 状态 MUST 不动。
- **FR-015**: 文档与接线 MUST 同步且指针-only：`.specify/glossary.md` MUST 原地更新既有 proposed 词条为 [[STR-007]]（见 FR-003），不新增冲突词条；`shared/definitions/framework-map.md` 的三行（owner/事实/引擎）MUST 更新为 [[STR-007]] 术语与 `file://<filepath>@<hash>` 描述、不再描述锚点/旧 `:` 形态，且路径可解析；16 个既有接线源（3 shared workflow + 3 command templates + 10 skills）中凡出现旧规范形态字面量（`<commit>:<path>`、`#line=`/`#heading=`/`#symbol=`）或锚点描述的指针句 MUST 同步为仅指向 [[STR-001]] 或新形态；若只引用 owner 路径与「路径 + Git 版本」抽象概念则无需改动，plan 的 Fact Impact Sweep MUST 实测并列出两类集合（改动/未改动）；docs-sync 评估 MUST 执行；MUST NOT 新增未授权常驻 instructions 节；MUST NOT 复制 owner 闭集或判据。
- **FR-016**: 概念边界与采用分类 MUST 原地更新：owner 文档相邻概念边界表 MUST 更新并保持可判定（每行：概念、是否文件时空坐标、可判定判据、既有 owner 指针），至少覆盖下表 `### 相邻概念边界判定（FR-016 展开）` 的全部行类；owner 文档框架面采用分类表（14 面类）MUST 保留并更新为定位文件而非文件内容（活路径引用 vs 时间冻结引用判据不变：检验问句「文件后续变化后该陈述是否仍在陈述旧内容？」）；既有指针文法不变、不造第二套指针文法；文件内部行/标题定位明确归相邻机制、本协议不越界；模板/指令面指针按 FR-015。
- **FR-017**: 确定性守卫与测试效率 MUST 成立：6 个既有守卫模块（`tests/contract/test_path_time_positioning_owner.py`、`tests/contract/test_path_time_positioning_grammar.py`、`tests/contract/test_path_time_positioning_engine.py`、`tests/contract/test_path_time_positioning_declarations.py`、`tests/contract/test_path_time_positioning_wiring.py`、`tests/integration/test_path_time_positioning_init.py`）MUST 原地更新并覆盖：首选双语术语/owner 结构、`[[STR-004]]<filepath>[[STR-005]]<hash>` 文法与 last-`@` 切分、零转义字面路径与往返、selector 形态与旧格式 [[STR-006]] 拒绝、`format` 限制、9 类结果与退出码、时间/仓库/工作区观察、只读确定性、事实更新（精确 6 键 `statement` + 2 键 `canonical_form_tokens`）与 `contract.yaml` 122 行、镜像与接线；每类 MUST 有正反 fixture；至少一次变异演练 MUST 证明移除/反转关键规则（如放行旧格式或重新注入 selector 解析）使至少一条具名守卫转红，随后复原并转绿；既有断言 MUST 更新而非删除/跳过/放宽；测试 MUST 经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行，单节点/单文件用 `--serial`、一般小集用 `--workers 4`，MUST NOT 在 requirements 阶段运行 `--full` 或测试套件（文档型阶段记 E3 `not-run-docs-only`）；后续 implement 全量仅按 136 两槽位约定（baseline 槽位在 implement 起点、名单落 `<spec-dir>/baseline-failed.txt`）。
- **FR-018**: 历史档案与状态 MUST 只读不改：`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 下全部 dated 制品/证据/journal/checkpoints MUST NOT 被修改或回溯改写；`.specify/features/135-path-time-positioning.md` 与 `.specify/features/136-sdd-loop-efficiency.md` 及 `.specify/features.md` 中 135/136 行的 `Status` MUST 保持（135 与 136 均 `Ready for Review`，不得回退）；137 只声明取代 135 的坐标协议定义，不改写 135 的行/状态/历史；既有 135 不可变守护天然满足（不改 `specs/135`）；requirements.md MUST NOT 写入妨碍 137 新规格落盘的 135 目录不可变断言。
- **FR-019**: 文档纪律 MUST 成立：新写/修改的规范正文 MUST 遵守 One Source of Truth（语义 owner 与机器事实单一声明、不复制闭集）、Bilingual Expression（[[STR-007]] 以半角括号形态 `文件时空坐标(File Space-Time Coordinate)` 在定义处双语并列且各文档一致）、User-Facing Comprehension、Closed-Set Claims（任何包含性/稳定性声明按五要件可判定）、Gitignore Discipline（新 scratch 先忽略；交付证据为 intended deliverable）与 Directory Governance；框架源改动 MUST 经 `scripts/python/sync-mirrors.py` 生成 `.specify/` 镜像（`--check` 零漂移、不手改镜像）；新文本 MUST client-neutral（不以本线 Feature 编号或绝对工作区路径作为运行时规则）；docs-sync 评估 MUST 执行且不复制规则正文；未授权新增常驻 instructions 节 MUST NOT 出现。
- **FR-020**: requirements 阶段 MUST 落盘并留痕（只做本阶段）：只就地填写 `.specify/specs/137-file-spacetime-coordinate/requirements.md`（`Related Feature` 137、`**Status**: Draft`、`**Flow Class**: execution`、`**Flow Type**: -`）、生成 `checklists/requirements.md`、新建 `.specify/features/137-file-spacetime-coordinate.md`（Status `Draft`）、向 `.specify/features.md` 追加 137 行（`Status: Draft`、Spec Path 指向本规格）并把 `Total Features` 表头与数据行同趟编辑到一致（base 实测 129 数据行 / `**Total Features**: 129`，加 137 行后 MUST 为 130；brief 所写 128→129 为陈旧前提，按 `feature-integration.md` 与 `test_registry_completeness.py` 校正并披露，见 A-18）；test-evidence MUST 落 `verbatim-check.txt`、`flow-class-lookup-before.txt`/`flow-class-lookup.txt`、`requirements-validator.txt`、`pre-analyze.txt`、`decomposition-plan.txt`、`overlap.txt`、`measurements-2026-12-23.txt`、`candidate-binding.txt`、`scaffold.txt`、`requirements.jsonl`；wrap-up MUST 落 run-determination/exec-quant/feedback/retention closeout 记录（unit-id `skill:create-requirements`、run_id `r20261223T031800Z-137a`）；本阶段 MUST NOT 修改 plan-owned 文件、实现引擎/事实/守卫/模板，不切分支、不建/删 worktree、不 push、不还原既有脏文件。
- **FR-021**: 范围闭合 MUST 以可判定包含式声明表达（细节与复算命令见 SC-009）：基线参照物为 feature base 提交 `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`；比较单元为仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`）；允许差异集 MUST 由具名来源机械导出：plan Expected Artifact Set（固定快照）、规格子树证据类（`.specify/specs/137-file-spacetime-coordinate/` 下 requirements/checklists/test-evidence/notes/checkpoints/journal/verification/coverage-baseline/baseline-failed.txt 与 review 后 closure 槽位名单 final-failed*.txt）、生命周期目标（`.specify/features.md` 137 行与计数、`.specify/features/137-file-spacetime-coordinate.md`）、阶段 wrap-up 记录类（session/feedback/exec-quant/retention closeout）、plan 声明的既有文件原地更新类（owner、fact、engine、glossary、framework-map、6 守卫、被实测的旧字面量接线指针）；允许集之外变更路径数 MUST 为 0；允许集内 MUST 满足结构不变量：无第二引擎/存储/命令/技能、镜像不手改、无 push、既有脏文件未提交/未还原；声明 MUST 给出推翻/失败条件与可复算命令；MUST NOT 使用「其余/未受影响」等未定义聚合词。
- **FR-022**: 非目标与硬边界 MUST 保持不变：不联网、不 fetch、不修改 Git 历史、不 push；不新增第二套存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/第三方依赖/命令/技能/强制门；不回溯重写既有记录；不跟随重命名历史、不做 `git blame` 语义、不做语言特定符号解析；不以 mtime/「最新 HEAD」定位；内容哈希或内容标识不得替代时空坐标或从哈希反推路径/内容；不强迫冻结活路径引用；不改变既有 owner 的格式语义；不重新引入 anchor/selector/content_identity 作为坐标维度；不放宽任何既有质量门或守卫断言；不修改 `templates/commands/` 与 per-tool 命令副本（除非 plan 实测指出必要且同步生成器，默认不改）。

### 相邻概念边界判定（FR-016 展开；逐行可判定，owner 指针为准）

| 概念(concept) | 是否文件时空坐标(is file space-time coordinate) | 可判定判据(decidable criterion) | 既有 owner 指针(existing owner pointer) |
|---------------|-----------------------------------------------|---------------------------------|------------------------------------------|
| 普通文件路径 / Markdown 链接 / docs `Source:` pointer | 否（活路径引用） | 空间-only、无时间组件，指向当前 owner 或当前位置 | `docs/concepts/documentation-model.md` § Source Pointer Grammar；`shared/guidelines/one-source-of-truth.md` |
| `path#Heading` pinning locator 与 pin-audit | 否（空间-only 活定位符；文件内部标题定位） | 路径 + 标题锚点，无时间组件；pin-audit 只解析声明 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` | 否（空间-only 活引用；文件内部行定位） | 路径 + 行号，校验文件存在与行范围，无时间 | `shared/guidelines/checklist-methodology.md` § file-line |
| 内容锚点 / `[#<selector>]`（`line`/`heading`/`symbol`） | 否（已从本协议移除；selector 形态/旧形态输入判 [[STR-006]] exit 1） | 不再属于本协议语法/模型；`#` 仅在 `<filepath>` 中作字面文件名字符；文件内部定位归相邻机制 | 本 owner（FR-005）；`shared/definitions/pinning-definitions.md` |
| 技能引用（bare / slash / at / `skill:` / 路径） | 否 | 归一化到技能或命令面，不定位文件条目 | `shared/definitions/skill-reference-definitions.md` |
| 证据指针 / `evidenceRefs` | 否（可作时间敏感载体取值） | 仓库相对路径或不可逆哈希，无时间 | `skills/internal/collect-evidence/references/evidence-contract.md` |
| journal 指针 `persistent:<kind>:<target>[#<anchor>]` / `runtime:<kind>:<target>` 与 `commit:<sha>` | 否（单组件指针文法） | `persistent:commit:<sha>` 时间-only、路径指针空间-only；并列出现不等于组合坐标；journal 文法不变 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| `commit:<sha>` / `base..head` / `REVIEW_BASE` / `REVIEW_HEAD` | 否（时间-only 或区间） | 标识版本或区间，不指向具体文件条目；区间不接受为 hash | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| 依赖版本 pin（`pyproject.toml`） | 否 | 工具/依赖版本约束，非文件定位 | `pyproject.toml` |
| seal `pinned_commit` | 否（时间-only 字段） | 封装回执的提交身份，可作记录级时间上下文 | `scripts/python/seal-utils.py` |
| 状态脊 `stage_base_commit` / `spine_stage_base_commit` | 否（记录级时间字段） | 阶段基线提交 ID，可作上下文绑定 | `skills/external/sdd-loop-driver/references/state-awareness.md`；`skills/external/sdd-loop-driver/scripts/loop-state.py` |
| Anchor / Goal 定义 | 否（活撰写定义） | `.specify/anchoring/`、`.specify/goals/` 的活档案；引用为活路径 | `shared/definitions/anchor-definitions.md`；`shared/definitions/goal-definitions.md` |
| `git rev-parse` / `git show <rev>:<path>` / `git blame` | 否（既有 git 用法） | 既有查询操作，语义不变；引擎只复用同类只读对象查询 | git 本身；既有脚本如 `scripts/python/doc-consistency-check.py` |
| 内容标识 / 内容摘要（content identity / digest） | 否（已从本协议模型移除，非坐标组成） | 不构成定位，不进入坐标语法/往返/结果类别 | 本 owner（FR-005、FR-013） |

### 采用分类判据与面类映射（FR-016 展开；逐面类可判定）

**固定判据顺序**：① 若引用意在指向当前 owner/当前定义/当前文件位置并预期随文件演化继续指向当前内容 → **活路径引用(live path reference)**；② 若引用陈述某一 Git 版本下文件或过去状态（dated 记录、评审、验证、checkpoint、状态脊、seal 回执、历史与会话记录等载体中的内容主张）→ **时间冻结引用(time-frozen reference)**；③ 混合载体按字段/行分别归类——当前态字段是活路径引用，dated 内容主张是时间冻结引用；④ 没有显式时间上下文而使用「当前 HEAD / 最新版本 / mtime」等措辞的写法 MUST NOT 被接受为文件时空坐标。检验问句：若目标文件在后续提交发生变化，该陈述是否仍在陈述旧内容？是 → 时间冻结引用；否 → 活路径引用。本特性把 135 时代「文件或内容」的定位语义收敛为**只定位文件条目**，采用分类与既有指针文法不变。

| 面类(face class) | 分类(classification) | 义务(MUST / MAY / MUST NOT) | 既有 owner 指针(existing owner pointer) |
|------------------|----------------------|-----------------------------|------------------------------------------|
| `shared/definitions/`、`shared/guidelines/`、`shared/workflow/`、`shared/patterns/`、`shared/declarations/`、glossary、framework-map、instructions 交叉引用 | 活路径引用 | MUST 保持空间-only；MUST NOT 被要求冻结或自动改写；仅在明确引用历史内容时 MAY 以时间冻结形态出现 | `shared/guidelines/one-source-of-truth.md`；本页相邻概念边界节 |
| docs 链接与 `Source:` pointer grammar | 活路径引用 | MUST 保持无时间组件与既有文法；MUST NOT 重定义 `Source:` pointer 文法 | `docs/concepts/documentation-model.md` § Source Pointer Grammar |
| `path#Heading` pinning locator 与 pin 声明 / pin-audit | 活路径引用（空间-only locator；文件内部标题定位） | MUST 保持既有语法/语义/事实/finding 集不变；MUST NOT 追加时间组件或当作本坐标 | `shared/definitions/pinning-definitions.md` § 定位符；`scripts/python/pin-audit.py` |
| `path:line` 文件行引用 | 活路径引用（文件内部行定位） | MUST 保持既有校验与语义；MUST NOT 被本协议取代 | `shared/guidelines/checklist-methodology.md` § file-line |
| 技能引用（bare / slash / at / `skill:` / 路径） | 活路径 / 名称归一化引用 | MUST 按既有语法归一化；MUST NOT 被视为文件时空坐标 | `shared/definitions/skill-reference-definitions.md` |
| 证据 `findings.json` / `evidenceRefs` 与 test-evidence dated 记录 | 混合载体：合同字段活指针；dated 内容主张时间冻结引用 | 合同形状 MUST 不变；dated 证据声明某版本内容时 MUST 以自包含坐标或同记录显式提交上下文绑定；MUST NOT 回溯改写旧证据 | `skills/internal/collect-evidence/references/evidence-contract.md`；`scripts/python/evidence-utils.py` |
| journal 指针与 `commit:<sha>` | 既有单组件指针文法不变；journal 为 dated 记录 | MUST 保持既有指针文法与封闭 `pointer_kinds`；journal 中的文件内容主张 MUST 以自包含坐标或该记录显式提交上下文绑定 | `shared/declarations/facts/journal-format.yaml`；`scripts/python/journal-utils.py` |
| 评审记录 `review.md`（`REVIEW_BASE`/`REVIEW_HEAD`）、验证记录 `verification.md`（`baseline_commit`）、checkpoint、状态脊（`stage_base_commit`/`spine_stage_base_commit`）、seal 回执（`pinned_commit`） | 时间冻结引用（dated 记录载体） | MUST 使路径内容主张绑定到该记录唯一不可变或已归一化提交上下文，或使用自包含坐标；多提交记录 MUST 逐路径绑定；MUST NOT 把可变 ref 或缩写提交写入冻结锚点 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`state-awareness.md`；`scripts/python/loop-state.py`；`scripts/python/seal-utils.py` |
| feature 注册表/详情、register 的 dated 记录与 Status Tracking 行 | 混合载体：当前态字段活引用；dated 内容主张时间冻结引用 | 当前态字段 MUST 保持活引用；新建或修改的 dated 内容主张 MUST 绑定时间；MUST NOT 回溯改写既有 dated 行 | `.specify/features.md`；`.specify/features/<ID>.md`；`shared/workflow/feature-integration.md` |
| history / session / knowledge / memory 记录 | 时间冻结引用（dated 记录） | 新建或修改的内容主张 MUST 使用自包含坐标或同记录显式提交上下文；布局与文法 MUST 不变；MUST NOT 回溯重写 | `.specify/history/`、`.specify/session/`、`.specify/knowledge/` |
| Anchor / Goal 定义（`.specify/anchoring/`、`.specify/goals/`） | 活路径引用 | MUST 保持活路径引用；MUST NOT 被强制冻结 | `shared/definitions/anchor-definitions.md`；`shared/definitions/goal-definitions.md` |
| 依赖版本 pin（`pyproject.toml` 等） | 非时空定位（版本约束） | MUST NOT 被当作文件时空坐标或要求时间组件 | `pyproject.toml` |
| 提交与区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE`/`REVIEW_HEAD`） | 时间-only 身份或区间引用 | MUST 保留既有 diff/review 语义；区间 MUST NOT 作为本机制 hash（[[STR-006]]）；MAY 作同记录上下文 | `skills/external/sdd-loop-driver/references/stage-prompts.md`；`shared/workflow/acceptance-hardening.md` |
| commands / templates / skills / agents 指令面 | 活指令文本 | MUST 保持自身路径引用为活引用；写入或核验时间冻结引用的指令 MUST 以指针引用概念 owner [[STR-001]]（适用处引用引擎 [[STR-003]] 的 `check`）；MUST NOT 复制 owner 判据或强制冻结活引用 | 模板/技能/代理指令各自 owner；本规格 FR-015 |

### 显式排除项（Out of Scope）

- **不定位文件内容**：不提供 `line`/`heading`/`symbol` 锚点、`[#<selector>]`、`anchor`/`selector` 维度或相关 action 参数/错误分支；文件内部行/标题定位归既有 `path:line`/`path#Heading` pinning 等相邻机制，本协议不越界、不复制（FR-005、FR-016）。
- **不保留内容标识作为坐标组成**：`content_identity`、`content-mismatch` 与 `anchor-unresolvable` 从坐标模型/事实/结果类别移除；不从哈希反推路径或内容位置（FR-005、FR-010、FR-013、FR-022）。
- **不静默兼容旧格式**：`<commit>:<path>`、`<40hex>:src/app.py`、带 `#selector` 的输入一律拒绝 `invalid-locator`，不做自动转换或双格式并存（FR-008）。
- **不新建第二套机制**：不新增第二 owner/fact/engine/协议/存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/第三方依赖/`/speckit.*` 命令/技能/强制门（FR-014、FR-022）。
- **不修改历史与既有 owner 语义**：不回溯改写 `.specify/specs/135-path-time-positioning/`、`.specify/specs/136-sdd-loop-efficiency/` 或既有记录；不改变 pinning/evidence/journal/seal/skill-reference/docs `Source:`/`path:line`/状态脊/feedback/wrap-up 语义与格式；不回退 135/136 状态（FR-014、FR-016、FR-018）。
- **不联网与不改 Git 状态**：不联网、不 fetch、不修改 Git 历史、不 push；引擎不写工作树/索引/refs/对象库（FR-011、FR-012、FR-022）。
- **不越阶段**：requirements 阶段不实现引擎/事实/守卫/模板、不修改 plan-owned 文件、不运行测试套件/`--full`（FR-020）。

### Key Entities *(include if requirement involves data)*

- **File Space-Time Coordinate（文件时空坐标）**：规范文本形态由固定协议前缀 [[STR-004]]、仓库根相对 filepath 与 Git 版本标识 hash 三部分组成；结构化值恰为两键 `{filepath, hash}`（协议前缀由协议固定、不是字段/不参与键集）；不含 anchor/selector/content_identity（FR-002、FR-005、FR-006）。
- **File Component（文件组件）**：仓库根相对 POSIX 文件路径；可含字面 `@`、`#`、`:`、`%`、空格、Unicode（零转义、原样承载）；受路径安全校验，不含仓库身份（FR-006、FR-007）。
- **Temporal Component（时间组件）**：Git 版本输入（完整/缩写提交、`HEAD`/branch/轻量或 annotated tag），解析后归一化为完整小写 commit 对象 ID 并披露输入类别；`format` 只接受完整小写 40/64 位 hex（FR-007、FR-011）。
- **Canonical Text Form（规范文本形态）**：`[[STR-004]]<filepath>[[STR-005]]<hash>`，最后 `@` 切分，可往返（FR-004、FR-006）。
- **Resolution Result（解析结果）**：封闭结果类别之一 + 归一化 `commit` + `input_category` + `filepath` + `blob` 对象 ID + `workspace_observation`（无 anchor/content_identity）（FR-009、FR-010、FR-012）。
- **Workspace Observation（工作区观察）**：四值 `not-applicable`/`clean`/`dirty`/`absent`，只读观察且不改变解析结果（FR-012）。
- **Declaration Fact（声明事实）**：[[STR-002]] 中键 [[STR-008]] 的最小 `statement`（恰 6 键：actions/time_input_categories/result_categories/workspace_observations/canonical_form_tokens/exit_codes；`canonical_form_tokens` 恰 2 键 `scheme_prefix`/`filepath_hash_separator`），启动时由引擎执行三层校验：层 A1 CLI 用法/选项矩阵合法选项域（`--action {parse,format,resolve,check}`，协议固定、fact 加载前校验，允许硬编码）；层 A2 schema/键集/类型与协议标量常量（`file://`/`@`、0/1/2）校验；层 B 四成员词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`）作为运行时发射/分类词汇来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表或集合/键集合相等断言（「无第二份硬编码值域副本」专指层 B）（FR-013）。
- **Owner Document（owner 文档）**：[[STR-001]]，唯一语义 owner，承载术语、定义、形态、边界、采用分类与引擎指针（FR-002）。
- **Live Path Reference / Time-Frozen Reference（活路径引用 / 时间冻结引用）**：两类引用判据与采用边界保持既有语义，采用分类表更新为只定位文件条目（FR-016）。
- **Surface Adoption Row（采用分类行）**：owner 采用分类表的一行：面类、分类、MUST/MAY/MUST NOT、判据、既有 owner 指针（FR-016）。

## Assumptions

- **A-01 委托原文与语言**：派发 brief §1.1 的用户委托原文及其语言为 canonical；`**Input**` 逐字承载（FR-001），195 字符 / UTF-8 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`；FR/SC 是可判定解读而非替代；六组 Commission Fidelity 台账见 Overview，无静默丢弃。
- **A-02 类别判定（execution）**：交付物包含机器执行/解析的规范载体（owner 文档的规范闭集 + 声明事实 + 只读引擎 + 更新后的守卫与夹具），验收由确定性引擎退出码/结果类别、声明事实三层启动校验、夹具与守卫判定，按 `flow-class-definitions.md` § 判据判为 `execution`；`**Flow Type**` 写 `-`。
- **A-03 固定身份与生命周期**：Feature ID `137`、slug `file-spacetime-coordinate`、spec 目录 `.specify/specs/137-file-spacetime-coordinate`、分支 `137-file-spacetime-coordinate`（base `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`）为派发固定身份；本阶段新建 Feature 137 行与详情（`Draft`），不占用/推导其他编号；135 是同一能力上一版（`Ready for Review`），137 取代其坐标协议定义但两载体与档案只读不改；`create-new-requirements.sh` 在活工作树中因既有分支 `137-*` 会把编号推到 138，故按 brief 固定身份在无分支沙箱视图（最大 specs 编号 136）运行脚本取得 137 后落到固定目录，读数见 `test-evidence/scaffold.txt`。
- **A-04 术语裁决**：首选双语术语 [[STR-007]]（中文核心「文件时空坐标」、英文「File Space-Time Coordinate」）；登记别名含用户原话「文件的时空坐标」、「时空坐标」、「coordinate」、「file spacetime coordinate」、「spacetime coordinate」、「file coordinate」与旧名 `Path-Time Positioning / 文件路径的时空定位`（仅历史来源，不作首选）；owner 声明/定义章与 glossary 词条双语对齐；避免晦涩复合词首选；glossary 既有词条原地更新而非新增冲突词条。
- **A-05 格式与切分裁决**：规范文本形态 `[[STR-004]]<filepath>[[STR-005]]<hash>`；前缀 `file://` 为固定字面、大小写敏感、无 RFC authority/host 语义；余下部分按**最后一个 `@`** 切分 `<filepath>` 与 `<hash>`（filepath 可含字面 `@`），两侧均非空；filepath 零转义字面承载（`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]`/`{`/`}` 原样）并保留路径安全校验（非绝对、无 `.`/`..`/空段/尾斜杠/反斜杠/NUL/控制字符，不做大小写折叠/Unicode 归一化）；hash token 不含 `:`/`#`/`{`/`}`/空白/控制字符且拒绝区间/相对表达式/reflog 等（文本末位切分后的 `{1}` 与结构化 `HEAD@{1}` 对称拒绝；filepath 侧 `{`/`}` 为字面字符）；`file:///abs@...` 判 `unsafe-path`；`file://host/path@...` 中 `host/path` 按仓库根相对路径处理（无 host 语义）。
- **A-06 零转义闭集裁决**：因 `#` 不再是坐标语法、`@` 按末位切分，采用**零转义闭集(no-escaping closed set)**：`<filepath>` 按字面原样承载，`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]`/`{`/`}` 均为字面字符，不存在百分号编码/解码层（`%25`/`%23` 按字面字符处理）；仅保留路径安全校验（绝对路径/前导 `/`、`.`/`..` 段、空段、尾斜杠、反斜杠、NUL/控制字符 → `unsafe-path`）；selector 形态（`#…` 出现在 `<hash>` 位置或坐标尾部、`[#<selector>]` 作为定位符组成部分）与旧格式（见 A-08）一律 [[STR-006]]（exit 1）。
- **A-07 anchor/selector/content_identity 移除裁决**：定位对象仅为提交树常规文件 blob；`anchor`/`selector`/`content_identity` 从语法、结构化模型、action 参数与错误分支移除（结构化输入携带这些键按未知键退出 2）；`anchor_kinds` 从事实移除；`anchor-unresolvable` 与 `content-mismatch` 从结果类别移除，结果类别封闭为 9 值；文件内部行/标题定位仍归既有 `path:line`/`path#Heading` pinning 等相邻机制；该裁决按 brief 的 simplify 方向固定，不再把内容标识保留为可选坐标校验。
- **A-08 旧格式拒绝裁决**：旧形态 `<40hex>:src/app.py`、带 `#line=3` 等 selector 的旧坐标以及任何缺 [[STR-004]] 前缀/含 `[#<selector>]` 的文本输入在 `parse`/`resolve`/`check` 一律判 [[STR-006]]（exit 1），不静默兼容/不自动转换；理由：135 刚于 2026-12-22 合入、尚无历史持久坐标需兼容，明确拒绝避免两套格式并存造成混淆。
- **A-09 时间与对象裁决**：可接受时间输入三类（`full-commit` 40/64 位小写 hex、`abbreviated-commit` ≥4 且非 40/64 位小写 hex、`mutable-ref` 其余含 HEAD/branch/tag 与大写/混合 hex）；`parse` 无仓库词法分类不归一化，`resolve`/`check` 归一化完整小写 commit ID；对象格式由仓库只读查询决定；完整 ID 长度不符/缩写歧义/非 commit/annotated tag 剥离后非 commit → `revision-unresolvable`；`format` 只接受完整小写 40/64 位 hex 与合法 filepath；区间/相对表达式/reflog 拒绝；不 fetch、不读工作树内容作来源。
- **A-10 工作区观察与只读确定性裁决**：`workspace_observation` 四值 `not-applicable`/`clean`/`dirty`/`absent` 按 FR-012 条件计算；仅可变 ref、解析提交等于 HEAD 且有工作树时计算；解析不读工作树/索引内容作来源；引擎零写盘（含 `sys.dont_write_bytecode=True`）、零网络、不 fetch、不改 Git 状态、只读 Git 查询用 argv 数组；输出不依赖 mtime/时间/随机/locale/timezone/env-order/cwd/文件系统遍历顺序，双跑逐字节一致；`-h`/`--help`/`--version` 零副作用，未声明选项 exit 2。
- **A-11 声明事实与 contract 裁决**：事实键保持 [[STR-008]]（不破坏 `contract.yaml` 122 行登记与既有 declaration_facts 消费者）；`contract.yaml` 恰 122 行不新增第二行；`statement` 键集精确为 6 键（`actions`/`time_input_categories`/`result_categories`[9 值]/`workspace_observations`/`canonical_form_tokens`/`exit_codes`），移除 `anchor_kinds`；`canonical_form_tokens` 精确为 2 键：`scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`（零转义闭集下无转义 token）；引擎执行三层启动校验（层 A1：`--action {parse,format,resolve,check}` 合法选项域协议固定、fact 加载前校验、允许硬编码；层 A2：经 `declaration_reader.py` 读取后的顶层/statement 键集、类型/结构与协议标量常量 `file://`/`@`、0/1/2 校验；层 B：四成员词表作为运行时发射/分类词汇来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表或集合/键集合相等断言；「无第二份硬编码值域副本」专指层 B）；缺失/损坏/结构键集失配 exit 2；CLI 旗标/输出 schema/错误文案/结构化字段名归 plan（Q-01）。
- **A-12 复用-first 与边界裁决**：仅原地更新既有 owner [[STR-001]]、事实 [[STR-002]]、引擎 [[STR-003]]、6 守卫、glossary、framework-map 3 行与实测含旧字面量的接线指针；不新增第二套协议/owner/fact/engine/存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/第三方依赖/命令/技能/强制门；既有 owner（pinning/pin-audit、evidence、journal、seal、skill-reference、docs pointer、`path:line`、feedback/wrap-up、SDD 阶段链/状态脊、observer/journal）语义与格式不变；137 取代 135 坐标协议定义仅在 owner/137 文档声明，135 档案与状态只读。
- **A-13 兼容与迁移裁决**：不对既有 spec/docs/features/history/memory/evidence/journal/dated 记录做全仓重写或回溯回填；既有活路径引用保持空间-only 不被冻结；既有时间冻结载体按记录级上下文继续有效；新义务只适用于新建或修改的内容；既有指针文法（`path#Heading`、`path:line`、`evidenceRefs`、journal `persistent:`/`runtime:`、`commit:<sha>`、`Source:` pointer、技能引用）保持原样、不重定义、不造第二套。
- **A-14 安全与路径裁决**：路径校验拒绝绝对路径、前导 `/`、`./`、`.`/`..` 段、空段、尾斜杠、反斜杠、NUL/控制字符；不做大小写折叠/Unicode 归一化/重命名跟随；只经 Git 树对象精确匹配；子进程 argv 数组无 shell 插值；仓库上下文必须显式 `--repo`、禁止引擎自身路径或 `.specify/` 祖先搜索自定位；嵌套 worktree 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作上下文；符号链接/子模块不当作常规文件。
- **A-15 守卫、变异与测试效率裁决**：6 守卫原地更新并覆盖 FR-017 全部检查面、每类正反 fixture、至少一次具名变异演练（放行旧格式或注入 selector 解析转红后复原）；既有断言更新而非删除/跳过/放宽；测试经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`，单节点/单文件 `--serial`、小集 `--workers 4`；requirements 阶段为文档型，E3 记 `not-run-docs-only`（stage_base=`2e4bfa60a04c8c64d2bbb38207c09878f55535fb`）且不运行测试套件/`--full`；后续 implement 全量仅按 136 两槽位约定（baseline 槽位在 implement 起点、名单落 `<spec-dir>/baseline-failed.txt`）。
- **A-16 文档、双身份与术语裁决**：owner 改动落框架源后由 `scripts/python/sync-mirrors.py` 生成 `.specify/shared/` 镜像（不手改）；fact/engine 同理同步镜像；framework-map 三行更新为新术语/形态；glossary 既有 proposed 词条原地更新（先 `detect-conflict`，`origin=auto`/`status=proposed`，unattended 不使用 `user`/`confirmed`），不建第二冲突词条；docs-sync 评估执行；新增规范正文遵守 Bilingual Expression、User-Facing Comprehension、Closed-Set Claims 与 client-neutral；未授权常驻 instructions 节不新增。
- **A-17 阶段边界裁决**：requirements 阶段只产 requirements、checklist、Feature 137 Draft 两载体、test-evidence 与 wrap-up 记录；不实现引擎/事实/守卫/模板，不改 plan-owned 文件，不改框架源或他线/既有 spec，不改 `**Input**`；不切分支/不建删 worktree/不 push/不提交或还原既有脏文件；wrap-up 按 unit-id `skill:create-requirements`、run-id `r20261223T031800Z-137a` 落 Run Determination/Exec Quant/Feedback/Close-out，缺源参数如实 `not_evaluated`。
- **A-18 注册表计数校正（fast-fail correction 披露）**：brief §5 写 `Total Features` 128→129，但 2026-12-23 对本 worktree base `2e4bfa60a` 实测 `.specify/features.md` 已有 **129** 数据行且 `**Total Features**: 129`（135/136 已合入 master），新增 137 行后 MUST 为 **130** 数据行与 `**Total Features**: 130`；按 `feature-integration.md`（表头与数据行同趟编辑、保持自洽）与 `tests/contract/test_registry_completeness.py::test_c3_features_header_count_matches_rows` 校正为 130，并在本节、test-evidence/measurements 与回传中披露；brief 的 128→129 视为陈旧前提，未发现其他异常。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 语义 owner 文档（[[STR-001]]）的术语/定义/形态/边界/采用分类原地更新与文档接线 | in-scope | 本特性 | 不适用（仓内文档交付） | — | 双语首选术语、`file://<filepath>@<hash>` 形态、只定位文件与移除 anchor/selector、相邻边界与 14 面采用分类均成文且无第二定义点（SC-001、SC-002、SC-005、SC-007） | FR-002, FR-003, FR-004, FR-005, FR-006, FR-015, FR-016 | EP-001, EP-006, EP-007 |
| RS-002 | 声明事实与只读确定性引擎原地更新（[[STR-002]]、[[STR-003]]） | in-scope | 本特性 | 不适用（仓内事实与只读引擎交付） | — | 9 类结果/退出码/旧格式与 selector 拒绝/只读确定性/时间与仓库状态/路径安全/声明事实三层启动校验逐项由守卫与夹具验证（SC-002、SC-003、SC-004、SC-005） | FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013 | EP-001, EP-003 |
| RS-003 | 6 个既有守卫模块原地更新与变异演练 | in-scope | 本特性 | 不适用（仓内测试交付） | — | 正反夹具、旧格式/selector 拒绝、变异转红复原、既有断言不削弱、测试经唯一入口运行（SC-002、SC-005、SC-006） | FR-017 | EP-005, EP-006 |
| RS-004 | CPython 与 pytest 运行器（守卫收集、执行与基线比较） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-23 只读实测）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 更新后的守卫经唯一入口运行（`--serial`/`--workers 4`），后续全量按 136 两槽位且失败名相对冻结基线零新增（SC-006） | FR-017 | EP-002, EP-005 |
| RS-005 | 声明层读取与契约登记（`shared/declarations/contract.yaml` 与读取入口） | signed-contract | 本仓既有声明层（只消费，零 schema 破坏） | `scripts/python/declaration_reader.py` 496 行、`shared/declarations/contract.yaml` 122 行在位（2026-12-23 实测） | `scripts/python/declaration_reader.py` | 事实键 [[STR-008]] 原地更新后登记仍为 122 行、读取通过、缺失/损坏/结构失配 exit 2、引擎三层启动校验（层 A1 CLI 用法/选项矩阵合法选项域允许硬编码并于 fact 加载前校验；层 A2 schema/键集/类型 + 协议标量常量；层 B 四成员运行时词表来自读取结果并作为唯一发射词汇，「无第二份硬编码值域副本」专指层 B）（SC-004、SC-005） | FR-013 | EP-003 |
| RS-006 | 镜像同步生成器（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 861 行在位，`--check` rc 0，`shared/` 152 文件逐字节一致（2026-12-23 实测） | `scripts/python/sync-mirrors.py` | 触达镜像 `--check` 零漂移且逐字节一致，不手改镜像（SC-005、SC-008） | FR-019 | EP-004 |
| RS-007 | Git CLI 只读对象查询与既有 git 消费面（rev-parse / cat-file / ls-tree / show） | signed-contract | 宿主机环境 Git（外部工具）；本仓既有只读消费面只读复用 | 宿主 Git 命令可用（2026-12-23 实测 `git rev-parse` / `git status` 等）；不联网、不 fetch | `scripts/python/doc-consistency-check.py` | 正确解析提交/常规文件 blob 与非 Git/浅克隆/脏工作区失败类别，零 Git 状态写入（SC-003、SC-004） | FR-011, FR-012 | EP-001 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（委托原文逐字文本义务）由 SC-009 承载，不消费运行时能力；FR-014（复用-first/零第二套与既有 owner 不变边界）是边界纪律，由 SC-005、SC-007 承载；FR-018（135/136 历史只读与状态不变）是治理约束，由 SC-007、SC-010 承载；FR-020（requirements 阶段制品/证据/生命周期）是文档与过程交付，由 SC-009、SC-010 承载；FR-021（范围闭合包含式声明）是完成谓词，由 SC-009 承载；FR-022（非目标与硬边界）是约束，由 SC-004、SC-005、SC-007 承载。任何后续把其中之一接到新运行时能力上的变更，MUST 同时补一行 RS 并补该行 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 宿主环境可用 Git CLI，可构建临时 git 夹具仓库做只读对象查询与失败情形成像 | § 现状锚点（2026-12-23 已执行 `git rev-parse`/`git status`/`git branch` 等只读命令） | verified | — |
| EP-002 | 可用 CPython（≥3.8）与 pytest 经唯一入口离线运行守卫，不需要第三方依赖 | § 现状锚点（`pyproject.toml` `requires-python = ">=3.8"`；`scripts/bash/run-tests.sh` 在位；`declaration_reader.py`/`path-time-positioning.py` 使用标准库） | verified | — |
| EP-003 | 声明层可在不新增 `contract.yaml` 行（保持 122 行）前提下原地更新既有 fact 键并读取 | § 现状锚点（`contract.yaml` 122 行、第 122 行为 `path-time-positioning`；`declaration_reader.py` 496 行；`test_declaration_facts.py` `POST_135_FACT_KEYS` 已含该键） | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/` 等触达对子并可 `--check`/`--write` | § 现状锚点（`sync-mirrors.py` 861 行；`--check` rc 0；`shared/` 152 文件与 `.specify/shared/` 逐字节一致） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集更新后的 6 守卫，且既有失败名可冻结为名字级基线 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-006 | 6 个既有守卫模块与相邻 owner/载体可读可更新且不削弱既有断言 | § 现状锚点（6 模块与相邻 owner 文件在位，2026-12-23 只读实测；`pin-audit.py` 等在位） | verified | — |
| EP-007 | 16 个既有接线源仅含 owner 指针/抽象概念、未写死旧规范字面量 | § 现状锚点（2026-12-23 只读检索未命中旧规范字面量；plan Fact Impact Sweep 仍须复测并列出改动/未改动集合） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的既有特性，重点为 135 上一版只读载体、136 效率纪律、120/132 Pinning、038 Evidence、096 Observer/journal、099 Seal、058 SDD 驱动状态脊、123 Commission Fidelity、124 Docs `Source:` pointer），并按 owner 的三源抽取集逐条处置；135 规格树与状态只读，不得回溯改写。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 双语术语与 `file://` 前缀易用性可判定：owner 声明/定义章首与 `.specify/glossary.md` 均逐字给出 [[STR-007]]（半角括号形态 `文件时空坐标(File Space-Time Coordinate)`） 并列出中文「文件时空坐标」、英文「File Space-Time Coordinate」与可检索别名（含 `file spacetime coordinate`、`spacetime coordinate`、用户原话「文件的时空坐标」、「时空坐标」、「file coordinate」、「coordinate」；旧名 `Path-Time Positioning` 仅作历史来源非首选）；规范正文使用该首选术语且无晦涩复合首选；所有规范坐标输出以 [[STR-004]] 开头、含 [[STR-005]] 分隔的 `<filepath>@<hash>` 且无 `#` selector；owner/glossary/framework-map 三者术语一致；结构守卫逐项断言且删除/弱化术语行的变异使具名守卫转红后恢复（承载：FR-002、FR-003、FR-004、FR-015；证据指针：owner/glossary/framework-map 检索输出与守卫/变异记录） **Path**: final
- **SC-002**: 文件级定位与 selector/anchor 移除可判定：owner 定义、声明事实 [[STR-002]] 与引擎 [[STR-003]] 中不存在 `anchor`/`selector`/`anchor_kinds`/`content_identity` 维度、`[#<selector>]` 语法或 `anchor-unresolvable`/`content-mismatch` 结果类别；任何 selector 形态输入（`#…` 后缀出现在 `<hash>` 位置/坐标尾部或 `[#<selector>]` 作为定位符组成部分，如 `file://src/app.py@<hash>#line=3`）以及旧 `<40hex>:<path>[#<anchor>]` 在 `parse`/`resolve`/`check` 一律判 [[STR-006]] 且 exit 1；`#` 在 `<filepath>` 中是字面字符（零转义），不构成 selector；定位对象限于提交树常规文件 blob（`100644`/`100755`），树/符号链接/gitlink 判 `not-a-file`、不存在判 `path-absent`；既有 `path#Heading`/pin-audit 与 `path:line` 行为不变且不携带时间组件；正反夹具与注入 selector 解析的变异演练转红后恢复（承载：FR-005、FR-006、FR-010、FR-016、FR-017；证据指针：引擎夹具矩阵、事实/owner 检索与变异演练记录） **Path**: final
- **SC-003**: 规范形态、last-`@` 消歧、零转义字面路径与往返/归一化可判定：规范文本形态由前缀 [[STR-004]]、`<filepath>`、分隔符 [[STR-005]] 与 `<hash>` 组成并可解析/格式化；含 `@` 的路径（如 `user@host/file.py`）按最后 `@` 切分且往返一致；`<filepath>` 零转义——`#`/`:`/`@`/`%`/空格/Unicode 原样字面承载往返，无百分号编码/解码（`%25`/`%23` 为字面字符），仅路径安全违规判 `unsafe-path`；`parse(format(x)) == x`（`x` 为完整小写 40/64 位 commit hash + 合法 filepath，无 anchor/selector/content_identity）与规范文本 `format(parse(s))` 成立；`format` 只接受完整小写 commit hash 与合法 filepath，拒绝缩写/可变 ref/大写或混合 hex/hash 含 `#` 或 `[`（含 selector 形态）判 [[STR-006]]，拒绝非法路径判 `unsafe-path`，畸形结构化输入 exit 2；缺失 [[STR-004]] 前缀的拒绝归文本定位符动作 `parse`/`resolve`/`check`，`format` 只收结构化 `{filepath, hash}`、无前缀分量（携带 `locator`/`prefix` 等未知键属畸形结构化输入 exit 2）；`resolve`/`check` 对 `@HEAD`/`@branch`/`@tag`/`@缩写` 输入归一化为完整小写 commit hash、解析提交树 blob 并返回 `blob` 对象 ID 与工作区观察四值，不读工作区冒充；夹具矩阵逐项通过（承载：FR-006、FR-007、FR-009、FR-011；证据指针：文法/零转义往返/归一化夹具输出与临时 git 仓探针） **Path**: final
- **SC-004**: 引擎动作、封闭结果/退出码、只读确定性与声明事实可判定：[[STR-003]] 框架源与镜像在位，动作封闭 4 值；结果类别恰 9 值（`resolved`、[[STR-006]]、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`）且每类有红/绿 fixture、发出标签不越界；退出码 0/1/2 语义与优先级 `2>1>0`、空输入集合 exit 2 且无 `resolved`、批量按输入序稳定带 0-based `index`、重复项独立、`summary` 一致、固定判定顺序且无部分成功；只读探针确认工作树/索引/refs/对象库零变化、无字节码/缓存/锁/临时文件、无网络，双跑输出逐字节一致；`-h`/`--help`/`--version` 零副作用、未声明选项 exit 2；声明事实 [[STR-002]] 保持键 [[STR-008]]、`shared/declarations/contract.yaml` 恰 122 行且无新增登记、`statement` 恰 6 键且移除 `anchor_kinds`、`canonical_form_tokens` 恰含 `scheme_prefix`（[[STR-004]]）与 `filepath_hash_separator`（[[STR-005]]）两键且无转义 token、`result_categories` 恰 9 值，引擎每次动作前执行三层启动校验（层 A1：CLI 用法/选项矩阵 `--action {parse,format,resolve,check}` 合法选项域为协议接口固定常量，fact 加载前允许且必须以硬编码合法选项域校验并输出 `invalid choice for --action: <value>`，`_validate_matrix` 选项域元组不属第二份成员词表；层 A2：经 `declaration_reader.py` 读取该事实后的 schema/键集/类型与协议标量常量 `file://`/`@`、0/1/2 校验允许且必须；层 B：四成员词表作为运行时发射/分类词汇仅来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表或集合/键集合相等断言，「无第二份硬编码值域副本」专指层 B）、事实缺失/损坏/结构键集失配 exit 2（承载：FR-009、FR-010、FR-012、FR-013；证据指针：引擎夹具/只读探针/双跑/事实篡改夹具与契约行统计输出） **Path**: final
- **SC-005**: 复用演进、旧格式拒绝与零第二套可判定：恰有同一路径的一个 owner（[[STR-001]]）、一个事实（[[STR-002]]，键 [[STR-008]]）、一个引擎（[[STR-003]]）、6 个更新守卫与既有面原地更新；结构检索与变更集归类确认无第二套协议/owner/fact/引擎/存储/注册表/服务/调度器/队列/缓存/持久索引/第三方依赖/命令/技能；旧格式 `<40hex>:src/app.py`、selector 形态（如 `file://src/app.py@<hash>#line=3`、`[#<selector>]` 作为定位符组成部分）的输入在 `parse`/`resolve`/`check` 一律判 [[STR-006]] exit 1、无静默兼容/自动转换，裁决理由写入 owner/requirements（`#` 在 `<filepath>` 中为零转义字面字符，不按 selector 拒绝）；owner 声明 137 取代 135 坐标协议定义；既有 owner（pinning/pin-audit、evidence、journal、seal、skill-reference、docs pointer、`path:line`）语义与格式不变；旧格式与 selector 正反守卫、变异演练（放行旧格式/注入 selector 转红后复原）通过（承载：FR-008、FR-014、FR-016、FR-017；证据指针：变更集/结构化检索、旧格式/selector 夹具与变异记录、既有 owner 守卫输出） **Path**: final
- **SC-006**: 守卫更新、变异与测试效率可判定：6 个既有守卫模块原地更新并覆盖 FR-017 全部检查面，正反 fixture 齐备；至少一次具名变异演练使守卫转红并复原；既有断言不删除/不跳过/不放宽；测试经 `scripts/bash/run-tests.sh`（`--serial` / `--workers 4`）运行、结果绿；requirements 阶段为文档型记 E3 `not-run-docs-only` 且不运行 `--full`；后续阶段的定向/全量约定遵守 136 两槽位（baseline 槽位在 implement 起点、名单落 `<spec-dir>/baseline-failed.txt`）（承载：FR-017；证据指针：唯一入口守卫输出、变异记录与 requirements.jsonl） **Path**: supporting
- **SC-007**: 历史只读与兼容边界可判定：`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 相对 base 无内容变更；`.specify/features/135-path-time-positioning.md`、`.specify/features/136-sdd-loop-efficiency.md` 与 `.specify/features.md` 中 135/136 行 Status 保持 `Ready for Review`；无回溯重写/回填；既有载体字段/文法（`verification.md` `baseline_commit`、`REVIEW_BASE`/`REVIEW_HEAD`、`stage_base_commit`/`spine_stage_base_commit`、`pinned_commit`、journal `persistent:`/`runtime:`、`findings.json`/`evidenceRefs`、`path#Heading`、`path:line`、技能引用、`Source:` pointer、`base..head`）保持原义；owner 的相邻边界表与 14 面采用分类表已更新为定位文件而非文件内容且活/冻结判据不变，既有指针文法不被重定义（承载：FR-014、FR-016、FR-018；证据指针：base 差异/哈希、features 行读取、既有载体与 pin-audit 夹具输出） **Path**: supporting
- **SC-008**: 术语、文档、镜像与词汇表一致可判定：[[STR-001]] 框架源与 `.specify/shared/` 镜像逐字节一致、`sync-mirrors.py --check` 零漂移且未手改；`framework-map.md` 三行更新为 [[STR-007]]（半角括号形态）与 `file://<filepath>@<hash>` 描述且路径可解析；`.specify/glossary.md` 既有 proposed 词条原地更新为 [[STR-007]]、别名正确、指向 [[STR-001]]、无第二冲突词条；docs-sync 评估已执行；新增规范正文遵守 Bilingual Expression/User-Facing Comprehension/Closed-Set Claims；文本 client-neutral；`doc-consistency-check --faces reader` pass；未新增未授权常驻 instructions 节；`path#Heading` pin-audit 与既有 owner 文案不变（承载：FR-003、FR-015、FR-019；证据指针：`cmp`/`--check` 输出、framework-map/glossary 检索、doc-consistency 输出与 docs-sync 记录） **Path**: supporting
- **SC-009**: 委托保真与范围闭合可判定：① `**Input**` 唯一比较窗口 payload 与 canonical 逐字节相等——195 字符 / UTF-8 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`（复算见 `test-evidence/verbatim-check.txt`），保留原语言/标点/13 连续空格/换行/3 前导空格；② 范围闭合按封闭清单声明五要件：基线参照物 = feature base 提交 `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`；比较单元 = 仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`）逐路径归类；允许差异集来源 = plan Expected Artifact Set 具名成员（以 `test-evidence/eas-snapshot-<sha>.txt` 固定，含 `list_sha256`）∪ 规格子树证据类（`.specify/specs/137-file-spacetime-coordinate/` 下 `requirements.md`、`checklists/`、`test-evidence/`、`notes/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt`、`baseline-failed.txt`、`final-failed*.txt`）∪ 生命周期目标类（`.specify/features.md` 137 行与 Total Features 计数、`.specify/features/137-file-spacetime-coordinate.md`）∪ 阶段 wrap-up 记录类（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/records/`、`.specify/retention/closeout/` 下本线新建文件）∪ plan 声明既有文件原地更新类（owner、fact、engine、glossary、framework-map、6 守卫、实测含旧字面量的接线指针）；允许集之外变更路径数 MUST 为 0；允许集内结构不变量：无第二套机制/引擎/命令/技能、镜像未手改、无 push（分支 `137-file-spacetime-coordinate` 无 upstream 且无远端同名分支）、既有脏文件未提交/未还原（对照 `test-evidence/dirty-file-baseline.txt`）；③ 推翻/失败条件：窗口提取失败、长度/哈希/逐字节比对失败、出现允许集外路径或结构化扫描命中禁止项；④ 复算命令：按上列集合逐路径归类（违规 0）并对照 EAS 快照、dirty-file 基线、verbatim-check 复算（承载：FR-001、FR-020、FR-021；证据指针：上述证据文件与变更集归类/结构化扫描输出） **Path**: supporting
- **SC-010**: 生命周期载体与注册一致性可判定：`.specify/features.md` 含 137 行且 `Status: Draft`、`Feature Details` 指向 `.specify/features/137-file-spacetime-coordinate.md`、`Spec Path` 指向 `.specify/specs/137-file-spacetime-coordinate/requirements.md`；该详情存在且 `**Status**: Draft`；`**Total Features**` 表头值与数据行数相等（base 实测 129 行/129，加 137 行后 130；brief 的 128→129 陈旧前提已在 A-18 与证据中披露校正）；135/136 行与详情状态未变；`requirements.md` 的 `Related Feature` 为 `Feature ID: 137`、`Feature Name: File Space-Time Coordinate（文件时空坐标）`，`**Status**: Draft` 为作者标注，`**Flow Class**: execution`、`**Flow Type**: -`；本阶段未创建/修改任何 plan-owned 文件（承载：FR-018、FR-020；证据指针：features.md/detail/requirements 字段读取与 `test_registry_completeness.py::test_c3_features_header_count_matches_rows` 输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: owner 声明/定义章、glossary 词条、framework-map 三行检索输出；守卫/变异红线与复原记录。
- **SC-002 Source**: 引擎 selector/旧锚点拒绝对照夹具；owner/fact/engine 结构检索；`path#Heading` pin-audit 与 `path:line` 夹具输出；变异记录。
- **SC-003 Source**: 文法/零转义往返/归一化夹具矩阵输出；含 `@` 路径与字面 `#`/`%`/`:`/空格/Unicode 路径样例（`%25`/`%23` 字面不解码）；`format` 拒绝与结构化输入错误退出码读数；临时 git 仓 resolve/check 输出。
- **SC-004 Source**: 9 类结果与退出码夹具输出；只读探针与双跑逐字节比较；`-h`/`--help`/`--version`/未声明选项探针；声明事实/contract 行数与篡改夹具输出。
- **SC-005 Source**: 变更集路径归类与结构化检索；旧格式/selector 正反夹具与变异记录；既有 owner 守卫输出；feature-ref/overlap 裁决。
- **SC-006 Source**: 唯一入口 `scripts/bash/run-tests.sh`（`--serial`/`--workers 4`）测试输出；变异记录；requirements.jsonl E3 行。
- **SC-007 Source**: 对照 base 的 `git diff`/哈希；features.md 135/136 行读取；既有载体格式与 pin-audit 夹具输出。
- **SC-008 Source**: 框架源/镜像 `cmp` 与 `sync-mirrors.py --check` 输出；framework-map/glossary 检索；doc-consistency reader 输出；docs-sync 评估记录。
- **SC-009 Source**: `test-evidence/verbatim-check.txt`（195 字符 / 423 字节 / SHA-256 `08479d9b…0898`）、EAS 快照、dirty-file 基线、变更集归类与结构化扫描输出。
- **SC-010 Source**: features.md/detail/requirements 字段解析输出；`test_registry_completeness.py::test_c3_features_header_count_matches_rows` 输出；本阶段测试预算 E3 `not-run-docs-only`。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `shared/definitions/path-time-positioning-definitions.md` | FR-002, SC-005, SC-008 |
| `STR-002` | `shared/declarations/facts/path-time-positioning.yaml` | FR-013, SC-002, SC-004 |
| `STR-003` | `scripts/python/path-time-positioning.py` | FR-009, SC-002, SC-004 |
| `STR-004` | `file://` | FR-004, FR-006, SC-003 |
| `STR-005` | `@` | FR-006, FR-013, SC-003 |
| `STR-006` | `invalid-locator` | FR-005, FR-008, FR-010, SC-002 |
| `STR-007` | `文件时空坐标(File Space-Time Coordinate)` | FR-003, SC-001, SC-008 |
| `STR-008` | `path-time-positioning` | FR-013, SC-004, SC-005 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析；封闭结果类别、时间输入类别、工作区观察与退出码的机器值域以声明事实 [[STR-002]] 为唯一 owner（语义 owner 为 [[STR-001]]），不另建字面量表。

## Open Questions

- **Q-01** 引擎的 CLI 旗标集合、文本/JSON 输出 schema 与错误消息文案，以及结构化输入字段名如何落定？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段按复用-first、既有脚本接口契约与声明层 schema 裁定；本规格已固定语义边界（四动作、last-`@` 切分、零转义字面路径、9 类结果、退出码 `2>1>0`、事实键 [[STR-008]] 与 `contract.yaml` 122 行、`statement` 精确 6 键与 `canonical_form_tokens` 的 `scheme_prefix`/`filepath_hash_separator` 两键），仅余 CLI 旗标/输出 schema/文案/结构化字段名归 plan；非阻塞。
- **Q-02** 需接线的既有框架面精确最小集合与哪些接线指针实际含旧格式字面量如何落定？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段以实测 Fact Impact Sweep 确定；本规格与现状锚点已给出 16 个既有接线源与读初测（未命中旧规范字面量），并固定「含旧字面量/锚点措辞者改，仅指针/抽象概念者不改且列出实测两类集合」的判据（FR-015）；非阻塞。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（文件拆分、CLI 形态、事实键名、精确正则、契约文件）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：框架维护者/代理（编写/解析/审计文件时空坐标，FR-001、FR-002、FR-003）；只读确定性引擎 [[STR-003]]（`parse`/`format`/`resolve`/`check`，FR-007…FR-012）；声明事实读取入口（FR-013）；守卫与测试 runner（FR-017）；既有相邻 owner/载体（pinning/evidence/journal/seal/状态脊/docs/feature 注册，FR-014、FR-016）。
- **组件与边界**：概念 owner 文档 [[STR-001]]（双语术语、定义、`file://<filepath>@<hash>` 形态与零转义、只定位文件、相邻边界、14 面采用分类、兼容与非目标，FR-002…FR-006、FR-015、FR-016）；声明事实 [[STR-002]]（9 结果/四动作/三时间类别/四工作区观察/三退出码/最小 2 键 canonical tokens，FR-013）；只读引擎 [[STR-003]]（四动作与只读确定性，FR-007…FR-012）；文档/术语/镜像投影（[[STR-001]] 镜像、glossary、framework-map、接线指针，FR-003、FR-015、FR-019）；6 守卫与变异演练（FR-017）。读边界：requirements 阶段只读既有 owner/代码/守卫；写边界（后续阶段）为既有唯一交付面原地更新 + 137 制品/证据 + 生命周期载体，135/136 规格树与状态在写边界之外（FR-014、FR-018）。
- **需求级数据流**：作者/调用方构造 `file://<filepath>@<hash>` 或结构化值（FR-006、FR-007）→ `parse` 纯词法解析并按最后 `@` 切分、零转义原样取 filepath、校验路径安全并拒绝 selector 形态（FR-006…FR-008）→ 若需确认则 `resolve`/`check` 以显式 `--repo` 只读查询提交树/blob、归一化完整 commit hash 并输出封闭结果与工作区观察（FR-009…FR-012）→ 声明事实在每次动作前断言值域一致（FR-013）→ 载体持久化既有格式不变（FR-016）→ 读者/守卫按确定性规则复算（FR-017）。
- **约束（Constraints）**：不新增第二套机制/存储/命令/技能/依赖（FR-014、FR-022）；不联网、不 fetch、不改 Git 状态、不 push（FR-011、FR-012、FR-022）；不回溯重写历史（FR-018）；不可判定如实失败（FR-010、FR-011）；单一 owner 与机器值域单一声明（FR-002、FR-013）；镜像由生成器投影、不手改（FR-019）；旧格式/selector 明确拒绝（FR-008）。

## Clarifications

<!-- 
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->

### Session 2026-12-23

- Q: 规范形态 `file://<filepath>@<hash>` 中 `<filepath>` 自身可能含 `@`（如 `user@host/file.py`），路径与 hash 如何消歧？ → A: 在余下字符串中按**最后一个 `@`（从右往左）** 切分：左侧为 `<filepath>`、右侧为 `<hash>`，任一侧为空判 `invalid-locator`（exit 1）；`file://user@host/a.py@<hash>` 解析为 filepath `user@host/a.py`；对规范结构化值 `x={filepath, hash}` 与规范文本 `s` 分别满足 `parse(format(x)) == x` 与 `format(parse(s))` 规范往返（FR-006、FR-007、SC-003）。
- Q: `#` 不再是坐标语法后，filepath 中的 `#`/`:`/`@`/空格/Unicode 与 `%` 是否还需要百分号转义？ → A: 采用**零转义闭集(no-escaping closed set)**：`<filepath>` 按字面原样承载，`#`、`:`、`@`、空格、Unicode、`%`、`[`、`]`、`{`、`}` 均为普通字面字符，不存在编码/解码层（`%25`/`%23` 亦按字面三字符处理、不单次/二次解码）；仅保留路径安全校验拒绝绝对路径/前导 `/`、`.`/`..` 段、空段、尾斜杠、反斜杠、NUL/控制字符（`unsafe-path`，exit 1）；`format` 原样输出 filepath、不做任何转义或归一化（FR-006、FR-007、SC-003）。
- Q: 移除锚点与内容标识后，`result_categories` 闭集是否精简？ → A: 从 135 的 11 值**移除** `anchor-unresolvable` 与 `content-mismatch`，最终封闭为 9 值：`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`；声明事实 `statement.result_categories` 同步为同一 9 值闭集；退出码三值（0/1/2）与优先级 `2 > 1 > 0` 不变（FR-010、FR-013、SC-004）。
- Q: `content_identity` 应保留为辅助校验选项还是从坐标模型与引擎移除？ → A: **从坐标模型、文本语法、结构化输入、action 参数、事实与引擎彻底移除**；定位文件本身不需要内容级校验，`content-mismatch` 类别随之移除；结构化输入携带 `content_identity`（或 `anchor`/`selector`）属未知键，按畸形结构化输入退出 2（FR-005、FR-007、FR-009、FR-013、FR-022）。
- Q: 135 旧格式 `<40hex>:<path>` 与带 `#…` selector 的输入如何处理？ → A: **一律明确拒绝、不静默兼容**：旧形态与 selector 形态在 `parse`/`resolve`/`check` 均判 `invalid-locator`（exit 1），无兼容分支/自动转换/降级；selector 形态指坐标尾部或 `<hash>` 位置出现的 `#…` 后缀（hash token 拒绝 `#` 与 `[`，故 `[#<selector>]` 亦被拒）以及任何旧格式；`#` 出现在 `<filepath>` 中是字面文件名字符、不是 selector；理由：135 于 2026-12-22 刚合入、无历史持久坐标需兼容，明确拒绝避免双格式混淆；FR 固定此规则并要求正反守卫与至少一项变异演练（FR-005、FR-008、FR-017、SC-002、SC-005）。
- Q: 双语术语的唯一首选形与可检索别名如何钉死？ → A: 中文首选「文件时空坐标」、英文首选 **File Space-Time Coordinate**，定义处逐字并列 `文件时空坐标(File Space-Time Coordinate)`（STR-007）；可检索别名登记 `file spacetime coordinate`、`spacetime coordinate`、`时空坐标`、`file coordinate`、`coordinate`、用户原话「文件的时空坐标」；旧名 `Path-Time Positioning（文件路径的时空定位）` 仅作框架特性历史名/来源，不作首选；晦涩复合词降为非首选别名；owner 定义章首与 glossary 双语并列（FR-003、FR-015、SC-001、SC-008）。
- Q: 声明事实 `statement` 与 `canonical_form_tokens` 的精确键集是什么？ → A: `fact` 键名保持 `path-time-positioning`（不破坏 `contract.yaml` 122 行登记与既有消费者）；`statement` 恰含 6 键：`actions`（4 值）、`time_input_categories`（3 值）、`result_categories`（9 值）、`workspace_observations`（4 值）、`canonical_form_tokens`、`exit_codes`（`ok: 0` / `locator-failure: 1` / `input-error: 2`），移除 `anchor_kinds`；`canonical_form_tokens` 恰含 2 键：`scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`（零转义闭集下无转义 token）；引擎执行三层启动校验（层 A1：CLI 用法/选项矩阵 `--action {parse,format,resolve,check}` 合法选项域 fact 加载前校验、允许硬编码协议固定选项域；层 A2：经 `declaration_reader.py` 读取该事实后的 schema/键集/类型与协议标量常量 `file://`/`@`、0/1/2 校验；层 B：四成员词表作为运行时发射/分类词汇仅来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表或集合/键集合相等断言；「无第二份硬编码值域副本」专指层 B），结构/键集失配、损坏或缺失退出 2（FR-013、SC-004）。
- Q: 时间输入与归一化语义如何钉死？ → A: `parse` 纯词法分类三类（`full-commit` 40/64 位小写 hex、`abbreviated-commit` 长度 ≥4 且不为 40/64 的小写 hex、`mutable-ref` 其余含 `HEAD`/branch/轻量或 annotated tag 与大写/混合 hex）且不归一化；`resolve`/`check` 接受 `@HEAD`/`@branch`/`@tag`/`@缩写` 并经只读 Git 对象库归一化为完整小写 commit hash，解析提交树中的 blob（不读工作区内容冒充）并返回 `blob` 对象 ID 与工作区观察四值（`not-applicable`/`clean`/`dirty`/`absent`）；`format` 只接受完整小写 commit hash（恰 40/64 位 `[0-9a-f]`，不访问仓库）+ 合法 filepath；大写/混合 hex 按 `mutable-ref` 候选；其余时间语义与 135 一致（FR-007、FR-009、FR-011、FR-012、SC-003）。
- Q: glossary 既有词条如何处置？ → A: 原地更新 `.specify/glossary.md` 既有 `Path-Time Positioning（文件路径的时空定位）` `proposed` 词条为规范主术语「文件时空坐标(File Space-Time Coordinate)」，补登记中英别名并保持指向唯一 owner `shared/definitions/path-time-positioning-definitions.md`；**不新建第二条冲突词条**；遵循 `.specify/shared/workflow/glossary.md`（先 `detect-conflict`，unattended 下 `origin=auto` / `status=proposed`，不使用 `user`/`confirmed`）（FR-003、FR-015、SC-008）。
- Q: 本特性的生命周期载体与演进范围边界如何确认？ → A: Feature 137 两载体（`.specify/features.md` 137 行 + `.specify/features/137-file-spacetime-coordinate.md`）保持 `Draft`，`Total Features` 为 130（base 129 行 + 137）；Feature 135/136 两载体状态保持 `Ready for Review` 不动；137 原地演进 135 的唯一 owner/fact/engine + 6 守卫 + glossary + framework-map + 实测含旧格式字面量的接线指针，**不并置第二套**协议/owner/fact/引擎/存储，不新增命令/技能/引擎/存储（FR-002、FR-014、FR-015、FR-018、SC-005、SC-007、SC-010）。