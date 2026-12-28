# Tasks: Driver Stability Hardening — 驱动流程稳定性加固

**Branch**: `114-driver-stability-hardening` | **Date**: 2026-11-29 | **Spec**: `.specify/specs/114-driver-stability-hardening/requirements.md` | **Plan**: `plan.md`

## Definition of Done (DoD)

1. 全部任务行 `[X]`；18 条契约条款（C-101…C-112、C-201…C-206）在其绿点行首次转绿且无悬挂。
2. 新增契约测试经 `scripts/bash/run-tests.sh` 通过；既有 watcher/driver 测试零新增失败名。
3. 稳定性边界可机械核对：阶段序列、哨兵字面量、watcher 判定/退出码、分解/快车道、测试预算槽位零差异。
4. `SKILL.md` 只含指针；每条义务在其 owner 参考出现一次（重复计数为零）。
5. 两载体状态一致（索引行与详情文件），记录与收尾回执齐备。

**DoD Status**: green

## Completion Gate

- **GATE-1**: 绿点分区完备——18 条款各恰一行认领，认领行序与条款序单调。
- **GATE-2**: Tests Mode ON——测试编写行先于实现行（红先绿后），测试文件由 T003/T004 编写。
- **GATE-3**: 稳定性差异为零——sentinel/watcher 退出码/阶段序列/分解/快车道相关契约测试前后失败名 diff 为空。
- **GATE-4**: 零新存储/派发/网络——`git diff` 不含新 store、注册表、服务或传输面。

## Environment Prerequisites

- 测试唯一入口：`scripts/bash/run-tests.sh`；本 worktree 需 `SPECKIT_PYTHON=/usr/local/bin/python3`（`bash scripts/bash/run-tests.sh --help` 可复验；裸测试 CLI 禁用）。
- 已知基线：全量套件在 2026-11-28 三次运行中失败名集合不稳定（229/236/220）；本特性的回归以**定向集 + 名称级 diff**判定，并在证据头记录该背景。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。
- **[Story]**: 用户故事标签（`[US1]`…`[US4]`），只出现在用户故事阶段的行。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。18 条分区：driver-process-obligations C-101/C-102 → T011；C-103/C-104/C-105 → T012；C-106/C-107 → T013；C-108 → T014；attribution-envelope C-201…C-206 → T015；driver-process C-109/C-110/C-111/C-112 → T016。认领行序与条款序单调一致；测试编写行不携带 `[green:]`。

### Task State Sigil (REQUIRED)

`- [ ]` 未开始；`- [>]` 进行中；`- [X]` 已完成。任何任务行 MUST 以前述三态之一开头。

## Path Conventions

- **框架源（编辑面）**: `skills/external/sdd-loop-driver/**`、`templates/gitignore-specify-template`、`tests/**`。
- **生成面（MUST NOT 手改）**: `.specify/skills/**`（由 `sync-mirrors.py` 投影）；本特性无命令副本变更。
- **共享写入面（串行）**: `references/stage-prompts.md`、`references/dispatch-recipes.md`、`references/watch-model.md`、`references/state-awareness.md`、`scripts/stage-runner.sh`、`tests/contract/test_attribution_envelope.py`、`tests/contract/test_driver_stability_process.py` — 同一文件永不由两行并行写。
- **只读面**: `requirements.md`、`plan.md`、`contracts/`、`data-model.md`、`quickstart.md`、`research.md`、`feature-ref.md`（plan-owned）；`.specify/features.md` 与详情只做状态行。

## Requirement Coverage Map

| FR | Tasks | FR | Tasks |
|----|-------|----|-------|
| FR-001 | T005, T006, T011 | FR-008 | T010, T014 |
| FR-002 | T005, T006, T011 | FR-009 | T003, T005, T015 |
| FR-003 | T006, T012 | FR-010 | T007, T008, T014 |
| FR-004 | T006, T012 | FR-011 | T016, T017 |
| FR-005 | T006, T012 | FR-012 | T006, T009, T016 |
| FR-006 | T006, T013 | FR-013 | T002, T016 |
| FR-007 | T002, T006, T013 | | |

## Clause Coverage & Green Partition

