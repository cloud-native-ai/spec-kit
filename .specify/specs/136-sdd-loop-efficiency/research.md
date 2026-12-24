# Research: 136-sdd-loop-efficiency — Phase 0 现状实测与设计裁决

**Feature**: 136-sdd-loop-efficiency（SDD Loop Efficiency / SDD 循环效率）
**Date**: 2026-12-23
**Stage base**: `76782659240d9e716c8ec0c0be690989b0d0b83b`（clarify U4 checkpoint）；feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`
**Method**: 全部数字与行号来自本 worktree 的只读实测（`test-evidence/plan-measurements.txt`、`test-evidence/plan-sweep.txt`、`test-evidence/plan-gates.txt`）；执行阶段不写实现面。行号为 2026-12-23 当前树读数，属于 dated record。

## 1. 现状实测（M-01…M-15）

### M-01 — 上游权威与身份
- `requirements.md` 定义 **23 FR**（FR-001…FR-023）/ **8 SC**（SC-001…SC-008）/ **13 Shared Strings**（STR-001…STR-013）；`**Input**` 逐字 283 字符 / 453 字节 / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`（requirements 阶段证据 `test-evidence/verbatim-check.txt`）。
- 当前分支 `136-sdd-loop-efficiency`；Feature 136 注册状态 `Draft`；`features.md` 128 数据行 = `Total Features` 128。

### M-02 — 镜像基线（编辑前）
- `python3 scripts/python/sync-mirrors.py --check` → rc 0：`skills/external/`、`skills/internal/`、`agents/`、`scripts/`（含 6 个 projected 文件）、`shared/`（150 files byte-identical）全部一致；无 NEW drift 基线成立。
- `agents/` 镜像落点为 `.specify/agents/templates/<name>.agent.md`（两个 implement 角色镜像均在位）；`skills/external/sdd-loop-driver/**` 镜像落点 `.specify/skills/sdd-loop-driver/**`；`skills/internal/{implement-feature,create-tasks}/SKILL.md` 镜像落点 `.specify/skills/internal/<name>/SKILL.md`。
- 本特性不触碰 `templates/commands/` 与 per-tool 命令副本（clarify 实测 0 命中，`templates/commands/*` 无 `run-tests|pytest|--workers|--serial|--names-out`）；`scripts/bash/run-tests.sh` 零改动（FR-017）。

### M-03 — 方向 1 owner 与第②段结构
- `skills/external/sdd-loop-driver/references/stage-prompts.md`：494 行；`### 第②段：执行要求（默认纪律，每次派发原样携带）` 位于行 35；默认纪律代码围栏行 37–45；G5 逐字行行 38–42；测试唯一入口行行 44（含 `.specify/scripts/bash/run-tests.sh`，未含定向小集 worker 约定）；`## Test Budget Blocks（测试预算块，全部阶段）` 行 170。
- 第②段可安全追加纪律行与指针行；但须遵守 M-04 的钉住约束（见 R-02）。

### M-04 — 方向 1 既有钉住断言（精确测试/函数/行）
| 测试文件 | 函数 / 锚点 | 行 | 约束 |
|---|---|---|---|
| `tests/contract/test_sdd_loop_driver_skill.py` | `G5_DISCIPLINE_LINES` 与 `test_c7_g5_discipline_lines_inlined` | 230–252 | 五行 G5 逐字（`直接执行不要确认`/`自行裁决并记录假设`/`只提交本特性产物`/`脏文件不提交不还原`/`不要 push` + `明确授权`）必须保留 |
| 同上 | `test_c9_stall_handling_four_element_report_inlined` | ~258–276 | 四要素与 stall 字面量保持 |
| 同上 | `test_c10_stage_prompts_all_sections_present` / `test_c10_stage_prompts_sections_replace_placeholders` | 291–318 | 三段标记与章节名、无占位符保持 |
| 同上 | `test_c11_self_containment_no_runtime_framework_reads` | 422–436 | `SKILL.md` / `dispatch-recipes.md` / `stage-prompts.md` 中 `MUST[^.]*\.specify/` 或 `必须先读`/`运行时必读` 邻接（当前行 + 前一行拼接）必须为假 |
| 同上 | `test_c18_mirror_pair_no_drift` | 400–407 | 源/镜像逐字节一致 |
| `tests/contract/test_suite_tier_contract.py` | `test_the_two_slot_commands_request_the_full_tier` | 560–583 | `stage-prompts.md` 中含 `run-tests.sh`+`baseline-failed.txt` 的行恰 1 条、含 `run-tests.sh`+`final-failed.txt` 的行恰 1 条，且均含 `run-tests.sh --full --names-out` |
| `tests/integration/test_skill_delegation_postprocessing.py` | `READ_ONLY_HASHES`（行 35–36）与 `test_feature_flags_and_readonly_deferred_pointer`（行 233、251–252） | 251–252 | `stage-prompts.md` SHA-256 `53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0` |
| `tests/contract/test_skill_delegation_owner_contract.py` | `READ_ONLY_OWNER_HASHES`（行 28–46）与 `test_existing_owner_docs_untouched_and_no_second_definition`（行 266–268） | 43–45 | 同一 `stage-prompts.md` SHA-256 钉值（Fact Impact Sweep F-1 实测第二处宿主） |
| `tests/contract/test_test_entry_guard.py` | `RAW_INVOCATION` 扫描 | 60–65 | 只扫裸解释器测试命令；不禁止 `sed`/`cat`/`grep`/`echo` 字样 |
| `tests/contract/test_expression_compatibility.py` | `ALLOWED_POST_BASELINE_CHANGES`（`skills/external/sdd-loop-driver/SKILL.md` 行 624；`create-tasks` 行 715；`implement-feature` 行 723） | — | 三个 `SKILL.md` 的钉值豁免条目已存在；其 markers（`监听签名唯一`/`--iter`/fact 路径；`one sanctioned exception`/`/speckit.sanitize --lane renumber`）必须留在原文中 |

