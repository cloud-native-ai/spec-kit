# R4 Analysis Findings — worker r4-a2（plan ↔ contracts ↔ data-model ↔ research 一致性 / 协议语义闭集）

- **worker**: a2（r4-a2，repair-r3 之后复跑）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/plan.md`、`contracts/coordinate-grammar.contract.md`、`contracts/engine-interface.contract.md`、`contracts/declaration-and-wiring.contract.md`、`data-model.md`、`research.md`；135 基线 `shared/definitions/path-time-positioning-definitions.md` / `shared/declarations/facts/path-time-positioning.yaml` / `scripts/python/path-time-positioning.py`（只读对照）；权威参照：`.specify/constitution.md`、`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression}.md`、`brief-requirements.md`、`requirements.md`（FR/SC 权威）。
- **分析时点**: 2026-12-23（HEAD `adb5afccc`，repair-r3 之后）
- **扫描范围摘要（均以当前制品为准、只读实测）**:
  - 条款闭集：`clause_extract.py` 复算 3 份契约 `md-bold-closed` 16 + 21 + 15 = 52，ID 连续 C-01…C-52，零重复；逐条比对正文尾标与「可追溯性」表，0 处不一致；FR 并集 22/22（FR-001…FR-022）、SC 并集 10/10（SC-001…SC-010）。
  - R3 四区分独立核对：① 文本 3 部分（`file://` + filepath + hash）vs 结构化 2 键 `{filepath, hash}`（前缀由协议固定、不入键集）在 C-01/C-06/C-08/C-10/C-20、data-model E-01/E-06/V-07、research R-02/R-05、plan § Summary/T-002 与 requirements FR-005/FR-007 一致；`locator`/`prefix` 在全部位置均归未知键 exit 2（`format` 前缀级拒绝不可达，C-25）。② 动作面权限：`parse` 仅文本、`format` 仅结构化、`resolve` 二选一、`check` 仅文本多 `--locator`，在 C-12/C-18/C-19/C-20/C-22、data-model E-06/V-07、research R-01/R-02 一致。③ 三层声明事实校验：层 A1（`--action` 合法选项域硬编码、fact 加载前）、层 A2（schema/键集/类型 + 协议标量常量 `file://`/`@`/0/1/2）、层 B（四成员运行时词表只来自读取、无第二份硬编码运行时成员表），在 C-18/C-28/C-30、data-model I-12/V-18、research M-04/R-07、plan T-005/Constitution XIV/Complexity Tracking、requirements FR-013/SC-004 一致（含 T-005 expected_sacrifice 与 V-18 超集/子集表述一致）。④ 错误消息 taxonomy：C-25 的 25 条定位符模板与 research R-04 完全一致；C-19 的 24 条退出 2 模板与基线引擎 `_validate_matrix`/`_fail` 既有实现吻合；`missing scheme prefix 'file://'` 已限定文本动作且注明 format 不可达；`selector`/`unsupported temporal expression`/`non-canonical temporal component` 分工在 C-05/C-08/C-25 已落文（残留一处 `format` 词法非法 token 的模板归属歧义，见 F003）。⑤ Sweep：plan F-12 / research M-12/R-11 / `test-evidence/fact-impact-sweep.txt` F-12 三处读数一致（raw 56 = grammar 31 / engine 25；未被 F-1…F-11 命中 37 = grammar 22 / engine 15；唯一新增节点 `test_pin_audit_compatibility_unchanged` 已纳入）；按 sweep 文件复算 F-10/F-11 并集 = engine 215 / grammar 109 / init 2，与 plan.md:236 一致。
  - 9 类结果闭集与退出码 2>1>0：C-26（9 成员）、C-27（0/1/2 与 6 类退出 1）、C-38（fact 9 值）、data-model E-07/E-09、research R-04 一致；空 check 输入集 exit 2、无 `resolved` 在 C-27/V-17 一致。
  - 事实与登记：data-model E-07 `statement` 6 键、`canonical_form_tokens` 2 键（`scheme_prefix: "file://"` / `filepath_hash_separator: "@"`）、`exit_codes` 3 键、`consumers` 7 项（基线 yaml 实测 engine + 6 guards = 7）、`former_carriers: []` 与 C-38/C-30 A2 一致；`shared/declarations/contract.yaml` 实测 122 行，第 122 行 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`（唯一登记行），C-39 一致。
  - 基线实测（research M-01…M-16 抽查）：owner 209 行 / 46,813 字节（框架源与镜像一致）；fact 56 行 / 1,505 字节；engine 1,421 行 / 52,494 字节；`declaration_reader.py` 496 行；6 守卫行数 549/886/2098/359/705/238 全部吻合；16 接线源 grep 命中 16 条指针句 + `efficiency-model.md:225` 既有 git 用法（17 行），零旧格式字面量/零坐标锚点描述；`wiring` 测试钉值 `FEATURE_BASE=a7fce6aaf...`、`H2_DIGESTS`/`IMMUTABLE_OWNERS`/`INSTRUCTIONS_HASHES`/`AGENTS_DIGEST` 在位；3 个声明消费者守卫 `POST_135_FACT_KEYS`/`len(lines)==122`/contract 末行钉值在位；`framework-map.md:77-79` 与 `glossary.md:216` 为旧术语基线；`features.md` 130 数据行 / `Total Features: 130`，137 行 `Planned`、135/136 `Ready for Review`；137 详情 `Status: Planned`；`requirements.md` `**Input**` payload 实测 195 字符 / 423 UTF-8 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`（逐字节一致）。
  - 镜像义务 / EAS：`sync-mirrors.py --check` rc 0（shared 152 / scripts 146 等 6 组 byte-identical + projections ok）；`regen-command-copies.py --check` rc 0；plan Mirror Obligations 基线判据（编辑前 rc 0，无 NEW drift）与 4 源/4 镜像 + no-mirror 行完整；EAS 27 成员（10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target）与 `eas-snapshot-a7e29a69f.txt` 成员集合与顺序一致，`list_sha256` 复算 `a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1` 一致。
  - Q-01/Q-02 裁决落地：Q-01 的 CLI 旗标/结构化字段/输出 schema/错误模板在 R-01…R-04 与 C-18…C-25 落定；Q-02 的 16 接线源实测与两类集合在 R-08/M-06/C-47/Fact Impact Sweep 落定；Inherited Blockers 声明的 20 个依赖产物路径全部存在，6 处被引 verification 行号与状态字面量（partial/deferred_tasks）实测吻合；Execution Premises EP-001…EP-007 列集与状态域合规（EP-005 unverified 如披露）。
  - 数据模型不变量/校验规则与契约：I-01…I-13、V-01…V-20 与 C-01…C-52 逐项核对一致（例外见 F001/F006/F007）。
  - 发现分级：CRITICAL 0；HIGH 2（F001、F002）；MEDIUM 2（F003、F004）；LOW 5（F005…F009）。

