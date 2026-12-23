# Feature Reference: 130-mieb-bounded-overdelivery

**Feature ID**: 130
**Feature Name**: MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**Spec**: `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`（29 FR / 11 SC；Clarifications 17 行已回写）
**Bundle**: `.specify/specs/130-mieb-bounded-overdelivery/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/` + `quickstart.md`
**Date**: 2026-12-18

## 共享交付根（declared delivery roots）

本特性在共享根上的声明交付文件（repo-relative，每路径计 1；overlap-check 的输入集）：

| 交付根 | Action | 形态 |
|--------|--------|------|
| `shared/definitions/mieb-definitions.md` | create | MIEB 含义单一 owner（概念、五成员增量集谓词、小步界、裁定上限、非目标、证据门、投影、读数 schema、三判决、降级状态、五边界） |
| `shared/declarations/facts/mieb-activation.yaml` | create | 单一声明事实条目（十一域：判决/状态/类别允许量/度量与阈值/上限/投影字段/class/disposition/三组理由集） |
| `scripts/python/mieb-assessment.py` | create | 确定性只读 context-assessment 引擎（单脚本兼两面报告） |
| `templates/instructions-template.md` | modify | 新增一条 MIEB ambient 常驻节（追加于模板末尾） |
| `scripts/bash/generate-instructions.sh` | modify | 仅预算常量 `INSTRUCTIONS_BUDGET_BYTES` 钉值 + raise record |

非共享根（不参与 overlap 比较，登记为 no-mirror surfaces）：本规格子树
`.specify/specs/130-mieb-bounded-overdelivery/`、`.specify/features/130-mieb-bounded-overdelivery.md`、
`.specify/features.md`（130 行/计数维护）、`tests/contract/test_mieb_*.py` 五个守卫模块、
`tests/fixtures/mieb/` 夹具树、三个被重钉的既有测试文件。

## 镜像映射（two hats）

**Baseline（编辑前，2026-12-18 实测，M-05）**：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；
`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540）、
`skills/internal/ == .specify/skills/internal/`（163）、`agents/ == .specify/agents/templates/`（20）、
`scripts/ == .specify/scripts/`（141，strict）、`shared/ == .specify/shared/`（140）均 byte-identical，
六条 projection 检查 ok。判据为**本 spec 触及的镜像对无 NEW drift**。

| 源（编辑点） | 镜像 / 生成副本（必须同样落位） | 生成器 | 核对 |
|--------------|----------------------------------|--------|------|
| `shared/definitions/mieb-definitions.md`（新） | `.specify/shared/definitions/mieb-definitions.md` | `sync-mirrors.py --write` | `--check` 无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/mieb-activation.yaml`（新） | `.specify/shared/declarations/facts/mieb-activation.yaml` | 同上 | 同上；引擎在两形状下都能经 `declaration_reader` 读到条目 |
| `scripts/python/mieb-assessment.py`（新） | `.specify/scripts/python/mieb-assessment.py`（strict pair） | 同上 | 同上；两副本 `--version` 均作答 |
| `templates/instructions-template.md`（改） | `.specify/templates/instructions-template.md`（pair）；`.specify/instructions.md` 经 `scripts/bash/generate-instructions.sh` 重生成；`AGENTS.md` 等为指向 `.specify/instructions.md` 的符号链接（无独立副本） | `sync-mirrors.py --write` + 生成器 | 节标题在模板与 live 逐字存在；生成器预算报告为判据 |
| `scripts/bash/generate-instructions.sh`（改） | `.specify/scripts/bash/generate-instructions.sh`（**projected** `bash-version-guard` 镜像：源 + 注入块，非逐字节相等） | 同上 | `--check` 该 projection 报告 ok；预算常量两副本同值；raise record 记录实测大小 |

