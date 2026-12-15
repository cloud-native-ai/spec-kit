# Feature Detail: 执行量化数据反馈回传与汇总(Exec-Quant Feedback Channel)

**Feature ID**: 068  
**Name**: 执行量化数据反馈回传与汇总(Exec-Quant Feedback Channel)  
**Description**: 借助 feedback 手动包通道把各客户项目 `.specify/memory/exec-quant` 执行量化数据(059 的记录产物)作为一等载荷收回 spec-kit 并在本地解出、归因、聚合汇总,使 `/speckit.feedback` 升级为通用框架反馈通道;零自动传输红线保留  
**Status**: Ready for Review  
**Created**: 2026-10-22  
**Last Updated**: 2026-10-22 (review: Implemented → Ready for Review)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 068（执行量化数据反馈回传与汇总(Exec-Quant Feedback Channel)）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 068（执行量化数据反馈回传与汇总(Exec-Quant Feedback Channel)）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

为 spec-kit 增加「执行量化数据回传与汇总」能力:`/speckit.feedback package` 打包流程把客户项目的 exec-quant 记录作为一等载荷一并收回,包经人工送达 spec-kit 后由入站包接收路径解出到本仓聚合层并按源项目归因,维护者可对聚合层执行跨项目汇总得到机器可读的聚合视图。三条腿:打包(客户项目侧,只读)、接收(spec-kit 侧,幂等)、汇总(显式动作,本地)。本特性是 059(Recording Only)的直接后续:059 显式排除的跨项目聚合进入本特性范围,059 FR-011 被显式修订且**仅打包一条腿**——「排除于一切上送路径(零自动传输)」子句原样保留。安全底线继承 059:凭据零出现、采集遮蔽与封顶不变、记录只读不重写、全链路非阻塞。

## Latest Review

- **2026-10-22 review**（无人值守 SDD 线 speckit-068-execquant-feedback，fresh-context executor）:过程评审 verdict **PASS merge-ready**——0 P0 / 6 P1 / 5 P2 findings,全部为框架侧过程/工具改进项(REC-068-01…11 已同提交登记 register.md);定向 6 文件集 85 passed / 0 failed rc=0(`test-evidence/log-review-targeted.txt` + `test-evidence/review.jsonl` 一条 stage-status 行),24 文件名字级 547/0 记录引用未重跑;E2 全量 closure 槽按 § Test Budget 属 review 后 closure 阶段。transition 依据 = 状态机 `Implemented → Ready for Review`(review.md 已产出、deferred_tasks=none、零 [~])。报告 = `.specify/specs/068-exec-quant-feedback-channel/review.md`(HEAD d23a50e3,未推送,引用以绝对路径 + `git show` 恢复)。同批就地更正一处 F-01 修正漏同步面:本文件 § Implementation Notes 的 identity key 行(correction-class,已在报告 F5 披露)。
- **2026-10-22 implement**（无人值守 SDD 线 speckit-068-execquant-feedback）：三腿 + 边界守卫 + Polish 全部落地（T001–T030 全 `[X]`，零 deferred），Feature 按状态机推进 `Planned → Implemented`（Pre-Status-Flip Gate 四项全过：零 open、零 deferred、6 SC 状态行齐）。证据指针（日期化）：US1 打包腿 + US2 接收腿 + US3 汇总腿 7 支新测试文件全绿（37+17+20+20+25+6 等定向绿记录于 `.specify/specs/068-exec-quant-feedback-channel/notes/red-first-evidence.md`）；FR-018/SC-006 名字级零回归（冻结基线 3 failed/544 passed → 最终 **547 passed / 0 failed**，24 文件集，comm -13 空；`test-evidence/log-baseline-pre-impl.txt` + `log-final-post-sync-names.txt`）；SC 证据矩阵与完成门 GATE-1…GATE-9 复验记录 = `verification.md` §T029/§T030；快速启动六场景实跑留痕 = `notes/quickstart-run.md`（真实入站包 sha256 前后一致零触碰）；提交链 47cd37e8…d2fd6270、ea2883bf、1088d4ca + part 6b。E2 全量 closure 槽留待 review 阶段（§ Test Budget）。
- **2026-10-22 plan**（无人值守 SDD 线 speckit-068-execquant-feedback）：Phase 0/1 产物落地（plan/research/data-model/contracts ×4/quickstart/feature-ref，31 条款），Feature 推进 Draft → Planned；宪法 16 原则逐项 Pass（同作者评分按 objective-analysis-gate §7 降级为直接复核并标注）；实现前测试基线已冻结（544 passed / 3 failed，失败 = 3 个既有镜像一致性 nodeid，非本特性引入）。
- **2026-10-22 requirements + clarify**(无人值守 SDD 线 speckit-068-execquant-feedback):requirements 产物 validator exit 0(提交 981c037f);clarify 会话 11 项裁定全部写回(FR/SC 计数 24→25,新增 FR-019 空反馈条目时载荷独立成包),Feature 绑定 = 068 自身新建落册(059 不吸收),validator 复验 exit 0。

