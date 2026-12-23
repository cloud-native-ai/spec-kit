# analyze-r2-a3 — 契约 / tasks / 宪法 有界只读分析发现

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-r2-a3`
- read_domain: `.specify/specs/127-deterministic-checklist-gate/contracts/`（5 份）、`.specify/specs/127-deterministic-checklist-gate/tasks.md`、`.specify/constitution.md`
- concurrency: requested=24, effective=1, effective_reason=single-unit
- verifier_layer: not-applicable（分析包，非验证器）
- 读域内机械核验结果：
  - 42 条款 C-01…C-42 连续无缺号、无重复（5 契约内 7/9/7/9/10 条）；每条条款带 FR 注解且与文件头 `**FR 覆盖**` 集合逐一相等；契约内 `C-nn` 交叉引用全部可解析。
  - tasks.md 48 条任务行 T001…T048 全部 `[ ]`；`[green: ...]` 任务行认领 42 条、唯一、无重复/漏认领；每份契约内条款序随行序严格递增；42 认领与 42 条款一一对应。
  - 任务 `承载` 并集覆盖 FR-001…FR-028 共 28/28、SC-001…SC-009 共 9/9；`blockedBy` 目标全部存在、无环、无回指。
  - Tests Mode ON（宪法 IV）与 T003–T005 → T006 红跑 → T007 起实现/内容编辑的先后一致；GATE-1/2/3/5 含可执行判据；GATE-4 见 F017。
  - 宪法版本：tasks.md L10 引 `v1.23.0` 与 constitution.md L758 一致。

## Findings

### r2-a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14`（C-39） vs `.specify/specs/127-deterministic-checklist-gate/tasks.md:90,97,294,385`
- statement: 同一「证据落点类」在契约 C-39 与 tasks.md 中被归入不同的闭合集：C-39 只写 `test-evidence/` 与 `checkpoints/` 两个目录，tasks.md 的计划派生覆盖表 row 50、T042 分类闭集、Format 说明与 Notes 均写 `test-evidence/` + `checkpoints/` + `checklists/` 三个目录。允许差异集（SC-009 / T042）因此不是单值闭集：`checklists/` 下的变更在 tasks.md 侧被放行、在 C-39 侧落在允许集外。
- evidence: C-39 原文「证据落点类（`.specify/specs/127-deterministic-checklist-gate/test-evidence/` 与 `checkpoints/` 下全部文件）」；tasks.md L90「`test-evidence/`、`checkpoints/` 与 `checklists/` 下全部文件」；L294「evidence-sink class (…test-evidence/…, …checkpoints/…, …checklists/…)」；L97「plan PA11 证据落点类为 `test-evidence/` + `checkpoints/` + `checklists/`」；L385 同三目录。`grep -n 'checklists' contracts/*.md` 仅命中 C-03 的目录名，不命中 C-39。
- propagation_surface: T042 scope-closure audit（L294）与 SC-009 包含性声明的允许差异集；实现/验收阶段的范围闭合判定

### r2-a3-F002
- severity: HIGH
- category: coverage_gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:170`（T002） vs `:54-90`（Plan-Derived Coverage）与 `contracts/adjacent-distribution-guard.contract.md:14`（C-39）
- statement: T002 在实现期写出 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`（spec 根目录），但 tasks.md 的 Plan-Derived Coverage 表（行 1–49 汇总 292 成员）没有任何行覆盖该路径，且 C-39 证据落点类与 row 50（test-evidence/、checkpoints/、checklists/）也不含 spec 根下的 `coverage-baseline.txt`。按 T042 的三分分类（EAS 成员 / evidence-sink / violation），该文件只能落 `violation`，与「violation count 0」的 SC-009 断言冲突；若 plan EAS 实际包含该文件，则本表 292 计数漏行（13 standard-spec-stage 行不包含它）。
- evidence: tasks.md L170 命令 `account-clause-coverage.py --spec-dir .specify/specs/127-deterministic-checklist-gate --freeze > .specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`；L54–L88 的 49 行 EAS 成员无 `coverage-baseline.txt`；L90 row 50 证据落点类仅三目录；L294 T042 按「EAS 成员 / 三目录 evidence-sink / violation」逐路径分类。行 1–13 恰为 13 个 standard-spec-stage 成员，行 14–49 恰为 267 feature-delivery + 10 pinned-test + 2 lifecycle-target = 279，合计 292。
- propagation_surface: T042（L294）与 SC-009 范围闭合审计；`coverage-baseline.txt` 的允许集归属

