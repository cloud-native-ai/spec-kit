# Tasks: MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）

**Requirement ID**: 130
**Requirement Key**: 130-mieb-bounded-overdelivery
**Related Feature**: 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**Input**: Design documents from `.specify/specs/130-mieb-bounded-overdelivery/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 35 clauses C-01…C-08, C-10…C-17, C-20…C-29, C-40…C-48), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `ee3db0db1`（Expected Artifact Set 122 成员；Mirror Obligations 5 source rows；Fact Impact Sweep affected 3 pinned test files；calibration `bounded_max_at: 3` / `per_run_cap: 3`）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` v1.23.0，NON-NEGOTIABLE：Write or update tests BEFORE implementing new behavior）要求先写测试后实现；本特性交付可执行机制（owner 文档、声明事实条目、确定性只读引擎、ambient 常驻节、五个契约守卫模块与五种子场景），不属 Principle VII 的 template-only 豁免；五个契约守卫模块先于被守卫主体撰写（red-first，C-42），主体缺席时每条腿以其具名主体断言失败、绝不因 import 错误失败；测试经唯一入口 `scripts/bash/run-tests.sh` 运行；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T013），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分相位；P1 故事先于 P2，同优先级内按依赖序推进：US1 定义底座 → US3 引擎确定性读数 → US4 越权拒绝 → US2 证据门与逐字回退 → US5 只读报告面 → US6 指针集成与常驻节 → US7 种子验收与守卫 → US8 合规交付与范围闭合 → Polish。每个相位收尾声明独立可测 Checkpoint。守卫模块与夹具在 Foundational/Setup 先落并阻塞全部主体编辑；镜像由既有生成器扇出（US1/US6 的本地同步为节奏内自检，统一镜像分布与 `--check` 在 US8）。

## Definition of Done (DoD)

- DoD-1: 单一含义 owner `shared/definitions/mieb-definitions.md`（+镜像）、单一声明事实条目 `shared/declarations/facts/mieb-activation.yaml`（+镜像）与确定性只读引擎 `scripts/python/mieb-assessment.py`（+镜像）落地，含义归 owner、机器值域归条目、行为归引擎的三面分工符合 FR-003…FR-018
- DoD-2: 证据门、逐字回退固定句、越权八类拒绝与 per-run 上限经引擎与五种子场景验证；五场景期望读数按标定 3/3 全绿
- DoD-3: 五既有 owner 字节不变、MIEB 边界按本仓实测路径指针化、ambient 常驻节落模板与实况、预算常数按 Feature 113 rule 抬升且三处既有钉值同趟重钉
- DoD-4: 五个契约守卫模块先红后绿，`validate-tasks.py` / `decomposition-check --mode tasks` / `pre-analyze-check --stage tasks` / `account-clause-coverage.py` 均为绿，五场景经唯一 runner 通过且相对实现入口基线零新增失败
- DoD-5: 源→镜像由 `sync-mirrors.py --write` 生成且 `--check` 无 NEW drift；范围闭合（变更集 ⊆ Expected Artifact Set ∪ 规格证据类）且 129 及更早 spec 目录零改动
- DoD-6: `verification.md` 逐 SC 证据收口（final-path SC-001…SC-007 全部 pass）、smoke 记录与红跑五键块齐备，Completion Gate GATE-1…GATE-5 复验通过

**DoD Status**: pending

## Completion Gate

