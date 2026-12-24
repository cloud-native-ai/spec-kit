# Analysis Findings — r3-a2（repair-r2 后复跑）

- **Worker**: a2（feature 137 SDD analyze，repair-r2 后 R3 复跑；只读分析）
- **读域**: `plan.md`、`contracts/coordinate-grammar.contract.md`（16 条 C-01…C-16）、`contracts/engine-interface.contract.md`（21 条 C-17…C-37）、`contracts/declaration-and-wiring.contract.md`（15 条 C-38…C-52）、`data-model.md`、`research.md`；135 现状 owner/fact/engine（`shared/definitions/path-time-positioning-definitions.md`、`shared/declarations/facts/path-time-positioning.yaml`、`scripts/python/path-time-positioning.py`，只读演进基线）；权威参照 `one-source-of-truth.md`、`closed-set-claims.md`、`brief-requirements.md`。
- **分析时点**: 2026-12-23（worktree HEAD `e10a1cd01`，`137-file-spacetime-coordinate`）
- **扫描范围摘要**: 全文读取 6 份设计制品；`clause_extract.py` 复算 3 契约 52 条款（md-bold-closed，16/21/15，C-01…C-52 连续）；复算 Fact Impact Sweep F-1…F-11 命中计数（65/81/11/18/47/38/0/5/7/146/185，与 plan 原读数一致）并按 AST 将命中归入测试节点/辅助函数；核验 16 接线源存在且各 1 条纯指针、零旧字面量；核验 fact/contract/owner/engine/glossary/framework-map 现状锚点；核验 FR/SC/C/E/I/V/M/R 编号闭包与 STR 引用；未运行 pytest（只读分析）。

## R2 四项 HIGH 闭合复核（摘要）

1. **format 前缀分支移除**：`C-08`（:26）、`C-25`（:28）已明确 format 无文本输入面、前缀级拒绝不可达、结构化携带 `locator`/`prefix` 为未知键退出 2；但 `C-06`（:22）仍称「坐标文本语法与结构化模型 MUST 恰含三部分——协议前缀 `file://`…」，与 `C-08`/`C-10`/`C-20`/E-06 的两键 `{filepath, hash}` 结构化输入直接冲突 → **未完全闭合**（见 F001）。
2. **分层事实校验**：`C-30`、`R-07`、`M-04`、`I-12`、`V-18` 均已改两层表述且层 A/B 边界一致（协议标量常量 vs 四成员词表）；但 `actions` 作为层 B 成员词表与 CLI `--action` 在读取 fact 之前校验的固定顺序存在不可同时满足的交叉冲突（F005），且 T-005 expected_sacrifice/V-18 对超集篡改的 fail-closed 措辞过度（F007）。
3. **Fact Impact Sweep 扩至 F-10/F-11**：F-10/F-11 两组模式与计数已落盘且独立复算命中数一致（F-10 146 行、F-11 185 行）；但 F-11 遗漏节点等价裁决引入 2 处与契约语义冲突的指令（F002、F003），F-11 节点/受影响计数口径不一致（F008），`%2e%2e` 裁决仍含糊（F009）；另有一处旧错误模板断言落入未被 F-1…F-11 覆盖的 pin-audit 节点且 plan 明示该测试不变（F004）。
4. **3 处残留措辞统一**：未发现旧的 `<commit>:<path>` / `#line=` / `%25`/`%23` 作为现行规范残留（仅出现于 T-001/T-002 反题或 F 系列搜索记录）；仍残留 `C-32` 继承自 135 的「路径…规范小写形式输出」与零转义字面 filepath 的措辞冲突（F010）及 `C-25` 旧模板名笔误（F011），均非阻断。

---

### r3-a2-F001

