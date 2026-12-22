# Feature Reference: 136-sdd-loop-efficiency

**Feature ID**: 136
**Feature Name**: SDD Loop Efficiency（SDD 循环效率）
**Spec Directory**: `.specify/specs/136-sdd-loop-efficiency/`
**Requirements**: `.specify/specs/136-sdd-loop-efficiency/requirements.md`（23 FR / 8 SC / 13 Shared Strings；`**Input**` 逐字委托）
**Flow Class**: `execution`（Flow Type `-`）
**Lifecycle**: `.specify/features.md` 136 行 + `.specify/features/136-sdd-loop-efficiency.md`；本阶段 `Draft → Planned`

## 1. 绑定与演化关系

- Feature 136 为委托固定身份（clarify 2026-12-22 reuse-first 复扫确认保留独立 Feature，不改绑、不新建重复条目；`135` 为并行活跃线，不占号不顺延、不预留行）。
- 既有 owner 引用（只读或最小增量，不复制其规则/闭集）：
  - `058` 无人值守 SDD 循环驱动（驱动手册与 references；`063`/`067`/`075` 为演化切片）；
  - `064` Subagent 并发归属、Line Registry、worktree-per-write-line、集成队列；
  - `070` WP 模型 / `wp-gate.py` / WP·SD·VI 契约（本特性只同步 `wp-gate.md` 至 WG-01…WG-19 与 `decomposition-model.md` §12/§13/§15）；
  - `069`/`075` 类别轴与两槽位测试预算（`efficiency-model.md` §2）；
  - `086`/`098` 测试运行器契约（只读消费，零改动）；
  - `093` 并发闭集事实（`serial-reason.yaml` / `concurrency-slot-and-reserve.yaml` / `effective-concurrency.yaml`，只读引用，不新增码值）；
  - `119` Driver Gate Batch、`134` Skill Delegation（正交，不改其规则）。

## 2. 交付根与镜像映射

**共享交付根**（`overlap-check.py` 判据面；本特性不新增顶层目录）:
- `skills/external/sdd-loop-driver/`
- `skills/internal/implement-feature/`
- `skills/internal/create-tasks/`
- `agents/`
- `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`
- `tests/contract/`、`tests/unit/`、`tests/integration/`
- `docs/reference/skills/sdd-loop-driver.md`

**镜像映射（由 `scripts/python/sync-mirrors.py` 生成，不手改镜像）**:

| 源文件（编辑） | 镜像/生成投影（必须一致） | 验证 |
|---|---|---|
| `skills/external/sdd-loop-driver/SKILL.md` | `.specify/skills/sdd-loop-driver/SKILL.md`（pair `skills/external → .specify/skills`） | 编辑前基线 rc 0；编辑后 `--check` 无 NEW drift |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | 同上 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | 同上 |
| `skills/external/sdd-loop-driver/references/decomposition-model.md` | `.specify/skills/sdd-loop-driver/references/decomposition-model.md` | 同上 |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | `.specify/skills/sdd-loop-driver/references/state-awareness.md` | 同上 |
| `skills/external/sdd-loop-driver/references/efficiency-model.md` | `.specify/skills/sdd-loop-driver/references/efficiency-model.md` | 同上 |
| `skills/external/sdd-loop-driver/scripts/wp-gate.py` | `.specify/skills/sdd-loop-driver/scripts/wp-gate.py` | 同上 |
| `skills/internal/implement-feature/SKILL.md` | `.specify/skills/internal/implement-feature/SKILL.md`（pair `skills/internal → .specify/skills/internal`） | 同上 |
| `skills/internal/create-tasks/SKILL.md` | `.specify/skills/internal/create-tasks/SKILL.md` | 同上 |
| `agents/sdd-implement-coordinator.agent.md` | `.specify/agents/templates/sdd-implement-coordinator.agent.md`（pair `agents → .specify/agents/templates`） | 同上 |
| `agents/sdd-implement-executor.agent.md` | `.specify/agents/templates/sdd-implement-executor.agent.md` | 同上 |
| `docs/reference/skills/sdd-loop-driver.md` | —（docs 非镜像） | 无镜像义务；H2 集合保持 |
| `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` | —（spec 树非镜像） | 无镜像义务；WG 契约标题/条款同步 |
| `scripts/bash/run-tests.sh` | —（**零改动**，仅既有 projected mirror 保持） | 不触碰；`sync-mirrors.py --check` 保持 rc 0 |

`templates/commands/*` 与 per-tool 命令副本：**零改动**（clarify 实测 0 命中；不运行 `regen-command-copies.py`）。

## 3. FR → 条款映射（23/23）

