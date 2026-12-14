# analyze r2-a3 findings — 125-gitignore-discipline

- line `125-gitignore-discipline` / run `r20261214T125243Z-125a` / package `analyze-r2-a3`
- round: Round 2 full re-run (all severities C/H/M/L re-adjudicated; forced by >half domains touched in Round 1)
- read domain (file-level exclusive): `contracts/` (5 files, 24 clauses C-01…C-24), `tasks.md`, `.specify/constitution.md`; `test-evidence/analyze/a3-findings.md` used only as Round-1 residue reference (not a judgment object)
- status: detection only in this bounded package (no independent validation wave performed here)
- Anomaly line: 未发现异常

## Findings

### r2-a3-F001 — HIGH — inconsistency
- id: `r2-a3-F001`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:174` (T011), `:175` (T012); `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:13` (C-09), `:15` (C-11)
- statement: Round-1 contract repair unified C-09/C-11/C-20(b) on `--no-index`, but tasks T011/T012 still prescribe the pre-repair semantics. T011 requires `check-ignore` to run `git -C <repo> check-ignore --stdin -z` with "(no `--no-index`)"; T012 defines classify verdict order as "ignored via default [[STR-001]]". Following T011/T012 literally makes staged/tracked `.gitignore`-covered paths not match the ignore query, so the C-20(b)/FR-013(b) fixture (staged ignored path without authorization → `ignored`, exit 1) cannot be satisfied by the declared implementation.
- evidence: recomputable from literals — `tasks.md:174` "runs one `git -C <repo> check-ignore --stdin -z` (no `--no-index`)"; `tasks.md:175` "verdict order: ignored via default [[STR-001]]"; `gate-interface.contract.md:13` (C-09) "`git -C <repo> check-ignore --no-index --stdin -z`…`--no-index` 使已跟踪/已暂存路径同样按 `.gitignore` 规则报告命中"; `gate-interface.contract.md:15` (C-11) "与 C-09 同一查询语义：`git check-ignore --no-index --stdin -z`"; `guard-and-wiring.contract.md:11` (C-20(b)) "经 C-09/C-11 的 `--no-index` 忽略查询判定".
- propagation_surface: `scripts/python/gitignore-gate.py` check-ignore/classify behavior + `tests/contract/test_gitignore_discipline.py` FR-013(b) fixture → `verification.md` SC-002 / C-20(b) (cross-domain endpoints named only)

### r2-a3-F002 — HIGH — inconsistency
- id: `r2-a3-F002`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/governance-landing.contract.md:16` (C-06); `.specify/specs/125-gitignore-discipline/tasks.md:68` (coverage row 28), `:214` (T018); `.specify/constitution.md:15`, `:17`; `.specify/specs/125-gitignore-discipline/tasks.md:94-97` (premise)
- statement: C-06 and T018 assume `DOUBLE_LANDING_WATCHLIST` baseline length 11 and set the new length to 12 ("last (12th) entry"). The live constitution's 1.22.0 Sync Impact Report records the expected readings after its follow-up as `24 / 25 / 17, watchlist 12`, and the tasks premise shows the follow-up count triple already landed (`TEMPLATE_COUNT = 24`, `LIVE_COUNT = 25`, `COMMAND_COUNT = 17`). The baseline is therefore 12 and the appended entry should be the 13th (`12→13`); the stated `11→12` either contradicts the length pin or silently drops a watchlist entry, which would weaken an existing assertion forbidden by C-06/C-24. (T019's separate `test_fast_fail_discipline.py` watchlist `11→12` matches premise `len(entries) == 11` at `tasks.md:102`.)
- evidence: `constitution.md:15` "expected readings after the follow-up: 24 / 25 / 17, watchlist 12"; `constitution.md:17` follow-up batch includes "watchlist"; `tasks.md:94-97` premise `TEMPLATE_COUNT = 24` / `LIVE_COUNT = 25` / `COMMAND_COUNT = 17`; `governance-landing.contract.md:16` "`DOUBLE_LANDING_WATCHLIST` 11→12…须为末条"; `tasks.md:68` "watchlist 11→12"; `tasks.md:214` "last (12th) entry". Evidence boundary: the test file `tests/contract/test_constitution_double_landing.py` is cross-domain and was not read; verdict derives solely from in-domain records.
- propagation_surface: `tests/contract/test_constitution_double_landing.py` re-pin (cross-domain) → SC-004 / GATE-1

