# Feature Detail: Team Management

**Feature ID**: 027  
**Name**: Team Management  
**Description**: Create, modify, and run multi-agent teams with persistent definitions and indexed summaries.
**Status**: Ready for Review  
**Created**: 2026-07-13  
**Last Updated**: 2026-11-26

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 027（Team Management）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 027（Team Management）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`/speckit.team` routes create, modify, and run to `create-team`, `improve-team`, and `run-team`. Teams persist as `.specify/teams/<slug>/team.md`; creation supports Anchor-driven targets and `focus_target`, while summaries are indexed by team and by `.specify/anchoring/<slug>/summary/`. Ordinary teams execute after a disclosed preview, while continuous loops retain their specific governance gates.

## Latest Review

2026-11-26 clarify binding: requirement `108-team-view-degradation`（索引切片行 108，`Draft`）was bound directly to Feature 027. It hardens the `view` mode's deterministic reader (`scripts/python/team-view.py` + the `view-team` skill) against real-world degraded team definitions — report-name recognition with a closed timestamp grammar and three-way file classification, residue-uncertainty disclosure, binding/goal normalization pointers (guidance only, zero writes), roster-matrix anomaly presentation, a closed degradation-reason → exit-code mapping, and byte-level preservation of healthy output with one engine — so it is a direct follow-up slice of `103-team-view` on the same `/speckit.team` command surface (precedent: 036 / 042 / 103-team-view bind directly to 027). The brief's leading candidate `103-team-view` is a finalized spec number, not a Feature ID (Feature 103 = Technical Debt Governance); the lookup resolved to its parent Feature. Feature status stays `Ready for Review` (no-status-regression gate); the slice advances its own lifecycle independently. Binding record and rationale: `.specify/specs/108-team-view-degradation/requirements.md` § Related Feature / § Clarifications.

2026-11-26 plan for requirement `108-team-view-degradation`: the design set landed — `plan.md`, `research.md`, `data-model.md`, four contracts (35 clauses: program / report-recognition / presentation / view-labels as the live label owner), `quickstart.md`, `feature-ref.md`. The reader gains a closed leading-timestamp grammar (five forms + optional 4-hex segment + `report`/`stage` role word), three-way file classification, latest-by-parsed-timestamp with one normalized value, residue uncertainty mapped to the existing exit 5, and presentation-only repair pointers for binding/goal; healthy outputs stay byte-identical to baseline `54c6efa8c`. No second reader, no schema or report-naming change, `goal-utils.py` zero modification. Gates: `pre-analyze-check --stage plan` decision=pass errors=0 (advisories: `INV-NN` external-clause names + the not-yet-created test paths), `validate-decision-tensions` ok (N/A with per-trigger reasons), `decomposition-check --mode plan` proceed (25 ≤ 120), doc-consistency `not-applicable` (execution class), mirror and per-tool-copy baselines rc 0. Slice row 108 `Draft → Planned`; parent Feature status `Ready for Review` unchanged (no status regression). Design and rationale: `.specify/specs/108-team-view-degradation/plan.md`.

2026-11-26 implement/review for requirement `108-team-view-degradation`: implement closed 29/29 task rows (`tasks.md` 29 `[X]`, 0 `[ ]`, 0 `[~]`) and the review stage derived `verification.md` from `test-evidence/verification-input.md` (SC-001…SC-008 all `pass`, final path 4/4 `pass`; smoke exit 0 / 37 passed; targeted set 149 passed / 0 new failure names against the 221-name implement-entry baseline). Four-segment review + ARC: process `pass` (0 P0 / 3 P1 / 5 P2), artifact `pass` (0 P0/P1, 4 P2), implementation `pass` (1 P2), code `not-evaluated` (`gate=allow`, 0 blocking / 0 important); ARC `accept`, comparison `agree`; `Implemented → Ready for Review` allowed — slice row 108 reads `Ready for Review`, parent Feature status stays `Ready for Review`. Reports: `.specify/specs/108-team-view-degradation/review.md` and `code-review.md`.

2026-11-24 tasks for requirement `103-team-view`: the task list landed — 44 rows (`T001`…`T044`) organized by US1/US2 (P1), US3 (P2) and US4 (P3), with a shared fixture module as the only Foundational blocker. Tests Mode is ON under Principle IV; the 38 contract clauses are guarded by three pinning test files plus a fixture module, and every FR-001…FR-021 is quoted by at least one task row. Gates: `validate-tasks.py` PASS (0 error / 0 warning), `pre-analyze-check --stage tasks` decision=pass (errors=0; advisories are the not-yet-created delivery paths and INV external namespaces), `decomposition-check --mode tasks` proceed (44 ≤ 160). One plan-surface completion is recorded as a minor reference repair: the delivery surface gained `shared/definitions/probe-definitions.md` (+ mirror) because contract C-22's compiled `## Wrap-up` makes a `skill:view-team` probe object mandatory for `probes --reconcile`. Feature status stays `Implemented` (no-status-regression); the stage is docs-only, so no test run.

