# Tasks: Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）

**Requirement ID**: 117
**Requirement Key**: `117-plan-fact-impact`
**Related Feature**: 117 Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集） — `.specify/features.md` 行 117；本阶段维持 `Planned`，不推进生命周期
**Input**: Design documents from `.specify/specs/117-plan-fact-impact/`
**Prerequisites**: plan.md（Technical Context / Project Structure › [[STR-002]] / Mirror Obligations / [[STR-001]] / Execution Premises EP-001…EP-008 / Inherited Blockers）、requirements.md（12 FR / 6 SC / A-01…A-07 / STR-001…STR-004）、research.md（D-1…D-8 / R-1…R-3）、data-model.md（E-1…E-11 / V-1…V-4 / I-1…I-15）、contracts/ ×4（43 条款：C-101…C-112 / C-201…C-214 / C-301…C-307 / C-401…C-410）、quickstart.md（7 场景）、feature-ref.md（FR 12/12、SC 6/6）

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" 为 NON-NEGOTIABLE：新行为先写测试并红相验证；同时适用 Principle VII 的 template-only features 门——"tests"验证模板内容、规范路径与结构，故测试形态为四个结构契约测试模块，不冒充运行时测试。本特性交付三个模板段、一个技能步骤、契约测试与 fixture，无运行时库。）

**Tests**: 红先证据的唯一落点 `.specify/specs/117-plan-fact-impact/notes/red-first-evidence.md`（每支测试一条：命令、真实输出、退出码）。失败测试名集的捕获与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本文件只给指针，不复制其路径、旗标或比较形式。测试执行唯一入口 `bash scripts/bash/run-tests.sh`；解释器阶梯见 § Environment Prerequisites（2026-11-30）。

**Organization**: 按用户故事组织——US1（事实影响清扫：plan 模板段、seeded fixture 与 tasks 消费面，P1）、US2（预期制品集：plan 声明、tasks 覆盖映射与三 plan / 三 tasks / lifecycle fixture 组，P1）、US3（特性详情计划交付投影，P2）。FR-010 的两项强制步骤由 Polish 阶段的 create-plan 技能行承载（一个步骤同时服务两个 P1 故事，拆分会在同一段落上两次半写）；FR-011/FR-012 的稳定性读数为 Polish 阶段的跨切面行。

## Definition of Done (DoD)

- DoD-1: 全部任务行 `[X]`；若出现 `[~]`，其理由逐条记录在 `.specify/specs/117-plan-fact-impact/verification.md` 的 `deferred_tasks=`。
- DoD-2: 交付面齐备——`templates/plan-template.md` 携带 [[STR-001]] 与 [[STR-002]]，`templates/tasks-template.md` 携带 [[STR-003]]，`templates/feature-details-template.md` 携带 [[STR-004]]，`skills/internal/create-plan/SKILL.md` 携带 Step 4.6 两项强制义务；四个运行时镜像逐字节一致；四个契约测试模块与 `tests/fixtures/plan-fact-impact/` 的 15 个 fixture 文件落盘。
- DoD-3: 43 条契约条款逐条恰认领一次并在其绿点行首次转绿（C-101…C-112 → T013；C-201…C-214 → T018；C-301…C-307 → T022；C-401…C-405 → T026；C-406/C-407 → T027；C-408 → T028；C-409/C-410 → T029）；红/绿两相记录在 `notes/red-first-evidence.md`。
- DoD-4: 稳定性读数可机械核对——`scan-confirmation-gates.py` 的 total、分类分解与 violations 与 T001 捕获的读数相等，且 T001 的捕获 MUST 等于 plan 期读数（读数 owner：`test-evidence/plan-baseline-scanner.txt`；plan EP-003）；比较目标单值 = T001 捕获读数，两读数不一致即阻塞（不得择一）；四个镜像对零新增漂移；既有 plan 阶段 gate 在同一输入上的前后 verdict 相同；SC-005 包含性成立。
- DoD-5: SC-001…SC-006 在 `test-evidence/verification-input.md` 逐条有状态、命令与证据指针；`final` 路径的 SC-001 与 SC-002 为 `pass` 并携带 smoke 记录（`smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=` 存在且非空）。
- DoD-6: [[STR-003]] 段覆盖 plan [[STR-002]] 的 41 个成员（12 standard-spec-stage + 27 feature-delivery + 2 lifecycle-target）；affected pinned 条目为 0（plan [[STR-001]] 的实测读数），未覆盖成员为 0，映射无孤儿行。

**DoD Status**: pending

## Completion Gate

- GATE-1: tasks 文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/117-plan-fact-impact/tasks.md` exit 0（0 error；WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`）。
- GATE-2: 跨产物一致 — check: `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/117-plan-fact-impact --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/pre-analyze-tasks.txt`）。
- GATE-3: FR / SC / 条款覆盖 — check: `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/117-plan-fact-impact` 报 `status: ok`（claimed 43、FR 12/12、无新增未覆盖；SC 覆盖归 `feature-ref.md` 与本文档 § Requirement Coverage Map 的 SC 表，该工具无 SC 通道）；[[STR-003]] 段的 41 成员全覆盖。
- GATE-4: final 路径成功判据 + smoke 记录 — check: 派生的 `verification.md` 中 `**Path**` 为 `final` 的 SC-001 与 SC-002 全部 `pass`，且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates；本行只给检查，不复制阈值）。
- GATE-5: 镜像零新增漂移 — check: `python3 scripts/python/sync-mirrors.py --check` 全部对 ok，且相对 `notes/pre-change-measurements.md` 记录的零漂移基线无新增成员；四个镜像对 `diff -q` 字节一致。
- GATE-6: 门控中性 — check: `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 读回的 total、分类分解与 violations 与 T001 捕获读数相等，且 T001 捕获 MUST 等于 plan 期读数（读数 owner：`test-evidence/plan-baseline-scanner.txt`；plan EP-003）；两读数不一致即阻塞。
- GATE-7: 契约测试绿 + 零新增失败名 — check: 四个新模块经 `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh …` 通过；失败名集与 `/speckit.implement` 的 `**Test runs**` 基线比较，新增为 0。
- GATE-8: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/117-plan-fact-impact/tasks.md` 返回 0。
- GATE-9: SC-005 包含性 — check: 允许差异集 = plan [[STR-002]] 的声明成员（成员集与 T001 冻结的成员清单及其指纹一致，序列化 owner：data-model I-13；扩张须附 data-model E-11 形态的记录 waiver）加本 spec 目录、`.specify/features.md` 与 `.specify/features/117-plan-fact-impact.md`；`git diff --name-status <baseline>..HEAD` 的实际差异路径集是其子集（集合外路径 0）；集合之外、基线树与当前树皆存在的路径逐字节一致；plan 阶段 gate verdict 前后相同（记录在 `test-evidence/stability-containment.txt`）。

