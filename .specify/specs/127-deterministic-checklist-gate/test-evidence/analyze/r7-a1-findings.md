# analyze-r7-a1 findings — line 127-deterministic-checklist-gate

- package: `analyze-r7-a1`（round 7 全量重读）
- line: `127-deterministic-checklist-gate` / run: `r20261216T075306Z-127a`
- read domain: requirements.md、checklists/requirements.md、checklists/requirements-quality-2026-12-16.md、features.md（127 行）、features/127-deterministic-checklist-gate.md
- finding counts: CRITICAL 0 / HIGH 0 / MEDIUM 14 / LOW 4 (total 18)
- anomalies: 未发现异常

## Findings

### r7-a1-F001
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:25-26`
- statement: requirements 阶段自检清单的两项计数声明与当前 requirements.md 实测不一致：声称 7 个用户故事共 18 条 Given/When/Then，实际为 20 条；声称 13 类边界情形，而 requirements.md 的 Edge Cases 只有 12 个条目（"仓库根不可解析降级"是 `file:line 边界` 条目 line 195 内的子句，不是独立条目）。
- evidence: requirements.md 用户故事接受场景按节计数 = US1 2（lines 88-89）+ US2 5（103-107）+ US3 4（121-124）+ US4 2（138-139）+ US5 3（153-155）+ US6 1（169）+ US7 3（183-185）= 20，且 20/20 均含 `**Given**`/`**When**`/`**Then**`；Edge Cases lines 191-202 实测 12 个 `- **…**：` 条目；quality checklist line 6/95 亦记 `12 条 Edge Cases`。
- propagation_surface: `none`

### r7-a1-F002
- severity: MEDIUM
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/checklists/requirements.md:32`；`.specify/specs/127-deterministic-checklist-gate/requirements.md:218,256-257,308,322`
- statement: 自检清单断言"每条 FR 被至少一个 Acceptance Scenario 或 SC 承载"，但 FR-026 与 FR-027 在 7 条 User Story 的 20 个 Acceptance Scenario 的 `承载：` 列表及 SC-001…SC-009 的 `承载：` 列表中均不出现（FR-026 只出现在 line 322 的"不占 RS 行"说明段，FR-027 只出现在 RS-001 的 FR 列 line 308），两处声称互相矛盾且 FR-026/FR-027 缺验收承载锚。
- evidence: 对 requirements.md 做引用扫描：全部 SC 的 `承载：` 并集不覆盖 {FR-026, FR-027}；全部 AS 的 `承载：` 并集缺 {FR-003, FR-026, FR-027}，与 SC 并集合并后仍缺 {FR-026, FR-027}；FR-003 由 SC-001（line 347）承载，FR-026/FR-027 无任何 SC 承载。
- propagation_surface: `requirements → verification 追溯映射（SC/AS 承载）`

### r7-a1-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226,229,348`
- statement: FR-014 声称校验器检查项与三条 lint 的闭合词汇的唯一机器可读定义点为引擎模块级常量，但其括号枚举只列 `FORBIDDEN_LEADING` / `TRACE_MARKERS` / `MODAL_VERBS`+档位 / `CREDENTIAL_TERMS` / `CHANNEL_TERMS` 及两个数值阈值，遗漏 FR-011 明文声明为"闭合"的 quantifier 短语集与 condition 引导词集；requirements.md 未给出这两个集合的引擎常量名（如 QUANTIFIERS / CONDITION_LEADERS），而 SC-002 又要求闭合词汇/阈值"只按路径+常量名引用引擎模块级常量"。
- evidence: FR-014 line 229 的闭合词汇清单无 quantifier/condition 常量；FR-011 line 226 定义 `quantifier`（闭含量词短语集）与 `condition`（闭含条件引导词）；`grep -nE "QUANTIFIER|CONDITION_LEADER|QUESTION_AUXILIAR|PREDICATE_LEADER" requirements.md` 0 命中；quality checklist line 33（CHK011）亦指出 C-15 常量清单比 FR-014 多出四个常量名。
- propagation_surface: `plan contracts → engine implementation / checklist-methodology owner page`

