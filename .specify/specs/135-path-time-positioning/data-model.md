# Data Model — 135-path-time-positioning（Path-Time Positioning）

**Feature**: `135-path-time-positioning` → Feature 135 Path-Time Positioning（文件路径的时空定位）
**Date**: 2026-12-22 · 语义 owner：`shared/definitions/path-time-positioning-definitions.md`（plan 阶段尚未落盘，implement 落地）；机器值域 owner：`shared/declarations/facts/path-time-positioning.yaml`（implement 落地）。本文件是 plan 阶段的逻辑模型（实体/不变量/校验规则），不复述 owner 文档的完整闭集正文；条款编号见 `contracts/`。

## 实体（E-01…E-12）

### E-01 — Path-Time Locator（定位符）
- **字段**：`raw_text`（原始文本形态输入）、`input_form` ∈ {`text`, `structured`}、`spatial`（E-02）、`temporal`（E-03）、`anchor`（E-04 或空）、`content_identity`（E-05 或空；仅 `resolve` 结构化输入可携带）、`canonical_text`（仅 `format` 输出/规范输入）。
- **关系**：恰有一个 spatial 与一个 temporal 才构成定位；anchor 可选且至多一个；content_identity 可选且独立、不属于定位语法。
- **约束**：规范文本形态 `<commit-id>:<path>[#<anchor>]`；路径为仓库根相对 POSIX 路径；仓库身份不内嵌；`content_identity` 永不进入规范文本（FR-003、FR-006）。

### E-02 — Spatial Component（空间组件）
- **字段**：`path`（解码后路径）、`safety`（合法 / `unsafe-path` 原因码）、`anchor`（可选 E-04）。
- **约束**：路径不做大小写折叠、不做 NFC/NFD 归一化、不做静默清理；只经 Git 树对象按字节/码点精确匹配（FR-012）。

### E-03 — Temporal Component（时间组件）
- **字段**：`input`（原始时间 token）、`input_category`（fact `time_input_categories`：`full-commit` / `abbreviated-commit` / `mutable-ref`）、`normalized_commit`（完整小写提交对象 ID；仅 resolve/check 成功时）、`object_format`（`sha1` → 40 / `sha256` → 64；仓库上下文探测）。
- **约束**：`parse` 无仓库词法分类 `input_category`（`full-commit` = 恰 40/64 位小写 hex；`abbreviated-commit` = ≥4 位且非 40/64 位小写 hex；`mutable-ref` = 其余可接受输入，含大写/混合大小写 hex）且不归一化；`resolve`/`check` 按仓库对象格式与对象库唯一性核对并归一化为完整小写提交对象 ID 并披露输入类别；可变 ref 在调用时解析一次并写入结果，不作为冻结锚点持久化；大写/混合大小写十六进制不属提交 ID 类（按 `mutable-ref` 候选，无同名 ref → `revision-unresolvable`）；区间/相对表达式/reflog 等 `invalid-locator`（FR-006、FR-010）。

### E-04 — Content Anchor（内容锚点）
- **字段**：`kind`（fact `anchor_kinds`：`line` / `heading` / `symbol`）、`value`（解码后的值）、`resolved_line`（resolve/check 成功时的 1-based 行号；`line` 锚点为其 n；`heading` / `symbol` 为唯一命中所在行）。
- **约束**：每定位符至多一个；空值/缺 `=`/未知种类/多个锚点/未转义 `#` → `invalid-locator`；非空但不合种类判据或不可唯一命中 → `anchor-unresolvable`；`format` 不访问仓库：非法锚点（未知种类、空值、`line` 非 `[1-9][0-9]*`、`symbol` 非 ASCII 标识符）按语法/种类/形状违规记 `invalid-locator`，不使用 `anchor-unresolvable`（FR-005、FR-006）。

