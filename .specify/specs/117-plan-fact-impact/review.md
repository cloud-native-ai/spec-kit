# Specification-Driven Development (SDD) Process Review Report: Plan Fact Impact Sweep & Expected Artifact Set

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 117 |
| Requirement Key | `117-plan-fact-impact` |
| Requirement Name | Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集） |
| Related Feature | 117 Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集） |
| Repository | `117-plan-fact-impact` (git worktree of `spec-kit`) |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git`, `git@github.com:cloud-native-ai/spec-kit.git`, `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`, `git@github.com:github/spec-kit.git` (`origin` is the UPSTREAM project and does not contain these commits) |
| Reachability of COMMIT_SHA | **UNRESOLVABLE** — `git branch -r --contains HEAD` is empty; the commit is unpushed, so **no URL citation in this report resolves**. Every location below is a repo-relative path plus an absolute path; recover a blob with `git show 6e2a7493a:<repo-relative-path>` |
| Branch | `117-plan-fact-impact` |
| Commit SHA | `6e2a7493a5dd766785c92ef5d898656543fb5e5b` (short: `6e2a7493a`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/117-plan-fact-impact` |
| Review Date | 2026-12-07 |
| Reviewer (Agent) | Qoder (Qiming Liu (John)) — `/speckit.review` composed run, round 1 |
| Environment | Linux 5.10.134 x64; bash 4.4.20; git 2.43.5; CPython 3.11.11 (`SPECKIT_PYTHON=/usr/local/bin/python3`); pytest 8.4.2 via `scripts/bash/run-tests.sh`; no container runtime, no network |
| spec-kit Source Snapshot | `/storage/project/cloud-native-ai/spec-kit` @ `5d79f883c865e408ddadea83eae3303ebbe8ae4e` (`.specify/source.json`, stamped `20261124T122737Z`) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| `requirements.md` | 192 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/117-plan-fact-impact/.specify/specs/117-plan-fact-impact/requirements.md` | 12 FR / 6 SC / 4 STR; two plan-period declarations made mandatory |
| `plan.md` | 285 | `…/.specify/specs/117-plan-fact-impact/plan.md` | 41-member Expected Artifact Set, 5-fact sweep, EP-001…EP-008 |
| `tasks.md` | 379 | `…/.specify/specs/117-plan-fact-impact/tasks.md` | 33 rows all `[X]`, 41 Plan-Derived Coverage rows, 43 `[green:]` claims |
| `data-model.md` | 157 | `…/.specify/specs/117-plan-fact-impact/data-model.md` | E-1…E-11, I-1…I-15, V-1…V-4; document-embedded records only |
| `quickstart.md` | 93 | `…/.specify/specs/117-plan-fact-impact/quickstart.md` | Scenarios 0–6 + teardown; Scenario 0 executed at plan time |
| `research.md` | 67 | `…/.specify/specs/117-plan-fact-impact/research.md` | D-1…D-8, R-1…R-3, five baseline readings |
| `feature-ref.md` | 32 | `…/.specify/specs/117-plan-fact-impact/feature-ref.md` | FR 12/12 and SC 6/6 mapped; 0 unmapped clauses |
| `verification.md` | 100 | `…/.specify/specs/117-plan-fact-impact/verification.md` | SC-001…SC-006 `pass`, smoke record, 6 sha256-bound evidence rows |
| `contracts/` | 156 | `…/.specify/specs/117-plan-fact-impact/contracts/` | 4 files, 43 clause markers (14 + 12 + 7 + 10) |
| `code-review.md` | — | `…/.specify/specs/117-plan-fact-impact/code-review.md` | Code-segment record written by this run (triage `run`) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Requirements scaffold + flow-class declaration + requirements (12 FR / 6 SC) | `58624f908`, `86f139e38`, `cf67ff568` | none |
| 2 | Clarify — Feature 117 bound; A-05 lifecycle-target premise corrected | `7753042fb`; `requirements.md` § Clarifications QA-8/QA-9 | none |
| 3 | Plan — `plan.md` + `research.md` + `data-model.md` + 4 contracts + `quickstart.md` + `feature-ref.md`; Draft → Planned | `04b80218b` | none |
| 4 | Tasks — 33 rows, 43-clause green partition | `98c0ee6cc` | none |
| 5 | Checklist — 40 requirements-quality items | `3357d047a` | none |
| 6 | Analyze round 1 — `NOT-READY: 2 CRITICAL / 4 HIGH` | `cba375325`; `test-evidence/analyze-report.md` | none |
| 7 | Analyze repair rounds 1 and 2 + records | `cc6d5448f`, `935093941`, `10511584b` | none |
| 8 | Analyze round 3 (resumed after an aborted attempt) + repair 3 | `1c0e0b38e`, `57046a98b`; `analyze3-report.md:6` "resumes a prior round-3 attempt whose wrap-up records exist but whose report file was never written" | **yes** — see F7 |
| 9 | Analyze round 4 — same-author gate self-adjudicated "does not fire" | `3c66a23db`; `analyze4-report.md:12` | **yes** — see F6 |
| 10 | **Review base** — analyze round 4 records and report | `3c66a23db274261895ac49a3c4f48037bda2c5e0` | — |
| 11 | Implement — fixture tree + judgment helpers | `d444eba94` | none |
| 12 | Implement — `## Fact Impact Sweep` + `### Expected Artifact Set` in `templates/plan-template.md` | `253e9f7b9` | none |
| 13 | Implement — `## Planned Delivery` in `templates/feature-details-template.md` | `0baab062c` | none |
| 14 | Implement — `### Step 4.6` in `skills/internal/create-plan/SKILL.md` | `41c1211fe` (`verification.md` `post_change_commit`) | none |
| 15 | Implement — evidence, notes, verification records | `3d014497e` | none |
| 16 | Implement — feature integration Planned → Implemented | `94abfd5bb` | none |
| 17 | Post-close containment re-read records `changed_outside_allowed=34` beside "no drift introduced" | `a0b4f1473`; `test-evidence/stability-containment.txt:94,100` | **yes** — see F2 |
| 18 | Two corrections of that reading | `a74aafcb0`, `86f00ba03` | **yes** — see F2 |
| 19 | Completion-gate re-validation transcript (9 gate headings, `untracked=1`) | `3febab5e6` | none |
| 20 | **Review head** — the same transcript is edited: GATE-2 and GATE-3 deleted, `untracked=1` rewritten to prose | `6e2a7493a`; `git diff 3febab5e6..6e2a7493a -- …/completion-gates.txt` | **yes** — see F1 |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 16 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 8 | Quality-of-life. Compounding gains across many specs. |

