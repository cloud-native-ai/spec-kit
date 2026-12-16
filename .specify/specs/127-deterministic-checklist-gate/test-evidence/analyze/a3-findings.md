# Analyze Round 1 — analyze-a3 Findings

- Line: `127-deterministic-checklist-gate` / Run: `r20261216T075306Z-127a` / Package: `analyze-a3`
- Read domain: `.specify/specs/127-deterministic-checklist-gate/contracts/` (5 files), `.specify/specs/127-deterministic-checklist-gate/tasks.md`, `.specify/constitution.md`; caliber owners: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Write surface: `.specify/specs/127-deterministic-checklist-gate/test-evidence/analyze/a3-findings.md` (only file written)
- Concurrency: `requested=24` · `effective=1` · `effective_reason=single-unit`
- Severity counts: **C=2 · H=2 · M=6 · L=4** (total 14)
- Anomaly line: 未发现异常

## Findings

### a3-F001
- id: a3-F001
- severity: HIGH
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:180` (T003), `:181` (T004), `:218` (T021), `:219` (T022); `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:14` (C-22); `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:12` (C-37)
- statement: No task authors the three lint rules' red/green fixtures or the lint-mode parity subset; T021/T022 verify subsets that T003/T004 never assign.
- evidence: T003 (tasks.md:180) enumerates fixtures for `chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`, soft-cap and interface probes only — no mention of `scope-predicate-drift` / `modal-verb-consistency` / `credential-channel-cross-reference` fixtures; T003 承载 line lists `FR-003…FR-009、FR-014` (no FR-010…FR-013). T004 (tasks.md:181) names `--lint <RULES>` in the surface but no lint-mode parity assertions (multi-rule/comma/all dedupe, rule-name labels). T021 (tasks.md:218) says "run the lint fixture subset of read-only `tests/unit/test_validate_checklist.py`"; T022 (tasks.md:219) says "run the lint-mode subset of read-only `tests/contract/test_checklist_validator.py`" — both presume fixtures no task creates. Plan-Derived Coverage row 38/39 (tasks.md:78-79) assigns sole ownership of these test files to T003/T004. C-22 requires ≥1 red/green fixture per lint rule via `run-tests.sh`; C-37 requires `tests/unit/test_validate_checklist.py` to cover `FR-004…FR-013` red/green fixtures.
- propagation_surface: `tests/unit/test_validate_checklist.py` + `tests/contract/test_checklist_validator.py` → T006 red run, T021/T022 verification, C-22/C-37, FR-009–FR-013

### a3-F002
- id: a3-F002
- severity: HIGH
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9` (C-17); `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15); `.specify/specs/127-deterministic-checklist-gate/tasks.md:200` (T014), `:215` (T018)
- statement: The closed sets `QUESTION_AUXILIARIES` and `PREDICATE_LEADERS`, on which deterministic `subject` extraction depends, are named as constants but their members are never enumerated anywhere in the contracts.
- evidence: C-17 explicitly enumerates `QUANTIFIERS` and `CONDITION_LEADERS`, but for question-form subjects only says "取首助动词 `QUESTION_AUXILIARIES` 之后至首个 `PREDICATE_LEADERS` 词之前的主体短语" without listing either set (lint-rules.contract.md:9). C-15 lists both names among constants whose sole definition is the engine module (check-rules.contract.md:16) without values. T014 (tasks.md:200) and T018 (tasks.md:215) also name them only. Two conforming implementations can therefore produce different subjects and different `scope-predicate-drift` verdicts; fixtures/tests cannot pin membership from the contract.
- propagation_surface: `scripts/python/validate-checklist.py` (`scope-predicate-drift`) + unit/contract fixtures → C-17/C-37, FR-011

### a3-F003
- id: a3-F003
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:278` (T037), `:282` (T041), `:294` (T042), `:307` (T046), `:324` (Phase dependency narrative)
- statement: The explicit `[blockedBy]` graph omits the US3 and US4 tasks from the closure of every downstream verification/closure task, contradicting the narrative that US7 depends on US3/US4 completion.
- evidence: T037 is `[blockedBy: T033,T036]`; T033 ← T032 ← T031 ← T029,T030 ← T028 ← T016 ← T015…T007 ← T006 ← T003/T004/T005; T036 ← T035 ← T034 ← T006. Computed transitive closure of T037 (size 23), T041 (27), T042 (28), T045 (31), T046 (32), T048 (34) contains none of T017–T027; e.g. T020 (lint implementation), T022 (lint interface verify), T027 (US4 guard verify) are absent. Yet line 324 says "US7 (Phase 8): 依赖 US3/US4/US5/US6 全部内容编辑完成（T033/T036）", and T037 (line 278) runs all three guard modules "confirm all pass with zero failures", T042 (line 294) audits the whole change set including US3/US4 edits. All dependencies are concrete and acyclic, but the declared graph allows T037/T041/T042 to be scheduled before US3/US4 edits.
- propagation_surface: tasks → implementation execution order / T037, T041, T042, T045, T046, T048 → GATE-1, SC-007, SC-009 evidence

