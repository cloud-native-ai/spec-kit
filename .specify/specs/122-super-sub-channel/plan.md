# Implementation Plan: 122-super-sub-channel

**Branch**: `122-super-sub-channel` | **Date**: 2026-12-09 | **Spec**: `.specify/specs/122-super-sub-channel/requirements.md`
**Requirement → Feature**: `122-super-sub-channel` → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Input**: Specification from `.specify/specs/122-super-sub-channel/requirements.md`（35 FR / 13 SC）

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

## Summary

在既有 super↔sub 通信之上叠加一个**通道维度**：定义通道概念与封闭二值分类（`protocol` / `stdio`）、给出机械可判定的通道选择规则、规定派发前的确定性零副作用能力探测、规定「支持则协议优先、不支持则具名回退」的判定链与回退记录，并要求两条通道下完成判定、结算语义、载体证据、上行回传要素与消息类封闭集保持同一语义（后两者按路径引用 owner 页，不复述其成员）。

**本特性不实现任何协议承载。** 通道维度交付的是分类、选择规则、探测与具名回退。理由是实测与调研共同给出的：`qodercli` 1.1.108 确实暴露一个 ACP v1 服务端面（隐藏标志 `--acp`，JSON-RPC over stdio），但 ACP v1 规范规定的唯一传输是 stdio 且 agent 的 stdout 被协议独占——采用它会**替换**完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）；A2A 规范要求 HTTP(S) 与 `/.well-known/agent-card.json` 发现 URI，承载它需要绑定端口。两者都不落在唯一可采纳的载体形态（随派发起止的本地套接字 / fd 对）上。因此探测读数是**具名的载体不可采纳**，而不是「没有协议面」。

**探测形态**：对解析到的可执行文件做一次确定性**静态标记扫描**（零进程、零端口、零写入、零会话）。这条形态由实测决定——`qodercli` 的 `--acp` **不出现在 `--help` 中**，任何基于声明面读取的探测都会把它误判为「未声明协议面」。

**零新增机制**：不引入 `requirements.md` FR-021 的「零新增机制」封闭成员集中的任一成员（按指针引用，本文件不复述其成员集）；不引入新的回传载体，因此 owner 页的 § Carrier Evidence 与 § Termination 零改动，`scripts/python/role-edge-check.py` 与其契约测试零改动。

## Technical Context

**Language/Version**: Python >= 3.8（标准库 only，与既有只读判定引擎一致）；POSIX `bash`（既有 runner）
**Primary Dependencies**: 无新增第三方依赖（`pyproject.toml` 既有 `requires-python = ">=3.8"`）
**Storage**: 无新存储根。通道字段是既有 attempt / sidecar 记录上的**附加字段**；探测记录是既有派发日志目录下的**逐件文件** `<label>.channel-probe.json`
**Testing**: `pytest`，唯一入口 `scripts/bash/run-tests.sh`
**Target Platform**: Linux（本仓与下游项目的宿主环境）
**Project Type**: 框架工具包（code generator / skill + script framework）；改动落在 `shared/`、`skills/`、`scripts/`、`docs/`
**Performance Goals**: 探测必须有界——扫描时间上界是探测脚本的一个声明常量，属**资源保护而非判定输入**；超出即 `undetermined` / `surface-timeout`（该分支按 fast-fail 纪律具名上报为环境异常，MUST NOT 重跑至绿）。除此之外本特性不引入性能目标
**Constraints**: 零新增机制（成员集按 `requirements.md` FR-021 指针）；探测零副作用且不占用端口；`requirements.md` FR-015 的「既有判定纪律」封闭成员集零改动；两顶帽子（constitution XI 的定义：framework sources vs client runtime——本特性只改框架源，运行时副本经既有同步流程生成；概念权威 `shared/definitions/dogfooding-definitions.md` § 2）
**Scale/Scope**: 9 个共享交付根文件（1 个新建脚本 + 8 处修改）、6 个契约测试模块 + 1 个集成测试 + 1 组夹具

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表的判据范围是**本阶段（plan）的产物与设计裁决**——即「本阶段做了什么、没做什么、为什么这样裁决」。`Expected Artifact Set` 中 `feature-delivery` 与 `pinned-test` 成员是 **implement 阶段**的交付，其合规性由后续 review 阶段按同一张表复核；因此行 VII / 行 XXIII 以「本阶段不产实现代码」判 Pass 不与制品集收录 implement 交付相矛盾。

