# N-02 disposition — the committed `end` is bound to the flip commit

**Scope**: the one MEDIUM the analyze5 report (`test-evidence/analyze5-report.md`, row N-02)
named as worth landing before the guard module is authored, and the dispatch instruction to
dispose of it in passing and leave a record.

**Capture rule**: this note records the report's recommendation, what landed, what could not
land and why, and the exact form the landed conjunct takes. It is a dated record, not a second
definition of any contract clause.

## Rows

### The finding (analyze5-report.md, N-02 — MEDIUM, "worse")

Four carriers *define* `end` as the flip commit and three state the U4 rewrite as a MUST, but no
declared assertion binds the committed `HARD_GATE_END_SHA` value to the flip commit — the only
end-row check any clause declares is presence. With one judged interval, a stale `end` would leave
the flip, the payload, the identity rows and both transcripts outside `base..end` while every
declared predicate stays green.

### The report's recommendation

Add one machine-checkable conjunct to SC-005 / C-204 / T005:
`git rev-parse <end>^` equals the recorded `CLOSURE_READING_COMMIT`, and
`git show --name-only <end>` contains the payload, the index and both carriers.
The report adds: "This is the one MEDIUM whose repair belongs inside the module T005 will author."

### What landed

The conjunct is implemented **inside `tests/contract/test_closure_hard_gate.py`, in
`test_declared_fanout_containment`** — the declared guard test for C-204:

1. when the stage evidence index carries a `CLOSURE_READING_COMMIT=<40-hex>` row, the guard asserts
   `git rev-parse <end>^` equals it (the recorded `end` is therefore the flip commit whose first
   parent is the measured candidate tree — C-105 / C-106);
2. it then asserts `git show --name-only <end>` contains
   `.specify/specs/115-closure-hard-gate/test-evidence/closure-verdict.json`,
   `.specify/specs/115-closure-hard-gate/test-evidence/stage-evidence-index.md`,
   `.specify/features.md` and `.specify/features/115-closure-hard-gate.md`;
3. when no identity row exists, the guard prints that this is the **pre-flight** reading and does
   not apply the conjunct — the pre-flight readings (T022 / T023) measure the pre-close-out `end`
   and are explicitly not SC-005's judged range.

The conjunct lives in an already-declared test function rather than a new one, because C-205
requires the module's test-function name set to equal the two contracts' traceability tables name
by name — a new function name would itself be a guard failure.

### What did not land, and why

The carrier edits the report lists (SC-005 in `requirements.md`, C-204 in
`contracts/stability-boundary.contract.md`, the T005 row in `tasks.md`) were **not** applied:

- `tasks.md` § Path Conventions declares `requirements.md`, `plan.md`, `research.md`,
  `data-model.md`, `contracts/`, `quickstart.md` and `feature-ref.md` a **read-only face (zero
  modification)** for this stage;
- C-205's spec-directory invariant restricts the implement slice
  (`HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`) to `verification.md`,
  `coverage-baseline.txt`, `notes/`, `test-evidence/` and `tasks.md`, and inside `tasks.md` to
  task-row sigil changes plus a `[~]` row's trailing deferred comment — so editing a task
  description would break the guard's own invariant.

Editing those carriers is therefore not available to this stage without falsifying the feature's
own declared boundary. The single reading consistent with the recorded intent is the report's own
closing sentence: the repair belongs inside the module T005 authors. The carrier text remains
unchanged and the residual (the contract wording itself does not name the conjunct) is disclosed
here for a later repair round.

### Residual

SC-005 / C-204 still declare only presence for the `HARD_GATE_END_SHA` row. The binding is
enforced by the guard module, not by the contract text. Recorded as a disclosed MEDIUM residual;
no new mechanism, clause or task row was introduced.
