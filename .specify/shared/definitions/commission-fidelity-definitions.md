# Commission Fidelity（委托保真）— Complete Discipline Owner Page（完整纪律 owner 页）

**归属 / Owner**: 本页是 **Commission Fidelity（委托保真）** 完整纪律的单一运行时 owner。它拥有以下五个内容面：① 规范载体（原文保留位置与提示词引用形态）；② 保真台账的字段封闭集（字段成员、取值域、必填条件、落点与排序）；③ 要件四类的成员判据与判别程序；④ 回译程序（四步、行动前时机、两类处置与两跳同规）；⑤ 适用面映射（接触点封闭集与逐行欠/不欠读数）。

本页的框架源是 `shared/definitions/commission-fidelity-definitions.md`；运行时镜像 `.specify/shared/definitions/commission-fidelity-definitions.md` 由 `scripts/python/sync-mirrors.py --only shared` 生成，MUST NOT 手写。其余位置——本规格、原则草案、命令与技能文档——引用这些内容时 MUST 使用路径 + 节锚点，MUST NOT 复述本页的字段表、取值域、判别程序或成员清单正文。本页按名称引用原则，不以编号引用。增长与删除规则：成员集或判据的任何变化须一次 owner 修订，并同批更新守卫模块 `tests/contract/test_commission_fidelity.py`。

## 1. 规范载体（Canonical Carrier）

本节拥有原文保留位置与提示词引用形态的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

**原文保留位置**：委托原文及其原语言 MUST 作为规范工件保留在以下既有位置之一——session 记忆条目（`.specify/session/`）、任务 brief，或 `requirements.md` 的 `Input` 字段；保留位置只承载原文，不改变各载体的既有用途。

**提示词引用形态**（两种，择一）：①内嵌原文块——驱动执行的提示词内嵌原文整段，并为其分配稳定 id，后续步骤按该 id 回指原文；②路径锚点——提示词以路径 + 节锚点引用原文保留处（如 `requirements.md` 的 `Input` 字段）。

**两跳覆盖**：同语摘要与跨语言转译两跳承担同一义务——每一跳的提示词都必须可按上述两种形态之一找回原文；第二跳 MUST NOT 因第一跳已保真而免除找回原文与记台账的义务。

## 2. 台账字段封闭集（Fidelity ledger field closed set）

本节拥有 Fidelity ledger（保真台账）的字段封闭集、取值域、必填条件、落点与排序的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

| 字段 | 语义 | 必填条件 |
|------|------|----------|
| `source_span` | 定位原文片段：原文块内的行号区间或稳定锚点，指认该条目对应的原文位置 | 恒必填 |
| `kind` | 该片段在转述中的处置种类（原样承载 / 术语归一 / 丢弃），取值域见下 | 恒必填 |
| `target_span` | 该片段在转述侧的落点；`kind = dropped` 时承载台账内的具名缺口位 | 恒必填 |
| `disposition` | 丢弃处置：条目被丢弃后对其去向的处置；仅随 `kind = dropped` 出现 | 仅 `kind = dropped` 时必填 |
| `reason` | 术语归一或具名排除的理由文本 | `kind = renamed` 或 `disposition = excluded-with-reason` 时必填 |

- `kind` 取值域（恰三值）：`carried` / `renamed` / `dropped`
- `disposition` 取值域（恰三值）：`deferred` / `excluded-with-reason` / `asked`

**必填条件**：`source_span`、`kind` 与 `target_span` 对所有条目恒必填——`target_span` 在 `kind = dropped` 时承载台账内的具名缺口位（被丢弃的片段仍有落点记录）。`disposition` 仅在 `kind = dropped` 时必填（其余情况 MUST NOT 出现）。`reason` 在 `kind = renamed` 或 `disposition = excluded-with-reason` 时必填。

**完整性谓词**：不满足上述必填条件（缺失必填字段、出现封闭集之外的字段或取值越域）的条目 MUST 被判为不完整台账；判定由一个完整性谓词复算——输入为一个携带封闭字段集与取值域的条目，输出「完整 / 不完整」。判定集 MUST 至少覆盖以下十例分支负例，逐例判为不完整：①`kind = renamed` 而缺 `reason`；②`kind = carried` 却携带 `disposition`；③`kind` 取值越域；④缺 `source_span`；⑤缺 `kind`；⑥`kind = carried` 而缺 `target_span`；⑦`kind = renamed` 而缺 `target_span`；⑧`kind = dropped` 而缺 `target_span`（`target_span` 恒必填的跨类别判别样本——把它误实现为条件必填时本例即失真）；⑨`kind = dropped` 而缺 `disposition`；⑩`kind = dropped`、`disposition = excluded-with-reason` 而缺 `reason`。正例（`source_span` 在场、`kind = dropped`、`target_span` 为具名缺口位、`disposition = excluded-with-reason`、`reason` 在场）判为完整。

