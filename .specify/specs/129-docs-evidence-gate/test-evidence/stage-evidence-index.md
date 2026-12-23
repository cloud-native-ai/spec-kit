# Stage evidence index — Feature 129 (Docs Evidence Gate（文档证据门禁）)

`EVIDENCE_DIR` = `.specify/specs/129-docs-evidence-gate/test-evidence`

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=6fb04ae6fb99f33ed4cc65a7e3018b96afc36083
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-16T09:49:26Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/129-docs-evidence-gate --repo . --json-out .specify/specs/129-docs-evidence-gate/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/129-docs-evidence-gate/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Implemented
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows and the `HARD_GATE_END_SHA` row land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

Deviation from the 123/124 shape (named): this line's pkg4 flipped both carriers to `Implemented` in `6bdacf373` (T031), so the payload's `claimed_status` reads `Implemented` at the closure reading and the two-carrier flip is already on the first parent of the close-out commit rather than inside it (same precedent as 124/125). The U4 re-run's `claimed_status` is the same value (`Implemented`) and only the `verdict` comparison applies (driver U4 读数 (4)). `waived` is the empty set: the U4 re-run needs no `--waive`.

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