The roll-up counts the `P0`/`P1`/`P2` family across the three segments that emit it (process, artifact, implementation). The code segment's six-level family is a different family and is **not** counted here; its counts live in `code-review.md` and in § 2.1.

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 2 |
| Automation / Scripts | 1 |
| Workflow | 6 |
| Documentation | 0 |

The category counts cover the **process** segment's findings only (§ 3); the artifact and implementation segments' findings carry a locating artifact/diff path instead of a category.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `3c66a23db274261895ac49a3c4f48037bda2c5e0` | the resolved diff base |
| Head commit | `6e2a7493a5dd766785c92ef5d898656543fb5e5b` | the run-start `HEAD`, fixed for the run even if commits land later |
| Base source | `explicit` | the resolution tier the code segment reported (`git-delta-review.sh base --spec … --since 3c66a23db --head 6e2a7493a`) |
| Renderer mode | `renderer: text` | the code record's header marker (no TTY, so text mode by the two-condition rule) |
| Changed / judged / skipped / gap files | 66 / 27 / 39 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | `not-evaluated` | one of the four closed values the `code-review` skill owns |
| Gate verdict | `allow` | `report --summary --file …/code-review.md` → `blocking_entries=0`, `gate=allow` |
| Reason, when one applies | 39 of the 66 changed files were legally skipped with reason `non-code-file` (37 evidence / notes / verification / tasks records under the spec directory, plus `.specify/features.md` and the bound feature detail). The script's rule is that a skip earns no coverage credit, so the segment cannot be `pass`. The 7 code paths the triage named, the 12 fixture documents they assert against, and the 8 owner/mirror files were read in full | mandatory for `not-evaluated` |
| Uncommitted scope | The working tree carries review-stage evidence only: `test-evidence/review-smoke.txt`, `test-evidence/review-touched-regression.txt`, `test-evidence/review-touched-failed-names.txt` (untracked) and `test-evidence/test-runs.md` (modified, rows 12–13). No uncommitted change touches a production surface or a code path; no conclusion is issued over them | disclosed, never concluded over; the same sentence lives in `.specify/specs/117-plan-fact-impact/code-review.md` |
| Record | `.specify/specs/117-plan-fact-impact/code-review.md` | written because the triage value is `run` |
| Archive | `none` | first run for this feature |

The record carries 3 `important`, 8 `suggestion`, 3 `nitpick` and 1 `praise` entries and **0 `blocking`**. Each `important` entry is answered in § 2.3's companion note below and in the feature detail's `## Latest Review` entry; none of them blocks the transition. Capture did not run: this repository is the framework repository (it carries the framework sources `templates/`, `skills/`, `scripts/`, `shared/` alongside its own `.specify/` runtime), so the hat verdict is **framework** and the five-value client-capture token set does not apply.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | the 41 members declared in `plan.md` § Project Structure › `### Expected Artifact Set` (12 `standard-spec-stage`, 27 `feature-delivery`, 2 `lifecycle-target`), which already subsumes the seven-member standard spec-stage roster (`requirements.md`, `plan.md`, `tasks.md`, `contracts/`, `data-model.md`, `quickstart.md`, `verification.md`) | derived per slice from the stage rules and `plan.md` § Project Structure; the derivation rule stays owned by `shared/workflow/acceptance-hardening.md` § Review Composition |
| Coverage line | 41 / 41 | present members / expected members — never a listing of what happens to be on disk |
| Missing members | none | one per expected member absent from disk, or `none` |
| Segment verdict | `blocked` | one of `pass`, `blocked`, `not-applicable` or `not-evaluated` |