**Core Principles Compliance**（rendered from `.specify/constitution.md`，按出现顺序逐条派生）:

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证的 `requirements.md`（35 FR / 13 SC）派生；`contracts/` 六份契约逐条挂 FR；`feature-ref.md` 声明交付面 |
| II | Feature-Centric Development | ✅ Pass | Feature 122 索引行与详情文件在位；本阶段 `Draft → Planned`，`Implemented` 迁移留给 `/speckit.implement` |
| III | Intent-Driven Development | ✅ Pass | 用户诉求「支持协议则优先协议、不支持则回退 stdio」落到 `contracts/channel-selection.contract.md` C-035 / C-036；实测读数证明回退是具名的而非静默的 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | `contracts/engineering-discipline.contract.md` C-066 要求先红后绿且唯一入口为 `scripts/bash/run-tests.sh`；六个契约测试模块的追溯表已在契约内 |
| V | AI Agent Integration Standards | ✅ Pass | 通道字段落在既有 attempt 记录的附加字段上，不改既有注入；`contracts/channel-selection.contract.md` C-042 / C-043 保证既有派发注入与反嵌套纪律在两条通道下同样在场 |
| VI | Continuous Quality & Observability | ✅ Pass | 每一次回退留下通道身份、具名理由与能力读数指针（C-036 / C-037）；探测记录一文一件（C-057） |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段只落 plan 产物集，不写实现代码、不落 `tasks.md`；阶段链顺序不变（判据范围见本表上方的范围声明） |
| VIII | Code as the Single Source of Truth | ✅ Pass | 判定规则与读数域的唯一 owner 是 owner 页的通道节；`contracts/channel-owner.contract.md` C-001 要求定义性正文全仓计数为 1 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | **不实现任何协议承载**（T-001）；`local-socket-protocol` 是保留形态，当前无协议映射到它，不为它预建机制 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 不新建 `docs/` 页面；在既有 `docs/reference/agents/design.md` 追加按指针的说明段；不新增导航项 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 本线自身的派发在通道维度引入后仍走 stdio 通道并留下具名回退记录；`quickstart.md` 场景 1 给出本线的预期读数 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 探测是**一个**只读脚本 `scripts/python/channel-probe.py`；不新建第二 runner、不新建第二能力面、不改 061 的能力矩阵 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 通道维度把「父方无法在派发前知道子代理是否支持结构化通道，只能事后从失败中回退」这一实测缺口变成派发前的确定性读数 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 通道分类、选择规则、读数与理由域、协议面描述符集与载体形态表都只有 owner 页一处；本 plan 与全部制品按路径引用，不复制下行七字段、上行五要素、四类消息、结算七值与载体证据表（C-012 / C-050） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | `quickstart.md` 四个场景用「走哪条通道、为什么、证据在哪」组织；读数区分五种具名情形——目标 CLI 不可解析（`cli-not-found`）/ 没有协议面 / 载体与完成判定路径冲突 / 需要端口 / 无法判定 | |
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
- **antithesis**: 把探测读数与理由直接内联进 attempt 记录的附加字段，不产生第二个文件；当派发日志目录的保留策略只覆盖既有记录种类（attempt / end / settlement / live log）时它更优——记录不会被保留策略漏掉，attempt 记录自足。
- **binding_constraints**:
  - pole_a: 记录类数据 MUST 一文一件，且两个并发写者 MUST NOT 写同一路径（FR-022、并发开发安全）。
  - pole_b: 通道身份与理由 MUST 作为附加字段落在既有载体记录中，MUST NOT 新建第二状态面或第二存储根（FR-004）；重试时旧尝试证据 MUST 保留、旧尝试读数 MUST NOT 被当作当前结果（FR-035）。
- **discriminating_evidence**: 检查**既有消费者按什么读日志目录**——若既有消费者按后缀白名单枚举目录，则一个**新文件种类**落在该目录时既不会被误读、也不会被任何既有判定面读取（探测记录因此结构上不可能被当作结算正证据）；若消费者按通配读取全部文件，则新文件种类会进入既有判定面。实测读数（2026-12-09）：`scripts/python/role-edge-check.py` 以 `LOG_RECORD_SUFFIXES` 白名单（`.attempt` / `.settlement` / `.end` / `.status` 等）匹配 `logs_dir.iterdir()` 的条目，未知后缀被跳过；`skills/external/sdd-loop-driver/scripts/stage-runner.sh` 与 `skills/internal/create-team/scripts/dispatch.sh` 中**不存在**任何按文件名枚举的清理 / 轮转实现（`grep -n 'rm -f\|find .* -name\|rotate\|retention'` 在三份脚本中零命中，唯一的 `rm -f` 作用于脚本自身的临时文件）。结果二值：白名单枚举（→ 逐件文件落在判定面之外，决策成立）/ 通配读取（→ 反题成立）。**读数为白名单枚举**。
- **expected_sacrifice**: SC-002 Source ↓ 「理由指向可解析的能力读数」从单记录内联变成跨文件指针解析，读者需多读一个文件；attempt 记录因此不是自足的。**该牺牲的传感器**：`revision_trigger` 定义的悬空指针计数——本线没有为它单列 SC，实现阶段 MUST 在 `verification.md` 记录「`capability_probe_ref` 悬空计数」（本线不新增 SC，SC 集合由 requirements 拥有）。
- **revision_trigger**: 出现一次因派发日志目录保留策略漏掉 `.channel-probe.json` 而使 `capability_probe_ref` 悬空的记录 → 重开，改为内联读数与理由。

### T-004 — 不新增 instructions 常驻节，通道维度只经 owner 页 + 派发前置检查 + 派发面可达

- **decision**: 不修改 instructions 模板，不新增常驻节。
- **antithesis**: 在 instructions 模板的 `## Super Agent (相对逻辑角色)` 指针节追加一行指向通道节，让每个下游项目的 agent 都能看到通道维度；当通道选择成为高频误判来源、且 owner 页与派发面不足以让执行体在派发前想起探测时它更优。
- **binding_constraints**:
  - pole_a: 该指针节由既有契约测试拥有 600 B 上限，且 MUST NOT 带表格、子标题、owner 页规则文本与九项 item-id（`tests/contract/test_instructions_budget_superagent_section.py`）；通道维度的语义 owner 是 owner 页的通道节，instructions 是项目级 AI 指令面。
  - pole_b: 通道维度若只存在于 owner 页与派发面，一个没读 owner 页的执行体可能跳过探测。
