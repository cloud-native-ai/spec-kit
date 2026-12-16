# analyze-r2-a3 findings — contracts × tasks × constitution (round 2, full rerun, read-only)

- Line: `129-docs-evidence-gate` / run `r20261216T075246Z-129a` / package `analyze-r2-a3`
- Read domain (evidence basis only): `.specify/specs/129-docs-evidence-gate/contracts/` (4 files, C-01…C-28), `.specify/specs/129-docs-evidence-gate/tasks.md`, `.specify/constitution.md`
- Method owner read for口径 only: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Out-of-domain note: `requirements.md` / `plan.md` / `data-model.md` / code / tests were NOT read (cross-domain; never used as判定依据). Feature registry is out of domain → feature-linkage lane not judged; contracts' `Feature:` lines and tasks.md:3–5 agree internally (`129-docs-evidence-gate` / `129 Docs Evidence Gate（文档证据门禁）`).
- Validation layer: not applicable to this worker package (analysis package, not a validator).
- Rerun basis: repair-r1 commit `62ea611af` touched 3 of the 4 contract files (`.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md`, `expression-gates-wiring.contract.md`, `validate-baseline.contract.md`); `tasks.md` and `.specify/constitution.md` were untouched by that commit (`git show --stat 62ea611af`). Full rerun performed over the entire read domain.

## Summary

- Round-1 closure (a3-F001…a3-F011): 1 fixed (a3-F001), 10 still-open as residue rows (M=5, L=5; H=0).
- New findings (r2-a3-F001…r2-a3-F004): C=0 / H=0 / M=2 / L=2.
- Structural checks passed (recomputable):
  - Contracts: 28 clauses C-01…C-28, each carries an `(FR…; SC…)` annotation; FR union = FR-001…FR-020 (20/20); SC union = SC-001…SC-010 (10/10); per-file `**FR 覆盖**` equals the union of its clause annotations for all 4 files.
  - tasks.md task rows = 35 (`T001`…`T035`, sequential); `[green: contracts/…#C-NN]` real claims = 28 across 22 rows, each of C-01…C-28 claimed exactly once and increasing per contract (one extra `\[green:` match is the Format example literal at tasks.md:69).
  - `[P]` rows = 7 (T001, T002, T003, T028, T029, T032, T033), write targets pairwise disjoint within each parallel group; `[blockedBy:]` on 31 rows, all resolve to existing earlier tasks, no cycles, every T006+ row transitively depends on T005; no `[~]` rows.
  - Tests Mode ON (tasks.md:10); GATE-1…GATE-5 present (tasks.md:29–33); DoD-1…DoD-6 present (tasks.md:18–23).
  - Task `承载` FR union = 20/20; rows without `承载` = T002, T035 only.
  - Task-row `承载` vs green-claimed clause FR union: 7 mismatches from a3-F004 unchanged, plus 1 newly detected T011 row (r2-a3-F002) = 8 rows total.
  - Plan-Derived Coverage table has 22 rows matching basis "22 成员"; row 10 (a3-F011) and row 11 (r2-a3-F003) drifts remain.

---

## Round-1 closure table (a3-F001…a3-F011)

