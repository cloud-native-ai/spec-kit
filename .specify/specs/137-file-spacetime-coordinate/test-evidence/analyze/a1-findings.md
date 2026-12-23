# Feature 137 — Analyze Findings（a1）

- **worker**: a1（只读分析，叶子；读域 requirements ↔ plan 一致性 / 宪法对齐 / 委托保真）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`、`.specify/specs/137-file-spacetime-coordinate/plan.md`、`.specify/constitution.md`、委托 brief `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/brief-requirements.md`；权威参照 `.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression,decision-tension}.md`、`.specify/shared/workflow/acceptance-hardening.md`
- **分析时点**: 2026-12-23
- **扫描范围摘要**:
  - 全文读入 requirements.md（406 逻辑行；`validate-requirements.py`：`status: ok`，`0 error(s), 0 warning(s)`，32 definition rows，8 shared strings）与 plan.md（440 行），逐条核对宪法 v1.23.0 的 26 条原则与 plan Constitution Check 26 行（标题、序号、Compliance 列逐行自动比对）。
  - 委托原文：从 requirements.md 的 `**Input**: User description: "` 至字段末尾引号提取 payload，实测 **195 字符 / 423 UTF-8 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`**，并与 brief §1 的 Python `repr` 逐字符相等（`equals brief repr True`）。
  - Decision Tensions：`python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/137-file-spacetime-coordinate` → `status: ok`，`scanned: 440 lines, 5 record(s)`，六类检查全 pass，`0 error(s), 0 warning(s)`（T-001…T-005 的 expected_sacrifice 均映射到 requirements 已声明的 SC Source）。
  - SC 路径：10 条 SC 各恰含 1 个 `**Path**` 标记；SC-001…SC-005 为 `final`（5 个），SC-006…SC-010 为 `supporting`——满足 acceptance-hardening.md:381-384 对 `execution` 类「至少一个 final-path criterion」的下限。
  - 表结构：requirements 相邻概念边界表 14 数据行、框架面采用分类表 14 数据行；plan EAS 27 成员（10 standard-spec-stage / 9 feature-delivery / 6 pinned-test / 2 lifecycle-target）；plan SC Acceptance Coverage 10 行；Inherited Blockers 声明 20 个依赖制品路径全部存在。
  - Clarifications：requirements.md § Clarifications 共 10 条 Q/A（lines 398-407），与 plan.md:407「clarify 10 条裁决」一致；逐条核对均已写回 FR/SC。
  - 英文/中文术语检索：`File Space-Time Coordinate` / `文件时空坐标` 在 requirements 与 plan 的首选术语处可检索；旧名 `Path-Time Positioning` 仅出现在历史来源/别名/重钉前现状语境。

---

### a1-F001

- **Severity**: HIGH
- **Location**: `requirements.md:203`（FR-013）、`requirements.md:339`（SC-004）、`plan.md:125,128,131,397`（T-005 / Complexity Tracking）
- **Evidence**:
  - FR-013（requirements.md:203）：`引擎每次动作前（-h/--help/--version 除外）MUST 经 scripts/python/declaration_reader.py 读取该事实并做集合相等断言；事实缺失、损坏或失配 MUST 退出 2 且不输出结果，MUST NOT 持有第二份对外值域副本或静默默认。`
  - SC-004（requirements.md:339）：`...引擎启动经 declaration_reader.py 集合相等断言、事实缺失/损坏/失配 exit 2 且无第二份封闭元组`
  - T-005 decision（plan.md:125）：`引擎在代码中保留最小发射条件表（actions 4、time_input_categories 3、result_categories 9、workspace_observations 4、canonical_form_tokens 2 键、exit_codes 3 键）...`，同一句末又写 `不持有第二份对外值域副本或静默默认`
  - T-005 pole_a（plan.md:128）复引 FR 约束 `不得持有第二份对外值域副本或静默接受`
  - Complexity Tracking（plan.md:397）自述引擎保留 `6 个 statement 值域的成员词表`，并据此把 XIV 判为 Partial
