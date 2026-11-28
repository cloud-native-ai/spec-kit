# Requirements Specification: Surface Interface Classification — 人读自然语言接口与机读程序化接口

**Requirement Branch**: `113-surface-interface-classification`  
**Created**: 2026-11-28  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "架构级原则：命令与技能是面向人类的自然语言接口（human-facing / external），不是程序式 CLI 用法说明；机器内部调用的接口（machine-facing / internal）以确定性程序化契约（参数、退出码、schema）提供。要求：(1) 将「人类可读的自然语言接口」原则固化到项目治理（宪法/指令/定义层）；(2) 为每个 /speckit.* 命令与技能建立显式分类并集中登记、可机器校验；(3) 改造全部现有命令与技能：external 面在无参数或模糊输入时 MUST 给出对人类有意义的自然语言回应（例如 /speckit.humanize 无参数时汇总当前上下文并按 humanize 报告形态呈现），不得以 usage/flag 矩阵作为默认人读输出；internal 面 MUST 以程序化契约为唯一入口并保持确定性语义；(4) 自然语言外表不得牺牲可判定性；(5) 改造按批次落地，保留既有机器语义与零回归证据；盘点数量以运行时探测为准。"

## Related Feature *(mandatory)*

**Feature ID**: 113  
**Feature Name**: Surface Interface Classification（表面接口分类）

## Overview

框架的表面分两类：**人读面**（human-facing / external）与**机读面**（machine-facing / internal）。人读面由人类以自然语言访问，默认输出必须是人类可读的回应（摘要、引导或一个具体的下一步问题），而不是程序式 usage/flag 矩阵；机读面由命令、技能与脚本内部调用，以确定性程序化契约（调用形式、退出码、输出 schema）为唯一入口。

现状证据：31+ 个命令与 60+ 个技能混用两种表面；`/speckit.humanize` 无参数时返回 usage 块（本次请求的触发场景），说明人读面的默认行为尚未被原则约束。本特性要把该原则固化到治理层，给每个表面建立显式分类与机器校验，并按批次改造全部现有表面——不改变既有机器契约，不引入第二套派发或网络面。

动态口径：命令与技能的数量、分类覆盖率一律在运行时探测（`templates/commands/*.md`、`skills/**/SKILL.md` 与既有 `classification` 标记），本规格不写死时点数字。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 分类词汇封闭且复用既有标记**：`external`（人读面）/ `internal`（机读面）为封闭二值；技能侧复用 `SKILL.md` 既有的 `classification` 标记，其所有者是 `shared/definitions/script-interface-definitions.md`（不得另立第二份分类数据文件）。命令侧新增同一轴。
- **A-02 按表面分类，不按配对**：一个命令与它委派的技能是两个表面，允许一外一内（例如人读命令调用机读技能）；这是正常形态，不是分类冲突。
- **A-03 反模式的定义**：人读面的默认人读输出是程序式 usage/flag 矩阵（要求用户先掌握程序语法才能得到任何价值）。程序语法仍然保留给机读调用与高级用户，但不再是人读面的默认回应。
- **A-04 humanize 无参即范例**：本特性的首个实例是 `/speckit.humanize` 无参数时汇总**当前会话**并以 humanize 报告形态呈现；只依据可观察事实，不编造；空会话如实说没有可汇总内容。
- **A-05 治理归属单一**：原则有一个所有者文档（`shared/definitions/` 下的新定义页，名称由 plan 决定）；宪法与 `.specify/instructions.md` 只放指针，不复述规则。修改宪法属治理动作，由 `/speckit.constitution` 流程落地。
- **A-06 无人值守不是失败**：人读面在无人值守运行中没有可对话的用户，必须如实说明缺少什么并停下，不得阻塞等待、不得代答。
- **A-07 改造批次按表面族切分**：命令族、技能族（internal / external 分列）、模板与文档族；每批自带盘点、改动清单与零回归证据。
- **A-08 零网络、零新派发**：接口形态改造不改变既有派发载体与网络边界；不新增外部传输、不新增第二套派发机制。
- **A-09 修复轮裁定（analyze HIGH：SC-002 的抽样腿无协议）：SC-002 判定纯机器化**：活体抽样协议（对全部 external 表面做无参调用并人工判定）在无人值守管线中不可确定性执行，也不可复现；SC-002 改为「声明守卫（检查器运行时清单派生）+ humanize 夹具断言」两腿，均为机器断言。声明块即模板驱动表面的可执行规范，守卫因此是可判定的执行面，而非对运行时输出的近似替代。裁定原委与逐条处置见 `test-evidence/repair-1-20261128.md`。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 原则固化：人读面自然语言、机读面程序化 (Priority: P1)

