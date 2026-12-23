# analyze-r5-a1 findings — 127-deterministic-checklist-gate

- Line: `127-deterministic-checklist-gate` / Run: `r20261216T075306Z-127a` / Package: `analyze-r5-a1`
- Mode: full re-read (no prior-round inheritance), read-only
- Read domain: `.specify/specs/127-deterministic-checklist-gate/requirements.md` (401 lines), `checklists/requirements.md`, `checklists/requirements-quality-2026-12-16.md`, `.specify/features.md` (row 127 at line 137, `**Total Features**: 121`), `.specify/features/127-deterministic-checklist-gate.md`
- Concurrency reading: `requested=24 / effective=1 / effective_reason=single-unit`
- Summary: **17 findings — CRITICAL 0 / HIGH 0 / MEDIUM 12 / LOW 5**
- H-pass accountability: unchecked `[Gap]` items = 2 (`CHK017` → `r5-a1-F007`, `CHK028` → `r5-a1-F008`); `unchecked + unraised + undispositioned = 0`

## Mechanical checks that passed (evidence base for absence of further findings)

- `requirements.md`: 28 FR (FR-001…FR-028), 9 SC (SC-001…SC-009; Path final 4 / supporting 5), 15 A (A-01…A-15), 13 RS, 8 EP, 11 Q lines (6 + 5), 6 STR; all `FR-/SC-/A-/RS-/EP-` references resolve; all non-exempt FRs covered by RS rows (exempt = FR-001/002/026/028 as declared at line 322); RS Premises union = EP-001…EP-008.
- Reader declarations (`**Readers**:` / `**Reading scenario**:` in first 40 non-empty lines, non-empty values): pass on requirements.md, both checklists, feature detail.
- Dated checklist: 40 CHK (`CHK001…CHK040` contiguous/unique, 0 checked), all 40 carry quality-dimension tags and `Req §`/`C-` anchors, cites 28/28 FR, 9/9 SC, 42/42 C; `[Gap]` items = CHK017, CHK028.
- Feature registry carriers: row 127 status `Planned` == detail status `Planned`; row has 9 columns; `**Total Features**`: 121 == 121 numeric data rows.
- STR table values/literals consistent across FR/SC definitions; `--help/--version`-related wording, modal-verb rule (post-r3), and soft-cap rule (post-r4) are internally consistent across FR/Edge Cases/A-05/SC-003/Clarifications where restated.

## Findings

### r5-a1-F001
- id: `r5-a1-F001`
- severity: `MEDIUM`
- category: `underspecification`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210` (FR-001), `:354` (SC-008), `:60` (现状锚点); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:17-18` (CHK001/CHK002)
- statement: FR-001/SC-008 的「可复算判据」把逐字符比对的 canonical 参照物指向派发简报 §1.1/§1.2（临时根下的临时文件），需求自身未声明持久副本或指纹（哈希/字符数摘要），也未定义被比较载荷的字符窗口（`**Input**: User description:` 前缀、引号、首尾空白、末尾标点、全/半角标点是否入窗）；临时载体清理后复核者无法独立复算 SC-008。
- evidence: `requirements.md:60` 声明「原文以简报 §1.2 为 canonical，逐字进入 `**Input**`」；全文检索 `哈希|指纹` = 0 命中；`:210` 写「五段引文与简报 § 逐字符相等」；`:354` SC-008「判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`」；`:10-14` 五段 Input 行的前缀形态不同（`**Input**: User description: "…"` vs `**Input (backlog … verbatim)**: "…"`）；q2:17 CHK001 指明简报位于 `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md` 临时根，q2:18 CHK002 列出的载荷边界未在 requirements 正文定义。
- propagation_surface: SC-008 验收判据与 `verbatim-check.txt` 证据（复核/验证层）

### r5-a1-F002
- id: `r5-a1-F002`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226` (FR-011), `:229` (FR-014), `:395` (Clarifications Q6); `checklists/requirements-quality-2026-12-16.md:33` (CHK011)
- statement: FR-011 定义 scope-predicate 的闭含量词/条件引导词集合并依赖「首助动词」「首个动词」提取，但 FR-014 与 Clarifications Q6 的引擎常量唯一清单只列 `FORBIDDEN_LEADING` / `TRACE_MARKERS` / `MODAL_VERBS` / `CREDENTIAL_TERMS` / `CHANNEL_TERMS` / `TRACEABILITY_FLOOR_PERCENT` / `SOFT_CAP_ITEMS`，没有这些集合及辅助/谓词词表的常量名与 owner；同时 FR-011/012/013 内联复制闭集而 FR-014 只称「唯一机器可读定义点」，未声明 requirements 自述枚举是否属允许的叙述副本。
- evidence: `requirements.md:226` 闭集枚举 +「问句项取首助动词之后至首个动词前的主体短语」；`:229` 常量清单无 `QUANTIFIERS`/`CONDITION_LEADERS`/`QUESTION_AUXILIARIES`/`PREDICATE_LEADERS`；`:395` 常量清单同样缺项；q2:33 CHK011 原文指出 C-15 常量清单多出 `QUANTIFIERS` / `CONDITION_LEADERS` / `QUESTION_AUXILIARIES` / `PREDICATE_LEADERS`（C 条款属 cross-domain，仅作参照）。
- propagation_surface: plan/契约常量定义与引擎实现（FR-011 提取/归一化规则）

