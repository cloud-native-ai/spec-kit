# analyze-r8-a3 findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate`
- run: `r20261216T075306Z-127a`
- package: `analyze-r8-a3`
- read domain: `contracts/*.md` (5 files / 42 clauses C-01…C-42), `tasks.md`, `.specify/constitution.md`
- mode: strictly read-only; full re-read (no inherited prior-round conclusions)
- concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- date: 2026-12-16

## Mechanical verification summary

- Contracts: 5 clause files, ids contiguous and unique C-01…C-42; header `**FR 覆盖**` equals clause-level FR tag union in every contract; every in-domain `C-NN` mention resolves within C-01…C-42.
- Tasks: 48 task rows T001–T048; 42 `[green:]` claims, 42/42 unique, no unknown target, no missing clause, within-contract order ascending (`adjacent` C-33→C-42; `check-rules` C-08→C-16; `engine-interface` C-01→C-07; `lint` C-17→C-23; `template-methodology` C-24→C-32).
- FR/SC coverage: 28/28 FR and 9/9 SC appear in task `承载` segments; no out-of-range FR/SC refs; every green-claiming task carries at least one FR from its claimed contract's `**FR 覆盖**`.
- Dependencies: all `[blockedBy]` ids exist; graph is acyclic; T001–T048 all present (T001/T002/T003/T004/T005 are roots).
- Tests Mode ON / red-first: T003–T005 authored before T006; T006 red run precedes all T007+ tasks transitively; GATE-5 inventory keys match T006's five-key record obligation.
- Constitution: no conflict found against Principles IV / VII / IX / XIV / XXI / XXVI or the workflow gates (Tests Mode ON justified for an executable engine; single-source constant ownership, script-interface via `script_interface_cli.py`, gitignore two checkpoints, Pre-Status-Flip ordering all aligned).
- GATE-1…GATE-4: each has a concrete check surface (name-level `comm -13`; three `--check` commands + `cmp`; literal zero-open `grep`; `final`-path SC status + smoke keys).

## Findings

### r8-a3-F001 — [MEDIUM] [inconsistency / 内部不一致]
- id: r8-a3-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:8,37,85,92`
- statement: The header and coverage-table preamble both claim "Fact Impact Sweep affected 7 test files / 7 fact entries", but the document's own table and sweep enumeration account for only 6 distinct affected fact-entry ids (or 5 named + 1 unclassified), and line 92 omits F12 entirely.
- evidence: Re-run `grep -nE '\bF([0-9]|1[0-9])\b' tasks.md`: table rows 41–47 (lines 81–87) carry `F6` (81), `F7` (82), `F7` (83), `F8` (84), `F10/F12` (85), `F5` (86), `F5` (87) ⇒ distinct affected ids = {F5,F6,F7,F8,F10,F12} = 6. Line 92 assigns `F1–F4 / F9 / F11 / F13` (7 ids) to `coincidental` and enumerates only `F5 / F6 / F7 / F8 / F10` (5 ids) as affected; F12 appears only at line 85 and in neither bucket. 7 + 6 = 13 ids (F1…F13 = 13), so a "7 affected fact entries" count cannot coexist with the document's own 7-coincidental + 6-affected accounting.
- propagation_surface: implement-stage Fact Impact Sweep / Plan-Derived Coverage accounting inherited from `tasks.md`

### r8-a3-F002 — [MEDIUM] [inconsistency / 内部不一致]
- id: r8-a3-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:231-235,321`
- statement: T027 verifies the entire US4 template/methodology subset (including "reader-face pass + mutation red", which depends on the template chain T023→T024), but its `blockedBy` declares only `T026` (end of the methodology chain); the template branch is not in T027's dependency closure.
- evidence: line 235 `T027 [US4] [blockedBy: T026] Verify US4 guards: run the template/methodology subset … confirm reader-face pass + mutation red, soft-cap convergence and rule/example assertions are green`; lines 231–234: `T023 [blockedBy: T006]` edits `templates/checklist-template.md`, `T024 [blockedBy: T023]` verifies template reader face, `T025 [blockedBy: T006]` edits methodology, `T026 [blockedBy: T025]`; line 321 states two parallel chains `模板链 T023 → T024；方法指引链 T025 → T026 → T027`. Dependency graph allows T027 to run once T025→T026 complete while T023/T024 are still open, yielding a false red on the template assertions T027 claims to verify. Missing at least an edge to T023 (or T024).
- propagation_surface: implement-stage task scheduling and US4 guard-verification evidence (`test-evidence/us4-guard-run.txt`)