维护者阅读项目治理时，能在一个所有者文档中读到这条原则的完整定义，并在宪法与指令里看到指向它的指针；新增命令或技能时，模板要求作者声明分类，违反会被检查器拦下。

**Why this priority**: 没有冻结的原则，后续每一次改造都会重新争论口径；这是其余四个故事的前提。

**Independent Test**: 只读治理文档与模板即可验证：原则只有一个所有者，宪法/指令无复述；模板含分类字段；启动检查器对缺分类的新表面报错。

**Acceptance Scenarios**:

1. **Given** 治理树已更新，**When** 查找 `human-facing`/`machine-facing` 的定义，**Then** 恰好一个所有者文档给出完整定义，宪法与指令只含路径指针。
2. **Given** 一个新建命令或技能模板，**When** 作者未声明分类，**Then** 检查器以具名失败列出该表面，而不是默认通过。

---

### User Story 2 - 全量分类：每个命令与技能都有且仅有一个分类 (Priority: P1)

维护者运行一次检查，得到全部命令与技能的运行时清单及各自分类；未分类、重复分类或与目录约定冲突的表面被逐条点名。

**Why this priority**: 分类是改造的最小单元；清单不完备，后续批次就不可信。

**Independent Test**: 在任意时刻运行检查器，输出（表面、类型、分类、来源）清单与缺口列表；对一个故意未分类的夹具表面，检查器必须失败并点名。

**Acceptance Scenarios**:

1. **Given** 当前仓库，**When** 运行分类检查，**Then** 清单覆盖运行时枚举到的全部命令与技能，缺口为空。
2. **Given** 一个 `classification` 标记与目录约定不一致的表面，**When** 运行检查，**Then** 冲突被点名，且不静默择一。

---

### User Story 3 - 人读面无参可用：默认给出人类有意义的回应 (Priority: P1)

人类不带参数或只给模糊输入地调用一个人读面时，得到一段自然的、可行动的中文/英文回应——会话摘要、现状说明或一个具体的下一步问题——而不是 usage/flag 矩阵。`/speckit.humanize` 无参数时汇总当前会话并按五节报告呈现，是首个范例。

**Why this priority**: 这是用户直接可感的体验缺陷，也是本特性的触发点。

**Independent Test**: 对 humanize 无参调用跑一次夹具会话：输出含五节与事实锚点；空会话输出明确的“无可汇总内容”；一次无人值守调用不阻塞。

**Acceptance Scenarios**:

1. **Given** 一个已有若干轮工作记录的会话，**When** 无参数调用 humanize，**Then** 返回当前会话的五节摘要，所有事实可在会话中找到出处。
2. **Given** 一个全新会话，**When** 无参数调用 humanize，**Then** 如实说明没有可汇总内容，不编造。
3. **Given** 人读面收到完全无法理解的自然语言请求，**When** 它不能确定意图，**Then** 提出一个具体的澄清问题或给出可选下一步，而不是打印参数表。

---

### User Story 4 - 机读面契约化：程序入口明确、不冒充人读面 (Priority: P2)

命令/技能/脚本内部调用一个机读面时，得到确定的程序化契约（调用形式、退出码、输出 schema）；人类从聊天入口误触机读面时，它 fail-closed 并指向对应的人读入口。

