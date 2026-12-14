# analyze r3-a3 findings — 125-gitignore-discipline

- line `125-gitignore-discipline` / run `r20261214T125243Z-125a` / package `analyze-r3-a3`
- round: Round 3 full re-run (all severities C/H/M/L re-adjudicated; forced because Round 2 repairs touched 3/3 domains — incremental protocol ">half domains touched → full re-run")
- read domain (file-level exclusive): `contracts/` (5 files, 24 clauses C-01…C-24), `tasks.md`, `.specify/constitution.md`; `test-evidence/analyze/r2-a3-findings.md` used only as Round-2 residue reference (not a judgment object)
- status: detection only in this bounded package (no independent validation wave performed here)
- Anomaly line: 未发现异常

## Findings

### r3-a3-F001 — HIGH — inconsistency
- id: `r3-a3-F001`
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/governance-landing.contract.md:16` (C-06); `.specify/specs/125-gitignore-discipline/tasks.md:68` (coverage row 28), `:214` (T018); `.specify/constitution.md:15`, `:17`; `.specify/specs/125-gitignore-discipline/tasks.md:94-97` (premise), `:101` (fast-fail 1.22.0 pin)
- statement: C-06, T018 and coverage row 28 still pin `DOUBLE_LANDING_WATCHLIST` baseline 11 → target 12 with the appended entry "last (12th)". The live constitution's 1.22.0 Sync Impact Report records the post-follow-up expected reading as `watchlist 12` and lists the follow-up as one batch (double-landing triple + watchlist + fast-fail version pin); the tasks premise shows that batch's triple landed (`TEMPLATE_COUNT = 24`, `LIVE_COUNT = 25`, `COMMAND_COUNT = 17`) and its fast-fail version pin landed (`"1.22.0"`), so the baseline is 12 and the new entry is the 13th (pin 12→13). Writing 11→12 / "12th" would either fail the length pin or drop one watchlist entry (weakening an existing assertion forbidden by C-06/C-24). Unchanged since Round 2.
- evidence: `constitution.md:15` "expected readings after the follow-up: 24 / 25 / 17, watchlist 12"; `constitution.md:17` "(a) guard-pin follow-up in one batch — the double-landing triple plus watchlist plus the fast-fail version pin"; `tasks.md:94-97` premise `TEMPLATE_COUNT = 24` / `LIVE_COUNT = 25` / `COMMAND_COUNT = 17`; `tasks.md:101` premise `1117:    assert m.group(1) == "1.22.0"`; `governance-landing.contract.md:16` "`DOUBLE_LANDING_WATCHLIST` 11→12（追加 … 须为末条）"; `tasks.md:68` "watchlist 11→12"; `tasks.md:214` "last (12th) entry". Evidence boundary: `tests/contract/test_constitution_double_landing.py` is cross-domain and was not read; the current watchlist length derives only from in-domain records (the premise omits a watchlist measurement), and the record conflict stands regardless.
- propagation_surface: `tests/contract/test_constitution_double_landing.py` re-pin (cross-domain) → SC-004 / GATE-1

### r3-a3-F002 — MEDIUM — coverage-gap
- id: `r3-a3-F002`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:15` (C-24); `.specify/specs/125-gitignore-discipline/tasks.md:232` (T027), `:29` (GATE-1)
- statement: C-24 requires zero new violations across five named scan surfaces: confirmation-gate scanner, bilingual literal guard, schema column-set scan, fast-fail heading scan, closeout unique-owner scan. T027 names execution only for `scripts/python/scan-temp-usage.py` and `scripts/python/scan-confirmation-gates.py` (1 of the 5 surfaces named); the bilingual literal guard, schema column-set scan, fast-fail heading scan and closeout unique-owner scan are named by no task, their commands/modules are unstated, and GATE-1's 10-module list identifies none of them. Verification coverage for four of the five C-24 surfaces is missing or unstated. Unchanged since Round 2.
- evidence: `guard-and-wiring.contract.md:15` literal five-surface list; `tasks.md:232` T027 names only the two scripts; `grep -noE '双语|schema|列集|closeout|唯一 owner|标题扫描' tasks.md` → only "唯一 owner" at `tasks.md:18` (DoD-1 owner-page wording) and `:184` (US4 goal), none of the four scan surfaces; `tasks.md:29` GATE-1 enumerates 10 modules (new guard + 4 re-pinned + 5 existing) with none identified as those four surfaces.
- propagation_surface: T027 self-hosting closure → `verification.md` SC-007

