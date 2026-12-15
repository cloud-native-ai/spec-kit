# Feature Detail: 命令技能化分解补全

**Feature ID**: 057
**Name**: 命令技能化分解补全
**Description**: 补全 agent/team/skills 三个命令面的 run 语义技能化——新增 internal run-skills 与 run-team,接线核查既有命令路由,不新建重复语义技能
**Status**: Implemented
**Created**: 2026-10-14
**Last Updated**: 2026-10-14

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 057（命令技能化分解补全）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 057（命令技能化分解补全）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

推进 goal `command-logic-as-classified-skills`(T-001/T-003:命令核心逻辑由技能承载、命令模板只保留入口与委派)在 agent/team/skills 三个命令面的补全。现状实测:agent 系技能三件套(run-agent/create-agent/improve-agent)已齐,`/speckit.team` 的 run 模式全流程内联在命令模板中,`/speckit.skills` 无 run 语义路由且 modify 族(merge-skills/think-skills)未入路由。本 Feature 新增两个 internal 技能并做接线核查,不新建任何与既有技能语义重复的技能。

## Latest Review

尚无——requirements 阶段产物(2026-10-14)。澄清 4 问全答(Feature 绑定/解析优先级/路径信任边界/注册提示检测),确定性 checker exit 0。

**Planned 推进记录(2026-10-14,/speckit.plan)**:plan.md + Phase 1 产物(data-model / contracts×2 / quickstart / feature-ref)落盘;Constitution Check 16 原则(IV Partial 依 VII template-only 门证成);同作者门控 2 检测器 6 条纠正级发现已整合;基线实测(镜像 1 条既有 DIFF / 门控 total 23 / probe 69 单元零漂移 / regen 全 OK)写入相对判据。

## Key Changes

1. run-skills(skills/internal/run-skills):运行未注册技能的统一入口——按工作区位置解析(canonical 优先于 installed 镜像)、已知位置集信任边界、尽力检测注册提示、internal 目标离开 `.specify/` 拒绝执行;自身注册到 agent,是「internal 技能不被 agent 发现」规则的具名例外。
2. run-team(skills/internal/run-team):`/speckit.team` run 模式全流程从命令模板提取,行为平价基线(五查预检/`--target` 不变量/派发治理/报告契约零丢失)。
3. `/speckit.skills` 路由表补齐:modify 族意图行(merge-skills/think-skills)+ run 行(→ run-skills)。
4. `/speckit.agents` 三行路由逐行核查到既有技能,漂移修路由行不修技能。
5. `.specify/skills.md` 指南载明 internal 技能注册例外及多宿主降级路径。

## Implementation Notes

- 两个新技能均带 internal 标注(「技能分类标注」约束侧规则生效;标注必要性主张为用户口述属性,见词汇表该条)。
- run-skills 技能体自足(FR-006):引用真源 + 内联最小操作事实(位置搜索顺序),不复制真源正文。
- run-team 的行为平价对映表(SC-003 证据)是 tasks 阶段产物;落盘后 run 义务真源由 team.md § Run Mode 移交 run-team。
- 身份裁定(2026-10-14):Skill Descriptor 以 canonical 路径为准,镜像副本非独立技能。

## Future Evolution Suggestions

- 按 internal/external 标注做差异化分发处理(goal 边界明示留待后续)。
- run-skills 的宿主扫描目录近似集随宿主矩阵演进(尽力检测的已知局限)。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/057-decompose-command-skills.md

## Related Specifications/Requirements

- .specify/specs/057-decompose-command-skills/requirements.md(本 Feature 首个规格)
- Related Features: 013 Skills Command(skills 面；本规格 057 同时是 Feature 013 索引行的当前 Spec Path / detail `Current Specification`，属显式跨 Feature 共享规格绑定，013 范围记录不被改写)、019 Agents Command(agents 面)、027 Team Management(team 面)——三个被分解命令面各自的既有 Feature;057 承接跨面的 run 语义补全,不改写其范围记录。
- Related Specifications: .specify/specs/078-coaching-skills/requirements.md（技能语义重构：modify 族中的 `think-skills` 已更名为 `coaching-skills`；057 的「modify 族不新建」边界不变）

## Status Tracking

- **Draft**: requirement 057 已澄清,checker exit 0。
- **Planned**: plan.md + Phase 1 产物落盘,Constitution Check 无未证成 Fail(IV Partial 已依 VII 门证成)。
- **Implemented**: (current) tasks.md 零未勾 `[ ]`;verification.md 逐 SC 记录状态。
- **Ready for Review**: deferred 解决/豁免;review 证据产出。
- **Completed**: 最终验收。
