# Analyze r3-a1 Findings — 127-deterministic-checklist-gate

- Line: `127-deterministic-checklist-gate`
- Run: `r20261216T075306Z-127a`
- Package: `analyze-r3-a1` (round 3, full re-read of domain; prior conclusions not inherited)
- Mode: strictly read-only over domain; single write face = this file
- Read domain: `requirements.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-16.md`, `.specify/features.md` (127 row + index header/total), `.specify/features/127-deterministic-checklist-gate.md`
- Caliber owners: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Concurrency reading: `requested=24 / effective=1 / effective_reason=single-unit`
- Execution anomalies: 未发现异常

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 1 |
| MEDIUM | 14 |
| LOW | 4 |
| **Total** | **19** |

Propagation-surface policy per `detection-and-severity.md`: severities follow the named downstream surface; no `none` row is rated above MEDIUM.

## Findings

### r3-a1-F001
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:227` (FR-012); `:347–355` (SC-001…SC-009); `:196` (Edge Case lint 误报边界)
- **statement**: `modal-verb-consistency` 规则（FR-012）要求检查 FR/SC 定义行并对缺失规范情态动词报 finding，但本规格自身的 9 条 SC 定义行全部无规范情态动词，且 FR-012 行内以代码跨度含小写/混合大小写示例 `must`/`Should`；需求未声明 SC 定义行、含词表自身的定义行或问题式/描述式 SC 是否豁免，规则在本规格 canonical 输入上必然自触发。
- **evidence**: 复算：`python3 - <<'PY'` 对 `requirements.md` 中 `^- \*\*(SC-\d+)\*\*` 行匹配 `MUST NOT|MUST|SHALL NOT|SHALL|SHOULD NOT|SHOULD|MAY` → 9/9 无命中（SC-001…SC-009）；FR-012 行含 `` `must` `` 与 `` `Should` `` 字面；Edge Case `:196` 只豁免「纯叙述行与问题式 checklist 项」，未豁免 SC 定义行与含词表的定义行。
- **propagation_surface**: plan 契约 C-19/C-20 → 引擎 `--lint modal-verb-consistency` 实现与红/绿 fixture 测试 → methodology owner 页规则叙述

### r3-a1-F002
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226` (FR-011); `:396` (Clarifications Q7); `:196` (Edge Case)
- **statement**: `scope-predicate-drift` 的确定性提取依赖未闭合的自然语言判定点：`subject` 用「首个规范情态动词之前的主体短语」与「首助动词之后至首个动词前的主体短语」但未定义「动词」「首助动词」的识别集合；`承载：` 列表与 `Req §...` 锚到多个 FR/SC 的解析文法、逗号/分号/句末条件从句裁剪边界均未给出可机读文法，实现唯一性不足。
- **evidence**: `requirements.md:226` 原文列出三维与归一化键，但无 verb/auxiliary 常量清单（FR-014 常量清单亦无对应项）；Clarifications `:396` 复述同一表述；Edge Case `:196` 只给出「双端同维均有提取值才判漂移」；quality checklist CHK012 (`checklists/requirements-quality-2026-12-16.md:34`) 登记该口径未闭合并保持未勾选。
- **propagation_surface**: 引擎 `--lint scope-predicate-drift` 实现与红/绿 fixture → checklist-methodology 规则叙述 → tasks/测试

### r3-a1-F003
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016); `:197–198` (Edge Cases 模板读者声明 / soft cap 边界); `:275` (Key Entities Soft Cap Rule)
- **statement**: `**Overflow**:` soft-cap 规则三处边界不可判定：(a) FR-016 写「带该声明的超限 checklist 允许且不产生 finding」（Edge Case 亦写「判过且无 finding」），未限定为「不产生 soft-cap finding」，字面读法会与 chk-contiguous/traceability/forbidden-leading/file-line 的 MUST 检查冲突；(b)「头部 meta 块」未定义边界（是否为首个 `##` 标题之前）；(c)「理由与覆盖映射」无格式/非空判据，「不设第二数字硬顶（扩张以声明中的覆盖映射为界）」未说明由程序还是复核者裁定。
- **evidence**: `requirements.md:234` 同时含「允许且不产生 finding」与「>40 项而无该声明 MUST 报 `soft-cap-overflow-undeclared` warning」；`:197–198` 使用「头部 meta 块」「判过且无 finding」但全文无「meta 块」定义；quality checklist CHK013/CHK014 (`:38–39`) 未勾选，问题原样留存。
- **propagation_surface**: 引擎 soft-cap 检查/警告输出 → create-checklist/命令模板输出口径 → SC-003 判据与测试

