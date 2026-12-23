# Data Model — 130-mieb-bounded-overdelivery

**Spec**: `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`
**Feature**: 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**Status**: Phase 1 设计记录。实现后运行时 owner 为 `shared/definitions/mieb-definitions.md`（含义）与 `shared/declarations/facts/mieb-activation.yaml`（机器可读值域）；此后本文不得被读作第三定义点。

本文所有令牌是 plan 阶段设计。**facts 条目拥有机器域**（判决令牌、逐判决类别允许量、degree 度量与阈值、per-run 上限、投影字段集、类与 disposition 域、三组封闭理由集）；**owner 文档拥有含义与增量集谓词**；**引擎只拥有其输入文档的 schema 与具名度量的算法**，绝不持有所声明令牌的副本（唯一 fail-closed 词汇豁免见 I-12）。契约测试交叉断言条目域与 owner 成员集一致。

## E-1 — MIEB owner 文档

单一含义 owner：概念与目的、封闭五成员增量集（每成员一条可判定谓词与必需证据类型）、小步界规则、仅校正裁定上限、非目标、证据门、两个上下文投影、判决与 degree 含义、降级状态、读数 schema 与五个边界。位于 `shared/definitions/mieb-definitions.md`（镜像 `.specify/shared/definitions/mieb-definitions.md`）。其每个机器可读域都经引用 facts 条目抵达，MUST NOT 复述条目成员。

## E-2 — 声明事实条目（`mieb-activation`）

一个 `mapping` fact，位于 `shared/declarations/facts/mieb-activation.yaml`（镜像 `.specify/shared/declarations/facts/mieb-activation.yaml`），经 `scripts/python/declaration_reader.py` 读取。`kind: mapping`；`fact: mieb-activation`（[[STR-006]]）；必需键 `fact` / `kind` / `statement` / `consumers` / `former_carriers`。

| Statement 键 | 内容 | 规则 |
|--------------|------|------|
| `verdicts` | 有序表 `off`、`small`、`bounded-max` | 封闭判决域（FR-012）；成员集合与封闭域不一致（缺成员或含多余成员）为 `facts-invalid` |
| `evaluation_states` | `evaluated`、`not_evaluated` | 读数状态域（FR-014） |
| `category_allowance` | verdict → 有序类别表 | `off: []`；`small`：三个修复类（`typo`、`omission`、`semantic-error`）；`bounded-max`：全部五个（FR-012） |
| `degree` | `metric: grounding-gap-keys`（[[STR-007]]）+ `bounded_max_at: 3` | 声明规则与阈值（FR-013）；非整数或值 < 2 为 `facts-invalid`；标定值 3 由 plan 定稿 |
| `small_step` | `per_run_cap: 3` | per-run 应用上限（FR-005）；非整数或值 < 1 为 `facts-invalid`；标定值 3 由 plan 定稿 |
| `projection` | `fields`、`item_fields`、`item_states` | 投影字段集（FR-010，FR-016） |
| `candidate_classes` | `correction`、`decision` | 声明 class 域（FR-006） |
| `dispositions` | `accepted`、`rejected` | 封闭 disposition 集（FR-018） |
| `reading_reasons` | `no-grounding`、`grounding-available` | 运行级理由域（FR-009） |
| `rejection_reasons` | E-9 的八个拒绝令牌 | 封闭（FR-018） |
| `not_evaluated_reasons` | E-10 的十三个降级令牌 | 封闭（FR-014） |

五个增量类别令牌由 `category_allowance` 的取值命名（其并集是引擎校验候选的封闭类别全域）；owner 文档定义每个成员的含义与谓词，且不存在第三份列表。标定方向为条目 → 夹具：`tests/fixtures/mieb/layer/` 两份声明层副本按 `bounded_max_at: 3`、`per_run_cap: 3` 作者化。

## E-3 — User-submitted 投影

瞬态只读视图，得自用户消息及其声明附件；绝不持久化；只携带声明字段与来源指针，绝不携带原始对话内容（FR-010，FR-023 按指针）。

