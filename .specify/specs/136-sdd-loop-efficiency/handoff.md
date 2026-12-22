---
contract: handoff/v1
state: active
goal_slug: 136-sdd-loop-efficiency
team_slug: 136-sdd-loop-efficiency
created: 2026-12-23
updated: 2026-12-23
supersedes: null
---

## Status

State: read from the frontmatter `state` field — `active` → `fulfilled` or `active` → `abandoned`; a terminal handoff is retained, never deleted (C-55).
This contract hands the construction of the referenced task ranges to the referenced crew; design authority stays on the spec side (C-64).

## Goal

Cite by `goal_slug` only: 136-sdd-loop-efficiency.

## Targets

None.

## Task Reference

T001–T047 (id range) as defined in `.specify/specs/136-sdd-loop-efficiency/tasks.md`.

## Territory

The paths the crew may write (expanded into the bound team's `territory.write`, C-61):

- write: `.specify/specs/136-sdd-loop-efficiency/notes/**`
- write: `.specify/specs/136-sdd-loop-efficiency/writeback/**`
- write: `.specify/specs/136-sdd-loop-efficiency/test-evidence/**`
- write: `.specify/specs/136-sdd-loop-efficiency/coverage-baseline.txt`
- write: `.specify/specs/136-sdd-loop-efficiency/baseline-failed.txt`
- write: `.specify/session/**`
- write: `.specify/feedback/**`
- write: `.specify/exec-quant/**`
- write: `.specify/retention/**`
- write: `skills/**`
- write: `agents/**`
- write: `tests/**`
- write: `docs/reference/**`
- write: `.specify/skills/**`
- write: `.specify/agents/templates/**`
- write: `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`

The following MUST stay forbidden to every seat that carries the expansion (C-62): `requirements.md`, `tasks.md`, `verification.md`, `handoff.md`; plus `plan.md`, `data-model.md`, `contracts/**`, `quickstart.md`, `research.md`, `feature-ref.md`, `checkpoints/**`, `checklists/**`, `journal.md`, `.specify/anchoring/**`, `.specify/teams/**`, `.specify/state/**`, `.specify/features.md`, `.specify/features/136-sdd-loop-efficiency.md`. `verification.md` stays forbidden per C-62 (spec-side write).

## Acceptance Criteria

SC-001…SC-008 from `.specify/specs/136-sdd-loop-efficiency/requirements.md`.

## Writeback

One record per completed task at `.specify/specs/136-sdd-loop-efficiency/writeback/<T-NNN>.yaml` carrying `task`, `outcome`, `run_id`, `evidence`, and `at` (C-65).

## Crew

Cite by `team_slug` only: 136-sdd-loop-efficiency.