- **Severity**: HIGH
- **Location**: `contracts/coordinate-grammar.contract.md:22`（C-06）vs `:26`（C-08）、`:30`（C-10）；`contracts/engine-interface.contract.md:18`（C-20）；`data-model.md:90-99`（E-06）
- **Evidence**:
  - C-06：`坐标文本语法与结构化模型 MUST 恰含三部分——协议前缀 `file://`、仓库根相对 filepath、Git 版本标识 hash`（`contracts/coordinate-grammar.contract.md:22`）。
  - C-08：`` `format` MUST 只接受规范结构化值 `{filepath, hash}` ``；`` `format` 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（`parse`/`resolve`/`check`；C-01、C-06）；`format` 结构化输入携带 `locator`/`prefix` 等键属未知键，按 C-10/C-20 畸形结构化输入退出 2 ``（`:26`）。
  - C-10：`` `format` 与 `resolve` 的结构化输入键集均 MUST 恰为 `{filepath, hash}` ``（`:30`）；C-20：`` `format` 与 `resolve` 仅接受键集恰为 `{filepath, hash}` 的两字符串键对象 ``（`engine-interface.contract.md:18`）。
  - E-06 两字段表 `filepath`/`hash`，未知键含已移除键退出 2（`data-model.md:92-99`）。
  - `requirements.md:194`（FR-005）携带同一「坐标文本语法与结构化模型 MUST 恰含三部分：协议前缀…」措辞（非本 worker 读域，但为同源冲突，修复时需对齐）。
- **Description**: 同一契约的两条 MUST 对「结构化模型是否包含协议前缀分量」给出互斥要求：C-06 要求结构化模型恰含前缀 `file://` 作为三部分之一，而 C-08/C-10/C-20/E-06 规定结构化值键集精确为 `{filepath, hash}`、无前缀分量且携带 `prefix` 键属未知键退出 2。这是 repair-r2 修复「format 前缀分支移除」时仅更新 C-08/C-25/C-30 而遗漏 C-06 的残留矛盾；按 C-06 字面实现或写守卫会导致 `prefix` 字段被要求/接受，与两键闭集和未知键退出 2 分区冲突。
- **Recommendation**: 修订 C-06（并同步 requirements FR-005 同句）把「文本形态三部分（固定前缀 + filepath + hash）」与「结构化值 `{filepath, hash}`（前缀由协议固定、不是字段；携带 `prefix`/`locator` 为未知键 exit 2）」分开表述，使其与 C-08/C-10/C-20/E-06 完全一致。

### r3-a2-F002

- **Severity**: HIGH
- **Location**: `plan.md:366`（F-11 遗漏节点等价裁决，`test_bare_at_rejected_as_unsupported_temporal`）
- **Evidence**:
  - plan:366：`新增正例断言结构化 `{"filepath":"src/app.py","hash":"a@b"}` 在 `parse`/`resolve` 按 C-05/E-03 接受（或 `file://src/app.py@HEAD` 等原接受形态保持）`。
  - C-18（`contracts/engine-interface.contract.md:14`）：`` `parse` 恰 1 个 `--locator`、禁止 `--structured`/`--repo` ``。
  - C-19（`:16`）：模板含 `option --structured is not allowed for action parse`。
  - C-20（`:18`）/E-06（`data-model.md:90-99`）：结构化输入仅 `format` 与 `resolve`；C-12（`coordinate-grammar.contract.md:34`）：`` 结构化输入仅限 `format`/`resolve`，`check` 禁止 `--structured` ``。
  - 旧测试 `tests/contract/test_path_time_positioning_engine.py:2080-2097` 的 `_parse`/`_resolve` 辅助：`parse` 不接受 `--structured`。
- **Description**: repair-r2 新增的等价裁决明确要求 `parse` 接受结构化 `{"filepath":"src/app.py","hash":"a@b"}`，与 C-18/C-19/C-20/C-12/E-06 的 `parse` 禁 `--structured`（否则 usage exit 2）直接冲突；`parse` 无结构化输入面，`format` 又拒绝非完整 hash，只有 `resolve` 的结构化输入面可承载该正例（且按 C-05/E-03 词法接受后是否 `revision-unresolvable` 取决于 ref 存在性）。按 plan 字面改写守卫会写出必然失败或迫使实现偏离契约的断言。
- **Recommendation**: 将结构化正例限定在 `resolve`（可断言 `a@b` 不被判 `invalid-locator`；或用文本 `file://src/app.py@a@b` 验证 last-`@` 切分得 filepath `src/app.py@a`、hash `b` 的 `parse` 成功），从该裁决中删除「结构化输入在 `parse` 接受」的表述，保留文本 `@:src/app.py` → `invalid-locator`/`missing scheme prefix 'file://'` 与旧正向文本形态改为 `file://src/app.py@HEAD`/`file://src/app.py@<commit>`。

