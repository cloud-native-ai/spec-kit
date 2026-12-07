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