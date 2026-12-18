# Data Model — 131-pre-action-structure-review

**Stage**: plan（Phase 1）· **Date**: 2026-12-18
**Owner boundary**: 本文件是设计投影（设计期逻辑模型），不是第二 owner。机器读值域的唯一 owner 是 `shared/declarations/facts/pre-action-structure-review.yaml`；概念含义的唯一 owner 是 `shared/definitions/pre-action-structure-review-definitions.md`；既有 concurrency reading record schema 归 `shared/declarations/facts/effective-concurrency.yaml` 与 `scripts/python/concurrency-check.py`，本文件只按指针引用。所有取值以 `requirements.md` § Clarified Declared Value Domains 为固定输入。

## Entities

### E-1 — 声明事实条目（facts entry）

`shared/declarations/facts/pre-action-structure-review.yaml`（镜像 `.specify/shared/declarations/facts/pre-action-structure-review.yaml`），`fact: pre-action-structure-review`、`kind: mapping`，block-subset/v1 可加载（两空格缩进、块映射/块序列/标量；无 flow collection / anchor / tag / 块标量）。必填 fact 键：`fact`、`kind`、`statement`、`consumers`、`former_carriers`（+ `note` 说明串）。`statement` 八键（每键的机器读值域见 § Clarified Declared Value Domains）：

| statement 键 | 形状 | 说明 |
|--------------|------|------|
| `structure_classes` | 有序 token 列表（长度 4） | 声明顺序即总优先级；位置 0 = 非可分解类（must-not-decompose），位置 2 = 多单元类（decomposable），其余为单单元类 |
| `coordination_cost` | 映射 | `axis_domain`（3 token 有序列表）、`margin`（标量 `0.25`，引擎按正数解析）、`unit`（标量 `fraction`）、`obligations`（3 行映射：`token` + `evidence_form`，token 唯一） |
| `unit_count_ceiling` | 整数标量 `4`（≥2） | 独立声明值：不取自 slot 事实、不约束运行期派发宽度；派发时与运行期界取较小者 |
| `refusal_reasons` | 有序 token 列表（5） | 封闭拒绝理由集；同一处 `trivial-tier-anti-fragmentation` 为 trivial 优先级所用理由 |
| `shape_serial_codes` | 有序映射（4 行键→码列表） | 键序即形态优先级；每个码 ∈ `serial-reason.yaml` 既有词表；`no-legal-carrier` 行两码由探针条件决定恰一 |
| `structure_block` | 映射 | `location`（`evidence.structure`）、`fields`（九封闭字段）、`deciding_shape_present_when`（`must-not-decompose`）、`supersession`（`fields` 两字段 + `change_reasons` 两 token） |
| `digest` | 映射 | `algorithm`（`sha256`）、`canonicalization`（`canonical-json-sorted-compact-per-unit-newline-joined`）、`unit_fields`（八字段声明顺序） |
| `degradation_reasons` | 有序 token 列表（10，最小长度 10） | 位置 0–9 固定：0–2 事实条目不可读路径、3–4 输入缺失/越域、5–6 记录缺失/不可读、7–9 块缺失/不可读/块字段意外 |

`consumers` 恰为 `scripts/python/structure-review-check.py` 与 `tests/contract/test_structure_review_declarations.py`；`not_evaluated` 字面量**不**在本条目重声明，按指针读自 `effective-concurrency.yaml` 的 `statement.not_evaluated_literal`。条目经 `shared/declarations/contract.yaml` 末尾追加式平铺行 `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml` 注册（先登记、后消费；既有键零改动）。

### E-2 — 结构分类判定（structure class verdict）

块字段 `class`。值域 = E-1 `structure_classes` 四 token ∪ 降级字面量（读自 `effective-concurrency.yaml`）。位置角色：0 = 非可分解类（触发 `deciding_shape` 条件）、2 = 多单元类、其余 = 单单元类。降级时 `class` 取降级字面量且必须携带 `degradation_reason`。

### E-3 — 执行单元（unit）

块 `units` 列表的每一项，含八个声明字段（顺序由 E-1 `digest.unit_fields` 拥有：`unit_id`, `scope`, `inputs`, `output_paths`, `write_domain`, `depends_on`, `carrier`, `verifier`）：

