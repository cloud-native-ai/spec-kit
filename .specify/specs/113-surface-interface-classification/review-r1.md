# Specification-Driven Development (SDD) Process Review Report: Surface Interface Classification（表面接口分类）

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 113 |
| Requirement Key | 113-surface-interface-classification |
| Requirement Name | Surface Interface Classification（表面接口分类） |
| Related Feature | 113 Surface Interface Classification（表面接口分类） |
| Repository | spec-kit |
| Repository URL | remotes: `gitee:cloud-native-ai/spec-kit`, `github:cloud-native-ai/spec-kit`, `gitlab:cloud-native-ai/spec-kit`; `origin` is the **upstream** `github/spec-kit` and does not contain these commits |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty. Cite absolute paths plus `git show <sha>:<path>` recovery instead of URLs. |
| Branch | 113-surface-interface-classification |
| Commit SHA | 47f4ab6689180a714b80e370e4185e8b60469a25 (short: 47f4ab668) |
| Repo Root (absolute) | /storage/project/cloud-native-ai/spec-kit |
| Review Date | 2026-11-28 |
| Reviewer (Agent) | Qoder CLI agent (session executor); git user Qiming Liu (John) |
| Environment | Linux 5.10 x86_64; bash; Python 3.11.11; Node v26.3.0; pytest 8.4.2 with xdist (parallel runner) |
| spec-kit Source Snapshot | this repository @ 47f4ab668 (constitution v1.21.0; CLI `pyproject.toml` 0.0.22) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 210 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md | 18 FR / 6 SC / 9 assumptions / 4 shared strings; owner-page principle, classification, human/machine contracts |
| plan.md | 206 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/plan.md | Design, Constitution Check, project structure, mirror obligations, 11 execution premises |
| research.md | 163 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/research.md | 38 measurements / 14 design points |
| data-model.md | 225 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/data-model.md | 11 entities / 26 invariants / 6 state domains |
| contracts/ | 244 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/contracts/ | 6 contracts, 62 clauses (C-101…C-112 / C-201…C-210 / C-301…C-312 / C-401…C-410 / C-501…C-508 / C-601…C-610) |
| quickstart.md | 172 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/quickstart.md | 8 scenarios (S-1…S-8) with executed/disclaimed labels |
| feature-ref.md | 99 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/feature-ref.md | Delivery surface, dated readings, two disclosed substitutions |
| tasks.md | 416 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/tasks.md | 49 dependency-ordered rows, DoD-1…DoD-7, GATE-4, tests mode ON |
| verification.md | 78 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/verification.md | Acceptance carrier materialized by this review (absent at entry); 6 SC rows, 4 RS joint-acceptance rows, one smoke record |
| checklists/requirements.md | 45 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/checklists/requirements.md | Requirements-quality checklist (initial) |
| checklists/surface-interface-2026-11-28.md | 73 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/checklists/surface-interface-2026-11-28.md | 39 requirements-quality items (CHK001…CHK039) |
| test-evidence/verification-input.md | 52 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md | Implement-stage SC/evidence input, two smoke records, deferred_tasks empty |
| code-review.md | 2299 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/code-review.md | Code-segment record: 9 notes, coverage receipt 556/26/530/0, gate allow |

## 1. Process Execution Timeline

