# Feature Detail: Automatic Git Close-out

**Feature ID**: 091
**Name**: Automatic Git Close-out
**Description**: Declare and execute ordered git closeout lifecycles with receipts, explicit remote targets, and ask-before-push behavior.
**Status**: Completed
**Created**: 2026-11-09
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 091（Automatic Git Close-out）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 091（Automatic Git Close-out）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

工作流模型当前能回答「分支怎么走」，但不能回答「一次运行结束时到底剩下什么」。`master` 模式因此把
「提交」当作终点，收口靠人手——分支留在本地、记录提交在侧分支、远端不更新。本特性把**收口**变成工作流模型
声明的一部分：模型新增 `closeout` 与 `closeout_remotes` 两条带值域约束的声明，收口本身是一条**有序列的局部
生命周期段**，而不是一条新命令或一个新引擎。

## Key Changes

- `shared/workflow/artifact-commit-step.md`：新增收口步骤——分支 → 记录提交 → 合入干道 → 清理 → 推送，
  首次失败即停，不改写既有记录，并重述推送边界（目标只取自声明）。
- `skills/external/git-utils/`：`SKILL.md` 的 scope A 增加具名 `closeout` 操作与三输入定位；命令面落到**新的
  同辈参考文件**（`research.md` R4 的实测理由），三模型参考只加一行指针；块模板资产新增两条声明行（占位形态）。
- `shared/definitions/probe-definitions.md`：新增一个 wrap-up handler 行表达收口步骤，嵌入面由引擎
  `compile-embeds` 生成，不手写。
- `.specify/workflow/git.md`（本仓运行态实例）：托管块内新增两条声明行，值域与角色按声明校验。
- 守卫：新增一个契约测试模块（两条声明与值域、四种模型序列、指针义务、无第二张分支表的负向断言、
  SC-004/SC-008 封闭清单声明）与一个 fixture 目录（每个模型一套 fixture 仓库 + 本地裸远端）。

## Plan Notes

- **方案（planned 2026-11-09）**：`plan.md` + `research.md`(R1–R12 实测) + `data-model.md`(6 实体 / 17 规则) +
  `contracts/`(4 页 32 条款：declaration C-1..C-7 / lifecycle C-1..C-10 / executor C-1..C-8 / verification C-1..C-7) +
  `quickstart.md`(8 走查) + `feature-ref.md`(投放面)。条款数在 analyze 修复轮由 26 增至 32（补齐 FR-020/021/022/027
  的承载条款并拆分 C-4/C-5 的两条轴），见下节。
- **合规**：Constitution v1.19.0 22 项全 Pass，Complexity Tracking 无 violation（一行说明：模型菜单的所有者仍是
  本地工作流声明，本特性不新增菜单）。
- **承重裁决**：T-001 收口留一份**凭据**而不改写既有记录；T-002 常驻授权以声明块的取值表达，不进破坏性白名单；
  T-003 推送目标只取自 `Closeout remotes` 且在推送前复核远端只读角色；T-004 收口是生命周期段而非新命令；
  T-005 授权来自声明，确认门没有被削弱。
- **阶段门读数**：`pre-analyze-check --stage plan` → `decision=pass errors=0 advisories=0`；
  `decomposition-check --mode plan` → `proceed`（fr=28）；`overlap-check` → `checked=82 overlaps=36`（全为已完成行）。
- **实测的既有缺口**（记录在案，不在本阶段修）：`execute-commands.md` 的若干示例用 `git fetch origin` / `git add .`，
  与本仓 `origin` 只读角色及「显式路径暂存」纪律相冲（finding F-1）；`tests/contract/test_wrap_up_wording_gate_safe.py`
  把确认门总数写成等号字面量（finding F-2）——本特性的守卫按**名字集合**对同轮基线比较，不新增第二个常量。
- **验收口径**：本特性不触碰的模块按名字记基线（`835 passed`），守卫模块的判据是「零新增失败」。

## Analyze Repair Notes（2026-11-09）

analyze 第一轮报 1 CRITICAL + 4 HIGH 阻断 implement；本轮为有界修复切片，只改规格面
（`contracts/` / `data-model.md` / `feature-ref.md` / `tasks.md` / 特性索引），未触碰任何框架源码。

