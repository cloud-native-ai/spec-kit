# Data Model — 139-efficiency-retrospective（Efficiency Retrospective / 效率回顾）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**Date**: 2026-12-24
**依据**：`requirements.md`（FR-001…FR-022 / SC-001…SC-011 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-006 / Clarifications Session 2026-12-24 五条 Q/A）；实测见 `research.md`（M-01…M-20 / R-01…R-16）；行为条款见 `contracts/`（C-01…C-38）。**本文件只定义逻辑模型、字段形状、不变量与校验规则，不定义第二值域**：`criterion`、`dimension`、`verdict`、`mismatch_kind`、`repairability`、`repair_reason`、`gap_reason`、`disposition`、`clue_outcome`、`feasibility` 以及 `verdict`↔`mismatch_kind` 合法配对表与谓词的唯一 owner 是 `requirements.md` § 回顾范围与分类体系 / § 分类取值与谓词 / § 判定细则；本文与契约只按路径引用。目录路径、文件名派生、字段名、schema 标识与标签集由本计划（plan）拥有。

## 交付布局（plan 固定；A → B → C）

```text
.specify/specs/139-efficiency-retrospective/
├── retrospective/                      # A 回顾记录
│   ├── scope-decision-2026-12-24.md    # 范围全量决策表（dated 基线）
│   ├── records/<spec-dir-name>__<mechanism-id>.json   # 逐机制记录（一元一件）
│   ├── evidence-gaps.json              # 证据缺口清单（由 not_evaluated 记录汇总）
│   ├── clue-reverification-2026-12-24.json            # 历史线索独立复核记录
│   └── concurrency-record.json         # 并发复核单元、归并、冲突与读数
├── verdict/                            # B 判决与分流记录
│   ├── verdict-summary.md              # 判定/失配/可维修性/分流/gap 披露摘要
│   └── routing.json                    # 分流记录（可机械复算）
└── disposition/                        # C 处置交付物
    ├── delivery-index.md               # 交付索引（A/B/C → 验证证据）
    ├── repair-requirements/
    │   ├── index.md                    # 恒存在；triggered 表 / not-triggered 占位
    │   └── <spec-dir-name>__<mechanism-id>.md        # 仅 repair 触发时，一元一件
    └── reexamination-report-2026-12-24.md             # 单份 dated；触发为报告，未触发为占位
```

一元一件文件名派生规则（唯一）：稳定键 `key = <spec-dir-name>#<mechanism-id>`；文件名派生 `safe(key) = key.replace("#", "__")`；机制记录 `retrospective/records/<safe(key)>.json`，维修需求 `disposition/repair-requirements/<safe(key)>.md`。`<mechanism-id>` = `M-<两位以上数字>`（`^M-\d{2,}$`），按来源 spec 宣称的文档顺序分配，同 spec 内唯一、跨重跑稳定。

## 实体（E-01…E-12）

### E-01 — Scope Decision Table（范围决策表）

**载体**：`retrospective/scope-decision-2026-12-24.md`（dated 快照；后续新增 spec 另立日期快照，不改写本文件）。

**元数据行（固定格式）**：`**Baseline counts**: candidates=<N> active=<NA> archive=<NR> in=<NI> in_active=<NIA> in_archive=<NIR> out=<NO>`。

**表格列（固定）**：`| spec_dir | location | decision | criterion | dimension | rationale |`

| 字段 | 形状/约束 |
|---|---|
| `spec_dir` | 单个反引号包裹的目录名（kebab-case）；全表唯一 |
| `location` | `active`（`.specify/specs/<spec_dir>/` 存在）或 `archive`（`.specify/archive/specs/<spec_dir>/` 存在） |
| `decision` | `IN` 或 `OUT` |
| `criterion` | IN → requirements 的纳入判据码；OUT → 首个适用排除码（取值域 owner：`requirements.md` § 纳入 / 排除判据） |
| `dimension` | IN → 1..N 个维度码（逗号分隔，域 owner：`requirements.md` § 效率维度）；OUT → `-` |
| `rationale` | 非空一句话理由 |

