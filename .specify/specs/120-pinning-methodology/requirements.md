# Requirements Specification: Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）

**Requirement Branch**: `120-pinning-methodology`  
**Created**: 2026-12-02  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "需要系统性的整理"钉住"的内容的特性,将"钉住"这个特性和之前开发的"指令遵从度"特性统一考虑,做成一套正规的方法论,从"定义(definitions)"到"指导(guidelines)","模式(patterns)"等方面将"钉住"这个特性显性化,最终通过命令,技能,instruction等机制落地到框架所开发的项目中. 在真实项目的实践中之所以要"钉住"某段文本是因为agent在逐层批露的执行流程中可能会忽略某段文本以及其中的指令和规则,通过在不同的层次中(SKILL.md,references,...)钉住某段文本可以决定对应文本的批露规则和优先级, 在某些流程中多次钉住同一个文本多次可以加强LLM对某些主题的注意力从而实现"强调"的效果."

## Related Feature *(mandatory)*

**Feature ID**: 120  
**Feature Name**: Pinning Methodology（钉住方法论）

## Overview

把「钉住（Pinning）」从散落于既有 skill 实践中的隐性做法，显性化为一套正规、可判定的方法论，并与既有「提示遵从度评价」（Feature 109）统一于一个明确分工：**本方法论定义「怎么钉」，109 定义「怎么评价遵从度」**。交付形态为三层成文——definitions（唯一 owner 页）→ guidelines（行为指导）→ patterns（可复用模式）——再经既有分发面（skills、instructions 常驻层、命令模板、框架地图、镜像与 init）落地到框架所开发的项目；落地零新增机制（「零新增机制」的成员集归 FR-019，本行不复述）。

**用户前提（作为待核验的研究前提，不预设为结论）**：逐层披露（progressive disclosure）的执行流程中，agent 可能忽略某段文本及其中的指令与规则；在不同层次（SKILL.md、references、…）钉住同一段文本，可以决定该文本的披露规则与优先级；多次钉住同一文本可以加强注意力、实现「强调」。

**证据锚（本仓实读，2026-12-02）**：

| 证据 | 事实 | 对应裁决 |
|---|---|---|
| `skills/external/improve-skills/references/skill-slimming-principles.md` | 逐层披露阶梯 L0（frontmatter 描述）→ L1（`SKILL.md` 躯体，触发时加载，~5K token 预算）→ L2（`references/`，按需读取）→ L3（`scripts/`，执行、近零 token）；预算与形状门 `skills/external/improve-skills/scripts/skill-shape.py` | A-03、A-04、FR-003、FR-012 |
| `skills/external/improve-skills/references/constraint-placement.md` | 150 次对照实验：位置主导（约束贴近生成点 ~99.5% vs 中段基线 ~75.8%）；泛化提醒实测无效（~77.4%，最难约束 0%）；**同一块复制到两处可降低遵从度（注意力稀释）**；修复阶梯要求「去重、一源」 | A-02、FR-006、FR-007 |
| `skills/external/improve-skills/references/pushdown-optimization.md` | 下推优化程序：L1→L2→L3 的逐层搬移、指针形态、稳定节锚与退出闸门 | A-03、FR-012、FR-021 |
| `shared/definitions/prompt-adherence-definitions.md` | 109 的唯一 owner：只读、确定、离线；双层模型、六行信号目录、六类盲区（含 `in-turn-rule-behavior`、`instruction-drift-between-reconciles`）、读取契约与红线（零新增存储/采集/评分） | A-05、FR-008、FR-009 |
| `.specify/shared/guidelines/one-source-of-truth.md` | 单一事实源：指针而非复制；摘要指针须让行动读者仍打开 owner；合法重复仅三类（机器再生成副本、测试钉住的字面量、dated 记录） | FR-004、FR-005、FR-010、FR-020 |
| `.specify/shared/definitions/re-anchoring-definitions.md` | 宪法 XXII 的 owner：运行内规则重读环与 T0/T1/T2 重载分层 | FR-010 |
| `templates/instructions-template.md` + `.specify/instructions.md` | instructions 常驻小节 = 摘要 + 指针形态的既有先例（如 `## One Source Of Truth`、`## Re-Anchoring`）；house pattern = owner 文档（细节）→ 常驻节（摘要+指针）→ 契约测试（漂移守卫），owner: `shared/guidelines/ask-record-repeat.md` | FR-014、FR-017 |
| `shared/patterns/`（既有五个模式文件） | patterns 层已存在并按主题一文一件；guidelines / patterns / workflow 的分工参照 `shared/definitions/framework-map.md` 尾注 | FR-013、FR-017 |
| `skills/external/improve-skills/SKILL.md` `## Hard Constraints` | 集中、后置、目标可检的硬约束块（放置模式的现行范例） | FR-013（范例）、SC-003 |

