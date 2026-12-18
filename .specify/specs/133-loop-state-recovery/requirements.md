# Requirements Specification: Loop-State Recovery（循环状态恢复 — 补齐 Feature 065 的 065b/065c 剩余切片）

**Requirement Branch**: `133-loop-state-recovery`
**Created**: 2026-12-18
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者、sdd-loop-driver 驱动者与需要核对 Feature 065 剩余切片（中断生命周期 + 恢复程序）的读者——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定 `loop-state.py` 的 `check-spine` / `recover` 能力范围、两类剩余中断形态、恢复动作与锁/隔离/上送件契约、与 065a 快照及 ah 089/090 的边界时打开本规格，据 FR-001…FR-020 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏."
**Input (follow-up, same commission, verbatim)**: User description: "按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项"

## Related Feature *(mandatory)*

**Feature ID**: 065  
**Feature Name**: SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）

**候选绑定事实（requirements 阶段只记录，不预设结论；已由 `/speckit.clarify` 按 reuse-first 门裁定，见 A-03 与 § Clarifications）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 读取 `.specify/features.md` 与 `.specify/features/*.md`（2026-12-18 实测），与本次范围相关的候选如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `065` SDD 循环中断感知与状态恢复 | Planned | 拥有 Feature 065 umbrella 规格（52 条 FR 定义、17 条 SC 定义、5 份契约：LS/RC/SP/SN/NR）与已交付切片 065a（`snapshot` / `--probe` / `--self-test`）；详情文件明确记录 `recover`、`check-spine`、`heartbeat-stalled`、`lifecycle validation`、`salvage`、`apply locks` remain Planned | 本特性补完 065 的剩余两片：065b（剩余中断形态 + `check-spine`）与 065c（`recover` 程序）；直接消费 065 requirements B/C 区与 LS/RC/SP/SN/NR 契约 | **已绑定**（2026-12-18 `/speckit.clarify` Mode A；本规格作为 Feature 065 的剩余切片 065b/065c 演化规格，不新建 Feature 行） |
| `058` 无人值守 SDD 循环驱动机制 | Implemented | U0–U6、每线状态脊、阶段哨兵、U4 独立校验、U5 卡死处置与 `watch-target.sh` 判定状态机 | 正交 owner：本特性只扩展现有驱动技能引擎 `loop-state.py` 并消费其文档/阈值，不重定义 058 语义 | 不改绑（正交 owner） |

**绑定裁决（2026-12-18，`/speckit.clarify` Mode A，reuse-first 门复扫）**：绑定既有 Feature `065`（`Planned`），本规格作为 Feature 065 的剩余切片（065b/065c）演化规格，**不新建 Feature 133 行/详情**。依据：① reuse-first——Feature 065 已拥有本特性全部范围的 umbrella 规格与 5 份契约，其详情明确记录 `recover` / `check-spine` / `heartbeat-stalled` / `lifecycle-spine-violation` / `salvage` / `apply locks` remain Planned，新建 Feature 会形成重复 owner；② 绑定先例——`121-stateful-skills` 以演化规格绑定既有 Feature 013 且不新建 Feature 行，切片 `065a-state-awareness` 绑定 Feature 065 且不新建 Feature 行；③ 固定身份 133 只决定 spec 目录/分支编号，不构成新 Feature 依据。**终态承接载体与时机**：Feature 生命周期状态唯一权威是 `.specify/features.md` 065 行的 `Status` 列（本文件不另立状态表）；clarify 保持 `Planned` 不变，后续 plan / tasks / implement / review / seal 依 `feature-integration.md` § Status State Machine 与 Pre-Status-Flip Gate 推进该行，并把本规格的交付与验收记录写入 `.specify/features/065-loop-interruption-recovery.md`。绑定义务已同步落账：`.specify/features.md` 065 行 Last Updated 与 `.specify/features/065-loop-interruption-recovery.md` 的 Related Specifications / Latest Review。

## Overview

用户授权（本轮，逐字承载于 `**Input**`）：`和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.` → 本轮已确认选择按仓内 SDD 流程为 ai-harness 领先的缺口建线，本线取对账缺口 **G11**。

本线切片（逐字引自简报 §1.2 主题）：**Loop-state interruption lifecycle + recovery（补完 Feature 065 的 065b/065c 剩余切片）**。

对账结论（引摘主仓 2026-12-17 spec-kit ↔ ai-harness 全面对账报告 G11 行）：

> Loop-state 中断生命周期 + 恢复（ah 089 / 090，归 053）| 驱动 `loop-state.py` 4836 行（check-spine 与 recover 已实现），recovery 字段落状态脊 | sk 065 `Planned`：`loop-state.py` 3262 行，`recover`/`check-spine` 返回结构化拒绝（065b/065c 未交付）

本仓已交付状态与缺口（本仓实测读数见 § 现状锚点）：

- **已交付（065a）**：`skills/external/sdd-loop-driver/scripts/loop-state.py` 实现 `snapshot`、`--probe`、`--self-test`；八类中断形态封闭词表中检测六类（`unwatched` / `dead-no-exit-record` / `deadline-overrun-live` / `artifacts-without-completion` / `stale-signal` / `remote-unreachable`）；给出只读 `recovery_action` 建议。
- **未交付（065b）**：`heartbeat-stalled` 与 `lifecycle-spine-violation` 两类形态不检测（`FORMS_065A` 只含六类）；`check-spine` 返回结构化拒绝（`REFUSAL_OWNER["check-spine"] = "065b"`）；状态脊机读段没有确定性校验器；驾驶者生命周期规则缺少可执行校验入口。
- **未交付（065c）**：`recover` 返回结构化拒绝（`REFUSAL_OWNER["recover"] = "065c"`）；无默认 dry-run/`--apply` 落盘、无 `resume` 提交路径、无 salvage 记录写入、无 `retry` 物理隔离、无 `stop` 上送件、无 `watch` 标记刷新、无同线恢复锁与 `--break-lock`。

本特性把上述缺口收敛为可判定需求：以既有 `loop-state.py` 为唯一承载（不引入第二套状态感知/恢复机制），按 065 requirements B/C 区与 LS/RC/SP/SN/NR 契约实现 065b（两类剩余形态 + `check-spine` 只读校验器 + 生命周期规则/文档）与 065c（`recover` 默认 dry-run、`--apply` 才写；封闭动作集、幂等、先写后动、隔离而非删除、不杀进程、不删 worktree；状态脊恢复记录字段与同线锁）；与 065a 的快照/派生判定/状态脊格式保持兼容；同步框架源与镜像（`skills/external/sdd-loop-driver/` → `.specify/skills/sdd-loop-driver/`，不手改镜像）；补齐确定性测试与变异演练。

本线以「补齐 065 剩余切片」的方式收敛并承接 Feature 065 的终态（是否推进 Feature 065 状态、以何载体记录由 clarify/plan 裁定，见 A-03）。ai-harness 的 089 / 090 规格与 `ah-sdd-loop-driver/scripts/loop-state.py` 只作**只读外部证据**（移植/适配参考，非运行时依赖）；本仓 065 requirements B/C 区与契约是语义来源，两者差异的取舍按 A-02/A-06 裁决。

明确不做（详见 § 显式排除项）：不新增第二引擎/存储/常驻服务/新命令；不改 watcher 判定状态机、阈值与退出码；不改四件套/Registry 语义与阶段命令内部流程；不自动 push/merge/kill/删证据/删 worktree；不批量改写既有 spec 目录。

## 现状锚点（2026-12-18 本仓与只读外部实测；dated record，仅作可行性输入，非运行时保证）

- **本仓引擎 `skills/external/sdd-loop-driver/scripts/loop-state.py`**：3262 行（Python ≥ 3.8，标准库）；`REFUSAL_OWNER = {"recover": "065c", "check-spine": "065b"}`（line 62）；`INTERRUPTION_FORMS` 八类词表在位（lines 76–77），`FORMS_065A` 仅六类（line 81）；`refusal_envelope()` 输出 `reason="not-implemented-in-065a"` 与逐动作 `owner`（lines 2118–2128）；`main()` 对 `REFUSAL_OWNER` 命中即回拒绝信封并 exit 1（line 3119）；`--action` choices 已含 `snapshot`/`recover`/`check-spine`（line 3089）；`--self-test` 含拒绝信封用例（line 2700 循环 `REFUSAL_OWNER`）；`recover` 专用旗标（`--apply` / `--salvage` / `--evidence` / `--window` / `--lock-wait` / `--break-lock`）尚不存在；脚本已带 `script-interface:86` 生成块与 `_SIG_DECLARED` 选项词表（line 3210）。
- **镜像关系**：`skills/external/sdd-loop-driver/scripts/loop-state.py` 与 `.specify/skills/sdd-loop-driver/scripts/loop-state.py` 当前字节一致（`cmp` 实测），由 `scripts/python/sync-mirrors.py` 投影生成（禁止手改镜像）。
- **owner reference `skills/external/sdd-loop-driver/references/state-awareness.md`**：171 行；入口表记录拒绝态（line 23）；stale-signal 物理隔离与 stale-unisolated 停线归 065c（line 39）；watchbeat 写入义务归 065b（line 53）；`heartbeat-stalled` 与 `lifecycle-spine-violation` 两行标注「065b 保留，不检测」（lines 67–68）；C-48 salvage 门明确「本切片不写 salvage 记录（065c 承接）」（line 154）。
- **驱动手册与文档**：`skills/external/sdd-loop-driver/SKILL.md` 291 行；Hard Requirement 8（line 120）仅写 065a 的「快照只读」边界，未含 `check-spine` 调用点或 `recover` 显式落盘纪律；`docs/reference/skills/sdd-loop-driver.md` 145 行，§ 状态感知快照（line 65）仍写 `recover`/`check-spine` 返回结构化拒绝（line 74）。
- **既有测试读数**：`tests/unit/test_loop_state_engine.py` 1619 行 / 58 个 `def test_`；`tests/contract/test_loop_state_contract.py` 751 行 / 21 个 `def test_`，其中 `test_not_implemented_action_refusal_envelope`（line 142）钉住拒绝信封行为（`reason=not-implemented-in-065a`、`owner=065b/065c`、exit 1）；`tests/contract/test_sdd_loop_driver_skill.py` 660 行 / 26 个 `def test_`，钉住 SKILL.md H2 集合与镜像文件清单。
- **父 Feature 065 既有规格（只读参考）**：`.specify/specs/065-loop-interruption-recovery/requirements.md` 336 行，52 条 FR 定义 / 17 条 SC 定义；五份契约共 159 条条款——`loop-state-cli.md` 43 行 / 23 条（LS）、`recovery-actions.md` 77 行 / 38 条（RC）、`spine-and-watchbeat.md` 61 行 / 32 条（SP）、`snapshot-and-interruptions.md` 82 行 / 44 条（SN）、`non-regression-and-tests.md` 44 行 / 22 条（NR）。`notes/decomposition-gate.md` 记录 plan 入口 `split-required`（52 > 30）与三片提议 `065a-state-awareness` / `065b-interruption-lifecycle` / `065c-recovery`，三片共享 Feature 065。
- **065a 已交付切片（只读参考）**：`.specify/specs/065a-state-awareness/requirements.md` 328 行，25 条 FR 定义 / 11 条 SC 定义；四份切片契约 60 条（17/18/14/11）；`verification.md` 与 Feature 详情记录 065a 只交付 `snapshot` / `--probe` / `--self-test` 与六类形态。Feature 065 在 `.specify/features.md`（line 77）与 `.specify/features/065-loop-interruption-recovery.md`（line 6）均为 `Planned`，详情 Latest Review 明确 `recover` / `check-spine` / `heartbeat-stalled` / `lifecycle-spine-violation` / salvage / apply lock 未交付。
- **只读外部证据（ai-harness，非运行时依赖）**：`.ah/specs/089-loop-state-interruption-lifecycle/requirements.md`（10 条 FR / 3 条 SC；tasks T001–T006）与 `.ah/specs/090-loop-state-recovery/requirements.md`（12 条 FR / 4 条 SC；tasks T001–T005）；`ai-harness/skills/external/ah-sdd-loop-driver/scripts/loop-state.py` 4836 行，含 `validate_spine_text` / `spine_identity_violations`（lines 855–1050）、`do_check_spine`（line 1053）、`do_recover`（line 1541）、`action_ladder`（line 2803）、`FORMS_065B`（line 90）。本阶段只读，不修改。
- **工具与环境**：`git version 2.43.5`；`Python 3.11.11`；`pyproject.toml` 的 `requires-python = ">=3.8"`；测试唯一入口 `scripts/bash/run-tests.sh`、镜像生成器 `scripts/python/sync-mirrors.py`、watcher `skills/external/sdd-loop-driver/scripts/watch-target.sh`、owner 参考 `references/watch-model.md` 与 `references/stage-prompts.md` 均在位。worktree 分支 `133-loop-state-recovery`，feature base `3ee961a171565325fbab611b25f612746aa9c0ed`，HEAD `ca40c0170`（observer instance）；`git status --short` 仅未跟踪 `.specify/specs/133-loop-state-recovery/`（手工 scaffold）。本阶段写声明行之前 `flow-class-check.py --action lookup --unit-id "spec:133-loop-state-recovery"` 读得 `declaration-malformed`（模板占位 `[FLOW CLASS]`，exit 1，见 `test-evidence/flow-class-lookup-before.txt`）；派发时四元组为 `flow_class=execution; source=default; marker=; error=owner-unavailable`。