### r8-a3-F003 — [MEDIUM] [underspecification / 欠指定]
- id: r8-a3-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:9,17`; `.specify/specs/127-deterministic-checklist-gate/tasks.md:195,201`
- statement: C-08 requires malformed item rows — explicitly including `缺 ID` — to be reported as item-level error findings, but the item-line form given in the same clause requires a `CHK###` token, and neither C-08, C-16's "item 候选行（含格式违规行）" nor T009/T015 defines the candidate-row recognition boundary for a checkbox line with no CHK id.
- evidence: C-08 (line 9): "识别围栏代码块外的 checkbox 条目行（`- [ ] CHK###` / `- [x] CHK###`；`- [X]` 接受）" and in the same sentence "畸形行格式（如缺空格或缺 ID）MUST 逐项报告 error finding". C-16 (line 17): "`scanned.items` 计数与 item 候选行（含格式违规行）一致" without defining candidate rows. T009 (line 195) repeats the same pair; T015 (line 201) repeats `scanned.items` equality without the rule. Two readings both fit the text: (a) every checkbox line outside fences is an item candidate (missing-ID becomes an error), or (b) only lines carrying the CHK token are candidates (missing-ID rows are never recognized). The choice changes error findings, `scanned.items`, and the 0-item exit-2 path (C-06/C-08).
- propagation_surface: `scripts/python/validate-checklist.py` (`chk-contiguous`, `item-scanning`) and `tests/unit/test_validate_checklist.py`