### M-05 — 方向 2 owner、状态脊校验与重入规则
- `skills/external/sdd-loop-driver/references/state-awareness.md` 212 行：`## 驱动者生命周期与 watchbeat 写入契约` 行 191–198；`check-spine` 校验规则摘要行 162–174；`VIOLATION_CODES` 23 码封闭表行 172；`recover` 程序行 176–189；`Derived Mapping` 与 `Stage Artifact Map` 两张表被测试逐行钉住（`tests/contract/test_loop_state_contract.py`）。
- `skills/external/sdd-loop-driver/scripts/loop-state.py` 5276 行（`--action snapshot|recover|check-spine`；`--self-test`）：`SPINE_STATE_VALUES = ["running","retrying","stalled","reentry-required","done"]`（行 76）；`check-spine` 严格校验核心 `validate_spine_text`（行 968 起）；`reentry-required` 逐状态必填键恰为 `stage`、`attempt`、`last_verdict`、`evidence`（行 1058–1060，连同全局 `spine_schema: v1` 与 `spine_state`）；`verdict-state-conflict` 只对 `done` / `retrying` / `stalled` / `running` 判定（行 1080–1093），`reentry-required` 接受任意已记录 `spine_last_verdict`；未知 `spine_*` 键被保留（fields 收集所有 `spine_*` 键，无未知键违规）；`non-spine-key` 只对非 `spine_` 前缀键；`empty-value` 对空值。
- 交接记录实测必填键（clarify 已裁定，见 requirements Clarifications 行 359）：`spine_schema: v1`、`spine_state: reentry-required`（STR-003）、`spine_stage`（八阶段之一）、`spine_attempt`（非负整数）、`spine_last_verdict`（watcher 判定集 `RUNNING/DONE/INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL`）、`spine_evidence`（至少一个非空指针的逗号分隔列表）；`spine_next_action`（STR-011）为未知 `spine_*` 键，保留且不报违规。
- `SKILL.md` 297 行：Hard Requirements 16 条；HR4 行 116、HR5 行 117、HR9 行 121；HR16 行 129；`## Discipline Defaults` 行 130；`## References` 行 170。`tests/contract/test_loop_state_recovery_contract.py::test_skill_hard_requirements_lifecycle_and_recover_pins`（行 683–722）逐字钉住 HR5 段落里的 `每次 U2 派发前` / ``写 `stalled` 前``（行 709）及 `reentry-required`、`watchbeat`、`event=watch-window`、`event=watch-return` 等；`test_state_awareness_owner_reference_pins`（行 724–797）钉住 `state-awareness.md` 客户端中性（行 789 `Feature \d{3}` 零命中，行 791 `.specify/specs/` 零命中）、23 码指针、recovery 字段与两张表逐行相等；`test_skill_hard_requirements_lifecycle_and_recover_pins` 还断言 `references/state-awareness.md` 出现在 Hard Requirements（行 691）与 References 行含 `八类`（行 716–718）。
- `tests/contract/test_driver_stability_process.py` 对 `state-awareness.md` 另有 `effective_reason` 等 token 断言（不冲突）。

### M-06 — 方向 2 阈值与摘要 owner
- `shared/guidelines/token-efficiency.md`（运行时镜像 `.specify/shared/guidelines/token-efficiency.md`）是唯一 owner：`§ 小文件阈值` 定义 `≤ 100 行` 且 `≤ 10 KB`（行 36–38）；摘要优先/升级阶梯（三级）在行 24–34。
- `context_usage_ratio` 在仓内 0 次出现（clarify `test-evidence/clarify-owner-facts.txt` 实测）；本特性不引入该客户端专有字段。
- 80% 阈值将单点定义于 `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约（新子节），guard 钉住 `80%` 字面量与触发语义。

### M-07 — 方向 3 现有 WP 门与调度 owner
- `skills/external/sdd-loop-driver/references/decomposition-model.md` 369 行：`## 12.` 行 145（门指针，列 WG-06…WG-18）；`## 13.` 行 158–196（调度：13.1 就绪与 write-alone、13.2 只读并发与 slot cap、13.3 收集/verifier/失败隔离、13.4 拓扑、13.5 资源隔离与重入）；`## 15.` 行 212–228（独立校验 VI-01…VI-06）；`§22` 行 362–369（`write_isolation` 闭值 `shared-tree`/`worktree`）。
- `skills/external/sdd-loop-driver/scripts/wp-gate.py` 2092 行：`_plan_findings` 行 1782（依次 graph/output/kind/bounded/domain/pattern/amendment-hash/plan-hash）；`_finalize_plan_verdict` 行 1819；`run` 行 1856（`--check plan` 与 `--check preflight` 共用 plan checks；preflight 先跑 plan checks 再跑 `_preflight_findings`）；`_independent(graph, left, right)` 行 598（任一方向无路径依赖）；`_paths_overlap` 行 1025（`_path_covers` 双向）；`_normalize_repo_path` / `_path_set` 行 1007–1037；`ADVISORY_CODES = ("not-beneficial",)` 行 53；`validate_plan_schema` 行 404（WG-06 只校验必填字段，不拒绝额外字段；`write_isolation` 若存在必须是 `shared-tree|worktree`，行 439–440）。
- 当前无 `serial_reason_code` / `serial_reason_evidence` / `serial-unjustified` 处理；WG-19 编号空闲（`grep` 仅见 `070/contracts/wp-gate.md` 标题 WG-01…WG-18）。

