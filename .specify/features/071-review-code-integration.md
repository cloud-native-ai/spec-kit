# Feature Detail: Review 命令与代码评审技能的组合与治理（Review × Code-Review Composition）

**Feature ID**: 071
**Name**: Review 命令与代码评审技能的组合与治理
**Description**: 把既有的 code-review 技能引入 `/speckit.review`，使一次评审运行同时产出过程评审结论与代码评审结论；两段顺序串行、各自成文、各自定级，用一条声明在状态机 owner 里的门禁关系把代码段的 `blocking` 与特性状态转换接上，并用覆盖率回执把"已读全 diff"变成可机械核对的断言。
**Status**: Ready for Review
**Created**: 2026-10-27
**Last Updated**: 2026-10-27（review 阶段：过程段 `review.md` + 代码段 `code-review.md` 两产物落盘，状态 `Implemented → Ready for Review`，REC-071-01…08 同提交登记 `register.md`；细节见 `## Latest Review` 末两条。此前最近一次为 tasks 修复 round 1：`tasks.md` 与修复后的 requirements/contracts 对齐，36 行不变——新义务并入既有行，未新增行；追加条款 **C-74** 认领到回执验证行 T018，coverage 由此 `status: ok`（74/74 认领、beyond frozen baseline 0，未重冻结基线）；按 `notes/remediation-round-1.md` 重写 T002/T021/T030/DoD-4 及受影响行；`validate-tasks.py` PASS、`decomposition-check.py --mode tasks` proceed、`pre-analyze-check.py --stage tasks` pass、`account-clause-coverage.py` status=ok；docs-only，未跑全量套件、不占 baseline/closure 槽；状态保持 `Planned`。此前最近一次为 plan 修复 round 1：analyze 门失败后唯一一轮上游修复的 plan 侧落地——六份契约、`data-model.md`、`research.md`、`quickstart.md`、`feature-ref.md`、`plan.md` 全部对齐 requirements 层裁决；C-1…C-73 编号与语义保留，唯一新义务以 **C-74** 追加而非插入，data-model 追加 V29–V35；`pre-analyze-check.py --stage plan` decision=pass（errors=0，exit 0）、`clause_extract.py` 74 条款（每条带引用组、28/28 FR）、`account-clause-coverage.py` FR 车道 28/28 且 clause 车道仅 `contracts/coverage-receipt.md#C-74` 一项待 tasks 认领；宪法 16 条复验全 Pass；本轮未改框架源/模板/技能/脚本/测试/`tasks.md`，故 mirror 逐对表与实测基线继续有效；状态保持 `Planned`。此前最近一次为 requirements 修复 round 1：analyze 门失败后的唯一一轮上游修复——32 条 findings 全部在需求层落地，六条 HIGH 按 driver 裁决编码为唯一机械读法；`validate-requirements.py` exit 0、`pre-analyze-check.py --stage requirements` pass、`decomposition-check.py --mode plan` proceed；plan-owned 对齐点写入 `notes/remediation-round-1.md` 交下一阶段；同批补记 checklist 阶段 `89daf845`。此前最近一次为 tasks：`tasks.md` 36 行落盘、`coverage-baseline.txt` 冻结、73 条款全部被 `[green:]` 认领；状态保持 `Planned`)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 071（Review 命令与代码评审技能的组合与治理）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 071（Review 命令与代码评审技能的组合与治理）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`/speckit.review` 目前只做一件事：委派 `review-sdd-process` 评审产生该特性的 SDD 过程，明确不评审代码。另一侧，`code-review` 技能已经是一套完整的代码评审闭环（提交前自检、结构化维度审查、六级严重度、合入门禁、脚本化的 diff/意见/汇总），但**没有任何命令引用它**——维护者跑完 `/speckit.implement` 之后拿不到交付代码 diff 的评审结论，是这个入口最大的缺口。

