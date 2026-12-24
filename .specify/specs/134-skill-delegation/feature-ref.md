# Feature Reference: 134-skill-delegation（Skill Delegation / 技能委派）

**Feature ID**: 134
**Feature Name**: Skill Delegation（技能委派）
**Spec**: `.specify/specs/134-skill-delegation/requirements.md`（34 FR / 10 SC / 15 shared strings / 16 Assumptions；Clarifications 11 条已写回）
**Bundle**: `.specify/specs/134-skill-delegation/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（4 文件 60 条款 C-01…C-60）+ `quickstart.md`
**Date**: 2026-12-21

## 1. 绑定关系（clarify 2026-12-21 已裁定，本阶段沿用）

- 独立 Feature 134（`Skill Delegation（技能委派）`），不改绑既有 Feature（Q-01 resolved；候选 013/019/027/028/058/060/083/095/096/122/123/131 均不拥有本范围）；plan 阶段状态迁移 `Draft → Planned`（两载体：`.specify/features.md` 134 行与 `.specify/features/134-skill-delegation.md`）；`/speckit.plan` MUST NOT 落 `Implemented`。
- 语义关系：引用 owner 028 Feedback / 058 sdd-loop-driver / 095 Super Agent Role / 122 Super↔Sub Channel / 083 skill-reference / 013 Skills Command / 019 Agents Command / 027 Team Management / 060 decompose-subagent-dispatch / 096 Observer / 123 Commission Fidelity；与 131 Pre-Action Structure Review 的边界是「不改写其 owner 文档、不依赖其未落地 `delegation-reuse carrier`」（A-09/Q-04）。各关系均为引用/边界关系，不合并、不改绑、不新建第二机制。

## 2. 共享交付根（declared delivery roots；overlap-check 的输入集）

本特性在共享根（`skills/`、`shared/`、`scripts/`、`templates/`、`docs/`）上的交付文件（repo-relative；镜像副本列于 § 3，不重复计入声明根）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `shared/definitions/skill-delegation-definitions.md` | create | 技能委派概念唯一 owner（定义/责任、12 行相邻边界表、superagent 关系、两形态与选择判据、输入/输出契约边界、递归嵌套规则、声明语义与动态触发、只读检查规则、后处理归属、接线面） |
| `shared/declarations/facts/skill-delegation.yaml` | create | 唯一最小声明事实（`kind: mapping`；finding_labels / declaration_grammar / driver_loop_targets / execution_context_verbs / audit_exclusion_markers） |
| `shared/declarations/contract.yaml` | modify | 末尾 append-only 追加 `skill-delegation: shared/declarations/facts/skill-delegation.yaml` |
| `scripts/python/skill-delegation-check.py` | create | 只读确定性校验/审计器（`--action check [--repo] [--format text|json]`；0/1/2；零写盘） |
| `shared/definitions/subagent-definitions.md` | modify | 仅 § Dispatch-Time Governance Obligation 追加 A-08 allowance 句（原三禁逐字保留） |
| `shared/definitions/framework-map.md` | modify | +3 登记行（owner doc / fact / checker），客户端中性 |
| `templates/skills-template.md` | modify | 注释指针登记可选 `## Delegation Declaration`；无活动声明节 |
| `scripts/bash/create-new-skill.sh` | modify | 头部注释指针登记；脚手架缺省无声明；不改 `--help`/`--json` 契约 |
| `templates/skills.md` | modify | `## Creating & improving` 增 1 指针句（双写 `.specify/skills.md`，镜像 `.specify/templates/skills.md`） |
| `skills/external/create-skills/SKILL.md` | modify | Workflow 增声明判定/登记指针（保持 stateful 锚点与 exact-one 引用计数） |
| `skills/external/create-skills/references/skill-creation-quality-checklist.md` | modify | 质量清单增声明判定项（+镜像） |
| `skills/external/improve-skills/SKILL.md` | modify | Workflow / `## Quality Checklist` 增「委派关系变化同批更新声明」指针 |
| `skills/internal/run-skills/SKILL.md` | modify | Workflow/ Boundaries 增委派契约与声明指针（保留异常行/STATE-SYNC 转述义务） |
| `skills/internal/run-agent/SKILL.md` | modify | anti-nesting 块同步 allowance 句 + 派发治理接受 `isolated-subagent` 委派载荷边界 |
| `skills/internal/manage-instructions/SKILL.md` | modify | 回填 `## Delegation Declaration`（`memory-recall` / `memory-record`） |
| `skills/internal/manage-todo/SKILL.md` | modify | 回填 `## Delegation Declaration`（`memory-recall` / `memory-record`） |
| `skills/internal/research-feature/SKILL.md` | modify | 回填 `## Delegation Declaration`（`study-code`） |
| `skills/external/sdd-loop-driver/SKILL.md` | modify | 回填 `## Delegation Declaration`（`create-agent` / `run-agent`） |
| `skills/external/sdd-project-setup/SKILL.md` | modify | 回填 `## Delegation Declaration`（`run-agent`） |
| `skills/external/sdd-house-keeping/SKILL.md` | modify | 回填 `## Delegation Declaration`（`run-agent`） |
| `skills/external/humanize-conclusion/SKILL.md` | modify | 回填 `## Delegation Declaration`（`run-agent`） |
| `skills/external/coaching-skills/SKILL.md` | modify | 回填 `## Delegation Declaration`（`improve-skills`） |
| `docs/reference/skills/specification.md` | modify | `## How this project uses the format` 增 1 指针段（owner/声明面/检查器） |

