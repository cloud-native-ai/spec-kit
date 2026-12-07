# repair7 — review round 1 repair adjudications (2026-12-07)

Recorded so the next reader does not have to re-derive why each repair took the shape it did. Every
entry is a **correction** (one reading consistent with the recorded intent, locally reversible,
within this action's declared scope), not an adjudication between competing readings.

## A-1 — `HARD_GATE_END_SHA` takes `18ff1bb78`, not a new repair7 close-out commit

The driver U4 element (6) obligation is to rewrite the `end` row from the pre-close-out value to the
close-out commit itself. The repair instruction asked for "the commit after this repair7 close-out".
Two readings exist on the surface, but only one is consistent with the guard's own contract:

- The guard's end-binding conjunct (N-02) requires `end^ == CLOSURE_READING_COMMIT` **and** that
  the `end` commit carries `closure-verdict.json`, the stage evidence index and both status
  carriers. `18ff1bb7819d9edd53ef93a2025847c654c65b1d` is the only commit in this line that
  satisfies both (`end^` = `3acc79123a6ef6e6a11a1f275986ea350ea489b0` = the recorded
  `CLOSURE_READING_COMMIT`).
- A *new* repair7 close-out commit would have to carry the same four paths, and its first parent
  would have to be a new `CLOSURE_READING_COMMIT` row; but every repair7 edit to `plan.md`,
  `requirements.md`, `contracts/` and the `tasks.md` DoD literal would then fall inside
  `base..end`, and C-205's implement-slice rule (`IMPLEMENT_SLICE_ALLOWED`) forbids exactly those
  paths in `HARD_GATE_IMPLEMENT_ENTRY_SHA..HARD_GATE_END_SHA`, and forbids the `tasks.md` DoD
  rewrite as a non-sigil line change. That reading makes the guard structurally un-greenable.

Therefore the repair edits land **after** `end`, where C-204's bounded claim explicitly places them
("`end` 之后的任何提交 … MUST NOT 被本守卫判定 … 后续变更不受本门约束"). This is the reading the
contract already states; it is applied, not invented.

## A-2 — the pointer line moves into the wiring card rather than re-pinning `BASELINE_SHA256`

The two red contract tests offered two routes: re-measure `BASELINE_SHA256["implement"]`, or move
the pointer line inside the card. The second was chosen because `strip_wiring()` is the strip
algorithm the pin is defined against — a line outside the card can never be restored by stripping,
so the pin's own semantics ("stripping the card restores the frozen baseline bytes") would be
weakened by re-pinning. Measured: with the line moved, the stripped bytes hash to
`526a12c6bf69575917dd7fa3a3d19afac509aa99516bb3f91bdb675b645d8974` = the pinned value, byte for byte.
The four per-tool copies were regenerated with `regen-command-copies.py`; `--check` and
`sync-mirrors.py --check` are both clean.

## A-3 — the evidence bindings bind to archived files, not to the transcripts this repair produced

SC-005 binds to `test-evidence/repair7-guard-run.txt` (the authoritative post-close-out containment
reading, exit 0, 16 passed). SC-006 binds to the implement-stage `test-evidence/guard-full-run.txt`
(green full-module run) rather than to the repair7 transcript, because SC-006's criterion is the
module's own green run through the single entry. The red leg that precedes it stays recorded in
`notes/red-first-evidence.md`. Every `evidence_sha256` was computed from the real file bytes after
the final run and re-verified after the bindings were written; the later confirm run writes to
`repair7-guard-confirm.txt` precisely so it cannot invalidate a recorded hash.

## A-4 — scope not taken

Review round 1's P1 on the N-02 conjunct's applicability inference (inferred from the absence of the
identity row) and P2 items are **not** repaired here: they would change the guard module's shape,
which C-205 pins to the contracts' declared test-name set and which this repair's scope excludes.
They stay open in `review.md`.
