# Specification-Driven Development (SDD) Process Review Report: Surface Interface Classification（表面接口分类）— 113-surface-interface-classification — review round 2

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap or a review finding, it does not belong here.
>
> **This is round 2 of the review of Feature 113.** Round 1's report is archived at `review-r1.md` in this
> directory and its code-segment record at `code-review-r1.md` (rotation per
> `shared/workflow/acceptance-hardening.md` § Review Composition § Records and rotation; the slice id here is
> the review round, as in the 084/095/112 precedent). Round 2's delta is the repair commit `f9cb64106`; round
> 2's first duty is to close or retain every round-1 item, and its verdicts below supersede round 1's where
> they differ.

## Segment Verdicts (one composed run, fixed order)

| Order | Segment | Verdict | Findings (own vocabulary) |
|-------|---------|---------|---------------------------|
| 1 | process | **pass** | 0 P0 open (F1's occurrence closed by the repair) · 5 P1 carried (F2, F3, F4, F7, F8) · 12 P2 carried (F9–F20) |
| 2 | artifact | **pass** | F5 closed by the repair; F2/F3/F4 and F9–F17 open-carried; no P0 |
| 3 | implementation | **pass** | F6 closed by the repair; scope clean; zero new failing names |
| 4 | code | **not-evaluated** (non-conclusion, 0 coverage gap: 598 changed / 26 judged / 572 declared legal skips / 0 gap; 0 blocking; gate `allow`) | 0 blocking · 1 important (answered) · 2 suggestions · 3 nitpicks · 1 question · 2 praise |
| — | Acceptance Reality Check | **agree** (`final_path` pass 2 / total 2; four completion conditions true; claimed status `Implemented`) | — |
| — | Status transition (the one gate this run judges) | **performed** — Feature 113 `Implemented → Ready for Review` on both carriers | four conjunctive conditions met (§ 2.5) |

No blocking finding remains on the current code-segment record, and no new P0 exists in this round. The code
segment's `not-evaluated` is a **non-conclusion with full coverage** — 572 files carry declared legal skips,
and skips earn no coverage credit by design; it is not a coverage gap and it does not block the transition.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 113 |
| Requirement Key | 113-surface-interface-classification |
| Requirement Name | Surface Interface Classification（表面接口分类） |
| Related Feature | 113 Surface Interface Classification（表面接口分类） |
| Repository | spec-kit (`specify-cli`, framework version answered by the engine's `--version`) |
| Repository URL | `(no single resolvable URL for this commit)` — four remotes exist: `gitee` git@gitee.com:cloud-native-ai/spec-kit.git, `github` git@github.com:cloud-native-ai/spec-kit.git, `gitlab` git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git, and `origin` **which is the UPSTREAM** git@github.com:github/spec-kit.git |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty — the commit is unpushed. Every citation below is repo-relative plus this worktree's absolute path; recover any file with `git show f9cb64106:<repo-relative-path>` |
| Branch | 113-surface-interface-classification |
| Commit SHA | f9cb641061431daabe5afd2ecd14083aba3286e8 (short: `f9cb64106`) — round-2 `HEAD`, fixed for the run |
| Repo Root (absolute) | /storage/project/cloud-native-ai/spec-kit |
| Review Date | 2026-11-28 |
| Reviewer (Agent) | Qoder CLI agent (session executor); git user Qiming Liu (John) |
| Round-1 records | `review-r1.md` and `code-review-r1.md` (this directory) — written at head `47f4ab668`, verdict NOT-ACCEPTED (F1 P0; F5/F6 P1) |
| Concurrency reading | requested=1 · effective=1 · effective_reason=single-unit (one reviewer consolidates the four segments and ARC in one pass; the representable unit set has size 1) |
| Environment | Linux 5.10 x86_64; bash; Python 3.11.11; Node v26.3.0; tests through `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/local/bin/python3` (the bare `python3` on PATH is a profile venv without pytest) |
| spec-kit Source Snapshot | this repository itself @ `f9cb64106` (dogfooding: framework sources and the client runtime live in one tree; constitution v1.21.0; CLI `pyproject.toml` 0.0.22) |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 210 | /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification/requirements.md | 18 FR / 6 SC / 9 assumptions / 4 shared strings; owner-page principle, classification, human/machine contracts |
| plan.md | 206 | …/113-surface-interface-classification/plan.md | Design, Constitution Check, project structure, mirror obligations, 11 execution premises |
| research.md | 163 | …/113-surface-interface-classification/research.md | 38 measurements / 14 design points |
| data-model.md | 225 | …/113-surface-interface-classification/data-model.md | 11 entities / 26 invariants / 6 state domains |
| contracts/ (6 files) | 244 | …/113-surface-interface-classification/contracts/ | 6 contracts, 62 clauses (C-101…C-112 / C-201…C-210 / C-301…C-312 / C-401…C-410 / C-501…C-508 / C-601…C-610) |
| quickstart.md | 172 | …/113-surface-interface-classification/quickstart.md | 8 scenarios (S-1…S-8) with executed/disclaimed labels |
| feature-ref.md | 99 | …/113-surface-interface-classification/feature-ref.md | Delivery surface, dated readings, two disclosed substitutions |
| tasks.md | 416 | …/113-surface-interface-classification/tasks.md | 49 dependency-ordered rows, DoD-1…DoD-7, GATE-4, tests mode ON; 49/49 `[X]` |
| verification.md | 78 | …/113-surface-interface-classification/verification.md | Round-1-derived acceptance carrier; 6 SC rows, 4 RS joint-acceptance rows, one smoke record |
| checklists/ (2 files) | 118 | …/113-surface-interface-classification/checklists/ | Requirements-quality checklist (initial) + 39-item instrument |
| review-r1.md / code-review-r1.md | 463 / 2299 | …/113-surface-interface-classification/ | Round-1 records (archived by this run) |
| review.md / code-review.md | this file / 2467 | …/113-surface-interface-classification/ | This report and the round-2 code record (receipt block included) |
| test-evidence/ (round-2) | — | …/113-surface-interface-classification/test-evidence/ | `review-round2-arc.json` (pre-flip), `review-round2-arc-postflip.json`, `review-round2-smoke.txt`, `review-round2-regression.txt`, `review-round2-regression-failed-names.txt` |

## 1. Process Execution Timeline

Round-1's timeline (requirements → plan → tasks → checklist → analyze ×3 + three repairs → implement →
review round 1) is recorded at `review-r1.md` § 1 and is not repeated here. Round-2's events:

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| R2-0 | Intake check of F1's closure: `verification.md` present (78 lines), both status carriers read `Implemented`, closure checker exit 0 — the gate product round 1 found missing now exists | `test-evidence/review-round2-arc.json` (`EXIT=0`); `.specify/features.md` row 113; `.specify/features/113-surface-interface-classification.md:6` | no |
| R2-1 | Review round 1 (four segments + ARC) returned NOT-ACCEPTED: F1 P0 (the implement stage never landed `Planned → Implemented`), F5/F6 P1 (evidence artifacts) | `review-r1.md`, `code-review-r1.md`; commits `8a8b44d88`, `5df061bc1` | the gate worked as designed |
| R2-2 | Review-repair: landed the missing `Planned → Implemented` gate product on the current tree per `/speckit.implement`'s existing four conditions; corrected the machine-contract verdict wording (F5) and rebuilt the full-suite name list from one run (F6); no implementation code, no push | commit `f9cb64106`; `test-evidence/review-repair-20261128.md` | pre-verdict repair by the implementing side — the normal round-1→round-2 iteration; disclosed (including that the repair executed an implement-owned transition) |
| R2-3 | Review round 2 (this run): records archived (`review-r1.md`, `code-review-r1.md`); fresh code record over `560efa11b..f9cb64106`; smoke and targeted-regression re-runs; ARC re-read; four transition conditions judged; flip performed | this report; `code-review.md`; `test-evidence/review-round2-{arc,smoke,regression}*` | no |
| R2-4 | Round-1 recommendations remain registered from round 1; this round coins no new `REC-…` id (observations in § 5 are uncounted prose) | `.specify/register.md` rows REC-113-01…13 | no |

## 2. Findings Summary

| Status | P0 | P1 | P2 |
|--------|----|----|----|
| Open (carried from round 1) | 0 | 5 | 12 |
| Closed by this round | 1 | 2 | 0 |
| New in this round | 0 | 0 | 0 |

| Category (open items) | Count |
|------------------------|------:|
| Command Prompt (F2, F20) | 1 P1 + 1 P2 |
| Automation (F3, F18, F19) | 1 P1 + 2 P2 |
| Template (F4, F7, F12) | 2 P1 + 1 P2 |
| Workflow (F8) | 1 P1 |
| Documentation (F9–F11, F13–F17) | 8 P2 |

The code segment's own six-level items (0 blocking, 1 important answered, 2 suggestions, 3 nitpicks,
1 question, 2 praise) are recorded only in `code-review.md` and are not converted into this table (the two
vocabularies are never merged).

