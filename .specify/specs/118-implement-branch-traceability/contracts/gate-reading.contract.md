# Contract: gate-reading（门读数与上送形态）

**Feature**: 118 | **Spec**: `../requirements.md` | **Data model**: `../data-model.md`
**性质**: 过程契约。implement 入口基线捕获、Completion Gate 新读数、不可追溯上送形态与读数落槽。
义务正文的唯一 owner 是 `skills/internal/implement-feature/SKILL.md`（实现期写入一次）；
本文件固定其可验收行为，MUST NOT 被当作第二宣言点引用。

## 条款

**C-201** implement-feature skill Step 0 MUST 在首个任务前捕获入口基线并写入本运行
`verification.md` 的 Baseline 节（文件不存在时按模板创建）：`baseline_commit`（`git rev-parse HEAD`）
与 `baseline_tree_clean`（`git status --porcelain` 为空 → `clean`，否则 `dirty`）。捕获缺失或
`dirty` MUST 记为具名 first-capture failure，MUST NOT 折算为零分支。 (FR-001, A-04)

**C-202** Step 8 的 Completion Gate 重校验 MUST 新增一项**声明分支追溯读数**：每次重校验都 MUST 从
当前树重新派生（collect → 逐候选分类 → derive），MUST NOT 信任早前回合或计划期的清单与读数；
派生与解析由检查器完成（接口见 `checker-interface.contract.md`）。 (FR-003)

**C-203** 读数 MUST 按 `../data-model.md` 的 DM-006 写入 `verification.md` § Declared-branch traceability
reading（键名、取值语法与空值形态归 DM-006，本契约不复述）；三键取值 MUST 与清单（DM-004）一致，读者
MUST 无需打开清单即可判断结果。 (FR-003, QA-5)

**C-204** 不可追溯分支 MUST 以与 NEW test name 相同的方式具名上送：逐条点名分支位置（path:line）、
不可追溯原因与所引而不可解析的锚（若有），计入 `untraceable`，出现在验证记录中（DM-006 读数的
untraceable 具名列表是唯一载体；本仓无独立的门址报告制品）；
MUST NOT 静默吸收、MUST NOT 折算为通过。上送形态的机制 owner 指针：
`skills/internal/implement-feature/SKILL.md` § Test runs 与 `shared/guidelines/fast-fail.md`，
本契约不复述其规则。 (FR-004, A-05)

**C-205** 门项语义：当 `tasks.md` 含 `## Completion Gate` 章节时，读数作为该章节的一项被重校验，
`untraceable ≥ 1`、first-capture failure 或 `derive` 退出 2 的任一其他原因（参数/基线错误、台账缺失或非法、
候选未分类）MUST 使该项不通过、运行不得声明完成；此类不可派生状态 MUST 以 `declared_branch_counts=
not-evaluated (<named cause>)` 在场（DM-006），MUST NOT 折算为零。章节缺席时，读数仍 MUST
写入 `verification.md`，但不构成完成条件。既有完成条件 MUST NOT 被改写、收紧或放宽。 (FR-003, FR-004, FR-006, A-06)

**C-206** 边界形态：行为保持型移动 MUST 记为 `moved`（单列、无需锚）；纯格式等非行为候选
MUST 记为 `excluded` 并给出理由（纯测试代码按 C-104 不入候选枚举，不产生 `excluded` 记录）；
分类无把握 MUST 按 `new` 处理，MUST NOT 借分类逃逸。零新增分支时
读数 MUST 以 `declared=0 traced=0 untraceable=0` 在场。 (FR-001, A-02)

**C-207** 本特性自身的 implement 运行 MUST 自应用该读数：其实现新增的每个行为分支（含读数引入的条件规则、
门缺席分支与移动分类）MUST 引用本特性的 FR / 条款 / DM 锚，收尾 `untraceable` MUST 为 0；不可追溯项
MUST 先经上游制品补锚（requirements / contracts / data-model 修订）闭合，MUST NOT 以静默或豁免收尾。 (FR-008)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-201/C-202 | FR-001, FR-003, FR-004 | `test_declared_branch_traceability.py::test_step0_capture_and_step8_rederive` |
| C-203/C-205 | FR-003, FR-006 | `test_declared_branch_traceability.py::test_reading_slots_and_gate_semantics` |
| C-204 | FR-004 | `test_declared_branch_check.py::test_untraceable_named_escalation` |
| C-206 | FR-001 | `test_ledger_coverage_and_anchor_resolution::test_moved_and_excluded_rows` |
| C-207 | FR-008 | 自应用 run 的 `verification.md` 读数（untraceable = 0） |