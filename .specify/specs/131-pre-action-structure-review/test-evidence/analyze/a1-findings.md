# analyze-a1 findings — 131-pre-action-structure-review (round 1)

- Package: `analyze-a1` · line `131-pre-action-structure-review` · run `r20261218T024027Z-131a`
- Round: 1 (full severity set CRITICAL/HIGH/MEDIUM/LOW; detection only — CRITICAL/HIGH validation wave is an orchestrator concern, not this package)
- Concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- Caliber owners: `.specify/skills/internal/analyze-artifacts/SKILL.md`, `references/detection-and-severity.md`, `references/validation-and-report.md`
- Read domain (the only files used as judgment basis):
  - `.specify/specs/131-pre-action-structure-review/requirements.md` (424 lines)
  - `.specify/specs/131-pre-action-structure-review/checklists/requirements.md` (43 lines)
  - `.specify/specs/131-pre-action-structure-review/checklists/requirements-quality-2026-12-18.md` (104 lines)
  - `.specify/features.md` (header lines 3–7 + row 131 at line 140; 124 data rows total)
  - `.specify/features/131-pre-action-structure-review.md` (89 lines)
- Cross-domain (named only, NOT used as judgment basis): `.specify/constitution.md`, `plan.md`, `tasks.md`, `contracts/`, `task`/`plan` artifacts, `test-evidence/*` contents, `shared/` and `scripts/` runtime files, templates/instructions. Any requirement→plan→tasks→evidence chain check needing those files is left unassessed in this package.

## Severity counts

| Severity | Count |
|---|---|
| CRITICAL | 0 |
| HIGH | 2 |
| MEDIUM | 10 |
| LOW | 8 |
| **Total** | **20** |

Category counts: 内部不一致 5 · 欠指定 6 · 歧义 4 · 覆盖缺口 2 · 特性链接 2 · 重复定义 1 · 宪法冲突 0 · 覆盖缺口(需求→任务) 0.

## Findings

### a1-F001 — HIGH — 内部不一致
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L224 (FR-008), L246 (FR-018), L265/L270, L276, L420
- statement: 降级读数的 `structure_block.class` 取值未定义且与封闭四成员类域冲突：FR-008 要求从四成员域恰指派一个结构分类；FR-018 要求降级时记录 `not_evaluated` 且“绝不记录猜测的分类”；Clarification L420 使用未在类域声明的“降级类”，L276 称 `not_evaluated` 为“降级类字面量”。两种读法互斥：(i) 降级读数 `class = not_evaluated`（越出 `structure_classes` 四域）；(ii) `class` 只能取四域之一（则降级读数无合法 class 且“降级类”判定无定义）。
- evidence: requirements.md L224「封闭四成员域…恰指派一个结构分类」；L246 FR-018；L265 `structure_classes` 四 token；L270 `structure_block.fields` 含 `class` 且无降级成员；L276「降级类字面量 `not_evaluated`…」；L420「降级类须恰 1 unit」。复算：L265 的 `structure_classes` 行不含 `not_evaluated`。
- propagation_surface: plan → contracts → 判定引擎 class-shape 检查 + `degraded-not-evaluated` 夹具 → implementation/verification

### a1-F002 — HIGH — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L351 (SC-010), L364 (SC-010 Source), L331 (EP-005)
- statement: SC-010 的遏制性断言 “zero new failed test names against the baseline” 缺基线参照物与采集/冻结定义：requirements 未定义失败名基线指向哪个提交/文件/命令；EP-005 仍 `unverified` 且只写“冻结名字级基线”；SC-010 Source 也只说 compared against the baseline failure names。字节比对的 implement 入口基线已在 L422 定义，唯失败名基线无对应定义 → 该成功判据不可判定（closed-set claim 缺基线参照物）。
- evidence: requirements.md L351 SC-010 原文；L364 Source；L331 EP-005「待 plan/implement 实测收集与基线冻结」；grep 全文无失败名基线的 commit/路径/命令（L422 仅定义字节比对的「基线 = implement 入口提交（git rev-parse HEAD，plan 记录）」）。
- propagation_surface: SC-010 → 全量套件实现闭门（verification gate）→ tasks/implement