### r3-a1-F004
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218` (FR-006); `:193` (Edge Case 追溯底线边界); `:229` (FR-014)
- **statement**: FR-006 同时规定「每条 checklist 项 MUST 至少携带一个追溯元素」与「逐项无追溯元素报 warning、低于 80% 底线报 error」，即违反逐项 MUST 只产生 warning 且最多 20% 无锚项可 exit 0，规范强度与退出码语义冲突；此外 FR-006 将 `TRACE_MARKERS` 定义为显式缺口类标记集，FR-014 却称其为「追溯标记集」，其成员范围（仅 `[Gap]`/`[Ambiguity]`/`[Conflict]`/`[Assumption]` 还是含需求锚）存在两种读法。
- **evidence**: `requirements.md:218` 原文并存「每条 checklist 项 MUST 至少携带一个追溯元素」「逐项无追溯元素报 warning finding」「低于底线报 error finding」；`:229` 写「追溯标记集 `TRACE_MARKERS`」；quality checklist CHK008 (`:30`) 未勾选。
- **propagation_surface**: 引擎 traceability 检查与退出码 → SC-001 红/绿 fixture → checklist 规则叙述

### r3-a1-F005
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:233` (FR-015); `:349` (SC-003); `checklists/requirements-quality-2026-12-16.md:45` (CHK017)
- **statement**: 「由模板生成的最小 checklist」未定义构成（必需章节、条目数、是否含示例项由谁决定），而 SC-003/FR-015 的 reader 首跑 exit 0 与删行/清值变异探针均以该未定义对象为验收基准；[Gap] CHK017 未被处置。
- **evidence**: `requirements.md:233` 与 `:349` 只写「由模板生成的最小 checklist」，全文无最小 checklist 的组成定义；CHK017 (`:45`) 标 `[Gap, Measurability]` 且 `- [ ]` 未勾选；复算：`grep -n '最小 checklist' requirements.md` 仅出现于 FR-015/SC-003/US4，无定义句。
- **propagation_surface**: 模板与 reader 守卫测试（tests/contract）→ SC-003 证据 → implement 任务 fixture

### r3-a1-F006
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:251` (FR-024); `:352` (SC-006); `checklists/requirements-quality-2026-12-16.md:65` (CHK028)
- **statement**: fresh `specify init` fixture 的构成未定义：所选 agent / 平台 / 脚本壳、临时根与清理、逐字节验收对象未写明；FR-024 只声明分发对象（模板/方法指引/校验器脚本）与 signed-contract 不得改 init 语义，SC-006 仅要求「fixture 项目收到」而无 fixture 形态判据；[Gap] CHK028 未被处置。
- **evidence**: `requirements.md:251` 仅列复制路径与资产类；`:352` 只写「fresh `specify init` fixture 项目收到…」；CHK028 (`:65`) 标 `[Gap, Dependency]` 且未勾选；全文无 agent/platform/temp-root/cleanup 的 fixture 定义。
- **propagation_surface**: `tests/contract/test_checklist_gate.py` init fixture 守卫 → SC-006 证据 → implement 任务

### r3-a1-F007
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:201` (Edge Case 既有历史); `:234` (FR-016); `:299` (A-14); `checklists/requirements-quality-2026-12-16.md:40` (CHK015)
- **statement**: 「历史已落盘 dated checklist 不被回扫」的落地判据缺失：Edge Case 写「既有 checklist 不被改写也不被新规则回扫判红；新规则只作用于新生成/新校验的 checklist」，而「新校验的」可按字面覆盖被校验器主动检查的旧 dated 文件；未说明引擎按跳过、豁免还是照常判红，也未定义「谁列举在册历史文件」与作用域判据。
- **evidence**: `requirements.md:234`「历史已落盘 dated checklist 不被回扫」；`:299` A-14「不被新 lint 回扫判红；新规则只作用于新生成/新校验的 checklist」；`:201` 同义复述；CHK015 (`:40`) 未勾选并点名「按跳过、豁免还是照常判红」未答。
- **propagation_surface**: 引擎输入作用域/调用方约定 → 测试与验证证据 → checklist 规则叙述

