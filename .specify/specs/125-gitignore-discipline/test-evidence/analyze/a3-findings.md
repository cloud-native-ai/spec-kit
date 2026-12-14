# analyze-a3 findings — 125-gitignore-discipline

- line `125-gitignore-discipline` / run `r20261214T125243Z-125a` / package `analyze-a3`
- scope (read-only): `contracts/` (5 files, C-01…C-24), `tasks.md`, `.specify/constitution.md`
- status: Round 1 detection (no validation wave performed in this bounded package)

## Findings

### a3-F001 — HIGH — inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:15` (C-11), `:13` (C-09); `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:11` (C-20(b))
- statement: C-11 verdict order uses default `[[STR-001]]` (`git check-ignore`, and C-09 explicitly forbids `--no-index`) to decide `ignored`; C-20(b) requires a staged path covered by `.gitignore` without authorization to yield verdict `ignored` (exit 1). A staged path is in the index/tracked; default `git check-ignore` does not report tracked entries (C-11 itself needs `--no-index` to derive `tracked-ignored`), so under C-11 that candidate cannot receive `ignored` (it falls to `intended` / `unignored-undeclared`). The two clauses impose mutually exclusive verdicts on the same object.
- evidence: recomputable from clause literals — C-11 "先判是否被默认 [[STR-001]]（`git check-ignore`）匹配"; C-09 "不传 `--no-index`"; C-11 tracked-ignored derivation "`git check-ignore --no-index --stdin -z`"; C-20(b) "暂存被 `.gitignore` 覆盖且无记录强制添加授权的路径 → `ignored` 拒绝（exit 1）".
- propagation_surface: `scripts/python/gitignore-gate.py` classify verdict + `tests/contract/test_gitignore_discipline.py` FR-013(b) fixture → `verification.md` SC-002 / GATE-1

### a3-F002 — HIGH — inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/governance-landing.contract.md:16` (C-06); `.specify/specs/125-gitignore-discipline/tasks.md:214` (T018); `.specify/constitution.md:15`, `:17`, `:33-34`
- statement: C-06 and T018 assume `DOUBLE_LANDING_WATCHLIST` baseline length 11 and instruct appending `Gitignore Discipline (忽略纪律)` as the last (12th) entry (`11→12`). The live constitution's 1.22.0 Sync Impact Report records the expected post-follow-up readings as `24 / 25 / 17, watchlist 12` (Commission Fidelity already occupies the 12th entry), and its follow-up TODO explicitly includes "watchlist"; premise measurements confirm the follow-up landed (`TEMPLATE_COUNT=24`, `LIVE_COUNT=25`, `COMMAND_COUNT=17`, version `1.22.0`). The baseline should therefore be 12 and the new entry the 13th (`12→13`); the stated `11→12` / "12th" is off-by-one or silently omits a watchlist entry.
- evidence: `constitution.md:15` "expected readings after the follow-up: 24 / 25 / 17, watchlist 12"; `constitution.md:33-34` previous watchlist `10 → 11`; `tasks.md:94-101` premise shows `TEMPLATE_COUNT = 24`, `LIVE_COUNT = 25`, `COMMAND_COUNT = 17`, `1.22.0`; `contracts/governance-landing.contract.md:16` "`DOUBLE_LANDING_WATCHLIST` 11→12…须为末条"; `tasks.md:214` "last (12th) entry".
- propagation_surface: `tests/contract/test_constitution_double_landing.py` re-pin → implementation / SC-004 / GATE-1

### a3-F003 — HIGH — inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:14` (C-23); `.specify/specs/125-gitignore-discipline/tasks.md:74`, `:125`, `:231`
- statement: C-23 defines the evidence-sink class only as "本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件". `coverage-baseline.txt` resides at the spec root and is neither; yet T002 produces it, Plan-Derived Coverage row 34 lists it as evidence-sink class and explicitly says "not an EAS member", and T026 audits it under that class. The contract and tasks disagree on membership of a mandatory produced path; under C-23's own formula the T026 change set contains a violation (or the contract's evidence-sink set is incomplete).
- evidence: `grep -n coverage-baseline` over contracts/ returns 0 hits; over tasks.md returns `:74`, `:125`, `:231` (row 34 entry includes `coverage-baseline.txt`, note "not an EAS member"; T002 writes it; T026 classifies paths as evidence sink class including `coverage-baseline.txt`).
- propagation_surface: `tasks.md` T026 scope-closure audit → `verification.md` SC-009 / SC-010