- **Description**: requirements 级 MUST 与 plan 级承重决策直接冲突。FR-013/SC-004 以无条件措辞禁止引擎持有「第二份对外值域副本 / 第二份封闭元组」，而 T-005 的选定极恰恰是在引擎代码中保留全部 6 个值域成员词表（一个第二份成员表），并且 T-005 同一字段内部先陈述保留该表、再声称「不持有第二份对外值域副本」，自相矛盾。plan 已用 Complexity Tracking 把宪法 XIV 记为 Partial，但没有修订 FR-013/SC-004 的 MUST 文本；实现者与守卫作者无法从规格判断以哪一方为准（若保留表则违反 FR-013 字面；若删除表则 FR-013 要求的「启动时集合相等断言」失去比对对象，且与 T-005 相反）。
- **Recommendation**: 二选一并使 requirements 与 plan 同趟一致：(a) 修订 FR-013/SC-004 为显式允许「受启动集合/键集合相等断言约束的 fail-closed 最小发射条件表」，删去无条件的「不得持有第二份对外值域副本 / 无第二份封闭元组」措辞（写成「不得持有未受启动断言约束的第二份对外值域副本或静默默认」），并把 T-005 的 decision 句内自相矛盾处改写；(b) 或改变 T-005 决策为纯事实派生并同步 FR-013 的断言语义。推荐 (a)，与现有 Complexity Tracking 与 FR-013 的启动断言要求一致，同时把变更留痕在 plan/contracts。

### a1-F002

- **Severity**: HIGH
- **Location**: `requirements.md:192`（FR-003）、`requirements.md:209`（FR-019）、`requirements.md:336,343`（SC-001/SC-008）、`requirements.md:370`（STR-007）、`plan.md:15,270,271,275`（STR-007 重钉）
- **Evidence**:
  - STR-007（requirements.md:370）逐字值：`文件时空坐标（File Space-Time Coordinate）`（全角括号 `（` `）`）。FR-003 要求 owner 声明/定义章首与 `.specify/glossary.md` 词条均「逐字给出 [[STR-007]]」；plan F-3 的 expected re-pin 也写 `CANONICAL_TERM = "文件时空坐标（File Space-Time Coordinate）"`。
  - 权威 `.specify/shared/guidelines/bilingual-expression.md:48-49`：`半角括号：括号宽度逐字为 ( 与 )；全角 （ ）紧贴词条即不合规`；:53-55 登记唯一形态正则 `[^\s()（）]+\([^()\n]+\)`；:40-42 方向规则 `文档主语言为中文 ⇒ 形态逐字为「中文(English)」`。
  - 机械复核：`python3 scripts/python/bilingual-expression-check.py --action scan --path .specify/glossary.md --json` → rc=1，`findings_count: 34`，其中 line 216 `code: full-width-parens, message: "Canonical 全角括号紧贴词条: Path-Time Positioning（文件路径的时空定位）"`，同类 line 202-204 亦报 `full-width-parens`。按 FR-003/Clarification line 406 原地更新后的 glossary 词条仍是全角括号形态，仍会命中同一错误码。
- **Description**: requirements 把 STR-007 钉为全角括号形态，并要求 owner 定义面与 glossary（均为 bilingual-expression.md § 覆盖定义面封闭集内的 surfaces）逐字承载，同时 FR-019/SC-008 要求新增/修改规范正文遵守 Bilingual Expression；而该权威明定全角括号不合规并由检查器报 `full-width-parens` error。两条 MUST 不可同时满足：保值 STR-007 会在 owner/glossary 扫描报错（SC-008 当前把「新增规范正文遵守 Bilingual Expression」与检查输出当验收证据），修正为半角则违反「逐字给出 STR-007」及守卫重钉。既有 glossary line 216 的存量 finding 不能自动豁免「新写/修改内容」（bilingual-expression.md:94 只豁免既有 dated records）。
- **Recommendation**: 在 requirements/plan 阶段裁定唯一规范形态，并使 STR-007、SC-001/SC-008、FR-003/FR-019、plan F-3 expected re-pin 与 glossary/owner 全部同趟对齐。首选把 canonical 双语形态改成权威要求的中文主语言半角形态 `文件时空坐标(File Space-Time Coordinate)`（在 owner/glossary/测试重钉中使用该形态，旧全角形态如保留仅作 prose convention 或历史别名），再重跑 `bilingual-expression-check.py` 复算；若坚持全角，则必须先在 `bilingual-expression.md` 走正式修订并同步检查器，不能只在 137 内宣称合规。

### a1-F003

