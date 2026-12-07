# Data Model — Driver Gate Batch（驱动门批）

**Feature**: 119 | **Spec**: `requirements.md`
All entities are additive readings or records carried by **existing** surfaces; no entity introduces a new store, fence, ledger or file root.

| ID | Entity | Fields (semantics) | Owner surface |
|----|--------|--------------------|---------------|
| E-1 | Clause-form finding | Record keys (exactly five, C-106): `check` ([[STR-001]]), `severity` (roster `advisory`), `path` (spec-relative), `line` (deterministic waiver line), `message` (names path/form/clause count; when the file reads `md-none` with zero extracted clauses and carries a legacy `[A-Z]{2,4}-\d{2}` non-`C-` clause marker, names the namespace gap and observed prefix and points at `REC-080-03` and the escalation owner — trigger identical to C-107/FR-003) | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` + `shared/declarations/facts/driver-gate-roster.yaml` |
| E-2 | Verifier dispatch attempt | `requested_wall_clock` (minutes, 10–15), `elapsed`, `events_since_verdict`, `outcome` (`verdict`/`dead`), `cause` (`wall-clock`/`no-progress`/`na`), `fallback` (base literal [[STR-002]] when dead; the cause lives in the separate `cause` field — owner parentheticals are not claimed), `evidence_ptr`, `stage`, `at` | `stage-prompts.md` § Independent Verification paragraph (declaration) + one `row_type: verifier-dispatch` row per dispatch in the stage's `test-evidence/<stage>.jsonl` (existing E3 file naming; the audit's E3 completeness member set is unchanged, and implement writes the same file for its U4 readings) |
| E-3 | Budget authorization entry | `kind` (the [[STR-004]] discriminator), `seq` (positive, strictly increasing among authorization lines), `date`, `scope` (object with the single field `selection`: non-empty string), `slots[]` (the single slot set; subset of the closed slot set), `source`; legacy coexistence marker `legacy`/`derived_from_seq` | `stage-prompts.md` § Test Budget Blocks (write face) + the existing `<!-- test-budget:begin/end -->` fence in the state spine (record) + `audit-test-budget.py` (read face) |
| E-4 | Checkpoint observation entry | `statement` (normalized one line), `framework_location` (path + § anchor), `recurrence` ([[STR-003]] integer ≥1), `disposition` (`promoted <register-row id>` / `parked .specify/todo/<file>` / `none`; validity predicate owned by C-505), `evidence` | `checkpoint-protocol.md` new `##` section (shape + identity rule) + the existing checkpoint files |
| E-5 | Named escalation condition | ids `E1 recurrence-two-lines` / `E2 downstream-anomaly-attribution`; the definitions, E1 identity (same gap category per line, plan/tasks emissions in one line count once) and E2 attribution (the later ANOMALY/gate-failure record explicitly cites the advisory) are owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` § 6.6 — declared once there; this table registers the ids and the pointer only | `skills/external/sdd-loop-driver/references/efficiency-model.md` § 6.6 (owner, declared once) |

## Relationships

- E-1 → E-5: the advisory message names the § 6.6 condition ids; E1/E2 firing is the only upgrade path (never automatic).
- E-2 rows aggregate into the stage/line fallback rate (dead-and-fell-back / total verifier dispatches).
- E-3 lines form the append-only `authorizations` sequence; the latest `seq` is the audit's judging grant.
- E-4 entries form a per-line checkpoint sequence; recurrence is computed within it; dispositions join E-4 to `register.md` rows or `.specify/todo/` files.

## Invariants

- **I-1**: E-1's name and severity resolve only from the roster declaration; no second hardcoded copy; existing checks keep their literal severities.
- **I-2**: E-1 never changes the stage decision or exit code, and `--strict` never escalates it; the existing advisory strict path is untouched.
- **I-3**: E-1 fires only when `--stage` is `plan` or `tasks`; a missing/empty `contracts/` yields nothing; an unreadable file exits 2.
- **I-4**: E-2 applies to verifier sub-dispatches only; watcher verdicts/exit codes, the stage deadline and retry cap (values owned by § U5, not restated here) are untouched; the death disposition (stop actions, retry consumption) is owned by FR-010/C-304 and is not restated here; no kill/terminate is ever sent.
- **I-5**: E-2's fallback rate has a literal `not_evaluated` on a zero denominator — never 0, never an estimate.
- **I-6**: E-3's sequence is append-only; latest = strictly greatest `seq` among authorization lines; equal/descending seq is a named violation; a legacy field beside a sequence must carry its derivation marker.
- **I-7**: E-3 adds no fence, store, ledger or slot value; `loop-state.py` stays byte-identical.
- **I-8**: E-4's identity = normalized statement + framework location; recurrence counts per line from 1; legacy (including free-text `observations:`) reads 1 and is never rewritten; recurrence ≥2 without disposition is a protocol violation.
- **I-9**: E1/E2 are defined exactly once in `efficiency-model.md` § 6.6 (including the per-line counting and attribution rules); this table registers ids and the pointer only; upgrade is never automatic.
- **I-10**: No entity authorization survives outside the five owners above; all records are append-only or per-entry and ride existing carriers (state spine fence, E3 jsonl, checkpoints).