# Feature Reference: 129-docs-evidence-gate

**Feature ID**: 129
**Feature Name**: Docs Evidence Gate（文档证据门禁）
**Spec**: `.specify/specs/129-docs-evidence-gate/requirements.md`（20 FR / 10 SC，Clarifications 7 行已回写）
**Bundle**: `.specify/specs/129-docs-evidence-gate/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-16

## 共享交付根（declared delivery roots）

本线在共享根上的交付文件（repo-relative，每路径计 1）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `scripts/python/doc-consistency-check.py` | modify | evidence 面：行内代码散文视图 + untracked `HEAD` 基线 + pointer-only 基线跳过 |
| `skills/external/create-docs/scripts/docs-utils.py` | modify | validate `--baseline` 分类读数 + `--action update-baseline` 生命周期 + 旗标入词表 |
| `shared/workflow/expression-gates.md` | modify | 四条规则句 owner + 结构算子两行基线调用接线 + 结构面机制句对齐 |
| `skills/external/create-docs/references/engine-invocations.md` | modify | § Validate：基线存储形态、旗标、输出与生命周期文档 |
| `tests/contract/test_docs_evidence_gate.py` | create | 新守卫：C-25 八类用例（SC-001…SC-008、SC-010） |

非共享根（不参与 overlap 比较）：四个 `.specify/` 镜像、`.specify/specs/129-docs-evidence-gate/` 规格子树、
`.specify/features/129-docs-evidence-gate.md` 与 `.specify/features.md`。

## 镜像映射（two hats）

注：三个镜像对子承载四份触达文件——`skills/external → .specify/skills` 扁平对子含 `scripts/docs-utils.py` 与 `references/engine-invocations.md` 两份；`requirements.md` § 现状锚点所称「三份」指本线 Input 具名的三份原测文件，本 plan 按 FR-016「及随技能/共享分发的引用文档」将第四份纳入同一对子。

**Baseline（编辑前，2026-12-16 实测，M-02）**：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；
`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540 files）、
`skills/internal/ == .specify/skills/internal/`（163 files）、`agents/ == .specify/agents/templates/`（20 files）、
`scripts/ == .specify/scripts/`（140 files）、`shared/ == .specify/shared/`（140 files）均 byte-identical，
六条 projection 检查 ok。判据为**本 spec 触及的镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `scripts/python/doc-consistency-check.py` | `.specify/scripts/python/doc-consistency-check.py`（pair `scripts → .specify/scripts`，strict） | `sync-mirrors.py --write` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `skills/external/create-docs/scripts/docs-utils.py` | `.specify/skills/create-docs/scripts/docs-utils.py`（pair `skills/external → .specify/skills`，扁平） | 同上 | 同上 |
| `shared/workflow/expression-gates.md` | `.specify/shared/workflow/expression-gates.md`（pair `shared → .specify/shared`） | 同上 | 同上 |
| `skills/external/create-docs/references/engine-invocations.md` | `.specify/skills/create-docs/references/engine-invocations.md`（扁平） | 同上 | 同上 |
| 规格子树、测试面、注册表、`docs/.speckit/validate-baseline.json`（消费项目声明） | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## FR → 条款映射（20 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-28 | `contracts/dual-identity-and-guards.contract.md` |
| FR-002 | C-01, C-02, C-17 | `contracts/evidence-face.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-003 | C-02 | `contracts/evidence-face.contract.md` |
| FR-004 | C-04, C-17 | `contracts/evidence-face.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-005 | C-04, C-07, C-17 | `contracts/evidence-face.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-006 | C-03, C-05, C-18 | `contracts/evidence-face.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-007 | C-03, C-05, C-18 | `contracts/evidence-face.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-008 | C-10, C-11, C-13 | `contracts/validate-baseline.contract.md` |
| FR-009 | C-09, C-11, C-13, C-20 | `contracts/validate-baseline.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-010 | C-10, C-12, C-14 | `contracts/validate-baseline.contract.md` |
| FR-011 | C-10, C-12, C-13, C-15, C-16 | `contracts/validate-baseline.contract.md` |
| FR-012 | C-17, C-18, C-19, C-20, C-21 | `contracts/expression-gates-wiring.contract.md` |
| FR-013 | C-19, C-25 | `contracts/expression-gates-wiring.contract.md`、`contracts/dual-identity-and-guards.contract.md` |
| FR-014 | C-09, C-17, C-18, C-20, C-22 | `contracts/validate-baseline.contract.md`、`contracts/expression-gates-wiring.contract.md` |
| FR-015 | C-02, C-06, C-08, C-16, C-22, C-27 | `contracts/evidence-face.contract.md`、`contracts/validate-baseline.contract.md`、`contracts/expression-gates-wiring.contract.md`、`contracts/dual-identity-and-guards.contract.md` |
| FR-016 | C-23, C-24 | `contracts/dual-identity-and-guards.contract.md` |
| FR-017 | C-25, C-26 | `contracts/dual-identity-and-guards.contract.md` |
| FR-018 | C-06, C-15, C-24, C-27 | `contracts/evidence-face.contract.md`、`contracts/validate-baseline.contract.md`、`contracts/dual-identity-and-guards.contract.md` |
| FR-019 | C-08, C-16, C-28 | `contracts/evidence-face.contract.md`、`contracts/validate-baseline.contract.md`、`contracts/dual-identity-and-guards.contract.md` |
| FR-020 | C-28 | `contracts/dual-identity-and-guards.contract.md` |

