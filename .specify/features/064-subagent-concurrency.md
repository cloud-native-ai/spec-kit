# Feature Detail: Subagent 并发归属、CLI 能力档案与生命周期解耦（Subagent Concurrency, CLI Profiles, and Lifecycle Decoupling）

**Feature ID**: 064
**Name**: Subagent 并发归属、CLI 能力档案与生命周期解耦
**Description**: 让 subagent 驱动的 SDD 在同一环境多线并行、同一仓库多写线与主/子会话生命周期解耦的条件下，保持线路归属不串台、工作区互不破坏、CLI 行为知识持续沉淀、子代理不随主会话死亡。
**Status**: Implemented
**Created**: 2026-10-20
**Last Updated**: 2026-10-20

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 064（Subagent 并发归属、CLI 能力档案与生命周期解耦）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 064（Subagent 并发归属、CLI 能力档案与生命周期解耦）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

已观测事故的根因不是单线执行能力不足，而是缺少环境级线路归属：一次广泛 `ps` 扫描把另一进程的 `IMPLEMENT-DONE` 当成了当前 SDD 线的进度；同时，同仓多写线共享工作树、Git index、运行时存储、镜像与构建缓存，即使归属正确也会互相破坏。本 Feature 在 Feature 058 的 U0–U6、每线状态脊、通用阶段哨兵与 watcher 判定之上增加四层增量：A 环境级 Line Registry 与 `line_id`/`run_id` 归属信封；B worktree-per-line、Ownership Manifest、运行时/镜像单点集成与确定性队列；C 每个 CLI 一份观测能力档案（064 为权威归属，收编 063 的 provisional 范围）；D 脱离式阶段执行与主会话重接线。它不替换 058/061/063 的任何 owner，也不引入常驻服务、外部依赖或模型 API。

## Latest Review

2026-10-20 `/speckit.requirements` 创建规格（68 FR / 10 SC / 5 user stories / 8 key entities / 4 shared strings），validator 0 error / 0 warning。同日 `/speckit.clarify`（Mode A，无人值守）完成：Related Feature 绑定新建 Feature 064 并登记 registry（Draft）；5 组裁决覆盖 Registry 存储/原子性、消息入口、`foreign`/`unattributed`/`stale-run`、worktree 路径/清理、ownership FIFO 串行化、集成队列 tie-break、运行时/镜像归属、CLI probe+feedback 触发点、reattach lease、orphan/stale/重复启动与远端边界；063 的 CLI-profile 重叠被明确为 064 权威、逐条裁决禁双 owner。裁决后 validator 仍 0 error / 0 warning。

2026-10-20 `/speckit.plan`（无人值守）完成：plan.md（动态 Constitution Check 16/16 Pass）+ research.md（14 节：基线 + R1–R12 + 未决项）+ data-model.md（11 实体 / 59 条 V 规则）+ contracts ×6（98 条款：LR 13 / EN 16 / WI 21 / LC 18 / CLP 17 / NG 13）+ quickstart.md（6 场景 + 5 条已实跑基线）+ feature-ref.md（68/68 FR、10/10 SC 证据计划）+ notes/063-overlap-adjudication.md（14 行逐条裁决）。Tests Mode = ON。同作者检测门触发：两个 fresh-context 只读子代理分域复核（宪法/设计一致性；契约映射/063 裁决），共 25 项发现全部确认并修复，0 项降级、0 项需用户裁定。plan 结构检查 PASS（单一标题、无占位符、16 行宪法表、FR/SC 全覆盖、条款连续）。实测基线：requirements validator 0/0；probe 113 objects；compile 74 units zero drift；技能镜像既有 3 文件漂移、shared/definitions 既有 9 文件漂移；watcher 自测 12 passed / 4 failed（macOS 平台退化）；本机无 pytest（green 基线 Unobserved，implement 补测）。

2026-10-20 `/speckit.checklist`（无人值守）完成：`checklists/concurrency.md` 生成 24 项 FAIL 的 dated record（需求质量检查清单，不阻塞流程）；同日 `/speckit.analyze` 两轮（首轮 0 CRITICAL / 3 HIGH / 25 MEDIUM / 2 LOW；repair-1 关闭 3 HIGH 与 9 MEDIUM；复核 0 CRITICAL / 0 HIGH / 18 MEDIUM / 4 LOW，Gate READY）。修复与延后项记录于 `notes/analyze-repair-1.md`，复核报告为 `/tmp/sdd-064/log-064-subagent-concurrency-analyze-rerun.log`。

