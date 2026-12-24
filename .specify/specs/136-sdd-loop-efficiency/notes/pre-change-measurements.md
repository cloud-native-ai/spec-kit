# Pre-Change Measurements — 136-sdd-loop-efficiency (implement PKG-0, T001)

- **Date**: 2026-12-23
- **Line / Run / Attempt**: `136-sdd-loop-efficiency` / `r20261222T154500Z-136a` / `pkg0-a1`
- **Branch**: `136-sdd-loop-efficiency`
- **HEAD**: `03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d`
- **Context**: implement entry pre-change baseline (before any source edit); T001 承载 FR-021

## 1. Gitignore pre-write reading (Constitution XXVI; GATE-6)

```
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/136-sdd-loop-efficiency/notes/pre-change-measurements.md
{"results":[{"path":".specify/specs/136-sdd-loop-efficiency/notes/pre-change-measurements.md","verdict":"not-ignored"}]}
rc=1
```

`not-ignored` is the expected verdict for `notes/`: it is an intended dated-record deliverable
(per T001 row and GATE-6, `notes/` / `test-evidence/` are classified as intended deliverables).
No scratch path was created; any scratch path would have to be `ignored` or use `.specify/.tmp/`.
No new top-level directory is created; `notes/` lives under the existing
`.specify/specs/136-sdd-loop-efficiency/` directory.

## 2. Source line counts (`wc -l`)

```
   494 skills/external/sdd-loop-driver/references/stage-prompts.md
   212 skills/external/sdd-loop-driver/references/state-awareness.md
   411 skills/external/sdd-loop-driver/references/efficiency-model.md
   423 skills/external/sdd-loop-driver/references/dispatch-recipes.md
   369 skills/external/sdd-loop-driver/references/decomposition-model.md
   297 skills/external/sdd-loop-driver/SKILL.md
   490 skills/internal/implement-feature/SKILL.md
   472 skills/internal/create-tasks/SKILL.md
    54 agents/sdd-implement-coordinator.agent.md
    53 agents/sdd-implement-executor.agent.md
   146 docs/reference/skills/sdd-loop-driver.md
  2092 skills/external/sdd-loop-driver/scripts/wp-gate.py
    24 .specify/specs/070-subagent-task-teams/contracts/wp-gate.md
  5537 total
```

All 13 readings equal the task-row expected values (494 / 212 / 411 / 423 / 369 / 297 / 490 / 472 /
54 / 53 / 146 / 2092 / 24; total 5537).

## 3. Existing test files (`^def test_` definitions)

```
tests/unit/test_wp_gate.py 1393 lines 67 def_test
tests/contract/test_sdd_loop_driver_wp_gate.py 348 lines 11 def_test
tests/contract/test_sdd_loop_driver_wp_coordination.py 1724 lines 51 def_test
tests/contract/test_concurrency_high_order.py 286 lines 9 def_test
tests/integration/test_skill_delegation_postprocessing.py 341 lines 4 def_test
tests/contract/test_skill_delegation_owner_contract.py 699 lines 11 def_test
```

Counts match the pending baseline (67 / 11 / 51 / 9 / 4 / 11).

## 4. Four new guard modules (absent at implement start)

```
absent tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py
absent tests/contract/test_sdd_loop_driver_context_budget.py
absent tests/contract/test_sdd_loop_driver_package_merge.py
absent tests/contract/test_sdd_loop_driver_test_invocation_convention.py
```

## 5. Mirror-parity baseline (`scripts/python/sync-mirrors.py --check`)

```
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (145 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (150 files, byte-identical)
rc=0
```

## 6. Toolchain versions

```
$ python3 --version
Python 3.11.11
$ git --version
git version 2.43.5
```

## 7. Working tree at implement entry

```
$ git status --short
?? .specify/specs/136-sdd-loop-efficiency/journal.md
```

Only the untracked observer `journal.md` is present; it is not read or staged.

## 8. Test runner help summary (`scripts/bash/run-tests.sh --help`)

```
usage: run-tests.sh [--names-out <file>] [--full] [pytest arguments...]
options:
  -h, --help   print this help and exit
  --version    print the script name and the framework version, then exit
  --names-out (triggers the write)
  --full
side-effects: runs pytest in the caller's tree with the fast tier by default (slow-marked tests excluded; a caller -m owns its selection); with --names-out also writes the sorted FAILED test-id list to that file; the flags write nothing
exit-codes: 0 pytest passed; pytest's own exit code otherwise; 2 an unrecognized option, a malformed --workers value, or an empty selection after tier exclusion
```

`--workers <N|auto>` and `--serial` are parsed by the script (lines 91–95; `--workers` accepts a
positive integer or `auto`, error text line 103), and `--full` / `--names-out <file>` are in the
declared usage above.

Failure-name baseline contract (pointer: `skills/internal/implement-feature/SKILL.md` § Test runs,
lines 201–209; mirror `.specify/skills/internal/implement-feature/SKILL.md`):
- **baseline path**: `.specify/specs/136-sdd-loop-efficiency/baseline-failed.txt`
- **capture flag**: `--names-out <path>` (writes the sorted, de-duplicated FAILED test-id list)
- **comparison form**: `comm -13 baseline current` (zero new failures proved on names, not counts)
