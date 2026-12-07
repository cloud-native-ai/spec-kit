# Budget authorization fixture — row outside the latest grant (case: outside-latest-grant)

Two grants; the latest (seq 2) narrowed the slot set to `baseline` only. The
closure ledger row fits the earlier grant but not the latest, so it is named
with the row and the latest seq — and the audit must not fall back to the
earlier grant that would have accepted it (C-402, C-406).

<!-- test-budget:begin -->
{"kind": "authorizations", "seq": 1, "date": "2026-11-01", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 2, "date": "2026-11-20", "scope": {"selection": "targeted-set-v1"}, "slots": ["baseline"], "source": "line owner"}
{"seq": 1, "slot": "baseline", "stage": "implement", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-20T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "na", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
{"seq": 2, "slot": "closure", "stage": "review", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-21T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "comm -13 baseline.txt final.txt -> 0 new failures", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
<!-- test-budget:end -->