## SC → 证据映射（10 行）

| SC | 条款 | 证据形式（implement 后落入 `test-evidence/` 与守卫输出） |
|----|------|------------------------------------------------------|
| SC-001 | C-01, C-02, C-25(a) | 行内代码标记红/绿 fixture（单/多反引号、source 内反引号） |
| SC-002 | C-04, C-07, C-25(b) | untracked 新鲜/过期/非 git/unborn fixture 的 faces/findings/degradations/退出码 |
| SC-003 | C-03, C-05, C-18, C-25(c) | 提交序列日志 + 三次 evidence 读数（content → pointer-only → content） |
| SC-004 | C-09…C-16, C-25(d) | validate 基线分类/生命周期/畸形/缺省场景 JSON 与退出码 |
| SC-005 | C-19, C-25(e) | gate-then-commit 端到端场景测试分步输出 |
| SC-006 | C-06, C-15, C-26, C-27 | CLI 契约守卫输出 + 既有测试模块输出与基线 `comm -13` |
| SC-007 | C-17…C-22 | 定义点检索计数输出 + 指针解析 + 算子表守卫输出 |
| SC-008 | C-23, C-24 | `sync-mirrors.py --check` 输出 + `cmp` + 双形态执行输出 |
| SC-009 | C-28 | `test-evidence/verbatim-check.txt`（requirements 阶段已落；**Input** 逐字子串） |
| SC-010 | C-22, C-26, C-28 | 相对 `3152eaa21` 的变更集清单与 EAS 归类 + 结构化搜索读数 |

## 跨特性边界（5 行）

| 候选 Feature | Status | 本线边界 |
|--------------|--------|----------|
| `037` Docs Command | Implemented | 只修正 validate 动作并新增基线机制；既有动作/收敛循环/审计不重写 |
| `069` 执行/表达二元分类与文档型 SDD 同构 | Implemented | 只在 owner 补规则句与接线；六面封闭集、算子 id、阶段集合不变 |
| `077` 项目文档的 SDD 接入 | Ready for Review | 只改 `expression-gates.md` 两行算子接线；不新增阶段/算子 |
| `124` Documentation Pattern Discipline | Ready for Review | 正交：内容/索引纪律不改 |
| `125` Gitignore Discipline | Ready for Review | 正交：忽略纪律不改；本线不触碰其载体 |

## 注册表 / 生命周期

- Feature 129 行（`.specify/features.md`）状态在本 plan 阶段由 `Draft` 推进为 `Planned`（Last Updated 同步追加 plan 读数）；
  `.specify/features/129-docs-evidence-gate.md` 状态同步 `Planned`、`## Planned Delivery` 指向 `plan.md` § Expected Artifact Set 与 § Fact Impact Sweep。
- 状态上限 `Planned`；`Implemented` 归 `/speckit.implement`。
