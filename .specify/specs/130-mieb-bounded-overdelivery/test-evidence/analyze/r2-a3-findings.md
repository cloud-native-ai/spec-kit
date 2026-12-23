# analyze-r2-a3 findings — contracts × tasks × constitution (round 2, full rerun, read-only)

- Line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / package `analyze-r2-a3`
- Read domain (evidence basis only): `.specify/specs/130-mieb-bounded-overdelivery/contracts/` (4 files, 35 clauses C-01…C-08, C-10…C-17, C-20…C-29, C-40…C-48), `.specify/specs/130-mieb-bounded-overdelivery/tasks.md`, `.specify/constitution.md`
- Method owner read for 口径 only: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Out-of-domain note: `requirements.md` / `plan.md` / `data-model.md` / `research.md` / `checklists/*` / feature registry / shared owner docs were NOT read (cross-domain; never used as 判定依据). Feature-linkage lane not judged; contracts' `Feature:` lines and tasks.md:3–5 agree internally (`130-mieb-bounded-overdelivery` / `130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）`).
- Validation layer: not applicable to this worker package (analysis package, not a validator); Round-1 verdicts on record: a3-F001 confirm/CRITICAL, a3-F002 confirm/HIGH.
- Rerun basis: repair-r1 commit `4adcd6221` touched all 4 contract files and `tasks.md`; `.specify/constitution.md` untouched (`git show --stat 4adcd6221`). Full rerun performed over the whole read domain.
- Write-surface note: dispatch prompt line 18 names `r2-r2-a3-findings.md` while line 25 and the 129/128 convention name `r2-a3-findings.md`; written to `r2-a3-findings.md` (single write file), disclosed as ANOMALY in the return.

## Summary

- Round-1 closure (a3-F001…a3-F011): **5 fixed** (a3-F001 C, a3-F002 H, a3-F003 M, a3-F006 M, a3-F009 M); **6 deferred residue rows** (M=4: a3-F004/F005/F007/F008; L=2: a3-F010/F011).
- New findings (r2-a3-F001…r2-a3-F008): **C=0 / H=1 / M=4 / L=3**.
- Open carried into round 2 (new + residue): C=0 / H=1 / M=8 / L=5.
- Structural checks passed (recomputable; see § Domain checks passed).

---

## Round-1 closure table (a3-F001…a3-F011)

| ID | Severity | Disposition | Evidence |
|----|----------|-------------|----------|
| a3-F001 | CRITICAL | **fixed** | `engine-and-report.contract.md:12` (C-21) now requires undeclared options rejected exit 2 before any action, "包括裸 `--` 之后的未声明选项", declares the engine convention under `shared/definitions/script-interface-definitions.md` §4 and explicitly does not rely on the shared helper's `--` scan; `tasks.md:319` (T017) aligned; `scenarios-and-guards.contract.md:13` (C-42) and `tasks.md:293` (T010) add the guard leg. |
| a3-F002 | HIGH | **fixed** | `declarations-and-projections.contract.md:17` (C-16) now classifies member-set-inconsistent-with-closed-domain (missing required / extra member, "如两成员/四成员判决列表") as `facts-invalid`; `scenarios-and-guards.contract.md:12` (C-41) pins both mutation copies to `facts-invalid` "见 C-16"; `tasks.md:278` (T004), `:394` (T039) aligned. |
| a3-F003 | MEDIUM | **fixed** | `declarations-and-projections.contract.md:17` (C-16) now nests `disclosure` (`disclosure` 内 `applied_deltas: []`、`no_over_delivery: null`) and lists `grounding_evidence: []`; `engine-and-report.contract.md:17` (C-26) adds the explicit `not_evaluated` seven-key shape; `tasks.md:322` (T020) updated to the same seven-key schema. |
| a3-F004 | MEDIUM | **deferred** | repair-r1 added no bound on `small_step.per_run_cap` (see residue row). |
| a3-F005 | MEDIUM | **deferred** | candidate `class` outside `{correction, decision}` still has no assigned failure mode (see residue row). |
| a3-F006 | MEDIUM | **fixed** | All four `**FR 覆盖**` headers (line 4) now equal the union of their inline clause FR annotations (owner 16, declarations 12, engine 15, scenarios 11; both set differences empty); traceability rows still match inline citations (0 mismatches). |
| a3-F007 | MEDIUM | **deferred** | temp-dir / temp-root wording unchanged in T010/T032/T039; no sanctioned-root or `.gitignore` instruction added (see residue row). |
| a3-F008 | MEDIUM | **deferred** | no directory-map registration task or C-46 surface added (see residue row). |
| a3-F009 | MEDIUM | **fixed** | `scenarios-and-guards.contract.md:12` (C-41) now says "观察期望结局改变" and spells both legs: threshold `small` → `bounded-max` (verdict), cap `accepted` → `beyond-step-bound` "判决不变"; `tasks.md:394` (T039) aligned ("expected outcome change", "(disposition change)"). Residual `C-17` wording tracked as r2-a3-F001. |
| a3-F010 | LOW | **deferred** | T008/T016/T044 still lack `[blockedBy: T001]` (see residue row). |
| a3-F011 | LOW | **deferred** | `explicit_decisions` member schema still undefined (see residue row). |

