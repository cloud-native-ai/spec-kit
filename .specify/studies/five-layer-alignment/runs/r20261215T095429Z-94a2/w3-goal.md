# W3 Goal Batch Report — D4-F001…D4-F004

- Batch: `w3-goal` (lane: `/speckit.goal`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave `W3`)
- Findings: **D4-F001 / D4-F002 / D4-F003** (P1, goals lifecycle) + **D4-F004** (P2, goals stale-derived)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: goal owner-flow executor (subagent, depth 1, single bounded unit; this seat dispatched nothing)
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`
- Recorded adjudications read: D3-F004 (features registry is sole lifecycle status authority), D3-F011 (canonical spec archive `.specify/archive/specs/`); neither overlaps this batch.

## Status: completed

## Per-finding resolution

### D4-F001 — `088-speckit-visualization` goal stays `active` while feature 088 is `Completed`

- Evidence verified before transition:
  - `.specify/features.md` row 088 → `Completed` (2026-11-22 audit: parent Completed from 2026-11-07 closure; slice 102 Ready for Review).
  - `.specify/features/088-speckit-visualization.md` → `**Status**: Completed`; Status Tracking: "Completed (current): 2026-11-07 closure accept (final_path 10/10); SC-001/SC-002 resolved, second slice SC-011…SC-014 pass".
  - `.specify/specs/088-speckit-visualization/verification.md` → `SC-001_status=pass`, `SC-002_status=pass`, `SC-011_status=pass`…`SC-014_status=pass`.
  - `.specify/specs/088-speckit-visualization/checkpoints/12-final-closure.md` → closure verdict `accept`; `final_path pass=10 / partial=0 / fail=0 / unknown=0 / total=10`; tasks 73/73 closed; reasons `[]`.
- Action: `python3 .specify/scripts/python/goal-utils.py --json goal-status 088-speckit-visualization --set achieved` → exit **0**, `{"slug": "088-speckit-visualization", "status": "achieved", "changed": true}`.
- Changed: `.specify/goals/088-speckit-visualization/goal.md` — frontmatter `status: active → achieved`, `updated: 2026-11-06 → 2026-12-15`, History appended `- 2026-12-15 — status active -> achieved.` (engine re-rendered the file: `## Boundaries` moved after `## Migrated Targets` and the History entries were normalized by the renderer; all authored content preserved). Migrated Targets T-001/T-002 remain listed (engine does not gate status on Targets).
- Verification: `goal-utils.py --json goal-list` → exit **0**, 088 row `status: achieved`, `updated: 2026-12-15`; `goal-utils.py goal-view 088-speckit-visualization --json` → exit **0**, status `achieved`.

### D4-F002 — `091-auto-git-closeout` goal stays `active` while feature 091 is `Completed`

- Evidence verified before transition:
  - `.specify/features.md` row 091 → `Completed` (2026-11-22 audit: four closeout models and current Closeout=ask behavior verified).
  - `.specify/features/091-auto-git-closeout.md:72` → `Completed`（2026-11-09）: closure-acceptance-check `accept` (final_path pass=6/6).
  - `.specify/specs/091-auto-git-closeout/checkpoints/closure.md` §1 → all four goal completion conditions (four workflow models reproducible; missing block / Closeout=ask waits; rejected push / merge conflict stops at first failure without force-push or retry; artifact commands and unattended runs share one closeout step) at 100% with evidence; §3 → `closure-acceptance-check.py` **accept** (exit 0), final_path pass=6.
- Action: `python3 .specify/scripts/python/goal-utils.py --json goal-status 091-auto-git-closeout --set achieved` → exit **0**, `{"slug": "091-auto-git-closeout", "status": "achieved", "changed": true}`.
- Changed: `.specify/goals/091-auto-git-closeout/goal.md` — `status: achieved`, `updated: 2026-12-15`, History appended `- 2026-12-15 — status active -> achieved.` (renderer normalized the History formatting).
- Verification: `goal-list --json` → exit **0**, 091 `status: achieved`; `goal-view 091-auto-git-closeout --json` → exit **0**, status `achieved`.

### D4-F003 — `draw-diagram-interactive` goal stays `active` while summary shows 3/3 done and team run converged

- Evidence verified before transition:
  - `.specify/goals/draw-diagram-interactive/summary/summary.md:51` → stage `draw-diagram-interactive · generation 1` `已完成`, `3/3`, `100.0%` (all three work items completed).
  - `.specify/teams/draw-diagram-interactive/runs/20261014T1710Z-report.md` → Team `draw-diagram-interactive`, Outcome **Converged** (gen-1 adopted, weighted 0.885 ≥ 0.8; interactive echarts HTML deliverable with hover/click/filter/zoom-pan; real backend execution + SSR snapshot); § Summary states the goal criterion is fulfilled and leaves the achieved decision to `/speckit.goal`.
  - Canonical deliverable present: `skills/external/draw-diagram/references/delivery-contract.md` § D7 (interactive web delivery) and `references/semantic-model.md` (`interactivity_intent`).
