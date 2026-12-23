# Data Model: 136-sdd-loop-efficiency — 逻辑实体、不变量与校验规则

**Feature**: 136-sdd-loop-efficiency（SDD Loop Efficiency / SDD 循环效率）
**Stage**: plan（Phase 1 设计模型）
**Owner 约定**: 本文件定义本特性的逻辑实体与校验规则；写入磁盘的格式 owner 仍是各既有文档/脚本/事实（表内显式引用，不复述其值域表）。

## 实体总览

```text
E-1 Stage-Prompt Discipline Set ──guarded by──▶ Guards (E-8)
E-2 Driver Context Budget Policy ──writes──▶ E-3 Handoff Record (spine fence) ──consumed by──▶ loop-state.py
E-4 Watch Late-Delivery Re-derivation ──feeds──▶ U4/U5 routing
E-5 Write-Package Admission Decision ──validated by──▶ E-7 WG-19 Plan Fields & Finding
E-6 Serial Reason Declaration (existing fact) ──owner of──▶ E-5 / E-7
E-9 Package Merge Set ──verified by──▶ E-10 Independent Verifier Verdict (existing E6)
E-11 Targeted-Test Invocation Convention ──projected to──▶ E-8 Guards
E-12 Evidence & Verification Reading ──records──▶ E-8 / E-11
```

## E-1 — Stage-Prompt Discipline Set（阶段提示词纪律集）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `owner_path` | path | yes | `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段代码围栏块（唯一运行时 owner，PD-01） |
| `categories[]` | enum[] | yes | 封闭五类：`no-fragmented-shell-reads` / `prefer-native-or-batch-read` / `merge-same-batch-reads` / `read-only-required-lines` / `single-gate-after-writes`（PD-02） |
| `source_pointer` | path | yes | `.specify/shared/guidelines/token-efficiency.md`（摘要优先/升级阶梯；不复制阈值表，PD-03） |
| `dispatch_carry` | boolean | yes | 恒为 `true`：三段骨架每次派发原样携带第②段（PD-04） |
| `adjacent_surfaces[]` | path[] | yes | `dispatch-recipes.md` § 阶段子代理预算与分段、`decomposition-model.md` 分解提示面、`agents/sdd-*.agent.md`、共享 workflow 指引——只允许指针/受守卫短投影（PD-04） |
| `guard_module` | path | yes | `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py`（PD-05） |
| `mutation_ids[]` | string[] | yes | 每个类别对应一个变异锚（删除该类 → 至少一条具名测试红，PD-07） |

## E-2 — Driver Context Budget Policy（driver 上下文预算策略）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `owner_path` | path | yes | `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约新增子节（CB-01） |
| `runtime_pointer_path` | path | yes | `skills/external/sdd-loop-driver/SKILL.md` `## Hard Requirements` 第 17 条（CB-01） |
| `forbidden_reads[]` | enum[] | yes | `raw-*.jsonl`、大 `log-*.log`、整份 evidence 原文（CB-02） |
| `allowed_sources[]` | enum[] | yes | 脚本摘要、verdict 计数/失败名、`git diff --stat`、`loop-state.py --action snapshot` 字段投影（CB-03, CB-04） |
| `output_ceiling_owner` | path | yes | `.specify/shared/guidelines/token-efficiency.md` § 小文件阈值；数值不在此处定义（CB-03） |
| `threshold_percent` | integer | yes | `80`（单点定义于 `state-awareness.md` 该子节；guard 钉字面量与触发语义，CB-05） |
| `compaction_trigger` | boolean | yes | 恒为 `true`：宿主压缩事件与 80% 谁先到谁触发（CB-05） |
| `client_neutral` | object | yes | `{client_specific_fields_required: false, unobservable_fallback: "stage-or-package-boundary-checkpoint"}`；不得要求 `context_usage_ratio` 等字段（CB-06） |
| `handoff_state` | literal | yes | `reentry-required`（[[STR-003]]，CB-10） |
| `check_spine_points[]` | enum[] | yes | `before-U2-dispatch` / `before-writing-stalled` / `before-writing-reentry-required`（CB-08） |
| `retention_rules[]` | enum[] | yes | 保留运行中子进程身份、不重派已完成阶段、不建第二存储/台账/daemon（CB-09） |

## E-3 — Handoff Record（状态脊交接记录）