### a3-F004 — HIGH — underspecification
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:14` (C-23); `.specify/specs/125-gitignore-discipline/tasks.md:41-74`, `:231`
- statement: C-23's containment claim says the allowed-delta set is "derived from edited sources (`templates/`/`shared/`/`scripts/`/`skills/`) plus `sync-mirrors.py` and `generate-instructions.sh` dependency maps, and covers Expected Artifact Set classes (standard-spec-stage, feature-delivery incl. mirrors, pinned-test, lifecycle-target)". That fan-out does not mechanically derive hand-authored EAS members (live `.specify/constitution.md`, `.specify/instructions.md`, `.specify/features.md`, `.specify/features/125-*.md`, pinned tests, spec-stage docs) nor evidence-sink files; "并覆盖 Expected Artifact Set 的各类成员" is an assertion without a derivation rule. The allowed-delta set is not mechanically derivable, failing the Closed-Set Claims mechanical-derivation requirement C-18/C-23 invoke.
- evidence: `contracts/guard-and-wiring.contract.md:14` derivation clause; Plan-Derived Coverage rows 13/15/16/18/25/28-33 are hand-authored or re-pinned (not outputs of the two generators); T026 asks to classify paths as EAS/evidence/violation rather than compute an allowed set from edited-source fan-out; `grep` of rows shows mirror rows 14/17/20/22/24/26 are the only generator-derived ones.
- propagation_surface: `tasks.md` T026 scope-closure audit / `verification.md` SC-009 containment claim

### a3-F005 — HIGH — coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:32` (GATE-4), `:51` (EAS row 11), `:234` (T029), `:235` (T030)
- statement: GATE-4 requires `verification.md` to contain `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=` (existing non-empty path) plus `SC-NNN_status=pass` for final-path SCs. No task produces the smoke-record keys: `grep -in smoke` matches only GATE-4, and EAS row 11's owning tasks (T005/T017/T026/T029/T030) do not mention smoke; T029 specifies only SC status lines/evidence pointers, not the smoke fields nor the exact `SC-NNN_status=` key syntax GATE-4 greps. GATE-4 is unsatisfiable from the declared task outputs unless improvised.
- evidence: `grep -n -i smoke tasks.md contracts/*.md` → only `tasks.md:32`; row 11 line 51; T029 line 234 content; GATE-4 line 32 exact keys.
- propagation_surface: `verification.md` → Completion Gate GATE-4 / T030

### a3-F006 — MEDIUM — coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:15` (C-24); `.specify/specs/125-gitignore-discipline/tasks.md:232` (T027), `:29` (GATE-1)
- statement: C-24 names five scan surfaces requiring zero new violations: confirmation-gate scanner, bilingual literal guard, schema column-set scan, fast-fail heading scan, closeout unique-owner scan. Tasks name execution only for `scan-temp-usage.py` and `scan-confirmation-gates.py` (T027); no task names the other four surfaces, their commands, or a test module carrying them; GATE-1's 10-module list does not identify them. If they are embedded in existing test modules, the mapping is unstated; otherwise verification is missing.
- evidence: `grep -nE '双语|schema|closeout|标题扫描' tasks.md` → 0 hits; T027 line 232 lists only the two scan scripts; C-24 line 15 literal list.
- propagation_surface: T027 self-hosting closure → `verification.md` SC-007

### a3-F007 — MEDIUM — inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:230` (T025), `:231` (T026), `:234` (T029), `:251`, `:265`
- statement: T025 is `[P]`, writes `notes/quickstart-run.md`, and has no dependents/blockedBy. T026 scope audit is blocked only by T023,T024 (not T025) and T029 verification close by T026,T027,T028 (not T025); Parallel Opportunities (line 265) explicitly allows T025 to run in parallel in Phase 9. Thus the scope change-set audit and SC closure can complete before T025's file exists, making the SC-009 change-set list stale (no gate re-runs the audit after T025). Dependency bullet line 251 is also self-referential: "范围审计与自托管收口在 T024/T026/T027 之后" names T026/T027 themselves and omits T025.
- evidence: task tags at lines 230/231/234; line 265 "T025 写 `notes/quickstart-run.md`，不与其他行共享写目标，可并行"; line 251 literal. `grep 'blockedBy' tasks.md` confirms no `blockedBy` edge to T025.
- propagation_surface: task execution order → T026 scope-closure / T029 verification closure / SC-009, SC-010

