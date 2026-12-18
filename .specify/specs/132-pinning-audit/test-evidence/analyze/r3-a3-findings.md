# analyze-r3-a3 findings — 132-pinning-audit

- package: `analyze-r3-a3` · executor_id `132-pinning-audit-analyze-r3-a3` · round 3（repair-r2 `ace1e803e` 后全量重跑）
- line: `132-pinning-audit` · run `r20261218T024023Z-132a` · spec `.specify/specs/132-pinning-audit` · flow_class=execution
- mode: 只读检测（detection only，不做验证波）；以当前工作树工件为唯一判定依据，未参考前轮 findings 文件
- read domain: `.specify/specs/132-pinning-audit/contracts/`（4 文件，C-01…C-33）· `.specify/specs/132-pinning-audit/tasks.md` · `.specify/specs/132-pinning-audit/coverage-baseline.txt` · `.specify/constitution.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/r3-a3-findings.md`（仅此文件；未修改任何其他文件、未提交 git）
- harness: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- passes: A duplication · B ambiguity · C underspecification · D constitution alignment · E coverage gaps · F inconsistency · I decision tension records（确定性验证器读数）；H checklist pass 不适用（读域不含 checklist）；G feature linkage 未裁决（feature 注册表/详情在读域外，cross-domain）
- channel: 本包为只读检测 worker，severity 按 `propagation_surface` 规则派生；CRITICAL/HIGH 的独立确认归验证波

## Findings

### r3-a3-F001 · HIGH · inconsistency
- id: r3-a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:15`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:17`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:23`
- statement: `unreadable-carrier` 标签与退出 3 的触发条件在两份契约间不一致——C-03 把「载体或目标不可读」都记为 `unreadable-carrier` 并强制退出 3，而 C-13 的标签条件表把该标签限定为「扫描面文件不可读，每文件一条」并宣称每个标签恰一组条件、不重叠不遗漏，C-16 又把退出 3 表述为「至少一个不可读载体」。
- evidence: `declaration-and-emphasis.contract.md:15`（C-03）：「载体或目标不可读（OSError / UnicodeDecodeError）MUST NOT 记为解析失败：记 `unreadable-carrier`（path 与 reason 可见）并强制退出 3；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定。」；`audit-entry.contract.md:17`（C-13）：「10 个标签各自的触发条件与锚点 MUST 与 `data-model.md` E-6 一致（每个标签恰一组条件，不重叠、不遗漏）：…`unreadable-carrier`（扫描面文件不可读，每文件一条，identity `—`）。」；`audit-entry.contract.md:23`（C-16）：「3 — 至少一个不可读载体（findings 仍完整打印；存在 findings 绝不遮蔽该状态，3 优先于 1）。」；`tasks.md:196`（T020）复述 C-03：「OSError / UnicodeDecodeError on carrier or target → `unreadable-carrier` with path and reason, forced exit 3」。C-03 的 locator 目标文件不被 C-03 限制在扫描面内（「目标文件 MUST 存在（文件而非目录）」），故「扫描面外的不可读目标」这一谓词被 C-03 归入 `unreadable-carrier`，却不在 C-13 声明的唯一触发条件内，也不在 C-16 的退出 3 触发描述内。
- propagation_surface: `scripts/python/pin-audit.py`（`unreadable-carrier` 发射与退出 3 实现）与 `tests/contract/test_pin_audit_engine.py`（不可读载体 / 不可读目标 fixture 断言）

### r3-a3-F002 · MEDIUM · ambiguity
- id: r3-a3-F002
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:25`, `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:27`, `.specify/specs/132-pinning-audit/tasks.md:201`
- statement: C-17 把唯一允许的子进程写作对 `skill-shape.py` 的「一次调用」，而 C-09 要求对每个 `skills` 族载体以 `<carrier>` 参数各委派一次；多载体场景下允许的子进程调用次数存在两种读法（每次审计恰一次 vs 每载体一次）。
- evidence: `audit-entry.contract.md:25`（C-17）：「唯一允许的子进程是预算委派对既有 `skill-shape.py` 的一次调用（C-09）。」；`declaration-and-emphasis.contract.md:27`（C-09）：「`skills` 族载体 MUST 委派既有 owner `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json`（rc 10 → `over-budget`、rc 0 → `within-budget`、其余或 owner 缺失 → `not-evaluable`）」；`tasks.md:201`（T025）：「skills family delegates existing `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json` …」。C-09 的 `<carrier>` 参数按载体逐次传入；若一个 `skills` 族扫描含 ≥2 个带 inline pin 的载体，逐载体委派需要多次子进程调用，与 C-17 字面「一次调用」相抵。
- propagation_surface: `scripts/python/pin-audit.py`（预算委派调用循环）与 `tests/contract/test_pin_audit_engine.py`（多 skills 载体预算 fixture / 子进程计数断言）

