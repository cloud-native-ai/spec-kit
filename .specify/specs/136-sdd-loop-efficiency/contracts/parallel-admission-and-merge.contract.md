# Contract: 写包并行准入、WG-19 与纯证据/文档小包合并（parallel-admission-and-merge）

**Feature**: 136-sdd-loop-efficiency → Feature 136 SDD Loop Efficiency（SDD 循环效率）
**FR 覆盖**: FR-009, FR-010, FR-011, FR-012, FR-013, FR-014
**运行时 owner**: `skills/external/sdd-loop-driver/references/decomposition-model.md` §13（调度）与 §15（独立校验）；确定性门：`skills/external/sdd-loop-driver/scripts/wp-gate.py`；门契约 owner：`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`；闭集事实 owner：`shared/declarations/facts/serial-reason.yaml`、`concurrency-slot-and-reserve.yaml`、`effective-concurrency.yaml`。
**守卫落点**: 既有 `tests/unit/test_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_coordination.py` + 新模块 `tests/contract/test_sdd_loop_driver_package_merge.py`。

本契约规定写包并行准入判据、串行具名理由与读数、WG-19 门检、真实执行形态报告、纯证据/文档小包合并闭判据与每包独立校验保留。不修改 070 的 WP/SD/VI 契约与 093 并发闭集。

## 条款

- **PA-01** (parallel admission predicate): `decomposition-model.md` §13 MUST 定义可判定的写包并行准入：当阶段存在 ≥2 个就绪写包——每个包的 `depends_on` 均已有 ledger `verdict=pass` 与证据指针、`owned_paths` 文件级两两不相交、存在合法 fork/subprocess 进程承载（宿主 in-process subagent 不计）且槽位预算扣除 `verifier_reserve` 后允许（既有 `concurrency-slot-and-reserve.yaml` 公式）——driver MUST 选择 `write_isolation=worktree`（[[STR-001]]）经既有 `worktree-per-write-line`（[[STR-008]]）/child line + 集成队列在既有 `slot_cap` 内并发调度，并记录实际 `requested` / `effective` / `effective_reason` 读数（`effective` > 1）；MUST NOT 新增调度器、队列、registry 或第二所有权模型。(FR-009)

- **PA-02** (serial carries named closed reason and evidence): [[STR-002]] `shared-tree` 串行/write-alone（[[STR-013]]）仅限写域相交、依赖未满足、宿主不能并行、预算 reserve 不足、单单元/不可拆等封闭情形；MUST 记录 `shared/declarations/facts/serial-reason.yaml` 闭集内 `serial_reason_code`（既有 6 码：`dependency-edge` / `write-conflict` / `host-no-parallel` / `budget-reserve` / `single-unit` / `mechanism-not-yet-landed`；本特性不新增码值）、该码声明的证据形态与非空证据（`serial_reason_evidence`），以及 `requested` / `effective` / `effective_reason` 三元组；MUST NOT 沉默串行或编造理由码。(FR-009, FR-011, FR-019)

- **PA-03** (write_isolation closed values and pattern semantics unchanged): `write_isolation` 保持闭集 `shared-tree`（缺省）/ `worktree`；写包并发语义由 `write_isolation` 字段表达，`pattern` 保持既有闭值 `parallel|serial|iteration`；写包不得 `pattern=parallel`（WG-10/WG-11 只读语义不变）；`write_isolation=worktree` 且 `pattern` 取既有合法值（`serial` / `iteration` 等）的并发计划被接受。(FR-009)

- **PA-04** (truthful execution-shape reporting, C-074): 实际执行形态 MUST 按 C-074 如实报告：driver 在状态脊/ledger/checkpoint/收尾报告记录真实 `requested` / `effective` / `effective_reason` 与（若串行）串行理由码及其证据形态；不得把串行运行呈现为并发；C-069（逐阶段覆盖不继承）、C-070（逐单元读数）、C-071（每次派发携带能力裁决与槽位上限）、C-073（先划分后派发）、C-074（真实执行形态）的既有钉住测试 MUST 保持绿且不削弱。(FR-011)