| Round-1 ID | Severity | Subject | Round-2 disposition |
|------------|----------|---------|---------------------|
| F1 | P0 process | the implement stage never landed the `Planned → Implemented` gate product | **closed as an occurrence** — `verification.md` present, checker `accept`, both carriers `Implemented` (R2-0); the systemic fix (REC-113-01) stays open |
| F2 | P1 artifact | SC-002's evidence command cannot reproduce its two-limb claim | open — carried (REC-113-02); the input row still names only the declaration guard, the derived carrier names both commands |
| F3 | P1 artifact | the acceptance input omits the in-scope RS joint-acceptance rows | open — carried (REC-113-03); `tasks.md` T049 wording unchanged |
| F4 | P1 artifact | DoD/GATE demand a smoke record per final criterion; the schema admits exactly one | open — carried (REC-113-04); DoD-7 wording unchanged |
| F5 | P1 artifact | the machine-contract diff verdict contradicts its own body | **closed** — the verdict now names the 33 `classification` additions as expected delivery; DoD-6/T044/SC-005 aligned (measured below) |
| F6 | P1 implementation | the full-suite name list is stale against the transcript beside it | **closed** — `full-final-names.txt` (220 ids) matches `full-suite-repair.txt` exactly at name level (measured below) |
| F7 | P1 template | the declaration guard forbids the explicit override C-308 permits | open — carried (REC-113-07); guard and owner page unchanged |
| F8 | P1 workflow | three analyze rounds and three repair rounds for gaps the tasks gate could have caught | open — carried (REC-113-08); no stage-gate change landed |
| F9 | P2 documentation | SC-004's wording does not name the documented host-discovery limit | open — carried (REC-113-09) |
| F10 | P2 documentation | FR-003 lists `来源` as an inventory field; Key Entities say it is not one | open — carried (REC-113-10) |
| F11 | P2 documentation | the assumption range is stale after A-09 | open — carried (REC-113-10); same line also cites constitution v1.20.0 against v1.21.0 (§ 5 item 3) |
| F12 | P2 template | the Constitution Check claims 94 boilerplate copies avoided; the 43 blocks are stamped identical | open — carried (REC-113-10) |
| F13 | P2 documentation | SC-001 names a CI collection channel that does not exist in the checkout | open — carried (REC-113-10) |
| F14 | P2 documentation | the plan's test inventory omits `test_marker_migration_equivalence.py` | open — carried (REC-113-10) |
| F15 | P2 documentation | SC-004's count is stale against the final tree | open — carried (REC-113-02); the derived carrier records the re-measured 26, the input keeps its historical 24 |
| F16 | P2 documentation | the task row calls `.qoder` frontmatter two-key; it is one-key | open — carried (REC-113-10) |
| F17 | P2 documentation | the quickstart-run record's executed/disclaimed partition does not match the page | open — carried (REC-113-10) |
| F18 | P2 automation | the stage runner's pid/heartbeat/status lines lose run attribution; the watch window does not exit on this host | open — carried (REC-113-11) |
| F19 | P2 automation | `EXCEPTION_LIMBS` has two definition points | open — carried (REC-113-13) |
| F20 | P2 command prompt | the ARC comparison vocabulary has no "accept + pre-Implemented claim" case | open — carried (REC-113-12); this round's state adds no new case (claim `Implemented`, checker `accept`) |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `560efa11bde1e596d07a7d522feb304121a809ab` | the resolved diff base (`git-delta-review.sh base`) |
| Head commit | `f9cb641061431daabe5afd2ecd14083aba3286e8` | the run-start `HEAD`, fixed for the run |
| Base source | `feature-first-commit` | the code segment's `base` route |
| Renderer mode | `renderer: text` | the code record's header marker |
| Changed / judged / skipped / gap files | 598 / 26 / 572 / 0 | copied field by field from the record's coverage receipt block |
| Segment verdict | `not-evaluated` | a non-conclusion with 0 coverage gap: declared legal skips earn no coverage credit; the code-path set is fully judged |
| Gate verdict | `allow` | `report --summary --file` exits 0; 0 blocking entries |
| Findings | 0 blocking · 1 important (answered in its note) · 2 suggestions · 3 nitpicks · 1 question · 2 praise | `code-review.md` § Review 意见 |
| Uncommitted scope | this run's own records only (the two archives at reading time); no product file uncommitted | disclosed in the record's blockquote above the receipt |
| Record | `.specify/specs/113-surface-interface-classification/code-review.md` | written (triage `run`) |
| Archive | `.specify/specs/113-surface-interface-classification/code-review-r1.md` | this run's rotation |
| Capture | skipped — `hat=framework` (root owns framework source directories) | `capture` step output |

