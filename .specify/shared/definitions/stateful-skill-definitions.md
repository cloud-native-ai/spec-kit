# Stateful Skill（有状态的技能） — Owner Page

> **Owner declaration（所有者声明）**: 本页是「有状态的技能（Stateful Skill）」概念的**唯一 owner**，拥有下列事实面——(a) 有状态/无状态定义与三问判定程序（`## Definition & Three-Question Test`）；(b) 状态种类闭集（`## State Kinds (Closed Set)`）；(c) 状态与技能包本体的边界及与既有 store 的关系（`## State vs Skill Package` / `## Boundaries with Existing Stores`）；(d) `stateful` 属性的键、闭合取值、缺省与状态声明形态（`## Statefulness Attribute` / `## State Declaration`）；(e) 状态 SSOT 问题陈述与「无统一方案」裁决（`## The SSOT Problem & No Unified Solution`）；(f) 运行时同步提示的字面量、触发谓词、形态、落点与禁令（`## State-Sync Notice at Execution End`）；(g) 被本概念感知的流程名册（`## Perceived Flow Roster (Closed)`）与术语消歧（`## Terminology Disambiguation`）；(h)「第二份功能定义数 = 0」的锚定定义计量单位（`## Anchored Definition Counting Unit`）。任何其他表面 MUST 以「路径（+ 节锚）」引用本页，MUST NOT 复述其闭集、判据或字面量；合法重复只有 `.specify/shared/guidelines/one-source-of-truth.md` 的三类（机器再生成副本、测试钉住、日期化记录）。

## Definition & Three-Question Test

**有状态的技能（Stateful Skill）**：其声明的能力读取或产生跨执行持久、落在技能包之外的状态数据的技能。**无状态技能（Stateless Skill）**：不满足下述三问判定的技能；无状态是缺省读法。

**三问判定**（三问 MUST 全部满足才算有状态；判定 MUST 可在不执行技能的前提下于创建/优化时完成）：

1. **能力**：技能声明的能力读取或产生至少一个状态种类（`## State Kinds (Closed Set)` 的闭集成员）。
2. **跨执行持久、包外落点**：该数据跨执行持久存在，且落在技能包之外的 store（落点是运行期策略，见 `## State vs Skill Package`）。
3. **行为相关**：后续执行的行为或输出可以因该数据而不同。

任一问不满足 ⇒ **无状态**。

判定 MUST NOT 计入以下非状态输入（各自的边界在本页面内可判定）：

- **框架级簿记**：该单元 wrap-up 的反馈条目、运行判定记录、exec-quant 记录——每个单元每次执行都产生，与技能能力无关；
- **Execution Subject 身份**：技能作为可被版本化编辑的执行主体（`.specify/shared/definitions/self-improvement-definitions.md`），身份不是状态；
- **分发副本数量**：同一技能以无状态包分发多份、镜像与安装副本的多寡，不改变状态性；
- **一次性交付产物**：某次运行产生、不被该技能后续运行读取的用户交付文件（一次运行结束即失去作用）——它不是跨执行状态。

**无状态技能分发副本之间行为一致，除非定义本身不同。**

## State Kinds (Closed Set)

状态种类是**语义分类**，不是 store 路径清单；成员集合封闭，增删成员 MUST 是一次本页修订并同批更新守卫（`tests/contract/test_stateful_skill_definition.py`）。

| Kind ID | 名称 | 一句可判定含义 | 示例落点（按路径引用，不复述其 schema/规则） |
|---------|------|----------------|----------------------------------------------|
| `feedback-entry` | feedback 条目 | 技能自身能力产生或消费、供后续执行保留的反馈记录 | `.specify/feedback/`（owner: `.specify/shared/workflow/feedback-step.md` + `.specify/scripts/python/feedback-utils.py`）；或技能自有的外部运行库 |
| `learned-knowledge` | 学习到的知识 | 技能从既往执行中提炼、供后续执行读取的知识 | 自我优化飞轮的 caller-owned runtime store（`.specify/skills/improve-skills/references/self-optimization-grant.md`）；或记忆层 `.specify/knowledge/` |
| `memory-record` | 记住的记忆 | 技能写入、供后续执行读取的记忆条目 | `.specify/session/` 与 `.specify/knowledge/`（取值域 owner: `.specify/shared/declarations/facts/memory-types.yaml`；引擎: `.specify/scripts/python/memory-utils.py`） |

