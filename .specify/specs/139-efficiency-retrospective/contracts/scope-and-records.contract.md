# Contract: Scope, Mechanism Records and Evidence Pointers（scope-and-records）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**范围**：A 段回顾记录（范围决策表、逐机制记录、证据指针与缺口、历史线索复核）及证据独立性边界。
**取值域 owner**：`criterion`、`dimension`、`verdict`、`mismatch_kind`、`repairability`、`repair_reason`、`gap_reason`、`clue_outcome` 与 `verdict`↔`mismatch_kind` 合法配对表/判定边界的唯一 owner 是 `.specify/specs/139-efficiency-retrospective/requirements.md` § 回顾范围与分类体系 / § 分类取值与谓词 / § 判定细则；本契约只引用，不复述其枚举表。目录布局、文件名派生与字段形状由 `data-model.md`（E-01…E-12）与 plan 固定。

## 条款

- **C-01** (scope decision table fixed shape): 范围全量决策表 MUST 落于 `.specify/specs/139-efficiency-retrospective/retrospective/scope-decision-2026-12-24.md`，含一行固定格式的基线元数据 `**Baseline counts**: candidates=<N> active=<NA> archive=<NR> in=<NI> in_active=<NIA> in_archive=<NIR> out=<NO>` 与固定列表 `| spec_dir | location | decision | criterion | dimension | rationale |`；每个候选 spec 目录 MUST 恰出现一行，`location ∈ {active, archive}`、`decision ∈ {IN, OUT}`、`dimension` 对 IN 行非空（可多值，逗号分隔）而 OUT 行为 `-`、`rationale` 非空；表行统计 MUST 与元数据行声明相等；未分类目录数 MUST 为 0 (FR-002, FR-003, FR-004; SC-001)

- **C-02** (criteria/dimensions owner and dated snapshot immutability): 纳入/排除判据与维度 MUST 只从 `requirements.md` § 回顾范围与分类体系 的封闭集合取值（IN 记首个命中纳入判据码，OUT 记首个适用排除码）；本契约、`data-model.md` 与闭合检查脚本 MUST NOT 另立第二份分类数据文件或枚举副本；基线快照以日期命名并记录捕获日期与计数，后续新增或复核的 spec 目录 MUST 按同一判据另立日期快照，MUST NOT 改写既有 dated 快照 (FR-002, FR-003; SC-001)

- **C-03** (baseline closure and brief-candidate disposition): 2026-12-24 基线计数 MUST 与 `requirements.md` § 现状锚点 / FR-002 所记基线一致（候选/活跃/归档、纳入与排除及活跃/归档分解的计数以该规格为唯一 owner）；brief §3 候选清单 MUST 仅作为起点，候选须逐条入表（纳入或按首个适用排除码排除），判据补充纳入的项 MUST 可追溯到 I-A/B/C 判据；纳入清单 MUST 记录维度/主判据/理由，任何相对基线的增删 MUST 携带判据码与证据 (FR-004; SC-001)

- **C-04** (atomic mechanism decomposition and stable key): 每个纳入 spec MUST 被拆解为原子「效率手段」记录，MUST NOT 以 spec 级汇总替代逐手段记录；每条记录 MUST 携带稳定键 `key = <spec-dir-name>#<mechanism-id>`，其中 `<mechanism-id>` 为 `M-<两位以上数字>`（`^M-\d{2,}$`），按来源 spec 宣称的文档顺序分配、同 spec 内唯一、跨重跑稳定；每个纳入 spec MUST 至少产出 1 条记录，无记录的纳入 spec 数 MUST 为 0；记录 MUST 携带 `dimension`（非空数组）与 `criterion`（主判据） (FR-005; SC-002)

- **C-05** (per-entry record storage and filename derivation): 机制记录 MUST 一元一件落盘于 `.specify/specs/139-efficiency-retrospective/retrospective/records/<spec-dir-name>__<mechanism-id>.json`，文件名 MUST 由稳定键派生（`key.replace("#", "__") + ".json"`）；每个稳定键 MUST 恰有一个文件，MUST NOT 存在共享的聚合记录文件；并发复核单元写入的路径面 MUST 互不重叠（见 C-32），使得两个单元写不同路径或只读返回；文件 MUST 为 UTF-8 JSON 对象且顶层 `schema` 为 `efficiency-retrospective.mechanism/v1` (FR-005, FR-016; SC-002, SC-009)

