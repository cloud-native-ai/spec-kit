# verifier-dispatch fixtures (Feature 119, US2 / FR-009)

Consumed by `tests/contract/test_verifier_dispatch_death.py` (T013). Each JSON file
holds one stage's verifier-dispatch readings. A dispatch object carries the C-306
row fields (requested wall-clock cap, wall-clock start reading, elapsed time, events
since verdict, outcome, cause, fallback literal, evidence pointer) plus an ordered
event list whose entries carry a sequence number, a verdict marker and the event's
offset from that dispatch's wall-clock start — the same event model the paragraph
authored at T014 declares.

| Case | Expected derivation |
|------|---------------------|
| `wall-clock-exceeded.json` | elapsed beyond the paragraph-declared cap → death, `cause=wall-clock`, fallback `validated: direct re-read`. |
| `no-progress.json` | N consecutive events after the last verdict (N read from the paragraph at test time) → death, `cause=no-progress`. |
| `boundary-verdict.json` | verdict arriving exactly at the cap → not dead (boundary-verdict precedence); a second dispatch in the same file dies by wall-clock so fallback rate is computable. |
| `zero-dispatches.json` | a stage with no verifier dispatch → fallback rate literal `not_evaluated`, never 0. |