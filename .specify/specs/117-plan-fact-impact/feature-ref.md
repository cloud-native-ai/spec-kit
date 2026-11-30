# Feature Reference — FR → Clause / SC → Evidence

**Feature**: 117 | **Spec**: `requirements.md`

| FR | Clause(s) | Deliverable |
|----|-----------|-------------|
| FR-001 | C-101, C-102, C-109 | plan template `[[STR-001]]`: mandatory, three fact classes, placement |
| FR-002 | C-103, C-104, C-111 | executed command + complete hits; explicit zero-hit reading; reproducibility |
| FR-003 | C-105, C-106, C-107, C-108 | hit classification; affected re-pin fields; source/mirror double-pin; record shape pointer |
| FR-004 | C-209, C-211 | tasks `[[STR-003]]`: every affected entry owns a row; unclaimed blocks completion |
| FR-005 | C-201, C-202, C-203, C-204 | plan `[[STR-002]]` inside Project Structure; member fields; reduced-set reasons; checkpoint timing |
| FR-006 | C-205, C-208 | derivation rule owner unchanged; declaration is its input; no second enumeration |
| FR-007 | C-206, C-207 | lifecycle target as standard member with registration rule; explicit `none` branch |
| FR-008 | C-209, C-210, C-211, C-212 | tasks coverage map: source, entry, owning row; no orphan entries |
| FR-009 | C-301…C-307 | feature-details `[[STR-004]]`: two pointer lines, zero copies, `no hits` |
| FR-010 | C-401…C-404 | create-plan mandatory steps + completion readings; no new workflow surface |
| FR-011 | C-110, C-307, C-405, C-407, C-408, C-409, C-410 | stability boundary: no new engine/gate, unchanged criteria, mirrors |
| FR-012 | C-406, C-407 | scanner patterns/exemptions untouched; total equals the recorded pre-change baseline (`test-evidence/plan-baseline-scanner.txt`; plan EP-003) |

| SC | Evidence | Source |
|----|----------|--------|
| SC-001 | seeded fixture sweep: planted hits fully enumerated, re-pin pairs present, recorded commands re-run to the same hit set | `tests/fixtures/plan-fact-impact/seeded/` + `test_plan_fact_impact_contract.py` |
| SC-002 | fixture tasks coverage map + implement rehearsal record: zero task rows added for declared members, zero unplanned re-pins | `tasks/standard-set.tasks.md` fixture + rehearsal record in `verification.md` |
| SC-003 | template/skill contract tests: each section/step present, red before the edit and green after (two-phase record) | four contract test modules + `verification.md` red/green notes |
| SC-004 | standard-set plan accepted; reduced-set plan accepted with reasons and no task rows (`tasks/reduced-set.tasks.md`); missing-declaration plan red; closure-registry fixture carries the target + registration row (`lifecycle/tasks-with-registration.tasks.md`); no-target plan writes `none` | `plans/*.plan.md`, `tasks/*.tasks.md`, `lifecycle/*` fixtures |
| SC-005 | mechanical diff vs pre-implementation baseline: allowed set = plan `[[STR-002]]` members frozen at baseline (expansion needs a recorded waiver in the data-model E-11 form) + spec dir + registry/detail; actual diff ⊆ allowed set; byte-identical outside; scanner total equals the recorded baseline both sides; plan-stage verdict unchanged | `git diff --name-status <baseline>..HEAD`, scanner and pre-analyze readings |
| SC-006 | instantiated feature-detail fixtures: two pointer lines; grep for member names / assertion text / counts returns zero; zero-hit fixture writes `no hits` | `feature-details/*.feature-detail.md` fixtures |

## Counts

- FR → clause coverage: 12/12 FRs mapped; clauses C-101…C-410 (43 clauses across four contracts: 12 + 14 + 7 + 10).
- SC → evidence coverage: 6/6 SCs mapped.
- Unmapped clauses: 0.