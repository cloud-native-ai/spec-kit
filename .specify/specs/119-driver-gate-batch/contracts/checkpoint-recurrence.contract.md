# Contract: checkpoint-recurrence（检查点观察与复发计数）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 协议契约（文档 + 集成 fixture）。五段结构与回滚语义不变。

**C-501** `skills/external/sdd-loop-driver/references/checkpoint-protocol.md` MUST 以一个新的 `##` 节定义检查点观察条目形态（不是第六个议程部分）：每条观察携带 `statement`（归一化的一行陈述）、`framework_location`（路径 + 章节锚）、[[STR-003]]（整数 ≥1）、`disposition`（`promoted <id>` / `parked <todo 路径>` / `none`）与 `evidence`。无法建立身份的条目 MUST NOT 计入复发，并按畸形条目报告（报告面同 C-506）。既有五段与回滚规则逐字不变。 (FR-018/FR-020)

**C-502** 「同一观察」的身份规则 MUST 在该节声明一次：身份 = 归一化陈述（去首尾空白、内部空白折叠为单空格、区分大小写比较）+ 框架位置。 (FR-018)

**C-503** 缺该字段的遗留检查点、以及遗留自由文本 `observations:` 条目 MUST 读作 recurrence = 1；历史文件 MUST NOT 被重写。 (FR-018)

**C-504** 计数范围 MUST 为该线自身的检查点序列（每条线从 1 起算）；跨线复发可作证据引用，MUST NOT 自动累计。 (FR-018)

**C-505** [[STR-003]] ≥ 2 时驱动 MUST 在条目上记录处置：晋升为 `.specify/register.md` 中已登记的一行 id（该行「一行含义」点名 owner 与目标；新铸 id 沿用 `<PREFIX>-<feature>-NN` 形态，如 `REC-119-NN`），或经既有 `.specify/todo/` 存储显式搁置（`parked`，路径 MUST 存在）。处置有效性谓词单点在此：`promoted <id>` 解析到 register 现有行、`parked <路径>` 路径存在、`none` 仅 recurrence=1 合法。MUST NOT 让该观察以未处置的新观察继续存在。 (FR-019)

**C-506** [[STR-003]] ≥ 2 却无有效处置（按 C-505 谓词判定）的条目 MUST 由下一次 U4 的检查点步骤按检查点协议报违规，以点名该观察的报告行呈现；该报告行不阻断阶段推进、不改变既有哨兵判定。 (FR-019)

**C-507** 晋升与搁置 MUST 只复用既有存储；MUST NOT 新增存储、调度器或第二台账。 (FR-020)

**C-508** `skills/external/sdd-loop-driver/SKILL.md` MUST NOT 被编辑（其过时「四步」措辞的修复留在 Out of Scope；本契约不声称该文件已是指针形态）。 (FR-020)

**C-509** 契约测试 MUST 断言新节在场、身份规则、必填字段与处置义务，以及无法建立身份的条目不计复发并按畸形条目报告；一个集成 fixture（同一观察出现在两个检查点）MUST 读到 recurrence=2 且带处置，一个遗留自由文本 fixture MUST 读到 1，一个畸形条目 fixture MUST 不计入复发并见到点名该观察的报告行；既有协议测试 `tests/contract/test_checkpoint_protocol.py` 逐字节不变且保持绿色。 (FR-022)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-501/C-502 | FR-018 | 新契约测试 `test_checkpoint_recurrence.py`：节在场 + 身份规则 + 必填字段 |
| C-503/C-504 | FR-018 | 遗留 fixture 读 1 + 历史文件未改断言 |
| C-505/C-506 | FR-019 | 两检查点 fixture：recurrence=2 必须带 promoted/parked；缺处置的违规点名 |
| C-507/C-508 | FR-020 | register/todo 复用断言 + SKILL.md 未编辑断言 |
| C-509 | FR-022 | 测试与集成 fixture 即证据行 |