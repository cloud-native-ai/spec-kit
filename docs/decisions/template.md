# ADR-NNNN: Title

**Readers**: authors writing a new architecture decision record.
**Reading scenario**: when you need the canonical ADR skeleton and field layout.

- **Status:** Proposed | Accepted | Deprecated | Superseded by ADR-XXXX
- **Date:** YYYY-MM-DD
- **Deciders:** @person1, @person2

## Context

What problem or constraint prompted this decision?

## Decision

What did we choose?

## Alternatives

What other options were considered, and why were they rejected?

- **tension_id:** `T-NNN` — the identifier of the Decision Tension Record that carries this
  trade-off, in the same feature's `plan.md`. Write the identifier only: the record's fields and
  their criteria stay in the plan (owner: `shared/guidelines/decision-tension.md`), and copying any
  of them here would create a second definition point that drifts.
- **No load-bearing record:** write the literal 无承重张力记录 plus the threshold verdict (why none
  of the load-bearing triggers holds for this decision). Never leave the slot empty — an empty slot
  cannot be told apart from a slot nobody examined.

## Consequences

Positive and negative effects of this decision.
