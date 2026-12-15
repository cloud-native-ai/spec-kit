# Feature Detail: Browser Utils Skill

**Feature ID**: 048  
**Name**: Browser Utils Skill  
**Description**: Historical browser automation and site-memory capability, relocated to xuanji-extension and no longer distributed by Spec Kit.
**Status**: Relocated
**Created**: 2026-08-23  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 048（Browser Utils Skill）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 048（Browser Utils Skill）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

browser-utils 是 Spec Kit 的浏览器自动化技能。本 Feature 承载其能力本体建设:纯能力导向的三层策略路由(不绑定具体 agent 产品)、页面级与请求级两个自动化方向、以及按站点(domain)累积操作记忆的机制——首次探索留痕、二次蒸馏请求级步骤、三次验证固化(sealed),使同一站点的重复自动化从逐步摸索进化为固化流程直接执行。

> **Relocated 2026-09-22: the browser-automation capability (browser-utils / browser-extension / clone-website-ui) moved out of Spec Kit to the xuanji-extension browser core (gitlab.alibaba-inc.com:kangaroo-xuanji/xuanji-extension, .specify/skills/), which now owns these skills together with profiles-browsers. Spec Kit no longer distributes them.**

## Latest Review

2026-11-22 implementation audit: no browser skill, site-memory engine, or browser contract-test source remains in this repository. The row and detail are retained only as relocation history; the external xuanji-extension implementation was not evaluated. The `Relocated` disposition was already present in the index and is now mirrored here.

## Key Changes

1. 能力三分层去 agent 化:分层判定只依据可用能力(原生浏览器工具/脚本执行/browser-use MCP),不引用具体 agent 产品名;Tier 顺序为内置浏览器 → Playwright 脚本 → MCP 连接器(2026-08-22 经 improve-skills 落地,作为本 Feature 基线)
2. 请求级自动化方向:在页面上下文中直接发起底层网络请求(fetch),自动继承会话;核心机制已 PoC 验证(2026-08-22)
3. 站点记忆机制(需求 046):site/<host>/ 目录 + 四态状态机 + 探索期全量留痕 + 优化期请求级蒸馏 + 验证期固化/回退
4. 需求 046 计划定稿(2026-08-24 /speckit.plan):stdlib-only 引擎 scripts/site-memory.py(7 actions,迁移判定程序优先、脱敏写入强制);SKILL.md 增路由段 + references/site-memory.md / request-level-patterns.md;分发边界三收口——.gitignore 排除、sync-mirrors skills 对排除 site 分量、hatch_build.py 舞台拷贝替代 pyproject 静态 skills force-include(实证 hatchling exclude 对 force-include 不生效,research.md R2);契约测试 tests/contract/test_browser_site_memory.py

## Implementation Notes

- The former `skills/browser-utils/` source, `.specify/skills/browser-utils/` projection, `site-memory.py`, and browser contract tests are absent from the current tree.
- The only retained implementation-adjacent surface is the generic `site` staging exclusion in `src/hatch_build.py`; it is not evidence that browser-utils still ships.
- Capability ownership and future implementation belong to xuanji-extension. This detail preserves history only and makes no claim about that external repository.

## Future Evolution Suggestions

- 站点记忆的团队共享形态(当前纯本地)
- 请求级步骤集的跨版本漂移自动检测

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/048-browser-utils-skill.md
- 需求 046（归档）: .specify/archive/specs/046-browser-site-memory/requirements.md
- 邻近 Feature: 013 Skills Command(技能管理编排,不含能力本体)

## Status Tracking

- **Draft**: 已注册,需求 046 已绑定(2026-08-23)
- **Planned**: 需求 046 完成 /speckit.plan(2026-08-24:plan/research/data-model/3 contracts/quickstart/feature-ref,Constitution 13/13 Pass)
- **Implemented**: 需求 046 经 /speckit.implement 交付(2026-08-24:23/23 任务 [X];SC-001/003/004 pass、SC-002/005 partial(量化指标待真实站点实战);契约测试 44 绿;T022 范围化验收经用户批准)
- **Ready for Review**: 评审完成
- **Completed**: 全部验收通过并归档

- 2026-11-09 consolidation: spec dir(s) archived to `.specify/archive/specs/` — 046-browser-site-memory (see `.specify/archive/specs/CONSOLIDATION-LEDGER.md`).
