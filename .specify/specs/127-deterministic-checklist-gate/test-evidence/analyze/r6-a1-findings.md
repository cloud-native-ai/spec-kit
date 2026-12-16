# Analyze r6-a1 Findings — 127-deterministic-checklist-gate

- **package**: `analyze-r6-a1`（round 6，完整重读，不继承前轮结论）
- **line / run**: `127-deterministic-checklist-gate` / `r20261216T075306Z-127a`
- **read_domain**: `.specify/specs/127-deterministic-checklist-gate/requirements.md`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md`；`.specify/features.md`（127 行）；`.specify/features/127-deterministic-checklist-gate.md`
- **concurrency**: requested=24 / effective=1 / effective_reason=single-unit
- **verdict**: C=0 / H=2 / M=15 / L=3 / total=20（read-only analysis；无文件改写）

## Findings

### r6-a1-F001
- **id**: r6-a1-F001
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:257`（FR-027）；`:221`（FR-009）；`:347`（SC-001）；`:353`（SC-007）；`:308`（RS-001）；`:296`（A-11）；`:335`（EP-006）
- **statement**: 同一对象「测试执行唯一入口」被两个互斥路径约束：FR-027 写 `.specify/scripts/bash/run-tests.sh`，其余条款写 `scripts/bash/run-tests.sh`，且两处都称「唯一」。
- **evidence**: `grep -n 'scripts/bash/run-tests.sh' requirements.md`：行 61/185/221/252/296/308/335/347/359/365 为 `scripts/bash/run-tests.sh`（10 处）；仅行 257（FR-027）为 `.specify/scripts/bash/run-tests.sh`（1 处），两集合不相交。
- **propagation_surface**: `plan → tasks → 测试执行与验证命令路径`

### r6-a1-F002
- **id**: r6-a1-F002
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:353`（SC-007）、`:365`（SC-007 Source）、`:252`（FR-025）、`:335`（EP-006）；对照 `:258`（FR-028）/`:355`（SC-009）
- **statement**: SC-007/FR-025 的验收判据「相对冻结基线失败名 `comm -13` 为空」缺基线参照物（基线文件路径、冻结时机、owner 均未具名），`script-interface-check.py` 零新增违规的基线面亦未钉住，属缺基线参照物的验收/包含性声明，无法机械复算。
- **evidence**: 全文 `基线` 命中 8 行：FR-028:258 与 SC-009:355 给出 feature base `3152eaa216f281b881e5df14ca68180fac3e142c`；SC-007:353/:365、FR-025:252、US7:179/:185、RS-001:308 只写「冻结基线」；EP-006:335 仍为 `unverified`（「待 plan/implement 实测收集与基线冻结」）；全文无基线文件路径或冻结 owner。
- **propagation_surface**: `SC-007 验收门与定向测试基线比较（verification gate）`

### r6-a1-F003
- **id**: r6-a1-F003
- **severity**: MEDIUM
- **category**: feature-linkage
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:5`、`:31`、`:297`（A-12）；`.specify/features.md:137`；`.specify/features/127-deterministic-checklist-gate.md:6`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:5`、`:95`
- **statement**: requirements.md 仍把 Feature 127 的 Feature Status 写作 `Draft`（含 state 值域指针的「状态读数为 `Draft`」与 A-12 的「注册为 `Draft`」），与两注册载体当前均 `Planned` 冲突，且读域内未标 dated 快照限定。
- **evidence**: 两注册载体一致写 `Planned`（features.md:137 状态列；detail:6 `**Status**: Planned`；chk2:5/:95 亦记 `Planned`）；requirements.md:31 写「…已在本阶段建立，状态读数为 `Draft`（值域与迁移归 … § Feature Status…）」；:297 A-12 写「Feature 127 注册为 `Draft`」；:5 `**Status**: Draft`。
- **propagation_surface**: `feature registry / 状态摘要与读者`

### r6-a1-F004
- **id**: r6-a1-F004
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:233`（FR-015）、`:349`（SC-003）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:45`（CHK017，unchecked `[Gap]`）
- **statement**: FR-015/SC-003 依赖「由模板生成的最小 checklist」作为 reader 首跑与删行/清值变异探针的输入，但未定义其构成（必需部分、条目数、是否含示例项、由谁构造），SC-003 的验收 fixture 无可复算基线。
- **evidence**: FR-015:233「由模板生成的最小 checklist MUST 经 `doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0（删去任一声明行或清空其值的变异探针 MUST 报 `reader-declaration-missing` exit 1）」；SC-003:349 同表述；requirements.md 全文无 minimal checklist 的 section/item 约束；CHK017:45 仍为 unchecked `[Gap]`。
- **propagation_surface**: `SC-003 验收 fixture（plan → tasks → tests）`

