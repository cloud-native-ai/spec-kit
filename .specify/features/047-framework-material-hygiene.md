# Feature Detail: Framework Material Hygiene

**Feature ID**: 047  
**Name**: Framework Material Hygiene(框架资料卫生)  
**Description**: 框架自有资料的系统性卫生治理:`/speckit.sanitize` 对 parked/draft/索引与存储、specs(含归档)、history、镜像目录、兼容性符号链接、docs 树做过期残留与冗余检测(语义声明 vs 仓库证据,程序采集证据)及正确性检查(死引用/索引一致/链接有效性/镜像漂移,纯确定性判定);发现报告持久化携带 pending 状态,提示用户是否修复;确认后按确认门控两级判据清理(删除/归档前置确认、可逆修复自动执行),处置完成更新状态并出具执行报告。不触及用户代码、脚本与测试。  
**Status**: Implemented  
**Created**: 2026-08-20  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 047（Framework Material Hygiene(框架资料卫生)）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 047（Framework Material Hygiene(框架资料卫生)）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Registered as Draft during `/speckit.clarify` for requirement 045 (2026-08-20), which resolved the binding decision: **new Feature** rather than binding 037 Docs Command / 038 Evidence Infrastructure / 025 Todo Command —— 资料卫生是横向能力,治理面横跨 memory/docs/specs/镜像/链接多个域;037 仅覆盖 docs/ 内容收敛,038 是证据采集层(过期证据 todo 只是触发实例而非治理对象),025 管理 TODO 块。遵循 046 先例(框架级横向能力新建 Feature)。

直接动因:一份 2026-08-12 结转的 parked todo 声称五项能力"未落地",而提交记录显示其已于 2026-07-30 全部合入(1a090c72),矛盾直到 2026-08-20 人工分析才被发现——时间性声明材料缺少"合入后复核"机制;死引用、索引漂移、断链符号链接、孤儿镜像同样静默累积。

## Planning Note(2026-08-20,/speckit.plan)

plan.md + data-model.md(5 实体:Finding/Store/Cleanup Plan/Material Root/Execution Report)+ 4 contracts(sanitize-engine / sanitize-findings / sanitize-command-template / sanitize-detection-rules)+ quickstart.md(3 走查)+ feature-ref.md。Constitution 13 项 12 Pass / 1 Partial(IX,Complexity Tracking 豁免:新命令面+引擎+台账均为 FR 必需;复用面 docs-utils 断链、sync-mirrors --check、.specify/archive/ 归档根全复用)。核心设计:stdlib-only 引擎 `sanitize-utils.py`(collect/record/status/apply 四动作,退出码 0/1/2)+ 累积台账 `.specify/memory/sanitize/findings.json`(稳定 ID=sha1(category|target) 合并、pending→resolved/dismissed 状态机、未检出自动收敛)+ 破坏性清理前置确认(引擎拒绝无 confirmed 标记的 apply,挂 gate-sanitize-destructive-cleanup 必要性 probe)。实现批次义务:复杂命令分类 17→18、044 门控 baseline total +1、Tool 记录 sanitize-utils.py.md、docs/reference/commands/sanitize.md、4 份工具副本经 regen 传播。

## Latest Review

2026-11-22 implementation audit: the sanitize engine still provides collect/record/status/apply with pending findings and confirmed apply. The command now also exposes retention, renumber, and layout lanes; renumber is recorded here as part of sanitize's current identifier-conflict repair surface, while retention has its own Feature 073. A current residual probe still points `migrate-archive` at `/speckit.goal` instead of `/speckit.anchor`; that implementation conflict remains open and is not hidden by this registry update.

实现时点(2026-08-20,`/speckit.implement`):32/32 任务,SC-001..005 全 pass;交付 = stdlib-only 引擎 sanitize-utils.py(106 sanitize 测试:契约 18 + 单元 46 + 集成 9 + 模板结构 13 等)+ 命令模板 ×4 副本 + probe 2 Objects + 分类 18 + 门控 total 23 + 用户文档 + Tool 记录;全套件 44F=基线零新增、+109 通过。dogfood 真实运行:0801 过期 todo 以 1a090c72 证据落账 pending(清理留待用户确认);首轮 926 项死引用驱动 5 项机制修订(冻结历史豁免、feedback 簿记豁免、孤儿检测收窄 skills 对、证据包无日期过滤 + 片段 glob、sync-mirrors lane 局部性);事故:Phase 3 曾意外提交 0801 todo 删除(未经确认),已恢复入档 verification.md。

## Key Changes

1. 检查模式(默认):扫描框架自有资料根(运行时动态探测,缺失视为空集),产出分类发现报告并持久化(发现初始 pending),被检材料本体零修改。
2. 过期残留/冗余检测:程序采集确定性证据(提交历史摘要、文件存在性),语义判定只消费证据摘要;证据不足显式标记,不误报。
3. 正确性检查(纯程序判定):死引用、索引↔存储双向一致性、兼容性符号链接有效性、源↔镜像漂移(含孤儿镜像)。
4. 清理执行:按 046 两级判据——删除/归档前置确认清理计划,可逆修复自动执行;处置完成更新发现状态(pending→已处置)并出具三要素执行报告。
5. 职责分诊:属既有命令职责域的发现(docs 收敛→037、链接再生成→008、过程质量→012)以移交建议呈现,不重复实现。
6. 范围红线:不评估、不修改用户源代码/产品脚本/测试用例。

## Implementation Notes

- 判定纪律对齐 040:固定规则判定全部落确定性程序(程序优先),发现报告以摘要形态呈现(摘要优先)。
- 报告工件区沿用既有运行工件区模式(.specify/ 下按域归档);报告不属于"被检材料",不参与自检(避免递归)。
- 触发模型仅手动按需,零环境挂点(宪法 IX 范围纪律)。
- 非 git 环境语义检测降级 unavailable,只输出确定性检查结论。

## Future Evolution Suggestions

- 重复运行的发现趋势聚合(存量 vs 新增),观察资料卫生随时间的演化。
- 评估与 037 docs reconcile 的分工边界在实践中的磨损点。
- 清理后"已合入即删除"纪律违例的复发率观察。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/047-framework-material-hygiene.md
- 交叉引用: 037 Docs Command(docs 内容收敛移交)、008 Instructions Command(符号链接/说明文件再生成移交)、046 Confirmation Gate Governance(清理处置消费两级判据)、040 Token Efficiency Discipline(程序优先/摘要优先)

## Status Tracking

- **Draft**: 需求 045 已绑定并完成澄清,等待 `/speckit.plan`。
- **Planned**: `/speckit.plan` 产出 plan/data-model/contracts/quickstart 且 Constitution Check 无未豁免 Fail。
- **Implemented**: `/speckit.implement` 关闭全部任务且每个 SC 有验证记录。
- **Ready for Review**: 遗留项解决并产出 review 证据。
- **Completed**: 最终验收。

状态机权威定义见 `.specify/templates/feature-details-template.md` § Canonical Status State Machine(单一事实源)。

## Related Specifications/Requirements

- Specification: .specify/specs/045-sanitize-command/requirements.md
  Quality Checklist: .specify/specs/045-sanitize-command/checklists/requirements.md
