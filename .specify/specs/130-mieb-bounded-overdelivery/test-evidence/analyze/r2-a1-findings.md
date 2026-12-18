# analyze-r2-a1 — Findings（Feature 130 MIEB Bounded Over-Delivery · 修复后全量重跑）

- line: `130-mieb-bounded-overdelivery` / run: `r20261218T024002Z-130a` / package: `analyze-r2-a1`
- read domain (only basis for judgment): `REQ` = `.specify/specs/130-mieb-bounded-overdelivery/requirements.md` (460 lines); `CQ` = `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements-quality-2026-12-18.md`; `CR` = `.specify/specs/130-mieb-bounded-overdelivery/checklists/requirements.md`; `FIDX` = `.specify/features.md`; `FDET` = `.specify/features/130-mieb-bounded-overdelivery.md`
- round-1 reference (residue only): `test-evidence/analyze/a1-findings.md` (22 findings: H 6 / M 14 / L 2); verdicts: `a1-F001..a1-F005` confirm HIGH, `a1-F006` downgrade → MEDIUM; `a1-F007..a1-F022` M/L unvalidated.
- repair under review: commit `4adcd6221`; in-domain change = REQ 22+/22−, line count 460 → 460; FR 29 / SC 11 unchanged; CQ/CR/FIDX/FDET unchanged.
- method: full re-run (not incremental) over the repaired artifacts; passes A/B/C/D/E/F/G/I + H over C/H/M/L; out-of-domain matters marked `cross-domain`, not used as evidence.
- anomalies: 制品状态未发现异常（派发写面路径口径差异见回传 ANOMALY 行）
- findings total: 18 — CRITICAL 0 / HIGH 0 / MEDIUM 15 / LOW 3

## Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 15 |
| LOW | 3 |
| **Total** | **18** |

- Category counts: underspecification 7 · ambiguity 7 · inconsistency 3 · coverage-gap 1 · feature-linkage 1 · duplication 0 · constitution 0 (`cross-domain`).
- Rerun delta: **Resolved since last run = 9** — a1-F001, a1-F002, a1-F003, a1-F004, a1-F005, a1-F008, a1-F009, a1-F010, a1-F012 (evidence in residue table). **Deferred/carried over = 13** — a1-F006→r2-a1-F001, a1-F007→F002, a1-F011→F003, a1-F013→F004, a1-F014→F005, a1-F015→F006, a1-F016→F007, a1-F017→F008, a1-F018→F009, a1-F019→F010, a1-F020→F011, a1-F021→F012, a1-F022→F013. **New since last run = 5** — r2-a1-F014, F015, F016, F017, F018. Rejected = 0.
- All round-1 HIGH closed: 5 fixed, 1 downgraded MEDIUM and deferred; no open CRITICAL/HIGH in this package → C/H validation wave not triggered.
- Domain notes: plan / contracts / tasks / data-model passes are outside this file-disjoint read domain (`cross-domain`); constitution body `cross-domain`; pass I judged object `plan.md` is `cross-domain`.

## Checklist accountability (pass H)

- unchecked `[Gap]` items total: 5 — CHK013 (CQ:38), CHK017 (CQ:45), CHK018 (CQ:49), CHK020 (CQ:51), CHK038 (CQ:84)
- raised-as-finding: 5 / unraised: 0 / undispositioned: 0 → `unchecked + unraised + undispositioned = 0` (residual blocking count 0)

CHK013 disposition: raised-as-finding r2-a1-F014
CHK017 disposition: raised-as-finding r2-a1-F015
CHK018 disposition: raised-as-finding r2-a1-F002
CHK020 disposition: covered-by requirements.md § FR-017 (L269) / FR-018 (L270)
CHK038 disposition: raised-as-finding r2-a1-F003

- High-impact 10 review: CHK013→F014（豁免已修，扫描面残差）· CHK018→F002 · CHK019 fixed (a1-F002) · CHK020 covered-by (FR-017/018) · CHK022 fixed (a1-F009) · CHK026→F001 · CHK031 fixed (a1-F010) · CHK036 fixed + residual F017 · CHK037 fixed (a1-F004) · CHK038→F003.
- Remaining 35 unchecked non-`[Gap]` CHK items are advisory per H rule (not blocking); CR has all items checked.