### r5-a1-F003
- id: `r5-a1-F003`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:225` (FR-010), `:124` (US3 AS4), `:288` (A-03), `:395` (Clarifications Q6)
- statement: `--lint` 的实参占位在需求内存在两套写法：FR-010 为 `<RULES>`（可重复或逗号枚举），US3 AS4 / A-03 / Clarifications Q6 写 `<rule|all>`（隐含单值），接口契约的规范调用形态不唯一。
- evidence: `:225`「`--lint <RULES>` 接受封闭规则名 … 及 `all`（可重复或逗号枚举…）」；`:124`「`--lint <rule|all>` 经 [[STR-001]]」；`:288`「`--lint <rule|all>` 模式承载」；`:395`「`--lint <rule|all>` 模式」。
- propagation_surface: contracts CLI 接口契约与 `--lint` 参数解析测试

### r5-a1-F004
- id: `r5-a1-F004`
- severity: `MEDIUM`
- category: `coverage-gap`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:225` (FR-010), `:221` (FR-009), `:229` (FR-014), `:235` (FR-017), `:349` (SC-003)
- statement: r4 在 FR-010 把 soft-cap 检查加入默认结构模式「五项检查」（`checks[]` label `soft-cap`），但未同步更新测试/示例/规则说明的覆盖枚举：FR-009 测试覆盖仍只列四类检查；FR-017 规则说明范围写「检查项 FR-005…FR-008」；FR-014「每条检查项至少一对红/绿 fixture 示例」是否包含 soft-cap 检查未定，soft-cap 检查的红/绿 fixture 与测试义务无明确承载。
- evidence: `:225`「默认结构模式五项检查——四项结构检查…加 soft-cap 检查」；`:221`「覆盖 `chk-contiguous`、`traceability`、`forbidden-leading`、`file-line` 各自的红/绿 fixture」（无 soft-cap）；`:235`「检查项 FR-005…FR-008、lint FR-011…FR-013 的口径、规则名称、溢出声明语法 [[STR-006]] 与红/绿示例」；`:229`「每条检查项与每条 lint MUST 至少有一对红/绿 fixture 示例」；`:349` SC-003 仅写「边界样例」。
- propagation_surface: 测试/守卫（FR-009 测试范围、FR-014 fixture）+ 方法指引规则说明

