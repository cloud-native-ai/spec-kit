# Feature 137 — Verify R2：4 条 HIGH findings 独立复核

- **worker**: fresh-context 独立验证 verify-r2（只读叶子；未携带分析 worker 结论偏见，未派发、未写状态脊、未修改规格制品）
- **待验证 findings**: r2-a2-F001、r2-a2-F002、r2-a2-F003、r2-a3-F001（原报告：`test-evidence/analyze/r2-a2-findings.md`、`r2-a3-findings.md`）
- **复核时点**: 2026-12-23（worktree HEAD `c37ec947a`）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/{requirements.md,plan.md,tasks.md,data-model.md,research.md,feature-ref.md,contracts/coordinate-grammar.contract.md,contracts/engine-interface.contract.md}`、`tests/contract/test_path_time_positioning_engine.py`、`tests/contract/test_path_time_positioning_grammar.py`、`tests/integration/test_path_time_positioning_init.py`、`scripts/python/path-time-positioning.py`、`scripts/python/declaration_reader.py`、`shared/declarations/facts/path-time-positioning.yaml`、`test-evidence/fact-impact-sweep.txt`；只读 grep 计数与内联 Python 行统计复现（零写盘）。
- **方法**: 逐条亲读权威制品/契约/测试/引擎源码并独立复现读数；不照抄分析结论。4 条均经复现成立，全部 confirm；其中 r2-a2-F002 给出可消解张力方向（见该节 Rationale）。

---

## r2-a2-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `requirements.md:196`（FR-007）逐字要求 `format`：`拒绝缩写提交、可变 ref、大写/混合大小写十六进制、缺失 [[STR-004]] 前缀与 hash 含 #/[ 等非法字符（含 selector 形态）→ [[STR-006]]（exit 1）`。
  - `requirements.md:197`（FR-008）：`format 的输入若缺 [[STR-004]] 前缀或 hash 含 # 等非法字符（含 selector 形态）MUST 同样判 [[STR-006]]（exit 1）`。
  - `requirements.md:121`（US3 场景 3）：`若为缩写提交、可变 ref、大写/混合十六进制、缺失 [[STR-004]] 前缀，或 hash 含 #/[ 等非法字符（含 selector 形态），Then 判 [[STR-006]]（exit 1）`；`requirements.md:338`（SC-003）亦把 `缺 [[STR-004]]` 列入 `format` 拒绝清单。
  - `contracts/coordinate-grammar.contract.md:26`（C-08）：`format MUST 只接受规范结构化值 {filepath, hash} … format 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（C-01、C-06）。`
  - `contracts/engine-interface.contract.md:14`（C-18）：`format 恰 1 个 --structured、禁止 --locator/--repo`；`:16`（C-19）模板含 `option --locator is not allowed for action format`。
  - `contracts/coordinate-grammar.contract.md:30`（C-10）与 `contracts/engine-interface.contract.md:18`（C-20）：`--structured` 键集必须恰为 `{filepath, hash}`；未知键（含 `anchor`/`selector`/`content_identity`）与畸形形态 → 畸形结构化输入（stderr，exit 2）；C-11（`contracts/coordinate-grammar.contract.md:32`）明确 `MUST NOT 把 schema 级错误降级为 invalid-locator`。
- **Rationale**: 语义冲突属实。按 C-08/C-18/C-19/C-10/C-20，`format` 没有文本输入面：`--locator` 直接是用法错误（exit 2），结构化输入无前缀分量、携带 `locator`/`prefix` 等键是未知键（exit 2），因此「`format` 对缺失 `file://` 前缀判 `invalid-locator`（exit 1）」在契约下不可达；按 FR-007/FR-008/US3 场景 3/SC-003 写守卫又必然与 C-08/C-18/C-20 冲突。修复方向应是让 requirements 与契约对齐（把前缀级拒绝明确归属 `parse`/`resolve`/`check` 文本定位符动作；`format` 只保留结构化 `{filepath, hash}` 的 C-08 拒绝面并按 C-10/C-20 退出 2），而不是给 `format` 增加与 Q-01 单结构化面冲突的文本输入面。

