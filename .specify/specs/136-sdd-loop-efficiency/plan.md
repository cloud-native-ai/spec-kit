# Implementation Plan: 136-sdd-loop-efficiency — SDD Loop Efficiency（SDD 循环效率）

**Branch**: `136-sdd-loop-efficiency` | **Date**: 2026-12-23 | **Spec**: `.specify/specs/136-sdd-loop-efficiency/requirements.md`
**Requirement → Feature**: `136-sdd-loop-efficiency` → Feature 136 SDD Loop Efficiency（SDD 循环效率）
**Input**: Specification from `.specify/specs/136-sdd-loop-efficiency/requirements.md`（23 FR / 8 SC / 13 Shared Strings / A-01…A-13 / RS-001…RS-007 / EP-001…EP-008；Clarifications Session 2026-12-22 已写回），`.specify/constitution.md` v1.23.0，Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → 阶段门禁 → 同作者只读审计 → Feature Integration → 提交），后件消费前件已落盘输出；两次同作者只读审计为只读检测调用，无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把委托原文（`requirements.md` `**Input**` 逐字承载；283 字符 / 453 字节）的四个效率方向收敛为可判定、可守卫、可度量的设计 bundle，全部落在既有 owner 表面，不新增第二套机制/存储/注册表/调度器/运行时/依赖，不放宽 U4/analyze/review 质量门或哨兵/watcher 语义：