### r6-a1-F005
- **id**: r6-a1-F005
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:251`（FR-024）、`:352`（SC-006）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:65`（CHK028，unchecked `[Gap]`）
- **statement**: fresh `specify init` fixture 的构成未定义——所选 agent/平台/脚本壳、临时根与清理、逐字节验收对象清单均未写明；FR-024 只声明以 signed-contract 消费既有 init 分发能力与不改 init 语义，未给 fixture 复算口径。
- **evidence**: FR-024:251 列举应收到的导出面与 `copy_tree_with_rewrite` 映射；SC-006:352 要求 init fixture 产物断言；requirements.md 无 fixture 构成/清理条款；CHK028:65 为 unchecked `[Gap]`。
- **propagation_surface**: `SC-006 分发验收 fixture（plan → tasks → tests）`

### r6-a1-F006
- **id**: r6-a1-F006
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25`–`:26`；`.specify/specs/127-deterministic-checklist-gate/requirements.md:76`–`:202`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:6`、`:95`
- **statement**: checklists/requirements.md 的 `[x]` 自检计数与 requirements.md 实际结构不符：称 7 个用户故事共 18 条 Given/When/Then，实际 20 条；称 13 类边界情形，实际 Edge Cases 12 条。
- **evidence**: 逐 US 计数 Acceptance Scenarios：US1=2、US2=5、US3=4、US4=2、US5=3、US6=1、US7=3，合计 20；Edge Cases 行 191–202 共 12 个 `- **…**：` 条目；chk2:6/:95 机械读数记「12 条 Edge Cases」。
- **propagation_surface**: `none`

### r6-a1-F007
- **id**: r6-a1-F007
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:216`（FR-004）、`:239`（FR-018）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:23`（CHK004）、`:24`（CHK005）
- **statement**: FR-004 接口字段面存在未闭合处：`--version` 输出中的 `<script-name>` 未定义取文件名还是模块名，`pyproject.toml` 缺失/不可读时行为未定义；`--json` schema 中 `errors`/`warnings` 未标类型（数组 vs 计数），而 FR-018 以「errors/warnings 计数」使用，`scanned.traceability_ratio` 的取值形态亦未定义。
- **evidence**: FR-004:216 只列顶层键名与 `findings`/`scanned` 的内层字段名，未给 `errors`/`warnings`/`traceability_ratio` 类型；FR-018:239 要求写「退出码与 errors/warnings 计数」；requirements.md 全文无 `<script-name>` 取值或 pyproject 不可读分支的说明。
- **propagation_surface**: `validate-checklist.py 接口实现与契约/单元测试（plan → tasks → tests）`

### r6-a1-F008
- **id**: r6-a1-F008
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234`（FR-016）、`:198`（Edge Cases）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:38`（CHK013）、`:39`（CHK014）
- **statement**: soft-cap 溢出声明的「有效」判据与头部 meta 块边界未定义：未指明校验器只查值非空还是校验「理由与覆盖映射」的格式/语义、覆盖映射归属程序还是复核者、「头部 meta 块」是否截至首个 `##` 标题；`checks[]` 在带声明通过时的 `count` 取值也未说明（只写了无声明 warning 情形的 `status=pass`/`count=1`）。
- **evidence**: FR-016:234「非空溢出声明行：行首字面 `**Overflow**:` … 后跟理由与覆盖映射」「带该有效声明…」；Edge Cases:198 重复同一表述；requirements.md 无 meta 块边界定义、无声明内容文法；CHK013/CHK014 对应提问仍开。
- **propagation_surface**: `validate-checklist.py soft-cap 检查与方法指引实现（plan → tasks → tests）`

### r6-a1-F009
- **id**: r6-a1-F009
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:250`（FR-023）、`:352`（SC-006）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:64`（CHK027）
- **statement**: FR-023/SC-006 的「零新增漂移且逐字节一致」并置相对基线增量与绝对逐字节一致两个判据，但未定义「触碰镜像」集合的派生方式、strict/lenient 镜像对类别与既有漂移的处置；若基线存在既有漂移，两个判据不能同时成立。
- **evidence**: FR-023:250「`sync-mirrors.py --check` 对触碰镜像 MUST 零新增漂移且逐字节一致」；SC-006:352 同措辞；requirements.md 仅在 FR-023 提「`scripts` 为 strict 镜像对」，无既有漂移处置或触碰镜像集合派生规则；CHK027:64 仍开。
- **propagation_surface**: `sync-mirrors 检查与 SC-006 验收（plan → implementation）`

