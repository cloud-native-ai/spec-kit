# analyze repair-r2 — 126-analyze-report-persistence

- **Date**: 2026-12-23 (UTC)
- **Executor**: analyze repair-r2 (leaf executor; no driver dispatch, no state-spine write)
- **Workdir**: `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence`
- **Concurrency reading**: requested=24 / effective=1 / effective_reason=single-unit
- **Scope**: close the 2 still-open HIGH + 3 new HIGH confirmed by fresh-context verify-r1 (N-01 = a1-F001, a3-F002, N-02, N-03) plus associated MEDIUM M-01…M-05 as artifact-consistency / decidability fixes. Feature design is unchanged: round-`<NN>/` four-carrier files, stable ID `^[A-Z]-\d{2}$`, disposition closed set `open`/`fixed`/`deferred`/`rejected`, owner OSOT `shared/definitions/analyze-report-definitions.md`, checker interface `scripts/python/analyze-report-check.py`; range/architecture/FR-SC semantics not otherwise changed.
- **Authorities consulted**: `AGENTS.md`; `shared/guidelines/closed-set-claims.md`; `shared/guidelines/one-source-of-truth.md`; `shared/guidelines/fast-fail.md`; existing contracts/data-model/tasks/plan; `test-evidence/verbatim-baseline.json`; `test-evidence/verbatim-check.txt`; `test-evidence/analyze/verify-r1.md`.
- **Evidence**: `test-evidence/repair-r2-gates.txt` (all gates + independent N-01/N-02/N-03 recomputations).

## Blocking repairs (4/4)

### 1. N-01 / a1-F001 — FR-001 §2 window unified with baseline and SC-010 (closed)

- **Locations changed**: `requirements.md:233` (FR-001 comparison window rule), `requirements.md:366` (SC-010 criterion), `test-evidence/verbatim-baseline.json:6-8` (`window_rules`).
- **Fix**: replaced the contradictory window text (requirements-side "空白逐字计入，不做空白归一化" vs brief-side "去除首尾空行") with one extraction rule applied identically on both sides: ① line terminators normalized to `\n`; ② leading/trailing empty lines stripped (empty line = whole line with zero characters after line-terminator removal; only window-edge lines removed); ③ all remaining characters verbatim — internal blank lines, `> ` blockquote prefixes, leading/trailing/paragraph whitespace preserved, no other whitespace normalization. The window spans are unchanged: §1 = between `User description: "` and the next `"` (brief: after `## 1.` heading line up to `## 2.`); §2 = from `主题：` to before the next `## ` heading in the verbatim slice section (brief: from `主题：` to before the next `## ` heading). `verbatim-baseline.json` `window_rules` now states the same three-step rule for both sections and no longer says "no whitespace normalization" beside a stripped payload. SC-010 now requires extraction by the FR-001 normalized rule before char-diff and `sha256` comparison. The §1/§2 payload literals in `requirements.md` (lines 10-12, 49-55) were NOT modified.
- **After-repair reading (Gate 8, independent recomputation)**:
  - `section1 chars=113 sha256=f2fdae7b2e665f02ae9fdfb0fbe8fa7b825e4b292db18dd8d7745967a3bb737b equal_baseline_payload=True both_side_sha_equal=True`
  - `section2 chars=595 sha256=3c629a10a81a155f24083bbdd663896774eedbe0a0332487cb64d2a126ce5bf2 equal_baseline_payload=True both_side_sha_equal=True`
  - `naive_unstripped_section2 chars=597 sha256=79fa1e1a3b0c7caa8fe33dd98e645d7afe64c01d2c75bed82e9bb2d901b4c3ec` — the old literal reading that contradicted baseline; now excluded by FR-001 step ②.
  - FR-001 window rule present=True; baseline `window_rules` stripped-rule declared=True. Independent verifiers following FR-001 now get 595 / `3c629a10…` = baseline → SC-010 decidable.

### 2. a3-F002 — prior-round `fixed` without authoritative round + M-02 + M-05 (closed)

