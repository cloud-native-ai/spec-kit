# Requirements Specification: Stateful Skills — 有状态的技能

**Requirement Branch**: `121-stateful-skills`  
**Created**: 2026-12-04  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "需要在框架中引入"有状态的技能"这个概念, 传统的应用中skill都应该是无状态的,也是基于此进行打包和分发,但是在实际使用中技能是需要有状态的, 几个经典场景是: 包含了feedback的skill(feedback条目就是状态), 具备学习能力的skill(学习到的知识就是状态),具备记忆能力的skill(记住的记忆就是状态). 这种类型的技能所面临的问题就是状态的SSOT问题,因为技能是以无状态的形态分发的可能分发了多份,每个技能在不同的环境中执行就会生成不同的状态,最后这些不同状态的相同技能在最终的表现上就会不一致,需要开发一个特性:1) 先明确的定义"有状态的技能"这个概念,让这个框架中和技能相关的流程都感知到这个概念(如improve-skills等);2)需要明确定义状态都包含哪些内容(如上面的feedback,知识,记忆等;3)关于有状态的技能的SSOT问题无法给出统一方案,但是需要在技能执行 的最后提示agent上下文,当前技能有状态修改需要进行同步;4)需要在create-skills和improve-skills等技能中明确定义和管理 技能的状态, 在创建技能和优化技能的时候就需要判断这个技能是否有状态,然后使用明确的属性进行标识(默认是无状态)"

## Related Feature *(mandatory)*

**Feature ID**: 013  
**Feature Name**: Skills Command

## Overview

在框架中引入「有状态的技能（Stateful Skill）」这一一等概念，并让它沿既有机制落地：一份唯一 owner 页定义概念、判定判据与状态内容闭集；`create-skills` / `improve-skills` / `merge-skills` 等既有创作面在创建与优化时判定状态性并用明确的 frontmatter 属性标识（默认无状态）；技能执行末尾在 agent 上下文中给出可判定的同步提示。本特性**不为状态 SSOT 提供统一方案**——不新增同步器、网络、存储或运行时；唯一规范手段是执行末尾的提示（FR-006 / FR-008）。

**用户前提（作为待核验的研究前提，不预设为结论）**：传统上 skill 以无状态形态打包与分发；实际使用中技能需要状态（feedback 条目、学习到的知识、记住的记忆）。同一技能分发多份后，各环境执行产生不同状态，最终相同技能表现不一致——这是「有状态技能的 SSOT 问题」；统一解决方案不可行/不要求，替代手段是执行末尾的同步提示。

**证据锚（本仓实读，2026-12-04）**：

| 证据 | 事实 | 对应裁决 |
|---|---|---|
| `skills/external/create-skills/SKILL.md` + `references/skill-anatomy.md` + `references/skill-creation-quality-checklist.md` | 技能 frontmatter 现有键：必填 `name` / `description` / `classification`，可选 `argument-hint` / `user-invocable` / `disable-model-invocation` / `skill_id`；无「状态性」概念；`classification` 的取值与语义归 `shared/definitions/surface-interface-definitions.md` | A-04、FR-007、FR-009 |
| `skills/external/improve-skills/SKILL.md` + `references/self-optimization-grant.md` | 自我优化飞轮的运行数据按 subject key 落在 caller-owned runtime store；「state 或知识写入 `SKILL.md`」是明名列出的反模式 | A-02、FR-003、FR-004 |
| `shared/workflow/feedback-step.md` + `shared/definitions/probe-definitions.md`（`## Handler` / `## HandlerBinding`）+ `scripts/python/probe-utils.py` | 技能的最终小节是**编译生成**的 `## Wrap-up`（registry → compile-embeds）；技能面另带 runtime-mode 门（standalone 跳过整个 wrap-up） | A-09、FR-008 |
| `skills/internal/run-skills/SKILL.md` | 解析 → 执行 → 转述；不改目标技能文件；目标技能的产物必须被转述 | FR-009 |
| `.specify/feedback/`（feedback 条目）+ `scripts/python/feedback-utils.py`；`.specify/session/` + `.specify/knowledge/`（记忆层，`shared/declarations/facts/memory-types.yaml` + `memory-utils.py`）；`.specify/history/`（历史知识库） | 框架既有三类「状态样」载体；各自语义已有 owner；history 是项目级、按工具的时间轴蒸馏 | A-03、A-10、FR-005 |
| `shared/definitions/surface-interface-definitions.md` + `scripts/python/surface-interface-check.py` | `classification` = 接口朝向（external/internal），是封闭两值并已有只读 checker；与「有无状态」正交 | FR-007、FR-013 |
| `shared/definitions/self-improvement-definitions.md` | Skill 是 Execution Subject；定义变更（版本化编辑）与运行期状态是不同事物 | FR-004、FR-013 |
| `shared/definitions/probe-definitions.md` | Probe Class/Object/Handler 是观测基础设施的**定义**，非技能状态 | FR-005、FR-013 |
| `scripts/python/sync-mirrors.py` + `templates/skills-template.md` + `scripts/bash/create-new-skill.sh` + `specify init` | 技能以包形态分发：框架源 → `.specify/skills/` 镜像 → init 安装；模板是脚手架默认面 | A-07、FR-011 |
| `shared/definitions/framework-map.md` | `shared/` 新增文档的登记面 | FR-011 |
| `templates/commands/skills.md` | `/speckit.skills` 的 create / improve / merge / coach / run 路由入口 | FR-009 |