### r7-a1-F004
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:226,348`
- statement: FR-011 的 `subject` 维提取规则依赖未定义术语"首助动词"和"首个动词"——未给出助动词闭集、词识别判据或一个词项何时算动词的规则；同时 `condition` 引导词集含重叠项（`when`/`only when`、`if`/`only if`）而未规定匹配优先级/最长匹配。确定性 `scope-predicate-drift` lint 的提取结果在 SC-002 验收下不可复算。
- evidence: FR-011 line 226："问句项取首助动词之后至首个动词前的主体短语"；requirements.md 全文无 `QUESTION_AUXILIARIES`/`PREDICATE_LEADERS` 等常量的定义或指向；quality checklist line 33-34（CHK011/CHK012）标记该面开放。
- propagation_surface: `plan contracts → engine implementation / tests`

### r7-a1-F005
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:218,347`
- statement: FR-006 的追溯元素语法未闭合：需求锚形式"验收场景/US `US-n`"与"Edge Case"没有给出精确模式、大小写与空白边界；且只写明显式缺口类标记的闭合集（`[Gap]`/`[Ambiguity]`/`[Conflict]`/`[Assumption]`）由 `TRACE_MARKERS` 单一拥有，未说明需求锚模式是否也在 `TRACE_MARKERS` 内。`traceability` 检查的 `traceable` 计数与 80% 底线（SC-001）因此不可机械复算。
- evidence: FR-006 line 218 原文；quality checklist line 30（CHK008）逐字指出该缺口；"≥80%（恰好 80% 判过、79% 判红）"的口径见 FR-006 line 218 与 Edge Cases line 193。
- propagation_surface: `plan contracts → engine implementation / tests`

### r7-a1-F006
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:234,198,349`
- statement: FR-016 的 soft-cap 判定边界未定义两处：(1)"头部 meta 块"在 requirements.md 中没有边界定义（仅在 quality checklist 所指 C-14 中，域内不可见）；(2)"非空溢出声明行：行首字面 `**Overflow**:` 后跟理由与覆盖映射"与"该有效声明"未说明校验器只检查标记后文本非空，还是必须同时具备理由与覆盖映射两个可验证成分。`soft-cap` 检查的 pass/`soft-cap-overflow-undeclared` warning 判定不可复算。
- evidence: FR-016 line 234、Edge Cases line 198 均只写"头部 meta 块"/"非空 [[STR-006]] 溢出声明"；quality checklist line 38-39（CHK013/CHK014）指出边界只在 C-14、`有效声明` 无判定口径。
- propagation_surface: `plan contracts → engine implementation / tests`

### r7-a1-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:233,349`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:45`
- statement: FR-015 与 SC-003 把"由模板生成的最小 checklist"作为 reader 面首跑及删行/清值变异探针的验收载体，但未定义最小 checklist 的必需部分、条目数量、是否包含示例项及由谁决定；同时"其它 spec 专有 token"没有闭合判据。该 [Gap] 项 CHK017 仍为未勾选状态且无 disposition，需求文本中也没有可据以生成唯一 fixture 的定义。
- evidence: FR-015 line 233："由模板生成的最小 checklist MUST 经 `python3 scripts/python/doc-consistency-check.py --faces reader --path <checklist>` 首跑 exit 0"；SC-003 line 349 同句；quality checklist line 45 `- [ ] CHK017 ... [Gap, Measurability, Req §FR-015, Req §SC-003, C-25]` 全文无 disposition 标记。
- propagation_surface: `tests / SC-003 verification evidence`

### r7-a1-F008
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:216,239-240,350`
- statement: FR-018/FR-019 的证据文件契约不完整：`<checklist-stem>`/`<stem>` 未定义（完整日期文件名 stem 还是去日期 slug）；未写明写入责任方（create-checklist 执行体还是调用方）；FR-018 要求写入"该次 `--json` 输出"但 FR-004 的 `--json` 顶层 `status` 闭合域只有 `ok`/`error`/`degraded`，未定义退出码 2（输入/解析错误）时是否产生 JSON 载荷及载荷形态，也未说明退出码 1/2 时是否仍落证据文件。
- evidence: FR-018 line 239 与 FR-019 line 240 分别使用 `<checklist-stem>` 与 `<stem>`；FR-004 line 216 定义 status 域与退出码 2；quality checklist line 51（CHK020）逐项列出相同未决点。
- propagation_surface: `create-checklist workflow / driver checklist U4 evidence / tests`

### r7-a1-F009
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:239`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:52`
- statement: FR-018 规定退出码 1 时"先修复 checklist 并重跑至退出 0 再进入报告"，但没有定义当 error finding 源自需求侧真实缺陷、无法在 checklist 内修复时的显式停下/豁免路径，也没有规定报告能否登记未解 finding。该门在 SHALL 语义上可能成为不可满足的循环。
- evidence: FR-018 line 239 原文无 stop/豁免条款；quality checklist line 52（CHK021，标签 Coverage/Edge Case）指出该边界仍开放。
- propagation_surface: `create-checklist workflow`