## 既有约束（按指针引用）

- **宪法**：I SDD、II Feature-Centric、IV Test-First & Contract-Driven、VI Continuous Quality & Observability（根因修复、症状抑制不是修复、版本控制是备份）、IX Framework Scope Discipline（零过度工程）、XI Dogfooding（两顶帽子）、XII Tool Reuse、XIV One Source of Truth（owner / 指针纪律）、XVI Fast Fail、XVII Directory Governance、XXV Commission Fidelity（委托原文逐字承载）——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`。
- **脚本与分类契约**：`.specify/shared/definitions/script-interface-definitions.md`；`.specify/shared/definitions/flow-class-definitions.md`；`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、SC `Path`）。
- **065 契约 owner（语义来源）**：`.specify/specs/065-loop-interruption-recovery/contracts/loop-state-cli.md`（LS）、`recovery-actions.md`（RC）、`spine-and-watchbeat.md`（SP）、`snapshot-and-interruptions.md`（SN）、`non-regression-and-tests.md`（NR）；`.specify/specs/065-loop-interruption-recovery/requirements.md` B 区/C 区；065a 切片契约 `.specify/specs/065a-state-awareness/contracts/`（决定已冻结的 065a 信封与动作建议读法）。
- **既有机制 owner（只读边界）**：watch 判定语义、阈值与退出码归 `skills/external/sdd-loop-driver/references/watch-model.md` 与 `skills/external/sdd-loop-driver/scripts/watch-target.sh`；状态脊写入时点与 `retry_limit` 缺省归 `skills/external/sdd-loop-driver/references/stage-prompts.md` § Stall Handling；derived `loop_state` 映射表归 065a requirements 的对应条目（本规格不复述表）；状态感知 owner reference 为 `skills/external/sdd-loop-driver/references/state-awareness.md`；Line Registry / lease / ownership 归 Feature 064。
- **双身份与分发**：`.specify/shared/definitions/dogfooding-definitions.md` § 2；`scripts/python/sync-mirrors.py`（唯一镜像生成器，禁止手改镜像）；`.specify/shared/guidelines/gitignore-discipline.md`（scratch 先忽略后创建、提交前门控）。
- **测试与提交**：`AGENTS.md` § Testing（唯一入口 `scripts/bash/run-tests.sh`，`SPECKIT_PYTHON=/usr/bin/python3`）；`.specify/shared/guidelines/test-execution-efficiency.md`；`.specify/shared/workflow/artifact-commit-step.md`；`.specify/workflow/git.md`（不 push）。
- **既有守卫不回退**：§ 现状锚点列出的既有测试模块与相邻契约守卫并存；本线 MUST NOT 削弱既有断言（仅允许按 FR-016 把钉住拒绝行为的断言更新为实现后的行为并披露）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 剩余两类中断形态被确定性识别并接入动作裁决 (Priority: P1)

驱动者或恢复者拿到一次快照时，能识别出 065a 未覆盖的两类中断：心跳停跳（`heartbeat-stalled`）与生命周期脊违规（`lifecycle-spine-violation`），并得到与其他形态一致的确定性动作建议——心跳停跳只是警告、不把运行中阶段误判为 `STALLED`/`TIMEOUT`，生命周期脊违规不伪造完成而指向 `stop` 上送。

**Why this priority**: 065 的八类中断形态封闭词表缺这两类已导致「脊声称运行但没有任何存活证据」与「进程在但心跳停跳」两类场景只能靠人工判断；这是 065b 的核心价值。

**Independent Test**: 用夹具分别构造「pid 存在 + 心跳过期 + 无退出记录」与「spine_state=running + 无存活进程/新鲜心跳/新鲜 watchbeat + 无终态证据」，运行 `snapshot` 断言 `interruptions[]`、`loop_state` 与 `recovery_action`；再重放既有六类形态夹具作回归对照。

**Acceptance Scenarios**:

1. **Given** pid 记录存在、心跳年龄超过 watcher 拥有的最大年龄且无退出记录，**When** 运行快照，**Then** `interruptions[]` 含 `heartbeat-stalled`（带 pid/heartbeat 证据指针），`loop_state` 保持 `RUNNING`，不得据此判 `STALLED` 或 `TIMEOUT`（SC-002）。
2. **Given** 状态脊 `spine_state=running` 但无存活进程、无新鲜心跳、无新鲜 watchbeat 且无终态证据，**When** 运行快照，**Then** 报 `lifecycle-spine-violation` 并建议写 `stalled` 或 `reentry-required`，不得伪造完成或 `DONE`（SC-002）。
3. **Given** `lifecycle-spine-violation` 与 `heartbeat-stalled` 两类夹具分别求值，**When** 执行动作裁决，**Then** 前者落到 `stop`（reason 指生命周期脊违规），存活进程的 `heartbeat-stalled` 仍可落 `watch`，且既有 065a 动作候选规则对其它状态保持原判（SC-002）。
4. **Given** 065a 既有六类形态夹具，**When** 升级后运行快照，**Then** `loop_state`、六类形态条目与动作裁决与 065a 一致（零回归），八类中断形态词表保持封闭（SC-002、SC-009）。

---

### User Story 2 - 状态脊机读段与生命周期规则可被 `check-spine` 确定性校验 (Priority: P1)

驱动者在每次 U2 派发前与写 `stalled` 前，能用一个只读校验器检查状态脊机读段是否合法：必需字段、封闭取值、逐状态必填项、salvage 一致性、状态与最近判定是否矛盾；违规以机器可读清单阻断，而不是留到下一次事故才发现。

**Why this priority**: 状态脊是续跑与重入的唯一载体；没有确定性校验，缺字段或矛盾取值只会在事故恢复时暴露。这是 065b 的第二个核心价值。

**Independent Test**: 构造合法状态脊与逐条违规矩阵（缺 fence、schema 非 v1、重复键、裸 `state:`、非 `spine_` 键、空值、非法枚举、逐状态缺字段、salvage 不一致、状态/判定矛盾、身份不符、不可读输入），分别运行 `--action check-spine` 断言退出码、`result` 与 `violations[]`。

**Acceptance Scenarios**:

1. **Given** 一份合法 `spine_schema: v1` 机读段（满足该状态全部必填字段与跨字段规则），**When** 运行 `--action check-spine`，**Then** 退出码 0、`result=pass`、`violations=[]`（SC-001）。
2. **Given** 状态脊缺 fence、schema 非 v1、重复键、裸 `state:` 键、非 `spine_` 键、空值、非法枚举、逐状态缺必填字段、salvage 声称缺证据、或状态与 `last_verdict` 矛盾，**When** 运行 `--action check-spine`，**Then** 退出码 1 且 `violations[]` 以 `code` / `field` / `detail` 逐条点名（SC-001）。
3. **Given** 状态脊不可读或缺失，**When** 运行 `--action check-spine`，**Then** 退出码 2 且不输出猜测性通过；同时 `snapshot` 对 legacy 状态脊仍按 `schema=legacy` 降级求值、不自动迁移或改写文件（SC-001）。
4. **Given** 状态脊带 `spine_branch` / `spine_stage_base_commit` 且 `--repo` 可读，**When** 运行 `--action check-spine`，**Then** 分支不符、基线不可解析或非 HEAD 祖先以违规返回；`check-spine` 全程只读，唯一写路径 `--out` 落在 state dir / repo 内一律拒绝（SC-001）。

---

### User Story 3 - `recover` 恢复程序按封闭动作集执行，默认 dry-run、`--apply` 才落盘 (Priority: P1)

面对中断的线，恢复者得到一个确定性动作而不是自行发挥：已完成但未提交的阶段补提交后交回独立校验；失败或证据不足的阶段隔离旧信号后重试；达到上限或无法判定时停线并生成四要素上送件；`watch` 只刷新 watchbeat；`verify`/`none` 只交回控制权。任何动作默认 dry-run，只有显式 `--apply` 才产生写、提交、移动或锁。

**Why this priority**: 这是 065c 的主体价值——不仅知道发生了什么，还能以最小代价安全续跑，并把错误自动提交/误删证据的风险压到零。

**Independent Test**: 对「产物齐备仅缺提交」「产物齐备无哨兵（salvage 前/后）」「旧 status/pid 污染」「达到重试上限/终态停线」「活进程 TIMEOUT」「watch/verify/none」夹具分别运行 dry-run 与 `--apply`，核对动作、提交路径集合、隔离目录、计数、上送件与幂等重跑结果。

**Acceptance Scenarios**:

1. **Given** 任一动作裁决结果，**When** 不带 `--apply` 运行 `[[STR-004]]`，**Then** 不发生写、提交、移动或加锁，输出仍给出相同动作与 `steps[]` 计划（SC-003）。
2. **Given** 阶段产物齐备且末行哨兵存在、仅缺提交，**When** 运行 `recover --apply`，**Then** 只按显式路径提交该阶段归属的已存在文件（提交消息含中断来源 `run_id` 与 attempt），不重派阶段并交回 U4；重复执行返回 `already-applied` 且无第二次提交（SC-004）。
3. **Given** 产物齐备但无末行哨兵，**When** 未记录有效 salvage 且未传 `--salvage`，**Then** 动作为 `retry`；当传入 `--salvage --evidence <可定位引用>`（把 pre-flag `retry` 重分类为 `resume` 流程）且 `--apply` 时，**Then** 先写 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交，且该例外在 U4 结论与收尾汇总可见；证据不可定位拒绝；implement 代码路径永不自动提交（SC-004）。
4. **Given** 旧 status/pid/heartbeat/hook/watchbeat 载体存在，**When** 运行 `retry --apply`，**Then** 旧载体原子移入 `<state-dir>/attempts/` 下的尝试隔离目录（删除数为 0、既有目录不被覆盖），仅当全部移动成功后写 `attempt+1` 与 `spine_state: retrying`；部分移动失败返回 `failed`（exit 1）并列出 `moved[]`/`remaining[]` 且不递增；重复 `retry` 返回 `already-applied`（SC-005）。
5. **Given** 动作为 `stop`，**When** 运行 `stop --apply`，**Then** 写 `stalled` 状态脊（含 `spine_stall_reason`、证据指针、恢复记录）并生成一份含四要素 + watcher 快照字段且 `process_action=none` 的上送件，`spine_handoff_path` 指向它；不杀进程、不删证据、不移除 worktree、不 push；活进程 `TIMEOUT` 停线需最终 `--once` 快照与用户显式决定（引擎以 `requires_explicit_decision=true` 表达）；重复 `stop` 返回 `already-applied` 或仅重建缺失上送件（SC-006）。
6. **Given** 动作为 `verify` / `none` / `watch`，**When** 运行 `recover --apply`，**Then** `verify`/`none` 零写入并交回控制权；`watch` 只刷新 watchbeat 标记为 `event=watch-return`（不写状态脊、不递增 attempt、不提交），同 run/stage 新鲜标记已存在时返回 `already-applied`（SC-003）。

---

### User Story 4 - 同线恢复有独立原子锁，先写后动且幂等可重入 (Priority: P1)

两条线并发恢复互不干扰；同一条线上的第二个写者被有界等待后明确返回 `locked`，不会被静默串写；疑似陈旧锁不被自动清理，只有显式 `--break-lock` 才把旧锁移入隔离目录；任何恢复动作重复执行不产生第二次提交、第二次隔离或计数漂移。

**Why this priority**: 恢复动作修改状态脊、提交与隔离证据；并发写或多写者会放大事故，必须由锁与幂等契约兜底。

**Independent Test**: 构造锁持有/竞争/陈旧锁/`--break-lock`/评估后动作漂移（`action-changed`）/两线并发/重复执行夹具，断言 `result` 取值、退出码、文件系统与状态脊读数。