### r2-a3-F003 — MEDIUM — coverage-gap
- id: `r2-a3-F003`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:15` (C-24); `.specify/specs/125-gitignore-discipline/tasks.md:232` (T027), `:29` (GATE-1)
- statement: C-24 requires zero new violations across five scan surfaces: confirmation-gate scanner, bilingual literal guard, schema column-set scan, fast-fail heading scan, closeout unique-owner scan. T027 names execution only for `scripts/python/scan-temp-usage.py` and `scripts/python/scan-confirmation-gates.py`; no task names the other four surfaces, their commands, or a module carrying them, and GATE-1's 10-module list does not identify them. If they are embedded in existing test modules the mapping is unstated; otherwise verification is missing.
- evidence: `guard-and-wiring.contract.md:15` literal list "confirmation-gate 扫描器、双语字面量守卫、schema 列集扫描、fast-fail 标题扫描、closeout 唯一 owner 扫描"; `tasks.md:232` T027 lists only the two scripts; `grep -nE '双语|schema|closeout|标题扫描|列集' tasks.md` → 0 hits; `tasks.md:29` GATE-1 enumerates 10 modules (new guard + 4 re-pinned + 5 existing) with none identified as those four surfaces.
- propagation_surface: T027 self-hosting closure → `verification.md` SC-007

### r2-a3-F004 — MEDIUM — inconsistency
- id: `r2-a3-F004`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:230` (T025), `:231` (T026), `:234` (T029), `:235` (T030), `:251`, `:265`
- statement: T025 is `[P]` (blockedBy T023) and writes `notes/quickstart-run.md`, but no task depends on T025: T026 (blockedBy T023,T024), T027, T029 (blockedBy T026,T027,T028) and T030 (blockedBy T029) can all complete before T025's file exists, leaving the SC-009 change-set audit and completion-gate readings stale. The dependency bullet at line 251 is also self-referential ("范围审计与自托管收口在 T024/T026/T027 之后" names T026/T027 themselves) and omits T025. Correction to Round-1 wording: T025 does carry `[blockedBy: T023]`; the missing edge is downstream.
- evidence: `tasks.md:230` T025 tag/deps; `:231` T026 `[blockedBy: T023,T024]`; `:232` T027 `[blockedBy: T018,T019,T020,T021,T026]`; `:234` T029 `[blockedBy: T026,T027,T028]`; `:235` T030 `[blockedBy: T029]`; `grep -nE 'blockedBy' tasks.md` → no edge with T025 as dependency; `:251` literal; `:265` "T025 写 `notes/quickstart-run.md`，不与其他行共享写目标，可并行".
- propagation_surface: task execution order → T026 scope-closure / T029 verification closure / T030 gate readings / SC-009, SC-010

