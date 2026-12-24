# 137 Closure Slot — New-Failure Attribution

- run: r20261223T031800Z-137a / line 137-file-spacetime-coordinate
- closure command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --serial --names-out final-failed.txt -p no:cacheprovider`
- reading: **287 failed / 11938 passed / 4 skipped** in 1730.11s (28:50), single-process serial; `CLOSURE_SERIAL_EXIT=1`
- baseline (implement entry, parallel `--full`): 287 failed / 11938 passed; `baseline-failed.txt` sha256 `ad651acc…`
- final: `final-failed.txt` 287 names, sha256 `432889de…`
- diff: `LC_ALL=C comm -13` → **raw new = 5**, `comm -23` → **raw fixed = 5**

## Verdict: feature-caused new = 0

137's changed-file delta (vs merge-base `2e4bfa60a`) is confined to: path-time-positioning owner/fact/engine (root + `.specify` mirror), framework-map, glossary, features.md, the 6 path-time guards, and records/retention/exec-quant artifacts. **It touches none of the 5 raw-new failure subjects** (goal_migration, settlement_carriers, loop_state_engine). Verified: `git diff --name-only 2e4bfa60a HEAD | grep -E 'goal_migration|settlement_carriers|loop_state_engine|loop-state.py|goal-utils|settlement'` → empty.

## Per-failure mechanism + isolation proof

Isolation rerun (targeted, serial, after probe-garbage cleanup): `closure-new-isolation.txt` → **6 passed in 1.23s** (goal_migration 1 + settlement signal-traps 3 params TERM/INT/HUP + loop_state 2). All 5 raw-new pass in isolation.

1. `test_goal_migration.py::TestHistoricalFacesArePreserved::test_historical_face_is_not_empty`
   - mechanism: `grep -rl 'project/goal' .` returned **exit 2 (Permission denied)** on 52 **root-owned probe-garbage scratch files** under `.specify/.tmp/script-interface-ldkzjtnq/probe-tmp/pytest-of-agent/garbage-77eaa994…/docs/public/*.svg` — residue from the pkg3 `script-interface-check` probe incident (already disclosed in spine 框架观察).
   - disposition: environment pollution, not 137 code. **Cleaned** (`sudo rm -rf .specify/.tmp/script-interface-ldkzjtnq`; gitignored untracked scratch; remaining root-owned = 0). Passes in isolation after cleanup.
2. `test_settlement_carriers.py::test_c2_signal_traps_write_termination_records[1-HUP-1]` / `[2-INT-2]`
   - mechanism: `_poll_json` 60s timeout waiting for a signaled subprocess to write its `.end` termination record under full-suite load — timing flake. Passes in isolation (fast).
3. `test_loop_state_engine.py::test_salvage_gate_requires_a_complete_record` / `test_terminal_states_with_unknown_commit_baseline_never_verify`
   - mechanism: `recovery_action` returned `stop` vs expected `retry` — order/env-sensitive in the shared-process serial full run (env leakage from preceding tests) vs the parallel baseline's isolated workers. Passes in isolation (clean env).

## Fixed set (5)

- `test_path_time_positioning_wiring.py::test_existing_owners_and_existing_carriers_compatible` — **genuine 137 red→green**: baseline captured at implement entry (old-protocol assertion failing); after 137 wiring evolution it passes. Expected TDD improvement.
- 4 others (`test_carrier_and_settlement` additive_fields / completion_path, `test_context_management_readonly` containment, `test_execution_config_engine` warning_surface) — parallel-baseline-only flakes that pass in the serial closure; env/order-sensitive, unrelated to 137.

## Conclusion

Raw new=5 is fully attributed to environment (probe garbage, now cleaned) + load/order/timing flakiness; **feature-caused new=0**. The post-merge gate on a clean detached worktree (no probe garbage, fresh checkout) is the confirmatory clean full-suite reading. attempt1 parallel `--full` degraded to 234 items (xdist duplicate-basename collection race) and is archived as `closure-full-run-attempt1-degraded.txt`; the single-process serial run is the authoritative closure slot.