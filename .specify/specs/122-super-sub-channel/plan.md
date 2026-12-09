# Implementation Plan: 122-super-sub-channel

**Branch**: `122-super-sub-channel` | **Date**: 2026-12-09 | **Spec**: `.specify/specs/122-super-sub-channel/requirements.md`
**Requirement → Feature**: `122-super-sub-channel` → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Input**: Specification from `.specify/specs/122-super-sub-channel/requirements.md`（31 FR / 13 SC）

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

## Summary

在既有 super↔sub 通信之上叠加一个**通道维度**：定义通道概念与封闭二值分类（`protocol` / `stdio`）、给出机械可判定的通道选择规则、规定派发前的确定性零副作用能力探测、规定「支持则协议优先、不支持则具名回退」的判定链与回退记录，并要求两条通道下完成判定、结算语义、载体证据、上行五要素与四类消息保持同一语义。

**本特性不实现任何协议承载。** 通道维度交付的是分类、选择规则、探测与具名回退。理由是实测与调研共同给出的：`qodercli` 1.1.108 确实暴露一个 ACP v1 服务端面（隐藏标志 `--acp`，JSON-RPC over stdio），但 ACP v1 规范规定的唯一传输是 stdio 且 agent 的 stdout 被协议独占——采用它会**替换**完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）；A2A 规范要求 HTTP(S) 与 `/.well-known/agent-card.json` 发现 URI，承载它需要绑定端口。两者都不落在唯一可采纳的载体形态（随派发起止的本地套接字 / fd 对）上。因此探测读数是**具名的载体不可采纳**，而不是「没有协议面」。

**探测形态**：对解析到的可执行文件做一次确定性**静态标记扫描**（零进程、零端口、零写入、零会话）。这条形态由实测决定——`qodercli` 的 `--acp` **不出现在 `--help` 中**，任何基于声明面读取的探测都会把它误判为「未声明协议面」。

**零新增机制**：不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列或第二 ownership 模型；不引入新的回传载体，因此 owner 页的 § Carrier Evidence 与 § Termination 零改动，`scripts/python/role-edge-check.py` 与其契约测试零改动。

## Technical Context

**Language/Version**: Python >= 3.8（标准库 only，与既有只读判定引擎一致）；POSIX `bash`（既有 runner）
**Primary Dependencies**: 无新增第三方依赖（`pyproject.toml` 既有 `requires-python = ">=3.8"`）
**Storage**: 无新存储根。通道字段是既有 attempt / sidecar 记录上的**附加字段**；探测记录是既有派发日志目录下的**逐件文件** `<label>.channel-probe.json`
**Testing**: `pytest`，唯一入口 `scripts/bash/run-tests.sh`
**Target Platform**: Linux（本仓与下游项目的宿主环境）
**Project Type**: 框架工具包（code generator / skill + script framework）；改动落在 `shared/`、`skills/`、`scripts/`、`docs/`
**Performance Goals**: 探测必须有界——扫描时间上界是探测脚本的一个声明常量；超出即 `undetermined` / `surface-timeout`。除此之外本特性不引入性能目标
**Constraints**: 零新增机制；探测零副作用且不占用端口；完成判定路径、watcher 判定与退出码、阶段 deadline、确认门零改动；两顶帽子（框架源改动 + 既有同步流程）
**Scale/Scope**: 9 个共享交付根文件（1 个新建脚本 + 8 处修改）、6 个契约测试模块 + 1 个集成测试 + 1 组夹具

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance**（rendered from `.specify/constitution.md`，按出现顺序逐条派生）:

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证的 `requirements.md`（31 FR / 13 SC）派生；`contracts/` 六份契约逐条挂 FR；`feature-ref.md` 声明交付面 |
| II | Feature-Centric Development | ✅ Pass | Feature 122 索引行与详情文件在位；本阶段 `Draft → Planned`，`Implemented` 迁移留给 `/speckit.implement` |
| III | Intent-Driven Development | ✅ Pass | 用户诉求「支持协议则优先协议、不支持则回退 stdio」落到 `contracts/channel-selection.contract.md` C-035 / C-036；实测读数证明回退是具名的而非静默的 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | `contracts/engineering-discipline.contract.md` C-066 要求先红后绿且唯一入口为 `scripts/bash/run-tests.sh`；六个契约测试模块的追溯表已在契约内 |
| V | AI Agent Integration Standards | ✅ Pass | 通道字段落在既有 attempt 记录的附加字段上，不改既有注入；`contracts/channel-selection.contract.md` C-042 / C-043 保证既有派发注入与反嵌套纪律在两条通道下同样在场 |
| VI | Continuous Quality & Observability | ✅ Pass | 每一次回退留下通道身份、具名理由与能力读数指针（C-036 / C-037）；探测记录一文一件（C-057） |
| VII | Specification-Plan-Task-Implementation Workflow（Workflow Gates (NON-NEGOTIABLE)） | ✅ Pass | 本阶段只落 plan 产物集，不写实现代码、不落 `tasks.md`；阶段链顺序不变 |
| VIII | Code as the Single Source of Truth | ✅ Pass | 判定规则与读数域的唯一 owner 是 owner 页的通道节；`contracts/channel-owner.contract.md` C-001 要求定义性正文全仓计数为 1 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | **不实现任何协议承载**（T-001）；`local-socket-protocol` 是保留形态，当前无协议映射到它，不为它预建机制 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 不新建 `docs/` 页面；在既有 `docs/reference/agents/design.md` 追加按指针的说明段；不新增导航项 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 本线自身的派发在通道维度引入后仍走 stdio 通道并留下具名回退记录；`quickstart.md` 场景 1 给出本线的预期读数 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 探测是**一个**只读脚本 `scripts/python/channel-probe.py`；不新建第二 runner、不新建第二能力面、不改 061 的能力矩阵 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 通道维度把「父方无法在派发前知道子代理是否支持结构化通道，只能事后从失败中回退」这一实测缺口变成派发前的确定性读数 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 通道分类、选择规则、读数与理由域、协议面描述符集与载体形态表都只有 owner 页一处；本 plan 与全部制品按路径引用，不复制下行七字段、上行五要素、四类消息、结算七值与载体证据表（C-012 / C-050） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | `quickstart.md` 四个场景用「走哪条通道、为什么、证据在哪」组织；读数区分「没有协议面 / 载体与完成判定路径冲突 / 需要端口 / 无法判定」四种具名情形 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 探测的每一种结果都有具名读法（C-008 / C-024）；`undetermined` 保守回退但不阻塞派发；选择与实际不符必须具名披露（C-039） |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 不创建新运行时目录或新顶层目录；探测记录落既有派发日志目录（C-059） |
| XVIII | Grounded Naming | ✅ Pass | 通道成员 `protocol` / `stdio`、读数三值、理由集取自本规格 Key Entities 与 owner 页；协议名按官方写法 A2A / ACP（C-060） |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 通道身份与理由是既有载体记录上的**附加字段**，读者在原有记录位置即可看到；不新增用户必须先学会的第二信息维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 测试执行方式由 runner 决定，本特性不改 runner 默认值与参数；`contracts/engineering-discipline.contract.md` C-066 禁止以缩小选择、跳过、宣布 flaky 或重试至绿换取更快 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | `scripts/python/channel-probe.py` 满足 `-h` / `--help` / `--version` 零副作用应答并拒绝未声明选项（C-033） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在 T0/T1 重读锚点；派发面注入的重锚定锚点摘要在两条通道下同样物理在场（C-042） |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本阶段不产实现代码；契约与测试的评审由后续 review 阶段承接 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | `channel-probe.py` 是机器面（`internal`）：以机器可解析形态输出读数与理由，退出码只区分「探测完成」与「参数/环境错误」，不用退出码承载读数（C-034） |