- **discriminating_evidence**: 两项可复算读数——(a) 该指针节的当前字节数与 600 B 上限的余量（2026-12-09 实测：模板中该节含标题共 **332 B**，余量 **268 B**，一行指向通道节的指针约 90–140 B，因此**预算不是反题的阻塞条件**）；(b) 实现后本线与下游项目产生的派发记录中**缺失通道字段的条数**。结果空间：缺失计数 = 0 → 决策成立（无需常驻节）；缺失计数 ≥ 2 → 反题成立（改加一行不超预算的指针）。**预算读数已排除 pole_a 的「挤压预算」读法**，因此本决策的实际依据是 (b)。
- **expected_sacrifice**: SC-010 Source ↓ 两顶帽子读数范围缩小（instructions 侧零改动）；通道维度的可达性依赖派发前置检查与派发面的接线，而该可达性**没有任何成功判据承载**（SC 集合由 requirements 拥有，本阶段不新增判据）——其传感器与重开条件由 `revision_trigger` 定义，实现阶段 MUST 在 `verification.md` 记录派发记录缺失通道字段的计数。
- **revision_trigger**: 出现 ≥2 次「派发记录缺少通道字段」的实测缺口 → 重开，改为在 instructions 模板该指针节追加一行不超预算的指针。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/122-super-sub-channel/
├── requirements.md     # Specification (/speckit.requirements output — 本阶段只读)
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
| `.specify/specs/122-super-sub-channel/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集的成员（analyze `E-12`） |
| `.specify/specs/122-super-sub-channel/requirements.md` | standard-spec-stage | modify | 由 requirements / clarify / analyze 修复阶段修改；**plan 阶段只读**，不改 FR/SC 语义 |
| `shared/definitions/superagent-definitions.md` | feature-delivery | modify | 新增 `## Communication Channel (通信通道)` 一节 + preamble 一句 |
| `shared/definitions/subagent-definitions.md` | feature-delivery | modify | 恰一条指向通道节的指针行 |
| `scripts/python/channel-probe.py` | feature-delivery | create | 唯一新建源文件；只读；满足脚本接口契约 |
| `skills/internal/run-agent/SKILL.md` | feature-delivery | modify | 派发面通道选择与探测调用（按指针）；**并把 § Role-edge downlink 载荷块中逐字列出的下行角色字段标识符改为按路径引用 owner 页**（analyze `A-11`） |
| `skills/internal/run-agent/references/dispatch-preflight.md` | feature-delivery | modify | 探测的派发前宿主面（附加段；五族表零改动） |
| `skills/internal/create-team/scripts/dispatch.sh` | feature-delivery | modify | 通道附加字段写入既有 attempt 记录；既有 `carrier` 字面量 `c2-subprocess` 无 owner 页声明（analyze `A-12`），本线不改该字面量，但通道节 MUST 写明 `carrier` 与 `carrier_shape` 正交 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | feature-delivery | modify | 通道附加字段写入既有 sidecar / attempt 记录 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | 探测与通道记录的命令配方（按指针） |
| `docs/reference/agents/design.md` | feature-delivery | modify | 通道维度的用户面说明（按指针） |
| `tests/contract/test_communication_channel.py` | pinned-test | create | owner 页通道节与指针面 |
| `tests/contract/test_channel_probe.py` | pinned-test | create | 探测确定性、零副作用、阶梯与脚本接口 |
| `tests/contract/test_channel_selection.py` | pinned-test | create | 八格夹具矩阵与零静默回退 |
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

**Scope**: `tests/` — 每条事实记录其命令实际施加的过滤器（`--include=*.py` 或显式文件路径）。**范围理由**（analyze `E-15`）：扫描面的判据是「既有**钉住断言**的宿主树」，在本仓即 `tests/`——本特性新增或修改的 token / 计数 / 措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生；九个交付根中的 `shared/` / `skills/` / `scripts/` / `docs/` 是本特性**改写的对象**，它们的既有断言同样落在 `tests/`（见 F4 / F5 / F6 / F7 / F9 / F10 的命中），因此不重复扫描源树本身。
**Reading**: no affected hits（11 条事实类，全部命中均分类为 `coincidental`；零条 `affected`）

### F1 — token: E-3 通道附加字段的字面量（六个字段全覆盖）

- **pattern**: `'channel_reason|channel_preference|capability_reading|capability_reason|capability_probe_ref|"channel"'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'channel_reason|channel_preference|capability_reading|capability_reason|capability_probe_ref|"channel"' tests/`
- **hits**:
  - 五个具名字段（`channel_reason` / `channel_preference` / `capability_reading` / `capability_reason` / `capability_probe_ref`）**零命中**（grep 对该子集退出码 1）——引入它们不改动任何既有断言。
  - coincidental `"channel"`（6 处）：`tests/contract/test_decision_tension_validator.py:273/:281/:293/:294` 与 `tests/contract/test_decision_tension_contract.py:1010/:1377` — 理由：这些是 `scripts/python/validate-decision-tensions.py` **JSON 报告的 `channel` 键**（值域 `{"value_domain": "HIGH-or-0", "high": N}`），与本线的派发记录字段 `channel`（值域 `protocol` / `stdio`）artifact 不同、值域不同；本线字段只写入既有 attempt / sidecar 记录与探测记录，不进入该校验器报告。**消歧声明**见 `research.md` § Q3.d 第 3 组与 `data-model.md` E-4。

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

