# Mutation Drills — 136-sdd-loop-efficiency (T043)

- **Date**: 2026-12-23 (UTC 2026-12-22)
- **Line / Run / Attempt**: `136-sdd-loop-efficiency` / `r20261222T154500Z-136a` / `implement-wp08`
- **Rule**: one drill per direction (direction 1, direction 2, direction 3 WG-19, direction 4): a temporary mutation turns a named guard red (rc != 0), the captured bytes are restored, the same suite turns green (rc = 0), and the restored sha256 equals the formal file's sha256 on the current tree (verified 2026-12-22T17:53Z). Raw captures: `test-evidence/us{1,2,3,5}-mutation.txt`.

## Direction 1 — `stage-prompts.md` (T011, PD-07)

- **Mutation**: removed the single 批处理纪律 (c) discipline line from the § 第②段 fenced block: `- 批处理纪律 (c)：只读任务所需行段/条款，不要整文件反复注入。`
- **sha256**: before `7ddbef3d76327f6e4672ae5ccc6f788fc48839de19c324d7a69611e0887ec656` → mutated `7600c2ec2df8cdf95c1e742ca088a5f6d3c5f9dcfbe97a2e5ebded84af5f6849`
- **Red run**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` → rc=`1`; `1 failed, 9 passed in 0.09s`
- **Failing test name**: `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py::test_pd02_c_reads_needed_ranges_not_whole_file_reposts` (`AssertionError: PD-02(c) missing: read only the needed line ranges/clauses, not whole-file reposts`)
- **Restore & green re-run**: restored bytes sha256 `7ddbef3d76327f6e4672ae5ccc6f788fc48839de19c324d7a69611e0887ec656` (equals before); mutation-only diff empty (`git diff --exit-code` rc 0); re-run same command → rc=`0`, `10 passed in 0.08s`
- **Restored sha256 vs formal tree file (current)**: `7ddbef3d76327f6e4672ae5ccc6f788fc48839de19c324d7a69611e0887ec656` — **identical**

## Direction 2 — `state-awareness.md` (T017, CB-13)

- **Mutation**: removed the single CB-05 threshold-trigger line containing the 80% literal (`- **阈值触发（CB-05，单点 owner）**：… **80%** …`).
- **sha256**: before `b79a9b01a29b5fa06ee9fcd3d5b3f95b4752acb6092711028de466fdd68327ce` → mutated `ff21362038017c47aa63d6776afd82efd09008e8a4a3096d353f66cc23d7db23`
- **Red run**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q` → rc=`1`; `1 failed, 25 passed in 1.51s`
- **Failing test name**: `tests/contract/test_sdd_loop_driver_context_budget.py::test_cb05_threshold_80_single_owner_literal` (`AssertionError: the 80% trigger value must be defined once in the lifecycle owner`)
- **Restore & green re-run**: restored captured bytes sha256 `b79a9b01a29b5fa06ee9fcd3d5b3f95b4752acb6092711028de466fdd68327ce` (equals before); mutation-only diff empty; re-run same command → rc=`0`, `26 passed`
- **Restored sha256 vs formal tree file (current)**: `b79a9b01a29b5fa06ee9fcd3d5b3f95b4752acb6092711028de466fdd68327ce` — **identical**

## Direction 3 (WG-19) — `wp-gate.py` (T025)

- **Mutation**: reversed the WG-19 check by inserting an early return at the top of `_parallel_admission_findings` (right after `findings = []`): `return findings` — candidate-pair / closed-set reason evaluation disabled.
- **sha256**: before `192bb6b81afb12a0aa1dc05cf4a3555f0e79d0a02b0449fae71ba16652226a66` (77201 bytes) → mutated `1c6a8e64d8153c2590c86f4468a9838071cddc9bef1718a16ddbe54e8a99bdb0`
- **Red run**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/unit/test_wp_gate.py -q` → rc=`1`; `5 failed, 88 passed, 2 warnings in 0.42s`
- **Failing test names** (all `tests/unit/test_wp_gate.py::`): `test_wg19_shared_tree_without_reason_rejects_serial_unjustified`, `test_wg19_out_of_set_reason_code_rejects`, `test_wg19_empty_reason_evidence_rejects`, `test_wg19_non_string_reason_code_rejects`, `test_wg19_missing_serial_reason_fact_exits_two`
- **Restore & green re-run**: restored bytes sha256 `192bb6b81afb12a0aa1dc05cf4a3555f0e79d0a02b0449fae71ba16652226a66` (equals before, 77201 bytes); mutation-only diff empty (`git diff --exit-code` rc 0); re-run same command → rc=`0`, `93 passed, 2 warnings in 0.34s`
- **Restored sha256 vs formal tree file (current)**: `192bb6b81afb12a0aa1dc05cf4a3555f0e79d0a02b0449fae71ba16652226a66` — **identical**

## Direction 4 — `efficiency-model.md` §2.9 (T036, TI-09)

- **Mutation**: in the owner §2.9 一般定向小集 bullet replaced the single operative token `--workers 4` with `--workers` (occurrence count asserted == 1 before replacement).
- **sha256**: before `333b64f30e70e8748372df3e111238be3a902d9de04e7933fbba0347c7853188` → mutated `988577c7825c883c96458b1326d92c0ed56463953f2d3b012aac88b018006e91`
- **Red run**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q` → rc=`1`; `4 failed, 20 passed in 0.11s`
- **Failing test names** (all `tests/contract/test_sdd_loop_driver_test_invocation_convention.py::`): `test_ti_01_owner_carries_no_drift_issues`, `test_ti_02_owner_2_9_carries_all_operative_tokens`, `test_ti_02_owner_2_9_maps_general_targeted_small_set_to_workers_4`, `test_ti_05_mutated_owner_missing_workers_token_turns_guard_red`
- **Restore & green re-run**: restored via captured bytes (`git checkout --` on clean file at `0fd98d0dc`), sha256 `333b64f30e70e8748372df3e111238be3a902d9de04e7933fbba0347c7853188` (equals before); mutation-only diff empty; re-run same command → rc=`0`, `24 passed in 0.08s`
- **Restored sha256 vs formal tree file (current)**: `333b64f30e70e8748372df3e111238be3a902d9de04e7933fbba0347c7853188` — **identical**

## Summary table

| Direction | Subject | Red rc | Failing tests | Green rc after restore | Restore sha256 == current formal sha256 |
|-----------|---------|--------|---------------|------------------------|------------------------------------------|
| 1 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | 1 | 1 | 0 | yes (`7ddbef3d…c656`) |
| 2 | `skills/external/sdd-loop-driver/references/state-awareness.md` | 1 | 1 | 0 | yes (`b79a9b01…27ce`) |
| 3 (WG-19) | `skills/external/sdd-loop-driver/scripts/wp-gate.py` | 1 | 5 | 0 | yes (`192bb6b8…6a66`) |
| 4 | `skills/external/sdd-loop-driver/references/efficiency-model.md` | 1 | 4 | 0 | yes (`333b64f3…3188`) |