### M-08 — 方向 3 闭集事实（只读消费）
- `shared/declarations/facts/serial-reason.yaml`：`statement.groups = [condition-bound, factual]`，`codes` 6 项：`dependency-edge`（FR-005(b)，evidence_form `dependency-edge`）、`write-conflict`（FR-005(c)，`write-conflict`）、`host-no-parallel`（FR-005(d)，`host-probe`）、`budget-reserve`（FR-005(e），`budget-readings`）、`single-unit`（factual，`unit-set`）、`mechanism-not-yet-landed`（factual，`unit-set` + 额外字段 `missing_mechanism`）。本特性不新增码值。
- `concurrency-slot-and-reserve.yaml`：`slot_cap_default: 6`、`verifier_reserve: 1`、`bound_formula: min(slot_cap, ceiling, remaining_budget)`、`effective_available` 同式减 `verifier_reserve`、`degradation_rule: effective_available < 2 => serial with budget-reserve code`。
- `effective-concurrency.yaml`：`requested` / `effective` / `effective_reason` 三元组 + `not_evaluated` 字面量；`effective` 为区间最大重叠数，缺失区间记 `not_evaluated`。

### M-09 — 方向 3 契约与既有测试面
- `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 24 行，标题 `WG-01…WG-18`；WG-19 追加为第 25 行条款，标题更新为 `WG-01…WG-19`。同目录 `verification-and-integration.md`（VI-01…VI-14）、`scheduler-and-dispatch.md`（SD-01…SD-16）、`work-package-model.md`（WP-01…WP-18）的封闭条款集合被 `tests/contract/test_sdd_loop_driver_wp_coordination.py` / `test_non_regression_070.py` 等钉住，本特性不修改这三份契约。
- 既有 write-package 夹具盘点（WG-19 影响面）：
  - `tests/unit/test_wp_gate.py:589` `_write_pair(overlap=False)` 构造两个独立、写域不相交（`src/first/` vs `src/second/`）的 write 包且 `write_isolation` 缺省；被 `test_preflight_admits_a_covered_plan`（行 665，断言 `rc=0 verdict=admit findings=[]`）、`test_preflight_manifest_uncovered_path_rejects`（行 677）、`test_preflight_exit_two_for_unreadable_manifest`（行 830）、`test_preflight_exit_two_for_malformed_manifest`（行 842）使用 → 在 WG-19 下该夹具必须同趟补 `write_isolation: "worktree"`（pattern 仍 `serial`，WG-11 合法）以保持既有断言强度（`test_preflight_admits_a_covered_plan` 仍断言 admit + 零 findings）。
  - `tests/unit/test_wp_gate.py::test_benefit_branch_b_admits_a_forked_graph`（行 521）两个 write 包有依赖边（wp03 depends_on wp02）→ 不满足“彼此独立”，不受影响；`test_preflight_includes_plan_checks`（行 798）两个 write 包写域重叠 → 不受影响；`_write_pair(overlap=True)` 写域重叠 → 不受影响。
  - `tests/contract/test_sdd_loop_driver_wp_coordination.py`：`test_sd_05` 的 `sim_plan()` 只有 1 个 write 包；`test_vi_10` 的 2 个 write 包只走测试模拟器 `tests/fixtures/wp_driver_sim.py`（不调用 gate）；`_write_pair` 定义（行 197）无调用点，不受影响。
  - `tests/integration/test_wp_coordination_dry_runs.py` 的 `_overlapping_write_plan` 写域重叠，不受影响。
  - `tests/contract/test_sdd_loop_driver_wp_gate.py` 仅 1 个 write 包的 preflight 夹具，不受影响。
- 方向 3 既有钉住：`tests/contract/test_sdd_loop_driver_wp_coordination.py`（1724 行 / 51 测试，SD/VI/FN 条款面；`test_model_doc_carries_the_runtime_projection` 断言 `write-alone`、`host-no-parallel-native`、`run-agent`、`stage-runner.sh`、`watch-target.sh --once` 等 token 保持）、`tests/unit/test_wp_gate.py`（1393 行）、`tests/contract/test_sdd_loop_driver_wp_gate.py`（348 行）、`tests/contract/test_wp_mutation_drills.py`（WG-07 / SD-03 变异演练）、`tests/contract/test_dispatch_recipes_tdd_segment.py:106`（`write_isolation=worktree` 在 § budget section 中）。

### M-10 — 方向 4 owner、runner 与调用面
- `skills/external/sdd-loop-driver/references/efficiency-model.md` 411 行：`## 2. 两槽位测试预算（Test Budget）` 行 83–166；§2.1 槽位表行 89–92；§2.3 `targeted-set-v1` 行 107–117；§2.4 E3 字段行 119–126；§2.5 审计例外行 128–139；§2.8 表达类槽位行 149–166；§2.9 尚不存在（0 命中），新增为 §2 末子节。
- 既有钉住：`tests/contract/test_sdd_loop_driver_efficiency.py` TB-01…TB-10（行 190–311）、进度与脱离系列（`test_pd_01`…`test_pd_10`，行 436 起）、DI-01…DI-09（`test_di_05_delivery_and_mirror` 行 626–636 断言 docs 含 `运行效率优化` 与镜像 `sync-mirrors.py --check --only skills/external/sdd-loop-driver` rc 0）；`tests/contract/test_suite_tier_contract.py` 全量行钉住（M-04）；`tests/contract/test_docs_gate_driver.py` 读取 `efficiency-model.md` 指针（行 432）；`tests/contract/test_harness_triple_structure.py` 声明 `driver-gate-roster` carrier = `efficiency-model.md`（行 598）。
- `scripts/bash/run-tests.sh` 463 行：`--workers <N|auto>` / `--workers=`、`--serial`、`--full`、`--names-out` 真实支持；默认 `WORKERS_RAW=auto` → `-n <effective> --dist load`；畸形 `--workers` exit 2；`--serial` mode=serial `-n0`；嵌套 `PYTEST_XDIST_WORKER` → serial nested；无 xdist → serial no-xdist；`SPECKIT_PYTHON` 解析行在位。本特性零改动。
- 086 契约 `.specify/specs/086-efficient-test-execution/contracts/runner-contract-086.contract.md`（C-001…C-016）；098 契约 `.specify/specs/098-suite-speed-optimizations/contracts/tier-selection.contract.md` 与 `parallel-consistency.contract.md`；钉住测试 `tests/contract/test_run_tests_runner_contract.py`（885 行）、`test_suite_tier_contract.py`（710 行）、`test_parallel_consistency_contract.py`（504 行）、`test_test_entry_guard.py`（149 行）——全部不修改、不削弱。
- 调用面现状（精确行）：`stage-prompts.md` 第②段测试行 44 + `## Test Budget Blocks` 行 170；`skills/internal/implement-feature/SKILL.md` 测试段行 201–203（`Test runs — the runner is the only entry`）；`skills/internal/create-tasks/SKILL.md` 测试任务指引 `### Tests Are Constitution-Driven (NOT a Fixed Default)` 行 153 与 `**Red-first emission duty**` 行 190；`agents/sdd-implement-coordinator.agent.md` Workflow step 4 行 38；`agents/sdd-implement-executor.agent.md` Workflow step 4 行 37。以上行均含 `run-tests.sh`（仅入口），尚无 `--workers 4` / `--serial` 约定 token。
- 代表性子集（clarify 已核）：`tests/contract/test_reanchoring_contract.py` 32 行 / 4 测；`tests/contract/test_sdd_workflow_removed.py` 30 行 / 4 测；合计 2 文件 8 节点；单节点用 `tests/contract/test_reanchoring_contract.py::test_owner_document_carries_both_concepts_and_the_tiers`。

### M-11 — 文档与摘要面
- `docs/reference/skills/sdd-loop-driver.md` 146 行：H2 结构被 `tests/contract/test_non_regression_070.py::test_docs_page_sections_are_additive_only` 钉住（只允许既有节；不得新增/重排）；相关节：`## 状态感知快照（065a-state-awareness）` 行 65、`## 运行效率优化（075-sdd-loop-efficiency 切片；058 演化）` 行 82、`## 任务拆解与配合（070-subagent-task-teams 切片）` 行 100。本特性只在既有节内补摘要/指针，不新增 H2。
- `SKILL.md` H2 集合被 `tests/contract/test_sdd_loop_driver_skill.py::test_c3_skill_md_section_set` 与 `tests/contract/test_non_regression_070.py::test_skill_sections_are_additive_only` 逐项钉住 → 方向 2 指针只追加在既有 `## Hard Requirements` 列表（新编号 17），不新增 H2。

### M-12 — 客户端中性（宪法 XI）与已知豁免
- `tests/contract/test_shipped_surface_client_neutrality.py`：`SHIPPED_ROOTS = ["templates","shared","skills","agents"]`；`BANNED_PATTERNS` = `\b(?:req|requirement)\s+\d{3}\b`、`\bFeature\s+\d{3}\b`、`\.specify/specs/\d{3}-`、`\.specify/features/\d{3}`；`KNOWN_DEBT` 8 条（含 `skills/external/sdd-loop-driver/references/decomposition-model.md`、`dispatch-recipes.md`、`SKILL.md`、`scripts/loop-state.py` 等）保持不动、不新增豁免。
- `state-awareness.md` 另有更严格钉住：不得含 `Feature \d{3}` 或 `.specify/specs/`（`test_loop_state_recovery_contract.py:789–792`）。`efficiency-model.md` / `stage-prompts.md` 当前不在 KNOWN_DEBT 且无违规。
- 绝对路径/本线 ID（`136-sdd-loop-efficiency`、`/storage/...`）不得进入 shipped 源与框架脚本；新文本只用通用角色词与相对指针。

### M-13 — 状态脊与重入通道（既有）
- `state-awareness.md` 生命周期节（行 191–198）已有同回合派发+监听、结束会话前写 `stalled`/`reentry-required`、watchbeat 写入义务、`check-spine` 调用点（`每次 U2 派发前` 与 `写 stalled 前`）。
- `loop-state.py --action check-spine` 只读（rc 0/1/2，`result=pass|failed`，`reason=valid|spine-invalid`）；`snapshot` 只读；`recover` 默认 dry-run、`--apply` 才落盘。`reentry-required` 的派生 `loop_state=REENTRY_REQUIRED`、`recovery_action=stop`（`reason=stalled-handoff`）语义保持；本特性不改变这些动作词表。

### M-14 — 计划阶段产物与门禁现状
- 当前 spec 目录含 `requirements.md`、`checklists/requirements.md`、`checkpoints/{01,02}*.md`、`test-evidence/`、未跟踪的 observer `journal.md`；`plan.md` 及 Phase 1 产物尚不存在。
- `pre-analyze-check.py --stage plan` 要求 `requirements.md` + `plan.md`，并检查 Execution Premises / Runtime Stack / Inherited Blockers / SC Acceptance Coverage / clause-form / counts / dangling refs，不要求 Express Document Structure（本线为 `execution` 类，MUST NOT 产出 `## Document Structure`）。
- `validate-decision-tensions.py` 要求 plan 的 H2 序列中 `## Constitution Check` → `## Decision Tensions` → `## Project Structure` 连续；每条 `### T-NNN` 记录六字段齐全，`expected_sacrifice` 形如 `<SC-NNN> Source <↑|↓>`。

### M-15 — 委托保真与范围
- 委托原文逐字锚在 requirements `**Input**`；本线执行类，四个方向 owner 与 FR/SC 映射见 requirements；显式排除项（不改 `run-tests.sh`、不改阶段链/哨兵/预算、不新增第二存储/调度器/依赖、不动 135 与主仓脏文件、不 push）。
- EAS 允许差异集需覆盖：4 方向 owner 源文件、镜像投影、2 个既有 hash 重钉测试、3 个既有 WP 测试文件、4 个新守卫模块、docs 与 070 `wp-gate.md` 契约、lifecycle 两载体。任何允许集外变更计数必须为 0（SC-008 包含性声明）。

## 2. 设计裁决（R-01…R-13）

### R-01 — 方向 1 唯一运行时 owner = `stage-prompts.md` 第②段代码围栏块
- **Decision**: 在 `stage-prompts.md` 第②段（行 37–45 的 text fence）追加五类纪律行 + 来源指针行（指向 `.specify/shared/guidelines/token-efficiency.md` 的摘要优先/升级阶梯，不复制阈值表）；保留原有 G5 五行与测试行逐字不变（测试行仅可按 FR-016 增补调用约定投影）。
- **Alternatives rejected**: (a) 放在 `dispatch-recipes.md` § 阶段子代理预算与分段——那里不进入每个阶段子代理的提示词，不是“每次派发原样携带”的载体；(b) 放在 `agents/sdd-*.agent.md` 角色族——角色模板只在特定角色被读取，且会形成第二定义点；(c) 新建共享 guideline 文件——违反复用-first 与 FR-002 已钉死的 owner 路径。
- **Rationale**: 第②段是“提示词即子代理全部输入”的实际携带段（`stage-prompts.md:9` 既有事实），改一处即达全部子代理；相邻 surface 最多写指针。

### R-02 — 方向 1 守卫的精确断言语义与 c11/full-tier 兼容书写
- **Decision**: 新模块 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 从第②段代码围栏文本提取后按语义类别断言：①`sed`/`cat`/`grep`/`echo` 禁用碎片读取 + `Read`/`Grep`/`Glob` 或单次脚本批量提取优先；②同批只读检查合并为一次工具调用；③只读任务所需行段/条款而非整文件重复注入；④批量落笔后一次跑校验门；⑤来源指针 `.specify/shared/guidelines/token-efficiency.md`（摘要优先/升级阶梯）。每个类别有唯一锚字面量，删除任一类别的变异版必须使具名测试转红。相邻 surface 扫描断言它们不出现第二定义点（例如不复述五类规则全文）。指针行与其前一行不得出现 `MUST` 与 `.specify/` 的 c11 邻接；第②段新增行不得包含 `baseline-failed.txt`/`final-failed.txt`（保持 `test_suite_tier_contract` 各恰 1 行）。
- **Alternatives rejected**: 用正则匹配整段原文哈希（脆、不可定位缺失类别）；改 `test_sdd_loop_driver_skill.py` 的既有 G5 测试来放宽（禁止）；只在提示词文档写规则无守卫（FR-004 要求确定性守卫 + 变异红跑）。
- **Rationale**: 逐类别断言可定位缺失条款；保留 G5/skeleton/c11/full-tier 既有钉住原样，只新增断言。

### R-03 — 方向 2 详细 owner + SKILL.md 运行期指针
- **Decision**: 在 `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约末尾新增子节（同一 H2 内，不新增 H2 表格/不改两张钉住表），定义：禁读 `raw-*.jsonl` / 大 `log-*.log` / 整份 evidence；driver 摘要上限以 `.specify/shared/guidelines/token-efficiency.md` § 小文件阈值指针引用（不复制数值）；优先消费脚本摘要/verdict 计数/失败名/`git diff --stat`/`loop-state.py --action snapshot` 投影；上下文触发为配置窗口 80%（本文件是唯一数值 owner，guard 钉 `80%` 字面量与触发语义）或宿主压缩事件（先到为准）；客户端中性触发（不要求 `context_usage_ratio` 等客户端专有字段；宿主无可观测读数时在每个阶段/包边界检查点强制写同一交接投影，压缩事件立即执行）；交接写入既有状态脊机读 fence，`spine_schema: v1`、`spine_state: reentry-required`（STR-003）、`spine_stage`、`spine_attempt`、`spine_last_verdict`、`spine_evidence`、`spine_next_action`（STR-011）；写 `reentry-required` 前运行 `loop-state.py --action check-spine`（扩展既有调用点）；续跑只经既有 snapshot/check-spine/recover 与重入通道，保留运行中子进程身份、不重派已完成阶段、不建第二存储。`SKILL.md` 在 Hard Requirements 末尾追加第 17 条（指针 + 要点），HR4/HR5/HR9 原文逐字保留。`state-awareness.md` 新文本保持客户端中性（无 `Feature NNN`、无 `.specify/specs/`）。
- **Alternatives rejected**: 把 80% 阈值抽成新共享声明事实（需新增 fact + contract.yaml 登记 + 消费者，违反“不建第二机制”与 clarify 已裁定的单点 owner）；把交接置 `stalled`（需 `spine_stall_reason` 且与 `DONE` 冲突，clarify 已否决）；在 `state-awareness.md` 复制小文件阈值表（违反 OSOT）。
- **Rationale**: state-awareness 已是生命周期详细 owner，SKILL.md HR5 已指向它；`reentry-required` 实测经真实 `check-spine` 可 pass。

### R-04 — 方向 2 守卫与夹具设计
- **Decision**: 新模块 `tests/contract/test_sdd_loop_driver_context_budget.py`：
  1. 文本守卫断言 `state-awareness.md` 生命周期节 + `SKILL.md` HR 指针含 FR-005…FR-007 的每个关键词组（禁 raw/log/evidence 整读、阈值指针、80% 触发、客户端中性边界检查点、必填键集、`spine_next_action`、`check-spine` 前调用、复用通道、watcher 晚到重导、HR4/HR5/HR9 原句保留）；
  2. 夹具 A：在 `tmp_path` 写一份含完整必填键的 `reentry-required` 状态脊，调用真实 `skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine --line-id ... --spine ...`，断言 rc 0、`result=pass`、`reason=valid`、`violations=[]`；夹具 B：缺 `spine_next_action` 以外的任一必填键/非 `spine_` 键/空值 → rc 1 且对应违规码（`missing-required-field`/`non-spine-key`/`empty-value`）出现、`result=failed`；夹具 C：`spine_next_action` 未知键合法、不报违规；夹具 D：交接后 `snapshot` 只读、`recover` 默认 dry-run（不传 `--apply` 无写、rc 0），并断言不重派已完成阶段（fixture 构造 ledger/策略示例）。
  3. 客户端中性与既有 HR5 逐字词钉住保持（复用既有测试，不削弱）。
  4. 变异演练：删除 `state-awareness.md` 中 80% 触发句或必填键列表中的一项 → 具名测试转红；恢复后转绿并记录。
- **Alternatives rejected**: 用伪造 JSON 直接断言字段（不证明真实 `check-spine` 接受交接）；新建状态脊引擎/校验器（禁止）；只靠静态文本无夹具（FR-008 要求真实 `check-spine` 得 pass）。
- **Rationale**: 真实 `loop-state.py` 是最权威验收；fixture 不需要新引擎或新 schema。

### R-05 — 方向 3 并行准入规则落 `decomposition-model.md` §13
- **Decision**: 在 §13 开头（调度总则之后）定义可判定并行准入判据：就绪 = 每个 `depends_on` 在 ledger 有 `verdict=pass` + 证据指针；`owned_paths` 文件级两两不相交；存在合法 fork/subprocess 进程承载（in-process 不计）；槽位预算 `min(slot_cap, ceiling, remaining_budget) - verifier_reserve >= 2`（或等价既有公式）时，≥2 就绪写包 MUST 选 `write_isolation=worktree`（STR-001）经既有 `worktree-per-write-line`（STR-008）/child line + 集成队列并发调度，记录 `requested`/`effective`/`effective_reason`；不满足时保持 `shared-tree`（STR-002）串行（write-alone STR-013 仍适用于 shared-tree），MUST 记录 `serial-reason.yaml` 闭集理由码（6 码不变）与声明证据形态及三元组；禁止沉默串行或编造理由。§12 补一条 WG-19（STR-009）指针；`pattern` 闭值不变（写包不得 `pattern=parallel`，WG-10/11 只读语义不变）；C-074 真实形态报告。`dispatch-recipes.md` § budget 只加指向 §13 的指针（不复写闭集）。
- **Alternatives rejected**: 新增调度器/队列/registry（FR-019 禁止）；把理由码扩成新码（clarify 否定）；让 `pattern=parallel` 覆盖写包（破坏 WG-11 只读语义与 070 契约）。
- **Rationale**: §13 是调度唯一运行时 owner；既有 worktree-per-write-line 机制可直接复用，仅补准入判据与报告义务。

### R-06 — WG-19 规格、实现位置与闭集读取
- **Decision**: 在 `wp-gate.py` 新增 `_parallel_admission_findings(plan, packages, graph, repo_root)`（WG-19）并在 `_plan_findings` 的现有 plan checks 链中调用（`--check preflight` 复用同一 plan checks，自动覆盖）；finding code `serial-unjustified`（STR-010，blocking，`ADVISORY_CODES` 不含它），`verdict=reject`、exit 1。条件：`decision=decomposed` 且存在 ≥2 个 `kind=write` 包，这些包在依赖 DAG 中两两独立（`_independent(graph, a, b)`，无直接或传递路径）且 `owned_paths` 按既有 `_normalize_repo_path`/`_paths_overlap` 判定文件级两两不相交；若有效 `write_isolation`（缺省 `shared-tree`）不是 `worktree`（STR-001），则计划 MUST 带 `serial_reason_code`（字符串，成员来自 `serial-reason.yaml` 闭集）且 `serial_reason_evidence` 为非空字符串（该码证据形态），否则产出 `serial-unjustified`。闭集码由 helper `_serial_reason_codes(repo_root)` 以 stdlib 行解析读取 `<repo>/shared/declarations/facts/serial-reason.yaml` 的 `- code: <value>`（不内嵌第二份码字面量）；候选条件触发时该 fact 不可读或解析为空 → 按 WG-05 视为无法求值的输入错误 exit 2（`decomposition-unavailable`），绝不默认放行。`worktree` 计划直接通过 WG-19（其他 WG 检查照旧；`pattern=parallel` 含写包仍被 WG-11 拒绝）。既有 WG-01…WG-18 行为、finding 码与 `pattern=parallel` 只读语义不变；gate 保持 stdlib-only、不派发、不写脊/计划、退出码 0/1/2。同步 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 标题为 WG-01…WG-19 并追加 WG-19 条款；不修改 070 其余契约（SD/VI/WP 封闭条款集合保持）。
- **Alternatives rejected**: (a) 在 gate 内硬编码六码常量（复制闭集，OSOT 违背）；(b) fact 缺失时静默放行或 exit 1（前者漏判、后者混淆输入错误与计划拒绝，违反 WG-05）；(c) 扩展 WG-13/WG-15（clarify 裁定保留其语义）；(d) 新写独立门脚本（FR-010 明确要求 `wp-gate.py` 新增 WG-19）。
- **Rationale**: 复用现有 `_independent`/`_paths_overlap`/verdict 流程，改动小且确定；闭集由唯一事实 owner 读取，guard 可测。

### R-07 — 纯证据/文档小包合并判据（切包阶段规则 + test-only 模型）
- **Decision**: 在 `decomposition-model.md` §13（切包规则）定义：纯证据/文档写包 = `kind=write` 且全部 `owned_paths` 归一化后位于 `.specify/specs/<feature-spec-dir>/` 或 `docs/` 下，且不含 `src/`、`tests/`、`templates/`、`agents/`、`skills/`、`scripts/`、`shared/` 或 `.specify/{shared,skills,agents,scripts,templates}/` 写路径；同阶段 ≥2 个此类包，在合并后仍是既有单包有界上限（`bounded_by` 求和满足 WG-09 上限：tasks ≤8、clauses ≤40，且 `max_turns` 在 1..500；`bounded_by` 为 artifacts/acceptance 时仅要求正整数）、不引入依赖环且输出覆盖不破时，MUST 合并为更少的有界包：`required_outputs` 与 `outputs` 逐一枚举全部原输出、`owned_paths` 取并集、`depends_on` 取并集去内部依赖；任一原包含白名单外写路径、合并越界或成环 → MUST NOT 合并。合并只减少包数与 verifier 次数，不改 §15/VI-01 语义：每个（合并后的）包仍恰由一个全新上下文 verifier 写既有 E6 verdict（覆盖全部验收准则与 `evidence_refs`），verdict 缺失/不可读/畸形/歧义仍判 fail；不引入批量 verifier 或第二 verdict 位置。合并判据**不**进 `wp-gate.py`（gate 拥有并行准入 WG-19；合并是切包阶段 driver 提示逻辑，由守卫测试以 test-only 确定性模型验证，避免新增运行时引擎/第二机制）。新守卫模块 `tests/contract/test_sdd_loop_driver_package_merge.py` 内自包含 `merge_packages()` 参考判定（不新增脚本）并断言正反夹具、verifier 派发计数、E6 覆盖与 §13/§15 文本指针。
- **Alternatives rejected**: (a) 在 `wp-gate.py` 再做合并规划校验（扩 gate 职责与契约族；clarify 只裁定 WG-19 为 WG 新增，合并判据留切包规则）；(b) 新增合并规划脚本（FR-019 禁止第二机制/引擎）；(c) 跨多包一次 verifier 批量校验（FR-013 禁止）。
- **Rationale**: 切包规则属于 driver 提示逻辑（与调度器同层），测试模型与 `wp_driver_sim.py` 先例一致且无运行时扩张。

### R-08 — 方向 4 owner 落在 `efficiency-model.md` §2.9
- **Decision**: 在 `efficiency-model.md` §2（既有两槽位预算与 `targeted-set-v1` owner 区）末尾新增 `### 2.9 定向测试调用约定`，唯一完整定义：
  - 单测试节点或单测文件选择 → 经唯一入口 `.specify/scripts/bash/run-tests.sh`（STR-007 `SPECKIT_PYTHON` 入口）携带 `--serial`（STR-005）；
  - 一般定向小集（多文件/受限选择）→ 携带 `--workers 4`（STR-004）；
  - 全量槽位（implement 起点 baseline 与 review 后 closure）→ 保持 `run-tests.sh --full --names-out`（STR-006）且不显式加 worker 标志（默认并行 `-n <effective> --dist load`）；
  - 引用 runner 真实参数面 `--workers <N|auto>`（STR-012）、退出码 0/1/2 与 `--names-out` 语义、嵌套/无 xdist 行为由既有 runner 契约拥有，本约定不改 runner；
  - 调用面投影：`stage-prompts.md` 第②段测试纪律行（可增补 operands）与 `## Test Budget Blocks`、`skills/internal/implement-feature/SKILL.md` 测试运行段、`skills/internal/create-tasks/SKILL.md` 测试任务指引、`agents/sdd-implement-coordinator.agent.md` / `agents/sdd-implement-executor.agent.md` Workflow step 4 —— 每面只带 operative tokens（`--workers 4` / `--serial` 至少一者或按上下文两者）或显式指针「owner：`efficiency-model.md` §2.9」，不复述完整判据表、不含裸解释器测试命令。
  - 兼容书写：`stage-prompts.md` 新行不得包含 `baseline-failed.txt`/`final-failed.txt`；若第②段测试行包含 `MUST` 与 `.specify/` 须保持 `.specify` 先于 `MUST`（c11 邻接不触发）。
- **Alternatives rejected**: 改 `run-tests.sh` 默认 worker 数/默认加 `--workers 4`（FR-017 / 086 契约禁止）；在 `stage-prompts.md` 全量定义约定（违 owner 单点，clarify 裁定 owner 是 efficiency-model §2.9）；新增 runner 参数/配置（FR-015 禁止）。
- **Rationale**: `efficiency-model.md` §2 已拥有两槽位预算与 `targeted-set-v1`，调用形态是其自然扩展；调用面只做受守卫投影。

### R-09 — 方向 4 守卫与代表性子集实测计划
- **Decision**: 新模块 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py`：
  - owner + 5 个调用面逐面断言存在 operative tokens 或 §2.9 指针（缺任一即红；drift 变异删除转红）；
  - 断言不出现裸解释器测试命令（与 `test_test_entry_guard.py` 口径一致，不重复其实现）；
  - 兼容守卫：`stage-prompts.md` 仍含 G5 五行、三段骨架、`baseline-failed.txt`/`final-failed.txt` 各恰一行、c11 邻接为假；`test_sdd_loop_driver_efficiency.py` 既有 TB/PC/PD/DI 保持绿；
  - 变异演练记录（删 `--workers 4` 或 owner 指针 → 红 → 恢复 → 绿）。
  - FR-018 代表性实测在 implement 执行并经 `run-tests.sh`：2 文件 8 节点默认 vs `--workers 4`；单节点/单文件默认 vs `--serial`；记录命令/结果集/退出码一致/mode 行 worker 数（≤4 或串行 1）/耗时；不设绝对阈值；读数落 implement `test-evidence/` 与 E3 行。
- **Alternatives rejected**: 只做静态文本守卫不做 runner 读数（FR-018 要求一致结果集与 worker 数受控证据）；把耗时写成绝对门槛（环境敏感，A-07 禁止）。
- **Rationale**: 静态 drift 守卫 + 动态小集读数双面闭合；plan 阶段不运行测试（E3 `not-run-docs-only`）。

### R-10 — 镜像/OAS 策略与受影响既有钉值更新
- **Decision**: 只改框架源（`skills/`、`agents/`、`docs/`? docs 非镜像、`.specify/specs/070/...` 非镜像），镜像由 `python3 scripts/python/sync-mirrors.py --write` 生成，验证 `--check` 零 NEW drift（基线 rc 0）。`regen-command-copies.py` 不运行（`templates/commands/` 零改动）。既有钉值更新仅 2 处哈希重钉（`tests/integration/test_skill_delegation_postprocessing.py`、`tests/contract/test_skill_delegation_owner_contract.py`）与 1 处夹具补 `write_isolation: "worktree"`（`tests/unit/test_wp_gate.py:_write_pair(overlap=False)`），其余测试新增或保持原样；不删除/跳过/弱化任何既有断言。3 个 `SKILL.md` 在 `test_expression_compatibility.py` 的既有豁免 markers 保留。
- **Alternatives rejected**: 手改 `.specify/` 镜像（宪法 XI 禁止）；为了免重钉而把 stage-prompts 哈希断言删除/通配（禁止）；改 `run-tests.sh` 使 086/098 契约变动（禁止）。
- **Rationale**: 最小重钉、断言强度不降；镜像由生成器产出无漂移。

### R-11 — 同作者目标审计委派（objective-analysis-gate）
- **Decision**: 触发条件成立：plan 产物（Constitution Check 评分对象、Post-Generation Quality Gate 评分对象）由本会话撰写；按 `.specify/shared/workflow/objective-analysis-gate.md` 派发 **2 个互不相交只读作用域**的 fresh-context 子代理审计：
  - Scope A：`plan.md` 的 Constitution Check 行（26 原则逐条）、EAS、Decision Tensions、Execution Premises/Inherited Blockers、SC Acceptance Coverage 与 requirements 的 FR/SC/Clarifications 一致性；
  - Scope B：`contracts/` 4 份条款、`data-model.md`、`quickstart.md`、`feature-ref.md` 之间的键/名称/计数/owner 路径/事实引用一致性及 FIS/EAS 边界。
  子代理只读，不写文件；每条 finding 以 `propagation_surface` 为首字段；主会话据以修复并在 `test-evidence/plan-audit.md` 记录条件、拆分、findings、处置与 downgrade rate；降级策略仅在连续两次派发失败时使用并显式标注。
- **Alternatives rejected**: 本会话自评（同作者检测弱证据，违反 gate）；派发一个覆盖全部产物的子代理（作用域重叠，违 § The gate 第 1 条）。

### R-12 — 计划阶段测试预算与关账形态
- **Decision**: plan 阶段只改 spec 文档、特性注册/详情与 dated 证据（无可执行/测试路径变更），按 `targeted-set-v1` 记 E3 `status=not-run-docs-only`（六项缩减字段），不运行 pytest/新增守卫；确定性门与只读测量脚本一次性记录到 `test-evidence/plan-gates.txt`；不改 `requirements.md` 的 FR/SC；Phase 1 计数在产物落盘后回填 plan.md；wrap-up 按既有 Run Determination / Exec Quant / Feedback Record / Close-out receipt 执行，source 参数缺失如实记 `not_evaluated`。
- **Alternatives rejected**: 在 plan 阶段跑守卫测试（未落地的测试无法运行；全量/定向预算禁止）；预写 Phase 1 计数（因果倒置，易漂移）；改 requirements 内容（本阶段只读）。

### R-13 — 契约条款采用域前缀编号（PD/CB/PA/TI），避免与 requirements 引用的外部 `C-xxx` 命名冲突
- **Decision**: 4 份契约的 46 条条款使用域前缀编号：方向 1 `PD-01…PD-09`（prompt discipline）、方向 2 `CB-01…CB-14`（context budget）、方向 3 `PA-01…PA-13`（parallel admission/merge）、方向 4 `TI-01…TI-10`（test invocation）。理由：`requirements.md` 在 plan 阶段只读，且它引用外部契约条款字面量 `C-001`/`C-016`/`C-069`/`C-070`/`C-071`/`C-073`/`C-074`（086/093 owner）；若本地条款使用 `C-xx` 前缀，`pre-analyze-check.py` 的 `check_references` 以本地前缀判定会把 requirements 中这 24 处外部引用误报为 84 条 `dangling-id` error，而 plan 阶段不得改 requirements 也不应用宽泛 waiver 掩盖。域前缀使这些外部引用落回 `external-clause` advisory（非阻塞），与 070 域前缀先例一致；`pre-analyze-check.py` 的 `definitions()` 仍按 `CLAUSE_DEF`（`[A-Z]{2,4}-\d{2}`）识别 46 条条款（summary `clauses=46`）。
- **Alternatives rejected**: (a) 改 requirements 的 C-xxx 引用格式以获得 C 前缀（违 plan 只读 requirements 与 FR/SC 不动约束）；(b) 用 `--waive dangling-id:requirements.md:<line>` 精确豁免（plain gate 命令不含 waive，不可复现 pass；且掩盖命名碰撞而非消除）；(c) 在本地契约里补 `C-001` 等外部 id 作桩（把他人契约条款冒充本地定义，污染 clause 集合与后续 coverage）；(d) 用 `md-bold-closed` C- 前缀并接受 84 error（门失败）。
- **Disclosed trade-off**: `clause_extract.py` 只识别 `C-\d+`，因此 4 份域前缀契约会被 `clause-form` 检查记为 `md-none` / 0 extractable clauses 并各发 1 条 advisory（4 条，非阻塞，070 同样有此已记录限制）；`pre-analyze` 的摘要仍计 `clauses=46`。tasks 阶段若启用 `account-clause-coverage.py`，按 070 先例在 tasks 的 Clause Coverage Model 中披露并手工认领 46 条；本特性不修改 `clause_extract.py`（共享检查器，越界）。
- **Revision trigger**: 若后续 plan 模板/pre-analyze 提供外部条款命名空间声明机制，或 requirements 移除外部 `C-xxx` 字面量、`clause_extract` 扩展识别域前缀 → 重开并评估迁移回 `C-01…C-46`。

## 3. 受影响既有钉住测试清单（精确）

| 测试文件 | 函数 / 位置 | 影响类型 | 同趟处置 |
|---|---|---|---|
| `tests/integration/test_skill_delegation_postprocessing.py` | `READ_ONLY_HASHES` 行 35–36；`test_feature_flags_and_readonly_deferred_pointer` 行 251–252 | 钉住 `stage-prompts.md` SHA-256 `53dba26a…` | 编辑后以新内容新哈希重钉；断言结构完全不变（只换值） |
| `tests/contract/test_skill_delegation_owner_contract.py` | `READ_ONLY_OWNER_HASHES` 行 43–45；`test_existing_owner_docs_untouched_and_no_second_definition` 行 266–268 | 同一 SHA-256 钉值 | 同上（第二处宿主） |
| `tests/unit/test_wp_gate.py` | `_write_pair(overlap=False)` 行 589；`test_preflight_admits_a_covered_plan` 行 665 等 4 用例 | 两独立不相交 write 包缺省 shared-tree 在新 WG-19 下将被拒 | 夹具补 `write_isolation: "worktree"`（pattern 仍 serial）保持 admit 断言；另新增 WG-19 正反/变异测试（同一文件） |
| `tests/contract/test_sdd_loop_driver_wp_gate.py` | 文件 docstring 行 43/59 提及 WG-18 | 文档性引用，无断言变更；新增 WG-19 契约面测试 | 追加 WG-19 用例与契约标题/段位断言，既有 WG-01…WG-18 用例保持 |
| `tests/contract/test_sdd_loop_driver_wp_coordination.py` | `test_model_doc_carries_the_runtime_projection` 行 301–316；新增 §13/§15 投影断言 | 新增规范文本，无既有 token 删除 | 保留全部既有断言，追加 WG-19/并行准入/合并判据的投影与 §13/§15 guard 断言 |
| `tests/contract/test_sdd_loop_driver_skill.py` | `test_c7_g5_discipline_lines_inlined`（230–252）、`test_c10_*`（291–318）、`test_c11_*`（422–436）、`test_c18_*`（400–407） | 钉住第②段既有内容与自包含 | 不修改文件；实现时保证全部保持绿（G5 五行/三段/无 c11 邻接/镜像同步） |
| `tests/contract/test_suite_tier_contract.py` | `test_the_two_slot_commands_request_the_full_tier` 行 560–583 | 钉住 `stage-prompts.md` 全量行恰 1 条/名字 | 不修改文件；新行不得含 `baseline-failed.txt`/`final-failed.txt` |
| `tests/contract/test_sdd_loop_driver_efficiency.py` | TB/PC/PD/DI 全套 | 钉住 efficiency-model §2 既有文本与 docs 指针 | 不修改；新增 §2.9 不改变既有 token/行计数 |
| `tests/contract/test_loop_state_recovery_contract.py` | 行 683–722（HR5 原词）、724–797（state-awareness 客户端中性/表逐行） | 钉住 HR5 原句与 state-awareness 中性/两表 | 不修改；新文本保留逐字原词、不含 `Feature NNN` / `.specify/specs/`、不改两表 |
| `tests/contract/test_loop_state_contract.py` | `Stage Artifact Map` / `Derived Mapping` 表行比对 | 钉住 state-awareness 两表 | 不修改；新子节不触碰两表 |
| `tests/contract/test_expression_compatibility.py` | `ALLOWED_POST_BASELINE_CHANGES` 行 624/715/723 | 既有 3 个 `SKILL.md` 豁免条目带 markers | 不修改；编辑后保留全部 markers（`监听签名唯一`/`--iter`/fact 路径；`one sanctioned exception`/`/speckit.sanitize --lane renumber`） |
| `tests/contract/test_test_entry_guard.py` | `RAW_INVOCATION` 扫描 | 禁止裸解释器测试命令 | 不修改；新文本只含 runner 入口与参数 |
| `tests/contract/test_dispatch_recipes_tdd_segment.py` | 行 106 断言 `write_isolation=worktree` 在 § budget section | 钉住 dispatch-recipes 既有 token | 不修改；指针追加不删除该 token |
| `tests/contract/test_non_regression_070.py` | `test_skill_sections_are_additive_only`、`test_docs_page_sections_are_additive_only` | 钉住 SKILL.md / docs H2 列表 | 不修改；不新增 H2（SKILL 只在 Hard Requirements 追加第 17 条；docs 只在既有节内补摘要） |
| `tests/contract/test_concurrency_high_order.py` | 并发契约与 C-074 高序执行体断言面 | FR-014：同趟追加 §13 并行准入/串行理由与 C-074 真实形态投影断言 | 修改新增断言；既有并发高序断言全部保留；EAS `pinned-test` 成员 |

## 4. 未决风险与应对

- **WG-19 读取闭集事实的路径**：`wp-gate.py` 在 `--repo` 缺省时用 cwd（仓库根）能读到；测试夹具若以 `tmp_path` 为 repo 且触发 WG-19 条件时，夹具需复制最小 `shared/declarations/facts/serial-reason.yaml` 或指向真实 repo（在 `tests/unit/test_wp_gate.py` 新用例内显式声明）；fact 不可读按 WG-05 exit 2 失败关闭，不静默放行。
- **`stage-prompts.md` 双哈希钉住**：两个测试文件各自持有同一 SHA-256；实现时必须同趟更新两处（Fact Impact Sweep F-1 列出两处）并确认二者新值一致。
- **`test_preflight_admits_a_covered_plan` 语义保持**：给 `_write_pair(overlap=False)` 加 `write_isolation: "worktree"` 后，原断言 `rc=0 / verdict=admit / findings=[]` 不变；另在新增 WG-19 用例里保留“shared-tree 无理由应拒绝”的反向断言，保证强度不降。
- **客户端中性**：所有新增 shipped 文本避免 `Feature 136`/`.specify/specs/136-`/绝对路径；`state-awareness.md` 另避免 `.specify/specs/`；`wp-gate.py` 注释只用通用词（不写本线 ID）。
- **文档门（Phase 1 质量门）**：每份契约使用 `md-bold-closed` 条款格式（`- **C-NN** ...`），条款编号跨 4 份文件连续 PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10；`quickstart.md` 每个示例单独声明前提与验证路径，不写预写绝对通过断言；Plan § Phase 1 Summary 计数在落盘后回填。
