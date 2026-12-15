# Implementation Plan: Record Retention & SDD House-Keeping (Feature 073)

**Branch**: `073-record-retention-and-housekeeping` | **Backfilled**: 2026-12-15 | **Spec**: [requirements.md](requirements.md)
**Input**: Specification from `.specify/specs/073-record-retention-and-housekeeping/requirements.md`

> **Backfill disclosure (2026-12-15)**: this plan.md was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1). The feature landed on 2026-10-27/28 without a plan.md, tasks.md or verification.md. This file records only facts present in recorded evidence, cited inline; it is a backfilled record, not a contemporaneous `/speckit.plan` output, and it invents no design decision or verdict.

## Summary

Deliver an auditable consume → receipt → retire lifecycle for three append-only per-run record stores (`exec-quant` records, `feedback`, `session`), surfaced through `/speckit.sanitize --lane retention`, plus an external periodic-maintenance skill `sdd-house-keeping` (H0–H5) that extracts repeatable maintenance from `sdd-project-setup` and invokes the target project's sanitize retention lane.

Evidence: `.specify/specs/073-record-retention-and-housekeeping/requirements.md` § Overview / § User Scenarios & Testing; `.specify/features/073-record-retention-and-housekeeping.md` § Overview / § Key Changes.

## Technical Context

- **Language / runtime**: Python engine `scripts/python/record-retention.py` with actions `scan / distill / plan / apply / status / args-manifest`; it reuses exec-quant / feedback / memory / run-determination schema parsing via importlib instead of copying field rules. Evidence: `.specify/features/073-record-retention-and-housekeeping.md` § Key Changes #1; `scripts/python/record-retention.py`; commit `89ae99268`.
- **Storage**: `.specify/memory/retention/` (`summaries/<store>/`, per-entry `receipts/`, `plans/`, per-batch `ledger/`) as recorded in `.specify/features/073-record-retention-and-housekeeping.md` § Key Changes #2 and `requirements.md` FR-002. Later runtime-store-layout migration 105 moved live record stores; the current-tree test reads `.specify/retention/receipts/` (`tests/contract/test_record_retention_engine.py`).
- **Gates / constraints**: no deletion without a receipt; 30-day grace re-checked on apply; `apply` requires `confirmed: true`, a clean git state (or `--allow-unversioned`), and asserts `remaining + retired = original`; open/unsettled/unreadable/unclassified records are never retired; no new scheduler, daemon or second confirmation gate. Evidence: `requirements.md` FR-003–FR-006, FR-009; feature detail § Key Changes #3–#4.
- **Testing**: seven test files landed in commit `89ae99268`: `tests/contract/test_record_retention_engine.py`, `tests/contract/test_sanitize_retention_lane.py`, `tests/contract/test_sdd_house_keeping_skill.py`, `tests/contract/test_sdd_three_skill_contract.py`, `tests/contract/test_sdd_carrier_contract.py`; `tests/integration/test_sdd_house_keeping_flow.py`; `tests/unit/test_record_retention_helpers.py`. Dated 2026-12-15 targeted re-run: 47 passed (exit 0), captured in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md`.

## Constitution Check

No contemporaneous Constitution Check record exists for Feature 073 (no plan.md or verification.md was authored at implementation time), so no per-principle verdict is fabricated here. Recorded delivery evidence: `.specify/features/073-record-retention-and-housekeeping.md` header (`**Status**: Implemented`, `**Last Updated**: 2026-10-27`) and `.specify/features.md:86` (registry row 073: contract tests, compile-embeds 75 units, mirror sync, flow-class 79 units clean at that reading; pre-existing shared-reference debt unchanged; 18 pre-existing failures unchanged).

**Gates Status**: not recorded contemporaneously (backfill does not invent a verdict).

## Project Structure

### Documentation (this spec)

```text
.specify/specs/073-record-retention-and-housekeeping/
├── requirements.md   # recorded 2026-10-27 (restructured by W3 D3-F014 headings)
├── plan.md           # backfilled 2026-12-15 (this file)
├── tasks.md          # backfilled 2026-12-15
└── verification.md   # backfilled 2026-12-15
```

### Delivered surfaces (recorded)

- Engine: `scripts/python/record-retention.py` (mirrored at `.specify/scripts/python/record-retention.py`).
- Retention store: `.specify/memory/retention/` per feature detail § Key Changes #2 / `requirements.md` FR-002 (later path migration noted under Technical Context).
- External skill: `skills/external/sdd-house-keeping/` (`SKILL.md`, `references/maintenance-recipes.md`, `scripts/mechanism-inventory.py`, `scripts/logical-framework.py`, `scripts/hook-health.py`).
- Sanitize lane + docs: `skills/internal/sanitize-materials/SKILL.md`, `templates/commands/sanitize.md`, `docs/reference/commands/sanitize.md`, `docs/reference/skills/sdd-house-keeping.md`, `docs/reference/skills/memory.md`, `docs/reference/skills/feedback.md`.
- Registries / mirrors: `.specify/features.md:86`; `shared/definitions/flow-class-definitions.md`, `shared/definitions/probe-definitions.md`, `shared/definitions/framework-map.md`, `shared/workflow/target-resolution.md` and their `.specify/` mirrors.
- Tests: the seven files listed under Technical Context.

Evidence: commit `89ae99268` (`git show --stat 89ae99268`); `.specify/features/073-record-retention-and-housekeeping.md` § Key Changes #7; file-existence checks recorded in the batch report.

**Structure Decision**: single spec directory under `.specify/specs/073-record-retention-and-housekeeping/`; framework source edits at repo root (`scripts/`, `skills/`, `shared/`, `templates/`, `docs/`) with `.specify/` runtime mirrors generated by `sync-mirrors.py`.

## Execution Premises

Owner pointer for this table's shape and value domains: `.specify/shared/workflow/acceptance-hardening.md` § Execution Premises.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | Record-retention engine, sanitize retention lane and `sdd-house-keeping` skill landed in commit `89ae99268` with seven test files present in the tree | `git show --stat 89ae99268`; existence check of the 7 test files and `scripts/python/record-retention.py` in the batch report | verified | — |
| EP-002 | Recorded implementation reading: contract tests, compile-embeds 75 units, mirror sync and flow-class 79 units clean; pre-existing debt unchanged | `.specify/features.md:86` (registry row 073 Last Updated, 2026-10-27); `.specify/features/073-record-retention-and-housekeeping.md` § Last Updated / § Implementation Notes | verified | — |
| EP-003 | Existing sanitize and setup contract tests stayed green modulo the documented pre-existing `test_shared_reference_rewrite` debt | `.specify/features/073-record-retention-and-housekeeping.md` § Implementation Notes; `.specify/features.md:86` | verified | — |

## Inherited Blockers

Dependency set: none (no dependency artifacts are recorded in `.specify/features/073-record-retention-and-housekeeping.md` or `requirements.md`).

## Complexity Tracking

N/A — no recorded Constitution Check exists to carry a violation.
