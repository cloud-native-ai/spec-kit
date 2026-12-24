# Contract: 只读确定性引擎接口（engine-interface）

**Feature**: 137-file-spacetime-coordinate → Feature 137 File Space-Time Coordinate（文件时空坐标）
**FR 覆盖**: FR-005, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014
**SC 覆盖**: SC-002, SC-003, SC-004, SC-005
**载体**: `scripts/python/path-time-positioning.py`（[[STR-003]]，框架源；镜像 `.specify/scripts/python/path-time-positioning.py` 经 `scripts/python/sync-mirrors.py` strict 对生成）；`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]，经 `scripts/python/declaration_reader.py` 读取）；接口 helper `scripts/python/script_interface_cli.py`（只消费）。实体验证规则见 `data-model.md` E-04…E-07 / V-07…V-20。

本契约固定 Q-01 的引擎面：CLI 旗标集合、结构化输入字段、文本/JSON 输出 schema、错误消息文案、退出码与执行顺序、时间/仓库/工作区语义、只读确定性与三层启动校验。语义与封闭值域仍由 [[STR-001]] / [[STR-002]] 拥有，本契约不另立第二值域。

## 条款

- **C-17** (single engine entry and closed actions): 确定性引擎 MUST 恰为单文件 `scripts/python/path-time-positioning.py`（[[STR-003]]），仅依赖 CPython 标准库（可只读复用 `script_interface_cli.py` 与 `declaration_reader.py`）；动作封闭为 `--action {parse,format,resolve,check}`，MUST NOT 有第五动作、子命令、第二引擎或包装命令/技能；框架源与镜像由 `sync-mirrors.py` 生成且不得手改。(FR-009, FR-014; SC-004, SC-005)

- **C-18** (CLI flag set and per-action option matrix): 选项集合封闭为 `--action`、`--locator TEXT`（可重复）、`--structured JSON`、`--repo PATH`、`--format {text,json}`（缺省 `text`）、`-h`/`--help`、`--version`；MUST NOT 存在任何 anchor/selector/content_identity 相关旗标。按动作校验矩阵：`parse` 恰 1 个 `--locator`、禁止 `--structured`/`--repo`；`format` 恰 1 个 `--structured`、禁止 `--locator`/`--repo`；`resolve` 必填 `--repo` 且 `--locator` 与 `--structured` 恰选其一（各 1 次）；`check` 必填 `--repo` 且 ≥1 个 `--locator`、禁止 `--structured`。`-h`/`--help` 与 `--version` MUST 在任何读取前零副作用应答（经 `script_interface_cli.py` 提供四标签 help 与单行 `--version`）；任何未声明选项（含裸 `--` 之后）与非法参数组合 MUST 在读取任何输入/事实前以 stderr 诊断退出 2。CLI 用法/选项矩阵属协议接口契约层（层 A1，fact 加载前按 C-19/C-28/C-30 校验）：`--action {parse,format,resolve,check}` 的合法选项域为协议接口固定常量（与协议标量常量同性质），引擎 MAY 且 MUST 以硬编码合法选项域校验并输出 `invalid choice for --action: <value>`；该选项域元组不属 C-30 层 B 的「第二份成员词表」。`parse` 仅文本输入面（禁 `--structured`）；`format` 仅结构化输入面（禁 `--locator`/`--repo`）；`resolve` 文本或结构化二选一；`check` 仅文本多 `--locator`（禁 `--structured`）。(FR-007, FR-009; SC-004)

- **C-19** (CLI usage diagnostic templates): 退出 2 诊断 MUST 取下列固定模板（统一前缀 `path-time-positioning: `，不拼绝对路径/时间戳/随机值）：`unrecognized option: <token>`、`option <name> requires a value`、`missing required option: --action`、`missing required option: --locator`、`missing required option: --structured`、`missing required option: --repo`、`option --action may be given once`、`option --format may be given once`、`option --repo may be given once`、`invalid choice for --action: <value>`、`invalid choice for --format: <value>`、`option --structured is not allowed for action parse`、`option --structured is not allowed for action check`、`option --repo is not allowed for action parse`、`option --repo is not allowed for action format`、`option --locator is not allowed for action format`、`option --locator may be given once for action parse`、`option --locator may be given once for action resolve`、`option --structured may be given once for action format`、`option --structured may be given once for action resolve`、`action resolve accepts either --locator or --structured, not both`、`check requires at least one --locator`、`malformed structured input: <detail>`、`declaration fact 'path-time-positioning' is unusable: <detail>`。`<detail>` 封闭为 `invalid JSON`、`not a JSON object`、`missing key '<name>'`、`unknown key '<name>'`、`filepath must be a string`、`hash must be a string` 或事实校验器固定细节文本。守卫按模板前缀/类别断言，不依赖自由文风。(FR-009, FR-010, FR-013; SC-004)

- **C-20** (structured input validation and error partition): `--structured` MUST 解析单一 JSON 对象；`format` 与 `resolve` 仅接受键集恰为 `{filepath, hash}` 的两字符串键对象；非 JSON、非 JSON 对象、缺键、未知键（含已移除的 `anchor`/`selector`/`content_identity` 以及 `locator`/`prefix`）、类型错误 MUST 判畸形结构化输入（退出 2，stderr）；字段为空或非法值按定位符级类别判定（空 filepath/空 hash → `invalid-locator`；路径安全 → `unsafe-path`；hash 按动作面校验：`format` → C-08 完整小写 40/64 位 hex，拒缩写/可变 ref/大写混合 hex；`resolve` → E-03/C-05 词法，三类时间输入 `full-commit`/`abbreviated-commit`/`mutable-ref` 均合法，含大写/混合 hex 属 `mutable-ref`（C-07/C-12/FR-011）；非法 token → `invalid-locator`）。校验顺序 MUST 为：usage/选项矩阵 → 事实加载 → 结构化输入形状校验（畸形退出 2）→ 仓库上下文校验（环境结果退出 2）→ 逐条定位符判定；MUST NOT 保留仅内容标识的例外分支。(FR-005, FR-007, FR-009; SC-003, SC-004)

- **C-21** (parse output schema): `--format json` MUST 输出单个 JSON 对象（`ensure_ascii=False`，固定键插入顺序，无时间戳/绝对路径）：成功 `{schema_version:1, action:"parse", locator, filepath, hash, input_category}`；失败 `{schema_version:1, action:"parse", locator, result, message}`。`--format text` MUST 输出：成功 `parse: filepath=<filepath> hash=<hash> input_category=<input_category>`；失败 `parse: <result>: <message>`。成功不输出 `result` 字段；文本与 JSON 的 finding 集一致。(FR-009; SC-004)

- **C-22** (format output schema): `--format json` 成功 MUST 为 `{schema_version:1, action:"format", locator}`（规范文本）；失败 `{schema_version:1, action:"format", result, message}`。`--format text`：成功 `format: <locator>`；失败 `format: <result>: <message>`。成功不输出 `result` 字段；`format` 不访问仓库（仍按 C-30 加载并断言声明事实）。(FR-007, FR-009; SC-004)

- **C-23** (resolve output schema): `--format json` 成功 MUST 按固定键序输出 `{schema_version:1, action:"resolve", result:"resolved", input_form:"text"|"structured", locator?(仅 text 输入), filepath, hash, commit, blob, workspace_observation, input_category}`；定位符失败 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`；环境失败 `{schema_version, action:"resolve", result, message}`。`--format text`：成功 `resolve: resolved commit=<commit> input_category=<cat> filepath=<filepath> hash=<hash> blob=<blob> workspace_observation=<obs>`；失败 `resolve: <result>: <message>`。结果 MUST NOT 含 `anchor`/`content_identity` 字段；`blob` 为提交树常规文件 blob 对象 ID。(FR-009, FR-011, FR-012; SC-003, SC-004)

