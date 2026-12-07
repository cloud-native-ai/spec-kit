# Budget authorization fixture — legacy only (case: legacy-only)

No `kind: authorizations` line; the baseline execution row carries the legacy
single value `test_budget_after_baseline`. Read as one implicit, non-restrictive
grant (seq 1) with `implicit` in the summary; the ledger verdict is exactly the
pre-change one (C-404).

<!-- test-budget:begin -->
{"seq": 1, "slot": "baseline", "stage": "implement", "purpose": "fixture", "trigger": "scheduled", "at": "2026-10-20T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "na", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na", "test_budget_after_baseline": "baseline:1 closure:1"}
{"seq": 2, "slot": "closure", "stage": "review", "purpose": "fixture", "trigger": "scheduled", "at": "2026-10-21T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "comm -13 baseline.txt final.txt -> 0 new failures", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
<!-- test-budget:end -->