### E-05 — Content Identity（内容标识）
- **字段**：`blob_oid`（完整小写十六进制 blob 对象 ID；长度按仓库对象格式）、`match`（`equal` / `mismatch`）。
- **约束**：可选独立组件；仅结构化输入可携带；不进入规范文本、不参与 `parse(format(x)) == x`、不替代空间/时间组件；格式非法属结构化输入错误（exit 2），格式合法但不等 → `content-mismatch`（FR-005、A-08）。

### E-06 — Resolution Result（解析结果）
- **字段**：`category`（fact `result_categories` 11 值）、`exit_class`（0 / 1 / 2）、`message`（失败模板文案）、`commit` / `input_category` / `path` / `blob` / `anchor` / `workspace_observation`（成功时）。
- **类别与退出**：`resolved`（0）；`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`anchor-unresolvable`、`content-mismatch`、`object-missing`（1）；`not-a-git-repo`、`unreadable`（2）；用法/输入/环境错误（未声明选项、非法参数、畸形结构化输入（schema 级：非 JSON、非 JSON 对象、未知键、类型错误、缺必填字段，含 `format` 携带 `content_identity`；仅含内容标识缺时间/路径为 `invalid-locator` 具名例外）、格式非法内容标识、空输入集、事实不可用）以 stderr 诊断退出 2（不伪造结果类别）。
- **单条判定优先级**：语法/分段/转义/路径安全 → 仓库/时间解析 → 路径存在/对象类型 → 锚点解析 → 内容标识比对；多值冲突退出优先级 `2 > 1 > 0`（FR-008、FR-009）。

### E-07 — Workspace Observation（工作区观察）
- **字段**：`value`（fact `workspace_observations`：`not-applicable` / `clean` / `dirty` / `absent`）、`basis`（是否计算）。
- **状态转换**：
  - `not-applicable` ← 输入为不可变提交（完整/缩写）或可变 ref 但解析提交 ≠ 当前 HEAD 或 bare 仓库；
  - 仅当输入类别为可变 ref、解析提交 == 当前 HEAD、上下文有工作树时计算三值：
    - `absent` ← 工作树中该路径无目录项；
    - `clean` ← 工作树该路径为常规文件、字节内容等于解析 blob 字节、且索引以同一 blob ID 跟踪；
    - `dirty` ← 其余情形（内容不同、索引不同/未跟踪、已暂存、非普通文件、父组件 symlink 等）。
- **约束**：观察值永不改变解析结果；解析永不读取工作树/索引内容作为来源（FR-011）。

### E-08 — Declaration Fact（最小声明事实）
- **文件**：`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]；镜像 `.specify/shared/declarations/facts/`）；`kind: mapping`；登记于 `shared/declarations/contract.yaml` 末尾 flat-key。
- **statement 键（固定顺序）**：
  - `actions`: `parse`, `format`, `resolve`, `check`
  - `anchor_kinds`: `line`, `heading`, `symbol`
  - `time_input_categories`: `full-commit`, `abbreviated-commit`, `mutable-ref`
  - `result_categories`: `resolved`, `invalid-locator`, `unsafe-path`, `revision-unresolvable`, `path-absent`, `not-a-file`, `anchor-unresolvable`, `content-mismatch`, `object-missing`, `not-a-git-repo`, `unreadable`
  - `workspace_observations`: `not-applicable`, `clean`, `dirty`, `absent`
  - `canonical_form_tokens`: `temporal_path_separator: ":"`, `anchor_lead: "#"`, `anchor_kind_value_separator: "="`, `escape_lead: "%"`, `escape_percent: "%25"`, `escape_hash: "%23"`
  - `exit_codes`: `ok: 0`, `locator-failure: 1`, `input-error: 2`
- **必需键**：`fact` / `kind` / `statement` / `consumers`（含 `scripts/python/path-time-positioning.py` 与守卫测试）/ `former_carriers: []`。
- **约束**：引擎启动经 `scripts/python/declaration_reader.py` 读取并与其发射条件表做集合相等断言；缺失/损坏/结构不合/失配 → exit 2；代码不得持有第二份封闭元组（FR-019）。

