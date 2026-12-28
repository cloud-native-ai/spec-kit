# Tasks: Unify Command Handoffs (Feature 001)

**Requirement ID**: 001
**Requirement Key**: `001-unify-command-handoffs`
**Related Feature**: 001 Unify Command Handoffs
**Input**: Design documents from `.specify/specs/001-unify-command-handoffs/`
**Prerequisites**: `requirements.md` (recorded 2026-02-03), `checklists/requirements.md`, `plan.md` (backfilled 2026-12-15)

> **Backfill disclosure (2026-12-15)**: tasks.md was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1) from the recorded feature detail and its 2026-11-22 audit plus a dated 2026-12-15 re-measurement captured in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md`. Rows replay recorded delivery and record the measured gaps honestly; open rows are not hidden behind the legacy `Completed` status.

**Tests Mode**: OFF for this backfill — no automated test suite was recorded for Feature 001; the feature detail records a manual coverage audit (2026-11-22), and the 2026-12-15 re-measurement is deterministic file-text counting recorded in `w3-fu-chains.md`.

## Definition of Done (DoD)

- DoD-1: Backfilled task states reflect the recorded 2026-11-22 audit and the 2026-12-15 re-measurement; no unrecorded outcome is claimed.
- DoD-2: Every measured coverage gap appears as an open task row rather than being hidden behind legacy `Completed`.
- DoD-3: Backfill edits are limited to `plan.md`, `tasks.md` and `verification.md` in this spec directory; recorded evidence files are untouched.
- DoD-4: Explicit status decision recorded — legacy `Completed` reclassified to `Blocked` on 2026-12-28 (SC-001/SC-002/SC-003 partial; gap tasks T004–T007 remain open; T008 closed).

**DoD Status**: pending — T004–T007 remain open under Blocked status; T008 closed 2026-12-28; see `verification.md`.

## Completion Gate

- GATE-1: Task file structure valid — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/001-unify-command-handoffs/tasks.md`
- GATE-2: Legacy status remains visible — check: `grep -n '^| 001 ' .specify/features.md`

## Phase 1: Recorded delivery (backfilled)

- [X] T001 Author requirements and quality checklist — evidence `.specify/specs/001-unify-command-handoffs/requirements.md`, `.specify/specs/001-unify-command-handoffs/checklists/requirements.md`, commits `546c16e86` / `184966e3e`
- [X] T002 Land the plan artifact — evidence `.specify/specs/001-unify-command-handoffs/plan.md` added in commit `120f5e2d1` (landed as an unfilled template skeleton; content backfilled 2026-12-15)
- [X] T003 Update command templates and the usage/quickstart handoff guidance in the original implementation — evidence commit `546c16e86` (13 files under `templates/commands/` and `docs/usage.md` changed); `.specify/features/001-unify-command-handoffs.md` § Key Changes
- [ ] T004 Close the `## Handoffs` body gap — recorded audit 30/32 body (missing `measure.md`, `status.md`); 2026-12-15 re-measurement 30/33 (also missing `decide.md`) — evidence `.specify/features/001-unify-command-handoffs.md` § Latest Review; `w3-fu-chains.md`
- [ ] T005 Close the frontmatter `handoffs` gap — recorded audit 21/32; 2026-12-15 re-measurement 21/33 templates carry a raw `handoffs:` key (12 lack it) — evidence `.specify/features/001-unify-command-handoffs.md` § Latest Review; `w3-fu-chains.md`
- [ ] T006 Extend the quickstart command relationship table to every command template — recorded audit 15/32; 2026-12-15 re-measurement 15 rows in `docs/tutorials/quickstart.md` against 33 templates — evidence `.specify/features/001-unify-command-handoffs.md` § Latest Review; `w3-fu-chains.md`
- [ ] T007 Repair malformed handoff YAML and recorded handoff metadata defects — feature detail § Implementation Notes records malformed handoff YAML in several templates and a `plan.md` handoff missing `send`; 2026-12-15 re-measurement finds YAML parse failure in `templates/commands/constitution.md` and `templates/commands/research.md`; `plan.md` now carries `send: true` on both handoffs — evidence `w3-fu-chains.md`
- [X] T008 Decide explicitly whether the legacy `Completed` status should change and resolve the `docs/usage.md` path gap — evidence `.specify/features/001-unify-command-handoffs.md` § Status Tracking / § Future Evolution Suggestions; `.specify/features.md:13`; `docs/usage.md` absent since commit `5152b8b66` — evidence commit `5152b8b66` — 2026-12-28 decision: legacy `Completed` → `Blocked`; docs/usage.md path gap resolved as superseded by `docs/tutorials/quickstart.md` relationship table + `docs/reference/commands/`.