**Round-2 code readings.** The code-path set is unchanged from round 1 (`git diff --stat 47f4ab668..f9cb64106
-- '*.py' '*.sh'` is empty): the repair touched no product code, test, template or skill, so every round-1
code item was re-verified at its locus rather than re-derived — the important item (C-206 `lookup` takes
`matches[0]`; unit_id unique only per layer) was re-confirmed with the external/internal name intersection
measured at 0 (18 external / 43 internal skills), and answered as a follow-up candidate outside this
feature's scope. The three nitpicks are still present at their recorded lines; the two praise items stand.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | requirements.md, plan.md, research.md, data-model.md, contracts/ (6 files), quickstart.md, feature-ref.md, tasks.md, checklists/ (2 files), verification.md | derived per slice from the stage rules and `plan.md` § Project Structure |
| Coverage line | 10 / 10 | all expected members present |
| Missing members | none | — |
| Segment verdict | `pass` | no P0; the two round-1 evidence defects in this set are closed by measurement |

The repair delta touched feature artifacts and evidence only, so the un-repaired round-1 artifact findings
persist unchanged; F5 closed because its proposed fix (name the additive delivery in the verdict) landed.
Verification measurements this round:

- **F5 closure**: `machine-contract-diff.txt` § Verdict now reads "The single expected delta is the
  feature's own declared additive delivery: every one of the 33 command templates gains exactly one
  frontmatter key, `classification: external` … named here as expected delivery — not a contract change",
  followed by "no other flag, exit code, schema or frontmatter key changed" — true as written; DoD-6
  (`tasks.md:22`), T044 (`tasks.md:312`) and `verification.md` SC-005 carry the same reading.