- **Severity**: MEDIUM
- **Location**: `requirements.md:190`（FR-001）、`requirements.md:344`（SC-009）；brief `brief-requirements.md:8-12`（§1 第 9–12 行）
- **Evidence**:
  - FR-001（requirements.md:190）：`唯一比较窗口为 **Input** 行中 User description: " 前缀与其后闭环引号 " 之间的 payload`；`payload 内含一个换行及其两侧空格`。
  - 实测（2026-12-23，recompute 脚本直接读取 requirements.md）：payload 实际等于 brief §1 `repr`（195 字符 / 423 字节 / sha256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`）——但前提是取**字段末尾（第 19 行行尾）的闭环引号**作为右界。
  - payload 内部含 2 个未转义 ASCII 双引号（`定义"文件的时空坐标",`）；若按「其后第一个引号」解析，窗口只得到 41 字符 / 115 字节 / sha256 `fbd411be47f50fccfbbfea75a6b249f6787130676dfa4bf482a1208e9fdf3b80`（错误值）。
  - `ast.literal_eval` 对整段引号字段（`"需要…定义"文件的时空坐标", …的格式"`）抛 `SyntaxError: unterminated string literal`；而 brief:10 要求「完整引号内字符串经 `ast.literal_eval` 解析后等于上述 repr 对应的精确字符串」。
- **Description**: FR-001 的比较窗口措辞在机械上是二义的：字段跨两个物理行（却称「`**Input**` 行中」），且 payload 内含 2 个未转义 ASCII `"`，「其后闭环引号」既可读成第一个后续引号（得 41 字/115 字节/fbd411… 的错误窗口），也可读成字段末尾引号（得正确 195/423/08479d9b…）。此外 brief 指定的 `ast.literal_eval` 校验与「逐字原始 ASCII 引号不改写」互斥（literal_eval 会 SyntaxError），requirements 未披露这一偏离或给出等价提取程序。冻结的字节本身是保真的，但窗口定义不足以让两位复核者/程序得到同一 verdict。
- **Recommendation**: 在 FR-001/SC-009 把比较窗口写成无歧义的机械定义，例如「从 `**Input**: User description: "` 之后的第一个字节起，至该字段末尾（换行后第 2 行行尾）的最后一个 `"` 之前止的原始字节（含中间换行，不做引号转义）」，并明确 `ast.literal_eval` 路线不适用于含原始内嵌引号的 payload（改为原始字节切片比较，或说明 brief 该句被取代）；`test-evidence/verbatim-check.txt` 的提取方法同步记录该窗口规则。

### a1-F004

- **Severity**: MEDIUM
- **Location**: `requirements.md:194`（FR-005）、`requirements.md:196`（FR-007）、`requirements.md:198`（FR-009）；对照 `plan.md:97`（T-002 evidence）
- **Evidence**:
  - FR-005（requirements.md:194）：`坐标文本语法与结构化模型 MUST 恰含三部分：协议前缀 [[STR-004]]、仓库根相对文件路径、Git 版本标识（分隔符 [[STR-005]]）`
  - FR-007（requirements.md:196）：`x 为规范结构化位置值 {filepath, hash}`；同时又写 `format MUST 只接受完整小写 commit hash ... 并拒绝缩写提交、可变 ref、大写/混合大小写十六进制、缺失 [[STR-004]] 前缀与 hash 含 #/[ 等非法字符（含 selector 形态）→ invalid-locator`，以及 `畸形结构化输入（非 JSON、非 JSON 对象、缺必填字段、类型错误、未知键...）MUST 退出 2`
  - FR-008（requirements.md:197）：`format 的输入若缺 [[STR-004]] 前缀或 hash 含 # 等非法字符（含 selector 形态）MUST 同样判 invalid-locator`
  - FR-009（requirements.md:198）：只规定 `resolve MUST 接受单条定位符（文本或结构化）`、`check MUST 接受一条或多条定位符`，未规定 `format` 接受何种输入；`parse` 输出含 `hash 输入、input_category、原样字面 filepath 与原 locator`
  - T-002（plan.md:97）用 `{"filepath":"src/app.py","hash":"<full40>","content_identity":"<full40>"}` 作为结构化输入示例
