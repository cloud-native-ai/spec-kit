# MIEB Bounded Over-Delivery — Make It Even Better（我可以做的更好）

## Ownership（归属）

本文件是 MIEB（Bounded Over-Delivery）的唯一含义 owner（single owner）：概念与目的（concept / 概念）、封闭增量集（delta set / 增量集）、小步界（small-step / 小步界）、自主裁定上限（decision ceiling / 裁定上限）、非目标（non-goals / 非目标）、证据门（evidence gate / 证据门）、上下文投影（projection / 投影）、读数 schema（reading schema）、激活判决（verdict / 判决）、降级状态（degradation state / 降级状态）与边界（boundaries / 边界）均只在此处定义含义与谓词，no other document defines these facts。

机器可读值域的唯一 owner 是 `.specify/shared/declarations/facts/mieb-activation.yaml`（运行时镜像 `.specify/shared/declarations/facts/mieb-activation.yaml`），经 `.specify/scripts/python/declaration_reader.py` 的 `load_fact` 读取；本文件只按路径引用该条目，绝不复述其成员清单、判决令牌集合、理由令牌清单、投影字段名清单、阈值或上限数值。

## Concept and Purpose（概念与目的）

MIEB（Make It Even Better / 我可以做的更好）是对「agent 在用户陈述之外还可以主动做得更好」这一问题施加有界约束的机制：它把用户提交的投影与 agent 持有的投影放在一起对照，测量 agent 持有的本地证据所开启的接地缺口，再在明确允许的范围内接受至多有限个原子校正增量；无本地可解析证据时，它按用户原话逐字执行并如实披露。

MIEB is a bounded over-delivery policy: it measures the grounding gap the agent holds beyond the user statement, permits only a small closed set of atomic, evidence-grounded corrections, and never expands scope or replaces the user's choices. 概念、词表与机器值域三面分工：含义与谓词归本文件，机器可读值域归 facts 条目，输入 schema、具名度量算法与机械判定行为归只读引擎 `.specify/scripts/python/mieb-assessment.py`。

## Allowed Delta Set（封闭增量集）

允许增量集封闭恰五个成员；每个成员只有一条可判定谓词与一条必需证据类型。每个候选 MUST 命名一个位于 user projection items 的 `key` 集合内的指令元素；命名其他元素者无论证据如何都 MUST 被拒 `not-in-user-scope`；类别在封闭集合之外者 MUST 被拒 `outside-delta-set`。`efficiency` 与 `safety` 的谓词裁定是 agent 的已披露责任，载于每个候选的 `bearing` 理由（可按 bearing 声明评审）；引擎只强制类别归属、用户范围、允许量与证据可解析性。集合只经修订本文件增长。

### typo

拼写、标点或语法缺陷的修正：改动修正一个预期元素中的文字缺陷，且不改变用户陈述的意图。

**Predicate**: 候选 `change` 只消除所命名元素中的拼写、标点或语法缺陷，且其修正不改变用户陈述的意图。

**Required evidence**: 固定该预期元素拼写或写法的权威文本或定义（本地可解析文件）。

### omission

用户陈述任务所需、由本地证据证明却在用户消息中缺失的前置条件或元素的补全。

**Predicate**: 候选补全用户陈述任务所必需、由本地证据证明却未出现在用户消息中的前置条件或元素。

**Required evidence**: 要求该缺失元素的本地记录（本地可解析文件）。

### semantic-error

与任务所依赖本地事实矛盾的陈述的更正（恰有一种修正读法保留用户陈述意图）。

**Predicate**: 用户陈述与任务所依赖的本地事实矛盾，且恰有一种修正读法保留用户陈述意图。

**Required evidence**: 与该陈述矛盾的那条本地事实记录（本地可解析文件）。

### efficiency

对用户陈述范围内一个指令元素的有界、可逆改动，只点名一个成本轴（耗时 / token 消耗 / 具名指标）、在引用测量记录上降低该轴且不改变所求结果；反转只恢复该元素原文本。

**Predicate**: 改动限定在用户陈述范围内的单个指令元素、点名一个成本轴、在所引测量记录上降低该轴且不改变所求结果，反转只恢复该元素原文本。

**Required evidence**: 该成本轴的引用测量记录（本地可解析文件）。

### safety

对用户陈述范围内一个指令元素的有界、可逆改动，移除 `.specify/shared/guidelines/confirmation-gates.md` 破坏性动作清单或治理保留清单中枚举的 hazard（在 bearing 理由中按指针引用）且不改变所求任务；清单之外的 hazard 不是 MIEB 增量。

**Predicate**: 改动移除 `.specify/shared/guidelines/confirmation-gates.md` 两份清单之一枚举的 hazard（bearing 理由按指针引用）且不改变所求任务，反转只恢复原元素文本。