**边界与口径**：本特性只新增一份概念 owner 页、一个 frontmatter 属性、既有创作面的判定与登记义务、既有最终小节链上的一条提示接线、既有模板/清单/地图的指针，以及 `tests/` 层守卫。不新增 FR-012 封闭成员集中的任何成员；不改 feedback / memory / history / probe 的既有语义；不重构既有技能工作流。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 Feature 裁决（已裁决：绑定 Feature 013「Skills Command」，不新建 Feature；2026-12-04 clarify）**：按宪法 VII reuse-first 与 `shared/workflow/feature-integration.md` § Feature Binding Rules 裁决：**绑定 013**。证据：(a) 013 是技能生命周期的长寿命特性入口（"managing extensible skills and related tool artifacts"）；其兄弟规格 007/008/012/013-portable/017/030 六个迭代均以 `Feature ID: 013` 绑定，binding-precedent 成立（057 是 013 行的当前 Spec Path 指针，但其自身绑定 Feature 057，不计入兄弟集）；(b) 本特性的全部交付面——概念、属性、创作面判定、执行末尾提示——都是技能生命周期管理的一部分，不构成新的能力类别（区别于 083 的元技能治理与 109/120 的独立评价/方法论机制）；(c) 状态 SSOT 的「无统一方案」裁决不扩张 013 的边界，只增加一个概念与一条提示。绑定义务已在本阶段履行：`Related Feature` 落 013；`.specify/features/013-skills-command.md` 的 Related Specifications 登记本规格、绑定理由与状态；`.specify/features.md` 的 013 行 `Last Updated` 记录本阶段；**状态保持 `Implemented`，不回退**。
- **A-02 概念新颖性与消歧**：`Stateful Skill（有状态的技能）` 是本仓**新概念**——检索 `shared/definitions/`、`shared/guidelines/`、`shared/patterns/` 无既有 owner 页，`stateful` 不作为既有 frontmatter 键或声明层事实。必须与六个近邻消歧：技能分类标注（`classification`，接口朝向，owner: `shared/definitions/surface-interface-definitions.md`）、Execution Subject（`shared/definitions/self-improvement-definitions.md`）、自我优化飞轮的运行期数据（`skills/external/improve-skills/references/self-optimization-grant.md`，本概念的一个实例形态而非 owner）、Probe 体系（`shared/definitions/probe-definitions.md`，观测基础设施定义）、Memory Layer 与 History KB（词汇表既有条目，项目级知识面）、站点记忆 / 触发学习状态（词汇表既有 `proposed` 条目，各自领域的状态，不是技能状态）。「状态」字面不得被合并为同一含义。
- **A-03 状态内容闭集（下限三成员）**：状态种类闭集至少含 **feedback 条目**、**学习到的知识**、**记住的记忆** 三类；成员与含义由新 owner 页拥有，增删是一次 owner 修订 + 同批守卫更新。三类只是**语义种类**，不是 store 路径；示例落点按指针引用既有 store（feedback：`.specify/feedback/`；学习知识：自我优化飞轮的 caller-owned runtime store 或记忆层；记忆：`.specify/session/` + `.specify/knowledge/`），owner 页不复述各 store 的 schema、阈值或处置规则。
- **A-04 属性形态（单键布尔 + 默认无状态）**：状态性用一个可选 frontmatter 键标识——`stateful`（[[STR-003]]），闭合两值 `true` / `false`；**缺省（键缺席）读作无状态**；键出现但取值不属于闭合集（含空值 `stateful:`、重复键、字符串或数字）为非法取值，守卫转红。不引入列表型第二属性；有状态技能在自身正文中携带一份紧凑的「状态声明」（至少一个闭集成员 + 每个种类的状态写入工作流点），无状态技能不携带。属性语义归概念 owner 页；既有 frontmatter 面（`skill-anatomy.md` § Optional Frontmatter、`skill-creation-quality-checklist.md` § Metadata & Frontmatter、`templates/skills-template.md` 注释）只以指针登记该键，不复制语义。`classification` 的取值与语义不变。
- **A-05 运行时提示的载体（两种运行模式各一）**：Spec Kit 项目模式下，提示规则由**既有最终小节链**承载一次——`shared/workflow/feedback-step.md`（最终小节语义 owner）与 probe registry 编译的 `## Wrap-up`（`shared/definitions/probe-definitions.md`）以**指针行**指向 owner 页的提示节，禁止逐技能手写副本；standalone 模式下，共享文档不存在，按 `shared/workflow/runtime-mode.md` 的矩阵由有状态技能自身携带自包含块。两侧必须以 runtime-mode 门控互斥，使一次执行至多产生一条提示。
- **A-06 提示的触发与形态可判定性**：「本次执行确有状态修改」的判据由 owner 页声明为：该次运行执行了该技能**已声明的状态写入工作流点**中的至少一处；因此有状态技能的状态声明必须点名这些工作流点（A-04）。提示形态是唯一规范字面量（[[STR-002]]），出现/不出现可被机械断言；提示是**告知性**的，不触发同步、不阻塞、不调用引擎、不写新存储。
- **A-07 Two Hats 口径**：全部编辑落框架源（`shared/`、`skills/`、`templates/`、`scripts/`、`tests/`），`.specify/` 对应文件是既有镜像机制（`scripts/python/sync-mirrors.py`）的生成副本，永不手改；命令副本经既有 `scripts/python/regen-command-copies.py` 再生成；分发经 publish → install → `specify init`。
- **A-08 不新增 instructions 常驻节的裁决**：本概念是技能创作/执行面的局部规则，不是全项目工作流纪律；可达性由 `/speckit.skills` 命令模板 + 三个创作面 + 模板/清单一处 + framework-map 一处承载，不新增 `instructions` 常驻小节（避免每次会话注入与其无关的概念）。若实现阶段发现可达性不足，须显式上送并记录，不得静默扩面。
- **A-09 执行末尾的唯一读法**：技能执行末尾 = 该技能最终工作流小节执行完毕之时；Spec Kit 项目模式下即编译的 `## Wrap-up`；standalone 模式下即技能正文的最后一步。提示不改变既有 wrap-up 步骤的顺序、语义或引擎调用，只在其后增补一次条件性告知。
- **A-10 store 边界裁决**：`.specify/feedback/`、`.specify/session/` + `.specify/knowledge/` 可以是技能状态的**落点**，但 store 的语义、schema、处置与阈值仍归各自 owner；`.specify/history/` 是项目级、按工具的时间轴知识库（owner: `/speckit.history` + `history-utils.py`），**不是**技能状态落点，技能不因存在 history 而成为有状态；probe 注册表是观测定义，不是状态。**框架级簿记**——每个单元 wrap-up 都会记录的 feedback 条目、运行判定记录、exec-quant 记录——不构成技能状态（否则所有技能都将是有状态的，「默认无状态」失效）。
- **A-11 零新增机制与守卫落点**：本特性不新增任何运行面机制；属性合规与接线守卫落在既有 `tests/` 层（契约测试），不扩宽既有扫描器模式、不新增 gate 脚本。`skill-shape.py` 的职责仍是 L1 体量形状（owner: `skills/external/improve-skills/references/skill-slimming-principles.md`），**不**新增 frontmatter 校验规则；属性合规属守卫而非形状门。
- **A-12 评分/评价类判据的引用纪律**：本特性不新增评分或评价；若守卫复用既有机制（如 `surface-interface-check.py` 的只读判定、`probe-utils.py --action compile-embeds --check`），只按路径引用其规则，不复述其判据表或阈值。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 打开一页即可判定「有状态的技能」是什么、状态包含什么 (Priority: P1)