**Why this priority**: 机读面若以自然语言回应，内部编排就无法判定结果；必须与体验改造同时收口。

**Independent Test**: 读取机读面的契约文档并运行一次误触夹具：人类调用返回 fail-closed 指路；程序调用返回 schema 合规输出。

**Acceptance Scenarios**:

1. **Given** 一个 internal 技能，**When** 以人类方式从聊天入口调用，**Then** 返回 fail-closed 与指向人读入口的明确指引，不执行半程动作。
2. **Given** 同一 internal 技能，**When** 由命令或脚本按契约调用，**Then** 返回既有程序化结果，退出码与 schema 不变。

---

### User Story 5 - 分批改造全部现有表面且零回归 (Priority: P2)

维护者按表面族分批改造现有命令与技能：每批先给运行时盘点，再给改动清单，最后给零回归证据（既有机器契约差异为零，或已记录并获批的替代）。全部完成后没有未分类表面，人读面无 usage 默认输出。

**Why this priority**: 一次性大改不可审；批次化让每批可独立验收与回滚。

**Independent Test**: 逐批运行契约测试与分类检查；对照改前基线，退出码、flag 集合与 schema 的差异为零（除已记录的替代）。

**Acceptance Scenarios**:

1. **Given** 一个改造批次，**When** 批次完成，**Then** 附有运行时盘点、改动清单与契约差异证据。
2. **Given** 全部批次完成，**When** 再次运行分类检查与 SC-002 的两腿机器判定（声明守卫 + humanize 夹具），**Then** 无未分类表面，且人读面的无参/模糊默认输出中不出现裸 usage 矩阵。

---

### Edge Cases