2026-11-24 plan for requirement `103-team-view`: the design set landed — `plan.md`, `research.md`, `data-model.md`, three contracts (38 clauses), `quickstart.md`, `feature-ref.md`. The plan adds the fourth, read-only mode `view` through a new `view-team` skill and the deterministic program `scripts/python/team-view.py`; it changes no engine action (`goal-utils.py` stays untouched) and keeps create / modify / run semantics byte-equivalent. Gates: `pre-analyze-check --stage plan` decision=pass (errors=0), `validate-decision-tensions` ok, plan integrity (one heading, Requirement → Feature stamp, zero placeholders). Feature status stays `Implemented` under the no-status-regression gate; the spec advances its own lifecycle independently.

2026-11-24 clarify binding: requirement `103-team-view` was bound directly to Feature 027. It adds a read-only fourth mode (`view`) to the same `/speckit.team` command surface and team archive layer — the same relation 036 (team summary) and 042 (goal-based create) already have to this Feature. Feature status stays `Implemented` under the no-status-regression gate; the new spec advances its own lifecycle independently. Binding record and rationale: `.specify/specs/103-team-view/requirements.md` § Related Feature / § Clarifications.

2026-11-22 implementation audit: `run-team` now owns run orchestration, the old file-per-team layout and universal explicit-confirmation description are stale, and the summary index follows the current Anchor layout. The historical planning and implementation records below remain dated evidence.

Historical review — planning completed for requirement `036-team-summary` via `/speckit.plan` (2026-08-04). Requirement advances Draft→Planned; Feature 027 stays `Implemented` per the no-status-regression gate.

**Phase 0 was execution-verified, not asserted.** The `summarize-project` script chain was run against a form derived from the real `cws-workspace-cluster` team: `validate → project-db --load → --check → progress-engine` all exit 0, with `status: ready` and `missing_required: []`. This proves the mechanism's central feasibility claim — the invoked skill's R-tier (project name, baseline date, and at least one of work-items/milestones non-empty) is satisfiable from tracked team artifacts alone, with zero manual form entry. The same run produced four further findings: the DDL rejects identifiers containing spaces or non-ASCII characters with exit 3 (so derived identities must be hashed, not titled); the engine itself returns `progress_pct = null` rather than 0 when there is no countable basis; absent schedule material suppresses the Gantt chart upstream; and `coverage` is null unless the form supplies it — which would fail the CG-COVERAGE gate on every run that draws a work-breakdown diagram, a requirement with no corresponding FR and now carried in `research.md` § O.

**Three design decisions.** (1) Cumulative state is authoritative in a new tracked per-team ledger `items.jsonl`, not in the derived SQLite database — so `--load` rebuild stays idempotent and a summary is reproducible from tracked artifacts alone. (2) A new ledger file is justified because `STATE.md` has no machine-parseable schema (measured: the two continuous teams use entirely different section shapes — prose vs status buckets), `run-log.jsonl` carries only per-cycle aggregate counts and exists only for continuous teams, and sub-agent result manifests live in git-ignored paths that provenance rules forbid. (3) FR-029's presentation-level aggregation maps onto the invoked skill's existing `coverage.granularity_truncated` field, keeping breakdown-diagram nodes within the upstream threshold of 15 without any change to that skill.

**Constitution v1.9.0**: 12 Pass, 1 Partial. Principle IX (Framework Scope Discipline) is Partial and justified in Complexity Tracking — the plan adds one generator script and one per-team data file, both compelled by FR-008/FR-026 and each with the simpler alternative rejected on measured evidence.

**Carried forward to `/speckit.tasks`**: the `coverage`-always-emitted requirement has no FR and needs its own task; and no `serial` or `parallel` team exists in-repo (the four existing teams are 2 continuous + 2 iteration), so SC-001's four-pattern coverage needs fixture teams.