## Findings

- **r2-a1-F001** · MEDIUM · underspecification · origin: a1-F006 (carried over; round-1 validator: downgrade HIGH→MEDIUM) · **propagation_surface**: SC-008 acceptance criterion → report-face guards / plan contracts → tests
  - **artifact**: REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:166 (US5-3), REQ:268 (§FR-016), REQ:456 (Clarification), REQ:383 (§SC-008 Source)
  - **statement**: 出格读数拒绝渲染路径在需求层仍无输入/接缝：FR-016 的 CLI 选项面封闭且未声明注入缺陷读数的选项，FR-017 让报告面校验引擎自产读数；SC-008 的“缺陷读数调用读数”（及 US5-3 Given）在需求中无构造途径，合规引擎不会产出出格读数。
  - **evidence**: REQ:269 “报告面即引擎自身的只读输出路径…渲染前按该封闭 schema 校验读数…拒绝渲染”；REQ:268 选项封闭（--user-projection/--agent-projection/--candidates/--json/--repo/-h/--help/--version，未声明选项拒绝）；REQ:369 “缺陷读数调用读数”；REQ:166 Given；REQ:456 “单脚本即评估引擎兼只读报告面”；REQ 全文无 injection/mutated-copy/seam 声明（修复未改此处）。

- **r2-a1-F002** · MEDIUM · underspecification · origin: a1-F007 (carried over) · **propagation_surface**: SC-006 / SC-005 fixtures `expected.json` → plan contracts → tests
  - **artifact**: REQ:270 (§FR-018), REQ:267 (§FR-015), REQ:266 (§FR-014), REQ:252 (§FR-006), REQ:250 (§FR-004), REQ:257 (§FR-008), REQ:367 (§SC-006)
  - **statement**: 八类拒绝理由之间仍无优先序；候选同时命中多规则（如 `class: decision` 且 element 不在用户范围且无证据）时单一 disposition 的 reason 不唯一；FR-014 只定输入类缺陷顺序。
  - **evidence**: REQ:270 八类枚举无 precedence；REQ:266 “facts → user projection → agent projection → candidate input 顺序判定，first defect wins”；REQ:252/250/257；REQ:267 逐字节一致；REQ:367 “以声明理由被拒”（无顺序）；修复未增优先序。

- **r2-a1-F003** · MEDIUM · coverage-gap · origin: a1-F011 (carried over) · **propagation_surface**: FR-029 / acceptance-hardening Runtime Stack table → plan / tasks gates
  - **artifact**: REQ:335, REQ:320-333 (RS 表), REQ:251 (§FR-005), REQ:257 (§FR-008), REQ:258 (§FR-009), CQ:84 (CHK038)
  - **statement**: Runtime Stack 表 FR 覆盖声明仍不闭合：FR-005 / FR-008 / FR-009 既不在任何 RS 行的 FR 列，也不在“不占 RS 行的 FR 及可判定的不适用理由”例外行。
  - **evidence**: 可复算：RS-001…RS-012 的 FR 列并集 20 个 {FR-003,004,006,010,011,014,015,016,017,018,019,020,021,022,023,024,025,026,027,029}；REQ:335 例外行 6 个 {FR-001,002,007,012,013,028}；差 = {FR-005, FR-008, FR-009}；修复未改 L320-335。

- **r2-a1-F004** · MEDIUM · ambiguity · origin: a1-F013 (carried over) · **propagation_surface**: SC-010 acceptance criterion → plan Expected Artifact Set → implement scope scan
  - **artifact**: REQ:244 (§FR-001), REQ:371 (§SC-010), REQ:10, REQ:67, REQ:74, REQ:397, REQ:403, FDET:65, CQ:18 (CHK002)
  - **statement**: “交付物零命中 `ah-` 前缀 / ai-harness 路径字面量”的扫描范围仍未定义且与本规格自身文本冲突（`**Input**` 原文与禁令反例引用含该等字面量）。
  - **evidence**: REQ:244 禁令及例子；REQ:371 零命中判据；命中：REQ:10 `/storage/project/cloud-native-ai/ai-harness`、REQ:67/397/403、FDET:65 `decision-governance-definitions.md`、REQ:74/403 `.ah/specs/098-mieb-bounded-overdelivery/` 与 `.ah/features/103-...`；修复未改。

