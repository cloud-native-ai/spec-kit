# Implementation Plan: Unify Command Handoffs (Feature 001)

**Branch**: `001-unify-command-handoffs` | **Backfilled**: 2026-12-15 | **Spec**: [requirements.md](requirements.md)
**Input**: Specification from `.specify/specs/001-unify-command-handoffs/requirements.md`

> **Backfill disclosure (2026-12-15)**: this plan.md replaces an unfilled template skeleton that was committed as-is in `120f5e2d1` (`# Implementation Plan: [SPEC]` with placeholder fields). It was reconstructed by the five-layer-alignment W3 follow-up batch `w3-fu-chains` (finding D3-F005, user adjudication Option 1) from recorded evidence only: the requirements, the feature detail and its 2026-11-22 audit, the implementation commits, and a dated 2026-12-15 re-measurement captured in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md`. It invents no design decision or verdict.

## Summary

Declare command prerequisites and next steps through template handoffs: add structured handoff metadata and `## Handoffs` body sections to `templates/commands/*.md`, propagate them to generated per-tool command copies, and document the command relationship graph in the usage/quickstart documentation.

Evidence: `.specify/features/001-unify-command-handoffs.md` § Overview / § Key Changes; `.specify/specs/001-unify-command-handoffs/requirements.md` FR-001–FR-006. The original implementation commit is `546c16e86` (`unify commands handoffs`), which changed `docs/usage.md` and 13 files under `templates/commands/` (analyze, checklist, clarify, constitution, feature, implement, instructions, plan, requirements, research, review, skills, tasks).

## Technical Context

- **Primary surfaces**: `templates/commands/*.md` (command template frontmatter `handoffs` and `## Handoffs` body) and `docs/tutorials/quickstart.md` (current home of the command relationship table; the requirements' `docs/usage.md` was removed in commit `5152b8b66`), plus generated host command directories. Evidence: `.specify/features/001-unify-command-handoffs.md` § Implementation Notes; `requirements.md` FR-001–FR-004; `git log --diff-filter=D -- docs/usage.md` (`5152b8b66`).
- **Recorded coverage audit (2026-11-22)**: 30 of 32 command templates carry a `## Handoffs` body (`measure.md`, `status.md` do not); 21 have frontmatter `handoffs`; the quickstart relationship table covers 15 of 32 commands. Evidence: `.specify/features/001-unify-command-handoffs.md` § Latest Review; `.specify/features.md:13`.
- **Dated 2026-12-15 re-measurement (current tree)**: 33 templates under `templates/commands/*.md`; 30 carry `## Handoffs` (missing `decide.md`, `measure.md`, `status.md`); 21 carry a raw `handoffs:` frontmatter key; quickstart relationship table has 15 command rows; zero `## Follow Up` headings remain; `yaml.safe_load` fails on frontmatter for `constitution.md` and `research.md`; `plan.md` now carries `send: true` on both handoffs. Recorded in `w3-fu-chains.md`.
- **Constraints**: scope is documentation/template guidance and consistency, not changing command behavior. Evidence: `requirements.md` § Assumptions.

## Constitution Check

No contemporaneous Constitution Check record exists (the feature predates this backfill; its original plan.md was an unfilled template skeleton). No per-principle verdict is fabricated. Recorded audit status: partial coverage awaiting an explicit status decision (`.specify/features/001-unify-command-handoffs.md` § Latest Review / § Status Tracking; `.specify/features.md:13`).

**Gates Status**: not recorded contemporaneously (backfill does not invent a verdict).

## Project Structure

### Documentation (this spec)

```text
.specify/specs/001-unify-command-handoffs/
├── requirements.md          # recorded 2026-02-03 (updated 2026-11-22)
├── checklists/requirements.md
├── plan.md                  # backfilled 2026-12-15 (this file; replaces template skeleton)
├── tasks.md                 # backfilled 2026-12-15
└── verification.md          # backfilled 2026-12-15
```

### Delivered / target surfaces

- `templates/commands/*.md` — frontmatter `handoffs` and `## Handoffs` body sections.
- `docs/tutorials/quickstart.md` — `### Command Prerequisites & Next Steps` relationship table (current location; `docs/usage.md` absent since `5152b8b66`).
- Generated host command directories (`.claude/commands/`, `.github/prompts/`, `.opencode/command/`, `.qoder/commands/`, …) — inherit the template structure.

Evidence: `.specify/features/001-unify-command-handoffs.md` § Implementation Notes / § Key Changes; commit `546c16e86`.

## Execution Premises

Owner pointer for this table's shape and value domains: `.specify/shared/workflow/acceptance-hardening.md` § Execution Premises.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | Recorded 2026-11-22 audit measured body 30/32, frontmatter 21/32, quickstart 15/32 and retained legacy `Completed` pending an explicit status decision | `.specify/features/001-unify-command-handoffs.md` § Latest Review / § Status Tracking; `.specify/features.md:13` | verified | — |
| EP-002 | Current tree 2026-12-15 re-measurement: 33 templates, body 30/33 (missing `decide.md`, `measure.md`, `status.md`), raw frontmatter `handoffs:` 21/33, quickstart relationship rows 15, `## Follow Up` headings 0, YAML parse failures in `constitution.md` and `research.md`; `docs/usage.md` absent | measurement method and output captured in `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-fu-chains.md` | verified | — |

## Inherited Blockers

Dependency set: none (no dependency artifacts are recorded in `.specify/features/001-unify-command-handoffs.md` or `requirements.md`).

## Complexity Tracking

N/A — no recorded Constitution Check exists to carry a violation.