### r5-a1-F005
- id: `r5-a1-F005`
- severity: `MEDIUM`
- category: `coverage-gap`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:256-257` (FR-026/FR-027), `:308` (RS-001), `:322` (不占 RS 行列表), `:347-355` (SC-001…SC-009); `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:21,32`
- statement: FR-026 与 FR-027 未出现在任何 Acceptance Scenario 或 SC 的承载列表中（FR-026 仅见于 `:322` 的豁免清单，FR-027 仅见于 RS-001 的 FR 列），与 `checklists/requirements.md:32`「每条 FR 被至少一个 Acceptance Scenario 或 SC 承载」及 `:21`「每条带可复算判据或明确验收场景」的断言矛盾；requirements→SC 覆盖存在 2 条缺口。
- evidence: 程序计数：FR-001…FR-028 中仅 FR-026/FR-027 未命中 User Scenarios & Testing 段落与 SC 承载列表；`FR-026` 出现行 = 256,322；`FR-027` 出现行 = 257,308；`checklists/requirements.md:21,32` 原文断言。
- propagation_surface: SC/验收追溯矩阵 → analyze/implement 验证计划

### r5-a1-F006
- id: `r5-a1-F006`
- severity: `MEDIUM`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:24,38,50,77` (CHK005/CHK013/CHK019/CHK034); `.specify/specs/127-deterministic-checklist-gate/requirements.md:216,234,239,258,349,355`
- statement: dated checklist 的若干未勾选项仍以修复前需求文本为前提，现与当前 requirements 正文直接冲突：CHK019 称 FR-018 的命令不带 `--json`（现 FR-018 命令已含 `--json`）；CHK034 称 `checklists/` 下 dated checklist 不在 SC-009 允许集（现 FR-028/SC-009 已明文包含该产物类）；CHK013 引用的「允许且不产生 finding」旧句与现 FR-016/Edge/A-05/SC-003 的「不豁免其它检查」不一致；CHK005 的「FR-004 只写…」前提已过时（现 FR-004 已详述 version/动作前回答/退出码）。清单未附 disposition/recheck 记录承接这些已消解的前提。
- evidence: q2:50 CHK019 原文 vs `requirements.md:239`（`--json` 已在命令中）；q2:77 CHK034 原文 vs `requirements.md:258` 与 `:355`（已含 `checklists/` 下 dated checklist 产物类）；q2:38 CHK013 vs `requirements.md:234` / `:349` 与 Edge Cases `:198`；q2:24 CHK005 vs `requirements.md:216`；q2 Notes `:101` 说明未勾选行原样留存、答复应入新的 recheck 文件（本写域内无 `recheck-*.md` 承接）。
- propagation_surface: requirement-quality checklist 复审（recheck 决策；复核者面对已失效前提）

### r5-a1-F007
- id: `r5-a1-F007`
- severity: `MEDIUM`
- category: `underspecification`
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:45` (CHK017 `[Gap]`); `.specify/specs/127-deterministic-checklist-gate/requirements.md:233` (FR-015), `:349` (SC-003)
- statement: 未勾选 `[Gap]` 项 CHK017 显式立案：FR-015/SC-003 要求「由模板生成的最小 checklist」经 reader 面首跑 exit 0 及删行/清值变异探针判红，但「最小 checklist」的必需章节、条目数、是否含示例项未定义，无固定 fixture 形态（CHK017 其余子问已由 FR-015 的变异探针与冒号/前导空白语法回答）。
- evidence: q2:45「「由模板生成的最小 checklist」是否定义——最小 checklist 的必需部分、条目数与是否包含示例项由谁决定…」；`requirements.md:233` 仅出现「由模板生成的最小 checklist MUST 经 … 首跑 exit 0」；`:349` SC-003 同词无定义；全文无「最小 checklist」构成定义。
- propagation_surface: SC-003 契约测试 fixture 与证据（模板 reader 门首跑/变异探针）
- H-disposition: `CHK017 disposition: raised-as-finding r5-a1-F007`

### r5-a1-F008
- id: `r5-a1-F008`
- severity: `MEDIUM`
- category: `underspecification`
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:65` (CHK028 `[Gap]`); `.specify/specs/127-deterministic-checklist-gate/requirements.md:251` (FR-024), `:352` (SC-006)
- statement: 未勾选 `[Gap]` 项 CHK028 显式立案：FR-024/SC-006 要求 fresh `specify init` fixture 收到模板/方法指引/校验器，但 fixture 的构成（所选 agent/平台/脚本壳、临时根与清理、逐字节验收对象清单）未定义，SC-006 证据「init fixture 清单」无可复算构造；FR-024 已声明不改 init 引擎语义与既有 `copy_tree_with_rewrite` 路径，属已答部分。
- evidence: q2:65 CHK028 原文；`requirements.md:251` 只列三类收到产物与 `copy_tree_with_rewrite` 路径 `scripts/`→`.specify/scripts`、`shared/`→`.specify/shared`、`templates/`、`skills/`；`:352` SC-006 只称「fresh `specify init` fixture 项目收到更新后的…」；全文无 agent/平台/脚本壳/临时根/清理定义。
- propagation_surface: SC-006 fresh-init 验收 fixture 与证据
- H-disposition: `CHK028 disposition: raised-as-finding r5-a1-F008`