本特性把两者组合起来，但拒绝把它们混成一个东西：过程段与代码段各自保留判定对象、严重度词汇、产物与证据形态；命令只做编排（固定顺序）与指向。整合后新增的默认风险不是"能力不够"，而是**语义污染**——两套严重度被合成一个评分、代码缺陷被当作框架反馈投递、代码评审被拿来替代表达类的读者基准评审。规格 FR-007、FR-017、FR-027 逐条把这三条污染路径钉死。

边界：不重写历史评审报告、不回填历史特性、不新增 `/speckit.*` 命令、不引入新依赖、不新增 intake 存储或第二套聚合；代码段新增的确定性能力（基准解析、覆盖率回执）落在既有脚本实体上。

## Latest Review

- 2026-10-27 `/speckit.requirements`（无人值守）：创建设本 Feature 并在本阶段绑定；`requirements.md` 28 个 FR 定义行 / 7 个 SC / 5 个用户故事；确定性校验 `validate-requirements.py` exit 0（0 error / 0 warning，scanned 230 lines）；大特性拆解门 `decomposition-check.py --mode plan` → `decision=proceed`（fr_count=28 / ceiling=30）；`pre-analyze-check.py --stage requirements` → `decision=pass`（errors=0 / advisories=0）；质量清单 16/16。简报的问题清单已在规格 `## Clarifications` 逐条裁决（顺序两段、特性切片基准、不映射只声明门禁、两产物一目录、降级并标注+覆盖率回执、feedback 三优化点五不变量、技能四项优化、两顶帽子同步面、与过程评审技能的边界改写）。两处流程偏离按 Assumptions 记录：脚手架脚本的分支切换被抑制（阶段子代理不得切分支，编号仍由脚本派生）、特性绑定提前到 requirements 阶段。
- 2026-10-27 `/speckit.plan`（无人值守）：设计制品落盘——`plan.md`（宪法检查 16 条逐条通过，含同作者委派不可用的逐行披露 `(direct read, subagent unavailable)`）、`research.md`（R1–R14，仓库实测依据）、`data-model.md`（13 实体 / 28 条校验规则）、`contracts/`（6 文件 / 73 条款，全部 `md-bold-closed` 规范形态）、`quickstart.md`（8 场景，每条带执行状态与前缀前提）、`feature-ref.md`（绑定、交付面 16 文件、FR 覆盖、披露的 pin 改动）。确定性检查：`pre-analyze-check.py --stage plan` → `decision=pass`（errors=0，20 条 advisory 全部是"待实现的交付物路径"，属预期）；`clause_extract.py` → 73 条款、28/28 FR 被条款引用组覆盖；`account-clause-coverage.py` FR 车道 `uncovered=0`，clause 车道按设计为红（`[green:]` 认领行在 tasks 阶段才产生）。基线复测：`test_expression_gates_doc` 18 passed；含 pin 的五个文件 60 passed；mirror 三方对（22 / 136 / 55 文件）与 per-tool 命令副本均无漂移。状态 `Draft → Planned`（本阶段不落 `Implemented`）。**一处有意变更既有 pin**：`test_review_p1_review_loop.py::test_c15_...` 断言的 `review.md committed` / `deferred item resolved or waived` 两处重复措辞被 FR-008 收敛为对状态机 owner 的引用，故 pin 改为断言 owner 路径 + 断言重复措辞已消失（净增断言，不删义务）；理由与被否决的替代方案见 `research.md` § R5。

