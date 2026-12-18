# Feature Reference: 132-pinning-audit（Pinning Audit / 钉住审计）

**Feature ID**: 132
**Feature Name**: Pinning Audit（钉住审计）
**Spec**: `.specify/specs/132-pinning-audit/requirements.md`（20 FR / 10 SC / 8 shared strings / 10 Clarifications；`**Input**` 逐字承载 brief §1.1）
**Bundle**: `.specify/specs/132-pinning-audit/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Bound Feature**: Feature 120 Pinning Methodology（钉住方法论）— evolution spec（2026-12-18 clarify 绑定；120 状态保持 `Ready for Review`，不回退）
**Date**: 2026-12-18

## 共享交付根（declared delivery roots）

本线在共享根上的交付文件（repo-relative，每路径计 1；含同趟扩展的既有守卫）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `scripts/python/pin-audit.py` | create | 只读确定性 pin audit 引擎（[[STR-001]]）：CLI、扫描面、声明解析、locator、强调组、预算委派、四态退出码 |
| `shared/declarations/facts/pinning-declaration-kinds.yaml` | create | closed-set：`pin` / `emphasis`（[[STR-005]]） |
| `shared/declarations/facts/pinning-forms.yaml` | create | closed-set：`pointer` / `inline`（[[STR-006]]） |
| `shared/declarations/facts/pinning-finding-labels.yaml` | create | closed-set：10 个 finding 标签（[[STR-007]]） |
| `shared/declarations/facts/pinning-scan-surface.yaml` | create | mapping：[[STR-003]]、3 族、instruction 面、3 排除、5 不可观测面（[[STR-004]]） |
| `shared/declarations/contract.yaml` | modify | 末尾 append-only 追加 4 个 flat-key 登记键（不改既有键与 `registered_facts`） |
| `shared/definitions/pinning-definitions.md` | modify | 120 owner 页新增第 12 面「审计声明与语义」+ 语义节（语法/键/locator/主题/标签/边界/两轴区分）；既有三表与计量单位不变 |
| `shared/definitions/framework-map.md` | modify | 新增引擎 1 行 + 四份事实各 1 行；owner-page 行同行补注 |
| `templates/commands/plan.md` | modify | `## Skill Delegation` 内 `- **Outputs**:` 之后新增 `- **Pinning (author side)**:` 指针条目 |
| `templates/commands/implement.md` | modify | 同锚点新增 `- **Pinning (consumer side)**:` 指针条目 |
| `tests/contract/test_pin_audit_engine.py` | create | 新守卫：引擎 CLI / 语法 / locator / 强调组 / 预算 / 退出码 / 确定性 / 只读 / 事实失配 / 扫描面 |
| `tests/contract/test_pin_audit_declarations.py` | create | 新守卫：四份事实 + contract.yaml 登记 + declaration_reader + 漂移反例 |
| `tests/contract/test_pin_audit_owner.py` | create | 新守卫：owner 页新语义面、两轴区分、两传感器边界、既有闭集不回退、109 字节差零 |
| `tests/contract/test_pin_audit_wiring.py` | create | 新守卫：模板接线锚点、per-tool 副本、framework-map 行、镜像无新增漂移 |
| `tests/integration/test_pinning_audit_init.py` | create | 新集成守卫：fresh init 分发引擎 / 事实 / 更新文档 / 命令副本 + 空声明树 exit 0 |
| `tests/contract/test_pinning_owner_page.py` | modify | 同趟扩展：`FACES` 元组 + `len(FACES) == 11` → `12`（既有 11 面断言保持） |
| `tests/contract/test_declaration_facts.py` | modify | 同趟扩展：允许键集合并入 `POST_132_FACT_KEYS`（既有断言保持） |

非共享根（不参与 overlap 比较）：各 `.specify/` 镜像（见下）、`.specify/specs/132-pinning-audit/` 规格子树（含 `test-evidence/`）、`.specify/features/132-pinning-audit.md` 与 `.specify/features.md`。

## 镜像映射（two hats）

