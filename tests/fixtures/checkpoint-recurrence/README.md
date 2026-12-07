# checkpoint-recurrence fixtures (Feature 119, US5 / FR-018)

Consumed by `tests/contract/test_checkpoint_recurrence.py` and
`tests/integration/test_checkpoint_recurrence_flow.py` (T028). Each file is one
checkpoint file in the shape the protocol's new `##` section defines.

| Case | Expected reading / report |
|------|---------------------------|
| `checkpoint-01.md` | one observation with `recurrence: 1`; no disposition obligation. |
| `checkpoint-02.md` | the same normalized statement + framework location, `recurrence: 2`, disposition `promoted <id>` / `parked <todo path>`; replaying 01→02 yields recurrence 2 with a disposition. |
| `legacy-free-text.md` | free-text `observations:` without the counter; reads recurrence 1 and the file bytes are never rewritten (C-503). |
| `violation-no-disposition.md` | `recurrence: 2` without a disposition; the next U4 reports a violation naming the observation (C-505, C-506). |
| `malformed-entry.md` | an observation that cannot establish identity (no `framework_location` / no normalizable statement) written with `recurrence: 2`; never counted toward recurrence, reported as a malformed-entry line naming the observation (C-501, C-509). |