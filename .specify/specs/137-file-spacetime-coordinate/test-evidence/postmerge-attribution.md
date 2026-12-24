# 137 Post-Merge Gate — Attribution (U6)

- merge commit: `4446c4d60` (137-file-spacetime-coordinate → master, --no-ff, local, NO push)
- gate worktree: clean detached checkout at `4446c4d60` (`.specify/.tmp/sdd-loop/worktrees/postmerge-137`)
- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --serial --names-out postmerge-failed.txt -p no:cacheprovider`
- reading: **286 failed / 11939 passed / 4 skipped** in 1623.43s (27:03), single-process serial; `POSTMERGE_EXIT=1`
- baseline: implement-entry `baseline-failed.txt` 287 names (sha `ad651acc…`)
- diff: `LC_ALL=C comm -13` → **raw new = 3**; `comm -23` → **raw fixed = 4**

## Verdict: PASS — feature-caused new = 0

137's merge delta (vs base `2e4bfa60a`) is confined to path-time-positioning owner/fact/engine (root + mirror), framework-map, glossary, features.md, 6 path-time guards, records/retention/exec-quant. It touches **none** of the 3 raw-new subjects (`git diff --name-only … | grep loop_state_engine|loop-state.py|status_digest|status-digest` → empty).

### Raw new (3) — all order/env flakes, isolation 3/3 pass
Isolation rerun (targeted serial, clean gate worktree): `postmerge-new-isolation.txt` → **3 passed in 0.67s**.
1. `test_loop_state_engine.py::test_salvage_gate_requires_a_complete_record` — recovery_action stop-vs-retry, shared-process serial order/env sensitive (also flaked in closure slot; isolation passes).
2. `test_loop_state_engine.py::test_terminal_states_with_unknown_commit_baseline_never_verify` — same order/env mechanism.
3. `test_status_digest_unit.py::test_c43_two_renders_over_one_registry_are_byte_identical` — registry-state/order-sensitive byte-identical render; isolation passes.

### Raw fixed (4)
- `test_path_time_positioning_wiring.py::test_existing_owners_and_existing_carriers_compatible` — **genuine 137 red→green** (baseline at implement entry, old-protocol assertion; passes after wiring evolution).
- 3 others (`test_carrier_and_settlement` additive_fields / completion_path, `test_context_management_readonly` containment) — parallel-baseline-only flakes passing on serial clean tree.

### Environmental failures resolved on clean tree
The closure slot's `test_goal_migration::test_historical_face_is_not_empty` (root-owned probe-garbage grep permission-denied) and `test_settlement_carriers` signal-trap HUP/INT (60s load timeouts) **do not appear** in the clean detached gate worktree — confirming they were environment pollution / load flakes, not 137 regressions. Probe garbage was cleaned in the feature worktree; the gate worktree is a pristine checkout.

## Conclusion
Post-merge full-suite on the merged clean tree: feature-caused new = 0; raw new 3 fully attributed to order/env flakiness (isolation 3/3 pass, delta non-overlap); 1 genuine 137 improvement fixed. 137 merge validated. Combined with the closure slot (287 failed, feature-caused new 0, isolation 6/6) and U6 closure-acceptance accept (Ready for Review, 5/5, 61/61), Feature 137 is closed and landed on master at `4446c4d60`.