### r2-a3-F003
- severity: CRITICAL
- category: constitution
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:308-309`（T047/T048）与 `.specify/constitution.md:325`（Principle VII Pre-Status-Flip Gate）
- statement: 任务顺序与宪法 VII 的 Pre-Status-Flip Gate 前提不可同时满足：T047 要求确认「zero open `[ ]` task rows remain」并记录门读数，T048（registry 状态载体同步）被 `[blockedBy: T047]` 排在其后；因此在 T047 校验时 T048 自身仍是未勾选的 `[ ]` 行。T048 的执行前提又要求「zero open task rows」，T048 自身在执行前也无法满足。循环前提使 Planned→Implemented 状态翻转所需的「零开放 `[ ]` 任务」门无法在任何时点成立。
- evidence: tasks.md L308 T047「… confirm `verification.md` carries a `SC-NNN_status=` line for every SC-001…SC-009 and zero open `[ ]` task rows remain」；L309 T048「[blockedBy: T047] … after the Pre-Status-Flip Gate passes (T047 gate readings recorded, every-SC status lines in `verification.md`, zero open task rows): update …」；constitution.md L325「**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`」。repair-r1 交换了原 T047/T048 的顺序，新顺序保留了零开放前提。
- propagation_surface: 宪法 VII 工作流门（Pre-Status-Flip）+ T047/T048 任务执行序列 + registry 状态翻转

### r2-a3-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:235,278,324`（T027 / T037 / Phase Dependencies）
- statement: `blockedBy` 图未编码 US3/US4 的验证前置：T037（“Verify all new guards green”，跑三个新测试模块全部断言）仅 `[blockedBy: T033,T036]`，其依赖链不经过 US3（T021/T022）与 US4（T023–T027）；但 prose L324 明说 US7 依赖 US3/US4/US5/US6 全部内容编辑完成。另 T027（验证 US4 的 reader-face 通过 + 方法指引断言）仅 `[blockedBy: T026]`，不依赖模板链 T023/T024（T026 只阻塞于 T025←T006），按 blockedBy 执行时 T027 可在模板改动前运行并按缺模板行判红。依赖图与声明的阶段依赖不一致。
- evidence: tasks.md L235 `T027 [US4] [blockedBy: T026]`；L278 `T037 [US7] [blockedBy: T033,T036]`；L324「US7 (Phase 8): 依赖 US3/US4/US5/US6 全部内容编辑完成（T033/T036）」；沿 blockedBy 反向遍历 T037→{T033→T032→T031→T029→T028→T016→T015→…→T006, T036→T035→T034→T006} 与 T027→T026→T025→T006，均不含 T017–T024。
- propagation_surface: T037/T027 及 T038–T048 的实现与验证执行顺序

### r2-a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:8,37,81-87,92`
- statement: Fact Impact Sweep 的 affected 计数与分类不自洽：Basis（L8）与来源说明（L37）写 affected「7 test files / 7 fact entries」；L92 把 F1–F4 / F9 / F11 / F13 共 7 条归为 coincidental，把 F5/F6/F7/F8/F10 共 5 条归为 affected，未提及 F12；但覆盖表 row 45（L85）注明 `test_expression_compatibility.py` 对应 `F10/F12`，即 F12 亦在 affected 清单中。可复算的 affected F 条目为 F5/F6/F7/F8/F10/F12 共 6 条（7+6=13），并非「7 fact entries」；L92 漏列 F12，7 个受影响测试文件对应 6 个 affected fact 条目。
- evidence: `grep -noE 'F[0-9]{1,2}' tasks.md`：affected 行出现的 ID 为 F5,F6,F7,F8,F10,F12；L81–L87 的 7 行 Note 逐行对应；L92 原文只列 F1–F4 / F9 / F11 / F13 与 F5 / F6 / F7 / F8 / F10；1..13 中恰 F12 无 L92 归类。
- propagation_surface: T038 execute re-pin 的覆盖记账与 Fact Impact Sweep 审计