Same-author condition held: every artifact below was produced by the same agent lineage that ran this review, across clarify → plan → tasks → checklist → analyze (three rounds + three repairs) → implement. Detection was therefore delegated to two fresh-context read-only detectors with disjoint scopes (A: requirements / plan / contracts / data-model / research; B: tasks / quickstart / feature-ref / checklists / notes / test-evidence / feature carriers). Their 16 candidate rows fed five validation agents covering four detector P0 candidates (one candidate was validated twice, producing a `reject` and a `downgrade`) plus the orchestrator's own P0. Zero of the detectors' P0 candidates survived as P0; the single confirmed P0 came from the orchestrator's deterministic measurement. The 100% detector downgrade/reject rate is itself a signal: the detector rows under-checked their propagation surfaces before assigning severity.

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | requirements stage (pre-driver, manual) | commit a21e9d437; validator 0/0; pre-analyze pass (fr=18 sc=6) | none |
| 2 | clarify (driver): 3 self-adjudicated rulings, Feature 113 bound | commit b7f07fcec; spine U2 clarify | none |
| 3 | plan: owner page, checker, 6 contracts, quickstart | commit 1d35fb2b3; same-author audit in two scopes (24 findings, 4 blocking, all fixed) | none |
| 4 | tasks: 49 rows, 62 clauses partitioned, tests ON | commit b66e4c8be; validate-tasks PASS; decomposition proceed | none |
| 5 | checklist: 39 requirements-quality items | commit 613db6a37; two fresh-context detectors | none |
| 6 | analyze round 1: NOT-READY (3 HIGH) | spine U4 analyze; `.specify/state/113-surface-interface-classification.md:156` | repair round required before implement |
| 7 | analyze round 2: NEW HIGH I-11; repair-3 | commit 6feebaa4b | second repair round |
| 8 | analyze round 3 (full): READY | spine U4 analyze-3 | third full analyze |
| 9 | implement (single package): 49/49 rows `[X]`, commits d5ca65e10…47f4ab668 | spine U2 implement result; `tasks.md:25` `**DoD Status**: done` | **verification.md not written; closure checker not run; status left `Planned`** |
| 10 | driver U4 implement: PASS | spine U4 implement ("result: PASS with recorded exception") | accepted without the gate product |
| 11 | review entry: `verification.md` absent, checker exit 2 | `git cat-file -e 47f4ab668:.specify/specs/113-surface-interface-classification/verification.md` → exit 128; `test-evidence/review-arc-entry-state.txt` | F1 |
| 12 | review in-run repair: materialize `verification.md` + RS joint-acceptance rows; ARC accept | `test-evidence/review-arc.json` (pass 2 / total 2); `test-evidence/review-arc-first-block.txt` | disclosed repair (106/107/108 precedent) |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 1 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 7 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 12 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 4 |
| Command Prompt | 2 |
| Automation / Scripts | 4 |
| Workflow | 2 |
| Documentation | 8 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 560efa11bde1e596d07a7d522feb304121a809ab | the resolved diff base |
| Head commit | 47f4ab6689180a714b80e370e4185e8b60469a25 | the run-start `HEAD` |
| Base source | feature-first-commit | `git-delta-review.sh base --spec` |
| Renderer mode | `renderer: text` | the code record's header marker |
| Changed / judged / skipped / gap files | 556 / 26 / 530 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | `not-evaluated` | 530 declared legal skips earn no coverage credit; 0 gap |
| Gate verdict | `blocking-unresolved` | the review transition is refused (state-drift, F1); the code record's own merge gate is `allow` with 0 `blocking` |
| Reason, when one applies | state-drift: claimed status is `Planned`, not `Implemented`; the `Planned → Implemented` gate product was never landed (owner command `/speckit.implement`); the code record itself has 0 `blocking`, 1 `important` (answered), gate `allow` | named condition, not "the transition was refused" |
| Uncommitted scope | the run's own new artifacts (`verification.md`, `code-review.md`, `test-evidence/review-*`) are uncommitted at reading time; they are this stage's outputs, outside the committed `base..head` object | disclosed, never concluded over; same sentence in `code-review.md` |
| Record | `.specify/specs/113-surface-interface-classification/code-review.md` | written (triage `run`) |
| Archive | none | first run |

This subsection carries the verdict and the pointers only: no opinion body, no per-severity item count. The findings themselves live in the record and are read there.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | requirements.md, plan.md, research.md, data-model.md, contracts/ (6 files), quickstart.md, feature-ref.md, tasks.md, checklists/ (2 files), verification.md | derived per slice from the stage rules and `plan.md` § Project Structure (verification.md is named there as the implementation output) |
| Coverage line | 10 / 10 after the in-run repair (9 / 10 at entry) | present members / expected members |
| Missing members | none after the repair (at entry: verification.md) | one finding (F1/A1) and one uncovered member at entry |
| Segment verdict | `pass` | all expected members present after the repair; P1/P2 findings open, no P0 remains in the artifact set |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | test-evidence/verification-input.md | 18 | none | F2 — SC-002 command cell runs only the declaration guard; the humanize fixture legs it claims live in another file |
| P1 | tasks.md | 317 | none | F3 — the verification-input assembly omits the four in-scope RS joint-acceptance rows; the first closure run blocks on them |
| P1 | tasks.md | 22 | none | F4 — DoD-7 requires a smoke record per final SC; the verification-log schema admits exactly one per feature |
| P1 | test-evidence/machine-contract-diff.txt | 74 | none | F5 — the verdict says no other frontmatter key changed while § 1 records all 33 `classification` additions |
| P2 | requirements.md | 175 | none | F9 — SC-004's wording does not name the documented host-discovery limit; the guard scope is narrower than the words |
| P2 | requirements.md | 130 | none | F10 — FR-003 lists `来源` as an inventory field; Key Entities says source is carried by path/layer and never listed |
| P2 | plan.md | 5 | none | F11 — plan/research/feature-ref/tasks say A-01…A-08 while requirements defines A-09 |
| P2 | plan.md | 57 | none | F12 — Constitution Check row IX claims the standard forms avoid 94 boilerplate copies while 43 blocks are stamped identical |
| P2 | requirements.md | 181 | none | F13 — SC-001 names a CI collection channel; the checkout has no CI configuration |
| P2 | plan.md | 132 | none | F14 — the Source Code test inventory omits `test_marker_migration_equivalence.py` |
| P2 | test-evidence/verification-input.md | 20 | none | F15 — SC-004 records `24 passed`; the final tree's named pair yields 26 |
| P2 | tasks.md | 311 | none | F16 — T012/T043 call `.qoder` frontmatter two-key; the base and current copies are one-key |
| P2 | notes/quickstart-run.md | 4 | none | F17 — the record says four executed / four disclaimed; quickstart labels three executed and five disclaimed (S-8 mixed) |

