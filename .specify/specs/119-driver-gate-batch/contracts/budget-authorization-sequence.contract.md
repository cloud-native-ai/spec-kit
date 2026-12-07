# Contract: budget-authorization-sequence（预算授权序列）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 行为契约（审计引擎 + 记录写面）。旧裁决不变；无新增存储。

**C-401** 测试预算记录 MUST 以追加式有序序列 [[STR-004]] 承载授权：每次授权在状态脊既有 `<!-- test-budget:begin/end -->` 围栏内追加一行 JSON，携带判别键 `kind: authorizations`、`seq`（正整数，在授权行之间严格递增）、`date`（ISO-8601 日期）、`scope`（对象，唯一字段 `selection`：非空字符串，点名测试选择面）、`slots`（非空数组，唯一槽位集，成员都在封闭槽位集内）与 `source`。 (FR-014)

**C-402** 最新授权 MUST 是 `seq` 严格最大的那条；`seq` 冲突时审计 MUST NOT 以时间戳或行序猜测最新。 (FR-014)

**C-403** 两条授权 `seq` 相同或倒序 MUST 被点名违规；成员缺 `date`、`scope`（或 `scope.selection` 缺失/为空）、`slots` 或 `source`（或含封闭集之外的 slot 值）同样 MUST 被点名违规。违规以成员为单位命名（`authorization seq N: <problem>`）；MUST NOT 静默忽略，MUST NOT 回退到更窄的前一条授权。 (FR-016)

**C-404** 遗留单值字段 `test_budget_after_baseline` 在没有任何授权行时 MUST 被读作一条隐式授权（seq 1），该隐式授权不施加限制（不引入新违规），并在摘要中以 `implicit` 报告；遗留 fixture 的既有裁决逐字保持。 (FR-015)

**C-405** 授权序列与遗留字段同时存在时，携带遗留字段的行 MUST 带有指明派生来源的遗留标记（如 `legacy: true` 与 `derived_from_seq: <n>`）；缺标记 MUST 是一条点名违规——遗留值 MUST NOT 在序列旁无标记地继续声称预算。 (FR-014)

**C-406** 存在授权序列时，审计 MUST 按最新授权判定预算合规：每条账本行的 `slot` MUST 属于该授权行顶层 `slots` 声明的槽位集（唯一判定集）；越出授权的行 MUST 被点名违规（行与最新 seq 同时点名）。既有账本规则与其严重度逐字不变。 (FR-015)

**C-407** 输出只做加法：既有 `slots=…` / `stages=…` 行与 status/reason 形态不变；新增一条摘要行报告 `<授权条数> latest=<seq|implicit|none>`。 (FR-015/FR-017)

**C-408** 序列 MUST 落在既有预算围栏内（不新增围栏、存储、台账或 slot 值）；写面仍是 `stage-prompts.md` § Test Budget Blocks，该节 MUST 指示后续授权追加授权行。 (FR-017)

**C-409** `skills/external/sdd-loop-driver/scripts/loop-state.py` MUST 保持逐字节不变，其只读契约测试保持绿色；审计直接读取记录，不新增只读暴露。 (FR-017)

**C-410** 退出语义不变：审计失败 = 退出 1 并点名成员；输入/解析错误 = 退出 2；通过 = 退出 0。 (FR-015)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-401/C-402 | FR-014 | 新单元测试 `test_audit_budget_authorizations.py`：两授权严格递增 + latest 判定 |
| C-403 | FR-016 | 畸形成员（缺字段 / 重复 seq / 倒序 / 越界 slot）逐项点名 |
| C-404/C-405 | FR-015/FR-014 | 遗留单值隐式读取（裁决不变）+ 无标记并存的违规 |
| C-406/C-407 | FR-015 | 越出最新授权的账本行点名 + 摘要行在场 |
| C-408/C-409 | FR-017 | 围栏单面断言 + `tests/contract/test_loop_state_contract.py` 逐字节基线 |
| C-410 | FR-015 | 既有审计用例零改动全绿（`tests/unit/test_audit_test_budget.py` 逐字节不变）；新序列用例落在新文件 |