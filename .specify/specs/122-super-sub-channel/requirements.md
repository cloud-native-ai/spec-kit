# Requirements Specification: super↔sub 通信通道强化（协议优先 + stdio 回退）

**Requirement Branch**: `122-super-sub-channel`
**Created**: 2026-12-09
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: 框架维护者（修订 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/external/sdd-loop-driver/**`、`skills/internal/run-agent/**`、`skills/internal/create-team/**` 与 `tests/**` 的作者）与下游项目中派发子代理、需要判定「这次派发走哪条通道、为什么、证据在哪」的维护者——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「super↔sub 通信通道是什么、有哪几类、谁拥有分类与选择规则」「父方如何在派发前确定子代理是否支持协议通道、探测失败怎么读」「回退到 stdout/stderr 是不是一次可判定的降级」「两条通道下完成判定、结算语义、载体证据是否仍是同一套」「哪些既有纪律零改动、哪些明确不做」时打开本规格，据 FR-001…FR-031 与 SC-001…SC-013 决定 `/speckit.clarify` 与后续阶段是否放行
**Input**: User description: "需要在 023-agent-framework-redesign、060-decompose-subagent-dispatch、061-subagent-cli-config、095-superagent-role、104-agents-run 等 spec 的基础上再强化一下 superagent 和 subagent 的通信通道。当前很多时候 subagent 都是通过使用子进程执行 qodercli 命令行来实现的基于命令行的子代理，在众多 superagent-subagent 的结构中使用标准输出和标准错误输出进行信息通信是最简单和高效的，但是也存在大量的限制和出错的可能性。需要再调研一下基于 A2A 和 ACP 等协议的 superagent 和 subagent 的通信结构，以 qodercli 为例需要子 subagent 支持这种通信协议的情况下优先使用通信协议，只有在不支持的情况下回退到原始的标准输出和标准错误输出。"

## Related Feature *(mandatory)*

**Feature ID**: 122
**Feature Name**: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Binding basis**（clarify 2026-12-09 裁定：**保留新建 Feature 122，不改绑**）：requirements 阶段按派发简报建立 `.specify/features.md` 的 `122` 行与 `.specify/features/122-super-sub-channel.md`（状态按 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status 的取值域落 `Draft`）。`/speckit.clarify` Mode A 已按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 重新扫描候选（按上下文扫 `.specify/features/*.md` 与索引行，按 ID 扫分支数字前缀 `122`），扫描读数如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `095` Super Agent Role | Ready for Review | 角色/边/深度、super↔sub 协议、结算七值、载体证据 C1…C6、身份转变注入、§ Zero Second Mechanism、`role-edge-check.py` | 本特性的新载体只以修订该页落地（FR-005），不重定义其协议语义 | 不改绑 |
| `019` Agents Command | Ready for Review | `/speckit.agents` 命令面（create / refine / run）；已吸收 003 / 014 / 022 / 023 / 104 五个同族 spec | 本特性不改 run 语法、呈现与输入输出契约 | 不改绑 |
| `060` 「驱动子代理」机制技能化 | Implemented | 派发机制、五族前置检查与配方真源 | 本特性只在其派发承接面叠加通道选择与探测 | 不改绑 |
| `061` 子代理 CLI 配置 | Implemented | 执行配置三层合并与 CLI 能力矩阵 | 只复用其能力事实作探测输入（见 A-03 裁定） | 不改绑 |
| `023-agent-framework-redesign`（spec 目录） | 索引 `023` 行为 Prompt Template Quality（`Spec Path` 为 `-`） | agent 三层分类法与存储布局 | 继承术语，不改概念模型 | 不改绑 |
| `104-agents-run` | 无独立索引行（clarify 已绑 019） | run 子命令、角色自动应用、多子代可见性 | 不改其输入输出契约 | 不改绑 |

裁定理由（binding-precedent 判据）：无候选 Feature 以「super↔sub 通信通道」为范围。`095` 已吸收的唯一同族切片 `106` 是其自身 owner 页 § Termination 的结算契约细化（引擎加性 `--action settle`，不新增 owner 页、不新增机制、不新增单元），而本特性需要一次通道分类 owner 决定（见 A-01 裁定）、一个派发前能力探测的宿主面，并可能触及 `095` 的 § Zero Second Mechanism 边界（FR-007），超出「切片」形态；且 `095` 距终态 `Sealed` 仅一步，把一个依赖协议调研的 31 FR 特性挂在近终态父特性上会使其封存条件长期悬置。`019` 的同族 spec 全部落在命令面，本特性不改命令面。

注册义务：索引 `122` 行与 `.specify/features/122-super-sub-channel.md` 已在位，状态保持 `Draft`（clarify 无状态迁移权），两处按本裁定补记 clarify 读数。**待办（越出本阶段写域）**：Mode A 新建分支要求在邻近特性详情文件中留下反向交叉引用（`095` / `019` 记「已扫描、未绑定」及理由），但 `.specify/features/095-superagent-role.md` 与 `.specify/features/019-agents-command.md` 不在本线 owned_paths 内，本阶段 MUST NOT 写入；该反向交叉引用作为待办交由 plan 阶段或驱动处置。

## Overview

框架里的 super↔sub 通信今天只有一种形态：父方把提示词经 stdin 交给一个独立的子进程（`qodercli` fork 承载，或异构 agent 自身 CLI 的 subprocess 承载），子进程的 stdout/stderr 落成日志，完成由「日志最后一个非空行精确等于阶段哨兵」加退出记录判定，结构化回传字段靠提示词纪律约束。这条通道简单高效，但限制与出错面是实测存在的：哨兵是最后一行字面量比对；结构化字段的解析面是自由文本，缺字段、错字段、截断在通道层不可见；父方在派发前无法知道子代理是否支持任何结构化通道，只能事后从失败中回退；异常行、进度与结果混在同一条字节流里，通道层没有消息分类保证。

本特性在这条既有通道之上叠加一个**通道维度**：定义 super↔sub 通信通道的概念与封闭分类（协议通道 / stdio 通道）、给出派发前的确定性能力探测、规定「支持则协议优先、不支持则回退 stdio」的判定链与回退记录要求，并要求两条通道下完成判定、结算语义、载体证据、上行五要素与四类消息保持同一语义。协议通道**不引入常驻服务、守护进程、调度器、第二 registry、第二状态面或集成队列**；若它构成新的回传载体，落地方式是修订既有 owner 页（`shared/definitions/superagent-definitions.md` § Carrier Evidence 与 § Termination）并同步其判定引擎的契约测试，而不是在别处私建第二份载体表或第二份结算副本。

本阶段**不落协议调研结论**：A2A / ACP 等协议的传输层、消息模型、能力发现、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态，以及它们映射到本框架 super↔sub 语义时的可表示性与缺口，全部由 plan 阶段的 `research.md` 承接；本规格只提出问题、约束与验收方向。

## 现状锚点（2026-12-09 以本仓实测为准；dated record，仅作可行性输入，非运行时保证）

- 角色与协议的唯一 owner 是 `shared/definitions/superagent-definitions.md`：下行七字段、上行五要素、四类消息、结算七值、载体证据 C1…C6 封闭表、结算违例三kind、身份转变注入九项、状态同步与可视化映射、§ Zero Second Mechanism（该模型**不新增**持久化根、registry、第二渲染器、派发器、调度器、队列、**transport** 或通知通道）。判定引擎是只读的 `scripts/python/role-edge-check.py`（`--action settle` 结算）。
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

**Independent Test**: 取一条本特性引入后产生的派发记录，断言其中通道身份与选择理由字段非空且可解析；再对通道分类做全仓定义性正文计数，断言恰有 1 处 owner、其余位置均为路径引用。

**Acceptance Scenarios**:

1. **Given** 一次已发生的派发，**When** 维护者读取该派发的既有载体记录，**Then** 记录中含通道身份与选择理由，二者非空且指向可解析的能力读数。
2. **Given** 通道分类的成员集，**When** 在全仓检索该概念的规范性定义正文，**Then** 恰有 1 处 owner，其余出现位置均为按路径引用，无第二份枚举。
3. **Given** 一个执行体自述「我支持协议通道」或提示词措辞暗示某通道，**When** 通道被判定，**Then** 判定只来自能力读数与选择规则，自述与措辞不构成依据。

---

### User Story 2 - 派发前的能力探测（确定性、零副作用）(Priority: P1)

父方在派发**之前**就能确定子代理是否支持协议通道。探测是确定性的：同一子代理 CLI 与同一探测输入重复探测，结果逐字节相同；探测零副作用：不写工作树、不启动常驻进程、不改变子代理或宿主状态。探测失败的每一种读法都有具名结果，不存在静默默认值。

**Why this priority**: 现状是「父方无法在派发前知道子代理是否支持某种结构化通道，只能事后从失败中回退」。没有派发前探测，「优先使用协议」就退化成「先失败再回退」，正是用户要消除的出错面。

**Independent Test**: 对同一 CLI 与同一输入连续探测 ≥3 次，断言输出逐字节相同、退出码相同、探测前后工作树无新增或改动；对「不支持」与「无法判定」两种失败各造一个夹具，断言二者读法不同且都被具名记录。

**Acceptance Scenarios**:

1. **Given** 一个支持协议通道的子代理 CLI，**When** 父方在派发前探测，**Then** 读数为「支持」，且探测过程零写入、零常驻进程。
2. **Given** 一个不支持协议通道的子代理 CLI，**When** 父方探测，**Then** 读数为「不支持」并具名记录失败读法，不以静默默认值代替。
3. **Given** 探测超时、输出不可解析或探测手段缺失，**When** 父方探测，**Then** 读数为「无法判定」，按保守回退处理并记录理由，既不阻塞派发也不猜测为支持。
4. **Given** 同一 CLI 与同一输入，**When** 重复探测 ≥3 次，**Then** 每次输出与退出码逐字节相同。

---

### User Story 3 - 协议优先，回退是可判定的降级（不是静默失败）(Priority: P1)

子代理支持协议通道时优先走协议通道；不支持时回退到现有的 stdout/stderr 通道。回退是一次**具名降级**：留下通道身份、具名回退理由与能力读数指针，读者能分辨「因为不支持而回退」与「因为出错而失败」。两条通道下完成判定与结算语义都保持可用。

**Why this priority**: 这是用户诉求的判定链本体（「支持则优先协议，只有不支持才回退」），也是硬约束 1 的落点。回退若静默，等于把协议通道变成一个可选装饰，用户的核心诉求落空。

**Independent Test**: 造一个能力夹具矩阵（支持 / 不支持 / 无法判定 × 派发声明），逐格断言选中的通道与记录的理由字段一致且非空；再断言不存在「通道为 stdio 且理由字段缺失」的记录。

**Acceptance Scenarios**:

1. **Given** 能力读数为「支持」，**When** 父方派发，**Then** 选中协议通道，记录含通道身份与理由。
2. **Given** 能力读数为「不支持」，**When** 父方派发，**Then** 选中 stdio 通道，记录含具名回退理由与能力读数指针，回退不表现为失败。
3. **Given** 能力读数为「无法判定」，**When** 父方派发，**Then** 选中 stdio 通道并记录保守回退理由，派发不被阻塞。
4. **Given** 任一条通道上的一次执行，**When** 完成判定与结算被执行，**Then** 判定依据、结算值域与所需正证据与变更前同一套，协议通道不构成第二套判定。

---

### User Story 4 - 两条通道下同一套协议语义与载体证据 (Priority: P2)

下行七字段、上行五要素、四类消息、结算七值与载体证据在两条通道下含义相同。协议通道只提供载体证据，不提供判定：结算值、每值正证据、反应与违例种类仍由既有 owner 与既有判定引擎拥有。未分类进度不得上行，显式异常行不得被绕过。

**Why this priority**: 通道维度的价值建立在「换通道不换语义」上。若协议通道带来第二套判定或第二份结算副本，框架立刻出现两份会漂移的事实，通道强化变成治理负债。

**Independent Test**: 同一夹具在两条通道下各跑一次结算，断言得到的结算值与所需正证据类型逐值一致；再断言判定引擎的动作集、退出码与违例种类集合零新增。

**Acceptance Scenarios**:

1. **Given** 同一夹具分别在协议通道与 stdio 通道执行，**When** 结算被执行，**Then** 两条通道得到的结算值与所需正证据类型逐值一致。
2. **Given** 协议通道上的一次回传，**When** 回传被消费，**Then** 上行五要素与四类消息的语义与 stdio 通道相同；缺任一要素即回传不完整，父方不消费结论、不补填。
3. **Given** 协议通道上出现未分类进度，**When** 该消息试图上行，**Then** 它不得上行；显式异常行仍必须按既有形态出现。
4. **Given** 协议通道引入新的回传载体，**When** 载体被登记，**Then** 登记只发生在 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination，其判定引擎的契约测试同步，别处无第二份载体表或结算副本。

---

### User Story 5 - 既有纪律零改动，迁移与兼容可判 (Priority: P2)

哨兵字面量与「最后非空行」判定、watcher 判定与退出码、阶段 deadline、卡死处置、确认门、并发义务、报告义务在两条通道下都不变。既有 runner（`stage-runner.sh` / `run-stage.sh` / `create-team` 的 `dispatch.sh`）、既有线与既有记录在协议通道引入后继续可读可判；既有记录不被改写，legacy 记录按既有 legacy 规则处理。

**Why this priority**: 硬约束 4 的落点。框架的完成判定与结算语义是过去多个特性逐条加固出来的；通道强化若顺手改动它们，收益与风险完全不对等。

**Independent Test**: 对哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、确认门做变更前后读数比对，断言 diff 为空；对既有记录文件做 `git diff`，断言为空。

**Acceptance Scenarios**:

1. **Given** 变更前后的哨兵字面量、watcher 判定表与退出码集合、阶段 deadline 与确认门，**When** 逐项比对，**Then** 差异为空。
2. **Given** 既有 runner 与既有线的一次执行，**When** 协议通道被引入后重跑，**Then** 完成判定与结算读数与变更前一致。
3. **Given** 变更前产生的既有记录与 legacy 记录，**When** 变更落地，**Then** 它们不被改写，仍可读，且按既有 legacy 规则处理。
4. **Given** 任一条通道上的一次派发，**When** 派发载荷被检查，**Then** 快速失败注入、并发义务、报告义务与重锚定锚点摘要同样物理在场，反嵌套与许可链纪律不变。

### Edge Cases

- 探测命令不存在、CLI 不暴露任何协议面 → 读数「不支持」，回退 stdio 并具名记录。
- 探测超时或输出不可解析 → 读数「无法判定」，保守回退并记录，不得猜测为支持。
- 探测通过但派发时协议面不可用 → 通道选择记录与实际不符必须具名披露，不得静默改判为完成或失败。
- 协议通道在运行中途失效（连接断开） → 不得把断连推断为取消；按既有结算契约从既有证据判定。
- 父方与子方对通道身份的记录不一致 → 按既有冲突处理产出具名冲突行（点名冲突字段与两侧路径），不得静默择一。
- 同一次派发被重试 → 新 label 即新尝试，旧尝试证据保留；旧尝试的通道读数不得当作当前结果。
- 协议通道可用但既有 runner 不支持该形态 → 不得为此新建第二 runner；按回退处理并记录，或按 owner 页修订扩展既有 runner（由 plan 阶段裁定）。
- legacy 记录没有通道字段 → 仍可读，按既有 legacy 规则处理，不得改写，也不得据此推断通道。
- 两个并发写者各自产生通道记录 → 必须落在不同路径；派生索引即读即建。
- 协议形态会移除或替换哨兵 + 退出记录的完成判定路径 → 该形态 MUST NOT 被采用，按具名回退处理并记录；通道分类只管辖结构化回传与消息分类的载体（FR-015）。
- 协议通道需要随派发起止的一次性进程或本地套接字 → 仅当它随派发起止、不留跨运行持久状态、且不成为守护进程 / 调度器 / 队列 / 第二状态面时 admissible；探测本身仍 MUST 零副作用且 MUST NOT 占用端口；不满足时按具名回退处理（A-04、FR-021）。
- 既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）声称支持协议面，但探测读数与之不一致 → 以探测读数为准，并具名记录该不一致；声明事实不得单独构成「支持」读数（A-03、FR-011）。

## Requirements *(mandatory)*

### Functional Requirements

#### 通道概念、分类与唯一 owner（US1）

- **FR-001**: 框架 MUST 为 super↔sub 通信定义**通道（channel）**概念，并给出**封闭的通道分类**；分类 MUST 至少能区分「协议通道」与「stdio 通道」两类，新增成员 MUST 走 owner 页修订，MUST NOT 由实现侧自行扩集。
- **FR-002**: 通道分类的成员集与语义 MUST 恰有一个 owner 页；其余位置 MUST 按路径引用，MUST NOT 复制该枚举或复述其语义。
- **FR-003**: 通道选择的判定规则（何时用协议通道、何时回退）MUST 恰有一个 owner，且 MUST 机械可判定——输入为能力读数与派发声明，输出为通道身份与理由；MUST NOT 由执行体自述、执行体类型、模型、工具清单或提示词措辞决定。
- **FR-004**: 通道身份 MUST 作为**附加字段**落在既有载体记录中；MUST NOT 新建第二状态面、第二 registry 或第二存储根，既有记录格式零改动，既有记录仍可读。
- **FR-005**: 协议通道若构成新的回传载体，MUST 修订 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination，并同步其判定引擎的契约测试；MUST NOT 在别处私建第二份载体表或第二份结算副本。
- **FR-006**: 通道维度 MUST NOT 复制既有 owner 的下行七字段、上行五要素、四类消息、结算七值或载体证据表；本特性与后续制品一律按路径引用它们。
- **FR-007**: 若协议通道的形态与该 owner 页 § Zero Second Mechanism 的边界（不新增 transport 等）冲突，MUST 以一次显式、有据的 owner 页修订解决（记录修订理由与影响面），MUST NOT 以「未修订但已实现」的方式绕过。

#### 能力探测（US2）

- **FR-008**: 父方 MUST 在**派发前**确定子代理是否支持协议通道；探测 MUST 确定性、可复现，且 MUST 零副作用——不写工作树、不启动常驻进程、不改变子代理或宿主状态。
- **FR-009**: 探测的输入、判定与失败读法 MUST 恰有一个 owner；每一种失败读法 MUST 有具名结果（至少区分「不支持」与「无法判定」），MUST NOT 以静默默认值代替。
- **FR-010**: 读数「无法判定」MUST 按**保守回退**处理（回退到 stdio 通道并记录理由）；MUST NOT 阻塞派发，MUST NOT 猜测为支持。
- **FR-011**: 探测 MUST NOT 引入跨运行的能力缓存、能力 registry、守护进程或端口占用；能力读数 MUST 只来自确定性探测——既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）只能作为**探测输入或候选面**，MUST NOT 单独构成「支持」读数（A-03）。
- **FR-012**: 探测 MUST 是既有派发前置检查的**附加项**；既有前置检查与派发前自检的判定 MUST 零改动。

#### 优先级、回退与既有判定（US3）

- **FR-013**: 子代理支持协议通道时 MUST 优先使用协议通道；不支持时 MUST 回退到 stdio 通道。
- **FR-014**: 每一次回退 MUST 留下可判定记录——通道身份、具名回退理由与能力读数指针；回退是一次**具名降级**而不是失败，MUST NOT 静默回退。
- **FR-015**: 两条通道 MUST 保持同一完成判定与结算语义：完成哨兵字面量与「最后非空行」判定、watcher 判定与退出码、阶段 deadline、卡死处置、结算值域与每值正证据要求、确认门 MUST 零改动；任何一项改动 MUST 作为一次有据修订记录，并同步其 owner 页与契约测试。通道分类管辖的是**结构化回传与消息分类的载体**；完成判定路径（哨兵字面量 + 最后非空行 + 退出记录）与通道无关，在两条通道下 MUST 同样在场且零改动；会移除或替换该路径的协议形态 MUST NOT 被采用，按具名回退处理（FR-014）。
- **FR-016**: 协议通道 MUST NOT 成为第二套判定：结算值、每值正证据、反应（report / retry / stop）与违例种类 MUST 仍由既有 owner 与既有判定引擎拥有；协议通道只提供载体证据。
- **FR-017**: 上行五要素与四类消息在两条通道下 MUST 语义相同；协议通道 MUST NOT 使未分类进度上行，MUST NOT 绕过显式异常行。
- **FR-018**: 通道选择与回退 MUST NOT 削弱并发义务、报告义务、快速失败注入与重锚定锚点；既有派发注入在两条通道下 MUST 同样物理在场。
- **FR-019**: 协议通道 MUST NOT 改变反嵌套与许可链纪律：派发载荷 MUST NOT 引用驱动/循环技能、MUST NOT 指示加载技能、MUST NOT 含循环逻辑；协议通道 MUST NOT 成为绕过派发前自检的路径。

#### 载体证据、零新增机制与工程纪律（US4）

- **FR-020**: 协议通道下的载体证据 MUST 能被既有判定引擎读取，且证据形态的 owner MUST 仍是既有 owner（runner / 派发配方 / run-agent）；MUST NOT 新增第二个证据目录根。
- **FR-021**: 协议通道 MUST NOT 引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列或第二 ownership 模型；交付形态 MUST 落在提示词、脚本/配方与文档之内——新增功能性脚本受 FR-023 约束，不因「既有脚本」的字面读法被排除（否则 FR-023 为死条款）。随派发起止、不留跨运行持久状态的一次性进程或本地套接字对**通道**不在禁止之列（A-04），对**探测**不在允许之列（探测零副作用且 MUST NOT 占用端口，FR-011）。
- **FR-022**: 记录类数据 MUST 一文一件；任何派生索引 MUST 即读即建；MUST NOT 引入两个并发写者会写同一路径的共享可变状态。
- **FR-023**: 任何新增或修改的功能性脚本 MUST 满足脚本接口契约——`-h` / `--help` / `--version` 零副作用应答，且拒绝未声明选项。
- **FR-024**: 新目录 MUST 有文档化含义并在同一变更中登记；临时数据 MUST 只进受 `.gitignore` 覆盖的受许根。
- **FR-025**: 新名字 MUST 按 Grounded Naming 的来源顺序决定；协议名 MUST 按其官方写法使用（A2A / ACP），MUST NOT 自造变体。

#### 两顶帽子、迁移兼容与范围（US5）

- **FR-026**: 面向所有下游项目的改动 MUST 落在框架源（`skills/` / `shared/` / `scripts/` / `templates/` / `agents/` / `src/`），再经既有 publish → install → `specify init` / `sync-mirrors.py` 流程进入运行时副本；MUST NOT 只改 `.specify/` 实例副本。
- **FR-027**: 既有 runner（`stage-runner.sh` / `run-stage.sh` / `create-team` 的 `dispatch.sh`）与既有线 MUST 在协议通道引入后继续可读可判；既有记录 MUST NOT 被改写，legacy 记录按既有 legacy 规则处理。
- **FR-028**: 本特性 MUST NOT 改阶段链、哨兵字面量、watcher 退出码与确认门；MUST NOT 新建第二 registry、ownership 模型、集成队列、状态面或守护进程。
- **FR-029**: 本特性 MUST NOT 承诺为所有宿主 agent CLI 适配协议通道；未适配的 CLI 保持 stdio 通道，其能力事实只做记录，不做适配承诺。
- **FR-030**: 本规格 MUST 只提出协议调研问题、约束与验收方向；协议的传输层、消息模型、能力发现/agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态，以及映射到本框架 super↔sub 语义时的可表示性与缺口，MUST 落在 plan 阶段的 `research.md`；每条外部事实 MUST 带 URL、发布/更新日期与访问日期，来源冲突 MUST 如实记录，调研方法 owner 为既有 study-online / research 技能。
- **FR-031**: 实现阶段 MUST 按测试优先（先红后绿）进行，且测试唯一入口 MUST 是 `scripts/bash/run-tests.sh`；测试执行效率按既有 owner 的判据处理，MUST NOT 以缩小选择、跳过、宣布 flaky 或重试至绿换取更快。

### 显式排除项（Out of Scope）

- 协议选型与协议事实结论（A2A / ACP 或其它）——属 plan 阶段 `research.md`。
- 为所有宿主 agent CLI（claude / codex / opencode / hermes / copilot 等）适配协议通道——只做事实记录，不做适配承诺。
- 改动阶段链、哨兵字面量、watcher 判定与退出码、阶段 deadline、卡死处置、确认门。
- 新建第二 registry、第二 ownership 模型、集成队列、第二状态面、第二渲染器、调度器、守护进程或常驻服务。
- 重定义 super agent / subagent 角色、角色边、深度、下行七字段、上行五要素、四类消息、结算七值与载体证据表（归 095 owner）。
- 重做派发机制、前置检查或派发配方（归 060 / 061 / 104）；改动 `/speckit.agents` 命令面与 agent 三层分类法（归 023）。
- 跨运行的能力缓存、能力 registry 或任何持久化能力真相。
- 本阶段跑测试（本阶段为文档型阶段，见派发提示词 TEST BUDGET 块）。

### Key Entities *(include if requirement involves data)*

- **Channel（通信通道 / Communication Channel）**: super↔sub 之间承载下行载荷与上行回传的通道形态；属性含通道身份、选择理由、能力读数指针；分类成员集由唯一 owner 页拥有。本词的规范形为「通信通道（Communication Channel）」，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」（`.specify/glossary.md`，特性 068 的打包回传路径）混同；词汇表登记为待办（该文件在本线只读，由 plan 阶段或驱动处置）。
- **Protocol Channel（协议通道）**: 以 agent 间通信协议承载下行/上行的通道形态；具体协议由 plan 阶段调研裁定，候选包含 A2A 与 ACP。
- **stdio Channel（标准流通道）**: 以子进程标准输出/标准错误 + 完成哨兵 + 退出记录承载的既有通道形态；本特性后仍是默认回退形态。
- **Capability Reading（能力读数）**: 派发前对子代理是否支持协议通道的确定性判定结果；属性含读数（支持 / 不支持 / 无法判定）、来源与失败读法。
- **Fallback Record（回退记录）**: 一次回退的具名降级记录；属性含通道身份、具名理由、能力读数指针与派发 label；落在既有载体记录中，不新建存储根。
- **Carrier Evidence（载体证据）**: 既有 owner 页封闭载体表所列的证据；协议通道若构成新载体，须经该 owner 页修订登记。

### Assumptions（对输入中开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 通道分类与选择规则的 owner 页（clarify 2026-12-09 裁定）**：通道分类的成员集与语义、通道选择的判定规则，其唯一 owner 裁定为**既有 `shared/definitions/superagent-definitions.md` 就地扩展**；MUST NOT 新建平行定义页（那会在 super↔sub 语义旁造出第二 owner 面）。若 plan 阶段的调研显示该页无法承载通道维度，解决方式是对**该页**的一次显式有据修订（FR-007），仍 MUST NOT 另建页。探测的宿主面（输入、判定与失败读法的 owner，FR-009）由 plan 在**既有**派发前置检查 / 配置面中选定，MUST NOT 新建 registry 或第二能力面。
- **A-02 本阶段不预设具体协议与探测形态**：协议选型、探测手段与能力事实来源由 plan 阶段调研与实测后裁定；本规格只规定探测的确定性、零副作用与失败读法要求。
- **A-03 「支持」的判定来源（clarify 2026-12-09 收窄）**：读作用户诉求「子代理支持这种通信协议的情况下优先使用通信协议」——「支持」读数**只来自确定性探测**；既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）只能作为**探测输入或候选面**，MUST NOT 单独构成「支持」读数（否则一份陈旧的声明事实就能把派发路由到实际不可用的通道，使 SC-003 的探测确定性判据落空）；子代理自述、CLI 名称与提示词措辞同样不构成依据（FR-003）。收窄理由：原句把「既有 owner 声明的事实」与探测并列为读数来源，与本规格边界表 `061` 行、FR-011 的零缓存要求及 SC-003 的可测量性互相牵制，须在 clarify 阶段定出优先级。
- **A-04 「不引入常驻服务」的读法（clarify 2026-12-09 裁定）**：禁止需要独立生命周期管理的进程、端口或守护。对**通道**：随派发起止、不留跨运行持久状态、且不成为守护进程 / 调度器 / 队列 / 第二状态面的一次性进程或本地套接字**不在禁止之列**；对**探测**：零副作用是硬边界——探测 MUST NOT 占用端口、MUST NOT 启动任何常驻或一次性进程（FR-011）。plan 阶段 MUST 在 `research.md` 中说明所选形态如何满足该边界；不满足时按具名回退处理，不得以「协议通道需要」为由放宽。
- **A-05 既有 stdio 通道形态零改动**：fork / subprocess 承载 + 哨兵 + 退出记录在本特性后仍是默认回退形态，其行为不变。
- **A-06 特性绑定（clarify 2026-12-09 已裁定）**：reuse-first 门已按 § Related Feature 的 Binding basis 表执行——候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描后**保留新建 Feature 122**；索引行与详情文件保持 `Draft`，理由与待办（邻近特性反向交叉引用越出本阶段写域）见该节。
- **A-07 本阶段为文档型阶段**：不跑测试，TEST BUDGET 记 `not-run-docs-only`。
- **A-08 协议通道不改变许可链深度**：SDD 许可链深度 2 与三条禁止仍由既有 owner 拥有，通道维度与深度轴正交。

### 调研问题（plan 阶段 `research.md` 承接；本阶段不落结论）

1. A2A 与 ACP 各自的传输层、消息模型、能力发现 / agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态分别是什么？
2. 每种协议映射到本框架 super↔sub 语义（下行七字段、上行五要素、四类消息、结算七值、载体证据）时的**可表示性与缺口**分别是什么？缺口如何处置（扩展、映射为既有消息类、或判为不可表示而不采用）？
3. 以 `qodercli` 为例：它是否暴露任何协议面（HTTP / JSON-RPC / stdio 协议模式、SDK 入口、插件 / MCP 面）？**能力探测**的确定性方法是什么？不支持时的回退判据是什么？
4. 其它宿主 agent CLI（claude / codex / opencode / hermes / copilot）的协议支持现状如何？（只做事实记录，不做适配承诺。）
5. 所选协议形态如何满足「不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列」的约束？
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
| RS-005 | 既有 super↔sub 协议语义与结算判定面（下行七字段、上行五要素、四类消息、结算七值、载体证据 C1…C6 与只读判定引擎） | signed-contract | Feature 095 的 owner 页（本特性只消费并按需修订，不重定义） | 该 owner 页与 `scripts/python/role-edge-check.py` 在位（2026-12-09 实测）；本特性不改其结算值域与判定动作集 | `shared/definitions/superagent-definitions.md` | 两条通道各一次结算的读数逐值一致，且引擎动作集、退出码与违例种类零新增（SC-005） | FR-005, FR-006, FR-016, FR-017, FR-020 | EP-003, EP-004 |
| RS-006 | 既有完成判定与监听语义（完成哨兵字面量与「最后非空行」判定、watcher 判定状态机与退出码、阶段 deadline、卡死处置） | signed-contract | 驱动侧 owner（本特性只消费、零改动） | 该 owner 页在位（2026-12-09 实测）；本特性不改哨兵字面量与退出码集合 | `skills/external/sdd-loop-driver/references/watch-model.md` | 哨兵字面量、watcher 判定表与退出码集合、阶段 deadline 与确认门的变更前后 diff 为空（SC-006） | FR-015, FR-028 | EP-003 |
| RS-007 | 通道概念、封闭通道分类、通道选择判定规则的唯一 owner 页，以及落在既有载体记录中的通道身份附加字段 | in-scope | 本特性 | 不适用（仓内实现；owner 页由 plan 阶段按 A-01 指定） | — | 全仓定义性正文计数为 1 且其余位置为路径引用，通道身份与选择理由字段非空可解析（SC-001、SC-002） | FR-001, FR-002, FR-003, FR-004 | EP-007 |
| RS-008 | 派发前的确定性、零副作用能力探测及其具名失败读法（支持 / 不支持 / 无法判定） | in-scope | 本特性 | 不适用（仓内实现；探测形态由 plan 阶段按 A-02 裁定） | — | 同一 CLI 与同一输入连续 ≥3 次探测的输出与退出码逐字节相同，且探测前后 `git status --porcelain` 为空（SC-003） | FR-008, FR-009, FR-010, FR-011, FR-012 | EP-001, EP-002, EP-006 |
| RS-009 | 协议优先 + 具名回退的判定链与回退记录（通道身份、具名理由、能力读数指针） | in-scope | 本特性 | 不适用（仓内实现） | — | 能力夹具矩阵逐格的通道与理由一致且非空，缺失理由记录计数为 0（SC-004） | FR-013, FR-014 | EP-001, EP-007 |
| RS-010 | 通道维度在既有派发面与工程纪律上的接线（提示词、既有脚本与配方、文档；零新增机制；两顶帽子） | in-scope | 本特性（接线）与框架既有分发机制 | 不适用（复用既有机制，零新增 store、运行时目录与扫描器） | — | 变更集结构审计的成员集计数全为 0（SC-007）、镜像一致性检查通过（SC-010）、逐脚本接口读数成立（SC-011） | FR-018, FR-021, FR-022, FR-024, FR-025, FR-026 | EP-005, EP-006 |

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 目标子代理 CLI（以 `qodercli` 为例）是否暴露协议面在本阶段未探测；能力读数、探测手段与回退判据只能来自 plan 阶段的调研与实测 | 本规格「现状锚点」末条（2026-12-09 未探测）；FR-030 与调研问题 3 | unverified | — |
| EP-002 | 本仓不存在任何协议面：`A2A` / `ACP` / `Agent2Agent` / `Agent Client Protocol` 在 `docs/`、`shared/`、`skills/` 及其 `.specify/` 运行时副本中的检索命中数为 0，协议通道是新增概念而非既有能力的接线 | 本规格「现状锚点」的实测条目（2026-12-09，可复算） | verified | — |
| EP-003 | 既有 super↔sub 协议语义与结算 owner 页、子代理侧 owner 页、只读判定引擎与 watcher 完成判定模型在本仓在位，通道维度可叠加而不改动其判定 | `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`scripts/python/role-edge-check.py`、`skills/external/sdd-loop-driver/references/watch-model.md` 在位（2026-12-09 实测） | verified | — |
| EP-004 | 协议通道若构成新的回传载体，其登记必须经 `shared/definitions/superagent-definitions.md` § Carrier Evidence 与 § Termination 的一次 owner 页修订，且不得违反该页 § Zero Second Mechanism 的「不新增 transport」边界；本阶段未裁定协议形态是否触发该修订 | FR-005、FR-007、A-01 与调研问题 6 | unverified | — |
| EP-005 | 所选协议形态能满足「不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列」的约束（随派发起止、不留跨运行持久状态的一次性交互不在禁止之列） | FR-021、A-04 与调研问题 5 | unverified | — |
| EP-006 | 既有派发前置检查与派发前自检可附加一项零副作用探测而不改动其判定，且探测不引入跨运行能力缓存、能力 registry 或端口占用 | FR-011、FR-012；既有前置检查与配方真源归 060 / 061 | unverified | — |
| EP-007 | 通道身份与回退记录可作为附加字段落在既有载体记录中，不新建第二状态面、第二 registry 或第二存储根，既有记录格式零改动且仍可读 | FR-004、FR-022 与 Edge Cases「legacy 记录没有通道字段」 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格「边界：与既有特性的关系」列出的 `023` / `060` / `061` / `095` / `104`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 通道概念与分类恰有一个 owner：对通道分类的规范性定义正文做全仓检索，定义性正文计数为 1，其余出现位置均为路径引用（判据：计数 = 1 且无第二份枚举；证据指针：检索命令与其输出） **Path**: final
- **SC-002**: 通道选择可判定：任取一条本特性引入后产生的派发记录，通道身份与选择理由字段非空、可解析，且理由指向可解析的能力读数（判据：三字段均非空且可解析；证据指针：该派发的既有载体记录路径） **Path**: final
- **SC-003**: 能力探测确定且零副作用：对同一子代理 CLI 与同一探测输入连续探测 ≥3 次，输出与退出码逐字节相同，且探测前后工作树无新增或改动文件（判据：三次读数逐字节相同 + `git status --porcelain` 探测前后均为空；证据指针：探测命令、三次输出、探测前后工作树读数） **Path**: final
- **SC-004**: 协议优先与回退可判定且零静默：在「支持 / 不支持 / 无法判定」× 派发声明的夹具矩阵中，每格选中的通道与记录的理由字段一致且非空，且不存在「通道为 stdio 且理由字段缺失」的记录（判据：逐格通道与理由一致 + 缺失理由记录计数 = 0；证据指针：夹具矩阵的逐格读数记录） **Path**: final
- **SC-005**: 两条通道下完成判定与结算语义同一：同一夹具在两条通道下各执行一次结算，得到的结算值与所需正证据类型逐值一致，且判定引擎的动作集、退出码与违例种类集合零新增（判据：两条通道结算读数逐值一致 + 引擎契约读数零新增；证据指针：两条通道的结算读数与引擎 `--help` 输出） **Path**: final
- **SC-006**: 既有判定纪律零改动：哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、卡死处置与确认门在变更前后的读数差异为空（判据：逐项 diff 为空；证据指针：变更前后读数） **Path**: final
- **SC-007**: 零新增机制：变更集不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列或第二 ownership 模型（判据：变更集结构审计中该成员集计数全为 0；证据指针：变更集文件清单与审计读数） **Path**: final
- **SC-008**: 新载体只落 owner 页：若引入新回传载体，载体表与结算契约的修订只出现在 `shared/definitions/superagent-definitions.md`，全仓无第二份载体表或第二份结算副本，且其判定引擎契约测试同步（判据：副本计数 = 0 + 契约测试通过；证据指针：检索计数与契约测试输出） **Path**: supporting
- **SC-009**: 迁移与兼容：既有 runner 与既有线的完成判定读数与变更前一致，既有记录与 legacy 记录的 `git diff` 为空（判据：判定读数一致 + diff 为空；证据指针：读数与 diff 输出） **Path**: supporting
- **SC-010**: 两顶帽子：变更集内 `.specify/` 运行时副本的改动均有对应框架源改动或由既有同步命令产生，且镜像一致性检查通过（判据：无「只改运行时副本」的改动 + 同步检查通过；证据指针：变更集清单与同步检查读数） **Path**: supporting
- **SC-011**: 脚本接口契约：每个新增或修改的功能性脚本的 `--help` / `--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒（判据：逐脚本读数满足两项；证据指针：逐脚本命令与退出码记录） **Path**: supporting
- **SC-012**: 实现按测试优先且经唯一入口：新增或修改行为的测试在实现前为红、实现后为绿，且测试运行的唯一入口为 `scripts/bash/run-tests.sh`（判据：红/绿读数齐备 + 运行命令经 runner；证据指针：红/绿读数与 runner 命令记录） **Path**: supporting
- **SC-013**: 调研问题被完整承接且证据齐备：plan 阶段 `research.md` 的问题集合与本规格「调研问题」逐条对应，且每条外部事实带 URL、发布/更新日期与访问日期，来源冲突如实记录（判据：问题逐条可对应 + 事实三元组齐备；证据指针：本规格问题清单与 `research.md`） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 全仓检索通道分类定义性正文的命令与其输出，实现后一次性采集。
- **SC-002 Source**: 本特性引入后产生的派发记录（既有载体记录路径）逐条读取，实现后一次性采集。
- **SC-003 Source**: 探测命令、≥3 次输出与退出码、探测前后 `git status --porcelain` 读数，实现后一次性采集。
- **SC-004 Source**: 能力夹具矩阵的逐格通道与理由读数记录，实现后一次性采集。
- **SC-005 Source**: 两条通道各一次结算的读数，加上判定引擎 `--help` 与契约读数，实现后一次性采集。
- **SC-006 Source**: 变更前后对哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、确认门的逐项读数比对。
- **SC-007 Source**: 变更集文件清单与结构审计读数（常驻服务 / 守护 / 调度器 / 第二 registry / 第二状态面 / 队列 / 第二 ownership 计数）。
- **SC-008 Source**: 载体表与结算副本的全仓检索计数，加上判定引擎契约测试输出。
- **SC-009 Source**: 既有 runner 的完成判定读数与既有记录的 `git diff` 输出。
- **SC-010 Source**: 变更集清单与镜像同步检查读数。
- **SC-011 Source**: 逐脚本的 `--help` / `--version` / 未声明选项三项读数。
- **SC-012 Source**: 实现前红读数、实现后绿读数与 `scripts/bash/run-tests.sh` 运行命令记录。
- **SC-013 Source**: 本规格「调研问题」清单与 plan 阶段 `research.md` 的逐条对照。

## Clarifications

### Session 2026-12-09（无人值守 requirements 阶段，自行裁决并记录）

- Q: 通道分类的 owner 页是哪一页？ → A: 本阶段只裁决「恰有一个 owner」，不指定具体页（A-01）；plan 阶段优先在既有 `shared/definitions/superagent-definitions.md` 内扩展，避免第二 owner。
- Q: 采用哪个协议（A2A / ACP / 其它）？ → A: 本阶段不落结论（A-02、FR-030）；协议选型与协议事实属 plan 阶段 `research.md`。
- Q: 「支持协议通道」由谁判定？ → A: 只由确定性探测或既有 owner 声明的事实判定；子代理自述、CLI 名称与提示词措辞都不构成依据（A-03、FR-003）。
- Q: 探测失败怎么读？ → A: 至少区分「不支持」与「无法判定」两种具名读法；「无法判定」按保守回退处理，不阻塞派发、不猜测为支持（FR-009、FR-010）。
- Q: 回退算失败吗？ → A: 不算。回退是一次具名降级，必须留下通道身份、具名理由与能力读数指针；零静默回退（FR-014）。
- Q: 协议通道是否允许引入一个本地服务进程？ → A: 不允许常驻服务、守护进程、调度器、第二 registry、第二状态面与集成队列（FR-021）；随派发起止、不留跨运行持久状态的一次性交互不在禁止之列，但 plan 阶段须说明所选形态如何满足该约束（A-04）。
- Q: 特性绑定如何处理？ → A: 按派发简报建立 Feature 122（索引行 + 详情文件，状态 `Draft`）；`/speckit.clarify` MUST 按 reuse-first 门重新扫描候选（至少 095、019）并裁定保留或改绑（A-06）。

### Session 2026-12-09（无人值守 clarify 阶段，Mode A，自行裁决并记录）

- Q: 特性绑定保留新建 122 还是改绑既有 Feature？ → A: **保留新建 Feature 122**。候选 `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` 逐条扫描（读数与理由见 § Related Feature 的 Binding basis 表）；无候选以「super↔sub 通信通道」为范围，`095` 唯一吸收的切片 `106` 是其自身 owner 页的结算契约细化、不新增 owner 页与机制，本特性超出切片形态且 `095` 距终态 `Sealed` 仅一步。索引行与详情文件保持 `Draft`；邻近特性详情文件的反向交叉引用越出本阶段写域，记为待办（A-06）。
- Q: 通道分类与通道选择规则的唯一 owner 页是哪一页（A-01）？ → A: **既有 `shared/definitions/superagent-definitions.md` 就地扩展**；MUST NOT 新建平行定义页。若调研显示该页无法承载通道维度，解决方式是对该页的一次显式有据修订（FR-007），仍不另建页。探测的宿主面由 plan 在既有派发前置检查 / 配置面中选定，不新建 registry（A-01）。
- Q: 协议通道与既有完成判定路径（哨兵 + 最后非空行 + 退出记录）是什么关系？ → A: 通道分类只管辖**结构化回传与消息分类的载体**；完成判定路径与通道无关，在两条通道下 MUST 同样在场且零改动。会移除或替换该路径的协议形态 MUST NOT 被采用，按具名回退处理——否则 SC-006 的「变更前后读数差异为空」不可判定（FR-015 与新增 Edge Case）。
- Q: 「支持」读数能否来自既有 owner 声明的能力事实（如 `061` 的 CLI 能力矩阵）？ → A: **不能单独构成读数**。读数只来自确定性探测；声明事实只能作为探测输入或候选面，与探测读数不一致时以探测为准并具名记录。理由：原句把声明事实与探测并列，会让陈旧声明把派发路由到实际不可用的通道，并使 SC-003 的探测确定性判据落空；据此收窄 A-03、FR-011 并修正边界表 `061` 行。
- Q: 「不引入常驻服务」与 FR-021「交付形态落在既有脚本/配方与文档之内」的边界在哪里（A-04）？ → A: 新增功能性脚本受 FR-023 约束、属 admissible 交付形态（否则 FR-023 为死条款）；随派发起止、不留跨运行持久状态、且不成为守护进程 / 调度器 / 队列 / 第二状态面的一次性进程或本地套接字对**通道** admissible，对**探测**不 admissible（探测零副作用、MUST NOT 占用端口）。不满足时按具名回退处理，plan MUST 在 `research.md` 说明所选形态如何满足该边界（FR-021 与新增 Edge Case）。
- （非提问的规范化动作）术语：本规格的「通道」规范形为**通信通道（Communication Channel）**，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」（特性 068）混同；`.specify/glossary.md` 在本线只读，词汇表登记记为待办。
