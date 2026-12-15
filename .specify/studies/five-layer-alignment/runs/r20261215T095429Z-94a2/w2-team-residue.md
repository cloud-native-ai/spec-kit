# W2 Team-Residue Batch Report — D3-F007 + D5-F019

- Batch: `w2-team-residue` (lane `/speckit.team`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`)
- Findings: **D3-F007** (P1, specs, legacy spec-local team) + **D5-F019** (P2, teams, view-engine/runs residue)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- W1 context applied: canonical spec archive root is `.specify/archive/specs/`; archive paths touched here stay under the granted archive destination `.specify/archive/goal-team/`.

## Status: completed

## Per-finding resolution

### D3-F007 — spec 088 legacy spec-local team archived


- Moved `.specify/specs/088-speckit-visualization/team/team.md` → `.specify/archive/goal-team/trees/088-speckit-visualization/teams/088-speckit-visualization/team.md` with `git mv` (exit 0). The now-empty `.specify/specs/088-speckit-visualization/team/` directory was removed (`rmdir`).
- File contents byte-identical: source blob `70e696fafa08f1bae2158b95fb1efbec5d014a20` == `git hash-object` of archived file; `git status --porcelain` shows `R  .specify/specs/088-speckit-visualization/team/team.md -> .specify/archive/goal-team/trees/088-speckit-visualization/teams/088-speckit-visualization/team.md`.
- Wrote archive receipt `.specify/archive/goal-team/receipts/teams-088-speckit-visualization.yaml` (new file) with the existing `kind: teams` schema:
  - `source_spec: 088-speckit-visualization`, `source_slug: 088-speckit-visualization`, `target_slug: 088-speckit-visualization`
  - `target_path: .specify/teams/088-speckit-visualization/team.md` (schema-declared unified-archive landing path; this legacy one-level team was archive-only, so no unified landing file was created)
  - `archived_path: .specify/archive/goal-team/trees/088-speckit-visualization/teams/088-speckit-visualization`
  - `concept_digest: sha256:ea89e062b0c6499327f81a6c4b05609db192d8095a69964ee33020ce2b114086` — computed by the engine's own helper `goal-utils.py::concept_digest("teams", path)` (loaded via `importlib`), and re-computed on the archived file with the same result (`digest_match: True`); payload observed: description / goal / goal_slug / lifecycle_state
  - `result: migrated`, `at: 2026-12-15T10:07:06Z`, `delete_policy: archive-not-delete`
- Verification:
  - `test ! -e .specify/specs/088-speckit-visualization/team` → exit 0 (absent).
  - `test -f .specify/archive/goal-team/trees/088-speckit-visualization/teams/088-speckit-visualization/team.md` → exit 0; receipt `test -f` → exit 0.
  - `python3 .specify/scripts/python/goal-utils.py probe-residual --json` → exit 0, `counts: {"goal": 0, "teams": 0}`, `residuals: {"goal": [], "teams": []}` (unchanged from pre-move reading — the one-level legacy path is outside the probe's declared `*/team/*/team.md` glob, and no other residual exists).
  - Live-surface reference grep (`git grep -n '088-speckit-visualization/team' -- scripts shared skills templates agents docs .specify/scripts .specify/shared .specify/skills .specify/templates .specify/agents`) → exit 1 (no matches); remaining mentions are dated records inside spec 088 / 090 / 094 / 101 / 121 evidence and `.specify/studies/**`, left untouched.

### D5-F019 — two unstamped residue files renamed to recognized leading-stamp names


- Renamed both files with `git mv` (exit 0), preserving file bytes:
  - `2026-10-06-S1-judgment-contract.md` → `20261006T184643Z-S1-judgment-contract.md`
    - Stamp basis: git commit time of the file's only commit `0206e0213` (`2026-10-07T02:46:43+08:00` = `2026-10-06T18:46:43Z`), consistent with the file's own dated content (`**Date**: 2026-10-06` at lines 3/26/162).
  - `2026-10-07-progress-snapshot.md` → `20261008T073353Z-progress-snapshot.md`
    - Stamp basis: the file's own dated content line 3 — `> Refreshed 2026-10-08T07:33:53Z at run-4 close.` (grep count 1 confirmed).
  - Both names use the canonical compact UTC form `YYYYMMDDThhmmssZ-<descriptive-tail>`; neither carries a `-report`/`-stage` suffix, so the view engine classifies both as recognized **auxiliary** files (not residue, not reports).
- Live reference fix strictly needed: `.specify/register.md:15` authority path updated from `runs/2026-10-06-S1-judgment-contract.md` → `runs/20261006T184643Z-S1-judgment-contract.md` (single-line edit; `git diff` confirms 1 changed line).
- References intentionally left as dated records (not live pointers): `.specify/anchoring/session-driven-self-improvement/summary/summary.md:200` (terminal summary derivative, “本节为终版”), runs reports/verification records (`20261007T170045Z-report.md:101,123`, `20261008T070532Z-verification.md:5`), spec 108 measurement/research/test-evidence, spec 101/121 snapshot manifests, test fixture literals in `tests/**` (fixture strings deliberately model unstamped residue; they do not read the live runs directory), and `.specify/studies/**` (untouched).
- Verification (before → after):
  - `python3 .specify/scripts/python/team-view.py session-driven-self-improvement --json`
    - Before: exit 5, `degraded: true`, `errors: [{"code": "report-recognition-uncertain", "message": "runs/ 存在 2 份未识别（unrecognized）残留：最新运行判定不可确定", ...}]`, `latest_report_timestamp: None`.
    - After: exit 0, `degraded: false`, `errors: []`, `as_of.latest_report_timestamp: "20261008T090000Z"`, `reports.state: 已列出`, `residue.count: 0`, `auxiliary_count: 4`; auxiliary examples include `20261006T184643Z-S1-judgment-contract.md` and `20261008T073353Z-progress-snapshot.md`.
  - `git grep` for old filenames across live surfaces (`register.md`, `glossary.md`, `docs/ shared/ skills/ scripts/ templates/ agents/`, `.specify/**` mirrors, `features.md`, `.specify/features/`) → exit 1 (no matches).
  - `git status --porcelain` shows both as renames (`R`) plus the one-line `.specify/register.md` modification.
- Targeted tests (canonical runner):
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_team_view_report_recognition.py -q` → exit 0, `6 passed`.
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_archive_migration.py -q` → exit 0, `11 passed`.

## Commands and exits (summary)

| Command | Exit | Reading |
|---|---|---|
| `git mv .specify/specs/088-speckit-visualization/team/team.md .specify/archive/goal-team/trees/088-speckit-visualization/teams/088-speckit-visualization/team.md` | 0 | staged rename; blob `70e696fa…` unchanged |
| `git mv …/2026-10-06-S1-judgment-contract.md …/20261006T184643Z-S1-judgment-contract.md` | 0 | staged rename |
| `git mv …/2026-10-07-progress-snapshot.md …/20261008T073353Z-progress-snapshot.md` | 0 | staged rename |
| `test ! -e .specify/specs/088-speckit-visualization/team` | 0 | spec-local team dir absent |
| `python3 .specify/scripts/python/goal-utils.py probe-residual --json` | 0 | counts goal 0 / teams 0 |
| `python3 .specify/scripts/python/team-view.py session-driven-self-improvement --json` | 0 | degraded false, errors [], residue count 0 |
| live-surface grep for old run filenames | 1 | no matches (expected) |
| `run-tests.sh tests/unit/test_team_view_report_recognition.py -q` | 0 | 6 passed |
| `run-tests.sh tests/contract/test_archive_migration.py -q` | 0 | 11 passed |

## Residual / blockers

- **Residual R-1 (out of scope, disclosed)** — `tests/integration/test_101_protected_paths.py` pins the pre-change paths in dated `.specify/specs/101-anchor-goal-realignment/test-evidence/protected-paths-entry.txt` (rows 2891, 4545, 4546). It was already failing pre-change (2 changed paths, per W1 `w1-archive-merge`), and after this batch will additionally report the 3 moved/renamed paths as absent. The baseline snapshot is dated test-evidence and the guard is outside this batch's allowed edit files, so both were left untouched. Owner / reopening condition: feature 101 protected-path baseline owner re-pins or exempts these 3 paths; reopen when that baseline is refreshed.
- No blocker on acceptance: probe-residual remains goal 0 / teams 0; team-view reports `degraded=false` and no `report-recognition-uncertain`.

## Anomaly line

ANOMALY: (out-of-scope, pre-existing) `tests/integration/test_101_protected_paths.py::test_every_baseline_protected_path_is_unchanged_and_present` pins the pre-change paths of the three moved/renamed files in its dated T002 `protected-paths-entry.txt` (rows 2891, 4545, 4546); that snapshot is dated test-evidence outside this batch's allowed edit scope, left untouched, and recorded as Residual R-1 with owner/reopening condition.

ALIGNMENT-REMEDIATION-DONE
