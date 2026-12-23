# Feature 137 — Analyze repair-r3（整体性一致性修复）

- **worker**: analyze repair-r3 执行者（叶子；不派发驱动、不写状态脊、不加载驱动/循环技能）
- **日期**: 2026-12-23
- **worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate`
- **baseline HEAD**: `e10a1cd01`（repair-r2 之后）
- **输入 findings**: `test-evidence/analyze/verify-r3.md`（confirm 5 HIGH：r3-a2-F001…F005；downgrade 1 MEDIUM：r3-a3-F001）与 `r3-a2-findings.md`、`r3-a1-findings.md`、`r3-a3-findings.md`
- **协议边界**: 未改变协议设计（仍 `file://<filepath>@<hash>`、last-`@` 切分、零转义、9 类结果、结构化 `{filepath, hash}`）；仅做跨制品一致性、分层区分、sweep 覆盖与错误消息分类修复
- **门读数**: 见 `test-evidence/repair-r3-gates.txt`（全部 blocking 门 rc=0）

**结论**: **5/5 confirmed HIGH + 1 downgraded MEDIUM 已关闭**（r3-a2-F001、r3-a2-F002、r3-a2-F003、r3-a2-F004、r3-a2-F005、r3-a3-F001）；四个关键区分已全局确立并完成自洽扫描，无新增级联。

---

## 1. 四个关键区分的全局落点清单

### 区分 1 — 文本形态 vs 结构化形态
- **规则**: 规范文本形态恰含三部分（固定协议前缀 `file://` + 仓库根相对 `<filepath>` + Git 版本标识 `<hash>`，`@` 分隔）；结构化值恰为两键 `{filepath, hash}`，协议前缀由协议固定、不是字段/不参与键集；携带 `locator`/`prefix`/`anchor`/`selector`/`content_identity` 等未知键 → 畸形结构化输入 exit 2。
- **落点**:
  - `contracts/coordinate-grammar.contract.md:22`（C-06 两形态分开表述）、`:30`（C-10 未知键含 removed + `locator`/`prefix`）；
  - `contracts/engine-interface.contract.md:18`（C-20 未知键列表同步）；
  - `contracts/declaration-and-wiring.contract.md:18`（C-41 规范文本形态三部分 + 结构化两键说明）；
  - `requirements.md:194`（FR-005 两形态分开表述）、`:105`（US2 场景 2 文本/结构化分别表述）、`:266`（Key Entities 文本三部分 + 结构化两键）、`:196`（FR-007 未知键含 `locator`/`prefix`）；
  - `data-model.md:13`（E-01 文本形态三部分 + 结构化两键）、`:99`（E-06 未知键含 `locator`/`prefix`）、`:176`（V-07 同步）；
  - `tasks.md:20`（DoD-2）、`:187`（US1 Goal）、`:191`（T014 definition 文本形态/结构化两键）、`:174`/`:175`/`:225`（未知键列表同步）；
  - `research.md:41`（R-02 未知键列表同步）。
- **读数**: 全规格检索 `坐标文本语法与结构化模型` = 0 命中；`恰含三部分/三部分组成` 仅存于文本形态限定句（要求文本三部分的落点均与「结构化值恰为两键」同句或近邻）。

### 区分 2 — 各动作的结构化输入面权限
- **规则**: `parse`=仅文本（禁 `--structured`，C-18/C-19）；`format`=仅结构化（禁 `--locator`/`--repo`）；`resolve`=文本或结构化；`check`=仅文本多 `--locator`（禁 `--structured`，C-12）。
- **落点**: `contracts/engine-interface.contract.md:14`（C-18 显式列出四动作输入面）；`plan.md:377`（F-11 `test_bare_at_rejected_as_unsupported_temporal` 正例改由 `resolve` 结构化面承载，或 `parse` 文本面 `file://src/app.py@a@b` 验证 last-`@` 切分）；`tasks.md:175`（T007 同裁决；`parse`/`check` accept no `--structured`）；`contracts/coordinate-grammar.contract.md:34`（C-12 原有「结构化仅限 `format`/`resolve`，`check` 禁止 `--structured`」保持不变）。
- **读数**: 全规格检索 `parse`/`check` 接受结构化的指令 = 0；仅存否定式「禁 `--structured`」表述。

