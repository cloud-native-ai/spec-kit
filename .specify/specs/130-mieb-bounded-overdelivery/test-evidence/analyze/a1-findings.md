# analyze-a1 — Findings（Feature 130 MIEB Bounded Over-Delivery）

- line: `130-mieb-bounded-overdelivery` / run: `r20261218T024002Z-130a` / package: `analyze-a1`
- read domain (only basis for judgment): `REQ` = `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`; `CQ` = `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements-quality-2026-12-18.md`; `CR` = `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements.md`; `FIDX` = `.specify/features.md`; `FDET` = `.specify/features/130-mieb-bounded-overdelivery.md`
- anomalies: 未发现异常
- findings total: 22 — CRITICAL 0 / HIGH 6 / MEDIUM 14 / LOW 2

## H — Checklist accountability（unchecked `[Gap]` items）

- unchecked `[Gap]` items total: 5 — CHK013 (CQ:38), CHK017 (CQ:45), CHK018 (CQ:49), CHK020 (CQ:51), CHK038 (CQ:84)
- raised-as-finding: 5 / unraised: 0 / undispositioned: 0 → `unchecked + unraised + undispositioned = 0` (residual blocking count 0)

CHK013 disposition: raised-as-finding a1-F001
CHK017 disposition: raised-as-finding a1-F005
CHK018 disposition: raised-as-finding a1-F007
CHK020 disposition: raised-as-finding a1-F008
CHK038 disposition: raised-as-finding a1-F011

## High-impact checklist review（checklist 阶段回传的 10 条，逐条）

| CHK | 行 | 复核结果 |
|-----|----|----------|
| CHK013 | CQ:38 | 升格为 a1-F001（HIGH，字面量禁令 vs 降级理由 token 冲突） |
| CHK018 | CQ:49 | 升格为 a1-F007（MEDIUM，八类拒绝理由无优先序） |
| CHK019 | CQ:50 | 升格为 a1-F002（HIGH，duplicate-element 触发域冲突） |
| CHK020 | CQ:51 | 升格为 a1-F008（MEDIUM，bound_index / accepted 行 reason 值域缺定义） |
| CHK022 | CQ:56 | 升格为 a1-F009（MEDIUM，退出码封闭映射未含"输入错误状态"） |
| CHK026 | CQ:63 | 升格为 a1-F006（HIGH，出格读数拒绝路径不可观测） |
| CHK031 | CQ:71 | 升格为 a1-F010（MEDIUM，raise rule 指代与重钉集合边界未闭合） |
| CHK036 | CQ:82 | 升格为 a1-F003（HIGH，FR-029 目标集与必需编辑冲突） |
| CHK037 | CQ:83 | 升格为 a1-F004（HIGH，SC-011 `Draft` 与注册表 `Planned` 冲突） |
| CHK038 | CQ:84 | 升格为 a1-F011（MEDIUM，FR-005/008/009 无 RS 行也无例外理由） |

- CHK017 的第二问（`evaluation_state` 正值 token / 值域）另见 a1-F012。其余 35 条非 `[Gap]` 未勾选项按 H 规则属 advisory，不进入 blocking 计数。

## Mechanical confirmations（零发现面取证）

- 计数：FR 29 连续且唯一（FR-001…FR-029）、SC 11（SC-001…SC-011，final 7 / supporting 4，与 CQ:6 一致）、STR 7、A 16、RS 12、EP 10（verified 9 / unverified 1〔EP-002〕）、Q 17（9+8）、US 8、Edge Cases 16；无越界 FR/SC 引用；无 `TODO`/`TKTK`/`???`/未展开占位；无乱码（U+FFFD / 常见 mojibake 序列 0 命中）。
- 委托：`**Input**` 载荷长度 63 字符，与 CR:41 记载一致；`**Input (Confirmed slice selection, verbatim)**` 在 REQ:12-14 在位。
- 注册：FIDX:7 `**Total Features**: 124` 与 124 条数据行一致；FIDX:140 `| 130 |` 唯一，Status `Planned`，Feature Details / Spec Path 指向 FDET 与 REQ；FDET:6 Status `Planned`；`## Related Feature` 12 个候选行的 Status 与 clarify 复扫行（REQ:40、:453）一致。
- 高影响面机械读数：RS FR 列并集 20 个 + 例外行（REQ:335）6 个，29 FR 中缺 FR-005/FR-008/FR-009；验收场景 26 条；§显式排除项 10 条项目符号。

