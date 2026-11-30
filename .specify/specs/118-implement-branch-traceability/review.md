# Specification-Driven Development (SDD) Process Review Report: Implement Declared-Branch Traceability（实现声明分支追溯）

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 118 |
| Requirement Key | 118-implement-branch-traceability |
| Requirement Name | Implement Declared-Branch Traceability（实现声明分支追溯） |
| Related Feature | 118 Implement Declared-Branch Traceability（实现声明分支追溯） |
| Repository | spec-kit (worktree `.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability`) |
| Repository URL | Remotes present: `origin` = `git@github.com:github/spec-kit.git` (upstream), `github` / `gitee` / `gitlab` = `cloud-native-ai/spec-kit` forks. **No remote contains the reviewed commits** — see the reachability row below. |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty. Cite absolute paths plus `git show <sha>:<path>` recovery instructions instead of URLs. |
| Branch | `118-implement-branch-traceability` |
| Commit SHA | `d83829e5c4155a8a249b0e39d54a6fd5fe38712e` (short: `d83829e5c`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability` |
| Review Date | 2026-11-30 |
| Reviewer (Agent) | Qoder CLI — SDD review stage executor (unattended dispatch) |
| Environment | Linux x86_64 (kernel 5.10.134), bash; Python 3.11.11 (`/usr/local/bin/python3`), pytest 8.4.2, git 2.43.5 |
| spec-kit Source Snapshot | This repository itself at `d83829e5c` (framework source hat); CLI version `0.0.22` (`declared-branch-check.py --version` resolves it from `pyproject.toml`) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| review.md (this report) | — | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/review.md` | Four segments plus ARC, produced by this run |
| code-review.md | 861 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/code-review.md` | Code segment record with the 207-file coverage receipt |
| requirements.md | 169 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/requirements.md` | 8 FR / 7 SC / 9 assumptions / 5 clarify adjudications |
| plan.md | 206 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/plan.md` | Technical context, 24-principle Constitution Check, T-001/T-002, EP-001…EP-006 |
| tasks.md | 231 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/tasks.md` | 22 rows, DoD-1…6, GATE-1…5, 27-clause green partition |
| verification.md | 113 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/verification.md` | Entry baseline, smoke triple, 7 SC rows with sha256 evidence bindings, declared-branch reading |
| data-model.md | 59 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/data-model.md` | DM-001…DM-006, I-1…I-10, anchor grammars |
| contracts/checker-interface.contract.md | 74 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/contracts/checker-interface.contract.md` | C-101…C-112 |
| contracts/gate-reading.contract.md | 52 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/contracts/gate-reading.contract.md` | C-201…C-207 |
| contracts/containment-guards.contract.md | 72 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/contracts/containment-guards.contract.md` | C-301…C-308 |
| quickstart.md | 62 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/quickstart.md` | 8 implementation-time scenarios + 2 plan-time sanity checks |
| research.md | 145 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/research.md` | Findings F-1…F-8, decisions D-1…D-7, no open questions |
| feature-ref.md | 32 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/feature-ref.md` | FR→clause and SC→evidence maps |
| checklists/requirements.md | 47 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/checklists/requirements.md` | Requirements-stage checklist (historical record) |
| checklists/requirements-quality-2026-11-30.md | 90 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/checklists/requirements-quality-2026-11-30.md` | 39 dated requirement-quality items |
| test-evidence/ | 110 files | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/test-evidence/` | Stage and gate captures, inventories, review captures |
| notes/ | 178 (4 files) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/specs/118-implement-branch-traceability/notes/` | Red-first evidence, pre-change measurements, quickstart run, analyze repair record |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Requirements scaffold from the introspection brief | `a97ddbd3b` (docs subject: "scaffold requirements from introspection brief") | none (stage entry) |
| 2 | Execution flow class declared for dispatch | `74f3a5cc7` ("declare execution flow class for dispatch") | none |
| 3 | Requirements stage artifact | `470b19ed9` — requirements.md, checklist, validator and gate evidence | none |
| 4 | Requirements records | `39b411057` — run determination, exec-quant, feedback, close-out receipt | none |
| 5 | Clarify stage (Mode A) | `9eabd4e35` — QA-1…QA-5 adjudications, Feature 118 binding, registry row | none |
| 6 | Clarify records | `bce68ea1d` | none |
| 7 | Plan stage | `cc2ae04ac` — plan, research, data-model, contracts ×3, quickstart, feature-ref | none |
| 8 | Plan records | `d65f073a6` | none |
| 9 | Tasks stage | `029bbe369` — tasks.md (22 rows), coverage baseline, gate captures | none |
| 10 | Tasks fixup | `06bd969f9` — T001 widened to both inherited 113 settle records | in-stage fixup (disclosed at the tasks receipt) |
| 11 | Tasks records | `39876dbf3` | none |
| 12 | Settle-leg side effect landed | `0327af0c6` — subject quoted in F1; the commit carries another line's (113) session records this line's engine call rewrote | **deviation** — a cross-feature records commit forced by the run-determination settle leg (F1) |
| 13 | Checklist stage | `b44985634` — dated 39-item requirements-quality checklist + validator/selfcheck/gate/concurrency captures | none (checklist is a non-advancing stage) |
| 14 | Checklist records | `5896eda43` | none |
| 15 | Analyze round 1 | `d3b322f5e` — 22 findings, 3 HIGH open | repair cycle (expected outcome, but a second analyze round was needed) |
| 16 | Analyze repair round 1 | `3e14985e0` — 3 HIGH + mechanically fixable MEDIUM/LOW closed | in-flight repair before implement |
| 17 | Analyze repair records | `62b784cd4` | none |
| 18 | Re-analysis (analyze2) | `4435bb2e1` — C/H-clean report; this commit is the implement entry baseline (`baseline_commit` in verification.md) | none |
| 19 | Implement setup | `47f228fc8` — entry baseline row, fixture base tree, pre-change measurements | none |
| 20 | Implement foundational | `707d9b408` — red-first modules + evidence, checker, owner text, template slots, three mirrors | none |
| 21 | Implement user-story verification | `f2e9ae30f` — US1–US3 evidence, containment proofs, marker-deletion drill | none |
| 22 | Implement close | `1027ec4c4` — quickstart run, self-application reading, gates 1–5, status flip | none |
| 23 | Implement records | `d83829e5c` — run determination, exec-quant, feedback, close-out receipt, post-change capture | none |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 4 | Quality-of-life. Compounding gains across many specs. |

(Counts cover the process-segment findings in Section 3. The artifact segment's two P2 findings are carried in § 2.2; the code segment's findings are carried in `code-review.md`.)

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 4 |
| Workflow | 1 |
| Documentation | 0 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 3ebc4701fb3abbfc95e9df2dbd87f53308cb0823 | the resolved diff base (`git-delta-review.sh base --spec`) |
| Head commit | d83829e5c4155a8a249b0e39d54a6fd5fe38712e | the run-start `HEAD`, fixed for the run |
| Base source | feature-first-commit | the resolution tier the code segment reported |
| Renderer mode | text | the code record's header marker (`renderer: text`) |
| Changed / judged / skipped / gap files | 207 / 24 / 183 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | not-evaluated | receipt rule: legal skips do not count as coverage credit; 0 gap, 0 blocking |
| Gate verdict | allow | `report --summary --file` exits 0: 0 `blocking`, 0 `important`; 1 `suggestion`, 1 `nitpick`, 1 `praise` |
| Reason, when one applies | segment `not-evaluated` because 183 files were skipped under legal reasons (182 `non-code-file` / `generated` records and mirrors under `.specify/`, plus the one binary fixture `tests/fixtures/declared-branch-traceability/deleted/src/blob.bin`); the 24 judged files are the 3 edited sources, the 2 new test modules and the fixture topic. No `blocking` entry exists. Capture: `capture: skipped hat=framework basis=root owns framework source directories (templates/skills/shared/scripts/src/specify_cli); owner=.specify/shared/definitions/dogfooding-definitions.md § 2.1; triage=run` — a framework-hat repo records zero entries and no five-value capture token | verdict sources |
| Uncommitted scope | none at receipt time — the only untracked path then was this run's own record `code-review.md`, a review-stage output; the three review captures (`review-smoke.txt`, `review-tests.txt`, `review-arc.json`) landed after the receipt and are review-stage outputs too, disclosed and never concluded over | the record's receipt context |
| Record | .specify/specs/118-implement-branch-traceability/code-review.md | written because the triage value is `run` |
| Archive | none | first code-segment record for this feature |

The code findings live in `code-review.md` and are read there: `suggestion` — `main()` maps an uncaught OSError to exit 1, colliding with C-111's "reading red"; `nitpick` — the `_inventory_rel` fallback can emit an absolute inventory path, which DM-006's slot grammar does not admit; `praise` — the determinism case drives two real derives and the contract tests exercise only the real CLI surface. No `blocking` entry exists.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | requirements.md, plan.md, tasks.md, verification.md, data-model.md, contracts/ (3 files), quickstart.md, research.md, feature-ref.md, checklists/ (2 files), test-evidence/ (110 files) | the stage rules plus plan.md § Project Structure (Documentation block) |
| Coverage line | 11 / 11 | all 11 expected members present on disk |
| Missing members | none | — |
| Segment verdict | pass | zero P0/P1 findings; two P2s carried below |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | .specify/specs/118-implement-branch-traceability/verification.md | 84 | — | The SC-005 value asserts "the five-item allowed set" but no artifact enumerates five items — the reader cannot recompute the aggregate; `contracts/containment-guards.contract.md` C-303 names three mirror-closure pairs plus two literal-pinned tests plus one fixture topic. Name the C-303 enumeration (or point at the contract) in the value cell. |
| P2 | .specify/specs/118-implement-branch-traceability/tasks.md | 5 | — | The Related Feature line carries a frozen `（status: Planned）` literal; both status carriers (features.md row, feature detail) now read `Implemented`. The feature detail owns the status; a copied literal drifts the moment the lifecycle moves. Drop the status annotation (or mark it as a dated snapshot). |

All seven SC evidence bindings were re-measured at review time: every `evidence_path` exists, is non-empty, and its file sha256 equals the recorded `evidence_sha256`; the smoke triple is complete; the red-first record exists with command, output and exit status. Traceability holds: all 8 FRs and 7 SCs are mapped in tasks.md § Requirement Coverage Map, every task row is closed, and every SC reaches an existing evidence artifact.

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 3ebc4701fb3abbfc95e9df2dbd87f53308cb0823 | the resolved diff base |
| Head commit | d83829e5c4155a8a249b0e39d54a6fd5fe38712e | the run-start `HEAD`, fixed for the run |
| Base source | feature-first-commit | the tier `git-delta-review.sh` reported |
| Smoke command | `python3 scripts/python/declared-branch-check.py derive --baseline 4435bb2e1ddce67b00c6c2b7d4a1dc82b7dc6114 --feature-dir .specify/specs/118-implement-branch-traceability` | recorded verbatim (verification.md `smoke_command`) |
| Smoke exit code | 0 | the integer this review's fresh rerun returned (`EXIT=0`) |
| Smoke evidence path | .specify/specs/118-implement-branch-traceability/test-evidence/t021-self-application-derive.txt | exists, non-empty (5 lines, `declared=89 traced=89 untraceable=0`, `EXIT=0`); the fresh rerun capture is `test-evidence/review-smoke.txt` |
| Scope and regression verdict | scope: the product delta is exactly the allowed set — 3 edited sources (`skills/internal/implement-feature/SKILL.md`, `templates/verification-log-template.md`, `scripts/python/declared-branch-check.py`), their 3 generated mirrors, 2 new test modules and the one fixture topic (25 paths outside `.specify/`; the spec/records changes are stage outputs, not product scope); the edited sources are additive-only with zero deleted lines (`git diff base..head` deletions = 0) and every added line inside its declared region. regression: name-level comparison is `LC_ALL=C comm -13` empty against the pre-edit 225-name baseline (223 current); mirror `--check` exit 0; the two new modules re-run green at review time (12 passed, `test-evidence/review-tests.txt`) | this segment's own reading |
| Segment verdict | pass | no finding this round |

No finding rows this round.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | Implemented | the bound feature detail's `**Status**:` line and the registry row at judgment time |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `scripts/python/closure-acceptance-check.py --json`, never recomputed here (judgment-time payload archived at `test-evidence/review-arc.json`) |
| Comparison verdict | agree | checker `verdict=accept` agrees with the claim; `pass=2` so `F-ACCEPTANCE` does not fire |
| Failed condition, on refusal | none | the checker's four completion conditions all read true: `no_open_rows`, `status_row_per_criterion`, `every_final_path_pass`, `smoke_record_pass` |
| Fixed item, on refusal | none | the refusal branch was not entered |

**Disposition**: the four state-machine conditions of `feature-details-template.md` § Canonical Status State Machine hold — zero deferred `[~]` rows; review evidence produced (`review.md`, `code-review.md`); the current code record carries zero `blocking`; `final_path` 2/2 `pass` with no waiver needed — and the Acceptance Reality Check agrees. The `Implemented → Ready for Review` transition is **ALLOWED**; both carriers flip to `Ready for Review`.

## 3. Findings (Problems & Improvement Targets)

### F1 — The run-determination settle leg rewrites another line's records and forces a cross-feature commit

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `scripts/python/run-determination.py` (settle leg); the written records live under `.specify/session/`
- **Evidence** (verbatim quote):

  ```
  chore(118-implement-branch-traceability): settle prior 113 plan/tasks determination records (engine side effect)
  ```

  and the implement stage had to plan for the residue up front (`.specify/specs/118-implement-branch-traceability/tasks.md:92`, T001):

  ```
  if every dirty entry is a known settle record disclosed by earlier stage receipts (the 113-scoped run-determination records `.specify/session/20261128T015944Z-run-determination-speckit-plan-r20261128t014100z-113-plan.md` and `.specify/session/20261128T021416Z-run-determination-speckit-tasks-r20261128t021357z-113-tasks.md`, both updated by this line's settle legs), commit them together as one disclosed records commit so the entry tree is clean
  ```

- **Why it's a problem**: a wrap-up step of one feature's line rewrites records that belong to another feature's line (113). The 118 line then must either leave another feature's records uncommitted or carry a cross-feature commit whose subject has to explain the engine side effect; the plan and tasks stages both disclosed the residue, and a dedicated commit (`0327af0c6`) was needed. Every unattended line that follows another line in the same working tree pays the same toll.
- **Proposed fix**: apply REC-118-01 — the settle leg writes its own per-line/per-run record (keyed by the run it settles) instead of rewriting the predecessor's record in place, or it skips settlement when the target record belongs to a different feature and leaves the owning line's own next run to settle it.

### F2 — GATE-1's declared comparison omits the normalization its inputs actually need

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `scripts/bash/run-tests.sh` (`--names-out` writer) and `.specify/specs/118-implement-branch-traceability/tasks.md:23` (GATE-1)
- **Evidence** (verbatim quote, GATE-1 as declared):

  ```
  - GATE-1: 测试相对基线零新增失败 — check: 基线与其后各运行一次 `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out <file>`（失败名基线的路径与比较形态由 `/speckit.implement` § Test runs 拥有），`LC_ALL=C comm -13 <baseline-list> <current-list>` 为空
  ```

  The form the implement stage actually had to run (`test-evidence/t022-final-comm.txt:3`):

  ```
  $ LC_ALL=C sort -u baseline-failed.txt; LC_ALL=C sort -u current-failed-run2.txt; LC_ALL=C comm -13 <baseline> <run2>
  ```

- **Why it's a problem**: `comm` requires sorted inputs, but the declared check starts at `comm -13`; the runner writes its name list in enumeration order under the ambient locale, so the comparison only works after both sides are re-sorted `LC_ALL=C`. The normalization is external knowledge an executor has to re-derive each run — and a locale-mixed sort can silently reorder names and turn a clean run into a false diff.
- **Proposed fix**: apply REC-118-02 — `run-tests.sh --names-out` emits the file already normalized (`LC_ALL=C sort -u`), and the GATE-1 owner text states that the emitted list is the comparison-ready form.

### F3 — A wall-clock-sensitive digest test turns the fast-tier gate red at a second boundary

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `tests/unit/test_status_digest_unit.py::test_c43_two_renders_over_one_registry_are_byte_identical`; mechanism at `.specify/scripts/python/status-digest.py:327-329`
- **Evidence** (verbatim quote, `test-evidence/t022-flaky-attribution.txt:14`):

  ```
  - Mechanism: `status-digest.py` computes `age_seconds = max(0, int((now - last_activity).total_seconds()))`
    (.specify/scripts/python/status-digest.py:327-329). Two subprocess renders that straddle a
    wall-clock second boundary necessarily differ by 1; the test strips only `generated_at`.
  ```

- **Why it's a problem**: the test compares two subprocess renders byte-for-byte after stripping only `generated_at`, so a boundary crossing between the two renders produces a false red under parallel load. The implement stage's first full-suite read was contaminated by it, forcing an attribution record and a declared-form re-run — time spent on a test defect unrelated to any change under review.
- **Proposed fix**: apply REC-118-03 — normalize `age_seconds` (or freeze the clock) in the compared projection so the determinism assertion tests the render, not the wall clock.

### F4 — The full-tier gate reading is tree-snapshot-sensitive but the clean-tree precondition is unstated

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/internal/implement-feature/SKILL.md` § Test runs (full-tier guidance)
- **Evidence** (verbatim quote, `.specify/retention/closeout/20261130T105551Z-r20261130T1055Z-118i-implement.md:34`):

  ```
  - **Full-tier execution**: `run-tests.sh --full` captured (`t022-full-tier-run.txt`); five extra names attributed — one pre-existing slow-tier corpus drift (reproduced on the pre-edit tree) and four dirty-tree artifacts of the run's own in-flight writes (three re-run green on the clean tree; the fourth is the known tree-sensitive context-readonly test that also flaked in the pre-edit baseline).
  ```

  and the same receipt's cost accounting (`:41`):

  ```
  A protocol that runs `--full` only on a committed clean tree (and keeps the fast-tier GATE-1 runs as the sole in-flight form) would have saved roughly two full-suite cycles.
  ```

- **Why it's a problem**: the full-tier reading includes tests that read the working tree, so running it while the run's own writes are still in flight yields false reds that must be attributed one by one. The owner text does not state the precondition, so every run rediscovers it and pays two extra suite cycles.
- **Proposed fix**: apply REC-118-04 — state in the owner skill that a full-tier gate reading is taken on the committed clean tree (fast-tier runs remain the in-flight form), or make the tree-sensitive tests derive their fixture from `HEAD`.

### F5 — Three installed bash mirrors lose the executable bit while `sync-mirrors.py --check` reports zero drift

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `scripts/python/sync-mirrors.py` (drift check compares bytes only); mirrors under `.specify/scripts/bash/`
- **Evidence** (verbatim quote, `git ls-files -s`):

  ```
  100644 683f29f0adc2eb753d357ee2db8478721a007d1f 0	.specify/scripts/bash/check-prerequisites.sh
  100755 b28850b31ab59758aa4cd9f9afe2971ec51730b0 0	scripts/bash/check-prerequisites.sh
  ```

  Enumerated drift (mode source → mirror), three files:
  `check-prerequisites.sh`, `generate-instructions.sh`, `run-tests.sh` — all `100755` at the source and `100644` in `.specify/`. Direct invocation of the installed copy fails:

  ```
  /bin/bash: .specify/scripts/bash/check-prerequisites.sh: Permission denied
  ```

- **Why it's a problem**: the source and mirror are byte-identical, so `--check` is green, but the installed copy is not executable; an agent or user who invokes the `.specify/` copy directly — the natural installed-path form, and how this review's prerequisite step first failed — hits exit 126. The mirror contract claims parity while the runnable property differs.
- **Proposed fix**: apply REC-118-05 — the mirror writer preserves the source's executable bit (and repairs an existing mismatch), and `--check` compares the mode alongside the bytes.

## 4. What Worked — Preserve (Brief)

- Red-first is real: 12 contract tests failed before any implementation line, with the command, output and exit status archived (`notes/red-first-evidence.md`, `test-evidence/red-first-run.txt`).
- The 27-clause partition is exact: every clause is claimed by exactly one green row, `validate-tasks.py` PASS 0/0.
- Evidence binding is checkable: all seven SC rows carry sha256 values, and every hash re-verified equal at review time.
- Containment is demonstrated, not asserted: an allowed-set drift guard, an additive-only diff check with declared insertion regions, and a marker-deletion drill that turned red then green after an exact restore.
- The single-owner rule is machine-pinned: the reading marker appears exactly once in the owner skill, and three mirror pairs are asserted byte-equal by contract tests.
- Flakes are attributed rather than hidden: the status-digest wall-clock race is documented with mechanism, scope check and the handling path.
- The code segment's receipt is honest: 207 changed files, 24 judged, 183 legal skips with named reasons, 0 gap, 0 `blocking`, and the framework-hat capture discloses its basis instead of forcing a five-value token.

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC-118-06 — The tasks header never copies a feature status literal** — Target: `templates/tasks-template.md` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/templates/tasks-template.md`, line 10: `**Related Feature**: [FEATURE_ID] [FEATURE_NAME] (from .specify/features.md)`). Change: state that the Related Feature line carries the id and name only and that the feature detail owns the status — no status literal is copied into tasks.md. Source: A-F2 (§ 2.2). Expected impact: a tasks header cannot contradict the lifecycle.

