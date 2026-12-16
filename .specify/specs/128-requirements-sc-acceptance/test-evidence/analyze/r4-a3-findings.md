# analyze-r4-a3 findings — 128-requirements-sc-acceptance (round 4, full re-run)

- Line: `128-requirements-sc-acceptance` · Run: `r20261216T075252Z-128a` · Package: `analyze-r4-a3`
- Read domain: `.specify/specs/128-requirements-sc-acceptance/contracts/` (4 files) · `tasks.md` · `.specify/constitution.md` · `test-evidence/analyze/r3-a3-findings.md` (Round-3 residue reference only, not a judged object)
- 口径 owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Layer: detector output only (this package is an analysis package, not a validator; no C/H findings this round, so no validation wave is triggered by this package)
- Round 4 basis: Round 3 repair (repair-r3, commit `41b17c1ef`) touched 3/3 declared domains (requirements.md / plan.md / contracts+tasks), so per the incremental re-check protocol (>half domains touched; contract surfaces across all three artifact classes) this round is a **full re-run over C/H/M/L**; in-domain touched loci = C-405 (`contracts/scope-and-containment.contract.md:15`) baseline-referent/owner-pointer rewrite + `tasks.md:31` (GATE-1), `:179` (T001), `:302` (T042) owner-pointer split.
- Fast-fail anomaly line: `未发现异常`（no in-place repair performed; read-only package, single write surface = this file）

## Findings (15 total: C=0 / H=0 / M=8 / L=7; 13 carried over from Round 3 + 2 new)

### r4-a3-F001