**Gates Status**: ✅ All gates pass — 无 Fail 行，无 Partial 行。

**Re-check after Phase 1**: 2026-12-09 — 设计产物（`data-model.md`、`contracts/` 六份、`quickstart.md`、`feature-ref.md`、`research.md`）落盘后复跑本表：24 行全部维持 ✅ Pass。复检要点：① C-009 的两张封闭表与 `research.md` 的协议事实一致（`acp` → stdio、`a2a` → HTTP 端口）；② C-013 / C-045…C-048 的「零改动」在实现入口可测；③ C-063 与 C-070 两条「不新增 instructions 常驻节」「确认门扫描零新增命中」有实测基线（见 § Fact Impact Sweep）。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 通道维度落地，协议承载不落地

- **decision**: 本特性交付通道分类、选择规则、探测与具名回退，不实现任何协议承载。
- **antithesis**: 实现一个 ACP 或 A2A 承载（父方客户端 + 随派发起止的子方端点），把协议通道真正跑通；当目标 CLI 暴露可采纳载体形态、或框架愿意为协议面承担一个适配层与一次 owner 页修订时它更优——用户「优先使用通信协议」的诉求会被实际兑现，而不只是被判定与回退。
- **binding_constraints**:
  - pole_a: 协议承载 MUST NOT 引入常驻服务、守护进程、调度器、第二 registry、第二状态面或集成队列，且会移除或替换完成判定路径的形态 MUST NOT 被采用（FR-015、FR-021）。
  - pole_b: 用户的核心诉求是「子代理支持协议时优先使用协议」，一个在真实运行中永远选不到协议通道的特性在诉求上不完整。
- **discriminating_evidence**: 对本机 `qodercli` 1.1.108 与 `research.md` Q4 记录的其它宿主 agent CLI，逐个检查其协议面的规范载体是否落在唯一可采纳形态（随派发起止、不留跨运行持久状态、不占用标准流、不绑定端口的本地套接字 / fd 对）上；结果二值：存在 / 不存在。实测读数：`qodercli --acp` 是 ACP v1 over stdio（stdout 被协议独占）；`opencode acp`、`hermes acp`、`copilot --acp` 同为 ACP over stdio；`codex app-server` 是双向 JSON-RPC over stdio；A2A 需 HTTP(S) 与 well-known URI。**不存在**。
- **expected_sacrifice**: SC-004 Source ↓ 「支持」格在真实 CLI 上不可达，协议通道在真实运行中的端到端证据缺席，直到出现第一个暴露可采纳载体的 CLI；该格的判定由夹具矩阵在选择规则层（读数作为直接输入）承载。
- **revision_trigger**: 出现第一个声明 `local-socket-protocol` 载体形态的宿主 agent CLI（或 ACP 的非 stdio 传输从 RFD 进入规范）→ 重开，履行 FR-005 / FR-007 的 owner 页修订并实现承载。

