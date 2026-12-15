# Implementation Plan: 执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD）— Feature 069

**Branch**: `069-execution-expression-sdd` | **Backfilled**: 2026-12-15 | **Spec**: [requirements.md](requirements.md)
**Input**: Specification from `.specify/specs/069-execution-expression-sdd/requirements.md`

> **Backfill disclosure (2026-12-15)**: this umbrella plan.md was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1). The umbrella feature deliberately ran as two slices at plan time; design authority lives in the archived slice plans named below. This file points to them and adds no second design.

## Summary

Feature 069 introduces the first-class `execution` / `expression` classification axis, the document-form gate operator set, and an auditable isomorphism map plus non-isomorphism boundaries.

At the plan entry gate the umbrella requirements measured **41 FR** against `fr_ceiling=30`, so `decomposition-check.py --mode plan` returned `split-required` (exit 1) on 2026-10-24; the user confirmed a **two-slice** split:

- **069a** `069a-flow-classification-docs-gates` — parent FR 001–017, 023–032 (27 FR).
- **069b** `069b-isomorphism-migration-metrics` — parent FR 018–022, 033–041 (14 FR).

Evidence: `.specify/specs/069-execution-expression-sdd/notes/decomposition-gate.md` § Measurement / § Probe / § Proposed slices; `.specify/features/069-execution-expression-sdd.md` § Slice-aware status and § Related Specifications.

Both slices landed full chains and were archived under `.specify/archive/specs/`:

- `.specify/archive/specs/069a-flow-classification-docs-gates/` — `requirements.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md`, `tasks.md`, `verification.md`, `review.md`, `notes/`.
- `.specify/archive/specs/069b-isomorphism-migration-metrics/` — same full chain set.

Umbrella status `Planned → Implemented` was recorded after both slice DoDs satisfied the Pre-Status-Flip gate (review-fix F3, 2026-10-25); `Ready for Review` and `Completed` were not claimed. Evidence: `.specify/features/069-execution-expression-sdd.md` § Slice-aware status; `.specify/features.md:81`.

## Technical Context

The umbrella feature owns no independent design artifacts or runtime surfaces beyond its requirements; `research.md`, `data-model.md`, `contracts/`, `quickstart.md` and `feature-ref.md` live inside the two archived slice directories named above. No parent-level storage, script, template or command is introduced.

- **Design owners**: `.specify/archive/specs/069a-flow-classification-docs-gates/plan.md` (§ Technical Context / § Constitution Check / § Minimal Designated Wiring) and `.specify/archive/specs/069b-isomorphism-migration-metrics/plan.md` (same sections).
- **Testing**: owned by the slices — see each slice `verification.md` and `tasks.md`; slice test baseline records live under each slice's `notes/test-baseline-contract.txt`.
- **Constraints**: umbrella requirements remain the single authority (41 FR / 13 SC); slice numbering is a local gapless projection recorded in each slice's `notes/parent-fr-mapping.md` (see `.specify/specs/069-execution-expression-sdd/notes/decomposition-gate.md` § Slice numbering rule).

## Constitution Check

Both slice plans record their own 16-principle Constitution Check with every principle Pass and zero Fail / Partial:

- `.specify/archive/specs/069a-flow-classification-docs-gates/plan.md` § Constitution Check — `**Gates Status**` records 16 principles all Pass.
- `.specify/archive/specs/069b-isomorphism-migration-metrics/plan.md` § Constitution Check — line 79 records `✅ 16 条原则全部 Pass，零 Fail / 零 Partial`.

No separate umbrella-level check was recorded; this backfill does not invent one and does not replace the slice checks.

## Project Structure

### Documentation (this spec)

```text
.specify/specs/069-execution-expression-sdd/
├── requirements.md          # umbrella authority: 41 FR / 13 SC (recorded 2026-10-24)
├── checklists/requirements.md
├── notes/decomposition-gate.md  # plan-entry split gate record + slice status
├── test-evidence/requirements.jsonl
├── plan.md                  # backfilled 2026-12-15 (this file; cross-references slices)
├── tasks.md                 # backfilled 2026-12-15 (umbrella/cross-reference rows)
└── verification.md          # backfilled 2026-12-15 (parent SC statuses mapped from slices)
```

### Archived slice artifacts (design and implementation authority)

```text
.specify/archive/specs/069a-flow-classification-docs-gates/
├── requirements.md  plan.md  research.md  data-model.md  contracts/  quickstart.md  feature-ref.md
├── tasks.md  verification.md  review.md
└── checklists/  notes/  coverage-baseline.txt

.specify/archive/specs/069b-isomorphism-migration-metrics/
├── requirements.md  plan.md  research.md  data-model.md  contracts/  quickstart.md  feature-ref.md
├── tasks.md  verification.md  review.md
└── checklists/  notes/  coverage-baseline.txt
```

**Structure Decision**: umbrella spec directory holds parent-authored artifacts only; every slice artifact remains authoritative in its archived slice directory. The two archived directories are referenced, not copied.

## Execution Premises

Owner pointer for this table's shape and value domains: `.specify/shared/workflow/acceptance-hardening.md` § Execution Premises.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | Umbrella requirements measured 41 FR against ceiling 30, so decomposition gate returned `split-required`; user confirmed two slices 069a (27 FR) and 069b (14 FR) | `.specify/specs/069-execution-expression-sdd/notes/decomposition-gate.md` § Measurement / § Confirmation / § Proposed slices | verified | two-slice split confirmed 2026-10-24 |
| EP-002 | Both slices delivered full chains and satisfied the Pre-Status-Flip gate, supporting umbrella `Planned → Implemented` | `.specify/features/069-execution-expression-sdd.md` § Slice-aware status; archived slice `tasks.md` / `verification.md` (069a 36/36 `[X]`, 069b 29/29 `[X]`) | verified | umbrella status `Implemented` recorded 2026-10-25 (review-fix F3) |
| EP-003 | Slice local IDs map onto parent IDs through notes/parent-fr-mapping.md, keeping the umbrella requirements the single authority | `.specify/archive/specs/069a-flow-classification-docs-gates/notes/parent-fr-mapping.md`; `.specify/archive/specs/069b-isomorphism-migration-metrics/notes/parent-fr-mapping.md` | verified | — |

## Inherited Blockers

Dependency set: none (no external dependency artifacts are recorded for the umbrella; the two slices are parts of the same feature, not inherited blockers).

## Complexity Tracking

N/A — both slice Constitution Checks report zero Fail / Partial rows.
