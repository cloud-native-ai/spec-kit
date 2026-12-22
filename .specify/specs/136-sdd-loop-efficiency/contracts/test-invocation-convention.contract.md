# Contract: 定向测试调用约定（test-invocation-convention）

**Feature**: 136-sdd-loop-efficiency → Feature 136 SDD Loop Efficiency（SDD 循环效率）
**FR 覆盖**: FR-015, FR-016, FR-017, FR-018
**唯一 owner**: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 新增子节 **§2.9 定向测试调用约定**（两槽位测试预算与 `targeted-set-v1` owner 区）。
**调用面投影**: `stage-prompts.md` 第②段测试纪律行与 `## Test Budget Blocks`；`skills/internal/implement-feature/SKILL.md` 测试运行段；`skills/internal/create-tasks/SKILL.md` 测试任务指引；`agents/sdd-implement-coordinator.agent.md` 与 `agents/sdd-implement-executor.agent.md`。
**守卫落点**: `tests/contract/test_sdd_loop_driver_test_invocation_convention.py`（新模块）。

本契约规定调用约定的唯一 owner、选择到 runner 参数的映射、调用面投影、drift 守卫、runner 契约保留与代表性实测证据。不修改 `scripts/bash/run-tests.sh` 与 086/098 契约（FR-017）。

## 条款

- **TI-01** (single owner §2.9): 定向测试调用约定的规则正文 MUST 只定义在 `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 新增子节 `§2.9 定向测试调用约定` 一处；其他文件（含 `stage-prompts.md`、`implement-feature` / `create-tasks` 技能、两个 implement 角色模板与 docs 页）MUST 只携带 operative tokens 或明确指针（指向 §2.9），MUST NOT 复述完整选择映射表形成第二定义点。(FR-015)

- **TI-02** (selection-to-runner mapping): §2.9 MUST 定义并唯一拥有以下映射：单个测试节点或单测文件选择 MUST 经唯一入口 [[STR-007]] 的 `.specify/scripts/bash/run-tests.sh` 携带 [[STR-005]] `--serial`；一般定向小集 MUST 携带 [[STR-004]] `--workers 4`；全量槽位（implement 起点 `baseline` 与 review 后 `closure`）MUST 保持 [[STR-006]] `run-tests.sh --full --names-out` 的默认并行形态且不显式加 worker 标志；调用形态 MUST 只消费既有参数面，不新增 runner 参数或配置项；不得借定向之名跑全量或把全量槽位降级为定向小集。(FR-015)

- **TI-03** (runner parameter reality and unchanged semantics): 约定 MUST 引用既有 runner 真实参数面：`--workers <N|auto>`（[[STR-012]]，缺省 `auto` 解析为 `-n <effective> --dist load`）、`--serial`、`--full`、`--names-out`；`scripts/bash/run-tests.sh` 的默认并行形态、`--serial` 一等串行、嵌套 `PYTEST_XDIST_WORKER` 串行、无 xdist 完整串行回退、fast/full 分档与 `excluded_slow=` 计数、`slow` marker 语义、`--workers` 畸形值 exit 2、不加重复 `--dist`、退出码 0/1/2、`--names-out` 单一排序去重失败名清单语义 MUST 保持不变；`SPECKIT_PYTHON` 仍是唯一解释器入口。(FR-015, FR-017)

- **TI-04** (caller surfaces carry operative tokens or explicit pointer): 调用面闭集 MUST 各携带 [[STR-004]] / [[STR-005]] 的 operative tokens 或指向 §2.9 的明确指针：`stage-prompts.md` 第②段测试纪律行与 `## Test Budget Blocks`；`skills/internal/implement-feature/SKILL.md` 测试运行段（`Test runs — the runner is the only entry` 附近）；`skills/internal/create-tasks/SKILL.md` 测试任务指引（`Tests Are Constitution-Driven` / 测试任务段）；`agents/sdd-implement-coordinator.agent.md` 与 `agents/sdd-implement-executor.agent.md` 的 Workflow 测试行；所有调用面 MUST NOT 包含裸解释器级测试命令（裸测试 CLI 或 `-m` 模块入口），且 MUST NOT 改写既有 `run-tests.sh` 唯一入口行。(FR-016)

