# Feature Detail: Driver Stability Hardening（驱动流程稳定性加固）

**Feature ID**: 114
**Name**: Driver Stability Hardening（驱动流程稳定性加固）
**Description**: 把 ai-harness 近期特性实现自省出的驱动级摩擦（合并树红逃逸、状态门漏账、评审区间错配、运行期记录污染树遍历、归属信封与宿主监听不一致）收敛为 sdd-loop-driver 的稳定性义务：合并后翻转前重测、U1 歧义 fail-closed、implement 完成含状态门、review 携带记录区间、提交按切片分组且混合提交具名、运行期根与处置、runner 信封补 `run=`、宿主窗口兜底。稳定优先：文档与证据义务为主，唯一脚本改动为信封缺陷修复，不改变阶段序列/哨兵/判定/退出码/分解/快车道语义，不新增存储或派发机制。
**Status**: Implemented
**Created**: 2026-11-29
**Last Updated**: 2026-11-30

## Overview

Standalone Feature registered at the requirements stage (2026-11-29) on line `114-driver-stability-hardening`. The evidence base is ai-harness's feature-review corpus — `089-loop-state-interruption-lifecycle` (review-base and fail-closed findings), `090-loop-state-recovery` (baseline capture and commit-grouping recommendations), `099-pre-action-structure-review` (REC-A1 post-merge re-measure; REC-A2 runtime backup disposal; I1 merged-tree-only guard failure), `100-migrate-skill-prefix` (mid-implement task additions; declared-branch traceability) — plus this repository's own Feature 113 run observations (implement skipped `Planned → Implemented`; runner envelope lacked `run=`; watcher windows exceeded host tool timeouts).

Scope: driver-owned references (`skills/external/sdd-loop-driver/references/stage-prompts.md`, `dispatch-recipes.md`, `watch-model.md`, `state-awareness.md`), the driver's stage briefs, the `stage-runner.sh` envelope defect fix with a contract test, and the `.specify/.gitignore` template/install parity for runtime roots. Ownership stays with existing surfaces for commit grouping (`shared/workflow/artifact-commit-step.md`), status gates (`shared/workflow/acceptance-hardening.md`), and baseline capture (the implement skill); the driver cites and reads them, never restates them.

Stability posture: no change to the stage chain, sentinel literals, watcher verdicts/exit codes, retry/stall handling, decomposition or fast-lane semantics, or test-budget slots. No new store, registry, scheduler or dispatch mechanism.

## Latest Review

- **2026-11-30 — review stage (round 1)**: four segments + ARC. Process 1 P0 / 3 P1 / 2 P2 (P0 independently validated); artifact 12/12 expected set, 2 P0 / 2 P1 / 4 P2; implementation blocked (T009 closed without its `state-awareness.md` pointer; the status flip exceeds its evidence; 2 P1); code 34 changed / 6 judged / 28 legal skips / 0 gap, 0 `blocking`, 1 `important` (py38 annotation import — acknowledged, one-line fix), 1 `suggestion`, 1 `praise`, segment `not-evaluated`, capture skipped (framework hat). Smoke `12 passed` exit 0 (`test-evidence/review-smoke.txt`). ARC: `final_path` pass 2/2, checker `verdict=block` (`status-claims-implemented-but-blocked` — `verification.md` carries no smoke record); comparison **refused**. **`Implemented → Ready for Review` REFUSED** (`blocking-unresolved`); both carriers remain `Implemented`. Records: `review.md`, `code-review.md`; mid-review external writes disclosed as uncommitted scope (`test-evidence/introspection-coverage.md`, `test-evidence/postmerge-baseline-names.txt`, `tasks.md` T018 edit).
- **2026-11-29 — implement stage**: 18 task rows closed. Reference obligations landed in `stage-prompts.md` (post-merge gate, U1 fail-closed, status-gate reading, review base/head, commit-grouping disclosure, baseline drift), `dispatch-recipes.md` (integration order + runtime-root backup placement), `watch-model.md` (host-timeout fallback); `stage-runner.sh` gains the optional `--run-id`/`SPECIFY_RUN_ID` envelope field. Red-first tests `test_attribution_envelope.py` and `test_driver_stability_process.py` (12 passed; red state reconstructed against the pre-change driver: 10 failed / 2 passed, `test-evidence/red-first-reconstruction.txt`). Closure checker `accept` (final_path 2/2, four conditions); affected selection 9 failed names, all frozen-baseline (zero new); mirror parity confirmed. Both carriers flipped `Planned → Implemented`.