### 5.3 Automation / Script Improvements

- **REC-118-01 — Settle leg writes its own record; never rewrite another line's record in place** — Target: `scripts/python/run-determination.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/scripts/python/run-determination.py`). Change: the settle outcome lands in a per-line/per-run record keyed by the run being settled, or settlement is skipped when the target record belongs to another feature and left to the owning line. Source: F1. Expected impact: feature-scoped records commits stop absorbing another feature's writes.
- **REC-118-02 — The runner emits a comparison-ready failure-name list** — Target: `scripts/bash/run-tests.sh` (`--names-out` writer; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/scripts/bash/run-tests.sh`). Change: write the names file already `LC_ALL=C sort -u` normalized, and let the GATE-1 owner text state that the emitted form is the comparison form. Source: F2. Expected impact: no executor re-derives the normalization, and no locale mix can fabricate a diff.
- **REC-118-03 — Digest determinism compares the render, not the clock** — Target: `tests/unit/test_status_digest_unit.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/tests/unit/test_status_digest_unit.py`). Change: strip or freeze `age_seconds` in the compared projection of `test_c43_two_renders_over_one_registry_are_byte_identical`. Source: F3. Expected impact: the fast-tier gate stops producing boundary-crossing false reds.
- **REC-118-05 — Mirror parity includes the executable bit** — Target: `scripts/python/sync-mirrors.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/scripts/python/sync-mirrors.py`). Change: preserve the source file mode when writing a mirror (repairing the existing three `100755 → 100644` drifts for `check-prerequisites.sh`, `generate-instructions.sh`, `run-tests.sh`), and compare modes in `--check`. Source: F5. Expected impact: an installed copy that claims parity is also runnable.

### 5.4 Workflow Improvements

- **REC-118-04 — Full-tier gate readings run on the committed clean tree** — Target: `skills/internal/implement-feature/SKILL.md` § Test runs (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/skills/internal/implement-feature/SKILL.md`). Change: state the clean-tree precondition for a full-tier gate reading (fast-tier runs remain the in-flight form), or make the tree-sensitive tests derive their fixture from `HEAD`. Source: F4. Expected impact: two avoidable full-suite cycles per run disappear.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-118-01 Settle leg writes its own record | scripts/python/run-determination.py | F1 |
| P2 | REC-118-02 Runner emits a comparison-ready failure-name list | scripts/bash/run-tests.sh | F2 |
| P2 | REC-118-03 Digest determinism compares the render, not the clock | tests/unit/test_status_digest_unit.py | F3 |
| P2 | REC-118-04 Full-tier readings on the committed clean tree | skills/internal/implement-feature/SKILL.md § Test runs | F4 |
| P2 | REC-118-05 Mirror parity includes the executable bit | scripts/python/sync-mirrors.py | F5 |
| P2 | REC-118-06 Tasks header never copies a feature status literal | templates/tasks-template.md | A-F2 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

**Same-author condition**: not held — every reviewed artifact and the commit under review predate this review session and were produced by earlier stage executors of the same unattended line (requirements / clarify / plan / tasks / checklist / analyze / implement executors). The objective-analysis gate therefore did not fire for detection; no P0 was raised, so no P0 validation wave was required.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.