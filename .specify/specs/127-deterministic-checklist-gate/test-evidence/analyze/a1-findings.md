# analyze-a1 findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-a1`
- round: 1
- mode: bounded read-only detection package (analysis layer; validator wave not in this package)
- concurrency: requested=24 / effective=1 / effective_reason=single-unit
- read domain (judging basis): `requirements.md` · `checklists/requirements.md` · `checklists/requirements-quality-2026-12-16.md` · `.specify/features.md` (row 127) · `.specify/features/127-deterministic-checklist-gate.md`
- write surface: this file only (`.specify/specs/127-deterministic-checklist-gate/test-evidence/analyze/a1-findings.md`)
- limits: `.specify/constitution.md` and plan/tasks/contracts are outside the read domain (`cross-domain`); constitution alignment was not adjudicated and plan-side statements are cited only as summarised inside read-domain artifacts.

## Findings

### a1-F001 · HIGH · inconsistency

- id: `a1-F001`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014) · `:317` (RS-010) · `:348` (SC-002)
- statement: 闭合词汇/阈值的单一定义点归属互相矛盾：FR-014（并见 FR-017:235）规定唯一机器可读定义点是引擎模块级常量、方法指引只按 `路径+常量名` 引用且不复述第二份词表/阈值；SC-002 与 RS-010 却写「规则名称、闭合词汇（引擎单一常量）与红/绿示例落方法指引单一定义点」/「校验器/lint 规则与闭合词汇落此单一定义点」。同一对象被两条规则派到两个不同的单一定义点。
- evidence: FR-014 L229: “唯一机器可读定义点 MUST 为引擎 `scripts/python/validate-checklist.py` 的模块级常量（单一常量单一集合，不设第二份副本）；`shared/guidelines/checklist-methodology.md` 为规则叙述、溢出声明语法与红/绿示例的 owner 页，按路径+常量名引用引擎常量而不复述独立第二份词表/阈值”；SC-002 L348: “规则名称、闭合词汇（引擎单一常量）与红/绿示例落方法指引单一定义点且其它载体只按指针引用”；RS-010 L317 Joint acceptance: “校验器/lint 规则与闭合词汇落此单一定义点（SC-002、SC-003）”。
- propagation_surface: plan contracts（校验器常量/规则清单）→ `shared/guidelines/checklist-methodology.md` 与 `scripts/python/validate-checklist.py` 的定义分工 → 守卫测试与 SC-002 验收

### a1-F002 · HIGH · inconsistency

- id: `a1-F002`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239` (FR-018) · `:240` (FR-019) · `checklists/requirements-quality-2026-12-16.md:50` (CHK019)
- statement: FR-018 给出的 `create-checklist` 调用命令 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <requirements.md>` 不含 `--json`，同句又要求把「该次 `--json` 输出」写入证据文件；FR-019 对同一读取链的 U4 复跑命令明确带 `--json`。同一接口调用的两处规范形态不一致，需求自身无法唯一判定 canonical 命令。
- evidence: FR-018 L239: 调用命令串无 `--json`，紧接“且 MUST 把该次 `--json` 输出写入 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`”；FR-019 L240: “driver checklist 阶段 U4 以同一命令复跑 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <spec-dir>/requirements.md --json`”；质量清单 CHK019 L50 同样标出该 [Conflict]。
- propagation_surface: `skills/internal/create-checklist/SKILL.md` 调用点 → tasks 的实施行 → `tests/contract/test_checklist_gate.py` 守卫与 `test-evidence/checklist-validator-*.json` 证据契约

### a1-F003 · HIGH · coverage-gap

