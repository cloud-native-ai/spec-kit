# analyze-a3 findings — contracts × tasks × constitution (read-only)

- Line: `129-docs-evidence-gate` / run `r20261216T075246Z-129a` / package `analyze-a3`
- Read domain (evidence basis only): `.specify/specs/129-docs-evidence-gate/contracts/` (4 files, C-01…C-28), `.specify/specs/129-docs-evidence-gate/tasks.md`, `.specify/constitution.md`
- Method owner read for口径 only: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Out-of-domain note: `requirements.md` / `plan.md` / `data-model.md` / code / tests were NOT read (cross-domain; never used as判定依据). Feature registry is out of domain → feature-linkage lane not judged; contracts' `Feature:` lines and tasks.md:3–5 agree internally (`129-docs-evidence-gate` / `129 Docs Evidence Gate（文档证据门禁）`).
- Validation layer: not applicable to this worker package (analysis package, not a validator).

## Summary

- Findings: 11 → C=0 / H=1 / M=5 / L=5
- Structural checks passed (recomputable):
  - tasks.md task rows = 35 (`T001`…`T035`, sequential, 1 row each).
  - `[green: contracts/…#C-NN]` real claims = 28 across 22 task rows (T006…T032); each of C-01…C-28 claimed exactly once, increasing per contract. One extra `\[green:` match is the format example literal at tasks.md:69 (`<C-NN>`), not a claim.
  - `[blockedBy:]` references = 23 task rows, all resolve to existing earlier tasks, no cycles; all content-edit rows (T006+) transitively depend on T005; `[P]` rows = 7 (T001, T002, T003, T028, T029, T032, T033), write targets pairwise disjoint within each parallel group.
  - Clause FR union = FR-001…FR-020 (20/20); clause SC union = SC-001…SC-010 (10/10); task `承载` union = 20/20 FR.
  - Tests Mode ON (tasks.md:10) with guard module T004 → red run T005 → all content edits blocked by T005; GATE-1…GATE-5 present (tasks.md:29–33).

---

## Findings

