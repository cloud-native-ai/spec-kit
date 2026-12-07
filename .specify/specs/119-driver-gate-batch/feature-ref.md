# Feature Reference — Feature 119 Driver Gate Batch（驱动门批）

**Bound Feature**: 119 — Driver Gate Batch（驱动门批）; requirement key `119-driver-gate-batch` (1:1; no sibling specs).
This plan maps the feature's 22 FRs to contract clauses and its 8 success criteria to evidence rows; the gates ①–⑤ each own one contract file.

## FR → Clause / Deliverable

| FR | Clause(s) | Deliverable |
|----|-----------|-------------|
| FR-001 | C-101, C-102, C-103, C-108 | `pre-analyze-check.py` contracts/ walk at plan/tasks + finding record |
| FR-002 | C-104, C-105 | roster severity/strict policy + waiver via existing grammar |
| FR-003 | C-106, C-107 | namespace-gap naming with `REC-080-03` pointer |
| FR-004 | C-109 | `driver-gate-roster.yaml` membership + policy declaration |
| FR-005 | C-110, C-111 | `efficiency-model.md` § 6.6 (E1/E2) + message pointer; no auto-upgrade |
| FR-006 | C-201, C-202, C-203 | `dispatch-recipes.md` § 预算与分段 new rule, pointer-only TDD order |
| FR-007 | C-204 | no script/agent-template change; constants and boundaries unchanged |
| FR-008 | C-205, C-206 | structure contract test + mirror byte parity |
| FR-009 | C-301, C-302 | U4 paragraph: wall-clock cap (10–15 min) + N events (declared once) |
| FR-010 | C-304, C-305, C-309, C-310 | U5 stop actions (no retry consumed, no Registry transition); no kill/terminate call face (signal-form containment); watcher/deadline/retry unchanged |
| FR-011 | C-303, C-306, C-313 | fallback owner pointer + direct-re-read duty + per-dispatch reading rows |
| FR-012 | C-307 | recomputable fallback rate; `not_evaluated` on zero denominator |
| FR-013 | C-308 | verifier-only event stream; watch-model invariant verbatim |
| FR-014 | C-401, C-402, C-405 | append-only `authorizations` lines; latest by strict seq; legacy marker |
| FR-015 | C-404, C-406, C-407, C-410 | latest-grant judgement; implicit legacy authorization; additive summary |
| FR-016 | C-403 | named malformed-member violations; no silent ignore |
| FR-017 | C-408, C-409 | existing fence only; `loop-state.py` byte-identical |
| FR-018 | C-501, C-502, C-503, C-504 | observation entry shape, identity rule, legacy=1, per-line scope |
| FR-019 | C-505, C-506 | promote/park disposition at recurrence ≥2; violation when missing |
| FR-020 | C-507, C-508 | reuse register/todo; five parts and rollback unchanged; SKILL.md not edited (never claimed pointer-shaped) |
| FR-021 | C-112, C-312, C-601, C-602, C-603, C-604, C-605, C-607 | containment set derivation + guard byte-identity + zero changed semantics |
| FR-022 | C-606, C-311, C-509 | one automated test/evidence row per gate, run via `run-tests.sh` |

## SC → Evidence

| SC | Evidence |
|----|----------|
| SC-001 | `test_pre_analyze_clause_form.py` fixture readings (two advisories, decision `pass`, exit 0, strict non-blocking, clean contract silent) |
| SC-002 | § 6.6 presence assertion (E1/E2) + advisory message pointer assertion + SC-001 decision/exit readings |
| SC-003 | seeded verifier-event fixture (wall-clock and no-progress) deriving cause and rate; paragraph tokens asserting the declared U5 stop actions (stalled spine + four-element handoff, no retry consumed) and the no-kill ban; containment assertion (signal-sending-form zero over the references tree, `kill -0`/ban-sentence exclusions, negative control); fallback literal + dispatch `cause` field; recomputable rate (`not_evaluated` on zero denominator) |
| SC-004 | `test_audit_budget_authorizations.py` two-grant fixture + latest-grant judgment; legacy fixture verdict unchanged; malformed member named; `test_loop_state_contract.py` green |
| SC-005 | `test_checkpoint_recurrence.py` + integration fixture (recurrence=2 with disposition; legacy reads 1); `test_checkpoint_protocol.py` green |
| SC-006 | structure test extraction of the budget section; `git diff --stat` proves zero script/agent-template changes |
| SC-007 | runner name-level readings under `test-evidence/`; failure names vs frozen baseline |
| SC-008 | containment drift test: `1d6a6a8e9` byte equality of the seven named guard suites; derived allowed-diff set; two-reviewer verdict (C-608; record in `test-evidence/containment-review.txt`) |

## Mirror Obligations

Source → generated mirror pairs and the "no NEW drift" criterion are owned by `plan.md` § Mirror Obligations; the baseline reading was taken before any edit (`test-evidence/plan-mirror-baseline.txt`).