### r6-a1-F010
- **id**: r6-a1-F010
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226`（FR-011）、`:227`（FR-012）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:34`（CHK012）
- **statement**: FR-011 的「确定性提取」仍欠指定：`subject` 以「首个规范情态动词」为锚，但 FR-012 允许 SC 定义行为描述式（可无规范情态），此时主体提取无规则；「首助动词」「首个动词」无闭合清单或识别方法；`承载：`/`承载` 列表文法与 `Req §...` 锚到多 FR/SC 章节的映射未定义。
- **evidence**: FR-011:226「定义行首个规范情态动词之前的主体短语；问句项取首助动词之后至首个动词前的主体短语」「SC 定义行 `承载：`/`承载` 列表点名的 FR 或 FR 行点名的 SC」；FR-012:227「SC 定义行可为描述式，缺模态不报 finding」；requirements.md 无 auxiliary/verb 词表或列表文法定义。
- **propagation_surface**: `scope-predicate-drift lint 实现与测试（plan → tasks → tests）`

### r6-a1-F011
- **id**: r6-a1-F011
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:228`（FR-013）、`:227`（FR-012）、`:229`（FR-014）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:34`（CHK012）
- **statement**: FR-013 未像 FR-012 明文排除行内代码跨度与围栏代码块，而 FR-013/FR-014 定义行自身含触发词（`credential`/`channel`/`凭据`/`通道`，部分位于反引号跨度与常量定义内）；定义行是否自触发、自引与多互补配对如何判冲突均未定义。
- **evidence**: FR-012:227 明确「排除行内代码跨度（反引号内文本）与围栏代码块内的字样」；FR-013:228 仅规定「ASCII 大小写不敏感且按词边界匹配，CJK 按子串」无代码跨度排除；FR-013:228 与 FR-014:229 文本本身含上述触发词；CHK012:34 提出自触发问题仍开。
- **propagation_surface**: `credential-channel-cross-reference lint 实现与测试（plan → tasks → tests）`

### r6-a1-F012
- **id**: r6-a1-F012
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`（FR-018）、`:240`（FR-019）、`:289`（A-04）、`:350`（SC-004）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:51`（CHK020）
- **statement**: 证据文件名占位在 FR-018 写 `checklist-validator-<checklist-stem>.json`，在 FR-019/A-04/SC-004 写 `checklist-validator-<stem>.json`，两者关系及 stem 派生（是否含日期后缀）未定义；退出码 1/2 时是否仍写该 JSON 与写入责任者亦未写明。
- **evidence**: FR-018:239 "`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`"；FR-019:240、A-04:289、SC-004:350 均用 `<stem>`；clarify Q3:397 用 `<stem>`；requirements.md 无 stem 派生规则或失败退出时的写入条款；CHK020:51 引述 `<checklist-stem>`。
- **propagation_surface**: `create-checklist 与 driver U4 证据路径（plan → tasks → implementation）`

### r6-a1-F013
- **id**: r6-a1-F013
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`（FR-018）、`:218`（FR-006）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:52`（CHK021）
- **statement**: FR-018 要求退出码 1 时「先修复 checklist 并重跑至退出 0 再进入报告」，但 error 可源自 requirements 侧缺陷（如 FR-006 的悬空锚 error），需求未给停下/豁免/登记未解 finding 的路径，修复循环可能不可满足。
- **evidence**: FR-018:239「退出码 1（error）时先修复 checklist 并重跑至退出 0 再进入报告」；FR-006:218「悬空引用按 error 报告」；requirements.md 无 requirements 侧 error 的处置或豁免分支；CHK021:52 仍开。
- **propagation_surface**: `create-checklist 工作流实现与报告（plan → tasks → implementation）`

