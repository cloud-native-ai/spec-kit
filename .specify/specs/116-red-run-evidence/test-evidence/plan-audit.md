# Plan-Stage Same-Author Audit Record — 116-red-run-evidence

**Feature**: 116 → Feature 116 Red-Run Evidence（红跑证据一等公民）
**Stage**: plan · **Date**: 2026-11-30
**Condition**: same-author held — every scored artifact (`requirements.md`, `plan.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md`) was produced by the same agent chain in one uninterrupted requirements → clarify → plan run. Detection was therefore delegated to fresh-context read-only subagents per `shared/workflow/objective-analysis-gate.md`; this author validated and fixed.

## Dispatch record

| # | Scope (disjoint) | Mode | Fast-fail clause injected | Anomaly line returned |
|---|------------------|------|---------------------------|-----------------------|
| A | Constitution Check rows vs constitution + cited artifacts | read-only, fresh context | **no — omission disclosed below** | no `ANOMALY:` line; report read as form-incomplete, not clean |
| B | Artifact and pipeline hygiene across the plan set and captures | read-only, fresh context | **no — omission disclosed below** | no `ANOMALY:` line; report read as form-incomplete, not clean |
| C | Decision-tension T-001 semantic admissibility | read-only, fresh context | **no — omission disclosed below** | no `ANOMALY:` line; report read as form-incomplete, not clean |
| D | Re-audit of the revised T-001 (after C falsified the first draft) | read-only, fresh context | yes | five `ANOMALY:` lines (all disposed below) |
| R1 | Terminal semantic review of the final T-001 (independent reviewer 1 of 2) | read-only, fresh context | yes | `未发现异常` |
| R2 | Terminal semantic review of the final T-001 (independent reviewer 2 of 2) | read-only, fresh context | yes | two `ANOMALY:` lines (both disposed below) |

**In-passing correction (disclosed)**: the first batch (A–C) was dispatched without the fast-fail injection clause required by `shared/guidelines/fast-fail.md` § Subagents are injected at dispatch. No auditor returned an anomaly line, so their silence is recorded here as a missing form, not as a clean run. The re-audit (D) carries the clause; `plan.md` PA1 was updated to state the obligation and this omission.

## Findings and dispositions

Severity is derived from each finding's propagation surface (rule 3 of the gate); this author validated every row and either fixed it or recorded why it is rejected.

### From audit A (Constitution Check)

| # | Finding (abridged) | Propagation surface | Severity | Disposition |
|---|--------------------|---------------------|----------|-------------|
| A1 | data-model's five-leg V1 plus quickstart's "V1 in data-model.md" would become a second definition of the owner's validity rule | `tests/contract/test_red_run_record.py` (planned guard oracle) | high | Fixed: `data-model.md` § E-1 marks V1 a **projection, owner wins**, and the guard content now includes the block grammar; `quickstart.md` S-4 points at the owner. |
| A2 | Invariant → clause citations shifted (I-04/I-05→RR-02, I-08→RR-04, I-10→RR-05/06, I-11→RR-06) | `tasks.md` (future clause-coverage map) | medium | Fixed: all 13 invariant "Guarded by" cells re-derived from the contracts' traceability tables. |
| A3 | Row IV claimed every clause names a planned test, while AD-01…AD-03 ride existing guards and AD-04/AD-05 a path-scoped empty diff | none | low | Fixed: row IV evidence reworded to "planned test or stage evidence". |
| A4 | Row VII label carried "(Workflow Gates — NON-NEGOTIABLE)", an annotation the heading does not carry | none | low | Fixed: annotation removed. |
| A5 | Row XIII named dimensions but no artifact referenced the `shared/guidelines/better-harness.md` anchor | none | medium | Fixed: row XIII evidence now cites the anchor and its evidence-discipline section. |
| A6 | Row XVI cited an absent audit record; PA1's dispatch lacked the fast-fail injection clause and anomaly line | `test-evidence/plan-audit.md` | high | Fixed: this record created; PA1 updated; omission disclosed above; re-audit carries the clause. |
| A7 | "All 24 gates pass" was declared while the post-Phase-1 re-check was still pending | table-level | high | Fixed: the re-check ran after the fixes and the dated line now stands in `plan.md` § Constitution Check; this disposition was written one step ahead of the artifact and was flagged by R2 before the line landed (see D5/R2-F3). |
| A8 | Plan said two audit scopes while the feature detail/registry said three | `.specify/features/116-red-run-evidence.md` | medium | Fixed: PA1 now states three scopes, matching the carriers. |

