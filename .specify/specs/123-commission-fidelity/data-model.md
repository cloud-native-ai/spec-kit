# Data Model — Commission Fidelity（委托保真）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**Stage**: plan (Phase 1) · **Date**: 2026-12-10
**Owner constraint**: 本文件是**设计投影**（design projection），不是事实 owner，也不构成任何定义正文的第二出现。台账字段封闭集、取值域、必填条件、要件分类判据、回译程序与接触点封闭集的唯一运行时定义正文在 `shared/definitions/commission-fidelity-definitions.md`（框架源；镜像 `.specify/shared/definitions/commission-fidelity-definitions.md`）；本文件把成员集的唯一来源**让渡**给该路径（requirements SC-006 计数规则 (c) 的字面读法：仅当以规范语气自行给出成员枚举或域分配、且未让渡来源时才计入定义正文）。本文件与 owner 文档不一致时，owner 文档为准、本文件即过期。

本特性无运行时数据存储：全部实体是**文档形态与流程义务的逻辑模型**，用于固定守卫测试的解析对象与不变量。台账落点由 FR-009 约束（转述工件自身；不新建存储）。

## E-1 OriginalCommission（委托原文）

用户以自然语言给出的原始委托及其原语言——本特性的规范锚，任何投影不得取代它。

| Field | Name | Content | Source |
|-------|------|---------|--------|
| 原文文本 | `original_text` | 委托原文，逐字；含后续同委托补充段 | FR-001、FR-010 |
| 原语言 | `original_language` | 用户书写该委托所用的语言 | FR-010 |
| 稳定锚 | `stable_anchor` | 承载位置 + 稳定 id 或路径 + 节锚（用于提示词引用与回译比对） | FR-010、FR-015 |
| 承载位置 | `carrier` | session 条目 / task brief / `requirements.md` 的 `Input` 字段（既有先例） | FR-009、FR-010 |

## E-2 Restatement（转述）

行动前对委托的再表达——thinking 摘要、任务 brief、派发载荷、评审记录。每一次转述承载一份台账（E-3），且是回译（E-5）的输入。

| Field | Name | Content | Source |
|-------|------|---------|--------|
| 转述工件 | `artifact` | 转述发生的工件自身（台账随之共存，不另立存储） | FR-009 |
| 跳次 | `hop` | `same-language`（同语摘要）/ `cross-language`（跨语言转译）——两跳同规 | FR-016 |
| 原文锚点 | `anchor_ref` | 指向 E-1 的稳定锚；跨语言载荷 MUST 携带 | FR-016 |
| 台账 | `ledger` | E-3 条目集合，按 `source_span` 在原文中的出现序排列 | FR-009 |

## E-3 LedgerEntry（台账条目）

一次转述中一个原文片段的处置记录。字段封闭集恰五个；本表为投影，语义与必填条件的 owner 是 owner 文档 § 台账字段封闭集。

| Field | Name | 投影说明（角色；域与必填条件的定义正文归 owner § 2） | Source |
|-------|------|--------------------------------|--------|
| 原文片段 | `source_span` | 定位原文片段（行号或稳定锚） | FR-007、FR-009 |
| 处置种类 | `kind` | 该片段的处置种类；取值域与必填条件由 owner § 2 拥有 | FR-007、FR-008 |
| 转述落点 | `target_span` | 该片段在转述侧的落点（丢弃时为台账内的具名缺口位） | FR-007 |
| 丢弃处置 | `disposition` | 丢弃条目的处置；出现条件与取值域由 owner § 2 拥有 | FR-008 |
| 理由 | `reason` | 归一与具名排除的理由；必填条件由 owner § 2 拥有 | FR-008 |

**语义指针**：`carried` 原样承载；`renamed` 术语归一并 MUST 保留用户原词为别名（`reason` 记归一理由）；`dropped` 必须附处置并在 `excluded-with-reason` 时附理由。无台账的转述是缺陷；静默丢弃被禁止（FR-015）。术语归一 MUST NOT 合并用户区分过的两个词（FR-013；案例：「设计模式」/「设计模型」）。

