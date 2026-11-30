# Feature Detail: Closure Hard Gate（闭合硬门）

**Feature ID**: 115
**Name**: Closure Hard Gate（闭合硬门）
**Description**: implement 收尾的记录式硬门：写入 `Implemented` / 发出 `IMPLEMENT-DONE` 之前，必须对将被闭合的确切树运行 `closure-acceptance-check` 并把完整载荷写入阶段证据固定文件 `closure-verdict.json`，`block` 禁止翻转与完成信号；驱动 U4 以「记录载荷 + 收尾提交上独立复跑」两个读数校验同一棵树；义务定义只在 `shared/workflow/acceptance-hardening.md` § Feature Status 出现一次，判定引擎 / 哨兵 / 退出码 / 状态机零变更。
**Status**: Planned
**Created**: 2026-11-30
**Last Updated**: 2026-11-30

## Overview

Registered as a standalone Feature at the clarify checkpoint (2026-11-30, Mode A on line `115-closure-hard-gate`). The triggering evidence is REC-114-01 (P0 in the Feature 114 review; findings F1/A1/A3/I2) and its earlier occurrence REC-113-01: the implement stage reported "closure checker accept" and both carriers flipped `Planned → Implemented`, while a deterministic re-run on the same tree returned `block` — the judgement had never run and left no record, and the wrong reading then entered the review dispatch payload as "known evidence".

Scope: one record-based hard gate at implement close-out. Before the flip and the completion signal, the exact tree being closed MUST be measured by `closure-acceptance-check` with its full payload persisted to the stage evidence directory (`--json-out`); a `block` verdict forbids both the flip and the completion signal. The driver's U4 verification gains two independent readings — the persisted payload and an independent re-run on the implement close-out commit. The obligation is defined once in `shared/workflow/acceptance-hardening.md` § Feature Status; the driver reference carries the U4 reading procedure plus a pointer, and the implement command surface reaches the owner by pointer only.

Stability posture: only readings and evidence obligations are added. No change to the stage sequence, the sentinel literal `IMPLEMENT-DONE`, the judgement engine's exit codes / verdict / reason set, the four `Planned → Implemented` conditions, the `Blocked` transitions, the watcher, review's Acceptance Reality Check or the seal judgement; no new store, registry, ledger or dispatch mechanism — the only new artifact is the payload file inside the existing stage evidence directory.

## Latest Review

- **2026-11-30 — tasks**: `tasks.md` landed — 24 tasks / 6 phases (Setup 4, Foundational 2, US1 4, US2 3, US3 5, Polish 6); **Tests Mode ON** (Constitution Principle IV + FR-005); **MVP = US1 + US2** (both P1 — a recorded gate without its independent reading is half a mechanism); 20/20 clauses claimed exactly once (`[green:]` partition; coverage accountant pre-check: claimed 20, FR 6/6, uncovered-beyond-baseline 0); red-first guard module + red leg are Foundational before any source edit; the containment guard reads both `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` from `verification.md`; the stage-accounting class is implemented as the 104 declaration-driven class (wrap-up `.specify/exec-quant/records/` exempt — surfaced anomaly disclosed in the tasks file and the stage receipt). Validator: 0 error / 2 adjudicated WARN (`green-cross-phase` C-206→C-203 and C-203→C-202 — contract ordinals group by topic, not delivery time; true green points kept). `pre-analyze-check.py --stage tasks`: `decision=pass`, errors=0, 34 expected missing-path advisories. Status stays `Planned`; lifecycle advance belongs to implement.
- **2026-11-30 — plan**: plan set landed — `plan.md` + `research.md` (22 measurements / 8 design decisions) + `data-model.md` (7 entities / 12 invariants) + 2 contracts (`C-101…C-112`, `C-201…C-208`) + `quickstart.md` (6 scenarios + teardown) + `feature-ref.md`. Placements decided: owner subsection `### The record-based hard gate at implement close-out` inside § Feature Status (after the four `Blocked` transitions); driver `**阶段增补读数（115）**` after the 114 paragraph; pointer surfaces = `templates/commands/implement.md` + `skills/internal/implement-feature/SKILL.md` (one line each); guard module `tests/contract/test_closure_hard_gate.py`; containment guard follows the 104 declared-fan-out precedent with `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` recorded in `verification.md`. Falsified premise disclosed: RS-001's "existing contract tests pass (measured)" does not hold on this host — the plan-stage closure-surface reading is 16 pre-existing failed names / 138 passed, classified (7 stale audit-fixture registry paths + 9 host-dependent loop-state start-token fixtures); disposition `fallback` = SC-003's frozen-baseline name-level criterion, to be re-disclosed in `verification.md`. Status Draft → Planned.
- **2026-11-30 — clarify (Mode A, self-adjudicated)**: Feature bound as a new standalone ID 115 (this detail file + index row `Draft`; `Draft → Planned` belongs to `/speckit.plan`). Two rulings recorded in `requirements.md` § Clarifications › Session 2026-11-30 (clarify): (1) bind-vs-create — candidates 114 (Ready for Review; driver-only scope, explicitly does not modify the acceptance-hardening owner page, no sibling-spec precedent), 081 and 007 (Completed legacy — closed for new work) do not fit the cross-surface write set (owner page + driver § Independent Verification + implement pointer); create follows the 109/113 standalone precedent. (2) The payload-record obligation binds the driver-dispatched implement close-out — the manual implement path keeps the existing command-side "run the checker before the status write" obligation, and U4 readings exist only on the driver path. Checks: `validate-requirements.py` → `status: ok` (0 error / 0 warning; 175 lines / 11 definition rows / 4 shared strings; doc-order pass); `pre-analyze-check.py --stage requirements` → `decision=pass` (errors=0 / advisories=0; fr=6 sc=5). Evidence: `.specify/specs/115-closure-hard-gate/test-evidence/clarify-validator.txt`, `clarify-pre-analyze.txt`.

