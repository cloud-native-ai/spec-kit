# Requirements Specification: super↔sub 通信通道强化（协议优先 + stdio 回退）

**Requirement Branch**: `122-super-sub-channel`
**Created**: 2026-12-09
**Status**: Planned
**Flow Class**: execution
**Flow Type**: -
**Readers**: 框架维护者（修订 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/external/sdd-loop-driver/**`、`skills/internal/run-agent/**`、`skills/internal/create-team/**` 与 `tests/**` 的作者）与下游项目中派发子代理、需要判定「这次派发走哪条通道、为什么、证据在哪」的维护者——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「super↔sub 通信通道是什么、有哪几类、谁拥有分类与选择规则」「父方如何在派发前确定子代理是否支持协议通道、探测失败怎么读」「回退到 stdout/stderr 是不是一次可判定的降级」「两条通道下完成判定、结算语义、载体证据是否仍是同一套」「哪些既有纪律零改动、哪些明确不做」时打开本规格，据 FR-001…FR-035 与 SC-001…SC-013 决定 `/speckit.clarify` 与后续阶段是否放行
**Input**: User description: "需要在 023-agent-framework-redesign、060-decompose-subagent-dispatch、061-subagent-cli-config、095-superagent-role、104-agents-run 等 spec 的基础上再强化一下 superagent 和 subagent 的通信通道。当前很多时候 subagent 都是通过使用子进程执行 qodercli 命令行来实现的基于命令行的子代理，在众多 superagent-subagent 的结构中使用标准输出和标准错误输出进行信息通信是最简单和高效的，但是也存在大量的限制和出错的可能性。需要再调研一下基于 A2A 和 ACP 等协议的 superagent 和 subagent 的通信结构，以 qodercli 为例需要子 subagent 支持这种通信协议的情况下优先使用通信协议，只有在不支持的情况下回退到原始的标准输出和标准错误输出。"

## Related Feature *(mandatory)*

**Feature ID**: 122
**Feature Name**: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Binding basis**（clarify 2026-12-09 裁定：**保留新建 Feature 122，不改绑**）：requirements 阶段按派发简报建立 `.specify/features.md` 的 `122` 行与 `.specify/features/122-super-sub-channel.md`（该阶段的读数按 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status 的取值域落 `Draft`；该状态已由 plan 阶段按同一状态机迁移为 `Planned`，本文件的当前状态以 `**Status**: Planned` 与两处注册表载体为准，不再并存 `Draft` 断言）。`/speckit.clarify` Mode A 已按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 重新扫描候选（按上下文扫 `.specify/features/*.md` 与索引行，按 ID 扫分支数字前缀 `122`），扫描读数如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `095` Super Agent Role | Ready for Review | 角色/边/深度、super↔sub 协议、结算七值、载体证据 C1…C6、身份转变注入、§ Zero Second Mechanism、`role-edge-check.py` | 本特性的新载体只以修订该页落地（FR-005），不重定义其协议语义 | 不改绑 |
| `019` Agents Command | Ready for Review | `/speckit.agents` 命令面（create / refine / run）；已吸收 003 / 014 / 022 / 023 / 104 五个同族 spec | 本特性不改 run 语法、呈现与输入输出契约 | 不改绑 |
| `060` 「驱动子代理」机制技能化 | Implemented | 派发机制、五族前置检查与配方真源 | 本特性只在其派发承接面叠加通道选择与探测 | 不改绑 |
| `061` 子代理 CLI 配置 | Implemented | 执行配置三层合并与 CLI 能力矩阵 | 只复用其能力事实作探测输入（见 A-03 裁定） | 不改绑 |
| `023-agent-framework-redesign`（spec 目录） | 索引 `023` 行为 Prompt Template Quality（`Spec Path` 为 `-`） | agent 三层分类法与存储布局 | 继承术语，不改概念模型 | 不改绑 |
| `104-agents-run` | 无独立索引行（clarify 已绑 019） | run 子命令、角色自动应用、多子代可见性 | 不改其输入输出契约 | 不改绑 |

裁定理由（binding-precedent 判据）：无候选 Feature 以「super↔sub 通信通道」为范围。`095` 已吸收的唯一同族切片 `106` 是其自身 owner 页 § Termination 的结算契约细化（引擎加性 `--action settle`，不新增 owner 页、不新增机制、不新增单元），而本特性需要一次通道分类 owner 决定（见 A-01 裁定）、一个派发前能力探测的宿主面，并可能触及 `095` 的 § Zero Second Mechanism 边界（FR-007），超出「切片」形态；且 `095` 距终态 `Sealed` 仅一步，把一个依赖协议调研的 35 FR 特性挂在近终态父特性上会使其封存条件长期悬置。`019` 的同族 spec 全部落在命令面，本特性不改命令面。

注册义务：索引 `122` 行与 `.specify/features/122-super-sub-channel.md` 已在位；requirements / clarify 阶段的读数为 `Draft`（clarify 无状态迁移权），plan 阶段已按 `templates/feature-details-template.md` § Canonical Status State Machine 的 `Draft → Planned` 行完成迁移，本文件与两处注册表载体当前统一为 `Planned`。**待办（越出本阶段写域）**：Mode A 新建分支要求在邻近特性详情文件中留下反向交叉引用（`095` / `019` 记「已扫描、未绑定」及理由），但 `.specify/features/095-superagent-role.md` 与 `.specify/features/019-agents-command.md` 不在本线 owned_paths 内，本阶段 MUST NOT 写入。**该待办的 owner 与处置阶段**：owner 是特性注册表的 owner 技能 `/speckit.feature`（`.specify/shared/workflow/feature-integration.md` 的索引与详情维护者）；处置阶段是**本线 plan 阶段之后、驱动取得 `095` / `019` 写域授权的那一次注册表刷新**；在授权到位前该待办保持未落地，本线任何阶段 MUST NOT 代写。

## Overview

框架里的 super↔sub 通信今天只有一种形态：父方把提示词经 stdin 交给一个独立的子进程（`qodercli` fork 承载，或异构 agent 自身 CLI 的 subprocess 承载），子进程的 stdout/stderr 落成日志，完成由「日志最后一个非空行精确等于阶段哨兵」加退出记录判定，结构化回传字段靠提示词纪律约束。这条通道简单高效，但限制与出错面是实测存在的：哨兵是最后一行字面量比对；结构化字段的解析面是自由文本，缺字段、错字段、截断在通道层不可见；父方在派发前无法知道子代理是否支持任何结构化通道，只能事后从失败中回退；异常行、进度与结果混在同一条字节流里，通道层没有消息分类保证。

本特性在这条既有通道之上叠加一个**通道维度**：定义 super↔sub 通信通道的概念与封闭分类（协议通道 / stdio 通道）、给出派发前的确定性能力探测、规定「支持则协议优先、不支持则回退 stdio」的判定链与回退记录要求，并要求两条通道下完成判定、结算语义、载体证据、上行五要素与四类消息保持同一语义。协议通道**不引入 FR-021 的「零新增机制」封闭成员集（8 项）中的任一成员**（本节按指针引用，不另立成员集）；若它构成新的回传载体，落地方式是修订既有 owner 页（`shared/definitions/superagent-definitions.md` § Carrier Evidence 与 § Termination）并同步其判定引擎的契约测试，而不是在别处私建第二份载体表或第二份结算副本。

本阶段**不落协议调研结论**：A2A / ACP 等协议的传输层、消息模型、能力发现、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态，以及它们映射到本框架 super↔sub 语义时的可表示性与缺口，全部由 plan 阶段的 `research.md` 承接；本规格只提出问题、约束与验收方向。

## 现状锚点（2026-12-09 以本仓实测为准；dated record，仅作可行性输入，非运行时保证）

- 角色与协议的唯一 owner 是 `shared/definitions/superagent-definitions.md`：下行七字段、上行五要素、四类消息、结算七值、载体证据 C1…C6 封闭表、结算违例三kind、身份转变注入九项、状态同步与可视化映射、§ Zero Second Mechanism（该模型**不新增**持久化根、registry、第二渲染器、派发器、调度器、队列、**transport** 或通知通道）。判定引擎是只读的 `scripts/python/role-edge-check.py`（`--action settle` 结算）。该页 § Zero Second Mechanism 里的「**transport** 或通知通道」是**该 owner 页的零第二机制成员名**，不是本规格通信通道分类的第三个成员；本规格按路径引用该成员名，MUST NOT 把它读作第三种通信通道（术语消歧见 § Key Entities 的 Channel 条目）。
- 子代理侧 owner 是 `shared/definitions/subagent-definitions.md`：三执行模态（native / virtual / external）、外部派发可见性契约、派发时治理义务（快速失败注入、报告义务、反嵌套、并发义务随派发下发）、并发义务、许可链深度 2、宿主内建 in-process subagent 路径 **BANNED**。
- 当前通道的实现形态：阶段派发 = fork 承载，经 `skills/external/sdd-loop-driver/scripts/stage-runner.sh` 启动独立 `qodercli` 子进程；提示词经 stdin 传入；输出以 `--output-format stream-json` 落 `raw-<line>-<stage>.jsonl`，再派生 `log-<line>-<stage>.log`；CLI stderr 单独落 `runner-log-*.log`；四件套 `pid-` / `status-` / `log-` / `heartbeat-<line>-<stage>`。
- 完成判定与监听语义的唯一 owner 是 `skills/external/sdd-loop-driver/references/watch-model.md`：判定状态机与退出码 10–16、阶段 deadline 与 `--deadline-grace`、进度与 raw 增长不参与判定、非终止事件中的哨兵字样不构成完成。
- 拓扑与承载形态 owner：`shared/workflow/execution-topology.md`（两侧模型与 carrier 决策）、`shared/workflow/external-dispatch-recipes.md` 与 `skills/external/sdd-loop-driver/references/dispatch-recipes.md`（命令配方）、`skills/internal/create-team/scripts/dispatch.sh`（团队座位派发）。
- 本仓**不存在**任何协议面：在 `docs/`、`shared/`、`skills/` 及其 `.specify/` 运行时副本中检索 `A2A` / `ACP` / `Agent2Agent` / `Agent Client Protocol`，命中数为 0（2026-12-09 实测，可复算）。因此协议通道在本仓是**新增概念**，不是既有能力的接线。
- 本阶段**未**探测 `qodercli`（或任何其它宿主 agent CLI）是否暴露协议面；该事实属 plan 阶段调研与实测范围，本规格不对其作任何断言。

## 边界：与既有特性的关系（继承 / 不改 / 不重复拥有）

本特性在下列五项之上**叠加通道维度**，不重做它们已交付的能力。

| 既有 spec | 它拥有的东西 | 本特性的关系 |
|-----------|--------------|--------------|
| `023-agent-framework-redesign` | `/speckit.agents` 单一入口、Role / Stage / Type 三维模型、Team / Loop、持久化 agent 存储布局、模板归位与术语迁移 | **继承**其 agent 框架与术语；**不改**其概念模型、命令面与模板布局；**不重复拥有**三层分类法与 agent 定义存储 |
| `060-decompose-subagent-dispatch` | 「驱动子代理」机制技能化（create-agent / improve-agent / run-agent 承接面）、五族前置检查与派发前自检、配方真源、反嵌套上收为公用派发义务、行为平价基线 | **在其派发承接面上叠加**通道选择与能力探测；**不改**派发机制本身、不搬动编排本体、不新建派发器；**不重复拥有**前置检查表与配方真源 |
| `061-subagent-cli-config` | 执行配置三层合并与 `scripts/python/execution-config.py`、CLI 能力矩阵、配置快照与按派发量化记录 | **可复用**其 CLI 能力事实作为**探测输入或候选面**的来源之一（不作为「支持」读数本身，见 A-03 裁定）；**不改**其字段集、schema、解析规则与量化记录；**不重复拥有**第二份 CLI 能力矩阵 |
| `095-superagent-role` | `shared/definitions/superagent-definitions.md`：相对角色、角色边与深度、super↔sub 协议、终止与结算、载体证据 C1…C6、身份转变注入、状态同步与可视化、零第二机制 | **不重定义**角色、边、深度、下行七字段、上行五要素、四类消息、结算七值与 C1…C6；**只在其协议与载体之上叠加通道维度**，并以修订该 owner 页的方式落新载体；**不重复拥有**任何协议语义或结算副本 |
| `104-agents-run` | `/speckit.agents run` 显式子命令、派发时角色自动应用、多子代 label 与可见性、文档同源校正 | **不改** run 语法、呈现与角色自动性；通道选择在派发面叠加，**不改变** run 的输入输出契约；**不重复拥有**命令面与文档校正 |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 通道是什么、这次走哪条、为什么（可判定）(Priority: P1)

一个维护者把一次已经发生的派发交给框架，能得到三个答案：这次 super↔sub 通信走的是哪条通道；分类成员集是什么、谁拥有它；以及选择理由与能力读数在哪。答案只来自既有载体记录与唯一 owner 页，不来自读对话、读日志正文或猜测。

**Why this priority**: 用户诉求的第一句是「强化通信通道」。通道若没有定义、分类与唯一 owner，后续的探测、优先级与回退都无处落脚；这是其余一切的承载面。

**Independent Test**: 取一条本特性引入后产生的派发记录，断言其中通道身份与选择理由字段非空且可解析；再对通道分类做全仓定义性正文计数，断言恰有 1 处 owner、其余位置均为路径引用（承载：FR-001、FR-002、FR-004；判据：SC-001、SC-002）。

**Acceptance Scenarios**:

1. **Given** 一次已发生的派发，**When** 维护者读取该派发的既有载体记录，**Then** 记录中含通道身份与选择理由，二者非空且指向可解析的能力读数（承载：FR-004、FR-014）。
2. **Given** 通道分类的成员集，**When** 在全仓检索该概念的规范性定义正文，**Then** 恰有 1 处 owner，其余出现位置均为按路径引用，无第二份枚举（承载：FR-001、FR-002）。
3. **Given** 一个执行体自述「我支持协议通道」或提示词措辞暗示某通道，**When** 通道被判定，**Then** 判定只来自能力读数与选择规则，自述与措辞不构成依据（承载：FR-003、FR-011）。

---

### User Story 2 - 派发前的能力探测（确定性、零副作用）(Priority: P1)

父方在派发**之前**就能确定子代理是否支持协议通道。探测是确定性的：同一子代理 CLI 与同一探测输入重复探测，结果逐字节相同；探测零副作用：满足 FR-008 的「探测零副作用」封闭成员集（5 项），本节按指针引用、不另立元素集。探测失败的每一种读法都有具名结果，不存在静默默认值。

**Why this priority**: 现状是「父方无法在派发前知道子代理是否支持某种结构化通道，只能事后从失败中回退」。没有派发前探测，「优先使用协议」就退化成「先失败再回退」，正是用户要消除的出错面。

**Independent Test**: 对同一 CLI 与同一输入连续探测 ≥3 次，断言输出逐字节相同、退出码相同，并按 FR-008 的「探测零副作用」封闭成员集（5 项）逐项核对零副作用读数（成员 ①–⑤，逐成员判据见 SC-003）；对「不支持」与「无法判定」两种失败各造一个夹具，断言二者读法不同且都被具名记录（承载：FR-008、FR-009；判据：SC-003）。

**Acceptance Scenarios**:

1. **Given** 一个支持协议通道的子代理 CLI，**When** 父方在派发前探测，**Then** 读数为「支持」，且探测过程满足 FR-008 的「探测零副作用」封闭成员集（5 项）（承载：FR-008）。
2. **Given** 一个不支持协议通道的子代理 CLI，**When** 父方探测，**Then** 读数为「不支持」并具名记录失败读法，不以静默默认值代替（承载：FR-009）。
3. **Given** 探测超时、输出不可解析，或父方侧探测入口本身不可用（探测脚本缺失 / 不可执行 / 无探测入口），**When** 父方探测，**Then** 读数为「无法判定」，按保守回退处理并记录理由，既不阻塞派发也不猜测为支持（承载：FR-009、FR-010；「缺失」类失败的判别规则由 FR-009 拥有）。
4. **Given** 同一 CLI 与同一输入，**When** 重复探测 ≥3 次，**Then** 每次输出与退出码逐字节相同（承载：FR-008；判据：SC-003）。
5. **Given** 既有派发前置检查的五族表与派发前自检判定，**When** 探测作为附加项接入派发流程，**Then** 该五族表与自检判定的规范化正文在 `BASELINE..HEAD` 区间差异为空，探测以独立附加段出现且不改动其判定（承载：FR-012）。

---

### User Story 3 - 协议优先，回退是可判定的降级（不是静默失败）(Priority: P1)

子代理能力读数为「支持」且其协议载体形态可采纳时优先走协议通道；不支持时回退到现有的 stdout/stderr 通道。`channel_preference` 的两个封闭取值按 FR-003 的判定顺序执行：`stdio-only` 时无论读数如何都走 stdio 通道（第 1 步，理由 `declared-stdio-only`），`auto`（缺省）时按读数与载体形态可采纳条件判定（第 2 步）。回退是一次**具名降级**：留下通道身份、具名回退理由与能力读数指针，读者能分辨「因为不支持而回退」与「因为出错而失败」。两条通道下完成判定与结算语义都保持可用。

**Why this priority**: 这是用户诉求的判定链本体（「支持则优先协议，只有不支持才回退」），也是硬约束 1 的落点。回退若静默，等于把协议通道变成一个可选装饰，用户的核心诉求落空。

**Independent Test**: 造一个能力夹具矩阵（支持且载体形态可采纳 / 支持但载体形态不可采纳 / 不支持 / 无法判定 × 派发声明 `channel_preference` 的两个封闭取值，共 8 格），逐格断言选中的通道与 FR-003 判定规则给出的预期一致、记录的理由字段非空且按 SC-004 的逐格理由规则核对取值；再断言不存在「通道为 stdio 且理由字段缺失」的记录（承载：FR-003、FR-013、FR-014、FR-032；判据：SC-004；派发声明的具名字段、封闭取值域、缺省读法、设定者与判定顺序由 FR-003 拥有）。

**Acceptance Scenarios**:

1. **Given** 能力读数为「支持」、该读数所指向的协议载体形态可采纳且 `channel_preference = auto`（缺省），**When** 父方派发，**Then** 选中协议通道，记录含通道身份与理由（承载：FR-003、FR-013、FR-032）。
2. **Given** 能力读数为「不支持」，**When** 父方派发，**Then** 选中 stdio 通道，记录含具名回退理由与能力读数指针，回退不表现为失败（承载：FR-013、FR-014）。
3. **Given** 能力读数为「无法判定」，**When** 父方派发，**Then** 选中 stdio 通道并记录保守回退理由，派发不被阻塞（承载：FR-010、FR-013）。
4. **Given** stdio 通道上的一次执行（本线已裁决协议通道不实现），**When** 完成判定与结算被执行，**Then** 判定依据、结算值域与所需正证据与变更前同一套，通道维度不构成第二套判定（承载：FR-015、FR-016；判据：SC-005）。

---

### User Story 4 - 两条通道下同一套协议语义与载体证据 (Priority: P2)

下行七字段、上行五要素、四类消息、结算七值与载体证据在两条通道下含义相同。协议通道只提供载体证据，不提供判定：结算值、每值正证据、反应与违例种类仍由既有 owner 与既有判定引擎拥有。未分类进度不得上行，显式异常行不得被绕过。

**Why this priority**: 通道维度的价值建立在「换通道不换语义」上。若协议通道带来第二套判定或第二份结算副本，框架立刻出现两份会漂移的事实，通道强化变成治理负债。

**Independent Test**: 同一夹具在 stdio 通道跑一次结算，断言得到的结算值与所需正证据类型与变更前逐值一致；再断言判定引擎的动作集、退出码与违例种类集合零新增。本线已裁决协议通道不实现，因此**不执行**跨通道逐值比对——该比对是承载协议通道的后续特性的义务，MUST NOT 以夹具替身冒充真实协议通道来满足它（承载：FR-016、FR-017、FR-020；判据：SC-005）。

**Acceptance Scenarios**:

1. **Given** 同一夹具在 stdio 通道执行（本线协议通道不实现，不得以夹具替身冒充真实协议通道），**When** 结算被执行，**Then** 结算值与所需正证据类型与变更前逐值一致（承载：FR-016、FR-020；判据：SC-005）。
2. **Given** 协议通道上的一次回传，**When** 回传被消费，**Then** 上行五要素与四类消息的语义与 stdio 通道相同；缺任一要素即回传不完整，父方不消费结论、不补填（承载：FR-017；**条件义务**：仅在承载协议通道的特性中触发，本线协议通道不实现，故本场景在本线不执行）。
3. **Given** 协议通道上出现未分类进度，**When** 该消息试图上行，**Then** 它不得上行；显式异常行仍必须按既有形态出现（承载：FR-017；**条件义务**：仅在承载协议通道的特性中触发，本线不执行）。
4. **Given** 协议通道引入新的回传载体，**When** 载体被登记，**Then** 登记只发生在 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination，其判定引擎的契约测试同步，别处无第二份载体表或结算副本（承载：FR-005、FR-006；**条件义务**：仅在承载协议通道的特性中触发，本线不执行）。

---

### User Story 5 - 既有纪律零改动，迁移与兼容可判 (Priority: P2)

FR-015 的「既有判定纪律」封闭成员集（7 项）与并发义务、报告义务在两条通道下都不变。既有 runner（`stage-runner.sh` / `run-stage.sh` / `create-team` 的 `dispatch.sh`）、既有线与既有记录在协议通道引入后继续可读可判；既有记录不被改写，legacy 记录按既有 legacy 规则处理。

**Why this priority**: 硬约束 4 的落点。框架的完成判定与结算语义是过去多个特性逐条加固出来的；通道强化若顺手改动它们，收益与风险完全不对等。

**Independent Test**: 对 FR-015 封闭成员集（7 项）逐成员做变更前后读数比对，断言逐成员 diff 为空；对变更集内标记为 modify 的既有记录文件按 § Success Criteria 的度量口径做 `git diff`，断言为空（承载：FR-015、FR-027、FR-028；判据：SC-006、SC-009）。

**Acceptance Scenarios**:

1. **Given** 变更前后的 FR-015 封闭成员集（7 项）逐成员读数，**When** 逐项比对，**Then** 差异为空（承载：FR-015、FR-028；判据：SC-006）。
2. **Given** 既有 runner 与既有线的一次执行，**When** 通道维度落地后重跑，**Then** 完成判定与结算读数与变更前一致（承载：FR-027；判据：SC-009）。
3. **Given** 变更前产生的既有记录与 legacy 记录，**When** 变更落地，**Then** 它们不被改写，仍可读，且按既有 legacy 规则处理（承载：FR-004、FR-027；判据：SC-009）。
4. **Given** 任一条通道上的一次派发，**When** 派发载荷被检查，**Then** 快速失败注入、并发义务、报告义务与重锚定锚点摘要同样物理在场，反嵌套与许可链纪律不变（承载：FR-018、FR-019）。
5. **Given** 两个并发写者各自产生通道记录，**When** 两次写入落盘，**Then** 两条记录落在不同路径，派生索引即读即建，不存在写共享可变状态的写方（承载：FR-022）。
6. **Given** 变更集内新增目录与使用临时数据的改动，**When** 变更被审计，**Then** 每个新增目录都有文档化含义并在同一变更中登记，临时数据只落在受 `.gitignore` 覆盖的受许根（承载：FR-024）。
7. **Given** 变更集内新增的名字与使用的协议名，**When** 命名被审计，**Then** 名字按其 Grounded Naming 来源顺序决定，协议名只用官方写法 A2A / ACP 且自造变体计数为 0（承载：FR-025）。
8. **Given** 未适配协议通道的宿主 agent CLI（本线协议通道不实现，所有宿主 CLI 均属未适配），**When** 父方派发，**Then** 通道恒为 stdio，能力事实只做记录、不做适配承诺（承载：FR-029）。

### Edge Cases

- **探测侧「缺失」的判别**（判别规则由 FR-009 拥有）：父方侧探测入口本身不可用（探测脚本缺失 / 不可执行 / 无探测入口）→ 读数「无法判定」，保守回退并记录；探测可发起而目标 CLI 命令不存在或在 PATH 上不可解析、或目标 CLI 不暴露任何协议面 → 读数「不支持」，回退 stdio 并具名记录。
- 探测超时或输出不可解析 → 读数「无法判定」，保守回退并记录，不得猜测为支持（FR-009、FR-010）。
- 探测通过但派发时协议面不可用 → 通道选择记录与实际不符必须具名披露，不得静默改判为完成或失败（FR-014）。
- **协议面已声明但载体形态不可采纳**（新增具名边界）：探测读数为「支持」但该协议载体形态会移除或替换完成判定路径（FR-015 成员 ① + ②），或落入 FR-021 的零新增机制封闭成员集 → 该形态不可采纳，该读数不构成 FR-013 的协议优先前提；MUST 回退 stdio 并按 FR-014 具名记录载体形态理由（FR-013、FR-015、FR-032）。
- 协议通道在运行中途失效（连接断开） → 不得把断连推断为取消；按既有结算契约从既有证据判定（FR-033）。
- 父方与子方对通道身份的记录不一致 → 按既有冲突处理产出具名冲突行（点名冲突字段与两侧路径），不得静默择一（FR-034）。
- 同一次派发被重试 → 新 label 即新尝试，旧尝试证据保留；旧尝试的通道读数不得当作当前结果（FR-035）。
- 协议通道可用但既有 runner 不支持该形态 → 不得为此新建第二 runner，MUST 按回退处理并记录（通道身份 + 具名理由 + 能力读数指针）；「按 owner 页修订扩展既有 runner」在本线**不适用**——重做派发机制、前置检查或派发配方归 060 / 061 / 104（见 § 显式排除项），扩展既有 runner 属承载协议通道的后续特性的义务（FR-014、FR-027）。
- legacy 记录没有通道字段 → 仍可读，按既有 legacy 规则处理，不得改写，也不得据此推断通道（FR-004、FR-027）。
- 两个并发写者各自产生通道记录 → 必须落在不同路径；派生索引即读即建（FR-022）。
- 协议形态会移除或替换完成判定路径（FR-015 成员 ① + ②） → 该形态 MUST NOT 被采用，按具名回退处理并记录；通道分类只管辖结构化回传与消息分类的载体（FR-015、FR-032）。
- 协议通道需要随派发起止的一次性进程或本地套接字 → 仅当它随派发起止、不留跨运行持久状态、且不落入 FR-021 的零新增机制封闭成员集（8 项）时 admissible；探测本身仍 MUST 满足 FR-008 的「探测零副作用」封闭成员集（5 项）；不满足时按具名回退处理（A-04、FR-008、FR-021）。
- 既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）声称支持协议面，但探测读数与之不一致 → 以探测读数为准，并具名记录该不一致；声明事实不得单独构成「支持」读数（A-03、FR-011）。

## Requirements *(mandatory)*

### Functional Requirements

#### 通道概念、分类与唯一 owner（US1）

- **FR-001**: 框架 MUST 为 super↔sub 通信定义**通道（channel）**概念，并给出**封闭的通道分类**；分类 MUST 至少能区分「协议通道」与「stdio 通道」两类，新增成员 MUST 走 owner 页修订，MUST NOT 由实现侧自行扩集。**本条只规定分类必须满足的最小区分能力，不构成成员集定义**：成员集与语义按 FR-002 由唯一 owner 页拥有，本句的类名引用是最小区分义务的组成部分，MUST NOT 被读作第二份成员枚举。
- **FR-002**: 通道分类的成员集与语义 MUST 恰有一个 owner 页；其余位置 MUST 按路径引用，MUST NOT 复制该枚举或复述其语义。
- **FR-003**: 通道选择的判定规则（何时用协议通道、何时回退）MUST 恰有一个 owner，且 MUST 机械可判定——输入为能力读数与派发声明，输出为通道身份与理由；MUST NOT 由执行体自述、执行体类型、模型、工具清单或提示词措辞决定。**派发声明的具名定义**（本条是该输入的唯一 owner）：字段名 `channel_preference`，作为附加字段落在既有派发记录 / 派发配方中；封闭取值域恰为两个值——`auto`（缺省读法）与 `stdio-only`；设定者是发起派发的父方（父方在派发载荷或配方中声明，MUST NOT 由子代理自述、执行体类型或提示词措辞设定）。**判定规则**（本条同时是判定**顺序**的唯一 owner 句；FR-013、SC-004 与 US3 的验收按指针引用本规则）：判定分两步、按固定优先级执行——**第 1 步（派发声明门）**：`channel_preference = stdio-only` 时选中 stdio 通道，理由字段 MUST 非空且具名（`declared-stdio-only`）；本步 MUST 压制任何能力读数（含「支持」与载体形态可采纳的组合），后续步骤 MUST NOT 覆盖本步结果。**第 2 步（读数判定门）**：仅当 `channel_preference = auto`（缺省读法）时执行——读数为「支持」且载体形态可采纳 → 协议通道；读数为「不支持」「无法判定」或「支持但载体形态不可采纳」→ stdio 通道并按 FR-009 / FR-013 / FR-014 留下具名理由与能力读数指针。派发声明 MUST NOT 把「不支持」或「无法判定」读数提升为协议通道。
- **FR-004**: 通道身份 MUST 作为**附加字段**落在既有载体记录中；MUST NOT 新建第二状态面、第二 registry 或第二存储根。**schema 校验者与裁决**（消除「附加字段落入」与「既有记录格式零改动且仍可读」两种互斥读法）：既有 attempt / 派发记录的读取者 `scripts/python/role-edge-check.py` 的 attempt 记录读取路径与其契约测试是本条的 schema 校验者；裁决为——既有字段的名称、位置、类型与语义 MUST 零改动，新增字段是加性的；「既有记录格式零改动且仍可读」的判据是**变更前产生的记录**在变更后被该读取者解析出与变更前相同的字段集与值，MUST NOT 读作「记录 schema 不增加字段」。
- **FR-005**: 协议通道若构成新的回传载体，MUST 修订 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination，并同步其判定引擎的契约测试；MUST NOT 在别处私建第二份载体表或第二份结算副本。
- **FR-006**: 通道维度 MUST NOT 复制既有 owner 的下行七字段、上行五要素、四类消息、结算七值或载体证据表；本特性与后续制品一律按路径引用它们。
- **FR-007**: 若协议通道的形态与该 owner 页 § Zero Second Mechanism 的边界（不新增 transport 等）冲突，MUST 以一次显式、有据的 owner 页修订解决（记录修订理由与影响面），MUST NOT 以「未修订但已实现」的方式绕过。

#### 能力探测（US2）

- **FR-008**: 父方 MUST 在**派发前**确定子代理是否支持协议通道；探测 MUST 确定性、可复现，且 MUST 零副作用。**本条是「探测零副作用」封闭成员集的唯一 owner 句**，成员集恰为 5 项：① 不写工作树（不新增、不修改、不删除任何文件）；② 不启动任何进程（常驻或一次性）；③ 不占用任何端口；④ 不改变子代理或宿主状态；⑤ 不引入跨运行持久状态（能力缓存、能力 registry、守护进程）。US2 正文与验收场景、FR-011、A-04、Edge Cases 与 SC-003 MUST 按指针引用本成员集，MUST NOT 另立第二份元素集。
- **FR-009**: 探测的输入、判定与失败读法 MUST 恰有一个 owner；每一种失败读法 MUST 有具名结果（至少区分「不支持」与「无法判定」），MUST NOT 以静默默认值代替。**「缺失」类失败的判别规则**（本条拥有，消除 US2 验收场景与 Edge Cases 的两种读法）：父方侧探测入口本身不可用（探测脚本缺失、不可执行或无探测入口）记「无法判定」；探测可发起而目标 CLI 命令不存在或在 PATH 上不可解析、或目标 CLI 不暴露任何协议面，记「不支持」；探测超时或输出不可解析记「无法判定」。
- **FR-010**: 读数「无法判定」MUST 按**保守回退**处理（回退到 stdio 通道并记录理由）；MUST NOT 阻塞派发，MUST NOT 猜测为支持。
- **FR-011**: 探测 MUST NOT 引入跨运行的能力缓存、能力 registry、守护进程或端口占用——该四项是 FR-008「探测零副作用」封闭成员集（5 项）的子集，按指针引用，MUST NOT 另立集合；能力读数 MUST 只来自确定性探测——既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）只能作为**探测输入或候选面**，MUST NOT 单独构成「支持」读数（A-03）。
- **FR-012**: 探测 MUST 是既有派发前置检查的**附加项**；既有前置检查与派发前自检的判定 MUST 零改动（验收出口：US2 验收场景 5）。

#### 优先级、回退与既有判定（US3）

- **FR-013**: 子代理能力读数为「支持」**且该读数所指向的协议载体形态可采纳**时 MUST 优先使用协议通道；读数为「不支持」或「无法判定」时 MUST 回退到 stdio 通道；读数为「支持」但载体形态不可采纳时 MUST 回退到 stdio 通道并按 FR-014 具名记录载体形态理由。**管辖规则**：本条的「支持」读数以 FR-015 的载体形态禁令为前提——载体形态不可采纳时，该读数不构成协议优先的前提（FR-032）；本条与 FR-015 不再互斥。**适用前提（与 FR-003 判定规则同源，消除同一读数下的互斥）**：本条只在 `channel_preference = auto`（FR-003 判定规则第 2 步）时适用；`channel_preference = stdio-only` 时通道已由 FR-003 第 1 步唯一决定（stdio，理由 `declared-stdio-only`），本条 MUST NOT 与之竞争——同一读数（支持 + 载体形态可采纳 + `stdio-only`）的唯一答案是 stdio。
- **FR-014**: 每一次回退 MUST 留下可判定记录——通道身份、具名回退理由与能力读数指针；回退是一次**具名降级**而不是失败，MUST NOT 静默回退。
- **FR-015**: 两条通道 MUST 保持同一完成判定与结算语义。**本条是「既有判定纪律」封闭成员集的唯一 owner 句**，成员集恰为 7 项：① 完成哨兵字面量与「最后非空行」判定；② 退出记录；③ watcher 判定与退出码；④ 阶段 deadline；⑤ 卡死处置；⑥ 结算值域与每值正证据要求；⑦ 确认门。**冻结管辖规则**：该成员集在本特性的变更集内 MUST 零改动；FR-028、SC-006、US5 与 Edge Cases MUST 按指针引用本成员集，MUST NOT 另立第二份成员集；本特性内 MUST NOT 存在「有据修订」路径——对任一成员的修订只属于承载协议通道的后续特性，且发生在该后续特性的变更集内（记录修订理由并同步其 owner 页与契约测试），因此不与 SC-006 的「差异为空」冲突。通道分类管辖的是**结构化回传与消息分类的载体**；完成判定路径（成员 ① + ②）与通道无关，在两条通道下 MUST 同样在场且零改动；会移除或替换该路径的协议形态 MUST NOT 被采用，按具名回退处理（FR-014、FR-032）。
- **FR-016**: 协议通道 MUST NOT 成为第二套判定：结算值、每值正证据、反应（report / retry / stop）与违例种类 MUST 仍由既有 owner 与既有判定引擎拥有；协议通道只提供载体证据。
- **FR-017**: 上行五要素与四类消息在两条通道下 MUST 语义相同；协议通道 MUST NOT 使未分类进度上行，MUST NOT 绕过显式异常行。
- **FR-018**: 通道选择与回退 MUST NOT 削弱并发义务、报告义务、快速失败注入与重锚定锚点；既有派发注入在两条通道下 MUST 同样物理在场。
- **FR-019**: 协议通道 MUST NOT 改变反嵌套与许可链纪律：派发载荷 MUST NOT 引用驱动/循环技能、MUST NOT 指示加载技能、MUST NOT 含循环逻辑；协议通道 MUST NOT 成为绕过派发前自检的路径。

#### 载体证据、零新增机制与工程纪律（US4）

- **FR-020**: 协议通道下的载体证据 MUST 能被既有判定引擎读取，且证据形态的 owner MUST 仍是既有 owner（runner / 派发配方 / run-agent）；MUST NOT 新增第二个证据目录根。
- **FR-021**: 协议通道 MUST NOT 引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列、第二 ownership 模型或第二渲染器。**本条是「零新增机制」封闭成员集的唯一 owner 句**，成员集恰为 8 项：{常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列、第二 ownership 模型、第二渲染器}；Overview、§ 显式排除项、A-04、调研问题 5、EP-005 与 SC-007 MUST 按指针引用本成员集，MUST NOT 另立第二份成员集。交付形态 MUST 落在提示词、脚本/配方与文档之内——新增功能性脚本受 FR-023 约束，不因「既有脚本」的字面读法被排除（否则 FR-023 为死条款）。随派发起止、不留跨运行持久状态的一次性进程或本地套接字对**通道**不在禁止之列（A-04），对**探测**不在允许之列（探测的零副作用封闭成员集由 FR-008 拥有，FR-011 按指针引用）。
- **FR-022**: 记录类数据 MUST 一文一件；任何派生索引 MUST 即读即建；MUST NOT 引入两个并发写者会写同一路径的共享可变状态（验收出口：US5 验收场景 5）。
- **FR-023**: 任何新增或修改的功能性脚本 MUST 满足脚本接口契约——`-h` / `--help` / `--version` 零副作用应答，且拒绝未声明选项。
- **FR-024**: 新目录 MUST 有文档化含义并在同一变更中登记；临时数据 MUST 只进受 `.gitignore` 覆盖的受许根（验收出口：US5 验收场景 6）。
- **FR-025**: 新名字 MUST 按 Grounded Naming 的来源顺序决定；协议名 MUST 按其官方写法使用（A2A / ACP），MUST NOT 自造变体（验收出口：US5 验收场景 7）。

#### 两顶帽子、迁移兼容与范围（US5）

- **FR-026**: 面向所有下游项目的改动 MUST 落在框架源（`skills/` / `shared/` / `scripts/` / `templates/` / `agents/` / `src/`），再经既有 publish → install → `specify init` / `sync-mirrors.py` 流程进入运行时副本；MUST NOT 只改 `.specify/` 实例副本。
- **FR-027**: 既有 runner（`stage-runner.sh` / `run-stage.sh` / `create-team` 的 `dispatch.sh`）与既有线 MUST 在协议通道引入后继续可读可判；既有记录 MUST NOT 被改写，legacy 记录按既有 legacy 规则处理。
- **FR-028**: 本特性 MUST NOT 改阶段链，也 MUST NOT 改 FR-015 的「既有判定纪律」封闭成员集（7 项，含哨兵字面量、watcher 退出码与确认门）；MUST NOT 新建 FR-021 的「零新增机制」封闭成员集（8 项）中的任一成员。本条按指针引用两处 owner 句，MUST NOT 另立成员集。
- **FR-029**: 本特性 MUST NOT 承诺为所有宿主 agent CLI 适配协议通道；未适配的 CLI 保持 stdio 通道，其能力事实只做记录，不做适配承诺（验收出口：US5 验收场景 8）。
- **FR-030**: 本规格 MUST 只提出协议调研问题、约束与验收方向；协议的传输层、消息模型、能力发现/agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态，以及映射到本框架 super↔sub 语义时的可表示性与缺口，MUST 落在 plan 阶段的 `research.md`；每条外部事实 MUST 带 URL、发布/更新日期与访问日期，来源冲突 MUST 如实记录，调研方法 owner 为既有 study-online / research 技能。
- **FR-031**: 实现阶段 MUST 按测试优先（先红后绿）进行，且测试唯一入口 MUST 是 `scripts/bash/run-tests.sh`；测试执行效率按既有 owner 的判据处理，MUST NOT 以缩小选择、跳过、宣布 flaky 或重试至绿换取更快。

#### 通道判定与记录的补充承载（analyze 合并报告修复新增；只承载本规格已写明的义务，不新增需求范围）

- **FR-032**: 「支持」读数 MUST 同时满足载体形态可采纳条件——不移除、不替换 FR-015 成员 ① + ② 的完成判定路径，且不落入 FR-021 的「零新增机制」封闭成员集（8 项）；载体形态不可采纳时 MUST 回退到 stdio 通道并按 FR-014 留下具名理由与能力读数指针；MUST NOT 以「探测读数为支持」为由采用不可采纳的载体形态（承载：SC-004）。
- **FR-033**: 协议通道在运行中途失效（连接断开）时 MUST NOT 把断连推断为取消；完成判定与结算 MUST 按既有结算契约从既有证据判定，通道维度 MUST NOT 引入第二套判定（承载：SC-005）。
- **FR-034**: 父方与子方对通道身份的记录不一致时 MUST 按既有冲突处理产出具名冲突行（点名冲突字段与两侧路径），MUST NOT 静默择一（承载：SC-002）。
- **FR-035**: 同一次派发被重试时 MUST 以新 label 作为新尝试，旧尝试证据 MUST 保留；旧尝试的通道读数 MUST NOT 被当作当前结果（承载：SC-002）。

### 显式排除项（Out of Scope）

- 协议选型与协议事实结论（A2A / ACP 或其它）——属 plan 阶段 `research.md`。
- 为所有宿主 agent CLI（claude / codex / opencode / hermes / copilot 等）适配协议通道——只做事实记录，不做适配承诺。
- 改动阶段链、哨兵字面量、watcher 判定与退出码、阶段 deadline、卡死处置、确认门。
- 新建 FR-021 的「零新增机制」封闭成员集（8 项）中的任一成员（本节按指针引用，不另立成员集）。
- 重定义 super agent / subagent 角色、角色边、深度、下行七字段、上行五要素、四类消息、结算七值与载体证据表（归 095 owner）。
- 重做派发机制、前置检查或派发配方（归 060 / 061 / 104）；改动 `/speckit.agents` 命令面与 agent 三层分类法（归 023）。
- 跨运行的能力缓存、能力 registry 或任何持久化能力真相。
- 本阶段跑测试（本阶段为文档型阶段，见派发提示词 TEST BUDGET 块）。

### Key Entities *(include if requirement involves data)*

- **Channel（通信通道 / Communication Channel）**: super↔sub 之间承载下行载荷与上行回传的通道形态；属性含通道身份、选择理由、能力读数指针；分类成员集由唯一 owner 页拥有。本词的规范形为「通信通道（Communication Channel）」。**术语消歧覆盖三个对象**：① 本规格的「通信通道（Communication Channel）」；② 词汇表既有词「反馈通道（Feedback Channel）」（`.specify/glossary.md`，特性 068 的打包回传路径）——MUST NOT 混同；③ `shared/definitions/superagent-definitions.md` § Zero Second Mechanism 的成员名「**transport** 或通知通道」——它是该 owner 页零第二机制的成员名，MUST NOT 被读作第三种通信通道分类成员（见 § 现状锚点首条）。**词汇表登记待办的 owner 与处置阶段**：owner 是 `.specify/shared/workflow/glossary.md` § 2 规定的渐进登记动作——在**本线下一次工作流 wrap-up checkpoint**（tasks / implement 阶段的 wrap-up）经 `python3 .specify/scripts/python/glossary-utils.py --action add --canonical "通信通道（Communication Channel）" --meaning … --origin auto --status proposed` 落地；`.specify/glossary.md` 在本线只读，在该 checkpoint 之前登记保持未落地，本线任何阶段 MUST NOT 直接改写该文件。
- **Protocol Channel（协议通道）**: 以 agent 间通信协议承载下行/上行的通道形态；具体协议由 plan 阶段调研裁定，候选包含 A2A 与 ACP。
- **stdio Channel（标准流通道）**: 以子进程标准输出/标准错误 + 完成哨兵 + 退出记录承载的既有通道形态；本特性后仍是默认回退形态。
- **Capability Reading（能力读数）**: 派发前对子代理是否支持协议通道的确定性判定结果；属性含读数（支持 / 不支持 / 无法判定）、来源与失败读法。
- **Fallback Record（回退记录）**: 一次回退的具名降级记录；属性含通道身份、具名理由、能力读数指针与派发 label；落在既有载体记录中，不新建存储根。
- **Carrier Evidence（载体证据）**: 既有 owner 页封闭载体表所列的证据；协议通道若构成新载体，须经该 owner 页修订登记。

### Assumptions（对输入中开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 通道分类与选择规则的 owner 页（clarify 2026-12-09 裁定）**：通道分类的成员集与语义、通道选择的判定规则，其唯一 owner 裁定为**既有 `shared/definitions/superagent-definitions.md` 就地扩展**；MUST NOT 新建平行定义页（那会在 super↔sub 语义旁造出第二 owner 面）。若 plan 阶段的调研显示该页无法承载通道维度，解决方式是对**该页**的一次显式有据修订（FR-007），仍 MUST NOT 另建页。探测的宿主面（输入、判定与失败读法的 owner，FR-009）由 plan 在**既有**派发前置检查 / 配置面中选定，MUST NOT 新建 registry 或第二能力面。
- **A-02 本阶段不预设具体协议与探测形态**：协议选型、探测手段与能力事实来源由 plan 阶段调研与实测后裁定；本规格只规定探测的确定性、零副作用与失败读法要求。
- **A-03 「支持」的判定来源（clarify 2026-12-09 收窄）**：读作用户诉求「子代理支持这种通信协议的情况下优先使用通信协议」——「支持」读数**只来自确定性探测**；既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）只能作为**探测输入或候选面**，MUST NOT 单独构成「支持」读数（否则一份陈旧的声明事实就能把派发路由到实际不可用的通道，使 SC-003 的探测确定性判据落空）；子代理自述、CLI 名称与提示词措辞同样不构成依据（FR-003）。收窄理由：原句把「既有 owner 声明的事实」与探测并列为读数来源，与本规格边界表 `061` 行、FR-011 的零缓存要求及 SC-003 的可测量性互相牵制，须在 clarify 阶段定出优先级。
- **A-04 「不引入常驻服务」的读法（clarify 2026-12-09 裁定）**：禁止需要独立生命周期管理的进程、端口或守护。对**通道**：随派发起止、不留跨运行持久状态、且不落入 FR-021「零新增机制」封闭成员集（8 项）的一次性进程或本地套接字**不在禁止之列**；对**探测**：零副作用是硬边界——探测 MUST 满足 FR-008 的「探测零副作用」封闭成员集（5 项，含不占用端口、不启动任何常驻或一次性进程），本条按指针引用，不另立元素集。plan 阶段 MUST 在 `research.md` 中说明所选形态如何满足该边界；不满足时按具名回退处理，不得以「协议通道需要」为由放宽。
- **A-05 既有 stdio 通道形态零改动**：fork / subprocess 承载 + 哨兵 + 退出记录在本特性后仍是默认回退形态，其行为不变。
- **A-06 特性绑定（clarify 2026-12-09 已裁定）**：reuse-first 门已按 § Related Feature 的 Binding basis 表执行——候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描后**保留新建 Feature 122**；索引行与详情文件在 requirements / clarify 阶段的读数为 `Draft`，已由 plan 阶段按 `templates/feature-details-template.md` § Canonical Status State Machine 的 `Draft → Planned` 行迁移，本文件与两处注册表载体当前统一为 `Planned`；理由与待办（邻近特性反向交叉引用越出本阶段写域，待办 owner 与处置阶段见该节）见 § Related Feature。
- **A-07 本阶段为文档型阶段**：不跑测试，TEST BUDGET 记 `not-run-docs-only`。
- **A-08 协议通道不改变许可链深度**：SDD 许可链深度 2 与三条禁止仍由既有 owner 拥有，通道维度与深度轴正交。

### 调研问题（plan 阶段 `research.md` 承接；本阶段不落结论）

1. A2A 与 ACP 各自的传输层、消息模型、能力发现 / agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态分别是什么？
2. 每种协议映射到本框架 super↔sub 语义（下行七字段、上行五要素、四类消息、结算七值、载体证据）时的**可表示性与缺口**分别是什么？缺口如何处置（扩展、映射为既有消息类、或判为不可表示而不采用）？
3. 以 `qodercli` 为例：它是否暴露任何协议面（HTTP / JSON-RPC / stdio 协议模式、SDK 入口、插件 / MCP 面）？**能力探测**的确定性方法是什么？不支持时的回退判据是什么？
4. 其它宿主 agent CLI（claude / codex / opencode / hermes / copilot）的协议支持现状如何？（只做事实记录，不做适配承诺。）
5. 所选协议形态如何满足 FR-021 的「零新增机制」封闭成员集（8 项）的约束？
6. 若协议通道构成新回传载体，`shared/definitions/superagent-definitions.md` 的 § Carrier Evidence、§ Termination 与 § Zero Second Mechanism 各需如何修订，其判定引擎契约测试如何同步？
7. 每条外部事实的证据三元组（URL、发布/更新日期、访问日期）如何采集，来源冲突如何记录？

*（clarify 2026-12-09 复核：以上 7 条**全部**由 plan 阶段 `research.md` 承接，本阶段未落任何协议事实结论，SC-013 的逐条对应判据不变。第 3 条的探测方法还须满足 clarify 对「支持」读数附加的两条条件——读数只来自确定性探测（A-03、FR-011），且所选形态不破坏完成判定路径（FR-015）。）*

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` 标准库（既有只读判定引擎、探测实现与契约测试消费） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python = ">=3.8"`；零新增第三方依赖 | `pyproject.toml` | 新增与受影响测试经唯一入口运行，失败名零新增（SC-012） | FR-023, FR-031 | 无新增执行前提（既有解释器消费） |
| RS-002 | `pytest` 运行器与唯一测试入口 `scripts/bash/run-tests.sh` | signed-contract | pytest 上游 / 本仓既有入口（本特性只消费） | 既有声明；零新增依赖；入口不变 | `scripts/bash/run-tests.sh` | 实现阶段的红/绿读数经该入口采集（SC-012） | FR-031 | 无新增执行前提（入口不变） |
| RS-003 | POSIX `bash` 与既有派发 runner 的 fork 承载形态（提示词经 stdin、raw/log 派生、退出记录） | signed-contract | bash 上游 / 运行环境与既有 runner（本特性只消费，不新建第二 runner） | 不新增版本下限；既有 runner 形态不变 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | 既有 runner 与既有线在通道引入后重跑，完成判定读数与变更前一致（SC-009） | FR-027, FR-029 | EP-003 |
| RS-004 | 子代理 CLI `qodercli` 的既有子进程承载形态与派发配方面 | signed-contract | `qodercli` 上游（本仓只消费，不做适配承诺） | 既有承载形态；本阶段未探测其协议面，不声明任何版本下限 | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | 探测演练与派发演练经既有配方记录读数；未适配的 CLI 保持 stdio 通道（FR-029） | FR-008, FR-013, FR-029 | EP-001 |
| RS-005 | 既有 super↔sub 协议语义与结算判定面（下行七字段、上行五要素、四类消息、结算七值、载体证据 C1…C6 与只读判定引擎） | signed-contract | Feature 095 的 owner 页（本特性只消费并按需修订，不重定义） | 该 owner 页与 `scripts/python/role-edge-check.py` 在位（2026-12-09 实测）；本特性不改其结算值域与判定动作集 | `shared/definitions/superagent-definitions.md` | 同一夹具在 stdio 通道执行一次结算的读数与变更前逐值一致，且引擎动作集、退出码与违例种类零新增（SC-005）；协议通道在本线不实现，跨通道逐值比对属承载协议通道的后续特性；若形态与该页 § Zero Second Mechanism 边界冲突，只以一次显式有据的 owner 页修订解决，无「未修订但已实现」的路径（FR-007） | FR-005, FR-006, FR-007, FR-016, FR-017, FR-020 | EP-003, EP-004 |
| RS-006 | 既有完成判定与监听语义（完成哨兵字面量与「最后非空行」判定、watcher 判定状态机与退出码、阶段 deadline、卡死处置） | signed-contract | 驱动侧 owner（本特性只消费、零改动） | 该 owner 页在位（2026-12-09 实测）；本特性不改哨兵字面量与退出码集合 | `skills/external/sdd-loop-driver/references/watch-model.md` | 哨兵字面量、watcher 判定表与退出码集合、阶段 deadline 与确认门的变更前后 diff 为空（SC-006） | FR-015, FR-028 | EP-003 |
| RS-007 | 通道概念、封闭通道分类、通道选择判定规则的唯一 owner 页，以及落在既有载体记录中的通道身份附加字段 | in-scope | 本特性 | 不适用（仓内实现；owner 页按 A-01 裁定为既有 `shared/definitions/superagent-definitions.md` 就地扩展，MUST NOT 新建平行定义页） | — | 全仓定义性正文计数为 1 且其余位置为路径引用，通道身份与选择理由字段非空可解析（SC-001、SC-002） | FR-001, FR-002, FR-003, FR-004 | EP-007 |
| RS-008 | 派发前的确定性、零副作用能力探测及其具名失败读法（支持 / 不支持 / 无法判定） | in-scope | 本特性 | 不适用（仓内实现；探测形态由 plan 阶段按 A-02 裁定） | — | 同一 CLI 与同一输入连续 ≥3 次探测的输出与退出码逐字节相同，且探测前后 `git status --porcelain` 读数的 delta 为空（SC-003；delta 读法与基线 referent 见 § Success Criteria 的度量口径） | FR-008, FR-009, FR-010, FR-011, FR-012 | EP-001, EP-002, EP-006 |
| RS-009 | 协议优先 + 具名回退的判定链与回退记录（通道身份、具名理由、能力读数指针） | in-scope | 本特性 | 不适用（仓内实现） | — | 能力夹具矩阵逐格的通道与理由一致且非空，缺失理由记录计数为 0（SC-004） | FR-013, FR-014 | EP-001, EP-007 |
| RS-010 | 通道维度在既有派发面与工程纪律上的接线（提示词、既有脚本与配方、文档；零新增机制；两顶帽子） | in-scope | 本特性（接线）与框架既有分发机制 | 不适用（复用既有机制，零新增 store、运行时目录与扫描器） | — | 变更集结构审计中 FR-021 封闭成员集（8 项）计数全为 0（SC-007）、镜像一致性检查通过（SC-010）、逐脚本接口读数成立（SC-011）、派发载荷检查中反嵌套与许可链纪律不变（US5 验收场景 4） | FR-018, FR-019, FR-021, FR-022, FR-024, FR-025, FR-026 | EP-005, EP-006 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-030 规定 plan 阶段 `research.md` 的内容义务与证据三元组，不消费任何运行时能力，其验收由 SC-013 承载；FR-032、FR-033、FR-034、FR-035 是既有能力之上的判定与记录义务（载体形态可采纳条件、结算判据、冲突行、label 语义），不引入新的运行时能力，其验收分别由 SC-004、SC-005、SC-002、SC-002 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这五条 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 目标子代理 CLI（以 `qodercli` 为例）是否暴露协议面在本阶段未探测；能力读数、探测手段与回退判据只能来自 plan 阶段的调研与实测 | 本规格「现状锚点」末条（2026-12-09 未探测）；FR-030 与调研问题 3 | unverified | — |
| EP-002 | 本仓不存在任何协议面：`A2A` / `ACP` / `Agent2Agent` / `Agent Client Protocol` 在 `docs/`、`shared/`、`skills/` 及其 `.specify/` 运行时副本中的检索命中数为 0，协议通道是新增概念而非既有能力的接线 | 本规格「现状锚点」的实测条目（2026-12-09，可复算） | verified | — |
| EP-003 | 既有 super↔sub 协议语义与结算 owner 页、子代理侧 owner 页、只读判定引擎与 watcher 完成判定模型在本仓在位，通道维度可叠加而不改动其判定 | `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`scripts/python/role-edge-check.py`、`skills/external/sdd-loop-driver/references/watch-model.md` 在位（2026-12-09 实测） | verified | — |
| EP-004 | 协议通道若构成新的回传载体，其登记必须经 `shared/definitions/superagent-definitions.md` § Carrier Evidence 与 § Termination 的一次 owner 页修订，且不得违反该页 § Zero Second Mechanism 的「不新增 transport」边界；本阶段未裁定协议形态是否触发该修订 | FR-005、FR-007、A-01 与调研问题 6 | unverified | — |
| EP-005 | 所选协议形态能满足 FR-021 的「零新增机制」封闭成员集（8 项）约束（随派发起止、不留跨运行持久状态的一次性交互不在禁止之列） | FR-021、A-04 与调研问题 5 | unverified | — |
| EP-006 | 既有派发前置检查与派发前自检可附加一项零副作用探测而不改动其判定，且探测不引入跨运行能力缓存、能力 registry 或端口占用 | FR-011、FR-012；既有前置检查与配方真源归 060 / 061 | unverified | — |
| EP-007 | 通道身份与回退记录可作为附加字段落在既有载体记录中，不新建第二状态面、第二 registry 或第二存储根；按 FR-004 的裁决，「既有记录格式零改动且仍可读」的判据是变更前产生的记录在变更后被既有读取者（`scripts/python/role-edge-check.py` 的 attempt 记录读取路径）解析出与变更前相同的字段集与值 | FR-004、FR-022 与 Edge Cases「legacy 记录没有通道字段」 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格「边界：与既有特性的关系」列出的 `023` / `060` / `061` / `095` / `104`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

**度量口径（本段是 SC-001 / SC-005 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010 的计数单位、扫描范围、基线 referent、判别规则与 owner 映射的唯一 owner 句）**

- **基线 referent（`BASELINE`）**：本规格 `requirements.md` 首次落盘提交的**第一父提交**——以 `git log --format=%H --diff-filter=A -- <本规格路径>` 取首次加入提交，其第一父提交即 `BASELINE`；被判定提交（`HEAD`）是被测量的那一棵树。判据一律以 `BASELINE..HEAD` 为比较区间，MUST NOT 用裸 `git diff`（工作树 vs 暂存区 vs 某提交）作比较。
- **变更集（change set）**：`git diff --name-only BASELINE..HEAD` 与 `git ls-files --others --exclude-standard` 的**并集**（未跟踪文件计入）；**计数单位是文件**，一个路径计 1。
- **全仓扫描范围（repo scan）**：仓库根起 `git ls-files` 的全量跟踪文件，排除 `.specify/.gitignore` 声明的运行时忽略集（按该文件指向，不另列成员）；「全仓」类判据一律按此范围计。
- **比较单位**：逐成员 / 逐文件的规范化正文比较；MUST NOT 以整文件 diff 代替成员级比较（owner 页允许新增与本判据无关的节）。
- **规范性定义正文（SC-001 的判别规则与允许例外集）**：一段文本构成「通道分类的规范性定义正文」，当且仅当**同时**满足：(a) 位于 repo scan 范围内的框架交付面（`shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`docs/` 及其 `.specify/` 运行时投影）；(b) 以规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）**自行给出**通道分类的成员集（≥2 个成员的枚举）或为该成员集分配判定语义；(c) 未声明自己不拥有成员集、未把成员集的唯一来源让渡给 owner 页路径——**同时内联成员枚举**的段落仍计入（内联枚举本身即第二份定义），除非该段以显式声明把成员集让渡给 owner 页并自限为最小区分义务。单条成员名的提及（如「回退到 stdio 通道」）与只给路径、不给成员枚举的指针段不计入。**允许例外集（命中亦计 0）**：(i) 机器再生成的副本——由既有同步命令（`scripts/python/sync-mirrors.py`）从已提交框架源逐字节生成、且在 `HEAD` 上与源逐字节一致的文件；(ii) 测试字面量——`tests/` 下测试与夹具中钉住的期望值；(iii) 带日期的记录——`.specify/history/`、`.specify/session/`、各特性的 `test-evidence/` 与历史阶段记录；(iv) 本特性自身的规格与设计制品——`.specify/specs/122-super-sub-channel/` 下的 requirements / plan / research / data-model / contracts / tasks，它们是 owner 页所实现的需求与设计来源，MUST NOT 被读作运行时 owner。
- **FR-015 成员 → owner 文件映射（SC-006 的比较对象）**：成员 ①（哨兵字面量与最后非空行判定）→ `skills/external/sdd-loop-driver/references/watch-model.md` § 3；成员 ②（退出记录）→ 同文件 § 1（`status-<line>-<stage>` 的格式与语义），写入方 `skills/external/sdd-loop-driver/scripts/stage-runner.sh`；成员 ③（watcher 判定与退出码）→ 同文件 § 3；成员 ④（阶段 deadline）→ 同文件 § 3.1；成员 ⑤（卡死处置）→ 同文件 § 3.1 与 `skills/external/sdd-loop-driver/SKILL.md`（重试上限与停环处置）；成员 ⑥（结算值域与每值正证据要求）→ `shared/definitions/superagent-definitions.md` § Termination；成员 ⑦（确认门）→ `shared/guidelines/confirmation-gates.md`（判据）与 `scripts/python/scan-confirmation-gates.py`（机械检查）。逐成员比较在该成员 owner 文件中的规范化正文上进行。
- **「标记为 modify」的来源（SC-009）**：本特性计划改动的唯一声明面是 `plan.md` § Expected Artifact Set 的 `Action` 列。「标记为 modify 的既有记录文件」指 `Action = modify` 且类别为既有记录（attempt / sidecar / status 记录）的成员行——该交集 MUST 为空；「变更集内」按本段的变更集定义计算。由此「这些文件的 `BASELINE..HEAD` diff 计数 = 0」成立：既有记录 MUST NOT 进入变更集。
- **镜像映射与镜像一致性检查（SC-010）**：「对应框架源文件」的映射 owner 是 `plan.md` § Mirror Obligations 与 `.specify/specs/122-super-sub-channel/feature-ref.md` § 镜像映射（逐行）；「镜像一致性检查」的命令是 `python3 scripts/python/sync-mirrors.py --check`。判据为：该命令在 `HEAD` 的失败对集合与编辑前实测并记录的 `BASELINE` 失败对集合逐对相同（无新增漂移）；失败对集合为空时命令退出码 0。
- **「机制→文件」判定方法（SC-007）**：对变更集逐文件做**结构审计**，判定其是否**定义或启动** FR-021 成员集中的某一成员——常驻服务 / 守护进程 / 调度器 = 新的长期运行入口、循环调度逻辑或进程监督逻辑；第二 registry / 第二状态面 / 集成队列 = 新的持久化状态根、状态文件 schema 或队列目录；第二 ownership 模型 / 第二渲染器 = 对既有 ownership 模型或渲染映射的第二份定义正文。判定为二值（引入 / 未引入），计数单位是文件；同一文件可命中多个成员，各成员分别计数；每个成员的引入文件计数 MUST 为 0。
- **「上行五要素与四类消息」第二份定义性正文（SC-005 的判别规则与允许例外集）**：一段文本构成「上行五要素与四类消息的第二份定义性正文」，当且仅当**同时**满足：(a) 位于本段的 repo scan 范围内，且不在唯一 owner 页 `shared/definitions/superagent-definitions.md` 内——该页是该成员集的第一份定义，其按 FR-005 的修订不改变 owner 身份，故不计入「第二份」；(b) 以规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）**自行给出**上行五要素或四类消息的成员枚举，或为该成员集分配判定语义；(c) 未声明自己不拥有该成员集、未把成员集的唯一来源让渡给 owner 页路径——**同时内联成员枚举**的段落仍计入。单条成员名的提及（如「四类消息」的字面引用）与只给路径、不给成员枚举的指针段不计入。**与 SC-001「规范性定义正文」规则的关系**：判别结构 (b)(c) 的判读方式、命中归类的记录要求与允许例外集 (i)–(iv) 整体沿用该规则，仅把对象从「通道分类」替换为「上行五要素与四类消息」；例外 (iv) 使 `.specify/specs/122-super-sub-channel/` 下的 requirements / plan / research / data-model / contracts / tasks 均不计入，故 `contracts/` 等设计制品不构成本计数命中。**扫描范围 = 本段的 repo scan；计数文件集 = 该范围内属于本段变更集定义的路径；计数单位 = 文件；SC-005 的判据为计数 = 0。**

- **SC-001**: 通道概念与分类恰有一个 owner：按上述 repo scan 与度量口径的「规范性定义正文」判别规则（含允许例外集）检索通道分类的规范性定义正文，**计入**该判别规则的文件计数为 1，其余出现位置均为路径引用或例外集成员（承载：FR-001、FR-002；判据：计入的文件计数 = 1 且无第二份枚举；证据指针：检索命令、其输出与逐命中归类记录） **Path**: final
- **SC-002**: 通道选择可判定：任取一条本特性引入后产生的派发记录，通道身份与选择理由字段非空、可解析，且理由指向可解析的能力读数；另在两份专项夹具上判 FR-034 / FR-035 的义务——① 双侧记录不一致夹具：产出点名冲突字段与两侧路径的具名冲突行，冲突行计数 = 1，无静默择一的记录；② 重试夹具：新旧 label 不同、旧尝试证据保留且可读、当前结果只引用新 label 的通道读数（承载：FR-003、FR-004、FR-014、FR-034、FR-035；判据：任取一条记录的三字段均非空且可解析 + 冲突行齐备且计数 = 1 + 重试的 label / 证据保留 / 当前结果三项成立；证据指针：该派发的既有载体记录路径、冲突夹具的冲突行与重试夹具的两次尝试记录） **Path**: final
- **SC-003**: 能力探测确定且零副作用：对同一子代理 CLI 与同一探测输入连续探测 ≥3 次，输出与退出码逐字节相同；零副作用按 FR-008 的「探测零副作用」封闭成员集（5 项）逐成员判定——**成员 ①** 工作树无新增或改动文件（探测前后 `git status --porcelain` 读数逐行相同即 delta 为空；MUST NOT 要求该读数本身为空——任何已有状态的工作树都不满足绝对空读法）；**成员 ②** 探测执行期间新增子进程计数 = 0（以进程派生事件的审读为证据）；**成员 ③** 探测执行期间监听 / 绑定套接字计数 = 0（以套接字审计为证据）；**成员 ④** 子代理与宿主的状态面（配置目录与状态目录）在探测前后的规范化读数差异为空；**成员 ⑤** 两次独立探测运行之间不产生能力缓存、能力 registry 或守护进程等持久文件，且探测不读取任何前次探测产物（探测前后新增持久文件计数 = 0）（承载：FR-008、FR-009、FR-011；判据：三次读数逐字节相同 + 成员 ①–⑤ 逐项成立；证据指针：探测命令、三次输出、探测前后工作树读数、进程 / 套接字审计输出、状态面读数与持久文件清单） **Path**: final
- **SC-004**: 协议优先与回退可判定且零静默：在「支持且载体形态可采纳 / 支持但载体形态不可采纳 / 不支持 / 无法判定」四个读数格 × `channel_preference` 的两个封闭取值（`auto` / `stdio-only`）的夹具矩阵（8 格）中，每格选中的通道与 FR-003 判定规则给出的预期通道一致、记录的理由字段非空，且不存在「通道为 stdio 且理由字段缺失」的记录（承载：FR-003、FR-013、FR-014、FR-032；判据：逐格通道与 FR-003 判定规则的预期一致 + 理由非空 + 缺失理由记录计数 = 0；派发声明的具名字段、封闭取值域、缺省读法与设定者由 FR-003 拥有；「支持但载体形态不可采纳」维按 `channel_preference` 分两格判定且理由取值唯一：`auto` 格按 FR-032 判——通道 = stdio 且理由字段点名载体形态理由；`stdio-only` 格按 FR-003 第 1 步判——通道 = stdio 且理由字段取固定值 `declared-stdio-only`（载体形态读数只进入能力读数指针，不进入理由字段，亦不覆盖第 1 步结果）；证据指针：夹具矩阵的逐格读数记录） **Path**: final
- **SC-005**: 完成判定与结算语义同一：同一夹具在 stdio 通道执行一次结算，得到的结算值与所需正证据类型与变更前逐值一致，且判定引擎的动作集、退出码与违例种类集合零新增，且上行五要素与四类消息仍只由其 owner 页定义（变更集内第二份定义性正文的文件计数 = 0——按度量口径的「上行五要素与四类消息」第二份定义性正文判别规则计算，两通道语义同一在本线以**定义源唯一性**承载）（承载：FR-015、FR-016、FR-017、FR-020、FR-033；判据：stdio 通道结算读数与变更前逐值一致 + 引擎契约读数零新增 + 第二份定义性正文计数 = 0；协议通道在本线不实现，故不执行跨通道逐值比对——该比对与协议通道上的行为性判据（未分类进度不得上行、显式异常行不得被绕过）是承载协议通道的后续特性的条件义务，MUST NOT 以夹具替身冒充真实协议通道；证据指针：结算读数、引擎 `--help` 输出与第二份定义性正文检索命令、其输出及逐命中归类记录） **Path**: final
- **SC-006**: 既有判定纪律零改动：FR-015 的「既有判定纪律」封闭成员集（7 项）逐成员在 `BASELINE` 与 `HEAD` 之间的读数差异为空（承载：FR-015、FR-028；判据：逐成员 diff 为空，比较单位是该成员在度量口径的「FR-015 成员 → owner 文件映射」所载具名 owner 文件中的规范化正文（含成员 ② 退出记录与成员 ⑦ 确认门），MUST NOT 以整文件 diff 代替；证据指针：变更前后逐成员读数） **Path**: final
- **SC-007**: 零新增机制：变更集结构审计中 FR-021 的「零新增机制」封闭成员集（8 项）逐成员的引入文件计数全为 0（承载：FR-021、FR-028；判据：按度量口径的「机制→文件」判定方法逐文件二值判定，变更集内引入任一成员的文件计数 = 0，计数单位为文件；证据指针：变更集文件清单与逐成员审计读数） **Path**: final
- **SC-008**: 新载体只落 owner 页：若引入新回传载体，载体表与结算契约的修订只出现在 `shared/definitions/superagent-definitions.md`，按 repo scan 计数的第二份载体表或结算副本文件计数为 0，且其判定引擎契约测试同步（承载：FR-005、FR-006、FR-007；判据：副本文件计数 = 0 + 契约测试通过；证据指针：检索计数与契约测试输出） **Path**: supporting
- **SC-009**: 迁移与兼容：既有 runner 与既有线的完成判定读数与变更前一致，且既有记录与 legacy 记录文件在 `BASELINE..HEAD` 区间的 `git diff` 为空——这些文件 MUST NOT 进入变更集，「标记为 modify 的既有记录文件」的认定按度量口径的来源（`plan.md` § Expected Artifact Set 的 `Action` 列）计算且其计数 = 0（承载：FR-004、FR-027；判据：判定读数一致 + 这些文件的 diff 计数 = 0 + `Action = modify` 的既有记录文件计数 = 0，比较区间按度量口径的 `BASELINE..HEAD`，MUST NOT 用裸 `git diff`；证据指针：读数、diff 输出与 Expected Artifact Set 的 Action 列读数） **Path**: supporting
- **SC-010**: 两顶帽子：变更集中每个 `.specify/` 运行时副本文件的改动，MUST 归入且仅归入以下两类之一——① 同一变更集内存在对应框架源文件的改动；② 该副本文件在 `HEAD` 上与对应框架源文件逐字节一致（即由既有同步命令从已提交的框架源生成）——且镜像一致性检查通过（承载：FR-026；判据：逐副本文件归入 ① 或 ② 且无第三类 + 度量口径所载 `python3 scripts/python/sync-mirrors.py --check` 判「无新增漂移」（`HEAD` 失败对集合与编辑前 `BASELINE` 实测失败对集合逐对相同）；「对应框架源文件」按度量口径所载 `plan.md` § Mirror Obligations / `feature-ref.md` § 镜像映射认定；证据指针：变更集清单、逐文件对应关系与镜像检查读数） **Path**: supporting
- **SC-011**: 脚本接口契约：每个新增或修改的功能性脚本的 `--help` / `--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒（承载：FR-023；判据：逐脚本读数满足两项；证据指针：逐脚本命令与退出码记录） **Path**: supporting
- **SC-012**: 实现按测试优先且经唯一入口：新增或修改行为的测试在实现前为红、实现后为绿，且测试运行的唯一入口为 `scripts/bash/run-tests.sh`（承载：FR-031；判据：红/绿读数齐备 + 运行命令经 runner；证据指针：红/绿读数与 runner 命令记录） **Path**: supporting
- **SC-013**: 调研问题被完整承接且证据齐备：plan 阶段 `research.md` 的问题集合与本规格「调研问题」逐条对应，且每条外部事实带 URL、发布/更新日期与访问日期，来源冲突如实记录（承载：FR-030；判据：问题逐条可对应 + 事实三元组齐备；证据指针：本规格问题清单与 `research.md`） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 按度量口径的 repo scan 检索通道分类定义性正文的命令与其输出，实现后一次性采集。
- **SC-002 Source**: 本特性引入后产生的派发记录（既有载体记录路径）逐条读取，实现后一次性采集。
- **SC-003 Source**: 探测命令、≥3 次输出与退出码、探测前后 `git status --porcelain` 的两次读数（按 delta 判据比对），实现后一次性采集。
- **SC-004 Source**: 能力夹具矩阵的逐格通道与理由读数记录，实现后一次性采集。
- **SC-005 Source**: stdio 通道一次结算的读数，加上判定引擎 `--help` 与契约读数，实现后一次性采集（本线不采集协议通道读数）。
- **SC-006 Source**: `BASELINE` 与 `HEAD` 之间对 FR-015 封闭成员集（7 项）逐成员的读数比对。
- **SC-007 Source**: 变更集文件清单与对 FR-021 封闭成员集（8 项）逐成员的结构审计读数。
- **SC-008 Source**: 按 repo scan 计数的载体表与结算副本检索计数，加上判定引擎契约测试输出。
- **SC-009 Source**: 既有 runner 的完成判定读数，以及变更集内既有记录文件在 `BASELINE..HEAD` 区间的 `git diff` 输出。
- **SC-010 Source**: 变更集清单、逐副本文件归入 ① 或 ② 的对应关系记录与镜像同步检查读数。
- **SC-011 Source**: 逐脚本的 `--help` / `--version` / 未声明选项三项读数。
- **SC-012 Source**: 实现前红读数、实现后绿读数与 `scripts/bash/run-tests.sh` 运行命令记录。
- **SC-013 Source**: 本规格「调研问题」清单与 plan 阶段 `research.md` 的逐条对照。

## Clarifications

### Session 2026-12-09（无人值守 requirements 阶段，自行裁决并记录）

- Q: 通道分类的 owner 页是哪一页？ → A: 唯一 owner 页裁定为既有 `shared/definitions/superagent-definitions.md` 就地扩展（A-01）；MUST NOT 新建平行定义页。**取代标记**：本行取代本会话早期版本的同题记录（「本阶段只裁决『恰有一个 owner』，不指定具体页」）；该早期读法已被 clarify 2026-12-09 的 A-01 裁定取代（superseded-by A-01），RS-007 的 `Pin` 格与第二场会话同向。
- Q: 采用哪个协议（A2A / ACP / 其它）？ → A: 本阶段不落结论（A-02、FR-030）；协议选型与协议事实属 plan 阶段 `research.md`。
- Q: 「支持协议通道」由谁判定？ → A: 只由确定性探测判定；既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）只能作为探测输入或候选面，MUST NOT 单独构成「支持」读数（A-03、FR-011）；子代理自述、CLI 名称与提示词措辞都不构成依据（FR-003）。**取代标记**：本行取代本会话早期版本的同题记录（「只由确定性探测或既有 owner 声明的事实判定」）；该早期读法已被 clarify 2026-12-09 的 A-03 收窄取代（superseded-by A-03），与 FR-011 及第二场会话同向。
- Q: 探测失败怎么读？ → A: 至少区分「不支持」与「无法判定」两种具名读法；「无法判定」按保守回退处理，不阻塞派发、不猜测为支持（FR-009、FR-010）。
- Q: 回退算失败吗？ → A: 不算。回退是一次具名降级，必须留下通道身份、具名理由与能力读数指针；零静默回退（FR-014）。
- Q: 协议通道是否允许引入一个本地服务进程？ → A: 不允许常驻服务、守护进程、调度器、第二 registry、第二状态面与集成队列（FR-021）；随派发起止、不留跨运行持久状态的一次性交互不在禁止之列，但 plan 阶段须说明所选形态如何满足该约束（A-04）。
- Q: 特性绑定如何处理？ → A: 按派发简报建立 Feature 122（索引行 + 详情文件，requirements 阶段的读数为 `Draft`）；`/speckit.clarify` MUST 按 reuse-first 门重新扫描候选（至少 095、019）并裁定保留或改绑（A-06）。**状态读数更新**：该 `Draft` 读数已由 plan 阶段按 `templates/feature-details-template.md` § Canonical Status State Machine 的 `Draft → Planned` 行迁移，本文件与两处注册表载体当前统一为 `Planned`。

### Session 2026-12-09（无人值守 clarify 阶段，Mode A，自行裁决并记录）

- Q: 特性绑定保留新建 122 还是改绑既有 Feature？ → A: **保留新建 Feature 122**。候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描（读数与理由见 § Related Feature 的 Binding basis 表）；无候选以「super↔sub 通信通道」为范围，`095` 唯一吸收的切片 `106` 是其自身 owner 页的结算契约细化、不新增 owner 页与机制，本特性超出切片形态且 `095` 距终态 `Sealed` 仅一步。索引行与详情文件在 clarify 阶段的读数为 `Draft`（已由 plan 阶段迁移为 `Planned`，当前三处统一为 `Planned`）；邻近特性详情文件的反向交叉引用越出本阶段写域，记为待办，待办 owner 与处置阶段见 § Related Feature（A-06）。
- Q: 通道分类与通道选择规则的唯一 owner 页是哪一页（A-01）？ → A: **既有 `shared/definitions/superagent-definitions.md` 就地扩展**；MUST NOT 新建平行定义页。若调研显示该页无法承载通道维度，解决方式是对该页的一次显式有据修订（FR-007），仍不另建页。探测的宿主面由 plan 在既有派发前置检查 / 配置面中选定，不新建 registry（A-01）。
- Q: 协议通道与既有完成判定路径（哨兵 + 最后非空行 + 退出记录）是什么关系？ → A: 通道分类只管辖**结构化回传与消息分类的载体**；完成判定路径与通道无关，在两条通道下 MUST 同样在场且零改动。会移除或替换该路径的协议形态 MUST NOT 被采用，按具名回退处理——否则 SC-006 的「变更前后读数差异为空」不可判定（FR-015 与新增 Edge Case）。
- Q: 「支持」读数能否来自既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）？ → A: **不能单独构成读数**。读数只来自确定性探测；声明事实只能作为探测输入或候选面，与探测读数不一致时以探测为准并具名记录。理由：原句把声明事实与探测并列，会让陈旧声明把派发路由到实际不可用的通道，并使 SC-003 的探测确定性判据落空；据此收窄 A-03、FR-011 并修正边界表 `061` 行。
- Q: 「不引入常驻服务」与 FR-021「交付形态落在既有脚本/配方与文档之内」的边界在哪里（A-04）？ → A: 新增功能性脚本受 FR-023 约束、属 admissible 交付形态（否则 FR-023 为死条款）；随派发起止、不留跨运行持久状态、且不成为守护进程 / 调度器 / 队列 / 第二状态面的一次性进程或本地套接字对**通道** admissible，对**探测**不 admissible（探测零副作用、MUST NOT 占用端口）。不满足时按具名回退处理，plan MUST 在 `research.md` 说明所选形态如何满足该边界（FR-021 与新增 Edge Case）。
- （非提问的规范化动作）术语：本规格的「通道」规范形为**通信通道（Communication Channel）**，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」（特性 068）混同，也 MUST NOT 与 `shared/definitions/superagent-definitions.md` § Zero Second Mechanism 的成员名「transport 或通知通道」混同（三对象消歧见 § Key Entities 的 Channel 条目）；`.specify/glossary.md` 在本线只读，词汇表登记待办的 owner 与处置阶段见 § Key Entities 的 Channel 条目。

### Session 2026-12-09（analyze 合并报告上游修复，run `r20261209T035636Z-122a`，按 analyze ID 逐条处置）

*ID 约定：记录使用合并报告 §16 ID 对照表的新 ID；其中 `C` 开头的三条为避免与本规格契约条款命名空间 `C-NNN` 冲突，改记其原 ID（`wp01-F008` / `wp01-F010` / `wp01-F029`）。*

- `F-01`（HIGH，内部不一致）：FR-013 的「支持」读数收窄为「支持且其载体形态不替换完成判定路径」并写明管辖规则（本条受 FR-015 的载体形态禁令约束）；新增具名 Edge Case「协议面已声明但载体形态不可采纳」与 **FR-032** 承载该义务。FR-013 与 FR-015 不再互斥。
- `E-01`（HIGH，覆盖缺口）：按「协议通道在本线不实现」这一已裁决前提改写 SC-005、US3 验收场景 4、US4 Independent Test 与 US4 验收场景 1–4（后三条标为条件义务、本线不执行），并同步 RS-005 的 `Joint acceptance`；明文禁止以夹具替身冒充真实协议通道。
- `F-02`（HIGH）：第一场会话的同题记录被取代——改为「只由确定性探测判定；声明事实只能作为探测输入或候选面」，并留下 `superseded-by A-03` 取代标记。
- `F-03`（HIGH）：owner 页决定统一为 A-01 的裁决（既有 `shared/definitions/superagent-definitions.md` 就地扩展、MUST NOT 新建平行定义页）；第一场会话的同题记录被取代并留 `superseded-by A-01` 标记，RS-007 的 `Pin` 格同步。
- `F-04`（HIGH）：FR-015 成为「既有判定纪律」封闭成员集（7 项，含退出记录）的唯一 owner 句；SC-006、US5、Edge Cases 与 FR-028 改为按指针引用。
- `B-01`（HIGH）：FR-015 写明冻结管辖规则——成员集在本特性变更集内零改动，本特性内不存在「有据修订」路径（对任一成员的修订只属后续特性的变更集），因此与 SC-006 的「差异为空」不再冲突；FR-028 改为指针句。
- `B-02`（HIGH）：FR-021 成为「零新增机制」封闭成员集（8 项，含第二渲染器）的唯一 owner 句；SC-007、Overview、§ 显式排除项、A-04、调研问题 5 与 EP-005 改为按指针引用。
- `wp01-F008`（HIGH，欠指定）：§ Success Criteria 新增「度量口径」段（基线 referent `BASELINE`、变更集定义与计数单位、repo scan 扫描范围、成员级比较单位）；SC-001 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010 逐条补齐可复算定义；SC-010 的析取式收窄为「逐副本文件归入 ① 或 ② 且无第三类」。
- `B-03`（HIGH）：SC-003 与 RS-008 的「探测前后 `git status --porcelain` 为空」改为 delta 读法（两次读数逐行相同），并明文禁止绝对空读法。
- `wp01-F010`（HIGH，欠指定）：FR-003 给出派发声明的具名定义——字段 `channel_preference`、封闭取值域 `auto` / `stdio-only`、缺省 `auto`、设定者为发起派发的父方，并写明它可压制一个「支持」读数但 MUST NOT 提升「不支持 / 无法判定」读数；SC-004 与 US3 Independent Test 按指针引用。
- `E-02`（HIGH）：13 条 SC 全部带显式 `承载：FR-NNN` 引用；19 条验收场景与 5 条 Independent Test 同样带 FR 引用。
- `E-03`（HIGH）：FR-007 补入 RS-005 的 `FR` 列，FR-019 补入 RS-010 的 `FR` 列；FR-030 与新增的 FR-032…FR-035 在 RS 表后给出可判定的不适用理由（不消费运行时能力，验收分别由 SC-013 / SC-004 / SC-005 / SC-002 / SC-002 承载）。
- `B-04`（HIGH）：FR-004 指名 schema 校验者（`scripts/python/role-edge-check.py` 的 attempt 记录读取路径与其契约测试）并给出裁决——附加字段为加性，「既有记录格式零改动且仍可读」的判据是变更前产生的记录被解析出相同字段集与值；EP-007 同步。
- `B-05`（HIGH）：FR-009 拥有「缺失」类失败的判别规则（父方侧探测入口不可用 → 无法判定；探测可发起而目标 CLI 命令不存在 / 不暴露协议面 → 不支持；超时或输出不可解析 → 无法判定）；US2 验收场景 3 与 Edge Cases 首条同步。
- `B-06`（HIGH）：FR-008 成为「探测零副作用」封闭成员集（5 项）的唯一 owner 句；US2 正文与验收场景 1、FR-011、A-04、Edge Cases 与 SC-003 按指针引用。
- `F-05`（HIGH）：`checklists/requirements.md` 的校验器读数与「no clarification write-back landed afterwards」失效声明按本次修复后的重跑结果更新。
- `G-01`（HIGH）：本文件六处 `Draft` 断言统一为 `Planned`（历史阶段读数保留为带日期的记录并写明迁移），与 `.specify/features.md` 的 122 行及详情文件一致；详情文件 Status Tracking 补 tasks 行。
- `E-06`（MEDIUM，同属 FR 覆盖缺口）：Edge Cases 的三条 MUST 义务由新增的 **FR-033 / FR-034 / FR-035** 承载，并分别映射到 SC-005 / SC-002 / SC-002。
- `wp01-F029` / `wp01-F032`（MEDIUM）：两处待办补齐 owner 与处置阶段——`095` / `019` 反向交叉引用由 `/speckit.feature` 在驱动取得写域授权后的那次注册表刷新落地；词汇表登记由本线下一次工作流 wrap-up checkpoint 经 `glossary-utils.py --action add` 落地。
- `B-09`（MEDIUM）：Edge Cases 的析取式收窄为单一读法——既有 runner 不支持该形态时 MUST 按回退处理并记录；「扩展既有 runner」在本线不适用（与 § 显式排除项一致）。
- `B-10`（MEDIUM）：术语消歧对象从两个补齐为三个（通信通道 / 反馈通道 / owner 页 § Zero Second Mechanism 的「transport 或通知通道」），§ 现状锚点首条、§ Key Entities 与本节末行三处同步。

### Session 2026-12-09（analyze 第 2 轮回环修复，run `r20261209T035636Z-122a` stage_attempt 2，按 merged-report-r2 逐条处置）

*只改需求侧工件（本文件、`checklists/requirements.md`、特性注册表 122 行与详情文件）；FR-001…FR-035 与 SC-001…SC-013 编号不变、SC 总数保持 13（plan 侧四份产物的「13 SC」计数断言是 live 读数，本阶段不改 plan 产物）——E-26 的五条 FR 以验收场景取得出口，验收场景由 19 条增至 24 条。合并报告里以 C 开头的合并 ID 为避免与本规格契约条款命名空间冲突，本节一律记其原 ID（欠指定两条为 `r2-wp01-F004` / `r2-wp01-F006`）。*

- `F-34`（HIGH，内部不一致）：FR-003 的「判定边界」收敛为**两步判定规则**（本条同时是判定顺序的唯一 owner 句）——第 1 步派发声明门：`channel_preference = stdio-only` 压制任何能力读数、选中 stdio、理由取具名值 `declared-stdio-only`，后续步骤 MUST NOT 覆盖；第 2 步读数判定门仅在 `auto`（缺省）时执行。FR-013 补「适用前提」句（只在 `auto` 时适用；同一读数（支持 + 载体形态可采纳 + `stdio-only`）的唯一答案是 stdio）；SC-004 与 US3 正文 / Independent Test / AS1 按指针引用同一规则。
- `E-24`（HIGH，覆盖缺口）：SC-002 判据扩为三段（任取一条记录的三字段 + 双侧不一致冲突行 + 重试的 label / 证据保留 / 当前结果三项），使 `承载：` 中的 FR-034 / FR-035 与其判据可同时成立；SC-004 的夹具矩阵补「支持但载体形态不可采纳」维（4 读数格 × 2 派发声明 = 8 格），逐格预期通道由 FR-003 判定规则唯一决定，该维按 FR-032 判；SC-005 的 FR-017 半句改为可判定形态——上行五要素与四类消息的语义同一在本线以**定义源唯一性**承载（变更集内第二份定义性正文计数 = 0），协议通道上的行为性判据标为承载协议通道的后续特性的条件义务。
- `E-25`（HIGH，覆盖缺口）：SC-003 改为按指针引用 FR-008 的「探测零副作用」封闭成员集（5 项）并为成员 ①–⑤ 各补判据（① 工作树 delta；② 新增子进程计数 = 0；③ 监听 / 绑定套接字计数 = 0；④ 子代理与宿主状态面读数差异为空；⑤ 跨运行持久文件计数 = 0 且不读前次探测产物）；US2 Independent Test 同步。
- `r2-wp01-F004`（HIGH，欠指定；合并报告中的 C 类欠指定条目）：§ Success Criteria 度量口径新增「规范性定义正文」判别规则（(a) 框架交付面 (b) 规范语气自行枚举或赋义 (c) 非让渡声明）与允许例外集（机器再生成副本、测试字面量、带日期记录、本特性规格与设计制品）；FR-001 明示其「至少能区分」是最小区分义务、不构成成员集定义；SC-001 改按该规则计数并留逐命中归类记录；特性注册表 122 行与详情文件的描述改为 owner 路径指针（移除内联成员枚举）。
- `E-26`（HIGH，覆盖缺口）：FR-012 / FR-022 / FR-024 / FR-025 / FR-029 各补一个验收场景出口——US2 验收场景 5（前置检查零改动、探测为附加项）与 US5 验收场景 5–8（并发安全、目录与临时数据治理、命名合规、未适配 CLI 保持 stdio），场景总数 19 → 24；`checklists/requirements.md` 的 FR 覆盖声明按修复后实测读数重写（不得留下被否证的 `[x]`）。
- `r2-wp01-F006`（HIGH，欠指定；合并报告中的 C 类欠指定条目）：度量口径补 4 项可复算定义——① FR-015 七成员 → 具名 owner 文件映射（含成员 ② 退出记录与成员 ⑦ 确认门），SC-006 按该映射比较；② SC-009 的「标记为 modify」来源为 `plan.md` § Expected Artifact Set 的 `Action` 列，且 `Action = modify` 与既有记录文件的交集 MUST 为空；③ SC-010 的镜像映射来源（`plan.md` § Mirror Obligations / `feature-ref.md` § 镜像映射）与检查命令 `python3 scripts/python/sync-mirrors.py --check`（判「无新增漂移」）；④ SC-007 的「机制→文件」二值结构审计判定方法。
- `F-05`（HIGH，partially，清单）：`checklists/requirements.md` 按本次修复后的校验器重跑读数重章（scanned 行数 / definition rows / shared strings）、边界计数改为 13 条并重列具名边界、baseline referent 对齐本文件度量口径的 `BASELINE` 读法、SC 总数保持 13、验收场景数改为 24、FR 覆盖声明改为「27 条 SC 承载 + 8 条场景承载 = 35 / 35」实测读数。

### Session 2026-12-09（analyze 第 3 轮回环修复，run `r20261209T035636Z-122a` stage_attempt 3，按 `r3-wp01-findings` 逐条处置）

*只改需求侧工件（本文件与三处过期读数所在的清单 / 注册表表头 / 详情文件）；FR-001…FR-035 与 SC-001…SC-013 编号不变、SC 总数保持 13、验收场景保持 24；本轮新增内容只写入度量口径的判别规则与 SC-004 / SC-005 的判据句，不新增 FR/SC；plan 产物与 `tasks.md` 未改。*

- `r3-wp01-F001`（HIGH，内部不一致）：SC-004 的「支持但载体形态不可采纳」维改为按 `channel_preference` 分两格的唯一理由规则——`auto` 格按 FR-032 判（通道 = stdio 且理由字段点名载体形态理由），`stdio-only` 格按 FR-003 第 1 步判（通道 = stdio 且理由取固定值 `declared-stdio-only`，载体形态读数只进入能力读数指针、不进入理由字段）；US3 Independent Test 同步改为按 SC-004 的逐格理由规则核对取值。SC-004 与 FR-003 在同一格上不再要求两个互斥的理由值。
- `r3-wp01-F002`（HIGH，欠指定）：§ Success Criteria 度量口径新增「上行五要素与四类消息」第二份定义性正文判别规则（扫描范围 = 本段的 repo scan；计数文件集 = 该范围内属于变更集定义的路径；计数单位 = 文件；owner 页 `shared/definitions/superagent-definitions.md` 为其第一份定义并排除；判别结构 (b)(c) 与允许例外集 (i)–(iv) 沿用 SC-001「规范性定义正文」规则，例外 (iv) 使 `.specify/specs/122-super-sub-channel/` 下的 requirements / plan / research / data-model / contracts / tasks 均不计入）；度量口径段头的 owner 列举纳入 SC-005；SC-005 按指针引用该规则并同步证据指针（检索命令、输出与逐命中归类记录）。
- 过期读数（按 `r3-wp01-findings` §1 机械复算，三处）：① `checklists/requirements-quality-20261209.md` 的 requirements / specifications 读数按当前实测重章（407 行为 analyze 第 3 轮复检测得；本轮修复落盘后实测 416 行；35 FR / 13 SC / 24 验收场景 / 13 边界 / 8 Assumptions / 10 RS 行 / 7 EP 行 / 7 调研问题；contracts 6 份 82 条款、tasks 62 任务行 82 绿点），`:118` 的未勾表述改为不再引用旧计数的读法（条目仍全部未勾）；② `.specify/features.md` 表头两组互斥读数收敛为一组——`Last Updated: 2026-12-09` + `Total Features: 117`，依据为数据行实测 117 条且 `2026-12-07` + `111` 一组形成于 122 行登记之前，仅改表头、未动任何数据行；③ `.specify/features/122-super-sub-channel.md` 的「contracts 六份，79 条款」更新为 82 条款。