### r8-a3-F004 — [MEDIUM] [underspecification / 欠指定]
- id: r8-a3-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:10-11`; `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md:14-15`; `.specify/specs/127-deterministic-checklist-gate/tasks.md:196`
- statement: C-09 admits `契约条款锚 C-nnn` as a trace element and C-10 requires every referenced contract anchor to resolve (dangling → error), but the contract set never states the resolution source/target for `C-nnn` (requirements.md definitions vs `contracts/*.md` clauses) and the CLI surface offers no contracts path.
- evidence: check-rules C-09 (line 10) lists `契约条款锚 `C-nnn``; C-10 (line 11) says "`requirements.md` 可解析时，被引用的 FR/SC/§/US/Edge Case/契约锚 MUST 解析到需求定义或章节，悬空引用按 error 报告"; engine-interface C-02 (line 14) options are only `--requirements <path>` / `--repo <root>` / `--json` / `--lint <RULES>`; C-03 (line 15) derives only `requirements.md`; T010 (line 196) repeats the resolution MUST without naming a contract source. A `C-nnn` clause definition has no stated location under these inputs; implementer must guess where to resolve it.
- propagation_surface: `scripts/python/validate-checklist.py` (`traceability` anchor resolution) and `tests/unit/test_validate_checklist.py`

### r8-a3-F005 — [LOW] [coverage gap / 覆盖缺口]
- id: r8-a3-F005
- severity: LOW
- category: coverage gap
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:13`; `.specify/specs/127-deterministic-checklist-gate/tasks.md:247-248`
- statement: C-29 requires pointer convergence for three named surfaces/categories — `create-checklist 技能正文/description` and `templates/commands/checklist.md` for `追溯底线、禁起首、soft cap 数值表述` — but no task names the skill **description** or the command-template **forbidden-leading** wording; T028 covers skill body threshold wording, T029 covers only `≥80%` traceability and soft cap numeric copies in Outputs.
- evidence: contract line 13: "`create-checklist` 技能正文/description 与 `templates/commands/checklist.md` 中 checklist 口径表述（追溯底线、禁起首、soft cap 数值表述）MUST 按 owner 指针收敛"; T028 (line 247): "converge threshold wording (traceability floor, forbidden leading, soft cap) …" (no description); T029 (line 248): "converge the checklist threshold wording (the `≥80%` traceability and soft cap numeric copies in Outputs) …" (no forbidden-leading). No other task row mentions description or forbidden-leading convergence.
- propagation_surface: `skills/internal/create-checklist/SKILL.md` and `templates/commands/checklist.md` edits implemented via T028/T029

### r8-a3-F006 — [LOW] [inconsistency / 内部不一致]
- id: r8-a3-F006
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:90,280-281,307-308`
- statement: The Plan-Derived Coverage row 50 (evidence-sink class) owning-task list omits T039 and T040, both of which write files under `test-evidence/`, and includes T046/T047, whose writes land in `verification.md` (already owned by row 12), not in the evidence-sink class.
- evidence: row 50 (line 90) `Owning task(s)` = `T001, T002, T006, T016, T021, T022, T024, T027, T030, T032, T033, T036, T037, T041, T042, T043, T044, T045, T046, T047` (no T039/T040). T039 line 280 writes `test-evidence/init-distribution.txt`; T040 line 281 writes `test-evidence/mirror-parity.txt`. T046 line 307 and T047 line 308 write into `verification.md` (row 12, line 52: `verification.md | produce | T006, T046, T047`). The set of tasks writing under `test-evidence/` is derivable from task rows and contradicts the row-50 owner list.
- propagation_surface: none

### r8-a3-F007 — [LOW] [inconsistency / 内部不一致]
- id: r8-a3-F007
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/tasks.md:167,170,231,233,317,339,341,375`
- statement: The document declares T001/T002 (Phase 1) and T023/T025 (Phase 5) as parallelizable, and line 375 defines `[P]`-marked rows as the parallel set, but T002, T023 and T025 carry no `[P]` marker in their task rows.
- evidence: Parallel declarations: line 167 "两条 Setup 行写不同证据文件，可并行"; line 317 "T001 与 T002 写不同证据文件，可并行"; line 339; line 341 "T023（模板）与 T025（方法指引）写不同文件，可并行推进"; line 375 "标记 `[P]` 的行仅在写目标互不相交时可并行执行（Phase 1 证据文件、Phase 2 三个测试模块、Phase 5 模板与方法指引）". Actual markers: line 169 `T001 [P]`; lines 180–182 `T003/T004/T005 [P]`; line 170 `T002` (no `[P]`); line 231 `T023` (no `[P]`); line 233 `T025` (no `[P]`).
- propagation_surface: none

### r8-a3-F008 — [LOW] [underspecification / 欠指定]
- id: r8-a3-F008
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9-10`
- statement: C-17 requires three-dimension predicate extraction from both FR/SC definition lines and checklist items, but the `subject` extraction rule is defined only for definition lines and question-form items; a non-question checklist item has no subject-extraction rule, while C-18 compares the subject dimension between a referenced FR/SC and its checklist items.
- evidence: C-17 (line 9): "subject（定义行首个规范情态动词之前的主体短语；问句项取首助动词 `QUESTION_AUXILIARIES` 之后至首个 `PREDICATE_LEADERS` 词之前的主体短语；…）" — two branches only. C-18 (line 10): comparison pairs include "同一被引用 FR/SC 与其 checklist 项之间" and reports when "双端在某维均有非空提取值且归一化集合不等"; whether a non-question item yields a non-empty subject is left to implementation. T018 (tasks line 215) repeats the same wording without the missing branch.
- propagation_surface: `scripts/python/validate-checklist.py` (`scope-predicate-drift` extraction)

### r8-a3-F009 — [LOW] [ambiguity / 歧义]
- id: r8-a3-F009
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16`; `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md:13`; `.specify/specs/127-deterministic-checklist-gate/tasks.md:247`
- statement: C-15 says checklist template, skill body and command template reference only the methodology owner page "by pointer", while C-29 and T028 direct those same surfaces to point at both the methodology owner page and engine constants; the permitted pointer-target set differs between clauses for the same objects.
- evidence: C-15 (line 16): "checklist 模板、技能正文与命令模板只按指针引用方法指引 owner 页"; C-29 (line 13): "只指向方法指引 owner 与引擎常量"; T028 (line 247): "pointers to the methodology owner page and engine constants". Read as exclusive ("只"), C-15 excludes direct engine-constant references that C-29/T028 require/permit.
- propagation_surface: implement-stage edits of `skills/internal/create-checklist/SKILL.md` and `templates/commands/checklist.md`

## Cross-domain boundary notes (not used as judgment basis)

- `[[STR-001]]`…`[[STR-006]]` appear in contracts without an in-domain definition; assumed owned by requirements/plan placeholder registry (cross-domain, not read).
- Plan-derived figures (`Expected Artifact Set` 292 = 13+267+10+2; 255 fan-out members; Mirror Obligations 7+1 rows; Fact Impact Sweep 7 test files) are self-consistent internally except F001; `plan.md` itself was not read (cross-domain).
- `requirements.md` 28 FR / 9 SC counts were verified only as self-consistent with tasks' Premise Verification and contract reference ranges; `requirements.md` was not read (cross-domain).
- GATE-4's `final`-path subset SC-001…SC-004 and the `**Path**` marker format are cross-domain from requirements / `acceptance-hardening.md`; not re-verified here.
- `baseline-failed.txt` production is delegated to implement-stage E2 ledger / implement U4 per C-38, GATE-1, DoD-4; no task row in tasks.md executes the `--full --names-out` command itself (owner page outside read domain, not adjudicated).
- tasks.md line 12 records concurrency `effective=not_evaluated`; this packet's single-unit reading is `effective=1`. The concurrency schema owner (`effective-concurrency.yaml`) is outside the read domain, so this is recorded as a boundary note, not a finding.

未发现异常；无就地修复。
