# Analyze Findings — r2-a2（Feature 137 repair-r1 后全量复跑）

- **Worker**: a2（plan ↔ contracts ↔ data-model ↔ research 一致性 / 协议语义闭集）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/plan.md`、`contracts/coordinate-grammar.contract.md`（C-01…C-16）、`contracts/engine-interface.contract.md`（C-17…C-37）、`contracts/declaration-and-wiring.contract.md`（C-38…C-52）、`data-model.md`、`research.md`；135 现状 owner/fact/engine（只读对照基线）；权威参照：`.specify/constitution.md`（v1.23.0，26 原则）、`.specify/shared/workflow/acceptance-hardening.md`、`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression}.md`、brief `brief-requirements.md`；为核对条款追溯与证据表述，只读查阅了 requirements.md 的 FR/SC/Clarifications/Shared Strings 与 6 个既有守卫测试中被 plan 引用的钉值（未读其他 worker findings，未修改任何规格制品）。
- **分析时点**: 2026-12-23（HEAD `c37ec947a`，repair-r1 之后）
- **扫描范围摘要**（只读命令读数）:
  - `python3 .specify/scripts/python/clause_extract.py contracts/*.contract.md` → `md-bold-closed`，16 / 21 / 15，合计 52 unique，C-01…C-52 连续无重复；脚本复核每条 clause 的 FR/SC 括号与追溯表行逐条一致。
  - `python3 scripts/python/sync-mirrors.py --check` → rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 146 / shared 152 byte-identical + 6 projection ok），与 research M-02 / plan Mirror Obligations 基线一致。
  - EAS 机械比对：plan § Expected Artifact Set 27 数据行 = `test-evidence/eas-snapshot-a7e29a69f.txt` 27 成员（含顺序），`list_sha256` 重算 = `a7e29a69f1e571a14f943d6ed210be3eb6c6a65479d0c18dc664c44702e66bc1`；分类 10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target。
  - Inherited Blockers：10 个声明依赖的 artifact 路径全部存在；14 行处置行与三源抽取（135/132/058/123/124 status partial + 058 deferred + 038 `deferred_tasks=none` 字面量）逐条对应；10 个详情 `## Deferred` 为空。
  - Fact Impact Sweep F-1…F-9 命中计数复算 = 65 / 81 / 11 / 18 / 47 / 38 / 0 / 5 / 7，与 plan 声明完全一致；`fact-impact-sweep.txt` 含 F-1…F-9 全节。
  - 旧闭集/旧 token 残留扫描（`anchor_kinds|anchor-unresolvable|content-mismatch|escape_*|temporal_path_separator|anchor_lead`）：读域命中 47 处，逐条核对均为「移除/不得残留/现状 135 基线/测试重钉说明」，无第二值域表残留。
  - STR-007 术语括号：读域内 `文件时空坐标(File Space-Time Coordinate)` 全为半角（contract 2 + plan 5）；仅 Feature Name/标题保留 `File Space-Time Coordinate（文件时空坐标）` 全角形态（与 SC-010 Feature Name 登记一致，非术语字面量，视为可接受设计选择）。
  - 交叉引用完整性：读域引用的 E-01…E-10 / I-01…I-13 / V-01…V-20 / M-01…M-16 / R-01…R-12 / T-001…T-005 / EP-001…EP-007 / C-01…C-52 全部有定义，无悬空 ID。
- **repair-r1 在本读域的闭合复核**:
  - 全角术语括号（STR-007 相关）已闭合（见上）；
  - 文本 reflog 拒绝已闭合：C-02 / C-05 / E-03 / V-04 / R-05 / FR-006 / Clarifications / A-05 / A-06 一致给出「`file://src/app.py@HEAD@{1}` 末位切分得 hash `{1}`，与结构化 `HEAD@{1}` 对称判 `invalid-locator`（`unsupported temporal expression`）」，`file://a@{1}/b@<full40>` filepath 侧 `{`/`}` 合法；但零转义字符枚举仍有遗漏（见 F004）；
  - 值域副本（T-005）已按「fact 单一真源、无第二份硬编码值域副本」改写，但 C-30 的精确值校验与 research M-04 的「沿用同一骨架，替换闭集」仍留语义张力（见 F002）；
  - 其他 repair 项（baseline 槽位、RS joint acceptance、close-out 顺序等）位于 requirements/tasks/verification 等非本 worker 读域，本报告未核。

---

### r2-a2-F001

- **Severity**: HIGH
- **Location**: `requirements.md:196`（FR-007）、`requirements.md:197`（FR-008）、`requirements.md:121`（US3 场景 3）；对照 `contracts/coordinate-grammar.contract.md:26`（C-08）、`contracts/engine-interface.contract.md:14`（C-18）、`:16`（C-19）、`:18`（C-20）
- **Evidence**:
  - FR-007: "`format` MUST … 拒绝缩写提交、可变 ref、大写/混合大小写十六进制、**缺失 [[STR-004]] 前缀**与 hash 含 `#`/`[` 等非法字符（含 selector 形态）→ [[STR-006]]（exit 1）"。
  - FR-008: "**`format` 的输入若缺 [[STR-004]] 前缀**或 hash 含 `#` 等非法字符（含 selector 形态）MUST 同样判 [[STR-006]]（exit 1）"。
  - US3 场景 3: "若为缩写提交、可变 ref、大写/混合十六进制、**缺失 [[STR-004]] 前缀**，或 hash 含 `#`/`[` 等非法字符（含 selector 形态），**Then** 判 [[STR-006]]（exit 1）"。
  - C-08: "`format` MUST 只接受规范结构化值 `{filepath, hash}` … **`format` 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（C-01、C-06）**。"
  - C-18: "`format` 恰 1 个 `--structured`、禁止 `--locator`/`--repo`"；C-19 模板包含 `option --locator is not allowed for action format`；C-10/C-20 规定未知键（如 `locator`/`prefix`）属畸形结构化输入退出 2。
- **Description**: 语义冲突。requirements 三处要求 `format` 对「缺失 `file://` 前缀」判 `invalid-locator` 且 exit 1；但按契约 C-08/C-18/C-10/C-20，`format` 没有文本输入面（只接受 `{filepath, hash}` 结构化对象，`--locator` 被矩阵拒绝），结构化输入不存在「前缀分量」，任何企图携带前缀/文本键的输入只会得到用法错误或畸形结构化输入（均 exit 2，而非 exit 1 `invalid-locator`）。因此 FR-007/FR-008/US3 场景 3 的该分支在当前契约下不可达且自相矛盾；按 FR 编写守卫会与 C-08/C-18 冲突。
- **Recommendation**: 二选一并全制品对齐：(a) 修订 FR-007/FR-008/US3 场景 3（及 SC-003 相关表述），将「缺失 `file://` 前缀」拒绝明确归属文本定位符动作（`parse`/`resolve`/`check`，C-01/C-06），`format` 仅保留结构化 `{filepath, hash}` 的 C-08 拒绝面，携带 `locator`/`prefix` 等键按 C-10/C-20 畸形输入退出 2；或 (b) 若确实需要 `format` 文本输入面，则须改写 C-08/C-18/C-19 的输入矩阵与诊断模板。当前 C-08 已有明确裁定句，建议按 (a) 回修 requirements。

### r2-a2-F002

- **Severity**: HIGH
- **Location**: `contracts/engine-interface.contract.md:38`（C-30）；`plan.md:123-132`（T-005）；`requirements.md:203`（FR-013）、`:339`（SC-004）；`research.md:17`（M-04）；`data-model.md:165`（I-12）
- **Evidence**:
  - C-30 同一句同时要求："校验 … `canonical_form_tokens` 恰 2 键（`scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`）、`exit_codes` 三键（`ok: 0`/`locator-failure: 1`/`input-error: 2`）" 且 "发射与断言所用成员词表 MUST 来自该读取结果，**引擎代码 MUST NOT 硬编码第二份对外值域副本**"。
  - plan T-005 decision: "发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本"；antithesis 把 "`canonical_form_tokens` 2 键、`exit_codes` 3 键" 明列为被拒绝的「硬编码最小发射条件表」组成部分；discriminating_evidence 要求检视源码「是否持有与事实并行的 6 值域硬编码成员表并执行集合相等断言」，选定方案应为「无第二份硬编码成员表」。
  - FR-013: "该事实缺失、损坏或**结构/键集不合** … 退出 2"、"引擎代码 MUST NOT 硬编码第二份对外值域副本"；SC-004: "无第二份硬编码值域副本"。
  - research M-04（135 现状测量后接续句）: "`_require_fact` 经 `declaration_reader.load_fact` … 与 `STATEMENT_KEYS`/`STATEMENT_LISTS`/`CANONICAL_FORM_TOKENS`/`EXIT_CODES_FACT` 做集合与键集合相等断言 … **137 沿用同一骨架，替换闭集、语法、字段名与消息模板**"。
- **Description**: T-005 的核心裁决（fact 为唯一真源、引擎不持第二份对外值域副本）与 C-30 的「精确值校验」及 M-04 的「沿用同一骨架、替换闭集」互相矛盾：要在代码中校验 `canonical_form_tokens` 的两组 key-value（`"file://"`/`"@"`）与 `exit_codes` 的三组 key-value（0/1/2）相等，就必须在引擎中硬编码这两个域的期望值，正是 T-005 反题与 discriminating_evidence 所排除的「与事实并行的硬编码成员表 + 相等断言」；而 M-04 的「沿用同一骨架，替换闭集」按字面即保留 135 的硬编码 `STATEMENT_KEYS`/`STATEMENT_LISTS` 常量表（仅替换内容），由 SC-004/FR-017 的「无第二份硬编码值域副本」守卫扫描源码时会与 C-30 冲突。该张力位于 SC-004 事实启动断言与宪法 XIV 的核心设计点，须在 implement 前澄清。
- **Recommendation**: 在 C-30 / T-005 / FR-013 / SC-004 中显式分层并统一：(1) 允许的 schema 校验面（顶层/statement 键集、类型/结构、mapping 的键名集合）可硬编码为 schema 常量；(2) 四个列表值域（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`）的成员词表 MUST 只来自 fact 读取结果，不得在引擎中保留第二份成员表；(3) 对 `canonical_form_tokens`/`exit_codes` 明确选择：要么声明其为固定协议 schema 常量（显式豁免「第二份值域副本」禁令，并说明为何不属于成员词表），要么只校验键名/类型而由读取结果驱动发射、并把「损坏」的判定限定为结构/键集失配。同步修订 research M-04 的「替换闭集」措辞为「沿用 CLI/IO 骨架；`_require_fact` 改为结构/键集校验 + 读取所得值域作为唯一发射词汇」。

### r2-a2-F003

- **Severity**: HIGH
- **Location**: `plan.md:234-262`（§ Fact Impact Sweep F-1/F-2 及 header 第 236 行）、`plan.md:327-339`（F-9 仅覆盖 owner 侧）；对照 `tests/contract/test_path_time_positioning_engine.py:336,400,454,471,481,488,501,1483,1500,1580,1619,1655,1702,2085`、`tests/contract/test_path_time_positioning_grammar.py:223,231,235,257-263,347,392`、`tests/integration/test_path_time_positioning_init.py:151`
- **Evidence**:
  - plan 236: "hits — `affected: 6` 个既有测试文件 … 其 affected 节点逐条见下（F-1…F-9）；其余命中全部 `coincidental` 或零命中"；F-2 258 行称 engine.py 仅 21 行 affected，节点清单仅 9 个；F-2 259 行称 grammar.py 53 行、8 个节点；F-2 全节未列 `tests/integration/test_path_time_positioning_init.py`。
  - 实际旧协议 fixtures（不匹配所设字面量 pattern，故未被 F-1/F-2 捕获）：
    - 引擎测试含旧结构化键：`grep -c '["\x27]temporal["\x27]'` = 50 行、`["\x27]path["\x27]` = 55 行（例：`:1580` `_resolve(repo, structured={"temporal": "HEAD", "path": "src/app.py"})`；`:481-482,518` 断言旧输出键集 `"temporal_input","path","anchor"`）；含 `:src/` 的行 120 行（例：`:1483` `_resolve(repo, locator=f"{token}:src/app.py")`；`:2085` `_parse("@:src/app.py")`）。
    - 文法测试含旧结构化断言 27 行 `"temporal"` / 40 行 `"path"`（例：`:231` `payload["path"]`、`:232` `payload["anchor"]`）、19 行 `:src/`（例：`:223` `_parse(f"{FULL40}:src/app.py")`；`:347` `test_path_safety_rejections`、`:392` `test_time_variant_classification_and_rejected_expressions` 两个节点不在 F-1/F-2 节点清单中）。
    - init 测试 `:151` 使用 `"--locator", f"{FULL40}:src/app.py"`，不在 F-2 hit/affected 列表（F-3/F-4 只列该文件 lines 1,105,110,144,145）。
  - 新协议下这些节点会改变或失败（如 `{"temporal","path"}` 在 C-10/C-20 下是未知键 → 退出 2；`f"{c1}:src/app.py"` 缺 `file://` → `invalid-locator`；`@:src/app.py` 在 137 下的期望类别/消息需按 C-05/E-03 重裁），但 plan 的 affected 节点清单均未点名 `test_workspace_observation_four_values`、`test_time_normalization_and_object_type_fixtures`、`test_explicit_repo_nested_worktree_bare_shallow`、`test_repository_discovery_and_environment_results`、`test_no_state_explicit_invocation`、`test_bare_at_rejected_as_unsupported_temporal`、`test_single_entry_four_actions`、`test_cli_flags_option_matrix_help_version_unknown_option`、`test_path_safety_rejections`、`test_time_variant_classification_and_rejected_expressions` 等；plan 中不存在对旧结构化字段名（`temporal`/`path`/`anchor`）或冒号形态旧 locator（f-string）的 search 组。
- **Description**: 强制性的 Fact Impact Sweep 漏掉了本次演进的一个核心变更事实——结构化输入 schema 由 135 的 `{temporal, path, anchor?, content_identity?}` 改为 `{filepath, hash}`（Q-01/R-02）——以及 Python f-string/变量形式的旧 `<commit>:<path>` 夹具（F-2 的 `<commit>:` 字面量 pattern 匹配不到 `f"{c1}:src/app.py"`、`f"{FULL40}:..."`、`"HEAD:src/app.py"`、`"@:src/app.py"` 等）。结果 F-1/F-2 的 hit 数与 affected 节点清单严重不完整（engine/grammar 实际旧协议行远超 21/53），header 的「其余命中全部 coincidental 或零命中」不成立，且多个必改测试节点及 init.py:151 未进入清单；`test_bare_at_rejected_as_unsupported_temporal` 的旧语义（`@` 为 unsupported temporal）在新 C-05/E-03（`@` 未禁止，结构化 hash 可含 `@`）下还缺明确重钉裁决。按此 sweep 派生重钉计划会漏改/漏断言，属关键覆盖缺口。
- **Recommendation**: 增补 sweep 组并更新受影响节点清单与读数：(a) 新增结构化旧字段搜索（`["'](temporal|path|anchor)["']` 与输出键断言，限定在 `tests/`）并分类 affected；(b) 扩展旧格式搜索以覆盖冒号形态（如 `:[a-z]+/`、`f"[^"]*:`、`HEAD:`、`@:`、`FULL40}:`）以及 `tests/integration/test_path_time_positioning_init.py:151`；(c) 在 F-2/F-1 期望重钉中逐个列出上述遗漏节点（engine/grammar/init），并明确 `test_bare_at_rejected_as_unsupported_temporal` 与 `test_path_safety_rejections`、`test_time_variant_classification_and_rejected_expressions` 等节点的新协议等价断言（遵守 C-49 不删除/不放宽）；(d) 修正 header 的「affected 节点逐条见下」完整性声明与 `fact-impact-sweep.txt` 原始命中块。

### r2-a2-F004

- **Severity**: MEDIUM
- **Location**: `requirements.md:196`（FR-007）、`:173`（Edge）、`:267`（File Component）；`plan.md:81`（T-001 decision）；`data-model.md:28`（E-02）；`research.md:58`（R-05 首句枚举）；对照 `contracts/coordinate-grammar.contract.md:16`（C-03，已含 `{`/`}`）、`data-model.md:37`（E-03）、`:173`（V-04）、`requirements.md:195`（FR-006）、`:399`（Clarification 2）、`:284`（A-06）
- **Evidence**:
  - 已更新处：C-03 "`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]`、`{`/`}` 均为普通字面字符 … `file://a@{1}/b@<full40>` 的 filepath `a@{1}/b` 合法"；E-03/V-04 "`{`/`}` 禁用…filepath 侧 `{`/`}` 为字面字符"；FR-006、Clarification 2、A-05/A-06 均列 `{`/`}`。
  - 仍遗漏处：FR-007 "`#`、`:`、`@`、空格、Unicode、`%`、`[`/`]` 均为普通字面字符"（无 `{`/`}`）；Edge 173 "`#`、`%`、`:`、`@`、空格、Unicode 与 `[`/`]` 均为字面字符"（无 `{`/`}`）；Key Entities 267 "可含字面 `@`、`#`、`:`、`%`、空格、Unicode"（无 `[`/`]`/`{`/`}`）；plan T-001 81 "零转义闭集：`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]` 均为字面字符"（无 `{`/`}`）；data-model E-02 28 "零转义（`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]` 字面）"（无 `{`/`}`）；research R-05 58 首句枚举亦无 `{`/`}`（同段后文才补上 `file://a@{1}/b...` 说明）。
- **Description**: repair-r1 为闭合「文本 reflog 对称拒绝」把 `{`/`}` 纳入零转义字面字符闭集并写入 C-03/C-05/E-03/V-04/FR-006/Clarifications/A-05/A-06，但在 FR-007、plan T-001、data-model E-02 等处的「零转义闭集」/「字面字符」枚举未同步，仍遗漏 `{`/`}`（部分示例行还漏 `[`/`]`）。这些是规范性/声明性字符清单（T-001 明称「零转义闭集」），与 C-03 这一权威闭集不一致，属于修复残留的枚举漂移，易让守卫按 FR-007/E-02 编写时漏测 `{`/`}` 字面路径（如 `file://a@{1}/b@<full40>`）。
- **Recommendation**: 将 C-03 的零转义闭集在 FR-007、plan T-001 decision、data-model E-02（及 Edge/Key Entities 示例）中补齐 `{`/`}`（并在示例行补 `[`/`]`），或统一改为指针引用 C-03 而不重复枚举；保持单一权威清单。

### r2-a2-F005

- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:30`（C-10）、`:34`（C-12）、`:26`（C-08）；`contracts/engine-interface.contract.md:18`（C-20）；`data-model.md:97`（E-06）；对照 `contracts/coordinate-grammar.contract.md:24`（C-07）、`research.md:62`（R-06）、`requirements.md:198`（FR-009）、`:200`（FR-011）
- **Evidence**:
  - C-10: "字段存在但为空字符串或非法值按定位符级失败分类：空 filepath/空 hash → `invalid-locator`；路径安全违例 → `unsafe-path`；**hash 语法或规范化违例** → `invalid-locator`（退出 1）"。
  - C-20: "`--structured` … `format` 与 `resolve` 仅接受键集恰为 `{filepath, hash}` 的两字符串键对象；… 字段为空或非法值按定位符级类别判定（… **hash 非规范或非法** → `invalid-locator`）"。
  - E-06: "`hash` … 按 `E-03`/C-08 校验；空串 → `invalid-locator`"（E-06 同时用于 format 与 resolve）。
  - 对照 C-12: "`resolve` MUST 接受单条文本 `file://<filepath>@<full-commit|abbreviated-commit|mutable-ref>` 或结构化 `{filepath, hash}` 输入"；C-07/R-06/FR-011 明确 `resolve`/`check` 接受 `HEAD`/branch/tag/缩写并归一化；仅 C-08（format）要求完整小写 40/64 hex。
- **Description**: 结构化输入规则在 `format` 与 `resolve` 共用同一条款，但 hash 合法性的口径未按动作区分：C-10 的「规范化违例」、C-20 的「hash 非规范或非法」及 E-06 的「按 E-03/C-08 校验」字面可读为对 `resolve` 也要求 C-08 的完整小写 40/64 hex，若按此实现会把 `resolve --structured '{"filepath":"src/app.py","hash":"HEAD"}'` 判 `invalid-locator`，直接违背 C-12/R-06/FR-011（resolve 必须把可变 ref/缩写归一化为完整 commit）。这是 Q-01 结构化输入面的一处次要但可判定的语义歧义。
- **Recommendation**: 在 C-10/C-20/E-06 显式按动作分区：`format` 的 hash 走 C-08（完整小写 40/64 hex，非规范 → `invalid-locator` `non-canonical temporal component`）；`resolve` 的 hash 走 E-03/C-05 词法规则并允许三类时间输入（full/abbreviated/mutable-ref），非法 token → `invalid-locator`；统一措辞（如「`format` 非规范；`resolve` 词法非法」）。

### r2-a2-F006

- **Severity**: MEDIUM
- **Location**: `contracts/coordinate-grammar.contract.md:22`（C-06）、`:20`（C-05）、`:16`（C-03）；`requirements.md:194`（FR-005）、`:195`（FR-006）；`data-model.md:28`（E-02）、`:37`（E-03）
- **Evidence**:
  - C-03: "`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]`、`{`/`}` 均为普通字面字符"；C-05: "`<filepath>` 中的字面 `#` 只作文件名字符，不构成 selector"。
  - C-06: "坐标文本语法与结构化模型 MUST 恰含三部分… MUST NOT 包含 `#line=`、`#heading=`、`#symbol=`、`[#<selector>]`、`anchor`、`selector` 或 `content_identity` 维度。任何 selector 形态输入在 `parse`、`resolve`、`check` 中 MUST 一律判 `invalid-locator`"；FR-005: "任何 selector 形态输入（`#…` 后缀出现在 `<hash>` 位置或坐标尾部、或 **`[#<selector>]` 作为定位符组成部分**）MUST 一律判 `invalid-locator`；`#` 出现在 `<filepath>` 中仅作字面文件名字符、不构成 selector"。
- **Description**: 零转义 filepath 允许字面 `[`/`]`/`#`（C-03），但 C-06/FR-005 的「`[#<selector>]` 作为定位符组成部分」未限定只在 `<hash>` 位置/坐标尾部检测。对 `file://dir[#x]/a.py@<full40>` 或结构化 `{"filepath":"dir[#line=3]/a.py","hash":"<full40>"}`，按 C-03/C-05 属合法字面文件路径（`[`、`]`、`#` 均字面），按 C-06/FR-005 字面可读为 selector 形态而须拒绝；尤其 FR-005 括号内用「或」并列了 `[#<selector>]` 作为定位符组成部分，未说明其只在 hash 位置/尾部才算 selector。这是零转义路径与 selector 拒绝闭集之间的一处歧义。
- **Recommendation**: 在 C-05/C-06 与 FR-005 明确 selector 检测仅作用于 `<hash>` 分量或规范坐标尾部（哈希之后的后缀）；`<filepath>` 分量中的 `[`、`]`、`#`（包括形如 `[#line=3]` 的字面路径段）一律按 C-03 字面文件名处理，不触发 selector 拒绝；补充正反示例（`file://a[#x]/b.py@<full40>` 合法 filepath vs `file://a/b.py@<full40>#line=3` 与 `file://a/b.py@<full40>[#selector]` 拒绝）。

### r2-a2-F007

- **Severity**: MEDIUM
- **Location**: `data-model.md:45-77`（E-04，尤其 `:53`）；对照 `contracts/engine-interface.contract.md:24`（C-23）、`:26`（C-24）、`research.md:49`（R-03）
- **Evidence**:
  - data-model `:45` "**resolve 成功记录**：" 表格 `:53` `| result | enum（9） | resolved 或失败类别之一（E-09） |`；字段仍含 `filepath`、`hash`、`commit`、`blob`、`workspace_observation`、`input_category`。
  - `:77` 只给 check 逐项失败形状：`逐项失败为 {index, locator, result, message}（C-24、C-29）`；resolve 失败记录形状未在 data-model 定义。
  - C-23 明确 resolve 失败为独立形状：`{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}`（无 filepath/hash/commit/blob/workspace_observation），环境失败 `{schema_version, action:"resolve", result, message}`；R-03 同。
- **Description**: data-model E-04 的「resolve 成功记录」把 `result` 允许为任意失败类别，却仍列出成功记录才有的 filepath/hash/commit/blob 等字段，与 C-23 的分区失败 schema 不一致；同时缺失 resolve 定位符失败/环境失败记录形状的定义。把 E-04 当作逻辑模型使用时会产生与 C-23 冲突的字段期望。
- **Recommendation**: 将 E-04 resolve 成功记录的 `result` 约束收窄为 `resolved`；在同一节补 resolve 定位符失败记录 `{schema_version, action, result, input_form, locator?, message}` 与环境失败记录 `{schema_version, action, result, message}`（引用 C-23），与 check 逐项失败的显式形状保持对称。

### r2-a2-F008

- **Severity**: LOW
- **Location**: `research.md:83`（R-11）对照 `plan.md:327`（F-9）、`research.md:27`（M-12）
- **Evidence**: R-11: "具体节点见 plan § Fact Impact Sweep **F-1…F-8**"；plan 的 Fact Impact Sweep 现含 F-1…F-9（F-9 行 327 起），M-12 行 27 亦写 "9 组（F-1…F-9）"。
- **Description**: repair 增补 F-9 后 R-11 的范围引用未同步，形成过期区间引用（低风险，但属读域内引用不一致）。
- **Recommendation**: 将 R-11 的 `F-1…F-8` 改为 `F-1…F-9`（或改为指针引用 `plan.md § Fact Impact Sweep` 不写范围）。

### r2-a2-F009

- **Severity**: LOW
- **Location**: `contracts/engine-interface.contract.md:28`（C-25）对照 `.specify/specs/135-path-time-positioning/contracts/engine-interface.contract.md:17`（135 C-37）
- **Evidence**: C-25 尾句 "MUST NOT 出现 anchor/content-identity 相关消息模板（如旧 **`anchor-resolvable`** 系列或 `content identity does not match resolved blob`）"；全仓检索 `anchor-resolvable` 仅命中本行；135 的实际结果类别/消息族是 **`anchor-unresolvable`**（`anchor value does not match kind`、`line number out of range`、`anchor does not match exactly once`、`blob is not decodable text`）与 `content-mismatch`（`content identity does not match resolved blob`）。
- **Description**: 旧模板族名笔误（`anchor-resolvable` 不存在），会让按名称做禁用清单的守卫/实现找不到对应的 135 旧模板族，或误以为另有旧模板族需要排除。
- **Recommendation**: 改为 `anchor-unresolvable` 系列（并同步检查守卫重编任务中的禁用 token 清单）。

### r2-a2-F010

- **Severity**: LOW
- **Location**: `plan.md:85`（T-001 pole_b）对照 `shared/declarations/facts/path-time-positioning.yaml:41`、`plan.md:238`（F-1 pattern）
- **Evidence**: plan 85: "既有 135 owner/fact/act 的 **`escape_leader`**/`escape_percent`/`escape_hash` token…"；135 事实与 F-1 pattern 中的实际 token 名为 **`escape_lead`**（fact 第 41 行 `escape_lead: "%"`）；"act" 疑为未写全（owner/fact 后应为 engine）。
- **Description**: 引用的旧 token 名拼写错误（`escape_leader` ≠ `escape_lead`），且 "owner/fact/act" 表述不完整，削弱 Decision Tension 证据准确性。
- **Recommendation**: 更正为 `escape_lead`/`escape_percent`/`escape_hash`，并把 "owner/fact/act" 改为 "owner/fact/engine"（或具体文件名）。

