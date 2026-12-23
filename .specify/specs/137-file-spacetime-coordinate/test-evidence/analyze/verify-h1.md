# Feature 137 — Verify H1：HIGH findings 独立复核

- **worker**: fresh-context 独立验证 h1（只读叶子；未携带分析 worker 结论偏见，未派发、未写状态脊、未修改任何规格制品）
- **待验证 findings**: a1-F001、a1-F002、a2-F001、a2-F002（原报告：`test-evidence/analyze/a1-findings.md`、`a2-findings.md`）
- **复核时点**: 2026-12-23
- **读域**: `.specify/specs/137-file-spacetime-coordinate/{requirements.md,plan.md,data-model.md,research.md,tasks.md,contracts/coordinate-grammar.contract.md,contracts/engine-interface.contract.md,contracts/declaration-and-wiring.contract.md}`、`.specify/shared/guidelines/bilingual-expression.md`、`scripts/python/bilingual-expression-check.py`、`.specify/glossary.md`、`.specify/constitution.md`、`shared/definitions/path-time-positioning-definitions.md`、`shared/declarations/facts/path-time-positioning.yaml`、`scripts/python/declaration_reader.py`、`tests/contract/test_bilingual_expression.py`；只读运行检查器与内联 Python 复现（所有运行带 `-B`，零写盘）。
- **方法**: 逐条亲读权威制品与引擎/检查器源码，独立复现命令与读数；不照抄分析 worker 结论。凡属可接受设计选择或证据不足者降级/驳回；本次四条均经复现成立。

---

## a1-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - `requirements.md:203`（FR-013）逐字要求：`引擎每次动作前（-h/--help/--version 除外）MUST 经 scripts/python/declaration_reader.py 读取该事实并做集合相等断言；事实缺失、损坏或失配 MUST 退出 2 且不输出结果，MUST NOT 持有第二份对外值域副本或静默默认。`
  - 同一无条件/近无条件禁止在 requirements 多处出现：
    - `requirements.md:339`（SC-004）：`引擎启动经 declaration_reader.py 集合相等断言、事实缺失/损坏/失配 exit 2 且无第二份封闭元组`（无「对外」限定词）；
    - `requirements.md:137`（US4 场景 3）：`篡改/缺失/损坏事实时引擎退出 2 且无第二份封闭元组`；
    - `requirements.md:289`（A-11）：`缺失/损坏/失配 exit 2、无第二份封闭元组`；
    - `requirements.md:308`（RS-005）：`引擎无第二份封闭元组`；
    - `data-model.md:165`（I-12）：`缺失/损坏/失配退出 2 且无第二份对外值域副本`。
  - `plan.md:125`（T-005 decision）在同一句内先规定保留完整成员表、随后声称不持有副本：`引擎在代码中保留最小发射条件表（actions 4、time_input_categories 3、result_categories 9、workspace_observations 4、canonical_form_tokens 2 键、exit_codes 3 键），每次动作前（help/version 除外）经 declaration_reader.py ... 做集合/键集合相等断言；缺失/损坏/失配 exit 2，不持有第二份对外值域副本或静默默认（C-30、C-38）。`（自相矛盾）
  - `plan.md:128`（T-005 pole_a）复述：`requirements FR-013 与 SC-004 明确要求 ... 不得持有第二份对外值域副本或静默接受`；`plan.md:397`（Complexity Tracking 第 1 行）自述引擎持有 `6 个 statement 值域的成员词表` 并据此把宪法 XIV 记 `Partial`（`plan.md:55`），但 requirements 侧 FR-013/SC-004 未修订。
  - `plan.md:397` 的 Why Needed 列写 `FR-013 明确要求引擎启动时与自身条件表比对`——核对 `requirements.md:203` 原文，FR-013 只要求「读取该事实并做集合相等断言」，并未要求「与自身条件表比对」；plan 的辩解建立在对 FR-013 的失真转述上。
  - `contracts/engine-interface.contract.md:38`（C-30）同样在单条内并列：`各封闭成员集与引擎发射条件表集合相等（actions 4、time_input_categories 3、result_categories 9、workspace_observations 4、canonical_form_tokens 恰 2 键 ...、exit_codes 三键 ...）` 与 `引擎 MUST NOT 持有第二份对外值域副本、静默默认或返回成功`；其条款标题本身即 `declaration fact startup validation and no second tuple`。
  - `tasks.md:242`（T032）将两半原样继承进实现任务：`exact members (actions 4, time_input_categories 3, result_categories 9, ...)` + `set/key-set equality against the engine emitter condition tables` + `no second external value-domain copy or silent default`。
  - Clarifications Q7（`requirements.md:404`）只写 `引擎经 declaration_reader.py 启动断言集合相等，失配/损坏/缺失退出 2`，未裁定「保留成员表 vs 无第二份封闭元组」，冲突未消解。
  - 全规格 grep `对外值域副本|第二份封闭元组|发射条件表` 未发现任何条款定义「对外」边界（例如「内部发射表不算对外值域副本」），两种读法均无成文裁定。
