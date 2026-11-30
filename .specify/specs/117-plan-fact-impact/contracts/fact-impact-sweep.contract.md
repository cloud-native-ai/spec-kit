# Contract: fact-impact-sweep（事实影响清扫）

**Feature**: 117 | **Spec**: `../requirements.md`
**性质**: 制品契约（模板段落形态）+ 证据契约（fixture 红/绿）。事实影响清扫由 plan 作者执行并落盘，不引入自动 grep 引擎或新门禁。

## 模板段落

**C-101** plan 模板 MUST 恰含一个二级段 `[[STR-001]]`；该段 MUST 声明自身为强制段，且在 plan 定稿前完成。 (FR-001, FR-010)

**C-102** [[STR-001]] MUST 要求逐条枚举本特性会改变的每类事实，至少覆盖 token/字面量、计数/数字、措辞/短语三类（V-1）；每条事实 MUST 记录搜索 pattern 与测试树范围，范围 = repo 相对路径加该条命令实际执行的过滤条件（E-1/E-2），MUST NOT 以比命令覆盖更宽的范围记录。 (FR-001)

**C-103** [[STR-001]] MUST 要求每条事实携带已实际执行的确切命令与完整命中结果；未执行、未记录或不可复跑的搜索 MUST NOT 计为清扫。 (FR-002)

**C-104** [[STR-001]] MUST 要求零命中事实仍记录 pattern 与命令，并给出显式零命中读数；空段或静默留空 MUST NOT 被读作「无影响」。 (FR-002)

**C-105** [[STR-001]] MUST 要求每个命中被逐条枚举并二分类为 `affected` 或 `coincidental`；任何命中 MUST NOT 被静默丢弃。 (FR-003)

**C-106** [[STR-001]] MUST 要求 `coincidental` 条目携带具名理由，`affected` 条目携带 repo 相对测试路径（运行器可选择时含 node id）、当前 pinned 文本与预期 re-pin 行。 (FR-003)

**C-107** [[STR-001]] MUST 要求同一事实被源与镜像两处钉住时逐处列出命中，且 re-pin 覆盖两侧。 (FR-003)

**C-108** [[STR-001]] MUST 以指针指向本契约定义、`data-model.md` E-1…E-4 细化的记录字段集，不另立第二套形状。 (FR-001, FR-003)

## 位置与边界

**C-109** [[STR-001]] 的落点 MUST 是 `## Project Structure` 之后的二级段，且 MUST NOT 插入 `## Constitution Check` 与 `## Project Structure` 之间——该相邻性由 `tests/contract/test_decision_tension_contract.py` 的相邻性条款钉住。 (FR-001)

**C-110** 本义务 MUST 由 plan 作者执行并以段落留痕；实现 MUST NOT 新增 grep 引擎、校验器、门禁、存储或注册表。 (FR-011)

## 可复跑与 fixture 证据

**C-111** 每条记录命令 MUST 可对记录的测试树范围复跑并得到同一命中集；命令与范围 MUST 以 repo 根相对形式记录，且范围 MUST 携带命令的过滤条件，使覆盖可机械比对（E-1/E-2）。 (FR-002)

**C-112** seeded fixture MUST 植入 1 个 token、1 个计数、1 处措辞，各被至少 1 个 fixture 测试钉住；fixture plan 的清扫段 MUST 枚举 fixture 植入的全部命中（漏报 0），每个 affected 条目 MUST 附当前断言与预期 re-pin 行，且记录命令复跑得到同一命中集。 (SC-001)

## 可追溯性

| 条款 | 需求 | 实现期测试 |
|------|------|------------|
| C-101…C-104 | FR-001, FR-002, FR-010 | `test_plan_fact_impact_contract.py`（段在场/唯一/字段集） |
| C-105…C-108 | FR-003 | 同上（分类与 re-pin 行字段） |
| C-109 | FR-001 | 同上（位置与相邻性不破坏） |
| C-110 | FR-011 | 稳定性证据（无新脚本/门禁） |
| C-111, C-112 | SC-001 | `test_plan_fact_impact_contract.py`（fixture 命令复跑） |