**关系**：E-01 的 IN 集合决定 E-02 的 `source_spec` 域；E-01 的计数必须与元数据行一致（I-01、I-02）。

### E-02 — Mechanism Record（机制记录，一元一件）

**载体**：`retrospective/records/<spec-dir-name>__<mechanism-id>.json`（UTF-8 JSON 对象，顶层含 `schema` 及 E-02 字段表所列全部必填字段）。**禁止**所有机制共用一个聚合文件；`retrospective/` 下除固定文件（`scope-decision-2026-12-24.md`、`evidence-gaps.json`、`clue-reverification-2026-12-24.json`、`concurrency-record.json`）与 `records/*.json` 之外 MUST NOT 存在其他 `.json` 文件。

| 字段 | 类型 | 必填 | 约束 |
|---|---|---|---|
| `schema` | string | 是 | 固定 `efficiency-retrospective.mechanism/v1` |
| `key` | string | 是 | `<spec-dir-name>#M-<2+ digits>`；`source_spec == <spec-dir-name>` 且 `mechanism_id == M-<...>`；文件名 == `safe(key) + ".json"` |
| `source_spec` | string | 是 | 属于 E-01 的 IN 集合 |
| `mechanism_id` | string | 是 | `^M-\d{2,}$`；同 spec 唯一 |
| `dimension` | array[string] | 是 | 非空、无重复；成员 ∈ requirements 维度域 |
| `criterion` | string | 是 | requirements 纳入判据域（主判据） |
| `claim` | object `{summary, pointer}` | 是 | `summary` 非空；`pointer` 为 E-03 |
| `landed` | object `{status, summary, pointer}` | 是 | `status ∈ {"landed","partial","not-landed"}`；`summary` 非空；`pointer` 为 E-03（未落地时可指来源 spec 的宣称条款） |
| `runtime_evidence` | object `{status, summary, pointer}` | 是 | `status ∈ {"pointer","gap","not-applicable"}`；`pointer` 在 `status=pointer` 时为 E-03，其余可为 null/省略但 `status` 不可省略；`summary` 可为 null 但键必须存在 |
| `verdict` | string | 是 | requirements `verdict` 闭域 |
| `mismatch_kind` | string | 是 | requirements `mismatch_kind` 闭域，且满足合法配对表（I-07） |
| `repairability` | string | 是 | requirements `repairability` 闭域；与 `failure` 定义一致（I-07） |
| `repair_reason` | string \| null | 条件 | `repairability == non_repairable` 时必填且 ∈ requirements repair 理由码闭域；否则 null |
| `claim_pointer` | object \| null | 条件 | `mismatch_kind != none` 时必填（E-03）；为 `none` 时可为 null 或同 `claim.pointer` 的四元组 |
| `counter_pointer` | object \| null | 条件 | `mismatch_kind != none` 时必填（E-03）；为 `none` 时必为 null |
| `gap` | object \| null | 条件 | 仅 `verdict == not_evaluated` 时必填非空 E-04；其余必须为 null |
| `lineage` | object \| null | 否 | 可带：`{relation: "parent"|"child"|"slice", ref: <stable-key 或 spec-dir-name>}`；可为 null 或省略 |
| `as_of` | string | 是 | `^\d{4}-\d{2}-\d{2}$` |

### E-03 — Evidence Pointer（证据指针，统一四元组）

| 字段 | 类型 | 约束 |
|---|---|---|
| `source` | string | 仓内相对路径（文件或目录，`--repo` 下必须存在）或可复算命令（以 `git ` 或 `python3 ` 开头；作为正向运行证据时 MUST 满足下文「正向运行证据根」的运行时读数命令形态）或 brief 授权的只读主仓状态脊绝对路径（`/storage/project/cloud-native-ai/spec-kit/.specify/state/...`） |
| `locator` | string | 非空：行号/章节锚/记录键/符号 |
| `reading` | string | 非空：观测读数（不得空串、`-`、`TBD`） |
| `as_of` | string | `YYYY-MM-DD` |

