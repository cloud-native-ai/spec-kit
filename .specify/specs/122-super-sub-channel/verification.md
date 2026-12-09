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

## T018 — US2 全绿跑与探测确定性/零副作用读数（SC-003 / GATE-10）

- **Green-run（T014–T017 之后）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_probe.py --names-out .specify/.tmp/pkg2/t018-green.names.txt`
  - rc = `0`；pytest 摘要（逐字）：并行趟 `16 passed in 11.34s` + 串行趟 `1 passed, 16 deselected in 0.18s`（17 个计划测试函数全部转绿；failed-name 列表 0 entries）。
  - 证据：`.specify/specs/122-super-sub-channel/test-evidence/us2-channel-probe-green.txt`（命令、完整输出与退出码全量捕获）。
- **确定性（同一 CLI 与同一输入，各连续 3 次；比较对象 = 探测脚本的 stdout 与退出码，不是调用方写入的探测记录）**：
  - 夹具 `channel-fixture-acp`：rc = `0/0/0`；三次 stdout 的 sha256 均为 `b31635518c48b807bec1f0b22e1c733b3db9dfd1db7128c7660a666da9fd8a8a`；`cmp -s` 两两比较 rc = 0（逐字节相同）。
  - 真实 CLI `qodercli`：rc = `0/0/0`；三次 stdout 的 sha256 均为 `23574a85290aa71acaf8a1f3371943082828575c7aeb2d99b6c4a986002d2766`；`cmp -s` 两两比较 rc = 0（逐字节相同）。
- **工作树 delta**：探测组前后两次 `git status --porcelain` 读数逐行相同（`diff` 空 = delta-empty；MUST NOT 要求该读数本身为空——本窗口读数内容为当时未提交的本特性产物）。
- **零进程 / 零端口（SC-003 成员 ②③）**：对两个对象各做一次 `strace -f -qq -e trace=process,network` 审计——`clone|fork|socket|bind|listen|connect` 命中数 = **0**，trace 只含 strace 启动解释器的 1 条 execve 与 1 条 `exit_group(0)`；新增子进程计数 = 0、监听/绑定套接字计数 = 0。
- **`surface-timeout` 分支未触发**：六份输出逐个 `grep -c surface-timeout` 均为 `0`（三次运行均未触发；如触发须按 fast-fail 具名上报，未发生）。
- 证据：`.specify/specs/122-super-sub-channel/test-evidence/us2-probe-determinism.txt`（命令、六份原始输出摘要与全量样本、两份 trace 全文、两次工作树读数全文）。

## T060 — FR-032 承载与验证：`supported` 读数的可采纳性前提（C-080 / SC-004）

- **Owner 页表二读数（T008 落地；`## Communication Channel (通信通道)` 的载体形态判定表，逐字）**：

```
| carrier shape | reading | reason |
|---|---|---|
| `stdio-protocol` | `unsupported` | `transport-conflicts-completion-path` |
| `http-port-protocol` | `unsupported` | `envelope-requires-port` |
| `local-socket-protocol` | `supported` | `admissible-carrier-declared` |
| `undeclared-carrier` | `undetermined` | `envelope-unverifiable` |
```

  判据：`supported` 行只对应**可采纳**载体形态（`local-socket-protocol`，保留形态）；移除/替换完成判定路径的形态（`stdio-protocol`）读数为 `unsupported` + 具名载体形态理由。表二无「读数 `supported` 但形态不可采纳」的行。
