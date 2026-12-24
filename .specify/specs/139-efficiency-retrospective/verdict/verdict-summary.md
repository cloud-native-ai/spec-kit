# Verdict Summary — Efficiency Retrospective（2026-12-24）

**Feature**: 139-efficiency-retrospective
**Segment**: B（判决与分流记录）
**Date**: 2026-12-24
**Input**: A-segment mechanism records only — `.specify/specs/139-efficiency-retrospective/retrospective/records/`（record_count=74；in_scope_specs=26；keys_sha256=`89da76c87a74fecae8d7ce5ea42d59590f09afed9489fb7c401697d5995ff027`）
**Routing record**: `verdict/routing.json`（mechanical recomputation evidence: `test-evidence/routing-recompute.txt`）
**Rule owner**: `../requirements.md` § 分类取值与谓词 / § 判定细则（by pointer; no second closed set）

This dated summary consumes only the A-segment mechanism records. Every aggregate below is recomputable from the 74 records; no judgment outside the records is introduced. C-segment deliverables reference this B record for carried A pointers, summaries and evidence-gap data (A → B → C gate order).

## 1. Verdict distribution

| verdict | count | share |
|---------|-------|-------|
| `effective` | 44 | 59.5% |
| `partially_effective` | 5 | 6.8% |
| `not_effective` | 1 | 1.4% |
| `not_evaluated` | 24 | 32.4% |
| **total** | **74** | **100.0%** |

## 2. Mismatch summary

| mismatch_kind | count |
|---------------|-------|
| `unwired` | 1 |
| `wired-not-activated` | 0 |
| `paper-only` | 24 |
| `activated-no-effect` | 5 |
| `none` | 44 |
| **total** | **74** |

- Non-`none` mismatch records: 30; paired `claim_pointer` + `counter_pointer` present: 30; missing paired pointers: 0.
- `landed` status distribution（carried）: landed=68, partial=6, not-landed=0.
- `runtime_evidence` status distribution（carried）: pointer=50, gap=24, not-applicable=0.

## 3. Repairability summary

| repairability | count |
|---------------|-------|
| `repairable` | 5 |
| `non_repairable` | 1 |
| `not_applicable` | 68 |
| **total** | **74** |

- `repair_reason` distribution（non_repairable only）: `structural-redesign`=1.
- Failure records（`not_effective` + `partially_effective`）: 6; with complete legal repairability: 6 / 6.

## 4. Routing result

| field | value |
|-------|-------|
| `disposition` | `repair-then-re-examine` |
| `branch_order` | `repair` → `re-examine` |
| `branches.repair.status` | `triggered` |
| `branches.re-examine.status` | `triggered` |
| `F` | 6 |
| `F_rep` | 5 |
| `F_non` | 1 |
| `F_not_evaluated` | 24 |
| `gap_count` | 24 |
| `input.record_count` | 74 |
| `input.keys_sha256` | `89da76c87a74fecae8d7ce5ea42d59590f09afed9489fb7c401697d5995ff027` |
| `input.in_scope_specs` | 26 |

- `F`（6）: `059-exec-quant-recording#M-01`, `061-subagent-cli-config#M-01`, `061-subagent-cli-config#M-02`, `064-subagent-concurrency#M-01`, `065a-state-awareness#M-01`, `093-concurrency-by-default#M-03`
- `F_rep`（5）: `059-exec-quant-recording#M-01`, `061-subagent-cli-config#M-01`, `061-subagent-cli-config#M-02`, `064-subagent-concurrency#M-01`, `065a-state-awareness#M-01`
- `F_non`（1）: `093-concurrency-by-default#M-03`
- `F_not_evaluated`（24）: key set equals the § 5 gap table below.
- Precondition: routing was refused while any record had an incomplete/illegal verdict or repairability; observed 0 incomplete / 0 illegal / 0 pairing or repairability violations (`test-evidence/routing-recompute.txt`).

## 5. Evidence gap disclosure

- Gap list owner: `.specify/specs/139-efficiency-retrospective/retrospective/evidence-gaps.json`（schema `efficiency-retrospective.evidence-gaps/v1`; as_of `2026-12-24`; gaps `24`）
- **gap_count=24**; gap_reason distribution: `no-record`=23, `store-unreachable`=0, `record-incomplete`=0, `not-recomputable`=1.
- The 24 `not_evaluated` records are NOT in `F`; they MUST NOT be read as "all effective" — they span 17 in-scope specs and are disclosed here with their gap three-piece.

