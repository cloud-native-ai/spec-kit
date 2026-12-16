# analyze-r3-a3 findings — 127-deterministic-checklist-gate

- Package: `analyze-r3-a3` (round 3, full re-read, no inherited conclusions)
- Run: `r20261216T075306Z-127a` / line `127-deterministic-checklist-gate`
- Read domain: `.specify/specs/127-deterministic-checklist-gate/contracts/*.contract.md` (5 files), `.specify/specs/127-deterministic-checklist-gate/tasks.md`, `.specify/constitution.md`
- Concurrency reading: requested=24 / effective=1 / effective_reason=single-unit
- Anomalies: 未发现异常
- Severity counts: C=1 H=1 M=7 L=5 (total 14)

## Findings

### r3-a3-F001
- id: `r3-a3-F001`
- severity: CRITICAL
- category: constitution-conflict
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:279` (T038), `:10` (Tests Mode), `:183` (T006), `:278` (T037); `.specify/constitution.md:283` (Principle IV)
- statement: T038 adds/updates new-behavior assertions in seven existing pinned tests after implementation (blockedBy T037, which is downstream of implementation T007–T036), while Tests Mode ON claims red-first is recorded by T006/GATE-5; the new assertions have no pre-implementation red witness, conflicting with Principle IV “Write or update tests BEFORE implementing new behavior”.
- evidence: T038 `[blockedBy: T037]`; T037 `[blockedBy: T033,T036]`; T033←T032←T031 (manifest `--feature`, L250) and T036←T035←T034 (repair-entry literal, L264–266), all downstream of T007–T035. T038 adds new assertions for behavior already implemented (e.g., manifest `--feature` propagation assertion L279; validator-call assertion L279; repair-entry literal assertion L279; expression-compatibility authored allowance L279). T006 (L183) red run covers only `tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py` — not the seven re-pinned modules; GATE-5 (L33) validates only that red-run record. Constitution L283 MUST: “Write or update tests BEFORE implementing new behavior (Red-Green-Refactor)”.
- propagation_surface: tasks → implementation order / verification.md red-run evidence (GATE-5) → implement stage

### r3-a3-F002
- id: `r3-a3-F002`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:324` (Phase Dependencies), `:278` (T037), `:214–235` (T017–T027)
- statement: The US3 chain (T017–T022) and US4 chain (T023–T027) have no outgoing `[blockedBy]` edge into US7/US1/Polish; T037 (“Verify all new guards green”, runs all three new modules including lint and template/methodology assertions) can legally execute before US3/US4 implementation and verification exist, contradicting the declared dependency “US7 依赖 US3/US4/US5/US6 全部内容编辑完成”.
- evidence: Recomputed graph over all 48 `[blockedBy]` tags: T037 deps = {T033,T036}; ancestor closure of T048 = all tasks except {T001,T002,T017,T018,T019,T020,T021,T022,T023,T024,T025,T026,T027}; no task references T017–T027 as a dependency (grep `blockedBy:` yields zero hits on T017–T027). T037 (L278) runs `tests/unit/test_validate_checklist.py`, `tests/contract/test_checklist_validator.py`, `tests/contract/test_checklist_gate.py` — covering lint fixtures (authored T018–T020) and template/methodology guards (authored T023–T026). L324 prose names “US3/US4/US5/US6 全部内容编辑完成（T033/T036）”, but T033/T036 chains reach neither US3 nor US4.
- propagation_surface: tasks → implementation execution order → guard verification (T037/T038/T042)