- **C-24** (check output schema): `--format json` 正常 MUST 输出 `{schema_version:1, action:"check", results:[...], summary:{total, resolved, failed}}`；逐项成功按固定键序 `{index, locator, result:"resolved", input_category, filepath, hash, commit, blob, workspace_observation}`；逐项失败 `{index, locator, result, message}`；环境失败 `{schema_version, action:"check", result, message}`（无 `results`）。`--format text` MUST 逐项输出 `check[<index>]: resolved commit=<commit> input_category=<cat> filepath=<filepath> hash=<hash> blob=<blob> workspace_observation=<obs>` 或 `check[<index>]: <result>: <message>`，末行 `check summary: total=<n> resolved=<n> failed=<n>`；环境失败在 text 模式输出单行 `check: <result>: <message>`（无逐项行与 summary 行）；文本与 JSON finding 集一致。(FR-009, FR-010; SC-004)

- **C-25** (locator error message templates): 失败结果的 `message` MUST 取下列固定英文模板之一（不拼接绝对路径/时间戳/随机值）：`invalid-locator` — `missing scheme prefix 'file://'`（文本定位符动作 `parse`/`resolve`/`check`；`format` 无文本输入面，前缀级拒绝不可达）、`missing '@' separator`、`empty filepath component`、`empty hash component`、`selector is not part of a file coordinate`、`unsupported temporal expression`、`non-canonical temporal component`；`unsafe-path` — `absolute path`、`leading './'`、`'.' segment`、`'..' segment`、`empty path segment`、`trailing slash`、`backslash in path`、`NUL character in path`、`control character in path`；`revision-unresolvable` — `commit id length does not match repository object format`、`ambiguous abbreviated commit`、`revision does not resolve to a commit`、`annotated tag does not peel to a commit`；`path-absent` — `path absent from commit tree`；`not-a-file` — `path is not a regular file blob`；`object-missing` — `required git object missing`；`not-a-git-repo` — `repository path is not a git repository`；`unreadable` — `repository or object is unreadable`。MUST NOT 出现 anchor/content-identity 相关消息模板（如旧 `anchor-unresolvable` 系列或 `content identity does not match resolved blob`）。(FR-008, FR-009, FR-010; SC-004)