### 区分 3 — CLI 用法层 vs 运行时发射层（事实校验三分层）
- **规则**: 层 A1=CLI 用法/选项矩阵（协议接口契约，fact 加载前按 C-28 校验，`--action {parse,format,resolve,check}` 合法选项域允许硬编码，`_validate_matrix` 选项域元组属此层）；层 A2=schema/键集/类型 + 协议标量常量（顶层/statement 6 键、`canonical_form_tokens` `file://`/`@`、`exit_codes` 0/1/2，允许且必须）；层 B=运行时发射/分类词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations` 仅来自该次 fact 读取，无硬编码并行成员表、无集合/键集合相等断言；「无第二份硬编码值域副本」专指层 B）。`--action bogus` + 损坏 fact 先报 usage 错误 `invalid choice for --action: bogus`（exit 2）。
- **落点**:
  - 契约: `contracts/engine-interface.contract.md:14`（C-18 A1 说明）、`:34`（C-28 固定顺序标注 A1/A2/B）、`:38`（C-30 三层完整重写 + 典型顺序读数）、`:71`（C-30 可追溯性行）；
  - plan: `:55`（宪法 XIV）、`:123-132`（T-005 六字段三层重写）、`:437`（Complexity Tracking）；
  - requirements: `:127`（US4 概述）、`:137`（US4 场景 3）、`:180`（Edge 事实与登记）、`:203`（FR-013）、`:272`（Key Entities Declaration Fact）、`:289`（A-11）、`:305`（RS-002）、`:308`（RS-005）、`:339`（SC-004）、`:404`（Clarification Q7）；
  - research: `:17`（M-04）、`:64-66`（R-07 标题与正文）、`:78`（R-10）；
  - data-model: `:165`（I-12）、`:187`（V-18，含超集/子集方向精确化）；
  - feature-ref: `:23`；quickstart: `:211`（S-6 标题）；checklist: `:71`（CHK030）；
  - tasks: `:22`（DoD-4）、`:15`/`:169`/`:235`/`:250`/`:383`（泛化措辞统一为三层）、`:175`（T007）、`:239`（T029）、`:243`（T033）、`:263`（T042）。
- **读数**: 全规格检索旧「层 A（非 A1/A2）/ layer A（非 A1/A2）」二分层措辞 = 0；`分层启动校验`/`分层校验` 残留 = 0（全部统一为三层/分三层）；「无第二份硬编码值域副本」均显式限定层 B。

### 区分 4 — 错误消息分类 taxonomy
- **规则**: 缺前缀 → `missing scheme prefix 'file://'`；hash 含 `#`/`[` → `selector is not part of a file coordinate`；其余非法 hash token（区间/相对/reflog/通配/`]`/反斜杠等）→ `unsupported temporal expression`；路径安全 → `unsafe-path` 模板；schema 级 → exit 2 诊断。
- **落点**: `contracts/coordinate-grammar.contract.md:20`（C-05）、`:26`（C-08）、`:30`（C-10）；`contracts/engine-interface.contract.md:28`（C-25；并把旧模板族名笔误 `anchor-resolvable` 更正为 `anchor-unresolvable`）、`:16`（C-19）、`:18`（C-20）；`data-model.md:172-173`（V-03/V-04）、`:176`（V-07）；`requirements.md:176`（Edge hash token 异常补消息分类）、`:194`（FR-005）；`plan.md:379`（F-11 rejected 逐 token 分类）；`tasks.md:174`（T006 rejected 分类）。
- **读数**: 全规格检索 `foo[0]` 与 `unsupported temporal expression` 同句仅剩「`foo[0]` → selector 消息」表述；误分类 = 0。

---

## 2. 6 条 findings 修复位置与读数

### 2.1 r3-a2-F001（HIGH）— C-06/FR-005 文本三部分 vs 结构化两键互斥
- **修复**: `contracts/coordinate-grammar.contract.md:22`（C-06）改为文本形态三部分 + 结构化值两键 `{filepath, hash}`（前缀协议固定、非字段/不参与键集；`locator`/`prefix` 等未知键 exit 2）；`requirements.md:194`（FR-005）同句分开表述；同步 C-10/C-20/E-06/V-07/FR-007/FR-013 等未知键清单、C-41、US2 场景 2、Key Entities、tasks DoD-2/US1 Goal/T014、research R-02。
- **读数**: `坐标文本语法与结构化模型` = 0；C-06/C-08/C-10/C-20/E-06 关于结构化键集/前缀的陈述完全一致（两键闭集，前缀非字段）。