## Plan-Derived Coverage

本段是 [[STR-003]] 的本特性实例。来源为 plan 的 [[STR-001]] 与 [[STR-002]] 两处，本文件不新增第三处枚举；映射动作为 `produce` / `update` / `execute re-pin`，每个条目至少一个 owning 任务行，存在未认领条目或未覆盖成员时本文件不得判完成。已由上游阶段交付的成员（plan 阶段文档与本文档自身）以 `produce` 记录其生产已发生，并映射到最终会计行；映射动作闭集不因此放宽。

**Affected pinned tests**: none — plan [[STR-001]] 记录 `affected = 0`（33 条命中跨 28 个文件全部 `coincidental`，逐条理由见 plan 的命中表）。显式零读数，不得读作留空；若实现期发现 affected 条目，plan 的 [[STR-002]] 声明与本表 MUST 在同一变更内更新，并附 data-model E-11 形态的记录 waiver。

| # | Source | Entry (repo-relative) | Category | Action | Owning task(s) | Note |
|---|--------|-----------------------|----------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/117-plan-fact-impact/requirements.md` | standard-spec-stage | produce | T029 | requirements 阶段交付；由 T029 的包含性会计核对 |
| 2 | expected-artifact | `.specify/specs/117-plan-fact-impact/plan.md` | standard-spec-stage | produce | T029 | plan 阶段交付；由 T029 的包含性会计核对；仅当实现期发现 affected pinned test 时同变更内更新声明 |
| 3 | expected-artifact | `.specify/specs/117-plan-fact-impact/research.md` | standard-spec-stage | produce | T029 | plan 阶段交付；包含性会计 |
| 4 | expected-artifact | `.specify/specs/117-plan-fact-impact/data-model.md` | standard-spec-stage | produce | T029 | plan 阶段交付；包含性会计 |
| 5 | expected-artifact | `.specify/specs/117-plan-fact-impact/contracts/fact-impact-sweep.contract.md` | standard-spec-stage | produce | T029 | plan 阶段交付；条款认领见 § Clause Coverage |
| 6 | expected-artifact | `.specify/specs/117-plan-fact-impact/contracts/expected-artifact-set.contract.md` | standard-spec-stage | produce | T029 | 同上 |
| 7 | expected-artifact | `.specify/specs/117-plan-fact-impact/contracts/planned-delivery-projection.contract.md` | standard-spec-stage | produce | T029 | 同上 |
| 8 | expected-artifact | `.specify/specs/117-plan-fact-impact/contracts/plan-stage-workflow.contract.md` | standard-spec-stage | produce | T029 | 同上 |
| 9 | expected-artifact | `.specify/specs/117-plan-fact-impact/quickstart.md` | standard-spec-stage | produce | T029 | plan 阶段交付；场景由 T031 实跑 |
| 10 | expected-artifact | `.specify/specs/117-plan-fact-impact/feature-ref.md` | standard-spec-stage | produce | T029 | plan 阶段交付；包含性会计 |
| 11 | expected-artifact | `.specify/specs/117-plan-fact-impact/tasks.md` | standard-spec-stage | produce | T032 | 由 `/speckit.tasks`（本文档）产出；结构与条款认领由 T032 / GATE-1 认证 |
| 12 | expected-artifact | `.specify/specs/117-plan-fact-impact/verification.md` | standard-spec-stage | produce | T032 | 由实现收尾从 T032 的 verification 输入派生 |
| 13 | expected-artifact | `templates/plan-template.md` | feature-delivery | produce | T011, T015 | 两段：[[STR-001]] 由 T011、[[STR-002]] 由 T015 |
| 14 | expected-artifact | `templates/tasks-template.md` | feature-delivery | produce | T016 | [[STR-003]] |
| 15 | expected-artifact | `templates/feature-details-template.md` | feature-delivery | produce | T020 | [[STR-004]] |
| 16 | expected-artifact | `skills/internal/create-plan/SKILL.md` | feature-delivery | produce | T024 | Step 4.6 两项强制义务 |
| 17 | expected-artifact | `.specify/templates/plan-template.md` | feature-delivery | produce | T012, T017 | 镜像；由 `sync-mirrors.py` 投影，永不手改 |
| 18 | expected-artifact | `.specify/templates/tasks-template.md` | feature-delivery | produce | T017 | 镜像；同上 |
| 19 | expected-artifact | `.specify/templates/feature-details-template.md` | feature-delivery | produce | T021 | 镜像；同上 |
| 20 | expected-artifact | `.specify/skills/internal/create-plan/SKILL.md` | feature-delivery | produce | T025 | 镜像；同上 |
| 21 | expected-artifact | `tests/contract/test_plan_fact_impact_contract.py` | feature-delivery | produce | T010 | 红先编写；绿点 T013 |
| 22 | expected-artifact | `tests/contract/test_expected_artifact_set_contract.py` | feature-delivery | produce | T014 | 红先编写；绿点 T018 |
| 23 | expected-artifact | `tests/contract/test_planned_delivery_projection_contract.py` | feature-delivery | produce | T019 | 红先编写；绿点 T022 |
| 24 | expected-artifact | `tests/contract/test_plan_stage_workflow_contract.py` | feature-delivery | produce | T023 | 红先编写；绿点 T026 |
| 25 | expected-artifact | `tests/fixtures/plan-fact-impact/fixture_support.py` | feature-delivery | produce | T004 | 判定辅助函数 |
| 26 | expected-artifact | `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` | feature-delivery | produce | T005 | 植入 token / 计数 / 措辞 |
| 27 | expected-artifact | `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` | feature-delivery | produce | T005 | 三类事实各至少一条 pinned 断言 |
| 28 | expected-artifact | `tests/fixtures/plan-fact-impact/plans/standard-set.plan.md` | feature-delivery | produce | T006 | 标准集 fixture |
| 29 | expected-artifact | `tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md` | feature-delivery | produce | T006 | 缩减集 fixture（逐项理由） |
| 30 | expected-artifact | `tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md` | feature-delivery | produce | T006 | 反空真腿（判红） |
| 31 | expected-artifact | `tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md` | feature-delivery | produce | T007 | 全覆盖映射 fixture |
| 32 | expected-artifact | `tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md` | feature-delivery | produce | T007 | 未认领成员 fixture（判红） |
| 33 | expected-artifact | `tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md` | feature-delivery | produce | T007 | 缩减集 tasks 侧读数（C-213：省略成员无行） |
| 34 | expected-artifact | `tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md` | feature-delivery | produce | T008 | `affected: n` 投影 |
| 35 | expected-artifact | `tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md` | feature-delivery | produce | T008 | `no hits` 投影 |
| 36 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md` | feature-delivery | produce | T009 | closure-registry 形 fixture |
| 37 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md` | feature-delivery | produce | T009 | 目标作为标准成员 |
| 38 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md` | feature-delivery | produce | T009 | lifecycle tasks 侧注册行（C-214） |
| 39 | expected-artifact | `tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md` | feature-delivery | produce | T009 | 显式 `none` |
| 40 | expected-artifact | `.specify/features.md` | lifecycle-target | update | T033 | 注册表行；注册规则 owner `shared/workflow/feature-integration.md` § Feature Binding Rules |
| 41 | expected-artifact | `.specify/features/117-plan-fact-impact.md` | lifecycle-target | update | T033 | 绑定详情文件；含 [[STR-004]] 投影的自应用 |

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-11-30；affected: 全部测试执行行与契约测试行。
- pytest（经唯一入口）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc **1**；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `4 tests collected in 0.13s`，rc **0** @ 2026-11-30；affected: T010、T013、T014、T018、T019、T022、T023、T026、T030。实现阶段 MUST 按 runner 的解释器阶梯解析出带 pytest 的解释器（本 worktree 已实测 `SPECKIT_PYTHON=/usr/local/bin/python3`）；若仍不可得，测试行保持阻塞并如实上报，MUST NOT 声称绿。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-11-30；affected: 镜像行、稳定性行与证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有入口，无构建、无拉取、无网络、无守护进程 @ 2026-11-30；affected: none。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。本文件的 `[P]` 只出现在写目标互不相交的 fixture / 证据行。
- **[Story]**: 用户故事标签（`[US1]`…`[US3]`），只出现在用户故事阶段的任务行；Setup / Foundational / Polish 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。43 条分区：`contracts/fact-impact-sweep.contract.md` C-101…C-112 → T013；`contracts/expected-artifact-set.contract.md` C-201…C-214 → T018；`contracts/planned-delivery-projection.contract.md` C-301…C-307 → T022；`contracts/plan-stage-workflow.contract.md` C-401…C-405 → T026、C-406/C-407 → T027、C-408 → T028、C-409/C-410 → T029。每条恰一行认领，认领行序与条款序号单调一致；测试编写行不携带 `[green:]`。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `verification.md` 的 `deferred_tasks=`，并在行内留 `<!-- deferred: <reason> -->`）。