### r2-a3-F006
- severity: MEDIUM
- category: coverage_gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:54,74-76,90,280-281`
- statement: Plan-Derived Coverage 表的 Owning task(s) 映射存在多处漏列：row 14（`scripts/python/validate-checklist.py`）列了 11 个任务但漏掉 T008（report assembly 写同一文件）与 T017（`--lint` selection mode 写同一文件）；rows 34–36（`.github/prompts`、`.opencode/command`、`.qoder/commands` 三个 per-tool 副本目录）只列 T031，漏掉显式对四个目录全量再生的 T029（row 33 `.claude/commands` 已列 T029，其余三行不一致）；row 50（evidence-sink class）只列到 T046/T047 等而漏掉 T039（写 `test-evidence/init-distribution.txt`）与 T040（写 `test-evidence/mirror-parity.txt`），且列入的 T047 写的是 verification.md（row 12 成员）而非该落点类。
- evidence: tasks.md L54 row 14 owning list `T007, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020`（无 T008/T017；T008 见 L194，T017 见 L214）；L74–L76 rows 34–36 均只 `T031`，L73 row 33 为 `T029, T031`，T029 见 L248 声明覆盖四目录；L90 row 50 list 无 T039/T040，T039 见 L280 写 `init-distribution.txt`，T040 见 L281 写 `mirror-parity.txt`。
- propagation_surface: EAS 覆盖记账、T042 范围闭合审计的成员归属

### r2-a3-F007
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:19`（C-07）、`contracts/check-rules.contract.md:15`（C-14）、`.specify/specs/127-deterministic-checklist-gate/tasks.md:199,214`（T013/T017）
- statement: soft-cap 检查的运行模式与 `checks[]` 归属未定义/相互抵触：C-07（与 T017）规定不带 `--lint` 时只运行四项结构检查（chk-contiguous / traceability / forbidden-leading / file-line），带 `--lint` 时只运行所选 lint 规则；C-14（与 T013）要求超限无 `**Overflow**:` 声明时发出 `label=soft-cap-overflow-undeclared` 的 warning finding，却未说明它属于哪个模式、是否在 `--lint` 模式也被抑制、以及 C-05 要求的 `checks[]` 中是否有对应 label/status/count。实现者无法从契约唯一确定「四项结构检查」是否包含 soft-cap 以及 lint 模式下是否仍报该 warning。
- evidence: C-07 原文「不带 `--lint` 时仅运行四项结构检查；带 `--lint` 时仅运行所选 lint 规则」；C-14 原文「超限而无有效声明 MUST 报 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding」；C-05 `checks` 数组只定义 `{label, status, count}` 未枚举 label 闭集；T013（L199）把 soft-cap 实现放在 US2 结构管线，T017（L214）重复「without `--lint` run only the four structural checks; with `--lint` run only selected lint rules」。
- propagation_surface: `scripts/python/validate-checklist.py` 的 checks[]/findings 输出、`tests/unit/test_validate_checklist.py` 与 `tests/contract/test_checklist_validator.py` 断言

