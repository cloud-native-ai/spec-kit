# Feature Detail: Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）

**Feature ID**: 117
**Name**: Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）
**Description**: plan 期把本特性会改动的既有事实（token/字面量、计数/数字、措辞/短语）在测试树中强制清扫，逐条点名受影响的 pinned 测试与预期 re-pin 行（100 REC-T1）；同时在 plan 检查点定稿预期制品集（090/099 REC-T1），tasks 消费两项结果，feature detail 只投影指针。稳定优先：模板与技能文本加法，不改既有 plan 门判据、扫描器模式或任务行格式。
**Status**: Planned
**Created**: 2026-11-30
**Last Updated**: 2026-11-30

## Overview

Standalone Feature registered at the clarify checkpoint (2026-11-30, Mode A on line `117-plan-fact-impact`). It converts two deferred template-layer recommendations into acceptance obligations: the fact-impact sweep (ai-harness `100-migrate-skill-prefix` REC-T1 — a 32-row tasks file missed three pinned tests; implement added two re-pin rows and re-pinned a test no artifact named) and the expected artifact set settled at plan time (ai-harness `090-loop-state-recovery` REC-T1 and `099-pre-action-structure-review` REC-T1 — review reconstructed the denominator after `contracts/`, `data-model.md` and `quickstart.md` went missing, and a 242-row closure registry voided DoD-7). Both deferrals were recorded and re-confirmed by Feature 114's introspection coverage (`test-evidence/introspection-coverage.md`, rows 37/38, 2026-11-29).

Scope: four template/skill owners — `templates/plan-template.md`, `templates/tasks-template.md`, `templates/feature-details-template.md`, `skills/internal/create-plan/SKILL.md` — plus their runtime mirrors. Zero script changes, zero new gates, zero new stores or registries. The review-side derivation of the expected set stays owned by `shared/workflow/acceptance-hardening.md` § Review Composition; the plan declaration lands where that rule already reads (§ Project Structure). Stable-first: existing plan gates (`pre-analyze-check.py --stage plan`, Constitution Check), the confirmation-gate scanner's patterns and total, runner/watcher semantics and task-row format rules are unchanged.

Binding (recorded in `requirements.md` § Clarifications › Session 2026-11-30（clarify）): a new standalone Feature 117 — 114 covers the driver surface and is already Ready for Review; its deferred rows say "follow-up feature"; Feature 009 (Plan Command) is legacy Completed with no sibling-spec precedent; 115/116/118/119 are live concurrent lines and this repo keeps feature IDs equal to their standalone spec numbers.

## Latest Review

- **2026-11-30 — clarify (Mode A, self-adjudicated)**: two questions adjudicated and integrated into `requirements.md`; Feature bound as new ID 117 with this detail file and the index row (Total Features 110 → 111). Rulings: (1) new standalone Feature 117, not a slice of 114 (evidence above); (2) A-05's factual premise corrected — this repo DOES declare a standard lifecycle target: the `.specify/features.md` feature registry (one row per feature, `Total Features` and rows edited together; registration rule owned by `shared/workflow/feature-integration.md` § Feature Binding Rules) plus the bound feature detail file, pinned by `tests/contract/test_spec_feature_binding_integrity.py` C-2 and `tests/contract/test_registry_completeness.py` c3; the template's explicit `none` branch stays for repos without such a declaration (SC-004 fixture branch). `validate-requirements.py` → `status: ok` (0 error / 0 warning; 189 lines / 18 definition rows / 4 shared strings; doc-order pass). `pre-analyze-check.py --stage requirements` → `decision=pass` (errors=0 / advisories=0; `fr=12 sc=6`). Evidence: `.specify/specs/117-plan-fact-impact/test-evidence/clarify-validator.txt`, `clarify-pre-analyze.txt`, `clarify-registry-guards.txt`.