- **r2-a1-F005** · MEDIUM · inconsistency · origin: a1-F014 (carried over) · **propagation_surface**: SC-007 / SC-008 + report schema → plan contracts → guards / tests
  - **artifact**: REQ:278 (§FR-023), REQ:262 (§FR-010), REQ:269 (§FR-017), CQ:65 (CHK028)
  - **statement**: 上下文红线“读数不含原始用户文本”按指针适用于 MIEB 读数，而 FR-017 封闭 schema 的候选行/披露行含自由文本 `element`、`change`、`bearing`，未限定其不得引用用户原文，也未说明红线只约束两投影。
  - **evidence**: REQ:278 “其红线（无存储、无网络、读数不含原始用户文本）按指针适用于 MIEB 读数”；REQ:262 两投影“绝不携带原始对话内容”；REQ:269 候选行与 applied_deltas 行列 `element`/`change`/`bearing`；修复未改。

- **r2-a1-F006** · MEDIUM · inconsistency · origin: a1-F015 (carried over) · **propagation_surface**: SC-005 / FR-025 FR-026 fixture layout → plan Expected Artifact Set → tasks / tests
  - **artifact**: REQ:283 (§FR-025), REQ:284 (§FR-026), REQ:402 (A-13), CQ:78 (CHK035)
  - **statement**: 场景夹具落点仍冲突：FR-025 把场景夹具（`user.json`/`agent.json`/`candidates.json`/`expected.json`/`evidence/`）固定在仓内 `tests/fixtures/mieb/scenarios/<case>/`；FR-026 说“场景输入与输出位于批准的临时根或测试临时目录”，输入/输出各落哪侧未裁定。
  - **evidence**: REQ:283 引文；REQ:284 “场景输入与输出位于批准的临时根或测试临时目录（`shared/guidelines/temp-directory-discipline.md`）”；REQ:402 A-13 同句；修复未改。

- **r2-a1-F007** · MEDIUM · ambiguity · origin: a1-F016 (carried over) · **propagation_surface**: SC-008 / report faces → owner schema → plan contracts / tests
  - **artifact**: REQ:268 (§FR-016), REQ:269 (§FR-017), REQ:369 (§SC-008), REQ:164 (US5-1), CQ:64 (CHK027)
  - **statement**: “人类面与机器面携带同一封闭字段集”仍不可机械判定：FR-016 只定义缺省人类可读面与 `--json` 机器面；FR-017 未定义人类面的格式、键序、null 表示；SC-008 的“两面字段集扫描”缺比对口径。
  - **evidence**: REQ:268 “人类可读输出为缺省面、`--json` 选机器可读面”；REQ:269 “人类可读输出与机器可读面 MUST 携带同一封闭字段集（在 owner 中声明一次，键名即闭合 schema）”；REQ:369 “两面字段集扫描”；REQ:164；修复未改。

- **r2-a1-F008** · MEDIUM · ambiguity · origin: a1-F017 (carried over) · **propagation_surface**: SC-001 / SC-002 guard scans + facts entry → plan contracts
  - **artifact**: REQ:289 (§FR-028), REQ:263 (§FR-011), REQ:264 (§FR-012), REQ:270 (§FR-018), REQ:252 (§FR-006), REQ:362 (§SC-001), REQ:455 (Clarification)
  - **statement**: OSOT 边界“本规格陈述义务，不是任何值域、token 集或测量规则的声明点”仍不可机械判定，而正文逐字列举封闭 token 集（class、判决 STR、八类拒绝名、`{accepted, rejected}`、类别 token、reading reason 值）；“第二声明点 vs 义务陈述”缺判据。
  - **evidence**: REQ:289；REQ:270 八类理由并称“唯一成员定义点归 facts 条目”；REQ:264 “[[STR-002]] / [[STR-003]] / [[STR-004]]”；REQ:252 class 域；REQ:455 类别 token；REQ:362 SC-001 固定串扫描；修复未改。

