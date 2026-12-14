# Analyze Repair Record — Round 1 — line 125-gitignore-discipline

- **Run**: `r20261214T125243Z-125a` · stage `repair-r1` · date 2026-12-14
- **Base commit**: `b8e7bcaea` (worktree HEAD before this repair commit)
- **Authority**: dispatch with 6 validation-confirmed HIGH findings (a1-F005, a1-F019, a3-F001, a3-F003, a3-F004, a3-F005); a1-F031 downgraded to MEDIUM; a3-F002 rejected (validator verdict `reject`, severity `none`); remaining MEDIUM/LOW unvalidated.
- **Write surface**: `.specify/specs/125-gitignore-discipline/requirements.md`, `contracts/`, `tasks.md`, `test-evidence/`. No constitution / instructions / template / source edits; no other spec directory touched; no `journal.md`; no state spine; no push.
- **Scope discipline**: FR ids / SC ids / STR ids / C-ids unchanged (23 FR / 10 SC / 24 clauses / 30 tasks); closed sets preserved; no scope or architecture direction change.

## 1. Confirmed HIGH findings → disposition

| ID | Disposition | Change | Locations |
|----|-------------|--------|-----------|
| `a1-F005` | fixed | Removed the unnamed "或取得显式授权" creation exit; FR-006 now permits only three named creation paths (① already-ignored sanctioned root, ② land ignore rule at correct owner per FR-007, ③ amend owner page per FR-015 closed-exception rule) and explicitly forbids a fourth exit. US2 AS1 and Edge Case "合法记录落入宽 pattern" aligned (the latter now names FR-015(4) recorded `git add -f` authorization). | `requirements.md:99` (US2 AS1), `:184` (Edge Cases), `:208` (FR-006) |
| `a1-F019` | fixed | FR-015 exception set rewritten as closed: "包含且仅包含以下五项", with explicit "MUST NOT 存在第六项" and owner-page amendment + wording sync requirement. A-07 rewritten from "下限且封闭" to "封闭五项（包含且仅包含该五项，不增不减）", consistent with FR-015 clarify and SC-006. | `requirements.md:226` (FR-015), `:268` (A-07) |
| `a3-F001` | fixed | Unified the ignore-predicate query on `git check-ignore --no-index --stdin -z`: C-09 no longer forbids `--no-index`; C-11 verdict order uses the same query so staged/tracked candidates covered by `.gitignore` receive `ignored` (or `ignored-authorized` with C-12 valid record); C-20(b) parenthetical names the same query. Semantic recheck on a temp repo: staged ignored path → default rc=1 empty, `--no-index` rc=0 reported; untracked ignored → both rc=0; tracked unignored → `--no-index` rc=1. C-09 / C-11 / C-20(b) now self-consistent and mechanically implementable. | `contracts/gate-interface.contract.md:13` (C-09), `:15` (C-11); `contracts/guard-and-wiring.contract.md:11` (C-20(b)) |
| `a3-F003` | fixed | Unified evidence-sink membership: C-23 now explicitly includes spec-root `.specify/specs/125-gitignore-discipline/coverage-baseline.txt` alongside the `test-evidence/` and `notes/` subtrees as a path-family predicate; aligned with tasks row 34, T002 (producer) and T026 (scope audit). | `contracts/guard-and-wiring.contract.md:14` (C-23) |
| `a3-F004` | fixed | C-23 containment claim rewritten to a mechanically derivable allowed-delta set: `plan.md` § Expected Artifact Set (33 named members) ∪ evidence-sink class (path-family predicate); generator dependency maps (`sync-mirrors.py`, `generate-instructions.sh`) are used only to verify the mirror/projection-pair subset, not to derive hand-authored members. Closed-Set Claims five elements stated in the same terms (baseline `aaccec31d`, comparison units, allowed set, complement assertion + structural invariants, zero undefined aggregates). | `contracts/guard-and-wiring.contract.md:14` (C-23); aligned in `requirements.md:325` (SC-009) |
| `a3-F005` | fixed | T029 now mandates exact `SC-NNN_<field>=<value>` blocks (`SC-001_status=pass` / `SC-002_status=pass` / `SC-003_status=pass` for final-path SCs) and produces the smoke record: execute one end-to-end smoke command over the feature's main flow, capture raw output into `.specify/specs/125-gitignore-discipline/test-evidence/smoke-2026-12-14.txt`, and write exactly one three-key block (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`) in `verification.md`. EAS row 11 Note now lists the smoke record. GATE-4 is satisfiable from declared task outputs; green points remain 24/24 and FR/SC coverage intact. | `tasks.md:51` (EAS row 11 Note), `:234` (T029) |