**状态实例（State Instance）**：某技能在某 store 中的一条持续记录；同一实例只归一个种类。种类是语义分类，不是路径枚举——示例落点按路径引用既有 store，不复述其 schema、阈值或处置规则。

## State vs Skill Package

**技能包（Skill Package）** = 技能目录整体——`SKILL.md` 与该目录下的全部分发内容（实仓现存的顶层内容种类含 `references/`、`.specify/scripts/`、`assets/`、`.specify/templates/`、`themes/`、`docs/`、`tests/`、`schema/` 与若干顶层文件；该枚举是当前事实读数，不充当封闭成员集）。技能包是可分发工件。

- 对包的编辑是**定义变更**（自我提升 / 版本化编辑），不是状态。
- 状态数据 MUST NOT 存放在技能目录内；镜像、安装与 `specify init` 只分发技能包，MUST NOT 分发状态。
- 状态落点 MUST 是运行期策略（owner: `.specify/shared/definitions/mechanism-policy-definitions.md` § Consumption Contract）；技能 MUST NOT 硬编码 store 路径；策略缺失时 MUST 停下并询问，MUST NOT 以默认路径填充。

## Boundaries with Existing Stores

本页只声明边界与指针；各 store 的 schema、阈值与处置规则归各自 owner，MUST NOT 在此复述。

| Store / 机制 | 边界 | Owner（路径指针） |
|--------------|------|-------------------|
| `.specify/feedback/` | 反馈 store；技能自身能力产生或消费的条目**可以**是其 feedback 状态；框架级簿记条目**不是**（`## Definition & Three-Question Test`） | `.specify/shared/workflow/feedback-step.md` + `.specify/scripts/python/feedback-utils.py` |
| `.specify/session/` 与 `.specify/knowledge/` | 记忆层；可承载记忆 / 学习知识状态 | 取值域 owner: `.specify/shared/declarations/facts/memory-types.yaml`；引擎: `.specify/scripts/python/memory-utils.py` |
| `.specify/history/` | 项目级、按工具的时间轴知识库；**不是**技能状态落点，其存在不使技能有状态 | `/speckit.history` + `.specify/scripts/python/history-utils.py` |
| Probe 注册表 | 观测基础设施的**定义**，不是状态 | `.specify/shared/definitions/probe-definitions.md` |

## The SSOT Problem & No Unified Solution

**状态 SSOT 问题**：同一技能以无状态包分发多份 → 各环境执行生成不同状态 → 相同技能在最终表现上不一致。包同步不携带状态，**因此状态分歧不会被分发机制消除**。

**裁决**：本特性**不提供统一同步方案**（问题陈述与裁决内容归 `requirements.md` FR-006，本页不复述其成员枚举）。**唯一规范手段是 `## State-Sync Notice at Execution End` 的执行末尾提示**（FR-008）。

本页 MAY 描述推荐的人工处置方式（由 agent / 用户决定是否同步、以何种方式同步），但 MUST NOT 将其写成自动机制或新流程。

## Statefulness Attribute

状态性由技能 frontmatter 的显式属性标识：

- **键**：`stateful`（STR-003），位于技能 `SKILL.md` 的首个 `---` 块。
- **闭合取值**：原始文本恰为 `true` 或 `false`。
- **缺省**：键缺席读作**无状态**。
- **非法取值**：键出现但取值不属于闭合集——含空值（`stateful:` 后无值）、同一 frontmatter 块内重复键、带引号的字符串（`"true"`）、数字（`1` / `0`）、其他布尔拼写（`True` / `yes`）——一律非法，守卫转红并点名文件；创作面 MUST 停下并修正，MUST NOT 猜测或静默改写。
- **正交性**：`classification`（接口朝向，owner: `.specify/shared/definitions/surface-interface-definitions.md`）的取值与语义不变，与本键正交；MUST NOT 引入第二分类轴。
- **消费面**：既有 frontmatter 面只以指针登记该键与缺省（`contracts/attribute-declaration.contract.md` C-020…C-030），MUST NOT 复制本页判据。

## State Declaration

`stateful: true` 的技能 MUST 在自身正文携带**恰好一节** `## State Declaration`；`false` 或缺省的技能 MUST NOT 携带该节，也 MUST NOT 携带 standalone 提示块。