- **空会话**：无参数的人读摘要没有任何可汇总事实 → 明确说明，不编造、不输出空模板。
- **无人值守**：人读面在没有用户可对话的运行中收到缺参调用 → 如实说明缺什么并停下，不阻塞、不代答。
- **一外一内的配对**：人读命令委派机读技能 → 两者分类不同是正常形态；机读技能不得被注册为人读入口。
- **分类与目录约定冲突**：`classification` 标记与 `skills/external/` 目录约定不一致 → 检查器点名冲突，不静默择一。
- **迁移期遗留表面**：尚未分类的旧命令/技能 → 显式列为 `unclassified` 且阻止完成判据通过，不默认归入任一侧。
- **人类误触机读面**：按名从聊天入口调用 internal 表面 → fail-closed 指路，不执行半程。
- **既有机器契约依赖**：某表面同时被程序与人类使用 → 分类决定受支持的默认体验，另一条路径保留为程序化契约并文档化；不得为了人读体验改变程序语义。
- **分类语义迁移**：`classification` 由来源/分发读法改为面向读法后，旧消费者不得静默沿用旧语义 → 迁移须显式记录并附零回归证据；脚本豁免集合的任何有意变化须逐条登记。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 项目 MUST 定义一条单一原则：以人类为入口的表面是自然语言接口，以机器为入口的表面是程序化契约；该原则（[[STR-003]] / [[STR-004]]）MUST 有一个所有者文档，宪法与 `.specify/instructions.md` 只含路径指针，MUST NOT 复述规则。
- **FR-002**: 分类词汇 MUST 是封闭二值 [[STR-001]]（人读面）/ [[STR-002]]（机读面）；技能侧 MUST 复用既有 `SKILL.md` `classification` 标记（所有者 `shared/definitions/script-interface-definitions.md`），MUST NOT 另立第二份分类数据文件。该标记 MUST 只有「面向」一种含义（[[STR-003]] / [[STR-004]] 是同一取值在散文层的写法，等价关系由所有者页声明一次）；既有把该标记读作来源/分发语义的消费者——`scripts/python/script-interface-check.py` 依 `shared/definitions/script-interface-definitions.md` §1.5 的第三方判定——MUST 迁移为独立来源信号判定，MUST NOT 从面向分类推断来源；该迁移按 FR-012 记录为有意替代并附零回归证据。
- **FR-003**: 每一个命令与每一个技能 MUST 携带恰好一个 [[STR-001]] 或 [[STR-002]] 分类；系统 MUST 提供单一、可派生的表面清单视图（表面、类型、分类、来源），MUST NOT 维护第二张手写清单。清单的枚举根 MUST 是每个安装中唯一一棵权威表面树（本仓为 `templates/commands/` 与 `skills/` 的规范源）；安装镜像与各工具派生副本 MUST 继承分类，MUST NOT 被单独分类或重复计数。
- **FR-004**: 一个确定性检查器 MUST 在运行时枚举全部命令与技能，并在任一表面缺失分类、重复分类或分类与目录/约定冲突时失败，逐条点名违规表面。
- **FR-005**: 人读面在**无参数**或**无法理解的自然语言输入**时 MUST 以人类可读的自然语言回应（摘要、现状说明或具体的澄清问题），MUST NOT 以程序式 usage/flag 矩阵作为默认人读（[[STR-003]]）输出。
- **FR-006**: 人读面的回应 MUST 只依据它可观察的事实（当前会话、项目状态、工件）；无可报告内容时 MUST 如实说明，MUST NOT 编造事实或输出空模板冒充成功。
- **FR-007**: 人读面的决策规则（何时给出摘要、何时提问、何时拒绝）MUST 由明确规则或程序支撑，保持可判定与可复现；自然语言只作用于表达层。
- **FR-008**: 机读面 MUST 定义其程序化契约（调用形式、退出码或输出 schema）；MUST NOT 被注册为人读入口；当人类以对话方式寻址机读面（[[STR-004]]）时，系统 MUST fail-closed 并指向对应的人读入口；当该机读面确无对应人读入口时，MUST 以字面量 `none` 如实说明，MUST NOT 编造入口；两种情形均不得执行半程动作。
- **FR-009**: 人读面 MUST NOT 要求人类先掌握内部 flag/枚举才能得到有价值的默认回应；程序语法 MAY 保留给机读调用与高级用户，但 MUST NOT 是人读面的默认回应。
- **FR-010**: `/speckit.humanize` 无参数调用 MUST 汇总当前会话并按 five-section 报告形态呈现，遵守该命令既有保真与零写入底线；MUST NOT 为此派发新的执行体或编造会话事实。
- **FR-011**: 现有全部命令与技能 MUST 被运行时盘点并分类；完成时 MUST NOT 存在未分类或分类冲突的表面；盘点数量 MUST 由程序派生，MUST NOT 写死时点数字。
- **FR-012**: 对既有表面的改造 MUST 保留其机器契约（参数集合、退出码、输出 schema）；任何有意替代 MUST 被显式记录并载明其批准载体（本特性两条替代的批准载体 = 本特性的运行授权，记录于 `feature-ref.md` §6 与对应批次证据）；每个改造批次 MUST 附零回归证据。
- **FR-013**: 人读面在无人值守/非交互运行中 MUST NOT 阻塞等待用户回答；MUST 如实报告所需输入/确认并停止。
- **FR-014**: 此后新增的命令与技能模板 MUST 声明分类；模板与检查器 MUST 共同强制该声明。
- **FR-015**: 面向使用者的文档 MUST 呈现该分类，并 MUST NOT 把程序式用法块教学为人读面的主要体验。
- **FR-016**: 本特性 MUST NOT 引入新的网络行为或第二套派发机制；既有零外传边界不变。
- **FR-017**: 分类 MUST 是声明属性并经约定校验，MUST NOT 从执行器类型、模型、提示措辞或自我描述推断。
- **FR-018**: 表面被重命名或合并时，其分类 MUST 随之迁移；悬空分类 MUST 被检查器列为失败。

### Key Entities *(include if requirement involves data)*

