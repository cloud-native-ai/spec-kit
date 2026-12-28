# Tasks: Driver Gate Batch — 驱动门批（条款形态、TDD 切段、验证器判死、预算序列、复发计数）

**Requirement ID**: 119
**Requirement Key**: `119-driver-gate-batch`
**Related Feature**: 119 — Driver Gate Batch（驱动门批）(`.specify/features.md` row 119, status `Ready for Review`; plan-stage historical value `Implemented`)
**Input**: Design documents from `.specify/specs/119-driver-gate-batch/` — plan.md, requirements.md, data-model.md, contracts/ ×6, quickstart.md, feature-ref.md
**Prerequisites**: plan.md (required), requirements.md (required), contracts/ (required), data-model.md, quickstart.md, feature-ref.md

**Tests Mode**: ON — Constitution Principle IV "Test-First & Contract-Driven Implementation" is MUST-level (tests before implementation; unit + contract/integration coverage). Applied per deliverable shape: the two engine gates (① `pre-analyze-check.py`, ④ `audit-test-budget.py`) get red-first unit tests; the three document/protocol gates (②, ③, ⑤) get red-first structural contract tests plus a seeded integration fixture where the spec names one (⑤); the containment obligation (FR-021/SC-008) gets a drift-assertion contract test.

**Test entry (only)**: every test execution in this file goes through `scripts/bash/run-tests.sh`; this worktree needs `SPECKIT_PYTHON=/usr/local/bin/python3` (probed at generation 2026-11-30: `bash scripts/bash/run-tests.sh --help` exit 0; `/usr/local/bin/python3 --version` → `Python 3.11.11`). The failing-name baseline's capture flag, path and comparison form are owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs — every row here cites that owner and restates none of its form.

**Organization**: tasks are grouped by user story (the five gates) so each story is independently implementable and testable; every story is a document-plus-seeded-fixture increment on framework sources with a generated `.specify/` mirror.

## Definition of Done (DoD)

- DoD-1: Every contract clause (C-101…C-608 across the six files in `contracts/`) is claimed exactly once by its green-point row and that row's check is green; every FR-001…FR-022 and SC-001…SC-008 is covered per § Requirement Coverage Map.
- DoD-2: All new and edited tests are green through `scripts/bash/run-tests.sh`; the failed-test NAME set shows zero new names versus the frozen baseline (`comm -13` empty), compared per the owner cited in **Test entry** above. The recorded comparison is the same 14-file / 180-test local subset GATE-1 discloses, not a whole-tree reading.
- DoD-3: Every plan.md § Mirror Obligations pair is byte-identical after `sync-mirrors.py --write`; `python3 scripts/python/sync-mirrors.py --check` exits 0.
- DoD-4: Stability containment holds: the seven named guard suites are byte-identical to `1d6a6a8e9`; `loop-state.py` is byte-identical; watcher verdicts/exit codes, stage sequence and sentinel literals, retry/stall handling, decomposition and fast-lane semantics, the budget slot set and existing check severities are unchanged; no kill/terminate call face (signal-sending form invocation) is introduced in the driver references — the reading is T013's containment assertion, never a token count.
- DoD-5: `verification.md` carries one status row per SC-001…SC-008 and the acceptance smoke record for the `final`-path criteria (SC-001, SC-003); no `[ ]` or `[>]` rows remain in this file.

**DoD Status**: green (36/36 rows [X]; zero open rows; gate evidence rows implement-us1…us5 + containment; two independent containment reviewers PASS)

## Completion Gate