- **pattern**: `'Super Agent \(相对逻辑角色\)'`（ERE 语义；与 command 同一方言）
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'Super Agent \(相对逻辑角色\)' tests/`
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

- **pattern**: `'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits|scan-confirmation-gates'`（三个备选，与 command 一致）
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits|scan-confirmation-gates' tests/`
- **hits**:
  - coincidental `tests/contract/test_settlement_preservation.py:81`（`TOUCHED_DECLARATION_FILES` 常量）与 `:279` / `:285`（`test_confirmation_gate_scan_adds_no_hits_on_touched_files`）— 理由：该断言要求被触及的声明文件在确认门扫描中的命中数**不高于基线**。**本特性触及其中全部五个文件**（`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`——五者都是本线 `feature-delivery` 的 modify 成员），因此 `contracts/engineering-discipline.contract.md` C-070 要求新增正文零新增命中。**实现入口实测基线（2026-12-09）：这五个文件的命中数均为 0**（命令：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json`，逐文件计数）。断言本身不需要重新钉住。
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

### F11 — token: E-4 探测记录引入的字段名（analyze `E-09` 的补扫）

- **pattern**: `'probe_record_version|cli_resolved_path|scan_mode|target_sha256|matched_protocol|marker_hits|carrier_shape|probed_at|"label":|"cli":'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'probe_record_version|cli_resolved_path|scan_mode|target_sha256|matched_protocol|marker_hits|carrier_shape|probed_at|"label":|"cli":' tests/`
- **hits**:
  - 八个具名字段（`probe_record_version` / `cli_resolved_path` / `scan_mode` / `target_sha256` / `matched_protocol` / `marker_hits` / `carrier_shape` / `probed_at`）**零命中**（2026-12-09 实测）。**改名读数**：E-4 原字段名 `probe_version` 在 `tests/contract/test_exec_quant_channel_boundary.py:130` 命中 1 处（该处是 `scripts/python/exec-quant.py` 的同名**函数** `probe_version()` 的注释），为消除同名不同物，本线把该记录字段改名为 `probe_record_version`（`data-model.md` E-4），改名后零命中。
  - coincidental `"label":` / `"cli":`（9 处，分布在 `tests/contract/test_status_digest.py`、`tests/contract/test_red_run_record.py`、`tests/contract/test_exec_quant_dispatch.py` 等）— 理由：这些键属**其它 artifact 的载荷**（status-digest 载荷、red-run record 解析、exec-quant 派发记录），本线的 `label` / `cli` 只出现在新文件种类 `<label>.channel-probe.json` 内，不被这些消费者读取；两处同名不同物，MUST NOT 混同。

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
| EP-008 | 探测形态（可执行文件静态标记扫描）在目标 CLI 上是确定性的、零工作树写入的、零进程的 | `research.md` § 本机实测：三次扫描输出 SHA-256 逐字节相同（`4719e457…`）；扫描只读一个文件；对照的声明面读取也是确定性的（三次 `e35022bc…`）但读不到 `--acp`。**证据范围**：该读数覆盖「扫描在声明时间上界内完成」这一分支；`surface-timeout` 分支按构造依赖机器负载，不在三次逐字节相同的证据内，其可判定性由 C-021 / C-027 的具名失败读法与 fast-fail 上报纪律承载 | verified | — |
| EP-009 | 存在至少一个暴露**可采纳**协议载体形态（随派发起止、不留跨运行持久状态、不占用标准流、不绑定端口的本地套接字 / fd 对）的宿主 agent CLI，使「协议优先」分支在真实运行中可执行 | `research.md` § Q1 / § Q4 / § Q5：`qodercli --acp`、`opencode acp`、`hermes acp`、`copilot --acp` 均为 ACP over stdio；`codex app-server` 为双向 JSON-RPC over stdio；A2A 需 HTTP(S) 与 well-known URI。**没有任何已知协议以可采纳载体形态落地** | falsified | fallback |

**EP-009 的 Decision 说明**（`fallback`）：协议优先分支在真实 CLI 上不可达。本特性按具名回退处理——真实派发一律走 stdio 通道并留下具名理由；协议通道的端到端证据由 `contracts/channel-selection.contract.md` C-038 的八格夹具矩阵在**选择规则层**（读数和载体形态可采纳性作为直接输入）承载；真实协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务。这不是「out-of-scope P2/P3」——事实已知，处置已定。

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
| 1 | — | not-applicable | — | this-slice | 声明块共五个依赖（`095` / `060` / `061` / `023` / `104`），其中**四个**有详情文件（`104-agents-run` 无独立详情文件，只声明 `verification.md`）。这四个详情文件均**没有** `## Deferred` 一节（2026-12-09 实测：`095` / `060` / `061` / `023` 的 `## ` 标题清单中无 `Deferred`），且声明块中可解析的 `verification.md` 均无 `blocked` / `deferred` / `partial` 状态行与非空 `deferred_tasks=` 列表；因此三源抽取集为空，本表无 join key 可处置。 |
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

## 新需求基线（FR-032…FR-035）的设计落点

本节记录 requirements 基线在门内变更后（新增 FR-032…FR-035，FR 总数由上一基线增至 35），四条新增 FR 的设计落点、契约条款与制品集对应关系（本次重审新增；条款编号从 C-080 起，既有编号稳定）。

| FR | 设计落点 | 契约条款 | 制品集 / 载体 |
|----|----------|----------|---------------|
| FR-032（`supported` 读数 MUST 满足载体形态可采纳条件） | `data-model.md` E-2 的「`supported` 读数的可采纳性前提」+ 关系不变量 2（八格规则；「支持但载体形态不可采纳」格落 `stdio`）；`quickstart.md` 场景 3 的八格矩阵同名格 | **C-080**（channel-owner，新增）；C-009 表二注记、C-006 / C-035 / C-038 与两条守卫义务同步 | owner 页通道节的表二只给可采纳形态 `supported`；`test_channel_probe.py::test_supported_requires_admissible_carrier` |
| FR-033（中途失效 MUST NOT 推断为取消） | `data-model.md` 关系不变量 4；`quickstart.md` 场景 4 的读法句 | C-040（channel-selection，FR 列补 FR-033；不新增条款以避免重复定义） | 既有结算契约与既有引擎零改动；`test_carrier_and_settlement.py::test_disconnect_is_not_cancellation` |
| FR-034（父子通道身份不一致 → 具名冲突行） | `data-model.md` E-3 的「记录冲突」条 + 关系不变量 5 | **C-081**（channel-selection，新增） | 既有冲突处理形态；`test_channel_selection.py::test_channel_identity_conflict_is_named` |
| FR-035（重试 = 新 label，旧尝试读数不作当前结果） | `data-model.md` E-3 的「重试」条 + 关系不变量 5；T-003 的 pole_b | **C-082**（channel-selection，新增） | 既有 attempt / 探测记录逐件文件；`test_channel_selection.py::test_retry_uses_new_label_and_keeps_old_evidence` |

