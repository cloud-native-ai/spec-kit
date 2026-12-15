# W3 Anchor Batch Report — D1-F001..F007, D5-F006..F009, D1-F013..F015

- Batch: `w3-anchor` (lane: `/speckit.anchor`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave `W3`)
- Findings: **D1-F001, D1-F002, D1-F003, D1-F004, D1-F005, D1-F006, D1-F007** (anchoring), **D5-F006, D5-F007, D5-F008, D5-F009** (teams anchor-binding, adjudicated migrate), **D1-F013, D1-F014, D1-F015** (anchoring)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: anchor owner-flow executor (subagent, depth 1, single bounded unit); this seat dispatched nothing.
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`

## Status: partial

13 of 14 findings resolved; **D1-F014 is blocked** (genuine two-reading decision, see below). All other acceptance measures pass.

## Per-finding resolution

### D1-F001, D1-F002, D1-F003, D1-F004, D1-F005 — missing canonical `binding:` block on five anchors

Before: `python3 .specify/scripts/python/goal-utils.py binding goal <slug> --json` → exit **2** `binding-missing` for all five (`105-runtime-store-layout`, `106-background-silent-failure`, `107-decision-governance`, `108-team-view-degradation`, `visualization-skill-selection`).

What changed: inserted the canonical binding block via the engine's own canonical writer in-process — `goal-utils.py` `_insert_binding_block(text, RESIDENT_BINDING)` with `RESIDENT_BINDING = {owner: human, owner_id: human, origin: null}` (goal-utils.py:2127, recorded ruling C-112), self-checked against the engine's own `_read_binding_keys` before writing. The insertion is a 4-line frontmatter addition (blank separator line + canonical block); every other byte preserved (`git diff --stat`: 5 files, 20 insertions).

Verification (per slug): `binding goal <slug> --json` → exit **0**, `{owner: human, owner_id: human, origin: null, archive_layer: goal, lifecycle: active}`; `validate <slug> --json` → exit **0**, `{"valid": true, "problems": []}`.

Engine gap recorded: no CLI action accepts an anchor carrying no binding block — `bind` fails `binding-missing` (by design: it overwrites an existing block only), and `backfill-bindings --scope anchor` falls back to the same resident enumeration (`.specify/goals` + `.specify/teams` only; `_resident_definitions` never reads `.specify/anchoring`). Hence the engine's own render helper was invoked in-process; no hand-edit of anchor.md occurred.

### D1-F006 — `visualization-skill-selection` objective + criterion 2 cite absent `.specify/memory/knowledge/...`

- Measured: `.specify/memory/knowledge/visualization-skill-selection.md` absent (`.specify/memory` does not exist at all); live ledger exists at `.specify/knowledge/visualization-skill-selection.md` (8184 bytes).
- Objective: `python3 .specify/scripts/python/goal-utils.py objective visualization-skill-selection --set <new> --json` → exit **0**; path corrected to `.specify/knowledge/visualization-skill-selection.md`; History records `prior value` (full old objective).
- Criteria: `python3 .specify/scripts/python/goal-utils.py criteria visualization-skill-selection --criterion <1..5> --json` → exit **0** (whole set replaced, 5 criteria); criterion 2 now cites `` `.specify/knowledge/visualization-skill-selection.md` ``; History records the full prior criteria set.

### D1-F007 — same anchor criterion 3 claims absent `skills/draw-*/` + six syntax-layer skills

- Measured: `ls -d skills/draw-*` → no matches; `skills/external/draw-diagram` exists with engine layers under `references/types/{d3js,drawio,echarts,excalidraw,mermaid,plantuml}`; runtime copies exist at `.specify/skills/draw-diagram` and `.qoder/skills/draw-diagram`.
- What changed: criterion 3 revised within the same `criteria` call (exit **0**) to canonical `` `skills/external/draw-diagram` `` (engine layers `` `references/types/{d3js,drawio,echarts,excalidraw,mermaid,plantuml}` ``) and sync copies `` `.specify/skills/draw-diagram` `` / `` `.qoder/skills/draw-diagram` ``. History records the prior criteria set.
- Verification: `validate visualization-skill-selection --json` → exit **0**, `valid: true, problems: []`; `binding goal visualization-skill-selection --json` → exit **0** (binding preserved byte-for-byte across the objective/criteria rewrites); stale-path grep over live sections (excluding History) → no match.

### D5-F006, D5-F007, D5-F008, D5-F009 — four unbound legacy teams migrated to Anchors

Before: `run-checks <team> --json` → exit 0, `verdict: no-goal-definition`, `blocked: false` for all four.

Execution — `python3 .specify/scripts/python/goal-utils.py migrate <team-slug> --json` → exit **0** for each:

| team | migrate result | created anchor | team diff |
|------|----------------|----------------|-----------|
| `cws-workspace-cluster` | `{anchor_slug: cws-workspace-cluster, inline_kept: true}` | `.specify/anchoring/cws-workspace-cluster/anchor.md` | `+anchor_slug: cws-workspace-cluster` (1 line, after `goal:` block) |
| `draw-plantuml-optimizer` | `{anchor_slug: draw-plantuml-optimizer, inline_kept: true}` | `.specify/anchoring/draw-plantuml-optimizer/anchor.md` | `+anchor_slug: draw-plantuml-optimizer` |
| `requirement-implement-monitor` | `{anchor_slug: requirement-implement-monitor, inline_kept: true}` | `.specify/anchoring/requirement-implement-monitor/anchor.md` | `+anchor_slug: requirement-implement-monitor` |
| `summarize-project-optimizer` | `{anchor_slug: summarize-project-optimizer, inline_kept: true}` | `.specify/anchoring/summarize-project-optimizer/anchor.md` | `+anchor_slug: summarize-project-optimizer` |

- No `goal_slug` retained; inline `goal:` kept per migrate default (`--drop-inline` not passed, kept is the engine default and the adjudication did not ask to drop it).
- Engine gap observed: `migrate_team` creates the anchor through `create_goal`, which renders frontmatter without a binding block → `binding goal <new-slug> --json` exited **2** `binding-missing` for all four. Applied the same canonical writer (`_insert_binding_block` + `RESIDENT_BINDING`, self-checked via `_read_binding_keys`) to the four new anchors (in-passing correction, disclosed).
- Verification per team (after binding backfill): `binding goal <team> --json` → exit **0**, `owner: human / owner_id: human / origin: null`; `validate <team> --json` → exit **0**, `valid: true, problems: []`; `run-checks <team> --json` → exit **0**, `verdict: ok`, `blocked: false` (`goal-binding: ok`, `goal-terminal: ok`; dangling/target-terminal/cross-goal `not-evaluated` — no `focus_target` declared, so there is no target subject).
- Note (not a blocker): the engine's `migrate` criteria-extraction heuristic derives criteria from the `## Goal` section by keyword/colon-line scanning, yielding imperfect results (cws: one bold-mangled `成功标准` line; draw-plantuml-optimizer / summarize-project-optimizer: one `持续性`/`优化分类` bullet; requirement-implement-monitor: `None provided.`). The objective (the resolved inline goal) is preserved verbatim per FR-015. This is engine-derived behavior of the adjudicated action; anchors were not hand-edited.

