# Verification Log — 122-super-sub-channel

Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）· implement 阶段验证记录。
本文件是 red-run record 的**唯一承载文件**（GATE-5 owner 句）；SC-001…SC-013 的逐条 status/evidence 行由本阶段后续验证行（T052）补齐，本文件先落 T007 的红跑块并在 T011 追加绿跑与计数读数。

# -- Baseline (implement entry; captured before any implement work changed the tree) --

baseline_commit=15beae857cb39f5b7f7ef4695e74940afee4b475
baseline_date=2026-12-09
baseline_branch=122-super-sub-channel
baseline_failed_names=237
baseline_failed_names_path=.specify/specs/122-super-sub-channel/baseline-failed.txt

基线来源：`notes/pre-change-measurements.md`（T001；采集窗口 2026-12-09T11:56Z–12:02Z，HEAD `15beae857`；采集时点工作树仅有一个本包自产未跟踪证据文件）。

# -- Implementation results --

implementation_date=2026-12-09
EVIDENCE_DIR=.specify/specs/122-super-sub-channel/test-evidence

被测树的身份不写在本文件——本文件是它所描述之树的一部分，不能命名自己的提交；读数身份（`CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT`）与载荷相邻记录于 `test-evidence/stage-evidence-index.md`。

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

## T026 — C-038 夹具矩阵逐格读数与「stdio 且理由缺失」计数（SC-004）