---

## New findings (round 2)

### r2-a3-F001
- **severity**: HIGH
- **category**: inconsistency (F cross-clause contradiction, shared object named)
- **artifact**: `contracts/declarations-and-projections.contract.md:18` (C-17); `contracts/scenarios-and-guards.contract.md:12` (C-41); `contracts/declarations-and-projections.contract.md:14` (C-13); `tasks.md:391` (Phase 9 Independent Test); `tasks.md:394` (T039)
- **statement**: Shared object = the expected observable outcome of the cap-mutation facts drill. C-17 requires the mutation drill to prove that changing one declared value "（阈值或 cap）即改变判决且引擎源码字节不变", and its Red-when clause fires when "变异演练未改变判决". Phase 9 Independent Test (`tasks.md:391`) repeats "跑 facts 变异演练确认判决改变". But repaired C-41 fixes the cap leg as crossing accepted → `beyond-step-bound` with "判决不变" (only the candidate disposition changes), and C-13 makes the verdict a function of degree / agent projection only (cap-independent). Two clauses impose mutually exclusive expectations on the same object: C-17/tasks.md:391 require the cap drill to change the verdict; C-41 (+ C-13) require it unchanged. Repair-r1 fixed the C-41/T039 loci of a3-F009 but left the sibling loci untouched.
- **evidence**: C-17 (`declarations-and-projections.contract.md:18`) verbatim: "变异演练 MUST 证明：在条目临时副本中改一个值（阈值或 cap）即改变判决且引擎源码字节不变；…**Red when**: …变异演练未改变判决或需要改引擎"; C-13 (`:14`): "degree MUST …在评估成立的 `evaluated` 状态下仅是 agent 投影的函数…判决由 degree 经条目的整型阈值 `bounded_max_at` 导出"; C-41 (`scenarios-and-guards.contract.md:12`): "cap 腿跨过已接受 → `beyond-step-bound` 边界（对应候选 disposition 由 `accepted` 变为 `beyond-step-bound`，判决不变）"; `tasks.md:391`: "跑 facts 变异演练确认判决改变且引擎源码字节不变"; `grep -n '改变判决' contracts tasks` also hits only C-17 and tasks.md:391, so the contradiction is localized and recomputable.
- **propagation_surface**: `tests/contract/test_mieb_declarations.py` mutation-drill leg (T009 `tasks.md:292`), `tests/contract/test_mieb_scenarios.py` drill leg (T039 `:394`), C-17 entry-reading discipline (T021 `:323`), spec evidence `us7-mutations.txt`

