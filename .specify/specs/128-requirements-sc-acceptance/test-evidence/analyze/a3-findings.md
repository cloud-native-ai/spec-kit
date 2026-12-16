# analyze-a3 findings — 128-requirements-sc-acceptance (round 1)

- Line: `128-requirements-sc-acceptance` · Run: `r20261216T075252Z-128a` · Package: `analyze-a3`
- Read domain: `.specify/specs/128-requirements-sc-acceptance/contracts/` (4 files) · `tasks.md` · `.specify/constitution.md`
- 口径 owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Layer: detector output only (this package is an analysis package, not a validator; C/H validation wave is separate)
- Fast-fail anomaly line: `未发现异常`（无就地修复；全包只读，唯一写面为本文件）

## Findings (11 total: C=0 / H=2 / M=5 / L=4)

### a3-F001

- **id**: a3-F001
- **severity**: HIGH
- **category**: inconsistency (cross-clause contradiction, F pass)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md:15` (C-205) vs `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:18` (C-408); `.specify/specs/128-requirements-sc-acceptance/tasks.md:223` (T016), `:254`, `:259` (T030), `:287` (T036)
- **statement**: 两条条款对同一对象（既有 owner 正文）施加互斥判据：C-205 把指定消费面行的既有文本改写定为“唯一改写面”并要求消除旧句（改为类作用域措辞或指针）；C-408 对既有 owner 正文只允许“指定新增节/指针加法”，禁止改写；T030/T036 审计按 C-408 的窄例外断言“byte-unchanged except designated added sections/pointers”，与 T016 的既有行改写直接冲突。
- **evidence**:
  - C-205 (`tech-agnostic-exception.contract.md:15`): “FR-022/SC-009 所称「既有 owner 正文不改写」以本条款指定的消费面行为唯一改写面——改写范围逐行限于 FR-009 列出的文件与行……`shared/guidelines/requirements-guidelines.md` 的 checklist 三条与 Quick Rules / For AI Generation / Success Criteria Guidelines、`docs/reference/commands/requirements.md` 的对应行 MUST 改为类作用域措辞或指向 owner 例外节的指针；不得保留「所有 SC 必须无技术细节」的无条件矛盾句”。
  - C-408 (`scope-and-containment.contract.md:18`): “既有 spec 目录、既有 owner 正文（除指定新增节/指针加法）与仓内既有脏文件 MUST NOT 改写”。
  - T016 (`tasks.md:223`): “rewriting to class-scoped wording plus owner pointer … `shared/guidelines/requirements-guidelines.md` checklist three lines (22 / 33 / 44) and Quick Rules / For AI Generation / Success Criteria Guidelines (lines 134-150)”。
  - T030 (`tasks.md:259`): “existing owner body is byte-unchanged except designated added sections/pointers”；T036 (`tasks.md:287`): “existing owner body (beyond designated added sections/pointers) … untouched”；Goal (`tasks.md:254`): “既有 owner 正文（除指定新增节/指针）零改写”。
  - 可复算：比较 C-205 的允准改写行集合（FR-009 列出的文件与行，T016 点名 checklist 3 行 + 134-150 + 其他消费面行）与 C-408/T030/T036 的允许变更集合（仅新增节 ∪ 指针加法）；两集合对既有行改写互斥。
- **propagation_surface**: tasks.md T016 与 T030/T036 的 scope-closure 审计 → implement（SC-007/SC-009 变更集归类）

### a3-F002

- **id**: a3-F002
- **severity**: HIGH
- **category**: underspecification / coverage-gap
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:11` (C-301), `:12` (C-302), `:17` (C-307); `.specify/specs/128-requirements-sc-acceptance/tasks.md:192` (T005), `:238` (T020), `:244` (T026)
- **statement**: C-301 定义来源 (b) 的有效性包含“场景单元非空并指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then）”，但“有效验收场景/场景定位”无可判定定义，且该条件在 C-302 的失败枚举、C-307 的测试矩阵、T005 的 9 组 fixture 与 T020 的行有效性谓词中全部缺席——T020 把有效行降格为“非空 scenario 单元 + 非空 verification/evidence 单元”，实现按 T020 落地会在“scenario 单元非空但不指向任何验收场景”的行上判绿，违背 C-301。
- **evidence**:
  - C-301 (`sc-acceptance-coverage-gate.contract.md:11`): “来源 (b) plan 覆盖表中该 SC 至少一行且场景单元非空并指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then）”；同句要求“判决 MUST 确定性、可复跑、无网络、无模型判断”。
  - C-302 (`:12`) 失败枚举仅含“SC 缺链接、引用未定义 SC、场景单元为空、验证路径/证据单元为空”，无“未指向有效验收场景”。
  - C-307 (`:17`) 矩阵 (a)-(f) 与附项（仅散文、重复行、无 SC）无该失败类。
  - T020 (`tasks.md:238`): “a row is valid only for a defined SC with a non-empty scenario cell and a non-empty verification/evidence cell (blank cell set `""`, `-`, `--`, `—`, `–`)” — 无场景指向/有效性检查。
  - T005 (`tasks.md:192`) fixture 列表：covered-source-b / covered-source-a / missing-sc / unknown-sc / empty-scenario / empty-evidence / duplicate-invalid / prose-only / no-sc（无 invalid-scenario-pointer 例）；T026 (`tasks.md:244`) 验证清单同样无该例。
