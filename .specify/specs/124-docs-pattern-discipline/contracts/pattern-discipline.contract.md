# Contract: R1 内容纪律（pattern-discipline）

**Feature**: 124-docs-pattern-discipline → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**FR 覆盖**: FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011
**载体**: `docs/concepts/documentation-model.md` § R1（运行时唯一 owner；本契约是设计来源，不构成第二 owner）

本契约规定 R1 的可判定解读在 owner 节的落位形态：允许/禁止的内容单元、两问判别、[[STR-001]] 指针行文法、封闭四例边界与主体集。它不规定 R2（归 `navigation-index.contract.md`）。

## 条款

- **C-03** (pattern vs concrete fact): `docs/` 文档空间中的文档 MUST 承载抽象设计模式（问题、方案形态、适用条件、权衡、边界、何时不用）、概念与导航；可被代码或机器工件权威记录的具体事实（枚举清单、计数、阈值、字段/配置字面量、版本号、文件清单、schema 细节）在已有 owner 时 MUST NOT 在文档中复制一份，MUST 按路径/锚点指针引用。可复算判据：按 C-04 输出三态，模式段落判允许、复制具体事实判违规。(FR-003)
- **C-04** (two questions, three states): 「具体信息」的判别 MUST 可复算，判别语义的**唯一表体 = `requirements.md` § FR-004 的三态判定表**（S1 / S2 / S3；本契约与任务只引用表体、不另立分支；冲突时以 FR-004 为准）。两问的结构：**1. Owner question**（按 OSOT 次序，取值是否存在唯一可指认 owner；三值：找到 / 不存在 / 无法判定；带日期的记录不是 owner）与 **2. Drift question**（仅在 owner 找到时求值）。三态归属（从表体派生，供评审核对；守卫面 5 只解析两问地标、不读取表体）：owner 找到 → 问 2 = 是 → 具体事实（指针引用或携带 [[STR-001]] 的派生投影）；问 2 = 否 → 非具体事实（允许）；owner 不存在 → MUST NOT 入文（S2）；owner 无法判定 → MUST NOT 入文（S3，保守，交评审裁定）。两个独立复核者按同一表 MUST 得出同一判定；不一致按 S3 处置。owner 选择次序归 `.specify/shared/guidelines/one-source-of-truth.md`（按指针，本契约不复述）。适用范围与单元粒度归 FR-004（本契约不复述）。owner 页的 R1 节 MUST 以逐字标题行 `## R1 Content Discipline` 开头、以逐字行 `1. **Owner question**` 与 `2. **Drift question**` 承载两问，并以逐字句 `An unowned concrete fact MUST NOT enter the documentation space.` 承载「无 owner 不入文」，并 MUST 以三行判定表（S1 / S2 / S3 各一行，表体按 FR-004）成文判别结果——前三个字面量是守卫面 5 的解析地标（测试钉值）；判定表的存在与三态归属由评审维度核对。(FR-004)
- **C-05** (closed reference forms): 引用形态 MUST 封闭：**允许**——路径、标识符、命令名、指向 owner 的链接句、带 [[STR-001]] 指针的派生投影表；**禁止**——会被漂移的列表/值/计数/枚举正文（不附带可解析指针的复制形态）。(FR-005)
  - **C-05.1** (Source line grammar — closed for line-level parsing): [[STR-001]] 指针行 MUST 为独立一行（允许 `>` 引用前缀），行首为字面量 `Source:`（区分大小写），标记后为单个空格接**恰一个**反引号包裹的**仓库根相对路径** token（可选 `#<anchor>` 片段）。**路径形 token 计数**：行内反引号 token 中形如仓库根相对路径（含可选锚点）者 MUST 恰为 1；自由说明 MAY 含反引号包裹的标识符/命令名，MUST NOT 含第二个路径形 token；两个及以上 → 违规（多 owner → 多行 `Source:`）。**目标**：路径 MUST 解析为仓库内存在的**文件**（目录路径 → 违规）。**fenced code block 内的同形行不参与行级判定**（文法示例与反例示范 MUST 围栏化；围栏外的 `Source:` 行即受检指针行）。**投影完备性**：派生投影的每个 owner MUST 被至少一行 `Source:` 点名（缺任一 owner 行 → 违规）。**表格列不是允许形态**；指针是投影的相邻行，不是单元格。(FR-005)
  - **C-05.2** (placement): 指针 MUST 与派生投影紧邻——表格用表正前或正后一行（两者之间无空行）；段落/枚举用同段末尾。(FR-005)
  - **C-05.3** (parse duty): `Source:` 的路径 MUST 按仓库根解析存在；锚点若给出 SHOULD 指向稳定标题（锚点完整性不宣称机械保证，评审维度，A-07 的 plan 裁定）；`Source:` 路径解析失败由 R1 机械守卫判红，markdown 链接断链仍由 reconcile 的 broken-link 承担——两者同属指针缺陷类，不引入第二套修复机制。**投影新鲜度**（值随 owner 漂移而过期）不在本线机械保证范围（评审与 reconcile 承担）。(FR-005)