2026-10-20 `/speckit.tasks`（无人值守）完成：tasks.md 生成 82 个依赖有序任务（Setup 2 / Foundational 4 / US1 14 / US2 13 / US3 15 / US4 19 / US5 9 / Polish 6；T001–T082 连续）。Tests Mode ON；US1 为 MVP；每故事均含 red-first 证据行、实现、green、镜像同步与 quickstart 证据行；US5 含既有套件基线对比与三项变异演练。覆盖 6 份契约 98 条款（LR/EN/WI/LC/CLP/NG）与 FR-001…FR-068；063 重叠收口由 T063 + `test_clp_17_no_063_duplicate_owner` 守卫；镜像与 compile-embeds 零漂移在 Polish 复核。validate-tasks 0 error / 0 warning；validate-requirements 0 error / 0 warning；无 PLAN-EDIT。生成时实测：pytest 不可用（`No module named pytest`）、`setsid` 缺失（macOS，回退 nohup+disown）、git worktree 可用（2.54.0）、probe 113 objects、compile 74 units zero drift、watcher 12/4 基线不变。

## Key Changes

1. 环境级 Line Registry：每线 `<line_id>.json` + 同线锁 + 原子替换；`line_id`/`run_id` 归属信封以 JSON 旁路承载，不改哨兵最后一行。
2. 消息入口与 foreign 处理：活动线为 `active`/`waiting`；无标识消息只在 >1 条时恰好一次澄清；`foreign`/`stale-run`/`unattributed` 均不得改变当前状态；禁止进程扫描推断。
3. 同仓工作区隔离：worktree-per-line + Ownership Manifest + 归一化重叠检测；重叠按 FIFO/`line_id` tie-break 串行化，后到线 `waiting`；运行时记录由集成者一次归档，镜像/命令副本只在集成过程再生成。
4. 确定性集成队列：`ready_for_merge` 时间 FIFO、`line_id` tie-break，显式拓扑依赖优先；逐线 rebase→完整门→合并→更新该线 Registry（`integration_result`）→归档运行时→移除 worktree（仅 merged）；镜像同步与命令副本再生成在整批条目处置后统一执行一次，失败保留 worktree 与证据。
5. CLI 能力档案：`references/cli/<cli>.md` 八维度 known/unknown；qodercli 初始事实；U2 查阅、U4/U5 比对，只在新事实时经 `feedback-utils.py` 记录一条 `cli-profile:<cli>`；最小 Probe Object 入既有注册表；064 为权威归属，063 provisional 范围逐条裁决。
6. 生命周期解耦：detach 进程组 + 四件套 + Registry + reservation + driver lease；主会话 kill 后新会话凭 Registry/状态脊重接，running/done/dead 三分支零重复派发；orphan/stale/远端不可达显式分层处置。

## Implementation Notes

- 不引入常驻服务、daemon、外部依赖或模型 API；复用既有 shell/Python/stdlib、feedback/probe 引擎、sync-mirrors/regen-command-copies。
- 058 拥有 U0–U6、状态脊、哨兵与 watcher 判定/退出码；064 只加归属信封与生命周期层，不得改变其状态机、退出码或确认门。
- 061 的 `CAPABILITY_MATRIX` 是派发资格唯一 owner；CLI 档案只记录观测行为，冲突时以矩阵为准并产生反馈，不暗改矩阵。
- 063 的 CLI-profile 临时条款（`FR-044`…`FR-049`、`CP-01`…`CP-10`）由 analyze/plan 逐条保留/迁入/去重并记录；禁止双 owner 或静默复制；063 合并时自登记。
- Registry 默认路径可经 `SPECIFY_LINE_REGISTRY_DIR` 覆盖；远端 line 的 Registry 始终在驱动侧，ssh 不可达记为 `stalled`（`remote-unreachable`），不判 dead。
- worktree 清理只在合并成功或用户显式动作后执行，永远不用 `--force` 删除未提交/未合并工作；stale lock/reservation 先验证再破除。

## Future Evolution Suggestions