- **F2 / F15 (open)**: `test-evidence/verification-input.md:18` still names only
  `tests/contract/test_surface_interface_declarations.py` for SC-002, and line 20 still records `24 passed`;
  the derived carrier (`verification.md` SC-002/SC-004 rows) names both commands and the re-measured 26.
  The input is the implement stage's historical record and was not rewritten (disclosed).
- **F3 / F4 (open)**: `tasks.md` T049 (line 317) and DoD-7 (line 23) carry the same wording round 1 quoted;
  the closure checker passed because the carrier, not the task wording, supplies the RS rows.

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `560efa11bde1e596d07a7d522feb304121a809ab` | the resolved diff base |
| Head commit | `f9cb641061431daabe5afd2ecd14083aba3286e8` | the run-start `HEAD`, fixed for the run |
| Base source | `feature-first-commit` | the code skill's `base` route |
| Smoke command | `env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_humanize_session_summary.py -q` | recorded verbatim; this review's own re-run |
| Smoke exit code | 0 — `5 passed in 6.25s` | this review's re-run |
| Smoke evidence path | `.specify/specs/113-surface-interface-classification/test-evidence/review-round2-smoke.txt` (exists, non-empty) | written after the run |
| Scope verdict | Clean: the repair delta `5df061bc1..f9cb64106` touches 13 files, all under `.specify/` (the registry row, the feature detail, `tasks.md`, `verification.md`, nine `test-evidence/` records); `git diff --name-only 47f4ab668..f9cb64106 -- templates/ skills/ shared/ src/ scripts/ tests/` is empty — no product code, test, template or skill changed | this segment's reading |
| Regression verdict | The 10-file targeted set re-ran at the current tree: `9 failed, 361 passed, 1 skipped` (exit 1); all 9 failing names lie inside the 10-name pre-change baseline, one baseline name now passes (`test_wc13_stage_class_pin_remeasured`), zero new names | `review-round2-regression.txt`, `review-round2-regression-failed-names.txt` |
| Segment verdict | `pass` | no P0, no P1 |