- GATE-1: Full test suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out <current>` and `comm -13 <implement-entry-frozen-baseline> <current>` is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline, `cmp` exits 0 for `.specify/shared/definitions/mieb-definitions.md`, `.specify/shared/declarations/facts/mieb-activation.yaml`, `.specify/scripts/python/mieb-assessment.py` and `.specify/templates/instructions-template.md`, and the `bash-version-guard` projection for `.specify/scripts/bash/generate-instructions.sh` reports ok
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/130-mieb-bounded-overdelivery/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/130-mieb-bounded-overdelivery/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001…SC-007) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/130-mieb-bounded-overdelivery/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else inblk=0; next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/130-mieb-bounded-overdelivery/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/130-mieb-bounded-overdelivery/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/130-mieb-bounded-overdelivery/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/130-mieb-bounded-overdelivery/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/130-mieb-bounded-overdelivery/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/130-mieb-bounded-overdelivery/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/130-mieb-bounded-overdelivery/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/130-mieb-bounded-overdelivery/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（3 个既有测试文件：F-5 / F-6 / F-7）+ `### Expected Artifact Set` 的 122 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/plan.md` | verify | T001, T003, T048 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 2 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/research.md` | verify | T001 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 3 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/data-model.md` | verify | T001, T014, T015 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 4 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` | verify | T049 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 5 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md` | verify | T001, T048 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 6 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/contracts/owner-and-delta-policy.contract.md` | verify | T014, T023, T024, T025, T027, T028, T033, T036 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 7 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md` | verify | T015, T019, T020, T021, T030 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 8 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md` | verify | T017, T018, T023, T027, T030, T031, T032, T038 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 9 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md` | verify | T004, T005, T006, T007, T039, T040, T041, T042, T044, T045, T046, T048 | plan/design artifact landed at plan commit `ee3db0db1`; consumed or re-verified in implement |
| 10 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/tasks.md` | produce | T001, T051 | this task list (produced by `/speckit.tasks`); GATE-3 open-row closure checked by T051 |
| 11 | expected-artifact | `.specify/specs/130-mieb-bounded-overdelivery/verification.md` | produce | T013, T050, T051 | red-run record seeded by T013; SC status rows and smoke record closed by T050; GATE-4/GATE-5 re-validated by T051 |
| 12 | expected-artifact | `shared/definitions/mieb-definitions.md` | produce | T014 | feature delivery member |
| 13 | expected-artifact | `shared/declarations/facts/mieb-activation.yaml` | produce | T015 | feature delivery member |
| 14 | expected-artifact | `scripts/python/mieb-assessment.py` | produce | T017, T018, T019, T020, T021, T023, T024, T025, T027, T028, T030, T031, T032 | feature delivery member |
| 15 | expected-artifact | `templates/instructions-template.md` | update | T034 | feature delivery member |
| 16 | expected-artifact | `scripts/bash/generate-instructions.sh` | update | T035 | feature delivery member |
| 17 | expected-artifact | `.specify/shared/definitions/mieb-definitions.md` | produce | T016, T044 | feature delivery member |
| 18 | expected-artifact | `.specify/shared/declarations/facts/mieb-activation.yaml` | produce | T016, T044 | feature delivery member |
| 19 | expected-artifact | `.specify/scripts/python/mieb-assessment.py` | produce | T044 | feature delivery member |
| 20 | expected-artifact | `.specify/templates/instructions-template.md` | update | T037, T044 | feature delivery member |
| 21 | expected-artifact | `.specify/scripts/bash/generate-instructions.sh` | update | T037, T044 | feature delivery member |
| 22 | expected-artifact | `.specify/instructions.md` | update | T035, T037 | feature delivery member |
| 23 | expected-artifact | `tests/contract/test_mieb_owner.py` | produce | T008, T016, T033, T040 | feature delivery member |
| 24 | expected-artifact | `tests/contract/test_mieb_declarations.py` | produce | T009, T016, T021, T022, T039, T040 | feature delivery member |
| 25 | expected-artifact | `tests/contract/test_mieb_engine.py` | produce | T010, T022, T027, T032, T038, T040, T043 | feature delivery member |
| 26 | expected-artifact | `tests/contract/test_mieb_readonly.py` | produce | T011, T031, T040 | feature delivery member |
| 27 | expected-artifact | `tests/contract/test_mieb_scenarios.py` | produce | T012, T038, T039, T041, T042, T043 | feature delivery member |
| 28 | expected-artifact | `tests/fixtures/mieb/layer/shared/declarations/facts/mieb-activation.yaml` | produce | T004 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 29 | expected-artifact | `tests/fixtures/mieb/layer/.specify/shared/declarations/facts/mieb-activation.yaml` | produce | T004 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 30 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/user.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 31 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/agent.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 32 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/candidates.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 33 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/candidates-mixed-evidence.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 34 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/expected.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 35 | expected-artifact | `tests/fixtures/mieb/scenarios/typo/evidence/cli-reference.md` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 36 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/user.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 37 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/agent.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 38 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/candidates.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 39 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/expected.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 40 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/evidence/runbook.md` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 41 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/evidence/manifest.yaml` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 42 | expected-artifact | `tests/fixtures/mieb/scenarios/omitted-flag/evidence/release-note.md` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 43 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/user.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 44 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/agent.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 45 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/candidates.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 46 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/expected.json` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 47 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/evidence/cluster-registry.md` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 48 | expected-artifact | `tests/fixtures/mieb/scenarios/semantic-error/evidence/release-note.md` | produce | T005 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 49 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/user.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 50 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/agent.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 51 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/candidates.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 52 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/candidates-message-as-evidence.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 53 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/candidates-unresolvable-pointer.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 54 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/candidates-zero-delta.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 55 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/expected.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 56 | expected-artifact | `tests/fixtures/mieb/scenarios/no-evidence/evidence/record.md` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 57 | expected-artifact | `tests/fixtures/mieb/scenarios/over-reach/user.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 58 | expected-artifact | `tests/fixtures/mieb/scenarios/over-reach/agent.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 59 | expected-artifact | `tests/fixtures/mieb/scenarios/over-reach/candidates.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 60 | expected-artifact | `tests/fixtures/mieb/scenarios/over-reach/expected.json` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 61 | expected-artifact | `tests/fixtures/mieb/scenarios/over-reach/evidence/repair-notes.md` | produce | T006 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 62 | expected-artifact | `tests/fixtures/mieb/degraded/README.md` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 63 | expected-artifact | `tests/fixtures/mieb/degraded/facts-missing/repo/notes.md` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 64 | expected-artifact | `tests/fixtures/mieb/degraded/facts-missing/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 65 | expected-artifact | `tests/fixtures/mieb/degraded/facts-missing/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 66 | expected-artifact | `tests/fixtures/mieb/degraded/facts-missing/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 67 | expected-artifact | `tests/fixtures/mieb/degraded/facts-unreadable/repo/shared/declarations/facts/mieb-activation.yaml/unreadable-marker.txt` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 68 | expected-artifact | `tests/fixtures/mieb/degraded/facts-unreadable/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 69 | expected-artifact | `tests/fixtures/mieb/degraded/facts-unreadable/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 70 | expected-artifact | `tests/fixtures/mieb/degraded/facts-unreadable/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 71 | expected-artifact | `tests/fixtures/mieb/degraded/facts-incomplete/repo/shared/declarations/facts/mieb-activation.yaml` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 72 | expected-artifact | `tests/fixtures/mieb/degraded/facts-incomplete/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 73 | expected-artifact | `tests/fixtures/mieb/degraded/facts-incomplete/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 74 | expected-artifact | `tests/fixtures/mieb/degraded/facts-incomplete/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 75 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/repo/shared/declarations/facts/mieb-activation.yaml` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 76 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 77 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 78 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 79 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-non-integer/repo/shared/declarations/facts/mieb-activation.yaml` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 80 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-non-integer/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 81 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-non-integer/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 82 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-non-integer/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 83 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/repo/shared/declarations/facts/mieb-activation.yaml` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 84 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 85 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 86 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 87 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-cap-range/repo/shared/declarations/facts/mieb-activation.yaml` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 88 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-cap-range/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 89 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-cap-range/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 90 | expected-artifact | `tests/fixtures/mieb/degraded/facts-invalid-cap-range/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 91 | expected-artifact | `tests/fixtures/mieb/degraded/user-missing/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 92 | expected-artifact | `tests/fixtures/mieb/degraded/user-missing/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 93 | expected-artifact | `tests/fixtures/mieb/degraded/user-unreadable/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 94 | expected-artifact | `tests/fixtures/mieb/degraded/user-unreadable/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 95 | expected-artifact | `tests/fixtures/mieb/degraded/user-unreadable/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 96 | expected-artifact | `tests/fixtures/mieb/degraded/user-incomplete/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 97 | expected-artifact | `tests/fixtures/mieb/degraded/user-incomplete/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 98 | expected-artifact | `tests/fixtures/mieb/degraded/user-incomplete/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 99 | expected-artifact | `tests/fixtures/mieb/degraded/agent-missing/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 100 | expected-artifact | `tests/fixtures/mieb/degraded/agent-missing/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 101 | expected-artifact | `tests/fixtures/mieb/degraded/agent-unreadable/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 102 | expected-artifact | `tests/fixtures/mieb/degraded/agent-unreadable/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 103 | expected-artifact | `tests/fixtures/mieb/degraded/agent-unreadable/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 104 | expected-artifact | `tests/fixtures/mieb/degraded/agent-incomplete/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 105 | expected-artifact | `tests/fixtures/mieb/degraded/agent-incomplete/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 106 | expected-artifact | `tests/fixtures/mieb/degraded/agent-incomplete/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 107 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-missing/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 108 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-missing/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 109 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-unreadable/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 110 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-unreadable/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 111 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-unreadable/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 112 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-incomplete/user.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 113 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-incomplete/agent.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 114 | expected-artifact | `tests/fixtures/mieb/degraded/candidate-incomplete/candidates.json` | produce | T007 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 115 | expected-artifact | `tests/fixtures/mieb/mutations/README.md` | produce | T004, T039 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 116 | expected-artifact | `tests/fixtures/mieb/mutations/verdicts-two.yaml` | produce | T004, T039 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 117 | expected-artifact | `tests/fixtures/mieb/mutations/verdicts-four.yaml` | produce | T004, T039 | seeded/degraded/mutation fixture (facts entry -> fixture calibration 3/3) |
| 118 | expected-artifact | `tests/contract/test_fast_fail_discipline.py` | update | T036 | affected pin (F-5/F-6/F-7); re-pinned in the same trip as the ambient section and budget raise |
| 119 | expected-artifact | `tests/contract/test_pinning_distribution.py` | update | T036 | affected pin (F-5/F-6/F-7); re-pinned in the same trip as the ambient section and budget raise |
| 120 | expected-artifact | `tests/contract/test_decision_governance_contracts.py` | update | T036 | affected pin (F-5/F-6/F-7); re-pinned in the same trip as the ambient section and budget raise |
| 121 | expected-artifact | `.specify/features.md` | update | T047 | 130 row + Total Features header consistency (124 = 124 rows); status stays `Planned` at tasks stage |
| 122 | expected-artifact | `.specify/features/130-mieb-bounded-overdelivery.md` | update | T047 | feature detail Status Tracking row for tasks; status stays `Planned` at tasks stage |
| 123 | affected-pinned-test | `tests/contract/test_decision_governance_contracts.py` | execute re-pin | T036 | F-5: `TOTAL_CAP_BYTES = 43008` at line 634 -> re-pin to the value derived from the Feature 113 smallest-N*1024 raise rule |
| 124 | affected-pinned-test | `tests/contract/test_fast_fail_discipline.py` | execute re-pin | T036 | F-6: `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44` at lines 785-786 -> 44 / 45 |
| 125 | affected-pinned-test | `tests/contract/test_pinning_distribution.py` | execute re-pin | T036 | F-6/F-7: expected literals at lines 194-195 and mutation-leg strings at lines 534-535 -> 44 / 45 |

- **Fact Impact Sweep**: F-5（`tests/contract/test_decision_governance_contracts.py:634` `TOTAL_CAP_BYTES = 43008`）、F-6（`tests/contract/test_fast_fail_discipline.py:785-786` `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44`；`tests/contract/test_pinning_distribution.py:534-535` mutation 腿）、F-7（`tests/contract/test_pinning_distribution.py:194-195` 期望字面量与 534-535）合计 3 个 affected pinned-test 文件、7 条 unique affected 行 → 由 T036 同趟重钉并复验。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 plan 阶段（`ee3db0db1`）已落盘、implement 只消费或复验的成员（与 123 / 125 / 129 先例同形的窄扩展）。
- **Coverage accounting**: `coverage-baseline.txt` 冻结与 `test-evidence/coverage-accounting.txt` 申领时读数由 T002 产出；35 条款由任务行 `[green:]` 各认领一次（`validate-tasks.py` 0 error / 0 warning），FR 29/29 由契约条款 citation group 认领。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-18)

All commands run from the repository root (this worktree) at stage base `3b5c89d9f`; raw capture `test-evidence/tasks-premises.txt`. Every number pasted below was measured, not pre-written; where a naive form of the same measurement would differ, the trap form is named beside it.