**完整性谓词的逻辑投影**（判定语义归 owner § 台账字段封闭集；实现形见 `contracts/contract-test.contract.md` C-08）：条目完整 ⇔ 字段集 ⊆ 五字段 ∧ `source_span` / `kind` / `target_span` 非空 ∧ `kind` 在域内 ∧ (`kind = dropped` ⇒ `disposition` 在域内；否则无 `disposition`) ∧ (`kind = renamed` ⇒ `reason` 非空) ∧ (`disposition = excluded-with-reason` ⇒ `reason` 非空)。域与条件的具体成员不复述，以 owner § 2 为准。

## E-4 LoadBearingElement（要件）

删除后会使交付物改变的四类语义片段。分类与判别程序的 owner 是 owner 文档 § 要件四类成员与判别程序；本表只固定四类名与判别问句。

| 类别 | 成员判据（摘要） | 具体判据 | Source |
|------|------------------|----------|--------|
| 范围量词 | 所有 / 多种 / 至少 / 恰好 | 示例 ≠ 全集：举例不构成范围穷尽 | FR-011 |
| 质量约束 | 精准 / 严格 / 不得 | — | FR-011 |
| 受众与受益 | 供谁读、供谁复用 | — | FR-011 |
| 情态与顺序 | 可以 / 必须；入口 ≠ 范围 | 入口 ≠ 范围：「可以先从 X 入手」是入口，不是范围升格许可 | FR-011 |

**判别程序**：一问即可——**删掉它，交付物会不会变？会变即要件。** 每类在 owner 文档内各载恰好一个 `changes` 样例与一个 `unchanged` 反例（FR-012）。

## E-5 BackTranslationRun（回译校验）

据转述行动**之前**，从执行文本回译重建委托并与原文逐要件比对的校验动作。恰四步；每步有输入、输出、判定。

| 步骤 | Name | 输入 | 输出 | 判定 | Source |
|------|------|------|------|------|--------|
| 1 | 重建 | 执行文本 | 重建出的委托 | 重建不出的片段 MUST 进台账 | FR-014、FR-015 |
| 2 | 逐要件 diff | 重建委托 + 原文（E-1） | 缺口清单 | 逐要件比对，引用 E-4 | FR-014 |
| 3 | 按台账 kind 分类 | 缺口清单 | 分类后的缺口 | 每项落一个 `kind`（E-3） | FR-014 |
| 4 | 处置 | 分类后的缺口 | 处置记录 | 交互式以**提问**；无人值守以**具名裁定**并在收尾披露；MUST NOT 静默压缩后继续 | FR-014、FR-015 |

**两跳同规**：第二跳 MUST NOT 以「第一跳已保真」为由免除台账与回译；跨语言载荷 MUST 携带原文锚点，使执行层能独立发现漂移（FR-016）。

## E-6 RestatementSurface（转述接触面）

会发生「行动前转述」的流程位置。封闭集与其欠/不欠标注的唯一 owner 是 owner 文档 § 适用面映射；本表只作设计期读数投影。

| Field | Name | Content | Source |
|-------|------|---------|--------|
| 接触点标识 | `surface_id` | 该转述面的稳定标识 | FR-017 |
| 路径引用 | `path_ref` | 该面的仓库相对路径（+ 节锚） | FR-017 |
| 现状读数 | `owes_reading` | 映射时刻的「欠台账 / 不欠」读数 | FR-017 |
| 判据 | `criterion` | 一句话判据 | FR-017 |

成员集、逐行读数与聚合读数由 owner 文档 § 适用面映射单一拥有；本实体只声明记录形态，不复述成员清单与逐行判据（FR-019；本线设计判断的完整计数口径见 requirements SC-006 度量口径的例外集）。

**声明语义**：「欠台账」是映射时刻的现状读数，不是待办、改动指令或义务施加（A-03；clarify 复核）。本线 MUST NOT 修改上述任何文件（FR-018）。成员集增补须回 owner 文档更新声明集，且不得删减六项（A-05）。

## Relationships

```text
Restatement (E-2) n ──── 1 OriginalCommission (E-1)      [each restatement projects one original]
Restatement (E-2) 1 ──── 0..n LedgerEntry (E-3)          [every restatement owes a ledger]
LedgerEntry (E-3) n ──── 0..n LoadBearingElement (E-4)   [load-bearing spans must be carried or disposed]
BackTranslationRun (E-5) 1 ──── 1 Restatement (E-2)      [runs before acting on the restatement]
BackTranslationRun (E-5) n ──── 1 OriginalCommission (E-1) [rebuild compared against the original]
RestatementSurface (E-6) 1 ──── 0..n Restatement (E-2)   [a surface is where a restatement happens]
```

