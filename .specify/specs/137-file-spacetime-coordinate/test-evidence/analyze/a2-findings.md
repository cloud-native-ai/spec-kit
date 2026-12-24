# Analysis Findings — worker a2（plan ↔ contracts ↔ data-model ↔ research 一致性 / 协议语义闭集）

- **worker**: a2（只读分析，叶子；未派发、未写状态脊、未修改任何规格制品）
- **读域**: `plan.md`、`contracts/coordinate-grammar.contract.md`（C-01…C-16）、`contracts/engine-interface.contract.md`（C-17…C-37）、`contracts/declaration-and-wiring.contract.md`（C-38…C-52）、`data-model.md`、`research.md`；135 现状 owner/fact/engine 只读基线；权威参照 `.specify/constitution.md`（v1.23.0）、`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression}.md`、`shared/workflow/acceptance-hardening.md`、brief `brief-requirements.md`，并以 `requirements.md` 作对照（未读其他 worker 的 findings）。
- **分析时点**: 2026-12-23（UTC 2026-12-23T05:00Z 左右；worktree `137-file-spacetime-coordinate`）
- **扫描范围摘要**（均为只读复核读数）:
  - 3 份契约 `md-bold-closed`，条款 16+21+15=52，C-01…C-52 连续且每份 traceability 表逐条覆盖（`clause_extract.py` + 自检脚本）。
  - `data-model.md`：10 实体（E-01…E-10）、13 不变量（I-01…I-13）、20 校验规则（V-01…V-20）；与契约逐条对照。
  - 135 现状基线实测：owner 209 行 / 46,813 字节；fact 56 行 / 1,505 字节（statement 7 键含 `anchor_kinds`、11 类结果、6 token 键）；engine 1,421 行 / 52,494 字节；`shared/declarations/contract.yaml` 122 行，第 122 行即 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`；4 组触达镜像逐字节一致；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0。
  - 16 个既有接线源 grep 重测：16 条纯指针句，零旧格式字面量；3 个声明消费者守卫保持只钉登记键/122 行（实测命中行吻合 research M-05）。
  - `plan.md` EAS 27 成员与 `test-evidence/eas-snapshot-a7e29a69f.txt` 的 27 条成员清单逐条一致；`Mirror Obligations` 覆盖 4 个触达镜像对。
  - `requirements.md` **Input** payload 复算：195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，与 C-52/brief 一致。

---

### a2-F001

- **Severity**: HIGH
- **Location**: `contracts/coordinate-grammar.contract.md:14`（C-02）、`:16`（C-03）、`:20`（C-05）；`data-model.md:37`（E-03）、`:173`（V-04）；`research.md:58`（R-05）；`plan.md:120`（T-004 expected_sacrifice）；`requirements.md:176`（边缘情形）、`:195`（FR-006）
- **Evidence**:
  - C-02 规定剥离 `file://` 后**按最后一个 `@`** 切分 `<filepath>` / `<hash>`；C-03 规定 filepath 中 `@` 为字面字符、零转义；C-05 规定 `<hash>` MUST NOT 为 reflog 选择符（`@{...}`），其余违反判 `invalid-locator`（`unsupported temporal expression`）；E-03 / V-04 同样列出 reflog 拒绝。
  - 对文本输入 `file://src/app.py@HEAD@{1}` 按上述规则执行：切分点是 `HEAD` 后的最后一个 `@`，得到 filepath `src/app.py@HEAD`、hash `{1}`。`{1}` 非空、不含 `:`/`#`/空白/控制字符、不含 `..`/`~`/`^`/`?`/`*`/`[`/`]`/`\`/前导 `-`/斜杠边界/`.lock`，全部满足 C-05 的 hash 合法条件，故 `parse` 返回成功（`mutable-ref`），不会判 `invalid-locator`。
  - 只有结构化输入 `{"filepath":"src/app.py","hash":"HEAD@{1}"}` 能按 C-05 命中 `@{...}` 拒绝；文本定位符与结构化输入对同一语义 token 产生不对称结果，且文本侧 `@{...}` 的拒绝条款在 C-02/C-03 下不可达（hash 侧不可能含 `@`）。
  - `plan.md:120` T-004 expected_sacrifice 称「hash 侧若含 `@` 无法表达（自然判 `invalid-locator`）」，但同节 `plan.md:119` 自述 `file://a@b@c` 切分为 filepath `a@b` / hash `c`（合法 token 时往返一致）；即 hash 侧含 `@` 的输入会被重新切分为合法 filepath + 合法 hash，而非判 `invalid-locator`。
