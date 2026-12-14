# Analyze Repair Record — Round 2 — line 125-gitignore-discipline

- **Run**: `r20261214T125243Z-125a` · stage `repair-r2` · date 2026-12-14
- **Base commit**: `763cdc3f9` (worktree HEAD before this repair commit)
- **Authority**: Round 2 findings `test-evidence/analyze/r2-a1-findings.md`, `r2-a2-findings.md`, `r2-a3-findings.md` + validation verdicts in `.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/wp/125-gitignore-discipline-analyze-r2-*.verdict.json`. Confirmed HIGH 4: `r2-a2-F009`, `r2-a2-F010`, `r2-a2-F011`, `r2-a3-F001`. `r2-a3-F002` rejected (baseline watchlist length is 11; no edit). Remaining MEDIUM/LOW unvalidated → deferred by name.
- **Write surface**: `.specify/specs/125-gitignore-discipline/` (`plan.md`, `data-model.md`, `research.md`, `feature-ref.md`, `tasks.md`, `test-evidence/`), `.specify/features/125-gitignore-discipline.md`. No requirements / contracts semantic edit (Round-1 wording kept); no constitution / instructions / template / source edit; no existing spec directory touched; no push; no dispatch; no state spine.
- **Scope discipline**: FR ids / SC ids / STR ids / C-ids unchanged (23 FR / 10 SC / 24 clauses / 30 tasks); green points 24/24 intact; no scope or architecture direction change.

## 1. Confirmed HIGH findings → disposition

| ID | Disposition | Change | Locations |
|----|-------------|--------|-----------|
| `r2-a2-F009` | fixed | Synced the residual default-query candidate ignore wording to the Round-1 C-09/C-11 contract semantics `git check-ignore --no-index --stdin -z`: T-002 decision now anchors candidate ignore judgment on `--no-index` (staged/tracked candidates report `.gitignore` hits); antithesis is the rejected default-query alternative; measurement, sacrifice and revision trigger updated; M-05, C-D3 and E-5 verdict order aligned; `tracked-ignored` finding scan keeps `git ls-files -z` + the same `--no-index` query and stays report-only. | `plan.md:112-121` (T-002); `research.md:82-86` (M-05), `:185-189` (C-D3); `data-model.md:57` (E-5) |
| `r2-a2-F010` | fixed | Removed the undefined "带日期" predicate everywhere in the design artifact set and aligned to C-23/SC-009's path-family predicate (evidence-sink class = all files under `.specify/specs/125-gitignore-discipline/test-evidence/` and `notes/` plus spec-root `coverage-baseline.txt`); `dated-record` exception condition now cites the owner definition (FR-015(3)/C-15(3)) and gives a decidable condition (path in evidence-sink class or declared via `--intended` / `--intended-file`); guard assertion surface and SC evidence rows name the same predicate. | `plan.md:36` (Storage), `:471` (Phase 1 evidence row); `data-model.md:71-72` (E-6 carrier), `:82` (E-7 dated-record), `:149` (I-10); `research.md:157-159` (Q7); `feature-ref.md:82` (SC-006) |
| `r2-a2-F011` | fixed | Aligned the allowed-delta derivation to the current SC-009/C-23 wording: allowed delta = 33 named members of `plan.md` § Expected Artifact Set ∪ evidence-sink class (path-family predicate, mechanically recomputed); `sync-mirrors.py` / `generate-instructions.sh` dependency maps only verify the mirror/projection subset; baseline = `aaccec31d`; the comparison-unit definition is stated at its first in-domain occurrence (plan Constraints) and mirrored in I-10 and feature-ref SC-009. | `plan.md:41` (Constraints); `data-model.md:149` (I-10); `feature-ref.md:85` (SC-009) |
| `r2-a3-F001` | fixed | Synced stale task semantics in T011/T012 to the repaired C-09/C-11/C-20(b): T011 runs `git -C <repo> check-ignore --no-index --stdin -z` (`--no-index` covers tracked/staged paths); T012 verdict order uses the same `--no-index` query semantics so staged/tracked ignored candidates without authorization judge `ignored` (C-20(b) fixture satisfiable); task-row format, 24/24 green points and FR/SC tags preserved. | `tasks.md:174` (T011), `:175` (T012) |

## 2. Incidental wording sync (non-blocking, same write surface)