### r3-a3-F003 — MEDIUM — inconsistency
- id: `r3-a3-F003`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:230` (T025), `:231` (T026), `:232` (T027), `:234` (T029), `:235` (T030), `:251`, `:265`
- statement: T025 is `[P]` (blockedBy T023) and writes `notes/quickstart-run.md`, but no task depends on T025: T026 (blockedBy T023,T024), T027, T029 (blockedBy T026,T027,T028) and T030 (blockedBy T029) can all complete before T025's evidence file exists, leaving the SC-009 change-set audit and completion-gate readings possibly stale. The dependency bullet at line 251 is self-referential ("范围审计与自托管收口在 T024/T026/T027 之后" names T026/T027 themselves) and omits T025. Unchanged since Round 2.
- evidence: `tasks.md:230` T025 `[P] [blockedBy: T023]`; `:231` T026 `[blockedBy: T023,T024]`; `:232` T027 `[blockedBy: T018,T019,T020,T021,T026]`; `:234` T029 `[blockedBy: T026,T027,T028]`; `:235` T030 `[blockedBy: T029]`; `grep -n 'blockedBy' tasks.md` → no edge has T025 as a dependency; `:251` literal; `:265` "T025 写 `notes/quickstart-run.md`，不与其他行共享写目标，可并行".
- propagation_surface: task execution order → T026 scope-closure / T029 verification closure / T030 gate readings / SC-009, SC-010

### r3-a3-F004 — MEDIUM — ambiguity
- id: `r3-a3-F004`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:12-14` (C-08, C-09, C-10); `.specify/specs/125-gitignore-discipline/tasks.md:174-175` (T011, T012)
- statement: The closed CLI grammar leaves exit/validation behavior undecided: (a) C-08 declares one closed option set for both actions without stating whether a declared option inapplicable to the chosen action (e.g. `check-ignore --intended X`, `check-ignore --authorization-file F`) must exit 2 or be ignored; (b) no precedence when `-h/--help/--version` co-occurs with an unknown option/action ("标志在场时 MUST 先于任何动作回答" vs "未知选项/未知动作 MUST 以 exit 2 拒绝"); (c) missing action, missing option value and repeated `--repo` are unspecified; (d) C-09 validates only empty/absolute/`..`/both selectors while C-10 adds no leading `/`, no trailing `/`, non-empty, no `..` component — `check-ignore` behavior for trailing `/`, `.` components and duplicate paths is unspecified. T011/T012 repeat both without resolving. Unchanged since Round 2 (the Round-2 edit only added `--no-index`).
- evidence: `gate-interface.contract.md:12` closed options + help-precedence + unknown-option exit 2; `:13` vs `:14` validation sentences; `tasks.md:174-175` T011/T012.
- propagation_surface: gate script option parser / exit codes + `tests/contract/test_gitignore_discipline.py` fixtures

### r3-a3-F005 — MEDIUM — ambiguity
- id: `r3-a3-F005`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:16` (C-12); `.specify/specs/125-gitignore-discipline/tasks.md:175` (T012)
- statement: C-12 says each JSONL line MUST be a JSON object with exactly the four closed non-empty-string keys and "文件不可读或 JSON 不可解析 MUST exit 2", separately "字段缺失/多余、空值、自我授权、不可解析的 record 路径或非法时间戳 MUST 使该记录无效并按「无授权」拒绝（不 abort 运行）". For a syntactically valid JSON line that is not an object (array/string/number/null), or an object with non-string values, it is unspecified whether this is "JSON 不可解析" (exit 2) or a shape-invalid record (deny without abort); whitespace-only `reason` / empty tail after `user:` is also ambiguous under "非空字符串". Unchanged since Round 2.
- evidence: `gate-interface.contract.md:16` contains both the exit-2 clause and the invalid-record no-abort clause alongside "每行 MUST 为 JSON 对象，恰含封闭四键…（均非空字符串）"; `tasks.md:175` T012 repeats "unreadable/unparseable JSON → exit 2" and "missing/extra keys ... invalid → no authorization" without resolving non-object/wrong-type lines.
- propagation_surface: authorization-record validator in `scripts/python/gitignore-gate.py` + C-12 guard fixtures

### r3-a3-F006 — MEDIUM — coverage-gap
- id: `r3-a3-F006`
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/constitution.md:303` (Principle VII — Pre-Status-Flip Gate); `.specify/specs/125-gitignore-discipline/tasks.md:32` (GATE-4), `:31` (GATE-3), `:234` (T029)
- statement: Constitution VII requires the Planned→Implemented gate to require zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`. T029 mandates one SC block per SC-001…SC-010, but Completion Gate GATE-4 checks `SC-NNN_status=pass` only for final-path SCs (SC-001 / SC-002 / SC-003) plus the smoke record; GATE-3 checks only task rows. A missing SC-004…SC-010 status line fails no Completion Gate check. Unchanged since Round 2.
- evidence: `constitution.md:303` "requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`"; `tasks.md:32` GATE-4 limits status check to final-path criteria; `tasks.md:234` T029 requires all 10; `tasks.md:31` GATE-3 greps task rows only. (`verification.md` is cross-domain and was not read.)
- propagation_surface: `verification.md` SC status lines (cross-domain) → T030 / status-flip gate

