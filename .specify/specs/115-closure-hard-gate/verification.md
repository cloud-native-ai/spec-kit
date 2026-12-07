# Verification — Closure Hard Gate (Feature 115)

**Requirement**: `115-closure-hard-gate` | **Branch**: `115-closure-hard-gate` | **Date**: 2026-12-07

baseline_commit=d916a57ecb8aa7faab7efd1b3acfd18da17c8fd3
baseline_date=2026-12-07
baseline_branch=115-closure-hard-gate
implementation_date=2026-12-07
EVIDENCE_DIR=.specify/specs/115-closure-hard-gate/test-evidence

The measured tree of this run is named by `CLOSURE_READING_COMMIT` in
`test-evidence/stage-evidence-index.md`, not by a `post_change_commit` line here: this file is part of
the tree it describes, so it cannot name its own commit.

## Recorded bounds (C-204)

HARD_GATE_BASE_SHA=6a8757bea6fc619dc914fc9fcb9267b554b23198
HARD_GATE_END_SHA=18ff1bb7819d9edd53ef93a2025847c654c65b1d

The `base` bound is this feature's clarify close-out records commit. The `HARD_GATE_END_SHA` row was
written by T021 with the last content commit (the pre-flight reading's `end`, `bfeac954b…`) and is
rewritten here by the driver U4 to the implement close-out commit itself
(`18ff1bb7819d9edd53ef93a2025847c654c65b1d` — the flip commit carrying the payload, the reading
identity rows and both carriers) before the authoritative reading. `end^` is therefore
`3acc79123a6ef6e6a11a1f275986ea350ea489b0`, the tree named by `CLOSURE_READING_COMMIT` in
`test-evidence/stage-evidence-index.md`, which is what the guard's end-binding conjunct (N-02)
requires. A missing row is the guard's declared loud failure — it MUST NOT degrade to `base..HEAD`.

## Evidence records

One record per recorded `pass`, shape owned by `templates/verification-log-template.md` § Evidence
records. `evidence_sha256` is SHA-256 over the archived file's bytes at the time of this repair
(`sha256sum`-compatible); `evidence_path` is repo-relative.

sample_id=SC-001
evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict.json
evidence_sha256=d70576979fe5a3ae9d9283ba360ef896a6ca41655fa677141fa4d1efcccad168
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/115-closure-hard-gate/notes/red-first-evidence.md
evidence_sha256=71c07d01c12196896159450747a581988ec9ee3d02a55bedf8f77dc88a28b608
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/suite-comparison.txt
evidence_sha256=5bcc293e7cc91aca027269d785979f0c8e3c5a6c64c92364d029ab5cd22be5ac
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/scan-readings-t017.txt
evidence_sha256=261453d5ddac06c493ab1e6a5be032f4f5fe901d33c52039d27149cd1efc3f7d
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/repair7-guard-run.txt
evidence_sha256=4b16749c161a9d91cc9fbc279bd840ab0ce8a676ec0b98f9df597350c1aaeb56
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/guard-full-run.txt
evidence_sha256=50497feede3cd4c4950848311d4eec1c99cc9aa5781136c8615de1814bfa2d10
verdict=pass

SC-005's binding is the authoritative post-close-out containment reading (driver U4 element (6)):
the guard module run over `base..end` with `end` = the implement close-out commit, exit 0, 16
passed. SC-006's binding is the implement-stage full-module green run; the red leg that precedes it
stays recorded in `notes/red-first-evidence.md` (bound above as SC-002's evidence, since the same
record carries the T013 row that pins SC-002's three named tests).

## Success criteria readings

SC-001_status=pass
SC-001_value=pass — accept fixture exit 0 with the payload at test-evidence/smoke-closure-verdict.json; block fixture exit 1 with the emitted reason status-claims-implemented-but-blocked and its payload at test-evidence/smoke-closure-verdict-block.json; empty spec directory exit 2 writing no payload and leaving a pre-existing payload byte-identical (notes/quickstart-run.md S-1…S-3b). The no-record class is pinned by the C-104 clause guard test_block_forbids_flip_and_signal_clause, which asserts that a textual "checker accept" with no payload file is not a reading.
SC-001_note=final path; the execution-side obligation is defined once in shared/workflow/acceptance-hardening.md § Feature Status § The record-based hard gate at implement close-out

SC-002_status=pass
SC-002_value=pass — the driver U4 paragraph names every refusal branch (payload missing / empty / unparsable; identity row absent or mismatched; payload verdict not accept; re-run verdict not accept; the two verdicts disagreeing; an unreproducible waiver set; the post-close-out containment reading missing or not green) plus the release condition and the U4 reading record; asserted by test_u4_additive_readings_present, test_u4_failure_modes_named and test_waiver_reproduction_clause (notes/red-first-evidence.md T013 row).
SC-002_note=final path; text-level deterministic assertion, no behavioural fixture (C-107 / C-108 / C-112)

SC-003_status=pass
SC-003_value=pass — the six-module set reads 16 failed / 138 passed and its failed names are identical to the frozen baseline, name for name: zero NEW failed names (test-evidence/suite-comparison.txt, test-evidence/suite-current-names.txt vs test-evidence/suite-baseline-names.txt). The judgement engine and the completion-sentinel declaration match their C-201 SHA-256 pins and the four conditions and four Blocked transitions are byte-identical to their pinned text.
SC-003_note=supporting path; EP-007 fallback — the frozen baseline and its 16 pre-existing names are disclosed below

SC-004_status=pass
SC-004_value=pass — the owner subsection heading appears as a heading line exactly once in the framework-source scan domain, the fixed file name census is exactly 2 (owner subsection + driver U4 paragraph), each consumption surface carries exactly one pointer line, and no surface carries a second copy of the owner's four-condition block (test-evidence/scan-readings-t017.txt).
SC-004_note=supporting path; C-109 / C-110 / C-203

SC-005_status=pass
SC-005_value=pass — the declared fan-out containment guard and the six in-set structural invariant classes are green over the recorded range base..end; the pre-flight readings are test-evidence/fanout-guard-run.txt and test-evidence/guard-full-run.txt, and the authoritative reading over the close-out range is the driver U4's (C-107 element 6), recorded at test-evidence/repair7-guard-run.txt with `end` = 18ff1bb7819d9edd53ef93a2025847c654c65b1d and `end^` = 3acc79123a6ef6e6a11a1f275986ea350ea489b0 = `CLOSURE_READING_COMMIT` (the N-02 end-binding conjunct applies and holds).
SC-005_note=supporting path; one-shot and bounded — the claim's judged range is exactly base..end, and no commit after end is judged by this gate

SC-006_status=pass
SC-006_value=pass — the guard module tests/contract/test_closure_hard_gate.py carries the 16 declared tests in five groups and is green through the single entry scripts/bash/run-tests.sh; the red leg (14 failed / 2 passed, exit 1, no collection error) was recorded before any source edit in notes/red-first-evidence.md.
SC-006_note=supporting path; C-206 red-before-implementation

## Joint acceptance rows

RS-001_joint_acceptance=pass — the closure engine is consumed through its declared surface only (--spec-dir / --json-out / --waive); no new invocation form, and the file is byte-identical to its C-201 pin.
RS-002_joint_acceptance=pass — the guard module runs on the pinned CPython 3.11 interpreter with the standard library only; no new dependency.
RS-003_joint_acceptance=pass — every test execution of this stage went through scripts/bash/run-tests.sh; no interpreter-level test command was used.
RS-004_joint_acceptance=pass — the U4 readings are plain POSIX shell invocations of the unchanged engine; no new runner.

## Smoke record

smoke_command=python3 scripts/python/closure-acceptance-check.py --spec-dir tests/fixtures/acceptance-hardening/positive --json-out .specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict.json
smoke_exit_code=0
smoke_evidence_path=.specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict.json

The smoke command is quickstart S-1 verbatim (notes/quickstart-run.md); its payload is the evidence
file. The path is repo-relative because the checker resolves the evidence path against the repository
root, never against the current working directory.

## Frozen-baseline disclosure (EP-007 fallback)

- **Frozen baseline path**: `.specify/specs/115-closure-hard-gate/test-evidence/suite-baseline-names.txt`
  (captured at implement entry, 2026-12-07T12:17:28Z; transcript `test-evidence/suite-baseline-run.txt`).
- **Comparison**: name-level, `LC_ALL=C comm -13 <baseline> <current>`; a fixed failure count is not a
  criterion. Current reading and comparison: `test-evidence/suite-comparison.txt`.
- **Pre-existing failed names (16)** and their two cause classes, neither of which this feature may
  repair (FR-006 forbids an engine change; SC-005 forbids edits to existing tests or fixtures):

| # | Failed name | Cause class |
|---|-------------|-------------|
| 1 | `tests/contract/test_closure_acceptance_check.py::test_audit_reports_only_affected_features_and_exits_zero_despite_the_finding` | (a) |
| 2 | `tests/contract/test_closure_acceptance_check.py::test_audit_reports_the_affected_feature_with_claim_verdict_and_every_reason` | (a) |
| 3 | `tests/contract/test_closure_acceptance_check.py::test_audit_skips_a_row_whose_spec_path_names_nothing_without_leaving_the_mode` | (a) |
| 4 | `tests/contract/test_closure_acceptance_check.py::test_audit_writes_nothing` | (a) |
| 5 | `tests/contract/test_gate_wiring_081.py::test_a_block_lands_blocked_after_the_record` | (a) |
| 6 | `tests/contract/test_gate_wiring_081.py::test_a_passing_line_merges_and_records_merged` | (a) |
| 7 | `tests/contract/test_gate_wiring_081.py::test_the_resolution_input_error_shapes_refuse_without_inventing_a_spec_dir` | (a) |
| 8 | `tests/unit/test_loop_state_engine.py::test_dead_no_exit_record_is_never_done` | (b) |
| 9 | `tests/unit/test_loop_state_engine.py::test_derived_deadline_overrun_with_live_process_is_timeout_watch` | (b) |
| 10 | `tests/unit/test_loop_state_engine.py::test_derived_dead_no_signal_and_running` | (b) |
| 11 | `tests/unit/test_loop_state_engine.py::test_missing_registry_continues_evaluation` | (b) |
| 12 | `tests/unit/test_loop_state_engine.py::test_sentinel_must_be_the_last_nonempty_line` | (b) |
| 13 | `tests/unit/test_loop_state_engine.py::test_state_dir_falls_back_to_home_when_runtime_env_is_absent` | (b) |
| 14 | `tests/unit/test_loop_state_engine.py::test_state_dir_falls_back_to_runtime_dir_env` | (b) |
| 15 | `tests/unit/test_loop_state_engine.py::test_trailing_anomaly_line_with_live_process_is_watch_not_done` | (b) |
| 16 | `tests/unit/test_loop_state_engine.py::test_unwatched_detector_positive_expired_and_negative` | (b) |

**(a) 7 stale audit-fixture registry paths** — the tracked fixture
`tests/fixtures/acceptance-hardening/audit-history/` stores its registry at
`.specify/memory/features.md`, while the engine's audit mode reads `<root>/.specify/features.md`; the
fixture predates the registry-path move and fails repo-wide.

**(b) 9 host-dependent loop-state start-token fixtures** — the fixtures write `start=424242` while on
Linux `/proc/<pid>/stat` field 22 returns the real numeric starttime, so the start-identity comparison
reads a numeric mismatch (PID reuse → `DEAD`); on macOS the platform token is a formatted
`ps -o lstart=` string, so the identity stays `unknown` and the tests pass.

The full-suite baseline of this stage (one run, `--full`, 226 failed names) is recorded separately at
`test-evidence/full-suite-baseline-names.txt` with its transcript
`test-evidence/full-suite-baseline-run.txt`; SC-003's criterion is the six-module name-level
comparison above, not that wider set.

## Disclosed residuals

- **Evidence rows landed at repair7.** The `sample_id` / `evidence_path` / `evidence_sha256` /
  `verdict` rows above were omitted at implement time on the ground that SC-005's and SC-006's
  transcripts are produced after this file is finalised; both files now exist and are archived, so
  the rows are bound to their real bytes. The template's evidence-binding rule is still not enforced
  by `closure-acceptance-check.py` (which reads `SC-NNN_status=` only) — the binding is therefore a
  recorded obligation, not a mechanical gate, and review round 1's F2 stands as a framework finding.
- **C-111's guard test is green in T023's full-module run, not at T018.** Its reachability (the two
  recorded SHA rows) lands at T020 / T021; the ordering transient is attributed in
  `notes/red-first-evidence.md`.
- **N-02** (analyze5 MEDIUM) is landed as a conjunct inside `test_declared_fanout_containment`; at
  repair7 its clause authority was written back into `contracts/stability-boundary.contract.md`
  (§ 声明扇出包含性, the `end` 绑定义务 paragraph) and `requirements.md` SC-005, so the guard's
  carriers now state what the guard enforces. The conjunct's pre-flight applicability is still
  inferred from the absence of the identity row (review round 1 P1) — that inference is untouched
  here. See `notes/n02-disposition.md`.
