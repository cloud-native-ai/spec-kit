# Analyze round 5 — package `analyze-r5-a3` findings

- Feature line: `127-deterministic-checklist-gate`
- Run: `r20261216T075306Z-127a`
- Date: 2026-12-16
- Read domain (file-disjoint): `.specify/specs/127-deterministic-checklist-gate/contracts/` (5 files, C-01…C-42), `.specify/specs/127-deterministic-checklist-gate/tasks.md`, `.specify/constitution.md`
- Basis: full re-read (round-5 fresh analysis; prior-round conclusions not inherited). No out-of-domain file was read or used as adjudication basis. Cross-domain references below are marked `cross-domain` and unverified.
- Verdict counts: CRITICAL 0 · HIGH 2 · MEDIUM 10 · LOW 6 · total 18
- Mechanical passes confirmed clean (no finding): 48 task rows T001–T048 present; 42 clauses C-01…C-42 uniquely defined, contiguous and name-unique; 42 `[green:]` tags, one per clause, contract-file match, in-clause-order; `[blockedBy]` graph acyclic with all endpoints existing; 28 FR and 9 SC each carried by at least one task's `承载` list; contract header FR coverage equals clause-footer FR union for all 5 files; premise counts (28 FR / 9 SC / 42 clauses / 292 EAS) internally consistent.

## Findings

### r5-a3-F001 — HIGH — inconsistency
- artifact: `contracts/engine-interface.contract.md:16` (C-04), `contracts/engine-interface.contract.md:18` (C-06), `contracts/check-rules.contract.md:14` (C-13), `tasks.md:194` (T008), `tasks.md:198` (T012)
- statement: 顶层 `status` 在同一情形（仓库根不可解析且另一检查产出 error finding）下被赋予互斥取值：C-04/C-13 与 T012 要求总 `status=degraded`，C-06 要求 `status=error` 与退出码 1 对齐，T008 又规定 error 优先的推导顺序（error > degraded > ok）。三类条款不可同时成立。
- evidence: C-04「总 `status=degraded`（非 `ok`）…无 error 时退出码仍为 0」；C-13「总 `status` 为 `degraded`（非 `ok`）」；C-06「至少一个 error finding…；`status=error` 与退出码 1 对齐」；T008「`status` derivation (`error` if any error finding, else `degraded` if file-line degraded, else `ok`)」；T012「total `status=degraded` (exit 0 when no error)」。构造用例：repo 根不可解析 + traceability 低于 80% → C-06/T008 判 `error`，C-04/C-13/T012 判 `degraded`。
- propagation_surface: `scripts/python/validate-checklist.py` (status derivation), `tests/unit/test_validate_checklist.py`, `tests/contract/test_checklist_validator.py`, SC-001/SC-002 验证

### r5-a3-F002 — HIGH — inconsistency
- artifact: `contracts/adjacent-distribution-guard.contract.md:16` (C-41), `tasks.md:53` (Plan-Derived Coverage row 13), `tasks.md:296` (T044)
- statement: Plan-Derived Coverage row 13 给 `requirements.md` 的 action 是 `update` 且注明「仅当逐字复验失败时就地修复 Input」，与 C-41「Input 五段引文…在任何后续阶段不被改写」及 T044「confirm requirements.md FR/SC/Input unchanged」互斥。若复验失败，T044 要求仅确认不变并记录，row 13 却授权改写受保护原文。
- evidence: row 13「`requirements.md` | update | T044 | 仅当逐字复验失败时就地修复 Input；否则只读」；C-41「`requirements.md` 的 `**Input**` 五段引文…保持逐字承载且在任何后续阶段不被改写」；T044「compare … (diff must be empty), confirm requirements.md FR/SC/Input unchanged」。
- propagation_surface: `requirements.md` Input (commission canonical text), T044/SC-008 验证, T042 范围闭合审计

