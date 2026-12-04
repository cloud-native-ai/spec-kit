# Specification-Driven Development (SDD) Process Review Report: Pinning Methodology — 钉住方法论

> **Audience**: spec-kit framework maintainers.
> **Purpose**: Identify concrete problems and improvement targets in spec-kit templates, command prompts, automation, and workflow as exposed by this feature's SDD lifecycle.
> **Intentionally problem-first**: this report omits long narrative summaries of artifact contents. If a sentence describes the feature instead of identifying a process gap, it does not belong here.

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 120 |
| Requirement Key | `120-pinning-methodology` |
| Requirement Name | Pinning Methodology（钉住方法论） |
| Related Feature | 120 Pinning Methodology（钉住方法论） |
| Repository | spec-kit |
| Repository URL | `origin` = `git@github.com:github/spec-kit.git` (the UPSTREAM; the work remote would be `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`), but no remote contains this commit |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains HEAD` is empty — the commit is unpushed; cite absolute paths + `git show <sha>:<path>` instead of URLs |
| Branch | `120-pinning-methodology` |
| Commit SHA | `e2a40e737ff8fb631c8d33a2467663e9e5dca1c2` (short: `e2a40e737`) |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit` |
| Review Date | 2026-12-04 |
| Reviewer (Agent) | Qoder CLI unattended SDD line-120 review-stage executor |
| Environment | Linux 5.10.134-15.2.al8.x86_64 · bash 4.4.20(1) · Python 3.11.11 · pytest 8.4.2 · git 2.43.5 |
| spec-kit Source Snapshot | this repository @ `e2a40e737` (self-hosting checkout; framework sources `shared/`, `skills/`, `templates/`, `tests/`) |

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
| verification.md | 37 | `.specify/specs/120-pinning-methodology/verification.md` | red-run record + SC-001…SC-008 status bullets + checkpoints |
| checklists/requirements.md | 44 | `.specify/specs/120-pinning-methodology/checklists/requirements.md` | requirements-stage quality checklist |
| checklists/requirements-quality-2026-12-03.md | 92 | `.specify/specs/120-pinning-methodology/checklists/requirements-quality-2026-12-03.md` | dated 40-CHK requirements-quality checklist |
| test-evidence/ | 90 files | `.specify/specs/120-pinning-methodology/test-evidence/` | stage evidence: stage-status rows, frozen baselines, red-first capture, SC readings |
| review.md | this file | `.specify/specs/120-pinning-methodology/review.md` | this report |
| code-review.md | record | `.specify/specs/120-pinning-methodology/code-review.md` | code-segment record (its own six-level family) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | 2026-12-02 requirements: spec, quality checklist, glossary proposal | commit `27b23e323`; state spine § U2 requirements | none |
| 2 | 2026-12-02 clarify: Feature 120 registered `Draft`; five self-adjudications | commits `23574fdbe` / `48d8f9831`; requirements § Clarifications | none |
| 3 | 2026-12-02 plan: plan set + registry `Draft → Planned` | commits `9229bd0ca` / `954d32e26`; `test-evidence/plan-stage-status.jsonl` | none |
| 4 | 2026-12-03 tasks: 35 tasks, 44 clauses claimed once, coverage baseline frozen | commit `fdfc77cc2`; `tasks-validator.txt` | none |
| 5 | 2026-12-03 checklist: dated 40-CHK requirements-quality checklist | commit `b3cc338cf` | none |
| 6 | 2026-12-03→04 analyze gate: rounds 1–8 plus repair loops 1–7; gate cleared at round 8 (0C/0H; five certification-surface M/L items disposed into implement) | `test-evidence/analyze*-report.md`, `repair*-stage-status.jsonl`, commits through `bb6fd624e` | none within the declared gate; friction datum: eight full re-checks were needed before the gate cleared |
| 7 | 2026-12-04 implement: 35/35 tasks closed; three guard modules red-first (73/81 red); smoke 81 passed; 13 artifact commits | commits `8f8780fd9`…`16ebe37d6`; receipt `.specify/retention/closeout/20261204T025200Z-r20261202T111000Z-120a-implement.md` | **yes — see F1/F2**: GATE-4 was satisfied by reading the bullet-form verification.md; `closure-acceptance-check.py` was never run |
| 8 | 2026-12-04 registry flip `Planned → Implemented` | commit `16ebe37d6`; `.specify/features.md` row 120; detail `**Status**: Implemented` | **yes — see F4**: the flip landed without an `accept` verdict |
| 9 | 2026-12-04 records + engine settle of two prior session records | commits `cf1dffe7e`, `e2a40e737`; mixed-slice disclosure in the implement receipt | disclosed, none |
| 10 | 2026-12-04 review (this run): base `2fff18337`…head `e2a40e737`; 84 files judged; smoke re-run 81 passed rc 0; targeted set zero new failures; code record `blocked`; ARC `block` → transition refused | this report; `code-review.md`; `test-evidence/review-smoke.txt`, `review-targeted-run.txt` | review performed as prescribed; the refusal is the finding |

