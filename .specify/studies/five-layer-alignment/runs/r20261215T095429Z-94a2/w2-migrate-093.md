# W2 Migrate-093 Batch Report — D1-F012, D3-F008

- Batch: `w2-migrate-093` (lane: `/speckit.anchor` + `/speckit.goal`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave `W2`)
- Findings: **D1-F012** (P1, anchoring, migration-residual), **D3-F008** (P1, specs, legacy spec-local goal) — one coordinated disposition per the W2 plan (both share the 093 goal artifact; executed once, not twice)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: legacy-residual migration executor (subagent, depth 1, single bounded unit); this seat dispatched nothing.
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`

## Status: completed

## Per-finding resolution

### D1-F012 + D3-F008 — 093 spec-local legacy goal migrated archive-not-delete

Both findings resolved by one execution of the engine's own action (`goal-utils.py migrate-archive`, no hand-edit of `.specify/anchoring/**` or `.specify/archive/**`):

- Before state: `python3 .specify/scripts/python/goal-utils.py probe-residual --json` → exit **0**, `counts: {"goal": 1, "teams": 0}`, residuals.goal = `[".specify/specs/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md"]`.
- Dry-run plan: `python3 .specify/scripts/python/goal-utils.py migrate-archive --dry-run --json` → exit **0**, 17 decisions, `counts: {"migrated": 1, "noop": 16, "conflict": 0, "interrupted": 0}`. The only non-noop decision:
  - `kind: goal`, `slug: 093-concurrency-by-default`, `source_spec: 093-concurrency-by-default`
  - `source_path: .specify/specs/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md`
  - `target_path: .specify/anchoring/093-concurrency-by-default/anchor.md`
  - `archived_path: .specify/archive/goal-team/trees/093-concurrency-by-default/goal/093-concurrency-by-default`
  - `binding: {owner: human, owner_id: human, origin: 093-concurrency-by-default}`
  - `concept_digest: sha256:04e5f3083bd70b6a5ff994c302a4a4adb645c89067679d0548108b838ef0bafe`
  - `action: migrate`, `result: migrated`, receipt planned with `delete_policy: archive-not-delete`.
  - No `conflict`, no `interrupted`; the other 16 decisions are `noop` (already-archived residents).
- Apply: `python3 .specify/scripts/python/goal-utils.py migrate-archive --apply --json` → exit **0**, same plan executed: `counts: {"migrated": 1, "noop": 16, "conflict": 0, "interrupted": 0}`; receipt `at: 2026-12-15T10:06:03Z`, `delete_policy: archive-not-delete`.
- What changed (paths + diff intent):
  - `.specify/specs/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md` — **deleted by the engine** (git status `D`, 26 lines removed); original content preserved byte-identically in the archive tree.
  - `.specify/specs/093-concurrency-by-default/goal/` — now-empty parent directory removed with `rmdir` after apply (in-passing correction, disclosed below); spec 093 no longer has a `goal/` subdirectory.
  - `.specify/anchoring/093-concurrency-by-default/anchor.md` — **engine-written** target (940 bytes): original goal body preserved verbatim plus `binding` block (`owner: human`, `owner_id: human`, `origin: 093-concurrency-by-default`).
  - `.specify/archive/goal-team/trees/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md` — **engine-moved** archive copy; verified byte-identical to the original (`diff` → exit **0**).
  - `.specify/archive/goal-team/receipts/goal-093-concurrency-by-default.yaml` — **engine-written** receipt: kind goal, source_spec/source_slug/target_slug `093-concurrency-by-default`, target_path `.specify/anchoring/093-concurrency-by-default/anchor.md`, archived_path `.specify/archive/goal-team/trees/093-concurrency-by-default/goal/093-concurrency-by-default`, concept_digest `sha256:04e5f308…`, result `migrated`, at `2026-12-15T10:06:03Z`, delete_policy `archive-not-delete`.
- Verification (command → exit → reading):
  - `python3 .specify/scripts/python/goal-utils.py probe-residual --json` → exit **0**, `counts: {"goal": 0, "teams": 0}`, residuals both `[]`.
  - `find .specify/specs/093-concurrency-by-default/goal -mindepth 1 -print | wc -l` → 0; `rmdir` then `ls -la .specify/specs/093-concurrency-by-default/ | grep goal` → exit **1** (no `goal` entry).
  - `.specify/anchoring/093-concurrency-by-default/anchor.md` present (940 bytes); archive tree + receipt present under `.specify/archive/goal-team/`.
  - `python3 .specify/scripts/python/goal-utils.py validate 093-concurrency-by-default --json` → exit **0**, `{"valid": true, "problems": [], "path": ".../.specify/anchoring/093-concurrency-by-default/anchor.md"}`.
  - `python3 .specify/scripts/python/goal-utils.py binding goal 093-concurrency-by-default --json` → exit **0**, `{kind: goal, slug: 093-concurrency-by-default, owner: human, owner_id: human, origin: 093-concurrency-by-default, path: .specify/anchoring/093-concurrency-by-default/anchor.md, archive_layer: goal, lifecycle: active}`.
  - Idempotency (second dry-run): `python3 .specify/scripts/python/goal-utils.py migrate-archive --dry-run --json` → exit **0**, `counts: {"migrated": 0, "noop": 17, "conflict": 0, "interrupted": 0}`, zero non-noop decisions.
  - No old-path needle introduced: `grep -rn "project/goal" .specify/anchoring/093-concurrency-by-default .specify/archive/goal-team/trees/093-concurrency-by-default .specify/archive/goal-team/receipts/goal-093-concurrency-by-default.yaml` → exit **1** (no matches).
- Tests:
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_archive_migration.py tests/contract/test_goal_migration.py -q` → exit **1**; **27 passed, 1 skipped, 1 failed**.
  - The single failure is the out-of-scope pre-existing `tests/contract/test_goal_migration.py::TestLiveSurfacesAreMigrated::test_no_live_face_file_retains_the_old_path` (8 offenders: 4 tracked unmodified `.specify/specs/094-goal-team-parallel/test-evidence/*.out` + 4 untracked `.specify/state/raw-*.jsonl`; none under 093 or written by this batch; same failure already recorded by sibling `w1-goal-engine.md`). All migration-focused tests pass (archive migration contract suite + goal migration tests).
- Mirror sync: no canonical source or mirror file was edited by this batch; no sync was run; mirror sync unaffected.

## Changed paths

- `.specify/specs/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md` (deleted by engine; archive copy preserved)
- `.specify/specs/093-concurrency-by-default/goal/` (empty directory removed via `rmdir` — in-passing correction)
- `.specify/anchoring/093-concurrency-by-default/anchor.md` (engine-written)
- `.specify/archive/goal-team/trees/093-concurrency-by-default/goal/093-concurrency-by-default/goal.md` (engine-moved archive copy)
- `.specify/archive/goal-team/receipts/goal-093-concurrency-by-default.yaml` (engine-written receipt)
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w2-migrate-093.md` (this report)

## In-passing disclosures

- Removed the now-empty `.specify/specs/093-concurrency-by-default/goal/` directory with `rmdir` (exit 0) after `migrate-archive --apply`. The engine renames the leaf definition tree (`.specify/specs/<spec>/goal/<slug>`) into the archive and leaves the empty parent container; the batch acceptance requires the spec-local `goal/` directory gone and the specs layer holds no goal subdirectory (framework-map / goal-definitions; anchor 094 criterion 2). Why correction, not decision: there is exactly one reading consistent with recorded intent — the directory contained zero files (all content preserved byte-identically in the archive tree), `rmdir` is local and reversible, and git does not track empty directories.

## Residual / blockers

- No residual or blocker for D1-F012 or D3-F008; all acceptance measures pass.
- One pre-existing out-of-scope test failure was observed (listed below as an ANOMALY line), not fixed per batch hard rules.

## Anomaly lines

ANOMALY: (in-passing correction, disclosed) `goal-utils.py migrate-archive --apply` moved the leaf definition tree to `.specify/archive/goal-team/trees/093-concurrency-by-default/goal/093-concurrency-by-default/` and left the now-empty parent `.specify/specs/093-concurrency-by-default/goal/` directory; removed with `rmdir` (exit 0) to satisfy the acceptance requirement that the spec-local `goal/` dir is gone; no content lost, local and reversible.
ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_goal_migration.py::TestLiveSurfacesAreMigrated::test_no_live_face_file_retains_the_old_path` fails on 8 offenders (4 tracked unmodified `.specify/specs/094-goal-team-parallel/test-evidence/*.out` + 4 untracked `.specify/state/raw-*.jsonl`) referencing the pre-migration `project/goal` path; none is touched by this batch; same pre-existing failure recorded by sibling `w1-goal-engine.md`; left untouched.

ALIGNMENT-REMEDIATION-DONE