| key | gap_reason | gap_location | unblock |
|-----|------------|--------------|---------|
| `035-token-efficiency#M-01` | `no-record` | .specify/exec-quant/records; .specify/session | capture token/context consumption pre/post for a run that moves fixed-rule judgements to deterministic programs |
| `035-token-efficiency#M-02` | `no-record` | .specify/exec-quant/records; .specify/feedback | record context-injection volume per run before/after Summary-First so the claim can be compared |
| `044-reduce-confirmation-flows#M-01` | `no-record` | .specify/specs/044-reduce-confirmation-flows/test-evidence; .specify/feedback | run and record scan-confirmation-gates.py before/after readings and a blocking-interruption count for team create/run/closeout |
| `044-reduce-confirmation-flows#M-02` | `no-record` | .specify/feedback; .specify/session | record a real create->run->closeout flow counting blocking confirmation interruptions and verifying zero |
| `058-sdd-loop-driver#M-05` | `no-record` | .specify/session; .specify/feedback | capture a local-topology dispatch showing brief-file-only handoff and context size |
| `064-subagent-concurrency#M-03` | `no-record` | .specify/feedback | record a dispatch/observation cycle with cli-profile:qodercli feedback and profile provenance update |
| `065-loop-interruption-recovery#M-01` | `no-record` | .specify/session; .specify/feedback | capture a real interrupted line snapshot with interruptions[] and recovery_action fields |
| `065-loop-interruption-recovery#M-02` | `no-record` | .specify/session; .specify/retention/closeout | record a real recovery decision (dry-run and apply) with salvage gate inputs and resulting spine state |
| `066-loop-state-awareness-a#M-01` | `no-record` | .specify/archive/specs/066-loop-state-awareness-a/test-evidence | no archived-slice runtime record exists; evaluate against the active slice 065a evidence or capture one |
| `067-loop-efficiency-hardening#M-02` | `no-record` | .specify/specs/067-loop-efficiency-hardening/test-evidence; .specify/session | persist dispatch-log entries with per-part outcome and turn/metric readings for a real staged run |
| `068-exec-quant-feedback-channel#M-02` | `no-record` | .specify/exec-quant/aggregated; .specify/session | invoke exec-quant aggregate on the multi-project aggregated store and record the summary output/coverage |
| `069-execution-expression-sdd#M-02` | `no-record` | .specify/specs/069-execution-expression-sdd/test-evidence | freeze comparable pre-feature baselines and measure gate calls, confirmations and wall clock on completed expression-class features |
| `069b-isomorphism-migration-metrics#M-01` | `no-record` | .specify/archive/specs/069b-isomorphism-migration-metrics | capture a runtime isomorphism judgement output and a migration/probe record for the archived slice |
| `069b-isomorphism-migration-metrics#M-02` | `not-recomputable` | .specify/archive/specs/069b-isomorphism-migration-metrics/notes/expression-baseline.md | provide a comparable gate-call counter and wall-clock endpoint record for expression features using existing channels |
| `070-subagent-task-teams#M-03` | `no-record` | .specify/specs/070-subagent-task-teams/test-evidence | run and record a decomposed vs serial stage wall-clock benchmark on the same host and topology |
| `075-sdd-loop-efficiency#M-01` | `no-record` | .specify/state (authorized read-only); .specify/session | record a real opted-in fast-lane run with full admission record and checklist=skipped marker to observe its effect |
| `075-sdd-loop-efficiency#M-04` | `no-record` | .specify/session; .specify/state (authorized read-only) | capture a real detached stage run with pid/status/log/heartbeat and --once reentry snapshot |
| `094-goal-team-parallel#M-02` | `no-record` | .specify/session; .specify/feedback | record a real threshold-crossed handoff run with contract file, team execution and verifiable write-back to spec side |
| `110-context-management#M-03` | `no-record` | .specify/session; .specify/exec-quant/records | capture a real manifest/composition run and its context/token consumption to evaluate the protocol's effect |
| `119-driver-gate-batch#M-04` | `no-record` | .specify/retention/closeout; .specify/session | record a real checkpoint sequence reaching recurrence>=2 and its promotion/parking disposition |
| `133-loop-state-recovery#M-02` | `no-record` | .specify/session; .specify/retention/closeout | record a real recovered line with dry-run/apply steps, spine mutation and idempotent rerun |
| `136-sdd-loop-efficiency#M-01` | `no-record` | .specify/specs/136-sdd-loop-efficiency/test-evidence; .specify/exec-quant/records | measure token/context spend on real dispatches with and without the stage-prompt discipline |
| `136-sdd-loop-efficiency#M-02` | `no-record` | .specify/session; main worktree stores | capture a real 80%/compaction handoff with spine_schema v1 keys and observe resumed execution |
| `136-sdd-loop-efficiency#M-04` | `no-record` | .specify/specs/136-sdd-loop-efficiency/test-evidence | record a real dispatch where two pure doc/evidence packages are merged and verifier count drops |

## 6. A-segment mechanism record pointers（all 74 records）