- **C-06** (mechanism record required fields): 每条记录 MUST 含 `schema`、`key`、`source_spec`、`mechanism_id`、`dimension`、`criterion`、`claim{summary,pointer}`、`landed{status,summary,pointer}`、`runtime_evidence{status,summary,pointer}`、`verdict`、`mismatch_kind`、`repairability`、`claim_pointer`、`counter_pointer`、`gap`、`as_of`，可带 `repair_reason`（`non_repairable` 时必填）与 `lineage`；任何字段 MUST NOT 被省略：不适用或缺口 MUST 显式记为 `null` 或显式状态（如 `runtime_evidence.status` 为 `pointer`/`gap`/`not-applicable`），不得以缺键或空串代替；`source_spec` MUST 属于范围决策表的 IN 集合，文件名 MUST 与 `key` 派生一致 (FR-005, FR-006; SC-002)

- **C-07** (closed domains, legal pairing and repairability consistency): `verdict`、`mismatch_kind`、`repairability`、`repair_reason` 与 `gap_reason` MUST 分别属于 `requirements.md` § 分类取值与谓词 / § 判定细则 的封闭取值域（字面取值以该规格为唯一 owner）；`verdict`↔`mismatch_kind` MUST 满足该规格 § 判定边界与合法配对 的合法配对表；`repairability` MUST 按该规格 § 可维修性 的判定顺序与 `failure(m)` 一致（字面取值与该映射以该节为唯一 owner）；判为不可维修取态时 MUST 记录该节封闭理由码之一（`repair_reason`）；任一非法取值或非法配对 MUST 使闭合检查判 failure (FR-007, FR-009, FR-012; SC-002, SC-004)

- **C-08** (evidence pointer four-tuple and runtime/static boundary): 证据指针 MUST 统一为 `{source, locator, reading, as_of}` 四元组：`source` 为仓内相对路径（存在）或可复算命令（`git ` / `python3 ` 前缀）或 brief 授权的只读状态脊绝对路径，`locator`/`reading` 非空，`as_of` 匹配 `^\d{4}-\d{2}-\d{2}$`；`requirements.md` § 证据指针与缺口 的「证据路由（按判定）」所指的正向判定 MUST 有运行证据指针（`runtime_evidence.status == "pointer"`）且其 `source` 落入本计划定义的正向运行证据根（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、`.specify/specs/<key>/test-evidence/`、`.specify/archive/specs/<key>/test-evidence/`、授权状态脊路径，或运行时读数可复算命令——`git ` / `python3 ` 前缀且命令文本以路径 token 引用至少一个上述运行存储根或授权状态脊路径，形态与判据以 `requirements.md` § 证据指针与缺口 → § 证据路由 与 `data-model.md` E-03/I-09/V-11 为准）；代码静态存在、文档宣称或仅读取代码/模板/配置/spec 宣称路径的静态读命令（如 `git show HEAD:templates/...`、读取 `requirements.md`/源码的 `python3 -c`）MUST NOT 充当正向运行证据（静态读命令只可作静态反证或定位指针）；同一证据路由允许静态反证的失配类型 MUST 以静态反证指针证明，该静态反证 MUST NOT 被用作正向运行证据；证据冲突 MUST 按 `requirements.md` § 判定细则 → § 稳定键、归并与冲突 的有序优先序处置，仍不可裁定则保留两条并按 fast-fail 上抛 (FR-006, FR-007, FR-008; SC-003)

- **C-09** (existing evidence sources, as-of and read-only boundaries): 取证 MUST 复用仓库既有证据源并保持每读数可定位、可复算：至少覆盖 `.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`（及 `.specify/evidence/`）、各 spec 的 `test-evidence/`、git 提交历史与 diff、代码/模板/脚本/测试中的默认开关与接线点、以及 brief 授权的本线只读状态脊引用；每条读数 MUST 记录指针与 `as_of` 日期；回顾 MUST NOT 新建测量基础设施、MUST NOT 写入禁止路径（主仓仅限授权状态脊只读引用）、MUST NOT 改写被回顾 spec 历史 dated 记录；对被回顾 spec 既有 dated 记录（含 `.specify/specs/<NNN>/` 与 `.specify/archive/specs/` 内的 `requirements.md`、`test-evidence/`）的只读检索与证据引用为允许且不视为改写 (FR-008; SC-003)

