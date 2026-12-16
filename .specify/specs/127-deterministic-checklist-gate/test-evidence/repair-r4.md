# analyze 门回环修复记录 — repair-r4

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 4（repair-r4）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 2/2（r4-a1-F001、r4-a3-F001；2 份 verify verdict 全部 `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`5db624b36`）— plan-owned 制品（contracts/、data-model.md、plan.md、research.md、quickstart.md）的触碰均为一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r4-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（2/2）

### 1. r4-a1-F001（HIGH，requirements.md）— 溢出声明的「不产生 finding / 判过」未限定到 soft-cap 维度
- 统一口径：带有效 `**Overflow**:` 声明的超限 checklist **仅在 soft-cap 检查维度**判过且不产生 `soft-cap-overflow-undeclared` warning/finding；**不豁免** `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 四项结构检查及 lint 的 error findings；总退出码仍按 FR-004 由总 error 数决定（0 = 无 error、1 = 至少一个 error）。
- 四处措辞同步一致：
  - `requirements.md` FR-016：把「允许且不产生 finding」改为「在 soft-cap 检查（`checks[]` label `soft-cap`）维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免 … error findings；总退出码仍按 FR-004 由总 error 数决定）」；无声明超限 warning 补注 `soft-cap` 条目 `status=pass`、`count=1` 且不改变由 error 决定的退出码。
  - `requirements.md` Edge Cases — soft cap 边界：按 soft-cap 维度重述 40 / 41+ 带声明 / 41+ 无声明三条边界（含不豁免条款、`status=pass`/`count=1`）。
  - `requirements.md` SC-003：括号内边界改为「soft-cap 检查维度：…」，41+ 带声明判过条目带「不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免 …；总退出码仍按 FR-004 由总 error 数决定）」，41+ 无声明 warning 带「不改变由 error 决定的退出码」。
  - `requirements.md` A-05：补「带有效声明时在 soft-cap 检查维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding（不豁免四项结构检查与 lint 的 error findings；总退出码按 FR-004 由总 error 数决定）」；无声明 warning 标注不改变退出码。
- 传播面同步（同一措辞口径）：`contracts/check-rules.contract.md` C-14、`contracts/template-methodology-wiring.contract.md` C-26、`data-model.md` V-09、`quickstart.md` S-1 第 3 步、`tasks.md` T003/T013/T025；此外为消除同一根因在 requirements 内的默认模式闭集冲突，`requirements.md` FR-010 与 Clarifications 同步为「不带 `--lint` 运行默认结构模式五项检查（四项结构检查 + soft-cap 检查）；带 `--lint` 仅运行所选 lint 规则」。
- `**Input**` 五段委托原文与 Flow Class / Flow Type 行未动（`git diff 5db624b36 -- requirements.md` 对上述行无命中）。

### 2. r4-a3-F001（HIGH，contracts + tasks.md）— `soft-cap-overflow-undeclared` 检查的归位与 `checks[]` schema 缺失
- 明确默认模式（不带 `--lint`）检查集合 = 四项结构检查（C-08…C-12）+ soft-cap 检查（C-14），固定顺序五项 `checks[]` 条目：`chk-contiguous`、`traceability`、`forbidden-leading`、`file-line`、`soft-cap`；lint 模式（带 `--lint`）语义不变：仅运行所选 lint 规则（规则名即 `checks[].label` 与 `findings[].label`），不运行结构检查与 soft-cap 检查。
- 选定的可判定 status 映射（与退出码 / `warnings` 计数自洽）：
  - `checks[]` 每项 `{label, status, count}`：`count` = 归属该检查的 finding 总数（error + warning；finding label 不要求与 checks label 同名，如 `file-line` → `repo-unresolvable`、`soft-cap` → `soft-cap-overflow-undeclared`）；各 `checks[].count` 之和 = `errors + warnings`（`errors`/`warnings` 分别为 `findings[]` 中对应 severity 的条数）。
  - `status`：该检查存在归属的 error finding → `fail`；`file-line` 检查在默认仓库根不可解析时 → `degraded`（即使 count 仅为 warning）；否则一律 `pass`（含仅产出 warning finding 的检查）。
  - `soft-cap` 检查条目：≤ 上限或带有效 `**Overflow**:` 声明 → `status=pass`、`count=0`；超限无有效声明 → 报 `label=soft-cap-overflow-undeclared`、`severity=warning` finding，`soft-cap` 条目 `status=pass`、`count=1`，`warnings` 计数 +1，退出码仍由总 error 数按 C-06 决定（无其它 error 时退出 0、总 `status=ok`）。
  - 带有效声明的超限不豁免其它检查 error finding；总退出码按 C-06 由总 error 数决定。
