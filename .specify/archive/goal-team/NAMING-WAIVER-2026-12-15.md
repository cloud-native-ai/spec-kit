# Naming waiver — goal receipt `goal-script-interface-contract.yaml` — 2026-12-15

- **Finding**: D4-F014 (Five-Layer Alignment register: goals · archive-naming · P2)
- **Disposition owner**: `/speckit.sanitize` (wave W2)
- **Subject**: `.specify/archive/goal-team/receipts/goal-script-interface-contract.yaml` (dated receipt, `at: 2026-11-09T13:18:35Z`, `result: migrated`, `delete_policy: archive-not-delete`)
- **Decision**: waived; the dated receipt is byte-unchanged and was not renamed or re-emitted.

## Asymmetry fact

The receipt omits the `089-` prefix in its filename, `source_slug` and `target_slug` while its `source_spec` and `archived_path` resolve to the `089-script-interface-contract` archive tree:

- Filename: `goal-script-interface-contract.yaml` (siblings carry `goal-<spec>.yaml`: `goal-085-...` through `goal-094-...`)
- `source_spec: 089-script-interface-contract`
- `source_slug: script-interface-contract`, `target_slug: script-interface-contract`
- `archived_path: .specify/archive/goal-team/trees/089-script-interface-contract/goal/script-interface-contract` (resolves to the 089 tree; the archived goal directory is likewise `goal/script-interface-contract/`)

## Integrity verification (2026-12-15)

- **Digest intact**: receipt `concept_digest: sha256:e335b6a9d58cccd85d8cc72550e6e9a92a8d9d01658e50e94c262b6fe7a245a1` equals the recomputed `goal-utils.py concept_digest("goal", .specify/archive/goal-team/trees/089-script-interface-contract/goal/script-interface-contract/goal.md)`.
- **Pair intact**: `.specify/archive/goal-team/receipts/teams-089-script-interface-contract.yaml` (`kind: teams`, same `source_spec`, `archived_path` under the same 089 tree) exists; its digest `sha256:bcb09fb1fdf8e50f65c3a804af81d2520334317d400fe7d61e17183e3db3a9fd` equals the recomputed `concept_digest("teams", .specify/archive/goal-team/trees/089-script-interface-contract/teams/089-script-interface-contract/team.md)`; both archived definition files exist under `trees/089-script-interface-contract/`.
- **Receipt byte-unchanged**: sha256 before = after = `7e6cde554d08c135e6eba6b911fe2c414bee7322b51ec3d27e1f2f08c6826d49`.

## Waiver rationale

- The receipt is a dated record (`2026-11-09T13:18:35Z`); rewriting a dated receipt violates the dated-record red line (Feature 101 requirements keeps `.specify/archive/**` dated records byte-identical).
- The asymmetry is naming-only: `source_spec`, `archived_path`, the matching concept digest and the paired teams receipt resolve the pair unambiguously to the 089 tree; no definition is lost or misresolved.
- Renaming the receipt would break its identity in the archive-not-delete migration record without changing any resolution result.

## Owner and reopening condition

- **Owner**: `/speckit.sanitize` (disposition owner for D4-F014).
- **Reopening condition**: reopen if a future archive/migration format revision requires strict `NNN-` prefix parity across receipt filename / `source_slug` / `target_slug`, if re-verification finds the concept digest or pair no longer resolves, or if a new migration wave rewrites the goal-team receipt layout. Any repair is forward (a new dated receipt/transform), never a rewrite of this receipt.

## Evidence

- `.specify/archive/goal-team/receipts/goal-script-interface-contract.yaml:1-10`
- `.specify/archive/goal-team/receipts/teams-089-script-interface-contract.yaml:1-10`
- `.specify/archive/goal-team/trees/089-script-interface-contract/goal/script-interface-contract/goal.md`
- `.specify/archive/goal-team/trees/089-script-interface-contract/teams/089-script-interface-contract/team.md`
- Recompute check: `goal-utils.py` `concept_digest` over both archived definitions → matches both receipts' `concept_digest`.
- Rollback: not applicable — this waiver adds one new file and mutates nothing.