| 字段 | 类型与约束 |
|------|------------|
| `unit_id` | 非空字符串；run 内唯一（图良构不变量 I-03） |
| `scope` | 非空字符串 |
| `inputs` | 字符串列表（元素非空）；可为空列表 |
| `output_paths` | 字符串列表（元素非空） |
| `write_domain` | 字符串列表（元素非空） |
| `depends_on` | 字符串列表（元素非空）；可为空列表 |
| `carrier` | 非空字符串；语义为既有三种执行模式之一（按指针引用 `subagent-definitions.md` § Three Execution Modes，本文件不复述模式名表） |
| `verifier` | 非空字符串；语义为区别于 executor 的独立验证者身份（规则按指针） |

单元字段集封闭：缺任一字段 → 输入错误（`input-missing`）；出现八字段之外的键 → 输入错误（`block-field-unexpected`）。标量角色类型错误 / 列表角色不是字符串列表 → 输入错误（`input-out-of-domain`）。

### E-4 — 执行图与图 digest（execution graph & digest）

有序 unit 列表即声明提议顺序 = 合并顺序（图级顺序无额外字段）。Join：每条 `depends_on` 边一个 join 点；消费步骤等待全部前驱 settle；合并规则为声明顺序拼接（规则语义归 owner 文档；派发/join/失败规则按指针归既有并发义务 owner）。

**digest 规范重算**：对块 `units` 依声明顺序，每个 unit 取八个声明字段构造对象（键顺序无关），`json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`；各 unit 序列化以单个 `\n` 连接；UTF-8 编码取 `hashlib.sha256(...).hexdigest()` 小写十六进制（64 hex）。`graph_digest` 字段承载该值；判定面始终渲染 `{recorded, recomputed, match}`。

### E-5 — 粒度理由行（degree rationale row）

块 `degree_rationale` 列表的每一项；封闭字段集 `{unit_id, axis, comparison_basis, margin, obligation, evidence}`。

- **轴形态**：行中出现 `axis` / `comparison_basis` / `margin` 任一键即按轴形态判定——`axis` ∈ `axis_domain`、`comparison_basis` 非空字符串、`margin` 可解析为数值且 `|margin − 声明 margin| < 1e-9`。
- **分离义务形态**：否则（未出现轴形态任一键时）——`obligation` ∈ `obligations` token 集且 `evidence` 非空。
- 两形态皆不成立，或（非降级读数）某个准入 unit 缺少理由行 → finding `degree-rationale-incomplete`（退出 1）。
- 行缺 `unit_id` → 输入错误 `input-missing`；出现封闭字段之外的键 → 输入错误 `block-field-unexpected`；行不是映射 / 列表不是列表 → 输入错误 `input-out-of-domain`。

### E-6 — 拒绝行（refusal row）

块 `refusals` 列表的每一项；封闭字段集 `{candidate_id, reason, evidence}`。`reason` 必须 ∈ `refusal_reasons`；`evidence` 必须为非空字符串或非空字符串列表；`candidate_id` 非空。违者 → finding `refusal-incomplete`（退出 1）；行出现额外字段 → 输入错误 `block-field-unexpected`；行不是映射 / 列表不是列表 → 输入错误 `input-out-of-domain`。

### E-7 — 结构读区块（structure reading block）

位于既有 concurrency reading record 的 `evidence.structure`（位置由 E-1 `structure_block.location` 声明；读取时按点分路径定位）。九字段封闭集（`structure_block.fields`）：

| 字段 | 必需性 | 条件 |
|------|--------|------|
| `class` | 必填（五必填之一） | 值域见 E-2 |
| `class_evidence` | 非必填但非降级时须非空 | 缺失/空白 → finding `class-evidence-missing`（退出 1）；降级时不要求 |
| `units` | 必填 | E-3 列表；必须为列表 |
| `graph_digest` | 必填 | 非空字符串；与 E-4 重算比较 |
| `degree_rationale` | 必填 | E-5 列表 |
| `refusals` | 必填 | E-6 列表 |
| `deciding_shape` | 条件字段 | 恰在 `class == structure_block.deciding_shape_present_when`（`must-not-decompose`）时**必现**（缺 → `input-missing`；值不在 `shape_serial_codes` 键集 → `input-out-of-domain`）；否则出现即 `input-out-of-domain` |
| `supersession` | 条件字段 | 恰在回基线时出现；见 E-8 |
| `degradation_reason` | 条件字段 | 恰在降级（`class == not_evaluated` 字面量）时必现（缺 → `input-missing`；值不在 `degradation_reasons` → `input-out-of-domain`）；否则出现即 `input-out-of-domain` |