- **Description**: 两处需求级二义在 clarify 后仍遗留：(1) FR-005 把「结构化模型」也描述为包含协议前缀与分隔符的三部分，而 FR-007（及 T-002）把结构化值定义为 `{filepath, hash}` 两键；若字面执行「结构化模型恰含三部分」，则 `scheme_prefix` / `filepath_hash_separator` 字段是否存在将不可判定（且未知键会触发 exit 2）。(2) `format` 的接受输入形态未钉死：FR-007/FR-008 提到 `format` 拒绝「缺失 `file://` 前缀」的输入（暗示可接受文本定位符），FR-007 又规定结构化输入校验与畸形退出 2（暗示可接受结构化对象），而 FR-009 只对 `resolve`/`check` 写了「文本或结构化」。此外 `parse(format(x)) == x` 中的 `x={filepath, hash}` 与 FR-009 的 `parse` 多字段返回（hash/input_category/filepath/locator）之间的相等投影未定义。这些不是 Q-01 的「CLI 旗标/字段名」细节，而是动作输入契约本身。
- **Recommendation**: 在 FR-005/FR-007/FR-009 明确：(a) 结构化模型是 `{filepath, hash}`（不含 scheme_prefix/separator；两常量仅在文本规范形态与 fact token 中出现），或列出结构化字段闭集；(b) `format` 接受的输入形态（文本定位符、结构化对象或两者皆可）及各自失败类别（文本缺前缀/含 selector → invalid-locator exit 1；结构化畸形/未知键 → exit 2）；(c) 往返等式的比较投影（例如 `parse(format(x))` 的 `{filepath, hash}` 子集等于 x）。让 plan/contracts 引用同一裁决，不留实现者猜测空间。

### a1-F005

- **Severity**: MEDIUM
- **Location**: `plan.md:431`（SC-001 行）、`plan.md:429-440`（SC Acceptance Coverage 表）；`requirements.md:336`（SC-001）、`requirements.md:90-92`（US1 场景 1–3）
- **Evidence**:
  - plan.md:431 SC-001 行：`SC-001 | US1 场景 1 | tests/contract/test_path_time_positioning_owner.py + test_path_time_positioning_wiring.py（术语/11 章/glossary/framework-map；C-41, C-42, C-45）`
  - requirements.md:336 SC-001 同时要求：`所有规范坐标输出以 [[STR-004]] 开头、含 [[STR-005]] 分隔的 <filepath>@<hash> 且无 # selector`；并覆盖 `FR-002、FR-003、FR-004、FR-015`（对应 US1 场景 1 术语、场景 2 前缀/形态、场景 3 镜像/workspace）。
  - 验收证据行仅列 owner 守卫与 wiring 守卫（文档/接线类），未列负责解析/输出前缀断言的 `test_path_time_positioning_grammar.py` / `test_path_time_positioning_engine.py`（这两者在 SC-003/SC-004 行才出现）。
  - 同类单场景映射：SC-002 行（plan.md:432）写 `US2 场景 1`，而 SC-002 承载时跨 US2 场景 1–4（requirements.md:104-107）；SC-005 行（plan.md:435）写 `US5 场景 1`，而 SC-005 覆盖 US5 场景 1/3/4 的旧格式拒绝、既有 owner 不变与历史只读边界。
- **Description**: SC→验收证据映射存在两处覆盖缺口：(1) SC-001 的「所有规范坐标输出以 `file://` 开头 / 含 `@` / 无 `#` selector」部分属于引擎/文法门，但该行证据路径只指向 owner/wiring 守卫与 C-41/42/45，未给可证明输出前缀的测试或条款；(2) Acceptance scenario 列对多数 SC 只标注一个主场景，未列出其全部承载场景，导致场景级覆盖不可复核（例如 US1 场景 2/3、US2 场景 2–4、US5 场景 3 在该列无映射）。
- **Recommendation**: 扩展 plan.md SC Acceptance Coverage：SC-001 行补 `test_path_time_positioning_grammar.py` / `test_path_time_positioning_engine.py` 或相应 C 条款覆盖前缀/无 selector 输出断言；Acceptance scenario 列按 requirements 逐 SC 列出全部承载场景（如 `US1 场景 1–3`、`US2 场景 1–4`、`US5 场景 1,3,4`），使每个 US 场景至少被一个 SC 的证据行覆盖。

### a1-F006

- **Severity**: LOW
- **Location**: `plan.md:353`（EP-007）、`plan.md:235`（Fact Impact Sweep Scope）、`plan.md:277-298`（F-4 / F-5）
- **Evidence**:
  - EP-007（plan.md:353）Evidence 列：`research.md M-06；test-evidence/fact-impact-sweep.txt F-4/F-5（16 源 grep 命中 16 条纯指针、零旧字面量；contract.yaml 登记不变见 F-5）`
  - plan.md:235：Fact Impact Sweep `Scope: tests/（--include='*.py'）`；F-4（plan.md:277-286）pattern 为 `result_categories|RESULT_CATEGORIES`，F-5（plan.md:288-298）pattern 为 `contract\.yaml|CONTRACT_BASELINE_LINES|POST_135_FACT_KEYS|POST_134_FACT_KEYS`，两者均只列 tests/ 命中，未出现 16 个接线源（3 shared workflow + 3 command templates + 10 skills）的 grep 记录。
