# analyze-r4-a3 findings — 132-pinning-audit

- package: `analyze-r4-a3`
- executor_id: `132-pinning-audit-analyze-r4-a3`
- round: 4 (full re-run after repair-r3 `b09922a66`; independent re-detection over the current tree artifacts only)
- line: `132-pinning-audit` · run `r20261218T024023Z-132a` · spec `.specify/specs/132-pinning-audit` · flow_class=execution
- read_domain (judgment basis, file-level): `.specify/specs/132-pinning-audit/contracts/` (4 files) · `.specify/specs/132-pinning-audit/tasks.md` · `.specify/specs/132-pinning-audit/coverage-baseline.txt` · `.specify/constitution.md`
- write_surface: this file only (`.specify/specs/132-pinning-audit/test-evidence/analyze/r4-a3-findings.md`)
- harness: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- date: 2026-12-18
- passes run: A duplication · B ambiguity · C underspecification · D constitution alignment · E coverage gaps · F inconsistency.
  Pass G (feature registry / detail), pass H (checklists), pass I (decision-tension records over `plan.md`) are **cross-domain** for this package
  (registry, `checklists/`, and `plan.md` lie outside the read domain) — NOT adjudicated here, no verdict implied.
- scope note: read-domain-only review; no prior-round findings file consulted; no artifact other than this file modified; no git commit.

## Coverage Accounting

Command (read-only; `--freeze` NOT passed):

```
$ python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit
exit code: 0
status: ok
```

Verdict lines (verbatim):

```
claimed clauses (this feature): 33
baseline: .specify/specs/132-pinning-audit/coverage-baseline.txt (785 names)
baseline-internal existing uncovered: 785
uncovered beyond baseline: 0
== FR coverage (universe: requirements.md definition rows outside code spans; claimed: clause citation groups, never task rows) ==
FR universe: 20
FR claimed: 20
FR uncovered: 0
companion (must be non-empty on a green run): claimed clauses 33, scanned files 434, clause universe 3400, FR universe 20
  [clause-uncovered] pass (785) — 785 uncovered, 0 beyond the frozen baseline
  [fr-uncovered] pass (0) — 20 of 20 FRs cited from citation groups
  [clause-unparsable] fail (103) — 103 files yield no clause id under the owner's forms; 1 of them declare a positive form, which is parse doubt and is never read as zero-and-covered
  [coverage-baseline-delta] pass (0) — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block
0 error(s), 1 warning(s)
```

Readings recorded:

- `[fr-uncovered]` verdict: **pass (0)** — FR universe 20, FR claimed 20, FR uncovered 0 (20 of 20 FRs cited from citation groups).
- Verdict: **status: ok** (exit 0). `claimed clauses (this feature): 33` — verified independently that all 33 clauses C-01…C-33 are each claimed exactly once by a `[green: contracts/<file>#<C-NN>]` tag in `tasks.md` (33 tags / 33 clauses).
- `coverage-baseline.txt`: 787 lines = 2 header lines + 785 names; names are unique and `LC_ALL=C`-sorted; the only occurrence of `132-pinning-audit` is header line 2 (`excluding 132-pinning-audit`); `[coverage-baseline-delta] pass (0)`.
- `[clause-unparsable] fail (103)` is corpus-wide (the 103 pre-existing named-unparseable files recorded in the baseline header `named 103`; none under `132-pinning-audit`) and does not block the run (`status: ok`, warning only).

## Findings