- **C-26** (closed result-label emission): `result` 字段 MUST 只取 fact `result_categories` 的 9 个成员（`resolved`、`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`、`not-a-git-repo`、`unreadable`）；`parse`/`format` 成功时不输出 `result` 字段，其失败只允许 `invalid-locator`/`unsafe-path`；任何非 `resolved` 结果不得出现于退出 0；任何退出 2 输入/用法错误不输出结果类别标签；守卫逐类断言发出标签属于闭集且无未声明标签（不含 `anchor-unresolvable` 与 `content-mismatch`）。(FR-010; SC-002, SC-004)

- **C-27** (exit-code semantics and priority): 退出码 MUST 固定为 `0`（请求的全部操作成功：`parse`/`format` 合法、`resolve` 得 `resolved`、`check` 全部 `resolved`）、`1`（至少一项定位符级失败：`invalid-locator`/`unsafe-path`/`revision-unresolvable`/`path-absent`/`not-a-file`/`object-missing`，含 `format` 对非规范时间/非法路径/selector 形态的定位符级拒绝）、`2`（用法/输入/环境错误：未声明选项、缺失或非法参数、畸形结构化输入、空输入集合、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）。多值冲突优先级 MUST 为 `2 > 1 > 0`；空输入集合 MUST 退出 2 且不输出任何 `resolved`；`not-a-git-repo`/`unreadable` 以结果信封在 stdout 呈现并退出 2，其他退出 2 错误 MUST 只打印 stderr 诊断、stdout 为空且不得输出任何 `resolved`。(FR-009, FR-010; SC-004)

- **C-28** (fixed evaluation order and no partial success): 执行顺序 MUST 固定为：usage/选项矩阵（层 A1 协议接口契约：fact 加载前校验 `--action {parse,format,resolve,check}` 合法选项域与选项组合矩阵；允许硬编码合法选项域）→ 声明事实加载（层 A2 schema/键集/类型与协议标量常量校验；层 B 四成员词表仅来自该次读取结果）→ 结构化输入形状校验（畸形退出 2）→ 仓库上下文校验（环境错误以结果信封退出 2）→ 逐条定位符判定。单条判定 MUST 按固定顺序并在首个失败停止：语法与路径安全（`invalid-locator`/`unsafe-path`）→ 仓库上下文与时间解析（`revision-unresolvable`/`object-missing`）→ 路径在提交树中的存在与对象类型（`path-absent`/`not-a-file`，仅常规文件 blob 可继续）。环境/用法错误 MUST 先于逐条判定且 MUST NOT 输出部分逐项 `resolved`。(FR-010, FR-011; SC-004)

- **C-29** (batch ordering, duplicates and deterministic output): 批量 `check` MUST 按输入顺序稳定输出并携带 0-based `index` 与原始 `locator`；重复定位符各自给出独立结果、不去重、不改变判定；`summary` 计数 MUST 一致（`total = results 长度`、`resolved + failed = total`）；任何按内容排序的清单（如有）MUST 按 UTF-8 字节序稳定排序；同一仓库状态与同一输入的两次运行 MUST 在 `--format text` 与 `--format json` 下都逐字节一致（键序固定、无环境依赖）。(FR-010; SC-004)