**边界与口径**：本特性只新增方法论文档、既有分发面的指针接线与测试层守卫；不改 109 的读取语义、目录、盲区或红线（仅至多一行互引指针）；不改 smoke/red-run 等既有验证词表；不新增 `/speckit.*` 命令或技能。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 Feature reuse-first 裁决（推荐新建 Feature）**：按宪法 VII 的 reuse-first 与 `shared/workflow/feature-integration.md` § Feature Binding Rules 的 binding-precedent heuristic 裁决：**新建 Feature「Pinning Methodology（钉住方法论）」**，不绑定 109。理由：(a) 能力不同——109 拥有「怎么评价遵从度」（只读消费者，红线明禁新增存储/采集/评分），本特性拥有「怎么钉」的 authoring 方法论与落地；把 authoring 并入 109 会迫使 109 扩张其已声明的评价边界并触碰其红线。(b) Binding-precedent——109 无同主题 sibling spec（证据倾向 create）。(c) 入口描述本身要求二者以「边界 + 互引」统一，而非合并。(d) 既有候选 Feature 逐一排除：013 Skills 系统与 008 Instructions 是命令/能力面而非放置方法论，111 Best Practices 是内容模块，027 Team/019 Agents 无关。**注册执行**（`.specify/features.md` 行 + 详情文件，状态 `Draft`）按协议留给 clarify 检查点执行；本裁决与理由先行记录于此，供 clarify 逐字执行（Ask-Record-Repeat：记录规则而非仅实例）。
- **A-02 「强调」的证据诚实口径**：用户前提「多次钉住加强注意力」只在其**实测形态**内被采纳——(i) 具体规则文本贴近生成/决策点时遵从度最高（位置主导）；(ii) 泛化提醒（只有指针、无具体文本）实测为 no-op；(iii) 同一内容块在多处复制实测可**降低**遵从度。因此「强调」被定义为**把规则的具体契约语句重述在其决策点（problem-time）**，而不是在 N 处复制内容；该证据的数据 owner 是 `constraint-placement.md`，本方法论只引用、不复述数值表。
- **A-03 钉住层级模型组合既有 owner**：层级模型不新造阶梯，而是组合并引用既有层：skill 披露阶梯 L0–L3（owner: `skill-slimming-principles.md`）、项目级 instructions 常驻层（owner: `shared/workflow/symlink-model.md` + manage-instructions）、概念 owner 页层（definitions/guidelines/patterns 自身）、命令模板躯体层（owner: `templates/commands/` 的再生成机制）。钉住 owner 只声明层令牌闭集与语义，不复述各层机制。
- **A-04 预算 owner 不变**：L1 预算与形状门归 `skill-shape.py` + `skill-slimming-principles.md`；instructions 的字节预算与小节守卫归 manage-instructions 与既有生成/守卫机制。本方法论只引用这些 owner，不携带阈值字面量；被触达的 `SKILL.md` MUST 让形状门保持 exit 0（或按 improve-skills Hard Constraint 3 记录例外）。
- **A-05 可观测判据复用而不新造**：`钉住是否生效` 由 109 的只读读数（按运行/纵向）与既有确定性门合成；缺席 MUST 按 109 owner 的读取状态推导（路径指针：`shared/definitions/prompt-adherence-definitions.md` § Observation state derivation(观察状态推导)），任何推导结果绝不读成成功，本方法论 MUST NOT 复述该推导规则；不新增任何机制（「零新增机制」的成员集归 FR-019，机械判据归容器审计契约 C-41；109 红线原样保留）。
- **A-06 概念新颖性与术语消歧**：`Pinning（钉住）` 是本仓**新概念**——经检索，`shared/definitions/`、`shared/guidelines/`、`shared/patterns/` 无既有 owner 页（grep 证据见本阶段调研）。必须与五个近邻消歧：Anchor（行动级目标档案，`shared/definitions/anchor-definitions.md`）、Re-Anchoring（运行内规则重读，`shared/definitions/re-anchoring-definitions.md`）、依赖版本钉住（version pinning，工具/依赖面）、Seal Record 的「钉住提交」（pinned commit；词汇表该行已在用「钉住」字面）、prompt-adherence 层令牌（owner: `shared/declarations/facts/prompt-adherence-layers.yaml`；成员值域不复述；与本特性的钉住层令牌是两个封闭集，不得共用裸词）。术语提案在 wrap-up 以 `origin=auto` / `status=proposed` 登记，含义指向新 owner 页。第六候选义项——既有 owner 文本中「钉住」的动词用法（test-pinned literal / guard copy；如 `shared/guidelines/closed-set-claims.md`、`shared/workflow/expression-gates.md`、`shared/definitions/harness-triple-definitions.md` 的既有表述）——显式不列入消歧近邻：它是本方法论 placement act 的一个实例形态（FR-004 的可执行钉：以确定性检查实现 owner 判据、由测试字面量钉住该判据），与本概念同义而非异义，不构成需要分名的近邻；此即 CHK023 第六义项的需求级回答。
- **A-07 Two Hats 口径**：全部编辑落框架源（`shared/`、`skills/`、`templates/`），`templates/commands/` 经既有 `regen-command-copies.py` 再生成副本；`.specify/` 对应文件是生成镜像，不手改；分发经 publish → install → `specify init`。`docs/` 站内容不属于交付面（仅做 docs-sync 评估）。
- **A-08 「通过命令/技能/instruction 落地」的读法**：采用既有分发面，不新增命令或技能——技能创作/改进面（`skills/external/create-skills/`、`skills/external/improve-skills/`）、指令面（`templates/instructions-template.md` + live 常驻节 + `manage-instructions`）、命令模板（`templates/commands/skills.md`、`templates/commands/instructions.md`）、框架地图与镜像/init。plan 可增选其他**既有**消费面，但 MUST NOT 以本特性为由发明新命令/技能/运行时（宪法 IX/YAGNI）；实际增选面 MUST 逐一纳入交付断言面（本 plan 已固定：常驻节、两处技能面、两个命令模板 + 每工具副本、framework-map 三行）；两处技能面入口指针的断言形态 = 在场 + 路径可解析——可解析性由 SC-007 承载，SC-004 不字面承载该面（避免同一事实的第二定义点，XIV）。任何增选面 MUST NOT 引入 FR-019 成员集的任何成员。
- **A-09 范例必须真实存在**：模式与指导中引用的每个「本仓范例」MUST 是已存在且路径/节锚可解析的载体；不得引用发明出来的文件或路径（本 spec 的「证据锚」表即首批候选）。
- **A-10 复述守卫的计量单位**：仿 116 的「定义 vs 提及」先例（见 `.specify/specs/116-red-run-evidence/requirements.md` 的 `FR-009`），「第二份功能定义」只按 owner 页声明的**锚定定义形态**（闭集令牌行、层表、钉形态表等）计量；散文提及与指针行不计数。计量单位本身由钉住 owner 页声明，守卫按该声明执行。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 打开一页即可判定「钉住」是什么、改变什么 (Priority: P1)

一名框架维护者或 agent 需要判断「这条规则该不该钉、钉住改变了什么」时，只打开钉住方法的唯一 owner 页，即可得到一组可判定的答案：被钉住的对象是什么（某个既有 owner 所拥有的规范性语句）、可以钉在哪些层（封闭层令牌集）、钉住改变的两件事（披露时刻与优先级）、重复与强调的边界、何时不该钉（反模式）、以及「钉住是否生效」的只读判据。其他表面只以路径 + 节锚指向本页。

**Why this priority**: 没有唯一且可判定的定义，「钉住」就退化为又一层散文，后续指导与模式都失去判据来源；这是本特性的核心交付。