### r5-a1-F009
- id: `r5-a1-F009`
- severity: `MEDIUM`
- category: `coverage-gap`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:251` (FR-024), `:352` (SC-006), `:239` (FR-018), `:245` (FR-021), `:249` (FR-022)
- statement: FR-024 的 fresh-init 验收对象只列 template、methodology、validator script 三类，未验收经本特性修改的 `skills/` 产物（sanitize-materials 的 [[STR-002]] 修复入口字面量、create-checklist 的校验器调用/Wrap-up）；虽然 FR-024 路径列举包含 `skills/`，SC-006 的判据与证据未断言这些技能到达 fresh 项目，下游分发回归不可见。
- evidence: `:251`「收到更新后的 `templates/checklist-template.md`…、`shared/guidelines/checklist-methodology.md` 与新校验器脚本（经…路径：…、`templates/`、`skills/`）」；`:352` SC-006「收到更新后的 checklist 模板、方法指引与校验器脚本」；`:245` FR-021 要求 sanitize-materials 技能含 [[STR-002]]；`:239`/`:249` create-checklist/命令模板变更；`:252` FR-025 守卫断言本仓技能/镜像，未断言 fresh fixture 收到 skills 版本。
- propagation_surface: SC-006 验收对象 + fresh-init fixture 断言（下游分发面）

### r5-a1-F010
- id: `r5-a1-F010`
- severity: `MEDIUM`
- category: `ambiguity`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:217` (FR-005), `:191-192` (Edge Cases); `checklists/requirements-quality-2026-12-16.md:29` (CHK007)
- statement: FR-005 与 Edge Cases 未定义 checklist item 识别边界：围栏代码块（```）内的 `- [ ] CHK###` 行是否参与识别、`- [X]` 大写是否接受（FR-005 只列 `- [x]`）、以及全部行均为畸形行时「逐项报告」与「0 条项退出 2」的优先级；同一输入可判两义。
- evidence: `:217` 识别形态 `- [ ] CHK###` / `- [x] CHK###`（无 `[X]`、无围栏排除）；`:192`「逐项报告，不归一化掩盖」；`:191`「0 条 checklist 项 → 退出码 2」与 FR-005「0 条项 MUST 按退出码 2 处理」并存；q2:29 CHK007 原文指出围栏/大写 `[X]`/畸形行边界未封闭；全文 grep `[X]` = 0 命中。
- propagation_surface: validator `chk-contiguous`/item 识别实现与契约测试 fixture

