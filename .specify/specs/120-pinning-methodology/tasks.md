# Tasks: Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）

**Requirement ID**: 120
**Requirement Key**: `120-pinning-methodology`
**Related Feature**: 120 Pinning Methodology（钉住方法论） — `.specify/features.md` 行 120；本阶段维持 `Planned`，不推进生命周期（`Implemented` 属 `/speckit.implement`）
**Input**: Design documents from `.specify/specs/120-pinning-methodology/`
**Prerequisites**: plan.md（Technical Context / Project Structure / Mirror Obligations / EP-001…EP-010 / T-001–T-002 / Inherited Blockers）、requirements.md（21 FR / 8 SC / STR-001…STR-004 / A-01…A-10 / 2 组 clarify 裁决）、research.md（R-01…R-11 / M-01…M-09 / F-01…F-09）、data-model.md（E-1…E-8 / I-01…I-16 / V-01…V-20）、contracts/ ×6（owner-page C-01…C-11、layer-model C-12…C-17、guidance-patterns C-18…C-22、boundaries C-23…C-28、distribution C-29…C-36、guards C-37…C-44，共 44 条款）、quickstart.md（8 scenarios）、feature-ref.md

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" 为 NON-NEGOTIABLE；本特性为 doc-feature——交付面是 `shared/` 三份方法论文档、instructions 常驻节、四处接线指针与守卫模块，测试形态 = 结构契约测试与 fresh-init 集成测试，按 Principle VII 的 NON-NEGOTIABLE "Template-only features" 条款以内容/路径/结构断言承接（§ IV 记 `Partial (justified)`，见 plan.md § Complexity Tracking），不冒充运行时测试。）

**Tests**: 红先证据的唯一落点 `.specify/specs/120-pinning-methodology/notes/red-first-evidence.md`（每支红先测试组一条：红跑发生时刻的逐字命令、真实输出、退出码与失败清单；绑定门禁时逐字引用本文件 GATE-5 行）。失败测试名集的捕获与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本文件只给路径与命令。测试执行唯一入口 `bash scripts/bash/run-tests.sh`；解释器解析见 § Environment Prerequisites。迁移/回归例外不适用：三个守卫模块对尚不存在的制品断言，全部为新行为契约测试、严格红先；**模块内逆样本腿除外**——它们拷贝落盘后的真实文件做变异（弄坏→红、复原→绿），对象是测试自身而非生产制品，自首跑即为绿，不构成 red-first 声称；其灵敏度由 SC-001/SC-002 变异演练（T013）与各绿点行取证。

**Organization**: 按用户故事组织——US1（owner 页单一定义，P1）、US2（指导页，P1）、US3（模式集，P2）、US4（分发落地，P1）、US5（与 109 的边界互引，P2）；Setup 建立证据落点与冻结基线，Foundational 先落三个守卫模块并红跑，Polish 收口既有门禁、quickstart 与验收输入。

**Concurrency reading**: requested=1; effective=not_evaluated; effective_reason=`dependency-edge` — 本阶段可表示单元集：U1 前提重测与基线冻结 → U2 守卫编写 → U3 tasks.md 写出 → U4 结构校验与取证 → U5 wrap-up 记录；每个后继消费前驱的落盘输出，故以依赖边串行（condition-bound 码 `dependency-edge`，owner: `shared/declarations/facts/serial-reason.yaml`；读数三元组 owner: `shared/declarations/facts/effective-concurrency.yaml`；未记录派发区间，`effective` 取字面量 `not_evaluated`，决不填数字）。

## Definition of Done (DoD)

- DoD-1: 全部任务行为 `[X]`；若出现 `[~]`，其理由逐条记录在 `.specify/specs/120-pinning-methodology/test-evidence/verification-input.md` 的 `deferred_tasks=`。
- DoD-2: 交付面齐备——三份框架源文档（owner 页 / 指导页 / 模式集）与 `.specify` 镜像逐字节一致；instructions 常驻节模板与 live 双侧各恰一处；四处接线指针（create-skills `SKILL.md`、constraint-placement、两个命令模板 + 每工具副本）；framework-map 三行；109 侧恰一条互引指针行；三个守卫模块与 C-41 的容器冻结清单 + 109 基线。
- DoD-3: 44 条契约条款逐条恰认领一次并在其绿点行转绿；每个新检查带逆样本腿（弄坏→红、复原→绿）；SC-001/SC-002 变异演练记录留存于 `test-evidence/`。
- DoD-4: 零新增机制——容器审计对 FR-019 的封闭成员集逐项零新增（冻结清单与比较单元归 C-41，允许差异集为空）；被触达 `SKILL.md` 形状门 exit 0；instructions 字节预算与小节计数/传播守卫保持绿。
- DoD-5: 分发一致——本次触达的每个镜像对逐字节一致且镜像引擎相对实现入口基线零新增漂移；`regen-command-copies.py --check` rc 0；fresh-init 夹具两腿绿。
- DoD-6: SC-001…SC-008 在 `test-evidence/verification-input.md` 逐条记录状态、命令与证据指针；`final` 路径判据（SC-001…SC-004）记 `pass` 并带 smoke 记录；本特性 red-first 声称由 `verification.md` 的完整 red-run 块支撑（GATE-5）。

**DoD Status**: pending

## Completion Gate

- GATE-1: 任务文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/120-pinning-methodology/tasks.md` exit 0（0 error；WARN 逐条裁定见 § Format 的已知 WARN 裁定，运行读数记录在 `test-evidence/tasks-validator.txt`）。
- GATE-2: 跨产物一致 — check: `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/120-pinning-methodology --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/tasks-pre-analyze.txt`）。
- GATE-3: FR / SC / 条款覆盖 — check: 本文件 § Requirement Coverage Map 覆盖 21 条 FR 与 8 条 SC；§ Clause Coverage & Green Partition 的 44 条逐条恰认领一次；`python3 scripts/python/account-clause-coverage.py .specify/specs/120-pinning-methodology` 的 UNCOVERED 集相对 `coverage-baseline.txt`（`LC_ALL=C comm -13`，两文件头行均排除）为空。
- GATE-4: final 路径成功判据 + smoke 记录 — check: `verification.md` 中每条 `**Path**` 为 `final` 的判据（SC-001…SC-004）均有 `SC-NNN_status=pass` 行（记录载体，不得只在 bullet 中内嵌），且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备；随后运行 `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/120-pinning-methodology` 并以 verdict=`accept`（exit 0）为准（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates + § Closure Verdict；本行只给检查，不复制 schema）。
- GATE-5: 红跑记录完整且有效 — check: 对 `.specify/specs/120-pinning-methodology/verification.md`: (A) 单次块扫描 `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/120-pinning-methodology/verification.md` exit 0（每个 `## Red-run record — ` 块恰含五键各一次、无块外键、至少一块）；(B) `grep -cE '^red_run_exit_code='` 与 `grep -cE '^red_run_exit_code=[1-9][0-9]*$'` 计数相等；(C) `grep -cE '^red_run_failing_count='` 与 `grep -cE '^red_run_failing_count=[1-9][0-9]*$'` 计数相等；(D) 每条 `grep -oE '^red_run_evidence_path=.*'` 的值指向存在且非空的文件；(E) `grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等（命令值非空）；随后 RUN→READ 确认失败名条目数与计数相等（或 `none reported:` 哨兵 + 依据）、每条 red-first 声称引用的标签存在且覆盖同一测试集合，并在失败时点名缺失或无效要素；缺失或无效即本项失败并阻断收口（条件集 owner：`shared/workflow/acceptance-hardening.md` § Verification Vocabulary；本行只给检查，不复制 schema）。
- GATE-6: 分发与零新增机制 — check: `python3 .specify/scripts/python/sync-mirrors.py --check` 相对 T002 冻结基线无新增漂移，且 § Mirror Obligations 的每对被触达文件 `cmp` 相同；`python3 scripts/python/regen-command-copies.py --check` rc 0；`python3 skills/external/improve-skills/scripts/skill-shape.py skills/external/create-skills/SKILL.md --quiet` exit 0；`tests/contract/test_fast_fail_discipline.py` 与 `test_instructions_section_propagation.py` 经唯一入口定向重跑并按基线相对判据收口（`--names-out` + `comm -13`，零新增失败名；绝不要求绝对全绿；判据 owner 为 C-43）；容器审计对 FR-019 成员集允许差异集为空（T007 的审计腿，C-41）。
- GATE-7: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/120-pinning-methodology/tasks.md` 返回 0。

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-12-03；affected: 全部引擎行与测试行。
- pytest（经唯一测试入口）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/contract/test_fast_fail_discipline.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc 1；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_fast_fail_discipline.py --collect-only -q` → `104 tests collected in 0.15s`，rc 0 @ 2026-12-03；affected: 全部测试执行行（T009、T012、T013、T016、T019、T029、T032、T033、T034、T035）。实现阶段 MUST 按 runner 的解释器阶梯解析出带 pytest 的解释器（本 worktree 已实测 `SPECKIT_PYTHON=/usr/local/bin/python3`）；若仍不可得，测试行保持阻塞并如实上报，MUST NOT 声称绿。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-12-03；affected: 镜像、副本再生成、路径级 diff 与证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有 CLI，无构建、无拉取、无网络、无守护进程 @ 2026-12-03；affected: none。