**Independent Test**: 对 owner 页跑结构契约测试：自声明拥有的全部事实面齐备、层令牌/钉形态/反模式为封闭集且被守卫逐项断言；对任一必备面做删除或弱化变异，守卫转红，复原转绿。

**Acceptance Scenarios**:

1. **Given** 只读 owner 页，**When** 读者要判定任一钉住行为，**Then** 能在该页找到对象、层模型、披露/优先级语义、重复/强调边界、反模式与可观测判据，且每项都有可执行的判定规则而非仅描述。
2. **Given** 两层承载同一条规则且表述不一致，**When** 按 owner 的优先级语义判定，**Then** owner 语句胜出、分歧层被判为待转成指针的陈旧副本，而不存在「按出现次数投票」的规则。
3. **Given** 一条尚未有 owner 的规则，**When** 有人试图先钉住它，**Then** owner 页的规则要求先指定该规则的 owner（one-source-of-truth 第一动作），钉住本身不得充当首个定义。

---

### User Story 2 - 按指导决定钉不钉、钉在哪一层、钉几次 (Priority: P1)

一名作者发现某条规则「写了但被忽略」，需要一套可执行的行为指导：先确认症状（无观测症状不钉）、按规则类型与消费时刻选层、决定钉几次（单一 owner 语句 + 决策点重述，而不是数量堆叠）、如何验证「不再被忽略」、如何在 L1 预算内共存、以及何时应把散文钉换成脚本/结构约束。

**Why this priority**: 用户前提的核心诉求是「被忽略的规则如何不再被忽略」；指导页把定义层的判据转化为可操作的决策分支，是方法论可用的关键。

**Independent Test**: 对指导页跑结构契约测试：每个决策分支在场并终结于一个可执行动作；指导页对语义与阈值只引用 owner（无外部 owner 的字面量复述由机械扫描断言——计量单位复用 SC-002 的 owner 声明形态并带逆样本；人工抽查仅作辅助，不作验收证据）；把它应用于一个夹具场景（一条被忽略的高风险规则）可走通到「问题时刻契约行」或「L3 脚本」的结论。

**Acceptance Scenarios**:

1. **Given** 一条在高难度决策点被反复忽略的规则，**When** 作者按指导选择策略，**Then** 指导路由到「问题时刻重述具体契约语句 + 指回 owner」的形态，而不是泛化提醒。
2. **Given** 一条可完全机械判定的规则（如枚举/格式/计数），**When** 作者按指导选择载体，**Then** 指导路由到 L3 可执行钉（脚本/结构约束），散文只留契约行与指针（契约行是 FR-004 的合法钉形态，不构成 FR-007(5) 定义的「散文钉」）。
3. **Given** L1 躯体已接近预算上限，**When** 作者要为一个新规则加位置，**Then** 指导要求先把细节下推到 L2/L3 并保留指针，并以形状门裁决收口。
4. **Given** 没有任何观测症状或证据，**When** 作者考虑钉住，**Then** 指导判定「不钉」（证据先于缺陷；缺席状态按 109 的读取状态推导记录、不作缺陷）。

---

### User Story 3 - 用既有模式完成放置并避开反模式 (Priority: P2)

一名作者需要照着一个可复用的式子完成放置，而不是每次从原则推导：模式集至少覆盖「L1 契约行 + L2 锚点 + L3 脚本」「跨层指针化重复（强调但单一事实源）」「问题时刻指针」「契约钉死 vs 可下推内容的判定」「反模式与修复」；每个模式带有适用/不适用判据与本仓真实范例。

**Why this priority**: 模式把方法论从「读懂」降到「照做」；反模式则防止最常见的两种误用（把重复写成复制、把强调写成膨胀）。

**Independent Test**: 对模式集跑结构契约测试：五个模式在场、各自含适用/不适用判据与可解析范例；每个模式对定义 owner 有指针；范例路径与节锚全部解析成功；种入一个死指针使守卫转红。

**Acceptance Scenarios**:

1. **Given** 一条必须随 SKILL 触发的契约规则，**When** 作者应用模式 A，**Then** 得到三层放置（L1 契约行、L2 锚点细节、L3 可执行检查）且各层只以指针互达。
2. **Given** 作者被要求「把这条规则到处多写几遍以强调」，**When** 应用模式 B/C，**Then** 产出单一 owner 语句 + 常驻摘要指针 + 决策点重述的形态，内容复制被明确拒绝并给出最接近的合规实现。
3. **Given** 一段内容是否必须留在 L1 存在分歧，**When** 应用模式 D，**Then** 按「契约强制内联 / 可下推细节」判据给出结论与证据（含 spec 或契约测试的强制来源，若有）。
4. **Given** 一份把重复写成复制、把强调写成膨胀的候选改动，**When** 按模式 E 审计，**Then** 每个反模式被点名、给出失败原因与纠正形态，并指向对应正模式。

---

### User Story 4 - 方法论随既有分发面到达框架所开发的项目 (Priority: P1)

一个新初始化的下游项目应通过既有分发机制获得完整方法论：`shared/` 的三份文档随 init 安装；instructions 模板携带常驻摘要指针小节并在 live 文件生成；技能创作/改进面与命令模板各带一条入口指针；框架地图登记新文档。全程不存在「`specify init` 之后手工打补丁」的实例修复。

**Why this priority**: 方法论若不能到达消费项目，就只是本仓的内部笔记；「落机制侧而非实例侧」（Two Hats）是宪法 XI 的硬要求。

**Independent Test**: 按产物类跑分发检查——镜像对（`shared/`、`templates/`、`skills/external/` 源 → `.specify` 副本）逐字节一致；生成物以结构不变量断言（live 常驻小节存在、每工具命令副本再生成一致）；无镜像面（`tests/` 与证据文件）显式登记；用 fresh-init 夹具证明新文档与常驻小节被安装；对触达的 `SKILL.md` 跑形状门；对 instructions 跑既有小节守卫。

**Acceptance Scenarios**:

