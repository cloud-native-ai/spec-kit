# Feature Detail: 执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD）

**Feature ID**: 069  
**Name**: 执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD）  
**Description**: 引入贯穿全部流程的一等分类轴「执行（execution）/ 表达（expression）」，以验收 oracle 而非介质为判据，并在该轴上重建文档型 SDD 路径——同一套八阶段与方法论骨架，只换门禁算子集；同构主张落成可核对的阶段映射与一份不可同构边界清单  
**Status**: Implemented  
**Created**: 2026-10-24  
**Last Updated**: 2026-11-22 (review-fix F3：**索引状态列已由 `Planned` 推进为 `Implemented`**——069a / 069b 均 Implemented，Pre-Status-Flip 四项全过；`Ready for Review` 与 `Completed` 均未主张。切片 069b：`tasks.md` 29 行全 `[X]`；SC 状态 pass 4 / unknown 1（SC-004 的两名独立判定者未执行，不记达成）；名字级零 NEW；镜像字节等同；条款覆盖 52（plan 期 51 + review-fix F5 追加的 C-12）；结构面 violations 3（零新增）。)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 069（执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 069（执行/表达二元分类与文档型 SDD 同构（Execution/Expression Classes & Document-Form SDD））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

框架今天只有一条分类轴（复杂度轴：复杂/简单命令，决定有没有 wrap-up 面），没有一条回答「这个流程的交付物由什么验收」的轴。结果是文档型工作被迫套用为代码设计的门禁：Markdown 架构文档要过构建与结构检查，而这些检查通过并不证明内容正确；与此同时，真正的文档型判据（读者是否读懂、事实是否与外部相符、同一事实是否只有一处）散落在 `user-facing-comprehension.md`、`one-source-of-truth.md`、`create-docs` / `improve-docs` 里，没有被组织成一组门禁。本 Feature 把「执行 / 表达」立为一等分类轴，用它选择**门禁算子集**（不改变阶段、不改变严重级、不减少门禁），再把「代码是以计算机语言写的文档、文档是以人类语言写的代码」落成 8 行 × 3 面的可核对映射与四类不可同构边界，使同构可判定而不是比喻。

## Latest Review

- **2026-10-25 review（切片 069b）**：`/speckit.review` 出具切片 `review.md`（P0×2 / P1×4 / P2×6）。**review-fix A** 修代码面：
  映射强制声明改为引用级可证伪（`gate:<算子 id>`）、SC-005 测量面恢复为四棵树、三快照补刷新载荷冒烟。**review-fix B** 修规格 /
  登记面：跨切片改动显式登记、父状态按 Pre-Status-Flip 门推进 `Planned → Implemented`、三项基线按「仪器-对象缺口」如实降级
  （不记 0、不伪造）、P2 六项逐条记录化。逐条处置与证据见切片 `review.md` § Disposition。
