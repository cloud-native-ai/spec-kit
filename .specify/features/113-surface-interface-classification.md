# Feature Detail: Surface Interface Classification（表面接口分类）

**Feature ID**: 113
**Name**: Surface Interface Classification（表面接口分类）
**Description**: 命令与技能分人读面（human-facing / `external`）与机读面（machine-facing / `internal`）两类：人读面在无参数或模糊输入时默认以自然语言回应（摘要、现状说明或具体的下一步问题），机读面以确定性程序化契约（调用形式、退出码、输出 schema）为唯一入口；为全部表面建立封闭二值分类、单一派生清单与确定性检查器，并按表面族分批改造、零回归。
**Status**: Planned
**Created**: 2026-11-28
**Last Updated**: 2026-11-28

## Overview

Registered as a standalone Feature at the clarify checkpoint (2026-11-28, Mode A on line `113-surface-interface-classification`). The brief asks for one architectural principle — human entry points speak natural language, machine entry points speak programmatic contracts — to be fixed in governance, classified per surface, machine-checked, and rolled out in batches without regressing existing machine contracts. The triggering defect is `/speckit.humanize` returning a usage/flag block when called with no arguments.

The clarify pass self-adjudicated three rulings (unattended; recorded in `requirements.md` § Clarifications › Session 2026-11-28):

1. **Binding**: create a new Feature 113. No existing Feature covers command/skill surface facing as a whole — 069 owns the `flow_class` (execution/expression) gate-selection axis, 089 owns the script flag contract and the `classification` marker carrier, 062/080 are humanize evolution slices, 051 is readability discipline, 083 is meta-skill governance.
2. **Marker semantics**: the reused `classification: external|internal` marker is single-meaning for **facing**. The old provenance consumer (`shared/definitions/script-interface-definitions.md` §1.5 / `scripts/python/script-interface-check.py`) must migrate to an independent source signal as an intentional substitution under FR-012, with zero-regression evidence.
3. **Enumeration roots**: exactly one authoritative surface tree per installation — framework sources `templates/commands/*.md` + `skills/external/*/SKILL.md` + `skills/internal/*/SKILL.md`; installed mirrors and per-tool copies inherit classification, are verified by projection/sync checks, and are never separately classified or double-counted.

## Latest Review