- **方向 1 — 工具批处理与阅读最小化（PD-01…PD-09）**：唯一运行时 owner = `stage-prompts.md` § 第②段代码围栏块新增五类纪律（禁 `sed`/`cat`/`grep`/`echo` 碎片逐文件读取；优先 `Read`/`Grep`/`Glob` 或单次脚本批量提取；同批只读检查合并为一次工具调用；只读任务所需行段/条款而非整文件反复注入；批量落笔后一次跑校验门）+ 指向 `.specify/shared/guidelines/token-efficiency.md` 摘要优先/升级阶梯的来源指针（不复制阈值表）；相邻 surface 只许指针/受守卫短投影；新守卫 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 逐类断言且变异删类转红；既有 G5 五行/三段骨架/c11 自包含/full-tier 行计数保持，两处 stage-prompts SHA-256 钉值同趟新内容重钉。
- **方向 2 — Driver 上下文预算与阈值交接（CB-01…CB-14）**：详细 owner = `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约新增子节（禁回读 `raw-*.jsonl`/大 `log-*.log`/整份 evidence；摘要/verdict 计数/`git diff --stat`/`loop-state.py snapshot` 投影；工具输出摘要上限以 `token-efficiency.md` 小文件阈值指针引用；配置窗口 80% 单点 owner 值或宿主压缩事件先到即触发；客户端中性——宿主无读数时在阶段/包边界检查点强制交接，不要求客户端专有字段）；交接写入既有状态脊机读 fence：`spine_schema: v1`、`spine_state: reentry-required`（[[STR-003]]）、`spine_stage`、`spine_attempt`、`spine_last_verdict`、`spine_evidence`、`spine_next_action`（[[STR-011]]），写前运行 `check-spine`（扩展调用点）；复用既有 snapshot/check-spine/recover 与重入通道，保留运行中子进程、不重派已完成阶段、不建第二存储；晚到/后台 watcher tool_result 用 `watch-target.sh --once` + `snapshot` 重导权威状态；HR4/HR5/HR9 与 watcher 判定/退出码逐字保持；`SKILL.md` Hard Requirements 追加第 17 条运行期指针（不新增 H2）；新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py` 以真实 `loop-state.py --action check-spine` 夹具证明交接记录 `result=pass`/rc 0 并做变异红跑。
- **方向 3 — 写包并行准入、WG-19 与纯证据/文档小包合并（PA-01…PA-13）**：`decomposition-model.md` §13 定义并行准入（≥2 就绪写包 + `owned_paths` 文件级两两不相交 + 合法 fork/subprocess 承载 + 扣 reserve 后预算允许 → MUST 选 [[STR-001]] `write_isolation=worktree` 经既有 [[STR-008]] worktree-per-write-line/集成队列；否则 [[STR-002]] `shared-tree` 串行并记录 `serial-reason.yaml` 闭集 6 码理由 + 证据形态 + `requested`/`effective`/`effective_reason`；C-074 如实报告）；`wp-gate.py` 新增 **WG-19**（[[STR-009]]，blocking reject，finding `serial-unjustified` [[STR-010]]，`--check plan` 与 `--check preflight` 覆盖，闭集码经 stdlib 从 `serial-reason.yaml` 读取，无第二份字面量，fact 不可读且候选触发 → exit 2），同步 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 标题 `WG-01…WG-19`；纯证据/文档小包合并闭白名单（`.specify/specs/<feature-spec-dir>/` 或 `docs/`，排除源码/测试/模板/代理/技能/脚本/shared 写路径）与有界/无环/输出枚举判据落 §13（test-only 模型守卫 `tests/contract/test_sdd_loop_driver_package_merge.py`，不新增运行时引擎）；每结果包仍恰一 fresh-context verifier 写既有 E6 verdict（§15 / VI-01 语义不变）；既有 WP 测试同趟增补 WG-19 正反/变异与夹具 `write_isolation` 更新。
- **方向 4 — 定向测试调用约定（TI-01…TI-10）**：唯一 owner = `efficiency-model.md` §2 新增子节 **§2.9 定向测试调用约定**（单测节点/单测文件 → 唯一入口 [[STR-007]] 携带 [[STR-005]] `--serial`；一般定向小集 → [[STR-004]] `--workers 4`；全量槽位 → [[STR-006]] `run-tests.sh --full --names-out` 默认并行且不放宽 worker 标志；引用既有 `--workers <N|auto>` [[STR-012]]、退出码 0/1/2、`--names-out` 语义）；调用面闭集（`stage-prompts.md` 第②段 + 测试预算块、`implement-feature` / `create-tasks` 技能、两个 implement 角色模板）仅携带 operative tokens 或 §2.9 指针；新守卫 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` 逐面 drift + 变异红跑；`scripts/bash/run-tests.sh` 与 086/098 契约/钉住测试零改动；代表性子集实测在 implement 经 runner 记录一致结果集/退出码/受控 worker 数/耗时读数。
- **横切（PD-06/PD-07/PD-08/CB-13/CB-14/PA-07/PA-10/TI-06/TI-07/TI-09/TI-10）**：one-source-of-truth、reuse-first、客户端中性零违规、镜像由 `sync-mirrors.py` 生成且 `--check` 零 NEW drift、既有钉住不削弱（仅 2 处哈希重钉 + 1 处夹具补 `write_isolation`）、`templates/commands/` 与 per-tool 副本零改动、glossary 不变、不 push、135 与主仓脏文件隔离。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `requirements.md` `**Input**` 原文出现序）：

- `source_span`: `requirements.md:18 **Input**（283 字符 / 453 字节 / SHA-256 f7c47ced…2ade；委托原文："…降低 SDD 驱动与子代理工具往返开销、消除驱动会话上下文过载与监听阻塞，并降低定向守卫测试的进程启动开销（基于 Feature 135 运行实测诊断）…"）` · `kind`: `carried` · `target_span`: `Summary 四方向 + contracts/ PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10 + feature-ref.md FR/SC 映射 + plan.md EAS`
- `source_span`: `四个期望方向（子代理工具批处理与阅读最小化；Driver 上下文预算与防延迟交付护栏；写包并行准入与 verifier 成本收敛；定向测试调用开销）与硬边界（不放宽 U4/analyze/review 质量门或哨兵语义、不破坏 086/098 契约、不建第二套机制/存储/注册表/运行时、不 push）` · `kind`: `carried` · `target_span`: `方向 1→PD-01…PD-09；方向 2→CB-01…CB-14；方向 3→PA-01…PA-13；方向 4→TI-01…TI-10；硬边界→PD-09/PA-12/TI-07/TI-10 + SC-006…SC-008`
- `source_span`: `委托硬隔离（固定编号 136、独立 worktree/branch、MUST NOT 触碰 135 线与主仓脏文件、本地合并不 push）` · `kind`: `carried` · `target_span`: `plan Constraints/Assumptions（A-10/A-12/A-13）、Execution Premises EP-006/EP-007、EAS 与 SC-008 包含性声明`

## Technical Context

**Language/Version**: Python `>= 3.8`（`pyproject.toml` 既有 `requires-python`）standard library only（`wp-gate.py` 增量、既有 `loop-state.py` 只读复用；零新增第三方依赖）；Markdown（owner 提示/规则文档、docs 页、070 契约）；YAML 子集声明事实（`serial-reason.yaml` 只读消费）；pytest 契约/单元/集成守卫。
**Primary Dependencies**: 零新增依赖——只读复用 `skills/external/sdd-loop-driver/scripts/{wp-gate.py,loop-state.py}`、`scripts/python/sync-mirrors.py`、`scripts/bash/run-tests.sh`（唯一测试入口）、`shared/guidelines/token-efficiency.md`（摘要/阈值 owner）、`shared/declarations/facts/{serial-reason,concurrency-slot-and-reserve,effective-concurrency}.yaml`（闭集 owner）、既有 064 worktree-per-write-line/集成队列与 070 WP 模型。
**Storage**: 无新存储、无新运行时目录、无索引/缓存/daemon；交接使用既有状态脊机读 fence（`loop-state` 段）；WG 计划/ledger/evidence 保持既有形状，仅在 WPPlan 允许额外可选字段 `serial_reason_code` / `serial_reason_evidence`（由 WG-19 校验，不新建 store/schema 文件）。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（`scripts/bash/run-tests.sh` 零改动）；本阶段为文档型阶段（`targeted-set-v1` 无执行/测试路径变更），E3 行 `status=not-run-docs-only`（六项缩减字段，`test-evidence/plan.jsonl`）；implement 阶段定向守卫按调用约定 `--workers 4`（一般小集）/ `--serial`（单文件/单节点），全量仅 `baseline` 与 `closure` 两槽位（`--full --names-out` 默认并行）。
**Target Platform**: POSIX（框架源 `skills/`/`agents/`/`shared/`/`scripts/`/`docs/` + `.specify/` 运行时镜像；两顶帽子，宪法 XI）；下游项目经既有 `sync-mirrors.py`/`specify init` 获得框架源投影。
**Project Type**: prompt/document framework + 确定性 Python 门禁脚本 + 声明事实 + pytest 守卫（无 UI、无网络、无常驻服务）。
**Performance Goals**: 本特性收益是结构性而非 SLA：减少阶段子代理工具往返与重复整读（方向 1）、降低 driver 上下文膨胀与 watcher 延迟交付空转（方向 2）、并行化写域不相交写包并收敛低价值 verifier 次数（方向 3）、消除默认 `-n auto` 进程启动开销且不改 runner 契约（方向 4）；WG-19 为 O(P²) 小规模包对检查（P≤少量包），确定性无 I/O 增量。
**Constraints**: 变更集 MUST ⊆ `plan.md` § Expected Artifact Set 具名成员 ∪ `.specify/specs/136-sdd-loop-efficiency/` 规格子树 ∪ 阶段记录类（SC-008）；客户端中性零违规（shipped roots + `scripts/` 框架源；不新增 `KNOWN_DEBT` 豁免）；`state-awareness.md` 另守 `Feature \d{3}` 与 `.specify/specs/` 零命中；镜像由生成器产出且 `--check` 零 NEW drift（基线 rc 0）；`scripts/bash/run-tests.sh`、086/098 契约与 4 个钉住测试、`templates/commands/`、per-tool 副本、`.specify/glossary.md` 零改动；不新增机制/存储/注册表/调度器/依赖；既有钉住测试不削弱（仅 2 处哈希重钉 + 1 处夹具补 `write_isolation`）；不触碰 135 线与主仓脏文件；不 push。
**Scale/Scope**: 4 方向 × 1 唯一 owner 各自；13 个源/文档文件（7 个 sdd-loop-driver 源：`SKILL.md`、`stage-prompts.md`、`dispatch-recipes.md`、`decomposition-model.md`、`state-awareness.md`、`efficiency-model.md`、`scripts/wp-gate.py`＝7 项；`implement-feature`/`create-tasks` 2 项；2 个 implement 角色模板；`docs` 页 1 项；070 `wp-gate.md` 契约 1 项）+ 11 个 `.specify/` 镜像投影 + 4 个新守卫模块 + 6 个既有测试文件修改 + 2 个 lifecycle 载体；设计 bundle：4 份契约 46 条款（PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10）+ `data-model.md`（12 实体 / 14 不变量 / 16 校验规则）+ `quickstart.md`（S-1…S-10）+ `feature-ref.md` + `research.md`（M-01…M-15 / R-01…R-13）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 需求为权威、不改 FR/SC**：Clarifications Session 2026-12-22（9 条裁决）与 23 FR / 8 SC / 13 STR 是上游权威；本阶段不修改 `requirements.md`。plan 只细化落点、数据模型、契约与守卫，不回退 clarify 已定裁决（`reentry-required` 键集、WG-19 / `serial-unjustified`、`efficiency-model §2.9`、合并闭白名单、`token-efficiency.md` 指针、80% 客户端中性触发、两槽位对齐）。
- **PA2 — 方向 1 写入形态**：五类纪律与来源指针追加进第②段代码围栏块；指针行与其上一行不构成 c11 邻接；第②段新增行不含 `baseline-failed.txt`/`final-failed.txt`；相邻 surface 只加指针或保持无规则正文（不触碰 16 个 `agents/sdd-*.agent.md` 中的其余 14 个；仅方向 4 指定的两个 implement 角色加投影）。
- **PA3 — 方向 2 交接与校验**：详细规则落 `state-awareness.md` 同 H2 内新子节；`SKILL.md` 在 Hard Requirements 末尾追加第 17 条（不新增 H2，保持 `PINNED_H2_SECTIONS`）；80% 为单点字面量 owner 值；`spine_next_action` 未知键保留；写 `reentry-required` 前 `check-spine` 调用点扩展；夹具用真实 `loop-state.py` 且不新增引擎/schema/违规码。
- **PA4 — 方向 3 WG-19 与闭集读取**：WG-19 在 `wp-gate.py` 的 `_plan_findings` 中新增纯函数（stdlib-only），`--check plan` 与 `--check preflight` 共用；闭集码经最小行解析从 `<repo>/shared/declarations/facts/serial-reason.yaml` 读取（不内嵌第二份码字面量）；候选条件触发而 fact 不可读 → exit 2；同步 070 `wp-gate.md` 标题/条款；不改 070 WP/SD/VI 契约与 093 facts；既有 `_write_pair(overlap=False)` 夹具补 `write_isolation: "worktree"` 以保持既有 admit 断言。
- **PA5 — 方向 3 合并判据**：合并规则落 `decomposition-model.md` §13（driver 提示逻辑），不进 `wp-gate.py`、不新增脚本；守卫测试内自包含 test-only `merge_packages()` 模型（先例 `tests/fixtures/wp_driver_sim.py`）；白名单严格为 `.specify/specs/<feature-spec-dir>/` 或 `docs/`，合并仍受 WG-09/`max_turns` 上限与无环约束；每结果包仍恰一独立 verifier 与 E6 verdict。
- **PA6 — 方向 4 调用约定与投影**：`efficiency-model.md` §2.9 含完整映射与 tokens；5 个调用面只放 operative tokens/§2.9 指针且无裸解释器命令；`stage-prompts.md` 兼容（G5/骨架/c11/full-tier 行计数）；`scripts/bash/run-tests.sh`、086/098 契约与 4 个钉住测试零改动；代表性子集读数在 implement 经 runner 记录，不设绝对耗时阈值。
- **PA7 — 哈希钉值与既有守卫**：`stage-prompts.md` 内容 SHA-256 由两处测试钉住（`test_skill_delegation_postprocessing.py`、`test_skill_delegation_owner_contract.py`），实现同趟以新内容新哈希重钉；三个 `SKILL.md` 在 `test_expression_compatibility.py` 的既有豁免 markers 保留；`test_loop_state_recovery_contract.py` / `test_loop_state_contract.py` / `test_suite_tier_contract.py` / `test_sdd_loop_driver_skill.py` / `test_sdd_loop_driver_efficiency.py` 不修改且保持绿。
- **PA8 — 镜像与分发**：源侧编辑 `skills/`、`agents/`、`docs/`、070 契约后，经 `sync-mirrors.py --write` 投影 11 个 `.specify/` 镜像并用 `--check` 验证无 NEW drift（编辑前基线 rc 0）；`regen-command-copies.py` 不运行（无模板改动）；不手改镜像。
- **PA9 — 同作者目标审计**：按 `.specify/shared/workflow/objective-analysis-gate.md` 派发 2 个互不相交只读作用域（A: plan.md Constitution Check/EAS/Decision Tensions/Premises/SC coverage；B: contracts/data-model/quickstart/feature-ref 一致性），结果与处置落 `test-evidence/plan-audit.md`（`research.md` R-11）。
- **PA10 — EAS 与范围控制**：Expected Artifact Set `standard` 完整列出 13 源/文档文件 + 11 镜像 + 4 新守卫 + 6 既有测试 + 2 lifecycle + 11 standard + 3 handoff-governance = 50 成员；禁止遗漏镜像/测试；无允许集外变更（SC-008）。
- **PA11 — 事实以实测为准**：本 plan 引用的行号/计数/路径均为 2026-12-23 本 worktree 实测（`test-evidence/plan-measurements.txt`、`plan-sweep.txt`）；未测项不宣称；Phase 1 计数在产物落盘后回填。
- **PA12 — 测试预算**：plan 阶段不改可执行/测试路径，`targeted-set-v1` 记 E3 `status=not-run-docs-only`（`stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`，六项缩减字段）；不运行 pytest/新增守卫；全量仅 implement baseline 与 closure 两槽位。
- **PA13 — 契约条款域前缀（避免外部 C-xxx 冲突）**：4 份契约使用域前缀编号（`PD-01…PD-09` / `CB-01…CB-14` / `PA-01…PA-13` / `TI-01…TI-10`，共 46 条），见 `research.md` R-13。原因：`requirements.md` 只读且含外部契约引用 `C-001`/`C-016`/`C-069`…`C-074`；若本地条款使用 `C-` 前缀，`pre-analyze-check.py` 会把 24 处外部引用误报为 84 条 `dangling-id` error。域前缀使外部引用归 `external-clause` advisory，与 070 先例一致；`clause-form` 对 4 份契约报 `md-none`/0 extractable（4 条非阻塞 advisory，已披露）；`pre-analyze` summary `clauses=46`。不改 `requirements.md`、不修改共享 `clause_extract.py`、不使用 waiver。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`### <numeral>. <name>` 按出现顺序逐条渲染）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已定稿 `requirements.md`（23 FR / 8 SC / 13 STR，Clarifications 9 条）派生；4 份契约 46 条款逐条承载 FR；`feature-ref.md` §3/§4 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | 独立 Feature 136（clarify 绑定确认）；本阶段两载体同步 `Draft → Planned`；`Total Features` 128 不变；不改绑/不新建其他 Feature |
| III | Intent-Driven Development | ✅ Pass | Summary 先述四方向 what/why；Fidelity ledger 回指 `**Input**`；`research.md` R-01…R-13 每项含被否替代方案与否决理由 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 契约 PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10 先于实现；4 个新守卫模块 + 3 个既有 WP 测试增补 + 2 处哈希重钉 + 变异红跑义务（PD-07/CB-13/PA-07/TI-09）；implement 先红后绿 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；两个 `agents/sdd-implement-*.agent.md` 仅加调用约定投影（模板层，不改 roster）；无新增 CLI 命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 确定性门（WG-19/pre-analyze/validate-requirements/validate-decision-tensions/flow-class）读数落 `test-evidence/`；修复机制而非症状；R-04 真实 `check-spine` 夹具；E3 证据字段闭合 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段只落 plan 设计制品；状态上限 `Planned`；`Implemented` 归 `/speckit.implement`；`tasks.md`/`verification.md` 列为标准成员待后续阶段产出 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数 M-01…M-15 全部来自本 worktree 实读/执行（`plan-measurements.txt`）；`wp-gate.py`/`loop-state.py` 行为事实以代码与事实文件为准；契约与数据模型显式指向 owner |
| IX | Framework Scope Discipline (No-Over-Engineering) | ✅ Pass | 零新增调度器/队列/daemon/第二存储/注册表/运行时/依赖；合并规则为 driver 提示逻辑 + test-only 模型；WG-19 为最小纯函数增量；所有改动落既有 owner 文件与守卫 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 4 份契约小写 kebab-case `.contract.md` 落 `contracts/`；守卫测试 `test_sdd_loop_driver_*.py` 既有命名惯例；事实落既有 `shared/declarations/facts/`（不改） |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：全部机制修改落框架源（`skills/`、`agents/`、`docs/`、070 契约），`.specify/` 镜像由 `sync-mirrors.py` 生成（不手改）；`templates/commands/` 与副本零改动 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `wp-gate.py`、`loop-state.py`、`run-tests.sh`、`sync-mirrors.py`、064 worktree-per-write-line/集成队列、070 WP 模型与 093 facts；零新生成器/引擎 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 直接改善 Controlled Execution 与 Change Validation：可判定准入/WG-19 门、drifted 守卫、可度量代表性子集读数、truthful C-074；不伪判/不放宽质量门 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 四方向各唯一 owner（`stage-prompts` 第②段 / `state-awareness` 生命周期 / `decomposition-model` §13+§15+WG-19 契约 / `efficiency-model` §2.9）；阈值/闭集/预算以指针引用；WG-19 从 `serial-reason.yaml` 读取闭集不内嵌副本；合并与投影受守卫 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 文档沿用既有双语术语与陈述句；新条款说明触发条件、字段与路径；读者基准沿用全局定义；无未解释新行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 方向 1/2/4 与 WG-19 变异红跑义务；fact 不可读按 WG-05 exit 2 而非静默放行；同作者审计发现按纠正/裁定处置并记录 `plan-audit.md` |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；临时事实探针在既有 `.specify/` 临时根思路内，证据落既有 `test-evidence/`；未创建未忽略目录 |
| XVIII | Grounded Naming | ✅ Pass | 命名沿用既有 owner 路径、`WG-19`/`serial-unjustified`、`spine_next_action`、`§2.9`（clarify 与 Shared Strings 钉死）；无即兴新名 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 新字段/动作名自解释（`serial_reason_code`、`serial_reason_evidence`、`serial-unjustified`）；不引入第二 verdict 位置或隐藏状态；结构由契约/数据模型闭合 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 不改 runner 默认并行与契约；新守卫为小 `tmp_path` fixture 测试；plan 阶段文档型 E3 `not-run-docs-only`；implement 定向 `--workers 4`/`--serial`，全量两槽位 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | `wp-gate.py` 既有 CLI/help/version/退出码接口不变、仍零写脊/零派发；不改其他脚本接口；WG-19 只加校验输出；无新脚本面 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本 plan 记录强制约束（质量门/哨兵/阶段链/预算/135/不 push）并作为后续阶段基线；驱动 checkpoint 由 driver 按其协议记录；本阶段不新增重读机制 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并/评审按既有 git workflow 声明；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command/skill 面；`efficiency-model.md`/`state-awareness.md`/`wp-gate.py` 均为内部提示/机器面；docs 页为文档参考；现有表面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文逐字承载于 requirements `**Input**`（SC-008）；Summary 携带 owner 形态 fidelity ledger；四方向与硬边界逐项映射到契约与 SC |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无新运行时目录/未忽略 scratch 落盘；证据只落既有 spec `test-evidence/`；变更集受 EAS ∪ 规格子树 ∪ 阶段记录类约束；本阶段无 gitignore 规则改动 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-23 — Phase 1 产物（`research.md`、`data-model.md`、4 份契约 46 条款、`quickstart.md`、`feature-ref.md`）落盘后复核本表：26 行维持 Pass。复检要点：① PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10 覆盖 FR-001…FR-023（`feature-ref.md` §3）；② `data-model.md` 12 实体 / 14 不变量 / 16 校验规则与契约一致；③ EAS 含 13 源/文档文件 + 11 镜像 + 4 新守卫 + 6 既有测试 + 2 lifecycle + 11 standard + 3 handoff-governance = 50 成员；④ Fact Impact Sweep `affected: 3`（F-1 两处哈希测试 + F-22 `_write_pair` 夹具），其余命中 coincidental/zero-hit；⑤ 同作者审计（Scope A/B）发现已处置并记录 `test-evidence/plan-audit.md`；⑥ 变更集 ⊆ EAS ∪ 规格子树 ∪ 阶段记录类。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 以 WG-19 blocking reject 把并行准入落入确定性门，而非只写在调度提示文档