### r7-a1-F010
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252`；`.specify/features/127-deterministic-checklist-gate.md:39,66`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:70`
- statement: FR-025 与 feature detail line 39 仍写引擎测试为 "`tests/unit/test_validate_checklist.py` 或 `tests/contract/test_checklist_validator.py`，最终文件名由 plan 定"（读作两选一、单个引擎测试模块），而 feature detail line 66 报告 plan 已落盘"三个新测试模块"，quality checklist line 70（CHK030）记载 PA1 定名两者并存（共 3 个新模块：unit 测试 + contract validator 测试 + `tests/contract/test_checklist_gate.py`）。需求保留的"或"表述与已定稿三模块集合不一致，守卫文件集合不可判定。
- evidence: requirements.md line 252；feature detail line 39 "或 ... plan 定名" vs line 66 "三个新测试模块"；quality checklist line 70 "而 PA1 定名两者并存（共 3 个新模块）"。
- propagation_surface: `requirements → tasks / tests 守卫集合`

### r7-a1-F011
- severity: MEDIUM
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:252`；`.specify/features/127-deterministic-checklist-gate.md:46`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:71,95`
- statement: FR-025 的受影响既有钉值清单使用开放措辞"至少含"并列出 6 个文件（4 个点名文件 + `tests/integration/test_store_layout_migration_*` 两类），未包含 `test_expression_compatibility.py`；而 feature detail line 46 与 quality checklist line 71/95 记载 Fact Impact Sweep 受影响为 7 个 test files / 7 fact entries。需求文本没有把 7 个同趟更新文件钉成封闭可复算清单，也没有指向 Fact Impact Sweep 作为权威名册。
- evidence: FR-025 line 252 点名文件枚举；quality checklist line 71（CHK031）明文："未提 `test_expression_compatibility.py`，而 C-38 与 Fact Impact Sweep 计 7 个受影响 test files"；feature detail line 46 "affected: 7 test files / 7 fact entries"。
- propagation_surface: `plan/tasks → tests 钉值同趟更新名册`

### r7-a1-F012
- severity: MEDIUM
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:54,233,349`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:46`
- statement: requirements.md 现状锚点 line 54 同时记录了 checklist 阶段两个 blocking 算子：`G-checklist-reader`（`--faces reader`）与 `G-checklist-duplicate`（`--faces duplicate`）；但 FR-015/SC-003 只要求 `G-checklist-reader` 首跑 exit 0 与读者声明变异，既不要求新 checklist 满足 `G-checklist-duplicate`，也没有把该门列为显式排除项。新生成 checklist 触发另一 blocking 门时无需求依据可判定。
- evidence: requirements.md line 54 原文列两个 gate；FR-015 line 233 与 SC-003 line 349 只出现 `G-checklist-reader`；quality checklist line 46（CHK018）指出 `expression-gates.md` checklist 阶段同时登记 blocking 的 `G-checklist-duplicate`。
- propagation_surface: `create-checklist workflow / checklist 阶段门禁 / tests`

### r7-a1-F013
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:210,354,60`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:17-18`
- statement: FR-001/SC-008 的委托原文逐字验收以派发简报 §1.1/§1.2 为 canonical 参照物，该简报位于受制裁临时根（quality checklist CHK001 记为 `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md`），临时载体清理后复核者无法取得原文；FR-001 只要求 "比对读数记入 `test-evidence/verbatim-check.txt`"，未声明持久副本或指纹（哈希/字符数摘要）。同时比较载荷窗口未定义（`**Input**` 标签前缀、引号、backlog 行标注与首尾空白是否在比较范围内），且 FR-001 写"与简报 §1 逐字符相等"而 SC-008 写"§1.1/§1.2 逐字符一致"，锚粒度不一致。SC-008 因而不可独立复算。
- evidence: requirements.md line 210（FR-001）、line 354（SC-008）、line 60（原文以简报 §1.2 为 canonical）；quality checklist line 17（CHK001）给出简报临时路径、line 18（CHK002）列出载荷边界问题；5 段 `**Input**` 引文位于 requirements.md lines 10-14。
- propagation_surface: `SC-008 verification evidence / requirements → 复核脚本`

