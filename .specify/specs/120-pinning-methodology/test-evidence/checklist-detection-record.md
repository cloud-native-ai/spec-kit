# Checklist Stage — Same-Author Detection Record

**Stage**: checklist — Feature 120 Pinning Methodology（钉住方法论）  
**Date**: 2026-12-03  
**Subject set**: `.specify/specs/120-pinning-methodology/requirements.md`（primary）, `plan.md`, `data-model.md`, `contracts/` ×6, `quickstart.md`, `tasks.md`（context only, for gap-finding）

## Gate decision

`shared/workflow/objective-analysis-gate.md` § When the gate fires: the artifacts were written by **earlier stage-executor sessions** of this unattended SDD line, not by the executor now running `/speckit.checklist`; they also predate the current session. The gate's "does not fire" branch therefore applies (different author / predates session).

**Stricter path taken anyway**: detection was delegated to three fresh-context read-only detectors on disjoint quality scopes, each carrying the fast-fail injection clause and required to return an explicit anomaly line. Rationale: the checklist is an audit instrument for a spec produced within the same line, and independent detection adds coverage at low cost. Detection and validation stayed disjoint — the detectors produced findings; the checklist executor validated, re-scoped and carried them; no detector validated its own finding.

## Dispatches (3, concurrent, read-only)

| Detector | Scope (disjoint) | Raw findings | Anomaly lines |
|---|---|---|---|
| A | Definition / owner faces / closed sets / emphasis craftsmanship (FR-001…FR-007, FR-020; A-02, A-06, A-10; US1/US3 surfaces) | 12 | 2 |
| B | Observability / 109 boundary / disambiguation (FR-008…FR-011, FR-019; SC-005, SC-006; A-05, A-06; US5; Shared Strings; Out of Scope) | 10 | 2 |
| C | Distribution / guards / container audit / requirement-internal coverage (FR-012…FR-018, FR-021; SC-001…SC-004, SC-007, SC-008; A-03, A-04, A-07, A-08, A-09; Runtime Stack) | 12 | 2 |

Premises given to the detectors were mechanically derived before dispatch: FR=21, SC=8, STR=4, A=10, stories=5, scenarios=18, edge cases=9 (verbatim commands and output in `checklist-spec-readings.txt`).

## Findings and adoption map

Format: `surface` (downstream artifact inheriting the gap) → finding (condensed) → anchor → **CHK**.

### Detector A (12/12 carried)

