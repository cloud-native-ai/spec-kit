# Specification-Driven Development (SDD) Process Review Report: Stateful Skills — 有状态的技能

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 121 |
| Requirement Key | `121-stateful-skills` |
| Requirement Name | Stateful Skills — 有状态的技能 |
| Related Feature | 013 Skills Command (evolution spec; the 013 row and detail read `Implemented` and are not flipped by this line) |
| Repository | spec-kit |
| Repository URL | `(no remote configured)` — private clone for unattended SDD execution; no `origin`, no `upstream`, no remote refs |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty (the clone has zero remotes) — cite absolute paths + `git show <sha>:<path>` instead of URLs |
| Branch | `121-stateful-skills` |
| Commit SHA | `74f81f9a859ec4fb3d3d87444e5592cdd02d14c6` (short: `74f81f9a8`) |
| Repo Root (absolute) | `/home/agent/tmp/spec-kit/121-stateful-skills` |
| Review Date | 2026-12-04 |
| Reviewer (Agent) | Qoder CLI unattended SDD line-121 review-stage executor |
| Environment | Linux 5.10.134-15.2.al8.x86_64 · bash 4.4.20(1)-release · Python 3.11.11 · pytest 8.4.2 · git 2.43.5 |
| spec-kit Source Snapshot | this repository @ `74f81f9a8` (self-hosting checkout; framework sources `shared/`, `skills/`, `templates/`, `tests/`) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 241 | `/home/agent/tmp/spec-kit/121-stateful-skills/.specify/specs/121-stateful-skills/requirements.md` | 13 FR / 7 SC / 3 STR / A-01…A-12 / 2 clarify sessions; Flow Class `execution` |
| plan.md | 194 | `…/.specify/specs/121-stateful-skills/plan.md` | 24-row Constitution Check (23 Pass / 1 Partial-IV), T-001 carrier ruling, EP-001…EP-010, Mirror Obligations |
| research.md | 121 | `…/.specify/specs/121-stateful-skills/research.md` | B-1…B-10 baseline readings + R-1…R-12 decisions |
| data-model.md | 127 | `…/.specify/specs/121-stateful-skills/data-model.md` | E-1…E-8 entities, 18 invariants, validation rules |
| contracts/ | 379 (5 files) | `…/.specify/specs/121-stateful-skills/contracts/` | 57 clauses: C-001…C-012, C-020…C-030, C-040…C-053, C-060…C-066, C-080…C-092 |
| quickstart.md | 92 | `…/.specify/specs/121-stateful-skills/quickstart.md` | 11 scenarios S-0…S-10 |
| feature-ref.md | 75 | `…/.specify/specs/121-stateful-skills/feature-ref.md` | FR→clause, SC→evidence, STR→carrier maps; WP-1…WP-7 |
| tasks.md | 379 | `…/.specify/specs/121-stateful-skills/tasks.md` | 35 tasks (35 `[X]`, 0 `[~]`), 7 gates, 57 clauses claimed exactly once |
| verification.md | 123 | `…/.specify/specs/121-stateful-skills/verification.md` | baseline + smoke triple + one 5-key red-run block (57 names) + 10 sha256 evidence bindings + SC-001…SC-007 rows + RS-004/005 |
| feature-detail.md | 15 | `…/.specify/specs/121-stateful-skills/feature-detail.md` | spec-local claim carrier (`Status: Implemented`), read by the closure checker |
| checklists/requirements.md | 48 | `…/.specify/specs/121-stateful-skills/checklists/requirements.md` | requirements-stage quality checklist |
| checklists/requirements-quality-2026-12-04.md | 99 | `…/.specify/specs/121-stateful-skills/checklists/requirements-quality-2026-12-04.md` | dated 40-CHK requirements-quality checklist |
| test-evidence/ | 94 files | `…/.specify/specs/121-stateful-skills/test-evidence/` | stage-status rows, frozen baselines, red-first capture, mutation drill, notice drill, green runs, E3 rows |
| review.md | this file | `…/.specify/specs/121-stateful-skills/review.md` | this report |
| code-review.md | record | `…/.specify/specs/121-stateful-skills/code-review.md` | code-segment record (its own six-level family) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | 2026-12-04 requirements: concept, 13 FR / 7 SC / 3 STR, glossary proposal | commits `6cbd9589a`, `776c40a94`, `89ec4f01c`, `f22aaf4b1` | none |
| 2 | 2026-12-04 clarify: Feature 013 binding, five self-adjudications, notice-oracle split | commits `3ecf810f1`, `4ec5d05b9`, `311e9778e`; requirements § Clarifications | none |
| 3 | 2026-12-04 plan: plan set + T-001 carrier ruling (probe registry 2 rows + recompile) | commits `318f92bb3`, `5bcc053f2` | none |
| 4 | 2026-12-04 tasks: 35 tasks, 57 clauses claimed once, coverage baseline frozen | commits `839d2fbc1`, `e42da4fcf`, `822b9bcf9` | none |
| 5 | 2026-12-04 checklist: dated 40-CHK requirements-quality checklist | commits `90ce73524`, `42c2de2ac` | none |
| 6 | 2026-12-04 analyze gate: rounds 1–3 plus repair loops 1–2; gate disposed at 0C/1H+18M/7L (all certification-surface) | commits `a036acc4e`…`6ad89a031`; `test-evidence/analyze*-report.md`, `repair*-stage-status.jsonl` | none within the declared gate; friction datum: three full rounds plus two repair loops before disposition |
| 7 | 2026-12-04 implement attempts 1–4: halted by the branch guard when the shared worktree was switched externally; line migrated to a dedicated private clone | state spine § ANOMALY / § MIGRATION; no commits from the halted attempts | yes — environment-forced relocation, disclosed; the dispatched halt is the guard working as designed |
| 8 | 2026-12-04 implement attempt 5: 8 commits — setup `3345b50e3`, guards+red-first `0d4f354df`, US1 `d7cccd2df`, US2 `a531f9495`, US3 `f27ba63ed`, US4 `056fcd5ca`, polish `e2b2ccc0d`, records `46aa82240` | `git log 6ad89a031..74f81f9a8` | none in substance; two disclosed collateral edit classes (see F1/F5) |
| 9 | 2026-12-04 E2 baseline: one full-suite run at `6ad89a031`, 228 failed names, captured in the shared tree | `test-evidence/baseline-full-suite.txt` header `rootdir: /storage/project/cloud-native-ai/spec-kit` | **yes — see F2**: the baseline and the executing clone are different topologies |
| 10 | 2026-12-04 targeted E3: `targeted-set-v1`, 609 files, 227 failed / 10634 passed, 3 new-vs-baseline names all clone-topology | `test-evidence/implement-stage-status.jsonl`, `implement-targeted-run.txt` | attribution performed by hand; attribution stands (see § 2.3) |
| 11 | 2026-12-04 repair3: Feature 013 registry row + detail implement-stage record; status held `Implemented` | commit `74f81f9a8` | none |
| 12 | 2026-12-04 review (this run): base `6ad89a031`…head `74f81f9a8`; 333 files judged; smoke re-run 65 + 16 passed rc 0; targeted re-run reproduces 227/10634 with the same 3 names; ARC `accept` (pass 4/4); transition conditions met, claim left `Implemented` under the stage's read-only boundary | this report; `code-review.md`; `test-evidence/review-smoke.txt`, `review-targeted-run.txt`, `review-stage-status.jsonl` | review performed as prescribed |

