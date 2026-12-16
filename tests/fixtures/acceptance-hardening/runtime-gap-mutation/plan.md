<!-- Fixture case: acceptance-hardening/runtime-gap-mutation — see requirements.md for the fixture notice.
     Shape owner: .specify/specs/081-acceptance-hardening/data-model.md § Fixture set.
     The plan side is complete and valid: both defects live in requirements.md, so the reason set is
     attributable to the runtime-stack section alone. -->

# Implementation Plan: Acceptance Fixture — runtime-gap-mutation

**Requirement Branch**: `900-acceptance-fixture-runtime-gap-mutation`

## Execution Premises

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | The fixture's runtime capability is available to it inside the fixture. | fixture-local: no external probe, no network | verified | — |

## Inherited Blockers

Dependency set: none — the fixture depends on no other feature, so nothing can be inherited. The table still
carries one `not-applicable` row, so the row shape is exercised instead of the section standing empty.

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| IB-001 | (none) | not-applicable | — | — | the fixture has no dependency feature, so no inherited record exists to dispose |

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | Given the fixture main flow starts, When the fixture runs end to end, Then the main flow completes once. | tests/contract/test_acceptance_premises.py |
| SC-002 | Given the fixture run ends, When the hygiene note is recorded, Then the note is present beside the run. | tests/contract/test_acceptance_premises.py |