### r2-a3-F002
- **severity**: MEDIUM
- **category**: inconsistency (traceability drift)
- **artifact**: `tasks.md:305` (T014), `:307` (T016), `:320` (T018), `:321` (T019), `:322` (T020), `:336` (T023), `:338` (T025), `:350` (T027), `:364` (T030), `:366` (T032), `:395` (T040), `:414` (T048)
- **statement**: 12 of the 35 green-claiming task rows have a `承载 FR-…` list that differs from the union of FR annotations of the clause(s) they `[green:]`-claim. Recomputable per-row differences (missing / extra): T014 {FR-001}/{FR-004}; T016 {FR-004}/{FR-003}; T018 {FR-018}/∅; T019 {FR-005, FR-008, FR-016, FR-023}/∅; T020 {FR-009, FR-011, FR-018}/∅; T023 {FR-005, FR-006}/∅; T025 {FR-018}/∅; T027 {FR-017}/∅; T030 {FR-009}/∅; T032 {FR-014, FR-015}/{FR-017}; T040 ∅/{FR-025, FR-026}; T048 ∅/{FR-029} (C-48 carries SC-009/SC-005 only). Global FR union stays 29/29 on both sides, so this is per-row attribution drift, not a coverage hole.
- **evidence**: for each task row, compare `set(re.findall(r'FR-\d+', 承载 clause))` with `set().union(*[clause_fr[c] for c in green_claims])`; clause FR sets were extracted from the `(FR-…, SC-…)` annotations at the ends of the 35 clause bullets. Example: T019 (`tasks.md:321`) `承载 FR-010、FR-011、FR-012、FR-013` vs claims C-11 (FR-010, FR-016, FR-023), C-12 (FR-008, FR-010), C-13 (FR-011, FR-012, FR-013), C-14 (FR-012, FR-005) → missing {FR-005, FR-008, FR-016, FR-023}.
- **propagation_surface**: FR → clause → task coverage accounting (T002 `tasks.md:276`), verification evidence mapping (T050 `:425`), review traceability audit

### r2-a3-F003
- **severity**: MEDIUM
- **category**: inconsistency / underspecification (dangling baseline referent)
- **artifact**: `tasks.md:275` (T001), `tasks.md:307` (T016), `tasks.md:410` (T044), `tasks.md:30` (GATE-2)
- **statement**: T016, T044, and GATE-2 evaluate "no NEW drift" of `sync-mirrors.py --check` "against the T001 baseline" (GATE-2: "the T001 pre-edit baseline"), but T001's enumerated implement-entry measurement list never captures a `sync-mirrors.py --check` reading (the string `sync-mirrors` does not occur in T001). The only sync-mirrors capture in `tasks.md` is the generation-time premise reading (`:244–259`, raw capture `test-evidence/tasks-premises.txt`), not the implement-entry baseline the three loci name. The deterministic gate's baseline referent is therefore uncaptured.
- **evidence**: `grep -n 'sync-mirrors' tasks.md` → lines 22, 30, 244, 256, 303, 307, 382, 408, 410, 414, 522 (none in T001 at `:275`); `grep -n 'T001.*baseline\|against the T001' tasks.md` → lines 30, 307, 410; `sed -n '275p' tasks.md` lists owners/engines/template-live/budget/pinned-test lines, `scan-confirmation-gates.py --json` baseline, features registry reading — no mirror baseline.
- **propagation_surface**: T016/T044 mirror verification, GATE-2 check predicate, T001 measurement file, T048 deterministic gate closure