非共享根（不参与 overlap 比较）：各 `.specify/` 镜像（§ 3）、`.specify/specs/134-skill-delegation/` 规格子树（含 `test-evidence/`）、`.specify/features/134-skill-delegation.md` 与 `.specify/features.md` 134 行、`tests/contract/` 与 `tests/integration/` 下的新守卫模块与 6 个重钉的既有测试文件（§ 6 与 plan § Expected Artifact Set）。

## 3. 镜像映射（two hats）

**Baseline（编辑前，2026-12-21 实测，见 `test-evidence/research-measurements.txt`）**：`python3 scripts/python/sync-mirrors.py --check` → rc 0；`templates/` 23 / `skills/external` 540 / `skills/internal` 163 / `agents/` 20 / `scripts/` 144 / `shared/` 148 个条目均 byte-identical；6 条 projection ok。判据为**本 spec 触及的镜像对无 NEW drift**（不写预写的绝对通过断言）。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `shared/definitions/skill-delegation-definitions.md` | `.specify/shared/definitions/skill-delegation-definitions.md`（pair `shared → .specify/shared`） | `sync-mirrors.py --write` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/skill-delegation.yaml` | `.specify/shared/declarations/facts/skill-delegation.yaml`（同上） | 同上 | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml`（同上） | 同上 | 同上 |
| `shared/definitions/subagent-definitions.md`、`shared/definitions/framework-map.md` | `.specify/shared/definitions/{subagent-definitions,framework-map}.md`（同上） | 同上 | 同上 |
| `scripts/python/skill-delegation-check.py` | `.specify/scripts/python/skill-delegation-check.py`（pair `scripts → .specify/scripts`，strict） | 同上 | 同上；不得进入 projection 例外 |
| `scripts/bash/create-new-skill.sh` | `.specify/scripts/bash/create-new-skill.sh`（同上） | 同上 | 同上 |
| `templates/skills-template.md` | `.specify/templates/skills-template.md`（pair `templates → .specify/templates`） | 同上 | 同上 |
| `templates/skills.md`（镜像面） | `.specify/templates/skills.md`（pair `templates → .specify/templates`） | `sync-mirrors.py --write --only templates` | `--check --only templates` 无新增漂移；`cmp` 逐字节一致 |
| `templates/skills.md`（手动双写面） | `.specify/skills.md`（generator 仅缺文件时创建，本仓为**手动双写**；057 教训分列两行） | 手动双写 | `cmp templates/skills.md .specify/skills.md` 逐字节一致；`test_run_skills_wiring.py::test_c4` 双写断言通过 |
| `skills/external/{create-skills,improve-skills,sdd-loop-driver,sdd-project-setup,sdd-house-keeping,humanize-conclusion,coaching-skills}/…` 与 `skills/internal/{manage-instructions,manage-todo,research-feature,run-skills,run-agent}/…` | `.specify/skills/...` 与 `.specify/skills/internal/...` 对应投影（pair `skills/external → .specify/skills` 扁平、`skills/internal → .specify/skills/internal`） | 同上 | 同上；`test_sdd_loop_driver_skill.py::test_c18` 等 MIRROR_FILES 断言通过 |
| `docs/`、`tests/`、规格子树、注册表 | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## 4. FR → 条款映射（34 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-12, C-58 | `contracts/owner-and-boundaries.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-002 | C-01, C-02, C-03, C-04, C-05 | `contracts/owner-and-boundaries.contract.md` |
| FR-003 | C-02 | `contracts/owner-and-boundaries.contract.md` |
| FR-004 | C-03 | `contracts/owner-and-boundaries.contract.md` |
| FR-005 | C-04, C-24 | `contracts/owner-and-boundaries.contract.md`、`contracts/forms-and-contracts.contract.md` |
| FR-006 | C-13 | `contracts/forms-and-contracts.contract.md` |
| FR-007 | C-14 | `contracts/forms-and-contracts.contract.md` |
| FR-008 | C-15 | `contracts/forms-and-contracts.contract.md` |
| FR-009 | C-16 | `contracts/forms-and-contracts.contract.md` |
| FR-010 | C-17, C-24 | `contracts/forms-and-contracts.contract.md` |
| FR-011 | C-18, C-20 | `contracts/forms-and-contracts.contract.md` |
| FR-012 | C-19, C-54 | `contracts/forms-and-contracts.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-013 | C-21 | `contracts/forms-and-contracts.contract.md` |
| FR-014 | C-22 | `contracts/forms-and-contracts.contract.md` |
| FR-015 | C-23 | `contracts/forms-and-contracts.contract.md` |
| FR-016 | C-25 | `contracts/recursion-and-declaration.contract.md` |
| FR-017 | C-26, C-43 | `contracts/recursion-and-declaration.contract.md` |
| FR-018 | C-27, C-43 | `contracts/recursion-and-declaration.contract.md` |
| FR-019 | C-28 | `contracts/recursion-and-declaration.contract.md` |
| FR-020 | C-29 | `contracts/recursion-and-declaration.contract.md` |
| FR-021 | C-30, C-48 | `contracts/recursion-and-declaration.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-022 | C-31 | `contracts/recursion-and-declaration.contract.md` |
| FR-023 | C-32, C-33 | `contracts/recursion-and-declaration.contract.md` |
| FR-024 | C-33, C-35 | `contracts/recursion-and-declaration.contract.md` |
| FR-025 | C-34, C-36, C-37, C-38, C-39, C-40, C-41, C-42, C-43, C-44 | `contracts/recursion-and-declaration.contract.md` |
| FR-026 | C-46, C-47, C-48, C-60 | `contracts/postprocessing-and-delivery.contract.md` |
| FR-027 | C-24, C-49 | `contracts/forms-and-contracts.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-028 | C-50 | `contracts/postprocessing-and-delivery.contract.md` |
| FR-029 | C-51 | `contracts/postprocessing-and-delivery.contract.md` |
| FR-030 | C-52 | `contracts/postprocessing-and-delivery.contract.md` |
| FR-031 | C-53 | `contracts/postprocessing-and-delivery.contract.md` |
| FR-032 | C-05, C-07, C-08, C-09, C-10, C-45, C-54, C-57, C-60 | `contracts/owner-and-boundaries.contract.md`、`contracts/recursion-and-declaration.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-033 | C-11, C-55, C-56 | `contracts/owner-and-boundaries.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |
| FR-034 | C-06, C-10, C-54, C-58, C-59 | `contracts/owner-and-boundaries.contract.md`、`contracts/postprocessing-and-delivery.contract.md` |

## 5. SC → 证据映射（10 行）

| SC | 条款 | 证据形式（implement 后落 `test-evidence/` 与守卫输出） |
|----|------|--------------------------------------------------------|
| SC-001 | C-01…C-06, C-11 | owner 文档章节/边界表定位与守卫输出（`test_skill_delegation_owner_contract.py`）；既有 owner 未改 diff 与第二定义点检索 |
| SC-002 | C-13…C-17, C-24 | 形态选择矩阵夹具与闭集/拒绝断言、等价差异矩阵逐项断言（`test_skill_delegation_owner_contract.py`） |
| SC-003 | C-18…C-23 | 输入字段映射表、回传必填项/缺项不消费不补填夹具、失败传播与内联保留断言（owner contract 守卫） |
| SC-004 | C-32…C-44, C-46…C-48 | 检查器 CLI/退出码/零写/确定性、七类 finding 红夹具、排除 (a)…(g) 夹具、回填 8 技能后真实树 exit 0、模板/脚手架缺省、接入面与镜像守卫输出 |
| SC-005 | C-25…C-31 | owner 文档链/环/深度/预算/写域规则断言；`subagent-definitions.md` additive diff 与 run-agent 同步断言；nested SDD 正交断言 |
| SC-006 | C-24, C-49…C-53 | 既有引擎隔离 store 读数（共享 run id / 异 unit_id / `duplicate: true` / `simple-unit` / `--feature` / `--feature-id`）与 `WRAPUP-DEFERRED`/STATE-SYNC 文档指针断言（`test_skill_delegation_postprocessing.py`） |
| SC-007 | C-09, C-10, C-45, C-54, C-57, C-59 | 变更集路径归类与结构化搜索（无第二机制/存储/注册表/运行时/调度器/队列/依赖/未登记目录）；131 owner 字节未改；`sync-mirrors.py --check` 零新增漂移 |
| SC-008 | C-55, C-56 | 唯一入口 `run-tests.sh` 守卫输出、两项变异演练红跑记录（`test-evidence/mutation-drills.txt`）、冻结失败名基线 `comm -13` 为空、6 个 pinned-test 同趟重钉披露 |
| SC-009 | C-07, C-08, C-60 | owner/fact/checker/subagent-definitions/framework-map/模板/指南 源↔镜像 `cmp` 与 `--check`；指针检索（framework-map 行、skills.md、docs 页）；无新增常驻 instructions 节 |
| SC-010 | C-12, C-58 | `test-evidence/verbatim-check.txt`（`**Input**` 278 chars + SHA-256 持久化快照）、`test-evidence/eas-snapshot-896b3f05d.txt`（EAS 69 成员快照）、`test-evidence/dirty-file-baseline.txt` 与相对 feature base 的变更集归类读数（允许集外路径 0、禁止项 0、无 push） |

## 6. 同趟守卫与 pinned-test 披露（EAS 成员）

- 新增 4 个守卫模块：`tests/contract/test_skill_delegation_owner_contract.py`、`tests/contract/test_skill_delegation_validator_contract.py`、`tests/contract/test_skill_delegation_surfaces_contract.py`、`tests/integration/test_skill_delegation_postprocessing.py`。
- 既有 6 个测试文件同趟重钉/扩展（不削弱断言）：`tests/contract/test_sdd_loop_driver_skill.py`、`tests/contract/test_non_regression_070.py`、`tests/contract/test_sdd_project_setup_skill.py`、`tests/contract/test_sdd_house_keeping_skill.py`、`tests/contract/test_declaration_facts.py`、`tests/contract/test_structure_review_declarations.py`。
- Fact Impact Sweep `affected` 集合 = 上述 6 个文件（详见 `plan.md` § Fact Impact Sweep）；其余命中均为 `coincidental` 或零命中。

## 7. 生命周期载体与登记规则

- **Lifecycle target**: `.specify/features/134-skill-delegation.md`（详情）与 `.specify/features.md` 134 行（索引）。登记规则 owner：`.specify/shared/workflow/feature-integration.md` § Feature Binding Rules / Status State Machine。
- 本 plan 阶段：两载体同步 `Draft → Planned`（状态迁移由 `/speckit.plan` 拥有，MUST NOT 落 `Implemented`）；更新 `Last Updated`，并在详情 `## Latest Review`/`## Key Changes` 记录 plan 阶段设计 bundle 与门读数；`Total Features` 计数不变（134 行已存在）。

