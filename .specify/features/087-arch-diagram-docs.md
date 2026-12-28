# Feature Detail: 架构图为核心的文档空间（Architecture-Diagram-Centric Documentation Space）

**Feature ID**: 087
**Name**: 架构图为核心的文档空间（Architecture-Diagram-Centric Documentation Space）
**Description**: 把 `docs/` 文档空间从「按散文文档类型组织」改为「按架构图组织」：每份正式文档必须配套一张架构图或一条具名豁免；图以「可再编辑源 + 渲染产物」两面交付并被文档引用；义务落到 `create-docs` 的期望态基线与其写作流、以及 `improve-docs` 的内容改进流；新增一个确定性、只读、幂等的配套图检查器（封闭 verdict 集），由既有验证步骤触达；所有图经既有 `draw-diagram` 技能生成并携带引擎层 / 选择理由 / 语义模型摘要 / 交付契约验收的追溯记录——不新建第二引擎、第二渲染器、第二交付契约，也不新增 `/speckit.*` 命令。
**Status**: Completed
**Created**: 2026-11-06
**Last Updated**: 2026-11-06（用户验收：Ready for Review → **Completed**；随后把 `gitlab/master` 上游并入 local master 并完成最终复核。closure 全量 in-slot rerun `26 failed / 7593 passed / 4 skipped / 0 errors`，名称级差集 0 new / 0 fixed；test-budget audit `slots=baseline:1 closure:1`、`stages=6 complete=6`、`status=ok`）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 087（架构图为核心的文档空间（Architecture-Diagram-Centric Documentation Space））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 087（架构图为核心的文档空间（Architecture-Diagram-Centric Documentation Space））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`/speckit.docs` 今天是一层薄编排：结构归 `create-docs`、既有文档的内容归 `improve-docs`、可选站点归 `create-pages`，三者以 `create-docs` § Desired-State Baseline 为静态基线的唯一 owner。与此同时，本仓早已拥有统一的绘图前门 `skills/external/draw-diagram`（语义建模 → 六引擎层路由 → 渲染 → 对照 LDM 与交付契约验收）。**两者今天互不相识**：`create-docs` / `improve-docs` / `templates/commands/docs.md` / `docs/concepts/documentation-model.md` 对 "diagram" 零命中。结果是文档空间里没有任何一份文档带图，读者拿到的是纯散文，而图能力存在却无人消费。

本特性把这两条线接起来，并且只做接起来这一步：把「文档必须配套架构图」变成**可判定的事实**，而不是一句倡议。可判定性由三件东西支撑——写入流程在同一运行内产出图（或报具名失步）、期望态基线把「有图」写成合规的必要条件、一个确定性只读检查器给出按路径具名的 verdict。图的定义不在本特性里重写：一份东西算不算架构图，仍由绘图能力自己的语义模型判据决定。

## Latest Review

