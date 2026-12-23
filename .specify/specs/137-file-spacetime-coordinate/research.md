# Research — 137-file-spacetime-coordinate（File Space-Time Coordinate / 文件时空坐标）

**Feature**: 137-file-spacetime-coordinate → Feature 137 File Space-Time Coordinate（文件时空坐标）
**Date**: 2026-12-23 · 基线分支 `137-file-spacetime-coordinate` · worktree 根为相对基准
**Input**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`（22 FR / 10 SC / 8 Shared Strings / 18 Assumptions；Clarifications Session 2026-12-23 10 条）
**Scope**: Phase 0 只读实测（M-01…M-16）与设计裁决（R-01…R-12）。本阶段为 plan（docs-only），未运行 pytest；E3 记 `not-run-docs-only`。

## 1. 现状测量（M-01…M-16；2026-12-23 只读实测）

- **M-01 worktree 与基线**：`git rev-parse HEAD` = `19caeb5a696a9d506f0bae4e49ab3919e48d339f`；feature base（requirements § SC-009 参照物）= `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`；`git status --short` 起始仅 `?? .specify/specs/137-file-spacetime-coordinate/plan.md`（本阶段 setup 复制的模板）；`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 原样只读。
- **M-02 镜像基线**：`python3 scripts/python/sync-mirrors.py --check` → rc 0：templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 146 / shared 152 files byte-identical，6 条 projection ok。`python3 scripts/python/regen-command-copies.py --check` → rc 0（`OK: all per-tool command copies match the source templates.`）。
- **M-03 唯一交付面现状**：
  - owner `shared/definitions/path-time-positioning-definitions.md`（框架源）与 `.specify/shared/definitions/path-time-positioning-definitions.md`（镜像）各 209 行 / 46,813 字节（requirements `measurements-2026-12-23.txt` 实测）；
  - fact `shared/declarations/facts/path-time-positioning.yaml` 与镜像各 56 行 / 1,505 字节；当前 `statement` 7 键（含 `anchor_kinds`）、`result_categories` 11 值、`canonical_form_tokens` 6 键（含 `anchor_lead`/`escape_*`）；
  - engine `scripts/python/path-time-positioning.py` 与 `.specify/scripts/python/path-time-positioning.py` 各 1,421 行 / 52,494 字节；当前 `--locator` help 为 `<commit-id>:<path>[#<anchor>]`，结构化字段为 `{temporal, path, anchor?, content_identity?}`；
  - `shared/declarations/contract.yaml` 122 行，第 122 行 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`（唯一登记行；requirements 实测）。
- **M-04 现状引擎接口（复用锚点）**：`_scan_argv` / `_validate_matrix` 封闭选项集 `--action`/`--locator`/`--structured`/`--repo`/`--format` 与 `-h/--help`/`--version`；per-action 矩阵与 135 C-35 对齐；`_require_fact` 经 `declaration_reader.load_fact` 从引擎所属仓库加载 fact 并与 `STATEMENT_KEYS`/`STATEMENT_LISTS`/`CANONICAL_FORM_TOKENS`/`EXIT_CODES_FACT` 做集合与键集合相等断言；`_fail` 统一 stderr 前缀 `path-time-positioning: `；`_emit_environment_result` 以结果信封 `{schema_version, action, result, message}` 输出 `not-a-git-repo`/`unreadable` 并返回 2。137 沿用同一骨架，替换闭集、语法、字段名与消息模板。
- **M-05 声明层与登记消费者**：`scripts/python/declaration_reader.py` 496 行；`tests/contract/test_declaration_facts.py:89` `POST_135_FACT_KEYS = {"path-time-positioning"}` 仅登记键集合，不读 statement 成员；`tests/contract/test_structure_review_declarations.py:274-301` 钉 `contract.yaml` 末行与 `allowed_post_baseline` 键集合，不读 statement 成员；`tests/contract/test_skill_delegation_surfaces_contract.py:386-389` 钉 `len(lines) == 122` 与末行，不读 statement 成员。三者因 fact 键不变、`contract.yaml` 行数不变而**无需重钉**（见 Fact Impact Sweep F-5 的 coincidental 读数）。
- **M-06 16 个既有接线源实测**：对 3 shared workflow（`shared/workflow/evidence-step.md`、`feature-integration.md`、`acceptance-hardening.md`）、3 command templates（`templates/commands/implement.md`、`review.md`、`seal.md`）、10 skills（9 internal：`review-feature-quality`、`review-sdd-process`、`code-review`、`implement-feature`、`seal-artifact`、`collect-evidence`、`manage-features`、`manage-history`、`memory-record`；1 external：`sdd-loop-driver`）执行：
  `grep -rn 'path-time-positioning\|path_time_positioning\|Path-Time Positioning\|anchor_kinds\|#line=\|#heading=\|#symbol=\|<commit-id>\|<commit>:' shared/workflow templates/commands skills/internal skills/external`
  命中 16 条指针句（每个源恰 1 条），全部只含 owner 路径指针或「时间冻结引用(time-frozen reference)」抽象概念，**零** `#line=`/`#heading=`/`#symbol=`/`<commit-id>:`/`<commit>:` 旧规范形态字面量、零锚点描述。额外命中 `skills/external/sdd-loop-driver/references/efficiency-model.md:225` 的 `git show <commit>:requirements.md` 是既有 git 命令示例（requirements 相邻边界表明确「既有 git 用法，语义不变」），不是接线源的坐标指针；同为零改动。