### E-09 — Owner Document（概念 owner 文档）
- **文件**：`shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]）+ 镜像 `.specify/shared/definitions/`。
- **章节（11 章，固定顺序）**：`## Owner Declaration(所有者声明)`、`## Definition and Components(定义与组成)`、`## Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)`、`## Canonical Form, Variants and Escaping(规范形态、可接受变体与转义)`、`## Content Anchors and Content Identity(内容锚点与内容标识)`、`## Time, Object and Repository Semantics(时间、对象与仓库语义)`、`## Resolution and Validation Semantics(解析与校验语义)`、`## Adjacent Concept Boundaries(相邻概念边界)`、`## Framework Surface Adoption Classification(框架面采用分类)`、`## Compatibility, Migration and Non-Goals(兼容、迁移与非目标)`、`## Declarations and Engine Pointers(声明事实与引擎指针)`。
- **内容规模**：相邻概念边界表 13 个概念行（与 requirements `### 相邻概念边界判定` 一致）；框架面采用分类表 14 个面类行（与 requirements `### 采用分类判据与面类映射` 一致）；每行含判据与既有 owner 指针；其他位置只引用不复述（FR-002…FR-004、FR-013、FR-014）。

### E-10 — Adoption Classification（活路径 / 时间冻结分类）
- **字段**：`kind` ∈ {`live-path-reference`, `time-frozen-reference`}、`criterion`（判定问句：目标文件在后续提交变化后该陈述是否仍陈述旧内容）、`accepted_forms`（冻结引用两种形态：(a) 自包含规范定位符/结构化等价；(b) 同记录/同一明确限定小节唯一显式不可变或已归一化提交上下文；多提交记录逐路径绑定）、`rejected_forms`（无时间上下文而暗示当前 HEAD/mtime/最新版本；冻结记录持久化可变 ref 或缩写提交）。
- **状态转换**：混合载体按字段/行分别归类（当前态字段 → 活引用；dated 内容主张 → 冻结引用）；不做回溯重写（FR-013、FR-015、FR-017）。

### E-11 — Wiring Surface Entry（接线面条目）
- **字段**：`source_path`（16 个源文件之一）、`anchor_section`（既有 H2/H3 节）、`pointer_sentence`（仅指 owner 路径 + 一行边界）、`carrier_families`（该文件覆盖的载体族）、`mirror_targets`（同步镜像 / per-tool 副本 / rendered copies）、`existing_owner`（被接线面的既有语义 owner，保持原样）。
- **约束**：只增补指针句；不改既有标题/闭集/文法/步骤；不放宽活引用为冻结；不复制 owner 判据；文本避免 client-neutrality 与 confirmation-gate 禁用模式（FR-016、FR-022、C-51…C-55）。

### E-12 — Guard / Stage Evidence（守卫与阶段证据）
- **字段**：`guard_module`（6 个新守卫模块）、`red_fixture` / `green_fixture`、`mutation_drill`、`stage_evidence`（`test-evidence/plan-gates.txt`、`plan-measurements.txt`、`plan-audit.md`、`plan.jsonl`、`fact-impact-sweep.txt`、`overlap-plan.json`、`eas-snapshot-<sha>.txt`、`dirty-file-baseline.txt`）。
- **约束**：每类检查有红/绿 fixture；至少一次变异演练使具名守卫转红并可复原；E3 `stage-status` 文档型阶段记 `not-run-docs-only`（FR-021、FR-023、SC-010）。

## 不变量（I-01…I-17）