- **2026-10-25 checklist（切片 069b）**：`/speckit.checklist` 为切片落 `checklists/isomorphism-migration-metrics.md`（36 项 = 35 `[x]` / 1 `[ ]`；唯一 open item = 客户副本漂移检查的 owner，disposition `verify-in-implementation`（后于 2026-10-25 review-fix F9 改判 `out-of-slice` 并转交 `OI-069b-01`）。同轮重测并修正 11 组事实 / 可行性缺陷（映射「12 处 069b 承接」的三类处置、台账重复版本 kind 的红桶、S3 owner 路径 9 ≠ 6、069a fixture 的 A-1 例外、客户套件无 `--names-out`、`git archive` 不含 `.venv` 且 editable 安装指向原树、预装 `specify` 包无 069a 载荷须自建 wheel）；validators：requirements `ok`（0/0）、tasks PASS（0/0）、pre-analyze 三阶段 `pass`/errors=0/advisories=27、decomposition `proceed`（14 FR / 29 tasks）、clause coverage claimed=51 / FR 14/14。Feature 状态保持 `Planned`（069a Implemented / 069b checklist 已落盘、implement 待启）。
- **2026-10-24 requirements（切片 069b）**：`/speckit.requirements` 为第二个切片 `069b-isomorphism-migration-metrics` 落 `requirements.md` + `notes/parent-fr-mapping.md`，未进入 plan。范围 = 父编号 018–022（同构映射 8×3 与四类不可同构边界）、033–035（迁移与分发）、036–041（落地口径与三项度量仪器），本地编号 FR-001–FR-014 / SC-001–SC-005；069a 已交付的 27 条显式列为 Out-of-Slice。三处门禁实跑绿：validator `ok`（0 error / 0 warning）、`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0 / advisories=0）、`decomposition-check.py --mode plan` `decision=proceed`（fr_count=14）。同轮披露三件事实：① 分类所有者 doc 只留了「映射与边界由 069b 承接」的交接行（本切片闭合它，不是改父条款）；② 所有者第 8 行把字面量登记处指向 069a 的表，而语义 owner 是父表（记入 plan 待处置）；③ 069a review REC-069a-06（客户端对账无可通过状态）在本切片只闭合判据侧，形态归 plan。
- **2026-10-24 review（切片 069a）**：`/speckit.review` 出具切片 `review.md`（P0×2 / P1×8 / P2×5）。**review-fix A** 修代码面：接线命令可执行、降级面不再冒充通过、`lookup` 域外取值降级、三项基线按 requirement 口径重记。**review-fix B** 修规格/登记面：SC-002 由 `pass` 改 `partial`（运行期样本未取）、checklist CHK016 恢复 `[ ]` + `out-of-slice`、父规格回写 069a 已批准规则、Feature 状态由 `Implemented` 回退 `Planned`。逐条处置见切片 `review.md` § 6.1。
- **2026-10-24 plan（切片 069a）**：`/speckit.plan` 为切片 `069a-flow-classification-docs-gates` 产出 `plan.md` + `research.md` + `data-model.md`（10 实体）+ `contracts/`（4 份）+ `quickstart.md`（6 场景）+ `feature-ref.md`；Constitution Check 按 constitution 16 条原则逐行渲染，全部 Pass（零 Fail / 零 Partial，无 Complexity Tracking 违例）。设计要点：分类判据/台账唯一落 `shared/definitions/flow-class-definitions.md`，只经 `scripts/python/flow-class-check.py --action lookup` 读取（命令模板与技能零类别字面量、零判据/算子表副本）；六面门禁落 `shared/workflow/expression-gates.md`（含命令/技能调用点表；四面复用既有 owner，两面新增：证据等级与 as-of、事实一致性检查器 `scripts/python/doc-consistency-check.py`）；零新增命令，既有表面只做**最小指定接线**（2 命令模板 + 2 技能各加 lookup/owner 指针，每工具命令副本由 `regen-command-copies.py` 重生成）；未刷新项目拿到旧副本与旧技能，因而**没有调用点、行为不变**，刷新后副本与 `shared/` + `scripts/` 同包到达、接线生效。基线（实测）：流程单元 78（命令 27 + 技能 51）、镜像六对全绿、结构面 `violations=3`（非零，故判据写「零新增」）、契约套件 `4154 passed / 31 failed / 5 skipped`（失败名单冻结于切片 `notes/test-baseline-contract.txt`，判据为「零新增失败名字」）、`pytest --collect-only` = 5361。过程披露：`create-new-plan.sh` 只按 `069-*` 前缀解析，切片目录不在其 glob 内（两次误落父目录并被删除，见切片 research R13）；本仓 `.venv` 无 pytest，基线用 `profiles/.venv` 采集。状态 `Draft → Planned`（canonical state machine 的四件产物判据已满足）；`069b` 未预建。
- **2026-10-24 clarify**（`/speckit.clarify` Mode A，目标 `requirements.md`）：**未向用户提问**（0 个问题抛出），10 项裁定由仓内证据自裁决并全部写回——分类所有者落点 `shared/definitions/flow-class-definitions.md`、类别键 `flow_class`、台账形态（手写声明式行集 + 反空真下限与覆盖率断言的对账检查）、混合 oracle 一律归 `execution` 并叠加表达门禁、命令↔委托技能的机械核验与类中立成员判据、阶段完整性判定不读类别、六面门禁与既有机制的对应表、三项基线的仪器与 not-evaluated 降级、同构映射粒度（8 行 × 3 面列）与名册引用、分发走既有 `shared/` + `specify init` 且不新增项目侧存储。FR 35 → 41（新增 FR-036–FR-041）、SC 10 → 13（新增 SC-011–SC-013）、Shared Strings 2 → 4（`flow_class` / `未声明·按默认`）；validator exit 0（321 lines / 54 definition rows / 0 error / 0 warning）。同批更正一处输入前提：067 规格实存但未在 `features.md` / `features/067.md` 登记（既有缺口，不在本特性范围）。
- **2026-10-24 requirements**：requirements + 质量清单落盘，validator exit 0（35 FR / 10 SC / 2 STR）；当时按本仓规则保持 `Related Feature: Need clarification`，绑定留待 clarify。

## Key Changes

1. **分类本体**：判据 = 主交付物的验收 oracle（机器执行后的行为 vs 人阅读后的理解与事实相符），不取介质；两类取值 `execution` / `expression`，机器键 `flow_class`；默认 `execution`，未声明者在消费点标注「未声明·按默认」。
2. **唯一所有者 + 逐流程台账**：`shared/definitions/flow-class-definitions.md` 同时拥有判据、取值、边界例、台账与类中立清单；台账是所有者内的手写声明式行集，对账检查解析它与命令/技能清单比对，带反空真下限与覆盖率断言。
3. **门禁不变量**：分类只换算子集——八阶段不变、门禁数量不降、P0/P1 定义不动、analyze 与 review 调用率 100%、人工评审不可省；阶段完整性判定**不读取类别**，从机制上封死「属表达类所以跳过」。
4. **文档型门禁六面**：需求清晰度、读者/目的/边界、证据分级与 as-of、结构/链接/构建、事实一致性、评审；每面指向单一 owner，本特性只补新增面（证据等级与 as-of、事实一致性检查器），不复制既有判据。
5. **同构与边界**：8 阶段 × 3 面（结构/流程/逻辑）的映射，行级标注强制门禁或「已声明未强制」；四类不可同构边界（验收 oracle / 验证算子 / 失败可见性 / 语义 oracle）各须在至少一处门禁设计中被指认处理。
6. **兼容与分发**：分类数据随既有 `shared/` + `specify init` 路径到达客户项目，不新增项目侧存储或读取点；未刷新项目行为不变；本特性不新建命令。

## Implementation Notes

- **分类与同构同文档**（clarify 裁定）：`flow-class-definitions.md` 一份文件承载判据/取值/边界例/台账/类中立清单/同构映射/不可同构边界。理由是「边界例」就是映射为何到此为止的理由，拆到两份文件会各自漂移；命名遵循同目录 `<域>-definitions.md` 惯例（现有 10 份：agent / contract-clause / derivation / dogfooding / framework-map / goal / probe / self-improvement / subagent / tool）。
- **词义消歧**（同词异义，非冲突）：`execution` 与既有 **Agent Execution**（Agent 三层分类法第三层）同名不同义。消歧义务落在两处——所有者条目的 § 命名空间 小节与 `.specify/memory/glossary.md`；机器侧以带命名空间的 `flow_class` 承载，不以裸 `execution` 作键。`expression` 与 `flow_class` 在本仓作标识符零占用（2026-10-24 实测；`expression` 仅作为普通英文词出现在散文里）。
- **台账的形态先例**：复杂度轴已有一份同样是「手写声明式表 + 由契约测试派生」的实例——`.specify/specs/027-feedback-mechanism/contracts/command-classification.md` 与 `tests/contract/test_feedback_command_classification.py`（含 `MIN_COMMANDS` 下限与「表完整」vs「没解析出行」的区分）。本特性的对账检查照该形态做，不引入第二套机制。
- **委托关系是机械事实**：命令模板里以 `.specify/skills/<layer>/<name>/SKILL.md` 形式声明「Load and follow 哪个技能」，检查器据此解析命令↔技能配对，再与台账比对同类，不依赖人工维护的委托清单（FR-039）。
- **六面门禁的既有 owner**：读者面 = `shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议（A5 不新建第二套读者定义）；结构/链接/构建面 = `create-docs` 的 `skills/external/create-docs/scripts/docs-utils.py`（`--action validate` 管保留名与结构、`--action fix-links` 管链接、站点脚手架存在时由 `improve-docs` § Verify 跑 Hugo 构建）；需求清晰度面 = `validate-requirements.py` + 质量清单；事实一致性判据 = `shared/guidelines/one-source-of-truth.md`（本特性只加检查器）；评审面 = 既有评审流程。
- **新增面的对象差异**：证据分级（实测 / 推断 / 引用）与 as-of 是本特性新增的**文档断言**属性，与 `shared/workflow/evidence-step.md` 的七态证据词汇（机制存在/接线/被使用，描述机制而非断言）、`shared/guidelines/single-run-evidence.md`（一次昂贵执行的记录留存）对象不同，MUST NOT 互相重定义或收窄取值域；as-of 的既有先例是 glossary「易变测量值」条对基线值的要求。
- **三项基线的仪器**：门禁调用次数、人工确认次数、requirements→analyze 墙钟，全部取既有提交时间戳 / 运行与反馈记录 / exec-quant 通道（FR-032），不新增采集器；前瞻可用运行不足 3 次时记 not-evaluated，不记达成（与运行判定「测量而非印象」同向）。
- **067 的当前归属（2026-11-22 复核）**：067 已作为 Feature 058 的演化规格登记在 `.specify/features/058-sdd-loop-driver.md`，并有实现记录；无需独立 Feature 行。此前的“登记缺口”是 dated record，不再是当前债务。
- **逆向交叉引用的处置（偏离并披露）**：`clarify-taxonomy.md` § Mode A 要求新建 Feature 时向邻接 Feature 写逆向交叉引用。本次派发约束明确「与 062/067/068 只引用不改写」，故本 Feature 与 062（表达类首个成员）、068（度量通道）的承接关系只记录在本文件 § Related Specifications，不修改它们的记忆文件；该偏离在此登记为恢复点。
- **plan 入口前置门实测（2026-10-24，clarify 收尾）**：`decomposition-check.py --mode plan --requirements .specify/specs/069-execution-expression-sdd/requirements.md` → `decision=split-required`（`fr_count=41` > `fr_ceiling=30`）。这是 decision-heavy clarify 的预期后果（新增 6 条落地口径 FR），不构成 requirements 缺陷；处置属 plan 阶段——按 065 的先例先写拆分记录并确认 `proposed_slices[]`，clarify 不预设切片。同一轮其余门：`validate-requirements.py` 0 error / 0 warning、`pre-analyze-check.py --stage requirements` pass（errors=0，2 条 advisory 均为尚未创建的 owner 文件）、`overlap-check.py` clear。
- **未新建持久编号**：本阶段未引入 D-/OI-/REC- 等持久编号，10 项裁定以 `requirements.md` § Clarifications（Session 2026-10-24）为权威、按主题引用，故 register.md 无需新增行；若 plan 阶段为裁定取号，须按 ID Register 在取号当刻登记。