### T-002 — 探测用可执行文件的静态标记扫描，而不是声明面读取或握手

- **decision**: 探测对解析到的可执行文件做一次确定性静态标记扫描（零进程、零端口、零写入、零会话），按 owner 页的合取标记集与载体形态表判定。
- **antithesis**: 握手探测——以候选标志启动目标 CLI 的协议端点，发送一次 `initialize` 并读回响应；当目标 CLI 的协议面只能通过实际握手确认（例如标记被混淆、协议面由运行时插件提供、或同一二进制内含多套协议实现）时它更优——它测的是真实可用性，不是字节里的字符串。
- **binding_constraints**:
  - pole_a: 探测 MUST 零副作用，MUST NOT 启动任何进程（常驻或一次性），MUST NOT 占用端口，MUST NOT 启动协议端点或建立会话（FR-008、FR-011、A-04）。
  - pole_b: 读数 MUST 反映目标 CLI 当下是否真的暴露协议面；本机实测显示 `qodercli` 1.1.108 的 `--acp` 不出现在 `--help` 中，声明面读取会把它误判为「未声明协议面」。
- **discriminating_evidence**: 对本机 `qodercli` 1.1.108 分别跑「声明面读取」与「静态标记扫描」，看哪一个报告出 ACP 协议面；结果二值：静态扫描报告出 / 两者都报告不出。实测：`--help` 全文 grep `acp` 命中 0；静态扫描命中 `session/prompt`(2)、`session/new`(4)、`agentCapabilities`(3)、`authMethods`(3)、`--acp`(3)。
- **expected_sacrifice**: SC-003 Source ↓ 探测读数从「真实握手可用性」降为「可执行文件中协议标记的存在性」；一个把协议实现放在运行时插件里、二进制中无标记的 CLI 会被读成 `no-protocol-surface-declared`（假阴性）；假阳性方向是安全的——合取标记集命中但形态表无行时读数为 `undetermined`，按保守回退处理。
- **revision_trigger**: 出现一次「静态扫描读数为 `unsupported` 但实际握手成功」的实测记录 → 重开，改为握手探测，并把 A-04 的进程边界作为一次显式有据修订处理。

### T-003 — 探测记录落既有派发日志目录的逐件文件，attempt 记录只带指针

- **decision**: 探测记录作为独立逐件文件 `<label>.channel-probe.json` 落在既有派发日志目录下，attempt 记录只带一个指向它的指针字段 `capability_probe_ref`。
- **antithesis**: 把探测读数与理由直接内联进 attempt 记录的附加字段，不产生第二个文件；当派发日志目录的清理策略只覆盖 attempt / status / log 四件套时它更优——记录不会被清理策略漏掉，attempt 记录自足。
- **binding_constraints**:
  - pole_a: 记录类数据 MUST 一文一件，且两个并发写者 MUST NOT 写同一路径（FR-022、并发开发安全）。
  - pole_b: 通道身份与理由 MUST 作为附加字段落在既有载体记录中，MUST NOT 新建第二状态面或第二存储根（FR-004）。
- **discriminating_evidence**: 模拟两个并发写者各自对不同 label 探测一次，检查两者写出的路径集合是否相交；结果二值：不相交 / 相交。
- **expected_sacrifice**: SC-002 Source ↓ 「理由指向可解析的能力读数」从单记录内联变成跨文件指针解析，读者需多读一个文件；attempt 记录因此不是自足的。
- **revision_trigger**: 出现一次因派发日志目录清理策略漏掉 `.channel-probe.json` 而使 `capability_probe_ref` 悬空的记录 → 重开，改为内联读数与理由。

### T-004 — 不新增 instructions 常驻节，通道维度只经 owner 页 + 派发前置检查 + 派发面可达

- **decision**: 不修改 instructions 模板，不新增常驻节。
- **antithesis**: 在 instructions 模板新增一个「通信通道」常驻节，让每个下游项目的 agent 都能看到通道维度；当通道选择成为高频误判来源、且 owner 页与派发面不足以让执行体在派发前想起探测时它更优。
- **binding_constraints**:
  - pole_a: instructions 模板的 `## Super Agent (相对逻辑角色)` 指针节有 600 B 上限且 MUST NOT 带表格或子标题（既有契约测试拥有），新增常驻节会挤压既有预算。
  - pole_b: 通道维度若只存在于 owner 页与派发面，一个没读 owner 页的执行体可能跳过探测。
