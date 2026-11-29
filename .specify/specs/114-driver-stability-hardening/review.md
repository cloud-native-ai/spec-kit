# Specification-Driven Development (SDD) Process Review Report: Driver Stability Hardening（驱动流程稳定性加固）

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.
> **Round**: 2 — re-review after the round-1 repair commit `a89d64114`. Round 1's report is archived at `review-r1.md`; this report supersedes it as the current record.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 114 |
| Requirement Key | 114-driver-stability-hardening |
| Requirement Name | Driver Stability Hardening（驱动流程稳定性加固） |
| Related Feature | 114 Driver Stability Hardening（驱动流程稳定性加固） |
| Repository | spec-kit |
| Repository URL | Remotes: `origin` = git@github.com:github/spec-kit.git (upstream), `gitee` = git@gitee.com:cloud-native-ai/spec-kit.git, `github` = git@github.com:cloud-native-ai/spec-kit.git, `gitlab` = git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty (branch `114-driver-stability-hardening` is unpushed to every configured remote) — cite absolute paths plus `git show <sha>:<path>` recovery instead of URLs |
| Branch | 114-driver-stability-hardening |
| Commit SHA | a89d64114621849f7b4d6c9c6ac2646c9b5e8676 (short: a89d64114) |
| Repo Root (absolute) | /storage/project/cloud-native-ai/spec-kit |
| Review Date | 2026-11-30 (round 2, re-review after repair) |
| Reviewer (Agent) | Qoder CLI review-stage agent (unattended; four segments + ARC; round 2) |
| Environment | Linux x86_64 (5.10.134-15.2.al8), bash; Python 3.11.11 (`/usr/local/bin/python3`); pytest via `scripts/bash/run-tests.sh`; git-delta absent (text renderer mode) |
| spec-kit Source Snapshot | /storage/project/cloud-native-ai/spec-kit @ a89d64114 (self-hosted; framework hat, not a client project) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 195 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/requirements.md | 13 FR / 7 SC / 4 stories; ai-harness evidence-anchor table; QA-1…QA-6 clarifications |
| plan.md | 110 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/plan.md | Constitution Check 24 rows; execution premises EP-001…EP-005; project structure |
| tasks.md | 98 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/tasks.md | 18 dependency-ordered rows, all closed; 18-clause partition; GATE-1…GATE-4 |
| data-model.md | 22 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/data-model.md | 5 entities E-1…E-5; invariants I-1…I-10 |
| contracts/attribution-envelope.contract.md | 23 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/contracts/attribution-envelope.contract.md | C-201…C-206; envelope shape and backward compatibility |
| contracts/driver-process-obligations.contract.md | 53 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/contracts/driver-process-obligations.contract.md | C-101…C-112; process obligations and stability boundary |
| quickstart.md | 8 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/quickstart.md | 6 runnable scenarios |
| research.md | 33 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/research.md | Evidence digest E1–E8; design decisions D-1…D-9 |
| feature-ref.md | 27 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/feature-ref.md | FR→clause and SC→evidence maps |
| verification.md | 41 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/verification.md | SC-001…SC-007 status rows; smoke triple; red-first reconstruction note |
| checklists/requirements.md | 44 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/checklists/requirements.md | Requirements-quality instrument (checker readings) |
| checklists/stability-2026-11-29.md | 51 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/checklists/stability-2026-11-29.md | 24 readiness items; checker/gate readings |
| test-evidence/ (14 files) | 407 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/test-evidence/ | pre-change readings, validator/gate JSON, green+red runs, smoke (rounds 1–2), closure accept payload, stage evidence index, post-merge names |
| review-r1.md (archived round 1) | 336 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/review-r1.md | round-1 process report (superseded) |
| code-review-20261129T181812Z.md (archived round 1) | 189 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/114-driver-stability-hardening/code-review-20261129T181812Z.md | round-1 code record (superseded) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Requirements stage committed | `9d0fe88be`; `test-evidence/requirements-validator.txt` (`status: ok`, 0 error / 0 warning) | none |
| 2 | Clarify adjudicated (self-adjudicated, six rulings) | `5d44279cf`; requirements.md § Clarifications | none |
| 3 | Plan stage committed | `639b4ae83`; `test-evidence/pre-analyze-plan.json` (`decision=pass errors=0 advisories=6`) | none |
| 4 | Tasks + checklist stage committed | `f06b23ac4`; tasks.md 18 rows; checklists/stability-2026-11-29.md | none |
| 5 | Implement stage committed as ONE bulk commit | `b69a5d4e2` — 34 files, 1068 insertions, 18 deletions; no story/task grouping and no mixed-commit disclosure | **yes** — violates the grouping duty C-106 that this same commit lands (see F4) |
| 6 | Review round 1 refused the transition | `3eeaaf5bd`; four segments + ARC; checker `verdict=block`, reason `status-claims-implemented-but-blocked` (no smoke record); both carriers stayed `Implemented`; report archived at `review-r1.md` | none (the refusal was the prescribed unattended disposition) |
| 7 | Round-1 closing set committed | `f5d8316e9` — 18 record paths: four unit run-determinations, four exec-quant rows, four feedback entries, the close-out receipt, five settled prior session records | none |
| 8 | Repair commit lands the round-1 hand-back | `a89d64114` — 11 files, +317/−2: verification.md smoke triple (§ 33–37) and red-first reconstruction note (§ 39–41); `state-awareness.md` reading pointer in both copies; T018 `[X]`; `test-evidence/stage-evidence-index.md`; `closure-accept.txt`/`.json` (verdict `accept`); `introspection-coverage.md`; `postmerge-baseline-names.txt`; implement entry amended to cite the reconstruction | none |
| 9 | Review round 2 dispatched | driver runner `pid=4132684 ... stage=review2 ... run=r20261129T181600Z-114b` (2026-11-30 02:15:20 +0800); the brief carries no `REVIEW_BASE`/`REVIEW_HEAD`, an empty checker-reading slot, and a declared state spine that does not exist | **yes** — interval handoff still absent (F7) and the reading slot is unfilled (F8) |
| 10 | Review round 2 executed | checker rerun `verdict=accept` (four conditions true, `final_path` pass 2/2); smoke `12 passed` exit 0 (`test-evidence/review2-smoke.txt`); code receipt 65 changed / 7 judged / 58 legal skips / 0 gap, segment `not-evaluated`, gate `allow` (0 `blocking`, 1 `important` answered); ARC comparison `agree`; transition allowed | none |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 3 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 0 |
| Workflow | 3 |
| Documentation | 1 |

