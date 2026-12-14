# Feature Reference: 125-gitignore-discipline

**Feature ID**: 125
**Feature Name**: Gitignore Discipline（忽略纪律）
**Spec**: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC，clarify 11 条 Clarifications 行已回写）
**Bundle**: `.specify/specs/125-gitignore-discipline/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-14

## 共享交付根（declared delivery roots）

本线在共享根上的交付文件（repo-relative，每路径计 1；`overlap-check.py` 以此声明为比较面）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `templates/constitution-template.md` | modify | 表尾新增 `XXV. Gitignore Discipline (忽略纪律)` 原则块 |
| `templates/instructions-template.md` | modify | 新增顶层 `## Gitignore Discipline (忽略纪律)` 四阶段摘要 + 指针节 |
| `shared/guidelines/gitignore-discipline.md` | create | 规则正文唯一 owner 页（完整四阶段、封闭例外、授权记录、边界） |
| `shared/workflow/artifact-commit-step.md` | modify | `## The step` 暂存步前一行指针（纯加法，既有步骤字节不变） |
| `scripts/python/gitignore-gate.py` | create | 只读确定性门控脚本：`check-ignore` / `classify`，退出码 0/1/2 |
| `skills/internal/manage-constitution/SKILL.md` | modify | `- **MUST include**` 清单新增第 18 条 Gitignore Discipline 条目 |

非共享根（不参与 overlap 比较）：`.specify/constitution.md`、`.specify/instructions.md`、
`.specify/templates/*`、`.specify/shared/*`、`.specify/scripts/python/gitignore-gate.py`、
`.specify/skills/internal/manage-constitution/SKILL.md`（均为镜像或 live 运行时投影）、
`tests/contract/test_gitignore_discipline.py`（新守卫）与四个重钉测试文件、
`.specify/specs/125-gitignore-discipline/` 规格子树、`.specify/features*` 注册表。

## 镜像映射（two hats）

**Baseline（编辑前，2026-12-14 实测，M-06）**：`python3 scripts/python/sync-mirrors.py --check` → rc 0；
`templates/ == .specify/templates/`（23 files）、`shared/ == .specify/shared/`（139 files）、
`scripts/ == .specify/scripts/`（139 files）、`skills/internal/ == .specify/skills/internal/`（163 files）均
byte-identical，六条 projection 检查 ok。判据为**本 spec 触及的镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `templates/constitution-template.md` | `.specify/templates/constitution-template.md`（pair `templates → .specify/templates`，排除 `commands`，lenient） | `sync-mirrors.py --write`（既有脚本，只消费） | `--check` 与基线比无新增漂移；`cmp` 该对逐字节一致 |
| `templates/instructions-template.md` | `.specify/templates/instructions-template.md`（同上） | 同上 | 同上 |
| `shared/guidelines/gitignore-discipline.md` | `.specify/shared/guidelines/gitignore-discipline.md`（pair `shared → .specify/shared`，lenient） | 同上 | 同上 |
| `shared/workflow/artifact-commit-step.md` | `.specify/shared/workflow/artifact-commit-step.md`（同上） | 同上 | 同上 |
| `scripts/python/gitignore-gate.py` | `.specify/scripts/python/gitignore-gate.py`（pair `scripts → .specify/scripts`，strict） | 同上 | 同上；strict 不允许镜像侧存在多余文件 |
| `skills/internal/manage-constitution/SKILL.md` | `.specify/skills/internal/manage-constitution/SKILL.md`（pair `skills/internal → .specify/skills/internal`，lenient，排除 `site`） | 同上 | 同上 |
| `.specify/constitution.md`、`.specify/instructions.md`、`tests/contract/*.py`、规格子树、注册表 | —（无镜像 / 无分发义务；live 与测试面不镜像） | `generate-instructions.sh` 仅用于 live instructions 的按节加法 reconcile | 登记为 no-mirror surfaces；live 由既有生成器刷新 |

