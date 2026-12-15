# Feature Detail: Goal Registry

**Feature ID**: 041  
**Name**: Goal Registry  
**Description**: Original Goal registry, Targets, team bindings, and indexed summaries; its current successor is the Anchor model delivered by Features 094 and 101.
**Status**: Implemented  
**Created**: 2026-08-05  
**Last Updated**: 2026-11-22 (implementation audit: current Anchor successor and two implementation residuals recorded)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 041（Goal Registry）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 041（Goal Registry）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Today **goal is not an object, it is a field**. It exists only as a team attribute, and the same goal is written in several places at once: every team's `team.md` carries the same objective twice (frontmatter `goal:` and the `## Goal` body — measured: all 4 existing teams do this, so 4 goals are stored as 8 copies), while 12+ files in the team domain (presets, agent templates, `create-team/references/goal.md`, `references/optimization-goals.md`, `improve-team/references/goal-editing.md`) each discuss how to write and change a goal.

Requirement 036 introduced `goal_slug` as the join key for "the same goal" and aggregates team summaries by it — but **the goal being joined has no definition file**. When several teams share a goal, whose wording is authoritative can only be decided by a human; goal drift has no authoritative version to compare against; and no consumer outside the team domain can point at a stable project-level object.

This Feature archives the goal **definition** (narrative + verifiable success criteria + lifecycle state) as an authored source of truth, and makes the derived summary its output counterpart inside the same directory.

## Latest Review

2026-11-22 implementation audit: the original Goal archive, Targets, team binding, and summary behavior now have their current successor in `/speckit.anchor`, `anchor_slug`, and the `.specify/anchoring/<slug>/summary/` layout delivered by Features 094 and 101. `Implemented` remains the historical lifecycle status. Two current implementation conflicts are recorded rather than silently repaired: create still permits zero success criteria although the Anchor definition requires at least one, and create does not write the declared binding record. Their owner is the 101/094 implementation flow.

Historical review — not yet reviewed at the original registration. Registered as Draft during `/speckit.clarify` for requirement 037 (2026-08-05), which resolved four decisions: new Feature (rather than binding into 027 Team Management), `/speckit.goal` as the sole authoring entry, host-CLI integration out of scope, and the `goal.md` + `summary/` in-directory layout. A second clarify pass the same day conformed the spec to `shared/definitions/goal-definitions.md` (the read-only concept authority): of 17 concept points, 8 already matched, 3 conflicted (four-state lifecycle, five-part composition, "different layers" wording implying a hierarchy the definitions deny) and 6 were missing (outcome-not-tasklist, per-goal singularity, unrestricted object, measured-by-degree, disjoint criteria authority, no structural link). A third pass added **multi-team coordination** (US5, FR-033…FR-042): the goal level now records a derived roster of participating teams and detects scope overlap between them, lifting the existing intra-team Territory Division discipline one level up. Needs `/speckit.plan` to settle: the definition file schema, the progress representation implied by measured-by-degree, the team-level `territory` field shape (path plus typed non-path entries) and its path-normalization rules, the two-level territory consistency check, the migration mechanics for 036's 37 referencing files, the Principle IX justification for the new command surface, and whether the coordination group is its own phase or its own requirement slice given the spec now carries 42 FR.

**038-goal-target planned (2026-08-11)**: the Target decomposition extension — a run-assignable scope-slice sub-concept under Goal — passed `/speckit.plan` with Constitution 13/13 Pass (no Complexity Tracking entries). Design artifacts: `plan.md` + `data-model.md` + 3 contracts (targets-engine / run-target-assignment / target-ref-ledger) + `quickstart.md` + `feature-ref.md` under `.specify/specs/038-goal-target/`. It extends this Feature's implemented surface in place (goal-utils `targets` action group, `/speckit.team` run `--target` parameter, `items.jsonl` optional `target_ref` + slice-axis rollup) with zero new commands, skills, or script files; the binding axis (team ↔ Goal, static) and all GI invariants are preserved. Status stays `Implemented` for the 037 surface; the 038 slice advances through tasks → implement.