## 2. Findings Summary

> The `P0`/`P1`/`P2` family is owned by `skills/internal/review-sdd-process/SKILL.md` § Severity Vocabulary; the definitions below are the report template's own table. The artifact and implementation slots' findings (F3–F5) roll up here, per their slot rule. The code segment's findings use the **six-level** family owned by `skills/internal/code-review/SKILL.md`, live in `code-review.md`, and are NOT counted here — no conversion, mapping or merged score exists between the two families.

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 3 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 1 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 0 |
| Workflow | 3 |
| Documentation | 2 |

**P0 validation disclosure**: the same-author gate did **not** fire — every reviewed artifact predates this session (produced by prior stage executors). Detection was therefore not delegated under the gate; the two judgement-based P0 findings (F1, F3) were nevertheless sent to one fresh-context read-only validation subagent, which returned `confirm` for both (`confirm 2 / downgrade 0 / reject 0`, 0 anomalies). F4 is a deterministic restatement of the closure checker's verdict, not a judgement.

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2fff18337a440182aca049c3e861d7b4ef8e0a09` | the resolved diff base |
| Head commit | `e2a40e737ff8fb631c8d33a2467663e9e5dca1c2` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code segment reported |
| Renderer mode | `renderer: text` | the code record's header marker |
| Changed / judged / skipped / gap files | 84 / 84 / 0 / 0 | copied from the record's coverage receipt block |
| Segment verdict | `blocked` | one of the four closed values the `code-review` skill owns |
| Gate verdict | `blocking-unresolved` | the merge-gate verdict (`report --summary --file`) refuses: 1 `blocking` entry |
| Reason, when one applies | none | mandatory only for `not-applicable` / `not-evaluated` |
| Uncommitted scope | 5 uncommitted paths disclosed, not reviewed, no conclusion over them: `.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt`, `.specify/trigger/index.json` (both pre-existing dirty), plus this stage's three evidence files (`.specify/specs/120-pinning-methodology/test-evidence/review-smoke.txt`, `review-targeted-run.txt`, `review-current-failed.txt`); the same sentence lives in `code-review.md` | disclosed, never concluded over |
| Record | `.specify/specs/120-pinning-methodology/code-review.md` | written (triage value `run`) |
| Archive | `none` | first run |

The code record carries one `blocking` entry (verification.md:20 — the acceptance record is unreadable by the owner checker) and one `important` entry (the framework-map rows are not resolution-asserted against contract C-40). The findings live in `code-review.md` and are read there.

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `requirements.md`, `plan.md`, `tasks.md`, `contracts/` (6 files), `data-model.md`, `quickstart.md`, `verification.md`, `research.md`, `feature-ref.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-03.md`, `test-evidence/` | derived from the standard spec stage plus `plan.md` § Project Structure |
| Coverage line | 12 / 12 | present members / expected members |
| Missing members | none | — |
| Segment verdict | `blocked` | one expected member exists but fails its own contract |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P0 | `.specify/specs/120-pinning-methodology/verification.md` | 20 | none (line present) | F3 — the acceptance record is outside the canonical verification schema: zero `SC-NNN_status=` rows (statuses exist only as bullets, lines 20–27); the smoke record is embedded in line 23's bullet with a leading `SPECKIT_PYTHON=` assignment; no `RS-004_joint_acceptance=` / `RS-005_joint_acceptance=` rows for the two `in-scope` runtime rows. The owner checker returns `block` (pass 0 / total 4) and the four reasons listed in §2.4. |
| P2 | `.specify/specs/120-pinning-methodology/checklists/requirements-quality-2026-12-03.md` | 1 | none (line present) | F5 — the title says 「钉住 × 指令遵从度统一」 while the requirements and the feature detail use the canonical name 「提示遵从度评价」; `checklists/requirements.md:1` carries the same alias. |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2fff18337a440182aca049c3e861d7b4ef8e0a09` | the resolved diff base |
| Head commit | `e2a40e737ff8fb631c8d33a2467663e9e5dca1c2` | the run-start `HEAD`, fixed for the run |
| Base source | `explicit` | the resolution tier the code skill's `git-delta-review.sh` reported |
| Smoke command | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q` | recorded verbatim; re-run by this segment at `e2a40e737` |
| Smoke exit code | 0 | the integer the command returned |
| Smoke evidence path | `.specify/specs/120-pinning-methodology/test-evidence/review-smoke.txt` | exists and is non-empty (81 passed) |
| Scope and regression verdict | The delivered surfaces (owner page / guidance / pattern set + mirrors, ambient section 42/43, four wiring pointers + per-tool copies, framework-map rows, 109 one-line containment, three guard modules) are exactly the tasks' scope; mirrors `cmp`-identical, `regen --check` rc 0, container-audit delta 0/0, targeted rerun 3 pre-existing failures only, zero NEW failure names. The acceptance-record defect (below) and the registry claim defect are the only correctness gaps found. | the segment's own reading |
| Segment verdict | `blocked` | one correctness finding, P0 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `.specify/specs/120-pinning-methodology/verification.md` | 20 | none (line present) | F4 (with F3) — the delta's acceptance evidence is not what the owner gate produces: GATE-4's recorded conclusion ("four `final` rows `pass` + smoke keys present") cannot be reproduced from the committed artifact, and the status claim landed without an `accept` verdict. |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | the bound feature detail's claim / registry row, copied |
| `final_path` record, copied verbatim (7/7) | pass 0 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 4 · total 4 | `scripts/python/closure-acceptance-check.py --json`, never recomputed here |
| Comparison verdict | `refused` | `agree` or `refused` |
| Failed condition, on refusal | The checker's verdict is `block` with reasons `zero-final-path-pass`; `runtime-dependency-not-owned: RS-004`; `runtime-dependency-not-owned: RS-005`; `status-claims-implemented-but-blocked` — and the `pass` bucket reads zero while the claim reads `Implemented` | named, not merely "the transition was refused" |
| Fixed item, on refusal | `F-ACCEPTANCE` at `P0` | spelled exactly; `none` otherwise |

**Status transition `Implemented → Ready for Review`: REFUSED.** The four conjunctive conditions owned by `templates/feature-details-template.md` § Canonical Status State Machine:
(a) every deferred `[~]` task is resolved or waived — **holds** (35 `[X]`, zero `[~]`);
(b) review evidence produced — **holds** (this file and `code-review.md`);
(c) the current code-segment record contains no `blocking` entry — **fails** (1 `blocking` entry in `code-review.md`);
(d) no `final`-path criterion sits in `blocked`/`deferred`/`fail` without a waiver — **not satisfiable as claimed**: the machine record carries no status rows at all (`unknown` 4/4), and ARC's zero-`pass` refusal independently forbids the flip.
The claimed status is left unchanged at `Implemented` (a refusal is not a downgrade). Named refusal literal: `blocking-unresolved`.

## 3. Findings (Problems & Improvement Targets)

### F1 — The implement stage landed `Implemented` without running the owner closure checker

- **Severity**: P0
- **Category**: Workflow
- **Location**: `.specify/specs/120-pinning-methodology/verification.md`; `.specify/retention/closeout/20261204T025200Z-r20261202T111000Z-120a-implement.md` (GATE-4 row); `templates/commands/implement.md` lines 59–61
- **Evidence** (verbatim quote):

  ```
  - **Closure verdict before the flip**: run `python3 scripts/python/closure-acceptance-check.py --spec-dir <REQUIREMENTS_DIR>` from the repository root before landing the status. … On `block`, land `Blocked` (recording the emitted reasons in `REQUIREMENTS_DIR/verification.md`) and MUST NOT write `Implemented` …
  - **The status claim is a gate product, never a stage self-assessment**: the registry row (`.specify/features.md`) and the feature detail's `**Status**` line are **read-only** to this stage until the checker has returned `accept` for the tree being closed. …
  ```

  The implement receipt records the substitute check instead: "GATE-4 four `final` rows `pass` + smoke keys present". A grep over the implement records and the state spine finds **zero** occurrences of `closure-acceptance-check`; the checker run by this review on the same tree (`git diff 16ebe37d6 -- verification.md` empty) returns `verdict: block`.
- **Why it's a problem**: the single owner program that decides whether a feature may be called `Implemented` was bypassed, and the status flip rode an ad-hoc reading. The registry and the detail now assert a state the acceptance record cannot support — the exact "hand-written `Implemented` that no `accept` verdict backs" the command names. This is the recurrence of open REC-113-01 / REC-114-01.
- **Proposed fix**: re-run the checker on the closing tree; canonicalize `verification.md` (F3) until the verdict is `accept`, or land `Blocked` with the emitted reasons per the command's rule. Mechanically: make GATE-4 carry the checker command as its check (REC-120-01) so no reading can substitute for it.

### F2 — The GATE-4 instance dropped the template's evidence-carrier clause, and the record was written in an ad-hoc bullet form

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/120-pinning-methodology/tasks.md` line 33; `.specify/specs/120-pinning-methodology/verification.md` lines 20–27
- **Evidence** (verbatim quote):

  ```
  - GATE-4: final 路径成功判据 + smoke 记录 — check: `verification.md` 中 `**Path**` 为 `final` 的 SC-001…SC-004 全部 `pass`，且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备 …
  ```

  `templates/tasks-template.md` line 83 states the same gate as "every criterion whose `**Path**` marker reads `final` has `SC-NNN_status=pass`". The instance paraphrased the carrier away and the run then wrote the statuses as bold bullets (`- **SC-001** · **Path**: final · **Status**: pass · …`), which the closure judgement reads as no row at all.