**Acceptance Scenarios**:

1. **Given** 第一条写者持有同线恢复锁，**When** 第二个写者在 `--lock-wait` 内尝试 `recover --apply`，**Then** 有界等待后返回 `result=locked`（exit 1）并附 holder 元数据；`locked` 与 `already-applied` 严格区分（SC-007）。
2. **Given** 存在疑似 stale lock，**When** 不带 `--break-lock` 运行 `recover --apply`，**Then** 不自动清理并返回 `locked`；带 `--break-lock` 时旧锁被移入 `attempts/` 隔离目录后重新获取，绝不 unlink（SC-007）。
3. **Given** 求值后、获取锁前状态发生变化，**When** 持锁后重新求值发现动作已不匹配，**Then** 返回 `result=refused`（reason=`action-changed`，exit 1）且无任何副作用（SC-007）。
4. **Given** 两条不同线同时执行 `recover --apply`，**When** 分别落地，**Then** 各自只写含自身 line id 的路径、无共享可变聚合或批量判定；并发读取者观察到原子替换后的完整机读段（临时文件 + `os.replace` + fsync），永不见半写状态（SC-007）。
5. **Given** 同一动作已成功执行，**When** 再次执行或中断后重入，**Then** 返回 `already-applied`、无第二次提交/隔离/计数漂移；恢复记录先写后动并在完成后回填结果，失败时留下可见的 `failed` 记录与失败步骤（SC-003、SC-007）。

---

### User Story 5 - 驱动者生命周期规则、owner reference 与文档接线可定位 (Priority: P2)

驱动者加载技能后能读到可判定的生命周期规则与调用点：U2 派发与首个 U3 监听窗口同一回合启动、确须结束会话前把状态脊写为 `stalled`/`reentry-required`、每个 U3 窗口写 watchbeat、`check-spine` 在 U2 派发前与写 `stalled` 前运行；`state-awareness.md` 作为 owner reference 承载检测、校验与恢复规则；框架源与运行时镜像一致。

**Why this priority**: 规则已以散文分散存在，但缺确定性校验入口与恢复动作文档；文档与镜像不同步会让下游项目收到的行为与本仓不一致。

**Independent Test**: 检查 `SKILL.md` Hard Requirements、`references/state-awareness.md` 与 `docs/reference/skills/sdd-loop-driver.md` 的章节/规则句可定位且指向正确 owner；运行 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 与 `--check` 断言零漂移。

**Acceptance Scenarios**:

1. **Given** 加载 `SKILL.md` 的 Hard Requirements，**When** 查找生命周期与恢复规则，**Then** 同回合派发/监听、结束会话前写 `stalled`/`reentry-required`、watchbeat 写入义务、`check-spine` 调用点与 `recover` 默认 dry-run/`--apply` 纪律逐条可见并指向 owner reference（SC-008）。
2. **Given** 阅读 `references/state-awareness.md`，**When** 查找八类形态、`check-spine` 与恢复章节，**Then** 两类新形态、校验规则、封闭动作集、锁/隔离/上送件/状态脊恢复记录字段均已成文且与引擎行为一致（SC-008）。
3. **Given** `docs/reference/skills/sdd-loop-driver.md`，**When** 查找入口与调用形态，**Then** `check-spine` / `recover` 不再是「结构化拒绝」而是实际能力描述，并指向 owner reference；`watch-model.md` 仍是 watch 判定唯一 owner 且未被写入恢复规则（SC-008）。
4. **Given** 框架源已修改，**When** 运行 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 与 `--check`，**Then** 触达对子源与镜像字节一致、零漂移，镜像由生成器产出而非手改（SC-008）。

---

### User Story 6 - 既有 065a 语义、watcher/Registry 与范围边界不回归 (Priority: P2)

升级后，既有 065a 快照/探针/派生映射、watcher 判定、四件套与 Registry 兼容、阶段命令流程与确认门保持原样；新增能力仅以增量层出现；委托原文逐字承载、范围闭合、无第二套机制或新依赖。

**Why this priority**: 恢复能力若以改变既有判定语义或引入新运行时为代价，风险大于收益；委托保真与范围闭合是交付可审计的前提。

**Independent Test**: 运行既有 loop-state 单测/契约测试、watcher `--self-test`、驱动技能契约测试与镜像检查；对 `**Input**` 做逐字符比对；审计变更集与依赖清单。

**Acceptance Scenarios**:

1. **Given** 升级后的工作树，**When** 运行既有 065a 快照/探针/派生映射测试与 `watch-target.sh --self-test`，**Then** 既有六类形态、`loop_state`、动作建议与 watcher 判定/退出码零差异（SC-009）。
2. **Given** 经唯一入口 `scripts/bash/run-tests.sh` 运行的守卫套件，**When** 执行新增 unit/contract/integration 测试与变异演练，**Then** 新行为全部通过；移除「无 watcher 检测」「旧信号隔离」「salvage 门」任一行为至少一条具名测试转红；相对冻结基线全量套件零新增失败；既有拒绝钉值测试已随实现更新并披露（SC-009）。
3. **Given** 派发简报 §1.1 的两条委托原文，**When** 比对 `**Input**` 载荷（定义见 FR-001：`**Input**` 与 `**Input (follow-up, same commission, verbatim)**` 两条 `**Input**` 字段行的文本），**Then** 两条原文均以逐字符子串命中（含中文标点与路径原样，无改写/摘要/翻译）（SC-010）。
4. **Given** 本次交付变更集，**When** 审计范围与依赖，**Then** 无第二套状态感知/恢复机制、无守护进程/外部服务/新运行时依赖；无自动 push/merge/kill/删证据/删 worktree；`schema_version=1` 兼容仅追加字段；变更限于框架源、运行时镜像、owner 文档/引用、测试与规格产物（SC-010）。

---

### Edge Cases

- **heartbeat-stalled 与 timeout 的关系**：pid 存在且心跳超过 watcher 最大年龄、但无退出记录 → 只报 `heartbeat-stalled` 警告并保持 `RUNNING`；阶段 deadline 仍是唯一超时判据，不得据心跳停跳判 `STALLED`/`TIMEOUT`。
- **lifecycle-spine-violation 的排除条件**：pid 存活、心跳新鲜或 watchbeat 新鲜任一存在时，不报该形态；状态脊 `running` 且记录的 `last_verdict` 为终态（`DONE`/`FAILED`/`DEAD` 等）时视为矛盾，同样报该形态。
- **多形态并存**：同一次快照可同时报 `heartbeat-stalled` + `unwatched` 或 `lifecycle-spine-violation` + `stale-signal`；全部列出，动作按固定优先级从完整清单裁决，不以一条掩盖另一条——`lifecycle-spine-violation` 落 `stop` 的判定在 `watch` 条件之后、DONE/`verify` 之前；`heartbeat-stalled` 不改写 065a 阶梯。
- **check-spine 的 legacy 脊与 snapshot 的分工**：缺 fence 的 legacy 脊在 `check-spine` 中按 `machine-segment-missing` 拒绝（exit 1），而 `snapshot` 仍按 `schema=legacy` 降级求值；两者都不得改写状态脊。
- **check-spine 的 `--out` 边界**：`--out` 目标先 `realpath` 再与 state dir / repo 比较，落在其内一律 exit 2 且不留文件；其他路径原子写入。
- **状态脊字段严格性**：fence 内非 `spine_` 键、裸 `state:`、重复键、空值、非法枚举、非法整数/epoch、非法证据列表各生成可区分的违规码；未知 `spine_*` 键保留并被读取方忽略。
- **salvage 声称一致性**：`spine_salvage: accepted` 必须同时有非空 `spine_salvage_evidence` 与 `spine_salvage_at`；未声称（`spine_salvage` 缺席或为 `none`）时 `spine_salvage_evidence` 与 `spine_salvage_at` 两个键 MUST 缺席（不得为 `none`，也不得有残留证据字段）（FR-002）。
- **salvage 门边界**：产物齐备但无末行哨兵、日志最后非空行是 `ANOMALY:` 时不得 salvage；「裁决动作」按含 `--salvage --evidence <locatable>` 旗标重分类后的动作读：显式 salvage 索赔把无末行哨兵场景的 pre-flag `retry` 升级为 `resume` 流程（`spine_salvage: accepted` 先写脊后提交），未升级为 `resume` 的其它动作带 `--salvage` 为参数错误（exit 2）；证据引用至少一个可定位路径，不可定位拒绝（exit 1）。
- **resume 的脏工作树**：只按显式路径暂存阶段归属文件；非本阶段脏文件保持原状，绝不 `git add -A`；存在未合并条目（`git ls-files -u`）或未解决冲突时拒绝整次动作、不部分提交。
- **resume 的无变更**：没有未提交阶段产物且无冲突时，只写恢复记录并交回 U4，不创建空提交；重复执行返回 `already-applied`。
- **implement 特例**：implement 阶段的代码/测试路径未被恢复程序自动提交；其 `resume` 仅适用于工作已提交、仅缺状态推进；仍有未提交代码/测试路径时动作改写为 `retry`。
- **retry 隔离边界**：隔离目录命名使用下一空闲序号（`<attempt>-<run-id>-<epoch>`），既有目录不覆盖；无 `run=` 信封且无法证明归属的载体按可疑隔离；已不存在的载体不是错误；部分移动失败不回滚已移动文件但报告 `failed` 且不递增 attempt。
- **stop 的进程与上送件**：`stop` 绝不发送信号、删除证据或移除 worktree；上送件每事件一份永不覆盖；state dir 内已有同名上送件时用唯一名；活进程 `TIMEOUT` 的 `stop` 需最终 `--once` 快照与用户显式决定，引擎以 `requires_explicit_decision=true` 表达而非自行决定。
- **watch 刷新**：`watch --apply` 只刷新 watchbeat 标记（`event=watch-return`），不写状态脊、不递增 attempt、不提交；同 run/stage 的新鲜标记已存在时不重写并返回 `already-applied`；dry-run 只报告计划。
- **verify / none**：`verify` 即使带 `--apply` 也不写任何状态；`loop_state=DONE` 是完成候选而非「已通过独立校验」；`none` 仅用于 `not-dispatched`，不写、不加锁、不提交；两者带 `--apply` 均返回 `result=already-applied`、`applied=false` 且零写。
- **锁竞争与陈旧锁**：第二个写者按 `--lock-wait`（缺省 2.0 秒）有界等待后返回 `locked`（exit 1）并附 holder 元数据；stale lock 永不自动清理；只有显式 `--break-lock` 才把旧锁移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（唯一目录）隔离后重试、绝不 unlink 旧锁，正常结束只释放自身持有的锁；`locked` 不得被 `already-applied` 掩盖。
- **两线并发**：恢复只写含自身 line id 的路径，无 manifest / 批量判定 / 共享可变聚合；两线恢复互不覆盖、互不加锁对方；并发读不观察到半写机读段。
- **恢复写状态脊**：临时文件 + `os.replace` + fsync；fence 外散文逐字节保留；只替换 fence 内容或（缺 fence 时）按契约追加机读段并带 `spine_schema: v1`；恢复记录先写后动、完成回填结果，失败留下 `failed` 记录与失败步骤。
- **无真实 run 身份**：缺失或占位 `run_id` 时恢复拒绝落盘/拒绝写入状态脊（不把占位身份写进脊或复活），如实上送拒绝原因——dry-run 与 `--apply` 均 `result=refused`（exit 1）。
- **不可解析/缺失证据**：缺失产物保持 `missing`、未知信号保持 `unknown`；任何无法判定的分支以 `stop` + 原因上送，绝不猜测 `resume`。
- **065a 快照回归**：`--probe` 两形状、`not-dispatched`、legacy 脊、probe 互斥 exit 2、`schema_version=1` 信封与退出码阶梯保持；新增字段只追加，旧读取方可忽略未知字段。
- **CLI 选项契约**：新增恢复旗标（`--apply` / `--salvage` / `--evidence` / `--window` / `--lock-wait` / `--break-lock`）进入声明选项词表并由 `--help` 可见；`-h`/`--help` 零副作用、`--version` 单行身份、未声明选项（含 `--` 之后）非零退出；恢复专用旗标仅对 `--action recover` 合法，不适用于所选 action 的旗标为用法错误（exit 2）——`--window` 仅 `watch`（缺省取解析后的 watcher `window` 阈值，未知时 `watch --apply` 拒绝写入）、`--salvage`/`--evidence` 仅 `resume`（`--evidence` 只随 `--salvage`）、`--lock-wait` 缺省 2.0 秒、`--break-lock` 仅随 `--apply` 有义。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与范围