- **C-30** (declaration fact three-layer startup validation and no second member table): 引擎 MUST 在每次动作执行前（`-h`/`--help`/`--version` 除外）经 `scripts/python/declaration_reader.py` 从引擎所属仓库解析并加载事实 `path-time-positioning`（绝不从目标 `--repo` 加载），并按三层执行声明事实启动校验(declaration-fact startup validation)：(A1) CLI 用法/选项矩阵层（协议接口契约；fact 加载前按 C-17/C-18/C-19/C-28 校验）——`--action {parse,format,resolve,check}` 合法选项域与选项组合矩阵；该合法选项域是协议接口固定常量（与层 A2 协议标量常量同性质），引擎 MAY 且 MUST 以硬编码合法选项域完成读取任何输入/事实前的 usage 校验（`invalid choice for --action: <value>`）；`_validate_matrix` 的选项域元组属此层，不是「第二份成员词表」；(A2) schema/键集/类型与协议标量常量校验（fact 加载后）——顶层键集 `{fact, kind, statement, consumers, former_carriers}`、`statement` 精确 6 键（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`/`canonical_form_tokens`/`exit_codes`）、各成员集的类型与结构（非空字符串列表/映射）、`canonical_form_tokens` 恰 2 键且值精确为 `scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`、`exit_codes` 恰 3 键且值精确为 `ok: 0`/`locator-failure: 1`/`input-error: 2`（这些协议标量常量已由 C-01/C-02/C-25/C-27 固定，校验它们允许且必须，不构成第二份闭集成员副本）；(B) 运行时发射/分类词表层——四个封闭成员词表 `actions`/`time_input_categories`/`result_categories`/`workspace_observations` 作为运行时输出/分类/动作派发词汇，其成员 MUST 仅来自该次读取结果并作为唯一发射词汇——引擎代码 MUST NOT 硬编码与事实并行的运行时发射/分类成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值，引擎的最小发射条件表 MUST 即该次读取所得的值域（单一真源）；「无第二份硬编码值域副本」专指本层 B，不限制层 A1 的 CLI 选项域元组或层 A2 的 schema/协议标量常量校验。加载失败、必填键缺失、类型/结构不合、上述 schema/键集或协议标量常量失配 MUST 以退出 2 失败关闭且不输出结果，MUST NOT 静默默认或返回成功；`statement` 键集残留 `anchor_kinds` MUST 退出 2（四成员词表被篡改加入未实现成员的检测代价见 T-005 expected_sacrifice，不靠代码内第二份成员表）。典型顺序读数：`--action bogus` 且 fact 损坏时，先按层 A1/C-28 报 usage 错误 `invalid choice for --action: bogus`（exit 2），而非 fact 加载错误。(FR-013; SC-004, SC-005)

- **C-31** (read-only, zero-write, offline): 引擎 MUST 只读：在 sibling import 之前设置 `sys.dont_write_bytecode = True`；零写盘（不写文件、缓存、索引、锁或临时文件，不留 `__pycache__`）；零网络、不 fetch；不写/不改 Git 状态（工作树、索引、refs、对象库）；只经只读 Git 对象查询解析，子进程 MUST 用 argv 数组（不启用 shell）；不得调用任何会刷新索引或触发 lazy fetch 的 Git 行为；运行前后仓库树（含工作树、索引、refs、对象库）哈希一致；守卫以只读探针与 socket 阻断/环境探针断言。(FR-011, FR-012; SC-004)

- **C-32** (determinism and environment independence): 输出 MUST 只由显式输入、引擎所属仓库的声明事实与目标仓库只读 Git 对象状态（含只读工作区观察）决定；MUST NOT 依赖 mtime、当前时间、随机数、时区、区域设置、环境变量顺序、当前工作目录或文件系统遍历顺序；对象标识（commit/blob 等 Git 对象 ID）以规范小写 hex 形式输出，filepath/locator/hash 按 C-03/C-09 原样保真输出（MUST NOT 做大小写折叠或 Unicode 归一化），消息不含绝对路径/时间戳；同一状态双跑输出逐字节一致（文本与 JSON）。(FR-012; SC-004)

- **C-33** (script interface contract): 引擎 MUST 满足 `shared/definitions/script-interface-definitions.md`：`-h`/`--help` 输出含 `usage` / `options` / `effects` / `codes` 四标签且零副作用；`--version` 输出单行机器可读身份（经既有 `script_interface_cli.py` 运行时读框架版本）；未声明选项（含裸 `--` 之后）在任何读取前非零退出（退出 2）；引擎 MUST 在 `scripts/python/script-interface-check.py` 下零新增违规（只读脚本分类如实，不新增例外文件）。(FR-012; SC-004)

- **C-34** (fail-closed error handling): 任何退出 2 条件 MUST 以稳定退出码 2 结束且不输出猜测的成功信封；不得携带未处理 traceback 或以 0/1 掩盖环境错误；失败结果不得被静默降级、改写为 `resolved` 或回退工作树/HEAD/空值；stderr 诊断行数有界且在相同输入下确定；退出 0 只在请求的全部操作成功时出现。(FR-010, FR-012; SC-004)

- **C-35** (repository discovery and environment results): `resolve`/`check` 的仓库发现 MUST 只基于显式 `--repo` 且从该路径只读执行；缺失 `--repo` 为用法错误（stderr，退出 2）；`--repo` 不存在/非目录/非 Git 仓库/工作树子目录（非根）MUST 判 `not-a-git-repo`（结果信封，退出 2）；仓库、索引或对象存储不可读 MUST 判 `unreadable`（结果信封，退出 2）；环境错误 MUST 在逐条定位符判定之前发生并在结果信封中呈现，MUST NOT 输出部分逐项 `resolved`；嵌套 worktree 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作上下文且 `workspace_observation` 恒 `not-applicable`；引擎 MUST NOT 从自身路径或 `.specify/` 祖先搜索自定位。(FR-011, FR-012; SC-004)

- **C-36** (no state, no machinery, explicit invocation only): 引擎 MUST NOT 维护任何持久状态、数据库、缓存、索引、锁、日志或记录；MUST NOT 被调度器/后台进程/自动触发调用；MUST NOT 修改或生成既有记录（evidence/journal/state spine/feature registry 等）；不新增 `/speckit.*` 命令、技能、守护进程或强制工作流门；只作为显式调用的只读解析/校验工具。(FR-009, FR-014; SC-005)

- **C-37** (no anchor/content_identity engine surface): 引擎 MUST NOT 持有锚点 action 参数、锚点解析、锚点错误分支或内容标识校验选项；任何 selector 形态文本输入 MUST 判 `invalid-locator`（退出 1）；结构化输入携带 `anchor`/`selector`/`content_identity` 键 MUST 判畸形结构化输入（退出 2）；owner/fact/engine 中 MUST NOT 残留 `anchor_kinds`、`anchor-unresolvable`、`content-mismatch` 或 `content_identity` 维度。(FR-005, FR-010, FR-013; SC-002)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-17 | FR-009, FR-014 | SC-004, SC-005 | 单入口/四动作/无第二引擎断言 |
| C-18 | FR-007, FR-009 | SC-004 | CLI 旗标/动作矩阵/help/version/未声明选项探针 |
| C-19 | FR-009, FR-010, FR-013 | SC-004 | 退出 2 诊断模板断言 |
| C-20 | FR-005, FR-007, FR-009 | SC-003, SC-004 | 结构化输入形状/分区/顺序断言 |
| C-21 | FR-009 | SC-004 | parse 键序与文本断言 |
| C-22 | FR-007, FR-009 | SC-004 | format 键序与文本断言 |
| C-23 | FR-009, FR-011, FR-012 | SC-003, SC-004 | resolve 键序与字段断言 |
| C-24 | FR-009, FR-010 | SC-004 | check 批量键序与摘要断言 |
| C-25 | FR-008, FR-009, FR-010 | SC-004 | 错误消息模板类别断言 |
| C-26 | FR-010 | SC-002, SC-004 | 结果标签 9 值闭集断言 |
| C-27 | FR-009, FR-010 | SC-004 | 退出码 0/1/2 与优先级断言 |
| C-28 | FR-010, FR-011 | SC-004 | 固定判定顺序/无部分成功断言 |
| C-29 | FR-010 | SC-004 | 批量顺序/索引/重复项/双跑一致断言 |
| C-30 | FR-013 | SC-004, SC-005 | 声明事实三层启动校验（层 A1 CLI 用法/选项矩阵合法选项域允许硬编码并于 fact 加载前校验；层 A2 schema/键集/类型 + 协议标量常量；层 B 四成员运行时词表来自读取、无硬编码第二份运行时成员表，「无第二份硬编码值域副本」专指层 B）/失配退出 2 |
| C-31 | FR-011, FR-012 | SC-004 | 只读探针（零写盘/无缓存/无网络/无 Git 状态变更） |
| C-32 | FR-012 | SC-004 | 双跑逐字节一致与环境无关断言 |
| C-33 | FR-012 | SC-004 | Script Interface Contract 四标签/单行 version/零新增违规 |
| C-34 | FR-010, FR-012 | SC-004 | fail-closed/无 traceback/不伪造成功断言 |
| C-35 | FR-011, FR-012 | SC-004 | 仓库发现/环境结果/嵌套 worktree/bare 夹具 |
| C-36 | FR-009, FR-014 | SC-005 | 无状态/无新机制/显式调用断言 |
| C-37 | FR-005, FR-010, FR-013 | SC-002 | 移除 anchor/content_identity 引擎面断言 |
