# Pre-change Measurements — Feature 139 (implement pkg1)

**Date**: 2026-12-24
**Stage**: implement (pkg1, T001–T007)
**Run ID**: r20261224T151500Z-139a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/139-efficiency-retrospective`
**HEAD at measurement time**: `728f8857921d6367107f83b18b68f8e3c23691e3`
**Branch**: `139-efficiency-retrospective`
**Base commit**: `feae9889b6979aa201ec8d11babca171a2beb425`

## T001 — Implement-start baseline slot (E2, the only full run)

- **Command**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/139-efficiency-retrospective/baseline-failed.txt`
- **Started**: 2026-12-24T17:05:52Z
- **Finished**: 2026-12-24T17:08:48Z
- **Exit code**: `1`
- **Passed**: `12007` (parallel pass 11991 + serial pass 16)
- **Failed**: `284` (parallel pass 282 + serial pass 2)
- **Skipped**: `4`
- **Failed-names path**: `.specify/specs/139-efficiency-retrospective/baseline-failed.txt`
- **Failed-names entries**: `284`
- **Failed-names SHA-256**: `8c4a3d82cd55887b17ccd5641f6b3b54e09877c0716ded80b77812978e7fe4d1`
- **Full output evidence**: `.specify/specs/139-efficiency-retrospective/test-evidence/e2-baseline-run.txt`
- **Runner mode line**: `mode=parallel workers=auto dist=load passes=2 tier=full excluded_slow=0` (`18 declared serial test(s)`)
- **Note**: This is the only `--full` invocation in implement; intermediate runs use targeted `--workers 4` / `--serial`.

## T001 — Pre-change measurements (re-derived 2026-12-24)

| Measurement | Command | Reading |
|---|---|---|
| HEAD | `git rev-parse HEAD` | `728f8857921d6367107f83b18b68f8e3c23691e3` |
| Branch | `git rev-parse --abbrev-ref HEAD` | `139-efficiency-retrospective` |
| Base commit | task-row premise | `feae9889b6979aa201ec8d11babca171a2beb425` |
| Initial dirty baseline | `git status --porcelain \| wc -l` at implement entry | `0` (clean worktree) |
| Python version | `/usr/bin/python3 --version`; `python3 --version` | `Python 3.11.11` (both) |
| Active spec candidates (excluding 139) | `.specify/specs/*/` count minus `139-efficiency-retrospective` | `121` |
| Archive spec candidates | `.specify/archive/specs/*/` count | `19` |
| Total candidates | active + archive | `140` |
| In-scope specs | requirements § 纳入清单 (26 rows) present with `requirements.md` | `26 = 24 active + 2 archive`, missing `[]` |
| Candidate/out split | recomputed from 140 candidates minus 26 IN | `out=114` (`active 97 + archive 17`) |
| exec-quant records | `find .specify/exec-quant/records -type f -name '*.json' \| wc -l` | `895` |
| exec-quant files | `find .specify/exec-quant -type f \| wc -l` | `2451` |
| session files | `find .specify/session -type f \| wc -l` | `988` |
| session run-determination | `ls .specify/session/*run-determination* \| wc -l` | `969` |
| feedback files | `find .specify/feedback -type f \| wc -l` | `1046` |
| retention closeout files | `find .specify/retention/closeout -type f \| wc -l` | `333` |
| evidence files | `find .specify/evidence -type f \| wc -l` | `161` |
| test-evidence dirs | `find .specify/specs .specify/archive/specs -type d -name test-evidence \| wc -l` | `78` |
| Mirror check | `python3 .specify/scripts/python/sync-mirrors.py --check` | `rc=0` (templates 22; skills/external 540; skills/internal 163; agents 20; scripts 147; shared 153 byte-identical; 6 projections ok) |
| First scratch ignore check | `python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/.tmp/qs-139-probe .specify/.tmp/qs-139-valid` | `rc=0`, both `ignored` (`.specify/.gitignore` `.tmp/` rule); evidence `test-evidence/implement-gitignore-gate.txt` |

## T001 — Pre-change targeted baseline

- **Command**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_wiring.py --serial --names-out .specify/specs/139-efficiency-retrospective/test-evidence/pre-change-targeted-baseline.txt`
- **Started / finished**: 2026-12-24T17:05:43Z → 2026-12-24T17:05:46Z
- **Exit code**: `1`
- **Passed**: `8`
- **Failed**: `1`
- **Failed name(s)**: `tests/contract/test_path_time_positioning_wiring.py::test_existing_owners_and_existing_carriers_compatible` (pre-existing baseline failure: retro-rewrite scan flags historical test-evidence files mentioning the pinned owner filename; not caused by this feature)
- **Failed-names path**: `.specify/specs/139-efficiency-retrospective/test-evidence/pre-change-targeted-baseline.txt` (1 entry)
- **Full output evidence**: `.specify/specs/139-efficiency-retrospective/test-evidence/pre-change-targeted-baseline-run.txt`
- **Related guard node pre-change state**: `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` PASSED pre-change (so the T006 re-pin is expected to turn red until T057 adds the framework-map row).

## T001 — Premise drift reading

- **Captured referent SHA**: `728f8857921d6367107f83b18b68f8e3c23691e3` (HEAD at implement entry, checkpoint 06)
- **Task-row premise SHA**: `feae9889b6979aa201ec8d11babca171a2beb425` (feature base)
- **Approved baseline commit**: `15e19e4fb7308cbf05255326116257bcd1aff8c8` (analyze repair-r1; final requirements.md)
- **Reading**: captured referent `728f88579` differs from task-row premise `feae9889b`; the span contains only 139 spec artifacts, analyze/checkpoint records and repair commits. `git diff --stat feae9889b..HEAD -- tests/ scripts/ shared/ templates/ agents/ src/` is empty (six source roots byte-identical since base). No semantic drift; premises re-measured in T001.

## Gitignore Discipline (checkpoint ①)

- First-written scratch probe paths `.specify/.tmp/qs-139-*` classified `ignored` via `gitignore-gate.py check-ignore` (rc=0) before any temp fixture creation.
- `notes/` and `test-evidence/` and `baseline-failed.txt` under `.specify/specs/139-efficiency-retrospective/` classified as intended deliverables (`--intended`); full reading in `test-evidence/implement-gitignore-gate.txt`.