- **2026-11-06 用户验收（最终）**：用户明确「将 Feature 087 标记为 Completed」；`features.md` 与 `features/087.md` 状态置为 `Completed`。随后按用户指令提交工作区全部文件、把 `gitlab/master` 上游并入 local master，并在 worktree 清理后完成最终复核。
- **2026-11-06 review round 3 + closure（最终）**：review round 1 `blocked`（1 P0 / 6 P1 / 17 P2）→ review-repair + round 2（P1 partial F2）→ final small repair + round 3 **PASS**（P0 0 / P1 0；P2 3：F10/F11 dated-record、F17 quickstart residual）；四段 process pass / artifact pass-with-residuals / implementation pass / code pass（gate `allow`）；ARC `closure-acceptance-check.py` **accept**，`final_path pass=6 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=6`；SC-001…SC-006 final pass；closure 全量 in-slot rerun **26 failed / 7593 passed / 4 skipped / 0 errors**，名称级差集 `0 new / 0 fixed`（26 名全为 baseline）；test-budget audit `slots=baseline:1 closure:1`、`stages=6 complete=6`、`status=ok`。Feature 087 `Planned → Implemented → Ready for Review`（授权 run 完成；`Completed` 留待人工验收）。closure 修复项：fixture conftest→helpers.py（消除根 conftest 遮蔽）、`test_stage_class_wiring` 的 docs.md 字节 pin 刷新（087 T063 合法改动）、bounded git-ignored-log 排除；`test_goal_migration::HistoricalFaces` 为 baseline 既存失败（037 历史文件被早前 sanitize 改写），非本特性。
- **2026-11-06 review（四段 + ARC；本轮）**：四段结论均记在 `.specify/specs/087-arch-diagram-docs/review.md`。过程段 `blocked`（implement 以 `U4: pass` 收口但 GATE-4/DoD-3 所需的 `verification.md` 不存在，F7）；产物段 `blocked`（期望集 10/11，`verification.md` 缺失为 P0 `F1`；另有 requirements Out of Scope / fixture 不变量两处 P1 矛盾 F2/F3）；实现段 `blocked`（checker 把指向可编辑源的引用判为 `satisfied`、可识别扩展清单漏掉交付契约的 HTML/PDF/drawio/excalidraw 面、shipped skill 指向 spec-local 契约；F4/F5/F6）；代码段记录 `.specify/specs/087-arch-diagram-docs/code-review.md`，`verdict=blocked`、2 `blocking` / 5 `important` / 1 `suggestion`，覆盖率回执 177 changed / 11 judged / 166 skipped / 0 gap。ARC 未产出 `final_path` 记录：`closure-acceptance-check.py` 以 exit 2 报 `verification.md` 缺失（input error，不伪造计数、不判 `block`）。P0/P1/P2 = 1/6/17。**Feature 保持 `Planned`**：本轮不判定 `Implemented → Ready for Review`，拒绝字面为 `blocking-unresolved`；不伪造 `Implemented` / `Ready for Review` / 任何 `final`-path pass，无用户豁免。下一步：先补 `verification.md`（每 SC 一行 + smoke 三元组），再修 F4/F5/F6 与 F2/F3，然后重跑 `/speckit.review`。未新造 `REC-…` 编号，故 `register.md` 无新增行。
- **2026-11-06 tasks + analyze round 1 修复轮（本轮）**：`tasks.md` 落成并修复 analyze 质量门的 2 项 HIGH。(F-01 条款分派) `[green:]` 认领按条款**实际主体**重建，覆盖 39 个机器可判定条款 id（`diagram-obligation` C-001…C-016 由 T008/T030 认领、`flow-obligations` C-001…C-023 由 T035 认领），三行三文件、每条款恰认领一次，`validate-tasks.py` 0 error / 0 warning；`flow-obligations` `C-008a` 因条款语法 id 形态（`C-<数字>` + 至多一位小数后缀，见 `shared/definitions/contract-clause-definitions.md` § 1）不含字母后缀而**不是**机器可判定 id，已在 `plan.md` § Test Plan 与 `tasks.md` § Clause-partition note 如实登记并由具名断言承接交付，不伪造 `[green:]`。(F-02) `docs/` 零改动口径在 `plan.md` / `tasks.md` GATE-6 / T073-S8 / `quickstart.md` S8 四处统一收敛为「除 `docs/concepts/documentation-model.md` 外」，与 FR-001 的读者投影要求一致。(同轮 MEDIUM/LOW) `C-004` 的五值顺序句删除、顺序唯一归 `C-016`；夹具不变量定为「仓库副本 == E6 登记构成」；`implement-stage-status.jsonl` 改名；`feature-ref.md` 镜像路径改为真实的 `.specify/skills/<name>` + 四家 per-tool 副本；`OI-087-01` 在 `register.md` 关闭（证据 `checklists/requirements.md` N6）；`data-model.md` 的 R5 写/R6 读与追溯记录文件名形态对齐 `C-010`；`plan.md` 的 49/74 分母关系、5 处落点计数、表 C 按文件分行一一订正；新增 FR-021 任务行。