- **FR-001**: 本规格的 `**Input**` 载荷（定义：以 `**Input**` 起始的两条 `**Input**` 字段行——`**Input**` 行与 `**Input (follow-up, same commission, verbatim)**` 行——的原文，含标签前缀与引号） MUST 逐字承载派发简报 §1.1 的两条委托原文（第一行「和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.」与 follow-up 确认选择句，含中文标点与路径原样，不增删改、不翻译、不概括）；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV）。**可复算判据**：`**Input**` 载荷（上述两条 `**Input**` 字段行的文本）包含两条原文的逐字符子串（SC-010）。

#### 065b — 中断生命周期与 `check-spine`（只读校验，沿 065 B 区与 SP 契约）

- **FR-002**: 引擎 MUST 实现 [[STR-001]] 的只读状态脊校验器并消费 065 契约 SP-01…SP-16 的机读段规则：机读段以独立 fence [[STR-006]] 与 `<!-- loop-state:end -->` 界定且恰有一对；段内每行为 `key: value`、键唯一且以 `spine_` 开头；裸 `state:` 键与任何非 `spine_` 键均为违规；要求 [[STR-007]]；`spine_state` 取自封闭集 `running / retrying / stalled / reentry-required / done`，`spine_stage` 若在须属八个已知阶段；`spine_attempt` 为非负整数，`spine_stage_started_at` / `spine_stage_deadline_epoch` 若在为正 epoch，`spine_last_verdict` 若在属 watcher 判定集，`spine_evidence` 为至少一个非空指针的逗号列表；逐状态必填字段：`running` 需 `spine_pid_path` / `spine_status_path` / `spine_log_path` / `spine_heartbeat_path` / `spine_stage_deadline_epoch`，`retrying` 需 `spine_retry_reason` 与正数 `spine_attempt`，`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`，`reentry-required` 需 `spine_stage` / `spine_attempt` / `spine_last_verdict` / `spine_evidence`，`done` 需 `spine_stage` / `spine_attempt` / `spine_last_verdict`；salvage 一致性：`spine_salvage=accepted` 必须同时有非空 `spine_salvage_evidence` 与 `spine_salvage_at`，未声称（缺席或 `none`）时两者必须缺席；状态/判定一致性：`done` ⇒ `spine_last_verdict=DONE`，`retrying`/`stalled` 的存在判定不得为 `DONE`，`running` 只能缺席或为 `RUNNING`，`reentry-required` 接受任意已记录判定；未知 `spine_*` 键保留并被读取方忽略。**可复算判据**：合法段与逐条违规夹具在 `check-spine` 下得到 0 违规与逐条可区分违规（SC-001）。

- **FR-003**: [[STR-001]] 的 CLI 与退出码契约 MUST 满足 065 契约 SP-17…SP-22 并补齐 ah 089 的安全对齐项：通过 exit 0，违规 exit 1 且输出机器可读 `violations[]`（每条含 `code` / `field` / `detail`），必需输入（spine 路径）不可读 exit 2；缺 fence 报 `machine-segment-missing`、`spine_schema` 非 `v1` 报 `schema-unsupported`；`check-spine` 只读（不写状态脊/不修文件/不杀进程/不加锁），唯一写路径是显式 `--out` 且目标落在 state dir 或 repo 工作树内一律 exit 2 并拒绝落盘；快照侧对 legacy 脊保持 `schema=legacy` 降级求值且不自动迁移；当提供可读 `--repo` 且机读段携带 `spine_branch` / `spine_stage_base_commit` 时，分支与检出分支不符、基线不可解析或非 HEAD 祖先 MUST 报违规（ah 089 身份校验对齐；内部辅助命名归 plan）。输出信封复用 `schema_version=1` 形状：`action="check-spine"`、`applied=false`、`result=pass|failed`、`steps=[]`、`reason=valid|spine-invalid`、`violations[]`（`code` / `field` / `detail`）、`spine_path`；`violations[].code` 拼写沿用 ah 089 校验器既有词表（不改名，每类违规独立可区分；完整码表归 plan 契约与 owner reference）。**可复算判据**：退出码矩阵与 `violations[]` 形态断言成立（SC-001）。

- **FR-004**: 快照 MUST 检测 [[STR-002]] 形态并消费 065 契约 SN-31：pid 记录存在、心跳年龄超过 watcher 拥有的最大年龄（owner：`skills/external/sdd-loop-driver/scripts/watch-target.sh`，本规格不复述数值）且无退出记录时，输出该形态条目（带 pid/heartbeat 证据指针与一句事实描述），`loop_state` 保持 `RUNNING`，MUST NOT 据心跳停跳判 `STALLED` 或 `TIMEOUT`；阶段 deadline 仍是唯一超时判据。**可复算判据**：夹具触发该形态且 `loop_state=RUNNING`，逆样本（心跳新鲜/无 pid 记录/有退出记录）不触发（SC-002）。

- **FR-005**: 快照 MUST 检测 [[STR-003]] 形态并消费 065 契约 SN-34：状态脊 `spine_state=running` 但无存活进程、无新鲜心跳、无新鲜 watchbeat 且无终态证据（或记录的终态 `last_verdict` 与 `running` 矛盾）时，输出该形态条目并建议写 `stalled` 或 `reentry-required`，不得伪造完成；动作裁决 MUST 把该形态视为证据缺口并落到 `stop`（reason 指生命周期脊违规），而存活进程的 `heartbeat-stalled` 警告仍可落 `watch`；既有 065a 动作阶梯对其余状态与产物的判定保持不变，多形态并存时全部列出并按固定优先级裁决——`lifecycle-spine-violation` 的 `stop` 判定插入在 `watch` 判定行之后、DONE/`verify` 行之前（不覆盖 `watch` 条件），`heartbeat-stalled` 不改写 065a 动作阶梯（存活进程仍可 `watch`）。**可复算判据**：夹具触发该形态且动作为 `stop`，存活心跳停跳夹具仍为 `watch`（SC-002）。

- **FR-006**: 驱动者生命周期与 watchbeat 写入义务 MUST 写入 `skills/external/sdd-loop-driver/SKILL.md` 的 Hard Requirements 与相关 references（只按指针引用 owner，不复述表格）：(a) U2 派发与首个 U3 监听窗口必须在同一驱动回合启动，只派发不监听属生命周期违规；(b) 驱动者确须结束会话前必须把状态脊写为 `stalled` 或 `reentry-required`（含阶段、已试次数、最近判定与证据指针）并显式上报，静默退出不是合法输出；(c) 驱动者在每个 U3 窗口开始写 watchbeat 标记（`event=watch-window`）、窗口返回刷新（`event=watch-return`），该标记只证驱动者存在、不参与完成/存活判定；(d) `check-spine` 在每次 U2 派发前与写 `stalled` 前运行，非零结果阻断该动作并记录到状态脊。**可复算判据**：三条规则与调用点在 SKILL.md 可定位并指向 `state-awareness.md`（SC-008）。

#### 065c — `recover` 恢复程序（沿 065 C 区与 RC/LS/SP 契约）

- **FR-007**: 引擎 MUST 以 [[STR-004]] 动作承载恢复程序并消费 065 契约 LS-14…LS-19、RC-01…RC-05：复用快照的封闭动作裁决（`none / watch / verify / resume / retry / stop` 中恰好一个），输出 `schema_version=1` 信封（至少含 `action`、`applied`、`result`（`dry-run|applied|already-applied|locked|refused|failed`）、`steps[]`、`reason`，增量字段仅追加）；默认 dry-run——未显式 `--apply` 时零写、零提交、零移动、零加锁，只输出相同判定与将执行步骤；仅接受 `--apply`、`--salvage`、`--evidence <ref>`（可重复）、`--window`、`--lock-wait`、`--break-lock` 这组恢复专用旗标，不适用于所选动作的旗标为参数错误（exit 2）；`--salvage` 仅当含该旗标重分类后的裁决动作为 `resume` 且至少携带一个 `--evidence` 引用时合法：显式 `--salvage --evidence <ref>` 把阶段产物齐备但无末行哨兵场景的 pre-flag `retry` 升级重分类为 `resume` 流程（先写 `spine_salvage: accepted` 再提交），未升级为 `resume` 的其它动作带 `--salvage` exit 2；不可定位引用拒绝 exit 1；缺失真实 `run_id` 或仅有占位身份时拒绝落盘、不把占位身份写入状态脊（ah 090 对齐）；退出码梯度：0 = 求值/应用成功（含 `already-applied` 与 `action=stop`），1 = 拒绝/校验失败/锁竞争/应用失败，2 = 参数错误或必需输入不可读。恢复专用旗标仅对 `--action recover` 合法：`--window` 仅用于 `watch --apply`（写入 watchbeat 的 `window` 值；缺省取解析后的 watcher `window` 阈值，不内置第二常量，阈值未知时 `watch --apply` 以 `result=refused` / `reason=window-unknown` 拒绝写入）、`--lock-wait` 缺省 2.0 秒（非负）、`--break-lock` 仅随 `--apply` 有义、`--evidence` 仅随 `--salvage` 合法；`verify` / `none` 带 `--apply` 返回 `result=already-applied`、`applied=false` 且零写；缺失/占位 `run_id` 对 dry-run 与 `--apply` 均以 `result=refused`（exit 1）拒绝且不写脊。**可复算判据**：动作集合、信封字段、dry-run 零写、旗标合法性与退出码矩阵逐项断言（SC-003）。

- **FR-008**: `resume` 动作 MUST 消费 065 契约 RC-11…RC-18：绝不重派阶段、启动子代理或生成产物内容；`--salvage --evidence` 重分类进入的路径同属本 `resume` 流程并先写 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交（FR-009）；只允许 (a) 按显式路径提交该阶段归属且已存在但未提交的文件（绝不 `git add -A`；路径落在 Stage Artifact Map 之外、存在未合并条目 `git ls-files -u` 或未解决冲突时整次拒绝、不部分提交）、(b) 写恢复记录、(c) 交回驱动者进入 U4；提交消息采用 `docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)`；无未提交阶段产物且无冲突时只写恢复记录并交回 U4、不创建空提交；implement 阶段的代码/测试路径永远不被自动提交——仅当代码/测试工作已提交、只缺状态推进时允许 `resume`，仍有未提交代码/测试路径时动作改写为 `retry`；同一 run/attempt 成功 resume 后重复执行返回 `already-applied` 且不再产生提交。**可复算判据**：只提交阶段归属路径、拒绝场景无部分提交、implement 特例与重复执行断言成立（SC-004）。

- **FR-009**: salvage 门 MUST 消费 065 契约 RC-15…RC-16 与 LS-19：阶段产物齐备但无末行完成哨兵时，未记录有效 salvage（状态脊同时具备 `spine_salvage: accepted`、非空 `spine_salvage_evidence`、非空 `spine_salvage_at`）则动作 MUST 为 `retry`（reason=`salvage-not-recorded`）；以 `--salvage --evidence <ref>` 显式记录时——该旗标把无末行哨兵场景的 pre-flag `retry` 重分类为 `resume` 流程——至少一个证据引用可定位（相对 spec_dir / repo 或绝对路径），`--apply` 先写 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交；未重分类为 `resume` 的其它动作带 `--salvage` exit 2（与 FR-007 同一读法）；证据引用不可定位拒绝（exit 1）；该有界例外 MUST 在 U4 结论与收尾汇总中显式可见，不得静默放行；日志最后非空行为 `ANOMALY:` 时不满足 salvage 前提。**可复算判据**：未记录 salvage → `retry`，记录后 → `resume` 且先写脊后提交，不可定位拒绝（SC-004）。

- **FR-010**: [[STR-004]] 的 `retry` 动作 MUST 消费 065 契约 RC-19…RC-24：先隔离旧信号再允许下一次派发——把本线本阶段旧的 `status` / `pid` / `heartbeat` / `hook` / `watchbeat` 载体逐一原子移动到 `<state-dir>/`[[STR-005]]`<attempt>-<run-id>-<epoch>/` 隔离目录（使用下一空闲序号，既有尝试目录永不覆盖）；绝不删除、覆盖或就地清空任何证据；无 `run=` 信封且无法证明归属的载体按可疑隔离（`legacy-stale`），已不存在的载体不是错误；只有全部计划移动成功后才写 `spine_state: retrying`、递增 `spine_attempt` 并记录 `spine_retry_reason` 与证据指针；部分移动失败返回 `result=failed`（exit 1）并列出 `moved[]` / `remaining[]` 且不递增 attempt；`retry` 从不自行派发（下一派发仍归驱动者 U2），成功后下一次派发看到干净信号面；重复执行返回 `already-applied` 且不再递增。隔离目录 `<attempt>-<run-id>-<epoch>` 的 `<attempt>` 为递增前的当前 attempt（缺失按 0）、`<epoch>` 为隔离时刻 UTC epoch，目录名冲突以唯一后缀顺延、绝不覆盖既有目录。**可复算判据**：隔离目录/删除数 0/部分失败/重复执行断言成立（SC-005）。

