# Requirements-Quality Checklist: Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）

**Purpose**: 检验 Feature 120 需求文本（**21 FR / 8 SC / 4 STR / 10 条 A 裁定 / 5 用户故事 / 18 条验收场景 / 9 条边界情形**）在 requirements → clarify → plan → tasks 之后的**写作质量**——钉住定义与被钉对象是否唯一且可判定、层令牌 / 钉形态 / 反模式是否封闭且带准入判据、强调边界与内容复制是否可分、指针与地址面是否可解析、可观测判据是否复用 109 与既有门且缺席不冒充成功、分发面是否逐项被要求、与 109 / XIV / XXII / Anchor / version pinning / Seal 的边界与消歧是否齐备、守卫逆样本与容器审计是否可判定、假设与口径是否一致。每条都是对需求文本（或它点名的 owner 行 / plan 前提 / 契约条款）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-03
**Feature (Requirement Scope)**: `120-pinning-methodology` → Feature 120 Pinning Methodology（钉住方法论），`.specify/features.md` 行 120 当前 `Planned`；本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol 不发起 `Implemented → Ready for Review` 迁移，也不编辑 registry。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-03，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-requirements-validator.txt`）：`status: ok`，**255 行 / 29 definition rows / 4 shared strings / 0 error / 0 warning**；程序计数（`../test-evidence/checklist-spec-readings.txt`）：**21 FR**、**8 SC**、**4 STR**、**10 条 A 裁定**、**5 个用户故事**、**18 条 Given/When/Then 场景**、**9 条 Edge Cases**。
**Specifications (How, context only)**: [../plan.md](../plan.md)（24 行宪法检查 / T-001–T-002 / EP-001…EP-010 / Mirror Obligations）、[../data-model.md](../data-model.md)（E-1…E-8 / I-01…I-16 / V-01…V-20）、[../contracts/](../contracts/)（**6 文件 / 44 条款**：owner-page C-01…C-11 / layer-model C-12…C-17 / guidance-patterns C-18…C-22 / boundaries C-23…C-28 / distribution C-29…C-36 / guards C-37…C-44）、[../quickstart.md](../quickstart.md)（8 场景）、[../tasks.md](../tasks.md)（35 任务）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否放行到 analyze / implement」的框架维护者与下游客户项目维护者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 analyze 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」而放行；(3) 哪些项因判据依赖尚未落地的机制（守卫模块、实现入口冻结基线）而保持待裁定。按条末的 `[Req §…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报的必覆盖簇（定义唯一性 · 闭集与准入 · 指针与地址面 · 强调边界 · 可观测与 Unobserved · 分发面逐项 · 相邻边界与消歧 · 逆样本 · 容器审计 · 假设与口径）；Depth = **Deep**（简报要求上述簇全部覆盖并给 21 FR / 8 SC / 10 A 的可追溯锚点，默认 Standard 不足以承载）；Audience = **Reviewer**。`$ARGUMENTS` 已由阶段简报预答意图，技能 §2 的澄清问题按「已预答」跳过，默认值与升深理由记录于此。

**Detection path**: same-author 门按「不触发」分支处置——`requirements.md` / `plan.md` / `tasks.md` 由本无人值守 SDD 线内的**前序阶段执行体**撰写，本执行体未曾撰写所分析的任何制品，制品也早于本会话；尽管如此，缺口扫描仍按更强路径委派给 **3 个 fresh-context 只读检测代理**（互斥范围：A 定义 / 闭集 / 强调匠艺；B 可观测 / 边界 / 消歧；C 分发 / 守卫 / 容器审计 / 覆盖），各携带 fast-fail 注入子句并要求显式异常行。34 条原始发现 → 40 条 CHK 条目全部承载（0 条驳回，2 条经裁定重述范围：FR-012 六分支为散文列举、缺口在计数固定性；FR-009 差异行已内容受限，缺口在「指针行」定义与基线捕获义务）；检测代理的 6 条异常行逐条映射到 CHK009 / CHK024 / CHK034，无一阻塞本阶段。记录见 `../test-evidence/checklist-detection-record.md`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / plan 前提 / 契约条款）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。

## 一、定义、owner 面与唯一性（Definition / owner faces / uniqueness）

- [ ] CHK001 - owner 页自声明的事实面名册是否封闭且唯一——FR-001 列举九个面、SC-001 以同样九个面断言，而 A-10 要求 owner 页声明「定义 vs 提及」计量单位（data-model / `contracts §C-01` 把它算作第十个面）；哪份名册是权威，计量单位面是否需要在 FR-001 / SC-001 获得追溯锚？[Completeness, Consistency, Req §FR-001, Req §SC-001, Req §A-10]
- [ ] CHK002 - § Key Entities 把「owner 语句 / 常驻摘要 / 决策点重述」写为 Pin 的强调角色，而 FR-002 / FR-005 把 owner 语句定为被放置的对象且高于任何钉（data-model E-2 明说它 not a pin）；同一实体既是钉又不是钉时，需求文本用哪条规则把二者分开？[Consistency, Req §Key Entities, Req §FR-002, Req §FR-005]
- [ ] CHK003 - 「规范性语句（规则 / 契约行）」作为被钉对象是否可判定（规范性的判据写在何处）；无 owner 规则「先指定 owner 再钉」与双 owner 冲突的裁定顺序（code → 生成物 → authored 文档）如何与 FR-002 的「owner 页拥有」相容——前两级目标不是 owner 页，指定新 owner 的动作、落点与记录义务由哪条需求给出？[Clarity, Conflict, Edge Case, Req §FR-002, Req §Edge Cases, Req §User Story 1]

## 二、层令牌、钉形态与优先级闭集（Layer tokens / pin forms / precedence）

- [ ] CHK004 - 层模型「至少组合四族」与「层令牌集合封闭」如何同时成立——初始成员上界由谁定（plan 固定 7 令牌 / 4 族），FR-020 的增删程序（一次 owner 修订 + 同批守卫更新）是否有一条 SC 或验收场景承接，「第二张规则→层映射表」的判定形态（表 / 注册表 / 清单文件）是否写出？[Ambiguity, Coverage, Req §FR-003, Req §FR-020]
- [ ] CHK005 - 钉形态集是 4 个还是 5 个成员——FR-004 第二项写作「摘要指针 / 契约行」的斜杠并集、只给一个准入判据（一句规范性提示 + owner 路径），§ Key Entities 把它算一个成员；裸摘要指针是否可准入、若否是否应从封闭集移除？[Ambiguity, Completeness, Req §FR-004, Req §Key Entities]
- [ ] CHK006 - FR-005 规定钉间冲突「按 FR-004 的形态次序判定」，但 FR-004 从未声明形态次序或名次——按字面阅读只有列举顺序（指针最先）可用，会反转 plan / 契约的 contract-line > executable-pin > regenerated-copy；形态名次的唯一 owner 与声明义务应由哪条需求承担？[Conflict, Gap, Req §FR-004, Req §FR-005]
- [ ] CHK007 - 可执行钉的载体是 `tests/` 中的测试字面量（可执行钉与 owner 判据不一致时以测试字面量钉住 owner 判据），但封闭层令牌集只含 skill 阶梯 / instructions 常驻 / owner 页 / 命令模板四族、无 tests 层——可执行钉携带哪个层令牌，实体模型能否表示它？[Gap, Consistency, Req §FR-003, Req §FR-004, Req §Edge Cases]

## 三、强调边界与反模式（Emphasis boundary / anti-patterns）

- [ ] CHK008 - 「问题时刻重述具体契约语句」与「禁止在多个位置复制同一内容」的判别式是否写出——同一句契约句 N 次逐字出现在 N 个决策点同时满足合法强调形态与实测有害复制条件；条数、邻近度或密度上限由哪条需求给出？[Measurability, Conflict, Req §FR-006, Req §A-02]
- [ ] CHK009 - 「复述」的计量单位是否覆盖全部禁止面——计数单位只数三张闭集表的锚定键列 + 双语概念行，而 FR-001 / FR-004 还禁止复述表格与阈值、FR-006 禁止复述数值表；本需求文档自身的证据锚表即引用了 150 次 / ~99.5% / ~75.8% / ~77.4% / 0%——spec 产物属于哪类合法引用或需要显式豁免，数值复述由什么单位计？[Measurability, Consistency, Req §FR-001, Req §FR-004, Req §FR-006, Req §SC-002]
- [ ] CHK010 - 用户坚持「复制到多处」时只禁止「静默遵从 / 静默丢弃」；显式呈报后照做是否被允许——FR-006 说内容复制 MUST 被判为反模式、US3-2 说「明确拒绝」，边缘情形与绝对禁令的权威优先级（用户要求 vs XIV）是否写明？[Conflict, Edge Case, Req §FR-006, Req §User Story 3]
- [ ] CHK011 - 反模式清单的基数语义是否唯一——FR-007 写「封闭清单，至少含 (1)…(5)」，FR-020 称其为封闭集，plan / 契约固定恰五条；「至少」下限与「封闭」是同一基数陈述还是两种读法？每条的必备内容（症状 / 失败原因 / 纠正形态 + 指向模式集）在需求层的哪一句承载？[Ambiguity, Completeness, Req §FR-007, Req §FR-020]
- [ ] CHK012 - 「位置免疫」是否可判定——定义只给实测现象（简单格式 / 词汇规则处处 ~100% 遵从），没有 measurer、阈值或 owner；它「不钉」的处置与 FR-007(5) / FR-012「可完全机械判定的规则走 L3 可执行钉」重叠时，哪条优先（同一规则既位置免疫又可完全机械判定）？[Ambiguity, Conflict, Req §FR-007, Req §FR-012, Req §Edge Cases]

## 四、指针、地址面与范例（Pointers / address surface / examples）

- [ ] CHK013 - 「§ 节锚解析成功」的匹配规则是否写出——标题即地址，但精确匹配、大小写、标点、双语标题的哪一种形态算命中、重名标题如何处置、匹配规则的 owner 在哪？[Clarity, Gap, Req §FR-021]
- [ ] CHK014 - 「必要处 + § 节锚」中的「必要处」是否可判定——SC-007 的「全部指针 100% 解析」无法发现「本应带锚却只写路径」的指针，而 A-09 / 模式范例要求路径与节锚全部可解析（更严口径）；何时必须带锚的必要性判据由哪条需求给出？[Ambiguity, Measurability, Req §FR-021, Req §SC-007, Req §A-09]
- [ ] CHK015 - SC-007 的「本特性新增的全部指针」指向哪个集合——承载指针的字段 / 载体（文档正文、常驻节、两处技能面、两个命令模板与每工具副本、framework-map 行、109 互引行）是否被逐项枚举，死指针逆样本是否覆盖每个载体类别，还是只覆盖一类？[Measurability, Coverage, Req §SC-007, Req §FR-021]
- [ ] CHK016 - 「本仓范例」除了存在且路径可解析之外，是否要求与模式相关——无关的既有文件也能通过 A-09 / SC-003 的守卫；相关性判据（它演示该模式的哪一要素）与范例标题重命名时的同批更新义务是否有可读判据？[Clarity, Coverage, Req §A-09, Req §FR-013, Req §SC-003]

## 五、可观测判据与 109 边界（Observability / 109 boundary）

- [ ] CHK017 - 「只读判据由 109 读数与既有确定性门合成」的合成规则是否写出——两源的裁决词汇、合取还是证据集、冲突或一源缺席时读什么；109 的盲区登记（per-rule 行为不可观察）下，门全绿 + 无读数会不会被读成「钉住已生效」，恰是需求禁止的 Unobserved-as-success？[Clarity, Completeness, Req §FR-008, Req §A-05]
- [ ] CHK018 - 「缺席 MUST 如实读为 Unobserved」是否与 109 的四分法自洽——109 的状态推导在源不可读 / 全部不可解释 / 显式运行身份零匹配三种缺席下产出 `not_evaluated`，只有默认或窗口零匹配才产出 `Unobserved`；FR-008 的「缺席」指哪一类，照抄会不会在 owner 页写出 109 语义的第二份错误陈述？[Conflict, Consistency, Req §FR-008, Req §A-05]
- [ ] CHK019 - SC-005 的「109 既有契约测试保持绿」与 SC-006 / FR-018 的「零新增失败（相对基线）」是否同一口径——绝对绿要求 vs 基线相对比较，基线在何处、何时、由谁捕获；「保持绿」是否应改写为具名基线比较？[Consistency, Measurability, Req §SC-005, Req §SC-006, Req §FR-018]
- [ ] CHK020 - 109 侧包含性变更的判据是否完整——「实现入口提交」作为基线参照物由谁在何时以什么命令冻结；允许差异「恰一条新增指针行」的内容是否禁止附带规范性语句（「指针行」本身未定义），除解析成功外是否还有行内结构不变量？[Measurability, Gap, Req §FR-009, Req §SC-005]
- [ ] CHK021 - 互不复述是否对称可判——109 侧 → 钉住侧由恰一行逐字节 diff 约束，钉住侧 → 109 侧（MUST NOT 定义第二个评分 / 信号目录 / 盲区表）却没有计量单位与守卫腿；SC-005 的「按各自守卫的计量单位」对这一侧的工具在哪？[Coverage, Gap, Req §FR-009, Req §SC-005, Req §FR-018]

## 六、相邻纪律边界与术语消歧（Adjacent disciplines / disambiguation）

- [ ] CHK022 - 消歧名册的成员与计数是否唯一——FR-011 / A-06 写「至少四个」，契约写五项，SC-005 的五个又换成 109 / XXII / XIV / Anchor / Seal（丢掉 version pinning）；第五项（109 的封闭层令牌 `host-prompt` / `project-rules`，owner 已有 yaml 载体）是否必须在需求层被要求——FR-003 声明第二个「层令牌」封闭集却未点名第一个；FR-010 的 XXII 边界与 FR-011 的消歧名册是否同一成员集？[Conflict, Gap, Req §FR-011, Req §FR-010, Req §A-06, Req §FR-003, Req §SC-005]
- [ ] CHK023 - 第六个近邻是否被遗漏——「钉住」作为 test-pinned literal / guard copy 的动词义已在 `closed-set-claims.md` / `expression-gates.md` / `harness-triple-definitions.md` 等 owner 文本中成文，109 亦两处以「钉住」作动词；FR-004 的 executable-pin（测试字面量钉住判据）静默吸收了该义——需求是否要求把这一义项列入消歧（或说明不列入的理由）？[Gap, Consistency, Req §FR-004, Req §FR-011, Req §A-06]
- [ ] CHK024 - 词汇表义务是否完整且可验证——FR-011 要求一条 `auto` / `proposed`、指向 owner、不同含义不合并的提案；既有词条已带一句规范性强调陈述（「重复只在指针或问题时刻重述形态下合法」）而计数单位只数键列 + 双语行，prose 的第二份陈述是否被允许？clarify 证据记录 `conflict: true` 被解释为 self-hit，Seal「钉住提交」义项分离由哪条验证承接？[Clarity, Coverage, Req §FR-011]
- [ ] CHK025 - 双语概念字面量的规范拼写是否唯一——FR-011 写 `Pinning（钉住）`（全角括号）、STR-004 写 `## Pinning (钉住)`（ASCII 括号 + 空格）、词汇表写 `Pinning (钉住)`；若计数单位按全角「概念行」计数，FR-014 强制的 ASCII 常驻节标题是否构成第二份定义（守卫转红）？哪种拼写在哪类表面是规范形？[Ambiguity, Consistency, Req §FR-011, Req §STR-004, Req §FR-014]

## 七、分发面与 instructions（Distribution surfaces / instructions）

- [ ] CHK026 - 分发面集合是否封闭且义务各有成功判据——FR-016 的每工具副本逐字节一致与 FR-017 的三行 framework-map 登记没有 SC 承接（SC-004 未列）；A-08 又允许 plan「增选其他既有消费面」，开放集合下的新增面会不会带义务而无判据？[Coverage, Traceability, Req §FR-016, Req §FR-017, Req §SC-004, Req §A-08]
- [ ] CHK027 - 常驻节的目标集与预算义务是否一致——FR-014 只要求指向 STR-001 / STR-002，契约要求三个目标（加 STR-003），SC-004 两个都不固定；A-04 把字节预算归 manage-instructions 与既有守卫（无路径、无例外形态），而 US4-AS2 说「守卫字面量随本变更同批更新」、A-04 / 契约说预算不变——移动的是哪些字面量？[Conflict, Ambiguity, Req §FR-014, Req §A-04, Req §User Story 4]
- [ ] CHK028 - 镜像一致的范围是否被限定为真正的镜像对——SC-004 说「本特性改动的每个文件」在框架源与 `.specify` 镜像间逐字节一致，但生成的 live instructions 与其模板合法不同（live-only 小节），`tests/` 文件没有镜像；排除类（生成物、仓内独有资产）是否应在需求层写明？[Clarity, Consistency, Req §SC-004, Req §FR-017]
- [ ] CHK029 - 「不新增目录」与证据落点是否相容——FR-017 MUST NOT 新增目录（patterns 已存在为唯一说明），而 FR-018 / SC-008 要求在 `test-evidence/` 冻结基线（plan 用新子目录 `container-baseline/`）；`test-evidence/` 下的新子目录是否属于被禁的「目录」，豁免口径在哪？[Consistency, Req §FR-017, Req §FR-018, Req §SC-008]
- [ ] CHK030 - fresh-init 夹具的「证明」是否可判定——证明对象（三份文档逐字节安装 + 生成器产出常驻节 + 指针在场）与夹具基线（既有 init 夹具先例）是否逐项写出，还是只留一句「fresh-init 夹具 MUST 证明」？[Measurability, Completeness, Req §FR-017, Req §SC-004]

## 八、守卫、逆样本与容器审计（Guards / inverse samples / container audit）

- [ ] CHK031 - 守卫名册与计数是否被需求锚定——FR-018「至少覆盖」清单的成员是否封闭（哪些新检查必做、落哪三个模块由契约固定）；FR-012 的六个决定分支只在散文里顺序出现、未被编号计数，FR-013 的模式则显式 A–E——守卫断言的「six branches / five patterns」中哪个计数有需求锚，哪个只来自契约？[Completeness, Traceability, Req §FR-018, Req §FR-012, Req §FR-013, Req §SC-003]
- [ ] CHK032 - 逆样本义务是否逐检查、可记录且粒度足够——「每个新检查带逆样本」是否要求红腿在落盘副本上执行并在证据中留档（未记录即不算守卫）；一个五清单审计只用一个虚构成员变异能否覆盖五项清单的每条腿，还是每清单各需一腿？[Measurability, Gap, Req §FR-018, Req §SC-001, Req §SC-006]
- [ ] CHK033 - 容器审计能否只凭需求文本判定——五份清单的构成（inventory 输出减 `generated_at` 易变行、scanner 路径、network 脚本、store 名、门禁 finding 行）只存在于 plan / 契约，FR-018 只给一个复合比较单元与空差异集；易变行排除、派生命令与逐清单判定是否应在需求层写明？[Measurability, Conflict, Req §FR-018, Req §SC-006]
- [ ] CHK034 - 零新增机制的清单是否单一且封闭——FR-019、A-05、SC-006 与 US4-AS4 各给一份不一致的枚举（网络访问 vs 网络面、调度器 vs 运行时、复合分 / 排名只在 A-05）；新 `tests/` 模块是否算「机制」，「运行时」是什么、由哪份清单可比（FR-018 的比较单元看不到 `tests/`）？[Ambiguity, Gap, Req §FR-019, Req §FR-018, Req §SC-006, Req §User Story 4]
- [ ] CHK035 - SC-006 是否二值可判——形状门的「exit 0（或按 owner 记录例外）」把例外留给一个未定形态（记录在哪、哪些字段、由谁核可），且同一条 SC 混装两类断言：零新增机制（包含性）与既有门保持绿（确定性）；`closed-set-claims.md` 要求两类断言分开，需求是否拆分？[Conflict, Measurability, Req §SC-006, Req §FR-015, Req §A-04]

## 九、假设、依赖与覆盖（Assumptions / dependencies / coverage）

- [ ] CHK036 - A-01…A-10 是否各有规范承载或显式声明为 advisory——A-10 的 MUST（计量单位由 owner 页声明）在 FR 之外；A-08 的「plan 可增选既有消费面」是开放性授权而 SC-004 是固定面表；A-09 的相关性未量化；哪些假定只记录不约束、哪些必须在 FR / SC 有承载？[Assumption, Traceability, Req §A-01…A-10]
- [ ] CHK037 - FR↔SC 覆盖是否闭合——FR-020 的增删程序（一次 owner 修订 + 同批守卫更新）与 FR-021 的重命名同批更新义务没有专属 SC 或验收场景承接；是否每条 FR 至少有一条 SC / 场景 / 守卫腿，缺口清单在哪？[Coverage, Gap, Req §FR-020, Req §FR-021, Req §SC-001…SC-008]
- [ ] CHK038 - SC-008 的 dogfooding 自证是否可读判定——「即模式 B 的一个实例」的构成要件、审计记录必须包含的字段 / 断言未写出；「自身改动被 SC-002 的扫描覆盖」对 live instructions 与每工具副本不成立（扫描范围是 `shared/`、`skills/`、`templates/`）；该 SC 应改写成什么可判定命题？[Measurability, Gap, Req §SC-008, Req §SC-002]
- [ ] CHK039 - RS-001 的 `>=3.8` 联合验收是否可证——本环境只有 CPython 3.11（tasks 阶段环境探针），「新增测试与校验在 `>=3.8` 解释器上经唯一入口通过」的验证方式（语法级检查、CI 矩阵还是声明为不可证 premise）是否写明？[Measurability, Dependency, Req §RS-001]
- [ ] CHK040 - 下游未刷新框架的义务边界是否可读——「下一次 init / refresh 前不承担义务」以什么标记判定（版本号、常驻节存在、镜像摘要），由谁在 refresh 后核验；框架源与镜像「MUST 同批携带」的相对新鲜度判据在哪？[Clarity, Edge Case, Req §Edge Cases, Req §A-07]

## Notes

- **勾选与判读**：`[x]` 表示该问题已依据需求文本（或点名的 owner 行 / plan 前提 / 契约条款）得到回答；答「否」即对 `requirements.md` 的 finding，不是一条实现任务。本阶段交付的是清单器械；逐条作答属于 analyze / review 的判定职责。
- **计数（footer）**：共 **40 条**，CHK001…CHK040；**40/40（100%）** 携带至少一个追溯锚（`[Req §…]` / `[Ambiguity]` / `[Gap]` / `[Conflict]` / `[Assumption]`），满足 ≥80% 下限；soft cap 40 未超出；CHK 编号唯一且顺序连续；无 `Verify` / `Test` / `Confirm` / `Check` 开头的实现检验式条目；无仅能靠运行产品回答的条目。
- **维度与章节读数、FR / SC / A 覆盖矩阵**：`../test-evidence/checklist-selfcheck.txt`（程序读数：主维度直方图、章节计数、逐 FR / SC / A 的条目归属、禁用开头与编号连续性断言）。
- **机械读数（2026-12-03，本阶段当场取证）**：`validate-requirements.py` → `status: ok`，**255 行 / 29 definition rows / 4 shared strings / 0 error / 0 warning**（`../test-evidence/checklist-requirements-validator.txt`）；程序计数（`../test-evidence/checklist-spec-readings.txt`）：21 FR / 8 SC / 4 STR / 10 A / 5 US / 18 场景 / 9 Edge Cases；契约 6 文件 44 条款（6+8+8+5+6+11）；`data-model.md` 8 实体 / 16 不变量 / 20 校验规则；`plan.md` 24 行宪法检查；`quickstart.md` 8 场景；`tasks.md` 35 任务行。
- **same-author 检测门与采纳率**：门按「不触发」分支处置（前序阶段执行体撰写、早于本会话）；仍按更强路径委派 3 个 fresh-context 只读检测代理（互斥范围），合计 34 条原始发现；**40 条 CHK 全部承载**（0 驳回；2 条经裁定重述范围：FR-012 六分支为散文列举、缺口是计数固定性；FR-009 差异行已内容受限、缺口是「指针行」定义与基线捕获义务）；检测代理 6 条异常行映射到 CHK009 / CHK024 / CHK034，无阻塞。完整记录与逐条归属：`../test-evidence/checklist-detection-record.md`。
- **待下游裁定的观察（不阻塞本阶段）**：本清单的 `[Conflict]` / `[Gap]` / `[Ambiguity]` 条目指出的候选确认点——形态名次缺声明（CHK006）、可执行钉无层令牌（CHK007）、强调与复制的判别式（CHK008）、复设计量缺口（CHK009）、Unobserved 与 109 四分法（CHK018）、包含性行内不变量（CHK020）、互不复述不对称（CHK021）、消歧计数分裂（CHK022）、第六义项（CHK023）、双语拼写（CHK025）、常驻节目标集与预算字面量（CHK027）、镜像范围（CHK028）、新目录豁免（CHK029）、守卫计数锚（CHK031）、逆样本粒度（CHK032）、容器审计五清单（CHK033）、零机制清单分裂（CHK034）、SC-006 混装（CHK035）、FR-020 / FR-021 覆盖（CHK037）、SC-008 可判定性（CHK038）、3.8 验收方式（CHK039）——由 `/speckit.analyze` 或实现阶段按判据取证，不在本阶段预先裁定。
- **本阶段无 plan-owned 改动**：本文件位于 `checklists/`；`plan.md` / `data-model.md` / `contracts/` / `quickstart.md` / `research.md` / `feature-ref.md` / `requirements.md` / `tasks.md` 未被触碰，故无 `PLAN-EDIT:` 声明。
- **新增而非覆盖**：本文件为 checklist 阶段**新增**清单；requirements 阶段产出的 `checklists/requirements.md` 保持原样（未被覆盖、未刷新）。同轮不生成 recheck 文件（本阶段无「回答早前条目」的动作）。
- **Feature 状态**：本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol，checklist 不发起 `Implemented → Ready for Review` 迁移，仅产出清单；`.specify/features.md` 行 120 维持 `Planned`，索引与详情无需变更。