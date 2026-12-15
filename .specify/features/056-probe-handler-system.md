# Feature Detail: Probe-Handler 体系

**Feature ID**: 056  
**Name**: Probe-Handler 体系  
**Description**: 把 probe 泛化为全框架可查询、可修改的一等实体，并新增 Handler 层使一个探测点可挂接 N 个已注册反应。  
**Status**: Implemented
**Created**: 2026-10-13  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 056（Probe-Handler 体系）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 056（Probe-Handler 体系）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Probe 目前只在 feedback 域完成实体化（028 的 Class×Object 注册表，6 Class / 72 Object）；其余探测→反应机制（050 升级探测、运行判定四轴、证据 lane 探测、满意度识别等）硬编码在引擎代码里，无 id、无注册表、无查询面。同时 wrap-up 收尾点已自发演化出五个反应机制（feedback 记录+阈值提示、token 自评、运行判定、docs-sync 评估、wrap-up 反思），以手工嵌入段接线——每加一个机制 = 全框架模板手术（040 实测传播足迹 194 文件）。

本特性建立三层实体模型 Probe Class × Probe Object（既有，扩格为伞形）+ HandlerBinding（订阅+次序+模式）+ Handler（跨单元可复用反应），配共享引擎 `probe-utils.py` 的 `compile-embeds` 编译动作：从注册表渲染每单元单一 AUTO-GENERATED `## Wrap-up` 收尾段，由既有 regen/sync 机制传播。**加一个 wrap-up 反应 = 注册一行 + 重编译**。行为真源文件保持行为规则不动，注册表只接管接线。宿主项目对体系为只读（查询面可用，注册/编译写面仅框架侧）。

## Latest Review

2026-11-22 implementation audit: the Probe umbrella registry, Handler/HandlerBinding validation, four lifecycle binding classes, and `compile-embeds` are delivered. The compiler generates one Wrap-up per unit, preserves handler order, and supports read-only drift checks. The header now matches the Implemented record already present in Status Tracking and the index.

2026-10-13 /speckit.plan 规划完成（Draft → **Planned**）：plan.md（16 项 Constitution Check 全 Pass，经 fresh-context 只读子代理对照落盘产物复核——4 处证据指针缺陷就地修正）；Phase 1 产物 data-model.md（7 实体 + 漂移错误类封闭集 8 项 + MVP 种子 5 Handler / 5 Binding）、contracts/ ×4（probe-registry / handler-registry / compile-embeds / engine-action-sets）、quickstart.md（4 场景，引擎示例 route (b) 免责 + 契约测试预登记）、feature-ref.md（22 FR 全映射）。规划期实测：编译单元集 69（23 命令 + 35 内部技能 + 11 外部技能）；feedback-utils 14 action 分区 5/11（probe 族 3 迁出 + handlers/compile-embeds 2 新增）；SC-007 改前基线 853 非空行具名冻结于 plan.md；门控 total 23 / violations 0、镜像与命令副本改前基线全绿。2026-10-13 /speckit.clarify 澄清会话裁定六项：Q1 收尾段标题 `## Wrap-up`；Q2 绑定本 Feature（新建伞形）；Q3 行为真源冻结条款改写为行为规则维度（接线引用类最小编辑允许）；Q4 调用形式按 kind 固定派生 + `@point:` 字面语法 + lifecycle_point 封闭集；Q5 零生效 handler 单元不输出收尾段；Q6 宿主只读。

## Key Changes

1. `shared/definitions/probe-definitions.md` 扩格为全框架 Probe 真源（伞形）：feedback 6 Class/72 Object 语义不变，050/运行判定/证据引擎探测点以声明性元数据入册，纯代码微探针以纯指针目录收录。
2. 新增 Handler（六字段封闭集：handler_id/kind/action/mode/order/behavior_owner）与 HandlerBinding（selector 订阅，1 probe ⇒ N handler）两个实体。
3. 新建共享引擎 `probe-utils.py`：自 feedback-utils.py 抽出 probe 族动作（probes/map/probe-inject 三 action，validate/reconcile 为 flag），新增 handlers/compile-embeds 动作。
4. 23 命令模板 + 46 技能的手工嵌入收尾段迁移为编译产物，传播走既有 regen/sync 机制，五项语义零回退。
5. 对账守卫扩展：编译产物↔注册表双向零缺漏、engine action 封闭集 import 对账、门控预算 total 23/violations 0 零扰动、order 次序契约测试钉住。
6. 词汇表三新术语（Probe 伞形/Handler/HandlerBinding），Feedback Probe 降为域实例；docs/reference probe 体系文档更新。