- **FR-011**: [[STR-004]] 的 `stop` 动作 MUST 消费 065 契约 RC-25…RC-31：`--apply` 先写状态脊 `spine_state: stalled`（含 `spine_stall_reason`、证据指针与恢复记录）再生成一份上送件（每停线事件一份、唯一命名永不覆盖）；上送件 MUST 含四要素（发现了什么 / 为何吃重 / 已产生的中间产物逐项可定位 / 2–3 个可选处置）与 watcher 快照字段（`verdict` / `pid` / `heartbeat` / `rc` / `reason` / `grace_expired`），并记录 `process_action=none`；上送件路径写入 `spine_handoff_path`；`stop` MUST NOT 杀进程、删除证据或日志、移除 worktree 或 push；活进程 `TIMEOUT` 只有在最终 `--once` 快照与用户显式决定之后才允许停线，引擎记录 `requires_explicit_decision=true` 而不是替人决定；`action=stop` 是成功求值（exit 0），上送件写失败为 `result=failed`（exit 1）且失败可见；重复 `stop` 在脊已 `stalled` 且上送件存在时返回 `already-applied`，上送件缺失时重建而不谎报已应用。上送件命名为 `handoff-<line>-<epoch>.md`（同名冲突以唯一后缀顺延、永不覆盖）。**可复算判据**：四要素、`process_action=none`、无信号无删除、显式决定标志、重复行为断言成立（SC-006）。

- **FR-012**: `watch` / `verify` / `none` 动作 MUST 消费 065 契约 RC-06…RC-10 与 SP-28：`watch --apply` 只刷新 watchbeat 标记为 `event=watch-return`（不写状态脊、不递增 attempt、不提交、不写恢复记录），同 run/stage 的新鲜标记已存在时不重写并返回 `already-applied`，dry-run 只报告计划刷新；`verify` 即使带 `--apply` 也零写入并只把控制权交回 U4，`loop_state=DONE` 必须表述为完成候选而非「已通过独立校验」；`none` 仅用于 `not-dispatched`，不写、不加锁、不提交；带 `--apply` 时 `none`/`verify` 仍不产生任何写。**可复算判据**：三类动作的零写/只刷新标记/`already-applied` 断言成立（SC-003）。

- **FR-013**: 状态脊写入与恢复记录 MUST 消费 065 契约 SP-04/SP-22：恢复对状态脊的写入 MUST 采用临时文件 + `os.replace` + fsync，使并发读取者永不观察到半写机读段；fence 外的散文 MUST 逐字节保留，引擎只替换 fence 内容（缺 fence 时按契约追加带 [[STR-007]] 的机读段，不猜测缺失字段）；未知 `spine_*` 键保留并被读取方忽略；恢复记录键 MUST 使用 `spine_` 前缀（至少 [[STR-008]] / `spine_recovery_result` / `spine_recovery_at` / `spine_recovery_run_id` / `spine_recovery_attempt` / `spine_recovery_reason`，以及可选的 `spine_handoff_path`），MUST NOT 使用裸 `state:` 键影响 `line-registry.py` 的既有读取。`spine_recovery_result` 取值封闭集 `pending / applied / failed`（先写 `pending`，完成后回填 `applied`，失败留 `failed` 与失败步骤），`spine_recovery_at` 为 ISO-8601 UTC。**可复算判据**：半写不可观察、散文不变、恢复键齐全且校验器接受（SC-007、SC-001）。

- **FR-014**: 恢复应用的执行顺序、失败可见性与幂等重入 MUST 消费 065 契约 RC-32…RC-38：dry-run 零写、零提交、零移动、零加锁、零计数变化且输出与求值相同的动作 `steps[]`；对 `resume` / `retry` / `stop` 的 `--apply` 必须先写恢复记录再执行副作用、完成后回填结果，失败时留下可见的 `failed` 记录与失败步骤；所有恢复动作 MUST 幂等且可重入——重复执行返回 `already-applied` 且不产生第二次提交、第二次隔离或计数漂移，中断后重入只从状态脊与文件系统现状继续、不依赖会话记忆；恢复 MUST NOT 伪造证据——缺失保持 `missing`、未知保持 `unknown`，无法判定的分支落 `stop` 并带原因上送，绝不猜测 `resume`。**可复算判据**：dry-run/先写后动/失败记录/重复执行/缺失证据断言成立（SC-003、SC-007）。