An expected member absent from disk is one finding **and** one uncovered member: `verification.md` was both at entry (F1/A1); the review materialized it as an in-run repair.

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | 560efa11bde1e596d07a7d522feb304121a809ab | the resolved diff base |
| Head commit | 47f4ab6689180a714b80e370e4185e8b60469a25 | the run-start `HEAD` |
| Base source | feature-first-commit | the code skill's `base` step |
| Smoke command | `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_humanize_session_summary.py -q` | recorded verbatim |
| Smoke exit code | 0 | the integer the command returned |
| Smoke evidence path | .specify/specs/113-surface-interface-classification/test-evidence/review-smoke.txt | exists and non-empty (5 passed) |
| Scope and regression verdict | scope clean: 33 commands / 61 skills unchanged, flow-class 94/0, boundary audit green, no new network/dispatch/store; regression re-measured: 10-file targeted set 9 failed / 361 passed, all 9 names a strict subset of the 10-name pre-change baseline, one baseline name now passes, zero new names; the full-suite comparison's committed name list is stale (F6) | the segment's own reading |
| Segment verdict | `pass` | correctness and scope hold; the lone P1 is an evidence-artifact defect (F6), not a delta defect |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P1 | test-evidence/full-final-names.txt | 1 | none | F6 — 236 ids against a 219-failure transcript; 17 orphans; the baseline transcript is uncommitted |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Planned` | `.specify/features.md` row 113 and `.specify/features/113-surface-interface-classification.md:6` |
| `final_path` record, copied verbatim (7/7) | pass [2] · blocked [0] · deferred [0] · partial [0] · fail [0] · unknown [0] · total [2] | `scripts/python/closure-acceptance-check.py --json` on the repaired tree (`test-evidence/review-arc.json`), never recomputed here |
| Comparison verdict | `agree` | the checker authorizes `Implemented`; the claim remains the conservative `Planned`, so the two do not contradict. The template's closed comparison set has no explicit "accept + pre-Implemented claim" case (F20); this run records the conservative-claim reading and states it. |
| Failed condition, on refusal | not an ARC refusal; the review status transition is refused separately in § 2.1 as `blocking-unresolved` (state-drift: from-state `Planned`, no legal `Implemented → Ready for Review` edge) | named, not merely "the transition was refused" |
| Fixed item, on refusal | none — `F-ACCEPTANCE` does not fire (it requires `Implemented`/`Ready for Review` with a zero `pass` bucket; here the claim is `Planned` and `pass` is 2) | `none` otherwise |

## 3. Findings (Problems & Improvement Targets)

### F1 — The implement stage never landed the `Planned → Implemented` gate product

- **Severity**: P0 (validated: confirmed by an independent validator)
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md:4 (with `tasks.md:25`, `.specify/features/113-surface-interface-classification.md:6`)
- **Evidence** (verbatim quote):

  ```
  **Note**: `verification.md` is derived spec-side from this file; it is not written by the implement stage.
  ```

  and, in the same tree:

  ```
  **DoD Status**: done — 49/49 rows `[X]`; SC-001…SC-006 recorded in `test-evidence/verification-input.md` (2026-11-28)
  **Status**: Planned
  ```

- **Why it's a problem**: `templates/commands/implement.md` requires `verification.md` populated and the closure checker run before the flip; `implement-feature` Step 9 makes the status a gate product; the state machine gives `Planned → Implemented` to `/speckit.implement`. The stage instead recorded `DoD Status: done` and was accepted as PASS while `verification.md` was absent (checker exit 2) and both status carriers still read `Planned`. The review therefore has no legal from-state to judge. This is the third occurrence of the same shape (106, 107, now 113) and it recurred after the earlier rounds recorded it.
- **Proposed fix**: add a stage-level hard gate: no `IMPLEMENT-DONE`/U4 PASS without a present `verification.md` and a closure-checker exit 0 on the tree to be closed; the driver's U4 check must read the same product (REC-113-01).

### F2 — SC-002's evidence command cannot reproduce its two-limb claim

- **Severity**: P1 (validated: downgraded from P0)
- **Category**: Command Prompt
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md:18
- **Evidence** (verbatim quote):

  ```
  | SC-002 | final | **pass** | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q` | `12 passed` (exit 0): ... humanize fixture legs `test_five_sections_from_session` and `test_fact_anchors_traceable` green ... |
  ```