- 2026-10-27 `/speckit.tasks`（无人值守）：`tasks.md` 落盘——36 行，按 5 个用户故事分组（Setup 2 · Foundational 1 · US1 6 · US2 4 · US3 5 · US4 5 · US5 5 · Polish 8），Tests Mode ON（Principle IV；模板/文档面按 Principle VII 的 template-only 门判为结构性契约测试），每条新增行为红线先行并在 `notes/red-first-evidence.md` 留痕。**条款分区**：73 条款各由唯一一行认领，且每个契约文件内的条款序号随行序单调递增（T006/T007/T008 认领 C-1…C-16；T013/T016/T017/T018/T031/T035 认领 C-17…C-30；T015/T018 认领 C-31…C-44；T020/T021/T022/T023 认领 C-45…C-54；T025/T026/T027/T030 认领 C-55…C-64；T029/T030/T031/T032/T033/T034/T035/T036 认领 C-65…C-73）——分行的粒度由这条单调约束决定，不是范围扩张。确定性检查：`validate-tasks.py` PASS（0 error / 0 warning，exit 0）；`decomposition-check.py --mode tasks` → `decision=proceed`（fr_count=28 / ceiling=30，task_count=36 / ceiling=40）；`pre-analyze-check.py --stage tasks` → `decision=pass`（errors=0，42 条 missing-path advisory 全部指向六个待建契约测试文件与 `tests/fixtures/review_git_repo.py`）；`account-clause-coverage.py` → **status=ok，exit 0**（claimed clauses 73、uncovered beyond baseline 0、FR 28/28）——plan 阶段按设计为红的 clause 车道，在认领行存在后转绿。`coverage-baseline.txt` 在本阶段冻结（首次全树核算时机，非首次全绿）：495 names / 191 文件 / base-sha `59f3bda6`。状态**保持 `Planned`**：规范状态机没有 tasks 侧取值，`Implemented` 归 `/speckit.implement`。

- 2026-10-27 `/speckit.checklist`（无人值守，提交 `89daf845`）：`checklists/requirements.md` 16/16 全通过；`checklists/review-composition.md` 40 项（13 PASS / 27 FAIL），FAIL 全部为发现型，逐条在随后一轮 analyze 里被处置（26 条升为 finding、1 条判为 covered-by）。该阶段不产生状态转换（`Planned → Ready for Review` 的条件要求实现已完成），状态保持 `Planned`；此前本登记面漏记该阶段，于 2026-10-27 的修复轮补记。