> The artifact-segment and implementation-segment finding rows in § 2.2 / § 2.3 are counted nowhere in this table: the four conclusions are never merged. Round-1 findings A1, A2, A3, A4, A7 and I1, I2 are verified closed in § 2.2 / § 2.3 below; A5, A6, A8 remain open.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 072d04b3dfdc51bc549dd0820fa6ad3fe9e8ab4b | the resolved diff base (`git-delta-review.sh base --spec`) |
| Head commit | a89d64114621849f7b4d6c9c6ac2646c9b5e8676 | the run-start `HEAD`, fixed for the run |
| Base source | feature-first-commit | the resolution tier the code segment reported |
| Renderer mode | text | the code record's header marker (`renderer: text`) |
| Changed / judged / skipped / gap files | 65 / 7 / 58 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | not-evaluated | receipt rule: legal skips do not count as coverage credit; 0 gap, 0 blocking |
| Gate verdict | allow | `report --summary --file` exits 0: 0 `blocking`; 1 `important` answered above; 1 `suggestion`, 1 `praise` |
| Reason, when one applies | segment `not-evaluated` because 58 files were skipped under legal reasons (49 `non-code-file`, 9 `generated` mirrors/records). The round-1 `important` item (PEP 604 annotation without `from __future__ import annotations` at `tests/contract/test_attribution_envelope.py:23`) is re-raised on the unchanged test file and **answered**: acknowledged, the one-line remedy is scheduled with a dedicated repair, and it does not gate this transition. The `Implemented → Ready for Review` transition was allowed, not refused: checker `verdict=accept` | verdict sources |
| Uncommitted scope | 1 path at judgment time, disclosed and never concluded over: `.specify/specs/114-driver-stability-hardening/test-evidence/review2-smoke.txt`. The record itself and its rotation archive are review-stage outputs | the record's own disclosure sentence |
| Record | .specify/specs/114-driver-stability-hardening/code-review.md | written because the triage value is `run` |
| Archive | .specify/specs/114-driver-stability-hardening/code-review-20261129T181812Z.md | round-1 record rotated by `start --spec` |