### r4-a3-F001 · HIGH · inconsistency
- id: r4-a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:25`, `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:27`, `.specify/specs/132-pinning-audit/tasks.md:201`, `.specify/specs/132-pinning-audit/tasks.md:203`
- statement: C-17 把唯一允许的子进程限定为「预算委派对既有 `skill-shape.py` 的一次调用」，而 C-09 要求 `skills` 族载体按 `<carrier>` 逐个委派调用 `skill-shape.py`，当存在 ≥2 个携带 inline pin 的 skills 载体时两条约束对同一对象（预算委派子进程调用）互相排斥。
- evidence: `audit-entry.contract.md:25` (C-17) 逐字：「唯一允许的子进程是预算委派对既有 `skill-shape.py` 的一次调用（C-09）」；`declaration-and-emphasis.contract.md:27` (C-09) 逐字：「`skills` 族载体 MUST 委派既有 owner `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json`（rc 10 → `over-budget`、rc 0 → `within-budget`、其余或 owner 缺失 → `not-evaluable`）」；`tasks.md:201` (T025)：「skills family delegates existing `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json`」；`tasks.md:203` (T027)：「sole subprocess is the budget owner call」。
- propagation_surface: `tasks.md` T025 / T027 → 引擎 `scripts/python/pin-audit.py` 实现（预算委派子进程调用次数约束）

### r4-a3-F002 · MEDIUM · inconsistency
- id: r4-a3-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:175`, `.specify/specs/132-pinning-audit/tasks.md:176`, `.specify/specs/132-pinning-audit/tasks.md:177`, `.specify/specs/132-pinning-audit/tasks.md:178`, `.specify/specs/132-pinning-audit/tasks.md:158`, `.specify/specs/132-pinning-audit/tasks.md:287`, `.specify/specs/132-pinning-audit/tasks.md:370`
- statement: T010–T013 标记 `[P]`（定义为「无未完成依赖」）且四行均无 `blockedBy: T009`，但 Phase 2 门禁写明从 T010 起的内容编辑 MUST NOT 先于 T009 红跑、Dependencies 写明 US2 依赖 T009，且其他受 T009 门控的行（T017 / T030 / T035 / T044）都带 `[blockedBy: T009]`。
- evidence: `tasks.md:158`：「**⚠️ CRITICAL**: 任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生。」；`tasks.md:287`：「- **US2 (Phase 3)**: 依赖 T009；四份事实文件（T010–T013）可并行，随后 T014 登记 → T015 既有守卫扩展 → T016 验证」；`tasks.md:370`：「- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件」；`tasks.md:175–178` 四行为 `- [ ] T010 [P] [US2] Create ...` 至 `- [ ] T013 [P] [US2] Create ...`（均无 `[blockedBy: ...]` 标签）；对照 `tasks.md:193` T017 `[blockedBy: T009,T010,T011,T012,T013]`、`tasks.md:217` T030 `[blockedBy: T009]`、`tasks.md:233` T035 `[blockedBy: T009]`、`tasks.md:264` T044 `[blockedBy: T009]`。
- propagation_surface: `tasks.md` 任务依赖图 → implement 阶段任务调度（T009 先红后绿门禁）