## Findings

### a1-F001
- id: a1-F001
- severity: HIGH
- category: inconsistency
- artifact: REQ:263 (§FR-011), REQ:266 (§FR-014), REQ:268 (§FR-016), REQ:363 (§SC-002)
- statement: 引擎"不含成员 token 集字面量副本"的禁令与 fail-closed 降级要求冲突：当 facts 条目本身缺失/不可读/不完整时，引擎仍须输出 [[STR-005]] 并附带"声明封闭 not-evaluated 理由集中的一个理由"（该理由集按 FR-011 归 facts 条目所有），但 FR-011 只豁免 [[STR-007]] 与 FR-009 固定句，未给 `*-unreadable` / `*-incomplete` / `facts-invalid` 等理由 token 提供回退词表或扫描范围（注释/help/docstring）豁免；该降级路径无一致可实现的读法。
- evidence: REQ:263 "引擎 MUST 不含这些成员 token 集的字面量副本…命名引擎实现的唯一 degree 算法的度量标识 [[STR-007]] 与 FR-009 固定句是协议常量"；REQ:266 "报告 [[STR-005]]（`not_evaluated`）伴随声明封闭 not-evaluated 理由集中的一个理由…以输入错误状态退出"；REQ:268 "不可解析或结构缺失的输入按 FR-014 以对应的 `*-unreadable` / `*-incomplete` 理由降级"；REQ:363 "源码不含判决/状态/类/disposition/理由 token 集或上限值的字面量副本"。
- propagation_surface: FR-011 / FR-014 engine degradation contract → plan contracts (engine-and-report) → tasks → engine source + guards

### a1-F002
- id: a1-F002
- severity: HIGH
- category: inconsistency
- artifact: REQ:270 (§FR-018), REQ:225 (Edge Cases), REQ:367 (§SC-006)
- statement: `duplicate-element` 触发域存在两读法冲突：FR-018/SC-006 规定 element 被"先前的接受"占用才拒；Edge Cases 规定同一运行两个候选命名同一指令元素即重复被拒（未限定先前候选已被接受）。先前被拒候选是否占用 element 无裁定。
- evidence: REQ:270 "`duplicate-element`（该 element 已被先前的接受占用）"；REQ:225 "同一运行两个候选命名同一指令元素：重复被拒绝（`duplicate-element`），绝不静默合并；每个已应用增量对元素唯一"；REQ:367 "重复已接受元素…均以声明理由被拒"；共享对象 = 同一运行内候选 `element` 的唯一性/占用。
- propagation_surface: SC-006 / FR-018 disposition rule → plan contracts → fixtures `expected.json` dispositions → tests

