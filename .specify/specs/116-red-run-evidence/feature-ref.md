# Feature Reference — Red-Run Evidence（红跑证据一等公民）

**Feature ID**: 116
**Feature Name**: Red-Run Evidence（红跑证据一等公民）
**Requirement**: `.specify/specs/116-red-run-evidence/requirements.md` (11 FR / 6 SC; STR-001…STR-005; Assumptions A-01…A-07)
**Plan**: `.specify/specs/116-red-run-evidence/plan.md`
**Stage**: plan (Phase 1) · **Date**: 2026-11-30

## 1. Binding

Feature 116 was created standalone at the clarify checkpoint (`.specify/specs/116-red-run-evidence/requirements.md` § Clarifications › Session 2026-11-30（clarify）): no existing Feature owns red-run evidence as its subject — Feature 114 owns driver-stability obligations and REC-114-02 is its review's recommendation, and 114 keeps `Ready for Review`; 115 is taken by the parallel line `115-closure-hard-gate`. This plan maps the feature's evolution as `Draft → Planned` on both carriers (`.specify/features.md` row 116 and `.specify/features/116-red-run-evidence.md`); the `Implemented` transition belongs to `/speckit.implement`.

**Trigger evidence** (rationale, not consumed dependencies): `.specify/specs/114-driver-stability-hardening/review-r1.md` § F2 (P1) / § 5.4 REC-114-02 (P0); `.specify/specs/114-driver-stability-hardening/verification.md` § Red-first record (the reconstruction admission); `.specify/glossary.md` → Red-First 取证 (the concept whose observation form this feature records).

## 2. Delivery surfaces

| Surface | Path | Change |
|---------|------|--------|
| Owner | `shared/workflow/acceptance-hardening.md` § Verification Vocabulary | New subsection: the red-run record — five fields (STR-001…STR-005), the labeled-block grammar, validity rule, claim rule, closed claim surfaces, capture-time and teeth-check rules, forward-only |
| Carrier | `templates/verification-log-template.md` | New labeled `red_run_*` blocks (one per red-first observation), present exactly when the feature claims red-first |
| Gate | `templates/tasks-template.md` § Completion Gate | New conditional GATE-5 row with the machine-checkable command form |
| Producing skill | `skills/internal/create-tasks/SKILL.md` | Tests-Mode emission duty; landing-point bullet rewritten to the owner pointer |
| Producing skill | `skills/internal/implement-feature/SKILL.md` | TDD red-observation capture duty by pointer |
| Auditing skill | `skills/internal/review-feature-quality/SKILL.md` | Acceptance honesty P0 clause gains the owner pointer |
| Guard | `tests/contract/test_red_run_record.py` | New structural guard: owner, fixture matrix, pointer/duplicate scan, gate-row extraction |
| Fixtures | `tests/fixtures/red-run-evidence/` | Thirteen `verification.md` samples (complete, two-blocks, two-blocks-missing-key, five per-field-missing, exit-zero, zero-failing, duplicate-key, orphan-key, no-claim) |

Not changed: `scripts/python/run-determination.py`, `scripts/python/closure-acceptance-check.py`, `templates/commands/*`, the smoke record, the six-value status set, the five-field ladder, the four `Planned → Implemented` conditions and the `Blocked` transitions (AD-01…AD-05).

## 3. Mirror map

| Source | Mirror | Criterion |
|--------|--------|-----------|
| `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` | `cmp` identical; `sync-mirrors.py --check --only shared` no NEW drift |
| `templates/verification-log-template.md`, `templates/tasks-template.md` | `.specify/templates/…` | `cmp` identical; no NEW drift on `--only templates` |
| `skills/internal/create-tasks/SKILL.md`, `skills/internal/implement-feature/SKILL.md`, `skills/internal/review-feature-quality/SKILL.md` | `.specify/skills/internal/<name>/SKILL.md` | `cmp` identical; no NEW drift on `--only skills/internal` |
| `tests/contract/test_red_run_record.py`, `tests/fixtures/red-run-evidence/` | none (not distributed) | no mirror duty |

Baseline: `test-evidence/plan-mirror-baseline.txt` (rc 0, zero drift on all three pairs, 2026-11-30).

## 4. FR → contract clause map

| FR | Requirement | Clauses |
|----|-------------|---------|
| FR-001 | Single red-run record definition with three elements + validity rule | RR-01, RR-02, RR-03, RR-04 |
| FR-002 | Claim rule: only a complete record establishes red-first; otherwise unsupported | RR-05, CS-07, CS-08 |
| FR-003 | Captured at the moment; no backfill / green-run / changed-tree substitution; reconstruction is a dated teeth-check | RR-06, RR-07, CS-03 |
| FR-004 | Closed four claim surfaces, each by pointer, never restating the triple | RR-08, CS-01, CS-02, CS-03, CS-08 |
| FR-005 | Carrier fields STR-001…STR-005 as labeled blocks (one per observation), present exactly when claimed, values valid per FR-001/FR-002 | RR-09, CS-04 |
| FR-006 | Conditional machine-checkable Completion Gate item, existing/offline/repeatable commands | CS-01, CS-05, CS-06, CS-07 |
| FR-007 | Non-compliant claims withdrawn or re-pointed; no silent pass in review, status flips or seal reads | RR-05, CS-07, CS-08 |
| FR-008 | Additive only: smoke, six-value set, ladder, four conditions, `Blocked`, closure checker untouched | AD-01, AD-02, AD-03, AD-04, AD-08 |
| FR-009 | Owner + `.specify` mirror byte-identical; downstream via init/refresh | RR-01, AD-06 |
| FR-010 | Forward-only for pre-schema dated notes | RR-10 |
| FR-011 | tasks and implement obligations phrased by the owner pointer; no restatement | RR-08, CS-01, CS-02, CS-03 |

## 5. SC → evidence map

| SC | Path | Evidence source (as declared in requirements § Measurement Sources) |
|----|------|----------------------------------------------------------------------|
| SC-001 | final | Structural guard's assertions over the owner + the mutation drill's two runs (red → green) under `test-evidence/` |
| SC-002 | final | The fixture matrix's per-case assertions; rejections name the missing/invalid element; mis-accept count 0; run via `scripts/bash/run-tests.sh` |
| SC-003 | supporting | Pointer scan (owner path + section anchor) and duplicate-definition scan output under `test-evidence/` (anchored `^red_run_…=` form, measured baseline 0) |
| SC-004 | supporting | Implement-frozen failure-name baseline and the closing `comm -13` name-level diff over the named existing guards (AD-08); owner/carrier structural assertions |
| SC-005 | supporting | `sync-mirrors.py --check` / `cmp` per changed pair against the plan baseline |
| SC-006 | supporting | This feature's own `verification.md` red-run block (STR-001…STR-005) and its capture under `notes/` / `test-evidence/` |

## 6. Boundaries honoured

- **One owner**: the schema lives only in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary; every other surface reaches it by pointer (RR-01, RR-08; SC-003 scan).
- **Additive**: no existing acceptance semantics change (AD-01…AD-05); the red-run record is a second, independent record next to the smoke record.
- **No new machinery**: no store, scanner, scheduler, engine action or script (AD-07); the gate check uses existing `grep`/`test` commands.
- **Two hats**: framework sources carry the mechanism; `.specify/` receives byte-identical mirrors; downstream projects receive it through the existing publish → install → init/refresh flow (AD-06).