### r4-a3-F003 · LOW · inconsistency
- id: r4-a3-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:52`, `.specify/specs/132-pinning-audit/tasks.md:50`, `.specify/specs/132-pinning-audit/tasks.md:194`, `.specify/specs/132-pinning-audit/tasks.md:264`, `.specify/specs/132-pinning-audit/tasks.md:371`
- statement: Plan-Derived Coverage 表「Owning task(s)」列有两处归属失准——第 12 行（`scripts/python/pin-audit.py`）漏列 T018（该行明写在同一文件实现 C-12，且 Notes 称引擎写者为「单一写者链（T017–T028）」），第 10 行（`verification.md`）列入 T044（T044 的产物是 `test-evidence/us6-evidence-closure.txt`，未写 verification.md）。
- evidence: `tasks.md:52`：「| 12 | expected-artifact | `scripts/python/pin-audit.py` | produce | T017, T019, T020, T021, T023, T024, T025, T026, T027, T028 | framework source engine ([[STR-001]]) |」；`tasks.md:194`：「- [ ] T018 [US1] [blockedBy: T017] Implement declared scan surface in `scripts/python/pin-audit.py` (C-12): ...」；`tasks.md:371`：「引擎 `scripts/python/pin-audit.py` 单一写者链（T017–T028）」；`tasks.md:50`：「| 10 | expected-artifact | `.specify/specs/132-pinning-audit/verification.md` | produce | T009, T042, T044, T046, T048 | red-run records, scope readings, SC status lines, smoke record, gate readings |」；`tasks.md:264` (T044)：「record readings in `.specify/specs/132-pinning-audit/test-evidence/us6-evidence-closure.txt`」。
- propagation_surface: none

### r4-a3-F004 · LOW · inconsistency
- id: r4-a3-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:39`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:40`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:19`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:27`
- statement: `audit-entry.contract.md` 可追溯性表两行的 FR 集合不覆盖其分组条款行内 FR 标注的并集：第 39 行（C-13/C-14/C-15/C-16）缺 FR-014（C-14 标注 FR-009, FR-014），第 40 行（C-17/C-18/C-19）缺 FR-009（C-18 标注 FR-009, FR-014）；契约头 `**FR 覆盖**` 列表本身完整。
- evidence: `audit-entry.contract.md:39`：「| C-13 / C-14 / C-15 / C-16 | FR-006, FR-009, FR-011 | 标签矩阵 / JSON 键 / 排序 / 双跑一致 / 四态退出码 fixture |」；`audit-entry.contract.md:19` (C-14) 结尾：「(FR-009, FR-014)」；`audit-entry.contract.md:40`：「| C-17 / C-18 / C-19 | FR-003, FR-002, FR-014 | 树哈希不变 / socket-blocked 探针 / 缺席陈述与 5 条不可观测面断言 |」；`audit-entry.contract.md:27` (C-18) 结尾：「(FR-009, FR-014)」。
- propagation_surface: none

### r4-a3-F005 · LOW · inconsistency
- id: r4-a3-F005
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:179`, `.specify/specs/132-pinning-audit/tasks.md:202`, `.specify/specs/132-pinning-audit/tasks.md:249`
- statement: 三条认领条款的任务行 `承载 FR` 标签未覆盖所认领条款行内 FR 标注的并集：T014 缺 FR-012，T026 缺 FR-006 与 FR-014，T040 缺 FR-010（其余认领行与条款 FR 标注并集一致）。
- evidence: `tasks.md:179` T014：「— 承载 FR-011 [green: contracts/wiring-and-distribution.contract.md#C-27]」对照 `contracts/wiring-and-distribution.contract.md:11` C-27 结尾「(FR-011, FR-012)」；`tasks.md:202` T026：「— 承载 FR-009 [green: contracts/audit-entry.contract.md#C-14] [green: contracts/audit-entry.contract.md#C-15] [green: contracts/audit-entry.contract.md#C-16]」对照 `contracts/audit-entry.contract.md:19`「(FR-009, FR-014)」、`:21` C-15「(FR-009)」、`:23` C-16「(FR-006, FR-009)」；`tasks.md:249` T040：「— 承载 FR-019 [green: contracts/wiring-and-distribution.contract.md#C-31]」对照 `contracts/wiring-and-distribution.contract.md:19` C-31 结尾「(FR-010, FR-019)」。
- propagation_surface: none

### r4-a3-F006 · LOW · coverage-gap
- id: r4-a3-F006
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/tasks.md:277`
- statement: T048 是 48 条任务行中唯一未携带 `承载 FR-…` 需求锚的任务行，其余 47 条任务行均携带该锚。
- evidence: `tasks.md:277` 全行：「- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/132-pinning-audit/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings」（行内无 `承载 FR-` 标签；对全部 `- [ ] TNNN` 行筛除含「承载」者，仅此一行命中）。
- propagation_surface: none

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 1 | r4-a3-F001 |
| MEDIUM | 1 | r4-a3-F002 |
| LOW | 4 | r4-a3-F003, r4-a3-F004, r4-a3-F005, r4-a3-F006 |
| **Total** | **6** | — |

验证备注（供下游 validation wave）：CRITICAL/HIGH 结论是检测侧原始分级（severity 按 propagation_surface 规则派生：F001 的传播面非 `none`，按「conflicting requirement」启发式定 HIGH；F002–F006 无下游继承者或影响限于文档层，按 cap/启发式定 MEDIUM/LOW）；独立的验证波由编排层另行派发。