### r2-a3-F008
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:10-11`（C-09/C-10）、`contracts/engine-interface.contract.md:15`（C-03）、`.specify/specs/127-deterministic-checklist-gate/tasks.md:196`（T010）
- statement: 契约条款锚 `C-nnn` 被 C-09 列为合法追溯元素，C-10/T010 又要求被引用的契约锚 MUST 解析到「需求定义或章节」、悬空按 error 报告；但引擎的输入契约 C-03 只接受 `--requirements <path>`（requirements.md），未定义 contracts 目录/契约文件的发现与解析来源。若 `C-nnn` 在 requirements.md 中无定义，合法 `C-nnn` 引用会被判悬空 error；若按别的来源解析，契约未声明该行为。实现与测试对 `C-nnn` 的解析目标无唯一读法。
- evidence: C-09 原文追溯元素含「契约条款锚 `C-nnn`」；C-10 原文「requirements.md 可解析时，被引用的 FR/SC/§/US/Edge Case/契约锚 MUST 解析到需求定义或章节，悬空引用按 error 报告」；C-03 只定义 `--requirements <path>` 的显式/推导解析，无 `--contracts` 或 repo 查找规则；T010（L196）逐字沿用「contract anchor MUST resolve to a definition or section」。
- propagation_surface: `traceability` 检查实现与 T003/T010 测试断言；合法 checklist 的 `C-nnn` 引用判定

### r2-a3-F009
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:16`（C-04）、`contracts/check-rules.contract.md:14`（C-13）、`.specify/specs/127-deterministic-checklist-gate/tasks.md:194`（T008）
- statement: `degraded` 与 `error` 同时出现时的总 `status` 推导无唯一结论：C-04 与 C-13 无条件规定仓库根不可解析时「总 `status=degraded`（非 `ok`）」，而 T008 规定推导顺序为「`error` if any error finding, else `degraded` if file-line degraded, else `ok`」。当仓库根不可解析（file-line degraded）且其他结构检查产生 error finding 时，契约读法是 `degraded`，T008 读法是 `error`；C-05 的 `ok`/`error`/`degraded` 值域未消解该优先级冲突。
- evidence: C-04 原文「…总 `status=degraded`（非 `ok`），不得静默通过，无 error 时退出码仍为 0」；C-13 原文「总 `status` 为 `degraded`（非 `ok`）」；T008（L194）「`status` derivation (`error` if any error finding, else `degraded` if file-line degraded, else `ok`)」；C-06 只定义退出码 0/1/2，未定义 status 优先级。
- propagation_surface: 引擎 report assembly 的 `status` 字段、T004/T008 契约测试断言

### r2-a3-F010
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:13`（C-21）、`.specify/specs/127-deterministic-checklist-gate/tasks.md:217`（T020）
- statement: `credential-channel-cross-reference` 的配对/回引规则未定义多引用与双触发边界：「被引用行 MUST 回引引用方（单向缺失报 finding）」未说明多个引用方引用同一行时须回引全部还是任一；「若被引用行改引其他互补触发行或自引则报冲突 finding」未说明「改引」是排他（只引其他行）还是追加（同时引原引用方与其他行）；也未定义同一行同时命中 `CREDENTIAL_TERMS` 与 `CHANNEL_TERMS` 时是否构成自配对/冲突。T020 逐字沿用同一句。
- evidence: C-21 原文「携带 credential 触发词的行引用携带 channel 触发词的行（或反向）构成声明配对；被引用行 MUST 回引引用方（单向缺失报 finding）；若被引用行改引其他互补触发行或自引则报冲突 finding」；T020（L217）「a referenced line pointing to another complementary-trigger line or itself is a conflict finding」；C-20 只定义触发集，未定义双触发归属。
- propagation_surface: `credential-channel-cross-reference` lint 实现与 T003/T020 红/绿 fixture 断言

### r2-a3-F011
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:16`（C-41）、`.specify/specs/127-deterministic-checklist-gate/tasks.md:53,296`（row 13 / T044）
- statement: 委托原文的「不改写」与覆盖表的条件修复相冲突：C-41 要求 `requirements.md` 的 `**Input**` 五段引文「保持逐字承载且在任何后续阶段不被改写」，T044 要求复核 `requirements.md` 的 FR/SC/Input unchanged；但 Plan-Derived Coverage row 13（L53）把 requirements.md 的 update owner 记为 T044 并注明「仅当逐字复验失败时就地修复 Input；否则只读」，为后续阶段修改被保护的 Input 引文开了条件通道。逐字复验失败时按 row 13 改 Input 与 C-41 的绝对不改写要求互相冲突。
- evidence: C-41 原文「`requirements.md` 的 `**Input**` 五段引文（§1.1 授权行 + §1.2 四条 backlog 原文块）保持逐字承载且在任何后续阶段不被改写」；tasks.md L53「仅当逐字复验失败时就地修复 Input；否则只读」；L296 T044「confirm requirements.md FR/SC/Input unchanged」。
- propagation_surface: T044 对 `requirements.md` `**Input**` 的处置、C-41 合规与后续逐字复核证据