- Action: `python3 .specify/scripts/python/goal-utils.py --json goal-status draw-diagram-interactive --set achieved` → exit **0**, `{"slug": "draw-diagram-interactive", "status": "achieved", "changed": true}`.
- Changed: `.specify/goals/draw-diagram-interactive/goal.md` — `status: achieved`, `updated: 2026-12-15`, History appended `- 2026-12-15 — status active -> achieved.` (renderer normalized the History formatting).
- Verification: `goal-list --json` → exit **0**, draw-diagram-interactive `status: achieved`; `goal-view draw-diagram-interactive --json` → exit **0**, status `achieved`.

### D4-F004 — derived summary tree still cites retired `.specify/goal/draw-diagram-interactive/...`

- Before (readings): `grep -rnP '\.specify/goal(?![a-z])' .specify/goals/ --binary-files=text | wc -l` → **12** matching lines across **8** files:
  `summary.md` (2), `data/project-input.yaml` (1), `data/engine-out.json` (3), `data/check-coherence.txt` (1), `data/input-validation.json` (2), `data/measure-wbs.json` (1), `data/verify-chart-data.txt` (1), `data/project.db` (binary match, 1).
- Choice: correct the stale pointer at its source and refresh the derived data through the owner summary flow, keeping the summary tree live (no archive move; `.specify/goals/draw-diagram-interactive/summary/` is excluded from the residue guard anyway, but the acceptance asks for zero references across `.specify/goals/**`).
- Edits:
  - `summary/data/project-input.yaml:33` — milestone `source: .specify/goal/draw-diagram-interactive/goal.md` → `.specify/goals/draw-diagram-interactive/goal.md`.
  - `summary/summary.md:92,129` — two milestone-source pointers `.specify/goal/...` → `.specify/goals/...` (only path bytes changed; report prose otherwise untouched).
- Owner-flow refresh (run from repo root; `OUT=.specify/goals/draw-diagram-interactive/summary`, `S=.specify/skills/internal/summarize-project/scripts`):
  | command | exit | reading |
  |---------|------|---------|
  | `python3 $S/validate-project-input.py --input $OUT/data/project-input.yaml --db $OUT/data/project.db --json > $OUT/data/input-validation.json 2> $OUT/data/input-validation.stderr.txt` | 0 | status=ready; stderr file remains 0 bytes; `input`/`db` fields now carry the `.specify/goals/...` paths |
  | `python3 $S/project-db.py --db $OUT/data/project.db --load $OUT/data/project-input.yaml` | 0 | rebuilt `project.db`: `people=3 phases=1 work_items=3 milestones=1 sources=1 source_covers=3 coverage=1 project=1 inferred_fields=1`; 完整性体检 ok |
  | `python3 $S/project-db.py --db $OUT/data/project.db --check` | 0 | schema project-db/v1, status ok |
  | `python3 $S/project-db.py --db $OUT/data/project.db --sql "SELECT milestone_id, source FROM milestones" --json` | 0 | `MS-0001` source = `.specify/goals/draw-diagram-interactive/goal.md` |
  | `python3 $S/progress-engine.py --db $OUT/data/project.db --baseline 2026-10-14 --out $OUT/data/engine-out.json` | 0 | engine-out paths and milestone source now `.specify/goals/...`; all numeric results unchanged |
  | `python3 $S/check-coherence.py $OUT/summary.md > $OUT/data/check-coherence.txt` | 0 | `FAIL=0 WARN=4` (see anomaly 3; old captured file was WARN=2) |
  | `python3 $S/verify-chart-data.py --svg $OUT/assets/wbs.svg --kind wbs > $OUT/data/verify-chart-data.txt` | 0 | 全部通过; header path now `.specify/goals/...` |
  | `python3 skills/external/draw-diagram/references/types/plantuml/scripts/measure-svg-layout.py $OUT/assets/wbs.svg > $OUT/data/measure-wbs.json` | 0 | JSON identical except `svg` path now `.specify/goals/...` |
- After (readings):
  - same grep over `.specify/goals/` → exit **1** (0 matches; binary `project.db` included in scan).
  - guard module scan over a copy of `.specify/goals/` only → `{'C1': 0, 'C2': 0, 'C3': 0, 'C4': 0, 'C5': 0, 'C6': 0, 'C7': 0}`.
  - guard module scan over the whole live tree → `{'C1': 0, 'C2': 0, 'C3': 0, 'C4': 0, 'C5': 1, 'C6': 0, 'C7': 0}` — the single hit is out of scope (anomaly 1).
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` → exit **1**, `1 failed, 10 passed`; failure `test_live_tree_has_no_old_semantic_residue` lists only `C5 (1): .specify/anchoring/093-concurrency-by-default/anchor.md: # Goal: 093-concurrency-by-default`.
- Diff scope: all modified summary files show only path substitutions, except `check-coherence.txt` whose WARN count changed 2 → 4 on re-run (anomaly 3).

