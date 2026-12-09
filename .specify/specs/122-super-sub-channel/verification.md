# Verification Log — 122-super-sub-channel

Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）· implement 阶段验证记录。
本文件是 red-run record 的**唯一承载文件**（GATE-5 owner 句）；SC-001…SC-013 的逐条 status/evidence 行由本阶段后续验证行（T052）补齐，本文件先落 T007 的红跑块并在 T011 追加绿跑与计数读数。

## Red-run record — tests/contract/test_communication_channel.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T007（US1，blockedBy T005/T006/T059）；红跑发生在 T008 通道节落地之前，当前树按预期红。
- **Date (UTC)**: 2026-12-09T12:04Z（T007 采集时点）
- **Red-first 原因判定**: 失败原因为**制品缺失**而非断言写错——9 条为 `AssertionError: artifact missing: owner page carries no '## Communication Channel (通信通道)' section`，1 条为 `AssertionError: subagent-definitions.md must carry exactly one channel pointer line, found 0`。
- **失败名与计数一致性**: 名单文件 10 行 = `red_run_failing_count=10`；测试集为 `tests/contract/test_communication_channel.py` 的全部 10 个计划测试函数（C-001…C-005 / C-011+C-044 / C-012 / C-017 / C-018 / C-019 的承载断言）。

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_communication_channel.py --names-out .specify/specs/122-super-sub-channel/test-evidence/red-communication-channel.txt
red_run_exit_code=1
red_run_failing_count=10
red_run_failing_names=tests/contract/test_communication_channel.py::test_additive_fields_only,tests/contract/test_communication_channel.py::test_channel_scope_boundary_stated,tests/contract/test_communication_channel.py::test_closed_two_member_classification,tests/contract/test_communication_channel.py::test_inadmissible_transport_named,tests/contract/test_communication_channel.py::test_no_copied_protocol_semantics,tests/contract/test_communication_channel.py::test_owner_page_existing_guards_unbroken,tests/contract/test_communication_channel.py::test_pointer_surface,tests/contract/test_communication_channel.py::test_selection_rule_single_owner,tests/contract/test_communication_channel.py::test_single_defining_body,tests/contract/test_communication_channel.py::test_terminology_boundary
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-communication-channel.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_communication_channel.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
# failed-name list written: .specify/specs/122-super-sub-channel/test-evidence/red-communication-channel.txt (10 entries) passes=1
============================== 10 failed in 6.26s ==============================
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。

## T011 — US1 绿跑与通道分类的定义性正文计数读数

- **Green-run（T008/T009/T010 之后）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_communication_channel.py --names-out .specify/.tmp/pkg1/t011.names.txt`
  - rc = `0`；`10 passed in 6.33s`（与红跑同一测试集：10 个计划测试函数全部转绿）。
- **定义性正文计数（SC-001 的支撑读数；扫描范围按 `contracts/channel-owner.contract.md` C-001：框架源树 `shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`src/`、`docs/` 及其 `.specify/` 镜像子树；`.specify/specs/**` 显式排除；例外 (i) 的逐字节镜像以哈希等同排除）**：
  - 判别实现：`tests/contract/test_communication_channel.py` 的 `_defining_paragraphs` / `_defining_body_offenders`（C-001 成员级判别规则的机械形态；段落内同时出现 `protocol` 与 `stdio` 两个机器标识的枚举 + 规范语气词，且未在同段内让渡给 owner 页路径）。
  - 读数命令：`/usr/bin/python3 - <<EOF`（导入该测试模块并调用 `_scan_sources()` + `_defining_body_offenders()`）。
  - 读数：`scan_scope_files=951`；**`defining_body_count=1`**；`defining_body_files=['shared/definitions/superagent-definitions.md']`。
  - 结论：通道分类的规范性定义正文**恰 1 处**（owner 页通道节）；其余出现位置均为路径引用或例外集成员（SC-001 判据满足）。
- **种植逆样本（守卫不盲的实树演练）**：
  1. 在扫描范围内种植 `shared/definitions/channel-second-copy-drill.md`（一份成员枚举）→ `tests/contract/test_communication_channel.py::test_single_defining_body` **转红**，失败信息逐字点名该文件：`the channel classification has a defining body outside the owner page: ['shared/definitions/channel-second-copy-drill.md']`（rc=1）。
  2. 删除种植文件后复跑同一测试 → `1 passed`（rc=0）；`git status --porcelain` 无该文件的任何残留（恢复校验通过）。
- **既有 owner 守卫合并读数（C-019 的不破佐证）**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_communication_channel.py tests/contract/test_superagent_definitions.py tests/contract/test_superagent_zero_mechanism.py tests/contract/test_instructions_budget_superagent_section.py tests/contract/test_role_transition_payload.py` → rc=0，`52 passed in 6.46s`。
- **结论**：T011 的绿跑、计数读数与逆样本转红三项全部成立；本行读数支撑 SC-001 / SC-002 的后续采集（SC 矩阵的逐条 status 由 T052 认领）。
## Red-run record — tests/contract/test_channel_probe.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T013（US2，blockedBy T005/T012/T059）；红跑发生在 T014 探测脚本落地之前，当前树按预期红。
- **Date (UTC)**: 2026-12-09T14:37Z（T013 采集时点）
- **Red-first 原因判定**: 失败原因为**制品缺失**——17 个计划测试函数全部以 `AssertionError: artifact missing: scripts/python/channel-probe.py has not landed yet (T014)` 失败（全覆盖采集中的 34 处同文断言 = 17 失败 × 并行/串行两趟）；无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 17 行 = `red_run_failing_count=17`（runner 两趟合计：并行趟 `16 failed` + 串行趟 `1 failed`）；测试集为 `tests/contract/test_channel_probe.py` 的全部 17 个计划测试函数。

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_probe.py --names-out .specify/specs/122-super-sub-channel/test-evidence/red-channel-probe-names.txt
red_run_exit_code=1
red_run_failing_count=17
red_run_failing_names=tests/contract/test_channel_probe.py::test_capability_matrix_untouched,tests/contract/test_channel_probe.py::test_declared_fact_is_not_a_reading,tests/contract/test_channel_probe.py::test_declared_fact_mismatch_is_named,tests/contract/test_channel_probe.py::test_five_family_table_unchanged,tests/contract/test_channel_probe.py::test_ladder_closed_and_named,tests/contract/test_channel_probe.py::test_marker_sets_are_conjunctive,tests/contract/test_channel_probe.py::test_no_cache_no_registry,tests/contract/test_channel_probe.py::test_output_shape_and_exit_codes,tests/contract/test_channel_probe.py::test_probe_host_surface,tests/contract/test_channel_probe.py::test_probe_runs_before_dispatch,tests/contract/test_channel_probe.py::test_protocol_descriptor_and_shape_tables,tests/contract/test_channel_probe.py::test_scan_is_static_read_only,tests/contract/test_channel_probe.py::test_script_interface_contract,tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier,tests/contract/test_channel_probe.py::test_three_runs_byte_identical,tests/contract/test_channel_probe.py::test_timeout_and_unreadable_are_distinct,tests/contract/test_channel_probe.py::test_zero_side_effect_and_no_process
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-probe.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not serial and not slow" tests/contract/test_channel_probe.py
# test runner: mode=parallel workers=auto dist=load passes=2 tier=fast excluded_slow=0
============================== 16 failed in 6.27s ==============================
========================== 1 failed, 16 deselected in 0.08s ===========================
# failed-name list written: .specify/specs/122-super-sub-channel/test-evidence/red-channel-probe-names.txt (17 entries) passes=2
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。
