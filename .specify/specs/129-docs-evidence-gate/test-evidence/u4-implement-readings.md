# U4 implement readings — 129-docs-evidence-gate (driver, 2026-12-16T09:55Z)

## 114 读数（两载体状态面）
- `.specify/features/129-docs-evidence-gate.md` **Status**: `Implemented`
- `.specify/features.md` 129 行 Status: `Implemented`（两载体一致）
- `tasks.md` open rows（`^- \[[ >]\]`）= 0

## 115 记录式硬门读数（阶段增补读数（115）(1)-(6)）
1. **载荷 + 身份行** ✓：`test-evidence/closure-verdict.json` 存在/非空/可解析；`test-evidence/stage-evidence-index.md` 身份行 `CLOSURE_READING_COMMIT=6fb04ae6fb99f33ed4cc65a7e3018b96afc36083`；被校验收尾提交 `55800a7c2248a2c710829ea0065e87e9069f266b` 的第一父 = `6fb04ae6fb99f33ed4cc65a7e3018b96afc36083`（`git rev-parse HEAD^` 实测匹配）
2. **载荷 verdict** ✓：`accept`（`claimed_status=Implemented`；`reasons=[]`；`waived=[]`；`final_path pass=5 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=5`）
3. **独立复跑** ✓：在收尾提交确切树（HEAD=55800a7c2）复跑 `closure-acceptance-check.py --spec-dir <SD> --repo . --json-out <SD>/test-evidence/u4-rerun.json` → rc 0，`verdict=accept`，`claimed_status=Implemented`，`waived=[]`（无豁免复现）；与载荷 `verdict` 一致（`u4-rerun.json`）
4. **身份匹配** ✓：`CLOSURE_READING_COMMIT` == 收尾提交第一父；两读数仅比较 verdict → 一致 `accept`
5. **U4 读数留痕** ✓：`test-evidence/implement.jsonl` 追加 `stage-status` 行（`command` / `rc=0` / `verdict=accept` / `payload=test-evidence/closure-verdict.json` / `rerun=test-evidence/u4-rerun.json`）
6. **收口后包含性读数**（一次性、有界）✓：`HARD_GATE_END_SHA` 已由收尾前值 `6fb04ae6f` 重写为被校验收尾提交 `55800a7c2`（提交 `98f9acce5`），运行 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py` → rc=1，**14 passed / 2 failed**，2 失败名 `test_u4_additive_readings_present`、`test_in_set_structural_invariants` 均在冻结基线 `baseline-failed.txt`（285 名）内，`comm -13` = 0 新失败（**非本线回归**，与 125 同两名历史基线失败）；原始输出 `test-evidence/u4-guard-run.txt`。判定范围恰为 `base..end` = `3152eaa21..55800a7c2`。
- 具名偏差（同 124/125 先例，已在载荷/索引披露）：两载体 `Implemented` 由 pkg4 T031 于 `6bdacf373` 翻转（先于本收尾读数）；`HARD_GATE_BASE_SHA` 取 feature base `3152eaa21`（非 `1a4f85e7b^`=`c1a77f060`）。
