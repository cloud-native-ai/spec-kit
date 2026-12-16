# analyze 门回环修复记录 — repair-r2

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 2（repair-r2）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 4/4（r2-a1-F001、r2-a3-F001、r2-a3-F002、r2-a3-F003；4 份 verify verdict 全部 `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`c019f41e3`）— plan-owned 制品（plan.md / data-model.md / contracts / feature-ref.md）的触碰均为一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r2-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（4/4）

### 1. r2-a1-F001（HIGH，requirements.md）— FR-002 变更范围闭集与 FR-020/FR-021 强制编辑面冲突
- `requirements.md` FR-002 允许集补齐 FR-020/FR-021 明确要求编辑的路径族：Wrap-up 生成源 `scripts/python/run-determination.py`（仅 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`，FR-020）、`src/specify_cli/__init__.py` 与 `docs/reference/commands/migrate.md`（仅 `unknown-residue` 报文/文档文本对齐，FR-021）。
- FR-002 的 MUST NOT 清单补齐 `doc-consistency-check.py` 并将「既有校验语义、标签集或门禁阈值」与 Out-of-scope「不改既有校验器语义」（`validate-requirements.py` / `validate-tasks.py` / `pre-analyze-check.py` / `doc-consistency-check.py`）对称对齐；补入「MUST NOT 重写 `specify migrate` 引擎语义」与 Out-of-scope 对齐。
- 范围语义不变：仍为零新守护进程/服务/登记系统/第二套规则副本、不改既有校验器语义/标签集；未新增范围意图；`**Input**` 五段原文与 Flow Class / Flow Type 行未改。

### 2. r2-a3-F001（HIGH，contracts/adjacent-distribution-guard.contract.md）— C-39 证据落点类缺 `checklists/`
- C-39 证据落点类由两目录（`test-evidence/` 与 `checkpoints/`）补齐为三目录闭合集（`test-evidence/`、`checkpoints/`、`checklists/`，全路径书写），并与 plan PA11 / data-model E-15 / tasks row 50 / T042 分类闭集单一取值一致。

### 3. r2-a3-F002（HIGH，tasks.md / plan.md / data-model.md / contracts / feature-ref.md）— `coverage-baseline.txt` 不在允许差异集
- 参照 125 先例，把 T002 写出的 spec 根 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt` 显式纳入证据落点类（非 EAS 逐文件成员，EAS 成员数 292 不变，各制品 292 计数一致）：
  - `contracts/adjacent-distribution-guard.contract.md` C-39；
  - `plan.md` Constraints、PA11、Re-check ④、Project Structure 树、Evidence-sink class；
  - `data-model.md` E-15 EvidenceSinkClass、I-12 范围包含；
  - `tasks.md` Plan-Derived Coverage row 50（evidence-sink 行，Owning tasks 已含 T002）、Format 说明、T042 分类闭集、Notes；
  - `feature-ref.md` SC-009 证据行。
- T042 的三分分类（EAS 成员 / evidence-sink class / violation）现覆盖该文件，SC-009「违规计数 = 0」可判定。

### 4. r2-a3-F003（CRITICAL，tasks.md）— T047/T048 Pre-Status-Flip Gate 循环前提
- **T047**（`[blockedBy: T046]`）= Completion Gate 终验：运行 GATE-1…GATE-5 并记录读数到 `verification.md` § Completion Gate readings；确认 `verification.md` 对 SC-001…SC-009 各有一条 `SC-NNN_status=` 行；确认除收口行（T047/T048）外全部任务行已 `[X]`（不要求零开放，消除自指循环）。
- **T048**（`[blockedBy: T047]`）= Pre-Status-Flip 满足后的状态翻转，按明确顺序：(a) 确认 T047 门读数已记录、每 SC 状态行齐备；(b) 完成收口行登记使 T001–T048 全部 `[X]`（本行勾选是翻转前最后动作），并确认 literal zero-open 读数（`grep -cE '^- \[[ >]\]' …/tasks.md` 返回 0）；(c) 在 `[X]` 全齐且每 SC 有 status 行的字面前提成立后，同趟更新 `.specify/features/127-deterministic-checklist-gate.md` 与 `.specify/features.md` 127 行状态 `Planned → Implemented`。
- GATE-3 判定时点澄清：字面 zero-open 在收口行全部 `[X]` 后成立（T047 记录时仅豁免收口行 T047/T048；T048 最后勾自己后确认 literal 返回 0 再翻转）。
- 同步 Phase 10 Purpose、Dependencies & Execution Order（Polish 行）叙述；`[blockedBy]` 保持具体无环；任务总数 48 ≤ 160、42 条款认领不变。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — Constraints（L65）、PA11（L80）、Re-check ④（L122）、Project Structure 树、Evidence-sink class（L520）证据落点类补入 spec 根 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`（r2-a3-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — E-15 EvidenceSinkClass 与 I-12 纳入 spec 根 `coverage-baseline.txt`（r2-a3-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md` — minor — C-39 证据落点类补入 `checklists/` 目录并显式纳入 spec 根 `coverage-baseline.txt`（r2-a3-F001 + r2-a3-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` — minor — SC-009 证据行补入 spec 根 `coverage-baseline.txt`（r2-a3-F002）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9），无新增/删除/改号定义；行数 402、definition rows 37、shared strings 6 不变。
- 语义差异：仅 FR-002 的范围闭集矛盾消除——允许集补入 FR-020/FR-021 已强制编辑的三个路径族（均带 FR-020/FR-021 限定语），MUST NOT 清单与 Out-of-scope 对称补齐 `doc-consistency-check.py`、门禁阈值与 migrate 语义不变；其余 FR/SC 未改。**Input** 五段原文与 Flow Class/Flow Type 行未改。

## 确定性门读数
见 `test-evidence/repair-r2-gates.txt`：validate-requirements 0/0；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0）；decomposition-check `proceed`（fr 28 / task 48）；validate-decision-tensions 0/0；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