**同步面**：`feature-ref.md` 的 FR→条款表已按六份契约的条款体重新生成（35 行，含条款所属契约文件列）；六份契约的 `**FR 覆盖**` 头行已按条款体实引集合重算并逐份一致；`tasks.md` 的绿点认领与 Plan-Derived Coverage 属 tasks 阶段写域，本阶段不动，其待办见 § 重审裁定记录。

## Phase 1: Design Artifacts Summary

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 4 entities（E-1 Channel / E-2 CapabilityReading / E-3 ChannelSelection / E-4 ProbeRecord）+ 6 条关系不变量 |
| Contracts | `contracts/` | 6 files: `channel-owner.contract.md`（20 clauses: C-001…C-019 + C-080）、`capability-probe.contract.md`（15 clauses: C-020…C-034）、`channel-selection.contract.md`（12 clauses: C-035…C-044 + C-081…C-082）、`carrier-and-settlement.contract.md`（10 clauses: C-045…C-054）、`engineering-discipline.contract.md`（16 clauses: C-055…C-070）、`research.contract.md`（9 clauses: C-071…C-079）— 合计 **82** clauses |
| Quickstart | `quickstart.md` | 4 scenarios |
| Feature reference | `feature-ref.md` | 9 个共享交付根路径 + 镜像映射 + 五项跨特性边界 + FR→条款表（35 行，含条款所属契约文件列）+ SC→证据表（13 行） |
| Research | `research.md` | 7 个调研问题逐条对应 + 43 条来源 + 11 条冲突 + 本机实测（身份、声明面、对照组、ACP 握手、标记扫描、A2A 标记、确定性、仓库协议面复算） |

契约形态读数（由 `scripts/python/clause_extract.py` 实际运行得出，非记忆）：六个契约文件的 `form_of()` 全部读为 `md-bold-closed`；`extract_clauses()` 逐文件条款数依次为 20 / 15 / 12 / 10 / 16 / 9，合计 82（重审新增 C-080 / C-081 / C-082）。

**Phase 0 期望与实际输出的漂移**：Phase 0 预期协议面描述符按协议名成键；实际输出改为**按协议标识成键的合取标记集 + 按载体形态成键的判定表**两张表（`contracts/channel-owner.contract.md` C-009）。漂移原因是实测发现 `qodercli` 的 `--acp` 不出现在 `--help` 中，声明面读取不可用作探测（见 § Decision Tensions T-002 与 `research.md` § 冲突 9）。

## 重审裁定记录

*本次重审（run `r20261209T035636Z-122a`，触发原因：requirements 基线在门内变更 + analyze 合并报告对 plan 产物出具 CRITICAL/HIGH）。本节按 analyze 合并报告的 ID 逐条记录处置；ID 采用报告 §16 的新 ID；其中两位数字的 analyze ID（`C-NN`）与本线契约条款命名空间 `C-NNN` 冲突，一律记其原 ID（`wp0N-FNNN`）——与 `requirements.md` § Clarifications 的同一约定一致。*

### 1. plan 产物自身的 CRITICAL / HIGH（全部就地修复）