- **id**: r4-a3-F001 (carried over r3-a3-F001)
- **severity**: MEDIUM
- **category**: coverage-gap (contract clause component unclaimed)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:15` (C-305); `.specify/specs/128-requirements-sc-acceptance/tasks.md:241` (T023), `:192` (T005)
- **statement**: C-305 末句「plan 阶段证据 MUST 记录门禁判决」在 tasks.md 中无认领者：C-305 的唯一 `[green]` 任务 T023 只要求 SKILL.md Step 5 文本中要求填节/跑门禁/报告读数，未要求或验证任何任务把门禁判决记入 plan 阶段证据；T005 的断言枚举也只写「Step 5 assertion and § Phase 1 zero-change assertion」。
- **evidence**:
  - C-305 (`sc-acceptance-coverage-gate.contract.md:15`): “…相邻点 1 零改动）；plan 阶段证据 MUST 记录门禁判决。”
  - T023 (`tasks.md:241`) 与 T005 (`tasks.md:192`) 均无对应动作/断言。
  - 可复算：`grep -nE 'plan 阶段证据|门禁判决' contracts/*.md tasks.md` 仅命中 `sc-acceptance-coverage-gate.contract.md:15`，tasks.md 零命中；repair-r3 未触碰 C-305 或 T023/T005。
- **propagation_surface**: tasks.md T023/T005 → `skills/internal/create-plan/SKILL.md` Step 5 与 plan 阶段证据落盘 → implement（FR-014 / FR-016）

### r4-a3-F002

- **id**: r4-a3-F002 (carried over r3-a3-F002)
- **severity**: MEDIUM
- **category**: inconsistency (dependency graph vs prose; task-ordering)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:318` (US4 依赖行), `:319` (US5 依赖行), `:321` (Polish 依赖行) vs `:259` (T030), `:271` (T031), `:272` (T032), `:287` (T036), `:299` (T039), `:300` (T040), `:301` (T041), `:302` (T042)
- **statement**: US2 任务集 {T015,T016,T017,T018} 不在 T029–T041 任一任务的 `blockedBy` 传递闭包内（仅 T042–T045 含之）：T030 要审计 T015/T016 产出的 exception 定义点却无此依赖；US4 依赖行声称「依赖 US3 与 US2 的 owner 编辑完成」，括注却只列 US3 任务（T022、T024、T028）；US5 依赖行声称依赖 T026，但 T031 的 `blockedBy`（T014,T020,T024）与 T032 的闭包均不含 T026；Polish 行声称「依赖全部故事完成后的终态」，但 T039（blockedBy T032,T033）与 T040（blockedBy T034）的闭包不含 US6 链 T035–T038；T040 要记录 T031/T032 的读数（corpus 49/49、mirror zero drift），其闭包却既无 T031 也无 T032。
- **evidence**:
  - `tasks.md:318`: “依赖 US3 与 US2 的 owner 编辑完成（T022、T024、T028）”；`:319`: “依赖 US1/US3 的实现与配置（T014、T020、T024、T026）”；`:321`: “依赖全部故事完成后的终态”。
  - T030 `:259` `[blockedBy: T022,T024,T029]`；T031 `:271` `[blockedBy: T014,T020,T024]`；T032 `:272` `[blockedBy: T025,T031]`；T039 `:299` `[blockedBy: T032,T033]`；T040 `:300` `[blockedBy: T034]`；T042 `:302` `[blockedBy: T014,T018,T026,T032,T033,T038,T041]`。
  - 可复算（blockedBy 传递闭包）：closure(T029..T041) ∩ {T015..T018} = ∅；closure(T031) ∌ T026；closure(T032) ∌ T026；closure(T039) 与 closure(T040) ∌ {T035..T038}；closure(T040) ∌ {T031,T032}。repair-r3 仅改 :31/:179/:302 文本，blockedBy 未变。
- **propagation_surface**: tasks.md 执行顺序图 → implement 调度与审计有效性（T025/T029/T030/T032/T035–T041）

### r4-a3-F003

- **id**: r4-a3-F003 (carried over r3-a3-F003)
- **severity**: MEDIUM
- **category**: coverage-gap (pinned test re-pin owner missing)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:15` (C-405); `.specify/specs/128-requirements-sc-acceptance/tasks.md:114-117` (行 72–75), `:273` (T033), `:31` (GATE-1), `:302` (T042)
- **statement**: C-405 把 `tests/contract/test_expression_gates_doc.py` 的「检查项数动态断言」列为失效后 MUST 同趟重钉的既有 pin，但 tasks.md 无任何 EAS 行或任务拥有对该文件的编辑：它只出现在 GATE-1 与 T042 的运行清单里；4 个 affected-pinned-test 行（72–75）与 T033 的重钉范围均不含它。repair-r3 只重写了 C-405 的基线参照物/owner 指针段，未补该归属。
- **evidence**:
  - C-405 (`scope-and-containment.contract.md:15`): “…`test_expression_gates_doc.py` 的检查项数动态断言……”。
  - `tasks.md:114-117` 行 72–75 仅列 `test_expected_artifact_set_contract.py` / `test_requirements_checker.py` / `test_checker_form.py` / `test_expression_gate_wiring.py`；`:273` T033 同。
  - 可复算：`grep -n 'test_expression_gates_doc' contracts/*.md tasks.md` 仅命中 `scope-and-containment.contract.md:15` 与 `tasks.md:31`、`:302`（运行清单），无编辑/重钉拥有者。
- **propagation_surface**: `tests/contract/test_expression_gates_doc.py` 重钉归属 → GATE-1/T042 受影响套件与范围闭合（C-405/C-408）

### r4-a3-F004

- **id**: r4-a3-F004 (carried over r3-a3-F004)
- **severity**: MEDIUM
- **category**: ambiguity / underspecification
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:13` (C-303); `.specify/specs/128-requirements-sc-acceptance/tasks.md:239` (T021), `:192` (T005), `:244` (T026)
- **statement**: C-303 的禁用字面量判据为开放式：“模板文本 MUST NOT 携带 owner 导出的 distinctive domain literal（`in-scope` / `verified` / `resolved` 等）”。“等”使禁止集合无边界，“owner 导出”未点名 owner 文档/章节；T021 照抄 `etc.`；T005/T026 的模板断言清单无任何一条断言该禁用字面量规则，判据不可机械判定。
- **evidence**:
  - C-303 (`sc-acceptance-coverage-gate.contract.md:13`) 与 T021 (`tasks.md:239`) 原句如上；“owner 导出”无指向。
  - 可复算：`grep -nE 'distinctive domain literal|in-scope' contracts/*.md tasks.md` 仅命中 C-303 与 T021 描述句；T005 (`:192`) / T026 (`:244`) 文本不含 `distinctive` / `in-scope` 断言。
- **propagation_surface**: `templates/plan-template.md` 文本与 T005/T026 模板断言 → contract test module 实现

### r4-a3-F005

- **id**: r4-a3-F005 (carried over r3-a3-F005)
- **severity**: MEDIUM
- **category**: coverage-gap / constitution-alignment (quality gate incompleteness)
- **artifact**: `.specify/constitution.md:325` (Principle VII Pre-Status-Flip Gate); `.specify/specs/128-requirements-sc-acceptance/tasks.md:34` (GATE-4), `:303` (T043), `:304` (T044), `:305` (T045)
- **statement**: 宪法 Principle VII 的 Pre-Status-Flip Gate 要求 Planned→Implemented 翻转需 “zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`”；GATE-4 只断言 `**Path**` 为 `final` 的三项 SC-001 / SC-002 / SC-003 有 `SC-NNN_status=pass`（加 smoke 记录），未断言 SC-004…SC-010 的状态行存在；T043 虽要求写全 10 块，Completion Gate 在其余 7 条缺失时不会判失败，T045 仍会按 closure reading 翻转状态。属门禁完整性缺口而非条文直接冲突。
- **evidence**:
  - `.specify/constitution.md:325`: “**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`”。
  - `tasks.md:34` GATE-4 仅覆盖 SC-001/SC-002/SC-003 + 三键 smoke 记录；`:303` T043 要求 SC-001…SC-010 十块。
  - 可复算：GATE-4 覆盖集 {SC-001,SC-002,SC-003} 与 T043 要求集 {SC-001…SC-010} 差集 = 7 条（SC-004…SC-010），无门禁判据覆盖。
- **propagation_surface**: tasks.md GATE-4 → `verification.md` 的 SC-004…SC-010 状态行 → T045 Feature 状态翻转

### r4-a3-F006

- **id**: r4-a3-F006 (carried over r3-a3-F006)
- **severity**: LOW
- **category**: inconsistency (evidence path name drift)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:11` (C-401), `:26` (traceability); `.specify/specs/128-requirements-sc-acceptance/tasks.md:180` (T002), `:347`
- **statement**: C-401 及 traceability 指定逐字符比对证据落 `test-evidence/verbatim-check.txt`，而 C-401 的唯一 `[green]` 认领任务 T002 把实现阶段的比对记录写到 `test-evidence/verbatim-check-implement.txt`（并行示例行 `:347` 同）；没有任何任务写明更新/沿用 `verbatim-check.txt`。
- **evidence**:
  - C-401 (`scope-and-containment.contract.md:11`): “逐字符比对证据落 `test-evidence/verbatim-check.txt`”；traceability `:26`: “`test-evidence/verbatim-check.txt` 逐字符比对”。
  - T002 (`tasks.md:180`): “record the character-level comparison in … `test-evidence/verbatim-check-implement.txt`”；`:347` 同。
  - 可复算：`grep -n 'verbatim-check' contracts/*.md tasks.md` 两文件名不重合。
- **propagation_surface**: tasks.md T002 证据落点 / SC-006 证据指针 → verification.md（T043）

### r4-a3-F007

- **id**: r4-a3-F007 (carried over r3-a3-F007)
- **severity**: LOW
- **category**: inconsistency (clause→task FR claim drift)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:12` (C-102), `:19` (C-109); `.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md:14` (C-204); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008), `:222` (T015), `:271` (T031)
- **statement**: 3 条条款的 FR 集合与认领其绿点的任务“承载 FR”声明不一致（子集缺项）：C-102 含 FR-018，T008 未载；C-204 含 FR-010，T015 未载；C-109 含 FR-007，T031 未载。FR 层面三者在别处均有任务承载（FR-018→T013/T017/T025/T032；FR-010→T004/T007/T018；FR-007→T003/T007/T009/T014/T033/T042），但 clause→green-task 认领链在文本上不闭合。
- **evidence**:
  - C-102 (`requirements-template-sections.contract.md:12`) `(FR-002, FR-018)` vs T008 (`tasks.md:204`) “承载 FR-002、FR-003、FR-004、FR-005”；
  - C-204 (`tech-agnostic-exception.contract.md:14`) `(FR-008, FR-010)` vs T015 (`tasks.md:222`) “承载 FR-008、FR-017”；
  - C-109 (`requirements-template-sections.contract.md:19`) `(FR-003, FR-007, FR-022)` vs T031 (`tasks.md:271`) “承载 FR-003、FR-022、SC-010”。
  - 可复算：解析 34 条条款 FR 集与各 `[green]` 任务承载 FR 集求差，仅此 3 处非空。
- **propagation_surface**: contracts↔tasks FR 可追溯性（FR-018 / FR-010 / FR-007 认领声明）→ report metrics / traceability review

### r4-a3-F008

- **id**: r4-a3-F008 (carried over r3-a3-F008)
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:11` (C-101), `:13` (C-103); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008), `:190` (T003)
- **statement**: 三节 `[[STR-001]]` / `[[STR-002]]` / `[[STR-003]]` 标识语的语法落点未钉：C-101 称其为“具名二级标题”，C-103 以“标题文本以 `Assumptions` 开头”作为识别条件；两规则并存的唯一兼容形态要求 marker 位于 heading 文本之后（或在紧邻注释内），但契约未写明 marker 在 heading 内还是紧邻注释、是否计入标题文本；T008 只用括号暗示 `## Assumptions`（[[STR-001]]），T003 要断言 STR 顺序但需测试作者自选形态。
- **evidence**:
  - C-101 (`requirements-template-sections.contract.md:11`): “新增三个具名二级标题 `[[STR-001]]`、`[[STR-002]]`、`[[STR-003]]`”；C-103 `:13`: “MUST 携带 `[[STR-001]]` 章节（H2 或 H3，标题文本以 `Assumptions` 开头）”。
  - T008 (`tasks.md:204`): “insert `## Assumptions` ([[STR-001]]), `## Open Questions` ([[STR-002]]), `## Architecture` ([[STR-003]])”；T003 (`:190`): “in order STR-001 / STR-002 / STR-003”。
  - 可复算：契约与任务全文无 marker 语法（heading 后缀 vs HTML 注释/独立行）的显式定义。
- **propagation_surface**: `templates/requirements-template.md` 三节标题形态 → `tests/contract/test_requirements_sections_contract.py` 断言

### r4-a3-F009

- **id**: r4-a3-F009 (carried over r3-a3-F009)
- **severity**: LOW
- **category**: ambiguity (undecidable negative criterion)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:11` (C-101), `:12` (C-102); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008)
- **statement**: C-102 禁止新增指引注释含“判据表或 how-to-decide 文字”，而 C-101/T008 同时要求在紧邻指引中写明“地位/条目形态/关系”，T008 还点名写入断言式语句（“Assumptions: at least one non-empty item or explicit `None`”、“Architecture … MUST NOT define or duplicate FR/SC, detailed design belongs to plan”）。可允许的“条目形态”与禁止的“how-to-decide 文字/判据表”之间无可操作边界；C-102 所引 `test_flow_class_spec_declaration.py` 断言不在本域内给出判据（cross-domain）。
- **evidence**:
  - C-102 (`requirements-template-sections.contract.md:12`): “新增指引注释 MUST NOT 含判据表或 how-to-decide 文字（保留 `tests/contract/test_flow_class_spec_declaration.py` 的模板无判据断言）”。
  - C-101 (`:11`) 与 T008 (`tasks.md:204`) 同句并列（“guidance comments contain no criteria table or how-to-decide wording”）。
  - 可复算：C-102 与 T008 并列引用；“判据表 / how-to-decide”无枚举或判定测试形态说明。
- **propagation_surface**: `templates/requirements-template.md` 指引注释 → T003/T008 与既有 `test_flow_class_spec_declaration.py` 断言

### r4-a3-F010

- **id**: r4-a3-F010 (carried over r3-a3-F010)
- **severity**: LOW
- **category**: coverage-gap / traceability (EAS mirror rows omit re-mirror owner)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:57` (Plan-Derived Coverage 行 15), `:61` (行 19), `:65` (行 23 对照), `:56` (行 14), `:60` (行 18), `:242` (T024), `:243` (T025)
- **statement**: EAS 镜像行 15（`.specify/templates/requirements-template.md`）与行 19（`.specify/shared/guidelines/requirements-guidelines.md`）的 Owning task(s) 只列 `T013, T017`；但源行 14 / 18 的 Owning 含 T024（US3 再次编辑这两个源），T025 明确 “plus re-touched US1/US2 sources through templates / shared / skills-internal” 会再次生成这两个镜像，故 T025 是这两个镜像的最终写者。对照行 23（expression-gates 镜像）已列 `T013, T025`。行 15/19 归属不完整。
- **evidence**:
  - `tasks.md:57`: “| 15 | expected-artifact | `.specify/templates/requirements-template.md` | update | T013, T017 | …”；`:61`: “| 19 | … | T013, T017 | …”。
  - 对照 `:56`/`:60` 源行 Owning 含 `T024`；`:65` 行 23 Owning `T013, T025`；`:243` T025 含括注。
  - 可复算：行 15/19 的 Owning 集不含 T025，而 T024 位于 T025 的 blockedBy 列表中（`:243`）。
- **propagation_surface**: tasks.md Coverage 表镜像归属 → T032/T041 mirror 验证与报告 traceability

### r4-a3-F011

- **id**: r4-a3-F011 (carried over r3-a3-F011)
- **severity**: LOW
- **category**: coverage-gap (task without requirement mapping)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:304` (T044), `:127` (Format)
- **statement**: T044（Completion Gate final re-validation）是 45 条任务行中唯一没有 `— 承载 FR-…` 需求声明（亦无 SC 声明）的任务行，requirement→task 追溯不映射该行，覆盖率核算把它读作无需求任务。
- **evidence**:
  - `tasks.md:304`（原行）：`- [ ] T044 [blockedBy: T043] Completion Gate final re-validation: …`（行尾无 `— 承载 …`，无 `[green]`）。
  - 对照相邻 `:303` T043 “— 承载 FR-001…FR-022”，`:305` T045 “— 承载 FR-021”。
  - 可复算：程序化扫描 45 条 `^- \[ \] T\d{3}` 行，仅 T044 缺 `承载`。
- **propagation_surface**: tasks.md traceability → coverage metrics / report（无下游行为传播，LOW）

### r4-a3-F012

- **id**: r4-a3-F012 (carried over r3-a3-F012)
- **severity**: MEDIUM
- **category**: inconsistency (dependency closure / task-ordering)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:245` (T027), `:246` (T028), `:258` (T029), `:259` (T030), `:299` (T041), `:302` (T042), `:303` (T043), `:304` (T044), `:305` (T045), `:107-112` (行 65–70), `:117` (行 75)
- **statement**: US3 尾部与 US4 链 {T027→T028→T029→T030} 是叶子分支：反向 blockedBy 引用仅 T027←T028、T028←T029、T029←T030、T030←∅，该四任务不在 T041 / T042 / T043 / T044 / T045 任一 blockedBy 传递闭包内。T042 运行清单包含 T027 所改 6 个 acceptance-hardening fixture 与 `test_expression_gate_wiring.py` 内联 fixture 服务的测试（`test_acceptance_premises.py` / `test_expression_gate_wiring.py`），却可在 T027 之前运行；T043 要为 SC-004（T029/T030）与 SC-009（T030/T035）写证据指针，闭包却不含 T029/T030；T044 Completion Gate 与 T045 状态翻转的闭包同样不含该四任务。
- **evidence**:
  - T027 (`tasks.md:245`) 改 `tests/fixtures/acceptance-hardening/{positive,inherited-clean,inherited-mutation,premise-mutation,runtime-gap-mutation,runtime-zero-row}/plan.md` 与 `test_expression_gate_wiring.py` inline fixture（EAS 行 65–70、75，`:107-112`、`:117`）。
  - T042 (`:302`) `[blockedBy: T014,T018,T026,T032,T033,T038,T041]`，命令内含 `test_expression_gate_wiring.py` 与 `test_acceptance_premises.py`；T043 (`:303`) 要求 SC-001…SC-010 证据。
  - 可复算（blockedBy 传递闭包与反向边）：refs(T027)=[T028] · refs(T028)=[T029] · refs(T029)=[T030] · refs(T030)=[]；{T027,T028,T029,T030} ∩ closure(T041/T042/T043/T044/T045) = ∅。
- **propagation_surface**: tasks.md blockedBy 图 → implement 调度、T042 失败名差、T043/T044 收口证据与 T045 状态翻转

### r4-a3-F013

- **id**: r4-a3-F013 (carried over r3-a3-F013)
- **severity**: LOW
- **category**: inconsistency (coverage-table owning-task claim)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:120` (行 78), `:208` (T012), `:300` (T040), `:304` (T044), `:113` (行 71), `:55` (行 13), `:54` (行 12)
- **statement**: Plan-Derived Coverage 行 78（evidence-sink class：`test-evidence/` 路径族 + spec 根 `coverage-baseline.txt`，动作 produce）的 Owning task(s) 列含 T012、T040、T044，但三者不产出该类任何路径：T012 只改 fixture（EAS 行 71）、T040 只改 `checklists/requirements.md`（行 13）、T044 只把读数写入 `verification.md` § Completion Gate readings（行 12）。所有在任务正文含 `test-evidence/` 路径的任务均已在列，无遗漏，属过包含。
- **evidence**:
  - `tasks.md:120` 行 78 Owning 列表含 `T012, … T040, … T044`。
  - 可复算：`sed -n '208p;300p;304p' tasks.md | grep -c 'test-evidence/'` = 0（三行均为 0）；`grep -n 'test-evidence/' tasks.md` 命中的任务行集合 ⊆ 行 78 Owning 集。
- **propagation_surface**: tasks.md § Plan-Derived Coverage 表 → 覆盖核算 / 评审追溯（LOW）

### r4-a3-F014 (new in round 4)

- **id**: r4-a3-F014
- **severity**: MEDIUM
- **category**: coverage-gap / inconsistency (contract comparison unit not implemented)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:16` (C-406); `.specify/specs/128-requirements-sc-acceptance/tasks.md:274` (T034), `:179` (T001), `:24` (DoD-5)
- **statement**: C-406 把「零新增 blocking 违规」的比较单元钉为 `scan-confirmation-gates.py --json` 的 gate 集合差与 `violations`（verdict=auto_execute）集合差均无新增；但其唯一 `[green]` 认领任务 T034 只运行 `--summary` 并确认计数 30 blocking gates / 0 violations unchanged，基线记录 T001 同样只采 `--summary` 30/0；tasks.md 全文无 `--json`。计数相等不能证明集合差为空（一个 gate 被移除同时新增另一个 gate 可保持 30/0 而违反对比单元），故 C-406 的指定判据在任务中无执行者。
- **evidence**:
  - C-406 (`scope-and-containment.contract.md:16`): “…比较单元为 `--json` 的 gate 集合差与 `violations`（verdict=auto_execute）集合差均无新增，且不引入非破坏性阻塞确认。”
  - T034 (`tasks.md:274`): “run `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` and confirm 30 blocking gates / 0 violations unchanged …”；T001 (`:179`): “…`scan-confirmation-gates.py --summary` 30 blocking gates / 0 violations…”；DoD-5 (`:24`): “确认门控扫描基线 30/0 不变”。
  - 可复算：`grep -c -- '--json' tasks.md` = 0（`--json` 仅出现在 `scope-and-containment.contract.md:16`）；`grep -c -- '--summary' tasks.md` = 3（`:159` premise、`:179`、`:274`）。
- **propagation_surface**: T034/T001 → `test-evidence/zero-new-mechanism.txt` → `verification.md` SC-008 证据与 Completion Gate

### r4-a3-F015 (new in round 4)

- **id**: r4-a3-F015
- **severity**: MEDIUM
- **category**: ambiguity / underspecification (gate predicate edge case)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:11` (C-301); `.specify/specs/128-requirements-sc-acceptance/tasks.md:237` (T019), `:238` (T020), `:192` (T005), `:244` (T026)
- **statement**: C-301 把 requirements 场景定位判据写成“匹配 `US(\d+)\s*场景\s*\d+`（可含编号区间）且每个 `US<n>` 在 `requirements.md` 中存在对应 `### User Story <n>` 标题”，但正则只捕获单个整数、未定义“编号区间”语法；该括注在域内仅出现于 C-301，T019/T020/T005/T026 均只复述正则而丢掉括注，门禁 fixture 矩阵（T005 的 9 对）也无区间用例。对区间或跨 story 形态（如 `US1 场景 1-3`、`US1-US2 场景 1`）判据不可判定：子串搜索接受任意尾缀、锚定匹配拒绝，且单个捕获组无法枚举“每个 US<n>”的多 US 记号。判决因此依赖实现自选读法。
- **evidence**:
  - C-301 (`sc-acceptance-coverage-gate.contract.md:11`): “(i) requirements 场景定位——匹配 `US(\d+)\s*场景\s*\d+`（可含编号区间）且每个 `US<n>` 在 `requirements.md` 中存在对应 `### User Story <n>` 标题…”。
  - T019 (`tasks.md:237`) / T020 (`:238`): “matching `US(\d+)\s*场景\s*\d+` with each `US<n>` resolving to a `### User Story <n>` heading” — 无区间语法与匹配方式说明；T005 (`:192`) / T026 (`:244`) 无区间 fixture/断言。
  - 可复算：`grep -c '编号区间' contracts/*.md tasks.md` → `sc-acceptance-coverage-gate.contract.md` = 1（`:11`），其余 3 契约与 tasks.md = 0。
- **propagation_surface**: coverage semantics owner 节 → `pre-analyze-check.py` 的 plan 阶段判定分支 → `tests/contract/test_sc_acceptance_gate_contract.py`（C-301/C-307）

## Round-3 residue disposition (r3-a3-findings.md, 13 findings)

| Round-3 id | Round-3 severity | Disposition | Reason / current evidence |
|---|---|---|---|
| r3-a3-F001 | MEDIUM | **deferred** | Unchanged; `门禁判决\|plan 阶段证据` in-domain grep hits only contract `:15`; repair-r3 touched only C-405 `:15` + tasks `:31/:179/:302` → re-reported r4-a3-F001. |
| r3-a3-F002 | MEDIUM | **deferred** | Unchanged; blockedBy graph and prose lines `:318/:319/:321` untouched by repair-r3; closure gaps recomputed identical → re-reported r4-a3-F002. |
| r3-a3-F003 | MEDIUM | **deferred** | Unchanged; C-405 `test_expression_gates_doc.py` pin sentence untouched; only `:31/:302` run lists; no EAS row/owner → re-reported r4-a3-F003. |
| r3-a3-F004 | MEDIUM | **deferred** | Unchanged; C-303 `:13` / T021 `:239` open literal set and T005/T026 missing assertions persist → re-reported r4-a3-F004. |
| r3-a3-F005 | MEDIUM | **deferred** | Unchanged; GATE-4 `:34` still gates SC-001..SC-003 + smoke vs constitution `:325` every-SC status → re-reported r4-a3-F005. |
| r3-a3-F006 | LOW | **deferred** | Unchanged; C-401 `:11/:26` vs T002 `:180/:347` verbatim-check filename split persists → re-reported r4-a3-F006. |
| r3-a3-F007 | LOW | **deferred** | Unchanged; 3 clause→green-task FR omissions (C-102/T008, C-204/T015, C-109/T031) persist → re-reported r4-a3-F007. |
| r3-a3-F008 | LOW | **deferred** | Unchanged; STR marker syntax unspecified in C-101/C-103/T008 → re-reported r4-a3-F008. |
| r3-a3-F009 | LOW | **deferred** | Unchanged; C-102 `:12` vs C-101/T008 guidance-content boundary undecidable → re-reported r4-a3-F009. |
| r3-a3-F010 | LOW | **deferred** | Unchanged; rows 15/19 (`:57`,`:61`) Owning lists still omit T025 → re-reported r4-a3-F010. |
| r3-a3-F011 | LOW | **deferred** | Unchanged; T044 `:304` still lacks 承载 → re-reported r4-a3-F011. |
| r3-a3-F012 | MEDIUM | **deferred** | Unchanged; {T027..T030} still absent from closure(T041..T045); T030 zero referrers → re-reported r4-a3-F012. |
| r3-a3-F013 | LOW | **deferred** | Unchanged; row 78 (`:120`) Owning still over-includes T012/T040/T044 → re-reported r4-a3-F013. |

Residue counts: **fixed = 0 · deferred = 13 · rejected = 0** (all 13 Round-3 in-domain findings dispositioned).

## Round-4 repair re-verification readings (recomputable, in-domain)

### repair-r3 re-verification (in-domain touched loci = C-405 baseline referent / owner pointer + tasks GATE-1/T001/T042 pointers)
- **C-405 current text** (`scope-and-containment.contract.md:15`): “…定向套件相对冻结基线（基线参照物与 owner 指针见 FR-019：implement 起点 `baseline` 槽位全量运行捕获的全量基线 `<spec-dir>/baseline-failed.txt`，owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2）失败名差 `comm -13` MUST 为空。”
- **Consistency with C-404 / C-406 / C-408 / C-409**: C-404 (`:14`) keeps feature-base-commit `3152eaa216f281b881e5df14ca68180fac3e142c` zero-drift state + pair-level drift set diff; C-406 (`:16`) keeps the same commit's 30/0 scan readings + gate/violations set diffs; C-408 (`:18`) and C-409 (`:19`) keep the same commit as change-set baseline referent. C-405's object is the implement-entry `baseline`-slot full-suite-run captured full baseline `<spec-dir>/baseline-failed.txt` (different object from mirror drift / scanner / change set), now naming referent + comparison unit (`comm -13` failure names) + owner pointer — no mutually exclusive criteria on a shared object.
- **Consistency with tasks.md**: GATE-1 (`:31`), T001 (`:179`), T042 (`:302`) all split the owners identically — baseline path / baseline-slot full-suite scope / comparison form → `skills/external/sdd-loop-driver/references/efficiency-model.md` §2; `--names-out` capture run form → `.specify/skills/internal/implement-feature/SKILL.md` § Test runs. Recomputable: `grep -n "implement-feature\|efficiency-model" contracts/*.md tasks.md` → `scope-and-containment.contract.md:15` + `tasks.md:31,179,302` only (no stale pointer naming implement-feature as baseline-path owner remains). DoD-4 (`:23`) and Notes (`:389`) keep name-level `comm -13` wording with no conflicting owner claim.
- **No new discrepancy introduced**: repair-r3 did not touch the other 3 contract files or other tasks.md blocks; C-405 FR tag `(FR-019)` and traceability row unchanged; 34/34 green claims intact. The `test_expression_gates_doc.py` pin sentence in C-405 was not touched → r4-a3-F003 persists; none of the 13 Round-3 in-domain findings were fixed by repair-r3.

### Clause / coverage accounting (round-4 full recomputation)
| Check | Reading |
|---|---|
| Contract files / clauses | 4 files / 34 clauses (`C-101..109`=9, `C-201..206`=6, `C-301..309`=9, `C-401..410`=10), each defined once; numbering complete; no dangling `C-NNN` |
| Clause FR / header FR / traceability FR | all 4 contracts: three unions equal; overall union = 22 FRs (FR-001…FR-022); scope-and-containment traceability grouped rows (C-407+C-409, C-408+C-410) reconcile by union |
| `[green]` claims in tasks.md | 34/34 clauses claimed exactly once; per-contract clause order non-decreasing; zero unknown/duplicate claims |
| Tasks / phases | 45 rows `T001..T045` sequential; 9 phases; `[P]` = T001, T002, T003–T006, T039, T040 (write-disjoint) |
| blockedBy graph | all refs resolve to earlier tasks; no cycles; T007 blockedBy T003–T006; every T008+ closure contains T007; Tests Mode ON (`:10`) |
| Closure gaps | closure(T029..T041) ∩ US2 = ∅; {T027..T030} ∩ closure(T041..T045) = ∅ (T030 zero referrers); closure(T031)/closure(T032) ∌ T026; closure(T039)/closure(T040) ∌ US6 chain; closure(T040) ∌ {T031,T032} → F002/F012 |
| FR / SC / task claims | 22/22 FR claimed by ≥1 task 承载; 10/10 SC claimed; only T044 has no 承载 → F011 |
| EAS table | rows 1–78 = 77 members (expected-artifact 73 + affected-pinned-test 4) + row 78 evidence-sink class; 26 new fixtures (rows 39–64); 4 pinned tests (rows 72–75); 7 compat fixtures (rows 65–71); all T001–T045 in ≥1 owning list; rows 15/19 omit T025 → F010; row 78 over-includes T012/T040/T044 → F013 |
| GATE-1 vs T042 | identical 17-path command in both (`:31`, `:302`); T043 smoke = 4 new contract modules (`:303`) |
| C-405 pin owners | PLAN_H2_SEQUENCE→T033 (`:114`,`:273`); REQUIREMENTS_CHECKS/docstring→T009/T033 (`:115`,`:273`); test_checker_form 053 exemption→T033 (`:116`,`:273`); G-req-clarity→T009 (`:64`,`:205`); `test_expression_gates_doc.py` → no edit owner, only `:31`/`:302` run lists → F003 |
| C-406 comparison unit | `--json` only in C-406 (`:16`); tasks.md `--json` count = 0; tasks use `--summary` (`:159` premise, `:179` T001, `:274` T034) → F014 |
| C-301 range wording | `编号区间` only in C-301 (`:11`); tasks.md count = 0; T005/T019/T020/T026 restate regex only → F015 |
| Clause→green-task FR claims | 3 subset omissions (C-102/T008 FR-018; C-204/T015 FR-010; C-109/T031 FR-007) → F007 |

### Constitution alignment (v1.23.0)
- No explicit constitution MUST conflict introduced by repair-r3; one gate-completeness gap carried as r4-a3-F005 (GATE-4 `tasks.md:34` vs Principle VII `.specify/constitution.md:325`).
- Positive checks: Principle IV Test-First (`:281`; Tests Mode ON; T003–T006 before T007; T008+ closure contains T007); Principle VII Pre-Status-Flip (`:325`; GATE-3 `:33` zero open tasks; GATE-4 `:34` final-path SC + smoke; gap noted); Principle XIV OSOT (`:387`; C-403 single definition point = 1; pointer-not-copy; C-405 owner pointer); Principle XVI Fast Fail (`:433`; T044 stop-and-name failing gate); Principle XXV Commission Fidelity (`:666`; C-401 verbatim Input + T002; path drift r4-a3-F006); Principle XXVI Gitignore (`:679`; C-407; T032 sanctioned `.specify/.tmp/` root); Principles IX/XXI (zero new mechanism C-406; no new functional script); Closed-Set Claims (C-405 baseline referent named; C-409 five elements; C-408 baseline full hash `3152eaa216f281b881e5df14ca68180fac3e142c`).

## Cross-domain pointers (NOT judged here — outside the read domain)
- `requirements.md` / `plan.md` / `data-model.md` / `research.md` / `quickstart.md` / `feature-ref.md` contents: FR-009 file/line list, FR-019 baseline wording, SC-001..SC-010 definitions and `**Path**` markers, user story headings, plan EAS 77 members, Mirror Obligations 10+1 rows, Fact Impact Sweep, baseline commit `3152eaa21…`, commit range `297151456..29636b966`.
- Out-of-domain anchors cited by tasks: template line 138, SKILL line 119, guidelines 22/33/44 + 134–150, docs 39/70, pin baselines (LABELS lines 79–80, `PLAN_H2_SEQUENCE` 11 entries, `REQUIREMENTS_CHECKS` 6, exemption pins, `SC-001` inline fixture line 504), declared-class corpus census 49/49 vs 48/48, `sync-mirrors.py` `MIRROR_PAIRS` six pairs, `shared/` owner docs, `checklists/requirements.md`, feature carriers, `efficiency-model.md` §2 and `implement-feature/SKILL.md` § Test runs contents.

## Metrics
- Referenced totals: 22 FR · 10 SC · 34 contract clauses · 45 tasks · 9 phases
- Clause coverage (green claims): 34/34 = 100% · FR task coverage: 22/22 = 100% · SC task references: 10/10 = 100%
- Findings by category: coverage-gap 6 (F001, F003, F005, F010, F011, F014) · inconsistency 5 (F002, F006, F007, F012, F013) · ambiguity 4 (F004, F008, F009, F015) · duplication 0 · underspecification 0 standalone (F004/F015 also underspecification; F005 also constitution-alignment)
- Severity totals: CRITICAL 0 / HIGH 0 / MEDIUM 8 / LOW 7 (total 15; 13 carried + 2 new)
- Round-3 residue disposition: fixed 0 / deferred 13 / rejected 0