- **2026-11-29 — clarify stage (in-session, self-adjudicated)**: Feature 114 bound (Draft → Planned); six adjudications recorded in `requirements.md` § Clarifications (QA-1…QA-6): post-merge comparison reuses the existing `--names-out` name-level comparison and runs on the integration tree before the status flip; review base/head are carried from the implement record's baseline/closure fields; runtime root remains `.specify/.tmp/sdd-loop/` with merge backups moved under it and retention-owned disposal; `run=` is optional (old envelope accepted); host fallback is once-snapshot + host monitor with a recorded `effective_reason`; no watcher changes.
- **2026-11-29 — requirements stage**: `requirements.md` authored (13 FR / 7 SC / 4 stories); evidence anchors table cites ai-harness review sections and the 113 run; validator `status: ok` (0 error / 0 warning; 189 lines / 20 definition rows / 3 shared strings); `pre-analyze-check --stage requirements` `pass` (0 errors, 0 advisories); requirements checklist landed. Evidence: `.specify/specs/114-driver-stability-hardening/test-evidence/requirements-validator.txt`.

## Key Changes

Pending plan and implement stages. Planned surfaces: driver references and stage briefs (post-merge re-measure, U1 fail-closed, status gate, review base carriage, commit-grouping disclosure, runtime roots, host fallback), `stage-runner.sh` `run=` field, one contract test for the envelope, and gitignore-template parity.

## Implementation Notes

Not yet implemented.

## Future Evolution Suggestions

- After one full driver run under the hardened flow, compare the integration record's post-merge reading against the review's own regression reading; if they always agree, consider collapsing them into one U6 reading in a later feature.
- Consider a deterministic checker for "mixed delivery commit" once the grouping obligation has been exercised for several features; do not add it before evidence.

## Related Files

- `.specify/specs/114-driver-stability-hardening/requirements.md` — this feature's spec
- `skills/external/sdd-loop-driver/SKILL.md` and `references/` — driver source surfaces
- `skills/external/sdd-loop-driver/scripts/stage-runner.sh` — envelope fix
- `shared/workflow/artifact-commit-step.md`, `shared/workflow/acceptance-hardening.md` — cited owners (not modified by this feature unless a pointer is missing)
- `templates/gitignore-specify-template` and `.specify/.gitignore` — runtime-root ignore parity

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-11-29 | requirements | Draft → complete | validator 0/0; gate pass; evidence anchors recorded |
| 2026-11-29 | clarify | Planned | Feature 114 bound; QA-1…QA-6 adjudicated |
| 2026-11-29 | tasks | Planned | tasks.md landed — 18 rows, 18 clauses partitioned; validate-tasks PASS; pre-analyze tasks pass (0 err / 9 advisory); decomposition proceed (13 FR / 18 tasks) |
| 2026-11-29 | checklist | Planned | checklists/stability-2026-11-29.md — 24 items, all pass; checker/gate readings recorded |
| 2026-11-29 | plan | Planned | plan.md + 2 contracts (DP-01…DP-12, AE-01…AE-06) + data-model/research/quickstart/feature-ref; pre-analyze plan pass (0 err / 6 advisories); tension validator 0/0 |
| 2026-11-30 | review | Implemented（Ready-for-Review refused） | four segments + ARC; ARC refused (`status-claims-implemented-but-blocked`: verification.md 缺 smoke 记录); both carriers stay Implemented; review.md / code-review.md |

## Related Specifications/Requirements

- `.specify/specs/114-driver-stability-hardening/requirements.md`
- Evidence corpus: ai-harness `.ah/specs/{089,090,099,100}-*/review.md` (read-only; not a runtime dependency)

## Status Criteria

- **Planned → Implemented**: four conjunctive conditions of `shared/workflow/acceptance-hardening.md` (closure checker `accept`, verification evidence, both carriers consistent, review gate allow) — implemented stage obligation.
- **Implemented → Ready for Review**: review's fourth condition plus the closure verdict — review stage obligation.
- Stability gate for this feature: zero changes to sentinel literals, watcher verdicts/exit codes, stage sequence, decomposition or fast-lane semantics (verified by contract-test diff and review).