# Feature Detail: Implement Declared-Branch Traceability（实现声明分支追溯）

**Feature ID**: 118
**Name**: Implement Declared-Branch Traceability（实现声明分支追溯）
**Description**: implement 的 Completion Gate 新增一项「声明分支追溯」读数：实现相对 implement 入口基线新增的每个行为分支 MUST 可追溯到本特性 FR / 契约条款 / data-model 分支，不可追溯分支按 NEW test name 同样具名上送；派生由确定性检查器完成（候选枚举 + 锚存在性解析 + 计数），语义分类逐条记录理由；稳定优先——只增读数，既有完成条件、阶段序列、哨兵、退出码与状态机逐字不变。
**Status**: Ready for Review
**Created**: 2026-11-30
**Last Updated**: 2026-11-30

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 118（Implement Declared-Branch Traceability（实现声明分支追溯））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 118（Implement Declared-Branch Traceability（实现声明分支追溯））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Registered as a standalone Feature at the clarify checkpoint (2026-11-30, Mode A on line `118-implement-branch-traceability`). The brief lands ai-harness 100 REC-W1 (Declared-branch check at the implement gate) — every behavioral branch an implementation introduces must trace to a requirement, a contract clause or a data-model branch, and untraceable branches are named and escalated the same way as NEW test names — on this repository's implement-feature skill. The escape it closes is evidenced twice in ai-harness 100: a release-owned (shipped-equal) exemption the contract never declared (F2) and a residual-shell archive branch no artifact covered (F3). Feature 114's introspection coverage table deferred the item to the implement skill owner because implementing it in the driver would duplicate the command's Completion Gate; this Feature takes that deferral and therefore owns the obligation on the skill, not on the driver.

Scope: the implement-feature skill body and its installed mirror, a verification-record reading slot plus an entry-baseline row, a new deterministic declared-branch checker (source and mirror in the same batch) with guard/fixture tests, and a machine-readable inventory file under the run's `test-evidence/`. Stable-first containment: existing Completion Gate items, stage sequence, sentinels, exit codes, task status sigils, closure verdict and state machine stay byte-identical (FR-005 / FR-006).

## Latest Review

