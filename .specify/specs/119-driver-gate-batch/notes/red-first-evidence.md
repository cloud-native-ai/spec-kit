# Red-first evidence (Feature 119)

Every red run below was executed through `scripts/bash/run-tests.sh` with
`SPECKIT_PYTHON=/usr/local/bin/python3`, before the implementation row it
precedes. Output is the runner's own tail; the exit status is the runner's.

## US1 — `tests/unit/test_pre_analyze_clause_form.py` (T005, red at 2026-12-07T09:35Z)

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py -q`

Result: **9 failed, 4 passed** (exit 1). Failed (red) rows:

```text
FAILED tests/unit/test_pre_analyze_clause_form.py::test_escalation_owner_section_carries_e1_e2_exactly_once
FAILED tests/unit/test_pre_analyze_clause_form.py::test_roster_declares_the_check_severity_and_strict_exemption_once
FAILED tests/unit/test_pre_analyze_clause_form.py::test_strict_keeps_the_advisory_non_blocking
FAILED tests/unit/test_pre_analyze_clause_form.py::test_deficient_contracts_each_get_one_finding_with_the_five_keys
FAILED tests/unit/test_pre_analyze_clause_form.py::test_clean_contract_is_silent_and_yaml_forms_are_read
FAILED tests/unit/test_pre_analyze_clause_form.py::test_missing_path_strict_escalation_is_unchanged
FAILED tests/unit/test_pre_analyze_clause_form.py::test_legacy_namespace_is_named_as_a_read_gap_not_a_missing_form
FAILED tests/unit/test_pre_analyze_clause_form.py::test_tasks_stage_reemits_the_same_findings_independently
FAILED tests/unit/test_pre_analyze_clause_form.py::test_waiver_clears_the_finding_and_counts
```

The 4 green rows are the pre-change behaviours the suite pins as unchanged
(requirements stage does not scan contracts; contracts-absent yields nothing;
an unreadable `.md` contract already exits 2 through the gate's input-error
path; the root-guard meta row). Representative red assertion: the waiver case
received zero `clause-form` findings (`assert 0 == 1`), i.e. the engine emits
nothing yet — the expected red for an additive check.
## US2 — `tests/contract/test_verifier_dispatch_death.py` (T013, red at 2026-12-07T09:52Z)

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_verifier_dispatch_death.py -q`

Result: **11 failed, 2 passed** (exit 1). Failed (red) rows — every paragraph-dependent
reading, the marker guard, the corpus containment (the ban sentence does not exist yet:
`assert 0 >= 1` on `ban_lines`) and all four seeded-stream derivations:

```text
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_paragraph_declares_the_two_readings_inside_their_ranges
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_unique_marker_appears_once_across_the_driver_references
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_fallback_literal_and_owner_pointers_are_present
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_paragraph_keeps_scope_stop_actions_and_the_no_kill_ban
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_four_event_model_declarations_appear_once_each
FAILED tests/contract/test_verifier_dispatch_death.py::test_no_progress_stream_derives_death_by_consecutive_events
FAILED tests/contract/test_verifier_dispatch_death.py::test_zero_dispatches_reads_not_evaluated
FAILED tests/contract/test_verifier_dispatch_death.py::test_boundary_verdict_precedes_the_wall_clock_death
FAILED tests/contract/test_verifier_dispatch_death.py::test_the_dispatch_row_carrier_is_declared
FAILED tests/contract/test_verifier_dispatch_death.py::test_wall_clock_exceeded_stream_derives_death_and_rate_from_the_paragraph
FAILED tests/contract/test_verifier_dispatch_death.py::test_no_signal_sending_call_face_exists_in_the_driver_references
```

The 2 green rows are the containment scanner's negative control (the scanner can go
red on synthetic signal-sending samples) and the four-existing-conditions verbatim row
(untouched text) — the expected red leaves them green.

## US3 — `tests/contract/test_dispatch_recipes_tdd_segment.py` (T017, red at 2026-12-07, before T018)

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_dispatch_recipes_tdd_segment.py -q`

Result: **3 failed, 4 passed** (exit 1). Failed (red) rows — the rule does not exist yet
(`the segment rule must be exactly one bullet in the section, found 0`):

```text
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_puts_the_package_boundary_between_test_writing_and_implementation
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_marker_appears_once_across_the_driver_references
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_points_at_the_tdd_order_owner_without_restating_the_order
```

The 4 green rows are the pre-change readings the suite pins as unchanged (stage
constant + package-boundary literals in the section; the stricter decomposition bound
still in `wp-gate.py` and absent from the section; zero `scripts/`+`agents/` diff since
`1d6a6a8e9`; source/mirror byte parity) — the expected red for an additive document rule.

## US4 — `tests/unit/test_audit_budget_authorizations.py` (T022, red at 2026-12-07, before T023)

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_audit_budget_authorizations.py -q`

Result: **6 failed, 1 passed** (exit 1). Failed (red) rows — every sequence reading
(the summary line does not exist yet; authorization rows are still read as ledger rows):

```text
FAILED tests/unit/test_audit_budget_authorizations.py::test_malformed_members_are_named_one_by_one
FAILED tests/unit/test_audit_budget_authorizations.py::test_legacy_beside_authorizations_without_the_marker_is_named
FAILED tests/unit/test_audit_budget_authorizations.py::test_row_outside_the_latest_grant_is_named_with_row_and_latest_seq
FAILED tests/unit/test_audit_budget_authorizations.py::test_two_grants_are_judged_by_the_latest_grant
FAILED tests/unit/test_audit_budget_authorizations.py::test_legacy_only_reads_as_one_implicit_grant_with_the_unchanged_verdict
FAILED tests/unit/test_audit_budget_authorizations.py::test_no_sequence_and_no_legacy_reads_none
```

Representative red assertion: `authorization summary line missing;
stdout='slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 environment_failures=0
stages=6 complete=6 status=ok'` — the legacy verdict is green pre-change (the one green
row is the unchanged exit-2 input-error reading), which is exactly the property C-404
requires the implementation to preserve.

## US5 — `tests/contract/test_checkpoint_recurrence.py` + `tests/integration/test_checkpoint_recurrence_flow.py` (T028, red at 2026-12-07, before T029)

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_checkpoint_recurrence.py tests/integration/test_checkpoint_recurrence_flow.py -q`

Result: **5 failed, 5 passed** (exit 1). Failed (red) rows — every protocol-section
reading (`the new '##' section is missing`):

```text
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_section_is_a_new_h2_after_the_published_state_check_not_a_sixth_part
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_entry_shape_and_identity_rule_are_declared_once
FAILED tests/contract/test_checkpoint_recurrence.py::test_counting_scope_and_legacy_readings_are_declared
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_disposition_obligation_and_validity_predicate_are_stated
FAILED tests/contract/test_checkpoint_recurrence.py::test_report_rows_are_advisory_and_share_one_shape
```

The 5 green rows are the fixture-derived walkthrough (the reader applies the section's
declared rules — identity normalization matches the pair across differing whitespace,
legacy reads 1 with bytes unchanged, the missing-disposition and identity-less cases
produce their named report rows) plus the SKILL.md / existing-guard byte readings —
the expected red for a new document section.