The segment is `blocked` because four `P1` findings survive on expected-set members; no member is missing, so the block is a quality block, not a coverage block.

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/117-plan-fact-impact/verification.md` | 80 | none | `SC-005_value` records `changed tracked 27` and binds `test-evidence/sc005-containment-read.txt`, which was read at HEAD `41c1211fe`; `git diff --name-only 3c66a23db..6e2a7493a` yields 66 paths, so the sha256-bound `pass` record does not describe the tree being judged. Fix: § Success Criteria evaluation `SC-005_value`/`SC-005_note` must carry the post-close reading and name the re-read as the bound evidence. |
| P1 | `.specify/specs/117-plan-fact-impact/research.md` | 45 | none | D-6's evidence cell cites `test-evidence/plan-full-failed-names.txt` (`plan-full-suite.txt`), and `plan-full-suite.txt` does not exist — only `plan-full-suite-summary.txt` does; the carrier does not resolve. Fix: § D-6 baseline-readings table, evidence column. |
| P1 | `.specify/specs/117-plan-fact-impact/data-model.md` | 70 | none | I-13 declares the digest is "recorded beside the sorted member list" so the frozen set is "reviewable without re-hashing", but `notes/pre-change-measurements.md`'s printed "Frozen sorted member list" is not in `LC_ALL=C` order (two transpositions: `plan-stage-workflow` after `planned-delivery-projection`, and `test_plan_stage_workflow` after `test_planned_delivery_projection`) and hashes to `389999b07b4ade5f2a395df46387507c4f12d48f2e37d3cbf70b5bf2b0a703c4`, not the recorded `e899e988…`. The digest itself is correct and reproducible from the plan table plus `LC_ALL=C sort`. Fix: § E-5 invariants I-13, or emit the carrier's list in the declared serialization order. |
| P1 | `.specify/specs/117-plan-fact-impact/plan.md` | 96 | none | The plan states it "records its own sweep in the section shape it proposes" (line 161), but its declaration is not in that shape: it writes `*Declaration form: \`standard\`.*` where the shipped template requires `**Declaration form**: [standard \| reduced]`, and `Lifecycle target (E-7): **present**` (line 144) where the template requires `- **Lifecycle target**: [present — … \| none — …]`. The feature's own shipped helper therefore returns `expected_set_problems(plan) = ["declaration form missing or outside 'standard'/'reduced': None", "missing the explicit **Lifecycle target** reading"]` and `lifecycle_reading(plan) = None`. Fix: § Project Structure › `### Expected Artifact Set`, or record an explicit A-06 non-retroactivity exemption that a leg asserts. |
| P2 | `.specify/specs/117-plan-fact-impact/tasks.md` | 124 | none | Eight of the 33 rows appear in no SC row of the Requirement Coverage Map (T002, T011, T015, T016, T020, T024, T027, T031), and five of those (T011, T015, T016, T020, T024) also name no evidence artifact in their own row, so they reach neither end of the traceability chain. Fix: § Requirement Coverage Map, SC table. |
| P2 | `.specify/specs/117-plan-fact-impact/tasks.md` | 22 | none | DoD-6 states 41 members (12 + 27 + 2), while `.specify/features.md` row 117 and the feature detail's `## Latest Review` tasks entry still record "Plan-Derived Coverage 38 成员(11 standard-spec-stage + 25 feature-delivery + 2 lifecycle-target)". Fix: § Definition of Done DoD-6, or a dated correction entry in the registry row. |
| P2 | `.specify/specs/117-plan-fact-impact/plan.md` | 240 | none | `## Phase 0: Research Review` is an H2 that `templates/plan-template.md` declares neither at baseline nor at HEAD (the template carries `## Phase 1: Design Artifacts Summary` but no Phase 0), while the feature's own C-201 treats the plan H2 sequence as load-bearing. Fix: § Project Structure, or a template-conformance note. |
| P2 | `.specify/specs/117-plan-fact-impact/verification.md` | 24 | none | `smoke_command=env SPECKIT_PYTHON=/usr/local/bin/python3 bash …` carries a leading environment assignment, which `templates/verification-log-template.md:30` forbids ("`smoke_command` carries ONE simple command and no leading environment assignment"). Fix: § Smoke test record. |
| P2 | `.specify/specs/117-plan-fact-impact/verification.md` | 27 | none | `smoke_comparison=…/test-evidence/sc002-rehearsal.txt` — the owner defines the field as "a repo-relative comparison transcript (e.g. the second run's evidence) when the smoke is a determinism comparison"; this smoke is a single run and the value is the SC-002 rehearsal transcript, which is already the sha-pinned evidence for SC-002. Fix: § Smoke test record. |
| P2 | `.specify/specs/117-plan-fact-impact/plan.md` | 66 | none | The `### Documentation (this spec)` tree lists `tasks.md` and `verification.md` but omits `requirements.md`, which the same file's `### Expected Artifact Set` declares as a `standard-spec-stage` member. Fix: § Project Structure › Documentation (this spec). |

#### Per-member verdict rows (41 / 41)

