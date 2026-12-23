# Contract: requirements-template-sections（requirements 模板三节与校验地位）

**Feature**: 128-requirements-sc-acceptance → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门）
**FR 覆盖**: FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-018, FR-022
**载体**: `templates/requirements-template.md`、`shared/guidelines/requirements-guidelines.md`、`skills/internal/create-requirements/SKILL.md`、`docs/reference/commands/requirements.md`、`scripts/python/validate-requirements.py`

本契约规定 requirements 模板三节（Assumptions / Open Questions / Architecture）的骨架、地位、确定性校验与接线。三节规则正文的唯一 owner 是 `shared/guidelines/requirements-guidelines.md`；本契约不复述其规则正文以外的判据，只钉形态与可复算判据。

## 条款

- **C-101** (template three sections): `templates/requirements-template.md` MUST 在 `## Success Criteria` 之后、`## Shared Strings` 之前依次新增三个具名二级标题 `[[STR-001]]`、`[[STR-002]]`、`[[STR-003]]`；每节 MUST 紧邻一条作者指引注释，写明本节地位（必填/可选）、条目形态及与既有章节的关系；三节 MUST NOT 预填真实内容（保持模板占位约定）。 (FR-002)
- **C-102** (existing template unchanged): 模板既有章节标题与顺序 MUST 原样保留；新增指引注释 MUST NOT 含判据表或 how-to-decide 文字（保留 `tests/contract/test_flow_class_spec_declaration.py` 的模板无判据断言）；`.specify/templates/requirements-template.md` 是经 `scripts/python/sync-mirrors.py` 投影的镜像，MUST 与源逐字节一致且不手改。 (FR-002, FR-018)
- **C-103** (Assumptions mandatory rule): 任何声明 `**Flow Class**` 的 spec（execution 或 expression）MUST 携带 `[[STR-001]]` 章节（H2 或 H3，标题文本以 `Assumptions` 开头）且至少含一条非空内容行（剥离 HTML 注释与围栏代码块后判定），或显式写 `None`；缺失、空节或无内容且未写 `None` 时确定性校验 MUST 判红并点名该节。 (FR-003)
- **C-104** (validator label and scope): `scripts/python/validate-requirements.py` MUST 新增标签 `assumptions-required`，同趟登记进 `LABELS` 元组、模块 docstring 的标签枚举（保持既有缩进-双空格形态）与 `tests/contract/test_requirements_checker.py` 的 `REQUIREMENTS_CHECKS` pin；判定作用域 MUST 限定为声明 `**Flow Class**` 的 spec（与 `path-marker` 同口径，只读声明行），未声明类别的 legacy 语料 MUST 豁免；既有六项检查行为 MUST NOT 改变。 (FR-003, FR-007)
- **C-105** (Open Questions optional non-blocking): `[[STR-002]]` MUST 为可选章节，仅承载非阻塞未决问题；条目 MUST 带稳定 ID（`Q-NN`）与处置（`deferred` 附归属/时机，或 `resolved` 指向 `## Clarifications` 行）；阻塞歧义 MUST 继续以 `[NEEDS CLARIFICATION:` 标记承载，MUST NOT 只写在 Open Questions；校验器 MUST NOT 为 Open Questions 新增标签；要求质量清单 MUST 增一条「Open Questions 无阻塞项且每条带处置」检查。 (FR-004)
- **C-106** (Architecture optional requirement-level): `[[STR-003]]` MUST 为可选章节（execution 类跨组件或含外部接口边界时建议填写）；存在时 MUST 只承载需求级系统语境（参与者、组件/边界、接口/数据流、约束），MUST NOT 定义或复制 FR/SC，MUST NOT 与 requirements/SC 矛盾；详细设计（技术上下文、数据模型、契约、结构）MUST 归 plan；工作流与清单 MUST 写明该归属并要求每条断言可回溯到 FR/SC/显式约束、plan 的 `## Technical Context` / `## Project Structure` 引用而非重复；校验器 MUST NOT 为 Architecture 新增标签，由要求质量清单与评审判定。 (FR-005)
- **C-107** (wiring and pointer-not-copy): `skills/internal/create-requirements/SKILL.md` 的生成与校验步骤、`shared/guidelines/requirements-guidelines.md` 的 Checklist / Quick Rules / For AI Generation / Section Requirements、模板指引与 `docs/reference/commands/requirements.md` 的章节清单 MUST 反映三节及其地位并以指针或简短摘要引用 owner，MUST NOT 复制规则正文；既有被钉步骤/措辞（`test_requirements_convention_entry_points.py` 的 D-1 采样步、`test_flow_class_spec_declaration.py` 的声明行位置/占位形态、`test_acceptance_state_machine.py` 的 Status 注释）MUST 保留。 (FR-006)
- **C-108** (contract tests): 模板与校验器变更 MUST 配契约测试并经 `scripts/bash/run-tests.sh` 运行，至少覆盖：(a) 模板含三节、顺序与指引且镜像一致；(b) 声明类 spec 缺/空 Assumptions 判红并点名、合规与显式 `None` 判绿；(c) 新标签登记进 docstring 枚举与 pin 集合且既有六项检查不回退；(d) 未声明 Flow Class 的 legacy spec 不受影响；红先于实现。 (FR-007)
- **C-109** (corpus safety): 校验器复跑 MUST 对全部已声明 Flow Class 的既有 spec 零新增失败（本 plan 实测 49/49 含本规格；requirements 阶段基线记录 48/48 既有合规）；未声明 legacy spec 不受影响；既有 spec 目录与旧 plan MUST NOT 被重写。 (FR-003, FR-007, FR-022)

## 可追溯性

| 条款 | FR | 实现期测试 |
|------|-----|------------|
| C-101 | FR-002 | `tests/contract/test_requirements_sections_contract.py` |
| C-102 | FR-002, FR-018 | 同上（模板保持 + 镜像一致断言） |
| C-103 | FR-003 | 同上（validator 红/绿 fixture） |
| C-104 | FR-003, FR-007 | 同上；`tests/contract/test_requirements_checker.py`（pin 重钉） |
| C-105 | FR-004 | 同上（清单/指南断言） |
| C-106 | FR-005 | 同上（清单/指南断言） |
| C-107 | FR-006 | 同上（接线断言） |
| C-108 | FR-007 | 上述模块的 fixture 红/绿输出与 rc |
| C-109 | FR-003, FR-007, FR-022 | 同上（49/49 声明类语料零新增失败 + legacy 豁免） |
