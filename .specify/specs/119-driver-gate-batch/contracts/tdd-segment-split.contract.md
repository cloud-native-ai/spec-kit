# Contract: tdd-segment-split（TDD 重段切包规则）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 结构契约（纯文档）。唯一编辑面是 `dispatch-recipes.md` § 阶段子代理预算与分段。

**C-201** `dispatch-recipes.md` §「阶段子代理预算与分段」 MUST 新增恰好一条切段规则：TDD 重的阶段把包边界放在「测试写作」与「实现 + 转绿」之间，并按任务行 × 实测回合数为每段定 `run-turn-budget`，替代再次上调阶段级常数。 (FR-006)

**C-202** 该规则 MUST 以指针引用 TDD 顺序 owner（`.specify/constitution.md` § IV 与 `skills/internal/implement-feature/SKILL.md` Step 6），MUST NOT 复述或重排 TDD 阶段顺序。 (FR-006)

**C-203** 该规则 MUST NOT 复制阶段级 `run-turn-budget` 常数、包边界数字或分解检查的更严格上限；这些事实保留在各自既有 owner（阶段执行角色族 `agents/sdd-<stage>-<role>.agent.md`、`skills/external/sdd-loop-driver/scripts/wp-gate.py`）。 (FR-006/FR-007)

**C-204** 门② MUST 不改变任何脚本与 agent 模板；阶段级常数、包边界 owner、阶段序列、哨兵、重试/卡死处置、分解与快车道语义逐字不变。 (FR-007)

**C-205** 结构契约测试 MUST 抽取预算与分段节，断言新规则只在该节出现（对驱动参考做散落守卫），并钉住其不得改变的既有常数与边界字面量。 (FR-008)

**C-206** `dispatch-recipes.md` 的源与 `.specify` 镜像 MUST 字节一致；镜像由 `sync-mirrors.py` 再生成，never hand-edited。 (FR-008)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-201/C-202/C-203 | FR-006 | 新结构契约测试 `test_dispatch_recipes_tdd_segment.py`：节抽取 + 散落守卫 + owner 指针断言 |
| C-204 | FR-007 | 该测试同时断言脚本/agent 模板零改动（`git diff` 面） |
| C-205 | FR-008 | 同上，含既有常数字面量钉住 |
| C-206 | FR-008 | `tests/contract/test_mirror_parity_suite.py` + 本地字节断言 |