# Verification — Driver Gate Batch (Feature 119)

**Baseline commit**: `cc909e99c24a` (implement entry; containment referent `1d6a6a8e9`) | **Date**: 2026-12-07

baseline_commit=cc909e99c24a176bb4a3fcb8b890bcad5983839d
baseline_date=2026-12-07
baseline_branch=119-driver-gate-batch

implementation_date=2026-12-07
post_change_commit=f4d1ce0ff

## Smoke record

smoke_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/contract/test_verifier_dispatch_death.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/smoke-119.txt

The smoke walks the two `final`-path gates end to end (gate ① engine advisory on the
seeded fixtures; gate ③ death readings + containment assertion on the seeded event
streams): 26 passed in the recorded reading.

## Success criteria readings

SC-001_status=pass
SC-001_value=pass — md-none and legacy-namespace fixtures each yield one clause-form advisory naming path/form/clause count at plan and again at tasks; decision pass, exit 0; --strict keeps it non-blocking; clean C- contract silent; tests unit/test_pre_analyze_clause_form.py::test_deficient_contracts_each_get_one_finding_with_the_five_keys, ::test_tasks_stage_reemits_the_same_findings_independently, ::test_strict_keeps_the_advisory_non_blocking
SC-001_note=Emitted by the T011 green row; evidence implement-us1.txt + smoke-119.txt.

SC-002_status=pass
SC-002_value=pass — E1 recurrence-two-lines / E2 downstream-anomaly-attribution are readable once in efficiency-model.md § 6.6, the advisory message points there, and no automatic upgrade occurred (decision pass / exit 0 readings identical to SC-001); tests ::test_escalation_owner_section_carries_e1_e2_exactly_once, ::test_roster_declares_the_check_severity_and_strict_exemption_once
SC-002_note=Owner text + roster policy assertions in the same suite; no upgrade path is exercised anywhere in this run.

SC-003_status=pass
SC-003_value=pass — seeded streams derive dead:wall-clock and dead:no-progress with a 1/2 fallback rate and not_evaluated on zero dispatches, using the wall-clock cap (12 min) and N (20) parsed out of the paragraph; the paragraph carries the U5 stop actions (stalled spine + four-element handoff; no retry consumed; no Registry transition), the fallback base literal with owner pointers, the verifier-dispatch row carrier, and the no-kill ban whose containment assertion reads zero signal-form hits over the references corpus (kill -0 probes and the ban sentence excluded, synthetic negative control red)
SC-003_note=Emitted by the T016 green row; evidence implement-us2.txt + smoke-119.txt.

SC-004_status=pass
SC-004_value=pass — two differently scoped grants are judged by the latest strictly-greatest seq; malformed members are named authorization seq N: <problem>; legacy-only reads as one implicit non-restrictive grant with the pre-change verdict and 1 latest=implicit; unmarked coexistence and rows outside the latest grant are named; loop-state.py and the existing audit guard are byte-identical; tests unit/test_audit_budget_authorizations.py — bound reading over the three-file gate set `68 passed in 9.37s` (implement-us4.txt)
SC-004_note=Emitted by the T026 green row; evidence implement-us4.txt. The per-file count this row previously quoted (`7 passed`) exists only in the unbound `notes/quickstart-run.md` and is withdrawn; the bound reading is the one cited.

SC-005_status=pass
SC-005_value=pass — the seeded pair reads recurrence 2 with a promoted disposition via the declared identity rule; legacy free text reads 1 with bytes unchanged; recurrence 2 without disposition and the identity-less entry each produce their advisory report rows naming the observation; the five agenda parts and the rollback sentence are unchanged and the guard file is byte-identical; tests contract/test_checkpoint_recurrence.py + integration/test_checkpoint_recurrence_flow.py — bound reading over the three-file gate set `1 failed, 15 passed in 6.30s` (implement-us5.txt)
SC-005_note=Emitted by the T031 green row; the guard's one failing row is a pre-existing baseline failure (decomposition-model.md §22 title drift, same name frozen in baseline-failed.txt), unrelated to the protocol parts. The per-file count this row previously quoted (`10 passed`) exists only in the unbound `notes/quickstart-run.md` and is withdrawn; the bound reading is the one cited.

SC-006_status=pass
SC-006_value=pass — the segment rule exists once in dispatch-recipes.md § 阶段子代理预算与分段 (test-writing / implementation+green boundary, per task row × measured turns, pointer-only TDD owner), the stage constant and package-boundary literals are unchanged, the stricter decomposition bound stays in wp-gate.py, and git diff 1d6a6a8e9 -- scripts/ agents/ is empty; tests contract/test_dispatch_recipes_tdd_segment.py — bound reading over the two-file gate set `32 passed in 6.29s` plus the declared-serial pass `1 passed, 32 deselected in 17.31s` (implement-us3.txt)
SC-006_note=Emitted by the T020 green row; evidence implement-us3.txt. The per-file count this row previously quoted (`7 passed`) exists only in the unbound `notes/quickstart-run.md` and is withdrawn; the bound reading is the one cited.