| FR | 主题 | 契约条款（按条款 FR 引用标签） | 验证面 |
|---|---|---|---|
| FR-001 | `**Input**` 逐字与委托范围承载 | —（requirements 自身逐字；SC-008） | `test-evidence/verbatim-check.txt`；plan `Execution Premises` / SC coverage |
| FR-002 | 方向 1 唯一 owner `stage-prompts.md` 第②段 + 五类纪律 + 指针 | PD-01, PD-02, PD-03, PD-04 | 新守卫 `stage_prompt_discipline`；PD-05/PD-07 |
| FR-003 | 相邻 surface 仅指针/受守卫投影；派发原样携带 | PD-04, PD-09 | 新守卫二次定义扫描；PD-01/PD-05 |
| FR-004 | 方向 1 确定性守卫 + 既有钉住兼容 + 哈希重钉 | PD-05, PD-06, PD-07 | TI-06；两处哈希重钉测试 |
| FR-005 | 方向 2 owner 上下文预算/禁回读/摘要上限指针/投影恢复 | CB-01, CB-02, CB-03, CB-04 | 新守卫 `context_budget` |
| FR-006 | 80%/压缩触发、客户端中性边界交接、交接键集、check-spine、重入复用 | CB-05, CB-06, CB-07, CB-08, CB-09, CB-10, CB-12 | 真实 `check-spine` 夹具；CB-13 变异 |
| FR-007 | 晚到 watcher 结果重导；HR4/HR5/HR9 与 watcher 语义保持 | CB-01, CB-04, CB-09, CB-11 | CB-14 客户端中性/既有守卫 |
| FR-008 | 方向 2 确定性守卫 + 真实 check-spine pass + 变异 | CB-12, CB-13, CB-14 | 新守卫 `context_budget` |
| FR-009 | 写包并行准入判据 + 串行闭集理由/证据/三元组 | PA-01, PA-02, PA-03, PA-12 | WG-19/§13 夹具；PA-04/PA-11 |
| FR-010 | `wp-gate.py` WG-19（`serial-unjustified`）+ 070 契约同步 | PA-05, PA-06, PA-07 | 三个既有 WP 测试文件 + `package_merge` 守卫 |
| FR-011 | C-074 真实执行形态报告 | PA-02, PA-04 | 既有 C-074 与并发契约测试 |
| FR-012 | 纯证据/文档小包合并闭判据 | PA-08, PA-10 | 新守卫 `package_merge` |
| FR-013 | 每包独立 fresh-context verifier + E6 verdict 保持 | PA-09, PA-10 | 新守卫 `package_merge`；既有 VI/SD 测试 |
| FR-014 | 方向 3 owner 接线、093 契约保持、136 自身受约束 | PA-07, PA-11, PA-12 | 既有 WP/并发高序/模拟器测试增补断言；`package_merge` |
| FR-015 | 方向 4 唯一 owner §2.9 + 选择映射 + runner 参数现实 | TI-01, TI-02, TI-03 | 新守卫 `test_invocation_convention` |
| FR-016 | 调用面投影（tokens/指针）与 drift 守卫 | TI-04, TI-05, TI-06 | 新守卫 `test_invocation_convention`；`test_test_entry_guard` |
| FR-017 | `run-tests.sh` 与 086/098 契约/钉住测试零改动 | TI-03, TI-07 | 086/098 契约与 4 个既有钉住测试 |
| FR-018 | 方向 4 守卫 + 代表性子集读数 + 变异 | TI-05, TI-08, TI-09 | implement 读数记录与变异演练 |
| FR-019 | one-source-of-truth / 复用-first / 不建第二机制 | PD-09, PA-02, PA-08, PA-11, PA-12, TI-10 | 各方向 owner 条款与结构化检索 |
| FR-020 | 框架源→镜像生成器零漂移 + 客户端中性 | PD-08, CB-14, PA-13, TI-10 | 镜像映射表；客户端中性测试 |
| FR-021 | 既有钉住测试同步不削弱 + 变异演练 + 两槽位全量 | PD-06, PD-07, PA-07, TI-06, TI-07, TI-09 | EAS `pinned-test` 成员；基线失败名 `comm -13` |
| FR-022 | 硬边界：质量门/哨兵/阶段链/预算/不 push/135 隔离 | PD-09, PA-12, TI-10 | plan Summary/Assumptions/SC-008 |
| FR-023 | 文档同步与可发现性（指针不复制；glossary 不变） | PA-13, TI-10 | docs 既有 H2 内更新 |

**条款总数**: 46（PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10，4 份契约：`prompt-discipline` PD-01…PD-09 / `context-budget` CB-01…CB-14 / `parallel-admission-and-merge` PA-01…PA-13 / `test-invocation-convention` TI-01…TI-10）。FR 覆盖 23/23。

## 4. SC → 证据映射（8/8）

