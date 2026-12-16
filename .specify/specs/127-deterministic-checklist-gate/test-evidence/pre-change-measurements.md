# Pre-Change Measurements — 127-deterministic-checklist-gate (implement PKG-1, T001)

**Date**: 2026-12-16
**Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
**Branch**: `127-deterministic-checklist-gate`
**HEAD (captured referent)**: `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe`
**Premise drift reading (captured referent SHA vs task-row premise SHA)**:
- captured_referent_sha = `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` (`git rev-parse HEAD` at implement entry)
- task_row_premise_sha = `9be935a540c8fea1487d1c17c5b325921297c322` (plan commit named in `tasks.md` Basis line 8)
- feature_base_sha = `3152eaa216f281b881e5df14ca68180fac3e142c` (unchanged; ancestor of HEAD = yes)
- approved_baseline_commit = `6a652f9fa7c2b494b4dc4c77ab9218618a6a5770` (ancestor of HEAD = yes)
- drift = task-row premise (plan commit `9be935a54`) is an ancestor of the captured referent HEAD `a5627d6b7`; HEAD additionally carries the post-plan analyze/checkpoint commits (`6a652f9fa` and later checkpoints). No premise falsified: plan_commit and feature base both resolve and are ancestors of HEAD.

**Purpose**: record all pre-edit (before any implement edit) measurements required by T001, including the
single E2 baseline full-suite slot, the Pre-Write Ignore Check verdicts, and the source/manifest/tool
baselines the later tasks re-measure against. This file is written before any implementation or content edit.

## Pre-Write Ignore Check (before first write; `.specify/shared/guidelines/gitignore-discipline.md` § 2–3)

Command (repo root):

```text
$ python3 scripts/python/gitignore-gate.py check-ignore .specify/.tmp/sdd-loop .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt .specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt .specify/specs/127-deterministic-checklist-gate/verification.md .specify/specs/127-deterministic-checklist-gate/test-evidence/pre-change-measurements.md .specify/specs/127-deterministic-checklist-gate/test-evidence/coverage-accounting.txt .specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt .specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-evidence.md .specify/specs/127-deterministic-checklist-gate/test-evidence/implement.jsonl tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py
```

Verdicts recorded (verbatim payload):

```json
{"results":[{"path":".specify/.tmp/sdd-loop","verdict":"ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/baseline-failed.txt","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/verification.md","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/test-evidence/pre-change-measurements.md","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/test-evidence/coverage-accounting.txt","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-evidence.md","verdict":"not-ignored"},{"path":".specify/specs/127-deterministic-checklist-gate/test-evidence/implement.jsonl","verdict":"not-ignored"},{"path":"tests/unit/test_validate_checklist.py","verdict":"not-ignored"},{"path":"tests/contract/test_checklist_validator.py","verdict":"not-ignored"},{"path":"tests/contract/test_checklist_gate.py","verdict":"not-ignored"},{"path":"tests/contract/test_compile_propagation_order.py","verdict":"not-ignored"},{"path":"tests/contract/test_review_p1_recheck_waiver.py","verdict":"not-ignored"},{"path":"tests/contract/test_expression_compatibility.py","verdict":"not-ignored"},{"path":"tests/integration/test_store_layout_migration_us1_us2.py","verdict":"not-ignored"},{"path":"tests/integration/test_store_layout_migration_us3_us6.py","verdict":"not-ignored"}]}
```

- Scratch path `.specify/.tmp/sdd-loop` reads `ignored` (sanctioned temp root; no creation needed).
- Every intended deliverable path reads `not-ignored` and is declared intended (no ignored-intended path).
- gate exit code = 1 (expected: `check-ignore` exits 1 when any queried path is not ignored; no scratch violation).

## E2 baseline slot — implement-entry full suite (single run, one-time baseline)

Command (verbatim, run before the first task):

```text
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt
```