### a3-F001
- **severity**: HIGH
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:14,15,20`; `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:15`
- **statement**: The pre/post-commit reading-parity MUST (C-04, C-19) cannot be satisfied together with the baseline-advancement MUST (C-03, C-05) when an `as-of` date lies in `[old baseline date, commit date)`. C-04 requires "同一工作树内容下提交前（基线 = HEAD 日期）与同日提交后（基线 = 最近内容提交日）的读数 MUST 一致（…不因提交动作翻转）" and C-19 requires "提交前与提交后的四项读数全部相同 … 同日提交不翻转", yet C-03/C-05 require a content commit to advance the baseline to its `%cs` date and require an `as-of` earlier than the new baseline to report `as-of-stale`. "同日" has no defined day-axis referent (reading day vs HEAD-commit day vs annotation `as-of` day); only if "同日" means `as-of == commit day` (or `HEAD day == commit day`) do the clauses agree, and neither C-04 nor C-19's first sentence states that precondition.
- **evidence**: Reproducible counterexample from the clause texts alone: HEAD commit date `2026-12-10`; untracked file annotated `as-of 2026-12-15`; gate read on `2026-12-16` → baseline = HEAD date `2026-12-10`, `2026-12-15 ≥ 2026-12-10` → pass, exit 0. Commit the same working-tree content on `2026-12-16` → baseline = commit `%cs` = `2026-12-16` (C-03), `2026-12-15 < 2026-12-16` → `as-of-stale` (C-04/C-05 line 20: "一次内容变更提交 MUST 仍推进基线（早于新基线的 as-of 仍报 as-of-stale）"), exit 1. The four-item reading set flips across a same-day commit. Same flip for a tracked file with uncommitted content change (pre-commit baseline = previous content commit date). C-19's tail "跨日按既有 as-of 语义" exists only in C-19, not in C-04, and still leaves the day-axis unnamed.
- **propagation_surface**: `plan.md → tasks.md` T004(b)/(e) (:142), T009 (:167), T013 (:182), T021 (:212) → `shared/workflow/expression-gates.md` rule sentence → guard classes C-25(b)/(e) (dual-identity-and-guards.contract.md:29,32) and `tests/contract/test_docs_evidence_gate.py`

### a3-F002
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:14` vs `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:17,20`; `.specify/specs/129-docs-evidence-gate/tasks.md:182`
- **statement**: C-18 requires the sole semantic owner (`shared/workflow/expression-gates.md` § 证据分级与 as-of) to "写出可机械判定的判据形态", but pins equality with C-05 / data-model E-4 only for "该封闭词集与标点集". It omits four mechanical qualifiers that C-05 makes normative: (1) a path-reference token needs at least one ASCII-letter segment, so pure-numeric date forms (`2026/10/24`) are not path tokens; (2) leading `./` / `../` are allowed parts of a path token; (3) Markdown link/image label text still participates in content tokens; (4) conservative content-commit cases include "文件在首父中不存在、任一 blob 不可读、`old == new`". An owner sentence written to C-18 literally (change `2026/10/24` → `2026/12/16`, or a missing-parent/unreadable-blob commit) can classify differently from C-05, producing an owner-vs-behavior divergence on the OSOT definition point.
- **evidence**: C-18 (:14) enumerates only "Markdown 链接目标、URL、含 `/` 的路径引用 token（可带 `#anchor`）" + closed word/punct sets + "混合改动、文件首次提交（无父版本）、仅空白/标点改动"; C-05 (:17) adds "标签文本仍按散文 token 参与内容比较" and "至少一个路径段含 ASCII 字母——纯数字段形态如日期 `2026/10/24` 不算路径 token" + "前导 `./` / `../`"; C-05 (:20) adds "文件在首父中不存在或任一 blob 不可读、`old == new`". T013 (:182) mirrors C-18 and omits the same qualifiers ("same closed frame word/punctuation sets as C-05 and data-model E-4").
- **propagation_surface**: `shared/workflow/expression-gates.md` § 证据分级与 as-of → tasks.md T013 (:182) → T012 implementation (:181) and OSOT guard C-25(g) (dual-identity-and-guards.contract.md:34) / T030 (:232)

### a3-F003
- **severity**: MEDIUM
- **category**: ambiguity
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:18`; `.specify/specs/129-docs-evidence-gate/tasks.md:181`
- **statement**: C-05 claims a deterministic tokenization ("按确定性正则切分为 token") but states only token classes: "ASCII 词含内部 `-` / `_` / `'`、CJK 连续段、`->`、其余非空白单字符标点". No class covers digit runs (e.g. `2026-12-16`, `v2`), ASCII/CJK adjacency, leading/trailing `-`/`_`/`'`, or the overlap between an ASCII word with internal `-` and the `->` token (e.g. `a->b`). The regex is not stated, so two compliant implementations can tokenize the same text differently and reach opposite `pointer-only` vs content verdicts, contradicting the clause's determinism claim.
- **evidence**: Quoted class list at evidence-face.contract.md:18 ("ASCII 词含内部 `-` / `_` / `'`、CJK 连续段、`->`、其余非空白单字符标点"); the only exclusions are pointer-frame tokens/words/punctuation in the same clause. No digit class or boundary precedence appears anywhere in the read domain (grep for tokenization rules returns only this clause and T012 at tasks.md:181).
- **propagation_surface**: `scripts/python/doc-consistency-check.py` T012 (:181) → guard class C-25(c) (dual-identity-and-guards.contract.md:30) → baseline-advancement verdicts in `expression-gates.md`