块内出现九字段之外的键 → 输入错误 `block-field-unexpected`；五必填缺一 → 输入错误 `input-missing`；区块本身不是映射 → `block-unreadable`；路径上某层缺失 → `block-missing`。

### E-8 — Supersession 引用

`supersession` 在场须恰两字段（顺序按 `supersession.fields`：`superseded_graph_digest`, `change_reason`）：额外字段 → 输入错误 `block-field-unexpected`；缺字段 → 输入错误 `input-missing`；引用不是映射 → 输入错误 `input-out-of-domain`。`superseded_graph_digest` 须为 64 位小写 sha256 hex；`change_reason` 须 ∈ `change_reasons`（`scope-change` / `admitted-units-change`）；否则 finding `supersession-invalid`（退出 1）。判定面校验在场的引用，不推断其缺席（缺席即不回基线）。

### E-9 — 判定读数（judgement reading，输出模型）

单一内存判定 `judge(record_path, repo)` 的两面输出：

- **JSON 面**（`--json`；`json.dumps(..., sort_keys=True, indent=2, ensure_ascii=False)`）键：`record`、`decision`（`pass` / `fail` / `input-error`）、`reason`（仅输入错误；降级理由 token 之一，否则 `null`）、`findings`（`{code, detail}` 列表）、`class`、`class_evidence`、`units`（整数计数）、`graph_digest`（`{recorded, recomputed, match}` 或 `null`）、`concurrency`（`{requested, effective, effective_reason}`，逐字渲染记录顶层三元组）、`degree`（`{rationale, refusals}` 计数）。
- **Finding 码（封闭 9+1）**：`digest-mismatch`、`class-shape`、`class-evidence-missing`、`graph-well-formedness`、`unit-set-divergence`、`refusal-incomplete`、`degree-rationale-incomplete`、`unit-count-exceeds-ceiling`、`supersession-invalid`；输入错误时 findings 为单条 `{code: "input-error", detail}`。
- **输入错误读数的固定形状**：`decision="input-error"`、`class=null`、`class_evidence=null`、`units=0`、`graph_digest=null`、`concurrency={requested:null, effective:null, effective_reason:null}`、`degree={rationale:0, refusals:0}`；stderr 一行 `error: <detail>`；退出 2。
- **人读面**（缺省）：逐行渲染同名字段（`record:` / `decision:` / `reason:` / `class:` / `class_evidence:` / `units:` / `graph_digest:` / `graph_digest_recomputed:` / `graph_digest_match:` / `requested:` / `effective:` / `effective_reason:` / `degree_rationale:` / `refusals:` / `findings:` + 每 finding 一行 `finding: <code> | <detail>`）。无时间戳；同输入两面逐字节确定。

### E-10 — 既有并发读数记录（按指针引用，不重定义）

`schema` owner：`shared/declarations/facts/effective-concurrency.yaml`（三字段 `requested` / `effective` / `effective_reason`、`not_evaluated` 字面量、区间重叠计算与 `triple_rule`）；判定 owner：`scripts/python/concurrency-check.py` 的 `reading` 动作。本特性只消费/渲染的三元组（缺任一顶层键 → 输入错误 `input-missing`），并读取可选顶层 `units` 列表做集合包含判定：顶层列表在场时须为 list（否则 `input-out-of-domain`），每个条目须为映射且带非空 `unit_id`（否则 `input-missing`），每个 `unit_id` 必须 ∈ 块声明单元集（集外 → finding `unit-set-divergence` 退出 1）；块中 unit 缺席顶层列表按既有失败规则处理（按指针），判定面不推断、不补写。**写者** = 运行中的 session-holding agent 的一次性前置评估（与既有 reading triple 同一写者、同一既有 per-entry 命名约定 `*.reading.yaml` 与既有记录目录）；判定面只读、零写入。

### E-11 — 降级理由与降级路径