- **Description**: 协议语义闭集自相矛盾：last-`@` 切分 + filepath 字面 `@` 使文本形式的 `HEAD@{1}` / `@{u}` 根本无法落入 `<hash>` 位置；C-05 / FR-006 / 边缘情形 / V-04 / R-05 对文本 reflog 拒绝的要求与 C-02/C-03 不可同时满足。若实现按 C-05/守卫预期对文本 `file://...@HEAD@{1}` 判 `invalid-locator`，必须另行定义切分前的原始串规则，而这会与合法字面 filepath（如 `a@{1}/b@<full>`）的零转义承诺冲突，属于需要裁定的协议语义缺口。
- **Recommendation**: 在 requirements/契约层明确裁定：(a) 将 reflog 拒绝限定为结构化 `hash` token 的规则，并删除/改写 FR-006、C-05、V-04、R-05、T-004 中文本 hash 位置拒绝 reflog 的断言；或 (b) 若坚持文本 `HEAD@{1}` 必须拒绝，明确原始串优先检查 `@{`（并说明与 filepath 字面 `@`/`{`/`}` 零转义的边界，例如仅当 `@{...}` 位于最后一个 `@` 之后或含特定 Git revision 形态），同步更新契约、数据模型、plan T-004 与守卫夹具（正例 `file://a@{1}/b@<full>` / 反例 `file://src/app.py@HEAD@{1}`）。

### a2-F002

- **Severity**: HIGH
- **Location**: `contracts/declaration-and-wiring.contract.md:20`（C-42）、`:26`（C-45）；`shared/guidelines/bilingual-expression.md:48`、`:55`；`scripts/python/bilingual-expression-check.py:261-265`、`:349-351`；`.specify/glossary.md:216`；`requirements.md:209`（FR-019）、`:343`（SC-008）、`:370`（STR-007）、`:403`
- **Evidence**:
  - C-42 与 C-45 要求首选术语逐字为 `文件时空坐标（File Space-Time Coordinate）`（全角括号紧贴词条），并要求 glossary 既有词条原地更新为该字面；STR-007 与 brief/requirements 同形。
  - `shared/guidelines/bilingual-expression.md:48` 明确规定：「半角括号：括号宽度逐字为 `(` 与 `)`；全角 `（` `）` 紧贴词条即不合规」；`:55` 的形态判定正则 `[^\s()（）]+\([^()\n]+\)` 只接受半角括号。
  - 只读运行 `python3 -B scripts/python/bilingual-expression-check.py --action scan --path .specify/glossary.md --json`：对现有 line 216 `Path-Time Positioning（文件路径的时空定位）` 发出 `full-width-parens` error（同时还有其他历史行），rc=1；把该 S1 Canonical 行原地更新为 STR-007 仍会触发同一 `full-width-parens` 错误。
  - `requirements.md:209` FR-019 要求新写/修改规范性正文遵守 Bilingual Expression，SC-008 亦要求「新增规范正文遵守 Bilingual Expression」；同时 C-42/C-45 强制全角字面。
- **Description**: 需求/契约强制要求写入 Bilingual Expression owner 明文判为不合规的术语形态；实现后的 glossary Canonical（S1 覆盖定义面）与 owner 定义处若逐字使用 STR-007，将产生 `full-width-parens` finding，且无法同时满足「逐字 STR-007」与「Bilingual Expression 合规」两条 MUST。该冲突源自 brief 的中文全角标点与 guideline 半角规则不一致，不是单纯风格问题（涉及 STR-007 共享字面量与 SC-008/FR-019 验收）。
- **Recommendation**: 在 requirements 阶段按 `bilingual-expression.md` C-03 的 Shared Strings 维护协议裁定并统一更新：要么将 STR-007 规范为半角 `文件时空坐标(File Space-Time Coordinate)` 并同步 brief 派生的 requirements/contracts/data-model/plan/feature-ref/tasks 与 owner/glossary；要么若确需全角，显式修订 bilingual-expression owner（唯一形态规则/检查器/豁免面）并在本规格记录裁定，禁止在实现时静默违反其一。

### a2-F003

