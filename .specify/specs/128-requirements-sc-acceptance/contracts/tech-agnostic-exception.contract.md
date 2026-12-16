# Contract: tech-agnostic-exception（technology-agnostic 类作用域例外）

**Feature**: 128-requirements-sc-acceptance → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门）
**FR 覆盖**: FR-008, FR-009, FR-010, FR-017, FR-022
**载体**: `shared/guidelines/requirements-guidelines.md`、`templates/requirements-template.md`、`skills/internal/create-requirements/SKILL.md`、`docs/reference/commands/requirements.md`

本契约规定 technology-agnostic 规则的类作用域例外：唯一正文 owner、两类的边界、类别开关读取与消费面消除绝对矛盾。类别判据与取值归 `shared/definitions/flow-class-definitions.md`，本契约不复述其判据，只钉例外正文的落点与形态。

## 条款

- **C-201** (single owner section): `shared/guidelines/requirements-guidelines.md` MUST 新增独立章节 `## Technology-Agnostic Exception (类作用域例外)` 作为例外与三边界条件的唯一正文定义点；镜像 `.specify/shared/guidelines/requirements-guidelines.md` 经 `scripts/python/sync-mirrors.py` 投影且逐字节一致；其他文档 MUST 以路径加章节锚引用，MUST NOT 复制边界清单。 (FR-008, FR-017)
- **C-202** (class scope): 例外 MUST 按解析类别生效：`expression` 类（`**Flow Class**: expression`）保持严格 technology-agnostic，FR/SC MUST NOT 引入语言、框架、数据库、内部 API 等实现细节；`execution` 类 MAY 在 FR/SC 中指名具体技术载体（路径、脚本/命令、协议/schema、工具/版本、可复现命令），当且仅当该载体属于可机器观测的验收面且移除它会使判据不可判定；execution 类 MUST 仍陈述可测结果，不可只有实现细节。 (FR-008)
- **C-203** (three boundary conditions): 例外 MUST 写明三条边界条件且三项同时满足才允许技术载体：(1) 声明/解析类别为 `execution`；(2) 技术记号属于验收面而非内部实现设计（数据模型/算法/模块内部归 plan）；(3) 技术记号是可判定性所必需。 (FR-008)
- **C-204** (class switch read): 类别开关 MUST 只读头部 `**Flow Class**` 声明行，经 `scripts/python/flow-class-check.py --action lookup` 解析并引用 `shared/definitions/flow-class-definitions.md` 的判据；未声明类别 MUST 按流类 owner 默认 `execution` 并带既有标记；MUST NOT 从内容推断类别；声明行变更按既有 re-baseline 规则重跑 requirements 门禁。 (FR-008, FR-010)
- **C-205** (consumer surfaces): FR-022/SC-009 所称「既有 owner 正文不改写」以本条款指定的消费面行为唯一改写面——改写范围逐行限于 FR-009 列出的文件与行，其余既有 owner 正文 MUST 保持零改写。MUST 消除与例外冲突的未限定绝对表述：`templates/requirements-template.md` 的 Success Criteria 注释、`skills/internal/create-requirements/SKILL.md` 的 step 11、`shared/guidelines/requirements-guidelines.md` 的 checklist 三条与 Quick Rules / For AI Generation / Success Criteria Guidelines、`docs/reference/commands/requirements.md` 的对应行 MUST 改为类作用域措辞或指向 owner 例外节的指针；不得保留「所有 SC 必须无技术细节」的无条件矛盾句；消费面只写类作用域措辞 + 指针，不复制三边界条件正文。 (FR-009, FR-022)
- **C-206** (guard tests and samples): 契约测试 MUST 断言：(a) owner 例外节存在且含类作用域与三边界条件；(b) 模板、技能、指南、文档消费面无未限定矛盾且指针可解析；(c) 一个 execution 类样例（SC 含路径/命令验收载体）按清单判定通过、一个 expression 类样例（SC 含框架实现细节）按清单判定不通过；语义判定由 checklist/评审记录留证并在测试中记录样例结构；(d) 类别解析走 `flow-class-check.py --action lookup` 声明行而非推断。 (FR-010)

## 可追溯性

| 条款 | FR | 实现期测试 |
|------|-----|------------|
| C-201 | FR-008, FR-017 | `tests/contract/test_tech_agnostic_exception_contract.py` |
| C-202 | FR-008 | 同上（类作用域断言） |
| C-203 | FR-008 | 同上（三边界条件断言） |
| C-204 | FR-008, FR-010 | 同上（class lookup 只读声明行） |
| C-205 | FR-009, FR-022 | 同上（消费面文本/指针断言） |
| C-206 | FR-010 | 同上（两类样例判定记录 + class lookup） |