### r2-a3-F012
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:167,169-170,231,233,339,341`
- statement: 调度标记与并行声明不一致：Phase 1 说明与 Parallel Opportunities 明言 T001 与 T002 写不同证据文件可并行，T023 与 T025 写不同文件可并行推进；但任务行只在 T001、T003、T004、T005 带 `[P]`，T002、T023、T025 均缺 `[P]` 标记。机械按 `[P]` 调度时这些声称可并行的行不会被并行化。
- evidence: tasks.md L167「两条 Setup 行写不同证据文件，可并行」；L169 `T001 [P]` vs L170 `T002` 无 `[P]`；L339「T001 与 T002 …可并行」；L341「T023（模板）与 T025（方法指引）写不同文件，可并行推进」；L231 T023、L233 T025 均无 `[P]`。`grep -nE '^- \[ \] T[0-9]{3} \[P\]' tasks.md` 仅命中 T001/T003/T004/T005。
- propagation_surface: 任务调度/并行执行标记（执行顺序无阻断，影响并行度记账）

### r2-a3-F013
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:37,71-77`
- statement: 扇出闭包记账的组行计数与成员归属与表格实际内容不符：L37 称 255 个编译面/per-tool 副本/技能镜像成员「以四个机械扇出闭包组行归属」，但表中实际有 7 个闭包组行（row 31–37，L71–L77），合计 250 个成员；255 中的另外 5 个成员（row 20、23、24、25、26）已被单列在各自的行中。组行数（7 非 4）与「255 全按闭包组行归属」的表述均不准确。
- evidence: tasks.md L37 原文「255 个成员按 plan § Expected Artifact Set `Fan-out closure` 声明以四个机械扇出闭包组行归属」；L71–L77 rows 31–37 的成员数 26+58+27×4+58=250，共 7 行；L60/L63–L66 单列 5 个属于 255 的成员（checklist.md、create-checklist SKILL、sanitize-materials SKILL 及其两镜像）。
- propagation_surface: EAS 覆盖表的成员折叠说明（不改变实际任务/成员集）

### r2-a3-F014
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:193-194`（T007/T008） vs `contracts/engine-interface.contract.md:13-18`（C-01/C-02/C-04/C-05/C-06）
- statement: 绿点认领条款的 FR 注解与任务 `承载` 列表不一致：T007 认领 C-01（FR-003, FR-023）、C-02（FR-004, FR-010）、C-03（FR-004）、C-04（FR-004, FR-008），但其 `承载` 只列 FR-003、FR-004，漏 FR-008、FR-010、FR-023；T008 认领 C-05/C-06（均含 FR-004, FR-010），其 `承载` 只列 FR-004，漏 FR-010。全量 FR 并集仍为 28/28（由其他任务覆盖），但这两行的绿点↔承载追溯注解不一致。
- evidence: tasks.md L193 `承载 FR-003、FR-004` 且 greens 含 C-01..C-04；L194 `承载 FR-004` 且 greens 含 C-05/C-06；契约注解 C-01 `(FR-003, FR-023)`、C-02 `(FR-004, FR-010)`、C-04 `(FR-004, FR-008)`、C-05 `(FR-004, FR-010)`、C-06 `(FR-004, FR-010)`。
- propagation_surface: FR 覆盖记账与条款↔任务追溯一致性

### r2-a3-F015
- severity: LOW
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:16`（C-04）与 `contracts/check-rules.contract.md:14`（C-13）；`contracts/check-rules.contract.md:15`（C-14）与 `contracts/template-methodology-wiring.contract.md:10`（C-26）
- statement: 两处跨契约重复定义同一规则且措辞已轻微分叉：C-04 与 C-13 都定义仓库根不可解析时 file-line 的 degraded/repo-unresolvable warning/总 status=degraded（C-04 多了「无 error 时退出码仍为 0」，C-13 多了「该检查不得显示为 pass」，两处均各自重复标签/severity/status 全句）；C-14 与 C-26 都定义 soft cap 的 ≤上限无需声明、超限需 `**Overflow**:` 声明、无声明报 `soft-cap-overflow-undeclared` warning、不设第二硬顶、不回扫历史 dated checklist。非 XIV 允许的三类合法副本，形成可漂移的第二份规则文本。
- evidence: C-04（engine-interface L16）与 C-13（check-rules L14）整句对比；C-14（check-rules L15）与 C-26（template-methodology-wiring L10）整句对比（C-14 含 `SOFT_CAP_ITEMS = 40` 字面量，C-26 只引用 `SOFT_CAP_ITEMS`）。
- propagation_surface: none（设计文本层重复；若后续单侧修订会向引擎/tests 继承）