- **Severity**: MEDIUM
- **Location**: `requirements.md:121`（US3 场景 3）、`:196`（FR-007）、`:338`（SC-003）；`contracts/engine-interface.contract.md:14`（C-18）、`:22`（C-22）；`contracts/coordinate-grammar.contract.md:26`（C-08）
- **Evidence**:
  - FR-007 明确要求 `format` 「拒绝...缺失 [[STR-004]] 前缀...→ [[STR-006]]（exit 1）」；SC-003 复述「`format` ... 拒绝...缺 [[STR-004]]」；US3 场景 3 把「缺失 [[STR-004]] 前缀」列为 format 的拒绝输入并要求 `invalid-locator` exit 1。
  - C-18 选项矩阵规定 `format` 恰需 1 个 `--structured`，禁止 `--locator`/`--repo`；C-08 明确「`format` 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（C-01、C-06）」；C-19 对 format 携带 `--locator` 的模板是 `option --locator is not allowed for action format`（usage exit 2）。
  - 因而 format 不存在可承载「缺失 `file://` 前缀」的输入通道；若输入 `parse` 之外的文本定位符给 format，按 C-18/C-19 是 usage exit 2，不可能得到 FR-007/SC-003 要求的 `invalid-locator` exit 1。`test-evidence/plan-audit.md` B9 只修了 C-08，未回写 requirements FR-007/SC-003/US3。
- **Description**: requirement 与 contract 语义漂移：FR-007/SC-003/US3 的 format 前缀拒绝条款与 C-08/C-18/C-22 的「format 仅结构化 `{filepath, hash}`、无前缀分量」设计不一致，验收追踪（SC-003 声明 format 拒绝缺前缀）无法按字面执行。
- **Recommendation**: 二选一并同步所有面：把 FR-007/SC-003/US3 的 format 条款改为「`filepath` 不含协议前缀分量；前缀仅属文本定位符（C-01/C-06）；向 format 传入 `--locator` 属 usage 错误 exit 2」；或若希望 format 支持文本输入，则修改 C-18 矩阵/输出 schema/消息模板并补 FR 依据。保持 plan/data-model/contracts 同步。

### a2-F004

- **Severity**: MEDIUM
- **Location**: `contracts/engine-interface.contract.md:42`（C-32）；`contracts/coordinate-grammar.contract.md:16`（C-03）、`:28`（C-09）、`:34`（C-12）；`data-model.md:28`（E-02）、`:156`（I-03）、`:161`（I-08）
- **Evidence**:
  - C-32 写「路径与对象标识以规范小写形式输出，消息不含绝对路径/时间戳」。
  - C-03 要求「MUST NOT 做大小写折叠或 Unicode 归一化。`parse`/`format` 的往返 MUST 原样保留 filepath 字面」；C-09 规定 `parse` 返回原样字面 filepath；C-12/C-23 要求输出「原 filepath」；E-02 再次声明无大小写折叠。
  - 一个合法坐标如 `file://src/App.PY@<full>` 或含大写/Unicode 的 filepath 必须逐字回显；若按 C-32 的「路径...规范小写」实现会把 filepath 小写化，破坏 C-03/C-09/C-12 与 `parse(format(x)) == x`。
- **Description**: 输出大小写规则表述歧义/冲突：「路径」可被读作包含 filepath；协议中仅 commit/blob/hash 对象标识具有规范小写形态，filepath 是大小写敏感的字面路径，不得折叠。该句按字面会与零转义/原样往返不变量矛盾。
- **Recommendation**: 将 C-32 改为「commit/blob/hash 等对象标识以规范小写形式输出；filepath 按原样字面输出、不做大小写折叠或 Unicode 归一化」，并在守卫加入大写/Unicode filepath 的解析-输出逐字节保留夹具（同时保留消息无绝对路径/时间戳要求）。

### a2-F005

- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:22`（C-06）、`:26`（C-08）、`:30`（C-10）；`requirements.md:194`（FR-005）、`:195`（FR-006）、`:196`（FR-007）；`data-model.md:13`（E-01）、`:22`、`:92-99`（E-06）；`contracts/engine-interface.contract.md:18`（C-20）
- **Evidence**:
  - C-06/FR-005 称「坐标文本语法与结构化模型 MUST 恰含三部分——协议前缀 `file://`、仓库根相对 filepath、Git 版本标识 hash」；FR-006 也列三部分。
  - C-10/C-20/E-06 规定 `--structured` 的键集 MUST 恰为 `{filepath, hash}`（两键均为必填字符串），未知键（含 `anchor`/`selector`/`content_identity`）判畸形 exit 2；C-08 明确「`format` 的结构化输入不含协议前缀分量」；E-01 将坐标实体描述为三部分，E-06 结构化输入仅两字段。