**038-goal-target implemented (2026-08-12)**: all 32 tasks closed — goal-utils gained the `targets` action group plus the `## Targets` data layer (render/parse/validate, identity issuance max+1 without reuse, four legal transitions) and a read-only `preview_target_check` (dangling/terminal/cross-goal/goal-terminal verdicts, review bifurcation, no terminal-execution bypass); `/speckit.team` run mode carries `--target` with five-step preview validation, gate disclosure, and a `**Target 指派**` report field; `build-summary-input.py` folds optional `target_ref` into a slice-axis `targets:` block (invalid refs degraded + declared, pending_approval on both sides, no achieved derivation) and done Targets join milestones via a `goal-target:` source marker — summarize-project code/DDL untouched. Baseline-regression clean (name-level diff empty after residue attribution); `sync-mirrors --check` exit 0. Per the extension slice rule, status is re-asserted `Implemented` (no regression to Planned).

**create-interview Targets extension (2026-08-26)**: direct implementation continuing 037/038 — the `/speckit.goal` create interview now collects **Targets as a fourth, optional item** (zero is legal; Target stays an annex, never a fourth composition part). Execution order is definition-first: `create` lands the goal, then each user-stated slice is dry-run checked (`targets <slug> --check`) and authorized (`targets <slug> --add`) through the existing engine action group — the `## Targets` section remains engine-rendered only, and a rejected statement is a verdict that never rolls back the created goal. Surface: `templates/commands/goal.md` (+4 contract tests in `test_goal_command_surface.py`), 4 per-tool copies regenerated via `regen-command-copies.py`, `docs/reference/commands/goal.md`. Engine code unchanged; full-suite regression clean against the long-term pre-existing failure set.

**101-anchor-goal-realignment (2026-11-12, successor registered)**: the project-level Goal concept this Feature established is renamed **Anchor** by a separate Feature, **101 Anchor / Goal Realignment** (`.specify/features/101-anchor-goal-realignment.md`). 101 is a semantic inversion, not an increment of this Feature — `/speckit.anchor` takes over the seven modes and `.specify/anchoring/<slug>/anchor.md`, while `/speckit.goal` is repurposed for a new action-level Goal concept. This Feature keeps its `Implemented` status and its dated records unchanged; the live successor surface is 101's spec.

## Key Changes (planned)

1. **Definition archive** at `.specify/goal/<goal-slug>/goal.md`: composed of exactly three parts — objective narrative, zero-or-more verifiable success criteria, and lifecycle state (`active` / `achieved` / `abandoned`). Identity is carried by the directory name; timestamps are change-history metadata, not a fourth part. Authored, never rewritten by a derived flow. The goal's object is unrestricted — it may target the framework itself, codebase-wide convention convergence, or runtime outcomes, not just what this project's code implements.
2. **Team reference instead of copy**: a team declares `goal_slug` and resolves narrative + criteria from the definition; N teams sharing a slug resolve to one file. Broken references are reported, never silently degraded to an empty goal. Legacy teams with only an inline goal keep working with zero edits.
3. **Consumer integration**: 036's summary mechanism sources project narrative and milestones from the definition, replacing "take it from whichever team's `## Goal` body"; falls back to existing behavior when no definition exists.
4. **Single goal index**: 036's delivery directory moves from `.specify/project/goal/<goal-slug>/` into `.specify/goal/<goal-slug>/summary/` (37 measured referencing files), so the project has exactly one goal-indexed directory and `.specify/project/` holds no goal artifacts.
5. **`/speckit.goal`** as the sole entry for create / modify / view / migrate, delivered through the standard mirror model.
6. **Multi-team coordination** (N teams : 1 goal): a **derived** roster of participating teams in `summary/` (team slug, declared scope, explicit-vs-inferred identity, whether it is currently advancing); a new **team-level `territory`** declaration reusing the existing Write Scope / Read Scope / Forbidden vocabulary, covering all four collaboration patterns and carrying both path-shaped entries (normalized before intersecting) and typed non-path entries; overlap detection riding 036's existing goal summary refresh; the member-level *zero write overlap* invariant lifted to team level with read overlap still allowed; and a coordination round that only **detects and proposes** a re-division — a human ratifies, and the ratified division is written back into each `team.md`, never into the goal directory.

## Implementation Notes