### 2.2 r3-a2-F002（HIGH）— F-11 要求 `parse` 收结构化
- **修复**: `plan.md:377`（等价裁决）删除「`parse` 接受结构化」；正例改由 `resolve` 的结构化输入面承载——结构化 `{"filepath":"src/app.py","hash":"a@b"}` 在 `resolve` 按 C-05/E-03/C-20 词法接受（断言不被判 `invalid-locator`，结果 `resolved` 或 `revision-unresolvable` 取决于 ref）；另文本 `parse` 正例 `file://src/app.py@a@b` 断言 `parse` 成功且 `filepath == "src/app.py@a"`、`hash == "b"`，与结构化 hash 含 `@` 的词法接受一致；写明 `parse`/`check` 仅文本输入面禁 `--structured`、`format` 要求完整小写 hex；`tasks.md:175`（T007）同步。
- **读数**: 全规格检索 `parse` 收结构化正例表述 = 0；`resolve` 结构化面与文本 last-`@` 切分两正例在位。

### 2.3 r3-a2-F003（HIGH）— F-11 rejected token 消息误归
- **修复**: `plan.md:379` 逐 token 给出正确消息——含 `#`/`[` 的 hash 侧 token（现有列表 `foo[0]`，及任意含 `#`/`[` token）→ `invalid-locator` + `selector is not part of a file coordinate`；`base..head`、`HEAD~1`、`HEAD^`、`HEAD~2`、`HEAD^2`、`HEAD@{1}`、`@{u}`（文本 `file://src/app.py@@{u}` 末位切分 hash `{u}`）、`-foo`、`/foo`、`foo/`、`a//b`、`foo.lock`、`foo bar`、`foo?`、`foo*`、`foo\bar` → `invalid-locator` + `unsupported temporal expression`；`format` 非规范 token 保留 `non-canonical temporal component`（含 `#`/`[` 时按 C-05/C-08 取 selector 消息）与成功用例 `locator` 断言；`requirements.md:176`、`tasks.md:174` 同步分类。
- **读数**: 逐 token 映射与 C-05/V-03/V-04/C-25 一致；`foo[0]` 误归 `unsupported temporal expression` = 0。

### 2.4 r3-a2-F004（HIGH）— `test_pin_audit_compatibility_unchanged` 旧消息断言未入 sweep
- **修复**:
  - `plan.md:365-374`：新增 **F-12** 搜索组（旧错误消息模板；raw 56 行：grammar 31 / engine 25；其中未被 F-1…F-11 命中的旧消息模板行 37 行 = grammar 22 / engine 15，分布于 9 个 grammar 节点 + 4 个 engine 节点；**新增 affected 节点 `test_pin_audit_compatibility_unchanged`（grammar.py:824-847，line 847）**），裁决：pin-audit owner 字节哈希、`_heading_texts`、`_resolve_locator(workspace, "doc.md#Heading", ...)` 行为保留；引擎 `parse("doc.md#Heading")` 仍判 `invalid-locator`（exit 1），消息由 `missing temporal/path separator ':'` 重钉为 `missing scheme prefix 'file://'`（C-01/C-25）；其余 12 个节点已在 F-1/F-2/F-10/F-11 命中清单，旧消息模板断言按 C-25 新模板重钉；
  - `plan.md:246`/`:259`：删除「保留 pin-audit 兼容测试不变」不实声明，精确限定为 owner 字节哈希与 `_resolve_locator("doc.md#Heading")` 行为保留 + 同节点引擎消息重钉；
  - `plan.md:236`（Reading）更新 F-1…F-12 及 F-12 读数；`:380-381`（其余节点）纳入 F-12 与 `test_pin_audit_compatibility_unchanged`；
  - `tasks.md:9`/`:43`/`:75-76`/`:81`/`:84`/`:114`（Basis/Plan-Derived Coverage/Sources/Fact Impact Sweep/premise 快照）与 `:174-175`（T006/T007）同步；`:114` premise 快照与 plan 236 行 `cut -c1-420` 逐字一致；
  - `research.md:27`（M-12）、`:78`（R-10）、`:83`（R-11）同步；`feature-ref.md` 无反向声明；
  - `test-evidence/fact-impact-sweep.txt` 新增 F-12 块（56 行原始命中完整列表 + classification 注记，文件 733 行）；`test-evidence/plan-derived-coverage.txt` 更新 F-12 22/15 读数与 repair-r3 注记。