### r3-a2-F003

- **Severity**: HIGH
- **Location**: `plan.md:368`（F-11 等价裁决，`test_time_variant_classification_and_rejected_expressions`）vs `contracts/coordinate-grammar.contract.md:20`（C-05）、`data-model.md:172`（V-03）、`contracts/engine-interface.contract.md:28`（C-25）
- **Evidence**:
  - plan:368：`rejected` token 遍历同新形态并断言 `invalid-locator`（`unsupported temporal expression`）。
  - 旧测试 rejected 列表含 `"foo[0]"`（`tests/contract/test_path_time_positioning_grammar.py:418`）。
  - C-05：`` `<hash>` 位置含 `#` 或 `[`（包括 `[#<selector>]` 作为定位符组成部分或坐标尾部 `#…` 后缀）MUST 判 `invalid-locator`（消息 `selector is not part of a file coordinate`，退出 1）；其余违反 MUST 判 `invalid-locator`（消息 `unsupported temporal expression`，退出 1） ``。
  - V-03：hash 位置出现 `#` 或 `[` → `selector is not part of a file coordinate`；V-04：其余非法 token（区间/相对/reflog/通配/`]`/反斜杠等）→ `unsupported temporal expression`。
- **Description**: 新协议文本 `file://src/app.py@foo[0]` 的 hash 侧含 `[`，按 C-05/V-03/C-25 必须报 `selector is not part of a file coordinate`，而非 repair-r2 裁决统一的 `unsupported temporal expression`。该裁决对旧 rejected 列表逐 token 断言单一消息会产出错误预期（其余 token 如 `base..head`、`HEAD@{1}`、`foo?`、`foo\\bar` 才走 `unsupported temporal expression`）。
- **Recommendation**: 在 plan:368 的裁决中按期望消息分组：含 `#`/`[` 的 token（如 `foo[0]`）断言 `invalid-locator` + `selector is not part of a file coordinate`（可同时断言 filepath 中这些字符仍为字面合法），其余 rejected token 断言 `invalid-locator` + `unsupported temporal expression`；保留 `format` 用例的 `non-canonical temporal component` 断言。

### r3-a2-F004

- **Severity**: HIGH
- **Location**: `plan.md:246`、`plan.md:259`（“保留 pin-audit 兼容测试不变”/“pin-audit 兼容断言保留”）与 `tests/contract/test_path_time_positioning_grammar.py:824-847`（`test_pin_audit_compatibility_unchanged`）；`contracts/coordinate-grammar.contract.md:12`（C-01）、`contracts/engine-interface.contract.md:28`（C-25）
- **Evidence**:
  - plan:246：`…保留 pin-audit 兼容测试不变。`；plan:259：`…pin-audit 兼容断言保留。`；`research.md:78`：`…pin-audit 兼容不变…`。
  - 该测试节点不在 plan § Fact Impact Sweep F-1…F-11 的任何 affected 节点清单中，且其第 843-847 行断言：
    `run = _parse("doc.md#Heading")` → `payload["result"] == "invalid-locator"` → `payload["message"] == "missing temporal/path separator ':'"`（`grammar.py:843-847`）。
  - C-25 的固定模板闭集不含 `missing temporal/path separator ':'`（135 旧模板已移除）；新协议下 `doc.md#Heading` 缺 `file://` 前缀 → `invalid-locator` + `missing scheme prefix 'file://'`（C-01/C-25）。
  - 独立复算：F-1/F-2/F-3/F-4/F-6/F-9/F-10/F-11 全部模式对 `grammar.py:847` 均无命中；在 6 个守卫中检索旧消息模板文字，grammar 有 22 行、engine 有 15 行不被 F-1…F-11 命中，其中大多数位于已列 affected 节点内，唯独 `test_pin_audit_compatibility_unchanged` 整个节点未被列出且被 plan 明示“不变”。