行文法（每行一条，守卫机械解析）：

- `<kind-id>` — written at: § <标题文本>

- `<kind-id>` MUST 属于 `## State Kinds (Closed Set)` 闭集，且同一节内不得重复；
- 行数 ≥ 1；
- `<标题文本>`（去除首尾空白）MUST 逐字等于同一 `SKILL.md` 内某个 `##` 或 `###` 标题（去除行首井号与首尾空白后的文本），使「写入点」可机械追溯；
- 节内 MUST NOT 引入 store 路径、schema 或阈值文字；被点名的写入点仍是技能自身既有工作流节，不是新步骤、新 store 或新引擎调用（`## State vs Skill Package`）。

## State-Sync Notice at Execution End

> Handler anchor：probe 注册表 `h-state-sync-notice`（kind=`agent`）的 action 逐字等于本节标题（`.specify/shared/definitions/probe-definitions.md`）。

**规则**：当且仅当（a）被执行技能声明 `stateful: true`，**且**（b）本次执行执行了该技能 `## State Declaration` 点明的至少一个写入点标题节——则 agent 上下文 MUST 出现**恰好一行** `STATE-SYNC: 当前技能有状态修改，需要进行同步`；任一条件不满足时 MUST 出现零行。「无写入」不得读成「无状态」；「有写入」不得读成「有状态」（无状态技能即使产生状态样写入也不触发）。

**命中口径**：「执行了写入点」按该工作流节被进入并执行计，不按单次写入是否成功计——写入失败仍算命中。落点缺失或不可写属策略 / 环境问题，按 mechanism-policy 的消费契约停下并上送，提示规则不改变该处置。

**禁令（五成员）**：提示 MUST 是告知性的——MUST NOT 触发自动同步、网络传输、新存储、引擎调用或阻塞等待；MUST NOT 改变既有 wrap-up 步骤的顺序或语义。用户要求「自动同步」时，MUST 说明本特性不提供统一方案并给出合规替代。

**载体（runtime-mode 互斥，共三形态，一次执行至多一条提示）**：

- **项目模式 + 已编译技能** → probe 注册表 handler + binding 经既有 `compile-embeds` 渲染为每个 `## Wrap-up` 的纯指针行（本页路径 + 本节标题）；
- **项目模式 + 未编译但带 `## Feedback` 的技能** → `.specify/templates/skills-template.md` 的 `## Feedback` 纯指针行；
- **standalone（任何技能形态）** → 技能正文的下列自包含块（反向 runtime-mode 门）。

**Standalone 块模板**（owner 模板；有状态技能正文的块 MUST 与本模板规范化一致——测试钉住的字面量，合法重复 #2）：

<!-- standalone-block-template:begin -->
**Standalone state-sync notice.** Reverse runtime-mode gate: this block applies only when `${SKILL_WORKDIR}/.specify/` does not exist (`[ ! -d "${SKILL_WORKDIR:-.}/.specify" ]`), i.e. standalone mode; in a Spec Kit project the compiled `## Wrap-up` step carries the notice instead.

At execution end, when this skill declares `stateful: true` **and** this run executed at least one write point named in `## State Declaration`, emit exactly one line:

`STATE-SYNC: 当前技能有状态修改，需要进行同步`

Otherwise emit nothing. The notice is informational only: MUST NOT trigger automatic sync, network transfer, new storage, engine calls, or blocking waits.
<!-- standalone-block-template:end -->

## Perceived Flow Roster (Closed)

被本概念感知的流程面为封闭名册（CS-1…CS-8），每面 MUST 履行其义务；名册增删 MUST 是一次本页修订并同批更新守卫。