- **FR-015**: 同线并发恢复锁与多线隔离 MUST 消费 065 契约 LS-16…LS-18、RC-34…RC-36、SP-22：每次 [[STR-004]] 的 `--apply` 在求值与应用前获取同线原子锁 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL`，携带 holder `pid` / `start` / `run_id` / `at` / `action` / `stage`）；第二个写者等待有界 `--lock-wait` 秒后返回 `result=locked`（exit 1）并附 holder 元数据，`locked` 与 `already-applied` 严格区分；疑似 stale lock MUST NOT 自动清理，只有显式 `--break-lock` 才把旧锁移入 [[STR-005]] 隔离目录后重新获取，绝不 unlink 旧锁；持锁后 MUST 重新求值，动作不再匹配时以 `result=refused`（reason=`action-changed`，exit 1）拒绝且无副作用；dry-run 从不加锁；两条线并发恢复互不写对方路径、无 manifest / 批量判定 / 共享可变聚合，每线每阶段每尝试的恢复记录独立可定位。`--lock-wait` 缺省 2.0 秒（非负数）；`--break-lock` 把旧锁移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（唯一目录名）后重新获取、绝不 unlink 旧锁；正常结束只释放自身持有的锁。**可复算判据**：锁竞争/陈旧锁/`--break-lock`/`action-changed`/两线独立/读一致性断言成立（SC-007）。

#### 兼容、双身份、文档、测试与边界

- **FR-016**: 既有语义与接口 MUST 保持兼容并消费 065 契约 NR-01…NR-08、LS-08…LS-13：065a 的 `snapshot` / `--probe` / derived 映射 / Stage Artifact Map / `schema_version=1` 信封 / 退出码阶梯保持原样，新增字段只允许追加（旧读取方可忽略未知字段）；`watch-target.sh` 的判定状态机、信号优先级、退出码 10–16 与 `--self-test` 用例保持不变；四件套与 `line-registry.py` 的既有 action/字段兼容；阶段命令内部流程、三段骨架、哨兵字面量、确认门与 fast-fail 纪律不变；`REFUSAL_OWNER` 的 `recover` / `check-spine` 拒绝路径被实现替代，钉住拒绝行为的既有测试（`test_not_implemented_action_refusal_envelope`）允许且必须更新为新行为并披露，其它既有断言 MUST NOT 削弱。**可复算判据**：既有 065a/watcher/Registry/驱动契约测试相对基线零回归，拒绝钉值测试更新已披露（SC-009）。

- **FR-017**: 双身份与文档落点 MUST 消费 065 契约 NR-09…NR-14：全部行为与文档修正先落框架源 `skills/external/sdd-loop-driver/`；`.specify/skills/sdd-loop-driver/` 由既有 `scripts/python/sync-mirrors.py` 再生成（不得手改）且触达对子 `--check` 零漂移；文档 MUST 更新：`skills/external/sdd-loop-driver/SKILL.md`（Hard Requirements 的生命周期/watchbeat/`check-spine`/`recover` 与 References）、owner reference `skills/external/sdd-loop-driver/references/state-awareness.md`（两类形态、`check-spine` 章节、恢复动作/锁/隔离/上送件/状态脊恢复记录字段）、`docs/reference/skills/sdd-loop-driver.md`（入口、动作面、与 watcher/Registry 的关系）；`references/stage-prompts.md` 仅允许必要的调用点/写入点指针增补（`retry_limit` 与阶段超时缺省仍归其所有），`references/watch-model.md` 仍是 watch 判定唯一 owner 且 MUST NOT 写入恢复规则；文档取值 MUST 与代码一致。**可复算判据**：镜像零漂移、文档章节/规则句可定位、无手改镜像（SC-008）。

- **FR-018**: 测试与变异演练 MUST 消费 065 契约 NR-15…NR-21：经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）运行确定性、无网络测试，至少覆盖合法/非法状态脊矩阵（缺 fence、schema 不支持、重复键、裸 `state:`、非 `spine_` 键、空值、非法枚举、逐状态缺字段、salvage 一致性、状态/判定矛盾、身份不符）、`heartbeat-stalled`、`lifecycle-spine-violation` 与动作裁决、dry-run 零写、`resume` 提交范围/拒绝/salvage、`retry` 隔离/部分失败/幂等、`stop` 上送件/无信号/活进程显式决定、`watch` 刷新、`verify`/`none` 零写、锁竞争/`--break-lock`/`action-changed`、缺失/未知证据与 065a 快照回归；变异演练 MUST 记录：移除「无 watcher 检测」「旧信号隔离」「salvage 门」任一行为时至少一条具名测试转红（只在通过路径运行的绿为失败演练）；全部新检查有逆样本；全量套件相对冻结基线零新增失败。**可复算判据**：守卫红/绿与变异演练记录逐项成立、失败名基线差为空（SC-009）。

- **FR-019**: OSOT 归属 MUST 保持单一定义点：`skills/external/sdd-loop-driver/references/state-awareness.md` 是新行为（两类形态检测表、`check-spine` 规则、恢复动作/锁/隔离/上送件/恢复记录字段）的唯一 owner reference，并与引擎行为由契约测试钉住一致；derived `loop_state` 映射表的 owner 仍是 065a requirements 的对应条目（本文件只按指针抵达，不复述表）；watcher 判定与阈值 owner 仍是 `watch-target.sh` 与 `references/watch-model.md`；状态脊写入时点与重试上限/阶段超时缺省 owner 仍是 `references/stage-prompts.md`；`SKILL.md` 与其它 references 只按路径/章节引用，不复述判定表、阈值或字段枚举。**可复算判据**：规则定义点计数为 1、指针可解析、契约测试钉住文档与代码一致（SC-008）。

- **FR-020**: 边界与非目标 MUST 闭合（消费 065 契约 NR-05…NR-08、FR 契约 E 区）：MUST NOT 新增第二套状态感知/恢复机制、第二个引擎或第二份状态存储；MUST NOT 引入常驻服务/daemon、外部服务、模型调用、网络依赖或新运行时依赖（Python 标准库与既有 git CLI 为限）；MUST NOT 自动 push、自动合并、删除分支或改写远端历史；MUST NOT 自动 kill 进程、删除日志/信号/worktree、自动清理 stale lock 或静默修复证据缺口（清理只能显式、隔离只能移动）；MUST NOT 改写既有 spec 目录或 Feature 历史记录；requirements 阶段不改变 Feature 归属/注册行（绑定由 clarify 裁定）；本阶段为文档型阶段，测试预算记录 `status=not-run-docs-only`。**可复算判据**：变更集与结构化搜索读数无新增机制/服务/依赖、无自动破坏性动作（SC-010）。

### 显式排除项（Out of Scope）

- **不引入第二套状态感知/恢复机制**：不新增第二个引擎、独立存储或新 `/speckit.*` 命令；能力扩展落在既有 `loop-state.py` 与 `state-awareness.md`（FR-020）。
- **不改判定语义与阈值**：不改 `watch-target.sh` 判定状态机、信号优先级、退出码 10–16、`--self-test` 用例与阈值缺省值；不改 065a derived 映射、Stage Artifact Map 与 065a 信封字段语义（FR-016、FR-019）。
- **不改 Registry / 四件套 / 阶段命令**：不改 `line-registry.py` action 与字段、四件套信封兼容、阶段命令内部流程、哨兵字面量、确认门与 fast-fail 纪律（FR-016）。
- **不自动破坏性动作**：不自动 push/merge/删分支/改远端历史、不 kill 进程、不删日志/信号/worktree、不自动清 stale lock（FR-011、FR-015、FR-020）。
- **不伪造证据**：缺失保持 `missing`、未知保持 `unknown`；无正向证据不得声称完成；salvage 外不放松「完成需正证据」（FR-009、FR-014）。
- **不自动提交代码内容**：`resume` 不生成产物内容、不重派子代理，implement 代码/测试路径永不自动提交（FR-008）。
- **不批量改写既有 spec**：不重写 065 / 065a 既有规格目录与历史记录；Feature 绑定/注册行变更不在 requirements 阶段发生（A-03）。
- **requirements 阶段不跑测试**：本阶段为文档型阶段，E3 记录 `status=not-run-docs-only`（A-14）。

### Key Entities

- **State Spine Machine Segment（状态脊机读段）**：fence `<!-- loop-state:begin -->` … `<!-- loop-state:end -->` 内 `spine_` 前缀 `key: value` 行，承载状态、阶段、attempt、判定、salvage 与恢复记录（FR-002、FR-013）。
- **Violation（校验违规）**：`code` + `field` + `detail` 三元组，每条规则失败一条，`check-spine` 机器可读输出（FR-003）。
- **Interruption Finding（中断条目）**：封闭八类形态之一 + `detail` + `evidence[]`；本特性新增 `heartbeat-stalled` 与 `lifecycle-spine-violation` 两类检测（FR-004、FR-005）。
- **Lifecycle Rules（驱动者生命周期规则）**：同回合派发+监听、结束会话前落 `stalled`/`reentry-required`、watchbeat 写入义务、`check-spine` 调用点（FR-006）。
- **Check-Spine Envelope（校验信封）**：`schema_version=1` 形状：`action=check-spine`、`applied=false`、`result=pass|failed`、`steps=[]`、`reason=valid|spine-invalid`、`violations[]`（`code`/`field`/`detail`）、`spine_path`，只读（FR-003）。
- **Recovery Decision（恢复裁决）**：由 `loop_state`、产物完整性、中断形态与已试次数确定性映射出的唯一动作（`none/watch/verify/resume/retry/stop`）（FR-007）。
- **Recovery Record（恢复记录）**：状态脊内 `spine_recovery_*` 机读字段（动作/结果/时间/run/attempt/原因 + 可选上送件路径，`spine_recovery_result ∈ pending|applied|failed`），先写后动、幂等（FR-013、FR-014）。
- **Isolation Directory（隔离目录）**：`<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`，归档而非删除的旧载体移动目标（FR-010、FR-015）。
- **Recovery Lock（恢复锁）**：`<state-dir>/recover-<line>.lock`，同线原子互斥，携带 holder 元数据，陈旧锁不自动清理（FR-015）。
- **Stop Handoff（停线上送件）**：四要素 + watcher 快照字段 + `process_action=none` 的独立报告文件（命名 `handoff-<line>-<epoch>.md`，冲突唯一后缀），路径记入 `spine_handoff_path`（FR-011）。
- **Watchbeat Marker（驱动者监听标记，既有）**：`watchbeat-<line>-<stage>` 单行原子覆盖文件；只证驱动者存在，不参与完成/存活判定；本特性由驱动者写入并由 `recover watch` 在 `--apply` 下刷新（FR-006、FR-012）。
- **State Spine / Stage Artifact Map / Watcher Verdict / Line Registry（既有）**：状态脊与产物映射/阈值/判定/登记册的既有语义与 owner 不变，本特性只扩展状态脊机读段写入与只读消费（FR-016、FR-019）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1.1 的两条委托原文即本线 canonical；`**Input**` 逐字承载（FR-001），原文及其语言为权威，FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 切片范围与语义来源**：本线（133）范围 = Feature 065 的剩余 065b（中断生命周期 + `check-spine`）与 065c（`recover` 恢复程序）；065a 已交付的 `snapshot` / `--probe` / `--self-test` 为既定基座，本规格不重定义、不回归其行为。语义来源优先消费父 065 requirements B/C 区与五份契约（LS/RC/SP/SN/NR）；ai-harness 089/090 与 `ah-sdd-loop-driver/scripts/loop-state.py` 只作只读移植/适配证据（非运行时依赖）。两者差异按 065 契约优先对齐；ah 089/090 的安全增强（`check-spine` 的分支/基线身份校验、`recover` 的无真实 run 身份拒绝、implement 未提交代码改写为 `retry`）作为与契约兼容的增量纳入 FR-003 / FR-007 / FR-008，若 plan 发现冲突 MUST 以 065 契约为准并记录。
- **A-03 固定身份与候选绑定（clarify 2026-12-18 已裁定）**：Feature ID `133`、slug `loop-state-recovery`、spec 目录 `.specify/specs/133-loop-state-recovery` 为派发固定身份；requirements 阶段只记录候选事实与先例（121→013 演化规格、065a→065 切片），不创建/修改 `.specify/features.md` 行或 `.specify/features/133-*.md` 详情。clarify Mode A 按 reuse-first 门复扫后裁定：**绑定既有 Feature `065`（`Planned`）作为其剩余切片（065b/065c）演化规格，不新建 Feature 133 行/详情**；Feature 065 终态由 `.specify/features.md` 065 行 Status 列承接（clarify 不迁移状态），绑定义务落 065 详情 Related Specifications 与索引行 Last Updated（见 § Related Feature）。
- **A-04 唯一承载与外部证据边界**：能力扩展落在既有 `skills/external/sdd-loop-driver/scripts/loop-state.py` 与 `references/state-awareness.md`（及其它既有引用文档的必要指针）；不新增第二套状态感知/恢复机制；外部 ai-harness 规格与脚本只读，不改、不引用为运行时路径。
- **A-05 数值与映射 owner 不复述**：watch 阈值/退出码归 `watch-target.sh` / `watch-model.md`；`retry_limit` 与阶段超时缺省归 `references/stage-prompts.md` § Stall Handling；derived `loop_state` 映射表归 065a requirements 的对应条目；本规格不复述具体数值或表格内容，只按指针消费。
- **A-06 `check-spine` 细节归属**：校验器只读，退出码 0/1/2，违规以 `violations[]`（`code`/`field`/`detail`）逐条返回；缺 fence 名为 `machine-segment-missing`、schema 非 v1 名为 `schema-unsupported`（SP-18 已钉）；legacy 脊在 `check-spine` 被拒绝而在 `snapshot` 降级求值，两者都不改写脊。**clarify 已裁定（2026-12-18）**：其余违规码拼写沿用 ah 089 校验器既有词表（不改名，每类违规独立可区分）；信封复用 `schema_version=1` 形状（见 FR-003）；内部辅助命名归 plan，完整码表由 plan 契约与 owner reference 成文。
- **A-07 两类形态与动作阶梯**：`heartbeat-stalled` 是警告型形态，保持 `RUNNING`、不转 `STALLED`/`TIMEOUT`；`lifecycle-spine-violation` 是证据缺口形态，动作落 `stop`；存活进程的 `heartbeat-stalled` 仍落 `watch`；多形态并存全部列出、按固定优先级裁决；既有 065a 动作候选规则不被改写。**clarify 已裁定（2026-12-18）**：`heartbeat-stalled` 阈值取快照已解析的 `heartbeat_max_age`（显式参数 → `watch-target.sh --help` Defaults → unknown，不内置第二常量）；动作阶梯把 `lifecycle-spine-violation ⇒ stop` 插入在 `watch` 判定行之后、DONE/`verify` 行之前；多形态按 I1–I8 固定序全部列出、一次按完整清单裁决。
- **A-08 `recover` 信封与旗标**：输出复用 `schema_version=1` 信封（`action` / `applied` / `result` / `steps[]` / `reason`，增量字段只追加）；`result` 封闭集 `dry-run|applied|already-applied|locked|refused|failed`；恢复专用旗标仅 `--apply` / `--salvage` / `--evidence`（可重复）/ `--window` / `--lock-wait` / `--break-lock`；不适用于所选 action 或值非法的旗标 exit 2；dry-run 默认零写；`verify`/`none` 即使 `--apply` 也零写；`watch --apply` 只刷新 watchbeat。**clarify 已裁定（2026-12-18）**：`action` 承载裁决出的恢复动作（`none|watch|verify|resume|retry|stop`）；恢复专用旗标只对 `--action recover` 合法，`--window` 只用于 `watch --apply`（缺省取解析后的 watcher `window` 阈值，未知时 `watch --apply` 以 `result=refused` / `reason=window-unknown` 拒绝写入）、`--lock-wait` 缺省 2.0 秒、`--break-lock` 只随 `--apply` 有义、`--evidence` 只随 `--salvage` 合法；`verify`/`none` 带 `--apply` 返回 `result=already-applied`/`applied=false`；缺失/占位 run 身份对 dry-run 与 `--apply` 均 `result=refused`（exit 1）。
- **A-09 `resume` / salvage 语义**：按显式路径提交阶段归属文件、拒绝冲突/未合并/非本阶段路径且不部分提交；commit message 采用 RC-13 形态；无未提交文件不建空提交；implement 代码/测试路径永不自动提交；缺失哨兵时须显式 `--salvage --evidence <可定位引用>`（把 pre-flag `retry` 重分类为 `resume` 流程）且先写 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交；无有效 salvage 则 `retry`；salvage 例外在 U4 与收尾汇总可见。
- **A-10 `retry` / `stop` 语义**：隔离目录为 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`（下一空闲序号、归档不删除、原子移动、全部成功后才递增 attempt 与写 `retrying`，部分失败 `failed` + `moved[]` / `remaining[]`）；`stop` 写 `stalled` 脊 + 唯一上送件（四要素 + watcher 快照字段 + `process_action=none`）、`spine_handoff_path` 记录路径，绝不 kill/删证据/删 worktree/push，活进程 TIMEOUT 停线须最终 `--once` 与显式决定（`requires_explicit_decision=true`）。**clarify 已裁定（2026-12-18）**：`<attempt>` 为递增前当前 attempt（缺失按 0）、`<epoch>` 为隔离时刻 UTC epoch、目录名冲突以唯一后缀顺延不覆盖；上送件命名 `handoff-<line>-<epoch>.md`（冲突唯一后缀）。
- **A-11 锁与并发**：锁路径 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL`，holder 元数据 `pid`/`start`/`run_id`/`at`/`action`/`stage`）；第二写者有界等待后 `locked`（exit 1）；stale 锁不自动清理，仅 `--break-lock` 移入 `attempts/`；持锁后重新求值，动作漂移以 `refused`（`action-changed`）拒绝；两线独立、记录一文一件、状态脊写入临时文件 + `os.replace` + fsync，散文逐字节保留。**clarify 已裁定（2026-12-18）**：`--lock-wait` 缺省 2.0 秒；`--break-lock` 移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（唯一目录）而不 unlink 旧锁；正常结束只释放自身持有的锁。
- **A-12 既有钉值与选项词表**：`tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope` 钉住拒绝行为（`reason=not-implemented-in-065a`、`owner=065b/065c`、exit 1）；实现替代拒绝路径时 MUST 把该测试更新为新行为并披露，其它既有断言不得削弱；新增旗标必须进入 `script-interface:86` 生成块的 `_SIG_DECLARED` / 帮助词表并满足 Script Interface Contract（`-h`/`--help` 零副作用、`--version` 单行身份、未声明选项含 `--` 之后非零退出）。**clarify 已裁定（2026-12-18）**：实现落地时把 `test_not_implemented_action_refusal_envelope` 更新为已实现行为断言（`check-spine`/`recover` 不再返回拒绝信封）并在实现提交与收尾披露，其它既有断言不削弱；新旗标（`--apply`/`--salvage`/`--evidence`/`--window`/`--lock-wait`/`--break-lock`）进入 `_SIG_DECLARED` / `--help`，未声明选项（含 `--` 之后）非零退出。
- **A-13 双身份与文档**：全部编辑先落框架源；`.specify/skills/sdd-loop-driver/` 经 `scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` 再生成、`--check` 零漂移，禁止手改镜像；`watch-model.md` 不动恢复规则；`stage-prompts.md` 仅允许最小指针/写入点增补；文档取值与代码一致。
- **A-14 测试预算与证据**：requirements 阶段为文档型阶段，E3 记录 `status=not-run-docs-only`（六字段）；实现/评审阶段测试经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）运行，定向集按 `targeted-set-v1`（stage_base 为 feature base 或阶段基线）；变异演练与失败名基线差记录在 `verification.md`；不虚构未测量读数。
- **A-15 流程纪律**：不 push；不提交不还原既有脏文件；只提交本特性产物（审后收尾件由主会话统一提交）；临时物落受制裁根 `<worktree>/.specify/.tmp/` 并先被 `.gitignore` 覆盖；按固定身份纪律不运行 `scripts/bash/create-new-requirements.sh`（branch 与 spec dir 已预建，就地填写模板）；本阶段只推进 requirements，不越阶段。
- **A-16 零新增依赖**：仅 Python 3.8+ 标准库与既有 git CLI；无网络、无模型 API、无常驻服务；`--out` 之外不写项目源码或产物内容。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 pytest 运行器（新守卫收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-18）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增 unit/contract/integration 守卫经唯一入口运行，全量失败名相对基线零新增（SC-009） | FR-018 | EP-003 |
| RS-002 | Git CLI（resume 提交范围与 check-spine 身份校验） | signed-contract | Git 上游；本环境实测可用 | `git --version` 实测 `2.43.5`（2026-12-18）；零新增依赖 | `scripts/bash/common.sh` | resume 只提交阶段归属路径/拒绝冲突、身份校验在 fixture 中确定性复算（SC-001、SC-004） | FR-003, FR-008 | EP-002 |
| RS-003 | `watch-target.sh` 判定与阈值 owner（只读消费） | signed-contract | Feature 058 既有脚本（本特性零改动） | skill 内 `scripts/watch-target.sh` 在位（实测 2026-12-18） | `skills/external/sdd-loop-driver/scripts/watch-target.sh` | watcher `--self-test` 全绿、判定/退出码/阈值零差异；heartbeat-stalled 阈值取自 watcher 发现（SC-002、SC-009） | FR-004, FR-016 | EP-006 |
| RS-004 | `loop-state.py` 引擎扩展（`check-spine` + 两类形态 + `recover`） | in-scope | 本特性 | 不适用（仓内脚本交付） | — | check-spine 合法/非法矩阵、两类形态、动作阶梯与恢复动作夹具逐项成立（SC-001…SC-007） | FR-002, FR-003, FR-004, FR-005, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014 | EP-001 |
| RS-005 | 状态脊机读段原子写入 / 同线锁 / 隔离目录 / 上送件 | in-scope | 本特性 | 不适用（仓内状态目录内交付） | — | 锁竞争/`--break-lock`/隔离不删除/上送件四要素/无半写断言成立（SC-005、SC-006、SC-007） | FR-010, FR-011, FR-013, FR-015 | EP-001 |
| RS-006 | 镜像同步（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-18） | `scripts/python/sync-mirrors.py` | `--check` 对触达对子零漂移；镜像由生成器产出（SC-008） | FR-017 | EP-004 |
| RS-007 | 确定性测试套件与变异演练载体（unit/contract/integration） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 守卫红/绿与三项变异演练各转红至少一条具名测试、无绿跑演练（SC-009） | FR-018 | EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（`**Input**` 逐字文本义务）、FR-006（驱动者生命周期与 watchbeat 文档义务）、FR-019（OSOT 归属与文档边界）、FR-020（范围与非目标约束）不消费新的运行时能力；其验收分别由 SC-010、SC-008、SC-009 承载。任何后续把这些 FR 之一接到新运行时能力上的变更，MUST 同时补一行 RS 并补 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 既有 `loop-state.py`（065a）引擎、状态脊解析与动作裁决是实现 065b/065c 的承载 | § 现状锚点（3262 行引擎与既有契约/单测在位；2026-12-18 实测） | verified | — |
| EP-002 | Git CLI 可提供提交、索引与身份查询，支撑 resume 提交集合与 check-spine 身份校验 | § 现状锚点（`git --version` 2.43.5；2026-12-18 实测） | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | runner 在位（实测 2026-12-18）；新测试模块收集与失败名基线待 plan/implement 实测 | unverified | — |
| EP-004 | `sync-mirrors.py` 的镜像对子覆盖 `skills/external/sdd-loop-driver/` 源与 `.specify/skills/sdd-loop-driver/` 投影，并可 `--check`/`--write` | § 现状锚点（当前镜像 `cmp` 字节一致；2026-12-18 实测） | verified | — |
| EP-005 | 既有 loop-state 测试模块在位且允许扩展（含更新拒绝钉值测试） | § 现状锚点（unit 58 个测试 / contract 21 个测试；2026-12-18 实测） | verified | — |
| EP-006 | `watch-target.sh` 与 `watch-model.md` 在位且仍是阈值/判定唯一 owner | § 现状锚点（脚本与参考文档在位；2026-12-18 实测） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 的 `065` 与约束 owner `058`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: `check-spine` 校验契约可判定：合法 `spine_schema: v1` 机读段 → exit 0、`result=pass`、`violations=[]`；缺 fence、schema 非 v1、重复键、裸 `state:` 键、非 `spine_` 键、空值、非法枚举、逐状态缺必填字段、salvage 声称不一致、状态/判定矛盾、身份不符各自产出可区分违规（exit 1，`violations[]` 含 `code`/`field`/`detail`）；不可读输入 exit 2；legacy 脊在 snapshot 降级求值而在 check-spine 被拒绝；`--out` 落在 state dir/repo 内被拒（承载：FR-002、FR-003、FR-013；判据：合法/非法夹具矩阵的退出码与 violations 逐项断言；证据指针：契约/单元测试输出） **Path**: final
- **SC-002**: 两类剩余中断形态与动作裁决可判定：`heartbeat-stalled` 夹具触发且 `loop_state` 保持 `RUNNING`（不转 `STALLED`/`TIMEOUT`）；`lifecycle-spine-violation` 夹具触发且建议写 `stalled`/`reentry-required`；前者存活时动作仍可 `watch`、后者动作落 `stop`；既有六类形态、派生状态与动作候选规则零回归；八类词表封闭（承载：FR-004、FR-005；判据：两类形态正/逆样本与动作裁决断言；证据指针：单元/契约测试输出与 065a 回归对比读数） **Path**: final
- **SC-003**: dry-run/`--apply` 与零写动作契约可判定：`recover` 无 `--apply` 时写入/提交/移动/加锁次数均为 0 且输出同判定 + `steps[]`；`resume`/`retry`/`stop` 的 `--apply` 产生文档化副作用；`verify`/`none` 即使 `--apply` 也零写；`watch --apply` 只刷新 watchbeat（`event=watch-return`），新鲜标记已存在时 `already-applied`；重复执行返回 `already-applied` 且无第二次提交/隔离/计数漂移（承载：FR-007、FR-012、FR-014；判据：各动作 dry-run 与 apply 的文件系统/提交/计数快照断言；证据指针：单元/集成测试输出） **Path**: final
- **SC-004**: `resume` / salvage 契约可判定：只提交阶段归属的已存在未提交路径（显式路径，提交消息含中断来源）；非本阶段路径、未合并条目或未解决冲突整次拒绝且无部分提交；implement 代码/测试路径永不自动提交（未提交时改写 `retry`）；无未提交产物不建空提交；缺失哨兵且无有效 salvage → `retry`；`--salvage --evidence <可定位>` 时（把 pre-flag `retry` 重分类为 `resume` 流程）先写 `spine_salvage: accepted` / evidence / at 再提交；证据不可定位拒绝；重复 resume 无第二次提交（承载：FR-008、FR-009；判据：临时 git 仓库夹具的提交路径集合、拒绝与脊字段断言；证据指针：集成/契约测试输出） **Path**: final
- **SC-005**: `retry` 隔离契约可判定：旧 status/pid/heartbeat/hook/watchbeat 载体原子移入 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`；删除数为 0、既有尝试目录不被覆盖；attempt 递增与 `spine_state: retrying` 仅在全部移动成功后写入；部分移动失败返回 `failed`（exit 1）并列出 `moved[]`/`remaining[]` 且不递增；隔离后下一次派发读取到的旧载体数为 0；重复 retry 返回 `already-applied`（承载：FR-010；判据：夹具目录清单、脊字段与重复执行计数断言；证据指针：单元/集成测试输出） **Path**: final
- **SC-006**: `stop` 上送件与不杀进程契约可判定：上送件四要素与 watcher 快照字段齐全、`process_action=none`、`spine_handoff_path` 指向唯一上送件（每事件一份、不覆盖）；进程终止数为 0、worktree 删除数为 0、push 次数为 0；活进程 `TIMEOUT` 停线带 `requires_explicit_decision=true` 与最终快照要求；重复 stop 返回 `already-applied` 或只重建缺失上送件；`action=stop` 退出码为 0（承载：FR-011；判据：上送件内容断言、进程桩计数、重复执行断言；证据指针：单元/契约测试输出） **Path**: final
- **SC-007**: 锁、并发与先写后动契约可判定：第二写者有界等待后返回 `locked`（exit 1）并附 holder 元数据，`locked` 与 `already-applied` 互斥；stale lock 不被自动清理，仅 `--break-lock` 移入 `attempts/` 后重新获取；持锁后动作漂移返回 `refused`（`action-changed`）；两线并发写互不覆盖、无共享可变聚合；状态脊写入原子（临时文件 + `os.replace` + fsync）且散文逐字节保留；恢复记录先写后动、失败留可见 `failed` 记录（承载：FR-013、FR-014、FR-015；判据：锁竞争/陈旧锁/动作漂移/两线并发/半写观察断言；证据指针：契约/集成测试输出） **Path**: final
- **SC-008**: 文档与双身份一致可判定：`SKILL.md` Hard Requirements 含同回合派发+监听、结束前写 `stalled`/`reentry-required`、watchbeat 写入义务与 `check-spine` 调用点；`references/state-awareness.md` 成文两类形态、`check-spine` 规则与恢复动作/锁/隔离/上送件/恢复记录字段并与代码一致；`docs/reference/skills/sdd-loop-driver.md` 入口/动作面已更新；`sync-mirrors.py --check` 对触达对子零漂移且镜像未手改；`watch-model.md` 不被写入恢复规则；新守护进程/外部依赖数为 0（承载：FR-006、FR-017、FR-019；判据：章节/规则句定位、`--check` 输出、`cmp` 与依赖清单比对；证据指针：镜像检查记录与文档守卫输出） **Path**: supporting
- **SC-009**: 测试、变异演练与不回归可判定：新增单元/契约/集成守卫经唯一入口 `scripts/bash/run-tests.sh` 运行并全部通过；变异演练逐项移除「无 watcher 检测」「旧信号隔离」「salvage 门」时各至少一条具名测试转红（无绿跑演练）；既有 `watch-target.sh --self-test` 与 065a 快照/Registry 兼容测试保持绿色；全量套件相对冻结基线零新增失败；既有拒绝钉值测试已更新为新行为并披露（承载：FR-016、FR-018；判据：守卫输出、红跑记录、失败名基线 `comm -13` 为空；证据指针：测试输出与基线比较读数） **Path**: supporting
- **SC-010**: 委托保真与范围闭合可判定：① `**Input**` 载荷（定义见 FR-001：`**Input**` 与 `**Input (follow-up, same commission, verbatim)**` 两条 `**Input**` 字段行的文本）包含派发简报 §1.1 两条原文的逐字符子串；② 范围闭合为包含性声明（五要件见 `.specify/shared/guidelines/closed-set-claims.md`）：基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = 仓库根相对路径变更集（`git diff --name-only 3ee961a171565325fbab611b25f612746aa9c0ed..HEAD` ∪ `git ls-files --others --exclude-standard`），逐路径归类；允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（框架源 + 运行时镜像 + owner 文档/引用 + 测试 + 规格产物/生命周期载体）∪ 本规格子树证据类（`.specify/specs/133-loop-state-recovery/` 下的 `test-evidence/`、`notes/`、`checklists/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt` 与 `requirements.md`）；允许差异集之外的变更路径数 MUST 为 0（出现任一即失败）；允许差异集之内 MUST 满足结构不变量：结构化搜索无第二套状态感知/恢复机制、无新 daemon/外部依赖，无自动 push/merge/kill/删证据/删 worktree，`schema_version=1` 兼容仅追加字段；③ 推翻/失败条件：任一原文子串比对差非空、变更集出现允许差异集之外的路径、或任一结构化搜索/扫描命中禁止项，则 SC-010 失败；④ 可复算命令：`git diff --name-only 3ee961a171565325fbab611b25f612746aa9c0ed..HEAD` 并入 `git ls-files --others --exclude-standard` 后按 `plan.md` § Expected Artifact Set 与上列证据类逐路径归类（违规数 0）（承载：FR-001、FR-016、FR-020；判据：逐字符比对差为空、变更集全量归类违规数 0、结构化搜索命中 0；证据指针：`test-evidence/verbatim-check.txt`、变更集归类与扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 合法/非法状态脊夹具矩阵与 `check-spine` 退出码/`violations[]` 输出；身份校验与 `--out` 边界读数。
- **SC-002 Source**: `heartbeat-stalled` / `lifecycle-spine-violation` 正逆样本夹具的 `interruptions[]`、`loop_state`、`recovery_action`；与 065a 既有六类形态夹具的对照输出。
- **SC-003 / SC-004 Source**: 临时 git 仓库与模拟状态目录夹具的 dry-run/`--apply` 文件系统、提交集合、脊字段与重复执行快照。
- **SC-005 Source**: 隔离目录清单与删除数计数、脊 attempt/state 字段、部分移动失败注入与重复执行读数。
- **SC-006 Source**: 上送件文本四要素/watcher 字段解析、进程桩计数、脊 `spine_handoff_path` 与重复执行读数。
- **SC-007 Source**: 锁文件元数据、并发写者结果、陈旧锁/`--break-lock` 目录读数、动作漂移拒绝、半写观察与状态脊散文 diff。
- **SC-008 Source**: `sync-mirrors.py --check` 输出、`cmp`/投影校验、`SKILL.md`/`state-awareness.md`/docs 页面章节检索输出。
- **SC-009 Source**: 唯一入口 `scripts/bash/run-tests.sh` 的守卫输出、变异演练红跑记录、冻结失败名基线 `comm -13` 读数。
- **SC-010 Source**: 派发简报 §1.1 与 `**Input**` 载荷（`**Input**` 与 `**Input (follow-up, same commission, verbatim)**` 两条字段行）的逐字符比对命令输出（`test-evidence/verbatim-check.txt`）、相对 feature base `3ee961a171565325fbab611b25f612746aa9c0ed` 的变更集清单（`git diff --name-only 3ee961a171565325fbab611b25f612746aa9c0ed..HEAD` ∪ `git ls-files --others --exclude-standard`）按 `plan.md` § Expected Artifact Set 与规格子树证据类的归类读数、结构化搜索与依赖清单读数。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | "check-spine" | FR-002, FR-003 |
| `STR-002` | "heartbeat-stalled" | FR-004 |
| `STR-003` | "lifecycle-spine-violation" | FR-005 |
| `STR-004` | "recover" | FR-007, FR-010, FR-011, FR-015 |
| `STR-005` | "attempts/" | FR-010, FR-015 |
| `STR-006` | "<!-- loop-state:begin -->" | FR-002 |
| `STR-007` | "spine_schema: v1" | FR-002, FR-013 |
| `STR-008` | "spine_recovery_action" | FR-013 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析。

