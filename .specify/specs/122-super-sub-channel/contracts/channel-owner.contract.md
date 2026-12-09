# Contract: 通道 owner 页（channel-owner）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-015, FR-021
**载体**: `shared/definitions/superagent-definitions.md`（唯一 owner，就地扩展；A-01 裁定 MUST NOT 新建平行定义页）

本契约规定通道概念、封闭通道分类、通道选择规则与能力读数语义在 owner 页上的**落地形态**，以及该页与既有节（§ The super↔sub Protocol、§ Termination、§ Carrier Evidence、§ Zero Second Mechanism）的边界。它不重定义任何既有语义。

## 条款

- **C-001** (owner 位置): 通道概念、封闭通道分类、通道选择判定规则、能力读数与其失败读法、载体形态描述符集，其规范性定义正文 MUST 恰有一处，位于框架源 `shared/definitions/superagent-definitions.md` 新增的 `## Communication Channel (通信通道)` 一节。该节 MUST NOT 在任何其他文件被复述；其余位置一律按路径引用。判据：对该节成员集做全仓定义性正文计数，计数为 1。 (FR-001, FR-002)

- **C-002** (封闭分类): 通道分类的成员集 MUST 恰为两个机器标识 `protocol`（协议通道）与 `stdio`（标准流通道）。新增成员 MUST 走 owner 页修订；实现侧 MUST NOT 自行扩集。 (FR-001)

- **C-003** (管辖范围边界): owner 页 MUST 声明通道只管辖**结构化回传与消息分类的载体**；完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）与通道无关，在两条通道下 MUST 同样在场且零改动。 (FR-015)

- **C-004** (不可采用形态): 会移除或替换完成判定路径的协议形态 MUST NOT 被采用，按具名回退处理（读数 `unsupported`，理由 `transport-conflicts-completion-path`）。 (FR-015)

- **C-005** (选择规则唯一 owner 与机械可判定): 通道选择的判定规则 MUST 恰有一处 owner（同一节），且 MUST 机械可判定——输入为能力读数与派发声明，输出为通道身份与理由。规则 MUST NOT 由执行体自述、执行体类型、模型、工具清单或提示词措辞决定。 (FR-003)

- **C-006** (选择规则封闭表): 判定规则 MUST 是下表的完整投影，不得增删格：`channel_preference = stdio-only` → `stdio` / `declared-stdio-only`（读数任意）；`channel_preference = auto` 且读数 `supported` → `protocol` / `capability-supported`；`auto` 且 `unsupported` → `stdio` / `capability-unsupported`；`auto` 且 `undetermined` → `stdio` / `capability-undetermined-conservative`。`channel_reason` 的封闭取值域恰为这四个值。 (FR-003, FR-013, FR-014)

- **C-007** (读数封闭域): 能力读数 MUST 恰为 `supported` / `unsupported` / `undetermined` 三个值；`undetermined` MUST 按保守回退处理（回退 `stdio` 并记录理由），MUST NOT 阻塞派发，MUST NOT 猜测为 `supported`。 (FR-009, FR-010)

- **C-008** (失败读法具名): 每一种探测结果 MUST 有具名读法；理由取值域恰为 `cli-not-found` / `no-protocol-surface-declared` / `transport-conflicts-completion-path` / `envelope-requires-port` / `admissible-carrier-declared` / `envelope-unverifiable` / `surface-unreadable` / `surface-timeout`。MUST NOT 以静默默认值代替任何一种。 (FR-009)

- **C-009** (协议面描述符集与载体形态判定): owner 页 MUST 拥有两张封闭表，且只有这两张表。

  **表一 · 协议面描述符集**（按协议标识成键；标记集合取）：

  | 协议标识 | 合取标记集 | 该协议规范规定的载体形态 |
  |----------|------------|--------------------------|
  | `acp` | `session/prompt` ∧ `session/new` ∧ `agentCapabilities` ∧ `authMethods` | `stdio-protocol` |
  | `a2a` | `agent-card.json` ∧ `A2A-Version` ∧ `SendStreamingMessage` | `http-port-protocol` |

  **表二 · 载体形态判定表**（按载体形态成键）：

  | 载体形态 | 读数 | 理由 |
  |----------|------|------|
  | `stdio-protocol` | `unsupported` | `transport-conflicts-completion-path` |
  | `http-port-protocol` | `unsupported` | `envelope-requires-port` |
  | `local-socket-protocol` | `supported` | `admissible-carrier-declared` |
  | `undeclared-carrier` | `undetermined` | `envelope-unverifiable` |

  形态 `local-socket-protocol`（随派发起止、不留跨运行持久状态的本地套接字或 fd 对）是**保留的可采纳形态**：当前没有任何已知 agent 间协议以它为规范载体，因此表一没有任何行映射到它；一个协议一旦以该形态落地，其登记是一次 owner 页修订。协议标识的官方写法、其规范规定的传输层与本框架约束的对照事实归 `research.md`，owner 页 MUST NOT 形成第二份协议事实表。 (FR-001, FR-003, FR-009, FR-030)

- **C-010** (读数来源唯一性): 「支持」读数 MUST 只来自确定性探测。既有 owner 声明的能力事实（如 `scripts/python/execution-config.py` 的 `CAPABILITY_MATRIX`）只能作为探测输入或候选面，MUST NOT 单独构成 `supported` 读数；与探测读数不一致时 MUST 以探测读数为准并具名记录该不一致。 (FR-011)

- **C-011** (通道身份为附加字段): 通道身份与选择理由 MUST 作为**附加字段**落在既有载体记录中（`data-model.md` E-3 的落点表）；MUST NOT 新建第二状态面、第二 registry 或第二存储根；既有记录格式零改动且仍可读。通道字段 MUST NOT 成为下行七字段之外的**第八个角色字段**——下行七字段的集合与顺序归本 owner 页 § The super↔sub Protocol，既有契约测试按出现顺序断言它们。 (FR-004)