- **C-06** (closed boundary set of four): owner 正文 MUST 以**封闭四元组**成文 R1 的边界，成员恰四项、逐项可判定、MUST NOT 增删：① owner 文档本身不受约束；② 带日期的记录不受约束；③ 测试字面量 pin 不受约束；④ 约束对象是 `docs/` 文档空间（以及 `/speckit.docs` 与 create-docs/improve-docs 的产出）。owner 节的边界列表 MUST 以四条可解析条目承载，行首逐字为 `- **B1 — Owner documents**:` / `- **B2 — Dated records**:` / `- **B3 — Test literal pins**:` / `- **B4 — Subject set**:`；守卫解析计数恰为四（恰四条 `B1`…`B4` 前缀的条目）。(FR-007)
- **C-07** (boundary ①: owner documents): `shared/definitions/` 等 owner 文档本身不受 R1 约束（它们就是 owner）；R1 主体集 MUST 排除 owner 文档路径。(FR-008)
- **C-08** (boundary ②: dated records): 带日期的记录（evidence、verification、review、history——如各特性 `test-evidence/`、`.specify/history/`、`.specify/session/`、`.specify/feedback/`）是 OSOT 合法重复，不受 R1 约束；R1 主体集 MUST 排除它们。该豁免继承 OSOT 第三类合法重复的限定：记录被**援引为现行权威**（current reality）时，所载事实按真实 owner 判定，记录本身不是 owner；`docs/decisions/` 的 ADR 是带日期的记录，被现行援引时同此判定。owner 页 B2 条目 MUST 含该限定句（analyze 修复，2026-12-11）。(FR-009)
- **C-09** (boundary ③: test literal pins): `tests/` 下的固定期望值是 OSOT 合法重复，不受 R1 约束。(FR-010)
- **C-10** (boundary ④: subject set): R1 的约束对象 MUST 恰为 `docs/` 文档空间以及 `/speckit.docs` 与 create-docs/improve-docs 的产出；四元组第 ④ 项 MUST 以正面的主体集定义成文；守卫主体集 ⊆ 该集合，非文档空间路径（`shared/`、`.specify/`、`tests/` 等）不在主体集。(FR-011)
- **C-11** (mechanical guard direction): R1 MUST 至少有一个可机械检查的守卫方向；最终载体为 `tests/contract/test_docs_pattern_discipline.py` 的定向契约测试（FR-006 的载体裁定），既有 duplicate 面（`--owner-path`）保留为可选的补充消费、不单独承担判红义务。(FR-006)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-03 / C-04 | FR-003 / FR-004 | `test_docs_pattern_discipline.py` 的三态夹具（V-01…V-03）与 owner 地标（两问） |
| C-05…C-05.3 | FR-005 | 指针行解析夹具（真实例绿 / 两路径字面红 / 目录路径红 / 路径不可解析红 / 围栏内示例不计）；owner 节的文法陈述（示例与反例示范围栏化） |
| C-06…C-10 | FR-007…FR-011 | owner 节恰四条边界条目（B1…B4）解析；主体集句定位 |
| C-11 | FR-006 | 守卫模块在位并经 `scripts/bash/run-tests.sh` 运行 |

## 守卫义务

- 守卫解析 owner 页 R1 节的结构地标：两问条目、`B1`…`B4` 四条边界、无 owner 不入文句；条目不恰四或某项缺失 → 红。三行判定表（S1 / S2 / S3）的存在与三态归属由评审维度核对（表体语义归 requirements FR-004）。
- 指针面守卫（FR-020 (iv)）：`Source:` 行文法由行级解析判定（C-05.1 的封闭文法：标记 + 恰一个路径形 token + 可选锚点 + 文件解析），**fenced code block 内的同形行不计**；夹具反例（缺失指针 / 两路径字面 / 目录路径 / 路径不可解析）判红；变更集文档（本线为 `docs/concepts/documentation-model.md`）中**围栏外的** `Source:` 行全部可解析。
- 边界 ①②③ 为豁免类，守卫 MUST NOT 把它们纳入主体集扫描；owner 文档的正文值不受复制面判定（边界 ①），但其 R1 节内**围栏外**的 `Source:` 行仍属 face-4 受检指针行——文法示例与反例示范 MUST 置于 fenced code block，围栏行不计（analyze 修复：以「围栏外指针行受检、围栏内示例豁免」取代「owner 文档不做判红」的总豁免句）。
