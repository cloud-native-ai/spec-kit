# Contract: 保真台账与要件四类（ledger-and-classes）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**FR 覆盖**: FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016
**载体**: `shared/definitions/commission-fidelity-definitions.md`（§ 规范载体 / § 台账字段封闭集 / § 要件四类成员与判别程序 / § 回译程序）。

本契约规定 owner 文档四个内容节的可判定形态：台账字段封闭集与取值域、台账落点与排序、规范载体与两跳、要件四类与删除判别、回译四步与两类处置。它不规定五节骨架（归 `principle-and-owner.contract.md` C-05）与映射成员（归 `mapping.contract.md`）。

## 条款

- **C-07** (field closed set): § 台账字段封闭集 MUST 含一张表头行恰为 `| 字段 | 语义 | 必填条件 |` 的表，表体恰五行；第一列的代码跨度字段名 MUST 恰为 `source_span` / `kind` / `target_span` / `disposition` / `reason`（集合相等，不越集、不缺项）；每行「语义」与「必填条件」两列 MUST 非空。`disposition` 行的语义单元格 MUST 含限定语「丢弃处置」（与验收域的 `Disposition` 消歧；该限定义务源出 `research.md` C-D2）。守卫 MUST 从 owner 文档自身解析该集合，MUST NOT 在测试里硬编码第二份成员名单作为读入口（测试可在断言端携带期望值——宪法 XIV 的测试钉值）。(FR-007)
- **C-08** (value domains and required conditions): § 台账字段封闭集 MUST 以两行固定的取值域声明给出：`` `kind` 取值域（恰三值）：`carried` / `renamed` / `dropped` `` 与 `` `disposition` 取值域（恰三值）：`deferred` / `excluded-with-reason` / `asked` ``；并 MUST 载明全部五个字段的必填条件——`source_span`、`kind` 与 `target_span` 对所有条目恒必填（`target_span` 在 `kind = dropped` 时承载台账内的具名缺口位——被丢弃的片段仍有落点记录，与 `data-model.md` E-3 同此语义）；`disposition` 仅在 `kind = dropped` 时必填（其余情况 MUST NOT 出现）；`reason` 在 `kind = renamed` 或 `disposition = excluded-with-reason` 时必填。不满足必填条件（缺失必填字段、出现禁止字段或取值越域）的条目 MUST 被判为不完整台账；判定 MUST 可由一个完整性谓词复算。谓词判定集 MUST 至少覆盖以下十例分支负例，逐例判为不完整：①缺 `reason` 的 `renamed`（`renamed` ⇒ `reason`）；②对 `carried` 填 `disposition`（`disposition` 仅随 `dropped` 出现）；③越域 `kind`；④缺 `source_span`；⑤缺 `kind`；⑥`kind = carried` 而缺 `target_span`；⑦`kind = renamed` 而缺 `target_span`；⑧`kind = dropped` 而缺 `target_span`（`target_span` 恒必填的跨类别判别样本——把它误实现为条件必填时本例转绿即违）；⑨`kind = dropped` 而缺 `disposition`（`dropped` ⇒ `disposition`）；⑩`kind = dropped`、`disposition = excluded-with-reason` 而缺 `reason`（`excluded-with-reason` ⇒ `reason`）。正例（`source_span` 在场、`kind = dropped`、`target_span` 为具名缺口位、`disposition = excluded-with-reason`、`reason` 在场）判为完整。(FR-008)
- **C-09** (ledger placement and ordering): 台账 MUST 落在转述工件自身（thinking 摘要 / 任务 brief / 派发载荷 / 评审记录中的转述发生处），MUST NOT 新建集中台账存储、第二登记系统或第二状态面。既有 session 记忆条目与 task brief 只是承载位置：台账随载体共存，保留与回收随载体既有生命周期（MUST NOT 为台账另立保留规则）；载体回收不构成「静默丢弃」——该禁止针对转述时的未记录。载体不因承载而成为字段语义 owner。条目排序 MUST 按原文顺序（`source_span` 在原文中的出现序）。§ 台账字段封闭集 MUST 载明上述落点与排序规则。(FR-009)
- **C-10** (canonical carrier): § 规范载体 MUST 定义原文保留位置（session / task brief / `requirements.md` 的 `Input` 字段）与提示词引用方式（内嵌原文块 + 稳定 id，或路径锚点两种形态），并 MUST 覆盖同语摘要与跨语言转译两跳的同一义务（第二跳不因第一跳而豁免）。(FR-010)
- **C-11** (load-bearing classes and discriminator): § 要件四类 MUST 定义四类要件（范围量词 / 质量约束 / 受众与受益 / 情态与顺序）的成员与成员判据，并 MUST 给出可复算判别程序——**删掉它，交付物会不会变？会变即要件**；判别程序 MUST 包含两个具体判据：「入口 ≠ 范围」与「示例 ≠ 全集」。四类以 `### 要件 N：<名>`（N = 1…4）分节，节数恰四。(FR-011)
- **C-12** (class samples): § 要件四类 MUST 为每类各载一个「删除后交付物改变」样例与一个「删除后不改变」反例；样例以固定标签行承载——每节恰一行以 `- changes: ` 开头、恰一行以 `- unchanged: ` 开头。解析结果对每类 MUST 恰 `changes = 1`、`unchanged = 1`。(FR-012)
- **C-13** (terminology merge ban): 术语归一 MUST NOT 抹掉用户区分过的两个词；owner 文档 MUST 载明：未经确认，「设计模式」与「设计模型」MUST NOT 合并（案例事实），该禁令句 MUST 可定位。(FR-013)
- **C-14** (four back-translation steps): § 回译程序 MUST 定义恰四步——重建 → 逐要件 diff → 按台账 kind 分类 → 处置；步骤以 `### 步骤 N：<名>`（N = 1…4）分节，每节 MUST 含 `- 输入：`、`- 输出：`、`- 判定：` 三行且非空。步骤名 MUST 与上述四步对应（重建 / diff / 分类 / 处置）。(FR-014)
- **C-15** (timing and dispositions): § 回译程序 MUST 声明回译发生在「据转述行动之前」；重建不出的片段 MUST 进入台账（MUST NOT 静默）；改变范围、质量或受众的缺口 MUST 以提问（交互式）或具名裁定（无人值守）处置，MUST NOT 静默压缩后继续。两条禁止（静默压缩 / 静默丢弃）与两类处置 MUST 成文可定位。(FR-015)
- **C-16** (both hops, no second-hop exemption): 交互式与无人值守同规，且两跳同规：§ 回译程序 MUST 载明第二跳 MUST NOT 以「第一跳已保真」为由免除台账与回译；跨语言载荷 MUST 携带原文锚点，使执行层能独立发现漂移。(FR-016)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-07 | FR-007 | `test_commission_fidelity.py::test_ledger_field_closed_set` |
| C-08 | FR-008 | `::test_ledger_value_domains_and_required_conditions`、`::test_ledger_completeness_negative_cases` |
| C-09 | FR-009 | `::test_ledger_placement_and_ordering` |
| C-10 | FR-010 | `::test_canonical_carrier_forms` |
| C-11 | FR-011 | `::test_load_bearing_classes_and_discriminator` |
| C-12 | FR-012 | `::test_class_samples_one_changes_one_unchanged` |
| C-13 | FR-013 | `::test_terminology_merge_ban` |
| C-14 | FR-014 | `::test_back_translation_four_steps` |
| C-15 | FR-015 | `::test_back_translation_timing_and_dispositions` |
| C-16 | FR-016 | `::test_both_hops_anchor_obligation` |