## 2. Findings Summary

> The `P0`/`P1`/`P2` family is owned by `skills/internal/review-sdd-process/SKILL.md` § Severity Vocabulary; the definitions below are the report template's own table. The artifact and implementation slots' findings (F4, F5) roll up here, per their slot rule. The code segment's findings use the **six-level** family owned by `skills/internal/code-review/SKILL.md`, live in `code-review.md` (0 blocking / 0 important / 2 suggestion / 0 nitpick / 0 question / 1 praise), and are NOT counted here — no conversion, mapping or merged score exists between the two families.

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 4 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 1 |
| Workflow | 2 |
| Documentation | 2 |

**P0 validation disclosure**: the same-author gate did **not** fire — every reviewed artifact predates this session (produced by prior stage executors in separate dispatched sessions; this review session never wrote them). Detection was therefore performed directly, not delegated. The run raised zero P0 findings, so the P0 independent-validation pass is vacuously satisfied: "No P0 findings raised; the P0 independent-validation pass is vacuously satisfied."

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `6ad89a0311499ba528d83cae08f91fa7d3e58109` | the resolved diff base (explicit REVIEW_BASE) |
| Head commit | `74f81f9a859ec4fb3d3d87444e5592cdd02d14c6` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code segment reported |
| Renderer mode | `renderer: text` | the code record's header marker |
| Changed / judged / skipped / gap files | 333 / 333 / 0 / 0 | copied from the record's coverage receipt block |
| Segment verdict | `pass` | one of the four closed values the `code-review` skill owns |
| Gate verdict | `allow` | `report --summary --file` exits 0: no unresolved blocking/important entries |
| Reason, when one applies | none | mandatory only for `not-applicable` / `not-evaluated` |
| Uncommitted scope | 5 uncommitted paths disclosed at receipt time, not reviewed, no conclusion over them: `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` and `.specify/trigger/index.json` (both pre-existing external dirt), plus this stage's three evidence files (`review-smoke.txt`, `review-targeted-failed.txt`, `review-targeted-run.txt`); the same sentence lives in `code-review.md` | disclosed, never concluded over |
| Record | `/home/agent/tmp/spec-kit/121-stateful-skills/.specify/specs/121-stateful-skills/code-review.md` | written (triage value `run`) |
| Archive | `none` | first run |