- **Why it's a problem**: a gate row that does not name the machine-readable carrier is executable by reading; the paraphrase is the mechanism by which F1 passed every self-check. Every future tasks instance generated with the same looseness pays the toll.
- **Proposed fix**: the generated GATE-4 row MUST reproduce the template's carrier clause verbatim (`SC-NNN_status=pass`) and the closure-checker command; the instance-level paraphrase is a defect to reject at tasks validation (REC-120-01).

### F3 — `verification.md` is outside the canonical verification schema

- **Severity**: P0
- **Category**: Documentation
- **Location**: `.specify/specs/120-pinning-methodology/verification.md` line 20 (statuses also lines 21–27; smoke fields line 23)
- **Evidence** (verbatim quote):

  ```
  - **SC-001** · **Path**: final · **Status**: pass · command=`bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py -k "(not guidance and not pattern) or anti_pattern"` (49 passed) · evidence=`test-evidence/us1-green.txt`, `test-evidence/sc001-sc002-mutation-drill.txt`
  - **SC-004** · **Path**: final · **Status**: pass · command=… · smoke_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh … · smoke_exit_code=0 · smoke_evidence_path=.specify/specs/120-pinning-methodology/test-evidence/smoke.txt · …
  ```

  `grep -cE '^SC-[0-9]{3}_status=' verification.md` = **0**. The checker result: `final_path` = pass 0 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 4 · total 4; `smoke.present=false`, `records=0`.