1. **Given** 框架源新增的 owner/指导/模式文档，**When** 执行既有镜像投影与 init 流程，**Then** 安装副本逐字节一致且 fresh-init 夹具可见全部文档。
2. **Given** instructions 模板新增/变更常驻小节，**When** 生成 live 文件，**Then** 模板与 live 双侧各恰有一节，形态为摘要 + 指针，且既有字节预算与小节计数守卫保持绿（守卫字面量随本变更同批更新）。
3. **Given** 技能面与命令模板新增入口指针，**When** 运行形状门与命令副本再生成，**Then** 形状门 exit 0（或按 owner 记录例外）、副本与模板逐字节一致。
4. **Given** 本特性全部改动，**When** 做容器审计，**Then** 没有新增 FR-019 成员集中的任何机制；既有门禁扫描命中不增。

---

### User Story 5 - 与提示遵从度评价的边界两侧互引、互不重定义 (Priority: P2)

一名读者从 109 的遵从度评价出发，或从钉住方法论出发，都能找到另一侧的边界声明：109 定义「怎么评价遵从度」，本方法论定义「怎么钉」；钉住的「是否生效」通过 109 的既有读数观察；两侧以指针互引，彼此都不复述对方的目录、盲区或规则。

**Why this priority**: 用户明确要求与「提示遵从度评价」（Feature 109）统一考虑；边界若不清，二者会互相漂移成第二真源，违反 XIV。

**Independent Test**: 对两侧跑互引守卫：钉住 owner 页对 109 owner 的指针解析成功；109 侧恰有一条互引指针且 109 的既有契约测试相对实现入口失败名基线零新增；两侧均无对方的目录/阈值复述（按 109 守卫与钉住守卫的计量单位分别检查）。

**Acceptance Scenarios**:

1. **Given** 钉住 owner 页，**When** 读者寻找「钉住是否生效」的判据，**Then** 被指向 109 的读数与既有门，而不是一个新建的评分。
2. **Given** 109 的 owner 页，**When** 读者寻找「怎么钉」，**Then** 找到至多一行指向钉住 owner 的互引指针；该文件相对实现入口基线的逐字节 diff 恰为该指针行一条，其余内容（含信号目录、盲区登记与红线）逐字节一致。
3. **Given** 任一新增检查或评分面，**When** 做红线审计，**Then** 不存在新的遵从度评分、传感器或采集点（109 红线原样成立）。

---

### Edge Cases

