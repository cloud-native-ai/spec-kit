# Data Model — 137-file-spacetime-coordinate（File Space-Time Coordinate / 文件时空坐标）

**Feature**: 137-file-spacetime-coordinate → Feature 137 File Space-Time Coordinate（文件时空坐标）
**Date**: 2026-12-23
**依据**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`（22 FR / 10 SC）；语义 owner `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]）；机器值域 owner `shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]）；接口契约 `contracts/coordinate-grammar.contract.md`（C-01…C-16）与 `contracts/engine-interface.contract.md`（C-17…C-37）；声明与接线 `contracts/declaration-and-wiring.contract.md`（C-38…C-52）。

本文件是逻辑数据模型（实体、不变量与校验规则），不定义第二值域；封闭成员集以 [[STR-002]] 为准，语义判据以 [[STR-001]] 为准。

## 实体（E-01…E-10）

### E-01 — File Space-Time Coordinate（文件时空坐标）

文件条目的唯一坐标实体；规范文本形态由三部分组成：固定协议前缀 `file://`、仓库根相对 filepath、Git 版本标识 hash（文本规范形态 `file://<filepath>@<hash>`）；结构化值恰为两键 `{filepath, hash}`——协议前缀由协议固定、不是字段/不参与键集（E-06）。**不含** anchor、selector、line/heading/symbol 或 content_identity。字段：

| 字段 | 类型 | 来源 | 约束 |
|------|------|------|------|
| `locator` | string（text 输入时） | 原始输入 | 以字面 `file://` 开头；按 last-`@` 切分（C-01、C-02） |
| `filepath` | string | 切分左部或结构化 `filepath` | 零转义字面、路径安全合法（C-03、C-04） |
| `hash` | string | 切分右部或结构化 `hash` | 合法 hash token（C-05）；format 时完整小写 40/64 hex（C-08） |
| `input_category` | enum（3） | parse 词法分类 | `full-commit` / `abbreviated-commit` / `mutable-ref`（C-07） |

关系：`E-01` 的 `filepath` 是 `E-02` 实例，`hash` 是 `E-03` 输入实例；解析后产出 `E-04`。

### E-02 — Filepath Component（文件路径组件）

| 字段 | 类型 | 约束 |
|------|------|------|
| `value` | string | 仓库根相对 POSIX 路径；零转义（`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]` 字面）；无大小写折叠/Unicode 归一化（C-03） |
| `safety` | check | 非绝对/无前导 `/`、无前导 `./`、无 `.`/`..` 段、无空段、无尾 `/`、无反斜杠、无 NUL/控制字符（C-04） |

不内嵌仓库身份；仓库身份只由显式 `--repo` 上下文给出（C-14）。

### E-03 — Temporal Component（时间组件输入）

| 字段 | 类型 | 约束 |
|------|------|------|
| `token` | string | 非空；非 `:`/`#`/`{`/`}`/空白/控制字符；非区间/相对表达式/reflog/通配（`?`/`*`/`[`/`]`）/反斜杠 `\`/前导 `-`/斜杠边界/`.lock`；`#`/`[` 取 selector 消息（V-03），其余非法 token 取 `unsupported temporal expression`（V-04）；`{`/`}` 禁用使文本末位切分后的 `{1}` 与结构化 `HEAD@{1}` 对称拒绝；`@` 不被本层禁止：文本切分后 hash 侧不含 `@`（末位切分），结构化 `hash` 字符串可含 `@` 但须按 C-05 逐项判定；filepath 侧 `{`/`}` 为字面字符 |
| `input_category` | enum（3） | `full-commit`（恰 40/64 小写 hex）、`abbreviated-commit`（≥4 且非 40/64 小写 hex）、`mutable-ref`（其余含 HEAD/branch/tag/大写混合 hex）（C-07） |
| `normalized_commit` | string（resolve/check 输出） | 完整小写 commit 对象 ID，长度随仓库对象格式 `sha1` 40 / `sha256` 64（C-12、C-15） |

`parse` 只产出 `token` 与 `input_category`，不归一化；`format` 只接受完整小写 40/64 位 hex（C-08）。

### E-04 — Resolution Result（解析结果）

