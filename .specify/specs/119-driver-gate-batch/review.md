<!--
  Self-contained process review report for spec-kit framework maintainers.
  Produced by /speckit.review round 2 (four segments in the fixed order process → artifact → implementation → code, plus the Acceptance Reality Check).
  Round 1's report is archived in this directory as review-20261207T112058Z.md (rotation rule: shared/workflow/acceptance-hardening.md § Review Composition § Records and rotation).
-->

# Specification-Driven Development (SDD) Process Review Report: Driver Gate Batch — 驱动门批 (round 2)

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits narrative summaries of artifact contents.
> **This round's question**: round 1 raised one artifact P0 (A1) and two implementation findings (I1, I2) and withheld the status flip. Round 2 re-judges the same line over the extended interval and decides whether the repair is real.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 119 |
| Requirement Key | `119-driver-gate-batch` |
| Requirement Name | Driver Gate Batch — 驱动门批（条款形态、TDD 切段、验证器判死、预算序列、复发计数） |
| Related Feature | 119 Driver Gate Batch（驱动门批） |
| Repository | `spec-kit` (worktree directory basename `119-driver-gate-batch`) |
| Repository URL | `git@github.com:cloud-native-ai/spec-kit.git` (`github` remote); `origin` is the upstream `git@github.com:github/spec-kit.git` and does **not** hold these commits |
| Reachability of COMMIT_SHA | UNRESOLVABLE: the commit is unpushed, so no URL citation resolves. Cite absolute paths plus `git show <sha>:<path>` instead. All remotes are SSH-only, so `blob/` URLs could not be rendered even if the commit were pushed. |
| Branch | `119-driver-gate-batch` |
| Commit SHA | `be7a4177c3d221ffd65158d80fefa52ae9a86715` (short: `be7a4177c`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/119-driver-gate-batch` |
| Review Date | 2026-12-07 |
| Reviewer (Agent) | Qoder (unattended SDD loop driver, review stage, round 2) |
| Environment | Linux 5.10.134-15.2.al8.x86_64; GNU bash 4.4.20; CPython 3.11.11; pytest 8.4.2 with xdist |
| spec-kit Source Snapshot | this repository @ `be7a4177c`; `pyproject.toml` `version = "0.0.22"` |
| Round-1 record | `.specify/specs/119-driver-gate-batch/review-20261207T112058Z.md` (archived by this run) |
| Round-1 code record | `.specify/specs/119-driver-gate-batch/code-review-20261207T111254Z.md` (archived by this run) |

**Reviewed interval.** `base=cc909e99c24a176bb4a3fcb8b890bcad5983839d` → `head=be7a4177c3d221ffd65158d80fefa52ae9a86715`, 13 commits, 92 files. Reproduce with `git log --oneline cc909e99c..be7a4177c` and `git diff cc909e99c..be7a4177c`. The interval is round 1's interval (`cc909e99c..a5a1a03ea`) plus five commits: `271683c9a` (round-1 review), `fe4226801` (I1 revert), `f4d1ce0ff` (round-1 wrap-up records), `371143087` (the repair), `be7a4177c` (repair6 records).

**The code delta is byte-identical to round 1's judged delta.** `git diff --name-only a5a1a03ea..be7a4177c -- '*.py' 'scripts/' 'skills/' 'shared/' 'src/' 'templates/'` prints nothing: the five added commits touch record-class files only. The code segment's judgment object is therefore unchanged, which is why this round re-read and re-recorded round 1's twelve code findings rather than discovering new ones.

### Artifact Inventory

| Artifact | Absolute Path | One-line Summary |
|----------|---------------|------------------|
| requirements.md | `…/.specify/specs/119-driver-gate-batch/requirements.md` | 22 FR / 8 SC / 5 user stories / 4 shared strings / 16 edge cases / 9 adjudicated assumptions |
| plan.md | `…/plan.md` | 24-row Constitution Check, 2 decision tensions, 7 execution premises, 6 contracts, mirror obligations |
| tasks.md | `…/tasks.md` | 36 tasks in 7 phases, 58/58 clause partition, DoD + 6 completion gates |
| data-model.md | `…/data-model.md` | 5 entities (E-1…E-5) + 10 invariants |
| quickstart.md | `…/quickstart.md` | 10 prose scenarios |
| feature-ref.md | `…/feature-ref.md` | FR → clause map, SC → evidence map, mirror pointer |
| verification.md | `…/verification.md` | 8 SC status rows, smoke triple, 8 sha256-bound evidence records, round-1 repair notes |
| contracts/ (6 files) | `…/contracts/` | C-101…C-608 across six clause families |
| checklists/ (2 files) | `…/checklists/` | 17-item answered requirements checklist; 37-item unanswered driver-gates checklist |
| test-evidence/ | `…/test-evidence/` | stage readings, analyze reports, repair records, implement evidence, containment records, round-1 and round-2 review evidence |
| notes/ (4 files) | `…/notes/` | pre-change measurements, red-first evidence, quickstart walk, full-suite baseline log |

## 1. Process Execution Timeline

Rows 1–20 are round 1's timeline, unchanged and carried by reference (`review-20261207T112058Z.md` § 1). Rows 21–27 are this round's subject.

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 21 | Round-1 review dispatched over `cc909e99c..a5a1a03ea`; four segments + ARC; one artifact P0 (A1), two implementation findings (I1, I2), eight artifact P1s | `271683c9a`; `review-20261207T112058Z.md` | the flip was withheld with a recorded reason (a confirmed P0 routed into a repair loop) |
| 22 | I1 repaired by reverting the two external run-determination records | `fe4226801`; `git diff a5a1a03ea^ HEAD -- <the two files>` is empty | none |
| 23 | Round-1 wrap-up records: run determination ×4, exec-quant, feedback ×4, close-out receipt | `f4d1ce0ff` | none |
| 24 | Repair: A1 rewrite, I2 labelling, artifact P1 repairs, three logs force-added past `.gitignore:40` | `371143087` | the repair closed A6's headline and left A6's second half open, undisclosed (R2-F5); one round emitted two contradictory finding-id maps (R2-F4) |
| 25 | Repair wrap-up records: run determination, exec-quant, one feedback entry, close-out receipt | `be7a4177c` | the determination's artifact axis reads `not_evaluated (no_baseline)` — honest, and this round's finding R2-F1 shows the same honesty was missing from round 1's code-segment verdict |
| 26 | **Round-2 review** dispatched over `cc909e99c..be7a4177c` | this file | none |
| 27 | **E3 stage-status rows still absent for five completed stages** | `audit-test-budget.py --spine <spine> --spec-dir …` → `stages=6 complete=1 … status=fail` | unchanged from round 1 (F24); this stage cannot write another stage's evidence, so it is reported, not repaired |

## 2. Findings Summary

Counts below are the **process segment's** findings (§3). The artifact and implementation segments carry their own rows in §2.2 and §2.3 and are never merged into these counts; the code segment uses its own six-level family and appears only in §2.1.

| Severity | Count | Definition |
|----------|------:|----------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 10 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 8 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 2 |
| Command Prompt | 0 |
| Automation / Scripts | 4 |
| Workflow | 8 |
| Documentation | 4 |

**Round-1 process findings F1–F24: status.** Round 1's F1–F24 point at spec-kit source — `templates/`, `commands/`, `scripts/`, `shared/`, `skills/` — and the repair round changed **none** of those surfaces (`git diff --name-only a5a1a03ea..be7a4177c` over those roots is empty). They therefore remain **open and unchanged**, and this round does not re-litigate them. Six carry a round-2 consequence, each re-measured against the repository rather than restated:

| Round-1 id | Round-2 status | Basis re-derived this round |
|-----------|-----------------|------------------------------|
| F1 | still-open, extended | TB-05 (a) unchanged; the same instability now shows across two rounds of **one** stage — 258 files at round 1, 314 at round 2 on the same `stage_base` (R2-F15). |
| F7 | still-open, **worsened** | `run-determination.py` settlement unchanged; the I1 revert returned two records to `settled_at: null`, so the unsettled backlog is larger than round 1 measured (R2-F8). |
| F12 | still-open, **re-instantiated** | `verification.md:10` now reads `post_change_commit=f4d1ce0ff` while this round's interval head is `be7a4177c`; the repair's own note defers to F12 rather than fixing the field (R2-F18). |
| F16 | still-open, **re-instantiated** | the repair added a **fourth** incompatible evidence-file form — `test-evidence/implement-us1-full-capture.txt:1-4` opens with four `# capture:` lines, unlike the `# run: / # at: / # exit:` form the stage prompts declare. |
| F17 | still-open, **re-instantiated** | the repair round's own feedback entry `.specify/feedback/20261207T105759Z-speckit-review.md` is hard-truncated at 200 chars and ends mid-phrase. |
| F20, F24 | still-open, **re-measured** | the audit at HEAD still prints three summary lines while `efficiency-model.md` declares two, and still reports `unknown:5` / `stages=6 complete=1` / `status=fail`. `E3_STAGES` does not include `repair`, so the repair round owed no row. |

The remaining eighteen round-1 process findings are `still-open` on the same basis (their named surfaces are untouched by the interval). `U1` is unchanged; `U2` is superseded in effect — the fact it rejected was accepted as implementation finding I1 and repaired by `fe4226801`, so the archived round-1 report now carries a rejected P0 candidate and an accepted P1 finding over one fact.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` | the resolved diff base |
| Head commit | `be7a4177c3d221ffd65158d80fefa52ae9a86715` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | `git-delta-review.sh base --spec <dir> --since cc909e99c --head be7a4177c --json` |
| Renderer mode | `text` | the code record's header marker (`renderer: text`) |
| Triage | `run` | `git-delta-review.sh triage` — basis: code path in the committed delta (12 paths) |
| Changed / judged / skipped / gap files | 92 / 10 / 82 / 0 | copied field by field from the record's coverage receipt block |
| Lines added / deleted (measured over the non-skipped paths) | 1732 / 5 | the receipt block; identical to round 1, which is the arithmetic form of "the code delta is unchanged" |
| **Segment verdict** | **`not-evaluated`** | `git-delta-review.sh receipt` → `verdict=not-evaluated`, because `skipped_files=82 > 0` (C-37: 跳过不计覆盖信用). See R2-F1 and R2-F2. |
| Gate verdict | `allow` | `git-delta-review.sh report --summary --file <record>` — `blocking_entries=0`, `gate=allow`, exit 0 |
| Reason, when one applies | `skipped_files=82 > 0` ⇒ the segment verdict cannot be `pass` | the receipt's own derivation |
| Uncommitted scope | `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` is modified in the working tree and lies outside `base..head`; this code segment issues no verdict over it. | disclosed, never concluded over; the same sentence lives in `code-review.md` |
| Record | `.specify/specs/119-driver-gate-batch/code-review.md` | written because the triage value is `run` |
| Archive | `.specify/specs/119-driver-gate-batch/code-review-20261207T111254Z.md` | round 1's record, rotated by `start` |

**Findings: 0 `blocking`, 3 `important`, 8 `suggestion`, 0 `nitpick`, 0 `question`, 1 `praise`.** They live in `code-review.md` and are read there. The three `important` items are answered in that record's `## 对 important 意见的逐条回应（收敛要求）` table; each answer is **confirmed-standing, not repaired this round**, and each names why (this round's write surface is read-only over implementation and artifacts).

**Round-1 correction carried by this slot.** Round 1's `### 2.1` recorded `Segment verdict | pass`. That value was never produced by the program: recomputing round 1's own receipt with the same skip set (`--since cc909e99c --head a5a1a03ea`) yields `changed_files=67 judged_files=10 skipped_files=57 gap_files=0 blocking_entries=0 verdict=not-evaluated`. The record's delimited block carries neither `verdict=` nor `blocking_entries=`, so the report had no in-record source for the verdict it printed (R2-F1).

Client capture did not run: this repository is the framework hat (`capture: skipped hat=framework basis=root owns framework source directories (templates/skills/shared/scripts/src/specify_cli); owner=.specify/shared/definitions/dogfooding-definitions.md § 2.1; triage=run`), so no state token from the five-value capture set applies.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `requirements.md`, `plan.md`, `tasks.md`, `contracts/`, `data-model.md`, `quickstart.md`, `verification.md`, `feature-ref.md`, `checklists/`, `test-evidence/` | the union of the standard spec-stage set and `plan.md` § Project Structure (lines 90–101), which additionally declares `feature-ref.md`, `checklists/` and `test-evidence/` |
| Coverage line | 10 / 10 | present members / expected members |
| Missing members | none | every expected member is on disk |
| Segment verdict | `pass` | no P0 and full coverage; **two P1 findings and eight P2 findings remain open** — `pass` here means "the segment can answer its own question", not "no findings" |

| Member | Verdict |
|--------|---------|
| `requirements.md` | present; no finding |
| `plan.md` | present; A12 (open, unchanged) |
| `tasks.md` | present; A2 (repaired), A4 (repaired), A13 (open, unchanged) |
| `contracts/` | present; A11 (open, unchanged) |
| `data-model.md` | present; no finding |
| `quickstart.md` | present; no finding |
| `verification.md` | present; A5 (repaired), A8 (repaired), A9 (repaired), R2-A1 (open), R2-A3 (open), R2-A5 (open), R2-A6 (open), R2-A7 (open) |
| `feature-ref.md` | present; no finding |
| `checklists/` | present; no finding (the unanswered-items problem is a process finding, F3) |
| `test-evidence/` | present; A3 (repaired), A6 (one fifth repaired — R2-A2 and R2-F6 open), A7 (repaired), A10 (open, unchanged) |

**Round-1 finding dispositions, verified one by one.** Each row below was re-derived from the repository, not read from the repair's own notes.

| Round-1 id | Round-1 subject | Round-2 disposition | Verification performed |
|-----------|-----------------|---------------------|------------------------|
| **A1** (P0) | `notes/red-first-evidence.md` asserted every red run preceded its implementation and that the pasted output was the runner's own tail with the runner's exit status | **repaired — no P0** | An independent fresh-context validator re-derived every assertion; this round re-derived the five commit rows, both withdrawn timestamps, the filtered-block claim, and the 34/16/50 partition (0 missing ids; 13+13+7+7+6+4 defs; all 16 green names map 1:1 onto the prose). Residual defects R2-A1 / R2-A3 / R2-A4 below. |
| **A2** (P1) | GATE-1 declares a whole-tree property whose recorded reading is a 14-file / 180-test run, and its literal command omitted `--full` | **repaired** | `tasks.md:27` now carries `--full` in the check command and a scope disclosure naming the local subset; `tasks.md:18` (DoD-2) discloses the same. The whole-tree property itself remains **unverified** and is correctly deferred to the closure slot. |
| **A3** (P1) | `containment-review.txt` attributed a `"27 A"` quotation to Reviewer A that appears nowhere in Reviewer A's section | **repaired** | Reviewer A's section records leg (c) without a count; Reviewer B records 28 additions + 1 `M`. The reconciliation withdraws the attribution and states the verified `28 A + 1 M` at `b71f23d20` (recomputed: `git diff --name-status 1d6a6a8e9..b71f23d20 -- tests/` → 28 A, 1 M) plus the staleness of `containment-diff.txt` (144 rows / 27 A + 1 M at `46abf9463`; 176 rows at `f4d1ce0ff`). |
| **A4** (P1) | `tasks.md` `Related Feature` recorded status `Planned` while the registry read `Implemented` | **repaired** | `tasks.md:5` now reads `Implemented`; `.specify/features.md` row 119 reads `Implemented`. |
| **A5** (P1) | three `SC-NNN_value` rows quoted per-file pass counts that exist only in the unbound `notes/quickstart-run.md` | **repaired** | SC-004 / SC-005 / SC-006 now quote the bound gate-set readings, and each `SC-NNN_note` withdraws the per-file count. The quoted readings verify against the bound files: `68 passed in 9.37s` (implement-us4.txt), `1 failed, 15 passed in 6.30s` (implement-us5.txt), `32 passed in 6.29s` + `1 passed, 32 deselected in 17.31s` (implement-us3.txt). |
| **A6** (P1) | `implement-us1.txt` is a trimmed excerpt with no session header, summary line or exit status; `implement-us5.txt:55-61` appends an author-written disclosure block into the artifact `evidence_sha256` binds | **one fifth repaired — see R2-A2 and R2-F6** | First half: `implement-us1-full-capture.txt` exists, its sha256 matches the value `verification.md` quotes (`c6f4e56a…2f1d3c`), it records `exit_status=0` and `31 passed in 6.54s`. **But round 1 named five gate readings and only one received a capture**: `grep -i excerpt` over `test-evidence/*.txt` and `verification.md` matches only `implement-us1.txt`, so `implement-us2/us3/us4/us5.txt` carry no excerpt label anywhere in the tree. Second half: **not repaired and not disclosed** — `implement-us5.txt:55-61` still carries the `# NOTE (disclosure, …)` block and is still bound at `verification.md:79-80`. |
| **A7** (P1) | `notes/baseline-full-suite.log` is untracked because `.gitignore:40` (`*.log`) ignores it | **repaired** | `git ls-files` lists `notes/baseline-full-suite.log`, `test-evidence/review-targeted-run.log` and `test-evidence/review-smoke-rerun.log`; `git check-ignore` on a fresh `*.log` path still reports `.gitignore:40`, so the three were force-added rather than un-ignored. |
| **A8** (P1) | `post_change_commit=b71f23d20` is two commits behind the judged interval and excludes the commit landing `verification.md` | **repaired in substance; descriptor overstates — see R2-A4** | `verification.md:10` now reads `f4d1ce0ff`, which postdates `e1d3e8368` and `a5a1a03ea`, so the field no longer excludes the commits that land the artifacts it describes. |
| **A9** (P1) | the Notes explained the absence of `verifier-dispatch` rows by asserting the `driver-u4` / `host-no-subagent` path | **repaired** | `verification.md` § Notes now records the real path — two fresh-context read-only reviewers dispatched on `b71f23d20` (T034 / C-608) — and records the absence of the row as an **undecided gap**. |
| **A10** (P2) | `containment-diff.txt` is the one SC-008 evidence file with no `evidence_sha256` row and its capture is not reproducible from the commit that ships it | **open, unchanged** | `verification.md` carries 8 `evidence_sha256` rows; none names `containment-diff.txt`. The repair discloses the staleness in `containment-review.txt` but adds no binding. |
| **A11** (P2) | `contracts/verifier-dispatch-death.contract.md` — C-313's body sits out of id order and has no row in the 可追溯性 table | **open, unchanged** | C-313 is at line 18, between C-309 (line 26 region) and C-310/C-311/C-312; the 可追溯性 table's rows are C-301/302/303, C-304/305/306, C-307, C-308, C-309/310, C-311, C-312 — no C-313 row. |
| **A12** (P2) | `plan.md` § Project Structure under-declares the spec directory | **open, and the gap grew** | The declared tree still omits `notes/`, `baseline-failed.txt`, `coverage-baseline.txt`, `final-failed.txt`; the repair added `notes/baseline-full-suite.log` and `test-evidence/implement-us1-full-capture.txt`, and this round added `code-review-20261207T111254Z.md`, `review-20261207T112058Z.md` and the `review2-*` evidence — none declared. |
| **A13** (P2) | the interpreter/probe verdict is recorded in free prose with no `## Environment Prerequisites` section | **open, unchanged** | `tasks.md:11` still carries the probe verdict in the `**Test entry (only)**` prose; no `## Environment Prerequisites` section and no `(see § Environment Prerequisites)` pointer. |
| **A14** (P2) | `notes/quickstart-run.md` rows 3 and 4 report the identical duration to the centisecond and the file has no evidence binding | **open, unchanged** | Row 3 reads `3 passed in 6.55s`, row 4 reads `1 passed in 6.55s`; no `evidence_sha256` row names the file. |
| **I1** (implementation) | the wrap-up settlement rewrote two already-committed per-entry records belonging to features 108 and 110 | **repaired** | `git diff --stat a5a1a03ea^ HEAD -- <the two files>` is empty — zero net difference against the pre-amendment bytes. |
| **I2** (implementation) | the delta writes a 180-test targeted reading into the closure slot's canonical name file with no label and no round-suffixed sibling | **repaired** | `efficiency-model.md` §2.1 requires the round-less `final-failed.txt` to be marked as an old reading when it retains an earlier round's reading. `tasks.md:27` and `verification.md` (SC-007_note + § Notes) now label it "a local-subset reading, not a closure-slot reading" and state that no round-suffixed sibling exists because the closure slot has not been run. The label is stronger than the rule requires — it disclaims closure status rather than pointing at a round file, because no closure reading exists yet on this line. |

**New artifact findings raised by this round.** The template's §2.2 table has no finding-id column (R2-F3), so this round writes the ids inline as the first token of each finding cell; they are stable for this report and are what §3's cross-references resolve against.

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md` | 39 | none | **R2-A1** — The corrected record asserts "**T005 / T013 / T017 / T022 / T028 mandate `command/output/exit`**". Only T005 carries that mandate: `grep -n 'command/output/exit' tasks.md` returns exactly one hit, `tasks.md:100`. T013 (`tasks.md:119`), T017 (`:134`), T022 (`:150`) and T028 (`:167`) say only "Run it red and record in `notes/red-first-evidence.md`", and FR-022 mandates only "run via `scripts/bash/run-tests.sh` and compare at name level". The same sentence is restated at `verification.md:151-153`. The claim overstates the unmet obligation for four of five tasks; it errs conservatively (it never manufactures evidence) and contradicts neither the commit graph nor any capture, so it is P1 and not P0. |
| P1 | `.specify/specs/119-driver-gate-batch/test-evidence/implement-us5.txt` | 55–61 | none | **R2-A2** — Round 1's A6 had two halves and the repair closed only the first. The author-written `# NOTE (disclosure, 2026-12-07)` block is still inside the artifact that `verification.md:79-80` binds with `evidence_sha256=9c967622…ea8a7`, so the hash no longer attests "runner output". The repair's own note (`verification.md:161-170`) asserts "The bound artifact keeps its bytes (no author prose appended)" — true of `implement-us1.txt`, silent about `implement-us5.txt` — and the repair's close-out receipt declares "I2 and the eight artifact P1s closed by labelling, binding or withdrawal". The block's content is factually correct (the failing name is in `baseline-failed.txt`), so this is a provenance defect, not a fabricated reading. Cross-reference R2-F5. |
| P2 | `.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md` | 26–27 | none | **R2-A3** — "No capture artifact (log, exit status, transcript) of any red run exists anywhere in this feature's tree" is false on its literal wording: `notes/baseline-full-suite.log` (226 `FAILED` lines) and `test-evidence/review-targeted-run.log` (101 `FAILED` lines) are committed red-run logs, and **both were force-added by the same repair commit `371143087` that writes the sentence**. Under the intended scope — the five red-first runs — the claim is true: no node id of the six new suites appears in either failed-name list, and the only file in the repository containing `FAILED tests/<the six suites>` is `red-first-evidence.md` itself. The sentence is repeated at `verification.md:147`. |
| P2 | `.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md` | 56–58, 87–89 | none | **R2-A4** — US1 and US2 are labelled `red-run-after-implementation`, a positive ordering class, while the only support offered is the timestamp the same sentence withdraws as impossible. A datum declared impossible cannot carry a timing class; the class consistent with the file's own reasoning is `red-run-timing-unverifiable`, as used for US3–US5. The defect errs conservatively — it never claims the red run preceded implementation — and contradicts nothing in the graph. |
| P2 | `.specify/specs/119-driver-gate-batch/verification.md` | 161, 171, 178 | none | **R2-A5** — One repair round emitted **two mutually contradictory finding-id maps**. Round 1 §2.2 assigns A3 = `containment-review.txt` ("27 A"), A5 = `verification.md` per-file counts, A6 = `implement-us1.txt`, A7 = `baseline-full-suite.log`. `verification.md` § Notes labels the `implement-us1.txt` item **A3** (line 161), the untracked-log item **A6** (line 171), and pairs "**A2 / A5**" (line 178) with the "27 A" withdrawal (round 1: A3). The **same round's** close-out receipt `.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md:25,27,28` uses round 1's mapping correctly (`A3` = the "27 A" attribution, `A5` = the three SC value rows, `A6` = `implement-us1.txt`). `tasks.md:27` cites A2 correctly. Round-1 A4 and A9 carry no id at all. Cross-reference R2-F4. |
| P2 | `.specify/specs/119-driver-gate-batch/verification.md` | 168–169 | none | **R2-A6** — The note asserts "the absent summary/timing/exit status are what the excerpt lacked". The excerpt has both: `implement-us1.txt:7` reads `31 passed in 6.54s`, and the file is byte-identical at round 1's head (`git diff a5a1a03ea HEAD -- …/implement-us1.txt` is empty). What it lacks is the pytest session header, the `short test summary info` banner and a **runner-emitted** exit status. Round 1's A6 evidence made the same overstatement, so an inaccurate premise entered the report and was propagated into the repair's own note instead of being corrected — in a round whose declared purpose is evidence honesty. Cross-reference R2-F11. |
| P2 | `.specify/specs/119-driver-gate-batch/verification.md` | 175–177 | none | **R2-A7** — The A8 note calls `f4d1ce0ff` "the real interval head". It is neither the round-1 interval head (`a5a1a03ea`), nor the repair-time HEAD (`fe4226801`), nor this round's head (`be7a4177c`); it is the parent of the I1 revert. The field's substance is fixed — it no longer excludes the commits that land `verification.md`, the DoD status line and the registry row — and the residual is round 1's F12 (the template's `[GIT_SHA_AT_RUN_END]` placeholder cannot hold its declared value). The descriptor overstates what the value is. Cross-reference R2-F18. |