- **Why it's a problem**: the named command runs only the declaration guard (12 tests). The two humanize legs exist only in `tests/contract/test_humanize_session_summary.py`; the reading exists in `us3-green.txt` § 1/§ 3 (5/5) but not from the row's command. A reader re-running the cell gets the declaration leg only.
- **Proposed fix**: make the SC row name both exact commands (or a wrapper) and point the evidence at a file containing both (REC-113-02).

### F3 — The acceptance input omits the in-scope RS joint-acceptance rows

- **Severity**: P1
- **Category**: Automation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/tasks.md:317
- **Evidence** (verbatim quote, the assembly scope):

  ```
  re-run the boundary audit (`test_axes_and_network_boundaries`, no new command/skill — 33/61 unchanged, flow-class 94/0, zero network/new store), record SC-001…SC-006 status/command/evidence pointers
  ```

- **Why it's a problem**: the closure checker requires an `RS-NNN_joint_acceptance=` row for every `in-scope` runtime-stack row. The first run on the materialized carrier blocked with four `runtime-dependency-not-owned` reasons (RS-005…RS-008), proving the implement stage never ran the checker. The review added the four rows in-run (`test-evidence/review-arc-first-block.txt`, then `review-arc.json` accept).
- **Proposed fix**: add the RS joint-acceptance obligation to the implement Step 9 checklist and to the tasks template's evidence landing points (REC-113-03).

### F4 — DoD/GATE demand a smoke record per final criterion; the schema admits exactly one per feature

- **Severity**: P1
- **Category**: Template
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/tasks.md:22
- **Evidence** (verbatim quote):

  ```
  `final` 路径判据（SC-002、SC-003）记 `pass` 并带 smoke 记录（`smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=` 存在且非空）
  ```

- **Why it's a problem**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary and the verification-log template admit exactly one smoke record; a second `smoke_command=` is a defect. A faithful derivation of `verification.md` from the input had to drop one of the two records. The task wording silently creates an illegal carrier.
- **Proposed fix**: state one feature-level smoke record and put each final criterion's own measurement in its status row; align DoD-7/GATE-4 with the schema (REC-113-04).

### F5 — The machine-contract diff verdict contradicts its own body

- **Severity**: P1 (validated: downgraded from P0)
- **Category**: Template
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/machine-contract-diff.txt:74
- **Evidence** (verbatim quote):

  ```
  No other flag, exit code, schema or frontmatter key changed.
  ```

  while § 1 prints `added=['classification']` for all 33 command templates.
- **Why it's a problem**: the sentence is literally false and self-contradictory. The additions are the feature's intended delivery, but the verdict never lists them as expected delta, and SC-005/DoD-6/T044 cite the verdict. The substance survives (the diff shows no other key), the acceptance basis does not.
- **Proposed fix**: name the 33 `classification` additions as expected delivery in the diff verdict and in DoD-6/T044 (REC-113-05).

### F6 — The full-suite name list is stale against the transcript committed beside it

- **Severity**: P1 (validated: downgraded from P0)
- **Category**: Automation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/full-final-names.txt:1
- **Evidence** (measured): the list holds 236 unique ids; `full-suite-final.txt` reports 219 failures; 17 ids in the list never occur in the transcript. The regression text cites both lists as one same-extraction comparison.
- **Why it's a problem**: the "Added failures: 1" reading is re-derivable only from the 229-name baseline list minus the transcript; the final list is a stale union that contradicts the transcript beside it, and the baseline transcript itself is not committed. The full suite is also unstable across the implement runs (229 / 236 / 220; the intersection of new names is one ambient registry row), so the artifact is the only anchor a reader has.
- **Proposed fix**: commit the baseline transcript and regenerate the final name list from the same run; never commit a union list beside a single-run transcript (REC-113-06).

### F7 — The declaration guard forbids the explicit override C-308 permits