## Path Conventions

- **框架源（编辑面）**: `templates/`（plan / tasks / feature-details 模板）、`skills/internal/create-plan/`、`tests/contract/`、`tests/fixtures/plan-fact-impact/`。
- **生成面（MUST NOT 手改）**: `.specify/templates/**`（三个模板镜像）与 `.specify/skills/internal/create-plan/**`，由 `sync-mirrors.py` 投影；本特性无命令副本变更（四个 owner 不在 `templates/commands/`）。
- **生命周期面（只经 Feature Integration 协议）**: `.specify/features.md` 与 `.specify/features/117-plan-fact-impact.md`。
- **只读面**: `.specify/specs/117-plan-fact-impact/{requirements.md,plan.md,research.md,data-model.md,contracts/,quickstart.md,feature-ref.md}`（plan-owned）；`.specify/constitution.md`；`scripts/python/scan-confirmation-gates.py` 及其镜像、runner/watcher 与任务行格式规则（FR-011）。
- **证据落点（本特性）**: `.specify/specs/117-plan-fact-impact/notes/` 下的 `pre-change-measurements.md`、`red-first-evidence.md`、`quickstart-run.md`；spec 根的 `coverage-baseline.txt`；`test-evidence/` 下的 `us1-green.txt`、`us2-green.txt`、`us3-green.txt`、`us-workflow-green.txt`、`stability-boundaries.txt`、`stability-containment.txt`、`sc002-rehearsal.txt`、`verification-input.md`、`tasks-validator.txt`、`pre-analyze-tasks.txt`。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T004, T010, T011, T024 | FR-005 | T004, T006, T014, T015 | FR-009 | T008, T019, T020, T031, T033 |
| FR-002 | T005, T010, T011, T030, T031 | FR-006 | T014, T015 | FR-010 | T002, T023, T024, T026 |
| FR-003 | T005, T010, T011, T030 | FR-007 | T006, T009, T014, T015 | FR-011 | T001, T002, T003, T012, T017, T021, T023, T025, T027, T028, T029, T031, T032 |
| FR-004 | T002, T007, T014, T016, T018, T030 | FR-008 | T004, T007, T014, T016, T018 | FR-012 | T001, T011, T015, T016, T020, T024, T027 |

全部 33 个任务行至少出现在一个 FR 或 SC 行内；T002/T003/T004/T031/T033 是本表此前整体缺席的行，T001/T007/T023/T024/T032 是此前只覆盖部分面的行，本次修复逐行补齐。

| SC | Rows |
|----|------|
| SC-001 | T004, T005, T010, T013, T030, T032 |
| SC-002 | T007, T018, T030, T032 |
| SC-003 | T010, T013, T014, T018, T019, T022, T023, T026, T032 |
| SC-004 | T004, T006, T009, T014, T018, T032 |
| SC-005 | T001, T003, T012, T017, T021, T025, T028, T029, T032, T033 |
| SC-006 | T004, T008, T019, T022, T032 |

## Clause Coverage & Green Partition

43 条机器可判定条款（契约形态 `md-bold-closed`，`clause_extract.py` 实测可解析）逐条恰认领一次。测试编写行不携带 `[green:]`；认领落在各阶段末尾的验证行，验证行以 "run … against <path>" 形式把测试文件作为只读目标引用。

| Contract | Clauses | Count | Green tasks |
|----------|---------|-------|-------------|
| `contracts/fact-impact-sweep.contract.md` | C-101…C-112 | 12 | T013 |
| `contracts/expected-artifact-set.contract.md` | C-201…C-214 | 14 | T018 |
| `contracts/planned-delivery-projection.contract.md` | C-301…C-307 | 7 | T022 |
| `contracts/plan-stage-workflow.contract.md` | C-401…C-405 | 5 | T026 |
| `contracts/plan-stage-workflow.contract.md` | C-406, C-407 | 2 | T027 |
| `contracts/plan-stage-workflow.contract.md` | C-408 | 1 | T028 |
| `contracts/plan-stage-workflow.contract.md` | C-409, C-410 | 2 | T029 |