## Changed paths

- `.specify/goals/088-speckit-visualization/goal.md`
- `.specify/goals/091-auto-git-closeout/goal.md`
- `.specify/goals/draw-diagram-interactive/goal.md`
- `.specify/goals/draw-diagram-interactive/summary/summary.md`
- `.specify/goals/draw-diagram-interactive/summary/data/project-input.yaml`
- `.specify/goals/draw-diagram-interactive/summary/data/project.db`
- `.specify/goals/draw-diagram-interactive/summary/data/engine-out.json`
- `.specify/goals/draw-diagram-interactive/summary/data/input-validation.json`
- `.specify/goals/draw-diagram-interactive/summary/data/check-coherence.txt`
- `.specify/goals/draw-diagram-interactive/summary/data/measure-wbs.json`
- `.specify/goals/draw-diagram-interactive/summary/data/verify-chart-data.txt`
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-goal.md` (this report)

No other files edited. No mirror files touched. No commit, no push.

## Verification commands and readings (summary)

| command | exit | reading |
|---------|------|---------|
| `python3 .specify/scripts/python/goal-utils.py --json goal-status <each slug> --set achieved` (×3) | 0 | all three `{"status": "achieved", "changed": true}` |
| `python3 .specify/scripts/python/goal-utils.py --json goal-list` | 0 | 3 goals, all `status: achieved`, `updated: 2026-12-15` |
| `python3 .specify/scripts/python/goal-utils.py goal-view <each slug> --json` | 0 | all three resolve in `.specify/goals/<slug>/goal.md` with status `achieved` |
| `grep -rnP '\.specify/goal(?![a-z])' .specify/goals/ --binary-files=text` | 1 (0 matches) | before 12 lines / 8 files → after 0 |
| guard module scan over `.specify/goals/` copy | 0 | C1…C7 all 0 |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` | 1 | `1 failed, 10 passed`; sole hit is out-of-scope `.specify/anchoring/093-concurrency-by-default/anchor.md` (see anomaly 1) |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_temp_goal_contract.py -q` | 1 | `2 failed, 6 passed`; both failures pin live 088 goal `status == "active"` (see anomaly 2) |

## Residual / blockers

- **Out-of-scope residue guard hit (concurrent batch)** — `.specify/anchoring/093-concurrency-by-default/anchor.md` (untracked, engine-written by `w2-migrate-093`) carries `# Goal: 093-concurrency-by-default`, which fails the W1 residue guard C5 heading rule outside `.specify/goals/`. Not caused by this batch; anchor layer is outside this batch's allowed edit scope. Reopening condition: the 093 anchor owner normalizes the anchor body/heading; then re-run `test_live_semantic_residue.py` (expected 11 passed).
- **Stale contract-test pin (out-of-scope test edit)** — `tests/contract/test_temp_goal_contract.py::test_goal_is_active_with_authored_completion_conditions` and `::test_goal_engine_validates_the_archive_definition` assert the live 088 goal is `active`; after the required D4-F001 transition it is `achieved`. Test edits are outside this batch's allowed edit scope. Reopening condition: test owner updates the pin to the terminal/achieved state (or a lifecycle-tolerant assertion); then re-run the module (expected 8 passed).
- **Derived reading change** — regenerated `check-coherence.txt` reads `FAIL=0 WARN=2 → WARN=4`: the two extra CG-4 WARNs match the report's own `门禁补记` paragraph (which quotes `100.0%`); exit 0, gate passes (FAIL=0). No report prose changed beyond the two path pointers.

## Anomaly lines

ANOMALY: (out-of-scope, concurrent batch) `tests/contract/test_live_semantic_residue.py::test_live_tree_has_no_old_semantic_residue` fails with `C5 (1): .specify/anchoring/093-concurrency-by-default/anchor.md: # Goal: 093-concurrency-by-default`; the untracked anchor was engine-written by concurrent `w2-migrate-093` (mtime 18:06), the guard scan over `.specify/goals/**` alone is zero across C1..C7, and the anchor layer is outside this batch's allowed files — left untouched.
ANOMALY: (in-scope transition, disclosed) the required D4-F001 transition of live goal `088-speckit-visualization` from `active` to `achieved` turns 2 live-state pins in `tests/contract/test_temp_goal_contract.py` red (`test_goal_is_active_with_authored_completion_conditions`, `test_goal_engine_validates_the_archive_definition`, both asserting `status == "active"`); test files are outside the allowed edit scope — left untouched and recorded as residual.
ANOMALY: (derived refresh, disclosed) re-running the owner flow's `check-coherence.py` over the current `summary.md` yields `FAIL=0 WARN=4` versus the previously captured `WARN=2`: the two additional CG-4 WARNs are triggered by the report's own `门禁补记` paragraph quoting `100.0%` (captured file predated that section); exit 0, FAIL=0 unchanged.

ALIGNMENT-REMEDIATION-DONE