| SC | Path | 验收场景 | 验证路径 / 证据 |
|---|---|---|---|
| SC-001 | final | US1 场景 1、2、3 | 新守卫 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` + 变异记录；既有 `test_sdd_loop_driver_skill.py`（G5/骨架/自包含/镜像）与 `test_suite_tier_contract.py`；两处 stage-prompts 哈希新值重钉 |
| SC-002 | final | US2 场景 1、2、3、4 | 新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py`（真实 `loop-state.py --action check-spine` pass/失败夹具、snapshot/recover dry-run）；`test_loop_state_recovery_contract.py` / `test_loop_state_contract.py` 保持绿 |
| SC-003 | final | US3 场景 1、2、3、4 | WG-19 正反夹具（`test_wp_gate.py`/`test_sdd_loop_driver_wp_gate.py`/`test_sdd_loop_driver_wp_coordination.py`）+ 调度准入/串行理由夹具 + C-074 记录 + 既有 C-069…C-074 测试 |
| SC-004 | final | US4 场景 1、2 | 新守卫 `tests/contract/test_sdd_loop_driver_package_merge.py`（合并/不合并夹具、verifier 派发计数、E6 verdict 覆盖/失败判 fail）+ 既有 VI/SD 测试 |
| SC-005 | final | US5 场景 1、2、3 | 新守卫 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` + `test_test_entry_guard.py`；086/098 契约与钉住测试零改动全绿；代表性子集默认 vs `--workers 4` / `--serial` 读数（implement 记录） |
| SC-006 | supporting | US6 场景 1 | 变更集与结构化检索输出；`sync-mirrors.py --check` rc 0；`test_shipped_surface_client_neutrality.py` 零违规；docs/glossary 检查 |
| SC-007 | supporting | US6 场景 2 | 既有钉住测试 diff/输出、方向 1/2/4 变异演练记录、两槽位 `--full --names-out` 与 `comm -13`、无 push |
| SC-008 | supporting | US1 场景 1（委托保真）、US6 场景 2 | `test-evidence/verbatim-check.txt`；feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` 变更集归类 vs `plan.md` EAS；non-goals 核对 |

**FR → SC 承载**（与 `requirements.md` § Measurable Outcomes 各 SC 承载列表逐项一致）：SC-001→FR-002,003,004；SC-002→FR-005,006,007,008；SC-003→FR-009,010,011；SC-004→FR-012,013；SC-005→FR-015,016,017,018；SC-006→FR-019,020,023；SC-007→FR-021,022；SC-008→FR-001,022。**注**：`requirements.md` 的 SC 承载列表未点名 FR-014（requirements 在 plan 阶段只读，不改其内容）；FR-014 的证据义务由契约 PA-07/PA-11/PA-12 与 SC-003/SC-006/SC-007 的验收运行共同承载（见 plan PA13/审计记录 `test-evidence/plan-audit.md`）。

## 5. Expected Artifact Set 映射要点

`plan.md` § `### Expected Artifact Set` 为唯一完整清单（标准成员 + 13 个框架/文档源文件 + 11 个镜像文件 + 4 个新守卫模块 + 6 个既有测试文件 + 2 个 lifecycle 载体 + 3 个 handoff-governance 成员 = 50 成员）。关键映射：
- 方向 1: `stage-prompts.md`（owner）+ `dispatch-recipes.md`/`decomposition-model.md`（指针）+ 新守卫 + 2 个哈希重钉测试（`test_skill_delegation_postprocessing.py`、`test_skill_delegation_owner_contract.py`）。
- 方向 2: `state-awareness.md` + `SKILL.md` + 新守卫（`context_budget`）。
- 方向 3: `decomposition-model.md` + `wp-gate.py` + `wp-gate.md`（070 契约）+ 3 个既有 WP 测试文件 + 并发高序契约测试（FR-014 断言增补）+ 新守卫（`package_merge`）。
- 方向 4: `efficiency-model.md` §2.9 + `stage-prompts.md` 投影 + `implement-feature/SKILL.md` + `create-tasks/SKILL.md` + 两个 implement 角色模板 + `docs/reference/skills/sdd-loop-driver.md` + 新守卫（`test_invocation_convention`）。
- 镜像投影：全部 11 个 `.specify/` 目标由 `sync-mirrors.py --write` 生成，不手改。
- Lifecycle: `.specify/features/136-sdd-loop-efficiency.md` 与 `.specify/features.md`（136 行 + 文件级 Last Updated）；`Total Features` 128 不变。

## 6. 不在本特性变更面（边界）

- 不改 `scripts/bash/run-tests.sh`、086/098 契约及其 4 个钉住测试、`templates/commands/` 与 per-tool 命令副本、`.specify/glossary.md`、`.specify/constitution.md`、`.specify/instructions.md`。
- 不改 070 的 `work-package-model.md` / `scheduler-and-dispatch.md` / `verification-and-integration.md` 条款集合；不改 093 三份并发事实文件。
- 不新增技能、命令、调度器、队列、daemon、第二状态存储/ledger/registry、第三方依赖。
- 不触碰 135 线 worktree/状态脊/journal/临时日志与主仓既有脏文件；不 push。
- 不改 `requirements.md` 的 FR/SC 内容（仅本阶段不改；clarify 已定稿）。

## 7. 生命周期与登记

- `features.md` 136 行与本详情文件同步 `Draft → Planned`（plan 阶段上限；`Implemented` 归 `/speckit.implement`）；`Last Updated` 记录 plan 落账读数；`Total Features` 128 与实际数据行数保持一致。
- 无新 Feature 行、无合并/拆分；不触碰 135 行（不存在于 master 表）。