## Open Questions

- **Q-01** Feature 绑定与载体：本规格保留独立 133 行（新建 Feature 133 并登记详情），还是按先例绑定为 Feature 065 的演化规格/剩余切片（不新建 Feature 行），以及 Feature 065 终态承接的载体与时机？ **Disposition**: `resolved` — 2026-12-18 clarify：绑定既有 Feature 065（`Planned`）为剩余切片（065b/065c）演化规格，不新建 Feature 133 行/详情；Feature 065 终态由 `.specify/features.md` 065 行 Status 列承接（clarify 保持 `Planned`），交付/验收记录落 065 详情；见 § Related Feature 与 § Clarifications Session 2026-12-18。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（数据结构、模块布局、契约文件、任务拆分）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：驱动者（根 super agent，执行 U0–U6 与生命周期规则，FR-006）；恢复执行者/操作者（运行 `recover` 并作显式决定，FR-007、FR-011）；一次性 CLI 引擎 `loop-state.py`（快照/校验/恢复，FR-002、FR-007）；watcher `watch-target.sh`（只读判定/阈值 owner，FR-004、FR-016）；Line Registry（只读证据，FR-016）；本地 git 工作树（阶段产物提交与身份校验，FR-003、FR-008）。
- **组件与边界**：快照求值器（既定 065a，FR-016）+ 中断检测器（新增两类形态，FR-004、FR-005）+ 只读 `check-spine` 校验器（FR-002、FR-003）+ 恢复执行器（dry-run 默认 / `--apply`，FR-007…FR-012）+ 状态脊机读段写入器（原子替换，FR-013）+ 同线锁（FR-015）+ 隔离目录/上送件写出（FR-010、FR-011）+ watchbeat 标记（驱动者写、恢复 `watch` 刷新，FR-006、FR-012）。读边界：状态脊、四件套、watchbeat、产物、git 证据、probe；写边界：仅状态脊机读段、状态目录内尝试隔离目录/锁/上送件、`recover watch` 的 watchbeat 标记、显式 `--out`、以及 `resume` 的本地阶段产物提交（FR-007、FR-013、FR-015、FR-020）。
- **数据流（requirement-level）**：证据 → 快照（`loop_state` / `interruptions[]` / `recovery_action`）→ `recover` 求值（dry-run 输出动作与步骤）或 `--apply`（取锁 → 持锁重估 → 动作漂移拒绝 → 先写恢复记录 → 执行副作用 → 回填结果）→ 交回驱动者 U4 或下一派发；`check-spine` 在 U2 派发前与写 `stalled` 前独立运行并阻断违规（FR-003、FR-006、FR-014、FR-015）。
- **约束（Constraints）**：Python 3.8+ 标准库与既有 git CLI，无网络/daemon/新依赖（FR-020、A-16）；不自动 push/merge/kill/删证据/删 worktree（FR-011、FR-020）；与 065a `schema_version=1` 信封及派生/产物映射兼容并只追加字段（FR-016）；框架源与运行时镜像双身份一致（FR-017）；数值阈值与映射表按既有 owner 指针消费、不复述（FR-019、A-05）。