- **decision**: 在 `wp-gate.py` 新增 WG-19 并对“共享树无有效闭集理由串行”的两独立不相交写包计划以 `serial-unjustified` 拒绝（exit 1），同趟把 070 `wp-gate.md` 契约扩至 WG-01…WG-19，并用闭集事实 `serial-reason.yaml` 作为理由码唯一 owner（由门以 stdlib 解析读取）。
- **antithesis**: 只在 `decomposition-model.md` §13 写调度纪律（prompt-only），不改 `wp-gate.py` 与 070 契约；当所有消费方本来就是 driver 提示逻辑、且希望 070 契约与门行为零改动时它更优——改动面最小、无新增拒绝路径风险。
- **binding_constraints**:
  - pole_a: FR-010 MUST 在 `wp-gate.py` 新增 WG-19（`serial-unjustified`，blocking reject，exit 1）并同步 070 `wp-gate.md` 标题为 WG-01…WG-19；现有 WG-01…WG-18 行为、finding 码、`pattern=parallel` 只读语义与门 stdlib-only/不写脊/退出码 0/1/2 MUST 不变。
  - pole_b: 闭集理由码 MUST 来自 `shared/declarations/facts/serial-reason.yaml` 单一 owner，不得在门内硬编码第二份码字面量；候选条件触发而 fact 不可读 MUST 失败关闭（exit 2），不得静默放行或混淆为计划拒绝。