| ID | Severity | Status | Evidence |
|----|----------|--------|----------|
| a3-F001 | HIGH | **fixed** | repair-r1 `62ea611af` defines the day axis: evidence-face C-03 :14, C-04 :15, C-05 :20; expression-gates C-17 :13, C-19 :15; traceability :31. "同日 = 新内容提交的 `%cs` 与提交前 as-of 基线同日"; 跨日 `[旧基线日, 新提交日)` fresh→`as-of-stale` flip is explicitly allowed and deterministic; `as-of < min` / `≥ max` readings stay identical. Round-1 counterexample (HEAD 2026-12-10, as-of 2026-12-15, commit 2026-12-16) now falls under the allowed deterministic cross-day flip; C-03/C-04/C-05/C-19 no longer conflict. Residual wording defect in C-04 tracked branch recorded as r2-a3-F001. |
| a3-F002 | MEDIUM | still-open | C-18 (expression-gates :14) and T013 (:182) unchanged; still omit the four C-05 (:17, :20) mechanical qualifiers (ASCII-letter path segment, leading `./`/`../`, markdown label text as content tokens, missing-parent/unreadable-blob/`old == new`). |
| a3-F003 | MEDIUM | still-open | C-05 (:18) and T012 (:181) unchanged; tokenization regex still lacks digit runs, ASCII/CJK adjacency, edge `-`/`_`/`'`, and token precedence vs `->`. |
| a3-F004 | MEDIUM | still-open | tasks.md T015 :195, T016 :196, T017 :197, T020 :200, T028 :230, T030 :232, T032 :243 unchanged (same set diffs as round 1); same-class new instance T011 tracked as r2-a3-F002. |
| a3-F005 | MEDIUM | still-open | dual-identity C-25 :35 SC set excludes SC-009; C-28 :38 cites one-shot `test-evidence/verbatim-check.txt`; T003 :132 writes `verbatim-check-implement.txt`; T004 :142 guard classes (a)-(h) have no verbatim/substring class; T027 :229 closes only (a)-(h); constitution :287. Unchanged by repair-r1. |
| a3-F006 | MEDIUM | still-open | tasks.md GATE-4 :32 asserts status lines only for final-path SC-001…SC-005; T034 :245 mandates `SC-NNN_<field>` blocks for SC-001…SC-010; constitution :325 Pre-Status-Flip Gate requires a status line for every SC. Unchanged. |
| a3-F007 | LOW | still-open | traceability rows still drift: evidence-face :32 `C-06 / C-07 | FR-015, FR-018` (C-07 declares FR-005, FR-018) drops FR-005; expression-gates :24 `C-17 / C-18 / C-19 | FR-002, FR-004, FR-005, FR-006, FR-012, FR-013, FR-014` (C-18 declares FR-007) drops FR-007. Recomputed; only evidence-face :31 was edited by repair-r1. |
| a3-F008 | LOW | still-open | evidence-face :20 vs dual-identity :30 C-25(c) "首提交/混合/空白改动" and T004 :142 "(first commit, mixed change, whitespace-only change)" vs T012 :181 full conservative list. Unchanged. |
| a3-F009 | LOW | still-open | "六面封闭集" still undefined in evidence-face :23 and expression-gates :18 (compare four-face enumeration evidence-face :21); no owner path/anchor. Unchanged by repair-r1 (C-22 :18 edit added only the engine-invocations authoring permission). |
| a3-F010 | LOW | still-open | validate-baseline C-14 :18 still has no ordering rule for the `removed` array; C-09 :13 canonical serialization covers stored `entries` only (repair-r1 edited only the owner-doc parenthetical at :13/:26). |
| a3-F011 | LOW | still-open | tasks.md :50 row 10 owning list `T005, T024, T028, T033, T034` vs T032 :243 writing `verification.md` § Scope readings; T024 :215, T028 :230, T033 :244 write other files. Unchanged; same-table new instance row 11 tracked as r2-a3-F003. |

---

## New findings (round 2)

### r2-a3-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:15` (C-04; contrast `:14` C-03)
- **statement**: Repair-r1 generalized C-04's same-day parity sentence to both untracked and tracked content-change branches (`tracked 内容改动即与该文件最近内容提交 %cs 同日`), but the pre-commit parenthetical in the same sentence still fixes the baseline to HEAD date ("此时提交前（基线 = `HEAD` 日期）"). For a tracked content change, C-03 and the same sentence's first parenthetical fix the pre-commit baseline at the file's most recent content commit `%cs`, which differs from HEAD date whenever HEAD has advanced on another file. The clause thus states two different pre-commit baselines for the tracked branch.
- **evidence**: line 15 verbatim: "**同日** = 新内容提交的 `%cs` 与提交前 as-of 基线同日（untracked 即与 `HEAD` 提交日期同日；tracked 内容改动即与该文件最近内容提交 `%cs` 同日；等价于基线未推进）——此时提交前（基线 = `HEAD` 日期）与提交后（基线 = 该提交 `%cs` = 同一日期）的四项读数（退出码、face 状态、finding 集、degradation 集）MUST 一致、不因提交动作翻转"; C-03 (:14) "`as-of` 基线 MUST 是**该文件最近一次内容提交**的 `%cs` 提交日期". Counterexample (recomputable from clause text): HEAD commit on 2026-12-12 (other file), tracked `docs/a.md` last content commit 2026-12-10; pre-commit baseline for `docs/a.md` is 2026-12-10 per C-03, not HEAD date 2026-12-12.
- **propagation_surface**: tasks.md T004(b) (:142), T009 (:167), T021 (:212) → `scripts/python/doc-consistency-check.py` baseline resolver and same-day parity guard classes (b)/(e) → SC-002/SC-005 readings in `verification.md` (T034 :245)

