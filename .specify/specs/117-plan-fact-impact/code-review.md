# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `117-plan-fact-impact` |
| **基准** | `3c66a23db274261895ac49a3c4f48037bda2c5e0` (`3c66a23db`) |
| **目标** | `6e2a7493a5dd766785c92ef5d898656543fb5e5b` (`6e2a7493a`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-07T10:20:35Z` |

## 变更概览

```
 .specify/features.md                               |    4 +-
 .specify/features/117-plan-fact-impact.md          |   13 +-
 .specify/skills/internal/create-plan/SKILL.md      |    9 +
 .../specs/117-plan-fact-impact/baseline-failed.txt |  226 +
 .../117-plan-fact-impact/coverage-baseline.txt     |    1 +
 .../notes/pre-change-measurements.md               |  133 +
 .../117-plan-fact-impact/notes/quickstart-run.md   |   59 +
 .../notes/red-first-evidence.md                    |   35 +
 .specify/specs/117-plan-fact-impact/tasks.md       |   68 +-
 .../test-evidence/clause-coverage-implement.txt    |  814 +++
 .../test-evidence/completion-gates.txt             |   49 +
 .../test-evidence/current-touched-failed-names.txt |   19 +
 .../test-evidence/implement-baseline-full.txt      | 7485 ++++++++++++++++++++
 .../test-evidence/post-plan-gate.txt               |    2 +
 .../test-evidence/pre-analyze-tasks.txt            |    7 +-
 .../test-evidence/red-t010-names.txt               |   11 +
 .../test-evidence/red-t010.txt                     |  303 +
 .../test-evidence/red-t014-names.txt               |   11 +
 .../test-evidence/red-t014.txt                     |  324 +
 .../test-evidence/red-t019-names.txt               |    6 +
 .../test-evidence/red-t019.txt                     |  164 +
 .../test-evidence/red-t023-names.txt               |    4 +
 .../test-evidence/red-t023.txt                     |  118 +
 .../test-evidence/sc002-rehearsal.txt              |   22 +
 .../test-evidence/sc003-four-modules.txt           |    7 +
 .../test-evidence/sc004-fixture-judgments.txt      |   13 +
 .../test-evidence/sc005-containment-read.txt       |   14 +
 .../test-evidence/seeded-fixture.txt               |    7 +
 .../test-evidence/smoke-117.txt                    |    7 +
 .../test-evidence/stability-boundaries.txt         |   65 +
 .../test-evidence/stability-containment.txt        |  110 +
 .../test-evidence/tasks-validator.txt              |    4 +-
 .../test-evidence/test-runs.md                     |   20 +
 .../test-evidence/touched-regression.txt           |  589 ++
 .../test-evidence/us-workflow-green.txt            |    7 +
 .../test-evidence/us1-green.txt                    |    7 +
 .../test-evidence/us2-green.txt                    |    7 +
 .../test-evidence/us3-green.txt                    |    7 +
 .../test-evidence/verification-input.md            |   25 +
 .../specs/117-plan-fact-impact/verification.md     |  101 +
 .specify/templates/feature-details-template.md     |    9 +
 .specify/templates/plan-template.md                |   47 +
 .specify/templates/tasks-template.md               |   13 +
 skills/internal/create-plan/SKILL.md               |    9 +
 templates/feature-details-template.md              |    9 +
 templates/plan-template.md                         |   47 +
 templates/tasks-template.md                        |   13 +
 .../test_expected_artifact_set_contract.py         |  276 +
 tests/contract/test_plan_fact_impact_contract.py   |  236 +
 .../contract/test_plan_stage_workflow_contract.py  |  161 +
 .../test_planned_delivery_projection_contract.py   |  201 +
 .../feature-details/no-hits.feature-detail.md      |   32 +
 .../feature-details/with-hits.feature-detail.md    |   34 +
 tests/fixtures/plan-fact-impact/fixture_support.py |  531 ++
 .../plan-fact-impact/lifecycle/plan-no-target.md   |   29 +
 .../plan-fact-impact/lifecycle/plan-with-target.md |   30 +
 .../plan-fact-impact/lifecycle/registry-fixture.md |    9 +
 .../lifecycle/tasks-with-registration.tasks.md     |   23 +
 .../plans/missing-declaration.plan.md              |   28 +
 .../plan-fact-impact/plans/reduced-set.plan.md     |   71 +
 .../plan-fact-impact/plans/standard-set.plan.md    |   68 +
 .../plan-fact-impact/seeded/tracked/feature.py     |   13 +
 .../seeded/tracked/test_feature.py                 |   22 +
 .../plan-fact-impact/tasks/reduced-set.tasks.md    |   36 +
 .../plan-fact-impact/tasks/standard-set.tasks.md   |   38 +
 .../tasks/unclaimed-member.tasks.md                |   37 +
 66 files changed, 12859 insertions(+), 40 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] tests/contract/test_expected_artifact_set_contract.py (Line 158)

