# Feature 137 — Verify R3：6 条 HIGH findings 独立复核

- **worker**: fresh-context 独立验证 verify-r3（只读叶子；未携带分析 worker 结论偏见，未派发、未写状态脊、未修改规格制品）
- **待验证 findings**: r3-a2-F001、r3-a2-F002、r3-a2-F003、r3-a2-F004、r3-a2-F005、r3-a3-F001（原报告：`test-evidence/analyze/r3-a2-findings.md`、`r3-a3-findings.md`）
- **复核时点**: 2026-12-23（worktree HEAD `e10a1cd01`，branch `137-file-spacetime-coordinate`）
- **harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate/AGENTS.md`（symlink → `.specify/instructions.md`）
- **读域**: `.specify/specs/137-file-spacetime-coordinate/{requirements.md,plan.md,tasks.md,data-model.md,research.md,contracts/coordinate-grammar.contract.md,contracts/engine-interface.contract.md,contracts/declaration-and-wiring.contract.md}`、`tests/contract/test_path_time_positioning_grammar.py`、`tests/contract/test_path_time_positioning_engine.py`、`scripts/python/path-time-positioning.py`、`shared/declarations/facts/path-time-positioning.yaml`；只读 grep / 内联 Python 复现（`python3 -B`，零写盘）。
- **方法**: 逐条亲读权威制品/契约/测试/引擎源码并独立复算（含用 plan F-1…F-11 全部 pattern 复扫目标测试节点），不照抄分析结论。

---

## r3-a2-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `contracts/coordinate-grammar.contract.md:22`（C-06）逐字：`坐标文本语法与结构化模型 MUST 恰含三部分——协议前缀 file://、仓库根相对 filepath、Git 版本标识 hash`。
  - `contracts/coordinate-grammar.contract.md:26`（C-08）：`format MUST 只接受规范结构化值 {filepath, hash} … format 的结构化输入不含协议前缀分量，前缀级拒绝归文本定位符动作（parse/resolve/check；C-01、C-06）；format 结构化输入携带 locator/prefix 等键属未知键，按 C-10/C-20 畸形结构化输入退出 2`。
  - `contracts/coordinate-grammar.contract.md:30`（C-10）与 `contracts/engine-interface.contract.md:18`（C-20）：`format` 与 `resolve` 的结构化输入键集均 MUST 恰为 `{filepath, hash}`，未知键（含已移除的 `anchor`/`selector`/`content_identity`）→ 畸形结构化输入退出 2。
  - `data-model.md:90-99`（E-06）：结构化输入字段表仅 `filepath`、`hash` 两行；未知键/缺键/类型错误 → 畸形结构化输入退出 2。
  - `requirements.md:194`（FR-005）：`坐标文本语法与结构化模型 MUST 恰含三部分：协议前缀 [[STR-004]]、仓库根相对文件路径、Git 版本标识（分隔符 [[STR-005]]）`。
- **Rationale**: 冲突真实且为 MUST 级互斥，而非单纯措辞含糊：C-06 对**结构化模型**要求「恰含三部分，其中一部分是协议前缀 `file://`」；C-08 对同一结构化输入明确「不含协议前缀分量」，C-10/C-20/E-06 进一步规定键集精确为 `{filepath, hash}` 且携带 `prefix` 属未知键 exit 2。三条规范无法同时按字面满足；这是 repair-r2 移除 `format` 前缀分支时更新 C-08/C-25/C-30 却遗漏 C-06（及 FR-005 同句）的残留矛盾。按 C-06 写守卫会要求/接受 `prefix` 分量，与两键闭集和未知键分区直接冲突。
  - **消解方向（文本形态 vs 结构化形态区分）**：在 C-06 与 requirements FR-005 同句把两种形态分开表述：(1) **文本形态**恰含三部分——固定协议前缀 `file://`、仓库根相对 `<filepath>`、Git 版本标识 `<hash>`（分隔符 `@` 固定，C-01/C-02/C-06 文本侧）；(2) **结构化值**恰为两键 `{filepath, hash}`，协议前缀由协议固定（不是字段/不参与键集），携带 `locator`/`prefix` 等键按 C-08/C-10/C-20/E-06 作未知键退出 2。同步保持 C-08 对 C-06 的引用语义一致。Severity 维持 HIGH。

---