### a3-F004
- id: a3-F004
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:8`, `:37`, `:85` (row 45), `:92` (Fact Impact Sweep)
- statement: Fact Impact Sweep accounting is internally inconsistent: it claims 7 affected fact entries, but only 6 distinct F-ids are mapped, and F12 is omitted from the affected list although row 45 cites it.
- evidence: Lines 8 and 37 state "Fact Impact Sweep affected 7 test files / 7 fact entries". Coverage rows 41–47 cite fact ids F6, F7, F7, F8, F10/F12, F5, F5 (tasks.md:81-87); distinct affected ids = {F5, F6, F7, F8, F10, F12} = 6. Line 92 says "F1–F4 / F9 / F11 / F13 全部 coincidental … F5 / F6 / F7 / F8 / F10 的 affected 条目已全部映射到 T038" — omitting F12 (cited at tasks.md:85) and not accounting for the claimed 7th entry. Recomputable by grepping `F[0-9]+` over lines 81–92.
- propagation_surface: tasks → T038 re-pin scope, plan Fact Impact Sweep traceability, SC-007 evidence

### a3-F005
- id: a3-F005
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15); `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:11` (C-27); `.specify/specs/127-deterministic-checklist-gate/tasks.md:200` (T014), `:231` (T023), `:182` (T005)
- statement: C-15's obligation that the checklist template reference only the methodology owner page is carried by no authoring task or guard; T014's C-15 green claim covers engine constants and methodology narrative only, and T023 edits the template only for reader lines.
- evidence: C-15 says "checklist 模板、技能正文与命令模板只按指针引用方法指引 owner 页" (check-rules.contract.md:16). T014 (tasks.md:200, `[green: …#C-15]`) lists constants + "methodology narrative references path + constant name only"; it is in Phase 3 before T026/T028/T029 and never mentions `templates/checklist-template.md`. T023 (tasks.md:231) only adds `**Readers**:` / `**Reading scenario**:` and says "existing sections and sample skeleton preserved"; T028/T029 converge skill/command wording only. T005 (tasks.md:182) asserts template reader lines, neutrality and methodology pointer-only; it has no assertion on the template's threshold/vocabulary wording.
- propagation_surface: `templates/checklist-template.md` (and mirror) → FR-014, C-15/C-27, T005 guard coverage

### a3-F006
- id: a3-F006
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:32` (GATE-4), `:307` (T046); `.specify/constitution.md:325` (Principle VII Pre-Status-Flip Gate)
- statement: GATE-4's selector depends on a `**Path**` marker "in verification.md" whose location/format no in-domain task defines, and GATE-4 checks only the four final-path SC statuses while Constitution VII requires a status line for every SC.
- evidence: GATE-4 (tasks.md:32) says "in `…/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004) has `SC-NNN_status=pass`". T046 (tasks.md:307) instructs "write one `SC-NNN_<field>=<value>` block per SC-001…SC-009 with named evidence pointers (final-path SC-001…SC-004 read `SC-NNN_status=pass`; supporting SC per measured readings)" — no `**Path**` marker field or exact grammar is specified, and no requirement that SC-005…SC-009 carry a `SC-NNN_status=` line (supporting SC "per measured readings"). Constitution VII (constitution.md:325) requires "a status line for every Success Criterion in `verification.md`" before the Planned→Implemented flip. GATE-4 as written is therefore not fully decidable from the in-domain format and under-checks the constitutional condition.
- propagation_surface: `verification.md` / GATE-4 → T046/T048, Pre-Status-Flip Gate (Principle VII)

