# Specification-Driven Development (SDD) Process Review Report: Red-Run Evidence（红跑证据一等公民）

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 116 |
| Requirement Key | 116-red-run-evidence |
| Requirement Name | Red-Run Evidence（红跑证据一等公民） |
| Related Feature | 116 Red-Run Evidence（红跑证据一等公民） |
| Repository | spec-kit (self-hosted framework; worktree `116-red-run-evidence`) |
| Repository URL | remotes present: `github` git@github.com:cloud-native-ai/spec-kit.git, `gitee` git@gitee.com:cloud-native-ai/spec-kit.git, `gitlab` git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git; `origin` is upstream github/spec-kit |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty — cite absolute paths plus `git show <sha>:<path>` recovery instead of URLs |
| Branch | 116-red-run-evidence |
| Commit SHA | 0b6c0c20ea0f9117ac0bb261164e8d36b290919d (short: 0b6c0c20e; run-start HEAD, fixed for the whole run — stage record commits landing after it do not change the reviewed range) |
| Repo Root (absolute) | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence |
| Review Date | 2026-12-02 |
| Reviewer (Agent) | Qoder — review stage executor, SDD line 116-red-run-evidence |
| Environment | Linux x86_64; bash 4.4.20; git 2.43.5; CPython 3.11.11; pytest 8.4.2; test entry `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/local/bin/python3` |
| spec-kit Source Snapshot | this repository @ 0b6c0c20e (templates/commands/review.md from `templates/`, runtime mirror in `.specify/`) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 186 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/requirements.md | 11 FR / 6 SC / 5 shared strings / 7 assumptions; red-run triple scope |
| plan.md | 203 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/plan.md | Owner/carrier/gate/skill design, Constitution Check, premises, mirror obligations |
| data-model.md | 116 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/data-model.md | 6 entities / 13 invariants (E-1…E-6) |
| contracts/ (3 files) | 117 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/contracts/ | 26 clauses: RR-01…RR-10, CS-01…CS-08, AD-01…AD-08 |
| quickstart.md | 162 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/quickstart.md | 6 verification scenarios |
| feature-ref.md | 73 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/feature-ref.md | Feature binding, FR→clause map, SC maps |
| tasks.md | 319 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/tasks.md | 26 tasks / 6 phases / GATE-1…GATE-7; all rows closed |
| verification.md | 71 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/verification.md | SC-001…SC-006 status rows; red-run labeled block; smoke record |
| notes/red-first-evidence.md | 54 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/notes/red-first-evidence.md | Same-moment T006 entry, slot readings, GATE-5 quote |
| notes/pre-change-measurements.md | 27 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/notes/pre-change-measurements.md | 14 implement-start baseline readings |
| notes/quickstart-run.md | 148 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/notes/quickstart-run.md | S-1…S-6 execution log with re-run disclosures |
| test-evidence/ (70 files) | 8,343 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/test-evidence/ | Gate captures, red-run raw capture + attempt1, scans, mutation drill, additivity captures |
| coverage-baseline.txt | 787 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/coverage-baseline.txt | Clause-coverage baseline frozen at tasks generation |
| baseline-failed.txt | 15 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/.specify/specs/116-red-run-evidence/baseline-failed.txt | Failure-name baseline at implement start (six named guards) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Requirements stage: scaffold + flow-class declaration + requirements + wrappers | `6e9c56c40`, `9e7ac0296`, `ecfa9135f`; wrap-up `80785fa56` | None (wrap-up driver-supplemented, disclosed) |
| 2 | Clarify (Mode A, self-adjudicated): Feature 116 bound | `bed9432d1`; validator/pre-analyze/gates captured in `test-evidence/clarify-*.txt` | None |
| 3 | Plan stage: plan + data-model + contracts + quickstart + feature-ref | `6417feac6`; `test-evidence/plan-*.txt`; status Draft → Planned | None |
| 4 | Plan repair: contract clause ids normalized to `C-<n>` | `150a557cf` | Disclosed repair within the stage |
| 5 | Tasks stage: 26 tasks, GATE-1…GATE-7, coverage baseline frozen | `275ad1f84`; `test-evidence/tasks-validator.txt` (0 error / 4 adjudicated WARN) | None |
| 6 | Checklist stage: 35 requirements-quality items, three-scope delegated detection | `9f59610ec`; `test-evidence/checklist-stage-2026-11-30.md` | None |
| 7 | Analyze round 1: 25 findings (0 CRITICAL / 3 HIGH / 18 MEDIUM / 4 LOW) | commit `4172d867c`/`fe00ea113`; `test-evidence/analyze-report.md` | Gate reopened by analyze findings |
| 8 | Analyze repairs 1–2: HIGH closures; **CRITICAL C-01 found in round 2** | `500502a6a`; `1b7420870`; detail line 23 | Rework loop; see F1 |
| 9 | Analyze rounds 3–4: 3 HIGH closed; new HIGH R4-A-01 (counting unit) | `6496b3467`; `79073ada0`; `041e2f789`; `test-evidence/analyze-report-r4.md` | Rework loop; see F2 |
| 10 | Analyze repair 4 + analyze round 5: 0 CRITICAL / 0 HIGH — gate cleared | `51941e78a`; `a122a903d`; `test-evidence/analyze-report-r5.md` | None |
| 11 | Implement: 26/26 tasks closed; red-run captured at T006 (8 failed / 2 passed / exit 1) | `420ab0004`, `b2db92df0`, `2c55a1784`, `83748a54f`, `72c021d6a`; `test-evidence/red-first-guard-run.txt` | First red-run attempt invalidated by a test-side defect (kept as `red-first-guard-run-attempt1.txt`); disclosed |
| 12 | Implement metadata + records | `425f488d4` (post_change_commit stamp), `85e88955c` (wrap-up records + close-out receipt) | None |
| 13 | Lifecycle: Planned → Implemented applied as a driver record correction | `0b6c0c20e`; `checkpoints/07-implement.md` § 1 | The implement stage left the flip to the driver by declared role split; driver applied it with four-condition evidence |
| 14 | Review stage (this run): four segments + ARC | this report + `code-review.md` | None |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 2 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 2 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 2 |
| Workflow | 1 |
| Documentation | 1 |