### r3-a1-F008
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239` (FR-018); `:240` (FR-019); `:350` (SC-004)
- **statement**: FR-018 把「该次 `--json` 输出」落盘到 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json` 而 FR-019 用 `<stem>`：`<checklist-stem>` 是完整日期文件名 stem（如 `requirements-quality-2026-12-16`）还是去日期 stem 未定义；写入责任方（技能执行者或调用方）与退出码 1/2 时是否仍写该 JSON 未规定；退出码 1 的「先修复 checklist 并重跑至退出 0」在 error 源自 requirements 侧真实缺陷时无显式停止/豁免路径，可能成为不可满足的门。
- **evidence**: `requirements.md:239` 与 `:240` 的 `<checklist-stem>` / `<stem>` 字样；`:239` 未规定写文件主体与失败分支写盘义务；`:239`「退出码 1（error）时先修复 checklist 并重跑至退出 0 再进入报告」无退出/豁免分支；CHK020/CHK021 (`checklists/requirements-quality-2026-12-16.md:51–52`) 未勾选。
- **propagation_surface**: create-checklist 技能正文 → driver U4 复跑与 verdict 判据 → 阶段证据文件

### r3-a1-F009
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:245` (FR-021); `:351` (SC-005); `checklists/requirements-quality-2026-12-16.md:58,60` (CHK024/CHK026)
- **statement**: FR-021 对 `sanitize-materials` 的 [[STR-002]] 只要求「落在可检索处并有守卫测试断言」，未给出「语境正确」（与 layout lane L1–L4、archive-not-delete 一致）的可判定判据；同时 `docs/reference/commands/migrate.md` 为开发文档不随框架分发（FR-024 的分发对象也不含 docs），需求未说明下游项目在 `unknown-residue` 拒绝时如何看到修复入口（`src` 报文随 CLI 分发但替换文本本身是否足够未表述）。
- **evidence**: `requirements.md:245` 原文仅「明确写为字面量 [[STR-002]]，与 layout lane L1–L4 的收敛机制及 archive-not-delete 一致…可检索处并有守卫测试断言」；`:251` FR-024 分发对象仅 `scripts/`、`shared/`、`templates/`、`skills/`；CHK024 (`:58`)、CHK026 (`:60`) 均未勾选。
- **propagation_surface**: `skills/internal/sanitize-materials/SKILL.md` + 守卫测试 → 下游项目用户可见拒绝报文

### r3-a1-F010
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:258` (FR-028); `:355` (SC-009); `checklists/requirements-quality-2026-12-16.md:78–79` (CHK035/CHK036)
- **statement**: SC-009/FR-028 的包含性声明仍欠判定：(a)「未定义聚合词清零」中的「未定义聚合词」未定义词表与识别口径；(b) SC-009 只写「允许集之内结构不变量成立」未逐条列举，FR-028 仅在括号内给出三项；(c) 比较单元（plan 的 Expected Artifact Set）在声明时刻是否冻结、带日期新增证据文件属允许差异成员还是比较单元之外未说明，且 FR-028 刚加入的 `checklists/` 产物类与 plan EAS 的对应关系未定量。
- **evidence**: `requirements.md:258`「未定义聚合词清零；违规计数 = 0」；`:355`「允许集之内结构不变量成立」无逐项枚举；quality checklist CHK035 (`:78`) 点名「未定义聚合词按什么词表识别」「结构不变量未逐条列出」，CHK036 (`:79`) 点名比较单元可被 plan 小修修改；两行均未勾选。
- **propagation_surface**: SC-009 验证证据（变更集归类记录 + 不变量检查）→ implement/verify 收口门