### a1-F003
- id: a1-F003
- severity: HIGH
- category: inconsistency
- artifact: REQ:290 (§FR-029), REQ:245 (§FR-002), REQ:274 (§FR-019), REQ:372 (§SC-011), REQ:368 (§SC-007)
- statement: FR-029 的封闭"声明目标集"与其它条款强制要求的编辑冲突：目标集未含生命周期载体 `.specify/features.md` 130 行与 `.specify/features/130-mieb-bounded-overdelivery.md`（FR-002/SC-011/状态迁移所需），也未含 FR-019 强制重生成的实况 `.specify/instructions.md` 与各工具兼容文件；且 "其 `tests/` 下的测试与夹具" 是否覆盖既有 instructions 守卫测试（被要求更新钉值）不明确。"feature diff 的变更文件集 MUST 不含声明目标集之外的路径" 会把合法且必须的编辑判为范围违规。
- evidence: REQ:290 目标集枚举（owner 文档、facts 条目、`scripts/python/` 引擎、其 tests 与夹具、`templates/instructions-template.md`、`scripts/bash/generate-instructions.sh`、sync-mirrors 生成的 `.specify/` 镜像、本 spec 目录的文档与证据）；REQ:245 两载体建立；REQ:274 "重生成到实况 `.specify/instructions.md` 与各工具兼容文件" 并更新既有守卫钉值（点名 `tests/contract/test_instructions_section_propagation.py`、`test_instructions_size_budget.py`）；REQ:372 Spec Path 与两载体；CQ:7/94 记 Fact Impact Sweep affected 3 个 pinned-test 文件入 Expected Artifact Set。
- propagation_surface: FR-029 / SC-010 scope-containment gate → tasks → implement change-set

### a1-F004
- id: a1-F004
- severity: HIGH
- category: feature-linkage
- artifact: REQ:372 (§SC-011), REQ:245 (§FR-002), FIDX:140 (130 行), FDET:6, FDET:95-96
- statement: SC-011 把验收判据钉死为 Status `Draft`，而域内两注册载体现读 `Planned`：plan 已合法执行 `Draft → Planned`，tasks 阶段保持 `Planned`；SC-011 字面判据当前已假，且 FR-002 自己声明状态值域与迁移归 acceptance-hardening § Feature Status。判据需按阶段/状态机措辞而非固定 `Draft`。
- evidence: REQ:372 "Status 为 `Draft`…`**Total Features**` 与数据行计数一致（本阶段 124 = 123 + 1）"；REQ:245 "两载体在本阶段建立且 Status 为 `Draft`（值域与迁移归…）"；FIDX:7 `**Total Features**: 124`；FIDX:140 `| 130 | … | Planned | …`；FDET:6 `**Status**: Planned`；FDET:95 `Draft → Planned`；FDET:96 "状态保持 Planned"；CQ:5 亦记 "status: Planned"。
- propagation_surface: SC-011 acceptance criterion → analyze / implement acceptance gate; features.md + feature detail carriers

### a1-F005
- id: a1-F005
- severity: HIGH
- category: inconsistency
- artifact: REQ:266 (§FR-014), REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:265 (§FR-013)
- statement: 降级读数形态自相矛盾：FR-014 说降级读数"不携带判决与 degree"，FR-017 的封闭 schema 却把 `verdict`、`degree` 列为固定字段并规定任何"缺失、多余或次序不符"即 incomplete-reading 缺陷（报告面 MUST 拒绝渲染）。降级读数若省略两键就触发 schema 缺失拒绝，若携带又违反"不携带"；null/省略形态未定义。
- evidence: REQ:266 "降级读数不携带判决与 degree"；REQ:269 "MUST 携带同一封闭字段集…`evaluation_state`、`verdict`、`degree`…" 与 "读数字段集离开封闭 schema（缺失、多余或次序不符）…必须拒绝渲染"；REQ:265 "有判决无 degree 或有 degree 无判决是 incomplete-reading 缺陷（按 FR-017 拒绝）"；REQ:369 两面同一封闭字段集。
- propagation_surface: FR-017 / SC-008 schema validation + SC-003 degraded reading → plan contracts → tests

### a1-F006
- id: a1-F006
- severity: HIGH
- category: underspecification
- artifact: REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:456 (Clarification)
- statement: "出格读数拒绝渲染"路径在需求层不可达/不可观测：报告面即引擎自身只读输出路径，渲染前校验引擎自产读数；需求未定义任何可注入读数、外部待校验读数或测试接缝，SC-008 却以"缺陷读数调用读数"为验收判据——符合该需求的引擎不会产出出格读数，该验收腿无法构造。
- evidence: REQ:269 "报告面即引擎自身的只读输出路径…渲染前按该封闭 schema 校验读数…拒绝渲染…在 stderr 点名违规字段…以输入错误状态退出"；REQ:369 "（判据：…缺陷读数调用读数；证据指针：守卫输出与 `test-evidence/`）"；REQ:456 clarify 固定 "单脚本即评估引擎兼只读报告面"。
- propagation_surface: SC-008 acceptance criterion → report-face guards / plan contracts → tests