1. `data-model.md` — pin-form set 4 vs 5 members（「摘要指针 / 契约行」并集、单一准入判据）；bare summary pointer's rank unstated → FR-004/FR-005/**CHK005**
2. `data-model.md`, `owner-page.contract.md` — bare 「层令牌」 already a closed value domain owned by 109 (`host-prompt`/`project-rules`); A-06 omits it; FR-003 declares a second set unnamed → A-06/FR-011/**CHK022**
3. `data-model.md`, `owner-page.contract.md` — bilingual concept literal spelled three ways（FR-011 全角 / STR-004 ASCII / glossary ASCII）; C-08 counts the fullwidth line → FR-011/FR-014/STR-004/**CHK025**
4. `data-model.md`, `owner-page.contract.md` — counting-unit face lives in A-10 outside every FR; FR-001/SC-001 say nine faces while C-01/data-model require ten; nothing bounds the unit's content → A-10/FR-001/SC-001/**CHK001**（and **CHK009**）
5. `data-model.md` — § Key Entities makes the owner statement a role of a Pin while FR-002/FR-005 make it the placed object outranking pins → Key Entities/FR-002/FR-005/**CHK002**
6. `data-model.md`, `owner-page.contract.md` — FR-006 mandates restating the same contract sentence at every decision point while forbidding copies; no discriminator separates N legal restatements from N harmful copies → FR-006/A-02/**CHK008**
7. `data-model.md`, edge case — dual-owner order's top ranks（code → generated）unreachable for page-owned pin targets; designation act undefined → Edge Cases/FR-002/US1-3/**CHK003**
8. `data-model.md`, `owner-page.contract.md` — FR-007 "closed list, at least five" vs FR-020 closed vs contract exactly five; same hedge in FR-003 "at least four families" vs guarded 7/4 → FR-007/FR-003/FR-020/**CHK011**（+**CHK004**）
9. `data-model.md` — "position-immune" only empirical, no measurer/owner; disposition conflicts with FR-007(5)/FR-012 mechanical-rule L3 routing → FR-007/FR-012/Edge Cases/**CHK012**
10. `data-model.md` — executable-pin carrier is a `tests/` literal, absent from the closed layer set → FR-003/FR-004/Edge Cases/**CHK007**
11. `owner-page.contract.md` — "复述" quantified only for the numeric table in FR-006, while FR-001/FR-004 ban restating closed sets/tables/thresholds; requirements' own evidence table quotes the numbers → A-02/FR-006/FR-001/**CHK009**
12. `none` — user-demands-copies edge says only *silent* compliance is forbidden; overt compliance permitted, no authority precedence vs XIV/US3-2 → FR-006/US3-2/Edge Cases/**CHK010**

### Detector B (10/10 carried)

1. `data-model.md` — FR-008 "composition" has no verdict vocabulary/precedence; gate-green conjunction can read "in effect" despite the per-rule blind spot → FR-008/A-05/US5-1/**CHK017**
2. `data-model.md` — "absence reads Unobserved" contradicts 109's four-state derivation（`not_evaluated` in three branches; `Unobserved` only default/window） → FR-008/A-05/US2-4/**CHK018**
3. `plan.md` — sixth "钉住" sense（test-pinned literal / guard copy）already codified in `closed-set-claims.md`, `expression-gates.md`, `harness-triple-definitions.md`; 109 uses the verb; FR-004 absorbs it silently → FR-011/A-06/FR-004/**CHK023**
4. `contracts/boundaries.contract.md` — disambiguation counts diverge（≥4 / 4 / 5 / a different five in SC-005） → FR-011/A-06/SC-005/**CHK022**
5. `tasks.md` — 109 red-line set re-enumerated three times with non-identical membership（网络访问 vs 网络面; 调度器 vs 运行时） → FR-019/A-05/SC-006/**CHK034**
6. `tasks.md` — SC-006 not binary: shape-gate exception form/authority undefined; mixes containment with determinism → SC-006/A-04/FR-015/**CHK035**
7. `contracts/guards.contract.md` — non-restatement asymmetric: pinning→109 has no counting unit or guard leg → FR-009/SC-005/FR-018/**CHK021**
8. `contracts/boundaries.contract.md` — containment baseline "implementation-entry commit" undefined as referent; allowed delta bounded only by resolution; no inside-set invariant → FR-009/SC-005/US5-2/**CHK020**
9. `none` — A-02's "cite, do not restate the numeric table" has no unit; the spec's own evidence table restates 150 / ~99.5% / ~75.8% / ~77.4% / 0% → A-02/FR-006/**CHK009**
10. `tasks.md` — downstream-not-refreshed edge defines no readable refresh/version marker → Edge Cases/A-07/**CHK040**

### Detector C (12/12 carried)

1. `tasks.md` — container audit undecidable from requirements alone（five lists, `generated_at` exclusion, inventory command only in plan/contract） → FR-018/SC-006/US4-AS4/**CHK033**
2. `guards.contract.md` — SC-004's "each changed file mirror-identical" void for the generated live instructions and repo-only tests; no exclusion class → SC-004/FR-017/A-07/**CHK028**
3. `plan.md` — FR-017 bans new directories while FR-018/SC-008 require frozen baselines（plan uses `test-evidence/container-baseline/`） → FR-017/FR-018/SC-008/**CHK029**
4. `tasks.md` — inverse-sample obligation lacks granularity: one check over five lists, one mutation cannot exercise lists 2–5; no recording duty → FR-018/SC-001/SC-006/**CHK032**
5. `tasks.md` — per-tool-copy byte identity (FR-016) and framework-map rows (FR-017) lack any SC → FR-016/FR-017/SC-004/**CHK026**
6. `plan.md` — ambient pointer target set conflicts: FR-014 two, contract three, SC-004 neither → FR-014/SC-004/**CHK027**
7. `plan.md` — instructions byte-budget owner has no path/guard module; US4-AS2 "literals move same batch" vs A-04/C-30 "budget unchanged" → A-04/FR-014/US4-AS2/**CHK027**
8. `tasks.md` — FR-012 never numbers/counts its decision branches; SC-003 says "all decision points"; "six" arrives only from contract → FR-012/SC-003/C-18/**CHK031**
9. `none` — SC-008 not readable-decidable: "instance of pattern B" undefined; audit-record content unasserted; "covered by SC-002 scan" false for live instructions and per-tool copies → SC-008/**CHK038**
10. `contracts/distribution.contract.md` — FR-021 anchors discretionary ("必要处"); pointer set unenumerated so SC-007 cannot catch a missing-but-necessary anchor → FR-021/SC-007/A-09/**CHK014**（+**CHK015**）
11. `tasks.md` — A-09/SC-003 bound examples by existence + path resolution only; no relevance criterion → A-09/FR-013/SC-003/**CHK016**
12. `plan.md` — A-08 leaves the surface set open while SC-004 enumerates a fixed list → A-08/SC-004/**CHK026**

## Validation adjustments

- **0 findings rejected.** All 34 were carried into the 40-item checklist; composite items absorb related findings (e.g. CHK027 carries both the ambient target-set conflict and the budget-literal conflict).
- **2 findings re-scoped** during validation（downgrade analogue for a checklist with no severity tiers）:
  1. Detector C#8: FR-012 *does* list six decision concerns in prose（何时 / 哪层 / 几次 / 如何验证 / 预算共存 / 何时改判）; the deficit is count fixity and guard anchoring, not total absence — CHK031 states the narrower gap.
  2. Detector B#8: FR-009 already bounds the added line's content to a path reference; the actual gaps are the undefined 「指针行」 and the baseline-capture duty — CHK020 states the narrower gap.
- **Clean areas reported by detectors**: FR-005's owner-outranks-pins and no-voting rule; FR-020's growth/same-batch clause and no-second-map rule; US1-2's repair direction; the renamed-heading and un-refreshed-downstream edge semantics; FR-004's four admission-criterion wordings（apart from count ambiguity）; FR-013's A–E naming; FR-019's zero-new-scanner wording; the 109 division-of-labour statement itself.

## Detector anomaly lines and disposition

| # | Detector | Anomaly (verbatim, condensed) | Disposition |
|---|---|---|---|
| 1 | A | A-06 says Pinning is new with no owner page and schedules the glossary proposal at wrap-up, but `.specify/glossary.md:212` already carries `Pinning (钉住)` (`auto`/`proposed`) pointing at the not-yet-existing owner page — FR-011's proposal duty is discharged, or repeating it creates the duplicate it forbids | Captured as **CHK024**（glossary obligation completeness/verification）; non-blocking, for analyze |
| 2 | A | A-02 forbids restating the numeric table, while the spec's evidence table and the position-immune edge case are the only places those numbers appear in-article — the spec is the restatement it prohibits | Captured as **CHK009**; non-blocking, for analyze |
| 3 | B | `test-evidence/clarify-glossary-conflict.txt` records the engine returning `conflict: true`, explained away as a self-hit; no artifact resolves the Seal「钉住提交」 glossary sense separation | Captured as **CHK024**; non-blocking, for analyze |
| 4 | B | requirements' evidence-anchor table quotes the numeric literals A-02/FR-006 forbid restating | Merged into **CHK009**（same as #2） |
| 5 | C | US4-AS4 asserts no new "运行时", but FR-018's comparand contains no runtime list — the scenario asserts a criterion with no comparator | Captured as **CHK034** |
| 6 | C | FR-019 zero-new-mechanism vs the plan's three new test modules — no requirement says whether a new `tests/` module counts as a mechanism, and the five-list comparand cannot see `tests/` | Captured as **CHK034** |

No detector anomaly blocked the stage: each names a requirement-quality defect that the checklist exists to surface, not a defect in producing the checklist. Their CHK carriers are listed above.

## Report

Same-author condition held for the **line** but not for **this executor**; the gate's "does not fire" branch applied and the stricter delegated path was executed anyway. Detection split: 3 scopes × disjoint quality dimensions. Findings: 34 raw → 40 CHK items, 34/34 carried, 0 rejected, 2 re-scoped. Anomaly lines: 6, all dispositioned to CHK items, none outstanding. Checklists produced: `.specify/specs/120-pinning-methodology/checklists/requirements-quality-2026-12-03.md`。