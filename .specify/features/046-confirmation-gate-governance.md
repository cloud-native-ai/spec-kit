# Feature Detail: Confirmation Gate Governance

**Feature ID**: 046  
**Name**: Confirmation Gate Governance  
**Description**: 框架级确认门控治理:确立两级分类判据(破坏性/不可撤销动作保留前置确认、可逆动作自动执行 + 事后执行报告),对全框架既有约 55–60 处阻塞确认门控逐一归类治理,并约束未来新增命令/技能不回流非破坏性门控;team 创建/运行/收尾全流程零确认为首要落地场景。  
**Status**: Implemented  
**Created**: 2026-08-18  
**Last Updated**: 2026-08-19

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 046（Confirmation Gate Governance）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 046（Confirmation Gate Governance）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Registered as Draft during `/speckit.clarify` for requirement 044 (2026-08-18), which resolved the binding decision: **new Feature** rather than binding 027 Team Management — team 流程是痛点核心但本需求的治理面(全框架门控分类判据、收尾确认非阻塞化、执行报告契约)横跨 team/goal/tools/skills/agents 多个命令域与共享工作流约定,属框架级横向交互策略,无既有 Feature 覆盖此职责。

痛点:全框架命令/技能中约 55–60 处"阻塞等待用户确认"门控,多数保护的动作本身可逆;team 一次完整使用被打断三次(创建确认、运行确认、收尾确认)。原则:**先按设定执行、执行完允许修改;只有不可撤销、破坏性动作才保留前置确认**。

## Latest Review

实现时点(2026-08-19,`/speckit.implement`):34/34 任务关闭,SC-001..005 全 pass(见 verification.md),GATE-1..5 green;门控 93→22(↓76.3%),reversible 阻塞零残留;交付 = shared/guidelines/confirmation-gates.md 判据真源、scripts/python/scan-confirmation-gates.py 扫描器、3 族结构契约测试(team-flow 22 / sweep 17 / execution-report 9)+ scanner 契约测试 7;全套件 43F 零新增失败(顺带修复 3 个基线 stale pin)。同批重钉 042 旧语义契约 6 处。

规划时点(2026-08-18,`/speckit.plan`):plan.md 落盘,Constitution 13/13 Pass(无 Complexity Tracking)。设计工件:data-model.md(4 实体:Confirmation Gate / Taxonomy / Execution Report / Gate Scan Report)+ 4 契约(confirmation-taxonomy / team-flow / gate-scanner / execution-report)+ quickstart.md(3 走查:team 零确认全流程、扫描前后对比、破坏性门控保留抽查)+ feature-ref.md + baseline-gates.md(治理前基线 ≈55–60 处)。关键决策 D1–D9:判据真源落 shared/guidelines/confirmation-gates.md;治理三分类含 governance_kept 桶(commit 批准、gate.yaml CONFIRM 等凭清单保留);新扫描脚本 scan-confirmation-gates.py(stdlib-only,退出码 2 = 回流违例);continuous 循环保留既有分级门控;反馈提交提示非阻塞化;全部改写只落源侧,经 regen-command-copies.py + sync-mirrors.py 传播。

## Key Changes

1. 确立两级确认分类判据(破坏性/不可撤销 vs 可逆),含保守破坏性动作清单与"存疑从严"规则,沉淀为共享约定约束后续新增/修订流程。
2. team 流程三处门控移除:创建直接落盘、运行直接启动(持续循环类保留既有分级门控)、收尾自动完成(反馈提交提示改为非阻塞一次性提示)。
3. 全框架既有门控逐一归类治理:可逆类移除或转自动执行,破坏性类保留;目标残留门控较基线下降 ≥75%。
4. 执行报告契约:自动执行动作完成后呈现"执行内容、产出工件、修改途径"三要素;琐碎动作并入所属流程收尾报告。
5. 保护清单不动:访谈式交互、宪章不可撤销确认、implement 安全 CONFIRM 判定、git 工作流远程操作门控。

## Implementation Notes

- 治理对象是框架源侧工件(templates/commands/、skills/、shared/),经发布/安装自然传播到客户项目;不做客户侧直接修改。
- 破坏性动作清单至少涵盖:删除文件或数据、移动/归档既有工件、远程推送、覆盖用户既有内容。
- 分类判据的概念基础是框架既有分级确认模型(reconcile-pattern 的"安全自动、破坏性停等"),本 Feature 将其推广为全框架统一约定。
- 事后修改复用既有修订类命令(如 improve-team),不新建通用撤销/回滚基础设施。

## Future Evolution Suggestions

- 门控扫描脚本固化为契约检查,持续防回流(SC-002/SC-005 的度量手段)。
- 观察治理后用户"事后修改"的实际频率,校准自动执行的默认激进度。
- 评估宿主 CLI 权限模式与本框架判据的协同呈现。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/046-confirmation-gate-governance.md
- 交叉引用: 027 Team Management(首要落地场景)、028 Feedback Mechanism(收尾提交提示形态)、031 Glossary Mechanism(收尾术语确认非阻塞化)、041 Goal Registry(goal 写入预览门控)、047 Framework Material Hygiene(清理处置消费两级判据)

## Status Tracking

- **Draft**: 需求 044 已绑定并完成澄清,等待 `/speckit.plan`。
- **Planned**: `/speckit.plan` 产出 plan/data-model/contracts/quickstart 且 Constitution Check 无未豁免 Fail。
- **Implemented**: `/speckit.implement` 关闭全部任务且每个 SC 有验证记录(含门控扫描基线对比)。
- **Ready for Review**: 遗留项解决并产出 review 证据。
- **Completed**: 最终验收。

## Related Specifications/Requirements

- Specification: .specify/specs/044-reduce-confirmation-flows/requirements.md
  Quality Checklist: .specify/specs/044-reduce-confirmation-flows/checklists/requirements.md