### a1-F007
- id: a1-F007
- severity: MEDIUM
- category: underspecification
- artifact: REQ:270 (§FR-018), REQ:267 (§FR-015), REQ:266 (§FR-014), REQ:252 (§FR-006)
- statement: 八类拒绝理由之间无优先序：FR-018 要求每候选恰一个 disposition 且拒绝携带封闭集中的一个理由，但未规定多规则同时命中时取哪个（如 `class: decision` 且 element 不在用户范围且无证据）；FR-014 只定降级输入顺序 facts → user → agent → candidate；FR-015 要求同输入逐字节一致输出，拒绝理由因此不唯一。
- evidence: REQ:270 八类理由枚举无 precedence；REQ:267 "同一输入跨运行产生逐字节一致的输出"；REQ:252 "声明为 decision 的候选 MUST 以声明 not-eligible 理由被拒"；REQ:250 "命名其他元素者…被拒 `not-in-user-scope`"；REQ:257 无证据拒 `no-grounding-evidence`；REQ:367 "以声明理由被拒"。
- propagation_surface: SC-006 / SC-005 fixtures `expected.json` → plan contracts → tests

### a1-F008
- id: a1-F008
- severity: MEDIUM
- category: underspecification
- artifact: REQ:269 (§FR-017), REQ:270 (§FR-018), REQ:251 (§FR-005), REQ:258 (§FR-009)
- statement: 封闭报告面字段 `bound_index` 与 accepted 行 `reason` 的值域未定义：FR-017 在 candidates 行与 applied_deltas 行列 `bound_index`，但无范围、顺序或 rejected 行取值；FR-017 列 `reason`，FR-018 只规定拒绝必须携带理由，accepted 行 `reason` 是 null、省略还是某值未定（FR-009 只定义顶层 reading reason `no-grounding` / `grounding-available`）。
- evidence: REQ:269 字段清单 "…`reason`、`bound_index`…" 与 applied_deltas 七字段含 `bound_index`；REQ:270 "拒绝 MUST 携带声明封闭理由集中的一个理由"（未提 accepted）；REQ:258 顶层 "读数理由在 degree 为 0 时恰为 `no-grounding`，否则为 `grounding-available`"；REQ:251 仅说上限为整型；全文无 bound_index 值域定义。
- propagation_surface: SC-008 / closed report schema → owner + facts schema → plan contracts → tests

### a1-F009
- id: a1-F009
- severity: MEDIUM
- category: inconsistency
- artifact: REQ:266 (§FR-014), REQ:267 (§FR-015), REQ:268 (§FR-016), REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:131 (US3-2), REQ:228 (Edge Cases)
- statement: 退出码封闭映射与"输入错误状态"措辞不一致：FR-014/15/17、US3 与 Edge Cases 反复使用"输入错误状态"（并在 Edge 写"退出 2"），但 FR-016 封闭映射只写 `2 = 降级评估或用法错误`、`1 刻意不用`；出格读数拒绝既非"降级评估"也非"用法错误"，FR-016 未命名该状态；仅 SC-008 把它映射为 2，术语与封闭表未闭合。
- evidence: REQ:268 "退出码 0 = 完成评估，2 = 降级评估或用法错误，1 刻意不用"；REQ:266 "以输入错误状态退出"；REQ:267 "对降级评估退出输入错误状态"；REQ:269 "以输入错误状态退出"；REQ:369 "以退出码 2 退出"；REQ:131 "以输入错误状态退出"；REQ:228 "以输入错误状态退出"。
- propagation_surface: SC-003 / SC-008 CLI exit-map → plan contracts → tests

