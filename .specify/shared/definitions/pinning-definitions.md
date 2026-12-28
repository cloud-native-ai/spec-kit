# Pinning Definitions(钉住方法论定义·真源)

> **Single source of truth(单一真源)**: 本文件是钉住方法论(Pinning Methodology)的唯一 owner(所有者),框架源在 `.specify/shared/definitions/pinning-definitions.md`,安装为 `.specify/shared/definitions/pinning-definitions.md`(镜像投影,永不手改)。它拥有本方法论的全部事实面(见下节十二个面);任何其他表面 MUST 以「路径(+ 节锚)」引用本文件,MUST NOT 复述其闭集、表格或阈值。

## Owner Declaration(所有者声明)

本文件自声明拥有以下十二个面,每个面的可判定规则只在本文件出现一次;任何面的增删 MUST 是一次本文件修订加同批守卫更新:

1. 被钉对象与定义 — 本页 Pinned Object and Definition(被钉对象与定义) 节;
2. 层级模型 — 本页 Layer Model(层模型) 节;
3. 钉形态 — 本页 Pin Forms(钉形态) 节;
4. 披露与优先级语义 — 本页 Disclosure and Priority(披露与优先级) 节;
5. 重复与强调边界 — 本页 Emphasis(强调边界) 节;
6. 反模式清单 — 本页 Anti-Patterns(反模式) 节;
7. 模式集成员 — 本页 Pattern Set Membership(模式集成员) 节;
8. 可观测判据 — 本页 Observability(可观测判据) 节;
9. 与相邻纪律的边界 — 本页 Boundaries(与相邻纪律的边界) 节;
10. 术语消歧 — 本页 Terminology Disambiguation(术语消歧) 节;
11. 定义 vs 提及的计量单位 — 本页 Counting Unit(计量单位) 节;
12. 审计声明与语义 — 本页 Audit Declaration and Semantics(审计声明与语义) 节。

## Pinned Object and Definition(被钉对象与定义)