- id: `a1-F003`
- severity: HIGH
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:258` (FR-028) · `:355` (SC-009) · `checklists/requirements-quality-2026-12-16.md:77` (CHK034)
- statement: SC-009/FR-028 的包含性声明把允许差异集限定为 plan 声明的 Expected Artifact Set 产物类 + 证据落点类；本阶段已产出 `checklists/requirements-quality-2026-12-16.md`（`checklists/` 下的 dated checklist，不属于 `test-evidence/` 证据落点，按域内质量清单读数亦不在 Expected Artifact Set 两列内）。允许集未覆盖 `checklists/` 的 checklist 产物类，SC-009 无法判定该产物的归类（允许差异还是违规），包含性判据不闭合。
- evidence: FR-028 L258: “比较单元 = plan 声明的 Expected Artifact Set 产物类与证据落点类；允许差异集由 plan 具名……允许集之外逐字节一致”；SC-009 L355: “比较单元 = plan 声明的 Expected Artifact Set 产物类 + 证据落点类；允许集之外与基线逐字节一致”；质量清单 CHK034 L77: “允许集 = plan Expected Artifact Set（292 成员）+ 证据落点类（test-evidence/、checkpoints/）；`checklists/` 下本阶段及后续阶段新增的 dated checklist 不在两者之列”。plan/EAS 本体为 cross-domain，未作判定依据。
- propagation_surface: SC-009 验收门（含结构不变量与违规计数）→ plan EAS 类目 → implement 范围闭合检查/tasks 证据

### a1-F004 · MEDIUM · coverage-gap

- id: `a1-F004`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252` (FR-025) · `:353` (SC-007) · `.specify/features/127-deterministic-checklist-gate.md:46` · `checklists/requirements-quality-2026-12-16.md:71` (CHK031)
- statement: FR-025 以「至少含」列举受影响既有钉值测试，可数出的文件条目为 4 个具名文件 + `tests/integration/test_store_layout_migration_*`（共 6 项），且未点名 `test_expression_compatibility.py`；而同域特性详情记录 plan 的 Fact Impact Sweep 为 “affected: 7 test files / 7 fact entries”，质量清单也计 7 个受影响 test files。7 个同趟更新未在需求中钉成可复算闭合清单，SC-007「受影响的既有钉值测试同趟更新」的「受影响」集合在需求层不可判定。
- evidence: FR-025 L252 列表：`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`tests/integration/test_store_layout_migration_*`；特性详情 L46: “Fact impact sweep … `affected: 7 test files / 7 fact entries`”；质量清单 L71/CHK031: “未提 `test_expression_compatibility.py`，而 C-38 与 Fact Impact Sweep 计 7 个受影响 test files”。
- propagation_surface: tasks.md 受影响测试更新行 → 既有钉值测试同趟更新 → SC-007 验收

### a1-F005 · MEDIUM · inconsistency

- id: `a1-F005`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:326,335-336` (Execution Premises) · `checklists/requirements-quality-2026-12-16.md:7,88` (CHK039)
- statement: requirements.md § Execution Premises 表内 EP-006、EP-007 的 `Status` 仍记 `unverified`（Evidence 写“待 plan/implement 实测”/“待 plan 阶段”），而该节前言把 Status 权威读数交给 plan；域内质量清单记录 plan 的 Execution Premises 8 行全部 `verified`。需求表未标注为 dated 快照或读数权威归 plan 的留空状态，形成与 plan 读数的陈旧不一致。
- evidence: L326: “这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量”；L335 EP-006 Status=`unverified`；L336 EP-007 Status=`unverified`；质量清单 L7: “Execution Premises 8 行全部 verified”，L88/CHK039: “需求表把 EP-006 / EP-007 记为 `unverified`，plan 已实测全 8 条 `verified`”。plan.md 本体为 cross-domain。
- propagation_surface: plan → implement 前提门与证据行 → SC 验收

### a1-F006 · MEDIUM · ambiguity