## r3-a2-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `plan.md:366`（F-11 遗漏节点等价裁决，`test_bare_at_rejected_as_unsupported_temporal`）：`新增正例断言结构化 {"filepath":"src/app.py","hash":"a@b"} 在 parse/resolve 按 C-05/E-03 接受（或 file://src/app.py@HEAD 等原接受形态保持）`。
  - `contracts/engine-interface.contract.md:14`（C-18）：`parse 恰 1 个 --locator、禁止 --structured/--repo`；`:16`（C-19）模板含 `option --structured is not allowed for action parse`；`:18`（C-20）：结构化仅 `format` 与 `resolve` 接受键集恰为 `{filepath, hash}` 的两字符串键对象。
  - `contracts/coordinate-grammar.contract.md:34`（C-12）：`结构化输入仅限 format/resolve，check 禁止 --structured，C-18`。
  - `data-model.md:90-99`（E-06）：`--structured` 仅定义于 `format` 与 `resolve`；`data-model.md:33-37`（E-03）与 `coordinate-grammar.contract.md:20`（C-05）确实允许 `@` 出现在结构化 `hash` 字符串（`a@b` 词法合法）。
  - `tests/contract/test_path_time_positioning_engine.py:104-107` 的 `_parse(locator, *extra)` 固定发 `--action parse --locator <text>`，无 `--structured` 通道；基线引擎 `scripts/python/path-time-positioning.py:220-222` 对 `parse` + `--structured` 直接抛 `option --structured is not allowed for action parse`。
- **Rationale**: `parse` 在契约下没有结构化输入面（`--structured` 是用法错误 exit 2），plan:366 字面要求 `parse`「按 C-05/E-03 接受」结构化对象，与 C-18/C-19/C-20/C-12/E-06 直接冲突；照字面改写守卫会产出必然失败断言或迫使实现偏离契约。该正例只能由 `resolve` 承载（且 `resolve` 按 C-05/E-03 词法接受后是否 `revision-unresolvable` 取决于仓库 ref 存在性，断言应是「不被判 `invalid-locator`」而非 exit 0 成功）；`format` 要求完整 40/64 位小写 hex，会拒绝 `a@b`；文本侧可用 `file://src/app.py@a@b` 在 `parse` 验证 last-`@` 切分（filepath `src/app.py@a`、hash `b`）。确认 HIGH；建议从该裁决删除「结构化输入在 `parse` 接受」表述，把结构化正例限定到 `resolve`。

---

## r3-a2-F003

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `plan.md:368`（F-11 等价裁决，`test_time_variant_classification_and_rejected_expressions`）：`rejected token 遍历同新形态并断言 invalid-locator（unsupported temporal expression）；format 用例改 {"filepath":"src/app.py","hash":temporal} 并保留 non-canonical temporal component …`。
  - `tests/contract/test_path_time_positioning_grammar.py:415-420`：`rejected` 元组逐字含 `"foo[0]"`（第 418 行）。
  - `contracts/coordinate-grammar.contract.md:20`（C-05）：`` `<hash>` 位置含 `#` 或 `[`（包括 `[#<selector>]` 作为定位符组成部分或坐标尾部 `#…` 后缀）MUST 判 `invalid-locator`（消息 `selector is not part of a file coordinate`，退出 1）；其余违反 MUST 判 `invalid-locator`（消息 `unsupported temporal expression`，退出 1） ``。
  - `data-model.md:172-173`（V-03/V-04）：V-03 将 hash 位置 `#`/`[` 归 `selector is not part of a file coordinate`；V-04 明确「`#`/`[` 归 V-03 selector 消息」。
- **Rationale**: 新形态 `file://src/app.py@foo[0]` 的 hash 侧含 `[`，按 C-05/V-03 必须报 `selector is not part of a file coordinate`，而 plan:368 对 rejected 列表统一断言 `unsupported temporal expression`，对 `foo[0]` 产出错误预期（其余 token 如 `base..head`、`HEAD@{1}`、`foo?`、`foo\\bar` 才走 `unsupported temporal expression`）。确认 HIGH；修复应把 rejected token 按期望消息分组：含 `#`/`[` 的 token 断言 selector 消息，其余断言 `unsupported temporal expression`，并保留 `format` 用例的 `non-canonical temporal component` 断言。

---

## r3-a2-F004

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `plan.md:246`（F-1 grammar affected 行末）：`保留 pin-audit 兼容测试不变。`；`plan.md:259`（F-2 grammar affected 行末）：`pin-audit 兼容断言保留。`；`research.md:78`：`…工作树观察、pin-audit 兼容不变…`。
  - `tests/contract/test_path_time_positioning_grammar.py:824-847`（`test_pin_audit_compatibility_unchanged`）：827-828 钉 PIN_AUDIT 字节 SHA-256；830 `_heading_texts`；837-840 `_resolve_locator(workspace, "doc.md#Heading", …)`；843-847 `run = _parse("doc.md#Heading")` → `payload["result"] == "invalid-locator"` → `payload["message"] == "missing temporal/path separator ':'"`（第 847 行）。
  - `contracts/engine-interface.contract.md:28`（C-25）固定模板闭集不含 `missing temporal/path separator ':'`；`contracts/coordinate-grammar.contract.md:12`（C-01）任何不以 `file://` 开头的输入 MUST 判 `invalid-locator`（exit 1），新协议下 `doc.md#Heading` 缺前缀的对应模板为 `missing scheme prefix 'file://'`。
  - 独立复算：将 plan § Fact Impact Sweep F-1…F-11 的 11 个 pattern 逐条施于 `tests/contract/test_path_time_positioning_grammar.py:824-848` → **全部零命中**；`test_pin_audit_compatibility_unchanged` 不在 plan F-1…F-11 任何 affected 节点清单，也不在 `plan.md:370` 的「grammar 其余节点」清单中（全规格 grep 该节点名 0 命中）。
  - 同旧消息字符串在 6 守卫中的其它出现：`grammar.py:257`（位于 `test_canonical_form_and_segmentation`，属 plan:259 F-2 已列 affected 节点）、`engine.py:581`（位于 `test_error_message_templates`，属已列 affected 节点），均已被 sweep 节点清单覆盖；唯独 `grammar.py:847` 所在节点未列出且被 plan 明示「不变」。