- **Locations changed**:
  - `contracts/ledger-records.contract.md:15` (C-11), `:17` (C-13), trace rows `:29,:31`
  - `contracts/digest-and-checker.contract.md:13` (C-18), `:15` (C-20), trace rows `:23,:25`
  - `contracts/guard-and-boundary.contract.md:11` (C-28(b)/(c))
  - `requirements.md:216` (Edge Case), `:247` (FR-009), `:254` (FR-013), `:273` (FR-020(b)/(c)), `:274` (FR-021), `:358` (SC-002)
  - `data-model.md:59` (E-5), `:77` (E-7), `:158` (Delta relation), `:170` (I-07), `:171` (I-08), `:174` (I-11), `:186` (V-02)
  - `quickstart.md:35-46` (S-2 items 4–6)
  - `tasks.md:150` (T003 b/c), `:176` (T009), `:190` (T012), `:191` (T013)
  - `feature-ref.md:82` (SC-002 evidence row)
- **Fix (pinned lifecycle; consistency completion of existing persistence intent, no new design direction)**:
  - **Authoritative round** = the first round in which the ID is declared `disposition: "fixed"` AND that round's digest entry verifies `match` via C-18; authoritative entry = that round's `digest.json` `entries[ID]`.
  - **Prior-round `fixed` without any authoritative round** (e.g., round 1 declared `fixed` with missing/stale/invalid digest): the retained row stays `status: "carried"`, `round: N+1`, disposition unchanged, and **counts Carried over (not Resolved)**; its round-N+1 `digest.json` MUST carry the most recent `fixed`-declaration round's entry verbatim if one exists, marked `unverified` (not `match`, not closure evidence); if that round had no entry (`missing-digest`), no entry is required; **this round MAY supply a new structurally valid digest entry**, and if C-18 verifies it as `match` this round becomes the **first authoritative round** (Resolved established this round); otherwise the row still counts Carried over.
  - **C-18 authority comparison**: with an authoritative round the carried entry MUST equal the authoritative-round entry verbatim and is verified against the current file; a differing entry that is not a re-anchor is `invalid` (not fixed); **re-anchor transition (M-05)**: a new structurally valid entry differing from the old authoritative entry that verifies `match` against the current file (typically after a later unrelated edit changed the anchored line) makes that round the **new authoritative round** (old authority superseded, Resolved restored), not `invalid`; the old verbatim entry against a changed line simply verifies `stale` until re-anchored. C-20/FR-021 require program verdicts for these branches.
  - **Three-bucket disjointness (M-02)**: New = first appearing this round (absent in prior round) — a new ID declared `fixed`+`match` in its first round counts only as New, not Resolved; Resolved = prior-round-existing IDs with this-round `fixed`+`match`, or authoritative-round carried rows still `match` / re-anchor `match`; Carried over = present both rounds without valid `fixed` evidence and disposition not `rejected`; retained `rejected` rows excluded from all three buckets. Explicit pairwise distinctions written into C-13 and FR-009.
  - **Per-state decidability of every prior-round closed row**: (1) authority + verbatim carried entry still `match` → Resolved; (2) authority + verbatim carried entry `stale` (anchor line changed) → Carried over, re-anchor with new valid+`match` entry restores Resolved; (3) authority + differing valid+`match` entry → re-anchor, Resolved, new authority; (4) authority + differing non-match/malformed entry → `invalid`, Carried over; (5) no authority + recent fixed-declaration entry → carried `unverified`, Carried over, optional new valid+`match` → first authority/Resolved; (6) no authority + no entry (`missing-digest`) → no carry entry required, Carried over, optional new valid+`match` → first authority/Resolved; (7) prior `rejected` → carried, no digest required, excluded from all three buckets.
- **After-repair reading**: clause_extract keeps 33 clauses continuous; validate-requirements 0/0; validate-tasks PASS; no residual "fixed row has no authority" unassigned branch remains in the active artifacts (grep of `无权威轮` across requirements/contracts/data-model/tasks/quickstart/feature-ref hits the aligned text only).

### 3. N-02 — allowed delta expanded to the already-sanctioned record/observer surface families (closed)