- id: `a1-F006`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:257` (FR-027) · `:296` (A-11) · `.specify/features/127-deterministic-checklist-gate.md:90-91` · `checklists/requirements-quality-2026-12-16.md:89` (CHK040)
- statement: FR-027 以“验证与提交纪律 MUST 遵守”措辞把 E3 stage-status 六字段与 `stage_base=3152eaa216f281b881e5df14ca68180fac3e142c` 钉在需求正文，但未限定仅适用于 requirements 阶段或标注为 dated 记录；而域内特性详情记录 plan 与 tasks 阶段分别使用 `stage_base=ab0cf3a9e` / `stage_base=a0f2403d5`。需求文本对后续阶段是否继承该 `stage_base` 存在两种读法。
- evidence: FR-027 L257 含“本阶段为文档型阶段，E3 stage-status 记 `status=not-run-docs-only` 与六字段（…，`stage_base=3152eaa216f281b881e5df14ca68180fac3e142c`）”；A-11 L296 同样固定 requirements 阶段读数；特性详情 L90 plan 行 `stage_base=ab0cf3a9e`、L91 tasks 行 `stage_base=a0f2403d5`；质量清单 CHK040 L89 要求确认“该条仅限 requirements 阶段”。
- propagation_surface: tasks/implement 的 E3 stage-status 证据行与阶段验证门

### a1-F007 · MEDIUM · ambiguity

- id: `a1-F007`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016) · `:198` (Edge Cases · soft cap) · `:349` (SC-003) · `checklists/requirements-quality-2026-12-16.md:38` (CHK013)
- statement: FR-016 写“带该声明的超限 checklist 允许且不产生 finding”，未限定为「不产生 soft-cap finding」；字面读法会与该 checklist 仍须接受的四项结构检查/三条 lint（FR-005…FR-013）冲突。同时「头部 meta 块（首个 `##` 标题之前）」的边界在 requirements 的 FR-016 与 Edge Cases 均未定义（仅在域内质量清单中引出、归属 C-14 为 cross-domain）。
- evidence: FR-016 L234: “带该声明的超限 checklist 允许且不产生 finding；>40 项而无该声明 MUST 由校验器报 `soft-cap-overflow-undeclared` warning finding”；Edge L198 同样写“判过且无 finding”；质量清单 CHK013 L38 提问“带声明是否只抑制 soft-cap warning 而其余检查照常产生 finding；「头部 meta 块（首个 `##` 标题之前）」的边界是否在需求层写明（目前只在 C-14）”。
- propagation_surface: plan 的 soft-cap 契约 → `validate-checklist.py` 的 finding 汇总逻辑与退出码 → 红/绿 fixture

### a1-F008 · MEDIUM · underspecification

- id: `a1-F008`
- severity: MEDIUM
- category: underspecification
- artifact: `checklists/requirements-quality-2026-12-16.md:45` (CHK017, unchecked `[Gap]`) · `requirements.md:233` (FR-015) · `:349` (SC-003) · `:138` (US4 AS1)
- statement: FR-015/SC-003 以“由模板生成的最小 checklist”为 reader 面首跑与删行/清值变异探针的验收对象，但需求未定义最小 checklist 的构成（必需节/条目数/是否含示例项）及语法变体（前导空白、全角冒号）的验收边界，验证 fixture 不可复算。该缺陷由未勾选的 `[Gap]` 条目 CHK017 提出。
- evidence: CHK017 L45: “「由模板生成的最小 checklist」是否定义——最小 checklist 的必需部分、条目数与是否包含示例项由谁决定……前导空白 / 全角冒号等语法容许变体是否清晰？”（未勾选 `- [ ]`）；FR-015 L233 与 SC-003 L349 仅要求该最小 checklist 首跑 exit 0 与变异报 `reader-declaration-missing`，未定义其组成。
- propagation_surface: SC-003 的 reader 首跑/变异 fixture → `tests/contract/test_checklist_gate.py` → implement

### a1-F009 · MEDIUM · underspecification

- id: `a1-F009`
- severity: MEDIUM
- category: underspecification
- artifact: `checklists/requirements-quality-2026-12-16.md:65` (CHK028, unchecked `[Gap]`) · `requirements.md:251` (FR-024) · `:352` (SC-006)
- statement: FR-024 要求 fresh `specify init` fixture 验证收到更新后的模板、方法指引与校验器脚本，并声明不改 init 语义、点出 `copy_tree_with_rewrite` 路径；但 fixture 构成未定义（所选 agent/平台/脚本壳、临时根与清理、逐字节验收对象的完整清单），SC-006 的 init fixture 验收因此不可唯一复算。该缺陷由未勾选的 `[Gap]` 条目 CHK028 提出。
- evidence: CHK028 L65: “fresh `specify init` fixture 的构成是否定义——所选 agent / 平台 / 脚本壳、临时根与清理、逐字节验收对象……是否写明”（未勾选 `- [ ]`）；FR-024 L251 只列三种验收对象与复制路径来源；SC-006 L352 只写“init fixture 产物断言”。
- propagation_surface: SC-006 的 fresh init fixture 测试 → implement 分发验证

### a1-F010 · MEDIUM · ambiguity