- **被钉对象(pinned object)**:某个既有 owner 页所拥有的**规范性语句**(规则 / 契约行)——可被确定性守卫断言或被执行者遵循的陈述,其 owner 页以定义形态承载。
- **钉住(Pinning)**:为决定该规则 (a) 在消费链的哪些时刻被披露、(b) 多处承载时何者为准,而对该规则所做的**跨层放置行为**。强调是同一放置行为的合成形态,不是不同的原子。
- 钉住 MUST NOT 成为规则的首个或唯一定义(a pin MUST NOT be the rule's first or only definition)。无 owner 的规则 MUST 先按 one-source-of-truth 的 owner-selection order(`code → 生成物 → authored 文档`,owner: `.specify/shared/guidelines/one-source-of-truth.md`)指定其 owner、把规则先落到该 owner 页,并在钉的 `rule_owner` 字段记录其路径,然后才钉(one-source-of-truth first act)。

## Layer Model(层模型)

钉住层令牌(pin-layer tokens)是封闭集:恰 **7 个令牌 / 4 个族**。本名带限定语——它与 prompt-adherence 层令牌是两个不同的封闭集(MUST NOT 共用裸词;见本页 Terminology Disambiguation(术语消歧) 节)。

每族以路径引用其机制 owner;本页 MUST NOT 复述任何族的预算、形状门规则、披露机制或副本再生成程序——只携带令牌、族、机制 owner 路径与一句话披露语义。

| Token | Family | Mechanism owner |
|-------|--------|-----------------|
| `skill-l0` | skill disclosure ladder | `.specify/skills/improve-skills/references/skill-slimming-principles.md` |
| `skill-l1` | skill disclosure ladder | `.specify/skills/improve-skills/references/skill-slimming-principles.md` |
| `skill-l2` | skill disclosure ladder | `.specify/skills/improve-skills/references/skill-slimming-principles.md` |
| `skill-l3` | skill disclosure ladder | `.specify/skills/improve-skills/references/skill-slimming-principles.md` |
| `instructions-ambient` | project instructions ambient | `.specify/shared/workflow/symlink-model.md` + `.specify/skills/internal/manage-instructions/` |
| `owner-page` | concept owner page | `.specify/shared/definitions/` + `.specify/shared/guidelines/` + `.specify/shared/patterns/` |
| `command-template` | command template body | `.specify/templates/commands/` + `.specify/scripts/python/regen-command-copies.py` |

一句话披露语义(只到语义,机制与阈值归各族机制 owner):

- **skill disclosure ladder**:L0 描述常驻、L1 触发时载入、L2 按需读取、L3 执行——披露与预算机制归 `.specify/skills/improve-skills/references/skill-slimming-principles.md`。
- **project instructions ambient**:常驻于每次会话的指令面——机制归 `.specify/shared/workflow/symlink-model.md` 与 `.specify/skills/internal/manage-instructions/`。
- **concept owner page**:读者打开概念 owner 页时——概念 owner 面即 definitions / guidelines / patterns 文档自身(`.specify/shared/definitions/`、`.specify/shared/guidelines/`、`.specify/shared/patterns/`)。
- **command template body**:命令运行时——每工具副本的再生成机制归 `.specify/templates/commands/` 与 `.specify/scripts/python/regen-command-copies.py`。

**增长规则(closed-set growth)**:层令牌的增删 MUST 是一次 owner 页修订加同批守卫更新;MUST NOT 存在第二张「规则 → 层」映射表或注册表——任何表或注册表,凡其行把规则标识(owner 路径 / 语句)映射到钉住层令牌和/或钉形态,无论表头措辞,都计入该禁令;dated 记录 MUST NOT 被回溯改写。

**投影纪律(projection discipline)**:层令牌与形态令牌是它们机制 owner 名称与路径的投影;当机制 owner 重命名路径或节时,本页与所有引用它的守卫 MUST 在同一次变更中更新。

## Pin Forms(钉形态)

钉形态是封闭集:恰 **4 个可准入形态**,每个带准入判据与优先级语义——内容形态复述(owner 的表、阈值、枚举)MUST NOT 是可准入的钉形态。

| Form | Rank | Admission criterion |
|------|------|---------------------|
| `pointer` | — | 路径(+ 节锚)可解析;除识别目标所需外不携带规则文本;裸指针单独永不满足披露需求 |
| `contract-line` | 1 | FR-004 的「摘要指针 / 契约行」合一形态:一句具体规范性语句(或其摘要提示)加 owner 路径;意图行动的读者仍 MUST 打开 owner;不复制表、阈值或枚举 |
| `executable-pin` | 2 | 以确定性、离线检查实现 owner 判据,判据由测试字面量钉住(合法重复之一);与 owner 判据分歧时 owner 胜出、脚本修复 |
| `regenerated-copy` | 3 | 机器再生成的镜像 / 每工具副本;永不手改;存在再生成命令与漂移检查 |

**形态次序与冲突裁决**:owner 语句高于一切钉;钉之间按本表次序判定——`contract-line`(1) > `executable-pin`(2) > `regenerated-copy`(3);`pointer` 不产生规范、永不获胜。分歧 MUST 按 one-source-of-truth 的修复方向处理:输掉的一层转为指针,绝不产生改写后的第二副本。

## Disclosure and Priority(披露与优先级)

钉住改变两件事:

- **(a) 披露时刻 / 频率**:规则文本在消费链的哪些时刻进入上下文;各层的实际机制归其机制 owner(指针:本页 Layer Model(层模型) 节的机制 owner 列),本页不复述。
- **(b) 优先级**:owner 语句高于任何钉;钉之间按本页 Pin Forms(钉形态) 节的形态次序判定;同层或跨层的分歧 MUST 以 owner 为准,并把分歧层按 one-source-of-truth 的修复方向转为指针。

本方法论 MUST NOT 存在「按出现次数投票」的分歧裁决规则(no voting by occurrence count)。

## Emphasis(强调边界)

「强调」的定义:把规则的**具体契约语句重述在其决策点(problem-time)**,而不是在多个位置复制同一内容。

- 依据只按路径引用:`.specify/skills/improve-skills/references/constraint-placement.md` § Evidence basis。本页 MUST NOT 复述其数值表(位置主导、泛化提醒无效、块复制可降低遵守度,均只以路径抵达)。
- 重复钉住仅在保持单一 owner 语句、且每处为指针 / 契约行形态时合法;内容复制 MUST 被判为反模式(本页 Anti-Patterns(反模式) 节的 AP-01 / AP-02)。
- 强调不是膨胀:不得以重复把 L1 躯体推过其预算(预算与形状门归 `.specify/skills/improve-skills/scripts/skill-shape.py` 与 `.specify/skills/improve-skills/references/skill-slimming-principles.md`,本页不携带阈值字面量)。

## Anti-Patterns(反模式)

封闭清单恰五条 AP-01…AP-05,每条携带症状 / 失败原因 / 纠正形态;纠正形态引用模式集(`.specify/shared/patterns/pinning-pattern.md`),不内联整段指导;清单的增删 MUST 是一次 owner 页修订加同批守卫更新。

「散文钉」(prose pin)的定义见 FR-007(5)(本特性的唯一定义声明,本页只作指针):以散文为唯一钉——既无具体契约句、也无 owner 指针;契约行与指针是 FR-004 的合法钉形态,不属于散文钉。

| ID | Anti-pattern | Symptom | Failure cause | Repair form |
|----|--------------|---------|---------------|-------------|
| AP-01 | 钉住即复制(Pin-as-copy) | owner 的表 / 阈值 / 枚举逐字出现在另一表面 | 复述内容产生第二定义,并可降低遵守度 | 改为指针 / 契约行形态;`.specify/shared/patterns/pinning-pattern.md` Pattern B / E |
| AP-02 | 强调即膨胀(Emphasis-as-bloat) | 重复块把 L1 躯体推过其承载上限 | 重复只增加载荷,不带来决策点邻近性 | `.specify/shared/patterns/pinning-pattern.md` Pattern B / D |
| AP-03 | 泛化提醒(Generic reminder) | 决策点只有指针式提醒、无具体语句 | 泛化提醒被实测为 no-op | `.specify/shared/patterns/pinning-pattern.md` Pattern C |
| AP-04 | 无 owner 的钉(Pin without owner) | 钉是规则的首个 / 唯一定义 | 后来读者无法判断哪份是最新 | 先按 one-source-of-truth 指定 owner,再以 `.specify/shared/patterns/pinning-pattern.md` Pattern B 的指针形态放置 |
| AP-05 | 散文钉(prose pin) | 位置免疫的琐碎规则或可完全机械判定的规则以散文钉住 | 位置免疫由规则类别决定(实测类别只按路径引用 `.specify/skills/improve-skills/references/constraint-placement.md`);散文只增加载荷、不改变行为 | 改判为 L3 可执行钉(Program-First),散文至多留契约行 + 指针(`.specify/shared/patterns/pinning-pattern.md` Pattern A / D——修复后状态不再是散文钉) |

## Pattern Set Membership(模式集成员)

模式集是封闭的五成员集合;成员名册由本页声明,模式体由 `.specify/shared/patterns/pinning-pattern.md` 承载:

| ID | Pattern name |
|----|--------------|
| A | L1 Contract Line + L2 Anchor + L3 Script |
| B | Cross-Layer Pointer-Form Repetition |
| C | Problem-Time Pointer |
| D | Contract-Inline vs Descendable-Content Decision |
| E | Anti-Patterns and Repairs |

成员增删 MUST 是一次本页修订(成员名册)加同一次变更中的模式文件节变更,再加同批守卫更新;缺失或改名的成员声明 MUST 使守卫转红。

## Observability(可观测判据)

「钉住是否生效?」由两个既有来源合成,不新造评分:

1. **109 的提示遵从度读数**(按运行 / 纵向;owner: `.specify/shared/definitions/prompt-adherence-definitions.md`)。
2. **既有确定性门**:`.specify/skills/improve-skills/scripts/skill-shape.py`、`.specify/skills/improve-skills/scripts/redline-check.py`、既有契约测试(`tests/contract/`)、`.specify/scripts/python/surface-interface-check.py`——每个只按路径引用。

缺席 MUST 按 109 owner 的读取状态推导——路径指针 `.specify/shared/definitions/prompt-adherence-definitions.md` § Observation state derivation(观察状态推导)。任何推导结果 MUST NOT 读为成功;本页 MUST NOT 复述该推导规则。

本特性 MUST NOT 新增任何机制:零新增机制的封闭成员集归 FR-019(本页 MUST NOT 枚举其成员),机械判据归容器审计契约(构建规格,安装面不携带)。

## Boundaries(与相邻纪律的边界)

- **Feature 109(提示遵从度评价)**:分工——109 拥有「怎么评价遵从度」(只读、确定、离线、只消费既有传感器),本方法论拥有「怎么钉」;109 的 owner 页按路径引用:`.specify/shared/definitions/prompt-adherence-definitions.md`。两侧互引:109 侧恰有一条指向本页的互引指针(可判定的包含性变更);本页不复述 109 的信号目录、盲区或红线。
- **Re-Anchoring(不忘初心;宪法 XXII)**:重锚拥有运行时重读环及其分层(owner: `.specify/shared/definitions/re-anchoring-definitions.md`);钉住拥有跨层放置。本页 MUST 以路径引用该 owner,MUST NOT 复述其分层或方向问句。
- **One Source of Truth(宪法 XIV)**:相容形态由本页 Pin Forms(钉形态) 与 Disclosure and Priority(披露与优先级) 两节定义;本页 MUST 以路径引用 `.specify/shared/guidelines/one-source-of-truth.md`,MUST NOT 另造「合法重复」的第四种形态(合法重复形态归该 guideline 声明,本页不复述);合法放置形态集(本页的四形态)与合法重复类别数是不同的计量基,MUST NOT 混用。

## Terminology Disambiguation(术语消歧)

双语概念:`Pinning（钉住）`。三个用法 MUST 保持区分:**方法论**(the methodology——Pinning Methodology / 钉住方法论)、**放置行为**(the placement act——pinning)、**放置实例**(a placement / a pin)。

五个近邻逐项消歧(每项带可解析路径锚):

1. **Anchor(行动级目标档案)**:`.specify/shared/definitions/anchor-definitions.md`——锚是短程可执行指引与完成条件,不是规则的跨层放置。
2. **Re-Anchoring(运行内规则重读)**:`.specify/shared/definitions/re-anchoring-definitions.md`——重锚是运行内重读环,不是放置。
3. **依赖版本钉住(dependency version pinning)**:`pyproject.toml` 的依赖声明——工具 / 依赖面的版本约束,不是披露层放置。
4. **Seal Record 的「钉住提交」(pinned commit)**:`.specify/scripts/python/seal-utils.py` 的封装回执 schema(`pinned_commit` 字段)——记录提交身份,不是规则放置。
5. **prompt-adherence 层令牌**:owner `.specify/shared/declarations/facts/prompt-adherence-layers.yaml`(成员值域不复述)——与本页的钉住层令牌是两个封闭集,MUST NOT 共用裸词或彼此成员。

第六候选义项——既有 owner 文本中「钉住」的动词用法(test-pinned literal / guard copy):显式不列入近邻;它是本方法论 executable-pin 形态的实例(以确定性检查实现 owner 判据、由测试字面量钉住判据),同义而非异义,不构成需要分名的近邻;此排除 MUST NOT 被读作同义词合并。

词汇表侧:`.specify/glossary.md` 的 `Pinning (钉住)` 词条恰一行(`auto` / `proposed`),含义指向本 owner;不同含义 MUST NOT 被合并为同义。

## Counting Unit(计量单位)

「第二份功能定义」的机械计量单位 = 本页三张封闭集表的**锚定键单元**——层令牌表、钉形态表、反模式表的第一列键格;仅此三表。双语概念行 `Pinning（钉住）` 是本页的命名声明(FR-018 定义 vs 提及边界下的一个「提及」,不是定义),**不参与计量**。

三张表的表头行逐字声明如下(守卫只按这三行精确匹配表模式):

- `| Token | Family | Mechanism owner |`
- `| Form | Rank | Admission criterion |`
- `| ID | Anti-pattern | Symptom | Failure cause | Repair form |`

只有位于表头行与上述声明的某一行**完全一致**的表内的键格才算锚定出现;任何其他表头行下的同名键格不计(例如其他 owner 页自有表中恰好用到同名词)。守卫 MUST 从本页解析键集与三条表头行,统计本页、其 `.specify` 镜像与 dated 记录之外的重复锚定出现;匹配精确且区分大小写(不做大小写折叠、不做归一化)。散文提及与路径指针不计数——包括常驻节标题 `## Pinning (钉住)`(ASCII 括号)与模式文件中的 AP-ID 散文引用。

## Audit Declaration and Semantics(审计声明与语义)

本节是 pin audit 的声明语法与语义的唯一定义点。机器值域与扫描面由四份声明事实拥有:`.specify/shared/declarations/facts/pinning-declaration-kinds.yaml`（声明种类）、`.specify/shared/declarations/facts/pinning-forms.yaml`（声明形态）、`.specify/shared/declarations/facts/pinning-finding-labels.yaml`（finding 标签）、`.specify/shared/declarations/facts/pinning-scan-surface.yaml`（扫描面）；只读确定性审计引擎为 `.specify/scripts/python/pin-audit.py`。写作指导只按指针引用 `.specify/shared/guidelines/pinning-guidelines.md`，放置模式只按指针引用 `.specify/shared/patterns/pinning-pattern.md`；本节不复制它们的定义。

### 声明块语法与键约束(Declaration Grammar and Field Constraints)

一条 pin / emphasis 声明由一个 HTML 注释块承载：首行逐字 `<!-- pin`，末行逐字 `-->`；块内每行一条 `key: value`；围栏代码块（```` ``` ```` / `~~~`）内的同形行 MUST NOT 被识别为声明。键集封闭为 11 键：`kind`、`form`、`site`、`sites`、`owner`、`theme`、`consumer`、`reason`、`review`、`exception`、`priority`；必填键为 7 键：`kind`、`form`、`site`、`theme`、`consumer`、`reason`、`review`。未知键、重复键、块内空白行、空值、缺必填键、未闭合块各构成违规；**一块恰一条** `invalid-declaration` finding，消息 MUST 列出该块的全部违规。

键间约束：`kind` 与 `form` 取值 MUST 属于对应事实成员；`form: pointer` MUST 携带 `owner`；`kind: pin` MUST NOT 携带 `sites`；`kind: emphasis` MUST 携带 `sites`（以 `|` 分隔、至少 2 项、无空项）；`priority` MUST 为整数；`theme`、`consumer`、`reason`、`review` 为非空单行值；`exception` 可选，是唯一的预算例外载体（无例外注册表）。声明块与 `site` 点名标题之间 MUST 只能有空白行或其他注释；在站点 locator 解析成功之后，最近的非空非注释行 MUST 是该标题（标题文本相等）且声明所在载体路径 MUST 等于 site 路径，否则记 `invalid-declaration`。

### 定位符(path#Heading)

locator MUST 采用 `path#Heading` 形态：path 与标题文本都非空；目标文件 MUST 存在（文件而非目录），且标题文本（行首 `#` 运行与一个空格之后逐字相等）在目标文件中恰出现一次。站点 locator 解析先行于邻接性判定：目标文件不存在、标题出现 0 次或多次即不可解析，记 `stale-pin`，不再适用邻接性判定；在场的 `owner` locator 不可解析记 `dangling-pointer`；载体或目标不可读（OSError / UnicodeDecodeError）MUST NOT 记为解析失败，记 `unreadable-carrier`（每不可读路径一条，line 1，identity `—`）并强制退出 3。

### 声明种类与声明形态(Declaration Kind and Declaration Form)

- **声明种类（kind）**：`pin` 放置一条钉；`emphasis` 为同一主题组给出强调声明（携带 `sites`）。
- **声明形态（form）**：`pointer` 携带 owner 目标；`inline` 在裁决点携带被钉文本。

两轴显式区分：`form` 字段所属的「Declaration Form（声明形态）」轴 ∈ {`pointer`, `inline`}（来自 `pinning-forms` 事实，声明载荷形态）与既有「Pin Forms（钉形态）」四成员闭集（`pointer` / `contract-line` / `executable-pin` / `regenerated-copy`，放置形态、带 rank，见本页 Pin Forms(钉形态) 节）**不是同一轴**；两处 `pointer` 各按所属轴读取、不互为别名。既有三张闭集表（层令牌、钉形态、反模式）与计量单位不在本节重定义。

| Axis | Members | What it describes |
|------|---------|-------------------|
| Declaration Form（声明形态） | `pointer`, `inline` (from `pinning-forms`) | 声明载荷形态：pointer 携带 owner 目标，inline 在裁决点携带被钉文本 |
| Pin Forms（钉形态） | `pointer`, `contract-line`, `executable-pin`, `regenerated-copy` (see Pin Forms(钉形态)) | 放置形态，带 rank |

### 主题身份与强调组(Theme Identity and Emphasis Group)

主题身份 = 存在 `owner` 时的 owner 目标，否则为逐字 `theme` 文本。审计按主题身份分组执行强调规则，另按逐字 `theme` 文本分组执行第二 owner 比较；两个分组 MUST NOT 互相替代，组内合并 MUST NOT 依据路径邻近或文本相似度；单站点组无需强调声明。

- **强调组**：主题组 ≥2 站点时 MUST 恰存在一个 `kind: emphasis` 声明，位于其主 `site` 邻近且主 `site` 属于 `sites`，其 `sites` 列出全组站点。`sites` 列出的站点无 pin 声明、同一组内第二条及以后的 emphasis 声明、或主 `site` 不在 `sites` 内记 `emphasis-incomplete`；列出站点的 pin 声明主题身份或逐字 `theme` 文本与强调声明不一致记 `emphasis-drift`；组内未列入 `sites` 的 pin 成员记 `undeclared-duplicate`；组内无 emphasis 声明且 ≥2 个不同站点各持 pin 时每个成员记 `undeclared-duplicate`。
- **第二 owner**：同一逐字 `theme` 文本组内，权威值（在场 `owner` 目标或其缺失各计一值）出现 ≥2 个不同值记 `second-owner`（每组一条，锚在首个成员）。
- **双内联冲突**：同一站点 ≥2 条 `kind: pin` 且 `form: inline` 的声明，除非 `priority` 全部非空且两两不同，记 `double-inline-conflict`（每站点一条，锚在首个 inline）。
- **预算与例外**：只有 `kind: pin` 且 `form: inline` 的声明计入预算载体；超预算且有带 `exception` 的 inline 声明时，每条带例外声明进入 `exceptions` 输出类且不发 finding，否则发 `budget-exceeded`（每载体一条，锚在首个 inline）；预算读数委派既有预算 owner，不在本页复述其阈值。

### Finding 标签(Finding Labels)

| Label | Meaning and trigger |
|-------|---------------------|
| `invalid-declaration` | 语法或字段矩阵违规（一块一条、消息列全部违规），或站点 locator 解析成功但邻接性不符 |
| `dangling-pointer` | 在场的 `owner` locator 不可解析 |
| `stale-pin` | `site` locator 不可解析（目标文件不存在，或标题出现 0 次或多次） |
| `emphasis-incomplete` | 强调组缺完整 emphasis 声明：列出站点无 pin、第二条及以后 emphasis，或主 `site` 不在 `sites` 内 |
| `emphasis-drift` | 列出站点的 pin 声明主题身份或逐字 theme 与强调声明不一致 |
| `undeclared-duplicate` | 组内未列入 `sites` 的 pin 成员，或无 emphasis 声明但 ≥2 站点各持 pin |
| `second-owner` | 同一逐字 theme 文本组出现 ≥2 个不同权威值 |
| `double-inline-conflict` | 同一站点 ≥2 条 `kind: pin` `form: inline` 声明且 `priority` 非全部非空两两不同 |
| `budget-exceeded` | 超预算载体且无 `exception` 内联声明 |
| `unreadable-carrier` | 载体或 locator 目标不可读（OSError / UnicodeDecodeError），强制退出 3 |

### 扫描面与不可观测面(Scan Surface and Non-Observable Boundaries)

扫描面由 `pinning-scan-surface` 事实拥有：族 `skills` / `templates` / `shared`，各带 source 根与 runtime 根；`source-shadows-runtime` 规则在 source 根存在时选 source 并遮蔽其 runtime 根，否则取存在的 runtime 根；仅当没有任何 source 族目录存在时把 `.specify/instructions.md` 纳入扫描；扫描对象为选中根下全部 `*.md`（递归、按路径排序）。排除项（由构造不落入扫描面）：扫描源的机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录。

不可观测面（non_observable，恰五条，诚实边界 honest boundaries）：

1. 某段文本是否本应被钉住（should have been pinned）；
2. 某条钉住是否改善运行时遵守（runtime adherence）；
3. 运行时遵守读数本身（归 prompt-adherence 引擎）；
4. 某条钉住的理由是否成立（reason is valid）；
5. 强调是否改善注意力（attention）。

### 两传感器边界与诚实纪律(Two-Sensor Boundary and Honesty)

pin audit 只是静态披露（交付面）传感器——观测声明存在性、可解析性、站点完整性与预算；它 MUST NOT 观测或表述运行时是否遵守规则。运行时遵从读数归 109 prompt-adherence（owner `.specify/shared/definitions/prompt-adherence-definitions.md`）；两传感器互不外推；声明缺席既非遵从也非缺陷。静态读数只可用观察式措辞（declared and resolvable — effect unobserved），不得据此声称有效性；钉住改善的是交付面，规则是否被遵守仍由运行时传感器读取，MUST NOT 声称「钉住导致遵守」或把钉住等同于遵守。审计只读、离线、零写盘；MUST NOT 存在第二注册表、持久存储、评分器、排名或 pin 生命周期状态域（缺陷一律投影为 finding）；MUST NOT 新增 `/speckit.*` 命令或守护进程。

缺席陈述：声明缺席既非遵从也非缺陷；本审计只观测交付面（absence: the absence of pin declarations is neither compliance nor a defect; this audit observes the delivery surface only.）。