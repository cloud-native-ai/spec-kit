# Analyze Findings — `analyze-r8-a1` (line `127-deterministic-checklist-gate`)

- run: `r20261216T075306Z-127a`
- package: `analyze-r8-a1` · round 8（本域完整重读，不继承前轮结论）
- read domain: `.specify/specs/127-deterministic-checklist-gate/requirements.md` · `checklists/requirements.md` · `checklists/requirements-quality-2026-12-16.md` · `.specify/features.md:137`（Feature 127 行；表头 `**Total Features**` 121） · `.specify/features/127-deterministic-checklist-gate.md`
- concurrency reading: `requested=24 / effective=1 / effective_reason=single-unit`
- 判死读数：n/a（分析包，非验证器层）
- severity tally: **C=0 / H=0 / M=11 / L=11**（total 22；本包不派发验证器波）

## 本域复核摘要（本轮实读，域内可复算）

- `**Input**` 五段位于 `requirements.md:10–14`（授权行 + backlog 行 377 / 381 / 389 / 372），行号顺序与 FR-001、Overview 一致；与简报 §1 的逐字符比对需域外参照物，本域只核对结构自洽（可复算性缺口见 r8-a1-F017）。
- 计数实读：FR 28（FR-001…FR-028 连续唯一）、SC 9（`Path: final` 4 / `supporting` 5）、用户故事 7、验收场景 20（2/5/4/2/3/1/3）、Edge Cases 12 条 bullet（:191–202）、A 15、RS 13、EP 8、Q 11（6+5）、STR 6。重跑只读校验：`status: ok`，`402 lines / 37 definition rows / 6 shared strings / 0 error / 0 warning`（`validate-requirements.py` 的 `split('\n')` 计数为 402，`wc -l` 为 401；各处「402 行」读数与该工具口径一致）。
- 五份文档的读者声明均存在、非空、位于前 40 非空行内且符合 `READER_MARKERS` 语法：requirements :8–9、checklists/requirements :6–7、requirements-quality :8–9、feature detail :10–11、features.md :3–4。
- 特性绑定与两注册载体一致：`features.md:137`（ID 127 / 名称 / Status `Planned` / detail 与 spec 路径）与 `features/127-deterministic-checklist-gate.md:6`（`Status: Planned`）及状态追踪末行（tasks/Planned）一致；Total Features 121 = 数据行 121；requirements § Related Feature/A-12 绑定 127 一致。
- STR-001…STR-006 字面值与 `[[STR-NNN]]` 引用可解析；`Consumed by` 台账不完整（r8-a1-F013）。FR-011 词表/条件引导词与 Clarifications:396 逐项一致（21/21、11/11）；FR-012 档位与 FR-013 触发集一致。

## Findings

### r8-a1-F001
- id: `r8-a1-F001`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25`
- statement: 已勾选项宣称「7 个用户故事共 18 条 Given/When/Then」，与 requirements.md 实有 20 条验收场景不符。
- evidence: `grep -c '\*\*Given\*\*' requirements.md` = 20；分故事实读 US1 2（:88–89）、US2 5（:103–107）、US3 4（:121–124）、US4 2（:138–139）、US5 3（:153–155）、US6 1（:169）、US7 3（:183–185），合计 20。
- propagation_surface: none

### r8-a1-F002
- id: `r8-a1-F002`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:26`
- statement: 宣称「13 类边界情形」，requirements.md `### Edge Cases` 实为 12 条 bullet；括号中的第 13 项「仓库根不可解析降级」是 `file:line` 条目（:195）内的子情形，并非独立 bullet。
- evidence: 统计 `### Edge Cases`（:189）至 `## Requirements`（:204）之间 `^- ` 行 = 12（:191–202）；同域另一份 checklist 记「12 条 Edge Cases」（quality:6、:95）。
- propagation_surface: none