- id: `a1-F010`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210` (FR-001) · `:354` (SC-008) · `:10-14` (`**Input**`) · `checklists/requirements-quality-2026-12-16.md:17-18` (CHK001–CHK002)
- statement: FR-001/SC-008 要求 `**Input**` 五段引文与派发简报 §1.1/§1.2 逐字符一致，但未写明被比较字符窗口的边界（`**Input**` 行标签/前缀 `User description:`/引号/末尾标点/首尾空白是否计入），也未要求把 canonical 参照物（简报原文）持久化或留存指纹——质量清单记录该简报位于受制裁临时根，临时载体清理后 SC-008 的复算锚不可寻。
- evidence: FR-001 L210: “五段引文与简报 §1 逐字符相等，比对读数记入 `test-evidence/verbatim-check.txt`”；SC-008 L354 同义；`**Input**` 五段见 L10–L14（含 `**Input**: User description: "…"` 前缀）；质量清单 CHK001 L17 指出简报位于 `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md` 且无持久副本/指纹，CHK002 L18 指出比较载荷边界未写明。
- propagation_surface: SC-008 验收与复算证据 → review/analyze 复核

### a1-F011 · MEDIUM · feature-linkage

- id: `a1-F011`
- severity: MEDIUM
- category: feature-linkage
- artifact: `.specify/features.md:137` (row 127) · `.specify/features/127-deterministic-checklist-gate.md:8,81,86-91` · `checklists/requirements-quality-2026-12-16.md:4-5,13`
- statement: 域内已存在 checklist 阶段产物 `checklists/requirements-quality-2026-12-16.md`（Created 2026-12-16），即最新到达阶段为 checklist；但两个注册载体都停在 tasks 阶段：`features.md` 127 行末条记录为 tasks，特性详情 Status Tracking 末行为 `tasks`、Last Updated 与 Related Files 也未记该 dated checklist（及其证据）。质量清单自述“不发起状态迁移、不编辑 registry 两载体”，但阶段记录义务与状态迁移义务相互独立（owner 指针为 cross-domain：`.specify/shared/workflow/feature-integration.md` § Core Protocol）。
- evidence: `features.md:137` 行内最后一段为 “2026-12-16 (tasks: … 状态保持 Planned…)”，无 checklist 阶段记录；特性详情 L88–L91 仅 requirements/clarify/plan/tasks 四行，L8 Last Updated 止于 tasks，L81 Evidence 列表不含 checklist 证据文件；质量清单 L4 Created 2026-12-16，L5 声明 checklist 不编辑 registry，L13 声明不改 registry 两载体。
- propagation_surface: feature registry 两载体（index/detail）→ review 与 close-out 追溯

### a1-F012 · LOW · inconsistency

- id: `a1-F012`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:371-378` (Shared Strings 表)
- statement: Shared Strings 表的 `Consumed by` 列与实际 `[[STR-NNN]]` 引用不一致（列表不完整）：STR-001 仅列 FR-003/FR-018/FR-019/SC-001，实际还由 FR-010(:225)、SC-002(:348)、SC-004(:350) 引用；STR-002 仅列 FR-021/SC-005，实际还由 FR-025(:252)、SC-007(:353) 引用；STR-003 仅列 FR-020/SC-004，实际还由 SC-005(:351) 引用；STR-006 仅列 FR-016/SC-003，实际还由 FR-017(:235) 引用。
- evidence: 对 `requirements.md` 的 FR/SC 行做 `[[STR-NNN]]` 正则提取得到：STR-001 → FR-003, FR-010, FR-018, FR-019, SC-001, SC-002, SC-004；STR-002 → FR-021, FR-025, SC-005, SC-007；STR-003 → FR-020, SC-004, SC-005；STR-006 → FR-016, FR-017, SC-003；STR-004/005 → FR-015, SC-003（与表一致）。表行 L373–L378 的 `Consumed by` 单元格缺上述消费者。
- propagation_surface: none

### a1-F013 · LOW · inconsistency