- **discriminating_evidence**: 构造两个就绪、写域不相交的 write 包计划（缺省 shared-tree、无 `serial_reason_code`）运行 `wp-gate.py --check plan`：无 WG-19 时 exit 0 `verdict=admit`；有 WG-19 时 exit 1 `verdict=reject` 且 findings 含 `serial-unjustified`；把该计划改为 `write_isolation: "worktree"` 或补闭集理由+非空证据后 exit 0。结果二值可判。
- **expected_sacrifice**: SC-003 Source ↑
- **revision_trigger**: 若 WG-19 在真实既有合法计划上产生无法经一次修复（改 worktree 或补闭集理由）消除的拒绝，或 `serial-reason.yaml` 文件位置/结构变更导致 stdlib reader 失配 → 重开并评估将闭集读取改为既有 `declaration_reader` 通道或调整 WG-19 候选项。

### T-002 — 80% 上下文阈值与触发语义单点字面量落 `state-awareness.md`，而非抽成共享声明事实或客户端字段

- **decision**: 在 `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约新子节中把 80% 窗口阈值与“80% 或宿主压缩事件先到”触发写成唯一 owner 字面量与规则；guard 钉住 `80%` 字面量与触发句；客户端不得要求 `context_usage_ratio` 类字段，宿主无可观测读数时用阶段/包边界强制交接投影。
- **antithesis**: 把阈值与触发语义抽成新的 `shared/declarations/facts/` 声明事实（或读取宿主上下文遥测配置）；当阈值需多地消费/频繁调优且宿主暴露标准接口时它更优——单点值域 + 可程序化校验。
- **binding_constraints**:
  - pole_a: FR-006 MUST 让 80% 数值单点定义于 `state-awareness.md`（调优只改该处并同步守卫）；触发 MUST 客户端中性，不要求任何客户端专有字段（如未在仓内定义的 `context_usage_ratio`），宿主无可观测读数时不要求猜测阈值。
  - pole_b: FR-019 MUST NOT 新增第二套机制/声明事实/存储或扩张既有闭集；交接复用既有状态脊 fence、`reentry-required` 与 `loop-state.py` snapshot/check-spine/recover，不新增必填键或违规码。
- **discriminating_evidence**: 运行新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py`：当前设计（字面量在 `state-awareness.md` + 守卫钉 `80%`）绿；把 `80%` 改成 `context_usage_ratio >= 0.8` 或移除触发句后具名测试转红；把阈值迁到新 fact 会使既有 `contract.yaml` 键集合/声明守卫与新增 fact 面需要额外改动。结果二值可判。
- **expected_sacrifice**: SC-002 Source ↑
- **revision_trigger**: 若 ≥2 个跨客户端标准接口原生暴露上下文使用比例/压缩事件且阈值需按宿主差异化调优（一季内 ≥2 次修改），或出现第二消费方需机器读取该阈值 → 重开并评估迁移到既有声明事实层并同步守卫。

### T-003 — 纯证据/文档小包合并判据留在切包规则（driver 提示逻辑 + test-only 模型），不新写合并规划器或塞进 WG 门

- **decision**: 在 `decomposition-model.md` §13 定义合并闭白名单、有界/无环/输出枚举判据，由 driver 在切包阶段执行；守卫 `tests/contract/test_sdd_loop_driver_package_merge.py` 内嵌自包含 test-only `merge_packages()` 模型验证正反夹具与 verifier/E6 语义；`wp-gate.py` 只拥有 WG-19 并行准入，不做合并规划校验。
- **antithesis**: 新增一个只读合并规划脚本（或在 `wp-gate.py` 增加合并检查）机械计算合并包集；当合并规则涉及复杂图合并、多阶段共享或需跨运行器强制时它更优——单一可执行判定、零提示漂移。
- **binding_constraints**:
  - pole_a: FR-012 MUST 定义封闭合并判据（白名单 `.specify/specs/<feature-spec-dir>/` 或 `docs/`；排除源码/测试/模板/代理/技能/脚本/shared 写路径；有界上限、无环、输出逐一枚举）；FR-013 MUST 保持每结果包恰一 fresh-context verifier 与既有 E6 verdict，不引入批量 verifier/第二 verdict 位置。
  - pole_b: FR-019 MUST NOT 新增第二调度器/引擎/机制；clarify 已裁定门禁新增仅 WG-19；合并必须只减少包数与 verifier 次数、不得放宽质量门。
