# Verification Log — 116-red-run-evidence

<!--
  Populated during /speckit.implement. The record lines below are the record; a human table,
  when rendered later, is a view of them. Schemas are owned by
  shared/workflow/acceptance-hardening.md § Verification Vocabulary.
-->

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=a122a903d2701abaf3eb134260e3f8886167a51d
baseline_date=2026-12-02
baseline_branch=116-red-run-evidence

# -- /speckit.implement results --

implementation_date=2026-12-02
post_change_commit=pending

# -- Red-run record (captured at the moment of the run; T006) --
# Label + the five keys; the record is the observation of the structural guard's first
# intended red run, captured before any story implementation landed. The raw capture
# (command, output, exit status) is the evidence path.

## Red-run record — tests/contract/test_red_run_record.py
red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py
red_run_exit_code=1
red_run_failing_count=8
red_run_failing_names=tests/contract/test_red_run_record.py::test_carrier_keys_and_presence_condition, tests/contract/test_red_run_record.py::test_claim_surface_pointers, tests/contract/test_red_run_record.py::test_gate_row_present_and_conditional, tests/contract/test_red_run_record.py::test_owner_definition_elements_present_once, tests/contract/test_red_run_record.py::test_owner_mirror_identity, tests/contract/test_red_run_record.py::test_owner_validity_rule_and_claim_rule, tests/contract/test_red_run_record.py::test_review_pointer, tests/contract/test_red_run_record.py::test_tasks_and_implement_pointers
red_run_evidence_path=.specify/specs/116-red-run-evidence/test-evidence/red-first-guard-run.txt

# -- Smoke test record (exactly one per feature; filled at T026 with the feature smoke) --

# -- Success Criteria evaluation --

SC-001_status=unknown
SC-001_value=pending
SC-001_note=owner definition uniqueness + validity rule; measured by the US1 verification and the mutation drill

SC-002_status=unknown
SC-002_value=pending
SC-002_note=fixture matrix classification with zero mis-accept; measured by the fixture legs

SC-003_status=unknown
SC-003_value=pending
SC-003_note=pointer scan across the four claim surfaces; measured after the US2/US3 pointer edits

SC-004_status=unknown
SC-004_value=pending
SC-004_note=additivity against the implement-start failure-name baseline

SC-005_status=unknown
SC-005_value=pending
SC-005_note=distribution parity for the six changed source/mirror pairs

SC-006_status=unknown
SC-006_value=pending
SC-006_note=this feature's own red-run record resolves to its raw capture under test-evidence/

# -- Joint acceptance (in-scope runtime-stack rows from requirements.md) --

RS-004_joint_acceptance=unknown

# -- Deferred tasks (mirrors `[~]` rows in tasks.md) --

deferred_tasks=
deferred_reason_summary=none