- **M-07 framework-map 三行**：`shared/definitions/framework-map.md` 第 77–79 行为 owner/fact/engine 三列登记行，描述含 `content anchors and content identity` / `Path-Time Positioning` 旧术语与旧语义 → 需更新为 [[STR-007]] 术语与 `file://<filepath>@<hash>` 描述（三行路径可解析、三列形态不变）。
- **M-08 glossary 词条**：`.specify/glossary.md` 第 216 行为既有 `Path-Time Positioning（文件路径的时空定位）` `proposed` 词条（`auto`/`proposed`），定义为旧语义（含可选内容锚点）→ 原地更新为 [[STR-007]] 与别名，不新建第二条冲突词条。
- **M-09 6 个既有守卫模块**：`tests/contract/test_path_time_positioning_owner.py`（549 行）、`test_path_time_positioning_grammar.py`（886 行）、`test_path_time_positioning_engine.py`（2098 行）、`test_path_time_positioning_declarations.py`（359 行）、`test_path_time_positioning_wiring.py`（705 行）、`tests/integration/test_path_time_positioning_init.py`（238 行）在位；模块内钉住的旧闭集/旧语法/旧术语见 Fact Impact Sweep（`owner.py:46 CANONICAL_TERM`、`CHAPTERS` 含 `## Content Anchors and Content Identity`、`RESULT_CATEGORIES` 11 值；`grammar.py` 锚点/转义测试节点；`engine.py` 11 类别与 anchor 节点；`declarations.py:45-71` 旧 `STATEMENT_KEYS`/`CANONICAL_FORM_TOKENS`；`wiring.py:678` 旧 owner 术语断言；`init.py:105,145` 旧术语与 `len(result_categories) == 11`）。
- **M-10 既有约束锚点**：`tests/contract/test_path_time_positioning_wiring.py` 钉 `FEATURE_BASE = a7fce6aaf...`、16 个接线源的 `H2_DIGESTS`、`IMMUTABLE_OWNERS`、`INSTRUCTIONS_HASHES`、`AGENTS_DIGEST`；因为 137 不改 16 接线源与 instructions/agents，`_assert_only_pointer_added` 与 H2 摘要保持通过；framework-map 3 行改为描述更新（相对 base 仍是 3 条新增行，路径 token 保留）。
- **M-11 客户端中性守卫**：`tests/contract/test_path_time_positioning_owner.py`（`BANNED_CLIENT_NEUTRALITY`，scanned roots `shared/ skills/ templates/ docs/`）与 `test_shipped_surface_client_neutrality.py` 禁 `Feature \d{3}` / `\.specify/specs/\d{3}-` / `\.specify/features/\d{3}` / `req(uirement)? \d{3}` 出现在 shipped 文本；owner 声明「137 取代 135 坐标协议定义」须用 client-neutral 的歷史 slug 写法（如 `135-path-time-positioning`），不写 `Feature 137`。
- **M-12 Fact Impact Sweep 原始命中（scope `tests/`，`--include=*.py`）**：对旧闭集/旧语法/旧术语/`result_categories`/contract 登记/新 token/`file://`/owner 章节与边界行数等 9 组（F-1…F-9）实测，见 `test-evidence/fact-impact-sweep.txt`；受影响集中在 6 个本特性守卫；3 个声明消费者守卫因 fact 键/contract 行数不变属 coincidental；`test_harness_triple_structure.py:236` 的 `anchor-unresolvable` 是无关 fixture id，coincidental；`test_document_utils_office_docx.py` 的 `file://` 是 LibreOffice URI 夹具，coincidental。
- **M-13 依赖产物状态**：对 requirements § Related Feature 的 10 个候选（135/136/120/132/038/096/099/058/123/124）按 pre-analyze 抽取口径实测，得 14 条需处置行：`135:SC-010_status=partial`、`132:SC-009_status=partial`、`038:deferred_tasks=none`（非空字面量，按抽取规则成行）、`058:SC-001..SC-008_status=partial`（8 行）、`058:deferred_tasks=T031`、`123:SC-007_status=partial`、`124:SC-008_status=partial`；136/120/096/099 零行。各详情文件 `## Deferred` 均为空。见 plan § Inherited Blockers 逐条处置。
- **M-14 特征注册表**：`.specify/features.md` 130 数据行 / `**Total Features**: 130`；137 行 `Status: Draft`；135/136 行 `Ready for Review`；`.specify/features/137-file-spacetime-coordinate.md` `Status: Draft`。plan 阶段两载体同趟 `Draft → Planned`，Total Features 保持 130，135/136 不动。
- **M-15 验证器基线**：`validate-requirements.py` on 137 requirements → `status: ok`，0 error / 0 warning（407 行 / 32 definition rows / 8 shared strings）；`flow-class-check.py --action lookup --unit-id spec:137-file-spacetime-coordinate` → `flow_class: execution` / `flow_type: -` / `source: declaration` / rc 0；`overlap-check.py` 以 `feature-ref.md` § 2 的 4 个共享交付根重新测量：`decision=overlap`、`checked=118`、`current_paths=4`、`overlaps=35`（same-path 23 / nested-path 12），逐条裁决见 `feature-ref.md` § 7 与 `test-evidence/overlap-plan.json`。
- **M-16 规格文本与 135 契约形态**：135 的 4 份 contract 均为 `md-bold-closed`（连续编号）；137 沿用同一形态，重建 3 份契约（C-01…C-52 连续）；135 的旧条款编号不进入 137 命名空间、不被引用。135 的 owner 测试「第二定义点扫描」会扫描 `shared/ skills/ templates/ docs/` 全部 shipped 文本，因此新术语/闭集只在 owner 定义一次，其他位置保持指针-only。