- **探测脚本按 C-080 判定（T014 落地；逆样本 `channel-fixture-inadmissible-carrier`：命中 acp 合取标记、载体形态 `stdio-protocol`）**：
  - 命令：`PATH=tests/fixtures/channel/executables:$PATH python3 scripts/python/channel-probe.py --cli channel-fixture-inadmissible-carrier --declared-fact <declared-fact.json>`（declared fact 声明 `capability_reading = supported`）。
  - rc = `0`；读数 = `unsupported`；理由 = `transport-conflicts-completion-path`；`carrier_shape` = `stdio-protocol`；`matched_protocol` = `acp`；`capability_reading` **不是** `supported`；`declared_fact_mismatch` 具名（`source` + `declared_reading` / `probe_reading`）。
  - 声明事实不提升读数（上一条的 mismatch 读数）；**CLI 名称**不提升读数（同内容以宣称性名称复探 → 同一读数与理由，`test_supported_requires_admissible_carrier` 断言）；**子代理自述 / 提示词措辞**无输入面（`--help` 的选项域只有 `--cli` / `--declared-fact` / `-h` / `--help` / `--version`，测试断言无其它选项）。
  - 选择层不提升：owner 页选择投影表的 `protocol` 行以「读数 `supported` **且载体形态可采纳**」为前提；该夹具的探测读数在任何派发声明下都不是 `supported`，故按 C-006 只能落 `stdio`（选择层矩阵的逐格读数归 US3 T026；本行只承载探测层与 owner 页表二读数）。
- **唯一入口验证**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier --names-out .specify/.tmp/pkg2/t060.names.txt`
  - rc = `0`；pytest 摘要（逐字）：`1 passed in 6.28s`；failed-name 列表 0 entries。
- **结论**：FR-032 / C-080 的探测层承载成立——`supported` 的可采纳性前提不可绕过，逆样本读数为 `unsupported` + 具名载体形态理由（SC-004 的探测侧读数）。

## Red-run record — tests/contract/test_channel_selection.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T020（US3，blockedBy T005/T019/T059）；红跑发生在 T021 / T022 / T023 落地之前，当前树按预期红。
- **Date (UTC)**: 2026-12-09T20:06Z（T020 采集时点）
- **Red-first 原因判定**: 失败原因为**制品缺失**——8 条为派发面（`skills/internal/run-agent/SKILL.md`）缺失通道选择、具名回退记录、FR-034 冲突行、FR-035 重试语义、C-039 一致性披露、C-042 注入保留与 C-043 反嵌套绕过禁令的具名断言；1 条为**附加字段缺失**（`skills/internal/create-team/scripts/dispatch.sh` 与 `skills/external/sdd-loop-driver/scripts/stage-runner.sh` 尚未在既有记录上写入六个通道附加字段）。无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 9 行 = `red_run_failing_count=9`；测试集为 `tests/contract/test_channel_selection.py` 的 13 个计划测试函数中按预期红的 9 个；其余 4 个（`test_selection_matrix_exhaustive` / `test_reading_domain_closed` / `test_every_probe_outcome_named` / `test_undetermined_is_conservative_fallback`）由 US1 / US2 的 owner 页面与探测宿主面承载，当前已绿。

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_selection.py --names-out .specify/specs/122-super-sub-channel/test-evidence/red-channel-selection-names.txt
red_run_exit_code=1
red_run_failing_count=9
red_run_failing_names=tests/contract/test_channel_selection.py::test_anti_nesting_unchanged,tests/contract/test_channel_selection.py::test_channel_fields_land_on_existing_records,tests/contract/test_channel_selection.py::test_channel_identity_conflict_is_named,tests/contract/test_channel_selection.py::test_divergence_is_disclosed,tests/contract/test_channel_selection.py::test_fallback_record_complete,tests/contract/test_channel_selection.py::test_injections_present_on_both_channels,tests/contract/test_channel_selection.py::test_no_silent_fallback,tests/contract/test_channel_selection.py::test_retry_uses_new_label_and_keeps_old_evidence,tests/contract/test_channel_selection.py::test_supported_selects_protocol
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-channel-selection.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_channel_selection.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
========================= 9 failed, 4 passed in 6.26s ==========================
# failed-name list written: .specify/specs/122-super-sub-channel/test-evidence/red-channel-selection-names.txt (9 entries) passes=1
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。