### r2-a2-F011

- **Severity**: LOW
- **Location**: `data-model.md:37`（E-03 token 约束）、`:173`（V-04）对照 `contracts/coordinate-grammar.contract.md:20`（C-05）、`research.md:58`（R-05）
- **Evidence**: data-model 37 与 173 写 "前导 `-`/**斜杠边界**/`.lock`"；C-05 与 R-05 明确为 "前导/尾随 `/`、`//`"。
- **Description**: V-04 是数据模型的校验规则，却用未定义缩写「斜杠边界」承载封闭拒绝集（C-05 明确是前导/尾随 `/` 与 `//`），可判定性下降。
- **Recommendation**: 在 E-03/V-04 直接写 "前导/尾随 `/`、`//`"（与 C-05/R-05 一致），或改为指针引用 C-05。

### r2-a2-F012

- **Severity**: LOW
- **Location**: `requirements.md:191`（FR-002）对照 `contracts/declaration-and-wiring.contract.md:22`（C-43）、`research.md:26`（M-11）、`:74`（R-09）
- **Evidence**: FR-002: "owner 文档 MUST 声明**本特性（Feature 137）取代 Feature 135** 的坐标协议定义"；C-43: "该声明在 shipped 文本中 MUST 保持 client-neutral（**不写字面 `Feature 137` / `Feature 135`** / `.specify/specs/137-` / `.specify/features/137` 等模式…）"；research M-11/R-09 说明 owner 须用 client-neutral slug 写法（如 `135-path-time-positioning`），不写 `Feature 137`。
- **Description**: FR-002 是 MUST 句且直接给出会触发 client-neutral 禁令的字面 `Feature 137`/`Feature 135`，与 C-43/FR-019 及既有 `BANNED_CLIENT_NEUTRALITY` 守卫存在字面冲突；虽然 M-11/R-09 给出了正确解读（slug 写法），requirements 文本本身未澄清，可能误导 owner 撰写或守卫断言。
- **Recommendation**: 将 FR-002 该句改为要求「owner 以 client-neutral 形态声明本坐标协议定义取代历史交付（如 slug `135-path-time-positioning`）；Feature 编号细节留在本规格与 feature 载体」，使其与 C-43/FR-019 一致。