---

## r2-a2-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `contracts/engine-interface.contract.md:38`（C-30）：同一句既要求 `校验顶层键集 … statement 键集精确为 6 键 … 各封闭成员集的类型与结构 … canonical_form_tokens 恰 2 键（scheme_prefix: "file://" 与 filepath_hash_separator: "@"）、exit_codes 三键（ok: 0/locator-failure: 1/input-error: 2）`，又要求 `引擎的最小发射条件表 MUST 即该次读取所得的值域（单一真源），发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本`。
  - `plan.md:125`（T-005 decision）：`发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本`；`:126`（antithesis）把「在引擎代码中硬编码最小发射条件表（`actions` 4、`time_input_categories` 3、`result_categories` 9、`workspace_observations` 4、**`canonical_form_tokens` 2 键、`exit_codes` 3 键**）并在启动时与事实做集合/键集合相等断言」明列为被拒方案；`:130`（discriminating_evidence）二值判据为「引擎源码持有与事实并行的 6 值域硬编码成员表并执行集合相等断言」vs「无第二份硬编码成员表」。
  - `requirements.md:203`（FR-013）：`引擎的最小发射条件表即该次读取所得的值域（单一真源），发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本`；`requirements.md:339`（SC-004）：`以读取所得值域为唯一发射词汇（无第二份硬编码值域副本）`；`data-model.md:165`（I-12）同意。
  - `research.md:17`（M-04）：135 现状 `_require_fact` 经 `declaration_reader.load_fact` 与 `STATEMENT_KEYS`/`STATEMENT_LISTS`/`CANONICAL_FORM_TOKENS`/`EXIT_CODES_FACT` 做集合与键集合相等断言，后接句 `137 沿用同一骨架，替换闭集、语法、字段名与消息模板`。
  - 亲读 135 引擎骨架确认上述描述属实：`scripts/python/path-time-positioning.py:43-50` 硬编码 6 个 `CANONICAL_FORM_TOKENS`；`:52` 硬编码 `EXIT_CODES_FACT`；`:53-68` 硬编码 `STATEMENT_KEYS`（7 键）与 `STATEMENT_LISTS`；`:354-379` 执行 `set(statement) != set(STATEMENT_KEYS)`、逐列表 `set(value) != set(expected)`、token 与 exit-code 精确值比较。按 M-04 字面「沿用同一骨架，替换闭集」即保留这套硬编码成员表 + 集合/键集相等断言。
  - 另外，`contracts/engine-interface.contract.md:28`（C-25）错误模板本身包含字面 `missing scheme prefix 'file://'`，C-01/C-02/C-27 已把 `file://`、`@`、退出码 0/1/2 固定为引擎文法/退出语义；这些标量字面在引擎实现中必然存在，与事实无关。