- **discriminating_evidence**: 在实现后跑既有 instructions 预算契约测试与镜像检查，看新增节是否把 live 文件推过生成器预算；结果二值：推过 / 未推过。
- **expected_sacrifice**: SC-010 Source ↓ 两顶帽子读数范围缩小（instructions 侧零改动），通道维度的可达性依赖派发前置检查与派发面的接线。
- **revision_trigger**: 出现 ≥2 次「派发记录缺少通道字段」的实测缺口 → 重开，改为在 instructions 模板新增一个不超预算的指针行。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/122-super-sub-channel/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — A2A / ACP 协议事实、可表示性与缺口、宿主 CLI 面、本机实测
├── data-model.md        # Phase 1 output — E-1 Channel / E-2 CapabilityReading / E-3 ChannelSelection / E-4 ProbeRecord
├── quickstart.md        # Phase 1 output — 四个可判定场景
├── contracts/           # Phase 1 output — 六份契约（channel-owner / capability-probe / channel-selection / carrier-and-settlement / engineering-discipline / research）
├── feature-ref.md       # Phase 1 output — 共享交付根声明与跨特性边界
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/                  # 通道语义的唯一 owner（就地扩展，不新建平行定义页）
skills/internal/run-agent/           # 派发面：通道选择、探测调用与记录（按指针，不复制判据）
skills/internal/create-team/         # 团队座位派发：通道附加字段写入既有 attempt 记录
skills/external/sdd-loop-driver/     # 驱动阶段派发：通道附加字段写入既有 sidecar / attempt 记录 + 命令配方
scripts/python/                      # 新增只读探测脚本 channel-probe.py（唯一新建文件）
docs/reference/agents/               # 用户面说明（追加按指针的说明段，不新建页面）
tests/                               # 契约测试、集成测试与夹具（无镜像、无分发义务）
```

**Structure Decision**: 本特性落在既有框架源树的五处既有目录上，**唯一新建的源文件**是 `scripts/python/channel-probe.py`。不新建任何顶层目录、不新建任何运行时目录、不新建平行定义页。`shared/definitions/superagent-definitions.md` 就地扩展（A-01），不新建第二 owner 页。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/122-super-sub-channel/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/122-super-sub-channel/research.md` | standard-spec-stage | create | Phase 0 协议调研 |
| `.specify/specs/122-super-sub-channel/data-model.md` | standard-spec-stage | create | E-1…E-4 记录形态 |
| `.specify/specs/122-super-sub-channel/quickstart.md` | standard-spec-stage | create | 四个场景 |
| `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md` | standard-spec-stage | create | C-001…C-019 |
| `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md` | standard-spec-stage | create | C-020…C-034 |
| `.specify/specs/122-super-sub-channel/contracts/channel-selection.contract.md` | standard-spec-stage | create | C-035…C-044 |
| `.specify/specs/122-super-sub-channel/contracts/carrier-and-settlement.contract.md` | standard-spec-stage | create | C-045…C-054 |
| `.specify/specs/122-super-sub-channel/contracts/engineering-discipline.contract.md` | standard-spec-stage | create | C-055…C-070 |
| `.specify/specs/122-super-sub-channel/contracts/research.contract.md` | standard-spec-stage | create | C-071…C-079 |
| `.specify/specs/122-super-sub-channel/feature-ref.md` | standard-spec-stage | create | 共享交付根声明 |
| `.specify/specs/122-super-sub-channel/requirements.md` | standard-spec-stage | modify | 本阶段只读；plan 不改 FR/SC 语义 |
| `shared/definitions/superagent-definitions.md` | feature-delivery | modify | 新增 `## Communication Channel (通信通道)` 一节 + preamble 一句 |
| `shared/definitions/subagent-definitions.md` | feature-delivery | modify | 恰一条指向通道节的指针行 |
| `scripts/python/channel-probe.py` | feature-delivery | create | 唯一新建源文件；只读；满足脚本接口契约 |
| `skills/internal/run-agent/SKILL.md` | feature-delivery | modify | 派发面通道选择与探测调用（按指针） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | feature-delivery | modify | 探测的派发前宿主面（附加段；五族表零改动） |
| `skills/internal/create-team/scripts/dispatch.sh` | feature-delivery | modify | 通道附加字段写入既有 attempt 记录 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | feature-delivery | modify | 通道附加字段写入既有 sidecar / attempt 记录 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | 探测与通道记录的命令配方（按指针） |
| `docs/reference/agents/design.md` | feature-delivery | modify | 通道维度的用户面说明（按指针） |
| `tests/contract/test_communication_channel.py` | pinned-test | create | owner 页通道节与指针面 |
| `tests/contract/test_channel_probe.py` | pinned-test | create | 探测确定性、零副作用、阶梯与脚本接口 |
| `tests/contract/test_channel_selection.py` | pinned-test | create | 六格夹具矩阵与零静默回退 |
| `tests/contract/test_carrier_and_settlement.py` | pinned-test | create | 载体表 / 结算 / 引擎零改动 |
| `tests/contract/test_channel_engineering.py` | pinned-test | create | 零新增机制、镜像、目录、命名、并发写者 |
| `tests/contract/test_research_artifact.py` | pinned-test | create | research.md 的结构与三元组 |
| `tests/integration/test_channel_fresh_init.py` | pinned-test | create | 新建项目经 `specify init` 获得通道节 |
| `tests/fixtures/channel/` | pinned-test | create | 夹具可执行文件（各载体形态与各失败读法） |
| `.specify/features/122-super-sub-channel.md` | lifecycle-target | modify | `Draft → Planned` + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 索引行状态与 Last Updated |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/superagent-definitions.md` | `.specify/shared/definitions/superagent-definitions.md` | `scripts/python/sync-mirrors.py` 的 pair `shared`；`diff -q` 于本次触及的镜像对，判据为「无**新增**漂移」——基线漂移 MUST 在编辑前实测并记录 |
| `shared/definitions/subagent-definitions.md` | `.specify/shared/definitions/subagent-definitions.md` | 同上 |
| `scripts/python/channel-probe.py` | `.specify/scripts/python/channel-probe.py` | 同上（pair `scripts`，strict） |
| `skills/internal/run-agent/SKILL.md` | `.specify/skills/internal/run-agent/SKILL.md` | 同上（pair `skills/internal`） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | `.specify/skills/internal/run-agent/references/dispatch-preflight.md` | 同上 |
| `skills/internal/create-team/scripts/dispatch.sh` | `.specify/skills/internal/create-team/scripts/dispatch.sh` | 同上 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh` | 同上（pair `skills/external`） |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | 同上 |
| `docs/reference/agents/design.md` | — | 无镜像（`docs/` 不随框架分发） |
| `tests/`、`.specify/specs/122-super-sub-channel/test-evidence/` | — | 无镜像 / 无分发义务 |