写入位置：既有状态脊 fenced 机读段（`<!-- loop-state:begin -->` … `<!-- loop-state:end -->`），校验器：`skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine`。

| Field | Type | Required | Constraint |
|-------|------|----------|------------|
| `spine_schema` | literal | yes | `v1`（`schema-unsupported` 若异） |
| `spine_state` | literal | yes | `reentry-required`（[[STR-003]]） |
| `spine_stage` | enum | yes | 八阶段之一：`requirements` / `clarify` / `plan` / `tasks` / `checklist` / `analyze` / `implement` / `review` |
| `spine_attempt` | integer | yes | 非负整数（`invalid-integer` / `negative-attempt`） |
| `spine_last_verdict` | enum | yes | watcher 判定集：`RUNNING` / `DONE` / `INCOMPLETE` / `ANOMALY` / `FAILED` / `DEAD` / `TIMEOUT` / `NO_SIGNAL`；`reentry-required` 不触发 `verdict-state-conflict` |
| `spine_evidence` | string | yes | 逗号分隔、至少一个非空指针（`invalid-evidence` 若空项） |
| `spine_next_action` | string | yes | [[STR-011]]，driver 交接必填；**不在** `check-spine` 逐状态必填集合内（该集合只有 schema/state/stage/attempt/last_verdict/evidence 六键），校验器按未知 `spine_*` 键保留且不报违规（`non-spine-key` 只对非 `spine_` 前缀键） |
| `spine_*`（其他） | string | no | 未知 `spine_*` 键原样保留；空值触发 `empty-value` |

**Validation / state transitions**:
- 合法夹具（CB-12a）必须经真实 `loop-state.py --action check-spine` 得 `rc=0`、`result=pass`、`reason=valid`、`violations=[]`。
- 缺任一必填键 → `missing-required-field`；`next_action` 而非 `spine_next_action` → `non-spine-key`；空值 → `empty-value`；退出码 1、`result=failed`。
- 交接不改变既有 `SPINE_STATE_VALUES`（5 值）或 `VIOLATION_CODES`（23 码）封闭集；不新建状态存储。

## E-4 — Watch Late-Delivery Re-derivation（晚到 watcher 结果重导）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `trigger` | enum | yes | `late-tool-result` / `host-deto-background` / `window-expired` |
| `commands[]` | string[] | yes | `watch-target.sh --once` 最终快照 + `loop-state.py --action snapshot` 权威状态重导（CB-11） |
| `routed_outcome` | enum | yes | `DONE` / `INCOMPLETE` → U4；`ANOMALY` / `FAILED` / `DEAD` / `TIMEOUT` / `NO_SIGNAL` → U5；`RUNNING` → 重入窗口 |
| `forbidden_inferences[]` | enum[] | yes | 不把晚到终态误判为超时；不因窗口到期伪判完成；不把 `TIMEOUT` 当杀进程许可 |
| `preserved_literals[]` | enum[] | yes | HR4 / HR5 / HR9 原文 + watcher 判定与退出码 10–16 不变 |

## E-5 — Write-Package Admission Decision（写包并行准入裁决）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `ready_packages[]` | wp_id[] | yes | 每个 `depends_on` 在 ledger 有 `verdict=pass` + 证据指针（既有 SD-02） |
| `owned_paths_disjoint` | boolean | yes | 文件级两两不相交（按 064 归一化 + 文件级域；PA-01） |
| `legal_carrier` | enum | yes | `fork` / `subprocess`（合法进程承载）；`in-process` 恒不计 |
| `budget_allows_parallel` | boolean | yes | `min(slot_cap, ceiling, remaining_budget) - verifier_reserve >= 2`（既有事实公式） |
| `write_isolation` | enum | yes | 输出：满足前四条件 → `write_isolation=worktree`（[[STR-001]]，经 [[STR-008]]）；否则 `shared-tree`（[[STR-002]]） |
| `serial_reason_code` | string | conditional | 仅 `shared-tree` 串行时必填；成员为 `serial-reason.yaml` 闭集 6 码之一 |
| `serial_reason_evidence` | string | conditional | 非空，遵循该码声明的 `evidence_form` / `evidence_requirement` |
| `reading` | object | yes | `{requested, effective, effective_reason}`（`effective-concurrency.yaml`；缺失区间记 `not_evaluated`，三元组同时记录） |
| `pattern` | enum | yes | `parallel|serial|iteration`；写包不得 `parallel`（WG-10/11 不变） |