- **Description**: `test_pin_audit_compatibility_unchanged` 同时包含两类断言：pin-audit owner 字节哈希与 `_resolve_locator("doc.md#Heading")` 行为（按 C-44/FR-016 应不变），以及 path-time 引擎 `parse("doc.md#Heading")` 的旧错误消息断言（必须随 C-01/C-25 改为 `missing scheme prefix 'file://'`）。plan 笼统宣布该测试/断言不变，且 Fact Impact Sweep 的模式组未覆盖旧错误消息类断言，形成真实覆盖缺口：照 plan 实施该守卫会直接失败。
- **Recommendation**: 在 plan F-1/F-2 与 R-11 把「pin-audit 兼容不变」精确限定为 pin-audit owner 字节哈希与 `path#Heading` `_resolve_locator` 行为；把 `grammar.py:847` 的引擎消息断言重钉为 `missing scheme prefix 'file://'` 并在 Fact Impact Sweep 中列出该节点（建议新增旧消息模板搜索组，或至少列明该行与 `test_pin_audit_compatibility_unchanged`）。

### r3-a2-F005

- **Severity**: HIGH
- **Location**: `contracts/engine-interface.contract.md:38`（C-30 层 B）vs `:14`（C-18）、`:16`（C-19）、`:34`（C-28）；`plan.md:125`、`plan.md:130`（T-005）；基线 `scripts/python/path-time-positioning.py:26,207`
- **Evidence**:
  - C-30：`(B) 四个封闭成员词表 actions/time_input_categories/result_categories/workspace_observations 的成员 MUST 仅来自该次读取结果并作为唯一发射词汇——引擎代码 MUST NOT 硬编码与事实并行的成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值，引擎的最小发射条件表 MUST 即该次读取所得的值域（单一真源）`（`:38`）。
  - C-18：`任何未声明选项（含裸 -- 之后）与非法参数组合 MUST 在读取任何输入/事实前以 stderr 诊断退出 2`（`:14`）；C-19 含 `invalid choice for --action: <value>`（`:16`）；C-28：`执行顺序 MUST 固定为：usage/选项矩阵 → 声明事实加载 → …`（`:34`）。
  - T-005 discriminating_evidence：`再检视引擎源码：(i) 是否对四个成员词表持有与事实并行的硬编码成员表或执行集合/键集合相等断言 against 硬编码期望值`（`plan.md:130`）。
  - 135 基线 `_validate_matrix` 以 `ACTIONS = ("parse", "format", "resolve", "check")` 校验 `if action not in ACTIONS`（`scripts/python/path-time-positioning.py:26,207`），且 `main` 先 `_validate_matrix` 后 `_require_fact`（同文件 `main` 段）；M-04 明示 137 沿用 `_validate_matrix` 骨架（`research.md:17`）。
- **Description**: `actions` 同时是 (a) 层 B 要求「仅来自启动读取 fact、禁止硬编码并行成员表」的四个成员词表之一，与 (b) 必须在 fact 加载之前完成校验的 `--action` 合法值域（`invalid choice for --action` 属 usage/选项矩阵诊断，C-18/C-28 固定顺序）。两条 MUST 在 `--action` 取值上不可同时按字面满足：保留基线 `ACTIONS` 元组会在 T-005 源码检查 (i) 中被判为与事实并行的硬编码成员表；改由 fact 驱动动作合法值域则需在 fact 加载后才能判定 `invalid choice`，打破 C-28「usage/选项矩阵 → 事实加载」顺序与 C-18「非法参数/选项组合先于读取 fact 退出 2」（典型可观察差异：`--action bogus` + 损坏 fact 时应报哪个错误）。这是分层事实校验（settled）与 CLI 矩阵/顺序（settled）之间的新真实交叉冲突，不是重提分层校验设计本身。
- **Recommendation**: 明确裁定并写回条款：建议把 CLI `--action` 的封闭枚举 `{parse,format,resolve,check}` 归类为层 A 协议固定常量（与 C-01/C-02/C-25/C-27 的协议标量常量同级，精确值校验 fact `actions` 4 值），层 B 仅约束运行时输出/分类用的成员词表（或明确豁免 CLI 选项域）；或反向把 action 取值合法性校验移到 fact 加载之后并同步修订 C-18/C-28 的顺序与「fact 前退出 2」表述；同步更新 C-30、T-005 discriminating_evidence、FR-013 相关表述与守卫测试。

