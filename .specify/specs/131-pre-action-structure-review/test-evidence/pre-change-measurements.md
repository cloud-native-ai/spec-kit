# Pre-change measurements (implement T001, edit-before baseline) — 131-pre-action-structure-review

**Date**: 2026-12-18 (all commands re-run on this tree at implement entry, before T001–T011 wrote any file)
**Implement-entry referent**: `c2e22442c1e101251231015d59c2580d1536c52e` (captured via `git rev-parse HEAD`)
**Task-row premise SHA (tasks.md § Premise Verification)**: `9240aa129d3427ad859dd3ce028b6da91cff7584`
**前提漂移 reading**: captured referent `c2e22442c` ≠ task-row premise SHA `9240aa129` — drift provenance: stage records committed after tasks.md generation (d35ab18fd repair-r1, e2442ccd6 analyze records, c2e22442c checkpoint 06); classification = attributable to this feature's own SDD stage records; the captured referent is the implement-entry HEAD and the SC-010 baseline referent.
**Baseline pointers (owned elsewhere, not restated)**: implement-entry frozen failure-name baseline path, baseline-slot full-suite scope and name-level comparison form — owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2; `--names-out` capture run form — owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs.

## 1. git rev-parse HEAD

```text
$ git rev-parse HEAD
c2e22442c1e101251231015d59c2580d1536c52e
```

## 2. sync-mirrors --check (rc 0; shared 140 / scripts 141 byte-identical)

```text
$ python3 .specify/scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (141 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0
```

## 3. Integration owner line counts

```text
$ wc -l shared/definitions/subagent-definitions.md shared/declarations/facts/serial-reason.yaml shared/declarations/facts/concurrency-class.yaml shared/declarations/facts/effective-concurrency.yaml shared/declarations/facts/concurrency-slot-and-reserve.yaml shared/declarations/facts/concurrency-contract.yaml shared/guidelines/task-complexity-rubric.md shared/guidelines/confirmation-gates.md shared/definitions/flow-class-definitions.md
   224 shared/definitions/subagent-definitions.md
    62 shared/declarations/facts/serial-reason.yaml
    58 shared/declarations/facts/concurrency-class.yaml
    35 shared/declarations/facts/effective-concurrency.yaml
    33 shared/declarations/facts/concurrency-slot-and-reserve.yaml
    71 shared/declarations/facts/concurrency-contract.yaml
    19 shared/guidelines/task-complexity-rubric.md
   149 shared/guidelines/confirmation-gates.md
   294 shared/definitions/flow-class-definitions.md
   945 total
```

## 4. Helper line counts and ACTIONS

```text
$ wc -l scripts/python/declaration_reader.py scripts/python/script_interface_cli.py scripts/python/concurrency-check.py scripts/python/sync-mirrors.py
   496 scripts/python/declaration_reader.py
   642 scripts/python/script_interface_cli.py
  1575 scripts/python/concurrency-check.py
   861 scripts/python/sync-mirrors.py
  3574 total
$ grep -n ^ACTIONS scripts/python/concurrency-check.py
69:ACTIONS = ("classify", "serial-reason", "reading", "coverage", "capability")
$ grep -c "^    - code:" shared/declarations/facts/serial-reason.yaml
6
```

## 5. Zero hits: mieb / pre-action-structure / structure-review over shared scripts skills templates tests src

```text
$ git grep -i -l mieb -- shared scripts skills templates tests src | wc -l
0
$ git grep -l -e pre-action-structure -e structure-review -- shared scripts skills templates tests src | wc -l
0
```

## 6. Ambient instructions readings

```text
$ wc -c .specify/instructions.md templates/instructions-template.md
42942 .specify/instructions.md
39104 templates/instructions-template.md
82046 total
$ grep -n INSTRUCTIONS_BUDGET_BYTES= scripts/bash/generate-instructions.sh
131:INSTRUCTIONS_BUDGET_BYTES=43008
$ echo "live=$(grep -c '^## ' .specify/instructions.md) template=$(grep -c '^## ' templates/instructions-template.md)"
live=44 template=43
```

## 7. Pinned test lines and contract.yaml tail

```text
$ grep -nE 'POST_094_FACT_KEYS|POST_105_FACT_KEYS|POST_110_FACT_KEYS|PRE_EXISTING_CONTRACT_KEYS' tests/contract/test_declaration_facts.py | cut -d: -f1 | sort -n | uniq
44
54
62
67
285
461
463
464
466
$ wc -l shared/declarations/contract.yaml
110 shared/declarations/contract.yaml
$ tail -1 shared/declarations/contract.yaml
context-classes: shared/declarations/facts/context-classes.yaml
```

## 8. Expected Artifact Set 77-row count (13 / 61 / 1 / 2)

```text
$ python3 -  # count plan.md § Expected Artifact Set data rows
eas_rows=77 categories={'standard-spec-stage': 13, 'feature-delivery': 61, 'pinned-test': 1, 'lifecycle-target': 2}
```

## 9. Frozen coverage baseline present

```text
$ ls -la .specify/specs/131-pre-action-structure-review/coverage-baseline.txt
-rw------- 1 agent agent 52428 Dec 18 11:22 .specify/specs/131-pre-action-structure-review/coverage-baseline.txt
$ wc -l .specify/specs/131-pre-action-structure-review/coverage-baseline.txt
787 .specify/specs/131-pre-action-structure-review/coverage-baseline.txt
```