- **r2-a1-F009** · MEDIUM · ambiguity · origin: a1-F018 (carried over) · **propagation_surface**: SC-001 / SC-002 facts `category_allowance` + owner structure → plan contracts / tests
  - **artifact**: REQ:264 (§FR-012), REQ:249 (§FR-003), REQ:362 (§SC-001), REQ:415 (Architecture), REQ:371 (§SC-010), CQ:44 (CHK016)
  - **statement**: 规范条款使用未定义聚合词，与 SC-010 “无未定义聚合词”相抵：FR-012 的“修复类增量类别”未枚举五成员中哪些属之（语义分组无定义）；FR-003/SC-001 的“五个边界”未在条目枚举。
  - **evidence**: REQ:264 “small 仅接纳修复类增量类别（由 facts 条目的 `category_allowance` 声明）”；REQ:249/362 “五个边界”；REQ:274 五 owner 路径；REQ:415；REQ:371 “无未定义聚合词”；修复未改。

- **r2-a1-F010** · MEDIUM · inconsistency · origin: a1-F019 (carried over) · **propagation_surface**: Clarifications adjudication record → FR-011 / FR-025 plan-contract citations
  - **artifact**: REQ:444 (Clarifications requirements session), REQ:404 (A-15), REQ:456, REQ:458 (Clarifications clarify session), CQ:89 (CHK040)
  - **statement**: Clarifications 记录残留矛盾：requirements 会话 L444 裁定“文件名/位置/夹具由 plan 固定（A-15）”，而 A-15 与 clarify 会话 L456/458 裁定引擎名/夹具根/五场景 id 在 clarify 固定；旧裁定未标 superseded。
  - **evidence**: REQ:444 原文；REQ:404；REQ:456 “引擎 = `scripts/python/mieb-assessment.py`…”；REQ:458 “夹具根与场景 id 在 clarify 固定：`tests/fixtures/mieb/`…”；修复未改。

- **r2-a1-F011** · MEDIUM · ambiguity · origin: a1-F020 (carried over) · **propagation_surface**: SC-010 acceptance criterion → evidence record / replay guards
  - **artifact**: REQ:244 (§FR-001), REQ:371 (§SC-010), REQ:10, CR:41, CQ:17 (CHK001)
  - **statement**: 委托原文逐字判据的比对窗口与持久参照物仍未定义：brief §1.1 位于临时根；`**Input**` 行带 `User description: "…"` 前缀与包裹引号；需求未说明前缀/引号/空白/标点是否在比较窗口内，也无指纹或字符数。
  - **evidence**: REQ:10 行格式与载荷实测 63 字符；REQ:244/371 逐字符一致；CR:41 记 63 字符；CQ:17 CHK001；修复未改。

- **r2-a1-F012** · LOW · feature-linkage · origin: a1-F021 (carried over) · **propagation_surface**: none
  - **artifact**: FDET:72-73 (Future Evolution Suggestions), FDET:24, FDET:8, REQ:394 (A-05), REQ:284 (§FR-026), REQ:40, REQ:453
  - **statement**: Feature 详情 `Future Evolution Suggestions` 仍残留过期/方向相反建议：FDET:72 建议在 plan 从种子场景实测读数标定 facts 条目（与 A-05/FR-026 “条目 → 夹具，绝不夹具 → 条目”反向，FDET:24/8 已记 plan 定稿 3/3）；FDET:73 建议在 clarify 复扫（clarify 已完成并记录保留 130）。
  - **evidence**: FDET:72 “Calibrate … from the seeded scenarios' measured readings at plan”；FDET:73 “Re-run the reuse-first binding scan at `/speckit.clarify` … (A-09)”；REQ:394 A-05；REQ:284；FDET:24；REQ:40/453；修复未改。

- **r2-a1-F013** · LOW · inconsistency · origin: a1-F022 (carried over) · **propagation_surface**: none
  - **artifact**: CR:21, CR:23, REQ:99-215, REQ:294-303
  - **statement**: 历史质量清单笔记计数仍与正文不符：CR:21 称“8 个用户故事共 25 条 Given/When/Then”，实际 26 条编号验收场景；CR:23 称“§ 显式排除项 11 条”，实际 10 条项目符号。
  - **evidence**: 可复算：Acceptance Scenarios 编号条目 = 26（US1..US8 = 2/3/4/4/4/3/3/3）；§显式排除项 `^- ` = 10（REQ:294-303）；CR:21/23 原文；CR:22 “16 条边界情形” 与实测 16 一致；修复未改。