- **I-01** 机器封闭值域唯一来源为事实 [[STR-002]]；引擎只保留与事实做启动相等断言的发射条件表，代码/散文无第二份闭集副本。
- **I-02** 规范时间组件恒为完整小写提交对象 ID（SHA-1 40 / SHA-256 64），并与仓库对象格式一致。
- **I-03** 空间组件与时间组件缺一不可；单组件不构成时空定位；内容标识不替代任一组件。
- **I-04** 规范文本不含 `content_identity`；对规范结构化位置值 `x`（不含内容标识）满足 `parse(format(x)) == x`。
- **I-05** 转义闭集恰为 `%25`/`%23`（大写十六进制），单次解码，无静默规范化/二次解码。
- **I-06** 分段顺序恒为：首个 `:` → 路径短语首个未转义 `#` → 锚点短语首个 `=`。
- **I-07** 路径匹配不做大小写折叠/Unicode 归一化/清理；路径越界或非法形态一律 `unsafe-path`。
- **I-08** 内容锚点闭集为 `line` / `heading` / `symbol`，每定位符至多一个；heading 判据与 pin-audit 同源。
- **I-09** 解析只针对 Git 对象库（commit/tree/blob），永不读取工作树/索引内容作为解析来源。
- **I-10** 工作区观察仅当可变 ref 解析提交 == 当前 HEAD 且有工作树时计算；否则 `not-applicable`。
- **I-11** 退出码 0/1/2 且冲突优先级 `2 > 1 > 0`；空 check 输入退出 2 且不输出 `resolved`。
- **I-12** 批量结果按输入顺序稳定输出并携带 0-based `index`；重复项各自独立结果、不去重。
- **I-13** 同一仓库状态与输入双跑输出逐字节一致（无 mtime/时间戳/随机/时区/区域设置/环境变量顺序依赖）。
- **I-14** 活路径引用保持空间-only，不被强制冻结；时间冻结引用必须绑定不可变时间上下文；不回溯重写既有记录。
- **I-15** 单一 owner 文档 + 单一事实 + 单一引擎 + 最小指针接线；无第二套存储/注册表/数据库/服务/调度器/队列/缓存/持久索引/依赖/命令/技能。
- **I-16** 引擎零写盘（含禁用字节码缓存、无缓存/索引/锁/临时文件）、零网络、不 fetch、不改 Git 状态（工作树/索引/refs/对象库）。
- **I-17** 仓库上下文只取显式 `--repo` 参数；不从引擎自身路径或 `.specify/` 祖先搜索自定位；事实从引擎所属仓库加载。

## 校验规则（V-01…V-28）