### r2-a3-F004
- **severity**: MEDIUM
- **category**: coverage-gap (constitution-alignment, Principle VII Workflow Gates)
- **artifact**: `tasks.md:32` (GATE-4), `tasks.md:425` (T050), `.specify/constitution.md:325` (Principle VII, Pre-Status-Flip Gate)
- **statement**: Constitution VII's Pre-Status-Flip Gate requires "zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`". T050 directs one `SC-NNN_<field>=<value>` block per SC-001…SC-011, but GATE-4's mechanical check verifies only the `final`-path criteria SC-001…SC-007 (`SC-NNN_status=pass`). Presence of status lines for SC-008…SC-011 is not checked by GATE-4 or any other gate (T051 runs GATE-1…GATE-5 only), so a missing non-final SC status line would pass the Completion Gate while violating the constitutional status-flip condition.
- **evidence**: `.specify/constitution.md:325` verbatim; `tasks.md:32` "every criterion whose `**Path**` marker reads `final` (SC-001…SC-007) has `SC-NNN_status=pass`"; `tasks.md:425` "write one `SC-NNN_<field>=<value>` block per SC-001…SC-011"; `grep -n 'SC-001…SC-011' tasks.md` → only line 425.
- **propagation_surface**: T051 Completion Gate readings, status flip Planned→Implemented, `verification.md` SC-008…SC-011 status blocks

### r2-a3-F005
- **severity**: MEDIUM
- **category**: inconsistency / ambiguity (cross-clause classification)
- **artifact**: `contracts/declarations-and-projections.contract.md:17` (C-16); `contracts/engine-and-report.contract.md:13` (C-22); `contracts/declarations-and-projections.contract.md:12` (C-11)
- **statement**: Shared object = a projection item's `state` value outside the entry-declared `projection.item_states` domain (`observed` / `missing` / `unreadable`). C-22 fixes "item 状态不在条目声明域内 MUST 判为结构缺陷 → 匹配的 `*-incomplete` 降级、退出 2". C-16's repaired mapping defines structural defects by the narrower parenthetical "结构缺陷（必需键缺失、为空或错类型，或顶层形状不符）报 `*-incomplete`" and maps "声明值域越域" to `facts-invalid` with an open-ended "包括" list; read literally, an out-of-domain item state is a value-domain violation declared by the entry → `facts-invalid` under C-16, while C-22 fixes `*-incomplete` (`user-projection-incomplete` / `agent-projection-incomplete`). C-16's parenthetical also omits C-22's other structural-defect class (duplicate candidate `id`). Two clauses assign different reason families to the same object.
- **evidence**: C-16 (`declarations-and-projections.contract.md:17`) verbatim: "结构缺陷（必需键缺失、为空或错类型，或顶层形状不符）报 `*-incomplete`，声明值域越域报 `facts-invalid`——包括未知/多余声明成员、非整数、越界阈值/上限，以及声明成员集合与封闭域不一致…"; C-22 (`engine-and-report.contract.md:13`): "…重复候选 `id`、item 状态不在条目声明域内 MUST 判为结构缺陷 → 匹配的 `*-incomplete` 降级、退出 2"; C-11 (`:12`): item state domain `observed` / `missing` / `unreadable` is owned by entry `projection.item_states`.
- **propagation_surface**: engine input validation and degradation reason selection, `tests/contract/test_mieb_engine.py` degradation legs, `tests/fixtures/mieb/degraded/` expectations, C-15 not-evaluated reason set

### r2-a3-F006
- **severity**: LOW
- **category**: inconsistency (internal claim)
- **artifact**: `tasks.md:14` (Organization) vs Phase 1 `:271–281`, Phase 2 `:285–296`, Phase 11 `:420–426`
- **statement**: `tasks.md:14` states "每个相位收尾声明独立可测 Checkpoint", but only phases 3–10 carry a `**Checkpoint**` line; Phase 1 (Setup), Phase 2 (Foundational) and Phase 11 (Polish) end with no Checkpoint declaration (8 of 11 phases).
- **evidence**: `grep -n '\*\*Checkpoint\*\*' tasks.md` → lines 309, 326, 341, 354, 368, 384, 400, 416 only (phases 3, 4, 5, 6, 7, 8, 9, 10).
- **propagation_surface**: `tasks.md` reader/validator expectations on phase closure