---

### r4-a2-F001
- **Severity**: HIGH
- **Location**: `.specify/specs/137-file-spacetime-coordinate/data-model.md:47-53, 63-69`（E-04）；对照 `contracts/engine-interface.contract.md:24, 26`（C-23、C-24）与 `:6`（契约按引用纳入 data-model 实体验证规则）
- **Evidence**:
  - `data-model.md:47` 表头为 `**resolve 成功记录**`，`:53` 为 ``| `result` | enum（9） | `resolved` 或失败类别之一（E-09） |``；`:63` 表头为 `**check 逐项成功记录**`，`:69` 同为 ``| `result` | enum（9） | `resolved` 或失败类别之一（E-09） |``。
  - `contracts/engine-interface.contract.md:24` C-23：成功 `--format json` MUST 输出 `{schema_version:1, action:"resolve", result:"resolved", input_form:"text"|"structured", locator?(仅 text 输入), filepath, hash, commit, blob, workspace_observation, input_category}`；定位符失败为另一形状 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`（无 filepath/hash/commit/blob/workspace_observation/input_category）。
  - `contracts/engine-interface.contract.md:26` C-24：逐项成功 `{index, locator, result:"resolved", input_category, filepath, hash, commit, blob, workspace_observation}`；逐项失败 `{index, locator, result, message}`。
  - `data-model.md:77` 自述 check 逐项失败为 `{index, locator, result, message}`（C-24、C-29），进一步说明成功表不能承载失败类别。
  - `contracts/engine-interface.contract.md:6`：「实体验证规则见 `data-model.md` E-04…E-07 / V-07…V-20」——data-model 约束被契约按引用纳入规范面。
- **Description**: E-04 两张成功记录表的表头与字段集合都是成功形状（带 commit/blob/workspace_observation/input_category，无失败记录必需的 `message` 字段），但 `result` 约束写成 enum(9)「`resolved` 或失败类别之一（E-09）」。这与 C-23/C-24 的「成功记录 `result` 固定为 `"resolved"`、定位符失败为另一形状（带 `message`、不含 success-only 字段）」语义不一致；若据此编写 schema/守卫，会把失败结果类别放进无 `message`、带 commit/blob 的自相矛盾成功记录中。
- **Recommendation**: 将 E-04 两张成功表的 `result` 约束改为「固定为 `resolved`（失败记录形状见 C-23/C-24；失败项含 `message` 且不含 success-only 字段）」，把 9 值闭集的类型说明留给失败/通用 `result` 字段（引 C-26/E-09），并核对 V-11「字段按 E-04 固定键序」的引用保持自洽。

### r4-a2-F002
- **Severity**: HIGH
- **Location**: `contracts/engine-interface.contract.md:42`（C-32）vs `contracts/coordinate-grammar.contract.md:16, 28, 36`（C-03、C-09、C-13）与 `data-model.md:28`（E-02）
- **Evidence**:
  - `contracts/engine-interface.contract.md:42` C-32：「`路径与对象标识以规范小写形式输出，消息不含绝对路径/时间戳`」。
  - `contracts/coordinate-grammar.contract.md:16` C-03：「`MUST NOT 做大小写折叠或 Unicode 归一化。parse/format 的往返 MUST 原样保留 filepath 字面。`」；`:28` C-09：「`parse` 返回原样字面 `filepath` 与输入 `hash`」；`:36` C-13：「不做大小写或 Unicode 归一化、精确树匹配」；`data-model.md:28` E-02：「无大小写折叠/Unicode 归一化（C-03）」。
  - 全读域 grep `规范小写` 仅命中 `engine-interface.contract.md:42` 一处；输出契约中 `locator`/`filepath`/`hash` 均要求保真（C-21…C-24），仅 `commit`/`blob` 是 Git 小写对象 ID。
  - 基线 `requirements.md:175/195/196`（路径安全/FR-006/FR-007）同样明确不做大小写折叠、filepath 零转义原样往返。
- **Description**: C-32 的 MUST 句把「路径」与「对象标识」一并要求以「规范小写形式输出」，与 C-03/C-09/C-13 明文的「MUST NOT 大小写折叠 / 原样字面 filepath / 精确树匹配」直接冲突。混合大小写 filepath（如 `Src/App.py`）按 C-03/C-09 必须原样往返；若按 C-32 字面小写化输出将破坏 `parse(format(x)) == x` 与字面保真。对象标识（commit/blob）本来就是小写 hex，冲突点仅在把「路径」也纳入小写输出要求。
- **Recommendation**: 将 C-32 该分句限定到对象标识，例如「对象标识（commit/blob 等）以规范小写 hex 形式输出；filepath/locator/hash 按 C-03/C-09 原样保真输出；消息不含绝对路径/时间戳」，保持 C-32 其余确定性/环境无关语义与 traceability 不变。

### r4-a2-F003
- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:20`（C-05）、`:26`（C-08）；`data-model.md:173`（V-04）、`:175`（V-06）；`contracts/engine-interface.contract.md:28`（C-25）
- **Evidence**:
  - C-05（`coordinate-grammar.contract.md:20`）：「`<hash>` MUST 非空；MUST NOT 含 `:`、`#`、`{`、`}`、空白或控制字符；MUST NOT 为区间…相对表达式…reflog…」；「`<hash>` 位置含 `#` 或 `[` … MUST 判 `invalid-locator`（消息 `selector is not part of a file coordinate`…）；其余违反 MUST 判 `invalid-locator`（消息 `unsupported temporal expression`…）」。
  - C-08（`:26`）：「`format` MUST 拒绝缩写提交、可变 ref、大写/混合十六进制或 hash 含 `#`/`[` 等非法字符（含 selector 形态）→ `invalid-locator`（退出 1，消息 `non-canonical temporal component` / `selector is not part of a file coordinate`）」。
  - V-04（`data-model.md:173`）与 V-06（`:175`）都覆盖 `format` 结构化 `hash` 违反 C-05 词法（如 `{`/`}`、`:`、空白、控制字符）的输入，且未规定与 format canonical 校验的先后；C-25 同时列出三个 `invalid-locator` 消息模板。
  - 例：`format --structured '{"filepath":"src/app.py","hash":"HEAD@{1}"}'`（或 `a:b`、含空白/控制字符的 hash）既落入 C-05 的 `unsupported temporal expression`，也可能被 C-08 的「非规范/非法字符」读作 `non-canonical temporal component`；C-28 的固定判定顺序只写「语法与路径安全 → 仓库上下文与时间解析 → 路径存在与对象类型」，未点名 format 内 lexer 与 canonical 校验的先后。