| key | record_pointer | source_spec | dimension | verdict | mismatch_kind | repairability |
|-----|----------------|-------------|-----------|---------|---------------|----------------|
| `035-token-efficiency#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/035-token-efficiency__M-01.json` | `035-token-efficiency` | D1 | `not_evaluated` | `paper-only` | `not_applicable` |
| `035-token-efficiency#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/035-token-efficiency__M-02.json` | `035-token-efficiency` | D1 | `not_evaluated` | `paper-only` | `not_applicable` |
| `035-token-efficiency#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/035-token-efficiency__M-03.json` | `035-token-efficiency` | D1 | `effective` | `none` | `not_applicable` |
| `044-reduce-confirmation-flows#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/044-reduce-confirmation-flows__M-01.json` | `044-reduce-confirmation-flows` | D5 | `not_evaluated` | `paper-only` | `not_applicable` |
| `044-reduce-confirmation-flows#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/044-reduce-confirmation-flows__M-02.json` | `044-reduce-confirmation-flows` | D5 | `not_evaluated` | `paper-only` | `not_applicable` |
| `044-reduce-confirmation-flows#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/044-reduce-confirmation-flows__M-03.json` | `044-reduce-confirmation-flows` | D5 | `effective` | `none` | `not_applicable` |
| `055-conflict-free-stores#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/055-conflict-free-stores__M-01.json` | `055-conflict-free-stores` | D8 | `effective` | `none` | `not_applicable` |
| `055-conflict-free-stores#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/055-conflict-free-stores__M-02.json` | `055-conflict-free-stores` | D8 | `effective` | `none` | `not_applicable` |
| `055-conflict-free-stores#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/055-conflict-free-stores__M-03.json` | `055-conflict-free-stores` | D8 | `effective` | `none` | `not_applicable` |
| `058-sdd-loop-driver#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/058-sdd-loop-driver__M-01.json` | `058-sdd-loop-driver` | D2,D6 | `effective` | `none` | `not_applicable` |
| `058-sdd-loop-driver#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/058-sdd-loop-driver__M-02.json` | `058-sdd-loop-driver` | D2 | `effective` | `none` | `not_applicable` |
| `058-sdd-loop-driver#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/058-sdd-loop-driver__M-03.json` | `058-sdd-loop-driver` | D6,D2 | `effective` | `none` | `not_applicable` |
| `058-sdd-loop-driver#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/058-sdd-loop-driver__M-04.json` | `058-sdd-loop-driver` | D3 | `effective` | `none` | `not_applicable` |
| `058-sdd-loop-driver#M-05` | `.specify/specs/139-efficiency-retrospective/retrospective/records/058-sdd-loop-driver__M-05.json` | `058-sdd-loop-driver` | D1 | `not_evaluated` | `paper-only` | `not_applicable` |
| `059-exec-quant-recording#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/059-exec-quant-recording__M-01.json` | `059-exec-quant-recording` | D7 | `partially_effective` | `activated-no-effect` | `repairable` |
| `059-exec-quant-recording#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/059-exec-quant-recording__M-02.json` | `059-exec-quant-recording` | D7 | `effective` | `none` | `not_applicable` |
| `061-subagent-cli-config#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/061-subagent-cli-config__M-01.json` | `061-subagent-cli-config` | D7 | `partially_effective` | `activated-no-effect` | `repairable` |
| `061-subagent-cli-config#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/061-subagent-cli-config__M-02.json` | `061-subagent-cli-config` | D7 | `not_effective` | `unwired` | `repairable` |
| `064-subagent-concurrency#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/064-subagent-concurrency__M-01.json` | `064-subagent-concurrency` | D3 | `partially_effective` | `activated-no-effect` | `repairable` |
| `064-subagent-concurrency#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/064-subagent-concurrency__M-02.json` | `064-subagent-concurrency` | D3 | `effective` | `none` | `not_applicable` |
| `064-subagent-concurrency#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/064-subagent-concurrency__M-03.json` | `064-subagent-concurrency` | D3 | `not_evaluated` | `paper-only` | `not_applicable` |
| `065-loop-interruption-recovery#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/065-loop-interruption-recovery__M-01.json` | `065-loop-interruption-recovery` | D6 | `not_evaluated` | `paper-only` | `not_applicable` |
| `065-loop-interruption-recovery#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/065-loop-interruption-recovery__M-02.json` | `065-loop-interruption-recovery` | D6 | `not_evaluated` | `paper-only` | `not_applicable` |
| `065a-state-awareness#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/065a-state-awareness__M-01.json` | `065a-state-awareness` | D6 | `partially_effective` | `activated-no-effect` | `repairable` |
| `066-loop-state-awareness-a#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/066-loop-state-awareness-a__M-01.json` | `066-loop-state-awareness-a` | D6 | `not_evaluated` | `paper-only` | `not_applicable` |
| `067-loop-efficiency-hardening#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/067-loop-efficiency-hardening__M-01.json` | `067-loop-efficiency-hardening` | D2,D3 | `effective` | `none` | `not_applicable` |
| `067-loop-efficiency-hardening#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/067-loop-efficiency-hardening__M-02.json` | `067-loop-efficiency-hardening` | D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `067-loop-efficiency-hardening#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/067-loop-efficiency-hardening__M-03.json` | `067-loop-efficiency-hardening` | D4 | `effective` | `none` | `not_applicable` |
| `067-loop-efficiency-hardening#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/067-loop-efficiency-hardening__M-04.json` | `067-loop-efficiency-hardening` | D4 | `effective` | `none` | `not_applicable` |
| `068-exec-quant-feedback-channel#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/068-exec-quant-feedback-channel__M-01.json` | `068-exec-quant-feedback-channel` | D7 | `effective` | `none` | `not_applicable` |
| `068-exec-quant-feedback-channel#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/068-exec-quant-feedback-channel__M-02.json` | `068-exec-quant-feedback-channel` | D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `069-execution-expression-sdd#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/069-execution-expression-sdd__M-01.json` | `069-execution-expression-sdd` | D7 | `effective` | `none` | `not_applicable` |
| `069-execution-expression-sdd#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/069-execution-expression-sdd__M-02.json` | `069-execution-expression-sdd` | D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `069b-isomorphism-migration-metrics#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/069b-isomorphism-migration-metrics__M-01.json` | `069b-isomorphism-migration-metrics` | D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `069b-isomorphism-migration-metrics#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/069b-isomorphism-migration-metrics__M-02.json` | `069b-isomorphism-migration-metrics` | D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `070-subagent-task-teams#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/070-subagent-task-teams__M-01.json` | `070-subagent-task-teams` | D3,D4 | `effective` | `none` | `not_applicable` |
| `070-subagent-task-teams#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/070-subagent-task-teams__M-02.json` | `070-subagent-task-teams` | D3 | `effective` | `none` | `not_applicable` |
| `070-subagent-task-teams#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/070-subagent-task-teams__M-03.json` | `070-subagent-task-teams` | D3 | `not_evaluated` | `paper-only` | `not_applicable` |
| `075-sdd-loop-efficiency#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/075-sdd-loop-efficiency__M-01.json` | `075-sdd-loop-efficiency` | D2 | `not_evaluated` | `paper-only` | `not_applicable` |
| `075-sdd-loop-efficiency#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/075-sdd-loop-efficiency__M-02.json` | `075-sdd-loop-efficiency` | D4,D2 | `effective` | `none` | `not_applicable` |
| `075-sdd-loop-efficiency#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/075-sdd-loop-efficiency__M-03.json` | `075-sdd-loop-efficiency` | D2 | `effective` | `none` | `not_applicable` |
| `075-sdd-loop-efficiency#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/075-sdd-loop-efficiency__M-04.json` | `075-sdd-loop-efficiency` | D2,D6 | `not_evaluated` | `paper-only` | `not_applicable` |
| `085-sdd-temporary-goal-team#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/085-sdd-temporary-goal-team__M-01.json` | `085-sdd-temporary-goal-team` | D3 | `effective` | `none` | `not_applicable` |
| `085-sdd-temporary-goal-team#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/085-sdd-temporary-goal-team__M-02.json` | `085-sdd-temporary-goal-team` | D3 | `effective` | `none` | `not_applicable` |
| `085-sdd-temporary-goal-team#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/085-sdd-temporary-goal-team__M-03.json` | `085-sdd-temporary-goal-team` | D3 | `effective` | `none` | `not_applicable` |
| `086-efficient-test-execution#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/086-efficient-test-execution__M-01.json` | `086-efficient-test-execution` | D4 | `effective` | `none` | `not_applicable` |
| `086-efficient-test-execution#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/086-efficient-test-execution__M-02.json` | `086-efficient-test-execution` | D4 | `effective` | `none` | `not_applicable` |
| `086-efficient-test-execution#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/086-efficient-test-execution__M-03.json` | `086-efficient-test-execution` | D4 | `effective` | `none` | `not_applicable` |
| `088-speckit-visualization#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/088-speckit-visualization__M-01.json` | `088-speckit-visualization` | D7 | `effective` | `none` | `not_applicable` |
| `088-speckit-visualization#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/088-speckit-visualization__M-02.json` | `088-speckit-visualization` | D7 | `effective` | `none` | `not_applicable` |
| `088-speckit-visualization#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/088-speckit-visualization__M-03.json` | `088-speckit-visualization` | D7 | `effective` | `none` | `not_applicable` |
| `093-concurrency-by-default#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/093-concurrency-by-default__M-01.json` | `093-concurrency-by-default` | D3 | `effective` | `none` | `not_applicable` |
| `093-concurrency-by-default#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/093-concurrency-by-default__M-02.json` | `093-concurrency-by-default` | D3 | `effective` | `none` | `not_applicable` |
| `093-concurrency-by-default#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/093-concurrency-by-default__M-03.json` | `093-concurrency-by-default` | D3 | `partially_effective` | `activated-no-effect` | `non_repairable` |
| `094-goal-team-parallel#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/094-goal-team-parallel__M-01.json` | `094-goal-team-parallel` | D3 | `effective` | `none` | `not_applicable` |
| `094-goal-team-parallel#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/094-goal-team-parallel__M-02.json` | `094-goal-team-parallel` | D3 | `not_evaluated` | `paper-only` | `not_applicable` |
| `098-suite-speed-optimizations#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/098-suite-speed-optimizations__M-01.json` | `098-suite-speed-optimizations` | D4 | `effective` | `none` | `not_applicable` |
| `098-suite-speed-optimizations#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/098-suite-speed-optimizations__M-02.json` | `098-suite-speed-optimizations` | D4 | `effective` | `none` | `not_applicable` |
| `098-suite-speed-optimizations#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/098-suite-speed-optimizations__M-03.json` | `098-suite-speed-optimizations` | D4 | `effective` | `none` | `not_applicable` |
| `098-suite-speed-optimizations#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/098-suite-speed-optimizations__M-04.json` | `098-suite-speed-optimizations` | D4 | `effective` | `none` | `not_applicable` |
| `110-context-management#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/110-context-management__M-01.json` | `110-context-management` | D1 | `effective` | `none` | `not_applicable` |
| `110-context-management#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/110-context-management__M-02.json` | `110-context-management` | D1 | `effective` | `none` | `not_applicable` |
| `110-context-management#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/110-context-management__M-03.json` | `110-context-management` | D1 | `not_evaluated` | `paper-only` | `not_applicable` |
| `119-driver-gate-batch#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/119-driver-gate-batch__M-01.json` | `119-driver-gate-batch` | D2,D7 | `effective` | `none` | `not_applicable` |
| `119-driver-gate-batch#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/119-driver-gate-batch__M-02.json` | `119-driver-gate-batch` | D2 | `effective` | `none` | `not_applicable` |
| `119-driver-gate-batch#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/119-driver-gate-batch__M-03.json` | `119-driver-gate-batch` | D7 | `effective` | `none` | `not_applicable` |
| `119-driver-gate-batch#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/119-driver-gate-batch__M-04.json` | `119-driver-gate-batch` | D2,D7 | `not_evaluated` | `paper-only` | `not_applicable` |
| `133-loop-state-recovery#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/133-loop-state-recovery__M-01.json` | `133-loop-state-recovery` | D6 | `effective` | `none` | `not_applicable` |
| `133-loop-state-recovery#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/133-loop-state-recovery__M-02.json` | `133-loop-state-recovery` | D6 | `not_evaluated` | `paper-only` | `not_applicable` |
| `136-sdd-loop-efficiency#M-01` | `.specify/specs/139-efficiency-retrospective/retrospective/records/136-sdd-loop-efficiency__M-01.json` | `136-sdd-loop-efficiency` | D1,D2 | `not_evaluated` | `paper-only` | `not_applicable` |
| `136-sdd-loop-efficiency#M-02` | `.specify/specs/139-efficiency-retrospective/retrospective/records/136-sdd-loop-efficiency__M-02.json` | `136-sdd-loop-efficiency` | D1,D2 | `not_evaluated` | `paper-only` | `not_applicable` |
| `136-sdd-loop-efficiency#M-03` | `.specify/specs/139-efficiency-retrospective/retrospective/records/136-sdd-loop-efficiency__M-03.json` | `136-sdd-loop-efficiency` | D2 | `effective` | `none` | `not_applicable` |
| `136-sdd-loop-efficiency#M-04` | `.specify/specs/139-efficiency-retrospective/retrospective/records/136-sdd-loop-efficiency__M-04.json` | `136-sdd-loop-efficiency` | D2 | `not_evaluated` | `paper-only` | `not_applicable` |
| `136-sdd-loop-efficiency#M-05` | `.specify/specs/139-efficiency-retrospective/retrospective/records/136-sdd-loop-efficiency__M-05.json` | `136-sdd-loop-efficiency` | D4 | `effective` | `none` | `not_applicable` |

