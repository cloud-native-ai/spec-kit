# Feature Detail: Driver Gate Batch（驱动门批）

**Feature ID**: 119
**Name**: Driver Gate Batch（驱动门批）
**Description**: 把五条具名评审建议收敛为 sdd-loop-driver 的门级义务：plan/tasks 的 `clause-form` advisory、TDD 切段规则、验证器派发墙钟/无进展判死（不杀进程）、预算授权序列与检查点复发计数；稳定优先的加法读数与加法记录。
**Status**: Ready for Review
**Created**: 2026-11-30
**Last Updated**: 2026-12-07

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 119（Driver Gate Batch（驱动门批））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 119（Driver Gate Batch（驱动门批））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the clarify stage (Mode A, 2026-11-30) on line `119-driver-gate-batch`. It batches five driver-level gate obligations named-deferred in Feature 114's introspection coverage table (`039 REC-068-01/03`, `050 REC-080-04`, `054 REC-084-14`, `056 REC-086-C1`) after their deferral reasons were lifted or re-adjudicated: gate ① starts advisory with named escalation conditions; gates ①③④⑤ add readings and records; gate ② is a document-only change.

Scope: the loop driver's references (`stage-prompts.md`, `dispatch-recipes.md`, `checkpoint-protocol.md`, `efficiency-model.md`), the pre-analyze gate (`pre-analyze-check.py` + `shared/declarations/facts/driver-gate-roster.yaml`), the budget audit (`audit-test-budget.py`), and the checkpoint/observation protocol. Ownership stays with existing surfaces for the TDD order (constitution §IV and the implement skill), the fallback literal (analyze/review references), the budget record (stage prompts), and promotion/parking (`register.md`, `.specify/todo/`); the driver cites and reads them, never restates them.

Stability posture: no change to the stage sequence, sentinel literals, watcher verdicts/exit codes, retry/stall handling, decomposition or fast-lane semantics, the test-budget slot value set, or existing check severities. No automatic kill. `loop-state.py` stays read-only.

## Latest Review

- 2026-12-07 — `/speckit.review` round 2 over `cc909e99c..be7a4177c`: process segment pass (0 P0 / 10 P1 / 8 P2);
  artifact segment pass (10/10 expected members, 0 P0 — round 1's A1 P0 on the red-first record's timing and
  provenance claims is repaired and was re-verified by an independent fresh-context validator; 2 P1 and 5 P2
  remain open, including round 1's A6 second half); implementation segment pass (I1 repaired by a net-zero
  revert, I2 repaired by labelling, regression clean over 314 selected files / 5809 passed + 118 failed with
  zero new failed names against the frozen 226-name baseline, smoke exit 0 `26 passed`); code segment
  `not-evaluated` (0 blocking, 3 important each answered, 8 suggestion, 1 praise; receipt 92 changed / 10 judged /
  82 skipped / 0 gap; gate `allow`); Acceptance Reality Check agree (pass 2 · blocked 0 · deferred 0 · partial 0 ·
  fail 0 · unknown 0 · total 2). Transition conditions (a)–(d) all satisfied; **Implemented → Ready for Review**
  applied. Round 1's record is archived at `.specify/specs/119-driver-gate-batch/review-20261207T112058Z.md`.

## Key Changes