### r3-a3-F003
- id: `r3-a3-F003`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:281` (T040), `:169` (T001), `:170` (T002)
- statement: T040 verifies mirror parity “against the T001 pre-edit baseline” but declares only `[blockedBy: T039]`; T001 (and T002) have no outgoing `[blockedBy]` edge anywhere, so the “T001 before any implement edit” invariant and T040's baseline consumption are not carried by the dependency graph.
- evidence: T040 L281 text: “confirm no NEW drift against the T001 pre-edit baseline”; T040 deps = {T039}. T001 L169, T002 L170 have no incoming dependency from any task; recomputed ancestor closure of T048 excludes T001 and T002; grep for `blockedBy:` referencing T001/T002 returns zero hits. T001 L169 itself says measurements are recorded “before any implement edit”.
- propagation_surface: tasks → implementation execution order → T040 mirror-parity evidence

### r3-a3-F004
- id: `r3-a3-F004`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:54` (row 14), `:74–76` (rows 34–36), `:90` (row 50)
- statement: The Plan-Derived Coverage table's owning-task cells omit tasks that write the entry: row #14 omits T008 and T017 (both edit `scripts/python/validate-checklist.py`); rows #34–#36 omit T029 (which regenerates all four per-tool command directories); row #50 omits T039 (`test-evidence/init-distribution.txt`) and T040 (`test-evidence/mirror-parity.txt`).
- evidence: Row 14 L54 owning list = `T007, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020`; T008 L194 “Implement report assembly in `scripts/python/validate-checklist.py`”, T017 L214 “Implement the `--lint <RULES>` selection mode in `scripts/python/validate-checklist.py`”. Rows 34–36 (L74–L76) owning = T031 only; T029 L248 “regenerate all per-tool command copies ... across the four existing tool directories”. Row 50 L90 owning list lacks T039/T040; T039 L280 writes `test-evidence/init-distribution.txt`, T040 L281 writes `test-evidence/mirror-parity.txt`.
- propagation_surface: coverage accounting → T042 scope-closure audit / implement accounting

### r3-a3-F005
- id: `r3-a3-F005`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:8` (Basis), `:37` (Sources), `:85` (row 45), `:92` (Fact Impact Sweep bullet)
- statement: Fact Impact bookkeeping is internally inconsistent: row 45 attributes `F10/F12` to `tests/contract/test_expression_compatibility.py` as affected, but the Fact Impact Sweep bullet classifies only F5/F6/F7/F8/F10 as affected and F1–F4/F9/F11/F13 as coincidental — F12 is unclassified; the declared “7 fact entries” is not matched by the six distinct affected fact ids referenced in the table.
- evidence: L85 note = “F10/F12：create-checklist 移入 authored allowance（新 markers）”; L92 = “F1–F4 / F9 / F11 / F13 全部 coincidental ... F5 / F6 / F7 / F8 / F10 的 affected 条目已全部映射到 T038”; distinct affected ids across table notes L81–L87 = {F5,F6,F7,F8,F10,F12} = 6; L8 and L37 both state “7 fact entries”.
- propagation_surface: plan → tasks → implementation (fact-sweep completeness / T042 closure)

### r3-a3-F006
- id: `r3-a3-F006`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:339–341`, `:375`, `:169–170`, `:231`, `:233`
- statement: Parallel-eligibility prose contradicts the `[P]` markers: T001+T002 and T023+T025 are declared parallel-eligible (different write targets) and L375 states `[P]`-marked rows cover “Phase 1 证据文件 / Phase 2 三个测试模块 / Phase 5 模板与方法指引”, but only T001, T003, T004, T005 carry `[P]`; T002, T023, T025 do not.
- evidence: L169 T001 has `[P]`; L170 T002 lacks `[P]`; L231 T023 and L233 T025 lack `[P]`; T003/T004/T005 L180–L182 have `[P]`. L339 “Phase 1：T001 与 T002 ... 可并行”, L341 “Phase 5：T023（模板）与 T025（方法指引）... 可并行推进”; L375 enumerates Phase 1 evidence files and Phase 5 template/methodology as `[P]`-marked rows; L381 Notes defines “`[P]` 任务 = 不同写目标、无未完成依赖”.
- propagation_surface: tasks → implementation execution scheduling

### r3-a3-F007
- id: `r3-a3-F007`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:234` (T026) vs `contracts/check-rules.contract.md:16` (C-15) and `contracts/lint-rules.contract.md:9` (C-17); `contracts/template-methodology-wiring.contract.md:11` (C-27)
- statement: T026's explicit constant-citation list omits `QUESTION_AUXILIARIES` and `PREDICATE_LEADERS`, both listed in C-15 as engine-owned closed vocabularies and used by C-17 for `scope-predicate-drift` subject extraction; C-27 requires the methodology narrative to carry the three lint rules' 规则口径 and reference engine constants by path + constant name, so following T026 literally leaves two rule-defining vocabularies un-referenced.
- evidence: T026 L234 list = `scripts/python/validate-checklist.py`, `FORBIDDEN_LEADING`, `TRACE_MARKERS`, `MODAL_VERBS`, `CREDENTIAL_TERMS`, `CHANNEL_TERMS`, `QUANTIFIERS`, `CONDITION_LEADERS`, `TRACEABILITY_FLOOR_PERCENT`, `SOFT_CAP_ITEMS` (no `QUESTION_AUXILIARIES`, no `PREDICATE_LEADERS`). C-15 L16 enumerates both constants; C-17 L9 defines both closed sets (16 / 24 items); C-27 L11 requires “以路径+常量名引用 `scripts/python/validate-checklist.py` 的常量”.
- propagation_surface: contracts → methodology owner page (`shared/guidelines/checklist-methodology.md`) → implementation guards (T005/T037)

### r3-a3-F008
- id: `r3-a3-F008`
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:11` (C-27) vs `contracts/check-rules.contract.md:14` (C-13), `:17` (C-16)
- statement: C-27 mandates methodology narration of “四项结构检查（C-08…C-12）”, a clause range that stops before C-13 (`file-line` degraded / `repo-unresolvable` warning and total `status=degraded`) and excludes C-16 (item-scanning invariants); those normative rules therefore have no mandated methodology narrative owner.
- evidence: C-27 L11 clause range = `C-08…C-12`; the four structural checks' rule bodies span C-08–C-14 and scanning invariants are C-16; C-13 L14 defines degraded behavior and `label=repo-unresolvable`.
- propagation_surface: contracts → methodology owner page → implementation

