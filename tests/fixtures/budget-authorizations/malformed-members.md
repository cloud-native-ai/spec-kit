# Budget authorization fixture — malformed members (case: malformed-members)

Ten `kind: authorizations` lines: missing `date` (seq 1), missing `scope`
(seq 2), empty `scope.selection` (seq 3), missing `slots` (seq 4), missing
`source` (seq 5), an out-of-set slot value (seq 6), a duplicate `seq` (second
seq 7 line), and a descending `seq` (seq 8 after seq 9). The unique strict
maximum seq 9 is valid, so no ledger-row violation is expected beyond the
member violations — every member must be named `authorization seq N: <problem>`
(C-403).

<!-- test-budget:begin -->
{"kind": "authorizations", "seq": 1, "scope": {"selection": "targeted-set-v1"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 2, "date": "2026-11-02", "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 3, "date": "2026-11-03", "scope": {"selection": ""}, "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 4, "date": "2026-11-04", "scope": {"selection": "full-suite"}, "source": "line owner"}
{"kind": "authorizations", "seq": 5, "date": "2026-11-05", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"]}
{"kind": "authorizations", "seq": 6, "date": "2026-11-06", "scope": {"selection": "full-suite"}, "slots": ["baseline", "overtime"], "source": "line owner"}
{"kind": "authorizations", "seq": 7, "date": "2026-11-07", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 7, "date": "2026-11-08", "scope": {"selection": "targeted-set-v1"}, "slots": ["baseline"], "source": "line owner"}
{"kind": "authorizations", "seq": 9, "date": "2026-11-09", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"kind": "authorizations", "seq": 8, "date": "2026-11-10", "scope": {"selection": "full-suite"}, "slots": ["baseline", "closure"], "source": "line owner"}
{"seq": 1, "slot": "baseline", "stage": "implement", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-10T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "na", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
{"seq": 2, "slot": "closure", "stage": "review", "purpose": "fixture", "trigger": "scheduled", "at": "2026-11-11T00:00:00Z", "command": "bash scripts/bash/run-tests.sh --names-out names.txt", "selection_basis": "full-suite", "rc": 0, "passed": 10, "failed": 0, "failed_names_path": "names.txt", "baseline_compare": "comm -13 baseline.txt final.txt -> 0 new failures", "evidence_ptr": "logs/run.log", "merge_source": "na", "merged_at": "na"}
<!-- test-budget:end -->