### r3-a3-F003 · MEDIUM · inconsistency
- id: r3-a3-F003
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/tasks.md:175`, `.specify/specs/132-pinning-audit/tasks.md:176`, `.specify/specs/132-pinning-audit/tasks.md:177`, `.specify/specs/132-pinning-audit/tasks.md:178`
- statement: T010–T013（四份事实文件的内容编辑）未携带 `[blockedBy: T009]`，与同文件声明的「内容编辑 T010 起 MUST NOT 先于 T009 的红跑发生」「US2 (Phase 3) 依赖 T009」不一致，且其 `[P]` 标记按 Notes 定义表示「无未完成依赖」；同文档其余内容编辑任务 T017 / T030 / T035 / T044 均显式带 `[blockedBy: T009]`。
- evidence: `tasks.md:158`：「**⚠️ CRITICAL**: 任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生。」；`tasks.md:286`：「T009 红跑依赖它们并阻塞全部内容编辑（T010 起 MUST NOT 先于 T009）」；`tasks.md:287`：「**US2 (Phase 3)**: 依赖 T009；四份事实文件（T010–T013）可并行，随后 T014 登记 → T015 既有守卫扩展 → T016 验证」；`tasks.md:175–178`：四行均以 `- [ ] T010 [P] [US2] …` / `T011 [P] [US2]` / `T012 [P] [US2]` / `T013 [P] [US2]` 开头、无 `[blockedBy: …]` 标签；对照 `tasks.md:193`（`T017 [US1] [blockedBy: T009,T010,T011,T012,T013]`）、`tasks.md:217`（`T030 [US3] [blockedBy: T009]`）、`tasks.md:233`（`T035 [US4] [blockedBy: T009]`）、`tasks.md:264`（`T044 [US6] [blockedBy: T009]`）；`tasks.md:370`：「`[P]` 任务 = 不同写目标、无未完成依赖」。
- propagation_surface: `tasks.md` 的 blockedBy 依赖图 → implement-feature 的拓扑执行顺序（T010–T013 可能在 T009 红跑之前被排入可并行前沿，削弱红先门）

### r3-a3-F004 · LOW · inconsistency
- id: r3-a3-F004
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:39`, `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:40`
- statement: audit-entry 契约「可追溯性」表两行的 FR 列漏列了其分组条款尾注所携带的 FR——第 39 行（C-13 / C-14 / C-15 / C-16）漏 FR-014（来自 C-14），第 40 行（C-17 / C-18 / C-19）漏 FR-009（来自 C-18）。
- evidence: `audit-entry.contract.md:39`：「| C-13 / C-14 / C-15 / C-16 | FR-006, FR-009, FR-011 | 标签矩阵 / JSON 键 / 排序 / 双跑一致 / 四态退出码 fixture |」，而同文件 `:19`（C-14）尾注为「(FR-009, FR-014)」；`audit-entry.contract.md:40`：「| C-17 / C-18 / C-19 | FR-003, FR-002, FR-014 | 树哈希不变 / socket-blocked 探针 / 缺席陈述与 5 条不可观测面断言 |」，而同文件 `:27`（C-18）尾注为「(FR-009, FR-014)」；同文件 `:4` 的 `**FR 覆盖**` 头行同时列出 FR-009 与 FR-014。
- propagation_surface: none

