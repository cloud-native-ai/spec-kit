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