### r8-a1-F003
- id: `r8-a1-F003`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:32`；`requirements.md:256–257`（FR-026、FR-027）
- statement: 已勾选项宣称「每条 FR 被至少一个 Acceptance Scenario 或 SC 承载」，实测 FR-026 与 FR-027 未出现在任何 Acceptance Scenario 的 `承载：` 列表或任何 SC 的 `承载：` 列表中；两项 FR（阶段产物清单 / 验证与提交纪律）因而缺少验收场景与成功判据覆盖。
- evidence: 解析 20 条 `**Given**` 行与 9 条 SC 行的 `承载：` 列表得覆盖 26/28，缺 `FR-026`、`FR-027`；`grep FR-026` 仅命中 :256（定义）与 :322（不占 RS 说明），`grep FR-027` 仅命中 :257（定义）与 :308（RS-001 的 FR 列）。
- propagation_surface: 计划 → 任务 / 实现（两项 FR 无 SC/AS 判据可核验）

### r8-a1-F004
- id: `r8-a1-F004`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229`（FR-014）与 `:226`（FR-011）
- statement: FR-014 的「唯一机器可读定义点 = 引擎模块级常量」枚举（`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VERBS` 与档位、`CREDENTIAL_TERMS`/`CHANNEL_TERMS` + 两阈值）不含 FR-011 的闭含量词短语集与闭含条件引导词集的常量名；FR-011 只内联枚举词表、未给出常量归属，闭合词汇在需求层不闭合。
- evidence: FR-011 :226 内联「闭含量词短语集」「闭含条件引导词」无常量名；FR-014 :229 括号枚举缺二者；域内 quality checklist CHK011 :33 记录契约（cross-domain 记录）C-15 另含 `QUANTIFIERS` / `CONDITION_LEADERS` / `QUESTION_AUXILIARIES` / `PREDICATE_LEADERS`，与 FR-014 枚举不对齐。
- propagation_surface: 契约 → lint 引擎 / 测试

### r8-a1-F005
- id: `r8-a1-F005`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:228`（FR-013）；并见 `:225`（FR-010）、`:348`（SC-002）
- statement: FR-013 的触发集识别按 ASCII 词边界匹配，但未像 FR-012（:227）那样排除行内代码跨度/围栏代码块，也未豁免规则名与常量定义行：规则名 `credential-channel-cross-reference` 含连字符分隔的 `credential`/`channel`（词边界命中）并出现在 FR-010 :225 与 SC-002 :348；FR-013 自身也写「涉及 credential/channel 概念」。需求未定义这些行是否算「涉及概念的行」、同时携带双触发词的行如何配对（「互补触发行」），以及定义行是否豁免；Edge :196 只规定不命中触发集的行不产生 finding。
- evidence: 字符串复核 :225/:228/:348；FR-012 :227 显式排除反引号与围栏而 FR-013 无该句；域内 quality checklist CHK012 :34 记录同一未决问题（自触发/定义行识别）。
- propagation_surface: lint 引擎 / 契约 / 测试

### r8-a1-F006
- id: `r8-a1-F006`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218`（FR-006）；并见 `:273`（Key Entities）、`:216`（FR-004）
- statement: FR-006 将 `契约条款锚 C-nnn` 列为有效追溯元素，并要求在 `requirements.md` 可解析时每个被引用的 FR/SC/§/US/契约锚「解析到需求定义或章节」；但 requirements.md 不含任何 C-nnn 条款定义，FR-004 只提供 `--requirements <path>` 单一解析输入，Key Entities :273 更写明「解析目标为 requirements.md 或显式缺口」。契约锚的解析来源（如 `contracts/*.md`）与 `§` 锚的解析规则未定义，导致带 C-nnn 锚的 checklist 项（域内 quality checklist 40 条即使用 C-01…C-42，如 :17）的行为不确定。
- evidence: `grep -n 'C-[0-9][0-9]' requirements.md` 无契约条款定义（仅子串命中 `SC-00x`）；FR-004 :216 只列 `--requirements`；Key Entities :273 原文。
- propagation_surface: 校验器引擎 / 契约 / 测试

### r8-a1-F007
- id: `r8-a1-F007`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234`（FR-016）、`:201`（Edge Cases）、`:299`（A-14）、`:216`（FR-004）
- statement: 「历史已落盘 dated checklist 不被回扫/不被新规则判红；新规则只作用于新生成/新校验的 checklist」缺少可判定机制：FR-004 校验器接受任意位置的 checklist 路径，接口无豁免旗标/豁免标记/日期谓词；把旧 dated checklist 显式交给校验器恰恰是一次「新校验」，需求未定义此时是跳过、豁免还是照常判红。
- evidence: 引文见 :234/:201/:299；FR-004 :216 接口面只有位置参数 + `--requirements`/`--repo`/`--json`；域内 quality checklist CHK015 :40 记录同一问题。
- propagation_surface: 校验器引擎 / 契约 / 测试

### r8-a1-F008
- id: `r8-a1-F008`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252`（FR-025）；并见 `:353`（SC-007）
- statement: 受本特性影响的既有钉值测试集为开放集（「至少含」），只逐个点名 4 个模块 + 通配 `tests/integration/test_store_layout_migration_*`；域内 quality checklist CHK031 :71 记录 plan/C-38/Fact Impact Sweep 计 7 个受影响 test files 且 FR-025 未提 `test_expression_compatibility.py`。需求层未把受影响集封闭，漏改受钉测试仍可满足 FR-025。
- evidence: FR-025 :252 原文「至少含…」+ 5 项枚举；CHK031 :71 原文；SC-007 :353 只按类别复述、无文件清单。
- propagation_surface: 任务 / 测试 / 实现

