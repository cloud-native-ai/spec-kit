# Contract: 只读确定性引擎接口（engine-interface）

**Feature**: 135-path-time-positioning → Feature 135 Path-Time Positioning（文件路径的时空定位）
**FR 覆盖**: FR-005, FR-007, FR-008, FR-009, FR-011, FR-012, FR-018, FR-019
**载体**: `scripts/python/path-time-positioning.py`（[[STR-003]]，框架源；镜像 `.specify/scripts/python/path-time-positioning.py` 经 `scripts/python/sync-mirrors.py` strict 对生成）；`shared/declarations/facts/path-time-positioning.yaml`（[[STR-002]]，经 `scripts/python/declaration_reader.py` 读取）；接口 helper `scripts/python/script_interface_cli.py`（只消费）。实体见 `data-model.md` E-01…E-08 / E-12。

本契约固定 Q-01：CLI 旗标集合、文本/JSON 输出 schema 与错误消息文案、声明事实键名/schema 的精确形态。语义与封闭值域仍由 [[STR-001]] / [[STR-002]] 拥有，本契约不另立第二值域。

## 条款

- **C-34** (single engine entry and closed actions): 确定性引擎 MUST 恰为单文件 `scripts/python/path-time-positioning.py`（[[STR-003]]），仅依赖 CPython 标准库（可只读复用 `script_interface_cli.py` 与 `declaration_reader.py`）；动作封闭为 `--action {parse,format,resolve,check}`，无第五动作、无子命令、无第二引擎或包装命令/技能；镜像由 `sync-mirrors.py` 生成且不得手改。(FR-007, FR-018; SC-003)

- **C-35** (CLI flags and per-action option matrix): 选项集合封闭为 `--action`、`--locator TEXT`（可重复）、`--structured JSON`、`--repo PATH`、`--format {text,json}`（缺省 `text`）、`-h`/`--help`、`--version`；按动作校验矩阵：`parse` 恰 1 个 `--locator`、禁止 `--structured`/`--repo`；`format` 恰 1 个 `--structured`、禁止 `--locator`/`--repo`；`resolve` 必填 `--repo` 且 `--locator` 与 `--structured` 恰选其一（各 1 次）；`check` 必填 `--repo` 且 ≥1 个 `--locator`、禁止 `--structured`。`-h`/`--help` 与 `--version` MUST 在任何读取前零副作用应答（经 `script_interface_cli` 提供四标签 help 与单行 `--version`）；任何未声明选项（含裸 `--` 之后的未声明 token）与非法参数组合 MUST 在读取任何输入/事实前以 stderr 诊断退出 2。(FR-007; SC-003)

- **C-36** (text and JSON output schema): `--format json` MUST 输出单个 JSON 对象（`ensure_ascii=False`，固定键插入顺序，无时间戳/绝对路径）：`parse` 成功 `{schema_version:1, action:"parse", locator, temporal_input, input_category, path, anchor}`（`anchor` 为 `null` 或 `{kind, value}`），失败附加 `result` 与 `message`；`format` 成功 `{schema_version:1, action:"format", locator}`（规范文本），失败 `{schema_version, action, result, message}`；`resolve` 成功 `{schema_version:1, action:"resolve", result:"resolved", input_form:"text"|"structured", locator?(text 输入时), temporal_input, input_category, commit, path, blob, anchor, workspace_observation}`（`anchor` 为 `null` 或 `{kind, value, line}`），定位符失败 `{schema_version, action, result, input_form, locator?(text), message}`，环境失败 `{schema_version, action, result, message}`；`check` 正常 `{schema_version:1, action:"check", results:[...], summary:{total, resolved, failed}}`，逐项成功键序 `{index, locator, result:"resolved", temporal_input, input_category, commit, path, blob, anchor, workspace_observation}`、失败 `{index, locator, result, message}`，环境失败 `{schema_version, action, result, message}`（无 `results`）；`--format text` MUST 输出固定顺序单行/逐项行（`parse: …`、`format: <canonical>`、`resolve: resolved …` / `<action>: <result>: <message>`、`check[<index>]: …` + `check summary: total=<n> resolved=<n> failed=<n>`），文本与 JSON 的 finding 集一致。除 `not-a-git-repo`/`unreadable` 以结果信封在 stdout 呈现并退出 2 外，其他退出 2 错误 MUST 只打印 stderr 诊断、stdout 为空且不得输出任何 `resolved`。(FR-007, FR-008; SC-003)