## 2. 设计裁决（R-01…R-12）

### R-01 — Q-01：CLI 旗标与动作矩阵（复用-first，无锚点/内容标识旗标）

选项集合封闭为 `--action {parse,format,resolve,check}`、`--locator TEXT`（check 可重复，parse/resolve 恰一次）、`--structured JSON`（format 恰一次，resolve 与 `--locator` 二选一）、`--repo PATH`（resolve/check 必填，parse/format 禁止）、`--format {text,json}`（缺省 `text`）、`-h`/`--help`、`--version`。**移除**一切 anchor/selector/content_identity 相关旗标、参数与逻辑；未声明选项（含裸 `--` 之后）与非法组合在读取任何输入/事实前以 stderr 退出 2。`-h/--help` 四标签与单行 `--version` 经既有 `script_interface_cli.py` 零副作用应答。依据：requirements FR-005/FR-007/FR-009/FR-012、既有 135 C-35/C-44 复用-first。

### R-02 — Q-01：结构化输入字段名与畸形分区

结构化字段名钉死为 `{filepath, hash}` 两键（均为必填字符串；无 `anchor`/`selector`/`content_identity` 键；无别名字段）。`format` 与 `resolve` 均只接受该二键闭集：非 JSON、非 JSON 对象、缺键、未知键（含已移除的 `anchor`/`selector`/`content_identity`）、类型错误 → `malformed structured input: <detail>`（stderr，exit 2），`<detail>` 封闭为 `invalid JSON` / `not a JSON object` / `missing key '<name>'` / `unknown key '<name>'` / `filepath must be a string` / `hash must be a string`。字段存在但为空或非法值属定位符级失败：空 filepath / 空 hash → `invalid-locator`（exit 1），路径安全违例 → `unsafe-path`（exit 1）。依据：requirements FR-007/FR-009/FR-010、Clarifications「content_identity 移除」。