完整探针转录：`test-evidence/tasks-env-probe.txt`。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。本文件的 `[P]` 只出现在 Setup 的独立基线行、Foundational 的两个守卫模块行与 US4 的五个互不重叠接线行。
- **[Story]**: 用户故事标签（`[US1]`…`[US5]`），只出现在用户故事阶段的任务行；Setup / Foundational / Polish 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。44 条分区：owner-page C-01…C-11 与 layer-model C-12…C-17 加 boundaries 内容条款 C-23/C-26/C-27/C-28 → T012（21 条）；guidance-patterns C-18/C-19 → T016、C-20/C-22 → T019、C-21 → T029；boundaries 的 109 容器条款 C-24/C-25 与 guards C-42 → T032；distribution C-29…C-35 与 guards C-37/C-38/C-40/C-41 → T029、C-36 → T035；guards C-39 → T012、C-43/C-44 → T033。测试编写行（T006/T007/T008）不携带 `[green:]`；每条恰一行认领。
- **已知 WARN 裁定**（`validate-tasks.py` 的 `green-cross-phase`，三分区、逐条裁定记录在 `test-evidence/tasks-validator.txt`）：(1) guidance-patterns 的 C-21 由全量指针解析器认领，必须等 wiring 全部落盘（T029），晚于同契约 C-22（T019）；(2) boundaries 的 C-24/C-25 依赖 109 侧 US5 编辑（T032），晚于 US1 即转绿的 C-26/C-27/C-28（T012）；(3) guards 的 C-37/C-38 的模块运行面除 US5 的 containment/second-evaluation 两腿（T032）外由 T029 覆盖，晚于 C-39 的计数单位扫描首绿（T012）。三处均为依赖驱动的分区形态，不声称逐契约单调。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `test-evidence/verification-input.md` 的 `deferred_tasks=`）。

## Path Conventions

- **框架源（编辑面）**: `shared/definitions/`、`shared/guidelines/`、`shared/patterns/`、`templates/instructions-template.md`、`templates/commands/`、`skills/external/`、`tests/`（新增守卫）。
- **生成面（MUST NOT 手改）**: `.specify/shared/**`、`.specify/templates/**`、`.specify/skills/**`（由 `sync-mirrors.py` 投影）；`.specify/instructions.md`（由 `generate-instructions.sh` 生成）；每工具命令副本（由 `regen-command-copies.py` 再生成）。
- **证据落点（本特性）**: `.specify/specs/120-pinning-methodology/notes/` 下的 `red-first-evidence.md`、`pre-change-measurements.md`、`quickstart-run.md`；`test-evidence/` 下的各证据文件与 `container-baseline/` 冻结清单集（C-41）、`prompt-adherence-baseline.txt`；`coverage-baseline.txt`（tasks 生成时冻结）。
- **只读面（零修改）**: `.specify/specs/120-pinning-methodology/{requirements.md,plan.md,data-model.md,contracts/,quickstart.md,research.md,feature-ref.md}`（plan-owned；本阶段不触碰）；`docs/`（不在交付面）。
- **共享写入面（串行）**: 各证据 sink 与本 `tasks.md`——同一文件永不由两行并行写。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T006, T010, T012 | FR-008 | T006, T010, T012 | FR-015 | T022, T023, T028, T029 |
| FR-002 | T006, T010, T012 | FR-009 | T005, T006, T007, T010, T030, T031, T032 | FR-016 | T024, T025, T027, T028, T029 |
| FR-003 | T006, T010, T012 | FR-010 | T006, T010, T012 | FR-017 | T002, T007, T008, T011, T015, T018, T026, T027, T028, T029, T031 |
| FR-004 | T006, T010, T012 | FR-011 | T006, T010, T012 | FR-018 | T001, T002, T003, T006, T007, T008, T009, T013, T029, T033 |
| FR-005 | T006, T010, T012 | FR-012 | T006, T014, T016 | FR-019 | T007, T029, T035 |
| FR-006 | T006, T010, T012 | FR-013 | T006, T017, T019 | FR-020 | T006, T010, T012, T017, T019 |
| FR-007 | T006, T010, T012 | FR-014 | T020, T021, T029 | FR-021 | T007, T017, T019, T029 |

| SC | Rows |
|----|------|
| SC-001 | T012, T013 |
| SC-002 | T006, T012, T013 |
| SC-003 | T016, T019, T029 |
| SC-004 | T002, T020, T021, T028, T029, T033, T034 |
| SC-005 | T005, T030, T032, T034 |
| SC-006 | T002, T003, T006, T029, T033 |
| SC-007 | T007, T029, T034 |
| SC-008 | T001, T035 |

**Process-support rows（反向图同样闭合的显式登记）**: T004 — 核读 GATE-3 的条款覆盖基线（冻结与重读），服务本文件的覆盖门禁本身，不归属单一 FR/SC；在此显式登记，使 task→requirement 反向图无未映射行。

## Clause Coverage & Green Partition

44 条机器可判定条款逐条恰认领一次。测试编写行（T006/T007/T008）不携带 `[green:]`；认领落在各阶段末尾的验证行，验证行以 “run … against <测试文件>” 形式把测试文件作为只读目标引用。已知三条 `green-cross-phase` WARN 见 § Format 的裁定。