- **propagation_surface**: tasks.md T020/T005/T026 → `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 的 `sc-acceptance-coverage` 检查 + `tests/contract/test_sc_acceptance_gate_contract.py` + fixture 矩阵 → SC-003

### a3-F003

- **id**: a3-F003
- **severity**: MEDIUM
- **category**: coverage-gap (contract clause component unclaimed)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:15` (C-305); `.specify/specs/128-requirements-sc-acceptance/tasks.md:241` (T023)
- **statement**: C-305 末句“plan 阶段证据 MUST 记录门禁判决”在 tasks.md 中无认领者：C-305 的唯一 `[green]` 任务 T023 只覆盖 skill Step 5 文本要求与 § Phase 1 零改动，未要求或验证任何 plan 阶段证据文件记录门禁判决。
- **evidence**:
  - C-305 (`sc-acceptance-coverage-gate.contract.md:15`): “……MUST NOT 修改 § Phase 1 段落（相邻点 1 零改动）；plan 阶段证据 MUST 记录门禁判决。”
  - T023 (`tasks.md:241`): “Update `skills/internal/create-plan/SKILL.md` Step 5 finalization checklist: require filling `## Success Criteria Acceptance Coverage` and running `pre-analyze-check.py --stage plan` before finalization and reporting the reading; the edit MUST land in the existing Step 5 finalization text and MUST NOT modify the `§ Phase 1` paragraphs … [green: contracts/sc-acceptance-coverage-gate.contract.md#C-305]”。
  - 可复算：`grep -n "plan 阶段证据\|门禁判决" tasks.md` 无任务命中（T038 仅校验 plan 阶段 commit 范围，不记录门禁判决）。
- **propagation_surface**: tasks.md T023 → `skills/internal/create-plan/SKILL.md` 与 plan 阶段证据/门禁读数落盘 → implement

### a3-F004

- **id**: a3-F004
- **severity**: MEDIUM
- **category**: inconsistency (dependency graph vs prose; task-ordering)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:318` (US4 依赖行), `:319` (US5 依赖行), `:321` (Polish 依赖行) vs `:258` (T029), `:259` (T030), `:272` (T032), `:286` (T035), `:287` (T036), `:299` (T039), `:300` (T040), `:301` (T041), `:302` (T042)
- **statement**: 依赖图遗漏 US2（T015–T018）作为下游审计/验证任务的前置：US4 依赖行声称“依赖 US3 与 US2 的 owner 编辑完成”，但括号只列 US3 任务（T022、T024、T028），T029/T030 的 blockedBy 均不含 T015–T018（T030 还要审计 US2 产出的 exception 定义点）；T032/T035/T036/T037/T038/T041/T039/T040 的 blockedBy 闭包同样不含 T015–T018，仅 T042 含 T018。另 US5 行称依赖 T026，但 T031/T032 的 blockedBy 不含 T026；Polish 行称依赖全部故事终态，但 T039/T040 的 blockedBy 不含 US6 链 T035–T038。
- **evidence**:
  - `tasks.md:318`: “**US4 (Phase 6)**: 依赖 US3 与 US2 的 owner 编辑完成（T022、T024、T028）；两种只读审计”（T022/T024/T028 均为 US3 任务；US2 owner 编辑任务为 T015/T016）。
  - `tasks.md:259`: “T030 [US4] [blockedBy: T022,T024,T029] … for each new rule definition point (three-section contract + exception -> `shared/guidelines/requirements-guidelines.md` …”。
  - `tasks.md:272` T032 blockedBy `T025,T031`；`:286` T035 blockedBy `T034`；`:287` T036 blockedBy `T032,T033,T035`；`:301` T041 blockedBy `T032,T033,T034,T037`；`:299` T039 blockedBy `T032,T033`；`:300` T040 blockedBy `T034`；`:302` T042 blockedBy 含 `T018`（只有它显式等待 US2）。
  - `tasks.md:319`: “**US5 (Phase 7)**: 依赖 US1/US3 的实现与配置（T014、T020、T024、T026）……” vs `:271` T031 blockedBy `T014,T020,T024`（缺 T026）、`:272` T032 blockedBy `T025,T031`（缺 T026）。
  - `tasks.md:321`: “**Polish (Phase 9)**: 依赖全部故事完成后的终态” vs `:299`/`:300` blockedBy 不含 T035–T038。
  - 可复算：对每个任务做 blockedBy 传递闭包，检查是否含 `{T015,T016,T017}`（US2）；结果 T029/T030/T032/T035/T036/T037/T038/T039/T040/T041 均为否，T042/T043 为是。
- **propagation_surface**: tasks.md 执行顺序图（T029/T030/T032/T035/T036/T041/T039/T040）→ implement/验证任务调度与审计有效性

### a3-F005

- **id**: a3-F005
- **severity**: MEDIUM
- **category**: coverage-gap (pinned test re-pin owner missing)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:15` (C-405); `.specify/specs/128-requirements-sc-acceptance/tasks.md:114-117` (Plan-Derived Coverage 行 72–75), `:273` (T033), `:31` (GATE-1), `:302` (T042)
- **statement**: C-405 把 `test_expression_gates_doc.py` 的“检查项数动态断言”列入“因改变而失效的既有 pin MUST 同趟重钉”的清单，但 tasks.md 中没有任何 EAS 行或任务拥有对 `tests/contract/test_expression_gates_doc.py` 的编辑：该文件仅出现在 GATE-1 与 T042 的运行清单里；受影响 pin 的 4 个 affected-pinned-test 行（72–75）与 T033 的重钉范围均不含它。
- **evidence**:
  - C-405 (`scope-and-containment.contract.md:15`): “因模板/指引/校验器/门禁改变而失效的既有 pin MUST 同趟重钉并保持断言强度不回退：`PLAN_H2_SEQUENCE`、`REQUIREMENTS_CHECKS` 与 docstring 枚举、`test_checker_form.py` 的 053 标签豁免集、`test_expression_gates_doc.py` 的检查项数动态断言、`shared/workflow/expression-gates.md` 的 `G-req-clarity` 行”。
  - `tasks.md:114-117` 行 72–75 仅列 4 个文件：`test_expected_artifact_set_contract.py` / `test_requirements_checker.py` / `test_checker_form.py` / `test_expression_gate_wiring.py`；`:273` T033 重钉描述同样仅覆盖这 4 个中的 3 个（第 4 个归 T027）并声明 expression_gate_wiring 为 read-only。
  - 可复算：`grep -n "test_expression_gates_doc" tasks.md` 仅命中 `:31`（GATE-1 运行清单）与 `:302`（T042 运行清单），无编辑/重钉任务行。
- **propagation_surface**: `tests/contract/test_expression_gates_doc.py` 的重钉归属 → GATE-1/T042 受影响套件与范围闭合（C-405/C-408）

### a3-F006

- **id**: a3-F006
- **severity**: MEDIUM
- **category**: ambiguity / underspecification
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md:13` (C-303); `.specify/specs/128-requirements-sc-acceptance/tasks.md:239` (T021), `:192` (T005), `:244` (T026)
- **statement**: C-303 的禁用字面量判据为开放式：“模板文本 MUST NOT 携带 owner 导出的 distinctive domain literal（`in-scope` / `verified` / `resolved` 等）”。“等”使集合无边界，“owner 导出”未点名 owner 文档/章节；T021 照抄 `etc.`，而 T005/T026 的断言清单没有任何一条断言该禁用字面量规则，判据不可机械判定。
- **evidence**:
  - C-303 (`sc-acceptance-coverage-gate.contract.md:13`): “模板文本 MUST NOT 携带 owner 导出的 distinctive domain literal（`in-scope` / `verified` / `resolved` 等）”。
  - T021 (`tasks.md:239`): “template text carries no owner-exported distinctive domain literal (`in-scope` / `verified` / `resolved` etc.)”。
  - T005 (`tasks.md:192`) 断言枚举为“template section/columns/position assertions against `templates/plan-template.md` (read-only) …”，无禁用字面量缺失断言；T026 (`tasks.md:244`) 验证清单同样无。
  - 可复算：`grep -n "distinctive domain literal" contracts/*.md tasks.md` 只命中 C-303 与 T021 描述句，无测试/验证断言条目。
- **propagation_surface**: `templates/plan-template.md` 文本与 T005/T026 模板断言 → contract test module 实现

### a3-F007

- **id**: a3-F007
- **severity**: MEDIUM
- **category**: constitution-alignment / coverage-gap (quality gate incompleteness)
- **artifact**: `.specify/constitution.md:325` (Principle VII Pre-Status-Flip Gate); `.specify/specs/128-requirements-sc-acceptance/tasks.md:34` (GATE-4), `:303` (T043), `:304-305` (T044/T045)
- **statement**: 宪法 Principle VII 的 Pre-Status-Flip Gate 要求“a status line for every Success Criterion in `verification.md`”，但 GATE-4 的检查只断言 `**Path**` 为 `final` 的三项（SC-001 / SC-002 / SC-003）有 `SC-NNN_status=pass`，未断言其余 7 条 SC-004…SC-010 的状态行存在；T043 虽要求写全 10 块，但 Completion Gate 不会在 SC-004…SC-010 状态行缺失时判失败，T045 仍将按 closure reading 翻转 feature 状态。宪法义务见于任务文本而门禁读数不覆盖它。
- **evidence**:
  - `.specify/constitution.md:325`: “**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`”。
  - `tasks.md:34` GATE-4 check: “every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` … are all present”。
  - `tasks.md:303` T043 要求“write one `SC-NNN_<field>=<value>` block per SC-001…SC-010”；`:34` 的检查命令只查 3 条 final 路径；`:304` T044 仅运行 GATE-1…GATE-5。
  - 可复算：比对 GATE-4 判据中的 SC 集合（`{SC-001,SC-002,SC-003}`）与 T043 的集合（`SC-001…SC-010`），差集 = 7 条且无门禁判据覆盖。
- **propagation_surface**: tasks.md GATE-4 → `verification.md` 的 SC-004…SC-010 状态行 → Feature 状态翻转（T045）

### a3-F008

- **id**: a3-F008
- **severity**: LOW
- **category**: inconsistency (evidence path name drift)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md:11` (C-401), `:26` (traceability); `.specify/specs/128-requirements-sc-acceptance/tasks.md:180` (T002)
- **statement**: C-401 指定逐字符比对证据落 `test-evidence/verbatim-check.txt`（traceability 同），而 C-401 的唯一 `[green]` 认领任务 T002 把实现阶段的比对记录写到 `test-evidence/verbatim-check-implement.txt`；没有任何任务写明更新/沿用 C-401 点名的 `verbatim-check.txt`，评审按 contract traceability 找证据会得到与任务写点不同的文件名。
- **evidence**:
  - C-401 (`scope-and-containment.contract.md:11`): “逐字符比对证据落 `test-evidence/verbatim-check.txt`”；traceability (`:26`): “`test-evidence/verbatim-check.txt` 逐字符比对”。
  - T002 (`tasks.md:180`): “record the character-level comparison in `.specify/specs/128-requirements-sc-acceptance/test-evidence/verbatim-check-implement.txt` … [green: contracts/scope-and-containment.contract.md#C-401]”。
  - 可复算：`grep -n "verbatim-check" contracts/*.md tasks.md` → C-401 只出现 `verbatim-check.txt`；T002 只出现 `verbatim-check-implement.txt`。
- **propagation_surface**: tasks.md T002 证据落点 / SC-006 证据指针 → verification.md（T043 引用 SC-006 evidence pointer）

### a3-F009

- **id**: a3-F009
- **severity**: LOW
- **category**: inconsistency (clause→task FR claim drift)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:12` (C-102), `:19` (C-109); `.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md:14` (C-204); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008), `:222` (T015), `:271` (T031)
- **statement**: 3 条条款的 FR 集合与认领其绿点的任务“承载 FR”声明不一致（子集缺项）：C-102 含 FR-018，T008 未载；C-204 含 FR-010，T015 未载；C-109 含 FR-007，T031 未载。FR 层面三者在别处均有任务承载（FR-018→T013/T017/T025/T032；FR-010→T004/T007/T018；FR-007→T003/T007/T009/T014/T033/T042），但 clause→green-task 的认领链在文本上不闭合。
- **evidence**:
  - C-102 (`requirements-template-sections.contract.md:12`): `(FR-002, FR-018)`；T008 (`tasks.md:204`): “承载 FR-002、FR-003、FR-004、FR-005，[green: contracts/requirements-template-sections.contract.md#C-101] [green: …#C-102]” → 缺 FR-018。
  - C-204 (`tech-agnostic-exception.contract.md:14`): `(FR-008, FR-010)`；T015 (`tasks.md:222`): “承载 FR-008、FR-017，[green: …#C-201] … #C-204” → 缺 FR-010。
  - C-109 (`requirements-template-sections.contract.md:19`): `(FR-003, FR-007, FR-022)`；T031 (`tasks.md:271`): “承载 FR-003、FR-022、SC-010，[green: contracts/requirements-template-sections.contract.md#C-109]” → 缺 FR-007。
  - 可复算：解析 34 条条款括号内 FR 集合与各 `[green]` 任务“承载 …”FR 集合求差，仅此 3 处非空。
- **propagation_surface**: contracts↔tasks FR 可追溯性（FR-018/FR-010/FR-007 的认领声明）→ report metrics / traceability review

### a3-F010

- **id**: a3-F010
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:11` (C-101), `:13` (C-103); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008), `:190` (T003)
- **statement**: 三节的 `[[STR-001]]`/`[[STR-002]]`/`[[STR-003]]` 标识语法的落点未钉：C-101 说“具名二级标题 `[[STR-001]]`、…”，C-103 以“标题文本以 `Assumptions` 开头”作为识别条件；两规则并存的唯一兼容形态要求 marker 位于 heading 文本之后（或在注释内），但契约未写明 marker 在 heading 内还是紧邻注释、是否计入标题文本；T008 只用括号暗示 `## Assumptions`（[[STR-001]]），T003 要断言 STR 顺序但需 test 作者自行选定形态。
- **evidence**:
  - C-101 (`requirements-template-sections.contract.md:11`): “新增三个具名二级标题 `[[STR-001]]`、`[[STR-002]]`、`[[STR-003]]`”。
  - C-103 (`:13`): “MUST 携带 `[[STR-001]]` 章节（H2 或 H3，标题文本以 `Assumptions` 开头）”。
  - T008 (`tasks.md:204`): “insert `## Assumptions` ([[STR-001]]), `## Open Questions` ([[STR-002]]), `## Architecture` ([[STR-003]])”；T003 (`tasks.md:190`): “template carries the three sections between `## Success Criteria` and `## Shared Strings` in order STR-001 / STR-002 / STR-003”。
  - 可复算：契约与任务全文未出现 marker 语法定义（heading 内后缀 vs HTML 注释/独立行）。
- **propagation_surface**: `templates/requirements-template.md` 三节标题形态 → `tests/contract/test_requirements_sections_contract.py` 断言

### a3-F011

- **id**: a3-F011
- **severity**: LOW
- **category**: ambiguity (undecidable negative criterion)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md:11` (C-101), `:12` (C-102); `.specify/specs/128-requirements-sc-acceptance/tasks.md:204` (T008)
- **statement**: C-102 禁止新增指引注释含“判据表或 how-to-decide 文字”，而 C-101/T008 同时要求在紧邻指引中写明“地位/条目形态/关系”，T008 还点名写入断言式语句（“Assumptions: at least one non-empty item or explicit `None`”、“Architecture … MUST NOT define or duplicate FR/SC, detailed design belongs to plan”）。可允许的“条目形态”与禁止的“how-to-decide 文字/判据表”之间没有可操作边界，且 C-102 引用的 `test_flow_class_spec_declaration.py` 断言不在本域内给出判据。
- **evidence**:
  - C-102 (`requirements-template-sections.contract.md:12`): “新增指引注释 MUST NOT 含判据表或 how-to-decide 文字（保留 `tests/contract/test_flow_class_spec_declaration.py` 的模板无判据断言）”。
  - C-101 (`:11`): “每节 MUST 紧邻一条作者指引注释，写明本节地位（必填/可选）、条目形态及与既有章节的关系”。
  - T008 (`tasks.md:204`): guidance comment 内容清单含 “Assumptions: at least one non-empty item or explicit `None`”、“… MUST NOT define or duplicate FR/SC, detailed design belongs to plan”、“guidance comments contain no criteria table or how-to-decide wording”。
  - 可复算：C-102 与 T008 并列引用；“判据表/how-to-decide”无枚举或判定测试形态说明。
- **propagation_surface**: `templates/requirements-template.md` 指引注释 → T003/T008 与既有 `test_flow_class_spec_declaration.py` 断言

## Coverage Summary (in-domain, recomputable)

| Check | Reading |
|---|---|
| Contract files / clauses | 4 files / 34 clauses (`C-101..C-109`=9, `C-201..C-206`=6, `C-301..C-309`=9, `C-401..C-410`=10), each defined exactly once; no dangling `C-NNN` reference in read domain |
| Clause FR headers vs clause tags vs traceability table | All 4 contracts: header FR union == clause FR union == traceability FR rows (22 FRs overall; FR-001…FR-022 each appear in ≥1 contract) |
| `[green]` claims in tasks.md | 34/34 clauses claimed exactly once (clause order per contract non-decreasing); the 35th grep hit is the Format example `[green: contracts/<file>#<C-NNN>]` (tasks.md:127) |
| Tasks / phases | 45 task rows `T001..T045`, 9 phases; per-phase counts 2/5/7/4/10/2/4/4/7 (max 10 ≤ 16); 4 `[P]` pairs/groups with disjoint write targets (T001–T002, T003–T006, T039–T040) |
| Task ID references | All `TNNN` refs resolve to defined tasks; all `blockedBy` deps resolve and point to earlier tasks; no cycles |
| FR / SC coverage | 22/22 FR claimed by ≥1 task 承载; 10/10 SC mentioned by ≥1 task (SC-001…SC-010) |
| New fixtures / pinned tests / compat fixtures | 26 new fixtures (6 sections + 18 gate pairs + 2 class samples), 4 affected pinned tests, 7 existing fixture updates — counts agree across DoD-4/tasks/EAS rows 35–75 |
| EAS table consistency | Rows 1–77 = 77 EAS members (category sum: expected-artifact 73 = 13+58+2, pinned-test 4), row 78 = evidence-sink class (not EAS member); row owning tasks all defined; Fact Impact Sweep sentence maps 4 tests + 7 fixtures to T012/T027/T033 |
| GATE-1 vs T042 command parity | Same 17 test paths in both; GATE-5 awk/grep conditions syntactically self-consistent |
| Cited commit hashes | `3152eaa216f281b881e5df14ca68180fac3e142c`, `6b04258ce`, `297151456`, `29636b966` all exist in git object store |
| Contract line-anchor spot-check (in-domain) | C-402 `skills/internal/analyze-artifacts/SKILL.md` line 43 = Re-check scope bullet (one-hop neighbors) — matches |

## Constitution Alignment (v1.23.0, 26 principles)

- No explicit constitution MUST violation found in the read domain; one gate-completeness gap recorded as **a3-F007** (GATE-4 omits the all-SC status-line check of Principle VII line 325).
- Positive alignments checked: Principle IV Test-First (Tests Mode ON at tasks.md:10; T003–T006 author tests before T007 red run; T007 blocks every content edit T008+ transitively); Principle VII Pre-Status-Flip Gate (GATE-3 zero open tasks, GATE-4 final-path SC + smoke); Principle XIV OSOT (C-403 single definition point count = 1, C-303 pointer-not-copy); Principle XVI Fast Fail (T044 stops and names failing gate; T007 verifies failure reason is missing subject); Principle XXVI Gitignore Discipline (C-407; T032 sanctioned `.specify/.tmp/` temp root; T035/T036 no unignored scratch); Closed-Set Claims (C-409 lists all five elements; C-408 baseline referent full hash); Commission Fidelity (C-401 verbatim Input + T002 re-verify). No Script Interface conflict (no new functional scripts; templates/gates extend existing scripts only; C-406 zero-new-mechanism). Principle IX scope discipline preserved (C-406 zero new mechanism; scanner baseline 30/0).

## Cross-domain pointers (not adjudicated — out of read domain)

- requirements.md / plan.md / data-model.md / research.md / feature-ref.md contents were not read; the following are cross-domain references whose truth is not judged here: FR count 22 and SC count 10; SC-001/2/3 `**Path**`=final markers; plan EAS 77-member split (13/58/4/2), Mirror Obligations 10+1 rows, Fact Impact Sweep 10 facts / 4 tests + 7 fixtures; corpus census 49/49 + requirements baseline 48/48; FR-009 file/line list; template/guideline line numbers cited by T016 (138 / 119 / 22 / 33 / 44 / 134-150 / 39 / 70); `shared/constants/clarify-taxonomy.md` line 95; `skills/internal/manage-constitution/SKILL.md` § Step 4; commit range `297151456..29636b966`; `.specify/features/128-*.md` carrier fields.
- Path-existence spot-checks (metadata only, no file content read): `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` and its source `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` both exist (mirror path shape in EAS row 34 is accurate); `test-evidence/verbatim-check.txt` exists.

## Metrics

- Total requirements (referenced): 22 · Success criteria (referenced): 10 · Contract clauses: 34 · Tasks: 45 · Phases: 9
- Clause coverage (green claims): 34/34 = 100% · FR task coverage: 22/22 = 100% · SC task references: 10/10 = 100%
- Ambiguity findings: 3 (F006, F010, F011) · Inconsistency findings: 3 (F001, F004, F008, F009 → 4 counted incl. F009) · Underspecification: F002 · Coverage-gap: F003, F005, F007 (and F002 shared) · Duplication findings: 0 · Constitution conflicts: 0 explicit (1 aligned gate gap: F007)
- Severity totals: CRITICAL 0 / HIGH 2 / MEDIUM 5 / LOW 4 (total 11)
- Domain size: 6 files (4 contracts + tasks.md + constitution.md), within domain budget (~15 files, ~10 expected findings; 11 emitted).