### r3-a1-F011
- **severity**: MEDIUM
- **category**: coverage gap
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252` (FR-025); `:353` (SC-007); `.specify/features/127-deterministic-checklist-gate.md:46` / `.specify/features.md:137` («affected 7 test files»); `checklists/requirements-quality-2026-12-16.md:71–72` (CHK031/CHK032)
- **statement**: FR-025 用「至少含」列出 5 个路径模式（4 个具名测试文件 + `tests/integration/test_store_layout_migration_*`，至多约 6 个文件），而注册载体记录 Fact Impact Sweep 为「affected 7 test files / 7 fact entries」，第 7 个受影响钉值未在需求正文具名（checklist 指 C-38 列出的 `test_expression_compatibility.py` 未提）；SC-007/FR-025 的「冻结基线」未点名基线文件路径、冻结时机与 owner。
- **evidence**: `requirements.md:252`「至少含」后的 5 个路径模式；`.specify/features/127-deterministic-checklist-gate.md:46`「affected: 7 test files / 7 fact entries」；`.specify/features.md:137`「Fact Impact Sweep affected 7 test files / 7 entries」；CHK031/CHK032 (`:71–72`) 未勾选。
- **propagation_surface**: implement 的既有钉值同趟更新 → 回归失败名基线比较（SC-007）→ verification 证据

### r3-a1-F012
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:10–14` (Input); `:210` (FR-001); `:354` (SC-008); `checklists/requirements-quality-2026-12-16.md:17–18` (CHK001/CHK002)
- **statement**: FR-001/SC-008 的「逐字承载」比较载荷边界未定义：`**Input**` 行内前缀、引号、首尾空白与末尾标点是否纳入逐字符窗口，中文全半角标点/斜杠代码片段如何比较仅靠默契；FR-001 写「与简报 §1 逐字符相等」而 SC-008/US1 写「§1.1/§1.2」；简报位于受制裁临时根，需求未声明持久副本或指纹作为可复算锚，临时载体清理后无法复核 SC-008。
- **evidence**: `requirements.md:10–14` 五段 `**Input**...` 行；`:210`「五段引文与简报 §1 逐字符相等」；`:354`「与派发简报 §1.1/§1.2 逐字符一致」；CHK001 (`:17`) 指简报在 `.specify/.tmp/sdd-loop/tmp/…/brief-requirements.md` 且临时载体清理后不可寻；CHK002 (`:18`) 点名比较载荷边界。
- **propagation_surface**: SC-008 证据 `test-evidence/verbatim-check.txt` → 后续阶段委托保真复核（constitution XXV 台账）

### r3-a1-F013
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:257` (FR-027); 对照 `:61`, `:185`, `:221`, `:252`, `:296`, `:308`, `:335`, `:347`, `:359`, `:365`
- **statement**: 测试唯一入口路径前后不一致：FR-027 写 `.specify/scripts/bash/run-tests.sh`，其余 10 处（现状锚点、US7、FR-009、FR-025、A-11、RS-001、EP-006、SC-001、SC-001 Source、SC-007 Source）均写 `scripts/bash/run-tests.sh`；既然声称「唯一入口」，两个路径形态必有其一错误。
- **evidence**: `grep -n "run-tests.sh" requirements.md` → 仅 `:257` 为 `.specify/scripts/bash/run-tests.sh`，其余均为 `scripts/bash/run-tests.sh`；`:61` 现状锚点写「唯一入口 `scripts/bash/run-tests.sh`」；quality checklist CHK032 (`:72`) 亦以 `script-interface-check.py` 基线面未具名。
- **propagation_surface**: implement/tests 调用与证据命令 → SC-001/SC-007 取证

### r3-a1-F014
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25,26,44`; 对照 `requirements.md:76–185`, `:288` (A-03), `:225` (FR-010)
- **statement**: requirements 阶段质量清单含过时读数与裁定：(a) `:25` 称「7 个用户故事共 18 条 Given/When/Then」而实测 20 条；(b) `:26` 称「13 类边界情形」而 `requirements.md` Edge Cases 为 12 个 bullet（把 file:line 内的「仓库根不可解析降级」拆出单独计数）；(c) `:44` 称「lint 载体同族拆分由 plan 裁定」，与 clarify 已裁定 A-03/FR-010「同一校验器引擎 `--lint` 模式承载、不建兄弟脚本」矛盾（尽管 `:46` 已记录 clarify 回写，该行未同步）。
- **evidence**: 复算脚本：`requirements.md` `^\d+\. \*\*Given\*\*` 20 条（US1 2 / US2 5 / US3 4 / US4 2 / US5 3 / US6 1 / US7 3）；Edge Cases `^- \*\*` 12 条；`checklists/requirements.md:25,26,44` 原文；`requirements.md:288` A-03「同一校验器引擎…不建兄弟脚本」。
- **propagation_surface**: analyze/checklist 审阅与追溯读数；无独立下游执行面（按 surface 判级）

