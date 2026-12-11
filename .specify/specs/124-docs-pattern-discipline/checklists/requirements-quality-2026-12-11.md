# Requirements-Quality Checklist: Documentation Pattern Discipline（文档模式化与索引纪律）— R1/R2 规则、守卫范围与存量处置的高风险复核

**Purpose**: 检验 Feature 124 需求文本（`requirements.md`）的**写作质量**——R1 两问判别与四例边界是否可复算、`Source:` 指针文法是否可无歧义解析、R2 的 Readers/Purpose 与索引可达是否闭合、链接规则与单一索引裁决是否可测、守卫的可机械范围与评审维度是否穷尽切分、存量孤儿/断链的冻结基线口径是否诚实可判、`documentation-model` owner 页的落位与指针纪律是否自洽。每一条都是对需求文本（或它点名的 owner 行 / 契约条款 / 假设条目）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-11
**Feature (Requirement Scope)**: Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）— `.specify/features/124-docs-pattern-discipline.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol 不发起 `Implemented → Ready for Review` 迁移，也不编辑 registry。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-11，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**389 行 / 33 definition rows / 1 shared string / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**23 FR**（FR-001…FR-023）、**10 SC**（SC-001…SC-010；`Path: final` 3 / `supporting` 7）、**6 用户故事**、**10 条 Edge Cases**、**12 条 A 裁定**（A-01…A-12）、**9 行 Runtime Stack**（RS-001…RS-009）、**6 条 Execution Premises**（EP-001…EP-006）、**12 条澄清问答行**（两场会话各 6 条）、**1 个共享字面量**（STR-001 = `Source:`）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（宪法检查 25 条原则逐条派生 / Decision Tensions T-001…T-004 / PA1…PA8 / Expected Artifact Set 27 成员 / Fact Impact Sweep 8 事实仅 F8 affected / Execution Premises 6 行）、[../tasks.md](../tasks.md)（**34** 任务行 / 9 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 31/31）、[../contracts/](../contracts/)（**5 文件 / 31 条款体**：input-and-verbatim C-01…C-02 / pattern-discipline C-03…C-11 含 C-05.1–3 / navigation-index C-12…C-16 / wiring-and-scope C-17…C-21 / guard-module C-22 含 C-22.1–5 + C-23）、[../data-model.md](../data-model.md)（E-1…E-9 / I-01…I-08 / V-01…V-12）、[../quickstart.md](../quickstart.md)（S-1…S-4）、[../feature-ref.md](../feature-ref.md)（FR→条款 23 行 / SC→证据 10 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归本案与 plan / 契约）而放行；(3) 哪些项因判据依赖尚未落地的机制（守卫模块、冻结基线文件）而保持观察。按条末的 `[Req §…]` / `[C-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报点名的九簇高风险面——(1) R1 判别规则与四例边界（owner 文档 / 记录 / 测试 pin / docs 范围）；(2) `Source:` 指针文法；(3) R2 的 Readers+Purpose；(4) 索引覆盖与孤儿禁令；(5) 链接可解析；(6) 索引单一 owner（澄清裁决）；(7) 守卫的可机械范围；(8) 存量孤儿 / 断链处置口径；(9) 与 `documentation-model` owner 页的指针纪律——另按方法论补一簇依赖与范围闭合。Depth = **Standard**（阶段简报固定了覆盖簇、未追加深度；本文件 40 条在方法论软上限 40 之内）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题被阶段简报的显式覆盖清单预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / 用户故事 / Edge / A / RS / EP / Q / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。

## 一、R1 判别规则与四例边界 (Requirement Completeness & Clarity)

- [ ] CHK001 - 「文本单元」作为两问判别的粒度是否定义——按段落、句子、列表项还是表格单元格判定？Edge Cases 只对混合表格表态「逐单元格」，散文与列表的单元边界未写，两个复核者可能在不同粒度上得出不同三态。 [Ambiguity, Req §FR-004, Req §Edge Cases]
- [ ] CHK002 - 首问在存在两个以上貌似 owner 的候选时输出什么是否明确——是判「无法指认唯一 owner → 不得入文」，还是按 OSOT owner 选择次序选出唯一 owner 后继续两问？需求只把选择次序交给 OSOT 指针，未说明它与「唯一可指认」的关系。 [Ambiguity, Clarity, Req §FR-004]
- [ ] CHK003 - 「两个独立复核者按本规则 MUST 得出同一判定」的复核程序是否定义——独立性如何保证、二者不一致时由谁裁决、判定记录落在哪里？只有一致性义务而没有过程与分歧出口，「可复算」在争议时无法落地。 [Completeness, Measurability, Req §FR-004]
- [ ] CHK004 - 边界①「owner 文档」的成员判据是否可判定——`shared/definitions/` 「等」字留下开放集，一份 `docs/` 内的 owner 页（如本线扩节的 `documentation-model.md` 自身）是被 FR-017 单点豁免，还是按一般成员判据归入①，需求是否给出可指认的判据而非举例？ [Clarity, Ambiguity, Req §FR-008, C-07]
- [ ] CHK005 - 边界②「带日期的记录」与边界③「测试字面量 pin」的类成员是否封界——「带日期」以什么标记判定（文件名 / 页首 / 提交信息），「固定期望值」是否覆盖测试夹具与 golden 文件而不只是断言行？两处都只有示例（「如…」），豁免面的外延不可复算。 [Clarity, Req §FR-009, Req §FR-010]
- [ ] CHK006 - 边界②被误用的情形是否表态——当 `docs/` 文档复制的是「带日期记录」里的内容时，记录本身不是 owner（OSOT 合法重复不等于 owner），该复制体仍在主体集内按两问判定；需求是否写明「豁免的是记录自身，不是以记录为复制源的 docs 文本」？ [Ambiguity, Consistency, Req §FR-009, Req §FR-004]
- [ ] CHK007 - 「为可读性必须展示」派生投影的判断主体与门槛是否写明——由作者自行判断还是有可指认标准；若选择不展示、只给指向 owner 的链接句，是否被明确允许为等价形态？ [Ambiguity, Req §FR-004, Req §FR-005]
- [ ] CHK008 - 带 `Source:` 指针的派生投影在 owner 变化后的过期责任是否表态——需求刻意容忍「带指针的投影」与禁止「会漂移的复制」并存，那么投影何时刷新、由谁发现、是否归 reconcile / 评审，需求是否给出结论（哪怕是「本线不保证」）？ [Coverage, Gap, Req §FR-005]

## 二、Source: 指针文法 (Requirement Clarity & Measurability)

- [ ] CHK009 - `Source:` 行的解析边界是否无歧义——大小写、冒号后是否要求空白、代码围栏内的同形行是否算指针、自由说明里再出现反引号 token 时如何与「恰一个 owner 引用」区分；路径终点允许目录还是必须文件（解析义务只说「按仓库根解析存在」）？ [Ambiguity, Clarity, Req §FR-005, C-05.1, C-05.3]
- [ ] CHK010 - 「稳定标题」是否被量化或显式委托——稳定性判据、违反 SHOULD 的结论（不判红？评审发现？）是否有落点，还是只以「不宣称机械保证」收束而无人认领？ [Clarity, Measurability, Req §FR-005, Req §A-07]
- [ ] CHK011 - 放置规则「表正前或正后一行 / 同段末尾」是否可判定——表与指针之间是否允许空行、两张相邻表是否各自需要指针、「同段」以什么 markdown 块单位切分；这些边界直接决定守卫的行级解析是否成立。 [Ambiguity, Req §FR-005, C-05.2]
- [ ] CHK012 - 多 owner 派生投影的指针覆盖义务是否写明——「多 owner → 多行 `Source:`」是否意味着每一行恰一个 owner 即可，还是要求投影的每个 owner 都被点到（缺一行如何判）；「恰含一个 owner 引用」是对行的约束，不是对投影的完备性约束。 [Completeness, Req §FR-005, C-05.1]

## 三、R2 Readers / Purpose 声明 (Requirement Clarity & Coverage)

- [ ] CHK013 - FR-012 允许 Purpose「经与该基线等价的扩展承载」，而契约 C-12 收窄为仅由 `**Reading scenario**:` 行承载——需求文本是否仍保留该开放选项，等价的判据与认可的形态由谁定义，守卫实际认哪一种？ [Ambiguity, Consistency, Req §FR-012, C-12]
- [ ] CHK014 - 声明的质量门槛是否只有「非空」——一行单字符的 Readers 值是否合规；需求是否刻意只要求存在性与非空，而不引入可读性判据？ [Clarity, Measurability, Req §FR-012, C-12]
- [ ] CHK015 - 「项目根保留入口文档」在 A-03 的正式文档集内，它们自身是否也要 Readers/Purpose 且要被索引到达——尤其根入口 `README.md` 同时是根索引（到达性起点），它自己能「被索引到达」吗，需求是否对这一自指给出豁免或判法？ [Gap, Coverage, Req §A-03, Req §FR-012, Req §FR-013]

## 四、索引覆盖与孤儿禁令 (Requirement Consistency & Coverage)

- [ ] CHK016 - 「所属区域」如何确定是否写清——按目录归属、六类正式目录还是语义分组；嵌套目录（如 `docs/reference/cli/`）由哪一级 `index.md` 承担到达责任？ [Ambiguity, Req §FR-013, C-13]
- [ ] CHK017 - 「可被到达」是否在需求正文限定为**直达**——传递可达（A→B→文档）与目录链接不算，这层语义只在契约 C-13 出现；需求正文的「到达」与其交付判据是否同义，还是留给契约抬升？ [Ambiguity, Consistency, Req §FR-013, C-13]
- [ ] CHK018 - 「新增文档 MUST 在同一次变更中挂到索引上」的「变更」单位是否定义——提交 / PR / 一次 reconcile 运行；它与 SC-008 的 `BASELINE..HEAD` 变更集、FR-023 的比较口径是否是同一个词义？ [Clarity, Consistency, Req §FR-013, Req §FR-023]
- [ ] CHK019 - 区域 `index.md` 缺失时（`docs/concepts`、`docs/tutorials`、`docs/reference` 根、`docs/contribute` 今日无 index）孤儿判定如何成立——仅靠 README 文件级直达即可，还是区域 index 的创建本身就是 reconcile 的必做动作（FR-016）；两条规则谁先适用是否有判法？ [Coverage, Gap, Req §FR-013, Req §FR-016]
- [ ] CHK020 - `docs/notes/` 的口径是否自洽——notes 经 `docs/notes/index.md` 检查可达、Readers/Purpose 不适用，而 `docs/notes/index.md` 自身归谁索引、是否在正式文档集与孤儿主体集内，A-03 是否给足判据？ [Completeness, Req §A-03, Req §FR-013]

## 五、链接可解析 (Requirement Clarity & Edge Cases)

- [ ] CHK021 - 「跨文档引用」的范围是否封界——只指 markdown 行内链接，还是也含图片链接、引用式链接、代码围栏中的示例、外部 URL 与页内锚点；以仓库根绝对路径（`/docs/…`）书写的引用是判违规还是仅不在机械检查面？ [Ambiguity, Clarity, Req §FR-014, C-14]
- [ ] CHK022 - 「锚点 MUST 指向稳定标题」与「锚点完整性不宣称机械保证」之间的验证责任是否指派——由评审维度承担是明文结论还是默认推断；若某锚点失效，走哪条检出/修复通道（既有 `fix-links` / collateral repair）是否覆盖「路径在、锚点亡」的情形？ [Measurability, Consistency, Req §FR-014, Req §A-07, Req §FR-020]

## 六、单一机器可读索引 owner（澄清裁决） (Requirement Consistency & Measurability)

- [ ] CHK023 - SC-006 的计数对象「全量机器可读索引的所有权声明」与度量口径的判别条件是否同一——判别条件要求规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义），而裁决句地标是 `… is the single machine-readable index.` 的描述式句式；以描述句写出的所有权声明是否计入，口径与对象映射是否有缺口，(i)–(iv) 例外集是否封闭？ [Measurability, Consistency, Req §SC-006, Req §度量口径]
- [ ] CHK024 - Documentation Map「只保留环境级关键文档行」是否量化——「关键」的判据、「MUST NOT 逐文件枚举 docs/」的判定通道，以及 Map 由 `/speckit.instructions` 生成、本线零编辑的禁令与该生成流程未来扩展成全量清单时的冲突以谁为准？ [Ambiguity, Req §FR-015, C-15]
- [ ] CHK025 - 「Agent 导航 MUST 经由该单一索引，而非整树扫描」是否为可判定义务——它是给 Agent 的行为约束还是评审原则，证据长什么样；若不是机械面，需求是否明说它不进守卫？ [Measurability, Ambiguity, Req §FR-015]
- [ ] CHK026 - docs 根索引层以现状集还是目标态定义——根入口 `README.md` + 现有 4 处 `index.md`，还是 reconcile 收敛后的完整集合；缺失区域 index 的创建属于 R2 规则（FR-013/FR-015）还是 reconcile 义务（FR-016），两处措辞是否一致？ [Clarity, Consistency, Req §FR-015, Req §FR-016]

## 七、守卫的可机械范围 (Acceptance Criteria Quality & Coverage)

- [ ] CHK027 - 五个机械面（链接 / 孤儿 / 声明 / Source 指针 / owner 地标）与四个评审维度（锚点、R1 语义、Map 叙事、基线诚实）是否穷尽二分——是否存在两面都未认领的判定（如 `Source:` 自由说明的合规性、混合表格逐单元判定的机械可检部分、owner 页存量重复的「未被扩大」）？ [Completeness, Consistency, Req §FR-020, C-22]
- [ ] CHK028 - face 4 的近拷贝判定语义（复用既有 duplicate 面 `DUPLICATE_FUZZY_MIN = 40`）是否被 FR-020 明确委托——需求侧只说反例判红，判定算法归 plan 的裁定链（A-07 → C-22.4）是否可追溯且不形成第二判据面？ [Traceability, Req §FR-020, Req §A-07, C-22.4]
- [ ] CHK029 - 各面的断言对象（变更集文档 / 冻结基线 / 夹具树）与「变更集」定义是否引用度量口径的同一口径——FR-020 使用了「变更集」一词，但唯一 owner 句在 § Success Criteria 度量口径；守卫实现若自行定义范围是否会与 SC-008 的范围审计冲突？ [Consistency, Req §FR-020, Req §度量口径]
- [ ] CHK030 - 「MUST NOT 削弱既有守卫」是否可判定——断言集合「只增不减」的判定依据是测试名集合、断言计数还是模块独立成文件；是否有可复核的记录形态？ [Measurability, Req §FR-020, C-22]

## 八、存量孤儿 / 断链处置口径 (Requirement Consistency & Edge Cases)

- [ ] CHK031 - 冻结基线三清单（孤儿 / 无声明 / 既有 broken-link）的成员定义与路径基准是否在需求 / 契约侧封界——主体集按 A-03、路径按仓库根、注释语法与文件格式，还是只活在任务行 T002 的说明里？ [Clarity, Req §FR-023]
- [ ] CHK032 - 集合差的方向是否写明——「零新增」只查（变更后 − 基线）方向；本线给 owner 页补 Readers/Purpose 会让基线内的「无声明」条目转合规，这一改善是否明确不计为回归，而 `C-21` / SC-004 的「集合差为空」是否说明取哪一侧差？ [Consistency, Ambiguity, Req §FR-023, Req §SC-004, C-21]
- [ ] CHK033 - 「编辑前一次性冻结」的时点是否以主体集首改为界——冻结必须先于对 `docs/` 主体集的任何写（含 owner 页补两行），这个先后关系在需求内是否可判定，还是只由任务排序保证？ [Clarity, Req §FR-023]
- [ ] CHK034 - 基线「诚实性」的验收面是否指派——基线是否覆盖全主体集（91 份正式文档 + 根入口）、既有 broken-link 今日为零时的空清单如何留证、由谁核对；该维度被列为评审维度，但需求是否给出可复核的核对形态？ [Coverage, Measurability, Req §FR-023, C-21]

## 九、documentation-model owner 页与指针纪律 (Requirement Consistency & Traceability)

- [ ] CHK035 - 「或其明确声明的子 owner」的声明机制是否定义——声明落在哪里、声明后 SC-001/SC-002 的计数是否仍为 1、出现子 owner 时命令/技能指针与允许差异集 ⑧ 是否同步更新，需求是否给出路径？ [Ambiguity, Req §FR-017, Req §SC-001]
- [ ] CHK036 - 「仓库路径 + 节锚点」引用形态中的锚点拼写是否有唯一来源——标题行地标由 PA2 / 契约钉死之后，GitHub slug 约定与目标锚点的实际拼写是否可派生、由哪一侧拥有？ [Clarity, Req §FR-017, C-17]
- [ ] CHK037 - 「既有节字节级保持不变」与「另按 FR-021 补 Readers/Purpose 两行」的相容判据是否写明——两行必须位于首个 `##` 之前、不得改动既有节内容，「字节级不变」以什么比较形态判定，需求是否给这一形态？ [Consistency, Measurability, Req §FR-017, Req §FR-021]
- [ ] CHK038 - 新增节「MUST NOT 重列其他 owner 的枚举」与「存量重复不被新增节扩大」是否可判定——「重列」与「讨论 / 举例 / 指针附带说明」如何区分；既有节与 create-docs 基线的存量重复的「未被扩大」如何核；SC-001 / SC-002 的规范正文计数规则与该自指判据是否同一口径？ [Ambiguity, Measurability, Req §FR-017, Req §FR-021, Req §SC-001]

## 十、依赖、假设与范围闭合 (Dependencies, Assumptions & Scope)

- [ ] CHK039 - SC-008 允许差异集 ⑩ 的措辞「plan 的 Expected Artifact Set 声明的 `tests/contract/` 守卫模块（单一具名路径集）」是否覆盖 PA7 对既有测试 `test_expression_compatibility.py` 的 **modify** 动作——⑩ 面向「守卫模块」的 create，而 PA7 是既有文件改理由串；允许集的闭合是与 plan 制品集逐成员对齐，还是需要 ⑩ 显式点名两路径，需求是否说清？ [Consistency, Req §SC-008, Req §FR-022]
- [ ] CHK040 - RS-002 / RS-003 / RS-004 / RS-005 的「本特性只消费、零改动」依赖是否带失效处置——若既有生成器 / 检查器在实施前发生不兼容变化，EP 被 falsified 的 Decision 义务与替代路径（RS 行重判）由需求还是 `acceptance-hardening` owner 承接，读者能否从需求侧判定？ [Dependency, Req §RS-002, Req §RS-003, Req §EP-004]

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/124-docs-pattern-discipline/requirements.md` → `status: ok`，0 error / 0 warning（389 lines / 33 definition rows / 1 shared string，六项检查全 pass）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Structural readings**: FR=23、SC=10（final 3 / supporting 7）、用户故事=6、Edge Cases=10、A=12、RS=9、EP=6、Q=12、共享字面量=1；contracts=5 文件 / 31 条款体（2 / 12 / 5 / 5 / 7）；plan：T=4、PA=8、Expected Artifact Set=27 成员、Fact Impact Sweep=8 事实（F8 唯一 affected）、EP=6；tasks=34 行 / 9 相位 / DoD=6 / GATE=5 / 绿点 31 且去重条款 id 恰 31；registry 124 行与详情文件状态均 `Planned`。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（`[Req §…]` / `[C-…]`）、40/40 携带质量维度标签、零违禁起手式。条目直接引用 16 条 FR（001/004/005/008/009/010/012/013/014/015/016/017/020/021/022/023）与 6 条 SC（001/002/004/006/008/010）；未直接点名的 FR / SC 属按风险排序的取舍（软上限 40），不代表其无质量风险，复核者可依同型条目扩展核对。
- **Concurrency reading**: class `concurrent-by-default`；`requested=2 / effective=2 / effective_reason=dependency-edge`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行依赖链；无独立并行单元，亦无 dispatch/settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。
- **Traceability coverage**: 40/40 条（100%）携带至少一个 `[Req §…]` / `[C-…]` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-11，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在判别粒度与复核程序（CHK001–CHK003）、边界外延与误用（CHK004–CHK006）、指针文法可解析性（CHK009–CHK012）、根入口自指与缺失区域 index（CHK015、CHK019–CHK020、CHK026）、计数口径映射（CHK023、CHK038）、冻结基线方向与诚实性（CHK031–CHK034）、以及允许集闭合（CHK039）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。