### r2-a3-F007
- **severity**: LOW
- **category**: underspecification
- **artifact**: `contracts/engine-and-report.contract.md:12` (C-21); `contracts/engine-and-report.contract.md:19` (C-28)
- **statement**: C-21's repaired undeclared-option rule binds "未声明 `-*` token" (before or after a bare `--`). Non-option positional tokens (bare positionals, or tokens after `--` not starting with `-`) have no declared handling: C-22's structural rules cover the three JSON input documents only, and C-28 names "用法错误" (exit 2) without defining it. An engine that silently ignores stray positional arguments satisfies every clause as written.
- **evidence**: C-21 (`engine-and-report.contract.md:12`): "…本引擎声明的约定是 `--` 之后的未声明 `-*` token 同样按未声明选项拒绝…"; C-28 (`:19`): "`2` 用于降级评估、出格读数拒绝与用法错误（即输入错误状态）"; `grep -n 'positional\|位置参数' contracts tasks` → 0 hits.
- **propagation_surface**: engine CLI parser, `tests/contract/test_mieb_engine.py` interface legs, help usage body

### r2-a3-F008
- **severity**: LOW
- **category**: inconsistency (coverage attribution)
- **artifact**: `tasks.md:50` (Plan-Derived Coverage row 10), `tasks.md:275` (T001), `tasks.md:426` (T051), `tasks.md:31` (GATE-3)
- **statement**: Coverage row 10 (`tasks.md`, Action `produce`) lists owning tasks `T001, T051`; its Note states "this task list (produced by `/speckit.tasks`); GATE-3 open-row closure checked by T051". T051 runs GATE-1…GATE-5 including GATE-3's tasks.md open-row check, but T001 neither produces nor checks `tasks.md` — its text covers `notes/pre-change-measurements.md`, baseline readings, and read-only re-verification of plan/research/data-model/feature-ref. T001 is a spurious owning task for row 10.
- **evidence**: `sed -n '50p' tasks.md` (row 10); `sed -n '275p' tasks.md` (T001: no `tasks.md` mention); `tasks.md:31` GATE-3 `grep -cE '^- \[[ >]\]' …/tasks.md returns 0`; `tasks.md:426` T051 runs GATE-1…GATE-5.
- **propagation_surface**: Plan-Derived Coverage accounting → T045/T051 closure audit

---

## Residue rows (round-1 still-open, carried unchanged)