**Evidence-binding audit performed by this round.** All 8 `evidence_sha256` rows in `verification.md` were recomputed against the files on disk: **8/8 match**, including the recomputed `containment-review.txt` hash (`22b77d97005e80471dcb874a697ffdf5ba8924c7d4e40039eab8ad6267057169`) and the quoted `implement-us1-full-capture.txt` hash (`c6f4e56aaf818c905e59ad9b7dddd46c36243425156088c2e8fd4f077e2f1d3c`).

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` | the caller's explicit value, passed through to `git-delta-review.sh base` |
| Head commit | `be7a4177c3d221ffd65158d80fefa52ae9a86715` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | `bash .specify/skills/internal/code-review/scripts/git-delta-review.sh base --spec <spec-dir> --since cc909e99c --head be7a4177c --json`; the script's default tier would have resolved `trunk-merge-base` = `3ebc4701f`, i.e. the whole feature rather than the implement delta |
| Smoke command | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/contract/test_verifier_dispatch_death.py -q` | recorded verbatim in `verification.md:14`; re-run by this segment |
| Smoke exit code | `0` | re-run 2026-12-07T11:20:05Z; `26 passed in 6.59s`, identical in count to the recorded reading (`26 passed`) |
| Smoke evidence path | `.specify/specs/119-driver-gate-batch/test-evidence/review2-smoke-rerun.log` (this run) and `.specify/specs/119-driver-gate-batch/test-evidence/smoke-119.txt` (the recorded one) | both exist and are non-empty |
| Scope and regression verdict | regression clean; scope clean | zero NEW failed names over **314 selected files** / 5809 passed + 118 failed + 4 skipped (parallel pass) plus 1 passed / 5938 deselected (declared-serial pass), against the frozen 226-name baseline: `LC_ALL=C comm -13` prints nothing, and all 118 names are inside the baseline. All **20** source test files that reference the two edited engines are inside the selection (the only paths outside it are `__pycache__/*.pyc`); the feature's six new suites and the containment drift test are green at `be7a4177c`. Scope: the delta contains what `requirements.md` and `tasks.md` ask for, plus the framework's prescribed review/wrap-up accounting (run determination, exec-quant, feedback, close-out receipts) — no mutation of another feature's records remains. |
| Segment verdict | `pass` | I1 and I2 are repaired and verified; no P0; no open P1 in this segment |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P2 | `.specify/exec-quant/records/20261207T100829365211Z-53f3f71a.json` | 1 | none | Round 1's finding stands unchanged: the record commits `cwd`/`argv` pointers into `.specify/.tmp/sdd-loop/worktrees/…`, a path the framework's own ignore set deletes; the measurement is legitimate but its pointer is ephemeral. |