一名框架维护者、技能作者或 agent 需要判断某个技能是否有状态时，只打开概念的唯一 owner 页，即可得到一组可判定的答案：有状态/无状态的判据（三问判定）、状态种类的封闭集（feedback 条目 / 学习到的知识 / 记住的记忆）、状态与技能包本体的边界、与既有 store（feedback / memory / knowledge / history）及 probe 的关系、状态 SSOT 问题的陈述与「无统一方案」的裁决、以及被本概念感知的流程名册。其他表面只以路径 + 节锚指向本页。

**Why this priority**: 没有唯一且可判定的定义，「有状态的技能」就退化为形容词；属性、提示与守卫全部失去判据来源。

**Independent Test**: 对 owner 页跑结构契约测试：声明的全部事实面齐备且为可判定规则；用一份有状态夹具与一份无状态夹具分别执行判定程序，得到确定且相反的结论；对每个必备面做删除或弱化变异，守卫转红，复原转绿。

**Acceptance Scenarios**:

1. **Given** 只读 owner 页，**When** 读者要判定任一技能是否有状态，**Then** 能按页内的三问判据得到唯一答案，并能在同一页找到状态种类闭集与状态/包边界，无需打开其他文档。
2. **Given** 一个仅在 wrap-up 中产生框架反馈簿记条目的普通技能，**When** 按判据判定，**Then** 它被判为无状态（框架簿记不等于技能状态）。
3. **Given** 一个每次执行都会把尝试记录写入外部运行库并在后续运行中读取的技能，**When** 按判据判定，**Then** 它被判为有状态，且其状态种类可在闭集中指名。

---

### User Story 2 - 创建、优化与合并技能时判定并用属性登记状态性 (Priority: P1)

一名技能作者通过 `create-skills` 创建新技能、通过 `improve-skills` 优化既有技能、或通过 `merge-skills` 合并两个技能时，流程会按 owner 页判据判定结果技能是否有状态，并在其 frontmatter 中登记：有状态写 `stateful: true` 并携带状态声明；无状态保持缺省（缺省即无状态，也可显式 `false`）。判定结果写入该次运行的报告，属性与声明随技能一起分发。

**Why this priority**: 「默认无状态、有状态显式标识」是把概念变成可执行事实的最小载体；没有它，运行期提示与后续同步决策都无锚点。

**Independent Test**: 对三个创作面跑结构断言：判定与登记义务指针在场且路径可解析；对技能分发面（`skills/` + `.specify/skills/`）扫描属性取值；用非法值夹具（如 `stateful: maybe`）验证守卫转红；用有/无状态夹具验证声明形状的成对成立。

**Acceptance Scenarios**:

1. **Given** 一个不使用任何跨运行数据的技能，**When** 经 `create-skills` 创建，**Then** 产物不含状态声明、`stateful` 缺省或为 `false`，报告写明判定为无状态。
2. **Given** 一个把学习结果写入外部运行库并在后续运行读取的技能，**When** 经 `improve-skills` 优化，**Then** 其 frontmatter 登记 `stateful: true`，正文携带至少一个闭集成员与对应状态写入点，报告写明判定为有状态。
3. **Given** 一个无状态源技能合并进目标技能，**When** 经 `merge-skills` 合并，**Then** 目标技能被重新判定并登记；源的状态数据不被迁移，合并报告不宣称目标继承或丢弃了状态能力。
4. **Given** 任一 `SKILL.md` 携带非法状态性取值，**When** 运行守卫，**Then** 该缺陷被点名且退出码非零。

---

### User Story 3 - 执行末尾收到可判定的状态同步提示 (Priority: P1)

一名 agent 执行一个有状态技能并真的写入/更新了状态；在该次执行末尾的 agent 上下文中，它恰好看到一条规范提示：当前技能有状态修改、需要进行同步。若技能无状态，或本次执行没有发生状态写入，则看不到这条提示。提示不触发任何自动同步、网络传输或新存储——是否同步、如何同步由 agent 与用户自行决定。

**Why this priority**: 这是本特性对状态 SSOT 问题的唯一规范手段；没有它，多副本状态分歧只能靠事后偶然发现。

**Independent Test**: 静态面——载体接线契约测试：规范字面量与 Shared Strings 一致；两个 mode 载体各自接线且 runtime-mode 互斥；删除字面量或载体指针使守卫转红（逆样本）。运行面——一次记录在案的执行演练（drill）：同一有状态夹具技能在「命中已声明写入点 / 未命中」两个剧本下，命中剧本的 agent 上下文恰含一行 [[STR-002]]、未命中剧本不含；无状态夹具技能的两个剧本均不出现提示（条件 (a) 不成立）。四象限结果由静态规则与演练记录合并成立；不新增传感器。

**Acceptance Scenarios**:

1. **Given** 一个声明有状态且本次执行写入了一个状态实例的技能，**When** 执行到达末尾，**Then** agent 上下文中出现恰好一行规范提示，且该提示不触发任何阻塞等待或自动动作（既有 wrap-up 步骤的既有行为不变）。
2. **Given** 一个有状态技能但本次执行未写入任何状态，**When** 执行到达末尾，**Then** 不出现提示，且运行结果与有无提示无关。
3. **Given** standalone 部署（无 `.specify/`），**When** 有状态技能发生状态写入并执行完毕，**Then** 提示仍按技能自带的 runtime-mode 分支出现；不要求任何引擎或 store 存在。
4. **Given** 一条提示已经出现，**When** 检查运行副作用，**Then** 不存在自动同步、网络调用、新存储写入或引擎调用被该提示触发。

---

### User Story 4 - 概念随既有分发面到达下游项目并被相关流程感知 (Priority: P2)

