# Feature Reference: 124-docs-pattern-discipline

**Feature ID**: 124
**Feature Name**: Documentation Pattern Discipline（文档模式化与索引纪律）
**Spec**: `.specify/specs/124-docs-pattern-discipline/requirements.md`（23 FR / 10 SC，clarify 5 裁决已回写）
**Bundle**: `.specify/specs/124-docs-pattern-discipline/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-11

## 共享交付根（declared delivery roots）

本线在共享根上的交付文件（repo-relative，每路径计 1；`overlap-check.py` 以此声明为比较面）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `docs/concepts/documentation-model.md` | modify | R1/R2 规范正文增量节 + Readers/Purpose 两行（`**Readers**:` / `**Reading scenario**:`）；既有节字节级不变 |
| `templates/commands/docs.md` | modify | Outline 内 `###` 指针子节；索引维护/检查义务；顶层章节序列不变 |
| `skills/external/create-docs/SKILL.md` | modify | baseline 非编号索引义务段落 + Reconcile Loop R2/R6 增量；指针引用 owner |
| `skills/external/improve-docs/SKILL.md` | modify | 证据段与验证步骤的 R1/R2 指针与声明检查义务 |
| `tests/contract/test_docs_pattern_discipline.py` | create | 五面机械守卫（pytest 模块，经唯一入口运行） |

非共享根（不参与 overlap 比较）：`.specify/skills/{create-docs,improve-docs}/` 镜像（由同步引擎生成）、四份 per-tool docs 副本（由再生成器生成）、`.specify/specs/124-docs-pattern-discipline/` 规格子树、`.specify/features*` 注册表。

## 镜像映射（two hats）

| 源（编辑点） | 镜像 / 生成副本 | 生成器 | 核对 |
|--------------|-----------------|--------|------|
| `templates/commands/docs.md` | `.claude/commands/speckit.docs.md`；`.github/prompts/speckit.docs.prompt.md`；`.qoder/commands/speckit.docs.md`；`.opencode/command/speckit.docs.md` | regen-command-copies（既有脚本，只消费） | `--check` 对基线零新增漂移（SC-007） |
| `skills/external/create-docs/SKILL.md` | `.specify/skills/create-docs/`（整树，lenient pair `skills/external → .specify/skills`） | sync-mirrors --write（既有脚本，只消费） | `--check --only skills/external/create-docs` 零新增失败对 |
| `skills/external/improve-docs/SKILL.md` | `.specify/skills/improve-docs/`（同上） | 同上 | 同上 |
| `tests/contract/test_docs_pattern_discipline.py`、规格子树、注册表 | —（无镜像/无分发义务） | — | no-mirror surfaces |

基线（编辑前，2026-12-11 实测）：`regen-command-copies.py --check` rc 0（全部副本与模板一致）；`sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` rc 0（8 files byte-identical）。判据为**无新增**漂移。

## FR → 条款映射（23 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-01 | `contracts/input-and-verbatim.contract.md` |
| FR-002 | C-02 | `contracts/input-and-verbatim.contract.md` |
| FR-003 | C-03 | `contracts/pattern-discipline.contract.md` |
| FR-004 | C-04 | `contracts/pattern-discipline.contract.md` |
| FR-005 | C-05 + C-05.1…C-05.3 | `contracts/pattern-discipline.contract.md` |
| FR-006 | C-11 | `contracts/pattern-discipline.contract.md` |
| FR-007 | C-06 | `contracts/pattern-discipline.contract.md` |
| FR-008 | C-07 | `contracts/pattern-discipline.contract.md` |
| FR-009 | C-08 | `contracts/pattern-discipline.contract.md` |
| FR-010 | C-09 | `contracts/pattern-discipline.contract.md` |
| FR-011 | C-10 | `contracts/pattern-discipline.contract.md` |
| FR-012 | C-12 | `contracts/navigation-index.contract.md` |
| FR-013 | C-13 | `contracts/navigation-index.contract.md` |
| FR-014 | C-14 | `contracts/navigation-index.contract.md` |
| FR-015 | C-15 | `contracts/navigation-index.contract.md` |
| FR-016 | C-16 | `contracts/navigation-index.contract.md` |
| FR-017 | C-17 | `contracts/wiring-and-scope.contract.md` |
| FR-018 | C-18 | `contracts/wiring-and-scope.contract.md` |
| FR-019 | C-19 | `contracts/wiring-and-scope.contract.md` |
| FR-020 | C-22 + C-22.1…C-22.5 | `contracts/guard-module.contract.md` |
| FR-021 | C-23 | `contracts/guard-module.contract.md` |
| FR-022 | C-20 | `contracts/wiring-and-scope.contract.md` |
| FR-023 | C-21 | `contracts/wiring-and-scope.contract.md` |

## SC → 证据映射（10 行）

| SC | 证据载体 |
|----|----------|
| SC-001 | owner 页 R1 节结构地标（守卫面 5）+ 按 requirements § 度量口径（repo scan + 判别 (a)–(c) + 例外集 (i)–(v)）的规范正文计数检索记录（review） |
| SC-002 | owner 页 R2 节结构地标 + 裁决句定位 + 按同一度量口径（repo scan + 判别 (a)–(c) + 例外集 (i)–(v)）的规范正文计数 = 1 检索记录（review） |
| SC-003 | 五面反例判红输出（守卫输出）+ 断链夹具经 `docs-utils.py --action validate` 的 `broken-link` 输出 |
| SC-004 | 引擎 reader 面输出（变更集零 finding + 夹具红）+ 冻结基线（`test-evidence/docs-pattern-baseline.md`） |
| SC-005 | 索引面守卫输出（孤儿夹具红）+ 命令/技能义务接线定位记录 |
| SC-006 | 按 requirements § 度量口径 SC-006 计数对象（正面指派句、句子级、含描述式裁决句；例外集同 (i)–(v)）的检索命令、输出与逐命中归类记录（review；计数 = 1） |
| SC-007 | 编辑前后 `regen-command-copies.py --check` 与 `sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` 输出对（失败对集合；两读同作用域，方向 `current − baseline`） |
| SC-008 | `git diff --name-only BASELINE..HEAD` + 未跟踪文件清单 + 逐文件归类记录 |
| SC-009 | `test-evidence/verbatim-check.txt`（requirements 阶段已采集） |
| SC-010 | 变更集文档 R1/R2 检查输出 + 冻结基线 + 名称级集合差读数（含测试失败名集合差；方向 = `current − baseline`） |

## 跨特性边界（reference-not-copy）

| 特性 | 关系 | 本线约束 |
|------|------|----------|
| 037 Docs Command | 收敛引擎与生命周期 owner | 只增补指针与索引义务；不重写流程（C-18） |
| 087 架构图文档空间 | 图载体与追溯记录 owner | 图资产目录零变更；不引入第二资产机制 |
| 051 User-Facing Comprehension | 输出措辞 owner | 本线正文不复述 XV 白/黑名单 |
| 113 Surface Interface Classification | 接口朝向 owner | 无新 command / skill 面 |
| 120 Pinning Methodology | 钉住方法论 owner | 正交；不新增披露机制 |
| 079 Bilingual Expression | 双语形态 owner | 正交；owner 页沿用英文正文与既有本地惯例 |

## 注册与生命周期

- Feature 索引行：`.specify/features.md` 的 `124` 行（本阶段 `Draft → Planned`）；
- 详情文件：`.specify/features/124-docs-pattern-discipline.md`（同步 plan 事实与状态跟踪行）。