**落点**：台账 MUST 落在转述工件自身（thinking 摘要 / 任务 brief / 派发载荷 / 评审记录中的转述发生处），MUST NOT 新建集中台账存储、第二登记系统或第二状态面。既有的 session 记忆条目与任务 brief 只是承载位置：台账随载体共存，保留与回收随载体既有生命周期（MUST NOT 为台账另立保留规则）；载体回收不构成「静默丢弃」——该禁止针对转述时的未记录。载体不因承载而成为字段语义 owner——字段语义 owner 仍是本节。

**排序**：条目 MUST 按 `source_span` 在原文中的出现序排列。

## 3. 要件四类成员与判别程序（Load-bearing classes and discriminator）

本节拥有 Load-bearing classes（要件四类）的成员判据与判别程序的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

**判别程序**：对任一候选语义片段问一句——「删掉它，交付物会不会变？」会变即要件：该片段 MUST 被显式承载或被显式处置；不变则不必进台账。判别程序含两个具体判据：「入口 ≠ 范围」——用户给出的入手处或第一步不构成范围的定义，把入口升为主任务即改写委托；「示例 ≠ 全集」——用户列举的例子不穷尽范围，摘要不得据示例收窄量词。

### 要件 1：范围量词
- 成员：范围与数量表述——「所有 / 全部」「多种 / 若干 / 至少 / 恰好 / 不超过」等量词，以及「可以先从 X 入手」一类入口表述所界定的范围边界。
- 成员判据：片段改变时，交付物覆盖的对象集合或数量界随之改变。
- changes: 「整个项目中有多种基于 terraform 大型项目的设计模式」中的「多种」——删除后摘要收窄为单一模式，交付物覆盖的对象集合变小，交付物改变。
- unchanged: 与范围无关的仓库环境叙述——删除后不改变交付物覆盖的对象集合。

### 要件 2：质量约束
- 成员：对交付物质量或方式的约束表述——「精准 / 严格 / 完整 / 不得」等。
- 成员判据：片段改变时，交付物必须达到的质量标准或写作方式随之改变。
- changes: 「需要将这些设计模式使用精准的语言落入到项目文档中」中的「精准」——删除后文档写作标准降级，交付物改变。
- unchanged: 「文档应力求可读」一类泛化建议——删除后不改变本委托对交付物质量的具体约束。

### 要件 3：受众与受益
- 成员：指认交付物读者或受益者的表述——供谁读、供谁复用、服务哪些下游。
- 成员判据：片段改变时，交付物的读者集合或复用方随之改变。
- changes: 「供后续的项目开发人员和其他项目参考借鉴」——删除后交付物失去读者与复用方，交付物改变。
- unchanged: 仓库的提交历史叙述——删除后不改变交付物的读者或复用方。

### 要件 4：情态与顺序
- 成员：情态词（可以 / 必须 / 应当）与顺序、优先级表述（先做 X、再做 Y），包括入口与范围、示例与全集的关系。
- 成员判据：片段改变时，行动者的权限、义务或行动次序随之改变。
- changes: 「可以先将 remote_state 相关的设计模式梳理作为入口」中的「可以先」——删除后入口被读作范围全集或主任务，行动次序改变，交付物改变。
- unchanged: 与行动无关的时间修饰——删除后不改变行动者的权限、义务与行动次序。

**术语合并禁令**：术语归一 MUST NOT 抹掉用户区分过的两个词；案例事实——「设计模式」与「设计模型」并存，未经确认，二者 MUST NOT 合并；并存时二者 MUST 一并进入台账：归一的那个按 `renamed` 保留用户原词为别名，原样承载的那个按 `carried` 记录。

## 4. 回译程序（Back-Translation Procedure）

本节拥有回译程序（四步、行动前时机、两类处置与两跳同规）的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。

## 5. 适用面映射（Applicability Mapping）

本节拥有接触点封闭集与逐行欠/不欠判据的定义正文；其余位置引用这些内容时 MUST 按路径 + 本节锚点。