### a1-F003 — MEDIUM — 歧义
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L246 (FR-018), L61, L97, L196
- statement: 降级读数应记的「既有 factual 码」未具名：serial-reason 封闭词表有两个 factual 码 `single-unit` 与 `mechanism-not-yet-landed`（L61）；FR-018/L196/US1 AS5(L97) 只说“既有 factual 码”。FR-009 仅把 `single-unit` 绑定给 trivial/standard。降级读数（夹具 `degraded-facts` / `degraded-not-evaluated`）的期望码可两读。
- evidence: L61「factual：`single-unit` / `mechanism-not-yet-landed`」；L246；L196；L97；L225 FR-009 只覆盖 `trivial`/`standard`。
- propagation_surface: plan → 场景/夹具 `expected.json`（degraded-facts、degraded-not-evaluated）→ 判定引擎期望与验证

### a1-F004 — MEDIUM — 歧义
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L223 (FR-007), L197 (Edge Cases), L270
- statement: 回基线触发条件「实质变化」不可判定：FR-007 只以两个结果 token（`scope-change` / `admitted-units-change`）命名回基线，未界定结构分类（class）变化、units 声明顺序变化、仅证据文案变化是否构成“实质变化”；重入与 `rebaseline-supersession` 夹具的触发边界无唯一读法。
- evidence: L223；L197；L270 `supersession.change_reasons`；grep 全文「实质变化」仅 L223/L197 两处使用，无定义。
- propagation_surface: plan → implementation 评估逻辑 + `rebaseline-supersession` 夹具 → verification

### a1-F005 — MEDIUM — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L234–L237 (FR-012…FR-015), L268, L113
- statement: 拒绝理由 token 与判定判据的映射不在 FR 正文闭合：`not-independently-verifiable`、`coordination-cost-not-met`、`write-domain-intersects` 只出现在 token 清单（L268）与 Clarification L417；FR-012/FR-013/FR-014 不具名这些 token，`write-domain-intersects` 在 FR/Edge Cases 无判据（仅在 US2 AS3 L113 提到 intersecting write domain 的拒绝/合并）。FR-015 只要求「恰一个来自封闭集的理由」。
- evidence: grep：三 token 各仅 2 次命中（L268 表行 + L417）；FR-012 L234 / FR-013 L235 / FR-014 L236 未具名对应 token；L113 US2 AS3。
- propagation_surface: plan → contracts → 引擎拒绝行校验 + `over-split` 等拒绝夹具 → verification

### a1-F006 — MEDIUM — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L216 (FR-003), L264, L266, L343 (SC-002)
- statement: 事实条目的顶层文档 schema 在 requirements 缺失：FR-003 只钉八个 statement 键与 `fact`/`kind`（L264），未声明文档必填顶层键（`statement` / `consumers` / `former_carriers` 等）与 `consumers` 封闭名单，也未声明 `coordination_cost.obligations` 行的键名（`token` / `evidence_form`）；因此「可被 `declaration_reader` 加载」无法仅凭需求文本判定。
- evidence: grep requirements.md：`consumers` 0 次、`former_carriers` 0 次；L216 八 statement 键；L264 只钉 `fact: pre-action-structure-review` / `kind: mapping`；L266 obligations 仅 token→prose。quality checklist CHK006(L26)/CHK008(L31) 同问。
- propagation_surface: plan → contracts C02 → 声明守卫（`test_structure_review_declarations.py`）与引擎 `load_fact`

### a1-F007 — MEDIUM — 内部不一致
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L205 (Edge Cases) vs L245 (FR-017)
- statement: 条件字段缺席判定跨句张力：Edge L205 称三类条件字段「缺席或多余出现均为读数缺陷」（含 `supersession`）；FR-017 L245 明确判定面「校验在场的 `supersession` 引用，不推断其缺席」；FR-019 的九个 finding 码与退出码表也无「回基线但缺 `supersession`」的判据/退出路径（仅有 `supersession-invalid`）。
- evidence: L205 原文；L245 括号原文；L247 九 finding 码列表。
- propagation_surface: 判定引擎（`structure-review-check.py`）检查集与夹具 → verification