- **PA-05** (WG-19 in gate and owner contract): `skills/external/sdd-loop-driver/scripts/wp-gate.py` MUST 新增 **WG-19**（[[STR-009]]，parallel admission，blocking reject）并同步 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 标题与条款族为 `WG-01…WG-19`（追加 WG-19 条款）；WG-19 MUST 在 `--check plan` 执行，并在 `--check preflight`（先跑 plan checks）自动覆盖；触发条件为 `decision=decomposed` 且存在 ≥2 个 `kind=write` 包在依赖 DAG 中两两独立（无直接/传递依赖路径）且 `owned_paths` 文件级两两不相交，而有效 `write_isolation` 非 [[STR-001]]（缺省/shared-tree）；此时计划 MUST 携带 `serial_reason.yaml` 闭集内 `serial_reason_code` 与非空 `serial_reason_evidence`，否则 MUST 输出 finding 码 `serial-unjustified`（[[STR-010]]）并以 exit 1 reject；门禁 MUST 保持 stdlib-only、零派发、不写脊/计划、退出码 0/1/2；既有 WG-01…WG-18 行为、finding 码与 `pattern=parallel` 只读语义 MUST 不变。(FR-010)

- **PA-06** (WG-19 closed-set membership read from fact owner): WG-19 的串行理由码成员集 MUST 从 `shared/declarations/facts/serial-reason.yaml` 读取（经 `--repo` 相对路径，stdlib 最小解析，不内嵌第二份码字面量）；候选条件触发而该 fact 不可读或解析为空 MUST 视为无法求值的输入错误（exit 2，`decomposition-unavailable`），MUST NOT 静默放行；`serial_reason_code` 越界、缺失、非字符串或 `serial_reason_evidence` 缺失/空串 MUST 产出 `serial-unjustified`（其 `detail` 稳定可区分并点名候选包对/缺失字段）；合法 `write_isolation=worktree` 并发计划与合法闭集理由串行计划 MUST 被接受；非 `decomposed` 计划与不满足“≥2 独立且写域不相交写包”的计划 MUST 不受 WG-19 影响。(FR-010)

- **PA-07** (WG-19 guard and fixture updates): WG-19 正反夹具与变异测试 MUST 并入 `tests/unit/test_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_gate.py` 与 `tests/contract/test_sdd_loop_driver_wp_coordination.py`，至少覆盖：共享树无理由拒绝 `serial-unjustified`（rc 1）、闭集理由+非空证据接受（rc 0）、`write_isolation=worktree` 接受（rc 0）、越界码拒绝、空证据拒绝、fact 缺失 exit 2、preflight 同时报告 WG-19、`pattern=parallel` 含写包仍按 WG-11 拒绝（WG-19 不替换 WG-11）、既有 WG-01…WG-18 用例保持。既有 `_write_pair(overlap=False)` 夹具（`tests/unit/test_wp_gate.py`）MUST 同趟补 `write_isolation: "worktree"` 以保持 `test_preflight_admits_a_covered_plan` 的 admit 断言强度；`tests/contract/test_sdd_loop_driver_wp_coordination.py` 的既有 SD/VI/FN/WG 断言 MUST 不削弱；至少一次删除/反转 WG-19 检查的变异 MUST 使具名测试转红。(FR-010, FR-014, FR-021)

- **PA-08** (merge whitelist and admissibility): `decomposition-model.md` §13（切包规则）MUST 定义纯证据/文档型小包的封闭合并判据与闭白名单：纯证据/文档写包 = `kind=write` 且全部 `owned_paths` 归一化后位于当前特性 spec 目录 `.specify/specs/<feature-spec-dir>/` 或文档树 `docs/` 下，且不含 `src/`、`tests/`、`templates/`、`agents/`、`skills/`、`scripts/`、`shared/` 或 `.specify/{shared,skills,agents,scripts,templates}/` 写路径；同阶段 ≥2 个此类包，在合并后仍满足既有单包有界上限（`bounded_by` 求和满足 WG-09 上限：`tasks` ≤8、`clauses` ≤40、正整数；`max_turns` 在 1..500）、不引入依赖环且输出覆盖不破时，MUST 合并为更少的有界包：`required_outputs` 与 `outputs` 逐一枚举全部原输出、`owned_paths` 取并集、`depends_on` 取并集且消除合并内部依赖；任一原包含白名单外写路径、合并越界或成环 MUST NOT 合并；合并只在切包阶段由 driver 提示逻辑执行，MUST NOT 新增运行时引擎或脚本。(FR-012, FR-019)