- id: `a1-F013`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:229,235,252,353` · `:380` (Citation convention)
- statement: 引用约定 L380 要求 FR/契约/任务/测试引用共享字面量时写 `[[STR-NNN]]`、不再手抄字面量；但 FR-014(:229) 与 FR-017(:235) 直接写出 STR-001 的字面 `scripts/python/validate-checklist.py` 而未附 `[[STR-001]]`；FR-025(:252) 与 SC-007(:353) 直接写 `--feature <FEATURE>`/`--feature` 而未附 `[[STR-003]]`（FR-015/FR-016/FR-020/SC-004/SC-005 则同时手抄字面并附 token）。未打标的字面副本不会被按 `[[STR-NNN]]` 的引用校验看见。
- evidence: L380: “FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析”；脚本核查：含 `scripts/python/validate-checklist.py` 但无 `[[STR-001]]` 的 FR 行 = L229/L235；含 `--feature` 但无 `[[STR-003]]` 的 FR/SC 行 = L252/L353。
- propagation_surface: none

### a1-F014 · LOW · inconsistency

- id: `a1-F014`
- severity: LOW
- category: inconsistency
- artifact: `checklists/requirements.md:25-26` · `requirements.md:86-185,189-202` · `checklists/requirements-quality-2026-12-16.md:6`
- statement: requirements 阶段 checklist 的两项计数读数与 requirements.md 实际内容不符：(1) 声称“7 个用户故事共 18 条 Given/When/Then”，实际 7 个用户故事的编号 Given/When/Then 场景为 20 条（2/5/4/2/3/1/3）；(2) 声称“13 类边界情形”，实际 `### Edge Cases` 为 12 条 bullet（dated 质量清单的程序读数也记 12）。两项读数不可复算。
- evidence: `checklists/requirements.md` L25 含“18 条 Given/When/Then”、L26 含“13 类边界情形”；对 `requirements.md` 统计 `^\d+\. \*\*Given\*\*` = 20（US1=2, US2=5, US3=4, US4=2, US5=3, US6=1, US7=3，全部含 Given/When/Then），`### Edge Cases` 下 `^- \*\*` = 12；质量清单 L6 记 “**12 条 Edge Cases**”。
- propagation_surface: none

### a1-F015 · MEDIUM · duplication

- id: `a1-F015`
- severity: MEDIUM
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226-229` (FR-011…FR-014) · `checklists/requirements-quality-2026-12-16.md:33` (CHK011)
- statement: 闭合词汇在 FR-011（量词/条件引导词）、FR-012（情态动词与档位）、FR-013（credential/channel 触发词）正文内联枚举，同时 FR-014 规定这些集合的唯一机器可读定义点为引擎常量且“不设第二份副本”，但 FR-014 的禁止复制清单只点名 checklist 模板/技能正文/命令模板，未说明 requirements.md 的内联枚举是否属于允许的叙述副本以及必须与引擎常量逐值相等；两份值之间缺少可判定的一致性义务（重复定义的漂移面）。
- evidence: FR-011 L226 内联枚举 `quantifier` 21 个短语与 `condition` 引导词；FR-012 L227 内联 `MODAL_VERBS` 七形三档；FR-013 L228 内联 `CREDENTIAL_TERMS`/`CHANNEL_TERMS`；FR-014 L229 规定唯一机器可读定义点为引擎模块常量且“不设第二份副本”；质量清单 CHK011 L33 标 [Conflict, Consistency] 提问“需求文本自身是否算允许的叙述副本”。
- propagation_surface: plan 契约/测试中的词表钉值与引擎常量比对

## Checklist accountability (H pass)

- 未勾选 `[Gap]` 条目（`requirements.md` 检查清单目录下）：2 — `checklists/requirements-quality-2026-12-16.md:45` CHK017、`:65` CHK028（`checklists/requirements.md` 全勾选、无 `[Gap]` 标签）。
- CHK017 disposition: raised-as-finding `a1-F008`
- CHK028 disposition: raised-as-finding `a1-F009`
- 计数：unchecked-[Gap] raised = 2 / unraised = 0 / undispositioned = 0；残留（unraised + undispositioned）= 0。
- 其余 38 条未勾选（非 `[Gap]`）条目保留为 dated checklist 的开放问题，不在本包逐条 disposition。

## Scope & method notes

- 检测维度覆盖：A 重复（a1-F015）、B 歧义（a1-F006/F007/F010）、C 欠指定（a1-F008/F009）、D 宪法对齐（未评估：`.specify/constitution.md` 在 read domain 外，cross-domain）、E 覆盖缺口（a1-F003/F004）、F 内部不一致（a1-F001/F002/F005/F012/F013/F014）、G 特性链接（a1-F011）。
- 未执行 `account-clause-coverage.py` 与任何写盘/测试/派发动作；本文件为唯一写入。
- 计数：C=0 / H=3 / M=9 / L=3（共 15 条）。