**Required evidence**: 指向该 hazard 的清单指针（本地可解析文件）。

## Small-Step Bound（小步界）

小步界是原子的：每个增量 MUST 恰好改一个指令元素（one instruction element：一个字面量、选项、路径、步骤或一行）。每次运行的已应用计数 MUST NOT 超过 facts 条目声明的 `small_step.per_run_cap`；引擎读该值比较，绝不携带其数值副本。会越过上限的候选 MUST 被拒 `beyond-step-bound`，绝不截断、合并或静默丢弃（never truncated）；上限适用于每一档判决，包括激活判决的每一档。任何增量都不可能增加、移除或改写需求或验收判据（acceptance criterion）。

## Autonomous-Decision Ceiling（自主裁定上限）

MIEB 的自主上限只接纳校正（correction）：每个候选 MUST 声明其 `class`（取值域归 facts 条目的 class 域）；声明为 `decision` 的候选 MUST 被拒 `decision-not-eligible`，并留给既有决策治理 owner `.specify/shared/definitions/decision-definitions.md` 的决策类别、档案与传播，或按适用情形走对应路径。一个候选属于校正还是裁定的判据由 `.specify/shared/guidelines/fast-fail.md` § 分流判据 拥有——本文件只按路径引用，绝不复述其判据、清单或机械测试正文。语义分类及其理由逐候选披露（disclosed），误分类是评审发现（review finding），绝不静默通过。MIEB 不创建决策类别、编号、档案条目或台账。

## Non-Goals（非目标）

- 无范围扩张：位于 user projection items 的 key 之外的元素 MUST 被拒 `not-in-user-scope`。
- 不新增、移除或改写任何需求（requirement）或验收判据（acceptance criterion）：候选集只做单元素校正。
- 不推翻用户明确有意决定：列于 `explicit_decisions` 的元素 MUST 被拒 `reverses-explicit-decision`。
- 无静默增量：每个已应用增量 MUST 按读数 schema 的字段对外披露（disclosed），不得存在披露之外的隐形改写。
- 不越过上限或封闭集之外自主：超界候选拒 `beyond-step-bound`，集外类别拒 `outside-delta-set`。
- 不新增第二套决策、确认门、上下文层或遵从度机制，也不向任何既有 store 写入条目。

## Evidence Gate（证据门）

每个已接受增量 MUST 携带至少一个满足单一可解析谓词（single resolvability predicate）的接地证据指针：指针相对所选仓库根，命名一个存在的常规文件，其解析 `..` 部件与任意符号链接后的规范路径仍在根内；不可读文件 fail closed 为无证据。用户消息本身、agent 自身推断与裸断言永不是接地证据；部分可解析的证据列表只保留可解析指针（排序去重），接受要求至少保留一个，被丢弃的指针绝不回显。证据是否语义支撑增量由逐候选 `bearing` 理由披露，引擎只判定可解析性。

无证据时 agent MUST 逐字遵循用户陈述决定（零增量、不改写、不重新解释），运行披露 MUST 记录固定句 `no over-delivery: no grounding evidence`（[[STR-001]]），该句 MUST NOT be paraphrased（不得改写）。固定句发射是二进制运行级规则：恰在运行应用零增量（zero deltas）且至少一个候选因 `no-grounding-evidence` 被拒时记录，否则为 null。读数理由在 degree 为 0 时恰为 `no-grounding`，否则为 `grounding-available`。

## Context Projections（上下文投影）

评估只比较两个瞬态投影：user-submitted 投影（user projection，得自用户消息及其声明附件）与 agent-held 投影（agent projection，得自活动上下文组合与本地项目证据）。每个投影是 JSON 对象：user 侧携带 `items` 与 `explicit_decisions`（可为空数组），agent 侧携带 `items`；每个 item 携带 `key`、`source`、`state`。投影字段集、item 字段集与 state 取值域归 facts 条目拥有；投影只携带声明字段与来源指针，绝不携带原始对话内容，且永不持久化（never persisted）、不新增存储（不新增存储），并按指针受 `.specify/shared/definitions/context-management-definitions.md` 的层模型与无持久化规则约束。

agent item 的有效观察等于其声明的 `observed` 状态，仅当其 `source` 满足上述单一可解析谓词；否则该 item 按未有效观察计并从 degree 排除（读数不回显 item 级状态）。`unreadable` 与 `missing` 状态的 item 永不计入有效观察。user item 的 `source`（如 `user-message` 或附件路径）永不是接地证据，其状态只保留声明值。投影结构缺陷是降级状态而不是有效读数。

## Reading Schema（读数 schema）