## 7. Failure mechanism detail carried for C segment（F = 6）

### `059-exec-quant-recording#M-01`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/059-exec-quant-recording__M-01.json`
- source_spec: `059-exec-quant-recording`
- verdict: `partially_effective`; mismatch_kind: `activated-no-effect`; repairability: `repairable`; repair_reason: `None`
- claim_pointer: source=.specify/specs/059-exec-quant-recording/requirements.md; locator=FR-001; reading=for every completed execution of a covered unit produce exactly one execution-quant record; as_of=2026-12-24
- counter_pointer: source=.specify/exec-quant/records/20261125T053106506377Z-b562dd24.json; locator=unit_id/run_id; reading=record for skill:implement-feature run r20261125T022857Z-06dd; a second file 20261125T055147515842Z-d68672e9.json carries the same pair; as_of=2026-12-24
- claim_summary: Every completed covered unit execution produces exactly one execution-quant record keyed by (unit_id, run_id), written append-only into the project's durable exec-quant store (FR-001, FR-002, FR-003, FR-009).
- landed: status=landed; pointer=scripts/python/exec-quant.py#collect action; summary=exec-quant.py implements collect and durable record writing on the wrap-up probe; schema_version 2 and probe bindings are declared.
- runtime_evidence: status=pointer; summary=Exec-quant store holds 895 schema-v2 records with 894 unique (unit_id, run_id) pairs; one duplicate pair exists, so the exactly-one face is partially violated.