### r3-a2-F006

- **Severity**: MEDIUM
- **Location**: `contracts/engine-interface.contract.md:16`（C-19）、`:18`（C-20）、`:28`（C-25）；`contracts/coordinate-grammar.contract.md:20`（C-05）、`:26`（C-08）；`data-model.md:171-177`（V-02…V-08）
- **Evidence / Description**: 多组可达输入的固定错误消息模板/优先级未被完全指定（结果类别与退出码一致，仅消息或优先级不确定）：
  - **format 非法 hash 字符消息冲突**：`format` 结构化 `hash` 含 `{`/`}`/`:`/空白（如 `{"filepath":"x","hash":"HEAD@{1}"}`）时，C-05 对 `<hash>` 非法字符规定 `unsupported temporal expression`（coord:20），而 C-08 对 format 拒绝仅列 `non-canonical temporal component` / `selector is not part of a file coordinate` 两个消息（coord:26）。
  - **结构化空值消息**：C-10 只规定结构化空 filepath/空 hash → `invalid-locator`（coord:30），V-08 同；C-25 的 `empty filepath component`/`empty hash component` 在 C-02 中定义于文本切分语境，`non-canonical temporal component` 又在 C-08 覆盖 format 非规范时间；结构化空 hash（尤其 format 动作）应取哪一个模板未固定。
  - **`file://@` 两侧均空**：C-02/V-02 列出 `missing '@' separator`、`empty filepath component`、`empty hash component` 三模板但未规定两侧同时为空时优先级。
  - **同条文本多违规优先级**：C-04 路径安全与 C-05 hash token 同时违规（如 `file://../x@bad{`）未明文固定谁先；基线 `_parse_locator` 先 `_check_path_safety` 后 `_validate_time_token`（`scripts/python/path-time-positioning.py:513-514`），C-28 只笼统列「语法与路径安全」同一阶段。同理 C-04 内部 9 类路径违规的检查顺序未明示（基线顺序见引擎 `:420-443`：absolute → leading `./` → `.` → `..` → trailing slash → empty segment → backslash → NUL → control，与 C-25 列表把 `empty path segment` 列在 `trailing slash` 之前的次序不同）。
  - **resolve 缺少定位符输入**：C-18 规定 `resolve` 必须 `--locator`/`--structured` 二选一，C-19 有 `missing required option: --locator` 与 `--structured` 两模板但未规定两者均缺失时取哪一条（基线 `scripts/python/path-time-positioning.py:247-248` 取 `missing required option: --locator`）。
  - **结构化多 schema 错误**：同时存在未知键+缺键或多个缺键时，C-19 `<detail>` 封闭清单未规定报告哪一个（如 `{}` 缺 filepath 还是 hash；`{"x":1}` 先 unknown 还是 missing）。
- **Recommendation**: 在 C-25/C-19/C-20（及 data-model V-02…V-08）补一张轻量「输入情形 → 消息模板/优先级」映射与顺序规则，或明文声明复用基线顺序（路径安全先于 hash token、路径安全内部顺序、多 schema 错误按固定字段顺序），避免守卫各自选模板造成契约测试分歧。

### r3-a2-F007

- **Severity**: MEDIUM
- **Location**: `plan.md:131`（T-005 expected_sacrifice）、`data-model.md:187`（V-18）vs `plan.md:125,132`、`contracts/engine-interface.contract.md:38`（C-30）
- **Evidence**:
  - T-005 expected_sacrifice：`事实被篡改加入未实现成员时不能靠第二份成员表做集合失配检测，只能依赖结构/键集校验与引擎控制流本身 fail-closed（退出 2、不静默接受）`（plan:131）。
  - V-18：`四成员词表的未实现/已移除成员不靠代码内第二份硬编码成员表检测（T-005 代价，结构校验 + 引擎控制流 fail-closed）`（data-model:187）。
  - C-30 层 A 对四个成员集只要求「非空字符串列表/映射」类型与结构（engine-interface:38）；T-005 decision 的 exit 2 条件清单不含「列表内新增未实现成员」（plan:125）；T-005 revision_trigger 明言「若四成员词表被篡改加入未实现成员并造成逃逸（≥1 次失配逃逸）…」（plan:132）。