## 8. Overlap adjudication（declared delivery roots 与既有特性实际交付面）

**Reading（2026-12-21 实测，`test-evidence/overlap-plan.json`，命令 `python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/134-skill-delegation --repo .`）**：`decision=overlap`、`checked_specs=115`、`current_paths=23`、`overlaps=180`（`same-path` 147 / `nested-path` 33，涉及 54 个既有特性）；exit 1。

**Adjudication（逐类裁定，全部接受为既有 owner 面编辑，不撤销声明、不主张第二交付面）**：

1. **三个新增共享根文件**（`shared/definitions/skill-delegation-definitions.md`、`shared/declarations/facts/skill-delegation.yaml`、`scripts/python/skill-delegation-check.py`）：**零 `same-path` 重叠**；仅 11 条 `nested-path` 重叠，均因既有特性把所在父目录（`scripts/python`、`shared/declarations`、`shared/declarations/facts`、`shared/definitions`）登记为其交付面所致——父目录级声明不构成文件所有权冲突，新增文件由本特性首次创建。
2. **20 个既有共享根文件编辑**（`shared/definitions/subagent-definitions.md`、`shared/definitions/framework-map.md`、`shared/declarations/contract.yaml`、`templates/skills-template.md`、`templates/skills.md`、`scripts/bash/create-new-skill.sh`、`docs/reference/skills/specification.md` 与 13 个技能 `SKILL.md`/清单）：`same-path` 147 条全部落在这些既有文件上，源于历史各特性曾交付同一文件（如 `framework-map.md` 18、`contract.yaml` 5、`subagent-definitions.md` 11）。本特性的改动仅为 FR-032 允许的最小指针式接线 / additive 边界句 / append-only 登记 / 8 技能声明回填（C-47 插入 `## Delegation Declaration` 节）；文件所有权仍归既有 owner 特性，本特性只增量编辑同一共享面，无并发写冲突（本线为唯一在途写线，历史特性已收束）。
3. **结论**：重叠全部为预期且已裁定；不修改声明集合；`plan.md` § Decision Tensions 与此裁决一致（无第二交付面）。**复核规则**：implement 阶段的变更集必须 ⊆ `requirements.md` SC-010 的允许差异集（单一公式与 EAS 快照见 SC-010；不扩大既有文件编辑面）。