`resolve` 成功记录与 `check` 逐项成功记录是两种不同形状（C-23、C-24）；成功记录的 `result` 固定为 `resolved`，失败类别属独立失败记录形状（带 `message`、无 success-only 字段，见下）。

**resolve 成功记录**：

| 字段 | 类型 | 约束 |
|------|------|------|
| `schema_version` | int | 1 |
| `action` | enum | `resolve` |
| `result` | string（固定值） | 固定为 `resolved`（C-23、C-24）；失败类别属独立失败记录形状（见下，C-26/E-09） |
| `input_form` | enum | `text` / `structured` |
| `locator` | string | 仅 `text` 输入出现；`structured` 输入省略 |
| `filepath` | string | 原样字面 filepath |
| `hash` | string | 输入时间 token（未归一化） |
| `commit` | string | 归一化完整小写 commit 对象 ID |
| `blob` | string | 提交树中常规文件 blob 对象 ID（定位到文件本身的证明） |
| `workspace_observation` | enum（4） | `not-applicable` / `clean` / `dirty` / `absent`（E-05） |
| `input_category` | enum（3） | 输入时间类别 |

**check 逐项成功记录**（`results[]` 的元素；无 `schema_version`/`action`/`input_form`）：

| 字段 | 类型 | 约束 |
|------|------|------|
| `index` | int | 0-based 输入序 |
| `locator` | string | 原文本定位符 |
| `result` | string（固定值） | 固定为 `resolved`（C-23、C-24）；失败类别属独立失败记录形状（见下，C-26/E-09） |
| `input_category` | enum（3） | 输入时间类别 |
| `filepath` | string | 原样字面 filepath |
| `hash` | string | 输入时间 token |
| `commit` | string | 归一化完整小写 commit 对象 ID |
| `blob` | string | 常规文件 blob 对象 ID |
| `workspace_observation` | enum（4） | 四值观察（E-05） |