Round-1 P1 finding F6 is closed on this tree — the committed name list was measured against its own
transcript: 220 ids on both sides, zero name-level difference after stripping the five transcript lines'
truncated message suffixes (`full-final-names.txt`; `full-suite-repair.txt`; 220 failed / 10550 passed /
3 skipped).

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written before the flip) | `Implemented` | `.specify/features.md` row 113 and `.specify/features/113-surface-interface-classification.md:6` |
| `final_path` record, copied verbatim (7/7) | pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2 | `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/113-surface-interface-classification --repo . --feature-detail .specify/features/113-surface-interface-classification.md --feature-registry .specify/features.md --json` (`test-evidence/review-round2-arc.json`, EXIT=0) |
| Checker verdict and completion conditions | `accept`; `every_final_path_pass=true`, `no_open_rows=true`, `smoke_record_pass=true`, `status_row_per_criterion=true`; tasks closed 49 / deferred 0 / in_progress 0 / open 0; one smoke record, exit 0, evidence exists | same run |
| Comparison verdict | `agree` | checker `accept`; claimed status `Implemented` |
| Failed condition, on refusal | none | no refusal |

### 2.5 Status Transition Record (the one gate this run judges)

| # | Condition (owner: `templates/feature-details-template.md` § Canonical Status State Machine; cited, not restated) | Reading | Met |
|---|---------------------------------------------------------------------------------------------------------------|---------|-----|
| 1 | every deferred task resolved or explicitly waived | ARC tasks: closed 49 / in_progress 0 / deferred 0 / open 0; zero `[~]` rows; no waiver | yes |
| 2 | review evidence produced | `review.md` (this file, round 2) + `code-review.md` (round 2) on disk | yes |
| 3 | the current code-segment record has no `blocking` entry | `blocking_entries=0`; gate `allow` | yes |
| 4 | no `final`-path criterion in `blocked` / `deferred` / `fail` without a naming user waiver | `final_path`: pass 2 / total 2; all other buckets 0; no waiver involved | yes |

**Transition performed** at 2026-11-28 on both carriers: `.specify/features.md` row 113 and
`.specify/features/113-surface-interface-classification.md` (header `**Status**`, Status Tracking, Latest
Review). Post-flip checker re-run: `claimed_status: Ready for Review`, `verdict: accept`, `final_path`
pass 2/2 (`test-evidence/review-round2-arc-postflip.json`). Recorded here; no push.

## 3. Carried Findings (with quoted evidence)

Full finding forms (location, quote, proposed fix) live in `review-r1.md` § 3 for F1–F20; the excerpts below
keep this report self-contained for the open set.

**F2 — SC-002's evidence command cannot reproduce its two-limb claim (P1, open).**
`test-evidence/verification-input.md:18`: `| SC-002 | final | **pass** | SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q | 12 passed … humanize fixture legs … green … |` — the named command collects only the declaration guard; the two humanize legs live in another file. Fix (REC-113-02).

**F3 — the acceptance input omits the in-scope RS joint-acceptance rows (P1, open).**
`tasks.md:317` (T049): `re-run the boundary audit (…), record SC-001…SC-006 status/command/evidence pointers` — no RS joint-acceptance obligation; the round-1 first closure run blocked on four `runtime-dependency-not-owned` reasons. Fix (REC-113-03).

