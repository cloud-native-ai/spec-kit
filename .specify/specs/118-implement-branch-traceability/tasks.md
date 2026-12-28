# Tasks: Implement Declared-Branch Traceability — implement 声明分支追溯（Completion Gate 读数）

**Requirement ID**: 118
**Requirement Key**: `118-implement-branch-traceability`
**Related Feature**: 118 Implement Declared-Branch Traceability（实现声明分支追溯）— `.specify/features/118-implement-branch-traceability.md`（status: Ready for Review；plan-stage historical value Planned）
**Branch**: `118-implement-branch-traceability` | **Date**: 2026-11-30 | **Spec**: `.specify/specs/118-implement-branch-traceability/requirements.md` | **Plan**: `plan.md`

**Tests Mode**: ON (Constitution Principle IV "Test-First & Contract-Driven Implementation" — 新行为先写测试（Red-Green-Refactor），关键流有契约测试；本特性的检查器行为测试与守卫测试在实现行之前先行编写并确认失败)

## Definition of Done (DoD)

- DoD-1: 27 条契约条款（C-101…C-112、C-201…C-207、C-301…C-308）各被恰一行认领并转绿，无悬挂认领（`validate-tasks.py` 零 error）。
- DoD-2: 两个新测试模块与受影响的既有契约测试经 `scripts/bash/run-tests.sh` 通过，名称级比较零新增失败。
- DoD-3: 稳定封闭按 `shared/guidelines/closed-set-claims.md` 五要件可判定——允许集之外零差异，编辑源只增不改且新增只落在声明区域。
- DoD-4: 单一所有者成立——义务在 owner 技能恰好出现一次，模板只带槽位与指针，三个镜像由 `sync-mirrors.py --write` 再生成且逐字节一致。
- DoD-5: 自应用成立——本特性自身的 `verification.md` 读数满足 `declared = traced + untraceable` 且 `untraceable = 0`。
- DoD-6: FR-001…FR-008 与 SC-001…SC-007 均在 Requirement Coverage Map 指定的行上留下可复算证据。

**DoD Status**: green

## Completion Gate

- GATE-1: 测试相对基线零新增失败 — check: 基线与其后各运行一次 `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out <file>`（失败名基线的路径与比较形态由 `/speckit.implement` § Test runs 拥有），`LC_ALL=C comm -13 <baseline-list> <current-list>` 为空
- GATE-2: 三个镜像义务逐字节一致 — check: `python3 scripts/python/sync-mirrors.py --check` exit 0，且 `diff -q` 对 `skills/internal/implement-feature/SKILL.md`、`templates/verification-log-template.md`、`scripts/python/declared-branch-check.py` 各自与其 `.specify/` 镜像为空
- GATE-3: 无 `[ ]` / `[>]` 任务行 — check: `grep -cE '^- \[[ >]\]' .specify/specs/118-implement-branch-traceability/tasks.md` 返回 0
- GATE-4: 每个 `final` 路径 SC 为 pass 且 smoke 记录在场 — check: `verification.md` 中 SC-001_status=pass、SC-002_status=pass，且 smoke_command=、smoke_exit_code=0、smoke_evidence_path=（文件存在且非空）
- GATE-5: 声明分支读数转绿（本特性自应用门项）— check: `python3 scripts/python/declared-branch-check.py derive --baseline <T001 的 baseline_commit> --feature-dir .specify/specs/118-implement-branch-traceability` exit 0，且 `verification.md` 的 `declared_branch_counts=` 三计数一致、untraceable=0

## Environment Prerequisites