1. **Gate ① — plan/tasks `clause-form` advisory**: `pre-analyze-check.py` reads each `contracts/` file's form through `clause_extract.form_of()`; `md-none` or zero extractable clauses yields a finding naming the path, form and clause count; a file read as `md-none` with zero extractable clauses that carries a legacy `[A-Z]{2,4}-\d{2}` non-`C-` namespace clause marker is named a namespace read gap (the gate-side prefix scan is only a gap probe, never "no clause form"); check name and advisory severity are declared once in the gate roster; escalation conditions E1/E2 are recorded in the owner and never auto-applied.
2. **Gate ② — TDD segment rule**: `dispatch-recipes.md` § 阶段子代理预算与分段 gains a boundary rule between test-writing and implementation-plus-green, sizing each segment per task row × measured turns instead of raising stage-level constants; TDD order is referenced by pointer; stage-level constants and package-boundary owners stay unchanged; a structural contract test pins the rule and mirror parity.
3. **Gate ③ — verifier dispatch death detection**: `stage-prompts.md` § Independent Verification gains two additive readings — a per-dispatch wall-clock ceiling (10–15 minutes; exact value declared once in the owner) and "N consecutive verifier events without a verdict" (N declared once in the owner). Either trigger marks the dispatch dead and stalls the line through the existing U5 path; no kill/terminate signal is sent; the result falls back to direct re-read citing the base literal `validated: direct re-read` (the owner parentheticals cover only `subagent unavailable`), with the cause `wall-clock`/`no-progress` recorded in the driver's own dispatch row `cause` field; fallback rate is recomputable from stage records, `not_evaluated` when the denominator is zero.
4. **Gate ④ — budget authorization sequence**: the test-budget record carries append-only `authorizations` entries (strictly increasing seq; date, scope, slot set, source); the audit judges by the latest entry; the legacy single value is read as one implicit authorization with the legacy verdict unchanged; malformed members are named; no new store and no `loop-state.py` change.
5. **Gate ⑤ — checkpoint recurrence counter**: `checkpoint-protocol.md` defines the observation entry shape with a required `recurrence:` integer (≥1) and an identity rule; recurrence ≥2 requires a `promoted` or `parked` disposition recorded on the entry via existing stores; legacy checkpoints read as recurrence=1 without rewriting history; the protocol's five-section structure and rollback semantics stay unchanged.

## Implementation Notes

- Each of the five gates carries at least one automated test/evidence line (FR-022); every test runs through `scripts/bash/run-tests.sh` and is compared at name level against a frozen baseline.
- Containment referent: commit `1d6a6a8e9` plus the frozen name-level baseline; the allowed-diff set is derived mechanically from the edited owner surfaces, and named guard suites are byte-identical outside that set (FR-021 / SC-008).
- Gate ① remains advisory in this feature; promotion to blocking happens only through a named follow-up change once E1 `recurrence-two-lines` or E2 `downstream-anomaly-attribution` fires. E1 counts SDD lines, not emissions or stage occurrences.
- Gate ③ consumes only the verifier child-dispatch's own verdict event stream; it does not feed the watcher and does not change the watcher's "progress does not participate in the verdict" invariant, the stage deadline, or the retry cap.
- Gate ④'s writer is the existing budget-record write surface (stage prompts); audit violations are audit failures (exit 1) naming the offending member; no advisory tier, `--strict` channel or `--json-out` schema change is introduced.
- Gate ⑤ reuses `register.md` and `.specify/todo/`; no second ledger, scheduler or storage is added.
- Plan-stage design fixes: the roster gains `clause-form` in its closed check set plus a severity/strict-exemption policy read by the blocking predicate (`efficiency-model.md` § 6.4 gains a pointer-shaped exemption, § 6.6 owns E1/E2); verifier-dispatch readings land as `row_type: verifier-dispatch` rows in the stage's `test-evidence/<stage>.jsonl` (implement included; the audit's E3 member set unchanged); budget authorizations land as `kind: authorizations` lines inside the existing test-budget fence with the legacy field read as one implicit, non-restrictive grant; containment is pinned by a drift test against `1d6a6a8e9`, new tests live in new files, and `tests/unit/test_pre_analyze_check.py` is the single non-guard test edit.

## Future Evolution Suggestions

- When E1 or E2 fires, land one named follow-up change that promotes the `clause-form` advisory to blocking; do not auto-upgrade.
- After several lines of recurrence counting, consider a deterministic checker for unresolved recurrence ≥2 if evidence shows the protocol-only rule gets skipped.
- If the owner-declared verifier wall-clock value proves too tight or too loose across lines, revisit that single declaration rather than tuning per-stage constants.

## Related Files