- **Description**: Q-02/FR-015/EP-007 的「16 个既有接线源纯指针、零旧字面量」读数的证据指针指向 Fact Impact Sweep 的 F-4/F-5，但 plan.md 自己记录的 F-4/F-5 是 tests/ 范围的两类 token 扫描，不包含 16 源扫描；复核者按该指针无法在 Sweep 中看到 16 源清单及其命中结论（虽然 M-06 可能承载）。
- **Recommendation**: 在 EP-007 中改引 `research.md` M-06 的 16 源实测小节，或在 `test-evidence/fact-impact-sweep.txt` / plan Fact Impact Sweep 增加独立的「wiring sources（tests/ 之外）16 源」扫描记录（含命令、命中列表与结论），并同步修正 EP-007 的 Evidence 列。

### a1-F007

- **Severity**: LOW
- **Location**: `requirements.md:1,24,266`；`plan.md:1,4`；对照 `requirements.md:370`（STR-007）与 `bilingual-expression.md:40-42`
- **Evidence**:
  - 规范首选 STR-007（requirements.md:370）：`文件时空坐标（File Space-Time Coordinate）`（中文在前）。
  - 反向顺序出现：requirements.md:1 `# Requirements Specification: File Space-Time Coordinate（文件时空坐标）`；:24 `**Feature Name**: File Space-Time Coordinate（文件时空坐标）`；:266 `**File Space-Time Coordinate（文件时空坐标）**`；plan.md:1 `# Implementation Plan: 137-file-spacetime-coordinate — File Space-Time Coordinate（文件时空坐标）`；plan.md:4 `Feature 137 File Space-Time Coordinate（文件时空坐标）`。
  - `bilingual-expression.md:40-42`：中文主语言文档唯一形态为 `中文(English)`，方向固定。
- **Description**: 同一首选双语术语在 requirements/plan 的标题、Feature Name 与 Key Entities 定义行使用英文在前的倒序形态 `File Space-Time Coordinate（文件时空坐标）`，与 STR-007 的中文在前逐字形态不一致；在中文主语言文档上同时违反方向规则。若守则/评审把「规范正文 MUST 使用该首选术语」理解为逐字形态，这些位置会构成一致性 finding；若视为标题展示形态，应在规格中说明。
- **Recommendation**: 将标题/Feature Name/Key Entities 统一为 STR-007 形态（`文件时空坐标（File Space-Time Coordinate）`，并随 F-002 的半角/全角裁决同步），或明确「英文在前仅作文档标题/注册名展示变体、guard 只校验 owner/glossary 的 STR-007 逐字形态」，避免后续文档一致性检查产生分歧。

### a1-F008

- **Severity**: LOW
- **Location**: `requirements.md:194`（FR-005）、`requirements.md:195-196`（FR-006/FR-007）、`requirements.md:173`（Edge Cases）、`requirements.md:337`（SC-002）、`requirements.md:402`（Clarification Q5）
- **Evidence**:
  - FR-005（requirements.md:194）：`任何 selector 形态输入（#… 后缀出现在 <hash> 位置或坐标尾部、或 [#<selector>] 作为定位符组成部分）MUST 一律判 [[STR-006]]（exit 1）`
  - FR-006（requirements.md:195）：`<filepath>` MAY 含字面 `@` 以及字面 `#`、`:`、`%`、空格、Unicode、`[`/`]`（零转义，原样承载）
  - FR-007（requirements.md:196）：`#`、`:`、`@`、空格、Unicode、`%`、`[`/`]` 均为普通字面字符，MUST NOT 被编码、解码...
  - Edge Cases（requirements.md:173）与 Q5（requirements.md:402）把 selector 形态限定为 `#…` 出现在 `<hash>` 位置/坐标尾部，或 `[#<selector>]` 作为定位符组成部分，且 `#` 在 `<filepath>` 中是字面文件名字符。