| # | 面 | 义务（指针落点） |
|---|----|------------------|
| CS-1 | `create-skills` | 创建时按三问判定（`## Definition & Three-Question Test`）、登记属性与状态声明（`## Statefulness Attribute` / `## State Declaration`）、按结果写入 standalone 自包含提示块，并在完成报告写明判定；`.specify/skills/create-skills/SKILL.md` Step 2 / Step 3 / Step 6 / Step 8 |
| CS-2 | `improve-skills` | 每次优化重新判定，并在同一变更中更新属性 / 状态声明 / standalone 提示块；`.specify/skills/improve-skills/SKILL.md` Workflow |
| CS-3 | `merge-skills` | 合并后重新判定目标并登记；不迁移状态数据；报告不宣称继承或丢弃状态能力；`.specify/skills/merge-skills/SKILL.md` § 8 |
| CS-4 | `run-skills` | 转述目标产出时保留其状态同步提示，不吞掉、不伪造；`.specify/skills/internal/run-skills/SKILL.md` § 3 / Boundaries |
| CS-5 | `.specify/templates/skills-template.md` + `.specify/scripts/bash/create-new-skill.sh` | 以指针登记可选属性与缺省；脚手架产物默认无状态 |
| CS-6 | `.specify/skills/improve-skills/scripts/skill-shape.py` | 兼容性：合规的 `## State Declaration` MUST NOT 改变其判定；MUST NOT 新增 frontmatter 规则 |
| CS-7 | `.specify/templates/commands/skills.md` | 一条指向本页的入口指针；per-tool 副本经既有 `.specify/scripts/python/regen-command-copies.py` 再生成 |
| CS-8 | 执行末尾链 | FR-008 的三形态载体（`## State-Sync Notice at Execution End`） |

**不入册（两条判定与理由）**：

- `coaching-skills`——经核对不编辑技能定义（只给执行反馈与微调建议），不承担状态性判定与登记义务；
- 命令面（`.specify/templates/commands/*`）——不承载技能执行提示；提示只在技能最终小节链上出现。

## Terminology Disambiguation

**Stateful Skill（有状态的技能）** 与下列六个近邻 MUST NOT 被合并为同一含义；「状态」「记忆」「知识」字面在不同领域含义不同：

1. **技能分类标注（`classification`）**——接口朝向（external / internal），owner: `.specify/shared/definitions/surface-interface-definitions.md`；与状态性正交（`## Statefulness Attribute`）。
2. **Execution Subject**——自我提升语境中可被版本化编辑的执行主体，owner: `.specify/shared/definitions/self-improvement-definitions.md`；身份不是状态。
3. **自我优化飞轮的运行期数据**——caller-owned runtime store 中的运行数据（`.specify/skills/improve-skills/references/self-optimization-grant.md`）；它是本概念的一个实例形态，不是本概念的 owner。
4. **Probe 体系**——观测基础设施的定义（`.specify/shared/definitions/probe-definitions.md`）；观测不是状态。
5. **Memory Layer 与 History KB**——词汇表中的项目级知识面词条（`.specify/glossary.md`）；记忆层可承载状态，History KB 不是状态落点（`## Boundaries with Existing Stores`）。
6. **站点记忆 / 触发学习状态**——词汇表中各自的 `proposed` 条目（`.specify/glossary.md`）；它们是各自领域的状态，不是技能状态。

## Anchored Definition Counting Unit

**计量单位**：一次「功能定义发生」= 在扫描域（`.specify/shared/`、`skills/`、`.specify/templates/`）内、本页之外，出现下列任一内容且不是路径引用——

- (i) 三问判定程序的复述：同一段落内出现至少两个判定条件内容（如「跨执行」与「技能包之外」、「后续执行」与「行为或输出」）；
- (ii) 状态种类闭集：同一表格或同一列表内枚举 ≥ 2 个 kind id（`feedback-entry` / `learned-knowledge` / `memory-record`）；
- (iii) 属性语义：以 `stateful` 为对象，同时给出闭合值域（`true` 与 `false` 两值并列为合法取值）或枚举 ≥ 2 个非法取值形态；
- (iv) 状态声明行文法 token：`written at: §`；
- (v) 以规范性触发语句（而非路径指针）出现的提示字面量；
- (vi) 感知面名册：同一段落内出现 ≥ 2 个 `CS-` 成员记号。

**排除清单**（不计入）：

- `requirements.md` § Shared Strings 行（规格引用锚点；不在扫描域内）；
- 测试内钉住的字面量（SSOT 允许的 guard copy；不在扫描域内）；
- 有状态技能正文的 standalone 自包含块（FR-008 明示的运行期载体；owner 模板为比对源、守卫规范化比对）；
- 带节锚的路径指针（编译行、清单指针、命令模板指针），以及单行登记形态——同一行同时含本页路径、键名 `stateful` 与缺省读法（C-029 / C-030 要求的注册面）；
- 日期化记录。

**计数 = 0**（SC-006）：种入一份锚定复制使 `tests/contract/test_stateful_skill_surfaces.py` 转红、删除后转绿。