# Data Model — Red-Run Evidence（红跑证据一等公民）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**Stage**: plan (Phase 1) · **Date**: 2026-11-30
**Owner constraint**: the record's schema is defined once in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary; this model describes the entities the schema names and the invariants the plan's guards assert. Where this file and the owner disagree, the owner wins and this file is stale.

## E-1 RedRunRecord — the red-run record

The observation of one red run, carried in a feature's `verification.md` as a **labeled block**: the label line `## Red-run record — <test-set label>` followed by five `key=value` lines, exactly once each, before the next heading.

| Field | Name (verbatim, STR id) | Content | Source |
|-------|--------------------------|---------|--------|
| command | `red_run_command` (STR-001) | The command actually executed, verbatim; one shell command; covers the test set named by the block's label | FR-001, FR-005 |
| exit code | `red_run_exit_code` (STR-002) | The observed exit code of that run | FR-001, FR-005 |
| failing count | `red_run_failing_count` (STR-003) | The runner-reported count of failing/erroring tests | FR-001, FR-005 |
| failing names | `red_run_failing_names` (STR-004) | The runner-reported failing test names, sorted and de-duplicated, comma-separated; when the runner reports none, the pinned sentinel `none reported:` followed by the basis (C-04) | FR-001, A-01, FR-005 |
| evidence path | `red_run_evidence_path` (STR-005) | Repo-relative path to the raw capture (command, output, exit status as produced at run time); the file exists and is non-empty | FR-003, FR-005 |

**Validity legs (V1 — a projection of the owner's validity rule, which wins)** — a block is valid iff all hold:
1. its label line is present and the block carries each of the five keys exactly once;
2. `red_run_command` is non-empty;
3. `red_run_exit_code` is non-zero;
4. `red_run_failing_count` is a positive integer (the failing list is non-empty);
5. when a name list is recorded, the number of comma-separated entries equals the count, and the list is sorted and free of duplicates; when names were not reported, the field carries the pinned `none reported:` sentinel plus its basis (C-04);
6. `red_run_evidence_path` resolves to an existing, non-empty file.

**Identity and cardinality**: one block per red-first observation; the block's identity is supplied by the claim(s) whose test set its label names (T-001). A non-claiming feature carries zero blocks; a claiming feature carries at least one. Absence when a claim exists is a completeness failure; a key outside a labeled block, or a block missing any key, is invalid and supports no claim.

## E-2 RedFirstClaim — the red-first claim

A statement, on one of the closed surfaces, that a test was red before its subject existed.

| Field | Content | Source |
|-------|---------|--------|
| claim surface | One of the four values of E-3 | FR-004 |
| record reference | Either the block itself or a pointer to the block that carries it — resolved by the block whose label names the same test set | FR-002, FR-004 |
| status | `supported` iff the reference resolves to a block valid under the owner's validity rule (projected as V1), captured at the moment of the run, on the same feature line and before the implementation landed, covering the same test set; otherwise `unsupported` | FR-002, FR-003, FR-006 |

**Status transitions**:

```text
claimed ──resolves to a valid record──▶ supported
claimed ──missing / invalid / green / reconstruction / different test set──▶ unsupported
unsupported ──withdraw (mark unsupported) OR re-point to an existing record──▶ withdrawn | supported
```

An `unsupported` claim MUST NOT be read, counted or reported as red-first evidence by review, a status flip or a seal read (FR-002, FR-007). No transition exists from `unsupported` back to `supported` by backfilling or rerunning a changed tree (FR-003).

## E-3 ClaimSurface — the closed set of claim surfaces

| Member | Carrier | This plan's edit |
|--------|---------|------------------|
| tasks obligation | `skills/internal/create-tasks/SKILL.md` (§ Tests Mode; § Runtime-evidence landing points) | restated by pointer only; emission condition stated there |
| implement observation | `skills/internal/implement-feature/SKILL.md` (§ TDD with failure attribution first) | capture-at-run-time duty added; no field restatement |
| verification carrier | `templates/verification-log-template.md` (the labeled `red_run_*` blocks) | declared projection of E-1; adds the labeled-block form, the five keys, the presence condition, the names' sorted/de-duplicated form, the none-reported case, the declared-projection statement and the owner pointer（C-14 的七项断言） |
| prose claims | review and feature detail | bound by the owner's claim rule; `review-feature-quality` reaches it by pointer (the class-level carrier for class (iv)) |

## E-4 EvidenceCapture — the raw capture

The file named by `red_run_evidence_path`: the command, its complete output and its exit status, captured in full at execution time (single-run evidence discipline, `shared/guidelines/single-run-evidence.md`). Produced by the run itself; a filtered view derives from it. It is the record's evidence path, not a second record.

## E-5 TeethCheckRecord — the dated reconstruction

A reconstruction run against a pre-change tree, kept as a **dated** record that proves a test is capable of going red. Fields: date, subject commit, command, result; the record's heading or entry line carries the literal marker `teeth-check` (C-07). It MUST be distinguishable from E-1 (a dated record versus the feature's red-run block) and MUST NOT be referenced by any claim as temporal red-first evidence (A-06, FR-003).