| Contract | Clause | Pinning test / evidence | Green point |
|----------|--------|--------------------------|-------------|
| `contracts/owner-page.contract.md` | C-01 | `test_pinning_owner_page.py::test_owner_declares_all_faces`; `::test_owner_mirror_identity` | T012 |
| `contracts/owner-page.contract.md` | C-02 | `test_pinning_owner_page.py::test_object_and_definition_present`（+ 变异腿） | T012 |
| `contracts/owner-page.contract.md` | C-03 | `test_pinning_owner_page.py::test_disclosure_and_precedence_present` | T012 |
| `contracts/owner-page.contract.md` | C-04 | `test_pinning_owner_page.py::test_precedence_no_voting_rule` | T012 |
| `contracts/owner-page.contract.md` | C-05 | `test_pinning_owner_page.py::test_emphasis_definition_and_evidence_pointer` | T012 |
| `contracts/owner-page.contract.md` | C-06 | `test_pinning_owner_page.py::test_anti_pattern_closed_list` | T012 |
| `contracts/owner-page.contract.md` | C-07 | `test_pinning_owner_page.py::test_observability_composition` | T012 |
| `contracts/owner-page.contract.md` | C-08 | `test_pinning_owner_page.py::test_counting_unit_declared`; `::test_no_second_definition_scan`（含种入逆样本） | T012 |
| `contracts/owner-page.contract.md` | C-09 | `test_pinning_owner_page.py::test_bilingual_and_disambiguation`; `::test_glossary_single_entry` | T012 |
| `contracts/owner-page.contract.md` | C-10 | `test_pinning_owner_page.py::test_no_threshold_literals` | T012 |
| `contracts/owner-page.contract.md` | C-11 | `test_pinning_owner_page.py::test_dated_records_untouched` | T012 |
| `contracts/layer-model.contract.md` | C-12 | `test_pinning_owner_page.py::test_layer_tokens_closed_set`（7 令牌 / 4 族；机制 owner 路径解析） | T012 |
| `contracts/layer-model.contract.md` | C-13 | `test_pinning_owner_page.py::test_layer_section_has_no_mechanism_restatement` | T012 |
| `contracts/layer-model.contract.md` | C-14 | `test_pinning_owner_page.py::test_pin_forms_closed_set`（4 形态 + 准入判据） | T012 |
| `contracts/layer-model.contract.md` | C-15 | `test_pinning_owner_page.py::test_form_rank_and_conflict_rule` | T012 |
| `contracts/layer-model.contract.md` | C-16 | `test_pinning_owner_page.py::test_growth_rule_stated` | T012 |
| `contracts/layer-model.contract.md` | C-17 | `test_pinning_owner_page.py::test_token_projection_paths_resolve` | T012 |
| `contracts/guidance-patterns.contract.md` | C-18 | `test_pinning_owner_page.py::test_guidance_decision_branches`（六分支各终结于动作） | T016 |
| `contracts/guidance-patterns.contract.md` | C-19 | `test_pinning_owner_page.py::test_guidance_no_literal_restatement`（复用计数单位；逆样本） | T016 |
| `contracts/guidance-patterns.contract.md` | C-20 | `test_pinning_owner_page.py::test_pattern_set_five_patterns`（A–E 四要素齐备；owner 页成员半逐名断言） | T019 |
| `contracts/guidance-patterns.contract.md` | C-21 | `test_pinning_distribution.py::test_all_new_pointers_resolve`（范例与接线指针全部解析；死指针逆样本） | T029 |
| `contracts/guidance-patterns.contract.md` | C-22 | `test_pinning_owner_page.py::test_pattern_no_closed_set_inline` | T019 |
| `contracts/boundaries.contract.md` | C-23 | `test_pinning_owner_page.py::test_boundary_109_pointer` | T012 |
| `contracts/boundaries.contract.md` | C-24 | `test_pinning_distribution.py::test_prompt_adherence_containment`（基线 + 恰一行逐字节；第二行逆样本） | T032 |
| `contracts/boundaries.contract.md` | C-25 | `test_pinning_distribution.py::test_no_second_evaluation_surface` + 109 既有契约套件（零新增失败） | T032 |
| `contracts/boundaries.contract.md` | C-26 | `test_pinning_owner_page.py::test_boundary_reanchoring_pointer` | T012 |
| `contracts/boundaries.contract.md` | C-27 | `test_pinning_owner_page.py::test_boundary_one_source_compatibility` | T012 |
| `contracts/boundaries.contract.md` | C-28 | `test_pinning_owner_page.py::test_disambiguation_anchors_resolve`; `::test_glossary_senses_separate` | T012 |
| `contracts/distribution.contract.md` | C-29 | `test_pinning_distribution.py::test_ambient_section_both_sides`（各恰一次；摘要+指针；无闭集复述） | T029 |
| `contracts/distribution.contract.md` | C-30 | `test_pinning_distribution.py::test_section_count_literals_updated`; `test_fast_fail_discipline.py`（41/42 → 42/43） | T029 |
| `contracts/distribution.contract.md` | C-31 | `test_pinning_distribution.py::test_skill_surface_pointers`; 形状门读数 | T029 |
| `contracts/distribution.contract.md` | C-32 | `test_pinning_distribution.py::test_command_template_pointers`; `regen-command-copies.py --check` rc 0 | T029 |
| `contracts/distribution.contract.md` | C-33 | `test_pinning_distribution.py::test_framework_map_rows`（三行登记 + 无镜像面登记）；`::test_mirror_pairs_identical` | T029 |
| `contracts/distribution.contract.md` | C-34 | `tests/integration/test_pinning_fresh_init.py` 两腿 | T029 |
| `contracts/distribution.contract.md` | C-35 | `test_pinning_distribution.py::test_container_audit_empty_delta` | T029 |
| `contracts/distribution.contract.md` | C-36 | docs-sync 评估记录（无 `docs/` 变更，A-07） | T035 |
| `contracts/guards.contract.md` | C-37 | 三模块存在 + `pytestmark`；模块运行（除 US5 两腿外） | T029 |
| `contracts/guards.contract.md` | C-38 | 各模块参数化逆样本腿（T029 运行主集；containment / second-evaluation 腿由 T032 运行） | T029 |
| `contracts/guards.contract.md` | C-39 | `test_pinning_owner_page.py::test_no_second_definition_scan` | T012 |
| `contracts/guards.contract.md` | C-40 | `test_pinning_distribution.py::test_all_new_pointers_resolve`（+ 死指针逆样本） | T029 |
| `contracts/guards.contract.md` | C-41 | `test_pinning_distribution.py::test_container_audit_empty_delta`（七清单；虚构成员逆样本） | T029 |
| `contracts/guards.contract.md` | C-42 | `test_pinning_distribution.py::test_prompt_adherence_containment`（+ 第二行逆样本） | T032 |
| `contracts/guards.contract.md` | C-43 | 既有门禁定向重跑（零新增失败名）+ 形状门读数 | T033 |
| `contracts/guards.contract.md` | C-44 | 证据中 command 列恒为 `bash scripts/bash/run-tests.sh …` | T033 |