| 字段 | 内容 | 规则 |
|------|------|------|
| `items` | E-5 item 数组 | 每个任务陈述 / 约束 / 期望结果 / 附带输入主题一个 item，key 为用户陈述的稳定元素 key（陈述、选项、路径、步骤或字面量）；这些 key 集合即 FR-004 与 E-6 判定成员资格的用户陈述范围 |
| `explicit_decisions` | 元素 key 数组（可为空） | 用户有意选择的 key；候选 `element` 列于此则被拒 `reverses-explicit-decision`（FR-007） |

用户消息永不是接地证据：user item 的 `source` 是符号指针（如 `user-message` 或附件路径），引擎绝不把它计入 agent 持有证据。

## E-4 — Agent-held 投影

瞬态只读视图，得自活动上下文组合（`shared/definitions/context-management-definitions.md` 按指针）加本地项目证据。

| 字段 | 内容 | 规则 |
|------|------|------|
| `items` | E-5 item 数组 | agent 持有证据的每个稳定主题一个 item |

agent item 的 `source` MUST 满足 C-06 的单一可解析谓词——相对所选仓库根、命名存在常规文件、解析 `..` 与符号链接后规范路径仍在根内；否则按未有效观察计并从 degree 排除（fail closed 为无证据，FR-010）。

## E-5 — 投影 item

| 字段 | 内容 | 规则 |
|------|------|------|
| `key` | 非空稳定字符串 | 主题 key；degree 计数按精确相等合并 |
| `source` | 非空声明指针 | 绝不含原始内容 |
| `state` | `observed` / `missing` / `unreadable` | 声明状态；引擎重观察 agent 的 `observed` 声明（C-12） |

引擎的**有效状态**：agent item 仅当其 `source` 解析为可读文件时有效状态等于声明的 `observed`，否则该 item 按未有效观察计并从 degree 排除——读数不回显 item 级状态。user item 保留其声明状态（其来源不是接地证据）。结构缺陷（字段缺失或类型错）是 `*-incomplete` 降级，绝非有效状态。

## E-6 — 候选增量

一个被提议的超量交付改动，作为输入提供。

| 字段 | 内容 | 规则 |
|------|------|------|
| `id` | 非空字符串，运行内唯一 | 披露中的候选身份 |
| `category` | 类别全域成员 | 全域之外 → `outside-delta-set`（FR-004） |
| `class` | `correction` 或 `decision` | 机械强制；语义分类被披露（FR-006） |
| `element` | 非空字符串 | 单一指令元素；MUST 是 user 投影 items 的 key（用户陈述范围），否则拒 `not-in-user-scope`；已接受增量按元素唯一（FR-004，FR-018） |
| `change` | 非空单行描述 | 被披露的编辑 |
| `evidence` | 仓库相对路径字符串数组（可为空） | 每个指针按 C-06 单一可解析谓词判定；部分可解析列表保留可解析指针；接受须至少保留一个（FR-008） |
| `bearing` | 非空字符串 | agent 关于证据如何支撑改动的理由；被披露、可评审、引擎绝不判定（FR-008） |

## E-7 — 激活 degree

由 E-4 经条目命名度量（`grounding-gap-keys`）计算的**非负整数**：**持有至少一个有效状态为 `observed` 的 agent item 的 distinct `key` 数量**。user 投影绝不进入计数——其作用为激活资格（两投影均在位且结构良好）加范围与 explicit-decision key。degree 为 0 当且仅当 agent 不持有可解析本地证据；绝非估计。判决由 degree 经条目阈值 `bounded_max_at`（整数 ≥ 2）导出：`0` → `off`；`1 … bounded_max_at-1` → `small`；`degree >= bounded_max_at` → `bounded-max`（FR-013，FR-012）。

## E-8 — 激活判决

`off`、`small`、`bounded-max` 之一（按允许量递增）。`off` 不允许任何类别并蕴含 degree 0；`small` 允许三个修复类；`bounded-max` 允许全部五个。每个判决受同一小步界约束；`bounded-max` 绝不意味着无界。独立降级状态 `not_evaluated` 不是判决（FR-012，FR-014）。