## E-6 RedRunGateItem — the generated gate row

The conditional `GATE-5` row in a feature's generated `tasks.md` Completion Gate.

| Field | Content | Source |
|-------|---------|--------|
| emission condition | the feature claims red-first (Tests Mode ON, excluding tests declared as migration/regression exceptions); otherwise the row is deleted, never emitted empty | FR-006, A-04 |
| check commands | (A) a block scan (one `awk` pass) verifying every `## Red-run record — ` block carries each of the five keys exactly once, that keys outside a labeled block are rejected, and that at least one block exists; (B) every `red_run_exit_code` line matches the non-zero pattern; (C) every `red_run_failing_count` line matches the positive-integer pattern; (D) every `red_run_evidence_path` resolves to an existing non-empty file; (E) every `red_run_command` line carries a non-empty value; the reading step confirms names/count agreement (or the `none reported:` sentinel with its basis) and that every claim cites a label that exists and covers the same test set, naming the missing or invalid element on failure | FR-006 |
| failure semantics | missing or invalid record fails the item and blocks implement closure | FR-006, C-17 |

## Relationships

```text
RedFirstClaim ──resolves by test-set label (1..1)──▶ RedRunRecord block ──points to──▶ EvidenceCapture
RedRunGateItem ──checks──▶ every labeled block + every RedFirstClaim's label reference
TeethCheckRecord ──never referenced by──▶ RedFirstClaim (as temporal evidence)
ClaimSurface ──reaches by pointer──▶ owner § Verification Vocabulary
```

## Invariants

| ID | Invariant | Guarded by |
|----|-----------|-----------|
| I-01 | The five fields and the block label grammar are defined exactly once (owner § Verification Vocabulary); every other surface reaches them by pointer | C-01, C-08; SC-003 scan |
| I-02 | Zero blocks for a non-claiming feature; one labeled block per red-first observation for a claiming feature; no key outside a labeled block | C-01, C-09; `no-claim` and `two-blocks` fixtures |
| I-03 | Validity is decidable from the block's five fields alone (owner rule, projected as V1) | C-03; fixture matrix |
| I-04 | Exit code 0 is never a red run | C-03; `exit-zero` fixture |
| I-05 | A zero/empty failing list is never a red run | C-03; `zero-failing` fixture |
| I-06 | Recorded names imply count equality, sorted, unique | C-04; `names-count-mismatch` / `names-unsorted` / `names-duplicated` fixtures + reading duty |
| I-07 | Unreported names are recorded as the pinned sentinel plus its basis; the count stays positive | C-04; `none-reported` fixture; A-01 |
| I-08 | A claim is supported only by a complete record; otherwise `unsupported` | C-05; C-18 |
| I-09 | The record is captured at the moment of the run; no backfill, no green-run substitution, no changed-tree rerun | C-06; C-13 |
| I-10 | A teeth-check record is distinguishable and never temporal evidence | C-06, C-07 |
| I-11 | Pre-schema dated notes are not rewritten | C-10 |
| I-12 | The smoke record, six-value set, five-field ladder, four conditions and `Blocked` transitions keep their semantics | C-19…C-22 |
| I-13 | No engine, store, scanner, scheduler or script is added | C-23, C-25 |

## Validation rules (requirement trace)

| Rule | Source |
|------|--------|
| A red run has a non-zero exit code and a non-empty failing list | FR-001 |
| A claim without a complete record is `unsupported` and is never evidence | FR-002 |
| The record is captured when the red run happens; reconstructions are dated teeth-checks only | FR-003 |
| Every claim surface reaches the schema by pointer and never restates the fields | FR-004, FR-011 |
| The carrier's labeled blocks appear exactly when the feature claims red-first, and each block's values satisfy the owner's validity rule (projected as V1) | FR-005 |
| The gate item is machine-checkable and its commands are existing, repeatable and offline | FR-006 |
| A non-compliant claim is withdrawn or re-pointed; no silent pass | FR-007 |
| The change is additive: existing acceptance semantics are untouched | FR-008 |
| Owner and mirror carry the schema byte-identically; downstream receives it via init/refresh | FR-009 |
| Pre-schema dated records are forward-only | FR-010 |
| Production surfaces reconcile within this feature: tasks and implement obligations point to the owner | FR-011 |