- 2026-10-27 `/speckit.analyze`（无人值守，只读）与随后的 **requirements 修复 round 1**：analyze 报告 `GATE: CRITICAL=0 HIGH=6`（32 findings：HIGH 6 / MEDIUM 22 / LOW 4），gate 判 `upstream-repair-required`，本轮是规则允许的唯一一轮上游修复。需求层落地要点：**收尾摘要不再是可核验载体**（唯一载体为过程报告代码段小节 + 本文件的 `## Latest Review` 记录条目，FR-019/FR-012）；**代码路径谓词交给 `code-review` 技能的确定性脚本**（含 `--code-paths` 覆盖，FR-003 不复制清单）；**评审区间 `base..head` 且 head 在运行开始时解析一次**（head 来源与 trunk 识别顺序闭合，FR-004）；**未提交范围披露为设计上的双载体**（FR-005/FR-011）；**门禁改为存在性判定**（只读当前记录，删除「未清除/清除」语义，FR-008、SC-004）；**恰好一个既有断言变更被授权**（`test_review_p1_review_loop.py::test_c15_...` 重写为断言 owner 路径 + 重复措辞消失，净增断言，理由即本段，FR-027）。同批修复：回执退出码字母表 `0/1/2`、跳过理由五值闭合集、空 delta 前置于回执判定、SC-003 禁用表述四值闭合清单、模式选择加 TTY 条件（agent 即便有 `delta` 也走文本模式）、每次运行的单元普查为三个、归档时间戳 `YYYYMMDDTHHMMSSZ` 与首次运行归档值、红先行义务与「无 NEW drift」相对判据、Shared Strings 消费列改指真实六份契约与 `data-model.md`；Shared Strings 由四行扩为十行。确定性检查：`validate-requirements.py` exit 0（0 error / 0 warning，35 定义行、10 shared strings）、`pre-analyze-check.py --stage requirements` decision=pass（errors=0）、`decomposition-check.py --mode plan` decision=proceed（fr_count=28）。本轮未改任何 plan-owned 制品（`plan.md` / `research.md` 除两处事实纠错 / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md`），其对齐清单见 `notes/remediation-round-1.md`；状态保持 `Planned`。

- 2026-10-27 `/speckit.plan` **修复 round 1**（driver 明确授权的实质修订；唯一允许的一轮）：把 requirements 层裁决与 `notes/remediation-round-1.md` 的工单对齐到全部 plan-owned 制品——`contracts/` 六份（A-01 收尾摘要退出载体 C-14/C-52/C-53；A-02 代码路径谓词归技能脚本 C-7/C-30；A-03/A-10 head 绑定运行开始 + base 三档与 trunk 闭合顺序 C-18/C-21；A-04 未提交披露双载体 C-9/C-44；A-05 门禁存在性判定 C-37/C-38/C-46；A-06 pin 单点授权 C-64/C-67；A-12 退出码 `0/1/2` C-34/C-35；A-13 跳过理由五值 C-36；A-15 禁用表述归 SC-003 C-23；A-16 模式选择加 TTY C-22；A-17 覆盖率同名消歧 C-63；A-18 checklist 条件发起方 C-48；A-19 halt-and-report 与 `blocking-unresolved` C-51；A-20 单元普查三个 C-58/C-59；A-21 `## Latest Review` 载体 C-13；A-22 时间戳/同秒处置/首运行 `none` C-12；A-26 非交互四步 C-17；A-29 计数唯一来源 + 相等性断言 **新增 C-74**；A-33 基准来源入封闭清单 C-9）、`data-model.md`（E1/E3–E13 与新裁决一致，V6/V9/V12/V20/V22/V24/V25 改写，V29–V35 追加）、`research.md`（R2 head 与 trunk、R3 TTY、R4 退出码与跳过理由、R5 pin 授权、R6 `YYYYMMDDTHHMMSSZ` 并与脚本既有 `%Y%m%d-%H%M%S` 形态消歧、R7 四步、R8 内容清单、R9 三个单元、R11 逐组红先行；保留 A-30/A-31 的事实纠错）、`quickstart.md`（A 补 head/trunk 前提、B 双载体与计数抄写、C 谓词依据与「非 `run` 不建记录」、D 补 no-TTY 用例、E 退出码字母表与非法理由、F 法定跳过理由字面量、G 存在性门禁与 `blocking-unresolved`、H 三个单元）、`feature-ref.md`（交付面、FR/SC 映射含 C-74、pin 授权与偏离披露）、`plan.md`（Summary、设计概览 §2–§7、Task Budget 说明、风险 R-03 改写与 R-13…R-16 新增、宪法复验、Mirror 说明、Phase 1 计数、Plan Change Log）。条款 ID 纪律：C-1…C-73 编号与语义不变，逐条改动记入各契约的 `## Amendment log — remediation round 1`（附 finding id），唯一新义务以 C-74 追加、未重编号、未打乱既有 `[green:]` 引用。确定性检查：`pre-analyze-check.py --stage plan` → decision=pass（errors=0，43 条 advisory 全为待建测试/夹具路径，exit 0）；`clause_extract.py` → 74 条款（16+14+15+10+10+9），每条均有非空引用组、28 个 FR 被引用；`account-clause-coverage.py` → FR 车道 28/28 uncovered=0 pass，clause 车道 496 uncovered 中**仅 1 项 beyond baseline**（`contracts/coverage-receipt.md#C-74`，待 tasks 阶段认领；exit 1 属预期，清单见 `notes/plan-remediation-round-1.md`）；宪法 16 条逐条复验全 Pass（无 ❌/⚠，故无 Complexity Tracking 行）。本轮未改任何框架源、模板、技能、脚本、测试或 `tasks.md`，故 `plan.md` § Mirror Obligations 的逐对表与实测基线继续有效，且未重跑 mirror/回归（重测未变的树只产出重述的数字）。状态保持 `Planned`。

