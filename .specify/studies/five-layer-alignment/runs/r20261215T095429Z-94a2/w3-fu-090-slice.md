# W3 Follow-up Batch Report — `w3-fu-090-slice`

- Run: `r20261215T095429Z-94a2` · Team: `five-layer-alignment` · Wave: W3 round 3B
- Lane: SDD feature · Role: 090/092 slice closure follow-up executor (one bounded owner-flow execution batch)
- Findings in scope: D3-F001 (blocked in 3A → adjudicated Option 3: close the 092 slice first)
- Status: **completed** (closure-acceptance `accept`; 0 open rows; 35 formally deferred rows with named evidence targets; closure gate consistent with registry)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Harness: `/storage/project/cloud-native-ai/spec-kit/AGENTS.md`
- Authority: `.specify/studies/five-layer-alignment/register.md` + `.specify/studies/five-layer-alignment/remediation-plan.md`; bound anchor `.specify/anchoring/five-layer-alignment/anchor.md`
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`
- Write boundary honored: no commit/push/checkout/reset/clean; no `.specify/archive/**` edits; register/remediation-plan untouched; no skills loaded; no subagents spawned. Other dirty paths in `git status` belong to sibling batches and were not touched.

## Summary

| item | before | after |
|------|--------|-------|
| `validate-tasks.py .specify/specs/090-re-anchoring/tasks.md` | exit 1 — 62 `green-dangling` errors (all 62 `contracts/nd-*` claims), 0 warnings | exit 0 — `0 error(s), 0 warning(s)`, 93 green claims |
| Clause extraction on `contracts/nd-*.contract.md` | all 8 pages `md-none` (0 clauses — `ND-C-NNN` ids fail the `C-<digits>` clause syntax) | 8 pages parse: 7 `md-heading` + `nd-acceptance-readability` `md-bold-closed`, 62 clauses |
| `tasks.md` row states | 197 total: 81 `[X]`, 116 `[ ]`, 0 `[~]` | 197 total: 162 `[X]`, 0 `[ ]`, 35 `[~]` (all 116 previously-open rows re-audited: 81 closed on evidence, 35 deferred with inline reasons) |
| `closure-acceptance-check.py --spec-dir .specify/specs/090-re-anchoring --json` | exit 1, `verdict: block`, `reasons: [status-claims-implemented-but-blocked]`, `no_open_rows: false`, tasks 81 closed / 116 open | exit 0, `verdict: accept`, `claimed_status: Implemented`, `reasons: []`, `completion_conditions` all true, `final_path` 4/4 pass, tasks 162 closed / 35 deferred / 0 open / 0 in_progress |
| Non-disposable guard files (4) | 5 failed / 179 passed (4 fixture-layout failures + 1 concurrent-worktree failure) | **184 passed**, exit 0 (85.15s) |
| Re-anchoring guard pair (2) | 10 passed | **10 passed**, exit 0 (6.33s) |
| Review P1 (F-1) | open in dated 2026-11-09 review record | closed on re-measurement; dated follow-up appended to `review.md` (2026-11-09 text preserved) |
| Registry `.specify/features.md` row 090 | `Implemented` (claimed status then exceeded by block verdict) | stays `Implemented` — now matches closure `accept`; no registry edit made |

## D3-F001 — resolution (Option 3: close the 092 slice first)

### 1. Contracts landed / clause claims resolved

The eight `contracts/nd-*.contract.md` pages existed but used clause ids `ND-C-NNN`. That fails the single clause-syntax
owner (`shared/definitions/contract-clause-definitions.md` §2 — id form `C-<digits>`), so `clause_extract.form_of`
returned `md-none` for all pages and `validate-tasks.py` reported all 62 `[green:]` claims `green-dangling`. The
archived 092 sources (`contracts/*.contract.md`), the tasks' `[green: ...#C-NNN]` claims and the guard tests' clause
comments all use bare `C-NNN` (no collision with the four re-anchoring pages' `C-1`…`C-9`). Another mismatch: two
`.specify/memory/features.md` citations in `nd-acceptance-readability.contract.md` vs the archived source's
`.specify/features.md`.

- Repair: restored every `ND-C-` → `C-` in the 8 pages (clause ids + intra-page cross-references; clause count
  unchanged at 62), and aligned the two registry-path citations to `.specify/features.md`. Compared against archived
  092 sources after normalizing the `nd-` filename prefix and the Feature header line: pages identical.
- Files changed: `.specify/specs/090-re-anchoring/contracts/nd-*.contract.md` (8 files).
- Verification:
  - `clause_extract.form_of` / `extract_clauses`: 7 × `md-heading`, 1 × `md-bold-closed`; counts 8/14/12/16/11/17/10/7
    ids — 62 total.
  - `/usr/bin/python3 .specify/scripts/python/validate-tasks.py .specify/specs/090-re-anchoring/tasks.md` → exit 0,
    `PASS … 0 error(s), 0 warning(s)`.
  - `/usr/bin/python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/090-re-anchoring --json`
    → exit 1, `status: uncovered` (pre-existing corpus drift: 785 uncovered / 203 beyond the 2026-11-09 frozen
    baseline, all from other specs — `052` 107, `051` 63, `050` 61, `084` 59, `093` 57, `101` 49, … — plus 103
    unparsable legacy files; no `090`/`nd-` clause is uncovered); `fr.universe 10 / claimed 10 / uncovered []`;
    `clause.claimed 93` (31 + 62), `claims_outside_corpus []`. The dated baseline was not re-frozen.
  - `/usr/bin/python3 scripts/python/sync-mirrors.py --check` → exit 0 (all pairs ok).

### 2. Rows closed with evidence vs formally deferred

All 116 previously-open `T###A` rows were audited against the tree (engine, contract tests, seam tests, owner page,
archived reports `092-u01…u15`, `092-seatA…V2`, `092-*-report.txt`, `test-evidence/spec-repair-092-non-disposable.md`).
Every closed row carries concrete path/line/test evidence in `verification.md` § 092 slice closure (2026-12-15);
deferred rows carry `<!-- deferred: <reason> -->` in `tasks.md` plus `deferred_tasks=` in `verification.md`.

- **Closed `[X]` — 81 rows**:
  - Engine P2: T043A–T056A, T058A–T061A, T063A–T070A (26) — engine skeleton/CLI/exit codes/declaration/zero-write/
    sharding/determinism/mirror projection/status-unreadable/reason code/missing fields/false-closed-set/no private
    vocabulary/reproducible reading/eight-class loop/4 structure classes/4 state classes/entry evidence/per-class zero/
    JSON+human projections/coverage declaration first/unevaluated counted/closed derived/reader questions/mirror
    generation/verbatim status emission. Tests: `test_c601…c608`, `test_c101…c107`, `test_c105`, `test_c203`,
    `test_t092`, all passed in the 184-test run; CLI probes exit 0/0/2.
  - Seam P3 + P4 + bypass: T072A–T079A, T155A, T080A, T081A, T082A, T156A (13) — `skills/internal/manage-history/SKILL.md`
    § 四段形态 / Step 0/A/B / execute (`:24-122,192-220`), `templates/commands/history.md:32-34`, per-tool copies
    (`test_c10_runtime_copies_exist_for_every_present_tool` passed), mirror byte-identical, expression-compatibility
    registration (`:514-517,830-855`), archived `notes/quickstart-run.md` § T082 recorded, seam tests
    (`test_non_disposable_seam.py` 26 functions; `test_non_disposable_seam_bypass.py` 14 tests) passed.
  - Instructions pointer P4: T083A–T085A (3) — `templates/instructions-template.md:252`, `.specify/instructions.md:141`,
    size 42,942 B ≤ `INSTRUCTIONS_BUDGET_BYTES=43,008`, symlinks intact; `test_a7_section_counts_20_to_21_and_21_to_22`
    passed.
  - Guard P5: T086A–T089A, T090A–T100A, T111A–T115A (20) — all legs present (`test_t086_*`…`test_t100_*` in
    `tests/contract/test_non_disposable_contract.py`; `test_t111_*`…`test_t115_*` in
    `tests/contract/test_non_disposable_seam.py`), all passed; T089A's byte-identical and mutation legs both passed in
    the final 184-test run.
  - Repair P6: T120A–T136A (17) — A1 089 verification machine block/smoke (`:20-22,50-52`), A2 084 verification
    recheck (`:12,70-81`), A3 090 registry row `Implemented` (`features.md:103`), A4 089 tasks validate-tasks 0 errors
    (exit 0), A5 085 plan six-field tensions (`validate-decision-tensions.py --spec 085 --json` status ok, exit 0),
    A6 080 requirements `**Path**` markers + verification smoke, B1 086 C-016 superseded + guard updated, B2 085
    C-007/C-008 + C-001 markers, B3 067 runner superseded, B4/B5 efficiency-model evidence-path owner spelling +
    085/086 pointer notes, C1 089 bindings 089, C2 089 team at `.specify/teams/089-script-interface-contract/`
    (`name: SDD Temporary Team 089`), C4 088 contract headers(8)+team slug 088, G1/G2/G3 reanchor guard repairs
    (additive mutant test, `first_no` fix, full `RULE_SET`) — all evidenced in `verification.md` table.
  - Closure/tail: T152A (092 detail Latest Review/Key Changes updated), T158A (Unattended Mode owner section +
    ambient pointer + archived evidence file) (2).
- **Deferred `[~]` — 35 rows** (no fake closure; each has a named reopening artifact):
  - T057A — stub-substitution guard leg absent from the contract guard suite; engine merged emission present.
  - T062A, T071A — implementation present but required recordings in archived `notes/quickstart-run.md` were never
    produced (its own § T082 note states so); archive read-only.
  - T101A–T110A, T116A–T118A (13) — named guard legs absent from `tests/contract/test_non_disposable_contract.py`
    (46 test functions ending at T100; `QUESTION_KEYS`/`COVERAGE_KEYS` defined but unused); T109A: mirror pair is
    byte-identical with no projection marker, exact-once-marker leg absent; engine behavior exists for these rows.
  - T119A, T137A, T138A — `repair-corpus.md` never produced (archive read-only).
  - T139A–T142A, T145A, T146A — `shift-092.md` never produced (archive read-only).
  - T143A — owner page § Handoff Rows lacks the 12 declared pointer rows (file outside batch write scope); T144A —
    8/12 handoff markers landed; F2, F4, H1, H2 markers absent in receiving bodies outside batch write scope.
  - T147A–T151A, T153A, T154A — archived 092 `verification.md`, implement-stage `tasks-gates.txt` readings, `INDEX.md`
    absent; 092 registry row is `Relocated`; `F-1 (092)` register row absent; archive read-only / out of scope.
  - T157A — spec-local teams relocated to `.specify/teams/` by a later layout; named
    `test-evidence/team-path-migration.txt` never produced.

### 3. Guard-surface correction (in-passing, disclosed)

`tests/fixtures/non-disposable/corpus-a1` and `corpus-x` kept their feature registry at `.specify/session/features.md`
after feature 105's store-layout migration, while the engine resolves `FEATURES_REL = ".specify/features.md"`. Four
tests were red as a result (`test_c103_*[corpus-a1|corpus-x]`,
`test_c105_status_unreadable_reads_the_closure_verdict`, `test_c203_missing_field_names_are_read_from_the_owner_page`).
Moved both non-empty fixture registries to `.specify/features.md` (the other fixtures' empty tables untouched); 13/13
targeted tests then passed and the full 4-file non-disposable suite read 184 passed, exit 0. No test assertion was
changed. `test_t089_a_full_run_is_byte_identical_on_git_status` passed on this quiescent run (a prior run failed under
sibling-batch concurrent edits — environment, not engine write; `test_c602_*` digest legs passed throughout).

### 4. Review P1 (F-1) repair and re-measurement

- Verified the current tree: `shared/definitions/re-anchoring-definitions.md` §1.1 is the single eight-member rule
  anchor enumeration (①–⑧), §1.2 Q1 and §3 are pointers; `tests/contract/test_sdd_loop_driver_reanchor.py` asserts the
  ordering via `_assert_rule_first` and the additive mutant arm
  `test_additive_goal_verdict_before_the_rules_verdict_reds` (inserts `Goal verdict: on-track — goal first` ahead of
  the rules-first sentence and asserts red); the former tautological `first_no == "1"` assertion now reads
  `first_no`/`following_no` from the text (`:135-140`).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_sdd_loop_driver_reanchor.py tests/contract/test_reanchoring_contract.py -q` → exit 0, **10 passed** in 6.33s (raw in
  `test-evidence/092-slice-closure-tests-2026-12-15.txt`).
- Appended an additive dated follow-up to `.specify/specs/090-re-anchoring/review.md` (§ Dated convergence — 2026-12-15);
  the 2026-11-09 verdict rows remain verbatim. Updated `verification.md` (§ 092 slice closure convergence (2026-12-15)),
  `tasks.md` (row states + dated closure note), `plan.md` (dated clause-id convergence note). Added dated test evidence
  `.specify/specs/090-re-anchoring/test-evidence/092-slice-closure-tests-2026-12-15.txt`.

### 5. Registry state decision

`closure-acceptance-check.py` reads `verdict: accept` with `claimed_status: Implemented` from `.specify/features.md`
row 090 — the claimed status now matches the canonical gate (`completion_conditions` all true), so row 090 is left
`Implemented` (no registry edit). Row 092 remains `Relocated` (merge disposition recorded 2026-11-22).

## Commands and exits (2026-12-15)

- `clause_extract` (normalized diff vs archived 092 sources; form/clause count per nd-* page) → all pages parse; 62 clauses.
- `/usr/bin/python3 .specify/scripts/python/validate-tasks.py .specify/specs/090-re-anchoring/tasks.md` → exit 0, 0 errors / 0 warnings.
- `/usr/bin/python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/090-re-anchoring --json` → exit 1, `status: uncovered` (pre-existing corpus-wide drift, see above); fr 10/10; claimed 93; claims_outside_corpus [].
- `/usr/bin/python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/090-re-anchoring --json` → exit 0, `verdict: accept`, `claimed_status: Implemented`, reasons [], final_path 4/4 pass, tasks {closed 162, deferred 35, open 0, in_progress 0}, smoke exit_code 0 / evidence exists.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_non_disposable_contract.py tests/contract/test_non_disposable_check.py tests/contract/test_non_disposable_seam.py tests/contract/test_non_disposable_seam_bypass.py -q` → exit 0, **184 passed** in 85.15s (raw saved).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_sdd_loop_driver_reanchor.py tests/contract/test_reanchoring_contract.py -q` → exit 0, **10 passed** in 6.33s.
- Non-disposable targeted re-run after fixture fix (13 tests) → exit 0, 13 passed.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_fast_fail_discipline.py::test_a7_section_counts_20_to_21_and_21_to_22 tests/contract/test_docs_command_template.py::test_c10_runtime_copies_exist_for_every_present_tool -q` → exit 0, 2 passed.
- `/usr/bin/python3 .specify/scripts/python/validate-tasks.py .specify/specs/089-script-interface-contract/tasks.md` → exit 0, 0 errors (68 pre-existing warnings).
- `/usr/bin/python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/085-sdd-temporary-goal-team --json` → exit 0, status ok.
- `/usr/bin/python3 scripts/python/non-disposable-check.py --version` → exit 0 (`0.0.22`); `--help` → exit 0; `--bogus` → exit 2; `--roots --root .` → exit 0 (declared roots listed; two declared-but-absent reported).
- `/usr/bin/python3 scripts/python/sync-mirrors.py --check` → exit 0.

## Changed paths (this batch)

- `.specify/specs/090-re-anchoring/contracts/nd-*.contract.md` (8 files — clause ids `ND-C-` → `C-`, two registry-path citations aligned)
- `.specify/specs/090-re-anchoring/tasks.md` (116 row states: 81 closed / 35 deferred with reasons; dated closure note)
- `.specify/specs/090-re-anchoring/verification.md` (dated 092 closure convergence section + `deferred_tasks=`)
- `.specify/specs/090-re-anchoring/review.md` (dated F-1 convergence follow-up; 2026-11-09 content kept)
- `.specify/specs/090-re-anchoring/plan.md` (dated clause-id convergence note)
- `.specify/specs/090-re-anchoring/test-evidence/092-slice-closure-tests-2026-12-15.txt` (new raw test readings)
- `tests/fixtures/non-disposable/corpus-a1/.specify/features.md` (moved from `.specify/session/features.md`)
- `tests/fixtures/non-disposable/corpus-x/.specify/features.md` (moved from `.specify/session/features.md`)
- `.specify/features.md` row 090 was **not** edited (decision: keep `Implemented`; file shows dirty from sibling batches).

## Residual / blockers

- **35 deferred `T###A` rows** — each has an inline reason in `tasks.md` and a entry in `verification.md`
  (`deferred_tasks=`); reopening condition is the named artifact/leg landing in its owning scope. Main classes:
  missing guard legs in `tests/contract/test_non_disposable_contract.py` (T057A, T101A–T110A, T116A–T118A),
  never-produced archived 092 evidence files (`repair-corpus.md`, `shift-092.md`, `verification.md`, `INDEX.md`,
  implement-stage gate readings), missing handoff markers F2/F4/H1/H2 (T144A; 8/12 landed), owner-page 12 handoff rows
  (T143A), `F-1 (092)` register row (T154A), and team-path migration record (T157A).
- **Accountant corpus drift** — `account-clause-coverage.py` still exits 1 (`status: uncovered`: 785 uncovered / 203
  beyond the 2026-11-09 frozen baseline, all other specs + 103 unparsable legacy files); the 090/nd-* clauses are fully
  claimed and the FR lane is 10/10. Not caused by this slice; no baseline re-freeze performed.
- **Plan/data-model prose** still names `ND-C-NNN` in dated design paragraphs; a dated convergence note was added to
  `plan.md` (data-model kept as dated record).
- No blocker remains for closure: `closure-acceptance-check` = `accept`.

## Anomaly lines

ANOMALY: `contracts/nd-*.contract.md` carried `ND-C-NNN` clause ids that the clause-syntax owner (`C-<digits>`) cannot parse while `tasks.md` `[green:]` claims and archived 092 sources use `C-NNN`; corrected in place by restoring `C-NNN` (and two stale `.specify/memory/features.md` citations to `.specify/features.md`) — correction-applied.
ANOMALY: `tests/fixtures/non-disposable/corpus-{a1,x}` kept their registry at `.specify/session/features.md` after feature 105's layout migration while the engine reads `.specify/features.md`, leaving four guard tests red; moved both non-empty registries to `.specify/features.md` — correction-applied.
ANOMALY: the first T057A deferral comment mentioned the guard test path, which made `validate-tasks.py` report a new `green-path-divergence` warning; reworded the reason comment and the validator returned to 0 errors / 0 warnings — correction-applied.

ALIGNMENT-REMEDIATION-DONE