- Reuse `goal_slug` and its grammar exactly as 036 established it (first char alphanumeric, rest `[A-Za-z0-9_.-]`, safe path segment, constrained by the invoked skill's DDL) — a second identity mechanism would immediately create a handover problem between the two.
- The `goal.md` + `summary/` split turns 036's write-set discipline from a deny-list ("everything except the definition") into a single-subtree allow-list, which is what makes "zero writes to the definition" mechanically checkable.
- `--goal` is already taken by two scripts with different meanings (`build-summary-input.py --goal` = goal identity to aggregate; `match-team-preset.py --goal` = objective text) — any new option must avoid that name.
- Coordination **lifts** the existing discipline rather than inventing a parallel one: `skills/internal/create-team/SKILL.md` → Territory Division already defines Write Scope / Read Scope / Forbidden with a zero-write-overlap invariant, a Forbidden Write List for shared files, and optional `isolation: worktree` for physical separation. A new *team-level* field is nonetheless unavoidable — territory exists only at member level in the **parallel** pattern, so a union of member territories would cover one of four patterns. Non-path entries must be first-class because FR-029 makes the goal's object unrestricted, so a team's coverage is not always file-shaped.
- Path-shaped scopes MUST be normalized before intersecting. This repo has already been bitten by the opposite: a `{a,b,c}` brace path slipped through an existence check untouched. Glob vs explicit enumeration, relative vs canonical, and brace vs expanded forms all have to converge before any overlap verdict is issued — and "no overlap" must stay distinguishable from "undecidable".
- The migration is the largest risk surface: 5 per-tool command copies, skills and their mirrors, the generator script, a Tool record, and 036's own spec and 10 test files. Keep 036's assertions intact (paths updated only) and drive the fan-out with `sync-mirrors.py`, never manual dual-writes.
- Host-CLI `/goal` integration is deliberately excluded: official docs verification (`https://docs.qoder.com/cli/goal.md`) shows `/goal set <description> [--turns <n>]` accepts inline text only, with no file or identity option, so the originally requested "specify the goal via its description file" cannot be honored on the CLI side.

## Future Evolution Suggestions

- Consumer adapter that renders an archived definition into a host CLI's goal mechanism (the deferred integration) — one requirement per CLI whose contract is verifiable against official docs.
- Goal-level reader view answering "which goals are active, and how far along" across all teams.
- Relate goals to the Feature Index and requirement slices without merging the three layers.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/041-goal-registry.md
- Concept authority (read-only for this Feature): shared/definitions/goal-definitions.md (mirrored to .specify/shared/definitions/) — defines the Goal concept, its boundary against Requirement, criteria authority, singularity, and the Goal–Team binding; this Feature owns the file layout inside `<goal-slug>/`, which that document explicitly delegates.
- Bound requirement: .specify/specs/037-goal-registry/requirements.md
- Upstream aggregation mechanism (Feature 027 / requirement 036): .specify/specs/036-team-summary/requirements.md, skills/internal/create-team/references/summary-mapping.md
- Generator to migrate: skills/internal/create-team/scripts/build-summary-input.py

## Status Tracking

- **Draft**: Feature row first added to `.specify/memory/features.md`.
- **Planned**: `plan.md` (and any design artifacts) exist for the bound spec; Constitution Check has no unjustified Fail rows.
- **Implemented**: `tasks.md` has zero `[ ]` rows AND `verification.md` records a pass/deferred status for every Success Criterion. *(current state — 72/72 tasks `[X]`, 0 deferred; verification.md: 17 SC pass / 1 partial (SC-016) / 0 fail; full suite 1480 passed, zero new failures vs baseline)*
- **Ready for Review**: All deferred tasks resolved/waived and review evidence produced.
- **Completed**: Final acceptance / merged.

## Related Specifications/Requirements

- .specify/specs/037-goal-registry/requirements.md — Goal as a project-level first-class concept (Draft; clarified 2026-08-05).
- .specify/specs/038-goal-target/requirements.md — Target decomposition: run-assignable scope slices under Goal (Planned 2026-08-11; extends this Feature's implemented surface in place).
- Cross-reference: Feature 027 (Team Management) owns the team side of the binding; requirement 036 established the `goal_slug` aggregation semantics this Feature supplies the definition source for.

## Successor Note — 2026-11-12 (Feature 101)

Successor: **Feature 101 — Anchor / Goal Realignment** (`.specify/features/101-anchor-goal-realignment.md`; spec `.specify/specs/101-anchor-goal-realignment/`). One-way back reference; this Feature's status and every dated record above are unchanged.

- The project-level, long-horizon concept this Feature registered under the name "Goal" now belongs to **Anchor**, owned by `shared/definitions/anchor-definitions.md`, and is authored through `/speckit.anchor`. The retired sense survives here only as the delivery record of the pre-inversion model.
- The definition file in the archive is renamed by 101 (`goal.md` → `anchor.md`); the team binding field `goal_slug` becomes `anchor_slug`. Feature 101's spec and the two definition pages it names are the owners of those rules; this note restates none of them.