**F4 — DoD/GATE demand a smoke record per final criterion; the schema admits exactly one (P1, open).**
`tasks.md:23` (DoD-7): `final 路径判据（SC-002、SC-003）记 pass 并带 smoke 记录（smoke_command= / smoke_exit_code=0 / smoke_evidence_path= 存在且非空）` — a faithful derivation had to drop one of the two records. Fix (REC-113-04).

**F7 — the declaration guard forbids the explicit override C-308 permits (P1, open).**
`tests/contract/test_surface_interface_declarations.py:160`: `if kind != EXPECTED_KIND[name]:` with one fixed kind per trigger across all 51 external surfaces; C-302 closes the kind set but fixes no mapping, and C-308 allows an explicit override. Fix (REC-113-07).

**F8 — three analyze rounds and three repair rounds were needed for gaps the tasks gate could have caught (P1, open).**
`.specify/state/113-surface-interface-classification.md:156`: `verdict: NOT-READY — 3 HIGH (C-01 test_finding_kinds_closed 无编写行; C-02 test_internal_docs_presentation 无编写行; C-03 SC-002 抽样腿无协议/无执行行)` — a clause-to-writing-row check would have caught two of the three. Fix (REC-113-08).

**F9 — SC-004's wording does not name the documented host-discovery limit (P2, open).**
`requirements.md:175`: `全部 internal 表面都有程序化契约文档且不在人读入口清单中；人类误触 fail-closed 指路通过测试。` — true for Spec Kit's own entry list; the per-tool `skills` symlinks' host-side discovery (`.specify/skills.md:17`) is not named. Fix (REC-113-09).

**F10 — FR-003 lists `来源` as an inventory field; the Key Entities say it is not a field (P2, open).**
`requirements.md:130`: `系统 MUST 提供单一、可派生的表面清单视图（表面、类型、分类、来源）` while `requirements.md:149` says the source is carried by path and layer and is not a separate field; the model and engine emit `path`/`layer`. Fix (REC-113-10).

**F11 — the assumption range is stale after A-09 (P2, open).**
`plan.md:5`: `(18 FR / 6 SC; Assumptions A-01…A-08; three clarify rulings recorded 2026-11-28)` — requirements defines A-09; the same line also cites `constitution v1.20.0` while the file is v1.21.0. Fix (REC-113-10).

**F12 — the Constitution Check claims the form avoids 94 boilerplate copies; the 43 blocks are stamped identical (P2, open).**
`plan.md:57`: `the standard declaration forms avoid 94 copies of boilerplate` — the landed 43 internal blocks carry byte-identical `invocation` (path aside), `outputs` and `failure` lines. Fix (REC-113-10).

**F13 — SC-001 names a CI collection channel that does not exist in the checkout (P2, open).**
`requirements.md:181`: `在 CI 与本地同一命令下采集` — no pipeline file exists in the repository. Fix (REC-113-10).

**F14 — the plan's test inventory omits the equivalence test (P2, open).**
`plan.md:132`: `tests/contract/test_surface_interface_contract.py     # owner/marker/checker/distribution guards` — the list omits `tests/contract/test_marker_migration_equivalence.py`, the file C-505 cites as zero-divergence evidence. Fix (REC-113-10).

**F15 — SC-004's count is stale against the final tree (P2, open).**
`test-evidence/verification-input.md:20`: `24 passed` — the row's named command now collects 26; the derived carrier records the re-measured 26 (`review-sc004-pair.txt`). Fix (REC-113-02).

**F16 — the task row calls `.qoder` frontmatter two-key; it is one-key (P2, open).**
`tasks.md:311` (T043): `each tool's frontmatter format is unchanged (.qoder two-key, the other three none)` — the base and current copies are one-key plus the marker-line token. Fix (REC-113-10).

**F17 — the quickstart-run record's executed/disclaimed partition does not match the page (P2, open).**
`notes/quickstart-run.md:4`: `The four executed inspections were re-run against the landed tree; the four disclaimed scenarios now run against the landed artifacts` — quickstart.md labels S-1 and S-7 executed, S-2…S-6 disclaimed, S-8 mixed. Fix (REC-113-10).