### a3-F008 — MEDIUM — ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:12-14` (C-08, C-09, C-10)
- statement: The closed CLI grammar leaves exit-code behavior undecided: (a) C-08 defines one closed option set for both actions but never states whether a declared option inapplicable to the chosen action (e.g. `check-ignore --intended X`, `check-ignore --authorization-file F`) must exit 2 or be ignored; (b) no precedence when a help/version flag coexists with an unknown option ("标志在场时 MUST 先于任何动作回答" vs "未知选项/未知动作 MUST 以 exit 2 拒绝"); (c) missing action, missing option value, repeated `--repo` unspecified; (d) C-09 validates only empty/absolute/`..`/both-selectors while C-10 adds no-leading-`/`, no trailing `/`, non-empty, no `..` component — check-ignore behavior for trailing `/`, `.` components and duplicate paths is unspecified.
- evidence: quote C-08 closed options + help-precedence + unknown-option exit 2; compare C-09 validation sentence with C-10 validation sentence; tasks T011/T012 repeat both without resolving.
- propagation_surface: gate script option parser / exit codes + `tests/contract/test_gitignore_discipline.py` fixtures

### a3-F009 — MEDIUM — ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:16` (C-12)
- statement: C-12 says each JSONL line MUST be a JSON object with exactly four non-empty string keys, and "文件不可读或 JSON 不可解析 MUST exit 2"; separately "字段缺失/多余、空值、自我授权、不可解析的 record 路径或非法时间戳 MUST 使该记录无效并按「无授权」拒绝（不 abort 运行）". For a syntactically valid JSON line that is not an object (array/string/number/null), or an object with non-string values, it is unspecified whether this is "JSON 不可解析" (exit 2) or a shape-invalid record (deny without abort); whitespace-only `reason` / `user:` tail also ambiguous under "非空字符串".
- evidence: compare the two C-12 clauses (exit 2 vs invalid-record no-abort) against "每行 MUST 为 JSON 对象，恰含封闭四键…（均非空字符串）"; T012 repeats unreadable/unparseable → exit 2 and invalid fields → no authorization without resolving non-object/wrong-type lines.
- propagation_surface: authorization-record validator in `scripts/python/gitignore-gate.py` + C-12 guard fixtures

### a3-F010 — MEDIUM — ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:14` (C-23); `.specify/specs/125-gitignore-discipline/tasks.md:74`, `:231`
- statement: The evidence-sink predicate "带日期证据文件" is not mechanically decidable: filename date vs content date vs any dated-record artifact yield different sets. Most task-written evidence filenames are undated (`verbatim-check-implement.txt`, `us1-guard-run.txt`, `mirror-parity.txt`, `scope-closure.txt`, etc.), while row 34 and T026 classify the whole `test-evidence/` and `notes/` directories as the class. This is an undefined aggregate predicate in a containment claim (C-23 requires "零未定义聚合词").
- evidence: C-23 line 14 phrase "本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件"; task filenames at T003/T007/T009/T013/T015/T016/T022/T023/T024/T026 (lines 126/148/161/176/189/201/218/219/229/231) lack date tokens; row 34 line 74 and T026 line 231 enumerate directories, not dated files.
- propagation_surface: T026 scope-closure audit → `verification.md` SC-009

### a3-F011 — MEDIUM — coverage-gap
- artifact: `.specify/constitution.md:300-303` (Principle VII Workflow Gates — Pre-Status-Flip Gate); `.specify/specs/125-gitignore-discipline/tasks.md:32` (GATE-4), `:234` (T029)
- statement: Constitution VII requires the Planned→Implemented gate to require zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`. T029 mandates one status line per SC-001…SC-010, but Completion Gate GATE-4 only checks final-path SCs (SC-001 / SC-002 / SC-003) for `SC-NNN_status=pass` plus the smoke record; it never checks status-line existence for supporting-path SC-004…SC-010. GATE-3 checks only task rows, so a missing SC-004…010 status line fails no Completion Gate command.
- evidence: `constitution.md:303` "requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`"; GATE-4 check text at `tasks.md:32` limits status check to final-path criteria; T029 line 234 requires all 10; GATE-3 line 31 only greps task rows.
- propagation_surface: `verification.md` SC status lines → T030 / status-flip gate

### a3-F012 — LOW — ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:14` (C-10), `:17` (C-13)
- statement: In non-git context, C-10 says classify stdout is a single-line JSON envelope `{"results":...,"findings":...}` and exit 2, adding "非 git 时 stdout 不输出放行判决"; C-13 says classify exit 2 + non-git declaration. It is unspecified whether stdout is empty, an empty-results/findings envelope, or per-path verdicts `non-git` (a value in check-ignore's closed three-value set but not in classify's closed four-value verdict set). Guard fixtures can diverge.
- evidence: quote C-10 output MUST and non-git clause; C-11 closed verdicts `intended`/`ignored-authorized`/`ignored`/`unignored-undeclared` (no `non-git`); C-13 degradation; T012 line 175 "stderr declares `non-git`, no allow verdict on stdout" without output shape.
- propagation_surface: `scripts/python/gitignore-gate.py` classify non-git path + FR-017 guard fixtures