**Scope revision — dual index (2026-08-04, after plan.md and tasks.md existed).** The user directed that summary output also land in `.specify/project/goal/<goal-slug>/`, making `.specify/teams/` indexed by team and `.specify/project/goal/` indexed by goal. Handled under the Scope Revision Protocol: requirements.md amended in place with the directive recorded verbatim, downstream artifacts regenerated by hand, residual-reference sweep run, checklist re-validated. Three decisions: **1 goal : N teams** (the goal directory aggregates every team declaring the same `goal_slug`, so a goal outlives team rebuilds and renames); **explicit `goal_slug` in `team.md` frontmatter** (chosen over text derivation because FR-019 permits deliberate goal edits, which would otherwise orphan directories — same explicit-over-derived reasoning already applied to work-item identity); **goal side holds the sole complete summary** while the team side keeps run info only (satisfies the invoked skill's self-containment red line without doubling chart rendering).

One further finding came from executing the aggregation rather than reasoning about it: two teams' independently issued `TI-0001` values **collide** on load, because `entity_ids` is a global namespace enforced by primary key — measured exit 3 with `item_id='TI-0001' 在本实体内重复`. Team-prefixed identifiers (`team-a.TI-0001`) were then measured to load cleanly. So the aggregation layer must namespace identifiers by team, and that prefix conveniently carries the per-team attribution FR-033 requires. Designing from the intuition "per-team IDs are unique enough" would have blocked every multi-team goal.

Artifact deltas: requirements.md 29→36 FR, 12→15 SC, 5→6 user stories, `[[STR-006]]` added, `[[STR-001]]` repointed; research.md gained E-7 and D-7; plan.md re-checked the 13 principles (still 12 Pass / 1 Partial, with II/VIII/IX evidence restated rather than carried over); data-model.md gained goal identity and aggregation semantics; three of four contracts amended; tasks.md 101→120 with a new US6 phase.

### Implementation Review — 036-team-summary

Implemented via `/speckit.implement` (2026-08-04). **119/120 tasks closed, 1 deferred.** Nine phases: Setup, Foundational, then US1–US6 and Polish.

**Delivered.** A goal-indexed summary layer over the team domain: `skills/internal/create-team/references/summary-mapping.md` as the FR-001 mapping single source of truth; `skills/internal/create-team/scripts/build-summary-input.py` as the deterministic form generator (`--goal`/`--team`, exit 0/2/3/4); a tracked append-only `items.jsonl` ledger per team; `goal_slug` + `config.summary` in the persisted team schema; a `Summary Refresh (all patterns)` section with per-pattern trigger boundaries, the budget→cadence→material gate order, the four-value status line and first-activation disclosure; confirmation-gate cost disclosure across all five per-tool command copies; `config.summary` in the three shipped presets; `improve-team` gained the tuning surface; `docs/reference/commands/team.md` documents the mechanism.

**Evidence.** 201 new tests (5 contract files, 5 integration files) all green, with **zero new failures vs the recorded baseline** at every phase boundary (39 → 39 by name; passes 1108 → 1309). All four real teams produce a validated form from tracked artifacts alone (`status=ready`, `missing_required=0`) where the baseline was 0/4. A real byte-invariance audit fingerprinted 776 files across the five protected groups with 0 changed. Three consecutive real refreshes byte-identical. Real WBS render produced SVG+PNG with 12 depth≥2 nodes, inside the CG-6 threshold of 15. All 8 Completion Gate items re-validated against the tree rather than trusted from task state.

**Findings that only execution produced.** (1) Two teams' independently issued `TI-0001` collide on `entity_ids`' global primary key — measured exit 3 — so the aggregation layer must namespace identifiers by team; the prefix then doubles as FR-033 attribution. (2) The continuous team's run reports do **not** follow the documented Report contract: they are `# Cycle Report` with `**UTC**:` and no `Outcome`, which broke the first integration run. Per FR-025 history is parsed as-is, so the backfill handles both shapes and falls back to the mandated filename timestamp, reporting the non-conforming shape as a material gap. The contract and practice disagree in this repository — worth reconciling separately. (3) The `/speckit.implement` command's own documented gate-check invocation is broken: `gate-check.py` derives `REPO_ROOT` via `parents[2]`, which resolves to `.specify/` for the mirrored copy, so the documented path always exits 3.

**Deferred.** T049 needs a live `/speckit.team run` at the report-only budget tier; the preview→confirm gate deliberately puts that in the user's hands. The gate logic itself is landed and pinned by 48 trigger assertions, so SC-006 is `partial`. SC-010 is `partial` for the same reason on its human-reader half; its programmatic half (zero internal identifiers) passes.

### Implementation Review — 026-agent-team-management

Implementation completed for requirement `026-agent-team-management` via `/speckit.implement`. All 33 tasks closed (`[X]`, zero open/deferred). `/speckit.team` (create/modify/run) added; `organize-agents` renamed to `create-team` and `improve-team` created; Conceptual Model extracted to the team domain; multi-agent templates relocated; single-agent skills purified; per-tool command copies + `.specify/instructions.md` refreshed. Pre-Status-Flip Gate passed (0 open tasks, verification.md records pass for SC-001…SC-007). Feature-027 guard suite green (79 passed); baseline `organize-agents` active-tree references reduced 42 → 0. Pre-existing, unrelated contract failures (handoff-chain, skill-home-workdir, agent-env-config, agent-specific-config) confirmed identical on a clean HEAD checkout — no regression introduced.

### Planning Review — 026-agent-team-management

Planning completed for requirement `026-agent-team-management`. Clarifications resolved (feature bind 027; triad + team-supervisor move to team domain; team domain owns execution). Plan, data-model, four contracts (command, create-team, improve-team, migration), and quickstart generated. Constitution Check: all 7 principles pass.

## Key Changes

1. Route `/speckit.team` create, modify, and run intents to `create-team`, `improve-team`, and `run-team`.
2. Persist each team as `.specify/teams/<slug>/team.md` and support Anchor-driven creation with `focus_target`.
3. Render static and dynamic team structures before ordinary team execution; keep continuous-loop governance explicit.
4. Maintain team and `.specify/anchoring/<slug>/summary/` indexes through deterministic summary-input generation.
5. Keep multi-agent concepts and orchestration templates in the team domain, separate from single-agent authoring.
6. Preserve the dated implementation history below without treating its old paths and confirmation semantics as current.

## Implementation Notes

- Current sources: `templates/commands/team.md`, `skills/internal/create-team/`, `skills/internal/improve-team/`, and `skills/internal/run-team/`.
- `create-team` authors team definitions; `run-team` owns preflight, disclosed preview, dispatch, cadence reporting, and run reports.
- Ordinary team execution follows the current reversible-action governance; continuous loops retain their own approval and operating constraints.
- Feature 019 remains single-agent scoped, while Feature 101 owns the current Anchor terminology and archive layout.

## Future Evolution Suggestions

- Team versioning and templated team presets (e.g., a canned "SDD delivery team").
- Team run history/observability under `.specify/teams/` for improve-team evidence. — **now specified by `036-team-summary`** (Draft): the team treats itself as a project and periodically drives `summarize-project` to emit a cumulative status summary.
- Composable teams (a team member that is itself a sub-team).

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/027-team-management.md

## Status Tracking

- **Draft**: Requirement specified and clarified (026-agent-team-management).
- **Planned**: plan.md, data-model.md, contracts/, and quickstart.md exist; Constitution Check has no unjustified Fail rows.
- **Implemented**: tasks.md has zero open `[ ]` rows and verification.md records a status row per Success Criterion.
- **Ready for Review**: deferred tasks resolved/waived; review evidence produced. (current — 108-team-view-degradation slice: `review.md` + `code-review.md` on disk; process/artifact/implementation `pass`, code `not-evaluated` with gate `allow`; ARC `accept`, final_path pass 4; 29/29 tasks closed; prior extension slice 103-team-view had `review.md` + `code-review.md`, P0=0, code gate `allow`, closure `baseline:1 closure:1 reruns:1`, 0 new name-level failures)

## Latest Review

2026-11-24 — `103-team-view` (fourth `/speckit.team` mode `view`) four-segment review. Process P0=0; code segment `gate=allow` with one `important` item (declared `--spec-dir` was silently ignored) agreed and repaired (`6b7e81574`); artifact P1 (FR-018 had zero citing task rows) repaired in the same round; implementation segment scope/regression clean; acceptance reality check `agree` (`final_path`: 2 pass / 0 non-pass). Three process P1s (F1 requirements-template mandatory section gap, F2 `pre-analyze-check` citation insensitivity, F3 plan-template missing new-unit registration row) are carried as framework-improvement items for the maintainers, not blockers. Closure test budget: `baseline:1 closure:1 reruns=1` (222-name entry baseline; `final-failed-r3.txt` = 0 new / 1 fixed).
- **Completed**: final acceptance.

## Related Specifications/Requirements

- Team Summary Specification: `.specify/specs/036-team-summary/requirements.md`
- Team View Specification: `.specify/specs/103-team-view/requirements.md`（2026-11-24 `/speckit.clarify` 直接绑定：`/speckit.team` 第四模式 `view`，只读呈现团队结构与状态；027 状态不回退）
- Team View Degradation Specification: `.specify/specs/108-team-view-degradation/requirements.md`（2026-11-26 `/speckit.clarify` 直接绑定：`view` 读取侧的降级诚实化，`103-team-view` 的后续切片；027 状态不回退）
- Anchor-Driven Creation Specification: `.specify/specs/042-goal-team-creation/requirements.md`
- Run Decomposition: `.specify/features/057-decompose-command-skills.md`
- Anchor / Goal Successor: `.specify/features/101-anchor-goal-realignment.md`
- Implementation: `templates/commands/team.md`, `skills/internal/run-team/SKILL.md`, `skills/internal/create-team/scripts/build-summary-input.py`
