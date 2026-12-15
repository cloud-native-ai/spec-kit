# W1 Residue-Guard Batch Report — D4-F010 + D4-F005…D4-F009

- Batch: `w1-residue-guard` (lane: SDD feature, team `five-layer-alignment`, run `r20261215T095429Z-94a2`)
- Findings: **D4-F010** (P1, guard-blind) + **D4-F005 / D4-F006 / D4-F007 / D4-F008 / D4-F009** (P1/P2, retired-path)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Recorded context: D3-F011 (archive root `.specify/archive/specs/`) and D3-F004 (registry is sole lifecycle authority) adjudications read; neither overlaps this batch's files.

## Status: completed

## Per-finding resolution

### D4-F010 — residue guard blind to `.specify/goals/` and retired-path residue outside the anchor store

- `.specify/specs/101-anchor-goal-realignment/research.md` § 5 (the single live-root declaration):
  - `live_surface_roots.dirs`: added `.specify/goals/       # action-level Goal definitions (goal.md), excluding summary/` (the `summary/` exclusion already exists in `excluded_dirs_any_depth`).
  - `excluded_dirs_any_depth`: added `.work/             # gitignored remediation scratch (\`.specify/.gitignore\` teams/.work/)` — scratch under `.specify/teams/` is not a live surface and was walked by the guard otherwise.
  - C5 class row (meaning owner): updated from "A retained anchor's own body still speaks the retired terminology — scoped to `.specify/anchoring/*/{goal,anchor}.md`" to "A live surface still cites the retired singular `.specify/goal` path as a live location, or a retained anchor body still speaks the retired terminology", over the declared live roots except: `.specify/teams/` (prohibition-path entries tracked as D5-F024 on the team-definition owner), the retired-path detector/rewriter `scripts/python/goal-utils.py` (+ mirror), and lines explicitly marking the path retired/historical (retirement documentation). Inside `.specify/goals/`, `# Goal:` is the action-level Goal definition's own H1, so only the retired-path pattern applies there.
- `tests/contract/test_live_semantic_residue.py`:
  - Replaced anchor-only `C5_SCOPE = ^\.specify/anchoring/[^/]+/(goal|anchor)\.md$` with the broadened scope: `C5_EXEMPT_PREFIXES = (".specify/teams/",)`, `C5_EXEMPT_FILES = {"scripts/python/goal-utils.py", ".specify/scripts/python/goal-utils.py"}`, `C5_GOAL_STORE = ".specify/goals/"`, `C5_RETIREMENT_QUALIFIER = (?i)\bretired\b|\bhistorical\b|已退役|退役|历史|not a delivery surface|不是交付面`.
  - `scan_text(..., c5_heading=True)` skips retirement-documentation lines for C5; `scan_tree` drops the `# Goal:` heading pattern only inside `.specify/goals/` (keeps the retired-path pattern there) and skips C5 on the recorded exemptions. Module docstring records the decision as a reading.
  - Added contract tests:
    - `test_goal_store_is_a_declared_root_and_scan_covers_it` — asserts `.specify/goals` in declared dirs; injects `.specify/goal/088-speckit-visualization/goal.md` into a copy of `.specify/goals/088-speckit-visualization/goal.md` → C5 red; asserts the Goal schema's own `# Goal:` H1 is not flagged.
    - `test_injection_of_a_retired_path_into_a_live_definition_copy_turns_c5_red` — copies `shared/guidelines/self-explanatory.md` and appends `.specify/goal/<goal-slug>/` → C5 red.
    - `test_retirement_documentation_is_not_c5_residue` — retirement-qualified line is not residue; live claim is.
    - `test_team_definition_surface_is_outside_c5_scope` — pins the D5-F024 separation for `.specify/teams/`.
- Red→green evidence:
  - RED (guard extended, before fixing D4-F005…F009): `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` → **exit 1**, `1 failed, 9 passed`; `test_live_tree_has_no_old_semantic_residue` listed **C5 (12)** hits = exactly the 5 D4-F005…F009 files × canonical + mirror (no other offenders).
  - GREEN (after fixing sources + mirror sync): same command → **exit 0**, `11 passed in 16.74s`.
  - Live read-only scan via guard module: `live_counts: {'C1': 0, 'C2': 0, 'C3': 0, 'C4': 0, 'C5': 0, 'C6': 0, 'C7': 0}`; `goals_declared: True`; goal-store files walked: `.specify/goals/{088-speckit-visualization,091-auto-git-closeout,draw-diagram-interactive}/goal.md` (3; `summary/` excluded).