## E-6 — Serial Reason Declaration（既有闭集事实，只读引用）

- 唯一 owner：`shared/declarations/facts/serial-reason.yaml`（运行时镜像 `.specify/shared/declarations/facts/serial-reason.yaml`）。
- 本特性只读消费其 6 码与 `evidence_form` / `evidence_requirement`：`dependency-edge` / `write-conflict` / `host-no-parallel` / `budget-reserve` / `single-unit` / `mechanism-not-yet-landed`；不新增码值、不复制其值域表到代码；WG-19 经最小 stdlib 解析读取 `statement.codes[].code`。

## E-7 — WG-19 Plan Fields & Finding（WG-19 计划字段与发现）

| Field | Type | Required | Constraint |
|-------|------|----------|------------|
| `serial_reason_code` | string | conditional | `decision=decomposed` 且满足 WG-19 候选条件（≥2 个 kind=write 包在依赖 DAG 两两独立且 owned_paths 文件级两两不相交）且有效 `write_isolation != worktree` 时必填；必须属于 E-6 闭集 |
| `serial_reason_evidence` | string | conditional | 同上条件下必填且非空字符串 |
| `write_isolation` | enum | no | 缺省按 `shared-tree`；合法值 `shared-tree` / `worktree` |
| finding `serial-unjustified` | object | conditional | `{code: "serial-unjustified", wp_id: null, detail: "<stable text naming candidate pair and missing/invalid field>"}`；blocking reject → `verdict=reject`、exit 1 |

检查点：`--check plan` 执行 WG-19；`--check preflight` 先跑 plan checks 自动覆盖；`decision != decomposed` 或无候选对时零 finding；fact 不可读/解析为空且候选条件触发 → exit 2（`decomposition-unavailable`）；不改变 WG-01…WG-18 行为、finding 码、确定性排序或“不写脊/不写计划”边界。

## E-8 — Verification Guard Set（确定性守卫文件集）

| Guard module | Covers | Read targets |
|---|---|---|
| `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` | PD-01…PD-09 | `stage-prompts.md` 第②段；相邻 surface 禁止二次定义扫描 |
| `tests/contract/test_sdd_loop_driver_context_budget.py` | CB-01…CB-14 | `state-awareness.md` 生命周期节、`SKILL.md` HR；真实 `loop-state.py --action check-spine` 夹具；`snapshot`/`recover` dry-run |
| `tests/contract/test_sdd_loop_driver_package_merge.py` | PA-08…PA-10 | `decomposition-model.md` §13/§15；test-only `merge_packages()` 模型；E6 verdict 夹具 |
| `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` | TI-01…TI-10 | `efficiency-model.md` §2.9 + 5 个调用面 |
| 既有 `tests/unit/test_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_coordination.py` | PA-05…PA-07 | WG-19 门检/契约/投影；既有 `_write_pair(overlap=False)` 夹具补 `write_isolation: "worktree"` |
| 既有 `tests/integration/test_skill_delegation_postprocessing.py`、`tests/contract/test_skill_delegation_owner_contract.py` | PD-06, TI-06 | 两处 stage-prompts SHA-256 新值重钉（断言结构不变） |

## E-9 — Package Merge Set（纯证据/文档小包合并集）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `source_packages[]` | package[] | yes | 同阶段 ≥2 个 `kind=write` 包 |
| `whitelist` | object | yes | 归一化 `owned_paths` 全部位于 `.specify/specs/<feature-spec-dir>/` 或 `docs/` 下；不含 `src/`、`tests/`、`templates/`、`agents/`、`skills/`、`scripts/`、`shared/`、`.specify/{shared,skills,agents,scripts,templates}/`（PA-08） |
| `bounded_ok` | boolean | yes | 合并后 `bounded_by` 求和满足 WG-09（`tasks` ≤8、`clauses` ≤40、正整数）且 `max_turns` 1..500 |
| `acyclic_ok` | boolean | yes | 合并不引入依赖环（`depends_on` 并集去除合并内部依赖） |
| `merged_package` | object | conditional | 合并时：`required_outputs`/`outputs` 逐一枚举全部原输出；`owned_paths` 取并集；`bounded_by` 求和；产出 `max_turns` 在界内 |
| `verifier_count` | integer | yes | 结果包数 = 原包数（不合并）或严格小于原包数（合并）；每个结果包恰 1 个 fresh-context verifier（PA-09） |
| `decision` | enum | yes | `merge` / `no-merge`（含原因：outside-whitelist / unbounded / cycle / coverage-broken） |