### r2-a3-F016
- severity: MEDIUM
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:8`（C-24）
- statement: C-24 在引用既有 owner `scripts/python/doc-consistency-check.py` 的 `READER_MARKERS` 后，仍把两条正则字面量（`^\s*\*\*Readers\*\*\s*[:：]\s*(.*)$`、`^\s*\*\*Reading scenario\*\*\s*[:：]\s*(.*)$`）与阈值字面量 `READER_WINDOW = 40` 完整复述进契约。该 owner 及常量已存在于代码侧，此重复不属于宪法 XIV 的三类合法副本（机器重生成镜像 / 测试钉值 / 不回引的日期记录）；一旦 owner 正则或窗口变化，契约、T005 守卫断言与模板措辞会形成多处漂移源。
- evidence: C-24 原文含两条完整正则与 `READER_WINDOW = 40` 字面量，并自述「精确语法 = `scripts/python/doc-consistency-check.py` 的 `READER_MARKERS` 两正则」；constitution.md L391「Only three duplicates are legitimate: a machine-regenerated copy…, a literal pinned in a test…, and a dated record…」与 L390「Reference, not copy」。
- propagation_surface: `templates/checklist-template.md`、T005（`tests/contract/test_checklist_gate.py`）的精确语法断言与 C-25 变异探针

### r2-a3-F017
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:32`（GATE-4）、`:307`（T046）
- statement: GATE-4 的判定条件依赖一个未被任务产物定义的 `**Path**` 标记：GATE-4 要求在 `verification.md` 中「every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004) has `SC-NNN_status=pass`」，但 T046 对 verification.md 的产物契约只要求每 SC 写 `SC-NNN_<field>=<value>` 块与 `SC-NNN_status=` 行（及 smoke 三键），未要求在 verification.md 产出或保留 `**Path**` 标记，也未给出该标记的宿主文件与精确语法；GATE-4 亦未像 GATE-1/3/5 那样给出 check 命令。若 `**Path**` 标记只存在于 requirements.md（域外），当前 tasks 产物不足以机械判定 GATE-4 的 final-path 集合。
- evidence: tasks.md L32 GATE-4 原文「in `.specify/specs/127-deterministic-checklist-gate/verification.md`, every criterion whose `**Path**` marker reads `final` … has `SC-NNN_status=pass`」；L307 T046 仅写「one `SC-NNN_<field>=<value>` block per SC-001…SC-009 with named evidence pointers (every SC-001…SC-009 carries a `SC-NNN_status=` line …)」；`grep -n '\*\*Path\*\*' tasks.md` 仅命中 GATE-4 行。
- propagation_surface: T046/T047 的 Completion Gate 判定与 verification.md 产物契约

## Cross-domain notes（不作本域判定依据）

- `[[STR-001]]`…`[[STR-006]]` 被 5 契约引用（engine-interface C-01/C-28/C-30；adjacent C-33/C-35/C-36/C-37；check-rules C-14；template C-24/C-26），其定义锚点在 requirements.md 域外，未在本域解析。
- tasks.md L8/L37/L92 的 plan 数据（EAS 292、Mirror Obligations 7 source + 1 no-mirror、Fact Impact Sweep、plan commit `9be935a54`）与 requirements 的 28 FR / 9 SC / final-path SC 集合属域外，本包只按 tasks.md 内数字做内部一致性核对。
- T002（L170）使用 `--spec-dir` 选项；口径文件 `.specify/skills/internal/analyze-artifacts/SKILL.md:111` 的示例写 `--spec`。脚本 CLI 属域外，需由可读该脚本的单元或执行前核验。
- C-34（L9）的实测字节数 `2389 B`、T038（L279）的 `L39 ~2135 B` / `L163 ~1777 B`、C-37 的测试内部标识 `_FEATURE_087_BANNER_ONLY` / `ALLOWED_POST_BASELINE_CHANGES`、T044 的 dispatch brief §1.1/§1.2 与 registry 两载体均属域外，未核验。
- T005/T037/T039 要求的测试文件、`doc-consistency-check.py` 的 READER_MARKERS/READER_WINDOW、`pre-analyze-check.py` 的 STAGES、`run-determination.py` 的 ARG_MANIFEST 属域外实现事实，未核验。

## Fast-fail

未发现异常