### r3-a1-F015
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:219` (FR-007); `:220` (FR-008); `:194–195` (Edge Cases); `checklists/requirements-quality-2026-12-16.md:31–32` (CHK009/CHK010)
- **statement**: `forbidden-leading` 与 `file-line` 的提取边界未闭合：FR-007/Edge 未定义「首个词」是否跳过前导空白/标点、是否剥离 Markdown 强调/反引号（如 `**Verify**`、`` `Check` ``）；FR-008 未定义 `file:line` 匹配面是仅代码跨度还是整条 item 文本、单条多项引用、含冒号/尾随句点路径的解析规则，仅给出了符号链接 realpath 在仓库根内的放行规则。
- **evidence**: `requirements.md:219` 只写「项正文首个词、大小写不敏感、词边界匹配」；`:220` 只写「形如 `<仓库相对路径（含扩展名）>:<行号>` 的引用」；`:194–195` 复述未增补；CHK009 (`:31`)、CHK010 (`:32`) 未勾选。
- **propagation_surface**: 引擎 forbidden-leading/file-line 解析实现与红/绿 fixture → SC-001

### r3-a1-F016
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:371–378` (Shared Strings); `:380` (Citation convention); 对照 `:211,229,235,252,353`
- **statement**: 两处 STR 引用卫生漂移：(a) Shared Strings `Consumed by` 列不完整——STR-001 实被 FR-003、FR-010、FR-018、FR-019、SC-001、SC-002、SC-004 引用，表只列 FR-003、FR-018、FR-019、SC-001；STR-002 实被 FR-021、FR-025、SC-005、SC-007 引用，表只列 FR-021、SC-005；STR-003 实被 FR-020、SC-004、SC-005 引用，表只列 FR-020、SC-004；STR-006 实被 FR-016、FR-017、SC-003 引用，表只列 FR-016、SC-003。(b) Citation convention 要求引用字面量写 `[[STR-NNN]]` 不再手抄，但 FR-014 (`:229`) 与 FR-017 (`:235`) 手抄 `scripts/python/validate-checklist.py` 且无 [[STR-001]]；FR-002 (`:211`)、FR-025 (`:252`)、SC-007 (`:353`) 手抄 `--feature` 且无 [[STR-003]]。
- **evidence**: 复算脚本提取 `^- \*\*(FR|SC)-\d+\*\*` 行中 `[[STR-00N]]` 与字面值出现：STR-001 users `['FR-003','FR-010','FR-018','FR-019','SC-001','SC-002','SC-004']` vs 表 `FR-003, FR-018, FR-019, SC-001`；STR-002 `['FR-021','FR-025','SC-005','SC-007']` vs `FR-021, SC-005`；STR-003 `['FR-020','SC-004','SC-005']` vs `FR-020, SC-004`；STR-006 `['FR-016','FR-017','SC-003']` vs `FR-016, SC-003`；字面无 token 行：FR-014/FR-017 (STR-001)、FR-002/FR-025/SC-007 (STR-003)。
- **propagation_surface**: 测试/守卫对 Shared Strings 的引用解析与命名漂移检查