- **C-37** (error message templates): 失败结果的 `message` MUST 取下列固定英文模板之一（不拼接绝对路径/时间戳/随机值）：`invalid-locator` — `missing temporal/path separator ':'`、`empty temporal component`、`empty path component`、`malformed escape sequence`、`multiple anchors`、`missing '=' in anchor`、`unknown anchor kind`、`empty anchor value`、`unsupported temporal expression`、`non-canonical temporal component`、`invalid canonical anchor`；`unsafe-path` — `absolute path`、`leading './'`、`'.' segment`、`'..' segment`、`empty path segment`、`trailing slash`、`backslash in path`、`NUL character in path`、`control character in path`；`revision-unresolvable` — `commit id length does not match repository object format`、`ambiguous abbreviated commit`、`revision does not resolve to a commit`、`annotated tag does not peel to a commit`；`path-absent` — `path absent from commit tree`；`not-a-file` — `path is not a regular file blob`；`anchor-unresolvable` — `anchor value does not match kind`、`line number out of range`、`anchor does not match exactly once`、`blob is not decodable text`；`content-mismatch` — `content identity does not match resolved blob`；`object-missing` — `required git object missing`；`not-a-git-repo` — `repository path is not a git repository`；`unreadable` — `repository or object is unreadable`。退出 2 诊断统一前缀 `path-time-positioning: `，文案模板含 `unrecognized option: <token>`、`missing required option: <name>`、`check requires at least one --locator`、`malformed structured input: <field>`、`invalid content identity format`、`declaration fact 'path-time-positioning' is unusable: <detail>`。守卫按模板前缀/类别断言，不依赖自由文风。(FR-008, FR-009; SC-003)

- **C-38** (closed result-label emission): `result` 字段 MUST 只取 fact `result_categories` 的 11 个成员；`parse`/`format` 成功时不输出 `result` 字段（封闭类别集只覆盖定位/校验结果与失败标签），其失败只允许 `invalid-locator`/`unsafe-path`；任何非 `resolved` 结果不得出现于退出 0；任何退出 2 输入/用法错误不输出结果类别标签；守卫逐类断言发出标签属于闭集且无未声明标签。(FR-008; SC-003)

- **C-39** (exit-code semantics): 退出码 MUST 为 `0`（请求的全部操作成功：`parse`/`format` 合法、`resolve` 得 `resolved`、`check` 全部 `resolved`）、`1`（至少一项定位符级失败：`invalid-locator`/`unsafe-path`/`revision-unresolvable`/`path-absent`/`not-a-file`/`anchor-unresolvable`/`content-mismatch`/`object-missing`；`format` 对非规范时间/非法锚点的拒绝落 `invalid-locator`、对非法路径的拒绝落 `unsafe-path`）、`2`（用法/输入/环境错误：未声明选项、缺失或非法参数、畸形结构化输入、格式非法内容标识、空 `check` 输入集、`not-a-git-repo`、`unreadable`、声明事实缺失/损坏/失配）；冲突优先级 MUST 为 `2 > 1 > 0`；空输入集合 MUST 退出 2 且不得报告任何「已定位/成功」结果或输出 `resolved`。(FR-009; SC-003)

- **C-40** (batch ordering, duplicates and deterministic output): `check` 结果 MUST 按输入顺序稳定输出并携带 0-based `index`；重复定位符各自给出独立结果、不去重、不改变判定；`summary` 计数与逐项结果一致（`total = results 长度`、`resolved + failed = total`）；任何按内容排序的清单（如有）MUST 按 UTF-8 字节序稳定排序；同一仓库状态与同一输入的两次运行 MUST 在 `--format text` 与 `--format json` 下都逐字节一致（键序固定、无环境依赖）。(FR-009; SC-003)