SC-007_status=pass
SC-007_value=pass — each of the five gates has at least one automated evidence line run through scripts/bash/run-tests.sh (implement-us1…us5.txt), and the combined gate reading of 180 tests yields zero NEW failed names versus the frozen baseline: comm -13 prints nothing (final-failed.txt carries one name, frozen in baseline-failed.txt)
SC-007_note=Emitted by the T033 reading; evidence implement-containment.txt + final-failed.txt. **This is a local-subset reading, not a closure-slot reading**: `final-failed.txt` was written by a 14-file / 180-test targeted run (`tier=fast`), while the closure slot's program is `run-tests.sh --full --names-out <spec-dir>/final-failed.txt` (`efficiency-model.md` §2.1). No `--full` closure reading exists on this line; the file MUST NOT be read as the default closure reading — see § Notes.

SC-008_status=pass
SC-008_value=pass — the containment drift test pins BASELINE_COMMIT 1d6a6a8e9: the seven C-603 guard suites are byte-identical, the six-source-root diff yields only the seven declared owner surfaces with all mirrors byte-identical and a clean working tree, tests/ carries only additions plus the declared edit tests/unit/test_pre_analyze_check.py, and the added driver text has zero blocking-pattern hits; two fresh-context read-only reviewers independently returned PASS with the same derived set (containment-review.txt), no verdict divergence
SC-008_note=Emitted by T032/T033/T034; evidence containment-review.txt + implement-containment.txt + containment-diff.txt.

## Evidence records

sample_id=SC-001
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt
evidence_sha256=b4b1bfb1ab90118db4e4d35130f7c74fc784cbe8de61f9516314e46a1ead6892
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt
evidence_sha256=b4b1bfb1ab90118db4e4d35130f7c74fc784cbe8de61f9516314e46a1ead6892
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us2.txt
evidence_sha256=237dd39d35d9070534b66f0ab9ea8f4294531224d321b18cfca159821f77dfff
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us4.txt
evidence_sha256=fe40db78dbb063d9fa307983a5dd16aca330385117e9b73570a21d6528a16486
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us5.txt
evidence_sha256=9c967622ac4d0c4b4224d6ce291761692774c023b64977c01add6b7ae20ea8a7
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us3.txt
evidence_sha256=b4abbefefd375bbb7d64338cb3828cea160ff39f2e27614285d5af03ad278370
verdict=pass

sample_id=SC-007
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/implement-containment.txt
evidence_sha256=06086ebcbe4f78b4e6917605fd6bb28fcb8e38f88e726de13785b3a03963d8d3
verdict=pass

sample_id=SC-008
evidence_path=.specify/specs/119-driver-gate-batch/test-evidence/containment-review.txt
evidence_sha256=22b77d97005e80471dcb874a697ffdf5ba8924c7d4e40039eab8ad6267057169
verdict=pass

## Joint acceptance rows

RS-001_joint_acceptance=pass — every recorded test ran on CPython 3.11.11 through the single test entry; new third-party imports: zero.
RS-002_joint_acceptance=pass — the clause-form findings call clause_extract.form_of() only (no second form implementation added).
RS-003_joint_acceptance=pass — the runner is the only test entry; watcher verdicts/exit codes untouched (watch-model guards green).
RS-004_joint_acceptance=pass — all fixture and contract tests ran through scripts/bash/run-tests.sh; zero new failed names vs the frozen baseline.

## Deferred tasks

deferred_tasks=

## Notes

