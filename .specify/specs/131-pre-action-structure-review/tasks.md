# Tasks: Pre-Action Structure Review（行动前结构审视）

**Requirement ID**: 131
**Requirement Key**: 131-pre-action-structure-review
**Related Feature**: 131 Pre-Action Structure Review（行动前结构审视）
**Input**: Design documents from `.specify/specs/131-pre-action-structure-review/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 24 clauses C-01…C-24), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `e72ff3f9b`（approved baseline；plan_constraint active）；feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；Expected Artifact Set `standard` 77 成员（standard-spec-stage 13 / feature-delivery 61 / pinned-test 1 / lifecycle-target 2）；Fact Impact Sweep `affected: 1`（`tests/contract/test_declaration_facts.py` 仅加性 `POST_131_FACT_KEYS`）；4 契约 24 条款（C-01…C-24）；48 个夹具文件（records 17 / mutations 5 / scenarios 26）；5 守卫模块

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求测试先于实现（Red-Green-Refactor）；本特性属 doc-feature 形态（owner 定义 / 声明 fact / 只读引擎 / 守卫与夹具），测试形态为 5 个结构契约守卫模块 `tests/contract/test_structure_review_{owner,declarations,judgement,readonly,scenarios}.py` + `tests/fixtures/structure-review/**` 48 文件，全部经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）运行、红先于实现；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T011），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US1…US4 为 P1；US5、US6 为 P2）；每个故事按 doc-feature 形态推进：author-section（owner 定义 / fact 条目 / 引擎 / 注册行）→ mirror-parity（既有 `sync-mirrors.py` 扇出并逐对核对）→ guard-verify（经唯一入口跑契约守卫转绿）→ refresh-verify（终态复采）。5 个守卫模块与 48 个夹具在 Foundational 先红并阻塞全部实现编辑；共享 implement 行按条款序认领绿点（`[green:]` 24 条款各恰一次）。

**Evidence sink**: runtime evidence lands under `.specify/specs/131-pre-action-structure-review/test-evidence/`（= plan 声明的证据落点类；`notes/` 不在 plan 声明范围，故 pre-change measurements / red-first evidence / quickstart run 均落 `test-evidence/`）；`coverage-baseline.txt` 为 tasks 阶段固定冻结基线（spec 根，冻结时排除本 spec）。`verification.md` 是 red-run record / SC 证据 / smoke record / Completion Gate readings 的唯一承载文件。

## Definition of Done (DoD)

- DoD-1: 三份框架源与一处注册行落地：`shared/definitions/pre-action-structure-review-definitions.md`（含义唯一 owner，固定章节形态与所有权声明，仅指针引用 fact 与集成 owner）、`shared/declarations/facts/pre-action-structure-review.yaml`（八 statement 键按 clarify 固定值与顺序、block-subset v1）、`shared/declarations/contract.yaml` 追加注册行、`scripts/python/structure-review-check.py`（只读确定性引擎，全值经 `declaration_reader.load_fact`）
- DoD-2: 四份运行时镜像经 `sync-mirrors.py --write` 生成、`--check` 零新增漂移、`cmp` 逐字节一致；源与镜像同 fixture 同判定
- DoD-3: 5 个契约守卫模块与 48 个夹具文件落成并经唯一入口 `scripts/bash/run-tests.sh` 红先绿后；四必名 seeded 场景 + 形态腿 + 支撑腿 + over-split 两腿 + seeded-red 翻转腿 + 事实变异演练全部成立；既有 `tests/contract/test_declaration_facts.py` 仅加性 `POST_131_FACT_KEYS` 不削弱断言
- DoD-4: 集成边界成立：FR-021 集成 owner 两树逐字节未变、零复述扫描、flow-class 轴不动、确认门控权威、MIEB 零引用、常驻指令层不新增小节；零第二机制/存储/注册表
- DoD-5: 范围闭合：变更集 ⊆ Expected Artifact Set（77 成员）∪ 证据落点类（含 spec 根 `coverage-baseline.txt`）；生命周期两载体同步；确定性门绿
- DoD-6: `verification.md` 收口：SC-001…SC-010 逐条读数（final 路径 SC-001…SC-007 = pass）、smoke 记录、red-run record、Completion Gate 读数齐全

**DoD Status**: pending

## Completion Gate

- GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: derive the related test set mechanically from the changed paths with `targeted-set-v1` (algorithm owner: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3), record `stage_base`, `changed_paths`, `selection_basis`, and the selected paths, run the selected set via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <selected paths> -q --names-out <names-file>`, and require the `comm -13` name-level diff against the implement-entry frozen baseline to be empty (baseline path / baseline-slot full-suite scope / comparison form owner: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2; `--names-out` capture run form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/131-pre-action-structure-review/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/131-pre-action-structure-review/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001…SC-007) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/131-pre-action-structure-review/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/131-pre-action-structure-review/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/131-pre-action-structure-review/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/131-pre-action-structure-review/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/131-pre-action-structure-review/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/131-pre-action-structure-review/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/131-pre-action-structure-review/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/131-pre-action-structure-review/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/131-pre-action-structure-review/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（1 条：`tests/contract/test_declaration_facts.py` 的精确键集断言）与 `### Expected Artifact Set` 的 77 成员 + 证据落点类（族类一行，非 EAS 第 78 成员）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/131-pre-action-structure-review/requirements.md` | verify | T002 | verbatim Input re-check (read-only unless mismatch) |
| 2 | expected-artifact | `.specify/specs/131-pre-action-structure-review/checklists/requirements.md` | update | T032 | checklist notes refreshed with implement gate readings |
| 3 | expected-artifact | `.specify/specs/131-pre-action-structure-review/plan.md` | verify | T001 | plan baseline; allowed-delta derives from it |
| 4 | expected-artifact | `.specify/specs/131-pre-action-structure-review/research.md` | verify | T001 | Q1–Q8 / M-01…M-12 design input |
| 5 | expected-artifact | `.specify/specs/131-pre-action-structure-review/data-model.md` | verify | T001 | E-1…E-11 / I-01…I-13 / V-01…V-16 drive fixtures and assertions |
| 6 | expected-artifact | `.specify/specs/131-pre-action-structure-review/quickstart.md` | verify | T031 | S-1…S-4 rehearsal writes `test-evidence/quickstart-run.md` |
| 7 | expected-artifact | `.specify/specs/131-pre-action-structure-review/contracts/owner-and-declarations.contract.md` | verify | T003, T004, T012, T013, T014, T026, T027, T028, T037 | C-01…C-07 green-point partition |
| 8 | expected-artifact | `.specify/specs/131-pre-action-structure-review/contracts/engine-and-cli.contract.md` | verify | T005, T015, T018, T023, T024 | C-08…C-13 green-point partition |
| 9 | expected-artifact | `.specify/specs/131-pre-action-structure-review/contracts/reading-and-degree.contract.md` | verify | T005, T016, T018, T020, T023, T024 | C-14…C-20 green-point partition |
| 10 | expected-artifact | `.specify/specs/131-pre-action-structure-review/contracts/scenarios-and-guards.contract.md` | verify | T007, T010, T022, T029, T030, T034 | C-21…C-24 green-point partition |
| 11 | expected-artifact | `.specify/specs/131-pre-action-structure-review/feature-ref.md` | verify | T001, T003 | FR→clause 25 rows / SC→evidence 10 rows / mirror mapping |
| 12 | expected-artifact | `.specify/specs/131-pre-action-structure-review/tasks.md` | verify | T036 | tasks-stage artifact; consumed and state-updated by implement |
| 13 | expected-artifact | `.specify/specs/131-pre-action-structure-review/verification.md` | produce | T011, T035, T036 | red-run record, SC blocks, smoke record, Completion Gate readings |
| 14 | expected-artifact | `shared/definitions/pre-action-structure-review-definitions.md` | produce | T012 | concept-meaning single owner（C-01） |
| 15 | expected-artifact | `shared/declarations/facts/pre-action-structure-review.yaml` | produce | T013 | machine-read domain single owner（C-02） |
| 16 | expected-artifact | `shared/declarations/contract.yaml` | update | T014 | append-only flat registration line（C-03） |
| 17 | expected-artifact | `scripts/python/structure-review-check.py` | produce | T015, T016, T018, T020, T023 | read-only deterministic engine（core + incremental checks） |
| 18 | expected-artifact | `.specify/shared/definitions/pre-action-structure-review-definitions.md` | produce | T025 | mirror generated by `sync-mirrors.py --write`（C-06） |
| 19 | expected-artifact | `.specify/shared/declarations/facts/pre-action-structure-review.yaml` | produce | T025 | mirror generated by `sync-mirrors.py --write`（C-06） |
| 20 | expected-artifact | `.specify/shared/declarations/contract.yaml` | update | T025 | mirror generated by `sync-mirrors.py --write`（C-06） |
| 21 | expected-artifact | `.specify/scripts/python/structure-review-check.py` | produce | T025 | mirror generated by `sync-mirrors.py --write`（C-06） |
| 22 | expected-artifact | `tests/contract/test_structure_review_owner.py` | produce | T003 | guard module（C-21） |
| 23 | expected-artifact | `tests/contract/test_structure_review_declarations.py` | produce | T004 | guard module（C-21） |
| 24 | expected-artifact | `tests/contract/test_structure_review_judgement.py` | produce | T005 | guard module（C-21） |
| 25 | expected-artifact | `tests/contract/test_structure_review_readonly.py` | produce | T006 | guard module（C-21） |
| 26 | expected-artifact | `tests/contract/test_structure_review_scenarios.py` | produce | T007 | guard module（C-21） |
| 27 | expected-artifact | `tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml` | produce | T008 | judgement green fixture（C-21） |
| 28 | expected-artifact | `tests/fixtures/structure-review/records/digest-mismatch.reading.yaml` | produce | T008 | red fixture：`digest-mismatch`（C-21） |
| 29 | expected-artifact | `tests/fixtures/structure-review/records/class-shape-contradiction.reading.yaml` | produce | T008 | red fixture：`class-shape`（C-21） |
| 30 | expected-artifact | `tests/fixtures/structure-review/records/class-evidence-missing.reading.yaml` | produce | T008 | red fixture：`class-evidence-missing`（C-21） |
| 31 | expected-artifact | `tests/fixtures/structure-review/records/duplicate-unit-id.reading.yaml` | produce | T008 | red fixture：`graph-well-formedness`（C-21） |
| 32 | expected-artifact | `tests/fixtures/structure-review/records/forward-edge.reading.yaml` | produce | T008 | red fixture：`graph-well-formedness`（C-21） |
| 33 | expected-artifact | `tests/fixtures/structure-review/records/edge-consumption-mismatch.reading.yaml` | produce | T008 | red fixture：`graph-well-formedness`（C-21） |
| 34 | expected-artifact | `tests/fixtures/structure-review/records/top-level-unit-divergence.reading.yaml` | produce | T008 | red fixture：`unit-set-divergence`（C-21） |
| 35 | expected-artifact | `tests/fixtures/structure-review/records/refusal-missing-evidence.reading.yaml` | produce | T008 | red fixture：`refusal-incomplete`（C-21） |
| 36 | expected-artifact | `tests/fixtures/structure-review/records/rebaseline-supersession.reading.yaml` | produce | T008 | green fixture：valid supersession（C-21） |
| 37 | expected-artifact | `tests/fixtures/structure-review/records/missing-block.reading.yaml` | produce | T008 | input-error fixture：`block-missing`（C-21） |
| 38 | expected-artifact | `tests/fixtures/structure-review/records/block-unreadable.reading.yaml` | produce | T008 | input-error fixture：`block-unreadable`（C-21） |
| 39 | expected-artifact | `tests/fixtures/structure-review/records/unexpected-field.reading.yaml` | produce | T008 | input-error fixture：`block-field-unexpected`（C-21） |
| 40 | expected-artifact | `tests/fixtures/structure-review/records/zero-unit-trivial.reading.yaml` | produce | T008 | red fixture：`class-shape`（C-21） |
| 41 | expected-artifact | `tests/fixtures/structure-review/records/must-not-decompose-single-unit.reading.yaml` | produce | T008 | green fixture：must-not-decompose single unit（C-21） |
| 42 | expected-artifact | `tests/fixtures/structure-review/records/must-not-decompose-wrong-code.reading.yaml` | produce | T008 | red fixture：`class-shape`（C-21） |
| 43 | expected-artifact | `tests/fixtures/structure-review/records/degraded-not-evaluated.reading.yaml` | produce | T008 | green fixture：faithfully rendered degradation（C-21） |
| 44 | expected-artifact | `tests/fixtures/structure-review/mutations/facts-margin-half.yaml` | produce | T009 | mutation copy：margin 0.125（C-23） |
| 45 | expected-artifact | `tests/fixtures/structure-review/mutations/facts-margin-out-of-domain.yaml` | produce | T009 | mutation copy：non-positive margin（C-23） |
| 46 | expected-artifact | `tests/fixtures/structure-review/mutations/facts-ceiling-two.yaml` | produce | T009 | mutation copy：ceiling 2（C-23） |
| 47 | expected-artifact | `tests/fixtures/structure-review/mutations/facts-ceiling-below-two.yaml` | produce | T009 | mutation copy：ceiling < 2（C-23） |
| 48 | expected-artifact | `tests/fixtures/structure-review/mutations/facts-ceiling-non-integer.yaml` | produce | T009 | mutation copy：non-integer ceiling（C-23） |
| 49 | expected-artifact | `tests/fixtures/structure-review/scenarios/typo-fix/typo-fix.reading.yaml` | produce | T010 | named scenario input：typo-fix（C-22） |
| 50 | expected-artifact | `tests/fixtures/structure-review/scenarios/typo-fix/expected.json` | produce | T010 | named scenario expectation：typo-fix（C-22） |
| 51 | expected-artifact | `tests/fixtures/structure-review/scenarios/multi-artifact/multi-artifact.reading.yaml` | produce | T010 | named scenario input：multi-artifact（C-22） |
| 52 | expected-artifact | `tests/fixtures/structure-review/scenarios/multi-artifact/expected.json` | produce | T010 | named scenario expectation：multi-artifact（C-22） |
| 53 | expected-artifact | `tests/fixtures/structure-review/scenarios/atomic-acceptance/atomic-acceptance.reading.yaml` | produce | T010 | named scenario input：atomic-acceptance（C-22） |
| 54 | expected-artifact | `tests/fixtures/structure-review/scenarios/atomic-acceptance/expected.json` | produce | T010 | named scenario expectation：atomic-acceptance（C-22） |
| 55 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/over-split.reading.yaml` | produce | T010 | named scenario input：over-split（C-22） |
| 56 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/expected.json` | produce | T010 | named scenario expectation：over-split（C-22） |
| 57 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/ceiling-two.reading.yaml` | produce | T010 | over-split extra leg input：ceiling-two（C-22） |
| 58 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/ceiling-two.expected.json` | produce | T010 | over-split extra leg expectation：ceiling-two（C-22） |
| 59 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/reordered.reading.yaml` | produce | T010 | over-split extra leg input：reordered（C-22） |
| 60 | expected-artifact | `tests/fixtures/structure-review/scenarios/over-split/reordered.expected.json` | produce | T010 | over-split extra leg expectation：reordered（C-22） |
| 61 | expected-artifact | `tests/fixtures/structure-review/scenarios/single-writer/single-writer.reading.yaml` | produce | T010 | shape leg input：single-writer（C-22） |
| 62 | expected-artifact | `tests/fixtures/structure-review/scenarios/single-writer/expected.json` | produce | T010 | shape leg expectation：single-writer（C-22） |
| 63 | expected-artifact | `tests/fixtures/structure-review/scenarios/fixed-order/fixed-order.reading.yaml` | produce | T010 | shape leg input：fixed-order（C-22） |
| 64 | expected-artifact | `tests/fixtures/structure-review/scenarios/fixed-order/expected.json` | produce | T010 | shape leg expectation：fixed-order（C-22） |
| 65 | expected-artifact | `tests/fixtures/structure-review/scenarios/no-carrier/no-carrier.reading.yaml` | produce | T010 | shape leg input：no-carrier（C-22） |
| 66 | expected-artifact | `tests/fixtures/structure-review/scenarios/no-carrier/expected.json` | produce | T010 | shape leg expectation：no-carrier（C-22） |
| 67 | expected-artifact | `tests/fixtures/structure-review/scenarios/bot-request/bot-request.reading.yaml` | produce | T010 | support leg input：automated surface（C-22） |
| 68 | expected-artifact | `tests/fixtures/structure-review/scenarios/bot-request/expected.json` | produce | T010 | support leg expectation：automated surface（C-22） |
| 69 | expected-artifact | `tests/fixtures/structure-review/scenarios/reentry/reentry.reading.yaml` | produce | T010 | support leg input：unchanged re-entry（C-22） |
| 70 | expected-artifact | `tests/fixtures/structure-review/scenarios/reentry/expected.json` | produce | T010 | support leg expectation：unchanged re-entry（C-22） |
| 71 | expected-artifact | `tests/fixtures/structure-review/scenarios/degraded-facts/degraded-facts.reading.yaml` | produce | T010 | support leg input：degradation（C-22） |
| 72 | expected-artifact | `tests/fixtures/structure-review/scenarios/degraded-facts/expected.json` | produce | T010 | support leg expectation：degradation（C-22） |
| 73 | expected-artifact | `tests/fixtures/structure-review/scenarios/missing-block/missing-block.reading.yaml` | produce | T010 | support leg input：missing block（C-22） |
| 74 | expected-artifact | `tests/fixtures/structure-review/scenarios/missing-block/expected.json` | produce | T010 | support leg expectation：missing block（C-22） |
| 75 | expected-artifact | `tests/contract/test_declaration_facts.py` | update | T014 | only additive `POST_131_FACT_KEYS` union; existing assertions unweakened |
| 76 | expected-artifact | `.specify/features/131-pre-action-structure-review.md` | update | T037 | lifecycle carrier synced（status tracking / key changes / last updated） |
| 77 | expected-artifact | `.specify/features.md` | update | T037 | 131 row synced; `**Total Features**` stays 124; only the 131 row |
| 78 | affected-pinned-test | `tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope` | execute re-pin | T014 | F-5 affected: add `POST_131_FACT_KEYS = {"pre-action-structure-review"}` and union it in; no existing assertion weakened |
| 79 | evidence-sink (class) | `.specify/specs/131-pre-action-structure-review/test-evidence/` path family + `.specify/specs/131-pre-action-structure-review/coverage-baseline.txt` | produce | T001, T002, T011, T017, T019, T021, T022, T024, T026, T027, T028, T029, T030, T031, T032, T033, T034, T035, T036, T037, T038 | plan evidence-sink class（非 EAS 成员）；`coverage-baseline.txt` 为 tasks 阶段冻结基线，implement 预检复采 |

- **Fact Impact Sweep**: the single `affected` entry（`tests/contract/test_declaration_facts.py` 的精确键集断言）已由 T014 同趟更新（仅加性 `POST_131_FACT_KEYS`）；F-1…F-4 零命中；其余 `coincidental` 命中不改动。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 tasks/plan 阶段已落盘、implement 只消费或复验的成员（与 128/129 先例同形的窄扩展）。

### FR Coverage

| FR | Owning task(s) |
|----|----------------|
| FR-001 | T002, T037 |
| FR-002 | T003, T012 |
| FR-003 | T004, T013, T014, T015, T023, T029 |
| FR-004 | T003, T027 |
| FR-005 | T003, T027 |
| FR-006 | T012, T016, T026 |
| FR-007 | T016, T023 |
| FR-008 | T012, T016 |
| FR-009 | T012, T016 |
| FR-010 | T012, T018, T019 |
| FR-011 | T018, T019 |
| FR-012 | T012, T020, T021, T029 |
| FR-013 | T012, T020, T021 |
| FR-014 | T012, T020, T021, T029 |
| FR-015 | T012, T020, T021 |
| FR-016 | T012, T016, T022 |
| FR-017 | T012, T016, T018, T020, T023 |
| FR-018 | T012, T016, T023 |
| FR-019 | T005, T015, T018, T023, T024 |
| FR-020 | T004, T015, T023, T024 |
| FR-021 | T003, T012, T026, T030 |
| FR-022 | T003, T026 |
| FR-023 | T025, T028, T030, T033 |
| FR-024 | T007, T010, T022, T034 |
| FR-025 | T014, T030, T034, T037 |

### SC Coverage

| SC | Path | Owning task(s) |
|----|------|----------------|
| SC-001 | final | T003, T012, T026, T035 |
| SC-002 | final | T004, T013, T029, T035 |
| SC-003 | final | T007, T010, T016, T017, T035 |
| SC-004 | final | T005, T018, T019, T035 |
| SC-005 | final | T007, T020, T021, T029, T035 |
| SC-006 | final | T007, T016, T022, T035 |
| SC-007 | final | T005, T006, T023, T024, T035 |
| SC-008 | supporting | T003, T026, T027, T030, T035 |
| SC-009 | supporting | T004, T006, T025, T028, T030, T035 |
| SC-010 | supporting | T002, T007, T011, T029, T030, T034, T035, T036 |

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NNN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython >=3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-18)

```text
$ git rev-parse HEAD
9240aa129d3427ad859dd3ce028b6da91cff7584
$ python3 .specify/scripts/python/sync-mirrors.py --check | tail -n 1
ok    shared/ == .specify/shared/ (140 files, byte-identical)   # rc=0
$ wc -l shared/definitions/subagent-definitions.md shared/declarations/facts/concurrency-class.yaml shared/declarations/facts/serial-reason.yaml shared/declarations/facts/effective-concurrency.yaml shared/declarations/facts/concurrency-slot-and-reserve.yaml shared/declarations/facts/concurrency-contract.yaml shared/guidelines/task-complexity-rubric.md shared/guidelines/confirmation-gates.md shared/definitions/flow-class-definitions.md
224 / 58 / 62 / 35 / 33 / 71 / 19 / 149 / 294
$ wc -l scripts/python/declaration_reader.py scripts/python/script_interface_cli.py scripts/python/concurrency-check.py scripts/python/sync-mirrors.py
496 / 642 / 1575 / 861
$ grep -n '^ACTIONS' scripts/python/concurrency-check.py
69:ACTIONS = ("classify", "serial-reason", "reading", "coverage", "capability")
$ git grep -i -l mieb -- shared scripts skills templates tests src .specify/shared .specify/scripts .specify/instructions.md .specify/constitution.md | wc -l
0
$ git grep -l -e pre-action-structure -e structure-review -- shared scripts skills templates tests src | wc -l
0
$ wc -c .specify/instructions.md templates/instructions-template.md
42942 .specify/instructions.md
39104 templates/instructions-template.md
$ grep -n 'INSTRUCTIONS_BUDGET_BYTES=' scripts/bash/generate-instructions.sh
131:INSTRUCTIONS_BUDGET_BYTES=43008
$ echo "live=$(grep -c '^## ' .specify/instructions.md) template=$(grep -c '^## ' templates/instructions-template.md)"
live=44 template=43
$ grep -nE 'POST_094_FACT_KEYS|POST_105_FACT_KEYS|POST_110_FACT_KEYS|PRE_EXISTING_CONTRACT_KEYS' tests/contract/test_declaration_facts.py | cut -d: -f1 | sort -n | uniq
44 / 54 / 62 / 67 / 285 / 461 / 463 / 464 / 466
$ grep -c '^    - code:' shared/declarations/facts/serial-reason.yaml
6
$ wc -l shared/declarations/contract.yaml   # tail: 110 context-classes: shared/declarations/facts/context-classes.yaml
110 shared/declarations/contract.yaml
$ python3 - # count plan.md § Expected Artifact Set data rows
eas_rows=77 categories={'standard-spec-stage': 13, 'feature-delivery': 61, 'pinned-test': 1, 'lifecycle-target': 2}
   trap form: naive `grep '^| '` over the section returns 78 — the header row is included; data rows = 77
$ python3 .specify/scripts/python/account-clause-coverage.py .specify/specs/131-pre-action-structure-review --freeze | wc -l
787   # frozen baseline excludes this spec; written to coverage-baseline.txt
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:131-pre-action-structure-review"
flow_class: execution / flow_type: - / source: declaration   # rc=0
```

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 编辑前冻结基线、委托原文复验与证据落点就绪；两条 Setup 行写目标互不相交。

- [ ] T001 [P] Record edit-before baseline measurements in `.specify/specs/131-pre-action-structure-review/test-evidence/pre-change-measurements.md`: re-run and paste command + full output + 2026-12-18 date for `git rev-parse HEAD`, `python3 .specify/scripts/python/sync-mirrors.py --check` (rc 0; 140 shared / 141 scripts byte-identical), integration owner line counts (`shared/definitions/subagent-definitions.md` 224; `shared/declarations/facts/serial-reason.yaml` 62; the five concurrency facts), helper line counts (`scripts/python/declaration_reader.py` 496; `scripts/python/script_interface_cli.py` 642; `scripts/python/concurrency-check.py` 1575 with five ACTIONS; `scripts/python/sync-mirrors.py` 861), zero hits for `mieb` / `pre-action-structure` / `structure-review` over `shared scripts skills templates tests src`, ambient instructions readings (`.specify/instructions.md` 42,942 B / `templates/instructions-template.md` 39,104 B / `INSTRUCTIONS_BUDGET_BYTES=43008` / H2 live 44 template 43), `tests/contract/test_declaration_facts.py` pin lines 44/54/62/67/285/461/463/464/466, `shared/declarations/contract.yaml` 110 lines ending at `context-classes`, and the EAS 77-row count (13/61/1/2); confirm the frozen `.specify/specs/131-pre-action-structure-review/coverage-baseline.txt` is present; the implement-entry frozen test-name baseline path, baseline-slot full-suite scope and name-level comparison form stay owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2, and the `--names-out` capture run form stays owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-021、FR-023；验证：file exists with commands, outputs and 2026-12-18 date
- [ ] T002 [P] Re-verify the commission Input verbatim against the dispatch brief §1.1 originals and record the character-level comparison in `.specify/specs/131-pre-action-structure-review/test-evidence/verbatim-check-implement.txt`: assert both original sentences are present byte-for-byte in the `**Input**` line of `.specify/specs/131-pre-action-structure-review/requirements.md` (read-only unless the comparison fails, in which case repair only the `**Input**` quote in place) — 承载 FR-001、SC-010；验证：rc 0 with both originals present

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 5 个契约守卫模块与 48 个夹具是全部实现编辑的阻塞前提（先红后绿；守卫对尚未存在的 owner 定义、fact 条目、引擎与注册行判红）。

**⚠️ CRITICAL**: 任何实现或内容编辑（T012 起）MUST NOT 先于 T011 的红跑发生。

- [ ] T003 [P] Author the new contract guard `tests/contract/test_structure_review_owner.py`: deterministic, CPython >=3.8 stdlib + pytest only, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/owner-and-declarations.contract.md C-01/C-04/C-05/C-07 — owner document source + mirror exist and are byte-identical (`read_bytes()`), ownership declaration, fixed section shape (`## Ownership`, `## Concept and purpose`, `## The gate and its one-shot rule`, `## Classification` with four `### <class-token>` subsections each carrying Criterion + Required evidence line, `## Execution graph`, `## Degree bound`, `## Non-decomposable mapping`, `## Recording obligations`, `## Degradation`, `## Boundaries`) and the "No other document defines these meanings" sentence; pointer-only references to the facts entry and the integration owners with zero restatement; fixed-string scan over the non-spec `shared/` tree (this spec dir excluded) finds no second declaration of the class, refusal or boundary sets; MIEB zero references; FR-021 integration owners byte-identical at both trees vs implement-entry baseline (`shared/definitions/subagent-definitions.md`, the five concurrency facts, `shared/guidelines/task-complexity-rubric.md`, `shared/guidelines/confirmation-gates.md`, `shared/definitions/flow-class-definitions.md`); ambient instructions template/live/generator bytes unchanged with H2/budget pins intact; flow-class axis untouched; confirmation gates authoritative; MUST NOT modify or weaken existing tests — 承载 FR-002、FR-004、FR-005、FR-006、FR-021、FR-022；验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_structure_review_owner.py` (rc 0)
- [ ] T004 [P] Author the new contract guard `tests/contract/test_structure_review_declarations.py`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/owner-and-declarations.contract.md C-02/C-03/C-06, per contracts/engine-and-cli.contract.md C-08/C-13, per contracts/scenarios-and-guards.contract.md C-23 — fact entry source + mirror byte-identical; block-subset v1 load via `scripts/python/declaration_reader.py` `parse_subset`/`load_fact`; required fact keys; `consumers` exactly `scripts/python/structure-review-check.py` and this module; pin every one of the eight statement keys' values and order per `requirements.md` § Clarified Declared Value Domains; `shape_serial_codes` codes are members of `shared/declarations/facts/serial-reason.yaml` and that vocabulary stays byte-identical vs baseline; `shared/declarations/contract.yaml` registration line present and existing keys untouched; `POST_131_FACT_KEYS` is additive in `tests/contract/test_declaration_facts.py`; engine source carries no declared-value literals and its protocol/position constants are pinned per C-08; mutation drill over the mutation fixtures named by C-23; MUST NOT modify or weaken existing tests — 承载 FR-003、FR-019、FR-020、FR-025；验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_structure_review_declarations.py` (rc 0)
- [ ] T005 [P] Author the new contract guard `tests/contract/test_structure_review_judgement.py`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/engine-and-cli.contract.md C-09…C-13 and per contracts/reading-and-degree.contract.md C-14…C-20 — CLI contract (`-h`/`--help`/`--version`/undeclared option), exit codes 0/1/2, JSON and human faces schema + determinism, four observables, canonical digest recomputation, class evidence/class-shape, graph well-formedness, refusal rows, degree rationale (axis/obligation forms, margin tolerance `< 1e-9`), ceiling check, top-level units divergence, supersession, closed block field set and conditional fields, input-error reasons; the record fixtures as inputs (C-14…C-20); MUST NOT modify or weaken existing tests — 承载 FR-003、FR-008、FR-009、FR-010、FR-012、FR-013、FR-014、FR-015、FR-016、FR-017、FR-018、FR-019；验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_structure_review_judgement.py` (rc 0)
- [ ] T006 [P] Author the new contract guard `tests/contract/test_structure_review_readonly.py`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/engine-and-cli.contract.md C-08 and per contracts/reading-and-degree.contract.md C-19 and per contracts/owner-and-declarations.contract.md C-06 — before/after tree snapshot proves zero writes, two invocations produce byte-identical stdout on both faces, zero network + stdlib-only assertion, `concurrency-check.py reading` yields the same verdict with and without the additive `evidence.structure` block (`--json-out` lands under sanctioned temp root `.specify/.tmp/` and is cleaned up), `concurrency-check.py` ACTIONS stays the five-action set, source vs mirror same-fixture same-verdict; MUST NOT modify or weaken existing tests — 承载 FR-017、FR-019、FR-020、FR-023；验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_structure_review_readonly.py` (rc 0)
- [ ] T007 [P] Author the new contract guard `tests/contract/test_structure_review_scenarios.py`: deterministic, no network, `pytestmark = pytest.mark.contract`; assertions per contracts/scenarios-and-guards.contract.md C-21/C-22/C-23 — `assert_judgement(case, expected)` helper comparing engine reading to the case expectation file; four named scenarios (`typo-fix`, `multi-artifact`, `atomic-acceptance`, `over-split`) + three shape legs (`single-writer`, `fixed-order`, `no-carrier`) + four support legs (`bot-request`, `reentry`, `degraded-facts`, `missing-block`) + over-split extra legs (`ceiling-two`, `reordered`); seeded-red flip legs loaded from the case expectation file flipping one expected field with `pytest.raises(AssertionError)` on the same helper; fact mutation drill; single-record store assertion; test functions named so flip legs match `-k flip_leg`, the mutation drill matches `-k mutation_drill`, and each scenario leg matches its case name; MUST NOT modify or weaken existing tests — 承载 FR-003、FR-012、FR-014、FR-024；验证：collect-only with `SPECKIT_PYTHON=/usr/bin/python3` (read-only) via run `scripts/bash/run-tests.sh --collect-only tests/contract/test_structure_review_scenarios.py` (rc 0)
- [ ] T008 [P] Author the 17 record fixtures under `tests/fixtures/structure-review/records/` — `conforming-decomposable.reading.yaml`, `digest-mismatch.reading.yaml`, `class-shape-contradiction.reading.yaml`, `class-evidence-missing.reading.yaml`, `duplicate-unit-id.reading.yaml`, `forward-edge.reading.yaml`, `edge-consumption-mismatch.reading.yaml`, `top-level-unit-divergence.reading.yaml`, `refusal-missing-evidence.reading.yaml`, `rebaseline-supersession.reading.yaml`, `missing-block.reading.yaml`, `block-unreadable.reading.yaml`, `unexpected-field.reading.yaml`, `zero-unit-trivial.reading.yaml`, `must-not-decompose-single-unit.reading.yaml`, `must-not-decompose-wrong-code.reading.yaml`, `degraded-not-evaluated.reading.yaml` — each a valid block-subset v1 concurrency reading record carrying top-level `requested` / `effective` / `effective_reason` plus `evidence.structure` shaped per data-model E-1…E-11 and contracts C-14…C-20; conforming fixtures carry the canonical digest recomputed from their units — 承载 FR-017、FR-019、SC-004、SC-007
- [ ] T009 [P] Author the 5 mutation fixtures under `tests/fixtures/structure-review/mutations/`: `facts-margin-half.yaml` (coordination_cost margin 0.125), `facts-margin-out-of-domain.yaml` (margin non-positive), `facts-ceiling-two.yaml` (unit_count_ceiling 2), `facts-ceiling-below-two.yaml` (ceiling below 2), `facts-ceiling-non-integer.yaml` (ceiling non-integer) — copies of the facts entry shape with exactly one mutated value each; block-subset v1 loadable — 承载 FR-003、FR-014、SC-002
- [ ] T010 [P] Author the scenario fixture tree `tests/fixtures/structure-review/scenarios/`: 11 case directories (`typo-fix`, `multi-artifact`, `atomic-acceptance`, `over-split`, `single-writer`, `fixed-order`, `no-carrier`, `bot-request`, `reentry`, `degraded-facts`, `missing-block`) each holding its per-case reading record plus expectation JSON, and the over-split extra legs (ceiling-two / reordered) reading record plus expectation pair; every expectation JSON carries the class token, units count, digest, refusal rows, mapped serial code / deciding_shape and exit status with no placeholders; this row completes the 5-guard / 48-fixture roster of C-21 — 承载 FR-024 [green: contracts/scenarios-and-guards.contract.md#C-21]
- [ ] T011 [blockedBy: T003,T004,T005,T006,T007,T008,T009,T010] Red run before any implementation or content edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_owner.py tests/contract/test_structure_review_declarations.py tests/contract/test_structure_review_judgement.py tests/contract/test_structure_review_readonly.py tests/contract/test_structure_review_scenarios.py` on the tree where the owner document, fact entry, engine and registration are still absent; capture command + complete output + exit status into `.specify/specs/131-pre-action-structure-review/test-evidence/red-first-2026-12-18.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/131-pre-action-structure-review/verification.md` and the same record into `.specify/specs/131-pre-action-structure-review/test-evidence/red-first-evidence.md` pointing at the capture file — 承载 FR-024、FR-025、SC-010

---

## Phase 3: User Story 1 - Every request passes one structure decision before the first real action (Priority: P1) 🎯 MVP

**Goal**: 结构面作为既有一次性前置评估的结构面落地（同一触发、同一 run 身份、同一读数记录）：四类结构分类（判据与证据行）、类-形态约束、既有 reading record 的 `evidence.structure` 读区块、显式降级与一次性规则；owner 定义、声明 fact 与只读判定引擎核心在位。

**Independent Test**: 经唯一入口跑 seeded trivial（typo-fix）与支撑腿（bot-request / reentry / degraded-facts）；断言恰一单元、既有 factual `single-unit` 串行码、同一既有读数记录、无第二条记录文件、降级读数忠实渲染。

- [ ] T012 [US1] [blockedBy: T011] Author the owner document `shared/definitions/pre-action-structure-review-definitions.md` (framework source; mirror generated later by T025): declare ownership explicitly and the fixed sections `## Ownership`, `## Concept and purpose`, `## The gate and its one-shot rule`, `## Classification` (four `### <class-token>` subsections — `must-not-decompose`, `trivial`, `decomposable`, `standard` — each with Criterion + Required evidence line, total precedence by pointer to the facts entry), `## Execution graph` (eight declared unit fields by pointer to `digest.unit_fields`, declared order is merge order, join rules, three well-formedness invariants), `## Degree bound` (granularity floor, coordination-cost test, unit-count ceiling), `## Non-decomposable mapping` (total shape precedence single-writer → fixed-order → atomic-acceptance → no-legal-carrier, `deciding_shape` writing), `## Recording obligations` (the structure block at `evidence.structure` inside the existing concurrency reading record, four observables, supersession, one-record rule), `## Degradation`, `## Boundaries`; reference every machine-read domain by pointer to `shared/declarations/facts/pre-action-structure-review.yaml` and every integration owner by path (`shared/definitions/subagent-definitions.md` § The Concurrency Obligation / Pre-action assessment, the five concurrency facts, `shared/guidelines/task-complexity-rubric.md`, `shared/guidelines/confirmation-gates.md`, `shared/definitions/flow-class-definitions.md`); state "No other document defines these meanings"; MUST NOT restate their rules or copy domain member literals — 承载 FR-002、FR-006、FR-008、FR-009、FR-010、FR-012、FR-013、FR-014、FR-015、FR-016、FR-017、FR-018、FR-021 [green: contracts/owner-and-declarations.contract.md#C-01]
- [ ] T013 [US1] [blockedBy: T011] Author the facts entry `shared/declarations/facts/pre-action-structure-review.yaml` (framework source; block-subset v1 only — block mappings, block sequences, scalars, two-space indentation; no flow collection/anchor/alias/tag/block scalar): `fact: pre-action-structure-review`, `kind: mapping`, required keys `fact`/`kind`/`statement`/`consumers`/`former_carriers` plus `note`; `consumers` exactly `scripts/python/structure-review-check.py` and `tests/contract/test_structure_review_declarations.py` (read-only consumer entry); `statement` exactly the eight keys at the fixed values and order of `requirements.md` § Clarified Declared Value Domains (`structure_classes`, `coordination_cost` with axis_domain / margin 0.25 / unit fraction / three obligations each carrying its evidence_form, `unit_count_ceiling` 4, `refusal_reasons` five members in order, `shape_serial_codes` four rows in priority order whose codes are existing `shared/declarations/facts/serial-reason.yaml` members, `structure_block` with location `evidence.structure` / nine fields / `deciding_shape_present_when` / supersession fields + `change_reasons`, `digest` algorithm `sha256` + canonicalization `canonical-json-sorted-compact-per-unit-newline-joined` + eight `unit_fields` in order, `degradation_reasons` ten members in order); MUST NOT redeclare `not_evaluated` (read by pointer from `shared/declarations/facts/effective-concurrency.yaml`) — 承载 FR-003 [green: contracts/owner-and-declarations.contract.md#C-02]
- [ ] T014 [US1] [blockedBy: T011] Register the facts entry before consumption: append the single flat line `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml` as the last line of `shared/declarations/contract.yaml` (existing keys untouched; `registered_facts` stays the last underscore-key under the pin regex); add the additive `POST_131_FACT_KEYS = {"pre-action-structure-review"}` constant in `tests/contract/test_declaration_facts.py` and union it into the exact-key assertion without weakening or removing any existing assertion (F-5 affected) — 承载 FR-003、FR-025 [green: contracts/owner-and-declarations.contract.md#C-03]
- [ ] T015 [US1] [blockedBy: T011,T012,T013,T014] Author the read-only deterministic engine `scripts/python/structure-review-check.py` core: CPython >=3.8 standard library only, zero network, zero writes (no cache/log/temp/output files; stdout/stderr only); load every declared token/domain/margin/ceiling at runtime through `scripts/python/declaration_reader.py` `load_fact` (`FACT_SLUG = "pre-action-structure-review"`, `FACT_KIND = "mapping"`, `LITERAL_FACT_SLUG = "effective-concurrency"` for `statement.not_evaluated_literal`); carry only the protocol/position schema constants allowed by C-08 and no declaration-value literals; single default action, no subcommands, no positional arguments: `--record PATH` required, `--repo PATH` optional (default `find_repo()`), `--json` optional; reuse `scripts/python/script_interface_cli.py` `configure_parser`/`guard_argv`/`VersionAction` so `-h`/`--help` answer with zero side effect, `--version` prints one line and exits 0, an undeclared option exits non-zero before the action; exit codes exactly 0 pass (including faithfully rendered `not_evaluated` degradation record) / 1 documented check failure (at least one finding) / 2 input error; both output faces derive from one in-memory judgement, timestamp-free, byte-deterministic; `--json` object keys exact (`record`, `decision`, `reason`, `findings`, `class`, `class_evidence`, `units`, `graph_digest`, `concurrency`, `degree`), human face renders the same fields line by line, input error also writes one `error: <detail>` line to stderr — 承载 FR-003、FR-019、FR-020 [green: contracts/engine-and-cli.contract.md#C-08] [green: contracts/engine-and-cli.contract.md#C-09] [green: contracts/engine-and-cli.contract.md#C-10] [green: contracts/engine-and-cli.contract.md#C-11]
- [ ] T016 [US1] [blockedBy: T015] Extend the engine judgement with structure-block and class checks: locate the block at the dotted `structure_block.location` path (`evidence.structure`; missing layer → input-error `block-missing`, non-mapping → `block-unreadable`); enforce the closed nine-field set (`block-field-unexpected`), the five required fields (`input-missing`), and conditional presence exactly-when for `deciding_shape` (only at `class == deciding_shape_present_when`, required then; value in `shape_serial_codes` keys else `input-out-of-domain`), `degradation_reason` (only for the degraded literal, required then; value in `degradation_reasons` else `input-out-of-domain`), and `supersession` presence rules; `class` missing/non-text → `input-missing`, outside `structure_classes` ∪ degraded literal → `input-out-of-domain`; non-degraded missing/blank `class_evidence` → finding `class-evidence-missing`; class-shape constraints → finding `class-shape` (`must-not-decompose` exactly one unit + `deciding_shape` present + recorded `effective_reason` member of that shape's `shape_serial_codes` row as member comparison only + `class_evidence` names `deciding_shape`; `decomposable` two or more units; `trivial`/`standard`/degraded exactly one unit); require the top-level triple keys and render them verbatim (never recomputed) — 承载 FR-006、FR-007、FR-008、FR-009、FR-016、FR-017、FR-018 [green: contracts/reading-and-degree.contract.md#C-14] [green: contracts/reading-and-degree.contract.md#C-15] [green: contracts/reading-and-degree.contract.md#C-16]
- [ ] T017 [US1] [blockedBy: T016] Verify US1 green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py -k "typo_fix or bot_request or reentry or degraded_facts"` and the judgement selections `-k "cli or schema or block or class"` on `tests/contract/test_structure_review_judgement.py`; confirm typo-fix yields class [[STR-001]], exactly one unit, factual `single-unit` serial reason in the same reading record and no second record file; degraded facts faithfully render `not_evaluated` exit 0; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us1-guard-run.txt` — 承载 FR-006、FR-007、FR-008、FR-009、SC-003

**Checkpoint**: US1 独立可验——owner 定义、声明 fact、注册行与只读引擎核心在位；四类分类/读区块/降级/一次性规则的场景腿成立。

---

## Phase 4: User Story 2 - A decomposable request becomes an explicit superagent-subagent execution graph (Priority: P1)

**Goal**: 可分解请求产出显式执行图：八个声明 unit 字段（顺序归 `digest.unit_fields`）、声明顺序即合并顺序、join 点、确定性合并、三条图良构不变量，以及逐 unit 紧凑排序 JSON 换行拼接的图 digest 规范重算。

**Independent Test**: 跑 seeded multi-artifact 场景；断言 2+ 准入 unit（字段齐全、写域不相交、验证者相异）、digest 等于规范重算、回放合并顺序稳定、良构缺陷 fixture 判 `graph-well-formedness` / `digest-mismatch`。

- [ ] T018 [US2] [blockedBy: T016] Extend the engine with unit schema, graph well-formedness and canonical digest: block `units` must be a list; each unit is a mapping carrying all eight declared fields from `digest.unit_fields` (`unit_id`, `scope`, `inputs`, `output_paths`, `write_domain`, `depends_on`, `carrier`, `verifier`; missing → `input-missing`, extra key → `block-field-unexpected`, empty/non-string scalar role or list role not a list of non-empty strings → `input-out-of-domain`); graph invariants → finding `graph-well-formedness` (`unit_id` unique in the run; every `depends_on` id resolves to an earlier declaration position; an edge exists if and only if the dependent unit's `inputs` intersects the predecessor's `output_paths`); recompute the graph digest from the block units in declared order using declared `digest.algorithm` + `digest.canonicalization` (per unit `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)` over the eight declared fields, serializations joined with `\n`, UTF-8 sha256 lowercase 64-hex), always render `graph_digest` `{recorded, recomputed, match}` on non-input-error readings, mismatch → finding `digest-mismatch`; read only block fields, never sort units or depend on the environment — 承载 FR-010、FR-011、FR-017、FR-019 [green: contracts/engine-and-cli.contract.md#C-12] [green: contracts/reading-and-degree.contract.md#C-17]
- [ ] T019 [US2] [blockedBy: T018] Verify US2 green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py -k "multi_artifact"` and `tests/contract/test_structure_review_judgement.py -k "digest or graph"`; confirm two or more admitted units with all eight fields, disjoint write domains and distinct verifiers, recorded digest equals canonical recomputation, stable merge order under replay, and the digest-mismatch / duplicate-unit-id / forward-edge / edge-consumption-mismatch fixtures fail with their findings; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us2-guard-run.txt` — 承载 FR-010、FR-011、FR-017、SC-004

**Checkpoint**: US2 独立可验——显式执行图、良构三不变量与规范 digest 重算成立，multi-artifact 场景转绿。

---

## Phase 5: User Story 3 - The degree bound refuses over-splitting (Priority: P1)

**Goal**: 粒度界拒绝过度切分：粒度下限、可判定协调成本测试（轴形态 margin 比较式 `< 1e-9` 或封闭分离义务 token + evidence）、声明 `unit_count_ceiling` 绑定与 `unit-count-exceeds-ceiling`、封闭拒绝理由集与证据、顶层 units 集包含接缝。

**Independent Test**: 跑 seeded over-split 场景（含 ceiling-two / reordered 腿）；断言每条拒绝具声明理由与证据、准入数不超声明上限、合并后 unit 为执行者、理由缺轴/margin 或义务缺证据被判 `degree-rationale-incomplete`。

- [ ] T020 [US3] [blockedBy: T018] Extend the engine with degree rationale, refusal rows, ceiling and top-level units seam: close `degree_rationale` rows to `{unit_id, axis, comparison_basis, margin, obligation, evidence}` (extra key → `block-field-unexpected`, missing/non-text `unit_id` → `input-missing`); a row with any of `axis`/`comparison_basis`/`margin` is judged as the axis form (`axis` in declared `axis_domain`, non-empty `comparison_basis`, numeric `margin` with `|margin - declared margin| < 1e-9`), otherwise as the obligation form (`obligation` in declared obligation tokens, non-empty `evidence`); invalid or missing rationale for an admitted unit in a non-degraded reading → finding `degree-rationale-incomplete`; close `refusals` rows to `{candidate_id, reason, evidence}` (extra key → `block-field-unexpected`; `reason` in declared `refusal_reasons`, `evidence` non-empty string or non-empty string list, `candidate_id` non-empty, else finding `refusal-incomplete`); `len(units) > unit_count_ceiling` → finding `unit-count-exceeds-ceiling`; optional top-level `units` must be a list of mappings each with non-empty `unit_id` (`input-missing` / `input-out-of-domain`), every top-level id must belong to the block unit set else finding `unit-set-divergence`; never infer missing block units — 承载 FR-012、FR-013、FR-014、FR-015、FR-017 [green: contracts/reading-and-degree.contract.md#C-18] [green: contracts/reading-and-degree.contract.md#C-19]
- [ ] T021 [US3] [blockedBy: T020] Verify US3 green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py -k "over_split"` and `tests/contract/test_structure_review_judgement.py -k "degree or refusal or ceiling"`; confirm every refusal row carries one declared reason plus evidence, admitted count never exceeds the declared ceiling, the merged unit is the executor of record, the ceiling-two binding leg and the reordered replay-stable digest leg pass, and admission order follows declaration order; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us3-guard-run.txt` — 承载 FR-012、FR-013、FR-014、FR-015、SC-005

**Checkpoint**: US3 独立可验——粒度界判据、拒绝行、上限绑定与顶层 units 接缝成立，over-split 场景及其两腿转绿。

---

## Phase 6: User Story 4 - Requests that must not be decomposed proceed serially with a named code (Priority: P1)

**Goal**: 不可分解路径：四形态（single-writer → `write-conflict`；fixed-order → `dependency-edge`；atomic-acceptance → `single-unit`；no-legal-carrier → `host-no-parallel` / `mechanism-not-yet-landed`）按总形态优先级映射既有封闭词表，`deciding_shape` 与证据形态落位，词表不扩展。

**Independent Test**: 跑原子验收场景与三形态腿；断言映射既有码、声明证据形态、恰一 unit、`serial-reason.yaml` 相对实现入口基线逐字节未变。

- [ ] T022 [US4] [blockedBy: T021] Verify US4 green and the scenario roster complete: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_scenarios.py -k "not flip_leg and not mutation_drill"`; confirm the four shape scenarios yield the mapped existing codes (`single-writer` → `write-conflict`, `fixed-order` → `dependency-edge`, `atomic-acceptance` → `single-unit`, `no-carrier` → `host-no-parallel` or `mechanism-not-yet-landed` from the capability probe condition), exactly one unit, the declared evidence form, class [[STR-004]] with `deciding_shape`; assert `shared/declarations/facts/serial-reason.yaml` is byte-identical to the implement-entry baseline and no new code was coined; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us4-guard-run.txt` — 承载 FR-016、FR-024、SC-006 [green: contracts/scenarios-and-guards.contract.md#C-22]

**Checkpoint**: US4 独立可验——四形态映射、证据形态与词表不扩展成立，原子验收场景与三形态腿转绿。

---

## Phase 7: User Story 5 - One read-only reading explains the structure decision (Priority: P2)

**Goal**: 只读判定面从同一既有读数记录渲染四可观察量；两次调用逐字节相同、树快照零写入；事实条目/记录/区块缺失、不可读、越域或含未声明字段时显式报输入错误退出 2；`effective`/`effective_reason` 只渲染不重算；supersession 引用有效；MIEB 缺失零引用。

**Independent Test**: 同一记录调用两次比较 stdout 逐字节；before/after 树快照零写入；缺块/未声明字段退出 2 且具名；既有 `concurrency-check.py reading` 对附加块零感知且五动作不变。

- [ ] T023 [US5] [blockedBy: T020] Extend the engine with complete facts validation, fail-closed degradation and supersession: validate the single facts entry item by item per contract C-13 (missing fact → reason at `degradation_reasons` position 0; unreadable → 1; any out-of-domain → 2; when `degradation_reasons` is readable with length >= `MIN_DEGRADATION_REASONS` (10) take the position token from it, else fall back to `FALLBACK_FACTS_REASONS`; validate body/kind/statement keys, `structure_classes` length and members, `coordination_cost` axis_domain / positive numeric margin / obligations tokens + evidence_form, `unit_count_ceiling` integer >= 2, `refusal_reasons`, `shape_serial_codes` rows and codes, `structure_block` location/fields/deciding_shape_present_when/supersession fields + change_reasons, `digest` algorithm + canonicalization identifiers + unit_fields, `degradation_reasons` length >= 10; literal fact read failure → position 1, missing/non-text → position 2) and emit a single input-error reading (exit 2, `reason` = position token, findings single `{code: "input-error", detail}`) never a defaulted class; validate an on-record `supersession` reference (closed two declared fields in declared order; extra → `block-field-unexpected`, missing → `input-missing`, non-mapping → `input-out-of-domain`; `superseded_graph_digest` matches `^[0-9a-f]{64}$` and `change_reason` in declared `change_reasons`, else finding `supersession-invalid`); render the top-level triple verbatim without recomputation — 承载 FR-003、FR-007、FR-017、FR-018、FR-019、FR-020 [green: contracts/engine-and-cli.contract.md#C-13] [green: contracts/reading-and-degree.contract.md#C-20]
- [ ] T024 [US5] [blockedBy: T023] Verify US5 green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_judgement.py tests/contract/test_structure_review_readonly.py` and `tests/contract/test_structure_review_scenarios.py -k "missing_block"`; confirm four observables render from the same record, two invocations are byte-identical, a before/after tree snapshot shows zero writes, zero network, missing/malformed block and out-of-set field exit 2 with named reasons, `concurrency-check.py reading` verdict unchanged with the additive block and ACTIONS stays five; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us5-guard-run.txt` — 承载 FR-017、FR-018、FR-019、FR-020、SC-007

**Checkpoint**: US5 独立可验——只读、确定、零写入、输入错误退出 2 与既有 reading 零感知成立。

---

## Phase 8: User Story 6 - Local boundaries, dual-identity delivery and seeded acceptance (Priority: P2)

**Goal**: 框架源经既有镜像生成器抵达运行时投影；集成 owner 两树相对实现入口基线逐字节未变且仅按指针引用；MIEB 缺失与常驻指令层边界成立；四 seeded 场景与翻转腿经唯一入口可跑且可证 seeded-red；变更集封闭于声明的 Expected Artifact Set。

**Independent Test**: 相对实现入口基线比较集成 owner 两树字节；`sync-mirrors.py --check` 零新增漂移 + 四对 `cmp`；声明值变异演练；四场景翻转腿；范围闭合与确定性门读数。

- [ ] T025 [US6] [blockedBy: T023] Generate the four runtime mirrors with `python3 scripts/python/sync-mirrors.py --write --only shared --only scripts`: projections are `shared/definitions/pre-action-structure-review-definitions.md` to `.specify/shared/definitions/pre-action-structure-review-definitions.md`, `shared/declarations/facts/pre-action-structure-review.yaml` to `.specify/shared/declarations/facts/pre-action-structure-review.yaml`, `shared/declarations/contract.yaml` to `.specify/shared/declarations/contract.yaml`, `scripts/python/structure-review-check.py` to `.specify/scripts/python/structure-review-check.py`; never hand-edit mirrors — 承载 FR-023
- [ ] T026 [US6] [blockedBy: T025] Boundary and pointer-integration verification (C-04): compare against the implement-entry baseline (`git rev-parse HEAD`) via `git diff --exit-code <baseline> -- <paths>` for `shared/definitions/subagent-definitions.md`, `shared/declarations/facts/concurrency-class.yaml`, `shared/declarations/facts/serial-reason.yaml`, `shared/declarations/facts/effective-concurrency.yaml`, `shared/declarations/facts/concurrency-slot-and-reserve.yaml`, `shared/declarations/facts/concurrency-contract.yaml`, `shared/guidelines/task-complexity-rubric.md`, `shared/guidelines/confirmation-gates.md`, `shared/definitions/flow-class-definitions.md` and their `.specify/` mirror copies plus `scripts/python/concurrency-check.py`; run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_owner.py`; confirm the non-spec `shared/` fixed-string scan finds no second declaration of the class/refusal/boundary sets, the flow-class axis is untouched, and confirmation gates stay authoritative (`python3 .specify/scripts/python/scan-confirmation-gates.py --summary` shows zero new blocking violations); record output in `.specify/specs/131-pre-action-structure-review/test-evidence/us6-boundary-guard-run.txt` — 承载 FR-006、FR-021、FR-022、SC-001、SC-008 [green: contracts/owner-and-declarations.contract.md#C-04]
- [ ] T027 [US6] [blockedBy: T026] MIEB absence and ambient-instructions boundary verification (C-05): confirm `git grep -i -l mieb` over `shared scripts skills templates tests src .specify/shared .specify/scripts .specify/instructions.md .specify/constitution.md` is empty and the owner document / engine name no nonexistent MIEB owner path; confirm `templates/instructions-template.md`, `.specify/instructions.md` and `scripts/bash/generate-instructions.sh` are byte-identical to the implement-entry baseline with the H2 counts (live 44 / template 43) and `INSTRUCTIONS_BUDGET_BYTES=43008` pins intact; record readings in `.specify/specs/131-pre-action-structure-review/test-evidence/us6-mieb-instructions.txt` — 承载 FR-004、FR-005、SC-008 [green: contracts/owner-and-declarations.contract.md#C-05]
- [ ] T028 [US6] [blockedBy: T025] Mirror parity verification (C-06): run `python3 .specify/scripts/python/sync-mirrors.py --check` (rc 0, no NEW drift against the T001 baseline) and `cmp` byte-identical for the four mirror pairs (`shared/definitions/pre-action-structure-review-definitions.md` with `.specify/shared/definitions/pre-action-structure-review-definitions.md`, `shared/declarations/facts/pre-action-structure-review.yaml` with `.specify/shared/declarations/facts/pre-action-structure-review.yaml`, `shared/declarations/contract.yaml` with `.specify/shared/declarations/contract.yaml`, `scripts/python/structure-review-check.py` with `.specify/scripts/python/structure-review-check.py`); run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_declarations.py` and confirm the same fixture yields the same verdict in source and mirror forms; record output in `.specify/specs/131-pre-action-structure-review/test-evidence/mirror-parity-final.txt` — 承载 FR-023、SC-009 [green: contracts/owner-and-declarations.contract.md#C-06]
- [ ] T029 [US6] [blockedBy: T028] Seeded-red flip legs and fact mutation drill verification (C-23): run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` on `tests/contract/test_structure_review_scenarios.py` (read-only) with `-k "flip_leg or mutation_drill"`; confirm each flip leg flips one expected field in the case expectation file and raises AssertionError on the same `assert_judgement` helper; confirm the mutation readings — `facts-margin-half.yaml` (margin 0.125) makes a 0.25-basis rationale row fail with `degree-rationale-incomplete` exit 1, `facts-margin-out-of-domain.yaml` exits 2, `facts-ceiling-two.yaml` changes the ceiling-binding decision, `facts-ceiling-below-two.yaml` and `facts-ceiling-non-integer.yaml` exit 2, and mutating `concurrency-slot-and-reserve.yaml` `slot_cap_default`/`verifier_reserve` leaves the structure ceiling and admission decision unchanged; record readings in `.specify/specs/131-pre-action-structure-review/test-evidence/us6-flip-mutation.txt` — 承载 FR-003、FR-012、FR-014、SC-002、SC-005、SC-010 [green: contracts/scenarios-and-guards.contract.md#C-23]
- [ ] T030 [US6] [blockedBy: T029] Scope closure and deterministic gates verification (C-24): compute the change set from the implement-entry baseline (`git diff --name-only <baseline>..HEAD` union untracked via `git status --porcelain`), classify every path as Expected Artifact Set member / evidence-sink class (`.specify/specs/131-pre-action-structure-review/test-evidence/` plus spec-root `coverage-baseline.txt`) / violation and assert violation count 0; confirm integration owners byte-identical and `sync-mirrors.py --check` rc 0; run `python3 .specify/scripts/python/validate-requirements.py .specify/specs/131-pre-action-structure-review/requirements.md` (exit 0), `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/131-pre-action-structure-review --stage plan --repo .` and the same with `--stage tasks`; record readings in `.specify/specs/131-pre-action-structure-review/test-evidence/scope-closure.txt` — 承载 FR-021、FR-023、FR-025、SC-008、SC-009、SC-010 [green: contracts/scenarios-and-guards.contract.md#C-24]

**Checkpoint**: US6 独立可验——镜像零漂移、集成边界字节未变、MIEB/指令层边界、翻转腿与变异演练、范围闭合逐项成立。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 复跑、镜像终态复采、受影响套件失败名差、verification.md 收口、Completion Gate 终验、registry 同步与条款覆盖终算。本相位不携带故事标签（校验规则）。

- [ ] T031 [P] Quickstart rehearsal: execute the applicable commands of `.specify/specs/131-pre-action-structure-review/quickstart.md` (S-2 E-1, S-3 E-2…E-6 with the `--json-out` file landing under the sanctioned temp root `.specify/.tmp/` and cleaned up afterwards, S-4 E-7/E-8/E-9), and write the real command outputs plus teardown into `.specify/specs/131-pre-action-structure-review/test-evidence/quickstart-run.md` — 承载 FR-019、FR-020、FR-023
- [ ] T032 [P] Refresh `.specify/specs/131-pre-action-structure-review/checklists/requirements.md` notes with post-implementation gate readings (validate-requirements status, five guard runs, mirror zero drift, clause accounting) — 承载 FR-025
- [ ] T033 [blockedBy: T028,T029,T030] Final mirror refresh-verify: re-run `python3 .specify/scripts/python/sync-mirrors.py --check` (zero drift, repeatable) and `cmp` each of the four source/mirror pairs byte-identical; record readings in `.specify/specs/131-pre-action-structure-review/test-evidence/mirror-refresh-verify.txt` — 承载 FR-023、SC-009
- [ ] T034 [blockedBy: T024,T029,T030] Targeted affected-suite regression run through the sole test entry: run the five structure guards plus `tests/contract/test_declaration_facts.py` and the related existing guards (`tests/contract/test_concurrency_declarations.py`, `tests/contract/test_concurrency_units.py`, `tests/unit/test_concurrency_check_engine.py`, `tests/contract/test_script_interface_contract.py`) via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <selected paths> -q --names-out <names-file>`; compare failure-name sets with the implement-entry frozen baseline via `comm -13` (must be empty); record output in `.specify/specs/131-pre-action-structure-review/test-evidence/affected-suite-run.txt`; baseline path / baseline-slot / comparison owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2, `--names-out` capture form owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs — 承载 FR-024、FR-025、SC-010
- [ ] T035 [blockedBy: T034] Close `.specify/specs/131-pre-action-structure-review/verification.md`: write one `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=` block per SC-001…SC-010 with named evidence pointers (final-path SC-001…SC-007 read `pass`); execute the feature smoke command (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_owner.py tests/contract/test_structure_review_declarations.py tests/contract/test_structure_review_judgement.py tests/contract/test_structure_review_readonly.py tests/contract/test_structure_review_scenarios.py -q`), capture raw output + exit status into `.specify/specs/131-pre-action-structure-review/test-evidence/smoke-2026-12-18.txt`, and write exactly one three-key smoke record into `verification.md` (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/131-pre-action-structure-review/test-evidence/smoke-2026-12-18.txt`) — 承载 FR-001、FR-024、SC-001、SC-002、SC-003、SC-004、SC-005、SC-006、SC-007、SC-008、SC-009、SC-010
- [ ] T036 [blockedBy: T035] Completion Gate final re-validation: run the GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/131-pre-action-structure-review/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings — 承载 FR-024、FR-025、SC-010
- [ ] T037 [blockedBy: T036] Sync the two lifecycle carriers (C-07): update `.specify/features/131-pre-action-structure-review.md` (Status Tracking implement row, Key Changes, Last Updated; status transition per the canonical state machine in `.specify/templates/feature-details-template.md` § Canonical Status State Machine) and the 131 row of `.specify/features.md` (Status per closure reading + Last Updated; `**Total Features**` stays 124; only the 131 row changes); keep the verbatim `**Input**` verification record in place; record reading in `.specify/specs/131-pre-action-structure-review/test-evidence/us6-lifecycle.txt` — 承载 FR-001、FR-025、SC-008、SC-010 [green: contracts/owner-and-declarations.contract.md#C-07]
- [ ] T038 [blockedBy: T035] Final clause coverage accounting: re-freeze only if the frozen baseline drifts; run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/131-pre-action-structure-review` and confirm status ok (all 24 clauses claimed exactly once, FR lane 25/25, uncovered beyond baseline 0); record command + output in `.specify/specs/131-pre-action-structure-review/test-evidence/coverage-accounting-implement.txt` — 承载 FR-025、SC-010

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（T001 与 T002 写不同证据文件）
- **Foundational (Phase 2)**: T003–T010 可并行（互不相交的守卫模块与夹具子树）；T011 红跑依赖 T003–T010，阻塞全部实现编辑（T012 起 MUST NOT 先于 T011）
- **US1 (Phase 3)**: 依赖 T011；owner 文档 → fact 条目 → 注册行 → 引擎核心（T015 依赖 T012–T014）→ 读区块/分类检查（T016）→ 验证（T017）
- **US2 (Phase 4)**: 依赖 T016；引擎图/摘要扩展（T018）→ 验证（T019）
- **US3 (Phase 5)**: 依赖 T018；引擎粒度界扩展（T020）→ 验证（T021）
- **US4 (Phase 6)**: 依赖 T021；四形态场景与整场景名册验证（T022）
- **US5 (Phase 7)**: 依赖 T020；事实校验/失败关闭/回基线硬化（T023）→ 验证（T024）
- **US6 (Phase 8)**: 依赖 T023；镜像写出（T025）→ 边界核验（T026）→ MIEB/指令层（T027）→ 镜像一致性（T028）→ 翻转腿/变异演练（T029）→ 范围闭合与确定性门（T030）
- **Polish (Phase 9)**: 依赖全部故事完成后的终态；quickstart / checklist / 镜像终采 / 受影响套件 / verification.md / Completion Gate / registry / 条款覆盖终算

### User Story Dependencies

- US1、US2、US3、US4（P1）共享同一 owner 定义、声明 fact 与只读引擎，按故事顺序增量扩展同一引擎文件（串行编辑，T016 → T018 → T020）；四个 P1 故事共同构成核心结构审视增量
- US5（P2）在 US3 引擎完成后补全事实校验、失败关闭降级与 supersession 引用；US6（P2）在引擎完成后负责镜像、边界与 seeded 场景证明
- 各故事均可在其前置故事完成后按 Checkpoint 独立验证

### Within Each Story

守卫模块与夹具已存在（Foundational，红先）→ author-section（owner 定义 / fact 条目 / 引擎增量）→ mirror-parity（仅触达生成器的阶段：US6）→ 经唯一入口运行该故事的契约测试 → 认领绿点 → 下一故事；受钉既有测试（`tests/contract/test_declaration_facts.py`）的仅加性扩展在 T014 同趟完成。

### Parallel Opportunities

- Phase 1：T001（pre-change-measurements）与 T002（verbatim check）写不同证据文件
- Phase 2：T003–T010 写 5 个互不相交的守卫模块与 3 个互不相交的夹具子树（records / mutations / scenarios）
- Phase 9：T031（quickstart-run）与 T032（checklists/requirements.md）写不同文件
- 其余行共享同一源文件、同一镜像写任务或同一证据汇 → 串行（write-conflict 缺省）

---

## Parallel Example: Setup, Foundational and Polish

```bash
# Phase 1: baseline and verbatim re-check write disjoint evidence files
T001: test-evidence/pre-change-measurements.md
T002: test-evidence/verbatim-check-implement.txt

# Phase 2: five guard modules and three disjoint fixture subtrees
T003: tests/contract/test_structure_review_owner.py
T004: tests/contract/test_structure_review_declarations.py
T005: tests/contract/test_structure_review_judgement.py
T006: tests/contract/test_structure_review_readonly.py
T007: tests/contract/test_structure_review_scenarios.py
T008: tests/fixtures/structure-review/records/ (17 files)
T009: tests/fixtures/structure-review/mutations/ (5 files)
T010: tests/fixtures/structure-review/scenarios/ (26 files)

# Phase 9: quickstart evidence and checklist refresh write different files
T031: test-evidence/quickstart-run.md
T032: checklists/requirements.md
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3 + US4（四个 P1 故事的并集——同一前置门与四类分类、显式执行图、粒度界、不可分解路径共享同一 owner 定义、声明 fact 与只读引擎文件，单独一个故事不能成为完整可交付的结构审视增量；四个 P1 故事一起构成核心结构审视增量）。US5 / US6 为 P2 增量（只读判定面与降级硬化、边界/镜像/翻转腿与范围闭合）。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（5 个守卫模块 + 48 个夹具 + 红跑，阻塞任何实现编辑）
3. 完成 US1 → US2 → US3 → US4 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US5 / US6（只读判定硬化与边界、镜像、seeded 证明）
5. 完成 Polish（quickstart、镜像终采、受影响套件、verification.md、Completion Gate、registry、条款覆盖终算）

### Incremental Delivery

- US1：owner 定义 + fact 条目 + 注册行 + 引擎核心/读区块/分类 → typo-fix 等支撑腿可验证
- US2：unit schema + 图良构 + 规范 digest → multi-artifact 场景可验证
- US3：粒度理由行 + 拒绝行 + ceiling + 顶层 units 接缝 → over-split 场景与两腿可验证
- US4：四形态映射与证据形态 → atomic-acceptance 与三形态腿可验证
- US5：事实越域 fail-closed + supersession + 只读/零写/输入错误 → 判定面全绿
- US6：镜像、字节一致边界、MIEB/指令层边界、翻转腿/变异演练、范围闭合
- Polish：受影响套件失败名差、verification.md 逐 SC 证据与 smoke、Completion Gate 终验、registry 同步、条款覆盖终算

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或互不相交的守卫模块 / 夹具子树
- `[green:]` 24 个条款各恰认领一次：owner-and-declarations C-01…C-07（T012/T013/T014/T026/T027/T028/T037）、engine-and-cli C-08…C-13（T015/T015/T015/T015/T018/T023）、reading-and-degree C-14…C-20（T016/T016/T016/T018/T020/T020/T023）、scenarios-and-guards C-21…C-24（T010/T022/T029/T030）；同契约内按条款序递增
- 红先义务与红跑门：T011 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 证据落点：runtime evidence 落 `.specify/specs/131-pre-action-structure-review/test-evidence/`（plan 声明的证据落点类路径族；`notes/` 不在 plan 范围内）；`coverage-baseline.txt` 为 spec 根冻结基线
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
- 安全边界：只读确定性引擎与门禁无网络、零写盘；本特性不新增服务、命令、分类数据或登记系统；确认门控保持权威