- GATE-1: Full suite has zero NEW failed test names vs the frozen baseline — check: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/119-driver-gate-batch/final-failed.txt` then `comm -13 .specify/specs/119-driver-gate-batch/baseline-failed.txt .specify/specs/119-driver-gate-batch/final-failed.txt` prints nothing. **Scope disclosure (review round 1 repair, finding A2): this gate was NOT executed as declared on this line.** The reading recorded in `test-evidence/implement-containment.txt` is a **local subset** — a 14-file / 180-test targeted run (`tier=fast`, rc=1, 1 failed / 179 passed, the one name frozen in `baseline-failed.txt`, `comm -13` empty). An earlier version of this row omitted `--full` from the check command, so even executed literally it could only have produced a `tier=fast` reading; the command above is corrected. The whole-tree property this row declares is therefore **unverified** in this run — the closure slot's `--full` reading is the driver's post-review obligation (`efficiency-model.md` §2.1), and `final-failed.txt` holds the targeted subset reading, not a closure reading (see `verification.md` § Notes).
- GATE-2: Every plan.md § Mirror Obligations pair is byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` exits 0.
- GATE-3: No open or claimed task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/119-driver-gate-batch/tasks.md` returns 0.
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/119-driver-gate-batch/verification.md`, the SC-001 and SC-003 rows read `SC-00N_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present. A `final`-path criterion in `blocked`/`deferred`/`fail` fails this gate unless an explicit user waiver names it. Condition set owner: `shared/workflow/acceptance-hardening.md` § Gates — this row carries the check, not a second schema.
- GATE-5: Containment holds on the completion tree — check: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_driver_gate_batch_containment.py -q` exits 0.
- GATE-6: `loop-state.py` and its read-only contract test are byte-identical to the baseline — check: `git diff --quiet 1d6a6a8e9 -- skills/external/sdd-loop-driver/scripts/loop-state.py tests/contract/test_loop_state_contract.py` exits 0.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: can run in parallel with other `[P]` rows of the same phase (different write targets, no unfinished dependency).
- **[Story]**: user-story label from requirements.md (`[US1]`…`[US5]`), only on rows inside a User Story phase.
- **[blockedBy: T001,T002]**: explicit dependency tag — every listed task MUST be `[X]` before this row starts.
- **[green: <contract>#<clause>]**: green-point attribution — this row is the one that turns that clause green; contract paths resolve relative to this file's directory. 条款分区 (Clause Partition) is complete for this feature: every clause below is claimed exactly once.

### Task State Sigil (REQUIRED)

`- [ ]` 未开始；`- [>]` 进行中；`- [X]` 已完成；`- [~]` 显式延期（原因入 `verification.md` 的 `deferred_tasks=`）。任何任务行 MUST 以前述状态之一开头，且整行单行不经折行。

## Path Conventions

- **框架源（编辑面）**: `skills/external/sdd-loop-driver/references/{stage-prompts,dispatch-recipes,efficiency-model,checkpoint-protocol}.md`、`skills/external/sdd-loop-driver/scripts/{pre-analyze-check,audit-test-budget}.py`、`shared/declarations/facts/driver-gate-roster.yaml`、`tests/**`。
- **生成镜像（MUST NOT 手改）**: `.specify/skills/sdd-loop-driver/references/*.md`、`.specify/skills/sdd-loop-driver/scripts/*.py`、`.specify/shared/declarations/facts/driver-gate-roster.yaml` — 由 `python3 scripts/python/sync-mirrors.py --write` 投影；每个 story 的 mirror 行执行一次该扇出，其 verify 行逐文件点名本 story 覆盖的镜像对（doc-feature 形态：write 与 verify 都是一等任务行）。
- **串行写入面（同一文件永不由两行并行写）**: `references/stage-prompts.md`（US2 编辑 § Independent Verification，US4 编辑 § Test Budget Blocks——跨 story 串行）、`tests/unit/test_pre_analyze_check.py`、`tests/unit/test_audit_budget_authorizations.py`。
- **只读面**: 本 spec 制品（requirements/plan/contracts/data-model/quickstart/feature-ref）、`skills/internal/implement-feature/SKILL.md`（TDD 顺序 owner）、`skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5 与 `skills/internal/review-sdd-process/SKILL.md` § 5（回退基础短语 owner 及其评审侧同形引用）、`shared/declarations/facts/driver-gate-roster.yaml` 的既有一节、`skills/external/sdd-loop-driver/SKILL.md`、`skills/external/sdd-loop-driver/scripts/loop-state.py`、`tests/unit/test_audit_test_budget.py`、`tests/contract/test_checkpoint_protocol.py`、`tests/contract/test_loop_state_contract.py` 及其余具名守卫套件。

## Requirement Coverage Map

| FR | Tasks | FR | Tasks |
|----|-------|----|-------|
| FR-001 | T004, T005, T007, T011 | FR-012 | T012, T013, T014, T016 |
| FR-002 | T005, T006, T007, T011 | FR-013 | T012, T013, T014, T016 |
| FR-003 | T004, T005, T007, T011 | FR-014 | T021, T022, T023, T026 |
| FR-004 | T005, T006, T007, T009, T011 | FR-015 | T022, T023, T026 |
| FR-005 | T005, T007, T008, T011 | FR-016 | T021, T022, T023, T026 |
| FR-006 | T017, T018, T020 | FR-017 | T022, T023, T024, T025, T026 |
| FR-007 | T017, T018, T020, T032 | FR-018 | T027, T028, T029, T031 |
| FR-008 | T009, T017, T019, T020 | FR-019 | T027, T028, T029, T031 |
| FR-009 | T012, T013, T014, T016 | FR-020 | T028, T029, T031 |
| FR-010 | T013, T014, T016 | FR-021 | T010, T015, T030, T032, T033, T034 |
| FR-011 | T014, T016 | FR-022 | T005, T011, T013, T016, T017, T022, T026, T028, T031, T033 |

**收录规则**: 每一任务行必须出现在其括号自述 FR 的映射单元；fixture 种子、镜像再生与非守卫适配行同样按所服务的 FR 收录（Setup 的 T001–T003 与 Polish 的 T035/T036 为声明型基础设施/闭合行，不逐 FR 收录）。

**SC coverage**: SC-001 → T005, T011；SC-002 → T005, T008, T011；SC-003 → T013, T014, T016；SC-004 → T022, T023, T026；SC-005 → T028, T029, T031；SC-006 → T017, T018, T020；SC-007 → T033；SC-008 → T032, T033, T034。

## Clause Coverage & Green Partition

| Contract file | Clauses | Green row |
|---------------|---------|-----------|
| `contracts/clause-form-gate.contract.md` | C-101…C-112 | T011 |
| `contracts/tdd-segment-split.contract.md` | C-201…C-206 | T020 |
| `contracts/verifier-dispatch-death.contract.md` | C-301…C-313 | T016 |
| `contracts/budget-authorization-sequence.contract.md` | C-401…C-410 | T026 |
| `contracts/checkpoint-recurrence.contract.md` | C-501…C-509 | T031 |
| `contracts/stability-containment.contract.md` | C-601…C-607 → T033；C-608 → T034 | T033, T034 |

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: create the runtime-evidence landing points and freeze the pre-change readings every "relative to baseline" claim below depends on.

- [X] T001 Create `.specify/specs/119-driver-gate-batch/notes/` and the four seeded fixture roots `tests/fixtures/clause-form-gate/`, `tests/fixtures/verifier-dispatch/`, `tests/fixtures/budget-authorizations/`, `tests/fixtures/checkpoint-recurrence/`, each with a `README.md` naming the cases its story will seed (FR-001, FR-009, FR-014, FR-018).
- [X] T002 [P] [blockedBy: T001] Capture pre-change measurements in `.specify/specs/119-driver-gate-batch/notes/pre-change-measurements.md` with command + real output + ISO date per row: (i) `python3 scripts/python/sync-mirrors.py --check` (generation-time reading 2026-11-30: exit 0, `skills/external/ == .specify/skills/` 440 files byte-identical, `shared/ == .specify/shared/` 134 files byte-identical); (ii) `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_check.py -q` and the default-fixture advisory reading asserted by its `test_non_concrete_blocked_by_is_advisory` row (currently `advisories == 1`); (iii) current `audit-test-budget.py` stdout on a legacy-only spine (`slots=`/`stages=` lines, no authorization line); (iv) `git rev-parse HEAD` and `git status --short` snapshot of the edit surface.
- [X] T003 [P] Freeze the two comparison baselines: the failed-test NAME baseline via the owner cited in **Test entry** above (`--names-out .specify/specs/119-driver-gate-batch/baseline-failed.txt`, captured before any code edit); and the clause-coverage baseline with `python3 scripts/python/account-clause-coverage.py .specify/specs/119-driver-gate-batch --freeze > .specify/specs/119-driver-gate-batch/coverage-baseline.txt`, verifying the output header carries `frozen-from:` (excluding 119 itself) and a `base-sha` (the accountant only prints; the redirect writes).

---

## Phase 2: User Story 1 - plan 尾即点名契约条款形态缺口 (Priority: P1) 🎯 MVP

**Goal**: `pre-analyze-check.py --stage plan|tasks` emits one `clause-form` advisory per `md-none` / zero-extractable-clause contract, naming path, form and clause count; the finding is advisory-only, `--strict` never escalates it, and the escalation conditions E1/E2 live once in the owner.

**Independent Test**: run the seeded fixture through `--stage plan` — two advisories (md-none + legacy namespace) each naming file/form/count, decision `pass`, exit 0; clean `C-` contract silent; `--stage requirements` does not scan contracts.

- [X] T004 [US1] [blockedBy: T001] Seed the gate ① fixture cases under `tests/fixtures/clause-form-gate/`: `md-none.contract.md` (no clause markers), `legacy-namespace.contract.md` (a legacy two-letter-prefixed clause marker outside the `C-` namespace, so the form reads `md-none` while a namespace gap exists), `clean.contract.md` (canonical bold-closed clause marker in the `C-` namespace), plus `README.md` mapping each case to its expected finding (C-102, C-107, C-108).
- [X] T005 [US1] [blockedBy: T004] Author the red-first unit suite `tests/unit/test_pre_analyze_clause_form.py` (new file; loads the seeded cases into a minimal spec dir the way `tests/unit/test_pre_analyze_check.py` does): scan at plan/tasks emits exactly one finding per deficient file with the five existing keys (check/path/line/message + roster severity), deterministic waiver line, path/form/clause-count in the message; legacy namespace names the gap + observed prefix + `REC-080-03` pointer + § 6.6 pointer and never says "no clause form"; clean `C-` contract silent; `--stage requirements` does not scan contracts; unreadable contract exits 2; `--strict` keeps the advisory non-blocking while `missing-path` strict escalation is unchanged; `--waive clause-form:<rel>:<line>` clears and counts in `waived`; decision stays `pass`/exit 0; roster declares the check name + `advisory` severity + strict exemption once (structure assertion); `efficiency-model.md` § 6.6 carries E1/E2 ids and the advisory message points there. Run it red and record command/output/exit in `notes/red-first-evidence.md` (FR-001…FR-005, FR-022).
- [X] T006 [P] [US1] [blockedBy: T005] Declare the check once in `shared/declarations/facts/driver-gate-roster.yaml#/statement`: add `clause-form` to `checks` and add the severity + strict-exemption policy keys the blocking predicate reads (name and severity nowhere else; existing checks keep their literal severities).
- [X] T007 [US1] [blockedBy: T006] Implement gate ① in `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`: import `clause_extract.form_of()` through the existing upward-walk precedent (`declaration_entry()` shape), scan `contracts/` regular files at `plan`/`tasks` only, emit one finding per `md-none`/zero-extractable-clause file (namespace-gap message for recognized legacy prefixes pointing at the migration owner and § 6.6), read severity/strict exemption from the roster declaration in the blocking predicate, keep the waiver grammar and existing checks byte-for-byte behavior (FR-001…FR-005).
- [X] T008 [P] [US1] [blockedBy: T005] Add the pointer-shaped strict exemption to `skills/external/sdd-loop-driver/references/efficiency-model.md` § 6.4 (no exemption list restated) and the new § 6.6 defining E1 `recurrence-two-lines` and E2 `downstream-anomaly-attribution` exactly once; § 6.2's table gains no duplicate row (FR-005).
- [X] T009 [US1] [blockedBy: T006, T007, T008] Regenerate and verify the US1 mirror pairs: `python3 scripts/python/sync-mirrors.py --write`, then `--check`; verify byte-identical twins `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`, `.specify/skills/sdd-loop-driver/references/efficiency-model.md`, `.specify/shared/declarations/facts/driver-gate-roster.yaml` (FR-004, FR-008 analog).
- [X] T010 [US1] [blockedBy: T007] Adapt the declared non-guard fixture file `tests/unit/test_pre_analyze_check.py` to the additive advisory: its default fixture contract is a legacy `AB-` namespace, so `test_non_concrete_blocked_by_is_advisory` now reads two advisories (blocked-by + clause-form); adjust only that expectation and its comment, leaving every other existing assertion and reading valid (C-112).
- [X] T011 [US1] [blockedBy: T009, T010] [green: contracts/clause-form-gate.contract.md#C-101] [green: contracts/clause-form-gate.contract.md#C-102] [green: contracts/clause-form-gate.contract.md#C-103] [green: contracts/clause-form-gate.contract.md#C-104] [green: contracts/clause-form-gate.contract.md#C-105] [green: contracts/clause-form-gate.contract.md#C-106] [green: contracts/clause-form-gate.contract.md#C-107] [green: contracts/clause-form-gate.contract.md#C-108] [green: contracts/clause-form-gate.contract.md#C-109] [green: contracts/clause-form-gate.contract.md#C-110] [green: contracts/clause-form-gate.contract.md#C-111] [green: contracts/clause-form-gate.contract.md#C-112] Green gate ①: run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/unit/test_pre_analyze_check.py -q`, read every case green, and save the raw reading to `test-evidence/implement-us1.txt`; confirm the gate's own summary on the seeded fixture shows decision `pass` / exit 0 and the section assertions prove E1/E2 exist once with no auto-upgrade (FR-001…FR-005, FR-022).

**Checkpoint**: gate ① works independently — seeded fixture yields the two named advisories with unchanged decision/exit, strict non-blocking, clean contract silent.

---

## Phase 3: User Story 2 - 验证器派发挂起被墙钟与无进展判死，停线不杀 (Priority: P1)

**Goal**: § Independent Verification declares two verifier-dispatch death readings (per-dispatch wall-clock cap in 10–15 minutes; N consecutive verifier events without a verdict); either trigger enters the existing U5 stop actions directly (stalled spine + four-element handoff; no stage retry consumed; no Registry transition), falls back to direct re-read recording the owner's base literal with the cause in the driver's own dispatch row, records a recomputable fallback rate, and never sends a kill/terminate.

**Independent Test**: seeded event-stream fixtures exceed the wall-clock cap or run N events without a verdict — the contract test derives death, cause and rate from the declared values and proves the no-kill ban and `not_evaluated` on a zero denominator.

- [X] T012 [US2] [blockedBy: T001] Seed the verifier event streams under `tests/fixtures/verifier-dispatch/`: `wall-clock-exceeded.json` (elapsed beyond any in-range cap), `no-progress.json` (N consecutive events after the last verdict, N taken as the declared value at test time), `boundary-verdict.json` (verdict arriving exactly at the cap), `zero-dispatches.json` (a stage with no verifier dispatch); each dispatch object carries the C-306 row fields plus an ordered event list whose entries carry a sequence number, a verdict marker and the event's offset from that dispatch's wall-clock start — a self-contained fixture schema, not one deferred to the paragraph authored at T014; `README.md` maps case → expected outcome, cause and rate (C-301, C-307, C-310).
- [X] T013 [US2] [blockedBy: T012] Author the red-first contract test `tests/contract/test_verifier_dispatch_death.py`: extract § Independent Verification and assert the new paragraph's tokens (two readings present; wall-clock value inside 10–15; N a positive integer; the four event-model declarations (verifier-event unit; verdict-event definition; event-stream source; wall-clock start) each present once and used to interpret the seeded streams; verifier-dispatch-only scope; U5 stop-action pointer — stalled spine + four-element handoff — with the no-retry-consumption statement and no Registry transition; explicit no kill/terminate ban; the fallback base literal `validated: direct re-read` with owner pointers `skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5 and `skills/internal/review-sdd-process/SKILL.md` § 5 (owner parentheticals not claimed) and the dispatch row's `cause` field taking `wall-clock`/`no-progress`; the per-dispatch `row_type: verifier-dispatch` carrier with its fields in `test-evidence/<stage>.jsonl`; `not_evaluated` literal; `driver-u4`/`host-no-subagent` exclusion; boundary-verdict precedence; the four existing conditions verbatim; a unique marker appearing once across the driver references; the containment assertion — the call face is pinned as signal-sending form (`kill` with a non-zero signal, `SIGKILL`/`SIGTERM` tokens, a `terminate(` call form) and scanned over every `.md` file under `skills/external/sdd-loop-driver/references/`, with the existing `kill -0` liveness probes (signal 0 sends nothing) and the ban sentence itself (located by its ban assertion, itself asserted signal-form-free) explicitly excluded and zero hits asserted, plus a synthetic signal-sending sample caught as a negative control proving the scanner can go red); then compute death cause and fallback rate from the seeded streams using the values parsed out of the paragraph — assert `wall-clock`/`no-progress` causes, a 1/2 rate, and `not_evaluated` for zero dispatches. Run it red and record in `notes/red-first-evidence.md` (FR-009, FR-010, FR-012, FR-013, FR-022).
- [X] T014 [US2] [blockedBy: T013] Edit `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification: add one bold-lead paragraph in the same shape as the 114 paragraph, declaring the wall-clock cap as 12 minutes (inside 10–15, declared once) and N = 20 (declared once), the four event-model declarations stated once in that same paragraph (verifier-event unit, verdict-event definition, event-stream source, wall-clock start), the verifier-sub-dispatch-only scope with the watcher verdict/exit codes and § U5 deadline/retry cap explicitly unchanged, the no-kill/terminate ban, the U5 stop actions only (stalled spine + four-element handoff; no stage retry consumed; no Registry transition), the fallback base literal `validated: direct re-read` + the dispatch row's `cause` field (owner parentheticals not claimed), the per-dispatch reading carrier and fields, the recomputable fallback rate with `not_evaluated`, and the two boundary rules; the four existing conditions stay verbatim (FR-009…FR-013).
- [X] T015 [US2] [blockedBy: T014] Regenerate and verify the US2 mirror pair: `python3 scripts/python/sync-mirrors.py --write`, then `--check`; verify `.specify/skills/sdd-loop-driver/references/stage-prompts.md` is byte-identical (C-312).
- [X] T016 [US2] [blockedBy: T015] [green: contracts/verifier-dispatch-death.contract.md#C-301] [green: contracts/verifier-dispatch-death.contract.md#C-302] [green: contracts/verifier-dispatch-death.contract.md#C-303] [green: contracts/verifier-dispatch-death.contract.md#C-304] [green: contracts/verifier-dispatch-death.contract.md#C-305] [green: contracts/verifier-dispatch-death.contract.md#C-306] [green: contracts/verifier-dispatch-death.contract.md#C-307] [green: contracts/verifier-dispatch-death.contract.md#C-308] [green: contracts/verifier-dispatch-death.contract.md#C-309] [green: contracts/verifier-dispatch-death.contract.md#C-310] [green: contracts/verifier-dispatch-death.contract.md#C-311] [green: contracts/verifier-dispatch-death.contract.md#C-312] [green: contracts/verifier-dispatch-death.contract.md#C-313] Green gate ③: run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_verifier_dispatch_death.py tests/contract/test_driver_stability_process.py tests/contract/test_sdd_loop_driver_watch_iteration.py -q`, read the new test and both guards green (the watch-model invariant stays verbatim), and save the raw reading to `test-evidence/implement-us2.txt`; the seeded streams demonstrate cause, 1/2 rate and `not_evaluated`, and the T013 containment assertion reads green (signal-form zero hits over the references tree, `kill -0`/ban-sentence exclusions exercised, synthetic negative control caught) (FR-009…FR-013, FR-022).

**Checkpoint**: gate ③ is readable and testable alone — death is derived from the paragraph's own declared values on seeded streams, and the paragraph stays a document obligation (no watcher or process-management change).

---

## Phase 4: User Story 3 - TDD 重段在测试/实现边界切包，段预算按实测定尺 (Priority: P2)

**Goal**: `dispatch-recipes.md` § 阶段子代理预算与分段 gains exactly one segment rule that puts the package boundary between test-writing and implementation-plus-green and sizes each segment per task row × measured turns, pointing at the TDD order owner and copying no numeral.

**Independent Test**: the structure test extracts that section — the rule exists only there, all existing constants and boundary literals are unchanged, and the source/mirror pair is byte-identical.

- [X] T017 [US3] Author the red-first structure contract test `tests/contract/test_dispatch_recipes_tdd_segment.py`: extract `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 阶段子代理预算与分段; assert exactly one segment rule (test-writing ↔ implementation+green boundary; per row × measured turns; no stage-constant increase), a scatter guard on the rule's unique marker across the driver references, pointer-only references to the TDD order owner (`.specify/constitution.md` § IV and `skills/internal/implement-feature/SKILL.md` Step 6) with no restated order, unchanged literals (stage-level `run-turn-budget` owner text and the package-boundary figures in the section; the stricter decomposition bound stays with `skills/external/sdd-loop-driver/scripts/wp-gate.py`), zero script/agent-template changes via `git diff --stat 1d6a6a8e9 -- scripts/ agents/`, and byte parity of the `dispatch-recipes.md` source/mirror pair. Run it red and record in `notes/red-first-evidence.md` (FR-006…FR-008, FR-022).
- [X] T018 [US3] [blockedBy: T017] Edit `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 阶段子代理预算与分段: add the one rule — TDD-heavy stages split each package at the test-writing / implementation+green boundary and size each segment's `run-turn-budget` by task rows × measured turns instead of raising the stage-level constant — with pointers only; non-TDD stages are a no-op (FR-006, FR-007).
- [X] T019 [US3] [blockedBy: T018] Regenerate and verify the US3 mirror pair: `python3 scripts/python/sync-mirrors.py --write`, then `--check`; verify `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` is byte-identical (C-206).
- [X] T020 [US3] [blockedBy: T019] [green: contracts/tdd-segment-split.contract.md#C-201] [green: contracts/tdd-segment-split.contract.md#C-202] [green: contracts/tdd-segment-split.contract.md#C-203] [green: contracts/tdd-segment-split.contract.md#C-204] [green: contracts/tdd-segment-split.contract.md#C-205] [green: contracts/tdd-segment-split.contract.md#C-206] Green gate ②: run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_dispatch_recipes_tdd_segment.py tests/contract/test_sdd_loop_driver_skill.py -q`, read the structure test and the skill guard green, and save the raw reading to `test-evidence/implement-us3.txt`; the same reading shows zero changes under `scripts/` and `agents/` for gate ② (FR-006…FR-008).

**Checkpoint**: gate ② is an isolated document rule with its own structure test; no script, agent template or constant moved.

---

## Phase 5: User Story 4 - 预算授权成为序列，审计读最新一条 (Priority: P2)

**Goal**: the test-budget record carries an append-only `authorizations` sequence inside the existing fence; `audit-test-budget.py` judges by the latest strictly-greatest seq, names malformed members, reads a legacy-only record as one non-restrictive implicit grant, and keeps every existing output line and exit code.

**Independent Test**: two differently scoped grants → audit judges by the newer one; legacy-only fixture keeps its verdict; malformed members are named; `loop-state.py` and its contract test stay byte-identical.

- [X] T021 [US4] [blockedBy: T001] Seed the budget spines under `tests/fixtures/budget-authorizations/`: `two-grants.md` (two `kind: authorizations` lines, strict increasing seq, different scope/slots), `malformed-members.md` (missing date / scope / empty `scope.selection` / slots / source, duplicate seq, descending seq, out-of-set slot value), `legacy-only.md` (an execution row carrying `test_budget_after_baseline`, no authorizations), `coexistence-no-marker.md` (legacy field beside authorizations without `legacy`/`derived_from_seq`), `outside-latest-grant.md` (an execution row whose slot is not in the latest grant); `README.md` maps case → expected audit verdict (C-401…C-406).
- [X] T022 [US4] [blockedBy: T021] Author the red-first unit suite `tests/unit/test_audit_budget_authorizations.py` (new file; existing `tests/unit/test_audit_test_budget.py` stays byte-identical): latest-grant judgment by strict seq; malformed members named `authorization seq N: <problem>` without silent ignore or fallback to an earlier narrower grant; legacy-only read as one implicit, non-restrictive grant with the legacy verdict unchanged and `implicit` in the summary; coexistence without the `legacy`/`derived_from_seq` marker named; ledger rows outside the latest grant named with row and latest seq; the additive summary line in the contract's `<count> latest=<seq|implicit|none>` shape; existing `slots=`/`stages=` lines and exits 0/1/2 unchanged. Run it red and record in `notes/red-first-evidence.md` (FR-014…FR-017, FR-022).
- [X] T023 [P] [US4] [blockedBy: T022] Implement the sequence in `skills/external/sdd-loop-driver/scripts/audit-test-budget.py`: partition `kind: authorizations` rows from execution rows before the existing ledger/stage checks (their `seq` sequence is internal to authorization lines), validate members (date/scope/slots/source, slots within the closed slot set, strict increasing seq), select latest by max seq, enforce the legacy coexistence marker, judge execution rows against the latest grant's slots, and print the additive summary line; no new fence/store and no change to existing checks or exit codes (FR-014…FR-016).
- [X] T024 [P] [US4] [blockedBy: T022] Update the write face in `skills/external/sdd-loop-driver/references/stage-prompts.md` § Test Budget Blocks: instruct that later grants append an authorization line (`kind: authorizations`, seq/date/scope/slots/source) inside the existing `<!-- test-budget:begin/end -->` fence, and that a retained legacy value must carry its derivation marker; no new fence, slot value or ledger (FR-017).
- [X] T025 [US4] [blockedBy: T023, T024] Regenerate and verify the US4 mirror pairs: `python3 scripts/python/sync-mirrors.py --write`, then `--check`; verify `.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py` and `.specify/skills/sdd-loop-driver/references/stage-prompts.md` byte-identical (C-408, C-409).
- [X] T026 [US4] [blockedBy: T025] [green: contracts/budget-authorization-sequence.contract.md#C-401] [green: contracts/budget-authorization-sequence.contract.md#C-402] [green: contracts/budget-authorization-sequence.contract.md#C-403] [green: contracts/budget-authorization-sequence.contract.md#C-404] [green: contracts/budget-authorization-sequence.contract.md#C-405] [green: contracts/budget-authorization-sequence.contract.md#C-406] [green: contracts/budget-authorization-sequence.contract.md#C-407] [green: contracts/budget-authorization-sequence.contract.md#C-408] [green: contracts/budget-authorization-sequence.contract.md#C-409] [green: contracts/budget-authorization-sequence.contract.md#C-410] Green gate ④: run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_audit_budget_authorizations.py tests/unit/test_audit_test_budget.py tests/contract/test_loop_state_contract.py -q`, read the new suite plus both guards green, and save the raw reading to `test-evidence/implement-us4.txt`; `git diff --quiet 1d6a6a8e9 -- skills/external/sdd-loop-driver/scripts/loop-state.py` exits 0 (FR-014…FR-017, FR-022).

**Checkpoint**: gate ④ is testable against seeded spines alone — latest-grant judgment, named malformed members, legacy verdict unchanged, read-only engine untouched.

---

## Phase 6: User Story 5 - 复发观察带计数，达到两次必须晋升或显式搁置 (Priority: P2)

**Goal**: `checkpoint-protocol.md` defines the observation entry shape with a required `recurrence:` integer (≥1) and an identity rule in a new `##` section; recurrence ≥2 requires a `promoted`/`parked` disposition recorded on the entry via existing stores; legacy checkpoints read as 1 and are never rewritten; the five parts and rollback semantics stay unchanged.

**Independent Test**: the same observation in two seeded checkpoints reads recurrence=2 with a disposition; a free-text legacy checkpoint reads 1; a recurrence-2 entry without disposition is reported as a violation naming the observation.

- [X] T027 [US5] [blockedBy: T001] Seed the checkpoint fixtures under `tests/fixtures/checkpoint-recurrence/`: `checkpoint-01.md` (one observation, `recurrence:` 1), `checkpoint-02.md` (same normalized statement + framework location, `recurrence:` 2, disposition `promoted <id>`/`parked <todo path>`), `legacy-free-text.md` (free-text `observations:` without the counter), `violation-no-disposition.md` (`recurrence:` 2, no disposition), `malformed-entry.md` (an observation that cannot establish identity — missing `framework_location` or no normalizable statement — written with `recurrence:` 2 to prove it is reported malformed and never counted); `README.md` maps case → expected reading/violation/malformed report (C-501, C-503…C-506).
- [X] T028 [US5] [blockedBy: T027] Author the red-first tests: contract spot-checks in `tests/contract/test_checkpoint_recurrence.py` (new `##` section present and not a sixth agenda part; identity rule = normalized statement + framework location; required fields statement/framework_location/recurrence/disposition/evidence; per-line counting from 1; legacy reads 1; disposition obligation at ≥2; identity-less entries not counted toward recurrence and reported as malformed in the same report-row shape as the missing-disposition violation; reuse of `register.md` and `.specify/todo/`; five headings and rollback text unchanged; `SKILL.md` untouched) and the seeded walkthrough `tests/integration/test_checkpoint_recurrence_flow.py` (two-checkpoint pair → recurrence=2 with disposition; legacy → 1 and file bytes unchanged; recurrence 2 without disposition → violation naming the observation; malformed entry → not counted and reported as a malformed-entry report line naming the observation). Run both red and record in `notes/red-first-evidence.md` (FR-018…FR-020, FR-022).
- [X] T029 [US5] [blockedBy: T028] Edit `skills/external/sdd-loop-driver/references/checkpoint-protocol.md`: add one new `##` section after the published-state check (never a sixth `###` agenda part) defining the observation entry shape, the identity rule (trim, collapse internal whitespace, case-sensitive), per-line counting from 1 with cross-line references not auto-accumulated, legacy/no-field reads as 1 without rewriting history, the recurrence ≥2 promote/park disposition obligation recorded on the entry via `register.md` / `.specify/todo/`, the next-U4 violation for a missing disposition, and the identity-less malformed-entry rule (not counted toward recurrence; reported by the next U4 in the same report-row shape as the missing-disposition violation); the five parts, rollback and minimal shape stay intact; `SKILL.md` untouched (FR-018…FR-020).
- [X] T030 [US5] [blockedBy: T029] Regenerate and verify the US5 mirror pair: `python3 scripts/python/sync-mirrors.py --write`, then `--check`; verify `.specify/skills/sdd-loop-driver/references/checkpoint-protocol.md` byte-identical.
- [X] T031 [US5] [blockedBy: T030] [green: contracts/checkpoint-recurrence.contract.md#C-501] [green: contracts/checkpoint-recurrence.contract.md#C-502] [green: contracts/checkpoint-recurrence.contract.md#C-503] [green: contracts/checkpoint-recurrence.contract.md#C-504] [green: contracts/checkpoint-recurrence.contract.md#C-505] [green: contracts/checkpoint-recurrence.contract.md#C-506] [green: contracts/checkpoint-recurrence.contract.md#C-507] [green: contracts/checkpoint-recurrence.contract.md#C-508] [green: contracts/checkpoint-recurrence.contract.md#C-509] Green gate ⑤: run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_checkpoint_recurrence.py tests/integration/test_checkpoint_recurrence_flow.py tests/contract/test_checkpoint_protocol.py -q`, read the two new files plus the unchanged protocol guard green, and save the raw reading to `test-evidence/implement-us5.txt` (FR-018…FR-020, FR-022).

**Checkpoint**: gate ⑤ stands alone — the protocol section, the seeded pair and the legacy reading are all exercised without touching any other gate.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: prove the stability containment, run the five gates' evidence rows through the name-level comparison, record the quickstart run, and close the stage.

- [X] T032 [blockedBy: T011, T016, T020, T026, T031] Author the containment drift test `tests/contract/test_driver_gate_batch_containment.py`: `BASELINE_COMMIT = "1d6a6a8e9"`; leg (a) the seven named guard suites byte-identical to `git show <baseline>:<path>`; leg (b) under the six source roots `skills/`, `shared/`, `scripts/`, `templates/`, `agents/`, `src/`, `git diff --name-status <baseline>..HEAD` yields only the declared owner surfaces (the four driver references, the two gate engines, the roster) — the test self-checks the derived set is non-empty, every declared path exists, mirror twins are byte-identical, and the working tree is clean under those roots so an uncommitted edit cannot pass as "no change"; leg (c) under `tests/` only added files and the single declared edit `tests/unit/test_pre_analyze_check.py` appear; plus a zero-hit assertion of the `scan-confirmation-gates.py` blocking pattern over the added driver-reference text; the kill/terminate call-face containment is owned by T013's assertion and is not duplicated here (FR-021, FR-007).
- [X] T033 [blockedBy: T032] [green: contracts/stability-containment.contract.md#C-601] [green: contracts/stability-containment.contract.md#C-602] [green: contracts/stability-containment.contract.md#C-603] [green: contracts/stability-containment.contract.md#C-604] [green: contracts/stability-containment.contract.md#C-605] [green: contracts/stability-containment.contract.md#C-606] [green: contracts/stability-containment.contract.md#C-607] Containment and name-level evidence row: execute the containment test authored in T032 together with the five gate suites of T011, T016, T020, T026 and T031 through `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out .specify/specs/119-driver-gate-batch/final-failed.txt` (suite paths are owned by those rows); `comm -13 .specify/specs/119-driver-gate-batch/baseline-failed.txt .specify/specs/119-driver-gate-batch/final-failed.txt` prints nothing; run `python3 scripts/python/sync-mirrors.py --check` (exit 0) and `python3 scripts/python/scan-confirmation-gates.py --summary` (record the reading; its pinned equation stays with its guard); save `test-evidence/implement-containment.txt` and `test-evidence/containment-diff.txt` with the `git diff --name-status 1d6a6a8e9..HEAD` capture (FR-021, FR-022).
- [X] T034 [P] [blockedBy: T033] [green: contracts/stability-containment.contract.md#C-608] Two independent fresh-context read-only reviewers each re-derive the containment verdict from the same declaration and test (baseline commit, derived set, guard byte-equality); record both verdicts and any divergence in `test-evidence/containment-review.txt`; a divergence blocks closure until reconciled (SC-008).
- [X] T035 [P] [blockedBy: T033] Walk the ten `quickstart.md` scenarios through their realizing tests (scenario → test mapping per § Requirement Coverage Map and the gate suites) and record the real command output plus teardown notes in `.specify/specs/119-driver-gate-batch/notes/quickstart-run.md`; no scenario embeds an executable command, so each row cites the test invocation that realizes it; scenario 6's containment reading cites the T013 assertion (signal-form zero + exclusions + negative control), never a token count (SC-001…SC-006 evidence side).
- [X] T036 [blockedBy: T034, T035] Write `.specify/specs/119-driver-gate-batch/verification.md` with one status row per SC-001…SC-008 (SC-001 and SC-003 `pass` with the smoke record: `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=` pointing at the real `test-evidence/` readings), then advance Feature 119 `Planned → Implemented` only after the Pre-Status-Flip gate in `.specify/shared/workflow/feature-integration.md` passes; update `.specify/features.md` row 119 and `.specify/features/119-driver-gate-batch.md` synchronously; no push (FR-001…FR-022 closure).

**Checkpoint**: the containment verdict is reproducible by two reviewers, the five gate evidence rows share one name-level reading, and the feature advances only through the owned gate.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: no dependencies — starts immediately; T002 depends on T001 (notes dir), T003 is independent.
- **User Stories (Phases 2–6)**: all depend on Setup (fixture roots + frozen baselines). The five stories are mutually independent (different files, different gates) and may run in parallel except for the two serial write surfaces named in § Path Conventions (`stage-prompts.md` is edited by US2 § Independent Verification and US4 § Test Budget Blocks — serial across those two rows).
- **Polish (Phase 7)**: depends on all five green rows (T011, T016, T020, T026, T031).

### User Story Dependencies

- **US1 (P1)**: independent after Setup.
- **US2 (P1)**: independent after Setup (no US1 dependency).
- **US3 (P2)**: independent after Setup.
- **US4 (P2)**: independent after Setup; shares only the file `stage-prompts.md` with US2, at a different section, serial by convention.
- **US5 (P2)**: independent after Setup.

### Within Each User Story

- Red-first tests before implementation; fixtures before the test that consumes them; implementation before mirror regeneration; the green row runs after the mirror and any regression-fixture adaptation.

### Parallel Opportunities

- Setup: T002 + T003.
- US1: T006 (roster) + T008 (efficiency-model) after T005.
- US4: T023 (audit engine) + T024 (write face in the reference) after T022.
- Polish: T034 (reviewers) + T035 (quickstart walk) after T033.

---

## Parallel Example: User Story 1 implementation split

```text
# After T005 (red-first suite recorded), the two independent owner edits run together:
Task T006: roster declaration in shared/declarations/facts/driver-gate-roster.yaml
Task T008: § 6.4 pointer + § 6.6 E1/E2 in references/efficiency-model.md
# T007 (engine) then consumes T006's declared policy; T009 regenerates mirrors.
```

## Implementation Strategy

### MVP First

**MVP scope**: User Story 1 alone (gate ①). It is the smallest same-priority increment that is independently valuable and independently testable — a plan-stage advisory naming contract clause-form gaps with unchanged decision/exit. US2 shares the P1 priority but is a separate obligation (verifier dispatch death), not a prerequisite of US1's value.

1. Complete Phase 1 (Setup: landing points + frozen baselines).
2. Complete US1 (Phase 2) → validate its checkpoint independently.
3. Continue US2 (P1), then US3–US5 (P2), each validated at its own checkpoint.
4. Complete Polish (Phase 7: containment, name-level evidence, quickstart, close).

### Incremental Delivery

Each story lands its fixtures, red-first test, implementation, mirror pair and green row as one committed increment; no story changes another story's constants, sentinels, watcher behavior or store layout.

### Parallel Team Strategy

With several workers: after Setup, one worker per story is safe on distinct files; US2 and US4 must not write `stage-prompts.md` at the same time. Polish runs only after all five green rows.

---

## Notes

- [P] rows = different write targets and no unfinished dependency; the two `stage-prompts.md` rows are never parallel.
- Mirror pairs are generated: run `sync-mirrors.py --write` and never hand-edit `.specify/skills/` or `.specify/shared/`.
- Every test row records its real command and output in `notes/red-first-evidence.md` (red side) or `test-evidence/` (green side); no claim without a reading.
- `loop-state.py`, `skills/external/sdd-loop-driver/SKILL.md`, `shared/declarations/facts/driver-gate-roster.yaml`'s existing check entries, `tests/unit/test_audit_test_budget.py`, `tests/contract/test_checkpoint_protocol.py` and the other named guard suites stay byte-identical.
- No push; commit only this feature's artifacts.