- **Rationale**: 该节点混合两类断言——pin-audit 自身兼容（PIN_AUDIT 字节哈希、`_heading_texts`、`_resolve_locator("doc.md#Heading")`，按 FR-014/FR-016/C-44 应不变）与 path-time 引擎旧错误消息（`parse("doc.md#Heading")` 的旧模板，按 C-01/C-25 必须重钉为 `missing scheme prefix 'file://'`）。plan 笼统宣布「pin-audit 兼容测试/断言保留」且强制 Fact Impact Sweep 未覆盖该旧模板断言；照 plan 实施该守卫会直接失败，属真实覆盖缺口。确认 HIGH；修复应把「pin-audit 兼容不变」精确限定到 pin-audit owner 字节哈希与 `path#Heading` `_resolve_locator` 行为，并把 `grammar.py:847` 重钉 + 将该节点/旧消息模板搜索组列入 sweep。

---

## r3-a2-F005

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `contracts/engine-interface.contract.md:38`（C-30 层 B）：`四个封闭成员词表 actions/time_input_categories/result_categories/workspace_observations 的成员 MUST 仅来自该次读取结果并作为唯一发射词汇——引擎代码 MUST NOT 硬编码与事实并行的成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值，引擎的最小发射条件表 MUST 即该次读取所得的值域（单一真源）`。
  - `contracts/engine-interface.contract.md:14`（C-18）：`任何未声明选项（含裸 -- 之后）与非法参数组合 MUST 在读取任何输入/事实前以 stderr 诊断退出 2`；`:16`（C-19）模板含 `invalid choice for --action: <value>`；`:34`（C-28）：`执行顺序 MUST 固定为：usage/选项矩阵 → 声明事实加载 → …`；`:12`（C-17）：动作封闭为 `--action {parse,format,resolve,check}`。
  - `plan.md:125`（T-005 decision）、`:130`（discriminating_evidence (i)：「是否对四个成员词表持有与事实并行的硬编码成员表或执行集合/键集合相等断言 against 硬编码期望值」）、`requirements.md:203`（FR-013）、`data-model.md:165`（I-12）、`:187`（V-18）均为同措辞；全文检索未发现对 CLI 用法/选项矩阵层的豁免。
  - 基线引擎 `scripts/python/path-time-positioning.py:26` `ACTIONS = ("parse", "format", "resolve", "check")`；`:207` `_validate_matrix` 执行 `if action not in ACTIONS: raise UsageError("invalid choice for --action: %s" % action)`；`:1404-1405` `main` 先 `config = _validate_matrix(seen)` 后 `_require_fact()`。`research.md:17`（M-04）明言 `137 沿用 CLI/IO 骨架（_scan_argv/_validate_matrix/_fail/_emit_environment_result）`。
