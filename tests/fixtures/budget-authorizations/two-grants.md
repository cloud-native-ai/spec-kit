# Budget authorization fixture — two grants (case: two-grants)

Two `kind: authorizations` lines with strictly increasing `seq` and different
`scope`/`slots` (grant 1 is the narrower set). The ledger rows (baseline +
closure) fit only the latest grant, so a passing audit proves the judgment is
made by the latest grant, never by the earlier narrower one (C-401, C-402, C-406).

<!-- test-budget:begin -->
{"kind": "authorizations", "seq": 1, "date": "2026-11-01", "scope": {"selection": "targeted-set-v1"}, "slots": ["baseline"], "source": "line owner"}
{"kind": "authorizations", "seq": 2, "date": "2026-11-15", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"seq": 1, "slot": "baseline", "stage": "implement", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-15T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "na", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
{"seq": 2, "slot": "closure", "stage": "review", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-16T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "comm -13 baseline.txt final.txt -> 0 new failures", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
<!-- test-budget:end -->