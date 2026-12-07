# Stage evidence index — Feature 115 (Closure Hard Gate)

`EVIDENCE_DIR` = `.specify/specs/115-closure-hard-gate/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | 74534bd7a | `requirements-validator.txt`; `checklists/requirements.md` |
| clarify | e70f0d37b | Feature 115 binding (registry + detail); `clarify-validator.txt`; `clarify-pre-analyze.txt` |
| plan | 368c0a721 | `plan-*.{txt,json}`; research / data-model / contracts ×2 / quickstart / feature-ref |
| tasks | ef4651369 | `tasks-validator.txt`; `tasks-pre-analyze.{txt,json}` |
| checklist | 8f7b4a5d7 | `checklists/requirements-quality-2026-11-30.md`; `checklist-*.txt` |
| analyze round 1 + repair | c43ea2780 → ceaa077c6 → 0440d0939 | `analyze-report.md`; `analyze-repair-*.{txt,json}`; `repair*-validator.txt` |
| analyze round 2 + repairs | bc3488019 → 1e9636a5a → 05bf4a0cb | `analyze2-report.md`; `repair4-validator.txt` |
| analyze round 3 + repair | 9fa5bbf1b → fa99839e4 | `analyze3-report.md`; `repair5-validator.txt` |
| analyze round 4 + repair | 0577bd8de → b8f155737 | `analyze4-report.md`; `repair6-validator.txt` |
| analyze round 5 | d916a57ec | `analyze5-report.md` |
| implement | 3acc79123a | `full-suite-baseline-{names,run}.txt`; `suite-baseline-{names,run}.txt`; `suite-current-{names,run}.txt`; `suite-comparison.txt`; `red-leg-run.txt`; `scan-readings-t017.txt`; `mirror-parity.txt`; `fanout-guard-run.txt`; `guard-full-run.txt`; `smoke-closure-verdict.json`; `smoke-closure-verdict-block.json`; `tasks-validator.txt`; `tasks-pre-analyze.txt`; `closure-verdict.json` |
| implement close-out (flip) | 18ff1bb78 | payload + reading identity rows + `Planned → Implemented` on both carriers |
| review round 1 + repair7 | 2474bc742 → 2ca614948 → repair7 | `review.md`; `code-review.md`; `review-targeted-*.txt`; `repair7-guard-run.txt`; `repair7-wiring-run.txt` |

## Closure-use reading (T024)

CLOSURE_READING_COMMIT=3acc79123a6ef6e6a11a1f275986ea350ea489b0
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-07T12:37:46Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/115-closure-hard-gate --json-out .specify/specs/115-closure-hard-gate/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/115-closure-hard-gate/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the
first parent of the implement close-out commit. The reading was taken with a clean working tree, so
the measured tree is byte-identical to that commit's tree, and no commit landed between the reading
and the flip: the payload, these identity rows and the flip on both status carriers land in the single
implement close-out commit (C-105 / C-106).

No earlier `block` conclusion exists for this line; had one existed it would remain here rather than
being silently discarded (I-5).

## Post-close-out containment reading (repair7 — driver U4 element 6)

The reading above is the candidate-tree reading. The authoritative containment reading judges
`base..end` with `end` = the implement close-out commit itself; it is recorded here rather than in
`verification.md` because `verification.md` cannot name its own commit.

post_close_out_end_commit=18ff1bb7819d9edd53ef93a2025847c654c65b1d
post_close_out_end_first_parent=3acc79123a6ef6e6a11a1f275986ea350ea489b0
post_close_out_end_binding=end^ equals the `CLOSURE_READING_COMMIT` row above
post_close_out_guard_command=bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py
post_close_out_guard_exit_code=0
post_close_out_guard_result=16 passed
post_close_out_guard_evidence=test-evidence/repair7-guard-run.txt
post_close_out_at=2026-12-07

The guard's end-binding conjunct (N-02) is applied in this reading: it was skipped while the row
above was the only identity row and `HARD_GATE_END_SHA` still held the pre-close-out value, which is
exactly the state review round 1 refused.