## Implementation Notes

- 行为真源（feedback-step.md / docs-step.md / proactive-trigger.md）的行为规则零改动；仅接线引用类字面量随标题迁移更新（Q3 裁定）。
- 编译措辞 MUST 零 BLOCKING_PATTERNS 命中（门控预算整数余量 0：total 23 / cap 23.25）。
- compile → regen → sync 执行次序由契约测试钉住；compile-embeds 带 `--check` 漂移预检 + 原子写（姊妹机制同型）。
- 简单命令排除集（agents/constitution/feature）与技能 runtime-mode gate 由 selector + per-unit 覆盖承载，零生效 handler 单元不输出收尾段（Q5）。
- handler_id 用 `h-` 前缀；probe-utils.py / compile-embeds / ## Wrap-up 三标识符经全仓 grep 核验无占用。
- 二期 binding（situation / phase-boundary / confirm-gate）走同一编译/对账规则（US5，P3）。
- 2026-10-13 tasks via /speckit.tasks（状态保持 Planned，不推进）：`tasks.md` 38 项 / 7 Phase（Setup 2 · US1 7 · US2 8 · US3 9 · US4 4 · US5 5 · Polish 3），[P] 14 / [blockedBy] 28，validate-tasks.py 首轮 exit 0；Tests Mode ON（Principle IV，template-only 门不适用——probe-utils.py 为可执行运行时；迁移/回归例外用于守卫测试行 T018/T022/T025/T027）；MVP = 仅 US1；数字型前提以实跑输出冻结于 tasks.md § Premise Measurements（69 单元 853 行含 naive-ls=26 陷阱注记、feedback-utils 14 动作行原文、门控 23/0、注册表 6/72+0、6 镜像对）；每故事显式验证行（T009/T016/T026/T029/T038）承载变异演练取证义务（notes/red-first-evidence.md）。

## Future Evolution Suggestions

- 宿主项目 handler 注册面（本期裁定只读，Q6）——ext- 单元注册 Handler/Binding 的 schema 与权限约束。
- situation / phase-boundary / confirm-gate 之外的新生命周期点 binding。
- 编译产物消费面的 lint（收尾段内 handler 调用形式与行为真源锚点的实时对账）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/056-probe-handler-system.md

## Status Tracking

- **Draft**: requirements.md 已通过确定性检查器与质量清单（16/16），Related Feature 已绑定。
- **Planned**: plan.md、data-model.md、contracts/、quickstart.md 就绪，Constitution Check 无未辩护 Fail。
- **Implemented**: tasks.md 全闭合 + verification.md 覆盖全部 SC（含诚实 partial）。
- **已抵达 Implemented（2026-10-14, /speckit.implement）**: 38/38 任务 [X]；SC-001..008 全 pass；GATE-1..7 复验绿（3722 tests / 0 failed，comm 对零失败基线为空；SC-007 = 413 ≤ 853；五类变异演练全部指名转红）。证据：引用，as-of 2026-12-15，source: verification.md + notes/red-first-evidence.md + notes/quickstart-run.md。
- **Ready for Review**: 延期任务已解决或显式豁免，评审证据产出。
- **Completed**: 人工终验。

### Canonical Status State Machine (single source of truth)

见 `templates/feature-details-template.md` § Canonical Status State Machine——本文件不复制其转换表。

## Related Specifications/Requirements

- Specification: .specify/specs/056-probe-handler-system/requirements.md
  Quality Checklist: .specify/specs/056-probe-handler-system/checklists/requirements.md
- Cross-reference: Feature 028 Feedback Mechanism——本特性把 028 建立的 Probe Class×Object 注册表扩格为全框架伞形真源，Feedback Probe 降为域实例（FR-019）；probe 族动作自 feedback-utils.py 抽出至共享 probe-utils.py（feedback 引擎保留领域动作）。
- Cross-reference: Feature 050 Proactive Flow Trigger——其 P1–P5 升级探测以声明性元数据入册（FR-002，二期 binding @point:situation）。
- Cross-reference: Feature 036 Dogfooding Practice（Ready for Review）与 Feature 037 Docs Command——wrap-up 点既有反应机制的来源（docs-sync 评估 033/037；wrap-up 反思惯例）。