### R-03 — Q-01：文本/JSON 输出 schema 与固定键序

`--format json` 输出单个 JSON 对象（`ensure_ascii=False`，`separators=(",",":")`，固定插入键序，无时间戳/绝对路径）：
- `parse` 成功 `{schema_version:1, action:"parse", locator, filepath, hash, input_category}`；失败 `{schema_version:1, action:"parse", locator, result, message}`；
- `format` 成功 `{schema_version:1, action:"format", locator}`；失败 `{schema_version:1, action:"format", result, message}`；
- `resolve` 成功 `{schema_version:1, action:"resolve", result:"resolved", input_form:"text"|"structured", locator?(text 才出现), filepath, hash, commit, blob, workspace_observation, input_category}`；定位符失败 `{schema_version, action:"resolve", result, input_form, locator?(text 才出现), message}`；环境失败 `{schema_version, action:"resolve", result, message}`；
- `check` 正常 `{schema_version:1, action:"check", results:[...], summary:{total, resolved, failed}}`：逐项成功 `{index, locator, result:"resolved", input_category, filepath, hash, commit, blob, workspace_observation}`、失败 `{index, locator, result, message}`；环境失败 `{schema_version, action:"check", result, message}`（无 `results`）。
`--format text` 固定行：`parse: filepath=<filepath> hash=<hash> input_category=<cat>`；`format: <locator>`；`resolve: resolved commit=<commit> input_category=<cat> filepath=<filepath> hash=<hash> blob=<blob> workspace_observation=<obs>`；失败 `<action>: <result>: <message>`；check 逐项 `check[<index>]: resolved ...` 或 `check[<index>]: <result>: <message>` + 末行 `check summary: total=<n> resolved=<n> failed=<n>`。文本与 JSON 的 finding 集一致。

### R-04 — Q-01：错误文案封闭模板与退出码语义

定位符级模板固定英文、不拼绝对路径/时间戳/随机值（逐类清单见 `contracts/engine-interface.contract.md` C-25）：`invalid-locator`（`missing scheme prefix 'file://'`、`missing '@' separator`、`empty filepath component`、`empty hash component`、`selector is not part of a file coordinate`、`unsupported temporal expression`、`non-canonical temporal component`）；`unsafe-path`（`absolute path`、`leading './'`、`'.' segment`、`'..' segment`、`empty path segment`、`trailing slash`、`backslash in path`、`NUL character in path`、`control character in path`）；`revision-unresolvable`（`commit id length does not match repository object format`、`ambiguous abbreviated commit`、`revision does not resolve to a commit`、`annotated tag does not peel to a commit`）；`path-absent`（`path absent from commit tree`）；`not-a-file`（`path is not a regular file blob`）；`object-missing`（`required git object missing`）；`not-a-git-repo`（`repository path is not a git repository`）；`unreadable`（`repository or object is unreadable`）。退出 2 诊断统一前缀 `path-time-positioning: `。退出码 `0` 成功 / `1` 定位符级失败（6 类：`invalid-locator`、`unsafe-path`、`revision-unresolvable`、`path-absent`、`not-a-file`、`object-missing`）/ `2` 用法、输入或环境错误（含 `not-a-git-repo`、`unreadable`、空 check 输入集、事实缺失/损坏/失配），冲突优先级 `2 > 1 > 0`；固定判定顺序：usage/选项矩阵 → 事实加载 → 结构化形状校验 → 仓库上下文 → 逐条定位符（语法与路径安全 → 仓库上下文与时间解析 → 路径存在与对象类型）；环境/用法错误先于逐条判定且不输出部分 `resolved`。