- **Rationale**: 存在直接且承重的规格冲突：requirements 侧 FR-013 与 SC-004（及 I-12、A-11、RS-005、US4 场景 3）禁止第二份值域副本/第二份封闭元组，而 plan T-005（及 C-30、Complexity Tracking、T032）要求在引擎代码中保留 6 个值域的完整成员词表。虽然「对外」一词可被读成仅指对外声明面、从而把内部发射表排除在外，但 SC-004 等处的「无第二份封闭元组」没有任何限定词，且 T-005 同一句先列全量成员表再宣称「不持有第二份对外值域副本」，plan 自身也承认宪法 XIV 仅 Partial。plan 未修订 FR-013/SC-004 的 MUST 文本，且其理由句对 FR-013 原文作了失真转述。实现者与守卫作者面对两种读法（断言引擎不含第二份封闭元组 vs 引擎必须保留成员表并做启动相等断言）无从唯一判定，属需裁定的规格级矛盾，HIGH 成立。

---

## a1-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - STR-007（`requirements.md:370`）逐字值：`` `文件时空坐标（File Space-Time Coordinate）` ``；Python 复算括号码点 = `['0xff08', '0xff09']`（全角括号 U+FF08/U+FF09）。
  - 权威 owner `.specify/shared/guidelines/bilingual-expression.md:48`：`半角括号：括号宽度逐字为 ( 与 )；全角 （ ） 紧贴词条即不合规`；`:55` 登记唯一形态正则 `[^\s()（）]+\([^()\n]+\)`（只匹配半角括号）。
  - 检查器 `scripts/python/bilingual-expression-check.py:261-265`（`judge_segments`）：全角紧贴且词条/内容脚本相反时直接返回 `("full-width-parens", f"全角括号紧贴词条: {content}", content)`；`:349-351`（glossary S1 扫描）：`full_hits` 非空即 `emit(line_no, "full-width-parens", ...)`。
  - 只读运行 `python3 -B scripts/python/bilingual-expression-check.py --action scan --path .specify/glossary.md --json` → **rc=1**，`findings_count: 34`，其中：
    - `{"path": ".specify/glossary.md", "line": 216, "code": "full-width-parens", "message": "Canonical 全角括号紧贴词条: Path-Time Positioning（文件路径的时空定位）", "severity": "error", "primary_language": "latin"}`；
    - line 202-204 同类 `full-width-parens` error。
  - 直接导入检查器模块复现（无文件写盘）：
    - `judge_segments("文件时空坐标（File Space-Time Coordinate）")` → `[('full-width-parens', '全角括号紧贴词条: File Space-Time Coordinate', 'File Space-Time Coordinate')]`；`would_emit_full_width_parens=True`；
    - 对照半角 `judge_segments("文件时空坐标(File Space-Time Coordinate)")` → `[]`。
    即把 glossary line 216 原地更新为 STR-007 全角字面后，仍必然产生同码 `full-width-parens` error（rc=1）。
  - 强制全角字面的规范条款：FR-003（`requirements.md:192`，要求 owner Owner Declaration/定义章首与 glossary 逐字给出 [[STR-007]]）；C-42（`contracts/declaration-and-wiring.contract.md:20`）与 C-45（`:26`）逐字要求 `文件时空坐标（File Space-Time Coordinate）` 并原地更新 glossary；plan F-3 expected re-pin（`plan.md:270`）写 `CANONICAL_TERM = "文件时空坐标（File Space-Time Coordinate）"`；`tasks.md:190`（T013）与 `:264`（T043）要求写入并断言该全角字面。
  - 同时要求合规的条款：FR-019（`requirements.md:209`，`新写/修改的规范正文 MUST 遵守 ... Bilingual Expression`）；SC-008（`requirements.md:343`，`新增规范正文遵守 Bilingual Expression/...`）。glossary 是 coverage 封闭集中的 S1 现场词条面（`bilingual-expression.md:25,61`），glossary 为原地修改（非 dated record），`bilingual-expression.md:94` 的既有 dated record 豁免不适用。
  - 既有守卫 `tests/contract/test_bilingual_expression.py:233-238` 证明全角紧贴 fixture 明确期望 `rc=1` + `[full-width-parens]`，即该 error 是机制性失败信号，非 warning。