- `.specify/features/125-gitignore-discipline.md:33` — `check-ignore` query synced to `git check-ignore --no-index --stdin -z`.
- `.specify/features/125-gitignore-discipline.md:35` — "既有带日期记录面" synced to the current-run record surface (evidence-sink class files or session/closeout records).
- `.specify/features/125-gitignore-discipline.md:78` — "五项为例外下限且封闭" → "包含且仅含五项（不增不减）" (FR-015 / A-07 aligned).
- `.specify/features/125-gitignore-discipline.md:80` — `classify` default-query wording synced to `--no-index` candidate judgment + same-query `tracked-ignored` scan.

## 3. PLAN-EDIT declarations (plan-owned design artifacts; wording alignment only)

- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/plan.md — r2-a2-F009（T-002 decision/antithesis/evidence/trigger 统一到 --no-index）、r2-a2-F010（Storage 记录面、Phase 1 证据表改为 C-23 证据落点类路径族谓词）、r2-a2-F011（Constraints 允许差异集=33 具名成员 ∪ 证据落点类，首次给出比较单元定义）；分类=minor`
- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/data-model.md — r2-a2-F009（E-5 判定序第 1 步 --no-index）、r2-a2-F010（E-6 承载面、E-7 dated-record 条件引用 owner 定义+可判条件、I-10 路径族谓词）、r2-a2-F011（I-10 比较单元与允许差异集机械复算口径）；分类=minor`
- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/research.md — r2-a2-F009（M-05 与 C-D3 候选判定统一 --no-index）、r2-a2-F010（Q7 dated-record 可判条件与 owner 定义指针）；分类=minor`
- `PLAN-EDIT: .specify/specs/125-gitignore-discipline/feature-ref.md — r2-a2-F010（SC-006 证据行补 dated-record/证据落点类路径族谓词）、r2-a2-F011（SC-009 证据行补比较单元与允许差异集机械复算口径）；分类=minor`

## 4. Gate readings

All deterministic gates re-run after the edits; readings in `test-evidence/repair-r2-gates.txt`:
`validate-requirements.py` 0 error / 0 warning · `validate-tasks.py` PASS 0/0 · `decomposition-check --mode tasks` decision=proceed (fr 23, tasks 30) · `pre-analyze-check --stage requirements|plan|tasks` decision=pass errors=0 (101 advisories, all pre-existing missing-path class) · `clause_extract.py` 24 clauses intact · `account-clause-coverage.py` status ok (FR 23/23, uncovered beyond baseline 0).

## 5. Deferred (named)

- **Rejected finding**: `r2-a3-F002` — validator verdict `reject` (severity `none`); baseline `DOUBLE_LANDING_WATCHLIST` length is 11 (`tests/contract/test_fast_fail_discipline.py:1307` pins 11), so C-06/T018 `11→12` / 12th-entry stands; no edit made.
- **Unvalidated MEDIUM/LOW (Round 2 detection only; not dispatched to validation wave)**:
  - `r2-a2` carried-over MEDIUM/LOW: `r2-a2-F001`..`r2-a2-F008` (research M-07 missing, M-06 mismatch, authority/V-05 weakening, notes/ path family provenance, inherited blockers 124 missing, Scale/Scope 6+6 summary, analogous-command count, etc.).
  - `r2-a2-F012` (MEDIUM) — session / closeout authorization landing surface vs containment (`test-evidence/`/`notes/` only) not aligned; left untouched (unvalidated, outside confirmed HIGH scope).
  - `r2-a3` MEDIUM/LOW: `r2-a3-F003`..`r2-a3-F011` (C-24 four scan surfaces unmapped in T027/GATE-1; T025 lacks downstream dependent; CLI option/exit ambiguities; JSONL non-object line ambiguity; GATE-4 final-path SC status check; non-git stdout shape; C-01 evidence filename anchor; task requirement-tag drift; coverage row 34 owner mapping).
  - `r2-a1` unvalidated MEDIUM/LOW findings (refer to `test-evidence/analyze/r2-a1-findings.md`); `r2-a1-F018` residual feature-detail wording repaired incidentally above.
- **Out-of-write-surface notes (not edited)**: Round-1 contract/requirements texts C-12 (gate-interface.contract.md:16) / C-15(3) (owner-page-rules.contract.md:13) / FR-015 (requirements.md:226) still carry the attributive "带日期记录面"/"带日期/版本化" wording without an explicit path-family predicate; in-domain design artifacts now cite the owner definition plus a decidable `--intended` / evidence-sink condition. Editing requirements/contracts semantics is outside this repair's scope (`勿改其语义`).