- **Description**: 对 `format` 的结构化 `hash`，当输入违反 C-05 词法禁则但既不含 `#` 也不含 `[` 时，C-05 与 C-08 指向不同固定消息模板且无优先级/分层说明，守卫与实现可能各自选择不同文案（结果类别与退出码仍一致：`invalid-locator`、exit 1）。
- **Recommendation**: 在 C-08（或 C-28）显式钉住顺序：先执行 C-05 hash token 词法校验（`#`/`[` → `selector is not part of a file coordinate`；其他 C-05 非法 token → `unsupported temporal expression`，对四动作一致），再对通过词法的 token 执行 format 规范形校验（非完整小写 40/64 hex → `non-canonical temporal component`）；V-06 同步引用该顺序（并可补「含 `#`/`[` 取 selector 消息」）。

### r4-a2-F004
- **Severity**: MEDIUM
- **Location**: `contracts/declaration-and-wiring.contract.md:20`（C-42）、`:30`（C-47）；`plan.md:273`（F-3 coincidental）；`templates/commands/implement.md:54` 及现有 per-tool 副本
- **Evidence**:
  - C-42（`declaration-and-wiring.contract.md:20`）：「规范正文 MUST 使用首选术语，避免晦涩复合词作首选；旧名 `Path-Time Positioning（文件路径的时空定位）` MUST 仅作框架特性历史名与来源」；`requirements.md:192` FR-003 同旨。
  - C-47（`:30`）：16 个接线源「全部为仅含 owner 路径指针或「时间冻结引用」抽象概念的指针句，零旧格式字面量（`<commit>:<path>`、`#line=`、`#heading=`、`#symbol=`）与零锚点描述，故 MUST 保持原样不改（改动集合为 0）」。
  - 实测 `grep -rn "Path-Time Positioning (consumer side)"`：`templates/commands/implement.md:54` 的 bullet 标签 `- **Path-Time Positioning (consumer side)**:` 仍用旧复合术语；同一 bullet 存在于 4 个现有 per-tool 副本（`.claude/commands/speckit.implement.md`、`.opencode/command/speckit.implement.md`、`.qoder/commands/speckit.implement.md`、`.github/prompts/speckit.implement.prompt.md`）。该 bullet 正文仅指向 owner 路径与「时间冻结引用」。
  - `plan.md:273` F-3 把 `test_path_time_positioning_wiring.py:355,365` 对上述 bullet 前缀的断言列为 coincidental 并保留（保持通过）。
