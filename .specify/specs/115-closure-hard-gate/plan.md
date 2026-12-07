# Implementation Plan: Closure Hard Gate — 闭合硬门（implement 收尾对将被闭合的确切树运行 closure 判定并把载荷写入阶段证据）

**Branch**: `115-closure-hard-gate` | **Date**: 2026-11-30 | **Spec**: `.specify/specs/115-closure-hard-gate/requirements.md`
**Requirement → Feature**: `115-closure-hard-gate` → Feature 115 Closure Hard Gate（闭合硬门）
**Input**: The 6-FR / 6-SC requirements specification, its evidence-anchor table (REC-114-01 / REC-113-01, Feature 114 review F1/A1/A3/I2, Feature 113 review REC-113-01), and the existing owner surfaces cited by pointer (`shared/workflow/acceptance-hardening.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`, the unchanged engine `scripts/python/closure-acceptance-check.py`).

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

Turn the implement close-out into a **record-based hard gate** without changing any judgement semantics. Before either status carrier is written `Implemented` and before `IMPLEMENT-DONE` is emitted, the dispatched implement stage must run the existing deterministic closure checker on the exact tree being closed and persist its complete payload through `--json-out` to the fixed file `closure-verdict.json` in the stage evidence directory; a `block` verdict forbids both the flip and the completion signal. The driver's implement U4 verification gains two independent readings — the persisted payload and an independent re-run on the implement close-out commit — and fails the stage when either is missing, non-`accept`, or the two verdicts disagree. The obligation is defined once in `shared/workflow/acceptance-hardening.md` § Feature Status; the driver reference carries the U4 procedure plus a pointer; the implement command and skill surfaces each gain one pointer line; one new contract-test module guards the clauses, the single definition, the byte-identity boundary and the declared change-set fan-out. No script, sentinel, exit code, verdict, reason set, state transition, stage sequence, watcher, ARC or seal judgement changes.

## Technical Context

**Language/Version**: Markdown for the owner/driver documents and the command/skill pointer lines; CPython `>= 3.8` stdlib for the new contract-test module (measured interpreter CPython 3.11 on this host); no new dependency — `pyproject.toml` `requires-python` unchanged.
**Primary Dependencies**: existing, unchanged — `scripts/python/closure-acceptance-check.py` (consumed through its declared surface), `scripts/python/sync-mirrors.py`, `scripts/python/regen-command-copies.py`, `scripts/bash/run-tests.sh`, pytest.
**Storage**: no new store. The only new runtime artifact is `EVIDENCE_DIR/closure-verdict.json` — per-close-out evidence inside the existing stage evidence directory (per-entry file, fixed name; `EVIDENCE_DIR` is defined by the driver skeleton at `stage-prompts.md:20`). Plan-stage scratch and payload demonstrations live under the sanctioned ignored root `.specify/.tmp/plan-115-quickstart/`.
**Testing**: single entry `bash scripts/bash/run-tests.sh` (parallel default). New module `tests/contract/test_closure_hard_gate.py`, authored red-first. The existing determination-surface tests are judged by failed name against a baseline frozen once at implement entry (EP-007 fallback); the plan-stage targeted reading is 16 pre-existing failed names / 138 passed (`test-evidence/plan-baseline-closure-run.txt`), with both pre-existing causes classified in `research.md` M-18.
**Target Platform**: any host that runs the SDD driver (POSIX bash + CPython `>= 3.8`); no OS-specific behavior introduced.
**Project Type**: framework source change — two owner/driver documents, two pointer lines on existing consumption surfaces, one contract-test module, and their generated mirrors/copies.
**Performance Goals**: no runtime-cost change beyond one checker invocation at implement close-out (already required on the manual path) and one U4 re-run; the new test module joins the existing parallel suite.
**Constraints**: zero script change (engine, mirrors, copy regeneration, runner); sentinel declaration, exit codes, verdict / reason set, four conditions, four transitions, stage sequence, watcher, ARC and seal frozen (C-201 / C-205); declared fan-out only (C-204); single definition (C-203).
**Scale/Scope**: 4 edited files (2 source documents + 2 pointer surfaces), 1 new test module, 7 generated mirrors/copies (per § Mirror Obligations), 6 FR / 6 SC.