| Member (repo-relative path) | Category | Action | On disk | Sections its carrier requires | Verdict |
|---|---|---|---|---|---|
| `.specify/specs/117-plan-fact-impact/requirements.md` | standard-spec-stage | modify | present | yes |
| `.specify/specs/117-plan-fact-impact/plan.md` | standard-spec-stage | modify | present | yes |
| `.specify/specs/117-plan-fact-impact/research.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/data-model.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/contracts/fact-impact-sweep.contract.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/contracts/expected-artifact-set.contract.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/contracts/planned-delivery-projection.contract.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/contracts/plan-stage-workflow.contract.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/quickstart.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/feature-ref.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/tasks.md` | standard-spec-stage | create | present | yes |
| `.specify/specs/117-plan-fact-impact/verification.md` | standard-spec-stage | create | present | yes |
| `templates/plan-template.md` | feature-delivery | modify | present | yes |
| `templates/tasks-template.md` | feature-delivery | modify | present | yes |
| `templates/feature-details-template.md` | feature-delivery | modify | present | yes |
| `skills/internal/create-plan/SKILL.md` | feature-delivery | modify | present | yes |
| `.specify/templates/plan-template.md` | feature-delivery | modify | present | yes |
| `.specify/templates/tasks-template.md` | feature-delivery | modify | present | yes |
| `.specify/templates/feature-details-template.md` | feature-delivery | modify | present | yes |
| `.specify/skills/internal/create-plan/SKILL.md` | feature-delivery | modify | present | yes |
| `tests/contract/test_plan_fact_impact_contract.py` | feature-delivery | create | present | yes |
| `tests/contract/test_expected_artifact_set_contract.py` | feature-delivery | create | present | yes |
| `tests/contract/test_planned_delivery_projection_contract.py` | feature-delivery | create | present | yes |
| `tests/contract/test_plan_stage_workflow_contract.py` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/fixture_support.py` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/plans/standard-set.plan.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md` | feature-delivery | create | present | yes |
| `tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md` | feature-delivery | create | present | yes |
| `.specify/features.md` | lifecycle-target | modify | present | yes |
| `.specify/features/117-plan-fact-impact.md` | lifecycle-target | modify | present | yes |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `3c66a23db274261895ac49a3c4f48037bda2c5e0` | the resolved diff base |
| Head commit | `6e2a7493a5dd766785c92ef5d898656543fb5e5b` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier `git-delta-review.sh base` reported |
| Smoke command | `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py -q` | recorded verbatim; re-run by this review |
| Smoke exit code | `0` | the integer the command returned (19 passed in 6.25s) |
| Smoke evidence path | `.specify/specs/117-plan-fact-impact/test-evidence/review-smoke.txt` | exists and is non-empty |
| Scope and regression verdict | Scope holds: 66 changed paths (52 added / 14 modified / **0 deleted**), every one inside the allowed set (41 frozen members plus the spec directory, `.specify/features.md` and the bound detail); 0 paths outside; all 41 declared members exist; the production surface is exactly the four owners plus their four mirrors, and no script, gate, scanner, runner or task-row-format file appears in the delta. Regression re-measured, not assumed: this review re-ran the implement stage's exact 29-path selection at HEAD and got a failing-name set byte-identical to the implement stage's (`diff` on the two sorted lists is empty) and `comm -13 baseline-failed.txt review-touched-failed-names.txt` empty — 0 new names against the 226-name baseline, all 19 inside it, all 6 plan-time names still present | the segment's own reading of scope and regression |
| Segment verdict | `blocked` | one of `pass`, `blocked`, `not-applicable` or `not-evaluated` |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P1 | `tests/fixtures/plan-fact-impact/fixture_support.py` | 316 | none | `sweep_problems()` judges any fact whose hit list is empty as a defect (`"no hit entry (a zero-hit fact keeps the entry)"`), so an **explicit zero-hit reading** — the shape FR-002, C-104 and the shipped `templates/plan-template.md` text all mandate — is always red. No fixture and no leg exercises a zero-hit fact, so the contradiction is uncaught. Probed against this feature's own `plan.md`, which records four explicit zero-hit facts (F1–F4), `sweep_problems` returns **25** problems. The same call also mis-parses the sweep section's H3 headings as facts. Fix: parse an explicit zero-hit marker as an accepted form, add a zero-hit fixture leg, and scope the fact parser to `### ` fact headings. |
| P1 | `templates/tasks-template.md` | 89 | none | The shipped `## Plan-Derived Coverage` header is 6 columns (`# / Source / Entry / Action / Owning task(s) / Note`) but this feature's own `tasks.md:44` uses 7 (`… / Entry (repo-relative) / Category / Action / …`), so `fixture_support.coverage_problems()` parses **0 rows** from the real artifact: `coverage_problems(tasks, plan)` returns **43** problems — "coverage map carries no rows", "coverage map carries unparsable rows", and all 41 declared members reported uncovered. The substance of DoD-6 / GATE-3 (41/41 covered, 0 orphans) is true when hand-parsed, but nothing in this delta machine-verifies it, and the shipped template, the shipped helper and the feature's own instance are three disagreeing shapes. Fix: align the template column set with the artifact (or make `COVERAGE_ROW_RE` accept the optional `Category` column) and add a leg that runs `coverage_problems()` against the real `plan.md` / `tasks.md`. |
| P1 | `templates/plan-template.md` | 194 | none | The shipped sweep text mandates three fact classes unconditionally ("At minimum the three mandatory classes — **token**, **count**, **wording**") while `data-model.md` V-1 makes the same three conditional ("the first three are mandatory **when the feature changes such a fact**"), and `sweep_problems()` enforces the unconditional reading. This feature's own plan changes no count and no wording fact, so the helper reports "mandatory fact classes not enumerated: count, wording" against it. Two shipped surfaces state one obligation two ways, and the stricter one is the one the helper implements. Fix: `templates/plan-template.md` § Fact Impact Sweep, or `data-model.md` V-1 — one of the two must move, and the helper must follow the survivor. |
| P2 | `tests/contract/test_plan_fact_impact_contract.py` | 83 | none | T010 claims the module enforces "scope-vs-coverage agreement (… a scope wider than the command is red)", but the only enforcement is a prose assertion on the template plus a substring check in `sweep_problems()`; no fixture and no leg constructs an over-wide scope and asserts red, so the claimed red leg does not exist. Fix: add a fixture whose recorded scope path is wider than the command's `--include` filter and assert `sweep_problems()` is non-empty. |
| P2 | `.specify/specs/117-plan-fact-impact/verification.md` | 80 | none | The acceptance evidence this delta claims for SC-005 was produced at an earlier head than the delta being judged: `sc005-containment-read.txt` was read at `41c1211fe` (27 changed paths) while the judged delta has 66. The later `completion-gates.txt` GATE-9 re-read at `86f00ba03` records `changed_outside_allowed=0` but no path count and no re-recorded "0 deletions / byte-identity outside the set" readings. This review re-derived all three at HEAD `6e2a7493a` and they hold, so the property is sound; the bound evidence is not. Fix: re-capture the containment read at the final head with the full path count, deletions count and outside-set byte-identity reading, and re-bind the hash. |

**The three `important` code-segment items, answered.** All three are **agreed**, each verified mechanically in this run:

