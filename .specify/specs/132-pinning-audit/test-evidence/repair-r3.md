# repair-r3 — analyze round 3 gate repair (132-pinning-audit)

- **Line / Feature**: `132-pinning-audit` (Feature 132 Pinning Audit)
- **Stage**: analyze gate repair loop 3 (`repair-r3`, non-`/speckit.*` stage command)
- **Date**: 2026-12-18
- **Inputs**: `.specify/specs/132-pinning-audit/test-evidence/analyze/r3-a3-findings.md`; verification verdict `wp/132-pinning-audit-verify-r3-a3-f001.verdict.json` (confirm 1 / downgrade 0 / reject 0; result `confirm`, `severity_after: HIGH`)
- **Harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- **Plan constraint**: plan_constraint=active; approved_baseline_commit=010780aed
- **Anomaly line**: 未发现异常

## Findings → fixes (closure)

### r3-a3-F001 — HIGH · inconsistency — **closed**

- **Defect**: `unreadable-carrier` 的触发条件在契约间不一致：C-03 把「载体或目标不可读」都记为 `unreadable-carrier` 并强制退出 3，而 C-13 的标签条件表把它限定为「扫描面文件不可读，每文件一条」并宣称每个标签恰一组条件、不重叠、不遗漏，C-16 把退出 3 写作「至少一个不可读载体」；同张力存在于 data-model E-2/E-6/V-06，且 C-03 未定义不可读目标 finding 的粒度与 identity（validator 边界）。
- **Fix (single trigger condition: 读取任一扫描面文件或 locator 目标文件遇 OSError / UnicodeDecodeError → `unreadable-carrier`，不得当作解析失败；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定；退出 3 触发 = 至少一个 `unreadable-carrier` 触发（载体或目标不可读）)**:
  - `contracts/declaration-and-emphasis.contract.md:15` (C-03): 「记 `unreadable-carrier`（path 与 reason 可见）」→ 「记 `unreadable-carrier`（path 与 reason 可见；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`，触发条件与 C-13 / E-6 同一）」.
  - `contracts/audit-entry.contract.md:17` (C-13): `unreadable-carrier` 条件「（扫描面文件不可读，每文件一条，identity `—`）」→ 「（扫描面文件或 locator 目标文件不可读（OSError / UnicodeDecodeError），不得当作解析失败；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定）」.
  - `contracts/audit-entry.contract.md:23` (C-16): 「3 — 至少一个不可读载体（findings 仍完整打印；存在 findings 绝不遮蔽该状态，3 优先于 1）。」→ 「3 — 至少一个 `unreadable-carrier` 触发（载体或目标不可读；findings 仍完整打印；存在 findings 绝不遮蔽该状态，3 优先于 1）。」.
  - `data-model.md:33` (E-2): 「目标文件不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path + reason）且退出码 3」→ 「载体或目标文件不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path + reason；每不可读路径一条，见 E-6）且退出码 3」.
  - `data-model.md:73` (E-6 `line`): 「（不可读载体为 1）」→ 「（不可读文件为 1）」.
  - `data-model.md:77` (E-6 label list): `unreadable-carrier` 条件与 C-13 同句对齐（扫描面文件或 locator 目标文件不可读，不得当作解析失败；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定）.
  - `data-model.md:93` (E-8 exit codes): 「3 至少一个不可读载体（findings 仍打印，3 优先于 1）」→ 「3 至少一个 `unreadable-carrier` 触发（载体或目标不可读；findings 仍打印，3 优先于 1）」.
  - `data-model.md:130` (I-11): 「不可读载体报 `unreadable-carrier` 并强制退出 3」→ 「不可读载体或 locator 目标报 `unreadable-carrier`（每不可读路径一条，见 E-6）并强制退出 3」.
  - `data-model.md:132` (I-13): 「存在不可读载体时退出 3 优先于 1」→ 「存在 `unreadable-carrier`（载体或目标不可读）时退出 3 优先于 1」.
  - `data-model.md:141` (V-06): 「写入 `unreadable` 的路径以解析后的绝对路径去重；不可读目标同时记入 `unreadable`…」→ 「写入 `unreadable` 的路径以解析后的绝对路径去重，每条不可读路径（扫描面载体或 locator 目标）恰一条 `unreadable-carrier`（见 E-6）；不可读目标同时记入 `unreadable`…」.
  - `data-model.md:148` (V-13): 「`unreadable` 的 finding 行号为 1、identity 为 `—`」→ 「`unreadable-carrier` finding 行号为 1、identity 为 `—`」.
  - `tasks.md:196` (T020): 「OSError / UnicodeDecodeError on carrier or target → `unreadable-carrier` with path and reason, forced exit 3, …」→ 「… → one `unreadable-carrier` per unreadable path (deduped by resolved absolute path, line 1, identity `—`) with path and reason, forced exit 3, …」（粒度与 identity 对齐契约 / E-6）.
  - `tasks.md:202` (T026): 「/ 3 unreadable carrier (findings still printed; 3 takes precedence over 1)」→ 「/ 3 `unreadable-carrier` (carrier or target unreadable; findings still printed; 3 takes precedence over 1)」.
- **Closure basis**: 同一谓词（读取失败 OSError / UnicodeDecodeError）在两个触发域（扫描面文件、可位于扫描面外的 locator 目标文件）上都归 `unreadable-carrier` 且强制退出 3；`stale-pin` / `dangling-pointer` 仅覆盖「可读但不可解析」（文件不存在、标题 0 次或 >1 次），与不可读互斥。每不可读路径一条、按解析后的绝对路径去重（与 V-06 同键）、line 1、identity `—`（与 E-6 字段表同义），不可读目标进入 `unreadable` 并跳过该声明后续判定。C-16 / E-8 / I-13 的退出 3 触发改写为「至少一个 `unreadable-carrier` 触发（载体或目标不可读）」，与 FR-006 的「载体或目标不可读 → `unreadable-carrier` 且退出码 3」同构。C-13 的「每个标签恰一组条件，不重叠、不遗漏」声称在文本上闭合；FR 标签、`[green:]` 认领与 `承载 FR` 段均未变。

## PLAN-EDIT declarations

PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md — C-03 统一 `unreadable-carrier` 触发域（载体或目标不可读）并补齐粒度（每不可读路径一条，按解析后的绝对路径去重）、line 1、identity `—`，与 C-13 / E-6 同一，修复 r3-a3-F001；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md — C-13 标签条件表将 `unreadable-carrier` 由「扫描面文件不可读，每文件一条」扩为「扫描面文件或 locator 目标文件不可读，每不可读路径一条」（line 1、identity `—`）；C-16 退出 3 触发改为「至少一个 `unreadable-carrier` 触发（载体或目标不可读）」；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/data-model.md — E-2 / E-6 / E-8 / I-11 / I-13 / V-06 / V-13 同句对齐统一的 `unreadable-carrier` 触发与退出 3 触发（含粒度、identity、按绝对路径去重）；分类=minor

## Non-plan-owned edits

- `.specify/specs/132-pinning-audit/tasks.md` — lines 196 (T020), 202 (T026) 对齐 r3-a3-F001 的统一触发条件与粒度 / identity。
- Left unchanged: `requirements.md`（FR/SC 语义与 `**Input**` 逐字委托原文不动；FR-006 已述「载体或目标不可读 → `unreadable-carrier` 且退出码 3」）、`Related Feature` 绑定、`.specify/constitution.md`、features 状态（保持 Planned）、`contracts/wiring-and-distribution.contract.md`（C-29 如实报告义务与 FR-016 同词，不定义触发条件）、`contracts/owner-and-sensors.contract.md`、quickstart.md / research.md / plan.md / feature-ref.md、all checklists。

## Gates readings (all measured, full output in `test-evidence/repair-r3-gates.txt`)

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → exit 0, `status: ok`, 369 lines / 30 definition rows / 8 shared strings, 0 error / 0 warning.
- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → exit 0, `PASS`, 0 error / 0 warning.
- `pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit --repo .` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage plan ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage tasks ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `decomposition-check.py --mode tasks --requirements .specify/specs/132-pinning-audit/requirements.md --tasks .specify/specs/132-pinning-audit/tasks.md` → exit 0, `decision=proceed`, fr_count 20 / task_count 48, reasons [].
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → exit 0, `status: ok`, 450 lines / 3 record(s), 0 error / 0 warning.
- `account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit` (no `--freeze`) → exit 0, `status: ok`, claimed clauses 33, FR universe 20 / FR claimed 20 / FR uncovered 0, `[clause-uncovered] pass (785)`, `[fr-uncovered] pass (0)`, `[clause-unparsable] fail (103)` (baseline-internal named-unparseable, 1 warning, non-blocking), `[coverage-baseline-delta] pass (0)`.
- Checklist not touched → `validate-checklist.py` not re-run.

## Closure summary

| Finding | Severity | Status |
|---------|----------|--------|
| r3-a3-F001 | HIGH | closed |

未发现异常