- **2026-11-06 plan（本阶段）**：Mode A（stage = plan），目标 `plan.md` + Phase 1 产物。三条移交项全部在此冻结：(1) **A7 → T-001**：改 `improve-docs/SKILL.md` 时向 `ALLOWED_POST_BASELINE_CHANGES` 追加一条 `reason` + `markers`（069a 的 74 条冻结清单内、当前未漂移）；`create-docs` / `templates/commands/docs.md` 是 W1/W3 接线面、不在清单内故不需条目；`docs/concepts/documentation-model.md` 既不在清单也不在不可触路径内故不需条目；不另立本特性自己的基线记录。(2) **A4 → T-002**：检查器落成 `skills/external/create-docs/scripts/docs-utils.py --action obligation`，按调用方形态选（与 `skill:create-docs` 的两处 R6 同形），不新增顶层脚本、不给 `doc-consistency-check.py` 加第六面。(3) **A12 → T-003 + D-001**：`stale` 取并，但第二半（图与文档就同一事实的语义一致）**显式登记为未覆盖**，检查器只判到「引用仍在且解析」——落实 A12 允许的第二条路，不发明不可判的 verdict。门禁：`validate-decision-tensions.py` status ok（5 record / 0 error / 0 warning）；`pre-analyze-check.py --stage plan` decision=pass errors=0 advisories=0；结构面 `not-applicable`（class=execution, source=declaration）；`regen-command-copies.py --check` 与 `sync-mirrors.py --check` 相对基线无新漂移；本仓 `docs/` 自 base 零改动。另登记 `OI-087-01`（`checklists/requirements.md` 的派生计数副本）与 `D-001`（语义面残差）到 `.specify/register.md`。
- **2026-11-06 plan attempt 2（独立校验 attempt 1 返回 `PLAN-VERIFY: fail` 后的修复轮）**：逐项修复并留下可核对的落点。(P1-3 图落点) 统一为**全局单一落点** `<root>/docs/assets/<slug>.<ext>`，源与渲染产物同置一处、文档用可解析相对引用；T-005 记录反题（按文档类型的 `docs/<类型>/diagrams/` 子树）、判别证据 `find docs -type d \( -name assets -o -name diagrams \)`（实测 `docs/assets` 在、`diagrams/` 0 个）与重开条件；T-005 / `C-009` / `C-010` / data-model E2+E6 / quickstart S3 / feature-ref 五处对齐。(P1-5 收敛路径) 新增 `flow-obligations` `C-008a`：Reconcile 的 R3 差异含四计数、R4 干跑计划含产图/重渲染行、**R5 内经既有 `draw-diagram` 前门产图**、R6 报图维度残差；收敛责任留在 R5（不移交 Authoring Flow），`not-evaluated` 不被跳过，`D-001` / `exempt-*` 明示为非收敛残差；`SC-001` / `SC-003` 的可执行路径由 `quickstart.md` S9 四步 + `I::test_c008a_second_reconcile_zero_findings` 承接，不留「永久 missing」接线。(P1-1 / P1-2) `quickstart.md` 每个命令示例自带 premises 行，`--record` 在 `C-001` 的封闭参数集内登记；S3 拆为逐面夹具（`clean` / `orphan-rendered` / `orphan-source` / `stale-source` / `no-trace` / `trace-incomplete` / 三段豁免，共 11 夹具），删除 attempt 1 那条「先删面再断言」的不可复检步序，判据顺序交给新增的 `C-016` 有序优先级表（失面先于 `stale`）。(P1-4) `plan.md` 新增 § Test Plan：`diagram-obligation` `C-001`…`C-016` 与 `flow-obligations` `C-001`…`C-023` **逐条**映射到具名断言/夹具并附 `red-when`，另加守卫基线表与测试预算表。(P2) 六条事实性陈述逐条复核（`create-docs` 真实章节名、`improve-docs` Workflow 的 `### 2.`–`### 6.`、`obligation` 词源改为规格自身措辞、`D2` 的 plantuml `.svg`+`.png`、FR-004 vs FR-014 锚点、`<venv>` 改为 `$PY` 且声明该路径不由计划创建）；已知红基线登记（85 个载体实测、仅 1 份有图且无追溯记录 ⇒ 检查器落地后必然 `not-evaluated`，与 17 项既有失败并列）；`register.md` 新增 `D-001-a`（`docs/tutorials/quickstart.md` 的 alt text "Core Development" vs 正文 "Develop"，`C-009` 不判语义）；新增机器可读 `test-evidence/plan-stage-status.jsonl`（六字段：`stage` / `row_type` / `status` / `selection_basis` / `changed_paths[]` / `evidence_ptr`）；argparse 拒绝读数为单行记录（usage 块省略为编辑性处理）。门禁：`validate-decision-tensions.py` status ok（562 lines / 5 record / 0 error / 0 warning，exit 0）；`pre-analyze-check.py --stage plan` 与 `--stage requirements` 均 `decision=pass errors=0 advisories=38 waived=0`（38 条全部同型：指向实施期才存在的路径，含 T-005 反题里的两个 `diagrams/` 目录）；`regen-command-copies.py --check` 与 `sync-mirrors.py --check` 用 `/tmp/087-toolenv/bin/python` 均 exit 0，裸 `python3` 的 exit 2 已登记为环境缺口而非漂移；本仓 `docs/` 自 base 零改动（`git diff --name-only 24cb4edc...HEAD -- docs/` 空）。载体计数**经两次纠正**后定为 **85**（23 → 85 → 写 86 → 撤为 85：`docs/ARCHITECTURE.md` 在本仓不存在，`C-003` 登记的是该保留文件名的语义而非盘上事实）。
- **2026-11-06 clarify（requirements 之后）**：Mode A（post-requirements），目标 `requirements.md`。四类裁定：(1) `Related Feature` 绑定**新建 Feature 087**（`Draft`）——reuse-first 复核 037 / 069 / 069a+077 / 084 / 085 五候选均不拥有「文档必须配套架构图」这一能力，最接近的 037 已关闭且其载体对 "diagram" 零命中，属新义务而非加固；(2) **A2 复核维持**「既有六类目录基线上的强制义务」读法，未采纳「新建以图为中心的文档类型目录」；(3) **义务载体集合**裁为六类正式目录内文档 + `ARCHITECTURE.md`，`README.md` / `CONTRIBUTING.md` / `CHANGELOG.md` 只承指针义务（依据基线 owner 自身登记的固定语义）；(4) **`stale` 取并集**（两面不一致 ∪ 图与文档不一致），逐面判据移交 plan 在 RS-006 取值域处冻结。三条显式移交 plan、未伪装成已决：A7 冻结基线处置方式（两种读法间选择）、`stale` 逐面判据、A4 检查器实现形态。门禁：`validate-requirements.py` status ok（六项全 pass / 0 error / 0 warning）、`pre-analyze-check.py --stage requirements` decision=pass errors=0 advisories=0、`overlap-check.py` clear、`flow-class-check.py --lookup spec:087-arch-diagram-docs` = execution / source=declaration。

