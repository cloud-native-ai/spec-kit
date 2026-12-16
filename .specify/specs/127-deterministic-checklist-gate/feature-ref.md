# Feature Reference: 127-deterministic-checklist-gate

**Feature ID**: 127
**Feature Name**: Deterministic Checklist Gate（确定性 checklist 校验门）
**Spec**: `.specify/specs/127-deterministic-checklist-gate/requirements.md`（28 FR / 9 SC；clarify 11 条 Clarifications 行已回写）
**Bundle**: `.specify/specs/127-deterministic-checklist-gate/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-16

## 共享交付根（declared delivery roots）

本线在共享根上的主要交付文件（repo-relative；`overlap-check.py` 以此声明为比较面）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `scripts/python/validate-checklist.py` | create | 只读确定性 checklist 校验器与 `--lint` 模式（[[STR-001]]） |
| `scripts/python/run-determination.py` | modify | `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（[[STR-003]]） |
| `templates/checklist-template.md` | modify | 头部 meta 块新增 `**Readers**:` / `**Reading scenario**:` 两行 |
| `templates/commands/checklist.md` | modify | checklist 口径阈值表述按 owner 指针收敛（+ 编译面 `--feature` 传播） |
| `shared/guidelines/checklist-methodology.md` | modify | soft cap 收敛规则 + 校验器/lint 规则叙述与红/绿示例（owner 页） |
| `skills/internal/create-checklist/SKILL.md` | modify | 生成后调用校验器 + verdict 证据 + 阈值指针化（+ 编译面） |
| `skills/internal/sanitize-materials/SKILL.md` | modify | layout/migration 指引点名 `/speckit.sanitize --lane layout` 修复入口 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | modify | § Deterministic Gates 的 checklist U4 一行指针 |
| `src/specify_cli/__init__.py` | modify | 两处 `unknown-residue` 拒绝理由纯文本对齐 [[STR-002]] |
| `docs/reference/commands/migrate.md` | modify | `unknown-residue` 行同指 [[STR-002]] |

**编译面扇出（机械派生，非共享根逐条列举见 plan EAS）**：`scripts/python/run-determination.py` 的 manifest
变更经 `probe-utils.py --action compile-embeds` 重编译到 87 个编译单元（27 命令模板 + 60 技能 `SKILL.md`）、
108 个 per-tool 命令副本与 60 个技能镜像；`templates/checklist-template.md`、`shared/guidelines/checklist-methodology.md`、
`scripts/python/validate-checklist.py`、`run-determination.py` 与 `stage-prompts.md` 各有 `.specify/` 镜像。

非共享根（不参与 overlap 比较）：`.specify/` 运行时镜像与 live 投影、`tests/` 守卫与受钉测试、规格子树
`.specify/specs/127-deterministic-checklist-gate/`、`.specify/features*` 注册表。

## 镜像映射（two hats）

**Baseline（编辑前，2026-12-16 实测，M-12）**：`compile-embeds --check` → `87 units, zero drift`；
`regen-command-copies.py --check` → rc 0；`sync-mirrors.py --check` → rc 0（六对 byte-identical，六条投影 ok）。
判据为**本 spec 触及的镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `scripts/python/validate-checklist.py` | `.specify/scripts/python/validate-checklist.py`（pair `scripts → .specify/scripts`，strict） | `sync-mirrors.py --write` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `scripts/python/run-determination.py` | `.specify/scripts/python/run-determination.py`（同上） | 同上 | 同上 |
| `templates/checklist-template.md` | `.specify/templates/checklist-template.md`（pair `templates → .specify/templates`，排除 `commands`） | 同上 | 同上 |
| `shared/guidelines/checklist-methodology.md` | `.specify/shared/guidelines/checklist-methodology.md`（pair `shared → .specify/shared`） | 同上 | 同上 |
| `skills/internal/create-checklist/SKILL.md`、`skills/internal/sanitize-materials/SKILL.md` | `.specify/skills/internal/.../SKILL.md`（pair `skills/internal → .specify/skills/internal`） | 同上 | 同上 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（pair `skills/external → .specify/skills`） | 同上 | 同上 |
| 87 个编译单元（27 命令 + 60 技能） | 命令模板 → 4 per-tool 副本目录（`.claude/commands` / `.github/prompts` / `.opencode/command` / `.qoder/commands`）；60 技能 → `.specify/skills/**/SKILL.md` | `probe-utils.py --action compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` | 三条 `--check` 零漂移；固定顺序传播 |
| `src/specify_cli/__init__.py`、`docs/reference/commands/migrate.md`、`tests/*`、规格子树、注册表 | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## FR → 条款映射（28 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-41 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-002 | C-39, C-40 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-003 | C-01 | `contracts/engine-interface.contract.md` |
| FR-004 | C-02, C-03, C-04, C-05, C-06 | `contracts/engine-interface.contract.md` |
| FR-005 | C-08, C-16 | `contracts/check-rules.contract.md` |
| FR-006 | C-09, C-10, C-16 | `contracts/check-rules.contract.md` |
| FR-007 | C-11 | `contracts/check-rules.contract.md` |
| FR-008 | C-04, C-12, C-13, C-16 | `contracts/check-rules.contract.md` / `contracts/engine-interface.contract.md` |
| FR-009 | C-22, C-37 | `contracts/lint-rules.contract.md` / `contracts/adjacent-distribution-guard.contract.md` |
| FR-010 | C-02, C-05, C-06, C-07, C-22, C-23 | `contracts/engine-interface.contract.md` / `contracts/lint-rules.contract.md` |
| FR-011 | C-17, C-18 | `contracts/lint-rules.contract.md` |
| FR-012 | C-19 | `contracts/lint-rules.contract.md` |
| FR-013 | C-20, C-21 | `contracts/lint-rules.contract.md` |
| FR-014 | C-07, C-09, C-15, C-22, C-27 | `contracts/engine-interface.contract.md` / `contracts/check-rules.contract.md` / `contracts/lint-rules.contract.md` / `contracts/template-methodology-wiring.contract.md` |
| FR-015 | C-24, C-25 | `contracts/template-methodology-wiring.contract.md` |
| FR-016 | C-14, C-26 | `contracts/check-rules.contract.md` / `contracts/template-methodology-wiring.contract.md` |
| FR-017 | C-27 | `contracts/template-methodology-wiring.contract.md` |
| FR-018 | C-28, C-29 | `contracts/template-methodology-wiring.contract.md` |
| FR-019 | C-30, C-40 | `contracts/template-methodology-wiring.contract.md` / `contracts/adjacent-distribution-guard.contract.md` |
| FR-020 | C-33, C-34 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-021 | C-35, C-36 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-022 | C-29, C-32 | `contracts/template-methodology-wiring.contract.md` |
| FR-023 | C-01, C-32, C-34 | `contracts/engine-interface.contract.md` / `contracts/template-methodology-wiring.contract.md` / `contracts/adjacent-distribution-guard.contract.md` |
| FR-024 | C-31 | `contracts/template-methodology-wiring.contract.md` |
| FR-025 | C-37, C-38 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-026 | C-42 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-027 | C-42 | `contracts/adjacent-distribution-guard.contract.md` |
| FR-028 | C-39 | `contracts/adjacent-distribution-guard.contract.md` |