- **C-012** (不复制既有语义): 通道节 MUST NOT 复制下行七字段、上行五要素、四类消息、结算七值或载体证据封闭表；一律按路径引用本 owner 页的既有节。 (FR-006)

- **C-013** (无新载体则无修订): 本特性**不引入新的回传载体**——通道维度只分类既有载体形态，未实现任何协议承载。因此 § Carrier Evidence 与 § Termination MUST 零改动，`scripts/python/role-edge-check.py` 与其契约测试 MUST 零改动。 (FR-005, FR-016, FR-020)

- **C-014** (条件修订义务保留): 若后续特性引入新的回传载体，其登记 MUST 经本 owner 页 § Carrier Evidence 与 § Termination 的一次显式有据修订，并同步判定引擎的契约测试；MUST NOT 在别处私建第二份载体表或第二份结算副本。本条款不授权本特性作该修订。 (FR-005)

- **C-015** (零第二机制和解): 通道节 MUST 声明：通道维度**不新增**持久化根、registry、第二渲染器、派发器、调度器、队列、transport 或通知通道；通道身份是既有载体记录上的附加字段，探测记录是既有派发日志目录下的逐件文件。据此 § Zero Second Mechanism **无需修订**——通道维度分类载体形态，本身不是 transport。若未来出现实际协议承载，该承载的形态边界 MUST 由一次显式有据的 owner 页修订解决，MUST NOT 以「未修订但已实现」的方式绕过。 (FR-007, FR-021)

- **C-016** (探测宿主面): 探测的输入、判定与失败读法的 owner 是本节；其**可执行形态**是 `scripts/python/channel-probe.py`；其**派发前宿主面**是 `skills/internal/run-agent/references/dispatch-preflight.md` 的附加探测段。MUST NOT 新建 registry 或第二能力面。 (FR-009, FR-012)

- **C-017** (术语边界): 通道节 MUST 声明本词的规范形为「通信通道（Communication Channel）」，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」混同。owner 页的 `## Terminology Boundaries` 表 MUST 增加一行指回本节。 (FR-025)

- **C-018** (指针面): `shared/definitions/subagent-definitions.md` MUST 增加恰一条指向通道节的指针行；`shared/definitions/framework-map.md` MUST NOT 被本特性改动。 (FR-002, FR-026)

- **C-019** (owner 页既有守卫不破): 通道节的正文 MUST NOT 携带 owner 页既有契约测试禁止的字面量集合（该集合由 `tests/contract/test_superagent_definitions.py` 与 `tests/contract/test_superagent_zero_mechanism.py` 拥有，本契约不复述），MUST NOT 复制九项 `role-transition` item-id slug，MUST NOT 引入 `## What a Subagent Is` 标题。框架源与运行时镜像 MUST 逐字节相同（经 `scripts/python/sync-mirrors.py`）。 (FR-026)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-001 | FR-001, FR-002 | `test_communication_channel.py::test_single_defining_body` |
| C-002 | FR-001 | `::test_closed_two_member_classification` |
| C-003 | FR-015 | `::test_channel_scope_boundary_stated` |
| C-004 | FR-015 | `::test_inadmissible_transport_named` |
| C-005 | FR-003 | `::test_selection_rule_single_owner` |
| C-006 | FR-003, FR-013, FR-014 | `test_channel_selection.py::test_selection_matrix_exhaustive` |
| C-007 | FR-009, FR-010 | `::test_reading_domain_closed` |
| C-008 | FR-009 | `::test_every_probe_outcome_named` |
| C-009 | FR-001, FR-003, FR-009, FR-030 | `test_channel_probe.py::test_protocol_descriptor_and_shape_tables` |
| C-010 | FR-011 | `::test_declared_fact_is_not_a_reading` |
| C-011 | FR-004 | `test_communication_channel.py::test_additive_fields_only` |
| C-012 | FR-006 | `::test_no_copied_protocol_semantics` |
| C-013 | FR-005, FR-016, FR-020 | `test_carrier_and_settlement.py::test_no_new_carrier_and_engine_untouched` |
| C-014 | FR-005 | `::test_conditional_revision_duty_preserved` |
| C-015 | FR-007, FR-021 | `::test_zero_second_mechanism_reconciliation` |
| C-016 | FR-009, FR-012 | `test_channel_probe.py::test_probe_host_surface` |
| C-017 | FR-025 | `test_communication_channel.py::test_terminology_boundary` |
| C-018 | FR-002, FR-026 | `::test_pointer_surface` |
| C-019 | FR-026 | `::test_owner_page_existing_guards_unbroken` |

## 守卫义务

- C-001 的计数单位是「通道分类成员集的规范性定义正文」：扫描全仓 `shared/`、`skills/`、`scripts/`、`templates/`、`docs/` 与 `.specify/` 运行时副本，断言定义性正文恰 1 处，其余出现位置均为路径引用。逆样本：在任一非 owner 文件种植一份成员枚举 → 红。
- C-006 的穷尽性以夹具矩阵逐格断言（`data-model.md` E-3 不变量 2）；矩阵外的输入组合不存在，逆样本：给出一条 `channel = protocol` 且读数 `undetermined` 的记录 → 红。
- C-013 的零改动以实现入口的基线读数比对：owner 页 § Carrier Evidence 与 § Termination 段落、`scripts/python/role-edge-check.py` 与 `tests/contract/test_role_edge_engine.py` 的字节 diff 为空。
- C-019 是承接既有守卫的**不破**义务，本契约不复述其字面量集合；实现阶段以既有契约套件相对实现入口失败名基线零新增为判据。
