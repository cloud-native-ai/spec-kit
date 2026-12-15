# Feature Detail: 双语表述（Bilingual Expression）

**Feature ID**: 079
**Name**: 双语表述（Bilingual Expression）
**Description**: 把「核心概念 / 关键流程在定义处使用中英双语」从既有自发写作习惯固化为可执行的项目级约定：唯一 owner 文档承载方向规则（中文文档 `中文(English)`、英文文档 `English(中文)`）、唯一形态（半角括号、紧贴）、覆盖定义面封闭集、豁免面封闭集、跨文档一致性（以词汇表 Canonical 为准）与迁移边界（不追溯重写）；instructions 模板与运行时只放 ambient 摘要 + 指针；确定性检查器只做机械形态判定（定义行双语形态 / 括号语言与主语言相反 / 覆盖面齐全），不判语义；全部规则落在框架源（`shared/guidelines/` + `templates/`），经镜像与 `specify init` 分发到下游项目。不新增命令、运行时或服务。
**Status**: Ready for Review
**Created**: 2026-10-30
**Last Updated**: 2026-10-30

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 079（双语表述（Bilingual Expression））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 079（双语表述（Bilingual Expression））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

框架已有大量双语并置实践（requirements 现状锚点实测：2333 个 `.md` 中半角 `中文(English)` 行长匹配 1609、全角 `English（中文）` 1383，32 个文件内部混用两种方向/宽度；词汇表 161 条中 132 条 Canonical 已双语化），但 grep `bilingual|双语` 于 `shared/`、`templates/`、`src/`、`scripts/` 零命中——概念存在而规则缺席：何时必须双语、用哪种括号、哪些面豁免、跨文档如何一致，全凭作者自觉。本特性把该实践固化为约定 + ambient 指针 + 机械守卫 + 分发路径四件套，使「锚定语义」（用户原话：不同 context 与大语言模型对同一名词/动词的理解会漂移，双语并置让两种语言互为约束）有唯一可引用的裁决来源。

约束对象是**定义处**（owner 文档定义行、词汇表条目、概念/流程首次定义、章节标题中的概念名），不是每一次提及——全文双语化会制造噪声并稀释定义处的锚定作用（规格显式排除项）。

关键裁决（详见规格 § Assumptions）：

- **Flow Class = `expression`**（reader-oracle）：主交付物是写作约定 owner 文档，缺陷最先在读者面暴露；形态检查器属结构检查，按 069 判据「结构检查通过不构成充分条件」不改判 execution（A2，含反题与重开条件）。
- **Flow Type = `technique-document`**（A3）。
- **唯一形态 = 半角括号、紧贴**（`中文(English)` / `English(中文)`）：用户原文逐字形态优先于仓内 1383 处全角存量（A4）；存量不追溯（FR-006）。
- **绑定新建 Feature 079**：reuse-first 复核 014 / 018 / Glossary / instructions 机制 / 069 后均无归属（规格 § Related Feature 复核表）。

## Latest Review

