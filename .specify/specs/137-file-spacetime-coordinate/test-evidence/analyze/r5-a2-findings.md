# Analyze R5 Worker a2 Findings — 137-file-spacetime-coordinate

- **Worker**: a2（R5 复跑；只读分析，叶子）
- **读域**: `plan.md`、`contracts/coordinate-grammar.contract.md`（C-01…C-16）、`contracts/engine-interface.contract.md`（C-17…C-37）、`contracts/declaration-and-wiring.contract.md`（C-38…C-52）、`data-model.md`、`research.md`、135 现状 owner/fact/engine（只读基线对照）；权威参照：`.specify/constitution.md`、`.specify/shared/guidelines/{one-source-of-truth,closed-set-claims,bilingual-expression}.md`、`.specify/shared/workflow/acceptance-hardening.md`、brief `brief-requirements.md`
- **分析时点**: 2026-12-23（工作树 HEAD `53c726b74`，已含 repair-r4）
- **扫描范围摘要**:
  - 条款计数复核：3 份契约 `md-bold-closed`，条款 16 / 21 / 15，C-01…C-52 连续无缺号、无重复；数据模型 E-01…E-10 / I-01…I-13 / V-01…V-20 齐全；plan 引用的 C/E/I/V 编号均可解析；FR-01…FR-22 与 SC-001…SC-010 在读域引用无缺号。
  - `plan.md` EAS 表 27 行（standard-spec-stage 10 / feature-delivery 9 / pinned-test 6 / lifecycle-target 2，27 唯一路径），与 plan 正文计数一致；Fact Impact Sweep F-1…F-12 字段齐备；Decision Tensions T-001…T-005 六字段齐备；Execution Premises EP-001…EP-007；Inherited Blockers 14 行与 `research.md` M-13 计数一致，引用行读数逐条复核通过。
  - 镜像义务：`shared/definitions/path-time-positioning-definitions.md`、`shared/declarations/facts/path-time-positioning.yaml`、`scripts/python/path-time-positioning.py` 与各自 `.specify/` 镜像 `cmp` 逐字节一致；`sync-mirrors.py --check` rc 0；`regen-command-copies.py --check` rc 0；`shared/declarations/contract.yaml` 122 行且末行原样。
  - 基线声明复核：135 owner 209 行/46,813 字节、fact 56 行/1,505 字节、engine 1,421 行/52,494 字节、contract.yaml 122 行，均与 `research.md` M-03 相符；C-47 的 16 接线源、C-49 的 6 守卫、C-50 的 3 声明消费者守卫路径全部在位。
  - 宪法/验收权威复核：宪法 v1.23.0 共 26 原则（I…XXVI），plan Constitution Check 26 行同序；Execution Premises / Inherited Blockers 的列名与取值域、依赖集声明形态符合 `acceptance-hardening.md`。

## R4 修复独立复核（非 finding；均确认闭合）

1. **E-04 成功记录 `result` 约束**：`data-model.md:45,53,69` 对 resolve 成功记录与 check 逐项成功记录均固定 `result = resolved`，失败走独立失败记录形状；与 `contracts/engine-interface.contract.md:24`（C-23）、`:26`（C-24）及 `data-model.md:182`（V-11）一致。**已闭合**。
2. **C-32 小写范围**：`contracts/engine-interface.contract.md:42` 明确仅「对象标识（commit/blob 等 Git 对象 ID）」以规范小写 hex 输出，filepath/locator/hash 按 C-03/C-09 原样保真、不做大小写折叠或 Unicode 归一化；`data-model.md:57,72` 的 `hash` 标注为未归一化输入 token，读域内无残留「路径小写化」表述（全量 grep `小写|lowercase|规范小写` 核对）。**已闭合**。
3. **hash 动作面（E-06 / C-10 / C-20）**：`data-model.md:99`、`contracts/coordinate-grammar.contract.md:30`（C-10）、`contracts/engine-interface.contract.md:18`（C-20）、`:24`（C-07）、`:26`（C-08）、`research.md:41`（R-02）、`data-model.md:177`（V-06）一致：`format` 仅接受完整小写 40/64 位 hex（拒缩写/可变 ref/大写混合 hex）；`resolve` 按 E-03/C-05 词法接受三类时间输入（含大写/混合 hex 属 `mutable-ref`，不施 C-08 规范形限制）。**已闭合**。
4. **E-04 resolve 失败形状**：`data-model.md:77` 的定位符失败 `{schema_version, action:"resolve", result, input_form, locator?(仅 text 输入), message}` 与环境失败 `{schema_version, action:"resolve", result, message}` 与 `contracts/engine-interface.contract.md:24`（C-23）、`research.md:48`（R-03）、`data-model.md:182`（V-11）一致。**已闭合**。