### a1-F010
- id: a1-F010
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:274 (§FR-019), REQ:401 (A-12), REQ:368 (§SC-007), CQ:7, CQ:71 (CHK031)
- statement: instructions 预算钉值义务的指代与重钉集合未闭合：FR-019 同时使用"脚本内最近记录的 raise rule"（移动指代）与具名 Feature 113 公式；"同趟更新既有 instructions 守卫钉值"只点名两个测试文件，未界定是否包含其它受影响钉值（如 section-count 测试）与发现/更新义务；CQ:7/94 记 design 的 Fact Impact Sweep affected 3 个 pinned-test 文件。
- evidence: REQ:274 原文 "按脚本内最近记录的 raise rule——Feature 113 raise record 的 smallest-N*1024 headroom rule…" 与点名 `tests/contract/test_instructions_section_propagation.py`、`tests/contract/test_instructions_size_budget.py`；REQ:401 A-12 同样 "最近记录的 raise rule"；CQ:7 "Fact Impact Sweep F-1…F-8，affected 3 pinned-test 文件"；CQ:71 CHK031 "does not name the section-count pins in other existing tests"。
- propagation_surface: SC-007 / FR-019 → plan contracts → tasks → implement change-set

### a1-F011
- id: a1-F011
- severity: MEDIUM
- category: coverage-gap
- artifact: REQ:335 (不占 RS 行的 FR 行), REQ:320-333 (RS 表), REQ:251 (§FR-005), REQ:257 (§FR-008), REQ:258 (§FR-009), CQ:84 (CHK038)
- statement: Runtime Stack 表 FR 覆盖声明不闭合：FR-005 / FR-008 / FR-009 既不出现在任何 RS 行的 FR 列，也不在 "不占 RS 行的 FR 及可判定的不适用理由" 例外行（该行声称枚举未占 RS 行的 FR 并给不适用理由）；义务陈述与表实际覆盖不一致。
- evidence: 可复算：RS-001…RS-012 的 FR 列并集 = {FR-003,FR-004,FR-006,FR-010,FR-011,FR-014,FR-015,FR-016,FR-017,FR-018,FR-019,FR-020,FR-021,FR-022,FR-023,FR-024,FR-025,FR-026,FR-027,FR-029}（20）；REQ:335 例外行 = {FR-001,FR-002,FR-007,FR-012,FR-013,FR-028}（6）；差 = {FR-005, FR-008, FR-009}（29 − 26 = 3）。
- propagation_surface: FR-029 / acceptance-hardening Runtime Stack table → plan / tasks gates

### a1-F012
- id: a1-F012
- severity: MEDIUM
- category: underspecification
- artifact: REQ:269 (§FR-017), REQ:266 (§FR-014), REQ:263 (§FR-011), REQ:363 (§SC-002), CQ:45 (CHK017)
- statement: `evaluation_state` 的取值域与正向状态 token 未定义：FR-017 要求封闭字段 `evaluation_state`，FR-014 只命名 `not_evaluated`；非降级的正向求值状态 token 无名称；FR-011 的 facts 条目所拥有值域清单未含 evaluation_state 状态 token 集，而 SC-002 又要求引擎源码不含"状态" token 集字面量副本——状态 token 的单一 owner 缺位。
- evidence: REQ:269 "`evaluation_state`、`verdict`、`degree`、`reason`…"；REQ:266 "`not_evaluated` 是状态，不是第四个判决"；REQ:263 facts 条目拥有域列表 "判决 token、逐判决类别允许量、degree 度量…投影字段集、候选 class 域、disposition 域与封闭的 reading / rejection / not-evaluated 理由集"（无 evaluation_state/状态 token 集）；REQ:363 "源码不含判决/状态/类/disposition/理由 token 集或上限值的字面量副本"。
- propagation_surface: SC-002 / SC-008 closed schema + facts entry → plan contracts → tests

