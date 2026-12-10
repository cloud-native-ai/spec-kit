# Contract: 适用面映射（mapping）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**FR 覆盖**: FR-017, FR-018, FR-019
**载体**: `shared/definitions/commission-fidelity-definitions.md` § 适用面映射（映射声明）；被点名文件本线只读。

本契约规定适用面映射的封闭集形态、「映射 = 声明 / 接线 = 改动」的边界与成员集的单一 owner。它不规定台账与回译内容（归 `ledger-and-classes.contract.md`）。

## 条款

- **C-17** (mapping closed set): § 适用面映射 MUST 以表头行恰为 `| 接触点 | 路径引用 | 欠/不欠 | 判据 |` 的表声明接触点**封闭集**（即该节承载的成员集本身；规模判据唯一且可判定：表体行数 MUST 恰为 6——SC-005 的「至少六」是下界，恰六时成立；>6 不合法，成员集即下列六项，无带外成员）。表 MUST 恰含六行、逐行覆盖以下六个点名接触点：① run-agent 派发载荷（`skills/internal/run-agent/SKILL.md`）；② stage-prompts 三段骨架与 brief（`skills/external/sdd-loop-driver/references/stage-prompts.md`）；③ create-plan（`skills/internal/create-plan/SKILL.md`）；④ create-tasks（`skills/internal/create-tasks/SKILL.md`）；⑤ create-requirements（`skills/internal/create-requirements/SKILL.md`）；⑥ review 记录（`skills/internal/review-feature-quality/SKILL.md` 与其命令面 `templates/commands/review.md`，同行点名两者，A-10）。每行 MUST 有四列非空内容：`欠/不欠` 取值恰为 `欠台账` 或 `不欠`；判据为一句话。规模判据由四条合取构成、任一不成立即违例：表体行数恰为 6、每行可解析、接触点无重复、无幽灵项。(FR-017)
- **C-18** (declaration, not wiring): 映射是**声明**不是**改动**。本线变更集与 C-17 点名文件的交集 MUST 为空（含 `templates/commands/review.md`）；「接线」（在接触点内实际嵌入台账或回译）MUST NOT 在本线发生。「欠台账」标注是映射时刻的现状读数，MUST NOT 被读作待办、改动指令或义务施加；映射行只含路径引用、欠/不欠标注与一句判据（可附「接线属后续特性」的范围注记，MUST NOT 携带对该文件的修改指令）。(FR-018、A-03)
- **C-19** (single owner of the member set): 接触点封闭集的定义性正文 MUST 恰有一个运行时 owner——owner 文档 § 适用面映射；其余位置 MUST NOT 重列成员集，只可按路径引用。SC-006 度量口径的例外集对「其余位置」构成显式边界：本特性 `.specify/specs/123-commission-fidelity/` 下的规格与设计制品是设计来源（其成员与例外归类由该口径的例外 (iv) 决定，其中 `contracts/` 被逐项点名）——契约条款重列成员集属设计来源形态，不构成运行时第二 owner；`tests/` 字面量是测试钉值。判定读数是 SC-006 口径下的全仓计数（含例外集），不是测试的整仓扫描断言；契约测试只断言 owner 文档内的映射表形态与点名覆盖。(FR-019)

## 可追溯性

| 条款 | FR | 计划测试 / 判定 |
|------|-----|-----------------|
| C-17 | FR-017 | `test_commission_fidelity.py::test_mapping_closed_set_coverage`、`::test_mapping_rows_shape` |
| C-18 | FR-018 | SC-007 变更集记录（接触点文件与 `templates/commands/review.md` 不在变更集内）；`test_mapping_rows_shape` 断言每行只含四列内容、无修改指令列 |
| C-19 | FR-019 | SC-006 检索记录（计数 = 1，例外集按 requirements 度量口径） |

## 守卫义务

- C-17 的守卫解析 owner 文档的映射表：表头逐字匹配、表体行数恰为 6、逐行四列非空、`欠/不欠` 值域封闭、六项点名接触点的路径字面在对应行内可定位、接触点无重复；变异方向：删一行（行数 < 6，覆盖缺口）、复制同名行（幽灵项）或加一行带外接触点（行数 > 6）→ 转红；复原转绿。
- C-18 的判定是范围读数：`git diff --name-only BASELINE..HEAD`（并集未跟踪文件）与本契约点名路径的交集为空，记录在 `verification.md` / SC-007 证据；契约测试 MUST NOT 复跑 git 范围检查（那会把守卫变成第二个范围判定器）。
- C-19 的计数测量按 SC-006 的度量口径在 review 阶段执行并留痕；测试不复述计数口径，也不对全仓做定义性正文扫描。
