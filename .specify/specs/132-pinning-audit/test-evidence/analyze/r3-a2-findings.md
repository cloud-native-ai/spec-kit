# analyze-r3-a2 findings — 132-pinning-audit

- package: `analyze-r3-a2`（executor_id `132-pinning-audit-analyze-r3-a2`，round 3，repair-r2 提交 `ace1e803e` 后全量重跑）
- line / run / spec: `132-pinning-audit` · `r20261218T024023Z-132a` · `.specify/specs/132-pinning-audit`
- flow_class: execution
- role: SDD Analysis Worker（只读检测；本包只做检测，不做验证波）
- read domain（判定依据仅限下列文件）: `.specify/specs/132-pinning-audit/plan.md` · `data-model.md` · `quickstart.md` · `feature-ref.md` · `research.md`
- passes run: A duplication · B ambiguity · C underspecification · E coverage gaps · F inconsistency · G feature linkage/accuracy · I decision-tension records
- passes not run (out of read domain): D constitution alignment（`.specify/constitution.md` 不在读域）· H checklist accountability（`checklists/` 不在读域）
- deterministic readings (read-only):
  - `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit --json` → rc 0，`status: ok`，`scanned.records: 3`（T-001…T-003），6 个 label 全部 `pass`/`count: 0`，`channel.high: 0`，`findings: []`
  - `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/132-pinning-audit --repo .` → rc 0，`decision: pass`，`errors: 0`，`advisories: 129`（仅 `missing-path` 未落地/退役路径与 `external-clause` AP-01/AP-05 外部条款名两类，与 `quickstart.md:126` 记述一致）
- cross-domain 未裁决（不在读域，未作为判定依据）: `requirements.md`、`contracts/`、`tasks.md`、`checklists/`、`.specify/constitution.md`、feature registry 文件
- 前轮 findings 文件未参考；以当前工作树读域工件为唯一判定依据

## Findings

### r3-a2-F001 · MEDIUM · inconsistency
- id: r3-a2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/data-model.md:33`, `.specify/specs/132-pinning-audit/data-model.md:77`, `.specify/specs/132-pinning-audit/data-model.md:141`
- statement: 同一标签 `unreadable-carrier` 的触发域在三处不一致——E-6 标签清单将其限定为「扫描面文件不可读」，而 E-2 与 V-06 另把「（locator）目标文件不可读」列为同一标签的触发源。
- evidence: data-model.md:33「目标文件不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path + reason）且退出码 3，不得当作解析失败」；data-model.md:77「`unreadable-carrier`（扫描面文件不可读；每文件一条，identity `—`）」；data-model.md:141「- **V-06** — 写入 `unreadable` 的路径以解析后的绝对路径去重；不可读目标同时记入 `unreadable` 并跳过该声明后续判定。」
- propagation_surface: `scripts/python/pin-audit.py` 引擎实现与 `tests/contract/test_pin_audit_engine.py` 守卫（E-6 触发清单被实现 / 守卫直接消费）

### r3-a2-F002 · MEDIUM · inconsistency
- id: r3-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/research.md:21`, `.specify/specs/132-pinning-audit/research.md:31`, `.specify/specs/132-pinning-audit/plan.md:48`, `.specify/specs/132-pinning-audit/plan.md:359`
- statement: 基线已知红项清单遗漏第三个既有基线红测——`research.md:31` 以「二者在 plan 起点基线即红」只列 `test_pinning_distribution.py` 两测，`plan.md:48` PA7 同样只写 `test_pinning_distribution.py` 两测；而同一文件 `research.md:21` M-10 与 `plan.md:359` F-10 已把 `tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 记录为「基线已红」。
- evidence: research.md:31「**基线已知红项（不计入本特性回归）**：`tests/contract/test_pinning_distribution.py` 的 `test_framework_map_rows` … 与 `test_container_audit_empty_delta` …。二者在 plan 起点基线即红」；research.md:21「`tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 相对其基线 diff 2900 路径（含 4 条 scanner-like，基线已红）」；plan.md:48「既有基线红项（`test_pinning_distribution.py` 两测）不修复、不新增失败名」；plan.md:359「coincidental `tests/contract/test_stateful_skill_surfaces.py:466,508` — reason: 该容器审计在 plan 起点已红（baseline diff 2900 路径、4 条 scanner-like，含 4 个既有脚本）」
- propagation_surface: implement 起点失败名冻结基线（`comm -13`）与回归判定（tasks / verification）

### r3-a2-F003 · LOW · inconsistency
- id: r3-a2-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/plan.md:15`, `.specify/specs/132-pinning-audit/plan.md:26`
- statement: Fidelity ledger 的 `target_span` 称本 Summary 有「五条交付面」，而 Summary 实际列出六条加粗条目（plan.md:15–20）。
- evidence: plan.md:26「`target_span`: 本 Summary 五条交付面 + `contracts/` C-01…C-33 + `feature-ref.md` FR→条款映射」；plan.md:15–20 六个 `- **…**` 条目（只读确定性审计引擎 / 四份声明事实 / 120 owner 语义补全 / 两传感器边界 / 必要接线与双身份分发 / 守卫与既有守卫同趟扩展）
- propagation_surface: none

### r3-a2-F004 · LOW · inconsistency
- id: r3-a2-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/plan.md:37`
- statement: plan 约束复述 `requirements.md` SC-009 的「五要件」，但冒号后仅以分号列出四项（基线参照物、比较单元、允许差异集、允许集之外与基线逐字节一致）；第 5 项在 plan 内无法确定（cross-domain：`requirements.md` 不在本包读域，未裁决其原文）。
- evidence: plan.md:37「（`requirements.md` SC-009 五要件：基线参照物 = feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = plan 声明的产物类；允许差异集 = …；允许集之外与基线逐字节一致）」
- propagation_surface: none（允许差异集本身已完整列出；仅要件计数 / 复述不完整）

### r3-a2-F005 · MEDIUM · ambiguity
- id: r3-a2-F005
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/data-model.md:91`
- statement: `--json` 顶层键 `scanned` 的元素形状与排序说明语义不清——「实际扫描根，仓库相对，同序，按路径排序写在根内载体」既可读作扫描根列表，又提到根内载体排序，无法从 data-model 确定该数组元素究竟是扫描根路径还是载体文件路径。
- evidence: data-model.md:91「`scanned`（实际扫描根，仓库相对，同序，按路径排序写在根内载体）」
- propagation_surface: `scripts/python/pin-audit.py` 的 `--json` 输出与 `tests/contract/test_pin_audit_engine.py` JSON 断言（tasks / implementation）

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 3 | r3-a2-F001, r3-a2-F002, r3-a2-F005 |
| LOW | 2 | r3-a2-F003, r3-a2-F004 |

未发现 CRITICAL/HIGH。