### r5-a1-F011
- id: `r5-a1-F011`
- severity: `MEDIUM`
- category: `feature-linkage`
- artifact: `.specify/features.md:137` (127 行), `.specify/features/127-deterministic-checklist-gate.md:8,80-81,86-91`; `.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:1,4`
- statement: 最新落盘阶段产物为 checklist 阶段 dated 文件 `checklists/requirements-quality-2026-12-16.md`，但两注册载体仍止于 tasks 记录：`features.md` 127 行 Last Updated 与详情 Last Updated/Status Tracking 均无 checklist 阶段条目；详情 Related Files 的 Quality Checklist 只列 requirements-stage `checklists/requirements.md`，Evidence 清单未含 `checklist-gates.txt` 等 checklist 证据；两载体与最新产物集合不一致（记录义务 owner `.specify/shared/workflow/feature-integration.md` § Core Protocol 属 cross-domain，未读，仅标出待核）。
- evidence: q2 文件存在且 `Created: 2026-12-16`；`features.md:137` Last Updated cell 末尾为 tasks 段（「状态保持 Planned；表头与数据行同趟编辑」）；detail `:8` 末尾「…状态保持 Planned）」为 tasks；detail `:86-91` Status Tracking 行 = requirements/clarify/plan/tasks（4 行）；detail `:80`「Quality Checklist: …/checklists/requirements.md」；detail `:81` Evidence 列表无 `checklist-*` 文件。
- propagation_surface: feature 注册表/详情记录（跨阶段追溯；下游 review/implement 读取）

### r5-a1-F012
- id: `r5-a1-F012`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25-26`; `.specify/specs/127-deterministic-checklist-gate/requirements.md:88-185,191-202`; `checklists/requirements-quality-2026-12-16.md:6,95`
- statement: requirements-stage checklist 的计数读数与当前 requirements/dated checklist 不一致：称「7 个用户故事共 18 条 Given/When/Then」，实际编号 Acceptance Scenarios 共 20 条（US1 2 / US2 5 / US3 4 / US4 2 / US5 3 / US6 1 / US7 3）；称「13 类边界情形」，requirements 实际 Edge Cases bullet 为 12 条（行 191-202），dated checklist 也计 12 条。
- evidence: q1:25「18 条 Given/When/Then」；q1:26「13 类边界情形」；程序计数 GWT = 20（lines 88,89,103-107,121-124,138,139,153-155,169,183-185）；Edge Case bullets = 12（lines 191-202）；q2:6「12 条 Edge Cases」、q2:95「Edge Cases=12」。
- propagation_surface: none（历史 checklist 自检读数；无下游产物继承）

### r5-a1-F013
- id: `r5-a1-F013`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014), `:235` (FR-017), `:252` (FR-025), `:353` (SC-007), `:380` (Citation convention), `:373-378` (STR table)
- statement: 违反本文件 `:380` 的 Citation convention（FR/契约/任务/测试引用字面量须写 `[[STR-NNN]]`，不再手抄）：FR-014 与 FR-017 直接手抄 STR-001 字面量 `scripts/python/validate-checklist.py` 且未附 `[[STR-001]]`；FR-025 / SC-007 手抄 `--feature <FEATURE>` 未附 `[[STR-003]]`（FR-020 同一字面量同时带标签），共享字面量引用标签不全，后续字面量改名/检索会漏。
- evidence: `:229` 与 `:235` 含 literal `scripts/python/validate-checklist.py` 且行内无 `[[STR-001]]`；`:252` 与 `:353` 含 `--feature <FEATURE>` 且行内无 `[[STR-003]]`；`:380` 规则原文；`:373-378` STR 表值。
- propagation_surface: requirements/契约/测试的字面量引用一致性（后续 STR 改名同步面）

### r5-a1-F014
- id: `r5-a1-F014`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:275,279` (Key Entities); `:227-229` (FR-012/FR-014), `:234` (FR-016)
- statement: Key Entities 两处与 FR 正文不一致：(1) `Normative Modal` 写「闭合情态动词（`MUST` / `MUST NOT` / `SHALL` / `SHOULD` / `MAY` 等）」——对闭集用「等」且缺 `SHALL NOT` / `SHOULD NOT` 及三档强度（FR-012 为闭合七形三档）；(2) `Soft Cap Rule` 写「方法指引拥有的 checklist 项数软上限与超限裁决规则」，而 FR-014/FR-016 规定阈值唯一数值定义点为引擎常量 `SOFT_CAP_ITEMS = 40`，方法指引只拥有规则叙述/声明语法并按指针引用。
- evidence: `:275` 原文；`:279` 原文；`:227`「强档 `MUST`、`MUST NOT`、`SHALL`、`SHALL NOT`；中档 `SHOULD`、`SHOULD NOT`；弱档 `MAY`」；`:229` 与 `:234` 阈值 owner 原文。
- propagation_surface: none（术语条目误导风险；规范正文以 FR-012/014/016 为准）