- **discriminating_evidence**: 3 个纯证据/文档小包夹具经 test-only 模型合并为 1 个有界包（输出枚举完整、verifier 派发 1 < 3）；含 `src/` 写路径或越界/成环夹具返回 `no-merge`；EAS 中不出现任何新运行时脚本路径；把规则从 §13 移除或放宽白名单使 guard 转红。结果二值可判。
- **expected_sacrifice**: SC-004 Source ↑
- **revision_trigger**: 若真实实现阶段出现 ≥2 次 driver 切包合并错漏导致 verifier 次数或覆盖回退，或合并判据需要与 `wp-gate.py` ledger 计划校验强一致 → 重开并评估把合并判据提升为既有门的一项检查（不新写独立引擎）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/136-sdd-loop-efficiency/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (M-01…M-15 / R-01…R-13)
├── data-model.md        # Phase 1 output (E-1…E-12 / I-01…I-14 / V-01…V-16)
├── quickstart.md        # Phase 1 output (S-1…S-10)
├── contracts/           # Phase 1 output (4 files, PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10)
│   ├── prompt-discipline.contract.md
│   ├── context-budget.contract.md
│   ├── parallel-admission-and-merge.contract.md
│   └── test-invocation-convention.contract.md
├── feature-ref.md       # Phase 1 output (交付根、镜像、FR/SC 映射)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
skills/external/sdd-loop-driver/SKILL.md                    # modify: Hard Requirements 追加第 17 条运行期指针（不新增 H2）
skills/external/sdd-loop-driver/references/stage-prompts.md # modify: 第②段五类纪律+token-efficiency 指针；测试纪律行/预算块调用约定投影
skills/external/sdd-loop-driver/references/dispatch-recipes.md # modify: §预算段仅指向方向 1/3 owner 的指针（不复写闭集）
skills/external/sdd-loop-driver/references/decomposition-model.md # modify: §12 WG-19 指针、§13 并行准入/合并判据、§15 合并包 verifier 语义保持
skills/external/sdd-loop-driver/references/state-awareness.md # modify: 生命周期节新增上下文预算/80% 触发/交接键/重导子节
skills/external/sdd-loop-driver/references/efficiency-model.md # modify: §2 新增 §2.9 定向测试调用约定（唯一 owner）
skills/external/sdd-loop-driver/scripts/wp-gate.py          # modify: 新增 WG-19（serial-unjustified），读取 serial-reason.yaml 闭集
.specify/skills/sdd-loop-driver/SKILL.md                    # mirror (generated by sync-mirrors.py)
.specify/skills/sdd-loop-driver/references/stage-prompts.md # mirror
.specify/skills/sdd-loop-driver/references/dispatch-recipes.md # mirror
.specify/skills/sdd-loop-driver/references/decomposition-model.md # mirror
.specify/skills/sdd-loop-driver/references/state-awareness.md # mirror
.specify/skills/sdd-loop-driver/references/efficiency-model.md # mirror
.specify/skills/sdd-loop-driver/scripts/wp-gate.py          # mirror
skills/internal/implement-feature/SKILL.md                   # modify: 测试运行段加调用约定投影（tokens 或 §2.9 指针）
skills/internal/create-tasks/SKILL.md                       # modify: 测试任务指引加调用约定投影
.specify/skills/internal/implement-feature/SKILL.md         # mirror
.specify/skills/internal/create-tasks/SKILL.md              # mirror
agents/sdd-implement-coordinator.agent.md                   # modify: Workflow 测试行加调用约定投影
agents/sdd-implement-executor.agent.md                      # modify: Workflow 测试行加调用约定投影
.specify/agents/templates/sdd-implement-coordinator.agent.md # mirror (pair agents -> .specify/agents/templates)
.specify/agents/templates/sdd-implement-executor.agent.md   # mirror
docs/reference/skills/sdd-loop-driver.md                    # modify: 既有节内补 summary/pointer（不新增 H2）
.specify/specs/070-subagent-task-teams/contracts/wp-gate.md # modify: 标题 WG-01…WG-19 + WG-19 条款
tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py # create: 方向 1 守卫
tests/contract/test_sdd_loop_driver_context_budget.py      # create: 方向 2 守卫（真实 loop-state check-spine fixture）
tests/contract/test_sdd_loop_driver_package_merge.py       # create: 方向 3 合并判据 test-only 模型守卫
tests/contract/test_sdd_loop_driver_test_invocation_convention.py # create: 方向 4 drift 守卫
tests/unit/test_wp_gate.py                                  # modify: WG-19 正反/变异用例 + _write_pair(overlap=False) 补 write_isolation
tests/contract/test_sdd_loop_driver_wp_gate.py              # modify: WG-19 契约面用例
tests/contract/test_sdd_loop_driver_wp_coordination.py      # modify: §13/§15 投影与 WG-19/合并 guard 用例（既有断言保留）
tests/integration/test_skill_delegation_postprocessing.py   # modify: stage-prompts SHA-256 新值重钉（断言结构不变）
tests/contract/test_skill_delegation_owner_contract.py     # modify: stage-prompts SHA-256 新值重钉（断言结构不变）
.specify/features/136-sdd-loop-efficiency.md               # lifecycle: Draft -> Planned + plan 记录
.specify/features.md                                        # lifecycle: 136 行 Status/Last Updated + 文件级 Last Updated（Total 128 不变）
```

**Structure Decision**: 在既有 prompt/document framework + 确定性 Python 门禁脚本 + 声明事实结构内增量落点，不新增顶层目录、服务、注册表、调度器或第二存储：方向 1/2/4 只编辑既有 owner 文档与调用面，方向 3 只在既有 `wp-gate.py`/`decomposition-model.md`/070 `wp-gate.md` 上扩展 WG-19 与切包判据；全部 `skills/`、`agents/` 编辑经既有 `sync-mirrors.py` 投影到 `.specify/` 镜像；`scripts/bash/run-tests.sh`、`templates/commands/` 与 per-tool 副本零改动。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/136-sdd-loop-efficiency/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/136-sdd-loop-efficiency/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-15 与裁决 R-01…R-13 |
| `.specify/specs/136-sdd-loop-efficiency/data-model.md` | standard-spec-stage | create | 12 实体 / 14 不变量 / 16 校验规则 |
| `.specify/specs/136-sdd-loop-efficiency/contracts/prompt-discipline.contract.md` | standard-spec-stage | create | 方向 1，PD-01…PD-09 |
| `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` | standard-spec-stage | create | 方向 2，CB-01…CB-14 |
| `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` | standard-spec-stage | create | 方向 3，PA-01…PA-13 |
| `.specify/specs/136-sdd-loop-efficiency/contracts/test-invocation-convention.contract.md` | standard-spec-stage | create | 方向 4，TI-01…TI-10 |
| `.specify/specs/136-sdd-loop-efficiency/quickstart.md` | standard-spec-stage | create | S-1…S-10 可执行验证场景 |
| `.specify/specs/136-sdd-loop-efficiency/feature-ref.md` | standard-spec-stage | create | 交付根/镜像/FR→条款/SC→证据映射 |
| `.specify/specs/136-sdd-loop-efficiency/tasks.md` | standard-spec-stage | create | tasks 阶段产出（本阶段不创建；EAS 标准成员） |
| `.specify/specs/136-sdd-loop-efficiency/verification.md` | standard-spec-stage | create | implement 阶段产出（本阶段不创建；EAS 标准成员） |
| `skills/external/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 方向 2：Hard Requirements 第 17 条运行期指针/要点；HR4/HR5/HR9 原句保留；不新增 H2 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | 方向 1 唯一 owner：第②段五类纪律+来源指针；方向 4 测试纪律行/预算块投影 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | § 阶段子代理预算与分段仅加指向方向 1/3 owner 的指针 |
| `skills/external/sdd-loop-driver/references/decomposition-model.md` | feature-delivery | modify | §12 WG-19 指针；§13 并行准入 + 合并判据；§15 合并包 verifier 语义保持 |
| `skills/external/sdd-loop-driver/references/state-awareness.md` | feature-delivery | modify | 方向 2 详细 owner：生命周期新子节（预算/80% 触发/客户端中性交接/重导） |
| `skills/external/sdd-loop-driver/references/efficiency-model.md` | feature-delivery | modify | 方向 4 唯一 owner：§2 新增 §2.9 定向测试调用约定 |
| `skills/external/sdd-loop-driver/scripts/wp-gate.py` | feature-delivery | modify | 方向 3：新增 WG-19（serial-unjustified），闭集码读取 serial-reason.yaml |
| `skills/internal/implement-feature/SKILL.md` | feature-delivery | modify | 方向 4 调用面投影（测试运行段 tokens/§2.9 指针） |
| `skills/internal/create-tasks/SKILL.md` | feature-delivery | modify | 方向 4 调用面投影（测试任务指引 tokens/§2.9 指针） |
| `agents/sdd-implement-coordinator.agent.md` | feature-delivery | modify | 方向 4 调用面投影（Workflow 测试行） |
| `agents/sdd-implement-executor.agent.md` | feature-delivery | modify | 方向 4 调用面投影（Workflow 测试行） |
| `docs/reference/skills/sdd-loop-driver.md` | feature-delivery | modify | 既有节内补摘要/指针（不新增 H2；不复制规则正文） |
| `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` | feature-delivery | modify | 标题 WG-01…WG-19 + WG-19 条款正文 |
| `.specify/skills/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/sdd-loop-driver/references/decomposition-model.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/sdd-loop-driver/references/state-awareness.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/sdd-loop-driver/references/efficiency-model.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/sdd-loop-driver/scripts/wp-gate.py` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/internal/implement-feature/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills/internal/create-tasks/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/agents/templates/sdd-implement-coordinator.agent.md` | feature-delivery | modify | 镜像（pair `agents → .specify/agents/templates`） |
| `.specify/agents/templates/sdd-implement-executor.agent.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` | pinned-test | create | 方向 1 守卫（五类条款 + 指针 + 变异） |
| `tests/contract/test_sdd_loop_driver_context_budget.py` | pinned-test | create | 方向 2 守卫（条款 + 真实 `loop-state.py check-spine` 夹具 + 变异） |
| `tests/contract/test_sdd_loop_driver_package_merge.py` | pinned-test | create | 方向 3 合并判据 test-only 模型守卫 + E6 verifier 覆盖夹具 |
| `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` | pinned-test | create | 方向 4 owner/调用面 drift 守卫 + 变异 |
| `tests/unit/test_wp_gate.py` | pinned-test | modify | Fact Impact Sweep F-22：`_write_pair(overlap=False)` 补 `write_isolation: "worktree"`；新增 WG-19 正反/变异用例 |
| `tests/contract/test_sdd_loop_driver_wp_gate.py` | pinned-test | modify | 新增 WG-19 契约面用例（既有 WG-01…WG-18 用例保留） |
| `tests/contract/test_sdd_loop_driver_wp_coordination.py` | pinned-test | modify | 新增 §13/§15 投影与 WG-19/合并 guard 用例（既有 SD/VI/FN 断言保留） |
| `tests/contract/test_concurrency_high_order.py` | pinned-test | modify | FR-014：追加 §13 并行准入/串行理由与 C-074 真实形态投影断言（既有并发高序断言全部保留） |
| `tests/integration/test_skill_delegation_postprocessing.py` | pinned-test | modify | Fact Impact Sweep F-1 affected：stage-prompts SHA-256 新哈希重钉（断言结构不变） |
| `tests/contract/test_skill_delegation_owner_contract.py` | pinned-test | modify | Fact Impact Sweep F-1 affected：同一 SHA-256 第二处宿主新哈希重钉 |
| `.specify/features/136-sdd-loop-efficiency.md` | lifecycle-target | modify | 详情文件：`Draft → Planned` + plan 记录/Latest Review/Status Tracking |
| `.specify/features.md` | lifecycle-target | modify | 136 行 Status `Draft → Planned` 与 Last Updated + 文件级 Last Updated（`Total Features` 128 不变） |
| `.specify/anchoring/136-sdd-loop-efficiency/anchor.md` | handoff-governance | update | 094 handoff 建档产物（tasks U4 后按 C-68 产生；SC-008 允许类 handoff-governance） |
| `.specify/teams/136-sdd-loop-efficiency/team.md` | handoff-governance | update | 094 handoff 建档产物（tasks U4 后按 C-68 产生；SC-008 允许类 handoff-governance） |
| `.specify/specs/136-sdd-loop-efficiency/handoff.md` | handoff-governance | update | 094 handoff 建档产物（tasks U4 后按 C-68 产生；SC-008 允许类 handoff-governance） |

- **Lifecycle target**: present — `.specify/features/136-sdd-loop-efficiency.md` 详情文件与 `.specify/features.md` 索引 136 行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

**Omitted standard members**（reduced form only; one reason each）: 无（standard 声明覆盖全部标准成员）。

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured before the edit**（2026-12-23，`research.md` M-02 / `test-evidence/plan-measurements.txt`）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；六对全部一致（含 `skills/external`、`skills/internal`、`agents`、`scripts` 145 files、`shared` 150 files byte-identical 与 6 个 projected 条目）。判据为**本 spec 触及的镜像对无 NEW drift**；不写预写的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `skills/external/sdd-loop-driver/SKILL.md`、`references/{stage-prompts,dispatch-recipes,decomposition-model,state-awareness,efficiency-model}.md`、`scripts/wp-gate.py` | `.specify/skills/sdd-loop-driver/` 同相对路径（pair `skills/external → .specify/skills`） | 与编辑前基线（rc 0）比较无 NEW drift；`sync-mirrors.py --check` 对触及对子一致；`test_c18_mirror_pair_no_drift` 绿 |
| `skills/internal/implement-feature/SKILL.md`、`skills/internal/create-tasks/SKILL.md` | `.specify/skills/internal/{implement-feature,create-tasks}/SKILL.md`（pair `skills/internal → .specify/skills/internal`） | 同上 |
| `agents/sdd-implement-coordinator.agent.md`、`agents/sdd-implement-executor.agent.md` | `.specify/agents/templates/{sdd-implement-coordinator,sdd-implement-executor}.agent.md`（pair `agents → .specify/agents/templates`） | 同上 |
| `docs/reference/skills/sdd-loop-driver.md`、`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` | —（非镜像 / 非生成投影） | 无镜像 / 分发义务；docs H2 集合保持、070 契约标题/条款同步 |
| `tests/` 新守卫与既有修改、`.specify/specs/136-sdd-loop-efficiency/`、`.specify/features/136-sdd-loop-efficiency.md`、`.specify/features.md`、`test-evidence/` | —（无镜像） | 登记为 no-mirror surfaces；`feature-ref.md` §2 同表 |
| `scripts/bash/run-tests.sh`、`templates/commands/*` 与 per-tool 副本 | —（**零改动**） | 不修改、不运行 `regen-command-copies.py`；`sync-mirrors.py --check` 保持基线一致 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation. A feature that changes no pinnable fact still lists its candidate fact classes with explicit zero-hit readings.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include='*.py'`）——既有钉住断言的宿主树；所有命令以仓库根为相对基准、可复算；原始命中记录见 `test-evidence/plan-sweep.txt`。
**Reading**: hits — `affected: 3`（F-1 两处 stage-prompts SHA-256 钉值：2 个既有测试文件；F-22 `tests/unit/test_wp_gate.py:589` `_write_pair` 夹具需补 `write_isolation`）；其余命中全部 `coincidental`；零命中事实保留显式 zero-hit 读数。

### F-1 — token: stage-prompts content SHA-256 pin literal (53dba26a…)

- **pattern**: `53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0" tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_skill_delegation_owner_contract.py::test_existing_owner_docs_untouched_and_no_second_definition`（line 44）— current: `"skills/external/sdd-loop-driver/references/stage-prompts.md": "53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0"` — expected re-pin: 同一字典键以编辑后 `stage-prompts.md` 新内容 SHA-256 替换值（implement 计算后落盘；断言结构与路径集合不变）
  - affected `tests/integration/test_skill_delegation_postprocessing.py::test_feature_flags_and_readonly_deferred_pointer`（line 36）— current: `"skills/external/sdd-loop-driver/references/stage-prompts.md": "53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0"` — expected re-pin: 同上（第二处宿主，与新内容哈希相等；断言结构不变）

### F-2 — token: G5 discipline-lines guard

- **pattern**: `G5_DISCIPLINE_LINES|test_c7_g5_discipline_lines_inlined`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "G5_DISCIPLINE_LINES|test_c7_g5_discipline_lines_inlined" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_skill.py:230,246,248` — reason: 五条 G5 纪律行与 `明确授权` 逐字保留，既有断言不改、保持绿（PD-06/TI-06）。

### F-3 — token: stage-prompts skeleton section markers / CB-01 guard

- **pattern**: `第②段：执行要求|test_c10_stage_prompts_`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "第②段：执行要求|test_c10_stage_prompts_" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_skill.py:291,294,307` — reason: 三段标记/章节名与无占位符断言保持原样；新增行在既有第②段围栏内不改变章节标题（TI-06）。

### F-4 — count: stage-prompts full-tier line-count guard

- **pattern**: `two_slot_commands_request_the_full_tier`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "two_slot_commands_request_the_full_tier" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_suite_tier_contract.py:561` — reason: 该测试同时钉 `stage-prompts.md` 含 `run-tests.sh`+`baseline-failed.txt`/`final-failed.txt` 的行各恰 1 条与 `efficiency-model.md` 中 `| \`baseline\` |` / `| \`closure\` |` 行各恰 1 条且含 `run-tests.sh --full --names-out`；新增调用约定行不含这两个文件名，§2.9 不新增同名槽位表行，断言保持（PD-06/TI-06）。

### F-5 — token: WG-18 family literal in test tree

- **pattern**: `WG-18`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "WG-18" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_wp_gate.py:43,59` — reason: 仅模块 docstring 的条款覆盖说明；无断言改动，WG-01…WG-18 行为/用例保持不变（PA-05/PA-07）。

### F-6 — count: WG closed-family title count 18→19 (literal)

- **pattern**: `WG-01…WG-18|WG-01\.\.\.WG-18|WG-01-WG-18`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "WG-01…WG-18|WG-01\\.\\.\\.WG-18|WG-01-WG-18" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；契约标题改动仅在 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`，新 WG-19 断言由 PA-05/PA-07 新增测试钉住。

### F-7 — token: new finding code serial-unjustified

- **pattern**: `serial-unjustified`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "serial-unjustified" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；新 finding 码由 WG-19 新增夹具首钉（PA-05/PA-06/PA-07）。

### F-8 — token: new WPPlan fields serial_reason_code / serial_reason_evidence

- **pattern**: `serial_reason_code|serial_reason_evidence`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "serial_reason_code|serial_reason_evidence" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；两可选字段由 WG-19 新增测试首钉（PA-06/PA-07）。

### F-9 — token: existing write_isolation=worktree literal

- **pattern**: `write_isolation=worktree`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "write_isolation=worktree" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_dispatch_recipes_tdd_segment.py:106` — reason: § 阶段子代理预算与分段既有 `write_isolation=worktree` 断言保留；只追加指针行不删除该 token，且指针/新增文本不得出现 `WG-09`/`≤8`/`exceeds 8` 或其余 `PINNED_LITERALS` 复述（PA-11，另见 F-25）。

### F-10 — token: existing state-spine reentry-required literal

- **pattern**: `reentry-required`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "reentry-required" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_loop_state_recovery_contract.py:685,697,698,745` — reason: 既有 HR5/状态感知断言保留、不修改（CB-14）。
  - coincidental `tests/unit/test_loop_state_engine.py:991,995,1413` — reason: `loop-state.py` 未改动；`reentry-required` 语义保持（CB-10/CB-14）。
  - coincidental `tests/unit/test_loop_state_spine_recovery.py:617,628,811,858` — reason: 既有中断形态/状态脊恢复夹具保持；新增 `spine_next_action` 未知键不触发违规（CB-07/CB-14）。

### F-11 — token: new handoff key spine_next_action

- **pattern**: `spine_next_action`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "spine_next_action" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；由新守卫 `test_sdd_loop_driver_context_budget.py` 夹具首钉（CB-07/CB-12）。

### F-12 — token: client-specific ratio field context_usage_ratio (must stay absent)

- **pattern**: `context_usage_ratio`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "context_usage_ratio" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；新文本不引入该字段（CB-06）。

### F-13 — token: new invocation token --workers 4

- **pattern**: `--workers 4`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "--workers 4" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；由 §2.9 与调用面投影 + 新 drift 守卫首钉（TI-02/TI-04/TI-05）；implements 代表性子集读数在 implement 阶段记录（TI-08）。

### F-14 — token: new owner subsection §2.9

- **pattern**: `§2\.9|2\.9 定向测试调用约定`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "§2\\.9|2\\.9 定向测试调用约定" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；由 `efficiency-model.md` §2.9 文本与新守卫首钉（TI-01/TI-05）。

### F-15 — token: new guard module filenames

- **pattern**: `test_sdd_loop_driver_(stage_prompt_discipline|context_budget|package_merge|test_invocation_convention)`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "test_sdd_loop_driver_(stage_prompt_discipline|context_budget|package_merge|test_invocation_convention)" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；四个新守卫文件为 EAS `pinned-test` 新增成员（PD-05/CB-12/PA-10/TI-05）。

### F-16 — wording: new tool-batching discipline wording

- **pattern**: `碎片式|碎片读取|碎片命令`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "碎片式|碎片读取|碎片命令" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23）；新纪律措辞仅落 `stage-prompts.md` 第②段并新增守卫断言（PD-02/PD-05）。

### F-17 — token: token-efficiency owner full path

- **pattern**: `\.specify/shared/guidelines/token-efficiency\.md`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "\\.specify/shared/guidelines/token-efficiency\\.md" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_context_management_engine.py:77,612,614` — reason: 该测试的 context cap owner cell 常量已引用同一路径；本特性不改其断言/夹具，新增指针不改变该文件。

### F-18 — token: token-efficiency.md owner filename in tests

- **pattern**: `token-efficiency\.md`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "token-efficiency\\.md" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_feedback_step_reference_form.py:258`; `tests/contract/test_token_efficiency_gates.py:37`; `tests/contract/test_token_efficiency_discipline.py:17,75`; `tests/contract/test_clause_coverage.py:61`; `tests/contract/test_validate_tasks_parallel_safety.py:177,179,185,186,237,303,305,551,552`; `tests/contract/test_token_efficiency_feedback.py:35`; `tests/contract/test_context_management_engine.py:77,612,614`; `tests/contract/test_checker_form.py:39`; `tests/contract/test_user_facing_comprehension_doc.py:460`; `tests/contract/test_run_checks.py:707`; `tests/contract/test_context_management_declarations.py:44`; `tests/fixtures/non-disposable/corpus-a1/scripts/python/closure-acceptance-check.py:5` — reason: 均为 token-efficiency owner 既有引用/夹具，本特性仅在 `stage-prompts.md`/`state-awareness.md` 新增指向该 owner 的指针，不改写/删除这些断言；新增文本不复制阈值表（PD-03/CB-03）。

### F-19 — wording: HR5 check-spine call-point literal

- **pattern**: `每次 U2 派发前|写 `stalled` 前`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: ``grep -rnE "每次 U2 派发前|写 `stalled` 前" tests/ --include='*.py'``
- **hits**:
  - coincidental `tests/contract/test_loop_state_recovery_contract.py:709` — reason: HR5 逐字原词保留；CB-08 扩展的“写 `reentry-required` 前”调用点追加在 owner 文档/新守卫，不修改该既有断言行。

### F-20 — token: client-neutrality Feature NNN regex guard

- **pattern**: `Feature \\d\{3\}`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "Feature \\\\d\\{3\\}" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_derivation_definitions.py:149`; `tests/contract/test_loop_state_recovery_contract.py:789` — reason: 中性守卫断言原样保留；新增 shipped 文本保持零 `Feature NNN`（PD-08/CB-14）。

### F-21 — token: serial-reason.yaml fact references in tests

- **pattern**: `serial-reason\.yaml`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "serial-reason\\.yaml" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_structure_review_owner.py:52`; `tests/contract/test_structure_review_declarations.py:255,257,258`; `tests/contract/test_concurrency_serial_reason.py:8,21,254,325`; `tests/contract/test_concurrency_declarations.py:174,200,209,372,395` — reason: 既有事实 owner/词汇闭集断言保持；本特性不改 `serial-reason.yaml`（6 码不变），WG-19 只读消费（PA-02/PA-06/PA-12）。

### F-22 — wording: existing two-write shared-tree fixture `_write_pair`

- **pattern**: `_write_pair\(`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "_write_pair\\(" tests/ --include='*.py'`
- **hits**:
  - affected `tests/unit/test_wp_gate.py::test_preflight_admits_a_covered_plan`（fixture 定义 line 589；调用 lines 665,677,715,830,842）— current: `_write_pair(overlap=False)` builds two independent disjoint write packages with no `write_isolation` — expected re-pin: `_write_pair(overlap=False)` sets `plan["write_isolation"] = "worktree"` before re-hash (pattern remains `serial`), preserving `test_preflight_admits_a_covered_plan`'s `rc=0 / verdict=admit / findings=[]` assertion; `overlap=True` branch unchanged；reverse assertion (shared-tree without reason rejected) added as new WG-19 tests（PA-07）。
  - coincidental `tests/unit/test_wp_gate.py:715` — reason: `overlap=True` 分支（写域重叠）不满足 WG-19 候选条件，调用与断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wp_coordination.py:197` — reason: `_write_pair` 在该文件仅定义无调用点；不触发 WG-19 面，不改该定义。

### F-23 — token: c11 self-containment guard on stage-prompts pointer adjacency

- **pattern**: `test_c11_self_containment_no_runtime_framework_reads`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "test_c11_self_containment_no_runtime_framework_reads" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_skill.py:422` — reason: 既有自包含守卫保留；PD-03 要求新增指针行及其上一行不形成 `MUST[^.]*\.specify/`/`必须先读`/`运行时必读` 邻接（`stage-prompts.md` 第②段新增行遵守，守卫保持绿）。

### F-24 — token: state-awareness `.specify/specs/` client-neutrality guard

- **pattern**: `state-awareness\.md must stay client-neutral`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "state-awareness\.md must stay client-neutral" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_loop_state_recovery_contract.py:790,792` — reason: `state-awareness.md` 新文本保持 `Feature \d{3}` 与 `.specify/specs/` 零命中（CB-14）；两断言原样保留。

### F-25 — token: dispatch-recipes TDD-segment pinned literals / WG-09 restatement guard

- **pattern**: `test_the_stricter_decomposition_bound_stays_with_wp_gate|WG-09.*not in section`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "test_the_stricter_decomposition_bound_stays_with_wp_gate|WG-09.*not in section" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_dispatch_recipes_tdd_segment.py:109,118` — reason: § 阶段子代理预算与分段既有 `PINNED_LITERALS`/`slot_cap_default`/`write_isolation=worktree` 断言与 `WG-09 not in section`/`≤8`/`exceeds 8` 禁复述保持；方向 3 只在该节追加指向 `decomposition-model.md` §13 的指针，不复述闭集或上限（PA-11）。

## Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 驱动 owner 文件（`SKILL.md`、`stage-prompts.md`、`dispatch-recipes.md`、`decomposition-model.md`、`state-awareness.md`、`watch-model.md`、`efficiency-model.md`）与角色 agent 模板、`implement-feature`/`create-tasks` 提示面在位且可扩展 | `research.md` M-03/M-05/M-07/M-10；`test-evidence/plan-measurements.txt`（行数/锚点实测 2026-12-23） | verified | — |
| EP-002 | `loop-state.py` 提供只读 `snapshot`/`check-spine` 与默认 dry-run 的 `recover`，状态集含 `reentry-required`，watcher 判定/退出码契约在位 | `research.md` M-05/M-13（`loop-state.py` 行 76、968–1094；`--help`；`state-awareness.md` 行 162–198） | verified | — |
| EP-003 | `decomposition-model.md` §13/§15、`wp-gate.py` WG 检查、070/093 契约与并发 facts 及模拟器测试在位，可在不削弱既有断言前提下扩展 | `research.md` M-07/M-08/M-09；`test-evidence/plan-measurements.txt`（`wp-gate.py` 2092 行、WG-01…WG-18、6 码/槽位 facts） | verified | — |
| EP-004 | `sync-mirrors.py --check` 基线 rc 0 且 `.specify/shared/` 与框架源 150 文件逐字节一致，可据以投影新改动并检查漂移 | `research.md` M-02；`test-evidence/plan-measurements.txt`（`sync-mirrors.py --check` rc 0，shared 150 files byte-identical） | verified | — |
| EP-005 | `scripts/bash/run-tests.sh` 参数面（`--workers`/`--serial`/`--full`/`--names-out`）与 086/098 钉住测试在位，可在不改默认行为前提下消费 | `research.md` M-10；`test-evidence/plan-measurements.txt`（run-tests.sh 463 行、四个钉住测试文件与 2 文件 8 节点子集实测） | verified | — |
| EP-006 | 135 只读载体含 implement plan fence（行 468）与框架观察（行 699）可定位共享树串行与上下文/延迟事实；本特性不写入/清理/干扰 135 | `requirements.md` § 现状锚点（2026-12-22 dated record）+ 2026-12-23 只读复核 `/storage/project/cloud-native-ai/spec-kit/.specify/state/135-path-time-positioning.md:468,699`（line 468 plan fence `write_isolation:"shared-tree" / pattern:"serial" / serial_reason_code:"write-conflict"`；line 699 ~925k/1M 上下文与 watcher 延迟 35m40s+20m06s 观察）；本阶段只读未写 135 | verified | — |
| EP-007 | 实现阶段可在既有测试套件上冻结失败名基线并在 closure 槽位做名称级比较；当前 plan 阶段未执行测试 | 待 implement 起点 baseline 槽位实测（本阶段 E3 `not-run-docs-only`） | unverified | — |
| EP-008 | 代表性子集的默认调用与显式约定调用可经 `scripts/bash/run-tests.sh` 记录结果集/退出码/worker 数/耗时读数；入口简报耗时仅作背景不作阈值 | 待 implement 实测记录（`quickstart.md` S-5 命令与前提已列出） | unverified | — |

## Inherited Blockers

*Owner: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `058`: `.specify/features/058-sdd-loop-driver.md`, `.specify/specs/058-sdd-loop-driver/verification.md`
- `063`: `.specify/features/063-review-p1-governance.md`, `.specify/specs/063-review-p1-governance/verification.md`
- `064`: `.specify/features/064-subagent-concurrency.md`, `.specify/specs/064-subagent-concurrency/verification.md`
- `067`: `.specify/specs/067-loop-efficiency-hardening/verification.md`
- `069`: `.specify/features/069-execution-expression-sdd.md`, `.specify/specs/069-execution-expression-sdd/verification.md`
- `070`: `.specify/features/070-subagent-task-teams.md`, `.specify/specs/070-subagent-task-teams/verification.md`
- `075`: `.specify/specs/075-sdd-loop-efficiency/verification.md`
- `086`: `.specify/features/086-efficient-test-execution.md`, `.specify/specs/086-efficient-test-execution/verification.md`
- `093`: `.specify/features/093-concurrency-by-default.md`, `.specify/specs/093-concurrency-by-default/verification.md`
- `098`: `.specify/specs/098-suite-speed-optimizations/verification.md`
- `119`: `.specify/features/119-driver-gate-batch.md`, `.specify/specs/119-driver-gate-batch/verification.md`
- `134`: `.specify/features/134-skill-delegation.md`, `.specify/specs/134-skill-delegation/verification.md`

依赖集依据：`requirements.md` § Related Feature 列出的候选既有特性（058/064/069/070/075/086/093/098/119/134）及其演化规格（063/067）。三源抽取读数（2026-12-23 实测，`test-evidence/plan-measurements.txt` 对应运行）：详情文件均无 `## Deferred` 节（0 行）；12 个 `verification.md` 中 `blocked|deferred|partial` 状态行与非空 `deferred_tasks=` 合计 **19 行**（`058` 9 / `069` 6 / `093` 3 / `134` 1），其余（`063`/`064`/`067`/`070`/`075`/`086`/`098`/`119`）零行；19 行全部逐条处置如下（全部 `not-applicable`，由各父特性自身持有、不构成本特性继承前提）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `058:SC-001_status` | not-applicable | — | this-slice | 058 自身分阶段验收状态（partial，`.specify/specs/058-sdd-loop-driver/verification.md:15`）；058 是驱动/拓扑 owner，本线只引用其手册/owner 文件，不继承其测量 |
| 2 | `058:SC-002_status` | not-applicable | — | this-slice | 同上（partial，line 19）；058 自身演练待其自身 T031 |
| 3 | `058:SC-003_status` | not-applicable | — | this-slice | 同上（partial，line 23）；不构成本特性前提 |
| 4 | `058:SC-004_status` | not-applicable | — | this-slice | 同上（partial，line 27） |
| 5 | `058:SC-005_status` | not-applicable | — | this-slice | 同上（partial，line 31） |
| 6 | `058:SC-006_status` | not-applicable | — | this-slice | 同上（partial，line 35） |
| 7 | `058:SC-007_status` | not-applicable | — | this-slice | 同上（partial，line 39） |
| 8 | `058:SC-008_status` | not-applicable | — | this-slice | 同上（partial，line 43）；058 自身收束项不构成本特性前提 |
| 9 | `058:deferred_tasks` | not-applicable | — | this-slice | 058 的 `deferred_tasks=T031`（line 53）是其自身延后任务；本线不改 058 流程、不认领 |
| 10 | `069:SC-001_status` | not-applicable | — | this-slice | 069 自身分片状态（partial，`.specify/specs/069-execution-expression-sdd/verification.md:36`）；069a/069b 切片残留由 069 持有，本特性只引用类别轴语义 |
| 11 | `069:SC-002_status` | not-applicable | — | this-slice | 同上（partial，line 45） |
| 12 | `069:SC-003_status` | not-applicable | — | this-slice | 同上（deferred，line 54）；待后续表达类特性，不归本线 |
| 13 | `069:SC-004_status` | not-applicable | — | this-slice | 同上（deferred，line 64） |
| 14 | `069:SC-005_status` | not-applicable | — | this-slice | 同上（deferred，line 74） |
| 15 | `069:SC-006_status` | not-applicable | — | this-slice | 同上（deferred，line 84） |
| 16 | `093:SC-006_status` | not-applicable | — | this-slice | 093 自身 blocked（无 effective≥2 真实运行，`.specify/specs/093-concurrency-by-default/verification.md:78`）；本特性只读引用其闭集/槽位/读数事实，不继承其运行测量 |
| 17 | `093:SC-007_status` | not-applicable | — | this-slice | 093 自身 partial（line 87）；同上不继承 |
| 18 | `093:SC-010_status` | not-applicable | — | this-slice | 093 自身 partial（line 104）；同上不继承 |
| 19 | `134:SC-010_status` | not-applicable | — | this-slice | 134 自身 supporting partial（`.specify/specs/134-skill-delegation/verification.md:65`）；本特性与 134 正交，不继承其范围闭合测量 |
| 20 | — | not-applicable | — | — | 零行读数：`063`/`064`/`067`/`070`/`075`/`086`/`098`/`119` 详情/验证无 blocked/deferred/partial 状态行且 `deferred_tasks=` 为空；19 条抽取行已全部处置，不连接任何其他源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-23):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 12 entities（E-1…E-12）+ 14 invariants（I-01…I-14）+ 16 validation rules（V-01…V-16） |
| Contracts | `contracts/` | 4 files, 46 clauses（PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10）：`prompt-discipline` PD-01…PD-09（9）、`context-budget` CB-01…CB-14（14）、`parallel-admission-and-merge` PA-01…PA-13（13）、`test-invocation-convention` TI-01…TI-10（10） |
| Quickstart | `quickstart.md` | 10 scenarios（S-1…S-10；S-7 executed-at-plan，其余逐例标注 planned-post-implement 与前提） |
| Feature reference | `feature-ref.md` | 23 FR→条款映射 + 8 SC→证据映射 + 交付根/镜像映射 + 6 边界分组 |
| Research | `research.md` | M-01…M-15（15 项实测）+ R-01…R-13（13 项裁决）+ 受影响既有钉住测试清单 |
| Evidence | `test-evidence/` | `plan-gates.txt` / `plan-audit.md` / `plan.jsonl` / `plan-measurements.txt` / `plan-sweep.txt` |

契约形态读数（2026-12-23，`pre-analyze-check --stage plan` 读数以 `test-evidence/plan-gates.txt` 实际输出为准；本表不预写门结果计数）：46 条域前缀条款（`PD-01…PD-09` / `CB-01…CB-14` / `PA-01…PA-13` / `TI-01…TI-10`，`definitions()` 识别 `clauses=46`）；因 requirements 只读且引用外部 `C-xxx`，`clause_extract` 记 4 契约 `md-none` / 0 extractable 并各发 1 条 `clause-form` advisory（非阻塞、与 070 域前缀先例同形，见 PA13 / R-13）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1; US1 场景 2; US1 场景 3 | `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 输出与变异红跑/恢复记录；`tests/contract/test_sdd_loop_driver_skill.py`（G5/骨架/自包含/镜像）、`tests/contract/test_suite_tier_contract.py`、两处 stage-prompts SHA-256 新值重钉；`feature-ref.md` §4 |
| SC-002 | US2 场景 1; US2 场景 2; US2 场景 3; US2 场景 4 | `tests/contract/test_sdd_loop_driver_context_budget.py`（真实 `loop-state.py --action check-spine` 夹具 + snapshot/recover dry-run + 变异）；`tests/contract/test_loop_state_recovery_contract.py` / `test_loop_state_contract.py` 保持绿 |
| SC-003 | US3 场景 1; US3 场景 2; US3 场景 3; US3 场景 4 | WG-19 正反夹具（`tests/unit/test_wp_gate.py`、`tests/contract/test_sdd_loop_driver_wp_gate.py`、`test_sdd_loop_driver_wp_coordination.py`）+ §13 准入/串行理由夹具 + C-074 记录 + 既有 C-069…C-074 测试 |
| SC-004 | US4 场景 1; US4 场景 2 | `tests/contract/test_sdd_loop_driver_package_merge.py`（合并/不合并夹具、verifier 派发计数、E6 verdict 覆盖/缺失畸形判 fail）+ 既有 VI/SD 测试 |
| SC-005 | US5 场景 1; US5 场景 2; US5 场景 3 | `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` + `test_test_entry_guard.py`；086/098 契约与 4 个钉住测试零改动全绿；代表性子集默认 vs `--workers 4` / `--serial` 读数（implement 记录） |
| SC-006 | US6 场景 1 | 变更集与结构化检索输出；`sync-mirrors.py --check` rc 0；`test_shipped_surface_client_neutrality.py` 零违规；docs/glossary 检查；`feature-ref.md` §2 |
| SC-007 | US6 场景 2 | 既有钉住测试 diff/输出；方向 1/2/4 与 WG-19 变异演练记录；两槽位 `--full --names-out` 与 `comm -13`；无 push |
| SC-008 | US6 场景 2 | `test-evidence/verbatim-check.txt`（`**Input**` 283 字符 / 453 字节 / SHA-256 `f7c47ced…2ade`）；feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` 变更集归类 vs EAS；non-goals 核对 |


