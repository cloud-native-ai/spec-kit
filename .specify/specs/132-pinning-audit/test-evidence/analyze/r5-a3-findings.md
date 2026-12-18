# analyze-r5-a3 findings — 132-pinning-audit

- package: analyze-r5-a3
- executor_id: 132-pinning-audit-analyze-r5-a3
- line: 132-pinning-audit · run: r20261218T024023Z-132a · flow_class: execution
- round: 5（repair-r4 `c0213df1a` 后全量重跑，独立重新检测）
- date: 2026-12-18
- read domain: `.specify/specs/132-pinning-audit/contracts/`（4 文件）· `.specify/specs/132-pinning-audit/tasks.md` · `.specify/specs/132-pinning-audit/coverage-baseline.txt` · `.specify/constitution.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/r5-a3-findings.md`
- passes run: A duplication · B ambiguity · C underspecification · D constitution alignment · E coverage gaps · F inconsistency · G feature linkage（feature 注册表属读域外，未裁决，cross-domain）· H checklist（checklist 不在读域，不适用）· I decision tension（judged object `plan.md` 属读域外，未裁决，cross-domain）
- deterministic readings: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → `PASS — 0 error(s), 0 warning(s)`（rc 0）；`account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit`（不带 `--freeze`）→ `status: ok`，详见 `## Coverage Accounting`
- structural checks: 33 条款（C-01…C-33）唯一且各被 `[green:]` 恰认领一次；4 份契约的 FR 覆盖并集 = FR-001…FR-020；`tasks.md` 48 条任务行（T001–T048，无重复）；`coverage-baseline.txt` 787 行、codepoint 排序成立（`LC_ALL=C sort -c` 通过）、不含 132 条款条目

## Findings

### r5-a3-F001 · HIGH · inconsistency
- id: r5-a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:175-178`（并见 `.specify/specs/132-pinning-audit/tasks.md:158`、`.specify/specs/132-pinning-audit/tasks.md:287`）
- statement: US2 的四条事实文件创建行 T010–T013 缺少 `[blockedBy: T009]` 依赖标签，与同文件声明的「T010 起内容编辑 MUST NOT 先于 T009 红跑」及「US2 依赖 T009」相矛盾，也与其余内容编辑行（T017/T030/T035/T044）显式带 `[blockedBy: T009]` 的写法不一致。
- evidence:
  - `tasks.md:158`：`**⚠️ CRITICAL**: 任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生。`
  - `tasks.md:287`：`- **US2 (Phase 3)**: 依赖 T009；四份事实文件（T010–T013）可并行，随后 T014 登记 → T015 既有守卫扩展 → T016 验证`
  - `tasks.md:175-178`：四行行首为 `- [ ] T010 [P] [US2] ...` / `- [ ] T011 [P] [US2] ...` / `- [ ] T012 [P] [US2] ...` / `- [ ] T013 [P] [US2] ...`，均无 `[blockedBy: ...]` 标签（行尾为 `— 承载 FR-011`、`— 承载 FR-011`、`— 承载 FR-011`、`— 承载 FR-012`）
  - 对照 `tasks.md:193`：`- [ ] T017 [US1] [blockedBy: T009,T010,T011,T012,T013] ...`；`tasks.md:217`：`- [ ] T030 [US3] [blockedBy: T009] ...`；`tasks.md:233`：`- [ ] T035 [US4] [blockedBy: T009] ...`；`tasks.md:264`：`- [ ] T044 [US6] [blockedBy: T009] ...`
  - `tasks.md:95`：`显式依赖用带具体任务号的 blockedBy 标签（形态归模板 § Format）`
- propagation_surface: 任务执行顺序（`tasks.md` 行级 blockedBy 图 → `/speckit.implement` 派发顺序）→ T009 红跑证据与 GATE-5 red-run record

### r5-a3-F002 · LOW · coverage-gap
- id: r5-a3-F002
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/tasks.md:277`
- statement: T048 是全文件唯一未标注「承载 FR-NNN」的任务行，在任务→需求映射中无需求归属。
- evidence:
  - `tasks.md:277`：`- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in \`.specify/specs/132-pinning-audit/verification.md\` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings`（行内无 `承载 FR-` 字样）
  - 对照同文件其余 47 条任务行均以 `— 承载 FR-NNN...` 收尾（如 `tasks.md:175` `— 承载 FR-011`、`tasks.md:276` `— 承载 FR-019`）；`validate-tasks.py` 对该缺失不报错（0 error / 0 warning）
- propagation_surface: none

### r5-a3-F003 · LOW · inconsistency
- id: r5-a3-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:50`（并见 `.specify/specs/132-pinning-audit/tasks.md:264`）
- statement: Plan-Derived Coverage 第 10 行把 T044 列为 `.specify/specs/132-pinning-audit/verification.md`（action=produce）的 owning task，但 T044 的写目标与读取清单都不触碰 `verification.md`，该行 Note 的五类产出也无法对应到 T044。
- evidence:
  - `tasks.md:50`：`| 10 | expected-artifact | \`.specify/specs/132-pinning-audit/verification.md\` | produce | T009, T042, T044, T046, T048 | red-run records, scope readings, SC status lines, smoke record, gate readings |`
  - `tasks.md:264`（T044）：`... record readings in \`.specify/specs/132-pinning-audit/test-evidence/us6-evidence-closure.txt\` — 承载 FR-020 [green: contracts/wiring-and-distribution.contract.md#C-33]`（列出的证据文件不含 `verification.md`）
  - Note 五类产出与 owning task 的对应：`red-run records` = T009（`tasks.md:165`）、`scope readings` = T042（`tasks.md:251`）、`SC status lines` 与 `smoke record` = T046（`tasks.md:275`）、`gate readings` = T048（`tasks.md:277`）；T044 无对应项
- propagation_surface: none

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 1 | r5-a3-F001 |
| MEDIUM | 0 | — |
| LOW | 2 | r5-a3-F002, r5-a3-F003 |

未发现 CRITICAL；存在 1 条 HIGH（r5-a3-F001）。

## Coverage Accounting

- 命令（只读，未带 `--freeze`）：`python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit`
- exit code: `0`
- verdict: `status: ok`（`0 error(s), 1 warning(s)`）
- `[fr-uncovered] pass (0) — 20 of 20 FRs cited from citation groups`
- `[clause-uncovered] pass (785) — 785 uncovered, 0 beyond the frozen baseline`
- `[coverage-baseline-delta] pass (0) — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block`
- `[clause-unparsable] fail (103) — 103 files yield no clause id under the owner's forms; 1 of them declare a positive form, which is parse doubt and is never read as zero-and-covered`
- companion: `claimed clauses 33, scanned files 434, clause universe 3400, FR universe 20`；FR universe 20 / FR claimed 20 / FR uncovered 0
- 备注：`coverage-baseline.txt` 未被改写（未使用 `--freeze`）；baseline 为 787 行、codepoint 排序成立（`LC_ALL=C sort -c` 通过）、不含 132-pinning-audit 条款条目；`[clause-unparsable] fail (103)` 为既有语料级读数，与 132 条款（33/33 已解析并被认领）无新增关系。
