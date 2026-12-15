# Feature Detail: Docs Command

**Feature ID**: 037  
**Name**: Docs Command  
**Description**: Reconcile documentation structure through create-docs and improve-docs with deterministic lifecycle, audit, and link-repair actions.
**Status**: Implemented  
**Created**: 2026-07-28  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 037（Docs Command）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 037（Docs Command）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`/speckit.docs` is a dual-skill orchestration layer: structural actions delegate to `create-docs`, and content actions delegate to `improve-docs`. The current `docs-utils.py` engine provides nine actions across notes lifecycle, validation, audit, link repair, and diagram-obligation checks. The managed target-structure declaration lives at `docs/.speckit/target-structure.md`, with run artifacts under `docs/.speckit/plans/` and `docs/.speckit/audit/`.

## Key Changes

1. Route structure operations to `create-docs` and per-document content operations to `improve-docs`.
2. Manage the target-structure declaration at `docs/.speckit/target-structure.md` and preserve block-external bytes.
3. Provide nine deterministic `docs-utils.py` actions for notes lifecycle, validation, audit, link repair, and diagram obligations.
4. Support `fix-links` move maps with default dry-run, explicit `--apply`, anchor preservation, and unresolved reports.
5. Store run plans and audits under `docs/.speckit/plans/` and `docs/.speckit/audit/`, not `.specify/docs/`.
6. Preserve the dated taxonomy, ADR, notes-exit, and dogfooding history below.

## Latest Review

2026-11-22 implementation audit: the command now delegates structure to `create-docs` and content to `improve-docs`; the engine has nine actions and current run artifacts live under `docs/.speckit/`. Historical `.specify/docs/target-structure.md` statements below are superseded.

2026-09-06 upstream `master` merge reconciliation: upstream independently introduced `048-derive-command` / Feature 049, colliding with this requirement's original 048 directory. To restore globally unique active Requirement IDs, docs-reconcile was renumbered to `049-docs-reconcile`; Feature binding remains 037 and historical Clarifications/feedback retain the original 048 identity as dated records. Merge also advanced the command classification owner to 19 complex / 4 simple and merged both glossary term families. Validation: docs+derive+binding integration suite 334/334 pass; full suite 43 failed / 2495 passed / 1 skipped, zero new failures against docs-reconcile's 47-node baseline (4 baseline failures resolved); mirrors, command copies, and feedback probes validate cleanly.

2026-09-05 `/speckit.implement`(需求 049-docs-reconcile):实现**目标结构驱动三段式编排**——跨运行 `.specify/docs/target-structure.md` 受管块、容忍带后分型动作、create-docs/improve-docs 双技能机械路由、带参调协叠加与顺序内容扇出。实现期用户修订把命令的核心进一步明确为“**写什么 / 放哪里**”:写作计划必须综合目标读者/任务语境/本次输入/仓库证据/写作边界;落位先检索 canonical owner,存在则更新、否则唯一创建;创建/移动后同步人类索引并通过 `/speckit.instructions` 刷新 Agent Documentation Map。

实现证据:引用，as-of 2026-12-15，source: .specify/specs/049-docs-reconcile/verification.md；99/99 目标契约通过;全套 47 failed / 2257 passed / 1 skipped,失败 node ID 与实现前基线 47 项完全一致(0 新增/0 消失);命令 4 副本与 3 对目标镜像一致,全局 mirror scan 保持既有 6 MISS / 0 DIFF(无新增);confirmation gate 保持 23(`governance_kept=10`,`destructive=13`)/0 violations;docs validate 仅保留既有 `type-follows-stage-misclassification.md` 非规范状态 residual。三轮 active Qoder Skill 隔离 dogfood:US1 首次声明+稳定重跑+3 问零写+实态脱节只提议;US2 2/2 动作路由正确且 79/79 未涉文档 hash 不变;US3 五类内容输入齐全、唯一文档/零近重复、README+目录索引+instructions Map 三入口可达、块外字节不变、扇出 21→完成2/待续19。7/7 SC pass;Feature 状态保持 Implemented。

2026-09-02 `/speckit.tasks`(需求 049-docs-reconcile):产出依赖有序 `tasks.md` 共 **35 项**(Setup 2 / Foundational 3 / US1 8 / US2 9 / US3 7 / Polish 6),Tests Mode ON(宪法 IV + VII template-only gate),MVP=US1+US2,10 项有效并行机会;实现期用户修订后 19 FR / 7 SC 均有覆盖矩阵。后续 `/speckit.analyze` 发现并修复 8 项跨产物问题:移除目标声明契约中的 owner 枚举副本、补齐 FR-003/FR-015 的测试/实现/表面验证、把 GATE-2/5/8 改为确定性命令、统一契约修订计数为 6、串行化 verification.md 写入、更新阶段快照、指定 active CLI Skill + disposable worktree 验证机制、区分生产制品与测试证据文件。Feature 状态保持 Implemented;tasks 阶段仅更新演进记录,不回退状态。

2026-09-01 `/speckit.plan`(需求 049-docs-reconcile,第四次 follow-up):产出 plan.md + data-model.md(3 实体)+ contracts ×3(docs-command-orchestration D-1…D-12 / target-structure-declaration T-1…T-10 / action-routing A-1…A-9,共 31 条款)+ quickstart.md(6 场景)+ feature-ref.md;无独立 research.md(内部勘察即可解决,结论内联 Phase 0)。Constitution v1.11.0 检查 **14/14 Pass**,Complexity Tracking N/A。