- **Description**: C-42/FR-003 要求规范正文使用首选术语、旧名仅作历史名与来源；C-47 决定 16 个既有接线源零改动，其中 `templates/commands/implement.md`（模板 + per-tool 副本）的产出面 bullet 标签仍以旧复合术语 `Path-Time Positioning (consumer side)` 命名该机制。C-47 的「仅含 owner 路径指针或抽象概念」实测描述未提及该旧术语标签，C-42 也未给出既有接线源标签的豁免，形成「首选术语规范」与「接线源零改动」间的未裁决张力（不影响协议行为；改动接线源会破坏 C-47 零改动集合与 wiring 守卫钉值）。
- **Recommendation**: 在 C-42 或 C-47 显式记录该分类/豁免（例如把既有接线源 bullet 的旧名标签按「框架特性历史名与来源」保留、不作首选坐标术语；或将其列为后续跨特性同步项并配 per-tool 再生成），避免两条款互斥解读；本特性保持 C-47 零改动即可。

### r4-a2-F005
- **Severity**: LOW
- **Location**: `requirements.md:191`（FR-002）、`:204`（FR-014）；对照 `contracts/declaration-and-wiring.contract.md:22`（C-43）、`research.md:26`（M-11）、`tests/contract/test_path_time_positioning_owner.py:85-90`
- **Evidence**:
  - FR-002（`requirements.md:191`）：「owner 文档 MUST 声明本特性（Feature 137）取代 Feature 135 的坐标协议定义」；FR-014（`:204`）：「owner 与 137 文档 MUST 声明 137 取代 135 的坐标协议定义」。
  - C-43（`declaration-and-wiring.contract.md:22`）：「该声明在 shipped 文本中 MUST 保持 client-neutral（不写字面 `Feature 137` / `Feature 135` / `.specify/specs/137-` / `.specify/features/137` 等模式…）」；research M-11 要求 owner 用 client-neutral 历史 slug 写法（如 `135-path-time-positioning`）。
  - 基线客户端中性守卫 `test_path_time_positioning_owner.py:85-90` 在 `shared/ skills/ templates/ docs/` 禁 `\bFeature\s+\d{3}\b`。