## Key Changes

Planned delivery (decided at `/speckit.plan`: see `.specify/specs/115-closure-hard-gate/plan.md` § Project Structure and `feature-ref.md`; clause IDs `C-101…C-112`/`C-201…C-208`, test module `tests/contract/test_closure_hard_gate.py`):

1. `shared/workflow/acceptance-hardening.md` § Feature Status gains the record-based hard gate reading: run the judgement engine on the exact tree being closed before the flip and the completion signal, persist the full payload via `--json-out`, a `block` verdict forbids both, and exit code 2 is an input defect that is never `accept`; the four conditions and four `Blocked` transitions stay unchanged (FR-001, FR-002).
2. `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification gains the implement U4 additive readings: read the persisted payload, re-run the same engine on the implement close-out commit (reproducing the recorded waiver set), and fail the stage when either reading is missing, `block`, or verdict-inconsistent (FR-003).
3. The payload lands at the fixed path `EVIDENCE_DIR/closure-verdict.json` (`EVIDENCE_DIR` is already defined by the driver skeleton as `<spec-dir>/test-evidence`) in the engine's own `--json-out` payload shape; field semantics stay owned by the engine and § Closure Verdict (FR-001; STR-004).
4. Existing closure-consuming command/skill surfaces reach the owner by a one-line pointer only — no restated condition table, reason set, threshold or exit-code values (FR-004).
5. Contract tests guard the owner-page hard-gate clauses, the U4 additive reading, the fixed payload name, and the stability boundary (byte-identical engine script and sentinel declaration; unchanged four conditions / four transitions; unchanged Acceptance Reality Check) — red first, run through `scripts/bash/run-tests.sh` (FR-005).
6. Zero-change boundary: no edits to the judgement engine script, sentinel literals/declaration, exit codes / verdict / reason set, stage sequence, watcher, Acceptance Reality Check or seal judgement; no new store, registry, ledger or dispatch mechanism (FR-006).

## Implementation Notes

- **Two readings never substitute** (A-02): the execution-side record makes "no run, no closure" decidable; the U4 re-run on the close-out commit makes "the record must match the exact tree" decidable. Claimed text without a payload is not a reading (US1 scenario 3).
- **Exact tree** (A-07): execution-side = the candidate close-out tree with all implement products final and both status carriers still `Planned`; U4-side = the tree represented by the implement close-out commit.
- **Waiver reproduction** (A-04): a non-empty `waived` set recorded in the payload MUST be reproduced on the U4 re-run; otherwise the two readings are incomparable and the stage is incomplete.
- **`claimed_status` difference is expected**: the execution-side reading runs before the flip (`Planned`) and U4's runs on the close-out commit (`Implemented`); comparison is on `verdict` only.
- **Manual path reading (clarify ruling 2)**: a non-driver manual implement keeps the existing command-side obligation (run the checker before writing the status); the hard gate's payload record and the U4 double reading are driver-path obligations. SC-001's "signal **or** flip" covers partial driver close-outs (flipped without the sentinel, or sentinel without the flip), not a second manual-path obligation.
- **Reverse cross-reference (disclosed deviation, 113 precedent)**: this dispatch limits commits to this feature's artifacts, so the neighbouring-Feature cross-references are recorded here instead of editing other detail files — REC-114-01's source is `.specify/features/114-driver-stability-hardening.md` (Ready for Review) and REC-113-01's is `.specify/features/113-surface-interface-classification.md` (Ready for Review); the closure owner page belongs to `.specify/features/081-acceptance-hardening.md` (Completed legacy) and the implement surface to `.specify/features/007-implement-command.md` (Completed legacy). Same deviation shape as Feature 113's clarified precedent.
- **No new persistent IDs coined in this stage**: the two rulings live in `requirements.md` § Clarifications; design IDs (contract clauses, tasks) belong to `/speckit.plan` / `/speckit.tasks`. REC-113-01 and REC-114-01 are already registered in `.specify/register.md`.
- **Deferred to plan**: exact section placement inside the two owner/reference documents, contract clause numbering, the drift-guard enumeration form, test file names, and the exact pointer surface file set (SC-005 records "具体文件由 plan 声明").

## Future Evolution Suggestions

- After the gate has run for several features, compare the execution-side reading with U4's re-run verdict; if they never diverge, consider whether one reading can be folded into the other in a later feature — not before evidence.
- Consider whether the payload could also serve the review stage's Acceptance Reality Check as a recorded input; that would be a review-side evolution, explicitly out of scope now (A-06).

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/115-closure-hard-gate.md`
- Requirements: `.specify/specs/115-closure-hard-gate/requirements.md`
- Plan set: `.specify/specs/115-closure-hard-gate/plan.md` (with `research.md`, `data-model.md`, `contracts/` ×2, `quickstart.md`, `feature-ref.md`)
- Plan-stage evidence: `.specify/specs/115-closure-hard-gate/test-evidence/plan-*.txt`
- Quality Checklist: `.specify/specs/115-closure-hard-gate/checklists/requirements.md`
- Owner page (to be edited by implement): `shared/workflow/acceptance-hardening.md` § Feature Status
- Driver reference (to be edited): `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification
- Judgement engine (unchanged): `.specify/scripts/python/closure-acceptance-check.py`

## Status Tracking

- **Draft**: 2026-11-30 — requirements + clarify complete; index row and this detail file landed (clarify does not advance the lifecycle).
- **Planned**: `/speckit.plan` — plan set exists for the bound requirement and the Constitution Check has no unjustified Fail rows. (Landed 2026-11-30: plan + research + data-model + 2 contracts + quickstart + feature-ref; gates pass.)
- **Implemented**: `/speckit.implement` — the four conjunctive conditions below all hold.
- **Blocked**: `/speckit.implement` — tasks closed but at least one `final`-path criterion is not `pass`.
- **Ready for Review**: `/speckit.review` — its four conjunctive conditions hold (owner: `.specify/templates/feature-details-template.md` § Canonical Status State Machine).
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

## Related Specifications/Requirements

- `.specify/specs/115-closure-hard-gate/requirements.md`（本 Feature 的首个规格，umbrella 权威）
  Quality Checklist: `.specify/specs/115-closure-hard-gate/checklists/requirements.md`
- 承接关系（只引用不改写）:
  - `.specify/features/114-driver-stability-hardening.md` —— REC-114-01（本特性的来源；该 Feature 为 Ready for Review，其声明仅覆盖驱动稳定性参考面，明示不以 `acceptance-hardening.md` 为写面）。
  - `.specify/features/113-surface-interface-classification.md` —— REC-113-01（同一硬门的首次记录）。
  - `.specify/features/081-acceptance-hardening.md` —— 闭包判定 schema / owner 页 `shared/workflow/acceptance-hardening.md` 的既有交付（Completed legacy；本特性只增加读数与证据义务，不改其判定语义）。
  - `.specify/features/007-implement-command.md` —— implement 命令面（Completed legacy；本特性只加指针）。