- **C-10** (gap disclosure and downstream propagation): `verdict == not_evaluated` 时 `gap` MUST 非空且含 `gap_reason`（requirements 闭域四值）、非空 `gap_location` 与非空 `unblock`；非 `not_evaluated` 记录的 `gap` MUST 为 `null`；全部 `not_evaluated` 记录的缺口 MUST 汇总为 `retrospective/evidence-gaps.json`（`{schema, as_of, gaps[]}`，按 `key` 升序）且与该集合精确相等；缺口清单 MUST 原样传至 B 段 `verdict/routing.json` 的 `F_not_evaluated`/`gap_count` 与 C 段 `disposition/delivery-index.md` 的缺口披露，MUST NOT 在传递中丢失或被读作「全部生效」；MUST NOT 编造数字或估计值 (FR-006, FR-007, FR-015; SC-002, SC-003)

- **C-11** (mismatch precedence and paired evidence): 每条记录 MUST 给出一个 `mismatch_kind`，其取值与优先级（首个匹配）MUST 按 `requirements.md` § 分类取值与谓词 的失配行与 § 判定细则 → § 判定边界与合法配对 执行（字面枚举与优先级以 owner 为唯一来源）；`mismatch_kind` 非 `none` 时 MUST 同时给出 `claim_pointer` 与 `counter_pointer` 两个合法四元组（`none` 时 `counter_pointer` 为 `null`）；MUST NOT 只凭印象给出失配；成对指针 MUST 与合法配对一致 (FR-009; SC-004)

- **C-12** (historical clue re-verification record): 历史线索（主仓只读状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md` 第 380 行所记效率专题结论）MUST 作为待复核假设独立核实并落于 `retrospective/clue-reverification-2026-12-24.json`；`outcome` MUST ∈ requirements 的 `clue_outcome` 闭域四值；`subclaims` MUST 恰含四个固定 id（`unwired`、`default-off`、`no-measurement`、`repair-or-reexamine-suggestion`）各一次，每项含非空 `claim`、`finding ∈ {supported, refuted, not_evaluated}` 与合法 `conclusion_pointer`（独立实测证据指针，MUST NOT 以线索原件自身充当）；MUST NOT 未取证即照抄历史记录为结论，也 MUST NOT 以历史记录替代逐机制判定 (FR-010; SC-004)

- **C-13** (independence, fast-fail and assumptions): 被审查 spec 的宣称与历史线索 MUST NOT 作为自身生效的证词，判定 MUST 基于独立取证；复核单元宜使用全新上下文只读执行（同作者检测按 `.specify/shared/workflow/objective-analysis-gate.md` 委托）；遇到歧义、冲突或证据不足时必须按 `.specify/shared/guidelines/fast-fail.md` 的二分判据处置——纠正就地修复并披露，裁定类异常 MUST 停在异常点上报、MUST NOT 就地静默修平后继续；回顾中的假设 MUST 记录 (FR-018; SC-003, SC-009)

- **C-14** (dated immutability and no opportunistic repair): 历史 dated 记录（既有 `.specify/specs/<NNN>/`、`.specify/archive/`、`.specify/history/`、`.specify/session/`、`.specify/knowledge/`、`.specify/feedback/` 既有条目、`docs/reference/history/` 与只读状态脊）MUST NOT 被改写（只读检索与证据引用为允许，不视为改写）；读数带 `as_of` 日期，后续状态变化 MUST 另立新 dated 记录而非追溯改写已入账记录；回顾 MUST NOT 顺手修复机制或改写被回顾 spec；不新增运行时平台、调度器、第二套分类数据文件、数据库、评分系统或自动传输面；不改变既有 Feature 的状态或既有 spec 交付面 (FR-019, FR-022; SC-010)

## 可追溯性

| 条款 | FR | SC |
|------|----|----|
| C-01 | FR-002, FR-003, FR-004 | SC-001 |
| C-02 | FR-002, FR-003 | SC-001 |
| C-03 | FR-004 | SC-001 |
| C-04 | FR-005 | SC-002 |
| C-05 | FR-005, FR-016 | SC-002, SC-009 |
| C-06 | FR-005, FR-006 | SC-002 |
| C-07 | FR-007, FR-009, FR-012 | SC-002, SC-004 |
| C-08 | FR-006, FR-007, FR-008 | SC-003 |
| C-09 | FR-008 | SC-003 |
| C-10 | FR-006, FR-007, FR-015 | SC-002, SC-003 |
| C-11 | FR-009 | SC-004 |
| C-12 | FR-010 | SC-004 |
| C-13 | FR-018 | SC-003, SC-009 |
| C-14 | FR-019, FR-022 | SC-010 |
