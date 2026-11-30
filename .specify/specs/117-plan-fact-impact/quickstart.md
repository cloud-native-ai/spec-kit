# Quickstart — Plan Fact Impact Sweep & Expected Artifact Set

**Feature**: 117 | **Date**: 2026-11-30 | **Spec**: `.specify/specs/117-plan-fact-impact/requirements.md`

Execution-verify ledger for this file. Scenario 0 commands were executed at plan time and their real output is pasted. Scenarios 1–6 describe behavior of artifacts that do not exist until the implement stage lands them; each carries a per-scenario premise list (the facts the example rests on) and names the contract test that pins it after implementation. No expected result is pre-written for an artifact that does not exist yet.

## Scenario 0 — Pre-implementation baseline (executed 2026-11-30)

Command and real output (full transcript: `test-evidence/plan-baseline-scanner.txt`, `plan-baseline-mirrors.txt`, `plan-sweep-zero-hit-readings.txt`):

```console
$ python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0

$ python3 scripts/python/sync-mirrors.py --check   # tail
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)

$ grep -rn "Fact Impact Sweep" tests/ --include=*.py --include=*.md --include=*.sh
(no output)  exit=1
```

The other three section literals behave identically (zero hits each, exit=1; see the zero-hit evidence file). These readings are the stability baseline: after implementation the scanner total must still read 30 with 0 violations, mirror drift must remain zero on the touched pairs, and the four literals now appear only in the templates, the skill, the contract tests and fixtures this feature declares.

## Scenario 1 — Sweep a feature's facts before the plan is finalized

Premises: the plan template carries `[[STR-001]]` (landed by this feature); the feature under planning changes one token, one count and one wording; the test tree is `tests/`. Pinned by `tests/contract/test_plan_fact_impact_contract.py` after implementation.

1. Enumerate the fact classes and write one entry per fact: token, count, wording (add same-kind classes when the feature changes more).
2. For each fact, record the pattern and the test-tree scope, then actually run the search and paste the exact command and the complete hit list.
3. Classify every hit: `affected` when its assertion moves, `coincidental` with a named reason otherwise. An affected entry carries the test path (node id when selectable), the current pinned text and the expected re-pin line.
4. If a fact executes to zero hits, keep the entry with its pattern and command and write the explicit zero-hit reading.

Reference transcript shape (fixture rehearsal, `tests/fixtures/plan-fact-impact/`):

```text
### token — DEFAULT_RETRY_BUDGET
- pattern: `DEFAULT_RETRY_BUDGET`
- scope: tests/fixtures/plan-fact-impact/seeded/
- command: grep -rn "DEFAULT_RETRY_BUDGET" tests/fixtures/plan-fact-impact/seeded/
- hits:
  - tests/fixtures/plan-fact-impact/seeded/test_retry_budget.py:4 — affected
    current: assert DEFAULT_RETRY_BUDGET == 3
    expected re-pin: assert DEFAULT_RETRY_BUDGET == 5
```

## Scenario 2 — Finalize the expected artifact set at the plan checkpoint

Premises: the plan template carries `### Expected Artifact Set` inside `## Project Structure` (landed by this feature); the repository's standard lifecycle target is the feature registry plus the bound detail. Pinned by `tests/contract/test_expected_artifact_set_contract.py`.

1. List every artifact the spec creates or modifies: the standard stage members (requirements, plan, tasks, contracts, data-model, quickstart, verification — the review product's roster, owner: `.specify/skills/internal/review-feature-quality/SKILL.md` § Segment A — plus any additional stage documents the plan carries, e.g. research and feature-ref), feature deliveries (sources, tests/fixtures, mirrors, docs), every `affected` pinned test file from the sweep, and the lifecycle target.
2. Give each member a whole-file path, a category (`standard-spec-stage` / `feature-delivery` / `pinned-test` / `lifecycle-target`) and an action (`create` / `modify`).
3. Name the lifecycle target with its registration-rule owner; in a repository without such a declaration write the explicit `none` reading.
4. Deliberately omitting a standard member switches the declaration to the reduced form: give one reason per omitted member.

## Scenario 3 — Map both sources to owning task rows

Premises: tasks are generated after the plan is final; the tasks template carries `[[STR-003]]`. Pinned by `tests/contract/test_expected_artifact_set_contract.py`.

1. In `## Plan-Derived Coverage`, add one row per affected pinned test and one row per expected-artifact member.
2. Each row names the owning task id(s); the row's description produces, updates, or executes the re-pin.
3. If any entry has no owning row, the tasks document is not complete; add the row instead of dropping the entry.

## Scenario 4 — Project the plan into the feature detail

Premises: the feature-details template carries `[[STR-004]]`; the plan sections exist. Pinned by `tests/contract/test_planned_delivery_projection_contract.py`.

1. Write two pointer lines only: the expected artifact set (pointer + `standard` / `reduced`) and the sweep result (pointer + `affected: <n>` or `no hits`).
2. Do not copy member names, hit lines, assertion text or counts; the mechanical grep over the section must return zero.
3. A zero-hit feature writes `no hits` on the sweep line.

## Scenario 5 — Reduced set

Premises: a feature that intentionally omits a standard member. Pinned by the three plan fixtures (`plans/standard-set.plan.md`, `plans/reduced-set.plan.md`, `plans/missing-declaration.plan.md`) and the tasks-side fixture `tasks/reduced-set.tasks.md`.

1. Switch the declaration to the reduced form and give one reason per omitted standard member.
2. Tasks carries no row for an omitted member (`tasks/reduced-set.tasks.md` is the judged carrier).
3. The missing-declaration fixture is the anti-vacuity leg: the judgment helper must go red on it while staying green on the standard and reduced fixtures.

## Scenario 6 — Lifecycle target readings

Premises: the closure-registry-shaped fixture (`lifecycle/registry-fixture.md`), the plan naming it (`lifecycle/plan-with-target.md`), its tasks side (`lifecycle/tasks-with-registration.tasks.md`) and the no-target fixture (`lifecycle/plan-no-target.md`). Pinned by the same contract test module as Scenario 5 (`tests/contract/test_expected_artifact_set_contract.py`).

1. With a declared lifecycle target: the target appears as a standard member with its registration rule, and tasks adds its registration row (`lifecycle/tasks-with-registration.tasks.md` is the judged carrier).
2. Without one: the plan records the explicit `none` reading; silence never stands in for `none`.

## Teardown

Scenarios 1–6 create nothing outside the declared expected artifact set; the fixture rehearsal copies the seeded fixture into a temp directory and leaves the live tree untouched. Verify with `git status --porcelain` scoped to `tests/fixtures/plan-fact-impact/` after a rehearsal run.