**F18 — the stage runner's pid/heartbeat/status lines lose run attribution; the watch window does not exit on this host (P2, open).**
`.specify/state/113-surface-interface-classification.md:57`: `stage-runner.sh 的 pid/heartbeat/status 行不带 run=，而 watch-target.sh 在传 --line-id/--run-id 时要求 line+run 同时匹配才判 own；结果 pid 被丢弃、判 pid-missing(NO_SIGNAL)`; lines 70-71 record the `--window 120/240` non-exit on this host. Fix (REC-113-11).

**F19 — `EXCEPTION_LIMBS` has two definition points (P2, open).**
`scripts/python/script_interface_cli.py:139`: `EXCEPTION_LIMBS = ("path-exists", "under-external-skill", "four-columns-present")` — re-declared at `scripts/python/script-interface-check.py` (~line 2436); still two definition points. Fix (REC-113-13).

**F20 — the ARC comparison vocabulary has no "accept + pre-Implemented claim" case (P2, open).**
`templates/review-template.md:294`: `` `agree` when the checker's verdict is `block` and the claim is already `Blocked`/`Planned`, or when `accept` agrees with the claim; `refused` when the verdict is `block` and the claim is `Implemented`/`Ready for Review`, or when `F-ACCEPTANCE` fires `` — this round's state adds no new case (claim `Implemented`, checker `accept` → `agree` by the existing rule); round 1's improvised case stays unencoded. Fix (REC-113-12).

## 4. What Worked — Preserve (Brief)

- The repair landed exactly the missing gate product and nothing else: `verification.md` present, checker
  `accept` with all four completion conditions true, 49/49 task rows closed, exactly one smoke record — the
  F1 occurrence is closed by a checkable product, not by a statement.
- F5's fix corrected the verdict's own body instead of the measurements: the declared additive delivery is
  now named where the contract claim lives, and DoD-6/T044/SC-005 read the same sentence.
- F6's fix rebuilt the name list from one transcript and proved the match (220 = 220, zero name-level
  difference) — the "single-run evidence" discipline applied to its own artifact.
- The repair's scope discipline held: zero product code, test, template or skill changed, so the round-1
  code judgments remain valid against an unchanged code tree, and the targeted regression reproduced the
  round-1 reading exactly (9 failed / 361 passed; zero new names).
- Round-1's blocking findings were re-adjudicated one by one (closed / carried), and every carried item
  keeps its quoted evidence and its registered recommendation id.

## 5. Round-2 Process Observations (uncounted — no new identifiers coined)

1. **The repair round executed a transition owned by `/speckit.implement`.** The driver dispatched a
   review-repair brief, and closing F1 required landing `Planned → Implemented` — an implement-owned
   transition — inside that brief. The repair disclosed it (`review-repair-20261128.md`) and applied the
   existing four gate conditions with the checker's verdict as evidence, which is the product round 1 asked
   for; the structural fix (a hard implement close-out gate, REC-113-01) remains open. This is the third
   occurrence of the same shape (106, 107, 113).
2. **Non-interactive-path friction in `git-delta-review.sh receipt`.** Omitting `--spec` makes `receipt`
   fall back to the trunk tier and resolve a base far outside the feature range, then exit 2 on an
   out-of-range binary. The step list shows `--spec` for steps 1–2 but not for step 4's signature; one
   failed invocation this round, no data harm. Candidate for a future non-interactive-path usability fix.
3. **Stale enumerations survive in the artifacts the repair did not touch.** `plan.md:5` still cites
   constitution v1.20.0 against v1.21.0 — the same family as F11, folded under REC-113-10 rather than
   coined as a new id.
4. **The round-1 detail entry's record pointers are corrected by this round's carrier update.** The
   round-1 Latest Review entry names `review.md`/`code-review.md`, which this rotation renames to
   `-r1`; the entry is updated to the archive paths in the same edit as this round's entry.

## 6. spec-kit / SDD Improvement Recommendations (carried — IDs coined in round 1)

