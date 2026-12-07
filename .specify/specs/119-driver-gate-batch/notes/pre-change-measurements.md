# Pre-change measurements (T002) — 2026-12-07

All commands run from the worktree root, before any edit to the framework sources
(`skills/`, `shared/`, `scripts/`, `tests/` engines), on branch `119-driver-gate-batch`.

## (i) Mirror baseline — `sync-mirrors.py --check`

Command: `python3 scripts/python/sync-mirrors.py --check`

Result (2026-12-07T09:30:12Z): exit 0. Summary lines:

```text
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (440 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (137 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)
```

Generation-time reading (plan, 2026-11-30) was 440 / 134 for the two pairs this
feature edits; today's reading matches — no NEW drift precedes the edits.

## (ii) Existing pre-analyze suite and its default-fixture advisory reading

Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_check.py -q`

Result (2026-12-07T09:30:40Z): `18 passed in 6.55s`, exit 0.

The default fixture in `tests/unit/test_pre_analyze_check.py` writes a legacy
`- **AB-01**: local clause` contract and drives `--stage tasks`; its
`test_non_concrete_blocked_by_is_advisory` row asserts `summary.advisories == 1`
today — the pre-change advisory count on that fixture (the additive `clause-form`
advisory is expected to raise it to 2; T010 owns that adaptation).

## (iii) Current `audit-test-budget.py` stdout on a legacy-only spine

Command: `python3 skills/external/sdd-loop-driver/scripts/audit-test-budget.py --spine .specify/.tmp/119-t002/legacy-spine.md --spec-dir .specify/.tmp/119-t002/spec`

Result (2026-12-07T09:30:20Z): exit 0; stdout:

```text
slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 environment_failures=0
stages=6 complete=6
status=ok
```

Pre-change shape: two summary lines (`slots=…` / `stages=…`) and `status=ok`; no
authorization summary line exists yet (the additive `<count> latest=…` line is
introduced by T023).

## (iv) Commit and tree snapshot of the edit surface

Commands: `git rev-parse HEAD` and `git status --short -- tests/ skills/ shared/ scripts/ templates/ agents/ src/`

Result (2026-12-07T09:28:50Z):

```text
HEAD = cc909e99c24a176bb4a3fcb8b890bcad5983839d
(no tracked modifications under the six source roots; untracked: the four seeded fixture README roots)
```

Premise drift reading: `git diff --stat 1d6a6a8e9..HEAD -- tests/` → empty and
`git diff --stat 1d6a6a8e9..HEAD -- skills/ shared/ scripts/ templates/ agents/ src/` → empty:
the containment referent `1d6a6a8e9` is still valid at HEAD (spec-only commits since).