**正向运行证据根（集合，plan 拥有）**：`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、`.specify/specs/<key>/test-evidence/`、`.specify/archive/specs/<key>/test-evidence/`、授权主仓状态脊路径，或运行时读数可复算命令。运行时读数可复算命令 MUST 以 `git ` 或 `python3 ` 开头，且命令文本以路径 token 形式引用至少一个上述运行存储根（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、形如 `.specify/specs/<one-segment>/test-evidence/` 或 `.specify/archive/specs/<one-segment>/test-evidence/` 的路径，或授权状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/`）；仅读取代码/模板/配置/spec 宣称路径的静态读命令（如 `git show HEAD:templates/...` 或读取 `requirements.md`/源码的 `python3 -c`）MUST NOT 属于正向运行证据根，只可作静态反证或定位指针。`runtime_evidence.pointer.source` 在正向判定（哪些 verdict 需运行证据以 `requirements.md` § 证据指针与缺口 → § 证据路由 为 owner）时必须落入该集合；静态反证（代码/模板/配置/调用图路径）只允许出现在 `counter_pointer`（`unwired` / `wired-not-activated`），不得充当正向运行证据（I-09）。

### E-04 — Evidence Gap（证据缺口）

| 字段 | 类型 | 约束 |
|---|---|---|
| `gap_reason` | string | requirements 缺口原因闭域 |
| `gap_location` | string | 非空：证据应在或缺失的位置 |
| `unblock` | string | 非空：补齐缺口所需证据 |

**汇总载体**：`retrospective/evidence-gaps.json` = `{schema: "efficiency-retrospective.evidence-gaps/v1", as_of, gaps: [GapEntry]}`，`GapEntry = {key, gap_reason, gap_location, unblock}`，按 `key` 升序、键唯一；必须与全部 `not_evaluated` 记录的 `gap` 精确相等（I-10）。

### E-05 — Mismatch Record（失配记录）

机制记录内的 `mismatch_kind` + `claim_pointer` + `counter_pointer` 三字段组合；非 `none` 时成对四元组必填（I-08）；`verdict`↔`mismatch_kind` 合法配对由 requirements 表拥有（I-07）。

### E-06 — Clue Re-verification Record（历史线索复核记录）

**载体**：`retrospective/clue-reverification-2026-12-24.json`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `schema` | string | 固定 `efficiency-retrospective.clue-reverification/v1` |
| `as_of` | string | `YYYY-MM-DD` |
| `clue_pointer` | pointer | 指向主仓只读状态脊 138 第 380 行（E-03 形态） |
| `outcome` | string | requirements `clue_outcome` 闭域四值之一 |
| `subclaims` | array | 恰含四个固定 `id`：`unwired`、`default-off`、`no-measurement`、`repair-or-reexamine-suggestion`，各出现一次 |
| `subclaims[].claim` | string | 非空子主张文本 |
| `subclaims[].finding` | string | `supported` \| `refuted` \| `not_evaluated` |
| `subclaims[].conclusion_pointer` | pointer | E-03 四元组；必须是独立实测证据指针，不得以线索原件自身充当（I-17） |

### E-07 — Concurrency Record（并发复核记录）

**载体**：`retrospective/concurrency-record.json`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `schema` | string | 固定 `efficiency-retrospective.concurrency/v1` |
| `as_of` | string | `YYYY-MM-DD` |
| `split_key` | string | `dimension` 或 `spec-slice` |
| `units` | array | 非空；`unit_id` 全表唯一；范围跨 ≥2 维度或 ≥2 spec 时长度 ≥2（I-16） |
| `units[].unit_id` | string | 非空唯一 |
| `units[].dimensions` | array[string] | 域名或空数组（切片单元可仅含 `specs`） |
| `units[].specs` | array[string] | 纳入 spec 目录名子集或空数组 |
| `units[].ownership` | string | 非空 |
| `units[].write_surface` | string | `read-only-return` 或按条路径/前缀（形如 `retrospective/records/<spec-dir-name>__*`）；同一记录中非只读写面必须两两不重叠且不得为共享聚合文件 |
| `units[].requested` | integer | > 0 |
| `units[].effective` | integer \| string | 整数 ≥ 0 或字面 `not_evaluated` |
| `units[].effective_reason` | string | 非空 |
| `units[].serial_reason` | string \| null | `effective` 为整数且 < 2 且 `requested` > 1，或单元为串行回退时必填非空（取值域 owner：`shared/declarations/facts/serial-reason.yaml`）；否则 null |
| `merge.order_independent` | boolean | 必须为 true |
| `merge.duplicate_keys` | integer | 必须为 0 |
| `merge.unique_keys` | integer | == 机制记录全集条数（I-16） |
| `merge.conflicts` | array | 每项 `{key, resolution, evidence_pointers[], note}`；`resolution ∈ {"rule-1","rule-2","rule-3","escalated-fast-fail"}`；`evidence_pointers` 非空 E-03 数组；无冲突可为空数组 |
| `stage_reading` | object | `{requested, effective, effective_reason, serial_reason}` 形状同单元读数；三字段必填（`effective_reason` 在 `effective` 为 `not_evaluated` 或低于 `requested` 时说明原因） |