### a3-F013 — LOW — inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/input-and-verbatim.contract.md:5`, `:12`, `:18` (C-01); `.specify/specs/125-gitignore-discipline/tasks.md:126` (T003)
- statement: C-01's verifiable criterion names `test-evidence/verbatim-check.txt` and the plan Summary fidelity ledger (`carried / renamed / dropped`), while its sole green task T003 writes `test-evidence/verbatim-check-implement.txt` and re-verifies only the `**Input**` quote. No task relates the two filenames or verifies the plan Summary fidelity ledger; the clause-to-green-task evidence anchor is loose (out-of-domain plan/evidence existence not checked here).
- evidence: C-01 载体 line 5 and clause line 12 names `test-evidence/verbatim-check.txt`; trace row line 18 "fidelity ledger 见 plan.md § Summary"; T003 line 126 writes `test-evidence/verbatim-check-implement.txt`; `grep fidelity tasks.md` → 0 hits; `grep verbatim-check tasks.md` → only T003 path.
- propagation_surface: FR-001 / SC-008 evidence pointer → T029 verification

### a3-F014 — LOW — coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:125` (T002), `:235` (T030), `:147` (T006), `:214` (T018), `:219` (T023), `:201` (T016)
- statement: Requirement-tag drift: 28/30 task rows carry `承载 FR/SC`, while T002 and T030 carry none. Four green-point tasks omit FRs declared by the clauses they claim: T006 claims C-02/C-03 (union FR-002/003/004/020) but lists 002/003/004; T018 claims C-06 (FR-019/020/023) but lists 002/020; T023 claims C-07 (FR-012/019/023) but lists 012/019; T016 claims C-13 (FR-015/017/021) but lists 015/016/017. Overall FR coverage remains complete elsewhere (all FR-001…023 still referenced across tasks), so low severity.
- evidence: recomputable by pairing `[green: …#C-NN]` on each task with the clause's `(FR-…)` list and each task's `承载 FR-…` tags; lines 125/235 show missing tags; lines 147/214/219/201 show omissions.
- propagation_surface: clause/FR coverage ledger → tasks→verification traceability

## Coverage summary (in-domain)

- Contracts: 5 files, 24 clauses `C-01`…`C-24` (each `^- \*\*C-NN\*\*` occurs once); per-file `FR 覆盖` header equals the union of its clauses' FR lists (checked for all 5 files); FR union = FR-001…FR-023 (23/23).
- Tasks: 30 rows `T001`…`T030`; `grep -oE 'contracts/[a-z-]+\.contract\.md#C-[0-9]{2}' tasks.md | sort | uniq -c` → 24 unique green tags, each exactly once (matches line 318 claim); FR-001…FR-023 all referenced; SC-001…SC-010 all referenced.
- Dependencies: all `blockedBy` targets exist and are numerically earlier (acyclic); `[P]` rows = T001, T003, T010, T019, T025; write targets disjoint except the T025 ordering gap (a3-F007). All 30 rows are currently `[ ]`.
- Placeholders: `grep -nE 'TODO|TKTK|\?\?\?|TBD|FIXME'` over domain files → 0 hits; unreplaced template placeholders → 0 hits.
- Feature linkage: in-domain labels consistent (`125-gitignore-discipline` / `125 Gitignore Discipline（忽略纪律）` in all contracts and tasks); registry/index/detail files are outside the read domain (cross-domain, not used as basis).
- Constitution alignment: principles II, IV, VII, IX, X, XIV, XVII, XXV examined against contracts/tasks; no direct MUST-level conflict found within the read domain. VII status-line gate coverage gap recorded as a3-F011 (category coverage-gap, because T029 still mandates all 10 status lines).

## Scope note

- Read domain excluded `requirements.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `verification.md`, `coverage-baseline.txt`, checklists, and code/tests. Clause-vs-requirements/plan line-level comparison is cross-domain and was not performed or used as a basis; in-domain assessment is limited to contract self-consistency, declared FR/SC anchors, tasks mapping, and the constitution.
- Metrics: findings total 14 — HIGH 5 / MEDIUM 6 / LOW 3 / CRITICAL 0.