## FR → 条款映射（23 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-01 | `contracts/input-and-verbatim.contract.md` |
| FR-002 | C-02, C-03 | `contracts/governance-landing.contract.md` |
| FR-003 | C-02, C-03 | `contracts/governance-landing.contract.md` |
| FR-004 | C-02, C-03, C-16 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-005 | C-04 | `contracts/governance-landing.contract.md` |
| FR-006 | C-04, C-19 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-007 | C-04, C-09, C-19 | `contracts/governance-landing.contract.md` / `contracts/gate-interface.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-008 | C-04, C-10, C-11, C-12, C-22 | `contracts/governance-landing.contract.md` / `contracts/gate-interface.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-009 | C-04, C-16 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-010 | C-05, C-14 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-011 | C-05, C-14, C-17, C-22 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-012 | C-07, C-17, C-19 | `contracts/governance-landing.contract.md` / `contracts/owner-page-rules.contract.md` |
| FR-013 | C-09, C-11, C-20, C-21 | `contracts/gate-interface.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-014 | C-08, C-10, C-11 | `contracts/gate-interface.contract.md` |
| FR-015 | C-12, C-13, C-15, C-21 | `contracts/gate-interface.contract.md` / `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-016 | C-11, C-16, C-21 | `contracts/gate-interface.contract.md` / `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-017 | C-09, C-13, C-16, C-21 | `contracts/gate-interface.contract.md` / `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-018 | C-17, C-23 | `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-019 | C-06, C-07 | `contracts/governance-landing.contract.md` |
| FR-020 | C-02, C-06, C-24 | `contracts/governance-landing.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-021 | C-08, C-13, C-18, C-23 | `contracts/gate-interface.contract.md` / `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-022 | C-18, C-23 | `contracts/owner-page-rules.contract.md` / `contracts/guard-and-wiring.contract.md` |
| FR-023 | C-06, C-07, C-24 | `contracts/governance-landing.contract.md` / `contracts/guard-and-wiring.contract.md` |

## SC → 证据映射（10 行）

| SC | 证据载体 |
|----|----------|
| SC-001 | 守卫结构断言（live/template 原则与四阶段章节、指针解析、owner 定义点计数 = 1）+ 文本定位记录 |
| SC-002 | 守卫红/绿用例 (a)–(e) 输出与退出码；fixture 判定表 |
| SC-003 | 端到端场景用例（创建前拒绝 / 已忽略根允许 / 未声明入暂存拒绝 / 授权放行 / 清理）输出 |
| SC-004 | fresh init fixture 产物清单；`sync-mirrors.py --check` 输出；双落地与 fast-fail 守卫输出 |
| SC-005 | 定义点检索命令与输出；owner 标题不被投影面复制断言；既有 owner 指针解析 |
| SC-006 | 五项例外逐项 fixture 输出（含 dated-record 按 FR-015(3)/C-15(3) owner 定义与 C-23 证据落点类路径族谓词判定）；tracked-ignored 报告；非 git 降级记录 |
| SC-007 | 唯一入口定向运行输出与失败名集合差；`scan-temp-usage.py` / `scan-confirmation-gates.py` 输出；`cmp` |
| SC-008 | `test-evidence/verbatim-check.txt`（requirements 阶段已采集） |
| SC-009 | 变更集清单相对基线 `aaccec31d` 与允许差异集归类记录（比较单元 = Expected Artifact Set 四类 + 证据落点类；允许差异集 = EAS 33 具名成员 ∪ 证据落点类路径族谓词，机械复算；生成器依赖映射仅校验镜像/投影对子集） |
| SC-010 | 结构化搜索输出（零新机制）；`scan-confirmation-gates.py` 相对基线读数；评审记录 |

## 跨特性边界（reference-not-copy）

| 特性 | 关系 | 本线约束 |
|------|------|----------|
| 046 Confirmation Gate Governance | 确认判据 owner | 只按指针接入其判据，不改其正文或清单 |
| 083 Meta-Skill Governance | 机制/策略边界 | 本线规则正文落单一 owner 页；机制/策略切分沿用其边界 |
| 091 Automatic git Close-out | 收口序列与推送边界 | 收口提交同受暂存门控约束；不改其 close-out 正文 |
| 111 General Best Practices | 通用最佳实践内容 | 正交；本线交付规则正文、流程与守卫 |
| 124 Documentation Pattern Discipline | 文档空间内容/索引纪律 | 正交；`124` 管 `docs/` 内容形态与导航，本线管忽略纪律与门控，不改文档空间 |

## 注册与生命周期

- Feature 索引行：`.specify/features.md` 的 `125` 行（本阶段 `Draft → Planned`）；
- 详情文件：`.specify/features/125-gitignore-discipline.md`（同步 plan 事实、`## Planned Delivery` 指针与状态跟踪行）；
- 登记规则 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules。