- 契约同步：
  - `contracts/engine-interface.contract.md` C-05：补 `checks[]` 每项 `count`/`status` 语义（warning-only → pass）与 finding/check label 分离说明；默认结构模式五条固定顺序指向 C-07，`soft-cap` 条目定义指向 C-14。
  - `contracts/engine-interface.contract.md` C-07：不带 `--lint` 时运行默认结构模式五项检查（四项结构检查 C-08…C-12 加 soft-cap 检查 C-14，`checks[].label` 逐字 `soft-cap`，finding label `soft-cap-overflow-undeclared`），`checks[]` 固定顺序恒含五条；带 `--lint` 仅运行所选 lint 规则（不运行结构检查与 soft-cap 检查）。
  - `contracts/check-rules.contract.md` C-14：以 `checks[]` 条目 `label=soft-cap` 承载，写明 ≤ 上限 / 有效声明 / 超限无声明三种边界下的条目 `count`/`status` 与 `warnings`/退出码行为，并补 r4-a1-F001 的维度限定。
  - `contracts/template-methodology-wiring.contract.md` C-27：规则口径/规则名称/红绿示例清单补入 soft-cap 检查（`soft-cap` / `soft-cap-overflow-undeclared`）；C-26 同步 r4-a1-F001 的维度限定与退出码口径。
- 制品同步：`data-model.md` E-4（五条固定顺序 + `count`/`status` 语义）、E-7（检查标签元组含 `soft-cap`）、V-09；`plan.md` Summary、PA2、PA5、T-001、Source Code 注释、Fact Impact Sweep F2 pattern/command（补入 `soft-cap` token）、Fidelity ledger target span 措辞；`research.md` C-D3/C-D5/设计结论；`quickstart.md` S-1 第 2/3 步与前提 2；`tasks.md` DoD-1、Plan-Derived Coverage row 14 Note、Phase 3 Goal/Checkpoint、T003、T004、T005、T008、T013、T014、T016、T017、T025、T026、Incremental Delivery US2（T018 无 checks/soft-cap 内容，未需改动）。
- 门禁不变量保持：48 任务行（T001…T048）不变；42 条款 `[green:]` 认领各恰一次（42 unique；tasks.md:97 的格式说明字面量不算认领）；T013 仍认领 `[green: contracts/check-rules.contract.md#C-14]`、T017 仍认领 `[green: contracts/engine-interface.contract.md#C-07]`、T008 仍认领 C-05/C-06、T025/T026 分别仍认领 C-26/C-27；所有 `blockedBy` 依赖与 Tests Mode ON 不变。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md` — minor — C-05 补 `checks[]` 的 `count`/`status` 语义（warning-only → `pass`，finding label 与 checks label 分离）；C-07 默认结构模式改为五项检查（四项结构检查 + soft-cap 检查）固定顺序（r4-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md` — minor — C-14 归位 soft-cap 检查为 `checks[]` 条目 `label=soft-cap`（warning-only 映射 `status=pass`/`count=1`），并限定有效声明的判过范围为 soft-cap 维度（r4-a3-F001 + r4-a1-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md` — minor — C-26 同步 soft-cap 维度判过与退出码口径；C-27 补 soft-cap 检查的规则/名称/红绿示例承载体（r4-a1-F001 + r4-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — E-4 固定五条 checks 与 `count`/`status` 语义（含 warning-only → pass）；E-7 检查标签元组补 `soft-cap`；V-09 同步 soft-cap 条目与边界（r4-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/plan.md` — minor — Summary/PA2/PA5/T-001/Source Code 注释/F2 pattern+command/Fidelity ledger 措辞同步默认结构模式五项检查与 `soft-cap` checks 条目（r4-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/research.md` — minor — C-D3 默认检查集合、C-D5 soft-cap 条目形态、设计结论同步（r4-a3-F001）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/quickstart.md` — minor — S-1 第 2/3 步与前提 2 同步五检查/`soft-cap` warning 形态（r4-a3-F001）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9）无新增/删除/改号；行数 402、definition rows 37、shared strings 6 不变；`**Input**` 五段原文与 Flow Class / Flow Type 行未改（diff 无命中）。
- 语义差异：
  - FR-016、Edge Cases（soft cap 边界）、SC-003、A-05 的「溢出声明判过 / 无 finding」全部显式限定为 **soft-cap 检查维度**（带有效 `**Overflow**:` 声明时 soft-cap 检查判过且不产生 `soft-cap-overflow-undeclared` warning/finding；不豁免 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 与 lint 的 error findings；总退出码仍按 FR-004 由总 error 数决定）；超限无声明 warning 标注 `soft-cap` 条目 `status=pass`/`count=1` 且不改变退出码。
  - FR-010 与 Clarifications 的默认模式表述同步为「不带 `--lint` 运行四项结构检查 + soft-cap 检查（默认结构模式五项检查，`checks[]` label `soft-cap`）；带 `--lint` 仅运行所选 lint 规则」；lint 模式语义不变。
  - 其余 FR/SC 语义未改（含 FR-004 退出码语义、FR-005…FR-008 结构检查报错规则、FR-014 常量单一拥有）。

## 确定性门读数
见 `test-evidence/repair-r4-gates.txt`：validate-requirements 0/0（402 lines / 37 definition rows / 6 shared strings）；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0, advisories 72, waived 0）；decomposition-check `proceed`（fr 28 / task 48，ceiling 120/160）；validate-decision-tensions 0/0（722 lines / 3 records）；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
