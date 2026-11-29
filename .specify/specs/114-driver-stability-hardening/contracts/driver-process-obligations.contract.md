# Contract: driver-process-obligations（驱动流程稳定性义务）

**Feature**: 114 | **Spec**: `../requirements.md`
**性质**: 行为契约。定义驱动在 U1/U4/U6 与阶段载荷上的稳定性义务。所有条款只增加**读数与载荷字段**，不改变既有判定语义（DP-11）。

## 合并后门（FR-001/FR-002）

- **DP-01**: 写线整合收尾 MUST 在状态翻转之前、于集成树执行一次失败名比较（`run-tests.sh --names-out` 的 baseline/final 名称级 diff，或该线已声明的定向集）；比较命令、两路径与结论 MUST 写入集成记录与 U6 报告。
- **DP-02**: 比较出现新增失败名时，驱动 MUST NOT 翻转状态；MUST 把线标为 blocked、点名新失败名与证据路径，并按快速失败上送。无新增时记录 `zero-new` 读数后放行。

## 断点与完成条件（FR-003/FR-004/FR-005）

- **DP-03**: U1 断点探测 MUST 以唯一 spec 目录为准；零个或多个候选时 MUST 具名停线（列出候选），MUST NOT 择一。
- **DP-04**: implement 阶段 U4 MUST 读取两载体的状态面；任一不是 `Implemented` 或两者不一致即判未完成并点名载体与当前值。
- **DP-05**: review 阶段载荷 MUST 携带 implement 记录的评审 base/head（字段名由该记录形态给出）；review 记录 MUST 点名该区间。记录缺失时 MUST 走 code-review 既有的 `base --spec` fail-closed 解析并记录 `not-evaluated`/退出 2 读数，MUST NOT 猜测。

## 提交与证据纪律（FR-006/FR-007）

- **DP-06**: 阶段尾 MUST 要求交付提交按故事/任务切片分组；混合提交 MUST 在 wrap-up 具名披露提交哈希、涉及切片与理由。分组规则 owner 是 `shared/workflow/artifact-commit-step.md`，本契约只要求读取与披露。
- **DP-07**: baseline E2 行 MUST 记录一次前提漂移读数（捕获参照 SHA vs 任务前提 SHA）；漂移存在时写入证据头一次，MUST NOT 静默。

## 运行期根（FR-008）

- **DP-08**: 运行期记录与合并备份 MUST 落在受忽略根 `.specify/.tmp/sdd-loop/`；若流程新增运行期目录，MUST 同批更新 `templates/gitignore-specify-template` 与本仓 `.specify/.gitignore`；处置路径 MUST 指向保留纪律。

## 宿主监听兜底（FR-010）

- **DP-12**: 当宿主把有界窗口调用移到后台或工具超时成为限制时，驱动 MUST 使用 once 快照 + 宿主 monitor 作为受支持兜底，并在状态脊记录 `requested/effective/effective_reason`；MUST NOT 改变 watcher 判定或退出码。

## 指针与稳定边界（FR-011/FR-012/FR-013）

- **DP-09**: 每条义务 MUST 落在其 owner 参考/命令面；`SKILL.md` 只含指针，MUST NOT 复述规则表。
- **DP-11**: 本契约 MUST NOT 改变阶段序列、完成哨兵字面量、watcher 判定/退出码、重试与卡死处置、分解与快车道语义、测试预算槽位；违反即契约失败。
- **DP-10**: plan/契约 MUST 为每条义务给出 ai-harness 证据锚（路径+章节/发现号）与 FR 编号。

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| DP-01/DP-02 | FR-001, FR-002 | `test_post_merge_gate_blocks_before_flip` |
| DP-03 | FR-003 | `test_u1_ambiguous_spec_fails_closed` |
| DP-04 | FR-004 | `test_implement_status_gate_required` |
| DP-05 | FR-005 | `test_review_base_carried_and_named` |
| DP-06/DP-07 | FR-006, FR-007 | `test_mixed_commit_disclosed`, `test_baseline_drift_recorded` |
| DP-08 | FR-008 | `test_runtime_root_ignored_clean_status` |
| DP-09/DP-10/DP-11 | FR-011…FR-013 | `test_driver_contract_diff_zero` |
| DP-12 | FR-010 | `test_host_fallback_reading_recorded` |