## Measured Premises (re-measured at generation time 2026-11-30, HEAD f2f8504c4; the EAS member count and the fixture count re-measured 2026-11-30 after the analyze repair, HEAD cc6d5448f)

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC / STR） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' .specify/specs/117-plan-fact-impact/requirements.md`；同法 `SC-`；`grep -cE '^\| \`STR-[0-9]{3}\` \|' …/requirements.md` | **12 / 6 / 4** |
| 契约条款数（逐文件） | `for f in .specify/specs/117-plan-fact-impact/contracts/*.contract.md; do grep -cE '^\*\*C-[0-9]{3}\*\*' "$f"; done` | expected-artifact-set **14** / fact-impact-sweep **12** / planned-delivery-projection **7** / plan-stage-workflow **10**；合计 **43**。**陷阱形**：`grep -rhoE 'C-[0-9]{3}' …/contracts/ \| sort -u \| wc -l` 会把正文与可追溯性表的引用一并算入（实测 **47** 个 distinct id、**82** 次出现）；计量单位是行首 `**C-NNN**` 条款定义行 |
| 预期制品集成员数 | `awk '/^### Expected Artifact Set/{f=1;next} f&&/^### /{exit} f&&/^\| \`[^\`]+\` \|/' .specify/specs/117-plan-fact-impact/plan.md \| wc -l` | **41**（12 modify + 29 create）。**陷阱形**：不设 `### Mirror Obligations` 终止条件、直接对 plan.md 的表格行计数得 **45**（多算了 4 行 Mirror Obligations） |
| 交付面缺席 | `ls tests/contract/test_plan_fact_impact_contract.py tests/contract/test_expected_artifact_set_contract.py tests/contract/test_planned_delivery_projection_contract.py tests/contract/test_plan_stage_workflow_contract.py tests/fixtures/plan-fact-impact .specify/specs/117-plan-fact-impact/notes .specify/specs/117-plan-fact-impact/coverage-baseline.txt` | 全部 `No such file or directory`（本特性首建） |
| 四个新段字面量在测试树的读数 | `for p in 'Fact Impact Sweep' 'Expected Artifact Set' 'Plan-Derived Coverage' 'Planned Delivery'; do grep -rn "$p" tests/ --include=*.py --include=*.md --include=*.sh; echo "$p rc=$?"; done` | 四条均无输出、`rc=**1**`（显式零命中） |
| 门控扫描基线 | `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` | `blocking confirmation gates: 30`（destructive 22 / governance_kept 7 / reversible 1）；`violations ...: 0` |
| 镜像基线 | `python3 scripts/python/sync-mirrors.py --check` | rc **0**；`templates/` **23** 文件、`skills/external/` **440**、`skills/internal/` **140**、`agents/` **20**、`scripts/` **137**、`shared/` **134**，全部 byte-identical（零漂移） |
| 四处 owner 的插入点 | `grep -nE '^## \|^### ' templates/plan-template.md templates/feature-details-template.md templates/tasks-template.md`；`grep -nE '^### Step\|^## ' .specify/skills/internal/create-plan/SKILL.md` | plan 模板：`## Project Structure` 行 84 → `## Execution Premises` 行 174（新 H2 插在其间）；tasks 模板：`## Completion Gate` 行 60 → `## Environment Prerequisites` 行 85；feature-details：`## Key Changes` 行 23 → `## Implementation Notes` 行 33；create-plan：`### Step 4.5` 行 132 → `### Step 5` 行 140 |
| plan 阶段 gate 的改前 verdict | `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/117-plan-fact-impact --stage plan --repo .` | `decision=pass errors=0 advisories=32` @ 2026-11-30（同一输入的前后两读基线；改前读数亦存 `test-evidence/plan-pre-analyze.txt`） |
| 既有证据文件 | `ls .specify/specs/117-plan-fact-impact/test-evidence/ \| wc -l` | **16** 个文件（含 `plan-baseline-scanner.txt`、`plan-baseline-mirrors.txt`、`plan-sweep-zero-hit-readings.txt`、`plan-baseline-failed-names.txt`） |

## Feature Integration Review

- **Review performed at generation (2026-11-30)**: `.specify/features.md` 行 117 已为 `Planned`；本阶段维持 `Planned`，不推进生命周期（`/speckit.tasks` 的转移为 maintain）。任务拆解未引入新 Feature、未使既有 Feature 失效或合并，`Total Features`（111）不变。
- **Notes written synchronously**: 索引行 117 的 `Last Updated` 单元格与绑定详情文件的 `## Latest Review` 各追加本次 tasks 阶段记录（本生成趟落盘）；`Implemented` 与状态翻转归 `/speckit.implement`（T033 在执行侧承接）。
- **New terms**: 四个段名作为跨制品字符串登记在 requirements § Shared Strings（A-07），不另立术语表条目；本次未新增 D-/OI-/REC- 标识，`register.md` 无需新行。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立证据落点并冻结实现前的全部可执行读数。

- [ ] T001 Create the runtime-evidence directory `.specify/specs/117-plan-fact-impact/notes/` and write `notes/pre-change-measurements.md` — before any edit, capture with command + real output + ISO date per row: the baseline SHA (`git rev-parse HEAD`), the `scan-confirmation-gates.py --summary` reading (total, category breakdown and violations count; the plan-time reading stays in `test-evidence/plan-baseline-scanner.txt`, plan EP-003), zero mirror drift, the four zero-hit literal readings, the 43 clause markers, the plan [[STR-002]] member count and its membership fingerprint (data-model I-13 serialization: sha256 over the UTF-8 bytes of the sorted member paths, one repo-relative path per LF-terminated line; the digest is recorded beside the sorted member list — the frozen set the containment check compares against), the absent-deliverables set, and the pre-change plan-gate verdict `decision=pass` from `test-evidence/plan-pre-analyze.txt` (the same-input "before" reading for C-405/SC-005); environment verdicts stay in § Environment Prerequisites by pointer (FR-011, FR-012, SC-005).

- [ ] T002 [P] [blockedBy: T001] Author the red-first evidence skeleton `notes/red-first-evidence.md` with one slot per planned red-first leg — sweep contract C-101…C-112, expected-set contract C-201…C-214, projection contract C-301…C-307, workflow contract C-401…C-405 — each slot recording command, real output and exit status; the failing-test baseline name list and its capture/comparison form are owned by `/speckit.implement` `**Test runs**` (pointer only) (FR-004, FR-010, FR-011).

- [ ] T003 [P] Freeze the clause coverage baseline with `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/117-plan-fact-impact --freeze > .specify/specs/117-plan-fact-impact/coverage-baseline.txt`; record the command and capture date in the file header; re-capture at the implement pre-flight and classify every difference against this frozen reading, never fabricate an empty baseline (FR-011, SC-005).

**Checkpoint**: 证据目录与 skeleton 就绪；全部改前读数已冻结。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: fixture 树与判定辅助函数是四个契约测试模块的共同前置。

**CRITICAL**: 本阶段完成前，任何用户故事测试不得运行。