1. `tests/contract/test_expected_artifact_set_contract.py:158` — agreed. `norm()` is `" ".join(text.split())`, so it collapses every newline and `[^\n]*` is unbounded; a probe confirms the text `Lifecycle target (E-7): **none** — the repository declares no surface that is present for every feature.` matches the C-207 regex. The leg never calls `fx.lifecycle_reading()`, which returns `None` for this feature's own plan.
2. `tests/fixtures/plan-fact-impact/fixture_support.py:316` — agreed, and verified against this feature's own plan: `sweep_problems(plan.md)` returns 25 problems, four of them on the mandated explicit zero-hit facts.
3. `templates/tasks-template.md:89` — agreed, and verified: `coverage_problems(tasks.md, plan.md)` returns 43 problems and `coverage_rows(coverage_section(tasks.md))` returns 0 rows.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `.specify/features.md` row 117, copied |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/117-plan-fact-impact --json`, never recomputed here |
| Comparison verdict | `agree` | the checker's verdict is `accept` and the claim is `Implemented` |
| Failed condition, on refusal | `none` | no refusal |
| Fixed item, on refusal | `none` | `F-ACCEPTANCE` did not fire — the `pass` bucket reads 2, not 0 |

## 3. Findings (Problems & Improvement Targets)

### F1 — A committed completion-gate transcript was hand-edited, dropping two of nine gates and overwriting a measured value

- **Severity**: P1 *(validated: downgraded from P0 by an independent read-only validator; see § 7)*
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/completion-gates.txt` (absolute: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/117-plan-fact-impact/.specify/specs/117-plan-fact-impact/test-evidence/completion-gates.txt`); edit commit `6e2a7493a`
- **Evidence** (verbatim, from `git diff 3febab5e6..6e2a7493a -- …/completion-gates.txt`):

  ```
  -## GATE-2 pre-analyze --stage tasks
  -pre-analyze-check: stage=tasks decision=pass errors=0 advisories=6 waived=0
  -{"stage": "tasks", "decision": "pass", "findings": [...], "summary": {...}}
  -exit=0
  -
  -## GATE-3 account-clause-coverage
  -status: ok
  ...
  -untracked=1
  +untracked=0 (measured after this evidence file was committed; it sits inside the spec-directory allowance)
  ```

- **Why it's a problem**: the commit is titled "capture the full mirror output in the completion-gate transcript", but it also deleted two gate sections and replaced a measured value with prose. `tasks.md` defines GATE-1…GATE-9; the transcript went from nine `## GATE-` headings to seven. `.specify/skills/internal/implement-feature/SKILL.md` § Step 8 requires only "re-validate every gate item" — nothing makes a gate transcript append-only, write-once or regeneration-only, so an evidence record can be edited to look complete while dropping gates.
- **Proposed fix**: add a rule to `.specify/skills/internal/implement-feature/SKILL.md` § Step 8 that a gate transcript is append-only per run — a correction is a new dated file, never an edit — and make the skill emit one section per `## Completion Gate` row or fail.

### F2 — The SC-005 containment claim has no deterministic engine, and a reading of 34 paths outside the allowed set was recorded beside a "no drift" verdict

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/stability-containment.txt:94,100` (absolute: `…/.specify/specs/117-plan-fact-impact/test-evidence/stability-containment.txt`); the reading landed in `a0b4f1473` and was corrected twice in `a74aafcb0` and `86f00ba03`
- **Evidence** (verbatim, `git show a0b4f1473:…/stability-containment.txt`):

  ```
  allowed=41  changed=65  changed_outside_allowed=34
  untracked_outside_spec_dir=0
  ...
  post-close verdict: records commits stay inside the allowed set; no drift introduced
  ```

- **Why it's a problem**: a reading of 34 paths outside the allowed set shipped in the same file as a "no drift introduced" verdict, and needed two further commits to correct. `grep -rl "allowed difference\|containment" .specify/scripts/python/ scripts/python/` returns nothing, so `tasks.md` GATE-9 / T029 asks an agent to hand-run `comm -23` against a two-shaped allowance (a frozen member set **and** a spec-directory prefix) and the first attempt applied only one side.
- **Proposed fix**: add `scripts/python/containment-check.py` taking `--baseline-sha --allowed-members-file --allowed-prefix`, emitting the `changed_outside_allowed` / `untracked_outside` / `deletions` block, and point `templates/tasks-template.md` § Completion Gate at it instead of prose.

### F3 — The analyze instrument documents a flag the engine rejects, in six live copies, and four rounds left it unrepaired

- **Severity**: P1
- **Category**: Command Prompt
- **Location**: `skills/internal/analyze-artifacts/SKILL.md:109`; `.specify/skills/internal/analyze-artifacts/SKILL.md:109`; `templates/commands/analyze.md:54`; `.opencode/command/speckit.analyze.md:26`; `.claude/commands/speckit.analyze.md`; `.github/prompts/speckit.analyze.prompt.md`
- **Evidence** (verbatim):

  ```
  python3 scripts/python/account-clause-coverage.py --spec <spec-dir>
  ```

  against `.specify/scripts/python/account-clause-coverage.py:573`:

  ```
  _sig_guard(argv, declared=['--spec-dir', '--corpus-root', '--baseline', '--json', '--list-named', '--freeze'])
  ```

  Running the documented line returns `error: unrecognized option: --spec`.

- **Why it's a problem**: the guard rejects undeclared options, so the documented line cannot run. Analyze rounds 1 and 2 both logged it as `ANOMALY: recurring instrument defect … the repair is outside this read-only stage's write scope`, and no stage owns the repair, so it survived four analyze rounds and three repair rounds. The same defect is recorded in `.specify/feedback/20261110T142511Z-speckit-analyze.md`, `20261124T035115Z-speckit-analyze.md` and `20261130T095531Z-skill-analyze-artifacts.md` — it predates this feature by three weeks.
- **Proposed fix**: change `--spec` to `--spec-dir` in `skills/internal/analyze-artifacts/SKILL.md` and `templates/commands/analyze.md`, regenerate the per-tool command copies, and add a contract test asserting that every `scripts/python/*.py` invocation quoted in `templates/commands/*.md` and the internal SKILLs resolves against the engine's declared option set.

### F4 — The implement record carries no `REVIEW_BASE` / `REVIEW_HEAD`, so the review U4 cross-check cannot fire — third recurrence of open REC-114-03

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/verification.md:5,16` (absolute: `…/.specify/specs/117-plan-fact-impact/verification.md`); the obligation is `skills/external/sdd-loop-driver/references/stage-prompts.md:23,92`
- **Evidence** (verbatim):

  ```
  # -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --
  baseline_commit=3c66a23db274261895ac49a3c4f48037bda2c5e0
  ...
  post_change_commit=41c1211fe
  ```

  against `skills/external/sdd-loop-driver/references/stage-prompts.md:92`:

  ```
  review 的 U4 MUST 读取 review 记录中的评审区间，并与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 比对；不一致即判未完成。
  ```

- **Why it's a problem**: the review's interval was supplied in this run's dispatch payload (`REVIEW_BASE=3c66a23db`, `REVIEW_HEAD=6e2a7493a`), but the implement record carries neither field, so the mandated comparison has nothing to compare against. The payload's declared source for the interval is "取自 implement 记录" (stage-prompts.md:23), and `6e2a7493a` appears nowhere in the implement record — the value had to come from `git rev-parse HEAD`. `baseline_commit` does equal `REVIEW_BASE`, so the base is corroborated; the head is not. REC-114-03 records this exact gap as open after Feature 114's round 1 (F3) and round 2 (F7); this is its third recurrence.
- **Proposed fix**: apply REC-114-03 — make `REVIEW_BASE` / `REVIEW_HEAD` mandatory in the implement record, have review U4 fail closed when either side is missing, and have the dispatch brief refuse a value it cannot read from the implement record.

### F5 — A committed evidence file cites a gitignored state spine that does not exist as the owner of the E2 baseline row

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/test-runs.md:3` (absolute: `…/.specify/specs/117-plan-fact-impact/test-evidence/test-runs.md`)
- **Evidence** (verbatim):

  ```
  The single full-suite baseline is the E2 row in the state spine (`.specify/state/117-plan-fact-impact.md`); no second full run was made.
  ```

  against `.specify/.gitignore`:

  ```
  # SDD line state (state spines + runner four-piece evidence): runtime, re-entry reads the working tree,
  # never versioned; the spec artifacts it points at stay tracked
  state/
  ```

- **Why it's a problem**: `.specify/state/` does not exist in this worktree and is gitignored, so a committed artifact points at a carrier that can never be read by anyone who checks the tree out. The regression comparison's baseline provenance therefore has no reachable owner, even though the substance survives in the committed `baseline-failed.txt` (226 names) and `implement-baseline-full.txt` (7485 lines). This is the same shape as Feature 114's F7 ("declared `STATE_SPINE_PATH` does not exist").
- **Proposed fix**: cite the versioned carrier (`baseline-failed.txt` / `implement-baseline-full.txt`) as the E2 row's owner in `test-evidence/test-runs.md`, and make the driver refuse a declared spine path that does not exist instead of passing it through.

### F6 — The same-author gate was self-adjudicated "does not fire", degrading detection to a single-unit direct read

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/analyze4-report.md:12` (same text at `analyze3-report.md:11`)
- **Evidence** (verbatim):

  ```
  - **Same-author gate**: does not fire. The artifacts were authored by this line's independent stage executors and repaired by prior analyze rounds, not by this session's agent; detection was still a direct bounded read over the fully loaded artifact set (every listed input read in full), concurrency reading `requested=1 / effective=1 / effective_reason=single-unit`.
  ```

- **Why it's a problem**: `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires keys on "the agent now running the command, in the current session", and `analyze-artifacts/SKILL.md` says "when this session produced them". An unattended multi-agent line satisfies both readings — the artifacts were produced in this session by this line's stage executors — yet rounds 3 and 4 chose the cheaper path without invoking rule 7's "dispatch fails twice in a row" fallback. Both then found almost nothing (round 4: one new LOW) after rounds 1–2's delegated waves found 32 and 11 findings. A downgrade rate near zero on a self-authored set is the signal the gate's rule 6 asks the reader to notice.
- **Proposed fix**: amend `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires with an explicit verdict for multi-agent single-line runs (stage executors of the same unattended line count as same-author), and require a non-firing claim to cite the owner clause rather than be asserted.

### F7 — An aborted analyze round emitted a full set of durable wrap-up records with no report, so the record layer cannot distinguish aborted from completed

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/analyze3-report.md:6`
- **Evidence** (verbatim):

  ```
  This line resumes a prior round-3 attempt whose wrap-up records exist but whose report file was never written; this run re-executed the full-domain read and the validation wave rather than reusing that verdict.
  ```

- **Why it's a problem**: `analyze-artifacts/SKILL.md` § Wrap-up writes run-determination, exec-quant, feedback and close-out records unconditionally, so an aborted run leaves four record files that read as a completed run. The resumed run then paid a full re-read because the prior verdict was unrecoverable.
- **Proposed fix**: gate the wrap-up record writes in `.specify/skills/internal/analyze-artifacts/SKILL.md` on the report file existing, or write a `status=aborted` field into the close-out receipt, so a record without a report is machine-detectable.

### F8 — Parallel detectors share one global finding-ID space, so collisions are structural

- **Severity**: P1
- **Category**: Command Prompt
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/analyze2-report.md:19`
- **Evidence** (verbatim):

  ```
  - **ID-collision correction (disclosed)**: three detectors minted colliding new IDs under the global next-free-number premise (`C-07` ×2, `F-13` ×4, `B-06` ×2). At assembly, new rows were renumbered `C-09`, `F-14`…`F-17`, `B-07`; the duplicate C-07 rows were merged (same subject).
  ```

- **Why it's a problem**: the orchestrator brief hands each detector a next-free-number rule with no per-detector namespace, so any two detectors that both find a new finding collide. Merging "same subject" rows at assembly is a judgement call made after the fact, and a merge that is wrong silently loses a finding.
- **Proposed fix**: give each detector a disjoint ID prefix in the brief and have the assembler renumber rather than merge; state the prefix rule in `.specify/skills/internal/analyze-artifacts/SKILL.md` § detection dispatch.

### F9 — Recurring detector-wave friction: a bound violation, harness terminations in two rounds, and a detector writing outside the sanctioned temp root

- **Severity**: P1 *(propagation surface `none`; capped at the command's mid tier)*
- **Category**: Workflow
- **Location**: `.specify/specs/117-plan-fact-impact/test-evidence/analyze-report.md:182-183`; `analyze2-report.md` § Wrap-up ANOMALY lines
- **Evidence** (verbatim):

  ```
  ANOMALY: execution-shape deviation — the validation wave ran 9 concurrent read-only validators against the declared bound `min(slot_cap 6, ceiling 4)` = 4; `concurrency-check.py reading` recorded `bound-violation` (effective=9 > 4).
  ANOMALY: detection units `detect-a` and `detect-b` were terminated by the harness parent-task limit (exit 143) and re-dispatched as `detect-a2`/`detect-b2` (exit 0); no partial detector output was used.
  ```

- **Why it's a problem**: exit-143 termination happened in two different rounds, the wave size was planned above the declared bound, and the read-only brief did not name the sanctioned temp root, so a detector used `/tmp`. Three brief-design gaps that will recur on every wave.
- **Proposed fix**: in `.specify/skills/internal/analyze-artifacts/SKILL.md` § detection dispatch, require the brief to state the concurrency bound as a hard cap, the sanctioned temp root (`.specify/.tmp/<run>/`), and the re-dispatch naming convention.

## 4. What Worked — Preserve (Brief)

- The four `[green:]` partitions claim all 43 clause ids exactly once, and the `**Format**` line's `[green: <contract>#<clause>]` placeholder is the only extra occurrence — a machine-checkable green partition that survived three analyze repair rounds.
- The membership fingerprint is genuinely reproducible: `awk … | LC_ALL=C sort | sha256sum` on the plan table yields `e899e988…f4467`, exactly the recorded digest.
- The touched-subset regression comparison is name-level and re-runnable: this review re-ran the implement stage's exact 29-path selection and got a byte-identical failing-name set with 0 new names.
- Anti-vacuity red fixtures (`missing-declaration.plan.md`, `unclaimed-member.tasks.md`) are paired with accepting fixtures, so a judgment helper that returns "no problems" for everything cannot pass.
- The plan's own fact-impact sweep classifies 33 owner-reference hits across 28 files one by one with a named reason, rather than asserting "no impact".

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC-117-01 — Repair the stale `--spec` pointer in the analyze instrument** — Target: `templates/commands/analyze.md` and `skills/internal/analyze-artifacts/SKILL.md` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/commands/analyze.md`, `/storage/project/cloud-native-ai/spec-kit/skills/internal/analyze-artifacts/SKILL.md`). Change: `--spec <spec-dir>` → `--spec-dir <spec-dir>`, then regenerate the `.opencode` / `.claude` / `.github` per-tool copies. Source: F3. Expected impact: the analyze fixed coverage step becomes runnable as documented; six live copies stop contradicting the engine's declared interface.
- **REC-117-02 — Reconcile the sweep's mandatory-class wording and the coverage table's column set** — Target: `templates/plan-template.md` § Fact Impact Sweep and `templates/tasks-template.md` § Plan-Derived Coverage (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`, `…/templates/tasks-template.md`). Change: make the three-class mandate match `data-model.md` V-1's conditional reading (or move V-1), and make the coverage table's column set the one `fixture_support.COVERAGE_ROW_RE` parses. Source: § 2.3 P1 rows 2 and 3. Expected impact: a plan that changes no count or wording fact is no longer judged red, and a real tasks document is machine-readable by the shipped helper.

### 5.2 Command Prompt Improvements

- **REC-117-03 — Give parallel detectors disjoint ID prefixes** — Target: `.specify/skills/internal/analyze-artifacts/SKILL.md` § detection dispatch (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/analyze-artifacts/SKILL.md`). Change: require a per-detector ID prefix in the brief and have the assembler renumber rather than merge. Source: F8. Expected impact: structural ID collisions disappear and no finding is lost to an after-the-fact merge judgement.

### 5.3 Automation / Script Improvements

- **REC-117-04 — Give the closed-set containment claim a deterministic engine** — Target: new `scripts/python/containment-check.py` plus `templates/tasks-template.md` § Completion Gate (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/scripts/python/containment-check.py`). Change: an engine taking `--baseline-sha --allowed-members-file --allowed-prefix` that emits `changed_outside_allowed` / `untracked_outside` / `deletions` / outside-set byte-identity, and point GATE-9 at it. Source: F2. Expected impact: a containment verdict can no longer contradict its own reading, and the two-shaped allowance stops being applied one side at a time.
- **REC-117-05 — Cross-check documented script invocations against declared interfaces** — Target: new `tests/contract/test_documented_script_invocations.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/tests/contract/test_documented_script_invocations.py`). Change: parse every `scripts/python/*.py` / `.specify/scripts/python/*.py` invocation quoted in `templates/commands/*.md` and the internal SKILLs, and assert each flag is in the engine's declared option set. Source: F3. Expected impact: a stale flag pointer turns red at the moment it is written instead of surviving four analyze rounds.
- **REC-117-06 — Make the shipped sweep helper accept the mandated zero-hit form** — Target: `tests/fixtures/plan-fact-impact/fixture_support.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/tests/fixtures/plan-fact-impact/fixture_support.py`). Change: parse an explicit zero-hit marker as an accepted form, scope the fact parser to `### ` fact headings, and add a zero-hit fixture leg to `tests/contract/test_plan_fact_impact_contract.py`. Source: § 2.3 P1 row 1. Expected impact: a plan that correctly records a zero-hit fact is no longer judged red, and the helper stops mis-reading H3 headings as facts.