**Test-budget evidence for this stage.** `test-evidence/review2-targeted-set-command.txt` carries the `targeted-set-v1` selection command verbatim, the output sha256 (`5784a0f0417f533c13e1b064432035b5d3528b0f1d3d2f65f87e6ea7818810d6`), the run command, the reading (`rc=1`, `passed=5809`, `failed=118`, `new_failures=0`), the smoke re-run triple, and — because `test-evidence/review.jsonl` must hold exactly one `stage-status` row — round 1's superseded row verbatim. `test-evidence/review.jsonl` carries this round's row. `audit-test-budget.py --spine <spine> --spec-dir …` reads it as complete: `stages=6 complete=1`, with the five other stages still reporting `unknown` (round 1's F24, unchanged).

**This review's own full captures are tracked.** `test-evidence/review2-targeted-run.log` (3734 lines) and `test-evidence/review2-smoke-rerun.log` are matched by `.gitignore:40` and are force-added by this round's commit, for the reason A7 names.

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `.specify/features.md` row 119, copied |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/119-driver-gate-batch --json` |
| Comparison verdict | `agree` | the checker's verdict is `accept` and the `pass` bucket is 2, so neither refusal condition fires |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | `none` | — |

### 2.5 Status Transition Judgement (`Implemented → Ready for Review`) — judged and applied

The four conjunctive conditions are owned by `templates/feature-details-template.md` § Canonical Status State Machine; this run cites them and carries no second wording.

| # | Condition | Reading | Verdict |
|---|-----------|---------|---------|
| (a) | every deferred (`[~]`) task resolved or explicitly waived | `grep -cE '^- \[~\]' tasks.md` = 0; the checker's `tasks.deferred` = 0 | satisfied |
| (b) | review evidence produced | `review.md` (round 2) and `code-review.md` (round 2) are both on disk | satisfied |
| (c) | the current code-segment record contains no `blocking` entry | `report --summary --file code-review.md` → `blocking_entries=0`, `gate=allow`, exit 0 | satisfied |
| (d) | no `final`-path criterion sits in `blocked` / `deferred` / `fail` unless an explicit user waiver names it | the two `final`-path criteria are SC-001 and SC-003, both `pass`; the copied `final_path` record reads blocked 0 · deferred 0 · fail 0 | satisfied |

**Judgement: the transition is allowed by its owner criteria, and this run applies it.** Round 1 withheld it for one recorded reason — a confirmed artifact P0 (A1) routed into a repair loop, where applying the flip first would have left the line in a state the state machine cannot undo. That P0 is repaired and independently re-verified; the artifact segment now carries no P0. Two artifact P1 findings and the code segment's three `important` items remain open; none of them is a condition of this transition, each is recorded above with its own disposition, and `Ready for Review` is not terminal — `Ready for Review → Sealed` is where "zero unhandled P0" is judged.

The code segment's `not-evaluated` verdict does not block this transition: `templates/commands/review.md` § Status Transition states that a code segment recorded `not-applicable` or `not-evaluated` is disclosed, not blocking, and that `important` items never block while each one must be answered. This run answers all three.

**Carriers written by this run** — `.specify/features.md` row 119 `Status` → `Ready for Review` with a review entry appended to its `Last Updated` cell, and `.specify/features/119-driver-gate-batch.md` `**Status**` → `Ready for Review` with the round-2 record written into its existing `## Latest Review` entry. No third carrier, no new structured field, no second count copy.

## 3. Findings (Problems & Improvement Targets)

Findings are ordered by severity, then by category. Ids are stable for this report. Each finding carries the same-author gate's **propagation surface** as a field; the gate binds `/speckit.review` with local cap `P1` (`tests/contract/test_objective_analysis_gate.py:46-52`), and R2-F9 records that the review template has no carrier for that field.

### R2-F1 — The code-segment receipt computes a verdict it does not write into the record

- **Severity**: P1
- **Propagation surface**: `templates/review-template.md` § 2.1 (a downstream artifact inherits it) — above the local cap, so recorded at P1 with the surface named.
- **Category**: Automation / Scripts
- **Location**: `.specify/skills/internal/code-review/scripts/git-delta-review.sh:1281-1290` (derivation) and `:1345-1352` (the block it writes)
- **Evidence** (verbatim quote, this round's receipt stdout):

  ```
  changed_files=92
  judged_files=10
  skipped_files=82
  gap_files=0
  lines_added=1732
  lines_deleted=5
  blocking_entries=0
  verdict=not-evaluated
  uncommitted_scope=1
  ```

  The block written into `code-review.md` between `<!-- coverage-receipt:begin -->` and `<!-- coverage-receipt:end -->` carries only `receipt_version`, `base`, `head`, `base_source`, `renderer`, the four counts, the two line counts and the per-file rows — **none** of `verdict=`, `blocking_entries=` or `uncommitted_scope=`.

- **Why it's a problem**: `### 2.1`'s `Segment verdict` and `Gate verdict` are the composed report's two headline fields, and only the second has an in-record source. A reader who opens the record cannot recover the first. This line paid for it: round 1's `### 2.1` recorded `Segment verdict | pass`, while that run's own receipt printed `verdict=not-evaluated` (recomputed this round with the identical skip set: `changed_files=67 judged_files=10 skipped_files=57 gap_files=0 blocking_entries=0 verdict=not-evaluated`). The composed review therefore published a verdict the deterministic program never produced.
- **Proposed fix**: write `verdict=`, `blocking_entries=` and `uncommitted_scope=` into the delimited block alongside the four counts, and have `templates/review-template.md` § 2.1 name the block as the source of `Segment verdict`. Until then, every composed review must copy the receipt's stdout verdict rather than infer one from `gap_files=0`.

### R2-F2 — `pass` is unreachable for any delta containing a legally skipped file

- **Severity**: P1
- **Propagation surface**: `templates/commands/review.md` § Status Transition (a downstream process step inherits it) — above the local cap, so recorded at P1 with the surface named.
- **Category**: Automation / Scripts
- **Location**: `.specify/skills/internal/code-review/scripts/git-delta-review.sh:1286-1287`
- **Evidence** (verbatim quote):

  ```
  elif [[ "$skipped_files" -gt 0 ]]; then
      segment_verdict="not-evaluated"          # 跳过不计覆盖信用 (C-37)
  ```

- **Why it's a problem**: a real feature delta always contains non-code files — run-determination records, evidence captures, notes, registry rows — and `non-code-file` is a legal skip reason. With C-37 as written, every such delta is structurally `not-evaluated` and the `pass` token is unreachable in practice. Round 1's `pass` was not carelessness: it was the reviewer writing what they meant, because the program has no token for "every code path judged, every non-code path skipped for a legal reason". The closed set `pass / blocked / not-applicable / not-evaluated` conflates "I could not evaluate" with "I evaluated the code and legally skipped the rest", and the second reading is the normal one.
- **Proposed fix**: either add a fifth token for "code paths fully judged, non-code paths legally skipped" (a domain widening, which needs its owner), or keep the four tokens and state in the receipt which of the two `not-evaluated` readings applies, so the composed report can say it without inventing a verdict.

### R2-F3 — The middle segments' finding rows carry no identifier, and the only id table mis-attributes two ids

- **Severity**: P1
- **Propagation surface**: `templates/review-template.md` § 2.2 / § 2.3 (downstream artifacts inherit it) — above the local cap.
- **Category**: Template
- **Location**: `.specify/templates/review-template.md:105` and `:131`; `.specify/specs/119-driver-gate-batch/review-20261207T112058Z.md:130`, `:140`, `:147`
- **Evidence** (verbatim quote):

  ```
  | Severity | Artifact path | Line | Why the line is absent | Finding |
  ```

  and, from round 1's archived report, the only place the ids appear:

  ```
  | `test-evidence/` | present; A3, A6, A7, A10, A14 |
  ```

  while `A7` and `A14` are findings about `notes/baseline-full-suite.log` and `notes/quickstart-run.md`, and `A1` (`notes/red-first-evidence.md`) has no member row at all because `notes/` is not an expected member.

- **Why it's a problem**: the process segment's findings have stable ids (`### F1 — …`), but the artifact and implementation segments' rows have no id column, so `A1…A14` exist only as a by-product of a member-coverage table — and that table attributes two ids to the wrong member. The ids are therefore not recoverable from the report by any reader, which is the mechanical cause of R2-F4's drift and of R2-A5's two maps.
- **Proposed fix**: add a `Finding id` column as the first cell of the §2.2 and §2.3 finding tables, require the id to be stable across rounds, and drop the id list from the member-coverage table (a member row names a member, not a finding set). This round had to write the ids inline in the finding cell for exactly this reason.

### R2-F4 — One repair round emitted two mutually contradictory finding-id maps

- **Severity**: P1
- **Propagation surface**: `shared/workflow/artifact-commit-step.md` § The `## Close-out` step (a downstream process step inherits it) — above the local cap.
- **Category**: Workflow
- **Location**: `.specify/specs/119-driver-gate-batch/verification.md:161`, `:171`, `:178` against `.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md:25`, `:27`, `:28`
- **Evidence** (verbatim quote, both from the same repair round):

  `verification.md:161` —
  ```
  - **A3 — `test-evidence/implement-us1.txt` is a trimmed excerpt; a full capture is attached.**
  ```
  `verification.md:171` —
  ```
  - **A6 — the full-suite capture is now tracked.** `notes/baseline-full-suite.log`
  ```
  `20261207T105802Z-…-119-repair6.md:25,27,28` —
  ```
  | A3 (P1) `containment-review.txt` attributes an unsourced `"27 A"` | …
  | A5 (P1) three SC value rows quote unbound per-file counts | …
  | A6 (P1) `implement-us1.txt` is a trimmed excerpt | …
  ```

- **Why it's a problem**: round 1's §2.2 assigns `A3` = the `"27 A"` attribution, `A5` = the three SC value rows, `A6` = the `implement-us1.txt` excerpt, `A7` = the untracked full capture. `verification.md` § Notes uses `A3` for round-1's `A6`, `A6` for round-1's `A7`, and `A5` for round-1's `A3`; the receipt written by the **same round** uses round 1's mapping. Any follow-up that routes work by finding id — including this round's own disposition table — resolves to the wrong artifact unless it reads both. `A4` and `A9` carry no id in either record.
- **Proposed fix**: in `shared/workflow/artifact-commit-step.md` § The `## Close-out` step, require a repair round to cite finding ids verbatim from the reviewed report's own id column and forbid re-deriving them; land R2-F3's id column first so there is a single citable source.

### R2-F5 — A repair closed A6's headline, left its second half open, and the receipt declared all eight artifact P1s closed

- **Severity**: P1
- **Propagation surface**: `shared/workflow/artifact-commit-step.md` § The `## Close-out` step (a downstream process step inherits it) — above the local cap.
- **Category**: Workflow
- **Location**: `.specify/specs/119-driver-gate-batch/test-evidence/implement-us5.txt:55-61`; `.specify/specs/119-driver-gate-batch/verification.md:79-81`, `:163`; `.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md:46`
- **Evidence** (verbatim quote):

  `implement-us5.txt:55-57` —
  ```
  # NOTE (disclosure, 2026-12-07): the single failure above is
  # tests/contract/test_checkpoint_protocol.py::test_the_goal_team_sentences_use_the_new_keys_and_the_stage_chain_is_unchanged
  # — a PRE-EXISTING baseline failure, present with the same name in baseline-failed.txt.
  ```
  `verification.md:163` —
  ```
  The bound artifact keeps its bytes (no author prose appended).
  ```
  `20261207T105802Z-…-119-repair6.md:46` —
  ```
  I2 and the eight artifact P1s closed by labelling, binding or withdrawal — no fabricated reading was introduced and no capture was manufactured.
  ```

- **Why it's a problem**: round-1 A6 had two halves — the trimmed excerpts, and "`implement-us5.txt:55-61` additionally appends an author-written disclosure block into the artifact that `evidence_sha256` binds". The repair addressed only `implement-us1.txt`; the author-written block is still inside the artifact whose hash `verification.md:80` still binds, the note's "no author prose appended" wording invites the reader to believe the rule now holds, and the receipt declares the eight artifact P1s closed. A two-part finding is one row with one id, so a repair that closes the part it can prove reads as a full close.
- **Proposed fix**: split A6 into `A6a` (excerpt completeness) and `A6b` (author prose inside a hash-bound artifact) at finding time, and require a close-out receipt's coverage table to carry one row per half with an explicit `closed` / `open` / `waived` cell. For A6b, either move the disclosure to `verification.md` and recompute `evidence_sha256`, or record an explicit waiver naming the reason.

### R2-F6 — A6's first half was covered for one of five excerpts, and the attached "full capture" adds no runner evidence

- **Severity**: P1
- **Propagation surface**: `verification.md` § Notes and the close-out receipt (downstream artifacts inherit it) — above the local cap.
- **Category**: Workflow
- **Location**: `.specify/specs/119-driver-gate-batch/test-evidence/implement-us1-full-capture.txt:1-4`; `implement-us2.txt`, `implement-us3.txt`, `implement-us4.txt`, `implement-us5.txt`; `.specify/specs/119-driver-gate-batch/verification.md:161-170`
- **Evidence** (verbatim quote):

  ```
  # capture: re-run of the command recorded in implement-us1.txt, executed 2026-12-07T10:53:58Z at HEAD f4d1ce0ff
  # capture: SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/unit/test_pre_analyze_check.py -q
  # capture: exit_status=0
  # capture: everything below this line is the runner output verbatim (stdout+stderr)
  ```

  and `grep -i excerpt` over `test-evidence/*.txt` and `verification.md` returns only lines 161 and 168, both naming `implement-us1.txt`.

- **Why it's a problem**: round-1 A6 named **five** gate raw readings. Only `implement-us1.txt` received a capture; `implement-us2/us3/us4/us5.txt` remain the same trimmed excerpts with no capture and no excerpt label anywhere in the tree. The attached capture's runner body is byte-identical to `implement-us1.txt:1-7` — it adds four author-written `# capture:` comment lines, not a pytest session header (which the note itself says `-q` suppresses) and not a runner-emitted exit status. `exit_status=0` is an author assertion, the same class of author prose inside an evidence artifact that A6's second half objected to for `implement-us5.txt`.
- **Proposed fix**: state the repair's coverage as `1 of 5` in `verification.md` § Notes and in the receipt, or capture all five; and record the exit status by a mechanism that is not an author-written line — e.g. a `# exit:` line the runner itself emits, or a capture helper that appends `exit=$?` outside the artifact's evidence scope.

### R2-F7 — Four per-unit run-determination records assert one measurement that only one unit took

- **Severity**: P1
- **Propagation surface**: `shared/workflow/feedback-step.md` § Run Determination (a downstream process step inherits it) — above the local cap.
- **Category**: Workflow
- **Location**: `.specify/session/20261207T104107Z-run-determination-skill-review-sdd-process-r20261207t103200z.md:71-72,79-82`; identical blocks in `20261207T104102Z-…-speckit-review-…md`, `20261207T104107Z-…-skill-code-review-…md`, `20261207T104107Z-…-skill-review-feature-quality-…md`
- **Evidence** (verbatim quote, byte-identical in all four records):

  ```
        "declared_checks": 1,
        "collected": 5016,
      "green_evidence": {
        "status": "complete",
        "uncovered": []
      },
  ```

- **Why it's a problem**: `collected: 5016` is the 258-file / 5016-item targeted run the **implementation** segment performed. `skill:review-sdd-process` and `skill:code-review` ran no test selection at all, and `/speckit.review`'s own record carries the same reading. Each record is a per-unit record, so four units now assert an artifact-correctness measurement that one unit produced — against the Run Determination rule's "a quantity with no source reports itself as not evaluated". The same driver got this right one hour later: the repair round's record reads `artifact_correctness: not_evaluated (no_baseline)`. Nothing in the wrap-up procedure says which units may supply `collected` / `names_current` / `names_baseline`.
- **Proposed fix**: in `shared/workflow/feedback-step.md` § Run Determination, state that `--names-current` / `--names-baseline` / `--collected` may be supplied only by the unit that produced the run, and that a composed run's shared reading is recorded once on the composing command's record with the producing unit named in `evidence_refs`; add a `run-determination.py` check that rejects a `collected` value whose `evidence_refs` were not produced by the same unit.

### R2-F8 — The I1 revert silently un-settled two records, returning them to the F7 backlog

- **Severity**: P1
- **Propagation surface**: the line's settlement backlog and F7's audit (a downstream process step inherits it) — above the local cap.
- **Category**: Workflow
- **Location**: `.specify/session/20261126T125520Z-run-determination-skill-implement-feature-r20261126t071500z.md:24` (and the feature-110 sibling at `:24`); commit `fe4226801`
- **Evidence** (verbatim quote):

  at HEAD —
  ```
    "settled_at": null,
  ```
  at `a5a1a03ea` (`git show a5a1a03ea:…`) —
  ```
    "settled_at": "2026-12-07T10:08:38Z",
  ```
  `fe4226801` commit message —
  ```
  the two files are restored to their pre-amendment bytes and the
  net difference against a5a1a03ea^ is zero. Review round 1, finding I1.
  ```

- **Why it's a problem**: the net-zero claim verifies (`git diff a5a1a03ea^ HEAD -- <both files>` is empty), but "pre-amendment bytes" includes the engine's settlement state. The revert therefore reversed an engine state transition: `settled_at` goes back to `null`, adding two records to the unsettled backlog that F7 already flags. Neither the revert's message, nor `verification.md` § Notes, nor the receipt's I1 row discloses the consequence, so a reader sees "scope repaired, nothing else changed".
- **Proposed fix**: require a scope revert of a machine-settled record to disclose the settlement delta (`settled_at`, backlog count before/after) in the receipt's I-row, or to re-settle the two records through the engine in the same round so the backlog does not grow.

### R2-F9 — The binding same-author gate's propagation-surface field and report obligation have no carrier in the review report

- **Severity**: P1
- **Propagation surface**: `templates/review-template.md` § 3 and § 7 (downstream artifacts inherit it) — above the local cap.
- **Category**: Template
- **Location**: `.specify/templates/review-template.md:159-177` (§ 3 finding block) and `:222-232` (§ 7); `.specify/skills/internal/review-sdd-process/SKILL.md:141-143`; binding roster `tests/contract/test_objective_analysis_gate.py:46-52`
- **Evidence** (verbatim quote):

  `templates/review-template.md:163` —
  ```
  - **Severity**: [P0 | P1 | P2]
  ```
  `.specify/shared/workflow/objective-analysis-gate.md` rule 3 —
  ```
  **Output form**: the emitted finding row carries the propagation surface as its FIRST field — a named downstream artifact, or the literal `none` — and the severity is DERIVED from that field, never assigned first and justified afterwards
  ```
  `tests/contract/test_objective_analysis_gate.py:48` —
  ```
      "review": "P1",
  ```

- **Why it's a problem**: the gate binds `review` with local cap `P1`. Rule 3 requires the finding row to carry the propagation surface as its first field with severity derived from it, and rule 6 requires the report to state that the same-author condition held, how detection was split, and how many findings validation downgraded. The template's § 3 block opens with `Severity`, § 7 has no same-author / detection-split box, and the skill's finding form has no propagation-surface field — so rule 3's derivation is unverifiable and rule 6's condition statement has nowhere to go. Round 1's report stated only the downgrade rate. This round writes the field by hand for the same reason.
- **Proposed fix**: add a `Propagation surface` field as the first cell of the § 3 finding block and to the skill's finding form, and add an eighth § 7 box requiring "the same-author condition is stated as held / not held / mixed, with the delegated subset and the detection split named"; extend `tests/contract/test_objective_analysis_gate.py` to assert the review template carries both.

### R2-F10 — The review stage's E3 row cannot be appended, so a second round overwrites the first

- **Severity**: P1
- **Propagation surface**: `audit-test-budget.py` and every re-run stage (a downstream process step inherits it) — above the local cap.
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/scripts/audit-test-budget.py:506-508` and `:425-427`
- **Evidence** (verbatim quote):

  ```
  if len(status_rows) != 1:
      unknown[0] += 1
      violations.append("%s: expected exactly one stage-status row, found %d "
  ```

  and `load_evidence`: `for path in sorted(root.glob("*.jsonl")): stage = path.stem`, so the review stage's evidence file is exactly `test-evidence/review.jsonl`.

- **Why it's a problem**: a review round is a legitimate second execution of the `review` stage, and the audit gives it no place to land. Appending a second row is a violation; overwriting destroys round 1's dated reading. This round preserved round 1's row verbatim inside `test-evidence/review2-targeted-set-command.txt` — a `.txt`, which the audit's `*.jsonl` glob does not read — which is a workaround with no owner. The same collision will hit any stage that re-runs, which is exactly what a repair loop does.
- **Proposed fix**: give the audit a per-stage supersession rule — the newest `stage-status` row wins and older ones are retained in the same file as `row_type=stage-status-superseded` — or accept a round-suffixed evidence file (`review-r2.jsonl`) as the stage's current reading.

### R2-F11 — The repair's note asserts the excerpt lacked a summary line and timing; the excerpt has both

- **Severity**: P2
- **Propagation surface**: none — confined to this feature's `verification.md`.
- **Category**: Documentation
- **Location**: `.specify/specs/119-driver-gate-batch/verification.md:168-169`, contradicted by `test-evidence/implement-us1.txt:7`
- **Evidence** (verbatim quote):

  `verification.md:168` —
  ```
  the absent summary/timing/exit status are what the excerpt lacked. Lines 8–11 of
  ```
  `implement-us1.txt:7` (byte-identical at round-1 head `a5a1a03ea`) —
  ```
  31 passed in 6.54s
  ```

- **Why it's a problem**: the excerpt carries a summary **and** timing; what it lacks is the pytest session header, the `short test summary info` banner and a runner-emitted exit status. Round 1's A6 evidence made the same overstatement, so an inaccurate premise entered the report and was propagated into the repair's own note instead of being corrected — in a round whose declared purpose is evidence honesty. The consequence is that the attached capture looks like it closes a gap it does not close (R2-F6).
- **Proposed fix**: correct `verification.md:168` to name the three things actually absent, and add a standing rule to `templates/verification-log-template.md` § Notes that an absence claim MUST quote the line that proves the absence or the line that disproves it.

### R2-F12 — The repair's receipt claims one added evidence file; the commit added four

- **Severity**: P2
- **Propagation surface**: none — confined to this feature's retention record.
- **Category**: Documentation
- **Location**: `.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md:5` against `:29` and commit `371143087`
- **Evidence** (verbatim quote):

  `:5` —
  ```
  - **Artifacts produced**: none new by design — the repair corrects existing records. The one added evidence file is `test-evidence/implement-us1-full-capture.txt` (a full re-capture of the command `implement-us1.txt` records).
  ```
  `:29` (the same file, twenty-four lines below) —
  ```
  | A7 (P1) the only full capture is untracked (`*.log`) | force-added; the review stage's own two captures force-added for the same reason | `notes/baseline-full-suite.log`, `test-evidence/review-targeted-run.log`, `test-evidence/review-smoke-rerun.log` |
  ```

- **Why it's a problem**: `git show --stat 371143087` adds four files under the spec directory. The receipt's "Artifacts produced" row contradicts its own coverage table and the commit it describes, so a retention reader counting the repair's evidence delta is off by three files.
- **Proposed fix**: have the retention engine derive the "Artifacts produced" row from the records commit's file list rather than accept it as prose, or require the row to enumerate every path.

### R2-F13 — The repair added three evidence files, none of which is bound by an `evidence_sha256` row

- **Severity**: P2
- **Propagation surface**: none — confined to this feature's evidence set.
- **Category**: Workflow
- **Location**: `.specify/specs/119-driver-gate-batch/verification.md:56-96` (eight `evidence_sha256` rows over seven distinct paths)
- **Evidence**: the capture's sha256 (`c6f4e56aaf818c905e59ad9b7dddd46c36243425156088c2e8fd4f077e2f1d3c`) exists only as prose inside `verification.md` § Notes; § Evidence records still carries eight rows over seven paths and names none of `implement-us1-full-capture.txt`, `review-targeted-run.log` or `review-smoke-rerun.log`. All eight existing rows verify (8/8 recomputed this round).
- **Why it's a problem**: the repair closed round-1 A10's class — "the one SC-008 evidence file with no `evidence_sha256` row" — while adding three more unbound evidence files, and the receipt's "hashed" wording reads as a binding. The same class now has four instances instead of one.
- **Proposed fix**: add `sample_id` / `evidence_path` / `evidence_sha256` rows for the three new files in the same change, or state in § Notes that they are unbound and why; make `closure-acceptance-check.py` report the count of evidence files under `test-evidence/` with no `evidence_sha256` row.

### R2-F14 — Five artifact P2 findings remain unrepaired with no disclosure anywhere

- **Severity**: P2
- **Propagation surface**: none — confined to this feature's retention record.
- **Category**: Workflow
- **Location**: `.specify/retention/closeout/20261207T105802Z-r20261207T105717Z-119-repair6.md:17-31`, `:43-44`
- **Evidence** (verbatim quote):

  ```
  | records not included | none |
  | failure | none |
  ```

- **Why it's a problem**: round 1 raised 14 artifact findings (1 P0 + 8 P1 + 5 P2). The receipt's coverage table lists 11 rows and stops at `A9`; A10, A11, A12, A13 and A14 appear nowhere, and `records not included | none` reads as full coverage. A reader routing the next round from the receipt would never learn five findings are open — which is how this round had to rediscover them.
- **Proposed fix**: require a close-out receipt's coverage table to enumerate **every** finding id the reviewed report raised, with a `closed` / `open` / `waived-with-reason` disposition cell; a repair that scopes itself to P0/P1 states the P2 residue explicitly.

### R2-F15 — `targeted-set-v1` grows with the review's own output

- **Severity**: P2
- **Propagation surface**: `contracts/test-budget.md` TB-05 and every re-run stage (a downstream process step inherits it).
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3 (the `changed_paths` input)
- **Evidence**: round 1 selected **258** of 627 candidate files from 67 committed + 6 uncommitted changed paths; round 2 selects **314** from 94 + 3, on the **same `stage_base=cc909e99c`**. The 56 added files are the tests that reference the review's own records (`review`, `code-review`, `verification`, `tasks` and the new evidence stems).
- **Why it's a problem**: §2.3's reproducibility clause says "同一 `stage_base` + 同一工作树状态 MUST 产生同一集合" — same base plus same tree yields the same set. The tree is not the same, because a review round writes records, and those records are themselves selection inputs. A stage that runs twice therefore pays a growing test bill for its own bookkeeping, and the growth is unbounded in the number of rounds. This extends round 1's F1 rather than replacing it.
- **Proposed fix**: exclude the stage's own output paths (the spec directory's `review.md`, `code-review.md`, `test-evidence/`, and the wrap-up record stores) from `changed_paths` when the stage is `review`, or cap the union at the committed delta for re-runs of one stage.

### R2-F16 — The exec-quant ephemeral-path defect recurred in the repair round's own record

- **Severity**: P2
- **Propagation surface**: none — confined to the record's own pointer.
- **Category**: Automation / Scripts
- **Location**: `.specify/exec-quant/records/20261207T105755135946Z-8ee5ed64.json` (`agent.cwd`, `agent.argv`); `.specify/.gitignore:30`
- **Evidence** (verbatim quote):

  ```
        "cwd": { "value": "/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/119-driver-gate-batch", "provenance": "measured" },
  ```

  `.specify/.gitignore:30` —
  ```
  .tmp/
  ```

- **Why it's a problem**: round 1 recorded this as an implementation-segment P2 (`.specify/exec-quant/records/20261207T100829365211Z-53f3f71a.json`). The repair round's record repeats it byte-for-byte in shape, so the measurement's pointer is ephemeral in a second consecutive round with no disposition.
- **Proposed fix**: in `scripts/python/exec-quant.py`, record `cwd` relative to the repository root when it is inside the repo and mark it `ephemeral` when it matches an ignored runtime root, or drop `argv`/`cwd` from the persisted record and keep them in the run's raw capture.

### R2-F17 — Round-1's quoted evidence for five artifact findings no longer resolves at HEAD

- **Severity**: P2
- **Propagation surface**: `templates/review-template.md` § 2.2 / § 2.3 (downstream artifacts inherit it).
- **Category**: Documentation
- **Location**: `.specify/specs/119-driver-gate-batch/review-20261207T112058Z.md:135`, `:137`, `:138`, `:141`, `:142` against `tasks.md:5`, `:27` and `verification.md:10`, `:37`, `:41`, `:45`, `:116-121`
- **Evidence** (verbatim quote):

  round 1 —
  ```
  | P1 | `.specify/specs/119-driver-gate-batch/tasks.md` | 5 | none | `Related Feature` records the registry row's status as `Planned` while `.specify/features.md` row 119 now reads `Implemented` …
  ```
  `tasks.md:5` at HEAD —
  ```
  **Related Feature**: 119 — Driver Gate Batch（驱动门批）(`.specify/features.md` row 119, status `Implemented`)
  ```

- **Why it's a problem**: the repair edited exactly the files round 1 quoted, so five of the fourteen artifact rows now cite line numbers whose content is gone. The rows carry a bare absolute path plus a line number with no per-row commit anchor, and §0 records `Reachability of COMMIT_SHA | UNRESOLVABLE`, so the only recovery is an unstated `git show a5a1a03ea:<path>` — which does work, but nothing in the row tells the reader to use it. A follow-up reader verifying round 1 against HEAD finds five rows that appear to be fabricated.
- **Proposed fix**: add a `Snapshot` cell to the §2.2/§2.3 finding tables carrying `<sha>:<path>#L<n>` (or `git show <sha>:<path>` when §0 records the commit as unreachable), and have a repair round that edits a reviewed artifact leave the reviewed report's snapshot column intact.

### R2-F18 — The `post_change_commit` descriptor is not checked against the interval it claims

- **Severity**: P2
- **Propagation surface**: none — confined to this feature's `verification.md`.
- **Category**: Documentation
- **Location**: `.specify/specs/119-driver-gate-batch/verification.md:175-177`
- **Evidence** (verbatim quote):

  ```
  - **A8 — `post_change_commit` now names the real interval head `f4d1ce0ff`.**
  ```

- **Why it's a problem**: `f4d1ce0ff` is the parent of the I1 revert. It is not the round-1 interval head (`a5a1a03ea`), not the repair-time HEAD (`fe4226801`), and not this round's head (`be7a4177c`). A reader who takes "the real interval head" at face value will diff the wrong interval. The field's substance is correct — it now postdates the commits that land `verification.md`, the DoD status line and the registry row — so the defect is the prose, not the value. The underlying template defect is round 1's F12.
- **Proposed fix**: when a record names a commit as an interval head, state the interval (`base..head`) rather than the bare adjective; F12's proposed split into `post_change_commit` + `record_commit` removes the ambiguity at the source.

## 4. What Worked — Preserve (Brief)

- **The repair's A1 rewrite is the right shape.** It withdraws the two false assertions, states what the commit graph actually shows, classifies each section's timing honestly, keeps the `FAILED`/green partition, and re-verifies it against the committed suites. An independent fresh-context validator re-derived every assertion and found no P0 and no fabricated capture. Preserve the pattern: *state what the evidence cannot establish, then say what it can.*
- **The I1 revert is exact.** `git diff a5a1a03ea^ HEAD` over the two external records is empty — the pre-amendment bytes are back, and the revert's message names the finding and the reason.
- **The I2 label is stronger than the rule.** Rather than pointing at a round file that does not exist, the repair disclaims closure status outright and names the closure slot as the driver's post-review obligation. That is the honest reading of a slot that has not run.
- **Force-adding the three logs past `.gitignore:40`** makes the 226-name baseline's raw referent reachable without re-running the full suite. The alternative — un-ignoring `*.log` — would have been worse.
- **The repair's own run determination reports `not_evaluated` where it has no source.** That is the rule working as designed, and it is the standard round 1's code-segment verdict failed to meet (R2-F1).

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- `templates/review-template.md` § 2.1 — name the receipt block as the source of `Segment verdict`, and require the receipt's stdout verdict to be copied rather than inferred (R2-F1).
- `templates/review-template.md` § 2.2 / § 2.3 — add a `Finding id` column as the first cell, stable across rounds, and a `Snapshot` cell carrying `<sha>:<path>#L<n>` (R2-F3, R2-F17). Drop the id list from the member-coverage table.
- `templates/review-template.md` § 3 — add a `Propagation surface` field as the first cell of the finding block; § 7 — add a same-author condition / detection-split box (R2-F9).

### 5.2 Command Prompt Improvements

- None this round. Round 1's command-prompt findings are unchanged.

### 5.3 Automation / Script Improvements

- `git-delta-review.sh receipt` — write `verdict=`, `blocking_entries=` and `uncommitted_scope=` into the delimited block (R2-F1).
- `git-delta-review.sh receipt` — resolve the `pass`-unreachable consequence of C-37 (R2-F2).
- `audit-test-budget.py` — a per-stage supersession rule so a re-run stage can keep its earlier rows (R2-F10).
- `efficiency-model.md` §2.3 / TB-05 — exclude a stage's own output paths from `changed_paths` (R2-F15).
- `exec-quant.py` — record `cwd` repo-relative or mark it `ephemeral` (R2-F16).
- `run-determination.py` — reject a `collected` value whose `evidence_refs` were not produced by the same unit (R2-F7).

### 5.4 Workflow Improvements

- A repair must state a per-part disposition for each finding id it claims to close, and must cite ids verbatim from the reviewed report rather than re-deriving them; `/speckit.review` must re-read the original finding row when judging a repair round (R2-F4, R2-F5).
- A finding whose text names two artifacts should be split into two ids at finding time (R2-F5).
- A close-out receipt's coverage table must enumerate every finding id the reviewed report raised, with a `closed` / `open` / `waived-with-reason` cell (R2-F14).
- A scope revert of a machine-settled record must disclose the settlement delta, or re-settle in the same round (R2-F8).
- Evidence files added by a repair must be bound by an `evidence_sha256` row in the same change (R2-F13).
- A determination reporting `not_evaluated` for an axis should name the unit expected to evaluate it (round 1's carried observation, unchanged).

### 5.5 Documentation Improvements

- An absence claim must quote the line that proves the absence or the line that disproves it (R2-F11).
- A record that names a commit as an interval head should state the interval (`base..head`) rather than an adjective (R2-F18).
- A retention receipt's "Artifacts produced" row must be derived from the commit's file list, not accepted as prose (R2-F12).

## 6. Priority Roadmap

| Priority | Item | Findings |
|----------|------|----------|
| 1 | The composed review can publish a code-segment verdict the program never produced, and `pass` is unreachable for any realistic delta | R2-F1, R2-F2 |
| 2 | A repair can close a finding's headline, leave its second half open, and be recorded as a full close — and one round emitted two contradictory finding-id maps | R2-F3, R2-F4, R2-F5, R2-F6 |
| 3 | Per-unit records assert a measurement only one unit took, and a scope revert silently reversed an engine settlement | R2-F7, R2-F8 |
| 4 | The binding same-author gate's output form and report obligation have no carrier in the review template | R2-F9 |
| 5 | A re-run stage has nowhere to land its E3 row, and the review stage's test selection grows with its own output | R2-F10, R2-F15 |
| 6 | Provenance, evidence-binding and locator precision in the review's own records | R2-F11, R2-F12, R2-F13, R2-F14, R2-F16, R2-F17, R2-F18 |

## 7. Self-Containment Check

- [x] Every finding cites a real path and line, and quotes its evidence verbatim.
- [x] Every round-1 disposition (A1–A14, I1, I2) was re-derived from the repository, not read from the repair's notes.
- [x] The A1 P0 was validated by an independent fresh-context read-only agent; its verdict (`truthful-with-defects`, no P0) and its three findings are carried into §2.2 with this round's own re-verification of each.
- [x] The process segment was executed by an independent fresh-context read-only agent; its thirteen findings were re-verified against the repository before being merged into §3, and two of its claims (the four `collected: 5016` records and the `settled_at: null` revert side effect) were re-derived directly.
- [x] No severity is converted across segments: the code segment's six-level family appears only in §2.1, and the P0/P1/P2 family only in §2.2/§2.3/§3.
- [x] P0 validation status is stated explicitly: this round raised **no** P0 in any segment. Round 1's single P0 (A1) is repaired; the repair's own residual defects are P1/P2 and are recorded as such. The independent validation wave this round confirmed one P0 candidate as **rejected** (A1 is closed) and surfaced three residual defects, none of which is a P0.
- [x] The same-author condition **held** for this round: the artifacts under review were authored by the same line that reviews them. Detection was split by delegating two bounded read-only passes to fresh-context agents — one over the A1 P0 gate, one over the process segment — and this round re-derived every accepted claim itself. Validation downgraded **zero** of the delegated findings; the A1 pass downgraded its own P0 candidate to "no P0, three residual defects", which is the downgrade this round records.
- [x] The Acceptance Reality Check's `final_path` record is copied verbatim, all seven keys.
- [x] Uncommitted scope is disclosed and never concluded over.

## 8. Feedback

Four units, four records: `/speckit.review` (this command), `skill:review-sdd-process`, `skill:review-feature-quality`, `skill:code-review`. Each completes its own closing record under its own `unit_id`; this report does not write another unit's determination.
