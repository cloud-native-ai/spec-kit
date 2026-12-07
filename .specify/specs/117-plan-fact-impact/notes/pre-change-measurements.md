# Pre-change measurements — Feature 117 implement stage

Captured 2026-12-07 before any implement-stage edit. Environment verdicts (CPython / pytest ladder / bash / git) stay in `tasks.md` § Environment Prerequisites by pointer; this file records the measurements T001 freezes. The pytest interpreter resolved at this stage is the pinned one (`SPECKIT_PYTHON=/usr/local/bin/python3`), as the prerequisites section declared.

**Baseline SHA**: `3c66a23db274261895ac49a3c4f48037bda2c5e0` — command: `git rev-parse HEAD` → `3c66a23db274261895ac49a3c4f48037bda2c5e0`.

## 1. Confirmation-gate scanner reading

Command: `python3 .specify/scripts/python/scan-confirmation-gates.py --summary`

Real output:

```text
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
```

The plan-time reading in `test-evidence/plan-baseline-scanner.txt` is the same triple (30 total; 22 / 7 / 1; 0 violations). Both readings are recorded as one comparison target for GATE-6 (a difference between the two readings is blocking).

## 2. Mirror drift

Command: `python3 scripts/python/sync-mirrors.py --check` → rc **0**

```text
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (440 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (137 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)
```

Zero drift on every pair; the four pairs this feature touches (plan / tasks / feature-details templates and the create-plan skill) are inside the zero-drift baseline.

## 3. Four zero-hit literal readings

Commands (one per literal; each with `--include=*.py --include=*.md --include=*.sh` over `tests/`):

```text
grep -rn "Fact Impact Sweep" tests/ --include=*.py --include=*.md --include=*.sh     -> rc=1, no output
grep -rn "Expected Artifact Set" tests/ --include=*.py --include=*.md --include=*.sh -> rc=1, no output
grep -rn "Plan-Derived Coverage" tests/ --include=*.py --include=*.md --include=*.sh -> rc=1, no output
grep -rn "Planned Delivery" tests/ --include=*.py --include=*.md --include=*.sh      -> rc=1, no output
```

All four match `test-evidence/plan-sweep-zero-hit-readings.txt` (explicit zero-hit readings, exit 1).

## 4. Clause markers (43)

Command: `for f in .specify/specs/117-plan-fact-impact/contracts/*.contract.md; do grep -cE '^\*\*C-[0-9]{3}\*\*' "$f"; done`

```text
contracts/expected-artifact-set.contract.md        14
contracts/fact-impact-sweep.contract.md            12
contracts/planned-delivery-projection.contract.md   7
contracts/plan-stage-workflow.contract.md          10
```

Sum = **43** line-anchored clause markers.

## 5. Expected Artifact Set member count and membership fingerprint

Command (count): `awk '/^### Expected Artifact Set/{f=1;next} f&&/^### /{exit} f&&/^\| `[^`]+` \|/' plan.md | wc -l` → **41**

Command (fingerprint): the 41 member paths extracted from the plan's `### Expected Artifact Set` table, sorted with `LC_ALL=C sort` (byte/codepoint order — the same locale discipline the coverage baseline header declares), one repo-relative path per LF-terminated line, no other bytes; `sha256sum` of that byte stream → **`e899e9883c503e38b5d1742f8856efb5ed0a738aee385f924279e87f282f4467`**

Frozen sorted member list (41 lines, UTF-8, one per line):

```text
.specify/features.md
.specify/features/117-plan-fact-impact.md
.specify/skills/internal/create-plan/SKILL.md
.specify/specs/117-plan-fact-impact/contracts/expected-artifact-set.contract.md
.specify/specs/117-plan-fact-impact/contracts/fact-impact-sweep.contract.md
.specify/specs/117-plan-fact-impact/contracts/planned-delivery-projection.contract.md
.specify/specs/117-plan-fact-impact/contracts/plan-stage-workflow.contract.md
.specify/specs/117-plan-fact-impact/data-model.md
.specify/specs/117-plan-fact-impact/feature-ref.md
.specify/specs/117-plan-fact-impact/plan.md
.specify/specs/117-plan-fact-impact/quickstart.md
.specify/specs/117-plan-fact-impact/requirements.md
.specify/specs/117-plan-fact-impact/research.md
.specify/specs/117-plan-fact-impact/tasks.md
.specify/specs/117-plan-fact-impact/verification.md
.specify/templates/feature-details-template.md
.specify/templates/plan-template.md
.specify/templates/tasks-template.md
skills/internal/create-plan/SKILL.md
templates/feature-details-template.md
templates/plan-template.md
templates/tasks-template.md
tests/contract/test_expected_artifact_set_contract.py
tests/contract/test_plan_fact_impact_contract.py
tests/contract/test_planned_delivery_projection_contract.py
tests/contract/test_plan_stage_workflow_contract.py
tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md
tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md
tests/fixtures/plan-fact-impact/fixture_support.py
tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md
tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md
tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md
tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md
tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md
tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md
tests/fixtures/plan-fact-impact/plans/standard-set.plan.md
tests/fixtures/plan-fact-impact/seeded/tracked/feature.py
tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py
tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md
tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md
tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md
```

This sorted list plus the digest is the frozen set the T029 containment check compares against (serialization owner: data-model I-13). Affected pinned tests = 0 (plan § Fact Impact Sweep); no `pinned-test` member exists.

## 6. Absent-deliverables set at capture

Command: `ls tests/contract/test_plan_fact_impact_contract.py tests/contract/test_expected_artifact_set_contract.py tests/contract/test_planned_delivery_projection_contract.py tests/contract/test_plan_stage_workflow_contract.py tests/fixtures/plan-fact-impact .specify/specs/117-plan-fact-impact/notes`

Real output: all six paths `No such file or directory`. `coverage-baseline.txt` (frozen at tasks stage) and `baseline-failed.txt` (this stage's single full-suite capture) exist and are not part of the absent set.

## 7. Pre-change plan-stage gate verdict

Reading owner: `test-evidence/plan-pre-analyze.txt` (the same-input "before" reading for C-405/SC-005):

```text
pre-analyze-check: stage=plan decision=pass errors=0 advisories=32 waived=0
```

T026 re-runs the same command on the same input after the changes and must record an identical decision beside this reading.