- **读数**: F-12 raw = 56（grammar 31 / engine 25）；未被 F-1…F-11 命中 = 37（grammar 22 / engine 15）与 verify-r3 一致；`test_pin_audit_compatibility_unchanged` 在三处（plan F-12 / tasks 行 29 / research R-11）可检索；全规格「pin-audit 兼容测试不变 / pin-audit 兼容断言保留 / pin-audit 兼容不变」= 0。

### 2.5 r3-a2-F005（HIGH）— CLI 用法层 vs 运行时发射层交叉冲突
- **修复**: 按区分 3 在 C-18（`:14`）、C-28（`:34`）、C-30（`:38`/`:71`）、T-005（`plan.md:123-132`）、FR-013（`requirements.md:203`）、SC-004（`:339`）及全部关联落点写明三层 A1/A2/B；明确 `--action {parse,format,resolve,check}` 合法选项域为协议接口固定常量、`_validate_matrix` 选项域元组属层 A1（允许硬编码，不是第二份成员词表）；「无第二份硬编码值域副本」专指层 B；`--action bogus` + 损坏 fact 先报 usage 错误。
- **读数**: 全规格 `层 A`/`layer A` 二分层旧措辞 = 0；C-18/C-28/C-30/T-005/FR-013/SC-004/M-04/I-12/T033 十处明确三层；`_validate_matrix` 在 A1/层 B 的归属在 C-30 与 T-005 中一致。

### 2.6 r3-a3-F001（MEDIUM，verify-r3 downgrade）— T056 关账交叉引用错位
- **修复**: `tasks.md:288`（T056）：`belongs to close-out T060` → `belongs to close-out T061`（T060 为候选树 C 记录式硬门，两载体仍读 `Planned`；T061 为 Close-out B `Planned → Implemented` 翻转）。
- **读数**: 全任务表检索 `close-out T060` = 0；任务 ID 引用复核：61 任务行，引用缺失任务 ID = 0；`blockedBy` 自 T061 传递闭包可达 61/61（missing=[]）；Plan-Derived Coverage 27 EAS 成员 + 6 affected pinned-test 文件覆盖不变。

---

## 3. 全局自洽扫描结果（提交前）

| # | 扫描项 | 结果 | 读数 |
|---|--------|------|------|
| ① | 混淆文本/结构化形态 | 清零 | `坐标文本语法与结构化模型` 0；`三部分` 仅限文本形态限定句；未知键 `locator`/`prefix` 在 C-06/C-08/C-10/C-20/E-06/V-07/FR-005/FR-007/FR-013/tasks 同步 |
| ② | `parse`/`check` 收结构化 | 清零 | 全规格仅存否定式「禁 `--structured`」；F-11 正例仅 `resolve` 结构化面 + `parse` 文本面 |
| ③ | CLI 用法层与层 B 混淆 | 清零 | 二分层旧措辞 0；`分层启动校验`/`分层校验` 0（统一三层）；「无第二份硬编码值域副本」均限定层 B；A1/A2/B 在 10+ 落点一致 |
| ④ | 错误消息误分类 | 清零 | `foo[0]` → selector 消息；其余 rejected token → `unsupported temporal expression`；C-25 旧模板族名笔误修正 |
| ⑤ | 旧协议措辞残留（相等断言/第二份副本/旧消息模板） | 清零（仅剩否定句/搜索模式/历史反题） | `相等断言` 仅否定禁令与 T-005 反题、M-04 135 现状；`启动断言` 0；`anchor-resolvable` 0；旧消息模板仅存于 F-12 pattern/旧断言描述与 sweep 证据 |
| ⑥ | 任务交叉引用错位 | 清零 | T060→T061 修正；61 任务 ID 全可解析；`blockedBy` 闭包 61/61；覆盖表 27+6 不变 |

---

## 4. PLAN-EDIT 声明（plan-owned minor 一致性修复）

