# Requirements Specification: Commission Fidelity（委托保真）

**Requirement Branch**: `123-commission-fidelity`
**Created**: 2026-12-10
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: 框架维护者（撰写与维护 `shared/definitions/commission-fidelity-definitions.md`、`tests/contract/test_commission_fidelity.py` 与后续 `/speckit.constitution` 落位的作者）与下游项目中需要判定「转述是否保真、台账与回译怎么做、哪些转述面欠台账」的 SDD 使用者——读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「委托保真的原则文本是什么、完整纪律由谁拥有、台账字段与要件判别怎么判、回译怎么做、哪些转述面欠台账、如何被测试守卫」时打开本规格，据 FR-001…FR-028 与 SC-001…SC-010 决定 `/speckit.clarify` 与后续阶段是否放行
**Input**: User description: "以如下真实的案例为输入解析一下agent对用户和LLM通信语义的处理导致的语义缺失和曲解: …（用户给出的 `/speckit.docs` 真实案例：agent 把「整个项目中有多种基于terraform大型项目的设计模式,需要将这些设计模式使用精准的语言落入到项目文档中供后续的项目开发人员和其他项目参考借鉴」在两次转译后丢失）… 从上面的真实场景中可以看到: 1) agent会对用户的原始语义进行两次转译,第一次将用户输入进行整理和汇总(同语言),第二次将整理后的同语言翻译为英语; 2) 这两次转换都可能会丢失原本的用户输入中的语义细节,比如用户输入中的"整个项目中有多种基于terraform大型项目的设计模式…"这个语义在转译后就完全丢失了; 需要针对上面的两点设计一个constitution尽可能避免这类问题"
**Input (follow-up, same commission, verbatim)**: User description: "开一条小 SDD 线（如 123-commission-fidelity）——若你希望该原则连同 owner 文档、适用面映射与定向契约测试一起走完整工件链。完成后再使用一个干净上下文的子代理完成 `/speckit.constitution`"

## Related Feature *(mandatory)*

**Feature ID**: 123
**Feature Name**: Commission Fidelity（委托保真）

**Binding basis**（requirements 阶段按派发简报建立；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-06）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `051` 面向用户可理解性纪律(User-Facing Comprehension) | Implemented | 面向用户的**输出**纪律（行话白/黑名单、上下文上下限） | 管输出读者；本特性管**输入**委托在转述中的保真 | 不改绑 |
| `052` 快速失败纪律(Fast Fail) | Implemented | 执行期异常的二值分流与上送 | 对象是异常，不是委托转述 | 不改绑 |
| `113` Surface Interface Classification（表面接口分类） | Ready for Review | 命令与技能的接口朝向分类 | 与转述保真正交 | 不改绑 |
| `122` Super↔Sub Communication Channel（协议优先 + stdio 回退） | Implemented | super↔sub 通道分类、探测与回退 | 派发载荷是本特性的映射接触点之一；通道语义不涉及转述保真 | 不改绑 |
| `109` Prompt Adherence Evaluation（提示遵从度评价） | Ready for Review | 提示遵从度的只读评价（消费既有传感器，零新增存储） | 对象是「提示被遵从的程度」，不是「委托被保真的程度」 | 不改绑 |
| `005` Constitution Command | Completed | 宪法生成/修订命令 | 是线后落位要用的工具，不是原则 owner | 不改绑 |

裁定理由：无候选 Feature 以「委托保真」为范围。本特性需要一个新的语义概念（委托原文的规范锚）、一个**新** owner 文档与一组结构契约测试；它不修订任何既有 owner 页的语义，也不把新纪律挂进任何既有命令的内部流程。注册义务：`.specify/features.md` 的 `123` 行与 `.specify/features/123-commission-fidelity.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

**clarify 复扫（2026-12-10，reuse-first 门）**：对索引候选复扫并语义复核，相邻者 `038`（干预台账，对象是改善纵向验证）、`053`（机器可判定制品命题，本特性契约测试是其命题实例）、`062`（输出人类友好化，XV 邻域）、`073`（记录生命周期，承载位置的生命周期归它）、`074`（控制链统一）、`120`（钉住方法论，披露位置）与 `051` / `052` / `109` / `113` / `122` / `005` 均不以「委托转述保真」为范围；裁定**保留绑定 `123`**（Q/A 见 `## Clarifications`）。

## Overview

frameworks 里的委托传递今天只有一种形态：用户用自然语言说出委托，代理在行动前先把它**转述**一次或多次——thinking 摘要（同语整理）、任务 brief（同语压缩）、派发载荷（可能跨语言翻译）。这条转述链没有任何保真义务：原文不被保留为规范工件，摘要与翻译都是「自由重写」。用户给出的真实案例正是这条链的失效实测——一次 `/speckit.docs` 委托里，「整个项目中有多种基于terraform大型项目的设计模式、需要以精准语言落档、供其他项目参考借鉴、可先从 remote_state 入手」在同语摘要中被收缩为单一模式、入口被升为主任务，跨语言转译又丢掉「精准」与受众；三次丢失都没有可检出的载体，因为原文从未被当成事实来源。

本特性把「原文即准」从一个零散习惯（`requirements.md` 的 `**Input**: User description: "…"` 逐字保留，本仓实测 100 个文件携带该形态）推广为一条原则草案与一份完整纪律，交付四件工件：

- **A. 原则文本（入规格，不直接改宪法）**：Principle XXV「Commission Fidelity（委托保真）」以「待落位原则草案」形态逐字落在本规格（§ 待落位原则草案）；`.specify/constitution.md` 在本线 MUST NOT 被修改，落位由线后一个干净上下文子代理执行 `/speckit.constitution`。
- **B. Owner 文档**：`shared/definitions/commission-fidelity-definitions.md` 拥有完整纪律——规范载体、台账字段封闭集、要件四类成员与判别程序、回译程序、适用面映射；原则与其他位置只按路径引用。
- **C. 适用面映射**：在 owner 文档内声明本仓既有接触点哪个欠台账、哪个不欠；本线**只声明映射，不做接线**（映射 = 声明，接线 = 改动，边界见 A-03）。
- **D. 定向契约测试**：`tests/contract/test_commission_fidelity.py` 把 owner 文档的章节、封闭集、判别样例与指针一致性锁成结构契约。

明确不做：不新增 linter / 评分器 / 登记系统 / 新流程步骤 / 功能性脚本；不修改 run-agent、stage-prompts、各 create-* 命令与 review 命令的内部（映射只声明）；不实现任何自动检测或强制机制。

## 待落位原则草案：XXV. Commission Fidelity（委托保真）

> **状态**：待落位。本节是**本特性规格交付的原则草案文本**，逐字承载派发简报 §2A 的已设计草案（A-02：本线不做措辞精化）。本线 MUST NOT 将其写入 `.specify/constitution.md`；落位（最终编号、`x.y.z.ddd` 版本裁决、模板同步、`shared/` owner 文档的最终确认）由线后一个**干净上下文**子代理执行 `/speckit.constitution`，以本线产物为输入（FR-003、A-08）。
> **指针关系**：草案的完整纪律由 owner 文档 `shared/definitions/commission-fidelity-definitions.md` 拥有；本节按路径引用，MUST NOT 复述该 owner 的字段表与判别程序正文（FR-006）。

### XXV. Commission Fidelity (委托保真)

Every flow that restates a user commission before acting — a thinking summary, a task brief, a dispatch payload, a translated prompt — MUST preserve the commission's semantics across **every** restatement and **every** language hop:

