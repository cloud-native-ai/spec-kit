# analyze-a3 — Findings (round 1)

- line: `130-mieb-bounded-overdelivery` · run `r20261218T024002Z-130a` · package `analyze-a3`
- read domain: `.specify/specs/130-mieb-bounded-overdelivery/contracts/` (4 files, 35 clauses) · `.specify/specs/130-mieb-bounded-overdelivery/tasks.md` · `.specify/constitution.md`
- mode: strictly read-only analysis; no existing file modified; anything outside the read domain is marked `cross-domain` and used as a pointer only, never as a judgment basis
- date: 2026-12-18

## Summary

| severity | count |
|----------|-------|
| CRITICAL | 1 |
| HIGH | 1 |
| MEDIUM | 7 |
| LOW | 2 |
| **total** | **11** |

## Findings

### a3-F001
- id: a3-F001
- severity: CRITICAL
- category: constitution-conflict + inconsistency (clause vs constitution, same object)
- artifact: `.specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md:12` (C-21); `.specify/specs/130-mieb-bounded-overdelivery/tasks.md:319` (T017); `.specify/constitution.md:566-567` (Principle XXI, bullet 2)
- statement: C-21 states "`--` 之后的 token 不是未知选项" and T017 repeats "tokens after a bare `--` are not unknown options", while Constitution XXI mandates "An undeclared option MUST be rejected with a non-zero exit and a recognizable error, never silently ignored and never allowed to reach the main action, including after a bare `--`." Both clauses govern the same object — an undeclared option token following a bare `--` — with mutually exclusive criteria. Constitution conflict is automatically CRITICAL and is resolved by adjusting the contract/tasks, never by reinterpreting the principle.
- evidence: `sed -n '566,567p' .specify/constitution.md` → the quoted MUST sentence ending "including after a bare `--`."; `grep -n '不是未知选项' .specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md` → line 12 (C-21); `grep -n 'tokens after a bare' .specify/specs/130-mieb-bounded-overdelivery/tasks.md` → line 319 (T017). C-21's parenthetical cites `shared/definitions/script-interface-definitions.md` / `scripts/python/script_interface_cli.py` as its basis (not read — `cross-domain` pointer only); under the analyze skill's Constitution Authority a non-constitution owner cannot dilute a MUST principle.
- propagation_surface: engine CLI parser (`scripts/python/mieb-assessment.py`), `tests/contract/test_mieb_engine.py` CLI/exit legs, shared `script_interface_cli.py` usage, contract C-21 text

### a3-F002
- id: a3-F002
- severity: HIGH
- category: inconsistency (F cross-clause contradiction, shared object named)
- artifact: `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:17` (C-16); `.specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md:12` (C-41); `.specify/specs/130-mieb-bounded-overdelivery/tasks.md:394` (T039); `tasks.md:156` (coverage row 116)
- statement: Shared object = the expected not-evaluated reason of `tests/fixtures/mieb/mutations/verdicts-two.yaml` (a two-member verdict list). C-41 requires both mutation fixtures ("两成员与四成员判决列表") to degrade `facts-invalid`; T039 repeats it. C-16 maps `结构缺陷` → `*-incomplete` and reserves `facts-invalid` for "越域声明成员" / non-integer / out-of-range threshold-cap. A two-member verdict list declares only known verdict tokens (one required member missing) — structurally incomplete, not an out-of-domain member — so C-16 yields `facts-incomplete` while C-41 pins `facts-invalid`. Two clauses impose different reasons on the same object.
- evidence: `grep -n '两成员与四成员判决列表' contracts/scenarios-and-guards.contract.md` → line 12; `grep -n '结构缺陷报' contracts/declarations-and-projections.contract.md` → line 17: "缺文件报 `*-missing`，I/O 或 JSON 解析失败报 `*-unreadable`，结构缺陷报 `*-incomplete`，越域声明成员报 `facts-invalid`"; `sed -n '156p' tasks.md` → row 116 `tests/fixtures/mieb/mutations/verdicts-two.yaml`.
- propagation_surface: engine facts-entry validation (`scripts/python/mieb-assessment.py`), `tests/contract/test_mieb_declarations.py` + `tests/contract/test_mieb_scenarios.py` mutation legs, `tests/fixtures/mieb/mutations/`