- **Description**: FR-005 的「`[#<selector>]` 作为定位符组成部分」与 FR-006/FR-007 明文允许 `<filepath>` 含字面 `[`、`]`、`#` 存在措辞张力：例如 `file://docs/[#x]@<valid40hex>` 的 `<filepath>` 按 FR-006/FR-007 完全合法（字面文件名），但其中包含字面子串 `[#x]`。Edge Cases 和 Clarification 的限定（只在 hash 位置/坐标尾部才属 selector）可以消解，但 FR-005 本身的措辞可被读成拒绝该合法路径；这会影响守护夹具与引擎实现的边界判定。
- **Recommendation**: 在 FR-005/SC-002 明确位置判据：`[#<selector>]` 只有在 `<hash>` 位置或坐标尾部（最后一个 `@` 右侧/尾部追加）构成 selector 并判 `invalid-locator`；`<filepath>` 内最后一个 `@` 左侧的字面 `[`、`]`、`#` 一律按零转义字面字符接受，并加入正反夹具（如 `file://docs/[#x]@<hash>` 接受、`file://src/app.py@<hash>[#line=3]` 拒绝）。

### a1-F009

- **Severity**: LOW
- **Location**: `requirements.md:364-371`（Shared Strings 表，尤其 :369 `STR-006`）、`requirements.md:193,195,196,198,200,338,339,340`
- **Evidence**:
  - Shared Strings 表 `Consumed by` 列：`STR-006` 仅列 `FR-005, FR-008, FR-010, SC-002`；`STR-001` 仅列 `FR-002, SC-005, SC-008`；`STR-004` 仅列 `FR-004, FR-006, SC-003`。
  - 实际引用计数（脚本统计 requirements.md 中 `[[STR-NNN]]`）：STR-001=17、STR-002=13、STR-003=13、STR-004=26、STR-005=15、STR-006=30、STR-007=11、STR-008=11；例如 `[[STR-006]]` 还出现在 FR-004（:193）、FR-006（:195）、FR-007（:196）、FR-009（:198）、FR-011（:200）、SC-003（:338）、SC-004（:339）、SC-005（:340）。
- **Description**: Shared Strings 表的 `Consumed by` 列与实际引用面不一致（明显不完整），作为「谁消费该字面量」的登记表会误导漂移守卫/评审对消费面的判断；`validate-requirements.py` 的 `ref-resolvable` 只验证引用可解析，不校验消费面列表完整性，因此问题不会被现有门捕获。
- **Recommendation**: 将 `Consumed by` 补全为实际引用集合，或将其表头/约定改定义为「代表性消费者（非穷举）」并明确权威消费面由 `[[STR-NNN]]` 引用检索决定（例如在 Citation convention 中写明）；两种做法选其一并保持全表一致。

### a1-F010

- **Severity**: LOW
- **Location**: `requirements.md:279`（Assumption A-01）；对照 brief `brief-requirements.md:5` 及各节标题
- **Evidence**:
  - A-01（requirements.md:279）：`派发 brief §1.1 的用户委托原文及其语言为 canonical`
  - brief 的章节结构为 `## 1. 用户委托原文`（brief-requirements.md:5）、`## 2. 三项必做改动`、`## 3. 复用与演进策略`、`## 4. 验收与质量要求`、`## 5. 阶段要求`；不存在 `§1.1`。
- **Description**: A-01 引用了 brief 中不存在的 `§1.1` 节号，属可复核的交叉引用错误（实际应指向 §1 或 §1 内「用户委托原文」小项），不影响 payload 保真本身，但削弱证据链可追溯性。
- **Recommendation**: 将 `brief §1.1` 改为 `brief §1`（或 `brief §1「用户委托原文」`），并同步检查其他对 brief 节号的引用。

### a1-F011

- **Severity**: LOW
- **Location**: `plan.md:43,48`（Constitution Check 行 II / VII）；`requirements.md:36`（Related Feature 绑定裁定）；`brief-requirements.md:45,48`
- **Evidence**:
  - Constitution VII（`.specify/constitution.md:323`）：`Feature reuse-first: bind evolution/refactor specs to an existing Feature (many-specs-to-one-feature); create a new Feature only when none fits`
  - plan.md:48 行 VII 的 Evidence 只写 `本阶段止于 Planned（不落 Implemented）；E3 not-run-docs-only；135/136 不回退；测试经唯一入口（C-49、C-52）`；行 II（plan.md:43）只写 `Feature 137 独立行与详情两载体同趟 Draft → Planned，Total Features 130 不变；135/136 状态不动`，两行均未说明为何在既有 Feature 135（同一能力上一版）存在时新建 137 而非把演进 spec 绑定到 135。
  - 理由实际记录在 requirements.md:36（`无既有 Feature 以「文件时空坐标协议…」为职责；135 是同一能力的上一版且已是 Ready for Review… 按固定身份新建独立 Feature 137`）与 brief:45/48（固定身份 137、两载体新建）。