- **Locations changed**:
  - `requirements.md:365` (SC-009 allowed delta), `:378` (SC-009 Source classification)
  - `contracts/guard-and-boundary.contract.md:16` (C-33), trace row `:27`
  - `tasks.md:23` (DoD-6), `:37` (coverage header source note), `:76` (coverage row 36), `:257` (T026 pointer), `:260` (T029 classification)
  - consistency alignments: `plan.md:39` (Constraints), `:94` (Re-check ④), `:239` (证据落点类); `feature-ref.md:89` (SC-009 evidence row)
- **Fix**: allowed-delta is now the four-class union — ① `plan.md` § Expected Artifact Set 35 named members (guard literal pin), ② `.specify/specs/126-analyze-report-persistence/**` path family, ③ Wrap-up bookkeeping record families (`.specify/exec-quant/records/`, `.specify/feedback/`, `.specify/retention/closeout/`, `.specify/session/` — records produced by Run Determination / Exec Quant / Feedback Record, matching FR-004's sanctioned write surface "既有 Wrap-up 记账"), ④ this line's observer instance paths (`.qoder/agents/sdd-observer-126-*`, `.specify/agents/instances/sdd-observer-126-*`). SC-009 / C-33 / DoD-6 / coverage row 36 / T029 / T026 (plus SC-009 Source, plan constraints, feature-ref) now state identical classes; row 36 is relabelled `allowed-delta-non-EAS (class)` with examples only (not a closed enumeration). This aligns the containment claim to the already-recorded sanctioned write surface and observer instances — consistency completion, not new design.
- **After-repair reading (Gate 9, independent recomputation)**:
  - `3152eaa21..HEAD` at gate-run HEAD `da39114c3` (82 paths): `EAS 13, spec-family 48, wrapup-record 19, observer-instance 2` → **violation_count = 0**. All 10 files edited by repair-r2 were already in this change set; the repair-r2 commit adds 2 new spec-family evidence files (`repair-r2.md`, `repair-r2-gates.txt`) → post-commit change set 84 paths, violation 0.
  - `3152eaa21..1c4264fbd` (verify-r1 target, 81 paths): `EAS 13, spec-family 47, wrapup-record 19, observer-instance 2` → violation_count = 0; paths outside the old allowed-delta = **21**, all reclassified (`observer-instance 2`, `wrapup-record 19`).
  - working tree (`git status --porcelain`, 12 paths): `EAS 8, spec-family 4` → violation_count = 0.
  - EAS table: 35 parsed rows, unique 35; 12 under the 126 spec family, 23 outside. T029 `assert violation count = 0` is therefore satisfiable on the real change set.

### 4. N-03 — EAS drift-guard changed to a non-circular literal pin + authoring task (closed; incl. M-01)

- **Locations changed**: `contracts/guard-and-boundary.contract.md:16` (C-33), `requirements.md:365` (SC-009), `tasks.md:150` (T003 guard scope), `tasks.md:260` (T029 reference), `tasks.md:257` (T026 pointer).
- **Fix**: removed the unsatisfiable/circular drift-guard assertion ("parse the table row set and assert it equals the allowed delta's non-path-family members" → 35 = 23 is false; equality to the allowed-delta definition is circular) and replaced it with a **non-circular literal pin**: the guard `tests/contract/test_analyze_report_persistence.py` embeds an independent literal expected EAS named-member list (35 path literals), parses `plan.md` § Expected Artifact Set table member set, and asserts parsed table == that literal pin — adding or removing a table row goes red; the assertion never references the allowed-delta definition itself. Task assignment (M-01): `T003` guard scope gains case (f) for this EAS drift guard (embedded literal expected member list, 35 literals, parse-compare, red on row add/remove, non-circular); `T029` now classifies EAS membership as pinned by the T003 guard drift check; `T026` pointer updated to the literal pin.
- **After-repair reading (Gate 10, red simulation)**: `literal_expected_EAS_members=35 pin_sha256=9c1cb7826053f823ae0f54c54d85d7c9ada3b2593e6d0a76583380ab37c008a0`; `parsed_table_members=35 equals_literal=True`; simulated added row → parsed 36, assertion False, `would_go_red=True`; simulated removed row → parsed 34, assertion False, `would_go_red=True`; `non_circular=True`. Gate 11 residual grep for the old conflicting phrases across 11 active artifacts → 0 hits.

## Associated MEDIUM closures (5/5)

- **M-01** — closed with N-03: T003 (`tasks.md:150`) guard scope now authors the C-33 EAS drift-guard case (f); T029 references it.
- **M-02** — closed with a3-F002: C-13 / FR-009 / FR-013 / SC-002 / data-model I-08 / quickstart S-2 item 6 / T003(b) / T009 / T012 / T013 — three buckets declared disjoint; Resolved restricted to prior-round-existing IDs; new `fixed`+`match` ID counts only as New.
- **M-03** — closed: `requirements.md:254` FR-013 criterion tail changed from `match/mismatch/stale/缺 digest 形态 fixture 判定正确` to `match/stale/missing-digest/invalid 四态 fixture 判定正确（SC-003）`; zero residual `match/mismatch` in active artifacts.
- **M-04** — closed: `requirements.md:274` FR-021 checker duty enumeration now includes retained closed-row representation (`status: "carried"`, disposition unchanged), carried entry == authoritative-round entry (incl. no-authority branch unverified / first-authority establishment and re-anchor), rerun delta derivation (disjoint buckets, Resolved persistence, retained `rejected` exclusion), and FR-013 four-state verdicts (`match`/`stale`/`missing-digest`/`invalid`).
- **M-05** — closed with a3-F002: re-anchor transition added to C-11/C-13/C-18/C-28(b)(c), FR-009/FR-013/FR-020(b)(c)/SC-002, data-model E-5/E-7/Delta/I-07/I-08/I-11/V-02, quickstart S-2 items 4–6, T003(b)(c)/T009/T012/T013, feature-ref SC-002.
- **L-01 / L-02 / L-03** — optional LOW items not changed (scope discipline); carried.

## PLAN-EDIT declarations (plan-owned files; minor consistency/decidability only)

- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md — C-11/C-13 补无权威轮分支、首个权威轮确立、re-anchor 与三桶互斥；追溯表同步；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md — C-18/C-20 补无权威轮比对、re-anchor 转换与互斥 delta 校验；摘要与追溯表同步（含 invalid）；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md — C-28(b)(c) 同步无权威轮/re-anchor/三桶互斥；C-33 允许差异集扩为四类并改为独立字面 EAS 漂移钉；追溯表同步；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/data-model.md — E-5/E-7/Delta/I-07/I-08/I-11/V-02 跨轮分支与互斥 delta 一致性对齐；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/quickstart.md — S-2 第 4–6 项补无权威轮、re-anchor 与三桶互斥；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/feature-ref.md — SC-002 补无权威轮/re-anchor/三桶互斥证据，SC-009 补四类归类与 EAS 字面钉；分类=minor`
- `PLAN-EDIT: .specify/specs/126-analyze-report-persistence/plan.md — Constraints、Re-check ④、证据落点类三处允许差异集表述对齐 C-33 四类（EAS 表 35 行未改）；分类=minor`

Non-plan-owned edits: `requirements.md`, `tasks.md`, `test-evidence/verbatim-baseline.json`, `test-evidence/repair-r2.md`, `test-evidence/repair-r2-gates.txt`. `research.md` untouched. No change to four-carrier design, stable ID grammar, disposition vocabulary, owner OSOT, checker interface, or range/architecture/FR-SC semantics.

## Holistic convergence points

1. **Allowed-delta single definition across all carriers**: four-class union (EAS named members with guard literal pin ∪ 126 spec path family ∪ Wrap-up bookkeeping record families ∪ this-line observer instance paths) now identical in SC-009, C-33, DoD-6, coverage row 36, T029, T026 (plus SC-009 Source, plan.md Constraints/Re-check/证据落点类, feature-ref SC-009); independent change-set measurement gives violation_count = 0 across committed + working-tree paths.
2. **Cross-round lifecycle decidable for every prior-round row**: authoritative round = first `fixed`+`match`; no-authority branch carries recent `fixed`-declaration entry as `unverified`, counts Carried over, and allows a new valid+`match` entry to establish the first authority; existing authority compares verbatim, rejects differing non-re-anchor entries as `invalid`, and allows re-anchor to supersede old authority and restore Resolved; New/Resolved/Carried over disjoint (new `fixed`+`match` → New); retained `rejected` excluded. C-08/C-10/C-11/C-12/C-13/C-16/C-18/C-20 joint reading is decidable for every prior-round `fixed` row.
3. **Verbatim window normalization self-consistent**: FR-001 three-step extraction rule, `verbatim-baseline.json` `window_rules`, and SC-010 criterion all state the same rule; independent recomputation gives §1 113 / `f2fdae7b…` and §2 595 / `3c629a10…` equal to baseline on both sides; payload literals untouched.
4. **Drift-guard literal pin + task assignment**: C-33/SC-009 require a non-circular guard literal pin (35 EAS member literals; parsed table == literal; row add/remove goes red; red simulated in Gate 10); T003(f) authors it, T029 references it; the old 35 = 23 contradictory assertion is gone.

## Gate readings (full capture: `test-evidence/repair-r2-gates.txt`)

- `validate-requirements.py`: status ok; 0 error(s), 0 warning(s); scanned 402 lines, 33 definition rows, 0 shared strings; all six checks pass.
- `validate-decision-tensions.py --spec`: status ok; 0 error(s), 0 warning(s); 6/6 checks pass; scanned 404 lines, 4 records; channel `value_domain=HIGH-or-0, high=0`.
- `clause_extract.py contracts/*.md`: 5 files, all `form=md-bold-closed`; clauses 5+6+9+7+6 = 33 continuous C-01…C-33; exit 0.
- `validate-tasks.py`: PASS — 0 error(s), 0 warning(s); 33 green claims, 32 task rows; exit 0.
- `account-clause-coverage.py --spec-dir`: status ok; claimed clauses 33; FR 23/23; 0 error(s), 1 pre-existing warning (`clause-unparsable` 103 files, same baseline class; `clause-uncovered` pass 785 baseline-internal, baseline-delta pass 0).
- `decomposition-check.py --mode tasks`: `decision=proceed`, fr 23, task 32, reasons [].
- `pre-analyze-check.py --stage tasks`: `decision=pass`, errors 0, advisories 90, waived 0; fr 23 / sc 10 / tasks 32 / clauses 33 / files 14.
- N-01 independent recomputation: §1 113 / `f2fdae7b…` equal=True; §2 595 / `3c629a10…` equal=True; both-side sha equal=True; naive unstripped 597 / `79fa1e1a…` excluded by step ②.
- N-02 independent recomputation: `3152eaa21..HEAD` at gate-run HEAD `da39114c3` 82 paths → EAS 13 / spec-family 48 / wrapup 19 / observer 2 / violation 0 (post-commit with 2 new spec-family evidence files: 84 paths, violation 0); `3152eaa21..1c4264fbd` 81 paths → violation 0 (old-outside 21 → observer 2 + wrapup 19); working tree 12 paths (EAS 8 / spec-family 4) → violation 0.
- N-03 red simulation: literal 35 (`pin_sha256=9c1cb782…`), parsed 35 equal; add row → 36 red; remove row → 34 red; non-circular True.
- `sync-mirrors.py --check`: rc 0; all six mirror pairs byte-identical; no mirror source edited in repair-r2.
- Residual grep (old conflict phrases `非路径族成员`, `不做空白归一化`, `match/mismatch`, old drift-guard assertion): 0 hits across 11 active artifacts.
- `bilingual-expression-check.py scan`: not applicable — only spec-chain documents (outside the covered definition-surface closed set) were edited; owner page remains an implement-time deliverable.

## Residue

- **verify-r1 blocking findings**: 4/4 closed — N-01/a1-F001, a3-F002, N-02, N-03; new CRITICAL 0 / new HIGH 0.
- **verify-r1 MEDIUM**: 5/5 closed (M-01…M-05); **LOW 3 carried** (L-01, L-02, L-03 — optional, not changed).
- **repair-r1 carried residue**: 55 items (MEDIUM 39 / LOW 16) unchanged, not expanded; carried to implement per scope discipline.

## Anomalies

未发现异常