- **r2-a1-F014** · MEDIUM · ambiguity · origin: new in round 2（CHK013 残差：a1-F001 修豁免后） · **propagation_surface**: SC-002 source-scan guard → plan contracts → tests
  - **artifact**: REQ:263 (§FR-011), REQ:363 (§SC-002), CQ:38 (CHK013)
  - **statement**: 字面量禁令的扫描面与豁免边界仍不可机械判定：FR-011/SC-002 点名 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 两行块为唯一降级豁免，但未界定源码扫描的检查面（是否含注释/help/docstring）及豁免命中的识别边界（两标识/两行结构）；SC-002 的“引擎源码扫描”无单一可复算口径。
  - **evidence**: REQ:263 “引擎 MUST 不含这些成员 token 集的字面量副本…该块是字面量禁令的唯一降级豁免”；REQ:363 “源码不含…字面量副本（唯一豁免：…两行 fail-closed 降级词汇块…）”；域内全文无 注释/docstring/help 扫描面声明；CQ:38 CHK013 原问 inspection surface。

- **r2-a1-F015** · MEDIUM · underspecification · origin: new in round 2（CHK017 残差） · **propagation_surface**: FR-014 / FR-016 degradation reason set → plan contracts → `tests/fixtures/mieb/degraded/<reason>/` → tests
  - **artifact**: REQ:263 (§FR-011), REQ:266 (§FR-014), REQ:268 (§FR-016), REQ:363 (§SC-002), CQ:45 (CHK017)
  - **statement**: 降级理由令牌集在需求层仍未闭合：FR-011 称 fallback 块命名“四条 `facts-*` 理由”，但域内唯一具体 facts 令牌是 `facts-invalid`，四条令牌及其与 facts 条目封闭 not-evaluated 理由集“仍属同一封闭集”（FR-014）的归属不可枚举；FR-016 以通配 `*-unreadable` / `*-incomplete` 描述输入降级，未给 FR-014 三态中的“缺失”映射令牌；FR-014 引用的条目字段 `not_evaluated_reasons` 未在 FR-011 的条目所有权域列表出现。
  - **evidence**: REQ:263 “命名 `not_evaluated` 状态与四条 `facts-*` 理由”；REQ:266 “逐字取自条目的 `not_evaluated_reasons`…仍属同一封闭集”；REQ:268 “对应的 `*-unreadable` / `*-incomplete` 理由”；可复算 `grep -o 'facts-[a-z-]*' REQ` → 裸 `facts-` ×2、`facts-invalid` ×5（无其余三令牌），`-incomplete` ×2 / `-unreadable` ×2 仅通配形态（REQ:268、REQ:456）；`not_evaluated_reasons` 仅 REQ:266。

- **r2-a1-F016** · MEDIUM · underspecification · origin: new in round 2（accepted-only duplicate-element 修复暴露） · **propagation_surface**: SC-006 / fixtures `expected.json` dispositions → plan contracts → tests
  - **artifact**: REQ:270 (§FR-018), REQ:269 (§FR-017), REQ:251 (§FR-005), REQ:267 (§FR-015), REQ:266 (§FR-014), REQ:225 (Edge Cases)
  - **statement**: 候选评估顺序未定义：修复后的 `duplicate-element` 以“本运行内先前的接受”为判据，`bound_index` 为接受序 `1…n`，per-run 上限按接受分配；需求只定输入类缺陷顺序（facts → user → agent → candidate）与同输入逐字节确定性，未规定候选数组求值顺序；数组序与其它确定性序（如按 `id`）对同名元素候选的接受/`duplicate-element` 归属及 `bound_index` 分配可给出不同读数。
  - **evidence**: REQ:270/225 “先前…已被接受”；REQ:269 “接受序 `1…n`”；REQ:251 per-run 上限；REQ:266 “facts → user projection → agent projection → candidate input 顺序…first defect wins”；REQ:267 确定性；域内 grep 顺序/先后仅命中缺陷顺序句（REQ:222/266）。