- **2026-11-30 — review**: four segments + Acceptance Reality Check, transition `Implemented → Ready for Review` allowed. Process: 0 P0 / 1 P1 / 4 P2 — settle-leg cross-line records (F1), GATE-1 comparison normalization (F2), status-digest wall-clock flake (F3), dirty-tree full-tier false reds (F4), three bash-mirror mode drifts invisible to `--check` (F5); report `review.md`, REC-118-01…06 registered. Artifact: pass, coverage 11/11, two P2 — the undefined "five-item allowed set" aggregate at `verification.md:84` and the stale `status: Planned` literal at `tasks.md:5`. Implementation: pass — range `3ebc4701f..d83829e5c`, smoke rerun exit 0 (`declared=89 traced=89 untraceable=0`), scope equals the declared allowed set, name-level zero new failures. Code: coverage receipt 207/24/183/0, gate allow (0 `blocking`, 0 `important`; 1 `suggestion`, 1 `nitpick`, 1 `praise`; legal skips ⇒ segment `not-evaluated`), record `code-review.md`; capture skipped on the framework-hat basis. ARC: checker `accept`, `final_path: pass=2` — agree; no fixed item.
- **2026-11-30 — implement stage**: all 22 tasks closed (Tests Mode ON; red-first evidence recorded before any implementation line). Landed: `scripts/python/declared-branch-check.py` (collect/derive, 0/1/2 exit codes) + its mirror, the implement-feature Step 0 entry-baseline capture and Step 8 declared-branch reading bullet, the verification-template `baseline_tree_clean` slot and pointer-only reading section, and ten fixture overlays with two new contract modules (12 guard/checker tests, all green). Self-application reading: `declared=89 traced=89 untraceable=0` (derive exit 0). Containment: changed-path set equals the five-item allowed set, edited sources additive-only inside their declared regions; marker-deletion drill red → exact restore → green. Name-level regression vs the pre-edit baseline: `LC_ALL=C comm -13` empty (one run-1 status-digest wall-clock flake attributed in `test-evidence/t022-flaky-attribution.txt`). Closure verdict `accept` (`final_path: pass=2`); full-tier suite run archived. Feature 118 `Planned → Implemented`.
- **2026-11-30 — analyze round 1 + repair**: analyze report landed with 22 findings (CRITICAL 0 / HIGH 3 / MEDIUM 15 / LOW 4). Repair round: the 3 confirmed HIGH and the mechanically fixable MEDIUM/LOW were repaired in place — B-01 「门址报告」 retired (`verification.md` is the sole escalation carrier), C-01 `justification` field added to DM-003/DM-004 and validated by C-107, E-01 T018 extended to run its contract-named guard legs (`test_allowed_set_drift_guard`, `test_existing_gate_literals_preserved`, `test_owner_single_declaration_and_mirror_parity`, `sync-mirrors.py --check`), plus C-02…C-07 / E-02…E-04 / F-01…F-07 mechanical closures and these registry stage records (G-01/G-02); residue rows left for `/speckit.implement`. Disposition record: `notes/analyze-round1-repair.md`. Status stays `Planned`.
- **2026-11-30 — checklist stage**: `checklists/requirements-quality-2026-11-30.md` landed — 39 dated requirement-quality items across nine sections (39/39 trace anchors; dimension tags complete), selfcheck and validator `ok` 0 error / 0 warning; the checklist does not advance the lifecycle. Status stays `Planned`.
- **2026-11-30 — tasks stage**: `tasks.md` landed — 22 dependency-ordered rows (Setup 3 / Foundational 9 / US1 3 / US2 2 / US3 2 / Polish 3), Tests Mode ON (Constitution Principle IV), the 27 contract clauses claimed exactly once across T013–T019/T021, 8 FR / 7 SC mapped; `validate-tasks.py` PASS 0 error / 0 warning; `pre-analyze --stage tasks` `decision=pass` 0 error / 19 expected missing-path advisories (checker/tests/fixtures land at implement); decomposition `proceed`. Status stays `Planned`.
- **2026-11-30 — plan stage**: `plan.md` + Phase 1 artifacts landed — `research.md` (findings F-1…F-8, decisions D-1…D-7), `data-model.md` (6 entities DM-001…DM-006, 10 invariants, plan-fixed `DM-NNN` anchor grammar), `contracts/` ×3 (27 clauses: checker interface C-101…C-112, gate reading C-201…C-207, containment C-301…C-308), `quickstart.md` (8 implementation-time scenarios + 2 plan-time sanity checks), `feature-ref.md`. Constitution Check renders all 24 principles Pass; Decision Tensions T-001/T-002 recorded; Execution Premises EP-001…EP-006 all `verified`; `Dependency set: none`. Pre-analyze `--stage plan`: `decision=pass`, 0 error / 6 expected missing-path advisories (the pre-audit capture read 5; checker/tests land at implement). Requirements Runtime-Stack `Premises` cells reconciled from descriptive text to EP ids (in-passing correction, validator re-run `status: ok`). Same-author scoring delegated to fresh-context read-only subagents. Feature 118 `Draft → Planned`.
- **2026-11-30 — clarify stage**: Feature 118 created and bound as a standalone Feature (`Draft`); five adjudications recorded in `requirements.md` § Clarifications (QA-1…QA-5): standalone binding (114's deferral names the implement-skill owner), the entry-baseline carrier (commit SHA + working-tree cleanliness captured by implement Step 0 into `verification.md`; the driver state-spine E2 row is a test-budget reading, not the tree baseline), the deterministic-checker mechanism (candidate enumeration + per-candidate recorded classification; the containment class was extended in A-01/FR-005 and RS-004), existence-based anchor resolution plus a per-row anchor–branch justification, and the inventory evidence file (`test-evidence/`) with the reading in `verification.md`. Validator `status: ok` (0 error / 0 warning; 170 lines / 15 definition rows). Coverage scan ran on artifacts authored by a different stage executor (gate not fired); see the clarify stage receipt for the full report.

## Key Changes

1. The implement-feature skill gains one new Completion Gate reading — the declared-branch inventory derived from the implement entry baseline to the current tree, with per-row position, one-line behavior, new/moved classification and at least one traceable anchor.
2. Untraceable branches are named and escalated in the same shape as NEW test names (position + reason + unresolvable anchor), counted in `untraceable`, and fail the gate item when a `## Completion Gate` section exists.
3. A deterministic declared-branch checker enumerates candidates from the baseline diff, resolves anchors by existence (FR definitions, contract-clause grammar, data-model identifiers), validates that every candidate carries a recorded classification, and emits the three counts; the skill body declares the obligation once and other carriers only point at it.
4. The reading and its untraceable list land in `verification.md`; the machine-readable inventory lands under the run's `test-evidence/`; the entry baseline (commit SHA + working-tree cleanliness) is captured at Step 0.
5. Stable-first containment: the allowed product classes are machine-derived and guard-pinned; everything outside them (existing gate items, stage sequence, sentinels, exit codes, sigils, closure verdict, state machine) stays byte-identical.

## Implementation Notes

- Anchor resolution is existence-based by design: it keeps the counts deterministic (SC-003) and testable (SC-001); the semantic link is carried by a per-row justification a reviewer can challenge — an existence hit is not expression evidence.
- The entry baseline is a new capture, not an existing one: the driver state-spine `baseline`/E2 row is the test-budget reading and MUST NOT be used as the tree reference (A-04).
- The inventory and the reading share one checker; the plan fixes its placement, its interface (script interface contract: `-h`/`--version` with no side effects) and the inventory file format.
- Test-first fixtures seed synthetic trees (a branch without an anchor; the same branch with an anchor) so the red/green phases of SC-001 run automatically through the single test entry `scripts/bash/run-tests.sh`.
- No new store root, no new dispatch/report mechanism, no third-party dependency; the checker is first-party and its source and mirror land in the same batch.

## Future Evolution Suggestions

- After several real implement runs, measure whether per-candidate classification reasons are contested at review; if not, consider folding the justification into the anchor grammar.
- Consider extending the reading to behavior-modified existing branches (explicitly out of scope here) once the new-branch reading has live evidence.

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/118-implement-branch-traceability.md`
- Specification: `.specify/specs/118-implement-branch-traceability/requirements.md`
- Quality Checklist: `.specify/specs/118-implement-branch-traceability/checklists/requirements.md`
- Evidence source (external, not a runtime dependency): ai-harness `.ah/specs/100-migrate-skill-prefix/review.md` §3 F2/F3, §5.3 REC-W1
- Deferral record: `.specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md` (100 REC-W1 → implement skill owner)

## Related Specifications/Requirements

- Specification: `.specify/specs/118-implement-branch-traceability/requirements.md`
  Quality Checklist: `.specify/specs/118-implement-branch-traceability/checklists/requirements.md`
- Deferral origin: Feature 114 Driver Stability Hardening (`.specify/features/114-driver-stability-hardening.md`) — its introspection coverage table defers 100 REC-W1 to the implement skill owner; this Feature takes that deferral without amending 114's scope or status.

## Status Tracking

- **Draft**: requirements 118 is bound and `/speckit.clarify` completed. (2026-11-30)
- **Planned**: plan/design artifacts exist for the bound spec and the Constitution Check has no unjustified Fail rows. (2026-11-30: plan.md + research.md + data-model.md + contracts ×3 + quickstart.md + feature-ref.md + tasks.md (22 rows) + dated requirements-quality checklist; 24/24 principles Pass; pre-analyze `--stage plan` pass 0 error / 6 advisories, `--stage tasks` pass 0 error / 19 advisories)
- **Implemented**: tasks are closed, the declared-branch reading is self-applied with `untraceable = 0`, and every `final`-path criterion is `pass`. (2026-11-30: 22/22 tasks closed; reading `declared=89 traced=89 untraceable=0`; final-path SC-001/SC-002 `pass`; closure verdict `accept`)
- **Blocked**: tasks are closed and at least one `final`-path criterion is not `pass`.
- **Ready for Review**: review evidence exists and the current code-review record has no `blocking` entry. (current — 2026-11-30: four segments + ARC; `review.md` + `code-review.md` landed; code record 0 `blocking` / 0 `important`; checker `accept`, `final_path: pass=2`; process 1 P1 / 4 P2 and artifact 2 P2 carried without gating)
- **Sealed**: review concluded with zero unhandled P0, acceptance records complete, and merge-back done when slices exist.
- **Completed** (legacy — closed for new work): historical terminal record only; not used for this feature.