`resolve` 失败记录为独立形状（C-23）：定位符失败 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`；环境失败（`not-a-git-repo`/`unreadable`）`{schema_version, action:"resolve", result, message}`。失败记录的 `result` 取 9 值闭集中的非 `resolved` 类别（C-26、E-09），带 `message`，不含 `filepath`/`hash`/`commit`/`blob`/`workspace_observation`/`input_category` 等 success-only 字段。

`check` 信封 `{schema_version:1, action:"check", results:[...], summary:{total, resolved, failed}}` 的 `summary` 与 `schema_version`/`action` 属信封层；逐项成功 `result` 固定为 `resolved`，逐项失败为 `{index, locator, result, message}`（失败 `result` 取 9 值闭集中的非 `resolved` 类别，带 `message`、不含 success-only 字段；C-24、C-26、C-29）。结果 MUST NOT 含 `anchor`/`content_identity` 字段。

### E-05 — Workspace Observation（工作区观察）

| 值 | 条件 |
|----|------|
| `not-applicable` | 输入为不可变提交（完整/缩写）；或可变 ref 但解析提交 ≠ 当前 `HEAD`；或 bare 仓库 |
| `absent` | 可变 ref + 解析提交 = `HEAD` + 有工作树，且工作树该路径无目录项 |
| `clean` | 同上前提，且工作树该路径为常规文件、字节内容等于解析 blob 字节、索引以同一 blob 对象 ID 跟踪 |
| `dirty` | 同上前提，其余情形（字节不同、索引对象不同或未跟踪、已暂存改动、非普通文件等） |

只读观察（nofollow `lstat`、字节比较、只读索引查询），不刷新索引、不改变解析结果（C-16）。

### E-06 — Structured Input（结构化输入）

`--structured` 的单一 JSON 对象；`format` 与 `resolve` 的键集 MUST 恰为：

| 字段 | 类型 | 必填 | 约束 |
|------|------|------|------|
| `filepath` | string | 是 | 按 `E-02` 校验；空串 → `invalid-locator` |
| `hash` | string | 是 | 按 `E-03`/C-05 词法校验（三类时间输入 `full-commit`/`abbreviated-commit`/`mutable-ref` 均合法，含大写/混合 hex 属 `mutable-ref`，C-07/C-12/FR-011）；`format` 另施 C-08 规范形校验（完整小写 40/64 位 `[0-9a-f]`，拒缩写/可变 ref/大写混合 hex）；任一动作遇 C-05 非法 token → `invalid-locator`；空串 → `invalid-locator` |

未知键（含已移除的 `anchor`/`selector`/`content_identity` 以及 `locator`/`prefix` 等文本/前缀键）、缺键、类型错误、非 JSON、非对象 → 畸形结构化输入（退出 2），无例外分支（C-10、C-11、C-20）。

### E-07 — Declaration Fact（声明事实）

载体 `shared/declarations/facts/path-time-positioning.yaml`（框架源 + 镜像）。

| 顶层键 | 值/结构 |
|--------|---------|
| `fact` | `path-time-positioning`（[[STR-008]]，保持不变） |
| `kind` | `mapping` |
| `statement` | 精确 6 键映射（见下） |
| `consumers` | 7 项既有消费者列表（引擎 + 6 守卫模块） |
| `former_carriers` | `[]` |

`statement` 精确 6 键：

| statement 键 | 类型 | 精确成员/键 |
|--------------|------|-------------|
| `actions` | list（4） | `parse`、`format`、`resolve`、`check` |
| `time_input_categories` | list（3） | `full-commit`、`abbreviated-commit`、`mutable-ref` |
| `result_categories` | list（9） | `resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable` |
| `workspace_observations` | list（4） | `not-applicable`、`clean`、`dirty`、`absent` |
| `canonical_form_tokens` | mapping（2） | `scheme_prefix: "file://"`、`filepath_hash_separator: "@"` |
| `exit_codes` | mapping（3） | `ok: 0`、`locator-failure: 1`、`input-error: 2` |

无 `anchor_kinds`；无转义 token；`shared/declarations/contract.yaml` 保持 122 行、122 行登记原样（C-38、C-39）。

### E-08 — Owner Document（概念 owner 文档）

`shared/definitions/path-time-positioning-definitions.md`（+ 镜像）。11 个固定 H2 章节（C-41）；含 14 行相邻概念边界表与 14 行框架面采用分类表（C-44）；Owner Declaration 与定义章首给出 [[STR-007]] 与别名（C-42）；client-neutral 地声明取代历史 `135-path-time-positioning` 坐标协议定义（C-43）。

### E-09 — Result Category / Exit Code（结果类别与退出码）

| 结果类别 | 退出码 | 触发 |
|----------|--------|------|
| `resolved` | 0 | 解析成功（全部操作成功） |
| `invalid-locator` | 1 | 语法/切分/前缀/selector/非法 hash token/`format` 非规范时间 |
| `unsafe-path` | 1 | 路径安全违例（含 `file:///abs` 与 `format` 非法路径） |
| `revision-unresolvable` | 1 | 完整 ID 长度不符对象格式/缩写歧义/非 commit/annotated tag 剥离失败 |
| `path-absent` | 1 | 提交树中不存在该路径 |
| `not-a-file` | 1 | 树/符号链接/gitlink 非一般文件 blob |
| `object-missing` | 1 | 浅克隆缺失对象（不 fetch） |
| `not-a-git-repo` | 2 | 非 Git/非根/子目录/不存在（结果信封） |
| `unreadable` | 2 | 仓库/索引/对象存储不可读（结果信封） |

退出码优先级 `2 > 1 > 0`；空 check 输入集退出 2 且无 `resolved`；用法/输入/事实错误退出 2 仅 stderr（C-27、C-30）。

### E-10 — Wiring / Glossary / Map Surface（接线、术语与地图面）

- `framework-map.md` 三行（owner/fact/engine）更新为 [[STR-007]] 与 `file://<filepath>@<hash>` 描述（C-46）；
- `.specify/glossary.md` 既有 proposed 词条原地更新为 [[STR-007]] 与别名，无第二冲突词条（C-45）；
- 16 个既有接线源实测纯指针、零改动（C-47）；6 个本特性守卫模块原地重编（C-49）；3 个声明消费者守卫不变（C-50）。

## 不变量（I-01…I-13）

