# Contract: 通道 owner 页（channel-owner）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-020, FR-021, FR-025, FR-026, FR-030, FR-032
**载体**: `shared/definitions/superagent-definitions.md`（唯一 owner，就地扩展；A-01 裁定 MUST NOT 新建平行定义页）

本契约规定通道概念、封闭通道分类、通道选择规则与能力读数语义在 owner 页上的**落地形态**，以及该页与既有节（§ The super↔sub Protocol、§ Termination、§ Carrier Evidence、§ Zero Second Mechanism）的边界。它不重定义任何既有语义。

## 条款

- **C-001** (owner 位置): 通道概念、封闭通道分类、通道选择判定规则、能力读数与其失败读法、载体形态描述符集，其规范性定义正文 MUST 恰有一处，位于框架源 `shared/definitions/superagent-definitions.md` 新增的 `## Communication Channel (通信通道)` 一节。该节 MUST NOT 在任何其他文件被复述；其余位置一律按路径引用。判据：对该节成员集做定义性正文计数，计数为 1；「规范性定义正文」的判别规则（含允许例外集）归 `requirements.md` § Success Criteria 的度量口径，本契约按指针引用、不复述。**扫描范围**（消除「全仓」与「整个 `.specify/`」两种读法）：框架源树与其运行时镜像子树——`shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`src/`、`docs/` 以及 `.specify/` 下与之对应的镜像子树；**`.specify/specs/**` 显式排除**，因为该目录是本线的规格制品目录，其中的契约与计划写的是「owner 页 MUST 拥有什么」的**要求**，不是定义性正文。**要求投影声明**：本契约 C-002 / C-009 中出现的成员集与表是**对 owner 页内容的要求投影**，owner 页是唯一定义性正文；实现后 MUST NOT 把本契约的枚举读作第二份定义。 (FR-001, FR-002)

- **C-002** (封闭分类): 通道分类的成员集 MUST 恰为两个机器标识 `protocol`（协议通道）与 `stdio`（标准流通道）。新增成员 MUST 走 owner 页修订；实现侧 MUST NOT 自行扩集。 (FR-001)

- **C-003** (管辖范围边界): owner 页 MUST 声明通道只管辖**结构化回传与消息分类的载体**；完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）与通道无关，在两条通道下 MUST 同样在场且零改动。 (FR-015)

- **C-004** (不可采用形态): 会移除或替换完成判定路径的协议形态 MUST NOT 被采用，按具名回退处理（读数 `unsupported`，理由 `transport-conflicts-completion-path`）。 (FR-015)

- **C-005** (选择规则唯一 owner 与机械可判定): 通道选择的判定规则 MUST 恰有一处 owner（同一节），且 MUST 机械可判定——输入为能力读数与派发声明，输出为通道身份与理由。规则 MUST NOT 由执行体自述、执行体类型、模型、工具清单或提示词措辞决定。 (FR-003)

- **C-006** (选择规则封闭表): 判定规则 MUST 是 `requirements.md` FR-003 两步判定规则（第 1 步派发声明门先于第 2 步读数判定门，后步 MUST NOT 覆盖前步）的完整投影，不得增删格：`channel_preference = stdio-only` → `stdio` / `declared-stdio-only`（读数任意；本格压制任何能力读数）；`channel_preference = auto` 且读数 `supported` **且载体形态可采纳** → `protocol` / `capability-supported`；`auto` 且读数 `supported` **但载体形态不可采纳**（夹具矩阵的「支持但载体形态不可采纳」格）→ `stdio` / `capability-unsupported`，且 `capability_reason` MUST 点名载体形态理由；`auto` 且 `unsupported` → `stdio` / `capability-unsupported`；`auto` 且 `undetermined` → `stdio` / `capability-undetermined-conservative`。`channel_reason` 的封闭取值域恰为这四个值。 (FR-003, FR-013, FR-014, FR-032)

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

  形态 `local-socket-protocol`（随派发起止、不留跨运行持久状态的本地套接字或 fd 对）是**保留的可采纳形态**：当前没有任何已知 agent 间协议以它为规范载体，因此表一没有任何行映射到它；一个协议一旦以该形态落地，其登记是一次 owner 页修订。**表二的 `supported` 行只对应可采纳载体形态**——`supported` 读数的成立以 C-080 的可采纳条件为前提，因此表二 MUST NOT 出现「读数 `supported` 但该形态移除或替换完成判定路径、或落入 `requirements.md` FR-021 的零新增机制封闭成员集」的行。协议标识的官方写法、其规范规定的传输层与本框架约束的对照事实归 `research.md`，owner 页 MUST NOT 形成第二份协议事实表。 (FR-001, FR-003, FR-009, FR-030, FR-032)

- **C-010** (读数来源唯一性): 「支持」读数 MUST 只来自确定性探测。既有 owner 声明的能力事实（如 `scripts/python/execution-config.py` 的 `CAPABILITY_MATRIX`）只能作为探测输入或候选面，MUST NOT 单独构成 `supported` 读数；与探测读数不一致时 MUST 以探测读数为准并具名记录该不一致。 (FR-011)

- **C-011** (通道身份为附加字段): 通道身份与选择理由 MUST 作为**附加字段**落在既有载体记录中（`data-model.md` E-3 的落点表）；MUST NOT 新建第二状态面、第二 registry 或第二存储根；既有记录格式零改动且仍可读。通道字段 MUST NOT 成为下行七字段之外的**第八个角色字段**——下行七字段的集合与顺序归本 owner 页 § The super↔sub Protocol，既有契约测试按出现顺序断言它们。 (FR-004)

- **C-012** (不复制既有语义): 通道节 MUST NOT 复制下行七字段、上行五要素、四类消息、结算七值或载体证据封闭表；一律按路径引用本 owner 页的既有节。 (FR-006)

- **C-013** (无新载体则无修订): 本特性**不引入新的回传载体**——通道维度只分类既有载体形态，未实现任何协议承载。因此 § Carrier Evidence 与 § Termination MUST 零改动，`scripts/python/role-edge-check.py` 与其契约测试 MUST 零改动。 (FR-005, FR-016, FR-020)

- **C-014** (条件修订义务保留): 若后续特性引入新的回传载体，其登记 MUST 经本 owner 页 § Carrier Evidence 与 § Termination 的一次显式有据修订，并同步判定引擎的契约测试；MUST NOT 在别处私建第二份载体表或第二份结算副本。本条款不授权本特性作该修订。 (FR-005)

- **C-015** (零第二机制和解): 通道节 MUST 声明：通道维度**不新增** `shared/definitions/superagent-definitions.md` § Zero Second Mechanism 所禁止的任一成员（该节的成员名与边界由该节拥有，本契约按路径引用，MUST NOT 复述其成员清单）；通道身份是既有载体记录上的附加字段，探测记录是既有派发日志目录下的逐件文件。据此 § Zero Second Mechanism **无需修订**——通道维度分类载体形态，本身不是 transport。**字面消歧**：本线新增字段的字面名含 `channel` 一词，该词指通信通道分类成员（`protocol` / `stdio`），与该节禁止新增的「transport 或通知通道」不是同一对象；通道节 MUST 写一句显式边界声明使该消歧在 owner 页上可读。若未来出现实际协议承载，该承载的形态边界 MUST 由一次显式有据的 owner 页修订解决，MUST NOT 以「未修订但已实现」的方式绕过。 (FR-007, FR-021)

- **C-016** (探测宿主面): 探测的输入、判定与失败读法的 owner 是本节；其**可执行形态**是 `scripts/python/channel-probe.py`；其**派发前宿主面**按 `capability-probe.contract.md` C-031 抵达（本契约不重复定义宿主面位置与既有五族表的零改动成员集）。MUST NOT 新建 registry 或第二能力面。 (FR-009, FR-012)

- **C-017** (术语边界): 通道节 MUST 声明本词的规范形为「通信通道（Communication Channel）」，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」混同。owner 页的 `## Terminology Boundaries` 表 MUST 增加一行指回本节。 (FR-025)

- **C-018** (指针面): `shared/definitions/subagent-definitions.md` MUST 增加恰一条指向通道节的指针行；`shared/definitions/framework-map.md` MUST NOT 被本特性改动。 (FR-002, FR-026)

- **C-019** (owner 页既有守卫不破): 通道节的正文 MUST NOT 携带 owner 页既有契约测试禁止的字面量集合（该集合由 `tests/contract/test_superagent_definitions.py` 与 `tests/contract/test_superagent_zero_mechanism.py` 拥有，本契约不复述），MUST NOT 复制九项 `role-transition` item-id slug，MUST NOT 引入 `## What a Subagent Is` 标题。框架源与运行时镜像 MUST 逐字节相同（经 `scripts/python/sync-mirrors.py`）。 (FR-026)

- **C-080** (`supported` 读数的可采纳性前提): `supported` 读数 MUST 同时满足载体形态可采纳条件——命中的协议面**不移除、不替换**完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录），且其载体形态**不落入** `requirements.md` FR-021 的「零新增机制」封闭成员集。载体形态不可采纳时读数 MUST **降级**并按 `channel-selection.contract.md` C-036 留下具名理由与能力读数指针：探测层按 C-009 表二给出 `unsupported`（具名载体形态理由），或对 `undeclared-carrier` 形态给出 `undetermined` / `envelope-unverifiable`；MUST NOT 把该读数记为或保留为 `supported`。选择规则层若收到「`supported` + 载体形态不可采纳」的组合（夹具矩阵的该格），MUST 按 C-006 落 `stdio` 并点名载体形态理由。MUST NOT 以「探测读数为支持」为由采用不可采纳的载体形态。任何不满足该前提的「支持」来源（既有 owner 声明的能力事实、子代理自述、CLI 名称、执行体类型、模型、工具清单、提示词措辞）MUST NOT 构成协议优先的前提——它不进入 C-006 的选择规则。按本条的上述读法，字面实现不产出「通道 `stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」的记录（该形态是 C-006 / C-038 矩阵之外的形态，与 C-006 守卫的判定同一）；矩阵内合法的「通道 `stdio` 且读数 `supported`」形态只有 stdio-only 压制格（`channel_reason = declared-stdio-only`，读数任意、只进入能力读数指针），MUST NOT 被判为矩阵外形态。 (FR-032)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-001 | FR-001, FR-002 | `test_communication_channel.py::test_single_defining_body` |
| C-002 | FR-001 | `::test_closed_two_member_classification` |
| C-003 | FR-015 | `::test_channel_scope_boundary_stated` |
| C-004 | FR-015 | `::test_inadmissible_transport_named` |
| C-005 | FR-003 | `::test_selection_rule_single_owner` |
| C-006 | FR-003, FR-013, FR-014, FR-032 | `test_channel_selection.py::test_selection_matrix_exhaustive` |
| C-007 | FR-009, FR-010 | `::test_reading_domain_closed` |
| C-008 | FR-009 | `::test_every_probe_outcome_named` |
| C-009 | FR-001, FR-003, FR-009, FR-030, FR-032 | `test_channel_probe.py::test_protocol_descriptor_and_shape_tables` |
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
| C-080 | FR-032 | `test_channel_probe.py::test_supported_requires_admissible_carrier` |

## 守卫义务

- C-001 的计数单位是「通道分类成员集的规范性定义正文」：扫描范围按 C-001 声明的框架源树与其镜像子树（`.specify/specs/**` 显式排除），断言定义性正文恰 1 处，其余出现位置均为路径引用。逆样本：在该扫描范围内的任一非 owner 文件种植一份成员枚举 → 红。
- C-006 的穷尽性以 `channel-selection.contract.md` C-038 的八格夹具矩阵逐格断言（`data-model.md` E-3 不变量 2）；矩阵外的输入组合不存在，逆样本：给出一条 `channel = protocol` 且读数 `undetermined` 的记录 → 红；再给出「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」的落盘记录 → 红（C-080 的降级读法使该形态不可由探测产生，矩阵中的「支持但载体形态不可采纳」格只作选择规则层的夹具输入）；同时给出「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason = declared-stdio-only`」的 stdio-only 压制格记录 → MUST NOT 判红（C-006 首格与 C-038 矩阵内合法）。
- C-013 的零改动以实现入口的基线读数比对：owner 页 § Carrier Evidence 与 § Termination 段落、`scripts/python/role-edge-check.py` 与 `tests/contract/test_role_edge_engine.py` 的字节 diff 为空。
- C-019 是承接既有守卫的**不破**义务，本契约不复述其字面量集合；实现阶段以既有契约套件相对实现入口失败名基线零新增为判据。
- C-080 的逆样本：造一个命中协议标记集但载体形态会替换完成判定路径的夹具可执行文件，断言读数不是 `supported` 而是 `unsupported` + 具名载体形态理由（探测层降级成立）；再断言选择规则不因任何声明事实或自述把该读数提升为 `protocol`；并断言该夹具下落的记录不满足「通道 `stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」（矩阵外形态的计数为 0；该夹具的载体形态不可采纳，C-080 的降级使读数在任何派发声明下都不是 `supported`）。
