# Plan-stage same-author audit — 132-pinning-audit (2026-12-18)

**Stage base**: `2bdffee6a` · **Owner of the gate**: `.specify/shared/workflow/objective-analysis-gate.md`
**Same-author condition**: held — the plan-stage design artifacts (`plan.md`, `research.md`, `data-model.md`,
`contracts/*.md`, `quickstart.md`, `feature-ref.md`) were authored by the plan-stage agent in the current
session (multi-pass: template fill, gate fix for a dangling FR mention, audit fixes). Detection was
delegated to TWO fresh-context, strictly read-only subagents with disjoint scopes (Audit A: constitution
compliance / scope closure / decision-tension admissibility / premises / blockers / fidelity ledger;
Audit B: post-generation quality / internal consistency / template integrity / command-example
verification). Each brief named the same-author condition, required the propagation surface as the FIRST
field of every finding with severity derived from it, and asked for an explicit anomaly line on return.
Both dispatch calls were host-internal read-only detection calls (not concurrency execution carriers;
stage concurrency reading remains `effective=not_evaluated` / `effective_reason=single-unit`).

## Audit A — findings and disposition

Audit A returned 5 `ANOMALY:` lines (2 major, 3 minor) and ended `AUDIT-A-DONE`.

| Propagation | Severity | Location | Issue | Disposition |
|---|---|---|---|---|
| `contracts/wiring-and-distribution.contract.md` (to C-04/C-20, `tasks.md`) | major | `plan.md` T-003 / row XIV; `contracts/declaration-and-emphasis.contract.md` C-04; `contracts/audit-entry.contract.md` C-20; `contracts/wiring-and-distribution.contract.md` C-27 | FR-011 "唯一机器 owner / 不得在代码或散文里另立一份同值域副本" vs engine condition table; C-27 dropped "代码" from the quote; T-003 pole_a read as violated by the chosen option | **Fixed**: C-04/C-27 now state the condition table is an emission vocabulary whose exact equality with the fact is asserted at startup and fails closed (exit 2) per FR-011's own "引擎条件集失配" clause — it is not a second value-domain owner; C-27 restores "代码或散文"; T-003 pole_a restated as fail-closed requirement (satisfied by the decision) with pole_b = single-file evolution (sacrificed); row XIV evidence updated; `data-model.md` E-3 records the same boundary |
| `test-evidence/plan-gates.txt` | major | `plan.md` Testing / Re-check / Phase 1 table; `quickstart.md` S-2/S-5; `research.md` M-14; `feature-ref.md` SC-010; C-33 | Plan-stage evidence files cited before creation; `checkpoints/03-plan.md` cited as existing | **Resolved at close-out**: `plan-gates.txt`, `plan-measurements.txt`, `plan-audit.md`, `plan.jsonl` written before the artifact commit (this file included); row XXII reworded to say `checkpoints/03-plan.md` is created by the driver U4 (not claimed on disk now) |
| none | minor | `plan.md` T-001 / T-003 `expected_sacrifice` | Bound SC Sources did not measure the stated sacrifice (change-set / edit footprint) | **Fixed**: T-001 and T-003 `expected_sacrifice` rebound to `SC-009 Source ↑` (change-set / expected-artifact measurement); validator re-run ok 0 error / 0 warning |
| none | minor | `plan.md` Fidelity ledger | Brief §1.1 confirmed-choice sentence not ledgered; entry 1 target_span imprecise | **Fixed**: added a `dropped` entry with `disposition: excluded-with-reason` and reason for G1/G2/G11 outside this G3 line; entry 1 target_span points at requirements `**Input**` + Summary + feature-ref |
| none | minor | `plan.md` Fact Impact Sweep | Missing wording-sweep entry for owner-page `_no_threshold_literals` guard relied on by R3 | **Fixed**: added F-13 (`_no_threshold_literals|_THRESHOLD_LITERAL`, hits at `tests/contract/test_pinning_owner_page.py:81,174,388,655,656,870`, coincidental, assertion untouched) |

Audit A verified clean: 26 principle headings verbatim/in order; Expected Artifact Set 46 members with closed categories and lifecycle target; 33 clauses; EP-001…EP-007 with closed Status; Inherited Blockers exact declaration marker, backticked 120/109 paths, zero extracted rows; F-5/F-7 affected classifications and sweep greps reproduce; anchor line numbers exact (plan 54/60, implement 44/52); `validate-decision-tensions` ok; `pre-analyze --stage plan` pass.

## Audit B — findings and disposition

Audit B returned 8 `ANOMALY:` lines (4 major, 4 minor) and ended `AUDIT-B-DONE`.