> The C-207 leg `assert re.search(r"Lifecycle target[^\n]*present", norm(spec_plan))` cannot distinguish `present` from `none`: `norm()` collapses every newline to a single space, so `[^\n]*` is unbounded and any later occurrence of the word "present" in the section satisfies it. Probed: the text `Lifecycle target (E-7): **none** — the repository declares no surface that is present for every feature.` matches. The leg never calls `fx.lifecycle_reading(spec_plan)`, which returns `None` for this feature's own plan.md (it writes `Lifecycle target (E-7): **present**`, not `**Lifecycle target**: present`); `fx.expected_set_problems` on that plan returns two problems (form `None`, missing lifecycle reading). The loose regex is what keeps the leg green, so the "silence is not none" guard it claims to prove is not enforced.

<sub>18:26:25</sub>


### 🟢 [SUGGESTION] tests/contract/test_expected_artifact_set_contract.py (Line 111)

> `assert "`create` or `modify`" in body or "create" in body and "modify" in body` — Python binds `and` tighter, so this is `A or (B and C)`, and the fallback makes the precise clause redundant: the template could drop the closed-pair sentence entirely and the assertion would still pass. The same pattern appears at tests/contract/test_planned_delivery_projection_contract.py:104.

<sub>18:26:25</sub>


### 🟢 [SUGGESTION] tests/fixtures/plan-fact-impact/fixture_support.py (Line 341)

> `subprocess.run(fact["command"], shell=True, cwd=str(root), capture_output=True, text=True)` executes a command string regex-extracted from a markdown fixture, with no allowlist and no `timeout=`. The repo's ruff gate selects S602/S604/S605 but deliberately does not lint `tests/`, so nothing flags this. A prefix check (the command must start with `grep `) and a timeout would bound both the injection surface and a hung suite.

<sub>18:26:25</sub>


### 🟢 [SUGGESTION] tests/fixtures/plan-fact-impact/fixture_support.py (Line 205)

> `sweep_bodies = h2_bodies(plan_text, SWEEP_HEADING)` / `if sweep_bodies:` silently skips the affected/coincidental-vs-member cross-check when a plan carries no sweep section at all — `expected_set_problems` returns `[]` for `lifecycle/plan-no-target.md`, which has no `## Fact Impact Sweep`. Since the template makes the sweep mandatory, a plan that omits the whole section passes this judgment helper, and no red fixture covers "declaration present, sweep missing".

<sub>18:26:25</sub>


### 🟢 [SUGGESTION] tests/contract/test_plan_fact_impact_contract.py (Line 192)

> The "unfiltered recompute" builds `grep -rn --exclude-dir=__pycache__ "<pattern>" <scope>`, dropping every other flag the recorded command carried and hardcoding one exclusion. It is therefore not a faithful unfiltered recompute of the recorded search; a future recorded command using `-i`, `--exclude` or `-E` would make this leg silently test a different search than the one the plan documents.

<sub>18:26:25</sub>


### 🟢 [SUGGESTION] tests/fixtures/plan-fact-impact/fixture_support.py (Line 527)