## E-10 — Independent Verifier Verdict（既有 E6 schema，语义保持）

- Verdict 位置：`<state-dir>/wp/<line>-<stage>-<wp_id>-a<N>w<M>.verdict.json`（WP-11 不动）；字段 `schema_version`、`wp_id`、`stage`、`stage_attempt`、`wp_attempt`、`verdict`、`checks[]`（每项 `id`/`kind`/`command`/`result`/`evidence_ref` 覆盖全部验收准则）、`evidence_refs[]`、`execution_id`、`verified_at`。
- 对合并包：verdict 覆盖合并后包的全部验收准则与枚举输出；缺失/不可读/畸形/歧义 → 判 `fail`；不新增第二 verdict 位置或批量 verifier；VI-01…VI-06 / SD-09…SD-12 既有测试保持绿。

## E-11 — Targeted-Test Invocation Convention（定向测试调用约定）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `owner_anchor` | path | yes | `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.9 定向测试调用约定（唯一规则正文，TI-01） |
| `selection_shapes[]` | enum[] | yes | `single-node-or-file` → `--serial`（[[STR-005]]）；`targeted-set` → `--workers 4`（[[STR-004]]）；`full-slot` → `run-tests.sh --full --names-out`（[[STR-006]]，无显式 worker 标志） |
| `entry` | literal | yes | `SPECKIT_PYTHON`（[[STR-007]]）+ `.specify/scripts/bash/run-tests.sh` |
| `runner_params_ref` | literal | yes | `--workers <N|auto>`（[[STR-012]]）、`--serial`、`--full`、`--names-out`（既有参数面，零新增） |
| `caller_surfaces[]` | path[] | yes | 5 面闭集（`stage-prompts.md` 第②段+预算块、`implement-feature/SKILL.md`、`create-tasks/SKILL.md`、`agents/sdd-implement-coordinator.agent.md`、`agents/sdd-implement-executor.agent.md`）；每面 tokens 或 §2.9 指针 |
| `guard_module` | path | yes | `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` |

## E-12 — Evidence & Verification Reading（证据与验证读数）

| Field | Type | Required | Notes |
|-------|------|----------|-------|
| `mutation_drills[]` | object[] | yes | 方向 1/2/4 各至少一次（另 WG-19 至少一次）：`{direction, target_clause, command, rc, failed_test, restored_diff_empty, evidence_ptr}` |
| `representative_readings[]` | object[] | yes | implement 阶段经 `run-tests.sh` 的读数：`{case, command, rc, passed, failed, result_set_identical, mode_worker_count, duration_ms, evidence_ptr}`；不设绝对耗时阈值 |
| `e3_stage_status` | object | yes | plan 阶段六项缩减字段：`{stage: "plan", row_type: "stage-status", status: "not-run-docs-only", selection_basis, changed_paths[], evidence_ptr}` 写入 `test-evidence/plan.jsonl` |
| `plan_gates` | path | yes | `test-evidence/plan-gates.txt` 全量记录 validate-requirements / pre-analyze plan / validate-decision-tensions / flow-class lookup / sync-mirrors --check |

## 不变量（I-01…I-14）