## SC → 证据映射（9 行）

| SC | 证据载体 |
|----|----------|
| SC-001 | `tests/unit/test_validate_checklist.py` 红/绿 fixture 输出与退出码读数；`tests/contract/test_checklist_validator.py` 接口/schema 契约输出；`scripts/bash/run-tests.sh` 调用记录 |
| SC-002 | lint 红/绿 fixture 测试输出与接口契约；方法指引 owner 页规则/示例定位记录；常量单一定义检索读数 |
| SC-003 | 模板派生最小 checklist 的 `doc-consistency-check.py --faces reader --path <checklist>` 输出、删行/清值变异探针读数、soft-cap 边界样例读数；方法指引规则定位 |
| SC-004 | `create-checklist` 调用点与 verdict 证据记录；边界裁定记录；编译后 Wrap-up 行含 `--feature <FEATURE>`；`probe-utils.py --action compile-embeds --check` 输出 |
| SC-005 | `sanitize-materials` 技能字面量检索（含镜像）、`src` 两处 refusal 与 `docs` migrate 行检索、守卫测试输出 |
| SC-006 | `sync-mirrors.py --check` / `regen-command-copies.py --check` / `compile-embeds --check` 输出与 fresh `specify init` fixture 产物清单 |
| SC-007 | 经 `scripts/bash/run-tests.sh` 的定向测试输出、相对冻结基线 `<spec-dir>/baseline-failed.txt`（即 spec 根 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`，属证据落点类；implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）的失败名 `comm -13 <spec-dir>/baseline-failed.txt <post-suite-failed-names.txt>` 比较读数、`script-interface-check.py` 输出（基线面 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 零新增违规） |
| SC-008 | `test-evidence/verbatim-check.txt`（requirements 阶段已采集；Input 五段逐字符比对） |
| SC-009 | 相对 `3152eaa216f281b881e5df14ca68180fac3e142c` 的变更集清单与逐文件归类记录、plan 的 Expected Artifact Set 与证据落点类（含 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下后续阶段 dated checklist 产物类，以及 spec 根 `coverage-baseline.txt` 与 `baseline-failed.txt`）、`scan-confirmation-gates.py` 输出 |

## 跨特性边界（reference-not-copy）

| 特性 | 关系 | 本线约束 |
|------|------|----------|
| 003 Checklist Command | 命令面 / recheck 形态 owner | 不改生成语义与 append-only recheck 形态；只新增确定性校验器/lint 与模板/方法指引收敛 |
| 010 Requirements Command | `validate-requirements.py` 结构校验面 | 不改其规则/标签集/阈值；lint 读取 requirements.md 为输入 |
| 114 Driver Stability Hardening | 驱动 U4/Wrap-up 记账 owner | 只修 create-checklist 生成面 `--feature`（manifest 来源）；不改 driver 稳定性规则 |
| 115 Closure Hard Gate | 闭合硬门 owner | 正交；不触碰 closure 判定/收尾记录 |
| 119 Driver Gate Batch | driver 门义务 owner | 只对 checklist 阶段确定性算子做划界并在 stage-prompts 增一行指针；不改门义务/检查点/读数模型 |
| 125 Gitignore Discipline | 同类双身份/镜像机制先例 | 沿用 `sync-mirrors.py` / `regen-command-copies.py` / `compile-embeds` 既有机制，不新增机制 |

## 注册与生命周期

- Feature 索引行：`.specify/features.md` 的 `127` 行（本阶段 `Draft → Planned`）；
- 详情文件：`.specify/features/127-deterministic-checklist-gate.md`（同步 plan 事实与状态跟踪行）；
- 登记规则 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules。