Audit A rejected 4 candidate findings as not defects: XXIII (`git.md` citation binds the review stage, not this table), XXII (the stage record lives outside this worktree), VI (wording only), XVII (per-feature fixtures already exist as a convention).

### From audit B (artifact and pipeline hygiene)

| # | Finding (abridged) | Propagation surface | Severity | Disposition |
|---|--------------------|---------------------|----------|-------------|
| B1 | Invariant→clause shifts for 9 of 13 invariants | `tasks.md` | high | Fixed with A2. |
| B2 | CS-06 traceability cited S-4, but the executed command form is S-2 | `tasks.md` | medium | Fixed: citation now S-2. |
| B3 | "All five keys present exactly once (`grep -cE` returns 5)" is satisfiable by a duplicated key plus a missing key | `templates/tasks-template.md` GATE-5 | high | Fixed: block-scan `awk` replaces the flat count; the trap was executed (S-4 in `test-evidence/quickstart-gate-command-form.txt`: flat count 5, `A_rc=1`). |
| B4 | S-2 quoted a normalized transcript rather than the capture, dropping the evidence-path check | `quickstart.md` | medium | Fixed: S-2 rewritten for the block form and quotes the new capture verbatim. |
| B5 | RR-05's guard text routed the gate path to CS-08 (review) instead of CS-06 (gate checks) | `tests/contract/test_red_run_record.py` | medium | Fixed: cites CS-06. |
| B6 | `test_fixture_misaccept_zero` was pinned by S-4 but named in no contract traceability row | `tests/contract/test_red_run_record.py` | medium | Fixed: added to RR-03's traceability row. |
| B7 | Disclaimed S-6 named no planned contract-test pin | `tasks.md` | medium | Fixed: S-6 now names the generated GATE-5 row and `test_carrier_keys_and_presence_condition`. |
| B8 | Plan cited `scripts/python/pre-analyze-check.py`, which does not exist | none | medium | Fixed: cites `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`. |
| B9 | The mirror table promised a measured `regen-command-copies.py --check` state with no capture | none | medium | Fixed: run and captured in `test-evidence/plan-regen-copies-baseline.txt`; the row cites it. |
| B10 | RR-03's validity (exit + failing list) was narrower than data-model V1 (which also required the evidence path) | `tests/contract/test_red_run_record.py` | medium | Fixed: RR-03 now carries the full validity incl. the evidence-path leg; V1 is its projection. |

Audit B rejected 3 candidates: bold-paragraph anchors (§ Tests Mode, § TDD, § Acceptance honesty) are legitimate section references; the clarify-heading quote prefix still resolves; the absent audit record was premature at detection time (now landed).

### From audit C (tension T-001, first draft)

| # | Finding (abridged) | Propagation surface | Severity | Disposition |
|---|--------------------|---------------------|----------|-------------|
| C1 | The "single record per claiming feature" decision was falsified by its own discriminating evidence: 113's red-first notes hold 8 observations with distinct commands and times that cannot merge without splicing | `contracts/red-run-record.contract.md`, `data-model.md` | high | **Accepted; decision revised** to one labeled block per red-first observation (see `plan.md` T-001 rewritten, PA2, data-model E-1/E-2/E-6, RR-01/RR-03/RR-05/RR-09, CS-04/CS-06, quickstart S-2/S-3/S-4/S-5/S-6, feature-ref). |
| C2 | data-model cited T-001 for "exactly one record" | `data-model.md` | medium | Fixed with C1: cardinality now one block per observation. |
| C3 | The sacrifice was located outside its bound measurement source | `plan.md` T-001 | medium | Fixed: the sacrifice is now bound to SC-002's per-example assertion results (the block-form fixture states and their assertion messages); the gate-parsing burden is expressed as the sacrificed pole (pole_b), not claimed as a measured sacrifice. |
| C4 | The revision trigger crossed into a requirements amendment (FR-005 shared strings) | `requirements.md` | medium | Fixed: the trigger is plan-level only; no requirements change is proposed. |

Audit C's item verdicts before the rewrite: antithesis pass; rejection forms pass; threshold pass (cross-team + blast radius); expected-sacrifice binding pass with the C3 caveat; discriminating evidence and the pole pair fail — the two failable items are what C1–C4 repair.

## Re-audit and terminal reviews (D, R1, R2)

### D — re-audit of the revised T-001 (fast-fail clause injected)