- **2026-11-28 — clarify (Mode A, self-adjudicated)**: three questions adjudicated and integrated into `requirements.md`; Feature bound as new ID 113 with this detail file and the index row. `validate-requirements.py` → `status: ok` (0 error / 0 warning; 209 lines / 24 definition rows / 4 shared strings; doc-order pass). `pre-analyze-check.py --stage requirements` → `decision=pass` (errors=0 / advisories=0; `fr=18 sc=6`). Measured surface baseline for the enumeration ruling: 33 command templates, 18 external skills, 43 internal skills; directory/marker alignment 100% (0 mismatches). Evidence: `.specify/specs/113-surface-interface-classification/test-evidence/clarify-validator.txt`, `clarify-pre-analyze.txt`.
- **2026-11-28 — plan (Plan stage)**: owner page named `shared/definitions/surface-interface-definitions.md`; marker key/grammar stay at `script-interface-definitions.md` while the meaning moves to the owner page; new read-only checker `scripts/python/surface-interface-check.py` with `check` / `inventory` / `lookup`; two enumeration modes (framework source and client install) with the generator carrying the classification token into per-tool copies; humanize no-arg becomes a `session-summary` mode; 43 internal skills gain declared programmatic contracts with `human_entry`, 18 external skills and 33 commands gain default-response blocks; four rollout batches behind foundation B0. Measured: 33 commands / 18+43 skills; flow-class 94 units clean; mirror and per-tool copy baselines rc 0; §1.5 old-vs-new equivalence over 61 skills = 0 divergences. Gates: `pre-analyze-check.py --stage plan` → `decision=pass` (0 error / 41 expected advisories), tension validator `ok` (N/A form), plan integrity 1/1/0/1. Same-author audit: two disjoint read-only scopes; findings fixed before commit (record: `test-evidence/plan-audit.md`). Feature status Draft → Planned. Evidence: `.specify/specs/113-surface-interface-classification/test-evidence/plan-stage-2026-11-28.md`.
- **2026-11-28 — tasks (Tasks stage)**: `tasks.md` landed — 49 dependency-ordered rows (Setup 4 / Foundational-B0 12 / US1 6 / US2 4 / US3 7 / US4 5 / US5 11), Tests Mode ON (Principle IV), 62 contract clauses partitioned exactly once (T014 20 / T015 8 / T033 12 / T038 7 / T049 15) with monotonic clause order per contract, 18/18 FR and 6/6 SC in the coverage map. Gates: `validate-tasks.py` PASS (0 error / 0 warning); `pre-analyze-check.py --stage tasks` `decision=pass` (0 error / 97 expected advisories: 25 external-namespace `IP-*` mentions + 72 not-yet-created paths); `decomposition-check.py --mode tasks` `proceed` (18 FR / 49 tasks); workspace guard clean; `account-clause-coverage.py` `status: ok` (claimed 62, FR 18/18, 785 baseline-internal uncovered) with `coverage-baseline.txt` frozen at `ff5b2cc2cff0`. Two out-of-plan premises found and carried into the task list: the shared `EXCEPTION_LIMBS` second definition point (`scripts/python/script_interface_cli.py:139`, T010) and the glossary's legacy meaning pointer to the old anchor (T021, anchor body left to `/speckit.anchor`). Status remains `Planned` — `Implemented` belongs to `/speckit.implement`. Evidence: `.specify/specs/113-surface-interface-classification/test-evidence/tasks-stage-2026-11-28.md`.
- **2026-11-28 — checklist (Checklist stage)**: `checklists/surface-interface-2026-11-28.md` landed — 39 requirements-quality items (CHK001…CHK039; 6 satisfied / 33 open; 100% traceability; soft cap 40 not exceeded) in six quality-dimension sections, focused on classification governance and human/machine response contracts. Same-author detection was delegated to two fresh-context read-only detectors under `shared/workflow/objective-analysis-gate.md` (A: requirements-internal, 19 rows; B: cross-artifact gap sensing, 18 rows): 33 accepted, 3 dropped as misreadings, 1 downgraded to a plan-side wording item (≈11%). Status remains `Planned` — a pre-implement checklist initiates no lifecycle transition and manufactures no code-segment conclusion. Evidence: `.specify/specs/113-surface-interface-classification/test-evidence/checklist-stage-2026-11-28.md`.
- **2026-11-28 — review (four segments + Acceptance Reality Check)**: entry status `Planned` — the implement stage never landed `Planned → Implemented` (no `verification.md`; closure checker exit 2). The review materialized `verification.md` from `test-evidence/verification-input.md` (plus four `RS-005…RS-008_joint_acceptance=` rows); the checker then returned `accept` (`final_path` pass 2 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 2; completion conditions 4/4 true). Segment verdicts: process `pass` with 1 P0 (F1, independently confirmed) / 7 P1 / 12 P2; artifact `pass` 10/10 after the repair (9/10 at entry); implementation `pass` (smoke `5 passed`, exit 0; targeted 10-file set 9 failed / 361 passed, all 9 names a strict subset of the 10-name baseline, zero new); code `not-evaluated` (556 changed / 26 judged / 530 legal skips / 0 gap; 0 `blocking`, 1 `important` answered, gate `allow`). The `Implemented → Ready for Review` transition is **refused** (`blocking-unresolved`, state-drift): the from-state is `Planned`, and `Planned → Implemented` is `/speckit.implement`'s transition. Status stays `Planned`. Records: `review.md`, `code-review.md`. Evidence: `test-evidence/review-arc.json`, `review-arc-first-block.txt`, `review-arc-entry-state.txt`, `review-smoke.txt`, `review-regression-diff.txt`, `review-checker.txt`, `review-sc004-pair.txt`.

## Key Changes