## Findings

### r5-a2-F001

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/data-model.md:77-79`（E-04）；`.specify/specs/137-file-spacetime-coordinate/data-model.md:186`（V-15）；对照 `contracts/engine-interface.contract.md:26`（C-24）
- **Evidence**:
  - C-24：check 环境失败 JSON 为 `{schema_version, action:"check", result, message}`（无 `results`），text 模式为单行 `check: <result>: <message>`（无逐项行与 summary 行）。
  - `data-model.md:77`（R4 新增）只给出 resolve 的环境失败形状 `{schema_version, action:"resolve", result, message}`；`:79` 只描述 check 正常信封 + 逐项失败；V-15（`:186`）仅写「`not-a-git-repo`/`unreadable`（结果信封 exit 2）」，未列 check 环境失败信封形状。
  - 另 `data-model.md:77,79` 用「9 值闭集中的非 `resolved` 类别」总称失败 `result`，未区分定位符级失败记录（6 个定位符级类别）与结果信封环境失败记录（`not-a-git-repo`/`unreadable`）。
- **Description**: data-model 逻辑模型在 R4 补齐 resolve 失败形状后，仍缺 `check` 环境失败信封（C-24 已定义）的显式形状；不是契约冲突（C-24 为权威且完整），属逻辑模型的同主题残余覆盖缺口，且失败类别集合的枚举口径偏宽。
- **Recommendation**: 在 E-04 补一行 `check` 环境失败形状 `{schema_version, action:"check", result, message}`（无 `results`，text 单行无 summary），并将定位符级/环境级失败 `result` 的允许集合分别写明（或指向 C-24/C-27）；V-15 同步指向该形状。

### r5-a2-F002

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/contracts/coordinate-grammar.contract.md:20`（C-05）、`:26`（C-08）；`contracts/engine-interface.contract.md:28`（C-25）；`data-model.md:175,177`（V-04/V-06）；`data-model.md:99`（E-06）
- **Evidence**:
  - C-05 明确：`<hash>` 位置含 `#`/`[` → 消息 `selector is not part of a file coordinate`，其余 hash token 违反 → 消息 `unsupported temporal expression`；并点名结构化 `{"filepath":"src/app.py","hash":"HEAD@{1}"}` 判 `invalid-locator`（消息 `unsupported temporal expression`，exit 1）。
  - C-08 明确：`format` 拒绝「缩写提交、可变 ref、大写/混合十六进制或 hash 含 `#`/`[` 等非法字符（含 selector 形态）→ `invalid-locator`（退出 1，消息 `non-canonical temporal component` / `selector is not part of a file coordinate`）」。
  - C-10（`:30`）/C-20（`:18`）/E-06（`:99`）只写「任一动作遇 C-05 非法 token → `invalid-locator`」，未规定 `format` 遇 C-05 非法但非 `#`/`[` 的 token 时消息模板归属。
  - 例：`format --structured '{"filepath":"src/app.py","hash":"HEAD@{1}"}'` 或 `hash:"a:b"` 同时落入 C-05（`{`/`}`、`:` → `unsupported temporal expression`）与 C-08「等非法字符 / 可变 ref」（`non-canonical temporal component`）的字面射程；C-25 同时收录两条模板且仅对 `missing scheme prefix 'file://'` 标注动作范围，未给动作面映射。