- **Severity**: P1
- **Category**: Template
- **Location**: /storage/project/cloud-native-ai/spec-kit/tests/contract/test_surface_interface_declarations.py:160
- **Evidence** (verbatim quote):

  ```
  if kind != EXPECTED_KIND[name]:
  ```

  with `EXPECTED_KIND = {no_args: session-or-status-summary, unclear_input: one-clarifying-question, unattended: honest-stop}` applied to all 51 external surfaces.
- **Why it's a problem**: C-302 closes the kind set but does not fix one kind per trigger; C-308 and the owner page § 6 allow an explicit override ("an override MUST be explicit"). The guard makes any override impossible, and no guard exercises the override path. The owner page does not declare the fixed mapping the guard enforces.
- **Proposed fix**: either declare the fixed kind-per-trigger mapping in the owner page and C-302, or relax the guard to accept an explicitly declared override (REC-113-07).

### F8 — Three analyze rounds and three repair rounds were needed for gaps the tasks gate could have caught

- **Severity**: P1
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/state/113-surface-interface-classification.md:156
- **Evidence** (verbatim quote):

  ```
  verdict: NOT-READY — 3 HIGH (C-01 test_finding_kinds_closed 无编写行; C-02 test_internal_docs_presentation 无编写行; C-03 SC-002 抽样腿无协议/无执行行)
  ```

- **Why it's a problem**: the first two HIGHs are "a contract test file has no task row that writes it" — a mechanical property the tasks validator/pre-analyze gates did not catch; the third was a criterion that could not be executed unattended. Analyze then needed a second round for a new HIGH (I-11) and a full third round. The cost is three repair rounds and a full re-analyze, all recorded.
- **Proposed fix**: add a tasks-stage check that every `[green:]` clause's carrying test file is created by a writing row, and that every criterion's stated measurement is executable by the named command (REC-113-08).

### F9 — SC-004's wording does not name the documented host-discovery limit

- **Severity**: P2 (split validation: one validator rejected the P0 as a narrower true claim, one downgraded it to P1; residual graded P2 — see the Unvalidated Findings appendix)
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md:175
- **Evidence** (verbatim quote):

  ```
  全部 internal 表面都有程序化契约文档且不在人读入口清单中；人类误触 fail-closed 指路通过测试。
  ```

- **Why it's a problem**: the claim is true for Spec Kit's own registration forms (no command template, no top-level skill dir, `human_entry`), and the guard checks exactly those. But the four per-tool `skills` symlinks expose the whole tree, and `.specify/skills.md:17` documents that hosts "may surface them"; the acceptance wording does not name that limit. Both validators agreed the P0 framing overreached; both acknowledged a wording-precision gap.
- **Proposed fix**: add "Spec Kit's own entry list" to the SC-004 wording and point at the documented host-discovery limit (REC-113-09).

### F10 — FR-003 lists `来源` as an inventory field; the Key Entities say it is not a field

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md:130
- **Evidence** (verbatim quote): `系统 MUST 提供单一、可派生的表面清单视图（表面、类型、分类、来源）`
- **Why it's a problem**: `requirements.md:149` (Key Entities) says "来源由路径与层级承载 … 不单列为清单字段"; data-model E-4, C-205 and the engine emit `path`/`layer` only. One enumeration, two spellings.
- **Proposed fix**: drop `来源` from FR-003 or add a `source` field to the model and engine in one place (REC-113-10).

### F11 — The assumption range is stale after A-09

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/plan.md:5
- **Evidence** (verbatim quote): `(18 FR / 6 SC; Assumptions A-01…A-08; three clarify rulings recorded 2026-11-28)`
- **Why it's a problem**: requirements defines A-09 (the SC-002 machine-only ruling), and tasks.md:414 and feature-ref.md:71 consume it. The plan, research, feature-ref and tasks input lines still say A-01…A-08.
- **Proposed fix**: update the range to A-01…A-09 in all four carriers (REC-113-10).

### F12 — The Constitution Check claims the form avoids 94 boilerplate copies; the 43 blocks are stamped identical

- **Severity**: P2
- **Category**: Template
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/plan.md:57
- **Evidence** (verbatim quote): `the standard declaration forms avoid 94 copies of boilerplate`
- **Why it's a problem**: the landed 43 internal blocks carry byte-identical `invocation` (path aside), `outputs` and `failure` lines; 30 share one `inputs` line. The plan's self-assessment reads as a design claim the delivery does not match.
- **Proposed fix**: correct the IX row or replace the stamped text with the owner-page standard-contract pointer C-402 permits (REC-113-10).