- **TI-05** (drift guard module): 新 contract 模块 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` MUST 逐面断言 owner §2.9 存在且含 TI-02/TI-03 的 operative tokens（`--workers 4`、`--serial`、`run-tests.sh --full --names-out`、`SPECKIT_PYTHON`、`--workers <N|auto>`）与映射语义；逐面断言 5 个调用面各含 operative tokens 或 §2.9 指针；任一处漂移、缺失或引入裸解释器测试命令 MUST 使具名测试转红。(FR-016, FR-018)

- **TI-06** (stage-prompts compatibility constraints): 向 `stage-prompts.md` 写入调用约定投影 MUST 保持兼容：G5 五行逐字保留（`test_c7_g5_discipline_lines_inlined`）；三段骨架章节与无占位符（`test_c10_*`）；c11 自包含邻接（新增含 `MUST` 的行与含 `.specify/` 的行不得形成 `MUST[^.]*\.specify/` 邻接上下文）；`run-tests.sh`+`baseline-failed.txt` 与 `run-tests.sh`+`final-failed.txt` 的行各恰 1 条（新增第②段/预算块投影行不得包含这两个文件名）；两个既有 stage-prompts SHA-256 钉值 MUST 同趟以新内容新哈希重钉且断言结构不变。(FR-004, FR-016, FR-021)

- **TI-07** (runner, 086/098 contracts and pinned tests untouched): `scripts/bash/run-tests.sh` MUST 零改动；`.specify/specs/086-efficient-test-execution/contracts/runner-contract-086.contract.md`（C-001…C-016）与 `.specify/specs/098-suite-speed-optimizations/contracts/{tier-selection,parallel-consistency}.contract.md` MUST 零改动；钉住测试 `tests/contract/test_run_tests_runner_contract.py`、`test_suite_tier_contract.py`、`test_parallel_consistency_contract.py`、`test_test_entry_guard.py` MUST 不被修改或削弱且保持全绿；`tests/contract/test_sdd_loop_driver_efficiency.py` 既有 TB/PC/PD/DI 断言 MUST 保持绿。(FR-017, FR-021)

- **TI-08** (representative subset readings in implement): implement 阶段 MUST 经唯一入口 `scripts/bash/run-tests.sh` 记录固定代表性子集读数（本 plan 不运行）：一般定向小集 `tests/contract/test_reanchoring_contract.py` + `tests/contract/test_sdd_workflow_removed.py`（2 文件 8 个 fast-tier 节点）比较默认调用与显式 [[STR-004]] `--workers 4`；单测/单文件 `tests/contract/test_reanchoring_contract.py::test_owner_document_carries_both_concepts_and_the_tiers`（或该文件 4 节点）比较默认调用与显式 [[STR-005]] `--serial`。每次记录 MUST 含命令、结果集、退出码、runner mode 行显示的 worker 数（≤4 或串行 1）与耗时对比；判据是结果集/退出码一致且 worker 数受控；MUST NOT 把耗时写成绝对阈值或把耗时读数当门槛；E3 行字段按 `efficiency-model.md` §2.4 记录。(FR-018)

- **TI-09** (direction 4 mutation drill): 实现阶段 MUST 记录至少一次方向 4 变异演练：从 owner §2.9 或任一调用面移除 `--workers 4` / `--serial` / `§2.9` 指针之一使 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` 至少一条具名测试转红，恢复后转绿；记录命令、rc、失败测试名与恢复后 `git diff` 为空。(FR-018, FR-021)

- **TI-10** (scope boundaries and docs): 本方向 MUST NOT 修改 `templates/commands/` 与 per-tool 命令副本、不新增技能或 `/speckit.*` 命令、不改 `.specify/glossary.md`；`docs/reference/skills/sdd-loop-driver.md` 只在既有节内补摘要/指针（不新增 H2）；新增文本 MUST 客户端中性且不新增 `KNOWN_DEBT` 豁免；镜像投影由 `sync-mirrors.py` 生成，不手改 `.specify/` 镜像。(FR-019, FR-020, FR-022, FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| TI-01 / TI-02 | FR-015 | owner §2.9 条款文本断言 + 映射语义断言 |
| TI-03 | FR-015, FR-017 | runner 参数现实与默认行为零改动断言 |
| TI-04 | FR-016 | 调用面投影 tokens/指针断言 |
| TI-05 | FR-016, FR-018 | drift 守卫与变异红跑 |
| TI-06 | FR-004, FR-016, FR-021 | stage-prompts 兼容断言与哈希重钉约束 |
| TI-07 | FR-017, FR-021 | runner/086/098 契约与钉住测试零改动且绿 |
| TI-08 / TI-09 | FR-018, FR-021 | 代表性子集默认/显式读数记录 + 变异演练记录 |
| TI-10 | FR-019, FR-020, FR-022, FR-023 | 范围/客户端中性/镜像/docs 指针扫描 |