1. One principle owner page — `shared/definitions/surface-interface-definitions.md` — owns the human-facing / machine-facing principle and the closed classification vocabulary; constitution and `.specify/instructions.md` carry pointers only (FR-001, FR-015, FR-016).
2. Closed binary classification for every command and skill: skills reuse the existing `SKILL.md` `classification` marker, now single-meaning for facing; commands gain the same axis; no second hand-written registry (FR-002, FR-003, FR-017).
3. A deterministic checker enumerates the authoritative surface tree at runtime and fails by name on missing, duplicate, or conflicting classifications; one derived inventory view, no second hand-written list (FR-003, FR-004, FR-011, FR-014, FR-018).
4. Human-facing surfaces answer no-arg or incomprehensible input with a natural-language response (summary, status, or one concrete next question), grounded only in observable facts, with explicit empty/unattended honesty (FR-005, FR-006, FR-007, FR-009, FR-013).
5. Machine-facing surfaces publish a programmatic contract and are not registered as human entry points; human addressing of an internal surface fails closed and points at the human entry (FR-008).
6. Existing surfaces are reworked in surface-family batches, each with a runtime inventory, a change list, and zero-regression evidence; intentional substitutions are recorded and approved (FR-012; batch families in A-07).

## Implementation Notes

- **Marker semantics migration**: the new principle page owns the facing meaning and the equivalence between `human-facing` / `machine-facing` and `external` / `internal`; `script-interface-definitions.md` keeps the marker carrier (key and grammar) and its §1.5 third-party test becomes the distribution-layer path alone as the plan's chosen independent provenance signal (mechanism decided at plan; FR-012 substitution with 0 divergences measured over 61 skills).
- **Enumeration scope**: `.github/skills` is a compatibility symlink, not a surface; `.specify/skills/` and `.qoder/skills/` are installed copies that inherit the source classification. A downstream installation with no framework source tree uses its installed copies as its single authoritative tree.
- **Dated measurement, not a requirement literal**: 33 command templates (0 classified yet), 18 external skills (`classification: external`), 43 internal skills (`classification: internal`), directory/marker mismatches 0, measured 2026-11-28. FR-011 forbids writing point-in-time counts into the requirements as normative values, so these numbers live only as this dated reading.
- **Reverse cross-reference deviation (disclosed recovery point)**: `clarify-taxonomy.md` § Mode A asks for a reverse cross-reference in the neighbouring Feature when a new Feature is created. This run's dispatch limits commits to this feature's artifacts, so the承接 relations are recorded here instead of modifying other Feature detail files — 069 (classification-axis registration and checker precedent), 089 (`classification` marker owner and script-contract consumer), 062/080 (humanize as the first human-facing instance), 051 (readability discipline), 083 (meta-skill governance). Same deviation shape as Feature 069's clarified precedent.
- **Plan resolution (2026-11-28)**: the deferred items are decided — owner page `shared/definitions/surface-interface-definitions.md`; checker `scripts/python/surface-interface-check.py`; command-side marker in `templates/commands/*.md` frontmatter; batch partition B0…B4; humanize `session-summary` mode with the runtime owner-pointer moved to `references/run-mode.md`; §1.5 provenance signal = the distribution-layer path. The plan set lives under `.specify/specs/113-surface-interface-classification/`.
- **No persistent IDs coined**: the three clarify rulings live in `requirements.md` § Clarifications; no D-/OI-/REC- identifiers were introduced, so `register.md` needs no new row.

## Future Evolution Suggestions

