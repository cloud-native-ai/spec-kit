# Contract — Attribute & State Declaration（属性与状态声明语法面）

**Spec**: `requirements.md` FR-004 / FR-007 / FR-009 / FR-010 | **Owner**: `shared/definitions/stateful-skill-definitions.md` § Statefulness Attribute / § State Declaration
**Verification surface**: `tests/contract/test_stateful_skill_attribute.py`（扫描 + 逆样本夹具）。

## C-020 — Key, closed values, default

frontmatter 键逐字 `stateful`（[[STR-003]]）；合法取值 = 原始文本恰为 `true` 或 `false`；键缺席读作无状态。本契约是解析裁定；语义归 owner 页（C-008）。

引用组: (FR-007)

## C-021 — Invalid values are red, durably named

以下一律非法并使守卫转红并点名文件：空值（`stateful:` 后无值）、同一 frontmatter 块内重复键、带引号的字符串值（`"true"`）、数字（`1`/`0`）、其他布尔拼写（`True`/`yes`）。创作面遇到非法既有取值 MUST 停下并修正，MUST NOT 猜测或静默改写。

引用组: (FR-007)

## C-022 — Scan unit

守卫扫描单元 = 技能分发面：框架源 `skills/`（`skills/<name>/SKILL.md` 与 `skills/{external,internal}/<name>/SKILL.md`）+ 安装镜像 `.specify/skills/`；排除 `.specify/.tmp/`、`.specify/archive/` 与 worktree 副本。镜像一致性由 `contracts/distribution-guards.contract.md` C-080 单独承接；属性守卫不因镜像漂移重复判罪。

引用组: (FR-007, FR-010)

## C-023 — Declaration presence is paired with the attribute

`stateful: true` 的技能 MUST 在自身正文携带恰好一节 `## State Declaration`；`false` 或缺省的技能 MUST NOT 携带该节，也 MUST NOT 携带 standalone 提示块。另有载体成对义务归 `contracts/notice-carrier.contract.md` C-047：`stateful: true` 的技能 MUST 携带至少一种最终小节载体（编译 `## Wrap-up` 或 `## Feedback` 中的提示指针）；两者皆无 = 非合规。

引用组: (FR-007)

## C-024 — Declaration row grammar

节内每行为 `- \`<kind-id>\` — written at: § <标题文本>`：
- `<kind-id>` MUST 属于闭集 `feedback-entry` / `learned-knowledge` / `memory-record`，且同一节内不得重复；
- 行数 ≥ 1；
- `<标题文本>`（去除首尾空白）MUST 逐字等于同文件内某个 `##` 或 `###` 标题（去除行首井号与首尾空白后的文本），使「写入点」可机械追溯；
- 节内 MUST NOT 引入 store 路径、schema 或阈值文字。

引用组: (FR-007)

## C-025 — Declaration does not widen the package

状态声明 MUST NOT 使技能包携带状态数据；被点名的写入点仍是技能自身既有工作流节，不是新步骤、新 store 或新引擎调用（owner 页 § State vs Skill Package）。

引用组: (FR-004, FR-007)

## C-026 — Creation duty (create-skills)

`skills/external/create-skills/SKILL.md` Step 2（metadata 判定）MUST 增加「按 owner 页三问判定状态性」义务指针；Step 3（正文规格）MUST 增加「判定为有状态时写入 `## State Declaration` 与 standalone 自包含提示块（FR-008），无状态不携带」义务；Step 6 校验清单 MUST 引用质量清单中新增的状态性检查项；Step 8 报告的完成报告字段 MUST 增加「状态性判定（stateful/stateless；有状态时列出声明的种类）」。判定结果 MUST 写入该次运行报告。

引用组: (FR-009)

## C-027 — Improvement duty (improve-skills)

`skills/external/improve-skills/SKILL.md` 的优化流程 MUST 增加「每次优化重新判定，并在同一变更中更新属性、状态声明与（standalone）提示块」义务指针；两份质量清单——`skills/external/create-skills/references/skill-creation-quality-checklist.md` § Metadata & Frontmatter 与 `skills/external/improve-skills/references/skill-quality-checklist.md` § Frontmatter——MUST 各增一条检查项，且只以指针指向 owner 页，不复述闭集或默认值。

引用组: (FR-009)

## C-028 — Merge duty (merge-skills)

`skills/external/merge-skills/SKILL.md` § 8（Report）MUST 增加「合并后重新判定目标技能并登记」义务指针（指向 [[STR-001]]，不复述判据）；合并 MUST NOT 迁移源技能的状态数据；合并报告 MUST NOT 宣称目标继承或丢弃了状态能力（该句为 review 段判读的散文义务，不新增报告字段）。

引用组: (FR-009)

## C-029 — Frontmatter registration surfaces（pointer only）

以下表面 MUST 以指针登记键与缺省，MUST NOT 复制判据：`skills/external/create-skills/references/skill-anatomy.md` § Optional Frontmatter；上述两份质量清单（C-027）；`templates/skills-template.md` frontmatter 注释。`templates/commands/skills.md` 的模板说明若提及 frontmatter，同样只引用 owner 页。

引用组: (FR-007)

## C-030 — Scaffold default is stateless

`templates/skills-template.md` MUST 在 frontmatter 注释中登记可选键 `stateful` 与其缺省（键缺席 = 无状态），但 MUST NOT 在渲染产物中写入活动键；`scripts/bash/create-new-skill.sh` 逐字渲染模板（`scripts/bash/create-new-skill.sh:436-448`），因此脚手架产物默认无状态无需改脚本；若实现发现脚本另写 frontmatter 键（`ensure_skill_id_in_file` 仅补 `skill_id`），该事实 MUST 记入证据且不得破坏缺省。

引用组: (FR-007)
