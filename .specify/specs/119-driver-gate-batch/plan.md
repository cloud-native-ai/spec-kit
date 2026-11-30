# Implementation Plan: Driver Gate Batch — 驱动门批

**Branch**: `119-driver-gate-batch` | **Date**: 2026-11-30 | **Spec**: `.specify/specs/119-driver-gate-batch/requirements.md`
**Requirement → Feature**: `119-driver-gate-batch` → Feature 119 Driver Gate Batch（驱动门批）
**Input**: The 22-FR / 8-SC requirements spec (five named gate obligations from 114's introspection deferrals: REC-068-01/03, REC-080-04, REC-084-14, REC-086-C1), the gate owners it cites (`efficiency-model.md` §2/§6, `stage-prompts.md` § Independent Verification / § Test Budget Blocks / § U5, `dispatch-recipes.md` § 阶段子代理预算与分段, `checkpoint-protocol.md`), and a five-domain read-only codebase research pass (R1–R5, Phase 0 below).

## Summary

Land five stability-first obligations on the SDD loop driver as one batch: (1) a plan/tasks `clause-form` ADVISORY in `pre-analyze-check.py` for `md-none` / zero-extractable-clause contracts, with the check name and severity declared once in the gate roster and two named, never-auto-applied escalation conditions; (2) a document-only TDD segment-splitting rule in `dispatch-recipes.md`; (3) two verifier-dispatch death readings (wall-clock cap, N events without verdict) in `stage-prompts.md` that enter the existing U5 stop actions directly (stalled spine + four-element handoff, no stage retry consumed, no Registry transition) and fall back to direct re-read recording the owner's base literal [[STR-002]] with the cause in the driver's own dispatch row, **never killing a process**; (4) an append-only `authorizations` sequence in the existing test-budget fence, judged by the audit at the latest entry, with the legacy single value read as one implicit authorization; (5) a required `recurrence:` counter on checkpoint observations with promote/park dispositions at ≥2. Four driver references, two engine scripts and one declaration change; every other surface is reading-only containment.

## Technical Context

**Language/Version**: Markdown for the four driver references; CPython >= 3.8 stdlib for the two gate engines (`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`, `audit-test-budget.py`) and all tests — `pyproject.toml` `requires-python = ">=3.8"`, zero new third-party dependencies
**Primary Dependencies**: `scripts/python/clause_extract.py` (the single clause-form implementation), `scripts/python/declaration_reader.py` (roster read entry), the existing gate engines, `scripts/bash/run-tests.sh` (parallel default; `--names-out` name-level readings), `scripts/python/sync-mirrors.py` (mirror check/write), `pytest`
**Storage**: no new store. Budget authorizations append as `kind: authorizations` JSON lines inside the existing `<!-- test-budget:begin/end -->` fence of the line state spine; verifier-dispatch readings append as `row_type: verifier-dispatch` rows in the existing E3 `<stage>.jsonl` under `test-evidence/`; recurrence dispositions reuse `.specify/register.md` (hand-maintained rows; mixed id families; new ids follow `<PREFIX>-<feature>-NN`) and `.specify/todo/` (park store); observation entries live in checkpoint files
**Testing**: `scripts/bash/run-tests.sh` is the only entry (this worktree: `SPECKIT_PYTHON=/usr/local/bin/python3`); new unit/contract/integration tests + seeded fixtures; named guard suites stay byte-identical to baseline `1d6a6a8e9`; closure compares failed TEST IDs by name against a frozen `--names-out` baseline
**Target Platform**: this repository's framework sources (distributed via publish → install → init) and any client project running the driver; engine paths resolve by the existing upward walk, so each physical copy reads its own layer
**Project Type**: framework source batch — four references + two engine scripts + one declaration, plus tests and fixtures
**Performance Goals**: N/A — no runtime performance target; the gate ③ wall-clock cap (10–15 minutes) is a verifier-dispatch death reading owned by `stage-prompts.md`, not a performance goal of this feature
**Constraints**: stability containment per FR-021/SC-008; `loop-state.py` and its contract test byte-identical; watcher verdict/exit codes, the § U5 stage deadline and retry cap (values owned there), stage sequence/sentinels, decomposition/fast-lane, closed slot set and existing check severities unchanged; NO kill/terminate; `--strict` must not escalate `clause-form`; zero new `scan-confirmation-gates.py` blocking hits (the pinned running total stays with its owner guard); legacy fixture verdicts unchanged
**Scale/Scope**: 22 FR / 8 SC / 5 gates; 7 edited framework files + their generated mirrors; 5 Phase 1 artifacts; new tests across unit / contract / integration plus seeded fixtures

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md`):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | This feature rides requirements → plan → tasks → implement; every FR/SC traced in `feature-ref.md` |
| II | Feature-Centric Development | ✅ Pass | Feature 119 registered (clarify) and advanced `Draft → Planned` with its detail updated in this run |
| III | Intent-Driven Development | ✅ Pass | Five gates map 1:1 to named review recommendations; assumptions and adjudications recorded in `requirements.md` |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | Contracts `C-101…C-608` authorize behavior; each gate has a red-first test row (FR-022); TDD order referenced by pointer, never restated |
| V | AI Agent Integration Standards | ✅ Pass | No agent roster/tier change; agent templates untouched (FR-007) |
| VI | Continuous Quality & Observability | ✅ Pass | Additive readings (findings, dispatch rows, authorization lines, recurrence) make the driver observable; no symptom suppression |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | Workflow gates unchanged; Feature Index and detail updated; no stage-sequence or sentinel change |
| VIII | Code as the Single Source of Truth | ✅ Pass | Design re-measured against code (R1–R5); actual engine paths and current predicates pinned, not remembered |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | Additive readings/docs only; existing stores reused; no runtime, scheduler or second ledger |
| X | Documentation Naming & Location Conventions | ✅ Pass | Standard spec artifact names; no reserved filename reused |
| XI | Dogfooding (Self-Application) | ✅ Pass | Framework hat named; fixes land in framework sources and ride the mirror flow, never hand-edited `.specify` copies |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | Reuses `clause_extract`, `declaration_reader`, `run-tests.sh`, `sync-mirrors.py`, `register.md`, `.specify/todo/` |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | Strengthens Controlled Execution and Learning Capture; evidence-state claims stay observed, never assumed |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | One owner per new fact: roster (name/severity), `efficiency-model.md` §6.6 (E1/E2), U4 paragraph (readings/values), protocol section (observation identity), contracts reference by pointer |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | Advisory messages and stop reports name file/form/count and point to the owner paragraph; contracts carry context |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | The batch itself hardens fast-fail surfaces; Phase 0 anomaly triage recorded (path corrections disclosed; numeral reading adjudicated) |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | No new directory; fixtures and tests land in existing trees |
| XVIII | Grounded Naming | ✅ Pass | Names carry recorded sources: `clause-form`, `authorizations`, `recurrence:`, E1/E2 from requirements |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | Each rule lands where its reader acts: roster, U4 section, protocol owner; the plan adds no new navigation layer |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | New tests join targeted sets; runner parallel default reused; no suite-wide cost added |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | Both edited engines keep `-h/--help`/`--version` and their option rejection; no new undeclared option |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | Checkpoint direction audit unchanged; stage briefs keep the anchor/RULES reload |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | AI-authored change rides the declared trunk flow and AI review; no PR flow introduced |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | No command/skill facing change; the driver skill stays external, the gate engines stay machine-facing |

**Gates Status**: ✅ All gates pass — no Fail or Partial rows; `## Complexity Tracking` is N/A.

**Re-check after Phase 1**: 2026-11-30 — same-author condition held; detection was split across two fresh-context read-only subagents (Constitution Check; Post-Generation Quality Gate), never validated by the author. The principle roster re-derived exactly (24 headings, same order). Four of the plan's first-pass verdicts were surfaced as Partial and resolved by this run's edits: II (feature status advanced `Draft → Planned` in this same run), VI (the verifier-dispatch carrier is generalized beyond the audit's E3 member set so implement is covered), XIV (§ U5 numerals de-duplicated to pointers; § 6.4 gains a pointer-shaped strict exemption), XVI (FR-021's stale count repaired in the spec). T-001's poles and discriminating evidence were rewritten to satisfy the admissibility criterion that both poles cannot be jointly satisfied; FR-011 gained its behavioral clause (C-313). Final verdict: all 24 rows Pass; 0 unresolved Fail/Partial; downgrade rate 4/24.

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md`.*

### T-001 — plan/tasks 的 clause-form 缺口以 advisory 起步，而非直接 blocking

- **decision**: `clause-form` 以 advisory 落地，阶段 decision 与退出码不变；升级只经一次具名后续变更。
- **antithesis**: 按 REC-068-01 直接作为 blocking 错误（decision=fail、exit 1）；当同一形态错配已在多个客户项目反复造成 tasks 阶段整表重写、且维护者能持续承担误报清理成本时它更优——缺口在产生它的阶段被强制修复，不漏到下游。
- **binding_constraints**:
  - pole_a: 新检查不得制造新的假红——误报的中止代价由每一个运行驱动的客户项目承担。
  - pole_b: 形态缺口不得原样漏到下游阶段，在产生它的阶段就必须被处置。
- **discriminating_evidence**: 对本仓归档的 068 线规格重放两条读法（现规则：advisory 发射；替代：blocking 中止），观测是否同时存在「本可正常完成、却被 blocking 错误中止」的契约与「若不阻挡便以 ANOMALY 返工」的契约——二值：两类实例都出现 / 只出现一类。
- **expected_sacrifice**: SC-001 Source ↓ advisory 不阻挡，个别 `md-none` 或零条款契约会带着缺口进入 tasks 阶段，由下游 ANOMALY 兜底一次返工。
- **revision_trigger**: E1 `recurrence-two-lines` 或 E2 `downstream-anomaly-attribution` 成立 → 由一次具名后续变更把该检查升级为 blocking（本特性不自动升级）。

### T-002 — 验证器派发判死后按 U5 停线，绝不杀进程

- **decision**: 墙钟或连续 N 事件无 verdict 判死后，线直接进入既有 U5 停环动作（状态脊 stalled + 四要素上送件；不消耗阶段重试、不新增 Registry 转态）并回退直接重读，不向验证器进程发送任何 kill/terminate 信号。
- **antithesis**: 墙钟到期即自动终止验证器进程并重启派发；当挂起验证器可被安全重建、且无人值守线长期没有用户可裁定时它更优——宿主资源不被挂起进程占用，停线可自愈恢复。
- **binding_constraints**:
  - pole_a: 无人值守线必须能在无用户在场时自证安全——绝不销毁可能仍在产出证据的在途工作。
  - pole_b: 挂起进程不得无限期占用宿主资源，判死必须给出行之有效的处置。
- **discriminating_evidence**: 对 080 线存档的「71 分钟静默、83 个无 verdict 事件」流，在声明墙钟处检读最后事件的间隔与内容：仍在产出候选证据（kill 会摧毁在途证据）/ 已完全静默（kill 安全）——二值；同一次检读核对 direct re-read 是否足以产出该次 verdict。
- **expected_sacrifice**: SC-003 Source ↓ 判死后进程不被终止，被挂起的验证器进程可能驻留到用户裁定或 U5 处置，期间占用宿主资源。
- **revision_trigger**: 出现两次以上「挂起验证器在无人可裁定时长期占用资源、且 direct re-read 已被证明可安全替代」的实录 → 重开，评估受控终止方案。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/119-driver-gate-batch/
├── plan.md              # This file (/speckit.plan command output)
├── data-model.md        # Phase 1 output — five entities and their invariants
├── quickstart.md        # Phase 1 output — scenario walkthrough (prose scenarios, no unexecuted CLI examples)
├── contracts/           # Phase 1 output — six contract files, clause families C-1xx…C-6xx
├── feature-ref.md       # Phase 1 output — FR → clause, SC → evidence, mirror obligations
├── checklists/          # requirements quality checklist (clarify stage)
├── test-evidence/       # stage readings (mirror baseline, pre-analyze, tension validator, registry tests, re-check reports)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

No standalone `research.md` — Phase 0 findings are inlined below; the design consequences live in `data-model.md` and `contracts/`.

### Source Code (repository root)

```text
skills/external/sdd-loop-driver/references/   # 4 edited references: stage-prompts.md (③), dispatch-recipes.md (②), efficiency-model.md (① E1/E2), checkpoint-protocol.md (⑤)
skills/external/sdd-loop-driver/scripts/      # 2 edited engines: pre-analyze-check.py (①), audit-test-budget.py (④)
shared/declarations/facts/                    # driver-gate-roster.yaml: clause-form added to the closed check set + severity/strict policy
skills/internal/implement-feature/SKILL.md    # TDD order owner — referenced by pointer only, NOT edited
tests/unit/                                   # new ①④ tests; one non-guard file (test_pre_analyze_check.py) updated for the additive advisory
tests/contract/                               # new ②③⑤ structure tests + containment drift assertion; named guard suites stay byte-identical
tests/integration/                            # ⑤ recurrence fixture walkthrough
tests/fixtures/                               # seeded fixtures: clause-form contracts, verifier event streams, budget-authorization spines, checkpoint pairs
.specify/skills/sdd-loop-driver/              # generated flat mirror of every edited skill file (sync-mirrors.py; never hand-edited)
.specify/shared/declarations/facts/           # generated mirror of the roster
.specify/specs/119-driver-gate-batch/         # spec artifacts + test-evidence
```

**Structure Decision**: extends the existing framework-source trees (`skills/external/sdd-loop-driver/`, `shared/declarations/facts/`, `tests/`); no new top-level directory and no new runtime directory. The only client-runtime surface touched is the generated `.specify/` mirror of the edited framework files, produced by `sync-mirrors.py` and never hand-edited (two-hats rule).

### Mirror Obligations

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `skills/external/sdd-loop-driver/references/{stage-prompts,dispatch-recipes,efficiency-model,checkpoint-protocol}.md` | `.specify/skills/sdd-loop-driver/references/*.md` — flat `skills/external` → `.specify/skills` pair; `.qoder/skills` and `.claude/skills` are symlinks to `../.specify/skills`, so no independent per-tool copies exist | Baseline measured 2026-11-30 **before any edit**: `python3 scripts/python/sync-mirrors.py --check` → exit 0, all pairs ok (record: `test-evidence/plan-mirror-baseline.txt`). Criterion: **no NEW drift** on this pair after the edits; byte equality is also enforced by `tests/contract/test_mirror_parity_suite.py` |
| `skills/external/sdd-loop-driver/scripts/{pre-analyze-check,audit-test-budget}.py` | `.specify/skills/sdd-loop-driver/scripts/*.py` — same flat pair | Same baseline reading; criterion: no NEW drift + parity suite green |
| `shared/declarations/facts/driver-gate-roster.yaml` | `.specify/shared/declarations/facts/driver-gate-roster.yaml` — `shared` → `.specify/shared` pair | Same baseline reading (134 shared files byte-identical); criterion: no NEW drift + parity suite green |

## Execution Premises

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | CPython >= 3.8 standard library suffices for both gate engines and their tests; no new third-party dependency | `pyproject.toml:7` (`requires-python = ">=3.8"`); engines import stdlib + sibling modules only | verified | — |
| EP-002 | `clause_extract.form_of()` is the only clause-form implementation; its forms are `md-bold-closed` / `md-bold-paren` / `md-heading` / `yaml-openapi` / `yaml-assertions` / `md-none`, and it recognizes only `C-\d+` clause ids | `scripts/python/clause_extract.py:37-56`; `tests/contract/test_clause_forms.py` pins the vocabulary and behaviour | verified | — |
| EP-003 | The gate engine resolves `scripts/python/` imports by walking up from its own resolved path (`declaration_reader` precedent), so `clause_extract` is importable from every physical copy without a new path convention | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:124-150` | verified | — |
| EP-004 | Today `--strict` escalates **every** advisory to blocking; keeping `clause-form` non-blocking under `--strict` requires an explicit roster-declared policy consulted by the blocking predicate, not just a severity string | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:1313-1316` | verified | — |
| EP-005 | `run-tests.sh` provides `--names-out` and no in-runner baseline mechanism, so the frozen name-level baseline is an implement-time artifact created before code changes | `scripts/bash/run-tests.sh:29-34,52`; precedent `tests/contract/test_team_view_degradation_contract.py:44` | verified | — |
| EP-006 | The legacy `test_budget_after_baseline` field has no live writer in this tree; its reading is a compatibility path for historical records only | Repo-wide grep: only 084's historical spine (quoted at `.specify/specs/084-harness-triple-structure/review.md:334-338`) and 119's own spec | verified | — |
| EP-007 | The tests tree at HEAD equals the baseline commit's, so `1d6a6a8e9` is a valid containment referent | `git diff --stat 1d6a6a8e9..HEAD -- tests/` → empty (measured 2026-11-30) | verified | — |

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `114`: `.specify/features/114-driver-stability-hardening.md`, `.specify/specs/114-driver-stability-hardening/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | Feature 114's detail carries no `## Deferred` section; its `verification.md` has no `blocked`/`deferred`/`partial` status row and no non-empty `deferred_tasks=`; the extraction set is empty. The five provenance deferrals live in its `test-evidence/introspection-coverage.md` § Deferred, which is not an extraction source — they are this feature's scope, not inherited blockers |

## Complexity Tracking

N/A — the Constitution Check carries no Fail and no Partial row; no violation needs justification.

## Phase 0: Research Review

Five disjoint read-only research domains (R1 gate ①, R2 gates ②③ documents, R3 gate ④, R4 gate ⑤, R5 mirrors/guards/baseline) were run as fresh-context subagents; all completed without degradation. Load-bearing findings, by design consequence:

1. **Engine locations (R1/R3/R5)**: both gate engines live at `skills/external/sdd-loop-driver/scripts/` with byte-identical flat mirrors under `.specify/skills/sdd-loop-driver/scripts/`; `clause_extract.py` and `declaration_reader.py` stay under `scripts/python/` (+ mirrors). The record's earlier bare path spellings are corrected by pointer (A-09 already pins the flat mapping).
2. **Gate ① insertion points (R1)**: findings are `{check, severity, path, line, message}` dicts; `--strict` blocks every advisory at a single predicate; the roster declares the closed check set plus per-stage inputs and has **no severity key** — so the new check needs both a roster membership and a roster-declared severity/strict-exemption policy; `clause_extract` is not yet imported by the engine but the upward-walk import precedent exists (`declaration_reader`).
3. **Gate ① test impact (R1)**: every existing `tests/unit/test_pre_analyze_check.py` fixture creates a legacy two-letter-prefixed (non-`C-`) contract, so the new advisory will fire at the default `--stage tasks`; that file (not a named guard suite) is updated, and new cases go to a new file.
4. **Gate ② surface (R2)**: `dispatch-recipes.md` § 阶段子代理预算与分段 holds the stage-level `run-turn-budget` constant (500, owned by the stage-role agent family) and the `~10 / ≤16` package boundary; the decomposition gate's stricter bound lives in `skills/external/sdd-loop-driver/scripts/wp-gate.py:816`. The new rule must add no numeral and point at the TDD owner (`constitution.md` § IV, `skills/internal/implement-feature/SKILL.md` Step 6).
5. **Gate ③ surface (R2)**: the 114 paragraph in § Independent Verification is the exact "同形" precedent (bold label + MUST body); § U5 carries its own stage deadline and retry-cap defaults (owned there, untouched here); no per-verifier-dispatch record exists — the reading carrier must be defined in the same paragraph; the fallback base literal is owned by `skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5 with `skills/internal/review-sdd-process/SKILL.md` § 5 as its review-side same-form reference (pointer only; both parentheticals cover `subagent unavailable` only — the death cause lives in the driver's own dispatch row, C-306, never in an owner parenthetical).
6. **Gate ④ grammar (R3)**: the audit parses the JSONL fence atomically (every non-blank line must be a JSON object) and treats every row as an execution row; `check_stages` filters E3 rows by `row_type` only; the legacy field has no live writer (EP-006); `loop-state.py` contains no budget code and its `--out` boundary is the only write path.
7. **Gate ⑤ surface (R4)**: the protocol has five `### N.` parts (a contract test pins the first five headings), `observations:` is undeclared free text (five 086 instances inside part 3), `register.md` is a hand-maintained 4-column index whose id column mixes families and ranges (e.g. `D1–D9`, `B1–B4`, `S1–S5`, `OI-1…`, `REC-<feature>-NN`), and `.specify/todo/` uses `parked | promoted | dropped`.
8. **Containment mechanics (R5)**: `MIRROR_PAIRS` covers all touched pairs; `run-tests.sh --names-out` exists with no in-runner baseline; the named guard suites are `test_sdd_loop_driver_skill.py` + `test_harness_triple_structure.py` (stage chain/sentinels), `test_sdd_loop_driver_watch_iteration.py` + `test_loop_state_engine.py` (watcher), `test_loop_state_contract.py` (loop-state read-only), `test_audit_test_budget.py` (budget ledger), `test_checkpoint_protocol.py` (checkpoint protocol); drift-assertion precedent is `test_team_view_degradation_contract.py` (baseline SHA + byte equality); baseline `1d6a6a8e9` exists and the tests tree is unchanged since.

**Anomaly triage disclosed (fast-fail)** — corrections applied in passing: (i) three bare source-path spellings corrected to the actual `skills/external/sdd-loop-driver/scripts/` + mirror locations; (ii) the implement skill path corrected to its actual `skills/internal/implement-feature/` location; (iii) FR-021's stale "五份驱动参考" count repaired in the spec itself (the parenthetical now names the owner surfaces without a count, consistent with SC-008's operative derivation rule). One recorded-intent reading adjudicated (disclosed, never silently smoothed): SC-004 Source named `tests/unit/test_audit_test_budget.py` for new sequence cases while FR-021/SC-008 keep the budget-ledger guard byte-identical; the containment rule is taken (new cases land in a new test file; the guard file is untouched), and SC-004's outcome and predicate are unchanged. Analyze repair round: the stale SC-004 Source was corrected in `requirements.md` itself (it now names `tests/unit/test_audit_budget_authorizations.py`), and SC-008/FR-021 reach the seven guard paths through C-603 as their single owner. No decision-level halt; the reading is recorded here and at wrap-up. **Retry-first reading resolved**: FR-010 now states the death enters the U5 stop actions directly and consumes no stage retry, consistent with US2/SC-003's stall-on-trigger; the U5 step-1 retry routing for existing stage termination verdicts is untouched.

**Degraded evidence path**: none — all five research subagents completed.

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed on disk (counts read from the run outputs and directory listings of 2026-11-30, never pre-written):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 5 entities (E-1…E-5) + 10 invariants (I-1…I-10) |
| Contracts | `contracts/` | 6 files — `clause-form-gate` (C-101…C-112), `tdd-segment-split` (C-201…C-206), `verifier-dispatch-death` (C-301…C-313), `budget-authorization-sequence` (C-401…C-410), `checkpoint-recurrence` (C-501…C-509), `stability-containment` (C-601…C-608) |
| Quickstart | `quickstart.md` | 10 scenarios (prose; no executable command examples) |
| Feature reference | `feature-ref.md` | 22 FR rows + 8 SC rows + mirror pointer |
| Stage readings | `test-evidence/` | `plan-pre-analyze.txt` (decision `pass`, 0 errors, 2 cross-namespace advisories both in `requirements.md`, 58 clauses / 12 files), `plan-decision-tensions.txt` (2 records, 0 errors), `plan-mirror-baseline.txt` (mirror check exit 0, measured before any edit), `plan-requirements-revalidated.txt` (requirements re-validated after the FR-021 count repair, 0 errors) |

Drift from the Phase 0 expectation: none — the contract count (6) and clause count (58, from the final gate's JSON summary) match the planned families; the two remaining advisories are the spec's own external-namespace citations inside `requirements.md` (a legacy decomposition clause id cited as an external owner fact); both are advisory and the decision stays `pass`. The tension reading was refreshed after the final plan edit so its line count matches the current file.