- **原文即准（The original is canonical）**：用户委托的原文与其原语言 MUST 作为规范工件保留在流程记录中；任何摘要、转述、翻译都是它的**投影**，MUST NOT 取代它。驱动执行的提示词 MUST 内嵌原文块或按稳定锚点引用它。仓内既有先例：`requirements.md` 的 `**Input**: User description: "…"` 逐字保留原文——本原则把这一既有做法推广为所有行动前转述的通用义务。
- **保真台账（Fidelity ledger）**：每一次转述 MUST 附一份台账，逐条记录 `carried`（原样承载）/ `renamed`（术语归一，且 MUST 保留用户原词为别名）/ `dropped`（丢弃，附处置：`deferred` / `excluded-with-reason` / `asked`）。无台账的转述是缺陷；**静默丢弃被禁止**，「看起来不重要的修饰」不构成丢弃理由。
- **要件四类（Load-bearing classes）**：**范围量词**（所有/多种/至少/恰好）、**质量约束**（精准/严格/不得）、**受众与受益**（供谁读、供谁复用）、**情态与顺序**（可以/必须；入口 ≠ 范围；示例 ≠ 全集）是承载语义的四类要件。每一件 MUST 被显式承载或被显式处置；判别测试一问即可：**删掉它，交付物会不会变？** 会变即要件。术语归一 MUST NOT 抹掉用户区分过的两个词（如案例中「设计模式」与「设计模型」并存，未经确认不得合并）。
- **回译校验（Back-translation check）**：在据转述行动之前，代理 MUST 从**执行文本**回译重建委托，并与原文逐要件比对；重建不出的片段 MUST 进入台账；改变范围、质量或受众的缺口 MUST 以提问（交互）或具名裁定（无人值守）处置，MUST NOT 静默压缩后继续。
- **两跳同规（Both hops, one discipline）**：同语摘要与跨语言转译是同一义务的两次执行；第二跳 MUST NOT 以「第一跳已保真」为由免除台账与回译；跨语言载荷 MUST 携带原文锚点，使执行层能独立发现漂移。
- **边界与执行形态**：适用于一切**在行动前转述委托**的流程（thinking 摘要、任务 brief、派发载荷、评审记录），交互式与无人值守同规——交互式以提问处置缺口，无人值守以台账处置并在收尾披露。本原则增加一种写作与核对方式，**不新增** linter、评分器、登记系统或流程步骤（Principle IX）；执行是评审加按需的定向契约测试。完整纪律（台账字段封闭集、要件分类的判别程序、回译程序、适用面映射）由 `shared/definitions/commission-fidelity-definitions.md` 拥有，其余位置 MUST 按路径引用、不得复述。

Rationale（案例即证据）：委托「梳理项目中**多种** terraform 设计模式、以**精准语言**落档、**供其他项目参考借鉴**、可**先**从 remote_state 梳理入手」；同语摘要把「多种」收缩为单一模式、把「可以先」的入口升为主任务，跨语言转译再丢掉「精准」与受众，三次丢失均无可检出的载体，因为原文从未被保留为规范工件。当转译可以静默替换原文时，代理会**以更窄的范围正确地做错的事**——每个下游步骤都自洽，只有交付物比委托小。与 XV 互补（XV 管输出读者、本条管输入代理）；与 XXII 互补（XXII 保规则、本条保委托语义）；与 XIV 同向（XIV 给事实一个 owner，本条给委托一个规范锚）。

