# Contract: 读区块、执行图与粒度界判定（reading-and-degree）

**Feature**: 131-pre-action-structure-review → Feature 131 Pre-Action Structure Review（行动前结构审视）
**FR 覆盖**: FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018, FR-019
**载体**: `scripts/python/structure-review-check.py` 的判定逻辑；块形态与值域归 `shared/declarations/facts/pre-action-structure-review.yaml`；既有 reading record schema 归 `shared/declarations/facts/effective-concurrency.yaml` 与 `scripts/python/concurrency-check.py`（按指针）

本契约固定判定面在既有读数记录上的检查语义：记录接缝、封闭字段集与条件字段、类-形态、图良构、粒度理由与拒绝、上限与顶层 units、不重算口径与 supersession。

## 条款

- **C-14** (one record, declared location, zero second store): 结构读区块 MUST 位于同一 run 的既有 concurrency reading record 的 `evidence.structure`（点分路径来自 `structure_block.location`，按层定位；任一层缺失 → 输入错误 `block-missing`；终点非映射 → `block-unreadable`）。该记录沿用既有 per-entry 命名约定（`*.reading.yaml`）与既有记录目录；写者是运行中的 session-holding agent 的一次性前置评估（与既有 reading triple 同一写者）；本特性 MUST NOT 创建第二记录、存储、索引、缓存或日志。判定面 MUST 只读、零写入：一次运行只读该记录与声明层。(FR-006, FR-017; SC-003, SC-007)

- **C-15** (closed block field set and conditional fields): 块字段集封闭为九字段（`structure_block.fields`：`class`, `class_evidence`, `units`, `graph_digest`, `degree_rationale`, `refusals`, `deciding_shape`, `supersession`, `degradation_reason`）。出现集外键 → 输入错误 `block-field-unexpected`（点名违规字段）。五必填（`class`, `units`, `graph_digest`, `degree_rationale`, `refusals`）缺任一 → 输入错误 `input-missing`。条件字段：`deciding_shape` 恰在 `class == structure_block.deciding_shape_present_when`（`must-not-decompose`）时必现（缺 → `input-missing`；值不在 `shape_serial_codes` 键集 → `input-out-of-domain`），其他 class 出现即 `input-out-of-domain`；`degradation_reason` 恰在降级（`class` 为 `not_evaluated` 字面量）时必现（缺 → `input-missing`；值不在 `degradation_reasons` → `input-out-of-domain`），非降级出现即 `input-out-of-domain`；`supersession` 仅回基线时出现（见 C-20）。判定 MUST 拒绝把未声明字段强塞进 schema。(FR-017, FR-018, FR-019; SC-007)

- **C-16** (class verdict, class evidence and class-shape): `class` 缺失或非文本 → 输入错误 `input-missing`；不在 `structure_classes`（四 token）且不为降级字面量 → 输入错误 `input-out-of-domain`。非降级时 `class_evidence` 缺失或空白 → finding `class-evidence-missing`（退出 1）；降级时不要求 `class_evidence`。类-形态约束：`must-not-decompose`（位置 0）→ 恰 1 unit，记录的 `effective_reason` 必须 ∈ 该 `deciding_shape` 行在 `shape_serial_codes` 的码列表（成员比较），且 `class_evidence` 文本必须具名 `deciding_shape`；`decomposable`（位置 2）→ ≥2 units；`trivial` / `standard`（其余位置）→ 恰 1 unit；降级 → 恰 1 unit。违反任一形态约束 → finding `class-shape`（退出 1）。形态检查只对已记录值做成员比较，绝不重新推导或重算 `effective_reason`。(FR-008, FR-009, FR-016, FR-017; SC-003, SC-007)

- **C-17** (unit schema and graph well-formedness): 块 `units` 必须为列表（否则 `input-out-of-domain`）；每个 unit 是映射：八声明字段（`digest.unit_fields`）缺任一 → 输入错误 `input-missing`；出现八字段之外的键 → 输入错误 `block-field-unexpected`；标量角色（`unit_id`, `scope`, `carrier`, `verifier`）必须非空字符串、列表角色（`inputs`, `output_paths`, `write_domain`, `depends_on`）必须是字符串列表且元素非空（否则 `input-out-of-domain`）。图良构（三条不变量，每条 finding `graph-well-formedness` 退出 1）：① `unit_id` 在 run 内唯一（重复即缺陷）；② 每个 `depends_on` id 必须解析到更早的声明位置（未解析 id 与更晚位置 id 皆缺陷，因此无环）；③ 一条边存在当且仅当依赖 unit 的 `inputs` 与前驱的 `output_paths` 有交集——只消费未声明边（`inputs` 交集命中但 `depends_on` 未列）与只声明边未消费（`depends_on` 列出但 `inputs` 无交集）都是缺陷。图的声明顺序即合并顺序；join 点、派发/合并/失败规则按指针归既有并发义务 owner，本引擎不重定。(FR-010, FR-011, FR-019; SC-004)

