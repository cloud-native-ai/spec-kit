# Five-Layer Alignment — Remediation Status

- Run: `r20261215T095429Z-94a2` · Date: 2026-12-15 · Team: `five-layer-alignment`
- Register: `.specify/studies/five-layer-alignment/register.md` (91 findings: 5 P0 / 51 P1 / 35 P2)
- Batch reports: `.specify/studies/five-layer-alignment/runs/r20261215T095429Z-94a2/w*.md` (18 owner-flow batches, all exit 0)
- Adjudications recorded 2026-12-15: D3-F004 (registry sole lifecycle authority), D3-F011 (canonical archive = `.specify/archive/specs/`), achieved-anchor teams archived, 4 unbound legacy teams migrated to Anchors, D5-F021 historical reports waived, D2-F011 historical feature-doc refs waived, D1-F014 Option A (rule-based criterion + route gate drift), D3-F001 Option 3 (close 092 slice first), D3-F002/003 Option 3 (complete evidence), D3-F005 Option 1 (backfill chains).

## 1. Waves executed

| wave | batches | outcome | notes |
|------|---------|---------|-------|
| W1 (9 findings) | `w1-goal-engine`, `w1-policy-parser`, `w1-residue-guard`, `w1-archive-merge` | completed | all 4 batches exit 0; also fixed W3 residue D4-F005..F009; archive/spec merged into archive/specs; guard/policy/engine fixed; mirrors in sync (`sync-mirrors.py --check` exit 0) |
| W2 (6 findings) | `w2-migrate-093`, `w2-team-residue`, `w2-sanitize-records` | completed | `probe-residual --json` = 0 goal / 0 teams; 093 anchor created + bound; 088 team archived with receipt; 2 runs residue files renamed (team-view degraded false); 085 deferral record + receipt naming waiver recorded |
| W3 round 3A | `w3-anchor`, `w3-goal`, `w3-features`, `w3-docs`, `w3-instructions`, `w3-sdd` | mixed (mostly completed; partials + 4 blocked → adjudicated) | see findings below |
| W3 round 3B | `w3-team`, `w3-fu-anchor`, `w3-fu-090-slice`, `w3-fu-006-009`, `w3-fu-chains` | mixed (team partial for D1-F011 only; follow-ups completed/partial) | see findings below |

## 2. Finding dispositions

### Completed / resolved (fixed in tree or recorded disposition)

- **W1**: D3-F004, D2-F005, D4-F010, D4-F011, D4-F012, D4-F013, D5-F018, D6-F015, D3-F011 (archive merged, guard fixed, declarations + mirror updated).
- **W2**: D1-F012 + D3-F008 (093 goal migrated to Anchor + archived, residual 0), D3-F007 (088 spec-local team archived with receipt), D5-F019 (2 runs files stamped; degraded false), D3-F013 (085 archival deferral recorded, gate 094 unmet), D4-F014 (naming-asymmetry waiver recorded; dated receipt unchanged).
- **W3 anchors**: D1-F001..F007, D1-F013, D1-F015 (all completed); D1-F014 resolved by adjudication Option A in `w3-fu-anchor` (criterion 2 rewritten rule-based via engine; gate drift routed); D5-F006..F009 (4 legacy teams migrated to Anchors with binding; `run-checks` resolve).
- **W3 goals**: D4-F001, D4-F002, D4-F003 (goals transitioned to `achieved` via engine), D4-F004 (stale goal summary handled; `.specify/goals/**` free of `.specify/goal/` refs).
- **W3 features**: D2-F001..F004, D2-F006..F010, D2-F012 completed; D2-F011 historical refs waived (no bulk edit).
- **W3 docs**: D6-F001, D6-F002, D6-F004, D6-F006..F012, D6-F014 completed; D6-F003 partial; D6-F005 partial.
- **W3 instructions**: D6-F013 completed (Root Path fixed to `/storage/project/cloud-native-ai/spec-kit`; symlinks intact).
- **W3 specs/mechanisms**: D3-F009 (15/15 refs fixed), D3-F012 (065a branch fixed), D5-F023 (structure-adjuster skills → existing skills); D3-F001 completed in `w3-fu-090-slice` (092 slice closed: 62 `contracts/nd-*` claims fixed, 116 open rows re-audited → 81 closed on evidence / 35 deferred, review P1 closed, `closure-acceptance-check` verdict `accept`, registry row 090 stays `Implemented`); D3-F002 completed in `w3-fu-006-009` (10/10 closed, DoD green, closure-schema blocker recorded); D3-F005 completed in `w3-fu-chains` (073/069/001 chains backfilled from recorded evidence; 001 open gaps recorded honestly).
- **W3 teams**: D5-F001, D5-F002, D5-F010..F017, D5-F020, D5-F021, D5-F022, D5-F024, D1-F008/9/10 (+D5-F003/4/5) completed; D5-F017 grandfathered exemption recorded; D5-F021 waive recorded; D5-F022 exemption/rationale recorded; 3 achieved-anchor teams set `lifecycle_state: archived`.
- **Residue W3 (done inside W1 guard batch)**: D4-F005, D4-F006, D4-F007, D4-F008, D4-F009.

### Partial (named residual + owner + reopening condition)