Item verdicts: antithesis pass; binding poles **fail** (pole_b stated a cost gradient, not a binding bar — both poles were satisfiable); discriminating evidence pass (the 113 file's eight observation slots support the binary merge test); rejection forms pass; threshold pass (cross-team + blast radius); sacrifice binding pass with a caveat; sibling consistency pass. Findings and dispositions:

| # | Finding (abridged) | Propagation surface | Severity | Disposition |
|---|--------------------|---------------------|----------|-------------|
| D1 | pole_b was a cost, not a bar; the chosen block scan still satisfied it, so criterion 3 required downgrade | `data-model.md` § E-1 (cites T-001) | high | Fixed: pole_b sharpened to a hard bar — completeness must be judged by a single flat count over the five fixed keys, with no block-structure parsing; the chosen form violates it, the antithesis satisfies it. |
| D2 | The gate-command half of the sacrifice was not measured by SC-002 Source | `plan.md` T-001 | medium | Fixed with C3: the sacrifice is now absolute and SC-002-bound (fixture states and per-example assertion results); the gate-parsing burden lives in pole_b. |
| D3 | S-6's flat greps could not enforce the five-key block grammar | `quickstart.md` S-6 | medium | Fixed: S-6 now runs the full check set A–D including the block scan. |
| D4 | PA2/M-16 said "distinct time" without evidence; slot count read ambiguously (8 vs 9) | none | low | Fixed: M-16 now states eight `### RF-` observation slots each with its own command (all dated 2026-11-28) plus one `### T026` heading carrying fixture samples; PA2 drops the "distinct time" claim. |
| D5 | S-2 cited `plan.md § CS-06` instead of the contract file | none | low | Fixed: S-2 now cites `contracts/claim-surfaces.contract.md` § CS-06. |

### R1 / R2 — terminal independent reviews of the final T-001 (two reviewers, both with the fast-fail clause)

Both reviewers gave PASS on all seven items (antithesis; binding poles; discriminating evidence; rejection forms; load-bearing threshold; expected-sacrifice binding; sibling consistency). The owner's semantic two-reviewer rule is satisfied: two independent verdicts agree on the final text.

| # | Finding (abridged) | Propagation surface | Severity | Disposition |
|---|--------------------|---------------------|----------|-------------|
| R1-F1 | The sacrifice understated the block-form delta and enumerated an incomplete state set | `plan.md` T-001 | low | Fixed: the sacrifice now enumerates the block states (single, two-block, per-block-missing-key, duplicate-key, orphan-key) as absolute fixture coverage, not a relative delta. |
| R1-F2 | The relative framing ("more than the single-record form") had no measured baseline | `plan.md` T-001 | low | Fixed with R1-F1: the sacrifice is stated absolutely. |
| R2-F1 | `expected_sacrifice` named the fixture cost but not the gate-parsing cost while this record's C3 claimed both | `plan.md` T-001; this record | medium | Fixed: C3's wording now matches the artifact (sacrifice = fixture assertions; gate parsing = pole_b), and the sacrifice text is SC-002-bound only. |
| R2-F2 | S-4 named "per-block missing key" as a fixture state but no multi-block file exercised it | `quickstart.md` S-4 | low | Fixed: a 13th fixture `two-blocks-missing-key` was added to the planned set; counts updated in plan/data-model-adjacent surfaces, the RR guard obligations, quickstart and feature-ref. |
| R2-F3 | This record's A7 declared the re-check fixed before the dated line landed in `plan.md` | `plan.md` § Constitution Check | medium | Fixed: the dated re-check line now stands; A7's disposition records the premature-ordering disclosure. |

## Process notes

- Detection and validation were disjoint: no auditor validated its own finding; this author made every disposition.
- Auditor downgrade/rejection rate: A rejected 4 of 12 candidates (~33%), B rejected 3 of 13 (~23%), C rejected none of the reported items but downgraded none. A low rate on a self-authored set is itself a signal; the C1 hit is the evidence that the delegation paid for itself.
- Verification of fixes: `validate-decision-tensions.py` status ok (0 errors); `pre-analyze-check.py --stage plan` decision pass (0 errors; the remaining advisories are the expected not-yet-created implementation paths); plan integrity (0 placeholders, 1 top-level heading, stamp present); deliberation-marker scan empty; mirror baseline unchanged.

异常行：审计与修订过程中未发现需另行裁定的异常；已就地纠正并披露两项——单记录形态经判别证据证伪后修订为多块形态（C1），以及首批审计派发遗漏快速失败注入子句（已在本记录披露并由二次复核补做）。