## Key Changes

1. 打包腿:`/speckit.feedback package` 将 exec-quant 存储中全部可读记录纳入包内载荷(全量包含,无增量水位),MANIFEST 显式声明;空 feedback 条目时载荷独立成包(FR-019)。
2. 接收腿:既有 `/speckit.feedback` 入站包处理路径承接 exec-quant 载荷(零新增命令),解出、按包级源项目身份归因、幂等去重进聚合层;feedback 条目处理语义不变。
3. 聚合层:exec-quant 存储自有派生子目录 `aggregated/`(与 `records/`、`scores/` 平行),按条落盘、可重建、多流程可并写,零可变聚合单文件。
4. 汇总腿:显式动作产出按源项目/单元维度的机器可读聚合视图,逐数字可对账、未测字段显式计数零臆造、产物仅本地零外发。
5. 边界:零自动传输红线按子句拆分修订 059 FR-011(仅手动打包腿放开);不新增确认门;既有 feedback/exec-quant 契约与集成套件零新增失败。

## Implementation Notes

- plan 阶段定名（2026-10-22，兑现"引擎动作名留 plan"）：接收腿 = feedback-utils.py 新动作 `ingest-exec-quant --package <zip>`（Path A A2 调用点，零新增命令）；汇总腿 = exec-quant.py 新动作 `aggregate`（进 ACTIONS/ARG_MANIFEST，用户可达入口 = 引擎动作，接收不自动汇总）。聚合层落 `.specify/memory/exec-quant/aggregated/<source-slug>/records/`（信封按条）+ `aggregated/summaries/`（按次视图）；identity key = source_project+unit_id+unit_type+run_id+collected_at **五元组**（canonical 内容哈希为独立字段,仅用于同 identity_key 的内容比较,**不入 identity key**——analyze F-01 修正口径,以 FR-008 / contracts C-13 / 单测 `test_identity_key_excludes_content_f01` 为准;本行 2026-10-22 review 阶段就地更正,原行误含「+canonical 内容哈希」,correction-class 已披露于 review.md F5）；载荷封顶 1000 条 / 16 MiB；包内布局 `exec-quant/payload-manifest.json` + `exec-quant/records/`。判据真源 = 规格 contracts/ 4 件（C-PL/C-IN/AG/CS）。

- clarify 裁决(2026-10-22,权威落点 requirements.md `## Clarifications` Session 2026-10-22):A1 有记录即随包(退出开关只能是非阻断可选参数,不构成确认门);A2 聚合子目录定名 `aggregated/`;A3 包级身份 = 项目名/稳定标识(必选)+ 框架 source commit(可选),禁绝对路径、零凭据面;A4 读取侧归一(v1/v2、目录 vs 遗留 jsonl、对象 vs 裸未测),未知字段保留、不可解析跳过计数、源数据零改写;A5 汇总仅本地零自动传输;水位方案被否(新增可变状态,重复代价由接收幂等吸收);汇总显式触发不随接收自动执行。
- 修订关系对 059 逐条显式(requirements.md 对照表):FR-011 仅打包腿修订;FR-009 存储分界保留;FR-010/FR-012 安全与非阻塞保留;「量化分析、报表、跨 run 聚合」排除项由 US3 兑现;SC-004 由 068 验收期语义替代(059 自身验收不被追溯重写)。
- 既有引擎锚点(dated record,2026-10-22 实测):`feedback-utils.py` 的 `write_package` 在 feedback 条目为空时提前返回「No feedback entries」,FR-019 要求修订该行为;两仓 exec-quant 布局差异(spec-kit 含遗留 jsonl,cws-lib-python 仅 `records/`)与字段形态混合由 FR-007 容忍。
- 按 feature-integration § Binding Rules,新建 Feature 应向邻接 Feature(059)写逆向交叉引用;本线派发约束明确「不要改写 059 制品」,故承接关系仅记录于本文件(此偏离已在 clarify 会话披露),059 制品零改动。

