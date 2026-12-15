# Feature Detail: Review P1 Governance（评审 P1 治理）

**Feature ID**: 063  
**Name**: Review P1 Governance（评审 P1 治理）  
**Description**: 把 062-humanize-command SDD 过程评审报告的 P1/P2 findings（F1–F8）收敛为框架级治理：修复产生缺陷的机制（owner 文档/模板/技能/脚本/契约测试），不重做 062 的实例  
**Status**: Implemented  
**Created**: 2026-10-19  
**Last Updated**: 2026-10-20

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 063（Review P1 Governance（评审 P1 治理））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 063（Review P1 Governance（评审 P1 治理））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

062 的过程评审报告（`.specify/specs/062-humanize-command/review.md`：P0=0 / P1=6 / P2=2，15 条建议）暴露的不是 062 的个体失误，而是框架机制缺口：证据已写在树里却没有阶段消费（F1 引用组字符集/覆盖核算旁路、F2 checklist 无人作答）、生命周期最昂贵产物成为死信（F3 评审建议无所有者/无入口/路径不可移植）、AUTO-GENERATED 文本不可按原文执行且锁死欠测量记录（F4 编译 face 缺参）、封闭枚举与裸引用让事实在载体之外漂移（F5 环境判据载体、F8 gate 引用）、绿是声明而非证据（F6 声称 PASS 无归档证据绑定）、冻结值在消费侧无人重读（F7 基线重冻结只在生产侧声明）。

本 Feature 以机制修复收口：每条 finding 落到产生它的框架源（`shared/definitions/`、`templates/`、`skills/`、`scripts/`、`tests/`、`docs/`），`.specify/` 运行时副本经既有 sync/init 流程落位（两顶帽子）；062 的规格/计划/任务/评审报告是证据，不是编辑对象。两条决策类异常已裁决并保持：E1 保留 `(unit_id, run_id)` 幂等锁、不自动另铸 run-id（机制修复是让编译 face 首次调用即完整）；E2 `Implemented → Ready for Review` 转换归 `/speckit.review`。

## Latest Review

2026-10-19：requirements + clarify 完成。requirements 阶段产出规格（30 FR / 14 SC / 6 user stories / 9 key entities / 3 shared strings / 21 edge cases / 8 条显式排除，`validate-requirements.py` exit 0），E1/E2、REC 登记形态、checklist 关闭形态、畸形引用组、F8 前向适用六个开放点以访谈式裁决记录于规格 Clarifications；clarify 会话 3 问全答——①Related Feature 绑定新建本 Feature 063（候选 012/028/053/056/062 均不覆盖跨命令治理束）；②FR-006/FR-008 的机制 owner 落点收口（`create-checklist/SKILL.md` / `implement-feature/SKILL.md` § Step 2）；③引用组畸形组缺省裁定维持。一处就地纠正（「花括号」→「括号」笔误）。注册行与本详情文件落册（2026-10-19，clarify 会话顺延登记）。

2026-10-19：planned via `/speckit.plan`（Draft → **Planned**）。`plan.md` + `research.md`（D-1..D-13，全部仓库实测）+ `data-model.md`（13 实体）+ `contracts/` ×4 共 **34 条款**（mechanism C-1..C-30 + cross-cutting C-31..C-34；全部 `md-bold-closed`，引用组为块尾 `(FR-…, SC-…)`，`account-clause-coverage.py` 实测 `fr-uncovered pass — 30/30 FRs cited`）+ `quickstart.md`（S0 实测 + S1..S10 前提声明式）+ `feature-ref.md`（FR/SC 映射 + 23 交付面 + 4 项冻结基线）。宪法 v1.13.0 逐条 16 项全 Pass；同作者委派门落地：宪法评分子代理 16/16 CONFIRM（0 翻案），契约审计子代理 7 条发现全部同提交修复（两条 high：条款标记遗留形态、全 30 条款引用组 FR 数为 0——修复后经抽取器与核算引擎复测归零；降级率 0/7）。两处需求前提对码订正披露（C-18 red-first 形态 owner 实为 create-tasks；C-27 锚点 GATE-8 不存在、落 implement Step 9）；C-13 的「Mode 5 自省」标注为历史名（现行 A3 自省）。改前基线冻结：失败测试 63 名（`notes/baseline-failed-tests.txt`）、sync-mirrors 202 条既有 DIFF、regen copies 干净、compile-embeds 74 单元零漂移、覆盖通道 dark（062 baseline-missing）。

2026-10-20：implemented via `/speckit.implement`（Planned → **Implemented**；两轮续跑）。attempt 1 于 T018/C-12 按快速失败停下（20/51，bd108d5a 保留）；用户裁定 C-12 的活动 `.specify/instructions.md` 传播机制改由 `/speckit.instructions`（manage-instructions Action 5 内容刷新）承担、不扩展 `generate-instructions.sh`（D-T7），instructions 阶段完成刷新（a8c3c1f0）；attempt 2 自断点续跑完毕。结果：tasks **51/51 [X]、零 [~]**；34 条款 `[green:]` 认领全覆盖（validate-tasks 0 err/0 warn）；SC-001..SC-014 **14/14 pass**（证据行见 `verification.md` § Polish/T050）；Completion Gate 复验 **GATE-1..4/6/7/8 PASS + GATE-5 void 附实测**（其 exit 0 前提于 plan 冻结时即含两条基线失败，复验 `2 failed, 164 passed` 均为基线名——`feature-integration.md` Pre-Status-Flip 第 6 条，DoD-4 同判，均带行内注记）；全量测试 **21 failed / 4089 passed**，名字级对比冻结 63 名基线 **0 NEW**（42 名随触及对 sync 清除，非回归）；镜像：触碰对字节一致、sync 0 NEW、regen 0 NEW、compile 74 单元零漂移、backlog 第 89 行同提交翻 `closed`（C-25）；062 制品零 diff（C-34）；零新增外部服务/网络/依赖/常驻（C-33）。执行披露：D-T8（US3 中间 compile→regen→sync 强制投影）、四处测试同批修订（字节预算 1500→2500 带 063 日期注记、exec-quant 封闭集补 `args-manifest`、C-12 测试对齐新 owner）、`skill:sdd-project-setup` 既有注册缺口按 92037f07 先例补行、`--only skills` 为静默 no-op（引擎跨特性接口，仅披露未改）、quickstart S6 两处字面不精确（argparse choices 先于业务校验、`--json` 而非 `--format json`）——全记录于 `verification.md` 与 `notes/quickstart-run.md`。