> `residual = re.sub(r"`[^`]*plan\.md`", "", residual)` then `if re.search(r"\\d", residual)` rejects any digit anywhere in the projection section, but plan paths are stripped only when backticked. An unbackticked pointer (`.specify/specs/117-plan-fact-impact/plan.md`) leaves `117` behind and produces a false "a count is copied into the projection" violation.

<sub>18:26:52</sub>


### 🟢 [SUGGESTION] tests/contract/test_planned_delivery_projection_contract.py (Line 188)

> `test_c306_mechanical_grep_over_the_section_is_zero` re-implements the member-path and assertion-text halves of `fx.projection_copy_violations` inline while omitting its hit-locator and residual-digit halves. Two copies of the same rule can drift; calling the helper and asserting the two extra invariants separately would keep one owner.

<sub>18:26:52</sub>


### 🟢 [SUGGESTION] tests/contract/test_expected_artifact_set_contract.py (Line 194)

> The orphan-row rule (`claimed_members - set(member_paths)`) and the "coincidental hit declared as a pinned-test member" rule in `expected_set_problems` are both implemented but have no red fixture — `unclaimed-member.tasks.md` covers only the unclaimed direction. A regression that stops rejecting orphan rows would leave every leg green.

<sub>18:26:52</sub>


### 🟢 [SUGGESTION] tests/contract/test_expected_artifact_set_contract.py (Line 48)

> `_load_support`, `read`, `norm` and `h2_headings` are copy-pasted across three of the four modules, and `h2_headings` duplicates the function `fixture_support.py` already exports at line 69. A `tests/contract/conftest.py` fixture (or importing the helper's version) would give one owner.

<sub>18:26:52</sub>


### ⚪ [NITPICK] tests/fixtures/plan-fact-impact/fixture_support.py (Line 400)

> The "unparsable rows" heuristic is doubly redundant and asymmetric: `data_like` already excludes headers starting with `| #` and separators, then `len(data_like) - len(header_like)` subtracts headers a second time, and `COVERAGE_ROW_RE.match(line.rstrip() + "\\n")` is applied to the unstripped line while `table_lines` filters on `line.strip()`. An indented table row would be counted as data and reported unparsable. Harmless on the current fixtures (`coverage_problems` returns `[]` on them).

<sub>18:26:52</sub>


### ⚪ [NITPICK] tests/fixtures/plan-fact-impact/fixture_support.py (Line 429)

> `except LookupError: member_paths = []` turns a plan carrying two `### Expected Artifact Set` subsections into an empty member list, so every `expected-artifact` row is reported as "orphan expected-artifact row" instead of a precise duplicate-declaration message.

<sub>18:26:52</sub>


### ⚪ [NITPICK] tests/contract/test_plan_fact_impact_contract.py (Line 186)

> `assert rc == 0` cannot judge a zero-hit fact: `grep` exits 1 when nothing matches, so the re-run leg would fail on exactly the case the sweep contract explicitly supports. No current fixture exercises it, so this is latent rather than active.

<sub>18:26:52</sub>


### 👍 [PRAISE] tests/contract/test_plan_fact_impact_contract.py (Line 181)

> Re-running each recorded command and asserting the per-path hit counts equal the enumerated hits is a genuinely strong contract — all three facts (filtered and unfiltered) reproduce their counts exactly. Pairing it with anti-vacuity red fixtures (`missing-declaration.plan.md`, `unclaimed-member.tasks.md`) that produce the expected problem strings is good discipline.

<sub>18:26:52</sub>


### 🟠 [IMPORTANT] tests/fixtures/plan-fact-impact/fixture_support.py (Line 316)

> sweep_problems() rejects the exact shape the shipped template and C-104/FR-002 mandate: `if not fact["hits"]: problems.append(... "no hit entry (a zero-hit fact keeps the entry)")` judges any fact whose hits list is empty as a defect, so an explicit zero-hit reading — which templates/plan-template.md itself requires ("A fact searched to zero hits keeps its entry with the pattern and the executed command and writes the explicit zero-hit reading") — is always red. No fixture and no leg exercises a zero-hit fact, so the contradiction is uncaught. Probed against this feature's own plan.md, which records four explicit zero-hit facts (F1–F4), sweep_problems returns 25 problems. The same call also mis-parses the sweep section's H3 headings (Documentation (this spec) / Source Code (repository root) / Expected Artifact Set / Mirror Obligations) as sweep facts and reports "mandatory fact classes not enumerated: count, wording" unconditionally, contradicting data-model.md V-1's conditional wording ("the first three are mandatory when the feature changes such a fact"). Fix: parse an explicit zero-hit marker as an accepted form, add a zero-hit fixture leg, and scope the fact parser to `### ` fact headings.

<sub>18:27:36</sub>


### 🟠 [IMPORTANT] templates/tasks-template.md (Line 89)

> The shipped `## Plan-Derived Coverage` header is 6 columns (`# / Source / Entry / Action / Owning task(s) / Note`) but this feature's own tasks.md:44 uses 7 (`# / Source / Entry (repo-relative) / Category / Action / Owning task(s) / Note`), so fixture_support.coverage_problems() parses 0 rows from the real artifact: `coverage_problems(tasks, plan)` on this feature's own plan.md + tasks.md returns 43 problems — "coverage map carries no rows", "coverage map carries unparsable rows", and all 41 declared members reported uncovered. The substance of DoD-6/GATE-3 (41/41 covered, 0 orphans) is true when hand-parsed, but nothing in this delta machine-verifies it, and the shipped template, the shipped helper and the feature's own instance are three disagreeing shapes. Fix: align the template column set with the artifact (or make COVERAGE_ROW_RE accept the optional Category column) and add a leg that runs coverage_problems() against the real plan.md/tasks.md.

<sub>18:27:36</sub>




> **未提交范围（未评审）**: 4 个未提交路径未计入本次评审对象（.specify/specs/117-plan-fact-impact/test-evidence/test-runs.md, .specify/specs/117-plan-fact-impact/test-evidence/review-smoke.txt, .specify/specs/117-plan-fact-impact/test-evidence/review-touched-failed-names.txt, .specify/specs/117-plan-fact-impact/test-evidence/review-touched-regression.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=3c66a23db274261895ac49a3c4f48037bda2c5e0
head=6e2a7493a5dd766785c92ef5d898656543fb5e5b
base_source=explicit
renderer=text
changed_files=66
judged_files=27
skipped_files=39
gap_files=0
lines_added=2031
lines_deleted=0
file.01.path=.specify/features.md
file.01.verdict=skipped
file.01.reason=non-code-file
file.02.path=.specify/features/117-plan-fact-impact.md
file.02.verdict=skipped
file.02.reason=non-code-file
file.03.path=.specify/skills/internal/create-plan/SKILL.md
file.03.verdict=reviewed
file.04.path=.specify/specs/117-plan-fact-impact/baseline-failed.txt
file.04.verdict=skipped
file.04.reason=non-code-file
file.05.path=.specify/specs/117-plan-fact-impact/coverage-baseline.txt
file.05.verdict=skipped
file.05.reason=non-code-file
file.06.path=.specify/specs/117-plan-fact-impact/notes/pre-change-measurements.md
file.06.verdict=skipped
file.06.reason=non-code-file
file.07.path=.specify/specs/117-plan-fact-impact/notes/quickstart-run.md
file.07.verdict=skipped
file.07.reason=non-code-file
file.08.path=.specify/specs/117-plan-fact-impact/notes/red-first-evidence.md
file.08.verdict=skipped
file.08.reason=non-code-file
file.09.path=.specify/specs/117-plan-fact-impact/tasks.md
file.09.verdict=skipped
file.09.reason=non-code-file
file.10.path=.specify/specs/117-plan-fact-impact/test-evidence/clause-coverage-implement.txt
file.10.verdict=skipped
file.10.reason=non-code-file
file.11.path=.specify/specs/117-plan-fact-impact/test-evidence/completion-gates.txt
file.11.verdict=skipped
file.11.reason=non-code-file
file.12.path=.specify/specs/117-plan-fact-impact/test-evidence/current-touched-failed-names.txt
file.12.verdict=skipped
file.12.reason=non-code-file
file.13.path=.specify/specs/117-plan-fact-impact/test-evidence/implement-baseline-full.txt
file.13.verdict=skipped
file.13.reason=non-code-file
file.14.path=.specify/specs/117-plan-fact-impact/test-evidence/post-plan-gate.txt
file.14.verdict=skipped
file.14.reason=non-code-file
file.15.path=.specify/specs/117-plan-fact-impact/test-evidence/pre-analyze-tasks.txt
file.15.verdict=skipped
file.15.reason=non-code-file
file.16.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t010-names.txt
file.16.verdict=skipped
file.16.reason=non-code-file
file.17.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t010.txt
file.17.verdict=skipped
file.17.reason=non-code-file
file.18.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t014-names.txt
file.18.verdict=skipped
file.18.reason=non-code-file
file.19.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t014.txt
file.19.verdict=skipped
file.19.reason=non-code-file
file.20.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t019-names.txt
file.20.verdict=skipped
file.20.reason=non-code-file
file.21.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t019.txt
file.21.verdict=skipped
file.21.reason=non-code-file
file.22.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t023-names.txt
file.22.verdict=skipped
file.22.reason=non-code-file
file.23.path=.specify/specs/117-plan-fact-impact/test-evidence/red-t023.txt
file.23.verdict=skipped
file.23.reason=non-code-file
file.24.path=.specify/specs/117-plan-fact-impact/test-evidence/sc002-rehearsal.txt
file.24.verdict=skipped
file.24.reason=non-code-file
file.25.path=.specify/specs/117-plan-fact-impact/test-evidence/sc003-four-modules.txt
file.25.verdict=skipped
file.25.reason=non-code-file
file.26.path=.specify/specs/117-plan-fact-impact/test-evidence/sc004-fixture-judgments.txt
file.26.verdict=skipped
file.26.reason=non-code-file
file.27.path=.specify/specs/117-plan-fact-impact/test-evidence/sc005-containment-read.txt
file.27.verdict=skipped
file.27.reason=non-code-file
file.28.path=.specify/specs/117-plan-fact-impact/test-evidence/seeded-fixture.txt
file.28.verdict=skipped
file.28.reason=non-code-file
file.29.path=.specify/specs/117-plan-fact-impact/test-evidence/smoke-117.txt
file.29.verdict=skipped
file.29.reason=non-code-file
file.30.path=.specify/specs/117-plan-fact-impact/test-evidence/stability-boundaries.txt
file.30.verdict=skipped
file.30.reason=non-code-file
file.31.path=.specify/specs/117-plan-fact-impact/test-evidence/stability-containment.txt
file.31.verdict=skipped
file.31.reason=non-code-file
file.32.path=.specify/specs/117-plan-fact-impact/test-evidence/tasks-validator.txt
file.32.verdict=skipped
file.32.reason=non-code-file
file.33.path=.specify/specs/117-plan-fact-impact/test-evidence/test-runs.md
file.33.verdict=skipped
file.33.reason=non-code-file
file.34.path=.specify/specs/117-plan-fact-impact/test-evidence/touched-regression.txt
file.34.verdict=skipped
file.34.reason=non-code-file
file.35.path=.specify/specs/117-plan-fact-impact/test-evidence/us-workflow-green.txt
file.35.verdict=skipped
file.35.reason=non-code-file
file.36.path=.specify/specs/117-plan-fact-impact/test-evidence/us1-green.txt
file.36.verdict=skipped
file.36.reason=non-code-file
file.37.path=.specify/specs/117-plan-fact-impact/test-evidence/us2-green.txt
file.37.verdict=skipped
file.37.reason=non-code-file
file.38.path=.specify/specs/117-plan-fact-impact/test-evidence/us3-green.txt
file.38.verdict=skipped
file.38.reason=non-code-file
file.39.path=.specify/specs/117-plan-fact-impact/test-evidence/verification-input.md
file.39.verdict=skipped
file.39.reason=non-code-file
file.40.path=.specify/specs/117-plan-fact-impact/verification.md
file.40.verdict=skipped
file.40.reason=non-code-file
file.41.path=.specify/templates/feature-details-template.md
file.41.verdict=reviewed
file.42.path=.specify/templates/plan-template.md
file.42.verdict=reviewed
file.43.path=.specify/templates/tasks-template.md
file.43.verdict=reviewed
file.44.path=skills/internal/create-plan/SKILL.md
file.44.verdict=reviewed
file.45.path=templates/feature-details-template.md
file.45.verdict=reviewed
file.46.path=templates/plan-template.md
file.46.verdict=reviewed
file.47.path=templates/tasks-template.md
file.47.verdict=reviewed
file.48.path=tests/contract/test_expected_artifact_set_contract.py
file.48.verdict=reviewed
file.49.path=tests/contract/test_plan_fact_impact_contract.py
file.49.verdict=reviewed
file.50.path=tests/contract/test_plan_stage_workflow_contract.py
file.50.verdict=reviewed
file.51.path=tests/contract/test_planned_delivery_projection_contract.py
file.51.verdict=reviewed
file.52.path=tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md
file.52.verdict=reviewed
file.53.path=tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md
file.53.verdict=reviewed
file.54.path=tests/fixtures/plan-fact-impact/fixture_support.py
file.54.verdict=reviewed
file.55.path=tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md
file.55.verdict=reviewed
file.56.path=tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md
file.56.verdict=reviewed
file.57.path=tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md
file.57.verdict=reviewed
file.58.path=tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md
file.58.verdict=reviewed
file.59.path=tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md
file.59.verdict=reviewed
file.60.path=tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md
file.60.verdict=reviewed
file.61.path=tests/fixtures/plan-fact-impact/plans/standard-set.plan.md
file.61.verdict=reviewed
file.62.path=tests/fixtures/plan-fact-impact/seeded/tracked/feature.py
file.62.verdict=reviewed
file.63.path=tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py
file.63.verdict=reviewed
file.64.path=tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md
file.64.verdict=reviewed
file.65.path=tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md
file.65.verdict=reviewed
file.66.path=tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md
file.66.verdict=reviewed
<!-- coverage-receipt:end -->