| ID | 原 ID | 处置 |
|----|-------|------|
| `A-09` | `wp04-F001` | **已修**：`research.md` Q2.a 行首的四消息类令牌全集已删除，改为按路径引用 owner 页 § Message classes（不具名令牌、不给计数）；同文件 § 0 与 Q2 引言的「不复制」自述保持成立。全量复扫 `research.md` / `plan.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md`：下行角色字段块、上行回传要素、消息类封闭集、结算值域与 § Carrier Evidence 封闭表**无任何位置复制其行集或复述其成员名/计数**（`data-model.md` E-3 原有的 C1–C4 落点表已改为按路径引用 + 载体 ID 指针） |
| `A-10` | `wp04-F002` | **已修**：Q2 两张映射表的散文复述与「六个概念」「三个 A2A 没有的值」两处计数断言已删除，改为「该语义在协议中有无槽位」的可表示性判断 + 路径引用 |
| `F-30` | `wp04-F003` | **已修**：`research.md` § Q3.c 与 § Q5 两处「不写盘」已补「主语是探测动作本身；探测记录由调用方写入」的分工句，与 `data-model.md` E-4 与 C-022 一致 |
| `E-18` | `wp04-F004` | **已修**：`research.md` § Q6 修订表新增 `dispatch-preflight.md` 一行（附加段 + 既有五族表零改动 + 遵守该文件既有的「≤3 行摘要写入调用方状态脊/派发凭证」记录面），并声明逐件探测记录是同一读数的另一种粒度、MUST NOT 读作第二记录面；C-031 同步承载该记录面义务 |
| `B-18` | `wp04-F005` | **已修**：`research.md` § Q3.d 新增三组同名消歧（`channel` vs 下行角色字段块的 `return_channel`；`carrier_shape` vs 既有 `carrier`；`channel` vs `validate-decision-tensions.py` 报告键），`data-model.md` E-3 / E-4 同步；§ Q6 增列 § The super↔sub Protocol 一行并裁定通道字段 MUST NOT 进入下行角色字段块 |
| `B-19` | `wp04-F006` | **已修**：同上第 2 组消歧（`carrier_shape` 与 `carrier` 正交、值域不交、可并存、MUST NOT 互相覆盖） |
| `wp02-F002` | — | **已修**：`data-model.md` E-4 声明 `probed_at` 的产出方 = 调用方、不在探测输出内；SC-003 的比较对象具名为「探测脚本的 stdout 输出与退出码」；`feature-ref.md` SC-003 证据面与 `quickstart.md` 场景 2 同步 |
| `F-10` | `wp02-F003` | **已修**：时间上界改述为**资源保护而非判定输入**（`plan.md` Performance Goals、C-021、C-027、EP-008 证据范围、`data-model.md` E-4）；SC-003 证据 MUST 记录三次运行均未触发 `surface-timeout`，触发时按 fast-fail 具名上报为环境异常，MUST NOT 重跑至绿 |
| `F-11` | `wp02-F004` | **已修**：F9 记录改为「本特性触及其中**全部五个**文件」并逐个具名（与 C-070 的五文件集一致），「三个 / 五个」并存已消除 |
| `F-09` | `wp02-F001`（合并后 MEDIUM） | **已修**：`data-model.md` E-2 的「封闭七值」改为「封闭八值」，与表内 8 个互异值及 C-008 一致 |
| `A-02` | `wp03-F005` | **已修**：C-055 的零新增机制成员集改为按指针引用 `requirements.md` FR-021（不再复述 7 成员）；C-015 改为按路径引用 owner 页 § Zero Second Mechanism（不再复述其成员名）；C-044 改为按指针引用 C-011 并只保留其独有的「通道专用日志根」义务 |
| `B-16` | `wp03-F003` | **已修**：C-001 具名扫描范围（框架源树 + 镜像子树，显式排除 `.specify/specs/**`）并加「要求投影声明」；守卫义务的逆样本按同一范围执行 |
| `F-22` | `wp03-F001` | **已修（契约侧）**：C-024 具名「阶梯为四阶（①…④），④ 内含三个具名子分支，合计六个具名结果」并声明本条是该计数的唯一 owner。**tasks 侧待办**：`tasks.md` 的 T012 / T014 写「五阶 / 五阶梯」，须改为「四阶 + ④ 的三个子分支」（tasks 阶段写域） |
| `F-24` | `wp03-F004` | **已修**：C-024 第 ④ 阶与 `capability-probe.contract.md` 契约头的错指（`C-010` → `channel-owner.contract.md` C-009 表二）已改正 |
| `A-11` | `wp04-F007` | **不属本阶段写域，具名登记**：`skills/internal/run-agent/SKILL.md:131-135` 的下行角色字段逐字枚举是框架源既存副本，本阶段 MUST NOT 改 `skills/`。处置：已写入 `plan.md` § Expected Artifact Set 与 `feature-ref.md` 交付根备注——实现阶段改该文件时 MUST 把该块改为按路径引用 owner 页；`research.md` § Q6 亦列该行 |
| `F-23` | `wp03-F002` | **不属本阶段写域，具名登记**：`tasks.md` GATE-7 与 DoD-8 对 owner 页给出互斥比较单位（整文件 diff vs 两段）。处置：契约侧 C-046 / C-047 已把比较单位收敛为「该节内容零改动」，tasks 侧须按同一单位改 GATE-7（tasks 阶段写域） |

### 2. plan 产物上的 MEDIUM / LOW（wp02 / wp04，本次一并修复）

`F-12`（feature-ref 七个→九个交付根）· `F-13`（Inherited Blockers 五个→四个详情文件）· `F-14`（T-003 反题的四件套具名补齐为 attempt / end / settlement / live log）· `E-08`（F1 扩展到 E-3 六个字段并如实记录 `"channel"` 的 6 处 coincidental 命中）· `E-09`（新增 F11 补扫 E-4 字段名，并据此把 `probe_version` 改名为 `probe_record_version` 以消除与 `exec-quant.py` 同名函数的碰撞）· `F-15`（F9 的 pattern 与 command 备选集对齐）· `F-19`（F7 的 pattern 与 command 同为 ERE 方言）· `E-10`（quickstart 场景 1 读法由三字段扩为五字段）· `E-11`（quickstart 场景 4 的实测读数换为 `role-edge-check.py --help` 的动作集与退出码基线，判据按新 SC-005 改为 stdio 单侧）· `F-16`（场景 1 / 场景 2 的两个可执行路径关系已声明为符号链接）· `F-17`（`unsupported` 理由散文补 `cli-not-found`）· `F-18`（Expected Artifact Set 的 `requirements.md` 备注矛盾消除）· `E-12`（制品集补 `verification.md` 成员）· `B-11`（声明精度约定覆盖交付面与测试面两类反引号路径）· `B-12`（两顶帽子改用 constitution XI 的定义并指概念权威）· `B-13`（Constitution Check 增加判据范围声明）· `B-15`（行 VII 的 Principle 列回到宪法标题原文）· `A-01`（`matched_protocol` / `carrier_shape` 补投影声明）· `wp02-F022` / `wp02-F023` / `wp02-F024`（T-003 / T-004 的判别证据改为可判别读数：引擎 `LOG_RECORD_SUFFIXES` 白名单 + 无按文件名枚举的清理实现；指针节 332 B / 余量 268 B + 派发记录缺失通道字段计数）· `E-13`（T-004 的牺牲改述为「未被任何 SC 承载」，并把传感器落到 `revision_trigger` 与 `verification.md`）· `F-20`（Project Structure 树补 `requirements.md`）· `F-21`（feature-ref 镜像行路径精度对齐）· `B-14`（quickstart 场景 1 的实测与预测分列标题）· `E-14`（FR→条款表补条款所属契约文件列）· `E-15`（Fact Impact Sweep 增加范围理由）· `E-19`（IBM ACP 补「不在描述符集内」处置句）· `E-20`（`--remote` / `--remote-session` / `remote-control` 补处置句）· `B-20`（`no-protocol-surface-declared` 的语义改述为「描述符集内无命中」，并具名说明字面改名留待后续特性）· `wp04-F011`（A2A 命中时的理由码统一为 `envelope-requires-port`，并声明 Q2.a 的处置句不是理由码）· `wp04-F015`（Q6 补 § Termination 的 `settlement_version` / 许可附加证据 / 违例禁令三处裁定）· `E-22`（Q6 补 § The super↔sub Protocol 一行并裁定落点）· `E-23`（`research.md` § 0 / Q7 改为引用 `contracts/research.contract.md` C-071…C-079，不再自建纪律）· `F-31`（§ 冲突 补全 11 条的三元组登记表）· `F-32`（Q4 表的 `@openai/codex-sdk` 标注为仅搜索结果摘要）· `E-21`（Q4 表的 `codex exec` 引文标注无来源三元组、不作为已核实事实）· `F-33`（Q1.c 两条否定结论补证据边界指针）· `B-17`（C-038 的「理由字段」具名为 `channel_reason`）· `wp03-F011`（C-053 守卫义务的裸 `git diff` 改为 `BASELINE..HEAD` 区间）· `F-25` / `E-16`（六份契约的 `**FR 覆盖**` 头行按条款体实引集合重算并逐份一致）· `A-08`（C-031 成为既有五族表「零改动」成员集的唯一 owner，C-032 与 C-016 改为按指针引用）。

