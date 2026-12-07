<!--
  Self-contained process review report for spec-kit framework maintainers.
  Produced by /speckit.review (four segments in the fixed order process → artifact → implementation → code, plus the Acceptance Reality Check).
-->

# Specification-Driven Development (SDD) Process Review Report: Driver Gate Batch — 驱动门批

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits narrative summaries of artifact contents.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 119 |
| Requirement Key | `119-driver-gate-batch` |
| Requirement Name | Driver Gate Batch — 驱动门批（条款形态、TDD 切段、验证器判死、预算序列、复发计数） |
| Related Feature | 119 Driver Gate Batch（驱动门批） |
| Repository | `spec-kit` (worktree directory basename `119-driver-gate-batch`) |
| Repository URL | `git@github.com:cloud-native-ai/spec-kit.git` (`github` remote); `origin` is the upstream `git@github.com:github/spec-kit.git` and does **not** hold these commits |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty — the commit is unpushed, so no URL citation resolves. Cite absolute paths plus `git show <sha>:<path>` instead. All four remotes are SSH-only, so `blob/` URLs could not be rendered even if the commit were pushed. |
| Branch | `119-driver-gate-batch` |
| Commit SHA | `a5a1a03eaf991497b385bb0e804814df5473ca64` (short: `a5a1a03ea`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/119-driver-gate-batch` |
| Review Date | 2026-12-07 |
| Reviewer (Agent) | Qoder (unattended SDD loop driver, review stage, round 1) |
| Environment | Linux 5.10.134-15.2.al8.x86_64; GNU bash 4.4.20; CPython 3.11.11; pytest 8.4.2 with xdist |
| spec-kit Source Snapshot | this repository @ `a5a1a03ea`; `pyproject.toml` `version = "0.0.22"` |

**Reviewed interval.** `base=cc909e99c24a176bb4a3fcb8b890bcad5983839d` → `head=a5a1a03eaf991497b385bb0e804814df5473ca64`, 8 commits, 67 files, +4450/−103. Reproduce with `git log --oneline cc909e99c..a5a1a03ea` and `git diff cc909e99c..a5a1a03ea`.

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 262 | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/119-driver-gate-batch/.specify/specs/119-driver-gate-batch/requirements.md` | 22 FR / 8 SC / 5 user stories / 4 shared strings / 16 edge cases / 9 adjudicated assumptions |
| plan.md | 184 | `…/.specify/specs/119-driver-gate-batch/plan.md` | 24-row Constitution Check, 2 decision tensions, 7 execution premises, 6 contracts, mirror obligations |
| tasks.md | 254 | `…/.specify/specs/119-driver-gate-batch/tasks.md` | 36 tasks in 7 phases, 58/58 clause partition, DoD + 6 completion gates |
| data-model.md | 31 | `…/.specify/specs/119-driver-gate-batch/data-model.md` | 5 entities (E-1…E-5) + 10 invariants |
| quickstart.md | 17 | `…/.specify/specs/119-driver-gate-batch/quickstart.md` | 10 prose scenarios |
| feature-ref.md | 47 | `…/.specify/specs/119-driver-gate-batch/feature-ref.md` | FR → clause map, SC → evidence map, mirror pointer |
| verification.md | 129 | `…/.specify/specs/119-driver-gate-batch/verification.md` | 8 SC status rows, smoke triple, 8 sha256-bound evidence records |
| contracts/ (6 files) | 198 | `…/.specify/specs/119-driver-gate-batch/contracts/` | C-101…C-608 across six clause families |
| checklists/ (2 files) | 119 | `…/.specify/specs/119-driver-gate-batch/checklists/` | 17-item answered requirements checklist; 37-item unanswered driver-gates checklist |
| test-evidence/ (41 files) | — | `…/.specify/specs/119-driver-gate-batch/test-evidence/` | clarify/plan/tasks/analyze readings, 4 analyze reports, 3 repair records, implement evidence, containment records, this review's E3 row and run logs |
| notes/ (3 files) | 220 | `…/.specify/specs/119-driver-gate-batch/notes/` | pre-change measurements, red-first evidence, quickstart walk |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Requirements scaffolded from an introspection brief | `ddf22e2b6` | none |
| 2 | Execution flow class declared | `1d6a6a8e9` — also the containment referent used by SC-008 for the rest of the line | none |
| 3 | Five gates specified; Feature 119 bound; eleven clarifications self-adjudicated | `21853c016`, `5bae344ae` | none (unattended self-adjudication is the declared mode) |
| 4 | Plan artifacts + 6 contracts (58 clauses); feature advanced `Draft → Planned` | `992d33371`, `74b8c65d2` | none |
| 5 | Tasks (36) + checklists (37-item driver-gates) | `310fcb128`, `f493e9c59` | none |
| 6 | Analyze round 1: 0 CRITICAL / 9 HIGH | `72b653cd7` | none |
| 7 | Repair round 1 closes 9 HIGH | `31b62ebc2` | none |
| 8 | Analyze round 2 finds a new HIGH (E-34); repair round 2 closes it | `98d611e17`, `1b838dab0` | the repair fixed only the artifact the finding named; the sibling fan-out was re-found next round (F4) |
| 9 | Analyze round 3 finds a new HIGH (E-36) | `248b147b2` | same shape as row 8 |
| 10 | **U5 stall**: analyze attempt 3 exhausted (retry limit 3) | state spine `## U5 STALL — 2026-11-30T10:49:05Z (reentry-required)` — "analyze (attempt 3 exhausted; retry limit 3)" | the line stalled and reported instead of silently waiting — the prescribed behaviour |
| 11 | User authorized a fourth analyze attempt | state spine `## USER AUTHORIZATION — 2026-11-30T13:04:42Z` | none |
| 12 | **Incident**: the authorized analyze4 was dispatched 2026-11-30 but left no report, and the resume dispatch truncated its status/log/raw stream | state spine `## EVIDENCE NOTE — pre-resume analyze4 — 2026-12-07T09:10Z` — "the resume dispatch truncated the old analyze4 status/log/raw stream; only the status record survived" | deviation: one authorized analyze round produced no artifact and its raw stream was destroyed |
| 13 | Fresh analyze4: CRITICAL 0 · HIGH 0, carried LOW ×5 | `cc909e99c` (**review base**) | none |
| 14 | Implement attempt 1 killed by a host cap after US1/US2 | state spine `## DRIVER — implement dispatch — 2026-12-07T09:46Z` — "attempt 1 killed by host cap after US1 (92311143e, dddfc83b8); resume" | deviation: a stage was interrupted and resumed |
| 15 | US1…US5 landed red-first with mirror regeneration | `92311143e`, `dddfc83b8`, `179cc8e1f`, `609f49f15`, `46abf9463` | none |
| 16 | Containment drift test + name-level evidence | `b71f23d20` | the recorded `--names-out` run was a 14-file targeted set, not the full suite GATE-1 declares (A2) |
| 17 | Verification, quickstart walk, status flip `Planned → Implemented` | `e1d3e8368` | none |
| 18 | Wrap-up records: run determination, exec quant, one feedback entry | `a5a1a03ea` (**review head**) | the same commit also rewrote two other features' committed run-determination records (I1) |
| 19 | Review dispatched over `cc909e99c..a5a1a03ea` | state spine `## STAGE RESULT — implement` — "REVIEW dispatch: base=cc909e99c head=a5a1a03ea sentinel=REVIEW-DONE" | none |
| 20 | **E3 stage-status rows absent for five completed stages** | `python3 skills/external/sdd-loop-driver/scripts/audit-test-budget.py --spine <spine> --spec-dir .specify/specs/119-driver-gate-batch` → "stages=6 complete=1 … status=fail", exit 1 | deviation: clarify / plan / tasks / checklist / analyze left no E3 row (F24) |

## 2. Findings Summary

Counts below are the **process segment's** findings (§3). The artifact and implementation segments carry their own rows in §2.2 and §2.3 and are never merged into these counts; the code segment uses its own six-level family and appears only in §2.1.

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 17 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 7 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 7 |
| Command Prompt | 1 |
| Automation / Scripts | 9 |
| Workflow | 5 |
| Documentation | 2 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` | the resolved diff base |
| Head commit | `a5a1a03eaf991497b385bb0e804814df5473ca64` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier `git-delta-review.sh base` reported for the caller's explicit `--since/--head` |
| Renderer mode | `text` | the code record's header marker (`renderer: text`) |
| Changed / judged / skipped / gap files | 67 / 10 / 57 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | `pass` | one of the four closed values the `code-review` skill owns |
| Gate verdict | `allow` | `git-delta-review.sh report --summary --file <record>` — `blocking_entries=0`, `gate=allow` |
| Reason, when one applies | `none` | — |
| Uncommitted scope | `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` is modified in the working tree and lies outside `base..head`; this code segment issues no verdict over it. | disclosed, never concluded over; the same sentence lives in `.specify/specs/119-driver-gate-batch/code-review.md` |
| Record | `.specify/specs/119-driver-gate-batch/code-review.md` | written because the triage value is `run` |
| Archive | `none` | a first run — no previous record existed |

This subsection carries the verdict and the pointers only. The findings themselves — 0 `blocking`, 3 `important`, 8 `suggestion`, 0 `nitpick`, 0 `question`, 1 `praise` — live in `.specify/specs/119-driver-gate-batch/code-review.md` and are read there. Client capture did not run: this repository is the framework hat (`capture: skipped hat=framework basis=root owns framework source directories (templates/skills/shared/scripts/src/specify_cli); owner=.specify/shared/definitions/dogfooding-definitions.md § 2.1; triage=run`), so no state token from the five-value capture set applies.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `requirements.md`, `plan.md`, `tasks.md`, `contracts/`, `data-model.md`, `quickstart.md`, `verification.md`, `feature-ref.md`, `checklists/`, `test-evidence/` | the union of the standard spec-stage set and `plan.md` § Project Structure (lines 90–101), which additionally declares `feature-ref.md`, `checklists/` and `test-evidence/` |
| Coverage line | 10 / 10 | present members / expected members |
| Missing members | none | every expected member is on disk |
| Segment verdict | `blocked` | one P0 acceptance-honesty finding (A1) plus eight P1 findings |

| Member | Verdict |
|--------|---------|
| `requirements.md` | present; no finding |
| `plan.md` | present; A12 |
| `tasks.md` | present; A2, A4, A13 |
| `contracts/` | present; A11 |
| `data-model.md` | present; no finding |
| `quickstart.md` | present; no finding |
| `verification.md` | present; A5, A8, A9 |
| `feature-ref.md` | present; no finding |
| `checklists/` | present; no finding (the unanswered-items problem is a process finding, F3) |
| `test-evidence/` | present; A3, A6, A7, A10, A14 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P0 | `.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md` | 3–5, 7, 32 | none | The record asserts that every red run preceded its implementation row and that the pasted output is the runner's own tail with the runner's exit status; the commit graph and the file's own content contradict both. `notes/` is not plan-declared, but `tasks.md:100` (T005) and `tasks.md:119` (T013) mandate this file as the red-first record, so it is inside this segment's subject. |
| P1 | `.specify/specs/119-driver-gate-batch/tasks.md` | 27 | none | GATE-1 declares a whole-tree property ("Full suite has zero NEW failed test names") whose check is closure-slot-owned; the recorded reading is a 14-file / 180-test run, and GATE-1's literal command omits `--full`, so even executed literally it would produce a `tier=fast` reading. |
| P1 | `.specify/specs/119-driver-gate-batch/test-evidence/containment-review.txt` | 43–46 | none | The reconciliation attributes a `"27 A"` quotation to Reviewer A that appears nowhere in Reviewer A's recorded section, and claims the verified count matches `containment-diff.txt`, which records 27 `A` + 1 `M` under `tests/` (the capture is one commit stale). |
| P1 | `.specify/specs/119-driver-gate-batch/tasks.md` | 5 | none | `Related Feature` records the registry row's status as `Planned` while `.specify/features.md` row 119 now reads `Implemented` — the same fact stated differently in two artifacts. |
| P1 | `.specify/specs/119-driver-gate-batch/verification.md` | 37, 41, 45 | none | Three `SC-NNN_value` rows quote per-file pass counts (7 / 10 / 7) that appear in no sha256-bound evidence file; they exist only in the unbound `notes/quickstart-run.md`. |
| P1 | `.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt` | 1–11 | none | The five gate "raw readings" are trimmed excerpts with no pytest session header, no summary line and no exit status, while the same run's baseline capture is a full log; `implement-us5.txt:55-61` additionally appends an author-written disclosure block into the artifact that `evidence_sha256` binds. |
| P1 | `.specify/specs/119-driver-gate-batch/notes/baseline-full-suite.log` | 1 | none | The only full capture in the feature is untracked: `.gitignore:40` (`*.log`) ignores it, so the reviewed range carries no full-capture evidence and the 226-name baseline's raw referent is unreachable without re-running the full suite. |
| P1 | `.specify/specs/119-driver-gate-batch/verification.md` | 10 | none | `post_change_commit=b71f23d20` is two commits behind the interval this review judges and excludes the commit that lands `verification.md` itself, the DoD status line and the registry row. |
| P1 | `.specify/specs/119-driver-gate-batch/verification.md` | 116–121 | none | The Notes explain the absence of `verifier-dispatch` rows by asserting the `driver-u4` / `host-no-subagent` path, while the same run's `containment-review.txt` records two fresh-context reviewers dispatched on `b71f23d20`; no rule decides whether such a reviewer is a verifier dispatch. |
| P2 | `.specify/specs/119-driver-gate-batch/test-evidence/containment-diff.txt` | 1 | none | The capture's stated command (`git diff --name-status 1d6a6a8e9..HEAD`) cannot be reproduced from the commit that ships it (144 rows recorded vs 148 at `b71f23d20`), and it is the one SC-008 evidence file with no `evidence_sha256` row. |
| P2 | `.specify/specs/119-driver-gate-batch/contracts/verifier-dispatch-death.contract.md` | 18, 34–41 | none | C-313's body sits out of id order and has no row in the 可追溯性 table, so the table does not cover the file's own clause set. |
| P2 | `.specify/specs/119-driver-gate-batch/plan.md` | 90–101 | none | § Project Structure under-declares the spec directory: `notes/`, `baseline-failed.txt`, `coverage-baseline.txt` and `final-failed.txt` are produced by the tasks and used as evidence, but the declared tree omits them. |
| P2 | `.specify/specs/119-driver-gate-batch/tasks.md` | 11 | none | The interpreter/probe verdict (`SPECKIT_PYTHON=/usr/local/bin/python3`, probed 2026-11-30) is recorded in free prose at the header with no `## Environment Prerequisites` section and no `(see § Environment Prerequisites)` pointer, which the tasks template declares the single landing point for probe verdicts. |
| P2 | `.specify/specs/119-driver-gate-batch/notes/quickstart-run.md` | 11–20 | none | The ten quickstart rows carry typed counts and durations with no archived transcript and no evidence binding; rows 3 and 4 report the identical duration to the centisecond (`3 passed in 6.55s` / `1 passed in 6.55s`). |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` | the caller's explicit value, passed through to `git-delta-review.sh base` |
| Head commit | `a5a1a03eaf991497b385bb0e804814df5473ca64` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | `bash skills/internal/code-review/scripts/git-delta-review.sh base --spec <spec-dir> --since cc909e99c --head a5a1a03ea --json`; the script's default tier would have resolved `feature-first-commit` = `3ebc4701f`, i.e. the whole feature rather than the implement delta |
| Smoke command | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/contract/test_verifier_dispatch_death.py -q` | recorded verbatim in `verification.md:14`; re-run by this segment |
| Smoke exit code | `0` | re-run 2026-12-07; `26 passed in 6.61s`, identical to the recorded reading (`26 passed`) |
| Smoke evidence path | `.specify/specs/119-driver-gate-batch/test-evidence/review-smoke-rerun.log` (this run) and `.specify/specs/119-driver-gate-batch/test-evidence/smoke-119.txt` (the recorded one) | both exist and are non-empty |
| Scope and regression verdict | regression clean; scope not clean | zero NEW failed names over 258 selected files / 5016 collected items against the frozen 226-name baseline (`LC_ALL=C comm -13` empty); all 20 test files that reference the two edited engines are inside that selection; the feature's six new suites and the containment drift test are green at `a5a1a03ea`. Scope: the delta contains two mutations no requirement and no task row asks for. |
| Segment verdict | `blocked` | the segment cannot answer "yes" to its own question: the delta does what `requirements.md` and `tasks.md` say, and additionally contains out-of-scope record mutations (I1) and a closure-slot file written with a non-closure reading (I2) |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P1 | `.specify/session/20261126T125520Z-run-determination-skill-implement-feature-r20261126t071500z.md` | 24, 93–96 | none | The delta rewrites two already-committed per-entry records belonging to features 108 and 110 (the second is `.specify/session/20261127T085746Z-run-determination-skill-implement-feature-r20261127t070000z.md:24,89-92`); no requirement and no task row asks for it. The settlement mechanism is the engine's declared behaviour, so this is scope, not corruption. |
| P1 | `.specify/specs/119-driver-gate-batch/final-failed.txt` | 1 | none | The delta writes a 180-test targeted reading into the closure slot's canonical name file. `efficiency-model.md` §2.1 requires a round-less `final-failed.txt` not to serve as the default closure reading unless it is marked as an old reading, and no label and no round-suffixed sibling exists. |
| P2 | `.specify/exec-quant/records/20261207T100829365211Z-53f3f71a.json` | 1 | none | The record commits `cwd`/`argv` pointers into `.specify/.tmp/sdd-loop/worktrees/…`, a path the framework's own ignore set deletes; the measurement is legitimate but its pointer is ephemeral. |

**Uncommitted scope (disclosed, never concluded over).** `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` is modified in the working tree and lies outside `base..head`. This review issues no verdict over it. The same sentence appears in `.specify/specs/119-driver-gate-batch/code-review.md`.

**This review's own full captures are untracked, for the reason A7 names.** `.specify/specs/119-driver-gate-batch/test-evidence/review-targeted-run.log` (the 258-file run) and `test-evidence/review-smoke-rerun.log` (the smoke re-run) are both matched by `.gitignore:40` (`*.log`) and therefore do not enter the commit. The tracked `test-evidence/review-targeted-set-command.txt` carries the selection command, the output hash, the run command and the reading (`rc=1`, `passed=4911`, `failed=101`, `new_failures=0`), and `test-evidence/review.jsonl` carries the E3 row whose `evidence_ptr` names the untracked log. This run is therefore itself an instance of A7.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `.specify/features.md` row 119, copied |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/119-driver-gate-batch --json` |
| Comparison verdict | `agree` | the checker's verdict is `accept` and the `pass` bucket is 2, so neither refusal condition fires |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | `none` | — |

### 2.5 Status Transition Judgement (`Implemented → Ready for Review`) — recorded, not applied

The four conjunctive conditions are owned by `templates/feature-details-template.md` § Canonical Status State Machine; this run cites them and carries no second wording.

| # | Condition | Reading | Verdict |
|---|-----------|---------|---------|
| (a) | every deferred (`[~]`) task resolved or explicitly waived | `grep -cE '^- \[~\]' tasks.md` = 0; `deferred_tasks=` is empty | satisfied |
| (b) | review evidence produced | `review.md` and `code-review.md` are both on disk | satisfied |
| (c) | the current code-segment record contains no `blocking` entry | `report --summary --file code-review.md` → `blocking_entries=0`, `gate=allow` | satisfied |
| (d) | no `final`-path criterion sits in `blocked` / `deferred` / `fail` unless an explicit user waiver names it | the two `final`-path criteria are SC-001 and SC-003, both `pass`; the copied `final_path` record reads blocked 0 · deferred 0 · fail 0 | satisfied |

**Judgement: the transition is allowed by its owner criteria.** It is nevertheless **not applied** in this run, for one recorded reason: the artifact segment carries a confirmed P0 (A1) that the driver has announced it will route into a repair loop, and `Ready for Review → Implemented` is not a legal transition, so applying the flip before that repair would leave the line in a state the state machine cannot undo. This run's declared write surface covers `review.md`, this stage's evidence, the wrap-up accounting and the transition judgement — it does not cover `.specify/features.md` or the feature detail, so **neither the registry row nor the feature detail's `## Latest Review` entry was written**.

**The carrier edit the driver must land together with its status decision** — in `.specify/features/119-driver-gate-batch.md` § `## Latest Review`, replacing the current "None yet — not yet reviewed" line, and in `.specify/features.md` row 119 if and only if the flip is applied:

```
- 2026-12-07 — /speckit.review round 1 over `cc909e99c..a5a1a03ea`: process segment pass (0 P0 / 17 P1 / 7 P2);
  artifact segment blocked (1 P0 — the red-first record's timing and provenance claims are contradicted by the
  commit graph); implementation segment blocked (2 P1 scope/record findings, regression clean over 258 files /
  5016 items with zero new failed names); code segment pass (0 blocking, 3 important, 8 suggestion, 1 praise;
  receipt 67 changed / 10 judged / 57 skipped / 0 gap); Acceptance Reality Check agree (pass 2 · blocked 0 ·
  deferred 0 · partial 0 · fail 0 · unknown 0 · total 2). Transition conditions (a)–(d) all satisfied; flip
  withheld pending the A1 repair loop.
```

## 3. Findings (Problems & Improvement Targets)
### F1 — `targeted-set-v1` degenerates toward the full suite on spec-artifact deltas

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md:13` (TB-05, the algorithm owner)
- **Evidence** (verbatim quote):

  ```
  (a) 改动路径覆盖：候选文件 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串匹配，不做模糊匹配）。
  ```

- **Why it's a problem**: a review stage whose changed paths are mostly spec artifacts selects on generic stems. Measured on this run: **258 of 627** candidate files selected, with `tasks` matching 142 files, `features` 62, `verification` 59 and `red-first-evidence` 56. The budget exists to keep intermediate stages off the full suite; on a spec-heavy delta the fixed program reproduces 41 % of it.
- **Proposed fix**: in TB-05 (a), bound the stem rule — match a stem only when it is a module stem of a path under a source root (`skills/`, `shared/`, `scripts/`, `templates/`, `agents/`, `src/`), and treat a stem derived from a spec artifact (`requirements`, `plan`, `tasks`, `verification`, `features`, `notes/*`) as non-selecting; mirror the change in `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3, which is the implementation carrier.

### F2 — `missing-path` fires structurally at the tasks stage

- **Severity**: P1
- **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` § `check_paths()`
- **Evidence** (verbatim quote):

  ```
  pre-analyze-check: stage=tasks decision=pass errors=0 advisories=18 waived=0
  ```

- **Why it's a problem**: `tasks-pre-analyze.json` splits those 18 advisories into 2 `external-clause` + **16 `missing-path`**, and every one of the 16 is a path the tasks will legitimately create. A tasks artifact must name not-yet-created files, so the class fires structurally rather than exceptionally; `--strict` would turn all 16 into errors, which makes the escalation path unusable as shipped.
- **Proposed fix**: in `check_paths()`, partition by artifact intent before emitting — a backticked path that appears in a task row's creation clause is a *planned path* and MUST NOT be emitted at `plan`/`tasks`, or MUST be emitted under a distinct `planned-path` kind that `--strict` does not escalate; update the `missing-path` row of `efficiency-model.md` §6.2 in the same change.

### F3 — The checklist layer is write-only and its gate equation counts a subset

- **Severity**: P1
- **Category**: Workflow
- **Location**: `templates/commands/checklist.md:47` (Outputs); `skills/internal/analyze-artifacts/SKILL.md` § H
- **Evidence** (verbatim quote):

  ```
  `unchecked [Gap] = 5；unraised = 0；undispositioned = 0` → 合计 **0**。
  ```

- **Why it's a problem**: `checklists/driver-gates.md` carries **37 `- [ ]` and zero `- [x]`**, and its own line 75 instructs "Check items off as answered". No lifecycle step answers a checklist, and the analyze H-pass equation counts only `unchecked [Gap]` items — 5 of 37 — so a fully unanswered checklist reports a clean gate. The sibling `checklists/requirements.md` is 17/17 answered, so one feature shows two regimes with no rule saying which applies.
- **Proposed fix**: in `skills/internal/analyze-artifacts/SKILL.md` § H, either widen the equation to all `unchecked` items or state that non-`[Gap]` items are out of scope **and** add that a checklist file with zero answered items is a finding in its own right; in `templates/commands/checklist.md` § Outputs, name the step that answers items.

### F4 — Analyze repairs have no fan-out obligation

- **Severity**: P1
- **Category**: Workflow
- **Location**: `templates/commands/analyze.md` (repair/round protocol); the one-hop rule exists only on the re-check side at `skills/internal/analyze-artifacts/SKILL.md:42`
- **Evidence** (verbatim quote, `.specify/specs/119-driver-gate-batch/test-evidence/analyze2-report.md:32`):

  ```
  修复轮只改了 FR-009/C-301（C-11 的 requirements 层），任务/测试扇出未同步
  ```

- **Why it's a problem**: a repair fixes the artifact the finding named and stops; the sibling artifacts carrying the same fact are re-found next round. This line paid two extra rounds for that shape — E-34/E-35 in round 2, E-36 in round 3 — and the framework has a detection rule for fan-out but no obligation rule at the moment of repair.
- **Proposed fix**: add to `templates/commands/analyze.md` § repair protocol (and mirror next to `skills/internal/analyze-artifacts/SKILL.md:42`) that a repair changing a clause-bearing fact MUST enumerate every artifact carrying it — requirements FR, contract C-, tasks row, data-model E-/I-, evidence expectation — and either update each or record the untouched siblings with a reason.

### F5 — Sub-threshold analyze deferrals have no carrier

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/119-driver-gate-batch/test-evidence/analyze-repair-round1.md:42`
- **Evidence** (verbatim quote):

  ```
  - W2b 低于阈值项（C-405 `derived_from_seq` 指代规则、C-313 追溯表行、implement-U4 `host-no-subagent` 行内容）→ 留 implement。
  ```

- **Why it's a problem**: three concrete items were routed to implement and nothing received them — `tasks.md` carries no row for any of the three, and they survived to closure as prose. `verification.md:111-122` confirms the outcome: "F-36 / C-27 / C-28 — recorded readings, not edits". A disposition vocabulary (`fixed` / `deferred` / `rejected`) whose `deferred` branch produces no artifact is decoration.
- **Proposed fix**: in `skills/internal/analyze-artifacts/SKILL.md` § disposition, require every `deferred` item to be written as a row into the owning `tasks.md` in the same round (task id + clause id + acceptance condition), and add a `pre-analyze-check.py` check that a `deferred` disposition has a matching task row.

### F6 — The clause-coverage lane is dead for the stage it exists for

- **Severity**: P1
- **Category**: Automation
- **Location**: `templates/commands/analyze.md:54`
- **Evidence** (verbatim quote):

  ```
  The fixed coverage step runs `scripts/python/account-clause-coverage.py --spec <spec-dir>` read-only (never `--freeze`) and its verdict feeds the report.
  ```

- **Why it's a problem**: the only consumer of the clause lane is analyze, and analyze may never create the baseline the lane needs — the freeze is deferred to implement Setup (T003), i.e. after the gate that would use it. All four rounds therefore reported `status **baseline-missing**` while printing a figure that reads as measured ("clause lane 785 beyond 空基线、111 unparsable").
- **Proposed fix**: resolve the ordering in one place — either allow `--freeze` at the first analyze round in `templates/commands/analyze.md:54` (later rounds stay read-only), or mark the lane `not-applicable` for the spec stage in `efficiency-model.md` §6.2 and stop printing a status that reads as measured; give the `111 unparsable` count a disposition path in the same change.

### F7 — Settlement drains one record per call while the owner text promises no second call site

- **Severity**: P1
- **Category**: Automation
- **Location**: `shared/workflow/feedback-step.md:176-179`; `scripts/python/run-determination.py:1484-1495`
- **Evidence** (verbatim quote):

  ```
  Supplying the current turn's class on that same call is what settles the *previous* run's satisfaction axis: settlement rides the next wrap-up, so there is no second call site and no hook to install.
  ```

- **Why it's a problem**: the engine selects `sorted(unsettled, …)[-1]` — exactly one record, always the newest unsettled — while the owner text describes settling *the previous run*. Measured now: `target: skill:implement-feature   total=10 unsettled=7`, including records created 2026-10-15, 2026-10-18 and 2026-11-12. This run needed at least two engine invocations to settle two records (their `settled_at` values are 9 seconds apart).
- **Proposed fix**: give the engine a bounded drain — `--prev-user-turn-class` settles all unsettled records of the unit within a declared window, or add `--action settle --unsettled --older-than <days>` — and replace the "no second call site" sentence in `shared/workflow/feedback-step.md` § Run Determination with the backlog rule; surface `--action history --unsettled` in the driver's U6 wrap-up reading so a backlog is visible rather than silent.

### F8 — A declared green check is matched as a raw literal, so the artifact axis flips on wording

- **Severity**: P1
- **Category**: Automation
- **Location**: `scripts/python/run-determination.py:581-599` (`green_evidence`)
- **Evidence** (verbatim quote):

  ```
  uncovered = [name for name in green_checks if name not in refs_text]
  ```

- **Why it's a problem**: this run's record reports `"green_evidence": {"status": "absent", "uncovered": ["zero NEW failed names versus baseline-failed.txt"]}` and therefore `artifact_correctness: not_evaluated (green_unproven)`, while three prose carriers of the same run state the fact as established — `.specify/features.md:124` ("zero NEW failed names vs the frozen baseline"), the feature detail, and the feedback entry. The literal differs from the carriers by `versus` vs `vs`; nothing tells the caller that the declared check must be byte-compatible with its evidence.
- **Proposed fix**: pair each green check with an evidence pointer (`--green-check "claim=<text>::evidence=<path:line>"`) and verify by locating the pointer and requiring the claim's normalized form (case-folded, whitespace-collapsed, `vs`↔`versus`); on a miss, return the searched literals and the searched files in `uncovered`. State the caller obligation in `shared/workflow/feedback-step.md` § Run Determination.

### F9 — The tasks template emits a whole-tree gate whose check the implement stage may not run

- **Severity**: P1
- **Category**: Template
- **Location**: `templates/tasks-template.md:80`
- **Evidence** (verbatim quote):

  ```
  - GATE-1: Full test suite has zero NEW failures vs recorded baseline — check: `<this project's test runner>` + `comm -13 baseline current`
  ```

- **Why it's a problem**: the two-slot budget forbids a second full run inside implement (`efficiency-model.md` §2.1) and assigns the post-change full suite to the driver's `closure` slot after review, while `skills/internal/implement-feature/SKILL.md` Step 8 orders every gate's stated check to be run at implement. The template hands every spec writer a gate that cannot be satisfied where it is stated. This run's GATE-1 text also omits `--full`, so even executed literally it would produce a `tier=fast` reading.
- **Proposed fix**: in `templates/tasks-template.md` § Completion Gate, split the row — a `closure`-owned whole-tree gate that names the closure slot as its owner and carries `--full`, and an implement-stage gate scoped to the feature's selected set — and add the note that each gate's check MUST be runnable in the stage that owns it.

### F10 — The tasks template seeds the exit-code trap the implement skill documents

- **Severity**: P1
- **Category**: Template
- **Location**: `templates/tasks-template.md:82`
- **Evidence** (verbatim quote):

  ```
  - GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' tasks.md` returns 0
  ```

- **Why it's a problem**: `skills/internal/implement-feature/SKILL.md:174-179` names exactly this shape as a trap — "`grep -c` exits 1 on zero matches, so the chain aborts silently and everything after it (including a `git commit`) never happens while the check itself reports success". GATE-3's success condition *is* zero matches, so the template is the upstream of the antipattern the skill documents downstream; this feature's `tasks.md:29` inherits the row verbatim.
- **Proposed fix**: change the check to `test "$(grep -cE '^- \[[ >]\]' tasks.md)" -eq 0` in `templates/tasks-template.md:82`, and add one line under `## Completion Gate` that every gate's check MUST be written so that success is exit 0.

### F11 — The `smoke_command` ban's rationale is contradicted by its own parser

- **Severity**: P1
- **Category**: Template
- **Location**: `templates/verification-log-template.md:30-32`
- **Evidence** (verbatim quote):

  ```
  - `smoke_command` carries ONE simple command and no leading environment assignment: the parser reads
    `key=value`, so `VAR=x pytest …` would be parsed as the key `VAR`. Put the interpreter/probe switch in
    the recorded command's argument position, or record the wrapper's own script path instead.
  ```

- **Why it's a problem**: `scripts/python/closure-acceptance-check.py:302` is `FIELD_RE = re.compile(r"^([A-Za-z][A-Za-z0-9_-]*)=(.*)$")`, so `smoke_command=SPECKIT_PYTHON=… bash …` parses as the key `smoke_command` with everything after the first `=` as the value — the stated rationale does not hold, and the checker accepted this feature's record (`"records": 1`, `"exit_code": "0"`). Meanwhile `tasks.md:11` records that this worktree needs `SPECKIT_PYTHON=/usr/local/bin/python3`, so both alternatives the rule offers produce a command that does not reproduce the reading.
- **Proposed fix**: replace the bullet with the form the parser actually accepts (a leading `VAR=value` probe switch is permitted because the value is everything after the first `=`), or, if the ban is meant to hold, add the check to `closure-acceptance-check.py::evaluate_smoke` and ship a wrapper script for this runner.

### F12 — `post_change_commit` cannot hold its declared value

- **Severity**: P1
- **Category**: Template
- **Location**: `templates/verification-log-template.md:110-111`
- **Evidence** (verbatim quote):

  ```
  implementation_date=[YYYY-MM-DD]
  post_change_commit=[GIT_SHA_AT_RUN_END]
  ```

- **Why it's a problem**: the placeholder sits inside the very file the run is writing, so the run's last commit can never be the file's own value; the writer fills a plausible neighbouring SHA instead and no reader can tell which commit the SC statuses describe. This run recorded `b71f23d20` while the interval under review ends at `a5a1a03ea`.
- **Proposed fix**: split the field in `templates/verification-log-template.md:111` into `post_change_commit=<last commit that changed the feature's edit surface>` and `record_commit=<stamped by the wrap-up commit step>`, and have `shared/workflow/artifact-commit-step.md` § The `## Close-out` step stamp `record_commit=` after the commit lands.

### F13 — The gate's own check table names five of seven roster checks

- **Severity**: P1
- **Category**: Documentation
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:338-350`
- **Evidence** (verbatim quote):

  ```
  > **检查名封闭集、每阶段必需文件集、以及检查严重度与 strict 豁免策略的 owner 是 `shared/declarations/facts/driver-gate-roster.yaml#/statement`**（`checks` / `stages` / `severities` / `strict_exempt`），引擎经共享读取入口取用；下表只描述各判据的内容与严重度，不复述该集合的所有权，新增/改名以声明为准。
  ```

- **Why it's a problem**: the table declares it describes each criterion and lists `duplicate-id`, `dangling-id`, `blocked-by`, `count-claim`, `missing-path` — five rows — while the roster declares seven (`… external-clause … clause-form`). A driver reading §6.2 to learn what the gate judges finds no `clause-form` row, so the check this feature added is documented only by its escalation conditions in §6.6.
- **Proposed fix**: add the missing `clause-form` and `external-clause` rows to §6.2 in one edit, and pin the table with a guard in `tests/contract/test_sdd_loop_driver_gates.py` asserting the row names equal the roster's closed check set.

### F14 — Gate ⑤'s recurrence report is assigned to a step the protocol does not contain

- **Severity**: P1
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md:182` (report step), `:208-253` (`## Minimal shape`)
- **Evidence** (verbatim quote):

  ```
  **Report rows (advisory).** The next U4 checkpoint step reads the sequence and reports one
  line per problem, in one shape: `<statement> — <problem>`.
  ```

- **Why it's a problem**: the agenda is parts 1–5 plus 5b, `## Rules` says "All five parts are present", and `## Minimal shape` — the template a driver copies — contains no `## Observations` block. Nothing in the enforced shape ever starts a recurrence count, so `recurrence:` stays 1 by construction and the promote/park obligation at ≥2 can never fire. The feature's own detail defers a checker to "if evidence shows the protocol-only rule gets skipped".
- **Proposed fix**: add an optional `## Observations` block to `## Minimal shape` (omit when there is nothing to report), name the step (`### 6. Observation recurrence (only when ## Observations is present)`) and amend the `## Rules` first bullet to "five parts plus part 6 when present"; land `.specify/scripts/python/checkpoint-recurrence-check.py` reading the line's checkpoint files and exiting 1 on an undisposed recurrence ≥2.

### F15 — The TDD segment rule sizes a budget by a quantity nobody records

- **Severity**: P1
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/dispatch-recipes.md:47`
- **Evidence** (verbatim quote):

  ```
  每段的 `run-turn-budget` MUST 按该段任务行 × 实测回合数定尺，替代再次上调阶段级常数。
  ```

- **Why it's a problem**: `实测回合数` names no meter, no store and no owner, while the neighbouring bullet keeps a stage-level constant of **500** with a different owner ("owner：阶段执行角色族 `agents/sdd-<stage>-<role>.agent.md`") and no precedence. The only guard is a token-presence assertion (`tests/contract/test_dispatch_recipes_tdd_segment.py:75` asserts `"任务行" in line and "实测回合数" in line`), which proves the sentence exists, not that the rule is computable.
- **Proposed fix**: in `dispatch-recipes.md:47` replace `实测回合数` with a named reading and its carrier (e.g. the previous package's consumed turns as recorded in the spine `part_scope` row, read via `references/state-awareness.md`), state the precedence against the stage constant, and strengthen the guard to assert the carrier token and a per-dispatch assignment rather than a mention.

### F16 — The evidence directory's record form is unspecified

- **Severity**: P1
- **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md:20`
- **Evidence** (verbatim quote):

  ```
  `EVIDENCE_DIR=<spec-dir>/test-evidence`
  ```

- **Why it's a problem**: the reference says where to write and nothing about the shape, and ships no capture helper, so the same feature's evidence set carries three incompatible forms: `plan-pre-analyze.txt` opens with `# run: … / # at: … / # exit: 0`, `tasks-pre-analyze.txt` is one bare line, and `tasks-decomposition.txt` is **0 bytes** while its content lives in `tasks-decomposition.json`.
- **Proposed fix**: in `stage-prompts.md` § evidence block, specify the record shape once (mandatory `# cmd:`, `# exit:`, `# at:`, `# duration:`, then the full output), provide one capture helper every stage calls, and reference `shared/guidelines/single-run-evidence.md` rather than restating it.

### F17 — The feedback summary is hard-truncated with no marker

- **Severity**: P2
- **Category**: Automation
- **Location**: `scripts/python/feedback-utils.py:176-182`
- **Evidence** (verbatim quote):

  ```
  def make_summary(review: str) -> str:
      for line in (review or "").splitlines():
          stripped = line.strip()
          if stripped:
              return stripped[:200]
  ```

- **Why it's a problem**: **496 of 685** entries under `.specify/feedback/` carry a `summary:` at exactly the 200-character cap with no ellipsis and no truncation flag. This run's entry ends mid-phrase on "…zero NEW failed names vs the frozen " with the next word in `## Review` being "baseline", so a reader of the store cannot distinguish truncation from a malformed author.
- **Proposed fix**: cut on the last sentence or word boundary within the cap and terminate with `…`, record `summary_truncated: true` in the frontmatter, and pin both in `tests/unit/test_feedback_utils*.py`.

### F18 — Contract files have a syntax owner but no file-shape owner

- **Severity**: P2
- **Category**: Template
- **Location**: `skills/internal/create-plan/SKILL.md:238-241`; `shared/definitions/contract-clause-definitions.md:4`
- **Evidence** (verbatim quote):

  ```
  2. **Generate API contracts** from functional requirements:
     - For each user action → endpoint
     - Use standard REST/GraphQL patterns
     - Output OpenAPI/GraphQL schema to `/contracts/`
  ```

- **Why it's a problem**: the clause *syntax* has a declared owner; the contract *file* has none, and the plan command's only contract instruction is an OpenAPI recipe — cargo-cult guidance for this feature's judgement contracts (C-301…C-313, C-601…C-608). The drift is visible: `contracts/verifier-dispatch-death.contract.md` omits C-313 from its 可追溯性 table and places its body out of id order, and no template field required the row.
- **Proposed fix**: add `templates/contract-template.md` (clause body form + a 可追溯性 table listing every clause id), extend `shared/definitions/contract-clause-definitions.md` § own-scope to own that file's section skeleton, and replace the OpenAPI recipe in `create-plan/SKILL.md:238-241` with a pointer that selects the contract kind.

### F19 — The tasks artifact carries a hand-run partition the skill forbids

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `skills/internal/create-tasks/SKILL.md:339-343`; `.specify/specs/119-driver-gate-batch/tasks.md:39,74-81`
- **Evidence** (verbatim quote):

  ```
  the validator judge it: its `green-path-divergence` check flags any test path
  appearing in two verification rows with different green points, so this is one
  machine criterion and MUST NOT also be carried as a second, hand-run one.
  ```

- **Why it's a problem**: `tasks.md:39` claims "条款分区 (Clause Partition) is complete for this feature: every clause below is claimed exactly once" and then carries a hand-written table at `:74-81` beside the machine-checked `[green:]` tags. Nothing compares the two partitions; `validate-tasks.py` reported PASS 0/0 without touching the table, and the claim's set is not machine-derived.
- **Proposed fix**: pick one owner — either delete `## Clause Coverage & Green Partition` from the tasks guidance and let `account-clause-coverage.py` derive the partition, or make the table a generated block and say so in `create-tasks/SKILL.md`; add the missing comparison to `scripts/python/validate-tasks.py`.

### F20 — The audit's declared summary shape was not updated with its new line

- **Severity**: P2
- **Category**: Documentation
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:134`
- **Evidence** (verbatim quote):

  ```
  - 摘要 MUST 输出 `slots=baseline:N closure:N reruns=N exceptions=N unknown:N environment_failures=N` 与 `stages=N complete=N`。
  ```

- **Why it's a problem**: the engine now prints a third additive line — `0 latest=none` in this run's reading — and the prose owner still declares two. A consumer parsing the declared shape misses the authorization line the feature added.
- **Proposed fix**: extend the §2.5 bullet to name the third line (`<count> latest=<seq|implicit|none>`) and state that an audit with no authorization rows prints `0 latest=none`; add a guard in `tests/contract/test_sdd_loop_driver_efficiency.py` asserting the declared shape equals the engine's printed line set.

### F21 — The feature index carries an unowned, already-stale header field

- **Severity**: P2
- **Category**: Template
- **Location**: `.specify/features.md:3` and `:143`
- **Evidence** (verbatim quote):

  ```
  **Last Updated**: 2026-11-30
  **Total Features**: 111
  ```

- **Why it's a problem**: row 119 was rewritten on 2026-12-07 while the file-level header still reads 2026-11-30, and the column definition at `:143` says `Last Updated | When the feature entry was last modified (YYYY-MM-DD format)` while all 111 rows carry a `; `-separated dated log. The template's ACTION REQUIRED block makes `Total Features` auto-derived and says nothing about the header date, so the field has no owner and no validation.
- **Proposed fix**: in `templates/feature-index-template.md`, either delete the file-level `**Last Updated**` line or make it derived (the maximum `YYYY-MM-DD` prefix in the data rows) with the reference expression beside the existing count rule; rewrite the column definition in `.specify/features.md` § Column Definitions to the form the table actually uses.

### F22 — The baseline pre-flight derives its set by filename prefix

- **Severity**: P2
- **Category**: Automation
- **Location**: `templates/commands/implement.md:48`
- **Evidence** (verbatim quote):

  ```
  re-capture every frozen baseline of the feature — the set is derived from the spec directory by glob (`<spec-dir>/baseline-*`, `<spec-dir>/notes/baseline-*`) plus the coverage baseline file ([[STR-002]])
  ```

- **Why it's a problem**: this feature's coverage baseline is named `coverage-baseline.txt`, which matches neither glob — the exception clause is proof the derivation is insufficient. A third baseline named, say, `notes/coverage-baseline-2.txt` would match neither glob nor the exception and would be silently not re-captured, after which the drift verdict is computed against a stale value with no signal.
- **Proposed fix**: replace the globs and the exception with a manifest written by the feature's baseline-freezing row (`<spec-dir>/baseline-manifest.txt`, one `path=` per frozen baseline) and have the pre-flight read it; a baseline present on disk but absent from the manifest becomes a pre-flight finding.

### F23 — `plan.md` restates an enumeration its contract owns

- **Severity**: P2
- **Category**: Template
- **Location**: `.specify/specs/119-driver-gate-batch/plan.md:167`; owner `contracts/stability-containment.contract.md:10` (C-603)
- **Evidence** (verbatim quote):

  ```
  the named guard suites are `test_sdd_loop_driver_skill.py` + `test_harness_triple_structure.py` (stage chain/sentinels), `test_sdd_loop_driver_watch_iteration.py` + `test_loop_state_engine.py` (watcher), `test_loop_state_contract.py` (loop-state read-only), …
  ```

- **Why it's a problem**: `requirements.md` FR-021 reaches the seven guard paths through C-603 as their single owner, while `plan.md:167` restates them inline and lossily (no directory prefixes). The same feature demonstrates both regimes, and a future edit to the owner leaves the plan copy stale.
- **Proposed fix**: replace the inline list at `plan.md:167` with a pointer to C-603, and add to `templates/plan-template.md` § Phase 0 research guidance that any enumeration already owned by a contract clause MUST be referenced, not reproduced.

### F24 — Five completed stages left no E3 stage-status row

- **Severity**: P1
- **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:121` (TB-06 carrier); evidence `.specify/specs/119-driver-gate-batch/test-evidence/`
- **Evidence** (verbatim quote):

  ```
  slots=baseline:1 closure:0 reruns=0 exceptions=0 unknown=5 environment_failures=0
  stages=6 complete=1
  0 latest=none
  status=fail
  ```

- **Why it's a problem**: `clarify`, `plan`, `tasks`, `checklist` and `analyze` each owe exactly one `row_type=stage-status` row in `<spec-dir>/test-evidence/<stage>.jsonl`; none exists, so the audit counts all five in the completeness denominator as `unknown` and exits 1. The only complete stage is `review`, whose row this run wrote. The driver's post-review `closure` audit inherits that failing denominator.
- **Proposed fix**: in `stage-prompts.md` § Test Budget Blocks, make the E3 row a dispatch-time precondition for every applicable stage (the stage prompt names the exact output path and the audit command that must return `complete=N` for that stage), so a missing row fails at the stage that owes it rather than at closure.

## 4. What Worked — Preserve (Brief)

- The clause-coverage accountant is name-level and comparable: 58 claimed clauses, 0 uncovered beyond the frozen baseline, FR 22/22 — re-derivable by anyone with `account-clause-coverage.py`.
- `verification.md`'s eight `evidence_sha256` rows all re-verified byte-identical in this review.
- The containment drift test survives a fresh run at the range head and reproduces the declared set.
- The spine records the review interval verbatim ("REVIEW dispatch: base=cc909e99c head=a5a1a03ea"), so the interval under review is reproducible from the implementation record.
- The stall at analyze was reported rather than silently waited out, and the analyze4 incident was disclosed in the spine instead of being smoothed over.

## 5. spec-kit / SDD Improvement Recommendations

> No `REC-…` identifier is coined in this report, so the `## Handoffs` registration obligation in `templates/commands/review.md` is not triggered; the recommendations are titled `R1…R12` and cite their source findings.

### 5.1 Template Improvements

- **R1 — Split the whole-tree gate from the implement-stage gate** — Target: `templates/tasks-template.md` § Completion Gate (line 80). Change: a closure-owned whole-tree row carrying `--full` plus an implement-stage row scoped to the feature's selected set. Source: F9, F10. Expected impact: no spec writer is handed a gate that cannot be run where it is stated.
- **R2 — Make every gate check exit 0 on success** — Target: `templates/tasks-template.md:82`. Change: `test "$(grep -cE …)" -eq 0`, plus the one-line rule under `## Completion Gate`. Source: F10. Expected impact: removes the silent chain-abort the implement skill documents.
- **R3 — Correct the `smoke_command` rule to the parser's real behaviour** — Target: `templates/verification-log-template.md:30-32`. Change: permit a leading `VAR=value` probe switch and state that the value is everything after the first `=`. Source: F11. Expected impact: a worktree that needs an interpreter switch has a compliant option.
- **R4 — Split `post_change_commit` from the record's own commit** — Target: `templates/verification-log-template.md:110-111` and `shared/workflow/artifact-commit-step.md` § The `## Close-out` step. Source: F12. Expected impact: a reader can tell which tree the SC statuses describe.
- **R5 — Own the contract file shape** — Target: new `templates/contract-template.md` plus `shared/definitions/contract-clause-definitions.md` § own-scope. Source: F18. Expected impact: a traceability table cannot silently omit a clause.
- **R6 — Own the feature-index header date** — Target: `templates/feature-index-template.md` ACTION REQUIRED block and `.specify/features.md` § Column Definitions. Source: F21. Expected impact: the header stops being stale after every registry write.

### 5.2 Command Prompt Improvements

- **R7 — Bind the repair step to a fan-out obligation** — Target: `templates/commands/analyze.md` § repair/round protocol, mirrored next to `skills/internal/analyze-artifacts/SKILL.md:42`. Source: F4, F5. Expected impact: one repair round instead of three for the same shape.
- **R8 — Give the checklist an answering step** — Target: `templates/commands/checklist.md` § Outputs and `skills/internal/analyze-artifacts/SKILL.md` § H. Source: F3. Expected impact: a 37-item checklist can no longer report a clean gate while unanswered.

### 5.3 Automation / Script Improvements

- **R9 — Bound the targeted-set stem rule** — Target: `.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md` TB-05 (a) and `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3. Source: F1. Expected impact: a spec-heavy review stage stops selecting 41 % of the suite.
- **R10 — Partition `missing-path` by artifact intent** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` § `check_paths()` plus the `missing-path` row of `efficiency-model.md` §6.2. Source: F2. Expected impact: 16 structural advisories per tasks stage stop training readers to ignore the channel.
- **R11 — Fix the coverage-lane ordering and the E3 precondition** — Target: `templates/commands/analyze.md:54` and `skills/external/sdd-loop-driver/references/stage-prompts.md` § Test Budget Blocks. Source: F6, F24. Expected impact: the clause lane becomes decidable at the stage that consumes it, and a missing E3 row fails at the stage that owes it.
- **R12 — Make the settlement drain and the green check evidence-bearing** — Target: `scripts/python/run-determination.py` (`amend_record`'s caller at :1484-1495 and `green_evidence` at :581-599) and `shared/workflow/feedback-step.md` § Run Determination. Source: F7, F8. Expected impact: a 7-record backlog drains, and the artifact axis stops flipping on `versus` vs `vs`.

### 5.4 Workflow Improvements

- **R13 — Name the checkpoint observation step and shape** — Target: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md` § Minimal shape and § Rules, plus a new `.specify/scripts/python/checkpoint-recurrence-check.py`. Source: F14, F15. Expected impact: gate ⑤ stops being inert and the TDD segment rule becomes computable.

### 5.5 Documentation Improvements

- **R14 — Close the roster/table and summary-shape gaps** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md` §6.2 and §2.5. Source: F13, F20. Expected impact: the gate's own documentation covers its closed check set and its real output shape.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | R9 | `contracts/test-budget.md` TB-05 / `efficiency-model.md` §2.3 | F1 |
| P1 | R11 | `templates/commands/analyze.md` / `stage-prompts.md` | F6, F24 |
| P1 | R12 | `scripts/python/run-determination.py` / `feedback-step.md` | F7, F8 |
| P1 | R1 | `templates/tasks-template.md` | F9 |
| P1 | R3 | `templates/verification-log-template.md` | F11 |
| P1 | R13 | `checkpoint-protocol.md` / `dispatch-recipes.md` | F14, F15 |
| P1 | R10 | `pre-analyze-check.py` | F2 |
| P1 | R7 | `templates/commands/analyze.md` | F4, F5 |
| P1 | R8 | `templates/commands/checklist.md` | F3 |
| P1 | R14 | `efficiency-model.md` §6.2 / §2.5 | F13, F20 |
| P1 | R2 | `templates/tasks-template.md` | F10 |
| P1 | R4 | `templates/verification-log-template.md` | F12 |
| P2 | R5 | `templates/contract-template.md` | F18 |
| P2 | R6 | `templates/feature-index-template.md` | F21 |

## 7. Self-Containment Check

- [x] Every recommendation target is repo-relative (primary); no target lacks a repo-relative form.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file and at least one source finding ID.
- [x] P0 validation status is stated explicitly: the process segment raised **no** P0 finding, so its own P0 validation path is vacuous; the review as a whole raised **one** P0 (artifact segment, A1), and five P0 candidates entered an independent validation wave with **1 confirmed, 2 downgraded to P1, 2 rejected** — the two rejected candidates are recorded in the Unvalidated Findings appendix below rather than dropped.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## Unvalidated Findings (rejected by the independent validation wave)

> Recorded, never silently dropped. Both entries were dispatched as P0 candidates and rejected by a fresh-context read-only validator that received only the finding.

### U1 — "The analyze gate closed on prose because the findings JSONL was never produced"

- **Proposed**: P0 · **Validator verdict**: `reject`
- **Why rejected**: the MUST at `skills/internal/analyze-artifacts/SKILL.md:31-36` is conditional — "A **C/H-only** round 2 MUST enumerate … as a residue row in the findings JSONL" — and this feature's rounds 2–4 each declared a **full** re-check (`analyze2-report.md:5` "Round 2 全量复检", `analyze3-report.md:5`, `analyze4-report.md:1`) and re-adjudicated the whole severity set. `SKILL.md:54` is a bounded-worker-output rule for the dispatch layer, not a persisted feature-level gate artifact, and `templates/commands/analyze.md:55` declares the outputs as "one compact findings report, no artifact writes". No script in the repository parses `*findings*.jsonl`.

### U2 — "The wrap-up commit corrupted two other features' committed run-determination records"

- **Proposed**: P0 · **Validator verdict**: `reject`
- **Why rejected**: in-place amendment is the engine's declared design (`run-determination.py:59` "settle — amend the satisfaction axis of one already-persisted record"; `amend_record`'s own docstring; contract tests `test_settle_action_amends_one_record`, latest-unsettled selection, idempotence). The removed observation rows are produced by `rebuild_change_point` because `accepted` is in `GOOD_VERDICTS`, so a good verdict emits no finding. The alleged turn-class contradiction is a misreading: a freshly determined record carries `"user_turn_class": "no_user_input"` as a hardcoded placeholder and `action_determine` rejects `--user-turn-class` because this run's satisfaction is settled by a later turn. Git preserves the pre-amendment bytes (`git cat-file blob bf4129861`). The residual observation — that older records can remain unsettled for months — is carried as F7 rather than as corruption.
