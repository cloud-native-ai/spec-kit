# Contract: 协议调研（research）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-008, FR-021, FR-029, FR-030
**载体**: `.specify/specs/122-super-sub-channel/research.md`（plan 阶段 Phase 0 产物）

本契约规定 `research.md` 必须承载的内容、证据形态与冲突处理规则。调研方法 owner 是既有 study-online / research 技能；本契约不复制其方法。

## 条款

- **C-071** (问题逐条承接): `research.md` 的问题集合 MUST 与本规格 § 调研问题 的七条逐条对应，每条有独立小节且可对照。 (FR-030)

- **C-072** (事实三元组): 每条外部事实 MUST 带 URL、发布/更新日期与访问日期三元组。缺任一项的陈述 MUST NOT 作为事实写入；无法取得日期时 MUST 显式写「来源未标注日期」。 (FR-030)

- **C-073** (协议事实维度): 对 A2A 与 ACP MUST 各自覆盖：传输层、消息模型、能力发现 / agent card、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理状态。 (FR-030)

- **C-074** (可表示性与缺口): `research.md` MUST 给出每种协议映射到本框架 super↔sub 语义时的可表示性与缺口，映射对象按路径引用 `shared/definitions/superagent-definitions.md` 的下行角色字段块、上行回传要素、消息类封闭集、结算值域与 § Carrier Evidence 封闭表；MUST NOT 在 `research.md` 复制这些表，MUST NOT 复述其成员名或成员计数。 (FR-030)

- **C-075** (缺口处置): 每个缺口 MUST 给出处置读法之一：扩展、映射为既有消息类、或判为不可表示而不采用。判为不可表示的 MUST 说明它落在哪一条约束上。 (FR-030)

- **C-076** (冲突如实记录): 来源冲突 MUST 如实记录两侧原文与各自 URL，MUST NOT 做调和式改写，也 MUST NOT 静默择一。 (FR-030)

- **C-077** (qodercli 探测事实): `research.md` MUST 记录以 `qodercli`（本机实测版本）为对象的协议面事实读数，以及确定性、零副作用、不占用端口的能力探测方法与不支持时的回退判据；探测方法 MUST 可复算。 (FR-008, FR-030)

- **C-078** (其它宿主 CLI 只记事实): 对 claude / codex / opencode / hermes / copilot 等宿主 agent CLI，`research.md` MUST 只做协议支持现状的事实记录，MUST NOT 给出适配承诺。 (FR-029)

- **C-079** (形态边界说明): `research.md` MUST 说明所选/所判定的协议形态如何满足 `requirements.md` FR-021 的「零新增机制」封闭成员集（按指针引用，MUST NOT 内联其成员或计数），以及探测如何满足零副作用与不占用端口；不满足的形态 MUST 记录为按具名回退处理，MUST NOT 以「协议通道需要」为由放宽边界。 (FR-021, FR-030)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-071 | FR-030 | `test_research_artifact.py::test_seven_questions_covered` |
| C-072 | FR-030 | `::test_every_external_fact_has_triple` |
| C-073 | FR-030 | `::test_protocol_dimension_coverage` |
| C-074 | FR-030 | `::test_representability_section_present` |
| C-075 | FR-030 | `::test_every_gap_has_disposition` |
| C-076 | FR-030 | `::test_conflicts_recorded_verbatim` |
| C-077 | FR-008, FR-030 | `::test_qodercli_reading_and_probe_method` |
| C-078 | FR-029 | `::test_no_adaptation_promise` |
| C-079 | FR-021, FR-030 | `::test_form_boundary_explained` |

## 守卫义务

- C-072 的检查是**结构**检查（每条外部事实行是否带齐三元组），不判断事实真伪；事实真伪由来源与冲突记录承担。
- C-074 的「不复制」判据是：`research.md` 中不得出现下行角色字段块、上行回传要素、消息类封闭集、结算值域或 § Carrier Evidence 表的**定义性正文**，也不得出现其成员名或成员计数的复述；出现路径引用是允许的。
- C-077 的探测方法 MUST 与 `capability-probe.contract.md` 的阶梯一致；两者不一致时以 owner 页与探测契约为准，`research.md` 记录的是事实与实测读数，不是第二份判据。
- C-078 的逆样本：在 `research.md` 出现「将为 X 适配协议通道」这类承诺句式 → 红。
