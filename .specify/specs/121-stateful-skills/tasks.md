# Tasks: Stateful Skills — 有状态的技能

**Requirement ID**: 121
**Requirement Key**: `121-stateful-skills`
**Related Feature**: 013 Skills Command（`.specify/features.md:22` 013 行 `Implemented`；本阶段维持生命周期不变，`Implemented → Ready for Review` 属 `/speckit.review`）
**Input**: Design documents from `.specify/specs/121-stateful-skills/`
**Prerequisites**: plan.md（Technical Context / Constitution Check / T-001 carrier ruling / Mirror Obligations / EP-001…EP-010 / Inherited Blockers）、requirements.md（13 FR / 7 SC / 3 STR / A-01…A-12 / 2 组 clarify 裁决）、research.md（B-1…B-10 / R-1…R-12）、data-model.md（E-1…E-8 / INV-* / Validation Rules）、contracts/ ×5（owner-page C-001…C-012、attribute-declaration C-020…C-030、notice-carrier C-040…C-053、consumer-surfaces C-060…C-066、distribution-guards C-080…C-092，共 57 条款）、quickstart.md（S-0…S-10）、feature-ref.md（WP-1…WP-7）

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" 为 test-mandating 原则——`grep -nE 'MUST|MANDATORY|NON-NEGOTIABLE|Test-First|TDD|Contract-Driven' .specify/constitution.md` 命中 `### IV. Test-First & Contract-Driven Implementation`；本特性为文档/提示框架类（template-only）——交付面是 owner 页、frontmatter 属性、probe 注册表两行、指针接线与守卫，测试形态 = 结构契约测试（内容/标题/声明形状/镜像一致性断言）与 fresh-init 集成测试，按 Principle VII 的 "Template-only features" 条款承接（plan.md § Constitution Check 记 IV 为 `Partial (justified)`，见 plan.md § Complexity Tracking），不冒充运行时单元测试。）

**Tests**: 红先证据的唯一落点 `.specify/specs/121-stateful-skills/notes/red-first-evidence.md`（每支红先测试组一条：红跑发生时刻的逐字命令、真实输出、退出码与失败清单；绑定门禁时逐字引用本文件 GATE-5 行——id + 名称 + 检查命令）。失败测试名集的捕获与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本文件只给路径与命令、不复述其形式。测试执行唯一入口 `bash scripts/bash/run-tests.sh`；解释器解析见 § Environment Prerequisites。迁移/回归例外不适用：五个守卫模块对尚不存在的制品断言，全部为新行为契约测试、严格红先；**模块内逆样本腿除外**——它们拷贝落盘后的真实文件做变异（弄坏→红、复原→绿），对象是测试自身而非生产制品，自首跑即为绿，不构成 red-first 声称；其灵敏度由 SC-001 变异演练（T014）、演练四象限（T026）与各绿点行取证。

**Organization**: 按用户故事组织——US1（owner 页单一定义，P1）、US2（创建/优化/合并时判定与登记属性，P1）、US3（执行末尾状态同步提示，P1）、US4（概念随既有分发面到达下游，P2）；Setup 建立证据落点与冻结基线，Foundational 先落夹具与五个守卫模块并红跑，Polish 收口既有门禁、quickstart 与验收输入。

**Concurrency reading**: requested=1; effective=not_evaluated; effective_reason=`dependency-edge` — 本阶段可表示单元集：U1 前提重测与基线核验 → U2 tasks.md 写出 → U3 结构校验与取证 → U4 注册表登记与 wrap-up 记录；每个后继消费前驱的落盘输出，故以依赖边串行（condition-bound 码 `dependency-edge`，owner: `shared/declarations/facts/serial-reason.yaml`；读数三元组 owner: `shared/declarations/facts/effective-concurrency.yaml`；未记录派发区间，`effective` 取字面量 `not_evaluated`，决不填数字）。

## Definition of Done (DoD)

- DoD-1: 全部任务行为 `[X]`；若出现 `[~]`，其理由逐条记录在 `.specify/specs/121-stateful-skills/test-evidence/verification-input.md` 的 `deferred_tasks=`。
- DoD-2: 交付面齐备——owner 页 `shared/definitions/stateful-skill-definitions.md`（含 `## State-Sync Notice at Execution End` 节与 standalone 块模板、双语消歧六近邻、`## Anchored Definition Counting Unit` 节）与 `.specify/shared/` 镜像逐字节一致；probe 注册表 1 handler + 1 binding 行且 `compile-embeds --check` 87 单元零漂移；三创作面 + `run-skills` + 两份质量清单 + `skill-anatomy.md` + `creation-playbook.md` + `templates/skills-template.md`（frontmatter 注释与 `## Feedback` 纯指针）+ `templates/commands/skills.md`（+ 每工具副本）+ `shared/definitions/framework-map.md` 登记行全部落盘；五个守卫模块与 `tests/fixtures/stateful-skills/` 齐备。
- DoD-3: 57 条契约条款逐条恰认领一次并在其绿点行转绿（§ Clause Coverage & Green Partition）；每个新检查带逆样本腿（弄坏→红、复原→绿）；SC-001 变异演练与四象限演练记录留存于 `test-evidence/`。
- DoD-4: 零新增机制——容器审计对 FR-012 封闭成员集逐项证明新增数 = 0（比较单元与基线归 C-092；允许差异集为空）；被触达 `SKILL.md` 形状门 exit 0；不新增/不扩宽扫描器；无 instructions 常驻节（A-08）。
- DoD-5: 分发一致——本特性触达的每个镜像对逐字节一致且镜像引擎相对实现入口基线零新增漂移；`regen-command-copies.py --check` rc 0；fresh-init 夹具两腿（安装 + 逆样本）绿。
- DoD-6: SC-001…SC-007 在 `test-evidence/verification-input.md` 逐条记录状态、命令与证据指针；`final` 路径判据（SC-001…SC-004）记 `pass` 并带 smoke 记录；本特性 red-first 声称由 `verification.md` 的完整 red-run 块支撑（GATE-5）。
- DoD-7: docs-sync 评估已记录（本特性不改 `docs/`；`docs/` 内容建设属 Out of Scope，仅做评估）。

**DoD Status**: pending

## Completion Gate