The code findings themselves live in `.specify/specs/114-driver-stability-hardening/code-review.md` and are read there: `important` — the py38 annotation import, re-judged at the current head and answered; `suggestion` — run id appended to the envelope without whitespace validation; `praise` — the backward-compatible envelope shape is re-judged against the real runner and watcher. No new `blocking` entry exists.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | requirements.md, plan.md, tasks.md, data-model.md, contracts/attribution-envelope.contract.md, contracts/driver-process-obligations.contract.md, quickstart.md, research.md, feature-ref.md, verification.md, checklists/ (2 files), test-evidence/ (14 files) | the stage rules plus plan.md § Project Structure / § Document Structure |
| Coverage line | 12 / 12 | all 12 expected members present on disk |
| Missing members | none | — |
| Segment verdict | pass | zero P0/P1 findings this round; three P2s carried below |

**Round-1 closure verification** — A1 (P0): closed — verification.md § Smoke record carries `smoke_command` / `smoke_exit_code=0` / `smoke_evidence_path` (`review-smoke.txt`, non-empty), and the fresh checker rerun returns `smoke_record_pass=true`, `verdict=accept`. A2 (P0): closed — verification.md § Red-first record plus `test-evidence/red-first-reconstruction.txt` record the reconstruction (10 failed / 2 passed, exit 1, failing names enumerated); the detail's claim was reworded from "recorded" to "reconstructed" and no longer asserts a vanished original run. A3 (P1): closed — T018 is `[X]` in the reviewed commit `a89d64114` (tasks.md:99). A4 (P1): closed — the detail's "18 task rows closed" and "Closure checker `accept`" claims now match measurement (checker payload: `tasks.closed=18`, `open=0`, `verdict=accept`). A7 (P2): reconciled at this landing — Key Changes, Implementation Notes, the Status Tracking table and the registry Last Updated cell now state the implemented and reviewed state; the repair is disclosed here as an in-passing correction.

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | .specify/specs/114-driver-stability-hardening/tasks.md | 59 | — | A5 (open, carried) — The Clause Coverage & Green Partition table assigns `C-108/C-112→T014`, but the row tags assign C-112 to T016 (tasks.md:94; T014 carries only C-108), and the contract maps C-112 to `test_host_fallback_reading_recorded` — one partition table, two readings. |
| P2 | .specify/specs/114-driver-stability-hardening/feature-ref.md | 5 | — | A6 (open, carried) — FR-001 is mapped to `C-101, C-206`, but C-206 is the host-fallback clause tagged FR-010 in its own contract (`contracts/attribution-envelope.contract.md`); a reader following the map reaches the wrong obligation. |
| P2 | .specify/specs/114-driver-stability-hardening/verification.md | 18 | — | A8 (open, carried) — SC-006 cites "the frozen 107 baseline" without naming its carrier; the comparison is only reproducible via `.specify/specs/107-decision-governance/baseline-failed.txt` (verified: the 9 affected names are a strict subset — `comm -13` empty). Name the baseline path in the evidence row. |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 072d04b3dfdc51bc549dd0820fa6ad3fe9e8ab4b | the resolved diff base |
| Head commit | a89d64114621849f7b4d6c9c6ac2646c9b5e8676 | the run-start `HEAD`, fixed for the run |
| Base source | feature-first-commit | the tier `git-delta-review.sh` reported |
| Smoke command | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_attribution_envelope.py tests/contract/test_driver_stability_process.py -q` | recorded verbatim |
| Smoke exit code | 0 | the integer the command returned |
| Smoke evidence path | .specify/specs/114-driver-stability-hardening/test-evidence/review2-smoke.txt | exists, non-empty (`12 passed in 6.30s`) |
| Scope and regression verdict | scope: every repair hunk falls on a declared duty — the T009 pointer (`state-awareness.md`, both copies), the T017/T018 closure evidence (smoke triple, red reconstruction, stage evidence index, closure accept payload, post-merge names, introspection coverage) and the T018 row close; the two review-record commits (`3eeaaf5bd`, `f5d8316e9`) are review-stage outputs disclosed and not counted as implementation scope; no unexplained hunk. regression: `git diff b69a5d4e2..a89d64114 -- '*.py' '*.sh'` is empty, so the round-1 affected-selection reading (9 failed names, every one a strict subset of the frozen Feature 107 baseline) stands unchanged; the smoke rerun is green (12 passed) | this segment's own reading |
| Segment verdict | pass | round-1 I1 and I2 verified closed; no finding this round |

**Round-1 closure verification** — I1 (P1): closed — both copies of `state-awareness.md` carry the reading pointer ("**监听读数（114）**：`requested` / `effective` / `effective_reason`；`effective_reason` 取值含 `host-tool-timeout`（owner：`references/watch-model.md` §6）"), the two copies are byte-identical (`diff` empty), and the owner section exists at `watch-model.md:125`. I2 (P1): closed — T018's written precondition is satisfied in the reviewed tree: `test-evidence/stage-evidence-index.md` exists and `closure-accept.txt`/`.json` record the checker's `accept` payload, all committed together with the T018 close in `a89d64114`.

No finding rows this round.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | Implemented | the bound feature detail's `**Status**:` line and the registry row at judgment time |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `scripts/python/closure-acceptance-check.py --json`, never recomputed here (fresh rerun payload: `test-evidence/closure-accept.json` and the judgment-time rerun agree key for key) |
| Comparison verdict | agree | checker `verdict=accept` agrees with the claim; `pass=2` so `F-ACCEPTANCE` does not fire |
| Failed condition, on refusal | none | the checker's four completion conditions all read true: `no_open_rows`, `status_row_per_criterion`, `every_final_path_pass`, `smoke_record_pass` |
| Fixed item, on refusal | none | the refusal branch was not entered |

**Disposition**: the four state-machine conditions of `feature-details-template.md` § Canonical Status State Machine hold — zero deferred `[~]` rows; review evidence produced (`review.md`, `code-review.md`); the current code record carries zero `blocking`; `final_path` 2/2 `pass` with no waiver needed — and the Acceptance Reality Check agrees. The `Implemented → Ready for Review` transition is **ALLOWED**; both carriers flip to `Ready for Review`.

## 3. Findings (Problems & Improvement Targets)

### F7 — The review interval handoff is still absent on both sides in round 2

- **Severity**: P1 (recurrence of round-1 F3; REC-114-03 remains open)
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/114-driver-stability-hardening/prompt-114-driver-stability-hardening-review2.md (payload block, lines 15–17); the declared state spine /storage/project/cloud-native-ai/spec-kit/.specify/state/114-driver-stability-hardening.md (absent); the template that requires the pair at /storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md (line 23)
- **Evidence** (verbatim quote):

  ```
  - 状态脊：STATE_SPINE_PATH=/storage/project/cloud-native-ai/spec-kit/.specify/state/114-driver-stability-hardening.md
  - 证据目录：EVIDENCE_DIR=.specify/specs/114-driver-stability-hardening/test-evidence
  - 本线类别（四元组）：flow_class=execution; source=declaration; marker=; error=-
  ```

  The template line the brief omits:

  ```
  - 评审区间（仅 review 阶段；取自 implement 记录）：REVIEW_BASE=<sha>；REVIEW_HEAD=<sha>
  ```

- **Why it's a problem**: the driver dispatch still fabricates a payload that drops the interval pair and declares a spine path that does not exist, so the review U4 cross-check (stage-prompts.md line 92) cannot fire in either round; this review again fell back to `git-delta-review.sh base --spec` (`base_source=feature-first-commit`). The round-1 repair landed the pointer half of I1 but not the dispatch-side half of F3.
- **Proposed fix**: apply REC-114-03 — make `REVIEW_BASE`/`REVIEW_HEAD` mandatory in the dispatch brief and in the implement record/spine, have review U4 fail closed when either side is missing, and make the brief builder refuse a spine path that does not exist instead of passing it through.

### F4 — One mixed implement commit, no grouping, no disclosure (carried)

- **Severity**: P2 (historical; no retrofit possible)
- **Category**: Workflow
- **Location**: commit b69a5d4e2 (`git show --stat b69a5d4e2`); the grouping duty landed in the same commit at /storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md (line 39)
- **Evidence** (verbatim quote):

  ```
  feat(114-driver-stability-hardening): land the eight stability obligations + envelope run= (tests red-first, 12 green)
  ```

  ```
  34 files changed, 1068 insertions(+), 18 deletions(-)
  ```

- **Why it's a problem**: 18 task rows across seven phases, both status carriers and the spec artifacts landed as a single bulk commit, so git history cannot attribute artifacts to tasks — exactly the friction C-106 now forbids. The obligation landed in this same commit, so it was not in force during the run.
- **Proposed fix**: apply REC-114-04 — add a post-hoc detector for mixed delivery commits and disclose them in the wrap-up with hash, slices and reason.

### F8 — The round-2 dispatch brief leaves the checker reading slot empty while asserting its verdict

- **Severity**: P2
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/114-driver-stability-hardening/prompt-114-driver-stability-hardening-review2.md (line 13)
- **Evidence** (verbatim quote):

  ```
  - 当前状态：两载体仍 Implemented；closure checker 最新读数 ，四条件全真（test-evidence/closure-accept.json）
  ```

- **Why it's a problem**: the "known evidence" line asserts "四条件全真" while the reading itself is blank; the reader cannot tell whether the verdict was measured or inherited, which is the same propagation defect round 1 found (F1: an asserted checker verdict with no run behind it), now in a milder form. The pointer file exists, so the slot is unnecessary as written.
- **Proposed fix**: apply REC-114-09 — the review brief either quotes the recorded verdict literally (`verdict: accept`) with its payload path or drops the reading clause entirely; an empty slot is never emitted.

### F5 — Implement wrap-up does not reconcile the feature detail (carried; framework side)

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/templates/commands/implement.md (compiled `## Wrap-up` face, steps 1–7)
- **Evidence** (verbatim quote):

  ```
  6. Docs Sync Eval — `.specify/shared/workflow/docs-step.md` § "Evaluation procedure (the embedded step points here)"
  7. Closeout — `.specify/shared/workflow/artifact-commit-step.md` § "The `## Close-out` step"
  ```

- **Why it's a problem**: no wrap-up step writes the feature detail's Status Tracking row, refreshes Key Changes / Implementation Notes, or updates the registry Last Updated cell, so every implement run can leave the detail contradicting its own status (round 1 measured exactly that; this feature's instance was reconciled only by the review landing). The command template still lacks the step.
- **Proposed fix**: apply REC-114-05 — add the detail-reconciliation checklist item to the implement wrap-up face.

## 4. What Worked — Preserve (Brief)

- The repair commit is small and evidence-bearing: 11 files, +317/−2, every round-1 blocking item closed with a committed artifact (smoke triple, red reconstruction, pointer, stage index, closure payload).
- The red-first reconstruction is honest: it says it is a reconstruction, names the failing 10 and the passing 2, and records the command through the sanctioned runner.
- The closure checker's `accept` is committed verbatim (`closure-accept.json`/`.txt`) and a fresh rerun reproduces it key for key — the gate's claim is now machine-checkable from the tree.
- Round 2's review object was stable: clean tree at dispatch, no external writes during the run, and the code receipt's disclosure names the one uncommitted evidence path.
- Mirror parity holds for all five changed driver files (`diff` empty for the four references and the runner).
- The code segment's legal-skip classification keeps the receipt honest: 58 skips with named reasons, 0 gap, 0 `blocking`.

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC-114-07 — Verification evidence must name its comparison baseline by path** — Target: `templates/verification-log-template.md` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/verification-log-template.md`). Change: require every regression/diff evidence row to carry the repo-relative path of the compared baseline file, not a feature number alone. Source: A8. Expected impact: every zero-new claim is reproducible without archaeology.