## Clarifications

<!--
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->

### Session 2026-12-18

- Q: Feature 绑定与终态承接：本规格新建 Feature 133 行/详情，还是按先例绑定为既有 Feature 065 的演化/剩余切片规格？ → A: 绑定既有 Feature 065（`Planned`）作为其剩余切片（065b/065c）演化规格，不新建 Feature 133 行/详情（reuse-first：Feature 065 已拥有本范围 umbrella 与 5 份契约且详情记录剩余能力 remain Planned；先例 `121-stateful-skills`→013、`065a-state-awareness`→065）；Feature 065 终态只由 `.specify/features.md` 065 行 Status 列承接（clarify 保持 `Planned`），绑定义务落 065 详情 Related Specifications / Latest Review 与索引行 Last Updated。
- Q: `check-spine` 的违规码拼写、信封 schema、legacy 脊分工与 `--out` 边界如何钉死？ → A: 违规码沿用 ah 089 校验器既有词表拼写不改名（`machine-segment-missing` / `schema-unsupported` 已钉，其余每类违规一条独立可区分 code；完整码表归 plan 契约与 owner reference）；信封复用 `schema_version=1` 形状：`action="check-spine"`、`applied=false`、`result=pass|failed`、`steps=[]`、`reason=valid|spine-invalid`、`violations[]`（`code`/`field`/`detail`）、`spine_path`；`check-spine` 对 legacy 脊（缺 fence）exit 1 报 `machine-segment-missing`，`snapshot` 仍 `schema=legacy` 降级求值，两者都不改写脊；`--out` 与 snapshot 同一 realpath 边界（落在 state dir/repo → exit 2 且不留文件），其余原子写入；exit 0=pass、1=违规、2=不可读必需输入/用法错误。
- Q: 两类剩余中断形态的判定、阈值来源与动作阶梯插入位置如何固定？ → A: `heartbeat-stalled` 阈值取快照已解析的 `heartbeat_max_age`（显式参数 → `watch-target.sh --help` Defaults → unknown，不内置第二常量），仅警告、`loop_state` 保持 `RUNNING`、不转 `STALLED`/`TIMEOUT`；`lifecycle-spine-violation` 为 `spine_state=running` 且无存活进程/新鲜心跳/新鲜 watchbeat/终态证据（或 `last_verdict` 与 `running` 矛盾）；动作阶梯在 `watch` 判定行之后、DONE/`verify` 行之前插入 `lifecycle-spine-violation ⇒ stop`（reason=`lifecycle-spine-violation`），`heartbeat-stalled` 不改写 065a 阶梯（存活进程仍 `watch`）；多形态并存按 I1–I8 固定序全部列出、一次按完整清单裁决。
- Q: `recover` 的信封/结果封闭集、恢复专用旗标与零写语义如何钉死？ → A: 信封 `schema_version=1`，`action` 承载裁决出的恢复动作（`none|watch|verify|resume|retry|stop`），含 `applied`、`result`（`dry-run|applied|already-applied|locked|refused|failed`）、`steps[]`、`reason`，增量字段只追加；默认 dry-run 零写/零提交/零移动/零加锁且 `result=dry-run`；`verify`/`none` 即使 `--apply` 也零写并返回 `result=already-applied`、`applied=false`；`watch --apply` 只刷新 watchbeat（`event=watch-return`），新鲜标记已存在返回 `already-applied`；恢复专用旗标仅 `--action recover` 合法：`--window` 仅用于 `watch --apply` 并写入 watchbeat 的 `window`（缺省取解析后的 watcher `window` 阈值，不内置第二常量；阈值未知时 `watch --apply` 以 `result=refused`/`reason=window-unknown` 拒绝写入）、`--salvage` 仅裁决动作 `resume` 且至少一个 `--evidence`（非 resume exit 2；不可定位 exit 1）、`--evidence` 只随 `--salvage` 合法、`--lock-wait` 缺省 2.0 秒（非负数）、`--break-lock` 只随 `--apply` 有义；不适用于所选动作的旗标 exit 2；缺失/占位 `run_id` 对 dry-run 与 `--apply` 均 `result=refused`（exit 1）且不写脊。
- Q: `resume`/`salvage`、`retry`/`stop`、锁与并发、钉值测试/文档边界的执行细节如何裁定？ → A: `resume` 只按显式路径提交阶段归属已存在未提交文件（提交消息 `docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)`），未合并条目/冲突/非本阶段路径整次拒绝且不部分提交；implement 代码/测试路径永不自动提交（未提交则改判 `retry`）；无未提交产物不建空提交；缺哨兵且无有效 salvage → `retry`，`--salvage` 先写 `spine_salvage: accepted` / evidence / at 再提交。`retry` 隔离目录 `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/`：`<attempt>` 为递增前当前 attempt（缺失按 0）、`<epoch>` 为隔离时刻 UTC epoch、冲突用唯一后缀不覆盖，全部移动成功后写 `spine_state: retrying` 与 `attempt+1`，部分失败 `failed` + `moved[]`/`remaining[]` 且不递增；`stop` 写 `stalled` 脊 + 唯一上送件 `handoff-<line>-<epoch>.md`（四要素 + watcher 快照字段 + `process_action=none`，`spine_handoff_path` 指向它），不 kill/删/移 worktree/push，活进程 TIMEOUT 记 `requires_explicit_decision=true`。锁 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL`，holder 元数据 `pid`/`start`/`run_id`/`at`/`action`/`stage`），第二写者 `--lock-wait` 有界等待后 `locked`（exit 1，附 holder）；stale 锁不自动清理，仅 `--break-lock` 把旧锁移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（唯一目录）后重试、绝不 unlink 旧锁；持锁重估动作漂移 `refused`（`action-changed`，exit 1）无副作用；恢复记录先写 `spine_recovery_result=pending` 再动、完成回填 `applied`、失败留 `failed`（封闭集 `pending|applied|failed`），状态脊写入临时文件 + `os.replace` + fsync、散文逐字节保留。实现落地时把 `test_not_implemented_action_refusal_envelope` 更新为已实现行为断言并披露（其它既有断言不削弱）；新旗标进入 `_SIG_DECLARED` 与 `--help`，未声明选项（含 `--` 之后）非零退出；框架源先行、镜像由 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 再生成并 `--check`，`watch-model.md` 不写恢复规则、`stage-prompts.md` 仅最小指针、`SKILL.md`/`state-awareness.md`/`docs/reference/skills/sdd-loop-driver.md` 按 FR-006/FR-017 更新。

**Clarifications addendum（2026-12-18，analyze repair-r1，不重写既有 Q 行）**：FR-007 / FR-009 / US3 场景 3 / Edge Cases 中的「裁决动作」统一读作**含 `--salvage --evidence <locatable>` 旗标重分类后的动作**——无末行哨兵场景下显式 salvage 索赔把 pre-flag `retry` 升级为 `resume` 流程（`spine_salvage: accepted` 先写脊后提交）；对未升级为 `resume` 的其它动作，`--salvage` 仍为参数错误（exit 2）；既有的 Q-04/Q-05 原文保持不变，本条仅固定该唯一读法。