- **Why it's a problem**: the declared carrier's rule is explicit — "THE KEY=VALUE BLOCK IS THE RECORD; A TABLE IS A VIEW OF IT … a `pass` written only into a Markdown table row is read as NO ROW AT ALL (`unknown`, never `pass`)". The feature's entire acceptance state is therefore unreadable by the one program that decides it; `verification-input.md`'s own sentence "verification.md carries the machine-checked SC rows" is false as written. The missing `RS-004_joint_acceptance=` / `RS-005_joint_acceptance=` rows add two independent `runtime-dependency-not-owned` reasons.
- **Proposed fix**: emit, in `verification.md`, one `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=` block per criterion (statuses drawn from the six-value set), the three smoke keys as line-anchored `key=value` with no leading environment assignment, and one `RS-NNN_joint_acceptance=` row per `in-scope` runtime row; keep the human bullets as a view derived from the block; then re-run the checker.

### F4 — The registry row and the feature detail claim `Implemented` on a tree the owner checker refuses

- **Severity**: P0
- **Category**: Workflow
- **Location**: `.specify/features.md` line 125 (row 120, `Status` cell); `.specify/features/120-pinning-methodology.md` line 6
- **Evidence** (verbatim quote):

  ```
  | 120 | Pinning Methodology（钉住方法论） | … | Implemented | … |
  **Status**: Implemented
  ```

  The same tree returns checker `verdict: block`, `final_path.pass: 0`; both writes landed in commit `16ebe37d6` before any closure-checker verdict existed.
- **Why it's a problem**: the claimed status is the interface every downstream reader trusts; it is currently contradicted by the machine record the framework itself defines. A refusal that leaves the claim standing is exactly what `status-claims-implemented-but-blocked` names.
- **Proposed fix**: after F3's repair yields `accept`, re-assert `Implemented` with the verdict recorded in `verification.md`; if the repair cannot reach `accept`, land `Blocked` as the audit correction that cites the checker's reasons (the two carriers move together).