## Future Evolution Suggestions

- 汇总产物的对外发布/自动化共享(本特性显式排除,须用户显式发起)。
- 聚合数据的保留与清理策略(存储无界增长治理)。
- 打分模型、阈值判分与报表可视化(消费聚合视图的后续特性)。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/068-exec-quant-feedback-channel.md

## Related Specifications/Requirements

- .specify/specs/068-exec-quant-feedback-channel/requirements.md(本 Feature 首个规格)
  Quality Checklist: .specify/specs/068-exec-quant-feedback-channel/checklists/requirements.md
- 前序承接:059 执行量化记录(Implemented)——本特性修订其 FR-011 仅打包腿,采集语义与边界原文零改写;承接关系按派发约束不回写 059 制品,以本条为登记点。

## Status Tracking

- **Draft**: requirement 068 已澄清,validator exit 0,注册行与本详情文件已落册(2026-10-22);clarify 不推进生命周期。
- **Planned**: plan.md + Phase 1 产物落盘,Constitution Check 无未证成 Fail(2026-10-22 由 `/speckit.plan` 落)。
- **Implemented**: 2026-10-22 由 `/speckit.implement` 落——tasks.md 零未勾 `[ ]`(T001–T030 全 `[X]`,零 deferred),`verification.md` 逐 SC 记录状态(§T029 六行 SC 矩阵,状态词汇同 owner 模板);Pre-Status-Flip Gate 四项检查通过后推进。
- **Ready for Review**: (current) 2026-10-22 由 `/speckit.review` 落——review.md 已产出且全部 deferred 项解决或豁免(`deferred_tasks=none`,零 `[~]`);下一步 = E2 全量 closure 槽名字级比对按 § Test Budget 由 review 后 closure 阶段执行。
- **Completed**: 人工最终验收。

### Canonical Status State Machine (single source of truth)

This is the authoritative transition table cited by `/speckit.feature`, `/speckit.plan`, `/speckit.tasks`, and `/speckit.implement`. Those commands MUST NOT paraphrase the rules — they MUST point at this section.

| From | To | Owner Command | Trigger / Definition of Done |
|------|------|----------------|------------------------------|
| (n/a) | Draft | `/speckit.feature` | Feature row first added to `.specify/memory/features.md`. |
| Draft | Planned | `/speckit.plan` | `plan.md`, `data-model.md`, `contracts/`, and `quickstart.md` exist for the requirement bound to this feature; Constitution Check has no unjustified Fail rows. |
| Planned | Implemented | `/speckit.implement` | `tasks.md` has zero `[ ]` rows (all tasks are `[X]` closed or `[~]` deferred) AND `verification.md` records a `SC-NNN_status=` row for every Success Criterion in `requirements.md`, drawn from the status vocabulary owned by `.specify/templates/verification-log-template.md` (MUST NOT be narrowed to a subset of it — an honest `partial` is a legal status, not a DoD failure). |
| Implemented | Ready for Review | `/speckit.review` (or human) | All deferred (`[~]`) tasks are resolved or explicitly waived, and review evidence has been produced. |
| Ready for Review | Completed | Human / governance | Final acceptance. |

**Critical contract**: `/speckit.plan` MUST land status `Planned` (not `Implemented`). `/speckit.implement` MUST advance `Planned → Implemented` only when the DoD above is satisfied; if any task is `[~]` deferred, append a ` (deferred: T<comma-list>)` suffix to the `Last Updated` cell in `features.md` so the deferral is visible at the index level.

**Extension slice rule**: when a later requirement plans an extension of a Feature whose status is already `Implemented`, the status is NOT regressed (`Implemented → Planned` is not a legal transition). Instead: keep the status, record the extension's planning in the Feature detail (Latest Review / Key Changes) and in the `features.md` Last Updated cell, and let the extension's own `/speckit.implement` run re-assert `Implemented` with updated evidence when it closes.