- **Description**: 对「超集篡改」（如 `result_categories` 追加未实现的 `foo`）层 A 类型/结构校验会通过，层 B 又禁止第二份成员表检测，引擎不会退出 2（额外成员只是从不被发射）；“退出 2、不静默接受 / 引擎控制流 fail-closed”只在「子集篡改」（fact 缺少引擎需要发射的标签，发射/成员校验失败关闭）成立。现措辞把两种篡改方向混在一起，可能诱导守卫写「新增未实现成员 → exit 2」断言，与 T-005 已接受的设计代价和 revision_trigger 自相矛盾。
- **Recommendation**: 将 expected_sacrifice 与 V-18 改写为区分两方向：超集成员（额外/未实现）不检测、不退出 2、引擎忽略不发射，逃逸由 revision_trigger 监测；子集缺失（缺少所需标签）时引擎发射条件不满足而 fail-closed 退出 2。保持 C-30 分层设计不变。

### r3-a2-F008

- **Severity**: MEDIUM
- **Location**: `plan.md:236`、`:256-263`、`:345-363`（Fact Impact Sweep F-10/F-11 计数与并集读数）
- **Evidence（独立复算）**:
  - 原始模式计数一致：F-1=65、F-2=81、F-3=11、F-4=18、F-5=47、F-6=38、F-7=0、F-8=5、F-9=7、F-10（6 模块）=146（engine 71、grammar 73、init 1、owner coincidental 1）、F-11（6 模块）=185（grammar 36、engine 144、declarations 2、wiring 2、init 1），与 plan 表面读数一致。
  - F-11 按 AST 归入函数后：engine 144 = 测试节点 140 + 辅助函数 4（`_all_actions` 1 属 affected；`_make_repo` 1、`_simple_repo` 1、`_engine_repo_copy` 1 为 coincidental）；grammar 36 = 测试节点 34 + 辅助函数 2（`_resolve_anchor` 1 属 affected；`_make_repo` 1 为 coincidental）；declarations 2 = `test_fact_tamper_and_drift_counterexamples`/`_parse_with` line 312（affected 1）+ `_engine_repo_copy` line 202（coincidental 1）；wiring 2 coincidental；init 1 affected。
  - 因此真实 affected F-11 = engine 141 + grammar 35 + declarations 1 + init 1 = **178**；coincidental = engine 3 + grammar 1 + declarations 1 + wiring 2 = **7**；178+7=185。plan:359 写 `affected engine.py（144 行）`、:360 写 `affected grammar.py（36 行）`（都是含 coincidental 的原始文件命中数），而 :361 写 `affected declarations（1 行）`（affected-only）——同一 F-11 内口径混用，使表面 affected 合计 182 与 coincidental 6/7 相加不等于 185。
  - 节点拆分亦有偏差：engine 节点计数和 141（把 `test_declaration_fact_startup_validation` 记 3，实际 2；未列出 affected 辅助 `_all_actions` 1）；grammar 节点计数和 35（把 `test_line_anchor_resolution_semantics` 记 1，实际 0；未列出 affected 辅助 `_resolve_anchor` 1）。
  - plan:236 把「旧协议行并集读数（F-10/F-11 合并去重）：engine 215、grammar 109、init 2」写成旧协议行并集，但该数是严格 F-10∪F-11（两组互斥，71+144=215、73+36=109、1+1=2）；F-2 literal 组另有 3 行 engine（tests lines 585,588,1982）与 40 行 grammar 不在该并集中，真实 F-2∪F-10∪F-11 并集为 engine 218、grammar 149、init 2（另有 owner 4、declarations 4、wiring 4）。