- **规则尚无 owner**：钉住不得成为首个定义；先指定并声明 owner（one-source-of-truth 第一动作），再钉。
- **两个候选 owner 同时声称同一规则**：按 owner-selection order（code → 生成物 →  authored 文档）裁定唯一 owner；另一处转成指针；本特性 MUST NOT 产生第二份定义页。
- **规则本身「位置免疫」**（判据：属于放置实测中不随位置变化的规则类别；类别与数值归 `skills/external/improve-skills/references/constraint-placement.md`，只按路径引用、不复述类别）：不以散文钉（定义见 FR-007(5)：以散文为唯一钉、无具体契约句与 owner 指针；只消耗预算而不改变行为）；可完全机械判定者改走 L3 可执行钉（限定词同 FR-007(5)，路由见 FR-012）。
- **L1 已超预算仍被要求内联**：先下推细节至 L2/L3 并保留契约行与指针；不可下推者按形状门 owner 记录例外（含前后数值），不得静默超预算。
- **用户明确要求「复制到多处」**：把要求转译为指针形态的强调 + 决策点重述；若用户坚持内容复制，MUST 显式呈报与 XIV 的冲突并给出最接近的合规实现——用户坚持也不得复制：呈报后要么落到合规替代（指针形态 + 问题时刻重述），要么停下等待用户裁决；不静默遵从、不静默丢弃。
- **指针指向被重命名的标题**：标题是地址面；重命名 MUST 在同批更新全部引用（owner: pushdown-optimization § Pass 2）；守卫以「解析失败即红」检查。
- **可执行钉与 owner 判据不一致**：owner 胜出；脚本修复，并由测试字面量钉住 owner 的判据（guard copy，合法重复之一）。
- **下游项目尚未刷新框架**：在下一次 init/refresh 前不承担新方法论的义务；框架源与镜像 MUST 同批携带。
- **「钉住」字面与既有用法冲突**：Seal Record 行已在用「钉住提交」；新概念以双语形态与消歧节区分，词汇表提案不得把两种含义合并为同义词。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 框架 MUST 建立唯一 owner 页 `shared/definitions/pinning-definitions.md`（[[STR-001]]；框架源；安装副本为 `.specify/shared/definitions/` 镜像），并在开头声明它拥有的事实面：钉住的对象与定义、层级模型、钉形态、披露与优先级语义、重复与强调边界、反模式清单、模式集成员（五个模式的封闭名册及指向模式文件的指针；FR-020）、可观测判据、与相邻纪律（XIV / XXII / 109）的边界、术语消歧、定义 vs 提及的计量单位（A-10）。任何其他表面 MUST 以「路径（+ 节锚）」引用本页，MUST NOT 复述其闭集、表格或阈值。
- **FR-002**: owner 页 MUST 定义钉住的对象为某个既有 owner 页所拥有的规范性语句（规则 / 契约行——即可被确定性守卫断言或被执行者遵循的陈述，其 owner 页以定义形态承载），并把「钉住（Pinning）」定义为：为决定该规则 (a) 在消费链的哪些时刻被披露、(b) 多处承载时何者为准，而对该规则所做的跨层放置行为。钉住 MUST NOT 成为规则的首个或唯一定义；无 owner 的规则 MUST 先按 one-source-of-truth 的 owner-selection order（code → 生成物 → authored 文档）指定其 owner、把规则先落到该 owner 页，再钉。
- **FR-003**: owner 页 MUST 声明封闭的钉住层级模型，至少组合四族既有层级且逐族以路径引用其机制 owner、不复述机制：skill 逐层披露阶梯 L0–L3（owner: `skills/external/improve-skills/references/skill-slimming-principles.md`）、项目级 instructions 常驻层（owner: `shared/workflow/symlink-model.md` 与 `skills/internal/manage-instructions/`）、概念 owner 页层（definitions / guidelines / patterns 自身）、命令模板躯体层（owner: `templates/commands/` 的副本再生成机制）。层令牌集合封闭；增删层 MUST 是一次 owner 修订且同批更新守卫。
- **FR-004**: owner 页 MUST 声明封闭的钉形态集与其准入判据：指针（路径 + 节锚；不携带新规范）、摘要指针 / 契约行（一句规范性提示 + owner 路径；意图行动的读者仍 MUST 打开 owner）、可执行钉（以确定性检查实现 owner 判据，并由测试字面量钉住该判据）、机器再生成副本（镜像 / 每工具副本；永不手改，带漂移检查）。内容形态复述（owner 的表、阈值、枚举）MUST NOT 是可准入的钉形态。
- **FR-005**: owner 页 MUST 定义钉住改变的两件事：披露时刻 / 频率（各层何时进入上下文）与优先级（owner 语句高于任何钉；钉之间按 owner 页声明的形态次序判定；指针不产生规范）。多层冲突时 MUST 以 owner 为准，并把分歧层按 one-source-of-truth 的修复方向转为指针；owner 页 MUST NOT 复述各层机制细节，只以路径引用其 owner。
- **FR-006**: owner 页 MUST 把「强调」定义为：把规则的具体契约语句重述在其决策点（problem-time），而不是在多个位置复制同一内容；依据 MUST 引用 `skills/external/improve-skills/references/constraint-placement.md` 的实测结论（位置主导、泛化提醒无效、块复制可降低遵从度），MUST NOT 复述其数值表。重复钉住仅在保持单一 owner 语句、且每处为指针 / 契约行形态时合法；内容复制 MUST 被判为反模式。
- **FR-007**: owner 页 MUST 携带封闭的反模式清单，至少含：(1) 钉住即复制（复述 owner 内容）；(2) 强调即膨胀（以重复把 L1 推过预算）；(3) 泛化提醒代替问题时刻的具体契约行；(4) 无 owner 的钉（钉作为首个定义）；(5) 对位置免疫的琐碎规则或可完全机械判定的规则仍以散文钉住。**「散文钉」在此定义（本特性唯一处的定义声明，其他位点只作指针）：以散文为唯一钉——既无具体契约句、也无 owner 指针；契约行与指针是 FR-004 的合法钉形态，不属于散文钉。** 每条 MUST 给出症状、失败原因与纠正形态（纠正形态引用模式层，不内联整段指导）。
- **FR-008**: owner 页 MUST 定义「钉住是否生效」的只读判据，由两部分合成：109 的提示遵从度读数（按运行 / 纵向；owner: `shared/definitions/prompt-adherence-definitions.md`）与既有确定性门（`skills/external/improve-skills/scripts/skill-shape.py`、`skills/external/improve-skills/scripts/redline-check.py`、既有契约测试、`scripts/python/surface-interface-check.py`，按路径引用）。缺席 MUST 按 109 owner 的读取状态推导（路径指针：`shared/definitions/prompt-adherence-definitions.md` § Observation state derivation(观察状态推导)），任何推导结果 MUST NOT 读为成功；本页 MUST NOT 复述该推导规则；本特性 MUST NOT 新增任何机制（成员集归 FR-019）。
- **FR-009**: owner 页 MUST 声明与 109 的分工边界：109 拥有「怎么评价遵从度」（只读、确定、离线、只消费既有传感器），本方法论拥有「怎么钉」；两侧 MUST 互引——本页（即 [[STR-001]] 所在页面）以路径引用 109 owner，109 侧 MUST 在框架源 `shared/definitions/prompt-adherence-definitions.md` 上获得恰一条指向本页的互引指针（安装副本 `.specify/shared/definitions/prompt-adherence-definitions.md` 随既有镜像投影派生，永不手改）。该 109 侧修改 MUST 是可判定的包含性变更：基线 = 本特性实现入口提交上的该框架源文件，比较单元 = 该文件逐字节 diff，允许差异集 = 恰一条新增的互引指针行（内容为指向 [[STR-001]] 的路径引用），其余部分逐字节一致，且该指针行解析成功（结构不变量）。本页 MUST NOT 定义第二个遵从度评分、信号目录或盲区表；109 侧 MUST NOT 复述钉住规则。
- **FR-010**: owner 页 MUST 声明与 Re-Anchoring（宪法 XXII）的边界：重锚拥有运行时重读环及其 T0/T1/T2 分层（owner: `shared/definitions/re-anchoring-definitions.md`），钉住拥有跨层放置；本页 MUST 以路径引用该 owner、MUST NOT 复述其分层或方向问句。与 One Source of Truth（宪法 XIV）的相容形态由 FR-004 / FR-005 定义，并 MUST 以路径引用 `shared/guidelines/one-source-of-truth.md`，MUST NOT 另造「合法重复」的第四种形态。
- **FR-011**: owner 页 MUST 以双语形态（`Pinning（钉住）`）声明该概念，并消歧五个近邻：Anchor（行动级目标档案，owner: `shared/definitions/anchor-definitions.md`）、Re-Anchoring（owner: `shared/definitions/re-anchoring-definitions.md`）、依赖版本钉住（version pinning，工具 / 依赖面；路径锚：`pyproject.toml` 的依赖声明）、Seal Record 的「钉住提交」（pinned commit；owner: `scripts/python/seal-utils.py` 的封装回执 schema，`pinned_commit` 字段）、prompt-adherence 层令牌（owner: `shared/declarations/facts/prompt-adherence-layers.yaml`；成员值域不复述；与本特性的钉住层令牌是两个封闭集，不得共用裸词）。词汇表侧 MUST 以 `origin=auto` / `status=proposed` 提案登记 Pinning 词条，并在含义中指向本 owner（该词条为 `proposed` forward-pointer，解析时点的例外按 FR-021 声明）；同一「钉住」字面的不同含义 MUST NOT 被合并为同义。
- **FR-012**: 框架 MUST 发布 authoring 指导页 `shared/guidelines/pinning-guidelines.md`（[[STR-002]]；+ 镜像），给出可执行行为指导：何时该钉（先有观测症状；无症状不钉；位置免疫的琐碎规则不以散文钉（定义见 FR-007(5)）——限定词与 L3 路由见 Edge Cases 第 3 条）、在哪一层钉（按规则类型与消费时刻选层）、钉几次（单一 owner 语句 + 决策点重述的形态；不以数量代替形态）、如何验证未被忽略（引用 FR-008 的可观测判据）、如何与 L1 预算共存（细节下推 L2/L3 并留指针；形状门按 owner 裁决）、何时改判为脚本 / 结构约束（可完全机械判定的规则走 L3，Program-First）。指导页对语义与阈值 MUST 引用 owner，MUST NOT 复述闭集或字面量。
- **FR-013**: 框架 MUST 在既有 patterns 层（[[STR-003]]；`shared/patterns/`，+ 镜像）发布可复用模式集，至少覆盖：(A) L1 契约行 + L2 锚点 + L3 脚本；(B) 跨层指针化重复（强调但单一事实源）；(C) 问题时刻指针（problem-time routing：在决策点重述具体契约语句并指回 owner）；(D) 契约钉死 vs 可下推内容的判定；(E) 反模式与修复（复制式重复、膨胀式强调等）。每个模式 MUST 含适用 / 不适用判据、一个本仓已存在且路径可解析的范例、以及对定义 owner 的指针；模式集 MUST NOT 内联定义层的闭集或阈值。
- **FR-014**: instructions 模板（`templates/instructions-template.md`）与生成的 live 文件（`.specify/instructions.md`）MUST 各携带一个 `## Pinning (钉住)` 常驻小节（[[STR-004]]），形态为摘要 + 指针（指向 [[STR-001]] / [[STR-002]] / [[STR-003]]），并 MUST 遵守 instructions 的字节预算与既有小节计数守卫；计数守卫的字面量随本变更同批更新（它们是 guard copy，不是第二真源）。该小节 MUST NOT 复述层模型、钉形态或阈值。
- **FR-015**: 技能创作 / 改进面 MUST 接入本方法论：`skills/external/create-skills/SKILL.md` 与 `skills/external/improve-skills/references/constraint-placement.md` MUST 各增一条入口指针（指向 [[STR-001]] / [[STR-002]]），供作者在放置决策点抵达；既有事实 owner 不变（L0–L3 阶梯、放置实测、下推程序仍归 improve-skills 的参考文件）。被触达的 `SKILL.md` MUST 通过 `skills/external/improve-skills/scripts/skill-shape.py` exit 0，或按 improve-skills Hard Constraint 3 记录例外；MUST NOT 以本特性为由重构其工作流。
- **FR-016**: 承载规则面创作的两个命令模板 `templates/commands/skills.md` 与 `templates/commands/instructions.md` MUST 各携带一条指向本方法论（[[STR-001]] / [[STR-002]]）的入口指针（不携带规则内容），并 MUST 经既有 `scripts/python/regen-command-copies.py` 再生成每工具副本，副本与模板逐字节一致。
- **FR-017**: 每个新增 `shared/` 文档 MUST 在 `shared/definitions/framework-map.md` 登记（owner 页 / 指导页 / 模式集各一行）；框架源与其 `.specify/` 镜像 MUST 逐字节一致（既有 `scripts/python/sync-mirrors.py` 机制）；fresh-init 夹具 MUST 证明安装副本携带全部新增文档与常驻小节。MUST NOT 新增 store、`.gitignore` 规则或交付面 / 运行时目录（[[STR-003]] 所指 patterns 目录已存在；本特性证据落点 `notes/` 与 `test-evidence/` 下的 per-spec 目录属既有仓内约定，不是交付面目录）。
- **FR-018**: 本特性 MUST 交付确定性守卫测试（`tests/` 层），至少覆盖：owner 页存在与自声明、闭集令牌齐备、无第二份功能定义（按 owner 声明的计量单位）、新增指针可解析、常驻小节在模板与 live 双侧、镜像一致性、两处技能面与两处命令模板的入口指针存在、109 侧互引存在、以及「未新增机制」的容器审计（成员集归 FR-019；比较单元 = 逐成员的机械派生清单，冻结于实现入口，清单集与派生命令归容器审计契约 C-41；允许差异集 = 空集）。每个新检查 MUST 带逆样本（弄坏输入使守卫转红、复原转绿）；MUST NOT 新增阻断式门禁扫描面，MUST NOT 扩宽既有扫描器模式。门禁命中零新增 MUST 按包含性声明执行：基线 = 实现入口树上的既有扫描器读数（命令与输出冻结于 `test-evidence/`），比较单元 = 扫描器逐条 finding 输出，允许差异集 = 空集。
- **FR-019**: 本特性 MUST NOT 新增「零新增机制」成员集中的任何成员。该成员集是封闭九类、也是本特性唯一的成员枚举（其他表面——FR-018、SC-006、契约、DoD、门禁与容器审计——MUST 引用本行，MUST NOT 另行枚举成员集）：命令、技能、store、扫描器、采集点、评分面、网络面、调度器、运行时目录。每类成员的机械判据（比较单元与派生命令）归容器审计契约 `contracts/guards.contract.md` C-41。schema 化的可执行钉只在既有门禁 / 测试机制内实现。`docs/` 站内容不在交付面内（必要时仅做 docs-sync 评估）。
- **FR-020**: 层令牌、钉形态、模式集与反模式类 MUST 由 owner 页以封闭集声明；增删 MUST 是一次 owner 修订 + 同批守卫更新；模式集的成员封闭性由 owner 页声明、各模式体由模式文件承载（[[STR-003]] 指定目录下的模式集文件），增删时两处与守卫 MUST 同批更新；MUST NOT 存在第二张「规则 → 层」映射表或注册表；dated 记录 MUST 保持原样、MUST NOT 被回溯改写。
- **FR-021**: 本特性出版物与接线中的每个新增指针 MUST 是仓库相对路径（必要处 + `§` 节锚）且在落盘时解析成功；标题即地址面（stable anchors，owner: `skills/external/improve-skills/references/pushdown-optimization.md` § Pass 2）；重命名被引标题 MUST 在同批更新全部引用。守卫 MUST 以「解析失败即红」检查本特性新增的全部指针，并带逆样本。例外声明：词汇表的 `Pinning (钉住)` 词条为 `proposed` forward-pointer——其目标 owner 页按计划在实现阶段落盘，解析义务的时点为该页落盘时，不回溯要求登记时解析；此为例外形态，MUST NOT 扩用。