## Key Changes

1. **期望态基线追加配套图义务**：`skills/external/create-docs/SKILL.md` § Desired-State Baseline（唯一 owner）把「有配套架构图或具名豁免」写成合规正式文档的必要条件；读者面向的解释在 `docs/concepts/documentation-model.md` 同轮对齐，不成为第二个规则 owner。
2. **两个写入流程都在同一运行内交付图**：`create-docs` 的 Authoring Flow 与 `improve-docs` 的 Workflow 在图的范围内产出或更新「源 + 渲染产物」两面，并由文档以解析得到的相对路径引用；失步时报具名 finding，不得绿灯收尾。
3. **新增确定性检查器**：封闭 verdict 集 `satisfied / missing / stale / recorded exemption / not evaluated`，逐条按文档路径具名；只读、幂等、覆盖不变空间时两次同 verdict；由既有验证步骤触达，不新增命令。
4. **复用绘图前门且只复用**：所有图经 `skills/external/draw-diagram` 生成，携带 FR-013 追溯记录（引擎层 + 选择理由 + LDM 摘要 + 交付契约验收结论）；仓内不出现第二引擎 / 第二渲染器 / 第二交付契约。
5. **负向可观测**：文档写完后移除图源或渲染产物，框架自身的验证必须转红并点名缺失的那一面；一直绿的检查在主体损坏时也绿，即为未验证而非满足。
6. **具名豁免而非静默缺失**：确实无可绘结构的文档走「记录在案的豁免」，未记录的缺失是 finding、记录的豁免不是 pass，失效的豁免可被报出。

## Implementation Notes

- **裁定记在规格里，不记在本文件**：本阶段全部裁定的权威是 `.specify/specs/087-arch-diagram-docs/requirements.md` § Clarifications（Session 2026-11-06）与 § Assumptions A2 / A10 / A11 / A12；本文件只作消费投影，MUST NOT 成为第二 owner。
- **持久编号**：本阶段引入两个持久编号，已在 `.specify/register.md` 取号当刻登记——`OI-087-01`（`checklists/requirements.md` 的派生计数副本，owner `/speckit.checklist`）、`D-001`（`stale` 语义面的显式残差，承接方 `/speckit.review`）。
- **状态不回退**：本特性要在 037（`Implemented`）与 069 / 069a / 077 的 owner 文件中做「配套图义务」的追加，这些 Feature 的状态与正文 MUST NOT 因本特性回退或改写；状态推进由 plan 阶段按 `.specify/shared/workflow/feature-integration.md` § Status State Machine 拥有（`Draft → Planned`）。
- **两顶帽子**：改动落 `skills/` / `templates/` / `shared/` / `scripts/` / `src/` / `tests/` 等框架源，`.specify/` 只接受再生成镜像；本仓 `docs/` 树的逐份补图属内容工作，已由规格 A6 排除。
- **已知冲突面**：`create-docs`（069a 的 W3 接线面）、`templates/commands/docs.md`（W1 接线面）、`docs/concepts/documentation-model.md`（003/037 读者面）、`improve-docs`（069a 49 技能冻结清单内但不在 W3 白名单）四处改动需在 `tests/contract/test_expression_compatibility.py` 的 `ALLOWED_POST_BASELINE_CHANGES` 登记理由与标记；处置方式归 plan（规格 A7）。
- **未决漂移**：`checklists/requirements.md` 曾以散文复述派生计数（形如「definitions stay 23 FR / 10 SC」），与 one-source-of-truth 的「移除副本、不改数字」相违；该文件 owner 是 `/speckit.checklist`，不在本阶段写属，处置登记为未决项（见规格 § Clarifications 末行）。