### r5-a3-F003 — MEDIUM — inconsistency
- artifact: `tasks.md:170` (T002), `tasks.md:231` (T023), `tasks.md:233` (T025), `tasks.md:167`, `tasks.md:317`, `tasks.md:339`, `tasks.md:341`, `tasks.md:375`, `tasks.md:381`
- statement: `[P]` 标记与正文声明的可并行机会不一致：Phase 1 与 Parallel Opportunities 均称 T001 与 T002 写不同文件可并行，但只有 T001 标 `[P]`、T002 无 `[P]`；Phase 5 与 Parallel Opportunities 称 T023（模板）与 T025（方法指引）可并行推进，但 T023/T025 均未标 `[P]`。Notes 又定义 `[P]` 任务 = 不同写目标且无未完成依赖，并按行声称 Phase 1/Phase 5 可并行。
- evidence: T001 行首 `T001 [P]` vs T002 行首 `T002 Re-freeze…`（无 `[P]`）；T023/T025 行首均无 `[P]`；L167/L317/L339「T001 与 T002 写不同证据文件，可并行」；L321/L341「T023…与 T025…写不同文件，可并行推进」；L375「标记 `[P]` 的行仅在写目标互不相交时可并行执行（Phase 1 证据文件、Phase 2 三个测试模块、Phase 5 模板与方法指引）」。
- propagation_surface: implement 执行顺序（tasks.md 并行/串行派发裁决）

### r5-a3-F004 — MEDIUM — inconsistency
- artifact: `tasks.md:54` (row 14), `tasks.md:73-76` (rows 33–36), `tasks.md:90` (row 50), `tasks.md:194` (T008), `tasks.md:214` (T017), `tasks.md:248` (T029), `tasks.md:280` (T039), `tasks.md:281` (T040)
- statement: Plan-Derived Coverage 的 Owning task(s) 列与任务正文多处置后不一致：row 14（`scripts/python/validate-checklist.py` produce）漏列明确编辑该文件的 T008 与 T017；row 34–36（`.github/prompts`/`.opencode/command`/`.qoder/commands` per-tool 副本）只列 T031，而 T029 明言对四个工具目录全量执行 `regen-command-copies.py`（row 33 已列 T029，其余三个目录未列）；row 50（evidence-sink class produce）漏列 T039（写 `test-evidence/init-distribution.txt`）与 T040（写 `test-evidence/mirror-parity.txt`）。
- evidence: row 14 owners=`T007,T009,T010,T011,T012,T013,T014,T015,T018,T019,T020`（无 T008/T017）；T008「Implement report assembly in `scripts/python/validate-checklist.py`」；T017「Implement the `--lint <RULES>` selection mode in `scripts/python/validate-checklist.py`」；row 33 owners=`T029, T031`，rows 34–36 owners=`T031`；T029「regenerate all per-tool command copies … across the four existing tool directories (`.claude/commands`, `.github/prompts`, `.opencode/command`, `.qoder/commands`)」；row 50 owners 列表无 T039/T040，而 T039 写 `…/test-evidence/init-distribution.txt`，T040 写 `…/test-evidence/mirror-parity.txt`。
- propagation_surface: Plan-Derived Coverage 记账（产物归属/覆盖审计）→ implement 执行与 T042 范围闭合

### r5-a3-F005 — MEDIUM — coverage-gap
- artifact: `contracts/lint-rules.contract.md:9` (C-17), `contracts/template-methodology-wiring.contract.md:11` (C-27), `tasks.md:234` (T026), `tasks.md:182` (T005)
- statement: T026 指示方法指引按路径+常量名引用引擎常量时，所列常量清单遗漏 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；但 C-17 将二者定义为 `scope-predicate-drift` 主体抽取的闭集，C-27 要求方法指引承载 C-17…C-21 的规则口径。按 T026 清单落笔将造成规则叙述缺少主体维所需常量引用。
- evidence: C-17「subject（…问句项取首助动词 `QUESTION_AUXILIARIES` 之后至首个 `PREDICATE_LEADERS` 词之前的主体短语；…闭集 `QUESTION_AUXILIARIES` = …（16 项），闭集 `PREDICATE_LEADERS` = …（24 项））」；C-27「MUST 承载四项结构检查（C-08…C-12）、…三条 lint（C-17…C-21）的规则口径…并以路径+常量名引用…常量」；T026 常量清单=`scripts/python/validate-checklist.py`, `FORBIDDEN_LEADING`, `TRACE_MARKERS`, `MODAL_VERBS`, `CREDENTIAL_TERMS`, `CHANNEL_TERMS`, `QUANTIFIERS`, `CONDITION_LEADERS`, `TRACEABILITY_FLOOR_PERCENT`, `SOFT_CAP_ITEMS`（无 `QUESTION_AUXILIARIES`/`PREDICATE_LEADERS`）。
- propagation_surface: `shared/guidelines/checklist-methodology.md`（+ `.specify` 镜像）, `tests/contract/test_checklist_gate.py` 守卫断言