- **Description**: 「结构化模型恰含三部分（含协议前缀）」与「结构化输入键集恰为 `{filepath, hash}`（无前缀字段）」存在字面矛盾/欠指定：协议前缀在结构化形态中应是固定常量（`canonical_form_tokens.scheme_prefix`）而非 JSON 字段，但 C-06/FR-005 未说明，容易被实现为要求第三个 prefix 字段，从而触发未知键 exit 2 或与 `{filepath, hash}` 闭集冲突。
- **Recommendation**: 在 C-06/FR-005/E-01 明确区分：文本形态恰含三部分（前缀字面 + filepath + hash）；结构化形态以 `{filepath, hash}` 两键承载，协议前缀由固定常量隐含、不作为 JSON 键、不构成可接受输入字段；或调整措辞为「概念三部分、结构化两键 + 固定前缀」。

### a2-F006

- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:38`（C-14）；`contracts/engine-interface.contract.md:38`（C-30）；`data-model.md:31`（E-02 注）、`:189`（V-20）；`scripts/python/path-time-positioning.py:310-314`、`:383-393`
- **Evidence**:
  - C-14：「仓库上下文 MUST 只由显式 `--repo PATH` 提供；... 引擎 MUST NOT 从自身路径或 `.specify/` 祖先搜索自定位」。
  - C-30：引擎每次动作前 MUST「经 `scripts/python/declaration_reader.py` 从引擎所属仓库解析并加载事实 `path-time-positioning`（绝不从目标 `--repo` 加载）」。
  - 135 现状 engine 的 `_engine_repo()`（lines 310-314）调用 `declaration_reader.find_repo(_ENGINE_HOME)` 做祖先解析，`_require_fact()`（lines 383-393）用该路径 `load_fact`；M-04 明确 137 沿用该骨架。
- **Description**: C-14 的「不得从自身路径或 `.specify/` 祖先搜索自定位」未限定为**目标仓库上下文**，而 C-30 要求从引擎所属仓库加载事实，基线实现正是从引擎位置祖先查找事实仓库；两条按字面形成矛盾，实现者可能被指违反 C-14 或被迫破坏 C-30。
- **Recommendation**: 在 C-14/E-02/V-20 明确禁止的是**目标 `--repo` 仓库上下文**的自身路径/祖先自定位；同时明确 C-30 的「引擎所属仓库」经 `declaration_reader.find_repo(引擎路径)` 解析、仅用于加载声明事实，绝不替代 `--repo` 解析目标提交树；实现守卫分别断言目标仓库不可被祖先搜索、事实仓库来自引擎归属仓库。

### a2-F007

- **Severity**: MEDIUM
- **Location**: `contracts/declaration-and-wiring.contract.md:24`（C-44）、`:34`（C-49）；`data-model.md:128`（E-08）；`plan.md:336`（F-9 expected re-pin）；`research.md:78`（R-10）；`tests/contract/test_path_time_positioning_owner.py:213`、`:412`（现钉精确 13 行）
- **Evidence**:
  - C-44：owner 相邻概念边界表「MUST 保留并更新为**至少 14 行**、覆盖 requirements `### 相邻概念边界判定` 的全部行类」。
  - E-08 写「含 14 行相邻概念边界表与 14 行框架面采用分类表（C-44）」；C-49 写守卫覆盖「11 章、**14 行边界表**、14 行采用表」；R-10 同；plan F-9 的 expected re-pin 为 `assert len(rows) == 14` 并重命名 `test_adjacent_concept_boundary_table_14_rows`。
  - requirements 当前展开表恰 14 行（lines 218-231）；基线 owner 守卫已用 `len(rows) == 13` 精确钉值。
- **Description**: 契约允许「至少 14 行」，而守卫重编方案/模型/plan 全部精确钉 14 行；若 owner 增加第 15 行（满足 C-44）会令 C-49 守卫失败，行数口径不一致。
- **Recommendation**: 统一口径：若边界表应等价映射 requirements 14 行类，C-44/E-08/C-49/R-10/F-9 均改为「恰 14 行」；若希望允许扩展，则守卫改为 `>= 14` 且断言 14 个必需行类存在（不钉总数）；二者选一并在契约、data-model、plan、research 同步。

### a2-F008

- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:14`（C-02）、`:18`（C-04）、`:26`（C-08）、`:30`（C-10）、`:34`（C-12）；`contracts/engine-interface.contract.md:28`（C-25）；`data-model.md:171-177`（V-02…V-08）
- **Evidence**:
  - C-25 要求失败 `message` MUST 取固定模板之一；C-04 的路径安全规则相互重叠但未给检查顺序：`./x` 同时满足 `leading './'` 与 `'.' segment`；`a/` 同时满足 `trailing slash` 与（按空段定义）`empty path segment`；NUL（`ord 0x00 < 0x20`）同时落入 `NUL character in path` 与 `control character in path`；基线 `_check_path_safety`（lines 420-443）实际顺序为 absolute → leading ./ → '.' → '..' → trailing slash → empty segment → backslash → NUL → control，但契约未固定该顺序。
  - `file://@`（C-02 例）两侧均为空，缺少 `empty filepath component` 与 `empty hash component` 的优先顺序；C-08/C-10 规定结构化空 filepath/空 hash → `invalid-locator`，但未说明取 `empty filepath component`/`empty hash component` 还是 `non-canonical temporal component`。
  - C-08 说 format 对 hash 含 `#`/`[` 等非法字符用 `non-canonical temporal component` / `selector is not part of a file coordinate`；C-05/C-25 又把非 `#`/`[` 的非法 token（如 `~`/`]`/`:`）归 `unsupported temporal expression`，format 遇到 `hash="a~b"` 时模板归属不明；C-25 的「模板之一」也不足以让精确字符串守卫唯一。
- **Description**: 定位符失败消息的优先级/归属未完全确定，存在多组重叠违规或 format 专属拒绝的消息歧义；实现虽可任意选模板满足「属于闭集」，但按 C-49 重编的精确消息守卫可能无从唯一推导，易产生实现与守卫对模板的分叉。
- **Recommendation**: 在 C-04/C-05/C-08/C-10/C-25 增加确定性检查顺序与消息映射（如沿用 135 基线 `_check_path_safety` 顺序；明确 `file://@` 先判 empty filepath 或 empty hash；明确结构化空字段与 format 非法 hash 字符的模板映射），或把守卫断言放宽为「result 类别 + 模板属于 C-25 固定集合」并保留代表性精确样例外。

### a2-F009

- **Severity**: LOW
- **Location**: `contracts/declaration-and-wiring.contract.md:34`（C-49）；`requirements.md:207`（FR-017）；`plan.md:245`、`:258`、`:260`（F-1/F-2 expected re-pin）；`research.md:78`（R-10）
- **Evidence**:
  - C-49 要求 6 守卫「原地更新（不新建第二套守卫、**不删除/跳过/放宽既有断言**）」；FR-017 写「既有断言 MUST 更新而非删除/跳过/放宽」。
  - plan F-1 expected re-pin（`plan.md:245`）写「删除 `anchor/content-mismatch` 模板断言并改写为 selector/结构化未知键拒绝」；F-2（`:258`、`:260`）写旧格式/selector 断言改为新协议断言，anchor 专测节点改写（标注「不删除」）。基线存在 `test_closed_result_label_emission_eleven_categories`、`test_oversized_line_anchor_is_anchor_unresolvable`、`test_line_anchor_resolution_semantics` 等锚点专属断言，其旧断言文本必须被替换而非保留。
- **Description**: 字面措辞矛盾：「不删除既有断言」与 plan 的「删除 anchor/content-mismatch 模板断言」/替换锚点断言冲突；真实意图应是保留测试节点与覆盖、原地改写为等价新协议断言，而非保留过时断言文本。若评审按字面校验可能误判守卫重编违规。
- **Recommendation**: 将 C-49/FR-017/R-10 改为「既有守卫测试节点原地改写（不删除测试节点/不跳过/不降低覆盖与严格度）；已移除维度（anchor/content_identity/旧格式）的过时断言由对应新协议正反断言替换」；同步 plan F-1/F-2 的「删除断言」措辞为「替换」。

### a2-F010

- **Severity**: LOW
- **Location**: `data-model.md:137`（E-09）、`:53`/`:69`（E-04）、`:37`（E-03）
- **Evidence**:
  - E-09 `revision-unresolvable` 触发列只列「完整 ID 长度不符对象格式/缩写歧义/非 commit/annotated tag 剥离失败」，漏掉 C-15（`coordinate-grammar.contract.md:40`）与 V-12（`data-model.md:181`）均包含的「ref 不存在」。
  - E-04 的「check 逐项成功记录」表把 `result` 描述为「enum（9）`resolved` 或失败类别之一（E-09）」，而 C-24 逐项失败形状是 `{index, locator, result, message}`（无 input_category/filepath/hash/commit/blob/workspace_observation），成功记录 `result` 恒为 `resolved`；表标题与取值描述不一致。
  - E-03 备注「`@` 不被本层禁止（只有切分点之前的文件路径侧含 `@`）」对文本切分成立，但对结构化 `hash` token 不成立（结构化字符串可含 `@`，例如 `HEAD@{1}` 将命中 reflog 拒绝；其余含 `@` token 仍需按 C-05 判定）。