### 5.2 Command Prompt Improvements

- **REC-114-05 — Implement wrap-up reconciles the feature detail** — Target: `templates/commands/implement.md` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/commands/implement.md`). Change: add to the wrap-up face a checklist item that writes the Status Tracking row, refreshes Key Changes / Implementation Notes, and updates the registry Last Updated cell whenever the status advances. Source: F5, A7. Expected impact: the detail stops contradicting its own status.

### 5.3 Automation / Script Improvements

- **REC-114-06 — Cross-check `[green:]` rows against the Clause Coverage table** — Target: `scripts/python/validate-tasks.py` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/scripts/python/validate-tasks.py`). Change: derive clause→row claims from the task-row tags and from the partition table; a disagreement is a validation error (the current run passed 0/0 with `C-108/C-112→T014` in the table and C-112 tagged on T016). Source: A5. Expected impact: one partition, one reading, mechanically.
- **REC-114-08 — Enforce the declared Python floor on test annotations** — Target: `pyproject.toml` `[tool.ruff.lint].select` (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/pyproject.toml`). Change: enable a future-annotations rule (e.g. `FA100`/`FA102`) so a PEP 604 annotation without `from __future__ import annotations` cannot land again. Source: code record `important` (test_attribution_envelope.py:23). Expected impact: the declared `requires-python >=3.8` stays true for the test suite.

### 5.4 Workflow Improvements

- **REC-114-01 — Implement closure hard gate on the tree being closed** — Target: `shared/workflow/acceptance-hardening.md` § Feature Status + `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification (absolute supplements: `/storage/project/cloud-native-ai/spec-kit/shared/workflow/acceptance-hardening.md`, `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md`). Change: before IMPLEMENT-DONE / U4 PASS, run the closure checker against the exact tree to be closed and persist its payload in the stage evidence; a `block` verdict forbids the status flip and the done signal. Source: F1 (round 1), A1, A3, I2 (recurrence of REC-113-01); the feature instance now complies via `a89d64114`, the framework gate remains unlanded. Expected impact: the gate cannot be reported passed without a recorded run.
- **REC-114-02 — Red-run evidence as a first-class record** — Target: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/shared/workflow/acceptance-hardening.md`). Change: define the red-run triple (command, exit code, failing count/names) beside the smoke triple and require it wherever a red-first claim is made. Source: F2 (round 1), A2. Expected impact: "red-first" becomes checkable, not assertable.
- **REC-114-03 — Review interval must exist on both sides** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` (lines 23, 92) plus the state-spine contract (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md`). Change: make `REVIEW_BASE`/`REVIEW_HEAD` mandatory in the dispatch brief and in the implement record/spine, have review U4 fail closed when either side is missing, and refuse a declared spine path that does not exist. Source: F3 (round 1), F7. Expected impact: the review's range is inherited, never re-derived.
- **REC-114-04 — Sequence or freeze the line-closing write set around review** — Target: `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § Recipe 4 (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/dispatch-recipes.md`). Change: all closure-side writes (closing row, evidence index, post-merge names) MUST be committed before the review dispatch, or the dispatch MUST pin the review's input snapshot and disclose uncommitted scope. Source: F4, F6 (round 1); round 2 observed the compliant ordering (repair committed before dispatch). Expected impact: the review judges a tree that exists.
- **REC-114-09 — A dispatch brief never emits an empty reading slot** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第①段 payload block (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/references/stage-prompts.md`). Change: a "known evidence" clause either quotes the recorded verdict literally with its payload path or is omitted; an unfilled `读数` slot is a dispatch-construction defect. Source: F8. Expected impact: inherited readings are distinguishable from asserted ones.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | REC-114-01 Implement closure hard gate on the tree being closed | shared/workflow/acceptance-hardening.md; driver stage-prompts.md | F1 (r1), A1, A3, I2 |
| P0 | REC-114-02 Red-run evidence as a first-class record | shared/workflow/acceptance-hardening.md | F2 (r1), A2 |
| P1 | REC-114-03 Review interval exists on both sides | driver stage-prompts.md + state spine | F3 (r1), F7 |
| P1 | REC-114-04 Sequence or freeze the line-closing write set around review | driver dispatch-recipes.md § Recipe 4 | F4, F6 (r1) |
| P2 | REC-114-05 Implement wrap-up reconciles the feature detail | templates/commands/implement.md | F5, A7 |
| P2 | REC-114-06 Cross-check `[green:]` rows against the partition table | scripts/python/validate-tasks.py | A5 |
| P2 | REC-114-07 Verification evidence names its comparison baseline | templates/verification-log-template.md | A8 |
| P2 | REC-114-08 Enforce the declared Python floor on test annotations | pyproject.toml [tool.ruff.lint] | code `important` |
| P2 | REC-114-09 Dispatch brief never emits an empty reading slot | driver stage-prompts.md § 第①段 | F8 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. (The round-1 report is cited by its archived path because this report supersedes it as the current record.)
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

**Same-author condition**: not held — the reviewed artifacts and the repair commit predate this review session (repair commit 2026-11-30 02:15:20 +0800; round-2 dispatch 02:15:20 +0800), so the objective-analysis gate did not fire for detection; no P0 was raised.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.