### r3-a3-F009
- id: `r3-a3-F009`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:31` (GATE-3), `:308` (T047), `:309` (T048)
- statement: GATE-3's check predicate is not decidable at the step T047 that must record it: the literal `grep -cE '^- \[[ >]\]' tasks.md` returns 2 while closure rows T047/T048 are still `[ ]`; GATE-3 says the check returns 0 “once the closure rows T047/T048 are marked `[X]`” (only at T048(b)), while T047 is told to run the GATE-1…GATE-5 check commands and record a reading with T047/T048 exempt — no exact exempt command/predicate or expected value is defined.
- evidence: GATE-3 L31 command `grep -cE '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md`; T047 L308 “run the GATE-1…GATE-5 check commands in this file's § Completion Gate and record the readings”; GATE-3 parenthetical only says “T047 records the completion-gate reading with only the closure rows T047/T048 exempt”; T048 L309(b) is where the zero-open literal reading is confirmed.
- propagation_surface: completion gate → verification.md gate readings (T047) → Pre-Status-Flip

### r3-a3-F010
- id: `r3-a3-F010`
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:17–18` (C-05, C-06); `.specify/specs/127-deterministic-checklist-gate/tasks.md:194` (T008)
- statement: C-05's JSON schema leaves `checks[].count` semantics undefined (per-check finding count vs scanned-item count), does not state the `status` derivation/precedence when error findings and degraded coexist (derivation appears only in T008), and C-06 defines exit 2 input errors without specifying whether/when `--json` output is emitted or which schema `status` value (enum `ok`/`error`/`degraded` has no input-error value) accompanies exit 2.
- evidence: C-05 L17 `checks` `{label, status, count}` and `status` ∈ `ok`/`error`/`degraded`, `findings` etc.; C-06 L18 exit 2 = input/parse errors, “输入错误不得产出假绿报告”; derivation “error if any error finding, else degraded if file-line degraded, else ok” appears only in T008 L194; no clause defines `count`.
- propagation_surface: contracts → engine implementation (`scripts/python/validate-checklist.py`) and contract tests (T004/T008)

### r3-a3-F011
- id: `r3-a3-F011`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:11–13` (C-19, C-20, C-21)
- statement: The declared finding severity is missing for `modal-verb-consistency` and `credential-channel-cross-reference` findings (C-19/C-20/C-21 say only “报 finding”/“冲突 finding”); only C-18 declares `error finding`, C-14/C-13 declare `warning`, and C-22's red-fixture `exit 1` indirectly implies error via C-06.
- evidence: C-18 L10 “报告 `label=scope-predicate-drift` 的 error finding”; C-19 L11/C-20 L12/C-21 L13 contain no severity token; C-22 L14 red fixture “以退出码 1 收束”; C-06 L18 exit 1 = at least one error finding.
- propagation_surface: contracts → lint rule implementation and tests (T003/T019–T021)