| Propagation | Severity | Location | Issue | Disposition |
|---|---|---|---|---|
| `quickstart.md` | major | `test-evidence/` absent evidence files referenced by quickstart S-2/S-5, research M-14, plan Phase 1 table, feature-ref SC-010, C-33 | Evidence files missing while cited as measured | **Resolved at close-out**: all four files created before the artifact commit; quickstart S-5 reading updated after re-run |
| `contracts/declaration-and-emphasis.contract.md` | major | `data-model.md` V-01 vs C-01 / E-1 / FR-005 | V-01 allowed blank lines inside a declaration block (contradicted C-01/E-1: blank line is a violation) | **Fixed**: V-01 now requires every interior line to match `key: value` and explicitly makes a blank line a violation |
| `feature-ref.md` | major | feature-ref FR-004→C-20, FR-006→C-13; audit-entry traceability row | C-20 lacked FR-004 tag; C-13 lacked FR-006 tag; traceability row omitted FR-006 for C-16 | **Fixed**: C-20 tag `(FR-004, FR-011, FR-012)`, C-13 tag `(FR-006, FR-009, FR-011)`, traceability row `FR-006, FR-009, FR-011`; header union == in-file FR union re-verified True for all four contracts; FR-001..FR-020 all covered |
| `quickstart.md` | major | quickstart S-5 | Stated all pre-analyze advisories were missing-path; actual run has 79 missing-path + 10 external-clause | **Fixed**: S-5 now names both advisory classes and points at `test-evidence/plan-gates.txt` |
| `contracts/audit-entry.contract.md` | major | C-27 / E-3 / E-4 / quickstart S-4 vs C-20 / V-14 | `exclusions` count wording inconsistent (3 vs ≥3) and startup validation omitted `exclusions` | **Fixed**: aligned to "至少 3 条" everywhere (requirement FR-012 says 至少三项; the shipped fact carries 3); C-20 and V-14 now validate `exclusions` presence and ≥3 entries → exit 2 otherwise |
| none | minor | `research.md` M-14 | requirements-stage pre-analyze reading conflated with template pre-scan (3) and final plan reading | **Fixed**: M-14 records existing requirements capture 0/0, the pre-fill template pre-scan 3 advisories, and points the final plan reading to `plan-gates.txt` |
| none | minor | `research.md` M-18 | contract.yaml hyphenated keys miscounted ("13 flat + 4 context") | **Fixed**: recorded 13 hyphenated keys = 9 flat registration + 4 context; `^([a-z_]+):` matches 10 keys with `registered_facts` last |
| none | minor | `feature-ref.md` cross-feature row 5 | 094 declaration-layer guard `test_declaration_facts.py` attributed to Feature 120 guards row | **Fixed**: row retitled "Feature 120 既有守卫同趟扩展 + 094 声明层守卫" with both files named |

Audit B verified clean: one `# Implementation Plan:` heading; stamp present; no residual placeholders; template Note removed; no `## Document Structure` (execution class); counts E-11 / I-13 / V-16 / 33 clauses / 5 scenarios / delivery roots 17 / mirror rows 7 / FR rows 20 / SC rows 10 / cross-feature 5; clause headers equal FR unions; SC Acceptance Coverage 10 rows valid locators; label/key/exit-code/STR consistency; M-01…M-18 spot checks reproduced; F-1/F-5/F-7 sweep commands reproduced.

## Post-fix re-verification

- `pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .` → rc 0, decision=pass, 0 errors / 89 advisories (79 missing-path + 10 external-clause), fr=20 / sc=10 / clauses=33 / files=11.
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → status ok, 0 error / 0 warning, 3 records (T-001…T-003).
- `clause_extract.py` on the four contracts → `md-bold-closed`, 11 + 9 + 6 + 7 = 33 clauses, C-01…C-33 contiguous; per-file header FR coverage == in-file FR tag union (True ×4); FR-001..FR-020 covered.
- `validate-requirements.py` → status ok, 0 error / 0 warning (369 lines / 30 definition rows / 8 shared strings).
- Template integrity: one `# Implementation Plan:` heading; stamp present; zero `[UPPER_SNAKE_CASE]` placeholders; template Note line removed; H2 sequence valid (Constitution Check → Decision Tensions → Project Structure).
- Downgrade rate: 0 findings downgraded; both detection waves returned all findings at the author for confirmation and every confirmed finding was fixed; no separate validation staff round was run (single detection wave per disjoint scope + author fixes + deterministic gate re-runs; same shape as the 125 / 129 precedent). Both auditors returned explicit anomaly lines and their DONE sentinels.

## Direction audit（XXII，T0/T1）

- Rule reload: unattended / no confirmation / only this feature's artifacts committed / no push / worktree sole write surface / plan stage does not land implementation / docs-only stage does not run the test suite (E3 `not-run-docs-only`) / deterministic gate readings recorded in `plan-gates.txt` — all on-track.
- Artifact read-back: `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `contracts/` (4 files / 33 clauses), `test-evidence/{plan-measurements.txt,plan-gates.txt,plan-audit.md,plan.jsonl}`; registry `Draft → Planned` (132 row + detail + header).
- Deviations disclosed: (1) audit-time missing evidence files were created before the artifact commit (listed above); (2) `checkpoints/03-plan.md` is driver-owned (U4) and not created here; (3) known pre-existing baseline-red guards not fixed and no new failure names expected.
- Verdict: `on-track`.