## Future Evolution Suggestions

- 表达类门禁的算子细化（读者面问卷化、as-of 过期自动提示），以及把「构建通过不等于内容正确」做成可复算的负向测试。
- 项目侧自建流程的类别声明与读取面（本特性显式不建，属后续特性）。
- 分类驱动的门禁成本度量推广到执行类（复用同一套三项基线口径）。
- 067 的测量测试仍有归档路径残留：`tests/contract/test_measurement_instruments.py` 读取 `.specify/specs/069b-isomorphism-migration-metrics/`，实际文件在 `.specify/archive/specs/`；该实现测试问题不改为注册状态。
- docs 同步（概念页：执行/表达轴、六面文档型门禁、同构映射与边界）在实现落地后由 `/speckit.docs` 收敛；本阶段按派发约束不改 `docs/` 正文，故本 run 的 docs-sync 评估结论为「需记录，移交后续」。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/069-execution-expression-sdd.md`

## Related Specifications/Requirements

- `.specify/specs/069-execution-expression-sdd/requirements.md`（本 Feature 首个规格，umbrella 权威）
  Quality Checklist: `.specify/specs/069-execution-expression-sdd/checklists/requirements.md`
  Decomposition Gate: `.specify/specs/069-execution-expression-sdd/notes/decomposition-gate.md`（2026-10-24 `split-required`：41 FR > 上限 30，已确认两片）
- Slice 069a Specification: `.specify/archive/specs/069a-flow-classification-docs-gates/requirements.md`（2026-10-24 落盘；父 FR 编号 001–017、023–032 共 27 条，SC 8 条；`pre-analyze-check.py --stage requirements` pass、errors=0；`validate-requirements.py` 五项检查全 pass，0 error / 0 warning，251 lines / 35 definition rows / 3 shared strings）
  - Slice 069a Plan set（2026-10-24）: `plan.md`、`research.md`（R1–R14）、`data-model.md`（E1–E10）、`contracts/`（`flow-class-ledger.md` / `expression-gate-operators.md` / `doc-consistency-checker.md` / `compatibility-distribution.md`）、`quickstart.md`（6 场景）、`feature-ref.md`、`notes/test-baseline-contract.txt`（契约套件失败名单基线）；接线修订（同日）：最小指定接线 4 入口（2 命令模板 + 2 技能）+ 命令副本重生成，契约新增调用点表/接线封闭集/分发原子性条款
  - Slice 069a Tasks（2026-10-24）: `.specify/archive/specs/069a-flow-classification-docs-gates/tasks.md`（36 任务行：Setup 3 / US1 9 / US2 15 / US3 4 / Polish 5；全部 `[X]`，零 `[~]`）与同目录 `verification.md`（SC-001…SC-008 状态行齐备：pass 2 / partial 2 / deferred 4；`deferred_tasks=` 空）
- Slice 069b Specification（2026-10-24 落盘）: `.specify/archive/specs/069b-isomorphism-migration-metrics/requirements.md`（父 FR 编号 018–022、033–035、036–041 共 14 条：同构映射与边界 + 迁移兼容 + 落地口径与度量仪器；切片本地编号 FR-001–FR-014、SC-001–SC-005 ← 父编号 007、009、011、012、013）
  - Parent mapping: `.specify/archive/specs/069b-isomorphism-migration-metrics/notes/parent-fr-mapping.md`（逐条「切片 ID → 父 ID → 主题 → 处理值」；跨切片指针四处：父编号 010 / 023 / 029 / 032）
  - Gates（2026-10-24 实跑）：`validate-requirements.py` status `ok`（五项全 pass，284 lines / 19 definition rows / 3 shared strings，0 error / 0 warning）；`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0 / advisories=0 / fr=14 / sc=5）；`decomposition-check.py --mode plan` `decision=proceed`（fr_count=14 ≤ 30）
  - 范围与 Out-of-Slice：纳入父编号 018–022、033–035、036–041；069a 已交付的父编号 001–017、023–032 共 27 条显式列为 Out-of-Slice，不重开、不复制
  - Slice 069b Plan set（2026-10-25）: `plan.md`、`research.md`（R1–R15）、`data-model.md`（E1–E10）、`contracts/`（`isomorphism-map.md` / `ledger-reconciler.md` / `migration-distribution.md` / `measurement-instruments.md`，共 51 条 `C-N` 条款）、`quickstart.md`（7 场景）、`feature-ref.md`、`notes/test-baseline-contract.txt`（契约套件失败名单基线）、`notes/expression-baseline.md`（三项基线冻结，三项均 `not-evaluated`）、`notes/migration-samples.md`（3 个未刷新客户快照事先冻结）。设计要点：映射与四类边界进既有分类所有者（`shared/definitions/flow-class-definitions.md`）并闭合 069a 的交接行；`scripts/python/flow-class-check.py` 新增 `isomorphism` / `delegation` / `faces` 三动作并扩展 `check`（解析侧反空真下限、覆盖率断言、`red_kind` 区分缺口与解析失败）；零新命令、零新门禁面、零模板/技能改动、零项目侧存储、零新采集器；三个新动作只在框架源仓运行（载荷根给 `framework-source-required`）。门禁实跑：`pre-analyze-check.py --stage plan` `decision=pass`（errors=0）、`validate-requirements.py` `ok`（0 error / 0 warning）、`decomposition-check.py --mode plan` `proceed`（fr_count=14）、FR 覆盖 14/14 cited。
  - Quality Checklist（2026-10-25）: `.specify/archive/specs/069b-isomorphism-migration-metrics/checklists/isomorphism-migration-metrics.md`（36 项：35 `[x]` / 1 `[ ]`；唯一 open item = 客户副本漂移检查的 owner，disposition `verify-in-implementation`；同轮修正 11 组事实 / 可行性缺陷并重跑 validators：requirements ok、tasks PASS、pre-analyze 三阶段 pass/errors=0/advisories=27、decomposition proceed、clause coverage claimed=51 / FR 14/14）
  - Slice 069b Tasks（2026-10-25）: `.specify/archive/specs/069b-isomorphism-migration-metrics/tasks.md`（任务行合计 **29**：Setup 3 / US1 6 / US2 4 / US3 10 / Polish 6；全部 `[X]`，零 `[~]`）与同目录 `verification.md`（SC-001…SC-005 状态行齐备：pass 4 / unknown 1；`deferred_tasks=` 空；含七个 quickstart 场景的完成状态与小节指针、T024–T029 的门禁实跑输出）