### r3-a1-F017
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226` (FR-011); `:229` (FR-014); `checklists/requirements-quality-2026-12-16.md:33` (CHK011)
- **statement**: 闭合词汇的常量归属不完整：FR-011 内联定义 quantifier 与 condition 两个闭含集合，但 FR-014 只点名 7 个常量（`FORBIDDEN_LEADING`/`TRACE_MARKERS`/`MODAL_VERBS`+档位/`CREDENTIAL_TERMS`/`CHANNEL_TERMS`/`TRACEABILITY_FLOOR_PERCENT`/`SOFT_CAP_ITEMS`），量词/条件引导词（及辅助词）无命名常量归属，与 FR-014「闭合词汇…唯一机器可读定义点为模块级常量」的指针关系断裂；requirements.md 自身内联枚举是否算允许的叙述副本亦未声明。
- **evidence**: `requirements.md:226` 列出 `quantifier`/`condition` 短语集但无常量名；`:229` 常量清单无对应项；CHK011 (`:33`) 点名 C-15 常量清单含 `QUANTIFIERS`/`CONDITION_LEADERS`/`QUESTION_AUXILIARIES`/`PREDICATE_LEADERS` 未被 FR-014 吸收，且问题「需求文本自身是否算允许的叙述副本」未答。
- **propagation_surface**: 引擎模块常量定义 → methodology owner 页路径+常量名指针 → 测试

### r3-a1-F018
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014); `:233` (FR-015); `:249` (FR-022); `checklists/requirements-quality-2026-12-16.md:34,44,66` (CHK012/CHK016/CHK029)
- **statement**: 三处指针化/中性验收判据未定义：(a) FR-015 要求模板「MUST NOT 含 spec 本地占位或其它 spec 专有 token」，但「其它 spec 专有 token」无封闭判据；(b) FR-022 要求「删去数值副本，只指向方法指引 owner 与引擎常量」，但「数值副本」未给出判定面（如 40/80% 字面出现即违规还是仅阈值语境）；(c) FR-014 要求每条检查/lint「至少有一对红/绿 fixture 示例」但未指明归属载体（methodology 页示例 vs tests fixture）与最小形态。
- **evidence**: `requirements.md:233`、`:249`、`:229` 原文；CHK016 (`:44`)、CHK029 (`:66`)、CHK012 (`:34`) 对应问题均未勾选；无「spec 专有 token」「数值副本」的定义段落。
- **propagation_surface**: 模板/命令模板/技能文本编辑与守卫断言 → SC-002/SC-003 证据

### r3-a1-F019
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/127-deterministic-checklist-gate/requirements.md:5,31,297,335–336`; 对照 `.specify/features.md:137`, `.specify/features/127-deterministic-checklist-gate.md:6,90–91`, `checklists/requirements-quality-2026-12-16.md:7`
- **statement**: requirements.md 中的状态/前提读数未标明为 dated 快照且与当前注册载体/plan 读数不一致：头 `**Status**: Draft`、`:31`「状态读数为 `Draft`」、A-12 (`:297`)「Feature 127 注册为 `Draft`」，而两注册载体当前均为 `Planned`（features.md:137、feature detail:6 及 Status Tracking plan 行）；EP 表 `:335–336` 仍标 EP-006/EP-007 `unverified`，而质量清单 `:7` 记录 plan 的 Execution Premises 8 行全部 `verified`（`:326` 虽说明权威读数归 plan，但表格行本身无时效标注）。
- **evidence**: `grep -n '\bDraft\b\|\bPlanned\b' requirements.md` 命中 `:5,31,297`；`.specify/features.md:137` 第 4 列为 `Planned`；`.specify/features/127-deterministic-checklist-gate.md:6` `**Status**: Planned`；requirements `:335`/`:336` 的 `unverified`；quality checklist `:7`「Execution Premises 8 行全部 verified」。
- **propagation_surface**: 状态审阅与 analyze/status 读数（无执行面下游；按 surface 判级）

## Checklist H-pass accountability (`[Gap]` unchecked items)

- `checklists/requirements-quality-2026-12-16.md` unchecked `[Gap]` items: 2 (`CHK017`, `CHK028`).
- `CHK017 disposition: raised-as-finding r3-a1-F005`
- `CHK028 disposition: raised-as-finding r3-a1-F006`
- `unchecked=2 / unraised=0 / undispositioned=0 → unchecked + unraised + undispositioned = 0`

## Cross-domain references (not used as判定依据)

- None; all evidence lines above are inside the declared read domain or caliber-owner files.

## Notes

- Full re-read round: all five domain files were re-read end-to-end; counts and literal occurrences were recomputed with read-only commands (python/shell) against the domain files only. No prior-round report or external evidence file was read.
- Two registry carriers (`.specify/features.md:137` and `.specify/features/127-deterministic-checklist-gate.md:6`) agree on `Planned`; feature binding (127) and its paths agree across both carriers and requirements.md § Related Feature.
- Both checklists carry non-empty `**Readers**:` / `**Reading scenario**:` declarations inside the first 40 non-empty lines; 40/40 CHK items carry `Req §` / `C-` anchors and dimension tags; 28/28 FR, 9/9 SC and 42/42 clause ids are referenced by the dated quality checklist (verified by script).