### R-05 — Q-01：坐标文法、last-`@` 切分与零转义

规范文本 `file://<filepath>@<hash>`：先在输入开头精确匹配固定字面（小写、大小写敏感）`file://`，再对余串在**最后一个 `@`**（从右往左）处切分，左 `<filepath>`、右 `<hash>`，缺 `@` 或任一侧为空 → `invalid-locator`；`file://` 无 RFC authority/host 语义（`file://host/path@<hash>` 的 `host/path` 即仓库根相对路径；`file:///abs@<hash>` 因前导 `/` 判 `unsafe-path`）。`<filepath>` 零转义字面承载：`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]` 均为字面字符，`%25`/`%23` 按字面三字符、不编码/解码/规范化；路径安全拒绝前导 `/`、前导 `./`、`.`/`..` 段、空段、尾斜杠、反斜杠、NUL、控制字符（`ord < 0x20` 或 `0x7F`）→ `unsafe-path`；不做大小写折叠/Unicode 归一化。`<hash>` 非空，禁 `:`、`#`、`{`、`}`、空白、控制字符、区间 `..`、相对表达式 `~`/`^`、reflog `@{...}`、`?`/`*`/`[`/`]`/`\`、前导 `-`、前导/尾随 `/`、`//`、`.lock` 后缀（`{`/`}` 禁用使文本 `file://src/app.py@HEAD@{1}` 末位切分后的 `{1}` 与结构化 `HEAD@{1}` 对称判 `invalid-locator` `unsupported temporal expression`；`file://a@{1}/b@<full40>` 的 filepath `{`/`}` 为合法字面字符）；hash 位置含 `#` 或 `[`（含 `[#<selector>]` 作为定位符组成部分）→ `invalid-locator`（selector 模板）；其余被拒形态 → `invalid-locator`（`unsupported temporal expression`）。旧格式 `<40hex>:<path>`（含带 `#line=` 等）因缺 `file://` 前缀一律 `invalid-locator`（exit 1），无兼容分支。依据：requirements FR-004…FR-008、Clarifications 1/2/5。

### R-06 — Q-01：时间、对象、仓库与工作区观察语义（沿用 135）

时间输入封闭三类：`full-commit`（恰 40 或 64 位小写 ASCII hex）、`abbreviated-commit`（长度 ≥4 且不为 40/64 的小写 hex）、`mutable-ref`（其余可接受 token，含 `HEAD`、branch、轻量/annotated tag、大写/混合 hex）；`parse` 只做无仓库词法分类不归一化；`resolve`/`check` 经只读 Git 对象库归一化为完整小写 commit 对象 ID（`sha1` 40 / `sha256` 64）；长度与对象格式不符、缩写歧义、ref 不存在、非 commit、annotated tag 剥离后非 commit → `revision-unresolvable`；浅克隆缺失对象 → `object-missing` 不 fetch。`format` 只接受完整小写 40/64 hex + 合法 filepath，不访问仓库。路径目标须为该提交树中的常规文件 blob（mode `100644`/`100755`）；树 `040000`、符号链接 `120000`、gitlink `160000` → `not-a-file`；路径不存在（不跟随重命名、不做大小写/Unicode 归一化）→ `path-absent`。仓库上下文只由显式 `--repo` 提供（非根/子目录/非 Git → `not-a-git-repo` exit 2；不可读 → `unreadable` exit 2；嵌套 worktree 解析其自身 gitdir/HEAD/对象库；bare 可作上下文且工作区观察恒 `not-applicable`；禁止从引擎路径或 `.specify/` 祖先自定位）。工作区观察四值 `not-applicable`/`clean`/`dirty`/`absent` 按 requirements FR-012 条件计算；解析不读取工作树/索引内容作来源。依据：requirements FR-011/FR-012、Clarifications 8。