**Baseline（编辑前，2026-12-18 实测，research M-02/M-03）**：`python3 scripts/python/sync-mirrors.py --check` → rc 0；
`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540 files）、`skills/internal/ == .specify/skills/internal/`（163 files）、`agents/ == .specify/agents/templates/`（20 files）、`scripts/ == .specify/scripts/`（141 files）、`shared/ == .specify/shared/`（140 files）均 byte-identical，6 条 projection ok；`regen-command-copies.py --check` rc 0。
判据为**本 spec 触及的镜像 / 副本对无 NEW drift**；不写预写的绝对通过断言。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `scripts/python/pin-audit.py` | `.specify/scripts/python/pin-audit.py`（pair `scripts → .specify/scripts`，strict） | `sync-mirrors.py --write` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/pinning-{declaration-kinds,forms,finding-labels,scan-surface}.yaml`（4） | `.specify/shared/declarations/facts/pinning-*.yaml`（4；pair `shared → .specify/shared`） | 同上 | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml` | 同上 | 同上 |
| `shared/definitions/pinning-definitions.md` | `.specify/shared/definitions/pinning-definitions.md` | 同上 | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md` | 同上 | 同上 |
| `templates/commands/plan.md`、`templates/commands/implement.md` | `.claude/commands/speckit.{plan,implement}.md`；`.github/prompts/speckit.{plan,implement}.prompt.md`；`.qoder/commands/speckit.{plan,implement}.md`；`.opencode/command/speckit.{plan,implement}.md`（8 文件；per-tool copies via `regen-command-copies.py`；NO `.specify/templates/commands/` mirror — retired） | `regen-command-copies.py` | `--check` 零漂移；副本含新增接线行 |
| `tests/`、规格子树、`.specify/features/132-pinning-audit.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | — | 登记为 no-mirror surfaces |

## FR → 条款映射（20 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-25 | `contracts/owner-and-sensors.contract.md` |
| FR-002 | C-19, C-23, C-25 | `contracts/audit-entry.contract.md`、`contracts/owner-and-sensors.contract.md` |
| FR-003 | C-10, C-11, C-17 | `contracts/audit-entry.contract.md` |
| FR-004 | C-12, C-20 | `contracts/audit-entry.contract.md` |
| FR-005 | C-01, C-02 | `contracts/declaration-and-emphasis.contract.md` |
| FR-006 | C-03, C-13, C-16 | `contracts/declaration-and-emphasis.contract.md`、`contracts/audit-entry.contract.md` |
| FR-007 | C-05, C-06, C-07, C-08 | `contracts/declaration-and-emphasis.contract.md` |
| FR-008 | C-09 | `contracts/declaration-and-emphasis.contract.md` |
| FR-009 | C-13, C-14, C-15, C-16, C-18 | `contracts/audit-entry.contract.md` |
| FR-010 | C-11, C-31 | `contracts/audit-entry.contract.md`、`contracts/wiring-and-distribution.contract.md` |
| FR-011 | C-04, C-13, C-20, C-27 | `contracts/declaration-and-emphasis.contract.md`、`contracts/audit-entry.contract.md`、`contracts/wiring-and-distribution.contract.md` |
| FR-012 | C-12, C-20, C-27 | `contracts/audit-entry.contract.md`、`contracts/wiring-and-distribution.contract.md` |
| FR-013 | C-21, C-22 | `contracts/owner-and-sensors.contract.md` |
| FR-014 | C-14, C-18, C-19, C-22, C-23, C-24 | `contracts/audit-entry.contract.md`、`contracts/owner-and-sensors.contract.md` |
| FR-015 | C-28 | `contracts/wiring-and-distribution.contract.md` |
| FR-016 | C-29 | `contracts/wiring-and-distribution.contract.md` |
| FR-017 | C-30 | `contracts/wiring-and-distribution.contract.md` |
| FR-018 | C-25, C-26, C-32 | `contracts/owner-and-sensors.contract.md`、`contracts/wiring-and-distribution.contract.md` |
| FR-019 | C-31, C-32 | `contracts/wiring-and-distribution.contract.md` |
| FR-020 | C-25, C-33 | `contracts/owner-and-sensors.contract.md`、`contracts/wiring-and-distribution.contract.md` |

## SC → 证据映射（10 行）

| SC | 条款 | 证据形式（implement 后落入 `test-evidence/` 与守卫输出） |
|----|------|------------------------------------------------------|
| SC-001 | C-10…C-18 | `tests/contract/test_pin_audit_engine.py`（CLI / JSON 键 / 排序 / 双跑一致 / 只读零写盘 / 四态退出 / 扫描面）输出 |
| SC-002 | C-04, C-20, C-27 | `tests/contract/test_pin_audit_declarations.py`（declaration_reader 读取、登记、漂移与退出 2 反例）输出 |
| SC-003 | C-01…C-08, C-13 | `tests/contract/test_pin_audit_engine.py`（语法 / locator / 强调组 / 10 标签红绿矩阵）输出 |
| SC-004 | C-09 | `tests/contract/test_pin_audit_engine.py`（三族预算与 exception 类 fixture）输出 |
| SC-005 | C-21, C-22, C-23, C-24 | `tests/contract/test_pin_audit_owner.py` + 既有 `test_pinning_owner_page.py` / `test_pinning_distribution.py`（不削弱）输出；109 基线字节差零 |
| SC-006 | C-28, C-29, C-30 | `tests/contract/test_pin_audit_wiring.py` + `tests/integration/test_pinning_audit_init.py`；`sync-mirrors.py --check` / `regen-command-copies.py --check` 输出 |
| SC-007 | C-31, C-32 | 经 `scripts/bash/run-tests.sh` 的新增与既有相关测试输出、基线失败名 `comm -13`、`script-interface-check.py` 输出 |
| SC-008 | C-25 | `test-evidence/verbatim-check.txt`（requirements `**Input**` 逐字比对，已存在） |
| SC-009 | C-25, C-33 | 相对 feature base `3ee961a171565325fbab611b25f612746aa9c0ed` 的变更集归类记录、结构不变量与搜索读数 |
| SC-010 | C-33 | `test-evidence/` requirements 六项证据与 `requirements.jsonl`、plan 阶段证据（`plan-gates.txt` / `plan-audit.md` / `plan.jsonl`） |

## 跨特性边界

| 相邻 Feature / 机制 | 关系 | 本特性行为 |
|---------------------|------|------------|
| Feature 120 Pinning Methodology（钉住方法论） | 绑定父特性（evolution spec） | 只补全其载体族审计机械面；120 状态保持 `Ready for Review`；既有三张闭集表、计量单位与既有守卫不回退 |
| Feature 109 Prompt Adherence（提示遵从度评价） | 两传感器边界 | 不改其 owner 文档、引擎与 5 份事实（零字节差）；静态披露读数不表述运行时遵从 |
| Feature 084 / 声明层（harness triple） | 声明事实宿主 | 四事实经 `declaration_reader.py` 读取并在 `contract.yaml` 追加登记；不改层契约 |
| Feature 119 gate batch / `pre-analyze-check.py` | 阶段门 | 契约采用 `- **C-NN** (title):` 形态（clause-form 可提取）；plan 阶段门读数记录于 `test-evidence/plan-gates.txt` |
| Feature 120 既有守卫同趟扩展（`test_pinning_owner_page.py`）与 094 声明层守卫（`test_declaration_facts.py`） | 回归边界 | 仅同趟扩展受影响的 `FACES` 计数（120 owner 页守卫）与允许键集合（094 声明层守卫）；`test_pinning_distribution.py` 等既有基线红项不新增失败名 |

## 注册与生命周期

- Feature 132 注册行（`.specify/features.md`）与详情（`.specify/features/132-pinning-audit.md`）在本阶段 `Draft → Planned`；`Total Features` 保持 124 不变。
- 状态机 owner：`.specify/shared/workflow/feature-integration.md` § Status State Machine；`/speckit.plan` 不得落 `Implemented`（归 `/speckit.implement`）。
- 无新 `/speckit.*` 命令、无守护进程、无第二注册表 / 存储 / 评分器 / pin 生命周期状态域。