- **a3-F004** — MEDIUM / underspecification / `contracts/declarations-and-projections.contract.md:14,17` (C-13, C-16); `tasks.md:281,292` (T007, T009); `contracts/scenarios-and-guards.contract.md:13` (C-42) / disposition **deferred**: no clause bounds `small_step.per_run_cap`; C-13 still bounds only `bounded_max_at` MUST ≥ 2, C-16 still cites "越界阈值/上限" with no range predicate, so the `facts-invalid-cap-range` fixture boundary must be invented / surface engine facts validation, `test_mieb_declarations.py` range legs
- **a3-F005** — MEDIUM / underspecification / `contracts/owner-and-delta-policy.contract.md:15` (C-04); `contracts/engine-and-report.contract.md:13,14` (C-22, C-23); `contracts/declarations-and-projections.contract.md:18` (C-17) / disposition **deferred**: candidate `class` outside `{correction, decision}` still has no assigned disposition or structural rule (C-22 unchanged, C-23 step 2 tests only `decision`); C-16's broadened "声明值域越域" is facts-entry scoped and does not supply a clean input failure mode / surface engine evaluation order, input-structure legs
- **a3-F007** — MEDIUM / constitution-alignment (Principle XVII, temporary directory discipline) / underspecification / `tasks.md:293,366,394` (T010, T032, T039); `.specify/constitution.md:477-479` / disposition **deferred**: all three still say "temp dir" / "temp root" with no sanctioned root and no `.gitignore` precondition; tasks.md has 0 sanctioned/gitignore instructions (`grep -inE 'temp root|temp dir|sanctioned|\\.gitignore' tasks.md` hits only lines 293, 366, 394, 229 premise comment) / surface mutation/out-of-schema drill dirs, test temp usage, T045 scope audit
- **a3-F008** — MEDIUM / constitution-alignment (Principle XVII, directory governance) / coverage gap / `tasks.md:275,278-281` (T001, T004–T007); `.specify/constitution.md:471-473`; `contracts/scenarios-and-guards.contract.md:17` (C-46); coverage table `tasks.md:41-162` / disposition **deferred**: no task registers the new directories (`notes/`, `tests/fixtures/mieb/{layer,scenarios,degraded,mutations}/`) in an area directory map (`grep -inE 'directory[ -]map|registration' tasks.md` → 0 hits); C-46's target set still has no directory-map surface / surface implementation scope closure T045, directory-governance gate, C-46 compliance
- **a3-F010** — LOW / inconsistency (dependency graph) / `tasks.md:291,307,410,275` (T008, T016, T044, T001) / disposition **deferred**: T008/T016/T044 still lack `[blockedBy: T001]` although they consume the T001 baseline (T008 still `[P]` in Phase 2); only phase ordering forces T001-before / surface baseline-pin guards, final mirror checks, Phase 1/2 dispatch
- **a3-F011** — LOW / underspecification / `contracts/declarations-and-projections.contract.md:12` (C-11); `contracts/engine-and-report.contract.md:13,14` (C-22, C-23) / disposition **deferred**: `explicit_decisions` is still declared only as "数组，可为空"; member type/shape and wrong-type/duplicate handling remain undefined while C-23 step (5) tests candidate `element` membership / surface engine input validation, input-structure tests, scenario `user.json` fixtures

---

## Domain checks that passed (evidence-bearing)

- Clauses: 35 clause bullets (owner C-01…C-08 = 8; declarations C-10…C-17 = 8; engine C-20…C-29 = 10; scenarios C-40…C-48 = 9); every clause has a traceability row and all 35 rows equal their clause's inline FR/SC sets (0 mismatches); per-file `**FR 覆盖**` header equals inline FR union in all 4 files (0 drift after repair); global clause FR union = 29/29 (FR-001…FR-029), SC union = SC-001…SC-010.
- Task claims: `tasks.md` has 35 `[green: contracts/<file>#C-NN]` claims; each clause claimed exactly once, per-contract claim order increasing, every referenced contract path exists; the only other `[green:]` occurrence is the Format example (`tasks.md:173`).
- Tasks shape: 51 tasks T001–T051 contiguous; 11 phases; 13 `[P]` tasks (T001–T012, T049) with disjoint write targets; 39 `[blockedBy: …]` rows all resolve to existing earlier tasks (no forward refs/cycles); every T014+ task transitively depends on T013 (red-first); 35 story-phase tasks carry `[USn]` matching their phase story (US1/US3/US4/US2/US5/US6/US7/US8); Tests Mode ON (`tasks.md:10`); 51 open rows, 0 `[~]` rows; no TODO/TKTK/TBD/`[REQUIREMENT…` placeholders (`<case>`, `<current>`, `<file>`, `<C-NN>` are format placeholders by design).
- FR attribution: task `承载` FR union = 29/29; tasks without `承载` = T002, T051 only. (Row-level drift vs green-claimed clause FR sets is r2-a3-F002.)
- Coverage table: 125 contiguous rows = 122 `expected-artifact` + 3 `affected-pinned-test`; all owning task IDs resolve; rows 118–120 vs 123–125 repeat the 3 pinned test files (intentional double registration); 122 matches the 122-member Basis count.
- Path inventory: every backticked repo path in contracts/tasks either exists or is a declared future deliverable or spec-subtree evidence file (no wrong path reference); the only line-suffixed pins (`:634`, `:785-786`, `:194-195`, `:534-535`) are premise citations carried unchanged.
- Repair re-check: repaired clauses C-13/C-16/C-17/C-21/C-23/C-26/C-28/C-41/C-42/C-46 and T004/T009/T010/T017/T020/T021/T023/T030/T039 are internally consistent with their traceability rows and task claims except where r2-a3-F001/F005 record residuals.