## E-9 — Disposition 与拒绝理由

每个候选恰得 `{accepted, rejected}` 中一个 disposition。拒绝恰携一个理由，按声明的评估顺序取首条匹配（接受行不携理由：候选行 `reason` 键在位且为 `null`，并携 `bound_index` 按接受顺序为 `1…n`；拒绝行的 `reason` 为下表一个令牌、`bound_index` 键在位且为 `null`）：

| 顺序 | 理由令牌 | 谓词 |
|------|----------|------|
| 1 | `decision-not-eligible` | 候选声明 `class` 为 `decision`（FR-006） |
| 2 | `outside-delta-set` | category 在条目类别全域之外（FR-004） |
| 3 | `not-in-user-scope` | element 不是 user 投影 items 的 key（FR-004） |
| 4 | `reverses-explicit-decision` | element 列于 user 投影 `explicit_decisions`（FR-007） |
| 5 | `duplicate-element` | element 在本运行已被先前的接受占用（FR-018）；先前被拒候选不占用 element |
| 6 | `no-grounding-evidence` | 无声明证据指针满足 C-06 可解析谓词（FR-008） |
| 7 | `beyond-category-allowance` | category 不在判决允许量内（FR-012） |
| 8 | `beyond-step-bound` | 接受将越过 `small_step.per_run_cap`（FR-005） |

畸形候选（必需字段缺失/为空/错类型、重复 `id`）是 E-10 的输入错误，绝非拒绝（FR-018）。

## E-10 — 读数与降级状态

| 字段 | 内容 | 规则 |
|------|------|------|
| `evaluation_state` | `evaluated` / `not_evaluated` | 降级显式，绝不伪装为 `off`（FR-014） |
| `verdict` | E-8 令牌或 null | 恰在 `not_evaluated` 时为 null |
| `degree` | E-7 整数或 null | 恰在 `not_evaluated` 时为 null；恰在 `off` 时为 0 |
| `reason` | evaluated 时为 `reading_reasons` 成员；否则为 `not_evaluated_reasons` 成员 | 声明理由码 |
| `grounding_evidence` | 已接受增量的已排序去重证据指针 | 无接受时为空 |
| `candidates` | 每输入候选一行 E-9 行（`not_evaluated` 时为空） | 值域闭合：`accepted` 行 `reason = null`、`bound_index ∈ 1…n`；`rejected` 行 `reason` 为拒绝令牌、`bound_index = null` |
| `disclosure` | E-11 | 已应用行加固定句 |

封闭 `not_evaluated_reasons` 集：`facts-missing`、`facts-unreadable`、`facts-incomplete`、`facts-invalid`、`user-projection-missing`、`user-projection-unreadable`、`user-projection-incomplete`、`agent-projection-missing`、`agent-projection-unreadable`、`agent-projection-incomplete`、`candidate-input-missing`、`candidate-input-unreadable`、`candidate-input-incomplete`。降级输入按 facts → user 投影 → agent 投影 → 候选输入 顺序判定，first defect wins。`not_evaluated` 读数接受零候选并以输入错误状态（2）退出。

候选行字段（封闭十键）：`candidate`、`disposition`、`reason`、`category`、`class`、`element`、`change`、`evidence`、`bound_index`、`bearing`。其中 `accepted` 行 `reason` 为 `null`、`bound_index` 按接受顺序为 `1…n`；`rejected` 行 `reason` 为 E-9 拒绝理由令牌之一、`bound_index` 为 `null`。

## E-11 — 运行披露

由同一引擎从同一读数发射，使运行披露与报告面携带同一字段词汇（FR-017，FR-026）。

| 字段 | 内容 | 规则 |
|------|------|------|
| `applied_deltas` | 按 `bound_index` 排序，每个已接受增量一行：`candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing` | 恰为 FR-017 字段清单；无接受时为空 |
| `no_over_delivery` | 固定句 [[STR-001]] 或 null | 恰在运行应用零增量且至少一个候选被拒 `no-grounding-evidence` 时为固定句，否则为 `null`（键在位，不缺席；FR-009 二进制运行级规则）。字面量是协议常量，由契约测试三向钉住，不是 facts 条目值域 |