The record carries two `suggestion` entries (the read-only product-set sample in `test_stateful_skill_surfaces.py:426`; the `_without_generated_wrap_up` normalizer in `test_team_view_degradation_contract.py:281`) and one `praise` (the inverse-sample machinery + temporal red-first capture). Client capture did not run: the hat verdict is framework (`root owns framework source directories`), printed as a `skipped hat=framework` line, zero entries — not one of the five client tokens.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `requirements.md`, `plan.md`, `tasks.md`, `contracts/` (5 files), `data-model.md`, `quickstart.md`, `verification.md`, `research.md`, `feature-ref.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-04.md`, `test-evidence/` | derived from the standard spec stage plus `plan.md` § Project Structure |
| Coverage line | 12 / 12 | present members / expected members |
| Missing members | none | — |
| Segment verdict | `pass` | complete set; one P2 consistency finding (F4) |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/121-stateful-skills/verification.md` | 123 | none (line present) | F4 — the free-form notes state "five residual new-vs-baseline failures" while the formal E3 row and the reproduced run read three; the five-name reading belongs to an earlier run and is not labeled with its run identity, so the permanent record carries two readings of the same quantity. |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `6ad89a0311499ba528d83cae08f91fa7d3e58109` | the resolved diff base |
| Head commit | `74f81f9a859ec4fb3d3d87444e5592cdd02d14c6` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code skill's `git-delta-review.sh` reported |
| Smoke command | `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stateful_skill_definition.py tests/contract/test_stateful_skill_attribute.py tests/contract/test_stateful_skill_notice.py tests/contract/test_stateful_skill_surfaces.py tests/integration/test_stateful_skill_fresh_init.py` | recorded verbatim in `verification.md`; re-run by this segment at `74f81f9a8` |
| Smoke exit code | 0 | the integer the command returned (65 + 16 passed across the parallel/serial passes) |
| Smoke evidence path | `/home/agent/tmp/spec-kit/121-stateful-skills/.specify/specs/121-stateful-skills/test-evidence/review-smoke.txt` | exists and is non-empty (this segment's own re-run) |
| Scope and regression verdict | The authored delta (owner page + mirror, probe registry 2 rows, framework map 1 row, four awareness surfaces + references, template/command pointer, 5 guard modules + 2 fixtures, 4 maintained guards) implements every FR and stays inside the tasks' declared paths. Mirrors `cmp`-identical (138 shared files), `regen --check` rc 0, `compile-embeds --check` 87 units zero drift, container audit 32 diff paths all legal. Targeted re-run reproduces the implement reading exactly (227 failed / 10634 passed; 3 new-vs-baseline names all clone-topology, attributed by this segment; 4 baseline names now pass). The only scope gap is the disclosed, task-unlisted collateral edit class below. | the segment's own reading |
| Segment verdict | `pass` | one P2 scope finding (F5) |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P2 | `skills/external/create-skills/SKILL.md` | 164 | none (line present) | F5 (with `skills/external/merge-skills/SKILL.md:106`) — the delta deletes unrequested prose from two touched skills to reclaim L1 budget (disclosed in commit `a531f9495`): create-skills loses its self-application sentence and a descriptive goal clause; merge-skills loses its goal anchor. No task row requests these deletions. |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | the spec-local `feature-detail.md` claim (evolution spec; the registry carries no 121 row; bound 013 row reads `Implemented`) |
| `final_path` record, copied verbatim (7/7) | pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4 | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/121-stateful-skills --json`, never recomputed here |
| Comparison verdict | `agree` | `accept` agrees with the `Implemented` claim |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | `F-ACCEPTANCE` did not fire |

