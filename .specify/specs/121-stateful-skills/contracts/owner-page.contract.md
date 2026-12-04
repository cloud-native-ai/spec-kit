# Contract — Owner Page（概念 owner 页结构面）

**Spec**: `requirements.md` FR-001 / FR-002 / FR-003 / FR-004 / FR-005 / FR-006 / FR-007 / FR-009 / FR-013 | **Plan**: `plan.md`
**Verification surface**: `tests/contract/test_stateful_skill_definition.py`（每条款至少一条正向断言 + 一条删除/弱化变异腿）；页面路径 `shared/definitions/stateful-skill-definitions.md`（[[STR-001]]）。

## C-001 — Page exists, self-declares, and names what it owns

Owner 页 MUST 存在于 `shared/definitions/stateful-skill-definitions.md`，标题 MUST 以双语形态 `Stateful Skill（有状态的技能）` 起头，且开头 MUST 自声明它拥有的全部事实面：(a) 定义与三问判定（C-003）；(b) 状态种类闭集（C-005）；(c) 状态/包边界与既有 store 关系（C-006/C-007）；(d) 属性与状态声明（C-008/C-009）；(e) SSOT 问题与裁决（C-010）；(f) 提示字面量/触发/形态/落点/禁令（C-010 之外的提示节，归 `contracts/notice-carrier.contract.md`）；(g) 感知面名册与术语消歧（C-011/C-012）；(h) 第二份功能定义计量单位（C-012）。

引用组: (FR-001, FR-013)

## C-002 — Reference, never copy

owner 页之外的任何表面 MUST 以「路径（+ 节锚）」引用本页；MUST NOT 复述其闭集、判据或字面量。合法复制只有两类：(a) `shared/guidelines/one-source-of-truth.md` 的三类合法重复（机器再生成副本、测试钉住、日期化记录）；(b) 本规格 FR-008 明示的 standalone 运行期块——它归类为**测试钉住的字面量（合法重复 #2）**：守卫把 [[STR-002]] 与触发谓词钉在有状态技能正文的块上，以 owner 页块模板为比对源，owner 变更即守卫红，漂移由守卫承接（见 `contracts/notice-carrier.contract.md` C-045）。本规格的全部出现点枚举于 `data-model.md` E-5 INV-N3；该枚举是投影，规则 owner 是 One Source of Truth 指南。

引用组: (FR-001)

## C-003 — Three-question decision test（三问判定）

页面 MUST 定义可判定的判定程序：技能为**有状态**当且仅当同时满足 —— (1) 声明的能力读取或产生至少一个状态种类（C-005 闭集成员）；(2) 该数据跨执行持久存在且落在技能包之外的外部 store（落点为运行期策略）；(3) 后续执行的行为或输出可以因该数据而不同。任一不满足即**无状态**（缺省）。判定 MUST NOT 计入：框架级簿记（wrap-up 反馈条目、运行判定记录、exec-quant 记录）、Execution Subject 身份、分发副本数量、一次性交付产物。判定 MUST 可在不执行技能的前提下完成。

**Acceptance**: 对一份有状态夹具与一份无状态夹具执行判定，结论确定且相反；对「仅产生框架簿记」夹具判为无状态。

引用组: (FR-002)

## C-004 — Stateless is the default

无状态 MUST 是缺省读法；页面 MUST 明写「无状态技能分发副本之间行为一致，除非定义本身不同」。

引用组: (FR-002)

## C-005 — State kinds closed set

页面 MUST 以封闭集声明状态种类，下限三成员：feedback 条目（`feedback-entry`）、学习到的知识（`learned-knowledge`）、记住的记忆（`memory-record`）；每成员 MUST 有一句可判定含义与至少一个示例落点（按路径引用既有 store/owner，不复述其 schema/规则）。一个**状态实例** = 某技能在某 store 中的一条持续记录；种类是语义分类，不是路径清单。增删成员 MUST 是一次 owner 修订并同批更新守卫。

引用组: (FR-003)

## C-006 — State is not part of the skill package