### 5.4 Workflow Improvements

- **REC-117-07 — Make the review interval mandatory on the implement side** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` lines 23 and 92, plus the implement record's baseline block (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md`). Change: require `REVIEW_BASE` / `REVIEW_HEAD` in the implement record, have review U4 fail closed when either side is missing, and refuse a dispatch value that cannot be read from the implement record. Source: F4. Expected impact: the review's range is inherited, never re-derived — closing the third recurrence of REC-114-03.
- **REC-117-08 — Make a gate transcript append-only per run** — Target: `.specify/skills/internal/implement-feature/SKILL.md` § Step 8 (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/implement-feature/SKILL.md`). Change: a gate transcript is write-once per run; a correction is a new dated file, never an edit; the skill emits one section per `## Completion Gate` row or fails. Source: F1. Expected impact: an evidence record can no longer be edited to look complete while dropping gates.
- **REC-117-09 — Give the same-author gate an explicit multi-agent verdict** — Target: `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/shared/workflow/objective-analysis-gate.md`). Change: state that stage executors of the same unattended line count as same-author, and require a non-firing claim to cite the owner clause. Source: F6. Expected impact: an unattended line stops degrading detection to a single-unit direct read.
- **REC-117-10 — Gate the analyze wrap-up records on the report existing** — Target: `.specify/skills/internal/analyze-artifacts/SKILL.md` § Wrap-up (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/analyze-artifacts/SKILL.md`). Change: write the run-determination / exec-quant / feedback / close-out records only when the report file exists, or stamp the close-out receipt `status=aborted`. Source: F7. Expected impact: an aborted round is machine-distinguishable from a completed one, and a resumed round can reuse the prior verdict instead of re-reading the full domain.
- **REC-117-11 — State the wave's hard bounds in the detection brief** — Target: `.specify/skills/internal/analyze-artifacts/SKILL.md` § detection dispatch (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/analyze-artifacts/SKILL.md`). Change: the brief MUST state the concurrency bound as a hard cap, the sanctioned temp root (`.specify/.tmp/<run>/`), and the re-dispatch naming convention. Source: F9. Expected impact: bound violations, exit-143 terminations and out-of-root writes stop recurring across waves.
- **REC-117-12 — Cite a versioned carrier for the E2 baseline row** — Target: the implement record's evidence index and `test-evidence/test-runs.md` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/implement-feature/SKILL.md` § Test runs). Change: name the versioned evidence file as the E2 row's owner, and have the driver refuse a declared state-spine path that does not exist. Source: F5. Expected impact: the regression baseline's provenance resolves on any checkout.