## 守卫义务

- C-07 / C-08 的守卫从 owner 文档解析字段表与两行取值域声明，再以测试钉值（五字段、3/3 取值域、五字段必填条件、语义与必填条件两列的非空性、`disposition` 语义的「丢弃处置」限定语）断言集合相等；C-08 的分支负例集（至少十例，含逐分支判别样本与 `target_span` 恒必填的跨类别样本，见 C-08）与一例正例以纯数据字典在测试内构造并过完整性谓词，不读取 owner 文档以外的任何输入。
- C-09 / C-10 / C-13 / C-15 / C-16 的断言对象是固定短语与结构：落点与载体从属句、两种引用形态句、合并禁令句、两类处置与两条禁止句、两跳同规句与原文锚点义务句。测试 MUST 断言这些语义锚存在，MUST NOT 断言整段散文逐字（措辞漂移不是契约失败，语义锚缺失才是）。
- C-11 / C-12 / C-14 的解析器只依赖固定文法（`### 要件 N：` / `- changes:` / `- unchanged:` / `### 步骤 N：` / `- 输入：` 等）；变异方向：删一个 `changes` 行、复制出第二个 `unchanged` 行、删除一步的判定行 → 对应断言转红；复原转绿。
- 本契约的全部断言只判文档结构与封闭集，不判运行时行为；不构成 linter、评分器或登记系统（FR-023）。