| finding | residual | owner | reopen |
|---------|----------|-------|--------|
| D6-F003 | 92 carrier docs still `missing / no-diagram-reference` (`docs/.speckit/` baseline/plan records created; exemption path blocked by a contract/engine reason-pair inconsistency `exempt-flat-reference` vs `recorded-exemption` — recorded anomaly) | `/speckit.docs` + draw-diagram front door; contract owner for the reason-pair ruling | next `/speckit.docs` reconcile with draw-diagram available; adjudicate the exemption reason-pair |
| D6-F005 | 76 duplicate-fact findings remain across 20 files (102 → 76 after pointer rewrites; remaining are standard `Facing` line near-duplicates/shared boilerplate) | `/speckit.docs` / `improve-docs` | owner-side per-line pointer-or-accept decision |
| D3-F006 | retired `.specify/memory/` references remain: 757 md files / 4,400 hits + 449 non-md (canonical requirements 49/203, plan 70/278, tasks 63/305); no mass rewrite of dated history | SDD feature (dedicated live-surface migration) | authorized per-path old→new mapping batch |
| D3-F010 | 3 residual dangling refs (060/084/089) with no determinable target; 4 marked planned; 6 corrected (13 total) | SDD feature | target determinable / file edited for another finding |
| D3-F014 | requirements structure residual counts: Flow Class missing 60, Flow Type missing 61, etc. after repairs to 073/090/001/006/013/021 | SDD feature / owner flow | next requirements touch of those specs |
| D1-F011 | `visualization-skill-selection` anchor summary still missing (non-interactive form generator exit 0; full summary needs summarize-project skill) | `/speckit.team` + summarize-project | run summary refresh (non-interactive summarize-project) |
| D3-F003 | 009: FR-006 (customized-file conflict/preservation) and FR-009 (skip-notice) implementation gaps confirmed; registry row 021 deliberately aligned `Implemented → Blocked` by audit correction with reopening conditions R1–R5 | SDD feature | repair FR-006/FR-009 gaps + full regression; reactivate 021 |
| D3-F002 | completed evidence, but the closure-schema blocker recorded: no `verification.md`-based closure run (recorded); 006 tasks closed 10/10 | SDD feature | closure renderer run |

### Routed residuals (new, not findings originally)

- **Confirmation-gate drift (from D1-F014 Option A)**: `scan-confirmation-gates.py --baseline .specify/specs/044-reduce-confirmation-flows/baseline.json` exit 2 — total 30 (22 destructive / 7 governance_kept / 1 reversible), 1 violating reversible gate `gate-012` at `skills/external/sdd-loop-driver/references/dispatch-recipes.md:200`; `test_confirmation_gates_sweep.py` 2 baseline failures. Owner: SDD feature. Reopen when the gate is no longer blocking-form and baseline scan exits 0.
- **`run-checks` archived-team refusal** (w3-team anomaly): `run-checks` validates `lifecycle_state ∈ {active, archived}` but does not refuse archived teams (only `run-team` refuses); owner `/speckit.team` / engine owner.
- **Test pin updated for the migration**: `tests/contract/test_run_checks.py::test_the_real_bound_team_reports_the_measured_state` now asserts the unbound behaviour on a throwaway fixture (the real `cws-workspace-cluster` is bound after D5-F006); rerun passes (only pre-existing `test_c1...` baseline failure remains).
- **Migrated anchor H1**: `.specify/anchoring/093-concurrency-by-default/anchor.md` H1 normalized to `# Anchor: 093-concurrency-by-default`; `test_live_semantic_residue` green.
- **Goal 088 transition test pins**: `tests/contract/test_temp_goal_contract.py` updated to the achieved lifecycle (`w3-fu-anchor`).

## 3. Final verification readings (2026-12-15)

- `python3 scripts/python/sync-mirrors.py --check` → exit 0 (all mirrors byte-identical).
- `python3 .specify/scripts/python/goal-utils.py probe-residual --json` → goal 0 / teams 0.
- `python3 .specify/scripts/python/team-view.py --json` → degraded false, errors [], overview total 25.
- `python3 .specify/scripts/python/goal-utils.py run-checks` for migrated teams → `verdict: ok`.
- Targeted regression set (19 test modules, 314 passed / 1 skipped) → failures remaining are the known pre-existing baseline set: `test_anchor_definitions` declared-slug snapshot, `test_binding_model` management-skills text, `test_run_checks::test_c1` action-count, `test_team_view_degradation_contract` baseline text, `test_goal_store_write_boundary` writer tests, `test_goal_migration` old-path live scan, `test_seal_boundaries` registry/audit trio; plus baseline `test_confirmation_gates_sweep` (2), `test_skill_layer_visibility_guards` (1), `test_resident_backfill` (2), `test_no_retired_draw_skill_refs` (1), `test_criterion_subject::test_c19` (1), `test_run_skills_wiring` pin drift, `test_101_protected_paths` dated-snapshot.
- No canonical commit was created (user has not asked to commit). Working tree carries the remediation edits.

## 4. Open items / next actions

1. Re-run the team's audit (`/speckit.team run five-layer-alignment`) to produce a successor register and confirm: remaining partials (`D6-F003`, `D6-F005`, `D3-F006`, `D3-F010`, `D3-F014`, `D1-F011`, `D3-F003`, `D3-F002` closure), the routed gate-drift item, `run-checks` archived-team gap, and baseline test pins.
2. Contract decision on the docs exemption reason-pair (`exempt-flat-reference` / `recorded-exemption`) before the next `/speckit.docs` obligation run.
3. Decide the `001-unify-command-handoffs` legacy status question (still `Completed`, with backfilled tasks T004–T008 open honestly).