## Measured Premises (re-measured at generation time 2026-12-03, HEAD fb62a6519)

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC / STR） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:'`；同法 `SC-`；`grep -cE '^\| \`STR-[0-9]+\`'` 于 `requirements.md` | **21 / 8 / 4**。**陷阱形**：`grep -c 'FR-'` 得 **51**、`grep -c 'SC-'` 得 **21**（正文引用与表格），计量单位是行首定义行 |
| 契约条款数（逐文件） | `grep -cE '^- \*\*C-[0-9]{2}\*\*' contracts/*.md` | owner-page **11**（C-01…C-11）/ layer-model **6** / guidance-patterns **5** / boundaries **6** / distribution **8** / guards **8**；合计 **44**。**陷阱形**：`grep -c 'C-'` 得 26 / 16 / 13 / 16 / 22 / 18（正文引用）；计量单位是行首 `- **C-NN**` 条款定义行 |
| 计划测试函数 | 逐契约可追溯表按模块归属去重计数：`grep -ohE 'test_[a-z_0-9]+' contracts/*.md \| sort -u` 的函数名集合，经六契约的可追溯表归并到模块 | owner-page 模块 **29** 个（C-01…C-28 追溯行去重；含 guidance/pattern/boundary 腿）、distribution 模块 **10** 个（C-21 / C-24 / C-25 / C-29…C-33 / C-35 / C-40…C-42 追溯行去重）、fresh-init 模块 **2** 个——fresh-init 的函数名不在契约文本中出现，**2 是指针而非 grep 派生**：C-34 声明两腿（安装三文档 / 生成常驻节），函数名在 T008 实现时按腿各一命名。**陷阱形**：`grep -o` 同时命中模块名（`test_pinning_owner_page` / `test_pinning_distribution` / `test_pinning_fresh_init`）与无关既有测试名（`test_context_management_init` / `test_decision_tension_validator` / `test_fast_fail_discipline` / `test_instructions_section_propagation`），计数单位是「按可追溯表归属到模块的函数名」；与 data-model.md V-01…V-20 在模块级对应（data-model 行按模块而非函数名） |
| instructions 小节计数与标题差 | `grep -c '^## ' templates/instructions-template.md`；同法 `.specify/instructions.md`；`diff <(grep '^## ' …) <(grep '^## ' …)` | template **41** / live **42**；diff 为 `38a39 > ## Recurring Operational Lessons`（唯一 live-only 标题）。实现后目标 42 / 43（C-30） |
| 小节计数守卫字面量位置 | `grep -n 'TPL_EXPECTED\|LIVE_EXPECTED' tests/contract/test_fast_fail_discipline.py` | `781: TPL_EXPECTED = 41` / `782: LIVE_EXPECTED = 42`；守卫自身文本在 753–754 行声明同批更新义务 |
| 109 owner 页面结构 | `wc -l shared/definitions/prompt-adherence-definitions.md`；`grep -n '^## ' …` | **186 行**；`## Entry(入口)` 在 **L178** 且为末节（文件结束于 L186）——互引指针追加点 |
| 四处接线锚点 | `grep -n '^## ' skills/external/create-skills/SKILL.md`；`grep -n '^## ' skills/external/improve-skills/references/constraint-placement.md`；`grep -n '^## ' templates/commands/skills.md`；`grep -n '^## ' templates/commands/instructions.md` | create-skills `## Design Principles` **L144**（178 行 / 20,212 B）；constraint-placement `## Fix ladder` **L32**（48 行 / 5,453 B）；commands/skills `## Delegation` **L26**（95 行 / 8,751 B）；commands/instructions `## Skill Delegation` **L38**（80 行 / 8,821 B） |
| 三份 pinning 文档与三个守卫模块缺席 | `ls shared/definitions/pinning-definitions.md shared/guidelines/pinning-guidelines.md shared/patterns/pinning-pattern.md`；`ls tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py` | 全部 `No such file or directory`（本特性首建）；`shared/patterns/` 目录已存在（五个既有模式文件） |
| 词汇表行 | `grep -n 'Pinning' .specify/glossary.md` | 恰 **1** 行，L212，`auto` / `proposed`——验证而非重复登记（R-11） |
| 镜像 / 副本基线 | `python3 .specify/scripts/python/sync-mirrors.py --check`；`python3 scripts/python/regen-command-copies.py --check` | 镜像 rc **0**（templates **23** / skills-external **456** / skills-internal **140** / agents **20** / scripts **137** / shared **134** 逐字节一致）；副本 rc **0** |
| 形状门起点 | `python3 skills/external/improve-skills/scripts/skill-shape.py skills/external/create-skills/SKILL.md --quiet` | exit **0**（被触达 `SKILL.md` 起始形状绿；一行指针编辑后须保持） |
| 容器 inventory | `python3 scripts/python/surface-interface-check.py --action inventory \| head -4` | `mode: framework-source`、`generated_at: 2026-12-03T02:38:34Z`（唯一易变行）、`coverage: surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0 …` |
| 门禁扫描基线 | `python3 scripts/python/scan-confirmation-gates.py --json` | rc **0**，JSON `total: 30`；逐条 finding 输出冻结于 `test-evidence/container-baseline/gate-hits.txt`（T003） |
| 条款覆盖基线 | `python3 scripts/python/account-clause-coverage.py .specify/specs/120-pinning-methodology --freeze`（tasks 生成时冻结） | `coverage-baseline.txt` **787 行 / 785 名字**，`base-sha: fb62a651950e`；本文件的 44 条认领须使相对基线的 UNCOVERED 增量为空 |
| 测试入口与解释器 | 见 § Environment Prerequisites | 默认阶梯 rc 1；pinned 解释器 collect 104、`Python 3.11.11` |

## Feature Integration Review

- **Review performed at generation (2026-12-03)**: `.specify/features.md` 行 120 已为 `Planned`，详情文件 `.specify/features/120-pinning-methodology.md` 承载 plan 阶段 Latest Review；tasks 阶段不推进生命周期、不新增 Feature、不使任何既有 Feature 失效；索引与详情无需变更，本阶段不改。
- **Glossary**: 本阶段不新增词条——`Pinning (钉住)` 已在 requirements 阶段以 `auto` / `proposed` 登记且恰一行（L212），实现只验证（T012 的 glossary 腿），无 glossary 编辑。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立运行时证据落点与冻结基线，使 Foundational 的红跑与故事期验证都有确定的写入点。

- [X] T001 Create the runtime-evidence landing points under `.specify/specs/120-pinning-methodology/notes/` — `red-first-evidence.md`（每个计划红先测试组一槽：owner 面 / 闭集与计数单位 / 指导分支 / 模式集 / 分发接线 / 109 包含性 / fresh-init / 容器审计；每槽记录红跑发生时刻的完整捕获，键集按 owner `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 的 schema（见 GATE-5），不复述 schema）、`pre-change-measurements.md` 与 `quickstart-run.md` 的空骨架（FR-018, SC-008）。
- [X] T002 [P] [blockedBy: T001] Capture the pre-change side of every diff premise in `.specify/specs/120-pinning-methodology/notes/pre-change-measurements.md` — implement 起始提交（`git rev-parse HEAD`）、镜像基线（`python3 .specify/scripts/python/sync-mirrors.py --check` 的逐对文件数）、`python3 scripts/python/regen-command-copies.py --check` rc 0、instructions 双侧小节计数 41/42 与唯一 live-only 标题、`tests/contract/test_fast_fail_discipline.py` 的 `TPL_EXPECTED` / `LIVE_EXPECTED` 行、109 owner 文件的 `## Entry(入口)` 起始行与总行数、四处接线锚点行（see `skills/external/create-skills/SKILL.md`、`skills/external/improve-skills/references/constraint-placement.md`、`templates/commands/skills.md`、`templates/commands/instructions.md`）、glossary 恰一行、三份 pinning 文档与三个守卫模块的缺席、`skills/external/improve-skills/scripts/skill-shape.py` 对 create-skills 的退出码、inventory coverage 行、C-11 的 dated 记录文件集（冻结为 `test-evidence/dated-records.txt`；收窄定义与排除项归 C-11，逐行一路径）——每行带命令、读数与 ISO 日期（FR-017, FR-018, FR-020; SC-004, SC-006; GATE-6; C-11）。
- [X] T003 [P] Freeze the container-audit baselines into `.specify/specs/120-pinning-methodology/test-evidence/container-baseline/` — one file each per C-41: `inventory.txt`（`python3 scripts/python/surface-interface-check.py --action inventory` 输出，删去唯一易变行 `generated_at:`、其余逐行保留）、`scanners.txt`（scanner 形脚本路径：`scripts/python/*check*.py`、`scripts/python/*scan*.py`、`skills/external/*/scripts/*check*.py`、`skills/internal/*/scripts/*check*.py`）、`network.txt`（`scripts/`、`skills/`、`src/` 三树下导入 `httpx` / `requests` / `socket` / `urllib.request` 的脚本路径；`urllib.parse` 等纯解析导入不计）、`stores.txt`（`shared/declarations/facts/runtime-store-layout.yaml` 声明的 store 名）、`executables.txt`（`tests/` 之外的可执行文件路径集：`scripts/`、`skills/`、`src/` 下的 `*.py` / `*.sh`，排除 `__pycache__`——采集点 / 评分面 / 调度器的机械判据）、`runtime-dirs.txt`（store 根目录集与 `.specify/.gitignore` 的非注释规则行）、`gate-hits.txt`（`python3 scripts/python/scan-confirmation-gates.py --json` 的逐条 finding 输出）；记录每条派生命令与日期（FR-018, C-41; SC-006）。
- [X] T004 [blockedBy: T002] Verify the frozen clause coverage baseline `.specify/specs/120-pinning-methodology/coverage-baseline.txt`（tasks 生成时冻结；本 lane 只核读，不作 SC 声称）— re-run `python3 scripts/python/account-clause-coverage.py .specify/specs/120-pinning-methodology --freeze > <scratch>`，与冻结文件比较时排除两文件各自的 `#` 头行（其中 `base-sha` 行嵌入当次 HEAD，永不与冻结值相等），把命令、读数与日期追加到 `notes/pre-change-measurements.md`；实现预检按 `/speckit.implement` 的 `**Test runs**` owner 重新捕获并分类任何差异——MUST NOT 伪造空基线（GATE-3）。
- [X] T005 [P] Freeze the Feature 109 containment baseline — copy the implementation-entry content of the framework source `shared/definitions/prompt-adherence-definitions.md` to `.specify/specs/120-pinning-methodology/test-evidence/prompt-adherence-baseline.txt` and record its `sha256sum`；本行 MUST 先于任何对该文件的编辑执行（FR-009; C-24）。