- `PLAN-EDIT: plan.md — r3-a2-F005（T-005 六字段三层重写、Constitution VI/XIV 描述与 Complexity Tracking 三层口径）+ r3-a2-F003/F002（F-11 等价裁决逐 token 消息分类、`test_bare_at_rejected_as_unsupported_temporal` 正例改 resolve 结构化面 + parse 文本面）+ r3-a2-F004（Reading F-1…F-12、F-1/F-2 pin-audit 措辞精确化、新增 F-12 搜索组与 `test_pin_audit_compatibility_unchanged` 重钉裁决、其余节点清单）+ r3-a2-F001（F-5 相关结构化两键表述同步）；分类=minor`
- `PLAN-EDIT: contracts/coordinate-grammar.contract.md — r3-a2-F001（C-06 文本三部分 vs 结构化两键分开表述）、C-10 未知键含 locator/prefix；分类=minor`
- `PLAN-EDIT: contracts/declaration-and-wiring.contract.md — r3-a2-F001（C-41 owner 章节内容明确规范文本形态三部分与结构化两键）；分类=minor`
- `PLAN-EDIT: contracts/engine-interface.contract.md — r3-a2-F005（C-18/C-28/C-30 三层、traceability 行与头部措辞）+ r3-a2-F001（C-20 未知键含 locator/prefix）+ 区分 4（C-25 旧模板族名笔误修正）；分类=minor`
- `PLAN-EDIT: data-model.md — r3-a2-F001（E-01/E-06/V-07 两形态与未知键）+ r3-a2-F005（I-12/V-18 三层与超集/子集方向精确化）；分类=minor`
- `PLAN-EDIT: research.md — r3-a2-F005（M-04/R-07/R-10 三层）+ r3-a2-F004（M-12/R-10/R-11 F-12 与 pin-audit 措辞）+ r3-a2-F001（R-02 未知键）；分类=minor`
- `PLAN-EDIT: feature-ref.md — r3-a2-F005（引擎交付根绑定三层启动校验措辞）；分类=minor`
- `PLAN-EDIT: quickstart.md — r3-a2-F005（S-6 标题三层启动校验）；分类=minor`

**非 plan-owned 一致性修正（允许类）**:
- `requirements.md`：r3-a2-F001（FR-005/US2-2/Key Entities/FR-007）、r3-a2-F005（US4 概述/场景 3/Edge/FR-013/Key Entities/A-11/RS-002/RS-005/SC-004/Q7）、区分 4（Edge hash token 异常）。
- `tasks.md`：r3-a2-F004（Basis/Plan-Derived Coverage 行 29–30/Sources/Fact Impact Sweep/premise 快照/T006/T007）、r3-a2-F002（T007 正例）、r3-a2-F005（DoD-4/T007/T029/T033/T042 及泛化三层措辞）、r3-a3-F001（T056 → close-out T061）、r3-a2-F001（DoD-2/US1 Goal/T014/未知键列表）。
- `checklists/requirements-quality-2026-12-23.md`：CHK030 三层措辞。
- `test-evidence/fact-impact-sweep.txt`、`test-evidence/plan-derived-coverage.txt`：F-12 原始命中与覆盖读数。

---

## 5. 门读数、并发读数与 residue

- **确定性门**（`test-evidence/repair-r3-gates.txt`）：validate-requirements `0 error / 0 warning`（407 行，status ok）；validate-decision-tensions `status ok`（5 records，480 行，0/0）；clause_extract `16/21/15` 共 52 连续（C-01…C-52）；validate-tasks `PASS — 0 error / 0 warning`（61 tasks）；account-clause-coverage `claimed 52 / FR 22/22 / uncovered-beyond-baseline 0 / status ok`；decomposition-check `--mode tasks` `decision=proceed`（22 FR / 61 tasks）；pre-analyze-check `--stage tasks` / `--stage plan` 均 `decision=pass errors=0 advisories=10`；sync-mirrors `--check` rc=0（templates 23 / skills external 540 / internal 163 / agents 20 / scripts 146 / shared 152 byte-identical + 6 projection ok）；validate-checklist `0 error / 0 warning`（104 行/40 items）；`git diff --check` rc=0；task refs 61/61、missing=0、closure 61/61；snapshot `plan.md:236` == `tasks.md:114` True；gitignore-gate classify 候选路径 verdicts 见 gates 文件 § 13。
- **并发读数**: `requested=24` / `effective=1` / `effective_reason=single-unit`。
- **residue**: 本轮前 24 条（MEDIUM 10 / LOW 14）；R3 新 findings 未关闭者 27 条（r3-a1：MEDIUM 7 / LOW 4；r3-a2：MEDIUM 5 / LOW 1；r3-a3：MEDIUM 7 / LOW 3）；**累计 residue 51 条（MEDIUM 29 / LOW 22）**，留待 implement；本轮 6 条 confirmed HIGH/MEDIUM 全部关闭。