降级理由 token 集归 E-1 `degradation_reasons`（位置 0–9 固定）。降级读数 = 记录里 `class` 取 `not_evaluated` 字面量 + `degradation_reason` 在场且 ∈ 域；该读数被判定面**忠实渲染**并判 `pass`（退出 0），其 `class-shape` 约束为「恰 1 个 unit」，其 `degree_rationale` 可空（非降级才要求每个准入 unit 有理由行）；`class_evidence` 在降级时不要求。事实条目缺失/不可读/越域时，评估面降级记录，判定面则直接判输入错误（退出 2）：理由优先取 fact 中已可读的 `degradation_reasons` 位置 0–2；仅当 partial 列表不可得时回退到引擎协议常量组 `("facts-missing", "facts-unreadable", "facts-out-of-domain")`。

## Invariants

- **I-01 单一声明点**：E-1 是全部机器读值域的唯一声明 owner；引擎不得复制域值字面量（协议/位置 schema 常量除外，由声明守卫钉住）；owner 文档只按指针引用；非 spec 的 `shared/` 树固定字符串扫描不得找到 classes / refusal / boundary 集合的第二处声明。
- **I-02 digest 确定性**：对同一有序 unit 列表，规范重算恒得同一 64 位小写 hex；任一声明字段变化即改变 digest 输入；重算不依赖字典键序或设备环境（`sort_keys=True, separators=(",",":"), ensure_ascii=False`，`\n` 连接，UTF-8）。
- **I-03 图良构**：(a) `unit_id` 在 run 内唯一；(b) 每个 `depends_on` id 解析到更早的声明位置（因此无环）；(c) 一条边存在当且仅当依赖 unit 的 `inputs` 与前驱的 `output_paths` 有交集（仅排序边与未声明消费都是缺陷）。违者 → finding `graph-well-formedness`。
- **I-04 类-形态约束**：降级 → 恰 1 unit；`must-not-decompose`（位置 0）→ 恰 1 unit + `deciding_shape` 在场 + 记录的 `effective_reason` ∈ 该形态在 `shape_serial_codes` 的码行 + 非空 `class_evidence` 具名该形态；`decomposable`（位置 2）→ ≥2 units；其余两单单元类 → 恰 1 unit。违者 → finding `class-shape`。
- **I-05 条件字段恰现**：`deciding_shape` 仅在 `class == deciding_shape_present_when` 时允许/必现；`degradation_reason` 仅在降级时允许/必现；`supersession` 仅回基线时出现且恰两字段。违反 → 输入错误（`input-missing` / `input-out-of-domain` / `block-field-unexpected`）。
- **I-06 粒度理由完整**：非降级读数中每个准入 unit 有且至少一条理由行；轴形态/义务形态的判据见 E-5；`margin` 容差 `< 1e-9`；声明 `margin` 本身必须可解析为 >0 的数（否则事实越域，退出 2）。
- **I-07 拒绝完整**：每条拒绝恰有一个 ∈ `refusal_reasons` 的理由与非空证据；缺任一项 → `refusal-incomplete`。
- **I-08 上限约束**：`len(units) > unit_count_ceiling` → `unit-count-exceeds-ceiling`（退出 1）；声明上限须为 ≥2 整数（否则事实越域，退出 2）；上限独立于 `concurrency-slot-and-reserve.yaml` 与运行期 slot 上限。
- **I-09 supersession 有效**：见 E-8；无效 → `supersession-invalid`。
- **I-10 顶层 unit 集包含**：顶层 `units`（在场时）的每个 id ∈ 块声明单元集；集外 → `unit-set-divergence`；块单元缺席顶层不推断。
- **I-11 一条记录 / 零第二存储**：判定只读（零写入/零缓存/零网络/仅标准库）；结构块骑既有 reading record；不建第二记录/存储/索引/日志。
- **I-12 失败关闭（fail-closed）**：事实条目 / 记录 / 块缺失、不可读、不完整或越域 → 输入错误（退出 2），绝不判通过或给出缺省分类；降级读数是「已记录的读数」，被忠实渲染为 pass。
- **I-13 集成边界**：FR-021 具名的集成 owner 在源与镜像两树相对实现入口基线逐字节一致；`flow-class` 轴不动；确认门控保持权威；MIEB 零引用；常驻指令层零新增小节。

## Validation Rules（条件 → 结果映射）