## FR → 条款映射（29 行）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-01, C-47 | `contracts/owner-and-delta-policy.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-002 | C-46（生命周期载体：本条规范 + `.specify/features.md` 130 行 + 详情文件） | `contracts/scenarios-and-guards.contract.md`、`feature-ref.md`、`.specify/features/130-mieb-bounded-overdelivery.md` |
| FR-003 | C-01 | `contracts/owner-and-delta-policy.contract.md` |
| FR-004 | C-02, C-23 | `contracts/owner-and-delta-policy.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-005 | C-03, C-14, C-23, C-44 | `contracts/owner-and-delta-policy.contract.md`、`contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-006 | C-04, C-23 | `contracts/owner-and-delta-policy.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-007 | C-05, C-23, C-44 | `contracts/owner-and-delta-policy.contract.md`、`contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-008 | C-06, C-12, C-24, C-43 | `contracts/owner-and-delta-policy.contract.md`、`contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-009 | C-06, C-15, C-25, C-43 | `contracts/owner-and-delta-policy.contract.md`、`contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-010 | C-11, C-12 | `contracts/declarations-and-projections.contract.md` |
| FR-011 | C-10, C-13, C-15, C-17, C-20 | `contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-012 | C-13, C-14 | `contracts/declarations-and-projections.contract.md` |
| FR-013 | C-13 | `contracts/declarations-and-projections.contract.md` |
| FR-014 | C-15, C-16, C-22, C-28 | `contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-015 | C-16, C-27, C-28 | `contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-016 | C-11, C-20, C-21, C-22, C-28 | `contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-017 | C-24, C-25, C-26 | `contracts/engine-and-report.contract.md` |
| FR-018 | C-05, C-15, C-22, C-23 | `contracts/owner-and-delta-policy.contract.md`、`contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-019 | C-07, C-08 | `contracts/owner-and-delta-policy.contract.md` |
| FR-020 | C-04, C-07 | `contracts/owner-and-delta-policy.contract.md` |
| FR-021 | C-07 | `contracts/owner-and-delta-policy.contract.md` |
| FR-022 | C-04, C-07 | `contracts/owner-and-delta-policy.contract.md` |
| FR-023 | C-07, C-11, C-27 | `contracts/owner-and-delta-policy.contract.md`、`contracts/declarations-and-projections.contract.md`、`contracts/engine-and-report.contract.md` |
| FR-024 | C-07 | `contracts/owner-and-delta-policy.contract.md` |
| FR-025 | C-29, C-40, C-41 | `contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-026 | C-29, C-40 | `contracts/engine-and-report.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-027 | C-08, C-41, C-42 | `contracts/owner-and-delta-policy.contract.md`、`contracts/scenarios-and-guards.contract.md` |
| FR-028 | C-47 | `contracts/scenarios-and-guards.contract.md` |
| FR-029 | C-45, C-46 | `contracts/scenarios-and-guards.contract.md` |

## SC → 证据载体（11 行）

| SC | Path | 证据载体 |
|----|------|----------|
| SC-001 | final | `tests/contract/test_mieb_owner.py`、`tests/contract/test_mieb_declarations.py`、`sync-mirrors.py --check` |
| SC-002 | final | `tests/contract/test_mieb_declarations.py`（条目域断言 + 源码字面量扫描 + 变异演练捕获） |
| SC-003 | final | `tests/contract/test_mieb_engine.py`、`tests/contract/test_mieb_readonly.py`（哈希比较 + 前后快照 + CLI 退出码） |
| SC-004 | final | `tests/contract/test_mieb_scenarios.py`（no-evidence 与三条腿）、`tests/contract/test_mieb_engine.py`、`tests/contract/test_mieb_owner.py`（三向钉值） |
| SC-005 | final | `tests/contract/test_mieb_scenarios.py`（五场景 + 种子红翻转腿）、唯一 runner（run-tests.sh）完整捕获 |
| SC-006 | final | `tests/contract/test_mieb_scenarios.py`（over-reach 八理由）、`tests/contract/test_mieb_engine.py`（cap 腿） |
| SC-007 | final | `tests/contract/test_mieb_owner.py`（边界节 + 五 owner 字节 pin + 复述扫描 + ambient 节）、预算/传播守卫、`scan-confirmation-gates.py --json` 基线差 |
| SC-008 | supporting | `tests/contract/test_mieb_engine.py`（两面字段集 + 字节一致 + 出格读数拒绝）、`tests/contract/test_mieb_readonly.py` |
| SC-009 | supporting | `validate-requirements.py`、`pre-analyze-check.py`、唯一 runner（run-tests.sh）相对基线失败名比较 |
| SC-010 | supporting | `test-evidence/verbatim-check.txt`、移植源前缀/外部路径字面量扫描（零命中）、变更集与 Expected Artifact Set 差 |
| SC-011 | supporting | `.specify/features.md` 130 行与计数、`.specify/features/130-mieb-bounded-overdelivery.md`、变更集 diff |

**条款覆盖说明**：C-48 仅绑 SC-009 与 SC-005（无 FR 绑定，见 `contracts/scenarios-and-guards.contract.md` 可追溯性行），故本 FR→条款表出现 34 个不同条款，与 C-48 合计 35 条全部有 FR/SC 承载。

## Overlap adjudication

`overlap-check.py` 读数（2026-12-18 实测，捕获于 `test-evidence/plan-gates.txt`）：`decision=overlap`、
`checked_specs=111`、`overlaps=44`（`same-path` 32 / `nested-path` 12）、声明路径 5 条。**无任何 same-path 行指向
新的 MIEB 路径**——没有其他特性交付 `shared/definitions/mieb-definitions.md`、`shared/declarations/facts/mieb-activation.yaml`
或 `scripts/python/mieb-assessment.py`。44 条关系全部裁定如下：(a) 32 条 `same-path` 行落在两个共享编辑面：
`templates/instructions-template.md`（25 行——多条特性加性新增 ambient 节的共享面，由模板-实况传播守卫治理）与
`scripts/bash/generate-instructions.sh`（7 行——仅作预算常量钉值编辑，C-08/T-003）。二者均不转移任何既有能力的所有权，
MIEB 只加一节与一次常量抬升。(b) 12 条 `nested-path` 行把新文件关联到另一特性曾交付为表面的目录
（`scripts/python` 7、`shared/declarations/facts` 2、`shared/declarations` 1、`scripts/bash` 1、`shared/definitions` 1）——
仅目录层关系，绝非共享文件。无所有权冲突。
