# Implementation Plan: Driver Stability Hardening — 驱动流程稳定性加固

**Branch**: `114-driver-stability-hardening` | **Date**: 2026-11-29 | **Spec**: `.specify/specs/114-driver-stability-hardening/requirements.md`
**Requirement → Feature**: `114-driver-stability-hardening` → Feature 114 Driver Stability Hardening（驱动流程稳定性加固）
**Input**: The 13-FR / 7-SC spec, its evidence-anchor table (ai-harness 089/090/099/100 reviews + Feature 113 run observations), and the existing owner surfaces cited by pointer (`shared/workflow/acceptance-hardening.md`, `shared/workflow/artifact-commit-step.md`, `skills/external/sdd-loop-driver/references/*`).

## Summary

Harden the SDD loop driver's development flow with eight evidence-backed, stability-first obligations: (1) post-merge, pre-flip failed-name re-measure on the integration tree; (2) fail-closed U1 breakpoint/spec resolution; (3) implement-stage completion includes the `Planned → Implemented` status gate on both carriers; (4) review carries the implement record's base/head; (5) commit grouping per story/task slice with mixed-commit disclosure; (6) baseline premise-drift recorded once; (7) runtime records and merge backups confined to the ignored runtime root with a disposal path; (8) `run=` on the runner's attribution envelope plus a host-timeout watch fallback. Thirteen of the changes are reference/prompt-level; the only script change is the optional `run=` field in `stage-runner.sh`, covered by a contract test. No stage sequence, sentinel, watcher verdict/exit code, retry/stall, decomposition or fast-lane semantics change.

## Technical Context

**Language/Version**: Markdown for references/prompts; POSIX bash for `stage-runner.sh`; CPython >= 3.8 stdlib for the contract test fixtures and any helper — no new dependency
**Primary Dependencies**: existing driver scripts (unchanged semantics), `scripts/bash/run-tests.sh` (single test entry), `scripts/python/validate-requirements.py`, `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`
**Storage**: no new store — runtime root remains `.specify/.tmp/sdd-loop/` (ignored); merge backups move under it; retention/disposal is cited from the retention lane
**Testing**: `bash scripts/bash/run-tests.sh` with `SPECKIT_PYTHON` ladder; new tests: attribution-envelope contract test, post-merge-gate fixture, status-gate fixture, U1 ambiguity fixture; existing driver/watcher tests must stay green (name-level diff zero)
**Target Platform**: Linux (local fork carrier) and any host running the driver; host-timeout fallback documented
**Project Type**: framework source change (references + one script + tests)

## Constitution Check

| # | Principle | Verdict | Note |
|---|-----------|---------|------|
| I | SDD as Foundation | Pass | The feature itself rides requirements → plan → tasks → implement → review |
| II | Feature-Centric | Pass | Feature 114 bound at clarify; registry and detail updated |
| III | Intent-Driven | Pass | Every obligation traces to an FR and an ai-harness finding |
| IV | Test-First & Contract-Driven | Pass | New obligations are contract clauses; envelope fix is red-first tested |
| V | AI Agent Integration | Pass | Stage payload fields only; no host-specific mechanism added |
| VI | Continuous Quality & Observability | Pass | Post-merge re-measure and gate readings are recorded evidence |
| VII | Workflow Integrity | Pass | No stage-sequence or sentinel change; U4 readings extended only |
| VIII | Code as Single Source of Truth | Pass | Script behavior documented in its own header/test, not duplicated |
| IX | Scope Discipline | Pass | No new capability beyond the eight stability obligations |
| X | Documentation Conventions | Pass | Driver references and owners named by pointer |
| XI | Dogfooding | Pass | The driver's own flow is hardened from its real runs |
| XII | Tool Reuse | Pass | Reuses `--names-out`, code-review `base`, retention lane |
| XIII | Better-Harness | Pass | Controlled execution + learning capture improved |
| XIV | One Source of Truth | Pass | Commit grouping/status gate/baseline keep their owners; driver cites |
| XV | User-Facing Comprehension | Pass | U6 report and block reasons are plain-language |
| XVI | Fast Fail | Pass | Post-merge red and U1 ambiguity stop with named findings |
| XVII | Directory Governance | Pass | Runtime root documented and ignored; no ad-hoc dirs |
| XVIII | Grounded Naming | Pass | Names follow existing driver vocabulary (`post-merge`, `attribution`, `runtime root`) |
| XIX | Self-Explanatory Structure | Pass | Rules land where their reader looks (U1→recipes, U4→stage-prompts) |
| XX | Efficient Test Execution | Pass | Reuses the two-slot budget; no new suite-wide cost |
| XXI | Script Interface Contract | Pass | `stage-runner.sh` keeps `-h/--version`; new option declared |
| XXII | Re-Anchoring | Pass | Stage briefs keep the anchor/RULES reload |
| XXIII | AI-Generated Code Review | Pass | Review reads the envelope fix like any code change |
| XXIV | Surface Interface Classification | Pass | Driver remains external (human-facing) but stage children keep programmatic contracts; no surface reclassification |