### r7-a1-F014
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:251`；`.specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:65`
- statement: FR-024 要求以 "fresh `specify init` fixture 项目" 验证分发面，但未定义该 fixture 的构成：所选 agent / 平台 / 脚本壳、临时根与清理方式、初始目录状态，以及逐字节验收对象清单（模板两行、方法指引、新校验器脚本之外是否还包括镜像等）；SC-006 仅以 "init fixture 产物清单" 为证据指针，复现同一验收的输入未闭合。
- evidence: FR-024 line 251 原文；SC-006 line 352 "fresh `specify init` fixture 项目收到更新后的 checklist 模板、方法指引与校验器脚本"；quality checklist line 65（CHK028，`[Gap]` 未勾选、无 disposition）逐项列出未定义的 fixture 要素。
- propagation_surface: `tests / SC-006 verification`

### r7-a1-F015
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:217,192`
- statement: FR-005 的 checklist 项识别语法只写 `- [ ] CHK###` / `- [x] CHK###`，未说明：(1) 围栏代码块内的行是否不参与 item 识别；(2) 大写 `- [X]` 是否接受（requirements 未提，仅 quality checklist 指出 C-16 接受）；(3) 畸形行（`CHK1` / `CHK0001` / `CHK001a` / 缺空格或 ID）如何计入 `scanned.items`、由哪个检查 label 报告。`chk-contiguous` 判绿/判红与 `scanned.items` 读数因此不可复算。
- evidence: FR-005 line 217；Edge Cases line 192 只列形态并要求"逐项报告，不归一化掩盖"；FR-004 line 216 声明 `scanned.items`；quality checklist line 29（CHK007）列出围栏、`- [X]`、`scanned.items` 计入三类未决点。
- propagation_surface: `plan contracts → engine implementation / tests`

### r7-a1-F016
- severity: LOW
- category: inconsistency
- artifact: `.specify/features/127-deterministic-checklist-gate.md:17,24,39`；`.specify/specs/127-deterministic-checklist-gate/requirements.md:215,287`
- statement: feature detail 的 Overview（line 17）与 Latest Review 需求段（line 24）仍把校验器路径写成 "candidate `scripts/python/validate-checklist.py`" / "（候选路径）"，Late Review 守卫落点（line 39）也写 "或 ... plan 定名"；而 requirements FR-003 line 215 与 A-02 line 287 已明确 clarify 将该路径固定为 [[STR-001]]（"clarify 已裁定，不再作候选"）。同一详情文件内仍残留"候选"表述，构成与既定裁定不一致的元数据漂移。
- evidence: feature detail lines 17、24、39；requirements.md lines 215（FR-003）、287（A-02）；feature detail line 35 已记 clarify 裁定单一引擎 `scripts/python/validate-checklist.py`。
- propagation_surface: `none`

### r7-a1-F017
- severity: LOW
- category: inconsistency
- artifact: `.specify/features/127-deterministic-checklist-gate.md:81,67-68,90-91`
- statement: Related Files 的 Evidence 枚举（line 81）只列 requirements/clarify 阶段证据文件（measurements / flow-class-lookup / requirements-validator / pre-analyze / verbatim-check / requirements.jsonl / clarify-facts / clarify-gates / clarify.jsonl），遗漏同一文件 Implementation Notes 与 Status Tracking 已引用并已落盘的 plan/tasks 阶段证据（plan.jsonl、plan-gates.txt、plan-audit.md、tasks-gates.txt、tasks-premises-2026-12-16.txt、tasks.jsonl、coverage-accounting.txt），证据索引清单与当前阶段状态不一致。
- evidence: feature detail line 81 原文；line 67 引用 `test-evidence/plan.jsonl` 与 plan 门读数；line 68 引用 `test-evidence/{tasks-gates.txt, tasks-premises-2026-12-16.txt, tasks.jsonl}` 与 `coverage-accounting.txt`；status table lines 90-91 同引 plan.jsonl / tasks.jsonl。
- propagation_surface: `none`

### r7-a1-F018
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/requirements.md:380,229,235,239-241,233-234,350,353,373`
- statement: Shared Strings 的 Citation convention（line 380）规定 "FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量"，但 requirements.md 内仍多处手抄字面量：FR-014 line 229 与 FR-017 line 235 直接写 `scripts/python/validate-checklist.py` 而未附 [[STR-001]]；FR-015/FR-016/FR-020/SC-004/SC-007 在 [[STR-NNN]] 旁又手抄 `**Readers**:`、`**Reading scenario**:`、`**Overflow**:`、`--feature`；FR-018/FR-019 的命令串及 A-02/Clarifications 也手抄路径字面量。此外 STR-001 表行（line 373）的 `Consumed by` 只列 FR-003/FR-018/FR-019/SC-001，遗漏实际字面引用它的 FR-014/FR-017。
- evidence: requirements.md line 380 原文；grep `scripts/python/validate-checklist.py` 在 lines 229、235、239、240、287、373、395 命中（其中 229/235 无 [[STR-001]]）；grep `--feature` / `**Readers**:` / `**Overflow**:` 在 FR/SC 行与 STR 表之外亦多处出现。
- propagation_surface: `none`