### `061-subagent-cli-config#M-01`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/061-subagent-cli-config__M-01.json`
- source_spec: `061-subagent-cli-config`
- verdict: `partially_effective`; mismatch_kind: `activated-no-effect`; repairability: `repairable`; repair_reason: `None`
- claim_pointer: source=.specify/specs/061-subagent-cli-config/requirements.md; locator=FR-001; reading=config fields and merge precedence; resolve emits effective config, config_id, source_chain and cli_args; as_of=2026-12-24
- counter_pointer: source=.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md; locator=line 21 point 1; reading=resolved cli_args hit ambiguous model alias; required workaround; suggests profile/default-layer ambiguity handling; as_of=2026-12-24
- claim_summary: A deterministic execution-config engine resolves the default/project/inline layers into effective config, config_id, source_chain, cli_args and quantification method; validation rejects illegal combinations (FR-001, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010).
- landed: status=landed; pointer=scripts/python/execution-config.py#resolve / validate; summary=scripts/python/execution-config.py implements resolve/validate/list-configs with the CLI capability matrix; execution config is wired into driver and run-agent preflight.
- runtime_evidence: status=pointer; summary=Real driver feedback shows execution-config resolution in use, but the resolved qodercli model alias hit an Ambiguous model error and required an explicit unique-key workaround.

### `061-subagent-cli-config#M-02`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/061-subagent-cli-config__M-02.json`
- source_spec: `061-subagent-cli-config`
- verdict: `not_effective`; mismatch_kind: `unwired`; repairability: `repairable`; repair_reason: `None`
- claim_pointer: source=.specify/specs/061-subagent-cli-config/requirements.md; locator=FR-012; reading=exec-quant collect-dispatch action; per-dispatch agent quantification; idempotent key (unit_id, run_id); as_of=2026-12-24
- counter_pointer: source=scripts/python/exec-quant.py; locator=ACTIONS / collect-dispatch; reading=collect-dispatch action defined; grep over scripts/skills/shared/templates finds no dispatch caller; store has 0 agent records; as_of=2026-12-24
- claim_summary: Per-dispatch agent quantification uses the collect-dispatch action with unit_id=agent:<slug> and dispatch label as run_id, schema_version 2 and idempotent (unit_id, run_id), invoked after each external dispatch (FR-011, FR-012, FR-019, SC-003).
- landed: status=partial; pointer=scripts/python/exec-quant.py#collect-dispatch action; summary=collect-dispatch action exists in exec-quant.py with agent unit-type support and idempotency checks, but no caller exists in dispatch skills/scripts and no agent records exist in the store.
- runtime_evidence: status=pointer; summary=Exec-quant store holds 895 records: skill 388 / command 502 / custom-unit 5 / agent 0; config group is not_evaluated in all 895 records; no caller of collect-dispatch found outside exec-quant.py.

### `064-subagent-concurrency#M-01`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/064-subagent-concurrency__M-01.json`
- source_spec: `064-subagent-concurrency`
- verdict: `partially_effective`; mismatch_kind: `activated-no-effect`; repairability: `repairable`; repair_reason: `None`
- claim_pointer: source=.specify/specs/064-subagent-concurrency/requirements.md; locator=FR-001; reading=unique environment Line Registry; each line registers before first dispatch and status/recovery consume it; as_of=2026-12-24
- counter_pointer: source=.specify/feedback/20261126T071947Z-skill-sdd-loop-driver.md; locator=line 19; reading=registry rejects sanctioned worktree root and worktree lines are not recorded in registry; status/recovery rely on spine prose instead; as_of=2026-12-24
- claim_summary: A single environment-level Line Registry keeps one atomic record per line (lock + os.replace) with identity, state and ownership; registration happens before dispatch and status/recovery read it (FR-001, FR-002, FR-005, FR-006).
- landed: status=landed; pointer=skills/external/sdd-loop-driver/scripts/line-registry.py#main; summary=line-registry.py implements the per-line registry, atomic registration and state validation; registry facts are declared.
- runtime_evidence: status=pointer; summary=Real driver feedback shows line-registry registration in use but rejecting the driver's sanctioned worktree path, leaving worktree lines unregistered.

### `065a-state-awareness#M-01`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/065a-state-awareness__M-01.json`
- source_spec: `065a-state-awareness`
- verdict: `partially_effective`; mismatch_kind: `activated-no-effect`; repairability: `repairable`; repair_reason: `None`
- claim_pointer: source=.specify/specs/065a-state-awareness/requirements.md; locator=FR-001; reading=deterministic read-only state aggregation entry; output loop_state and recovery action for every SDD stage; as_of=2026-12-24
- counter_pointer: source=.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md; locator=Optimization point 9; reading=snapshot outputs UNKNOWN for analyze/implement stages that have multi-head packages or no single status, so those stages cannot use the state reading; as_of=2026-12-24
- claim_summary: A deterministic read-only snapshot aggregates spine, registry, four-piece files, watchbeat, artifacts, git and watcher verdict into a machine-readable envelope with closure state and recovery action (FR-001, FR-002, FR-003, FR-004, FR-006, FR-007).
- landed: status=landed; pointer=skills/external/sdd-loop-driver/scripts/loop-state.py#snapshot action; summary=loop-state.py implements the read-only snapshot entry; state-awareness.md owns the contract and stage artifact map; watcher verdict delegated via --once.
- runtime_evidence: status=pointer; summary=A real driver feedback records loop-state.py snapshot returning UNKNOWN for multi-package stages (analyze/implement) with multiple or no single status, limiting usefulness on those stages.