### r2-a2-F013

- **Severity**: LOW
- **Location**: `contracts/engine-interface.contract.md:14`（C-18）、`:16`（C-19 模板 `check requires at least one --locator`）、`:32`（C-27）；`requirements.md:199`（FR-010）；`data-model.md:186`（V-17）；`research.md:54`（R-04）
- **Evidence**: C-18 "`check` 必填 `--repo` 且 **≥1 个 `--locator`**、禁止 `--structured`"；C-19 含模板 `check requires at least one --locator`；同时 C-27 把「**空输入集合**」列为退出 2 条件并要求 "不输出任何 `resolved`"，V-17 写 "空 `check` 输入集 → exit 2，stdout 为空且无 `resolved`"，FR-010/R-04 同。
- **Description**: 在 CLI 矩阵要求 check 至少一个 `--locator` 的前提下，「空输入集合」没有独立触发路径：零 `--locator` 已由 C-18/C-19 归为用法错误（stderr + exit 2），而契约未说明「空输入集合」是指该用法错误还是另一个输入通道（如未来的空列表/结构化批）；两处并列易导致实现/守卫对 stdout 形状（stderr 空 stdout vs 空 results 信封）产生歧义。
- **Recommendation**: 明确「空 check 输入集」即零 `--locator` 的用法错误（映射 C-19 诊断模板、stdout 为空），或若预期有独立输入面则定义其形态；同步 C-27/V-17/R-04/FR-010 术语。