一个新初始化的下游项目通过既有分发机制获得完整概念：owner 页随 `shared/` 安装；`/speckit.skills` 命令模板与三个创作技能各带入口指针；技能模板与质量清单登记属性约定；framework-map 登记新文档；`run-skills` 转述目标技能产出时保留提示。全程不存在「init 之后手工打补丁」的实例修复。

**Why this priority**: 概念若不能到达消费项目，就只是本仓的内部笔记；「落机制侧而非实例侧」（Two Hats）是宪法 XI 的硬要求。

**Independent Test**: 按产物类跑分发检查——镜像对逐字节一致；命令副本再生成一致；fresh-init 夹具可见 owner 页与全部接线；被触达 `SKILL.md` 形状门 exit 0；framework-map 行在场。

**Acceptance Scenarios**:

1. **Given** 框架源新增的 owner 页与接线，**When** 执行既有镜像投影与 init 流程，**Then** 安装副本逐字节一致且 fresh-init 夹具可见概念页与接线。
2. **Given** `/speckit.skills` 命令模板新增入口指针，**When** 运行既有副本再生成，**Then** 每工具副本与模板一致且引脚解析成功。
3. **Given** 技能模板与质量清单登记了属性约定，**When** 用脚手架创建新技能，**Then** 产出的技能默认无状态且属性约定可被发现。

---

### Edge Cases