### Key Entities *(include if requirement involves data)*

- **Placement（放置）**：某一规则在某一披露层上的一次放置；关键属性：规则 owner、层令牌、钉形态、指针/载体位置与强调角色（owner 语句 / 常驻摘要 / 决策点重述 / 无）。强调角色为 `owner-statement` 的 Placement 即该规则的定义位，不在任何钉之列。
- **Pin（钉住）**：除 `owner-statement` 之外的每一个 Placement（常驻摘要 / 决策点重述 / 无）；钉 MUST NOT 充当规则的首个定义，其胜负与优先级低于 owner 语句。
- **Pinned rule / owner statement（被钉规则 / owner 语句）**：由某个 definitions/guidelines owner 拥有的规范性语句；以 `owner-statement` Placement 承载，是全部钉的唯一事实源。
- **Layer token（层令牌）**：owner 声明的封闭层集合成员（如 skill 阶梯层、instructions 常驻层、owner 页层、命令模板层）；各层的机制 owner 另有其人。
- **Pin form（钉形态）**：封闭集的成员（指针 / 摘要指针·契约行 / 可执行钉 / 机器再生成副本）；形态决定准入与优先级。
- **Adherence reading（遵从度读数）**：109 的只读评价输出，作为「钉住是否生效」的既有观测证据；本特性不新增其字段或评分。
- **Pattern（模式）**：patterns 层的可复用放置式子（A–E），含适用/不适用判据与真实范例。
- **Anti-pattern entry（反模式条目）**：症状、失败原因与纠正形态的三元组，归 owner 页的封闭清单。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` 标准库（结构契约测试与确定性校验） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增第三方依赖 | `pyproject.toml` | 新增测试与校验经唯一入口在本环境可得的 CPython 3.11 上通过；`>=3.8` 兼容性以静态约束承接（新增测试只用 `>=3.8` 已有语法/API，不改 `requires-python`） | FR-018 | 不可证 premise：本环境仅有 3.11，`>=3.8` 兼容行为不做运行时验证（静态约束已声明） |
| RS-002 | `pytest` 测试运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | `pyproject.toml` 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增/受影响测试经该入口运行，失败名零新增 | FR-018 | 无新增执行前提（既有入口） |
| RS-003 | POSIX `bash`（唯一测试入口） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限；本特性不改入口 | `scripts/bash/run-tests.sh` | 新增测试全部经该入口执行 | FR-018 | 无新增执行前提（既有入口） |
| RS-004 | 方法论文档与接线载体（owner 页、指导页、模式集、instructions 常驻节、技能面与命令模板指针） | in-scope | 本特性 | 不适用（仓内实现） | — | 文档契约测试、镜像一致性与 fresh-init 夹具证明交付面齐备 | FR-001, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017 | 无 |
| RS-005 | 既有分发机制（`shared/` 镜像投影、`regen-command-copies.py`、init 资产安装） | in-scope | 本特性（接线）与框架既有机制 | 不适用（复用既有机制，零新增） | — | 副本再生成与 fresh-init 夹具运行通过 | FR-016, FR-017 | 无 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: owner 页单一定义齐备：FR-001 列举的全部事实面（对象、层模型、钉形态、披露/优先级、强调边界、反模式、模式集成员、可观测判据、相邻边界、术语消歧、计量单位）均在唯一 owner 页内以可判定规则存在；结构契约测试逐面断言，且每个必备面有变异腿（删除或弱化 → 红；复原 → 绿），未修复的变异腿数 = 0。 **Path**: final
- **SC-002**: 无第二份功能定义：按 owner 声明的计量单位对框架源扫描，锚定定义重复数 = 0；种入一份锚定复制时守卫转红、删除后转绿（逆样本成立）。 **Path**: final
- **SC-003**: 指导与模式可用：指导页覆盖 FR-012 的全部决定点；模式集覆盖 FR-013 的五个模式；每个模式含适用/不适用判据、真实范例与 owner 指针，且全部范例路径与节锚解析成功；结构守卫带逆样本。 **Path**: final
- **SC-004**: 分发落地成立（按产物类断言）：(a) 镜像对——本特性改动的每个有镜像的文件（`shared/`、`templates/`、`skills/external/` 源）与其 `.specify/` 副本逐字节一致；(b) 生成物——常驻小节在 instructions 模板与 live 双侧各恰一处，每工具命令副本经既有再生成后与模板一致（`regen-command-copies.py --check` rc 0）；(c) 框架面登记——framework-map 三行在场；(d) 无镜像面——`tests/`、`test-evidence/`、`notes/` 显式登记为无镜像 / 分发义务；(e) fresh-init 夹具携带全部新增文档与常驻小节。 **Path**: final
- **SC-005**: 边界互引成立：钉住 owner 的边界与消歧指针（FR-011 的五项消歧近邻与 109 / XXII / XIV 边界）全部解析；109 侧获得恰一条互引指针——该文件相对实现入口基线的逐字节 diff 恰为该一行且其余逐字节一致，109 既有契约测试相对实现入口失败名基线零新增（`--names-out` + `comm -13` 形态）；两侧均无对方的目录 / 阈值 / 盲区复述（按各自守卫的计量单位判定）。 **Path**: supporting
- **SC-006**: 零新增机制：容器审计（比较单元与允许差异集按 FR-018 声明）对 FR-019 的封闭成员集逐项证明允许差异集为空（每类成员的机械读数归 C-41 的冻结清单）；既有门禁扫描的逐条 finding 输出相对实现入口冻结基线（比较单元 = 扫描器 finding 行，允许差异集 = 空集）零新增；被触达的 `SKILL.md` 形状门 exit 0（或按 owner 记录例外）；instructions 的字节预算与小节计数守卫保持绿。 **Path**: supporting
- **SC-007**: 指针可解析：本特性新增的全部指针（文档内、常驻节、技能面、命令模板）100% 解析成功；植入一个死指针时守卫转红（逆样本成立）。 **Path**: supporting
- **SC-008**: Dogfooding 自证（可判定命题）：本特性自身的落地即模式 B 的一个实例——四表面逐面在场且互以指针连接（owner 页 → 常驻摘要 + 指针节〔摘要句取 contract-line 形态〕→ 决策点入口指针 → 守卫）；SC-002 的计数单位扫描覆盖本特性新增的框架源文档面并给出零重复读数（不引入内容复制）；审计记录落在 `test-evidence/sc008-dogfooding.txt` 并逐表面登记证据路径。 **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 结构契约测试的退出码与断言输出（经 `scripts/bash/run-tests.sh` 运行）；变异演练的前后两次运行记录落 `test-evidence/`。
- **SC-002 Source**: 守卫测试的扫描输出（按 owner 声明的计量单位）+ 种入/删除复制的前后运行记录，落 `test-evidence/`。
- **SC-003 Source**: 指导页与模式集的结构断言结果、范例指针解析清单，落 `test-evidence/`。
- **SC-004 Source**: 模板与 live 文件的逐字断言、`diff -rq` 或既有 mirror-parity 检查输出、`test_pinning_distribution.py::test_framework_map_rows`（framework-map 三行登记 + 无镜像面登记腿）、fresh-init 夹具的运行记录，落 `test-evidence/`。
- **SC-005 Source**: 互引指针解析断言；109 既有契约测试的运行结果（`scripts/bash/run-tests.sh` 的选定集，失败名相对实现入口基线零新增）。
- **SC-006 Source**: 容器审计输出（成员集归 FR-019、机械判据与冻结清单归 C-41；本行不复述成员）与 `scan-confirmation-gates.py` 等既有扫描的相对基线读数；`skill-shape.py` 退出码；instructions 守卫结果。
- **SC-007 Source**: 指针解析清单与死指针逆样本的前后运行记录，落 `test-evidence/`。
- **SC-008 Source**: 本特性同步落地的四表面证据（owner 页、常驻节、入口指针、守卫）与其自扫描结果，落 `test-evidence/`。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `shared/definitions/pinning-definitions.md` | FR-001, FR-009, FR-014, FR-015, FR-016, 守卫测试 |
| `STR-002` | `shared/guidelines/pinning-guidelines.md` | FR-012, FR-014, FR-015, FR-016, 守卫测试 |
| `STR-003` | `shared/patterns/` | FR-013, FR-014, FR-017, FR-020, 守卫测试 |
| `STR-004` | `## Pinning (钉住)` | FR-014, 守卫测试 |