### r5-a3-F006 — MEDIUM — inconsistency
- artifact: `contracts/template-methodology-wiring.contract.md:16` (C-32), `contracts/template-methodology-wiring.contract.md:13` (C-29), `tasks.md:248` (T029), `tasks.md:250` (T031)
- statement: 同步顺序自相矛盾：C-32 要求全部框架源修改先落盘，再按 `compile-embeds → regen-command-copies → sync-mirrors --write` 顺序同步；但 T029 编辑 `templates/commands/checklist.md` 后立即运行 `regen-command-copies.py`，而 T029 先于 T031 的 `compile-embeds` 执行。per-tool 副本因此在编译面重编译前被再生一次（须靠 T031 二次改写才收敛），违反固定顺序。
- evidence: C-32「所有框架源修改 MUST 先落框架源…再按 `probe-utils.py --action compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序同步到 `.specify/` 运行时投影与 per-tool 副本」；C-29「命令模板变更 MUST 用 `scripts/python/regen-command-copies.py` 再生 4 个 per-tool 命令副本目录」；T029（L248）「regenerate all per-tool command copies with `python3 scripts/python/regen-command-copies.py`…」；T031（L250）「then propagate in fixed order — `compile-embeds`…, `regen-command-copies.py`…, `sync-mirrors.py --write`」；T029 先于 T031（行序 248 < 250，依赖 T031←T029）。
- propagation_surface: per-tool command copies / compiled sync state；GATE-2 镜像/副本一致性读数

### r5-a3-F007 — MEDIUM — underspecification
- artifact: `tasks.md:30` (GATE-2), `tasks.md:169` (T001), `tasks.md:281` (T040), `tasks.md:8` (Basis)
- statement: GATE-2 的判定不可复算：它要求三条 `--check`「show no NEW drift against the pre-edit baseline」并 `cmp` 每个 touched pair，但未指定基线产物路径/捕获格式/比较命令或 owner 指针（GATE-1 对同类「NEW failures vs baseline」明确委托 `implement-feature/SKILL.md § Test runs`；GATE-5 给出完整 awk/grep）。同时「Every mirror obligation from plan.md」未枚举判定集合（Basis 记 plan 为 7 source rows + 1 no-mirror row；T040 列 7 对），GATE-2 本身无法独立锁定比较对象。
- evidence: GATE-2「…show no NEW drift against the pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair」无 baseline 定义；T001「failure-name baseline path / capture flag / comparison form stay owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs」只覆盖测试基线而非镜像 drift 基线；T001 只把测量输出粘贴进 `pre-change-measurements.md`；T040「confirm no NEW drift against the T001 pre-edit baseline」；Basis「Mirror Obligations 7 source rows + 1 no-mirror row」。
- propagation_surface: GATE-2 校验读数与 `verification.md` 门读数；T040 `test-evidence/mirror-parity.txt`

### r5-a3-F008 — MEDIUM — underspecification
- artifact: `tasks.md:279` (T038), `tasks.md:90` (row 50), `contracts/adjacent-distribution-guard.contract.md:13` (C-38)
- statement: T038 要求「rerun all seven modules … and record the same-trip re-pin reading」，但未指明该读数的证据文件路径（其余验证任务 T016/T021/T022/T027/T033/T036/T037/T041/T042/T043/T044/T045 均具名 `test-evidence/*.txt|md`）；row 50 的 evidence-sink 生产任务清单亦未列 T038。读数的落点与证据链对 FR-025/SC-007 不可追踪。
- evidence: T038 尾句「rerun all seven modules through the unique entrance and record the same-trip re-pin reading — 承载 FR-025、SC-007」全文无 `test-evidence/` 或 `verification.md` 路径；对照 T037 写 `us7-new-guards.txt`、T039 写 `init-distribution.txt`、T040 写 `mirror-parity.txt`、T041 写 `us7-related-suite.txt`；row 50 owners 无 T038。
- propagation_surface: SC-007/FR-025 证据链（`test-evidence/`、`verification.md`）

### r5-a3-F009 — MEDIUM — coverage-gap
- artifact: `contracts/adjacent-distribution-guard.contract.md:17` (C-42), `tasks.md:307` (T046)
- statement: C-42 被 T046 认领为绿点，但 T046 只泛称「verify stage evidence files and E3 stage-status rows exist under `.specify/…/test-evidence/`」；C-42 的具体义务——`test-evidence/plan.jsonl` 的 E3 stage-status 行须为 `status=not-run-docs-only` 且含六项缩减字段（`stage`、`row_type`、`status`、`selection_basis`、`changed_paths`、`evidence_ptr`），以及确定性门读数落 `test-evidence/plan-gates.txt`——无任何任务逐项核验，也无任务核验 plan 阶段未触碰实现路径。
- evidence: C-42「E3 stage-status 行记 `status=not-run-docs-only` 与六项缩减字段（`stage`、`row_type`、`status`、`selection_basis`、`changed_paths`、`evidence_ptr`）落 `test-evidence/plan.jsonl`；确定性门读数落 `test-evidence/plan-gates.txt`」；T046 描述仅「verify stage evidence files and E3 stage-status rows exist under …test-evidence/」并带 `[green: …#C-42]`；全 tasks.md 无 `plan.jsonl`、`plan-gates.txt` 或 `not-run-docs-only` 字段核验文字。
- propagation_surface: `verification.md` / 阶段证据核验（SC-009 闭合与 C-42 绿点）

### r5-a3-F010 — MEDIUM — coverage-gap
- artifact: `tasks.md:193` (T007), `tasks.md:194` (T008), `contracts/engine-interface.contract.md:13-18` (C-01/C-02/C-04/C-05/C-06), `tasks.md:250` (T031), `tasks.md:281` (T040)
- statement: T007/T008 的 `承载` FR 列表未覆盖其 `[green:]` 认领条款脚注所映射的 FR：T007 认领 C-01（FR-003, FR-023）、C-02（FR-004, FR-010）、C-04（FR-004, FR-008），但 `承载` 仅 FR-003、FR-004（缺 FR-023/FR-010/FR-008）；T008 认领 C-05/C-06（各 FR-004, FR-010），但 `承载` 仅 FR-004（缺 FR-010）。另外 C-01「strict 镜像逐字节一致」（FR-023）实际由 T040 产出/核验，T007 正文与 `承载` 均未含镜像，却在 T007 认领 C-01 绿点。
- evidence: 条款脚注：C-01 `(FR-003, FR-023)`、C-02 `(FR-004, FR-010)`、C-04 `(FR-004, FR-008)`、C-05/C-06 各 `(FR-004, FR-010)`；T007 尾段「承载 FR-003、FR-004、SC-001」；T008 尾段「承载 FR-004、SC-001」；T007 描述无 `.specify/scripts/python/validate-checklist.py` 镜像义务，row 15 镜像 owner=T040。
- propagation_surface: 需求→任务覆盖记账（FR lane）；SC-001/SC-002 证据

### r5-a3-F011 — MEDIUM — underspecification
- artifact: `tasks.md:281` (T040), `tasks.md:169` (T001), `tasks.md:294-296` (T042–T044)
- statement: 明确声称消费前一任务产物的任务未在 `[blockedBy]` 中声明该前置依赖：T040 要求「confirm no NEW drift against the T001 pre-edit baseline」，但 T040 `[blockedBy: T039]` 且 T001 在整张依赖图中无任何后继边（T001 为孤立根）；若按 `[blockedBy]` 拓扑执行，T040 可在 T001 未落盘时运行，其“T001 pre-edit baseline”引用无保障。
- evidence: T040（L281）「[blockedBy: T039] … confirm no NEW drift against the T001 pre-edit baseline」；全文件 blockedBy 抽取：T001 不出现在任何 `[blockedBy: …]` 列表内；T001 的 baseline 记录写于 `test-evidence/pre-change-measurements.md`（L169）。
- propagation_surface: 实现执行顺序（T040 依赖 T001 基线）；GATE-2 读数前提

### r5-a3-F012 — MEDIUM — coverage-gap
- artifact: `.specify/constitution.md:737-741` (Feature Documentation Requirements), `tasks.md:309` (T048), `tasks.md:88-89` (rows 48–49)
- statement: 宪法规定 Feature Detail「MUST include Overview, Key Changes, Implementation Notes, and Related Files」；但唯一触碰 feature detail 的 T048 只更新「Status Tracking implement row, Key Changes, Last Updated」，无任何任务创建/更新/核验 Implementation Notes 与 Related Files（Overview 亦未复核）。任务集合对该宪法性文档要求的覆盖不完整（cross-domain：`.specify/features/127-deterministic-checklist-gate.md` 现况未在域内读取，本发现仅基于 tasks.md 与 constitution.md 的文本比对）。
- evidence: constitution L737-741「Each Feature MUST have a detailed Feature Detail document - Feature Detail MUST include Overview, Key Changes, Implementation Notes, and Related Files」；T048（L309）「update `.specify/features/127-deterministic-checklist-gate.md` (Status Tracking implement row, Key Changes, Last Updated)」；全 tasks.md 无 `Implementation Notes` / `Related Files` 字样。
- propagation_surface: `.specify/features/127-deterministic-checklist-gate.md`（Feature Detail）, `.specify/features.md` 生命周期同步

### r5-a3-F013 — LOW — inconsistency
- artifact: `tasks.md:37` (Plan-Derived Coverage intro), `tasks.md:71-77` (rows 31–37), `tasks.md:60/63/64/65/66` (rows 20/23/24/25/26)
- statement: 覆盖导语称「编译面 / per-tool 副本 / 技能镜像 255 个成员按 plan … 以四个机械扇出闭包组行归属，逐文件成员名以 plan 为准，不在本表重复枚举」，但表内闭包组行共 7 行（#31–#37），实际折叠的成员数为 26+58+108+58=250；其余 5 个同属该 255 类的成员（#20、#23、#24、#25、#26）已在本表逐项枚举，并非“不在本表重复枚举”；且“四个…闭包组行”与 7 行不符（若指四类则未写明）。
- evidence: L37 原文含「255 个成员」「四个机械扇出闭包组行」「不在本表重复枚举」；rows #31=余 26、#32=余 58、#33–#36=4×27=108、#37=余 58 → 250；#20/#23/#24/#25/#26 的 5 个成员亦属编译面/技能镜像，250+5=255；#31–#37 为 7 个表行。
- propagation_surface: Plan-Derived Coverage 读数 / EAS 记账（tasks.md）

### r5-a3-F014 — LOW — ambiguity
- artifact: `contracts/template-methodology-wiring.contract.md:12` (C-28), `contracts/template-methodology-wiring.contract.md:14` (C-30), `tasks.md:20` (DoD-3), `tasks.md:247` (T028), `tasks.md:249` (T030)
- statement: 同一校验器证据文件名占位符存在两种写法：C-28/T028 用 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`，C-30/DoD-3 用 `test-evidence/checklist-validator-<stem>.json`。二者是否指同一占位符、驱动 U4 读取哪一名未定义，构成术语/占位符漂移。
- evidence: C-28「`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`」；C-30「`test-evidence/checklist-validator-<stem>.json`」；DoD-3「`test-evidence/checklist-validator-<stem>.json`」；T028「`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`」。全文无 `<stem>` 与 `<checklist-stem>` 的等同声明。
- propagation_surface: 校验器证据文件命名（create-checklist 技能报告与 driver U4 复用路径）

### r5-a3-F015 — LOW — ambiguity
- artifact: `contracts/template-methodology-wiring.contract.md:13` (C-29), `contracts/adjacent-distribution-guard.contract.md:13` (C-38), `tasks.md:84`, `tasks.md:182` (T005), `tasks.md:247` (T028), `tasks.md:248` (T029), `tasks.md:279` (T038)
- statement: C-29/C-38 与 T005/T028/T029/T038 多次引用「§5 recheck 形态/字面量」却未指明所属文档（create-checklist SKILL.md？templates/commands/checklist.md？test_review_p1_recheck_waiver.py？）；域内无 §5 的锚点定义，该保护性引用不可从本域解析。
- evidence: C-29「并在再生副本前保持 §5 的 append-only recheck 形态（`recheck-<date>-<topic>.md` / …）」；C-38「（§5 recheck 形态保留并断言校验器调用）」；tasks L247「preserve §5 append-only recheck literals…」；L248「keeping … §5 recheck form unchanged」；L279「keep all §5 recheck literals」；L182「keeping all §5 recheck literals」。全域检索 `§5` 无文档路径随附。
- propagation_surface: `create-checklist/SKILL.md` / `templates/commands/checklist.md` §5 保护面；`test_review_p1_recheck_waiver.py` 守卫

### r5-a3-F016 — LOW — ambiguity
- artifact: `contracts/check-rules.contract.md:15` (C-14), `contracts/template-methodology-wiring.contract.md:10` (C-26), `tasks.md:199` (T013), `tasks.md:233` (T025)
- statement: soft-cap「有效声明」（valid declaration）的机械判定口径不明确：C-14/C-26 要求非空 `**Overflow**:` 声明行「后跟理由与覆盖映射」，T013 却把引擎行为定义为只要头部 meta 块中存在以 `**Overflow**:` 开头的非空声明行即判过。`**Overflow**: x`（无覆盖映射）是否算有效声明无定论，fixture（T003）无法据此唯一裁定。
- evidence: C-14「MUST 携带非空声明行 `**Overflow**:`（[[STR-006]]）后跟理由与覆盖映射；带有效声明时超限…判过」；C-26「带非空 `**Overflow**:`（[[STR-006]]）声明行（理由 + 覆盖映射）即…判过」；T013「recognize a non-empty declaration line starting with `**Overflow**:` only within the header meta block」；T003 仅区分「valid declaration」与「over cap without `**Overflow**:`」。
- propagation_surface: `scripts/python/validate-checklist.py` soft-cap 判定；`tests/unit/test_validate_checklist.py` fixture；方法指引 T025

### r5-a3-F017 — LOW — underspecification
- artifact: `contracts/template-methodology-wiring.contract.md:12` (C-28), `contracts/template-methodology-wiring.contract.md:14` (C-30), `contracts/engine-interface.contract.md:18` (C-06), `tasks.md:247` (T028), `tasks.md:249` (T030)
- statement: C-28 只规定 create-checklist 对退出码 1/2 的处置，对退出码 0 但 `status=degraded`（file-line 检查因仓库根不可解析降级）未规定行为；而 C-30 的 driver checklist U4 对同一命令要求 exit 0 且 `status=ok`。同一校验器读数在技能侧可继续、驱动侧判失败，验收谓词不一致。
- evidence: C-06「0 = 无 error finding（允许 warning 与 degraded）」；C-28「按退出码处置：退出码 1…；退出码 2…（未提 degraded）」；C-30「以同一命令复跑（exit 0 且 `status=ok` 为完成条件之一）」；T028「on exit 1 …; on exit 2 …」（无 degraded 分支）；T030「require exit 0 with `status=ok`」。
- propagation_surface: `create-checklist/SKILL.md` 调用逻辑；driver U4 门与阶段证据

### r5-a3-F018 — LOW — underspecification
- artifact: `tasks.md:292` (US1 Independent Test), `tasks.md:296` (T044), `contracts/adjacent-distribution-guard.contract.md:16` (C-41)
- statement: T044 的逐字比对基线写作「dispatch brief §1.1 and §1.2」，但 tasks.md 与 contracts 均未给出该派发简报（dispatch brief）在仓库内的路径或稳定锚点；C-41 也只约束 requirements.md 的 `**Input**` 引文不被改写，未指明 canonical 原文的存放文件。后续验证者无法仅凭仓内工件复算该 diff（cross-domain：派发简报可能存在于仓外，但域内未声明）。
- evidence: T044「compare the five `**Input**` quotes in `.specify/specs/127-deterministic-checklist-gate/requirements.md` character-by-character against the dispatch brief §1.1 and §1.2 (diff must be empty)」；L292「与派发简报 §1.1/§1.2 逐字符比对差为空」；C-41「`requirements.md` 的 `**Input**` 五段引文（§1.1 授权行 + §1.2 四条 backlog 原文块）保持逐字承载…原文及其语言为 canonical」；域内无 dispatch brief 文件路径。
- propagation_surface: T044 `test-evidence/verbatim-check-tasks.txt` 证据；SC-008 验证

## Cross-domain references (marked, not adjudicated)

- `plan.md` / `requirements.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `verification.md` / `checklists/**` / `.specify/features*` are outside this package's read domain and were not opened; counts such as EAS 292 members, Mirror Obligations 7+1 rows, 28 FR / 9 SC definitions, SC `**Path**` markers and feature detail contents were taken only from statements inside `tasks.md`/contracts and left unverified.
- `[[STR-001]]…[[STR-006]]` definitions, `shared/guidelines/*` owners, `shared/workflow/acceptance-hardening.md` § Verification Vocabulary and `.specify/templates/tasks-template.md` § Format are referenced by the domain artifacts but outside the domain; their resolution was not used as a finding basis.
- `scripts/python/*`, `templates/**`, `skills/**`, `tests/**`, `src/**` file-level facts quoted by T001/Premise Verification were not re-measured.

## Coverage summary (domain-only)

- 5 contracts / 42 clauses (C-01…C-42): contiguous, unique IDs and names, headers FR coverage = clause-footer union.
- 48 task rows (T001–T048): 42 `[green:]` tags = 1:1 with clauses, monotonic per contract, file match.
- 28 FR / 9 SC all appear in at least one `承载` list; zero `[blockedBy]` dangling edges; DAG acyclic.
- Findings distribution: C 0 / H 2 / M 10 / L 6.