### r3-a3-F007 — LOW — ambiguity
- id: `r3-a3-F007`
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md:14` (C-10), `:15` (C-11), `:17` (C-13); `.specify/specs/125-gitignore-discipline/tasks.md:175` (T012)
- statement: In non-git context C-10 says classify stdout is a single-line JSON envelope and exit 2, adding "非 git 时 stdout 不输出放行判决"; C-13 says classify exit 2 + non-git declaration. It is unspecified whether stdout is empty, an empty `results`/`findings` envelope, or per-path verdicts `non-git` (a value in check-ignore's closed three-value set but not in classify's closed four-value verdict set). Guard fixtures can diverge. Unchanged since Round 2.
- evidence: `gate-interface.contract.md:14` C-10 output MUST + non-git clause; `:15` C-11 closed verdicts `intended`/`ignored-authorized`/`ignored`/`unignored-undeclared` (no `non-git`); `:17` C-13 degradation; `tasks.md:175` T012 "non-git (stderr declares `non-git`, no allow verdict on stdout)" without output shape.
- propagation_surface: `scripts/python/gitignore-gate.py` classify non-git path + FR-017 guard fixtures

### r3-a3-F008 — LOW — inconsistency
- id: `r3-a3-F008`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/contracts/input-and-verbatim.contract.md:5`, `:12`, `:18` (C-01); `.specify/specs/125-gitignore-discipline/tasks.md:126` (T003)
- statement: C-01's verifiable criterion names `test-evidence/verbatim-check.txt` and the plan Summary fidelity ledger (`carried / renamed / dropped`), while its sole green task T003 writes `test-evidence/verbatim-check-implement.txt` and re-verifies only the `**Input**` quote. No task relates the two filenames or verifies the plan Summary fidelity ledger; the clause-to-green-task evidence anchor is loose. Unchanged since Round 2.
- evidence: `input-and-verbatim.contract.md:5` and `:12` name `test-evidence/verbatim-check.txt`; trace row `:18` "fidelity ledger 见 `plan.md` § Summary"; `tasks.md:126` T003 writes `test-evidence/verbatim-check-implement.txt`; `grep -n fidelity tasks.md` → 0 hits; `grep -n verbatim-check tasks.md` → only T003/T-path. Evidence boundary: `requirements.md`, `plan.md`, and `test-evidence/` contents are cross-domain and were not inspected.
- propagation_surface: FR-001 / SC-008 evidence pointer → T029 verification