**Checkpoint**: 证据落点存在；实现入口的镜像、副本、小节、锚点与容器清单基线全部冻结。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 三个守卫模块是本特性全部故事的红先被测对象；任何故事实现不得先于它们存在并转红。

**CRITICAL**: 本阶段完成前，任何用户故事不得开始。

- [X] T006 Author the structural guard `tests/contract/test_pinning_owner_page.py` with the 29 planned test functions and one parametrized inverse-sample leg per check（`tmp_path` 拷贝真实文件 → 删除/弱化/种入 → 断言红 → 复原 → 断言绿；形态 see `tests/contract/test_decision_tension_validator.py`）— owner declaration、object/definition、owner mirror identity、disclosure/precedence（含 precedence-no-voting-rule 腿）、emphasis、anti-pattern closed list、observability、counting unit、no-second-definition scan、bilingual/disambiguation、glossary single entry、threshold absence、dated records、layer tokens closed set、no mechanism restatement、pin forms closed set、form rank、growth rule、token projection、guidance branches、guidance no-restatement、pattern set structure、pattern no closed-set inline、boundary pointers（109 / re-anchoring / one-source）、disambiguation anchors、glossary senses；计数单位从 owner 页自身解析（C-08），机制 owner 与范例路径按 `§` 锚解析（FR-001…FR-014, FR-018, FR-020, FR-021; C-37, C-38）。
- [X] T007 [P] Author the structural guard `tests/contract/test_pinning_distribution.py` with the 10 planned test functions and at least one inverse-sample leg per check（11 legs for 10 functions — the no-mirror registration is the framework-map check's second leg; C-38 per-check 判读：常驻节腿——`tmp_path` 副本移除常驻节 → 红；小节计数腿——`tmp_path` 副本回退 `TPL_EXPECTED` / `LIVE_EXPECTED` 或移除节致计数不等 → 红；技能面腿——删该指针行 → 红；命令模板腿——删该指针行 → 红；framework-map 腿——删三行之一 → 红；无镜像面登记腿——删一登记行 → 红；镜像对腿——单字节差异 → 红；指针解析腿——种入死指针（已声明）；109 包含性腿——第二行（已声明）；第二评价面腿——种入第二评价面标记 → 红；容器审计腿——虚构成员（已声明）；各腿复原 → 绿）— ambient section both sides、section-count literals、skill surface pointers、command template pointers、framework map rows、无镜像面登记（`tests/`、`test-evidence/`、`notes/`；C-33 的 (d) 面）、mirror pair identity、all-new-pointers resolver（本特性文档与四处接线指针）、109 containment（基线 + 「当前文件减恰一行 == 基线」）、no second evaluation surface、container audit（C-41 的冻结清单集覆盖 FR-019 成员集，允许差异集为空）；109 基线读取 `test-evidence/prompt-adherence-baseline.txt`、容器审计读取 `test-evidence/container-baseline/`（FR-009, FR-017, FR-018, FR-019, FR-021; C-33, C-37, C-38, C-40, C-41, C-42）。
- [X] T008 [P] Author the integration guard `tests/integration/test_pinning_fresh_init.py` with the 2 planned test functions and one inverse-sample leg per check（C-38 per-check 判读：安装腿——在 `tmp_path` 源树副本中移除三份文档之一 → 安装腿断言红；复原 → 绿；生成器腿——在 `tmp_path` 源树副本中从 instructions 模板移除 `## Pinning (钉住)` 常驻节后重新生成 → 生成器腿断言红；复原 → 绿）— fresh `copy_local_templates`（`get_resource_path` monkeypatched to the repository root）installs the three methodology documents byte-identically；the generator leg（`git init` + `run_generate_instructions` from `tests/script_api.py`）emits the `## Pinning (钉住)` section and its pointers in the fresh tree — precedent see `tests/integration/test_context_management_init.py`（FR-017; C-34, C-38）。
- [X] T009 [blockedBy: T006,T007,T008] Run the three new modules through the single entry (see § Environment Prerequisites) before any story implementation — first assert collection is non-zero, then run `tests/contract/test_pinning_owner_page.py` `tests/contract/test_pinning_distribution.py` `tests/integration/test_pinning_fresh_init.py`；expect the artifact assertions RED；capture full stdout/stderr and exit status to `.specify/specs/120-pinning-methodology/test-evidence/red-first-guard-run.txt`，并在同一时刻把红跑记录（键集按 owner schema，见 GATE-5）写入 `notes/red-first-evidence.md` 的本特性带标签 red-run 块（label + STR-001…STR-004，证据路径指向该捕获文件）——执行时捕获，MUST NOT 事后补写（FR-018; DoD-6, GATE-5）。

**Checkpoint**: 三个守卫模块存在且按预期转红，红跑记录（owner schema 的键集）已按执行时捕获留档。

---

## Phase 3: User Story 1 - 打开一页即可判定「钉住」是什么、改变什么 (Priority: P1) 🎯 MVP

**Goal**: `shared/definitions/pinning-definitions.md` 承载唯一一份可判定的钉住定义：对象与定义、7/4 层令牌、4 钉形态与准入/优先级、披露与优先级语义、强调边界、AP-01…AP-05 反模式、可观测判据、与 109/XIV/XXII 的边界、五项消歧与计数单位；其他表面只以路径 + 节锚指向本页。

**Independent Test**: 对 owner 页跑结构契约测试：自声明面齐备、闭集逐项断言、计数单位扫描零重复；对任一必备面做删除/弱化变异，守卫转红，复原转绿（SC-001 / SC-002）。

### Implementation for User Story 1