### 5.5 Documentation Improvements

- **REC-117-13 — Emit the frozen member list in the digest's own order** — Target: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs, or `data-model.md` I-13's carrier contract (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/implement-feature/SKILL.md`). Change: the frozen sorted member list MUST be emitted in `LC_ALL=C` order so the recorded digest is reproducible from the printed list, or I-13 must stop claiming the set is "reviewable without re-hashing". Source: § 2.2 P1 row 3. Expected impact: a reviewer can verify the frozen membership from the artifact alone.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-117-01 — repair the stale `--spec` pointer | `templates/commands/analyze.md`, `skills/internal/analyze-artifacts/SKILL.md` | F3 |
| P1 | REC-117-04 — containment engine | `scripts/python/containment-check.py`, `templates/tasks-template.md` | F2 |
| P1 | REC-117-07 — review interval on the implement side | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F4 |
| P1 | REC-117-08 — append-only gate transcript | `.specify/skills/internal/implement-feature/SKILL.md` | F1 |
| P1 | REC-117-02 — sweep wording + coverage columns | `templates/plan-template.md`, `templates/tasks-template.md` | § 2.3 P1 rows 2, 3 |
| P1 | REC-117-06 — zero-hit form in the helper | `tests/fixtures/plan-fact-impact/fixture_support.py` | § 2.3 P1 row 1 |
| P1 | REC-117-09 — same-author multi-agent verdict | `.specify/shared/workflow/objective-analysis-gate.md` | F6 |
| P1 | REC-117-05 — documented-invocation cross-check | `tests/contract/test_documented_script_invocations.py` | F3 |
| P1 | REC-117-10 — wrap-up gated on the report | `.specify/skills/internal/analyze-artifacts/SKILL.md` | F7 |
| P1 | REC-117-11 — wave hard bounds in the brief | `.specify/skills/internal/analyze-artifacts/SKILL.md` | F9 |
| P1 | REC-117-12 — versioned E2 carrier | `.specify/skills/internal/implement-feature/SKILL.md` | F5 |
| P1 | REC-117-03 — disjoint detector ID prefixes | `.specify/skills/internal/analyze-artifacts/SKILL.md` | F8 |
| P1 | REC-117-13 — frozen list in digest order | `.specify/skills/internal/implement-feature/SKILL.md` | § 2.2 P1 row 3 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason — none are external.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] **P0 validation status.** One finding was raised at `P0` (F1) and dispatched to an independent read-only validation subagent disjoint from the detection pass. The validator reproduced the factual core exactly — the transcript lost two of nine gate sections and `untracked=1` was rewritten to prose — and **downgraded it to `P1`**, on the grounds that every dropped reading survives intact and independently measured in the evidence file its own `tasks.md` gate row designates (`pre-analyze-tasks.txt` for GATE-2, `clause-coverage-implement.txt` for GATE-3, `sc005-containment-read.txt` and `stability-containment.txt` for the untracked reading), that `verification.md`'s SC-005 `pass` cites none of those files and never cites `completion-gates.txt`, and that the rewritten value is corroborated by `untracked_outside_spec_dir=0`. The validator also corrected the claimed propagation surface. F1 therefore enters the report at `P1` with a `(validated: downgraded)` note. **Zero `P0` findings remain**, and no `P0` row enters the report at `P0`.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