### a1-F013
- id: a1-F013
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:244 (§FR-001), REQ:371 (§SC-010), REQ:10, REQ:67, REQ:74, REQ:397 (A-08), REQ:403 (A-14), FDET:65, CQ:18 (CHK002)
- statement: "交付物零命中 `ah-` 前缀 / ai-harness 路径字面量"的扫描范围未定义，且与本规格自身文本冲突：域内 REQ 与 FDET 含 `.ah/...`、`decision-governance-definitions.md`、`/storage/.../ai-harness` 等路径字面量（含 `**Input**` 原文与禁令反例引用）；若"交付物"包含 spec/feature 文档，SC-010 的零命中判据按字面必假。
- evidence: REQ:244 禁令并引用例子 `shared/definitions/decision-governance-definitions.md`、`.ah/...`；REQ:371 "交付物对 `ah-` 前缀与 ai-harness 路径字面量零命中（…、`.ah/` 等）"；命中：REQ:10 `/storage/project/cloud-native-ai/ai-harness`、REQ:67 `decision-governance-definitions.md`、REQ:74 `.ah/specs/098-mieb-bounded-overdelivery/`、REQ:397 `decision-governance-definitions.md`、REQ:403 `.ah/specs/098-mieb-bounded-overdelivery/` 与 `.ah/features/103-mieb-bounded-overdelivery.md`、FDET:65 `decision-governance-definitions.md`（REQ:244/371 自身亦复现例子）。
- propagation_surface: SC-010 acceptance criterion → plan Expected Artifact Set → implement scope scan

### a1-F014
- id: a1-F014
- severity: MEDIUM
- category: inconsistency
- artifact: REQ:278 (§FR-023), REQ:262 (§FR-010), REQ:269 (§FR-017), CQ:65 (CHK028)
- statement: 上下文红线"读数不含原始用户文本"按指针适用于 MIEB 读数，而 FR-017 封闭 schema 的候选行/披露行含自由文本字段 `element`、`change`、`bearing`，需求未限定这些字段不得引用用户原文，也未说明红线只约束两投影；适用范围的歧义/冲突。
- evidence: REQ:278 "其红线（无存储、无网络、读数不含原始用户文本）按指针适用于 MIEB 读数"；REQ:262 "两投影只携带声明字段与来源指针，绝不携带原始对话内容"；REQ:269 候选行含 `element`、`change`、`bearing`，applied_deltas 同列同字段。
- propagation_surface: SC-007 / SC-008 + report schema → plan contracts → guards / tests

### a1-F015
- id: a1-F015
- severity: MEDIUM
- category: inconsistency
- artifact: REQ:283 (§FR-025), REQ:284 (§FR-026), REQ:402 (A-13), CQ:78 (CHK035)
- statement: 场景夹具落点冲突：FR-025 把场景夹具（含输入 `user.json` / `agent.json` / `candidates.json` / `expected.json` / `evidence/`）固定在仓内 `tests/fixtures/mieb/scenarios/<case>/`；FR-026 说"场景输入与输出位于批准的临时根或测试临时目录"；场景输入到底位于仓内夹具还是临时目录、运行输出落哪侧未裁定。
- evidence: REQ:283 "夹具根与场景 id 在 clarify 固定为 `tests/fixtures/mieb/`…每个 `<case>/` 携带 `user.json`、`agent.json`、`candidates.json`、`expected.json` 与 `evidence/`"；REQ:284 "场景输入与输出位于批准的临时根或测试临时目录（`shared/guidelines/temp-directory-discipline.md`）"；REQ:402 A-13 "证据位于批准的临时根或测试临时目录"。
- propagation_surface: SC-005 / FR-025 FR-026 fixture layout → plan Expected Artifact Set → tasks / tests