## 现状锚点（2026-12-10 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **「原文即准」先例存在且广泛**：`grep -rl '\*\*Input\*\*: User description:' .specify/specs/*/requirements.md | wc -l` → **100**。本规格自身的 `**Input**` 字段即该先例的又一实例（FR-001）。
- **新概念，无既有 owner**：`grep -rni 'commission fidelity|委托保真|fidelity ledger|保真台账'` 在 `shared/ skills/ templates/ docs/ .specify/shared/ .specify/skills/ .specify/templates/` 命中 **0**（排除本特性 spec 目录以免自引）；在其他 spec 目录命中 **0**。`shared/definitions/commission-fidelity-definitions.md` **不存在**；`tests/contract/` 存在。
- **映射接触点在位**：`skills/internal/run-agent/SKILL.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`skills/internal/create-plan/SKILL.md`、`skills/internal/create-tasks/SKILL.md`、`skills/internal/create-requirements/SKILL.md`、`skills/internal/review-feature-quality/SKILL.md`、`templates/commands/review.md` 逐一存在。
- **既有机制在位**：`scripts/python/sync-mirrors.py`（镜像同步）与 `scripts/bash/run-tests.sh`（唯一测试入口）存在；`pyproject.toml` 声明 `requires-python = ">=3.8"`。
- 以上读数记录于 `test-evidence/measurements-2026-12-10.txt`（可复算）。

## 边界：与既有原则与特性的关系（继承 / 不改 / 不重复拥有）

- **与 XV（User-Facing Comprehension）**：XV 管**输出**给读者的消息如何可理解；本条管**输入**的委托如何在转述中被保真。二者互补，互不替代；本特性 MUST NOT 复述 XV 的白/黑名单与上下文上下限。**判定方式**：评审检查——本线新增文本（owner 文档与规格）只按路径引用 XV 的 owner，不以其白/黑名单成员枚举或上下文上下限数值作规范性复述。
- **与 XXII（Re-Anchoring）**：XXII 使 agent 在长跑中不丢失**规则与任务锚**；本条使 agent 在转述中不丢失**委托语义**。二者同向；本特性 MUST NOT 建立第二个锚点机制或第二个检查点系统。**判定方式**：变更集结构检查——本线不新增锚点 / 检查点定义文件或机制章节（SC-007 允许集外新增 = 0），owner 文档不定义检查点工件。
- **与 XIV（One Source of Truth）**：XIV 给每一个**事实**一个 owner；本条给**委托**一个规范锚。owner 文档本身 MUST 按 XIV 写作（字段封闭集只出现一次，其余位置按路径引用）。**判定方式**：计数判定——SC-006 的规范性定义正文计数 = 1、FR-019 的成员集定义计数 = 1。
- **与 IX（Framework Scope Discipline）**：本条只增加一种写作与核对方式，MUST NOT 引入 linter / 评分器 / 登记系统 / 新流程步骤；执行形态 = 评审 + 按需的定向契约测试。**判定方式**：变更集判定——SC-007 成立（变更集 ⊆ 允许集，无新脚本），与 FR-024 同判据。
- **与 XI（Dogfooding，两顶帽子）**：owner 文档落**框架源** `shared/definitions/`，经既有 `sync-mirrors.py` 同步到 `.specify/shared/definitions/`；MUST NOT 只手写运行时副本。
- **与 `051` / `052` / `113` / `122` / `109`**：四个既有特性分别拥有输出可理解性、异常分流、接口分类、通道维度与提示遵从度评价；它们都不拥有「委托转述保真」。`122` 的派发载荷是本特性的**映射接触点**（只声明欠/不欠，不改其内部），`109` 的评价对象与「删除后交付物是否改变」的判别可互为参照但互不复用存储。
- **与 `005`（Constitution Command）**：本特性不自行落位原则；`005` 提供的 `/speckit.constitution` 是线后落位通道，落位时以本规格 + owner 文档为输入。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 原则草案与 owner 文档（可判定）(Priority: P1)

一个维护者想读「委托保真」的原则文本与完整纪律：在本规格里读到**待落位原则草案**（六条义务项 + Rationale，逐字），在 `shared/definitions/commission-fidelity-definitions.md` 里读到完整纪律（五节）。两者的关系可判定：原则只引用 owner、不复述 owner 的字段表；owner 只拥有纪律、不取代原则。宪法里此刻**没有**这条原则，且这不是缺陷——落位由线后 `/speckit.constitution` 完成。

**Why this priority**: 这是本特性的承载面：没有原则草案与唯一 owner，台账、回译、映射与测试都无处落脚；没有「不落位」的边界，本线会越过宪法治理链。

**Independent Test**: 断言本规格存在「待落位原则草案」节、含 owner 路径指针且不含字段表（markdown 表行计数 = 0）；断言 owner 文档五节可定位；断言变更集对 `.specify/constitution.md` 的 diff 为空（承载：FR-001、FR-002、FR-003、FR-004、FR-005、FR-006；判据：SC-001、SC-007）。

**Acceptance Scenarios**:

1. **Given** 本规格的 `**Input**` 字段，**When** 逐字比对委托原文（两段引文），**Then** 二者一致，无改写、无摘要（承载：FR-001）。
2. **Given** 本规格的「待落位原则草案」节，**When** 检查其内容，**Then** 六条义务项与 Rationale 齐备、含指向 `shared/definitions/commission-fidelity-definitions.md` 的指针、且不含字段表（承载：FR-002、FR-006；判据：SC-001）。
3. **Given** 本线变更集，**When** 检查 `.specify/constitution.md`，**Then** 该路径不在变更集中，原则以「待落位」状态存在于规格（承载：FR-003；判据：SC-007）。
4. **Given** owner 文档，**When** 定位五节（规范载体 / 台账字段封闭集 / 要件四类成员与判别程序 / 回译程序 / 适用面映射），**Then** 逐节恰一次、可解析（承载：FR-004、FR-005；判据：SC-001）。

---

### User Story 2 - 保真台账与要件四类（可复算）(Priority: P1)

一个执行者要在转述时逐条记录台账：每个原文片段要么原样承载、要么术语归一并保留用户原词为别名、要么丢弃并附处置；同时用「删除后交付物会不会变」的判别问句识别四类要件。字段封闭集、取值域、必填条件与排序规则都能从 owner 文档复算。

**Why this priority**: 台账是「静默丢弃被禁止」的机械承载；要件四类是「哪些片段值得进台账」的判别器。缺了这两件，原则退化为口号。

**Independent Test**: 对 owner 文档 § 台账字段封闭集做结构解析：恰五字段；kind 三值；disposition 仅 dropped 必填且三值；reason 在 renamed 与 excluded-with-reason 必填。再用负例（缺 reason 的 renamed 条目、对 carried 填 disposition）验证判定可复算。对 § 要件四类解析每类的 changes 样例与 unchanged 反例各恰一（承载：FR-007、FR-008、FR-009、FR-010、FR-011、FR-012、FR-013；判据：SC-002、SC-003）。

**Acceptance Scenarios**:

1. **Given** owner 文档 § 台账字段封闭集，**When** 解析字段集与取值域，**Then** 恰五字段且 kind / disposition 取值域与必填条件全部成立（承载：FR-007、FR-008；判据：SC-002）。
2. **Given** 一个缺 `reason` 的 `renamed` 条目或一个对 `carried` 填 `disposition` 的条目，**When** 按 owner 的必填条件判定，**Then** 该条目被判为不完整台账（负例可复算）（承载：FR-008；判据：SC-002）。
3. **Given** owner 文档 § 要件四类，**When** 逐类读取判别样例，**Then** 四类各有且仅有一个「删除后交付物改变」样例与一个「删除后不改变」反例（承载：FR-011、FR-012；判据：SC-003）。
4. **Given** 用户区分过的两个词（「设计模式」/「设计模型」），**When** 做术语归一，**Then** 未经确认不得合并，owner 文档载明该禁止（承载：FR-013）。

---

### User Story 3 - 回译校验（行动前可判定）(Priority: P1)

一个代理在据转述行动**之前**，从执行文本回译重建委托，并逐要件与原文比对：重建不出的片段进台账；改变范围、质量或受众的缺口以提问（交互式）或具名裁定（无人值守）处置。四个步骤与两类处置在 owner 文档成文。

**Why this priority**: 台账在**转述时**记录，回译在**行动前**核对；只有两者合起来，静默压缩才无处藏身。这是原则从「记录」走向「可发现漂移」的关键一步。

**Independent Test**: 对 owner 文档 § 回译程序解析四步（重建 → 逐要件 diff → 按台账 kind 分类 → 处置），断言每步有输入、输出与判定，且两类处置（提问 / 具名裁定）成文；对「第二跳以第一跳已保真为由免除台账」的读法断言被文本明确禁止（承载：FR-014、FR-015、FR-016；判据：SC-004）。

**Acceptance Scenarios**:

1. **Given** owner 文档 § 回译程序，**When** 逐节解析，**Then** 恰四步且每步可定位、每步含输入/输出/判定（承载：FR-014；判据：SC-004）。
2. **Given** 一次跨语言转译（第二跳），**When** 执行回译校验，**Then** 台账与回译不得因「第一跳已保真」被免除；跨语言载荷携带原文锚点（承载：FR-016）。
3. **Given** 回译发现缺口，**When** 处置被选择，**Then** 交互式以提问处置、无人值守以具名裁定并在收尾披露；静默压缩后继续被明确禁止（承载：FR-015）。

---

### User Story 4 - 适用面映射（声明而非接线）(Priority: P2)

一个维护者能查出本仓哪些「行动前转述」的面欠台账、哪些不欠：owner 文档 § 适用面映射声明一个封闭的接触点集合，逐点按路径引用并标注欠/不欠与判据。本线**不改**这些文件——映射是声明，接线是改动，二者边界可判定。

**Why this priority**: 没有映射，原则落不到任何真实接触面；没有「声明 ≠ 改动」的边界，本线会顺手改掉 run-agent 与命令模板，爆炸半径远超简报范围。

**Independent Test**: 对 owner 文档 § 适用面映射解析接触点封闭集，断言至少覆盖简报点名的六个接触点（run-agent 派发载荷、stage-prompts 三段骨架与 brief、create-plan、create-tasks、create-requirements、review 记录），每点标注欠/不欠且附判据，覆盖数 = 声明数；对变更集断言上述接触点文件与 `templates/commands/review.md` 均不在其中（承载：FR-017、FR-018、FR-019；判据：SC-005、SC-007）。

**Acceptance Scenarios**:

1. **Given** owner 文档 § 适用面映射，**When** 读取接触点封闭集，**Then** 六个点名接触点全部在集内，逐点有路径引用、欠/不欠标注与一句判据（承载：FR-017；判据：SC-005）。
2. **Given** 一次实现完成，**When** 检查映射点名的文件，**Then** 它们不在本线变更集中（映射只声明，接线被排除）（承载：FR-018；判据：SC-007）。
3. **Given** 映射成员集，**When** 在全仓检索其定义性正文，**Then** 恰一处 owner（owner 文档 § 适用面映射），其余为路径引用（承载：FR-019）。

---

### User Story 5 - 定向契约测试（结构守卫）(Priority: P2)

框架的测试套件用一组结构契约锁住 owner 文档形态与指针一致性：五节存在、封闭集取值域完全、四类判别样例齐备、回译四步成文、映射覆盖封闭接触点集、原则与 owner 指针一致。测试先红后绿，经唯一入口运行，且不构成新的 linter。

**Why this priority**: 这一原则不引入运行时机制（Principle IX），测试是它唯一的机械守卫；没有测试，owner 文档的形态会随措辞漂移。

**Independent Test**: 在 owner 文档落盘前运行测试并留下红读数（红的原因为文件/节缺失，而非断言错误）；落盘后经 `scripts/bash/run-tests.sh` 运行转绿，失败名相对冻结基线零新增（承载：FR-020、FR-021、FR-022、FR-023；判据：SC-006、SC-009、SC-010）。

**Acceptance Scenarios**:

1. **Given** owner 文档尚未落盘，**When** 运行契约测试，**Then** 测试为红，且红的原因是结构缺失（文件/节不存在），红读数与原因记录在 `test-evidence/`（承载：FR-022；判据：SC-010）。
2. **Given** owner 文档已落盘，**When** 经唯一入口运行契约测试，**Then** 六类断言全绿，失败名相对基线零新增（承载：FR-020、FR-021；判据：SC-009）。
3. **Given** 契约测试的断言集合，**When** 审计其能力，**Then** 它只判文档结构与封闭集，不判运行时行为、不构成 linter/评分器/登记系统（承载：FR-023）。

### Edge Cases

- **原文不可得**：转述发生时找不到可寻的原文（原文未保留、被覆盖或不可引用）→ 视为「重建不出」，缺口进台账并按「提问 / 具名裁定」处置；MUST NOT 凭记忆重建后当作保真（FR-015、FR-010）。
- **原文锚点不可定位**：`source_span` 无法用行号稳定指代（跨语言或摘要后位置改变）→ 以稳定锚点（原文块 id、路径 + 节）定位；仍不可定位时进台账并具名理由（FR-009、FR-010）。
- **入口 ≠ 范围**：用户说「可以先从 X 入手」是**入口**不是范围全集；把入口升为主任务即改写委托（案例实测）→ 台账 `renamed` 或 `dropped` 处置，不得静默升格（FR-011）。
- **示例 ≠ 全集**：用户举例不构成范围穷尽；摘要把「多种」收缩为「一种」是改变范围量词 → 属要件（FR-011、FR-013）。
- **两个近义词并存**：用户同时使用「设计模式」与「设计模型」时，未经确认不得合并为一个术语（FR-013）。
- **第二跳免责读法**：「第一跳已保真」不构成第二跳免除台账与回译的理由（FR-016）。
- **无人值守缺口**：无人值守时缺口只能以具名裁定 + 收尾披露处置；静默压缩继续被禁止（FR-015）。
- **映射后行为不变**：本线声明某接触点「欠台账」后，该文件的实际行为在本线不变；声明不构成改动许可（FR-018）。
- **既有失败基线**：测试套件存在既有失败名时，「全绿」不是合法判据；判据是失败名相对冻结基线零新增（FR-027）。

## Requirements *(mandatory)*

### Functional Requirements

#### 原则草案与 owner 文档（US1）

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载委托原文（两段引文：原始委托与后续入口补充），MUST NOT 改写、摘要或翻译；该字段是本原则所指「`requirements.md` 的 `**Input**: User description: "…"` 逐字保留」先例的又一实例。**可复算判据**：两段引文逐字出现在 `**Input**` / `**Input (follow-up…)**` 行内，且无新增删改。
- **FR-002**: 本规格 MUST 以「待落位原则草案」形态承载 Principle XXV「Commission Fidelity（委托保真）」全文——六条义务项（原文即准 / 保真台账 / 要件四类 / 回译校验 / 两跳同规 / 边界与执行形态）与 Rationale 齐备；草案编号 XXV 为草案编号，最终编号与版本裁决归线后 `/speckit.constitution`（A-08）。
- **FR-003**: 本线 MUST NOT 修改 `.specify/constitution.md`；原则在本线 MUST 保持「待落位」状态，落位由线后一个干净上下文子代理执行 `/speckit.constitution`，以本规格与 owner 文档为输入。**可复算判据**：变更集与该路径的交集为空。
- **FR-004**: 完整纪律 MUST 由 owner 文档 `shared/definitions/commission-fidelity-definitions.md` 单一拥有；该文件 MUST 落在**框架源**，并经既有 `scripts/python/sync-mirrors.py` 同步到 `.specify/shared/definitions/commission-fidelity-definitions.md`（两顶帽子）；MUST NOT 只手写运行时副本。**可复算判据**：两处文件存在且逐字节一致；镜像检查相对编辑前无新增漂移。
- **FR-005**: owner 文档 MUST 至少拥有五节且各节 MUST 声明其所拥有的内容：§ 规范载体、§ 台账字段封闭集、§ 要件四类成员与判别程序、§ 回译程序、§ 适用面映射；其余位置（含本规格、原则草案、命令与技能文档）引用这些内容时 MUST 使用路径 + 节锚点，MUST NOT 复述其字段表或判别程序正文。**可复算判据**：五节标题在 owner 文档内各恰一次且可定位。
- **FR-006**: 原则草案与 owner 文档之间 MUST 只是指针关系：原则草案 MUST 不含任何字段表（markdown 表行计数 = 0），MUST 含指向 owner 文档路径的指针句；owner 文档 MUST NOT 通过转述原则义务清单来取代原则文本。**可复算判据**：上述两项在原则草案节内可机械判定。

#### 保真台账与要件四类（US2）

- **FR-007**: owner 文档 § 台账字段封闭集 MUST 定义**恰五个字段**：`source_span`、`kind`、`target_span`、`disposition`、`reason`，并逐字段给出语义；字段名 MUST 在节内以代码跨度出现、字段集 MUST 可被确定性解析（不越集、不缺项）。**可复算判据**：解析结果的字段集合与上述五字段集合相等。
- **FR-008**: `kind` 的取值域 MUST 恰为 `carried` / `renamed` / `dropped` 三值；`disposition` MUST 仅在 `kind = dropped` 时必填，取值域 MUST 恰为 `deferred` / `excluded-with-reason` / `asked` 三值；`reason` MUST 在 `kind = renamed` 与 `disposition = excluded-with-reason` 时必填；不满足必填条件的条目 MUST 被判为不完整台账。**可复算判据**：负例（缺 reason 的 renamed、对 carried 填 disposition、越域值）逐例被判为不完整，判定结果与预期一致。
- **FR-009**: 台账 MUST 落在**转述工件自身**（thinking 摘要 / 任务 brief / 派发载荷 / 评审记录中的转述发生处），MUST NOT 新建集中台账存储、第二登记系统或第二状态面；既有 session 记忆条目（`.specify/session/`）与任务 brief 载体只是**承载位置**：台账随其载体工件共存——载体是 session 条目时，台账是该条目内容的一部分，保留与回收随载体既有生命周期（MUST NOT 为台账另立保留规则；载体回收不构成「静默丢弃」——该禁止针对转述时的未记录，不针对载体的既有回收）；载体不因承载而成为字段语义的 owner（owner 仍为 § 台账字段封闭集）。条目排序 MUST 按原文顺序（`source_span` 在原文中的出现序）。**可复算判据**：owner 文档载明落点与排序规则；变更集无新增存储根。
- **FR-010**: owner 文档 § 规范载体 MUST 定义原文保留位置（session / task brief / `requirements.md` 的 `Input` 字段）与提示词引用方式（内嵌原文块 + 稳定 id，或路径锚点），并 MUST 覆盖同语摘要与跨语言转译两跳的同一义务。**可复算判据**：节内可定位两种引用形态与两跳覆盖句。
- **FR-011**: owner 文档 § 要件四类 MUST 定义四类要件（范围量词 / 质量约束 / 受众与受益 / 情态与顺序）的成员与成员判据，并 MUST 给出可复算判别程序——**删掉它，交付物会不会变？会变即要件**；判别程序 MUST 包含「入口 ≠ 范围」「示例 ≠ 全集」两个具体判据。**可复算判据**：四类与判别问句在节内成文，两个具体判据可定位。
- **FR-012**: owner 文档 § 要件四类 MUST 为每类各载一个「删除后交付物改变」样例与一个「删除后不改变」反例，样例 MUST 可被确定性解析（每类恰一个 `changes` 样例与一个 `unchanged` 反例）。**可复算判据**：解析结果对每类恰 `changes = 1`、`unchanged = 1`。
- **FR-013**: 术语归一 MUST NOT 抹掉用户区分过的两个词（如案例中「设计模式」与「设计模型」并存，未经确认不得合并）；owner 文档 MUST 载明该禁止。**可复算判据**：禁止句在 owner 文档内可定位。

#### 回译校验（US3）

- **FR-014**: owner 文档 § 回译程序 MUST 定义**恰四步**：重建（从执行文本回译重建委托）→ 逐要件 diff → 按台账 kind 分类 → 处置；每一步 MUST 有输入、输出与判定。**可复算判据**：四步名称与三步要素在节内逐项可定位。
- **FR-015**: 回译 MUST 发生在「据转述行动之前」；重建不出的片段 MUST 进入台账（MUST NOT 静默）；改变范围、质量或受众的缺口 MUST 以提问（交互式）或具名裁定（无人值守）处置，MUST NOT 静默压缩后继续。**可复算判据**：两条禁止与两类处置在节内成文。
- **FR-016**: 交互式与无人值守 MUST 同规，且两跳同规：第二跳 MUST NOT 以「第一跳已保真」为由免除台账与回译；跨语言载荷 MUST 携带原文锚点，使执行层能独立发现漂移。**可复算判据**：两跳同规句与原文锚点义务在 owner 文档内可定位。

#### 适用面映射（US4）

- **FR-017**: owner 文档 § 适用面映射 MUST 声明接触点**封闭集**，至少覆盖：① `skills/internal/run-agent/SKILL.md` 的派发载荷；② `skills/external/sdd-loop-driver/references/stage-prompts.md` 的三段骨架与 brief；③ `skills/internal/create-plan/SKILL.md`、④ `skills/internal/create-tasks/SKILL.md`、⑤ `skills/internal/create-requirements/SKILL.md` 的转述面；⑥ review 记录（`skills/internal/review-feature-quality/SKILL.md` 产出的评审记录，命令面 `templates/commands/review.md`）。每点 MUST 按路径引用并标注「欠台账」或「不欠」并附一句判据。**可复算判据**：接触点集合覆盖上述六项，且每项标注与判据非空。
- **FR-018**: 映射是**声明**不是**改动**：本线 MUST NOT 修改 § 适用面映射点名的任何文件（含 `templates/commands/review.md`）；「接线」（在接触点内实际嵌入台账或回译）MUST NOT 在本线发生。**可复算判据**：变更集与这些路径的交集为空（A-03）。
- **FR-019**: 接触点封闭集的成员集 MUST 恰有一个 owner（owner 文档 § 适用面映射）；其他位置 MUST NOT 重列成员集，只可按路径引用。**可复算判据**：全仓定义性正文计数 = 1（按 § Success Criteria 度量口径的例外集）。

#### 定向契约测试（US5）

- **FR-020**: 本线 MUST 提供定向契约测试 `tests/contract/test_commission_fidelity.py`（或 `plan.md` § Expected Artifact Set 裁定的等价单一路径，A-09）；测试 MUST 经唯一入口 `scripts/bash/run-tests.sh` 运行。**可复算判据**：测试文件存在且能被唯一入口收集运行。
- **FR-021**: 测试 MUST 至少覆盖六类结构断言：① owner 文档五节与字段封闭集存在且可解析；② 台账取值域完全性（kind 三值、disposition 三值 + reason 必填条件与负例）；③ 要件四类各一个 changes 样例与一个 unchanged 反例；④ 回译四步成文；⑤ 适用面映射覆盖声明的接触点封闭集；⑥ 原则草案与 owner 文档的指针一致性（原则含指针、不含字段表）。**可复算判据**：六类断言在测试文件内各自可定位。
- **FR-022**: 测试 MUST 先红后绿：在 owner 文档落盘前运行并留下红读数，红的原因为结构缺失（文件 / 节 / 可解析样例不存在），MUST NOT 是断言自身错误（导入错误、regex 笔误）；红读数与原因记录在 `test-evidence/`。**可复算判据**：红证据存在且原因判读为结构缺失；落盘后转绿。
- **FR-023**: 契约测试 MUST NOT 成为 linter / 评分器 / 登记系统 / 新流程步骤：它只判文档结构与封闭集，MUST NOT 引入运行时检测、自动强制或新的流程步骤。**可复算判据**：测试断言集合不含运行时行为断言；变更集无新脚本。

#### 范围与工程纪律（US1–US5 共同）

- **FR-024**: 本线 MUST NOT 新增 linter / 评分器 / 登记系统 / 新流程步骤 / 功能性脚本；MUST NOT 新建目录（除既有 `shared/definitions/`、`tests/contract/` 内的文件与 spec 目录）。**可复算判据**：变更集的允许集判定成立（SC-007）。
- **FR-025**: 新增文本 MUST 遵守 One Source of Truth：台账字段表与取值域只在 owner 文档出现一次；本规格与原则草案是本特性的**设计来源**（dated design source，与 122 的例外形态同型），测试字面量为宪法 XIV 允许的**测试钉值**（A-04）；其余位置 MUST 按路径引用。**可复算判据**：全仓规范正文计数 = 1（SC-006）。
- **FR-026**: 术语 MUST 按 Grounded Naming 原样沿用：Commission Fidelity（委托保真）、Fidelity ledger（保真台账）、Load-bearing classes（要件四类）；`shared/definitions/` MUST 是落位处。**可复算判据**：三术语在 owner 文档与规格内按上述写法出现。
- **FR-027**: 镜像与测试读数 MUST 以**相对判据**记录：镜像一致性以「相对编辑前实测基线无新增漂移」计；测试以「失败名相对冻结基线零新增」计；MUST NOT 在既有失败存在时以「全绿 / 绝对通过」作判据。**可复算判据**：两处基线读数与比较命令记录在 `test-evidence/`。
- **FR-028**: 收尾 MUST 披露原则的落位状态（待落位）与线后 `/speckit.constitution` 的输入指针（本规格 + owner 文档）；MUST NOT 在本线宣称原则已生效或已落位。**交接契约**：入参 = 本规格 § 待落位原则草案的逐字文本 + owner 文档路径 + A-08 的最终编号与 `x.y.z.ddd` 版本裁决权；落位后由落位运行的 Sync Impact Report 记载来源指针（本规格路径 + owner 文档路径）；owner 文档只按名称「Commission Fidelity（委托保真）」引用原则、不引用编号，故落位后无需回写 owner 文档；本规格作为日期化设计来源（A-04）不回写，草案编号 `XXV` 不构成编号预留，「待落位」标记 MUST NOT 被读作宪法现状断言。**可复算判据**：收尾报告与状态脊载明该披露；交接契约四项（入参 / 回指 / 不回写 / 非编号预留）在收尾报告的披露中逐项可定位。

### 显式排除项（Out of Scope）

- **不改 `.specify/constitution.md`**：宪法落位（编号、`x.y.z.ddd` 版本裁决、模板同步）由线后干净上下文子代理执行 `/speckit.constitution`，以本线产物为输入（FR-003）。
- **不改接线面**：不修改 `skills/internal/run-agent/`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`skills/internal/create-plan|create-tasks|create-requirements/`、`templates/commands/review.md` 与 `skills/internal/review-feature-quality/` 的内部流程；映射只声明（FR-018）。
- **不新增机制**：不新增 linter / 评分器 / 登记系统 / 新流程步骤 / 功能性脚本；不实现任何自动检测或强制机制（FR-024）。
- **不精化原则措辞**：本线逐字保留草案（A-02）；措辞精化与最终编号推迟到线后 `/speckit.constitution`。
- **不跑测试的定义外扩展**：本阶段为文档型阶段，测试预算记 `not-run-docs-only`（A-07）。

### Key Entities *(include if requirement involves data)*

- **Original Commission（委托原文）**: 用户以自然语言给出的原始委托及其原语言；本特性的规范锚，投影（摘要/转述/翻译）不得取代它。
- **Restatement（转述）**: 行动前对委托的再表达——thinking 摘要、任务 brief、派发载荷、评审记录；每一次转述都欠一份台账。
- **Ledger Entry（台账条目）**: 一次转述中一个原文片段的处置记录；字段封闭集由 owner 文档 § 台账字段封闭集拥有（本条不复述字段表）。
- **Load-bearing Element（要件）**: 删除后会使交付物改变的四类语义片段（范围量词 / 质量约束 / 受众与受益 / 情态与顺序）。
- **Back-translation（回译）**: 从执行文本重建委托并与原文逐要件比对的校验动作；含四步与两类处置。
- **Restatement Surface（转述接触面）**: 会发生「行动前转述」的流程位置；其封闭集与欠/不欠标注由 owner 文档 § 适用面映射拥有。
- **Owner Document（owner 文档）**: `shared/definitions/commission-fidelity-definitions.md`，完整纪律的单一 owner；框架源 + 运行时镜像两处。
- **Principle Draft（待落位原则草案）**: 本规格承载的 Principle XXV 草案文本；线后由 `/speckit.constitution` 落位。

### Assumptions（对输入中开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文的范围**：派发简报 §1 的两段引文（原始委托 + 后续入口补充）视为**同一委托**的记录，两段都逐字进入 `**Input**` 字段（FR-001）。
- **A-02 原则草案不精化**：简报允许需求阶段精化措辞，但派发要求逐字保留草案；本线取更严者——草案逐字保留，任何措辞精化推迟到线后 `/speckit.constitution`（FR-002、FR-028）。
- **A-03 「映射 = 声明」与「接线 = 改动」的边界（需求阶段裁定）**：**映射** = owner 文档点名接触点、逐点标注欠/不欠与判据，并对每个接触点给出引用路径；它是**声明**，不触碰被点名文件。**接线** = 在接触点文件内实际嵌入台账/回译义务（改提示词骨架、改命令流程、加自动检测）；它是**改动**，明确排除在本线之外，属后续特性。判据：本线变更集与被点名文件的交集为空（FR-018、SC-007）。**clarify 复核（2026-12-10）**：「欠台账」标注是映射时刻的**现状读数**，不构成对接触点的待办、改动指令或义务施加；映射行只含路径引用、欠/不欠标注与一句判据（可附「接线属后续特性」的范围注记，MUST NOT 携带对该文件的修改指令）；判定 = SC-007 变更集交集为空 + SC-005 映射行可解析。
- **A-04 One Source of Truth 的层级（裁定）**：运行时规范 owner = owner 文档（字段表与判别程序正文只在此出现一次）；本规格的 FR 与原则草案 = 本特性的**设计来源**（dated design source，MUST NOT 被读作运行时 owner；与 122 § 度量口径的例外 (iv) 同型）；契约测试中的字面量 = 宪法 XIV 允许的**测试钉值**；其余位置一律按路径引用（FR-025、SC-006）。
- **A-05 接触点封闭集的下限**：brief 点名的六个接触点是**下限**；plan/implement 可增补接触点，但增补 MUST 回到 owner 文档更新声明集，且 MUST NOT 删减六项。
- **A-06 特性绑定**：requirements 阶段按派发简报建立 Feature 123（索引行 + 详情文件，读数 `Draft`）；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫候选并裁定保留或改绑（§ Related Feature）。
- **A-07 本阶段为文档型阶段**：不跑测试；测试预算记 `not-run-docs-only`（派发 TEST BUDGET 块）。
- **A-08 原则编号**：`XXV` 是草案编号；最终编号、`x.y.z.ddd` 版本裁决与模板同步归线后 `/speckit.constitution`。
- **A-09 契约测试路径**：默认 `tests/contract/test_commission_fidelity.py`（简报 D 节）；若 plan 裁定等价路径，MUST 是**单一具名路径**并写入 `plan.md` § Expected Artifact Set；SC-007 的允许集按该声明读取。
- **A-10 「review 记录」接触点的路径引用**：主路径取 `skills/internal/review-feature-quality/SKILL.md`（评审记录的规则来源），命令面 `templates/commands/review.md` 同属该接触点的路径引用；映射行 MUST 同时点名两者。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 标准库与 `pytest` 运行器（定向契约测试的收集与执行） | signed-contract | CPython / pytest 上游；本仓既有入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增测试经唯一入口运行，失败名相对冻结基线零新增（SC-009） | FR-020, FR-027 | EP-006 |
| RS-002 | 既有镜像同步机制（框架源 → `.specify` 运行时副本） | signed-contract | 本仓既有脚本（本特性只消费，零改动） | 既有脚本在位（2026-12-10 实测）；本特性零改动 | `scripts/python/sync-mirrors.py` | owner 文档两处逐字节一致，镜像检查相对编辑前无新增漂移（SC-008） | FR-004, FR-027 | EP-004 |
| RS-003 | owner 文档 `shared/definitions/commission-fidelity-definitions.md` 及其五节内容 | in-scope | 本特性 | 不适用（仓内文档交付） | — | 五节可定位、字段封闭集与判别样例可解析、映射覆盖声明接触点（SC-001…SC-006） | FR-004, FR-005, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-019 | EP-002, EP-003 |
| RS-004 | 定向契约测试 `tests/contract/test_commission_fidelity.py`（或 plan 声明的等价单一路径） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 测试先红后绿、经唯一入口全绿且零新增失败名（SC-009、SC-010） | FR-020, FR-021, FR-022, FR-023 | EP-005, EP-006 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`Input` 字段的逐字文本义务）、FR-002（原则草案文本义务）、FR-003（不修改宪法的范围义务）、FR-006（原则草案与 owner 的指针义务）、FR-018（映射不接线的范围禁令）、FR-024（零新增机制的纪律）、FR-025（One Source of Truth 写作纪律）、FR-026（术语命名纪律）、FR-028（落位状态披露义务）均不消费任何运行时能力；它们的验收分别由 SC-001、SC-006、SC-007 与阶段收尾记录承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本仓已有「`requirements.md` 的 `Input` 字段逐字保留原文」的先例且广泛存在，本原则的推广有仓内事实基础 | 本规格 § 现状锚点（2026-12-10 实测：100 个文件携带该形态；记录于 `test-evidence/measurements-2026-12-10.txt`） | verified | — |
| EP-002 | 「委托保真」在本仓无既有 owner 或第二份定义，新 owner 文档是新增概念而非既有能力的改写 | 本规格 § 现状锚点（检索命中 0，2026-12-10） | verified | — |
| EP-003 | 映射声明点名的六个接触点路径全部在位，映射可仅以路径引用成立（不需要改文件） | 本规格 § 现状锚点（逐路径 `present`，2026-12-10） | verified | — |
| EP-004 | 既有 `scripts/python/sync-mirrors.py` 能把 `shared/definitions/` 下的新 owner 文档同步到 `.specify/shared/definitions/`（镜像映射覆盖该目录） | 待 plan 阶段实测：对既有 `shared/definitions/*.md` 的镜像对与 `--check` 读数取证 | unverified | — |
| EP-005 | 契约测试可在 owner 文档落盘后确定性解析其五节、字段封闭集与判别样例（文档形态可由测试与 owner 文档共同固定） | 待 plan 阶段在 owner 文档形态样例上实测解析器 | unverified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/test_commission_fidelity.py`，且既有失败名可冻结为名字级基线 | 待 plan 阶段实测收集与基线冻结 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § 边界 列出的 `051` / `052` / `113` / `122` / `109` / `005`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

**度量口径（本段是 SC-001 / SC-006 / SC-007 / SC-008 / SC-009 的计数单位、扫描范围、基线 referent、判别规则与例外集的唯一 owner 句）**

- **基线 referent（`BASELINE`）**：本规格 `requirements.md` 首次落盘提交的**第一父提交**——以 `git log --format=%H --diff-filter=A -- <本规格路径>` 取首次加入提交，其第一父提交即 `BASELINE`；被判定提交（`HEAD`）是被测量的那一棵树。比较区间一律 `BASELINE..HEAD`，MUST NOT 用裸 `git diff` 作比较。
- **变更集（change set）**：`git diff --name-only BASELINE..HEAD` 与 `git ls-files --others --exclude-standard` 的**并集**（未跟踪文件计入）；计数单位是**文件路径**，一个路径计 1。
- **全仓扫描范围（repo scan）**：仓库根起 `git ls-files` 的全量跟踪文件，排除 `.specify/.gitignore` 声明的运行时忽略集（按该文件指向，不另列成员）。
- **「台账字段封闭集的规范性定义正文」判别规则与允许例外集（SC-006）**：一段文本构成该正文，当且仅当**同时**满足：(a) 位于 repo scan 范围内；(b) 以规范语气（MUST / MUST NOT / 封闭 / 恰有 / 定义）**自行给出**台账字段的成员枚举（≥3 个字段名）或为各字段分配取值域/必填语义；(c) 未把成员集的唯一来源让渡给 owner 文档路径。**允许例外集（命中亦计 0）**：(i) 机器再生成的副本——由 `scripts/python/sync-mirrors.py` 从已提交框架源逐字节生成且与源一致的文件；(ii) 测试字面量——`tests/` 下测试中的固定期望值（宪法 XIV 的唯一允许钉值形态）；(iii) 带日期的记录——`.specify/history/`、`.specify/session/`、各特性的 `test-evidence/` 与历史阶段记录；(iv) 本特性自身的规格与设计制品——`.specify/specs/123-commission-fidelity/` 下的 requirements / plan / tasks / contracts / checklists，它们是设计来源，MUST NOT 被读作运行时 owner。
- **允许差异集（SC-007）**：本特性允许改动的路径集合 = ① `.specify/specs/123-commission-fidelity/` 子树；② `.specify/features/123-commission-fidelity.md`；③ `.specify/features.md`；④ `shared/definitions/commission-fidelity-definitions.md`；⑤ `.specify/shared/definitions/commission-fidelity-definitions.md`；⑥ `tests/contract/test_commission_fidelity.py`（或 A-09 的 plan 声明路径）。`BASELINE` 中已存在且不在①–⑥内的路径 MUST 在 `HEAD` 与本判定时保持不变；`BASELINE..HEAD` 新增且不在①–⑥内的路径计数 MUST 为 0。集合内产物 MUST 通过结构不变量：⑤与④逐字节一致；⑥是 pytest 模块（不要求脚本接口契约）；①③外的 Markdown 不引入新的可执行脚本。
- **冻结基线（SC-008 / SC-009）**：镜像基线与测试失败名基线 MUST 在编辑前一次性采集并记录于 `test-evidence/`；比较用集合差（镜像：失败对集合；测试：排序后的失败 nodeid 列表），MUST NOT 以条数相等代替名称级比较。

- **SC-001**: 原则草案与 owner 文档双落地且指针唯一：本规格存在「待落位原则草案」节，含指向 `shared/definitions/commission-fidelity-definitions.md` 的指针句且不含任何字段表（该节内 markdown 表行计数 = 0）；owner 文档在框架源与运行时镜像两处存在，五节（规范载体 / 台账字段封闭集 / 要件四类成员与判别程序 / 回译程序 / 适用面映射）标题逐节恰一次、可定位；两处 owner 文件逐字节一致（承载：FR-002、FR-004、FR-005、FR-006；判据：三项成立且可经定向契约测试复算；证据指针：契约测试输出、镜像检查读数） **Path**: final
- **SC-002**: 台账字段封闭集完备且判定可复算：owner 文档 § 台账字段封闭集解析出的字段集合恰为五字段（`source_span` / `kind` / `target_span` / `disposition` / `reason`），`kind` 取值域恰三值，`disposition` 仅在 `kind = dropped` 必填且恰三值，`reason` 在 `renamed` 与 `excluded-with-reason` 必填；负例（缺 reason 的 renamed、对 carried 填 disposition、越域值）逐例被判为不完整且判定结果与预期一致（承载：FR-007、FR-008；判据：正例解析成立 + 负例判定全部一致；证据指针：契约测试输出与负例列表） **Path**: final
- **SC-003**: 要件四类判别可复算：owner 文档 § 要件四类成文四类成员判据与「删掉它，交付物会不会变」判别问句，并为每类各载恰一个 `changes` 样例与恰一个 `unchanged` 反例；解析结果对每类恰 `changes = 1`、`unchanged = 1`（承载：FR-011、FR-012；判据：四类齐备 + 每类计数恰 1/1；证据指针：契约测试输出） **Path**: final
- **SC-004**: 回译程序四步成文且处置两类齐备：owner 文档 § 回译程序含恰四步（重建 → 逐要件 diff → 按台账 kind 分类 → 处置），每步含输入、输出与判定；两类处置（交互式提问 / 无人值守具名裁定）与两条禁止（静默压缩、第二跳免责）成文且可定位（承载：FR-014、FR-015、FR-016；判据：四步 × 三要素齐备 + 两类处置齐备；证据指针：契约测试输出） **Path**: final
- **SC-005**: 适用面映射覆盖声明的接触点封闭集：owner 文档 § 适用面映射声明一个封闭接触点集，至少含六个点名接触点（run-agent 派发载荷 / stage-prompts 三段骨架与 brief / create-plan / create-tasks / create-requirements / review 记录）；每点有路径引用、欠/不欠标注与一句判据；覆盖数 = 声明数（无遗漏、无幽灵项）（承载：FR-017、FR-019；判据：六项齐备 + 逐项标注非空 + 覆盖等式成立；证据指针：契约测试输出与映射表解析读数） **Path**: final
- **SC-006**: 台账字段封闭集只有一个运行时 owner：按度量口径的「规范性定义正文」规则（含允许例外集）检索 repo scan，计入的文件计数 = 1（owner 文档），其余出现位置均为路径引用或例外集成员（承载：FR-025；判据：计数 = 1；证据指针：检索命令、其输出与逐命中归类记录） **Path**: supporting
- **SC-007**: 范围闭合：按度量口径的变更集定义，变更集 ⊆ 允许差异集（①–⑥ 的并集），且集合内产物通过所述结构不变量（⑧与④逐字节一致、⑥为 pytest 模块、其余 Markdown 不引入可执行脚本）；由此 `.specify/constitution.md`、映射点名的接触点文件、`shared/` 下除 ④ 外的路径、`scripts/`、`src/`、`templates/`、`docs/`、`agents/` 与任何新增功能性脚本均不在变更集中（承载：FR-003、FR-018、FR-024；判据：变更集与允许集之差 = 空 + 结构不变量逐项成立；证据指针：变更集清单与逐文件归类记录） **Path**: supporting
- **SC-008**: 镜像一致性（相对判据）：`python3 scripts/python/sync-mirrors.py --check` 在 `HEAD` 的失败对集合与编辑前实测并记录的基线失败对集合逐对相同（无新增漂移）；④与⑤逐字节一致（承载：FR-004、FR-027；判据：失败对集合差为空 + 两文件一致；证据指针：编辑前后两次 `--check` 输出） **Path**: supporting
- **SC-009**: 定向契约测试经唯一入口全绿且零新增失败名：`scripts/bash/run-tests.sh` 以 `tests/contract/test_commission_fidelity.py` 为选择运行，测试全绿；与冻结的名字级基线相比 `new_failures = []`（承载：FR-020、FR-021、FR-027；判据：全绿 + 名字级集合差为空；证据指针：运行命令、完整输出与 `comm -13` 比较读数） **Path**: supporting
- **SC-010**: 红先行取证：契约测试在 owner 文档落盘前运行并留下红读数，红的原因为结构缺失（文件 / 节 / 可解析样例不存在），落盘后转绿；红读数、落盘前树状态与原因判读记录在 `test-evidence/`（承载：FR-022；判据：红证据存在 + 原因判读为结构缺失 + 前后读数齐备；证据指针：`test-evidence/red-first-*.txt`） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 契约测试输出（五节定位、指针句、表行计数）与 `sync-mirrors.py --check` 读数，实现后一次性采集。
- **SC-002 Source**: 契约测试对 owner 文档 § 台账字段封闭集的解析输出与负例判定表。
- **SC-003 Source**: 契约测试对 § 要件四类样例的解析输出（逐类 changes/unchanged 计数）。
- **SC-004 Source**: 契约测试对 § 回译程序的四步与处置解析输出。
- **SC-005 Source**: 契约测试对 § 适用面映射接触点封闭集的解析输出与覆盖等式。
- **SC-006 Source**: 按度量口径的规范性定义正文检索命令、其输出与逐命中归类记录。
- **SC-007 Source**: `git diff --name-only BASELINE..HEAD` 与未跟踪文件清单、逐文件归类记录。
- **SC-008 Source**: 编辑前 / 后的 `sync-mirrors.py --check` 输出（失败对集合）与两文件逐字节比较读数。
- **SC-009 Source**: `scripts/bash/run-tests.sh` 运行命令、完整输出、冻结基线文件与 `comm -13` 比较读数。
- **SC-010 Source**: 落盘前的测试红读数、当时的树状态（`git status` / `git ls-files` 中的 owner 文档缺失）与原因判读。

## Clarifications

### Session 2026-12-10（无人值守 requirements 阶段，自行裁决并记录）

- Q: 委托原文如何进入 `**Input**` 字段？ → A: 简报 §1 的两段引文（原始委托 + 后续入口补充）视为同一委托，两段都逐字进入（A-01、FR-001）。
- Q: 原则草案是否在需求阶段精化措辞？ → A: 不精化；派发要求逐字保留，本线取更严者（A-02、FR-002）；精化与最终编号推迟到线后 `/speckit.constitution`。
- Q: 「映射 = 声明」与「接线 = 改动」的边界在哪里？ → A: 映射是 owner 文档中的声明（逐点欠/不欠 + 判据 + 路径引用），不触碰被点名文件；接线是接触点文件内的实际嵌入与执行，排除在本线之外（A-03、FR-018）。
- Q: One Source of Truth 如何容纳「原则草案内联值名」与「owner 字段表」并存？ → A: 运行时规范 owner = owner 文档；本规格与原则草案 = 设计来源（dated design source）；测试字面量 = 宪法 XIV 允许的测试钉值；其余位置按路径引用（A-04、FR-025）。
- Q: 特性绑定如何处理？ → A: 按派发简报建立 Feature 123（索引行 + 详情文件，读数 `Draft`）；`/speckit.clarify` 若运行 MUST 按 reuse-first 复扫（A-06）。
- Q: 契约测试落在哪条路径？ → A: 默认 `tests/contract/test_commission_fidelity.py`；plan 若裁定等价路径，MUST 是单一具名路径并写入 `Expected Artifact Set`（A-09）。
- Q: 本阶段是否跑测试？ → A: 否。本阶段为文档型阶段，测试预算记 `not-run-docs-only`（A-07）。

### Session 2026-12-10（clarify，无人值守自裁决）

- Q: 「映射=声明」与「接线=改动」的边界如何补上可判定判据？ → A: 声明 = 路径引用 + 欠/不欠现状读数 + 一句判据，不构成对接触点的待办、改动指令或义务施加；判定 = SC-007 变更集交集为空 + SC-005 映射行可解析（A-03 复核；已知成本：欠台账缺口在本线保持存在，接线归后续特性）。
- Q: 台账落点（转述工件自身）与既有 session/brief 载体是什么关系？ → A: 载体从属——台账随转述载体共存，载体为 session 条目时保留与回收随其既有生命周期，不另立保留规则；不新建存储根、集中台账文件、索引或第二状态面；载体不是字段语义 owner（FR-009 补句）；载体回收不构成「静默丢弃」。
- Q: 与 XV / XXII / XIV / IX 的边界句是否可判定、如何判定？ → A: 四条边界句各补「判定方式」：XV = 评审（不以规范语气复述其枚举）；XXII = 变更集结构（无新增锚点 / 检查点定义文件，owner 不定义检查点工件）；XIV = SC-006 / FR-019 计数 = 1；IX = SC-007 允许集 + FR-024；不新增断言类，FR-021 保持六类。
- Q: 原则草案「待落位」形态与线后 `/speckit.constitution` 的交接契约是什么？ → A: 入参 = 草案逐字文本 + owner 文档路径 + A-08 编号 / 版本裁决权；落位后 Sync Impact Report 记载来源指针；owner 按名称引用原则、不引用编号，落位后无需回写；本规格作为日期化设计来源不回写；XXV 非编号预留（FR-028 补契约）。
- Q: Feature 绑定 reuse-first 复扫的裁定？ → A: 保留绑定 123——复扫候选（含相邻 038 / 053 / 062 / 073 / 074 / 120 与既有 051 / 052 / 109 / 113 / 122 / 005）无一拥有「委托转述保真」；features.md 123 行 Last Updated 记录复扫结果。