- **Description**: 契约级错误消息模板存在动作面覆盖重叠：`format` 对 C-05 非法 hash token 应由哪条固定模板承载未钉死。结果类别（`invalid-locator`）与退出码（1）一致，不是行为矛盾；但 C-19 声明守卫按模板断言，消息模板是契约的一部分，实现与守卫需有唯一可判定映射。
- **Recommendation**: 在 C-08/C-25（并同步 E-06/V-06 与计划守卫重钉说明）明确优先级：① hash 位置含 `#`/`[`（含 selector 形态）→ `selector is not part of a file coordinate`；② C-05 词法非法 token（`:`/`{`/`}`/空白/区间/相对表达式/通配/反斜杠/前导 `-` 等）→ `unsupported temporal expression`；③ 通过 C-05 词法但非完整小写 40/64 hex（缩写/可变 ref/大写混合 hex）的 `format` 拒绝 → `non-canonical temporal component`。

### r5-a2-F003

- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:378`（Fact Impact Sweep「遗漏节点等价裁决」`test_path_safety_rejections` 行）；对照 `contracts/coordinate-grammar.contract.md:16,18`（C-03/C-04）
- **Evidence**:
  - plan 行 378：`f"{FULL40}:a/%2e%2e/b"` 的 `malformed escape sequence` 断言改写为「零转义等价（`%2e%2e` 按字面三字符处理，C-03）与 `..`/路径安全分类断言（`unsafe-path`）」。
  - C-03：本协议无百分号解码层，`%` 等按字面承载，`%25`/`%23` 为字面三字符；C-04：路径安全只拒绝前导 `/`、前导 `./`、`.`/`..` 段、空段、尾 `/`、`\`、NUL/控制字符。
  - 按 C-03/C-04，`file://a/%2e%2e/b@<full40>` 的 filepath 为字面 `a/%2e%2e/b`（段 `a`、`%2e%2e`、`b` 均安全），应 `parse` 成功、不得判 `unsafe-path`；只有含真实 `..` 段的 `file://a/../b@<full40>` 才判 `unsafe-path`。
- **Description**: 计划行的同一句把同一夹具 `a/%2e%2e/b` 的「零转义字面（C-03）」重钉与「`..`/路径安全（`unsafe-path`）」断言相连，未明示二者分属不同输入；按字面执行可能把 `%2e%2e` 字面路径误断言为 `unsafe-path`，与 C-03 零转义 settled 设计冲突（契约本身无歧义，属计划重钉说明的歧义）。
- **Recommendation**: 在 plan 该行明确拆分两个输入：`file://a/%2e%2e/b@<full40>` 断言 `parse` 成功且 `filepath == "a/%2e%2e/b"`（字面 `%` 不触发 `malformed escape sequence`）；`file://a/../b@<full40>` 保留 `unsafe-path` 断言；避免把 `unsafe-path` 挂在 `%2e%2e` 字面夹具上。

### r5-a2-F004

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/contracts/coordinate-grammar.contract.md:22`（C-06）、`.specify/specs/137-file-spacetime-coordinate/contracts/engine-interface.contract.md:52`（C-37）；对照 `contracts/coordinate-grammar.contract.md:16,20`（C-03/C-05）
- **Evidence**:
  - C-03 将 `[`/`]`、`#`、`{`/`}` 等列为 filepath 普通字面字符，并给出 `file://a@{1}/b@<full40>` 合法例；C-05 明确 `#`/`[` 的 selector 拒绝限定在 `<hash>` 位置（「`<filepath>` 中的字面 `#` 只作文件名字符，不构成 selector」）。
  - C-06 写「任何 selector 形态输入在 `parse`、`resolve`、`check` 中 MUST 一律判 `invalid-locator`」；C-37 写「任何 selector 形态文本输入 MUST 判 `invalid-locator`」，均未带 `<hash>` 位置限定。
