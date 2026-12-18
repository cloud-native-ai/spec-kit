# analyze-r4-a2 findings — 132-pinning-audit

- package: analyze-r4-a2 · executor_id: 132-pinning-audit-analyze-r4-a2 · round: 4（全量重跑；repair-r3 `b09922a66` 后独立重检）
- line / run / spec: `132-pinning-audit` · `r20261218T024023Z-132a` · `.specify/specs/132-pinning-audit`
- workdir: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit`
- date: 2026-12-18
- read domain（判定依据仅限）: `plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`research.md`
- detection passes: A duplication · B ambiguity · C underspecification · D constitution alignment（跳过：constitution 不在读域）· E coverage gaps · F inconsistency（含 closed-set / containment claim 检查）· G feature relevance & linkage · H checklist pass（跳过：checklist 不在读域）· I decision tension records
- deterministic readings（只读）:
  - `python3 scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit --json` → `status: ok`，0 error / 0 warning，3 records（T-001…T-003），`high: 0`（dtr-anchor / dtr-section-missing / dtr-record-incomplete / dtr-tension-id / dtr-rejected-form / expected-sacrifice-unmapped 全 pass）
  - `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .` → `decision=pass`，0 error，129 advisory（仅 `missing-path`（待建路径）与 `external-clause`（AP-01/AP-05）两类），fr=20 / sc=10 / tasks=48 / clauses=33
  - `python3 scripts/python/sync-mirrors.py --check` → rc 0，6 对 byte-identical（23 / 540 / 163 / 20 / 141 / 140）+ 6 条 projection ok；`python3 scripts/python/regen-command-copies.py --check` → rc 0；`validate-requirements.py` → `status: ok`（369 lines / 30 definition rows / 8 shared strings）

## Findings