### a1-F008 — MEDIUM — 歧义
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L217 (FR-004), L424 (Clarification), L215 (FR-002), L50
- statement: MIEB 零引用判据两读：FR-004 的可复算判据是「全仓 MIEB 路径扫描零引用」（路径层）；Clarification L424 的实测命令 `git grep -i -l mieb -- shared scripts skills templates tests src …` 是 token 零命中（且 Clarification L421 的 owner 守卫含「MIEB 零引用」）。新 owner 文档（`shared/definitions/`，在扫描面内）的边界节能否写出 MIEB 名称（“具名划界”）未定：若能，token 零命中守卫与需求冲突；若不能，“具名划界”在 owner 文档无落点。
- evidence: L217「全仓 MIEB 路径扫描零引用」；L424 命令与「零命中（rc=1）」；L421 `test_structure_review_owner.py` 含「MIEB 零引用」；L50 裁决表；feature detail L5「MIEB 缺失…具名划界」。
- propagation_surface: plan → 新 owner 文档边界节 + `test_structure_review_owner.py` MIEB 守卫 → implementation

### a1-F009 — MEDIUM — 歧义
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L235 (FR-013), L420 (Clarification)
- statement: 粒度理由行两形态的字段封闭面未定：FR-013 以「出现 `axis` / `comparison_basis` / `margin` 任一键即按轴形态，否则按分离义务形态」分流，未说同一行同时携带轴键与 `obligation`/`evidence` 键时如何校验、另一形态键是否算未声明字段；Clarification L420 补了「行含未声明字段 → `block-field-unexpected` 退出 2、缺 `unit_id` → `input-missing` 退出 2」，但未枚举两形态各自允许的字段集（含 `unit_id` 是否必填）。
- evidence: L235；L420 原文；requirements 无 rationale 行字段清单（`degree_rationale` 仅作为块字段名出现）。
- propagation_surface: plan → contracts → 引擎 degree-rationale 检查与夹具 → verification

### a1-F010 — MEDIUM — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L247 (FR-019), L418 / L419 (Clarification)
- statement: 判定面输入错误（退出 2）面未闭合：FR-019/Clarification L419 对畸形顶层 `units`（非 list / 条目缺 `unit_id`）只说「输入错误退出 2」，未固定 `reason` 应取 `degradation_reasons` 哪个 token；输入错误时的 `--json` 形状（`findings` 是否含 `input-error` 条目或为空、各字段 null/0 形状、`reason` 字面域）、`--record` 缺失与 `find_repo()` 解析失败的退出/stderr 形态亦无唯一读法（grep requirements 无 `stderr`/`error:` 文本）。
- evidence: L247 输出 schema（`input-error` 同时列为 finding 码与 `decision` 值；`reason` 仅注「仅输入错误」）；L418 CLI 面；L419「顶层非 list → 输入错误退出 2」无 token；grep `stderr` 0 次。
- propagation_surface: plan → contracts C09/C10/C11 → 引擎 CLI 与契约测试 → implementation

### a1-F011 — MEDIUM — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L256 (FR-025)
- statement: FR-025 两个核验谓词缺判据：「不削弱任何既有断言」未给量尺（断言集合/计数/diff 形态/测试名）；「必须改动集外路径是报告的 scope defect」未定义报告落点、字段与是否阻断。
- evidence: L256 原文；quality checklist CHK011(L34) 与 CHK037(L81) 同问。
- propagation_surface: implement 闭门（SC-010）→ tests/verification