### R-07 — Q-01：声明事实与引擎启动断言

fact `shared/declarations/facts/path-time-positioning.yaml` 保留键 `path-time-positioning`（`kind: mapping`；顶层键 `fact`/`kind`/`statement`/`consumers`/`former_carriers` 不变）；`statement` 精确 6 键：`actions`（4）、`time_input_categories`（3）、`result_categories`（9）、`workspace_observations`（4）、`canonical_form_tokens`（2 键：`scheme_prefix: "file://"`、`filepath_hash_separator: "@"`）、`exit_codes`（`ok: 0` / `locator-failure: 1` / `input-error: 2`）；移除 `anchor_kinds` 与已移除类别；`consumers` 同步为 7 项既有消费者。`shared/declarations/contract.yaml` 保持恰 122 行、第 122 行登记原样，不新增第二行。引擎的最小发射条件表即每次动作前（`-h`/`--help`/`--version` 除外）经 `declaration_reader.py` 从引擎所属仓库读取 fact 所得的值域（单一真源），发射与断言所用成员词表来自读取结果，引擎代码不硬编码第二份对外值域副本；缺失、损坏或结构/键集不合 → exit 2 且不输出结果，静默失败禁止。依据：requirements FR-013、Clarifications 7。

### R-08 — Q-02：接线最小集合与实测两类集合

对 16 个既有接线源实测（M-06）：**含旧格式字面量或锚点描述者 = 0 个**；**仅指针/抽象概念者 = 16 个**（全部保留不动）。需更新的既有文档面只有：`shared/definitions/framework-map.md` 3 行描述（M-07）、`.specify/glossary.md` 既有 proposed 词条（M-08）；owner 文档自身的术语/形态/章节/表格按 requirements 原地演进（非接线源）。`efficiency-model.md:225` 的 `git show <commit>:requirements.md` 为既有 git 用法（requirements 边界表规定语义不变），不属接线源、不改。`templates/commands/` 与 12 份 per-tool 副本维持原样（`regen-command-copies.py --check` 保持 rc 0）。依据：requirements FR-015、A-12、brief §3。

### R-09 — owner 文档新章节与守卫重编

owner 保持 11 个固定 H2 章节与顺序，其中第 5 章由 `Content Anchors and Content Identity(内容锚点与内容标识)` 演进为 `File-Level Scope and Removed Dimensions(文件级范围与已移除维度)`（说明定位对象仅为提交树常规文件 blob、anchor/selector/content_identity 移除、selector 与旧格式拒绝对照）；相邻概念边界表扩为 14 行（覆盖 requirements FR-016 展开表的全部行类）；采用分类表保留 14 面类并更新为「定位文件而非文件内容」，活/冻结判据与指针文法不变；`Owner Declaration` 与定义章双语并列 [[STR-007]]，声明 137 取代历史 135 坐标协议定义（client-neutral 写法，不写 `Feature 137` 字面量）。6 个守卫模块原地重写为新协议断言（不削弱、不删除/跳过），3 个既有声明消费者守卫保持不变（M-05）。依据：requirements FR-002/FR-003/FR-015/FR-016/FR-017、M-11。

### R-10 — 守卫重编与变异演练计划

