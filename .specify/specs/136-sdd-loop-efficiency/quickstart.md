# Quickstart: 136-sdd-loop-efficiency — 可执行验证场景

**Feature**: 136-sdd-loop-efficiency（SDD Loop Efficiency / SDD 循环效率）
**Stage**: plan（Phase 1 交付）
**约定**:
- 每个场景的示例**逐例标注状态**：`executed-at-plan` = 本 plan 阶段已实际运行并把完整输出落盘；`planned-post-implement` = 实现阶段（implement/tasks 后）才可执行，逐例列明前提（premises）。未执行的示例绝不被当作已验证。
- 测试命令一律经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh`；单文件/单节点用 `--serial`，一般定向小集用 `--workers 4`，全量槽位用 `--full --names-out` 默认并行。
- 临时夹具仅放受制裁临时根 `<worktree>/.specify/.tmp/`（已忽略）；场景结束清理自身创建的文件，不触碰他线 worktree/状态脊/tmp 或主仓脏文件。
- 期望结果为陈述时均与实际执行路线（本阶段已执行或由契约测试钉住）一致；计数取自实际输出，不预写。

## S-1 — 方向 1：第②段五类纪律与守卫（planned-post-implement）

- **目标**: 第②段代码围栏块携带五类纪律与 `token-efficiency.md` 指针；相邻 surface 无第二定义点；移除任一类使具名守卫转红。
- **前提（premises，尚未满足——实现阶段交付后成立）**: `skills/external/sdd-loop-driver/references/stage-prompts.md` 已按 PD-02/PD-03 追加纪律行；新守卫 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 已落盘（EAS 成员）；该守卫由 contract PD-05/PD-07 钉住。
- **命令**（单一测试文件按约定用 `--serial`）：
  ```bash
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --serial \
    tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q
  ```
- **期望/判据**: 退出码 0，具名测试覆盖五类条款与指针；在临时副本写入“删除任一类”的变异后同一命令退出码 1 且失败消息点出缺失类别；恢复后 `git diff -- src` 为空（变异只作用于临时副本，不改真实文件）。
- **验证路径**: contract PD-01…PD-09；implement 阶段记录变异红跑与恢复证据。

## S-2 — 方向 2：上下文预算条款与真实 `check-spine` 交接夹具（planned-post-implement）

- **目标**: `state-awareness.md` 生命周期节 + `SKILL.md` HR17 含 CB-02…CB-11 条款；含必填键的 `reentry-required` 交接经真实 `loop-state.py --action check-spine` 得 `result=pass`/rc 0；缺键/非 `spine_` 键失败；`snapshot`/`recover` dry-run 语义不变。
- **前提**: `state-awareness.md`、`SKILL.md` 已按 CB-01…CB-11 编辑；新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py` 已落盘（EAS 成员）；该守卫由 contract CB-12/CB-13 钉住；`loop-state.py` 未改动。
- **命令**:
  ```bash
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --serial \
    tests/contract/test_sdd_loop_driver_context_budget.py -q
  ```
- **期望/判据**: 退出码 0；夹具内真实 `loop-state.py --action check-spine --line-id <line> --spine <fixture>` 对完整键集返回 rc 0、`result=pass`、`reason=valid`、`violations=[]`；缺任一必填键或 `next_action` 非 `spine_` 键返回 rc 1 与对应违规码；删除 80% 触发句的变异使具名测试退出码 1，恢复后退出码 0。
- **验证路径**: contract CB-01…CB-14；`tests/contract/test_loop_state_recovery_contract.py` 与 `test_loop_state_contract.py` 保持绿。

## S-3 — 方向 3：WG-19 门检正反夹具（planned-post-implement）