- **Description**: F-11 affected 计数与 F-10/F-11/F-2 并集口径存在可复算的账目不一致（原始命中数、affected-only 数、coincidental 数混用；节点拆分与实测差 1 且未列 affected 辅助函数行）。虽不影响原始模式扫描覆盖（原始 line-level 列表在 `test-evidence/fact-impact-sweep.txt`），但会误导任务/守卫对“受影响行数”的复算与核对。
- **Recommendation**: 统一 F-11（及 F-10/F-2）的计数口径：明确标注 `raw hits` 与 `affected / coincidental` 两组数并使其可加总（F-11：engine 141+3、grammar 35+1、declarations 1+1、wiring 0+2、init 1+0 = 185）；在节点清单补列 `_all_actions`（engine.py:1065，structured 夹具）与 `_resolve_anchor`（grammar.py:670，旧冒号 helper）并修正 `test_declaration_fact_startup_validation`/`test_line_anchor_resolution_semantics` 计数；把 plan:236 标注为「F-10∪F-11」并给出含 F-2 的总并集读数。

### r3-a2-F009

- **Severity**: MEDIUM
- **Location**: `plan.md:367`（F-11 等价裁决，`test_path_safety_rejections`）vs `contracts/coordinate-grammar.contract.md:16,18`（C-03、C-04）
- **Evidence**:
  - plan:367：``f"{FULL40}:a/%2e%2e/b"` 的 `malformed escape sequence` 断言改写为零转义等价（`%2e%2e` 按字面三字符处理，C-03）与 `..`/路径安全分类断言（`unsafe-path`）`。
  - C-03：零转义，`%25`/`%23` 等按字面；C-04：路径安全拒绝 `.`/`..` 段等；`a/%2e%2e/b` 的段为 `a`、`%2e%2e`、`b`，不含字面 `.` 或 `..` 段，按 C-03/C-04 应为合法字面路径（parse 成功、往返保留 `a/%2e%2e/b`）。
- **Description**: 该句在同一旧断言上并列提及「零转义等价（`%2e%2e` 按字面三字符处理）」与「`..`/路径安全分类断言（`unsafe-path`）」，可被读成 `%2e%2e` 用例应断言 `unsafe-path`；这与 C-03/C-04 矛盾（零转义下 `%2e%2e` 不是 `..`，不得判 `unsafe-path`）。字面 `..` 的 unsafe-path 断言保持是另一组既有 cases。
- **Recommendation**: 明确改写：`file://a/%2e%2e/b@<FULL40>` 断言 `parse` 成功且 filepath 原样字面 `a/%2e%2e/b`（并可选 `format` 往返原样输出）；既有字面 `..` 用例（`..`、`../a`、`a/../b`）继续断言 `unsafe-path` / `'..' segment`；避免把 `%2e%2e` 与 `unsafe-path` 绑定。

### r3-a2-F010

- **Severity**: MEDIUM
- **Location**: `contracts/engine-interface.contract.md:42`（C-32）vs `contracts/coordinate-grammar.contract.md:16`（C-03）、`:28`（C-09）、`:34`（C-12）、`data-model.md:56,71`（E-04）
- **Evidence**:
  - C-32：`路径与对象标识以规范小写形式输出，消息不含绝对路径/时间戳`（engine-interface:42；同一措辞继承自 135 `engine-interface.contract.md:29` C-43）。
  - C-03：`MUST NOT 做大小写折叠或 Unicode 归一化。parse/format 的往返 MUST 原样保留 filepath 字面`（coordinate-grammar:16）；C-09：`parse 返回原样字面 filepath`；C-12：成功输出 `原 filepath`（`:34`）；E-04 filepath 约束 `原样字面 filepath`（data-model:56,71）。
- **Description**: C-32 的 MUST 要求「路径…以规范小写形式输出」与 C-03/C-09/C-12/E-04 的 MUST（filepath 原样字面、不做大小写折叠，如 `README.md`/`Src/App.py` 保留大小写）直接冲突；若按 C-32 字面小写化 filepath，将破坏 `parse(format(x)) == x` 与精确树匹配前提。该短语应只约束 commit/blob 等对象标识的小写十六进制输出。
- **Recommendation**: 将 C-32 改为「对象标识（commit/blob）以完整小写十六进制输出；`filepath` 按 C-03/C-12 原样字面输出（不做大小写折叠或 Unicode 归一化）」，保留确定性与双跑逐字节一致要求。