- [X] T010 [US1] [blockedBy: T009] Author the owner page `shared/definitions/pinning-definitions.md` — opening owner declaration naming all eleven owned faces；pinned object and definition（pin 永不充当首个定义；无 owner 先指定 owner）；closed pin-layer token set 7/4（每族带机制 owner 指针、零机制复述）；closed pin-form set 4（准入判据 + 形态次序 + 内容复制不可准入）；disclosure / precedence 语义（owner 语句高于一切钉；形态次序裁决；分歧层转指针；无按出现次数投票）；emphasis = 问题时刻契约句重述（证据仅按路径引用，不复述数值表）；AP-01…AP-05 三段式反模式——「散文钉」以 FR-007(5) 定义指针形态承载（不重复定义）、AP-05 修复方向 = L3 可执行钉 + 至多契约行+指针（Pattern A / D、修复后不再是散文钉）、repair 指向模式集（C-06）；模式集成员声明（五个模式名称 + 指向模式文件的指针，C-20）；observability 合成（109 读数 + 四个既有门路径；缺席按 109 owner 的读取状态推导、只留路径指针、绝不复述四分法、绝不读成成功；零新增机制按 FR-019 指针、不局部枚举，判据按 C-07）；与 109 / XIV / XXII 的边界（仅指针）；双语概念 `Pinning（钉住）` 与五项消歧；增长规则；dated 记录不动；零阈值字面量；definition-vs-mention 计数单位（FR-001…FR-011, FR-020; C-01…C-17, C-20（成员声明半）, C-23, C-26…C-28）。
- [X] T011 [US1] [blockedBy: T010] Mirror the US1 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 基线无新增漂移）；`cmp shared/definitions/pinning-definitions.md .specify/shared/definitions/pinning-definitions.md` → identical；记录输出（FR-017; C-33 partial — 完整认领在 T029）。
- [X] T012 [US1] [blockedBy: T011] Run the US1 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_pinning_owner_page.py` with the owner-core selection（`-k "(not guidance and not pattern) or anti_pattern"`——精确测试名载入项 `anti_pattern` 使 C-06 唯一测试 `test_anti_pattern_closed_list`（其名含 `pattern` 子串）不被 `not pattern` 误排除，其余 pattern 腿仍归 T019；覆盖 owner 面、闭集、计数单位、边界指针与消歧腿）；record the turning-green readings in `notes/red-first-evidence.md` and `test-evidence/us1-green.txt`；capture the counting-unit scan (second-definition duplicates = 0, planted-duplicate inverse leg green) into `test-evidence/sc002-scan.txt`。 [green: contracts/owner-page.contract.md#C-01] [green: contracts/owner-page.contract.md#C-02] [green: contracts/owner-page.contract.md#C-03] [green: contracts/owner-page.contract.md#C-04] [green: contracts/owner-page.contract.md#C-05] [green: contracts/owner-page.contract.md#C-06] [green: contracts/owner-page.contract.md#C-07] [green: contracts/owner-page.contract.md#C-08] [green: contracts/owner-page.contract.md#C-09] [green: contracts/owner-page.contract.md#C-10] [green: contracts/owner-page.contract.md#C-11] [green: contracts/layer-model.contract.md#C-12] [green: contracts/layer-model.contract.md#C-13] [green: contracts/layer-model.contract.md#C-14] [green: contracts/layer-model.contract.md#C-15] [green: contracts/layer-model.contract.md#C-16] [green: contracts/layer-model.contract.md#C-17] [green: contracts/boundaries.contract.md#C-23] [green: contracts/boundaries.contract.md#C-26] [green: contracts/boundaries.contract.md#C-27] [green: contracts/boundaries.contract.md#C-28] [green: contracts/guards.contract.md#C-39]
- [X] T013 [US1] [blockedBy: T012] Mutation drill for SC-001 and SC-002 — on a scratch copy delete or weaken one owner face at a time（at minimum：object/definition 句、层令牌表一行、钉形态准入判据、AP 条目、模式集成员声明、observability 合成）and run the corresponding owner-core legs to record the RED verdict；restore by exact reverse substitution（断言恢复后的字面量计数与 `git diff` 为空），re-run and record the GREEN verdict；also record the planted-duplicate inverse sample（SC-002）；both runs（command, output, exit status）into `test-evidence/sc001-sc002-mutation-drill.txt`（SC-001, SC-002）。

**Checkpoint**: owner 页唯一且可判定；变异演练证明守卫会因定义被削弱而转红、复原即转绿。

---

## Phase 4: User Story 2 - 按指导决定钉不钉、钉在哪一层、钉几次 (Priority: P1)

**Goal**: `shared/guidelines/pinning-guidelines.md` 把定义层判据转化为六条可执行决策分支，每条终结于一个可执行动作；语义与阈值只引用 owner。

**Independent Test**: 对指导页跑结构契约测试：六个决策分支在场且各终结于动作；无闭集/字面量复述（复用计数单位 + 逆样本）。

### Implementation for User Story 2

- [X] T014 [US2] [blockedBy: T013] Author the guidance page `shared/guidelines/pinning-guidelines.md` — six decision branches, each ending in an executable outcome：何时该钉（证据先于缺陷；无观测症状不钉；位置免疫的琐碎规则不以散文钉——「散文钉」以 FR-007(5) 定义指针形态引用、不重复定义；可完全机械判定者走 L3，散文至多留契约行+指针）、在哪一层钉（按规则类型与消费时刻选层，层令牌经 owner 指针抵达）、钉几次（单一 owner 语句 + 决策点重述，不以数量代替形态）、如何验证不再被忽略（按指针到 owner 页的可观测判据）、如何与 L1 预算共存（细节下推 L2/L3 并留指针，以形状门 owner 收口）、何时改判为 L3 可执行钉（可完全机械判定的规则走 Program-First）；零闭集复述、零阈值字面量（FR-012; C-18, C-19）。
- [X] T015 [US2] [blockedBy: T014] Mirror the US2 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 基线无新增漂移）；`cmp shared/guidelines/pinning-guidelines.md .specify/shared/guidelines/pinning-guidelines.md` → identical；记录输出（FR-017）。
- [X] T016 [US2] [blockedBy: T015] Run the US2 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_pinning_owner_page.py`（guidance legs：`-k "guidance"`）；record in `notes/red-first-evidence.md` and `test-evidence/us2-green.txt`。 [green: contracts/guidance-patterns.contract.md#C-18] [green: contracts/guidance-patterns.contract.md#C-19]

**Checkpoint**: 指导页六个分支各终结于动作；指针形态与 owner 引用全部解析。

---

## Phase 5: User Story 3 - 用既有模式完成放置并避开反模式 (Priority: P2)

**Goal**: `shared/patterns/pinning-pattern.md` 以五个模式（A–E）把方法论从「读懂」降到「照做」；每个模式带适用/不适用判据、真实范例与 owner 指针。

**Independent Test**: 对模式集跑结构契约测试：五个模式在场、四要素齐备、范例路径与节锚全部解析成功；种入死指针使守卫转红。

### Implementation for User Story 3

- [X] T017 [US3] [blockedBy: T016] Author the pattern set `shared/patterns/pinning-pattern.md` — five pattern sections A–E：(A) L1 契约行 + L2 锚点 + L3 脚本；(B) 跨层指针化重复（强调但单一事实源）；(C) 问题时刻指针（决策点重述具体契约句 + owner 指针）；(D) 契约钉死 vs 可下推内容的判定；(E) 反模式与修复 —— 每节含适用判据、不适用判据、一个本仓已存在且路径 + `§` 锚可解析的范例、以及指向 owner 页的指针；不复述定义层闭集或阈值（FR-013, FR-021; C-20, C-21, C-22）。
- [X] T018 [US3] [blockedBy: T017] Mirror the US3 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 基线无新增漂移）；`cmp shared/patterns/pinning-pattern.md .specify/shared/patterns/pinning-pattern.md` → identical；记录输出（FR-017）。
- [X] T019 [US3] [blockedBy: T018] Run the US3 verification through the single entry (see § Environment Prerequisites) against `tests/contract/test_pinning_owner_page.py`（pattern legs：`-k "pattern and not anti_pattern"`——排除 C-06 承载测试 `test_anti_pattern_closed_list`，与 T012 的选择器分区互斥，不再出现无 C-06 归属的顺带选中）；record each example's path + `§` anchor resolution list in `test-evidence/sc003-example-pointers.txt` and the green readings in `test-evidence/us3-green.txt`。 [green: contracts/guidance-patterns.contract.md#C-20] [green: contracts/guidance-patterns.contract.md#C-22]

**Checkpoint**: 五个模式四要素齐备、范例与锚点全部解析；死指针逆样本腿在场。

---

## Phase 6: User Story 4 - 方法论随既有分发面到达框架所开发的项目 (Priority: P1)

**Goal**: 方法论经既有分发面落地：instructions 常驻节（模板 + live）、两处技能面与两个命令模板的入口指针（+ 每工具副本再生成）、framework-map 三行、镜像逐字节一致、fresh-init 夹具证明安装与生成。

**Independent Test**: 对每个改动文件跑镜像一致性检查与既有守卫；fresh-init 夹具证明新文档与常驻节被安装；形状门 exit 0；容器审计允许差异集为空。

### Implementation for User Story 4

- [X] T020 [US4] [blockedBy: T019] Add the `## Pinning (钉住)` ambient section to `templates/instructions-template.md` immediately after `## One Source Of Truth` — one summary paragraph plus path pointers to the owner page `shared/definitions/pinning-definitions.md` / the guidance page `shared/guidelines/pinning-guidelines.md` / the pattern set `shared/patterns/pinning-pattern.md`；MUST NOT restate the layer model、pin forms 或任何阈值；same batch：move `TPL_EXPECTED` 41 → 42 and `LIVE_EXPECTED` 42 → 43 in `tests/contract/test_fast_fail_discipline.py`（guard copy, not a second source）（FR-014; C-29, C-30）。
- [X] T021 [US4] [blockedBy: T020] Project the edited template through the mirror first, then regenerate the live instructions file — `python3 .specify/scripts/python/sync-mirrors.py --write --only templates`（`generate-instructions.sh:105` reads `.specify/templates/instructions-template.md`, so the mirror MUST land before generation；镜像前移，本行之后不再重生成 live）；then `bash .specify/scripts/bash/generate-instructions.sh`（additive whole-section reconcile；never hand-edit the live file）；assert `grep -c '^## Pinning (钉住)$'` = 1 in both template and live；record the budget report and the section-propagation reading to `.specify/specs/120-pinning-methodology/test-evidence/us4-instructions.txt`（FR-014; C-29, C-30）。
- [X] T022 [P] [US4] [blockedBy: T019] Add one entry pointer bullet under `## Design Principles` in `skills/external/create-skills/SKILL.md`（path pointer to the owner page / guidance；no rule content）；then run `python3 skills/external/improve-skills/scripts/skill-shape.py skills/external/create-skills/SKILL.md --quiet` → exit 0 and record the reading（FR-015; C-31）。
- [X] T023 [P] [US4] [blockedBy: T019] Add one trailing entry pointer sentence in `## Fix ladder (apply in order, minimally)` of `skills/external/improve-skills/references/constraint-placement.md`（path pointer；no rule content；the measured evidence table untouched）（FR-015; C-31）。
- [X] T024 [P] [US4] [blockedBy: T019] Add one entry pointer bullet in `## Delegation` of `templates/commands/skills.md`（path pointer to the owner page / guidance；no rule content）（FR-016; C-32）。
- [X] T025 [P] [US4] [blockedBy: T019] Add one entry pointer bullet in `## Skill Delegation` of `templates/commands/instructions.md`（path pointer；no rule content）（FR-016; C-32）。
- [X] T026 [P] [US4] [blockedBy: T019] Register the three new documents in `shared/definitions/framework-map.md` — one row each for the owner page、the guidance page and the pattern set（FR-017; C-33）。
- [X] T027 [US4] [blockedBy: T020,T022,T023,T024,T025,T026] Mirror-write and regenerate the US4 fan-outs — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared --only templates --only skills/external`；`python3 scripts/python/regen-command-copies.py`（per-tool copies from the two edited command templates；`.specify/templates/commands/` 已退役，MUST NOT 重建）（FR-016, FR-017）。
- [X] T028 [US4] [blockedBy: T027] Verify mirror and copy parity — `python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/external` against the T002 baseline（no NEW drift）；`cmp` each pair named in plan.md § Mirror Obligations for this feature（owner / guidance / pattern / framework-map / instructions-template / create-skills `SKILL.md` / constraint-placement.md；109 对由 T031 收口）；`python3 scripts/python/regen-command-copies.py --check` rc 0 and each regenerated copy of the two touched templates carries the pointer line；record in `test-evidence/us4-mirror-parity.txt`（FR-016, FR-017; C-32, C-33）。
- [X] T029 [US4] [blockedBy: T028] Run the US4 verification through the single entry (see § Environment Prerequisites) — the three-module run with `-k "not containment and not second_evaluation"`（owner-page、distribution、fresh-init；由于 fresh-init 模块不带 containment 名，两模块分别转发），so every inverse-sample leg except the US5 containment pair executes；record green readings、the container-audit delta（empty）与 the all-new-pointers resolution list in `test-evidence/us4-green.txt` and `test-evidence/sc006-container-audit.txt`。 [green: contracts/guidance-patterns.contract.md#C-21] [green: contracts/distribution.contract.md#C-29] [green: contracts/distribution.contract.md#C-30] [green: contracts/distribution.contract.md#C-31] [green: contracts/distribution.contract.md#C-32] [green: contracts/distribution.contract.md#C-33] [green: contracts/distribution.contract.md#C-34] [green: contracts/distribution.contract.md#C-35] [green: contracts/guards.contract.md#C-37] [green: contracts/guards.contract.md#C-38] [green: contracts/guards.contract.md#C-40] [green: contracts/guards.contract.md#C-41]

**Checkpoint**: 常驻节双侧各恰一处；四处接线指针与副本一致；framework-map 三行；fresh-init 两腿绿；容器审计允许差异集为空。

---

## Phase 7: User Story 5 - 与提示遵从度评价的边界两侧互引、互不重定义 (Priority: P2)

**Goal**: 109 的 owner 页获得恰一条指向钉住 owner 的互引指针；包含性变更以「当前文件减该行 == 实现入口基线」判定；两侧互不重定义。

**Independent Test**: 对两侧跑互引守卫：钉住 owner 对 109 的指针解析成功；109 侧恰一条互引且逐字节包含性成立；109 既有契约测试相对实现入口失败名基线零新增。

### Implementation for User Story 5

- [X] T030 [US5] [blockedBy: T005,T012] Add exactly one pointer line at the end of `## Entry(入口)` in the framework source `shared/definitions/prompt-adherence-definitions.md` — a repository-relative path pointer to the owner page `shared/definitions/pinning-definitions.md`；the line MUST resolve at landing；no other change to that file（FR-009; C-24）。
- [X] T031 [US5] [blockedBy: T030] Mirror the 109 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 基线无新增漂移）；`cmp shared/definitions/prompt-adherence-definitions.md .specify/shared/definitions/prompt-adherence-definitions.md` → identical（安装副本随既有镜像投影派生，永不手改）（FR-009, FR-017）。
- [X] T032 [US5] [blockedBy: T031] Run the US5 verification through the single entry (see § Environment Prerequisites) — the boundary and containment legs of the two guard modules（`-k "boundary or disambiguation or glossary_senses or containment or second_evaluation"`）plus 109's existing contract suites as a targeted selection（see `tests/contract/test_prompt_adherence_declarations.py`、see `test_prompt_adherence_engine.py`、see `test_prompt_adherence_owner.py`、see `test_prompt_adherence_readonly.py`、see `tests/integration/test_prompt_adherence_init.py`）；assert the byte diff is exactly the one added line and the second-line inverse leg is red；109 侧既有的契约套件以 `--names-out` 捕获失败名并与实现入口失败名基线 `comm -13` 比较（零新增失败名；判据 owner C-43，比较形态与 T033 相同）；record in `test-evidence/us5-green.txt`（FR-009, FR-010, FR-011; C-24, C-25, C-42）。 [green: contracts/boundaries.contract.md#C-24] [green: contracts/boundaries.contract.md#C-25] [green: contracts/guards.contract.md#C-42]

**Checkpoint**: 109 侧恰一行互引且包含性成立；两侧既有断言零新增失败。

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: 收口既有门禁零新增失败、quickstart 实录、验收输入与 dogfooding 自证。

- [X] T033 [blockedBy: T029,T032] Re-run the touched existing guards through the single entry (see § Environment Prerequisites) — see `tests/contract/test_fast_fail_discipline.py`、see `tests/contract/test_instructions_section_propagation.py`、see `tests/contract/test_mirror_parity_suite.py` and the four 109 contract modules；capture the failed-name list with `--names-out` into `test-evidence/current-failed.txt` and compare against `/speckit.implement`'s `**Test runs**` baseline with `comm -13`（zero NEW failures）；also record `python3 skills/external/improve-skills/scripts/skill-shape.py skills/external/create-skills/SKILL.md --quiet` exit 0；record in `test-evidence/polish-existing-gates.txt`（SC-004, SC-006; C-43, C-44）。 [green: contracts/guards.contract.md#C-43] [green: contracts/guards.contract.md#C-44]
- [X] T034 [blockedBy: T033] Execute the quickstart scenarios exactly as written in `.specify/specs/120-pinning-methodology/quickstart.md` — S-1…S-4 re-run；S-5…S-8 against the landed artifacts；每条 CLI 场景（S-1…S-4、S-6…S-8）记录 command、output、退出码与 teardown，S-5 按 quickstart 声明的非 CLI 走查形态记录走查结论与解析指针（不要求命令与退出码），一并写入 `notes/quickstart-run.md`（SC-004, SC-005, SC-007）。
- [X] T035 [blockedBy: T034] Close the verification input — run the feature smoke（the three new modules through the single entry, exit 0）to `test-evidence/smoke.txt`；capture the SC-008 dogfooding evidence（this feature's own four linked surfaces：owner → ambient → wiring → guard, and the self-scan showing no content duplication）to `test-evidence/sc008-dogfooding.txt`；record the docs-sync evaluation（no `docs/` change, per A-07 / C-36）in the same file；assemble `test-evidence/verification-input.md` with SC-001…SC-008 status/command/evidence pointers（SC-001…SC-004 on the final path carry `pass`）and `deferred_tasks=`（SC-001…SC-008）。 [green: contracts/distribution.contract.md#C-36]

**Checkpoint**: 既有门禁零新增失败；quickstart 有实录；验收输入可直接派生 `verification.md` 的 SC 状态；dogfooding 自证留痕。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始。
- **Foundational (Phase 2)**: 依赖 Setup（T001 的 notes 骨架与 T005 的 109 基线）——阻塞全部用户故事。
- **User Stories (Phase 3–7)**: 依赖 Foundational 的红跑捕获（T009）；按 US1 → US2 → US3 → US4 → US5 推进。
- **Polish (Phase 8)**: 依赖 US4 与 US5 的验证行（T029 / T032）完成。

### User Story Dependencies

- **US1（P1）**: 依赖 Foundational；产出 owner 页与变异演练证据。
- **US2（P1）**: 依赖 US1 的 owner 页（指针目标必须存在）；产出指导页。
- **US3（P2）**: 依赖 US1（owner 指针）与 US2（指导页可选交叉引用）；产出模式集。
- **US4（P1）**: 依赖 US3——ambient 节、framework-map、resolver 与 fresh-init 断言消费完整的三文档集，故 P2 的 US3 在依赖序上先于 P1 的 US4（依赖边优先于优先级，不构成优先级倒置）；产出分发接线。
- **US5（P2）**: 依赖 US1（owner 页指针目标）与 Setup（T005 基线）；产出 109 侧互引与包含性验证；可与 US4 并行（写域不相交），本文件按阶段序排在 US4 之后以保持执行序列简单。

### Within Each User Story

- Foundational 已先行编写守卫并红跑（T006–T009）；故事内先实现、后验证。
- 同一文件（owner / guidance / pattern / template / 技能面 / 命令模板）按行序串行；镜像行紧随其源编辑。
- 每个故事的验证行是 `[green:]` 认领点；测试编写行不认领。
- 模块内逆样本腿是测试自身灵敏度的自测（拷贝真实文件→变异→红→复原→绿），自制品落盘即为绿，不构成 red-first 声称；其余生产面断言严格红先。

### Parallel Opportunities

- Setup 的 T002/T003/T005 写目标互不相同，可并行；T004 与 T002 共用 `notes/pre-change-measurements.md` sink，故串行排在 T002 之后。
- Foundational 的 T007/T008 写目标不同，可并行；T006 与它们共享无写入面，作为序列首行。
- US4 的 T022/T023/T024/T025/T026 写目标逐一不同，可并行；T027 收口镜像与副本再生成。
- 其余行共享同一文件或同一 `[green:]` 认领点，按行序串行。

---

## Parallel Example: User Story 4

```bash
# Launch the five US4 wiring rows together (distinct write targets):
Task: "Add one entry pointer bullet to skills/external/create-skills/SKILL.md"
Task: "Add one trailing entry pointer sentence to skills/external/improve-skills/references/constraint-placement.md"
Task: "Add one entry pointer bullet to templates/commands/skills.md"
Task: "Add one entry pointer bullet to templates/commands/instructions.md"
Task: "Register three rows in shared/definitions/framework-map.md"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: 两个 P1 故事（US1 + US2）。US1 单独只是定义、没有可执行指导；US2 单独没有可解析的 owner 指针可指——二者共同构成一次可用增量（定义 + 指导）。US4 虽为 P1，但其 fresh-init / resolver / framework-map 断言消费完整三文档集，须待 US3（P2）。US5 是边界面（P2），Polish 是收口。

1. Complete Phase 1: Setup（证据落点、容器与 109 基线、覆盖基线核读）。
2. Complete Phase 2: Foundational（三个守卫模块 + 红跑捕获）。
3. Complete US1 + US2，各自通过检查点。
4. **STOP and VALIDATE**: 按 SC-001 / SC-002 / SC-003 的独立测试标准验证 MVP。
5. 交付 US3 → US4 → US5 → Polish。

### Incremental Delivery

1. Setup + Foundational → 守卫与红跑证据就绪。
2. US1 → 唯一 owner 定义 + 变异演练。
3. US2 → 指导页六分支。
4. US3 → 模式集 A–E。
5. US4 → 常驻节、接线、镜像、fresh-init 与容器审计。
6. US5 → 109 侧恰一行互引与包含性验证。
7. Polish → 既有门禁、quickstart 实录、验收输入与 dogfooding 自检。

### Parallel Team Strategy

单执行体（本线执行序列见 § Concurrency reading）。若后续拆并行：US4 的五行按上表 `[P]` 分组；owner、各证据 sink 与镜像 fan-out 永不由两个执行体同时写。

---

## Notes

- **`[green:]` 分区**：44 条全部由验证/收口行认领（T012 二十二条、T016 二条、T019 二条、T029 十二条、T032 三条、T033 二条、T035 一条；T012 的二十二条含 guards C-39），测试编写行不带 `[green:]`；`validate-tasks.py` 的四项 green 检查应零 ERROR；已知 3 条 `green-cross-phase` WARN（guidance-patterns C-21、boundaries C-24/C-25、guards C-37/C-38 晚于同契约低序号条款认领），逐条裁定记录在 `test-evidence/tasks-validator.txt`。
- **测量陷阱**：条款计数单位是行首 `- **C-NN**` 定义行（`grep -c 'C-'` 会误计正文引用，实测 26/16/13/16/22/18）；FR/SC 计数单位是行首定义行（naive `FR-`/`SC-` 命中 51/21）；owner 重复定义扫描按 owner 页声明的计量单位计——闭集表的锚定键单元（层令牌 / 钉形态 / AP-NN——仅此三表；双语概念行 `Pinning（钉住）` 为命名声明、不计数，user adjudication 2026-12-03T12:22Z option (ii)），且按 owner 页声明的表模式判定（仅表头行与声明表头行完全一致的表内键单元计数；他 owner 自有表里的同名词不计数），排除 owner/镜像/dated 记录（散文提及与指针行不计）。
- **变异演练恢复纪律**（T013）：精确反向替换复原，断言恢复字面量计数为 1 且该文件 `git diff` 为空，再重跑取证；MUST NOT 以 `cp` 退出码充当复原证明。
- **门禁绑定引文**（T001/T009）：`notes/red-first-evidence.md` 中绑定门禁的槽位必须逐字引用本文件 GATE-5 行（id + 名称 + 检查命令），不得只写 id。
- **109 包含性纪律**（T030/T032）：只允许恰一条新增互引指针行；其余内容逐字节一致；不得改写既有信号目录、盲区登记或红线；安装副本永不手改。
- **容器审计口径**（T003/T029）：比较单元 = C-41 的冻结清单集（覆盖 FR-019 成员集），允许差异集 = 空集；分类变化按全部非 `generated_at` 行计数。
- **计划外观察（tasks 阶段记录，dated）**：无。tasks 生成阶段未触碰 plan-owned 制品（plan.md / data-model.md / contracts/ / quickstart.md / research.md / feature-ref.md）；其后 analyze 修复回环对 plan-owned 制品的修订不在本 dated 陈述的范围内。