### r5-a1-F015
- id: `r5-a1-F015`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239` (FR-018), `:154,240,289,350,397` (`<stem>`); `checklists/requirements-quality-2026-12-16.md:51` (CHK020)
- statement: 校验器证据文件名占位在 FR-018 用 `<checklist-stem>`、其余 5 处（US5 AS1、FR-019、A-04、SC-004、Clarifications Q8）用 `<stem>`；且 `<checklist-stem>`/`<stem>` 是否含日期后缀、以及 `--json` 写入在退出码 2（输入错误、无有效 JSON 输出）时的义务均未定义，与 q2 CHK020 的未决问题一致。
- evidence: `:239`「`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`」；`:154`/`:240`/`:289`/`:350`/`:397` 均为 `<stem>`；`:239` 命令带 `--json`；`:216` 退出码 2 = 输入/解析错误；全文无 stem 定义或 exit-2 写文件例外。
- propagation_surface: FR-018/FR-019/SC-004 证据落点路径 + 实现测试契约

### r5-a1-F016
- id: `r5-a1-F016`
- severity: `LOW`
- category: `inconsistency`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:284` (Assumptions heading), `:31,:297` (status), `:5`; `.specify/features.md:137`; `.specify/features/127-deterministic-checklist-gate.md:6,91`
- statement: 时效表述不一致：Assumptions 节标题仍写「clarify 阶段可推翻」，而同节 A-02…A-10/A-12/A-15 已标「clarify 已裁定/已精化」（clarify 已运行完毕）；`requirements.md:31/:297` 与 q1:45 仍写 Feature 状态 `Draft`，而两注册载体当前状态为 `Planned`（未在 requirements 处标明为 requirements/clarify 阶段快照）。
- evidence: `:284` 标题原文；`:287-295,297,300` 各 A 项的「clarify 已裁定」；`:31`「状态读数为 `Draft`」；`:297`「Feature 127 注册为 `Draft`」；q1:45「Status `Draft`」 vs `features.md:137` status cell `Planned` 与 detail `:6` `**Status**: Planned`、detail `:91` 最后 tasks 行状态 `Planned`。
- propagation_surface: none（历史记录时效表述；读者核对状态时产生歧义）

### r5-a1-F017
- id: `r5-a1-F017`
- severity: `MEDIUM`
- category: `ambiguity`
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:228` (FR-013), `:227` (FR-012), `:196` (Edge Cases); `checklists/requirements-quality-2026-12-16.md:34` (CHK012)
- statement: `credential-channel-cross-reference` 未像 FR-012 那样声明排除行内代码跨度/围栏代码块，也未规定定义触发词本身的 FR-013 行是否参与扫描（自触发）；FR-013 的触发词与示例均写在反引号内，若按 ASCII 词边界/CJK 子串提取则 FR-013 自身即命中触发集，缺少自指豁免与代码跨度排除规则。
- evidence: `:228` 触发词位于代码跨度内（`CREDENTIAL_TERMS = {credential, credentials, 凭据}` / `CHANNEL_TERMS = {channel, channels, 通道}`），行内无「排除反引号/围栏」字样；`:227` FR-012 明文「排除行内代码跨度（反引号内文本）与围栏代码块内的字样」；`:196` lint 误报边界未提 credential-channel 的代码跨度排除；q2:34 CHK012 原文问「对定义了触发词本身的 FR-013 行是否产生自触发 finding」。
- propagation_surface: 引擎 `credential-channel-cross-reference` 提取/过滤实现与 lint 测试 fixture