### r3-a3-F005 · LOW · coverage-gap
- id: r3-a3-F005
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/tasks.md:277`
- statement: T048（Completion Gate 终态复验）是 48 条任务行中唯一没有 `承载 FR-…` 标注的任务行，其余 47 行均带该追溯标注（含同类门禁/验证任务 T040 / T041 / T042 / T044）。
- evidence: `tasks.md:277`：「- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/132-pinning-audit/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings」——行尾无 `承载 FR-…`；对照 `tasks.md:249`（T040 `承载 FR-019`）、`:250`（T041 `承载 FR-010, FR-018, FR-019`）、`:251`（T042 `承载 FR-001, FR-002, FR-018, FR-020`）、`:264`（T044 `承载 FR-020`）；全文件 48 条任务行中仅 T048 缺失该标注。
- propagation_surface: none

### r3-a3-F006 · MEDIUM · underspecification
- id: r3-a3-F006
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:19`, `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:27`
- statement: C-14 把 `budget` 项的稳定字段列为 `path` / `kind` / `reading`，但读域内（C-14 与 C-09）未定义 `budget[].kind` 的取值域或含义（`reading` 的三种读法由 C-09 定义，`path` 明晰），该字段的取值域无法仅凭读域内条款判定。
- evidence: `audit-entry.contract.md:19`（C-14）：「`budget`（`path` / `kind` / `reading`）」；`declaration-and-emphasis.contract.md:27`（C-09）只定义读法集合（「rc 10 → `over-budget`、rc 0 → `within-budget`、其余或 owner 缺失 → `not-evaluable`」；「读 `not-evaluable`」）与载体类别（`skills` 族 / `instruction` 面 / `templates` 与 `shared` 族），未说明 budget 项的 `kind` 字段取何值；`tasks.md:202`（T026）只重复顶层键名 `budget`，未给出字段值域。cross-domain：`data-model.md`（如 E-7）或 `research.md` 为读域外，可能另有界定，未裁决。
- propagation_surface: `scripts/python/pin-audit.py`（`--json` 的 `budget` 载荷）与 `tests/contract/test_pin_audit_engine.py`（JSON 字段断言）

## Coverage Accounting

- command: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit`（未带 `--freeze`；rc 0）
- verdict: `status: ok` — 0 error(s), 1 warning(s)
- claimed clauses (this feature): 33（33 条款 C-01…C-33 各恰一次认领）
- clause universe: 3400 distinct names over 331 parsed files（3419 ids extracted）；scanned 434 files（parsed 331 + named-unparseable 103）
- baseline: `.specify/specs/132-pinning-audit/coverage-baseline.txt`（785 names）；baseline-internal existing uncovered: 785；uncovered beyond baseline: 0
- `[clause-uncovered] pass (785)` — 785 uncovered, 0 beyond the frozen baseline
- `[fr-uncovered] pass (0)` — FR universe 20；FR claimed 20；FR uncovered 0（20 of 20 FRs cited from citation groups）
- `[clause-unparsable] fail (103)` — 103 corpus files yield no clause id under the owner's forms; 1 of them declares a positive form（parse doubt）。均为读域外既有 spec 的契约文件（pre-existing corpus 状态），132 的 4 份契约文件全部可解析（33 clauses），非本特性引入
- `[coverage-baseline-delta] pass (0)` — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block

## Deterministic Readings

- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → PASS，0 error(s)，0 warning(s)（48 task rows，33 `[green:]` 条款认领，属性校验通过）
- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → status ok，0 error(s)，0 warning(s)（30 definition rows；requirements.md 在读域外，仅记录验证器读数）
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → status ok，3 record(s)，`high=0`；六标签全部 pass（`dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped` 均 0）。plan.md 在读域外，仅引用确定性验证器读数（cross-domain）
- `pre-analyze-check.py --repo . --spec-dir .specify/specs/132-pinning-audit --stage tasks` → decision=pass，errors=0，advisories=129，waived=0（advisories 均为计划产物尚未落盘、外部命名空间 AP-01/AP-05 或占位路径的提示，不构成 finding）
- `check-prerequisites.sh --json` → REQUIREMENT_ID=132，FEATURE_ID=120，FEATURE_NAME=Pinning Methodology（钉住方法论）

## Severity Summary

| Severity | Count | Finding IDs |
|----------|-------|-------------|
| CRITICAL | 0 | — |
| HIGH | 1 | r3-a3-F001 |
| MEDIUM | 3 | r3-a3-F002, r3-a3-F003, r3-a3-F006 |
| LOW | 2 | r3-a3-F004, r3-a3-F005 |

Total: 6 findings（CRITICAL 0 · HIGH 1 · MEDIUM 3 · LOW 2）。未发现 CRITICAL；存在 1 条 HIGH（r3-a3-F001，本包仅做检测，待独立验证波确认）。
