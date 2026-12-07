# Red-first evidence — Feature 117 implement stage

One slot per planned red-first leg. Each slot records the command, the real output and the exit status of the failing (red) run, then of the green run that turns it green. Test executions go through the single entry `scripts/bash/run-tests.sh` with the pinned interpreter `SPECKIT_PYTHON=/usr/local/bin/python3` (§ Environment Prerequisites, tasks.md; 2026-11-30). The failing-test baseline name list and its capture/comparison form are owned by `/speckit.implement` § **Test runs** — this file only points at that owner and at `baseline-failed.txt`; it does not restate the comparison form.

## Slot 1 — sweep contract (C-101…C-112)

- test module: `tests/contract/test_plan_fact_impact_contract.py`
- red command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q --names-out .specify/specs/117-plan-fact-impact/test-evidence/red-t010-names.txt` (2026-12-07)
- red output / exit status: **11 failed, 5 passed** — exit **1**; the 11 template legs fail because `templates/plan-template.md` carries no `## Fact Impact Sweep` section (all errors read `expected exactly one '## Fact Impact Sweep' section, found 0`); the five fixture legs (shape, command re-runs, affected fields, planted-hit enumeration, unfiltered scope control) pass. Failing names: `test-evidence/red-t010-names.txt`; complete output: `test-evidence/red-t010.txt`.
- green command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q` (2026-12-07)
- green output / exit status: **16 passed** — exit **0**; complete output: `test-evidence/us1-green.txt`.

## Slot 2 — expected-set contract (C-201…C-214)

- test module: `tests/contract/test_expected_artifact_set_contract.py`
- red command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_expected_artifact_set_contract.py -q --names-out .specify/specs/117-plan-fact-impact/test-evidence/red-t014-names.txt` (2026-12-07)
- red output / exit status: **11 failed, 8 passed** — exit **1**; the 11 template legs fail because `templates/plan-template.md` carries no `### Expected Artifact Set` and `templates/tasks-template.md` carries no `## Plan-Derived Coverage` (errors read `found 0`), while the plan-template H2 sequence lacks the new `## Fact Impact Sweep` H2; the eight fixture legs (three plan fixtures, three tasks fixtures, two lifecycle readings) pass. Failing names: `test-evidence/red-t014-names.txt`; complete output: `test-evidence/red-t014.txt`.
- green command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_expected_artifact_set_contract.py -q` (2026-12-07)
- green output / exit status: **19 passed** — exit **0**; complete output: `test-evidence/us2-green.txt`. In-passing correction disclosed: the C-207 leg first asserted the fixture helper's canonical lifecycle form against the pre-existing plan artifact, whose line reads `Lifecycle target (E-7): **present**`; corrected (before green) to assert that reading textually. No artifact was changed for the correction.

## Slot 3 — projection contract (C-301…C-307)

- test module: `tests/contract/test_planned_delivery_projection_contract.py`
- red command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_planned_delivery_projection_contract.py -q --names-out .specify/specs/117-plan-fact-impact/test-evidence/red-t019-names.txt` (2026-12-07)
- red output / exit status: **6 failed, 3 passed** — exit **1**; the six template legs fail because `templates/feature-details-template.md` carries no `## Planned Delivery` section (`expected exactly one '## Planned Delivery' section, found 0`); the three fixture legs (with-hits, no-hits, mechanical zero-copy grep) pass. Failing names: `test-evidence/red-t019-names.txt`; complete output: `test-evidence/red-t019.txt`.
- green command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_planned_delivery_projection_contract.py -q` (2026-12-07)
- green output / exit status: **9 passed** — exit **0**; complete output: `test-evidence/us3-green.txt`. In-passing corrections disclosed (both test-side, before green): the C-307 leg's transition-table extraction was scoped to the state-machine subsection (the earlier draft read the whole file and swept the placeholder glossary), and the pinned H2 literal was corrected to the template's actual `## Validation Checklist (To be removed after instantiation)` heading.

## Slot 4 — workflow contract (C-401…C-405)

- test module: `tests/contract/test_plan_stage_workflow_contract.py`
- red command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_stage_workflow_contract.py -q --names-out .specify/specs/117-plan-fact-impact/test-evidence/red-t023-names.txt` (2026-12-07)
- red output / exit status: **4 failed** — exit **1**; all four legs fail because `skills/internal/create-plan/SKILL.md` carries no `### Step 4.6` (the step list holds six headings, not seven; the obligation text does not exist). Failing names: `test-evidence/red-t023-names.txt`; complete output: `test-evidence/red-t023.txt`.
- green command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_stage_workflow_contract.py -q` (2026-12-07)
- green output / exit status: **4 passed** — exit **0**; complete output: `test-evidence/us-workflow-green.txt`. Completion readings recorded: sweep result = `no hits` for the four new literals / `affected: 0` for owner-path hits (plan § Fact Impact Sweep); expected-artifact-set reading = declaration form `standard` plus lifecycle-target reading `present`. Plan-stage gate re-read on the same input: `decision=pass errors=0 advisories=6` vs the pre-change `decision=pass errors=0 advisories=32` (the advisory count fell because the previously missing deliverable paths now exist; the decision is identical — complete output `test-evidence/post-plan-gate.txt`).