### 3. 未在本阶段处置的条目（具名理由）

| ID | 理由 |
|----|------|
| `A-03`（`wp03-F006`，5 个测试函数被两条条款同时指定） | 条款→计划测试函数的分配与 `tasks.md` 的测试写作行、绿点认领耦合；改动分配会使 tasks 侧认领失配。处置：留待 tasks 阶段与 tasks.md 一并收敛；本阶段不改测试函数分配 |
| `A-05` / `A-06`（`wp03-F013` / `wp03-F014`，C-068 与 C-053/C-054、C-013 与 C-045…C-048 的重述） | 两组条款各自被不同绿点行认领，去重要求同步改 `tasks.md` 的认领行；契约侧已在本次把「零改动」成员集收敛到单一 owner（C-046 / C-047 / C-064 / C-055 / C-015），跨契约的整段重述去重留待 tasks 阶段一并处理 |
| `A-12`（`wp04-F019`，`dispatch.sh` 的 `carrier` 字面量无 owner 页声明） | 框架源既存事实，本阶段不改 `skills/`；已登记为实现阶段义务（`feature-ref.md` 交付根备注 + `research.md` § Q3.d 第 2 组消歧） |
| `F-26` / `F-29` / `wp03-F020` / `E-17` / `F-27` / `F-28` / `A-04` / `E-11`（wp03 的 tasks 侧条目） | 全部落在 `tasks.md`，属 tasks 阶段写域 |
| 全部 `wp01-*` 条目 | 已在 requirements 修复提交 `670e51165` 中处置（见该文件 § Clarifications 的 analyze 修复节）；本阶段只读 `requirements.md` |

### 4. 合并报告 §14 异常与待裁定项的处置

| # | 项 | 本阶段处置 |
|---|----|-----------|
| 1 | H pass residual = 4（`CHK006` / `CHK036` / `CHK037` / `CHK040`） | **不在本阶段写域**：`checklists/` 是 checklist 阶段产物，且归并者已判定代填 `covered-by` 会误读问题本身。具名交编排者：要么补派一个只读检测包覆盖这 4 条，要么由 checklist 阶段按其 owner 规则处置。本阶段不代填、不发明 finding |
| 2 | 三条 finding 的类别引用宪法原则但严重级为 CRITICAL / HIGH / MEDIUM（`A-09` / `B-18` / `B-20`） | **具名裁定**：`A-09`（XIV）已按 CRITICAL 处置并修复；`B-18`（XVIII）与 `B-20`（XVIII）已按 HIGH / MEDIUM 处置并修复。三条的内容缺陷均已消除，严重级口径的归属（owner「Constitution violations are always CRITICAL」是否适用于「类别引用宪法原则但未声明 MUST 违反」的 finding）**不由本阶段裁定**——它不改变本阶段的任何修复动作，交编排者 |
| 3 | `blockedBy` 依赖边数读数不一致（55 vs 79） | **不在本阶段写域**：两条读数都来自 analyze 波对 `tasks.md` 的机械复算，本阶段不改 `tasks.md`、也不重算。具名交编排者与 tasks 阶段裁定权威口径 |

### 5. 本次重审未新增「误判」判定

本次逐条核对的 analyze 条目中，**没有**任何一条被判定为误判：每条要么已就地修复，要么落在本阶段写域之外并已具名登记理由（上表 § 3）。因此本节不含误判条目。

### 6. 第 2 次重审（run `r20261209T035636Z-122a`，对照 `merged-report-r2`）

*触发：requirements 基线 `863ad2a3c`（FR-003 两步判定规则、SC-002 / SC-003 / SC-004 / SC-005 的新判据、度量口径新增四项可复算定义与「规范性定义正文」判别规则）。本节逐条处置第 2 轮合并报告中落在 plan 产物上的 HIGH，并对齐新需求基线；两位数字的 analyze ID（`C-NN`）与本线契约条款命名空间 `C-NNN` 冲突时记其原 ID（`r2-wp0N-FNNN`）。*