### E-08 — Routing Record（分流记录）

**载体**：`verdict/routing.json`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `schema` | string | 固定 `efficiency-retrospective.routing/v1` |
| `as_of` | string | `YYYY-MM-DD`（与记录一致的判决日期） |
| `disposition` | string | requirements `disposition` 闭域三分支之一 |
| `F` | array[string] | 升序、唯一；`failure(m)` 为真的机制键 |
| `F_rep` | array[string] | 升序、唯一；`F` 中 `repairability == repairable` 的键 |
| `F_non` | array[string] | 升序、唯一；`F` 中 `repairability == non_repairable` 的键 |
| `F_not_evaluated` | array[string] | 升序、唯一；`verdict == not_evaluated` 的键（∉ F） |
| `gap_count` | integer | == `len(F_not_evaluated)` == E-04 缺口条数 |
| `rules` | object | `{failure, F_rep, F_non, predicate_owner}`；`predicate_owner` 指 `requirements.md` § 分类取值与谓词；其余三项为引用句，不复制完整规则正文也可（引用即可） |
| `input` | object | `{record_count, keys_sha256, in_scope_specs}`；`keys_sha256` = `sha256("\n".join(sorted(keys)))`（无末尾换行）；`record_count` == 记录数；`in_scope_specs` == E-01 IN 计数 |
| `branch_order` | array[string] | `["repair","re-examine"]`（repair-then-re-examine）或 `["repair"]` 或 `["re-examine"]` |
| `branches.repair` | object | `{status: "triggered"\|"not-triggered", reason: string}` |
| `branches.re-examine` | object | `{status: "triggered"\|"not-triggered", reason: string}`；`not-triggered` 时 reason 非空 |

### E-09 — Repair Requirement & Index（维修需求与索引）

**索引载体**：`disposition/repair-requirements/index.md`（恒存在）。首行固定 `status: triggered` 或 `status: not-triggered`；`not-triggered` 时含非空 `reason: <text>` 且目录内无其他条目；`triggered` 时含表 `| key | file |`，每 `F_rep` 键恰一行，`file` 为派生文件名。

**条目载体**：`disposition/repair-requirements/<spec-dir-name>__<mechanism-id>.md`（仅 trigger 时存在；每 `F_rep` 键恰一文件，与 `F_rep` 一一对应）。固定标签行（每行一个，值非空）：

- `- **source_spec**: <spec-dir-name>`
- `- **claim_pointer**: <pointer 四元组或其紧凑表示>`
- `- **failure_evidence**: verdict=<...>; mismatch_kind=<...>; counter_pointer=<pointer>`
- `- **target_behavior**: <目标行为>`
- `- **acceptance_criteria**: <可判定验收判据>`
- `- **affected_surfaces**: <受影响 spec/文件/开关面>`
- `- **handoff**: <下游执行入口路径/登记点>`

### E-10 — Re-examination Report（流程再审视报告，单份 dated 文档）

**载体**：`disposition/reexamination-report-2026-12-24.md`（恒存在）。

**未触发占位形态**：首部含 `**status**: not-triggered` 与非空 `**reason**: <text>`；不含报告四节与映射表。