- **2026-11-30 — plan (`/speckit.plan`)**: `plan.md` + `research.md` + `data-model.md` (10 entities) + `contracts/` ×4 (43 clauses) + `quickstart.md` (7 scenarios) + `feature-ref.md` (FR 12/12, SC 6/6) landed; plan-stage gate `pre-analyze-check.py --stage plan` → decision=pass (errors=0, advisories=32 — 4 external-namespace notices for the QA-10 adjudication label and 28 not-yet-created artifact paths, all non-blocking). Requirements corrected upstream: SC-005's allowed-difference set now references this plan's Expected Artifact Set declaration (QA-10), because its original enumeration omitted the contract tests and fixtures that SC-003/SC-004 require. This feature's own fact-impact sweep (voluntary, A-06): four new section literals with explicit zero-hit readings; 33 owner-reference hits across 28 test files, all `coincidental`, `affected` = 0. Status Draft → Planned.

- **2026-11-30 — checklist (`/speckit.checklist`)**: `checklists/requirements-quality-2026-11-30.md` landed — 40 question-form requirements-quality items (CHK001…CHK040; Clarity 9 / Measurability 8 / Gap 6 / Ambiguity 6 / Completeness 2 / Consistency 2 / Coverage 2 / Traceability 2 / Conflict 1 / Dependency 1 / NFR 1), 40/40 carrying a traceability anchor (≥80% floor satisfied), covering FR 12/12 and SC 6/6 across eight sections (sweep completeness, classification & re-pin boundaries, tasks-coverage carrier, expected artifact set, lifecycle target, projection, stability/NFR, measurability & traceability). Mechanical readings: `validate-requirements.py` → `status: ok` (193 lines / 18 definition rows / 4 shared strings / 0 error / 0 warning); spec readings 12 FR / 6 SC / 4 STR / 7 A / 3 user stories / 8 edge cases / 4 RS / 43 clauses / 33 task rows / 38 EAS members. The same-author detection gate does NOT fire (upstream artifacts were authored by this line's independent stage executors), so no detector subagent was dispatched and the gap scan was a direct read; the skill's concurrency reading is requested=1 / effective=1 / effective_reason=single-unit. Status stays `Planned` — the checklist sits before `/speckit.implement`, so per the Feature Integration Protocol it initiates no `Implemented → Ready for Review` transition and manufactures no code-segment conclusion. Twelve observations are left for downstream adjudication (e.g. the "pinned" predicate definition, the standard spec-stage member owner, the review "outside the set" reading, the `affected` count vs zero-copy tension, the self-referential allowed-difference set, template neutrality as NFR) — see the checklist § Notes. Evidence: `test-evidence/checklist-requirements-validator.txt`, `checklist-spec-readings.txt`, `checklist-selfcheck.txt`.

- **2026-11-30 — tasks (Tasks stage)**: `tasks.md` landed — 33 dependency-ordered rows (Setup 3 / Foundational 6 / US1 4 / US2 5 / US3 4 / Polish 11), Tests Mode ON (Principle IV "Test-First & Contract-Driven Implementation" plus the Principle VII template-only gate; structural contract tests, not runtime tests), 43 contract clauses partitioned exactly once and monotonically (T013 12 / T018 14 / T022 7 / T026 5 / T027 2 / T028 1 / T029 2), 12/12 FR and 6/6 SC in the coverage map, and a 38-member Plan-Derived Coverage map (11 standard-spec-stage + 25 feature-delivery + 2 lifecycle-target; the affected-pinned-test source is an explicit zero — the plan's sweep records `affected` = 0). Gates: `validate-tasks.py` PASS (0 error / 0 warning); `pre-analyze-check.py --stage tasks` `decision=pass` (errors=0 / 72 expected advisories: 4 external-namespace QA-10 mentions + 68 not-yet-created paths); `account-clause-coverage.py` `status: ok` (claimed 43, FR 12/12, 785 baseline-internal uncovered) with `coverage-baseline.txt` frozen at `f2f8504c4`. Status remains `Planned` — `Implemented` belongs to `/speckit.implement`. Evidence: `.specify/specs/117-plan-fact-impact/test-evidence/tasks-validator.txt`, `pre-analyze-tasks.txt`, `coverage-baseline.txt`.

## Key Changes

1. Plan template gains the mandatory [[STR-001]] section: every class of fact the feature changes (token/literal, count/number, wording/phrase at minimum) with its search pattern and the test-tree scope (FR-001).
2. Each sweep fact carries the exact executed command and complete hits; zero-hit readings are explicit, and an unexecuted or non-reproducible search never counts as a sweep (FR-002).
3. Every hit is classified `affected` or `coincidental` with its reason; affected entries name the repo-relative test path (node id when selectable), the current pinned text and the expected re-pin line (FR-003).
4. Tasks template gains the mandatory [[STR-003]] section: every affected pinned test and every expected-artifact member maps to at least one owning task row, and an unclaimed entry blocks completion (FR-004, FR-008).
5. The plan declares its complete expected artifact set in [[STR-002]] inside § Project Structure: standard spec-stage members, feature-specific deliveries, every pinned test file whose assertions the sweep classifies `affected`, and the repo's standard lifecycle target — or a reduced set with per-item reasons; the declaration is settled before the plan checkpoint (FR-005, FR-006, FR-007).
6. The feature-details template gains a mandatory [[STR-004]] projection: pointer lines for the expected set and the sweep result (`no hits` written explicitly), never a copy of members, hits, assertion text or counts (FR-009).
7. The create-plan skill carries both obligations as mandatory workflow steps and reports their readings at the plan checkpoint; existing plan-stage gate criteria and verdicts are untouched (FR-010, FR-011, FR-012).

## Implementation Notes

- **Stable boundary**: only template/skill text plus mirrors change; zero script edits, zero new gates, zero new stores. `scan-confirmation-gates.py` total must equal the pre-change baseline, and the scanner's patterns/exemptions are not modified (FR-012).
- **Single derivation rule**: the review-side expected-set derivation stays with `shared/workflow/acceptance-hardening.md` § Review Composition; the plan's declaration is written at the location that rule reads and adds no second enumeration or validator (FR-006).
- **Evidence-only source**: ai-harness specs (`090`, `099`, `100`) are read-only evidence roots, never runtime dependencies.
- **Plan-time baseline (2026-11-30)**: confirmation-gate scanner total 30 / violations 0; mirror drift zero; full-suite failing names 223 (environment-sensitive; Feature 114's 2026-11-28 readings were 229/236/220) recorded in `test-evidence/plan-full-failed-names.txt`, with the touched contract-test subset's 6 names in `plan-baseline-failed-names.txt` (3 stale gate-total pins at 27, 2 decision-tension pins, 1 roster pin); no failure names this feature's spec or detail artifacts; the implement stage compares failures by name against these files.
- **Reverse cross-reference deviation (disclosed recovery point)**: the clarify taxonomy asks for a reverse cross-reference in the neighbouring Feature when a new Feature is created; this dispatch limits commits to this feature's artifacts, so the承接 relation is recorded in this detail file instead of editing `.specify/features/114-driver-stability-hardening.md` — same deviation shape as Feature 113's clarify (2026-11-28).
- **No persistent IDs coined at clarify**: the two rulings live in `requirements.md` § Clarifications; no D-/OI-/REC- identifier was introduced, so `register.md` needs no new row.

## Future Evolution Suggestions

- Once the sweep has been exercised across several features, consider a deterministic helper that renders the recorded commands' hit sets; do not add it before recurrence evidence exists.
- If the expected-artifact-set declaration and the review derivation ever disagree in practice, prefer narrowing the declaration contract over adding a second validator.

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/117-plan-fact-impact.md`
- Requirements: `.specify/specs/117-plan-fact-impact/requirements.md`
- Quality Checklist: `.specify/specs/117-plan-fact-impact/checklists/requirements.md`（requirements 阶段）; `.specify/specs/117-plan-fact-impact/checklists/requirements-quality-2026-11-30.md`（checklist 阶段）
- Evidence: `.specify/specs/117-plan-fact-impact/test-evidence/`

## Related Specifications/Requirements

- `.specify/specs/117-plan-fact-impact/requirements.md`（本 Feature 首个规格，权威）
  Quality Checklist: `.specify/specs/117-plan-fact-impact/checklists/requirements.md`（requirements 阶段）; `.specify/specs/117-plan-fact-impact/checklists/requirements-quality-2026-11-30.md`（checklist 阶段）
- 承接关系（只引用不改写）:
  - `.specify/features/114-driver-stability-hardening.md` — 其自省 coverage（`test-evidence/introspection-coverage.md`）第 37/38 行延期两项建议：100 REC-T1（fact-impact sweep）与 090/099 REC-T1（expected artifact set at plan time）；本 Feature 承接这两项的模板/技能层落地。
  - ai-harness `.ah/specs/{090,099,100}-*/review.md` — 证据源（只读，非运行时依赖）。

## Status Tracking

- **Draft**: 2026-11-30 — requirements + clarify complete; index row and this detail file landed (clarify does not advance the lifecycle).
- **Planned**: `/speckit.plan` — `plan.md`, `data-model.md`, `contracts/` and `quickstart.md` exist for the bound requirement, and the Constitution Check has no unjustified Fail rows.
- **Implemented**: `/speckit.implement` — the four conjunctive conditions hold (zero open task rows; a status row per criterion; every `final`-path criterion `pass`; the feature smoke record `pass`).
- **Blocked**: `/speckit.implement` — the tasks are closed and at least one `final`-path criterion is not `pass`.
- **Ready for Review**: `/speckit.review` — the four conjunctive conditions of the gate below hold (no unresolved deferred tasks; review evidence produced; the current code record carries no `blocking`; no `final`-path criterion blocked/deferred/failed without a user waiver).
- **Sealed**: `/speckit.seal` — review concluded with zero unhandled P0 and all acceptance records complete (owner: `shared/workflow/acceptance-hardening.md` § Feature Status).
- **Completed** (legacy — closed for new work): retained for pre-`Sealed` records only; new work must reach `Sealed`.
### Canonical Status State Machine (single source of truth)

This is the authoritative transition table cited by `/speckit.feature`, `/speckit.plan`, `/speckit.tasks`, and `/speckit.implement`. Those commands MUST NOT paraphrase the rules — they MUST point at this section.

Owner of the schemas projected here: `shared/workflow/acceptance-hardening.md` § Feature Status / § Verification Vocabulary / § Gates. This block is a **declared carrier**: it physically holds the rules where whoever edits a feature detail needs them, it may not widen a value domain, and where it and the owner disagree the owner wins and this block is stale.

| From | To | Owner Command | Trigger / Definition of Done |
|------|------|----------------|------------------------------|
| (n/a) | Draft | `/speckit.feature` | Feature row first added to `.specify/features.md`. |
| Draft | Planned | `/speckit.plan` | `plan.md`, `data-model.md`, `contracts/`, and `quickstart.md` exist for the requirement bound to this feature; Constitution Check has no unjustified Fail rows. |
| Planned | Implemented | `/speckit.implement` | **Four conjunctive conditions, all required** — stated in full in the block below. Three of four is `Blocked`, never a partial pass. |
| Planned | Blocked | `/speckit.implement` | The tasks are closed and at least one `final`-path criterion is not `pass`. This is the honest landing when the work that could be done is done and the feature is still not acceptable. |
| Blocked | Implemented | `/speckit.implement` | The blocker is lifted **and** every `final`-path criterion is `pass` — both, not either. |
| Blocked | Ready for Review | **illegal** | Not a transition. A blocked feature has not earned review; it MUST re-enter through `Implemented`. |
| Implemented | Blocked | `/speckit.implement` / `/speckit.review` — audit correction | Permitted **only** as an audit correction, and only while it cites the evidence that makes the earlier claim false. |
| Implemented | Ready for Review | `/speckit.review` (or human) | **Four conjunctive conditions, all required**: every deferred (`[~]`) task resolved or explicitly waived; review evidence produced; the current code-segment record (`code-review.md`) contains no `blocking` entry; and no `final`-path criterion sits in `blocked` / `deferred` / `fail` unless an explicit user waiver names it. Stated in full in **the gate below**, which owns them — this cell is their summary. |
| Ready for Review | Sealed | `/speckit.seal` | **Terminal status for new work.** Review concluded with zero unhandled P0, acceptance records complete, merge-back done when slices exist — the conjunctive conditions are owned by `shared/workflow/acceptance-hardening.md` § Feature Status, and this cell is their summary. |
| Ready for Review | Completed | **legacy only — closed for new work** | Retained for records written before `Sealed` existed: no retroactive rewrite, no downgrade, and new work MUST NOT land `Completed`. A legacy `Completed` row does not automatically earn archive admission. |
| Sealed | Ready for Review | `/speckit.seal` — audit correction | Permitted **only** as an audit correction, and only while it cites the evidence that falsifies the seal conclusion (same shape as `Implemented → Blocked`). |

#### `Planned → Implemented` — four conjunctive conditions

All four MUST hold. Three of four is `Blocked`.

1. `tasks.md` carries zero open rows — no `[ ]` and no `[>`.
2. Every success criterion has a `SC-NNN_status=` row in `verification.md`, drawn from the six-value vocabulary owned by `.specify/templates/verification-log-template.md` (MUST NOT be narrowed to a subset of it — an honest `partial` is a legal status, not a DoD failure).
3. **Every `final`-path criterion's status is `pass`.** `final` and `supporting` are read from each criterion's `**Path**` marker, whose form and meaning are owned by `shared/workflow/acceptance-hardening.md` § Closure Verdict; a `final` criterion is the one that proves the feature's main user journey works, so a `supporting`-path non-`pass` cannot refuse the transition and a `final`-path non-`pass` always does.
4. **The feature's smoke record is `pass`** — one command recorded verbatim, its recorded exit code `0`, and an evidence path that exists and is non-empty. A feature that cannot run its smoke is `Blocked`; "needs a real cluster" or "needs real network" is not an exemption, either the command is made deterministic on a local fixture or the feature is blocked.

A feature that satisfies (1), (2) and (4) but not (3) — zero open tasks, a status row per criterion, a green smoke — is exactly the shape that used to be readable as `Implemented`, and it is `Blocked`.

**Never regress — two narrow audit corrections.** Every backward transition stays illegal, with exactly two exceptions, each an audit correction that cites its evidence: `Implemented → Blocked` and `Sealed → Ready for Review`, and only while the citation makes the earlier claim false. "The user did not object", an agent's own confirmation, and a later discovery that nobody wrote down are not evidence. Neither exception widens into a general rollback channel.

**Critical contract**: `/speckit.plan` MUST land status `Planned` (not `Implemented`). `/speckit.implement` MUST advance `Planned → Implemented` only when all four conditions above hold, and MUST land `Blocked` when they do not; if any task is `[~]` deferred, append a ` (deferred: T<comma-list>)` suffix to the `Last Updated` cell in `features.md` so the deferral is visible at the index level.

**Extension slice rule**: when a later requirement plans an extension of a Feature whose status is already `Implemented`, the status is NOT regressed (`Implemented → Planned` is not a legal transition). Instead: keep the status, record the extension's planning in the Feature detail (Latest Review / Key Changes) and in the `features.md` Last Updated cell, and let the extension's own `/speckit.implement` run re-assert `Implemented` with updated evidence when it closes.

**The `Implemented → Ready for Review` gate.** This block owns the transition's criteria. Every other artifact that touches this transition — `/speckit.review`, `/speckit.checklist`, the process report's code subsection, the `## Latest Review` review-record entry above — reaches them here by reference and carries no second wording of them.

1. **Four conjunctive conditions, all required**: (a) every deferred (`[~]`) task is resolved or explicitly waived; (b) review evidence has been produced; (c) the current code-segment record contains no `blocking` entry; and (d) **the fourth condition — no `final`-path criterion sits in `blocked` / `deferred` / `fail`, unless an explicit user waiver names that criterion.** `final` and `supporting` are read from the criterion's `**Path**` marker, whose owner is `shared/workflow/acceptance-hardening.md` § Closure Verdict, and a waiver is the user's alone: a user-authored artifact or the user's own ruling is one, while a driver's or an agent's confirmation and the absence of objection are not (item 5 states that boundary in full). This item is the only place the fourth condition is stated; `/speckit.review`, `/speckit.checklist` and `shared/workflow/feature-integration.md` § Pre-Status-Flip Gate reach it here and carry no second wording of it.
2. **The third condition is an existence test over the current record.** It reads `code-review.md` — the record the latest code-segment run wrote — and asks one question: does that file contain at least one `blocking` entry? One such heading blocks the transition. A later run that writes a record carrying zero `blocking` entries no longer blocks, and that is the whole mechanism: there is no clearing action and no cleared state, so no artifact explains how an entry becomes cleared and no run is ever asked to mark one. Archived records (`code-review-<YYYYMMDDTHHMMSSZ>.md`) are never counted — they are history, not this gate's input.
3. **The six-level vocabulary is read directly.** The severity words are `blocking`, `important`, `suggestion`, `nitpick`, `question` and `praise`, owned by `skills/internal/code-review/SKILL.md`. The gate reads those words as written. Relabelling them as `P0`/`P1`/`P2`, converting between the two families, or consulting a mapping matrix before judging is forbidden: the process family (`P0`/`P1`/`P2`) has its own owner, and no conversion, no mapping table and no unified score exists between the two.
4. **`important` does not block, but each `important` item must be answered.** With only `important` items open and no `blocking` entry, the transition is allowed, and each `important` item must be answered — agreement or disagreement, with a reason. `suggestion`, `nitpick`, `question` and `praise` never block and require no answer; none of the four is a transition condition.
5. **A waiver exists only as an explicit user ruling.** A user-authored waiver artifact, or the user's own ruling in the session, is a waiver; a driver's or an orchestrator's confirmation is an agent's confirmation and is never a user ruling, and the absence of objection is not a waiver either. The agent never downgrades, merges or excludes a `blocking` entry inside this judgement. When a waiver exists it is written onto both verifiable carriers — the process report's code subsection and this feature detail's `## Latest Review` review-record entry.
6. **The unattended disposition is halt-and-report.** Without an explicit user ruling the run stops before the transition, reports the block, and records `blocking-unresolved` as the named refusal literal in the process report's code subsection and in the conclusion the command returns. A run must never leave the status at `Implemented` while presenting itself as a completed review.
7. **A refusal names the failed condition and leaves the status at `Implemented`.** The reason states which of the four conditions failed — a `blocking` entry in the current code-segment record, missing review evidence, deferred tasks not yet resolved or waived, or a `final`-path criterion sitting in `blocked` / `deferred` / `fail` without a user waiver — not merely that the transition was refused. It is written onto both verifiable carriers.
8. **`not-applicable` and `not-evaluated` do not block, and are disclosed.** A code segment with either verdict does not block the transition; each is disclosed on both verifiable carriers — the process report's code subsection (`### 2.1`) and the review-record entry above. The closing summary may restate it and carries no obligation of its own; it is a presentation, not a third carrier.
9. **One checkpoint, after both segments.** The transition is judged once, after the process segment and the code segment have both finished and both artifacts (`review.md` and, when the code segment ran, `code-review.md`) are on disk. Because the code segment's conclusion is one of the conditions' inputs, the status must not flip before that segment completes; an early flip is a violation even when the process segment already passed.