- [ ] T004 Create `tests/fixtures/plan-fact-impact/fixture_support.py` — stdlib-only judgment helpers shared by the four contract modules: section presence/uniqueness, member-row parsing (path / category / action), reduced-set reason completeness, lifecycle reading (`present` / `none`), tasks coverage completeness (unclaimed → red), projection zero-copy scan, and sweep-record shape checks; `from __future__ import annotations`, zero third-party imports (FR-001…FR-009; data-model E-5…E-9).

- [ ] T005 [P] Create the seeded fixture `tests/fixtures/plan-fact-impact/seeded/tracked/feature.py` and `tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py` — one planted token, one planted count and one planted wording, each pinned by at least one assertion in the fixture test; the fixture test is small and passes in the main suite (FR-002, FR-003; SC-001).

- [ ] T006 [P] Create the plan-shape fixtures `tests/fixtures/plan-fact-impact/plans/standard-set.plan.md`, `tests/fixtures/plan-fact-impact/plans/reduced-set.plan.md` and `tests/fixtures/plan-fact-impact/plans/missing-declaration.plan.md` — standard form, reduced form with one reason per omitted member, and a plan with no [[STR-002]] section (the anti-vacuity leg) (FR-005, FR-007; SC-004).

- [ ] T007 [P] Create the tasks-shape fixtures `tests/fixtures/plan-fact-impact/tasks/standard-set.tasks.md`, `tests/fixtures/plan-fact-impact/tasks/unclaimed-member.tasks.md` and `tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md` — a full coverage map (every affected entry and every declared member claimed), one deliberately unclaimed member whose completeness judgment must go red, and the tasks side of `plans/reduced-set.plan.md` that carries no row for the omitted member (FR-004, FR-008; SC-004; C-213).

- [ ] T008 [P] Create the feature-detail fixtures `tests/fixtures/plan-fact-impact/feature-details/with-hits.feature-detail.md` and `tests/fixtures/plan-fact-impact/feature-details/no-hits.feature-detail.md` — the two pointer lines with `affected: <n>` and with `no hits`; neither carries member names, assertion text or counts inside [[STR-004]] (FR-009; SC-006).

- [ ] T009 [P] Create the lifecycle fixtures `tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md`, `tests/fixtures/plan-fact-impact/lifecycle/plan-with-target.md`, `tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md` and `tests/fixtures/plan-fact-impact/lifecycle/plan-no-target.md` — a closure-registry-shaped declaration (one row per file with its registration rule), a plan naming it as a standard member, its tasks side carrying the target's registration row, and a plan with the explicit `none` reading (FR-007; SC-004; C-214).

**Checkpoint**: fixture 树与判定辅助函数存在；三 plan / 三 tasks / 两投影 / lifecycle 两读数（含 tasks 注册行 fixture）可被判定辅助函数逐一判读。

---

## Phase 3: User Story 1 — 事实影响清扫 (Priority: P1) 🎯 MVP

**Goal**: plan 阶段一次点名所有被改动且被测试钉住的事实，逐条给出 pattern、已执行命令、完整命中与 `affected`/`coincidental` 分类，affected 条目附当前 pinned 文本与预期 re-pin 行。

**Independent Test**: 在 seeded fixture 上生成 plan 清扫段；核对清扫枚举 fixture 植入的全部命中（漏报 0）、每个 affected 条目附当前断言与预期 re-pin 行、记录命令复跑得到同一命中集。

### Tests for User Story 1 (MANDATORY)