## E-12 — 种子场景夹具

每例目录 `tests/fixtures/mieb/scenarios/<case>/` 持有 `user.json`、`agent.json`、`candidates.json`、`expected.json`（被断言读数字段）与 `evidence/`。五例：`typo`（small / degree 1）、`omitted-flag`（bounded-max / degree 3）、`semantic-error`（small / degree 2）、`no-evidence`（off / degree 0 / 固定句在场）、`over-reach`（small / degree 1 / 八拒绝类全播种 + cap 3 已接受）。降级夹具位于 `tests/fixtures/mieb/degraded/<reason>/`（16 树：12 个单树理由类 + 4 个 `facts-invalid-*` 变体树实例化第 13 个理由 `facts-invalid`）；变异夹具位于 `tests/fixtures/mieb/mutations/`（`verdicts-two.yaml`、`verdicts-four.yaml`；成员集合与封闭判决域不一致 → `facts-invalid`）；声明层夹具副本位于 `tests/fixtures/mieb/layer/`（`shared/` 与 `.specify/` 两形状）。

## 跨实体不变量

- **I-1**: `evaluation_state = not_evaluated` ⇒ `verdict = null`、`degree = null`、`grounding_evidence = []`、`candidates = []`、`applied_deltas = []`、`no_over_delivery = null`（封闭 schema 七键在位），退出 2（FR-014）。
- **I-2**: `degree = 0` ⇔ `verdict = off`，且 `reason = no-grounding`；固定句恰按 E-11 发射规则在场（零已应用增量加至少一个 `no-grounding-evidence` 拒绝），绝不只因 degree 0 在场（FR-009，FR-013）。
- **I-3**: 每个非 off 判决携带 `degree >= 1` 且 `reason = grounding-available`（FR-013）。
- **I-4**: 每个已接受增量的 category ∈ `category_allowance[verdict]`；`off` 不接受任何候选（FR-012）。
- **I-5**: 已接受计数 ≤ `small_step.per_run_cap`；超界候选被拒，绝不截断或丢弃（FR-005）。
- **I-6**: 已接受 `element` 值两两不同；`bound_index` 按接受顺序为 `1…n`（FR-018）。
- **I-7**: 每个已接受增量携带 ≥1 个可解析且可读证据指针，回显于 `applied_deltas` 与 `grounding_evidence`（FR-008）。
- **I-8**: 候选 disposition 顺序等于输入顺序；每个候选行值域闭合：`accepted` 行 `reason = null` 且 `bound_index` 为接受序 `1…n`，`rejected` 行 `reason` 恰为 E-9 一个拒绝理由令牌且 `bound_index = null`（FR-018）。
- **I-9**: 对相同输入的两次运行逐字节一致；引擎不写任何东西且不开 socket（FR-015）。
- **I-10**: 在 `evaluated` 状态下 degree 仅是 agent 投影的函数（user 投影只提供激活资格、范围与 explicit-decision key；`not_evaluated` 时 `verdict` 与 `degree` 为 `null`）；改变候选、或增删/重复一个同 key 的 user item 绝不改变判决或 degree（FR-013；bounded-max 零接受边界情形）。
- **I-11**: 机器面、人读面与披露携带同一封闭字段集；携带封闭集之外字段的读数是不完整读数缺陷——报告面拒绝渲染、在 stderr 点名字段并以输入错误状态退出，绝不强行规整（FR-017）。
- **I-12**: 引擎不携带条目令牌集或 cap 值的字面量副本（唯一豁免：facts 条目自身缺失/不可读/不完整/越域时的两行 fail-closed 词汇块 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS`，仅命名 `not_evaluated` 与 `facts-*` 理由，绝不咨询于已评估路径）；声明成员集合与封闭域不一致（缺失必需成员或含多余成员）或未知声明成员为 `facts-invalid`，必需结构键缺失/为空/错类型为 `facts-incomplete`，绝不默认判决（FR-011，SC-002）。