## Constitution alignment (in-domain check)

- **XXI (Script Interface Contract)**: Round-1 CRITICAL conflict closed — C-21 (`:12`) and T017 (`:319`) now reject undeclared options including after a bare `--`, exit 2 before any action; no rephrased/diluted principle.
- **XIV (OSOT) / pointer-not-copy**: C-01/C-04/C-07/C-17/C-47 keep single definition points (owner doc, facts entry, spec); C-04 cites `fast-fail.md` § 分流判据 by path with zero restatement; C-07 names five measured boundary owners and requires their byte-identity; C-17 sole two-line fallback exemption; no new conflict found.
- **IV (Test-First)**: Tests Mode ON; guards T008–T012 precede red run T013 and all subjects T014+; all T014+ transitively depend on T013 — aligned.
- **VII (Workflow Gates)**: residue gap tracked as r2-a3-F004 (GATE-4 checks only final-path SC status lines vs "status line for every Success Criterion"); status stays `Planned` at tasks stage (T047), no status regression.
- **XVII (Directory Governance)**: residues a3-F007 (temp dir sanction/`.gitignore`) and a3-F008 (directory-map registration) remain open as MEDIUM underspecification/coverage-gap; no new conflict.
- **XVI (Fast Fail)**, **XXIII (AI-Generated Code Review)**, **XXVI (Gitignore Discipline)**, **X (naming)**, **XVIII (Grounded Naming)**, **IX (Framework Scope Discipline)**: no additional conflict in the read domain; fixture `README.md` paths sit under `tests/` (outside Principle X's managed documentation scope); `bilingual` has no MUST statement in `.specify/constitution.md` (T014's bilingual definition-site is task text, not a conflict).
- Cross-domain note (not a finding): SC-011 appears only at `tasks.md:425`; no contract clause cites SC-011 (contract SC union = SC-001…SC-010) — adjudicate against requirements/plan (out of domain). `account-clause-coverage.py --spec-dir` (T002 `:276`) vs the skill text's `--spec` flag, and the `implement-feature` baseline procedure pointer in T001, were not verified (cross-domain).

## Systemic observation (cluster, no severity inflation)

- Repair-r1 cleanly closed both confirmed C/H findings and three MEDIUMs it touched, but left one sibling locus of the same defect class: C-17 and `tasks.md:391` still require a verdict change for the cap mutation drill while repaired C-41/T039 fix it as verdict-unchanged (r2-a3-F001) — a partial-edit residue.
- Hand-maintained attribution surfaces remain the weak cluster: 12 task rows' `承载 FR` vs green-claimed clause FR unions (r2-a3-F002), coverage row 10 owner (r2-a3-F008), GATE-4 vs T050 SC coverage (r2-a3-F004), dangling T001 mirror baseline (r2-a3-F003). Deriving these lists from clause annotations / a captured baseline would remove the class.
- The repaired C-16 sentence overlaps C-22's structural-defect classification on out-of-domain projection `item.state` (r2-a3-F005), and its parenthetical is narrower than C-22's structural-defect set.

ANOMALY: 派发 prompt 的“唯一写面”行写为 `test-evidence/analyze/r2-r2-a3-findings.md`，与同 prompt 任务行的 `test-evidence/analyze/r2-a3-findings.md` 及 128/129 历史约定不一致；按纠正处置（唯一一致读法为 `r2-a3-findings.md`）写入该文件并在回传披露。