- **Green-run（T025 之后）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_selection.py --names-out .specify/.tmp/pkg3a2/t026-green.names.txt`
  - rc = `0`；pytest 摘要（逐字）：`13 passed in 6.28s`；failed-name 列表 0 entries。
- **C-038 逐格读数（夹具 `tests/fixtures/channel/selection-matrix.json`，八格 = 四读数格 × 两派发声明；选中通道与 `channel_reason` 由测试模块自身的机械判定形态 `_decide` 逐格重放）**：

| cell_id | channel_preference | capability_reading（格内读数） | carrier_shape | 选中通道 | channel_reason |
|---|---|---|---|---|---|
| auto-supported-admissible | auto | supported | local-socket-protocol | protocol | capability-supported |
| auto-supported-inadmissible | auto | supported | stdio-protocol | stdio | capability-unsupported |
| auto-unsupported | auto | unsupported | null | stdio | capability-unsupported |
| auto-undetermined | auto | undetermined | undeclared-carrier | stdio | capability-undetermined-conservative |
| stdio-only-supported-admissible | stdio-only | supported | local-socket-protocol | stdio | declared-stdio-only |
| stdio-only-supported-inadmissible | stdio-only | supported | stdio-protocol | stdio | declared-stdio-only |
| stdio-only-unsupported | stdio-only | unsupported | null | stdio | declared-stdio-only |
| stdio-only-undetermined | stdio-only | undetermined | undeclared-carrier | stdio | declared-stdio-only |

  - 逐格与夹具期望相等：`decided_matches_expected=True`；`matrix_offenders=[]`（0 个格与 C-006 两步规则不一致）。
  - 「支持但载体形态不可采纳」维两格（SC-004 逐格理由规则）：`auto` 格 = `stdio` + `capability-unsupported`，`capability_reason` 点名载体形态理由 `transport-conflicts-completion-path`（落盘读数按 C-080 降级为 `unsupported`）；`stdio-only` 格 = `stdio` + `declared-stdio-only`（载体形态读数只进入能力读数指针）。两格 ∈ 八格矩阵，未构成第九格。
  - 矩阵判别不盲（测试内逆样本，随本绿跑覆盖）：把 `auto-undetermined` / `auto-supported-inadmissible` 格的期望通道翻成 `protocol` → `_matrix_offenders` 逐一检出（`test_selection_matrix_exhaustive` :387-395）。
- **「通道为 stdio 且 channel_reason 缺失」计数读数（期望 0）**：
  - 判别形态 = 测试模块的 `_silent_fallback_records`（`channel == "stdio"` 且 `channel_reason` 缺失或空串）。
  - 矩阵八格派生记录集（`_persisted_record` 逐格）：**count = 0**（期望 0）。
  - 既有派发日志目录 `.specify/agents/execution/logs/*.attempt`：通道承载记录数 = 0，其中 stdio 且理由缺失 **count = 0**（期望 0）。
  - 反盲逆样本：`tests/fixtures/channel/records/missing-channel-reason.json`（C-037 逆样本）→ **count = 1**（判别器非盲）。
  - 矩阵外形态计数（C-006 守卫）：矩阵派生记录 `_out_of_matrix_records` = 0。
- **结论**：C-038 八格逐格可判定且与 C-006 两步规则一致；零静默回退计数为 0、反盲样本检出 1（SC-004 选择层读数成立）。

## T061 — FR-034 冲突行与静默择一逆样本读数（SC-002）

- **Green-run（唯一入口）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_selection.py::test_channel_identity_conflict_is_named`
  - rc = `0`；pytest 摘要（逐字）：`1 passed in 6.28s`；failed-name 列表 0 entries。
- **冲突行读数（一对父子通道身份不一致记录：父 `channel=stdio` / 子 `channel=protocol`）**：
  - 冲突行（逐字）：`{"field": "channel", "paths": ["/logs/parent-seat.attempt", "/logs/child-seat.attempt"], "values": {"parent": "stdio", "child": "protocol"}}`
    - 点名冲突字段：`field=channel`；
    - 点名两侧记录路径：`/logs/parent-seat.attempt`（父）与 `/logs/child-seat.attempt`（子）；
    - 携带两侧取值：`parent=stdio`、`child=protocol`；
    - 行内无 `channel` / `chosen` / `selected_channel` 择一侧键（`silent_side_keys_present=False`）；
    - 两侧记录对象未被任一读数改写（`records_unrewritten=True`）。
  - 一致记录对对照：`consistent_pair_conflict_count=0`（不误报）。
- **静默择一逆样本转红读数**：以静默择一实现替换守卫（择子侧取值、不产冲突行）→ 选中侧 `silent_pick_chosen_side=stdio`、行数 `silent_pick_row_count=0`；按 T061 断言 `len(rows)==1` 复放 → **AssertionError: C-081: an inconsistent parent/child pair produced no conflict row**（红）。守卫侧同一输入行数 = 1，二者行为可区分。
- **派发面承载**：`skills/internal/run-agent/SKILL.md:132-136` 冲突处理段在位；机械文本断言三项均 True（点名冲突对象 / 两侧记录路径 / 禁止静默择一）。
- **结论**：FR-034 / C-081 承载成立（SC-002 冲突侧读数）。

## T062 — FR-035 重试证据保留与旧读数非当前读数（SC-002）

- **Green-run（唯一入口）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh "tests/contract/test_channel_selection.py::test_retry_uses_new_label_and_keeps_old_evidence"`
  - rc = `0`；pytest 摘要（逐字）：`1 passed in 6.30s`；failed-name 列表 0 entries。
- **读数（旧 label `retry-seat-a1` → 新 label `retry-seat-a2`；按测试同一操作序列在临时日志目录复放）**：
  - 新尝试落新路径：`new_path_differs_from_old=True`；旧尝试文件与旧探测记录仍在位（`old_attempt_present=True` / `old_probe_present=True`）。
  - 旧尝试 attempt 逐字节保留：sha256 前后均为 `eec5b1f42c6552d154cbbe705f59f94224b4efedcfafdced218b5887e89bc9a0`（`old_attempt_byte_identical=True`）。
  - 旧探测记录逐字节保留：sha256 前后均为 `afa7294be9cfacc5110df2500b5b96c18bbd6a4b82cade1e9c973666938ea938`（`old_probe_byte_identical=True`）。
  - 新 label 独立读取为当前结果：`current_reading(new_label)=('stdio', 'capability-unsupported')`。
  - 旧读数未被当作当前结果：`reading(old_label)=('protocol', 'capability-supported')`，`old_reading_not_current=True`；不存在的 label `retry-seat-a3` → `FileNotFoundError`（不回落旧读数）。
  - 两个 writer 无删除证据路径：`rm … .attempt|.channel-probe` 匹配数 —— `dispatch.sh` = 0、`stage-runner.sh` = 0。
- **结论**：FR-035 / C-082 承载成立（SC-002 重试侧读数）。

## T021 — A-11 驱动裁定

- **裁定**：analyze `A-11` 的「删除 `run-agent/SKILL.md` 七字段标识符」读法**不成立**，`A-11` 按误判处置（resolved-by-adjudication，非代码改动）。
- **理由**：`.specify/specs/104-agents-run/contracts/agents-run-dispatch.contract.md` **C-12** 明文要求派发步「MUST name all seven fields」（名字是契约），且其钉住测试 `tests/contract/test_agents_run_skill_wiring.py` 对 `skills/internal/run-agent/SKILL.md` 做 artifact-class 文本钉住；在同一变更里删除标识符会破坏 104 的既有钉住契约（跨特性契约冲突，属裁定而非纠正）。
  - 证据指针：C-12 正文 `agents-run-dispatch.contract.md:12-14`（「The dispatch step MUST name all seven fields … Their semantics MUST NOT appear as a copied table.」）；钉住测试 `test_agents_run_skill_wiring.py:29-37`（`SEVEN_FIELDS`）与 `:95-101`（`test_c12_downlink_names_the_seven_role_fields`）。
- **同时核对（SKILL.md 当前文本满足 C-12 与 One Source of Truth）**：
  - 名字在位：`skills/internal/run-agent/SKILL.md:182-186` 逐字列出七个字段名 `parent_identity` / `child_label` / `role_declaration` / `dispatch_duty` / `depth_position` / `authority_ref` / `return_channel`（`seven_fields_missing=[]`）。
  - 语义以 owner 页指针承载：同块引 `.specify/shared/definitions/superagent-definitions.md` § The super↔sub Protocol，并声明「never copied here」（`owner_section_cited=True` / `never_copied_sentence=True` / `missing_field_blocks=True`）。
  - 无复制表：该块为指针段落，表行计数 = 0（`copied_table_rows_in_block=0`）。
  - 钉住测试复跑：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_agents_run_skill_wiring.py` → rc = `0`，`17 passed in 6.28s`（C-12 钉住不破）。
- **附**：本裁定已由驱动写入线状态脊；此处只记录事实与指针。

## Red-run record — tests/contract/test_carrier_and_settlement.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T028（US4，blockedBy T005/T027/T059）。US4 的测试作者行 T027 在任务图中排在 US3 之后，而 US4 所钉的制品（owner 页通道节、两个写入端的六个通道附加字段、`plan.md` § Expected Artifact Set）已由 pkg1–pkg3 在作者行之前落位；为使 red-first 判据可如实复现，同一测试模块在 **BASELINE 的临时检出**（`git worktree add --detach … 1b1174e5f` + 拷入该模块）中运行——`BASELINE = 1b1174e5f` 是 `requirements.md` 首次落盘提交 `d0a5cc745` 的第一父提交（按 `requirements.md` § Success Criteria 的度量口径计算），该树恰好是「被断言的通道节、附加字段与 Action 表均不存在」的改前树。临时检出在红跑证据全量捕获后已移除（`git worktree remove --force` + `prune`）。
- **Date (UTC)**: 2026-12-09（T028 采集时点；基线检出 HEAD = `1b1174e5f`）
- **Red-first 原因判定**: 失败原因全部为**制品缺失**而非断言写错——2 条为通道节缺失（`AssertionError: artifact missing: the owner page carries no '## Communication Channel (通信通道)' section`）；1 条为同一缺失在读法断言处的表现（`assert 'completion sentinel literal' in ''`）；3 条为规格制品缺失（`AssertionError: artifact missing: .specify/specs/122-super-sub-channel/requirements.md has not landed in this tree, so BASELINE … cannot be resolved`）；1 条为写入端附加字段缺失（`AssertionError: assert {'capability_…','channel'…} <= {'attempt_id'…}`）。无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 7 行 = `red_run_failing_count=7`；测试集为 `tests/contract/test_carrier_and_settlement.py` 的 14 个计划测试函数中按预期红的 7 个；其余 7 个（C-013+C-045 / C-040 / C-046 / C-047 / C-048 / C-050 / C-052 的承载断言）钉的是改前即存在的既有对象（载体表、结算契约、引擎、既有记录与 stdio 单侧结算），在改前树与当前树均绿。

red_run_command=git worktree add --detach .specify/.tmp/pkg4/red-final/baseline-tree 1b1174e5fc33ef437a4692daba9cdf46609b8b76 && cp tests/contract/test_carrier_and_settlement.py .specify/.tmp/pkg4/red-final/baseline-tree/tests/contract/ && (cd .specify/.tmp/pkg4/red-final/baseline-tree && SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_carrier_and_settlement.py --names-out /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement-names.txt > /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement.txt 2>&1)
red_run_exit_code=1
red_run_failing_count=7
red_run_failing_names=tests/contract/test_carrier_and_settlement.py::test_additive_fields_ignored_by_engine,tests/contract/test_carrier_and_settlement.py::test_completion_path_identical_on_both_channels,tests/contract/test_carrier_and_settlement.py::test_conditional_revision_duty_preserved,tests/contract/test_carrier_and_settlement.py::test_existing_runners_still_judge,tests/contract/test_carrier_and_settlement.py::test_legacy_records_untouched,tests/contract/test_carrier_and_settlement.py::test_uplink_and_message_classes_identical,tests/contract/test_carrier_and_settlement.py::test_zero_second_mechanism_reconciliation
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_carrier_and_settlement.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
========================= 7 failed, 7 passed in 6.98s ==========================
# failed-name list written: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-carrier-and-settlement-names.txt (7 entries) passes=1
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。

## T033 — US4 全绿跑、引擎零新增读数与 SC-008 not-applicable 记录

- **Green-run（T029–T032 之后）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_carrier_and_settlement.py --names-out .specify/specs/122-super-sub-channel/test-evidence/t033-green.names.txt`
  - rc = `0`；pytest 摘要（逐字）：`14 passed in 6.91s`；failed-name 列表 0 entries。
  - 证据：`.specify/specs/122-super-sub-channel/test-evidence/t033-green.txt`（命令、runner 模式行、完整输出与退出码全量捕获；其后附引擎读数与 SC-008 计数）。
- **判定引擎动作集 / 退出码 / 违例种类读数（零新增；`python3 scripts/python/role-edge-check.py --help` 与模块常量）**：
  - 动作集（argparse `--action` choices）：`{report, query, settle}` —— 与本特性引入前同一集合，零新增动作。
  - 退出码：`0`（每个 attempt 均已判定，含正确导出的 `silent-end`）/ `1`（发现结算违例）/ `2`（`unknown` findings；不可读证据或缺失起点记录）—— 与引入前同义，零新增退出码。帮助面逐字含 `Exit codes: 0 judged clean …; 1 violations found; 2 unreadable or malformed input (settlement: unknown findings).`
  - 违例种类：边违例 **4** 种（`self-dispatch` / `dangling-parent` / `unbacked-role-claim` / `depth-inconsistent`）；结算违例 **3** 种（`settlement-unrecorded` / `settlement-out-of-set` / `settlement-unbacked`）—— 两个集合零新增。
  - 结算值域 **7** 值（`completed` / `failed` / `anomaly` / `cancelled` / `running` / `silent-end` / `unknown`）；载体清单 **4** 项（`c1-fork` / `c2-subprocess` / `c3-team-seat` / `c4-native`）—— 零新增。
  - 引擎 `sha256 = 7a65358e4061bb39666402512681bd095e69a9e9fcbd7d1c3bb9e352791e0aa7`，与 T001 冻结值逐字相等（C-048 的文件级判据）。
- **stdio 通道单侧结算读数（SC-005）**：同一夹具（C2 载体、`channel = stdio`、completed）一次结算得到 `verdict = completed`、`class = terminal`、所需正证据类型 `start` + `terminal`×2 + `claim`（`claim_mechanism = return-record`）、`consistent = true`、`violations = []`；与不带通道附加字段的改前双胞胎**逐值一致**（T031 的 `per-value identical … True`）。定义源唯一性：变更集内上行五要素与四类消息的第二份定义性正文文件计数 = **0**（T031 的 9 个扫描文件、`offenders=[]`）。跨通道比对与协议侧条件义务「未执行 + 理由」已如实记录于 `notes/two-channel-settlement.md`。
- **SC-008 记录（not-applicable + 副本计数）**：SC-008 的前件是「引入新回传载体」——本线**不引入**任何新回传载体（§ Carrier Evidence 行集仍为 C1…C6、判定引擎载体清单仍为上述 4 项，见 T029 / C-045 读数），前件不成立，故该条按 `not-applicable` 记录。按 repo scan 计数的读数（判别器 = 已提交契约测试模块的 `_carrier_copy_text` / `_settlement_copy_text`，例外集 (i)–(iv) 生效）：承载载体表或结算值表的定义性正文**除 owner 页外 = 0**（扫描 3518 个文件；`second carrier table files: []`、`second settlement copy files: []`；期望 0）。
- **SC-009 读数（迁移与兼容）**：既有/legacy 记录在 `BASELINE..HEAD` 的 diff 为空且仍可读、不推断通道；`Action = modify` 的既有记录文件交集计数 = 0；既有 runner（`stage-runner.sh` / `run-stage.sh` / `dispatch.sh`）与既有线的一次完成判定读数与变更前一致（见 `notes/legacy-and-runner.md`）。
- **结论**：SC-005（完成判定与结算语义同一 + 引擎契约读数零新增 + 第二份定义性正文计数 0）、SC-008（前件不成立按 `not-applicable` + 副本计数 0）、SC-009（迁移与兼容读数）在本行取得可复算读数；US4 契约测试 14 条全绿。

## T063 — FR-033 承载与验证：中途失效不得被推断为取消（C-040；SC-005）

- **产出路径（在位核对）**：
  - 断言：`tests/contract/test_carrier_and_settlement.py::test_disconnect_is_not_cancellation`（由 T027 写作）——两半断言：① `§ Termination` 的 `### Cancellation (取消)` 段逐字含 `dropped connection MUST NOT be inferred as cancellation`；② 行为读数：断连（起点记录在、主体已消失、无任何终止证据、无取消记录）判 `silent-end` 而非 `cancelled`，仅母方显式取消记录判 `cancelled`；通道附加字段双胞胎得到同一读数。
  - 引擎零改动读数：T029 落盘的 `scripts/python/role-edge-check.py` `sha256 = 7a65358e…0aa7`（与改前基线逐字相等）。
- **唯一入口验证（全绿）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh "tests/contract/test_carrier_and_settlement.py::test_disconnect_is_not_cancellation"`
  - rc = `0`；pytest 摘要（逐字）：`1 passed in 6.32s`；failed-name 列表 0 entries。
  - 证据：`.specify/specs/122-super-sub-channel/test-evidence/t063-disconnect.txt`（命令、完整输出与退出码；其后附同一夹具的直接读数）。
- **直接读数（同一夹具，`tests/fixtures/settlement/builders.py`）**：
  - `dropped-connection: verdict=silent-end detail=pid-gone claim=none evidence_kinds=['lack', 'lack', 'start']` —— 断连未被推断为取消，结算按既有契约从既有证据导出（起点记录 + 主体消失 + 无终止证据）。
  - `explicit-cancel: verdict=cancelled detail=cancellation-record claim=cancelled` —— 只有母方显式取消记录产生 `cancelled`。结算 `rc=0`。
- **通道维度未引入第二套判定**：引擎动作集 `{report, query, settle}`、退出码 `0/1/2`、违例种类（边 4 + 结算 3）与结算值域 7 值**零新增**（T033 读数，帮助面逐字 + 模块常量）；引擎文件字节与改前一致（T029）。通道附加字段双胞胎（`test_disconnect_is_not_cancellation` 的第二组断言）与不带附加字段的读数逐值相同。
- **结论**：FR-033 / C-040 的承载与验证成立——中途失效按既有结算契约从既有证据判定，断连不被推断为取消，通道维度没有引入第二套判定（SC-005 的 FR-033 侧读数）。

## Red-run record — tests/contract/test_channel_engineering.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T037（US5，blockedBy T034/T035/T036/T059）。US5 的测试作者行 T034–T036 在任务图中排在 US1–US4 之后，而本模块钉住的部分对象（通道节、探测脚本、附加字段、既有零改动面）已由 pkg1–pkg4 在作者行之前落位；为使 red-first 判据可如实复现，同一测试模块在 **BASELINE 的临时检出**（`git worktree add --detach … 1b1174e5f` + 拷入该模块）中运行——`BASELINE = 1b1174e5f` 是 `requirements.md` 首次落盘提交 `d0a5cc745` 的第一父提交（按 `requirements.md` § Success Criteria 的度量口径计算），该树恰好是「被断言的全部本特性制品均不存在」的改前树。临时检出在红跑证据全量捕获后已移除（`git worktree remove --force` + `prune`）。
- **Date (UTC)**: 2026-12-09（T037 采集时点；基线检出 HEAD = `1b1174e5f`）
- **Red-first 原因判定**: 失败原因全部为**制品缺失**而非断言写错——4 条为 `AssertionError: artifact missing: .specify/specs/122-super-sub-channel/requirements.md has not landed in this tree, so BASELINE … cannot be resolved`；3 条为 `AssertionError: artifact missing: .specify/specs/122-super-sub-channel/requirements.md`；2 条为 `AssertionError: artifact missing: scripts/python/channel-probe.py`；各 1 条为 `verification.md` / `research.md` / `plan.md` / `notes/pre-change-measurements.md` / `notes/baseline-mirror-check.txt` 的具名缺件断言；另 1 条为派发面缺失的具名断言（`skills/internal/run-agent/SKILL.md no longer documents the per-entry probe record name`——该段落由本特性 T016/T021 写入，改前树不存在）。无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 15 行 = `red_run_failing_count=15`；测试集为 `tests/contract/test_channel_engineering.py` 的全部 15 个计划测试函数（C-055…C-067、C-069、C-070 的承载断言）。

red_run_command=git worktree add --detach .specify/.tmp/pkg5/red/baseline-tree 1b1174e5fc33ef437a4692daba9cdf46609b8b76 && cp tests/contract/test_channel_engineering.py .specify/.tmp/pkg5/red/baseline-tree/tests/contract/ && (cd .specify/.tmp/pkg5/red/baseline-tree && SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_engineering.py --names-out /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering-names.txt > /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering.txt 2>&1)
red_run_exit_code=1
red_run_failing_count=15
red_run_failing_names=tests/contract/test_channel_engineering.py::test_confirmation_gate_scan_adds_no_hits,tests/contract/test_channel_engineering.py::test_delivery_form_within_prompt_script_doc,tests/contract/test_channel_engineering.py::test_existing_judgement_discipline_unchanged,tests/contract/test_channel_engineering.py::test_grounded_naming,tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched,tests/contract/test_channel_engineering.py::test_mirror_consistency,tests/contract/test_channel_engineering.py::test_no_adaptation_promise,tests/contract/test_channel_engineering.py::test_no_new_directory,tests/contract/test_channel_engineering.py::test_no_second_runner,tests/contract/test_channel_engineering.py::test_one_file_per_entry,tests/contract/test_channel_engineering.py::test_red_first_via_runner,tests/contract/test_channel_engineering.py::test_script_interface_contract,tests/contract/test_channel_engineering.py::test_two_hats_framework_source,tests/contract/test_channel_engineering.py::test_two_writers_distinct_paths,tests/contract/test_channel_engineering.py::test_zero_new_machinery_audit
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_channel_engineering.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================== 15 failed in 6.70s ==============================
# failed-name list written: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-engineering-names.txt (15 entries) passes=1
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。

## Red-run record — tests/integration/test_channel_fresh_init.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T037（US5，blockedBy T034/T035/T036/T059）。与上一条同批：在 BASELINE 临时检出中运行（通道节由 T008 才落地，改前树的框架源没有 `## Communication Channel (通信通道)`），red-first 的判据由此可如实复现。临时检出已移除。
- **Date (UTC)**: 2026-12-09（T037 采集时点；基线检出 HEAD = `1b1174e5f`）
- **Red-first 原因判定**: 失败原因为**制品缺失**——1 条 `AssertionError: artifact missing: the framework source shared/definitions/superagent-definitions.md carries no '## Communication Channel (通信通道)'`；无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 1 行 = `red_run_failing_count=1`；测试集为 `tests/integration/test_channel_fresh_init.py` 的全部 1 个计划测试函数。

red_run_command=git worktree add --detach .specify/.tmp/pkg5/red/baseline-tree 1b1174e5fc33ef437a4692daba9cdf46609b8b76 && mkdir -p .specify/.tmp/pkg5/red/baseline-tree/tests/integration && cp tests/integration/test_channel_fresh_init.py .specify/.tmp/pkg5/red/baseline-tree/tests/integration/ && (cd .specify/.tmp/pkg5/red/baseline-tree && SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_channel_fresh_init.py --names-out /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init-names.txt > /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init.txt 2>&1)
red_run_exit_code=1
red_run_failing_count=1
red_run_failing_names=tests/integration/test_channel_fresh_init.py::test_fresh_init_carries_the_channel_section
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/integration/test_channel_fresh_init.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================== 1 failed in 6.21s ===============================
# failed-name list written: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-channel-fresh-init-names.txt (1 entries) passes=1
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。

## Red-run record — tests/contract/test_research_artifact.py

> 门行逐字引用（GATE-5；`tasks.md` § Completion Gate）：
> - GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.

- **Context**: T037（US5，blockedBy T034/T035/T036/T059）。与上两条同批：`research.md` 是 plan 阶段产物，在本特性的改前树（BASELINE）中不存在；在 BASELINE 临时检出中运行本模块，red-first 的判据由此可如实复现。临时检出已移除。
- **Date (UTC)**: 2026-12-09（T037 采集时点；基线检出 HEAD = `1b1174e5f`）
- **Red-first 原因判定**: 失败原因全部为**制品缺失**而非断言写错——8 条为 `AssertionError: artifact missing: .specify/specs/122-super-sub-channel/research.md`；1 条为 `AssertionError: artifact missing: .specify/specs/122-super-sub-channel/requirements.md`（问题清单提取在该树不可解析）。无收集错误、无 import 错误。
- **失败名与计数一致性**: 名单文件 9 行 = `red_run_failing_count=9`；测试集为 `tests/contract/test_research_artifact.py` 的全部 9 个计划测试函数（C-071…C-079 的承载断言）。

red_run_command=git worktree add --detach .specify/.tmp/pkg5/red/baseline-tree 1b1174e5fc33ef437a4692daba9cdf46609b8b76 && cp tests/contract/test_research_artifact.py .specify/.tmp/pkg5/red/baseline-tree/tests/contract/ && (cd .specify/.tmp/pkg5/red/baseline-tree && SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_research_artifact.py --names-out /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact-names.txt > /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact.txt 2>&1)
red_run_exit_code=1
red_run_failing_count=9
red_run_failing_names=tests/contract/test_research_artifact.py::test_conflicts_recorded_verbatim,tests/contract/test_research_artifact.py::test_every_external_fact_has_triple,tests/contract/test_research_artifact.py::test_every_gap_has_disposition,tests/contract/test_research_artifact.py::test_form_boundary_explained,tests/contract/test_research_artifact.py::test_no_adaptation_promise,tests/contract/test_research_artifact.py::test_protocol_dimension_coverage,tests/contract/test_research_artifact.py::test_qodercli_reading_and_probe_method,tests/contract/test_research_artifact.py::test_representability_section_present,tests/contract/test_research_artifact.py::test_seven_questions_covered
red_run_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact.txt

**真实红输出（runner 与 pytest 摘要，逐字）**：

```
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_research_artifact.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================== 9 failed in 6.25s ===============================
# failed-name list written: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel/.specify/specs/122-super-sub-channel/test-evidence/red-us5-research-artifact-names.txt (9 entries) passes=1
```

**退出码**: `1`（pytest 的失败退出码；非运行错误、非收集错误）。

## T046 — US5 全绿跑与四项读数（SC-007、SC-010、SC-011、SC-013）

- **Green-run（T034–T037 与 T038–T045 之后）**：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_engineering.py tests/integration/test_channel_fresh_init.py tests/contract/test_research_artifact.py --names-out .specify/specs/122-super-sub-channel/test-evidence/t046-green.names.txt`
  - rc = `0`；pytest 摘要（逐字）：`25 passed in 7.96s`（15 + 1 + 9 = 三个模块的全部计划测试函数）；failed-name 列表 0 entries。
  - 证据：`.specify/specs/122-super-sub-channel/test-evidence/t046-green.txt`（命令、runner 模式行、完整输出与退出码全量捕获）。

- **结构审计计数（SC-007；FR-021 的「零新增机制」封闭成员集，成员集运行期从 owner 句读回）**：
  - 变更集文件总数 = **156**；审计范围 = **18**（框架源 8 + 运行时镜像 8 + 注册表 2）；非计数类 = 138（tests 20 / spec 94 / session 12 / feedback 6 / exec-quant 6）。
  - 逐成员引入文件计数：常驻服务 **0** / 守护进程 **0** / 调度器 **0** / 第二 registry **0** / 第二状态面 **0** / 集成队列 **0** / 第二 ownership 模型 **0** / 第二渲染器 **0**。
  - 种植逆样本（真实树）：带监听循环的脚本落入审计范围 → 常驻服务与调度器计数转 1（断言转红）；移除后恢复全 0、无残留。
  - 读数与映射表：`notes/zero-new-machinery-audit.md`。

- **镜像一致性读数（SC-010；判据 = 无新增漂移）**：
  - `python3 scripts/python/sync-mirrors.py --check` → rc = **0**；7 组 pair 全部 `ok`（`templates/` 23、`skills/external/` 475、`skills/internal/` 140、`agents/` 20、`scripts/` 139、`shared/` 138，均 byte-identical）；失败对集合 = **∅**，与 `notes/baseline-mirror-check.txt` 的基线 ∅ 逐对相同。
  - 变更集内 8 个运行时副本全部归入 ①+②（源同变更集改动 ∧ HEAD 逐字节相等），无第三类；逐副本分类表见 `notes/two-hats-and-governance.md` § T042 §1。
  - 新运行时目录 = 0，新顶层目录 = 0（目录治理读数同见该文件 §T042 §2）。

- **逐脚本接口读数（SC-011）**：

| 脚本 | `--help` | `--version` | 未声明选项 | 无写入 |
|---|---|---|---|---|
| `scripts/python/channel-probe.py` | rc=0 | rc=0（`channel-probe.py 0.0.22`） | rc=2 | 空 cwd 保持空；仓库工作树 delta 为空 |
| `skills/internal/create-team/scripts/dispatch.sh` | rc=0 | rc=0（`dispatch.sh 0.0.22`） | rc=2 | 同上 |
| `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | rc=0 | rc=0（`stage-runner.sh 0.0.22`） | rc=2 | 同上 |

  完整命令与逐项读数：`notes/script-interface-readings.md`；契约复证：`test_channel_engineering.py::test_script_interface_contract` 经唯一入口全绿。

- **调研问题逐条对照（SC-013；`research.md` 为只读消费面）**：

| 规格 § 调研问题 | research.md 承接节 | 对照读数 |
|---|---|---|
| 1. A2A 与 ACP 的八维事实 | `Q1`（Q1.a A2A / Q1.b ACP-Zed / Q1.c ACP-IBM 消歧） | 两协议节各含八维小标题（传输层、消息模型、能力发现、任务生命周期、流式与取消、鉴权、与 MCP 的关系、成熟度与治理）；`test_protocol_dimension_coverage` 绿 |
| 2. 可表示性与缺口 | `Q2`（Q2.a / Q2.b 表 + Q2.c 结论） | 表按路径引用 owner 页五类对象、不复制成员集；每缺口有三向处置读数；`test_representability_section_present` / `test_every_gap_has_disposition` 绿 |
| 3. qodercli 协议面、探测方法与回退判据 | `Q3`（Q3.a–d）+ `§ 本机实测` | 实测读数（1.1.108、`--acp`、ACP 合取标记命中、A2A 零命中、三次 sha256 相同）与四阶探测方法逐项在位；方法结果词汇 ⊆ C-024 阶梯；`test_qodercli_reading_and_probe_method` 绿 |
| 4. 其它宿主 CLI（只记事实） | `Q4` | 五个 CLI 事实记录在位；无适配承诺句式（承诺句 = 0）；`test_no_adaptation_promise` 绿 |
| 5. 零新增机制约束如何满足 | `Q5` | 按指针抵达 FR-021（经 `contracts/engineering-discipline.contract.md` C-055/C-056），零副作用与不占端口两条硬边界在位，未满足形态按具名回退处理；Q5 不内联完整成员集或计数；`test_form_boundary_explained` 绿 |
| 6. 若构成新载体的 owner 页修订与引擎测试同步 | `Q6` | 六行修订判定表在位（本特性裁定不引入新回传载体）；条件修订义务保留；`test_seven_questions_covered` 绿 |
| 7. 三元组采集与冲突记录 | `Q7` + `§ 冲突` + `§ 来源清单` | 每条外部事实行三元组齐备（无法取得日期处写「来源未标注日期」）；11 条冲突双侧原文与逐侧 URL 登记在案；`test_every_external_fact_has_triple` / `test_conflicts_recorded_verbatim` 绿 |

- **SC 支撑读数归属**：本行记录 SC-007（零新增机制）、SC-010（两顶帽子 + 镜像一致）、SC-011（脚本接口）、SC-013（调研承接与三元组）的支撑读数；SC 矩阵的逐条 status 与证据指针由 T052 成文认领，本行不重复声明。

## T051 — 全量测试唯一入口读数（测试预算裁定 + 定向集读数；SC-012 运行入口侧）

- **全量（第二次全量）槽位的裁定**：owner `skills/external/sdd-loop-driver/references/stage-prompts.md` § implement block 禁止 implement 内的第二次全量；同一文件 § closure block 把 closure 全量槽位放在 review 之后、合并之前（`bash scripts/bash/run-tests.sh --full --names-out <spec-dir>/final-failed.txt`，随后与 `baseline-failed.txt` 做名字级 `comm -13`）。本收口包按派发指令**不消费**该槽位，故本行的全量读数 deferred（见 `deferred_tasks`），本行在 `tasks.md` 的 sigil 据此为 `[~]`。
- **冻结基线身份**：`baseline-failed.txt`，237 names，2026-12-09T11:59:20Z–12:01:09Z，`tier=full`，sha256 `7479ba92646ea9866142cada64caf3b80b403c41109944d6822c5839cd39580b`（`notes/pre-change-measurements.md` § (g)）。
- **定向集读数（本行实跑的中间验证；不冒充全量判据）**：命令与完整捕获 `test-evidence/pkg6-targeted-green.txt`：
  - command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_communication_channel.py tests/contract/test_channel_probe.py tests/contract/test_channel_selection.py tests/contract/test_carrier_and_settlement.py tests/contract/test_channel_engineering.py tests/contract/test_research_artifact.py tests/integration/test_channel_fresh_init.py --names-out .specify/specs/122-super-sub-channel/test-evidence/pkg6-targeted.names.txt`
  - rc = `0`；parallel pass `78 passed`；serial pass `1 passed`；合计 **79/79**；failed-name list **0 entries**。
- **名字级比较（定向集内）**：`comm -13 baseline-failed.txt pkg6-targeted.names.txt` → **空输出**（定向集内零新增失败）。
- **未执行项与理由**：全量（`tier=full`）的零新增失败判定不在本包执行——归驱动 closure 槽位（review 后、合并前）。本行不以缩小选择、跳过、flaky 声明或重试至绿冒充该判定。

## T052 — 交付面在位核验与 verification.md 成文

### 交付面在位核验（plan.md § Expected Artifact Set，32 项逐项 `test -e`）

- 读数：**32/32 present，missing_count=0**；逐项清单与 `present` 读数见 `test-evidence/t052-artifact-surface.txt`（本行不复制 plan 的成员表）。
- 交付面成员 `verification.md` 由本行产出；red-run record 块（T007 / T013 / T020 / T028 / T037 写入的 7 个块）**原样保留**——本行只追加，未覆写或改写任何块。

### requirements.md 的 FR/SC 语义未被本特性改写

- `git diff --stat 15beae857..HEAD -- .specify/specs/122-super-sub-channel/requirements.md` → **空输出**（implement 区间零改动；requirements 的全部修订都发生在 implement 基线之前）。
- 计数读数：FR **35** / SC **13**（requirements.md 声明值不变）。

### GATE-5 复扫（red-run record 完整性）

- (A) block scan（awk 门行）→ **rc=0**；(B) `red_run_exit_code` 7 = 非零 7；(C) `red_run_failing_count` 7 = 正整 7；(D) 7 个 `red_run_evidence_path` 全部 `test -s` 通过；(E) `red_run_command` 7 = 非空 7。
- 7 个块分别为 `tests/contract/test_communication_channel.py`、`tests/contract/test_channel_probe.py`、`tests/contract/test_channel_selection.py`、`tests/contract/test_carrier_and_settlement.py`、`tests/contract/test_channel_engineering.py`、`tests/integration/test_channel_fresh_init.py`、`tests/contract/test_research_artifact.py`（标签与各自红跑测试集一一对应）。

### SC 矩阵（SC-001…SC-013）

SC-001_status=pass
SC-001_value=defining_body_count=1（scan_scope_files=951；唯一命中 `shared/definitions/superagent-definitions.md` 通道节）；种植第二份定义正文时 `test_single_defining_body` 转红、移除后转绿
SC-001_note=final path；证据：T011 读数（本文件 § T011）、`test-evidence/t053-channel-owner-green.txt`、`tests/contract/test_communication_channel.py::test_single_defining_body`

SC-002_status=pass
SC-002_value=通道身份/选择理由/能力读数指针三字段在夹具记录上非空可解析；通道身份冲突产出具名冲突行（行数=1）且静默择一逆样本转红；重试以新 label 为新尝试、旧尝试证据保留、当前结果只引用新 label
SC-002_note=final path；证据：本文件 § T061 / § T062、`test-evidence/t055-channel-selection-green.txt`（`test_channel_identity_conflict_is_named` 承载 C-081、`test_retry_uses_new_label_and_keeps_old_evidence` 承载 C-082）

SC-003_status=pass
SC-003_value=同一 CLI（qodercli 1.1.108）连续 3 次探测，stdout 逐字节相同（sha256 `23574a85…`）、rc 均 0；探测前后工作树读数 delta 为空；零副作用成员 ①–⑤ 由契约测试逐项断言；未触发 `surface-timeout`
SC-003_note=final path；证据：`test-evidence/smoke-channel-probe-compare.txt`、`test-evidence/qs-probe-qodercli-{1,2,3}.json`、本文件 § T018、`tests/contract/test_channel_probe.py::test_three_runs_byte_identical` / `::test_zero_side_effect_and_no_process` / `::test_no_cache_no_registry`

SC-004_status=pass
SC-004_value=C-038 八格矩阵（4 读数格 × 2 派发声明）逐格通道与 `channel_reason` 一致且非空；「stdio 且理由缺失」记录计数=0；「支持但载体形态不可采纳」维两格理由按 SC-004 规则；两个逆样本格（`auto` + `undetermined`、`auto` + 支持但不可采纳）翻为 `protocol` 后均被检出
SC-004_note=final path；证据：`test-evidence/t055-channel-selection-green.txt`、本文件 § T026、`tests/contract/test_channel_selection.py::test_selection_matrix_exhaustive` / `::test_no_silent_fallback`

SC-005_status=pass
SC-005_value=同一夹具在 stdio 通道结算：`completed` / `terminal` / 正证据类型与变更前逐值一致；判定引擎 `--help` 动作集 `{report,query,settle}`、退出码 `{0,1,2}`、违例种类集合零新增；变更集内上行五要素与四类消息的第二份定义性正文文件计数=0；跨通道逐值比对未执行（协议通道本线不实现，不冒充）并已如实记录
SC-005_note=final path；证据：`notes/two-channel-settlement.md`、`test-evidence/t056-carrier-and-settlement-green.txt`、本文件 § T033 / § T063

SC-006_status=pass
SC-006_value=FR-015 封闭成员集 7 项逐成员规范化正文在 BASELINE 与 HEAD 之间差异为空（成员 ⑦ 扫描器字节相等；成员 ② 写入方纯附加、删除行数 0）
SC-006_note=final path；证据：`notes/judgement-discipline-diff.md`、`tests/contract/test_channel_engineering.py::test_existing_judgement_discipline_unchanged`

SC-007_status=pass
SC-007_value=全量变更集 190 文件，审计范围 18 文件；FR-021 的 8 个成员逐成员引入文件计数全为 0；真实树种植监听循环脚本后「常驻服务」「调度器」计数转 1（审计转红），移除后恢复全 0、无残留
SC-007_note=final path；证据：`notes/zero-new-machinery-audit.md`、本文件 § T057、`test-evidence/t057-engineering-discipline-green.txt`

SC-008_status=pass
SC-008_value=未引入新回传载体（裁定）；载体表与结算副本的定义性正文在 owner 页外计数=0；判定引擎契约测试全绿且引擎字节固定
SC-008_note=supporting path；证据：`test-evidence/t056-carrier-and-settlement-green.txt`、`tests/contract/test_carrier_and_settlement.py::test_no_new_carrier_or_settlement_copy`

SC-009_status=pass
SC-009_value=既有 runner 与既有线的一次完成判定读数与变更前一致；既有记录与 legacy 记录文件在 BASELINE..HEAD 的 git diff 为空；Expected Artifact Set 中 Action=modify 的既有记录文件计数=0
SC-009_note=supporting path；证据：`notes/zero-change-diff.md`、`tests/contract/test_carrier_and_settlement.py::test_legacy_records_untouched` / `::test_existing_runners_still_judge`

SC-010_status=pass
SC-010_value=变更集内 8 个 `.specify/` 运行时副本全部归入 ①+②（无第三类）；`sync-mirrors.py --check` 失败对集合 ∅ = 基线 ∅（零 NEW drift）；plan § Mirror Obligations 8 对逐对 `diff -q` exit 0
SC-010_note=supporting path；证据：`notes/two-hats-and-governance.md` § T042 / § T048、`test-evidence/t048-mirror-closure.txt`

SC-011_status=pass
SC-011_value=三个功能性脚本 × 三项读数全部成立：`channel-probe.py`（help 0 / version 0 / bogus 2）、`dispatch.sh`（0 / 0 / 2）、`stage-runner.sh`（0 / 0 / 2）；空 cwd 下无脚本自身写入
SC-011_note=supporting path；证据：`notes/script-interface-readings.md`、`test-evidence/t057-recompute.txt`、`tests/contract/test_channel_engineering.py::test_script_interface_contract`

SC-012_status=pass
SC-012_value=七个测试模块均红先行（7 个 Red-run record 块，GATE-5 全过）且实现后全绿（79/79）；全部测试运行经唯一入口 `scripts/bash/run-tests.sh`，命令与全量输出已捕获；全量（tier=full）的零新增失败判定归驱动 closure 槽位（GATE-1/DoD-5），不属本 SC 判据
SC-012_note=supporting path；证据：`test-evidence/pkg6-targeted-green.txt`、7 个 red-run 块与 `test-evidence/red-*.txt`

SC-013_status=pass
SC-013_value=research.md 七条调研问题逐条对应；每条外部事实带 URL / 发布或更新日期 / 访问日期三元组（无法取得日期处写「来源未标注日期」）；11 条来源冲突双侧原文与逐侧 URL 登记；承诺句式逆样本转红（承诺句=0）
SC-013_note=supporting path；证据：`test-evidence/t058-research-green.txt`、本文件 § T046 调研对照表、`tests/contract/test_research_artifact.py`

### Joint acceptance（Runtime Stack in-scope 行）

RS-007_joint_acceptance=pass — 全仓定义性正文计数为 1（scan_scope_files=951）且其余位置为路径引用；通道身份与选择理由字段非空可解析（SC-001、SC-002；证据同 SC-001 / SC-002 行）
RS-008_joint_acceptance=pass — 同一 CLI 与同一输入连续 3 次探测输出与退出码逐字节相同，探测前后 `git status --porcelain` delta 为空（SC-003；证据同 SC-003 行）
RS-009_joint_acceptance=pass — 能力夹具矩阵逐格通道与理由一致且非空，「stdio 且理由缺失」计数=0（SC-004；证据同 SC-004 行）
RS-010_joint_acceptance=pass — 结构审计 8 成员全 0（SC-007）、镜像一致性无新增漂移（SC-010）、逐脚本接口读数成立（SC-011）、两条通道下派发载荷注入字面量同样在场（`test_injections_present_on_both_channels` 绿）

### DoD 状态

| DoD | 状态 | 读数 / 证据 |
|-----|------|-------------|
| DoD-1 | pass | 全部任务行 `[X]`，仅 T051 为 `[~]`（deferral 理由见下）；零 `[ ]` / `[>]` 行（closure checker `tasks.open=0 / in_progress=0`） |
| DoD-2 | pass | 32/32 制品在位（`test-evidence/t052-artifact-surface.txt`），本文件逐条给出 SC 证据 |
| DoD-3 | pass | 82 条款各被恰一条 `[green:]` 行认领；`validate-tasks.py` 0 error / 0 warning；`account-clause-coverage.py` claimed 82 / status ok |
| DoD-4 | pass | 7 个测试模块经唯一入口全绿（79/79；`test-evidence/pkg6-targeted-green.txt`） |
| DoD-5 | pending（驱动 closure 槽位） | 全量名字级零新增失败比较归驱动 closure block（review 后、合并前）：`final-failed.txt` vs `baseline-failed.txt` 的 `comm -13`；本包禁止第二次全量 |
| DoD-6 | pass | 镜像零 NEW drift + 8 对 `diff -q` exit 0（`notes/two-hats-and-governance.md` § T048） |
| DoD-7 | pass | 本文件 SC 矩阵 + `notes/quickstart-run.md` 四场景真实运行记录 |
| DoD-8 | pass | 文件级零改动对象 sha256 与基线逐项相等、owner 页两段落字节读数逐项相等（`notes/zero-change-diff.md`）；确认门扫描命中数不增（0/0/0/0/2，total 30；`test-evidence/t057-recompute.txt`） |

### Deferred tasks

deferred_tasks=T051
deferred_reason_summary=T051 的全量（tier=full）名字级失败比较被测试预算移入驱动 closure 槽位（review 后、合并前）；本包禁止第二次全量，定向集读数与基线身份已记录于本文件 § T051。

## T053 — 契约绿点收口 · channel-owner（C-001…C-019、C-080）

- **运行读数**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_communication_channel.py tests/contract/test_channel_probe.py tests/contract/test_channel_selection.py tests/contract/test_carrier_and_settlement.py` → rc=0；parallel `53 passed` + serial `1 passed` = **54/54**（`test-evidence/t053-channel-owner-green.txt`，failed-name 0 entries）。
- **守卫义务逐条核对**：
  - 定义性正文计数为 1（扫描范围按 C-001 声明，`.specify/specs/**` 显式排除）：T011 读数 `defining_body_count=1`；`test_single_defining_body` 绿。
  - C-038 矩阵逆样本转红（含「`auto` + 支持但载体形态不可采纳」格期望通道改为 `protocol` 时转红）：`test_selection_matrix_exhaustive` 的两处逆样本断言绿（测试内种子）。
  - C-006 守卫两种形态：矩阵内合法「`stdio` + `supported` + `declared-stdio-only`」不判红；矩阵外形态逆样本 `tests/fixtures/channel/records/out-of-matrix-stdio-supported.json`（`expected_guard_verdict=red`）被检出；落盘记录与矩阵产出的矩阵外形态计数=0。
  - C-080 载体形态不可采纳逆样本：`test_supported_requires_admissible_carrier` 绿——读数为 `unsupported` + `transport-conflicts-completion-path`；声明事实、CLI 改名均不能把它提升为 `supported`；owner 页表二 `supported` 行唯一（`local-socket-protocol`）。
  - § Carrier Evidence 与 § Termination 段落字节 diff 为空：`test_carrier_evidence_table_unchanged` / `test_termination_section_unchanged` 绿（段落 sha256 与实现前基线相等，见 `notes/zero-change-diff.md`）。
  - owner 页既有守卫不破、框架源与运行时镜像逐字节相同：`test_owner_page_existing_guards_unbroken` 绿；镜像读数见 § T048。
- **认领**：C-001…C-019、C-080（绿点收口）。

## T054 — 契约绿点收口 · capability-probe（C-020…C-034）

- **运行读数**：`... run-tests.sh tests/contract/test_channel_probe.py tests/contract/test_channel_selection.py` → rc=0；`29 passed` + serial `1 passed` = **30/30**（`test-evidence/t054-capability-probe-green.txt`）。
- **守卫义务逐条核对**：同一 CLI 与输入连续 3 次探测输出与退出码逐字节相同（`test_three_runs_byte_identical` 绿 + § T051 的 smoke 比较）；探测前后工作树读数不变（`test_zero_side_effect_and_no_process` 绿；§ T018 读数）；单条标记逆样本读为 `no-protocol-surface-declared`（`test_marker_sets_are_conjunctive` 绿）；副作用逆样本以 `undetermined` / `surface-unreadable` 收场（`test_timeout_and_unreadable_are_distinct` 绿）；`scripts/python/execution-config.py` 字节 diff 为空（`test_capability_matrix_untouched` 绿 + `notes/zero-change-diff.md`）；五族表段落与既有逐族字面量断言零改动（`test_five_family_table_unchanged` 绿）。
- **认领**：C-020…C-034。

## T055 — 契约绿点收口 · channel-selection（C-035…C-044、C-081…C-082）

- **运行读数**：`... run-tests.sh tests/contract/test_channel_selection.py tests/contract/test_carrier_and_settlement.py` → rc=0；**27 passed**（`test-evidence/t055-channel-selection-green.txt`）。
- **守卫义务逐条核对**：C-038 完整夹具矩阵逐格通道与 `channel_reason` 一致（「支持但载体形态不可采纳」维两格理由按 SC-004：`auto` 格点载体形态理由、`stdio-only` 格=`declared-stdio-only`）；两个逆样本（`auto` + `undetermined`、`auto` + 支持但不可采纳）分别改为 `protocol` 后均被检出（测试内种子）；「stdio 且理由缺失」计数=0（`test_no_silent_fallback` 绿）；同一夹具 stdio 通道结算读数与变更前逐值一致（`notes/two-channel-settlement.md`）；两条通道下派发载荷既有注入字面量同样在场（`test_injections_present_on_both_channels` 绿）；通道身份冲突产出具名冲突行且静默择一逆样本转红（`test_channel_identity_conflict_is_named` 绿，C-081）；重试以新 label 为新尝试、旧尝试证据保留（`test_retry_uses_new_label_and_keeps_old_evidence` 绿，C-082）。
- **认领**：C-035…C-044、C-081、C-082。

## T056 — 契约绿点收口 · carrier-and-settlement（C-045…C-054）

- **运行读数**：`... run-tests.sh tests/contract/test_carrier_and_settlement.py` → rc=0；**14 passed**（`test-evidence/t056-carrier-and-settlement-green.txt`）。
- **守卫义务逐条核对**：三个零改动对象（`role-edge-check.py` / `test_role_edge_engine.py` / `execution-config.py`）字节 diff 为空且基线在实现前采集（`test_engine_action_set_unchanged` 字节钉 + `notes/pre-change-measurements.md` § (b) / `notes/zero-change-diff.md` § (b)）；附加字段加/不加的引擎结算读数逐值一致且逆样本转红（`test_additive_fields_ignored_by_engine` / `test_settlement_readings_identical_on_both_channels` 绿）；载体表与结算值表在 owner 页外计数为 0（`test_no_second_carrier_or_settlement_copy` 绿）；既有记录文件 `git diff` 为空（`test_legacy_records_untouched` 绿）；既有 runner 一次完成判定读数变更前后一致（`test_existing_runners_still_judge` 绿）。
- **认领**：C-045…C-054。

## T057 — 契约绿点收口 · engineering-discipline（C-055…C-070）

- **运行读数**：`... run-tests.sh tests/contract/test_channel_engineering.py tests/contract/test_carrier_and_settlement.py` → rc=0；**29 passed**（`test-evidence/t057-engineering-discipline-green.txt`）。
- **全量变更集结构审计复算（FR-021 封闭成员集，按指针读回）**：变更集文件总数 **190**，审计范围 **18**（框架源 8 + 运行时镜像 8 + 注册表 2）；8 个成员逐成员引入文件计数**全为 0**；真实树种植 `shared/definitions/planted-listener-drill-t057.sh`（监听循环）后「常驻服务」「调度器」计数转 1（转红），移除后恢复全 0、`git status` 无残留。复算函数即 `tests/contract/test_channel_engineering.py::_mechanism_counts`（不另立成员集）。
- **C-055 ③ 对照表复算**：FR-021 的 8 个成员逐成员映射（调度器→`scheduler`、第二 registry→`registry`、第二状态面→`persistence root`、集成队列→`queue`、第二渲染器→`second renderer`；常驻服务 / 守护进程 / 第二 ownership 模型→「无对应」）不变；两词表未给出相反判定，owner 页通道节的具名差异记录槽在位（`notes/zero-new-machinery-audit.md` § 4）。
- **其余读数**（`test-evidence/t057-recompute.txt`）：三脚本接口三项读数全部成立（help/version rc=0，未声明选项 rc=2，空 cwd 无脚本自身写入）；镜像一致性 `--check` rc=0（无新增漂移）；instructions 预算契约测试 `tests/contract/test_instructions_budget_superagent_section.py` **5 passed**；五个被触及声明文件的确认门扫描命中数 0/0/0/0/2（total 30）与 T001 基线逐项相同（不增）；红/绿读数经唯一入口采集并落 `test-evidence/`。
- **认领**：C-055…C-070。

## T058 — 契约绿点收口 · research（C-071…C-079）

- **运行读数**：`... run-tests.sh tests/contract/test_research_artifact.py` → rc=0；**9 passed**（`test-evidence/t058-research-green.txt`）。
- **守卫义务逐条核对**：七条调研问题逐条对应（`test_seven_questions_covered` 绿）；三元组齐备性是结构检查且不判断事实真伪（`test_every_external_fact_has_triple` 绿）；`research.md` 不出现下行七字段/上行五要素/四类消息/结算七值或载体证据表的定义性正文（模块的引用形态断言绿，`test_representability_section_present` / `test_form_boundary_explained`）；探测方法与 `contracts/capability-probe.contract.md` 的阶梯一致（`test_qodercli_reading_and_probe_method` 绿；不一致时以 owner 页与探测契约为准）；承诺句式逆样本转红（`test_no_adaptation_promise` 绿，承诺句=0；另见 `notes/no-adaptation-promise.md`）。
- **认领**：C-071…C-079。

## Smoke record（恰一条）

smoke_command=python3 scripts/python/channel-probe.py --cli qodercli
smoke_exit_code=0
smoke_evidence_path=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe.json
smoke_comparison=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe-compare.txt

smoke 命令覆盖本特性的主流程（派发前能力探测：解析 qodercli → 静态标记扫描 → 机器可解析读数），是一次端到端命令而非整个套件；`smoke_comparison` 是同日三次运行的逐字节比较记录。

## Evidence records

sample_id=SC-001
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t053-channel-owner-green.txt
evidence_sha256=c4eabc9afa14cc8a85b60e83158532c7bd2fc875a76aabc89e6e8a1d54ea57b5
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t055-channel-selection-green.txt
evidence_sha256=9373903ea37c4efdee29eb73cb2681df97d5a6accb8d2a024cbdb2fe197634be
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe-compare.txt
evidence_sha256=e956dc03a80969ec0159dfe9dc60341c06c8ebe1139b1d7cba1b22880e02ebdd
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t055-channel-selection-green.txt
evidence_sha256=9373903ea37c4efdee29eb73cb2681df97d5a6accb8d2a024cbdb2fe197634be
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t056-carrier-and-settlement-green.txt
evidence_sha256=a2e762ded4464e2abf13dd2d138e24ba12137cd447e64e8d0a8132d3caad6628
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/122-super-sub-channel/notes/judgement-discipline-diff.md
evidence_sha256=3e5a5cd8b0521db64c6752ac018e770b067e2bcf1330afb6e963d108d9674d48
verdict=pass

sample_id=SC-007
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t057-engineering-discipline-green.txt
evidence_sha256=18b9b4dbda26b369fa69f3f855bcb556eaa2e3b2a95702909932d333bb446e63
verdict=pass

sample_id=SC-008
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t056-carrier-and-settlement-green.txt
evidence_sha256=a2e762ded4464e2abf13dd2d138e24ba12137cd447e64e8d0a8132d3caad6628
verdict=pass

sample_id=SC-009
evidence_path=.specify/specs/122-super-sub-channel/notes/zero-change-diff.md
evidence_sha256=b53341d18ebe8cd2e2329d86ca0c69e20d43370b69e93feab8cbdbbc37e5a3f0
verdict=pass

sample_id=SC-010
evidence_path=.specify/specs/122-super-sub-channel/notes/two-hats-and-governance.md
evidence_sha256=bd138441fd359ca90d9913f50269fd0cbb2a743455a66c7c1848fc43422c2709
verdict=pass

sample_id=SC-011
evidence_path=.specify/specs/122-super-sub-channel/notes/script-interface-readings.md
evidence_sha256=7650ff08b330d77f0aedf55e654066643d42dec9dd830fea711796c623508b22
verdict=pass

sample_id=SC-012
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/pkg6-targeted-green.txt
evidence_sha256=ce6ef5a93c79b6a61cd5224891e48e94d503c9e9ee2586f6610b5576cf95ebad
verdict=pass

sample_id=SC-013
evidence_path=.specify/specs/122-super-sub-channel/test-evidence/t058-research-green.txt
evidence_sha256=5b22c4a02a4e9d98d94dd495a235bf090032a0156f054bf81b0b940f9f6282d4
verdict=pass

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=1b1174e5fc33ef437a4692daba9cdf46609b8b76
HARD_GATE_END_SHA=5cf72e4aee76efdbdb273c108e3f2102a9abaa98

`base` 取 `requirements.md` § Success Criteria 度量口径的 `BASELINE`（本规格 requirements.md 首次落盘提交 `d0a5cc745` 的第一父提交 `1b1174e5f`）。`end` 行由实现阶段写入**收尾提交之前**的候选树（`5cf72e4ae`，即 `CLOSURE_READING_COMMIT`），由驱动 U4 在收尾提交落账后重写为该收尾提交本身并在 `base..end` 上复跑 `tests/contract/test_closure_hard_gate.py`（owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）。被测树的读数身份见 `test-evidence/stage-evidence-index.md`。