- **Rationale**:
  - **对关键问题的裁决**：「校验 `canonical_form_tokens`/`exit_codes` 的具体键值」**不必然**构成 T-005 所禁的「第二份硬编码值域副本」，可以消解张力，但必须显式分层并统一措辞：
    1. **schema / 协议标量校验（允许且应保留）**：顶层与 `statement` 键集、类型/结构、`canonical_form_tokens` 恰 2 键及标量值（`"file://"`/`"@"`）、`exit_codes` 恰 3 键及退出码（0/1/2）。这些是固定协议字面与进程退出语义（C-01/C-02/C-08/C-25/C-27），不是封闭成员列表，不构成并行成员词表；校验事实与之一致属于协议 schema/标量身份校验。
    2. **四个封闭成员词表（禁令对象）**：`actions` / `time_input_categories` / `result_categories` / `workspace_observations`。引擎 MUST NOT 硬编码这四份成员列表或做集合相等断言；发射与断言词表 MUST 只来自该次读取结果（T-005 `expected_sacrifice` 已接受：事实被篡改加入未实现成员时不能靠第二份表检测，只能靠结构/键集校验与引擎控制流 fail-closed）。
  - 但**按当前规范文本张力真实存在**，须在 implement 前澄清：C-30 同句要求标量精确值校验与「不得硬编码第二份对外值域副本」且未定义「对外值域」边界；T-005 反题/discriminating_evidence 把 `canonical_form_tokens 2 键、exit_codes 3 键` 明确列入被拒硬编码表；M-04「沿用同一骨架，替换闭集」按字面即保留 135 的硬编码 `STATEMENT_KEYS`/`STATEMENT_LISTS` 常量表与集合相等断言（已亲读源码证实）。按字面执行的实现或守卫会在「C-30 精确值校验」与「SC-004/FR-013 无第二份硬编码值域副本」之间二选一失败，且 `test-evidence` 守卫若按「源码不得出现任何闭集值」扫描会与 C-30 直接冲突。故 confirm，Severity HIGH 不变。
  - **repair 方向（消解张力）**：在 C-30 / FR-013 / SC-004 / T-005 / M-04 / I-12 / T033 中显式分层：(1) 把「第二份对外值域副本 / 硬编码成员表」限定为四个封闭成员列表，成员词表仅来自读取结果、不做集合相等断言；(2) 明确 schema/键集/类型校验与 `canonical_form_tokens`/`exit_codes` 协议标量常量精确校验是允许且必须的（失败退出 2），不属值域副本；(3) 修订 T-005 反题与 discriminating_evidence，不再把 `canonical_form_tokens`/`exit_codes` 标量键值列为被拒「硬编码成员表」，并把二值判据明确拆成「四成员表 + 集合断言」与「schema/标量校验」两类；(4) 修订 M-04「沿用同一骨架，替换闭集」为「沿用 CLI/IO 骨架；`_validate_fact_body` 改为结构/键集/类型校验 + 协议标量常量校验，成员词表由读取结果驱动，不保留 `STATEMENT_LISTS` 等硬编码成员表与集合相等断言」。这样既保留 C-30 的损坏检测，也不恢复 T-005 拒绝的第二份成员词表。

---

