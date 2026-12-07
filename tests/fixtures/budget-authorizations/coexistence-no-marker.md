# Budget authorization fixture — coexistence without marker (case: coexistence-no-marker)

One authorization line beside an execution row carrying
`test_budget_after_baseline` without the `legacy: true` / `derived_from_seq`
marker — the retained legacy value must not keep claiming a budget unmarked
beside the sequence; the row is named (C-405).

<!-- test-budget:begin -->
{"kind": "authorizations", "seq": 1, "date": "2026-11-01", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"seq": 1, "slot": "baseline", "stage": "implement", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-01T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "na", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na", "test_budget_after_baseline": "baseline:1"}
{"seq": 2, "slot": "closure", "stage": "review", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-02T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "comm -13 baseline.txt final.txt -> 0 new failures", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
<!-- test-budget:end -->