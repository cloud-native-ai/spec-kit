# Specification-Driven Development (SDD) Process Review Report — Round 2: Pinning Methodology — 钉住方法论

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.
> **Round semantics**: this is the round-2 record after the repair loop (`repair8`) that followed round 1's `blocking-unresolved` refusal. `review.md` is kept unchanged as the round-1 dated record; every round-1 finding (F1–F5) is re-adjudicated in §3.1 with an `fixed` / `carried` / `reopened` verdict and an evidence site on the current tree.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 120 |
| Requirement Key | `120-pinning-methodology` |
| Requirement Name | Pinning Methodology（钉住方法论） |
| Related Feature | 120 Pinning Methodology（钉住方法论） |
| Repository | spec-kit |
| Repository URL | `origin` = `git@github.com:github/spec-kit.git` (the UPSTREAM; the work remotes are `gitee` = `git@gitee.com:cloud-native-ai/spec-kit.git`, `github` = `git@github.com:cloud-native-ai/spec-kit.git`, `gitlab` = `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`), but no remote contains this commit |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty — the commit is unpushed; cite absolute paths + `git show <sha>:<path>` instead of URLs |
| Branch | `120-pinning-methodology` |
| Commit SHA | `955d3fbbc7faa497a9cb3054b3177b8ebd812f26` (short: `955d3fbbc`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit` |
| Review Date | 2026-12-04 |
| Reviewer (Agent) | Qoder CLI unattended SDD line-120 review2-stage executor |
| Environment | Linux 5.10.134-15.2.al8.x86_64 · bash 4.4.20(1) · Python 3.11.11 · pytest 8.4.2 · git 2.43.5 |
| spec-kit Source Snapshot | this repository @ `955d3fbbc` (self-hosting checkout; framework sources `shared/`, `skills/`, `templates/`, `tests/`) |
| Review interval | `REVIEW_BASE=2fff18337` → `REVIEW_HEAD=955d3fbbc` (explicit; 120 changed files, 17842 insertions / 190 deletions) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 255 | `.specify/specs/120-pinning-methodology/requirements.md` | 21 FR / 8 SC / 4 STR / A-01…A-10; Flow Class `execution` |
| plan.md | 215 | `.specify/specs/120-pinning-methodology/plan.md` | 24-row Constitution Check, T-001/T-002, EP-001…EP-010, Mirror Obligations |
| research.md | 126 | `.specify/specs/120-pinning-methodology/research.md` | R-01…R-11 decisions, M-01…M-09 measurements, F-01…F-09 findings |
| data-model.md | 166 | `.specify/specs/120-pinning-methodology/data-model.md` | 8 entities / 16 invariants / 20 validation rules |
| contracts/ | 218 (6 files) | `.specify/specs/120-pinning-methodology/contracts/` | 44 clauses C-01…C-44 across six files |
| quickstart.md | 88 | `.specify/specs/120-pinning-methodology/quickstart.md` | 8 scenarios S-1…S-8 |
| feature-ref.md | 82 | `.specify/specs/120-pinning-methodology/feature-ref.md` | FR→clause and SC→evidence maps |
| tasks.md | 379 | `.specify/specs/120-pinning-methodology/tasks.md` | 35 tasks, 7 gates, 44 clauses claimed exactly once |
| verification.md | 85 | `.specify/specs/120-pinning-methodology/verification.md` | canonical `SC-NNN_status=` block (8 rows) + smoke keys + RS-004/005 joint acceptance + human view |
| checklists/requirements.md | 44 | `.specify/specs/120-pinning-methodology/checklists/requirements.md` | requirements-stage quality checklist |
| checklists/requirements-quality-2026-12-03.md | 92 | `.specify/specs/120-pinning-methodology/checklists/requirements-quality-2026-12-03.md` | dated 40-CHK requirements-quality checklist |
| test-evidence/ | 170 files | `.specify/specs/120-pinning-methodology/test-evidence/` | stage evidence: stage-status rows, frozen baselines, red-first capture, SC readings, review2 captures |
| review.md | 270 | `.specify/specs/120-pinning-methodology/review.md` | round-1 dated record (kept unchanged) |
| review2.md | this file | `.specify/specs/120-pinning-methodology/review2.md` | this round-2 report |
| code-review.md | 405 | `.specify/specs/120-pinning-methodology/code-review.md` | round-2 code-segment record (coverage receipt 120/120/0/0) |
| code-review-20261204T033141Z.md | 304 | `.specify/specs/120-pinning-methodology/code-review-20261204T033141Z.md` | the rotated round-1 code-segment record (archive) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | 2026-12-02 requirements: spec, quality checklist, glossary proposal | commit `27b23e323`; state spine § U2 requirements | none |
| 2 | 2026-12-02 clarify: Feature 120 registered `Draft`; five self-adjudications | commits `23574fdbe` / `48d8f9831`; requirements § Clarifications | none |
| 3 | 2026-12-02 plan: plan set + registry `Draft → Planned` | commits `9229bd0ca` / `954d32e26`; `test-evidence/plan-stage-status.jsonl` | none |
| 4 | 2026-12-03 tasks: 35 tasks, 44 clauses claimed once, coverage baseline frozen | commit `fdfc77cc2`; `tasks-validator.txt` | none |
| 5 | 2026-12-03 checklist: dated 40-CHK requirements-quality checklist | commit `b3cc338cf` | none |
| 6 | 2026-12-03→04 analyze gate: rounds 1–8 plus repair loops 1–7; gate cleared at round 8 (0C/0H; five certification-surface M/L items disposed into implement) | `test-evidence/analyze*-report.md`, `repair*-stage-status.jsonl`, commits through `bb6fd624e` | none within the declared gate; friction datum: eight full re-checks were needed before the gate cleared |
| 7 | 2026-12-04 implement: 35/35 tasks closed; three guard modules red-first (73/81 red); smoke 81 passed; 13 artifact commits | commits `8f8780fd9`…`16ebe37d6`; receipt `.specify/retention/closeout/20261204T025200Z-r20261202T111000Z-120a-implement.md` | **yes — round-1 F1/F2**: GATE-4 was satisfied by reading the bullet-form verification.md; the owner closure checker was never run |
| 8 | 2026-12-04 registry flip `Planned → Implemented` | commit `16ebe37d6`; `.specify/features.md` row 120; detail `**Status**: Implemented` | **yes — round-1 F4**: the flip landed without an `accept` verdict |
| 9 | 2026-12-04 records + engine settle of two prior session records | commits `cf1dffe7e`, `e2a40e737`; mixed-slice disclosure in the implement receipt | disclosed, none |
| 10 | 2026-12-04 review round 1: four segments + ARC; 84 files judged; smoke re-run 81 passed rc 0; code record `blocked`; ARC `refuse` → transition refused (`blocking-unresolved`); P0×3 / P1×1 / P2×1 (F1–F5) and REC-120-01…03 registered | commits `4c9d7ab2a`, `ce3b4da22`; `review.md`; `code-review.md` (round-1 record, now archived); `test-evidence/review-*` | review performed as prescribed; **yes — round-2 F7**: the E3 row claims `targeted-set-v1` but records an 11-path hand-derived set |
| 11 | 2026-12-04 repair8: F3 canonical carrier + checker `accept`; F2 GATE-4 carrier clause; F5 titles; F1 recorded as process deviation; F4 closed by `accept`; targeted-set-v1 mechanical run (112 files, zero NEW vs the E2 baseline) | commits `de94e8b78` / `f21a2a57c` / `ccce20eec` / `962d3a1c7` / `955d3fbbc`; `test-evidence/closure-acceptance.txt`; `test-evidence/repair8-stage-status.jsonl` | none; repair8 did not re-run review, did not merge, did not push |
| 12 | 2026-12-04 review round 2 (this run): re-adjudication of F1–F5 (all `fixed`) + full four segments + ARC on `2fff18337…955d3fbbc` | this report; `code-review.md` (round-2 record; round-1 record rotated to `code-review-20261204T033141Z.md`); `test-evidence/review2-{smoke,targeted-set,targeted-run,current-failed,stage-status}.*`; closure checker `accept` | review performed as prescribed; two new findings raised (F6 P1 / F7 P2); no fix, no merge, no push, status left at `Implemented` |

## 2. Findings Summary

> The `P0`/`P1`/`P2` family is owned by `skills/internal/review-sdd-process/SKILL.md` § Severity Vocabulary; the definitions below are the report template's own table. The round-1 findings F1–F5 are closed and are re-adjudicated in §3.1 — they are **not** counted here. The code segment's findings use the **six-level** family owned by `skills/internal/code-review/SKILL.md`, live in `code-review.md`, and are NOT counted here — no conversion, mapping or merged score exists between the two families.

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 1 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 1 |
| Workflow | 1 |
| Documentation | 0 |

**P0 validation status**: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied. This round re-adjudicates round 1's P0s (all `fixed`, §3.1) rather than raising new claims about them. The same-author detection gate did **not** fire — every reviewed artifact predates this session and was produced by prior stage executors; the repair-loop artifacts were produced by the repair8 session, not this one.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2fff18337a440182aca049c3e861d7b4ef8e0a09` | the resolved diff base (`git-delta-review.sh base`, `base_source=explicit`) |
| Head commit | `955d3fbbc7faa497a9cb3054b3177b8ebd812f26` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code segment reported |
| Renderer mode | `renderer: text` | the code record's header marker |
| Changed / judged / skipped / gap files | 120 / 120 / 0 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | `pass` | zero `blocking` entries; one `important` answered below |
| Gate verdict | `allow` | `report --summary --file` returned `gate=allow` (exit 0) with the standing rule "1 `important` — answer each before merge" |
| Reason, when one applies | none | mandatory only for `not-applicable` / `not-evaluated` |
| Uncommitted scope | While the segment ran, 7 working-tree paths were outside the committed delta and are disclosed, never concluded over: the two pre-existing dirty paths `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt`, `.specify/trigger/index.json`, plus this stage's five untracked evidence files `test-evidence/review2-smoke.txt`, `review2-targeted-set.txt`, `review2-targeted-run.txt`, `review2-current-failed.txt`, `review2-stage-status.jsonl`; the same sentence lives in `code-review.md` | disclosed |
| Record | `.specify/specs/120-pinning-methodology/code-review.md` | written (`triage=run`, 120 changed files) |
| Archive | `.specify/specs/120-pinning-methodology/code-review-20261204T033141Z.md` | the rotated round-1 record |

The record carries one `important` entry (`tests/contract/test_pinning_distribution.py:223`: the framework-map row bodies' pointers are not resolution-asserted against contract C-40). **Answer**: agree — the item is valid under C-40's literal scope; it is non-blocking; the fix is deferred to a follow-up touch of the module (this review is read-only on the implementation). Interim risk is bounded: the three row paths resolve at this head (checked), so the missing assertion affects future detection of a dead row pointer, not the present state. The findings themselves live in `code-review.md` and are read there.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `requirements.md`, `plan.md`, `tasks.md`, `contracts/` (6 files), `data-model.md`, `quickstart.md`, `verification.md`, `research.md`, `feature-ref.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-03.md`, `test-evidence/` | derived from the standard spec stage plus `plan.md` § Project Structure |
| Coverage line | 12 / 12 | present members / expected members |
| Missing members | none | — |
| Segment verdict | `pass` | every expected member exists and carries the sections its template requires; the round-1 artifact defects (F3 / F5) are re-adjudicated `fixed` in §3.1 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| — | — | — | — | none — this segment raises no new finding in round 2; §3.1 carries the closed round-1 items |

Dimension readings on the current tree (deterministic): 21 FR definition lines, 8 SC with `Path` markers (4 `final` / 4 `supporting`), 4 `STR-` rows, 44 clause definitions across the six contracts, 35 `[X]` task rows with zero open/deferred, 8 `SC-NNN_status=` rows, 2 `RS-NNN_joint_acceptance=` rows, zero duplicated `[green:]` claims, and `account-clause-coverage.py` reports `status: ok` with 0 uncovered items beyond the frozen baseline (785 baseline-internal, 0 blocking). Internal consistency holds between requirements' `Path` markers, `verification.md`'s status block, and the guards' claims; the checklists' titles now use the canonical feature name on line 1 of both files.

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2fff18337a440182aca049c3e861d7b4ef8e0a09` | the resolved diff base |
| Head commit | `955d3fbbc7faa497a9cb3054b3177b8ebd812f26` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code skill's `git-delta-review.sh` reported |
| Smoke command | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q` | recorded verbatim; re-run by this segment at `955d3fbbc` |
| Smoke exit code | 0 | the integer the command returned (81 passed) |
| Smoke evidence path | `.specify/specs/120-pinning-methodology/test-evidence/review2-smoke.txt` | exists and is non-empty |
| Scope and regression verdict | The delta's executable content is exactly the tasks' declared surfaces: three pinning guard modules + one fresh-init integration module + the touched existing guard's section-count literals; repair8's commits change carriers (verification.md / tasks.md / checklists) only, no source or test file. Independent re-measurements at this head: mechanical targeted-set-v1 run of 112 files — 39 failed / 1788 passed / 1 skipped, every failing name present in the E2 baseline (`LC_ALL=C comm -13` empty, zero NEW failures); mirrors `sync-mirrors.py --check --only shared --only templates --only skills/external` rc 0 with all eight touched pairs `cmp`-identical; `regen-command-copies.py --check` rc 0; `skill-shape.py` on the touched `SKILL.md` exit 0; section counts 42/43 with exactly one `## Pinning (钉住)` per side; the 109 containment diff (current minus the one pointer line == baseline) empty; container audit delta 0 on all seven frozen lists (guard green in the targeted run). | the segment's own reading |
| Segment verdict | `pass` | no correctness, scope or regression finding open; round-1 F4 re-adjudicated `fixed` in §3.1 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | none — no new implementation finding in round 2 |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | the bound feature detail's claim / registry row (`claimed_status_source: .specify/features.md`), copied |
| `final_path` record, copied verbatim (7/7) | pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/120-pinning-methodology --json` at this head, never recomputed here (checker `verdict: accept`, `completion_conditions` all true, `tasks.closed 35 / open 0`, `smoke.present true / records 1`) |
| Comparison verdict | `agree` | the checker's `accept` agrees with the `Implemented` claim |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

**Status transition `Implemented → Ready for Review`: PERMITTED.** The four conjunctive conditions owned by `templates/feature-details-template.md` § Canonical Status State Machine:
(a) every deferred `[~]` task is resolved or waived — **holds** (35 `[X]`, zero `[~]`);
(b) review evidence produced — **holds** (this file and the round-2 `code-review.md`);
(c) the current code-segment record contains no `blocking` entry — **holds** (0 blocking; gate `allow`; the single `important` is answered in §2.1);
(d) no `final`-path criterion sits in `blocked`/`deferred`/`fail` without a waiver — **holds** (final-path pass 4/4; supporting criteria pass 4/4; zero unknown).
Per this stage's assignment the claimed status is **left unchanged at `Implemented`** — the review judges the transition, it does not flip the status; the flow advances it after release.

## 3. Findings (Problems & Improvement Targets)

### 3.1 Round-1 re-adjudication (closed set F1–F5)

| ID | Round-1 severity | Verdict | Evidence site on the current tree |
|----|------------------|---------|-----------------------------------|
| F1 | P0 | **fixed** | `verification.md:25–62` (canonical carrier), `tasks.md:33` (GATE-4 names the checker), `test-evidence/closure-acceptance.txt` (frozen `accept` ×3 runs), and the live checker at this head returning `verdict: accept` (`final_path` pass 4 / unknown 0). The historical bypass itself is recorded as a process deviation in `.specify/features/120-pinning-methodology.md` § Latest Review (repair8 entry) and the state spine; no historical commit was rewritten. The instance-side fix is complete; the mechanism-side proposal REC-120-01 remains open by design. |
| F2 | P1 | **fixed** | `tasks.md:33` — the GATE-4 row now reads "均有 `SC-NNN_status=pass` 行（记录载体，不得只在 bullet 中内嵌）" and names the owner checker command `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/120-pinning-methodology` with `verdict=accept（exit 0）` as the closing condition; `validate-tasks.py` re-run at this head exits 0 with 0 errors and the same 3 pre-adjudicated `green-cross-phase` warnings. |
| F3 | P0 | **fixed** | `verification.md:25–31` (SC-001…SC-008 each a standalone `SC-NNN_status=pass` row with `value`/`note`), `:57–59` (three line-anchored smoke keys, no leading environment assignment), `:61–62` (`RS-004_joint_acceptance=pass` / `RS-005_joint_acceptance=pass`); `grep -cE '^SC-[0-9]{3}_status='` = 8; the checker's `smoke.records` = 1 and `status_row_per_criterion` = true. The human view below the block is rendered from it and agrees. |
| F4 | P0 | **fixed** | `.specify/features.md:125` (row 120, `Implemented`) and `.specify/features/120-pinning-methodology.md:6` (`**Status**: Implemented`) are now backed by the checker's `accept` at this head; both carriers were left untouched by the repair (a refusal is not a downgrade, and an `accept` is not an upgrade — the claim is simply now supported). |
| F5 | P2 | **fixed** | `checklists/requirements-quality-2026-12-03.md:1` and `checklists/requirements.md:1` both read `钉住方法论（钉住 × 提示遵从度评价统一）` — the canonical name used by the requirements and the feature detail; the diff for each file is exactly the title line. |

### F6 — The framework's own test-budget audit cannot see this line's E3 stage-status evidence

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py` lines 41, 317–318 and 334–340 (mirror echo at `.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py` / framework source `skills/external/sdd-loop-driver/scripts/audit-test-budget.py`); evidence files under `.specify/specs/120-pinning-methodology/test-evidence/`
- **Evidence** (verbatim excerpt):

  ```
  E3_STAGES = ("clarify", "plan", "tasks", "checklist", "analyze", "review")   # line 41
          stage = path.stem                                                    # line 317
          if stage not in E3_STAGES:                                           # line 318
  def stage_status_complete(row):                                              # line 334
      ...
      if status == "ran":                                                      # line 340
  ```

  Live run at this head (`python3 .specify/skills/sdd-loop-driver/scripts/audit-test-budget.py --spine .specify/state/120-pinning-methodology.md --spec-dir .specify/specs/120-pinning-methodology`):

  ```
  slots=baseline:1 closure:0 reruns=0 exceptions=0 unknown=6 environment_failures=0
  stages=6 complete=0
  status=fail
  reason=clarify: stage evidence file missing; counted in the completeness denominator (unknown)
  ... (the same line for plan / tasks / checklist / analyze / review)
  ```

  while six stage-status files exist in that directory (`plan-stage-status.jsonl`, `analyze8-stage-status.jsonl`, `review-stage-status.jsonl`, `repair8-stage-status.jsonl`, …), each carrying `row_type=stage-status` with `status=executed-pytest`. The loader keys on the **stem** and only matches `<stage>.jsonl`; the completeness predicate only accepts `status=ran` (plus the three special states).
- **Why it's a problem**: the closure audit's stage-completeness denominator (`stages=N complete=N`) reads zero for a line whose evidence is present, so the two-slot budget's own accounting reports `unknown` for every stage. Two conventions coexist in the repo — older lines use `<stage>.jsonl` + `status=ran` (067/068/070/071/072/074), newer lines use `<stage>-stage-status.jsonl` + `executed-pytest` (this line, 102) — and the audit only reads the older one. This is the same family as open REC-071-04 ("a store with no reader silently accumulates holes"), but not a duplicate: there the file had no reader at all; here the reader exists and its keying disagrees with the emitted convention.
- **Proposed fix**: make `load_evidence` accept both naming forms (glob `<stage>.jsonl` and `<stage>-stage-status.jsonl`, or any `*.jsonl` whose rows carry a matching `stage`), and let `stage_status_complete` treat the run-status token set as closed-but-multi-valued (`ran` / `executed-pytest`); add a unit test pair that pins both accepted forms. Alternatively standardize the stage prompts on one form — but two conventions already ship, so the reader-side repair is the smaller change. Recorded as REC-120-04.

### F7 — The round-1 review stage recorded `targeted-set-v1` but substituted a hand-derived test set

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/120-pinning-methodology/test-evidence/review-stage-status.jsonl` line 1 (`selection_basis` prose; `selected_paths` 11 entries) versus `.specify/specs/120-pinning-methodology/test-evidence/review2-targeted-set.txt` (the mechanical program's output, 112 paths)
- **Evidence** (verbatim excerpt):

  ```
  "selection_basis": "targeted-set-v1 (stage_base=2fff18337): the review range's delivered executable surface is the three guard modules (tests/contract/test_pinning_owner_page.py, tests/contract/test_pinning_distribution.py, tests/integration/test_pinning_fresh_init.py) plus the touched existing guards (test_fast_fail_discipline.py, test_instructions_section_propagation.py, test_mirror_parity_suite.py) and the 109 contract suites + init test; ..."
  selected: 11
  ```

  The fixed program `targeted-set-v1` on the same `stage_base=2fff18337` yields **112** test paths (this round's transcript is byte-identical to repair8's independently produced selection): steps (a)/(b)/(c) map every changed path across the registry, instructions, register, `shared/`, `skills/`, `templates/` trees to their guarding tests.
- **Why it's a problem**: TB-05 fixes the selection program precisely so a stage cannot narrow its test set by judgement, and requires the program's output to be recorded verbatim in `selected_paths[]`. A `selection_basis` that names the program while the recorded set is a hand reading makes the E3 row attest to a method it did not run. The outcome was benign here — repair8 immediately ran the mechanical set (39 pre-existing failures, zero new) — but the defect class is exactly the impression-based selection the rule forbids, and no stage-level check would catch it because both shapes satisfy the field set. Related to open REC-084-12 (targeted runs must leave capture evidence), but distinct: here the capture exists; the program's selection output does not.
- **Proposed fix**: the review dispatch/genre text requires the selector's transcript (or its hash) as part of the E3 evidence and disqualifies a `selection_basis` that is not the program's output; the mechanical command with its stage_base becomes a mandatory field. Recorded as REC-120-05.

## 4. What Worked — Preserve (Brief)

- The repair loop closed every blocking finding with reproducible machine evidence, not prose: the closure checker's `accept` is frozen three ways (`closure-acceptance.txt`) and re-runs stably at this head.
- The canonical carrier is now single: the human bullet view is explicitly rendered from the key=value block, and the checker reads the block and nothing else.
- The mechanical selection is genuinely reproducible: two independent stages (`repair8`, `review2`) produced byte-identical 112-path sets from the same `stage_base`.
- The refusal machinery worked as designed: round 1 refused an unsupported claim, left the status untouched, and forced a repair that a self-assessment could not have substituted for.
- The E3 discipline held under load: full capture, name-level baseline comparison (`comm -13`), and the E2 baseline respected instead of a second full suite.

## 5. spec-kit / SDD Improvement Recommendations

### 5.2 Command Prompt Improvements

- **REC-120-05 — The review dispatch demands the selector transcript, not a prose basis** — Target: `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § 中间阶段与 review block (absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/sdd-loop-driver/references/stage-prompts.md`), with the algorithm echo at `references/efficiency-model.md` § 2.3. Change: add the mandatory evidence field — the fixed program's command line with `stage_base` plus its transcript (or a hash of it) — and make a `selection_basis` that is not the program's output a rejected E3 row. Source: F7. Expected impact: the class "claims targeted-set-v1, ran a hand list" becomes detectable at row review instead of relying on a later stage's honesty.

### 5.3 Automation / Script Improvements

- **REC-120-04 — The test-budget audit reads the stage-status convention it actually receives** — Target: `skills/external/sdd-loop-driver/scripts/audit-test-budget.py` (`load_evidence` / `stage_status_complete`; absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py`). Change: accept both file-name forms in use (`<stage>.jsonl` and `<stage>-stage-status.jsonl`, or resolve a file by its rows' `stage` field) and accept the run-status token set actually emitted (`ran` / `executed-pytest`); pin both forms with a unit test. Source: F6. Expected impact: `stages=N complete=N` becomes a real reading for every line instead of `unknown` for the ones using the newer convention; pays down the REC-071-04 family (a store whose reader cannot read it).

### 5.4 Status of round-1 recommendations

REC-120-01 / REC-120-02 / REC-120-03 remain **open** as mechanism-side proposals (they target `templates/tasks-template.md`, `skills/internal/implement-feature/SKILL.md`, `skills/internal/create-checklist/SKILL.md` and a new seeding script — none was implemented). Their instance-side mitigations landed in repair8 (GATE-4 carrier + checker command, canonical verification carrier, canonical checklist titles), so this round does not re-raise them.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-120-04 — the test-budget audit reads the stage-status convention it actually receives | `skills/external/sdd-loop-driver/scripts/audit-test-budget.py` | F6 |
| P2 | REC-120-05 — the review dispatch demands the selector transcript | `skills/external/sdd-loop-driver/references/stage-prompts.md` § 中间阶段与 review block; `references/efficiency-model.md` § 2.3 | F7 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied (§2).

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.