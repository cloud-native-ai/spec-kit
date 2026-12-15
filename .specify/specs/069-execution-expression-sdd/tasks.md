# Tasks: 执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD）— Feature 069

**Requirement ID**: 069
**Requirement Key**: `069-execution-expression-sdd`
**Related Feature**: 069 执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD）
**Input**: Design documents from `.specify/specs/069-execution-expression-sdd/` and archived slices under `.specify/archive/specs/069a-flow-classification-docs-gates/` and `.specify/archive/specs/069b-isomorphism-migration-metrics/`
**Prerequisites**: `requirements.md`, `checklists/requirements.md`, `notes/decomposition-gate.md`, slice plans and task lists in the archived slice directories

> **Backfill disclosure (2026-12-15)**: tasks.md was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1). The umbrella feature ran as two slices whose full task lists remain authoritative in the archived slice directories; this file records umbrella-level rows and cross-references the slices without duplicating their task lists.

**Tests Mode**: ON (slice-level; each archived slice `tasks.md` records its own Tests Mode ON and task rows). The umbrella directory carries the recorded requirements-stage evidence `.specify/specs/069-execution-expression-sdd/test-evidence/requirements.jsonl` (status `not-run-docs-only`, rc 0, 5 passed / 0 failed).

## Definition of Done (DoD)

- DoD-1: Umbrella requirements, checklist and decomposition gate record exist and cite the two-slice split.
- DoD-2: Both slices delivered and archived with complete chains (requirements → plan → tasks → verification → review).
- DoD-3: Parent requirements remain the single authority (41 FR / 13 SC); slice artifacts are cross-referenced, not copied into the umbrella directory.
- DoD-4: Umbrella status `Implemented` matches both carriers (`.specify/features.md:81` and `.specify/features/069-execution-expression-sdd.md`).

**DoD Status**: green

## Phase 1: Umbrella artifacts (backfilled record)

- [X] T001 Author umbrella requirements, quality checklist and recorded clarify decisions — evidence `.specify/specs/069-execution-expression-sdd/requirements.md` (41 FR / 13 SC), `.specify/specs/069-execution-expression-sdd/checklists/requirements.md`, `.specify/specs/069-execution-expression-sdd/test-evidence/requirements.jsonl`; recorded in `.specify/features/069-execution-expression-sdd.md` § Latest Review (2026-10-24 requirements / clarify)
- [X] T002 Run the plan-entry decomposition gate and record the confirmed two-slice split — evidence `.specify/specs/069-execution-expression-sdd/notes/decomposition-gate.md` (`split-required`, `fr_count=41`, user confirmed 069a 27 FR / 069b 14 FR)

## Phase 2: Slice delivery (cross-referenced authority)

- [X] T003 Deliver slice 069a `069a-flow-classification-docs-gates` full chain and archive it — evidence `.specify/archive/specs/069a-flow-classification-docs-gates/{requirements,plan,tasks,verification,review}.md`; tasks 36/36 `[X]`; verification SC rows pass 2 / partial 2 / deferred 4; merged by `b852f2eb` (2026-10-24)
- [X] T004 Deliver slice 069b `069b-isomorphism-migration-metrics` full chain and archive it — evidence `.specify/archive/specs/069b-isomorphism-migration-metrics/{requirements,plan,tasks,verification,review}.md`; tasks 29/29 `[X]`; verification SC rows pass 4 / unknown 1
- [X] T005 Advance umbrella status `Planned → Implemented` after both slices satisfied the Pre-Status-Flip gate (review-fix F3) — evidence `.specify/features/069-execution-expression-sdd.md` § Slice-aware status (2026-10-25); `.specify/features.md:81`