## r2-a2-F003

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `plan.md:236` 阅读声明：`hits — affected: 6 个既有测试文件 … 其 affected 节点逐条见下（F-1…F-9）；其余命中全部 coincidental 或零命中`。
  - `plan.md:251-262`（F-2）：pattern 为 `#line=|#heading=|#symbol=|%25|%23|<commit-id>|<commit>:`；独立复现 per-file 命中：engine 21 / grammar 53 / declarations 2 / owner 3 / wiring 2 / init 0 = 81 行（与 plan 计数字面一致），但字面 `<commit>:` 匹配不到 `f"{token}:src/app.py"`、`"HEAD:src/app.py"`、`"@:src/app.py"` 等冒号形态，也无 `"temporal"`/`"path"` 结构化键的搜索组。
  - 独立复现 grep 计数（`tests/ --include='*.py'`）：
    - F-1 命中 65 行（与 plan 一致）；
    - `test_path_time_positioning_engine.py`：含 `["']temporal["']` 50 行、含 `["']path["']` 55 行、含 `:src/` 116 行（原 finding 写 120，我的可复现读数为 116）；三类并集旧协议行 175 行；
    - `test_path_time_positioning_grammar.py`：含 `["']temporal["']` 27 行、含 `["']path["']` 36 行（原 finding 写 40，我的可复现读数为 36）、含 `:src/` 19 行；并集 59 行；
    - `test_path_time_positioning_init.py`：`:151` `"--locator", f"{FULL40}:src/app.py"`，`:157` `assert payload["path"] == "src/app.py"`（旧输出键），均不在 F-2/F-3/F-4 的 affected 行清单中（F-3 只列 1,105；F-4 只列 110,144,145）。
    - `:src/` 旧冒号行与 F-2 pattern 的重叠仅 engine 17 行 / grammar 3 行（多为带 `#line=` 等字面），多数旧夹具未被 F-2 捕获。
  - 亲读被引用的测试行确认：`engine.py:471,488,537` `{"temporal": …, "path": …}`；`:481-482,491-492,518` 旧输出键集合含 `temporal_input`/`path`/`anchor`；`:1483` `_resolve(repo, locator=f"{token}:src/app.py")`；`:1500` `f"{'a' * 64}:src/app.py"`；`:1580` `structured={"temporal": "HEAD", "path": "src/app.py"}`；`:2085` `_parse("@:src/app.py")`；`grammar.py:223` `_parse(f"{FULL40}:src/app.py")`；`:231-232` `payload["path"]`、`payload["anchor"]`；`:256-263` 旧冒号/锚点夹具；`:347` `test_path_safety_rejections`（`:364` `_parse(f"{FULL40}:{path}")`、`:371` `_format({"temporal": FULL40, "path": …})`、`:383` `%2e%2e` 转义）；`:392` `test_time_variant_classification_and_rejected_expressions`（`:409` `_parse(f"{token}:src/app.py")`、`:413` `payload["temporal_input"]`）；`init.py:151,157` 如上。
  - 遗漏节点核查：10 个被点名节点在 `plan.md` 中全部 grep 零命中（未进入任何 sweep 节点清单或其它节）；只读按函数跨度统计各节点内 `temporal`/`path`/`:src/` 旧协议行数：`test_single_entry_four_actions` 6、`test_cli_flags_option_matrix_help_version_unknown_option` 4、`test_repository_discovery_and_environment_results` 3、`test_no_state_explicit_invocation` 2、`test_time_normalization_and_object_type_fixtures` 10、`test_workspace_observation_four_values` 11、`test_explicit_repo_nested_worktree_bare_shallow` 2、`test_bare_at_rejected_as_unsupported_temporal` 3；grammar `test_path_safety_rejections` 1 处引号键 + `:364` 冒号 f-string、`test_time_variant_classification_and_rejected_expressions` 5。
  - `test-evidence/fact-impact-sweep.txt` 仅有 `## F-1`…`## F-9` 与 `## Additional 16 wiring-source measurement` 分组，无结构化键/冒号 f-string 组；F-1 原始命中里出现的 `"temporal": …, "path": …` 行只是因为同行另含 `content_identity` 而偶然命中。
  - `test_bare_at_rejected_as_unsupported_temporal`（`tests/contract/test_path_time_positioning_engine.py:2080-2098`）旧语义要求 `@:src/app.py` 判 `invalid-locator` 消息 `unsupported temporal expression`；对照 `data-model.md:37`（E-03：`@` 不被本层禁止，文本末位切分后 hash 侧不含 `@`，结构化 hash 可含 `@`）与 C-01（无 `file://` 前缀判 `missing scheme prefix 'file://'`），该节点需明确重钉裁决但 sweep 未覆盖。
- **Rationale**: 强制性的 Fact Impact Sweep 漏掉了本次演进的两个核心变更事实搜索：结构化输入键名由 `{temporal, path, anchor?, content_identity?}` 改为 `{filepath, hash}`，以及 Python f-string/变量形态的旧 `<commit>:<path>` 夹具（字面 `<commit>:` pattern 匹配不到 `f"{...}:src/app.py"`、`"HEAD:..."`、`"@:..."`）。结果 F-1/F-2 的 hit 读数与 affected 节点清单严重不完整（仅 engine 就 175 行并集旧协议行，F-2 只计入 21 行），`plan.md:236` 的「其余命中全部 coincidental 或零命中」不成立，多个必改节点与 `init.py:151/157` 未入清单，`test_bare_at_rejected_as_unsupported_temporal` 的旧语义还缺明确新协议等价裁决。虽然 T006/T007 的「整模块原地重写」指令可部分缓解漏改风险，但 plan 的强制 sweep 声明与原始命中证据本身错误，属关键覆盖缺口，HIGH 成立。原 finding 的 `120`/`40` 与我的可复现读数 `116`/`36` 有轻微差异，但不影响结论；修复时应补入结构化键与冒号形态搜索组、更新节点清单与 `fact-impact-sweep.txt` 原始命中，并补齐上述节点（含 init:151/157）的新协议重钉裁决。

---