- **I-01** 规范文本 MUST 恰为 `file://` + `<filepath>` + `@` + `<hash>`；不以 `file://` 开头的输入（含旧 `<40hex>:<path>` 与其他 scheme）必为 `invalid-locator`（C-01）。
- **I-02** 切分 MUST 取余串最后一个 `@`；两侧均非空；filepath 可含字面 `@`；`#` 不是分隔符（C-02）。
- **I-03** 零转义：不存在百分号编码/解码/二次解码层；`%25`/`%23` 是字面三字符；filepath 往返原样（C-03、C-09）。
- **I-04** 路径安全拒绝集合 {前导 `/`、前导 `./`、`.`/`..` 段、空段、尾 `/`、`\`、NUL、控制字符} 全部映射 `unsafe-path`（C-04）。
- **I-05** hash token 拒绝集合与 selector 形态（`#`/`[` 在 hash 位置）全部映射 `invalid-locator`，selector 使用固定消息（C-05、C-06）。
- **I-06** `parse` 无仓库、无归一化，按 3 类词法分类；`parse` 成功不含 `result` 字段（C-07、C-21）。
- **I-07** `format` 只接受完整小写 40/64 hex + 合法 filepath，不访问仓库；`parse(format(x)) == x`；对规范文本 `format(parse(s))` 规范（C-08、C-09）。
- **I-08** `resolve`/`check` 把时间组件归一化为完整小写 commit 对象 ID；`blob` 为提交树常规文件 blob 对象 ID；解析不读工作区/索引作来源（C-12、C-13）。
- **I-09** 路径目标是常规文件 blob（`100644`/`100755`）；树/符号链接/gitlink 为 `not-a-file`，缺席为 `path-absent`；空/二进制/非 UTF-8 文件可解析（C-13）。
- **I-10** `workspace_observation` 四值条件封闭；只有可变 ref + 解析提交 = HEAD + 有工作树时计算三值，观察只读不改变解析结果（C-16）。
- **I-11** 结果类别恰 9 值；退出码 0/1/2 优先级 `2 > 1 > 0`；空输入集退出 2 无 `resolved`；非 `resolved` 不出现在退出 0（C-26、C-27）。
- **I-12** 声明事实 `statement` 恰 6 键、`canonical_form_tokens` 恰 2 键、结果 9 值；引擎启动经 `declaration_reader.py` 读取该事实并执行三层校验——层 A1（CLI 用法/选项矩阵，协议接口契约，fact 加载前）：`--action {parse,format,resolve,check}` 合法选项域与选项组合矩阵，允许且必须以硬编码合法选项域校验（`invalid choice for --action: <value>`；`_validate_matrix` 选项域元组属此层，不是第二份成员词表）；层 A2：顶层/statement 键集、类型/结构与协议标量常量（`scheme_prefix:"file://"`/`filepath_hash_separator:"@"`、`exit_codes` 0/1/2）校验允许且必须；层 B：四成员词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`）作为运行时发射/分类词汇，其成员仅来自读取结果并作为唯一发射词汇，无硬编码第二份运行时成员表、无集合/键集合相等断言（「无第二份硬编码值域副本」专指层 B）；缺失/损坏/结构键集失配退出 2（C-30、C-38）。
- **I-13** 引擎只读/离线/确定：零写盘、无字节码/缓存/锁/临时文件、无网络、不 fetch、不改 Git 状态；双跑逐字节一致；输出无时间戳/绝对路径；help/version 零副作用；未声明选项退出 2（C-31…C-34、C-33）。

## 校验规则（V-01…V-20）

- **V-01** 无 `file://` 前缀 / 旧 `<40hex>:<path>` / 其他 scheme → `invalid-locator`（`missing scheme prefix 'file://'`，exit 1）。（C-01、C-06）
- **V-02** 无 `@` / 空 filepath / 空 hash → `invalid-locator`（exit 1），分别取 `missing '@' separator` / `empty filepath component` / `empty hash component`。（C-02）
- **V-03** hash 位置出现 `#` 或 `[`（含尾部 `#line=3`、`[#<selector>]`）→ `invalid-locator`（`selector is not part of a file coordinate`，exit 1）；filepath 中字面 `#` 合法。（C-05、C-06）
- **V-04** hash token 为区间/相对表达式/reflog（`{`/`}` 禁用，文本 `file://src/app.py@HEAD@{1}` 切分后 hash `{1}` 与结构化 `HEAD@{1}` 对称拒绝）/通配（`?`/`*`）/`]`/反斜杠 `\`/前导 `-`/斜杠边界/`.lock`/`:`/空白/控制字符 → `invalid-locator`（`unsupported temporal expression`，exit 1）；`#`/`[` 归 V-03 selector 消息（C-05）。
- **V-05** filepath 路径安全违例 → `unsafe-path`（exit 1），消息按违规类型取固定模板。（C-04）
- **V-06** `format` 的 hash 不是完整小写 40/64 位 hex（缩写/可变 ref/大写混合 hex/含 `#`/`[`）→ `invalid-locator`（exit 1）；filepath 非法 → `unsafe-path`（exit 1）。（C-08）
- **V-07** 结构化输入非 JSON、非对象、缺键、未知键（含 `anchor`/`selector`/`content_identity`/`locator`/`prefix`）、类型错误 → stderr 退出 2，无结果标签。（C-10、C-20）
- **V-08** 结构化 `{filepath:"", hash:"..."}` 或 `{"filepath":"...", "hash":""}` → `invalid-locator`（exit 1）；结构化 `filepath` 路径安全违例 → `unsafe-path`（exit 1）。（C-10）
- **V-09** `parse` 成功 → exit 0，JSON 键序 `{schema_version,action,locator,filepath,hash,input_category}`；失败 → `{schema_version,action,locator,result,message}`。（C-21）
- **V-10** `format` 成功 → exit 0，`{schema_version,action,locator}`；规范文本 `file://<filepath>@<hash>`；失败 → `{schema_version,action,result,message}`。（C-22）
- **V-11** `resolve` 成功 → `resolved`（exit 0），字段按 E-04 固定键序；定位符失败 exit 1（E-04 定位符失败形状）；环境失败（`not-a-git-repo`/`unreadable`）结果信封 exit 2（E-04 环境失败形状）。（C-23、C-27）
- **V-12** 完整 commit ID 长度不符仓库对象格式 / 缩写歧义 / ref 不存在 / 非 commit / annotated tag 剥离后非 commit → `revision-unresolvable`（exit 1）。（C-15）
- **V-13** 提交树中路径不存在 → `path-absent`（exit 1）；树/符号链接/gitlink → `not-a-file`（exit 1）。（C-13）
- **V-14** 浅克隆缺失 commit/tree/blob → `object-missing`（exit 1），不 fetch。（C-15）
- **V-15** 非 Git / 不存在 / 非根子目录 → `not-a-git-repo`（结果信封 exit 2）；仓库/索引/对象不可读 → `unreadable`（结果信封 exit 2）。（C-14、C-35）
- **V-16** `check` 混合结果 → 按输入序带 0-based `index` 与原始 `locator`；重复项独立不去重；`summary.total = len(results)`、`resolved + failed = total`；任一失败 exit 1，全部成功 exit 0。（C-24、C-29）
- **V-17** 空 `check` 输入集 → exit 2，stdout 为空且无 `resolved`；环境/用法错误先于逐条判定且无部分 `resolved`。（C-27、C-28）
- **V-18** 事实缺失/损坏/结构键集或协议标量常量失配（含 `statement` 键集滞留 `anchor_kinds`、`canonical_form_tokens`/`exit_codes` 标量值不符）→ exit 2，无结果输出；层 B 四成员运行时词表的超集未实现/已移除成员不靠代码内第二份硬编码成员表检测（T-005 代价：额外成员不被发射、不退出 2，逃逸由 revision_trigger 监测；子集缺失所需发射标签时由结构/键集校验与引擎控制流 fail-closed 退出 2）。（C-30）
- **V-19** `-h`/`--help`/`--version` → exit 0 且零副作用；未声明选项（含裸 `--` 后）→ exit 2。（C-18、C-33）
- **V-20** 仓库上下文只取显式 `--repo`（工作树根或 bare 根）；嵌套 worktree 用自身 gitdir/HEAD/对象库；工作区观察按 E-05 条件取值；解析不读工作树/索引内容作来源。（C-14、C-16、C-35）