| ID | 触发输入 | 判定 / 结果 |
|----|----------|-------------|
| V-01 | 文本缺 `:`、时间组件空、路径短语空 | `invalid-locator`（exit 1） |
| V-02 | 畸形转义：孤立 `%`、非 `%25`/`%23`、小写或其他 `%XX` | `invalid-locator`（exit 1），不规范化/不二次解码 |
| V-03 | 路径中未转义 `#` 作为锚点分隔；锚点值内再出现未转义 `#` | 分隔/多锚点 → `invalid-locator`（exit 1） |
| V-04 | 锚点缺 `=`、未知种类、空锚点值（`#line=`/`#heading=`/`#symbol=`） | `invalid-locator`（exit 1） |
| V-05 | 解码后路径为绝对、前导 `./`、`.`/`..` 段、空段、尾斜杠、反斜杠、NUL/控制字符 | `unsafe-path`（exit 1，固定检查顺序） |
| V-06 | 时间 token 含 `..`、`~`、`^`、`@{`、括号/通配/空白/控制字符等禁用 revision 表达式 | `invalid-locator`（exit 1） |
| V-07 | 40/64 位完整 ID 形状长度与仓库对象格式不符 | `revision-unresolvable`（exit 1），不回退为缩写/ref |
| V-08 | 缩写歧义/不存在、缩写形状不短于仓库完整 ID 长度（如 SHA-1 收到 41–63 位）、ref 不存在、非 commit 对象、annotated tag 剥离链后非 commit | `revision-unresolvable`（exit 1） |
| V-09 | 浅克隆/部分克隆缺 commit/tree/blob 对象（含解析过程缺失对象） | `object-missing`（exit 1），不 fetch/不回退 |
| V-10 | 该提交树无精确路径（含重命名不跟随、大小写/Unicode 不同） | `path-absent`（exit 1） |
| V-11 | 路径条目为 tree（040000）、symlink（120000）、gitlink（160000） | `not-a-file`（exit 1） |
| V-12 | `line` 值非 `[1-9][0-9]*`、越界、空 blob（行数 0）、含前导零/正号非法 | `anchor-unresolvable`（exit 1） |
| V-13 | `heading` 全 blob 命中 0 次或多次（含重复标题、文本含 `#`/特殊字符） | `anchor-unresolvable`（exit 1）；匹配与 pin-audit `_heading_texts` 同源 |
| V-14 | `symbol` 非 ASCII 标识符或全文整词命中 0 次或多次 | `anchor-unresolvable`（exit 1） |
| V-15 | 带锚点时 blob 严格 UTF-8 解码失败或含 NUL；不带锚点可回报 blob ID | `anchor-unresolvable`（exit 1） / 正常 `resolved` |
| V-16 | 显式结构化 `content_identity` 格式非法 / 格式合法但与 blob 不等 / 只给内容标识无空间+时间 | 格式非法 exit 2（字符/形状先校验；长度在仓库上下文对象格式探测后核对，仍 exit 2）；不等 `content-mismatch`（exit 1）；仅内容标识 `invalid-locator`（exit 1，按 `2>1>0` 在仓库环境错误之后判定） |
| V-17 | 结构化输入畸形（schema 级封闭边界：非 JSON、非 JSON 对象、未知键、类型错、缺必填、format 带 `content_identity`；具名例外：resolve 携带 `content_identity` 缺时间/路径 → V-16 `invalid-locator`）；format 非规范时间 / 非法路径 / 非法锚点 | 畸形 exit 2；空时间/空路径 `invalid-locator`（exit 1）；format 非规范时间或非法锚点 → `invalid-locator`（exit 1）；format 非法路径 → `unsafe-path`（exit 1） |
| V-18 | `parse` 输入含合法语法的 ref/对象/锚点但仓库不可解析 | 仍成功（parse 不访问仓库、不判可解析性） |
| V-19 | `resolve`/`check` 缺 `--repo`、路径非 Git 仓库、顶级目录不可解析、不可读 | 用法错 exit 2 / `not-a-git-repo` exit 2 / `unreadable` exit 2 |
| V-20 | 工作区状态（clean/dirty/absent/not-applicable） | 按 E-07 判定；解析不受影响 |
| V-21 | 单条同时存在多类失败 | 按 E-06 优先级取首个类别；退出码取 `2>1>0` |
| V-22 | `check` 空输入 / 重复定位符 / 多条顺序 | 空输入 exit 2；重复项各自结果保留输入序与 `index`；汇总 total/resolved/failed |
| V-23 | 事实缺失/损坏/结构不合/与引擎条件表失配 | exit 2，不输出结果（`--help`/`--version` 除外） |
| V-24 | 输出确定性与文案 | 固定 key 顺序；无绝对路径/时间戳；错误文案按模板；双跑逐字节一致 |
| V-25 | 接线指针句 | 只指 owner 路径 + 一行边界；不改既有标题/闭集/文法/步骤；不含 client-neutrality 禁用模式与 `BLOCKING_RE` 命中词 |
| V-26 | `contract.yaml` 追加行、镜像与副本 | 末尾恰一行 `path-time-positioning: ...`；镜像逐字节一致；per-tool 副本由生成器再生 |
| V-27 | 既有守卫重钉 | 4 个受影响既有测试精确更新（R-09）且不削弱；其他断言不变 |
| V-28 | 阶段边界与 E3 | plan 阶段只写规格产物与注册状态 `Planned`；不触碰实现面；`plan.jsonl` 记 `not-run-docs-only` |