- 2026-10-27 `/speckit.tasks` **修复 round 1**（analyze 门失败后的上游修复，第 1 轮、也是唯一一轮）：把 `tasks.md` 与修复后的 requirements/contracts 对齐，**36 行不变**——凡修订后新增的可验证义务都并入既有行承载，未新增任务行。①追加条款 **C-74**（回执字段块是四项计数的唯一来源 + 三处一致性的相等性断言）认领到回执验证行 **T018**，使 clause 分区由 73 变 74 且仍「一条款一行」：`account-clause-coverage.py` 由此 `status: ok`（claimed 74、uncovered beyond baseline 0、FR 车道 28/28），**未重冻结基线**来掩盖认领缺失。②按 `notes/remediation-round-1.md` 重写 **T002/T021/T030/DoD-4** 与受影响行：T002 成为 SC-006 唯一的名称级比较锚点且不得重采；T021 明确 `/speckit.checklist` 是**条件发起方**（implement 之后才发起并引用同一 owner 判据、之前不发起不报错不补造），并同批检查 `templates/commands/checklist.md` 的第三处提及只许指路不许复制判据；T030/DoD-4 改为援引 **FR-027 的单点授权**（非先例、保留主体、净增断言、理由须声明在特性详情评审记录条目）。③其余新义务落位：head 绑定运行开始与 trunk 识别闭合顺序（T011/T012/T013/T010）、代码路径谓词与 `--code-paths`（新增 `triage` 子命令落 T011，空 delta 前置判定）、三值适用性与记录存在性分工（T006/T008/T012）、门禁**存在性判定**（T019/T020/T022/T023，并清掉 T017/US4/Notes 里残留的「unresolved/清除」措辞）、回执退出码 `0/1/2` 与跳过理由五值（T014/T015/T018）、模式选择双条件与 no-TTY 用例（T010/T016/T018）、归档时间戳 `YYYYMMDDTHHMMSSZ` 与同秒处置（T012/T010）、每次运行单元普查**三个**（T024/T025/T026/T028）、逐组红先行四字段（Tests 段 + T029）、镜像「无 NEW drift」相对判据（T033）、回执计数与报告小节/特性详情条目的三处相等性（T007/T014/T015/T018）。④同批修正三处实测前提（这是纠正而非新裁决）：Shared Strings 4→**10**、契约条款 73→**74**（提及计数 209→**278**，仍在表里保留两读以免被误判为漂移）、transition 面改为实跑结果（`templates/commands/checklist.md:36` + `shared/workflow/feature-integration.md:37/38`；owner 行是表格形式不含箭头字面量，此前把 owner 记为 grep 命中不准确）。确定性检查：`validate-tasks.py` PASS（0 error / 0 warning，exit 0）、`decomposition-check.py --mode tasks` decision=proceed（task_count=36 ≤ 40、fr_count=28 ≤ 30）、`pre-analyze-check.py --stage tasks` decision=pass（errors=0，43 条 advisory 全为待建测试/夹具路径）、`account-clause-coverage.py` status=ok。docs-only：未跑全量套件，E2 baseline 与 closure 槽均未占用；状态保持 `Planned`（转 `Implemented` 属 `/speckit.implement`）。
- 2026-10-27 `/speckit.implement`（无人值守）**part 7a — Polish 前半（T029–T033）**：①**T029 逐组确认红先行**——六组各按 C-66 四字段（命令行、真实输出、退出码、失败计数）机械提取，24/24 字段齐备（`test_review_code_composition` 1/26-of-31、`test_review_docs_isomorphism` 1/4-of-9、`test_code_review_skill_contract` 1/38-of-39、`test_coverage_receipt` 1/19-of-20、`test_status_gate_owner` 1/24-of-32、`test_review_feedback_boundary` 1/19-of-30），无一组缺记录、无一组"无法变红"（逐组列出红时已绿的回归/负向半边及该组的自证用例），故 fast-fail finding 为 **0 条**。②**T030 单点授权的 pin 变更落地**（本 Feature 唯一被授权的既有断言变更，非先例）：`test_review_p1_review_loop.py::test_c15_review_owns_the_ready_for_review_transition` 保留主体（`/speckit.review` 行存在且命令拥有该转换，并新增行唯一性断言），停止要求 T021 已删除的重复判据措辞，改为**负向断言**（`review.md committed` 与 `deferred item resolved or waived` 必须缺席）并**正向断言**该行引用 `templates/feature-details-template.md` 及 `Canonical Status State Machine` 小节；断言数 3 → 7（净增 4，无义务被删）。结果 `1 failed, 9 passed` → `10 passed`（exit 0）。理由即本条目，被否决的替代方案见 `research.md` § R5。③**T031 组合面文档落位**（C-68 的三处）：`docs/reference/commands/review.md` 重写为组合面（两段与固定顺序、两产物与存在性规则、三值适用性、两套严重度不映射、覆盖率回执、反馈边界、指向状态机 owner），`review-sdd-process` 的 `description`/`## Boundaries` 与 `code-review` 的 `## Overview` 边界段改写为"判定对象不同、由 `/speckit.review` 按固定顺序组合"，"两者互不相关、务必分开"在框架源中已不存在（`grep 'No overlap\|互不相关\|keep the two separate' skills/ templates/ shared/` exit 1）。两处翻转：文档同构 `5 failed, 4 passed` → `9 passed`；技能契约整档 `1 failed, 38 passed` → `39 passed`。④**T032 镜像写入**：`sync-mirrors.py --write`（templates 2 文件 / skills/internal 4 文件 / shared 1 文件）+ `regen-command-copies.py`（4 个 per-tool `speckit.review` 副本），源码仍是唯一编辑面。⑤**T033 镜像核验**：`--check --only templates` = `ok (22 files)`、`--only skills/internal` = `ok (136 files)`、`--only shared` = `ok (55 files)`、per-tool `OK: all per-tool command copies match`，四项与 T001 冻结计数逐个相等 → 判据为**无 NEW drift**（不是绝对全绿：全树 check 仍余一条与本特性无关的 `skills/external/improve-skills/references/loop-playbook.md` DIFF，即 `baseline-failed.txt` 第 13 行那条既有失败的残量，已按"特性范围同步不拖入无关漂移"处理）。**一处就地纠正（已披露）**：编辑 `skills/internal/review-sdd-process/SKILL.md` 使 C-5 冻结哈希断言转红（该文件是 manifest 条目但未在允许清单内），按该测试自带的 `ALLOWED_POST_BASELINE_CHANGES` 机制追加第三条声明条目（reason 指向 FR-025/C-29，markers 为 `judgment object` / `fixed order`），并跑两个负向控制证明守门仍有效（删 marker → 断言红；删条目 → drift 红）；未重冻结 manifest，未改任何既有断言。定向集（六个新套件 161 passed；pin 10 passed；`-k c5` 3 passed；expression_gates_doc 18 passed；镜像邻接 1 failed / 77 passed，唯一红为基线条目）——未跑全量套件，E2 baseline 与 closure 槽均未占用；状态保持 `Planned`（`Implemented` 仍待本阶段收尾门通过）。

