# Red-first evidence (Feature 119)

> **Correction of 2026-12-07 (review round 1 repair, finding A1).** An earlier version of
> this file asserted that "every red run below was executed … before the implementation row
> it precedes" and that "output is the runner's own tail; the exit status is the runner's".
> Both assertions are withdrawn: the commit graph and this file's own content contradict
> them. What each section actually is, and what is and is not evidenced, is stated below.

## What the commit graph shows (verified 2026-12-07)

Each user-story section of this file was committed in the **same commit** as that story's
new test file **and** its implementation:

| Section | Test file | Implementation | Commit (author date, +08:00) |
|---------|-----------|----------------|------------------------------|
| US1 | `tests/unit/test_pre_analyze_clause_form.py` | `pre-analyze-check.py`, roster, `efficiency-model.md` | `92311143e` 17:34:06 |
| US2 | `tests/contract/test_verifier_dispatch_death.py` | `stage-prompts.md` § Independent Verification | `dddfc83b8` 17:36:20 |
| US3 | `tests/contract/test_dispatch_recipes_tdd_segment.py` | `dispatch-recipes.md` | `179cc8e1f` 17:51:24 |
| US4 | `tests/unit/test_audit_budget_authorizations.py` | `audit-test-budget.py`, `stage-prompts.md` | `609f49f15` 17:55:40 |
| US5 | `tests/contract/test_checkpoint_recurrence.py` + `tests/integration/test_checkpoint_recurrence_flow.py` | `checkpoint-protocol.md` | `46abf9463` 18:00:05 |

Consequences, stated as facts:

1. **No red run is ordered before its implementation by anything in this range.** Test file,
   implementation and this record entered history together, so git cannot attest that a red
   run preceded the implementation. No capture artifact (log, exit status, transcript) of any
   red run exists anywhere in this feature's tree.
2. **The two timestamps this file previously carried are impossible.** US1 recorded
   `2026-12-07T09:35Z` while `92311143e` — the commit carrying US1's test file, implementation
   and this section — is `2026-12-07T09:34:06Z`; US2 recorded `2026-12-07T09:52Z` while
   `dddfc83b8` is `2026-12-07T09:36:20Z`. A run at those times would have executed against a
   tree that already contained the implementation. Both timestamps are withdrawn.
3. **The pasted blocks are not runner tails.** They are filtered lists of `FAILED` node ids:
   no pytest session header, no `short test summary info` banner, no counts line, no timing,
   no exit status. The runner's exit status was never captured, so the `exit 1` this file
   previously stated is an assertion, not a reading. Note that `run-tests.sh … -q` suppresses
   pytest's session header by design; that is not the defect — the missing summary line,
   timing and exit status are.
4. **T005 / T013 / T017 / T022 / T028 mandate "command/output/exit".** The command is recorded,
   the output is a filtered node-id list, and the exit status was never captured. That part of
   the mandate is unmet and is not claimed anywhere in this file.

## What is retained, and what was verified against the committed suites

The `FAILED` / green partition recorded below is retained unchanged. It was re-verified on
2026-12-07 by reading the six committed test files: all **34** `FAILED` node ids exist as test
functions, and the **16** names not listed as `FAILED` are exactly the rows each section
describes as green (50 tests in total across the six files, 13 + 13 + 7 + 7 + 6 + 4). The
partition is therefore consistent with the suites as committed; what it does **not** establish
is that the failing side was observed before the implementation existed.

---

## US1 — `tests/unit/test_pre_analyze_clause_form.py` (T005)

**Timing class: `red-run-after-implementation`** — the previously recorded red time
(`2026-12-07T09:35Z`) postdates `92311143e` (`09:34:06Z`), the commit that carries this
section's test file and implementation. The timestamp is withdrawn; no capture artifact exists.

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py -q`

Recorded partition (filtered node-id list — **not** a runner tail; no summary line, no exit
status): **9 failed / 4 passed**. Failed rows:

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

The 4 rows not listed above are the pre-change behaviours the suite pins as unchanged
(requirements stage does not scan contracts; contracts-absent yields nothing; an unreadable
`.md` contract already exits 2 through the gate's input-error path; the root-guard meta row).
The section's prose also recorded a representative red assertion (the waiver case received zero
`clause-form` findings, `assert 0 == 1`); it is retained as an author statement, not as a
captured reading.

## US2 — `tests/contract/test_verifier_dispatch_death.py` (T013)

**Timing class: `red-run-after-implementation`** — the previously recorded red time
(`2026-12-07T09:52Z`) postdates `dddfc83b8` (`09:36:20Z`), the commit that carries this
section's test file and implementation. The timestamp is withdrawn; no capture artifact exists.

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_verifier_dispatch_death.py -q`