**触发形态**：`**status**: triggered`、`**feasibility**: <requirements 可行性闭域四值之一>`、可选/条件 `**conditions**: <text>`（`feasibility == viable-with-conditions` 时必填非空）；固定节标题（各恰一次，按顺序）：

1. `## (a) 实测成本分布与证据`
2. `## (b) 合理性评估`
3. `## (c) 可行性判断`
4. `## (d) 必要改造路线`
5. `## 断言—证据映射`

**断言—证据映射表**（`## 断言—证据映射` 下）：列 `| assertion | evidence | status |`；每行 `assertion` 非空、`evidence` 非空（证据指针、可复算命令或字面 `not_evaluated`）、`status ∈ {"supported","not_evaluated"}`；`evidence` 为空/`-` 的行数必须为 0（无支撑断言数为 0）。

### E-11 — Delivery Index（交付索引，A/B/C → 验证证据）

**载体**：`disposition/delivery-index.md`。固定表 `| segment | artifacts | verification evidence |`，`segment` 恰含 `A`、`B`、`C` 各一行；`artifacts` 与 `verification evidence` 单元格非空；单元格中反引号包裹的仓内路径（以 `.specify/`、`scripts/`、`tests/` 等开头的路径 token）必须可解析（文件/目录存在，或属 not-triggered 占位说明）。索引必须显式携带证据缺口摘要（引用 `retrospective/evidence-gaps.json` 与 `gap_count`）与两支分支状态（与 `routing.json` 一致）。

### E-12 — Closure Check Report（闭合检查报告）

**载体**：`test-evidence/closure-check.json`（或 implement 阶段实测时由 `--json-out` 写出的等价文件；交付时按 run 记录）。形状：`{action: "check", decision: "pass"|"block", findings: [{rule, severity: "error", path, detail}], measured: {records, in_scope_specs, verdicts:{...}, disposition, repair_entries, gap_count}, checked_at}`。输出校验与阻断语义见 C-27…C-29、V-01…V-20。

## 不变量（I-01…I-17）