### r2-a3-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/tasks.md:169` (T011) vs `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:13` (C-17)
- **statement**: T011's `承载 FR-…` list omits FR-002 declared by the clause it green-claims (C-17). This is the same attribution-drift class as still-open a3-F004, which enumerated 7 rows and missed T011; the class now spans 8 task rows.
- **evidence**: T011 (:169): "承载 FR-004、FR-005、FR-012、FR-014 [green: contracts/expression-gates-wiring.contract.md#C-17]"; C-17 (:13) annotation "(FR-002, FR-004, FR-005, FR-012, FR-014; SC-007)". Set difference = {FR-002}. Recomputable row-by-row by union over the green-claimed clause annotations.
- **propagation_surface**: tasks.md → clause/FR coverage accounting (T002 :131) → SC/FR evidence mapping in `verification.md` (T034 :245)

### r2-a3-F003
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/tasks.md:51` (Plan-Derived Coverage row 11) vs `:130` (T001), `:245` (T034), `:246` (T035), `:31` (GATE-3)
- **statement**: Row 11 lists Entry `tasks.md`, Action `produce`, Owning task(s) `T001, T034`, Note "this task list; open-row closure check in GATE-3". Neither T001 (writes `notes/pre-change-measurements.md` and re-verifies plan/research/data-model/feature-ref read-only) nor T034 (closes `verification.md`) produces or checks `tasks.md`; the GATE-3 open-row check named in the Note is executed by T035. Same defect class as still-open a3-F011 (row 10).
- **evidence**: quoted row :51; T001 (:130) writes `.specify/specs/129-docs-evidence-gate/notes/pre-change-measurements.md`; T034 (:245) closes `.specify/specs/129-docs-evidence-gate/verification.md`; T035 (:246) "run GATE-1…GATE-5 check commands"; GATE-3 (:31) `grep -cE '^- \[[ >]\]' .specify/specs/129-docs-evidence-gate/tasks.md returns 0`.
- **propagation_surface**: `tasks.md` Plan-Derived Coverage accounting → T035 (:246) closure audit

### r2-a3-F004
- **severity**: LOW
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/validate-baseline.contract.md:18` (C-14) vs `:14` (C-10), `:16` (C-12)
- **statement**: C-14 accepts optional `[--baseline <FILE>]` on `update-baseline` and pins only the default path (`<root>/docs/.speckit/validate-baseline.json`); it does not state the resolution base for an explicit relative `--baseline <FILE>`. The only `--baseline` path-resolution rule in the contract set is C-10's, which is scoped to `validate` ("以调用方当前工作目录为基准"). Two compliant implementations can resolve a relative update-baseline `--baseline` against caller CWD or against `--root`, yielding different target files and `path` display values (C-14 reuses C-12's display rule).
- **evidence**: C-14 (:18) signature "`--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>…]`" and "缺省基线路径 = `<root>/docs/.speckit/validate-baseline.json`" with no explicit resolution sentence; C-10 (:14) "提供 `--baseline <FILE>` 时，`validate` MUST 保持只读——…；`--baseline` 的路径解析以调用方当前工作目录为基准"; "路径解析" occurs only at validate-baseline :14 in the read domain.
- **propagation_surface**: tasks.md T018 (:198) → `skills/external/create-docs/scripts/docs-utils.py` `update-baseline` → guard class (d) (dual-identity :31) / T020 (:200) boundary verification

---

## Residue rows (round-1 still-open, carried unchanged)