### r2-a3-F005 — MEDIUM — ambiguity
- id: `r2-a3-F005`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:12-14` (C-08, C-09, C-10); `.specify/specs/125-gitignore-discipline/tasks.md:174-175` (T011, T012)
- statement: The closed CLI grammar leaves exit/validation behavior undecided: (a) C-08 declares one closed option set for both actions but never states whether a declared option inapplicable to the chosen action (e.g. `check-ignore --intended X`, `check-ignore --authorization-file F`) must exit 2 or be ignored; (b) no precedence when `-h/--help/--version` co-occurs with an unknown option/action ("标志在场时 MUST 先于任何动作回答" vs "未知选项/未知动作 MUST 以 exit 2 拒绝"); (c) missing action, missing option value, repeated `--repo` unspecified; (d) C-09 validates only empty/absolute/`..`/both selectors while C-10 adds no leading `/`, no trailing `/`, non-empty, no `..` component — `check-ignore` behavior for trailing `/`, `.` components and duplicate paths is unspecified.
- evidence: quote `gate-interface.contract.md:12` closed options + help-precedence + unknown-option exit 2; compare C-09 validation sentence at `:13` with C-10 validation sentence at `:14`; T011/T012 at `tasks.md:174-175` repeat both without resolving.
- propagation_surface: gate script option parser / exit codes + `tests/contract/test_gitignore_discipline.py` fixtures

### r2-a3-F006 — MEDIUM — ambiguity
- id: `r2-a3-F006`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:16` (C-12); `.specify/specs/125-gitignore-discipline/tasks.md:175` (T012)
- statement: C-12 says each JSONL line MUST be a JSON object with exactly the four closed non-empty-string keys, and "文件不可读或 JSON 不可解析 MUST exit 2"; separately "字段缺失/多余、空值、自我授权、不可解析的 record 路径或非法时间戳 MUST 使该记录无效并按「无授权」拒绝（不 abort 运行）". For a syntactically valid JSON line that is not an object (array/string/number/null), or an object with non-string values, it is unspecified whether this is "JSON 不可解析" (exit 2) or a shape-invalid record (deny without abort); whitespace-only `reason` / empty tail after `user:` is also ambiguous under "非空字符串".
- evidence: `gate-interface.contract.md:16` contains both the exit-2 clause and the invalid-record no-abort clause alongside "每行 MUST 为 JSON 对象，恰含封闭四键…（均非空字符串）"; `tasks.md:175` T012 repeats "unreadable/unparseable JSON → exit 2" and "missing/extra keys ... invalid → no authorization" without resolving non-object/wrong-type lines.
- propagation_surface: authorization-record validator in `scripts/python/gitignore-gate.py` + C-12 guard fixtures

### r2-a3-F007 — MEDIUM — coverage-gap
- id: `r2-a3-F007`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/constitution.md:303` (Principle VII Workflow Gates — Pre-Status-Flip Gate); `.specify/specs/125-gitignore-discipline/tasks.md:32` (GATE-4), `:234` (T029), `:31` (GATE-3)
- statement: Constitution VII requires the Planned→Implemented gate to require zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`. T029 mandates one SC block per SC-001…SC-010, but Completion Gate GATE-4 checks `SC-NNN_status=pass` only for final-path SCs (SC-001 / SC-002 / SC-003) plus the smoke record; GATE-3 checks only task rows. A missing SC-004…SC-010 status line fails no Completion Gate check.
- evidence: `.specify/constitution.md:303` "requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`"; `tasks.md:32` GATE-4 limits status check to final-path criteria; `tasks.md:234` T029 requires all 10; `tasks.md:31` GATE-3 greps task rows only. (`verification.md` is cross-domain and was not read.)
- propagation_surface: `verification.md` SC status lines (cross-domain) → T030 / status-flip gate

### r2-a3-F008 — LOW — ambiguity
- id: `r2-a3-F008`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:14` (C-10), `:17` (C-13), `:15` (C-11); `.specify/specs/125-gitignore-discipline/tasks.md:175` (T012)
- statement: In non-git context C-10 says classify stdout is a single-line JSON envelope and exit 2, adding "非 git 时 stdout 不输出放行判决"; C-13 says classify exit 2 + non-git declaration. It is unspecified whether stdout is empty, an empty `results`/`findings` envelope, or per-path verdicts `non-git` (a value in check-ignore's closed three-value set but not in classify's closed four-value verdict set). Guard fixtures can diverge.
- evidence: `gate-interface.contract.md:14` C-10 output MUST + non-git clause; `:15` C-11 closed verdicts `intended`/`ignored-authorized`/`ignored`/`unignored-undeclared` (no `non-git`); `:17` C-13 degradation; `tasks.md:175` T012 "non-git (stderr declares `non-git`, no allow verdict on stdout)" without output shape.
- propagation_surface: `scripts/python/gitignore-gate.py` classify non-git path + FR-017 guard fixtures

### r2-a3-F009 — LOW — inconsistency
- id: `r2-a3-F009`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/input-and-verbatim.contract.md:5`, `:12`, `:18` (C-01); `.specify/specs/125-gitignore-discipline/tasks.md:126` (T003)
- statement: C-01's verifiable criterion names `test-evidence/verbatim-check.txt` and the plan Summary fidelity ledger (`carried / renamed / dropped`), while its sole green task T003 writes `test-evidence/verbatim-check-implement.txt` and re-verifies only the `**Input**` quote. No task relates the two filenames or verifies the plan Summary fidelity ledger; the clause-to-green-task evidence anchor is loose.
- evidence: `input-and-verbatim.contract.md:5` and `:12` name `test-evidence/verbatim-check.txt`; trace row `:18` "fidelity ledger 见 `plan.md` § Summary"; `tasks.md:126` T003 writes `test-evidence/verbatim-check-implement.txt`; `grep -n fidelity tasks.md` → 0 hits; `grep -n verbatim-check tasks.md` → only T003/T-path. Evidence boundary: `requirements.md`, `plan.md`, and `test-evidence/` contents are cross-domain and were not inspected.
- propagation_surface: FR-001 / SC-008 evidence pointer → T029 verification