### a3-F003
- id: a3-F003
- severity: MEDIUM
- category: inconsistency / ambiguity (degraded reading shape)
- artifact: `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:17` (C-16); `.specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md:17` (C-26); `.specify/specs/130-mieb-bounded-overdelivery/tasks.md:322` (T020)
- statement: C-16 enumerates the degraded-readings fields as top-level siblings (`verdict: null`、`degree: null`、`candidates: []`、`applied_deltas: []`、`no_over_delivery: null`), and says "不携带判决与 degree" while prescribing `verdict: null`/`degree: null`; C-26 fixes a closed top-level key set (`evaluation_state`, `verdict`, `degree`, `reason`, `grounding_evidence`, `candidates`, `disclosure`) in which `applied_deltas`/`no_over_delivery` live under `disclosure`, and requires `grounding_evidence` at top level — a key C-16 omits from the degraded shape. T020 fixes the `disclosure.*` nesting but still omits the degraded `grounding_evidence` value.
- evidence: `grep -n '接受零候选' contracts/declarations-and-projections.contract.md` → line 17; `grep -n '顶层键按序' contracts/engine-and-report.contract.md` → line 17; `grep -n 'disclosure.applied_deltas' tasks.md` → line 322.
- propagation_surface: engine degraded-reading renderer, `tests/contract/test_mieb_engine.py` degradation/out-of-schema legs, `tests/fixtures/mieb/degraded/` expectations