- **2026-10-30 requirements**: `/speckit.requirements` 落 `requirements.md`（18 FR / 5 SC / 4 用户故事 / 3 Shared Strings）与 `checklists/requirements.md`；三条确定性门禁实跑——`validate-requirements.py` `status: ok`（五项全 pass；0 error / 0 warning；23 定义行 / 3 shared strings，计数以脚本输出为准）、`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0 / advisories=0 / fr=18 / sc=5）、`decomposition-check.py --mode plan` `decision=proceed`（fr_count=18 ≤ 30）。`flow-class-check.py --action lookup` exit 0（source=declaration，`expression` / `technique-document`）。现状锚点 7 项实测（M-1…M-7）写入规格。三处开放点（笔误更正 / 括号形态 / 绑定时机）经 Session 2026-10-30 在会话内裁定，零 `[NEEDS CLARIFICATION]` 标记。绑定新建 Feature 079 并落本详情与索引行。
- **2026-10-30 plan**: `/speckit.plan` 落 `plan.md`（含 `## Document Structure` 四子节：章节树 9 章 / 基准读者复用全局协议 / 证据清单 9 行 / 事实 owner 清单）+ Phase 1 产物（`research.md` R-1…R-12 含三项基线冻结 R-8、`data-model.md` E1…E7、`contracts/` 4 份 35 条款全 `md-bold-closed`、`quickstart.md` S1…S8、`feature-ref.md` 18 FR + 5 SC 映射）。四条承重决策记录 T-013…T-016（owner 新建 guidelines / 独立检查器不并入 doc-consistency-check / 不接线门禁以 changed-scope 采证 / SC-005 取 100% census），`validate-decision-tensions.py` status=ok。plan 期门禁：`pre-analyze-check.py --stage plan` decision=pass（errors=0 / advisories=19 全为交付前路径）；`docs-utils.py --action validate` 相对基线（violations=4）零新增；`sync-mirrors.py --check` 基线六对 ok 冻结；`scan-confirmation-gates.py --summary` blocking 27 / violations 0 冻结；FR 车道 18/18（`account-clause-coverage.py`，35 条款 beyond baseline 为 plan 期设计内红，tasks 阶段认领）；S4 下游 instructions 管道冒烟实测（pilot 28,005 B / 30 小节，setup 与 teardown 均验证）。`doc-consistency-check.py --action structure` plan 侧 3 条 `owner-path-missing` 为 Assumptions P1 已声明的排期内预期（owner 文档与检查器 implement 落盘即消）。状态 `Draft → Planned`。
- **2026-10-30 implement**: `/speckit.implement` 分四段落地 19/19 任务——owner 文档九章（四组枚举 + S1…S4 信号 + [[STR-002]]/[[STR-003]] 唯一登记行）、ambient 小节（模板 + live 两态）、检查器（scan/coverage/census、退出码 0/1/2、码集四值、`sample_lines` 确定性抽样）、契约测试 15 腿全绿、镜像六对同步零手改。SC 采证：SC-001 复制位置数 0（程序派生关键词表，17,307 文件）；SC-002 changed-scope 205 信号行新写合规率 100%（E6 存量 732 findings 只清单化不改写）；SC-003 pilot 管道 rc=0（ambient「摘要+指针」三断言）；SC-004 追溯重写 0（69 文件 diff 审计全落白名单）；SC-005 受控语料 census 端到端（负控证比对真实执行，真实词汇表实跑归 review）。收尾：五条门禁全绿、漂移守卫三腿全绿、表达类四面 pass + structure 子步 9 条 boilerplate 无新增 + docs-utils 4==基线、checklist 豁免门 35/35 satisfied 0 waiver（waivers.md）、零新命令/零运行时/零第三方依赖复核通过。`verification.md` 五行齐备（SC-002/005 记 unknown：review 面未评估不预支）。I-01 处置成文（A2/A4 重开条件挂既有回看机制或显式 inert-by-design，waivers.md CHK030）。Pre-Status-Flip Gate（零 `[ ]` 任务 + 每 SC status 行）满足，状态 `Planned → Implemented`。遗留归 review：SC-002 评审面抽样复核、SC-005 真实词汇表 census、analyze 同作者降级的委派路径复检。
- **2026-10-30 review**: `/speckit.review` 两段按固定顺序重跑——过程段 0 P0 / 1 P1 / 2 P2（`review.md`；P0 校验空集；F1=red-first 缺真实输入形状腿（P1，REC-079-01）、F2=测量 cadence 未任务化（P2，REC-079-02）、F3=receipt 默认基解析（P2，REC-079-03），均登记 register.md）；代码段 triage=run（base `7c835ba6`..head `04b32f87`）、覆盖回执 77/77 judged / 0 skipped / 0 gap、六级计数 blocking 0 / important 1 / suggestion 1 / nitpick 0 / question 0 / praise 1、合入门禁 allow（`code-review.md`）。SC 两面补齐：SC-002 review 面 9/9 抽样行复核、分歧 1 条（glossary.md:52 检查器 S1 解析缺口）已登记并处置——important 逐条答复并本轮回落地：检查器 S1 header 判定 ≥5 列 + 红先行契约腿 `test_scan_glossary_shape_skips_column_definitions_decoy`（先红后绿，定向集 16/16）、镜像同步零手改、E6 append-only 追加 26 行存量清单（11:58:46Z run）；SC-005 review 面 quickstart S8 真实词汇表 census rc=0 / census_total=7 / findings=0 / 墙钟 0.275s（us19）。修复后 changed-scope 复跑 68 findings 全归类非新写内容，新写内容合规率维持 100%。表达类门禁：G-review-review（本轮调用 100%）、G-review-fact（`doc-consistency-check.py --action verify` reader=not-applicable / evidence=pass / duplicate=pass / count=pass，findings=0）、docs-utils validate 4==基线零新增。状态门三条件全满足（零 `[~]` + review 证据齐备 + 当前 `code-review.md` 无 blocking），`Implemented → Ready for Review`。未决：suggestion 1 条（半角松括号形态无机械落点，封闭码集增删须先修订 contracts/checker.md，登记为未来契约修订候选）；analyze E3 记账缺口由驱动在 closure 前补齐。