- 承接关系（只引用不改写，逆向交叉引用按上条「偏离并披露」记录于此）：062 Humanize Command —— 表达类首个实现，本 Feature 以其为「表达类已有成员」的既有证据；067 Loop Efficiency Hardening —— 执行侧效率加固，测试经济学归其所有，本 Feature 不复制；068 Exec-Quant Feedback Channel —— 本 Feature 表达类效率度量的唯一复用通道。
- 阶段名册 owner（被 FR-018 引用）: `.specify/archive/specs/066-loop-state-awareness-a/requirements.md` FR-006 声明的 loop-state 八阶段产物映射。

## Status Tracking

- **Draft**: requirements 已澄清（clarify Mode A，10 项自裁决，validator exit 0），注册行与本详情文件落册（2026-10-24）。clarify 不推进生命周期。
- **Planned**: 2026-10-24 由 `/speckit.plan` 落——切片 069a 的 `plan.md` + `data-model.md` + `contracts/`（4 份）+ `quickstart.md` + `feature-ref.md` 齐备，Constitution Check 16 条全 Pass（零未证成 Fail）。`069b` 仍待其自身 plan。
- **Implemented（仅切片 069a，父 Feature 未达）**: 2026-10-24 由 `/speckit.implement` 落——切片 069a 的 `tasks.md` 零未勾 `[ ]`（T001–T036 全 `[X]`，零 deferred），`verification.md` 逐 SC 记录状态行（SC-001 partial：机械半已证、两人复现演练未执行；SC-002 partial：台账对账已证、运行期消费点样本 0 条；SC-007/008 pass；SC-003–006 deferred：样本或基线不足，均带 reason）。`069b` 仍待其自身 plan，故 Feature 行停在 `Planned`（见下 § Slice-aware status）。
- **切片 069b plan（2026-10-25）**: `/speckit.plan` 为切片落 `plan.md` + `research.md` + `data-model.md`（10 实体）+ `contracts/`（4 份）+ `quickstart.md`（7 场景）+ `feature-ref.md` + 三份 `notes/` dated 记录；Constitution Check 16 条全 Pass（零 Fail / 零 Partial）。本阶段不推进 Feature 状态——权威状态仍为 `Planned`（`069a = Implemented` / `069b = plan 已落盘`）。
- **切片 069b tasks（2026-10-25）**: `/speckit.tasks` 为切片落 `tasks.md`（任务行合计 29：Setup 3 / US1 6 / US2 4 / US3 10 / Polish 6），Tests Mode ON（Constitution Principle IV，8 支红先测试：6 契约 + 2 单元）；51 条款按契约分区各由一行 `[green:]` 认领；三条门禁机器绿——`validate-tasks.py` 0 error / 0 warning、`pre-analyze-check.py --stage tasks` `decision=pass`（errors=0）、`decomposition-check.py --mode tasks` `proceed`（task_count=29 ≤ 40）。零新增 Feature、零废弃；状态保持 `Planned`（`069a = Implemented` / `069b = tasks 已落盘、implement 待启`）。
- **切片 069b implement（2026-10-25）**: `/speckit.implement` 的 Polish 收口落——`tasks.md` 29 行全 `[X]`、零 `[~]`；`verification.md` 逐 SC 记录状态（SC-001 / SC-002 / SC-003 / SC-005 **pass**；SC-004 **unknown**：机器侧 8/8 混合 oracle 落 `execution` 已测，两名互相隔离判定者未执行，证据行 `not-evaluated` + reason，不记达成）；全量契约 + 单元套件 `comm -13` 为空（名字级零 NEW，既有 33 条红逐名保留）；镜像六对 `ok` + 两个编辑面 `cmp` 同字节 + 命令副本 `OK`；条款覆盖 claimed = 51（review-fix F5 追加 C-12 后为 52，见切片 `verification.md` § T029 复跑）、uncovered beyond baseline = 0；结构面 `violations = 3`（零新增）；七个 quickstart 场景全部完成。**父状态列当时仍保持 `Planned`**——该欠报已由 2026-10-25 review-fix F3 纠正（见下条）。
- **Implemented（切片 2/2，2026-10-25 · review-fix F3）**: 069a 与 069b 的切片级 DoD 均满足后，按 `shared/workflow/feature-integration.md`
  的 Pre-Status-Flip 门（四项全过）推进父状态 `Planned → Implemented`；索引行状态列同步改为 `Implemented`，`features.md` 的
  Last Updated 单元格收敛为一行指针（时间 + 切片状态 + 详情路径），叙事留在本文件。父 Feature 到此**没有未实现的切片**；
  `Ready for Review`（review 的 P0/P1 处置闭合后）与 `Completed`（人工验收）均未写。