- 2026-10-27 `/speckit.implement` **收尾（part 7b）与 `Planned → Implemented`**——**本条由 review 阶段同趟补记**：implement 的收尾提交 `9b45a1b2` 写了 `verification.md`、`tasks.md` 的 DoD Status 与 `notes/`，但没有写本载体与 `features.md` 的状态单元格，于是 DoD 已满足（36/36 行 `[X]`、零 `[~]`、`verification.md` 每条 SC 一行：五 `pass` 绑定 SHA-256 校验过的证据、两处诚实 `partial`——SC-001 的流程报告半边与 SC-006 的全量名称比对槽）而状态仍停在 `Planned`。按状态机 `| Planned | Implemented | /speckit.implement |` 该转换在 DoD 满足时是必定义务，记录意图只有一种读法，故本阶段就地补记并在 `review.md` F4 保留 finding（空缺的不是这一次补记，而是能发现它的检查）；不补记则链条会从 `Planned` 直接跳到 `Ready for Review`，跳过合法行。收尾证据：引用，as-of 2026-12-15，source: .specify/specs/071-review-code-integration/verification.md；closure set 221 passed / 0 NEW names（六新组 161 + 五邻接 60），镜像 22 / 136 / 55 无 NEW drift，`validate-tasks.py` PASS 36/36，`account-clause-coverage.py` ok（74 认领 / beyond baseline 0 / FR 28/28）。