- **r2-a1-F017** · MEDIUM · inconsistency · origin: new in round 2（a1-F003 残差：两个 instructions 守卫测试） · **propagation_surface**: FR-019 / FR-029 scope-closure gate → tasks → implement change-set
  - **artifact**: REQ:274 (§FR-019), REQ:290 (§FR-029), REQ:457 (Clarification), REQ:368 (§SC-007), REQ:371 (§SC-010)
  - **statement**: FR-019 把 `tests/contract/test_instructions_section_propagation.py` 与 `test_instructions_size_budget.py` 列入“同趟更新既有 instructions 守卫钉值”从句（Clarification:457 “同趟绿/重钉”），而修复后的 FR-029 封闭目标集只枚举三个 Fact Impact Sweep `affected` 既有钉值测试与五个新增守卫模块，上述两个既有 guard 测试不在目标集；若“更新钉值”要求编辑则触发范围违规，若无需编辑则该从句无对象。
  - **evidence**: REQ:274 “…模板-实况节传播与尺寸守卫（`tests/contract/test_instructions_section_propagation.py`、`tests/contract/test_instructions_size_budget.py`），以及 Fact Impact Sweep 判为 `affected` 的既有钉值测试（三个文件）…”；REQ:290 目标集枚举；REQ:457 “传播守卫 … 与尺寸守卫 … 同趟绿/重钉”；REQ:368 “affected 的既有钉值测试同趟重钉且传播守卫绿”。

- **r2-a1-F018** · LOW · ambiguity · origin: new in round 2 · **propagation_surface**: SC-008 closed report schema → plan contracts → fixtures / tests
  - **artifact**: REQ:268 (§FR-016), REQ:269 (§FR-017), REQ:456 (Clarification)
  - **statement**: 输入候选字段 `id` 与候选行键 `candidate` 的对应关系未声明：FR-016 候选对象字段恰为 `id` 等七键，FR-017 逐候选行键为 `candidate`；需求未说 `candidate` 取输入 `id` 值、序号或其它标识，封闭 schema 与 `expected.json` 比对缺需求级规则。
  - **evidence**: REQ:268 候选字段 `id`；REQ:269 候选行键 `candidate`…；REQ:456 同时列出两者但无映射句。

## Round-1 residue dispositions (a1-findings.md, 22 findings)

Counts: **fixed 9 · deferred 13 · rejected 0**.