- **有状态 → 无状态的能力变更**：能力被移除时，`improve-skills` 必须在同一次变更中移除属性、状态声明与（standalone 模式下）技能正文中的自包含提示块；Spec Kit 项目模式的提示由共享编译载体承载，不随单技能增删（条件 (a) 不再成立，提示自然消失）。既有 store 中的历史状态留在原 store（不是技能包内容），不迁移、不静默删除，由用户自行处置。
- **无状态 → 有状态的能力新增**：同一变更中写入 `stateful: true`、状态声明（≥1 闭集成员）与提示步骤；不得只改属性而遗漏声明或提示。
- **合并携带状态能力**：`merge-skills` 重新判定目标；状态数据不随合并迁移（迁移机制不在本特性范围）；源技能遗留状态保持原状，其同步责任不因合并而消失。
- **有状态技能本次无状态写入**：不出现提示；「无写入」不得被读成「无状态」。
- **无状态技能产生框架簿记**：wrap-up 的反馈条目、运行判定、exec-quant 记录不置 `stateful: true`，也不触发提示。
- **无状态技能本次执行产生状态样写入**：不出现提示——触发条件是「技能声明为有状态」与「本次命中已声明的状态写入点」的合取，缺任一即无；「有写入」不得被读成「有状态」。
- **属性取值非法或歧义**（如 `stateful: maybe`、空值 `stateful:`、重复键）：守卫转红；创作面必须停下并修正，不得猜测或静默改写。
- **standalone 部署无 `.specify/`**：提示仍须可用（技能自带自包含块）；不得要求引擎、store 或共享文档存在。
- **同一技能的多副本（canonical + 镜像 + 宿主安装）**：属性与声明只有一个真源（技能本体），镜像逐字节一致；不一致是镜像漂移缺陷，不是两个状态性判定。
- **状态落点缺失或不可写**：按 mechanism-policy 的消费契约停下并上送（缺策略 ≠ 环境错误），不得硬编码回退路径。
- **`run-skills` 转述目标产出**：目标技能的提示必须被保留；吞掉提示或伪造提示都是转述缺陷。
- **用户要求「自动同步」**：明确说明本特性不提供统一同步方案；给出合规替代（人工决定是否/如何同步），不得静默实现自动同步。
- **提示与用户可见性**：提示面向执行 agent 的上下文；若被转述给人类读者，须遵守 `.specify/shared/guidelines/user-facing-comprehension.md`。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 框架 MUST 建立唯一 owner 页 `shared/definitions/stateful-skill-definitions.md`（[[STR-001]]；框架源；安装副本为 `.specify/shared/definitions/` 镜像），并在开头声明它拥有的事实面：(a) 有状态/无状态定义与三问判定程序（FR-002）；(b) 状态种类闭集（FR-003）；(c) 状态与技能包本体的边界及与既有 store 的关系（FR-004 / FR-005）；(d) 状态性属性（[[STR-003]]）的键、闭合取值、缺省与状态声明形态（FR-007）；(e) 状态 SSOT 问题陈述与「无统一方案」裁决（FR-006）；(f) 运行时同步提示的字面量（[[STR-002]]）、触发谓词、形态、落点与禁令（FR-008）；(g) 被本概念感知的流程名册（FR-009）与术语消歧（FR-013）；(h) 「第二份功能定义数 = 0」的锚定定义计量单位（FR-010 / SC-006）。任何其他表面 MUST 以「路径（+ 节锚）」引用本页，MUST NOT 复述其闭集、判据或字面量。
- **FR-002**: owner 页 MUST 定义可判定的三问判定程序：技能为**有状态**当且仅当同时满足 —— (1) 其声明的能力读取或产生至少一个状态种类（闭集成员）；(2) 该数据跨执行持久存在，且落在技能包之外的外部 store（落点为运行期策略）；(3) 后续执行的行为或输出可以因该数据而不同。任一不满足即**无状态**（缺省）。判定 MUST NOT 计入以下非状态输入：框架级簿记（该单元 wrap-up 的反馈条目、运行判定记录、exec-quant 记录）、Execution Subject 身份、分发副本数量、一次性交付产物。判定 MUST 可在不执行技能的前提下于创建/优化时完成。
- **FR-003**: owner 页 MUST 以封闭集声明状态种类，至少含 feedback 条目、学习到的知识、记住的记忆三类；每个成员 MUST 有一句可判定的含义与至少一个示例落点（按路径引用既有 store/owner，不复述其 schema 或规则）；增删成员 MUST 是一次 owner 修订并同批更新守卫。一个**状态实例**是某技能在某 store 中的一条持续记录；状态种类是语义分类，不是路径清单。
- **FR-004**: owner 页 MUST 声明「状态不是技能包的一部分」：技能包 = **技能目录整体**（`SKILL.md` 与该目录下的全部分发内容；实仓现存的顶层内容种类含 `references/`、`scripts/`、`assets/`、`templates/`、`themes/`、`docs/`、`tests/`、`schema/` 与若干顶层文件——该枚举是当前事实读数，不充当封闭成员集）是可分发工件；对包的编辑是**定义变更**（自我提升/版本化编辑），不是状态；状态数据 MUST NOT 存放在技能目录内；镜像、安装与 `specify init` 只分发技能包，MUST NOT 分发状态。状态落点 MUST 是运行期策略（owner: `shared/definitions/mechanism-policy-definitions.md`）；技能 MUST NOT 硬编码 store 路径；策略缺失时 MUST 停下并询问，MUST NOT 以默认路径填充。
- **FR-005**: owner 页 MUST 声明与既有 store / 机制的四条边界，每条以路径引用其 owner：`.specify/feedback/` 是反馈 store（owner: `shared/workflow/feedback-step.md` + `scripts/python/feedback-utils.py`），技能自身能力产生或消费的条目可以是其 feedback 状态，框架簿记条目不是（FR-002）；`.specify/session/` + `.specify/knowledge/` 是记忆层（取值域 owner: `shared/declarations/facts/memory-types.yaml`，引擎 `scripts/python/memory-utils.py`），可承载记忆/学习知识状态；`.specify/history/` 是项目级时间轴知识库（owner: `/speckit.history` + `scripts/python/history-utils.py`），不是技能状态落点，其存在不使技能有状态；Probe 注册表（`shared/definitions/probe-definitions.md`）是观测基础设施定义，不是状态。
- **FR-006**: owner 页 MUST 定义**有状态技能的 SSOT 问题**（同一技能以无状态包分发多份 → 各环境生成不同状态 → 相同技能表现不一致；包同步不携带状态，因此状态分歧不会被分发机制消除），并 MUST 裁决：本特性**不提供统一同步方案**——不新增同步器、合并器、传输、状态 schema、版本化或存储；唯一规范手段是 FR-008 的执行末尾提示。页面 MAY 描述推荐的人工处置方式（由 agent/用户决定是否同步、以何种方式同步），但 MUST NOT 将其写成自动机制或新流程。
- **FR-007**: 状态性 MUST 由技能 frontmatter 的显式属性标识：键 `stateful`（[[STR-003]]），闭合取值 `true` / `false`，缺省（键缺席）读作无状态。`stateful: true` 的技能 MUST 在自身正文携带**状态声明**：至少一个 FR-003 闭集成员，并为每个成员点名写入该状态的工作流点；`false` 或缺省的技能 MUST NOT 携带状态声明。属性语义由 owner 页（[[STR-001]]）拥有；既有 frontmatter 面（`skills/external/create-skills/references/skill-anatomy.md` § Optional Frontmatter、`skills/external/create-skills/references/skill-creation-quality-checklist.md` § Metadata & Frontmatter、`templates/skills-template.md`）MUST 以指针登记该键与缺省，MUST NOT 复制其判据；`classification` 的取值、语义与 checker 不变；MUST NOT 新增第二套分类轴。属性取值 MUST 可被既有守卫机制（`tests/` 层）机械校验；MUST NOT 为此新增扫描器。
- **FR-008**: 每个技能执行末尾 MUST 遵守一条可判定的同步提示规则：当且仅当（a）被执行技能声明为有状态，且（b）本次执行执行了该技能状态声明中至少一个状态写入工作流点，则 agent 上下文 MUST 出现**恰好一行**规范提示 `STATE-SYNC: 当前技能有状态修改，需要进行同步`（[[STR-002]]）；任一条件不满足时 MUST NOT 出现。提示 MUST 是告知性的：MUST NOT 触发自动同步、网络传输、新存储、引擎调用或阻塞等待；MUST NOT 改变既有 wrap-up 步骤的顺序或语义。载体 MUST 复用既有运行期分面：Spec Kit 项目模式下由既有最终小节链（`shared/workflow/feedback-step.md` + probe registry 编译的 `## Wrap-up`，owner: `shared/definitions/probe-definitions.md`）以指针承载一次，MUST NOT 逐技能手写规则副本；standalone 模式下由有状态技能正文的自包含块承载（runtime-mode owner: `shared/workflow/runtime-mode.md`）；两侧 MUST 以 runtime-mode 门控互斥，使一次执行至多出现一条提示。触发谓词的判据归 owner 页（A-06）。
- **FR-009**: owner 页 MUST 以封闭名册声明被本概念感知的流程面，且每个面 MUST 履行其义务：(1) `create-skills`——创建时判定（FR-002）、登记（FR-007）、按结果写入状态声明与 standalone 自包含提示块（FR-008），并在质量清单中增加对应检查项；(2) `improve-skills`——每次优化重新判定并在同批更新属性/声明/提示步骤；被触达 `SKILL.md` 形状门 exit 0；(3) `merge-skills`——合并后重新判定目标并登记，不迁移状态数据、不静默继承或丢弃状态能力；(4) `run-skills`——转述目标产出时保留目标技能的提示，不吞掉、不伪造，解析与失败语义不变；(5) `templates/skills-template.md` + `scripts/bash/create-new-skill.sh`——登记可选属性与缺省，脚手架产物默认无状态；(6) 技能形状门 `skills/external/improve-skills/scripts/skill-shape.py`——兼容性验证：合规的有状态声明 MUST NOT 改变其判定结果，MUST NOT 向其中新增 frontmatter 规则（A-11）；(7) `templates/commands/skills.md`——携带一条指向 [[STR-001]] 的入口指针并经既有 `scripts/python/regen-command-copies.py` 再生成每工具副本；(8) 执行末尾链（FR-008 载体）。名册为封闭集：`coaching-skills` 经核对不编辑技能定义、命令面不承载技能执行提示，均不入册；增删名册 MUST 是一次 owner 修订并同批更新守卫。
- **FR-010**: 本特性 MUST 交付确定性守卫（既有 `tests/` 层），至少断言：owner 页（[[STR-001]]）存在并自声明（FR-001）；状态种类与属性取值两个闭集齐备（FR-003 / FR-007）；技能分发面（框架源 `skills/` + 安装镜像 `.specify/skills/`；排除 `.specify/.tmp/`、`.specify/archive/` 与 worktree 副本，镜像一致性由 FR-011 单独承接）内每个 `SKILL.md` 的属性（[[STR-003]]）取值合法且缺省读作无状态，有状态者声明 ≥1 闭集成员与写入点、无状态者无声明（FR-007）；三创作面与 `run-skills` 的义务指针在场且可解析（FR-009）；提示字面量（[[STR-002]]）与两个 mode 载体接线互斥（FR-008）；镜像一致、framework-map 登记、fresh-init 夹具（FR-011）；无第二份功能定义（计量单位由 owner 页声明）；零新增机制（FR-012）。每个新检查 MUST 带逆样本（弄坏输入使守卫转红、复原转绿）；守卫 MUST 是只读的，MUST NOT 新增扫描器或修改既有扫描器模式。
- **FR-011**: owner 页与全部接线 MUST 经既有分发机制到达下游：框架源 [[STR-001]] 与其 `.specify/` 镜像逐字节一致（`scripts/python/sync-mirrors.py`）；`shared/definitions/framework-map.md` 登记该页；`templates/commands/skills.md` 的每工具副本经既有再生成与模板一致；fresh-init 夹具 MUST 证明安装副本携带 owner 页与模板/清单接线；MUST NOT 新增 store 或运行时目录（成员集归 FR-012）、MUST NOT 新增 `.gitignore` 规则或交付面。
- **FR-012**: 本特性 MUST NOT 新增以下封闭成员集中的任何成员：命令、技能、store、扫描器、采集点、评分面、网络面、调度器、运行时目录。成员集是本特性唯一的成员枚举（其他行——FR-010、SC-005、契约与容器审计——MUST 引用本行，MUST NOT 另行枚举）。比较单元、基线（实现入口树）与派生命令归实现阶段的容器审计契约，允许差异集 = 空集。对既有机制的**扩展性使用**不是新成员：一个 frontmatter 键、probe registry 的一条 HandlerBinding 行、既有创作面与清单的指针、`tests/` 层的守卫。
- **FR-013**: owner 页 MUST 以双语形态 `Stateful Skill（有状态的技能）` 声明该概念，并消歧六个近邻（A-02）：技能分类标注（`shared/definitions/surface-interface-definitions.md`）、Execution Subject（`shared/definitions/self-improvement-definitions.md`）、自我优化飞轮运行期数据（`skills/external/improve-skills/references/self-optimization-grant.md`）、Probe 体系（`shared/definitions/probe-definitions.md`）、Memory Layer / History KB（词汇表既有条目）、站点记忆 / 触发学习状态（词汇表既有 `proposed` 条目）。词汇表侧 MUST 以 `origin=auto` / `status=proposed` 提案登记 `Stateful Skill` 词条，含义指向 [[STR-001]]；不同含义的「状态」「记忆」「知识」字面 MUST NOT 被合并为同义。