| ID | 不变量 |
|---|---|
| I-01 | E-01 全量决策表的行数、IN/OUT 与 active/archive 分布精确等于其元数据行声明；每候选一行、无重复、无未分类。 |
| I-02 | E-01 每行 `location` 对应目录真实存在；`decision ∈ {IN,OUT}`；IN 行的 `criterion`、`dimension` 在 requirements 闭域内且 dimension 非空；OUT 行 `criterion` 为首个适用排除码且 `dimension` 为 `-`；`rationale` 非空。 |
| I-03 | 每条机制记录 `key == source_spec + "#" + mechanism_id`；`key` 在全记录集唯一；磁盘文件名 == `safe(key) + ".json"`；`mechanism_id` 匹配 `^M-\d{2,}$`。 |
| I-04 | 每个 E-01 的 IN spec 至少有 1 条机制记录；OUT spec 不得有机制记录；`source_spec` 必须 ∈ IN 集合。 |
| I-05 | 机制记录一元一件：记录目录下每个 `.json` 恰对应一个 `key`；不存在共享聚合记录文件（`retrospective/` 下除固定文件与 `records/*.json` 外无其他 `.json`）；并发单元写面互斥（E-07）。 |
| I-06 | 每条机制记录必填字段全部出现且类型正确；`gap` 仅 `not_evaluated` 非空；`repair_reason` 仅 `non_repairable` 非空；`runtime_evidence.status` 等显式状态字段不得省略；缺失即判 invalid，不得以空串/缺键代替。 |
| I-07 | `verdict`/`mismatch_kind`/`repairability` 均在 requirements 闭域，且 `verdict`↔`mismatch_kind` 满足 requirements 的合法配对表；`repairability` 与 `failure(m)` 的一致性按 `requirements.md` § 可维修性 的判定顺序（字面取值与映射以 owner 为准）；判为不可维修取态时必带合法 `repair_reason`。 |
| I-08 | `mismatch_kind != none` ⇔ `claim_pointer` 与 `counter_pointer` 均为合法 E-03 四元组；`mismatch_kind == none` 时 `counter_pointer` 为 null。 |
| I-09 | 正向判定（哪些 `verdict` 取值需运行证据以 `requirements.md` § 证据指针与缺口 的证据路由为 owner）必须有 `runtime_evidence.status == "pointer"` 且其 `source` 落入正向运行证据根（路径源位于运行存储根内，或命令源为运行时读数可复算命令并以路径 token 引用至少一个运行存储根）；仅读取代码/模板/配置/spec 宣称路径的静态读命令与静态反证只允许用于同一证据路由允许静态反证的失配类型，不得作为正向运行证据。 |
| I-10 | `verdict == not_evaluated` ⇔ `gap` 非空且 E-04 三字段合法；`not_evaluated` 键集合 == E-04 gaps 的键集合；`F_not_evaluated` 与 `gap_count` 与之相等；缺口字段在 B/C 中未被改写或丢弃。 |
| I-11 | E-08 的 `F`/`F_rep`/`F_non`/`disposition` 可由记录全集按 requirements 谓词精确复算；`input.record_count` 与 `keys_sha256` 匹配记录全集；记录未全部具备完整性（verdict 与 repairability 合法）时不得存在有效分流记录。 |
| I-12 | `routing.branches` 每支 `status` 与 `disposition` 一致：`repair` triggered ⇔ disposition ∈ {repair, repair-then-re-examine}；`re-examine` triggered ⇔ disposition ∈ {re-examine, repair-then-re-examine}；untriggered 支必须有非空 `reason`；`branch_order` 与 disposition 对应且 repair-then-re-examine 时 repair 在前。 |
| I-13 | repair 分支 triggered 时 `disposition/repair-requirements/` 内条目文件集合与 `F_rep` 的派生文件名集合精确相等（零缺失、零多余）；`index.md` 列出全部键且 `status: triggered`；每条含 E-09 七个非空标签；未触及时 `index.md` 为 `status: not-triggered` + 非空 `reason` 且目录无条目文件。 |
| I-14 | re-examine 分支 triggered 时 `reexamination-report-2026-12-24.md` 具备固定四节 + 映射表 + `**status**: triggered` + `**feasibility**` 闭域值 + 无空证据行的映射表 + `viable-with-conditions` 时非空 `**conditions**`；未触及时该文件为 `**status**: not-triggered` + 非空 `**reason**` 占位且不含报告节。 |
| I-15 | `delivery-index.md` 恰有 A/B/C 三行且引用路径可解析；A/B/C 产物存在性与分支状态一致；门序 A→B→C 成立（B 只引用 A 中存在的机制键，B 段记录携带 C 段所需的 A 段机制记录指针、汇总与缺口摘要，C 段不绕过 B 段直接消费 A 段原始记录；C 的 repair 键集合 == B 的 `F_rep`）。 |
| I-16 | `concurrency-record.json` 的单元唯一、跨 ≥2 维度/spec 时单元数 ≥2、写面互斥；`merge.order_independent == true`、`duplicate_keys == 0`、`unique_keys == 记录数`；冲突裁定有合法 `resolution` 与非空证据指针；每单元与阶段读数三字段齐全，串行回退时 `serial_reason` 非空。 |
| I-17 | clue 复核记录 `outcome ∈ clue_outcome` 闭域；四个固定子主张 id 恰各一次；每子主张 `conclusion_pointer` 为合法 E-03 且不是线索原件自身；`finding` 在闭域内；未取证不得记 `confirmed`（无结论指针的 `supported` 无效）。 |

## 校验规则（V-01…V-20，闭合检查脚本的检查闭集）