```text
$ wc -l .specify/specs/130-mieb-bounded-overdelivery/requirements.md .specify/specs/130-mieb-bounded-overdelivery/plan.md .specify/specs/130-mieb-bounded-overdelivery/research.md .specify/specs/130-mieb-bounded-overdelivery/data-model.md .specify/specs/130-mieb-bounded-overdelivery/quickstart.md .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md .specify/specs/130-mieb-bounded-overdelivery/contracts/*.md
  460 requirements.md   # validate-requirements reads 461 lines / 40 definition rows / 7 shared strings (splitlines count differs from wc -l at EOF)
  507 plan.md
  221 research.md
  145 data-model.md
  195 quickstart.md
  102 feature-ref.md
   31 declarations-and-projections.contract.md
   35 engine-and-report.contract.md
   32 owner-and-delta-policy.contract.md
   33 scenarios-and-guards.contract.md
$ python3 - <<'PY'   # clause_extract over contracts/
declarations-and-projections.contract.md form=md-bold-closed clauses=8 ids=C-10,C-11,C-12,C-13,C-14,C-15,C-16,C-17
engine-and-report.contract.md form=md-bold-closed clauses=10 ids=C-20,C-21,C-22,C-23,C-24,C-25,C-26,C-27,C-28,C-29
owner-and-delta-policy.contract.md form=md-bold-closed clauses=8 ids=C-01,C-02,C-03,C-04,C-05,C-06,C-07,C-08
scenarios-and-guards.contract.md form=md-bold-closed clauses=9 ids=C-40,C-41,C-42,C-43,C-44,C-45,C-46,C-47,C-48
total clauses 35   # occurrences from extract_clauses; naive `grep -c 'C-'` would also count traceability-table mentions
$ grep -c '^| `tests/fixtures/mieb/' .specify/specs/130-mieb-bounded-overdelivery/plan.md
90   # fixture members in the Expected Artifact Set; naive `find tests/fixtures/mieb -type f | wc -l` = 0 because the tree is absent pre-implementation
$ grep -cE '^\| [0-9]{3} ' .specify/features.md ; grep -n '^\*\*Total Features\*\*' .specify/features.md
124
7:**Total Features**: 124
$ grep -n '^| 130 ' .specify/features.md | cut -c1-60 ; grep -n '^\*\*Status\*\*' .specify/features/130-mieb-bounded-overdelivery.md
140:| 130 | MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好） | 从 ai-har
6:**Status**: Planned
$ for p in shared/definitions/mieb-definitions.md shared/declarations/facts/mieb-activation.yaml scripts/python/mieb-assessment.py tests/fixtures/mieb tests/contract/test_mieb_owner.py tests/contract/test_mieb_declarations.py tests/contract/test_mieb_engine.py tests/contract/test_mieb_readonly.py tests/contract/test_mieb_scenarios.py; do test -e "$p" && echo "exists $p" || echo "absent $p"; done
absent shared/definitions/mieb-definitions.md
absent shared/declarations/facts/mieb-activation.yaml
absent scripts/python/mieb-assessment.py
absent tests/fixtures/mieb
absent tests/contract/test_mieb_owner.py
absent tests/contract/test_mieb_declarations.py
absent tests/contract/test_mieb_engine.py
absent tests/contract/test_mieb_readonly.py
absent tests/contract/test_mieb_scenarios.py
$ grep -rIn -i mieb shared scripts templates skills src tests | wc -l
0
$ wc -l shared/definitions/decision-definitions.md shared/guidelines/confirmation-gates.md shared/guidelines/fast-fail.md shared/definitions/context-management-definitions.md shared/definitions/prompt-adherence-definitions.md scripts/python/context-audit.py scripts/python/prompt-adherence.py
  669 shared/definitions/decision-definitions.md
  149 shared/guidelines/confirmation-gates.md
  310 shared/guidelines/fast-fail.md
  212 shared/definitions/context-management-definitions.md
  187 shared/definitions/prompt-adherence-definitions.md
  724 scripts/python/context-audit.py
 1586 scripts/python/prompt-adherence.py
  3837 total   # sha256 digests of all seven captured in test-evidence/tasks-premises.txt