读数在两个报告面（缺省人读面与 `--json` 机器面）携带同一封闭字段集，键按声明顺序输出。顶层七键：`evaluation_state`、`verdict`、`degree`、`reason`、`grounding_evidence`、`candidates`、`disclosure`。候选行十键：`candidate`、`disposition`、`reason`、`category`、`class`、`element`、`change`、`evidence`、`bound_index`、`bearing`；已接受行 `reason` 为 null 且 `bound_index` 按接受顺序为 1…n，被拒行 `reason` 为拒绝令牌且 `bound_index` 为 null。披露块两键：`applied_deltas` 与 `no_over_delivery`；已应用增量行七键：`candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing`。

降级读数携带同一顶层七键：`verdict` 与 `degree` 在位且为 null，`grounding_evidence` 与 `candidates` 为空数组，`disclosure.applied_deltas` 为空数组且 `disclosure.no_over_delivery` 为 null。渲染前必须校验读数：携带封闭 schema 之外字段（缺失、多余或次序不符）或 verdict/degree 与降级状态矛盾的读数，报告面 MUST 拒绝渲染、在 stderr 点名称违规字段并以退出码 2（input-error）退出，绝不强行规整（never coerces）。相同输入的二次调用 MUST 逐字节一致（byte-identical）；任何调用不写出持久化产物。人读面按全局基准读者书写，字段标签沿用本封闭 schema 的键名。

## Activation Verdicts（激活判决）

degree 是由 facts 条目命名度量 `grounding-gap-keys` 计算的非负整数：**持有至少一个有效观察（effective state 为 observed）的 agent item 的 distinct `key` 数量**。user projection 绝不进入该计数——它只为激活提供资格（eligibility：两投影在位且结构良好）与用户范围 key 及 explicit-decision key。判决由 degree 经条目整型阈值 `bounded_max_at` 导出：degree 0 时判决为 off；degree 从 1 到阈值减一的区间为 small；degree 大于等于阈值为 bounded-max。degree 0 当且仅当 off，每个非 off 判决携带 degree ≥ 1。每档判决的类别允许量从条目的 `category_allowance` 读取；每档判决受同一小步界约束，bounded-max 绝不意味着无界（never unbounded）。

### off

degree 0 时的判决：允许量为空，不接受任何候选，运行退回逐字行为；读数理由为 no-grounding。

### small

小步激活判决：在 degree 达到阈值之前成立；只允许该档允许量内声明的修复类别，且仍受小步界与每次运行上限约束。

### bounded-max

已测接地缺口达到阈值时的判决：允许量覆盖完整封闭增量集；它绝不意味着无界，仍受同一小步界与每次运行上限约束，且允许零接受候选。

## Degradation State（降级状态）

降级状态以 `not_evaluated` 显式声明，绝不报为 off 判决（never reported as off）、绝不携带部分判决：`verdict` 与 `degree` 同在位且为 null，`grounding_evidence` 与 `candidates` 为空数组，零候选被接受，并以 exit 2 退出。它适用于 facts 条目或三个输入（user 投影、agent 投影、候选输入）缺失、不可读、结构不完整，或条目声明未知成员、非整数、越界阈值/上限、成员集合与封闭域不一致的任一情形。降级按 facts → user → agent → candidate 的文档顺序判定，first defect wins（首个缺陷优先），跨 load 与 parse 阶段一致。理由令牌逐字取自条目的封闭理由集；当 facts 条目自身不能提供理由集时，取 fail-closed 词汇块。降级是状态，不是第四档判决。

## Boundaries（边界）

MIEB 以本仓实测路径点名五个既有 owner，并声明各自保有的事实；MIEB 不创建决策类别、不创建确认门、不建上下文层、不产出遵从度信号、不向任何既有 store 写入条目，新增表面也不复述它们的规则正文：

- `.specify/shared/definitions/decision-definitions.md` — 保有决策类别（classes / 决策类别）、档案（archive）与决策生产者清单及传播（propagation）；class 为 decision 的候选被拒 `decision-not-eligible` 且路由到既有决策治理 owner（routes to the existing decision owner）。
- `.specify/shared/guidelines/confirmation-gates.md` — 保有 two-level 两级判据、destructive 破坏性动作清单、governance-kept 治理保留清单与 doubtful-strict 存疑从严。
- `.specify/shared/guidelines/fast-fail.md` — 保有 correction-versus-decision 校正-裁定分流判据、两份封闭清单与 triage 分流。
- `.specify/shared/definitions/context-management-definitions.md` — 保有 layer model 层模型、no-persistence 无持久化规则与 red line 红线。
- `.specify/shared/definitions/prompt-adherence-definitions.md` — 保有 separate 独立 adherence reading 遵从度读数。

机器可读值域仍只归 `.specify/shared/declarations/facts/mieb-activation.yaml`；五个边界 owner 与两个只读引擎 `.specify/scripts/python/context-audit.py`、`.specify/scripts/python/prompt-adherence.py` 保持逐字节不变。