| Round-1 ID | Disposition | Reason / residue |
|---|---|---|
| a1-F001 | fixed | FR-011:263 授予 `FALLBACK_STATE`/`FALLBACK_FACTS_REASONS` 两行降级词汇块为字面量禁令唯一降级豁免；FR-014:266 引用该块；SC-002:363 豁免清单同步（残差 r2-a1-F015）。 |
| a1-F002 | fixed | Edge:225、FR-018:270、SC-006:367 统一为 accepted-only 占用：“先前被拒的候选不占用元素、不触发 duplicate-element”。 |
| a1-F003 | fixed | FR-029:290 目标集补 `.specify/instructions.md`、三个 affected 钉值测试、五守卫模块+`tests/fixtures/mieb/`、生命周期两载体；SC-010:371/SC-007:368/FR-019:274 对齐（残差 r2-a1-F017）。 |
| a1-F004 | fixed | FR-002:245、SC-011:372、US8:205/215 改为状态机措辞（建立时 Draft → 当前 Planned → 实现完成 Implemented），与 FIDX:140/FDET:6 `Planned`、FIDX:7 Total 124 一致。 |
| a1-F005 | fixed | FR-013:265、FR-014:266、FR-017:269、SC-008:369 定义降级读数七键在位、`verdict`/`degree`=null、`grounding_evidence`/`candidates`/`applied_deltas`=[]、`no_over_delivery`=null 及配对矛盾拒绝。 |
| a1-F006 | deferred | 验证降级 HIGH→MEDIUM；需求层出格读数接缝未定义，未修；carried as r2-a1-F001。 |
| a1-F007 | deferred | 八类拒绝理由优先序未在需求层写明；carried as r2-a1-F002。 |
| a1-F008 | fixed | FR-017:269/FR-018:270/SC-008:369 闭合候选行值域：accepted `reason=null`、`bound_index=1…n`；rejected `reason∈token`、`bound_index=null`。 |
| a1-F009 | fixed | FR-016:268 退出码 2 含“降级评估、出格读数拒绝或用法错误（统称输入错误状态）”；FR-014:266/FR-015:267 标“退出码 2”；SC-003:364 同步。 |
| a1-F010 | fixed | FR-019:274 与 A-12:401 改为“按生成器记录的 Feature 113 raise rule（smallest-N*1024…）”，点名三个 affected 钉值测试；SC-007:368 同步。 |
| a1-F011 | deferred | RS 表 L320-335 未改，FR-005/008/009 仍缺覆盖；carried as r2-a1-F003。 |
| a1-F012 | fixed | FR-011:263 在 facts 条目所有权列表加入“求值状态域（`evaluation_states`）”，状态 token 单一 owner 缺口闭合（SC-002:363 “状态” token 禁令有 owner）。 |
| a1-F013 | deferred | FR-001:244 / SC-010:371 未改，`ah-` 与 ai-harness 路径字面量扫描范围仍不明；carried as r2-a1-F004。 |
| a1-F014 | deferred | FR-023:278 红线与 FR-017:269 自由文本字段张力未改；carried as r2-a1-F005。 |
| a1-F015 | deferred | FR-025:283 与 FR-026:284 夹具/临时目录冲突未改；carried as r2-a1-F006。 |
| a1-F016 | deferred | FR-016/FR-017/SC-008 两面同字段集判据未定义人类面格式；carried as r2-a1-F007。 |
| a1-F017 | deferred | FR-028:289 OSOT 边界判据未改；carried as r2-a1-F008。 |
| a1-F018 | deferred | FR-012:264 “修复类”、FR-003/SC-001 “五个边界”聚合词未改；carried as r2-a1-F009。 |
| a1-F019 | deferred | REQ:444 与 A-15/REQ:456/458 的 Clarifications 残留矛盾未改；carried as r2-a1-F010。 |
| a1-F020 | deferred | FR-001/SC-010 逐字比对窗口与持久参照物未改；carried as r2-a1-F011。 |
| a1-F021 | deferred | FDET:72-73 Future Evolution 过期建议未改（不在本轮写面）；carried as r2-a1-F012。 |
| a1-F022 | deferred | CR:21/23 历史计数笔记未改（checklist 不在本轮写面）；carried as r2-a1-F013。 |

## Recompute (read-domain only)

- `grep -c '^- \*\*FR-' REQ` → 29；`grep -c '^- \*\*SC-[0-9]\{3\}\*\*:' REQ` → 11（SC-001…SC-011，final 7 / supporting 4）；STR 7、A 16、RS 12、EP 10（verified 9 / unverified 1）、Q 17、Edge 16、验收场景 26、显式排除项 10。
- `grep -o 'facts-[a-z-]*' REQ | sort | uniq -c` → 裸 `facts-` ×2、`facts-invalid` ×5；`-incomplete` ×2、`-unreadable` ×2；`not_evaluated_reasons` 仅 REQ:266；`evaluation_states` 仅 REQ:263。
- `grep -c '^| [0-9]' .specify/features.md` → 124 数据行；FIDX:7 `**Total Features**: 124`；FIDX:140 `130` 行 Status `Planned`；FDET:6 `**Status**: Planned`；FDET:95-96 记 Draft→Planned 与 tasks 保持 Planned。
- RS FR 列并集 20 + REQ:335 例外行 6；差 {FR-005, FR-008, FR-009}（recomputed）。
- `grep -c 'Gap' CQ` → 5（CHK013:38、CHK017:45、CHK018:49、CHK020:51、CHK038:84）；`grep -c '^- \[ \] CHK' CQ` → 40/40 unchecked；CR 全勾选。
- REQ 零乱码（U+FFFD 0 命中）、无 `TODO`/`TKTK`/`???`/`[NEEDS CLARIFICATION`；`**Input**` 载荷 63 字符（recomputed）。
- 本域基线改动：`git diff 4adcd6221^ 4adcd6221 -- REQ` → 22 增 / 22 删，460 行不变；其余域内文件无改动。