- **C-18** (degree rationale and refusal rows): 块 `degree_rationale` 必须为列表（否则 `input-out-of-domain`）；每行是映射，字段封闭为 `{unit_id, axis, comparison_basis, margin, obligation, evidence}`：出现集外键 → `block-field-unexpected`；缺 `unit_id` 或非文本 → `input-missing`。形态判定：行中出现 `axis` / `comparison_basis` / `margin` 任一键即按**轴形态**校验——`axis` ∈ `axis_domain`、`comparison_basis` 非空、`margin` 可解析为数值且 `|margin − 声明 margin| < 1e-9`；否则按**分离义务形态**校验——`obligation` ∈ 声明 obligation token 集且 `evidence` 非空。两形态皆不成立 → finding `degree-rationale-incomplete`（退出 1）；非降级读数中每个准入 unit 必须至少有一条理由行，缺失同样 → `degree-rationale-incomplete`。块 `refusals` 必须为列表（否则 `input-out-of-domain`）；每行是映射，字段封闭为 `{candidate_id, reason, evidence}`：出现集外键 → `block-field-unexpected`；`candidate_id` 非空、`reason` ∈ `refusal_reasons`（封闭集）、`evidence` 为非空字符串或非空字符串列表；违者 → finding `refusal-incomplete`（退出 1）。引擎 MUST 只按声明域校验，不携带任何 refusal/margin/axis/obligation 字面量。(FR-012, FR-013, FR-015, FR-019; SC-005)

- **C-19** (ceiling and top-level units seam; existing reading judge untouched): 声明 `unit_count_ceiling` 读取时校验为 ≥2 的整数（否则事实越域，见 C-13）；判定面 `len(units) > ceiling` → finding `unit-count-exceeds-ceiling`（退出 1）。该上限是独立声明值：绝不从 `concurrency-slot-and-reserve.yaml` 或其具名的运行期 slot 上限推导，绝不约束运行期派发宽度（派发时两个界取较小者生效）。记录顶层 `units` 为既有可选形态：在场时必须为 list（否则 `input-out-of-domain`），每个条目须为映射且带非空 `unit_id`（否则 `input-missing`），每个 `unit_id` 必须 ∈ 块声明单元集（集外 → finding `unit-set-divergence` 退出 1）；块中 unit 缺席顶层列表按既有失败规则处理（按指针），判定面不推断、不补写。既有 `concurrency-check.py` MUST 零感知：只读其具名顶层键（`requested`/`effective`/`effective_reason`/`pattern`/`units`/`remaining_budget`），其 `reading` 动作对携带/不携带 `evidence.structure` 的记录判定结果一致（探针实测 pass、rc 0，`research.md` M-06），其 `ACTIONS` 五动作集不变（不新增第六动作）。(FR-014, FR-017; SC-005, SC-009)

- **C-20** (no recomputation; supersession reference): 判定面 MUST 只逐字渲染记录顶层三元组 `requested` / `effective` / `effective_reason`（缺任一顶层键 → 输入错误 `input-missing`），MUST NOT 重算区间重叠、MUST NOT 重新推导 `effective_reason`（区间计算归 `concurrency-check.py reading` 与 `effective-concurrency.yaml` 按指针）。`supersession` 在场时：引用必须为映射（否则 `input-out-of-domain`）；字段封闭为 `supersession.fields` 两字段（额外键 → `block-field-unexpected`；缺字段 → `input-missing`）；`superseded_graph_digest` 必须匹配 64 位小写 sha256 hex（`^[0-9a-f]{64}$`）且 `change_reason` ∈ `change_reasons`（`scope-change` / `admitted-units-change`），违者 → finding `supersession-invalid`（退出 1）。字段名和取值顺序从声明条目读取（两字段按 `supersession.fields` 声明顺序取位）；判定面只校验在场的引用，不推断其缺席（缺席即未回基线）。(FR-007, FR-017, FR-019; SC-003, SC-007)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-14 | FR-006, FR-017 | `evidence.structure` 路径定位；记录 per-entry 约定；零第二存储；判定只读 |
| C-15 | FR-017, FR-018, FR-019 | 九字段封闭；五必填；三条件字段恰现；违规输入错误码 |
| C-16 | FR-008, FR-009, FR-016, FR-017 | 类域；class_evidence；四类形态约束；must-not-decompose 成员比较与具名 |
| C-17 | FR-010, FR-011, FR-019 | 八字段封闭类型；图良构三不变量 |
| C-18 | FR-012, FR-013, FR-015, FR-019 | 粒度两形态判据；margin 容差；拒绝行封闭校验 |
| C-19 | FR-014, FR-017 | ceiling 超限 finding；独立上限；顶层 units 包含；既有 reading 零感知与五动作 |
| C-20 | FR-007, FR-017, FR-019 | 三元组只渲染不重算；supersession 两字段与格式/域校验 |