- pytest（测试运行时）: available — probe: `/usr/local/bin/python3 -m pytest --version` → `pytest 8.4.2` @ 2026-11-30; affected: T005–T007、T013–T019、T022。
- git CLI（检查器派生与封闭比较）: available — probe: `git --version` → `git version 2.43.5` @ 2026-11-30; affected: T001、T007–T009、T013–T022（检查器/夹具测试、derive 与 quickstart 演练均调用 git）。
- 测试唯一入口: available — probe: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --help` exit 0，声明 `--names-out` @ 2026-11-30（证据 `test-evidence/tasks-runner-interface.txt`）; affected: 一切运行测试的行。
- 镜像工具: available — probe: `python3 scripts/python/sync-mirrors.py --check` exit 0，全部镜像对字节一致 @ 2026-11-30（证据 `test-evidence/tasks-mirror-baseline.txt`）; affected: T012、T019、T022。
- 容器/网络/专有硬件: 无任务依赖 — 本特性全部任务在本机文件树内完成。

**A13 boundary**: 本节只记录任务生成期探针结论；规划期承重前提归 `plan.md` § Execution Premises，继承记录归其 § Inherited Blockers。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。
- **[Story]**: 用户故事标签（`[US1]`…`[US3]`），只出现在用户故事阶段的行。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行，契约路径相对本文件目录解析；分区见 § Clause Coverage & Green Partition。测试编写行（T005/T006）不携带 `[green:]`。
- 每一任务行 MUST 单行完整（复选框、ID、标签、描述与文件路径同一行）；缩进的续行视为换行违规。

### Task State Sigil (REQUIRED)

`- [ ]` 未开始；`- [>]` 进行中；`- [X]` 已完成；`- [~]` 延迟移交（原因写入 `verification.md` 的 `deferred_tasks=`）。任何任务行 MUST 以前述状态之一开头。

## Path Conventions

- **框架源（编辑面）**: `skills/internal/implement-feature/SKILL.md`、`templates/verification-log-template.md`、`scripts/python/declared-branch-check.py`、`tests/contract/test_declared_branch_traceability.py`、`tests/contract/test_declared_branch_check.py`、`tests/fixtures/declared-branch-traceability/**`。
- **生成面（MUST NOT 手改）**: `.specify/skills/internal/implement-feature/SKILL.md`、`.specify/templates/verification-log-template.md`、`.specify/scripts/python/declared-branch-check.py`（由 `scripts/python/sync-mirrors.py --write` 投影）。
- **运行证据面**: `.specify/specs/118-implement-branch-traceability/notes/**`、其 `test-evidence/**`、`verification.md`、`coverage-baseline.txt`。
- **只读面（plan-owned）**: `requirements.md`、`plan.md`、`contracts/`、`data-model.md`、`quickstart.md`、`research.md`、`feature-ref.md`。
- **零编辑面**: 命令模板与 `shared/workflow/feature-integration.md`（FR-005 封闭声明的一部分）。

## Measured Premises（生成期实测，命令 + 真实输出）

- 契约条款 27 条 — 复算: `for f in .specify/specs/118-implement-branch-traceability/contracts/*.md; do printf '%s ' "$(basename "$f")"; grep -cE '^\*\*C-[0-9]+' "$f"; done` → checker-interface 12 / gate-reading 7 / containment-guards 8（合计 27）@ 2026-11-30。陷阱形态：按提及计数（`grep -ohE 'C-[0-9]+' .specify/specs/118-implement-branch-traceability/contracts/*.md | wc -l`）得 71——单位是定义行，不是引用次数。
- 工具清册 10 条 — `ls .specify/tools/*.md | wc -l` → 10 @ 2026-11-30（无分支枚举类 Tool；检查器为新写代码，`sync-mirrors.py` 复用于镜像再生成）。
- 新读数标记基线 — `grep -c 'declared.branch' skills/internal/implement-feature/SKILL.md templates/verification-log-template.md` → 0 与 0 @ 2026-11-30（单次出现守卫以干净的零基线起步）。
- Owner 技能规模 — `wc -l < skills/internal/implement-feature/SKILL.md` → 446 @ 2026-11-30（Step 0 / Step 8 插入锚点所在）。
- 覆盖基线 — `.specify/specs/118-implement-branch-traceability/coverage-baseline.txt` 于生成期冻结：787 行，header `base-sha: d65f073a6289`；implement Step 0 按 never-cache 再捕获。

## Requirement Coverage Map

| FR | Tasks | SC | Tasks |
|----|-------|----|-------|
| FR-001 | T008, T009, T013, T014, T017, T021 | SC-001 | T017, T020 |
| FR-002 | T005, T009, T014, T017 | SC-002 | T021 |
| FR-003 | T009, T014, T016, T017, T021 | SC-003 | T013, T014, T020 |
| FR-004 | T009, T016, T017 | SC-004 | T017, T020 |
| FR-005 | T003, T018, T022 | SC-005 | T018, T019 |
| FR-006 | T010, T018, T019, T022 | SC-006 | T019, T022 |
| FR-007 | T010, T011, T012, T019, T022 | SC-007 | T012, T019, T022 |
| FR-008 | T010, T021 | | |

## Clause Coverage & Green Partition

| Contract | Clauses | Green tasks |
|----------|---------|-------------|
| checker-interface | C-101…C-112 | C-101…C-106→T013；C-107…C-110→T014；C-111/C-112→T016 |
| gate-reading | C-201…C-207 | C-201…C-203→T015；C-204…C-206→T017；C-207→T021 |
| containment-guards | C-301…C-308 | C-301…C-304→T018；C-305…C-308→T019 |

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 入口基线先行捕获；夹具基树与运行证据目录就绪。生成期已冻结 `coverage-baseline.txt`（见 § Measured Premises），Phase 1 不重复冻结。

- [X] T001 Capture the implement entry baseline into `.specify/specs/118-implement-branch-traceability/verification.md` (create it from `.specify/templates/verification-log-template.md` when absent): run `git status --porcelain` first — if every dirty entry is a known settle record disclosed by earlier stage receipts (the 113-scoped run-determination records `.specify/session/20261128T015944Z-run-determination-speckit-plan-r20261128t014100z-113-plan.md` and `.specify/session/20261128T021416Z-run-determination-speckit-tasks-r20261128t021357z-113-tasks.md`, both updated by this line's settle legs), commit them together as one disclosed records commit so the entry tree is clean; any other uncommitted path → STOP and surface it (fast-fail, never absorb); then record `baseline_commit=$(git rev-parse HEAD)`, `baseline_date`, `baseline_branch` and `baseline_tree_clean=clean` (FR-001, FR-005; A-04 / DM-001 / C-201 / C-301).
- [X] T002 [P] [blockedBy: T001] Create the fixture base tree `tests/fixtures/declared-branch-traceability/base/` — a minimal self-contained feature tree in the fixture's own id space: one definition line per anchor grammar (an FR definition, one line-start bold clause definition in its demo contract, a DM definition), a verification carrier with a clean baseline row, a branch-free demo source file and a rule-free demo skill text — so each test can copy it into a temp git repo before its overlay lands (FR-001; C-104, C-105, DM-002).
- [X] T003 [P] [blockedBy: T001] Create `.specify/specs/118-implement-branch-traceability/notes/` and record the pre-change measurements in `notes/pre-change-measurements.md` — entry baseline SHA and cleanliness by pointer to the T001 row (no second copy), `python3 scripts/python/sync-mirrors.py --check` exit status, and the runner `--names-out` interface confirmation; command + value + ISO date per row (FR-005; SC-006).

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 夹具场景、红先测试、检查器、owner 技能与模板槽位、镜像再生成——一切用户故事验证的共同前置。

**⚠️ CRITICAL**: 本阶段完成前，任何用户故事验证行都不得开始。

- [X] T004 [P] [blockedBy: T002] Add the scenario overlays under `tests/fixtures/declared-branch-traceability/` — `unanchored/`, `anchored/`, `dangling-anchor/`, `moved/`, `excluded/`, `deleted/`, `zero-branch/`, `mirror-pair/`, `capture-dirty/`, `text-conditional/` — each a patch applied onto `base/` by its test (FR-001…FR-003; SC-001, SC-003).
- [X] T005 [P] [blockedBy: T002, T004] Author the red-first checker tests in `tests/contract/test_declared_branch_check.py` — `test_cli_surface_and_exit_codes`, `test_candidate_enumeration_and_id_stability` (incl. the `text-conditional/` overlay family and the `deleted/` skip→`skipped_files[]` leg), `test_ledger_coverage_and_anchor_resolution` (incl. `test_moved_and_excluded_rows`, the zero-branch `declared=0` reading and the `new`-row `justification` validation), `test_inventory_determinism_and_capture_failure`, `test_mirror_deduplication_counts_source_once`, `test_untraceable_named_escalation` — each failing on its own missing checker behaviour with an explicit message, never an index error; pin hygiene: version floors, existence-checked surface paths, counts derived not hard-coded (FR-001…FR-004; SC-001, SC-003, SC-004).
- [X] T006 [P] [blockedBy: T002, T004] Author the red-first guard tests in `tests/contract/test_declared_branch_traceability.py` — `test_step0_capture_and_step8_rederive`, `test_reading_slots_and_gate_semantics`, `test_allowed_set_drift_guard` (mirror-closure assertion + literal-pinned test/fixture additions), `test_existing_gate_literals_preserved`, `test_owner_single_declaration_and_mirror_parity` — each failing with an explicit "reading marker missing" message (FR-005…FR-007; SC-005, SC-007).
- [X] T007 [blockedBy: T005, T006] Record the red-first evidence in `.specify/specs/118-implement-branch-traceability/notes/red-first-evidence.md` — run `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_declared_branch_check.py tests/contract/test_declared_branch_traceability.py -q` and paste the command verbatim, the real output and the exit status (Tests Mode ON gate).
- [X] T008 [blockedBy: T007] Implement the checker CLI surface and `collect` in `scripts/python/declared-branch-check.py` — `script_interface_cli` conventions (`-h`/`--version` before any action, undeclared option non-zero), exactly two actions `collect`/`derive`, baseline→tree enumeration (`git diff --name-only <baseline>` ∪ untracked via `git ls-files --others --exclude-standard`), the C-104 exclusion set and deleted-path skip, `MIRROR_PAIRS` source-side dedup, the single `BRANCH_PATTERNS` table (code + text conditionals), DM-002 fields with their declared value domains (`surface_class` derivation, `pattern_family` closed set), I-4 stable `candidate_id`, deterministic `(path, line, candidate_id)` order and `skipped_files[]` (FR-001; C-101…C-106; DM-002, DM-005).
- [X] T009 [blockedBy: T008] Implement `derive` in `scripts/python/declared-branch-check.py` — entry-baseline row gate (missing or dirty → named first-capture failure, exit 2), DM-003 ledger validation with per-candidate errors (incl. the `new`-row `justification`), existence-based anchor resolution (`FR-\d{3}` / `C-\d+(\.\d+)?` / `DM-\d{3}`, clause forms per the owner), counts over `new` rows only, wholesale sorted-key `test-evidence/declared-branches.json` write, exit codes 0/1/2 and the named untraceable list (FR-001…FR-004; C-107…C-112; DM-003…DM-005).
- [X] T010 [P] [blockedBy: T007] Author the owner-skill text in `skills/internal/implement-feature/SKILL.md` — additive lines only inside the declared regions: Step 0 entry-baseline capture (`baseline_commit` + `baseline_tree_clean` into the run's `verification.md`) and one Step 8 gate bullet carrying the declared-branch reading (re-derive on every re-validation, DM-006 slots, escalation shape as a pointer to § Test runs + `shared/guidelines/fast-fail.md`, moved/excluded/zero-branch boundary, gate-presence semantics) — declared exactly once; keep the Step 0 glob roots, Step 9 wiring and the no-raw-pytest rule intact (FR-003…FR-008; C-201…C-207).
- [X] T011 [P] [blockedBy: T007] Add the reading slots to `templates/verification-log-template.md` — `baseline_tree_clean=[clean|dirty]` in the Baseline section and a pointer-only "Declared-branch traceability reading" section (the three DM-006 keys) after the SC rows and before Joint acceptance, with comments pointing at the owner skill instead of restating rules; keep the evidence section between results and SC evaluation (FR-003, FR-007; C-203, C-306).
- [X] T012 [blockedBy: T008, T009, T010, T011] Regenerate the three mirrors with `python3 scripts/python/sync-mirrors.py --write` — `.specify/skills/internal/implement-feature/SKILL.md`, `.specify/templates/verification-log-template.md`, `.specify/scripts/python/declared-branch-check.py` — then verify `python3 scripts/python/sync-mirrors.py --check` exit 0; never hand-edit a mirror (FR-007; C-101, C-306).

**Checkpoint**: 夹具、红先证据、检查器、owner 文本与镜像就绪——用户故事验证可以开始。

---

## Phase 3: User Story 1 - 声明分支清单与可解析锚 (Priority: P1) 🎯 MVP

**Goal**: implement 收尾时读到声明分支清单——每个新增行为分支一行、锚可解析、三计数一致，读数写入 `verification.md`。

**Independent Test**: `anchored/` fixture → `derive` exit 0，declared=k traced=k untraceable=0；不依赖 US2/US3 的验证行。

**Checkpoint**: T013–T015 全绿后，同一树重放得到同一点名集合与计数（SC-003）。

- [X] T013 [US1] [blockedBy: T007, T009, T012] [green: contracts/checker-interface.contract.md#C-101] [green: contracts/checker-interface.contract.md#C-102] [green: contracts/checker-interface.contract.md#C-103] [green: contracts/checker-interface.contract.md#C-104] [green: contracts/checker-interface.contract.md#C-105] [green: contracts/checker-interface.contract.md#C-106] Verify the checker surface and candidate derivation: `tests/contract/test_declared_branch_check.py` (read-only) run with test_cli_surface_and_exit_codes, test_candidate_enumeration_and_id_stability (incl. the `text-conditional/` overlay family and the `deleted/` skip→`skipped_files[]` leg), test_mirror_deduplication_counts_source_once, plus a direct `collect` run whose output lists candidates and `skipped_files[]`; archive command + output under `.specify/specs/118-implement-branch-traceability/test-evidence/` (FR-001; SC-003).
- [X] T014 [US1] [blockedBy: T013] [green: contracts/checker-interface.contract.md#C-107] [green: contracts/checker-interface.contract.md#C-108] [green: contracts/checker-interface.contract.md#C-109] [green: contracts/checker-interface.contract.md#C-110] Verify ledger validation, anchor resolution and inventory regeneration: `tests/contract/test_declared_branch_check.py` (read-only) run with test_ledger_coverage_and_anchor_resolution (incl. the `new`-row `justification` leg) and the test_inventory_determinism_and_capture_failure determinism leg, plus two `derive` runs on the same fixture tree whose comparable projections (all fields except `generated_at`) are byte-identical; archive under `test-evidence/` (FR-001…FR-003; SC-003).
- [X] T015 [US1] [blockedBy: T012] [green: contracts/gate-reading.contract.md#C-201] [green: contracts/gate-reading.contract.md#C-202] [green: contracts/gate-reading.contract.md#C-203] Verify the Step 0 capture and Step 8 reading wiring: `tests/contract/test_declared_branch_traceability.py` (read-only) run of test_step0_capture_and_step8_rederive and test_reading_slots_and_gate_semantics (C-203 slot/consistency leg); confirm the template mirror carries `baseline_tree_clean` and the three DM-006 keys and the owner skill carries the reading marker exactly once; capture under `test-evidence/` (FR-003; SC-002 wiring).

---

## Phase 4: User Story 2 - 不可追溯分支同栏上送 (Priority: P1)

**Goal**: 无锚或悬空锚分支以与 NEW test name 相同的方式具名上送（位置 + 原因 + 所引锚）、计数、门项不通过；补锚后读数转绿。

**Independent Test**: `unanchored/` → exit 1 且点名 `DB-…@path:line (reason)`、untraceable=1；`anchored/` → exit 0、untraceable=0。

**Checkpoint**: T017 红/绿两相输出归档后，静默吸收计数为零（SC-004）。

- [X] T016 [US2] [blockedBy: T007, T009, T012] [green: contracts/checker-interface.contract.md#C-111] [green: contracts/checker-interface.contract.md#C-112] Verify exit codes and the first-capture failure: `tests/contract/test_declared_branch_check.py` (read-only) run with the test_cli_surface_and_exit_codes exit-code leg and the test_inventory_determinism_and_capture_failure capture-failure leg; on `capture-dirty/` (and a missing baseline row) `derive` exits 2 naming the first-capture failure and never emits zero counts; archive outputs under `test-evidence/` (FR-003, FR-004; A-04).
- [X] T017 [US2] [blockedBy: T016] [green: contracts/gate-reading.contract.md#C-204] [green: contracts/gate-reading.contract.md#C-205] [green: contracts/gate-reading.contract.md#C-206] Verify the untraceable escalation red/green pair: `tests/contract/test_declared_branch_check.py` (read-only) run with test_untraceable_named_escalation (C-204 leg) and test_ledger_coverage_and_anchor_resolution (the `moved`/`excluded` and zero-branch legs), and `tests/contract/test_declared_branch_traceability.py` (read-only) run of test_reading_slots_and_gate_semantics (C-205 gate-semantics leg incl. the exit-2 `not-evaluated` state); on fixtures: `unanchored/` → exit 1, untraceable=1, named `DB-…@path:line (reason)`; `dangling-anchor/` → the cited-but-unresolvable anchor named beside its row; `anchored/` → exit 0, declared=1 traced=1 untraceable=0; `moved/` → a single `moved` row outside the three counts; `excluded/` → one `excluded` row with its reason outside the three counts; `zero-branch/` → exit 0 with declared=0 traced=0 untraceable=0 present; archive red and green outputs plus the reading lines under `test-evidence/` (FR-002…FR-004; SC-001, SC-004).

---

## Phase 5: User Story 3 - 稳定封闭：新读数不改既有完成条件 (Priority: P2)

**Goal**: 允许差异集机械可判——集合外逐字节一致、集合内只增不改；守卫可演练红/绿；既有完成条件零变化。

**Independent Test**: 基线/当前按声明比较单元对照 + 标记临时删除演练转红 + 既有契约测试名称级零新增失败。

**Checkpoint**: T019 的演练记录与名称级比较归档后，稳定封闭可复算（SC-005/SC-006/SC-007）。

- [X] T018 [US3] [blockedBy: T013, T014, T015, T016, T017] [green: contracts/containment-guards.contract.md#C-301] [green: contracts/containment-guards.contract.md#C-302] [green: contracts/containment-guards.contract.md#C-303] [green: contracts/containment-guards.contract.md#C-304] Prove the containment claim against the entry baseline: run `tests/contract/test_declared_branch_traceability.py` (read-only) with test_allowed_set_drift_guard (C-303 mirror-closure fan-out assertion + literal-pinned new tests/fixture topic with `tests/` new-path equality), test_existing_gate_literals_preserved (C-304 structural invariants: no unexpanded placeholders, sentinel literals, 三连败/void text) and test_owner_single_declaration_and_mirror_parity (reading marker exactly once; mirror byte parity); `python3 scripts/python/sync-mirrors.py --check` exit 0; `git diff --name-only <T001 baseline_commit> -- skills scripts templates shared agents src tests` ⊆ the allowed set (three edited sources + three mirrors + two new tests + one fixture topic); `git diff <T001 baseline_commit> -- skills/internal/implement-feature/SKILL.md templates/verification-log-template.md scripts/python/declared-branch-check.py` shows added lines only, each inside its declared insertion region; archive the run outputs, diffs and the set comparison under `test-evidence/` (FR-005, FR-006; SC-005).
- [X] T019 [US3] [blockedBy: T018] [green: contracts/containment-guards.contract.md#C-305] [green: contracts/containment-guards.contract.md#C-306] [green: contracts/containment-guards.contract.md#C-307] [green: contracts/containment-guards.contract.md#C-308] Guard drill and no-regression: with the owner-skill edit committed, temporarily delete the reading marker line from `skills/internal/implement-feature/SKILL.md`, the `tests/contract/test_declared_branch_traceability.py` (read-only) run turns red, restore with `git checkout -- skills/internal/implement-feature/SKILL.md`, re-run green; owner-single-declaration + mirror-parity and literal-preservation legs pass; existing Completion Gate / sentinel / exit-code / state-machine contract tests stay green; record the drill, its teardown and the run outputs under `test-evidence/` (FR-006, FR-007; SC-005, SC-006, SC-007).

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: 快速上手实跑、自应用与最终 QC。

- [X] T020 [blockedBy: T019] Execute quickstart implementation-time scenarios 1–7 end to end with teardown and record the real output in `.specify/specs/118-implement-branch-traceability/notes/quickstart-run.md` (scenario 8's three implementation-time steps are carried by T019/T021/T022) (SC-001, SC-003, SC-004).
- [X] T021 [blockedBy: T020] [green: contracts/gate-reading.contract.md#C-207] Self-application: author the run ledger at `.specify/specs/118-implement-branch-traceability/test-evidence/declared-branch-classifications.json` covering every candidate derived from the entry baseline, then run `python3 scripts/python/declared-branch-check.py derive --baseline <T001 baseline_commit> --feature-dir .specify/specs/118-implement-branch-traceability` until exit 0; land the DM-006 reading in `verification.md` with the three counts consistent and `untraceable=0`, inventory in `test-evidence/` (FR-008; SC-002).
- [X] T022 [blockedBy: T021] Final QC: `python3 scripts/python/sync-mirrors.py --check` reports zero drift; run the two new modules plus the affected existing contract tests (`test_baseline_preflight_contract.py`, `test_evidence_binding_contract.py`, `test_gate_wiring_081.py`, `test_test_entry_guard.py`, `test_mirror_parity_suite.py`, `test_script_interface_contract.py`) through `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out <file>` and compare name-level `LC_ALL=C comm -13` against the baseline list captured by the `/speckit.implement` § Test runs owner before the edits — zero new failures; populate the smoke record in `verification.md` from the recorded quickstart green path and archive the runs under `test-evidence/` (FR-005…FR-007; SC-006, SC-007).

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T001 无前置；T002/T003 依赖 T001。
- **Foundational (Phase 2)**: T004 依赖 T002；T005/T006 依赖 T002,T004；T007 依赖 T005,T006（红先门）；T008 依赖 T007；T009 依赖 T008；T010/T011 依赖 T007（[P] 互不写同一文件）；T012 依赖 T008,T009,T010,T011。
- **User Stories (Phase 3–5)**: 均依赖 Foundational；US1 的 T013 依赖 T007,T009,T012，T014 依赖 T013，T015 依赖 T012；US2 的 T016 依赖 T007,T009,T012，T017 依赖 T016；US3 的 T018 依赖 T013…T017 全部，T019 依赖 T018。
- **Polish (Phase 6)**: T020 依赖 T019；T021 依赖 T020；T022 依赖 T021。

### User Story Dependencies

- **US1 (P1)**: Foundational 后可独立验证（anchored fixture 的清单 + 读数）。
- **US2 (P1)**: 共享 Foundational 的检查器与技能文本；其验证行在 US1 之后按任务序执行，但独立判据只依赖 unanchored/anchored fixture。
- **US3 (P2)**: 依赖 US1/US2 的验证行全部转绿——封闭声明比较的是完整实现面。

### Within Each User Story

- 红先证据（T007）先于任何实现行；检查器（T008→T009）先于技能/模板文本（T010/T011）的镜像扇出（T012）；验证行只读运行测试、写证据，不修改产品文件。

### Parallel Opportunities

- Setup: T002 与 T003 并行（T001 之后）。
- Foundational: T004 与（T002 之后）其后的 T005/T006 可并行；T010 与 T011 并行。
- 用户故事之间：US1 验证与 US2 验证可在 Foundational 完成后由不同执行者并行推进；US3 必须等两者。

---

## Parallel Example: User Story 2

```bash
# Red phase (unanchored overlay) and green phase (anchored overlay) are independent fixtures:
Task: "derive on tests/fixtures/declared-branch-traceability/unanchored/ -> expect exit 1, untraceable=1"
Task: "derive on tests/fixtures/declared-branch-traceability/anchored/   -> expect exit 0, untraceable=0"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: **US1 + US2**（两个 P1 故事共同构成独立可交付增量——清单没有上送就是橡皮图章，requirements 的 Why 明确两者缺一不可）。US3（P2）在 MVP 验证通过后追加。

1. 完成 Phase 1 → Phase 2（红先证据齐备后才实现）。
2. 完成 US1 验证（T013–T015）→ 独立验证清单与读数。
3. 完成 US2 验证（T016–T017）→ 红/绿两相可复现。
4. **STOP and VALIDATE**：逐故事按 Checkpoint 独立复核。
5. 追加 US3（T018–T019）与 Polish（T020–T022）。

### Incremental Delivery

1. Setup + Foundational → 基础就绪。
2. US1 → 清单可读、锚可解析 → 独立验证。
3. US2 → 不可追溯具名上送 → 独立验证（MVP 完成）。
4. US3 → 稳定封闭可判定 → 独立验证。
5. Polish → 自应用、快速上手实跑与最终 QC。

---

## Notes

- [P] 行 = 不同文件、无未完成依赖；同一文件永不由两行并行写。
- [Story] 标签只出现在用户故事阶段的行。
- 验证行以只读方式运行测试文件；测试文件只由其编写行（T005/T006）写入。
- 红先：T007 记录的失败必须先于 T008–T011；无红证据不得实现。
- 提交在任务或逻辑组边界进行；阶段边界提交前先过名称级回归 diff。
- `[~]` 优先于遗留 `[ ]`：延迟是带原因的移交，`[ ]` 是未完成。