### a1-F012 — MEDIUM — 覆盖缺口
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L214 (FR-001), L351 (SC-010); `checklists/requirements-quality-2026-12-18.md` L19 (CHK002)
- statement: 委托原文比对的 canonical 参照物不持久：FR-001 以派发简报 §1.1 两段原文为 canonical，而 quality checklist L19 记录的简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/131-pre-action-structure-review/brief-requirements.md`）；requirements 未要求持久副本或指纹（哈希/字符数摘要），清理后“逐字命中”退化为对 FR-001 自身内嵌引文的自证子串检查。
- evidence: L214「两段原文字符串作为 `**Input**` 行内容的逐字符子串命中」；quality checklist L19 简报临时路径；grep requirements 无简报持久副本/哈希要求。复算（现行成立）：两段引文字面为 L10 `**Input**` 行的子串，均为 True。
- propagation_surface: SC-010 verbatim 证据（`test-evidence/verbatim-check.txt`）→ implement 复核

### a1-F013 — LOW — 内部不一致
- artifact: `checklists/requirements-quality-2026-12-18.md` L18 (CHK001), L24 (CHK004), L73 (CHK032) vs `requirements.md` L214, L222, L422
- statement: 三条 CHK 条目前提与 requirements 当前文本不一致：CHK001 称“未说明比较载荷是整行还是引号内子串”，但 FR-001 L214 已写「逐字符子串命中」；CHK004 暗示 FR-006 正文未写「不编辑」，但 L222 已写「不被本特性编辑」；CHK032 称「实现入口基线」在 requirements 中未被定义，但 Clarification L422 已定义「基线 = implement 入口提交（`git rev-parse HEAD`，plan 记录）」。
- evidence: 上述各行的原文对照；清单本身未勾选、无 disposition 标记。
- propagation_surface: none

### a1-F014 — LOW — 欠指定
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L416–L424; `features/131-pre-action-structure-review.md` L41; `checklists/requirements-quality-2026-12-18.md` L6
- statement: `CL-01…CL-09` 锚在 requirements.md 中不可解析：9 条 Clarification Q→A 均无 `CL-NN` 标签（grep `CL-` 0 命中），而 quality checklist L6 与 feature detail L41 以 CL-01…CL-09 引用（只按出现顺序的“约定”，未在 requirements 明示映射）。
- evidence: grep `CL-` requirements.md = 0；Clarifications Q→A 行数 = 9（L416–L424）；quality checklist L6「CL-01…CL-09 约定」；feature detail L41。
- propagation_surface: none

### a1-F015 — LOW — 内部不一致
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L319 vs L314 (RS-007)
- statement: RS 表脚注与表体不一致：L319「不占 RS 行的 FR」列表含 FR-022，但 RS-007 行（L314）的 FR 列已列 `FR-021, FR-022`。
- evidence: L319 原文；L314 RS-007 行；按 RS 表 FR 列并集复算，未占 RS 行的 FR 实为 FR-001/004/005/007（FR-022 已被 RS-007 覆盖）。
- propagation_surface: none

### a1-F016 — LOW — 特性链接
- artifact: `.specify/features/131-pre-action-structure-review.md` L29 vs `requirements.md` L241, L269
- statement: Feature 详情叙述计数不准：L29 写「四形态映射既有词表六码」，同句括号列出的映射只用到 5 个不同码（`write-conflict` / `dependency-edge` / `single-unit` / `host-no-parallel` / `mechanism-not-yet-landed`）；第 6 码 `budget-reserve` 被 FR-016 明确排除为结构形态。
- evidence: detail L29 原文；requirements L241「`budget-reserve` 仍是派发预算条件，绝不是结构形态」；L269 `shape_serial_codes`；L61 词表六码。
- propagation_surface: none

### a1-F017 — LOW — 覆盖缺口
- artifact: `checklists/requirements.md` L1–L5 vs `checklists/requirements-quality-2026-12-18.md` L8–L9; `requirements.md` L8–L9
- statement: 历史 requirements 阶段的 `checklists/requirements.md` 缺 `**Readers**` 与 `**Reading scenario**` 声明，而 requirements.md 与 dated quality checklist 均声明；该清单的读者契约无法在其自身文本核对。
- evidence: grep：legacy checklist 0 处 Readers/Reading scenario（43 行）；quality checklist L8–L9 与 requirements L8–L9 均有。
- propagation_surface: none

### a1-F018 — LOW — 特性链接
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L5, L29 vs `.specify/features.md` L140; `.specify/features/131-pre-action-structure-review.md` L6, L88–L89
- statement: 注册状态与 requirements 头字段漂移：两注册载体读 `Planned`（features.md L140 Status 列、detail L6 与 Status Tracking plan 行 Draft→Planned），而 requirements.md 头部 `**Status**: Draft`（L5）且 L29 写「状态读数为 `Draft`」；requirements.md 未说明该字段是规格件状态还是特性状态。
- evidence: requirements.md L5/L29；features.md L140 Status=`Planned`；detail L6 `**Status**: Planned`；detail L88「plan…状态 Draft → Planned」。
- propagation_surface: none

### a1-F019 — LOW — 重复定义
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L235–L248 (FR-013/014/016/017/019/020), L262–L272, L417–L421
- statement: 同一组 clarify 固定值域在 requirements.md 内重复三处（FR 正文括注、§ Clarified Declared Value Domains 表、Clarifications Q→A），如 margin 0.25 / unit fraction、ceiling 4、五拒绝理由、九字段块、十降级理由、digest 参数；当前逐项一致，但三份副本存在漂移风险（机器 owner 仍为事实条目）。
- evidence: 复算比对 L235/236/241/245/247/248 内嵌值 与 L265–272 表 与 L417–421 文本：axis_domain / margin / unit / obligations 三处一致；ceiling 4 三处一致；block 九字段两处一致。
- propagation_surface: none（当前无漂移；后续单边修改可传播至 implement）

### a1-F020 — LOW — 内部不一致
- artifact: `.specify/specs/131-pre-action-structure-review/requirements.md` L224–L225, L191–L192, L420 vs L403–L410
- statement: Shared Strings 引用约定被同文件多处绕过：L410 约定「FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量」，但 FR-008 L224 在 token 后手抄 `trivial`/`standard`/`decomposable`/`must-not-decompose`；FR-009 L225、Edge L191–L192、Clarification L420 直接用 `trivial`/`standard` 字面量而未用 token。
- evidence: L410 约定；L224 原文；L225、L191–L192、L420 裸字面量；grep `[[STR-` 仅 L93、L111、L145、L224、L410。
- propagation_surface: none

## Verified-consistent (absence evidence)

- `**Input**` L10: FR-001's two quoted originals are byte-substrings of the `**Input**` line content (python substring check `True` for both, including trailing `.` and full-width `；`).
- Counts recomputed and match: 25 FR (FR-001…FR-025), 10 SC (SC-001…SC-010; 7 final / 3 supporting), 6 User Stories, 28 Given/When/Then Acceptance Scenarios, 16 Edge Cases, 17 Assumptions A-01…A-17, 10 RS rows RS-001…RS-010, 6 EP EP-001…EP-006, 1 Q-01 (resolved), 4 Shared Strings STR-001…STR-004, 9 Clarification Q→A entries.
- FR 25/25 carry a `**可复算判据**` clause and ≥1 SC reference; every SC is referenced by ≥1 acceptance scenario; every SC has a `Path` label and a Measurement Source line.
- `structure_block` nine-field set in FR-017 (L245) equals the Clarified table set (L270); `degradation_reasons` 10 tokens are at positions 0–9 consistent with FR-020's `MIN_DEGRADATION_REASONS = 10` and index 0–9; `structure_classes` order/position roles (0 must-not-decompose, 2 decomposable, len 4) are consistent across L224/L265/L417.
- `shape_serial_codes`: every mapped code exists in the serial-reason six-code vocabulary; `budget-reserve` is explicitly excluded; shape priority order consistent FR-016 (L241) vs table (L269).
- Related Feature candidate statuses match `.specify/features.md` rows: 093 Blocked; 060/064/070/122 Implemented; 094/095 Ready for Review.
- Registry: `.specify/features.md` Total Features 124 equals 124 data rows; row 131 unique; Status `Planned`, Detail/Spec paths match and exist; detail file status `Planned` matches index (drift noted in a1-F018 only for requirements.md header).
- Quality checklist: CHK001–CHK040 contiguous and unique; 40/40 carry resolvable traceability anchors (FR-001…FR-025, SC-001…SC-010, Cnn 01–24 via stated convention; cross-domain anchors not read); 40/40 carry ≥1 quality-dimension tag; 0 `[Gap]`-tagged items → H-pass unchecked-[Gap] + unraised + undispositioned = 0.
- Legacy checklist: 19/19 items checked; claims of 16 edge cases / 28 scenarios / 9 out-of-scope bullets verified against requirements.
- `[[STR-NNN]]` references resolve to the Shared Strings table (STR-001…STR-004).
- Line-count convention note: requirements.md is 424 newline-terminated lines (`wc -l` = 424, `splitlines()` = 424); the quoted "425 行" reading reproduces only as `len(text.split('\n'))` = 425; treated as counting convention, not reported as a finding.

## Systemic observations (cluster-level, no severity raised)

- Many open quality-checklist questions (CHK001–CHK040) concern whether a detail is decidable from FR/SC prose alone vs only from § Clarifications (same file) — a documentation-layering pattern; only findings whose premise survives the Clarifications text are raised above.
- Fixed machine-read value tuples are repeated three times inside requirements.md (see a1-F019); risk surface is drift, not current disagreement.
- Stage-dated records (requirements-stage "Draft" wording, clarify "9 条 Q→A / 425 行" readings, historical checklist notes) mix with current registry state, producing apparent metadata drift (a1-F013, a1-F018); no state mutation was performed during this read-only package.
- Cross-domain claims referenced by in-domain artifacts (contracts C-01…C-24, Expected Artifact Set 77, tasks 38, gate readings, evidence file contents) were NOT verified here; that is outside `analyze-a1`'s read domain.
