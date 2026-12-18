# repair-r2 — analyze round 2 gate repair (132-pinning-audit)

- **Line / Feature**: `132-pinning-audit` (Feature 132 Pinning Audit)
- **Stage**: analyze gate repair loop 2 (`repair-r2`, non-`/speckit.*` stage command)
- **Date**: 2026-12-18
- **Inputs**: `.specify/specs/132-pinning-audit/test-evidence/analyze/r2-a3-findings.md`; verification verdicts `wp/132-pinning-audit-verify-r2-a3-{f001,f002}.verdict.json` (confirm 2 / downgrade 0 / reject 0)
- **Harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- **Plan constraint**: plan_constraint=active; approved_baseline_commit=010780aed
- **Anomaly line**: 未发现异常

## Findings → fixes (closure)

### r2-a3-F001 — HIGH · inconsistency — **closed**

- **Defect**: For the same predicate (the declaration block's `site` heading missing or duplicated in the target file), C-01 adjacency classified it as `invalid-declaration` (「不误报 `stale-pin`」) while C-03 locator resolution classified it as `stale-pin`, and C-13 requires the 10 labels to be non-overlapping; no precedence was stated in the contracts, T019/T020 repeated both unconditionally.
- **Fix (single ordering rule: site locator resolution runs before C-01 adjacency; unresolvable site — missing file, heading 0 times or >1 times — yields only `stale-pin`, adjacency not evaluated; adjacency (`invalid-declaration`) applies only after the locator resolves)**:
  - `contracts/declaration-and-emphasis.contract.md:11` (C-01): adjacency sentence now conditioned on 「**在站点 locator 按 C-03 解析成功之后**」 and appends 「站点 locator 解析失败（含标题缺失或重复）时只记 `stale-pin`，邻接性判定不适用」.
  - `contracts/declaration-and-emphasis.contract.md:15` (C-03): adds 「**站点 locator 解析先行于 C-01 的邻接性判定**：目标文件不存在、标题出现 0 次或 >1 次即不可解析，只记 `stale-pin`，不再适用 C-01 邻接性；解析成功后才适用 C-01 邻接性（→ `invalid-declaration`）」.
  - `contracts/audit-entry.contract.md:17` (C-13): `invalid-declaration` trigger becomes 「语法/字段矩阵违规，或站点 locator 解析成功但邻接性不符」；`stale-pin` trigger becomes 「site 不可解析，含目标文件不存在、标题 0 次或 >1 次；站点 locator 解析先行于邻接性判定，解析失败只记本标签、不再适用邻接性」. 10-label closed set unchanged.
  - `data-model.md:77` (E-6): same qualifier on `invalid-declaration` (「站点 locator 解析成功但邻接性不符，见 E-2 / V-04」) and `stale-pin` (「含目标文件不存在、标题 0 次或 >1 次；解析先行于邻接性判定，解析失败只记本标签、不再判邻接性」).
  - `data-model.md:124` (I-05), `:139` (V-04), `:140` (V-05): same resolution-first ordering wording (V-04 「在 `site` locator 按 V-05 解析成功之后」；V-05 「不可解析时只记 `stale-pin`，不再适用 V-04 邻接性」).
  - `tasks.md:195` (T019): adjacency clause now prefixed 「after the `site` locator resolves per T020」 and appends 「(an unresolvable site locator yields only `stale-pin`, adjacency not evaluated)」.
  - `tasks.md:196` (T020): becomes 「site locator resolution runs before the C-01 adjacency check: unresolvable site (missing file, heading 0 times or >1 times) → `stale-pin` only, adjacency not evaluated」.
- **Closure basis**: One precedence rule is now stated in both the declaration contract (C-01/C-03), the audit-entry label table (C-13), the data model (E-2 already said 「站点 locator 解析成功但…」; E-6/I-05/V-04/V-05 aligned), and both task rows (T019/T020). For every site declaration the two labels partition the predicates: locator unresolvable → `stale-pin` only; locator resolvable but adjacency fails → `invalid-declaration` only. No overlap, no gap; FR tags, `[green:]` claims, and `承载 FR` segments unchanged.

### r2-a3-F002 — HIGH · inconsistency — **closed**

- **Defect**: T042 (`tasks.md:251`) enumerated the spec-subtree allowed class as exactly three evidence paths (`test-evidence/`, `notes/`, `coverage-baseline.txt`) and omitted `.specify/features/120-pinning-methodology.md`; literal execution would classify `requirements.md`, `checklists/*`, `checkpoints/*`, `journal.md` and the 120 file as violations, contradicting C-25 / DoD-6 / SC-009 and T042's own `assert violation count 0`.
- **Fix**:
  - `tasks.md:251` (T042): classification classes changed from the three-path enumeration 「spec-subtree evidence class (`.specify/specs/132-pinning-audit/test-evidence/`, `.specify/specs/132-pinning-audit/notes/`, `.specify/specs/132-pinning-audit/coverage-baseline.txt`)」 to 「Expected Artifact Set member / `.specify/specs/132-pinning-audit/` path-prefix file (all files under the feature spec subtree: `requirements.md`, `checklists/`, `checkpoints/`, `journal.md`, `coverage-baseline.txt`, `test-evidence/`, `notes/`, per SC-009) / `.specify/features/120-pinning-methodology.md` / violation」.
- **Closure basis**: T042's allowed classes now equal the SC-009 / C-25 / DoD-6 allowed difference set exactly: EAS named members ∪ all files under the `.specify/specs/132-pinning-audit/` path prefix ∪ `.specify/features/120-pinning-methodology.md`. C-25 (`contracts/owner-and-sensors.contract.md:19`) already carried the correct definition (no edit needed). T042's `assert violation count 0` is now reachable under its own taxonomy; `承载 FR` / `[green:]` segments unchanged.

## PLAN-EDIT declarations

PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md — C-01 / C-03 明确 site locator 解析先行于邻接性判定（不可解析仅 `stale-pin`，解析成功后才适用邻接性 → `invalid-declaration`），修复 r2-a3-F001；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md — C-13 对齐 r2-a3-F001：`invalid-declaration` 邻接性以站点 locator 解析成功为前提，`stale-pin` 含标题缺失/重复且不再适用邻接性（10 标签闭集不变）；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/data-model.md — E-6 / I-05 / V-04 / V-05 同句对齐 r2-a3-F001 解析先行归属规则；分类=minor

## Non-plan-owned edits

- `.specify/specs/132-pinning-audit/tasks.md` — lines 195 (T019), 196 (T020) 对齐 r2-a3-F001；line 251 (T042) 对齐 r2-a3-F002（允许类 = SC-009 / C-25 / DoD-6 允许差异集）。
- Left unchanged: `requirements.md` (FR/SC semantics untouched; `**Input**` verbatim intact), `Related Feature` binding, `.specify/constitution.md`, feature status (`Planned`), `contracts/owner-and-sensors.contract.md` (C-25 already correct), all checklists, plan.md / quickstart.md / research.md / feature-ref.md.

## Corrections in passing (disclosed)

- `account-clause-coverage.py` invoked in its declared `--spec-dir` form without `--freeze` (as specified in this stage's prompt); exit 0.

## Gates readings (all measured, full output in `test-evidence/repair-r2-gates.txt`)

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → exit 0, `status: ok`, 369 lines / 30 definition rows / 8 shared strings, 0 error / 0 warning.
- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → exit 0, `PASS`, 0 error / 0 warning.
- `pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit --repo .` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage plan ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `pre-analyze-check.py --stage tasks ...` → exit 0, `decision=pass`, errors=0, advisories=129.
- `decomposition-check.py --mode tasks --requirements ... --tasks ...` → exit 0, `decision=proceed`, fr_count 20 / task_count 48, reasons [].
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → exit 0, `status: ok`, 450 lines / 3 record(s), 6 labels pass(0), 0 error / 0 warning.
- `account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit` (no `--freeze`) → exit 0, `status: ok`, claimed clauses 33, FR universe 20 / FR uncovered 0, `[clause-uncovered] pass (785)`, `[coverage-baseline-delta] pass (0)`, `[clause-unparsable] fail (103)` (baseline-internal named-unparseable, 1 warning, non-blocking).
- Checklist not touched → `validate-checklist.py` not re-run.

## Closure summary

| Finding | Severity | Status |
|---------|----------|--------|
| r2-a3-F001 | HIGH | closed |
| r2-a3-F002 | HIGH | closed |

未发现异常
