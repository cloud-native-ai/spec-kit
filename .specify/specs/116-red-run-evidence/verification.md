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
post_change_commit=72c021d6ac2bed5642a1c1f55d665249ffb699a3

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

# -- Smoke test record (exactly one per feature; T026) --

smoke_command=env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py
smoke_exit_code=0
smoke_evidence_path=.specify/specs/116-red-run-evidence/test-evidence/smoke.txt

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=owner-definition-heading=1; guard red-first drill: RED 1 failed -> GREEN 5 passed; restore literal-count=1; git-diff-lines=0
SC-001_note=unique owner definition + validity/claim/capture/teeth-check/forward-only sentences; evidence test-evidence/sc001-mutation-drill.txt, us1-green.txt

SC-002_status=pass
SC-002_value=fixtures=19; accepted=3; absent-no-claim=1; rejected=15; mis_accept=0
SC-002_note=fixture matrix classification per V1 + gate-row extraction rejects all 12 shell-checkable invalid samples; evidence test-evidence/us1-green.txt, us2-green.txt, red-first-guard-run.txt

SC-003_status=pass
SC-003_value=duplicate_definition_count=0; pointer_hits: carrier+create-tasks+implement-feature+review clause
SC-003_note=FR-009 unit scan (anchored key/label lines outside owner/mirror/carrier) zero; class (iv) bound by the review pointer; evidence test-evidence/sc003-pointer-scan.txt, sc003-pointer-scan-post-review.txt

SC-004_status=pass
SC-004_value=new_failure_names=0 (comm -13, 15 baseline entries); smoke_fields key-line parity 1/1/1; rules statement-presence green
SC-004_note=additivity against implement-start baseline; existing smoke guard 17 passed unedited; evidence test-evidence/additivity-regression.txt, additivity-guards.txt

SC-005_status=pass
SC-005_value=six_pairs_cmp=identical; sync-mirrors --check rc=0 (23/140/134); regen-command-copies --check rc=0
SC-005_note=every changed shared/templates/skills-internal file lands byte-identically in its .specify mirror; evidence test-evidence/distribution-parity.txt, us1-mirror.txt, us2-mirror.txt, us3-mirror.txt

SC-006_status=pass
SC-006_value=labeled_blocks=1; block_scan_exit=0; names/count=8/8 sorted unique; evidence_path exists (11175 bytes)
SC-006_note=this feature's own red-run record captured at the T006 run, raw capture under test-evidence/; evidence test-evidence/red-first-guard-run.txt, red-block-consistency.txt, notes/red-first-evidence.md

# -- Joint acceptance (in-scope runtime-stack rows from requirements.md) --

RS-004_joint_acceptance=pass

# -- Deferred tasks (mirrors `[~]` rows in tasks.md) --

deferred_tasks=
deferred_reason_summary=none