`templates/instructions-template.md` 与 `.specify/instructions.md` **不在本变更集内**。`.specify/templates/commands/` 已 RETIRED；本特性不触及任何命令模板，因此不涉及 `regen-command-copies.py` 的 per-tool 副本扇出。

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/` record-shape contract and `data-model.md` E-1…E-4 refine the per-fact and per-hit field sets. Do not define a second shape.

**Scope**: `tests/` — 每条事实记录其命令实际施加的过滤器（`--include=*.py` 或显式文件路径）。
**Reading**: no affected hits（10 条事实类，全部命中均分类为 `coincidental`；零条 `affected`）

### F1 — token: 通道附加字段的字面量（`channel_reason` / `capability_reading` / `channel_preference` / `capability_probe_ref`）

- **pattern**: `'channel_reason|capability_reading|channel_preference|capability_probe_ref'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'channel_reason|capability_reading|channel_preference|capability_probe_ref' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数：这四个字面量在测试树中不存在，因此引入它们不改动任何既有断言。

### F2 — token: 探测脚本名（`channel-probe` / `channel_probe`）

- **pattern**: `'channel-probe|channel_probe'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'channel-probe|channel_probe' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F3 — token: 通道术语（`通信通道` / `Communication Channel`）

- **pattern**: `'通信通道|Communication Channel'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '通信通道|Communication Channel' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数；`反馈通道`（特性 068）是另一个词，不在本次扫描面内，本特性也不改它。

### F4 — wording: 既有五族前置检查表（探测是附加段，不重编号）

- **pattern**: `'五族|five famil'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '五族|five famil' tests/`
- **hits**:
  - coincidental `tests/contract/test_agent_dispatch_mechanism.py:265` — 当前钉住文本 `"""dispatch-preflight.md 承载五族前置检查表 + 失败处置链。"""` — 理由：该断言检查的是五族各自的决定性字面量在场（`ConnectTimeout` / `id <run-user>` / `--version` / `effort` / `source.json`），不是族计数；本特性加的是**独立附加段**，五族表的行集、族编号与族名零改动。
  - coincidental `tests/contract/test_agent_dispatch_mechanism.py:268` — 当前钉住文本 `# five families, each with its decisive literal` — 理由：同上。
  - coincidental `tests/contract/test_agent_dispatch_mechanism.py:385` — 当前钉住文本 `"""setup-recipes S4 五族检查表清零引用。"""` — 理由：断言的是 setup-recipes 侧不再自持检查表，与本特性的附加段无关。

### F5 — token: 061 的能力矩阵常量（`CAPABILITY_MATRIX`，本特性零改动）

- **pattern**: `'CAPABILITY_MATRIX'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'CAPABILITY_MATRIX' tests/`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_cli_profiles.py:132` — 理由：断言驱动侧 CLI 档案文档引用了 `CAPABILITY_MATRIX` 这个名字；本特性不改 `scripts/python/execution-config.py`，也不改该文档。
  - coincidental `tests/contract/test_sdd_loop_driver_cli_profiles.py:294` — 理由：断言 `references/cli/index.md` 含 `CAPABILITY_MATRIX`；该文件不在本变更集内。
  - coincidental `tests/contract/test_sdd_loop_driver_cli_profiles.py:298` — 理由：断言矩阵文档含 `CAPABILITY_MATRIX`；该文件不在本变更集内。

### F6 — count: owner 页的二级节集合（新增一节，不删节）

- **pattern**: `'REQUIRED_SECTIONS'`
- **scope**: `tests/contract/test_superagent_definitions.py`（显式文件路径）
- **command**: `grep -n 'REQUIRED_SECTIONS' tests/contract/test_superagent_definitions.py`
- **hits**:
  - coincidental `tests/contract/test_superagent_definitions.py:50` — 理由：该常量是**必需子集**（九个既有节），断言只检查 `missing` 为空；新增 `## Communication Channel (通信通道)` 不使任何必需节缺失。
  - coincidental `tests/contract/test_superagent_definitions.py:142` — 理由：`missing = [heading for heading in REQUIRED_SECTIONS if heading not in headings]`；新增节不进入 `missing`。

