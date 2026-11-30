# Requirements-Quality Checklist: Implement Declared-Branch Traceability — implement 声明分支追溯（Completion Gate 读数）

**Purpose**: 检验 Feature 118 需求文本（`requirements.md`）的**写作质量**——声明分支清单的派生与分类是否可机械判定、追溯锚的取值域与解析语义是否封闭可复算、不可追溯上送是否与 NEW test name 形态等价且无静默吸收、稳定封闭是否满足五要件、单所有者与镜像纪律是否可测、自应用是否闭合，以及每条 FR 与 SC 是否有可复算的证据落点。每条都是对需求文本（或它点名的 owner 行 / 契约条款 / plan 前提）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-11-30
**Feature (Requirement Scope)**: Feature 118 Implement Declared-Branch Traceability（实现声明分支追溯）— `.specify/features/118-implement-branch-traceability.md`（status: Planned）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol 不发起 `Implemented → Ready for Review` 迁移，也不编辑 registry。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-11-30，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-requirements-validator.txt`）：`status: ok`，**170 行 / 15 definition rows / 0 shared strings / 0 error / 0 warning**；程序计数（`../test-evidence/checklist-spec-readings.txt`）：**8 FR**（FR-001…FR-008）、**7 SC**（SC-001…SC-007；Path: final 2 / supporting 5）、**3 用户故事**、**8 条 Edge Cases**、**9 条 A 裁定**（A-01…A-09）、**4 行 Runtime Stack**（RS-001…RS-004）、**5 条澄清问答**（QA-1…QA-5）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（宪法检查 24 条原则 / T-001–T-002 / EP-001…EP-006）、[../tasks.md](../tasks.md)（**22** 任务行 T001…T022 / GATE-1…GATE-5 / 27 条款绿分区）、[../contracts/](../contracts/)（**3 文件 / 27 条款**：checker-interface C-101…C-112 / gate-reading C-201…C-207 / containment-guards C-301…C-308）、[../data-model.md](../data-model.md)（**6 实体 DM-001…DM-006 / 10 不变量 I-1…I-10 / 3 种锚**）、[../quickstart.md](../quickstart.md)（**8 场景**）、[../feature-ref.md](../feature-ref.md)——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 analyze / implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 analyze / implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」而放行；(3) 哪些项因判据依赖尚未落地的机制（检查器、门读数槽位）而保持观察。按条末的 `[Req §…]` / `SC-…` / `C-…` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报的两簇——(1) 追溯与上送语义（FR-001…FR-004；A-02/A-03/A-04/A-05）与 (2) 稳定封闭与单所有者（FR-005…FR-008；闭集五要件、镜像纪律、自应用）；Depth = **Standard**（阶段简报未追加要求，默认档覆盖两簇）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题按默认口径预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内的独立阶段执行体撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / A / Edge / RS / QA / 条款 / 任务 / EP / DM / 不变量 / 场景）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / plan 前提）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。

## 一、候选派生与分类完备性 (Requirement Completeness)

- [ ] CHK001 - 候选的分类词汇表是否封闭且完整——「新增 / 移动」两值是否覆盖所有会被枚举的候选（纯格式、纯测试、非行为候选归到哪里），每一类是否写明清单表示（收入清单 / 单列不计数 / 不入清单）？ [Completeness, Req §FR-001, Req §A-02, Req §Edge Cases]
- [ ] CHK002 - FR-002 要求的每行「锚—分支对应理由」是否被指名了承载物——写在哪个制品的哪个字段、由谁书写、复核者从哪里读，还是只有义务没有落点？ [Gap, Completeness, Req §FR-002, Req §A-03, Req §Clarifications QA-4]
- [ ] CHK003 - Edge Case 要求「已存在分支的行为修改」在「读数备注」中具名说明边界——这个备注位于哪个载体、以什么形态出现，是否写明？ [Gap, Completeness, Req §Edge Cases]
- [ ] CHK004 - FR-001 的「一句话行为描述」与 FR-002 的「一句锚—分支对应理由」是否是两个字段——需求是否说明这是两句话、两个落点，还是允许一句话兼任（与分类理由又如何区分）？ [Completeness, Ambiguity, Req §FR-001, Req §FR-002]
- [ ] CHK005 - 候选扫描面是否被需求封界——哪些文件类（代码 / shell / 命令与技能文本 / 配置）被扫描、哪些目录被排除、不可扫描的变更（二进制、未声明扩展名）记录在哪里，是否都不静默？ [Completeness, Req §FR-001, Req §A-02]

## 二、概念与措辞清晰度 (Requirement Clarity)

- [ ] CHK006 - 「行为分支」的边界是否覆盖「新增的无条件行为规则」——A-02 以「条件执行路径」定义，不含条件的新行为规则（例如新增一条必做步骤）在清单内还是外，需求是否显式表态？ [Clarity, Req §A-02]
- [ ] CHK007 - 「改变可观察行为」在命令 / 技能文本上是否有可复核的判据——澄清性改写（阅读行为相同）与解释性改写（行为改变）如何区分，是否有判定规则或示例？ [Clarity, Req §A-02]
- [ ] CHK008 - 行粒度是否定义——同一新增行含多个条件（`if a and b`、一行多个 when 子句）时记一行还是多行？ [Clarity, Req §FR-001]
- [ ] CHK009 - 一行引用多个锚且只有部分可解析时行级结论是否明确——该行计 traced 还是 untraceable，不可解析锚是否仍须具名？ [Ambiguity, Req §FR-002, Req §FR-003]
- [ ] CHK010 - 「工作树洁净」是否量化——以哪条检查判定为 dirty，未跟踪文件算不算不洁净？ [Clarity, Req §A-04]
- [ ] CHK011 - 「门址报告」是否被定义或映射到具名制品——该词在本仓只见于本特性，读者如何找到它？ [Ambiguity, Req §FR-004, Req §A-05]
- [ ] CHK012 - 「声明一次」的测量口径是否写明——以什么标记 / 计数判定「一次」，什么算「指针」、什么算「复述」，重复如何被发现？ [Clarity, Measurability, Req §FR-007, Req §SC-007]

## 三、需求内部一致性 (Requirement Consistency)

- [ ] CHK013 - FR-003 强制写入 `verification.md` 与 FR-005「集合之外逐字节一致」是否相容——`verification.md` 与特性登记面到底在比较域内还是域外，需求是否有一句话定性？ [Consistency, Req §FR-003, Req §FR-005]
- [ ] CHK014 - 镜像对集合是否被一致枚举——FR-007 只点名技能源与其镜像，FR-005 允许集提到检查器镜像与「验证记录的读数槽位」；验证记录模板的安装镜像是否也受逐字节约束，三对镜像是否穷尽？ [Consistency, Completeness, Req §FR-005, Req §FR-007]
- [ ] CHK015 - §Edge Cases 的「不入清单 / 不计入」与 FR-001「每个候选 MUST 记录分类」是否一致——非行为候选是「不产生」，还是「记录为排除类但不计数」？ [Conflict, Consistency, Req §FR-001, Req §Edge Cases, Req §A-02]
- [ ] CHK016 - FR-005 的「集合之外既有表面」枚举与 FR-006 的保护清单是否一致——FR-006 另点名三连败停线与 void 规则、watcher 判定，FR-005 的括号枚举未列，二者是否指向同一保护面？ [Consistency, Req §FR-005, Req §FR-006]

## 四、验收标准可测性 (Acceptance Criteria Quality)

- [ ] CHK017 - 三计数的计数单位是否无疑义——按行计还是按锚计；一行多锚时 traced 是否只计一次？ [Measurability, Req §FR-003, Req §FR-002]
- [ ] CHK018 - SC-003 的「同一点名集合与同一计数」是否足以判定读数确定性——是否需要清单全文（除时间戳外）可比，重推导的输入（基线、树）是否需要钉死？ [Measurability, Req §SC-003, Req §FR-003]
- [ ] CHK019 - SC-006 的「名称级比较零新增失败」是否给出基线捕获时点与比较形态——基线在哪一刻、由谁捕获，比较用什么形式？ [Measurability, Req §SC-006]
- [ ] CHK020 - SC-005 的守卫删除演练是否写明恢复与留证——临时删除后的还原方式与演练记录落点？ [Completeness, Measurability, Req §SC-005]
- [ ] CHK021 - SC-004 的「静默吸收为零」如何判定——「静默吸收」的可判定定义（未入清单？未点名？未计数？）是否写出？ [Measurability, Req §SC-004, Req §FR-004]
- [ ] CHK022 - SC-001 的「红 / 绿两相可复现」是否定义复现条件——同一夹具、同一命令、两次读数分别留证是否写明？ [Measurability, Req §SC-001]
- [ ] CHK023 - SC-002 与 FR-008 的自应用如何证明锚是经上游修订补上——是否存在可判定的排除面（不得靠豁免或降门槛转绿），证据落在哪里？ [Measurability, Req §SC-002, Req §FR-008]

## 五、场景与异常流覆盖 (Scenario Coverage)

- [ ] CHK024 - 台账覆盖失败（候选缺分类 / 未知 candidate id / 分类值非法）是否有验收场景——FR-001 只写 MUST NOT 静默丢弃，是否写明该输入错误的具名结局与计数状态？ [Coverage, Gap, Req §FR-001]
- [ ] CHK025 - 首次捕获失败（入口基线缺失或入口树不洁净）是否有成功标准或验收场景——它不进入 untraceable，哪条 SC 覆盖其判定（门项不通过 / 读数 not-evaluated）？ [Coverage, Gap, Req §A-04]
- [ ] CHK026 - 门章节缺席路径（A-06）是否有验收场景——读数在场且不构成完成条件的语义由哪条 SC 验证？ [Coverage, Req §A-06]
- [ ] CHK027 - 零新增分支是否被成功标准覆盖，而不仅是一条 Edge Case——「在场而非缺席」如何被测量？ [Coverage, Gap, Req §Edge Cases, Req §FR-003]
- [ ] CHK028 - 同一运行内多轮门重校验（树在轮间变化、台账陈旧）的期望行为是否定义——重派生时新候选的分类义务与旧台账的失效如何处置？ [Coverage, Req §FR-003, Req §FR-001]

## 六、边界与数据形态 (Edge Case Coverage)

- [ ] CHK029 - 基线到当前树之间的删除 / 重命名文件是否在需求中表态——删除的分支是否属于读数范围，重命名的行为保持如何与「移动」分类衔接？ [Edge Case, Gap, Req §FR-001, Req §A-02]
- [ ] CHK030 - 不可扫描文件（二进制、未知扩展名、子模块）的处理是否写明——记录为跳过清单还是允许静默忽略？ [Edge Case, Req §FR-001]
- [ ] CHK031 - 锚解析的假阳性边界是否定义——引号示例、代码块中的 `**C-N**` 形态是否会被当作定义行解析，解析是否被限定在定义序列内？ [Edge Case, Ambiguity, Req §A-03]
- [ ] CHK032 - 行为保持型移动 / 重命名文件中夹带新分支的混合形态是否写明——按行分类还是按文件分类，无把握时是否落到「按新增」默认？ [Edge Case, Req §A-02, Req §FR-001]

## 七、非功能性 (Non-Functional Requirements)

- [ ] CHK033 - 每次门重校验都重派生清单的运行成本是否有要求或显式豁免——规模上界或性能约束被有意排除时，是否写明？ [Non-Functional, Gap, Req §FR-003]
- [ ] CHK034 - 非功能约束是否以需求级绑定写出——零新增第三方依赖、零新增存储根 / 机制是在需求正文 MUST 形态，还是只在 plan / 契约约定中？ [Non-Functional, Req §RS-004, Req §A-01, Req §Clarifications QA-5]

## 八、依赖与假设 (Dependencies & Assumptions)

- [ ] CHK035 - A-05 指向的 NEW test name 上送形态是否在其声明的 owner 处可解析——`implement-feature` § Test runs 与 `shared/guidelines/fast-fail.md` 是否确实承载「具名上送」的形态规则（位置 + 原因 + 所引锚）？ [Dependency, Req §A-05, Req §FR-004]
- [ ] CHK036 - Runtime Stack 表引用的 EP-001…EP-006 前提是否由唯一 owner 保持现状——需求只引用 id，读者能否从需求侧确认每个前提仍被验证？ [Dependency, Req §Runtime Stack & Dependency Ownership]
- [ ] CHK037 - A-08「ai-harness 只作证据源、不作运行时依赖」是否可检查——需求是否给出可判定的检查面（如运行时不引用其路径）？ [Assumption, Req §A-08, Req §Overview]

## 九、歧义与冲突 (Ambiguities & Conflicts)

- [ ] CHK038 - 「行为分支 / 声明分支 / 候选」三个术语是否一处定义、处处一致——候选（过近似枚举）与分支（已分类行为）的关系是否在术语或正文中写清？ [Ambiguity, Req §Key Entities, Req §A-02, Req §Clarifications QA-3]
- [ ] CHK039 - FR-005 的「结构不变量」是否被指名或可派生——集合之内要求通过的结构不变量清单（无占位符、哨兵字面量仍在、镜像一致…）由需求点名还是留给下游，SC-005 的判定因而是否自足？ [Ambiguity, Measurability, Req §FR-005, Req §SC-005]

## Notes

- **Checker run**: `python3 scripts/python/validate-requirements.py .specify/specs/118-implement-branch-traceability/requirements.md` → `status: ok`，0 error / 0 warning（170 lines / 15 definition rows / 0 shared strings）；逐字输出 `../test-evidence/checklist-requirements-validator.txt`。
- **Structural readings**: FR=8、SC=7（final 2 / supporting 5）、用户故事=3、Edge Cases=8、A=9、RS=4、QA=5；contracts=3 文件 / 27 条款（12 / 7 / 8）；tasks=22；EP=6；DM=6；不变量 I=10；quickstart 场景=8。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——39 条、CHK001…CHK039 连续且唯一、39/39 携带追溯锚、39/39 携带质量维度标签、零违禁起手式；FR 8/8 与 SC 7/7 均在条目行中出现。
- **Concurrency reading**: class `concurrent-by-default`；`requested=2 / effective=2 / effective_reason=write-conflict + dependency-edge`，记录于 `../test-evidence/checklist-concurrency.txt`（单一写目标为一份新 checklist 文件）。
- **Same-author detection**: 门不触发（制品由独立阶段执行体撰写，非本执行体所写），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-pre-analyze.txt`），不作为对本制品的失败判定。
- **Traceability coverage**: 39/39 条（100%）携带至少一个 `[Req §…]` / SC / Gap 锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-11-30，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在承载物缺口（CHK002 / CHK003 / CHK004）、上送与门语义的可测性（CHK021 / CHK025 / CHK026）、自应用的闭合证据（CHK023）与闭集声明的自足性（CHK013 / CHK039）；放行判定由复核者在 analyze 之前作出，本清单本身不构成放行结论。