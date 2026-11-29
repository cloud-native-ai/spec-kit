# Contract: driver-process-obligations（驱动流程稳定性义务）

**Feature**: 114 | **Spec**: `../requirements.md`
**性质**: 行为契约。只增加读数与载荷字段，不改变既有判定语义。

## 合并后门

**C-101** 写线整合收尾 MUST 在状态翻转之前、于集成树执行一次失败名比较（`run-tests.sh --names-out` 的 baseline/final 名称级 diff，或该线已声明的定向集）；比较命令、两路径与结论 MUST 写入集成记录与 U6 报告。 (FR-001)

**C-102** 比较出现新增失败名时，驱动 MUST NOT 翻转状态；MUST 把线标为 blocked、点名新失败名与证据路径。无新增时记录 `zero-new` 读数后放行。 (FR-002)

## 断点与完成条件

**C-103** U1 断点探测 MUST 以唯一 spec 目录为准；零个或多个候选时 MUST 具名停线并列出候选，MUST NOT 择一。 (FR-003)

**C-104** implement 阶段 U4 MUST 读取两载体的状态面；任一不是 `Implemented` 或两者不一致即判未完成并点名载体与当前值。 (FR-004)

**C-105** review 阶段载荷 MUST 携带 implement 记录的评审 base/head；review 记录 MUST 点名该区间。记录缺失时 MUST 走 code-review 既有的 `base --spec` fail-closed 解析并记录读数，MUST NOT 猜测。 (FR-005)

## 提交与证据纪律

**C-106** 阶段尾 MUST 要求交付提交按故事/任务切片分组；混合提交 MUST 在 wrap-up 具名披露提交哈希、涉及切片与理由（分组规则 owner 是 `shared/workflow/artifact-commit-step.md`）。 (FR-006)

**C-107** baseline E2 行 MUST 记录一次前提漂移读数（捕获参照 SHA vs 任务前提 SHA）；漂移存在时写入证据头一次，MUST NOT 静默。 (FR-007)

## 运行期根

**C-108** 运行期记录与合并备份 MUST 落在受忽略根 `.specify/.tmp/sdd-loop/`；新增运行期目录 MUST 同批更新 `templates/gitignore-specify-template` 与本仓 `.specify/.gitignore`；处置路径 MUST 指向保留纪律。 (FR-008)

## 指针与稳定边界

**C-109** 每条义务 MUST 落在其 owner 参考/命令面；`SKILL.md` 只含指针，MUST NOT 复述规则表。 (FR-012)

**C-110** plan/契约 MUST 为每条义务给出 ai-harness 证据锚（路径+章节/发现号）与 FR 编号。 (FR-013)

**C-111** 本契约 MUST NOT 改变阶段序列、完成哨兵字面量、watcher 判定/退出码、重试与卡死处置、分解与快车道语义、测试预算槽位；违反即契约失败。 (FR-011)

## 宿主监听兜底

**C-112** 当宿主把有界窗口调用移到后台或工具超时成为限制时，驱动 MUST 使用 once 快照 + 宿主 monitor 作为受支持兜底，并在状态脊记录 `requested/effective/effective_reason`；MUST NOT 改变 watcher 判定或退出码。 (FR-010)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-101/C-102 | FR-001, FR-002 | `test_post_merge_gate_blocks_before_flip` |
| C-103 | FR-003 | `test_u1_ambiguous_spec_fails_closed` |
| C-104 | FR-004 | `test_implement_status_gate_required` |
| C-105 | FR-005 | `test_review_base_carried_and_named` |
| C-106/C-107 | FR-006, FR-007 | `test_mixed_commit_disclosed`, `test_baseline_drift_recorded` |
| C-108 | FR-008 | `test_runtime_root_ignored_clean_status` |
| C-109/C-110/C-111 | FR-011…FR-013 | `test_driver_contract_diff_zero` |
| C-112 | FR-010 | `test_host_fallback_reading_recorded` |
