# W3 Team Batch Report — D5-F001…F024 + D1-F011 owner-flow

- Batch: `w3-team` (lane: `/speckit.team`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave `W3`)
- Findings: **D5-F001** (schema), **D5-F002** (member resolution), **D1-F008+D5-F003 / D1-F009+D5-F004 / D1-F010+D5-F005** (lifecycle), **D5-F010/F011/F012** (seats), **D5-F013** (matrices), **D5-F014/F015** (sections), **D5-F016** (territory), **D5-F017** (roster exemption), **D5-F020** (roster_delta), **D5-F021** (historical reports waiver), **D5-F022** (runs-ledger exemption), **D5-F024** (stale goal path), **D1-F011** (viz-skill-arena summary)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15
- Role: team definitions owner-flow executor (subagent, depth 1, single bounded unit); this seat dispatched nothing.
- Concurrency: `requested=1 | effective=1 | effective_reason=single-unit`
- Recorded adjudications applied: archive 3 achieved-anchor teams; 4 legacy teams already migrated by `w3-anchor`; D5-F017 grandfathered exemption (no reporter seats); D5-F021 waive (no retro-edit).

## Status: partial

All team-layer findings (D5-F001…F024) are completed or recorded as adjudicated exemptions/waivers. **D1-F011 remains partial** (owner summary refresh attempted; full report requires the summarize-project skill, which this seat is barred from loading — residual + reopening condition below). No fabricated members, runs, or ledgers.

## Per-finding resolution

### Lifecycle — D1-F008+D5-F003, D1-F009+D5-F004, D1-F010+D5-F005 (adjudicated archive, 3 teams)

- Changed `.specify/teams/{draw-two-layer-structure,session-driven-self-improvement,skill-layer-install-separation}/team.md`: added `lifecycle_state: archived` to each frontmatter (line after `anchor_slug`) and bumped `updated` to `2026-12-15` (2026-09-16 / 2026-10-08 / 2026-10-09 before).
- Verification: `python3 .specify/scripts/python/team-view.py --json` → exit **0**, `overview.rows` shows `lifecycle: archived` for all three; `python3 .specify/scripts/python/team-view.py <slug> --json` → exit **0** for each (`definition.lifecycle = {"value": "archived", "declared": true}`).
- Verification (run-checks nuance): `goal-utils.py run-checks <slug> --json` → exit **5**, `verdict: goal-terminal`, `blocked: true` for all three **before and after**. The engine's `run_checks()` validates `lifecycle_state` is in `{active, archived}` but does not consult it for a refusal; archived-team refusal is documented for `run-team` (`create-mode.md:64/155`, `conceptual-model.md:110`) and is not implemented in `run-checks` itself. The teams are no longer implicitly active (team-view reads archived); the residual `goal-terminal` verdict comes from the achieved bound anchors independent of team lifecycle. Recorded as an engine/doc gap in Anomaly lines; no engine edit in this batch's `.specify/teams/**` scope.

### D5-F001 — `demo-seat-dispatch` missing required frontmatter keys

- Reconstructed from the file's own body/matrix and run records: `name: Demo Seat Dispatch` (display-name derivation from slug; no other display name found in repo), `members:` one row from the Static Structure row and the existing seat instance `.specify/agents/instances/dogfood-executor.agent.md` (`agent: dogfood-executor`, `role: executor`, `lifecycle: temporary`), and `config: {handoff_protocol: file-path-only}` (consistent with `pattern: serial`). Also added `territory` for D5-F016 below and normalized the matrix role cell `Executor` → `executor`.
- Verification: `python3 .specify/scripts/python/team-view.py demo-seat-dispatch --json` → exit **0**, `static.matrix_state: null`, `roster_delta.comparable: true`, `only_in_matrix: []`, `only_in_members: []` (before: frontmatter roster undeclared, not comparable). `validate-roster.py .specify/teams/demo-seat-dispatch/team.md` → exit **1** `absent-seat` — unchanged and expected under the D5-F017 grandfathered-roster exemption (no reporter seat added); no unresolvable-agent defect.