### D4-F005 — `shared/guidelines/self-explanatory.md:41`

- Changed the live example paths `.specify/goal/<goal-slug>/` and `.specify/goal/<status>/<goal-slug>/` → `.specify/goals/<goal-slug>/` and `.specify/goals/<status>/<goal-slug>/` (action-level Goal store; status frontmatter owner unchanged). Minimal one-line edit; mirror synced.
- Verification: `grep -n -P '\.specify/goal(?![a-z])'` over the five corrected canonical files → exit 1 (0 matches); live scan C5 = 0.

### D4-F006 — `shared/guidelines/critique-and-self-critique.md:80`

- Replaced the retired pointer `.specify/goal/session-driven-self-improvement/goal.md` with `.specify/anchoring/session-driven-self-improvement/anchor.md` (§ History). Verified the anchor exists and its `§ History` holds the cited 2026-10-05 entries (4 criteria changes + 2 objective changes). Minimal path edit; mirror synced.
- Verification: same grep → exit 1; live scan C5 = 0.

### D4-F007 — `shared/definitions/derivation-definitions.md:147`

- Replaced `.specify/goal/` with `.specify/goals/` in "exactly as `.specify/goals/` holds only goal-domain state". Minimal path edit; mirror synced.
- Verification: same grep → exit 1; live scan C5 = 0.

### D4-F008 — `skills/internal/run-skills/SKILL.md:16`

- Replaced `goal `.specify/goal/command-logic-as-classified-skills/goal.md`` with `Anchor `.specify/anchoring/command-logic-as-classified-skills/anchor.md`` (slug exists only as an Anchor; verified file exists). Minimal pointer edit; mirror synced.
- Verification: same grep → exit 1; live scan C5 = 0.

### D4-F009 — `shared/declarations/exclusions/no-harness-asset.yaml:160,229`

- Updated both live declaration comments from `.specify/goal/` → `.specify/goals/` for `skills/internal/manage-goal/SKILL.md` and `templates/commands/goal.md` (manage-goal owns `.specify/goals/`, verified at `skills/internal/manage-goal/SKILL.md:49,71`). Minimal two-line edit; mirror synced.
- Verification: same grep → exit 1; live scan C5 = 0.

## Changed paths (canonical + synced mirrors)

- `tests/contract/test_live_semantic_residue.py`
- `.specify/specs/101-anchor-goal-realignment/research.md`
- `shared/guidelines/self-explanatory.md` → mirror `.specify/shared/guidelines/self-explanatory.md`
- `shared/guidelines/critique-and-self-critique.md` → mirror `.specify/shared/guidelines/critique-and-self-critique.md`
- `shared/definitions/derivation-definitions.md` → mirror `.specify/shared/definitions/derivation-definitions.md`
- `skills/internal/run-skills/SKILL.md` → mirror `.specify/skills/internal/run-skills/SKILL.md`
- `shared/declarations/exclusions/no-harness-asset.yaml` → mirror `.specify/shared/declarations/exclusions/no-harness-asset.yaml`

No dated records edited. No files outside the allowed list edited.

## Verification commands and readings

| command | exit | reading |
|---------|------|---------|
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` (pre-fix, extended guard) | 1 | `1 failed, 9 passed`; C5 (12) = D4-F005…F009 source + mirror |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_live_semantic_residue.py -q` (post-fix) | 0 | `11 passed` |
| `python3 scripts/python/sync-mirrors.py --write --only shared/guidelines/self-explanatory.md --only shared/guidelines/critique-and-self-critique.md --only shared/definitions/derivation-definitions.md --only skills/internal/run-skills/SKILL.md --only shared/declarations/exclusions/no-harness-asset.yaml` | 0 | 2 groups synced (1 skills + 4 shared files) |
| `python3 scripts/python/sync-mirrors.py --check --only <same five prefixes>` | 0 | `ok skills/internal/ == .specify/skills/internal/ (1 files, byte-identical)`; `ok shared/ == .specify/shared/ (4 files, byte-identical)` |
| `grep -n -P '\.specify/goal(?![a-z])' <five corrected canonical files>` | 1 | 0 matches |
| read-only guard scan on live tree (inline Python calling `declaration`/`walk`/`scan_tree`) | 0 | `goals_declared: True`; 3 goal.md walked; `C1..C7 = 0` |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_run_skills_wiring.py tests/contract/test_self_explanatory_distribution.py tests/contract/test_self_explanatory_glossary.py tests/contract/test_derivation_definitions.py -q` | 1 | `60 passed, 2 failed` — both failures unrelated pin drift: `test_c12` sees tracked `skills/internal/decide-batch` not in pinned baseline; `test_c9` reads probe census `87 units` vs pinned `86` |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_command_family_101.py tests/integration/test_101_convergence.py tests/integration/test_101_protected_paths.py -q` | 1 | `10 passed, 1 failed` — `test_101_protected_paths` reports 66 deleted `.specify/archive/spec/**` baseline rows, caused by concurrent `w1-archive-merge` (D3-F011) move, not this batch |