- **C-41** (declaration fact startup validation and no second tuple): 引擎 MUST 在每次动作执行前（`-h`/`--help`/`--version` 除外）经 `scripts/python/declaration_reader.py` 从引擎所属仓库解析并加载事实 `path-time-positioning`（`find_repo(<引擎路径>)` 返回 `.specify` 时取 parent；绝不从目标 `--repo` 加载）；加载失败、必填键缺失、类型/结构不合或任一封闭成员集与引擎发射条件表不相等 MUST 以退出 2 失败关闭且不输出结果；引擎 MUST NOT 持有第二份对外值域副本——条件表只是发射词汇表，启动时与事实做集合相等断言，失配即退出 2，绝不静默默认或返回成功；守卫从事实读取期望集合复算，并把事实改坏反例断言为退出 2。(FR-007, FR-019; SC-003, SC-007)

- **C-42** (read-only, zero-write, offline): 引擎 MUST 只读：在 sibling import 之前设置 `sys.dont_write_bytecode = True`；零写盘（不写文件、缓存、索引、锁或临时文件，不留 `__pycache__`）；零网络、不 fetch；不写/不改 Git 状态（工作树、索引、refs、对象库）；只经只读 Git 对象查询解析，子进程 MUST 用 argv 数组（不启用 shell）；不得调用任何会刷新索引或触发 lazy fetch 的 Git 行为；运行前后仓库树（含工作树、索引、refs、对象库）哈希一致；守卫以只读探针与 socket 阻断/环境探针断言。(FR-007; SC-003)

- **C-43** (determinism and environment independence): 输出 MUST 只由显式输入、引擎所属仓库的事实与目标仓库 Git 对象状态决定；MUST NOT 依赖 mtime、当前时间、随机数、时区、区域设置、环境变量顺序、当前工作目录或文件系统遍历顺序；路径与对象标识以规范小写形式输出，消息不含绝对路径/时间戳；同一状态双跑输出逐字节一致（文本与 JSON）。(FR-007, FR-009; SC-003)

- **C-44** (script interface contract): 引擎 MUST 满足 `shared/definitions/script-interface-definitions.md`：`-h`/`--help` 输出含 `usage` / `options` / `effects` / `codes` 四标签且零副作用；`--version` 输出单行身份（经既有 `script_interface_cli.py` 运行时读框架版本）；未声明选项（含裸 `--` 之后）在任何读取前非零退出（退出 2）；引擎 MUST 在 `scripts/python/script-interface-check.py` 下零新增违规（只读脚本分类如实，不新增例外文件）。(FR-007; SC-003)

- **C-45** (structured input validation and error partition): `--structured` MUST 解析单一 JSON 对象；`format` 只接受键集 `{temporal, path, anchor?}`，`resolve` 只接受 `{temporal, path, anchor?, content_identity?}`；畸形结构化输入封闭为 schema 级错误——非 JSON、非 JSON 对象、未知键、类型错误、缺必填字段（`resolve` 结构化输入携带 `content_identity` 而缺 `temporal`/`path` 的具名例外见下）、`format` 携带 `content_identity` 均 MUST 判畸形结构化输入（stderr 诊断，exit 2）；`resolve` 结构化输入携带 `content_identity` 但缺时间或路径时 MUST 按 `invalid-locator`（exit 1）拒绝（只给内容标识不构成定位）；字段存在但为空字符串按语法失败分类（空时间/空路径 → `invalid-locator`，路径安全违例 → `unsafe-path`）；`content_identity` 必须是完整小写十六进制且长度与仓库对象格式一致（字符/形状非法属结构化输入错误 exit 2；长度与对象格式的核对在仓库上下文探测取得对象格式之后执行，仍为 exit 2；仅内容标识的 `invalid-locator` 按退出码优先级 `2>1>0` 在仓库环境错误之后判定）；解析顺序 MUST 为：usage/选项矩阵 → 事实加载 → 结构化输入形状校验（畸形 exit 2；仅内容标识的定位失败延后按优先级判定）→ 仓库上下文校验（`not-a-git-repo`/`unreadable` exit 2 优先）→ 对象格式探测后校验 `content_identity` 字符与长度（非法 exit 2）→ 逐条定位符判定（含仅内容标识 → `invalid-locator`，exit 1）。(FR-005, FR-007, FR-008; SC-003)