### D5-F002 — `requirement-implement-monitor` `members[].agent: qa-engineer` unresolved

- Measured: no `.specify/agents/templates/qa-engineer.agent.md`, no `.specify/agents/instances/qa-engineer.agent.md`; only create-agent role/capacity templates exist (`skills/internal/create-agent/templates/agent-{role,capacity}-qa-engineer-template.md`), which are not resolvable team-member definitions per `create-mode.md`. The team body declares `**L1 不派遣**（max_subagents_per_cycle=0）；晋级 L2 后承接定向核查任务` and `budget.max_subagents_per_cycle: 0`, i.e. the seat is unused at L1.
- Reading: **unverified placeholder** (not a fabricated resolvable agent). Added `placeholder: unverified` to the member row with an inline note that no persistent definition exists and the body declares L1 unused; matrix Agent cell normalized to plain `qa-engineer` (D5-F020) and its responsibility cell now states `**unverified placeholder**` + the instantiation precondition for L2.
- Verification: `team-view.py requirement-implement-monitor --json` → exit **0**, `roster_delta.comparable: true`, `only_in_members: []` (before `only_in_members: ["qa-engineer"]`, `only_in_matrix: ["qa-engineer (`.specify/agents/qa-engineer.agent.md`)"]`); YAML frontmatter parses with `yaml.safe_load` cleanly.

### D5-F010, D5-F011, D5-F012 — dangling `sdd-stage-integrator` seats key (090, 091, 094)

- Removed `sdd-stage-integrator` (and its `sdd-invocation: forbidden` line) from the `seats:` block-map in `.specify/teams/{090-re-anchoring,091-auto-git-closeout,094-goal-team-parallel}/team.md`; no matching roster member exists and the key was not referenced elsewhere in the file.
- Verification: team-view per-team JSON after change → `seats.entries` keys 8 = members 8, dangling `[]` for each (grep count `sdd-stage-integrator:` in the three team.md files → 0).

### D5-F013 — 16 unparseable `## Static Structure` matrices repaired

- 11 `不可读` teams (`085`, `086`, `087`, `089`, `090`, `091`, `094`, `105`, `106`, `107`, `108`): replaced old headers (`Seat | SDD stage | [Role] | Type | Lifetime`) with `| Agent | Role | Stage | Type | Lifecycle |`; `Agent` cells are plain member slugs (backticks removed), `Role` now comes from frontmatter `members[].role` (for 085–089 the column was added), `Stage` preserves the existing SDD-stage values, `Type`/`Lifecycle` preserve existing values.
- 5 `形态异常 (缺列: agent)` teams (`cws-workspace-cluster`, `draw-diagram-interactive`, `draw-plantuml-optimizer`, `session-driven-self-improvement`, `summarize-project-optimizer`): rebuilt tables with an `Agent` column plus `Role`/`Stage`/`Type`/`Lifecycle` from frontmatter, expanding summary rows (`repo-analyst × 10`, role-only rows) to one row per frontmatter member where needed; kept existing responsibility text (and the existing explanatory paragraphs after each table).
- Verification: every team matrix agent set == frontmatter member agent set (script check → `agent sets checked`, no mismatches); `team-view.py <slug> --json` → **25/25** exit **0**, `static.matrix_state: null`, `static.matrix_note: null` (before: 11 `不可读` + 5 `形态异常 (缺列: agent)`); Static Structure table column widths uniform.

### D5-F020 — roster_delta mismatch cells normalized (4 teams)

- Normalized the matrix `Agent` cells in `command-logic-as-classified-skills`, `post-refactor-mechanism-integrity`, `skill-layer-install-separation` (removed backticks: 4/3/4 cells) and `requirement-implement-monitor` (`qa-engineer (…path…)` → `qa-engineer`: 1 cell).
- Verification: `team-view.py <slug> --json` for all 25 teams → `roster_delta.comparable: true`, `only_in_matrix: []`, `only_in_members: []` for **25/25** (before: 4 teams reported mismatches; 16 more were not comparable).

