# Tasks: Record Retention & SDD House-Keeping (Feature 073)

**Requirement ID**: 073
**Requirement Key**: `073-record-retention-and-housekeeping`
**Related Feature**: 073 记录消费回收与 SDD 项目管家（Record Retention & SDD House-Keeping）
**Input**: Design documents from `.specify/specs/073-record-retention-and-housekeeping/`
**Prerequisites**: `requirements.md` (recorded 2026-10-27); `plan.md` (backfilled 2026-12-15)

> **Backfill disclosure (2026-12-15)**: tasks.md was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1) from recorded implementation evidence. Task rows replay recorded delivery items; no new work is claimed. Every row cites its evidence path.

**Tests Mode**: ON — the feature landed with contract, integration and unit tests recorded in commit `89ae99268` (`tests/contract/test_record_retention_engine.py`, `tests/contract/test_sanitize_retention_lane.py`, `tests/contract/test_sdd_house_keeping_skill.py`, `tests/contract/test_sdd_three_skill_contract.py`, `tests/contract/test_sdd_carrier_contract.py`, `tests/integration/test_sdd_house_keeping_flow.py`, `tests/unit/test_record_retention_helpers.py`).

## Definition of Done (DoD)

- DoD-1: All record-retention, sanitize-retention-lane and `sdd-house-keeping` deliverables landed as recorded in `.specify/features/073-record-retention-and-housekeeping.md` § Key Changes.
- DoD-2: Recorded contract/unit/integration tests exist and pass in the current tree (2026-12-15 targeted re-run: 47 passed, exit 0; recorded in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md`).
- DoD-3: Mirror / command-copy / flow-class / compile-embeds checks are clean in the current tree (2026-12-15 readings in `w3-fu-chains.md`; recorded registry reading `.specify/features.md:86`).
- DoD-4: Documented pre-existing debt (`test_shared_reference_rewrite`) remains recorded, not hidden (`.specify/features/073-record-retention-and-housekeeping.md` § Implementation Notes).

**DoD Status**: green

## Phase 1: Recorded delivery

- [X] T001 Author `requirements.md` and register Feature 073 — evidence `.specify/specs/073-record-retention-and-housekeeping/requirements.md` and `.specify/features.md:86` (row 073, Created 2026-10-27)
- [X] T002 Deliver `scripts/python/record-retention.py` with actions `scan / distill / plan / apply / status / args-manifest` — evidence `.specify/features/073-record-retention-and-housekeeping.md` § Key Changes #1; `scripts/python/record-retention.py`; commit `89ae99268`
- [X] T003 Deliver the retention store and receipt/summary/plan/ledger gates (receipt required before deletion, 30-day grace, apply `confirmed: true` + git-clean + count conservation) — evidence feature detail § Key Changes #2–#4; `requirements.md` FR-002–FR-005; `tests/contract/test_record_retention_engine.py`
- [X] T004 Wire `/speckit.sanitize --lane retention` keeping the materials lane and confirmation gate unchanged and adding no second gate — evidence feature detail § Key Changes #5; `requirements.md` FR-006 / FR-009; `tests/contract/test_sanitize_retention_lane.py`
- [X] T005 Create external skill `skills/external/sdd-house-keeping/` (H0–H5, self-contained inventory scripts, setup handoff) — evidence feature detail § Key Changes #6; `requirements.md` FR-007; `skills/external/sdd-house-keeping/SKILL.md`; `tests/contract/test_sdd_house_keeping_skill.py`
- [X] T006 Register the skill in probe registry, flow-class ledger, documentation map, external roster and frozen inventory; sync mirrors — evidence feature detail § Key Changes #7; `requirements.md` FR-008; `.specify/features.md:86` (compile-embeds 75 units, mirror sync, flow-class 79 units clean at that reading); current-tree checks in `w3-fu-chains.md`
- [X] T007 Verify delivered behavior against SC-001–SC-004 — evidence `.specify/specs/073-record-retention-and-housekeeping/verification.md` (backfilled 2026-12-15 from recorded evidence plus dated targeted re-run)