- [ ] T010 [US1] [blockedBy: T004,T005] Author the red-first contract test `tests/contract/test_plan_fact_impact_contract.py` — template legs: exactly one [[STR-001]] section, mandatory wording, the three mandatory fact classes, per-fact pattern/scope/executed command/complete hits, explicit zero-hit reading, `affected`/`coincidental` classification fields, source/mirror double-pin clause, record-shape pointer to the contract and data-model E-1…E-4, scope-vs-coverage agreement (each recorded scope carries the command's filter; a scope wider than the command is red; one fixture leg recomputes the seeded sweep without the extension filter to confirm the recorded scope covers it), placement after `## Project Structure` with the Decision Tensions adjacency preserved; seeded-fixture legs: the fixture plan's sweep enumerates every planted hit (misses 0), every affected entry carries current + expected re-pin, and re-running each recorded command yields the same hit set; run it through the single entry (see § Environment Prerequisites; 2026-11-30) and record the failing red phase in `notes/red-first-evidence.md` (FR-001…FR-003; SC-001).

### Implementation for User Story 1

- [ ] T011 [US1] [blockedBy: T010] Author the [[STR-001]] section in `templates/plan-template.md` immediately after `## Project Structure` — mandatory; one entry per changed fact class (token, count, wording at minimum) with quoted pattern and test-tree scope; executed command with complete hits; explicit zero-hit reading; per-hit classification with named reasons; affected entries with repo-relative path (node id when selectable), current pinned text and expected re-pin line; source/mirror double-pin clause; pointer to the record-shape contract and data-model; project-neutral wording with zero new blocking-pattern hits (FR-001…FR-003; C-101…C-110).

- [ ] T012 [US1] [blockedBy: T011] Sync and verify the US1 mirror row: `python3 scripts/python/sync-mirrors.py --write --only templates` then `--check`; `diff -q templates/plan-template.md .specify/templates/plan-template.md` byte-identical with no NEW drift against the T001 baseline (covers Mirror Obligations row 1) (FR-011).

- [ ] T013 [US1] [blockedBy: T010,T011,T012] Run the US1 verification through the single entry (see § Environment Prerequisites; 2026-11-30): `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py -q`; record the green phase with real output and exit status in `notes/red-first-evidence.md` and `test-evidence/us1-green.txt`; [green: contracts/fact-impact-sweep.contract.md#C-101] [green: contracts/fact-impact-sweep.contract.md#C-102] [green: contracts/fact-impact-sweep.contract.md#C-103] [green: contracts/fact-impact-sweep.contract.md#C-104] [green: contracts/fact-impact-sweep.contract.md#C-105] [green: contracts/fact-impact-sweep.contract.md#C-106] [green: contracts/fact-impact-sweep.contract.md#C-107] [green: contracts/fact-impact-sweep.contract.md#C-108] [green: contracts/fact-impact-sweep.contract.md#C-109] [green: contracts/fact-impact-sweep.contract.md#C-110] [green: contracts/fact-impact-sweep.contract.md#C-111] [green: contracts/fact-impact-sweep.contract.md#C-112]

**Checkpoint**: 清扫段在 plan 模板并镜像一致；seeded fixture 的清扫判定全绿（命中完整、re-pin 对在场、命令可复跑）。

---

## Phase 4: User Story 2 — 预期制品集 (Priority: P1) 🎯 MVP

**Goal**: plan 在检查点前定稿完整预期制品集（标准成员、特性交付、扫中 pinned 测试、仓库标准生命周期目标；或带理由的缩减集），tasks 把每个成员与每个 affected 条目映射到 owning 任务行。

**Independent Test**: 三个 plan fixture（标准集 / 缩减集 / 缺声明）与三 tasks fixture（全覆盖 / 未认领 / 缩减集无行）被判定辅助函数分别接受与判红；closure-registry 与无声明 fixture 的 lifecycle 读数正确（含 tasks 注册行）；plan 模板的 EAS 声明位于 § Project Structure 内且 H2 序列不变。

### Tests for User Story 2 (MANDATORY)

- [ ] T014 [US2] [blockedBy: T004,T006,T007,T009] Author the red-first contract test `tests/contract/test_expected_artifact_set_contract.py` — plan legs: exactly one [[STR-002]] inside `## Project Structure`, unchanged H2 sequence, member fields and whole-file paths, reduced-set reasons, lifecycle naming or explicit `none`, pointer-only relation to `shared/workflow/acceptance-hardening.md` § Review Composition (no second derivation); tasks legs: exactly one [[STR-003]], two-source mapping, action vocabulary, per-row fields, unclaimed blocks completion, no orphan sources; fixture legs: standard and reduced accepted (`tasks/reduced-set.tasks.md` carries no row for the omitted member), missing-declaration red (anti-vacuity), closure-registry and no-target readings, `lifecycle/tasks-with-registration.tasks.md` carrying the registration row; run it through the single entry (see § Environment Prerequisites; 2026-11-30) and record the failing red phase (FR-004…FR-008; SC-004).

### Implementation for User Story 2

- [ ] T015 [US2] [blockedBy: T014] Author [[STR-002]] inside `## Project Structure` of `templates/plan-template.md` — declaration form `standard`/`reduced`; one row per member with whole-file repo-relative path, category from the closed set and create/modify action; checkpoint-finalization mandate; sweep-hit pinned test files included; lifecycle target named with its registration-rule owner and the explicit `none` branch; pointer-only relation to the review derivation owner; the only new H2 in this file stays [[STR-001]] (FR-005, FR-006, FR-007; C-201…C-208).

- [ ] T016 [US2] [blockedBy: T014] Author [[STR-003]] in `templates/tasks-template.md` directly after `## Completion Gate` — the two-source map (affected pinned test / expected artifact member), the mapping actions produce / update / execute re-pin, per-row source/entry/owning-task fields, the unclaimed-entries-block-completion rule, and no sources beyond the plan's two sections (FR-004, FR-008; C-209…C-212).

- [ ] T017 [US2] [blockedBy: T015,T016] Sync and verify the US2 mirror rows: `python3 scripts/python/sync-mirrors.py --write --only templates`; `diff -q` on `templates/plan-template.md` ↔ `.specify/templates/plan-template.md` and `templates/tasks-template.md` ↔ `.specify/templates/tasks-template.md` byte-identical; no NEW drift against the T001 baseline (covers Mirror Obligations rows 1–2) (FR-011).

- [ ] T018 [US2] [blockedBy: T014,T017] Run the US2 verification through the single entry (see § Environment Prerequisites; 2026-11-30): run `tests/contract/test_expected_artifact_set_contract.py`; record the green phase, the three plan-fixture judgments, the three tasks-fixture readings and the two lifecycle readings (including the lifecycle tasks registration row) in `notes/red-first-evidence.md` and `test-evidence/us2-green.txt`; [green: contracts/expected-artifact-set.contract.md#C-201] [green: contracts/expected-artifact-set.contract.md#C-202] [green: contracts/expected-artifact-set.contract.md#C-203] [green: contracts/expected-artifact-set.contract.md#C-204] [green: contracts/expected-artifact-set.contract.md#C-205] [green: contracts/expected-artifact-set.contract.md#C-206] [green: contracts/expected-artifact-set.contract.md#C-207] [green: contracts/expected-artifact-set.contract.md#C-208] [green: contracts/expected-artifact-set.contract.md#C-209] [green: contracts/expected-artifact-set.contract.md#C-210] [green: contracts/expected-artifact-set.contract.md#C-211] [green: contracts/expected-artifact-set.contract.md#C-212] [green: contracts/expected-artifact-set.contract.md#C-213] [green: contracts/expected-artifact-set.contract.md#C-214]

**Checkpoint**: plan 声明与 tasks 覆盖段在模板并镜像一致；四个 fixture 判定腿（标准 / 缩减 / 缺声明 / 未认领）与两个 lifecycle 读数全绿。

---

## Phase 5: User Story 3 — 计划交付投影 (Priority: P2)

**Goal**: 特性详情在 plan 之后携带两行指针投影（预期制品集 + 清扫结果），不复制成员清单、命中清单、断言文本或计数。

**Independent Test**: 由更新模板实例化的两个 fixture 特性详情：投影段存在、两行指针指向 plan；段内零复制；零命中 fixture 明写 `no hits`。

### Tests for User Story 3 (MANDATORY)

- [ ] T019 [US3] [blockedBy: T004,T008] Author the red-first contract test `tests/contract/test_planned_delivery_projection_contract.py` — exactly one mandatory [[STR-004]]; two pointer lines (expected set with declaration form; sweep result with `affected: <n>` or `no hits`); zero-copy grep over the section; pointer resolvability; the existing sections and the canonical state machine untouched; fixture legs with-hits / no-hits; run it through the single entry (see § Environment Prerequisites; 2026-11-30) and record the failing red phase (FR-009; SC-006).

### Implementation for User Story 3

- [ ] T020 [US3] [blockedBy: T019] Author [[STR-004]] in `templates/feature-details-template.md` immediately after `## Key Changes` — mandatory, exactly two pointer lines (expected artifact set: repo-relative plan path + section name + `standard`/`reduced`; sweep: repo-relative plan path + section name + `affected: <n>` or `no hits`); no member list, hit list, assertion text or counts; existing sections and the state-machine table unchanged (FR-009; C-301…C-305, C-307).

- [ ] T021 [US3] [blockedBy: T020] Sync and verify the US3 mirror row: `python3 scripts/python/sync-mirrors.py --write --only templates`; `diff -q templates/feature-details-template.md .specify/templates/feature-details-template.md` byte-identical; no NEW drift against the T001 baseline (covers Mirror Obligations row 3) (FR-011).

- [ ] T022 [US3] [blockedBy: T019,T021] Run the US3 verification through the single entry (see § Environment Prerequisites; 2026-11-30): run `tests/contract/test_planned_delivery_projection_contract.py`; record the green phase and the zero-copy grep output over both fixture sections in `notes/red-first-evidence.md` and `test-evidence/us3-green.txt`; [green: contracts/planned-delivery-projection.contract.md#C-301] [green: contracts/planned-delivery-projection.contract.md#C-302] [green: contracts/planned-delivery-projection.contract.md#C-303] [green: contracts/planned-delivery-projection.contract.md#C-304] [green: contracts/planned-delivery-projection.contract.md#C-305] [green: contracts/planned-delivery-projection.contract.md#C-306] [green: contracts/planned-delivery-projection.contract.md#C-307]

**Checkpoint**: 投影段在 feature-details 模板并镜像一致；两 fixture 产出两行指针且零复制；零命中显式 `no hits`。

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: create-plan 技能的两项强制步骤（FR-010）、稳定性边界读数（FR-011/FR-012）、SC-002 排练、quickstart 实录与验收输入收口。

- [ ] T023 Author the red-first contract test `tests/contract/test_plan_stage_workflow_contract.py` — the skill carries both obligations as one mandatory workflow step before the integrity gate; sweep executed before finalization with command, complete hits and classification; expected set finalized at the checkpoint with enumeration or reduced reasons; the completion report gives both readings; no new command/entry/orchestration surface; the existing plan-gate criteria and verdict text unchanged; run it through the single entry (see § Environment Prerequisites; 2026-11-30) and record the failing red phase (FR-010, FR-011; C-401…C-405).

- [ ] T024 [blockedBy: T023] Author `### Step 4.6` in `skills/internal/create-plan/SKILL.md` between Step 4.5 and Step 5 — (a) the fact-impact sweep executed before plan finalization with executed command, complete hits and classification; (b) the expected-artifact-set finalization at the plan checkpoint with standard/reduced form, sweep-hit pinned tests and the lifecycle target (registration rule or explicit `none`); plus the two completion-report readings; additive text only — Step 5's gate criteria, verdict and the Constitution Check wording stay byte-unchanged (FR-010, FR-011; C-401…C-405).

- [ ] T025 [blockedBy: T024] Sync and verify the skill mirror row: `python3 scripts/python/sync-mirrors.py --write --only skills`; `diff -q skills/internal/create-plan/SKILL.md .specify/skills/internal/create-plan/SKILL.md` byte-identical; no NEW drift against the T001 baseline (covers Mirror Obligations row 4) (FR-011).

- [ ] T026 [blockedBy: T001,T023,T024,T025] Run the workflow verification through the single entry (see § Environment Prerequisites; 2026-11-30): run `tests/contract/test_plan_stage_workflow_contract.py`; record the green phase and the two completion readings in `notes/red-first-evidence.md` and `test-evidence/us-workflow-green.txt`; re-run `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/117-plan-fact-impact --stage plan --repo .` on the same input and record the post-change verdict beside the T001 pre-change verdict — the decision must be identical; [green: contracts/plan-stage-workflow.contract.md#C-401] [green: contracts/plan-stage-workflow.contract.md#C-402] [green: contracts/plan-stage-workflow.contract.md#C-403] [green: contracts/plan-stage-workflow.contract.md#C-404] [green: contracts/plan-stage-workflow.contract.md#C-405]

- [ ] T027 [blockedBy: T026] Stability read A — verify the confirmation-gate scanner's patterns, exemptions and scan surface are untouched (`git diff --quiet <baseline>..HEAD -- scripts/python/scan-confirmation-gates.py .specify/scripts/python/scan-confirmation-gates.py`, both paths existence-checked at authoring) and the live total and violation count still match the T001-captured reading, which MUST equal the plan-time record (EP-003 / `test-evidence/plan-baseline-scanner.txt`; a difference between the two readings is blocking); verify no runner/watcher semantics or task-row format rule changed (`git diff --name-status <baseline>..HEAD` must name none of them); record the diff statements and the `--summary` output in `test-evidence/stability-boundaries.txt`; [green: contracts/plan-stage-workflow.contract.md#C-406] [green: contracts/plan-stage-workflow.contract.md#C-407]

- [ ] T028 [blockedBy: T012,T017,T021,T025] Stability read B — run `python3 scripts/python/sync-mirrors.py --check`; every pair ok and zero drift against the T001 baseline (no NEW drift), with `diff -q` on the four touched pairs enumerated; record in `test-evidence/stability-boundaries.txt`; [green: contracts/plan-stage-workflow.contract.md#C-408]

- [ ] T029 [blockedBy: T026,T027,T028] Stability read C (SC-005 containment) — compute `git diff --name-status <baseline>..HEAD` against the T001 baseline SHA; verify the actual diff path set is a subset of the allowed set = the plan [[STR-002]] members frozen at T001 (membership fingerprint and sorted member list recorded by T001 per data-model I-13; any expansion carries a data-model E-11 recorded waiver) plus this spec directory, `.specify/features.md` and `.specify/features/117-plan-fact-impact.md`; verify every path present in both trees outside the set is byte-identical (`git diff --quiet <baseline>..HEAD -- <path>`); verify no deletion or rewrite of plan-gate criteria, scanner patterns or task-row format rules inside the set; record the diff, the set comparison and the segment-level diffs in `test-evidence/stability-containment.txt`; [green: contracts/plan-stage-workflow.contract.md#C-409] [green: contracts/plan-stage-workflow.contract.md#C-410]

- [ ] T030 [blockedBy: T018] SC-002 rehearsal — copy the seeded fixture plus the fixture plan and tasks into a temp workdir; apply the declared re-pin lines to the copy only; run the fixture test through the single entry (see § Environment Prerequisites; 2026-11-30) and record the name-level result; assert zero task rows added for already-declared members and zero unplanned re-pins (the fixture plan's declared re-pin set equals the rehearsal's applied set); record command/output/teardown in `test-evidence/sc002-rehearsal.txt` (SC-002; FR-002, FR-004).

- [ ] T031 [blockedBy: T029,T030] Quickstart run — execute Scenarios 1–6 of `.specify/specs/117-plan-fact-impact/quickstart.md` against the landed artifacts and record command, output, exit status and teardown per scenario in `notes/quickstart-run.md`; re-check Scenario 0's two readings (scanner total and violations equal both the T001 capture and the plan-time record — EP-003 / `test-evidence/plan-baseline-scanner.txt`; a difference is blocking; zero mirror drift) and confirm the rehearsal touched only the temp workdir (`git status --porcelain` scoped to `tests/fixtures/plan-fact-impact/` is empty) (FR-002, FR-009, FR-011).

- [ ] T032 [blockedBy: T013,T018,T022,T026,T027,T028,T029,T030] Assemble the verification input — run `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/117-plan-fact-impact` and record `status: ok` (43/43 claimed, FR 12/12, no new uncovered; SC coverage is read from `feature-ref.md` and this file's Requirement Coverage Map — the tool has no SC lane); write `test-evidence/verification-input.md` with SC-001…SC-006 status/command/evidence pointers (SC-001 and SC-002, the `final`-path criteria, carry `pass` plus `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`), and `deferred_tasks=` empty or per-row reasons; `verification.md` itself is derived by `/speckit.implement` and MUST NOT be written here (SC-001…SC-006).

- [ ] T033 [blockedBy: T032] Feature Integration close-out — at the implement close update `.specify/features.md` row 117 (status per the state machine; `Last Updated` cell records the implement outcome) and `.specify/features/117-plan-fact-impact.md` (Latest Review entry, Status Tracking, and this feature's own [[STR-004]] two-line projection); re-validate the Feature list (no new, merged or deprecated Feature discovered at tasks generation) (FR-009; SC-005).

**Checkpoint**: create-plan 两项强制步骤落盘并镜像；稳定性三项读数齐备；SC-002 排练与 quickstart 实录落盘；验证输入可直接派生 `verification.md`。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始。
- **Foundational (Phase 2)**: 依赖 Setup — 阻塞全部用户故事的测试运行。
- **User Stories (Phase 3–5)**: 依赖 Foundational；两个 P1 故事共同构成 MVP，按 US1 → US2 → US3 顺序推进（plan 模板两个段落与 tasks 覆盖段均写同一文件族，串行避免同文件冲突）。
- **Polish (Phase 6)**: 依赖全部用户故事完成；能力步骤（T023–T026）先于稳定性读数（T027–T029），再收口排练、quickstart 与验收输入。

### User Story Dependencies

- **US1（P1）**: Foundational 之后即可开始；产出清扫段、seeded 判定腿与 US1 镜像。
- **US2（P1）**: Foundational 之后即可开始；在本计划中排在 US1 之后（同一 plan 模板文件的加法顺序），但判定腿互不依赖——US2 的 fixture 判定不读取 US1 的段。
- **US3（P2）**: 依赖 Foundational 的 `fixture_support.py` 与两 fixture；与 US1/US2 的模板段落无写入交集。

### Within Each User Story

- 测试先写并转红；实现随后使其转绿；验证行记录绿点并认领条款。
- 编辑源文件后必须经 `sync-mirrors.py` 投影镜像，镜像永不手改。
- 每个故事末尾的验证行是 `[green:]` 认领点；测试编写行不认领。

### Parallel Opportunities

- Setup 的 T002 与 T003 写目标不同（red-first skeleton vs coverage baseline），可并行（T002 共享 T001 建立的目录）。
- Foundational 的 T005–T009 写目标为互不相交的 fixture 文件族，可并行（共享 T004 的判定辅助函数在运行期，不在编写期）。
- 其余行共享 plan 模板、tasks 模板、技能、镜像 fan-out 或证据 sink，按行序串行执行。

---

## Parallel Example: Foundational

```bash
# Launch the five fixture families together (distinct write targets):
Task: "Create seeded fixture in tests/fixtures/plan-fact-impact/seeded/tracked/"
Task: "Create plan-shape fixtures in tests/fixtures/plan-fact-impact/plans/"
Task: "Create tasks-shape fixtures in tests/fixtures/plan-fact-impact/tasks/"
Task: "Create feature-detail fixtures in tests/fixtures/plan-fact-impact/feature-details/"
Task: "Create lifecycle fixtures in tests/fixtures/plan-fact-impact/lifecycle/"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2（两个 P1 故事共同构成一次可用增量——plan 只声明事实而不声明制品、或只声明制品而不清理既有事实，都不能消除本特性要治的「review 与 implement 各自重新发现一次」；单独任一个的检查点都不是独立有价值的机制）。US3 是 P2 投影。

1. 完成 Phase 1 + Phase 2（证据落点与 fixture 地基）。
2. 完成 US1 + US2 并各自通过检查点。
3. **STOP and VALIDATE**: 用 seeded fixture 与三 plan / 三 tasks fixture 分别验证两个 P1 故事的独立测试标准。
4. 交付 US3。
5. Polish 收口技能步骤、稳定性读数、SC-002 排练、quickstart 与验收输入。

### Incremental Delivery

1. Setup + Foundational → 证据与 fixture 就绪。
2. US1 → 清扫段 + seeded 判定腿。
3. US2 → 预期制品集声明 + tasks 覆盖段 + fixture 判定腿。
4. US3 → 特性详情投影。
5. Polish → create-plan 技能步骤、稳定性边界、SC-002 排练、quickstart 实录、验收输入。

### Parallel Team Strategy

单执行体（本线 single-unit）。若后续拆并行：仅 Setup / Foundational 的 `[P]` 行可分组；四处 owner、镜像 fan-out 与共享证据 sink 永不由两个执行体同时写。

---

## Notes

- **`[green:]` 分区**：43 条全部由验证行认领（T013 12 条、T018 14 条、T022 7 条、T026 5 条、T027 2 条、T028 1 条、T029 2 条）；测试编写行不带 `[green:]`；`validate-tasks.py` 的 green 检查应零 ERROR，出现的 WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`。
- **测量陷阱**：条款计数单位是行首 `**C-NNN**` 定义行（对 `contracts/` 全量 `grep -o` 得 47 个 distinct id / 82 次出现，不是 43）；预期制品集成员数须以 `### Mirror Obligations` 为界（不设界直接数 plan.md 表格行得 42）。
- **稳定边界**：零脚本改动、零新门禁、零新存储；扫描器模式与豁免集不动、total 与 T001 基线相等；四处 owner 的新增文本须零新增阻塞命中，且保持项目中立（EP-005）；既有 pinned 字面量（EP-006）与任务行格式规则逐字节保留。
- **失败名基线**：改前定向子集 6 条失败名（3 条 27 vs 30 的陈旧 total 钉、2 条 decision-tension 术语钉、1 条 flat-discovery 名单钉）记录在 `test-evidence/plan-baseline-failed-names.txt`；全量 223 条（环境敏感）在 `test-evidence/plan-full-failed-names.txt`。实现阶段的比较按 `/speckit.implement` 的 `**Test runs**` owner 以名称级 diff 进行；出现 NEW 名即回归。
- **`[P]` 与写目标**：`[P]` 只用于写目标逐行不同的 fixture / 证据行；四处 owner、镜像 fan-out、共享测试文件与共享证据 sink 一律按行序串行。
- **计划外前提**：本轮未发现。plan 的 [[STR-001]] 与 [[STR-002]] 已由 plan 阶段自愿落地；本文件仅消费其读数。
- **PLAN-EDIT**: 无。本文件未改动任何 plan-owned 路径。