- **Description**: requirements 的两条 MUST 句字面写着 owner 文档声明「Feature 137 取代 Feature 135」，而 C-43/FR-019 与既有守卫禁止 shipped 文本出现 `Feature \d{3}` 字面。C-43 与 M-11 已给出正确解释（owner 用 client-neutral 历史 slug，Feature 编号只留在规格/feature 载体），但 FR-002/FR-014 的措辞本身可被字面误读为要求在 owner 写入 Feature 编号。
- **Recommendation**: 下一次 requirements 文本修订时把 FR-002/FR-014 的括注改为「以 client-neutral 历史 slug 声明（不写字面 Feature 编号）」，或在 C-43 保留该解释作为规范解读；实现按 C-43/M-11 执行。

### r4-a2-F006
- **Severity**: LOW
- **Location**: `data-model.md:28`（E-02 `value` 约束）；对照 `contracts/coordinate-grammar.contract.md:16`（C-03）、`requirements.md:195`（FR-006）、`data-model.md:37`（E-03）
- **Evidence**:
  - E-02 `data-model.md:28`：「零转义（`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]` 字面）」，未列 `{`/`}`。
  - C-03 `coordinate-grammar.contract.md:16`：「`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]`、`{`/`}` 均为普通字面字符」；FR-006 `requirements.md:195` 同样列 `{`/`}`（`file://a@{1}/b@<hash>` 合法）；E-03 `data-model.md:37` 也写「filepath 侧 `{`/`}` 为字面字符」。
- **Description**: data-model E-02 的示例性枚举遗漏 `{`/`}`，与 E-03 及 C-03/FR-006 的零转义闭集范围不一致（属举例括注而非第二值域，但实现/守卫对照易生歧义）。
- **Recommendation**: 在 E-02 的零转义括注中补入 `{`/`}`，与 C-03/FR-006 对齐。

### r4-a2-F007
- **Severity**: LOW
- **Location**: `data-model.md:141`（E-09 `not-a-git-repo` 行）、`:184`（V-15）；对照 `contracts/engine-interface.contract.md:38`（C-14）、`:48`（C-35）
- **Evidence**:
  - C-14 / C-35 触发条件为「不存在、非目录、非 Git 仓库或工作树子目录（非根）」。
  - E-09（`data-model.md:141`）写「非 Git/非根/子目录/不存在（结果信封）」；V-15（`:184`）写「非 Git / 不存在 / 非根子目录 → `not-a-git-repo`」；两处均漏「非目录」。
- **Description**: data-model 两处触发列表省略 C-14/C-35 明列的「非目录」（`--repo` 指向非目录文件）；不影响结果类别/退出码分类（仍 `not-a-git-repo` exit 2），但校验规则枚举不完整。
- **Recommendation**: E-09 与 V-15 的 `not-a-git-repo` 触发条件补「非目录」，与 C-14/C-35 对齐。