**Citation convention**: 下游制品以 `[[STR-NNN]]` 引用本表行；契约与测试 MUST 解析到本表，不得复制字面量。

## Clarifications

### Session 2026-12-02（requirements；自裁决，无提问）

- Q: 类别与文档类型如何判定？ → A: `execution` / `-`。主交付物是可由机器消费的框架文档与守卫；缺陷以契约测试、形状门与 validator 的退出码显现（basis = behavior-oracle），不依赖读者判定。
- Q: 与 109 的关系是绑定（作为其延伸）还是新建 Feature？ → A: 分工边界成立（120 定义怎么钉，109 定义怎么评价），推荐新建 Feature；注册执行留给 clarify 检查点（A-01）。
- Q: 是否新增评分或阻断门禁？ → A: 否。可观测判据复用 109 读数与既有门；新检查仅落 tests 层并逐项带逆样本（A-05 / FR-018）。
- Q: 「强调」是否允许把同一内容复制到多处？ → A: 否。只承认问题时刻的具体契约重述与指针形态重复；内容复制是反模式（A-02 / FR-006 / FR-007）。
- Q: 方法论如何分发到消费项目？ → A: 全部落框架源，经 `shared/` 镜像 + init、instructions 模板/常驻节、技能入口指针与命令模板再生成分发（A-07 / FR-014–FR-017）。
- Q: 是否需要一个新命令或新技能承载本方法论？ → A: 否。经既有创作面（skills/instructions）与既有命令模板接线落地（A-08 / FR-015 / FR-016 / FR-019）。

