# analyze-r7-a3 findings

- line: `127-deterministic-checklist-gate` / run `r20261216T075306Z-127a` / package `analyze-r7-a3`
- read domain: `.specify/specs/127-deterministic-checklist-gate/contracts/` (5 files, C-01..C-42), `.specify/specs/127-deterministic-checklist-gate/tasks.md`, `.specify/constitution.md`
- mode: full re-read (round 7), no prior-round conclusions inherited
- concurrency: requested=24 / effective=1 / effective_reason=single-unit

## Findings

### r7-a3-F001
- id: r7-a3-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:92` (also `:8`, `:37`, `:85`)
- statement: The Fact Impact Sweep summary classifies F1–F13 into 7 `coincidental` entries (`F1–F4 / F9 / F11 / F13`) plus 5 `affected` entries (`F5 / F6 / F7 / F8 / F10`) = 12 entries, omitting F12 entirely; meanwhile Basis and Sources claim "affected 7 test files / 7 fact entries", and coverage row #45 (`:85`) treats F12 as affected (`F10/F12`). The three counts (7 claimed vs 5 enumerated affected vs 6 distinct affected F-numbers in rows #41–#47: F5,F6,F7,F8,F10,F12) contradict each other.
- evidence: `tasks.md:92` enumerates 7+5=12 of the implied F1..F13 sequence and contains no `F12`; `tasks.md:85` contains `F10/F12`; `tasks.md:8` and `:37` both say `7 test files / 7 fact entries`; rows #41–#47 (`:81`–`:87`) cite F6,F7,F7,F8,F10/F12,F5,F5.
- propagation_surface: `tasks.md coverage accounting → T005/T038 re-pin mapping → plan Fact Impact Sweep audit`

### r7-a3-F002
- id: r7-a3-F002
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:90` (row #50; also `:279`–`:281`, `:307`–`:308`)
- statement: Coverage row #50 (evidence-sink class, paths = `test-evidence/`, `checkpoints/`, `checklists/` + spec-root `coverage-baseline.txt`) omits T039 and T040, although both explicitly write files inside the listed class paths (`test-evidence/init-distribution.txt` at `:280`, `test-evidence/mirror-parity.txt` at `:281`). It instead lists T046 and T047, whose deliverables are `verification.md` (EAS row #12, outside #50's path list); T046 only verifies existing `test-evidence/` files and T047 writes only `verification.md`. T038 (`:279`) also requires recording "the same-trip re-pin reading" with no sink path and is unattributed.
- evidence: `tasks.md:90` owning list = `T001, T002, T006, T016, T021, T022, T024, T027, T030, T032, T033, T036, T037, T041, T042, T043, T044, T045, T046, T047` (no T039/T040); `:280` T039 -> `init-distribution.txt`; `:281` T040 -> `mirror-parity.txt`; `:307` T046 -> closes `verification.md` + verifies stage files; `:308` T047 -> records in `verification.md`; `:279` T038 has "record the same-trip re-pin reading" with no path.
- propagation_surface: `tasks.md coverage ledger → T042 / C-39 scope-closure and evidence audit`

### r7-a3-F003
- id: r7-a3-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:37`
- statement: The Plan-Derived Coverage provenance note claims the 255 compiled/per-tool/mirror members are attributed "以四个机械扇出闭包组行" and that "四个闭包组行不是新成员". The table actually has 7 closure-group rows (#31–#37) folding 250 members (`#31` 26 + `#32` 58 + `#33–#36` 4×27=108 + `#37` 58 = 250), while 5 of those 255 members are listed as explicit rows (`#20` templates/commands/checklist.md, `#23` create-checklist SKILL, `#24` its mirror, `#25` sanitize-materials SKILL, `#26` its mirror): 255 = 87+108+60 = 250+5. Both the "four rows" count and the "255 attributed via closure rows" claim are arithmetically wrong.
- evidence: recomputable from `tasks.md:71`–`:77` notes and `:90`; closure-row sums 26+58+27×4+58=250; explicit members `:60`,`:63`,`:64`,`:65`,`:66` = 5; EAS header sum 13+267+10+2=292 and 267=17 explicit (#14–#30)+250 folded hold.
- propagation_surface: `tasks.md coverage ledger → C-39 / EAS fan-out closure audit`

### r7-a3-F004
- id: r7-a3-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:169`–`:170`, `:193`, `:281`, `:317`–`:326`
- statement: T001 and T002 are isolated roots in the `[blockedBy]` graph: no task's `blockedBy` references T001 or T002, and the ancestor closures of T007 (implementation) and T040 (final sync/parity) exclude both. Yet T001's text requires recording measurements "before any implement edit" and carries the flow's Pre-Write Ignore Check (C-42/Principle XXVI), T002 freezes the coverage baseline, and T040 requires "no NEW drift against the T001 pre-edit baseline". A scheduler following the explicit dependency tags may start implementation or verification without either setup output; if T002 runs first (Phase 1 parallel opportunity, `:339`), the flow's first write occurs without T001's check-ignore.
- evidence: parsed `[blockedBy]` edges contain T003..T047 only, zero references to T001/T002; BFS ancestors of T007 = {T003,T004,T005,T006}; ancestors of T040 exclude T001/T002; `:169` T001 "before any implement edit"; `:281` T040 "against the T001 pre-edit baseline"; `:170` T002 writes `coverage-baseline.txt` with no dependency edge.
- propagation_surface: `tasks.md execution order → T001 pre-edit baseline / T040 GATE-2 baseline check / C-42+XXVI pre-write checkpoint`

### r7-a3-F005
- id: r7-a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:235` (also `:231`–`:233`, `:321`)
- statement: T027's only `blockedBy` is T026, but T027's own scope requires confirming the template reader-face pass and delete/clear mutation-red results — outputs of the template chain T023 → T024. Neither T023 nor T024 is in T027's ancestor closure (T027→T026→T025→T006), so US4 verification can legally run before the template and its mutation evidence exist.
- evidence: parsed deps: T027=[T026], T026=[T025], T025=[T006], T024=[T023], T023=[T006]; `:235` T027 "confirm reader-face pass + mutation red"; `:321` places T023→T024 and T025→T026→T027 on separate chains.
- propagation_surface: `tasks.md execution order → US4 verify T027 → US4 guard closure`

### r7-a3-F006
- id: r7-a3-F006
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:169`–`:170`, `:231`, `:233`, `:339`–`:341`
- statement: The Parallel Opportunities section declares T001/T002 parallel and T023/T025 parallel, but `[P]` markers exist only on T001, T003, T004, T005. T002, T023 and T025 lack the `[P]` marker despite being declared parallelizable under the Notes definition (`:381` "`[P]` 任务 = 不同写目标、无未完成依赖"). Marking and declared parallelism contradict each other.
- evidence: regex over task rows finds `[P]` only at `:169` T001, `:180` T003, `:181` T004, `:182` T005; `:339` declares T001/T002 parallel and `:341` declares T023/T025 parallel; `:231` T023 and `:233` T025 have no `[P]`.
- propagation_surface: `tasks.md scheduling metadata → parallel execution planning`

### r7-a3-F007
- id: r7-a3-F007
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:73`–`:76`
- statement: In the per-tool copy coverage rows, row #33 (`.claude/commands/speckit.*.md`) lists owning tasks `T029, T031`, while rows #34–#36 (`.github/prompts`, `.opencode/command`, `.qoder/commands`) list only `T031` — although T029 explicitly regenerates all four tool directories. Either T029 is missing from rows #34–#36 or present erroneously in row #33; the same artifact class is attributed asymmetrically.
- evidence: `tasks.md:73`–`:76` owning columns; `:248` T029 "regenerate all per-tool command copies with `regen-command-copies.py` across the four existing tool directories (`.claude/commands`, `.github/prompts`, `.opencode/command`, `.qoder/commands`)".
- propagation_surface: `tasks.md coverage ledger → per-tool copy ownership audit`

### r7-a3-F008
- id: r7-a3-F008
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:11` (C-10; also `:10` C-09, `contracts/engine-interface.contract.md:14`–`:15` C-02/C-03, `tasks.md:196` T010)
- statement: C-09 accepts a contract clause anchor `C-nnn` as a trace element; C-10 then requires that, when `requirements.md` parses, referenced "契约锚 MUST 解析到需求定义或章节" and dangling references are errors. But the engine inputs are checklist + `--requirements` (requirements.md) only; contract clauses live in `contracts/*.contract.md`, and no clause declares a contracts path/input or a resolution target for `C-nnn`. "需求定义或章节" cannot identify contract-clause definitions. T010 repeats the same requirement, leaving the implementer to invent the resolution source.
- evidence: C-09 anchor list includes `C-nnn`; C-10 resolution sentence; C-02 option list (`--requirements`, `--repo`, `--json`, `--lint`) and C-03 requirements resolution mention no contracts input/path; `tasks.md:196` mirrors the unresolved sentence.
- propagation_surface: `tasks T010/T003 → scripts/python/validate-checklist.py traceability resolution → tests/unit/test_validate_checklist.py`

### r7-a3-F009
- id: r7-a3-F009
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9` (C-17; also `:10` C-18, `tasks.md:215` T018)
- statement: C-17 defines the `subject` dimension only for FR/SC definition lines (phrase before first canonical modal) and for question-form checklist items (after `QUESTION_AUXILIARIES` up to first `PREDICATE_LEADERS` word). Non-question-form checklist items have no subject-extraction rule, although C-18 compares referenced FR/SC against checklist items on all three dimensions and C-19 acknowledges non-question checklist items exist. Additionally, a question item containing no `PREDICATE_LEADERS` terminator has no stated fallback; `subject` can be empty or the remainder, changing findings.
- evidence: C-17 `subject` parenthetical ends after the question-item rule; no rule for non-question item; C-18 comparison relies on "双端在某维均有非空提取值"; C-19 distinguishes question-form items from other items; T018 repeats the same two-branch definition.
- propagation_surface: `tasks T018/T003 → scripts/python/validate-checklist.py scope-predicate-drift → tests/unit/test_validate_checklist.py`

### r7-a3-F010
- id: r7-a3-F010
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:11` (C-19; also `:9` C-17)
- statement: C-19 excludes from judgment "无规范情态动词的问题式 checklist 项（含句首问句助动词情态）", while its own closed `MODAL_VERBS` set contains `SHOULD`/`SHOULD NOT`/`MUST`/`MUST NOT`/`MAY`/`SHALL`/`SHALL NOT` and C-17's closed `QUESTION_AUXILIARIES` contains `Should`/`Shall`/`May`/`Must` (intersection {Should, Shall, May, Must}). For a question item beginning "Should …", one reading classifies `Should` as a canonical modal (so an FR↔item tier mismatch finding fires under C-19's earlier sentence), the other reading treats the sentence-initial question auxiliary modal as non-participating under the exclusion parenthetical. The clause does not settle which reading applies.
- evidence: C-19 closed `MODAL_VERBS` tiers; C-17 `QUESTION_AUXILIARIES` list; C-19 exclusion sentence; C-19 tier-comparison sentence requiring both sides to carry canonical modals.
- propagation_surface: `tasks T019/T003 → scripts/python/validate-checklist.py modal-verb-consistency → tests/unit/test_validate_checklist.py`

### r7-a3-F011
- id: r7-a3-F011
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:9` (C-08; also `:15` C-14, `:17` C-16, `tasks.md:180` T003)
- statement: The counting unit "item" is inconsistent across the check-rules clauses: C-08 says "0 条 item 按退出 2 处理" (after defining checkbox item rows), C-16 says `scanned.items` equals item candidate rows **including format-violating rows**, C-14 uses "item 数" for the soft cap, and C-10 uses "总 item 数" as the traceability denominator. For a checklist containing only malformed candidate rows (e.g. `- [ ] CHK1` or a row missing the ID), candidate rows > 0 per C-16 but recognized valid items = 0 per C-08 — exit 2 vs exit 1 with per-row errors is undecidable, and whether malformed rows count toward the soft-cap/traceability denominator is unstated.
- evidence: C-08 `0 条 item 按退出 2 处理`; C-16 `scanned.items 计数与 item 候选行（含格式违规行）一致`; C-14 `item 数 ≤ 上限`; C-10 `总 item 数`; T003 lists malformed rows and `0 items exit 2` as separate fixtures without defining malformed-only input.
- propagation_surface: `tasks T009/T013/T015/T003 → validate-checklist.py item recognition, denominators, exit code → tests`

### r7-a3-F012
- id: r7-a3-F012
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15) vs `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:13` (C-29)
- statement: The two clauses prescribe different closed pointer-target sets for the same carriers (create-checklist skill body/description and `templates/commands/checklist.md`): C-15 says "checklist 模板、技能正文与命令模板只按指针引用方法指引 owner 页" (methodology owner page only), while C-29 says those carriers' checklist wording MUST converge by pointers "只指向方法指引 owner 与引擎常量" (methodology owner **and** engine constants). C-29 and tasks T028/T029 require the two-target form; C-15 states a one-target rule. This needs one settled pointer rule.
- evidence: C-15 final sentence; C-29 parenthetical `（删去数值副本，只指向方法指引 owner 与引擎常量）`; `tasks.md:247` T028 "pointers to the methodology owner page and engine constants"; `tasks.md:248` T029 "(methodology owner page + engine constants)".
- propagation_surface: `tasks T026/T028/T029 + T005 guard assertions on skill/command template pointers`

### r7-a3-F013
- id: r7-a3-F013
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:11`–`:13` (C-19/C-20/C-21; compare `:10` C-18)
- statement: C-18 explicitly requires an `error finding` for `scope-predicate-drift`, but C-19, C-20 and C-21 say only "报 finding"/"悬空报 finding"/"报冲突 finding" without specifying severity. C-05 requires every finding to carry `severity` in {error, warning} and defines `checks[].status=fail` only on error findings; C-06 makes exit 1 dependent on at least one error finding; C-22 pins exit 1 only for the red fixtures. The finding severity for `modal-verb-consistency` and `credential-channel-cross-reference` on general input is therefore unstated.
- evidence: C-18 `error finding`; C-19/C-20/C-21 wording without severity; C-05 `severity ∈ error/warning` and status mapping; C-06 exit-code definition; C-22 red-fixture exit 1 only.
- propagation_surface: `tasks T019/T020/T003 → lint finding severity, exit code, JSON schema → tests`

### r7-a3-F014
- id: r7-a3-F014
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:10` (C-18; also `tasks.md:215` T018)
- statement: C-18 includes `Req §...` anchors in checklist items in the comparison pair "同一被引用 FR/SC 与其 checklist 项之间（项内 `FR-nnn`/`SC-nnn`/`Req §...` 锚）", but a section anchor identifies a requirements section, not a single FR/SC definition. The contract does not say how a section maps to the paired FR/SC definition(s) (all FRs/SCs under the section, a single definition, which lines are "源行"), so the scope-predicate-drift comparison for section-anchored items cannot be determined from the contract.
- evidence: C-18 pair definition sentence; C-17 extracts predicates per FR/SC definition line; no mapping rule in C-17/C-18; T018 repeats the same wording without a mapping rule.
- propagation_surface: `tasks T018/T003 → scripts/python/validate-checklist.py scope-predicate-drift pairing → tests`

### r7-a3-F015
- id: r7-a3-F015
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:11` (C-10) and `:15` (C-14); `contracts/engine-interface.contract.md:17` (C-05); `tasks.md:194` T008
- statement: C-05 defines each `findings[]` entry as `{label, severity, line, message}` and C-16 orders findings by `(line, emission order)`, but the two checklist-level findings — the below-floor traceability ratio error (C-10) and the `soft-cap-overflow-undeclared` warning (C-14) — have no particular item line and no clause defines their `line` value (0, null, first line, offending header line?). T008 requires strict schema and sorting; implementations must guess.
- evidence: C-05 findings schema includes `line`; C-10 "低于底线报 error finding" with no line; C-14 "超限而无有效声明 MUST 报 label=soft-cap-overflow-undeclared、severity=warning 的 finding" with no line; C-16 sorting by line; T008 schema/sorting requirement.
- propagation_surface: `tasks T008/T013/T003 → findings[].line value and sorting → tests`

## Checked coverage (no finding)

- Clause closure: 5 contract files, 42 clauses C-01..C-42 contiguous, unique ids and labels; all `C-NN` prose cross-references resolve; per-contract header `**FR 覆盖**` equals union of clause parenthetical FR annotations; contracts FR union = FR-001..FR-028 (28/28).
- Task mapping: 48 task rows T001..T048 contiguous; 42 `[green:]` claims map bijectively to C-01..C-42, no duplicate/missing claim, ascending within each contract by task order.
- Requirement/success coverage: every task carries a `承载` segment; union of carried FRs = FR-001..FR-028, union of carried SCs = SC-001..SC-009; no extra ids.
- Dependency graph: all `[blockedBy]` targets exist, no self/duplicate edges, acyclic (0 cycles), no forward-numbered dependencies; gaps recorded as F004/F005.
- Tests Mode ON / red-first: T003/T004/T005 precede T006; T006 blocks all implementation/content tasks; T006 five-key `## Red-run record —` block aligns with GATE-5 (A)–(E) including awk block scan and nonzero exit/failing-count checks.
- GATE-1..GATE-5 are mechanically decidable as written; GATE-3's closure-row (T047/T048) exemption is consistent with T048's zero-open confirmation and Principle VII Pre-Status-Flip Gate; GATE-4 final SCs SC-001..SC-004 match T046.
- Constitution alignment (IV/VII/IX/XIV/XVI/XXI/XXV/XXVI): no direct MUST conflict found in this domain; script-interface contract honored by C-02; source-first/mirror discipline by C-32; gitignore checkpoints present in C-42/T001/T024/T039/T042 (ordering risk recorded in F004, not a direct omission).
- Cross-domain note: plan.md (EAS 292 / Mirror Obligations), requirements.md (FR/SC definitions, `[[STR-001..006]]` token definitions), verification.md, and feature registry are outside the read domain and were not used as decision basis; their absolute claims were not independently verified.

ANOMALY: 未发现异常