6 个守卫的新断言面：owner（术语、11 章、14 行边界表、14 行采用表、无第二定义点、单定义点扫描、owner 变异）；grammar（`file://<filepath>@<hash>` 文法、last-`@`、零转义字面往返、路径安全、selector/旧格式拒绝、`format` 限制与往返、`parse(format(x))==x`、时间归一化、工作树观察、pin-audit 兼容不变）；engine（四动作、CLI 矩阵、输出 schema、错误模板、9 类结果与退出码、批量顺序/重复/空输入、结构化输入分区、事实启动断言、只读探针、双跑确定性、仓库上下文/嵌套 worktree/bare/浅克隆、工作区观察四值、拒绝旧锚点/selector 的变异）；declarations（fact 6 键/2 token 键、9 类别、contract 122 行、reader 读取、篡改/失配 exit 2、镜像 byte-identical）；wiring（16 源纯指针、framework-map 3 行更新、glossary 词条、无新 H2、无 client-neutrality 违规、镜像一致）；init（fresh init 分发 owner/fact/engine 与 per-tool 指针副本，新 locator 解析）。每类正反 fixture 齐备；至少一项具名变异演练（放行旧格式或重新注入 selector 解析）使具名守卫转红，恢复后转绿。测试唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`，单节点/单文件 `--serial`、小集 `--workers 4`，plan 阶段不运行（E3 `not-run-docs-only`）。

### R-11 — 守卫重钉节点与 Fact Impact Sweep 归类

现状命中（M-12 / `test-evidence/fact-impact-sweep.txt`）：
- `affected`：6 个本特性守卫模块全量（owner/grammar/engine/declarations/wiring/init）——其全部旧协议断言需要按新协议重钉（具体节点见 plan § Fact Impact Sweep F-1…F-8；当前钉值如 `CANONICAL_TERM`、`CHAPTERS[4]`、`RESULT_CATEGORIES` 11 值、`STATEMENT_KEYS` 7 键、`CANONICAL_FORM_TOKENS` 6 键、`len(result_categories)==11`、旧 locator 夹具、旧错误模板）。
- `coincidental`：`tests/contract/test_harness_triple_structure.py:236`（无关 fixture id `negative-exclusion-anchor-unresolvable`）；`tests/contract/test_declaration_facts.py`（`POST_135_FACT_KEYS` 登记键不变）；`tests/contract/test_structure_review_declarations.py`（contract 末行/键集不变）；`tests/contract/test_skill_delegation_surfaces_contract.py`（contract 122 行/末行不变）；`tests/contract/test_stage_class_wiring.py:191`（implement.md 未改，strip 哈希/注释不变）；`tests/unit/test_document_utils_office_docx.py`（LibreOffice `file://` URI 夹具）；`tests/contract/test_path_time_positioning_engine.py:1127,1699` 的 `file:///nonexistent/...` 仅作为 git remote URL 夹具（属 affected 模块内但该字面量本身 coincidental）。
- 零命中：新 token `filepath_hash_separator|scheme_prefix|file://<filepath>`（新键/新形态尚未在测试树出现，新增守卫后由新测试覆盖）。

### R-12 — 同作者审计与并发读数

本阶段在同一会话内撰写 plan 设计 bundle 并做宪法自评，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发 2 个互不相交 fresh-context 只读子代理（A：plan.md Constitution Check / Decision Tensions / EAS / Premises / SC coverage；B：contracts/data-model/quickstart/feature-ref 一致性与条款覆盖），结果与处置落 `test-evidence/plan-audit.md`；子代理只读、不写、不派发驱动。并发读数：`requested=24` / `effective=1` / `effective_reason=single-unit`（plan 为单执行体；内部审计子代理是只读 fresh-context，不计写并发）。E3 `plan.jsonl` 记 `stage=plan, status=not-run-docs-only`（六字段）；不运行测试套件/`--full`。

## 3. 外部与相邻边界

- 相邻 owner 与载体（pinning/path#Heading、pin-audit、evidence/`evidenceRefs`、journal 指针文法、seal `pinned_commit`、skill-reference、docs `Source:` pointer、`path:line`、状态脊、feedback/wrap-up）全部只读引用，不得改其格式语义（requirements FR-014、FR-016、FR-022）。
- 历史只读：`.specify/specs/135-path-time-positioning/` 与 `.specify/specs/136-sdd-loop-efficiency/` 全部 dated 文件、`.specify/features/135-*.md` / `136-*.md` 与 `.specify/features.md` 135/136 行状态保持原样；135/136 均 `Ready for Review`。
- 外部工具：宿主 Git CLI 只作只读对象查询（argv 数组、无 shell、无 fetch）；CPython 标准库 + pytest 经既有唯一入口；零新增第三方依赖。