### D5-F014, D5-F015 — missing sections added exactly once (7 teams total; 2 also missing Dynamic Structure)

- `091-auto-git-closeout`, `094-goal-team-parallel`: appended `## Dynamic Structure` (accurate to their pattern/config/description: serial stage chain over tasks/implement/review with worktree isolation, verifier reserve, checkpoint policy; parallel default-concurrent plan/implement/review stages with worktree isolation and deterministic integration) and `## Self-Improvement Contract` (schema contract text from `create-mode.md`).
- `cws-workspace-cluster`, `requirement-implement-monitor`: inserted `## Self-Improvement Contract` before `## Lineage`; `draw-plantuml-optimizer`, `summarize-project-optimizer`, `viz-skill-arena`: appended `## Self-Improvement Contract`.
- Verification: heading scan over all 25 `team.md` → every team has exactly one `## Dynamic Structure` and exactly one `## Self-Improvement Contract` (before: 7 missing Self-Improvement Contract, 2 missing Dynamic Structure).

### D5-F016 — `territory` added to 5 teams (derived from existing declared surfaces/text)

- `cws-workspace-cluster`: team-level `territory` added — write team dir + `.specify/teams/.work/cws-workspace-cluster/**`; read workspace file, spec-kit and the 10 member-declared repo territories; forbidden the 10 reference repos + `/cws_work/spec-kit` (goal: “对全部被分析仓库零写入”, config `write_policy: read-only`).
- `demo-seat-dispatch`: write team dir + `.work` workspace (agent definition's Output Directory); read spec 054 requirements + `.specify/agents/**` + `.qoder/agents/**`; forbidden those definition/read surfaces' modification.
- `draw-plantuml-optimizer`: write `skills/draw-plantuml/**` + `.specify/skills/draw-plantuml/**` (body `sync_constraint` double-write) + team dir/.work; read benchmark + skill; forbidden the fixed benchmark `docs/diagrams/05-detailed.puml`.
- `requirement-implement-monitor`: write team dir + `.work`; read the goal's monitoring baselines (`.specify/specs/**`, `.specify/features.md`, `.specify/features/**`, `.specify/memory/features.md`, `.specify/memory/feedback/**`); forbidden `.specify/specs/**` (goal: 对监控对象零写入).
- `summarize-project-optimizer`: write `skills/summarize-project/**` + `.specify/skills/summarize-project/**` (sync constraint) + team dir/.work; read `"**"` (benchmark: `.`); `forbidden: []` (no shared forbidden path is declared in the body).
- Verification: top-level `territory:` present on 25/25 team.md; `territory-check.py --team <team.md> --path <declared write path> --json` → exit **0** `allowed` for all five sampled teams.

### D5-F024 — stale singular `.specify/goal/` paths replaced with `.specify/goals/`

- Grep-first measurement: `git grep -n '\.specify/goal/' HEAD -- '.specify/teams/**/team.md'` → **15 occurrences in 12 team.md files** (`post-refactor-mechanism-integrity`, `session-driven-self-improvement`, `skill-layer-install-separation` have 2 each; the other 9 have 1 each). Note: the register row says “13 team.md files”; measured file count is 12 (15 literal occurrences) — disclosed as a measurement discrepancy.
- Replaced only the literal `.specify/goal/` → `.specify/goals/` in those 12 files (15 replacements). `094-goal-team-parallel` retains `.specify/goal|teams` inside its inline `goal:` narrative (not a territory path and not the `.specify/goal/` literal); left untouched per “fix only the stale literal”.
- Verification: `grep -rn '\.specify/goal/' .specify/teams/*/team.md` → **0** matches; `grep -rn '\.specify/goals/' …` → 20 occurrences.

### D5-F017 — adjudicated exemption (no edits)

- Per `.specify/shared/guidelines/reporting-obligations.md` §3.1, pre-existing rosters are NOT bound retroactively by the reporter-seat obligation; no reporter seats were added and no `reporting-reason` was fabricated. `validate-roster.py` reading is unchanged: **9/25 conforming** (`088`, `090`, `091`, `094`, `105`, `106`, `107`, `108`, `five-layer-alignment`) and **16/25 exit 1 `absent-seat`** (grandfathered). Dated exemption recorded here: 2026-12-15, owner `/speckit.team`.

### D5-F021 — adjudicated waiver (no retro-edit)

- Historical `*-report.md` files (41 reports across 12 teams, newest 2026-10-14) predate the 2026-10-29 `## Nested SDD Runs` requirement; waived: no retro-edit performed. Dated waiver recorded here: 2026-12-15, owner `/speckit.team`.

### D5-F022 — dated exemption for 8 active roster-only SDD teams (no fabricated runs/ledgers)

- The 8 active teams carrying only `team.md` (`086`, `089`, `090`, `094`, `105`, `106`, `107`, `108`) are exempt: roster-only SDD-team design (run-scoped rosters whose execution belongs to the SDD driver, cf. 091 description “roster-only creation”); no `runs/`, `items.jsonl` or `STATE.md` were fabricated. Dated exemption recorded here: 2026-12-15, owner `/speckit.team`; reopening condition: an actual `/speckit.team run` creates its own run report/ledger.

### D1-F011 — viz-skill-arena anchor summary missing — **partial**

- Attempted the available non-interactive owner entry: `python3 .specify/skills/internal/create-team/scripts/build-summary-input.py --team viz-skill-arena --repo-root . --json` → exit **0**, `status: "produced"`, `delivery_dir: .specify/anchoring/visualization-skill-selection/summary`, `contributing_teams: ["viz-skill-arena"]`, 5 inferred work items. The script wrote `summary/roster.md` and `summary/data/project-input.yaml` only.
- Full report generation requires driving the `summarize-project` skill non-interactively (`--load`) and rendering charts via draw-diagram (`summary.md` + `assets/*.svg|puml`); this seat is barred from loading any skill, and the summary delivery directory was absent before. To avoid leaving a half-written delivery directory (summary-mapping WS-13), the two generated partial files/dirs were removed (cleanup verified: directory absent; `git status` clean of `.specify/anchoring/visualization-skill-selection/summary/`).
- Residual: owner `/speckit.team` / summarize-project non-interactive refresh; reopening condition: run the summarize-project refresh for anchor `visualization-skill-selection` (input: `build-summary-input.py --team viz-skill-arena` output) from a summary-capable owner session.

## Verification commands and exits (summary)

| Command | Exit | Reading |
|---|---|---|
| `team-view.py --json` (overview) before → after | 0 / 0 | 25 rows, corrupt_total 0, degraded false, all `state: ok`; 3 teams now `lifecycle: archived` |
| `team-view.py <slug> --json` × 25 before | 0 ×25 | 11 `matrix_state: 不可读`, 5 `形态异常 (缺列: agent)`, 4 roster_delta mismatches, demo roster not comparable |
| `team-view.py <slug> --json` × 25 after | 0 ×25 | **25/25** `matrix_state: null`, `roster_delta.comparable: true`, `only_in_matrix: []`, `only_in_members: []` |
| `validate-roster.py .specify/teams/*/team.md` before → after | 1/0 as measured | 9 conforming / 16 `absent-seat` — unchanged (D5-F017 grandfathered exemption) |
| `goal-utils.py run-checks draw-two-layer-structure --json` | 5 | `goal-terminal`, blocked true (unchanged; engine does not check archived) |
| `goal-utils.py run-checks session-driven-self-improvement --json` | 5 | `goal-terminal`, blocked true |
| `goal-utils.py run-checks skill-layer-install-separation --json` | 5 | `goal-terminal`, blocked true |
| `grep -rn '\.specify/goal/' .specify/teams/*/team.md` | 1 (no matches) | 0 stale literal (was 15 in 12 files) |
| heading scan all 25 team.md | 0 | Dynamic Structure 25/25; Self-Improvement Contract 25/25 (each exactly once) |
| top-level territory scan all 25 team.md | 0 | 25/25 present (5 added) |
| `territory-check.py` on 5 added-territory teams | 0 ×5 | `allowed` on declared write paths |
| YAML frontmatter `yaml.safe_load` all 25 team.md | 0 | all parse cleanly |
| `build-summary-input.py --team viz-skill-arena --repo-root . --json` | 0 | `status: produced` form only; partial files rolled back (D1-F011 partial) |
| `run-tests.sh tests/contract/test_binding_rename.py tests/contract/test_team_view_program_contract.py tests/contract/test_team_view_command.py tests/contract/test_roster_reporter_seat.py tests/unit/test_team_view_parsers.py -q` | 0 | **118 passed** |
| `run-tests.sh tests/contract/test_binding_model.py tests/contract/test_team_view_degradation_contract.py tests/contract/test_summary_form_generator.py tests/contract/test_self_improvement_conformance.py tests/contract/test_run_checks.py tests/contract/test_live_semantic_residue.py tests/contract/test_team_command_routing.py -q` | 1 | **130 passed, 4 failed**: 3 known baseline (`test_binding_model::test_the_three_management_skills_cite_owners_and_restate_no_arguments`, `test_team_view_degradation_contract::test_report_naming_owner_and_schema_unchanged_since_baseline`, `test_run_checks::test_c1_the_action_exists_and_the_roster_grew_by_exactly_one`) + 1 cross-batch out-of-scope (`test_run_checks::test_the_real_bound_team_reports_the_measured_state`, see Anomaly lines) |

## Changed paths

- `.specify/teams/085-sdd-temporary-goal-team/team.md` — matrix repair; stale goal path
- `.specify/teams/086-efficient-test-execution/team.md` — matrix repair; stale goal path
- `.specify/teams/087-arch-diagram-docs/team.md` — matrix repair; stale goal path
- `.specify/teams/089-script-interface-contract/team.md` — matrix repair; stale goal path
- `.specify/teams/090-re-anchoring/team.md` — matrix repair; dangling seat removed; stale goal path
- `.specify/teams/091-auto-git-closeout/team.md` — matrix repair; dangling seat removed; Dynamic Structure + Self-Improvement Contract; stale goal path
- `.specify/teams/094-goal-team-parallel/team.md` — matrix repair; dangling seat removed; Dynamic Structure + Self-Improvement Contract
- `.specify/teams/105-runtime-store-layout/team.md` — matrix repair
- `.specify/teams/106-background-silent-failure/team.md` — matrix repair
- `.specify/teams/107-decision-governance/team.md` — matrix repair
- `.specify/teams/108-team-view-degradation/team.md` — matrix repair
- `.specify/teams/command-logic-as-classified-skills/team.md` — agent-cell normalization; stale goal path
- `.specify/teams/cws-workspace-cluster/team.md` — matrix repair; territory; Self-Improvement Contract
- `.specify/teams/demo-seat-dispatch/team.md` — name/members/config/territory reconstructed; role cell normalized
- `.specify/teams/draw-diagram-interactive/team.md` — matrix repair; stale goal path
- `.specify/teams/draw-plantuml-optimizer/team.md` — matrix repair; territory; Self-Improvement Contract
- `.specify/teams/draw-two-layer-structure/team.md` — lifecycle archived; updated date; stale goal path
- `.specify/teams/post-refactor-mechanism-integrity/team.md` — agent-cell normalization; stale goal paths (2)
- `.specify/teams/requirement-implement-monitor/team.md` — qa-engineer placeholder; agent-cell normalization; territory; Self-Improvement Contract
- `.specify/teams/session-driven-self-improvement/team.md` — lifecycle archived; updated date; matrix repair; stale goal paths (2)
- `.specify/teams/skill-layer-install-separation/team.md` — lifecycle archived; updated date; matrix repair (agent cells); stale goal paths (2)
- `.specify/teams/summarize-project-optimizer/team.md` — matrix repair; territory; Self-Improvement Contract
- `.specify/teams/viz-skill-arena/team.md` — Self-Improvement Contract
- `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w3-team.md` — this report

## Residual / blockers

- **D1-F011 partial**: summary refresh non-interactive entry `build-summary-input.py --team viz-skill-arena` produces only the form/roster; the full `summary.md` + rendered charts require the summarize-project skill non-interactively, which this seat is barred from loading. Partial files were rolled back to avoid a half-written delivery directory. Owner: `/speckit.team` / summarize-project non-interactive refresh; reopening condition: run that refresh for anchor `visualization-skill-selection` from a summary-capable owner.
- **Lifecycle verification residual (engine/doc gap)**: archived teams are refused by `run-team` in documented policy but `goal-utils.py run-checks` does not consult `lifecycle_state`; it still exits 5 `goal-terminal` against the three achieved anchors. The team definitions are archived (team-view confirms); closing the engine/doc gap requires an engine-owner change outside `.specify/teams/**`. Owner: `/speckit.team` (engine `goal-utils.py` run-checks / run-team preflight); reopening condition: implement archived-team refusal in `run-checks`/run-team and re-run the three readings.
- **D5-F013 semantic-label note**: `Stage` cells for 085–108 preserve the pre-existing SDD-stage values under the required `stage` header (truthful-preservation repair); if the canonical EEI Stage dimension is later required in matrices, that is a separate content normalization.
- **D5-F024 count note**: register states 13 team.md files, measured 12 files / 15 occurrences at HEAD; all 15 literal `.specify/goal/` occurrences replaced; 094 goal narrative `.specify/goal|teams` left (not a territory path literal).
- **D5-F001/D5-F017 nuance**: `validate-roster.py` still exits 1 `absent-seat` for 16 grandfathered teams including `demo-seat-dispatch`; no reporter seats were added per adjudication.

## Anomaly lines

ANOMALY: (verification premise mismatch, engine/doc gap, out of scope) `goal-utils.py run-checks` does NOT refuse archived teams as the batch brief expected — it only validates `lifecycle_state ∈ {active, archived}` and still returns exit 5 `goal-terminal`, `blocked: true` for the three achieved-anchor teams now marked archived; archived-team refusal is documented for `run-team` but not implemented in `run-checks`. Team defs are archived (team-view confirms); engine/doc fix routed to owner `/speckit.team`.
ANOMALY: (out-of-scope sibling-batch effect) `tests/contract/test_run_checks.py::test_the_real_bound_team_reports_the_measured_state` now fails because sibling batch `w3-anchor` (D5-F006..F009) migrated `REAL_TEAM_UNBOUND = cws-workspace-cluster` to a bound anchor, so `goal-binding` is `ok` instead of the test's pinned `no-goal-definition`; not caused by this batch's edits and left untouched (test/spec snapshot outside `.specify/teams/**` scope).
ANOMALY: (partial finding) D1-F011 anchor summary for `visualization-skill-selection` remains missing: non-interactive form generator exits 0 but the full summary requires the summarize-project skill (forbidden to load here); partial form/roster were rolled back; owner + reopening condition recorded above.
ANOMALY: (measurement discrepancy, disclosed) D5-F024 register says 15 references across 13 team.md files; HEAD grep measured 15 occurrences across 12 team.md files — all 15 replaced, no stale `.specify/goal/` literal remains in any team.md.

ALIGNMENT-REMEDIATION-DONE