- **Description**: data-model 与 contracts 的次要文字/遗漏漂移，不改变主闭集但会降低验证模型精确性（尤其 ref 缺失未入 E-09 触发表）。
- **Recommendation**: E-09 补「ref 不存在」；E-04 明确成功记录 `result="resolved"`、失败记录另按 C-24 形状；E-03 区分「文本切分后 hash 侧不含 `@`」与「结构化 hash 字符串按 C-05 规则处理」。

---

## 汇总

- **严重度计数**: CRITICAL 0 / HIGH 2（a2-F001, a2-F002）/ MEDIUM 6（a2-F003, a2-F004, a2-F005, a2-F006, a2-F007, a2-F008）/ LOW 2（a2-F009, a2-F010）/ **合计 10**.
- **零发现声明（按检查类）**:
  - **52 条款连续/无编号缺漏/可追溯表**: 零发现——16+21+15=52、C-01…C-52 连续、traceability 每行齐备（`clause_extract.py` 及自检脚本复核）。
  - **声明事实 6 键 / canonical_form_tokens 2 键 / contract.yaml 122 行**: 零发现——C-30/C-38/E-07/I-12 与 plan/data-model 对齐；实测 `shared/declarations/contract.yaml` 122 行且第 122 行登记原样；现状 fact 56 行 7 键（含 `anchor_kinds`）与 research M-03 吻合。
  - **镜像义务与基线**: 零发现——plan Mirror Obligations 覆盖 4 个触达镜像对且基线实测 rc 0；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0、四组触达文件 `cmp` 0。
  - **EAS 完整性**: 零发现——plan EAS 27 成员（10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target）与 snapshot 27 成员逐条一致；`Omitted standard members: none`；6 个 Fact Impact Sweep affected 测试均入 pinned-test；`feature-ref/overlap` 相关数值与 plan 摘要一致（未在本次读域外深挖）。
  - **9 类结果闭集 / 退出码 2>1>0 / 工作区观察四值 / 时间三类 / 声明事实断言**: 零发现——C-07/C-16/C-26/C-27/C-38、E-05/E-07/E-09、V-10…V-20、research R-04/R-06/R-07 与 plan 一致（除 a2-F010 所列 E-09 单个触发项文字遗漏）。
  - **research Q-01/Q-02 裁决**: 核心 CLI 矩阵/结构化键集/输出 schema/错误模板/退出码/文法/时间/仓库/工作区/事实/接线最小集均已在 contracts/data-model 落地；已记录问题见 a2-F001/F003/F004/F005/F006/F008（均属落地表述冲突或欠指定，非裁决整体缺失）。
  - **135 现状基线读数与 16 接线源/EAS/镜像**: 上述实测均与 research M-01…M-16、plan F-1…F-9 记录的基线读数吻合；16 接线源重测 16 条纯指针、零旧格式字面量。
- **可接受设计选择（非缺陷，未列为 finding）**:
  - contracts/data-model 作为 dated 设计记录复述闭集成员并声明以 [[STR-002]]/[[STR-001]] 为唯一值域 owner（面向实现与守卫的可判定断言），不视为 One Source of Truth 违规；实现产物 owner/fact/engine 仍以 owner/fact 为唯一声明。
  - 16 接线源中 `templates/commands/implement.md:54` 等仍使用历史特性名 `Path-Time Positioning (consumer side)` 标签：FR-015/C-47 的实测判据只把「旧格式字面量/锚点描述」列为需改项，故按现有裁决零改动属可接受选择；若未来要求术语全量统一，需另立变更。
  - 135/136 历史 spec/feature 载体只读不改、plan 阶段 docs-only（E3 `not-run-docs-only`）与不运行测试套件：与 requirements FR-017/FR-018/FR-020 及 136 效率纪律一致。
  - 结构化/文本 action 的 `--format` 名称与 action 同名、`--version`/`--help` 继承 135 基线：C-18/C-33 已显式固定，属复用-first 设计。

ANOMALY: 未发现异常