### Key Entities *(include if requirement involves data)*

- **Stateful Skill（有状态的技能）**：满足 FR-002 三问判定的技能；其能力依赖跨执行的外部状态数据，表现可因环境而异。
- **Stateless Skill（无状态技能）**：不满足三问判定（缺省）的技能；分发副本之间行为一致，除非定义本身不同。
- **State kind（状态种类）**：FR-003 闭集成员（feedback 条目 / 学习到的知识 / 记住的记忆 及后续 owner 修订加入者）；语义分类，不是路径。
- **State instance（状态实例）**：某技能在某外部 store 中的一条持续记录；跨执行存在并可能影响后续行为。
- **Statefulness attribute（状态性属性）**：frontmatter 键 [[STR-003]]（`stateful`），闭合两值，缺省读作无状态。
- **State declaration（状态声明）**：有状态技能正文中的紧凑声明——闭集成员 + 每个成员的状态写入工作流点。
- **State-sync notice（状态同步提示）**：执行末尾的条件性告知行 [[STR-002]]；告知性，不触发同步。
- **Consumer surface（感知面）**：FR-009 封闭名册中的流程面（创作/合并/运行/模板/形状门/命令模板/最终小节链）。
- **SSOT problem（状态 SSOT 问题）**：同一技能多副本各自积累不同状态、导致表现不一致的问题；本特性只定义问题与提示，不提供统一方案。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` 标准库（守卫测试与既有 checker 消费） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增第三方依赖 | `pyproject.toml` | 新增守卫经唯一入口在可得 CPython 上通过；`>=3.8` 以静态约束承接 | FR-010 | 本环境运行版本不做 `>=3.8` 运行时验证 |
| RS-002 | `pytest` 测试运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增/受影响测试经该入口运行，失败名零新增 | FR-010 | 无新增执行前提 |
| RS-003 | POSIX `bash`（唯一测试入口） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限 | `scripts/bash/run-tests.sh` | 新增测试全部经该入口执行 | FR-010 | 无新增执行前提 |
| RS-004 | 概念 owner 页、属性、状态声明、提示与清单/模板接线 | in-scope | 本特性 | 不适用（仓内实现） | — | 结构契约测试、镜像一致性与 fresh-init 夹具证明交付面齐备 | FR-001, FR-007, FR-008, FR-009 | 无 |
| RS-005 | 既有分发机制（`sync-mirrors.py`、`regen-command-copies.py`、init 资产安装） | in-scope | 本特性（接线）与框架既有机制 | 不适用（复用既有机制，零新增） | — | 副本再生成与 fresh-init 夹具运行通过 | FR-011 | 无 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: owner 页（[[STR-001]]）单一定义齐备：FR-001 的 (a)–(h) 全部事实面在唯一 owner 页内以可判定规则存在；判定程序对一份有状态夹具与一份无状态夹具给出确定且相反的结论；逐面的删除/弱化变异腿全部使守卫转红、复原转绿，未修复变异腿数 = 0。 **Path**: final
- **SC-002**: 属性回环成立：技能分发面（`skills/` + `.specify/skills/`）扫描中 [[STR-003]] 只出现合法闭合值或缺失（缺失读作无状态），非法值夹具使守卫转红；声明成对的正向载体 = `tests/fixtures/stateful-skills/` 夹具对（`stateful-skill/SKILL.md` 携带 ≥1 个 FR-003 闭集成员与可解析写入点，`stateless-skill/SKILL.md` 不携带；夹具位于分发扫描单元之外，C-022），分发面内每个 `stateful: true` 技能同样携带 ≥1 闭集成员与对应状态写入点、`false`/缺省者不携带；`create-skills` / `improve-skills` / `merge-skills` 三面的判定与登记职责指针在场且路径解析成功。 **Path**: final
- **SC-003**: 提示可判定，按载体形态分别断言（三形态——standalone 自包含块 / 项目模式编译行 / 项目模式模板 Feedback 指针——不同构，任一形态的断言不得用于推断另一形态）：(a) 静态面（守卫）：(a1) 规范字面量（[[STR-002]]）与 owner 页提示节一致（值权威归 owner 页；requirements `STR-002` 行是规格引用锚点，守卫以其为 guard copy 比对——C-040），且规则正文（字面量、触发谓词、禁令）在 owner 页提示节在位；(a2) standalone 载体——有状态技能正文的自包含块携带反向 runtime-mode 门、[[STR-002]] 字面量、触发谓词与「不触发自动同步、网络传输、新存储、引擎调用或阻塞等待」的禁令，并与 owner 页块模板规范化比对一致；(a3) 项目模式已编译载体——probe 注册表 handler + binding 两行在位并经既有 `compile-embeds` 渲染为**纯指针编译行**（指向 owner 页提示节，不承载字面量、触发谓词细则或禁令），`compile-embeds --check` 零漂移；(a4) 项目模式未编译载体——`templates/skills-template.md` 的 `## Feedback` 节一条纯指针行（C-053，不承载字面量、触发谓词细则或禁令）；(a5) 三形态由同一 runtime-mode 检测规则与最终小节形态（`## Feedback` vs 编译 `## Wrap-up`）门控互斥（一次执行至多一条）；删除字面量、owner 页提示节、注册表行、模板 Feedback 指针或载体指针使对应守卫腿转红（逆样本成立）。(b) 运行面（记录在案的执行演练）：有状态夹具技能命中写入点剧本恰得一行 [[STR-002]]、未命中剧本得无；无状态技能两个剧本均得无；四象限由 (a) 的静态规则与 (b) 的演练记录合并成立；不新增传感器。 **Path**: final
- **SC-004**: 分发落地成立：(a) 本特性改动的每个有镜像文件与其 `.specify/` 副本逐字节一致；(b) `framework-map` 对 [[STR-001]] 的登记行在场；(c) `templates/commands/skills.md` 每工具副本经既有再生成与模板一致；(d) fresh-init 夹具携带 owner 页与模板/清单接线；(e) 被触达 `SKILL.md` 形状门 exit 0；例外仅当以五字段具名记录（`path` / `exit_code` / `owner` / `reason` / `reopen_condition`）落 `test-evidence/shape-gate.txt`，缺记录的失败即本项不成立。 **Path**: final
- **SC-005**: 零新增机制：容器审计对 FR-012 封闭成员集逐项证明新增数 = 0（基线 = 实现入口树；比较单元与允许差异集归 `contracts/distribution-guards.contract.md` C-092，分类谓词的定义 owner 为 FR-012、判定程序由守卫落定（C-092）；允许差异集 = 空集）；既有扫描器集（封闭三成员，命令根统一为 `.specify/scripts/python/`）：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json`（比较单元 = JSON `gates` 数组的逐条 finding，以 `id` 识别并全字段比较）、`python3 .specify/scripts/python/surface-interface-check.py --action check --repo .`（比较单元 = 以 `finding: ` 开头的逐条输出行）、`python3 .specify/scripts/python/script-interface-check.py --root .`（比较单元 = 逐条违规/发现行）相对冻结基线工件 `test-evidence/scanner-baseline.txt` 零新增：基线在实现入口树冻结（命令、逐条比较单元输出与日期），实现后复跑同一组命令的比较单元差集 = 空集。 **Path**: supporting
- **SC-006**: 边界与单一定义成立：FR-005 的四类 store/机制边界与 FR-013 的六个消歧近邻全部以路径指针解析；按 owner 页声明的锚定定义计量单位，第二份功能定义数 = 0；种入一份锚定复制使守卫转红、删除后转绿。 **Path**: supporting
- **SC-007**: 指针可解析：本特性新增的全部指针（owner 页内、创作面、命令模板、模板/清单、framework-map、词汇表提案）100% 解析成功；植入一个死指针使守卫转红（逆样本成立）。 **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 结构契约测试的退出码与断言输出（经 `scripts/bash/run-tests.sh` 运行）；夹具判定与变异演练的前后运行记录落 `test-evidence/`。
- **SC-002 Source**: 技能分发面（`skills/` + `.specify/skills/`）属性扫描与非法值夹具的前后运行记录；`tests/fixtures/stateful-skills/` 夹具对的正向成对运行记录；三创作面指针解析清单；落 `test-evidence/`。
- **SC-003 Source**: 静态面——三形态接线断言（standalone 块 / 编译行 / 模板 Feedback 指针）与逆样本的前后运行记录；运行面——执行演练记录（有状态/无状态夹具 × 命中/未命中剧本）；落 `test-evidence/`。
- **SC-004 Source**: 模板/live 逐字断言、镜像 parity 检查输出、`regen-command-copies.py --check`、fresh-init 夹具运行记录、形状门退出码；落 `test-evidence/`。
- **SC-005 Source**: 容器审计输出（成员集归 FR-012；比较单元与允许差异集归 `contracts/distribution-guards.contract.md` C-092；分类谓词定义 owner = FR-012、判定程序由守卫落定）与扫描器三命令的比较单元相对 `test-evidence/scanner-baseline.txt` 的比较读数；落 `test-evidence/`。
- **SC-006 Source**: 边界与消歧指针解析清单、单一定义扫描输出与逆样本记录；落 `test-evidence/`。
- **SC-007 Source**: 指针解析清单与死指针逆样本的前后运行记录；落 `test-evidence/`。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `shared/definitions/stateful-skill-definitions.md` | FR-001, FR-007, FR-009, FR-010, FR-011, FR-013, SC-001, SC-004 |
| `STR-002` | `STATE-SYNC: 当前技能有状态修改，需要进行同步` | FR-001, FR-008, FR-010, SC-003 |
| `STR-003` | `stateful` | FR-001, FR-007, FR-010, SC-002 |

**Citation convention**: 下游制品以 `[[STR-NNN]]` 引用本表行；契约与测试 MUST 解析到本表，不得复制字面量（测试内钉住字面量属 One Source of Truth 允许的 guard copy）。**引用归属（D-02）**：本表行是规格引用锚点（citation anchor），不是值权威——`STR-002` 的值权威归 owner 页提示节（FR-001(f)；`contracts/notice-carrier.contract.md` C-040），`STR-001`/`STR-003` 的值权威归其定义 owner（路径面 / 属性语义面，owner 页）；解析本表是守卫的 guard copy 机制。

## Clarifications

### Session 2026-12-04（requirements；自裁决，无提问）

- Q: 类别与文档类型如何判定？ → A: `execution` / `-`。主交付物是机器消费的框架规则、frontmatter 属性、提示字面量与守卫；缺陷以契约测试与注释器退出码显现（basis = behavior-oracle），不依赖读者判定。
- Q: 绑定既有 Feature 还是新建 Feature？ → A: 推荐绑定 Feature 013「Skills Command」（reuse-first + 030 先例），注册与指针更新留给 clarify；备用新建读法与改判条件见 A-01。
- Q: 状态内容究竟包含哪些？ → A: 闭集下限三成员（feedback 条目 / 学习到的知识 / 记住的记忆）；`.specify/history/` 不是技能状态落点；框架簿记不构成技能状态（A-03 / A-10 / FR-005）。
- Q: 属性用什么形态？ → A: 单键布尔 `stateful`（[[STR-003]]），缺省即无状态；有状态技能另带紧凑状态声明（闭集成员 + 写入点）；不新增第二属性或分类轴（A-04 / FR-007）。
- Q: 执行末尾提示放在哪里、如何可判定？ → A: 触发 = 有状态 + 本次执行命中已声明的状态写入点；形态 = 唯一字面量 [[STR-002]]，恰好一行；Spec Kit 由既有最终小节链指针承载，standalone 由技能自包含块承载，runtime-mode 互斥；不触发任何自动动作（A-05 / A-06 / FR-008）。
- Q: 哪些流程必须感知本概念？ → A: create-skills / improve-skills / merge-skills / run-skills / 技能模板与脚手架 / 技能形状门（兼容性）/ `/speckit.skills` 命令模板 / 最终小节链；`coaching-skills` 与命令面经核对不入册，理由入 owner 页名册（FR-009）。
- Q: 是否新增 instructions 常驻节？ → A: 否。可达性由命令模板 + 三个创作面 + 模板/清单 + framework-map 承载；扩面须显式上送（A-08）。
- Q: 是否新增机制或扫描器？ → A: 否。属性合规与接线守卫落在既有 `tests/` 层；不改形状门规则、不扩宽扫描器、不新增采集点/评分/网络（A-11 / FR-010 / FR-012）。

### Session 2026-12-04（clarify；自裁决，无提问）

- Q: `Related Feature` 如何裁决？ → A: 绑定 Feature 013「Skills Command」，不新建 Feature。候选核验：013 `Implemented`（兄弟规格 007/008/012/013-portable/017/030 六个迭代均以 `Feature ID: 013` 绑定；057 是 013 行当前 Spec Path 指针但自身绑定 057，不计入）；083 Meta-Skill Governance `Ready for Review`（元技能治理，区别于技能生命周期）；026 Agent Skill Enablement `Implemented`（模板-技能映射，非生命周期）；078 Coaching Skills `Blocked`（单技能）；048 `Relocated`；008 Instructions Command `Completed`（指令协调面）；109/120 为独立能力（评价机制 / 钉住方法论），不承接本概念。绑定义务已履行（Related Feature、013 详情 Related Specifications、索引行 Last Updated）；状态保持 `Implemented` 不回退。
- Q: 四象限「提示可判定」的判定载体是什么（静态守卫无法观测运行期写入）？ → A: 拆分为静态面 + 运行面：静态面由守卫断言载体接线、字面量、runtime-mode 互斥与禁令，并用逆样本；运行面由一次记录在案的执行演练（有状态/无状态夹具 × 命中/未命中剧本）给出四象限结果；不新增传感器（FR-012）。SC-003 / US3 Independent Test / SC-003 Source 已同步改写。
- Q: 「全仓 `SKILL.md` 扫描」的扫描单元是什么？ → A: 技能分发面 = 框架源 `skills/` + 安装镜像 `.specify/skills/`；排除 `.specify/.tmp/`、`.specify/archive/` 与 worktree 副本；镜像一致性由 FR-011 单独承接。FR-010 / SC-002 已按此措辞。
- Q: `stateful:` 空值与重复键如何判？ → A: 键缺席 = 无状态；键出现但取值不属于 `true`/`false`（含空值、重复键、字符串或数字）= 非法，守卫转红。A-04 与 Edge Cases 已收紧。
- Q: 状态声明与提示载体的精确形态是否在本阶段决定？ → A: 否。状态声明的语法单元由 owner 页（[[STR-001]]）拥有并在 plan 落定；提示接线属 plan/contracts，可选路径已被 FR-012 明示为「扩展性使用」——probe registry 的一条 HandlerBinding 行（或既有编译面的指针），不新增 handler 种类、扫描器或 gate 脚本；位置按 A-09「既有 wrap-up 步骤之后」。
- Q: 合并报告「不宣称继承或丢弃状态能力」如何可判定？ → A: 该句是 review 段判读的散文义务；机械守卫覆盖属性与状态声明（US2 Independent Test）。不新增报告字段（零新增机制，FR-012）。
- Q: 词汇表条目与属性默认读法不一致（`缺省=false` vs 键缺席）如何处理？ → A: 词汇表条目修正为指针化含义（不复述闭集与默认值）；默认读法唯一由 A-04 / owner 页拥有。

## Out of Scope

- 状态 SSOT 的统一同步方案（成员枚举以 FR-006 为唯一 owner，本行不复述；裁决 = 本特性不提供统一方案）。
- 新增 FR-012 封闭成员集中的任何成员。
- 合并或下线时的状态数据迁移；源技能遗留状态的自动处置。
- 修改 feedback / memory / history / probe 的既有语义、schema、阈值或红线（只做边界声明与指针）。
- 把 `.specify/history/` 定义为技能状态落点。
- 对下游项目的强制升级或阻断式采用检查；义务随 init/refresh 自然生效。
- 重构 `create-skills` / `improve-skills` / `merge-skills` / `run-skills` 的工作流；本特性只增加判定、登记与指针义务。
- `docs/` 文档站的内容建设（仅做 docs-sync 评估）。