- 在 qodercli 之外补齐 claude/codex/opencode/hermes 的实测档案，并把新版本行为纳入持续观测。
- 将集成队列与 worktree 生命周期接入多线资源预算（端口/缓存/并发上限）的自动报告。
- 在跨机器拓扑稳定后，评估最小远端 Registry 同步或只读镜像，不引入共享可写 Registry。
- 设计决策 D-01…D-14 与跨特性裁决记录于 `.specify/specs/064-subagent-concurrency/plan.md` § Decisions & Assumptions 与 `notes/063-overlap-adjudication.md`；实现阶段若需变更，按 PLAN-EDIT 程序留痕。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/064-subagent-concurrency.md
- Specification: .specify/specs/064-subagent-concurrency/requirements.md
- Quality Checklist: .specify/specs/064-subagent-concurrency/checklists/requirements.md
- Concurrency Checklist: .specify/specs/064-subagent-concurrency/checklists/concurrency.md
- Implementation Evidence: .specify/specs/064-subagent-concurrency/notes/pre-change-measurements.md, notes/red-first-evidence.md, notes/quickstart-run.md, verification.md
- Plan: .specify/specs/064-subagent-concurrency/plan.md
- Tasks: .specify/specs/064-subagent-concurrency/tasks.md
- Research: .specify/specs/064-subagent-concurrency/research.md
- Data Model: .specify/specs/064-subagent-concurrency/data-model.md
- Contracts: .specify/specs/064-subagent-concurrency/contracts/
- Quickstart: .specify/specs/064-subagent-concurrency/quickstart.md
- Feature Reference: .specify/specs/064-subagent-concurrency/feature-ref.md
- 063 Overlap Adjudication: .specify/specs/064-subagent-concurrency/notes/063-overlap-adjudication.md
- Source brief（dated record）: `/tmp/sdd-064/brief.md`；规格内归档快照 `.specify/specs/064-subagent-concurrency/notes/source-requirement.md`

## Status Tracking

- **Draft**: requirements.md 已通过 validator（0 error / 0 warning）与质量清单 16/16；Related Feature 已绑定并登记（2026-10-20 clarify）。
- **Planned**: plan.md、research.md、data-model.md、contracts/（6 文件 98 条款）、quickstart.md、feature-ref.md、notes/063-overlap-adjudication.md 就绪；Constitution Check 16/16 Pass，无未辩护 Fail；Tests Mode ON；plan 结构检查 PASS（2026-10-20）。tasks.md 已生成（82 任务；T001–T082 连续；Tests Mode ON；validate-tasks 0/0；validate-requirements 0/0；无 PLAN-EDIT）。
- **Implemented**（2026-10-20）: tasks.md 82/82 `[X]`；verification.md 覆盖 SC-001…SC-010（全部 Pass，无 partial）；三项变异演练红→绿；GATE-1…GATE-10 全通过；feature matrix 151 passed；full suite 4077 passed / 69 failed vs baseline 71（0 NEW / 2 fixed）；watcher 自测 18/4（仅既有基线失败）；probe 114 objects；compile-embeds 零漂移；镜像对字节一致。analyze 复核 18 MEDIUM / 4 LOW 全部在 implement 收口（逐项见 verification.md § 7）。
- **Ready for Review**: 延期任务已解决或显式豁免，评审证据产出。
- **Completed**: 人工终验。

### Canonical Status State Machine (single source of truth)

见 `templates/feature-details-template.md` § Canonical Status State Machine——本文件不复制其转换表。

## Related Specifications/Requirements

- Specification: .specify/specs/064-subagent-concurrency/requirements.md
  Quality Checklist: .specify/specs/064-subagent-concurrency/checklists/requirements.md
- Cross-reference: Feature 058 无人值守 SDD 循环驱动机制——U0–U6、状态脊、哨兵与 watcher 判定仍由其拥有；本特性只加归属信封、Registry、工作区隔离、CLI 档案与生命周期解耦。
- Cross-reference: Feature 061 子代理 CLI 配置管理与按派发量化——`CAPABILITY_MATRIX` 是派发资格唯一 owner；本特性的 CLI 档案只记录观测行为并引用矩阵。
- Cross-reference: Feature 063 sdd-loop-efficiency（in-flight，分支 `bcf27c77`）——其 provisional CLI-profile 范围与 064 重叠；064 是权威归属，analyze/plan 逐条裁决保留/迁入/去重，禁止双 owner 或静默复制；063 在本分支未登记，合并时自登记。