### r8-a1-F009
- id: `r8-a1-F009`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:335–336`（EP-006 / EP-007 行）与 `:326`（节头）
- statement: EP-006、EP-007 的 `Status` 列仍为 `unverified`、`Evidence` 列写「待 plan/implement 实测…」/「待 plan 阶段…」；同节节头 :326 把 `Evidence`/`Status`/`Decision` 权威读数交给 plan.md § Execution Premises，而域内 quality checklist :7 记录 plan 侧「Execution Premises 8 行全部 verified」（CHK039 :88 记录同一冲突）。本表未标注为 dated 快照，与权威读数矛盾。
- evidence: 行文本 :326/:335/:336；quality checklist :7、:88。
- propagation_surface: 计划 → 任务 / 实现（前提状态被下游引用）

### r8-a1-F010
- id: `r8-a1-F010`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:45`（CHK017 `[Gap]`）；`requirements.md:233`（FR-015）、`:349`（SC-003）、`:138`（US4 AS1）
- statement: 验收主词「由模板生成的最小 checklist」未定义（必需部分、条目数、是否含示例项未写明）；变异探针只规定「删去任一声明行或清空其值」，基线 fixture 形态不可复算。
- evidence: FR-015 :233、SC-003 :349、US4 AS1 :138 原文；CHK017 :45 `[Gap]`。
- propagation_surface: 测试 / 契约（SC-003 判据）

### r8-a1-F011
- id: `r8-a1-F011`
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:65`（CHK028 `[Gap]`）；`requirements.md:251`（FR-024）、`:352`（SC-006）、`:184`（US7 AS2）
- statement: fresh `specify init` fixture 的构成未定义（所选 agent / 平台 / 脚本壳、临时根与清理、逐字节验收对象清单）；FR-024 只点名 `copy_tree_with_rewrite` 路径与应收到的资产，不固定 fixture 形态。
- evidence: FR-024 :251、SC-006 :352、US7 AS2 :184 原文；CHK028 :65 `[Gap]`。
- propagation_surface: 测试

### r8-a1-F012
- id: `r8-a1-F012`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:258`（FR-028）与 `:355`（SC-009）
- statement: 「未定义聚合词清零」与「违规计数 = 0」缺少可判定口径：未定义聚合词的词表/识别规则、违规计数的分母与分类口径均未写明，SC-009 该部分判定不可复算。
- evidence: FR-028 :258 与 SC-009 :355 原文；域内 quality checklist CHK035 :78 记录同一问题。
- propagation_surface: SC-009 验证 / 实现

### r8-a1-F013
- id: `r8-a1-F013`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:373–378`（Shared Strings 表）与 `:380`
- statement: Shared Strings 表 `Consumed by` 列与实际 `[[STR-NNN]]` 引用不一致：STR-001 漏列 FR-010、SC-002、SC-004；STR-002 漏列 FR-025、SC-007；STR-003 漏列 SC-005；STR-006 漏列 FR-017（STR-004/005 一致）。
- evidence: 对 FR/SC 定义行检索 `[[STR-NNN]]`：STR-001 ∈ {FR-003, FR-010, FR-018, FR-019, SC-001, SC-002, SC-004}；STR-002 ∈ {FR-021, FR-025, SC-005, SC-007}；STR-003 ∈ {FR-020, SC-004, SC-005}；STR-006 ∈ {FR-016, FR-017, SC-003}；对照 :373–378 台账行。
- propagation_surface: none

### r8-a1-F014
- id: `r8-a1-F014`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`（FR-018）对 `:240`（FR-019）、`:289`（A-04）、`:350`（SC-004）、`:154`（US5 AS2）、`:397`（Clarifications）
- statement: 同一证据文件占位拼写不一致：FR-018 写 `checklist-validator-<checklist-stem>.json`，其余 5 处写 `checklist-validator-<stem>.json`；两种占位均未定义 stem 推导（完整文件名 stem 还是去日期 stem）。
- evidence: `grep -n -o 'checklist-validator-[<A-Za-z>-]*\.json' requirements.md` 命中 :154、:239（`<checklist-stem>`）、:240、:289、:350、:397。
- propagation_surface: 契约 / 测试 / 实现

### r8-a1-F015
- id: `r8-a1-F015`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:44`
- statement: Notes 缺省裁决摘要仍写「lint 载体同族拆分由 plan 裁定」，与 clarify 已裁定（requirements A-03 :288、FR-010 :225、Clarifications :395：单一引擎 `--lint` 模式载三条 lint、不新建兄弟脚本）矛盾；同文件 :46 已列出该 clarify 裁定。
- evidence: 行文本 :44 与 :46；requirements :225/:288/:395。
- propagation_surface: none

### r8-a1-F016
- id: `r8-a1-F016`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:217`（FR-005）与 `:192`（Edge Cases）
- statement: 需求只枚举 `- [ ] CHK###` / `- [x] CHK###` 两种形态；大写 `- [X] CHK###` 的接受只记录在契约 C-16（域内 quality checklist CHK007 :29 的 cross-domain 记录），requirements 自身未写，按 FR-005 字面 `- [X]` 行会落入「行格式畸形」。
- evidence: :217 与 :192 原文；CHK007 :29。
- propagation_surface: 契约 / 引擎 / 测试

