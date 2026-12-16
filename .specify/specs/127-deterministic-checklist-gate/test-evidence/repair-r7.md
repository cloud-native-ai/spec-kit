# analyze 门回环修复记录 — repair-r7

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 7（repair-r7）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 1/1（r7-a2-F001，HIGH；1 份 verify verdict `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`6a652f9fa`）— plan-owned 制品（plan.md、data-model.md、contracts/adjacent-distribution-guard.contract.md、feature-ref.md 与 tasks.md）的触碰均为下述一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r7-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（1/1）

### 1. r7-a2-F001（HIGH，plan.md / data-model.md / contracts/adjacent-distribution-guard.contract.md / tasks.md / feature-ref.md）— `baseline-failed.txt` 与 `coverage-baseline.txt` 同口径纳入证据落点类/允许集
- `baseline-failed.txt` 位于 spec 根（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4），此前只被计划为失败名基线的产生物，却未被包含性封闭的允许集纳入。修复把 spec 根 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 与 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt` 以同一口径（路径族谓词、非 EAS 逐文件成员）显式纳入证据落点类：
  - `plan.md`：Constraints（L65）、PA11（L80）、Re-check ④（L122）、Project Structure 的 spec 目录树（L174–175：`baseline-failed.txt` 与 `coverage-baseline.txt` 并列）、Evidence-sink class（L521，并注明两者均不属于 EAS 逐文件成员枚举、EAS 计数 292 不变）。
  - `data-model.md`：E-15 `EvidenceSinkClass`（L101–106）与 I-12「范围包含」（L121–124）。
  - `contracts/adjacent-distribution-guard.contract.md`：C-39 scope-containment 的允许集并列 spec 根两份基线文件。
  - `tasks.md`：Format（L97）、row 50（L90，路径与 Note 同步）、T042 归类闭集（L294）、Notes（L385）。
  - `feature-ref.md`：SC-009 证据落点类（L96）并列两份 spec 根基线；SC-007 基线行（L94）补充 spec 根证据落点成员身份与产生/冻结命令。
- 计数与闭合性：Expected Artifact Set 表行保持 292（`baseline-failed.txt` 不在 EAS 表内，作为证据落点类成员，同 `coverage-baseline.txt` 先例）；SC-009 包含性判据「变更集 ⊆ EAS ∪ 证据落点类」现在对 implement 起点产出的 `baseline-failed.txt` 可判定为允许，违规计数 0；requirements.md 未改。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — Constraints（L65）、PA11（L80）、Re-check ④（L122）、Project Structure spec 目录树（L174–175）、Evidence-sink class（L521）把 spec 根 `baseline-failed.txt` 与 `coverage-baseline.txt` 同口径纳入证据落点类；EAS 292 计数不变（r7-a2-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — E-15 `EvidenceSinkClass`（L101–106）与 I-12 范围包含（L121–124）纳入 spec 根 `baseline-failed.txt`（r7-a2-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md` — minor — C-39 允许集并列 spec 根 `baseline-failed.txt`（r7-a2-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` — minor — SC-009 证据落点类（L96）并列 `baseline-failed.txt`；SC-007（L94）补 spec 根证据落点成员身份与产生/冻结命令（r7-a2-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/tasks.md` — minor — Format（L97）、row 50（L90）、T042 归类闭集（L294）、Notes（L385）同步证据落点类含 spec 根 `baseline-failed.txt`（r7-a2-F001）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9）无新增/删除/改号；本轮未修改 `requirements.md`（`**Input**` 五段与 Flow Class / Flow Type 行零 diff）；shared strings 6 不变；validate-requirements 读数 402 lines / 37 definition rows / 6 shared strings（0/0）。
- 语义差异：无（requirements.md 语义零变化）；仅 plan/data-model/contracts/tasks/feature-ref 的允许集与证据落点类描述按 F001 修复口径一致化。

## 确定性门读数
见 `test-evidence/repair-r7-gates.txt`：validate-requirements 0/0（402 lines / 37 definition rows / 6 shared strings）；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0, advisories 72, waived 0）；decomposition-check `proceed`（fr 28 / task 48，ceiling 120/160）；validate-decision-tensions 0/0（723 lines / 3 records）；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok；EAS 表行 292、EAS 表内 `baseline-failed` 行 0、task green claims 42。