### a3-F007
- id: a3-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:10` (C-09), `:11` (C-10); `.specify/specs/127-deterministic-checklist-gate/tasks.md:196` (T010)
- statement: The traceability check requires `C-nnn` contract-clause anchors to resolve when `requirements.md` parses, but neither the contract nor T010 defines where contract clauses are located or parsed from.
- evidence: C-09 admits "契约条款锚 `C-nnn`" as a trace element; C-10 says "`requirements.md` 可解析时，被引用的 FR/SC/§/US/Edge Case/契约锚 MUST 解析到需求定义或章节，悬空引用按 error 报告" (check-rules.contract.md:10-11). Contract clauses C-01…C-42 live in `contracts/*.md`, not in `requirements.md`; C-10 specifies no spec-dir discovery rule, file set, or clause-definition syntax (e.g. `- **C-NN** (slug):`). T010 (tasks.md:196) repeats the wording without a lookup mechanism. The engine and fixtures cannot deterministically decide whether `C-001` is dangling.
- propagation_surface: `scripts/python/validate-checklist.py` (`traceability`) + T003 dangling-anchor fixture → C-09/C-10/C-37

### a3-F008
- id: a3-F008
- severity: MEDIUM
- category: duplication
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:15` (C-14); `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:10` (C-26)
- statement: Soft-cap semantics are restated near-verbatim in two contracts (C-14 and C-26) with no cross-reference, creating two normative copies that can drift.
- evidence: Both clauses state: value owned solely by `SOFT_CAP_ITEMS`; ≤ cap needs no declaration; over cap requires non-empty `**Overflow**:` in header meta block before first `##` with reason+coverage map; valid declaration yields zero finding; undeclared over-cap yields `soft-cap-overflow-undeclared` warning; no second numeric hard cap; historical dated checklists not rescanned. Compare check-rules.contract.md:15 and template-methodology-wiring.contract.md:10. Similar cross-contract restatements exist for degraded repo behavior (C-04 ↔ C-13, engine-interface.contract.md:16 vs check-rules.contract.md:14) and the validator JSON evidence path (C-28 ↔ C-30, template-methodology-wiring.contract.md:12,14).
- propagation_surface: contracts → methodology owner page + validator behavior/tests (C-14, C-26, C-27)

### a3-F009
- id: a3-F009
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:54` (row 14), `:90` (row 50), `:73-76` (rows 33–36)
- statement: Plan-Derived Coverage owning-task lists are incomplete for several entries.
- evidence: Row 14 (`scripts/python/validate-checklist.py`, produce) lists T007, T009–T015, T018–T020 but omits T008 (`tasks.md:194`, "Implement report assembly in `scripts/python/validate-checklist.py`") and T017 (`tasks.md:214`, "Implement the `--lint <RULES>` selection mode in `scripts/python/validate-checklist.py`"). Row 50 (evidence-sink class) lists 20 tasks but omits T039 and T040, which write `test-evidence/init-distribution.txt` and `test-evidence/mirror-parity.txt` (`tasks.md:280,281`). Rows 34–36 (`.github/prompts`, `.opencode/command`, `.qoder/commands`) list only T031 although T029 regenerates all four per-tool command directories (`tasks.md:248`; only row 33 lists T029).
- propagation_surface: Plan-Derived Coverage accounting → T042 scope-closure audit / EAS evidence traceability

### a3-F010
- id: a3-F010
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:169-170` (T001/T002), `:231` (T023), `:233` (T025), `:249` (T030), `:322`, `:339-342`
- statement: `[P]` task markers contradict the Parallel Opportunities / Phase Dependencies narrative.
- evidence: Line 167 and line 339 say T001 and T002 can run in parallel, but T002 (`tasks.md:170`) carries no `[P]` (only T001 does). Line 341 says T023 and T025 can proceed in parallel, but neither row carries `[P]` (`tasks.md:231,233`). Line 322 says T030 is independent of T028/T029, yet T030 has no `[P]` (`tasks.md:249`) and line 342 says all remaining rows share the same source file/generator input/gate sequence → serial, which is false for T030 (writes `stage-prompts.md` + boundary record) vs T028/T029.
- propagation_surface: tasks → dispatch parallelism eligibility (serial default still safe)

### a3-F011
- id: a3-F011
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15); `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:13` (C-29); `.specify/specs/127-deterministic-checklist-gate/tasks.md:247` (T028), `:248` (T029)
- statement: Pointer targets diverge between C-15 and C-29/T028/T029: C-15 routes template/skill/command consumers only to the methodology owner page, while C-29 and the tasks require pointing to both the methodology owner page and engine constants.
- evidence: C-15: "checklist 模板、技能正文与命令模板只按指针引用方法指引 owner 页" (check-rules.contract.md:16). C-29: "只指向方法指引 owner 与引擎常量" (template-methodology-wiring.contract.md:13). T028: "to pointers to the methodology owner page and engine constants" (tasks.md:247); T029: "to owner pointers (methodology owner page + engine constants)" (tasks.md:248). Two readings of which targets are permitted for skill/command carriers cannot both be settled from the texts.
- propagation_surface: create-checklist skill body + command template wording → T028/T029/T005 guard assertions

### a3-F012
- id: a3-F012
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:234` (T026); `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15); `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9` (C-17)
- statement: T026's enumerated engine-constant citation list omits `QUESTION_AUXILIARIES` and `PREDICATE_LEADERS`, although C-15/C-17 define them as closed engine constants used by the lint narrative T026 must carry.
- evidence: T026 (tasks.md:234) lists 10 constant names (`FORBIDDEN_LEADING`, `TRACE_MARKERS`, `MODAL_VERBS`, `CREDENTIAL_TERMS`, `CHANNEL_TERMS`, `QUANTIFIERS`, `CONDITION_LEADERS`, `TRACEABILITY_FLOOR_PERCENT`, `SOFT_CAP_ITEMS` plus the script path) and explicitly says "without restating a second vocabulary/threshold list". C-15's closed constant roster (check-rules.contract.md:16) includes `QUESTION_AUXILIARIES` and `PREDICATE_LEADERS`, and C-17 (lint-rules.contract.md:9) depends on both for `subject` extraction.
- propagation_surface: `shared/guidelines/checklist-methodology.md` rule narrative → T026/T005 guard / C-27

### a3-F013
- id: a3-F013
- severity: CRITICAL
- category: constitution-conflict
- artifact: `.specify/constitution.md:684-694` (Principle XXVI); `.specify/specs/127-deterministic-checklist-gate/tasks.md:169` (T001), `:232` (T024), `:280` (T039), `:294` (T042), `:387` (commit granularity)
- statement: The tasks flow mandates writes, scratch directory creation and committing but carries none of Principle XXVI's two mandatory checkpoints (ignore-state check before first write; candidate-path gate before staging/committing).
- evidence: Constitution XXVI: "flows MUST query state with `git check-ignore` and MUST NOT build a second matcher"; "flows MUST check ignore state before the first write and MUST gate candidate paths before staging or committing; a violation MUST show the path and the reason" (constitution.md:686,692-694). Tasks T001 (`tasks.md:169`) is the first write before any implement edit; T024/T039 (`tasks.md:232,280`) create scratch under `.specify/.tmp/`; T042 (`tasks.md:294`) audits the change set only via `git status --porcelain` after the fact; line 387 states "只提交本特性产物" with no ignore/candidate gate; a grep for `gitignore|git check-ignore` over `tasks.md` and all 5 contract files returns 0 matches (constitution-only hits). No pointer to `.specify/shared/guidelines/gitignore-discipline.md` appears in the tasks or contracts.
- propagation_surface: entire implement flow writes/staging/commit (T001–T048), T042 scope-closure audit

### a3-F014
- id: a3-F014
- severity: CRITICAL
- category: constitution-conflict
- artifact: `.specify/constitution.md:322-327` (Principle VII Pre-Status-Flip Gate); `.specify/specs/127-deterministic-checklist-gate/tasks.md:308` (T047), `:309` (T048)
- statement: T047 updates the lifecycle status carriers before T048 runs the Completion Gate final re-validation, inverting the Pre-Status-Flip Gate order mandated by Principle VII.
- evidence: Constitution VII: "**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`" (constitution.md:325). T047 (`tasks.md:308`, blockedBy T046) updates `.specify/features/127-deterministic-checklist-gate.md` (Status Tracking implement row) and the 127 row of `.specify/features.md` "status per implement closure reading"; T048 (`tasks.md:309`, `blockedBy: T047`) is "Completion Gate final re-validation: run GATE-1…GATE-5 check commands … record readings". Thus the status write happens while T047/T048 remain unvalidated task rows and before GATE-1…GATE-5 are re-run; the gate that must precede a Planned→Implemented flip is executed only afterward.
- propagation_surface: feature lifecycle status carriers (`.specify/features.md`, `.specify/features/127-deterministic-checklist-gate.md`) + GATE-1…GATE-5 / T048

## Coverage & Consistency Summary (in-domain, recomputable)

- **Clause closure**: 5 contracts total 42 clauses, ids C-01…C-42 contiguous, slugs unique; per-file counts 7 (engine-interface) + 9 (check-rules) + 7 (lint-rules) + 9 (template-methodology-wiring) + 10 (adjacent-distribution-guard) = 42. Each contract header `**FR 覆盖**` equals the union of FR ids in its clause bodies (adjacent body additionally mentions FR-004/FR-013 only inside C-37 range "FR-004…FR-013"). No dangling intra-contract clause reference found (C-27's C-08…C-12/C-17…C-21 ranges resolve).
- **Green claims**: 42 `[green: contracts/<file>#<C-NN>]` claims extracted from tasks.md; each of C-01…C-42 claimed exactly once; within each contract the sequence is monotonic across task row order (zero duplicates, zero missing, zero out-of-order).
- **Task rows / FR / SC**: 48 task rows T001…T048, unique, single-line; every task has a `承载` segment; all 28 FR (FR-001…FR-028) and all 9 SC (SC-001…SC-009) appear in at least one task's 承载 list (FR-001 only T044; FR-011 only T018; FR-012 only T019; FR-013 only T020; FR-028 only T042; SC-008 T044/T046).
- **Dependencies**: every `[blockedBy]` names existing task ids, all point to lower-numbered tasks, no cycle; completeness gap recorded as a3-F003.
- **Tests Mode ON / red-first**: Tests Mode ON justified against Principle IV (executable engine, not template-only); T003–T005 author tests in Phase 2 before T006 red run; Phase 2 warning (`tasks.md:178`) blocks implementation/content edits until after T006. GATE-5 awk/grep conditions (A)–(E) parse and agree with T006's five-key block specification; no internal contradiction found.
- **GATE-1…GATE-5 decidability**: GATE-1 delegates baseline path/comparison to implement-feature SKILL § Test runs (cross-domain pointer; command shape `comm -13` empty is decidable); GATE-2 references T001 baseline ("six pairs" pre-edit vs T040's 7 touched pairs after new engine mirror) and three `--check` commands (decidable); GATE-3 exact grep on tasks.md (decidable; note T048 row-state timing not specified); GATE-4 selector/definition gap recorded as a3-F006; GATE-5 is mechanically defined by awk/grep checks.
- **EAS / Mirror Obligations table**: Basis arithmetic checks out (13+267+10+2=292); table has 50 rows where row 50 is explicitly a class row (not a 50th EAS member); row 14/50/34–36 owning-task gaps recorded as a3-F009; Fact Impact mismatch recorded as a3-F004. The claimed "1 no-mirror row" has no dedicated row/task in tasks.md (plan-side detail is cross-domain, not read).
- **Duplication**: see a3-F008.
- **Constitution alignment**: IV (Test-First) — aligned via Tests Mode ON + T003–T005 before T006 before implementation; no conflict found. VII — Pre-Status-Flip ordering conflict a3-F014; status-line-every-SC coverage gap a3-F006. IX — C-39/C-40 explicitly forbid new daemon/service/registry/second rule copy; no conflict found. XIV — contracts declare engine constants sole machine-readable owner and methodology/skill/command pointer discipline; no direct conflict found, pointer-target divergence noted a3-F011. XXI — C-02/C-23 extend script interface contract to read-only validator (stricter than REQUIRED set, permitted); no conflict found. XXVI — missing mandatory checkpoints a3-F013.

## Cross-domain references (annotated, NOT read as judgment basis)

- `plan.md` (commit `9be935a54`), `requirements.md` (28 FR / 9 SC claim), `quickstart.md` (S-1…S-4), `data-model.md` (E/I/V), `research.md` (Q1–Q8 / M-01…M-20 / C-D1…C-D6), `feature-ref.md`, `checklists/requirements.md`, `coverage-baseline.txt`, `.specify/features.md`, `.specify/features/127-deterministic-checklist-gate.md` were outside this package's read domain; counts (292 EAS, 7 mirror rows + 1 no-mirror, 7 fact entries, SC final-path set), feature-status reading, and plan/requirements consistency were not independently verified here — only the internal consistency of tasks.md's claims about them was checked.
- External-owner pointers referenced by domain artifacts (not read): `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary/§ Gates, `.specify/skills/internal/implement-feature/SKILL.md` § Test runs, `.specify/shared/guidelines/closed-set-claims.md`, `.specify/shared/definitions/commission-fidelity-definitions.md`, `.specify/templates/tasks-template.md` § Format, `.specify/shared/guidelines/gitignore-discipline.md`, `.specify/shared/guidelines/checklist-methodology.md`, `scripts/python/validate-checklist.py` and other implementation carriers.