Recorded partition (filtered node-id list — **not** a runner tail; no summary line, no exit
status): **11 failed / 2 passed**. Failed rows — every paragraph-dependent reading, the marker
guard, the corpus containment (the ban sentence does not exist yet: `assert 0 >= 1` on
`ban_lines`) and all four seeded-stream derivations:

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

The 2 rows not listed above are the containment scanner's negative control (the scanner can go
red on synthetic signal-sending samples) and the four-existing-conditions verbatim row
(untouched text).

## US3 — `tests/contract/test_dispatch_recipes_tdd_segment.py` (T017)

**Timing class: `red-run-timing-unverifiable`** — this section recorded no timestamp, only
"before T018". Test file, implementation and this section entered history in one commit
(`179cc8e1f`), so the ordering cannot be established from this range; no capture artifact
exists.

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_dispatch_recipes_tdd_segment.py -q`

Recorded partition (filtered node-id list — **not** a runner tail; no summary line, no exit
status): **3 failed / 4 passed**. Failed rows — the rule does not exist yet
(`the segment rule must be exactly one bullet in the section, found 0`):

```text
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_puts_the_package_boundary_between_test_writing_and_implementation
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_marker_appears_once_across_the_driver_references
FAILED tests/contract/test_dispatch_recipes_tdd_segment.py::test_the_rule_points_at_the_tdd_order_owner_without_restating_the_order
```

The 4 rows not listed above are the pre-change readings the suite pins as unchanged (stage
constant + package-boundary literals in the section; the stricter decomposition bound still in
`wp-gate.py` and absent from the section; zero `scripts/`+`agents/` diff since `1d6a6a8e9`;
source/mirror byte parity).

## US4 — `tests/unit/test_audit_budget_authorizations.py` (T022)

**Timing class: `red-run-timing-unverifiable`** — this section recorded no timestamp, only
"before T023". Test file, implementation and this section entered history in one commit
(`609f49f15`), so the ordering cannot be established from this range; no capture artifact
exists.

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_audit_budget_authorizations.py -q`

Recorded partition (filtered node-id list — **not** a runner tail; no summary line, no exit
status): **6 failed / 1 passed**. Failed rows — every sequence reading (the summary line does
not exist yet; authorization rows are still read as ledger rows):

```text
FAILED tests/unit/test_audit_budget_authorizations.py::test_malformed_members_are_named_one_by_one
FAILED tests/unit/test_audit_budget_authorizations.py::test_legacy_beside_authorizations_without_the_marker_is_named
FAILED tests/unit/test_audit_budget_authorizations.py::test_row_outside_the_latest_grant_is_named_with_row_and_latest_seq
FAILED tests/unit/test_audit_budget_authorizations.py::test_two_grants_are_judged_by_the_latest_grant
FAILED tests/unit/test_audit_budget_authorizations.py::test_legacy_only_reads_as_one_implicit_grant_with_the_unchanged_verdict
FAILED tests/unit/test_audit_budget_authorizations.py::test_no_sequence_and_no_legacy_reads_none
```

The section's prose also recorded a representative red assertion (`authorization summary line
missing; stdout='slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0
environment_failures=0 stages=6 complete=6 status=ok'`); it is retained as an author statement,
not as a captured reading. The one row not listed above is the unchanged exit-2 input-error
reading.

## US5 — `tests/contract/test_checkpoint_recurrence.py` + `tests/integration/test_checkpoint_recurrence_flow.py` (T028)

**Timing class: `red-run-timing-unverifiable`** — this section recorded no timestamp, only
"before T029". Test files, implementation and this section entered history in one commit
(`46abf9463`), so the ordering cannot be established from this range; no capture artifact
exists.

Command:
`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_checkpoint_recurrence.py tests/integration/test_checkpoint_recurrence_flow.py -q`

Recorded partition (filtered node-id list — **not** a runner tail; no summary line, no exit
status): **5 failed / 5 passed**. Failed rows — every protocol-section reading
(`the new '##' section is missing`):

```text
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_section_is_a_new_h2_after_the_published_state_check_not_a_sixth_part
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_entry_shape_and_identity_rule_are_declared_once
FAILED tests/contract/test_checkpoint_recurrence.py::test_counting_scope_and_legacy_readings_are_declared
FAILED tests/contract/test_checkpoint_recurrence.py::test_the_disposition_obligation_and_validity_predicate_are_stated
FAILED tests/contract/test_checkpoint_recurrence.py::test_report_rows_are_advisory_and_share_one_shape
```

The 5 rows not listed above are the fixture-derived walkthrough (identity normalization matches
the pair across differing whitespace; legacy reads 1 with bytes unchanged; the
missing-disposition and identity-less cases produce their named report rows) plus the
`SKILL.md` / existing-guard byte readings.
