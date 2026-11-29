# Research — Evidence Digest & Design Decisions

## Evidence (read-only corpus)

| # | Source | Finding | Decision |
|---|--------|---------|----------|
| E1 | ai-harness `.ah/specs/099-.../review.md` REC-A1/I1 | merged-tree-only guard red (102 vs 101); flip precedes re-measure | D-1 post-merge gate before flip |
| E2 | ai-harness 099 REC-A2 | `*.pre-<slug>-<slice>` backups enter the tree; guards trip | D-6 runtime root + disposal |
| E3 | ai-harness 089 review §5.3 F2/F3 | review base resolves to feature-first-commit → range inflation; spec resolution not fail-closed | D-4 base carry; D-2 U1 fail-closed |
| E4 | ai-harness 090 review REC-W1/W2 | baseline capture and commit grouping rely on manual补账 | D-5 grouping; D-7 drift |
| E5 | ai-harness 100 review REC-T1/W1 + timeline | 32 rows gained 2 mid-implement re-pin rows; behavior branch untraced | D-3 status gate; D-5 disclosure |
| E6 | This repo, Feature 113 review P0 F1 | implement skipped `Planned → Implemented`; review caught it | D-3 |
| E7 | This repo, Feature 113 run observations | runner lines lack `run=`; watcher `unattributed`; window moved to background | D-8 envelope; D-9 host fallback |
| E8 | This repo, Feature 113 full-suite runs | failed-name set unstable (229/236/220); one ambient-registry red | D-1 compares by name and records reading; suite fix out of scope |

## Design decisions

- **D-1** Post-merge gate: reuse `--names-out`; run on the integration tree after merge, before any status flip/completion record; blocked → named stop.
- **D-2** U1: unique spec dir or named stop; no heuristic selection.
- **D-3** Implement U4: read both status carriers; equality required.
- **D-4** Review: carry recorded base/head; missing → code-review's existing fail-closed resolution.
- **D-5** Commit grouping: cite artifact-commit-step; disclose mixed commits in wrap-up.
- **D-6** Runtime root: keep `.specify/.tmp/sdd-loop/`; move merge backups under it; template/install gitignore parity in the same change.
- **D-7** Baseline drift: one evidence-header line when SHA differs.
- **D-8** Envelope: optional `run=`; old format accepted; watcher untouched.
- **D-9** Host fallback: once + monitor; record readings; no verdict change.

## Measured premises verified (2026-11-29)

- watcher `classify_pair` requires both `line=` and `run=`; runner omits `run=` (E7 confirmed in source).
- `run-tests.sh --names-out` and the two-slot budget exist (efficiency-model §2).
- `git-delta-review.sh base --spec` fails closed with exit 2 when no record resolves.
- `.specify/.gitignore` covers `.tmp/`; no driver-owned backup rule exists yet.