## r2-a3-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `tasks.md:239`（T029，owner `## Resolution and Validation Semantics` 章实现指令）：`… read-only zero-write/offline/fetch-free/Git-state-free determinism, **declaration fact startup equality assertion** with error templates pointer to the contract …`。
  - `tasks.md:263`（T042，owner `## Declarations and Engine Pointers` 章实现指令）：`… read-only deterministic engine scripts/python/path-time-positioning.py (closed four actions, no second copy of closed sets), **fact startup equality assertion**, mirror/replication pointers …`。
  - `feature-ref.md:23`（engine 交付根绑定描述）：`只读确定性引擎（[[STR-003]]）原地演进：四动作、CLI/结构化/输出/错误/退出码新契约、无 anchor/content_identity、**事实启动相等断言**`。
  - 规范对照：`requirements.md:203`（FR-013）`引擎的最小发射条件表即该次读取所得的值域（单一真源），发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本`；`contracts/engine-interface.contract.md:38`（C-30）`…引擎代码 MUST NOT 硬编码第二份对外值域副本…`；`plan.md:125-132`（T-005）decision 采用「读取所得值域为唯一发射词汇、不硬编码第二份对外值域副本」，antithesis（`:126`）明确把「在引擎代码中硬编码最小发射条件表 … 并在启动时与事实做集合/键集合相等断言」列为被拒方案，discriminating_evidence（`:130`）二值判据为「无第二份硬编码成员表 / 有第二份硬编码成员表」。
  - 同文件已修正措辞：`tasks.md:22`（DoD-4）`声明事实启动读取（以读取所得值域为唯一发射词汇、不硬编码第二份值域副本）与结构/键集校验，缺失/损坏/失配退出 2`；`tasks.md:243`（T033）`use the fact-read value domain as the sole emitter condition table (no hardcoded second value-domain copy)`；`requirements.md:127` 仅为泛化 `声明事实启动断言`（无「相等」字样）。
  - 全规格 grep `equality assertion|相等断言|集合与键集合` 仅命中上述三处残留 + `plan.md:126,130`（被拒反题/判据）+ `research.md:17`（M-04 的 135 现状骨架描述）。
- **Rationale**: 三处残留措辞与 T-005 被拒反题使用的「集合/键集合相等断言」语言直接同形，且 T029/T042 正是撰写 shipped 语义 owner 第 7、11 章的 implement 指令（owner 为 FR-002 的语义唯一 owner），feature-ref 是交付根绑定文档；按字面执行会把「事实启动相等断言」语义写进 owner，与 C-30/FR-013/T-005 的「读取所得值域为唯一发射词汇、无第二份硬编码值域副本 / 不做集合键集相等断言」冲突。虽然 DoD-4 与 T033 已给出修正措辞、T029/T042 未显式要求硬编码成员表，但三处权威文本仍携带被替代的措辞，属 repair-r1 对 a1-F001 的未闭合残留，需在 implement 前统一，HIGH 成立。修复措辞应与 r2-a2-F002 的分层裁决一致：将三处改为「declaration-fact startup validation（顶层/statement 键集、类型/结构 + 协议标量常量校验；四成员词表来自读取结果并作为唯一发射词汇；无硬编码第二份值域副本；失配/损坏 exit 2）」，并同步 `requirements.md:127` 的泛化措辞。

---

## 汇总

| Verdict | 计数 | Findings |
|---------|------|----------|
| confirm | 4 | r2-a2-F001、r2-a2-F002、r2-a2-F003、r2-a3-F001 |
| downgrade | 0 | — |
| reject | 0 | — |

- **Severity_after**: 4 条均为 HIGH。
- **r2-a2-F002 消解方向**：校验 `canonical_form_tokens`/`exit_codes` 具体键值不必然构成 T-005 所禁的「第二份硬编码值域副本」；可区分为 schema/键集/类型 + 协议标量常量校验（允许且必须，`file://`/`@`/0/1/2 已由 C-01/C-02/C-25/C-27 固定）vs 四个封闭成员词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`，仅来自事实读取结果、不作硬编码成员表与集合相等断言）。需在 C-30/T-005/FR-013/SC-004/M-04/I-12/T033 显式分层并统一措辞，M-04 的「沿用同一骨架，替换闭集」须改写为不保留 `STATEMENT_LISTS` 类硬编码成员表。
