# Contract: 原则草案与 owner 文档（principle-and-owner）

**Feature**: 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-004, FR-005, FR-006
**载体**: `.specify/specs/123-commission-fidelity/requirements.md` § 待落位原则草案 + `shared/definitions/commission-fidelity-definitions.md`（框架源；镜像 `.specify/shared/definitions/commission-fidelity-definitions.md` 经 `scripts/python/sync-mirrors.py` 投影派生）。

本契约规定原则草案在规格内的形态、owner 文档的唯一性与章节骨架、以及两者之间的指针关系。它不规定台账字段与判别程序的内容（归 `ledger-and-classes.contract.md`）、不规定映射成员（归 `mapping.contract.md`）。

## 条款

- **C-01** (spec Input verbatim): 本规格的 `**Input**` 与 `**Input (follow-up, same commission, verbatim)**` 字段 MUST 逐字承载委托原文（两段引文），MUST NOT 改写、摘要或翻译。这两段是 FR-001 所指「`requirements.md` 的 `**Input**: User description: "…"` 逐字保留」先例的又一实例；先例的仓内计数只作 dated record（`research.md` C-D3），不构成运行时断言。(FR-001)
- **C-02** (pending-landing draft): 本规格 MUST 以「待落位原则草案」形态承载 Principle XXV「Commission Fidelity（委托保真）」全文——六条义务项（原文即准 / 保真台账 / 要件四类 / 回译校验 / 两跳同规 / 边界与执行形态）与 Rationale 齐备且逐字。`XXV` 是草案编号：最终编号、`x.y.z.ddd` 版本裁决与模板同步归线后一个干净上下文子代理执行的 `/speckit.constitution`；本线 MUST NOT 精化草案措辞。(FR-002)
- **C-03** (constitution untouched): 本线变更集与 `.specify/constitution.md` 的交集 MUST 为空；原则在本线 MUST 保持「待落位」状态，MUST NOT 被宣称已生效或已落位。判定读数是 SC-007 的变更集记录，不是本契约测试的断言。(FR-003)
- **C-04** (single owner and mirror): 完整纪律 MUST 由 `shared/definitions/commission-fidelity-definitions.md` 单一拥有；该文件 MUST 落在框架源，并经既有 `scripts/python/sync-mirrors.py` 生成的 `.specify/shared/definitions/commission-fidelity-definitions.md` 镜像投影到运行时（两顶帽子，宪法 XI）。两处 MUST 逐字节一致；MUST NOT 只手写运行时副本。(FR-004)
- **C-05** (five sections): owner 文档 MUST 携带且仅携带以下五节，每节标题在文件内出现恰一次、逐字可定位（标题字面是本契约固定的解析锚；「仅携带」半句由 `^## ` 节标题计数恰为 5 强制——任一第六个 `## ` 节使守卫转红）：
  - `## 1. 规范载体（Canonical Carrier）`
  - `## 2. 台账字段封闭集（Fidelity ledger field closed set）`
  - `## 3. 要件四类成员与判别程序（Load-bearing classes and discriminator）`
  - `## 4. 回译程序（Back-Translation Procedure）`
  - `## 5. 适用面映射（Applicability Mapping）`

  每节 MUST 在声明段声明它所拥有的内容；其余位置（本规格、原则草案、命令与技能文档）引用这些内容时 MUST 使用路径 + 节锚点。(FR-005)
- **C-06** (pointer relationship only): 原则草案与 owner 文档之间 MUST 只是指针关系——本规格的 `## 待落位原则草案：XXV. Commission Fidelity（委托保真）` 节 MUST 含指向 `shared/definitions/commission-fidelity-definitions.md` 的指针句，且该节内 markdown 表行（以 `|` 开头的行）计数 MUST 为 0；owner 文档 MUST 按名称「Commission Fidelity（委托保真）」引用原则，MUST NOT 以编号引用该原则（含草案编号 `XXV`），MUST NOT 转述原则的义务清单或 Rationale 正文。三条判定锚均可机械复算：① owner 文档不含 Rationale 的结论句字面「以更窄的范围正确地做错的事」；② 义务标签缺席——标签集由本规格草案节内以 `- **` 起、以 `**：` 收束的加粗列表标签解析（恰六条；含带英文括注与不带括注两种形态），守卫逐条断言其字面不在 owner 文档出现；③ 编号缺席——三路合取：(a) owner 文档全文不含 `XXV` 字面（大小写不敏感，小写 `xxv` 同判）；(b) 含「Commission Fidelity」的行不出现独立阿拉伯数字词元 `25`（同行判定）；(c) 含「Commission Fidelity」的行不出现罗马数字**编号**词元——行内取独立大写词元候选（`\b[IVXLCDM]{1,8}\b`），剔除常见缩写白名单 `ID` / `CLI` / `XML` / `MD`，再对剩余候选做**全词**罗马数字结构校验（`re.fullmatch(r'M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})', 候选)` 且匹配消费整个候选），任一候选通过即转红——结构校验使 `MILD` / `LID` 一类非编号词不误报，白名单使 `CLI` / `MD` 一类与罗马结构同形的常见缩写不误报。(FR-006)

## 可追溯性

| 条款 | FR | 计划测试 / 判定 |
|------|-----|-----------------|
| C-01 | FR-001 | 逐字比对（本阶段以 `test-evidence/verbatim-check.txt` 记录；不新增测试断言） |
| C-02 | FR-002 | `test_commission_fidelity.py::test_principle_draft_six_obligations_and_rationale` |
| C-03 | FR-003 | SC-007 变更集记录（不是测试断言） |
| C-04 | FR-004 | `::test_owner_mirror_byte_identical`（+ `sync-mirrors.py --check --only shared` 相对基线记录） |
| C-05 | FR-005 | `::test_owner_document_five_sections` |
| C-06 | FR-006 | `::test_principle_pointer_consistency`、`::test_principle_draft_has_no_field_tables` |

## 守卫义务

- C-01 的判据在 requirements / clarify / analyze 阶段由逐字比对记录承载（`test-evidence/verbatim-check.txt`）；契约测试不复述委托原文（测试钉值只允许用于结构断言）。
- C-02 / C-05 / C-06 的断言对象是文本结构：节标题定位与 `^## ` 节计数（恰为 5）、指针句在场、表行计数、owner 文档对 Rationale 结论句字面的缺席、义务标签字面的缺席、以及编号引用的缺席。变异方向：删除任一节的标题、新增第六个 `## ` 节、把指针句改成裸路径、在原则草案节内插入一张表、把草案义务标签（如 `**保真台账（Fidelity ledger）**`）复制进 owner 文档、或在 owner 文档写入 `XXV` 编号引用（另须覆盖小写 `xxv` 与「原则 25」两种变体）→ 对应断言 MUST 转红；复原 MUST 转绿。误报防护回归样本：含 `CLI` / `MD` 或 `MILD` / `LID` 的合规行 MUST NOT 转红（锚 ③ 的白名单与结构校验）。
- C-04 的双半边：`cmp` 两文件逐字节；镜像侧由 `sync-mirrors.py --check --only shared` 相对编辑前基线（2026-12-10 实测 rc 0、138 文件逐字节一致）判「无新增漂移」。
- C-03 不由测试断言重复实现：它是范围判定，读数在 `verification.md` 的变更集记录与 SC-007 证据中；把变更集检查塞进契约测试会把它变成新的 linter（违反 FR-023 的边界）。