| ID | 条件 | 结果 / 退出 | 输出字段 |
|----|------|-------------|----------|
| V-01 | 事实条目缺失 / 不可读 / 越域（结构、kind、域值） | 输入错误 exit 2；`reason` = `degradation_reasons` 位置 0 / 1 / 2（或回退组） | `decision=input-error`、`input-error` finding |
| V-02 | 记录文件缺失 / 不可读或非映射（子集解析失败） | 输入错误 exit 2；`record-missing` / `record-unreadable` | 同上 |
| V-03 | 顶层三元组缺任一键（`requested`/`effective`/`effective_reason`） | 输入错误 exit 2；`input-missing` | 同上 |
| V-04 | `evidence.structure` 路径缺失 / 块不是映射 | 输入错误 exit 2；`block-missing` / `block-unreadable` | 同上 |
| V-05 | 块 / unit / 粒度行 / 拒绝行 / supersession 出现封闭集之外字段 | 输入错误 exit 2；`block-field-unexpected` | 同上 |
| V-06 | 五必填块字段缺失；八 unit 字段缺失；`class` 缺失或非文本（无 class token）；粒度行缺 `unit_id` 或非文本；`deciding_shape` 缺失（在其条件内）；`degradation_reason` 缺失；supersession 缺字段；顶层 units 条目非映射或缺 `unit_id`；顶层三元组缺键 | 输入错误 exit 2；`input-missing` | 同上 |
| V-07 | 越域或类型错误：`class` 非空文本但不在域 ∪ 字面量；`deciding_shape` 不在 shape 键集；`degradation_reason` 不在域；units 非 list、unit 标量角色非字符串/空、列表字段非字符串列表；粒度行 / 拒绝行非映射；supersession 非映射；顶层 units 非 list；`deciding_shape` 或 `degradation_reason` 在非允许条件出现 | 输入错误 exit 2；`input-out-of-domain` | 同上 |
| V-08 | 非降级时 `class_evidence` 缺失或空白 | finding exit 1；`class-evidence-missing` | `decision=fail` |
| V-09 | 类-形态矛盾（I-04 任一款） | finding exit 1；`class-shape` | `decision=fail` |
| V-10 | `graph_digest` 与规范重算不等 | finding exit 1；`digest-mismatch` | `decision=fail` |
| V-11 | 图良构缺陷（I-03 任一款） | finding exit 1；`graph-well-formedness` | `decision=fail` |
| V-12 | 粒度理由缺失/无效（I-06） | finding exit 1；`degree-rationale-incomplete` | `decision=fail` |
| V-13 | 拒绝行不完整（I-07） | finding exit 1；`refusal-incomplete` | `decision=fail` |
| V-14 | supersession 非法（I-09） | finding exit 1；`supersession-invalid` | `decision=fail` |
| V-15 | 顶层 unit id 在读区块集外（I-10） | finding exit 1；`unit-set-divergence` | `decision=fail` |
| V-16 | 准入数超声明上限（I-08） | finding exit 1；`unit-count-exceeds-ceiling` | `decision=fail` |

所有 finding 均以 `{code, detail}` 记入 `findings`；多条 finding 可并存，退出码由 `decision` 决定（0 `pass` / 1 `fail` / 2 `input-error`）。输入错误在解析到发现即停止（fail-fast），不产出部分读数。

## State Transitions

```text
请求到达（人类用户或自动面）
  → 既有一次性前置评估（同一触发 / run 身份 / 读数记录）
      ├─ 载体能力探针先读（门内证据，非真实动作）
      ├─ 结构面分类 + 准入（E-2 / E-3 / E-4 / E-5 / E-6）
      └─ 既有并发条件判定准入单元表 → 同一 reading record 的 evidence.structure（E-7）
            ├─ trivial / standard → 1 unit + 既有 factual single-unit 码
            ├─ decomposable → ≥2 units，无串行码
            ├─ must-not-decompose → 1 unit + deciding_shape + 映射码（E-1 shape_serial_codes）
            └─ 降级（not_evaluated + degradation_reason）→ 1 unit + 既有 factual 码
无实质变化重入 → 不产生第二评估 / 第二记录
实质变化（scope / admitted units）→ 同一记录内回基线（E-8 supersession），绝不写第二记录
判定面 judge(record, repo) → E-9 读数（pass / fail / input-error）
```