- **目标**: `wp-gate.py` 新增 WG-19（`serial-unjustified`，blocking reject，exit 1）；共享树无理由的两独立不相交写包计划被拒；`write_isolation=worktree` 或合法闭集理由+非空证据的计划被接受；`pattern=parallel` 含写包仍被 WG-11 拒绝。
- **前提**: `skills/external/sdd-loop-driver/scripts/wp-gate.py` 已实现 WG-19 并读取 `shared/declarations/facts/serial-reason.yaml`（EAS 成员）；`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 标题已为 WG-01…WG-19；WG-19 夹具并入 `tests/unit/test_wp_gate.py` / `tests/contract/test_sdd_loop_driver_wp_gate.py` / `tests/contract/test_sdd_loop_driver_wp_coordination.py`（contract PA-05…PA-07 钉住）。
- **命令示例**（fixture 路径由新测试生成；此示例为契约测试所钉住的调用形态）：
  ```bash
  python3 skills/external/sdd-loop-driver/scripts/wp-gate.py \
    --plan-json <tmp>/plan-shared-tree.json --stage plan --check plan --repo .
  ```
- **期望/判据**: 负向夹具（两独立不相交 write 包、缺省 shared-tree、无 `serial_reason_code`）退出码 1、JSON `verdict="reject"`、findings 含 `serial-unjustified`；正向夹具（`write_isolation: "worktree"` 或闭集理由 + 非空证据）退出码 0、`verdict="admit"`；输入事实缺失且候选触发时退出码 2（由测试夹具临时仓库模拟，不在真实仓删除事实）。
- **验证路径**: contract PA-05…PA-07；`tests/unit/test_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_gate.py`、`test_sdd_loop_driver_wp_coordination.py` 新增用例与既有 WG-01…WG-18 用例。

## S-4 — 方向 3：纯证据/文档小包合并判据（planned-post-implement）

- **目标**: 3 个纯文档/证据小包合并为 1 个有界包（`required_outputs`/`outputs` 枚举全部原输出、`owned_paths` 并集、每结果包恰 1 fresh-context E6 verifier）；含源码/测试/模板/代理/技能/脚本/shared 写路径或越界/成环计划不合并；verdict 缺失/畸形/歧义判 fail。
- **前提**: `decomposition-model.md` §13/§15 已按 PA-08/PA-09 编辑；新守卫 `tests/contract/test_sdd_loop_driver_package_merge.py` 已落盘（EAS 成员；内含 test-only `merge_packages()` 模型，无新运行时代码）；contract PA-10 钉住该测试。
- **命令**:
  ```bash
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --serial \
    tests/contract/test_sdd_loop_driver_package_merge.py -q
  ```
- **期望/判据**: 退出码 0；合并夹具 verifier 派发数严格小于原包数且每结果包恰 1 个 verifier/verdict；白名单外/越界/成环夹具 `decision="no-merge"`；VI-01…VI-06 / SD-09…SD-12 既有测试保持绿。
- **验证路径**: contract PA-08…PA-10；`tests/contract/test_sdd_loop_driver_wp_coordination.py` 既有 VI/SD 用例。

## S-5 — 方向 4：调用约定与代表性子集读数（planned-post-implement）

- **目标**: owner §2.9 与 5 个调用面被 drift 守卫固定；代表性子集默认 vs 显式约定结果集/退出码一致且 worker 数受控；耗时只作可比读数、不作绝对阈值。
- **前提**: `efficiency-model.md` §2.9 与 5 个调用面已按 TI-01…TI-04 编辑；新守卫 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` 已落盘；`scripts/bash/run-tests.sh` 未改动（clause TI-07）；代表性子集文件在岗已实测（`test_reanchoring_contract.py` 4 tests、`test_sdd_workflow_removed.py` 4 tests = 2 文件 8 节点）；runner 已实测支持 `--workers <N|auto>` / `--serial` / `--full` / `--names-out`（`clarify-owner-facts.txt`）。
- **命令（implement 阶段逐条执行并记录读数）**:
  ```bash
  # 单文件守卫（按约定 --serial）
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --serial \
    tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q
  # 一般定向小集：显式约定 vs 默认对照
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --workers 4 \
    tests/contract/test_reanchoring_contract.py tests/contract/test_sdd_workflow_removed.py -q
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh \
    tests/contract/test_reanchoring_contract.py tests/contract/test_sdd_workflow_removed.py -q
  # 单节点/单文件：显式 --serial vs 默认对照
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --serial \
    tests/contract/test_reanchoring_contract.py::test_owner_document_carries_both_concepts_and_the_tiers -q
  # 全量槽位（仅 implement 起点 baseline 与 review 后 closure 两处；默认并行，不加 worker 标志）
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --full --names-out \
    .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt
  ```