### `093-concurrency-by-default#M-03`
- record_pointer: `.specify/specs/139-efficiency-retrospective/retrospective/records/093-concurrency-by-default__M-03.json`
- source_spec: `093-concurrency-by-default`
- verdict: `partially_effective`; mismatch_kind: `activated-no-effect`; repairability: `non_repairable`; repair_reason: `structural-redesign`
- claim_pointer: source=.specify/specs/093-concurrency-by-default/requirements.md; locator=FR-008; reading=requested / effective / effective_reason MUST be recorded together; effective is interval-overlap of actually dispatched units; as_of=2026-12-24
- counter_pointer: source=.specify/feedback/20261125T062647Z-skill-create-team.md; locator=line 19 / line 22; reading=per-dispatch reading shows effective=not_evaluated and single-unit masking a max_parallel=1 serialization; suggested fix spans closed vocabulary, reading computation and consumers; as_of=2026-12-24
- claim_summary: Concurrency shape records requested, effective and effective_reason; effective is computed by interval overlap of actually dispatched units (FR-008).
- landed: status=landed; pointer=shared/declarations/facts/effective-concurrency.yaml#statement; summary=concurrency-check.py and concurrency reading facts implement requested/effective/effective_reason records and interval-based effective computation.
- runtime_evidence: status=pointer; summary=Real create-team feedback reports the effective reading never settles: per-dispatch requested=1 effective=not_evaluated reason=single-unit while the run declared requested 24 / effective 5; max_parallel=1 cause is not expressible.

## 8. Evaluated runtime evidence pointers carried from A records（50 pointer records）