| Contract | Clauses | Green tasks |
|----------|---------|-------------|
| driver-process-obligations | C-101…C-112 | C-101/C-102→T011；C-103/C-104/C-105→T012；C-106/C-107→T013；C-108→T014；C-109/C-110/C-111/C-112→T016 |
| attribution-envelope | C-201…C-206 | C-201…C-206→T015 |

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create the fixture tree `tests/fixtures/driver-stability/` with case directories `merged-tree-red/`, `status-gate-missing/`, `base-missing/`, `u1-ambiguous/`, `runtime-backups/` (each carrying `.gitkeep`) and the evidence directory `.specify/specs/114-driver-stability-hardening/test-evidence/` (FR-001, FR-003, FR-004, FR-005, FR-008).
- [X] T002 Capture the pre-change readings in `.specify/specs/114-driver-stability-hardening/test-evidence/pre-change.md`: runner pid/status lines carry no `run=`; watcher `classify_pair` requires line+run; `.specify/.gitignore` covers `.tmp/`; code-review `base --spec` exits 2 without a record; the unstable full-suite background (229/236/220) — command, reading and ISO date per row (FR-007, FR-013).

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T003 [P] [blockedBy: T001] Author the red-first attribution-envelope tests in `tests/contract/test_attribution_envelope.py`: a runner invoked with a run id writes `run=` on pid/status/heartbeat; without it the old format is preserved; watcher reads `own` vs legacy — each failing on its own missing behaviour (C-201…C-206).
- [X] T004 [P] [blockedBy: T001] Author the red-first process-gate tests in `tests/contract/test_driver_stability_process.py`: post-merge comparison blocks before flip; implement status gate refuses inconsistent carriers; review base carriage is named; U1 ambiguity stops; runtime backups stay under the ignored root — each failing on its own missing behaviour (C-101…C-108, C-112).
- [X] T005 [blockedBy: T003] Implement the `run=` envelope in `skills/external/sdd-loop-driver/scripts/stage-runner.sh`: accept `--run-id <id>` (or env fallback), append `run=<id>` to pid/status/heartbeat lines when supplied, keep the old format and all verdicts unchanged (FR-009, FR-011).
- [X] T006 [blockedBy: T004] Land the driver-reference obligations in `skills/external/sdd-loop-driver/references/stage-prompts.md`: post-merge re-measure step (integration tree, before flip), U1 fail-closed, implement U4 status gate, review payload base/head, commit-grouping disclosure, baseline drift — pointers to owners, no restatement (FR-001…FR-007, FR-012).
- [X] T007 [blockedBy: T004] Update `references/dispatch-recipes.md`: integration close order (re-measure before completion/flip), runtime roots under `.specify/.tmp/sdd-loop/`, host fallback pointer (FR-008, FR-010).
- [X] T008 [P] [blockedBy: T004] Add the host-timeout fallback section to `references/watch-model.md`: once snapshot + host monitor, reading fields, no verdict change (FR-010).
- [X] T009 [P] [blockedBy: T004] Add the reading-field pointer to `references/state-awareness.md` (`requested/effective/effective_reason`, `host-tool-timeout`) without copying the fact table (FR-012).
- [X] T010 [blockedBy: T004] Runtime-root ignore parity: confirm `.specify/.gitignore` covers `.tmp/`; if a backup-specific rule is needed, add it to `templates/gitignore-specify-template` and the installed copy in the same change (FR-008).

## Phase 3: User Story 1 - 合并后、翻转前重测 (Priority: P1) 🎯

- [X] T011 [US1] [blockedBy: T005, T006] [green: contracts/driver-process-obligations.contract.md#C-101] [green: contracts/driver-process-obligations.contract.md#C-102] Verify the post-merge gate on the seeded `merged-tree-red` fixture: the reading is recorded with command/paths/verdict, new failures block the flip, and a zero-new reading permits it (FR-001, FR-002).

## Phase 4: User Story 2 - 完成条件闭合 (Priority: P1)

- [X] T012 [US2] [blockedBy: T005, T006] [green: contracts/driver-process-obligations.contract.md#C-103] [green: contracts/driver-process-obligations.contract.md#C-104] [green: contracts/driver-process-obligations.contract.md#C-105] Verify the three negative fixtures: inconsistent status carriers refused, missing review base fails closed, ambiguous U1 spec dirs stop with candidates (FR-003, FR-004, FR-005).

## Phase 5: User Story 3 - 运行期记录与归属信封 (Priority: P1)

- [X] T013 [US3] [blockedBy: T006] [green: contracts/driver-process-obligations.contract.md#C-106] [green: contracts/driver-process-obligations.contract.md#C-107] Verify mixed-commit disclosure and one-time baseline drift recording on the fixtures (FR-006, FR-007).
- [X] T014 [US3] [blockedBy: T007, T010] [green: contracts/driver-process-obligations.contract.md#C-108] Verify `git status --porcelain` is empty after a run with merge backups, retained backups live under the runtime root, and the host fallback reading is recorded (FR-008, FR-010).
- [X] T015 [US3] [blockedBy: T003, T005] [green: contracts/attribution-envelope.contract.md#C-201] [green: contracts/attribution-envelope.contract.md#C-202] [green: contracts/attribution-envelope.contract.md#C-203] [green: contracts/attribution-envelope.contract.md#C-204] [green: contracts/attribution-envelope.contract.md#C-205] [green: contracts/attribution-envelope.contract.md#C-206] Verify the envelope contract both ways: `run=` present → watcher `own`; absent → old format; no verdict or exit-code change (FR-009).

## Phase 6: User Story 4 - 提交分组与指针纪律 (Priority: P2)

- [X] T016 [US4] [blockedBy: T006, T009] [green: contracts/driver-process-obligations.contract.md#C-109] [green: contracts/driver-process-obligations.contract.md#C-110] [green: contracts/driver-process-obligations.contract.md#C-111] [green: contracts/driver-process-obligations.contract.md#C-112] Verify pointer-only `SKILL.md`, evidence anchors in plan/contracts, and the stability boundary: sentinel/watcher/exit-code/stage-sequence contract tests show zero diff (FR-011…FR-013).

## Phase 7: Polish & Cross-Cutting

- [X] T017 [blockedBy: T011, T012, T013, T014, T015, T016] Mirror and regression: run `sync-mirrors.py` and re-run the affected contract tests plus the new suites through `scripts/bash/run-tests.sh`; compare failed names against the pre-change targeted baseline (zero new) (FR-011).
- [X] T018 [blockedBy: T017] Close the stage: update both status carriers to `Implemented` only after the closure checker accepts; write the stage evidence index; no push (FR-004, FR-011).