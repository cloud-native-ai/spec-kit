# W2 Sanitize-Records Batch Report — D3-F013, D4-F014

- Batch: `w2-sanitize-records` (lane `/speckit.sanitize`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave W2)
- Findings: **D3-F013** (P1, specs, superseded candidate), **D4-F014** (P2, goals, archive-naming)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15

## Status: completed

## Per-finding resolution

### D3-F013 — `085-sdd-temporary-goal-team` archive deferred (dated deferral record)

**Gate determination (both gates unmet):**
- Ledger gate (`.specify/archive/specs/CONSOLIDATION-LEDGER.md:21`): archive gated on 094 closing. Feature 094 is **not closed**: `.specify/features.md:103` row 094 reads `Ready for Review` (Last Updated 2026-11-22); `.specify/features/094-goal-team-parallel.md:6` reads `**Status**: Ready for Review`; `.specify/specs/094-goal-team-parallel/verification.md` records `registry_transition=Planned → Ready for Review`; no `seal.md` or closure record exists in `.specify/specs/094-goal-team-parallel/`.
- Archive admission gate (owner `seal-utils.py`, C-030): `python3 .specify/scripts/python/seal-utils.py --action archive-gate --spec-dir .specify/specs/085-sdd-temporary-goal-team --json` → **exit 1**, `verdict: refused`, `gate.reason: not-sealed`, status `Ready for Review` ("only a `Sealed` spec is admitted to archive"). Re-run post-write: same exit 1 / refused / not-sealed.

Because the gate does not hold, the archive was NOT executed — no move, no delete, no invented closure, no registry/ledger rewrite.

**Change (new file only):**
- `.specify/archive/specs/DEFERRAL-085-2026-12-15.md` — dated deferral record stating: decision (archive deferred; 085 remains live), the two unmet gates with readings, reaffirmed 101 supersession context, owner (`/speckit.sanitize`; gate owners `/speckit.seal` for 094/085 and `/speckit.feature` for the archive-pointer transition), and the reopening condition (094 reaches terminal `Sealed` AND `archive-gate` exits 0, which requires 085 itself `Sealed`; then run the sanitize archive-spec lane archive-not-delete with receipt + registry pointer).

**Verification:**
- `python3 .specify/scripts/python/seal-utils.py --action archive-gate --spec-dir .specify/specs/085-sdd-temporary-goal-team --json` → exit 1, refused `not-sealed` (expected gate refusal; read twice, identical).
- `test -d .specify/specs/085-sdd-temporary-goal-team` → present; `test ! -e .specify/archive/specs/085-sdd-temporary-goal-team` → absent (nothing archived).
- `git status --short -- .specify/specs/085-sdd-temporary-goal-team .specify/archive/specs/CONSOLIDATION-LEDGER.md .specify/features.md` → empty (untouched); only `?? .specify/archive/specs/DEFERRAL-085-2026-12-15.md` under the touched path.

### D4-F014 — goal receipt naming asymmetry waived (dated waiver record)

**Fact confirmed:** `.specify/archive/goal-team/receipts/goal-script-interface-contract.yaml` omits the `089-` prefix in filename, `source_slug` and `target_slug`, while `source_spec: 089-script-interface-contract` and `archived_path: .specify/archive/goal-team/trees/089-script-interface-contract/goal/script-interface-contract` resolve to the 089 tree.

**Integrity re-verified:**
- Goal `concept_digest` recomputed with `goal-utils.py concept_digest("goal", .specify/archive/goal-team/trees/089-script-interface-contract/goal/script-interface-contract/goal.md)` = `sha256:e335b6a9d58cccd85d8cc72550e6e9a92a8d9d01658e50e94c262b6fe7a245a1` — matches the receipt.
- Pair receipt `.specify/archive/goal-team/receipts/teams-089-script-interface-contract.yaml` exists; its digest `sha256:bcb09fb1fdf8e50f65c3a804af81d2520334317d400fe7d61e17183e3db3a9fd` matches the recomputed team digest; both archived files exist under `trees/089-script-interface-contract/`.
- Receipt **byte-unchanged**: sha256 before = after = `7e6cde554d08c135e6eba6b911fe2c414bee7322b51ec3d27e1f2f08c6826d49` (raw file bytes; mtime untouched 2026-11-20).