Result: **rc = 1**; mode=parallel workers=auto dist=load passes=2 tier=full excluded_slow=0

```text
# primary pass  : ==== 283 failed, 11076 passed, 4 skipped, 1923 warnings in 89.51s (0:01:29) ====
# serial pass   : ========= 2 failed, 16 passed, 11363 deselected, 10 warnings in 21.09s =========
# failed-name list written: .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt (285 entries) passes=2
```

- passed = 11092 (11076 primary + 16 serial); failed (unique failed names) = 285 (283 primary + 2 serial)
- failed_names_path = `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`
- failed_names_sha256 = `d7399d052c75b5a7a1a61f629f3978eb67b166025f0898b2068690cdf10cfbfc`
- baseline_compare = na (this is the baseline itself)
- Evidence row: `test-evidence/implement.jsonl` (seq=1, slot=baseline, merge_source=na, merged_at=na)

## Compile / copy / mirror / reader baselines (re-derived 2026-12-16)

```text
$ python3 scripts/python/probe-utils.py --action compile-embeds --check
compile-embeds --check: 87 units, zero drift
rc=0
$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
$ python3 scripts/python/sync-mirrors.py --check
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0   # six mirror pairs byte-identical; projection lines ok
$ python3 .specify/scripts/python/doc-consistency-check.py --faces reader --path templates/checklist-template.md
doc-consistency-check: verify
checked_at: 2026-12-16T10:51:07Z
faces: reader=fail
files_scanned: 1
templates/checklist-template.md:1: reader-declaration-missing: missing or empty reader declaration: readers, reading_scenario
    fix: 补齐标注（前 40 非空行内 **Readers** / **Reading scenario** 两行且值非空）
findings: 1
rc=1
```

## Source anchors (re-derived 2026-12-16)

```text
$ wc -l templates/checklist-template.md shared/guidelines/checklist-methodology.md skills/internal/create-checklist/SKILL.md
   44 templates/checklist-template.md
  178 shared/guidelines/checklist-methodology.md
  162 skills/internal/create-checklist/SKILL.md
  384 total
$ grep -n 'Soft cap' shared/guidelines/checklist-methodology.md
95:- Soft cap: If raw candidate items > 40, prioritize by risk/impact
$ grep -c 'Readers\|Reading scenario' templates/checklist-template.md
0
rc=1
```

## Manifest baseline (re-derived 2026-12-16)

```text
$ sed -n '103,116p' scripts/python/run-determination.py
ARG_MANIFEST = {
    "determine": {
        "required": ["--unit-id", "--run-id", "--complexity"],
        "source": [
            "--session-file", "--session-rows", "--tool", "--proxy-paths",
            "--token-note", "--elapsed-ms", "--elapsed-note",
            "--names-current", "--names-baseline", "--declared-check",
            "--green-check", "--red-first-refs", "--collected",
            "--prev-user-turn-class", "--unresolved-red", "--red-source",
        ],
    },
    "settle": {
        "required": ["--unit-id", "--user-turn-class"],
        "source": ["--run-id"],
$ grep -n '"--feature"' scripts/python/run-determination.py
1664:    identity.add_argument("--feature", default=None,
```

`ARG_MANIFEST["determine"]["source"]` (L103–116) carries no `--feature`; the parser accepts `--feature` at L1664.

## Engine family sizes (re-derived 2026-12-16)

```text
$ wc -l scripts/python/validate-requirements.py scripts/python/validate-tasks.py scripts/python/script_interface_cli.py
  555 scripts/python/validate-requirements.py
  704 scripts/python/validate-tasks.py
  642 scripts/python/script_interface_cli.py
 1901 total
```

## Test-run baseline ownership pointer

Failure-name baseline path, capture flag (`--names-out`) and comparison form (`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>`) are owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated here). Intermediate verification in this package uses the targeted set `targeted-set-v1` and leaves an E3 stage-status row under `test-evidence/`.
