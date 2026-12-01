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
| Fixtures | `tests/fixtures/red-run-evidence/` | Nineteen `verification.md` samples (complete, two-blocks, none-reported, two-blocks-missing-key, five per-field-missing, empty-command, exit-zero, zero-failing, names-count-mismatch, names-unsorted, names-duplicated, unresolved-evidence-path, duplicate-key, orphan-key, no-claim) |

Not changed: `scripts/python/run-determination.py`, `scripts/python/closure-acceptance-check.py`, `templates/commands/*`, the smoke record, the six-value status set, the five-field ladder, the four `Planned → Implemented` conditions and the `Blocked` transitions (C-19…C-23).

## 3. Mirror map

| Source | Mirror | Criterion |
|--------|--------|-----------|
| `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` | `cmp` identical; `sync-mirrors.py --check --only shared` no NEW drift |
| `templates/verification-log-template.md`, `templates/tasks-template.md` | `.specify/templates/…` | `cmp` identical; no NEW drift on `--only templates` |
| `skills/internal/create-tasks/SKILL.md`, `skills/internal/implement-feature/SKILL.md`, `skills/internal/review-feature-quality/SKILL.md` | `.specify/skills/internal/<name>/SKILL.md` | `cmp` identical; no NEW drift on `--only skills/internal` |
| `tests/contract/test_red_run_record.py`, `tests/fixtures/red-run-evidence/` | none (not distributed) | no mirror duty |

Baseline: the implement-start baseline recorded in `notes/pre-change-measurements.md`; the plan-time capture `test-evidence/plan-mirror-baseline.txt` (rc 0, zero drift on all three pairs, 2026-11-30) is the premise recorded there.

## 4. FR → contract clause map

| FR | Requirement | Clauses |
|----|-------------|---------|
| FR-001 | Single red-run record definition with three elements + validity rule | C-01, C-02, C-03, C-04 |
| FR-002 | Claim rule: only a complete record establishes red-first; otherwise unsupported | C-05, C-18 |
| FR-003 | Captured at the moment; no backfill / green-run / changed-tree substitution; reconstruction is a dated teeth-check | C-06, C-07, C-13 |
| FR-004 | Closed four claim surfaces, each by pointer, never restating the triple | C-08, C-11, C-12, C-13 |
| FR-005 | Carrier fields STR-001…STR-005 as labeled blocks (one per observation), present exactly when claimed, values valid per FR-001/FR-002 | C-01, C-09, C-14 |
| FR-006 | Conditional machine-checkable Completion Gate item, existing/offline/repeatable commands | C-09, C-11, C-15, C-16, C-17 |
| FR-007 | Non-compliant claims withdrawn or re-pointed; no silent pass in review, status flips or seal reads | C-17, C-18 |
| FR-008 | Additive only: smoke, six-value set, ladder, four conditions, `Blocked`, closure checker untouched | C-19, C-20, C-21, C-22, C-26 |
| FR-009 | Owner + `.specify` mirror byte-identical; downstream via init/refresh | C-01, C-24 |
| FR-010 | Forward-only for pre-schema dated notes | C-10 |
| FR-011 | tasks and implement obligations phrased by the owner pointer; no restatement | C-08, C-11, C-12, C-13 |
| — (edge / out of scope) | C-23 carries FR-002's edge (engine untouched); C-25 carries A-05 / Out of Scope (no new machinery); both trace to their own FR-002 / A-05 sources, not to an FR row above | C-23, C-25 |

## 5. SC → evidence map

| SC | Path | Evidence source (as declared in requirements § Measurement Sources) |
|----|------|----------------------------------------------------------------------|
| SC-001 | final | Structural guard's assertions over the owner + the mutation drill's two runs (red → green) under `test-evidence/` |
| SC-002 | final | The fixture matrix's per-case assertions; rejections name the missing/invalid element; mis-accept count 0; run via `scripts/bash/run-tests.sh` |
| SC-003 | supporting | Pointer scan (owner path + section anchor) and duplicate-definition scan output under `test-evidence/` (the FR-009 counted unit: anchored `^red_run_<field>=` key lines and `^## Red-run record — ` label lines outside the owner/mirror/carrier; prose mentions not counted; measured baseline 0) |
| SC-004 | supporting | Implement-frozen failure-name baseline and the closing `comm -13` name-level diff over the named existing guards (C-26); owner/carrier structural assertions |
| SC-005 | supporting | `sync-mirrors.py --check` / `cmp` per changed pair against the implement-start baseline (`notes/pre-change-measurements.md`); the plan-time capture is the premise |
| SC-006 | supporting | This feature's own `verification.md` red-run block (STR-001…STR-005) and its raw capture under `test-evidence/` (`notes/red-first-evidence.md` carries the same-moment evidence entry) |

## 6. Boundaries honoured

- **One owner**: the schema lives only in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary; every other surface reaches it by pointer (C-01, C-08; SC-003 scan).
- **Additive**: no existing acceptance semantics change (C-19…C-23); the red-run record is a second, independent record next to the smoke record.
- **No new machinery**: no store, scanner, scheduler, engine action or script (C-25); the gate check uses existing `grep`/`test` commands.
- **Two hats**: framework sources carry the mechanism; `.specify/` receives byte-identical mirrors; downstream projects receive it through the existing publish → install → init/refresh flow (C-24).