## 2. Incidental fixes (related MEDIUM, not blocking)

- `a1-F031` (downgraded MEDIUM): SC-009 rewritten to the same mechanical allowed-delta definition as C-23 (EAS 33 members ∪ evidence-sink class; dependency maps only for mirror/projection subset) — removes the alternative "被钉住的 drift guard 固定" derivation and undefined structural-invariant wording.
- `a3-F010` (MEDIUM): the "带日期证据文件" predicate in C-23 replaced by an explicit path-family predicate (`test-evidence/` and `notes/` subtrees + spec-root `coverage-baseline.txt`), making evidence-sink membership mechanically decidable.

## 3. PLAN-EDIT declarations (plan-owned `contracts/`, analyze-driven defect fixes)

- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md — a3-F001：C-09/C-11 候选忽略判定统一为 git check-ignore --no-index --stdin -z（覆盖已暂存/已跟踪路径），消除与 C-20(b) 的互斥；判决值集/退出码不变；分类=minor`
- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md — a3-F001/a3-F003/a3-F004（并及 a3-F010）：C-20(b) 注明经 --no-index 忽略查询判定；C-23 证据落点类补入 spec 根 coverage-baseline.txt 并改为路径族谓词，允许差异集改为 EAS 33 成员 ∪ 证据落点类（依赖映射仅用于镜像/投影对子集）；分类=minor`

## 4. Gate readings

All deterministic gates re-run after the edits; readings in `test-evidence/repair-r1-gates.txt`:
`validate-requirements.py` 0 error / 0 warning · `validate-tasks.py` PASS 0/0 · `decomposition-check --mode tasks` decision=proceed (fr 23, tasks 30) · `pre-analyze-check --stage requirements|plan|tasks` decision=pass errors=0 (101 advisories, all pre-existing missing-path class).

## 5. Deferred (named; outside the 6-HIGH blocking scope)

- Unvalidated MEDIUM/LOW findings (Round 1 detection only; not dispatched to validation wave): `a1-F001`..`a1-F004`, `a1-F006`..`a1-F018`, `a1-F020`..`a1-F030`, `a1-F032`..`a1-F034`; `a2-F001`..`a2-F008`; `a3-F006`..`a3-F009`, `a3-F011`..`a3-F014`. Refer to the three Round-1 findings files for detail.
- Out-of-write-surface residuals observed while repairing (not edited in this stage):
  - `.specify/features/125-gitignore-discipline.md:78` still carries "五项为例外下限且封闭" — owned by T028 / implement-stage feature-detail sync; requirements side now reads "包含且仅包含".
  - `plan.md:114-119` (T-003 decision: default `git check-ignore` for candidates) and `data-model.md:57` (E-5 "默认 git check-ignore") still describe the old default-only candidate query; contract C-09/C-11 now use `--no-index` per the dispatch's a3-F001 correction — plan-side sync needed at the next plan touch (out of this repair's write surface).
  - `plan.md:41`, `data-model.md:149` (I-10) still carry the old "由被编辑源 + 依赖映射派生 / 带日期证据文件" wording — same out-of-write-surface note; contract C-23 + SC-009 now carry the mechanical definition.
  - `a3-F011` (MEDIUM): GATE-4 still checks only final-path SC status lines (standard `templates/tasks-template.md` schema); T029 mandates all 10 `SC-NNN_status=` lines per Constitution VII. Left to the standard gate schema.

## 6. Unvalidated Findings (appendix)

- `a3-F002` — validator verdict `reject` (severity_after `none`). Core claim (baseline watchlist length 12, expected 12→13) contradicted by measurements: `DOUBLE_LANDING_WATCHLIST` actually holds 11 entries (`tests/contract/test_constitution_double_landing.py:51-63`; `tests/contract/test_fast_fail_discipline.py:1307` asserts `len(entries) == 11`), `Commission Fidelity` is not in the watchlist, and the 1.22.0 follow-up did not touch it — so C-06/T018's 11→12 / 12th entry is consistent with the tree. Kept here rather than silently dropped; no artifact edit made for it. (Validator also noted a separate pre-existing observation: the 1.22.0 Sync Impact Report's expected watchlist 12 was not landed by that follow-up — not a 125 defect.)
- Remaining MEDIUM/LOW rows from `a1-findings.md`, `a2-findings.md`, `a3-findings.md` were not validated (validation wave covers CRITICAL/HIGH only) and are deferred as listed in §5.