- `.specify/specs/119-driver-gate-batch/requirements.md` — this feature's spec
- `.specify/specs/119-driver-gate-batch/checklists/requirements.md` — requirements quality checklist
- `.specify/specs/119-driver-gate-batch/checklists/driver-gates.md` — driver-gate requirements-quality checklist
- `skills/external/sdd-loop-driver/references/{stage-prompts,dispatch-recipes,checkpoint-protocol,efficiency-model}.md` — driver reference surfaces
- `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`, `skills/external/sdd-loop-driver/scripts/audit-test-budget.py` — gate engines
- `shared/declarations/facts/driver-gate-roster.yaml` — closed check-name owner
- `scripts/python/clause_extract.py` — the single clause-form implementation
- `.specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md` § Deferred — provenance of the five recommendations

## Status Tracking

- **2026-11-30 — clarify (Mode A)**: Feature 119 created as Draft; `Related Feature` bound; eleven self-adjudicated clarifications recorded; validator and pre-analyze readings saved under `test-evidence/`.
- **2026-11-30 — plan**: `plan.md` + six contract files (58 clauses, C-101…C-608), `data-model.md` (5 entities + 10 invariants), `quickstart.md` (10 scenarios), `feature-ref.md` (22 FR + 8 SC); Constitution Check 24/24 Pass after a delegated same-author re-check (downgrade rate 4/24, all resolved); two decision tensions recorded (T-001 advisory-vs-blocking, T-002 stop-line-vs-kill); containment referent `1d6a6a8e9`; feature advanced `Draft → Planned`.
- **2026-11-30 — tasks**: `tasks.md` — 36 tasks across 7 phases (Setup 3 · US1 8 · US2 5 · US3 4 · US4 6 · US5 5 · Polish 5), one green row per contract and 58/58 clauses claimed exactly once; `validate-tasks.py` PASS 0 error / 0 warning; pre-analyze `--stage tasks` decision `pass` 0 errors (advisories only: not-yet-created paths + the spec's own WG-09 citations); decomposition `proceed` (22 FR / 36 tasks, ceilings 120/160); status maintained `Planned` (tasks phase does not advance it); Feature list reviewed — no new or invalidated Feature discovered.
- **2026-12-07 — implement**: 36/36 tasks closed; gates ①–⑤: `clause-form` advisory (pre-analyze-check.py + roster), TDD segment rule (dispatch-recipes.md), verifier-dispatch death readings (stage-prompts.md), budget authorization sequence (audit-test-budget.py + stage prompts), checkpoint recurrence section (checkpoint-protocol.md); every story landed red-first tests, fixtures, mirror regeneration and a green evidence row (`test-evidence/implement-us1…us5.txt`); combined gate reading 180 tests with zero NEW failed names vs the frozen baseline; containment per `1d6a6a8e9` green and independently reproduced by two fresh-context read-only reviewers (`test-evidence/containment-review.txt`); closure verdict `accept` (final_path 2/2 pass); Feature 119 `Planned → Implemented`.

## Related Specifications/Requirements

- `.specify/specs/119-driver-gate-batch/requirements.md`
- `.specify/specs/119-driver-gate-batch/checklists/requirements.md`
- Provenance: `.specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md` § Deferred (named deferral of the five recommendations; Feature 114's own scope is unchanged)

## Status Criteria

- **Draft → Planned**: `plan.md`, `data-model.md`, `contracts/` and `quickstart.md` exist for this requirement, and the Constitution Check has no unjustified Fail rows (owner: `/speckit.plan`).
- **Planned → Implemented**: the four conjunctive conditions of `shared/workflow/acceptance-hardening.md` § Feature Status, as carried by `templates/feature-details-template.md` § Canonical Status State Machine (closure checker `accept`, verification evidence, both carriers consistent, review gate allow) — owner: `/speckit.implement`.
- **Implemented → Ready for Review**: review's four conjunctive conditions (review evidence, no `blocking` code entry, no `final`-path criterion in blocked/deferred/fail without a user waiver, deferred tasks resolved) — owner: `/speckit.review`.
- **Stable gate for this feature**: zero changes to the stage sequence, sentinel literals, watcher verdicts/exit codes, retry/stall handling, decomposition/fast-lane semantics, test-budget slot value set or existing check severities; no automatic kill; `loop-state.py` remains read-only (verified by contract tests and review).