- **C-46** (repository discovery and environment results): `resolve`/`check` 的仓库发现 MUST 只基于显式 `--repo` 且从该路径只读执行；缺失 `--repo` 为用法错误（stderr，exit 2）；`--repo` 不存在/非目录/非 Git 仓库/顶级目录不可解析 MUST 判 `not-a-git-repo`（结果信封，exit 2）；仓库、索引或对象存储不可读 MUST 判 `unreadable`（结果信封，exit 2）；环境错误 MUST 在逐条定位符判定之前发生并在结果信封中呈现，MUST NOT 输出部分逐项 `resolved`；嵌套 worktree 解析为其自身 gitdir/HEAD/对象库；bare 仓库可作上下文且工作区观察恒 `not-applicable`；引擎 MUST NOT 从自身路径或 `.specify/` 祖先搜索自定位。(FR-011, FR-012; SC-003, SC-004)

- **C-47** (fail-closed error handling): 任何退出 2 条件 MUST 以稳定退出码 2 结束且不输出猜测的成功信封；不得携带未处理 traceback 或以 0/1 掩盖环境错误；失败结果不得被静默降级、改写为 `resolved` 或回退工作树/HEAD/空值；stderr 诊断行数有界且在相同输入下确定；退出 0 只在请求的全部操作成功时出现。(FR-008, FR-009; SC-003)

- **C-48** (no state, no machinery, explicit invocation only): 引擎 MUST NOT 维护任何持久状态、数据库、缓存、索引、锁、日志或记录；MUST NOT 被调度器/后台进程/自动触发调用；MUST NOT 修改或生成既有记录（evidence/journal/state spine/feature registry 等）；不新增 `/speckit.*` 命令、技能、守护进程或强制工作流门；只作为显式调用的只读解析/校验工具。(FR-007, FR-018; SC-003, SC-007)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-34 | FR-007, FR-018 | SC-003 | 单入口/四动作/无第二引擎断言 |
| C-35 | FR-007 | SC-003 | CLI 旗标/动作矩阵/help/version/未声明选项探针 |
| C-36 | FR-007, FR-008 | SC-003 | JSON/text 键序与字段 schema 断言 |
| C-37 | FR-008, FR-009 | SC-003 | 错误消息模板前缀与类别断言 |
| C-38 | FR-008 | SC-003 | 结果标签闭集与 parse/format 成功不输出 result 断言 |
| C-39 | FR-009 | SC-003 | 退出码 0/1/2 与空输入退出 2 断言 |
| C-40 | FR-009 | SC-003 | 批量顺序/索引/重复项/稳定排序/双跑一致断言 |
| C-41 | FR-007, FR-019 | SC-003, SC-007 | 事实启动加载/失配退出 2/无第二闭集断言 |
| C-42 | FR-007 | SC-003 | 只读探针（零写盘/无缓存/无网络/无 Git 状态变更） |
| C-43 | FR-007, FR-009 | SC-003 | 双跑逐字节一致与环境无关断言 |
| C-44 | FR-007 | SC-003 | Script Interface Contract 四标签/单行 version/零新增违规 |
| C-45 | FR-005, FR-007, FR-008 | SC-003 | 结构化输入形状/例外/顺序反例夹具 |
| C-46 | FR-011, FR-012 | SC-003, SC-004 | 仓库发现/环境结果/嵌套 worktree/bare 夹具 |
| C-47 | FR-008, FR-009 | SC-003 | fail-closed/无 traceback/不伪造成功断言 |
| C-48 | FR-007, FR-018 | SC-003, SC-007 | 无状态/无新机制/显式调用断言 |