- **I-01**: 方向 1 纪律正文仅出现在 `stage-prompts.md` 第②段一处；相邻 surface 无第二定义点。
- **I-02**: `token-efficiency.md` 的小文件阈值数值不在 `stage-prompts.md` / `state-awareness.md` / `SKILL.md` 中复制。
- **I-03**: `state-awareness.md` 新文本客户端中性（无 `Feature \d{3}`、无 `.specify/specs/`）且不改两张被钉住表。
- **I-04**: HR4/HR5/HR9 原文与 watchdog/watcher 语义逐字不变；`每次 U2 派发前` / ``写 `stalled` 前`` 仍在 SKILL.md Hard Requirements。
- **I-05**: 交接记录经真实 `loop-state.py --action check-spine` 得 rc 0 `result=pass`；缺键/非 `spine_` 键/空值失败。
- **I-06**: 80% 阈值与触发语义单点定义于 `state-awareness.md`；无客户端专有字段要求。
- **I-07**: 并行准入满足四前置 → 必须 `write_isolation=worktree`；否则串行必须有闭集理由码 + 非空证据 + 三元组读数。
- **I-08**: `serial-reason.yaml` 6 码不扩张；WG-19 不内嵌第二份码字面量。
- **I-09**: WG-19 仅在满足候选条件且非 worktree 时触发；`pattern=parallel` 只读语义与 WG-01…WG-18 不变。
- **I-10**: 合并白名单外/越界/成环不合并；合并后输出枚举完整且每结果包恰 1 个 fresh-context E6 verifier。
- **I-11**: `run-tests.sh`、086/098 契约与其 4 个钉住测试零改动、零削弱。
- **I-12**: 调用约定正文仅在 `efficiency-model.md` §2.9；5 个调用面只含 tokens/指针且无裸解释器命令。
- **I-13**: 既有被触及钉值仅两处 stage-prompts SHA-256 新值重钉与 `_write_pair(overlap=False)` 夹具补 `write_isolation`；无断言删除/跳过/放宽。
- **I-14**: 变更集 ⊆ Expected Artifact Set ∪ 本特性规格子树 ∪ 阶段记录类；无新增机制/存储/依赖；无 push。

## 校验规则（V-01…V-16）

- **V-01**: E-1 五类类别缺任一 → `test_sdd_loop_driver_stage_prompt_discipline.py` 具名测试失败，消息点名类别。
- **V-02**: E-1 `source_pointer` 缺失或不指向 owner → 同一测试失败；指针邻接若形成 c11 模式 → `test_c11_*` 失败。
- **V-03**: E-2/E-3 关键条款被删 → `test_sdd_loop_driver_context_budget.py` 具名测试失败（变异红）。
- **V-04**: E-3 夹具缺 `spine_stage`/`spine_attempt`/`spine_last_verdict`/`spine_evidence` 任一项 → `check-spine` rc 1、`missing-required-field`；`spine_next_action` 缺省不触发校验失败（它不是 `check-spine` 必填键，但交接流程要求 driver 写入）。
- **V-05**: E-3 夹具用 `next_action` 而非 `spine_next_action` → `check-spine` rc 1、`non-spine-key`；用 `spine_next_action` → rc 0。
- **V-06**: E-3 夹具的 `spine_state=reentry-required` + `spine_last_verdict=DONE` → 仍 `result=pass`（无 `verdict-state-conflict`）；`stalled` 才冲突。
- **V-07**: E-5 就绪且写域不相交的 ≥2 写包缺 `write_isolation=worktree` 且缺有效 `serial_reason_code`/`serial_reason_evidence` → WG-19 `serial-unjustified`、exit 1。
- **V-08**: E-7 的 `serial_reason_code` 不在 fact 闭集、非字符串或证据空串 → `serial-unjustified`；fact 不可读且候选触发 → exit 2。
- **V-09**: E-5 的 `write_isolation=worktree` 计划（含 `pattern=serial`）→ WG-19 无 finding；`pattern=parallel` + 写包 → WG-11 `pattern-mismatch` 仍拒绝。
- **V-10**: E-7 的 `decision != decomposed` 或写包对不独立/写域相交 → WG-19 零 finding。
- **V-11**: E-9 白名单外包（含任一源码/测试/模板/代理/技能/脚本/shared 写路径）→ `no-merge`。
- **V-12**: E-9 合并后超 WG-09 上限或 `max_turns` 越界或成环 → `no-merge`。
- **V-13**: E-9 合并成功时 `required_outputs`/`outputs` 覆盖全部原输出、`owned_paths`=并集、结果包数 < 原包数、每包 verifier 数=1。
- **V-14**: E-10 verdict 缺失/不可读/畸形/歧义 → `fail`；依赖保持 blocked；不推断成功。
- **V-15**: E-11 任一调用面缺 tokens/指针、或 owner §2.9 缺任一 operative token → drift 守卫转红；出现裸解释器测试命令 → `test_test_entry_guard.py` 或新守卫转红。
- **V-16**: E-12 读数：默认与显式调用结果集与退出码一致、worker 数受控（≤4 或串行 1）；E3 plan 阶段六项缩减字段齐备；变更集包含性 violation=0。