### r6-a1-F014
- **id**: r6-a1-F014
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210`（FR-001）、`:354`（SC-008）、`:10`–`:14`（`**Input**`）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:17`（CHK001）、`:18`（CHK002）
- **statement**: FR-001/SC-008 以派发简报 §1.1/§1.2 为逐字比对的 canonical 参照物，但该简报位于受制裁临时根（据同域 CHK001 指 `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md`），requirements.md 未声明持久副本或指纹；「五段引文」比较载荷边界（前缀、引号、首尾空白、末标点是否纳入窗口）亦未定义，临时载体清理后 SC-008 不可复算。
- **evidence**: FR-001:210「五段引文与简报 §1 逐字符相等，比对读数记入 `test-evidence/verbatim-check.txt`（SC-008）」；SC-008:354 同表述；`**Input**` 五行为 10–14；requirements.md 无持久副本/哈希/载荷窗口；CHK001:17、CHK002:18 提出同项。
- **propagation_surface**: `SC-008 证据复核与回归（verification）`

### r6-a1-F015
- **id**: r6-a1-F015
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:50`（CHK019）↔ `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`（FR-018）；chk2:77（CHK034）↔ requirements.md:258（FR-028）、`:355`（SC-009）；chk2:38（CHK013）↔ requirements.md:234（FR-016）
- **statement**: dated checklist 多条未勾选题面前提已被修复后 requirements 推翻，且读域内无对应 recheck/disposition 记录：CHK019 断言 FR-018 命令不带 `--json`（现行 FR-018 已带 `--json`）；CHK034 断言 `checklists/` dated checklist 不在 SC-009 允许集（现行 FR-028/SC-009 已含该产物类）；CHK013 引「不产生 finding」为无限定（现行 FR-016 限定为 `soft-cap-overflow-undeclared` 且不豁免其它检查）。
- **evidence**: CHK019:50「命令…不带 `--json`」vs FR-018:239 `... --requirements <requirements.md> --json`；CHK034:77「不在两者之列」vs FR-028:258/SC-009:355「含 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下后续阶段 dated checklist 产物类」；CHK013:38 vs FR-016:234。
- **propagation_surface**: `none`（复核者按旧题面追已解决缺口）

### r6-a1-F016
- **id**: r6-a1-F016
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:54`（现状锚点）、`:233`（FR-015）、`:349`（SC-003）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:46`（CHK018）
- **statement**: requirements 现状锚点自身识别 checklist 阶段有两个 blocking 算子 `G-checklist-reader` 与 `G-checklist-duplicate`（line 54），但 FR/SC/US 只要求模板派生产物通过 `G-checklist-reader`，既未要求满足 `G-checklist-duplicate` 也未显式排除，阶段门禁范围不闭合。
- **evidence**: requirements.md 中 `G-checklist` 命中除 line 54 映射两个算子外，FR-015:233/SC-003:349 及 Overview/US4 仅点名 `G-checklist-reader`；全文无 `G-checklist-duplicate` 的需求/排除条款（cross-domain: CHK018:46 对 `expression-gates.md` 内容的引述仅作线索，不作判定依据）。
- **propagation_surface**: `模板/方法指引与 checklist 阶段门禁范围（plan → implementation）`

### r6-a1-F017
- **id**: r6-a1-F017
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218`（FR-006）、`:229`（FR-014）、`:193`（Edge Cases）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:30`（CHK008）
- **statement**: traceability 锚语法未闭合：需求锚各形态（`[Req §...]`、`FR-nnn`/`SC-nnn`、`US-n`/`User Story n`、`Edge Case(s)`、`C-nnn`）的大小写/空白/单复数/章节解析规则未定义；且 FR-006 将 `TRACE_MARKERS` 仅绑定显式缺口标记闭合集，而 FR-014 将其列为「追溯标记集」，该常量是否同时拥有需求锚语法存在歧义。
- **evidence**: FR-006:218 以自然语言列举锚形态与 gap 标记集并把 `TRACE_MARKERS` 系于 gap 标记；FR-014:229 称「追溯标记集 `TRACE_MARKERS`」；Edge Cases:193 给比率口径不给锚文法；requirements.md 无锚正则或大小写条款；CHK008:30 仍开。
- **propagation_surface**: `traceability 检查实现与测试（plan → tasks → tests）`

### r6-a1-F018
- **id**: r6-a1-F018
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252`（FR-025）、`:353`（SC-007）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:71`（CHK031）
- **statement**: FR-025 的受影响既有钉值测试集为开放式「至少含」，未钉成可复算闭集；列举项不含 `test_expression_compatibility.py`（CHK031 提及 C-38/Fact Impact Sweep 计 7 个受影响 test files——cross-domain 线索不作判定依据），且「不削弱断言」无判定口径（测试名集合、断言计数或 diff 形态未定）。
- **evidence**: FR-025:252「受本特性影响的既有钉值测试 MUST 在同趟更新（不削弱断言），至少含…」列举 6 类路径（含 `test_store_layout_migration_*` 通配）无 `test_expression_compatibility.py`；SC-007:353 只以类别重述「断言未被削弱」；requirements.md 无判定口径；CHK031:71 提出该差异。
- **propagation_surface**: `测试更新范围与 SC-007 回归判定（plan → tasks → tests）`

### r6-a1-F019
- **id**: r6-a1-F019
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:380`（Citation convention）、`:371`–`:378`（Shared Strings 表）、`:211`（FR-002）、`:229`（FR-014）、`:233`（FR-015）、`:234`（FR-016）、`:235`（FR-017）、`:241`（FR-020）、`:252`（FR-025）、`:353`（SC-007）
- **statement**: Citation convention 要求 FR/契约/任务/测试引用共享字面量时写 `[[STR-NNN]]` 而不再手抄，但 FR-014/FR-017 手抄 STR-001 字面量无 token，FR-002/FR-025/SC-007 手抄 `--feature`/`--feature <FEATURE>` 无 STR-003，FR-015/FR-016/FR-020 同时手抄字面量与 token；且 Shared Strings 表 `Consumed by` 列漏列规范引用条款（STR-001 缺 FR-010/SC-002/SC-004；STR-002 缺 FR-025/SC-007；STR-003 缺 SC-005；STR-006 缺 FR-017）。
- **evidence**: FR/SC token 扫描：STR-001 token 见于 FR-003/010/018/019、SC-001/002/004，表列仅 FR-003/018/019/SC-001；STR-002 token 见 FR-021/025、SC-005/007，表列仅 FR-021/SC-005；STR-003 token 见 FR-020、SC-004/005，表列仅 FR-020/SC-004；STR-006 token 见 FR-016/017、SC-003，表列仅 FR-016/SC-003；literal-only FR/SC 行为 FR-014:229、FR-017:235（STR-001 路径）与 FR-002:211、FR-025:252、SC-007:353（`--feature*`）。
- **propagation_surface**: `跨制品共享字面量引用索引与漂移检查（契约/测试）`