### r3-a3-F009 — LOW — coverage-gap
- id: `r3-a3-F009`
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:125` (T002), `:235` (T030), `:147` (T006), `:214` (T018), `:219` (T023), `:201` (T016)
- statement: Requirement-tag drift: 28/30 task rows carry `承载 FR/SC` while T002 and T030 carry none. Four green-point tasks omit FRs declared by the clauses they claim: T006 claims C-02/C-03 (clause union FR-002/003/004/020) but lists 002/003/004 (missing FR-020); T018 claims C-06 (FR-019/020/023) but lists 002/020 (missing FR-019 and FR-023); T023 claims C-07 (FR-012/019/023) but lists 012/019 (missing FR-023); T016 claims C-13 (FR-015/017/021) but lists 015/016/017 (missing FR-021). Overall FR coverage remains complete elsewhere (FR-001…FR-023 all referenced across tasks/clauses), so LOW. Unchanged since Round 2.
- evidence: mechanical pairing of each task's `[green: …#C-NN]` against that clause's trailing `(FR-…)` list and the task's `承载 FR-…` tags (24/24 clauses claimed once); `tasks.md:125`/`:235` have no 承载 tag; `:147`/`:214`/`:219`/`:201` omissions confirmed by extraction over the 5 contract files.
- propagation_surface: clause/FR coverage ledger → tasks→verification traceability

### r3-a3-F010 — LOW — inconsistency
- id: `r3-a3-F010`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/125-gitignore-discipline/tasks.md:74` (coverage row 34), `:202` (T017), `:235` (T030), `:51` (row 11)
- statement: Plan-Derived Coverage row 34 (evidence-sink class = `test-evidence/`, `notes/`, `coverage-baseline.txt`) lists T017 and T030 among its owning tasks, but both write only `verification.md` (EAS member row 11) and no path in the evidence-sink class; row 11 already lists both. The coverage-owner mapping is imprecise. Unchanged since Round 2.
- evidence: `tasks.md:74` row 34 owning list contains T017, T030; `tasks.md:202` T017 writes only `verification.md` § Review dimensions; `tasks.md:235` T030 writes only `verification.md` § Completion Gate readings; `tasks.md:51` row 11 lists T005, T017, T026, T029, T030.
- propagation_surface: plan-derived coverage mapping → scope-closure audit reading (advisory; no execution block)

## Round-2 residue dispositions (domain findings r2-a3-F001…r2-a3-F011)

| Round-2 id | disposition | R3 mapping | reason / evidence |
|---|---|---|---|
| r2-a3-F001 | fixed | — | HEAD `7b9d62e72` repaired tasks.md:174 T011 (`git -C <repo> check-ignore --no-index --stdin -z`, tracked/staged note matching C-09/C-11) and tasks.md:175 T012 (`git check-ignore --no-index --stdin -z`, same semantics as C-09); aligns with gate-interface.contract.md:13 (C-09), :15 (C-11), guard-and-wiring.contract.md:11 (C-20(b)) |
| r2-a3-F002 | deferred | r3-a3-F001 | not repaired; C-06 / T018 / coverage row 28 still say 11→12 / last 12th vs constitution.md:15 expected watchlist 12 |
| r2-a3-F003 | deferred | r3-a3-F002 | not repaired; four of five C-24 scan surfaces still unmapped in T027/GATE-1 |
| r2-a3-F004 | deferred | r3-a3-F003 | not repaired; T025 still has no downstream dependent; line 251 self-reference remains |
| r2-a3-F005 | deferred | r3-a3-F004 | not repaired; C-08/C-09/C-10 CLI edge cases remain undecided |
| r2-a3-F006 | deferred | r3-a3-F005 | not repaired; C-12 non-object/wrong-type JSONL line handling still ambiguous |
| r2-a3-F007 | deferred | r3-a3-F006 | not repaired; GATE-4 checks only final-path SC statuses vs constitution VII all-SC gate |
| r2-a3-F008 | deferred | r3-a3-F007 | not repaired; classify non-git stdout shape still unspecified |
| r2-a3-F009 | deferred | r3-a3-F008 | not repaired; C-01 evidence filename / fidelity ledger anchor still loose |
| r2-a3-F010 | deferred | r3-a3-F009 | not repaired; task requirement-tag drift still present |
| r2-a3-F011 | deferred | r3-a3-F010 | not repaired; coverage row 34 still lists T017/T030 |

Residue counts: fixed 1 / deferred 10 / rejected 0 (total 11).

## Rerun delta (vs r2-a3)

- **Resolved Since Last Run**: `r2-a3-F001` — closing evidence: tasks.md:174 T011 now carries `--no-index` with the C-09/C-11 explanation; tasks.md:175 T012 now uses "the same query semantics as C-09 (`git check-ignore --no-index --stdin -z`; staged/tracked candidates covered by `.gitignore` also match…)". (Contract loci gate-interface.contract.md:13/:15 and guard-and-wiring.contract.md:11 were already aligned in r2.)
- **New Since Last Run**: none.
- **Carried over**: `r2-a3-F002`…`r2-a3-F011` → `r3-a3-F001`…`r3-a3-F010` (10 rows, unchanged except residue mapping).
- Headline: prior HIGH `r2-a3-F001` is cleared; one carried HIGH (`r3-a3-F001`) remains open — a cleared fix is not a clean rerun.

## Focus checks (Round 3)

- **T011/T012 vs C-09/C-11/C-20(b)**: consistent after Round-2 repair. All three contract loci require `--no-index`; T011 runs `git -C <repo> check-ignore --no-index --stdin -z` with tracked/staged match note; T012 uses the same query semantics and lets staged/tracked `.gitignore`-covered candidates receive `ignored-authorized`/`ignored` while non-matching tracked changes fall through; C-20(b) cites the same `--no-index` query. No residual contradiction.
- **C-23**: allowed-delta = plan EAS 33 named members ∪ evidence-sink class (path-family predicate `test-evidence/` + `notes/` + spec-root `coverage-baseline.txt`); aligned across guard-and-wiring.contract.md:14, tasks.md:74 (row 34), tasks.md:231 (T026); base `aaccec31d` consistent; closed-set-claims five elements present; no contradiction found.
- **C-24**: guard module set aligned (new guard + 4 re-pinned + 5 existing = GATE-1 10 modules, tasks.md:29 / tasks.md:232); the five-scan-surface mapping gap remains as `r3-a3-F002`.
- **GATE-4 / T029 smoke**: three-key smoke record (`smoke_command=` verbatim without leading VAR=value, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/125-gitignore-discipline/test-evidence/smoke-2026-12-14.txt`) is satisfiable from T029 (tasks.md:234); final-path statuses `SC-001_status=pass` / `SC-002_status=pass` / `SC-003_status=pass` align between GATE-4 (tasks.md:32) and T029; the all-SC status-line gate gap remains as `r3-a3-F006`.
- **Tasks coverage**: 30 rows `T001`…`T030`; 24 `[green: contracts/…#C-NN]` tags, each clause `C-01`…`C-24` claimed exactly once; per-file `**FR 覆盖**` headers = union of clause FR lists (5/5); traceability table FR lists = clause unions (0 mismatches); FR union = FR-001…FR-023 (23/23); SC-001…SC-010 all referenced; no `TODO`/`TKTK`/`???`/`TBD`/`FIXME`.
- **Constitution alignment**: live constitution 25 principles (I–XXV, `**Version**: 1.22.0`, line 708) examined; no MUST-level conflict detected in contracts/tasks. C-02/C-06 planned amendment 1.22.0→1.23.0 with live `XXVI.` / template `XXV.` is consistent with roster counts 25 live / 24 template (tasks.md:86-89). Principle VII Pre-Status-Flip Gate coverage gap recorded as `r3-a3-F006`.
- **Feature linkage**: labels consistent across all five contracts and tasks (`125-gitignore-discipline` / `125 Gitignore Discipline（忽略纪律）`); registry/index/detail files are cross-domain and were not used as basis.

## Coverage summary (in-domain, recomputable)

- Contracts: 5 files, 24 clauses `C-01`…`C-24`, each clause id occurs exactly once; per-file `**FR 覆盖**` equals the union of its clauses' trailing `(FR-…)` lists (5/5); traceability tables match clause FR unions (0 mismatches); FR union = FR-001…FR-023 (23/23).
- Tasks: 30 rows `T001`…`T030`; 24 green tags, each clause claimed exactly once (matches tasks.md:318); FR-001…FR-023 all referenced; SC-001…SC-010 all referenced; no unresolved placeholders.
- Dependencies: all `blockedBy` targets exist and are numerically earlier (acyclic); `[P]` rows = T001, T003, T010, T019, T025; only ordering defect is `r3-a3-F003` (no dependent on T025).
- Metrics: findings total 10 — CRITICAL 0 / HIGH 1 / MEDIUM 5 / LOW 4. Round-2 residue: fixed 1 / deferred 10 / rejected 0 (total 11).

## Scope note

- Read domain excluded `requirements.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `verification.md`, `coverage-baseline.txt`, `checklists/`, tests, scripts and code; any mention of those files is marked `cross-domain` and was not used as a basis for findings.
- No existing file was modified; this report is the only written file.