### r4-a2-F008
- **Severity**: LOW
- **Location**: `contracts/engine-interface.contract.md:14`（C-18）、`:16`（C-19）；对照基线 `scripts/python/path-time-positioning.py:248`
- **Evidence**:
  - C-18（`:14`）resolve「`--locator` 与 `--structured` 恰选其一（各 1 次）」。
  - C-19（`:16`）同时提供 `missing required option: --locator` 与 `missing required option: --structured` 两个模板，但未指明 resolve 两者都缺时使用哪一个。
  - 基线 `_validate_matrix`（`scripts/python/path-time-positioning.py:248`）在 `len(locators) + len(structured) == 0` 时抛 `missing required option: --locator`。
- **Description**: 退出 2 诊断要求固定模板，而 resolve 零输入这一非法参数组合在 C-19 有多个候选模板，契约未钉死唯一模板（基线实现隐式选定 `--locator`）。
- **Recommendation**: 在 C-19 模板说明（或 C-18 resolve 行）补一句：resolve 两者都缺时使用 `missing required option: --locator`（或单列该组合模板）。

### r4-a2-F009
- **Severity**: LOW
- **Location**: `contracts/engine-interface.contract.md:20`（C-21）、`:22`（C-22）、`:26`（C-24）
- **Evidence**:
  - C-21 结尾「成功不输出 `result` 字段；文本与 JSON 的 finding 集一致」；C-22 同句；C-24「文本与 JSON finding 集一致」。
  - 但输出契约规定 parse/resolve 的 text 成功行不含 `locator`（仅 JSON 含）、text 行不含 `schema_version`/`action`/`input_form`；check 的 text 逐项行也不含 `result` 字段名（以 `resolved` 位置呈现）。
- **Description**: 「finding 集一致」未定义；若按字面理解为输出字段集合一致，则与同一批条款定义的 text/JSON 固定行不成立（text 行有意省略 JSON 元字段与部分 locator）。该短语可能误导守卫断言字段集合相等。
- **Recommendation**: 明确「finding 集」指每条记录的结果/类别与关键值（filepath/hash/commit/blob/workspace_observation/input_category 等），schema_version/action/input_form 与 text 模式 locator 的省略不构成 finding 差异。

---

## 汇总

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | 未发现（无阻断正确性/安全/宪法 MUST 违反） |
| HIGH | 2 | r4-a2-F001（data-model E-04 成功记录 `result` 约束与 C-23/C-24 冲突）、r4-a2-F002（C-32「路径与对象标识以规范小写形式输出」与 C-03/C-09/C-13 字面保真/不做大小写折叠冲突） |
| MEDIUM | 2 | r4-a2-F003（`format` 词法非法 hash 的 `unsupported temporal expression` vs `non-canonical temporal component` 模板优先级未定）、r4-a2-F004（C-42 首选术语规范与 C-47 零改动接线源 `implement.md` 旧术语 bullet 标签的未裁决张力） |
| LOW | 5 | r4-a2-F005（FR-002/FR-014 Feature 编号措辞 vs C-43 client-neutral）、r4-a2-F006（E-02 零转义示例漏 `{`/`}`）、r4-a2-F007（E-09/V-15 漏「非目录」）、r4-a2-F008（resolve 零输入消息模板未钉死）、r4-a2-F009（「finding 集一致」措辞未定义） |

**零发现声明**：CRITICAL 类零发现；R3 的 5 条 HIGH 所涉四项区分（文本 3 部分 vs 结构化 2 键 / 各动作结构化面权限 / 层 A1+A2 vs 层 B / 错误消息 taxonomy）与 F-12 sweep 覆盖在当前制品中均已落地且内部自洽（除上述 F003 的 format 词法模板优先级歧义外无残留矛盾）；52 条款连续且可追溯性表与正文尾标一致（0 不一致），9 类结果闭集/退出码 2>1>0、fact 6 键/2 token 键、contract.yaml 122 行、data-model 不变量/校验规则（除 F001/F006/F007）、research Q-01/Q-02 落地、镜像义务与 EAS 27 成员均核对通过。