### F7 — wording: instructions 指针节标题（本特性不触碰）

- **pattern**: `'Super Agent \(相对逻辑角色\)'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'Super Agent (相对逻辑角色)' tests/`
- **hits**:
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:32` — 理由：该节在 `templates/instructions-template.md` 中，本特性不改该模板（`contracts/engineering-discipline.contract.md` C-063）。
  - coincidental `tests/contract/test_fast_fail_discipline.py:759` — 理由：历史记录句，指向既有 T042 事实。
  - coincidental `tests/contract/test_superagent_zero_mechanism.py:39` — 理由：同 C-063，模板侧零改动。

### F8 — token: attempt 记录的必备字段名（通道字段是附加的）

- **pattern**: `'"(attempt_id|parent_identity|started_at)"'`
- **scope**: `tests/contract/test_settlement_carriers.py`（显式文件路径）
- **command**: `grep -n -E '"(attempt_id|parent_identity|started_at)"' tests/contract/test_settlement_carriers.py`
- **hits**:
  - coincidental `tests/contract/test_settlement_carriers.py:197` — 理由：按 `attempt_id` 索引 finding 行，与附加字段无关。
  - coincidental `tests/contract/test_settlement_carriers.py:350` / `:352` / `:354` — 理由：断言三个必备字段在场且取值正确；`contracts/carrier-and-settlement.contract.md` C-049 要求附加字段被引擎忽略，必备字段集合不变。
  - coincidental `tests/contract/test_settlement_carriers.py:389` — 理由：end 记录的 `attempt_id` 断言，与附加字段无关。

### F9 — count: 确认门扫描在触及声明文件上的命中数（不得增加）

- **pattern**: `'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits|scan-confirmation-gates' tests/`
- **hits**:
  - coincidental `tests/contract/test_settlement_preservation.py:81`（`TOUCHED_DECLARATION_FILES` 常量）与 `:279` / `:285`（`test_confirmation_gate_scan_adds_no_hits_on_touched_files`）— 理由：该断言要求被触及的声明文件在确认门扫描中的命中数**不高于基线**；本特性触及其中三个文件（`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`），因此 `contracts/engineering-discipline.contract.md` C-070 要求新增正文零新增命中。**实现入口实测基线（2026-12-09）：这五个文件的命中数均为 0**（命令：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json`，逐文件计数）。断言本身不需要重新钉住。
  - coincidental `tests/contract/test_clause_coverage.py:87`（`GATE_TOTAL = 27`）— 理由：**这是一条已漂移的等值钉**。实现入口实测 `scan-confirmation-gates.py --summary` 报 `blocking confirmation gates: 30`，与 `GATE_TOTAL = 27` 不符，即该断言在本 commit **已经红**，与本特性无关。本特性的判据因此写成「本次触及的五个文件命中数不增」（C-070），**不**写成「总数等于某值」——后者在本 commit 不可通过。实现阶段 MUST 在 `test-evidence/` 记录这一既有漂移读数。

### F10 — count: instructions 生成预算（本特性零改动）