- **期望/判据**: 显式与默认调用的 passed/failed 结果集与退出码一致；runner mode 行显示 `--workers 4` 路径 worker 数 ≤4、`--serial` 路径串行 1；`--full --names-out` 只出现在两槽位且默认并行；耗时读数记录为可比数值，不写绝对阈值；写守卫变异（删 `--workers 4` 或 §2.9 指针）使 drift 守卫退出码 1，恢复后 0。
- **清理（teardown）**: 上述定向调用不写仓库文件（`--names-out` 仅全量槽位写 spec 目录清单）；若夹具创建临时目录，位于 `.specify/.tmp/` 且场景结束删除自建目录。
- **验证路径**: contract TI-01…TI-10；implement 阶段 `test-evidence/` 读数。

## S-6 — 镜像同步与零漂移（planned-post-implement，基线已实测）

- **目标**: 所有触及镜像的框架源编辑后由 `sync-mirrors.py` 投影，`--check` 零 NEW drift；不手改 `.specify/` 镜像；`templates/commands/` 与 per-tool 副本不变。
- **前提**: 源文件编辑已完成；`sync-mirrors.py` 在位（已实测基线 rc 0）；`regen-command-copies.py` 不运行（无模板改动）。
- **命令**:
  ```bash
  python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver
  python3 scripts/python/sync-mirrors.py --write --only skills/internal/implement-feature
  python3 scripts/python/sync-mirrors.py --write --only skills/internal/create-tasks
  python3 scripts/python/sync-mirrors.py --write --only agents
  python3 scripts/python/sync-mirrors.py --check
  ```
- **期望/判据**: 前四条 rc 0 生成对应镜像；`--check` rc 0（基线 2026-12-23 实测 rc 0，判据为无 NEW drift）；`tests/contract/test_sdd_loop_driver_skill.py::test_c18_mirror_pair_no_drift` 与 `test_sdd_loop_driver_efficiency.py::test_di_05_delivery_and_mirror` 绿。
- **清理**: `--write` 只更新受管镜像路径，无临时文件残留。

## S-7 — 本阶段确定性门与只读基线（executed-at-plan）

- **目标**: plan 产物落盘后一次批量验证：requirements 校验、plan 预检、Decision Tensions 校验、flow-class 查询、镜像基线、工作树状态。
- **前提（已满足，本阶段实际执行）**: `requirements.md` 不变；Phase 1 产物已落盘；当前分支 `136-sdd-loop-efficiency`。
- **命令（本阶段实际执行；完整输出见 `test-evidence/plan-gates.txt`）**:
  ```bash
  python3 .specify/scripts/python/validate-requirements.py .specify/specs/136-sdd-loop-efficiency/requirements.md
  python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py \
    --spec-dir .specify/specs/136-sdd-loop-efficiency --stage plan --repo .
  python3 .specify/scripts/python/validate-decision-tensions.py \
    --spec .specify/specs/136-sdd-loop-efficiency
  python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:136-sdd-loop-efficiency"
  python3 scripts/python/sync-mirrors.py --check
  git status --porcelain
  ```
- **实际读数**: 见 `test-evidence/plan-gates.txt`（由本阶段实际运行写入；列 status/decision/errors/advisories/records）。基线参照：`validate-requirements` status ok 0 error/0 warning；`flow-class-check` execution / - / source=declaration；`sync-mirrors --check` rc 0；`pre-analyze-check --stage plan` 与 `validate-decision-tensions` 读数以该文件为准。
- **清理**: 只读命令，无写盘（`git status` 仅列本阶段预期产物与未跟踪 observer `journal.md`）。