### D1-F013 — `draw-two-layer-structure` achieved anchor criterion 2 cites absent `.specify/memory/feedback`

- Measured: `.specify/memory` absent; `.specify/feedback` exists.
- Applied via `python3 .specify/scripts/python/goal-utils.py criteria draw-two-layer-structure --criterion <1..3> --json` → exit **0**; criterion 2 path corrected to `.specify/feedback`; History records the full prior criteria set.
- Verification: `validate draw-two-layer-structure --json` → exit **0**, `valid: true, problems: []`; `binding goal draw-two-layer-structure --json` → exit **0**; criteria section confirms corrected path.

### D1-F014 — `skill-layer-install-separation` criterion 2 hard-codes gate scan `total ≤ 23` — **BLOCKED**

Measurements:
- `python3 .specify/scripts/python/scan-confirmation-gates.py` → exit **0**, `blocking confirmation gates: 30`, `destructive: 22 / governance_kept: 7 / reversible: 1`, printed `violations ...: 0` — **vacuous**: the scanner only populates `violations` when `--baseline` is supplied (`scan()` initializes `violations: []`; summary always prints `len(report["violations"])`).
- `python3 scripts/python/scan-confirmation-gates.py --json` → `by_verdict: {keep_gate: 29, auto_execute: 1}`; the single `reversible` gate is `gate-012` at `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200` (action_class `reversible`, verdict `auto_execute`).
- `python3 .specify/scripts/python/scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json --summary` → exit **2**, `violations (reversible gates still blocking): 1` (baseline delta total `-63`).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_confirmation_gates_sweep.py -q` → **2 failed, 44 passed**: `test_residual_total_within_sc002_target` (cap = `baseline 93 × 25% = 23.25`, live total 30) and `test_no_reversible_gates_remain_blocking` (the `dispatch-recipes.md:200` gate).
- All gate-source files are unmodified vs HEAD (`git status --porcelain -- skills shared templates/commands` intersects the scanner's gate file set in zero files); the failure is pre-existing at HEAD, not caused by this batch.

Why blocked (fast-fail: two reasonable readings / recorded premise falsified):
1. Reading A — `total ≤ 23` is a dated snapshot: rewrite criterion 2 to the authoritative rule wording (`confirmation-gates.md` § 回流约束: no reversible gate in blocking form; `scan-confirmation-gates.py --baseline` exit 0) and route the live gate drift to its owning lane. But the authoritative rule is *currently red* on the live tree (`--baseline` exit 2, 1 violation), so the rewritten criterion would immediately contradict measured state — and it is not this batch's scope to fix `skills/external/sdd-loop-driver/references/dispatch-recipes.md`.
2. Reading B — the number is still authoritative: `tests/contract/test_confirmation_gates_sweep.py::test_residual_total_within_sc002_target` still pins total ≤ 23.25, so the drift is in the live tree (new blocking reversible gate + total 30), not in the criterion; the fix belongs to an owning feature/lane, and the anchor criterion should stay untouched.

Transient edit reverted: a candidate criterion rewrite (to `violations 0 / exit 0`) was applied via `criteria` before the `--baseline` measurement exposed the vacuous reading, then reverted via the engine's `criteria` action back to the original two criteria (exit **0**). Current criterion content equals the pre-batch wording; History carries two 2026-12-15 `criteria changed; prior value` entries recording the transient change and the revert, and `updated` bumped to 2026-12-15. `validate skill-layer-install-separation --json` → exit **0** `valid: true`; `binding goal skill-layer-install-separation --json` → exit **0**.

Options for adjudication (recorded, not self-answered):
- A. Retire the 044 SC-002 target as a dated snapshot: rewrite criterion 2 to the rule-based wording (no reversible blocking gate; `--baseline` rescan exit 0) **and** open/route the live gate drift (`dispatch-recipes.md:200`, total 30) to the owning lane.
- B. Keep the 044 SC-002 target authoritative: leave criterion 2 unchanged; fix the live tree in an owning feature/lane (remove/downgrade the blocking reversible gate at `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200` and bring total ≤ 23), then the criterion holds again.
- C. (not recommended) Bump the numeric snapshot to `total ≤ 30` — masks the failing 044 contract test.
- Reopening condition: an adjudication picks A/B/C; the blocked finding stays on the register with this report path.

### D1-F015 — `session-driven-self-improvement` summary cites retired `skills/self-improvement/SKILL.md`

- Measured: `skills/self-improvement/SKILL.md` absent (`ls` exit 2); actual skill `skills/internal/self-improvement/SKILL.md` exists (16603 bytes).
- What changed: minimal path correction in `.specify/anchoring/session-driven-self-improvement/summary/summary.md:200` — `skills/self-improvement/SKILL.md` → `skills/internal/self-improvement/SKILL.md` (one replacement; no regeneration — the summary is a dated terminal record, and no generator re-run was in scope).
- Verification: grep over `.specify/anchoring/session-driven-self-improvement/` for `skills/self-improvement/SKILL.md` → 0 matches; new path occurrences in summary.md = 1; `git diff` shows one-line change.

## Tests (targeted via the runner, full suite not run)

- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_anchor_definitions.py tests/contract/test_binding_model.py tests/contract/test_goal_migration.py tests/contract/test_goal_definition.py -q` → **3 failed, 66 passed, 1 skipped**; all 3 are listed pre-existing baseline failures (`test_anchor_definitions::test_live_anchor_store_holds_exactly_the_declared_slugs`, `test_binding_model::test_the_three_management_skills_cite_owners_and_restate_no_arguments`, `test_goal_migration::test_no_live_face_file_retains_the_old_path`).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_criterion_subject.py tests/contract/test_skill_layer_visibility_guards.py tests/contract/test_no_retired_draw_skill_refs.py -q` → **3 failed, 24 passed**; 2 are listed baseline (`test_c19_the_gate_budget_survives_the_new_section`, `test_no_live_surface_names_a_retired_draw_skill`); 1 out-of-scope pre-existing (see anomaly lines).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_confirmation_gates_sweep.py -q` → **2 failed, 44 passed** (see D1-F014).