## Scope notes / in-passing corrections (disclosed per fast-fail)

1. **`.specify/goals/*/goal.md` `# Goal:` H1 (correction).** First broadened run flagged the three Goal definitions' schema heading (`# Goal: ...`). The Goal definition schema legitimately titles with `# Goal:`; the heading pattern belongs to the retired anchor-body terminology. Applied the heading pattern only outside `.specify/goals/` and recorded the rule in `research.md` §5 and the guard docstring. Single reading, local, reversible, within the guard files.
2. **Retirement documentation and the detector engine (scope readings grounded in recorded intent).** Broad C5 literal sweep hits legitimate mentions and the engine: `shared/definitions/non-disposable-definitions.md:169` (retired-member documentation), `shared/declarations/facts/non-disposable-review-surface.yaml:45` (retired-member note), `skills/external/sdd-house-keeping/references/maintenance-recipes.md:21` (historical path not a delivery surface), `skills/external/{sdd-house-keeping,sdd-project-setup}/scripts/logical-framework.py` comments, and `scripts/python/goal-utils.py` (+ mirror; retired-path detector/rewriter literals). The retired-path qualifier and detector-file exemption keep them out of C5; recorded in `research.md` §5 and the module docstring.
3. **Team definition surface (recorded separation).** 15 references across 13 `.specify/teams/*/team.md` files (write-prohibition fields) are same-class retired-path residue but belong to **D5-F024** (owner `/speckit.team`, W3), kept separate in the synthesis and classified outside 101's residue classes (`notes/quickstart-run.md` S-6/S-7). They were not edited; C5 excludes `.specify/teams/` and `test_team_definition_surface_is_outside_c5_scope` pins that scope.
4. **Mirror sync** (RP-2): canonical edits synced through `sync-mirrors.py`; check clean.

## Residual / blockers

- **D5-F024 (out of scope, owned by `/speckit.team`)** — 13 `.specify/teams/*/team.md` files still carry `.specify/goal/**` / `.specify/goal/<slug>/**` prohibition paths. Reopen when the `/speckit.team` lane fixes D5-F024; C5 scope can then be widened to team definitions if desired.
- **Pre-existing unrelated test pins (not fixed)** — `tests/contract/test_run_skills_wiring.py::test_c12_no_duplicate_semantic_skill_dirs` (`skills/internal/decide-batch` present but unpinned) and `::test_c9_compile_embeds_zero_drift_75_units` (`87 units` vs pin `86`). Neither involves files changed by this batch.
- **Concurrent batch effect (not mine)** — `tests/integration/test_101_protected_paths.py::test_every_baseline_protected_path_is_unchanged_and_present` now sees 66 deleted baseline rows from the concurrent `w1-archive-merge` move; recorded in that batch's report as Residual R-1.

## Anomaly lines

ANOMALY: (corrected in passing) `.specify/goals/*/goal.md`'s schema `# Goal:` H1 matched the broadened C5 heading pattern on first run; corrected by applying the heading pattern only outside `.specify/goals/` (single reading: Goal definition H1; recorded in research.md §5 + guard).
ANOMALY: (out-of-scope, pre-existing) `tests/contract/test_run_skills_wiring.py::test_c12_no_duplicate_semantic_skill_dirs` and `::test_c9_compile_embeds_zero_drift_75_units` fail on unrelated pin drift (`decide-batch` internal skill dir; probe census 87 vs pinned 86); left untouched.
ANOMALY: (out-of-scope, concurrent batch) `tests/integration/test_101_protected_paths.py` reports 66 deleted baseline `.specify/archive/spec/**` rows after the concurrent `w1-archive-merge` move; not caused by this batch.

ALIGNMENT-REMEDIATION-DONE