## Key Changes

1. F1——引用组括号字符集 owner 声明（`shared/definitions/contract-clause-definitions.md` § 4 rule 2）+ `clause_extract.py` 双宽度实现与确定性自测 + 覆盖核算接入 `/speckit.analyze`（`baseline-missing` 显式呈现）+ `coverage-baseline.txt` 纳入 `/speckit.tasks` 冻结基线（FR-001..FR-004）。
2. F2——analyze 装载 `checklists/*.md` 并升格/处置 `Gap`、append-only recheck 关闭形态（规则落 `create-checklist/SKILL.md`）、implement 豁免门第三分支、waiver `Scope`/`Basis`/`Disposition`/`Closed` 四段格式（规则落 `implement-feature/SKILL.md` § Step 2；lands 061 REC-C5/C6）（FR-005..FR-008）。
3. F3——review Handoffs 具名 REC- 同提交登记义务（`register.md` 指针行）、instructions 持久编号枚举加 `REC-`、feedback-step 点名 Mode 5 自省豁免为全局建议合法入口、REC 目标 repo-relative 优先、`feature-integration.md` 转换表新增 `/speckit.review` 行（FR-009..FR-013，E2）。
4. F4——`probe-utils.py` compile-embeds 参数占位约定（必填全集 + 源参数，以引擎 parser 为准）、`run-determination.py`/`feedback-utils.py` 缺参一次全列、全单元重编译 `--check` 零漂移、backlog 2026-10-15 行同提交收口（FR-014..FR-017，E1：保留幂等锁）。
5. F5/F6/F7/F8——环境判据载体清单开放（assumption/decision 与自由散文行携带 ISO 日期 + 指针）、验证记录逐样本证据槽 + `gate-implement-evidence-binding`、implement 预检重捕获基线并 `git log` 归因差异（含 `undecidable`）、red-first note 逐字引用 gate 行（FR-018..FR-025）。
6. 跨切面——修复全部落框架源侧、每项机制变更配契约测试与变异演练、冻结失败节点名单零新增、零外部依赖/网络/常驻进程、计数与枚举程序派生（FR-026..FR-030）。

## Implementation Notes

- 062 的 `requirements.md`/`plan.md`/`tasks.md`/`review.md` MUST NOT 被本特性修改（FR-029）；F8 只落机制侧，062 notes 的 GATE 编号实例修复另案处理。
- 两条已裁决决策保持：E1 保留 `(unit_id, run_id)` 幂等锁、不自动另铸 run-id（FR-017）；E2 `Implemented → Ready for Review` 归 `/speckit.review`（FR-013）。
- REC 只用既有 `register.md` 指针行，不新建存储/引擎/评分系统（宪法 IX/XIII）；全局建议入口为既有 Mode 5 自省豁免路径。
- requirements 层不锁定哈希算法、占位符语法或测试实现细节，由 plan 决定（显式排除项）。
- 历史 review 回填是可选的有界迁移，不是验收前置（前向机制只要求新评审同批登记）。
- 覆盖基线冻结时机遵循覆盖引擎自身语义：第一次全树核算即冻结，而非第一次全绿。

## Future Evolution Suggestions

- 十份历史 review（022/032/033/035/045/047/050/054/059/061）的 REC 回填可作为有界迁移单独执行；061 的 22 条 REC 若回填，其机器本地绝对路径需按新 repo-relative 规则重写。
- 冻结基线差异归因若高频出现 `undecidable`，可考虑后续特性为归因提供程序化辅助（本特性仅要求显式报告）。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/063-review-p1-governance.md`
- 权威评审报告（治理输入，F1–F8 真源）: `.specify/specs/062-humanize-command/review.md`
- 运行简报（dated record，未归档）: `/tmp/sdd-review-p1/brief.md`

## Related Specifications/Requirements

- `.specify/specs/063-review-p1-governance/requirements.md`（本 Feature 首个规格）
  Quality Checklist: `.specify/specs/063-review-p1-governance/checklists/requirements.md`
- 承接来源：`.specify/specs/062-humanize-command/review.md`（Feature 062 的过程评审报告，本特性 finding 的真源；062 制品为证据，不在本特性编辑范围内）

## Status Tracking

- **Draft**: requirements 已澄清（clarify 3 问全答，validator exit 0），注册行与本详情文件已落册（2026-10-19，clarify 会话顺延登记）。
- **Planned**: plan.md + Phase 1 产物（data-model/contracts/quickstart/feature-ref）落盘，Constitution Check 无未证成 Fail。
- **Implemented**: tasks.md 全闭合（零 `[ ]`），verification.md 覆盖全部 SC。
- **Ready for Review**: deferred 解决/豁免；review 证据产出。
- **Completed**: 最终验收。