- After rollout, consider extending the classification axis to agent definitions and tool records only if a real user need appears (explicitly out of scope now).
- Consider deriving client-project drift detection from the existing projection/sync check rather than introducing a second registry.
- Consider a negative fixture set for no-arg human-facing surfaces so the "bare usage matrix" anti-pattern has a reusable red sample.

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/113-surface-interface-classification.md`
- Requirements: `.specify/specs/113-surface-interface-classification/requirements.md`
- Plan: `.specify/specs/113-surface-interface-classification/plan.md`
- Tasks: `.specify/specs/113-surface-interface-classification/tasks.md`
- Research: `.specify/specs/113-surface-interface-classification/research.md`
- Data model: `.specify/specs/113-surface-interface-classification/data-model.md`
- Contracts: `.specify/specs/113-surface-interface-classification/contracts/`
- Quickstart: `.specify/specs/113-surface-interface-classification/quickstart.md`
- Feature reference: `.specify/specs/113-surface-interface-classification/feature-ref.md`
- Quality Checklist: `.specify/specs/113-surface-interface-classification/checklists/requirements.md`
- Quality Checklist (checklist stage): `.specify/specs/113-surface-interface-classification/checklists/surface-interface-2026-11-28.md`

## Related Specifications/Requirements

- `.specify/specs/113-surface-interface-classification/requirements.md`（本 Feature 首个规格，umbrella 权威）
  Quality Checklist: `.specify/specs/113-surface-interface-classification/checklists/requirements.md`
- 承接关系（只引用不改写）:
  - `.specify/features/069-execution-expression-sdd.md` —— `flow_class`（执行/表达）分类轴与确定性检查器的既有先例；本 Feature 的面向轴与其正交，不合并。
  - `.specify/features/089-script-interface-contract.md` —— `classification` 标记载体与脚本接口契约的 owner；本 Feature 复用标记并把 §1.5 的旧来源读法迁移出去。
  - `.specify/features/062-humanize-command.md` 与 `.specify/specs/080-humanize-run-output/requirements.md` —— humanize 人读报告是第一个改造实例；本 Feature 扩展为全表面原则。
  - `.specify/features/051-user-facing-comprehension.md` —— 读者可理解性纪律；本 Feature 只引用其读者基准，不复制。
  - `.specify/features/083-mechanism-policy-separation.md` —— 元技能治理的机制/策略分离先例；本 Feature 的分类检查器沿用该形态。

## Status Tracking

- **Draft**: 2026-11-28 — requirements + clarify complete; index row and this detail file landed (clarify does not advance the lifecycle).
- **Planned**: 2026-11-28 achieved — `plan.md`, `research.md`, `data-model.md`, `contracts/` ×6, `quickstart.md` and `feature-ref.md` landed for the bound requirement; Constitution Check has 23 Pass rows with no Fail or Partial; pre-analyze `--stage plan` passes with 0 errors; tension validator accepts the N/A form; the same-author audit ran in two disjoint read-only scopes.
- **Planned (tasks checkpoint)**: 2026-11-28 — `tasks.md` landed with 49 dependency-ordered rows, 62 clauses claimed exactly once and zero open gate errors; status stays `Planned` because implementation (`/speckit.implement`) has not run.
- **Implemented**: `/speckit.implement` closes all task rows and records an SC status row per criterion under the four conjunctive conditions below.
- **Blocked**: `/speckit.implement` closes the tasks but at least one `final`-path criterion is not `pass`.
- **Ready for Review**: `/speckit.review` — deferred tasks resolved or waived, review evidence produced, no `blocking` entry in the current code-segment record, and no `final`-path criterion blocked/deferred/failed without a user waiver.
- **Sealed**: `/speckit.seal` — review concluded with zero unhandled P0 and all acceptance records complete (owner: `shared/workflow/acceptance-hardening.md` § Feature Status).
- **Completed** (legacy — closed for new work): retained for pre-`Sealed` records only; new work must reach `Sealed`.

### Canonical Status State Machine (single source of truth)

This is the authoritative transition table cited by `/speckit.feature`, `/speckit.plan`, `/speckit.tasks`, and `/speckit.implement`. Those commands MUST NOT paraphrase the rules — they MUST point at this section.

Owner of the schemas projected here: `shared/workflow/acceptance-hardening.md` § Feature Status / § Verification Vocabulary / § Gates. This block is a **declared carrier**: it physically holds the rules where whoever edits a feature detail needs them, it may not widen a value domain, and where it and the owner disagree the owner wins and this block is stale.

| From | To | Owner Command | Trigger / Definition of Done |
|------|----|---------------|------------------------------|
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