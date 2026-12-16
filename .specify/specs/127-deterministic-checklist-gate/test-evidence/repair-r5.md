# analyze 门回环修复记录 — repair-r5

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 5（repair-r5）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 2/2（r5-a3-F001、r5-a3-F002；2 份 verify verdict 全部 `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`cc42c6ccf`）— plan-owned 制品（contracts/、data-model.md、plan.md）的触碰均为一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r5-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（2/2）

### 1. r5-a3-F001（HIGH，contracts + data-model + tasks + plan + requirements）— 顶层 `status` 单一推导优先级统一为 `error` > `degraded` > `ok`
- 唯一 owner 定在 `contracts/engine-interface.contract.md` C-06：总 `status` 推导优先级显式写为 `error` > `degraded` > `ok`——存在任何 error finding → `status=error`；否则存在 degraded 检查（`file-line` 因仓库根不可解析）→ `status=degraded`；否则 `status=ok`；退出码：存在 error finding → 1，否则有 degraded/warning → 0，输入错误 → 2（原 0/1/2 语义不变）。
- 契约同步：
  - `contracts/engine-interface.contract.md` C-04：改为带条件表述——无 error finding 时总 `status=degraded`（非 `ok`）、退出码仍为 0；存在 error finding 时按 C-06 优先级总 `status=error`、退出码为 1；C-05 顶层 `status` 字段补指针「总 `status` 派生优先级见 C-06」。
  - `contracts/check-rules.contract.md` C-13：改为「总 `status` 按 C-06 优先级派生——无 error finding 时为 `degraded`（非 `ok`），存在 error finding 时为 `error`」，该检查不得显示为 `pass` 不变。
- 制品同步（同口径）：
  - `data-model.md` E-6：派生规则标注唯一优先级 `error` > `degraded` > `ok`（owner C-06），degraded 条件泛化为「任一 degraded 检查（`file-line` 因仓库根不可解析）」；I-04 标注同一优先级与 owner；V-03 改为「无 error finding 时总 `status=degraded`（存在 error finding 时按 C-06 优先级为 `error`）」。
  - `tasks.md` T008：status derivation 改为 `per C-06 precedence (error if any error finding, else degraded if any degraded check such as file-line repo-unresolvable, else ok)`；T012：`total status=degraded when no error finding (with any error finding total status=error per C-06; exit 0 when no error)`。
  - `plan.md` PA4 与 T-002 `decision`：降级表述同步为条件句（无 error finding 时总 `status=degraded`；存在 error finding 时按 C-06 优先级为 `error`；无 error 时退出 0）。
  - `requirements.md` Edge Cases「`file:line` 边界」：改为「无 error finding 时总 `status=degraded`（非 `ok`），存在 error finding 时总 `status=error`（`error` 优先于 `degraded`）」；FR-008 的「总 `status` 非 `ok`」保持不变且兼容该优先级，FR/SC 定义集合零改动。

### 2. r5-a3-F002（HIGH，tasks.md）— Plan-Derived Coverage row 13 与 C-41 / T044 互斥修复
- `tasks.md` Plan-Derived Coverage row 13：`requirements.md` 的 action 由 `update` 改为 `verify`（只读/核验），Note 改为「只读/核验；任何阶段 MUST NOT 改写 `**Input**` 五段引文（C-41）；若逐字复验失败，停下记录并按 fast-fail 上送 / `ANOMALY:`，不得就地改写原文」。
- `tasks.md` T044：补明 `requirements.md` 在每一阶段只读——MUST NOT 改写 `**Input**` 五段引文（C-41）；若逐字复验失败，停下、记录失败并按 fast-fail / `ANOMALY:` 报告（绝不就地编辑 `requirements.md`）；其余逐字符比对、确认 FR/SC/Input 未变并记读数的要求与承载/绿点标签不变。
- 相关表述同步：`tasks.md` Action 词表补注 `verify` 亦用于 requirements/clarify 阶段已落盘的 `requirements.md`（任何阶段只读，C-41）；Notes 增补「委托原文保护」一条（Input 五段引文与 FR/SC 后续阶段只读；失败停下记录并按 fast-fail 上送 / `ANOMALY:`，不得就地改写）。
- 不变量保持：48 任务行（T001…T048）不变；42 条款 `[green:]` 认领各恰一次（42 unique；tasks.md:97 格式说明字面量不算认领）；所有 `blockedBy` 依赖与 Tests Mode ON 不变。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md` — minor — C-06 确立总 `status` 唯一推导优先级 `error` > `degraded` > `ok`；C-04 改为带条件降级表述；C-05 补 C-06 指针（r5-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md` — minor — C-13 改为按 C-06 优先级派生的条件表述（无 error finding 为 `degraded`，存在 error finding 为 `error`）（r5-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — E-6 / I-04 / V-03 同步 `error` > `degraded` > `ok` 优先级与条件降级措辞（r5-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — PA4 与 T-002 decision 的总 `status=degraded` 改为带条件表述（存在 error finding 时按 C-06 优先级为 `error`）（r5-a3-F001）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9）无新增/删除/改号；行数 402、definition rows 37、shared strings 6 不变；`**Input**` 五段原文与 Flow Class / Flow Type 行未改（diff 无命中）。
- 语义差异：
  - 仅 Edge Cases「`file:line` 边界」一处措辞收敛：仓库根无法推导时「无 error finding 时总 `status=degraded`（非 `ok`），存在 error finding 时总 `status=error`（`error` 优先于 `degraded`）」；其余 FR/SC 定义行未改（FR-008 的「总 `status` 非 `ok`」兼容该优先级）。
  - 语义词条与契约 C-06 的 `error` > `degraded` > `ok` 单一优先级一致；FR/SC 范围、架构方向与契约语义均未改变。

## 确定性门读数
见 `test-evidence/repair-r5-gates.txt`：validate-requirements 0/0（402 lines / 37 definition rows / 6 shared strings）；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0, advisories 72, waived 0）；decomposition-check `proceed`（fr 28 / task 48，ceiling 120/160）；validate-decision-tensions 0/0（722 lines / 3 records）；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