### a3-F004
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/tasks.md:195,196,197,200,230,232,243` vs contract clause annotations
- **statement**: In 7 task rows the `承载 FR-…` list does not equal the union of the FR sets of the clauses that row green-claims (`[green: …#C-NN]`). All 20 FRs remain covered at task level elsewhere, so this is attribution/traceability drift rather than lost FR coverage, but the clause→task→FR mapping is internally inconsistent between contracts and tasks.
- **evidence** (recomputable row-by-row against the clause annotations):
  - T015 (:195) `承载 FR-008、FR-009` + `[green: …#C-09]`; C-09 (validate-baseline.contract.md:13) = FR-009, FR-014 → missing FR-014, extra FR-008.
  - T016 (:196) `承载 FR-008、FR-009` + C-10 (:14 FR-008, FR-010, FR-011) + C-11 (:15 FR-009) → missing FR-010, FR-011.
  - T017 (:197) `承载 FR-010、FR-011` + C-12 (:16 FR-010, FR-011) + C-13 (:17 FR-009, FR-011) → missing FR-009.
  - T020 (:200) `承载 FR-011、FR-015` + C-16 (:20 FR-011, FR-015, FR-019) → missing FR-019.
  - T028 (:230) `承载 FR-015、FR-017` + C-26 (dual-identity-and-guards.contract.md:36 FR-017) → extra FR-015.
  - T030 (:232) `承载 FR-014、FR-015、FR-019` + C-07 (evidence-face.contract.md:22 FR-005, FR-018) + C-08 (:23 FR-015, FR-019) + C-22 (expression-gates-wiring.contract.md:18 FR-014, FR-015) → missing FR-005, FR-018.
  - T032 (:243) `承载 FR-015、FR-019、FR-020` + C-28 (:38 FR-001, FR-010, FR-015, FR-019, FR-020) → missing FR-001, FR-010.
  - All 20 FRs still appear in at least one task `承载` line (FR-001 T003/T034; FR-005 T009/T010/T011; FR-010 T017/T018; FR-014 T008/T011/T013/T022/T023/T030; FR-018 T019/T026/T029; FR-019 T001/T030/T031/T032; FR-011 T017/T019/T020), so the defect is attribution consistency only.
- **propagation_surface**: `tasks.md` → clause/FR coverage accounting (T002 :131) → SC/FR evidence mapping in `verification.md` (T034 :245)

### a3-F005
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/dual-identity-and-guards.contract.md:35`; `:38`; `.specify/specs/129-docs-evidence-gate/tasks.md:132,142,245`; `.specify/constitution.md:287`
- **statement**: SC-009 has no automated guard class. C-25's declared SC coverage is "SC-001…SC-008, SC-010" (SC-009 deliberately absent); C-28 attaches SC-009 to a one-shot character-substring record (`test-evidence/verbatim-check.txt`); T003 only re-runs and records the comparison into `test-evidence/verbatim-check-implement.txt`, and T004's guard module covers only C-25(a)-(h). Constitution IV states "Acceptance scenarios from specifications become automated tests" — if SC-009 counts as an acceptance criterion, its check is evidence-only with no regression guard.
- **evidence**: dual-identity-and-guards.contract.md:35 `(FR-017; SC-001…SC-008, SC-010)` vs :38 "SC-009 判据 = 逐字符子串，证据 `test-evidence/verbatim-check.txt`"; T004 (:142) defines guard classes (a)-(h) with no verbatim/substring class; T027 (:229) closes "C-25(a)-(h) eight classes all green"; T003 (:132) writes a record file, not a test; constitution.md:287.
- **propagation_surface**: guard suite `tests/contract/test_docs_evidence_gate.py` → SC-009 status/evidence in `verification.md` (T034 :245)

### a3-F006
- **severity**: MEDIUM
- **category**: coverage-gap
- **artifact**: `.specify/specs/129-docs-evidence-gate/tasks.md:32` (GATE-4), `:245` (T034) vs `.specify/constitution.md:325`
- **statement**: Constitution VII's Pre-Status-Flip Gate requires "zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`". GATE-3 covers the zero-open-task half, but GATE-4's check condition verifies only the five final-path criteria (SC-001…SC-005) have `SC-NNN_status=pass` plus the smoke record; no GATE check asserts that status lines (or the `SC-NNN_status=`, `SC-NNN_value=`, `SC-NNN_note=` keys T034 mandates) exist for SC-006…SC-010. Following the check literally, T035's final re-validation can pass while five SC status lines are absent, so the Completion Gate under-enforces constitution VII (T034's prose requires all ten blocks, but no deterministic gate verifies them).
- **evidence**: tasks.md:32 GATE-4 check text "(SC-001 / SC-002 / SC-003 / SC-004 / SC-005) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` … are all present"; tasks.md:31 GATE-3 check is only `grep -cE '^- \[[ >]\]'`.specify/specs/129-docs-evidence-gate/tasks.md` returns 0; tasks.md:245 T034 "write one `SC-NNN_<field>=<value>` block per SC-001…SC-010"; constitution.md:325 quoted sentence.
- **propagation_surface**: `verification.md` Completion Gate readings (T035 :246) → Feature status flip (Planned→Implemented)

### a3-F007
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:32` vs `:22`; `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:24` vs `:14`
- **statement**: Two traceability-table rows list a clause-group FR union that omits an FR declared by a clause inside the group: (1) evidence-face traceability row `C-06 / C-07 | FR-015, FR-018` while C-07 itself declares `(FR-005, FR-018; SC-002)` → FR-005 dropped (FR-015 belongs only to C-06); (2) expression-gates traceability row `C-17 / C-18 / C-19 | FR-002, FR-004, FR-005, FR-006, FR-012, FR-013, FR-014` while C-18 declares `(FR-006, FR-007, FR-012, FR-014; SC-003, SC-007)` → FR-007 dropped. The header FR 覆盖 lines are accurate (unions match the clauses), so only the traceability table copy drifts.
- **evidence**: quoted rows and clause annotations at the cited line numbers; recomputable by union over the clause lines.
- **propagation_surface**: `plan.md` → contract traceability consumers / review audit

### a3-F008
- **severity**: LOW
- **category**: coverage-gap
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:20` vs `.specify/specs/129-docs-evidence-gate/contracts/dual-identity-and-guards.contract.md:30`; `.specify/specs/129-docs-evidence-gate/tasks.md:142,181`
- **statement**: C-05 marks five conservative content-commit cases: first commit (no first parent), file absent in first parent or any blob unreadable, `old == new`, mixed pointer+content, whitespace-or-punctuation-only. C-25(c) and T004 reduce the red/green guard list to "首提交/混合/空白改动" (missing-parent/unreadable-blob, `old == new`, punctuation-only are absent), while T012's implementation row (:181) does include them. Since C-25 says "至少覆盖", the guard list is legally minimal, but the C-05 conservative clauses have no mandated test leg — a regression in those branches would not turn any guard red.
- **evidence**: evidence-face.contract.md:20 conservative sentence; dual-identity-and-guards.contract.md:30 "首提交/混合/空白改动按内容提交"; tasks.md:142 T004 "(c) content → pointer-only → content sequence plus conservative cases (first commit, mixed change, whitespace-only change)"; tasks.md:181 T012 "(first commit / missing parent or blob / `old == new` / mixed pointer+content / whitespace-or-punctuation-only)".
- **propagation_surface**: guard suite `tests/contract/test_docs_evidence_gate.py` class (c) → C-05 conservative behavior

### a3-F009
- **severity**: LOW
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:23`; `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:18`; `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:21`
- **statement**: C-08 and C-22 freeze a "六面封闭集" without defining which six faces or attaching an owner path/anchor, while C-06 enumerates a four-face set (`reader` / `evidence` / `duplicate` / `count`) for the same script family. Sibling preserved domains in the same clauses carry explicit pointers (`shared/workflow/evidence-step.md`, `shared/guidelines/single-run-evidence.md`, `structure-baseline.txt`, `confirmation-gates.md`), the six-face set carries none — an implementer cannot resolve the referent, and a reader cannot tell whether it conflicts with the four faces of C-06.
- **evidence**: quoted terms at evidence-face.contract.md:23 ("六面封闭集与算子 id") and expression-gates-wiring.contract.md:18 ("六面封闭集、算子 id、阶段集合…"), vs evidence-face.contract.md:21 "四面（`reader` / `evidence` / `duplicate` / `count`）"; no definition or path appears in any read-domain file (grep "六面" hits only those two lines).
- **propagation_surface**: `shared/workflow/expression-gates.md` rewrite (T023 :214) and OSOT guard C-25(g) (:34) ↔ value-domain preservation check T030 (:232)

### a3-F010
- **severity**: LOW
- **category**: underspecification
- **artifact**: `.specify/specs/129-docs-evidence-gate/contracts/validate-baseline.contract.md:18` (C-14), `:13` (C-09)
- **statement**: C-14 fixes the deterministic order of entries written to the baseline file and of `added`/`retained` elements, and C-09 calls the serialization canonical, but the order of the `removed` array in the `update-baseline` output JSON is unspecified ("无对应违规的旧条目只进 `removed`、不写出"). Two compliant implementations can emit `removed` in different orders (baseline-file order vs identity order), so the output JSON is not fully deterministic even though the lifecycle clause is phrased as deterministic.
- **evidence**: C-14 (:18) sentence "写出条目的确定性顺序 MUST 为：按当前 `violations` 中身份首次出现的顺序分组，同一身份先排留存旧条目（保持旧文件内顺序）再排新增条目；无对应违规的旧条目只进 `removed`、不写出" — no ordering rule for `removed`; C-09 (:13) canonical serialization sentence applies to stored `entries` only.
- **propagation_surface**: `skills/external/create-docs/scripts/docs-utils.py` T018 (:198) → guard class C-25(d) (:31)

### a3-F011
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/129-docs-evidence-gate/tasks.md:50` (Plan-Derived Coverage row 10) vs `:243` (T032), `:215` (T024), `:230` (T028), `:244` (T033)
- **statement**: Row 10 (`verification.md`, Action `produce`) lists Owning task(s) `T005, T024, T028, T033, T034` and Note "red-run records, scope readings, SC status lines, smoke record, gate readings". T032 (:243) is the only row whose text writes "`verification.md` § Scope readings", yet it is absent from the owning-task list; conversely T024/:215, T028/:230 and T033/:244 each write separate evidence/notes files (`gate-then-commit.txt`, `existing-guards.txt`, `quickstart-run.md`), not `verification.md`. The plan-derived coverage row's owning-task set does not match its own note.
- **evidence**: quoted row line 50; quoted task lines 215, 230, 242–244.
- **propagation_surface**: `tasks.md` Plan-Derived Coverage accounting → T035 (:246) closure audit

---

## Systemic observation (cluster, no severity inflation)

The contract set is structurally sound (28 clauses, 22 green-bearing task rows, 1:1 green claims, acyclic `[blockedBy:]`, complete FR/SC unions), and the recurring weak surface is hand-maintained **projection copies** of clause facts: contract traceability rows (a3-F007), task `承载` FR lists (a3-F004), the plan-derived coverage table (a3-F011), and owner-doc rule wording versus C-05 (a3-F002) all drift from the clause annotations they restate, while the normative clauses themselves leave two mechanical boundaries unpinned (C-05 tokenization a3-F003; C-04/C-19 parity vs baseline advance a3-F001). Recommendation direction (not applied): derive traceability rows/`承载` lists mechanically from clause annotations, and state the parity day-axis precondition explicitly in C-04/C-19.

ANOMALY: 未发现异常