### a1-F016
- id: a1-F016
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:268 (§FR-016), REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:164 (US5-1), CQ:64 (CHK027)
- statement: "人类面与机器面携带同一封闭字段集"不可机械判定：FR-016 只定义人类可读面为缺省、`--json` 为机器面；FR-017 未定义人类面的格式、键序、null 表示或字段呈现方式，SC-008 的"两面字段集扫描"判据缺比对口径。
- evidence: REQ:268 "人类可读输出为缺省面、`--json` 选机器可读面"；REQ:269 "其人类可读输出与机器可读面 MUST 携带同一封闭字段集（在 owner 中声明一次，键名即闭合 schema）"；REQ:369 "两面字段集扫描"；REQ:164 "人类面与机器面渲染同一封闭字段集"。
- propagation_surface: SC-008 / report faces → owner schema → plan contracts / tests

### a1-F017
- id: a1-F017
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:289 (§FR-028), REQ:263 (§FR-011), REQ:264 (§FR-012), REQ:270 (§FR-018), REQ:252 (§FR-006), REQ:362 (§SC-001), REQ:455 (Clarifications)
- statement: OSOT 边界不可机械判定：FR-028 声明"本规格陈述义务，不是任何值域、token 集或测量规则的声明点"，但正文逐字列举封闭 token 集（class `correction` / `decision`、判决 [[STR-002]]…[[STR-004]]、八类拒绝名与 `{accepted, rejected}`、类别 token、reading reason 值）；"第二声明点 vs 义务陈述"缺机械判据，SC-001/SC-002 固定串扫描无法据文划界。
- evidence: REQ:289 "本规格陈述义务，不是任何值域、token 集或测量规则的声明点"；REQ:270 八类理由名并称"唯一成员定义点归 facts 条目"；REQ:264 "[[STR-002]]（`off`）、[[STR-003]]（`small`）与 [[STR-004]]（`bounded-max`）"；REQ:252 "facts 条目类域成员：`correction` / `decision`"；REQ:455 类别 token `typo` / `omission` / `semantic-error` / `efficiency` / `safety`；REQ:362 SC-001 固定串扫描并括号排除本规格；REQ:263 facts 条目单一 owner。
- propagation_surface: SC-001 / SC-002 guard scans + facts entry → plan contracts

### a1-F018
- id: a1-F018
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:264 (§FR-012), REQ:249 (§FR-003), REQ:362 (§SC-001), REQ:415 (§Architecture), REQ:371 (§SC-010), CQ:44 (CHK016)
- statement: 规范条款使用未定义的聚合词，与 SC-010 "无未定义聚合词"相抵：FR-012 的"修复类增量类别"未枚举五成员中哪些属之（仅说由 facts 条目 `category_allowance` 声明，语义分组本身无定义）；FR-003/SC-001 的"五个边界"未在条目枚举（只能从 FR-019/A-08 的五个 owner 推断）。
- evidence: REQ:264 "small 仅接纳修复类增量类别（由 facts 条目的 `category_allowance` 声明）"；REQ:249 "…与五个边界"；REQ:362 "…与五个边界"；REQ:274 FR-019 五 owner 路径；REQ:415 "五边界"；REQ:371 SC-010 "无未定义聚合词"。
- propagation_surface: SC-001 / SC-002 facts `category_allowance` + owner structure → plan contracts / tests

### a1-F019
- id: a1-F019
- severity: MEDIUM
- category: inconsistency
- artifact: REQ:444 (Clarifications requirements session), REQ:404 (A-15), REQ:456, REQ:458 (Clarifications clarify session), CQ:89 (CHK040)
- statement: Clarifications 记录残留矛盾：requirements 会话第 444 行裁定"引擎文件名/位置/夹具由 plan 固定（A-15）"，而 A-15 与 clarify 会话第 456/458 行裁定它们在 clarify 固定（引擎 `scripts/python/mieb-assessment.py`、夹具根 `tests/fixtures/mieb/` 与五场景 id）；旧裁定未标 superseded，两条均以 Q/A 裁定形式留存。
- evidence: REQ:444 "文件名/位置/夹具由 plan 固定（A-15）"；REQ:404 "引擎名与位置在 clarify 固定…夹具根与五场景 id 已在 clarify 固定"；REQ:456 "引擎 = `scripts/python/mieb-assessment.py`…"；REQ:458 "夹具根与场景 id 在 clarify 固定：`tests/fixtures/mieb/`…"。
- propagation_surface: Clarifications adjudication record → FR-011 / FR-025 plan-contract citations