- **Ready for Review**: 全部 deferred 项解决或豁免且 review 证据产出时由 `/speckit.review` 落。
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

### Slice-aware status (2026-10-24, review F10)

- **索引状态列 = `Implemented`（两个切片均已 Implemented）**：069a 与 069b 都已走完 plan / tasks / implement（069b 的实现收口于 2026-10-25），Pre-Status-Flip 四项全过——`tasks.md` 零 `[ ]`、`deferred_tasks=` 空、每个 SC 有状态行、零未处置 deferred，故按 `shared/workflow/feature-integration.md` 的 owner 协议把索引状态推进为 `Implemented`（2026-10-25 review-fix F3）。此前的 `Planned` 属**欠报**，不是切片未完成。`Ready for Review` 需 review 的 P0/P1 处置闭合后才主张；`Completed` 需人工验收——两者均未写。
- **切片状态另记**：069a = Implemented（`tasks.md` 全 `[X]` + 8 条 SC 状态行，见切片 `verification.md`，已由 `b852f2eb` 合并 master）；069b = **Implemented**（2026-10-25 实现收口：`tasks.md` 29/29 `[X]`、零 `[~]`；切片 `verification.md` 5 条 SC 状态行 = pass 4 / unknown 1（SC-004 两名独立判定者未执行，不记达成）；全量套件名字级零 NEW；镜像字节等同；条款覆盖 claimed=51）。
- **回退说明**：2026-10-24 的 `/speckit.implement` 收口把 Feature 行推进到 `Implemented`（该偏离已在切片 `verification.md` § Fast-fail 披露）。这是**越过父范围的推进**，review F10 判为虚报（父规格里属未规划切片的那部分 FR 与 SC 未闭合），因此本次纠错回退为 `Planned`——它不是状态机里的合法 `Implemented → Planned` 迁移，而是撤销一次本不该发生的推进；上表 Extension slice rule 处理的是「已 Implemented 的 Feature 被扩展」，与本情形（单切片推进父状态）不是同一件事。
- **机制缺口**：canonical state machine 只有 Feature 级状态，没有切片级状态，于是「一个切片闭合」与「整个 Feature 完成」共用一格；改进建议见 review § 5.4 REC-069a-09（`Implemented k/n` 或 `Partially Implemented`），归 `features/<ID>.md` 的 owner 后续采纳，本文件不擅自扩词汇。

- 2026-11-09 consolidation: spec dir(s) archived to `.specify/archive/specs/` — 069a-flow-classification-docs-gates, 069b-isomorphism-migration-metrics (see `.specify/archive/specs/CONSOLIDATION-LEDGER.md`).
