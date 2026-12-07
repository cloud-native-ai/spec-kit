# Contract: stability-containment（稳定性包含性）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 行为契约（包含性判定）。以特性起始提交与冻结名字级基线为参照。

**C-601** 包含性参照 MUST 为提交 `1d6a6a8e9` 加一份在代码改动前冻结的名字级失败测试基线；规划期测得该提交处的 tests 树与当时工作树逐字节一致（EP-007，规划期前提）；闭合期的包含性判定按 C-603/C-604，不以整树相等为义务。 (FR-021/SC-008)

**C-602** 允许差异集的语义面 MUST 由被编辑的 owner 面机械导出——四份驱动参考、两个门禁引擎、roster 声明（连同其生成镜像）——并与 `git diff --name-status 1d6a6a8e9..HEAD` 比对：在 `skills/`、`shared/`、`scripts/`、`templates/`、`agents/`、`src/` 六个源根之下，任何被修改或删除的路径 MUST 属于该导出集；本特性 spec 制品、特性注册表行、test-evidence 与运行记录不在语义面内。 (FR-021)

**C-603** 集合之外，具名守卫套件的测试文件 MUST 与基线逐字节一致：`tests/contract/test_sdd_loop_driver_skill.py`、`tests/contract/test_harness_triple_structure.py`、`tests/contract/test_sdd_loop_driver_watch_iteration.py`、`tests/unit/test_loop_state_engine.py`、`tests/contract/test_loop_state_contract.py`、`tests/unit/test_audit_test_budget.py`、`tests/contract/test_checkpoint_protocol.py`。 (FR-021/SC-008)

**C-604** 漂移断言测试 MUST 读取基线提交（`git show` 取字节）并同时执行三项判定：(a) 任一守卫文件被修改即失败；(b) 六个源根下出现导出集之外的修改/删除路径即失败；(c) `tests/` 下除新增行与本特性声明的非守卫测试编辑（`tests/unit/test_pre_analyze_check.py`）之外出现改动即失败。新增测试与 fixture 是 FR-022 要求的证据面，MUST NOT 被 (b) 判为越界。 (FR-021/SC-008)

**C-605** `loop-state.py`、watcher 判定/退出码、阶段序列与哨兵字面量、重试/卡死处置、分解与快车道语义、预算槽位封闭集与既有检查严重度 MUST NOT 改变；runner 的名字级比较 MUST 显示零新增失败测试 id。 (FR-021)

**C-606** 五个门项 MUST 各有至少一条自动化测试/证据行，且只经 `scripts/bash/run-tests.sh` 运行、按失败名与冻结基线比较。 (FR-022/SC-007)

**C-607** 新驱动文本 MUST NOT 引入新的 `scan-confirmation-gates.py` 阻断命中；该扫描器的等式钉住值与其守卫测试保持不变（数值归其 owner，不在本契约复述）。 (FR-021)

**C-608** 两位复核者按本契约对同一声明 MUST 得到同一 verdict（判定可复现）。 (SC-008)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-601/C-602/C-604 | FR-021/SC-008 | 新契约测试 `test_driver_gate_batch_containment.py`：BASELINE_COMMIT + 派生集 + 漂移断言 |
| C-603 | FR-021/SC-008 | 同测试逐文件字节相等 |
| C-605 | FR-021 | 同测试 + `run-tests.sh --names-out` 名字级比较（零新增失败名） |
| C-606 | FR-022/SC-007 | 各门证据行落在 `test-evidence/` |
| C-607 | FR-021 | `test_proactive_trigger_section.py` 保持等式钉住（不改动） |
| C-608 | SC-008 | 评审阶段两位复核者的复现判定 |