| ID | 原 ID | 处置 |
|----|-------|------|
| `E-28` | `r2-wp02-F001` | **已修（裁定采用 plan / feature-ref 读法）**：`data-model.md` E-3 落点清单改为**恰三处写入方**（`stage-runner.sh` / `dispatch.sh` / `run-agent/SKILL.md`）；团队座位（C3）按 `create-team/SKILL.md` § Report 的既有规则经 C1/C2 派发时复用同 label 起点证据，通道字段由 C1/C2 的写入方落在该记录上；独立 `c3-team-seat` 起点记录形态归该文件 § Report，不在本变更集交付面内。第四写入方声明已从 data-model 删除，三处声明一致 |
| `F-45` | `r2-wp03-F001` | **已修**：C-080 条款体补**读数降级**义务（探测层落 `unsupported` / `undetermined`、MUST NOT 记为或保留 `supported`；选择规则层收到该组合按 C-006 落 `stdio` 且 `capability_reason` 点名载体形态理由，字面实现不产出「通道 `stdio` 且读数 `supported`」记录）；C-006 改为 FR-003 两步规则的完整投影（五格，含「支持但载体形态不可采纳」格）、C-035 补可采纳前提、C-038 改为**八格**矩阵；channel-owner 守卫（C-006 穷尽性、C-080 逆样本）与 channel-selection 守卫同步 |
| `F-56` | `r2-wp04-F001` | **已修**：`research.md` § Q2.a / § Q2.b 的「上行回传要素」行删除中文散文复述（结果/交付路径、证据指针、异常行、并发读数四个成员名），改为集合级判断（可承载槽位 / 不一一对应 / 至少一个成员无槽位）+ owner 页 § The super↔sub Protocol 指针 |
| `F-57` | `r2-wp04-F002` | **已修**：`research.md` § Q6 的 `dispatch-preflight.md` 行改写为**独立附加段（独立判定）**——探测不是五族前置检查的第五族或表内成员项；该文件「任一项不通过，MUST NOT 进入派发」的通则以五族表项为范围、本特性零改动它；探测 not-ok 读数是通道选择的输入（落 `stdio` 并具名回退），不停线派发、不改变既有失败处置。C-031 同步改述（「附加项」→「附加段（独立判定）」） |
| `r2-wp04-F003` | —（analyze 两位数字 ID 按命名空间约定不复写） | **已修**：§ Q6 的 § The super↔sub Protocol 行给六个字段逐一补值域、落点与 owner 指针（`channel` / `channel_reason` → `data-model.md` E-3 / E-1 与 C-006；`capability_reading` / `capability_reason` → E-2，选择记录取值 MUST 与所引用 E-4 同名读数一致；`channel_preference` → `requirements.md` FR-003 为具名定义 owner、落点 E-3；`capability_probe_ref` → E-3 / E-4）；「全部落在 attempt / sidecar 附加字段」按选择记录面表述，与 E-4 探测记录面并存不矛盾 |
| `F-58` | `r2-wp04-F004` | **已修**：§ Q6 增加「新增节（唯一）」段——owner 页新增恰一节 `## Communication Channel (通信通道)`，位置为 § The super↔sub Protocol 之后、§ Termination 之前；表内各「零改动」只指既有节；§ Zero Second Mechanism 行的边界声明义务改指该新增节；§ Q3.d 第 1 组的值域指针同步指向该节（一并消解 `E-34` 的指针悬空） |
| `A-10`（C-074 半边） | `wp04-F002`（第 2 轮承接 `F-56`） | **裁定为「是 C-074 残留」并已修**：`research.md:316` 的 `completed` 是结算值域的成员名、「封闭四机制」是该节独立验证机制集的成员计数，两者均被 C-074「MUST NOT 复述其成员名或成员计数」禁止（指针：`contracts/research.contract.md` C-074 ↔ owner 页 § Termination 的 Settlement Values 表）；该行已改为纯指针句（结算值域、每值正证据要求与其独立验证机制集「由该节拥有，本节不复述」） |
| `A-02`（C-055 半边） | `wp03-F005`（第 2 轮承接 `A-13`） | **已修**：C-055 增加**词表治理规则**——① FR-021 的成员集是审计口径唯一 owner（本条判据、SC-007 计数与契约测试均以它为准）；② owner 页 § Zero Second Mechanism 的成员名归该节，C-015 对它是兼容义务、不进 SC-007 计数；③ 比对规则（实现前逐成员映射 FR-021 → owner 页词表；「无对应」仍按 FR-021 审计；owner 页独有条目只走兼容义务；相反判定以 FR-021 为准并在 owner 页通道节具名记录）。C-079 的六成员内联改为按指针引用 FR-021（第三个词表副本删除） |
| 对齐 `863ad2a3c` | — | `feature-ref.md` 的 SC-001 / SC-003 / SC-004 / SC-005 / SC-006 / SC-007 / SC-009 / SC-010 证据面按新判据更新（判别规则指针、FR-008 成员 ①–⑤ 指针、八格矩阵、定义源唯一性、owner 文件映射、机制→文件方法、`Action` 列来源、`sync-mirrors.py --check` 命令）；C-001 / C-022 / C-051 / C-053 守卫 / C-062 / C-064 补 requirements 度量口径与成员集指针；`quickstart.md` 场景 1 / 2 / 3、`data-model.md` 不变量 2 与 `plan.md` § 摘要 / § 新需求基线 FR-032 行同步 |

**登记为 tasks 阶段写域**（本阶段只读 `tasks.md`，不改）：`tasks.md` 的「六格矩阵（3 读数 × 2 声明）」表述（T005 / T019 / T026 / T055 与 Plan-Derived Coverage 第 24 / 29 行）与「MUST NOT 构成第七格」句（T026）对应旧 SC-004；新 SC-004 为八格矩阵（四个读数格 × 2 声明），tasks 阶段须按 C-006 / C-038 的新文本重对齐上述各行与夹具数据描述。

**误判判定**：本次逐条核对的条目中**无**误判——`E-28` / `F-45` / `F-56` / `F-57` / `F-58`、`r2-wp04-F003` 与 `A-10`（C-074 半边）/ `A-02`（C-055 半边）全部成立并已就地修复。