核心设计决策(均以"零新增面"为取向,守原则 IX):(1) 目标结构声明落 `.specify/docs/target-structure.md` —— 工作区**根级单文件**,与按次产物子目录 `plans/`、`audit/` 天然可区分(满足 FR-002a),形态沿用 `.specify/git-workflow.md` 受管块先例(成对 HTML 注释标记 + 只替换标记之间内容),由 LLM 撰写而非引擎管理,骨架新增为 `templates/docs-target-structure-template.md`(制品模板家族,镜像对已存在);(2) 三段编排全部落在既有 `## Outline` **之内**,不新增顶层小节 → 契约 C-3 六章节枚举**无需修订**;(3) `docs-utils.py` **零改动**(不新增 action,避其契约 C-1 变更);(4) **新增确认门控数 0** —— 声明批准(FR-003)、隐含结构变更回写(FR-010)、目标重设计提议(FR-015)、扇出规模告知与中止(FR-008)全部并入既有 R4 干跑计划这**同一个**已治理门控,是单引擎坍缩纪律在门控维度的同构应用。

强制该取向的实测约束:门控扫描 `total: 23`(`governance_kept: 10` / `destructive: 13`,`violations: 0`)而 SC-002 上限 = baseline 93 × 25% = **23.25** —— 新增任一阻塞门控即越界,本规划以设计规避而非改写 `baseline.json`;必须存活的字面量已逐条实测确认(`stop-and-confirm` KEEP_LIST、`reconcile-pattern.md`、`docs-utils.py`、`single source of truth`、四件产物名、五个作用域名),必须保持缺席的 `R0 需求解析` 与已退役的 `templates/commands/docs.md` 亦已核实。镜像基线:`sync-mirrors.py --check` 当前 **exit 2**,系无关的既有 `git-fleet` 镜像缺失 6 文件(上游 `fe70862e`),本特性触及的四对实测全 `ok`,故门禁定为"所触及镜像对无新增漂移"。已识别的实现批次义务:就地修订 033 契约 C-1/C-4a/C-5/C-7/C-8/C-18、订正 `improve-docs` 把 `.specify/docs/**` 整体称作 "run artifacts" 的措辞、更新 `docs/reference/commands/docs.md`(架构陈述/执行流/产物表第五行/Related)。

Feature 状态**保持 Implemented**,不回退为 Planned:037 已交付能力仍成立,049（合并前 048）为增量演进(同 Feature 041 吸收需求 038-goal-target 时的处理)。

2026-07-28 `/speckit.implement`：37/37 任务完成（零延期，含运行中追加的 T037 保留文件名）。落地：命令模板 + 5 工具副本 + 镜像；docs-utils.py（scan/expire/clean/archive-check/stats/validate/audit，含代码块链接豁免与 reserved-name-misplaced 校验）双镜像；docs-step 注入 14 复杂命令（分类契约 13→14）；宪法 X 修订 v1.7.0 + ADR-0001/0002；dogfooding 激进重组（15 搬迁、README 110→51 行、断链 134→0、符号链接 39/39 完好、regen 零漂移）；SC-001…007 全 pass；回归 84F/877P，全部失败经根因归因为基线既有。状态 Planned → Implemented。

2026-07-28 `/speckit.plan`：plan.md（Constitution Check 11 原则，IV 为 template-only Partial 豁免）+ data-model（7 实体）+ contracts ×3（命令模板结构 C-1…C-11 / docs-utils CLI C-1…C-11 / docs-step 注入 C-1…C-9）+ quickstart（6 场景）+ feature-ref。plan 阶段两条用户修订指示并入 spec：FR-010 大写命名语义、FR-011 文档同步步骤（新 US3，原 US3/4 顺延）。技术要点：新增命令零 CLI 源码改动（generate_commands glob）；测试钉点 test_feedback_command_classification COMPLEX 13→14。状态 Draft → Planned。

## Implementation Notes

- 归档区在 `docs/` 内；当前声明与运行产物分别在 `docs/.speckit/target-structure.md`、`docs/.speckit/plans/`、`docs/.speckit/audit/`。
- 一般项目本地惯例优先；Spec Kit 自身 dogfooding 经用户指示采用激进基调。
- 复用关联：028 Feedback Mechanism、036 Dogfooding Practice、087 Architecture-Diagram-Centric Documentation Space。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/037-docs-command.md
- 交叉引用: 047 Framework Material Hygiene(sanitize 只做 docs 引用存在性等正确性检查,内容编纂收敛移交本命令)

## Status Tracking

- **Draft**: Feature 登记，spec 033 产出并完成澄清。
- **Planned**: plan.md 及设计产物存在且 Constitution Check 无未豁免 Fail。
- **Implemented**: tasks.md 零 `[ ]` 且 verification.md 覆盖全部 SC-NNN 状态。
- **Ready for Review**: 全部 `[~]` 延期项解决或显式豁免，评审证据产出。
- **Completed**: 人工最终验收通过。

状态机权威定义见 `.specify/templates/feature-details-template.md` § Canonical Status State Machine（单一事实源）。

## Related Specifications/Requirements

- Specification: .specify/specs/033-docs-command/requirements.md
  Quality Checklist: .specify/specs/033-docs-command/checklists/requirements.md
- Specification: .specify/specs/049-docs-reconcile/requirements.md（第四次 follow-up：命令层升级为目标结构驱动的三段式调协编排——目标结构声明（落 `.specify/docs/`）+ 差异分解为分型动作 + create-docs/improve-docs 双技能分发；requirements / clarify / plan / tasks / implementation 均已完成；阶段详情与证据以本文件 `## Latest Review` 为准）
  Quality Checklist: .specify/specs/049-docs-reconcile/checklists/requirements.md