### a3-F004
- id: a3-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:14-17` (C-13, C-16); `tasks.md:281` (T007); `tasks.md:292` (T009); `contracts/scenarios-and-guards.contract.md:13` (C-42)
- statement: C-16 requires an out-of-range `per_run_cap` ("越界阈值/上限") to degrade `facts-invalid`, T007 requires a `facts-invalid-cap-range` fixture tree, and T009/C-42 require threshold/cap out-of-range guard legs — but no clause bounds `small_step.per_run_cap`. The sibling threshold has an explicit bound (`bounded_max_at` MUST ≥ 2, C-13); cap has none (no minimum, maximum, or type constraint stated beyond C-16's "非整数"). "越界上限" therefore has no decidable predicate and the fixture boundary must be invented.
- evidence: `grep -n 'per_run_cap' contracts/*.md tasks.md` → declarations:11 (domain + calibration `3`), owner-and-delta-policy:14 (read from entry, no value), tasks:306/521 (calibration); no range predicate appears anywhere in the read domain. `grep -n 'bounded_max_at.*MUST' contracts/declarations-and-projections.contract.md` → line 14 shows the threshold-only bound.
- propagation_surface: engine facts-entry validation, `tests/contract/test_mieb_declarations.py` range legs, `tests/fixtures/mieb/degraded/facts-invalid-cap-range/`; `cross-domain` note: if `data-model.md`/`plan.md` (not read) pin a range, cite it there

### a3-F005
- id: a3-F005
- severity: MEDIUM
- category: underspecification / coverage gap
- artifact: `.specify/specs/130-mieb-bounded-overdelivery/contracts/owner-and-delta-policy.contract.md:15` (C-04); `contracts/engine-and-report.contract.md:13-14` (C-22, C-23); `contracts/declarations-and-projections.contract.md:18` (C-17)
- statement: C-04 closes the candidate `class` domain to the entry's `candidate_classes` (`correction` / `decision`), and C-17 requires the engine to read `candidate_classes` from the entry — but no clause assigns a failure mode to a non-empty `class` outside that domain. C-22's structural-defect list covers empty/wrong-type required fields, non-array top level, duplicate `id`, and item state outside domain, but not candidate `class` membership; C-23 step (2) branches only `class` = decision and the remaining steps fall through to `accepted`, so an out-of-domain class value can reach acceptance.
- evidence: `grep -n '声明 \`class\`' contracts/owner-and-delta-policy.contract.md` → line 15; `grep -n '结构缺陷' contracts/engine-and-report.contract.md` → line 13 (list contains no candidate class domain); `grep -n '步骤\|（2）\|class` 为 decision' contracts/engine-and-report.contract.md` → line 14 step (2) only.
- propagation_surface: engine candidate evaluation order, `tests/contract/test_mieb_engine.py` input-structure/order legs

### a3-F006
- id: a3-F006
- severity: MEDIUM
- category: inconsistency (traceability drift)
- artifact: `contracts/owner-and-delta-policy.contract.md:4`; `contracts/declarations-and-projections.contract.md:4`; `contracts/engine-and-report.contract.md:4` (the `**FR 覆盖**` header lines), against their own clause/traceability rows
- statement: Each contract's `**FR 覆盖**` header under-declares the FRs its clauses cite (while each clause's inline `(FR-…)` group matches its traceability table): owner-and-delta-policy header omits FR-018 (C-05); declarations-and-projections header omits FR-005 (C-14); engine-and-report header omits FR-004, FR-005, FR-006, FR-007 (C-23) and FR-023 (C-27). The global FR union is still 29/29, so the drift is per-file header vs body, not a global coverage hole.
- evidence: recomputable by comparing, per file, `re.findall(r'FR-\d+', header_line_4)` with the union of `FR-\d+` on clause lines and on `| C-NN |` traceability rows. Measured: owner header 15 vs inline 16 (`inline-minus-header: ['FR-018']`); declarations header 11 vs inline 12 (`['FR-005']`); engine header 10 vs inline 15 (`['FR-004','FR-005','FR-006','FR-007','FR-023']`); scenarios header = inline (11). Traceability tables have 0 FR/SC mismatches against inline clause citations.
- propagation_surface: clause-coverage accounting consumers, `feature-ref.md` FR→clause map (not read — `cross-domain`), downstream analyze/tasks citation groups

### a3-F007
- id: a3-F007
- severity: MEDIUM
- category: constitution-alignment (Principle XVII, temporary directory discipline) / underspecification
- artifact: `tasks.md:293` (T010), `tasks.md:366` (T032), `tasks.md:394` (T039); `.specify/constitution.md:477-479` (Principle XVII, bullet 4)
- statement: T010/T032 direct "a mutated engine copy in a temp dir" and T039 directs copying the fixture layer "into a temp root" without naming a sanctioned root or stating the precondition that the directory MUST already be matched by `.gitignore` before the first write; Constitution XVII makes both MUST obligations. By contrast T049 names `.specify/.tmp/quickstart/<case>/repo` and records teardown. Tasks.md carries no `.gitignore` or sanctioned-root instruction anywhere.
- evidence: `grep -nE 'temp root|temp dir|temporary|gitignore|sanctioned' tasks.md` → only lines 293, 366, 394, 424 (line 424 = T049's explicit `.specify/.tmp` path); `sed -n '477,479p' .specify/constitution.md` → "A temporary or scratch directory MUST use a sanctioned root and MUST already be matched by `.gitignore` before its first write inside the repository".
- propagation_surface: implement-time scratch directories for the mutation/out-of-schema drills, `tests/contract/test_mieb_engine.py` / `test_mieb_readonly.py` temp usage, scope-closure audit (T045)

### a3-F008
- id: a3-F008
- severity: MEDIUM
- category: constitution-alignment (Principle XVII, directory governance) / coverage gap
- artifact: `tasks.md:275` (T001), `tasks.md:278-281` (T004–T007); `.specify/constitution.md:471-473` (Principle XVII, bullet 2); `contracts/scenarios-and-guards.contract.md:17` (C-46); coverage table `tasks.md:41-162`
- statement: The task set creates new directories — `notes/` (T001) and `tests/fixtures/mieb/{layer,scenarios,degraded,mutations}/` (T004–T007) — with no task covering registration in the area's directory map in the same change, which Constitution XVII requires for a new top-level directory or the first of a new kind under an existing tree. C-46 closes the implement edit set to the plan's Expected Artifact Set, and the 122 expected-artifact rows (tasks.md:41–162) contain no directory-map surface, so the registration edit would also trip the scope-containment gate unless the set already covers it.
- evidence: `grep -nE 'directory[ -]map|registration' tasks.md` → 0 hits; `sed -n '471,473p' .specify/constitution.md` → the quoted MUST sentence; coverage rows 1–122 have sources only `expected-artifact` (tasks.md:41–162) and 123–125 `affected-pinned-test`. `cross-domain` note: `.specify/shared/guidelines/directory-governance.md` (not read) owns the area directory map and decides which new directories trigger registration; this finding is bounded to the missing task coverage and the C-46 scope tension.
- propagation_surface: implementation scope closure (T045), directory-governance gate, C-46 contract compliance

### a3-F009
- id: a3-F009
- severity: MEDIUM
- category: ambiguity
- artifact: `contracts/scenarios-and-guards.contract.md:12` (C-41); `tasks.md:394` (T039); `contracts/declarations-and-projections.contract.md:14` (C-13); `contracts/engine-and-report.contract.md:14` (C-23)
- statement: C-41 says the mutation drill changes one declared value (threshold or cap), reruns affected scenarios and observes "判决改变" (verdict change) — while the cap leg crosses `accepted` → `beyond-step-bound`, which is a disposition change, not a verdict change: C-13 makes verdict a function of degree / agent projection only, and C-23 maps cap exhaustion to a `beyond-step-bound` disposition. T039 repeats "observe the verdict change" for both legs. A correct cap-mutation implementation would not change the verdict, so the drill criterion as written can fail a correct engine or invite a false assertion.
- evidence: `grep -n '观察判决改变' contracts/scenarios-and-guards.contract.md` → line 12; `grep -n 'observe the verdict change' tasks.md` → line 394; `grep -n '仅是 agent 投影的函数' contracts/declarations-and-projections.contract.md` → line 14; `grep -n 'beyond-step-bound' contracts/engine-and-report.contract.md` → line 14 step (9).
- propagation_surface: `tests/contract/test_mieb_scenarios.py` / `test_mieb_declarations.py` mutation drill assertions, `test-evidence/us7-mutations.txt`

### a3-F010
- id: a3-F010
- severity: LOW
- category: inconsistency (dependency graph)
- artifact: `tasks.md:291` (T008), `tasks.md:307` (T016), `tasks.md:410` (T044), `tasks.md:275` (T001)
- statement: T008 pins SHA-256 baselines "values collected by T001"; T016 and T044 verify no NEW drift "against the T001 baseline" — but none of T008/T016/T044 carries `[blockedBy: T001]`. T008 is `[P]` in Phase 2 while Phase 1 states Setup tasks "可立即开始", so the recorded dependency graph alone does not force T001 before their baseline consumption; only phase ordering implies it.
- evidence: `sed -n '291p;307p;410p' tasks.md` → blockedBy lists: T008 none, T016 `T014,T015`, T044 `T016,T021,T037`; `grep -n 'T001' tasks.md` → lines 275, 291, 307, 410 plus coverage rows 1/3/5.
- propagation_surface: execution order of baseline-pin guards/final mirror checks, parallel dispatch of Phase 1/Phase 2

### a3-F011
- id: a3-F011
- severity: LOW
- category: underspecification
- artifact: `contracts/declarations-and-projections.contract.md:12` (C-11); `contracts/engine-and-report.contract.md:13-14` (C-22, C-23)
- statement: `explicit_decisions` is declared only as an array that may be empty (C-11) / a required key of `--user-projection` (C-22); its member type and shape are never defined (element-key strings vs objects), nor how wrong-type or duplicate members are handled structurally, yet C-23 step (5) tests whether candidate `element` "列于 `explicit_decisions`". C-22's structural rules cannot be derived for this array.
- evidence: `grep -n 'explicit_decisions' contracts/*.md` → declarations:12, owner-and-delta-policy:16, engine-and-report:13, engine-and-report:14 (no member schema statement in any of them).
- propagation_surface: engine input validation, `tests/contract/test_mieb_engine.py` input-structure legs, `tests/fixtures/mieb/scenarios/*/user.json`

## Domain checks that passed (evidence-bearing)

- Clauses: `contracts/` holds 35 clause bullets — owner-and-delta-policy C-01…C-08 (8), declarations-and-projections C-10…C-17 (8), engine-and-report C-20…C-29 (10), scenarios-and-guards C-40…C-48 (9); every clause has a traceability row; inline `(FR-…, SC-…)` sets equal the traceability rows in all 4 files (0 mismatches).
- Task claims: `tasks.md` has 35 `[green: contracts/<file>#C-NN]` claims, each clause claimed exactly once, each contract path exists; the only other `[green:]` occurrence is the format example at `tasks.md:173`.
- Tasks shape: 51 tasks T001–T051 contiguous; 11 phases; 13 `[P]` tasks (T001–T012, T049); all 37 `[blockedBy: …]` references resolve to existing tasks; `[P]` sets write disjoint paths (T001–T003 distinct evidence files, T004–T007 disjoint fixture subtrees, T008–T012 distinct guard files, T049 alone in parallel); 35 story-phase tasks carry `[USn]`.
- Coverage table: 125 contiguous rows = 122 `expected-artifact` + 3 `affected-pinned-test` (rows 118–120 repeat the same three pinned test files as rows 123–125, intentional double registration); all owning-task IDs valid; 29/29 FRs cited in `tasks.md`; FRs reach tasks through claimed clause groups (clauses' global FR union = 29/29).
- Premise pins re-measured and accurate: `tests/contract/test_decision_governance_contracts.py:634` `TOTAL_CAP_BYTES = 43008`; `test_fast_fail_discipline.py:785-786` `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44`; `test_pinning_distribution.py:194-195,534-535`; template 43 / live 44 top-level `^## ` sections; `scripts/bash/generate-instructions.sh:131` `INSTRUCTIONS_BUDGET_BYTES=43008`; referenced non-MIEB paths exist (the MIEB deliverables are expected absent pre-implementation).
- No `TODO` / `TKTK` / `???` / `[REQUIREMENT…` / `TBD` placeholders in contracts or tasks; `<current>` in GATE-1 / T043 / T048 is a command placeholder by design.
- Tests Mode ON (`tasks.md:10`), guard modules T008–T012 written before the red run T013 and before all subject edits (T014+), consistent with Constitution IV (Test-First).
- Principle XIV OSOT shape: single meaning owner + single facts entry + mirror-by-generator + pinned-literal tests + dated records; C-01/C-10/C-47 declare the split and C-07 pins the five boundary owners byte-identical.

## Out of read domain (not adjudicated)

- `requirements.md`, `plan.md`, `data-model.md`, `feature-ref.md`, `quickstart.md`, `.specify/features.md`, `.specify/features/130-mieb-bounded-overdelivery.md`, `checklists/*`, and the `shared/guidelines/*` / `shared/definitions/*` owner documents were not read; feature-linkage, requirements-level SC-path coverage, the closed-set-claims owner test, directory-governance owner triggers, and script flag verification (e.g. `account-clause-coverage.py --spec-dir` vs `--spec`) remain `cross-domain` and are not findings in this package.
