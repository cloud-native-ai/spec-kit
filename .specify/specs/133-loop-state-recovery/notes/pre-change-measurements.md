# Pre-change measurements — 133-loop-state-recovery (T001)

**Date**: 2026-12-18 (implement pkg1, worktree `133-loop-state-recovery`)
**Reader**: implement / review maintainers; baseline record only, not a runtime guarantee.

## Gitignore pre-write check (constitution XXVI, checkpoint 1)

`notes/` is an intended deliverable (dated record), so `not-ignored` is the expected verdict.

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/133-loop-state-recovery/notes/pre-change-measurements.md
{"results":[{"path":".specify/specs/133-loop-state-recovery/notes/pre-change-measurements.md","verdict":"not-ignored"}]}
rc=1
```

Verdict: `not-ignored` — allowed because `notes/` is declared an intended deliverable (dated record) per `.specify/shared/guidelines/gitignore-discipline.md` § 6 (`dated-record`). No scratch path is created; the E2 baseline full-suite raw capture lives under `test-evidence/` (also a dated record).

## Measurement commands and real output (2026-12-18T04:12:22Z)

### `wc -l` over the edited surface and owner documents

```text
$ wc -l skills/external/sdd-loop-driver/scripts/loop-state.py skills/external/sdd-loop-driver/references/state-awareness.md skills/external/sdd-loop-driver/SKILL.md skills/external/sdd-loop-driver/references/stage-prompts.md docs/reference/skills/sdd-loop-driver.md
  3262 skills/external/sdd-loop-driver/scripts/loop-state.py
   171 skills/external/sdd-loop-driver/references/state-awareness.md
   291 skills/external/sdd-loop-driver/SKILL.md
   491 skills/external/sdd-loop-driver/references/stage-prompts.md
   145 docs/reference/skills/sdd-loop-driver.md
  4360 total
```

Matches the task-row premise (3262 / 171 / 291 / 491 / 145).

### `def test_` counts of the three existing loop-state test modules

```text
$ for f in tests/unit/test_loop_state_engine.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py; do printf '%s %s lines %s def_test\n' $f $(wc -l < $f) $(grep -c '^def test_' $f); done
tests/unit/test_loop_state_engine.py 1619 lines 58 def_test
tests/contract/test_loop_state_contract.py 751 lines 21 def_test
tests/contract/test_sdd_loop_driver_skill.py 660 lines 26 def_test
```

Matches the task-row premise (58 / 21 / 26).

### Absence of the four new test modules (implement deliverable surface)

```text
$ for f in tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py; do test -e "$f" && echo "exists $f" || echo "absent $f"; done
absent tests/unit/test_loop_state_spine_recovery.py
absent tests/contract/test_loop_state_check_spine_contract.py
absent tests/contract/test_loop_state_recovery_contract.py
absent tests/integration/test_loop_state_recovery_matrix.py
```

All four are absent at implement entry (expected).

### Mirror baseline

```text
$ python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver
scope --only: skills/external/sdd-loop-driver
ok    skills/external/ == .specify/skills/ (35 files, byte-identical)
rc=0
```

Matches the plan premise (`35 files, byte-identical`, rc 0); the criterion is no NEW drift against this baseline.

### Tool versions

```text
$ python3 --version
Python 3.11.11
$ git --version
git version 2.43.5
```

Matches the task-row premise (3.11.11 / 2.43.5).

### Working tree at implement entry (before any task write)

```text
$ git status --short
?? .specify/specs/133-loop-state-recovery/baseline-failed.txt
?? .specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl
?? .specify/specs/133-loop-state-recovery/test-evidence/e2-baseline-run.txt
```

(Only the E2 baseline capture outputs preceded this record; the tracked tree was clean at HEAD `b0e6ef62c`.)

## Failure-name baseline: path / capture flag / comparison form

Owner pointer (not restated): `.specify/skills/internal/implement-feature/SKILL.md` § Test runs —
baseline captures **names**, not just counts, with `--names-out <spec-dir>/baseline-failed.txt`; the
regression comparison is `LC_ALL=C comm -13 <baseline> <current>`.

E2 baseline slot (single full-suite run at implement start, before the first task):

```text
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/133-loop-state-recovery/baseline-failed.txt
# test runner: mode=parallel workers=auto dist=load passes=2 tier=full excluded_slow=0
# parallel pass: 283 failed, 11261 passed, 4 skipped ... (87.99s)
# serial pass:     2 failed,    16 passed, 11548 deselected ... (19.93s)
# failed-name list written: .specify/specs/133-loop-state-recovery/baseline-failed.txt (285 entries) passes=2
rc=1
```

- failed_names_path: `.specify/specs/133-loop-state-recovery/baseline-failed.txt` (285 entries)
- failed_names_sha256: `d7399d052c75b5a7a1a61f629f3978eb67b166025f0898b2068690cdf10cfbfc`
- totals: passed 11277 (11261 + 16), failed 285 (283 + 2), rc 1
- raw capture: `.specify/specs/133-loop-state-recovery/test-evidence/e2-baseline-run.txt`

## Premise drift reading (implement entry)

- captured_referent_sha: `b0e6ef62c67e61d775d1756afffbdf95fa690029` (HEAD at implement entry)
- task_row_premise_sha: `2aecb274f` (plan commit named in `tasks.md` Basis)
- approved_baseline_commit: `1bfd5b04a` (analyze repair-r1 rebaseline per plan constraint)
- reading: the SHAs differ (plan → tasks → checklist/analyze checkpoints), with no semantic drift; every
  measurement premise above was re-measured against the captured referent and matches.