- **Surface（表面）**：一个命令或技能；属性：规范 id、路径、kind（command/skill）、分类、层级（layer）；来源由路径与层级承载，契约归属由表面文件与所有者页承载，不单列为清单字段。
- **Classification（分类）**：封闭二值 `external`（=[[STR-003]]，人读面）/ `internal`（=[[STR-004]]，机读面）；两种写法在同一所有者页声明等价；声明可查、机器可校验，只回答「面向」，不回答来源或分发。
- **Surface Registry（表面清单视图）**：由运行时枚举派生的单一视图，含分类与缺口；不是第二份手写数据。
- **Human-Facing Response Contract（人读回应契约）**：无参/模糊输入的默认回应形态、事实锚点、诚实边界与确定性规则。
- **Programmatic Contract（程序化契约）**：调用形式、退出码/schema、fail-closed 指路。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` 标准库（分类枚举与检查） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增第三方依赖 | `pyproject.toml` | 新增检查器与测试在 `>=3.8` 解释器上经唯一入口通过；新增第三方 import 为零 | FR-003, FR-004 | EP-001 |
| RS-002 | `pytest` 测试运行器 | signed-contract | pytest 上游（本仓只消费） | `pyproject.toml` 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增测试经该入口运行，相对基线零新增失败名 | FR-004, FR-012 | EP-002, EP-010 |
| RS-003 | POSIX `bash`（唯一测试入口） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限；本特性不改入口 | `scripts/bash/run-tests.sh` | 新增测试全部经该入口执行且一次退出 0 | FR-004, FR-012 | EP-002, EP-010 |
| RS-004 | 技能 `classification` 标记（既有分类轴） | signed-contract | `shared/definitions/script-interface-definitions.md` | 既有二值标记；本特性不新增第二份分类数据文件 | `shared/definitions/script-interface-definitions.md` | 技能分类一致性检查通过；目录约定冲突被点名 | FR-002, FR-004, FR-017 | EP-003, EP-005 |
| RS-005 | 人读/机读接口原则定义页 | in-scope | 本特性新建的单一所有者页 | 不适用（仓内实现） | plan 定名的 `shared/definitions/` 页 | 原则只存在一处；宪法/指令仅指针 | FR-001, FR-015, FR-016 | EP-008 |
| RS-006 | 命令/技能模板与分类检查器 | in-scope | 本特性扩展的模板与检查器 | 不适用（仓内实现） | `templates/commands/`、`scripts/python/` | 新表面缺分类时检查器转红；模板含分类字段 | FR-003, FR-004, FR-011, FR-014, FR-018 | EP-004, EP-006, EP-009 |
| RS-007 | 文档面（使用文档与技能指南） | in-scope | 本特性更新的文档 | 不适用（仓内实现） | `docs/reference/`、`.specify/skills.md` | 文档呈现分类；禁止把 usage 块教学为人读主体验 | FR-015 | EP-011 |
| RS-008 | humanize 运行模式的路由与五节报告面（无参会话摘要实例） | in-scope | 本特性修改的技能运行面 | 不适用（仓内实现） | `skills/external/humanize-conclusion/references/run-mode.md`、`references/report-shape.md` | 无参路由、五节报告、零派发与零写入经契约测试通过；既有选项语义不变 | FR-010 | EP-007 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 分类覆盖率为 100%：运行时枚举到的全部命令与技能都有且仅有一个分类，未分类与冲突均为 0。 — **Path**: supporting
- **SC-002**: 人读面的默认回应中裸 usage/flag 矩阵为 0，判定纯机器可判：运行时枚举到的全部 external 表面经声明守卫判定，其默认回应均不以程序式 usage/flag 矩阵充当人读默认；humanize 无参在夹具会话上产出非 usage 形的五节摘要；两腿均为机器断言（声明守卫 + 夹具），不含人工抽样判定。 — **Path**: final
- **SC-003**: `/speckit.humanize` 无参在夹具会话上产出五节摘要，事实锚点全部可溯源；空会话产出明确的“无可汇总内容”；无人值守不阻塞。 — **Path**: final
- **SC-004**: 全部 internal 表面都有程序化契约文档且不在人读入口清单中；人类误触 fail-closed 指路通过测试。 — **Path**: supporting
- **SC-005**: 改造零回归：既有机器契约（退出码、参数集合、schema）差异为 0，除每条已记录且载明批准载体的替代（载体定义见 FR-012）。 — **Path**: supporting
- **SC-006**: 治理与模板单一所有者可验证：原则定义恰好一处，宪法/指令只含指针；新表面模板强制分类且检查器可红。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 分类检查器的运行时枚举输出（表面清单 + 缺口列表），在 CI 与本地同一命令下采集。
- **SC-002 Source**: 检查器运行时清单派生的声明守卫机器断言（`tests/contract/test_surface_interface_declarations.py::test_no_bare_usage_default` 等，覆盖全部 external 表面）+ humanize 无参/空会话/无人值守夹具的机器断言（`tests/contract/test_humanize_session_summary.py`）；两腿经唯一测试入口执行并留证，无人工抽样判定。
- **SC-003 Source**: humanize 契约/验收测试的夹具会话输出与事实锚点核对记录；空会话与无人值守夹具。
- **SC-004 Source**: 机读面契约文档存在性检查 + 误触夹具测试结果。
- **SC-005 Source**: 改造前后契约测试差异（退出码/flag/schema 的机械 diff）与替代记录。
- **SC-006 Source**: 治理指针重复检查（同一规则出现次数）+ 模板检查器的红样例。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `external` | FR-002, FR-003, 分类检查器, 契约测试 |
| `STR-002` | `internal` | FR-002, FR-003, 分类检查器, 契约测试 |
| `STR-003` | `human-facing` | FR-001, FR-005, 文档与模板 |
| `STR-004` | `machine-facing` | FR-001, FR-008, 文档与模板 |

## Clarifications

### Session 2026-11-28

- Q: 本特性绑定到既有 Feature 还是新建？ → A: 新建 Feature 113「Surface Interface Classification（表面接口分类）」，状态 Draft。证据：069 拥有的是 flow_class（执行/表达）门禁轴，089 拥有脚本接口契约与 `classification` 标记载体，062/080 是 humanize 演化切片，051 是读者可理解性纪律，083 是元技能治理——没有既有 Feature 承接「命令/技能表面面向」这一整体范围；binding-precedent 启发式未发现同类兄弟规格。
- Q: 既有 `classification: external|internal` 标记今天承载来源/分发语义（`.specify/skills.md` 的安装层级；`script-interface-definitions.md` §1.5 的第三方判定），而本规格以同一取值承载「面向」。哪一个含义生效，旧消费者如何处置？ → A: 单义化为「面向」。新原则所有者页拥有面向语义与封闭词汇的含义；`script-interface-definitions.md` 保留标记载体（键与语法）并把 §1.5 第三方判定迁移到独立的来源信号（机制由 plan 决定），按 FR-012 记录为有意替代并附零回归证据；`human-facing` / `machine-facing` 与 `external` / `internal` 的等价关系在所有者页声明一次；不新增第二属性、不新建第二份分类数据文件。
- Q: 检查器枚举哪些根——规范源、安装镜像与各工具副本同时在树时如何计数？ → A: 每个安装恰有一棵权威表面树：本框架仓为规范源 `templates/commands/*.md` + `skills/external/*/SKILL.md` + `skills/internal/*/SKILL.md`；安装镜像与各工具派生副本继承分类，由镜像/投射检查验证，MUST NOT 单独分类或重复计数；无源树的下游安装以其安装副本为唯一权威树。

## Out of Scope

- 重新设计 internal 表面的算法或业务语义；只改造接口形态与分类。
- 新增命令、GUI/IDE 控件、语音等多模态入口。
- 翻译与本地化；只要求主语言内的自然表达。
- 改变既有派发载体、权限边界或网络行为。
- probe `kind`（internal/external 的采集范围）与表面分类的合并——两者概念不同，仅保持术语区分。