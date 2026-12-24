# Post-merge gate — attribution (U6, 2026-12-25)

- Worktree: clean detached worktree at master (1e2572970)
- Command: 
- Summary: 286 entries (parallel 284 failed / 12008 passed / 4 skipped + serial 2 failed / 16 passed); sha256 b7c1103807cdf87562ec6b95...
- Name-level diff vs baseline (284): new 3 / fixed 1
- New 3 (all attributed env/load-timing, feature-caused new = 0):
  1. tests/contract/test_context_management_readonly.py::test_containment_claims_are_decidable — concurrency .pytest_cache creation race (same class as 138 post-merge); isolated rerun: 4 passed.
  2. tests/contract/test_settlement_carriers.py::test_c2_signal_traps_write_termination_records[1-HUP-1] — 60s timeout under xdist load (signal-seat.end never written); isolated rerun: 30 passed.
  3. tests/contract/test_settlement_carriers.py::test_c2_signal_traps_write_termination_records[2-INT-2] — same as #2.
- Feature-caused new failures: 0. Result: PASS with attribution.