### r6-a1-F020
- **id**: r6-a1-F020
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:249`（FR-022）、`:229`（FR-014）；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:66`（CHK029）
- **statement**: FR-022 的「删去数值副本，只指向方法指引 owner 与引擎常量」缺少「数值副本」判据（如 `40` / `80%` 字面出现即违规，还是仅阈值语境算副本；常量名引用形态是否合格），且命令模板 §5 的 append-only recheck 形态须原样保留仅隐含于 FR-025 的受钉测试引用，需求层未显式看到。
- **evidence**: FR-022:249 只写「删去数值副本，只指向方法指引 owner 与引擎常量」；FR-014:229 只说其它载体 MUST NOT 复制第二份词表/阈值；requirements.md 无字面出现判定规则；CHK029:66 仍开。
- **propagation_surface**: `模板/技能文本收敛与守卫断言（plan → implementation）`

## Checklist accountability (H)

- `CHK017 disposition: raised-as-finding r6-a1-F004`
- `CHK028 disposition: raised-as-finding r6-a1-F005`
- Count: unchecked `[Gap]` items = 2; raised-as-finding = 2; unraised = 0; undispositioned = 0; unhandled(unchecked) + unraised + undispositioned = 0.
- 其余 38 条 unchecked 项不带 `[Gap]` 标签；其中 CHK013 / CHK019 / CHK034 的题面前提与修复后 requirements 冲突，见 r6-a1-F015。

## Coverage notes

- 检测面：A duplication（仅 Shared Strings 引用/索引漂移见 F019）、B ambiguity（F007/F009/F011/F014/F017/F020）、C underspecification（F004/F005/F008/F010/F013）、D constitution alignment（`.specify/constitution.md` 不在读域，未作宪法冲突判定）、E coverage gaps（F016/F018）、F inconsistency（F001/F002/F003/F006/F012/F015/F019）、G feature linkage（F003）、H checklist accountability（CHK017/CHK028 已 raised）、I decision tension（`plan.md` 不在读域，不适用）。
- Domain boundary：所有判定依据均取自读域五文件；涉及域外内容处已标 `cross-domain`（F016 CHK018 引 expression-gates、F018 CHK031 引 C-38/Fact Impact Sweep），仅作线索、未作判定依据。
- 读取范围声明：未读域外工件、未修改任何既有文件、未写 journal/状态脊、未提交/派发。