**Change (new file only):**
- `.specify/archive/goal-team/NAMING-WAIVER-2026-12-15.md` — dated waiver stating the asymmetry fact, integrity verification, waiver rationale (dated-record red line; naming-only asymmetry; digest + pair resolve unambiguously), owner (`/speckit.sanitize`), and reopening condition (strict prefix parity required by a future format revision, digest/pair resolution failure, or a new migration wave rewriting the receipt layout; repair is forward, never rewrite this receipt). The dated receipt was not rewritten, renamed or re-emitted.

## Commands and exits

| command | exit | reading |
|---------|------|---------|
| `python3 .specify/scripts/python/seal-utils.py --action archive-gate --spec-dir .specify/specs/085-sdd-temporary-goal-team --json` (pre-write) | 1 | `verdict: refused`, `gate.reason: not-sealed`, status `Ready for Review` |
| same archive-gate (post-write) | 1 | identical refused / not-sealed |
| `python3 scripts/python/gitignore-gate.py check-ignore .specify/archive/specs/DEFERRAL-085-2026-12-15.md .specify/archive/goal-team/NAMING-WAIVER-2026-12-15.md` | 1 | both `verdict: not-ignored` (intended deliverables, not ignored) |
| `sha256sum .specify/archive/goal-team/receipts/goal-script-interface-contract.yaml` (before) | 0 | `7e6cde554d08c135e6eba6b911fe2c414bee7322b51ec3d27e1f2f08c6826d49` |
| same sha256sum (after) | 0 | `7e6cde554d08c135e6eba6b911fe2c414bee7322b51ec3d27e1f2f08c6826d49` (unchanged) |
| `concept_digest` recompute (archived 089 goal + team) | 0 | `sha256:e335b6a9…` / `sha256:bcb09fb1…` match both receipts |
| `test -d .specify/specs/085-sdd-temporary-goal-team && test ! -e .specify/archive/specs/085-sdd-temporary-goal-team` | 0 | 085 live, not archived |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_archive_migration.py tests/integration/test_archive_migration_real_data.py -q` | 0 | 12 passed |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_spec_feature_binding_integrity.py -q` | 0 | 3 passed |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_seal_boundaries.py -q -k "one_live_spec_tree or singular_archive_spec or registries_and_ledgers"` | 1 | 2 passed (archive-tree guards); `test_registries_and_ledgers_are_single_files` failed on the known pre-existing baseline (extra `.venv/...` + `seed/features.md` copies) |

## Evidence

- Changed paths (both new, untracked):
  - `.specify/archive/specs/DEFERRAL-085-2026-12-15.md`
  - `.specify/archive/goal-team/NAMING-WAIVER-2026-12-15.md`
- Untouched verified: `.specify/archive/goal-team/receipts/goal-script-interface-contract.yaml`, `.specify/archive/specs/CONSOLIDATION-LEDGER.md`, `.specify/features.md`, `.specify/specs/085-sdd-temporary-goal-team/`, `.specify/specs/094-goal-team-parallel/`.
- Gate evidence: `.specify/archive/specs/CONSOLIDATION-LEDGER.md:21`; `.specify/features.md:95,103`; `.specify/features/094-goal-team-parallel.md:6`; `.specify/specs/094-goal-team-parallel/verification.md`; `.specify/specs/085-sdd-temporary-goal-team/requirements.md:5`; `contracts/temporary-goal-team.md`.
- Receipt pair evidence: `.specify/archive/goal-team/receipts/goal-script-interface-contract.yaml:1-10`; `.specify/archive/goal-team/receipts/teams-089-script-interface-contract.yaml:1-10`; `trees/089-script-interface-contract/{goal/script-interface-contract/goal.md,teams/089-script-interface-contract/team.md}`.

## Residual / blockers

- D3-F013 remains a recorded deferral, not an archive: gated on 094 closing (`Sealed`) and on 085 itself becoming `Sealed` before `archive-gate` can admit it. Reopening condition is recorded in the deferral file. No blocker to the disposition; no self-invented closure.
- D4-F014 is waived with a dated record; the dated receipt stays byte-unchanged. Reopening condition recorded in the waiver file.
- No foreign-owner or unknown-ownership files were moved or altered; concurrent W2 changes in the same archive store (a `goal-093-concurrency-by-default.yaml` receipt/tree landing mid-batch from another batch) were not touched.

## Anomaly line

未发现异常

ALIGNMENT-REMEDIATION-DONE
