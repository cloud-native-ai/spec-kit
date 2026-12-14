# Contract: 治理落地与双落地（governance-landing）

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**FR 覆盖**: FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-019, FR-020, FR-023
**载体**: `templates/constitution-template.md`、`.specify/constitution.md`、`templates/instructions-template.md`、`.specify/instructions.md`、`shared/guidelines/gitignore-discipline.md`、`skills/internal/manage-constitution/SKILL.md`

本契约规定宪法原则、instructions 完整流程章节、单一定义点 owner 页与框架分发/双落地的落位形态。
它不规定门控脚本的动作细节（归 `gate-interface.contract.md`）或守卫最小集（归 `guard-and-wiring.contract.md`）。

## 条款

- **C-02** (constitution principle — placement and content): 宪法 MUST 在两表表尾新增一条独立原则：live `.specify/constitution.md` 编号 `XXVI.`、`templates/constitution-template.md` 编号 `XXV.`，两侧标题逐字 `Gitignore Discipline (忽略纪律)`（半角括号）。原则 MUST 承载：项目 `.gitignore` 及其 pattern 是项目意志关于「什么不得进入版本控制」的权威载体（含全部 git 适用 ignore 层，按 git 自身匹配语义解释，不另造匹配器）；硬禁止——除封闭例外集外，agent 与框架流程 MUST NOT 在仓库内创建、遗留、暂存或提交任何未被 `.gitignore` 覆盖且不是本次工作意图交付物的文件；两个校验点（首次写入前忽略状态校验；暂存/提交前门控）；违反呈现（路径 + 原因）与 `confirmation-gates` 路径指针；owner 页路径指针 `.specify/shared/guidelines/gitignore-discipline.md` 与「引用不复述」句；零新机制句。原则 MUST NOT 枚举例外五项或复述 owner 页规则表。live 宪法 MUST 置顶新增 Sync Impact Report（`Version change: 1.22.0 → 1.23.0`、`Added principles: Gitignore Discipline`、`Templates requiring updates` 含本文落地面）并置 `**Version**: 1.23.0`、`**Last Amended**: 2026-12-14`。(FR-002, FR-003, FR-004, FR-020)
- **C-03** (principle block house structure): 两侧原则块 MUST 满足既有 house 结构：标题与首个 bullet 之间为冒号结尾的 claim 句；逻辑 bullet 3–6 条且每条含 `MUST` 或 `MUST NOT`；块内每行长度小于 100 字符；`Rationale:` 前恰一空行且为 1–4 句；无未解析方括号占位。模板块 MUST 通过 confirmation-gate 扫描器的零命中约束（`BLOCKING_RE` 零命中），且不得出现 owner 页的 `##` 标题行。(FR-002, FR-003, FR-004)
- **C-04** (instructions complete flow section): `templates/instructions-template.md` 与 live `.specify/instructions.md` MUST 同时承载新顶层章节 `## Gitignore Discipline (忽略纪律)`，位置在 `## Temporary Directory Discipline` 之后、`## Script Interface Contract` 之前；live 由 `scripts/bash/generate-instructions.sh` 的既有按节加法 reconcile 注入。章节 MUST 以摘要 + 指针覆盖四阶段——(1) 创建/生成前分类；(2) 落盘前忽略校验；(3) 暂存/提交前门控；(4) 清理与例外——并携带指针：`shared/guidelines/gitignore-discipline.md`（运行时形 `.specify/shared/guidelines/gitignore-discipline.md`）、`artifact-commit-step.md`、`confirmation-gates.md`、`temp-directory-discipline.md`、`directory-governance.md`、门控脚本与各阶段命令。章节 MUST NOT 复述任何 owner 页的规则表/阈值/枚举（owner 页 `##` 标题不得出现）；MUST 对 `BLOCKING_RE` 零命中并保持 instructions 总字节在既有预算内。(FR-005, FR-006, FR-007, FR-008, FR-009)
- **C-05** (owner page and single definition point): 完整规则正文 MUST 拥有恰一个定义点：新建 `shared/guidelines/gitignore-discipline.md`，其镜像 `.specify/shared/guidelines/gitignore-discipline.md` MUST 由 `sync-mirrors.py --write` 生成并 byte-identical（不手改镜像）。owner 页 MUST 在开头声明其为唯一真源并点名所拥有的规则范围，且 MUST 以 `##` 节承载：权威载体与硬约束、阶段一创建前分类、阶段二落盘前忽略校验、阶段三暂存/提交前门控、阶段四清理、封闭五项例外集与 [[STR-002]]（`git add -f`）授权记录四字段、违反处置与降级、与相邻 owner 边界、门控接口语义。可复算判据：owner 页的 `##` 标题行集合 MUST NOT 出现在 `templates/constitution-template.md`、`templates/instructions-template.md`、`.specify/constitution.md`、`.specify/instructions.md`、既有 owner 页（`shared/guidelines/temp-directory-discipline.md`、`shared/guidelines/directory-governance.md`、`shared/guidelines/confirmation-gates.md`、`shared/workflow/artifact-commit-step.md`）中；定义点计数 = 1。(FR-010, FR-011)
- **C-06** (double landing, distribution and guard pins): 宪法与 instructions 的双落地 MUST 同趟更新全部受影响钉值：`tests/contract/test_constitution_double_landing.py` 的 `TEMPLATE_COUNT` 24→25、`LIVE_COUNT` 25→26、`COMMAND_COUNT` 17→18、`DOUBLE_LANDING_WATCHLIST` 11→12（追加 `Gitignore Discipline (忽略纪律)`，须为末条以匹配 Sync Impact Report 头部检查）；`skills/internal/manage-constitution/SKILL.md` 的 `- **MUST include**` 清单 17→18（统一形式 `  - **Gitignore Discipline (忽略纪律)** — …`，含安装态 owner 指针 `.specify/shared/guidelines/gitignore-discipline.md`、引用不复述句、零机制句）；`tests/contract/test_fast_fail_discipline.py` 的 live 版本钉值 1.22.0→1.23.0、原则行枚举 25→26 / before 24→25、watchlist 长度 11→12、instructions 顶层节计数 42/43→43/44；`tests/contract/test_pinning_distribution.py` 的 `TPL_EXPECTED`/`LIVE_EXPECTED` 字面量 42/43→43/44（断言与 mutation 腿同改）；`tests/contract/test_script_interface_contract.py::test_c26_generator_skill_carries_the_mandate_entry` 的 MUST-include 计数 14→18（基线已陈旧，按新事实重钉）。镜像 MUST 经既有 `sync-mirrors.py` 生成且与源 byte-identical；fresh `specify init` fixture MUST 收到原则（经模板）、流程章节、owner 页与 `.specify/.gitignore`；既有守卫断言不得削弱。(FR-019, FR-020, FR-023)
- **C-07** (existing gitignore mechanics preserved): `.specify/.gitignore` 与 `templates/gitignore-specify-template` MUST 保持逐字节一致且既有运行期规则不变（本线不新增运行期目录；若调整规则须同趟落模板与已安装副本）；`scripts/bash/generate-instructions.sh` 的忽略 pattern 追加行为与 `scripts/python/scan-temp-usage.py` 的扫描边界 MUST 保持；既有五组相关守卫（temp-directory / directory-governance / root-gitignore / specify-gitignore-template / specify-gitignore-install）相对冻结基线零新增失败。(FR-012, FR-019, FR-023)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-02 / C-03 | FR-002, FR-003, FR-004, FR-020 | live/template 原则块结构断言 + 双落地守卫绿 + 扫描器零命中 |
| C-04 | FR-005, FR-006, FR-007, FR-008, FR-009 | live/template 节存在、四阶段与指针可定位、owner 标题零复制 |
| C-05 | FR-010, FR-011 | owner 页与镜像逐字节一致；定义点计数 = 1；既有 owner 不复制正文 |
| C-06 | FR-019, FR-020, FR-023 | 钉值更新与守卫绿；fresh init fixture；镜像无新增漂移 |
| C-07 | FR-012, FR-019, FR-023 | 模板/安装副本 `cmp`；既有守卫失败名集合差为空 |