### F13 — SC-001 names a CI collection channel that does not exist in the checkout

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md:181
- **Evidence** (verbatim quote): `在 CI 与本地同一命令下采集`
- **Why it's a problem**: there is no `.github/workflows/` or any other pipeline file in the repository; only local runs exist. The source names a channel a reader cannot use.
- **Proposed fix**: name the actual command and the recorded local runs (REC-113-10).

### F14 — The plan's test inventory omits the equivalence test

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/plan.md:132
- **Evidence** (verbatim quote, the list head): `tests/contract/test_surface_interface_contract.py     # owner/marker/checker/distribution guards`
- **Why it's a problem**: the list omits `tests/contract/test_marker_migration_equivalence.py`, the file C-505 cites as the zero-divergence evidence and that commit 099062cd7 adds.
- **Proposed fix**: add the file to plan.md § Source Code (repository root) (REC-113-10).

### F15 — SC-004's count is stale against the final tree

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md:20
- **Evidence** (verbatim quote): `24 passed`: 43/43 contract blocks with resolvable `human_entry`
- **Why it's a problem**: the row's named command now collects 26 tests (12 declarations + 14 contract) and yields 26 passed; T039 added two tests after the 24-passed reading. The review's derived carrier records the re-measured 26 (`review-sc004-pair.txt`).
- **Proposed fix**: re-run the pair at the final tree and record the current count (REC-113-02).

### F16 — The task row calls `.qoder` frontmatter two-key; it is one-key

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/tasks.md:311
- **Evidence** (verbatim quote): `each tool's frontmatter format is unchanged (`.qoder` two-key, the other three none)`
- **Why it's a problem**: the base commit's `.qoder/commands/speckit.plan.md` frontmatter is one-key (`description`), and the current copy is still one-key plus the marker-line token. T012/T043's parenthetical premise is false.
- **Proposed fix**: state `.qoder` one-key in T012/T043 (REC-113-10).

### F17 — The quickstart-run record's executed/disclaimed partition does not match the page

- **Severity**: P2
- **Category**: Documentation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/notes/quickstart-run.md:4
- **Evidence** (verbatim quote): `The four `executed` inspections were re-run against the landed tree; the four disclaimed scenarios now run against the landed artifacts`
- **Why it's a problem**: quickstart.md labels S-1 and S-7 executed, S-2…S-6 disclaimed, and S-8 mixed ("executed gap measurement + disclaimed test"). The record's four/four partition, repeated in T047, does not match the page.
- **Proposed fix**: use the actual partition and name which scenarios were verified only through their pinned tests (REC-113-10).

### F18 — The stage runner's pid/heartbeat/status lines lose run attribution; the watch window does not exit on this host

- **Severity**: P2
- **Category**: Automation
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/state/113-surface-interface-classification.md:57
- **Evidence** (verbatim quote):

  ```
  现象: stage-runner.sh 的 pid/heartbeat/status 行不带 `run=`，而 watch-target.sh 在传 `--line-id/--run-id` 时要求 line+run 同时匹配才判 own；结果 pid 被丢弃、判 pid-missing(NO_SIGNAL)，只能以 legacy 模式监听
  ```

  and lines 70-71: `watch-target.sh 以 --window 120/240 调用时在本宿主未按窗口退出（180s/600s 被宿主工具移到后台）`.
- **Why it's a problem**: multi-line concurrency cannot be attributed reliably; the unattended loop's "one call, bounded window" assumption does not hold on this host, forcing a host-monitor fallback.
- **Proposed fix**: stamp `run=` into the pid/heartbeat/status writes and make the window exit path host-timeout-safe (REC-113-11).

### F19 — `EXCEPTION_LIMBS` has two definition points

- **Severity**: P2
- **Category**: Automation
- **Location**: /storage/project/cloud-native-ai/spec-kit/scripts/python/script_interface_cli.py:139
- **Evidence** (verbatim quote): `EXCEPTION_LIMBS = ("path-exists", "under-external-skill", "four-columns-present")`
- **Why it's a problem**: the same tuple is re-declared in `scripts/python/script-interface-check.py` (~line 2436). This feature's T010 updated both, and `test_emit_rule_without_marker_limb` guards the pair; the two definition points remain a drift risk for the next limb change.
- **Proposed fix**: derive one from the other (import the tuple from the shared helper) (REC-113-13).