- a3-F002 — MEDIUM / inconsistency / `contracts/expression-gates-wiring.contract.md:14`, `tasks.md:182` / statement & evidence as round-1 (C-18 omits four C-05 qualifiers; see closure table) / surface `shared/workflow/expression-gates.md` → T013 → OSOT guard C-25(g) (:34) / T030 (:232)
- a3-F003 — MEDIUM / ambiguity / `contracts/evidence-face.contract.md:18`, `tasks.md:181` / C-05 tokenization regex undefined for digit runs, adjacency, edge separators, `->` precedence / surface `doc-consistency-check.py` T012 → guard class C-25(c) (:30)
- a3-F004 — MEDIUM / inconsistency / `tasks.md:195,196,197,200,230,232,243` / 7 task rows' `承载` FR lists ≠ union of green-claimed clause FRs / surface clause/FR coverage accounting (T002) → `verification.md` (T034)
- a3-F005 — MEDIUM / coverage-gap / `contracts/dual-identity-and-guards.contract.md:35,38`, `tasks.md:132,142,245`, `.specify/constitution.md:287` / SC-009 has no automated guard class / surface guard suite → SC-009 evidence in `verification.md` (T034)
- a3-F006 — MEDIUM / coverage-gap / `tasks.md:32,245`, `.specify/constitution.md:325` / GATE-4 verifies only final-path SC-001…SC-005 status lines; no check for SC-006…SC-010 status lines / surface Completion Gate readings (T035) → status flip
- a3-F007 — LOW / inconsistency / `contracts/evidence-face.contract.md:32`, `contracts/expression-gates-wiring.contract.md:24` / traceability rows drop FR-005 and FR-007 respectively / surface contract traceability consumers / review audit
- a3-F008 — LOW / coverage-gap / `contracts/evidence-face.contract.md:20`, `contracts/dual-identity-and-guards.contract.md:30`, `tasks.md:142,181` / C-25(c) and T004 reduce the C-05 conservative list / surface guard suite class (c) → C-05 conservative branches
- a3-F009 — LOW / underspecification / `contracts/evidence-face.contract.md:23,21`, `contracts/expression-gates-wiring.contract.md:18` / "六面封闭集" undefined, no owner path/anchor / surface `expression-gates.md` rewrite (T023) and OSOT guard C-25(g) / T030
- a3-F010 — LOW / underspecification / `contracts/validate-baseline.contract.md:18,13` / C-14 gives no ordering rule for the `removed` array / surface `docs-utils.py` T018 → guard class C-25(d) (:31)
- a3-F011 — LOW / inconsistency / `tasks.md:50,243,215,230,244` / Plan-Derived Coverage row 10 owning-task list mismatches its own Note and T032's write of `verification.md` § Scope readings / surface `tasks.md` coverage accounting → T035 closure audit

---

## Constitution alignment (in-domain check)

- II / X / XIV / XV / XVII / XXI / XXV / XXVI: no new conflict found in the read domain; C-22 (OSOT single definition points), C-28 (verbatim Input, scope closure, Closed-Set Claims five elements, writing discipline), C-06/C-15/C-27 (Script Interface Contract), and T032 (scope closure / writing-discipline audit) align with the respective principles. Registry-facing checks (II) are cross-domain and not used as判定依据.
- IV (Test-First): residue a3-F005 remains open (MEDIUM, not re-tiered; SC-009 evidence-only, no guard class).
- VII (Workflow Gates): residue a3-F006 remains open (MEDIUM; GATE-4 vs Pre-Status-Flip Gate status-line requirement).
- IX (Framework Scope Discipline): C-28 / T032 forbid new daemon, service, linter, second classification data file or new command; no task mandates such machinery.
- XIV (OSOT): residue a3-F009 remains open (MEDIUM referent for 六面封闭集 missing); C-22 now grants the engine-invocations.md § Validate authoring surface consistently with C-09 :13/:26.

## Systemic observation (cluster, no severity inflation)

Repair-r1 cleanly closed the HIGH day-axis contradiction (a3-F001) and its four cross-references, but left a one-token-class residual in the same sentence: the C-04 tracked-branch baseline parenthetical was not updated alongside the new tracked definition (r2-a3-F001). The pre-existing weak surface — hand-maintained projection copies of clause annotations (a3-F004, a3-F007, a3-F011, plus new T011/r2-a3-F002 and row 11/r2-a3-F003) — is unchanged; derivation from clause annotations remains the remediation direction. The remaining medium residues (a3-F002/F003/F005/F006) keep the contract set's two unpinned mechanical boundaries (C-18 qualifiers, C-05 tokenization) and two guard/gate coverage gaps (SC-009, GATE-4) open.

ANOMALY: 未发现异常