- **PA-09** (one independent verifier and E6 verdict per resulting package): 即使包由合并产生，每个结果包 MUST 仍由恰好一个与执行者隔离的全新上下文 verifier 校验（§15 / VI-01 语义不变），按既有 E6 schema 写出 attempt-scoped verdict（`checks[]` 覆盖全部验收准则、`evidence_refs[]` 完整）；verdict 缺失/不可读/畸形/歧义仍判 fail；MUST NOT 以一次 verifier 跨多个未合并包替代逐包校验，MUST NOT 以包自报/哨兵推断成功，MUST NOT 引入第二 verdict 位置或批量 verifier 载体；VI-01…VI-06 与 SD-09…SD-12 既有测试 MUST 保持绿。(FR-013)

- **PA-10** (merge deterministic model and guard): 新 contract 模块 `tests/contract/test_sdd_loop_driver_package_merge.py` MUST 以自包含的 test-only 确定性模型（不新增运行时脚本）验证：3 个纯文档/证据小包合并为 1 个有界包且 `required_outputs`/`outputs` 枚举全部原输出、`owned_paths` 为并集、verifier 派发数严格小于原包数且每结果包恰 1 个 verifier 与覆盖全部准则的 E6 verdict 夹具；含源码/测试/模板/代理/技能/脚本/shared 写路径（或 `.specify/{shared,skills,agents,scripts,templates}/`）的夹具不合并；越界（超 WG-09/`max_turns` 上限）或成环夹具不合并；verdict 缺失/畸形/歧义判 fail；并断言 §13/§15 文本含白名单、有界、无环、输出枚举与每包一 verifier 规则指针。(FR-012, FR-013)

- **PA-11** (owner wiring and pointers): 方向 3 接线 MUST 同步：`decomposition-model.md` §12 增列 WG-19（[[STR-009]]）指针、§13 定义并行准入与合并判据、§15 语义保持并明示合并包仍恰一独立 verifier；`dispatch-recipes.md` § 阶段子代理预算与分段仅加引用 owner 的指针（不复写闭集）；`docs/reference/skills/sdd-loop-driver.md` 与 `SKILL.md` 摘要面仅补指针；093 并发闭集（`serial-reason.yaml` / `concurrency-slot-and-reserve.yaml` / `effective-concurrency.yaml`）与既有 WP/SD/VI 契约保持只读引用、不复制值域。(FR-014, FR-019)

- **PA-12** (no new mechanism; scope guard): 本方向 MUST NOT 新增调度器、队列、registry、第二所有权模型、第二 ledger 或第二校验机制；`serial-reason.yaml` 闭集 6 码、`concurrency-slot-and-reserve.yaml` 的 `slot_cap_default`/`verifier_reserve` 与 `effective-concurrency.yaml` 的三元组字段 MUST NOT 被扩张或复制；`templates/`、`scripts/bash/run-tests.sh` 与 093 契约文件 MUST NOT 被本方向修改；本线 136 自身 implement 受同一并行准入与合并规则约束。(FR-009, FR-014, FR-019, FR-022)

- **PA-13** (client-neutral and docs-pointer discipline): 新增/修改的 shipped 文本与 `wp-gate.py` 注释 MUST 保持客户端中性（不出现 `Feature NNN`、`req/requirement NNN`、`.specify/specs/NNN-`、`.specify/features/NNN`、绝对工作区路径或本线 ID；不新增 `KNOWN_DEBT` 豁免）；`wp-gate.py` 的既有 CLI 语法与 `--help` 接口契约不变；docs 更新仅摘要与指针，不复制规则正文。(FR-020, FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| PA-01 / PA-02 / PA-03 | FR-009（PA-02 兼 FR-011/FR-019） | 准入判据与串行理由闭集文本断言 + 三元组字段 |
| PA-04 | FR-011 | C-074 如实报告与既有测试保持 |
| PA-05 / PA-06 | FR-010 | WG-19 正反夹具（shared-tree 无理由/越界/空证据/缺 fact/工作树/合法理由/preflight/WG-11 保留） |
| PA-07 | FR-010, FR-014, FR-021 | 三个既有 WP 测试文件新增用例 + 夹具 `write_isolation` 更新 + 变异红跑 |
| PA-08 / PA-09 / PA-10 | FR-012, FR-013（PA-08 兼 FR-019） | 合并闭白名单/有界/无环/输出枚举夹具 + 每结果包恰一独立 verifier/E6 覆盖与失败判 fail + test-only 模型 |
| PA-11 | FR-014, FR-019 | owner 接线与指针 + 闭集只读引用 |
| PA-12 | FR-009, FR-014, FR-019, FR-022 | 无新机制/范围边界扫描 |
| PA-13 | FR-020, FR-023 | 客户端中性/docs 指针/接口契约不变 |