### r3-a2-F011

- **Severity**: LOW
- **Location**: `contracts/engine-interface.contract.md:28`（C-25 尾句）
- **Evidence**: C-25 尾句 ``MUST NOT 出现 anchor/content-identity 相关消息模板（如旧 `anchor-resolvable` 系列或 `content identity does not match resolved blob`）``；全仓检索 `anchor-resolvable` 仅命中本处；135 的真实旧类别/消息族是 `anchor-unresolvable`（135 `engine-interface.contract.md:17` 的 `anchor value does not match kind`、`line number out of range`、`anchor does not match exactly once`、`blob is not decodable text`）与 `content-mismatch`（`content identity does not match resolved blob`）。
- **Description**: 旧模板族名笔误：`anchor-resolvable` 在 135 中不存在。若守卫或实现按该名称建立旧模板禁用清单，会找不到真正需要排除的 `anchor-unresolvable` 模板族。
- **Recommendation**: 把 `anchor-resolvable` 改为 `anchor-unresolvable`（可并列 `content-mismatch` 以与 C-26/C-37 的已移除类别名对齐）。

---

## 汇总

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 5（r3-a2-F001、F002、F003、F004、F005） |
| MEDIUM | 5（r3-a2-F006、F007、F008、F009、F010） |
| LOW | 1（r3-a2-F011） |

- **HIGH/CRITICAL 清单摘要**:
  - F001（HIGH）：C-06 仍要求结构化模型含协议前缀三部分，与 C-08/C-10/C-20/E-06 的 `{filepath, hash}` 两键闭集冲突（R2 format 前缀分支剔除残留）。
  - F002（HIGH）：plan F-11 裁决要求 `parse` 接受结构化输入，违反 C-18/C-19/C-20/C-12/E-06（parse 禁 `--structured`）。
  - F003（HIGH）：plan F-11 裁决把含 `[` 的 rejected token（`foo[0]`）也断言为 `unsupported temporal expression`，违反 C-05/V-03/C-25 的 selector 模板规则。
  - F004（HIGH）：`test_pin_audit_compatibility_unchanged`（grammar.py:847）旧错误模板断言未被 F-1…F-11 覆盖且 plan 明示该测试不变；新协议下必须重钉为 `missing scheme prefix 'file://'`。
  - F005（HIGH）：C-30 层 B 禁止硬编码 `actions` 成员表 vs C-18/C-19/C-28 要求 `--action` 合法值域在读取 fact 之前按固定 usage 顺序判定（基线 `ACTIONS` 元组），两条 MUST 不可同时满足，需裁定。
- **零发现声明**:
  - 条款编号/闭集一致性：C-01…C-52 连续无缺号（16/21/15），FR-001…FR-022 / SC-001…SC-010 引用闭包无越界，E-01…E-10 / I-01…I-13 / V-01…V-20 / M-01…M-16 / R-01…R-12 计数与 plan 声明一致 → **未发现 CRITICAL**。
  - 9 类结果闭集、退出码 0/1/2 优先级、fact 6 键/2 token 键/contract.yaml 122 行、mirror 义务、16 接线源纯指针、EAS 27 成员：跨 plan/contracts/data-model/research 一致且可复算 → **未发现额外 CRITICAL/HIGH**。
  - Fact Impact Sweep 原始模式计数 F-1…F-11（65/81/11/18/47/38/0/5/7/146/185）独立复算全一致；问题仅在受影响/coincidental 计数口径与两处裁决指令（F002/F003/F008/F009）。
  - 无安全或数据丢失类发现；已标 settled 的设计决策（分层事实校验设计、last-`@` 切分、零转义、9 类闭集、format 仅 `{filepath,hash}`、`file://<filepath>@<hash>` 协议、双语半角术语）除上述真实交叉冲突外未重提。