Process-segment note: the same-author detection condition did **not** hold — the artifacts under review were produced by earlier sessions/stage executors (implement finished 2026-12-02T00:45Z local) and predate this review session, so independent authorship supplied the fresh context the objective-analysis gate exists to obtain; detection was a direct bounded read of the artifact set, not a delegated wave. No P0 findings were raised, so the P0 independent-validation pass is vacuously satisfied.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | a122a903d2701abaf3eb134260e3f8886167a51d | the resolved diff base (explicit, from the implement record's `baseline_commit`) |
| Head commit | 0b6c0c20ea0f9117ac0bb261164e8d36b290919d | the run-start `HEAD`, fixed for the run |
| Base source | explicit | the resolution tier `git-delta-review.sh base` reported |
| Renderer mode | text | the code record's header marker (`renderer: text`) |
| Changed / judged / skipped / gap files | 94 / 94 / 0 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | pass | one of the four closed values the `code-review` skill owns |
| Gate verdict | allow | `report --summary --file` exited 0 (0 blocking / 0 important) |
| Reason, when one applies | none | mandatory only for `not-applicable` / `not-evaluated` |
| Uncommitted scope | none — the working tree held zero paths outside the code-segment record itself at review time (the tool's declared filter excludes `code-review*.md`) | disclosed, never concluded over; no disclosure sentence was written into `.specify/specs/116-red-run-evidence/code-review.md` because the dirty set was empty |
| Record | .specify/specs/116-red-run-evidence/code-review.md | written because the triage value is `run` |
| Archive | none | first run |

The record carries one `suggestion` (the V1 classifier does not reject absolute/`..` evidence paths, although the owner field requires a repo-relative path) and one `praise` (the GATE-5 command literals are extracted from the template and executed against the fixture matrix); zero `blocking`, zero `important`.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | requirements.md, plan.md, tasks.md, contracts/, data-model.md, quickstart.md, feature-ref.md, verification.md, notes/, test-evidence/, coverage-baseline.txt, baseline-failed.txt | derived per slice from the stage rules and `plan.md` § Project Structure |
| Coverage line | 12 / 12 | present members / expected members |
| Missing members | none | — |
| Segment verdict | pass | one line of the segment-verdict vocabulary |

`research.md` is declared absent by design in `plan.md` § Project Structure ("No standalone research.md — findings inlined in § Phase 0 above") and is therefore not a member of the expected set.

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | .specify/specs/116-red-run-evidence/contracts/red-run-record.contract.md | 15 | none | C-05 establishes a claim only by "a block valid under C-03"; C-04's names leg sits outside C-03's five legs (the contract's § 守卫义务, line 41, says so explicitly) while E-2/V1 and C-18 require it — a names-count-mismatch block satisfies C-03 literally yet fails V1. Scope C-05 to the owner validity rule (C-03 + C-04). Open analyze finding R5-B1-01 (validated: confirm). |
| P2 | .specify/specs/116-red-run-evidence/tasks.md | 11 | none | The § Tests preamble calls `notes/red-first-evidence.md` the red-first evidence 唯一落点, while T006 (line 161) requires the same triple written to two places (`notes/red-first-evidence.md` and `verification.md`) at the same moment. Align the preamble with T006. Open analyze finding R5-B2-02. |
| P2 | .specify/specs/116-red-run-evidence/test-evidence/repair4-validators.txt | 875 | none | The WARN adjudication states "verification.md is written at T006/T026"; T026 is check-only and never writes it. Correct the capture's wording. Open analyze finding R5-B2-01. |
| P2 | .specify/specs/116-red-run-evidence/contracts/additivity-distribution.contract.md | 18 | none | C-26 declares the carrier's key-line counting but names no measuring instrument, while C-19's guard duty bounds the feature guards to no key-line duty. Pin the instrument (the T024 command) in C-26. Open analyze finding R5-B1-02. |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | a122a903d2701abaf3eb134260e3f8886167a51d | the resolved diff base |
| Head commit | 0b6c0c20ea0f9117ac0bb261164e8d36b290919d | the run-start `HEAD`, fixed for the run |
| Base source | explicit | the resolution tier `git-delta-review.sh` reported |
| Smoke command | env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py | recorded verbatim |
| Smoke exit code | 0 | the integer the command returned (10 passed) |
| Smoke evidence path | .specify/specs/116-red-run-evidence/test-evidence/smoke.txt | exists and non-empty (verified) |
| Scope and regression verdict | scope: the T023 change-set lists 72/72 artifact paths inside the declared allowed set (0 outside, no new `scripts/`); the remaining delta paths are the declared-exclusion wrap-up/lifecycle records. regression: `comm -13 baseline-failed.txt current-failed.txt` = 0 new failure names over the six named guards (15 pre-existing failures identical to the implement-start baseline); six mirror pairs byte-identical; `closure-acceptance-check.py` and `run-determination.py` untouched. | the segment's own reading of scope and regression |
| Segment verdict | pass | one of `pass`, `blocked`, `not-applicable`, `not-evaluated` |

No findings raised.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | Implemented | the bound feature detail and registry row, copied |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/116-red-run-evidence --json` (verdict `accept`), never recomputed here |
| Comparison verdict | agree | `accept` agrees with the claim |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

## 3. Findings (Problems & Improvement Targets)

> List **only** problems, friction, ambiguities, and concrete improvement targets. Each finding MUST include an inline quoted excerpt of the offending text and a concrete proposed fix. Order by severity (P0 → P1 → P2), then by category.

### F1 — Mechanical plan-stage gates certify a plan whose Constitution Check row is wrong

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `skills/internal/create-plan/SKILL.md` § Constitution Check (lines 92–105); observed at `.specify/specs/116-red-run-evidence/plan.md` § Constitution Check row IV
- **Evidence** (verbatim quote):

  ```
  C-01 (CRITICAL) closed — plan Constitution Check row IV now reads `⚠ Partial — see Complexity Tracking` per § VII's NON-NEGOTIABLE template-only clause
  ```
  ```
  plan.md + data-model (6 entities / 13 invariants) + contracts ×3 (26 clauses) + quickstart (6 scenarios) + feature-ref; tension T-001 ok; pre-analyze plan pass 0 error / 11 expected advisories
  ```

  (`.specify/features/116-red-run-evidence.md:23` and `:77`)

- **Why it's a problem**: the plan stage recorded `pre-analyze plan pass 0 error` while its Constitution Check carried an unjustified Pass row, and only analyze round 2 surfaced the CRITICAL. Every feature pays a full analyze→repair round for a defect the plan stage's own gate could decide mechanically against the constitution's own clauses.
- **Proposed fix**: in `skills/internal/create-plan/SKILL.md` § Constitution Check, require the derivation step to read each principle's referenced clause (not just its title) and to mark a Pass row only when that clause's conditions hold, recording the clause anchor in the row; add the corresponding cross-check to the plan post-generation quality gate so `decision=pass` from `pre-analyze-check` cannot coexist with a template-only clause marked Pass.

### F2 — Contract clauses that cite a sibling clause silently narrow the rule they invoke

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/116-red-run-evidence/test-evidence/analyze-report-r5.md:46`; live instance at `contracts/red-run-record.contract.md:15`
- **Evidence** (verbatim quote):

  ```
  clauses that reference a subset of a validity or measurement rule keep producing scope gaps (R5-B1-01, R5-B1-02) — name the whole rule and the measuring instrument
  ```

- **Why it's a problem**: the defect class recurred across analyze rounds 4 and 5 (R4-A-01, R5-B1-01, R5-B1-02): a clause cites one sibling clause id (C-03) while the invoked rule also lives in another (C-04), so the clause's literal text under-scopes the rule it means. Each repair closes one occurrence and the next round finds another; this feature still carries R5-B1-01 open at its contract line 15.
- **Proposed fix**: extend the contract clause conventions in `shared/definitions/contract-clause-definitions.md` — a clause that invokes a rule MUST cite the rule by its owning sentence (or list every contributing clause id) and MUST name the measuring instrument when it declares a count; add a deterministic detector in `skills/internal/analyze-artifacts/SKILL.md` that flags a citation whose target id covers a strict subset of the rule's owner.

### F3 — Evidence capture is hand-rolled; three captures in one implement run were corrupted or mis-measured

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/retention/closeout/20261201T163741Z-r20261129T183000Z-116-implement.md:33`
- **Evidence** (verbatim quote):

  ```
  (4) the first SC-003 scan capture was corrupted by `tee /dev/stderr` inside a redirected block — re-captured sequentially; (5) the mutation-drill capture's step-4 grep was over-escaped (read 0) — a corrected fixed-string re-check was appended in the same file; (6) GATE-3's first "FR rows" line counted table rows (4), not FR coverage — corrected unique-id check (11/6) appended to the same capture
  ```

- **Why it's a problem**: every gate/scan capture is an ad-hoc shell block; this run required three re-captures plus a preserved invalid first red-run attempt (`red-first-guard-run-attempt1.txt`). The framework's single-run-evidence guideline asks for capture-in-full, but nothing enforces atomic capture of command, output and exit status, so each stage pays rework and risks silently keeping a corrupted record.
- **Proposed fix**: add a deterministic capture helper (for example `scripts/bash/capture-run.sh --out <file> -- <command…>`) that writes the command line, complete stdout/stderr and exit status in one invocation and prints the red-run block keys; dogfood it for GATE captures and the red-first observation.

### F4 — Stage records are written once and never reconciled; record-currency drift dominates the residual findings

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/116-red-run-evidence/test-evidence/analyze-report-r5.md:46`
- **Evidence** (verbatim quote):

  ```
  record-currency drift remains the dominant LOW cluster (F-04, F-05, R4-C-01, R4-C-02, R5-B2-01, R5-B2-02, appendix) — live logs are written once and not reconciled
  ```

- **Why it's a problem**: seven of round 5's 28 open findings were live-record staleness — e.g. `repair4-validators.txt:875` still says `verification.md` is written at T026 although T026 is check-only. The records were accurate when written and went stale after later edits; each analyze round re-derives the same readings. The review inherits the same two open record-currency defects (2.2 rows at `tasks.md:11` and `repair4-validators.txt:875`).
- **Proposed fix**: add a records-reconcile step to the wrap-up face owned by `shared/workflow/artifact-commit-step.md` — before the records commit, re-read every record written this stage, re-run any count it carries, and correct the record in the same commit; alternatively make the analyze repair round close record-currency LOWs in the round it already touches those files.

## 4. What Worked — Preserve (Brief)

- Gate rows that carry executable commands (GATE-5) and a guard that extracts those literals and runs them against fixtures — the template's own check is exercised, never paraphrased.
- The red-run schema dogfooded on its own feature: the T006 observation is a complete labeled block whose raw capture matches the recorded exit code and name set, verified again in this review's GATE-5 A–E run.
- Additivity judged name-level (`comm -13` against a frozen `--names-out` baseline) instead of count equality — 15 pre-existing failures counted as inherited, 0 new names claimed.
- Mirror parity as byte identity (`sync-mirrors.py --check` + six `cmp` pairs) and per-tool copy parity (`regen-command-copies.py --check`), not prose assertions.
- Closed-set claim discipline: every clause has exactly one `[green:]` row; anchored duplicate-definition scan at the FR-009 counted unit reports 0.
- Unattended stage discipline: every in-passing correction disclosed with its retained artifact (`red-first-guard-run-attempt1.txt`), and the lifecycle flip landed only after the four conditions were measured.

## 5. spec-kit / SDD Improvement Recommendations

### 5.3 Automation / Script Improvements

- **REC-116-01 — Plan-stage Constitution Check cross-check** — Target: `skills/internal/create-plan/SKILL.md` (absolute supplement: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/skills/internal/create-plan/SKILL.md). Change: make the Constitution Check derivation read each principle's clause and carry the clause anchor; add the cross-check to the plan post-generation quality gate so a template-only principle cannot be marked Pass without Complexity-Tracking justification. Source: F1. Expected impact: CRITICAL constitution claims are caught at plan time instead of analyze round 2.
- **REC-116-03 — Atomic evidence-capture helper** — Target: `scripts/bash/` (new `capture-run.sh`; absolute supplement: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/scripts/bash/). Change: one deterministic command that writes command line, complete stdout/stderr and exit status to the named evidence file and prints the red-run block keys; document it in `shared/guidelines/single-run-evidence.md`. Source: F3. Expected impact: no more corrupted or mis-escaped captures; the red-first observation is captured atomically by construction.

### 5.4 Workflow Improvements

- **REC-116-02 — Whole-rule citations in contracts** — Target: `shared/definitions/contract-clause-definitions.md` (absolute supplement: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/shared/definitions/contract-clause-definitions.md). Change: a clause invoking a rule cites the owning sentence or every contributing clause id, and names the measuring instrument when it declares a count; add the subset-citation detector to `skills/internal/analyze-artifacts/SKILL.md`. Source: F2. Expected impact: closes the recurring scope-gap class (R4-A-01, R5-B1-01, R5-B1-02) at its source instead of per-round repair.
- **REC-116-04 — Records reconcile before the records commit** — Target: `shared/workflow/artifact-commit-step.md` (absolute supplement: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/116-red-run-evidence/shared/workflow/artifact-commit-step.md). Change: add a reconcile step — re-read every record written this stage, re-run the counts it carries, correct it in the same commit. Source: F4. Expected impact: removes the dominant residual finding cluster and the repeated re-derivations it causes in analyze.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-116-01 — Plan-stage Constitution Check cross-check | skills/internal/create-plan/SKILL.md; plan gate | F1 |
| P1 | REC-116-02 — Whole-rule citations in contracts | shared/definitions/contract-clause-definitions.md; analyze detector | F2 |
| P2 | REC-116-03 — Atomic evidence-capture helper | scripts/bash/capture-run.sh; shared/guidelines/single-run-evidence.md | F3 |
| P2 | REC-116-04 — Records reconcile before the records commit | shared/workflow/artifact-commit-step.md | F4 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status: **No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.**

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.