### r2-a2-F014

- **Severity**: LOW
- **Location**: `contracts/declaration-and-wiring.contract.md:24`（C-44）对照 `plan.md:336`（F-9 期望重钉）、`data-model.md:128`（E-08）、`research.md:74`（R-09）
- **Evidence**: C-44 "相邻概念边界表 MUST 保留并更新为**至少 14 行**、覆盖 requirements … 的全部行类"；plan F-9 期望重钉 `assert len(rows) == 14`（"按 requirements FR-016 的 14 行类"）；data-model E-08 "14 行相邻概念边界表"；R-09 "扩为 14 行"。
- **Description**: 契约允许 ≥14 行（表格若保留一条额外说明行仍合规），而计划把守卫钉为严格等于 14；守卫比契约更严格，后续若按契约增加行会误红。
- **Recommendation**: 统一口径：要么 C-44 写「恰 14 行（覆盖全部行类）」，要么计划/守卫改为断言「≥14 行且 requirements 的 14 个行类全覆盖」（按行类键集合断言，不钉总行数）。

---

## 汇总

| 严重度 | 计数 |
|--------|------|
| CRITICAL | 0 |
| HIGH | 3（F001、F002、F003） |
| MEDIUM | 4（F004、F005、F006、F007） |
| LOW | 7（F008、F009、F010、F011、F012、F013、F014） |
| **合计** | **14** |

