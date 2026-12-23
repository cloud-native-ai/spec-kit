# analyze 门回环修复记录 — repair-r6

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 6（repair-r6）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 2/2（r6-a1-F001、r6-a1-F002；2 份 verify verdict 全部 `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`6eb93f4bb`）— plan-owned 制品（contracts/、plan.md、feature-ref.md）的触碰均为一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r6-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（2/2）

### 1. r6-a1-F001（HIGH，requirements.md）— 测试执行唯一入口路径字面统一为 `scripts/bash/run-tests.sh`
- `requirements.md` FR-027（行 257）的 `.specify/scripts/bash/run-tests.sh` 改为 `scripts/bash/run-tests.sh`，与其余 10 处（现状锚点、US7、FR-009、FR-025、A-11、RS-001、EP-006、SC-001、SC-001 Source、SC-007 Source）及项目指令 `AGENTS.md` / 派发 brief 的唯一入口字面一致。
- 残留检索：`grep -rn '\.specify/scripts/bash/run-tests' .specify/specs/127-deterministic-checklist-gate/ --include='*.md'`（排除 `test-evidence/`）无命中（rc=1）；plan/tasks/contracts 原本即写 `scripts/bash/run-tests.sh`，无残留需要修改。`requirements.md` 全文现已无 `.specify/scripts/bash/run-tests.sh` 字面。

### 2. r6-a1-F002（HIGH，requirements.md + 同步 plan/tasks/contracts/feature-ref）— 验收判据补全具名可复算基线参照物
- 基线参照物统一为 `<spec-dir>/baseline-failed.txt`（即 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`）：
  - 产生与冻结：两槽位测试预算的 implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；
  - owner：implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4（与 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs 及 driver `efficiency-model.md` §2 既有术语一致：state-spine `<!-- test-budget:begin/end -->` 围栏 E2 行 + implement U4）；
  - 比较命令：`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 结果为空（零新增失败名）。
- `script-interface-check.py` 零新增违规的基线面钉住为：以 feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 为参照（或 implement 起点在 `test-evidence/` 记录的基线读数）零新增违规。
- requirements.md 同步位置（不改任何 FR/SC 语义、不引入新机制）：
  - US7 Independent Test（行 179）与 Acceptance Scenario 3（行 185）：冻结基线补具名文件路径、产生命令、owner 与 `comm -13` 比较式；
  - FR-025（行 252）：补 `基线参照物 = <spec-dir>/baseline-failed.txt`、冻结命令与 owner、`比较命令 = comm -13 ... 结果为空`；
  - A-11（行 296）：补「失败名基线参照物 = `<spec-dir>/baseline-failed.txt`，见 FR-025」；
  - RS-001（行 308）Joint acceptance：补同一具名基线与比较命令；
  - EP-006（行 335）：保持 `Status=unverified`，前提陈述补齐所指基线文件路径、冻结命令与 owner；
  - SC-007（行 353）：补基线参照物 + 冻结时机/owner + 比较命令，并补 `script-interface-check.py` 基线面（feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 参照或 implement 起点 `test-evidence/` 记录读数），证据指针同步具名比较式；
  - SC-007 Source（行 365）：补冻结基线文件路径、完整 `comm -13` 比较式与 `script-interface-check.py` 基线面。
- plan/tasks/contracts/feature-ref 同口径同步（`PLAN-EDIT:` 见下）：plan.md Constitution Check VI（行 98）与 EP-006（行 683，证据列补 `--full`）；tasks.md DoD-4（行 21）、GATE-1（行 29）、US7 Independent Test（行 276）、T041（行 282，含 script-interface 基线面）、Notes（行 384）；contracts/adjacent-distribution-guard.contract.md C-38；feature-ref.md SC-007 证据载体行。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md` — minor — C-38 基线表述具名化：`<spec-dir>/baseline-failed.txt` + 冻结命令 + owner + `comm -13` 比较式（r6-a1-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — Constitution Check VI 与 EP-006 补具名冻结基线与 `--full` 读数（r6-a1-F002）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` — minor — SC-007 证据载体行补冻结基线路径、完整 `comm -13` 比较式与 `script-interface-check.py` 基线面（r6-a1-F002）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9）无新增/删除/改号；`**Input**` 五段原文与 Flow Class / Flow Type 行未改（diff 无命中）；shared strings 6 不变；validate-requirements 读数 402 lines / 37 definition rows / 6 shared strings。
- 语义差异：仅补齐具名基线参照物与入口路径字面统一——FR-025 / SC-007 及其 Source / EP-006（保持 unverified）/ RS-001 / A-11 / US7 的「冻结基线」统一具名为 `<spec-dir>/baseline-failed.txt`（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out ...` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4；`comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 为空），SC-007 及其 Source 补 `script-interface-check.py` 基线面（feature base `3152eaa216f281b881e5df14ca68180fac3e142c` / implement 起点 `test-evidence/` 基线读数）；FR-027 的测试入口路径字面统一为 `scripts/bash/run-tests.sh`。FR/SC 范围、架构方向与契约语义均未改变。

## 确定性门读数
见 `test-evidence/repair-r6-gates.txt`：validate-requirements 0/0（402 lines / 37 definition rows / 6 shared strings）；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0, advisories 72, waived 0）；decomposition-check `proceed`（fr 28 / task 48，ceiling 120/160）；validate-decision-tensions 0/0（722 lines / 3 records）；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
