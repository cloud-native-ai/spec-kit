---
id: "20261207T114323Z-skill-analyze-artifacts"
unit_id: "skill:analyze-artifacts"
unit_type: "skill"
run_id: "r20261207T114253Z-115ar6"
scope: "local"
probe: "skill-analyze-artifacts-wrapup"
kind: "internal"
slice: "skills"
feature: "115-closure-hard-gate"
feature_id: "115"
disposition: "processed"
partial: false
created: "2026-12-07T11:43:23Z"
summary: "Repair6 (analyze round-4 repair): the round's single HIGH N-01 named one object — the containment claim's upper bound. Repair5 had replaced round 3's too-small range with a tail assertion `end..HEAD` "
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Repair6 (analyze round-4 repair): the round's single HIGH N-01 named one object — the containment claim's upper bound. Repair5 had replaced round 3's too-small range with a tail assertion `end..HEAD` evaluated at guard-run time; analyze4 showed that clause is void as a containment claim (its upper bound is not a named baseline referent, so two executions disagree) and that it is pinned inside a permanent contract test, so the guard module goes permanently red on the first unrelated commit (measured independently again this run: a real later feature's change set is 95 paths, 53 of them outside 115's class predicate). The user adjudicated scope simplification on 2026-12-07: no "everything after is still contained" claim; shrink the containment declaration to a bounded set decidable by this spec's own terminal criterion. Accordingly the tail was removed in every carrier (SC-005, C-204, C-107 element 6, E-4, E-7, I-11, T005, T021, T022, the U4 section, quickstart S-6), the judged range is the closed interval `base..end` with `end` = this close-out's closing commit captured after close-out, the in-set classes and per-class structural invariants are untouched, and an explicit "后续变更不受本门约束" declaration replaces the tail (SC-005 / FR-001 / FR-005 / FR-006). The guard's own writes fall inside `base..end` by the range definition, so no tail is needed to cover them. N-03's false member ("this reading's own transcript is covered by the tail assertion") disappeared with the tail; N-04 and N-16 were closed in the registry carriers this repair already had to write. No new mechanism: N-02 and the remaining MEDIUM/LOW drift rows stay out of the adjudicated scope; the 16-name test set, the 20 clause claims and the T001…T024 topology are unchanged. Gates: validate-requirements ok 0/0 (183 lines / 12 definition rows / 4 shared strings); validate-tasks 0 error / 2 pre-adjudicated green-cross-phase WARN; pre-analyze plan+tasks decision=pass errors=0 (46 expected missing-path advisories); coverage accountant rc 0 (claimed 20, FR 6/6, 0 beyond baseline); bounded-guard preview over `base..end` = 101 judged entries, 0 out of class, identical verdict on re-execution, and unchanged after a later commit landed. Records: test-evidence/repair6-validator.txt. Status stays Planned; no push.

## Optimization Points
- A containment claim must stop where its own write set stops: round 3's defect was a range placed before the write set it names, and the repair that moved the bound after the write set then added a tail with no named upper referent — the lesson is that "bound the whole write set AND stop there" is one requirement, not two. token-efficiency
- When an analyze round offers two repairs for one HIGH (delete the unbounded clause, or bound it with a third recorded SHA), asking which one the user wants to own is cheaper than picking: the adjudication here removed the mechanism instead of adding a third SHA, a third write duty and a third verification, and the round's remaining findings are all narrower than the mechanism would have been. token-efficiency
- A counterfactual run is a legitimate evidence form for a removal: re-running the removed tail's predicate over a real later feature's change set reproduced the exact 53/95 out-of-class reading from the analyze report, which shows the removal was necessary rather than merely tidy. token-efficiency
- The "later changes are not bound by this gate" sentence is load-bearing, not cosmetic — a bounded claim without an explicit non-claim reads as an accidental gap to the next reviewer, and the next reviewer will then re-add a tail.