### F5 — Both checklist titles use the boundary feature's non-canonical name

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/120-pinning-methodology/checklists/requirements-quality-2026-12-03.md` line 1; `.specify/specs/120-pinning-methodology/checklists/requirements.md` line 1
- **Evidence** (verbatim quote):

  ```
  # Requirements-Quality Checklist: Pinning Methodology — 钉住方法论（钉住 × 指令遵从度统一）
  # Specification Quality Checklist: Pinning Methodology — 钉住方法论（钉住 × 指令遵从度统一）
  ```

  The requirements and the feature detail use '提示遵从度评价' throughout; analyze round 4 raised the same alias as G-07 and its repair touched the live titles but not these two files.
- **Why it's a problem**: two artifacts in the expected set name the boundary feature differently from its owner surfaces; a reader searching the canonical name misses them.
- **Proposed fix**: derive the checklist title's feature name from the registered feature record instead of free text (REC-120-03); correct both titles in the next touch of these files.

## 4. What Worked — Preserve (Brief)

- The red-first batch is a real temporal record: one run, 73/81 red, five-key block, full capture — and the guard modules' inverse-sample legs are genuine sensitivities, not tautologies.
- The container audit is a reproducible comparator: seven frozen lists, a single derivation implementation shared by the freeze step and the guard, delta 0/0 with an invented-member inverse sample.
- The 109 containment is decidable and honest: numstat 1/0, removal reproduces the byte baseline, and the second-line inverse leg is red.
- The distributed surfaces ride the existing mechanisms only — mirrors `cmp`-identical, per-tool copies regenerated byte-identically, framework-map rows, fresh-init fixture — with zero new machinery over FR-019's member set.
- Failure attribution stayed honest across the analyze gate: eight rounds plus seven repairs, gate cleared only at 0C/0H, dispositions labeled certification-surface vs substantive.

## 5. spec-kit / SDD Improvement Recommendations

> Group by target subsystem. Each recommendation names the exact file or section in the spec-kit repo to change and cross-references the source finding ID(s).

### 5.2 Command Prompt Improvements

- **REC-120-01 — GATE-4 names the closure checker; the flip records its payload** — Target: `templates/tasks-template.md` § Completion Gate GATE-4 row and `skills/internal/implement-feature/SKILL.md` § Pre-Status-Flip Gate. Change: the GATE-4 row's check is the checker command itself (`python3 scripts/python/closure-acceptance-check.py --spec-dir <REQUIREMENTS_DIR>` returns `accept`) in addition to the `SC-NNN_status=pass` and smoke clauses; the implement skill's Pre-Status-Flip step persists the checker's JSON payload next to the verification block and forbids the status flip and the `IMPLEMENT-DONE` sentinel without it. Source: F1, F2. Expected impact: removes the reading-based substitute that let a `block` tree claim `Implemented`; pays down open REC-113-01 / REC-114-01.

### 5.3 Automation / Script Improvements

- **REC-120-02 — Mechanical seeding of the verification block** — Target: `skills/internal/implement-feature/SKILL.md` § verification-log seeding and `scripts/python/` (new `verification-seed.py`, invoked through the existing implement setup). Change: render the `SC-NNN_status=…` / `RS-NNN_joint_acceptance=…` skeleton from `requirements.md` into `verification.md` before any result is filled, so the run edits values instead of inventing a format; the human table is generated from the block. Source: F2, F3. Expected impact: the ad-hoc-format class cannot recur, and the joint-acceptance rows exist by construction (pays down open REC-113-03 / REC-113-04).

### 5.4 Workflow Improvements

- **REC-120-03 — Checklist title takes the registered feature name** — Target: `skills/internal/create-checklist/SKILL.md` (title derivation). Change: read the feature name from the feature registry/detail instead of free text, and reject a title whose name disagrees with the bound feature record. Source: F5. Expected impact: removes the alias class from checklist artifacts.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | REC-120-01 — GATE-4 names the closure checker; the flip records its payload | `templates/tasks-template.md` GATE-4; `skills/internal/implement-feature/SKILL.md` Pre-Status-Flip Gate | F1, F2 |
| P1 | REC-120-02 — Mechanical seeding of the verification block | `skills/internal/implement-feature/SKILL.md`; `scripts/python/verification-seed.py` | F2, F3 |
| P2 | REC-120-03 — Checklist title takes the registered feature name | `skills/internal/create-checklist/SKILL.md` | F5 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: both judgement-based P0 findings were confirmed by one independent read-only validation subagent (`confirm 2 / downgrade 0 / reject 0`; 0 anomalies); the third P0 restates the deterministic closure-checker verdict.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.