## Decision Tensions

N/A — 四项载重触发均不成立，逐项理由如下。
- **不可逆**：全部改动是文档/载荷读数加一个可选信封字段；每一处都可由单次 `git revert` 完整回退，无数据迁移、无格式升级。
- **跨团队**：改动限于本仓 driver 参考、其脚本与测试；不触及其他团队的表面、共享运行期或推送面。
- **高爆炸半径**：FR-011 的稳定边界把影响限制在驱动读数与一个可选字段；阶段序列、哨兵、watcher 判定/退出码、重试/卡死、分解与快车道均不变。
- **与宪法原则相关**：本特性实现既有原则（XIV 指针纪律、XVI 快速失败、XVII 目录治理），不新增或改写任何宪法义务。

唯一考虑过的张力——把合并后重测设为阻断——由 FR-002 解决（翻转前阻断、绝不静默放行），不构成载重决策。

## Project Structure

```
skills/external/sdd-loop-driver/
  SKILL.md                          # pointers only (no rule restatement)
  references/stage-prompts.md       # post-merge step, U1 fail-closed, status gate, review base, commit grouping, drift
  references/dispatch-recipes.md    # integration close order, runtime roots, host fallback pointer
  references/watch-model.md         # host-timeout fallback section
  references/state-awareness.md     # effective-concurrency/reading fields pointer
  scripts/stage-runner.sh           # optional run= field (backward compatible)
tests/contract/test_attribution_envelope.py     # new
tests/fixtures/driver-stability/                # seeded fixtures
templates/gitignore-specify-template            # runtime-root parity (if a rule is missing)
.specify/.gitignore                             # installed copy parity
```

## Execution Premises

- **EP-001**: The watcher already accepts `run=` (classify_pair requires line+run), so the script fix only adds the missing field; old envelopes keep legacy attribution.
- **EP-002**: `run-tests.sh --names-out` already exists (efficiency-model §2), so the post-merge comparison reuses it rather than a new comparator.
- **EP-003**: code-review `base --spec` already fails closed (exit 2) when no recorded range exists; the driver only carries values.
- **EP-004**: The integration tree is the post-merge worktree/trunk state already used by U6; no new checkout.
- **EP-005**: Host monitors are available in this environment; when absent the driver records `effective_reason` and falls back to once snapshots.

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `113`: `.specify/features/113-surface-interface-classification.md`, `.specify/specs/113-surface-interface-classification/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | Feature 113's detail carries no `## Deferred` section and its verification carries no blocked/deferred/partial status row; the extraction set is empty, so nothing is inherited. |

None open. Known context: the repository's full-suite failed-name set is environment-sensitive (229/236/220 across three runs on 2026-11-28); the post-merge gate compares by name and records the reading, not a fixed count — this feature does not attempt to fix the suite itself.

## Document Structure

- Plan, data-model, two contracts, quickstart, research, feature-ref under `.specify/specs/114-driver-stability-hardening/`
- Contract clause families: DP-xx (process obligations), AE-xx (attribution envelope)
- Evidence: `test-evidence/{requirements-validator.txt, plan-stage-*.md, analyze-*.md, review-*.md}`

## Complexity Tracking

N/A — no complexity exceptions; the change adds no abstraction, service or store.

## Phase 1: Design Artifacts Summary

- `data-model.md` — 5 entities (integration re-measure record, stage gate reading, runtime root, attribution envelope, host fallback reading), invariants I-1…I-10
- `contracts/driver-process-obligations.contract.md` — DP-01…DP-12
- `contracts/attribution-envelope.contract.md` — AE-01…AE-06
- `quickstart.md` — 6 runnable scenarios (post-merge red, status gate missing, review base missing, U1 ambiguity, runtime records clean, envelope `run=`)
- `feature-ref.md` — FR→clause / SC→evidence map
- `research.md` — evidence digest (ai-harness findings, 113 observations) and design decisions