### r2-a3-F010 — LOW — coverage-gap
- id: `r2-a3-F010`
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:125` (T002), `:235` (T030), `:147` (T006), `:214` (T018), `:219` (T023), `:201` (T016)
- statement: Requirement-tag drift: 28/30 task rows carry `承载 FR/SC`, while T002 and T030 carry none. Four green-point tasks omit FRs declared by the clauses they claim: T006 claims C-02/C-03 (clause union FR-002/003/004/020) but lists 002/003/004; T018 claims C-06 (FR-019/020/023) but lists 002/020; T023 claims C-07 (FR-012/019/023) but lists 012/019; T016 claims C-13 (FR-015/017/021) but lists 015/016/017. Overall FR coverage remains complete elsewhere (FR-001…FR-023 all referenced across tasks), so LOW.
- evidence: recomputable pairing of each task's `[green: …#C-NN]` against that clause's trailing `(FR-…)` list and the task's `承载 FR-…` tags; `tasks.md:125`/`:235` show missing tags; `:147`/`:214`/`:219`/`:201` show the omissions; clause FR lists at `contracts/*.contract.md:12-17`.
- propagation_surface: clause/FR coverage ledger → tasks→verification traceability

### r2-a3-F011 — LOW — inconsistency
- id: `r2-a3-F011`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:74` (coverage row 34), `:202` (T017), `:235` (T030), `:51` (row 11)
- statement: Plan-Derived Coverage row 34 (evidence-sink class = `test-evidence/`, `notes/`, `coverage-baseline.txt`) lists T017 and T030 among its owning tasks, but both write only `verification.md` (EAS member row 11) and no path in the evidence-sink class; row 11 already lists both. The coverage-owner mapping is imprecise.
- evidence: `tasks.md:74` row 34 owning list contains T017, T030; `tasks.md:202` T017 writes only `verification.md` § Review dimensions; `tasks.md:235` T030 writes only `verification.md` § Completion Gate readings; `tasks.md:51` row 11 lists T005, T017, T026, T029, T030.
- propagation_surface: plan-derived coverage mapping → scope-closure audit reading (advisory; no execution block)

## Round-1 residue dispositions (domain findings a3-F001…a3-F014)

| Round-1 id | disposition | reason / evidence |
|---|---|---|
| a3-F001 | fixed | C-09 (`gate-interface.contract.md:13`), C-11 (`:15`), C-20(b) (`guard-and-wiring.contract.md:11`) now all carry `--no-index`; residual task-side contradiction (T011/T012) raised as r2-a3-F001 |
| a3-F002 | deferred | not repaired in Round 1; still open as r2-a3-F002 (C-06/T018 `11→12` vs constitution watchlist 12 baseline) |
| a3-F003 | fixed | C-23 (`guard-and-wiring.contract.md:14`) adds spec-root `coverage-baseline.txt` to the evidence-sink class; `tasks.md:74` row 34 and `:231` T026 agree |
| a3-F004 | fixed | C-23 allowed-delta set redefined as plan EAS 33 named members ∪ evidence-sink class (mechanically recomputable; dependency maps only verify mirror/projection subset) |
| a3-F005 | fixed | `tasks.md:234` T029 writes the three-key smoke record and `test-evidence/smoke-2026-12-14.txt`; `tasks.md:51` row 11 note now includes smoke record; GATE-4 keys satisfiable |
| a3-F006 | deferred | not repaired; still open as r2-a3-F003 (four of five C-24 scan surfaces unmapped in T027/GATE-1) |
| a3-F007 | deferred | still open as r2-a3-F004 (T025 has no downstream dependent; line 251 self-reference); evidence corrected: T025 carries `[blockedBy: T023]` |
| a3-F008 | deferred | not repaired; still open as r2-a3-F005 (C-08/C-09/C-10 CLI edge cases) |
| a3-F009 | deferred | not repaired; still open as r2-a3-F006 (C-12 non-object/wrong-type JSONL line) |
| a3-F010 | fixed | C-23 evidence-sink predicate rewritten as whole-directory path family + `coverage-baseline.txt`; "带日期证据文件" wording removed |
| a3-F011 | deferred | not repaired; still open as r2-a3-F007 (GATE-4 checks only final-path SC status lines vs constitution VII all-SC gate) |
| a3-F012 | deferred | not repaired; still open as r2-a3-F008 (classify non-git stdout shape) |
| a3-F013 | deferred | not repaired; still open as r2-a3-F009 (C-01 evidence filename / fidelity ledger anchor) |
| a3-F014 | deferred | not repaired; still open as r2-a3-F010 (task requirement-tag drift) |

Residue counts: fixed 5 / deferred 9 / rejected 0 (total 14).

## Coverage summary (in-domain, recomputable)

- Contracts: 5 files, 24 clauses `C-01`…`C-24`, each clause id occurs exactly once; per-file `**FR 覆盖**` header equals the union of its clauses' trailing `(FR-…)` lists (5/5 files); traceability-table FR lists equal clause FR lists (no mismatch); FR union = FR-001…FR-023 (23/23).
- Tasks: 30 rows `T001`…`T030`; 24 `[green: contracts/…#C-NN]` tags, each of the 24 clauses claimed exactly once (matches `tasks.md:318`); FR-001…FR-023 all referenced; SC-001…SC-010 all referenced; no `TODO`/`TKTK`/`???`/`TBD`/`FIXME`.
- Dependencies: all `blockedBy` targets exist and are numerically earlier (acyclic); `[P]` rows = T001, T003, T010, T019, T025; only ordering defect is r2-a3-F004 (no dependent on T025).
- Focus checks: C-09/C-11/C-20(b) contract-level `--no-index` unification is self-consistent (all three clauses require `--no-index`), but tasks T011/T012 are stale (r2-a3-F001); C-23 allowed-delta = EAS 33 named members ∪ evidence-sink class is aligned across C-23, coverage row 34, T026 and the `coverage-baseline.txt` classification; GATE-4 smoke three-key syntax is aligned with T029 (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`).
- Feature linkage: labels consistent across contracts/tasks (`125-gitignore-discipline` / `125 Gitignore Discipline（忽略纪律）`); registry/index/detail files are cross-domain and were not used as basis.
- Constitution alignment: live constitution principles I–XXV examined (version 1.22.0, line 708); no direct MUST-level conflict within the read domain; Principle VII Pre-Status-Flip Gate status-line coverage gap recorded as r2-a3-F007. (C-02/C-06 planned amendment 1.22.0→1.23.0 is consistent with current live version/roster counts 25 live / 24 template recorded in `tasks.md:86-89`.)

## Scope note

- Read domain excluded `requirements.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `verification.md`, `coverage-baseline.txt`, checklists, tests and code; any mention of those files is marked `cross-domain` and was not used as a basis for findings.
- Metrics: findings total 11 — CRITICAL 0 / HIGH 2 / MEDIUM 5 / LOW 4.