## S-8 — 客户端中性与既有钉住兼容（planned-post-implement）

- **目标**: 新增 shipped 文本零客户端中性违规；既有 G5/骨架/自包含/全量行/HR5 原词/state-awareness 中性/两表/expression 豁免 markers 保持绿；两处 stage-prompts SHA-256 新值重钉后绿。
- **前提**: implement 完成全部 owner 与测试编辑、镜像同步且两处 SHA-256 已重钉；所有命令经 `run-tests.sh`。
- **命令**:
  ```bash
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --workers 4 \
    tests/contract/test_shipped_surface_client_neutrality.py \
    tests/contract/test_sdd_loop_driver_skill.py \
    tests/contract/test_loop_state_recovery_contract.py \
    tests/contract/test_loop_state_contract.py \
    tests/contract/test_suite_tier_contract.py \
    tests/contract/test_sdd_loop_driver_efficiency.py \
    tests/contract/test_expression_compatibility.py \
    tests/contract/test_non_regression_070.py \
    tests/integration/test_skill_delegation_postprocessing.py \
    tests/contract/test_skill_delegation_owner_contract.py -q
  ```
- **期望/判据**: 全部通过、无断言削弱；`test_shipped_surface_client_neutrality.py` 无新增 KNOWN_DEBT 违规；两处哈希测试断言结构不变仅值更新；`test_expression_compatibility.py` 三个 `SKILL.md` 豁免 markers 仍在。
- **验证路径**: contract PD-06/PD-08/CB-13/CB-14/TI-06/TI-07/TI-10。

## S-9 — EAS 包含性与范围闭合（planned-post-implement / closure）

- **目标**: 实现变更集 ⊆ EAS ∪ 规格子树 ∪ 阶段记录类；无新增技能/命令/第二机制/依赖；无 push；未触碰 135 与主仓脏文件。
- **前提**: implement 完成并合并前；基线 feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` 固定。
- **命令**:
  ```bash
  git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b..HEAD
  git ls-files --others --exclude-standard
  ```
- **期望/判据**: 两条输出的并集逐项属于 `plan.md` § Expected Artifact Set 具名成员 ∪ `.specify/specs/136-sdd-loop-efficiency/` 子树 ∪ 阶段 wrap-up 记录类；允许集外路径数 = 0；无新增 `skills/`/`templates/` 技能或命令；`templates/commands/` 与 `.opencode/`/`.claude/`/`.qoder/`/`.github/` 命令副本零改动；未 push（`git status -sb` 无 ahead/upstream 推送记录）。
- **清理**: 只读命令。

## S-10 — 全量两槽位（implement baseline 与 review 后 closure，planned-post-implement）

- **目标**: 两槽位按既有 `efficiency-model.md` §2 执行：implement 起点 `baseline` 与 review 后 `closure`；名称级 `comm -13` 无新增失败；implement 内无第二次全量。
- **前提**: implement 启动时执行 baseline；review 通过后执行 closure；`run-tests.sh` 未改动（TI-07）。
- **命令**:
  ```bash
  # implement 起点（E2 行；仅此槽位写 baseline-failed.txt）
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --full \
    --names-out .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt
  # review 通过后、合并前（closure 槽位；写 final-failed.txt）
  SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh --full \
    --names-out .specify/specs/136-sdd-loop-efficiency/final-failed.txt
  comm -13 .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt \
    .specify/specs/136-sdd-loop-efficiency/final-failed.txt
  ```
- **期望/判据**: 两槽位各恰一次（`in-slot-rerun` 仅 closure 后且带触发/证据）；`comm -13` 输出为空（无新增失败名）；`audit-test-budget.py --stage-check closure` 摘要 `slots=baseline:1 closure:1` 且 `stages=8 complete=8`（读数以实际输出为准）；`--names-out` 文件为单一排序去重失败名清单。
- **清理**: 保留槽位清单文件为既有证据（非临时）。