- **Rationale**: 两条 MUST 在 `--action` 取值上不可按现有措辞同时满足：满足 C-17/C-18/C-19/C-28 必须在读取 fact 前判定 `--action` 合法值域，这要求该四值选项域来自协议固定常量（硬编码）；而 C-30 层 B 把 `actions` 列为四成员词表之一，逐字要求其成员「仅来自该次读取结果」且禁止「硬编码与事实并行的成员表」，按字面会把基线 `ACTIONS` 元组判为第二份硬编码成员表（T-005 discriminating_evidence (i) 会因此转红）。典型可观察分歧：`--action bogus` + 损坏 fact 时，按 C-28 应先报 usage 错误 `invalid choice for --action: bogus`（exit 2），而非 fact 加载错误。现有措辞未区分 CLI 用法层与运行时发射层，构成真实交叉冲突，不是重提分层校验设计本身。
  - **消解方向（CLI 用法层 vs 运行时发射层分层）**：明确区分并在条款写回：
    1. **CLI 用法/选项矩阵层（协议接口契约，允许硬编码合法选项）**：`--action {parse,format,resolve,check}` 是 C-17/C-18/C-19 固定的协议接口选项域（与层 A 的协议标量常量 `file://`/`@`、0/1/2 同性质），在 fact 加载前按 C-28 校验并输出 `invalid choice for --action: <value>`；`_validate_matrix` 的选项域元组属此层，不是「第二份成员词表」。
    2. **运行时发射/分类词表层（C-30 层 B，仅来自 fact 读取）**：四个词表作为运行时输出/分类/派发词汇（`input_category`、`result`、`workspace_observation` 的发射与动作派发/分类所用成员词表）必须来自该次 fact 读取结果；不得持有与事实并行的硬编码发射/分类成员表，不得做集合/键集合相等断言 against 硬编码期望值。
    - 写回面：C-30（增列 CLI usage 选项矩阵豁免并把层 B 限定为运行时发射/分类词汇）、T-005 `decision`/`antithesis`/`discriminating_evidence (i)`、FR-013/SC-004、data-model I-12/V-18、research M-04（说明沿用 `_validate_matrix` 骨架与去掉 `STATEMENT_LISTS` 类发射成员表的关系）；守卫相应拆为「CLI 用法矩阵先于 fact 校验」与「发射/分类词表来自 fact」两类断言。反向方案（把 action 取值合法性移到 fact 加载后）会打破 C-18「读取任何输入/事实前」与 C-28 固定顺序，不推荐。确认 HIGH。

---

## r3-a3-F001

- **Verdict**: downgrade（事实确认，严重度下调）
- **Severity_after**: MEDIUM（原 HIGH）
- **Independent_evidence**:
  - `tasks.md:288`（T056）：`… candidate tree C keeps Planned — the Planned → Implemented transition belongs to close-out T060 per .specify/shared/workflow/feature-integration.md § Status State Machine …`。
  - `tasks.md:301`（T060）：`Recorded hard gate — candidate tree C: … commit the candidate close-out tree C … while both carriers still read Planned; run … closure-acceptance-check … confirm verdict accept (claimed_status=Planned, …)`。
  - `tasks.md:302`（T061）：`Close-out B: flip .specify/features.md 137 row and .specify/features/137-file-spacetime-coordinate.md Planned → Implemented in the same trip …`。
  - 历史对照：`git show 84bdbe46d:.specify/specs/137-file-spacetime-coordinate/tasks.md` 原 T055 写 `belongs to close-out T059`（repair-r1 重排/插入任务后 Close-out B 变为 T061，T056 引用只改成 T060）。
- **Rationale**: 交叉引用确实错误（`Planned → Implemented` 翻转属 Close-out B T061，而非 T060；T060 是要求两载体仍读 `Planned` 的记录式硬门），证据真实可复现。但 T056 自身的可执行约束「candidate tree C keeps Planned」正确，T060/T061 各自文本自含且明确（T060 明写两载体仍 `Planned` 与 `claimed_status=Planned`，T061 明写 same-trip flip），按字面执行不会在 T060 触发翻转，实际风险仅为任务说明中的错误指引/误导核对，而非会直接导致守卫或闭包 gate 失败的规范 MUST 矛盾。故降级为 MEDIUM 并确认事实；建议在 implement 前将 `tasks.md:288` 的 `close-out T060` 改为 `close-out T061`。

---

## 汇总

| Verdict | 计数 | Findings |
|---------|------|----------|
| confirm | 5 | r3-a2-F001、r3-a2-F002、r3-a2-F003、r3-a2-F004、r3-a2-F005 |
| downgrade | 1 | r3-a3-F001 |
| reject | 0 | — |

- **Severity_after 分布**: HIGH 5 条（r3-a2-F001、F002、F003、F004、F005）；MEDIUM 1 条（r3-a3-F001）。
- **r3-a2-F001 消解方向**: 区分**文本形态三部分**（固定前缀 `file://` + filepath + hash）与**结构化值两键 `{filepath, hash}`**（前缀由协议固定、不是字段；`prefix`/`locator` 为未知键 exit 2）；同步修订 C-06 与 requirements FR-005 同句，消除与 C-08/C-10/C-20/E-06 的 MUST 互斥。
- **r3-a2-F005 消解方向**: 区分 **CLI 用法/选项矩阵层**（协议接口契约 C-17/C-18/C-19 固定选项域，fact 加载前按 C-28 校验，允许硬编码合法选项 `{parse,format,resolve,check}`）与 **运行时发射/分类词表层**（C-30 层 B：四个成员词表仅来自该次 fact 读取结果，无并行硬编码成员表、无集合/键集合相等断言）；把该分层写回 C-30、T-005、FR-013/SC-004、I-12/V-18 与 M-04，并将守卫拆成两类断言。
- **未发现异常**。