- **Description**: 概括性措辞未复述 C-05 的位置范围；若读成对 filepath 字面 `[`/`]`/`#` 也做 selector 形态拒绝，会与 C-03 零转义字面路径（settled 设计）产生字面张力。按 C-03/C-05 的明确规则应可统一解释，属措辞范围不严。
- **Recommendation**: 在 C-06/C-37 的 selector 表述后补「（`#`/`[` 出现在 `<hash>` 位置或坐标尾部，或 `[#<selector>]` 位于该位置）」的范围限定，与 C-05 对齐；不改动 settled 语义。

### r5-a2-F005

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:57`（Constitution Check XVI）、`:236`（Fact Impact Sweep Reading）、`:449`（Deliberate deviations (4)）；对照 brief `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/137-file-spacetime-coordinate/brief-requirements.md:31`
- **Evidence**:
  - brief 行 31 实际表述：「`fact` 键名保持不变以免破坏 `contract.yaml` 122 行登记与既有 declaration_facts 消费者；……具体键集在 plan 阶段设计并同步更新 `test_path_time_positioning_declarations.py` 等守卫」——即预告既有 declaration_facts 消费者**不被破坏**，需更新的是本特性 declarations 守卫。
  - plan 行 449 写：「brief 预判 3 个声明消费者守卫需重钉 statement 成员，实测它们仅钉登记键/行数且 fact 键与 122 行不变 → coincidental 零改动」；行 57/236 同样把「3 消费者守卫无需重钉」归为「校正 brief 陈旧前提」。
- **Description**: plan 对 brief 预判的转述与 brief 原文不符（brief 并未预判 3 个声明消费者守卫需重钉；实测结论 coincidental 零改动本身正确）。属偏差披露的准确性/措辞问题，不影响设计或实现。
- **Recommendation**: 修正 plan 三处措辞，如实说明 brief 已预期既有 `declaration_facts` 消费者不受影响（实测一致），仅「同步更新 `test_path_time_positioning_declarations.py` 等守卫」落为本特性 6 守卫重编；或删去对该 brief 预判的归因。

### r5-a2-F006

- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/data-model.md:28`（E-02）、`:139`（E-09 revision-unresolvable 行）、`:143`（E-09 not-a-git-repo 行）；对照 `contracts/coordinate-grammar.contract.md:16,38,40`（C-03/C-14/C-15）与 `data-model.md:183,186`（V-12/V-15）
- **Evidence**:
  - E-02 `value` 的零转义列举写「`#`/`:`/`@`/`%`/空格/Unicode/`[`/`]` 字面」，未列 `{`/`}`；C-03 与 E-03（`:37`「filepath 侧 `{`/`}` 为字面字符」）均明确包含 `{`/`}`。
  - E-09 `revision-unresolvable` 触发清单为「完整 ID 长度不符对象格式/缩写歧义/非 commit/annotated tag 剥离失败」，未列「ref 不存在」；C-15（`:40`）与 V-12（`:183`）均列「ref 不存在」。
  - E-09 `not-a-git-repo` 触发清单为「非 Git/非根/子目录/不存在」，未列「非目录」；C-14（`:38`）与 V-15（`:186`）均含「非目录」。
- **Description**: data-model 的摘要/示例性清单省略了权威条款已列出的若干成员；不构成冲突（C-03/C-14/C-15/V-12/V-15 已完整定义），但作为逻辑模型摘要存在可改进的覆盖一致性。
- **Recommendation**: 在 E-02 字面列举补 `{`/`}`；在 E-09 两行触发清单分别补「ref 不存在」与「非目录」，与 C-14/C-15/V-12/V-15 对齐（或改用指针措辞避免重复枚举）。

## 汇总

| 严重度 | 计数 |
|--------|------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 3 |
| LOW | 3 |

- **零发现声明**: CRITICAL 无发现；HIGH 无发现（R4 的 2 HIGH + 2 sibling 已独立复核闭合，见「R4 修复独立复核」；未发现读域内新的跨制品语义不一致或关键覆盖缺口）。
- 本轮 MEDIUM/LOW 均为非阻断项（消息模板映射、逻辑模型形状摘要、计划重钉措辞与摘要清单完整性），不影响 C-01…C-52 连续性与协议语义闭集。