- **Rationale**: requirements/contracts/tasks 强制写入的字面（全角紧贴括号）正是 Bilingual Expression owner 明文判为不合规、且检查器判 `error`（rc=1）的形态；同时 FR-019/SC-008 又要求新增/修改的规范正文遵守 Bilingual Expression 并以检查输出为验收证据。两条 MUST 在执行期不可同时满足，且这是 Shared Strings 所有人（requirements）与 guideline owner（bilingual-expression.md）间的裁定问题，必须二选一（改 STR-007 为半角并全链重钉，或正式修订 guideline/检查器），不能留给实现静默违反。HIGH 成立。注：与 a2-F002 为同一根因，重复计数见末尾汇总。

---

## a2-F001

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - 规则原文：
    - C-02（`contracts/coordinate-grammar.contract.md:14`）：精确匹配 `file://` 后，余串 MUST 在**最后一个 `@`** 处切分 `<filepath>`（左）与 `<hash>`（右）；`<filepath>` MAY 含字面 `@`。
    - C-03（`:16`）：`<filepath>` 零转义字面承载，`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]` 均为字面字符，MUST NOT 编码/解码/规范化。
    - C-05（`:20`）：`<hash>` MUST NOT 为 reflog 选择符（`@{...}`）；其余违反判 `invalid-locator`（消息 `unsupported temporal expression`，exit 1）。
    - FR-006（`requirements.md:195`）同样同时规定 last-`@` 切分、filepath 可含字面 `@`，以及 `<hash>` MUST NOT 为 reflog 选择符（`@{...}`）；Edge Cases（`requirements.md:176`）把 `reflog HEAD@{1}` 列为判 [[STR-006]] 的 hash token 异常；V-04（`data-model.md:173`）、E-03（`:37`）、R-05（`research.md:58`）同样列入 reflog 拒绝；T-004 expected_sacrifice（`plan.md:120`）称 `hash 侧若含 @ 无法表达（自然判 invalid-locator）`。
  - 按契约算法内联 Python 复现输入 `file://src/app.py@HEAD@{1}`：
    - `rest = "src/app.py@HEAD@{1}"`；`last@ idx = 15`；`filepath = "src/app.py@HEAD"`；`hash = "{1}"`。
    - C-05 逐项检查 `{1}`：无 `:`/`#`/空白/控制字符；非 `base..head`；无 `~`/`^`；不含 `@{...}`（正则 `@\{[^}]*\}` 不匹配）；无 `?*[]\`；非前导 `-`、非斜杠边界、无 `//`、非 `.lock` 后缀；控制字符无 → 全部合法。
    - 路径安全：`src/app.py@HEAD` 非绝对/无前导 `/`、无前导 `./`、段 `['src','app.py@HEAD']` 无 `.`/`..`/空段、无尾斜杠、无反斜杠/NUL/控制字符 → 合法。
    - 分类：非 40/64 位小写 hex（非 `full-commit`），非 ≥4 位纯小写 hex（非 `abbreviated-commit`）→ `mutable-ref`。结论：`parse` 按契约返回成功（exit 0，filepath `src/app.py@HEAD`、hash `{1}`），**不会**判 `invalid-locator`。
  - 对照结构化输入 `{"filepath":"src/app.py","hash":"HEAD@{1}"}`：`hash` 原样为 `HEAD@{1}`，命中 C-05 `@{...}` → `invalid-locator`；即同一语义 token 在文本侧不可达、只在结构化侧可达，文本/结构化结果不对称。
  - 反向边界复现：`file://a@{1}/b@8824d1e9b03bd93e093583b029611e58a992ce77` → `filepath = "a@{1}/b"`、`hash = full40`（接受）——说明若为文本 `HEAD@{1}` 增加前置原始串 `@{` 检查，将会误拒 C-03 承诺的字面 filepath（`@`/`{`/`}` 不是路径安全拒绝字符）。
  - `tasks.md:207`（T019）仍直接要求实现 `hash token rules (... reflog ... → unsupported temporal expression)`，未给出切分前检查与字面 filepath 的边界，实现者无法同时满足 T019 与 C-02/C-03。