**Status transition `Implemented → Ready for Review`: the four conjunctive conditions are met — the claim is eligible.** (a) every deferred `[~]` task is resolved — holds (35 `[X]`, zero `[~]`); (b) review evidence is produced — holds (this file and `code-review.md`); (c) the current code-segment record contains no `blocking` entry — holds (0 blocking / 0 important; gate `allow`); (d) no `final`-path criterion sits in `blocked`/`deferred`/`fail` — holds (SC-001…SC-004 all `pass`, ARC `accept` with `pass` 4/4). The claimed status is nevertheless left unchanged at `Implemented`: this stage's dispatch reserves the flip (read-only boundary on the feature artifacts), so the record states eligibility rather than performing the transition. This is not a refusal and no waiver is involved.

## 3. Findings (Problems & Improvement Targets)

### F1 — Gate-forced collateral edits have no task row; the implement run improvised them

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/121-stateful-skills/tasks.md` line 36 (GATE-6) and line 287 (T032); `.specify/specs/121-stateful-skills/verification.md` line 123
- **Evidence** (verbatim quote):

  ```
  - GATE-6: 分发与零新增机制 — … 被触达既有守卫经唯一入口定向重跑并按基线相对判据收口（`--names-out` + `comm -13`，零新增失败名；绝不要求绝对全绿；T032）。
  - [X] T032 … Re-run the touched existing guards through the single entry … compare against `/speckit.implement`'s `**Test runs**` baseline with `comm -13`（zero NEW failures）…
  ```

  The task graph schedules re-runs only. Commit `a531f9495` nevertheless carries edits to four existing guard modules (byte pins in `test_stage_class_wiring.py`, `test_wrap_up_line_budget.py`, `test_review_feedback_boundary.py`, `test_team_view_degradation_contract.py`) and to two skill bodies, and discloses them in its message: "the three touched SKILL.md bodies were slimmed back inside the L1 budget (create 4991/5000, merge 4987/5000) by pointer-izing redundant prose and dropping unpinned rationale".
- **Why it's a problem**: the recompile moves every compiled face's banner fingerprint, so GATE-6's "zero NEW failures" cannot hold without editing guards that pin the old bytes; the shape gate's L1 budget cannot hold without either slimming or a five-field exception. Two hard gates therefore force edits that no task row authorizes, and the implement run had to improvise them mid-flight and disclose them in a commit message and a free-form notes line. Every feature that recompiles a registry-driven surface will pay the same toll, and every reviewer will have to reconstruct the authorization after the fact.
- **Proposed fix**: make `templates/tasks-template.md` (and `skills/internal/create-tasks/SKILL.md`) emit a **gate-forced maintenance row** whenever the plan touches compiled surfaces or skills near the L1 budget — enumerating the guard byte pins that will move and the budget reconciliation (slim vs five-field exception), with the implement stage recording those edits in a dedicated disclosure slot. Source: F1, F5.

### F2 — The E2 baseline and the executing worktree are different git topologies

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/121-stateful-skills/test-evidence/baseline-full-suite.txt` lines 1–5; `.specify/specs/121-stateful-skills/test-evidence/implement-stage-status.jsonl`
- **Evidence** (verbatim quote):

  ```
  # implement-entry full-suite baseline (TEST BUDGET slot seq=1)
  # command: SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/121-stateful-skills/baseline-failed.txt
  rootdir: /storage/project/cloud-native-ai/spec-kit
  ```

  The stage itself runs in the private clone (`git branch -r` empty, `git remote -v` empty, no `.specify/state/background-silent-failure.md`). The name-level diff therefore reports three names "new" on every run — `test_script_interface_contract.py::test_t078_*` (needs `origin/master`/`master` for `git merge-base`) and `test_settlement_preservation.py::test_test_budget_keeps_one_baseline_and_at_most_one_closure_slot` (reads a foreign line's untracked state file) — which the implement stage and this review each re-attribute by hand.
- **Why it's a problem**: a baseline is only comparable against its own topology. Capturing it in the shared tree and comparing it in the clone manufactures permanent false-new names, costs manual attribution at every implement and review dispatch, and makes "zero new failures" unprovable without a topology argument.
- **Proposed fix**: capture the E2 baseline inside the same worktree the stage executes in, or record a pinned topology-exclusion list next to the baseline so the diff is empty by construction. Target: `skills/internal/implement-feature/SKILL.md` § Test runs / baseline capture (line 44, "re-capture every frozen baseline this feature").

### F3 — The review dispatch brief over-counts the contract set (`×6` vs five files)

- **Severity**: P2
- **Category**: Documentation
- **Location**: `external` — `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/121-stateful-skills/brief-review.md` line 5 (a dispatch record outside the repository; must be marked external)
- **Evidence** (verbatim quote):

  ```
  - 规格与设计：`requirements.md`（13 FR / 7 SC）、`plan.md`、`research.md`、`data-model.md`、`contracts/` ×6（57 条款）、`quickstart.md`、`feature-ref.md`、`tasks.md`（35/35 关闭 + GATE 行）、`checklists/requirements-quality-2026-12-04.md`（40 CHK）
  ```

  `plan.md` § Phase 1 declares "Contracts | `contracts/` | 5 files, 57 clauses", and `ls contracts/` yields exactly five files. The clause count (57) is correct; the file count is not.
- **Why it's a problem**: a reviewer who derives the artifact denominator from the dispatch record instead of the tree will look for a sixth contract file and either report a phantom missing member or silently discount the discrepancy. The count is one line away from the plan's own machine-checked claim, so the drift is avoidable.
- **Proposed fix**: the SDD driver's review-brief generator derives artifact and clause counts mechanically from the spec directory (`ls contracts/*.md | wc -l`, `grep -cE '^## C-[0-9]{3}'`) instead of handwriting them. Target: `skills/external/sdd-loop-driver/SKILL.md` (brief composition).

### F4 — Two unlabeled readings of the same residual-failure count

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/121-stateful-skills/verification.md` line 123
- **Evidence** (verbatim quote):

  ```
  The broad targeted-set run attributes five residual new-vs-baseline failures to the clone topology / parallel flake (no master/upstream for merge-base, a foreign line's untracked state file absent, one 50 s corpus test flaky under 192-worker load) — see verification-input.md.
  ```

  The formal E3 row reads `new=3` (`implement-stage-status.jsonl`), and this review's re-run of the same selection at `74f81f9a8` reproduces exactly three new names; the two flaky names in the five-name reading passed in the final run. Neither the notes line nor `verification-input.md` labels which run the five belongs to.
- **Why it's a problem**: the permanent verification record now carries two different values for one quantity with no run identity attached. A reader cannot tell the final state from an intermediate one, and the artifact segment's acceptance-honesty check has to re-run the selection to adjudicate — exactly what happened here.
- **Proposed fix**: label every residual-failure reading with its run identity (e.g., "post-T032 run: five; final E3 run: three"), and let the permanent record carry the final E3 reading only. Target: `skills/internal/implement-feature/SKILL.md` § verification-input / E3 recording.

### F5 — Unrequested content deletion in two touched skills (scope)

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/create-skills/SKILL.md` line 164 (condensed replacement); `skills/external/merge-skills/SKILL.md` line 106
- **Evidence** (verbatim quote):

  ```
  -the three touched SKILL.md bodies were slimmed back inside the L1 budget (create 4991/5000, merge 4987/5000) by pointer-izing redundant prose and dropping unpinned rationale
  ```

  Deleted from `create-skills` (git diff `6ad89a031..74f81f9a8`):

  ```
  -This `create-skills` Skill is itself an Execution Subject: its own qualified run evidence routes through `improve-skills`, with the same canonical-owner and outcome-pending rules.
  -A created Skill is an Execution Subject: add a compact `## Self-Improvement Contract` immediately before `## Feedback` — what it MUST identify is owned by [the quality checklist](…) `## Self-Improvement`. Follow the framework's Create-Flow Integration (…); …
  ```

  The sibling subject-creator skills (`create-docs:162`, `improve-docs:149`, `create-pages:200`) still carry their "itself an Execution Subject" sentences; create-skills now does not.
- **Why it's a problem**: the feature's requirements add pointers, not deletions. Dropping prose to buy L1 budget is a legitimate gate-driven move only when it is scheduled or recorded as an explicit exception with a content-equivalence statement — as the run did for `improve-skills` (five-field exception in `shape-gate.txt`). Here the deletions ride a commit message, and create-skills loses a fact its siblings still state.
- **Proposed fix**: treat budget reclamation like the improve-skills case — either a five-field exception or a scheduled slimming row that names the removed content and the owner that still carries it; restore the create-skills self-application sentence within the reclaimed budget. Target: `skills/external/improve-skills/references/skill-slimming-principles.md` + `templates/tasks-template.md`.

## 4. What Worked — Preserve (Brief)

- The closure gate is real this time: `closure-acceptance-check.py` returns `accept` on the committed tree, and the implement receipt carries the payload — the REC-113-01 / REC-114-01 defect class does not recur here.
- The red-first capture is temporal and complete: one 5-key block, 57 failing names at the moment of capture, evidence file retained, and the 11-mutation drill proves each owner face turns the guard red before exact-restore green.
- The notice carrier is a probe-registry extension, not a new mechanism: 1 handler row + 1 binding row + one `compile-embeds` recompile; 60 skill faces render the pure pointer after closeout, command faces carry none, and `compile-embeds --check` is zero-drift.
- The distribution chain is verified end to end: mirrors byte-identical, per-tool copies regenerated, fresh-init fixture installs the owner page and wiring, framework-map row present, container audit delta all legal.
- Evidence binding is machine-checked: 10 sha256 bindings in `verification.md` all match their files; the smoke triple is line-anchored and the checker reads it (`accept`, `pass` 4/4).
- Failure attribution stayed honest: the three new-vs-baseline names are named, explained and reproducible; the review re-verified the clone facts (no remotes; foreign state file absent) rather than taking the claim on trust.

## 5. spec-kit / SDD Improvement Recommendations

> Group by target subsystem. Each recommendation names the exact file or section in the spec-kit repo to change and cross-references the source finding ID(s).

### 5.2 Command Prompt Improvements

- **REC-121-01 — Gate-forced maintenance is a scheduled task class** — Target: `templates/tasks-template.md` (§ Completion Gate / task-row patterns) and `skills/internal/create-tasks/SKILL.md`. Change: when the plan touches a compiled surface or a skill near the L1 budget, the generated task graph MUST carry one maintenance row enumerating the guard byte pins that will move and the budget reconciliation; the implement stage records those edits in a dedicated disclosure slot (not only the commit message). Source: F1, F5. Expected impact: removes the improvisation that let normative prose disappear under a "zero NEW failures" gate.

### 5.3 Automation / Script Improvements

- **REC-121-02 — The E2 baseline lives in the executing worktree** — Target: `skills/internal/implement-feature/SKILL.md` § Test runs / baseline capture (line 44). Change: capture the baseline in the same worktree/clone that executes the stage; when the execution topology differs from the capture topology, pin the topology-dependent test names as pre-classified exclusions beside the baseline. Source: F2. Expected impact: the name-level diff becomes empty by construction instead of requiring manual attribution of three permanent names at every dispatch.

### 5.4 Workflow Improvements

- **REC-121-03 — Brief counts are derived, never handwritten** — Target: `skills/external/sdd-loop-driver/SKILL.md` (review-brief composition). Change: derive artifact/clause counts from the spec directory instead of typing them; a count in a dispatch record that disagrees with the tree is a generation defect. Source: F3. Expected impact: the reviewer's denominator matches the plan's own machine-checked claim.
- **REC-121-04 — One labeled reading per residual-failure quantity** — Target: `skills/internal/implement-feature/SKILL.md` § verification-input / E3 recording. Change: every residual-failure reading carries its run identity; the permanent record carries the final E3 reading only. Source: F4. Expected impact: no five-vs-three drift for a reader or a later checker to adjudicate.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-121-01 — Gate-forced maintenance is a scheduled task class | `templates/tasks-template.md`; `skills/internal/create-tasks/SKILL.md` | F1, F5 |
| P2 | REC-121-02 — The E2 baseline lives in the executing worktree | `skills/internal/implement-feature/SKILL.md` | F2 |
| P2 | REC-121-03 — Brief counts are derived, never handwritten | `skills/external/sdd-loop-driver/SKILL.md` | F3 |
| P2 | REC-121-04 — One labeled reading per residual-failure quantity | `skills/internal/implement-feature/SKILL.md` | F4 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason (F3's dispatch brief).
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: zero P0 findings were raised, so the P0 independent-validation pass is vacuously satisfied ("No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.").

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.