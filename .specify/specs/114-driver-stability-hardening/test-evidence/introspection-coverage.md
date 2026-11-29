# Introspection coverage — ai-harness driver-targeted recommendations (2026-11-29)

Scope: every `REC-*` / P1 row in ai-harness `.ah/specs/*/review.md` that names the sdd-loop-driver
or a driver-owned surface. Disposition is one of **landed-114** / **already-present** /
**deferred** (with owner or stable-first reason). This record makes the comparison auditable; the
eight landed points are specified in `requirements.md` § Overview and implemented under commit
`b69a5d4e2`.

## Landed in Feature 114

| Source | Recommendation | Driver clause |
|--------|----------------|---------------|
| 099 §5.2 REC-A1 + I1 | post-merge `--names-out` comparison in the integration tree before the flip | C-101 / C-102 |
| 099 §5.2 REC-A2 | merge backups under the ignored runtime root; disposal path | C-108 |
| 089 §5.3 F2 | recorded review base carried from the implement record | C-105 |
| 089 §5.3 F3 | fail closed on ambiguous spec resolution (U1) | C-103 |
| 089 F1 + 090 REC-W2 | story/task-grouped commits, mixed commits disclosed | C-106 |
| 090 REC-W1 | capture failure names/logs at implement entry (driver reading) + premise drift | C-107 (drift), existing baseline slot |
| 113 review P0 F1 | implement U4 reads both status carriers (Planned → Implemented) | C-104 |
| 113 run observations | runner envelope `run=`; host-timeout watch fallback | C-201…C-206, C-112 |

## Already present (verified in source)

| Source | Recommendation | Evidence |
|--------|----------------|----------|
| 036 REC-W1 | reconcile with the External Dispatch Visibility Contract | `dispatch-recipes.md:136` (stream-json visibility; buffered ban) |
| 039 REC-068-02 | stage-aware test-budget audit denominator | `scripts/audit-test-budget.py --stage-check {implement,closure}` |
| 039 REC-068-11 | wrap-up engine-step ownership for unattended lines | `references/stage-prompts.md` § Independent Verification item 4 (WRAPUP-DEFERRED discipline) |
| 091 status/commit P1 rows | status flip and grouped-commit gates | covered by C-104/C-106 readings (owners unchanged: acceptance-hardening, artifact-commit-step) |
| "Mechanical stage-artifact gate" | plan/checklist artifact gates | `pre-analyze-check.py --stage plan|tasks`; U4 artifact checks |
| "One line, one spine" | line registry + state awareness | `scripts/line-registry.py`, `references/state-awareness.md` |

## Deferred (named owner or stable-first reason)

| Source | Recommendation | Reason |
|--------|----------------|--------|
| 090 REC-T1 / 099 REC-T1 | expected artifact set settled at plan time | plan/tasks template owners; not a driver-owned surface; follow-up feature (traceability already exists in Feature 113's review checker) |
| 100 REC-T1 | fact-impact sweep for plan/tasks (pin inventory) | plan/tasks template owners; the analyze gate caught the equivalent class in 113; follow-up |
| 100 REC-W1 | declared-branch traceability at the implement gate | implement skill owner; adding it in the driver would duplicate the command's Completion Gate |
| 039 REC-068-01 | clause-form check at the plan gate | `pre-analyze` already surfaces external-clause advisories; promoting to an error is a behavior change with recurrence evidence still thin — stable-first deferral |
| 039 REC-068-03 | TDD segment sizing at the test/implementation boundary | package sizing (~10 tasks) already bounds the stage; the TDD order is the implement command's obligation |
| 050 REC-080-04 | wall-clock/no-progress kill in verifier dispatch | the watcher deliberately never kills; C-112 adds the host fallback reading; kill semantics are destructive and stay with U5's explicit decision |
| 054 REC-084-14 | budget slot as a sequence | efficiency-model owner; needs a recurrence reading before changing slot semantics |
| 056 REC-086-C1 | recurrence counter on checkpoint observations | small follow-up on the checkpoint protocol; no observed recurrence in the 113/114 lines |

## Stability boundary applied to all dispositions

No deferred item was silently dropped: each names its owner or the evidence still missing. No landed
item changes the stage sequence, sentinel literals, watcher verdicts/exit codes, retry/stall handling,
decomposition, fast lanes or test-budget slots — verified by C-111 and `test_driver_contract_diff_zero`.

## Engine parity spot-checks (2026-11-29)

- ai-harness 090 F5 (inapplicable recovery options accepted): **not applicable here** — `loop-state.py --action recover --window 5` is rejected as an unrecognized option (exit 2); the option surface is already strict.
- ai-harness 090 F7 / REC-D1 (watchbeat write-ownership drift): our `state-awareness.md` declares watch-model as the sole verdict owner and consumes `watchbeat-*` markers; no second write rule exists in the driver references (verified by the ownership header and the four-piece envelope paragraph).
- ai-harness 089 F6 (per-state rule coverage in the lifecycle contract test): the corresponding tests live with our `loop-state` contract suite; the nine loop-state failures observed in the affected selection are frozen-baseline names (Feature 107 list), not coverage regressions from this feature.