| ID | 规则（finding label） | 判据 |
|---|---|---|
| V-01 | `scope-table-malformed` | E-01 文件存在、元数据行可解析、固定表头与行数 ≥1；否则 block。 |
| V-02 | `scope-count-mismatch` | 表行统计与元数据行计数一致；目录存在；每候选一行且无重复。 |
| V-03 | `scope-domain-invalid` | `location/decision/criterion/dimension` 在闭域内且 OUT 行 dimension 为 `-`；`rationale` 非空。 |
| V-04 | `spec-without-records` | E-01 IN 集合中每个 spec 至少 1 条 E-02 记录；无 OUT spec 记录。 |
| V-05 | `record-json-invalid` | `retrospective/records/` 下每个 `.json` 可解析且为对象、恰对应一个 `key`；`retrospective/` 除固定文件与 `records/*.json` 外不得存在其他 `.json`（聚合记录文件禁令，I-05）；记录目录非空。 |
| V-06 | `record-field-missing` | E-02 必填字段存在且类型正确（含 `schema`、`claim/landed/runtime_evidence` 子结构与显式状态）。 |
| V-07 | `record-key-invalid` | I-03：key 语法、`source_spec`/`mechanism_id` 一致、IN 成员、全局唯一、文件名派生一致。 |
| V-08 | `record-domain-invalid` | I-07 闭域成员校验（取值域运行时取自 requirements owner）。 |
| V-09 | `record-pairing-invalid` | I-07 合法配对（`verdict`↔`mismatch_kind`）与 `failure`↔`repairability` 一致性、`repair_reason` 条件必填。 |
| V-10 | `record-pointer-invalid` | 所有指针为合法 E-03 四元组（四键齐全、非空、`as_of` 格式、source 可解析：仓内路径存在 / 授权状态脊路径 / `git ` 或 `python3 ` 命令前缀；命令源是否属正向运行证据根由 V-11 判定）；`claim_pointer` 必填规则与 `counter_pointer` 配对规则（I-08）。 |
| V-11 | `record-runtime-evidence-invalid` | I-09：正向 verdict 的 runtime pointer 存在且 source ∈ 正向运行证据根（路径源位于运行存储根内，或 `git ` / `python3 ` 命令源文本以路径 token 引用至少一个运行存储根或授权状态脊路径；仅读取代码/模板/配置/spec 宣称路径的静态读命令拒绝，报 `record-runtime-evidence-invalid`）；非正向时 `runtime_evidence.status` 显式且合法；静态反证不得充当正向运行证据。 |
| V-12 | `record-gap-invalid` | I-10 记录侧：`not_evaluated` 必填合法 gap（reason 闭域、location/unblock 非空）；非 `not_evaluated` 的 `gap` 必须为 null。 |
| V-13 | `gap-list-mismatch` | `evidence-gaps.json` 形状合法且其 gaps 集合与记录 `not_evaluated` gap 集合精确相等（键、三字段；排序不计为差异）。 |
| V-14 | `clue-record-invalid` | E-06 存在且合法（I-17），四子主张齐全，指针可解析且非线索自身。 |
| V-15 | `routing-recompute-mismatch` | E-08 存在且合法；`F/F_rep/F_non/F_not_evaluated/disposition/gap_count/input/keys_sha256/branch_order` 与从记录全集复算一致；记录完整性不足（V-05…V-12 任一失败）时不得 pass。 |
| V-16 | `branch-status-invalid` | I-12/E-08 分支状态与 disposition 一致、`reason` 非空、branch_order 正确。 |
| V-17 | `repair-set-mismatch` | I-13：目录文件集合与 `F_rep` 派生名精确 1:1；`index.md` status/reason/表与 F_rep 一致；每文件含七个非空标签；未触发时无条目文件且占位合法。 |
| V-18 | `reexamination-report-invalid` | I-14：触发形态五节 + feasibility 闭域 + 条件项（when viable-with-conditions）+ 映射表无空证据行；未触发占位形态合法。 |
| V-19 | `delivery-index-invalid` | I-15：A/B/C 三行齐全非空；引用路径可解析；分支状态与 routing 一致；缺口引用与 gap_count 一致。 |
| V-20 | `concurrency-record-invalid` | I-16：schema/units/merge/readings/serial 回退/冲突裁定与写面互斥全部满足；`unique_keys == 记录数`。 |

**输入错误（exit 2，不是 finding）**：`requirements.md` 缺失或闭域/配对表解析失败；`--spec-dir` 不存在；schema 文件不可解析为 JSON 的顶层目录/文件缺失；`--json-out` 写入失败。