- **Analyze4 carried LOW dispositions (non-blocking, report §12)**: F-37 — fixed in this
  run (the T012 row now cites the C-306 row fields by clause reference, removing the
  field-set drift). F-36 / C-27 / C-28 — recorded readings, not edits: `contracts/` is
  this feature's declared read-only implement surface (tasks.md § Path Conventions), so
  the C-313 traceability row and the `derived_from_seq` `<n>` referent stay as written;
  the implemented readings are: `<n>` names the authorization seq the retained value was
  derived from and the audit validates marker presence + integer form (resolution checks
  would be a behavior change beyond FR-014). **Corrected in the review round 1 repair**: the
  earlier wording of this note explained the absence of `verifier-dispatch` rows by asserting
  the `driver-u4` / `host-no-subagent` path. That is not the real path — the same run's
  `test-evidence/containment-review.txt` records **two fresh-context read-only reviewers
  dispatched on `b71f23d20`** (T034 / C-608). No `verifier-dispatch` row was written for them,
  and no rule in this run decides whether a containment reviewer counts as a verifier
  dispatch; the absence of the row is therefore recorded as an **undecided gap**, not as a
  consequence of the `driver-u4` path. G-31 —
  resolved by the registry/detail update landing with this status flip (row 119 carries
  the implement record and the detail's Related Files gains `checklists/driver-gates.md`).
- **Pre-existing baseline failure disclosed**: `tests/contract/test_checkpoint_protocol.py::test_the_goal_team_sentences_use_the_new_keys_and_the_stage_chain_is_unchanged`
  fails at the baseline commit `1d6a6a8e9` too (decomposition-model.md §22 still reads
  "Team mode (scope = spec)" where the guard expects the goal-bound title); it is frozen
  in `baseline-failed.txt` and is not caused by this feature. The guard file itself is
  byte-identical; all of its checkpoint-protocol assertions are green.
- No task is deferred and no `final`-path criterion is in blocked/deferred/fail; the
  closure verdict was produced by `scripts/python/closure-acceptance-check.py` over this
  tree before the status flip.

### Review round 1 repair — evidence honesty and provenance (2026-12-07)

- **A1 — `notes/red-first-evidence.md` rewritten to the true timeline.** The file previously
  asserted that every red run preceded its implementation row and that the pasted output was
  the runner's own tail with the runner's exit status. Both assertions are withdrawn: each
  story's test file, implementation and record section entered history in **one** commit
  (`92311143e` / `dddfc83b8` / `179cc8e1f` / `609f49f15` / `46abf9463`), so nothing in this
  range orders a red run before its implementation; the two recorded red timestamps
  (`09:35Z`, `09:52Z`) postdate the commits that carry their own sections and are impossible
  as recorded; the pasted blocks are filtered `FAILED` node-id lists with no summary line,
  no timing and no exit status; and no capture artifact of any red run exists in this tree.
  The record now carries `red-run-after-implementation` (US1, US2) or
  `red-run-timing-unverifiable` (US3–US5) per section. The `FAILED`/green partition is
  retained and was re-verified against the six committed suites (34 `FAILED` ids all exist;
  the 16 unlisted names are exactly the rows each section calls green). The `exit` half of
  the T005/T013/T017/T022/T028 mandate ("record command/output/exit") was never captured and
  is not claimed.
- **I2 — the closure slot holds a non-closure reading.** `final-failed.txt` was written by a
  14-file / 180-test targeted run (`tier=fast`), not by the closure slot's program
  `run-tests.sh --full --names-out <spec-dir>/final-failed.txt`. Per `efficiency-model.md`
  §2.1 this label is the required marking: **the file is an earlier, non-closure reading and
  MUST NOT be read as the default closure reading; no round-suffixed closure sibling exists
  because the closure slot has not been run on this line.** The file's bytes are unchanged
  (a comment line inside it would enter the `comm -13` comparison as a new failed name).
- **A3 — `test-evidence/implement-us1.txt` is a trimmed excerpt; a full capture is attached.**
  The bound artifact keeps its bytes (no author prose appended). Its pytest portion was
  reproduced byte-for-byte by re-running the recorded command at `f4d1ce0ff`; the full capture
  with command, timestamp and exit status is
  `test-evidence/implement-us1-full-capture.txt`
  (sha256 `c6f4e56aaf818c905e59ad9b7dddd46c36243425156088c2e8fd4f077e2f1d3c`, exit status 0,
  `31 passed in 6.54s`). `run-tests.sh … -q` suppresses pytest's session header by design;
  the absent summary/timing/exit status are what the excerpt lacked. Lines 8–11 of
  `implement-us1.txt` are gate-CLI output whose invocation was never recorded — disclosed,
  not reconstructed.
- **A6 — the full-suite capture is now tracked.** `notes/baseline-full-suite.log`
  (tier=full, 226-name baseline) was ignored by `.gitignore:40` (`*.log`) and is force-added
  by this repair; the review stage's own captures `test-evidence/review-targeted-run.log` and
  `test-evidence/review-smoke-rerun.log` are force-added for the same reason.
- **A8 — `post_change_commit` now names the real interval head `f4d1ce0ff`.** A file cannot
  name the commit that carries itself, so the commit landing this repair is its successor;
  that self-reference limit is the framework finding F12, not a reading error here.
- **A2 / A5 — the GATE-1 whole-tree property is disclosed as unverified** in `tasks.md`
  (the check command now carries the `--full` it always needed), and the unsourced `"27 A"`
  attribution was removed from `containment-review.txt`, whose reconciliation now states the
  verified `28 A + 1 M` at `b71f23d20` and the staleness of `containment-diff.txt`
  (captured at `46abf9463`: 144 rows / 27 A + 1 M under `tests/`). `SC-008`'s
  `evidence_sha256` was recomputed for the edited file.