### r4-a2-F001 · HIGH · inconsistency
- id: r4-a2-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/data-model.md:64`, `.specify/specs/132-pinning-audit/data-model.md:75`, `.specify/specs/132-pinning-audit/data-model.md:77`
- statement: 同一 `emphasis-incomplete` finding 在「`sites` 列出的站点无 pin 声明」情形下的 `identity` 被两处规则赋予互斥取值——E-5a 取该缺失站点条目，E-6 字段表取声明（该 emphasis 声明）的 site locator（E-6 同处又把该情形锚定在 emphasis 声明）。（下游契约 / 任务是否另有裁定：cross-domain，未裁决）
- evidence: `data-model.md:64`（E-5a）：「`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`（identity = 该缺失站点条目）」；`data-model.md:75`（E-6 字段表）：「`identity` | 声明类 finding 为声明 site locator；`unreadable-carrier` 为 `—`」；`data-model.md:77`（E-6 标签锚点）：「`emphasis-incomplete`（E-5a 三种情形：第二条 emphasis、主 `site` 不在 `sites` 内、列出站点无 pin 声明；锚在相关 emphasis 声明）」。
- propagation_surface: 计划 → 任务 / 实现（`scripts/python/pin-audit.py` 的 finding `identity` 输出与 `tests/contract/test_pin_audit_engine.py` 守卫断言）

### r4-a2-F002 · MEDIUM · inconsistency
- id: r4-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/plan.md:189`, `.specify/specs/132-pinning-audit/plan.md:193-240`, `.specify/specs/132-pinning-audit/feature-ref.md:34`
- statement: `.specify/features/120-pinning-methodology.md` 是本特性 clarify 绑定已修改的非共享根文件（相对 feature base `3ee961a17`：7 增 1 删）且 `plan.md` 的 Constraints / SC-009 复检把它列入允许差异集，但 `plan.md` § Expected Artifact Set 成员表（自称「enumerate every artifact this spec creates or modifies」）没有该文件行，`feature-ref.md` 的「非共享根」清单也只列 `.specify/features/132-pinning-audit.md` 与 `.specify/features.md`。
- evidence: `plan.md:189`：「*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*」；`plan.md:193-240` 的 Expected Artifact Set 表末两行仅列 `.specify/features/132-pinning-audit.md`（`lifecycle-target`）与 `.specify/features.md`（`lifecycle-target`），全表无 `.specify/features/120-pinning-methodology.md` 行；`plan.md:37`：「变更集 MUST ⊆ `plan.md` § Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`」；`plan.md:92`：「SC-009 允许差异集（本特性规格子树 `.specify/specs/132-pinning-audit/` 与 `.specify/features/120-pinning-methodology.md`）」；`feature-ref.md:34`：「非共享根（不参与 overlap 比较）：各 `.specify/` 镜像（见下）、`.specify/specs/132-pinning-audit/` 规格子树（含 `test-evidence/`）、`.specify/features/132-pinning-audit.md` 与 `.specify/features.md`。」；只读确定性读数：`git diff --numstat 3ee961a171565325fbab611b25f612746aa9c0ed -- .specify/features/120-pinning-methodology.md` → `7 1`。
- propagation_surface: 计划 → 任务 / 实现（变更集枚举与 SC-009 闭合证据的产物清单）

### r4-a2-F003 · LOW · inconsistency
- id: r4-a2-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/research.md:31`, `.specify/specs/132-pinning-audit/research.md:21`, `.specify/specs/132-pinning-audit/plan.md:48`, `.specify/specs/132-pinning-audit/plan.md:359`
- statement: `research.md` 的「基线已知红项（不计入本特性回归）」段落只列举 `tests/contract/test_pinning_distribution.py` 的两个测试，遗漏同一文件 M-10 与 `plan.md` F-10 都记为基线已红的 `tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members`；`plan.md` PA7 的括号列举也只写 `test_pinning_distribution.py` 两测。
- evidence: `research.md:31`：「**基线已知红项（不计入本特性回归）**：`tests/contract/test_pinning_distribution.py` 的 `test_framework_map_rows`（…）与 `test_container_audit_empty_delta`（…）。二者在 plan 起点基线即红」；`research.md:21`（M-10）：「`tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 相对其基线 diff 2900 路径（含 4 条 scanner-like，基线已红）」；`plan.md:359`（F-10）：「该容器审计在 plan 起点已红（baseline diff 2900 路径、4 条 scanner-like，含 4 个既有脚本）」；`plan.md:48`（PA7）：「既有基线红项（`test_pinning_distribution.py` 两测）不修复、不新增失败名」。
- propagation_surface: none

### r4-a2-F004 · LOW · inconsistency
- id: r4-a2-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/plan.md:37`
- statement: `plan.md` Constraints 把括号内内容标为 `requirements.md` SC-009 的「五要件」，但实际只枚举了 4 个要件条目（基线参照物、比较单元、允许差异集、允许集之外与基线逐字节一致）。
- evidence: `plan.md:37`：「（`requirements.md` SC-009 五要件：基线参照物 = feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = plan 声明的产物类；允许差异集 = Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件（含 `requirements.md` / `checklists/` / `checkpoints/` / `journal.md` / `coverage-baseline.txt` / `test-evidence/`）∪ `.specify/features/120-pinning-methodology.md`；允许集之外与基线逐字节一致）」。
- propagation_surface: none

## Severity 汇总

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 1 | r4-a2-F001 |
| MEDIUM | 1 | r4-a2-F002 |
| LOW | 2 | r4-a2-F003, r4-a2-F004 |
| **Total** | **4** | |

- 未发现 CRITICAL。
- 检测覆盖：A（无可证实重复）/ B（无未决占位符；无模糊度量断言）/ C（除下列项外无未定义组件）/ D 跳过（constitution 不在读域）/ E（FR→条款 20/20、SC→证据 10/10，映射表内计数与可达性核对一致）/ F（1 条 HIGH 冲突 + 3 条文档级不一致，见 F001…F004）/ G（Feature 132 ↔ Feature 120 绑定表述在五份读域文件内一致，无 index/detail 直接依据：cross-domain）/ H 跳过（checklist 不在读域）/ I（`validate-decision-tensions.py` 0 error / 0 warning，3 records，high=0）。