- GATE-1: 任务文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/121-stateful-skills/tasks.md` exit 0（0 error；WARN 逐条裁定见 § Notes，运行读数记录在 `test-evidence/tasks-validator.txt`）。
- GATE-2: 跨产物一致 — check: `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/121-stateful-skills --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/tasks-pre-analyze.txt`）。
- GATE-3: FR / SC / 条款覆盖 — check: 本文件 § Requirement Coverage Map 覆盖 13 条 FR 与 7 条 SC；§ Clause Coverage & Green Partition 的 57 条逐条恰认领一次；`python3 scripts/python/account-clause-coverage.py .specify/specs/121-stateful-skills` 的 `UNCOVERED: ` 名字集（剥去前缀）相对 `coverage-baseline.txt`（`LC_ALL=C comm -13`，两文件 `#` 头行均排除）为空，且 `UNCOVERED-FR:` 行计数 = 0（语料的 `clause-unparsable` 基线伴生量不属本特性增量，按基线差值判读）。
- GATE-4: final 路径成功判据 + smoke 记录 — check: `verification.md` 中每条 `**Path**` 为 `final` 的判据（SC-001…SC-004）均有 `SC-NNN_status=pass` 行（记录载体，不得只在 bullet 中内嵌），且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备；随后运行 `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/121-stateful-skills` 并以 verdict=`accept`（exit 0）为准（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates + § Closure Verdict；本行只给检查，不复制 schema）。
- GATE-5: 红跑记录完整且有效 — check: 对 `.specify/specs/121-stateful-skills/verification.md`: (A) 单次块扫描 `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/121-stateful-skills/verification.md` exit 0（每个 `## Red-run record — ` 块恰含五键各一次、无块外键、至少一块）；(B) `grep -cE '^red_run_exit_code='` 与 `grep -cE '^red_run_exit_code=[1-9][0-9]*$'` 计数相等；(C) `grep -cE '^red_run_failing_count='` 与 `grep -cE '^red_run_failing_count=[1-9][0-9]*$'` 计数相等；(D) 每条 `grep -oE '^red_run_evidence_path=.*'` 的值指向存在且非空的文件；(E) `grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等（命令值非空）；随后 RUN→READ 确认失败名条目数与计数相等（或 `none reported:` 哨兵 + 依据）、每条 red-first 声称引用的标签存在且覆盖同一测试集合，并在失败时点名缺失或无效要素；缺失或无效即本项失败并阻断收口（条件集 owner：`shared/workflow/acceptance-hardening.md` § Verification Vocabulary；本行只给检查，不复制 schema）。
- GATE-6: 分发与零新增机制 — check: `python3 .specify/scripts/python/sync-mirrors.py --check` 相对 T002 冻结基线无新增漂移，且 plan.md § Mirror Obligations 的每对被触达文件 `cmp` 相同；`python3 scripts/python/regen-command-copies.py --check` rc 0；`python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check` 87 units zero drift；`--action probes --validate` 131 objects、`--action handlers --validate` 13 handlers / 60 bindings；`python3 skills/external/improve-skills/scripts/skill-shape.py` 对四个被触达 `SKILL.md`（create-skills / improve-skills / merge-skills / run-skills）逐一 exit 0；容器审计允许差异集为空（T031，FR-012 成员集）；被触达既有守卫经唯一入口定向重跑并按基线相对判据收口（`--names-out` + `comm -13`，零新增失败名；绝不要求绝对全绿；T032）。
- GATE-7: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/121-stateful-skills/tasks.md` 返回 0。

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-12-04；affected: 全部引擎行与守卫行。
- pytest（经唯一测试入口）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/contract/test_feedback_step_reference_form.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc 1；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_feedback_step_reference_form.py --collect-only -q` → `273 tests collected in 0.05s`，rc 0 @ 2026-12-04；affected: 全部测试执行行（T010、T013、T020、T025、T026、T030、T031、T032、T035）。实现阶段 MUST 按 runner 的解释器阶梯解析出带 pytest 的解释器（本 worktree 实测 `SPECKIT_PYTHON=/usr/local/bin/python3`）；若仍不可得，测试行保持阻塞并如实上报，MUST NOT 声称绿。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-12-04；affected: 镜像、副本再生成、路径级 diff、容器审计与证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有 CLI，无构建、无拉取、无网络、无守护进程 @ 2026-12-04；affected: none。

完整探针转录：`test-evidence/tasks-env-probe.txt`。**A13 boundary**（owner: `shared/workflow/acceptance-hardening.md` § Gates）：本小节只记录 task-generation 探针结论；planning-time 前提归 plan.md § Execution Premises（EP-001…EP-010），同一事实不在此复述。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。本文件的 `[P]` 只出现在 Setup 的基线捕获行、Foundational 的五个守卫模块行、US2 的四行创作面编辑与 US3/US4 的互不重叠编辑行。
- **[Story]**: 用户故事标签（`[US1]`…`[US4]`），只出现在用户故事阶段的任务行；Setup / Foundational / Polish 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。57 条分区见 § Clause Coverage & Green Partition（每条恰一行认领，同契约内按条款序号单调）。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `test-evidence/verification-input.md` 的 `deferred_tasks=`）。

## Path Conventions

- **框架源（编辑面）**: `shared/definitions/`（owner 页新建、probe 注册表两行、framework-map 一行）、`skills/external/create-skills/|improve-skills/|merge-skills/`、`skills/internal/run-skills/`、`templates/skills-template.md`、`templates/commands/skills.md`、`tests/`（五个新守卫 + `tests/fixtures/stateful-skills/` 夹具）。
- **生成面（MUST NOT 手改）**: `.specify/shared/**`、`.specify/templates/**`、`.specify/skills/**`（由 `sync-mirrors.py` 投影）；60 个技能 `## Wrap-up` 与 27 个命令模板编译面（由 `probe-utils.py --action compile-embeds` 再生成）；每工具命令副本（由 `regen-command-copies.py` 再生成；`.specify/templates/commands/` 已退役，MUST NOT 重建）。
- **证据落点（本特性）**: `.specify/specs/121-stateful-skills/notes/` 下的 `red-first-evidence.md`、`pre-change-measurements.md`、`quickstart-run.md`；`test-evidence/` 下的各证据文件与 `container-baseline-<entry-sha>.txt`；`coverage-baseline.txt`（tasks 生成时已冻结）。
- **只读面（零修改）**: `.specify/specs/121-stateful-skills/{requirements.md,plan.md,data-model.md,quickstart.md,research.md,feature-ref.md}`（plan-owned；契约仅在锁定的 citation 修复后在实现阶段零修改）；`docs/`（不在本特性交付面）。
- **共享写入面（串行）**: 各证据 sink 与本 `tasks.md`——同一文件永不由两行并行写。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T011, T013 | FR-006 | T011, T013 | FR-011 | T012, T019, T024, T027, T029, T030 |
| FR-002 | T011, T013, T014 | FR-007 | T011, T015, T016, T017, T018, T020 | FR-012 | T031, T035 |
| FR-003 | T011, T013 | FR-008 | T004, T011, T021, T022, T023, T024, T025, T026 | FR-013 | T011, T031 |
| FR-004 | T011, T013 | FR-009 | T015, T016, T017, T018, T022, T028, T031 | | |
| FR-005 | T011, T013 | FR-010 | T005, T006, T007, T008, T009, T010, T020, T025, T030, T031, T035 | | |

| SC | Rows |
|----|------|
| SC-001 | T013, T014 |
| SC-002 | T015, T016, T017, T020 |
| SC-003 | T025, T026 |
| SC-004 | T002, T012, T019, T024, T029, T030, T033 |
| SC-005 | T002, T008, T031 |
| SC-006 | T011, T014, T031 |
| SC-007 | T031, T035 |

**Process-support rows（反向图同样闭合的显式登记）**: T001 — 建立证据落点与 skeletons；T003 — 核读 GATE-3 的条款覆盖基线（冻结与重读）；T032 — 既有门禁定向重跑（GATE-6）；T034 — quickstart 实录（S-1…S-10 的执行证据）。四行服务本文件的覆盖门禁与证据纪律本身，不归属单一 FR/SC，在此显式登记使 task→requirement 反向图无未映射行。

## Clause Coverage & Green Partition

57 条机器可判定条款逐条恰认领一次（条款解析归 `shared/definitions/contract-clause-definitions.md`；本文件每题条款块含 `引用组: (FR-xxx)` 供覆盖核算消费）。测试编写行（T005…T009）与实现编辑行不携带 `[green:]`；认领落在各阶段末尾的验证行，验证行以 "run … against <测试文件>" 形式把测试文件作为只读目标引用。

| Contract | Clause | Guard / evidence | Green point |
|----------|--------|------------------|-------------|
| `contracts/owner-page.contract.md` | C-001 | `test_stateful_skill_definition.py`（page/self-declaration + 变异腿） | T013 |
| `contracts/owner-page.contract.md` | C-002 | `test_stateful_skill_definition.py`（reference-not-copy legs；边界指针只给路径） | T013 |
| `contracts/owner-page.contract.md` | C-003 | `test_stateful_skill_definition.py`（三问判定 + 三角色夹具判定腿） | T013 |
| `contracts/owner-page.contract.md` | C-004 | `test_stateful_skill_definition.py`（缺省读法与一致性句） | T013 |
| `contracts/owner-page.contract.md` | C-005 | `test_stateful_skill_definition.py`（种类闭集 + 示例落点指针解析） | T013 |
| `contracts/owner-page.contract.md` | C-006 | `test_stateful_skill_definition.py`（包边界 + mechanism-policy 指针） | T013 |
| `contracts/owner-page.contract.md` | C-007 | `test_stateful_skill_definition.py`（四边界 owner 指针解析） | T013 |
| `contracts/owner-page.contract.md` | C-008 | `test_stateful_skill_definition.py`（属性语义节 + 正交声明） | T013 |
| `contracts/owner-page.contract.md` | C-009 | `test_stateful_skill_definition.py`（声明文法节） | T013 |
| `contracts/owner-page.contract.md` | C-010 | `test_stateful_skill_definition.py`（SSOT 问题 + 无统一方案裁决） | T013 |
| `contracts/owner-page.contract.md` | C-011 | `test_stateful_skill_definition.py`（名册 8 成员 + 2 不入册理由） | T013 |
| `contracts/owner-page.contract.md` | C-012 | `test_stateful_skill_surfaces.py`（计数单位节引用 + 种入锚定复制红→复原绿） | T031 |
| `contracts/attribute-declaration.contract.md` | C-020 | `test_stateful_skill_attribute.py`（键/闭合值/缺省） | T020 |
| `contracts/attribute-declaration.contract.md` | C-021 | `test_stateful_skill_attribute.py`（非法值红 + 点名文件） | T020 |
| `contracts/attribute-declaration.contract.md` | C-022 | `test_stateful_skill_attribute.py`（扫描单元排除项） | T020 |
| `contracts/attribute-declaration.contract.md` | C-023 | `test_stateful_skill_attribute.py`（声明的成对成立） | T020 |
| `contracts/attribute-declaration.contract.md` | C-024 | `test_stateful_skill_attribute.py`（行文法 + 标题可解析） | T020 |
| `contracts/attribute-declaration.contract.md` | C-025 | `test_stateful_skill_attribute.py`（声明不扩包） | T020 |
| `contracts/attribute-declaration.contract.md` | C-026 | `test_stateful_skill_attribute.py`（create-skills 义务指针解析） | T020 |
| `contracts/attribute-declaration.contract.md` | C-027 | `test_stateful_skill_attribute.py`（improve-skills 重判义务 + 清单项） | T020 |
| `contracts/attribute-declaration.contract.md` | C-028 | `test_stateful_skill_attribute.py`（merge-skills 义务指针） | T020 |
| `contracts/attribute-declaration.contract.md` | C-029 | `test_stateful_skill_attribute.py`（四处 frontmatter 面指针登记） | T020 |
| `contracts/attribute-declaration.contract.md` | C-030 | `test_stateful_skill_attribute.py`（模板注释 + 脚手架渲染默认无状态） | T020 |
| `contracts/notice-carrier.contract.md` | C-040 | `test_stateful_skill_notice.py`（STR-002 guard copy 钉住 + owner 页字面量恰两次（规则行 + 块模板）；值权威归 owner 页） | T025 |
| `contracts/notice-carrier.contract.md` | C-041 | `test_stateful_skill_notice.py`（触发谓词合取） | T025 |
| `contracts/notice-carrier.contract.md` | C-042 | `test_stateful_skill_notice.py`（恰一行 / 零行） | T025 |
| `contracts/notice-carrier.contract.md` | C-043 | `test_stateful_skill_notice.py`（注册表两行 + 60 技能面渲染行 + 命令面零行） | T025 |
| `contracts/notice-carrier.contract.md` | C-044 | `test_stateful_skill_notice.py`（compile-embeds --check 零漂移；手改即漂移） | T025 |
| `contracts/notice-carrier.contract.md` | C-045 | `test_stateful_skill_notice.py`（standalone 块模板 vs 夹具规范化比对） | T025 |
| `contracts/notice-carrier.contract.md` | C-046 | `test_stateful_skill_notice.py`（禁令清单在场） | T025 |
| `contracts/notice-carrier.contract.md` | C-047 | `test_stateful_skill_notice.py`（四格载体矩阵 + 双向门互斥 + 第四格非合规） | T025 |
| `contracts/notice-carrier.contract.md` | C-048 | `test_stateful_skill_notice.py`（run-skills 转述义务指针） | T025 |
| `contracts/notice-carrier.contract.md` | C-049 | `test_stateful_skill_notice.py`（owner 节标题 = 注册表 action；节内规则齐备） | T025 |
| `contracts/notice-carrier.contract.md` | C-050 | `test-evidence/stateful-notice-drill.md`（四象限演练记录） | T026 |
| `contracts/notice-carrier.contract.md` | C-051 | `test_stateful_skill_notice.py`（接线 delta 恰两行 + 一次重编译 + 一节） | T026 |
| `contracts/notice-carrier.contract.md` | C-052 | `test_stateful_skill_notice.py` + `test_feedback_step_reference_form.py`（节 ≤2500 B；order=70 相对序） | T026 |
| `contracts/notice-carrier.contract.md` | C-053 | `test_stateful_skill_notice.py`（模板 Feedback 纯指针；无字面量/禁令） | T026 |
| `contracts/consumer-surfaces.contract.md` | C-060 | `test_stateful_skill_surfaces.py`（8 成员名册义务指针） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-061 | `test_stateful_skill_surfaces.py`（不入册两判定与理由） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-062 | `test_stateful_skill_surfaces.py`（形状门夹具腿：判定不变） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-063 | `test_stateful_skill_surfaces.py`（命令模板入口指针） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-064 | `test_stateful_skill_surfaces.py`（全指针解析 + 死指针逆样本） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-065 | `test_stateful_skill_surfaces.py` + `regen-command-copies.py --check`（副本一致） | T031 |
| `contracts/consumer-surfaces.contract.md` | C-066 | 五模块 `pytestmark` + 只读性 + 唯一入口（T035 冒烟取证） | T031 |
| `contracts/distribution-guards.contract.md` | C-080 | `sync-mirrors.py --check` + 每对 `cmp`（T029 收口） | T029 |
| `contracts/distribution-guards.contract.md` | C-081 | `compile-embeds --check` zero drift（再生成非手改） | T029 |
| `contracts/distribution-guards.contract.md` | C-082 | `regen-command-copies.py --check` rc 0（33 模板范围） | T029 |
| `contracts/distribution-guards.contract.md` | C-083 | `framework-map.md` 登记行 + `cmp`（T029 收口） | T029 |
| `contracts/distribution-guards.contract.md` | C-084 | `tests/integration/test_stateful_skill_fresh_init.py`（两腿） | T030 |
| `contracts/distribution-guards.contract.md` | C-085 | `test_stateful_skill_surfaces.py`（词汇表词条指针化，auto/proposed） | T031 |
| `contracts/distribution-guards.contract.md` | C-086 | `test_stateful_skill_surfaces.py`（Feature 013 绑定行 + 状态保持） | T031 |
| `contracts/distribution-guards.contract.md` | C-087 | `test_stateful_skill_surfaces.py`（五守卫清单 + 逆样本在场） | T031 |
| `contracts/distribution-guards.contract.md` | C-088 | `test_stateful_skill_surfaces.py`（属性扫描单元合法；排除项） | T031 |
| `contracts/distribution-guards.contract.md` | C-089 | `test_stateful_skill_surfaces.py`（STR-001/002/003 一致钉住） | T031 |
| `contracts/distribution-guards.contract.md` | C-090 | `test_stateful_skill_surfaces.py`（指针清单覆盖全交付面） | T031 |
| `contracts/distribution-guards.contract.md` | C-091 | `test_stateful_skill_surfaces.py`（第二份定义计数 = 0 + 种入逆样本） | T031 |
| `contracts/distribution-guards.contract.md` | C-092 | `test_stateful_skill_surfaces.py`（容器审计：FR-012 逐项零新增；允许差异空） | T031 |

## Measured Premises (re-measured at generation time 2026-12-04, HEAD 5bcc053f2)

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC / STR） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' requirements.md`；同法 `SC-`；STR 为 `grep -cE '^\| .STR-[0-9]+' requirements.md` | **13 / 7 / 3**。**陷阱形**：`grep -c 'FR-'` 得 **52**、`grep -c 'SC-'` 得 **21**（正文引用与追溯行）；计量单位是行首定义行 |
| 契约条款数（逐文件） | `grep -cE '^## C-[0-9]{3}' contracts/*.md` | owner-page **12**（C-001…C-012）/ attribute **11**（C-020…C-030）/ notice **14**（C-040…C-053）/ consumer **7**（C-060…C-066）/ distribution **13**（C-080…C-092）；合计 **57**。**陷阱形**：`grep -c 'C-'` 得 17 / 15 / 21 / 13 / 16（正文交叉引用）；计量单位是行首条款标题行 |
| 用户故事数 | `grep -cE '^### User Story [0-9]+' requirements.md` | **4**（US1/US2/US3 为 P1；US4 为 P2） |
| 技能分发面计数 | `find skills -name SKILL.md \| wc -l`；`grep -rl "AUTO-GENERATED by probe-utils.py" skills --include=SKILL.md \| wc -l`；`ls templates/commands/*.md \| wc -l`；`grep -l "AUTO-GENERATED by probe-utils.py" templates/commands/*.md \| wc -l` | `SKILL.md` **61** / 带编译面 **60**（`skills/internal/manage-anchor/SKILL.md` 无最终小节，C-047 第四格）；命令模板 **33** / 带编译面 **27**；编译单元 **87**（`compile-embeds --check`） |
| 现役技能面最大 Wrap-up 节 | 脚本度量各 `## Wrap-up` 节字节（逻辑见 `tests/contract/test_feedback_step_reference_form.py`） | 最大 **2264 B**（`skills/external/humanize-conclusion/SKILL.md`）；上限 `MAX_SECTION_BYTES = 2500`（`tests/contract/test_feedback_step_reference_form.py:43`） |
| `stateful` 键占用 | `grep -rn 'stateful' shared/definitions/ templates/ skills/` | **0 个 frontmatter 键**；2 处无关散文（`skills/external/improve-skills/references/hardening-examples.md:41,92` 的 "stateful controls"） |
| `run-skills` 实路径 | `ls skills/internal/run-skills/SKILL.md` | 存在（`internal`，非 `external`；requirements 证据锚一致） |
| framework-map 插入锚 | `grep -n 'Pinning methodology' shared/definitions/framework-map.md` | **L65** 为本特性之前最后一个 definitions 族行；新行紧随其后（C-083） |
| 词汇表词条 | `grep -n 'Stateful Skill' .specify/glossary.md` | **L213**，`auto` / `proposed`，含义指针化（C-085；只核验不改写） |
| Feature 绑定 | `grep -n '^| 013' .specify/features.md`；`grep -n '121-stateful-skills' .specify/features/013-skills-command.md` | 索引 **L22** 行 `Implemented`；013 详情 **L121** Related Specifications 首条即本规格（C-086） |
| 镜像 / 副本基线 | `python3 .specify/scripts/python/sync-mirrors.py --check`；`python3 scripts/python/regen-command-copies.py --check` | 镜像 rc **0**（templates **23** / skills-external **475** / skills-internal **140** / agents **20** / scripts **137** / shared **137** 零漂移；`scripts` 对含 6 个投影文件，按 `mirror == project(source)` 判定并各自命名 kind，其余文件逐字节一致）；副本 rc **0**（`OK: all per-tool command copies match the source templates.`） |
| probe 注册表基线 | `python3 .specify/scripts/python/probe-utils.py --action probes --validate`；同 `--action handlers --validate` | `11 classes, 131 internal + 0 external objects` rc 0；`Handler binding valid: 12 handlers, 59 bindings` rc 0 → 实现后期望 13 / 60 |
| 编译面基线 | `python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check` | `87 units, zero drift` rc 0 |
| 条款与 FR 可核算性 | `python3 scripts/python/account-clause-coverage.py .specify/specs/121-stateful-skills`（citation 修复后） | 本规格 57 条条款全部可解析；`FR claimed: 13`（13/13，citation group 修复于本阶段，见 § Notes）；语料 `named-unparseable 111` 与 `clause-unparsable` 为基线伴生量，按差值判读 |
| 覆盖基线冻结 | `python3 scripts/python/account-clause-coverage.py .specify/specs/121-stateful-skills --freeze > .specify/specs/121-stateful-skills/coverage-baseline.txt` | **787 行 / 785 名字**，`base-sha: 5bcc053f2c80`；本文件 57 条认领须使相对基线的 UNCOVERED 增量为空 |
| 测试入口与解释器 | 见 § Environment Prerequisites | 默认阶梯 rc 1（`no interpreter with pytest found`）；pinned 解释器 collect 273、`Python 3.11.11` |

## Feature Integration Review

- **Review performed at generation (2026-12-04)**: `.specify/features.md:22` 013 行保持 `Implemented`；`.specify/features/013-skills-command.md:121` Related Specifications 已登记本规格。任务分解未暴露新 Feature、未使任何既有 Feature 失效、无合并/拆分；`/speckit.tasks` 的状态义务是 "Maintain `Planned`"，本线为 evolution spec（无独立 Feature 状态行），父 Feature 状态保持 `Implemented` 不回退。索引行与详情的 Last Updated 追加本阶段（tasks）事实一行，状态不变。
- **Glossary**: 本阶段不新增词条——`Stateful Skill (有状态的技能)` 已在 requirements 阶段以 `auto` / `proposed` 登记且指针化（`.specify/glossary.md:213`），实现只核验（T031 的 glossary 腿），无 glossary 编辑。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立运行时证据落点与实现入口基线，使 Foundational 的红跑与故事期验证都有确定的写入点。

- [X] T001 Create the runtime-evidence landing points under `.specify/specs/121-stateful-skills/notes/` — `red-first-evidence.md`（每个计划红先测试组一槽：owner 面 / 属性与声明 / 提示载体 / 感知面与计数 / fresh-init / 容器审计；每槽记录红跑发生时刻的完整捕获，键集按 owner `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 的 schema（见 GATE-5），不复述 schema）、`pre-change-measurements.md` 与 `quickstart-run.md` 的空骨架。
- [X] T002 [P] [blockedBy: T001] Capture the pre-change side of every diff premise at implement entry in `.specify/specs/121-stateful-skills/notes/pre-change-measurements.md` — implement 起始提交（`git rev-parse HEAD`）、镜像基线（`python3 .specify/scripts/python/sync-mirrors.py --check` 的逐对文件数）、`python3 scripts/python/regen-command-copies.py --check` rc 0、`probe-utils.py --action probes --validate` / `--action handlers --validate` / `--action compile-embeds --check` 三条读数、`skills/` + `.specify/skills/` 的 `SKILL.md` 计数与 frontmatter `stateful` 占用（应为 0）、wrap-up 最大节字节、framework-map 插入锚行、glossary 词条行、Feature 013 索引与详情行——每行带命令、读数与 ISO 日期；同批把容器审计比较单元（实现入口树）`git ls-tree -r --name-only $(git rev-parse HEAD)` 冻结到 `.specify/specs/121-stateful-skills/test-evidence/container-baseline-<entry-sha>.txt`（C-092），并把既有扫描器集（封闭三成员：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json`、`python3 .specify/scripts/python/surface-interface-check.py --action check --repo .`、`python3 .specify/scripts/python/script-interface-check.py --root .`）的命令、逐条比较单元输出（比较单元按 SC-005 逐扫描器定义）与 ISO 日期冻结到 `test-evidence/scanner-baseline.txt`（SC-005）；失败测试名集基线不在此捕获，其路径与比较形式归 `/speckit.implement` 的 `**Test runs**` owner（FR-011, FR-012; SC-004, SC-005; C-080, C-092）。
- [X] T003 [blockedBy: T002] Verify the frozen clause coverage baseline `.specify/specs/121-stateful-skills/coverage-baseline.txt`（tasks 生成时冻结；本 lane 只核读，不作 SC 声称）— re-run `python3 scripts/python/account-clause-coverage.py .specify/specs/121-stateful-skills --freeze > <scratch>`，与冻结文件比较时排除两文件各自的 `#` 头行（其中 `base-sha` 行嵌入当次 HEAD，永不与冻结值相等），把命令、读数与日期追加到 `notes/pre-change-measurements.md`；实现预检按 `/speckit.implement` 的 `**Test runs**` owner 重新捕获并分类任何差异——MUST NOT 伪造空基线（GATE-3）。

**Checkpoint**: 证据落点存在；实现入口的镜像、副本、注册表、编译面、计数与容器基线全部冻结。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 夹具与五个守卫模块是本特性全部故事的红先被测对象；任何故事实现不得先于它们存在并转红。

**CRITICAL**: 本阶段完成前，任何用户故事不得开始。

- [X] T004 Author the shared fixtures `tests/fixtures/stateful-skills/` — `stateful-skill/SKILL.md`（frontmatter `stateful: true`；恰一节 `## State Declaration`，行文法 `- \`<kind-id>\` — written at: § <标题文本>`，标题指向本文件内既有工作流标题；`## Feedback` 节携带 C-053 形态的纯 state-sync 指针；正文携带 standalone 反向 runtime-mode 门自包含块，含字面量 [[STR-002]] 与禁令；工作流含「命中写入点」`§ Record Attempt` 与「未命中」两剧本路径）与 `stateless-skill/SKILL.md`（无 `stateful` 键、无声明、普通 `## Feedback`，含「有状态样写入」与「无写入」两剧本路径，并描述 wrap-up 框架簿记以驱动三问判定的簿记腿）；夹具留在分发扫描单元之外（C-022），是四象限演练（quickstart S-9）与三问判定腿（C-003）的唯一载体（FR-008, FR-010; C-003, C-045, C-047）。
- [X] T005 [P] [blockedBy: T004] Author the structural guard `tests/contract/test_stateful_skill_definition.py` — one positive assertion plus one delete/weaken mutation leg per owner-page face（C-001…C-012 的条款面；变异腿在 `tmp_path` 副本上：删/弱化一面 → 红、精确复原 → 绿；形态 see `tests/contract/test_pinning_owner_page.py`）、三角色判定腿（有状态夹具 ⇒ 有状态、无状态夹具 ⇒ 无状态、簿记腿 ⇒ 无状态；判定程序按 owner 页文本表达，测试侧只做确定性断言）、四类 store 边界与六近邻消歧的指针解析腿（FR-001…FR-006, FR-007, FR-010, FR-013; C-001…C-012）。
- [X] T006 [P] [blockedBy: T004] Author the structural guard `tests/contract/test_stateful_skill_attribute.py` — 分发扫描单元（`skills/` + `.specify/skills/`；排除 `.specify/.tmp/`（read-only）、`.specify/archive/`（read-only）与 worktree 副本）行级 frontmatter 扫掠（INV-A2：只认原始文本 `true`/`false` 或键缺席）；声明成对成立（INV-D1/INV-D2）与行文法（C-024，含标题可解析、成员闭集、无重复），正向成对腿以 `tests/fixtures/stateful-skills/` 夹具对承载（`stateful-skill` 成对成立、`stateless-skill` 缺省不携带；夹具在扫描单元之外）；非法值逆样本夹具（`stateful: maybe`、空值 `stateful:`、重复键、`"true"`、`1`、`True` → 红并点名文件，复原 → 绿）；三创作面义务指针断言（create-skills Step 2/3/6/8、两份质量清单、skill-anatomy § Optional Frontmatter、creation-playbook § Completion report content、improve-skills Workflow、merge-skills § 8）；脚手架默认（模板注释登记可选键、渲染产物无活动键）——全部只以指针引用 owner 页，不复述闭集或默认值（FR-007, FR-010; C-020…C-030）。
- [X] T007 [P] [blockedBy: T004] Author the structural guard `tests/contract/test_stateful_skill_notice.py` — 从 `requirements.md` § Shared Strings 解析 STR-001/002/003（guard copy；值权威归 owner 页，C-040）；owner 页提示节携带字面量恰两次（规范性规则行一次 + standalone 块模板内一次，C-040）；注册表两行（`h-state-sync-notice` agent handler：action=`State-Sync Notice at Execution End`、order=`70`、behavior_owner；binding `@point:wrap-up` / `skills`）；编译面（每个携带 `## Wrap-up` 的技能面渲染出 `State Sync Notice — …` 行、序位在 closeout 之后；命令面零行）与 `compile-embeds --check` 零漂移；standalone 块模板 vs 夹具副本的规范化比对（反向门、字面量、禁令；漂移 → 红；该块按测试钉住的字面量（合法重复 #2）承接，owner 变更即红）；模板 Feedback 纯指针（无字面量与禁令清单）；逆样本（删字面量 → 红、删注册表行 → 红、手改 wrap-up → 漂移红、复原 → 绿）；节 ≤ 2500 B 与 order=70 相对序（FR-008, FR-010; C-040…C-053）。
- [X] T008 [P] [blockedBy: T004] Author the structural guard `tests/contract/test_stateful_skill_surfaces.py` — 8 成员名册「文件 → 期望指针字面量」清单逐项解析（C-060 CS-1 以 Step 2 / Step 3 / Step 6 / Step 8 逐 Step 断言，含 Step 3 的声明与 standalone 块写入义务，F-46）；owner 页名册两不入册理由；形状门夹具腿（含合规 `## State Declaration` 的夹具经 `skills/external/improve-skills/scripts/skill-shape.py` 判定与无声明版本一致；不新增 frontmatter 规则）；命令模板入口指针 + 每工具副本在场；词汇表词条指针化（`auto` / `proposed`，不复述闭集/默认值）；Feature 013 绑定行与状态保持；STR 三值一致钉住；属性扫描单元合法性（无被判定路径落在 `.specify/.tmp/`（read-only）、`.specify/archive/`（read-only）、worktree 副本下）；第二份功能定义计数 = 0（计量单位按 owner 页 `## Anchored Definition Counting Unit`）与「种入一份锚定复制 → 红、删除 → 绿」逆样本；死指针逆样本；五守卫清单 + 逆样本在场；容器审计（FR-012 成员集唯一枚举；比较单元 = `git ls-tree -r --name-only` 差集 vs 实现入口基线（T002 冻结的 `container-baseline-<entry-sha>.txt`）；分类谓词按 FR-012 成员定义在本守卫落定；允许差异集 = 空）（FR-009, FR-010, FR-011, FR-012, FR-013; C-060…C-066, C-085…C-092）。
- [X] T009 [P] [blockedBy: T004] Author the integration guard `tests/integration/test_stateful_skill_fresh_init.py` — 先例 `tests/integration/test_pinning_fresh_init.py`（monkeypatch `specify_cli.get_resource_path` → 仓库根；`copy_local_templates`）：安装后 `.specify/shared/definitions/stateful-skill-definitions.md` 存在且与源按 `rewrite_paths` 投影后逐字节一致、`.specify/templates/skills-template.md` 携带可选键注释、`.specify/skills/create-skills/references/skill-anatomy.md` 携带可解析键指针、`.specify/skills/create-skills/references/skill-creation-quality-checklist.md` 携带状态性检查项指针、`.specify/skills/improve-skills/references/skill-quality-checklist.md` 携带状态性检查项指针；逆样本：从夹具树移除 owner 页 → 腿转红、复原 → 绿（FR-010, FR-011; C-084）。
- [X] T010 [blockedBy: T005,T006,T007,T008,T009] Run the five new modules through the single entry（见 § Environment Prerequisites）before any story implementation — 先断言收集非零，再运行 `tests/contract/test_stateful_skill_definition.py` `tests/contract/test_stateful_skill_attribute.py` `tests/contract/test_stateful_skill_notice.py` `tests/contract/test_stateful_skill_surfaces.py` `tests/integration/test_stateful_skill_fresh_init.py`；expect the artifact assertions RED；capture full stdout/stderr and exit status to `.specify/specs/121-stateful-skills/test-evidence/red-first-guard-run.txt`，并在同一时刻把红跑记录（键集按 owner schema，见 GATE-5）写入 `notes/red-first-evidence.md` 的本特性带标签 red-run 块（label + STR-001…STR-003，证据路径指向该捕获文件）——执行时捕获，MUST NOT 事后补写（FR-010; DoD-6, GATE-5）。

**Checkpoint**: 夹具与五个守卫模块存在且按预期转红，红跑记录（owner schema 的键集）已按执行时捕获留档。

---

## Phase 3: User Story 1 - 打开一页即可判定「有状态的技能」是什么、状态包含什么 (Priority: P1) 🎯 MVP

**Goal**: `shared/definitions/stateful-skill-definitions.md` 承载唯一一份可判定的定义：三问判定、状态种类闭集（feedback 条目 / 学习到的知识 / 记住的记忆）、状态/包边界与四类 store 边界、SSOT 问题与「无统一方案」裁决、`stateful` 属性与状态声明文法、执行末尾提示节（字面量 + 触发 + 禁令 + standalone 块模板）、8 成员封闭名册与 2 个不入册理由、六近邻消歧、双语形态与锚定定义计量单位；其他表面只以路径 + 节锚指向本页。

**Independent Test**: 对 owner 页跑结构契约测试：声明的全部事实面齐备且为可判定规则；用有状态/无状态/簿记三份夹具执行判定程序得到确定且相反的结论；对每个必备面做删除或弱化变异，守卫转红，复原转绿（SC-001 / SC-006 的指针腿）。

### Implementation for User Story 1

- [X] T011 [US1] [blockedBy: T010] Author the owner page `shared/definitions/stateful-skill-definitions.md` — 固定节序（R-1）：`# Stateful Skill（有状态的技能） — Owner Page`（开头自声明拥有的 (a)–(h) 事实面）→ `## Definition & Three-Question Test` → `## State Kinds (Closed Set)`（三成员各带一句可判定含义与示例落点指针）→ `## State vs Skill Package` → `## Boundaries with Existing Stores`（四行逐路径引用既有 owner）→ `## The SSOT Problem & No Unified Solution` → `## Statefulness Attribute`（键 `stateful`、闭合两值、缺省无状态、非法取值、与 classification 正交）→ `## State Declaration`（`## State Declaration` 节与 `- \`<kind-id>\` — written at: § <标题文本>` 行文法）→ `## State-Sync Notice at Execution End`（字面量 [[STR-002]] 恰两次（规则行 + standalone 块模板，C-040）、触发谓词合取、恰一行、五禁令（与 FR-008 同数）、standalone 反向门自包含块模板）→ `## Perceived Flow Roster (Closed)`（CS-1…CS-8 + coaching-skills 与命令面两不入册理由）→ `## Terminology Disambiguation`（六近邻，双语形态）→ `## Anchored Definition Counting Unit`（计量单位、排除清单、计数 = 0）（FR-001…FR-007, FR-008, FR-009, FR-013; C-001…C-012）。
- [X] T012 [US1] [blockedBy: T011] Mirror the US1 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 基线无新增漂移）；`cmp shared/definitions/stateful-skill-definitions.md .specify/shared/definitions/stateful-skill-definitions.md` → identical；记录输出（FR-011; C-080 partial — 完整认领在 T029）。
- [X] T013 [US1] [blockedBy: T012] Run the US1 verification through the single entry（见 § Environment Prerequisites）against `tests/contract/test_stateful_skill_definition.py`（全部 owner 面 + 判定腿 + 变异腿）；record the turning-green readings in `notes/red-first-evidence.md` and `test-evidence/us1-green.txt`。 [green: contracts/owner-page.contract.md#C-001] [green: contracts/owner-page.contract.md#C-002] [green: contracts/owner-page.contract.md#C-003] [green: contracts/owner-page.contract.md#C-004] [green: contracts/owner-page.contract.md#C-005] [green: contracts/owner-page.contract.md#C-006] [green: contracts/owner-page.contract.md#C-007] [green: contracts/owner-page.contract.md#C-008] [green: contracts/owner-page.contract.md#C-009] [green: contracts/owner-page.contract.md#C-010] [green: contracts/owner-page.contract.md#C-011]
- [X] T014 [US1] [blockedBy: T013] Mutation drill for SC-001 and SC-006（边界与消歧指针腿）— on a scratch copy delete or weaken one owner face at a time（at minimum：三问判定一句、种类闭集一行、包边界句、四边界指针之一、属性缺省句、声明文法行、SSOT 裁决句、名册成员行、六近邻之一、计数单位节的排除项）and run the corresponding definition-guard legs to record the RED verdict；restore by exact reverse substitution（断言复原后的字面量计数与 `git diff` 为空），re-run and record the GREEN verdict；both runs（command, output, exit status）into `test-evidence/sc001-mutation-drill.txt`（SC-001, SC-006）。

**Checkpoint**: owner 页唯一且可判定；变异演练证明守卫会因定义被削弱而转红、复原即转绿。

---

## Phase 4: User Story 2 - 创建、优化与合并技能时判定并用属性登记状态性 (Priority: P1)

**Goal**: `create-skills` / `improve-skills` / `merge-skills` 在创建、优化与合并时按 owner 页判据判定状态性并在 frontmatter 登记（默认无状态）；两份质量清单、`skill-anatomy.md`、`creation-playbook.md` 与技能模板以指针登记属性约定，脚手架产物默认无状态。

**Independent Test**: 对分发面跑属性扫描（只允许合法闭合值或缺省）；非法值夹具逐例转红；三创作面义务指针在场且路径解析成功；模板渲染产物不带活动键。

### Implementation for User Story 2

- [X] T015 [P] [US2] [blockedBy: T013] Edit the creation surface — `skills/external/create-skills/SKILL.md` Step 2（三问判定与登记义务指针，per `shared/definitions/stateful-skill-definitions.md`）、Step 3（有状态产物的状态声明与 standalone 自包含提示块写入义务）、Step 6（引用质量清单新增的状态性检查项）、Step 8（报告字段：状态性判定，有状态时列出声明的种类）；`skills/external/create-skills/references/skill-anatomy.md` § Optional Frontmatter（键与缺省指针，不复制判据）；`skills/external/create-skills/references/skill-creation-quality-checklist.md` § Metadata & Frontmatter（新检查项，只给指针）；`skills/external/create-skills/references/creation-playbook.md` § Completion report content（状态性判定字段）（FR-007, FR-009; C-026, C-027, C-029）。
- [X] T016 [P] [US2] [blockedBy: T013] Edit `skills/external/improve-skills/SKILL.md` Workflow（每次优化重新判定；同一变更内更新属性、状态声明与 standalone 提示块）与 `skills/external/improve-skills/references/skill-quality-checklist.md` § Frontmatter（新检查项，只给指针）（FR-007, FR-009; C-027, C-029）。
- [X] T017 [P] [US2] [blockedBy: T013] Edit `skills/external/merge-skills/SKILL.md` § 8（Verify, sync mirrors, and report）— 合并后重新判定目标并登记；不迁移源状态数据；合并报告不宣称继承或丢弃状态能力（散文义务，不新增报告字段）（FR-007, FR-009; C-028）。
- [X] T018 [P] [US2] [blockedBy: T013] Edit `templates/skills-template.md` frontmatter 注释块 — 登记可选键 `stateful` 与缺省（键缺席 = 无状态）并指向 owner 页；MUST NOT 写入活动键（`scripts/bash/create-new-skill.sh:436-448` 逐字渲染模板，脚手架产物默认无状态）（FR-007; C-029, C-030）。
- [X] T019 [US2] [blockedBy: T015,T016,T017,T018] Mirror-write and verify the US2 fan-out — `python3 .specify/scripts/python/sync-mirrors.py --write --only skills/external --only templates`；`--check` 相对 T002 基线无新增漂移；`cmp` 每个被触达文件与其 `.specify/` 副本（create-skills 四文件、improve-skills 两文件、merge-skills 一文件、`templates/skills-template.md`）→ identical；记录输出（FR-011）。
- [X] T020 [US2] [blockedBy: T019] Run the US2 verification through the single entry（见 § Environment Prerequisites）against `tests/contract/test_stateful_skill_attribute.py` — 分发面扫描（当前应为双树各 61 个 `SKILL.md`——框架源 `skills/` 61 + 安装镜像 `.specify/skills/` 61——全部缺省读作无状态）、正向成对腿（`tests/fixtures/stateful-skills/` 夹具对：`stateful-skill` 成对成立、`stateless-skill` 缺省不携带）、非法值逆样本逐例（红 → 复原 → 绿）、声明成对与行文法腿、三创作面指针解析、模板注释与脚手架渲染默认；record to `notes/red-first-evidence.md` and `test-evidence/us2-green.txt`。 [green: contracts/attribute-declaration.contract.md#C-020] [green: contracts/attribute-declaration.contract.md#C-021] [green: contracts/attribute-declaration.contract.md#C-022] [green: contracts/attribute-declaration.contract.md#C-023] [green: contracts/attribute-declaration.contract.md#C-024] [green: contracts/attribute-declaration.contract.md#C-025] [green: contracts/attribute-declaration.contract.md#C-026] [green: contracts/attribute-declaration.contract.md#C-027] [green: contracts/attribute-declaration.contract.md#C-028] [green: contracts/attribute-declaration.contract.md#C-029] [green: contracts/attribute-declaration.contract.md#C-030]

**Checkpoint**: 属性回环成立——默认无状态、有状态显式标识；三创作面义务指针在场；非法值使守卫转红并点名文件。

---

## Phase 5: User Story 3 - 执行末尾收到可判定的状态同步提示 (Priority: P1)

**Goal**: 提示经既有 probe 编译链接入每个已编译技能的 `## Wrap-up`（本 T-001 载体裁决：1 个 agent-handler 行 + 1 个 binding 行 + 一次既有 `compile-embeds` 重编译）；未编译形态由模板 Feedback 纯指针承接；standalone 由技能正文反向门自包含块承接；runtime-mode 门控互斥；`run-skills` 转述时保留提示；四象限由静态守卫与记录在案的演练合并成立。

**Independent Test**: 静态面——字面量与 owner 页一致（requirements `STR-002` 行为规格引用锚点）、三载体形态（standalone 块 / 编译行 / 模板 Feedback 指针）接线互斥、删字面量/删注册表行使守卫转红；运行面——四剧本演练（有状态 × 命中/未命中；无状态 × 有状态样写入/无写入）仅在「有状态 × 命中」出现恰一行。

### Implementation for User Story 3

- [X] T021 [P] [US3] [blockedBy: T013] Edit `shared/definitions/probe-definitions.md` — `## Handler` 增一行 `h-state-sync-notice`（kind=`agent`、action=`State-Sync Notice at Execution End`、mode=`non-blocking`、order=`70`、behavior_owner=`shared/definitions/stateful-skill-definitions.md`）；`## HandlerBinding` 增一行（handler_id=`h-state-sync-notice`、selector=`@point:wrap-up`、scope=`skills`、覆盖说明一行）；不新增 handler kind、engine action、扫描器或 gate 脚本（FR-008; C-043, C-051）。
- [X] T022 [P] [US3] [blockedBy: T013] Edit `skills/internal/run-skills/SKILL.md` § 3（执行/转述）与 § Boundaries — 转述目标技能产出时保留其 STATE-SYNC 提示；吞掉或伪造提示均属转述缺陷；解析顺序、信任边界与失败语义不变（FR-008, FR-009; C-048）。
- [X] T023 [P] [US3] [blockedBy: T013] Edit `templates/skills-template.md` `## Feedback` 节 — 增一条纯指针行：当技能声明为有状态且本次执行命中 `## State Declaration` 的写入点时，按 owner 页 § State-Sync Notice at Execution End 执行；该行 MUST NOT 含字面量、触发谓词细则或禁令清单（FR-008; C-053）。
- [X] T024 [US3] [blockedBy: T021,T022,T023] Execute the US3 fan-out — `python3 .specify/scripts/python/probe-utils.py --action compile-embeds`（写模式，重编译 87 单元）→ `python3 .specify/scripts/python/sync-mirrors.py --write --only shared --only skills/external --only skills/internal --only templates`（owner 页/注册表、全部技能面与 `templates/skills-template.md` 的 T023 Feedback 指针投影）→ `python3 scripts/python/regen-command-copies.py`（27 个命令模板 banner 指纹变化后的每工具副本再生成）；随后收口读数：`--action compile-embeds --check` 87 units zero drift、`--action probes --validate` 131 objects、`--action handlers --validate` 13 handlers / 60 bindings、`sync-mirrors.py --check` 无新增漂移、`regen-command-copies.py --check` rc 0；record to `test-evidence/us3-fanout.txt`（FR-008, FR-011; C-043, C-044, C-081）。
- [X] T025 [US3] [blockedBy: T024] Run the US3 static verification through the single entry（见 § Environment Prerequisites）against `tests/contract/test_stateful_skill_notice.py` — STR 钉住、owner 提示节、注册表两行、60 个技能面渲染行与命令面零行、块模板规范化比对、禁令、载体矩阵四格互斥（含第四格现状腿：`skills/internal/manage-anchor/SKILL.md` 无最终小节且无 `stateful` → 无义务；种入 `stateful: true` → 红、复原 → 绿）、模板 Feedback 纯指针、run-skills 指针、逆样本逐例（删字面量/删注册表行/手改 wrap-up → 红；复原 → 绿）；record in `notes/red-first-evidence.md` and `test-evidence/us3-green.txt`。 [green: contracts/notice-carrier.contract.md#C-040] [green: contracts/notice-carrier.contract.md#C-041] [green: contracts/notice-carrier.contract.md#C-042] [green: contracts/notice-carrier.contract.md#C-043] [green: contracts/notice-carrier.contract.md#C-044] [green: contracts/notice-carrier.contract.md#C-045] [green: contracts/notice-carrier.contract.md#C-046] [green: contracts/notice-carrier.contract.md#C-047] [green: contracts/notice-carrier.contract.md#C-048] [green: contracts/notice-carrier.contract.md#C-049]
- [X] T026 [US3] [blockedBy: T025] Execute the runtime drill（quickstart S-9）— 有状态夹具 ×（命中 `§ Record Attempt` / 未命中）+ 无状态夹具 ×（有状态样写入 / 无写入）四剧本，逐剧本记录夹具路径、剧本、所用载体形态（项目模式 = 编译面或模板 Feedback 指针链；standalone = 正文自包含块）与 agent 上下文观测行；仅「有状态 × 命中」恰含一行 [[STR-002]]，其余三剧本零行；记录 `test-evidence/stateful-notice-drill.md`；随后 re-run 静态守卫 + 节体量与 order 守卫（`tests/contract/test_feedback_step_reference_form.py` 与注册表 validate）收口。 [green: contracts/notice-carrier.contract.md#C-050] [green: contracts/notice-carrier.contract.md#C-051] [green: contracts/notice-carrier.contract.md#C-052] [green: contracts/notice-carrier.contract.md#C-053]

**Checkpoint**: 提示可判定——静态接线与互斥成立，四象限演练记录在案；不触发任何自动同步、网络、新存储或引擎调用。

---

## Phase 6: User Story 4 - 概念随既有分发面到达下游项目并被相关流程感知 (Priority: P2)

**Goal**: owner 页随 `shared/` 安装；`/speckit.skills` 命令模板携带入口指针并经既有再生成产出每工具副本；framework-map 登记新文档；全部镜像逐字节一致；fresh-init 夹具证明安装副本携带概念页与接线；容器审计证明零新增机制。

**Independent Test**: 对每个改动文件跑镜像一致性检查与既有守卫；fresh-init 夹具证明新文档与接线被安装；形状门 exit 0；容器审计允许差异集为空；全指针 100% 解析、死指针逆样本成立。

### Implementation for User Story 4

- [X] T027 [P] [US4] [blockedBy: T026] Register [[STR-001]] in `shared/definitions/framework-map.md` — 一行：`Where` 列 `.specify/shared/definitions/stateful-skill-definitions.md` + 尾注 `(framework source: \`shared/definitions/\`)`，`Notes` 列一行说明其拥有的概念面；插在全部既有 definitions 族行之后（T002 冻结的 L65 锚其后）；MUST NOT 新增 `.gitignore` 规则（FR-011; C-083）。
- [X] T028 [P] [US4] [blockedBy: T026] Add one concept entry pointer bullet under `## Delegation` in `templates/commands/skills.md` — 体例仿既有 Pinning methodology 指针行（`:28`），指向 owner 页 `shared/definitions/stateful-skill-definitions.md`；MUST NOT 复述判据、闭集或提示规则（FR-009; C-063）。
- [X] T029 [US4] [blockedBy: T027,T028] Execute the US4 fan-out and verify distribution — `python3 scripts/python/regen-command-copies.py`（每工具副本再生成；现役目录 `.claude/commands/`、`.github/prompts/`、`.opencode/command/`、`.qoder/commands/`）→ `python3 .specify/scripts/python/sync-mirrors.py --write --only shared`；收口读数：`sync-mirrors.py --check` 相对 T002 基线无新增漂移且 `cmp` framework-map 一对、`regen-command-copies.py --check` rc 0 且四个副本的 `speckit.skills.*` 均含指针行、`--action compile-embeds --check` 87 units zero drift；record to `test-evidence/us4-fanout.txt`。 [green: contracts/distribution-guards.contract.md#C-080] [green: contracts/distribution-guards.contract.md#C-081] [green: contracts/distribution-guards.contract.md#C-082] [green: contracts/distribution-guards.contract.md#C-083]
- [X] T030 [US4] [blockedBy: T029] Run the fresh-init integration guard through the single entry（见 § Environment Prerequisites）against `tests/integration/test_stateful_skill_fresh_init.py` — 安装腿（owner 页按 `rewrite_paths` 投影后逐字节一致、模板注释、anatomy、两份质量清单——create-skills 与 improve-skills——的状态性检查项指针在场）；逆样本腿（移除 owner 页 → 红、复原 → 绿）；record to `test-evidence/us4-fresh-init.txt`。 [green: contracts/distribution-guards.contract.md#C-084]
- [X] T031 [US4] [blockedBy: T020,T030] Run the surfaces verification through the single entry（见 § Environment Prerequisites）against `tests/contract/test_stateful_skill_surfaces.py` — 名册与全指针解析清单、词汇表与 Feature 绑定、形状门夹具腿、STR 一致（guard copy 解析）、扫描单元合法性、第二份定义计数 = 0（种入锚定复制 → 红 → 删除 → 绿）、死指针逆样本、守卫清单、五守卫只读性（运行前后制品哈希零改动）与唯一入口（T035 冒烟）、容器审计（FR-012 成员集唯一枚举；比较单元与允许差异集归 C-092；输出全量差集与逐路径分类）；re-run the three-scanner set and compare the per-scanner comparison units against `test-evidence/scanner-baseline.txt`（按 SC-005：`gates` 数组逐条 / `finding: ` 行 / 违规发现行；差集 = 空集）；record the pointer-resolution list, planted-copy readings, container audit and the scanner-baseline comparison to `test-evidence/us4-surfaces.txt` and `test-evidence/sc005-container-audit.txt`。 [green: contracts/consumer-surfaces.contract.md#C-060] [green: contracts/consumer-surfaces.contract.md#C-061] [green: contracts/consumer-surfaces.contract.md#C-062] [green: contracts/consumer-surfaces.contract.md#C-063] [green: contracts/consumer-surfaces.contract.md#C-064] [green: contracts/consumer-surfaces.contract.md#C-065] [green: contracts/consumer-surfaces.contract.md#C-066] [green: contracts/distribution-guards.contract.md#C-085] [green: contracts/distribution-guards.contract.md#C-086] [green: contracts/distribution-guards.contract.md#C-087] [green: contracts/distribution-guards.contract.md#C-088] [green: contracts/distribution-guards.contract.md#C-089] [green: contracts/distribution-guards.contract.md#C-090] [green: contracts/distribution-guards.contract.md#C-091] [green: contracts/distribution-guards.contract.md#C-092] [green: contracts/owner-page.contract.md#C-012]

**Checkpoint**: 分发落地成立——镜像、副本、framework-map、fresh-init 与容器审计全部收口；概念页与接线可被下游项目发现。

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: 收口既有门禁零新增失败、形状门、quickstart 实录与验收输入。

- [X] T032 [blockedBy: T031] Re-run the touched existing guards through the single entry（见 § Environment Prerequisites）— per `tests/contract/test_feedback_step_reference_form.py`（重编译后的节体量与顺序）、per `tests/contract/test_git_closeout_contract.py`（handler 序位不动点）、per `tests/contract/test_mirror_parity_suite.py`（镜像套件）以及注册表相关既有守卫；capture the failed-name list with `--names-out` into `test-evidence/current-failed.txt` and compare against `/speckit.implement`'s `**Test runs**` baseline with `comm -13`（zero NEW failures）；record in `test-evidence/polish-existing-gates.txt`（SC-004; C-066）。
- [X] T033 [blockedBy: T032] Run the shape gate on the four touched distribution `SKILL.md` — `python3 skills/external/improve-skills/scripts/skill-shape.py` per `skills/external/create-skills/SKILL.md`、`skills/external/improve-skills/SKILL.md`、`skills/external/merge-skills/SKILL.md`、`skills/internal/run-skills/SKILL.md`（各 `--quiet`）；record each exit code to `test-evidence/shape-gate.txt`（SC-004(e)）。
- [X] T034 [blockedBy: T033] Execute the quickstart scenarios exactly as written in `.specify/specs/121-stateful-skills/quickstart.md` — S-1…S-3 与 S-8 的副本腿 re-run；S-4…S-7、S-8 的 fresh-init 腿、S-9 演练、S-10 teardown 对已落盘制品执行；每条 CLI 场景记录 command、output、退出码与 teardown（S-9 为演练记录指针，S-10 以 `git status --porcelain` 收口且只允许版本化夹具新增），一并写入 `notes/quickstart-run.md`（SC-004, SC-007）。
- [X] T035 [blockedBy: T034] Close the verification input — run the feature smoke（五个新模块经唯一入口，exit 0）to `test-evidence/smoke.txt`；assemble `test-evidence/verification-input.md` with SC-001…SC-007 status/command/evidence pointers（SC-001…SC-004 on the final path carry `pass`）and `deferred_tasks=`；record the docs-sync evaluation（本特性不改 `docs/`；内容建设属 Out of Scope，A-08 可达性经命令模板/创作面/模板/清单/framework-map 承接）in the same file（FR-012; SC-005, SC-007; DoD-6, DoD-7）。

**Checkpoint**: 既有门禁零新增失败；形状门绿；quickstart 有实录；验收输入可直接派生 `verification.md` 的 SC 状态。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（T002/T003 对 T001 的 skeleton 有依赖标签）。
- **Foundational (Phase 2)**: 依赖 Setup（T001 的 notes 落点）；阻塞全部用户故事。
- **User Stories (Phase 3–6)**: 依赖 Foundational 的红跑捕获（T010）；按 US1 → US2 → US3 → US4 推进。
- **Polish (Phase 7)**: 依赖 US4 的验证行（T030 / T031）完成。

### User Story Dependencies

- **US1（P1）**: 依赖 Foundational；产出 owner 页、镜像与变异演练证据。
- **US2（P1）**: 依赖 US1 的 owner 页（指针目标与判据来源必须存在）；产出三创作面、清单/模板指针与属性守卫验证。
- **US3（P1）**: 依赖 US1 的 owner 页（注册表 action 校验的标题锚、提示节与块模板）；产出注册表两行、重编译、run-skills 与模板 Feedback 指针、静态守卫与四象限演练。
- **US4（P2）**: 依赖 US3 的最终 fan-out（本阶段的镜像/副本/编译收口是 C-080…C-082 的认领对象）；产出 framework-map、命令模板指针、fresh-init 与 surfaces/容器审计验证。

### Within Each User Story

- Foundational 已先行编写守卫并红跑（T004–T010）；故事内先实现、后验证。
- 同一文件（owner / probe 注册表 / 模板 / 技能面 / 命令模板）按行序串行；镜像与 fan-out 行紧随其源编辑。
- 每个故事的验证行是 `[green:]` 认领点；测试编写行与实现编辑行不认领。
- 模块内逆样本腿是测试自身灵敏度的自测（拷贝真实文件→变异→红→复原→绿），自制品落盘即为绿，不构成 red-first 声称；其余生产面断言严格红先。

### Parallel Opportunities

- Setup 的 T002 与 T003 共用 `notes/pre-change-measurements.md` sink，故 T003 串行排在 T002 之后。
- Foundational 的 T005…T009 写目标逐行不同（五个独立测试文件），可并行；T004 是它们的共同前置。
- US2 的 T015/T016/T017/T018 写目标逐一不同，可并行；T020 收口验证。
- US3 的 T021/T022/T023 写目标逐一不同，可并行；T024 收口 fan-out；T025 验证；T026 演练与收口。
- US4 的 T027/T028 写目标不同，可并行；T029 收口 fan-out；T030/T031 验证。
- 其余行共享同一文件或同一 `[green:]` 认领点，按行序串行。

---

## Parallel Example: User Story 2

```bash
# Launch the four US2 authoring rows together (distinct write targets):
Task: "Edit skills/external/create-skills/SKILL.md + references (skill-anatomy, checklist, playbook)"
Task: "Edit skills/external/improve-skills/SKILL.md + references/skill-quality-checklist.md"
Task: "Edit skills/external/merge-skills/SKILL.md"
Task: "Edit templates/skills-template.md frontmatter comment"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: 三个 P1 故事（US1 + US2 + US3）。US1 单独只是定义、没有消费面；US2 没有 owner 页便无判据可依；US3 是「有状态技能」存在的理由（执行末尾提示）——三者共同构成一次可用增量（定义 + 创作面登记 + 运行期告知）。US4 是分发与感知面落地（P2），Polish 是收口。

1. Complete Phase 1: Setup（证据落点、入口基线与覆盖基线核读）。
2. Complete Phase 2: Foundational（夹具 + 五个守卫模块 + 红跑捕获）。
3. Complete US1 → US2 → US3，各自通过检查点。
4. **STOP and VALIDATE**: 按 SC-001 / SC-002 / SC-003 的独立测试标准验证 MVP。
5. 交付 US4 → Polish。

### Incremental Delivery

1. Setup + Foundational → 夹具、守卫与红跑证据就绪。
2. US1 → 唯一 owner 定义 + 变异演练。
3. US2 → 属性回环与三创作面。
4. US3 → 提示载体接线 + 四象限演练。
5. US4 → framework-map、命令副本、fresh-init 与容器审计。
6. Polish → 既有门禁、形状门、quickstart 实录与验收输入。

### Parallel Team Strategy

单执行体（本线执行序列见 § Concurrency reading）。若后续拆并行：Foundational 的五个守卫模块与 US2/US3/US4 的 `[P]` 分组按上表；owner、各证据 sink、fan-out 与镜像面永不由两个执行体同时写。

---

## Notes

- **`[green:]` 分区**：57 条全部由验证/收口行认领（T013 十一条、T020 十一条、T025 十条、T026 四条、T029 四条、T030 一条、T031 十六条；T031 的十六条含 owner C-012 与 distribution C-085…C-092）；测试编写行不带 `[green:]`；`validate-tasks.py` 的四项 green 检查应零 ERROR、零 WARN（同契约内条款序号按行序单调；跨契约不比较）。
- **本阶段对 plan 制品的唯一触碰（minor，已声明）**：为满足 `shared/definitions/contract-clause-definitions.md` § 4 的引用组语法与覆盖核算，五个契约文件的每个条款块末尾各追加一行 `引用组: (FR-xxx, …)`，映射逐条取自 `feature-ref.md` § FR → Contract 条款（机器可读化，无任何语义改动）；`C-086` 为无 FR 的治理义务条款，不追加。此修复使 `account-clause-coverage.py` 的 `FR claimed: 13/13` 成立。
- **测量陷阱**：条款计数单位是行首 `## C-NNN` 条款标题行（`grep -c 'C-'` 会误计正文交叉引用，实测 17/15/21/13/16）；FR/SC 计数单位是行首定义行（naive `FR-`/`SC-` 命中 52/21）；`STR` 行以 `| \`STR-NNN\`` 起头（`grep -c 'STR-'` 会误计 [[STR-xxx]] 引用）；技能面计数须区分 61 个 `SKILL.md` 与 60 个编译面（`manage-anchor` 无最终小节）。
- **载体纪律**（T-001 裁决）：提示接线 delta 恰为注册表 1 handler 行 + 1 binding 行 + 一次既有 `compile-embeds` 重编译 + owner 页一节；MUST NOT 新增 handler 种类、engine action、扫描器或 gate 脚本；`## Wrap-up` 与每工具副本一律再生成、MUST NOT 手改（C-044/C-081/C-082）。
- **standalone 块是测试钉住的字面量（合法重复 #2）**（C-045）：守卫把 [[STR-002]]、触发谓词与禁令钉在有状态技能的块上，owner 页块模板为比对源，做规范化比对（反向门、字面量、禁令）；owner 变更即守卫红，漂移由守卫承接，不靠人眼。
- **变异演练恢复纪律**（T014）：精确反向替换复原，断言恢复字面量计数为 1 且该文件 `git diff` 为空，再重跑取证；MUST NOT 以 `cp` 退出码充当复原证明。
- **门禁绑定引文**（T001/T010）：`notes/red-first-evidence.md` 中绑定门禁的槽位必须逐字引用本文件 GATE-5 行（id + 名称 + 检查命令），不得只写 id。
- **容器审计口径**（T002/T031）：比较单元 = 实现入口树与实现后树的 `git ls-tree -r --name-only` 逐路径差集；基线 = implement 入口的 `git rev-parse HEAD`（T002 冻结；`311e9778e` 是 Phase 0 研究基线，不是容器审计基线）；成员集以 FR-012 为唯一枚举；允许差异集 = 空集；分类谓词在 `test_stateful_skill_surfaces.py` 落定并全量记录差集。
- **扫描单元纪律**（T006/T020/T031）：属性扫描 = `skills/` + `.specify/skills/`，排除 `.specify/.tmp/`、`.specify/archive/` 与 worktree 副本；镜像一致性由 C-080 单独承接，不重复判罪。