| ID | Target | Source | Round-2 status |
|----|--------|--------|----------------|
| REC-113-01 | hard implement close-out gate (`templates/commands/implement.md`, implement skill Step 9, driver U4) | F1 | open (occurrence closed) |
| REC-113-02 | verification rows name the commands that produce their claims (`templates/verification-log-template.md`, implement Step 9) | F2, F15 | open |
| REC-113-03 | RS joint-acceptance rows in the closure input (`templates/verification-log-template.md`, implement Step 9) | F3 | open |
| REC-113-04 | one feature smoke record, stated once (`templates/tasks-template.md`, `templates/commands/tasks.md`) | F4 | open |
| REC-113-05 | zero-regression verdicts name the feature's additive deltas (tasks template DoD-6/T044 wording, implement evidence rule) | F5 | open (occurrence closed) |
| REC-113-06 | full-suite evidence from one run (implement skill Step 8, `single-run-evidence.md`) | F6 | open (occurrence closed) |
| REC-113-07 | align the declaration guard with the override latitude (owner page § 6, declaration guard) | F7 | open |
| REC-113-08 | a clause-to-writing-row task gate (`validate-tasks.py`, `pre-analyze-check.py`) | F8 | open |
| REC-113-09 | SC-004 names the documented host-discovery limit (feature requirements, owner page § 7) | F9 | open |
| REC-113-10 | one-source-of-truth cleanup of stale enumerations (feature artifacts, plan/requirements templates) | F10–F14, F16, F17 | open |
| REC-113-11 | stage-runner watch attribution (`stage-runner.sh`, `watch-target.sh`) | F18 | open |
| REC-113-12 | complete the ARC comparison vocabulary (`templates/review-template.md`, `templates/commands/review.md`) | F20 | open |
| REC-113-13 | one definition of `EXCEPTION_LIMBS` (`script_interface_cli.py`, `script-interface-check.py`) | F19 | open |

## 7. Priority Roadmap (carried, next first)

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | REC-113-01 — hard implement close-out gate | `templates/commands/implement.md`, implement skill Step 9, driver U4 | F1 |
| P1 | REC-113-02 — evidence rows name producing commands | `templates/verification-log-template.md`, implement Step 9 | F2, F15 |
| P1 | REC-113-03 — RS joint-acceptance in the closure input | `templates/verification-log-template.md`, implement Step 9 | F3 |
| P1 | REC-113-04 — one smoke record | `templates/tasks-template.md`, `templates/commands/tasks.md` | F4 |
| P1 | REC-113-05 — verdict names additive deltas | `templates/tasks-template.md`, implement evidence rule | F5 |
| P1 | REC-113-06 — single-run full-suite evidence | implement skill Step 8, `single-run-evidence.md` | F6 |
| P1 | REC-113-07 — guard vs override latitude | owner page § 6, declaration contract/guard | F7 |
| P1 | REC-113-08 — clause-to-writing-row gate | `validate-tasks.py`, `pre-analyze-check.py` | F8 |
| P2 | REC-113-09 — SC-004 wording | feature requirements, owner page § 7 | F9 |
| P2 | REC-113-10 — one-source cleanup | feature artifacts, plan/requirements templates | F10–F14, F16, F17 |
| P2 | REC-113-11 — runner attribution | `stage-runner.sh`, `watch-target.sh` | F18 |
| P2 | REC-113-12 — ARC comparison case | `templates/review-template.md`, `templates/commands/review.md` | F20 |
| P2 | REC-113-13 — one `EXCEPTION_LIMBS` | `script_interface_cli.py`, `script-interface-check.py` | F19 |

## 8. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path as a parenthetical supplement where the recommendation table above omits it; the full target forms live in `review-r1.md` § 5 and the register rows; no new recommendation id was coined this round.
- [x] Every open finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document; the round-1 record is cited by path for full forms only.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] P0 validation status is stated explicitly: no P0 findings in this round; the P0 independent-validation pass is vacuously satisfied. Round 1's P0 (F1) was independently confirmed then and is closed here by a measured product.
- [x] The status transition is recorded with its four condition readings (§ 2.5) and no condition was waived.

## 9. Feedback

Please share the contents of this document with the spec-kit framework developers.