- **C-01 已解决**：FR-020 / FR-021 / FR-022 / FR-027 此前只被**提及**（mention）而非**引用**（citation group），
  故 `account-clause-coverage.py` 报 4 条未覆盖。修复后每条都有承载条款：FR-020 → lifecycle C-8、
  FR-021 → lifecycle C-9、FR-022 → lifecycle C-10 + verification C-7、FR-027 → executor C-1 的负向断言表。
  实测 FR 覆盖 24/28 → **28/28**，`FR uncovered: 0`。条款数 26 → 32。
- **H-01 已解决**：declaration C-2 的 guard 范围从「只看 shipped asset」改为**两个面同一组谓词**（模板资产 +
  本仓实例），并说明不追溯既有行的基线口径。
- **H-02 已解决**：最强授权值的承载物从「声明页的一句话」改为 **executor C-8 的可执行迁移表**（四值 → 授权动作集
  → 终态），声明页 C-7 只保留「最强值是什么」，二者以指针相连、不并存第二份措辞。
- **H-03 已解决**：data-model E-4 的 `commit` 改为 **per-row 字段**，并在 lifecycle C-2 固定「一次运行恰好一个记录
  提交」，故不变量是「同一回执内所有 `commit` 相等」（新增 V-15），而不是字段的元数。
- **H-04 已解决**：declaration C-5 的模型轴与 C-4 的远端轴被显式拆开——「已声明模型但无可推送远端」不再落入
  「workflow 未声明」行，而是走 `degraded`；并写明 `ask` 是第三条独立轴。
- **M/L 处置**：M-01/M-02/M-03/M-04/M-05/M-06/M-07/M-09/M-10/M-11 已就地修复（详见
  `test-evidence/analyze-repair-round1.md`）；M-08 随 C-01 的条款重编一并重核；L-01/L-02/L-03/L-04 属措辞/ID 级
  nits，已随所在条款重写消解或登记为残余。

## Status Tracking

- **Draft**: 需求行首次加入 `.specify/memory/features.md`。
- **Planned**: `plan.md`/`data-model.md`/`contracts/`/`quickstart.md` 齐备且 Constitution Check 无未申辩 Fail。
- **Completed**（2026-11-09）: closure-acceptance-check `accept`（final_path pass=6/6）；review 的 5 个 blocking findings（F1/F2/F-ACCEPTANCE/C1/C2/C3）由 fix-loop 的 P1/P2/P3 关闭；closure 记录见 `.specify/specs/091-auto-git-closeout/checkpoints/closure.md`。
- **Implemented**（2026-11-09，已由 Completed 取代）: 四项合取条件全部成立——`tasks.md` 62/62 行闭合且零开放行；每条 SC 在 `verification.md` 有 status 行（6 条 `final` 路径全 `pass`，2 条 `supporting` 全 `pass`）；`smoke_command` / `smoke_exit_code=0` / `smoke_evidence_path` 三字段齐备；零新增失败对 implement 入口基线。残余（R-36 / R-37 与三条 LOW 文本项）逐条记在 `verification.md` § Residuals。
- **Implemented**: 四项合取条件全部成立（`tasks.md` 零开放行、每条 SC 有 status 行、全部 `final` 路径判据为 `pass`、
  smoke 记录为 `pass`）；三项成立记 `Blocked`，绝不记部分通过。
- **Blocked**: 任务已关闭但至少一条 `final` 路径判据非 `pass`。
- **Ready for Review**: 四项合取条件（延迟任务已闭合或豁免、评审证据已产出、`code-review.md` 无 `blocking`、
  无 `final` 路径判据滞留）。
- **Completed**: 人工/治理终验通过。

状态机的唯一真源是 `.specify/templates/feature-details-template.md` § `## Status Tracking`
（其上游 owner 为 `shared/workflow/acceptance-hardening.md`）；本节只声明本特性的状态判据，不复述迁移表。

## Future Evolution Suggestions

- 收口凭据可被 `/speckit.review` 用作「这轮到底推了什么」的证据源，届时只需读指针，不需重跑。
- `closeout_remotes` 目前是值域列表；若出现「只推某一分支」的需求，应扩展声明取值而不是在命令里加条件分支。

## Related Files

- `shared/workflow/artifact-commit-step.md`
- `skills/external/git-utils/SKILL.md`、`skills/external/git-utils/assets/git-workflow-block.md`
- `shared/definitions/probe-definitions.md`
- `.specify/workflow/git.md`
- `.specify/specs/091-auto-git-closeout/`
