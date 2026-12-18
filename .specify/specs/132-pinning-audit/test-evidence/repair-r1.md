# repair-r1 — analyze round 1 gate repair (132-pinning-audit)

- **Line / Feature**: `132-pinning-audit` (Feature 132 Pinning Audit)
- **Stage**: analyze gate repair loop 1 (`repair-r1`, non-`/speckit.*` stage command)
- **Date**: 2026-12-18
- **Inputs**: `.specify/specs/132-pinning-audit/test-evidence/analyze/a1-findings.md`, `a2-findings.md`; verification verdicts `wp/132-pinning-audit-verify-{a1-f001,a1-f002,a2-f001}.verdict.json` (confirm 3 / downgrade 0 / reject 0)
- **Harness**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`
- **Plan constraint**: plan_constraint=active since 2026-12-18T03:18:00Z; plan_commit=9989095c9; approved_baseline_commit=9989095c9
- **Anomaly line**: 未发现异常

## Findings → fixes (closure)

### a1-F001 — HIGH · inconsistency — **closed**

- **Defect**: SC-005 (requirements.md:317) required 「既有 pinning 守卫绿」 (absolute green) while SC-007 (:319) / FR-019 (:224) set the acceptance criterion for the same guard set to zero new failures vs the frozen baseline (`comm -13` empty); mutually incompatible criteria for the same object.
- **Fix**:
  - `requirements.md:317` (SC-005): 「既有 pinning 守卫绿」→「既有 pinning 守卫相对冻结基线零新增失败（失败名 `comm -13` 为空，判据同 SC-007 / FR-019）」；criterion line widened to 「守卫输出与基线差集读数」.
  - `requirements.md:284` (RS-009 Joint acceptance): 「既有闭集与计量守卫绿（SC-005）」→「既有闭集与计量守卫相对冻结基线零新增失败（SC-005、SC-007）」.
  - `requirements.md:111` (US3 Independent Test): 「（或按 120 契约同批更新且守卫绿）」→「（或按 120 契约同批更新且相对冻结基线零新增失败）」.
  - `contracts/owner-and-sensors.contract.md:27` (traceability cell): 「既有闭集与计量守卫绿」→「既有闭集与计量守卫相对冻结基线零新增失败」.
  - `checklists/requirements-quality-2026-12-18.md:63` (CHK029): quote aligned to the repaired SC-005 criterion (same question dimensions/trace anchors kept; closure note appended).
- **Closure basis**: Only the relative frozen-baseline criterion (`comm -13` empty) remains in requirements/contracts/checklist; SC-005 no longer asserts absolute green and is consistent with SC-007 / FR-019.

### a1-F002 — HIGH · inconsistency — **closed**

- **Defect**: SC-009 (requirements.md:321) defined the allowed difference set as `plan.md` § Expected Artifact Set named members ∪ 「本特性规格子树证据类」 — an undefined aggregate — omitting mandatory outputs (`checklists/requirements-quality-2026-12-18.md`, `checkpoints/`, `journal.md`, `.specify/features/120-pinning-methodology.md`), so the containment claim was not mechanically decidable.
- **Fix**:
  - `requirements.md:321` (SC-009): allowed difference set = `plan.md` § Expected Artifact Set named members (derived from edited sources/dependency map or pinned by a guard) ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下的全部文件（按路径前缀机械判定：含 `requirements.md`、`checklists/`（含 dated 清单与 recheck）、`checkpoints/`、`journal.md`、`coverage-baseline.txt`、`test-evidence/` 及后续阶段在该子树内落盘的规格 / 证据文件） ∪ `.specify/features/120-pinning-methodology.md`（clarify 绑定注记）. The term 「本特性规格子树证据类」 is removed from SC-009.
  - `plan.md:37` (Constraints), `:88` (Constitution Check XXVI), `:92` (Re-check), `:433` (Phase 1 Evidence row): references aligned to the same path-prefix definition / SC-009 pointer; stale aggregate phrase removed.
  - `contracts/owner-and-sensors.contract.md:19` (C-25) and `:29` (traceability): 「规格子树证据类」 replaced by SC-009 allowed-difference-set definition (EAS ∪ `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`).
  - `tasks.md:23` (DoD-6): 「规格子树证据类」 replaced by the same SC-009 allowed-difference-set definition.
  - `checklists/requirements-quality-2026-12-18.md:81` (CHK038): item quote aligned to the explicit path set (question anchors/trace kept).
- **Closure basis**: Allowed difference set is now mechanically decidable (named path prefix + explicitly named 120 file + named EAS members); every mandatory path flagged by the finding is covered; no undefined aggregate term remains in current requirements/plan/contracts/tasks.

### a2-F001 — HIGH · inconsistency — **closed**

- **Defect**: the predicate 「主 `site` 不在 `sites` 内」 was assigned to two different finding labels: E-5a → `emphasis-incomplete` while E-1/V-03 treated it as a field-matrix violation (E-6 `invalid-declaration`, I-01).
- **Decision**: single label = `emphasis-incomplete` (already mandated by FR-007 requirements.md:200 and E-5a / C-06); `invalid-declaration` explicitly excludes this predicate.
- **Fix**:
  - `data-model.md:18` (E-1 `sites` field rule): removed 「含主 `site`」 from field-matrix constraints; states membership is judged by E-5a, out-of-set = `emphasis-incomplete`, not a field-matrix violation.
  - `data-model.md:64` (E-5a): explicit 「唯一标签；不记 `invalid-declaration`」.
  - `data-model.md:77` (E-6): `invalid-declaration` excludes 主 `site` 不在 `sites` 内; `emphasis-incomplete` enumerates the three E-5a cases.
  - `data-model.md:120` (I-01): malformed constraints exclude the predicate; assigns it to E-5a `emphasis-incomplete`.
  - `data-model.md:121` (I-02), `:123` (I-04): `sites` membership wording aligned (越界记 `emphasis-incomplete`).
  - `data-model.md:138` (V-03): 主 `site` 不在 `sites` 内 → `emphasis-incomplete` (E-5a), not a field-matrix violation; other violations tagged `invalid-declaration`.
  - `requirements.md:172` (Edge: key constraints) and `:198` (FR-005): removed 主 `site` 属于 `sites` from key-constraint violations; assigns it to FR-007 `emphasis-incomplete` (not `invalid-declaration`).
  - `contracts/declaration-and-emphasis.contract.md:13` (C-02): membership routed to C-06 (`emphasis-incomplete`, not field-matrix violation).
  - `contracts/audit-entry.contract.md:17` (C-13): `invalid-declaration` explicitly excludes 主 `site` 越出 `sites`; label assigned to `emphasis-incomplete`.
  - `tasks.md:195` (T019): primary `site` membership judged by the emphasis rule in T023 as `emphasis-incomplete`, not an `invalid-declaration` field constraint.
- **Closure basis**: E-1 / E-5a / E-6 / I-01 / I-02 / I-04 / V-03 / FR-005 / Edge / C-02 / C-13 / T019 all assign the predicate to `emphasis-incomplete` only; no rule routes it to `invalid-declaration`.

## PLAN-EDIT declarations

PLAN-EDIT: .specify/specs/132-pinning-audit/data-model.md — 统一 a2-F001「主 `site` 不在 `sites` 内」唯一 finding 标签为 `emphasis-incomplete`（E-1 / E-5a / E-6 / I-01 / I-02 / I-04 / V-03 对齐）；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md — C-02 对齐 a2-F001（主 `site` 归属归 C-06/`emphasis-incomplete`，不属字段矩阵违规）；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md — C-13 对齐 a2-F001（`invalid-declaration` 明确不含主 `site` 越出 `sites`，该情形归 `emphasis-incomplete`）；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md — C-25/可追溯性行对齐 a1-F002 SC-009 允许差异集定义（路径前缀 + 120 绑定注记）与 a1-F001 守卫零新增失败判据；分类=minor
PLAN-EDIT: .specify/specs/132-pinning-audit/plan.md — Constraints / XXVI / Re-check / Phase 1 表对齐 SC-009 允许差异集路径前缀定义，消除「规格子树证据类」未定义聚合词；分类=minor

## Non-plan-owned edits

- `.specify/specs/132-pinning-audit/requirements.md` — lines 111, 172, 198, 284, 317, 321 (SC-005 / SC-009 fixes + same-predicate alignment in FR-005 / Edge / RS-009 / US3).
- `.specify/specs/132-pinning-audit/tasks.md` — lines 23 (DoD-6), 195 (T019).
- `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md` — lines 63 (CHK029), 81 (CHK038); items kept unchecked, trace anchors unchanged.
- Left unchanged: `.specify/specs/132-pinning-audit/checklists/requirements.md` (requirements-stage historical checklist, dated record), `**Input**` verbatim text, `Related Feature` binding, `.specify/constitution.md`, feature status (`Planned`).

## Corrections in passing (disclosed)

- `account-clause-coverage.py` does not declare `--spec`; the literal brief command exits 2 (`unrecognized option: --spec`). Ran the tool's declared form `--spec-dir .specify/specs/132-pinning-audit` (no `--freeze`) per its `--help` / `tasks.md` T002 and a3 precedent — exit 0. Both readings are in `repair-r1-gates.txt`.

## Gates readings (all measured, full output in `test-evidence/repair-r1-gates.txt`)

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → exit 0, `status: ok`, 369 lines / 30 definition rows / 8 shared strings, 0 error / 0 warning.
- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → exit 0, `PASS`, 0 error / 0 warning.
- `pre-analyze-check.py --stage requirements --spec-dir .specify/specs/132-pinning-audit --repo .` → exit 0, `stage=requirements decision=pass errors=0 advisories=129 waived=0`.
- `pre-analyze-check.py --stage plan ...` → exit 0, `stage=plan decision=pass errors=0 advisories=129 waived=0`.
- `pre-analyze-check.py --stage tasks ...` → exit 0, `stage=tasks decision=pass errors=0 advisories=129 waived=0`.
- `decomposition-check.py --mode tasks --requirements ... --tasks ...` → exit 0, `decision=proceed`, fr_count 20 / task_count 48, reasons [].
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → exit 0, `status: ok`, 450 lines / 3 record(s), 6 labels pass(0), 0 error / 0 warning.
- `account-clause-coverage.py --spec .specify/specs/132-pinning-audit` (literal brief form) → exit 2, `unrecognized option: --spec`; corrected `--spec-dir` form (no `--freeze`) → exit 0, `status: ok`, `[fr-uncovered] pass (0) — 20 of 20 FRs cited from citation groups`, `[clause-uncovered] pass (785)`, `[coverage-baseline-delta] pass (0)`, `[clause-unparsable] fail (103)` (baseline-internal named-unparseable, 1 warning, non-blocking).
- `validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → exit 0, `status: ok`, 40 items / 40 traceable / ratio 1.0, 0 error / 0 warning.

## Closure summary

| Finding | Severity | Status |
|---------|----------|--------|
| a1-F001 | HIGH | closed |
| a1-F002 | HIGH | closed |
| a2-F001 | HIGH | closed |

未发现异常