## Future Evolution Suggestions

- 把「图与文档就同一事实一致」的判定从结构信号推进到可复算的内容信号（例如图内标签与文档锚点/术语表的对账），使 `stale` 的文档侧判据从移交项变为已冻结判据。
- 观察存量文档在第一轮 reconcile 后的补图成本；若容忍带不足以吸收，再评估是否需要「按 `docs/` 子树声明节奏」的目标结构层，而不是在框架层加宽义务。
- 站点呈现层（`create-pages`）是否应把图作为一个一等阅读维度（导航内嵌缩略图、图上钻取），属后续特性；本特性不改发布面。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/087-arch-diagram-docs.md`

## Status Tracking

- **Draft**: requirements 落盘并绑定 Feature 087；`validate-requirements.py` status ok、`pre-analyze-check.py --stage requirements` decision pass、`overlap-check.py` clear、`flow-class-check.py --lookup` = execution / source=declaration。
- **Planned**: 【已满足 2026-11-06】`plan.md` + Phase 1 产物（`research.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md`）存在，Constitution Check 19 行全 Pass 无未豁免 Fail；`stale` 逐面判据由 `contracts/diagram-obligation.contract.md` `C-008`/`C-009` 冻结（语义面登记为 `D-001`），A7 处置由 `plan.md` T-001 冻结。
- **Implemented**: `tasks.md` 零 `[ ]`，每条 SC 有 `verification.md` 状态行，全部 `final` 路径 SC 为 `pass`，最小 smoke 记录在案。
- **Blocked**: 任务已关闭但至少一条 `final` 路径判据非 `pass`。
- **Ready for Review**: 延期项解决或显式豁免、评审证据产出、代码段记录无 `blocking` 条目、无 `final` 路径判据停在 `blocked`/`deferred`/`fail`（除用户显式豁免）。
- **Completed**: 人工最终验收通过。

状态机权威定义见 `.specify/templates/feature-details-template.md` § Canonical Status State Machine（单一事实源）。

## Related Specifications/Requirements

- `.specify/specs/087-arch-diagram-docs/requirements.md`（本 Feature 唯一规格；23 FR / 10 SC / 5 user stories / 7 行 Runtime Stack & Dependency Ownership；派生计数以 `validate-requirements.py` 输出为准）
  Quality Checklist: `.specify/specs/087-arch-diagram-docs/checklists/requirements.md`
- `.specify/specs/087-arch-diagram-docs/plan.md`（Design authority；本文件 MUST NOT 复述其 Decision Tensions / Execution Premises / Mirror Obligations 的取值）
  Phase 0 / Phase 1: `research.md`（R1–R7）· `data-model.md`（8 实体）· `contracts/diagram-obligation.contract.md`（`C-001`…`C-016`，检查器取值域与优先级 owner）· `contracts/flow-obligations.contract.md`（A–F 组 + `C-008a`，义务落点 owner）· `quickstart.md`（S1–S9，其中 S2 是只读普查、S9 是 reconcile 收敛回路）· `feature-ref.md`
- 相邻 Feature（只引用不改写）：037 Docs Command（文档空间结构、`/speckit.docs` 命令与三技能职责划分的 owner；本特性在其上追加义务）、069 / 069a（执行/表达分类与文档型门禁；A7 的 W1/W3 接线面与冻结基线）、077（文档的 SDD 接入与阶段命令接线）、084（「以核心实体为中心的交付物形态」表述先例）。

2026-12-28 remediation note: the `draw-diagram` skill was migrated out of this repository by commit `9676c0893` (to `cws-diagram`); references to `skills/external/draw-diagram/**` in this feature record are historical and no longer resolve in the current tree.