**Stage execution record (concurrency obligation)**: `requested=2`, `effective=2`, `effective_reason=none` — both values equal `min(slot_cap 6, round ceiling 2, remaining budget)`, so no degradation applied. Measured intervals (UTC epoch seconds, from dispatch timestamps and each dispatch's reported duration): the read-only exploration unit `[1796028233, 1796028382]`; the same-author verification wave — two disjoint read-only scopes — `[1796028851, 1796028921]` and `[1796028869, 1796028921]`, max overlap 2. The authoring chain (research → plan fill → Phase 1 artifacts → registry update → verification) is dependency-ordered and ran serially under reason code `dependency-edge`; its predecessor completions are `research.md` (M-01…M-22), `plan.md` (this fill), the six Phase 1 artifacts on disk, and the two status-carrier writes. Replayable partition rule: `decompose-plan-v1`.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

Rendered by enumerating every `### <numeral>. <name>` heading of `.specify/constitution.md` (v1.21.0) in file order; annotations carried verbatim (none in this roster's headings).

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | Every clause in `contracts/` cites an FR; `feature-ref.md` maps FR-001…FR-006 and SC-001…SC-006 with no orphan. |
| II | Feature-Centric Development | ✅ Pass | Feature 115 row advanced `Draft → Planned` and the detail's Key Changes / Latest Review updated; no feature added, merged or split beyond 115 (registered at clarify). |
| III | Intent-Driven Development | ✅ Pass | The requirements' intent (record-based gate, stability first) is the § Summary shape; D-1…D-8 in `research.md` record each design choice with its rejected alternative. |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | FR-005's guard module is authored red-first (C-206); every FR has a clause and a named test in `contracts/`. |
| V | AI Agent Integration Standards | ✅ Pass | No `AGENT_CONFIG` / tier change; the driver change is prompt instruction text only. |
| VI | Continuous Quality & Observability | ✅ Pass | The feature adds the missing close-out observation (persisted verdict payload); C-202's module set carries the Acceptance Reality Check's composition guard (`test_acceptance_review_composition.py`) in the name-level comparison; baselines are name-level, never fixed counts (EP-008). |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | This plan lands `Planned` only; the four conditions / four transitions stay untouched (C-102); no status regression (`Draft → Planned`). |
| VIII | Code as the Single Source of Truth | ✅ Pass | Engine behavior read from its code and `--help` (M-01/M-02), not from prose; every premise is measured (EP-001…EP-008). |
| IX | Framework Scope Discipline | ✅ Pass | No script, runtime or service added; the gate is a reading/evidence obligation in existing surfaces (FR-006, C-205). |
| X | Documentation Naming & Location Conventions | ✅ Pass | Edits land in existing registered locations; the spec set follows the standard artifact names; no new reserved filename. |
| XI | Dogfooding | ✅ Pass | Mechanism fix, not instance: the gate lands in the owner/driver/template mechanism surfaces every later line reads; 114's instance fix (`a89d64114`) already closed the instance. |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses the checker, `sync-mirrors.py`, `regen-command-copies.py` and `run-tests.sh`; no new script or Tool record needed. |
| XIII | Better-Harness Orientation | ✅ Pass | Strengthens Change Validation and Reliable Delivery: the close-out reading is recorded and independently re-read. |
| XIV | One Source of Truth | ✅ Pass | The obligation is defined once in the owner subsection; the driver carries procedure; consumption surfaces carry one-line pointers (C-109, C-203). |
| XV | User-Facing Comprehension | ✅ Pass | C-108 binds every U4 failure to name the missing item or holding reading plus the payload pointer; the owner prose carries the same naming duty (C-101's four elements are stated in plain sentences). |
| XVI | Fast Fail | ✅ Pass | `block` stops the close-out with an explicit anomaly line and no flip/signal (C-104); the one falsified premise (EP-007) is surfaced with a decided disposition, not silently repaired. |
| XVII | Directory Governance | ✅ Pass | No new directory; payload demonstrations use the sanctioned ignored `.specify/.tmp/` root; evidence lands in the existing `test-evidence/`. |
| XVIII | Grounded Naming | ✅ Pass | The file name is mandated verbatim by the requirements' Shared Strings (`closure-verdict.json` = STR-004); the owner section title and the `**阶段增补读数（115）**` paragraph imitate their 114 siblings; no name is self-chosen. |
| XIX | Self-Explanatory Structure | ✅ Pass | The rule lands where its reader is: the flip reader in § Feature Status, the U4 reader in § Independent Verification, the command user at the pointer line. |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | One new module through the parallel default runner; middle stages stay on the targeted set; no suite-wide cost added (C-206). |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | No script edited; the engine's declared surface is consumed as-is (C-201). |
| XXII | Re-Anchoring | ✅ Pass | Stage briefs keep the anchor/rules; this plan adds no dispatch, checkpoint or watcher machinery. |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | AI-written change; review reads the merged git history per `.specify/workflow/git.md`; no PR flow introduced. |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | This feature edits no surface marker, registration or facing: both pointer surfaces keep their current classification and the driver reference keeps its existing one; C-204's declared fan-out classes (with C-205's derivation equality) cover every touched path, and no classification file is in them. |

**Gates Status**: ✅ All gates pass; no Complexity Tracking rows.

**Re-check after Phase 1**: 2026-11-30 — design artefacts (`data-model.md`, `contracts/hard-gate-obligations.contract.md`, `contracts/stability-boundary.contract.md`, `quickstart.md`, `feature-ref.md`) landed; the table above re-read against them, no row changed. Same-author scoring was delegated to fresh-context read-only subagents (`research.md` § Design decisions D-1…D-8 provide the evidence anchors; verdict of the delegated pass recorded at backfill in § Phase 1: Design Artifacts Summary).

## Post-Tasks Mechanism Sync（设计记录同步，repair7 / 2026-12-07）

本节把 tasks 之后落地的三处机制变更回写进设计记录；`plan.md` 在 implement 切片内是只读面，这三处变更原先只存在于守卫模块与证据中（review 第 1 轮 P1-a）。本节只记录**已落地**的形态，判据与阈值仍归各自 owner，本节不复述。

1. **读数身份行（reading identity）**——`EVIDENCE_DIR/stage-evidence-index.md` 新增 `CLOSURE_READING_COMMIT=<40-hex>` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT` / `closure_reading_*` 读数块，命名被测量的候选树；`verification.md` 因此不写 `post_change_commit`（该文件是被描述树的一部分，不能命名自身提交）。条款 authority：C-105 / C-106；判据 owner：SC-002。
2. **`HARD_GATE_END_SHA` 的两段取值与重写义务**——implement 阶段以最后一次内容提交写入收尾前值（前哨读数用），驱动 U4 在收尾提交落账后 MUST 把它重写为收尾提交本身（判定读数用）。该行缺失即守卫响亮失败，MUST NOT 退化为 `base..HEAD`。条款 authority：C-204 / C-107 要素 (6)；判据 owner：SC-005。
3. **包含性守卫的有界化与 `end` 绑定**——包含性主张恰以 `base..end` 闭区间为全部判定范围，`end` 之后的提交不受本门约束（用户裁定 2026-12-07，尾段断言整体移除）；同时守卫断言 `end^` 逐字等于 `CLOSURE_READING_COMMIT`、且 `end` 提交携带载荷 / 阶段证据索引 / 两状态载体（N-02 合取）。条款 authority：C-204；判据 owner：SC-005。

`grep -c CLOSURE_READING plan.md` 与 `grep -c HARD_GATE plan.md` 自本节起非零——设计记录与守卫形态不再漂移。

## Decision Tensions

N/A — 四类承重触发均不成立，逐项理由如下（门槛 owner：`.specify/shared/guidelines/decision-tension.md` § 承重门槛）。
- **不可逆**：全部改动为文档文本、指针行与一个测试模块；单次 `git revert` 可完整回退，无数据迁移、无格式升级；载荷文件是每次收尾的证据，不是需迁移的状态。
- **跨团队**：改动限于本仓的框架 owner/驱动文档与测试；不改变任何对外命令面、接口或他人依赖的契约。
- **高爆炸半径**：FR-006 / C-205 的稳定边界把影响限制在读数、证据与指针；判定引擎、哨兵、退出码、verdict/理由集、四条件/四转换、阶段序列、watcher、ARC 与 seal 均不变。
- **与宪法原则相关**：本特性实现既有原则（XIV 指针纪律、XVI 快速失败），不新增或改写任何宪法 MUST。

「读数义务而非第五条件」这一取舍已由 requirements 裁决（FR-002 / A-01），本计划不重新开启。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/115-closure-hard-gate/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — measurements + design decisions
├── data-model.md        # Phase 1 output — entities and invariants
├── quickstart.md        # Phase 1 output — runnable + pinned scenarios
├── contracts/           # Phase 1 output — hard-gate-obligations + stability-boundary
├── feature-ref.md       # Phase 1 output — Feature binding + FR/SC traceability
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/workflow/acceptance-hardening.md                        # edited: new § Feature Status subsection (the obligation owner, FR-002)
skills/external/sdd-loop-driver/references/stage-prompts.md    # edited: § Independent Verification 115 U4 readings (FR-003)
templates/commands/implement.md                                # edited: one-line pointer (FR-004)
skills/internal/implement-feature/SKILL.md                     # edited: one-line pointer (FR-004)
tests/contract/test_closure_hard_gate.py                       # NEW: guard module (FR-005)
.specify/specs/115-closure-hard-gate/                          # this spec: plan set + test evidence (all stages)
.specify/features.md                                           # status carrier: Draft → Planned (implement lands Implemented)
.specify/features/115-closure-hard-gate.md                     # detail: Status / Latest Review / Key Changes
```

Generated, never hand-edited (see § Mirror Obligations): `.specify/shared/workflow/acceptance-hardening.md`, `.specify/skills/sdd-loop-driver/references/stage-prompts.md`, `.specify/skills/internal/implement-feature/SKILL.md`, and the four per-tool copies of `speckit.implement`.

**Structure Decision**: extends two existing framework source documents and two existing consumption surfaces **in place** — no new top-level directory, no new skill, command or script. Under the Two Hats rule the source edits ride `sync-mirrors.py` / `regen-command-copies.py` into `.specify/` and the per-tool command trees; the only new runtime artifact is the per-run payload `EVIDENCE_DIR/closure-verdict.json`, which lives inside the stage evidence directory the driver already defines (`stage-prompts.md:20`) and is evidence, not a store.

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` (pair `shared/ → .specify/shared/`, `sync-mirrors.py`) | `python3 scripts/python/sync-mirrors.py --check` judged against the baseline measured 2026-11-30 (`test-evidence/plan-mirror-baseline.txt`: all pairs byte-identical) — criterion is **no NEW drift** on `shared/` |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` (pair `skills/external/ → .specify/skills/`, `sync-mirrors.py`) | same `--check` run — no NEW drift on `skills/external/` |
| `templates/commands/implement.md` | `.claude/commands/speckit.implement.md`; `.github/prompts/speckit.implement.prompt.md`; `.qoder/commands/speckit.implement.md`; `.opencode/command/speckit.implement.md` — per-tool copies via `regen-command-copies.py`; NO `.specify/templates/commands/` mirror (retired) | `python3 scripts/python/regen-command-copies.py --check` against the baseline measured 2026-11-30 (`test-evidence/plan-command-copies-baseline.txt`: all copies match) — no NEW drift; regenerated copies contain the pointer line |
| `skills/internal/implement-feature/SKILL.md` | `.specify/skills/internal/implement-feature/SKILL.md` (pair `skills/internal/ → .specify/skills/internal/`, `sync-mirrors.py`) | same `--check` run — no NEW drift on `skills/internal/` |

**Baseline reference**: the clean readings above were taken on this worktree at the clarify close-out commit `6a8757bea6fc619dc914fc9fcb9267b554b23198` (2026-11-30T08:50Z; `git diff --name-only 6a8757bea..HEAD` empty at measurement). The implement close-out re-run uses this recorded reference for the "no NEW drift" judgement; a drifted pair is named, never silently republished.

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | The engine's `--json-out` persists the same payload object the run reports (`verdict`, `reasons`, `waived`, `final_path`, `completion_conditions`, `claimed_status`, …) and writes only through that declared flag. | Engine source `scripts/python/closure-acceptance-check.py:1465-1481,1665-1666`; executed runs in `test-evidence/plan-engine-contract.txt` (research M-02…M-05) | verified | — |
| EP-002 | `EVIDENCE_DIR` is already defined by the driver skeleton as the stage evidence directory; the payload location needs no new vocabulary. | `skills/external/sdd-loop-driver/references/stage-prompts.md:20` (research M-06) | verified | — |
| EP-003 | Both edited source documents have byte-identical `.specify/` mirrors managed by `sync-mirrors.py`; the baseline is clean on 2026-11-30. | `test-evidence/plan-mirror-baseline.txt` (research M-14) | verified | — |
| EP-004 | `templates/commands/implement.md` has exactly four generated per-tool copies, all matching at baseline; `.specify/templates/commands/` is retired. | `test-evidence/plan-command-copies-baseline.txt` (research M-13) | verified | — |
| EP-005 | Existing guards over the two edited documents pin structural properties that additive edits preserve: exactly three tables whose header cells are `Column` and `Content`, no added 2-cell status rows, `四条件同时成立` retained, `三条件同时成立` absent, and no whole-file hash or H2 heading-list pin on either document. | `test_acceptance_schema_ownership.py:108-112,355-388`; `test_gate_wiring_081.py:137-145`; `test_sdd_loop_driver_wrapup_accounting.py:77-89` (research M-09/M-10) | verified | — |
| EP-006 | The accept / block / input-defect readings required by the quickstart and the new contract test are reproducible today with existing fixtures and the unchanged engine. | Executed runs (research M-03/M-04/M-05, M-19); `test-evidence/plan-engine-contract.txt` | verified | — |
| EP-007 | The closure-surface contract tests named by SC-003 pass in this environment, as requirements RS-001's pin ("现存且通过（实测）") states. | **falsified** by the plan-stage reading: 16 pre-existing failed names / 138 passed (`test-evidence/plan-baseline-closure-run.txt`, names in `plan-baseline-closure-names.txt`; causes classified in research M-18: 7 stale audit-fixture registry paths + 9 host-dependent loop-state start-token fixtures) | falsified | fallback |
| EP-008 | The full-suite failed-name set is environment-sensitive; the baseline must be frozen once at implement entry and compared by name, never as a fixed count. | Feature 114 precedent (229/236/220 names, 2026-11-28); research M-21; 114 `verification.md` F-1 ("zero NEW failed names vs the 222-name baseline") | verified | — |

**EP-007's fallback (C-202)**: SC-003's own measurement instrument — the frozen failed-name baseline plus `--names-out` name-level comparison — is the operative criterion; "absolute green" is unattainable here without repairing pre-existing test/fixture drift, which FR-006 (zero engine change) and SC-005 (declared fan-out only; no edits to existing tests/fixtures) forbid. The frozen baseline file, its pre-existing names and both cause classes MUST be disclosed in `verification.md`.

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `114`: `.specify/features/114-driver-stability-hardening.md`, `.specify/specs/114-driver-stability-hardening/verification.md`
- `113`: `.specify/features/113-surface-interface-classification.md`, `.specify/specs/113-surface-interface-classification/verification.md`
- `081`: `.specify/features/081-acceptance-hardening.md`, `.specify/specs/081-acceptance-hardening/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | Extraction set empty (measured 2026-11-30): Feature 114 carries 7/7 `SC-NNN_status=pass`, Feature 113 6/6 pass, Feature 081 9/9 pass (ladder fields empty), and none of the three detail files carries a `## Deferred` section — nothing is inherited. Feature 007 is not declared: its spec directory has no `verification.md` and no detail `## Deferred` section (research M-17), so it offers no extraction source; the implement surface it delivered is guarded by `test_gate_wiring_081.py`. |

## Complexity Tracking

N/A — no constitution violations; the change adds no abstraction, service, store or script.

## Phase 1: Design Artifacts Summary

*Backfilled after the artifacts landed (summarize after, not before).*

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Research (Phase 0) | `research.md` | 22 measurements (M-01…M-22), 8 design decisions (D-1…D-8); findings inlined decision table + premise checks + 4 surfaced anomalies |
| Data model | `data-model.md` | 7 entities (E-1…E-7: payload, fixed location, execution-side reading, U4 reading, obligation entry, pointer edge, declared change-set), 12 invariants (I-1…I-12) |
| Contracts | `contracts/` | 2 files — `hard-gate-obligations.contract.md` (C-101…C-112; FR-001…FR-004, FR-006, A-04) and `stability-boundary.contract.md` (C-201…C-208; FR-004…FR-006, SC-001…SC-006); 20 clauses total, with every clause citing its source FR |
| Quickstart | `quickstart.md` | 6 scenarios (S-1…S-6) + teardown; executed with verbatim transcripts: S-1 (accept, exit 0), S-2 (block, exit 1), S-3 (input defect, exit 2), S-5 (mirror/copy baseline, exit 0), teardown; pinned by contract test with premises: S-4 (U4 procedure), S-6 (containment guard) |
| Feature reference | `feature-ref.md` | 51 lines; 6 Feature-Key-Change → delivery rows; FR-001…FR-006 → clause → test; SC-001…SC-006 → evidence |

**Drift from the Phase 0 expectation**: none in artifact inventory. One correction pass was applied from the deterministic gates and the delegated same-author audit: the driver mirror path corrected to `.specify/skills/sdd-loop-driver/…` (the pair is `skills/external → .specify/skills`); the EP-005 cell's escaped pipe removed (pre-analyze input error); quickstart outputs made transcript-faithful (`plan-payload-projections.txt` added); S-4's checkout step replaced by a non-mutating re-run note; C-202 and feature-ref now name the Acceptance Reality Check's guard module explicitly; C-204 records SC-005's "恰为" reading; C-205 carries its FR tags.

**Same-author delegated verification (objective-analysis gate)**: the condition held (this run's design artifacts were authored in-session), so detection was delegated to two fresh-context read-only subagents with disjoint scopes, the condition named in both briefs, and premises machine-derived (24 constitution principles; 12 (C-101…C-112) / 8 (C-201…C-208) clauses; measured artifact line counts). Scope A (Constitution Check scoring, 24 rows): 21 `pass`; 1 `fail` (principle VI, propagation = the new guard module) whose premise was **rebutted on verification** — the ARC composition guard `test_acceptance_review_composition.py` is inside C-202's module list — with the visibility gap repaired by naming the mapping; 2 `partial` rows carried propagation `none` and are recorded as observations (XXII's cited S-4 issue was already corrected before the audit returned; XV is bound by C-108's naming duty). Scope B (contract/quickstart/traceability quality): 0 deliberation-marker hits; plan integrity 1 heading / stamp present / 0 placeholders; its traceability claim that four test names are absent from `feature-ref.md` was **rebutted by direct count** (each appears once); its non-pass findings were repaired (F-1 emphasis removed, F-2 baseline reference recorded, F-3 outputs made verbatim, F-4 fixture premise corrected) or recorded as the C-204 reading (F-5). **Downgrade rate**: of the 4 top-tier (non-pass, propagation-naming) findings, 2 were rebutted by re-measurement and 2 repaired; no gate failure survives. Anomalies from both audits are disclosed in this run's receipt.