- **零发现声明**: CRITICAL 类零发现。另以下核查面未发现新缺陷（按当前读域与只读复核）：52 条款连续/唯一/追溯表与 clause 括号一致（16/21/15）、9 类结果闭集与退出码 2>1>0 与 9 类映射一致、fact 6 键 + `canonical_form_tokens` 2 键（`scheme_prefix: "file://"` / `filepath_hash_separator: "@"`）+ `contract.yaml` 122 行、data-model 实体/不变量/校验规则编号完整（E-01…E-10 / I-01…I-13 / V-01…V-20）且主规则与契约对齐、research Q-01/Q-02 裁决在契约中均有落点（R-01…R-12 映射完整）、镜像义务覆盖 4 对源/镜像且基线 rc 0 与读数一致、EAS 27 成员与快照/哈希逐项一致、Inherited Blockers 14 行与三源抽取一致、依赖声明路径全部存在。
- **可接受设计选择（非缺陷）**: Feature Name / 文档标题使用 `File Space-Time Coordinate（文件时空坐标）` 全角形态（与 SC-010 登记的 Feature Name 及 135 历史命名一致，区别于首选术语 STR-007 的半角 `文件时空坐标(File Space-Time Coordinate)`）；C-42/C-45 中旧名 `Path-Time Positioning（文件路径的时空定位）` 作为历史词条原文引用；结构化 `hash` 允许字面 `@`（E-03 显式记录，C-05 只禁 `@{...}` reflog）；`format` 成功 JSON 输出去 `result` 字段等 schema 约定在 C-21…C-24/R-03/E-04 间一致。
- **备注**: repair-r1 的全角括号（STR-007 域内）与文本 reflog 对称拒绝已确认闭合（后者残留 F004 的枚举遗漏）；baseline 槽位/RS joint acceptance/close-out 顺序不在本 worker 读域，未核。
