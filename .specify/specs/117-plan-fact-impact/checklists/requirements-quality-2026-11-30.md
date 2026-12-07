# Requirements-Quality Checklist: Plan Fact Impact Sweep & Expected Artifact Set — 计划期事实影响清扫与预期制品集（checklist 阶段）

**Purpose**: 检验 Feature 117 需求文本（12 FR / 6 SC / 4 Shared Strings / 4 契约 43 条款）在 plan 与 tasks 之后的**写作质量**——事实影响清扫的完备性与可判定性（事实类别、测试树范围、完整命中、零命中读数、可复跑前提、双钉镜像）、命中分类与 re-pin 边界（pinned 定义、node id 条件、重叠命中、断言形态）、tasks 派生覆盖的承载者与动作语义、预期制品集的成员闭集与检查点时点、生命周期目标与 `none` 分支、特性详情投影的零复制边界与 affected 计数张力、稳定性包含性声明的基线/自指/遗漏面、非功能中立性，以及每条 FR/SC 的可测量性与追溯。每条都是对需求文本（或它点名的 owner 行 / plan 前提）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-11-30
**Feature (Requirement Scope)**: `117-plan-fact-impact` → Feature 117（`.specify/features.md` 行 117 当前 `Planned`；本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol 不发起 `Implemented → Ready for Review` 迁移，也不制造代码段结论）
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-11-30，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-requirements-validator.txt`）：`status: ok`，**193 行 / 18 definition rows / 4 shared strings / 0 error / 0 warning**；程序计数（`../test-evidence/checklist-spec-readings.txt`）：**12 FR**（FR-001…FR-012）、**6 SC**（SC-001…SC-006）、**4 STR**（STR-001…STR-004）、**7 条 A 裁定**（A-01…A-07）、**3 个用户故事**、**8 条 Edge Cases**、**4 行 Runtime Stack**（RS-001…RS-004）、**3 段 Clarifications 会话**（requirements / clarify / plan）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（8 行 Execution Premises EP-001…EP-008；§ Fact Impact Sweep；§ Project Structure › Expected Artifact Set 38 成员）、[../data-model.md](../data-model.md)（10 实体 E-1…E-10 / 4 验证规则 V-1…V-4 / 12 不变量 I-1…I-12）、[../contracts/](../contracts/)（**4 文件 / 43 条款**：fact-impact-sweep C-101…C-112（12）/ expected-artifact-set C-201…C-214（14）/ planned-delivery-projection C-301…C-307（7）/ plan-stage-workflow C-401…C-410（10））、[../quickstart.md](../quickstart.md)（7 场景 S-0…S-6）、[../tasks.md](../tasks.md)（33 任务行；§ Plan-Derived Coverage 38 成员；43 条款逐条恰认领一次）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定——需要决定「本需求集能否放行到 analyze / implement」的框架维护者与 SDD 流程操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 analyze / implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」而放行；(3) 哪些项因判据依赖尚未落地的机制而保持 `not_evaluated`。按条末的 `[Req §…]` / `[contracts §C-NNN]` / `[data-model §…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报的两大 P1 簇（事实影响清扫 US1/FR-001…FR-004；预期制品集与 tasks 覆盖 US2/FR-005…FR-008）加 P2 投影（US3/FR-009）与稳定边界/可测量性；Depth = **Standard**（默认深度；阶段简报已使意图明确，未升深）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题按「无人值守且简报已预答」跳过，默认值与理由记录于此。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` 由本无人值守 SDD 线内的独立阶段执行体撰写，本执行体未曾撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「作者不同」分支，门不触发，未派发 fresh-context 检测代理（与 Feature 108 checklist 阶段 2026-11-26 的读法一致）。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / STR / A / 用户故事 / 边界案例 / RS / 条款 / 任务 / EP / 实体 / 场景 / 成员计数）均以程序读数当场取证，见 Notes。
**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / plan 前提）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。

## 一、事实影响清扫的完备性与可判定性

- [ ] CHK001 - 清扫的「事实类别」入口是否封闭且有判据：FR-001 要求「每类事实」至少覆盖 token/字面量、计数/数字、措辞/短语，QA-1 允许作者识别「同类可钉事实」——这个扩展面的边界（何种事实与三类同 kind）与多重归类（同一字面量同时是 token 与计数）的记账读法是否写明？[Clarity, Req §FR-001, Req §Clarifications Session 2026-11-30（requirements）QA-1, data-model §V-1]
- [ ] CHK002 - 「pinned 测试 / pinned 文本 / re-pin 行」是否被定义或指向 owner：全部义务依赖「测试钉住某事实」这一谓词，但需求正文未给出「pinned」的可判定定义（断言包含该字面量？断言失败即算？），也未指向定义 owner——评审者能否仅凭需求文本判断一个测试是否 pinned？[Ambiguity, Req §FR-003, Req §Overview, data-model §E-3/E-4]
- [ ] CHK003 - 「测试树范围」是否有缺省规则：FR-001 要求每条事实记录「测试树范围」，A-04 只把本仓范围钉为 `tests/`——对任意仓库，测试树是否包含 fixtures、conftest、测试数据与其他测试入口目录？作者未声明范围时是否存在缺省（还是必须逐条声明）？[Completeness, Clarity, Req §FR-001, Req §A-04, plan §Fact Impact Sweep Scope]
- [ ] CHK004 - 「完整命中结果」的计量单位与完备判据是否量化：FR-002 要求「完整命中结果」并把未执行/未记录/不可复跑排除在清扫之外，但未定义命中按什么单位计量（逐行/逐处/逐文件）与读者如何独立核对「完整」；data-model I-6 以「按事实计数一致」给出一种读法，需求层是否应采纳或点名？[Measurability, Gap, Req §FR-002, data-model §E-2/E-3, data-model §I-6]
- [ ] CHK005 - 零命中读数的形态是否可区分于「未搜索」：FR-002 与边界案例要求「显式零命中读数」，但未规定其形态（固定字面量、语句还是结构化字段），也未说明逐事实零命中与整段零命中是否同形——`no hits` 已作为投影段（FR-009）的字面量，清扫段是否必须使用同一字面量？[Clarity, Ambiguity, Req §FR-002, Req §FR-009, Req §Edge Cases, data-model §E-1]
- [ ] CHK006 - 可复跑性的前提是否在需求层成文：SC-001 要求「记录的命令重跑得到同一命中集」，而「repo 根相对路径 + 确切命令形态」只出现在契约（C-111）与 data-model（V-2、I-2）——需求层是否应把可复跑的前提（路径基准与命令形态）写成义务，否则 SC-001 的复算依赖下游补全？[Gap, Consistency, Req §FR-002, Req §SC-001, contracts §C-111, data-model §I-2]
- [ ] CHK007 - 零事实特性的「候选事实类别」是否可判定：边界案例要求「特性不改任何可钉事实：清扫仍列出候选事实类别与零命中读数」——「候选类别」是否就是 V-1 的三类（或作者判定相关的任意类别）？该情形下清扫段是否必须非空、每条候选各一条记录？[Clarity, Edge Cases, Req §Edge Cases, Req §FR-001, data-model §V-1]
- [ ] CHK008 - 「源与镜像双钉」中的「镜像」是否有定义或 owner：边界案例要求同一事实在源与镜像两处钉住时逐处列出并覆盖两侧 re-pin，但需求层未定义哪些文件对构成「镜像」、由谁声明——RS-004 只把镜像机制归于既有 `sync-mirrors.py` 对；对未使用该机制的仓库该义务是否为空？[Dependency, Clarity, Req §Edge Cases, Req §RS-004]

## 二、命中分类与 re-pin 边界

- [ ] CHK009 - `affected` / `coincidental` 的判定判据是否唯一：FR-003 把 affected 定义为「其断言 MUST 被 re-pin」、coincidental 定义为「具名理由说明无需改动」——对一个引用 token 但断言并不钉住它的测试，判据是否给出唯一读法？「具名理由」的最低充分性是否规定？[Ambiguity, Clarity, Req §FR-003, data-model §E-3]
- [ ] CHK010 - node id 条件「可被运行器选择时」是否可判定：FR-003 要求 locator「可被运行器选择时含 node id」——谁判定「可被选择」、依据哪套运行器语义、不可选择时的最小 locator 形态是否写明？[Clarity, Req §FR-003, data-model §V-2]
- [ ] CHK011 - 重叠 pattern 的记账是否封闭：同一处文本被两条事实的 pattern 同时命中时，是否在两处都列出？「任何命中 MUST NOT 被静默丢弃」与「每个事实的命中数等于其条目数」（data-model I-6）在跨事实重叠下如何同时成立？[Consistency, Edge Cases, Req §FR-003, data-model §I-6]
- [ ] CHK012 - 「当前 pinned 文本」与「预期 re-pin 行」的形态是否量化：FR-003 要求 affected 条目携带两者，但未规定是完整断言行、片段还是任意文本——SC-001 的「附当前断言与预期 re-pin 行」如何机械核对「行」这一形态？[Measurability, Req §FR-003, Req §SC-001, data-model §E-4]
- [ ] CHK013 - SC-001 的「漏报 0」是否可独立复算：fixture 植入的事实与命中是否被要求逐条登记（植入清单），使「枚举全部命中」拥有可核对的分子/分母，而不是以 fixture 实现自述为准？[Measurability, Gap, Req §SC-001, Req §User Story 1 Independent Test]
- [ ] CHK014 - SC-002 的两半是否都有测量方法：「新增任务行为 0」与「计划外 re-pin 为 0」中，Measurement Sources 只给出名称级失败集比较作为「计划外 re-pin 的身份证据」——任务行增量的比较基准（tasks 的前后版本？声明成员差集？）在需求层是否写明？[Measurability, Req §SC-002, Req §Measurement Sources]

## 三、tasks 派生覆盖的承载

- [ ] CHK015 - 「tasks 生成 MUST NOT 判完成」的判定者与可观测证据是什么：FR-004/FR-008 把未认领/未覆盖定义为不得判完成，但「判完成」是生成器自检、既有校验器 verdict 还是新门禁？Out of Scope 排除新门禁，则该 MUST NOT 的承载者（模板文本经 create-tasks 读取？）与证据形态在需求层是否成文？[Ambiguity, Consistency, Req §FR-004, Req §FR-008, Req §Out of Scope, contracts §C-211]
- [ ] CHK016 - 「owning 任务行」的判据是否可判定：FR-008 要求每个成员映射到「至少一个 owning 任务行（映射动作 = 生产、更新或执行其 re-pin）」——仅提及路径而不执行动作的行是否算 owning？一行认领多个条目（多对一）是否合法？[Clarity, Req §FR-008, contracts §C-210, data-model §E-9]
- [ ] CHK017 - 已由上游阶段产出的成员如何映射：预期集包含 plan 阶段已产出的成员（plan.md、research.md、contracts 等）与 tasks.md 自身——「生产」动作已发生，FR-008 的动作闭集是否允许「生产已发生」的会计行？若不允许，需求是否与 SDD 阶段交付事实相矛盾？[Gap, Consistency, Req §FR-008, Req §FR-005]

## 四、预期制品集声明

- [ ] CHK018 - 「标准 spec 阶段成员」集合是否有 owner 或闭集：FR-005 把标准成员列为第一类，但需求未定义哪些制品属于标准成员、也未给出 owner 指针（A-03 只把派生规则 owner 钉住）——模板落在任意仓库时，「无遗漏」以什么为分母判定？[Gap, Dependency, Req §FR-005, Req §A-03, quickstart §Scenario 2]
- [ ] CHK019 - 「plan 检查点」与「plan 定稿前」是否同一可观测时点：FR-005 说预期集「在 plan 检查点前定稿」、FR-010 说清扫「在 plan 定稿前执行」、预期集「在 plan 检查点定稿」——三个措辞指向阶段结束、完整性门还是完成报告？需求是否给出定义或 owner？[Ambiguity, Consistency, Req §FR-005, Req §FR-010]
- [ ] CHK020 - 成员的删除语义是否被刻意排除：FR-005 只枚举「将创建或修改的每个制品」，action 闭集为创建/修改——一个特性删除既有文件时，该删除是否进入预期集？若刻意排除，需求是否明说，使 review 分母对该类变化有交代？[Coverage, Gap, Req §FR-005, data-model §E-6]
- [ ] CHK021 - 缩减集理由的充分性是否有下限：FR-005 要求「逐项给出省略理由」，但未规定理由形态（指向决策/上游裁定/自由文本）——评审者凭什么判定理由成立而非敷衍？[Clarity, Req §FR-005, Req §User Story 2 scenario 2]
- [ ] CHK022 - review 侧「集合外成员」的读法是否唯一：US2 场景 5 要求 review 读取 plan 后「不产生集合外成员」，而 Overview/FR-006 规定派生规则是「stage 规则 ∪ plan 声明」——「集合外」是相对 plan 声明（则与并集规则冲突）还是相对并集（则需定义并集上界）？[Ambiguity, Conflict, Req §User Story 2 scenario 5, Req §FR-006, Req §Overview]
- [ ] CHK023 - 「清扫命中的每个 pinned 测试文件」入集范围是否明确：FR-005/US2 写作「清扫命中的每个 pinned 测试文件」，data-model I-8 的读法是「每个 recorded as affected 的文件」——含 coincidental 命中的文件是否入集？两类在需求层是否被区分？[Clarity, Consistency, Req §FR-005, Req §User Story 2 scenario 1, data-model §I-8]
- [ ] CHK024 - 成员字段的闭集是否在需求层声明：FR-005 要求记录「路径、类别、创建或修改」，但类别闭集（standard-spec-stage / feature-delivery / pinned-test / lifecycle-target）与「整文件、repo 相对、唯一」的路径规则只在 data-model V-3/V-4——需求是否必须点名该闭集，否则 SC-004/SC-005 的分母不可复算？[Gap, Measurability, Req §FR-005, Req §SC-005, data-model §V-3/V-4]

## 五、生命周期目标与缩减集

- [ ] CHK025 - 「仓库声明的标准生命周期目标」的检测规则是否可判定：FR-007 以「当仓库声明…（例如 closure registry）」为触发，但未规定作者如何判定「有声明」（搜索面、证据形态、多目标并存时全列还是择一）——`none` 与「漏检」在需求层如何区分？[Ambiguity, Gap, Req §FR-007, Req §Edge Cases]
- [ ] CHK026 - 本仓的 lifecycle target 读数是否进入需求正文：QA-9 把本仓目标裁定为特性注册表 + 绑定详情（注册规则 owner：`shared/workflow/feature-integration.md` § Feature Binding Rules），但 FR-007 正文只给「例如」而未点名本仓读数——该读数是否应在 FR-007 或 A-05 正文点名（而非仅在 Clarifications），使 plan 的「标准成员」义务有需求级依据？[Completeness, Consistency, Req §FR-007, Req §A-05, Req §Clarifications Session 2026-11-30（clarify）QA-9]
- [ ] CHK027 - `none` 读数的形态与落点是否量化：FR-007 要求「明写 `none`」、边界案例规定沉默不得读作 `none`——`none` 的字面形态（代码格式？字段？）与落点（[[STR-002]] 段内何处）是否定义？[Clarity, Req §FR-007, Req §Edge Cases]
- [ ] CHK028 - SC-004 的三类 fixture 判定是否各有正交判据：「tasks 含其注册行」的「注册行」形态、「每项省略理由存在且 tasks 无对应行」的核对方法、以及反空真腿（标准集与缩减集都须被接受）是否在需求层量化？[Measurability, Req §SC-004]

## 六、特性详情投影

- [ ] CHK029 - `affected` 计数是否与「不复述计数」规则冲突：FR-009 要求投影给出清扫结果「已有 affected 条目/`no hits`」并禁止「复述…计数」，而 data-model E-8 与 quickstart 场景 4 采用 `affected: <n>`——affected 条目数是否属于被禁的「计数」？两种读法必须择一，否则 SC-006 的零计数 grep 与投影内容互斥。[Conflict, Consistency, Req §FR-009, Req §SC-006, data-model §E-8]
- [ ] CHK030 - 指针的构成与可解析性是否在需求层定义：FR-009 只要求「指针路径」，未规定 repo 相对路径 + 段名的构成与「必须可解析」的义务（只在契约 C-304）——失效指针在需求层是否可判定为违规？[Clarity, Gap, Req §FR-009, contracts §C-304]
- [ ] CHK031 - 投影的填写时点与 owner 是否写明：US3 标题说「plan 之后」，FR-009 只说模板携带 [[STR-004]]——谁在何时把投影写入具体特性详情（plan 完成时？feature 更新时？），对本特性与既有特性（A-06 不追溯）分别如何适用？[Coverage, Gap, Req §FR-009, Req §User Story 3, Req §A-06]
- [ ] CHK032 - 零复制检查的对象集是否封闭：SC-006 以 grep 零命中判定零复制——「成员名 / 测试断言文本 / 计数」三类对象如何从 plan 派生为可枚举的 pattern 集，使「零复制」可复算而非由实现自选取样？[Measurability, Req §SC-006, contracts §C-306]

## 七、稳定性边界与非功能

- [ ] CHK033 - 基线参照物的记录义务是否落到需求：SC-005 以「首个实现提交之前的树，随记 SHA」为基线，FR-012 以「改动前基线」比较 total——谁、何时、以何种形式记录这些基线读数，是否属于需求义务（否则稳定性断言依赖实现自觉）？[Measurability, Gap, Req §SC-005, Req §FR-012]
- [ ] CHK034 - 允许差异集的自指扩张是否被约束：SC-005 的允许差异集 = plan § Expected Artifact Set 的声明成员，而该声明本身位于可修改的 plan.md 内且允许在修订中变化（边界案例）——是否存在防止「实现期扩写声明以合法化计划外变化」的约束或披露义务？[Consistency, Edge Cases, Req §SC-005, Req §Edge Cases, Req §Clarifications Session 2026-11-30（plan）QA-10]
- [ ] CHK035 - FR-011 的「不改」面是否遗漏 feature-details 模板既有内容：FR-011 列出门禁判据、扫描器模式与 total、runner/watcher、任务行格式，但未提 feature-details 模板既有段落与 `### Canonical Status State Machine` 的保全（该保全只在契约 C-307）——稳定性面在需求层是否应包含它？[Gap, Consistency, Req §FR-011, contracts §C-307]
- [ ] CHK036 - 模板项目中立性是否被需求覆盖：新模板文本必须通过既有中立性预算（plan EP-005 记录 `test_neutrality_budget.py` 的禁名面），但 FR-011/FR-012 的稳定边界未提「项目中立」这一非功能约束——它是隐含前提还是需求缺口？[NFR, Gap, Req §FR-011, plan §EP-005, research §D-6]
- [ ] CHK037 - 完成报告读数的可验证性：FR-010 要求 plan 阶段完成报告给出两项读数，但未规定报告形态与留痕（口头/落盘/被测试断言）——评审者如何核对该读数曾发生？[Measurability, Clarity, Req §FR-010, Req §A-02, contracts §C-403]

## 八、可测量性与追溯

- [ ] CHK038 - SC-003 的红/绿两相记录是否有落点：Measurement Sources 要求「模板编辑前红、后绿两相记录」，但未规定记录落点与形态（证据文件？测试输出？）——该 SC 是否可独立核对？[Gap, Measurability, Req §SC-003, Req §Measurement Sources]
- [ ] CHK039 - Shared Strings 的登记面是否完整：STR-001…STR-004 只登记四个段名，而 `affected` / `coincidental` / `no hits` / `none` 这些被下游契约与测试钉住的字面量不在登记表内——它们的唯一 owner 是谁？「下游引用写 [[STR-NNN]]」的约定是否覆盖它们？[Traceability, Gap, Req §Shared Strings, Req §FR-003, Req §FR-007, Req §FR-009]
- [ ] CHK040 - FR 与 SC 的相互追溯是否闭合：12 条 FR 是否各可追溯到至少一个验收场景或 SC、6 条 SC 是否各有测量来源，且不存在无 FR 依据的契约义务（超范围）？[Traceability, Req §FR-001…FR-012, Req §SC-001…SC-006, Req §Measurement Sources]

## Notes

- **勾选与判读**：`[x]` 表示该问题已依据需求文本（或点名的 owner 行 / plan 前提）得到回答；答「否」即对 `requirements.md` 的 finding，不是一条实现任务。本阶段交付的是清单器械；逐条作答属于 analyze / review 的判定职责。
- **计数（footer）**：共 **40 条**，CHK001…CHK040；**40/40（100%）** 携带至少一个追溯锚（`[Req §…]` / `[Gap]` / `[Ambiguity]` / `[Conflict]` / `[Assumption]` 等），满足 ≥80% 下限；soft cap 40 未超出；CHK 编号唯一且顺序连续；无 `Verify` / `Test` / `Confirm` / `Check` 开头的实现检验式条目；无仅能靠运行产品回答的条目。
- **维度计数（按每条的主维度，程序读数）**：Clarity **9**、Measurability **8**、Gap **6**、Ambiguity **6**、Completeness **2**、Consistency **2**、Coverage **2**、Traceability **2**、Conflict **1**、Dependency **1**、NFR **1** ＝ 40；逐条归属见 `../test-evidence/checklist-selfcheck.txt`。
- **章节计数**：一 8（CHK001–CHK008）/ 二 6（CHK009–CHK014）/ 三 3（CHK015–CHK017）/ 四 7（CHK018–CHK024）/ 五 4（CHK025–CHK028）/ 六 4（CHK029–CHK032）/ 七 5（CHK033–CHK037）/ 八 3（CHK038–CHK040）＝ **40**。
- **覆盖矩阵（FR，12/12）**：FR-001 CHK001,CHK003,CHK007,CHK040；FR-002 CHK004,CHK005,CHK006；FR-003 CHK002,CHK009,CHK010,CHK011,CHK012,CHK039；FR-004 CHK015；FR-005 CHK017,CHK018,CHK019,CHK020,CHK021,CHK023,CHK024；FR-006 CHK022；FR-007 CHK025,CHK026,CHK027,CHK039；FR-008 CHK015,CHK016,CHK017；FR-009 CHK005,CHK029,CHK030,CHK031,CHK039；FR-010 CHK019,CHK037；FR-011 CHK035,CHK036；FR-012 CHK033,CHK036,CHK040。
- **覆盖矩阵（SC，6/6）**：SC-001 CHK006,CHK012,CHK013,CHK040；SC-002 CHK014；SC-003 CHK038；SC-004 CHK024,CHK028；SC-005 CHK024,CHK033,CHK034；SC-006 CHK029,CHK032,CHK040。
- **机械读数（2026-11-30，本阶段当场取证）**：`validate-requirements.py` → `status: ok`，**193 行 / 18 definition rows / 4 shared strings / 0 error / 0 warning**（`../test-evidence/checklist-requirements-validator.txt`）；程序计数（`../test-evidence/checklist-spec-readings.txt`）：12 FR / 6 SC / 4 STR / 7 A / 3 用户故事 / 8 边界案例 / 4 RS / 3 段 Clarifications；`contracts/` 4 文件 43 条款（14+12+7+10）；`plan.md` 8 EP、EAS 38 成员；`data-model.md` 10 实体；`quickstart.md` 7 场景；`tasks.md` 33 任务行。
- **清单自检**：`../test-evidence/checklist-selfcheck.txt` 记录本文件的程序读数（条目数、追溯锚覆盖、FR/SC 覆盖、禁用开头、编号连续性）。
- **same-author 检测门**：不成立（见 Detection path）；未派发 fresh-context 检测代理，检测路径如实记录，不以委托路径冒充直接读。
- **本阶段无 plan-owned 改动**：本文件位于 `checklists/`；`plan.md` / `data-model.md` / `contracts/` / `quickstart.md` / `research.md` / `feature-ref.md` 未被触碰，故无 `PLAN-EDIT:` 声明。
- **新增而非覆盖**：本文件为 checklist 阶段**新增**清单；requirements 阶段产出的 `checklists/requirements.md` 保持原样（未被覆盖、未刷新）。同轮不生成 recheck 文件（本阶段无「回答早前条目」的动作）。
- **待下游裁定的观察（不阻塞本阶段）**：本清单的 `[Gap]` / `[Ambiguity]` / `[Conflict]` 条目指出的候选确认点——「pinned」谓词的定义（CHK002）、可复跑性的需求级前提（CHK006）、tasks 未认领的判定承载者（CHK015）、上游已产出成员的映射语义（CHK017）、标准 spec 阶段成员的 owner（CHK018）、review「集合外」的读法（CHK022）、生命周期目标的检测规则（CHK025）、投影中 affected 计数与零复制规则的张力（CHK029）、允许差异集的自指扩张（CHK034）、模板中立性 NFR（CHK036）、红/绿两相记录的落点（CHK038）、分类/读数文字量的共享字符串登记（CHK039）——由 `/speckit.analyze` 或实现阶段按判据取证，不在本阶段预先裁定。
- **并发读数**：本技能执行体按并发义务完成一次性评估——可表示的独立单元集为 1（单一 checklist 制品、单一次读扫），`requested=1 / effective=1 / effective_reason=single-unit`。
- **Feature 状态**：本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol，checklist 不发起 `Implemented → Ready for Review` 迁移，仅产出清单；`.specify/features.md` 行 117 维持 `Planned`。