页面 MUST 声明：技能包 = **技能目录整体**（`SKILL.md` 与该目录下的全部分发内容；顶层内容种类是事实读数，不作封闭成员集）是可分发工件；对包的编辑是**定义变更**，不是状态；状态数据 MUST NOT 存放在技能目录内；镜像、安装与 `specify init` 只分发技能包。状态落点 MUST 是运行期策略（owner: `shared/definitions/mechanism-policy-definitions.md` § Consumption Contract）；技能 MUST NOT 硬编码 store 路径；策略缺失 MUST 停下并询问。

引用组: (FR-004)

## C-007 — Four store/mechanism boundaries with owner pointers

页面 MUST 以路径引用其 owner 声明四条边界：`.specify/feedback/`（owner: `shared/workflow/feedback-step.md` + `scripts/python/feedback-utils.py`；技能能力产生/消费的条目可为 feedback 状态，框架簿记条目不是）；`.specify/session/` + `.specify/knowledge/`（取值域 owner: `shared/declarations/facts/memory-types.yaml`，引擎 `scripts/python/memory-utils.py`）；`.specify/history/`（owner: `/speckit.history` + `scripts/python/history-utils.py`，**不是**技能状态落点）；Probe 注册表（`shared/definitions/probe-definitions.md`，观测基础设施定义，不是状态）。每条 MUST 只给边界与指针，MUST NOT 复述 schema/阈值/处置规则。

引用组: (FR-005)

## C-008 — Attribute semantics owned here

页面 MUST 拥有 `stateful` 键的语义：闭合取值 `true`/`false`、键缺席 = 无状态、键出现但取值不属于闭合集（含空值、重复键、字符串、数字）= 非法。页面 MUST 声明 `classification` 的取值与语义不变且与本键正交，MUST NOT 引入第二分类轴。frontmatter 消费面只以指针登记（`contracts/attribute-declaration.contract.md` C-020/C-021）。

引用组: (FR-007)

## C-009 — State declaration grammar owned here

页面 MUST 拥有状态声明文法（`## State Declaration` 节、`- \`<kind-id>\` — written at: § <标题文本>` 行文法、≥1 行、标题可解析、无状态技能不得携带）。文法细节见 `data-model.md` E-3 与 `contracts/attribute-declaration.contract.md` C-023…C-025；守卫实现引用本页，不另行定义。

引用组: (FR-007)

## C-010 — SSOT problem statement and the no-unified-solution ruling

页面 MUST 定义有状态技能的 SSOT 问题与「不提供统一同步方案」的裁决——问题陈述与裁决内容归 `requirements.md` FR-006，本条款不复述其成员枚举。页面 MUST 在位两条链接：(i)「包同步不携带状态，因此状态分歧不会被分发机制消除」；(ii)「唯一规范手段 = FR-008 的执行末尾提示」。页面 MAY 描述推荐的人工处置方式，MUST NOT 写成自动机制或新流程。

引用组: (FR-006)

## C-011 — Perceived flow roster（封闭名册）

页面 MUST 以封闭名册声明被感知的流程面（CS-1…CS-8，见 `data-model.md` E-6），每面写明其义务；MUST 记录两个不入册判定及理由：`coaching-skills`（经核对不编辑技能定义）、命令面（不承载技能执行提示）。名册增删 MUST 是一次 owner 修订并同批更新守卫。

引用组: (FR-009)

## C-012 — Terminology disambiguation and counting unit

页面 MUST 以双语形态声明概念并消歧六个近邻：技能分类标注（`shared/definitions/surface-interface-definitions.md`）、Execution Subject（`shared/definitions/self-improvement-definitions.md`）、自我优化飞轮运行期数据（`skills/external/improve-skills/references/self-optimization-grant.md`）、Probe 体系（`shared/definitions/probe-definitions.md`）、Memory Layer / History KB（词汇表既有条目）、站点记忆 / 触发学习状态（词汇表既有 `proposed` 条目）。页面 MUST 以 `## Anchored Definition Counting Unit` 节落定**锚定定义计量单位**（定义发生的判定、排除清单与计数必须 = 0）；`data-model.md` E-8 与 INV-F1 只是该节的设计投影，守卫实现 MUST 引用 owner 页该节而非另行定义。种入一份锚定复制使 `test_stateful_skill_surfaces.py` 转红、删除后转绿。

引用组: (FR-013)