- **pattern**: `'SECTION_MAX_BYTES|INSTRUCTIONS_BUDGET_BYTES'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'SECTION_MAX_BYTES|INSTRUCTIONS_BUDGET_BYTES' tests/`
- **hits**:
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:39`（`SECTION_MAX_BYTES = 600`）、`:98`、`:100`、`:106` — 理由：预算值由 `scripts/bash/generate-instructions.sh` 拥有；本特性不改 instructions 模板，因此该节字节数不变。
  - coincidental `tests/contract/test_instructions_size_budget.py:40` / `:80` / `:375` / `:377` / `:388` / `:573` — 理由：live instructions 文件不在本变更集内，预算余量不变。
  - coincidental `tests/contract/test_superagent_definitions.py:92` 与 `tests/contract/test_superagent_zero_mechanism.py:114`（`INSTRUCTIONS_BUDGET_BYTES` 作为 owner 页**禁止字面量**）— 理由：这两条断言要求 owner 页**不得**出现该字面量；通道节按 C-019 不携带它。
  - coincidental `tests/contract/test_decision_governance_contracts.py:637` / `:704` — 理由：读生成器声明的预算值，本特性不改生成器。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 目标子代理 CLI（以 `qodercli` 1.1.108 为例）暴露一个 ACP v1 服务端面，其规范传输是 stdio；该形态会替换完成判定路径，因此读数为 `unsupported` / `transport-conflicts-completion-path`，回退 stdio 通道 | `research.md` § Q3.b 与 § 本机实测：`--help` 全文无 `--acp`；`qodercli --acp` 对 `initialize` 返回 `protocolVersion: 1` 的合法 ACP 响应；对照 `--__bogus_flag__` 以退出码 1 被拒；静态扫描命中 ACP 合取标记集 | verified | — |
| EP-002 | 本仓不存在任何协议面：`A2A` / `ACP` / `Agent2Agent` / `Agent Client Protocol` 在 `docs/`、`shared/`、`skills/` 及其 `.specify/` 运行时副本中的检索命中数为 0，协议通道是新增概念而非既有能力的接线 | `research.md` § 本机实测 的复算命令与读数（2026-12-09，命中 0） | verified | — |
| EP-003 | 既有 super↔sub 协议语义与结算 owner 页、子代理侧 owner 页、只读判定引擎与 watcher 完成判定模型在本仓在位，通道维度可叠加而不改动其判定 | `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`scripts/python/role-edge-check.py`、`skills/external/sdd-loop-driver/references/watch-model.md` 在位（2026-12-09 实测）；引擎的 attempt 载荷读取只要求 `attempt_id` / `parent_identity` / `started_at` | verified | — |
| EP-004 | 协议通道若构成新的回传载体，其登记必须经 owner 页 § Carrier Evidence 与 § Termination 的一次修订；本特性不引入新载体，故该修订不触发，§ Zero Second Mechanism 亦无需修订 | `contracts/channel-owner.contract.md` C-013 / C-014 / C-015；`contracts/carrier-and-settlement.contract.md` C-045…C-048 | verified | — |
| EP-005 | 所选形态满足「不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列」：本特性不实现协议承载，交付形态落在提示词、一个只读脚本、既有脚本的附加字段写入与文档之内 | `research.md` § Q5；`contracts/engineering-discipline.contract.md` C-055 / C-056 | verified | — |
| EP-006 | 既有派发前置检查可附加一项零副作用探测而不改动其判定，且探测不引入跨运行能力缓存、能力 registry 或端口占用 | `skills/internal/run-agent/references/dispatch-preflight.md` 的五族表结构（2026-12-09 实测）；`tests/contract/test_agent_dispatch_mechanism.py::test_c17_dispatch_preflight_reference_file` 断言的是逐族决定性字面量在场而非族计数（F4）；`contracts/capability-probe.contract.md` C-031 / C-032 | verified | — |
| EP-007 | 通道身份与回退记录可作为附加字段落在既有载体记录中，不新建第二状态面、第二 registry 或第二存储根，既有记录格式零改动且仍可读 | `scripts/python/role-edge-check.py` 的 attempt 载荷读取（`payload.get(...)` 取可选字段，只要求三个必备字段，2026-12-09 实测）；`contracts/carrier-and-settlement.contract.md` C-049 | verified | — |
| EP-008 | 探测形态（可执行文件静态标记扫描）在目标 CLI 上是确定性的、零工作树写入的、零进程的 | `research.md` § 本机实测：三次扫描输出 SHA-256 逐字节相同（`4719e457…`）；扫描只读一个文件；对照的声明面读取也是确定性的（三次 `e35022bc…`）但读不到 `--acp` | verified | — |
| EP-009 | 存在至少一个暴露**可采纳**协议载体形态（随派发起止、不留跨运行持久状态、不占用标准流、不绑定端口的本地套接字 / fd 对）的宿主 agent CLI，使「协议优先」分支在真实运行中可执行 | `research.md` § Q1 / § Q4 / § Q5：`qodercli --acp`、`opencode acp`、`hermes acp`、`copilot --acp` 均为 ACP over stdio；`codex app-server` 为双向 JSON-RPC over stdio；A2A 需 HTTP(S) 与 well-known URI。**没有任何已知协议以可采纳载体形态落地** | falsified | fallback |

**EP-009 的 Decision 说明**（`fallback`）：协议优先分支在真实 CLI 上不可达。本特性按具名回退处理——真实派发一律走 stdio 通道并留下具名理由；协议通道的端到端证据由 `contracts/channel-selection.contract.md` C-038 的六格夹具矩阵在**选择规则层**（读数作为直接输入）承载；真实协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务。这不是「out-of-scope P2/P3」——事实已知，处置已定。

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `095`: `.specify/features/095-superagent-role.md`, `.specify/specs/095-superagent-role/verification.md`
- `060`: `.specify/features/060-decompose-subagent-dispatch.md`, `.specify/specs/060-decompose-subagent-dispatch/verification.md`
- `061`: `.specify/features/061-subagent-cli-config.md`, `.specify/specs/061-subagent-cli-config/verification.md`
- `023`: `.specify/features/023-prompt-template-quality.md`, `.specify/specs/023-agent-framework-redesign/verification.md`
- `104`: `.specify/specs/104-agents-run/verification.md`

（`104-agents-run` 无独立详情文件；该依赖只声明其 `verification.md`。声明块只读**存在的** `.md` 路径；`023` 的详情文件在索引中对应 `023-prompt-template-quality`，其 spec 目录是 `023-agent-framework-redesign`——两者按各自的实际路径声明。）

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | this-slice | 五个依赖详情文件均**没有** `## Deferred` 一节（2026-12-09 实测：`095` / `060` / `061` / `023` 的 `## ` 标题清单中无 `Deferred`），且声明块中可解析的 `verification.md` 均无 `blocked` / `deferred` / `partial` 状态行与非空 `deferred_tasks=` 列表；因此三源抽取集为空，本表无 join key 可处置。 |
| 2 | — | not-applicable | — | this-slice | 边界义务以 `feature-ref.md` § 与既有特性的边界 表承接：`095` 的 § Carrier Evidence / § Termination / § Zero Second Mechanism 与判定引擎零改动；`061` 的能力矩阵零改动；`060` 的五族前置检查表零改动；`023` 的概念模型与命令面零改动；`104` 的 run 输入输出契约零改动。这些是**边界声明**，不是继承的测量记录。 |