## Changed paths

- `.specify/anchoring/105-runtime-store-layout/anchor.md` — binding block inserted (engine in-process canonical writer)
- `.specify/anchoring/106-background-silent-failure/anchor.md` — binding block inserted
- `.specify/anchoring/107-decision-governance/anchor.md` — binding block inserted
- `.specify/anchoring/108-team-view-degradation/anchor.md` — binding block inserted
- `.specify/anchoring/visualization-skill-selection/anchor.md` — binding inserted; objective + criteria corrected via engine (D1-F005/F006/F007)
- `.specify/anchoring/cws-workspace-cluster/anchor.md` — created by `migrate`; binding backfilled
- `.specify/anchoring/draw-plantuml-optimizer/anchor.md` — created by `migrate`; binding backfilled
- `.specify/anchoring/requirement-implement-monitor/anchor.md` — created by `migrate`; binding backfilled
- `.specify/anchoring/summarize-project-optimizer/anchor.md` — created by `migrate`; binding backfilled
- `.specify/teams/cws-workspace-cluster/team.md` — `anchor_slug` added by `migrate`
- `.specify/teams/draw-plantuml-optimizer/team.md` — `anchor_slug` added by `migrate`
- `.specify/teams/requirement-implement-monitor/team.md` — `anchor_slug` added by `migrate`
- `.specify/teams/summarize-project-optimizer/team.md` — `anchor_slug` added by `migrate`
- `.specify/anchoring/draw-two-layer-structure/anchor.md` — criterion 2 corrected via engine (D1-F013)
- `.specify/anchoring/skill-layer-install-separation/anchor.md` — transient criteria edit + engine revert history (content unchanged; D1-F014 blocked)
- `.specify/anchoring/session-driven-self-improvement/summary/summary.md` — one-line path correction (D1-F015)
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-anchor.md` — this report

## In-passing disclosures

- Binding backfill on the four migrated anchors: `migrate`/`create_goal` created them without a binding block (`binding goal` exit 2 `binding-missing`). Why correction, not decision: there is exactly one reading consistent with recorded intent — the recorded resident binding ruling `RESIDENT_BINDING = human / human / null` (C-112) plus the batch's own prescribed anchor-missing-block writer (`_insert_binding_block`); local and reversible, within the batch's declared `.specify/anchoring/**` scope, and no downstream premise is falsified.
- Transient D1-F014 criterion edit reverted via the engine's `criteria` action once the `--baseline` measurement falsified the vacuous "violations 0" reading; anchor criterion content is back to original, History records both steps.

## Residual / blockers

- **D1-F014 blocked**: two readings on `skill-layer-install-separation` criterion 2's `total ≤ 23` (see options A/B/C above); the live tree currently fails the 044 SC-002 sweep (total 30 > 23.25; 1 reversible `auto_execute` gate at `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200`; `scan --baseline` exit 2). Not fixed here: the gate file is outside this batch's file scope. Reopening condition: adjudication picks A, B or C.
- Note: `test_anchor_definitions::test_live_anchor_store_holds_exactly_the_declared_slugs` (known baseline) now also lists the four newly migrated anchors as "extra" against the dated 101 `classification.json` snapshot; `classification.json` is not an owner surface of `/speckit.anchor migrate`, so it was not edited.
- Note: `migrate`-derived criteria are heuristic artifacts of the engine (`create_goal` criteria extraction); left as engine-produced to avoid hand-editing anchors.

## Anomaly lines

ANOMALY: D1-F014 blocked — the recorded register evidence ("exits 0 ... violations 0") is vacuous without `--baseline`; the authoritative invocation `scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json` exits 2 with 1 violation (`skills/external/sdd-loop-driver/references/dispatch-recipes.md:200`, reversible / auto_execute), and `tests/contract/test_confirmation_gates_sweep.py` fails 2 tests on the current tree (total 30 > 23.25 target; reversible gate still blocking); two readings exist (rewrite criterion vs. fix live gate drift) — stopped per fast-fail, anchor criteria restored to original, options recorded in report.
ANOMALY: (in-passing correction, disclosed) `goal-utils.py migrate` created four anchors (`cws-workspace-cluster`, `draw-plantuml-optimizer`, `requirement-implement-monitor`, `summarize-project-optimizer`) with no `binding:` block via `create_goal`, so `binding goal <slug>` exited 2 `binding-missing`; inserted the recorded `RESIDENT_BINDING` (human/human/null) with the engine's canonical `_insert_binding_block` in-process; now binding exit 0 / validate valid for all four.
ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_confirmation_gates_sweep.py::test_residual_total_within_sc002_target` and `::test_no_reversible_gates_remain_blocking` fail on the current tree (gate files unmodified vs HEAD; not in the supplied known-baseline list); left untouched per batch scope.
ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_skill_layer_visibility_guards.py::test_flat_discovery_surfaces_external_layer_only` fails: `.specify/skills/internal/` holds 43 skill dirs vs pinned 42 (all tracked at HEAD; this batch touched no skills); left untouched.
ANOMALY: (known baseline, delta noted) `tests/contract/test_anchor_definitions.py::test_live_anchor_store_holds_exactly_the_declared_slugs` still fails and now also lists the four migrated anchors as extra against the dated 101 classification snapshot; not edited (outside this batch's owner surface).

ALIGNMENT-REMEDIATION-BLOCKED