- 2026-10-27 `/speckit.review`（无人值守，两段固定顺序，run `r20261027T061144Z-a3ec`）——**过程段**（`skill:review-sdd-process`）产出自包含报告 `.specify/specs/071-review-code-integration/review.md`：8 条 finding（P0 0 / P1 4 / P2 4；Command Prompt 1、Automation 2、Workflow 3、Documentation 2），逐条带原文引证与具名修复目标，REC-071-01…08 已同提交登记 `register.md`。**代码段**（`skill:code-review`，非交互四步）：`triage=run`（11 个代码路径）；`base=e57052ef`（`base_source=feature-first-commit`）`head=9b45a1b2`；`renderer: text`（渲染器已安装但 stdout 非 TTY——两条件规则）；覆盖率回执 changed 169 / judged 11 / skipped 158 / gap 0，段裁决 `not-evaluated`（C-37：跳过数 158 > 0，跳过不计覆盖信用），门禁 `allow`（0 `blocking`、5 `important` 且逐条已在记录内作答）；记录 `code-review.md`，归档 `none`（首次运行）；未提交范围 5 个路径已在记录与 `review.md` § 2.1 双处披露且不作结论。**状态转换**：三条件齐备（零 `[~]`、评审证据已产出、当前记录零 `blocking`）→ `Implemented → Ready for Review` 于两段完成、两产物落盘后判定一次，本阶段落地。

## Key Changes

1. **命令编排两段（顺序固定）**：过程段（`review-sdd-process`）无条件在前，代码段（`code-review`）在后；命令模板只做编排、适用性判定与指向，不内联任一技能的方法论。
2. **代码段适用性三取值**：运行 / 不适用 / 不可评估，均为显式记录并附依据或原因；取消"静默跳过"这一第四种形态。
3. **特性切片基准**：代码评审对象 = 本特性已提交代码 delta；基准按"显式 > 本特性 `requirements.md` 首次提交的父提交 > 与默认主干的合并基点"解析，不依赖脚本内置的分支名默认值；工作树改动默认排除并披露。
4. **两套严重度不映射，只声明一条门禁关系**：当前代码段记录含 `blocking` 条目即阻断 `Implemented → Ready for Review`（存在性判定，本特性不定义「清除」动作或「已清除」状态），`important` 要求逐条回应但不阻断；条件写在自称权威的状态机转换表里，其余位置引用它。
5. **覆盖率回执作为"已读全 diff"的唯一证据**：回执的文件集必须等于该次 delta 的变更文件集，逐文件带裁决；缺口以退出码 1 报出、不可评估以退出码 2 报出（字母表闭合为 `0/1/2`），代码段不得给出通过。回执字段块是四项计数的唯一来源，过程报告小节与特性详情条目一律抄自它。
6. **渲染器缺失不再即停，改为降级并标注**：文本模式下照常评审，记录标注渲染模式，且不得声称做过渲染式可视化评审——把"必须用某个工具"换成"不得声称未做的事"。模式选择条件恰为两个：渲染器可用**且**标准输出为 TTY 才渲染，故 agent/非交互调用即便有 `delta` 也走文本模式。
7. **feedback 通道分层**：只有框架自身摩擦可入库，代码缺陷留在代码段记录里；嵌套执行时命令与两个被委派技能（`skill:review-sdd-process`、`skill:code-review`）各自记录，普查为三个单元；063 的建议登记与自省入口、零自动传输等不变量原样保留。
8. **任务/技能边界改写为可判定形态**：两个评审技能各自声明判定对象与"由命令组合"的关系，删除"互不相关"这一在组合后为假的表述。