### Session 2026-12-02（clarify；自裁决，无提问）

- Q: `Related Feature` 的 `Need clarification` 如何落定？ → A: 按 A-01 新建 Feature **120「Pinning Methodology（钉住方法论）」**（`Draft`）。编号沿用本仓 spec / branch 共享编号空间（116 先例；并行线 115 / 117 / 118 / 119 已占用对应编号，故不采用「features.md 下一个空闲号」读法）；index 行、详情文件 `.specify/features/120-pinning-methodology.md` 与本节同批落盘，`Spec Path` 指向本 spec。邻接 Feature 109 不在其详情文件内做反向交叉引用（独立特性、非切片；框架源侧的互引义务由 FR-009 的恰一条指针承载；本阶段写入面按派发约束仅限本特性产物）。
- Q: FR-009 的 109 侧包含性变更以哪个文件为比较单元？ → A: 仅框架源 `shared/definitions/prompt-adherence-definitions.md`（恰一条新增互引指针行；安装副本随既有镜像投影派生、永不手改；逐字节 diff 的基线为该文件在实现入口提交上的版本）。
- Q: FR-015 的 improve-skills 侧入口指针落在哪个参考文件？ → A: `skills/external/improve-skills/references/constraint-placement.md`（放置 / 约束决策点）；「两处技能面」的成员数不变（create-skills `SKILL.md` 一处 + 本文件一处），其入口指针按「在场 + 路径可解析」断言，可解析性由 SC-007 承载（SC-004 不字面承载该面；用户裁定 2026-12-03T11:49Z）。
- Q: US2 独立测试的「抽查无外部 owner 的字面量复述」如何成为可判定验收？ → A: 以 SC-002 的计量单位（owner 页声明的锚定定义形态）对指导页做机械扫描断言并带逆样本；人工抽查仅作辅助，不作验收证据。
- Q: SC-006 / FR-018 的「容器审计」比较单元是什么？ → A: 成员集归 FR-019；比较单元（逐成员的机械派生清单）与冻结清单集归容器审计契约 C-41（`contracts/guards.contract.md`）；允许差异集 = 空集（本特性新增成员数 = 0）。本行不复述成员或清单。

## Out of Scope

- 新增 FR-019 成员集中的任何机制（成员集归 FR-019，机械判据归 C-41）。
- 修改 109 的读取语义、信号目录、盲区登记或红线（仅允许至多一行互引指针）。
- 重构 improve-skills / create-skills 的工作流；本特性只增加入口指针，既有事实 owner 不变。
- 回溯改写既有 dated 记录（历史文档中的「钉住」用语保持原样，仅在需要时作为 dated record 引用）。
- 依赖版本钉住（version pinning）、Anchor 档案、Re-Anchoring 运行环——三者各归其既有 owner，本特性只做边界声明。
- 对下游项目的强制升级或阻断式采用检查；义务随 init/refresh 自然生效。
- `docs/` 文档站的内容建设（仅做 docs-sync 评估）。