### r8-a1-F017
- id: `r8-a1-F017`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210`（FR-001）与 `:354`（SC-008）；`checklists/requirements-quality-2026-12-16.md:17`（CHK001）
- statement: FR-001/SC-008 的「可复算判据」（与派发简报 §1.1/§1.2 逐字符相等）依赖的 canonical 参照物位于受制裁临时根（CHK001 :17 记录 `.specify/.tmp/sdd-loop/tmp/...`）；需求未要求在产物集内留存持久副本或指纹（哈希/字符数），也未要求 `test-evidence/verbatim-check.txt` 携带原文或指纹；临时载体清理后该判据无法复算。
- evidence: :210、:354 原文；CHK001 :17。
- propagation_surface: SC-008 验证 / 证据

### r8-a1-F018
- id: `r8-a1-F018`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218`（FR-006）、`:193`（Edge Cases）；quality checklist `:30`（CHK008）
- statement: 追溯锚语法未闭合：「验收场景」「Edge Case」以散文列出、无词法形态；`US-n` / `FR-nnn` / `SC-nnn` / `C-nnn` 的大小写与空白边界未规定，追溯元素识别不可判定。
- evidence: :218/:193 原文；CHK008 :30。
- propagation_surface: 引擎 / 测试

### r8-a1-F019
- id: `r8-a1-F019`
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:233`（FR-015）、`:234`（FR-016）、`:198`（Edge）、`:290`（A-05）、`:271`（Key Entities）；quality checklist `:38`（CHK013）
- statement: 「头部 meta 块」被用作读者声明与溢出声明的定位边界，但 requirements 内未定义其边界（「首个 `##` 标题之前」只在 cross-domain 契约 C-14 中，见 CHK013 :38 记录）；需求文本无法独立判定声明是否位于头部。
- evidence: 域内 `grep '头部 meta'` 命中 6 处均无定义；CHK013 :38。
- propagation_surface: 引擎 / 测试

### r8-a1-F020
- id: `r8-a1-F020`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:233`（FR-015）；quality checklist `:44`（CHK016）
- statement: 模板中性约束「MUST NOT 含 spec 本地的 `[[STR-NNN]]` 占位或其它 spec 专有 token」中「其它 spec 专有 token」无封闭词表或派生规则，不可机械判定。
- evidence: :233 原文；CHK016 :44。
- propagation_surface: 测试

### r8-a1-F021
- id: `r8-a1-F021`
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`（FR-018）；quality checklist `:52`（CHK021）
- statement: 退出码 1 的处置规定「先修复 checklist 并重跑至退出 0 再进入报告」，未给出 error finding 源自需求侧缺陷（无法在 checklist 内修复）时的停下 / 豁免路径，存在不可满足的循环门。
- evidence: :239 原文；CHK021 :52。
- propagation_surface: 技能正文 / 工作流

### r8-a1-F022
- id: `r8-a1-F022`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226`（FR-011）；quality checklist `:34`（CHK012）
- statement: `scope-predicate-drift` 宣称确定性提取，但提取文法未闭合：问句项 `subject` 取「首助动词之后至首个动词前」无闭合动词/助动词词表；`承载：`/`承载` 列表与 `Req §...` 锚到多 FR/SC 章节的映射无解析文法；`condition` 的逗号/分号/句末截断边界未定义。不同实现可产出不同谓词集合。
- evidence: :226 原文；CHK012 :34。
- propagation_surface: lint 引擎 / 契约 / 测试

## Checklist accountability (unchecked `[Gap]` items)

- CHK017 disposition: raised-as-finding r8-a1-F010
- CHK028 disposition: raised-as-finding r8-a1-F011
- count: `unchecked_gap=2, unraised=0, undispositioned=0` → `unchecked + unraised + undispositioned = 0`

## Notes

- 本包严格只读：除本 findings 文件外未写入任何文件；未提交、未 push、未派发子代理、未写状态脊。
- 本域内未发现 CRITICAL/HIGH（既无宪法条款可考——constitution 属域外，也不以域外文件为判定依据）；所有 finding 的 `propagation_surface` 为 `none` 者按传播面规则封顶（F001/F002/F013/F015 汇总为 LOW）。
- 域外引用（brief、plan、contracts、test-evidence）仅以域内 checklist 的既有记录形式引用，并标注 cross-domain，未作为判定依据读取。