## Complexity Tracking

N/A — Constitution Check 无 Fail 行、无 Partial 行，因此无需复杂度追踪表。

## Assumptions（plan 阶段自行裁决）

- **A-P1 协议通道不落地**（T-001）：本特性不实现任何协议承载。依据是 `research.md` 的实测与调研读数，不是对 A-04 的放宽读法。若未来出现可采纳载体形态，那是一次新特性 + 一次 owner 页修订。
- **A-P2 探测不启动任何进程**（T-002）：探测对可执行文件做静态标记扫描，**不启动任何进程**（常驻或一次性）、不绑定端口、不启动协议端点、不建立会话。这同时满足 FR-008、FR-011 与 A-04 的字面读法——因此本 plan **不需要**对 A-04 的括号句作任何放宽或调和。A-04 的「探测 MUST NOT 启动任何常驻或一次性进程」在本设计下按字面成立。
- **A-P3 探测读数的语义边界**：读数表达的是「可执行文件中协议标记的存在性 + 该协议规范规定的载体形态」，不是「握手可用性」。假阴性可能（协议实现只在运行时插件里）；假阳性方向安全（合取标记集命中但形态表无行 → `undetermined` → 保守回退）。
- **A-P4 `local-socket-protocol` 是保留形态**：它是唯一可采纳的载体形态，但当前没有任何已知协议映射到它，因此 `supported` 读数在真实 CLI 上不可达（EP-009 `falsified` / `fallback`）。它留在 owner 页的形态表里，是为了让「什么形态才算可采纳」有唯一 owner，而不是为了预建机制。
- **A-P5 通道字段不是第八个角色字段**：通道身份与理由落在 attempt / sidecar 记录的附加字段上，不进入下行七字段（`contracts/channel-owner.contract.md` C-011）。下行七字段的集合与顺序由既有 owner 页与既有契约测试拥有。
- **A-P6 不改 061 的能力矩阵**：载体形态描述符集由通道 owner 节拥有；`scripts/python/execution-config.py` 零改动（`contracts/capability-probe.contract.md` C-029）。
- **A-P7 不新增 instructions 常驻节、不新建 docs 页面**（T-004）：通道维度经 owner 页、派发前置检查与派发面可达；`docs/reference/agents/design.md` 追加按指针的说明段。
- **A-P8 词汇表登记仍是待办**：`.specify/glossary.md` 在本线只读，「通信通道（Communication Channel）」的登记与「反馈通道（Feedback Channel）」的消歧由驱动或后续阶段处置。本特性在 owner 页的 `## Terminology Boundaries` 表内增加一行指回通道节（C-017），不写词汇表。
- **A-P9 邻近特性详情文件的反向交叉引用仍是待办**：`095` / `019` 的详情文件不在本线 owned_paths 内，本阶段不写入。

## Phase 1: Design Artifacts Summary

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 4 entities（E-1 Channel / E-2 CapabilityReading / E-3 ChannelSelection / E-4 ProbeRecord）+ 5 条关系不变量 |
| Contracts | `contracts/` | 6 files: `channel-owner.contract.md`（19 clauses: C-001…C-019）、`capability-probe.contract.md`（15 clauses: C-020…C-034）、`channel-selection.contract.md`（10 clauses: C-035…C-044）、`carrier-and-settlement.contract.md`（10 clauses: C-045…C-054）、`engineering-discipline.contract.md`（16 clauses: C-055…C-070）、`research.contract.md`（9 clauses: C-071…C-079）— 合计 79 clauses |
| Quickstart | `quickstart.md` | 4 scenarios |
| Feature reference | `feature-ref.md` | 9 个共享交付根路径 + 镜像映射 + 五项跨特性边界 + FR→条款表（31 行）+ SC→证据表（13 行） |
| Research | `research.md` | 7 个调研问题逐条对应 + 43 条来源 + 11 条冲突 + 本机实测（身份、声明面、对照组、ACP 握手、标记扫描、A2A 标记、确定性、仓库协议面复算） |

契约形态读数（由 `scripts/python/clause_extract.py` 实际运行得出，非记忆）：六个契约文件的 `form_of()` 全部读为 `md-bold-closed`；`extract_clauses()` 逐文件条款数依次为 19 / 15 / 10 / 10 / 16 / 9，合计 79。

**Phase 0 期望与实际输出的漂移**：Phase 0 预期协议面描述符按协议名成键；实际输出改为**按协议标识成键的合取标记集 + 按载体形态成键的判定表**两张表（`contracts/channel-owner.contract.md` C-009）。漂移原因是实测发现 `qodercli` 的 `--acp` 不出现在 `--help` 中，声明面读取不可用作探测（见 § Decision Tensions T-002 与 `research.md` § 冲突 9）。