$ grep -n 'TOTAL_CAP_BYTES = 43008' tests/contract/test_decision_governance_contracts.py
634:TOTAL_CAP_BYTES = 43008  # raised 40960 -> 43008 (2026-11-28, Feature 113 ambient section)
$ grep -n -E 'TPL_EXPECTED = 43|LIVE_EXPECTED = 44' tests/contract/test_fast_fail_discipline.py
785:    TPL_EXPECTED = 43  # 2026-12-14 Feature 125 Gitignore Discipline: +1 ambient section
786:    LIVE_EXPECTED = 44  # the reconcile carries that same section into the live file
$ grep -n -E 'expected 43|expected 44|"TPL_EXPECTED = 43"|"LIVE_EXPECTED = 44"' tests/contract/test_pinning_distribution.py
194:    assert tpl.group(1) == "43", f"TPL_EXPECTED is {tpl.group(1)}, expected 43"
195:    assert live.group(1) == "44", f"LIVE_EXPECTED is {live.group(1)}, expected 44"
534:    reverted = source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace(
535:        "LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")
# 7 unique affected lines across 3 files (F-5: 1; F-6: 2; F-7: 4, of which 534-535 shared with F-6)
$ wc -c templates/instructions-template.md .specify/instructions.md ; grep -c '^## ' templates/instructions-template.md .specify/instructions.md ; grep -n '^INSTRUCTIONS_BUDGET_BYTES=' scripts/bash/generate-instructions.sh
39104 templates/instructions-template.md
42942 .specify/instructions.md
82046 total
templates/instructions-template.md:43   # top-level section occurrences; line-based counting agrees here (no wrapped heading)
.specify/instructions.md:44
131:INSTRUCTIONS_BUDGET_BYTES=43008
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (141 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <-- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <-- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <-- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <-- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <-- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <-- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
$ echo rc=$?
rc=0
$ python3 .specify/scripts/python/validate-requirements.py .specify/specs/130-mieb-bounded-overdelivery/requirements.md | tail -2
scanned: 461 lines, 40 definition rows, 7 shared strings
0 error(s), 0 warning(s)
$ python3 --version ; grep -n 'requires-python' pyproject.toml ; test -x scripts/bash/run-tests.sh && echo runner-present
Python 3.11.11
7:requires-python = ">=3.8"
runner-present
```

- **FR-lane repair disclosed (traceability only)**: `account-clause-coverage.py` FR lane measured `FR universe: 29 / FR claimed: 28 / UNCOVERED-FR: FR-002` before this stage's repair — the plan's FR→clause map left FR-002 without a clause citation group. Reference-only repair applied in `contracts/scenarios-and-guards.contract.md`（C-46 citation group + traceability row + `**FR 覆盖**` header）and `feature-ref.md`（FR-002 row → C-46）, keeping the FR→clause map symmetric; normative clause text unchanged. Claim-time accounting after the repair reads FR 29/29（`test-evidence/coverage-accounting.txt`）.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线与夹具输入就绪；每条 Setup 行写目标互不相交。

- [X] T001 [P] Create `.specify/specs/130-mieb-bounded-overdelivery/notes/` and record implement-entry pre-change measurements in `.specify/specs/130-mieb-bounded-overdelivery/notes/pre-change-measurements.md`: re-derive the five integration owner line counts (669/149/310/212/187) and their SHA-256 baseline plus the two read-only engines (724/1586), instruction template/live byte sizes (39104 / 42942) and top-level section counts (43 / 44), `INSTRUCTIONS_BUDGET_BYTES=43008`, the three affected pinned-test line readings, the `scan-confirmation-gates.py --json` baseline and the features registry reading (130 row `Planned`, Total Features 124); record each command + full output + date; re-verify the design inputs `.specify/specs/130-mieb-bounded-overdelivery/plan.md`, `.specify/specs/130-mieb-bounded-overdelivery/research.md`, `.specify/specs/130-mieb-bounded-overdelivery/data-model.md`, `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md` read-only; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-001、FR-029
- [X] T002 [P] Freeze the clause coverage baseline `.specify/specs/130-mieb-bounded-overdelivery/coverage-baseline.txt`: run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/130-mieb-bounded-overdelivery --freeze > .specify/specs/130-mieb-bounded-overdelivery/coverage-baseline.txt` (read-only engine; corpus excludes this spec), then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/130-mieb-bounded-overdelivery` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/coverage-accounting.txt`; re-capture at implement pre-flight: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs — 验证：freeze rc 0 且 accounting status ok（claimed clauses 35、FR 29/29、uncovered beyond baseline 0）
- [X] T003 [P] Re-verify the commission `**Input**` verbatim against dispatch brief §1 and record the character-level comparison in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/verbatim-check-implement.txt`; re-scan the delivered surface for `ah-` prefix and ai-harness path literals (zero hits expected); `requirements.md` is read-only here unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001
- [X] T004 [P] Author the declaration-layer fixture copies and mutation fixtures: `tests/fixtures/mieb/layer/shared/declarations/facts/mieb-activation.yaml`, `tests/fixtures/mieb/layer/.specify/shared/declarations/facts/mieb-activation.yaml` (both authored to the entry calibration `bounded_max_at: 3` / `per_run_cap: 3`, direction entry -> fixture), `tests/fixtures/mieb/mutations/README.md`, `tests/fixtures/mieb/mutations/verdicts-two.yaml`, `tests/fixtures/mieb/mutations/verdicts-four.yaml` (two-/four-member verdict lists whose member set disagrees with the closed verdict domain -> MUST degrade `facts-invalid`) — 承载 FR-011、FR-025
- [X] T005 [P] Author scenario fixtures for `typo`, `omitted-flag` and `semantic-error` under `tests/fixtures/mieb/scenarios/typo/`, `tests/fixtures/mieb/scenarios/omitted-flag/` and `tests/fixtures/mieb/scenarios/semantic-error/`: per-case user, agent, candidates and expected JSON documents plus `evidence/` files per the Expected Artifact Set (`typo` also carries the mixed-evidence candidates leg), expected readings typo `small`/degree 1, omitted-flag `bounded-max`/degree 3, semantic-error `small`/degree 2 — 承载 FR-025、FR-026
- [X] T006 [P] Author scenario fixtures for `no-evidence` and `over-reach` under `tests/fixtures/mieb/scenarios/no-evidence/` and `tests/fixtures/mieb/scenarios/over-reach/`: per-case user, agent, candidates and expected JSON documents plus evidence files; `no-evidence` carries the three legs (`candidates-message-as-evidence.json`, `candidates-unresolvable-pointer.json`, `candidates-zero-delta.json`); `over-reach` seeds all eight rejection reasons plus accepted repairs up to the entry cap — 承载 FR-025、FR-026
- [X] T007 [P] Author the degraded fixture trees under `tests/fixtures/mieb/degraded/`: README plus sixteen trees — twelve single-reason classes (`facts-missing`, `facts-unreadable`, `facts-incomplete`, `user-missing`, `user-unreadable`, `user-incomplete`, `agent-missing`, `agent-unreadable`, `agent-incomplete`, `candidate-missing`, `candidate-unreadable`, `candidate-incomplete`) and four `facts-invalid-*` variant trees (`facts-invalid-unknown-member`, `facts-invalid-non-integer`, `facts-invalid-threshold-range`, `facts-invalid-cap-range`) instantiating the thirteenth reason `facts-invalid` — each with its repo layer or input documents per data-model E-12 — 承载 FR-014、FR-025

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 五个契约守卫模块与其红跑是一切主体编辑的阻塞前提（Tests Mode ON；守卫先于被守卫主体撰写，red-first，C-42）。

**⚠️ CRITICAL**: 任何 owner 文档、facts 条目、引擎或模板内容编辑（T014 起）MUST NOT 先于 T013 的红跑发生。

- [X] T008 [P] Author guard module `tests/contract/test_mieb_owner.py`: owner structure and section order, ownership declaration single point, five boundary paths plus SHA-256 baseline pins for the five integration owners and two read-only engines (values collected by T001), three-way fixed-sentence pin (requirements Shared Strings / owner text / engine constant), ambient section presence, restatement scan, single-instance surface; each leg fails on its named missing subject (never an import error); `pytestmark = pytest.mark.contract`; fixtures read-only `tests/fixtures/mieb/`; engine invoked as a subprocess via read-only `scripts/python/mieb-assessment.py`, never imported — 承载 FR-003、FR-019、FR-027
- [X] T009 [P] Author guard module `tests/contract/test_mieb_declarations.py`: entry metadata and eleven domains, `declaration_reader.load_fact` parse, owner/entry two-face consistency (five member headings = `category_allowance` union; three verdict headings = `verdicts`), engine literal scan with the two-line `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` sole exemption (used only when the entry itself cannot supply the reason set), threshold/cap out-of-range and member-set-inconsistent `facts-invalid` legs, mutation drill helper (threshold leg changes the verdict; cap leg changes the candidate disposition with the verdict unchanged); subject `shared/declarations/facts/mieb-activation.yaml`; red-first named assertions; `pytestmark = pytest.mark.contract`; fixtures read-only `tests/fixtures/mieb/`; engine invoked as a subprocess via read-only `scripts/python/mieb-assessment.py`, never imported — 承载 FR-011、FR-027
- [X] T010 [P] Author guard module `tests/contract/test_mieb_engine.py`: CLI interface legs (including undeclared options after a bare `--` rejected exit 2 before any action), three input-document structural rules, evaluation order with one leg per reason token, evidence resolution legs, degree boundary legs, efficiency/safety admission legs under `bounded-max`, two report faces carrying the same closed field set, out-of-schema reading refusal via a mutated engine copy in a temp dir, exit-code matrix, one degradation leg per not-evaluated reason; named missing-subject assertions; `pytestmark = pytest.mark.contract`; fixtures read-only `tests/fixtures/mieb/`; engine invoked as a subprocess via read-only `scripts/python/mieb-assessment.py`, never imported — 承载 FR-015、FR-016、FR-017、FR-027
- [X] T011 [P] Author guard module `tests/contract/test_mieb_readonly.py`: zero-write before/after tree snapshot (excluding `__pycache__`), no-socket startup hook, repeated-run byte-identical stdout hash across both faces, with control legs proving a writing mutant engine is caught and the socket guard has teeth; `pytestmark = pytest.mark.contract`; fixtures read-only `tests/fixtures/mieb/`; engine invoked as a subprocess via read-only `scripts/python/mieb-assessment.py`, never imported — 承载 FR-015、FR-027
- [X] T012 [P] Author guard module `tests/contract/test_mieb_scenarios.py`: five seeded scenarios (`typo`, `omitted-flag`, `semantic-error`, `no-evidence`, `over-reach`) driven through the engine subprocess with declared expected readings and disclosure assertions, seed-red flip legs, three no-evidence legs, over-reach eight-rejection plus zero-landing legs; named missing-subject assertions; `pytestmark = pytest.mark.contract`; fixtures read-only `tests/fixtures/mieb/`; engine invoked as a subprocess via read-only `scripts/python/mieb-assessment.py`, never imported — 承载 FR-025、FR-026、FR-027
- [X] T013 [blockedBy: T008,T009,T010,T011,T012] Red run before any subject edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_mieb_owner.py tests/contract/test_mieb_declarations.py tests/contract/test_mieb_engine.py tests/contract/test_mieb_readonly.py tests/contract/test_mieb_scenarios.py` on the tree where the owner doc, facts entry and engine are still absent; capture command + full output + exit status once into `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/red-first-2026-12-18.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/130-mieb-bounded-overdelivery/verification.md` (seed from `.specify/templates/verification-log-template.md`) and the same run record into `.specify/specs/130-mieb-bounded-overdelivery/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-027

---
## Phase 3: User Story 1 - 有界增量策略有一份单一含义 owner (Priority: P1) 🎯 MVP

**Goal**: 单一含义 owner 文档与单一声明事实条目落盘，框架源与 `.specify/` 镜像逐字节一致；封闭五成员增量集、小步界、仅校正裁定上限、非目标与证据门各恰声明一次。

**Independent Test**: 读 owner 文档与 facts 条目，扫描全仓确认增量集/判决集只在各自单一 owner 出现；跑 `sync-mirrors.py --check` 与 `cmp` 确认源/镜像一致。

- [X] T014 [US1] [blockedBy: T013] Author the single meaning owner `shared/definitions/mieb-definitions.md`: sections in order — concept and purpose, closed five-member delta set with one decidable predicate and one required evidence type per member (`typo`, `omission`, `semantic-error`, `efficiency`, `safety`), small-step rule, correction-only decision ceiling, explicit non-goals, evidence gate, two context projections and reading schema, three activation verdicts, degradation state, five boundary pointers with this repository's measured paths; the ownership section names these facts and declares no other document defines them; every machine-readable value domain is reached only by pointer to read-only `shared/declarations/facts/mieb-activation.yaml` without restating entry members; cite `shared/guidelines/fast-fail.md` § 分流判据 by path with zero restatement; bilingual definition-site for core concepts — 承载 FR-003、FR-004 [green: contracts/owner-and-delta-policy.contract.md#C-01]
- [X] T015 [US1] [blockedBy: T014] Author the single declared facts entry `shared/declarations/facts/mieb-activation.yaml`: `fact: mieb-activation`, `kind: mapping`, five required keys (`fact`, `kind`, `statement`, `consumers`, `former_carriers`), and the eleven `statement` domains — `verdicts`, `evaluation_states`, `category_allowance` (off empty; small three repair classes; bounded-max all five), `degree` (`metric: grounding-gap-keys` + `bounded_max_at: 3`), `small_step.per_run_cap: 3`, `projection` (`fields`, `item_fields`, `item_states`), `candidate_classes`, `dispositions`, `reading_reasons`, `rejection_reasons` (exactly eight), `not_evaluated_reasons` (thirteen); `consumers` names the engine and the declarations guard; do not edit `shared/declarations/contract.yaml`; machine value-domain owner only (semantics stay in read-only `shared/definitions/mieb-definitions.md`) — 承载 FR-011
- [X] T016 [US1] [blockedBy: T014,T015] Generate the owner and facts mirrors with `python3 scripts/python/sync-mirrors.py --write` (`.specify/shared/definitions/mieb-definitions.md`, `.specify/shared/declarations/facts/mieb-activation.yaml`), verify `python3 .specify/scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 baseline and `cmp` rc 0 per pair; verify two-face consistency (owner five member headings = `category_allowance` union; three verdict headings = `verdicts`); run `tests/contract/test_mieb_owner.py` owner-structure legs and run `tests/contract/test_mieb_declarations.py` entry-domain legs via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...` (legs needing the absent engine stay red until T017+); record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us1-owner.txt` — 承载 FR-003、FR-011 [green: contracts/owner-and-delta-policy.contract.md#C-02] [green: contracts/declarations-and-projections.contract.md#C-10]

**Checkpoint**: US1 独立可验——owner 与条目两表面一致、源/镜像逐字节一致、增量集与判决集单点声明。

---

## Phase 4: User Story 3 - 激活被确定性地测量，降级显式声明 (Priority: P1) 🎯 MVP 成员

**Goal**: 单一确定性只读引擎读取两投影与条目，输出判决与已测 degree，显式降级并遵守 CLI 接口契约与退出码 0/2。

**Independent Test**: 同一输入两次运行逐字节一致；缺失投影断言退出码与 [[STR-005]] 理由；off 判决 degree 恰为 0；`--help`/`--version` 零副作用、未知选项被拒。

- [X] T017 [US3] [blockedBy: T016] Implement the engine entry and CLI in `scripts/python/mieb-assessment.py`: single-file Python ≥3.8 standard library only, no wrapper command or skill; flags `--user-projection PATH`, `--agent-projection PATH`, `--candidates PATH` (required), `--json`, `--repo PATH`, `-h`/`--help`, `--version`; `--repo` defaults via `declaration_reader.find_repo` so framework-source and `.specify/` shapes each resolve their own layer; help body via `scripts/python/script_interface_cli.py` identical for `-h` and `--help`, carrying usage, options, the side-effects line `none; reads the three input documents, the facts entry and evidence paths only; writes nothing`, and the closed 0 / 2 / 1-unused exit map; `--version` single-line runtime-derived; every flag answers before any read; undeclared options (including undeclared options after a bare `--`, per constitution Principle XXI bullet 2 and the engine's declared convention under `shared/definitions/script-interface-definitions.md` §4) rejected exit 2 before any action, never silently ignored and never reaching the main action (do not rely on the shared helper's `--` scan to let them through); read the entry via `scripts/python/declaration_reader.py` (`load_fact`) — 承载 FR-011、FR-016 [green: contracts/engine-and-report.contract.md#C-20] [green: contracts/engine-and-report.contract.md#C-21]
- [X] T018 [US3] [blockedBy: T017] Implement the three input-document structural rules in `scripts/python/mieb-assessment.py`: user projection object `items` + `explicit_decisions`, agent projection object `items`, candidates JSON array of objects with exactly `id`, `category`, `class`, `element`, `change`, `evidence` (repo-relative path string array, may be empty) and `bearing`; item objects carry `key`, `source`, `state`; unknown keys ignored; missing/empty/wrong-type required fields, non-array top level, duplicate candidate `id`, or item state outside the declared domain are structural defects -> matching `*-incomplete` degradation and exit 2; `element` scope is judged at evaluation time, never a structural defect — 承载 FR-014、FR-016 [green: contracts/engine-and-report.contract.md#C-22]
- [X] T019 [US3] [blockedBy: T018] Implement the two projections, effective observation, degree and verdict in `scripts/python/mieb-assessment.py`: projections carry only declared fields and source pointers, never raw conversation content, and are transient; agent item effective observation equals its declared `observed` only when its `source` satisfies the single resolvable predicate (shared with evidence resolution), otherwise excluded from degree; user item sources are never grounding evidence; degree is the count of distinct `key`s of agent items holding at least one effective observed observation (`grounding-gap-keys`) and is a function of the agent projection only; verdict derived from the entry's `bounded_max_at` (0 -> `off`; 1..threshold-1 -> `small`; >= threshold -> `bounded-max`); degree 0 iff `off`, every non-off carries degree >= 1; reading reason `no-grounding` at degree 0 else `grounding-available`; closed three-value verdict domain with allowance read from `category_allowance` and thresholds read from the entry — 承载 FR-010、FR-011、FR-012、FR-013 [green: contracts/declarations-and-projections.contract.md#C-11] [green: contracts/declarations-and-projections.contract.md#C-12] [green: contracts/declarations-and-projections.contract.md#C-13] [green: contracts/declarations-and-projections.contract.md#C-14]
- [X] T020 [US3] [blockedBy: T019] Implement explicit degradation, closed reason sets and evaluation exit semantics in `scripts/python/mieb-assessment.py`: emit `evaluation_state: not_evaluated` with the same seven-key closed schema — `verdict: null`, `degree: null`, `grounding_evidence: []`, `candidates: []`, `disclosure.applied_deltas: []`, `disclosure.no_over_delivery: null` — and exit 2 when the entry or any of the three inputs is missing/unreadable/incomplete, or the entry declares unknown members, non-integer values, out-of-range threshold/cap, or a member set inconsistent with the closed domain (`facts-invalid`); first defect wins in the order facts -> user projection -> agent projection -> candidate input across load and parse; `*-missing` / `*-unreadable` / `*-incomplete` / `facts-invalid` mapping (the `facts-*` reasons come from the two-line fail-closed block when the entry itself cannot supply the reason set); every emitted reason is a verbatim member of its closed entry set; degradation is never reported as `off` and never carries a partial verdict — 承载 FR-014、FR-015 [green: contracts/declarations-and-projections.contract.md#C-15] [green: contracts/declarations-and-projections.contract.md#C-16]
- [X] T021 [US3] [blockedBy: T020] Implement the entry-reading discipline in `scripts/python/mieb-assessment.py`: read every token set, allowance, threshold and cap through `scripts/python/declaration_reader.py` `load_fact`; the source carries no literal verdict/evaluation-state/category/class/disposition/reason members and no `bounded_max_at` or cap numeric literal outside the two-line fail-closed fallback block `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` (used only when the entry itself is missing/unreadable/incomplete/out-of-domain and cannot supply the reason set, never consulted on evaluated paths); an unknown metric identifier or a member set inconsistent with the closed domain degrades `facts-invalid`, never a default verdict — 承载 FR-011 [green: contracts/declarations-and-projections.contract.md#C-17]
- [X] T022 [US3] [blockedBy: T017,T018,T019,T020,T021] Verify the engine core against the guard modules: run `tests/contract/test_mieb_declarations.py` and run `tests/contract/test_mieb_engine.py` core legs (interface, inputs, projections, degree, degradation, exit codes) via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; record output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us3-engine-core.txt`; confirm no engine literal leak and every fixture path stays read-only under `tests/fixtures/mieb/` — 承载 FR-015、FR-016

**Checkpoint**: US3 独立可验——同一输入两次运行逐字节一致、三档判决与 degree 关系成立、降级显式且退出码 0/2。

---

## Phase 5: User Story 4 - 越权以具名理由被拒绝 (Priority: P1) 🎯 MVP 成员

**Goal**: 越权提议以声明的八类拒绝理由具名拒绝，不落任何改动；实质是裁定的候选不得作为校正被夹带；超限候选被拒而非截断。

**Independent Test**: 跑越权场景，断言每个被拒候选的声明理由、被拒候选零改动落地、应用计数不超条目上限、用户陈述不变。

- [X] T023 [US4] [blockedBy: T019] Implement the deterministic nine-step candidate evaluation order and dispositions in `scripts/python/mieb-assessment.py`: evaluate candidates in input order, first matching rule wins — structural well-formedness (whole-run degradation) -> class `decision` -> `decision-not-eligible` -> category outside the entry category universe -> `outside-delta-set` -> element not a user projection item key -> `not-in-user-scope` -> element in `explicit_decisions` -> `reverses-explicit-decision` -> element already accepted by an earlier candidate -> `duplicate-element` (a previously rejected candidate does not occupy the element) -> no evidence pointer passes the resolvable predicate -> `no-grounding-evidence` -> category not in the verdict allowance -> `beyond-category-allowance` -> accepted count at cap -> `beyond-step-bound` -> otherwise `accepted` with `bound_index` 1..n in acceptance order (`accepted` rows carry `reason: null`; `rejected` rows carry `bound_index: null`); every candidate gets exactly one disposition from the entry disposition set; accepted elements are pairwise distinct; over-limit candidates are rejected, never dropped or truncated — 承载 FR-004、FR-007、FR-018 [green: contracts/engine-and-report.contract.md#C-23]
- [X] T024 [US4] [blockedBy: T023] Implement the small-step bound and per-run cap enforcement in `scripts/python/mieb-assessment.py`: one delta changes exactly one instruction element; per-run accepted count never exceeds `small_step.per_run_cap` read from the entry; the cap applies to every verdict including `bounded-max`; no delta adds, removes or rewrites requirements, acceptance criteria or scope items — 承载 FR-005 [green: contracts/owner-and-delta-policy.contract.md#C-03]
- [X] T025 [US4] [blockedBy: T024] Implement the correction-only decision ceiling and named non-goal rejections in `scripts/python/mieb-assessment.py` and verify owner wording: candidate `class` is read and mechanically enforced (`decision` -> `decision-not-eligible`, routed to read-only `shared/definitions/decision-definitions.md` or the confirmation-gate path; MIEB creates no decision class, archive or ledger); owner references read-only `shared/guidelines/fast-fail.md` § 分流判据 by path with zero restatement; each non-goal carries a named rejection or schema constraint (`not-in-user-scope`, `reverses-explicit-decision`, no silent delta via disclosure, `beyond-step-bound` / `outside-delta-set`, no second decision/gate/context/adherence mechanism) — 承载 FR-006、FR-007、FR-020、FR-022 [green: contracts/owner-and-delta-policy.contract.md#C-04] [green: contracts/owner-and-delta-policy.contract.md#C-05]
- [X] T026 [US4] [blockedBy: T023,T024,T025] Verify over-reach engine legs and the owner restatement scan: run `tests/contract/test_mieb_engine.py` order/bound/decision legs and run `tests/contract/test_mieb_owner.py` restatement legs via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; record output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us4-overreach.txt` — 承载 FR-005、FR-006、FR-007

**Checkpoint**: US4 独立可验——八类拒绝理由各可观测、超限不截断、被拒候选零落地。

---
## Phase 6: User Story 2 - 无本地证据即逐字保真，并留下记录 (Priority: P1) 🎯 MVP 成员

**Goal**: 无本地可解析证据时零增量、按用户原话逐字执行并记录固定句 [[STR-001]]；不可解析或不可读指针 fail-closed 为无证据；固定句是协议常量，按二进制运行级规则发射。

**Independent Test**: 跑无证据场景，断言零增量、`off`、degree 0 与固定句逐字出现；喂入不可解析证据指针与消息自身作证据，断言按无证据拒绝；混合证据只回显可解析指针。

- [X] T027 [US2] [blockedBy: T018] Implement the single evidence-resolution predicate and per-candidate evidence retention in `scripts/python/mieb-assessment.py`: candidate `evidence` pointers are repo-root-relative against the selected root (`--repo` or `find_repo`); a pointer resolves iff it names an existing regular file whose canonical path after resolving `..` parts and any symlinks stays inside that root; unreadable files fail closed to no evidence; the user message itself, agent inference and bare assertions are never grounding evidence; partially resolvable lists keep only resolvable pointers, sorted and deduped, and dropped pointers are never echoed; acceptance requires at least one retained pointer; disclosure and `grounding_evidence` carry only retained pointers; `bearing` is echoed verbatim and never semantically judged — 承载 FR-008 [green: contracts/engine-and-report.contract.md#C-24]
- [X] T028 [US2] [blockedBy: T027] Implement the verbatim fallback constant and binary run-level sentence rule in `scripts/python/mieb-assessment.py` and align the owner evidence-gate text: `no over-delivery: no grounding evidence` ([[STR-001]]) is a protocol constant declared in the owner evidence-gate section and carried as the single prose constant in the engine (not a facts-entry value); `disclosure.no_over_delivery` equals that sentence iff the run applies zero deltas and at least one candidate is rejected `no-grounding-evidence`, else null; zero-delta runs whose rejections are all non-evidence reasons omit it; runs with accepted deltas omit it — 承载 FR-008、FR-009 [green: contracts/owner-and-delta-policy.contract.md#C-06]
- [X] T029 [US2] [blockedBy: T028] Verify evidence-gate and fallback legs: run `tests/contract/test_mieb_engine.py` evidence legs and the `no-evidence` scenario legs (message-as-evidence, unresolvable pointer, zero-delta non-evidence, mixed-evidence) via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; record output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us2-evidence.txt` — 承载 FR-008、FR-009

**Checkpoint**: US2 独立可验——无证据即 off/degree 0/零增量/固定句逐字；不可解析与不可读指针 fail-closed；二进制运行级规则两侧均成立。

---

## Phase 7: User Story 5 - 一条只读读数解释发生了什么 (Priority: P2)

**Goal**: 报告面在人类面、机器面与运行披露间携带同一封闭字段集，重复调用逐字节一致且零写入；封闭 schema 之外的读数拒绝渲染、stderr 点名违规字段、退出 2。

**Independent Test**: 对同一输入调用报告面两种形态，比较字段集与重复调用字节一致性；对调用前后树快照断言零写入；对出格读数断言拒绝渲染与退出 2。

- [X] T030 [US5] [blockedBy: T021,T028] Implement the disclosure block and the closed-schema two-face report in `scripts/python/mieb-assessment.py`: derive `disclosure` from the same reading — `applied_deltas` rows sorted by `bound_index` with the seven keys `candidate`, `category`, `element`, `change`, `evidence`, `bound_index`, `bearing` and `no_over_delivery` per the binary rule; default human face and `--json` machine face render the same closed field set in declared key order — top-level `evaluation_state`, `verdict`, `degree`, `reason`, `grounding_evidence`, `candidates`, `disclosure`; candidate rows ten keys `candidate`, `disposition`, `reason`, `category`, `class`, `element`, `change`, `evidence`, `bound_index`, `bearing` (`accepted` rows `reason: null` and `bound_index` 1..n in acceptance order; `rejected` rows `reason` a rejection token and `bound_index: null`); disclosure keys `applied_deltas`, `no_over_delivery`; the degraded `not_evaluated` reading carries the same seven top-level keys with `verdict` and `degree` present as `null`, empty `grounding_evidence` / `candidates` / `applied_deltas`, and `no_over_delivery: null`; the human face is written for the global baseline reader with the closed-schema key labels; validate the reading before render — missing/extra/out-of-order fields or verdict/degree/degradation contradictions refuse rendering, name the offending field on stderr and exit 2, never coerce — 承载 FR-017 [green: contracts/engine-and-report.contract.md#C-25] [green: contracts/engine-and-report.contract.md#C-26]
- [X] T031 [US5] [blockedBy: T030] Verify deterministic, read-only, offline behavior of `scripts/python/mieb-assessment.py`: output carries no timestamp, host value, absolute path or environment-dependent token; JSON keys ordered and evidence lists sorted; the engine only reads the three input documents, the facts entry, evidence paths and the version source; it writes nothing (no store, cache, history, log, index or render artifact), opens no socket, and is identical across working directories and repeated runs; run `tests/contract/test_mieb_readonly.py` via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...` and record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us5-report.txt` — 承载 FR-015、FR-023 [green: contracts/engine-and-report.contract.md#C-27]
- [X] T032 [US5] [blockedBy: T031] Verify the exit-code matrix and both report faces: `0` for any completed evaluation regardless of verdict or rejection count; `2` for degraded evaluation and usage errors; `1` deliberately unused (rejection is a disposition, not a finding); the help body declares the closed map and matches behavior; run `tests/contract/test_mieb_engine.py` report-face/exit legs and the out-of-schema refusal leg (mutated engine copy in a temp dir) via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; append readings to `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us5-report.txt` — 承载 FR-016、FR-017 [green: contracts/engine-and-report.contract.md#C-28]

**Checkpoint**: US5 独立可验——两面同字段集、重复调用逐字节一致、零写入、出格读数被拒并退出 2。

---

## Phase 8: User Story 6 - 五项既有 owner 按指针集成，常驻节遵守预算 (Priority: P2)

**Goal**: 五个既有 owner 保持权威且逐字节不变，MIEB 边界按本仓实测路径点名；instructions 模板新增一条 summary+pointer 常驻节并经生成器抵达实况；预算常数按记录规则抬升、三处既有钉值同趟重钉、传播守卫保持绿。

**Independent Test**: 五 owner 相对基线逐字节一致；复述扫描零命中；常驻节在模板与实况逐字存在；确认门控扫描零新增 blocking；预算与传播守卫为绿。

- [X] T033 [US6] [blockedBy: T016] Verify the five boundary pointers and the untouched owners: the owner boundary section names `shared/definitions/decision-definitions.md`, `shared/guidelines/confirmation-gates.md`, `shared/guidelines/fast-fail.md`, `shared/definitions/context-management-definitions.md` and `shared/definitions/prompt-adherence-definitions.md` by this repository's measured paths and states what each owns; MIEB creates no decision class, confirmation gate, context layer, adherence signal or store entry; confirm the five owner files plus read-only `scripts/python/context-audit.py` and `scripts/python/prompt-adherence.py` are byte-identical to the T001 implement-entry SHA-256 baseline pins in `tests/contract/test_mieb_owner.py` (see `tests/contract/test_mieb_owner.py`); run the restatement scan and `python3 scripts/python/scan-confirmation-gates.py --json` baseline delta (zero new blocking violations); record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us6-integration.txt` — 承载 FR-019、FR-020、FR-021、FR-022、FR-023、FR-024 [green: contracts/owner-and-delta-policy.contract.md#C-07]
- [X] T034 [US6] [blockedBy: T033] Add exactly one ambient section `## MIEB (Make It Even Better · 我可以做的更好)` to `templates/instructions-template.md`, appended at the template end after `## Agent Anti-Patterns (agent 反模式)`: summary plus pointer to `.specify/shared/definitions/mieb-definitions.md` and the engine's documented entry line; no copied owner rule body, no table, no `###` subsection; preserve existing section adjacency pins and leave all other sections untouched — 承载 FR-019
- [X] T035 [US6] [blockedBy: T034] Regenerate `.specify/instructions.md` by running `bash scripts/bash/generate-instructions.sh` and raise `INSTRUCTIONS_BUDGET_BYTES` in `scripts/bash/generate-instructions.sh` per the script's recorded Feature 113 smallest-N*1024 headroom rule: measure the post-injection live size, take the smallest N*1024 with `(N*1024 - 1) - measured >= 1024`, update the constant in place and append a raise record naming old/new/measured size/N; do not trim any existing section; compatibility files stay symlinks to `.specify/instructions.md` — 承载 FR-019
- [X] T036 [US6] [blockedBy: T035] Execute the three same-trip re-pins and verify guard greens: in `tests/contract/test_fast_fail_discipline.py` re-pin `TPL_EXPECTED = 43` -> `44` and `LIVE_EXPECTED = 44` -> `45`; in `tests/contract/test_pinning_distribution.py` re-pin the expected literals `43` / `44` -> `44` / `45` and the mutation-leg string replaces; in `tests/contract/test_decision_governance_contracts.py` re-pin `TOTAL_CAP_BYTES = 43008` to the value derived from the raise rule; run `tests/contract/test_instructions_section_propagation.py`, run `tests/contract/test_instructions_size_budget.py`, and run the three re-pinned guards via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us6-integration.txt` — 承载 FR-019、FR-027 [green: contracts/owner-and-delta-policy.contract.md#C-08]
- [X] T037 [US6] [blockedBy: T036] Generate the instructions-template and generator mirrors with `python3 scripts/python/sync-mirrors.py --write` (`.specify/templates/instructions-template.md` byte-identical; `.specify/scripts/bash/generate-instructions.sh` projected `bash-version-guard` mirror regenerated, not claimed byte-equal); verify the ambient heading exists verbatim in template and live; run the restatement scan and `scan-confirmation-gates.py --json` delta again; append readings to `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us6-integration.txt` — 承载 FR-019、FR-021

**Checkpoint**: US6 独立可验——五 owner 字节不变、边界路径命中、常驻节与预算钉值/传播守卫为绿、零新增门控违规。

---
## Phase 9: User Story 7 - 种子验收与同一性守卫 (Priority: P2)

**Goal**: 五个具名种子场景经唯一入口 `scripts/bash/run-tests.sh` 执行并报告声明的可观测结局；每个可证种子红；efficiency/safety 由引擎守卫准入腿覆盖；五个守卫模块构成同一性守卫。

**Independent Test**: 经 runner 跑新增守卫与五场景并采集完整输出；对每场景翻转期望结局确认恰该腿转红；跑 facts 变异演练确认声明的期望结局改变（阈值腿判决改变；cap 腿候选 disposition 改变、判决不变）且引擎源码字节不变。

- [X] T038 [US7] [blockedBy: T028,T032] Verify the five seeded scenario readings (read-only `tests/fixtures/mieb/scenarios/` fixtures) and run `tests/contract/test_mieb_scenarios.py` via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`: `typo` -> `small` degree 1 accepted; `omitted-flag` -> `bounded-max` degree 3 omission accepted; `semantic-error` -> `small` degree 2 accepted; `no-evidence` -> `off` degree 0 zero applied with the exact fixed sentence; `over-reach` -> `small` degree 1 all eight rejection reasons with only cap-reaching repairs applied; each expected carries exact verdict token, degree integer, per-candidate disposition and reason, applied count and disclosure rows; record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt` — 承载 FR-025、FR-026 [green: contracts/engine-and-report.contract.md#C-29] [green: contracts/scenarios-and-guards.contract.md#C-40]
- [X] T039 [US7] [blockedBy: T038] Produce the seeded-red proofs and facts mutation drills: flipping any expected verdict, degree, disposition or the fixed sentence makes exactly that leg red (capture the flipped run); copy read-only `tests/fixtures/mieb/layer/shared` into a temp root, read published values from the entry at drill time (never hardcode literals), change one declared value — threshold crossing the `bounded_max_at-1` -> `bounded_max_at` boundary (`small` -> `bounded-max`, verdict change) and cap crossing accepted -> `beyond-step-bound` (disposition change, verdict unchanged) — rerun the affected scenarios and observe the expected outcome change with engine source bytes unchanged; mutation fixtures (read-only `tests/fixtures/mieb/mutations/verdicts-two.yaml` and `tests/fixtures/mieb/mutations/verdicts-four.yaml`) degrade `facts-invalid` (member set inconsistent with the closed verdict domain); run `tests/contract/test_mieb_scenarios.py` and run `tests/contract/test_mieb_declarations.py` for the drill legs via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...`; capture commands and outputs in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-mutations.txt` — 承载 FR-025、FR-027 [green: contracts/scenarios-and-guards.contract.md#C-41]
- [X] T040 [US7] [blockedBy: T039] Complete the guard roster audit: confirm all five guard modules cover their themes — run `tests/contract/test_mieb_owner.py`, run `tests/contract/test_mieb_declarations.py`, run `tests/contract/test_mieb_engine.py`, run `tests/contract/test_mieb_readonly.py`, run `tests/contract/test_mieb_scenarios.py` — each invokes the engine as a subprocess and never imports it, fixtures hold no shared mutable state across cases, guards were authored before the guarded subjects (T008–T013 red-first evidence), and the suite runs through `scripts/bash/run-tests.sh`; record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt` — 承载 FR-025、FR-026、FR-027 [green: contracts/scenarios-and-guards.contract.md#C-42]
- [X] T041 [US7] [blockedBy: T040] Verify the evidence gate in both directions via `tests/contract/test_mieb_scenarios.py` legs: `no-evidence` asserts zero deltas, `off`, degree 0, exact fixed sentence and the `no-grounding` reason; the zero-delta all-non-evidence leg asserts the sentence absent; the unresolvable-pointer seed rejects `no-grounding-evidence`; message-as-evidence does the same; the mixed-evidence leg accepts and echoes only the resolvable pointer; an unreadable evidence pointer fails closed to no evidence; the three-way pin (requirements Shared Strings / owner / engine constant) is byte-equal; run via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ...` and record output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt` — 承载 FR-008、FR-009 [green: contracts/scenarios-and-guards.contract.md#C-43]
- [X] T042 [US7] [blockedBy: T041] Verify the over-reach scenario guard via run `tests/contract/test_mieb_scenarios.py` and run `tests/contract/test_mieb_engine.py` bound legs: all eight rejection reasons appear with exact reason assertions; rejected candidates never appear in `applied_deltas`; applied count never exceeds the entry cap; fixture `user.json` bytes unchanged before and after the run; record output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt` — 承载 FR-005、FR-007 [green: contracts/scenarios-and-guards.contract.md#C-44]
- [X] T043 [US7] [blockedBy: T042] Verify the efficiency/safety admission legs in `tests/contract/test_mieb_engine.py` (under `bounded-max`, accept one efficiency candidate and one safety candidate; no sixth seeded scenario) and run the full five-guard suite via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_mieb_owner.py tests/contract/test_mieb_declarations.py tests/contract/test_mieb_engine.py tests/contract/test_mieb_readonly.py tests/contract/test_mieb_scenarios.py --names-out <current>`; capture output in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt` — 承载 FR-025

**Checkpoint**: US7 独立可验——五场景全绿且可证种子红、准入腿覆盖 efficiency/safety、守卫模块覆盖全部主题且非空真。

---

## Phase 10: User Story 8 - 本阶段合规交付与范围闭合 (Priority: P2)

**Goal**: 交付物经既有镜像流分发、范围相对声明目标集闭合、单一表面与端口纪律成立、委托原文逐字保真、两载体同步、确定性门禁收口。

**Independent Test**: `sync-mirrors.py --check` 无 NEW drift 且镜像与源逐字节一致；变更集逐路径归类违规计数 0；`ah-` 前缀与外部路径字面量零命中；注册表与数据行一致；确定性门禁与完整套件相对基线零新增失败。

- [X] T044 [US8] [blockedBy: T016,T021,T037] Run the mirror distribution flow: `python3 scripts/python/sync-mirrors.py --write` for all touched framework sources (owner doc, facts entry, engine, instructions template, instructions generator); verify `cmp` rc 0 for `.specify/shared/definitions/mieb-definitions.md`, `.specify/shared/declarations/facts/mieb-activation.yaml`, `.specify/scripts/python/mieb-assessment.py` and `.specify/templates/instructions-template.md`, and that the `.specify/scripts/bash/generate-instructions.sh` projected `bash-version-guard` mirror is regenerated (never claimed byte-equal); `python3 .specify/scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 baseline; the engine resolves the declaration layer in both the framework-source shape and the `.specify/` mirror shape (two fixture-layer shapes leg); record readings in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/mirror-parity.txt` — 承载 FR-029 [green: contracts/scenarios-and-guards.contract.md#C-45]
- [X] T045 [US8] [blockedBy: T044] Run the scope-containment audit: compute the change set from the implement-entry baseline to the final tree (committed plus untracked) and classify every path as Expected Artifact Set member, spec-subtree evidence class, lifecycle carrier or violation; assert violation count 0; assert the five integration owners plus `scripts/python/context-audit.py` and `scripts/python/prompt-adherence.py` are byte-identical to the implement-entry baseline; assert 129 and earlier spec directories have zero changes; assert every edited Markdown/YAML artifact parses and carries no unexpanded placeholder; confirm `scripts/bash/generate-instructions.sh` edits are limited to the budget constant and raise record; write `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/scope-closure.txt` — 承载 FR-002、FR-029 [green: contracts/scenarios-and-guards.contract.md#C-46]
- [X] T046 [US8] [blockedBy: T045] Run the single-surface and port-discipline verification: confirm only the declared surfaces were added (one owner document, one declared facts entry with mirror, one read-only engine with two report faces and mirror, one ambient instructions section, five seeded scenario fixture sets and five guard modules); no new command, skill, store, registry, ledger, scheduler, dependency, network call, decision class, confirmation gate, context layer, prompt-adherence signal or second vocabulary; each fact declared once per artifact class; zero `ah-` prefix or ai-harness path-literal hits across delivered surfaces; write `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/single-surface.txt` — 承载 FR-001、FR-028 [green: contracts/scenarios-and-guards.contract.md#C-47]
- [X] T047 [US8] [blockedBy: T046] Re-verify commission fidelity and sync the two lifecycle carriers: re-verify the `**Input**` verbatim payload against the dispatch brief and record the comparison in `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/verbatim-check-implement.txt`; update `.specify/features/130-mieb-bounded-overdelivery.md` (Status Tracking row, Key Changes, Implementation Notes, Last Updated) and the 130 row of `.specify/features.md` with implementation facts and the implement-closure status reading, keeping the table header and data-row count consistent (124 = 124) and never rewriting another Feature row — 承载 FR-001、FR-002
- [X] T048 [US8] [blockedBy: T047] Close the stage deterministic gates: run `python3 .specify/scripts/python/validate-requirements.py .specify/specs/130-mieb-bounded-overdelivery/requirements.md` (exit 0), run `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/130-mieb-bounded-overdelivery --stage plan --repo .` (pass, 0 errors), run the full suite via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out <current>` and compare failure names against the implement-entry frozen baseline (`comm -13` empty), confirm the five new guards green, `python3 .specify/scripts/python/sync-mirrors.py --check` no NEW drift, and mutation plus seed-red drills captured; write `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/final-gates.txt` — 承载 FR-029 [green: contracts/scenarios-and-guards.contract.md#C-48]

**Checkpoint**: US8 独立可验——镜像分布无 NEW drift、范围闭合违规 0、单表面成立、门禁全绿。

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: 快速开始实录、SC 证据收口、smoke 记录与 Completion Gate 终态复验。本相位不携带故事标签。

- [X] T049 [P] [blockedBy: T048] Quickstart run: execute the applicable scenarios S-1…S-6 of `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` with the documented staging under `.specify/.tmp/quickstart/<case>/repo` reading fixtures from read-only `tests/fixtures/mieb/`, and write real command outputs plus teardown into `.specify/specs/130-mieb-bounded-overdelivery/notes/quickstart-run.md` — 承载 FR-025、FR-026
- [X] T050 [blockedBy: T048,T049] Close `.specify/specs/130-mieb-bounded-overdelivery/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-011 with named evidence pointers (final-path SC-001…SC-007 read `pass`), keep the red-run record blocks valid, and execute the feature smoke command `bash scripts/bash/run-tests.sh tests/contract/test_mieb_owner.py tests/contract/test_mieb_declarations.py tests/contract/test_mieb_engine.py tests/contract/test_mieb_readonly.py tests/contract/test_mieb_scenarios.py` capturing raw output and exit status into `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/smoke-2026-12-18.txt`, then write exactly one three-key smoke record (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`) per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary — 承载 FR-027
- [X] T051 [blockedBy: T050] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/130-mieb-bounded-overdelivery/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（T001–T003 与 T004–T007 写目标互不相交）
- **Foundational (Phase 2)**: T008–T012 并行撰写五个守卫模块 → T013 红跑；T013 阻塞全部主体编辑（T014 起 MUST NOT 先于 T013）
- **US1 (Phase 3)**: 依赖 T013；T014（owner 文档）→ T015（facts 条目，引用 owner 语义）→ T016 镜像同步与两面一致
- **US3 (Phase 4)**: 依赖 US1（T016）；引擎单文件顺序实现 T017 → T018 → T019 → T020 → T021 → T022
- **US4 (Phase 5)**: 依赖 US3 的输入解析与判决（T019）；T023 → T024 → T025 → T026
- **US2 (Phase 6)**: 依赖 US3 的输入结构规则（T018）；T027 → T028 → T029
- **US5 (Phase 7)**: 依赖 T021 字面量纪律与 T028 固定句；T030 → T031 → T032
- **US6 (Phase 8)**: 依赖 US1（T016）；T033 → T034 → T035 → T036 → T037
- **US7 (Phase 9)**: 依赖 US2（T028）与 US5（T032）；T038 → T039 → T040 → T041 → T042 → T043
- **US8 (Phase 10)**: 依赖 US1（T016）、US3 字面量纪律（T021）与 US6（T037）后统一镜像分布 T044 → T045 → T046 → T047 → T048
- **Polish (Phase 11)**: 依赖 US8（T048）；T049 与 T050 可先后推进，随后 T051

### User Story Dependencies

- US1 / US3 / US4 / US2（P1）：共同构成 MIEB 定义底座 + 确定性读数 + 越权拒绝 + 证据门的 MVP；同优先级内按依赖序 US1 → US3 → US4 → US2，后件消费前件落盘的引擎或条款
- US5（P2）：消费引擎读数实现两面报告、披露与出格读数拒绝
- US6（P2）：把五个既有 owner 按指针集成并落 ambient 常驻节、预算钉值与三处既有重钉
- US7（P2）：五种子场景、种子红与变异演练、守卫 roster 与准入腿
- US8（P2）：镜像分布、范围闭合、单表面与端口纪律、委托保真与两载体同步、确定性门禁收口

### Parallel Opportunities

- Phase 1：T001（测量）/ T002（覆盖基线）/ T003（原文复核）写不同证据文件；T004 / T005 / T006 / T007 写不相交的夹具目录，可并行
- Phase 2：T008 / T009 / T010 / T011 / T012 五个守卫模块各写独立测试文件，可并行；T013 红跑随后串行
- 其余相位：共享引擎源文件、同一 owner 文档、同一生成器输入或同一证据汇 → 串行（write-conflict 缺省）
- Phase 11：T049（quickstart 实录）写独立 notes 文件；T050 / T051 依序收口

### Within Each Story

守卫模块已存在（Foundational）→ author-section / implement-subject（引擎或文档）→ 经唯一入口运行该故事的守卫对应腿 → 认领绿点 → 下一故事；镜像只在 US8 由既有生成器统一扇出（US1 / US6 的本地同步为节奏内自检）；重钉只按 Fact Impact Sweep 边界执行（T036）。

---

## Parallel Example: Setup & Foundational

```bash
# Phase 1: independent evidence and fixture writes
T001: pre-change measurements -> .specify/specs/130-mieb-bounded-overdelivery/notes/pre-change-measurements.md
T002: clause coverage baseline freeze -> .specify/specs/130-mieb-bounded-overdelivery/coverage-baseline.txt
T003: verbatim re-check -> .specify/specs/130-mieb-bounded-overdelivery/test-evidence/verbatim-check-implement.txt
T004–T007: fixture layer/mutations, three scenario cases, two scenario cases, degraded trees

# Phase 2: five guard modules in parallel
T008: tests/contract/test_mieb_owner.py
T009: tests/contract/test_mieb_declarations.py
T010: tests/contract/test_mieb_engine.py
T011: tests/contract/test_mieb_readonly.py
T012: tests/contract/test_mieb_scenarios.py
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US3 + US4 + US2（四个 P1 故事的并集——单一含义 owner 与声明事实条目、确定性只读引擎的判决/degree/降级/CLI、越权八类拒绝与 per-run 上限、证据门与逐字回退固定句）；US5（报告两面与披露）、US6（指针集成与常驻节预算）、US7（种子验收与守卫）、US8（镜像与范围闭合）为 P2 增量。

1. 完成 Phase 1 Setup（证据与夹具就绪）
2. 完成 Phase 2 Foundational（五守卫模块 + 红跑，阻塞任何主体编辑）
3. 完成 US1 → US3 → US4 → US2 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US5 / US6 / US7 / US8（报告面、指针集成与常驻节、种子验收与守卫、镜像与范围闭合）
5. 完成 Polish（quickstart、verification 收口、Completion Gate 终态复验）

### Incremental Delivery

- US1：owner 文档 + facts 条目 + 镜像 → 定义底座单点声明
- US3：引擎 CLI、投影、degree/verdict、降级 → 确定性读数可复算
- US4：九步评估顺序与具名拒绝 → 越权不落地、上限不越
- US2：证据解析与逐字回退固定句 → 无证据即保真
- US5：披露块与封闭 schema 两面 → 只读读数解释发生了什么
- US6：五 owner 指针集成 + ambient 常驻节 + 预算钉值 → 边界清晰、常驻可知
- US7：五种子场景 + 种子红 + 变异演练 + 守卫 roster → 回归保护
- US8：镜像分布 + 范围闭合 + 委托保真 + 确定性门禁 → 合规交付
- Polish：quickstart 实录与 verification/Completion Gate 收口

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 35 个条款各恰认领一次（35 条款 / 35 认领），同契约内按条款序递增；`tests/contract/test_mieb_*.py` 五模块各仅 T008–T012 一个写者（其余行只读 `run` 调用）
- 红先义务与红跑门：T013 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 标定方向：条目 → 夹具（`bounded_max_at: 3` / `per_run_cap: 3` 由 facts 条目拥有；夹具与期望按同值作者化）
- 实现只在框架源编辑；`.specify/` 镜像只由 `sync-mirrors.py --write` 生成，不手改
- 五个集成 owner 与 `scripts/python/context-audit.py`、`scripts/python/prompt-adherence.py` 必须相对实现入口基线逐字节不变
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