| key | verdict | runtime_pointer_source | locator | reading | as_of |
|-----|---------|------------------------|---------|---------|-------|
| `035-token-efficiency#M-03` | `effective` | `.specify/feedback` | feedback-utils.py --action list --contains token-efficiency | 334 of 1014 feedback entries (1022 *.md files; 8 bookkeeping files not entries) contain literal token-efficiency; list action returns them (sample 20261013T063920Z-speckit-requirements.md line 24) | 2026-12-24 |
| `044-reduce-confirmation-flows#M-03` | `effective` | `.specify/feedback/20261105T133004Z-speckit-sanitize.md` | line 18 | confirm-gate observation: gate-sanitize-destructive-cleanup fired; destructive archive approved-as-is; recorded after decision; no extra questions; non-blocking | 2026-12-24 |
| `055-conflict-free-stores#M-01` | `effective` | `.specify/feedback` | directory listing | 1014 per-entry feedback entries across 1022 *.md files (8 bookkeeping files not entries); index.json absent; state/ absent (default scalars); consume-log/probe-map are bookkeeping files not indexes | 2026-12-24 |
| `055-conflict-free-stores#M-02` | `effective` | `.specify/session` | directory listing | 983 per-entry *.md files; index.json absent; entry frontmatter derivable on read | 2026-12-24 |
| `055-conflict-free-stores#M-03` | `effective` | `.specify/feedback` | feedback-utils.py --action list --contains token-efficiency | scan-on-read list returned entries (sample 20261013T063920Z-speckit-requirements.md); 1022 md files; index.json absent | 2026-12-24 |
| `058-sdd-loop-driver#M-01` | `effective` | `.specify/feedback/20261019T122920Z-skill-sdd-loop-driver.md` | Review line | 062 humanize SDD loop complete; implement run interrupted and resumed from the tasks breakpoint; exit-record/status returned FAILED | 2026-12-24 |
| `058-sdd-loop-driver#M-02` | `effective` | `.specify/feedback/20261019T122920Z-skill-sdd-loop-driver.md` | summary | 062 humanize SDD loop complete; skill:sdd-loop-driver run recorded in feedback (181 session/feedback/retention files mention sdd-loop-driver) | 2026-12-24 |
| `058-sdd-loop-driver#M-03` | `effective` | `/storage/project/cloud-native-ai/spec-kit/.specify/state/125-gitignore-discipline.md` | header/stage chain | persisted line state spine with stage chain, fast_lane decision and evidence pointers (249 main state spines; 30 contain requested24/agent_concurrency_requested) | 2026-12-24 |
| `058-sdd-loop-driver#M-04` | `effective` | `.specify/feedback/20261222T185501Z-skill-sdd-loop-driver.md` | Optimization point 3 | parallel line 135 merged to master while 136 modified the same SKILL.md and agent templates; cross-line interaction recorded | 2026-12-24 |
| `059-exec-quant-recording#M-01` | `partially_effective` | `.specify/exec-quant/records` | records/*.json | 895 schema-v2 records; 894 unique (unit_id, run_id) pairs; duplicate pair ('skill:implement-feature', 'r20261125T022857Z-06dd') present in two files | 2026-12-24 |
| `059-exec-quant-recording#M-02` | `effective` | `.specify/exec-quant/records` | quality field distribution | 895 records: elapsed_ms carried 212 / not_evaluated 683; tokens carried 4 / not_evaluated 891; satisfaction not_evaluated 895; exit_code not_evaluated 895; errors carry source lists or not_evaluated | 2026-12-24 |
| `061-subagent-cli-config#M-01` | `partially_effective` | `.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md` | Optimization point 1 | execution-config resolved cli_args for qodercli emitted --model DeepSeek-Flash which was rejected as Ambiguous model (exit1); driver bypassed with explicit unique key mode-a33891f053614c0d95b3fa6f42bb43dd | 2026-12-24 |
| `061-subagent-cli-config#M-02` | `not_effective` | `.specify/exec-quant/records` | unit_type distribution | 895 records: unit_type skill 388, command 502, custom-unit 5, agent 0; config fields not_evaluated in all records | 2026-12-24 |
| `064-subagent-concurrency#M-01` | `partially_effective` | `.specify/feedback/20261126T071947Z-skill-sdd-loop-driver.md` | Review line 19 | line-registry.py register --write-line --worktree-path <repo>/.specify/.tmp/... exits 2 'worktree_path must be outside repo_root'; line 107 registered without write-line fields; registry-driven status/recovery cannot see worktree lines | 2026-12-24 |
| `064-subagent-concurrency#M-02` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/wp-wave-readings.md` | Wave 1 / Wave 2 / WP05 | write_isolation: worktree (child branches); disjoint owned_paths; conflict=false; topological integration preserving all part commits | 2026-12-24 |
| `065a-state-awareness#M-01` | `partially_effective` | `.specify/feedback/20261216T114200Z-skill-sdd-loop-driver.md` | Optimization point 9 | loop-state.py snapshot returns UNKNOWN for multi-head-package/no-single-status stages (analyze/implement); full SDD line 128 otherwise recorded running | 2026-12-24 |
| `067-loop-efficiency-hardening#M-01` | `effective` | `.specify/specs/067-loop-efficiency-hardening/test-evidence/w2-partb-timing-2026-10-22.md` | Commands actually run | Part B (T008-T012) ran targeted timings R1-R9 all within design bands; no full suite inside part; decision rule applied | 2026-12-24 |
| `067-loop-efficiency-hardening#M-03` | `effective` | `.specify/specs/067-loop-efficiency-hardening/test-evidence/full-run-2026-10-22-closure.md` | E1 fields / Result | wall_seconds 553 <= 600; exit 1 with 14 pre-existing-debt failures and no new names; contract 4097 passed, unit 736 passed, integration 391 passed | 2026-12-24 |
| `067-loop-efficiency-hardening#M-04` | `effective` | `.specify/specs/067-loop-efficiency-hardening/test-evidence/test-consolidation-ledger.md` | ledger entries | each deleted/merged test id recorded with disposition and retained equivalent coverage id | 2026-12-24 |
| `068-exec-quant-feedback-channel#M-01` | `effective` | `.specify/exec-quant/aggregated` | aggregated envelopes | 1551 aggregated record files; envelope kind speckit.exec-quant-aggregated with source_project, identity_key, content_hash, package_file and ingested_at (e.g. cws-lib-bash-4980f5aa, xuanji-jobs-1e6e36eb) | 2026-12-24 |
| `069-execution-expression-sdd#M-01` | `effective` | `.specify/specs/139-efficiency-retrospective/test-evidence/flow-class-lookup.txt` | lookup output | unit_id spec:139-efficiency-retrospective -> flow_class=execution, source=declaration, marker=null, basis=null, neutral=false | 2026-12-24 |
| `070-subagent-task-teams#M-01` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/wp-wave-readings.md` | Wave 1 / Wave 2 | wave effective=2; two fresh-context fork verifiers pass 6/6 each; topological integration conflict=false; part commits preserved | 2026-12-24 |
| `070-subagent-task-teams#M-02` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/handoff-territory-check.txt` | Expected allowed (exit 0) | territory-check --team .specify/teams/136-sdd-loop-efficiency/team.md --path <seat path> returns allowed (exit 0) for workspace paths | 2026-12-24 |
| `075-sdd-loop-efficiency#M-02` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/audit-test-budget-closure.txt` | status | exit=0 slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 environment_failures=0 stages=6 complete=6 status=ok | 2026-12-24 |
| `075-sdd-loop-efficiency#M-03` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/repair-r1-plan-edits.txt` | PLAN-EDIT lines | 15 PLAN-EDIT declarations recorded with reason and 分类=minor; no substantive plan rewrite | 2026-12-24 |
| `085-sdd-temporary-goal-team#M-01` | `effective` | `.specify/specs/085-sdd-temporary-goal-team/test-evidence/live-dogfood.txt` | goal create / child records / integration summary | goal created; 2 active child write-line records; integration summary ok=true with 2 merged commits; fsck exit 0 | 2026-12-24 |
| `085-sdd-temporary-goal-team#M-02` | `effective` | `.specify/specs/085-sdd-temporary-goal-team/test-evidence/live-dogfood.txt` | child records | two active child line records each with agent_cap 24, write_line true, separate worktree paths | 2026-12-24 |
| `085-sdd-temporary-goal-team#M-03` | `effective` | `.specify/specs/086-efficient-test-execution/test-evidence/dogfood-record.md` | Summary / table | requested 24, team_effective 18, per-stage stage_effective and named reasons; actual_concurrency_max > 1 holds for three stages (waves 1-3) | 2026-12-24 |
| `086-efficient-test-execution#M-01` | `effective` | `.specify/specs/086-efficient-test-execution/test-evidence/parallel-safety.txt` | Counts / Wall clock | parallel pass 19 failed, 7533 passed, 7 skipped in 206.12s; same-selection serial reference 687.41s; ratio 30% of serial wall clock; serial pass 1 passed, 7559 deselected in 35.08s | 2026-12-24 |
| `086-efficient-test-execution#M-02` | `effective` | `.specify/specs/086-efficient-test-execution/test-evidence/parallel-safety.txt` | The declared serial exception / Self-attribution | baseline 19 / parallel 19 sorted sets equal; one declared exception test_c22_watch_target_hook_selftest passes serially (1 passed); comm -13 empty; unattributed 0 | 2026-12-24 |
| `086-efficient-test-execution#M-03` | `effective` | `.specify/specs/086-efficient-test-execution/test-evidence/full-run-budget.md` | The account | two slots spent (slot-1-baseline, slot-2-closure), five named out-of-slot-exception runs, one in-slot rerun attempt, nothing outside the table was a full-suite invocation | 2026-12-24 |
| `088-speckit-visualization#M-01` | `effective` | `.specify/specs/088-speckit-visualization/test-evidence/us5-efficiency-element.txt` | §1 digest / §3 tight bound / §4 status line | digest line includes efficiency=unit=step-c elapsed=30000ms(measured) tokens=90 tok(measured) invocations=2 calls(measured); --element-bound 40 withdraws tokens/invocations with omitted note | 2026-12-24 |
| `088-speckit-visualization#M-02` | `effective` | `.specify/specs/088-speckit-visualization/test-evidence/us5-measure.txt` | §1 summary / §2 json / §6-§9 exit codes | measure.py summary exit=0 lists unit figures with provenance and excluded counts; json output structured; absent store exit=3; invalid window/unknown unit exit=2; cap 1 omits over-cap records | 2026-12-24 |
| `088-speckit-visualization#M-03` | `effective` | `.specify/specs/088-speckit-visualization/test-evidence/us5-readonly-store.txt` | BEFORE / READ 1 / READ 2 / AFTER | per-file sha256 digest and listing before and after both reads compare equal; no new store file created | 2026-12-24 |
| `093-concurrency-by-default#M-01` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/wp-wave-readings.md` | Wave 1 / Wave 2 / WP05 | effective=2 parallel waves (requested=2 wave / requested=24 run-level, effective_reason=write-domain-disjoint-worktree); WP05 serial effective=1 reason=dependency-edge with verdict pointer | 2026-12-24 |
| `093-concurrency-by-default#M-02` | `effective` | `.specify/specs/093-concurrency-by-default/test-evidence/wp5-acceptance-final.txt` | summary | 96 passed in 7.14s across concurrency declarations/class table/serial reason/units/high order/dispatch capability/disposal/real-run/reproduction/test entry guard/engine tests | 2026-12-24 |
| `093-concurrency-by-default#M-03` | `partially_effective` | `.specify/feedback/20261125T062647Z-skill-create-team.md` | summary / Review | effective-concurrency reading never settles: per-dispatch triple requested=1, effective=not_evaluated, effective_reason=single-unit while U0 declared requested 24 / effective 5; real cause team max_parallel=1 | 2026-12-24 |
| `094-goal-team-parallel#M-01` | `effective` | `.specify/specs/094-goal-team-parallel/test-evidence/repairwave-binding-coverage.txt` | PASS lines | PASS for every unified-archive goal.md and team.md definition (34/34: 14 goal + 20 team); archive contains 21 anchoring dirs and 26 team dirs; migration-dryrun.json decisions carry result=migrated and delete_policy=archive-not-delete | 2026-12-24 |
| `098-suite-speed-optimizations#M-01` | `effective` | `.specify/specs/098-suite-speed-optimizations/test-evidence/tier-measurements.txt` | §2 Same-selection wall pair / §1 Selection equality | parallel wall 73.42s vs serial wall 692.15s ratio 0.1061 <= 0.50; collected 8582 both; union node-id set difference 0; excluded_slow=7 in both; full-collection-diff removed 0 | 2026-12-24 |
| `098-suite-speed-optimizations#M-02` | `effective` | `.specify/specs/098-suite-speed-optimizations/test-evidence/cache-counts.txt` | §1 Equivalence / §2 probe | before wall 45s / after 16s with both 2 failed, 62 passed; comm -13 and comm -23 both empty; framework-specs-corpus build_count=1, traversals=1 served access_count=4 consumers | 2026-12-24 |
| `098-suite-speed-optimizations#M-03` | `effective` | `.specify/specs/098-suite-speed-optimizations/test-evidence/event-wait-green.txt` | C-010 directional wall pair | before wall_seconds=8.42 (16 passed) vs after wall_seconds=3.63 (16 passed); eight time.sleep(1.1) ordering waits removed; 92 passed guard+scope set | 2026-12-24 |
| `098-suite-speed-optimizations#M-04` | `effective` | `.specify/specs/098-suite-speed-optimizations/test-evidence/parallel-consistency-contract.txt` | machine block | parallel_names_count 160, serial_names_count 160, comm_13_count 0, comm_23_count 0 | 2026-12-24 |
| `110-context-management#M-01` | `effective` | `.specify/specs/110-context-management/test-evidence/audit-fixtures.txt` | §1 repository tree | summary total=0 findings=0 by_rule all 0; exit=0 | 2026-12-24 |
| `110-context-management#M-02` | `effective` | `.specify/specs/110-context-management/test-evidence/audit-fixtures.txt` | §2 nine seeded rule fixtures | 9 rule fixtures exact findings and exit 1; merged layer-form exactly 2 findings; ALL_OK on key order and reruns | 2026-12-24 |
| `119-driver-gate-batch#M-01` | `effective` | `.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt` | pre-analyze output | pre-analyze-check: stage=plan decision=pass errors=0 advisories=2 waived=0; clause-form advisory names legacy-namespace contract | 2026-12-24 |
| `119-driver-gate-batch#M-02` | `effective` | `.specify/feedback/20261224T061254Z-speckit-analyze.md` | Review / Optimization point 3 | 12 verifier-dispatch rows in analyze.jsonl: requested_wall_clock_s=720, elapsed_s 34-107, events_since_last_verdict=0, result=verdict, cause=na, fallback rate 0/12 | 2026-12-24 |
| `119-driver-gate-batch#M-03` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/audit-test-budget-closure.txt` | status | exit=0 slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 environment_failures=0 stages=6 complete=6 status=ok | 2026-12-24 |
| `133-loop-state-recovery#M-01` | `effective` | `.specify/specs/133-loop-state-recovery/test-evidence/us2-check-spine.txt` | Command and result | run-tests.sh tests/contract/test_loop_state_check_spine_contract.py tests/unit/test_loop_state_spine_recovery.py rc=0, 21 passed in 7.20s | 2026-12-24 |
| `136-sdd-loop-efficiency#M-03` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/wp-wave-readings.md` | Wave 1 / Wave 2 / WP05 | wave effective=2 (requested=2 wave / requested=24 run-level, effective_reason=write-domain-disjoint-worktree); WP05 serial with dependency-edge and verdict pointer | 2026-12-24 |
| `136-sdd-loop-efficiency#M-05` | `effective` | `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-invocation-readings.txt` | Pair 1 / audit closure | default auto vs --workers 4 both 8 passed rc=0 with matching runner mode lines; audit-test-budget-closure exit=0 slots=baseline:1 closure:1 reruns=0 | 2026-12-24 |

## 9. Dimension distribution（carried from A dimension memberships）

| dimension | memberships | effective | partially_effective | not_effective | not_evaluated |
|-----------|-------------|-----------|---------------------|----------------|----------------|
| `D1` | 9 | 3 | 0 | 0 | 6 |
| `D2` | 15 | 9 | 0 | 0 | 6 |
| `D3` | 16 | 11 | 2 | 0 | 3 |
| `D4` | 12 | 12 | 0 | 0 | 0 |
| `D5` | 3 | 1 | 0 | 0 | 2 |
| `D6` | 9 | 3 | 1 | 0 | 5 |
| `D7` | 17 | 8 | 2 | 1 | 6 |
| `D8` | 3 | 3 | 0 | 0 | 0 |
| **total** | **84** | **44** | **5** | **1** | **24** |

*Records carry 84 dimension memberships across 74 records (10 records span multiple dimensions); a record contributes to each listed dimension.*