### F20 — The ARC comparison vocabulary has no "accept + pre-Implemented claim" case

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: /storage/project/cloud-native-ai/spec-kit/templates/review-template.md:294
- **Evidence** (verbatim quote, the glossary cell's definition text): `` `agree` when the checker's verdict is `block` and the claim is already `Blocked`/`Planned`, or when `accept` agrees with the claim; `refused` when the verdict is `block` and the claim is `Implemented`/`Ready for Review`, or when `F-ACCEPTANCE` fires ``
- **Why it's a problem**: this run's state (checker `accept`, claim `Planned`) is legal but unnamed in the closed set. The run records `agree` on the conservative-claim reading and must explain it; every run that reaches this state will improvise a token.
- **Proposed fix**: add the case to the glossary and to the command's § Status Transition (REC-113-12).

### Unvalidated Findings (rejected or downgraded out of the counts)

**F-A1 — "SC-004's internal-surface claim is false and unguarded" (proposed P0; not confirmed).**
One independent validator **rejected** it: SC-004 is a true claim about Spec Kit's own entry list; the host-side exposure is documented at `.specify/skills.md:17` and pre-dates the feature, and the feature adds no dispatch mechanism or permission boundary. A second validator **downgraded** the P0 to P1, keeping the residual as "over-broad acceptance wording plus an unmeasured interpretation leg". Disposition: not a P0; the residual wording item is recorded as **F9 (P2)** above. The two validators were dispatched in parallel by mistake; both verdicts are recorded here rather than silently reconciled.

## 4. What Worked — Preserve (Brief)

- One owner page with pointer-only constitution/instructions and a contract test that asserts the equivalence is declared exactly once.
- A runtime-derived checker with a closed finding-kind set and one reachable reverse fixture per kind; read-only and guard-compliant.
- The marker-limb retirement flipped the old test's assertion instead of deleting coverage, and moved the marker contradiction to the surface classifier's `layer-conflict`.
- The humanize session-summary branch preserves the IP-05/IP-07 anchors and declares zero dispatch, zero slot and zero write.
- The review-stage acceptance-carrier derivation (106/107/108 precedent) turned an absent `verification.md` into a checkable record without inventing a reading.
- The review's targeted regression is name-level and reproducible: 9 failures, all a strict subset of the 10-name pre-change baseline, zero new names.

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC-113-04 — One feature smoke record, stated once** — Target: `templates/tasks-template.md` (DoD/GATE-4 wording) and `templates/commands/tasks.md`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/tasks-template.md`. Change: require one feature-level smoke record and per-criterion measurements in the SC rows; remove the "each final SC carries a smoke record" wording. Source: F4. Expected impact: no illegal carrier forced on a faithful derivation.
- **REC-113-05 — Zero-regression verdicts name the feature's own additive deltas** — Target: `templates/tasks-template.md` (DoD-6/T044 wording) and the implement skill's evidence rule; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/tasks-template.md`. Change: a diff verdict must list expected additive keys as declared delivery, not only substitutions. Source: F5. Expected impact: a reader cannot read "no other key changed" while § 1 shows 33 additions.
- **REC-113-07 — Align the declaration guard with the override latitude** — Target: `shared/definitions/surface-interface-definitions.md` § 6 (owner page in this repo) and the declaration contract/guard; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/shared/definitions/surface-interface-definitions.md`. Change: declare the fixed kind-per-trigger mapping, or accept an explicit declared override in the guard. Source: F7. Expected impact: the contract and the guard say the same thing.
- **REC-113-10 — One-source-of-truth cleanup of stale enumerations** — Target: the feature's `requirements.md` / `plan.md` / `tasks.md` / `notes/quickstart-run.md`, with a template-side rule in `templates/plan-template.md` and `templates/requirements-template.md` (do not restate data-model-owned fields; re-measure enumerations); absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`. Change: drop `来源` from FR-003 or add the field; update A-01…A-09; correct IX; add the equivalence test; re-word `.qoder`; fix the quickstart partition; name the local command instead of CI. Source: F10, F11, F12, F13, F14, F16, F17. Expected impact: a reader stops finding two spellings of one fact.

### 5.2 Command Prompt Improvements

- **REC-113-02 — Verification rows name the commands that produce their claims** — Target: `templates/verification-log-template.md` and `skills/internal/implement-feature/SKILL.md` Step 9; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/verification-log-template.md`. Change: require the exact command(s) per limb and a final-tree re-measure of any count that later tests can change. Source: F2, F15. Expected impact: every `pass` is re-runnable from its row.
- **REC-113-12 — Complete the ARC comparison vocabulary** — Target: `templates/review-template.md` (Placeholder Glossary) and `templates/commands/review.md` § Status Transition; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/review-template.md`. Change: add the "checker accepts, claim pre-Implemented" case and its token. Source: F20. Expected impact: no run improvises a comparison token.

### 5.3 Automation / Script Improvements

- **REC-113-01 — A hard implement close-out gate** — Target: `templates/commands/implement.md` § Feature Integration and `skills/internal/implement-feature/SKILL.md` Step 9, plus the SDD driver's U4 check; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/commands/implement.md`. Change: refuse the stage sentinel/PASS unless `verification.md` exists and the closure checker exits 0 on the tree to be closed. Source: F1. Expected impact: the third recurrence of this shape stops here.
- **REC-113-03 — Closure input includes RS joint-acceptance rows** — Target: `templates/verification-log-template.md` and `skills/internal/implement-feature/SKILL.md` Step 9; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/verification-log-template.md`. Change: make the in-scope Runtime Stack joint-acceptance rows a required part of the acceptance input. Source: F3. Expected impact: the checker no longer blocks on a routine omission.
- **REC-113-06 — Full-suite evidence from one run** — Target: `skills/internal/implement-feature/SKILL.md` Step 8 and the consumer rule in `shared/guidelines/single-run-evidence.md`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/internal/implement-feature/SKILL.md`. Change: commit the baseline transcript and regenerate the name list from the same run; forbid a union list beside a single-run transcript. Source: F6. Expected impact: the full-suite comparison becomes re-derivable.
- **REC-113-08 — A clause-to-writing-row task gate** — Target: `scripts/python/validate-tasks.py` and `scripts/python/pre-analyze-check.py`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/scripts/python/validate-tasks.py`. Change: every `[green:]` clause's carrying test file must be created by a writing row, and every criterion's measurement command must exist. Source: F8. Expected impact: fewer analyze rounds and repairs.
- **REC-113-11 — Stage-runner watch attribution** — Target: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` and `scripts/watch-target.sh`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/skills/external/sdd-loop-driver/scripts/stage-runner.sh`. Change: stamp `run=` into pid/heartbeat/status writes and make the window exit path host-timeout-safe. Source: F18. Expected impact: multi-line attribution works and the bounded window holds.
- **REC-113-13 — One definition of `EXCEPTION_LIMBS`** — Target: `scripts/python/script_interface_cli.py` and `scripts/python/script-interface-check.py`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/scripts/python/script_interface_cli.py`. Change: derive one tuple from the other. Source: F19. Expected impact: the next limb change lands once.

### 5.4 Workflow Improvements

- **REC-113-01** — also the driver-side close-out check (see 5.3). Source: F1.
- **REC-113-08** — the analyze-cost reduction is a workflow gate (see 5.3). Source: F8.

### 5.5 Documentation Improvements

- **REC-113-09 — SC-004 names the documented host-discovery limit** — Target: the feature's `requirements.md` SC-004 and `shared/definitions/surface-interface-definitions.md` § 7; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md`. Change: scope the claim to Spec Kit's own entry list and point at `.specify/skills.md:17`. Source: F9. Expected impact: the acceptance wording matches what the guard measures.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | REC-113-01 — hard implement close-out gate | `templates/commands/implement.md`, `implement-feature` Step 9, driver U4 | F1 |
| P1 | REC-113-02 — evidence rows name producing commands | `templates/verification-log-template.md`, implement Step 9 | F2, F15 |
| P1 | REC-113-03 — RS joint-acceptance in the closure input | `templates/verification-log-template.md`, implement Step 9 | F3 |
| P1 | REC-113-04 — one smoke record | `templates/tasks-template.md`, `templates/commands/tasks.md` | F4 |
| P1 | REC-113-05 — verdict names additive deltas | `templates/tasks-template.md`, implement evidence rule | F5 |
| P1 | REC-113-06 — single-run full-suite evidence | `implement-feature` Step 8, `single-run-evidence.md` | F6 |
| P1 | REC-113-07 — guard vs override latitude | owner page § 6, declaration contract/guard | F7 |
| P1 | REC-113-08 — clause-to-writing-row gate | `validate-tasks.py`, `pre-analyze-check.py` | F8 |
| P2 | REC-113-09 — SC-004 wording | feature requirements, owner page § 7 | F9 |
| P2 | REC-113-10 — one-source cleanup | feature artifacts, plan/requirements templates | F10–F14, F16, F17 |
| P2 | REC-113-11 — runner attribution | `stage-runner.sh`, `watch-target.sh` | F18 |
| P2 | REC-113-12 — ARC comparison case | `templates/review-template.md`, `templates/commands/review.md` | F20 |
| P2 | REC-113-13 — one `EXCEPTION_LIMBS` | `script_interface_cli.py`, `script-interface-check.py` | F19 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason (none needed).
- [x] Every finding in Section 3 has a quoted excerpt or a measured reading that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: one P0 (F1) was raised and confirmed by an independent read-only validator; the four detector P0 candidates were all downgraded or rejected on validation and are recorded with their dispositions.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.