## Implementation Notes

- 框架源是唯一编辑面（`templates/`、`skills/`、`shared/`、`scripts/`、`docs/`、`tests/`）；`.specify/` 运行时副本与各工具命令副本由既有再生成/镜像同步脚本产出，不手改。
- 既有表达类评审面契约（评审按读者基准判定、MUST NOT 复用代码评审对象）不得被删除或弱化；代码段是**附加**段，表达类特性无代码 delta 时记不适用。（FR-027）
- probe 注册面本特性预期不改（review 与 code-review 的收尾面均已注册）；若落地时确有注册变更，先重编译再同步，不手改编译面。
- 已观察到的既有事实重复：`Implemented → Ready for Review` 的判据措辞在状态机转换表与特性集成协议中各有一份且措辞不一致；本特性把后者收敛为对前者的引用（FR-008），属"把复制改成引用"而非"把措辞改到一致"。
- 编号与脚手架：编号由项目脚本派生（071）；脚本的 `git checkout -b` 被抑制（无人值守阶段规则禁止阶段子代理切换分支），规格目录与初始文件仍由该脚本产出。
- 范围排除：不重写历史评审报告、不回填历史特性、不新增 `/speckit.*` 命令、不引入新依赖。

## Future Evolution Suggestions

- 在积累若干次实际运行后，评估代码段是否需要一个可被 `/speckit.analyze` 消费的稳定摘要形态（当前刻意排除在文档可用清单之外）。
- 若状态机需要更多"段级门禁"（例如过程段 P0 也阻断转换），优先扩展状态机 owner 的单一声明，而不是在命令里再写一份判据。
- 覆盖率回执的字段是否足以支撑覆盖率类指标（例如按文件的评审密度），等真实运行数据出现后再定，避免现在造指标。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/071-review-code-integration.md

## Status Tracking

- **Draft**: `requirements.md` 存在并通过确定性校验与拆解门，Feature 已登记。
- **Planned**: `plan.md`、`data-model.md`、`contracts/`、`quickstart.md` 齐备且宪法检查无未论证的 Fail。
- **Implemented**: `tasks.md` 零 `[ ]` 行（全 `[X]` 或 `[~]`），`verification.md` 为每条 SC 记录状态行。
- **Ready for Review**: 延后任务全部解决或显式豁免，且评审证据已产出（含代码段裁决与覆盖率回执）。
- **Completed**: 最终验收。

### Canonical Status State Machine (single source of truth)

转换表的权威版本在 `templates/feature-details-template.md` § Canonical Status State Machine；本节不复制其判据，只指出本特性的状态当前位置。

当前：`Ready for Review`（`Planned → Implemented` 随 implement 收尾落地，`Implemented → Ready for Review` 由本阶段按 owner 判据判定后落地；两行均见 `## Latest Review`）。

计划阶段的关键设计落点（细节归规格制品，此处只记索引）：

- 交付面共 16 个文件：命令模板 1、模板 2、共享协议 1、两个技能的正文/脚本/参考 4、命令参考页 1、契约测试 7（新建 6 + 更新 1 个既有 pin）。
- 契约条款编号 C-1…C-73，按 `shared/definitions/contract-clause-definitions.md` § 3 的规范形态书写；FR 引用组覆盖 28/28。
- 三条最容易被后续阶段做错的边界已写成条款：回执缺口的非零退出（C-34）、跳过不算覆盖信用（C-36–C-38）、合入门禁只由显式记录文件判定（C-27）。
- 唯一有意的既有 pin 变更与同作者分析门的降级路径已在 `research.md` § R5 / § R12 披露。