### r3-a3-F012
- id: `r3-a3-F012`
- severity: LOW
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:16` (C-04) vs `contracts/check-rules.contract.md:14` (C-13); `contracts/check-rules.contract.md:15` (C-14) vs `contracts/template-methodology-wiring.contract.md:10` (C-26)
- statement: Two normative rules are restated near-verbatim across contract files: the degraded/`repo-unresolvable` rule (C-04 and C-13) and the soft-cap/`**Overflow**:` rule (C-14 and C-26); each pair is currently consistent but maintains two drifting copies of the same predicate.
- evidence: C-04 L16 and C-13 L14 both state “仓库根不可解析 ... `file-line` 检查判 `degraded` ... `label=repo-unresolvable`、`severity=warning` ... 总 `status=degraded`（非 `ok`）”; C-14 L15 and C-26 L10 both state `SOFT_CAP_ITEMS`, `**Overflow**:` declaration, `soft-cap-overflow-undeclared` warning, no second numeric hard cap, historical dated checklist not rescanned.
- propagation_surface: contracts → implementation / methodology owner page

### r3-a3-F013
- id: `r3-a3-F013`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:10–11` (C-09, C-10), `contracts/lint-rules.contract.md:10` (C-18), `tasks.md:180` (T003)
- statement: Trace-anchor notation `C-nnn` in C-09/C-10/T003 does not match the actual clause-id format `C-01`…`C-42` (two digits), leaving the anchor grammar ambiguous for validator parsing/fixtures; C-18 pairs checklist items carrying a `Req §...` anchor with “同一被引用 FR/SC” without defining how a section anchor resolves to a specific FR/SC.
- evidence: C-09 L10/C-10 L11 `契约条款锚 C-nnn`; contract clause ids are `C-01`–`C-42` (5 files, 42 clauses); C-18 L10 “比对对 = 同一被引用 FR/SC 与其 checklist 项之间（项内 `FR-nnn`/`SC-nnn`/`Req §...` 锚）”.
- propagation_surface: contracts → validator implementation and tests (T003/T010/T018)

### r3-a3-F014
- id: `r3-a3-F014`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:193–194` (T007, T008) vs `contracts/engine-interface.contract.md:13–16` (C-01, C-02, C-04, C-05, C-06)
- statement: Task 承载 lists on the green-claiming rows T007/T008 omit FR references cited by the clauses they claim: T007 green-claims C-01/C-02/C-04 (FR-003,FR-023 / FR-004,FR-010 / FR-004,FR-008) but 承载 lists only FR-003, FR-004; T008 green-claims C-05/C-06 (FR-004, FR-010) but 承载 lists only FR-004.
- evidence: T007 L193 承载 `FR-003、FR-004、SC-001`, greens C-01/C-02/C-03/C-04; T008 L194 承载 `FR-004、SC-001`, greens C-05/C-06; clause tags at engine-interface L13–L18. Global FR coverage is intact (all FR-001…FR-028 appear at least once across the 48 rows — verified by extraction), so this is traceability-only.
- propagation_surface: tasks → implementation traceability / coverage accounting

## Coverage accounting (recomputed, read-only)

- Contract clause closure: 5 files / 42 clauses, ids contiguous C-01…C-42, unique 42 (`md-bold-closed` bullet form).
- `[green:]` claims: 42 claims / 42 clauses; no duplicate, no missing; per-contract monotonic order verified true for all 5 files.
- FR coverage in contracts: union of 5 header `**FR 覆盖**` lists = FR-001…FR-028 (28/28); clause-level `(FR-…)` tags equal each file's header set.
- Task rows: 48 (`T001`…`T048`, no gaps); every row carries a 承载 clause; FR-001…FR-028 and SC-001…SC-009 all appear at least once.
- `[blockedBy]`: 0 bad refs, 0 cycles, 0 forward refs; defects recorded in F002/F003 (missing edges, not malformed edges).
- EAS arithmetic: 292 = 13 + 267 + 10 + 2 verified; feature-delivery 267 = 255 fan-out (87 compiled + 108 per-tool copies + 60 skill mirrors) + 12 non-fan-out explicit members, consistent with rows 14–37 (accounting-cell defects in F004).
- Plan-derived sources (EAS member names, Mirror Obligations 7+1 rows, Fact Impact Sweep 13 entries, requirements FR/SC text, SC `**Path**` markers): cross-domain — not used as judgment basis (see notes below).

## Cross-domain notes (not findings; out of read domain)

- `[[STR-001]]`…`[[STR-006]]` placeholders in the 5 contracts/tasks are not defined inside this read domain (expansion resides in requirements/plan; unresolvable here).
- Mirror path `.specify/skills/sdd-loop-driver/references/stage-prompts.md` (tasks L68/L281) vs source path `skills/external/sdd-loop-driver/references/stage-prompts.md` (tasks L67/L249; C-30): whether the runtime mirror flattens `external/` is a repository-structure fact outside this read domain.
- plan.md/requirements.md/data-model.md/quickstart.md/checklists were not read; no conclusions drawn from their content.