## Invariants

- **I-01** 原文即准：E-1 的原文与语言保留在流程记录中；任何摘要/转述/翻译是投影，MUST NOT 取代它（FR-010）。
- **I-02** 每一次转述欠一份台账；无台账的转述是缺陷；静默丢弃被禁止（FR-015）。
- **I-03** 台账条目的完整性按 owner 文档 § 台账字段封闭集的封闭集与必填条件判定（本文件不复述其成员与域）；不满足即不完整（FR-007、FR-008）。
- **I-04** 台账随转述工件共存；不新建集中存储/索引/第二状态面；条目按原文顺序（FR-009）。
- **I-05** 要件四类判别以「删掉它，交付物会不会变」为准；入口 ≠ 范围、示例 ≠ 全集（FR-011）。
- **I-06** 每类恰一个 `changes` 样例与一个 `unchanged` 反例（FR-012）。
- **I-07** 术语归一不合并用户区分过的两个词（FR-013）。
- **I-08** 回译恰四步、每步三要素；两跳同规；跨语言载荷携带原文锚点（FR-014、FR-016）。
- **I-09** 接触点封闭集有且仅有一个 owner（owner 文档 § 适用面映射）；其余位置按路径引用（FR-019）。
- **I-10** 映射是声明不是改动：本线变更集与接触点文件交集为空（FR-018）。
- **I-11** owner 文档与原则草案只互为指针：草案不含字段表；owner 不转述原则义务清单（FR-006）。
- **I-12** owner 文档框架源与 `.specify` 镜像逐字节一致；镜像经既有同步引擎生成（FR-004）。

## Validation rules (requirement trace)

| Rule | Assertion | Guard (planned) | FR |
|------|-----------|-----------------|----|
| V-01 | owner 文档五节各恰一次、标题逐字可定位 | `test_commission_fidelity.py::test_owner_document_five_sections` | FR-005 |
| V-02 | 镜像与框架源逐字节一致 | `::test_owner_mirror_byte_identical` | FR-004 |
| V-03 | 台账字段表解析结果恰五字段 | `::test_ledger_field_closed_set` | FR-007 |
| V-04 | kind / disposition 取值域与必填条件成立 | `::test_ledger_value_domains_and_required_conditions` | FR-008 |
| V-05 | 三条负例与一条正例的完整性判定与预期一致 | `::test_ledger_completeness_negative_cases` | FR-008 |
| V-06 | 要件四类成员判据与判别问句在场 | `::test_load_bearing_classes_and_discriminator` | FR-011 |
| V-07 | 每类恰一个 changes 样例 + 一个 unchanged 反例 | `::test_class_samples_one_changes_one_unchanged` | FR-012 |
| V-08 | 术语合并禁令在场 | `::test_terminology_merge_ban` | FR-013 |
| V-09 | 回译恰四步、每步输入/输出/判定齐备 | `::test_back_translation_four_steps` | FR-014 |
| V-10 | 两类处置与两条禁止在场 | `::test_back_translation_timing_and_dispositions` | FR-015 |
| V-11 | 两跳同规句与原文锚点义务在场 | `::test_both_hops_anchor_obligation` | FR-016 |
| V-12 | 映射表覆盖六个点名接触点，逐行标注与判据非空 | `::test_mapping_closed_set_coverage` | FR-017 |
| V-13 | 映射行形态完整、无重复、无幽灵项 | `::test_mapping_rows_shape` | FR-017 |
| V-14 | 原则草案含 owner 指针且零表行；owner 不转述原则义务清单 | `::test_principle_pointer_consistency`、`::test_principle_draft_has_no_field_tables` | FR-006 |
| V-15 | 台账落点与载体从属句、排序句在场 | `::test_ledger_placement_and_ordering` | FR-009 |
| V-16 | 规范载体两种引用形态与两跳覆盖句在场 | `::test_canonical_carrier_forms` | FR-010 |
| V-17 | 原则草案六义务项与 Rationale 逐字在场 | `::test_principle_draft_six_obligations_and_rationale` | FR-002 |