- **Description**: Constitution Check 的 VII 行（含 Feature reuse-first 门）判 Pass，但证据列未引用 requirements § Related Feature 的新建 Feature 裁决与理由；由于 137 明文「原地演进」135 的同一交付面，仅看 plan 的 Constitution Check 会呈现为未加说明地跳过 reuse-first 门（虽 requirements 与 brief 已给出固定身份/135 状态理由，不构成实质违反）。
- **Recommendation**: 在 plan.md 行 II 或 VII 的 Evidence 列补引用 requirements § Related Feature 的绑定裁定（135 为上一版且 Ready for Review、137 固定身份与取代关系、不改绑/不回退），使 Constitution Check 的 Pass 有可复核依据；无需改变既有裁决。

---

## 汇总

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 2 | a1-F001, a1-F002 |
| MEDIUM | 3 | a1-F003, a1-F004, a1-F005 |
| LOW | 6 | a1-F006, a1-F007, a1-F008, a1-F009, a1-F010, a1-F011 |
| **合计** | **11** | |

**零发现声明（已核验的类别）**：
- **Input 逐字保真（字节内容）**：提取到字段末尾引号的 payload 与 brief canonical 完全一致（195 字符 / 423 字节 / SHA-256 `08479d9b…0898`，逐字符相等）——无保真缺陷；仅比较窗口措辞与 brief 的 `ast.literal_eval` 校验存在缺陷（a1-F003）。
- **Decision Tensions**：T-001…T-005 六字段完整、tension_id 连续唯一、antithesis 具名并含「更优条件」、双极点非空、discriminating_evidence 均给出二值结果、expected_sacrifice 全部绑定已声明 SC Source（↓/↑）、revision_trigger 明确；`validate-decision-tensions.py` 0 error / 5 records pass——无发现。
- **宪法逐条对齐（unjustified Fail）**：plan Constitution Check 26 行与 constitution v1.23.0 的 26 条原则标题/序号逐行一致；25 Pass + 1 Partial（XIV 对应 Complexity Tracking 第 1 行与 T-005）+ 0 Fail，无无理由 Fail——除 a1-F011 的 Pass 证据引用完备性外无发现。
- **`execution` 类 final SC 下限**：SC-001…SC-005 标 `final`（5 条），满足 acceptance-hardening.md:381-384「至少一个 final-path criterion」；`**Path**` 每条恰一次且位于行尾——无发现。
- **Clarify 写回**：requirements § Clarifications 10 条 Q/A（:398-407）全部在 FR/SC/Assumptions 有对应落点，条数与 plan.md:407「10 条裁决」一致——无「未写回/漏条」发现；遗留二义另见 a1-F004/a1-F008。
- **需求结构门**：`validate-requirements.py` 0 error / 0 warning；7 个结构检查全 pass；requirements 边界表/采用表各 14 数据行与 plan F-9「14 行类」一致；EAS 27 成员与 plan.md:32/:423 自洽；Inherited Blockers 20 个声明路径全部存在——无发现。
- **FR→plan 覆盖**：plan.md 通过 Summary（FR 范围引用）、SC Acceptance Coverage 条款映射及「feature-ref.md §4/§5（FR→clause 22 rows）」指针建立追溯；逐条 FR→clause 映射属 `feature-ref.md`（不在 a1 只读域，未直接核验）。plan.md 正文未逐个字面点名 FR-003/004/009/011/012/017/019，但语义均被 Summary/条款/SC 表覆盖，属可接受设计选择——本读域未确认 FR 覆盖缺口。
- **可接受设计选择（非 finding）**：plan EAS（27 成员）不重列 requirements/checklists/test-evidence 等前序/证据文件，而由 requirements SC-009 的「规格子树证据类」单列允许差异集——两处分工自洽；135 状态保持、T-005 的 XIV Partial 已由 Complexity Tracking 披露（其与 FR-013 文本冲突见 a1-F001）。