### a1-F020
- id: a1-F020
- severity: MEDIUM
- category: ambiguity
- artifact: REQ:244 (§FR-001), REQ:371 (§SC-010), REQ:10, CR:41, CQ:17 (CHK001)
- statement: 委托原文逐字判据的比对窗口与持久参照物未在需求中定义：FR-001/SC-010 要求与派发简报 §1.1 逐字符一致，但 brief 位于临时根（CQ:17 称将被 cleanup 移除），`**Input**` 行带 `User description: "…"` 前缀与包裹引号；需求未说明前缀/引号/空白/标点是否在比较窗口内，也未给指纹或字符数（63 字符只出现在 checklists/requirements.md 的笔记）。
- evidence: REQ:10 行格式 `**Input**: User description: "…"`（载荷实测 63 字符）；REQ:244 "`**Input**` 行 MUST 逐字承载派发简报 §1.1 的用户委托原文"；REQ:371 "`**Input**` 载荷与派发简报 §1.1 逐字符一致（差为空…）"；CR:41 "brief §1.1 授权原文 63 字符与 `**Input**` 载荷逐字符一致"；CQ:17 CHK001。
- propagation_surface: SC-010 acceptance criterion → evidence record / replay guards

### a1-F021
- id: a1-F021
- severity: LOW
- category: feature-linkage
- artifact: FDET:72-73 (Future Evolution Suggestions), FDET:24, FDET:8, REQ:394 (A-05), REQ:284 (§FR-026), REQ:40, REQ:453
- statement: Feature 详情 `Future Evolution Suggestions` 残留已过期/方向相反的建议：FDET:72 建议在 plan 从种子场景实测读数标定 facts 条目（与 A-05/FR-026 "条目 → 夹具，绝不夹具 → 条目"反向，且详情 :24/:8 已记 plan 定稿 `bounded_max_at: 3` / `per_run_cap: 3`）；FDET:73 建议在 `/speckit.clarify` 复扫绑定（clarify 已完成并记录保留 130）。
- evidence: FDET:72 "Calibrate … from the seeded scenarios' measured readings at plan"；FDET:73 "Re-run the reuse-first binding scan at `/speckit.clarify` … (A-09)"；REQ:394 A-05 "方向为条目 → 夹具，绝不夹具 → 条目"；REQ:284 同方向；FDET:24 标定已定稿；REQ:40 / :453 "保留绑定 Feature 130（新建，Draft），不改绑"。
- propagation_surface: none

### a1-F022
- id: a1-F022
- severity: LOW
- category: inconsistency
- artifact: CR:21, CR:23, REQ:99-215, REQ:294-303
- statement: 历史质量清单笔记计数与正文不符：CR:21 称"8 个用户故事共 25 条 Given/When/Then"，实际 8 个故事共 26 条编号验收场景（其中 7 条只有 Given/Then、无 When）；CR:23 称"§ 显式排除项 11 条"，实际 §显式排除项（REQ:292-303）共 10 条项目符号。
- evidence: 可复算：`Acceptance Scenarios` 块内 `^\d+\. ` 计数 = 26（US1 2 / US2 3 / US3 4 / US4 4 / US5 4 / US6 3 / US7 3 / US8 3）；`§ 显式排除项` 内 `^- ` 计数 = 10（REQ:294-303）；CR:21、CR:23 原文；CR:22 "16 条边界情形" 与实际 16 条一致。
- propagation_surface: none