- **Rationale**: last-`@` 切分 + filepath 字面 `@` 使文本形式的 `HEAD@{1}` 永远不可能落入 `<hash>` 位置（右侧不可能含 `@`），因此 C-05/FR-006/Edge Cases/V-04/R-05/T-004 对文本 reflog 的 `invalid-locator` 断言在文本路径上不可达；实现者面对两种相反要求（拒绝文本 reflog vs 保护含 `@`/`{}` 的字面 filepath），需新增未定义的原始串规则或把规则限定到结构化输入，属需裁定的协议语义缺口。HIGH 成立。

---

## a2-F002

- **Verdict**: confirm
- **Severity_after**: HIGH（不变）
- **Independent_evidence**:
  - 契约侧逐字强制：C-42（`contracts/declaration-and-wiring.contract.md:20`）`首选双语术语 MUST 逐字为 文件时空坐标（File Space-Time Coordinate）（[[STR-007]]）... owner 的 Owner Declaration 与定义章首处 MUST 双语并列给出该术语`；C-45（`:26`）`glossary 既有 ... proposed 词条 MUST 原地更新为规范主术语 文件时空坐标（File Space-Time Coordinate）（[[STR-007]]）`。
  - 权威规则：`shared/guidelines/bilingual-expression.md:48`（全角 `（` `）` 紧贴词条即不合规）、`:55`（形态判定正则 `[^\s()（）]+\([^()\n]+\)` 仅半角）。
  - 检查器源码与只读实测均复现为 error：`scripts/python/bilingual-expression-check.py:261-265`（`judge_segments` 返回 `full-width-parens`）、`:349-351`（glossary S1 行 `emit(..., "full-width-parens", ...)`，`severity="error"`）；`python3 -B scripts/python/bilingual-expression-check.py --action scan --path .specify/glossary.md --json` → **rc=1**、`findings_count: 34`、line 216 `full-width-parens`（`Path-Time Positioning（文件路径的时空定位）`），line 202-204 同类。
  - 直接导入检查器复算：`judge_segments("文件时空坐标（File Space-Time Coordinate）")` → `[('full-width-parens', ...)]`；半角 `文件时空坐标(File Space-Time Coordinate)` → `[]`。
  - 验收面冲突：FR-019（`requirements.md:209`）、SC-008（`requirements.md:343`）要求新增/修改规范正文遵守 Bilingual Expression；STR-007（`:370`）与 Clarifications Q6（`:403`）把术语钉为全角；tasks T013（`tasks.md:190`）/T043（`:264`）要求写入并断言全角字面。
  - 注：当前 owner 文档首行仍为旧名称全角形态，`scan --path shared/definitions/path-time-positioning-definitions.md --json` 当前 rc=0/findings_count=0（因为检查面为 S2 `## ` 标题/S3 加粗行，旧 H1 未入判定）；但 glossary 为 S1 现场面，更新后的 Canonical 必报 `full-width-parens`（前项已复现）。
- **Rationale**: 与 a1-F002 为同一根因的契约侧复述（C-42/C-45 把全角字面升级为合同条款），证据独立复现且全部成立。要求「逐字写入 STR-007 全角形态」与「新写/修改规范正文遵守 Bilingual Expression 且检查器 rc=0/无 error」不可同时满足，需在 requirements/契约或 bilingual-expression owner 层正式裁定。HIGH 成立；与 a1-F002 合并去重后为 1 个独立根因。

---

## 汇总

| Finding | Verdict | Severity_after | 备注 |
|---------|---------|----------------|------|
| a1-F001 | confirm | HIGH | FR-013/SC-004 vs T-005/C-30/Complexity Tracking 第二份值域副本冲突 |
| a1-F002 | confirm | HIGH | STR-007 全角 vs Bilingual Expression/检查器（与 a2-F002 同根） |
| a2-F001 | confirm | HIGH | last-`@` 切分使文本 reflog 拒绝不可达 |
| a2-F002 | confirm | HIGH | C-42/C-45 全角 vs Bilingual Expression/检查器（与 a1-F002 同根） |

- **confirm**: 4
- **downgrade**: 0
- **reject**: 0
- **去重后独立 HIGH 缺陷**: 3（a1-F001、a2-F001，以及 a1-F002 ≡ a2-F002）

ANOMALY: 未发现异常
