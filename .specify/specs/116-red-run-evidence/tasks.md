# Tasks: Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）

**Requirement ID**: 116
**Requirement Key**: `116-red-run-evidence`
**Related Feature**: 116 Red-Run Evidence（红跑证据一等公民） — `.specify/features.md` 行 116；本阶段维持 `Planned`，不推进生命周期
**Input**: Design documents from `.specify/specs/116-red-run-evidence/`
**Prerequisites**: plan.md（Technical Context / Project Structure / Mirror Obligations / EP-001…EP-010 / Inherited Blockers）、requirements.md（11 FR / 6 SC / STR-001…STR-005 / A-01…A-07 / 2 条 clarify 裁决）、data-model.md（E-1…E-6 / I-01…I-13 / 11 validation rules）、contracts/ ×3（red-run-record C-01…C-10、claim-surfaces C-11…C-18、additivity-distribution C-19…C-26，共 26 条款）、quickstart.md（6 scenarios）、feature-ref.md；research 内联在 plan.md § Phase 0（M-01…M-16）

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" 为 NON-NEGOTIABLE；本特性为 doc-feature——交付面是 owner 章节、载体块、模板门禁行与三个技能指针，测试形态 = 结构契约测试 `tests/contract/test_red_run_record.py`，按 Principle VII 的 template-only 条款以内容/结构断言承接，不冒充运行时测试。）

**Tests**: 红先证据的唯一落点 `.specify/specs/116-red-run-evidence/notes/red-first-evidence.md`（每支测试一条：逐字命令、真实输出、退出码；绑定门禁时逐字引用本文件 GATE-5 行的 id + 名称 + 检查命令）。失败测试名集的捕获与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本文件只给路径与命令。测试执行唯一入口 `bash scripts/bash/run-tests.sh`；解释器解析见 § Environment Prerequisites。迁移/回归例外按 A-04 的封闭含义不适用：生产面（owner/carrier/gate/pointer/review）全部新增腿均为新行为契约测试，严格红先；**fixture-matrix 腿除外**——它测的是测试本地分类器（owner 有效性规则的投影 V1），对象是测试自身而非生产制品，自首跑即为绿，不构成 red-first 声称；其漂移由 owner 结构断言守卫。

**Organization**: 按用户故事组织——US1（唯一 owner 定义 + 有效性与声称规则，P1）、US2（执行时捕获的四个生产面 + 条件门禁项，P1）、US3（无证声称的审计面，P2）；Setup 冻结基线与夹具树，Foundational 先落结构守卫（全部故事的红先被测对象），Polish 收口加法性与分发。

**Concurrency reading**: requested=1; effective=not_evaluated; effective_reason=`dependency-edge` — 本阶段可表示单元集：U1 前提重测与证据捕获 → U2 冻结覆盖基线 → U3 写出 tasks.md → U4 结构校验与跨产物检查；每个后继消费前驱的落盘输出，故以依赖边串行（condition-bound 码 `dependency-edge`，owner: `shared/declarations/facts/serial-reason.yaml`；读数三元组 owner: `shared/declarations/facts/effective-concurrency.yaml`；未记录派发区间，`effective` 取字面量 `not_evaluated`，决不填数字）。

## Definition of Done (DoD)

- DoD-1: 全部任务行为 `[X]`；若出现 `[~]`，其理由逐条记录在 `.specify/specs/116-red-run-evidence/test-evidence/verification-input.md` 的 `deferred_tasks=`。
- DoD-2: 交付面齐备——owner 子节（唯一 schema 定义）、carrier 的带标签 `red_run_*` 块、`templates/tasks-template.md` 的条件 GATE-5 行、三个技能面的 owner 指针（create-tasks / implement-feature / review-feature-quality）、`tests/contract/test_red_run_record.py` 与 19 份夹具（含证据路径点名的捕获文件）。
- DoD-3: 26 条契约条款逐条恰认领一次并在其绿点行转绿；fixture matrix 误接受数为 0；变异演练红→绿两跑与复原证据留存。
- DoD-4: 纯加法——六个点名既有守卫相对 implement 起始失败名基线（`notes/pre-change-measurements.md` 记录的实现起始提交）零新增失败名（`comm -13`，T020/T024）；closure checker 与 run-determination 零改动 = 以该提交为基线、路径级 `git diff --name-only <baseline> -- <path>` 为空（T021）；无新脚本、存储、扫描器或调度器 = T023 改动清单的结构断言（每个改动/新增路径属于 T023 声明的允许集合——六个被改源文件、guard + 夹具树、§ Mirror Obligations 的六对 `.specify` 镜像、spec 树内 `notes/` 与 `test-evidence/`、`coverage-baseline.txt`、`baseline-failed.txt`、本文件 `tasks.md`（implement 翻转任务 sigil）与 implement 新建的 `verification.md`；该集合可由 `plan.md` § Project Structure 文档树逐项派生（含这两个 implement 输出）；Wrap-up 记录类存储按 T023 声明的排除清单不计）。
- DoD-5: 分发一致——六个被改文件在框架源与 `.specify` 镜像逐字节一致，镜像引擎相对冻结基线零新增漂移；`regen-command-copies.py --check` rc 0。
- DoD-6: SC-001…SC-006 在 `test-evidence/verification-input.md` 逐条记录状态、命令与证据指针；`final` 路径判据（SC-001、SC-002）记 `pass` 并带 smoke 记录；本特性自身的 red-first 声称由 `verification.md` 的完整 red-run 块支撑（SC-006）。

**DoD Status**: pending

## Completion Gate

- GATE-1: 任务文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/116-red-run-evidence/tasks.md` exit 0（0 error；WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`，本轮修复的最新裁定捕获：`test-evidence/repair4-validators.txt`）。
- GATE-2: 跨产物一致 — check: `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/116-red-run-evidence --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/pre-analyze-tasks.txt`，本轮修复的最新捕获：`test-evidence/repair4-validators.txt`）。
- GATE-3: FR / SC / 条款覆盖 — check: 本文件 § Requirement Coverage Map 覆盖 11 条 FR 与 6 条 SC；§ Clause Coverage & Green Partition 的 26 条逐条恰认领一次；`python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/116-red-run-evidence` 报 `status: ok` 且 FR 11/11。
- GATE-4: final 路径成功判据 + smoke 记录 — check: `verification.md` 中 `**Path**` 为 `final` 的 SC-001 与 SC-002 全部 `pass`，且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates；本行只给检查，不复制阈值）。
- GATE-5: 红跑记录完整且有效 — check: 对 `.specify/specs/116-red-run-evidence/verification.md`: (A) 单次块扫描 `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/116-red-run-evidence/verification.md` exit 0（每个 `## Red-run record — ` 块恰含五键各一次、无块外键、至少一块）; (B) `grep -cE '^red_run_exit_code='` 与 `grep -cE '^red_run_exit_code=[1-9][0-9]*$'` 计数相等; (C) `grep -cE '^red_run_failing_count='` 与 `grep -cE '^red_run_failing_count=[1-9][0-9]*$'` 计数相等; (D) 每条 `grep -oE '^red_run_evidence_path=.*'` 的值指向存在且非空的文件; (E) `grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等（命令值非空）; 随后 RUN→READ 确认失败名条目数与计数相等（或 `none reported:` 哨兵 + 依据）、每条 red-first 声称引用的标签存在且覆盖同一测试集合，并在失败时点名缺失或无效要素；缺失或无效即本项失败并阻断收口（条件集 owner：`shared/workflow/acceptance-hardening.md` § Verification Vocabulary；本行只给检查，不复制 schema）。
- GATE-6: 加法性与分发 — check: 六个点名既有守卫经 `scripts/bash/run-tests.sh` 重跑并以 `comm -13 .specify/specs/116-red-run-evidence/baseline-failed.txt <current>` 报零新增（基线 owner：`/speckit.implement` `**Test runs**`）；`git diff --name-only <notes/pre-change-measurements.md 记录的 implement 起始提交> -- scripts/python/closure-acceptance-check.py scripts/python/run-determination.py` 为空；`python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal` 相对 `notes/pre-change-measurements.md` 无新增漂移且六对 `cmp` 相同；`python3 scripts/python/regen-command-copies.py --check` rc 0；并核 T023 的改动清单逐项属于其允许集合（六改文件、guard + 夹具树、六镜像、spec 树 `notes/`/`test-evidence/`/`coverage-baseline.txt`/`baseline-failed.txt`/`tasks.md`/`verification.md`；无新增 `scripts/` 文件、无 store/scanner/scheduler 根；排除 implement Wrap-up 写入的日期化记录类存储）。
- GATE-7: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/116-red-run-evidence/tasks.md` 返回 0。

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-11-30；affected: 全部引擎行与测试行。
- pytest（经唯一测试入口）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/contract/test_acceptance_state_machine.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc 1；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_acceptance_state_machine.py --collect-only -q` → `17 tests collected`，rc 0；`/usr/local/bin/python3 -m pytest --version` → `pytest 8.4.2` @ 2026-11-30；affected: 全部测试执行行（T006、T009、T010、T016、T019、T020、T024、T026）。实现阶段 MUST 按 runner 的解释器阶梯解析出带 pytest 的解释器（本 worktree 已实测 `SPECKIT_PYTHON=/usr/local/bin/python3`）；若仍不可得，测试行保持阻塞并如实上报，MUST NOT 声称绿。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-11-30；affected: 镜像、路径级 diff 与证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有 CLI，无构建、无拉取、无网络、无守护进程 @ 2026-11-30；affected: none。

完整探针转录：`test-evidence/tasks-env-probe.txt`。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。本文件的 `[P]` 只出现在 Setup 的独立证据行与 US2 的四个互不重叠文件族行。
- **[Story]**: 用户故事标签（`[US1]`…`[US3]`），只出现在用户故事阶段的任务行；Setup / Foundational / Polish 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是该条款首次转绿的验证行；契约路径相对本文件目录解析。26 条分区：red-run-record C-01…C-07 与 C-10 → T009、C-08/C-09（声称面与基数，其测试只在 US2 腿运行）→ T016；claim-surfaces C-11…C-17 → T016、C-18 → T019；additivity-distribution C-19/C-20/C-21 → T020、C-22/C-23 → T021、C-24 → T022、C-25 → T023、C-26 → T024。测试编写行（T005）不携带 `[green:]`；每条恰一行认领；red-run-record 契约的 C-08/C-09 按交付顺序晚于 C-10 认领，`green-cross-phase` 的 1 条 WARN 为已知分区形态，逐条裁定记录在 `test-evidence/tasks-validator.txt`。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `test-evidence/verification-input.md` 的 `deferred_tasks=`）。

## Path Conventions

- **框架源（编辑面）**: `shared/workflow/`、`templates/`、`skills/internal/`、`tests/`（新增守卫与夹具）。
- **生成面（MUST NOT 手改）**: `.specify/shared/**`、`.specify/templates/**`、`.specify/skills/internal/**`（由 `sync-mirrors.py` 投影）；`templates/commands/*` 的每工具副本本特性不改（PA6）。
- **证据落点（本特性）**: `.specify/specs/116-red-run-evidence/notes/` 下的 `red-first-evidence.md`、`pre-change-measurements.md`、`quickstart-run.md`；`test-evidence/` 下的各证据文件；`coverage-baseline.txt`（tasks 生成时冻结）；`baseline-failed.txt`（owner：`/speckit.implement` 的 `**Test runs**`）。
- **只读面（零修改）**: `.specify/specs/116-red-run-evidence/{requirements.md,plan.md,data-model.md,contracts/,quickstart.md,feature-ref.md}`（plan-owned）；`scripts/python/run-determination.py`、`scripts/python/closure-acceptance-check.py`、`templates/commands/*`。
- **共享写入面（串行）**: 各证据 sink 与本 `tasks.md`——同一文件永不由两行并行写。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T001, T005, T007, T009, T010 | FR-005 | T001, T005, T011, T016 | FR-009 | T008, T015, T018, T022 |
| FR-002 | T005, T007, T009, T017 | FR-006 | T005, T012, T016, T026 | FR-010 | T007, T009 |
| FR-003 | T003, T006, T007, T014, T026 | FR-007 | T017, T019, T026 | FR-011 | T013, T014, T016 |
| FR-004 | T003, T005, T007, T013, T014, T016, T017, T019 | FR-008 | T007, T011, T020, T021, T023, T024 | | |

| SC | Rows |
|----|------|
| SC-001 | T005, T009, T010 |
| SC-002 | T001, T005, T009 |
| SC-003 | T009, T016, T017, T019 |
| SC-004 | T002, T020, T024 |
| SC-005 | T002, T008, T015, T018, T022, T025 |
| SC-006 | T006, T025, T026 |

**Process-support rows（反向图同样闭合的显式登记）**: T004 — 核读 GATE-3 的条款覆盖基线（冻结与重读），服务本文件的覆盖门禁本身，不归属单一 FR/SC；在此显式登记，使 task→requirement 反向图无未映射行。

## Clause Coverage & Green Partition

26 条机器可判定条款逐条恰认领一次。测试编写行（T005）不携带 `[green:]`；认领落在各阶段末尾的验证行（运行测试并写证据），验证行以 “run … against <测试文件>” 形式把测试文件作为只读目标引用，因此无 `green-path-divergence`、无 `green-clause-collision`；认领序号与行序的已知例外见 § Format 的 `green-cross-phase` 注记（red-run-record 契约 C-08/C-09 按交付顺序晚于 C-10 认领），不声称逐契约单调。

| Contract | Clause | Pinning test / evidence | Green point |
|----------|--------|--------------------------|-------------|
| `contracts/red-run-record.contract.md` | C-01 | `test_red_run_record.py::test_owner_definition_elements_present_once`; `::test_owner_mirror_identity` | T009 |
| `contracts/red-run-record.contract.md` | C-02 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（逐字命令句在场） | T009 |
| `contracts/red-run-record.contract.md` | C-03 | `test_red_run_record.py::test_fixture_matrix_classification`; `::test_fixture_misaccept_zero`; `::test_owner_validity_rule_and_claim_rule`（owner 有效性规则五腿句在场） | T009 |
| `contracts/red-run-record.contract.md` | C-04 | `test_red_run_record.py::test_fixture_matrix_classification`（names 排序去重与计数相等；none-reported 形态）; `::test_owner_validity_rule_and_claim_rule`（owner 失败名/`none reported:` 哨兵句在场） | T009 |
| `contracts/red-run-record.contract.md` | C-05 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`; `::test_review_pointer` | T009（owner leg）；`::test_review_pointer` 由 T019 执行——review-pointer leg 的绿点行为 C-18 的认领行 |
| `contracts/red-run-record.contract.md` | C-06 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（捕获时点条款在场） | T009 |
| `contracts/red-run-record.contract.md` | C-07 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（teeth-check 可区分条款在场） | T009 |
| `contracts/red-run-record.contract.md` | C-08 | `test_red_run_record.py::test_claim_surface_pointers`; `::test_tasks_and_implement_pointers` | T016 |
| `contracts/red-run-record.contract.md` | C-09 | `test_red_run_record.py::test_carrier_keys_and_presence_condition`; `::test_gate_row_present_and_conditional` | T016 |
| `contracts/red-run-record.contract.md` | C-10 | `test_red_run_record.py::test_owner_validity_rule_and_claim_rule`（前向适用条款在场） | T009 |
| `contracts/claim-surfaces.contract.md` | C-11 | `test_red_run_record.py::test_tasks_and_implement_pointers`; `::test_gate_row_present_and_conditional` | T016 |
| `contracts/claim-surfaces.contract.md` | C-12 | `test_red_run_record.py::test_tasks_and_implement_pointers` | T016 |
| `contracts/claim-surfaces.contract.md` | C-13 | `test_red_run_record.py::test_tasks_and_implement_pointers` | T016 |
| `contracts/claim-surfaces.contract.md` | C-14 | `test_red_run_record.py::test_carrier_keys_and_presence_condition`（标签行、五键、在场条件、names 形态、none-reported、投影语句与 owner 指针在场） | T016 |
| `contracts/claim-surfaces.contract.md` | C-15 | `test_red_run_record.py::test_gate_row_present_and_conditional` | T016 |
| `contracts/claim-surfaces.contract.md` | C-16 | `test_red_run_record.py::test_gate_row_present_and_conditional`（GATE 行抽取-执行，quickstart S-2 形态） | T016 |
| `contracts/claim-surfaces.contract.md` | C-17 | `test_red_run_record.py::test_gate_row_present_and_conditional`（失败语义条款在场） | T016 |
| `contracts/claim-surfaces.contract.md` | C-18 | `test_red_run_record.py::test_review_pointer` | T019 |
| `contracts/additivity-distribution.contract.md` | C-19 | 既有守卫 `test_acceptance_state_machine.py` 全绿（实现期点名复核，carrier 半边）+ `test_red_run_record.py::test_owner_definition_elements_present_once`（owner § The smoke record 三字段行——行级计量；exactly-one 语句与退出码句——语句在场断言）+ `::test_carrier_keys_and_presence_condition`（carrier `smoke_exit_code` MUST be 0 规则句在场；按去 `# ` 注释前缀、折行连接的归一化匹配） | T020（carrier 断言在 T016 腿转绿，绿色读法为两名级证据并读） |
| `contracts/additivity-distribution.contract.md` | C-20 | 既有守卫 `test_measurement_instruments.py` 六值词表全绿 | T020 |
| `contracts/additivity-distribution.contract.md` | C-21 | 既有守卫 `test_acceptance_state_machine.py` 四条件/`Blocked` 行全绿 | T020 |
| `contracts/additivity-distribution.contract.md` | C-22 | 路径级 `git diff` 为空（closure checker） | T021 |
| `contracts/additivity-distribution.contract.md` | C-23 | 路径级 `git diff` 为空 + `--help` 参数集不变（run-determination） | T021 |
| `contracts/additivity-distribution.contract.md` | C-24 | `sync-mirrors.py --check` 无新增漂移 + 逐对 `cmp` | T022 |
| `contracts/additivity-distribution.contract.md` | C-25 | 改动清单结构断言（T023 允许集合：六改文件 + guard + 夹具树 + 六镜像 + spec 树 `notes/`/`test-evidence/`/`coverage-baseline.txt`/`baseline-failed.txt` + `tasks.md`（sigil 翻转）/`verification.md`（新建）；无新脚本、无新存储根） | T023 |
| `contracts/additivity-distribution.contract.md` | C-26 | `comm -13` 名称级零新增 + carrier 三字段各出现一次（键行级计量） | T024 |

## Measured Premises (re-measured at generation time 2026-11-30, HEAD 0147a359e)

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC / STR） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:'`；同法 `SC-`；`grep -cE '^\| \`STR-[0-9]+\`'` 于 `requirements.md` | **11 / 6 / 5**。**陷阱形**：`grep -c 'FR-'` 得 32、`grep -c 'SC-'` 得 13（正文引用），计量单位是行首定义行 |
| 契约条款数（逐文件） | `grep -cE '^- \*\*C-[0-9]{2}\*\*' contracts/*.md`；`python3 scripts/python/clause_extract.py contracts/<file>` | red-run-record **10**（C-01…C-10）/ claim-surfaces **8**（C-11…C-18）/ additivity-distribution **8**（C-19…C-26）；合计 **26**，extractor form=`md-bold-closed`，三文件全部可解析。**陷阱形**：`grep -c 'C-'` 得 24 / 21 / 23（合计 68，含正文引用）；计量单位是行首 `- **C-NN**` 条款定义行 |
| 计划测试函数数 | `grep -ohE 'test_[a-z_0-9]+' contracts/*.md \| sort -u \| wc -l` 后排除六个既有守卫名、`test_gate_wiring_081`、`test_red_run_record`、`test_exactly_one_three_field_smoke_record` | 唯一名 **19** → 本特性计划函数 **10**（owner×3、fixture×2、pointer/gate×4、review×1） |
| owner § Verification Vocabulary 位置与 red-run 内容 | `grep -n '## Verification Vocabulary' shared/workflow/acceptance-hardening.md`；`grep -c 'red_run_\|red-run record' shared/workflow/acceptance-hardening.md` | 起始行 **99**；red-run 内容 **0**（新子节为纯加法） |
| GATE 行与 smoke 键位置 | `grep -nE '^- GATE-[0-9]+' templates/tasks-template.md`；`grep -nE '^smoke_(command\|exit_code\|evidence_path\|comparison)=' templates/verification-log-template.md` | GATE-1…GATE-4 在 **80–83**；smoke 键在 **125–128**（red-run 块并列新增） |
| 技能面锚点 | `grep -n 'notes/red-first-evidence.md' skills/internal/create-tasks/SKILL.md`；`grep -n 'TDD with failure attribution first\|Test runs — the runner is the only entry' skills/internal/implement-feature/SKILL.md`；`grep -n 'red-first claim with no recorded red' skills/internal/review-feature-quality/SKILL.md`（句子跨 104–107 行折行，故取不含行尾的短语形式） | create-tasks **374**；implement-feature **136** / **181**（`--names-out` 基线：**188**）；review-feature-quality **106** |
| `red_run_` 定义普查 | `grep -rE '^red_run_[a-z_]+=' shared/ templates/ skills/ scripts/ src/ \| wc -l`；naive：`grep -r 'red_run' ... \| wc -l` | 锚定定义 **0**；naive **5**（均非 schema：`_shared_run` / `_measured_run` 类命中）。SC-003 按 FR-009 计量单位扫描（锚定 `^red_run_[a-z_]+=` 键行与 `^## Red-run record — ` 标签行，排除 owner/镜像/载体；散文提及不计） |
| 夹具与守卫缺席 | `ls tests/fixtures/red-run-evidence`；`ls tests/contract/test_red_run_record.py` | 两者均 `No such file or directory`（本特性首建）；19 份夹具名取自 `quickstart.md` S-4 列表 |
| 镜像 / 副本基线 | `python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal`；`python3 scripts/python/regen-command-copies.py --check` | 镜像 rc **0**（templates **23** / skills/internal **140** / shared **134** 逐字节一致）；副本 rc **0** |
| 测试入口与解释器 | 见 § Environment Prerequisites（默认阶梯 rc 1；pinned 解释器 collect 17、运行 17 passed） | 既有 smoke 守卫 17 passed / 0 failed names（`test-evidence/tasks-guard-probe.txt`） |

## Feature Integration Review

- **Review performed at generation (2026-11-30)**: `.specify/features.md` 行 116 已为 `Planned`，详情文件承载 plan 阶段 Latest Review；tasks 阶段不推进生命周期、不新增 Feature、不使任何既有 Feature 失效。`Total Features` 111 不变。
- **Glossary**: 本特性不新增词条；「Red-First 取证」的概念语义仍归 `.specify/glossary.md`，本特性只定义其观测记录的 schema（A-02），无 glossary 编辑。
- **发现（dated-record 观察，不改写）**: `.specify/features.md` 行 116 的 plan 注记与 `.specify/features/116-red-run-evidence.md` 的 `2026-11-30 — plan` 条目仍以 RR、CS、AD 三前缀加两位序号记述条款方案；plan repair（150a557cf）的声明范围为 plan.md / feature-ref.md / quickstart.md / data-model.md，未含这两份叙述。二者是 dated record（其 26 条款/三契约事实仍成立），按「dated 记录不回溯改写」保留；活文档与契约已全部使用规范 C 形编号。此为披露项，无本阶段动作。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立夹具树与证据落点，冻结实现前的可执行读数。

- [ ] T001 Create the per-feature fixture tree `tests/fixtures/red-run-evidence/` — 19 case directories `complete`, `two-blocks`, `none-reported`, `two-blocks-missing-key`, `missing-command`, `missing-exit-code`, `missing-failing-count`, `missing-failing-names`, `missing-evidence-path`, `empty-command`, `exit-zero`, `zero-failing`, `names-count-mismatch`, `names-unsorted`, `names-duplicated`, `unresolved-evidence-path`, `duplicate-key`, `orphan-key`, `no-claim`，每目录一份样本 `verification.md`（按 `data-model.md` § E-1 与 `contracts/red-run-record.contract.md` § C-01/C-03/C-04 的带标签块形态内置记录；凡 `red_run_evidence_path` 须解析的样本附带其点名的非空捕获文件，`unresolved-evidence-path` 样本点名一个不存在的文件；`none-reported` 的 names 值使用 C-04 的 `none reported:` 哨兵 + 依据；`names-*` 三份分别为条目数与计数不等、未排序、含重复名；`no-claim` 样本无标签行、无 `red_run_` 行），并创建运行时证据目录 `.specify/specs/116-red-run-evidence/notes/`（FR-005, SC-002）。
- [ ] T002 [P] [blockedBy: T001] Capture the pre-change side of every diff premise in `.specify/specs/116-red-run-evidence/notes/pre-change-measurements.md` with command, reading and ISO date per row — implement 起始提交（`git rev-parse HEAD`）、镜像基线（`sync-mirrors.py --check --only shared --only templates --only skills/internal` → rc 0；templates 23 / skills/internal 140 / shared 134 逐字节一致）、`regen-command-copies.py --check` rc 0、`python3 scripts/python/run-determination.py --help` 的完整参数集捕获（含 `--red-first-refs`，供 T021 比对）、锚定 `^red_run_[a-z_]+=` 定义数 0（naive `red_run` 5 处均非 schema）、owner § Verification Vocabulary 起始行 99 且 red-run 内容 0、`templates/tasks-template.md` GATE-1…GATE-4 行 80–83、`templates/verification-log-template.md` smoke 键行 125–128、技能锚点（create-tasks:374、implement-feature:136/:181/:188、review-feature-quality:106）、六个既有守卫与 `tests/contract/test_gate_wiring_081.py` 均存在、FR 11 / SC 6 / STR 5、条款 26（10/8/8）（SC-004, SC-005, GATE-6）。
- [ ] T003 [P] [blockedBy: T001] Create the red-first evidence skeleton `.specify/specs/116-red-run-evidence/notes/red-first-evidence.md` with one slot per planned test group — owner 定义腿（present-once / mirror-identity / validity-claim rules）、fixture matrix 腿（自首跑即为绿：按 § Tests 的例外声明记录首跑读数与理由，不按红跑捕获）、carrier/gate/pointer 腿（carrier keys、gate row、claim-surface pointers、tasks/implement pointers）、review pointer 腿 — each red-first slot recording the three-element capture at the moment the leg first runs red — 逐字命令、实际退出码与失败清单（失败计数；运行器报告失败名时含失败名），按 owner `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 的 red-run record 指针表述（与 T006 同一时点的三元组同形，不复述要素定义）；when a slot binds a claim to the gate it MUST quote the GATE-5 row verbatim (id + name + check command) from this file § Completion Gate；失败测试名基线的路径与比较形式归 `/speckit.implement` 的 `**Test runs**` owner，本行只给指针（FR-003, FR-004, FR-011）。
- [ ] T004 [blockedBy: T001,T002] Verify the frozen clause coverage baseline `.specify/specs/116-red-run-evidence/coverage-baseline.txt`（tasks 生成时冻结：787 行、base-sha `0147a359eb6a`）— `--freeze` **只把基线文档打印到 stdout、从不写文件**：重跑 `python3 scripts/python/account-clause-coverage.py .specify/specs/116-red-run-evidence --freeze > <scratch>`，把 stdout 捕获到 `test-evidence/` 下的 scratch 文件，与冻结文件比较时排除 `base-sha` 头行（该头行嵌入当次 HEAD，永不与冻结值相等）；记录命令、读数与日期于 `notes/pre-change-measurements.md`；本 lane 只核读条款覆盖基线（GATE-3），不作 SC 声称；implement 预检按 `**Test runs**` owner 重新捕获并分类任何差异——MUST NOT 伪造空基线（GATE-3）。

**Checkpoint**: 夹具树与证据骨架存在；每个改前读数在任何编辑之前冻结。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫是本特性全部故事的红先被测对象；任何故事实现不得先于它存在并转红。

**CRITICAL**: 本阶段完成前，任何用户故事不得开始。

- [ ] T005 Author the structural guard `tests/contract/test_red_run_record.py` with the ten planned test functions — `test_owner_definition_elements_present_once`, `test_owner_mirror_identity`, `test_owner_validity_rule_and_claim_rule`, `test_fixture_matrix_classification`, `test_fixture_misaccept_zero`, `test_claim_surface_pointers`, `test_tasks_and_implement_pointers`, `test_carrier_keys_and_presence_condition`, `test_gate_row_present_and_conditional`, `test_review_pointer` — 内容断言只读 owner/carrier/模板/技能文件（其中 `test_owner_definition_elements_present_once` 同时断言 owner § The smoke record 的三字段行（行级计量：每字段恰一行，非子串出现次数）、exactly-one 语句（`exactly one per feature` 与 second-`smoke_command=` 缺陷句）与退出码句在场（规则以语句在场断言，无行/键行计量单位）——C-19 owner half；`test_owner_validity_rule_and_claim_rule` 同时断言 owner 有效性规则句（五腿）与失败名/`none reported:` 哨兵句在场——C-03/C-04 owner half；`test_carrier_keys_and_presence_condition` 同时断言载体 `smoke_exit_code` MUST be 0 规则句在场（断言按去 `# ` 注释前缀、折行连接的归一化应用）——C-19 carrier 补充断言）；fixture matrix 用测试本地分类器实现 owner 有效性规则（V1 全六腿：五键各恰一次、命令非空、退出码非零、计数正整数、names 排序/去重/计数相等或 `none reported:` 哨兵+依据、证据路径存在且非空；owner 路径胜出；`data-model.md` § E-1 投影为 V1），并由 owner 结构断言做漂移守卫；GATE 行的抽取-执行形式沿用 `tests/contract/test_gate_wiring_081.py`（把行内命令逐字提取并指向夹具）；全部夹具来自 T001；本行不写任何生产文件（FR-001, FR-002, FR-004, FR-005, FR-006, SC-001, SC-002）。
- [ ] T006 [blockedBy: T005] Run the guard through the single entry (see § Environment Prerequisites) before any story implementation — first assert collection is non-zero (10 tests), then run `tests/contract/test_red_run_record.py`; expect the owner/carrier/gate/pointer assertions red and the fixture-matrix legs green; capture the full stdout/stderr and exit status to `.specify/specs/116-red-run-evidence/test-evidence/red-first-guard-run.txt`，并**在同一时刻**把同一个红跑三元组（逐字命令、实际退出码、失败计数与失败名单）写入两处：`notes/red-first-evidence.md` 与 `.specify/specs/116-red-run-evidence/verification.md` 的本特性带标签 red-run 块（label + STR-001…STR-005，证据路径指向该捕获文件）——两处均为执行时捕获，MUST NOT 事后补写（FR-003, SC-006)。

**Checkpoint**: 守卫模块存在且按预期转红，红跑三元组已按执行时捕获留档。

---

## Phase 3: User Story 1 - 三元组只在一个地方定义，读一次即可判定任何红跑记录 (Priority: P1) 🎯 MVP

**Goal**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 承载唯一一份 red-run record 定义：五字段、块语法、有效性规则、声称规则、捕获时点与 dated teeth-check 的区分；任何读者读一次即可判定任一红跑记录。

**Independent Test**: 对 owner 文档跑结构契约测试：定义存在且要素名齐备、有效性/声称/捕获/teeth-check/前向条款在场、框架源无第二份三要素定义；对定义做变异（删除或弱化一条要素）守卫转红，复原后转绿（SC-001 演练）。

### Implementation for User Story 1

- [ ] T007 [US1] Author the owner subsection "The red-run record — five fields, one labeled block per red-first observation" in `shared/workflow/acceptance-hardening.md` § Verification Vocabulary after the smoke-record subsection — five field names verbatim（`red_run_command`、`red_run_exit_code`、`red_run_failing_count`、`red_run_failing_names`、`red_run_evidence_path`）、label line grammar `## Red-run record — <test-set label>`、executed-command-verbatim rule（`red_run_command` MUST 为实际执行的命令，逐字、单条 shell 命令；改写、归一化或事后拼合的命令 MUST NOT 被记录）、validity rule（五键各恰一次、命令非空、退出码非零、失败计数为正整数、失败名按排序去重后逗号分隔且条目数与计数相等——运行器未报告时为 `none reported:` 哨兵加依据（C-04）、证据路径存在且非空）、claim rule（仅完整记录使声称成立，否则 unsupported 且不得被读取/计数/报告）、closed four claim surfaces、capture-at-the-moment rule、dated teeth-check distinction（teeth-check 记录以字面标记 `teeth-check` 标注）、forward-only rule；smoke record、六值状态集、五步阶梯、四条件与 `Blocked` 文本一律不动（FR-001, FR-002, FR-003, FR-004, FR-010, FR-011; C-01…C-10）。
- [ ] T008 [US1] [blockedBy: T007] Mirror the shared pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only shared` then `--check --only shared`（相对 T002 记录无新增漂移）；`cmp shared/workflow/acceptance-hardening.md .specify/shared/workflow/acceptance-hardening.md` → identical；记录输出（FR-009; C-01 mirror half）。

### Verification for User Story 1

- [ ] T009 [US1] [blockedBy: T005,T006,T007,T008] Run the US1 verification through the single entry (see § Environment Prerequisites) against the owner and fixture legs (`-k "owner or fixture"`) of `tests/contract/test_red_run_record.py`; record the turning-green readings in `notes/red-first-evidence.md` and `test-evidence/us1-green.txt`; capture the SC-003 scans（owner 路径 + `§ Verification Vocabulary` 命中、按 FR-009 计量单位的重复定义计数 0——锚定 `^red_run_[a-z_]+=` 键行与 `^## Red-run record — ` 标签行，排除 owner/镜像/载体，naive `red_run` 对照与散文提及不计）into `test-evidence/sc003-pointer-scan.txt`. [green: contracts/red-run-record.contract.md#C-01] [green: contracts/red-run-record.contract.md#C-02] [green: contracts/red-run-record.contract.md#C-03] [green: contracts/red-run-record.contract.md#C-04] [green: contracts/red-run-record.contract.md#C-05] [green: contracts/red-run-record.contract.md#C-06] [green: contracts/red-run-record.contract.md#C-07] [green: contracts/red-run-record.contract.md#C-10]
- [ ] T010 [US1] [blockedBy: T009] Mutation drill for SC-001 — delete or weaken one element of the owner definition（e.g. 移除 `red_run_exit_code` 的有效性腿），re-run the owner legs and record the RED verdict；restore by exact reverse substitution（断言恢复后的字面量计数为 1，且该文件 `git diff` 为空），re-run and record the GREEN verdict；both runs（command, output, exit status）into `test-evidence/sc001-mutation-drill.txt`（SC-001）。

**Checkpoint**: owner 定义唯一且可判定；变异演练证明守卫会因定义被削弱而转红、复原即转绿。

---

## Phase 4: User Story 2 - 红跑在发生的那一刻被记录，声称者在收口前被门禁核验 (Priority: P1)

**Goal**: 生成与执行面在红跑发生时立即捕获三元组：create-tasks 的证据义务按 owner 指针表述；implement-feature 的红观测在执行时写入命令、退出码、失败数/失败名；特征级记录进入 `verification.md`；凡声称 red-first 的特性，其 Completion Gate 含一项机器可核验的检查，缺记录即阻断收口。

**Independent Test**: 在夹具特性上分别放入完整记录、逐要素缺失的记录、退出码 0 的「红跑」与零失败的「红跑」；生成的门禁项对完整记录放行，对其余全部阻断并点名缺失要素（SC-002）。

### Implementation for User Story 2

- [ ] T011 [P] [US2] [blockedBy: T006] Add the labeled `red_run_*` block form to `templates/verification-log-template.md` beside the smoke record — label line plus the five keys exactly once per block in the same `key=value` shape as the smoke record; state the presence condition（每次红跑观测一块；特性声称 red-first 时出现、否则零块）、the names' sorted/de-duplicated comma-separated form、the none-reported case、the declared-projection statement（该块是 owner 的投影、不得拓宽任何取值域）, and reach the field definitions/block grammar/validity rule by pointer to the owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary；smoke 记录语句与键不动（FR-005; C-09, C-14）。
- [ ] T012 [P] [US2] [blockedBy: T006] Add the conditional GATE-5 row to `templates/tasks-template.md` § Completion Gate — emission condition（特性声称 red-first 时发出；无声称的特性删除该行）、machine-checkable commands A–E over the feature's `verification.md`（一次 `awk` 块扫描；`grep -cE` 全量与 `grep -cE '=[1-9][0-9]*$'` 非零/正整数模式计数相等；每条 evidence path `test -s` 存在且非空；命令值非空——`grep -cE '^red_run_command='` 与 `grep -cE '^red_run_command=.+'` 计数相等）、RUN→READ 确认（names/count 一致或 `none reported:` 哨兵 + 依据；每条声称引用的标签存在且覆盖同一测试集合；失败时点名缺失或无效要素）、failure semantics（缺失或无效即失败并阻断收口）；条件集 owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，不复述 schema；GATE-1…GATE-4 文本不动（FR-006; C-15, C-16, C-17）。
- [ ] T013 [P] [US2] [blockedBy: T006] Edit `skills/internal/create-tasks/SKILL.md` — rewrite the § Runtime-evidence landing points bullet for `<spec-dir>/notes/red-first-evidence.md` so the entry is the red-run record captured at the moment of the run, phrased by owner pointer（path + `§ Verification Vocabulary`）and never restating the field set; retain the gate-quote rule unchanged; add the Tests-Mode emission duty sentence（Tests Mode ON 且存在非迁移/回归例外的红先行测试时，生成的 tasks.md 携带 red-first 证据义务并发出 red-run 门禁项，row skeleton per `templates/tasks-template.md` § Completion Gate）（FR-004, FR-006, FR-011; C-11, C-12）。
- [ ] T014 [P] [US2] [blockedBy: T006] Edit `skills/internal/implement-feature/SKILL.md` § TDD with failure attribution first — require that the run observing a red-first test's red state records the red-run record at that moment into `<spec-dir>/notes/red-first-evidence.md` and the feature's `verification.md` block, by owner pointer; state that backfilling after the implementation lands, a green run, or a re-run against a changed tree MUST NOT produce red-first evidence; `**Test runs**` bullet untouched（FR-003, FR-004, FR-011; C-13）。
- [ ] T015 [US2] [blockedBy: T011,T012,T013,T014] Mirror the US2 pairs — `python3 .specify/scripts/python/sync-mirrors.py --write --only templates --only skills/internal` then `--check`（相对 T002 无新增漂移）；`cmp` each of the four pairs: `templates/verification-log-template.md`, `templates/tasks-template.md`, `skills/internal/create-tasks/SKILL.md`, `skills/internal/implement-feature/SKILL.md` vs their `.specify/` mirrors; 记录输出（FR-009; C-24 partial — 认领在 T022）。

### Verification for User Story 2

- [ ] T016 [US2] [blockedBy: T005,T006,T011,T012,T013,T014,T015] Run the US2 verification through the single entry (see § Environment Prerequisites) against the carrier/gate/pointer legs (`-k "carrier or gate or pointers"`); the gate leg extracts the GATE-5 row's commands from `templates/tasks-template.md` and runs them as written against the `complete`、`two-blocks` 与 `none-reported` fixtures（must pass）and against each shell-checkable invalid fixture — `two-blocks-missing-key`、`missing-command`、`missing-exit-code`、`missing-failing-count`、`missing-failing-names`、`missing-evidence-path`、`empty-command`、`exit-zero`、`zero-failing`、`unresolved-evidence-path`、`duplicate-key`、`orphan-key`（must fail；shell 检查只断言非零退出，点名归 RUN→READ 步骤）；`names-count-mismatch`、`names-unsorted`、`names-duplicated` 三份负例由 fixture matrix 的分类器腿（T009 的 `-k fixture`）判拒；record in `notes/red-first-evidence.md` and `test-evidence/us2-green.txt`. [green: contracts/red-run-record.contract.md#C-08] [green: contracts/red-run-record.contract.md#C-09] [green: contracts/claim-surfaces.contract.md#C-11] [green: contracts/claim-surfaces.contract.md#C-12] [green: contracts/claim-surfaces.contract.md#C-13] [green: contracts/claim-surfaces.contract.md#C-14] [green: contracts/claim-surfaces.contract.md#C-15] [green: contracts/claim-surfaces.contract.md#C-16] [green: contracts/claim-surfaces.contract.md#C-17]

**Checkpoint**: 四个生产面按 owner 指针接线；GATE-5 行对完整夹具放行、对每个无效夹具转红并点名要素。

---

## Phase 5: User Story 3 - 无证据的声称被审计为「不成立」，而不是静默放行 (Priority: P2)

**Goal**: review 与特性详情中的 red-first 散文声称与记录对账：能解析到完整记录则成立，否则标为 unsupported 并撤回或改写；重建与绿色运行不得充当证据；既有 dated 记录只作 dated record 被引用。

**Independent Test**: 读取 review 技能的 Acceptance honesty P0 条款：red-first 声称的从句携带 owner 指针，且不复述字段集；缺记录即 P0。

### Implementation for User Story 3

- [ ] T017 [US3] [blockedBy: T006] Extend the Acceptance honesty P0 clause in `skills/internal/review-feature-quality/SKILL.md` — a red-first claim that does not resolve to a complete record per `shared/workflow/acceptance-hardening.md` § Verification Vocabulary is a P0 by pointer; the sentence MUST NOT restate the field set; the existing P0 wording and the finding-form fields stay（FR-002, FR-007; C-18）。
- [ ] T018 [US3] [blockedBy: T017] Mirror the US3 pair — `python3 .specify/scripts/python/sync-mirrors.py --write --only skills/internal` then `--check`；`cmp skills/internal/review-feature-quality/SKILL.md .specify/skills/internal/review-feature-quality/SKILL.md` → identical（FR-009）。

### Verification for User Story 3

- [ ] T019 [US3] [blockedBy: T005,T006,T017,T018] Run the US3 verification through the single entry (see § Environment Prerequisites) against the review pointer leg (`-k "review"`); record the reading（clause present, owner pointer resolves, no field-set restatement）in `notes/red-first-evidence.md` and `test-evidence/us3-green.txt`; capture the post-T017 SC-003 pointer scans（owner 路径 + `§ Verification Vocabulary` 命中、按 FR-009 计量单位的重复定义计数 0——此时 review 指针已于 T017 落盘）into `test-evidence/sc003-pointer-scan-post-review.txt`. [green: contracts/claim-surfaces.contract.md#C-18]

**Checkpoint**: 审计面按 owner 指针拒绝无证据声称；三个故事全部独立可测。

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: 收口加法性、零引擎变更、分发一致与本特性自身的 dogfooding 记录。

- [ ] T020 [blockedBy: T019] Re-run the six named existing guards through the single entry (see § Environment Prerequisites) — `tests/contract/test_acceptance_state_machine.py`, `test_closure_acceptance_check.py`, `test_acceptance_schema_ownership.py`, `test_acceptance_premises.py`, `test_acceptance_review_composition.py`, `test_measurement_instruments.py`; record outputs in `test-evidence/additivity-guards.txt`, proving the smoke record's three fields and its one-per-feature/exit-code rule statements, the six-value set, the ladder/four conditions/`Blocked` rows stay green without edit（FR-008；owner/carrier 的语句级断言在 T009/T016 的 guard 腿完成——三字段行按行级计量、规则按语句在场断言，本行重跑既有守卫给出零新增失败名证据）. [green: contracts/additivity-distribution.contract.md#C-19] [green: contracts/additivity-distribution.contract.md#C-20] [green: contracts/additivity-distribution.contract.md#C-21]
- [ ] T021 [blockedBy: T020] Prove the two engines untouched — `git diff --name-only <notes/pre-change-measurements.md 记录的 implement 起始提交> -- scripts/python/closure-acceptance-check.py scripts/python/run-determination.py` empty; `python3 scripts/python/run-determination.py --help` parameter set（含 `--red-first-refs`）unchanged vs the T002 capture; record in `test-evidence/additivity-engines.txt`（FR-008）. [green: contracts/additivity-distribution.contract.md#C-22] [green: contracts/additivity-distribution.contract.md#C-23]
- [ ] T022 [blockedBy: T021] Verify distribution parity — `python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal` against the T002 frozen baseline with no NEW drift; `cmp` each of the six changed pairs（owner、carrier、tasks-template、三技能）; `python3 scripts/python/regen-command-copies.py --check` rc 0（templates/commands 未改，PA6）; record in `test-evidence/distribution-parity.txt`（FR-009, SC-005）. [green: contracts/additivity-distribution.contract.md#C-24]
- [ ] T023 [blockedBy: T022] Assert the change set stays inside the declared structure — every changed/added path（against the implement-start commit and the untracked list；排除 implement Wrap-up 写入的日期化记录类存储 `.specify/{session,feedback,exec-quant,knowledge}/**`——逐文件新增、非交付物）belongs to the allowed set derived mechanically from `plan.md` § Project Structure, which is exactly: (a) the six edited source files（`shared/workflow/acceptance-hardening.md`、`templates/verification-log-template.md`、`templates/tasks-template.md`、`skills/internal/create-tasks/SKILL.md`、`skills/internal/implement-feature/SKILL.md`、`skills/internal/review-feature-quality/SKILL.md`）; (b) the guard `tests/contract/test_red_run_record.py`（只读）and the fixture tree `tests/fixtures/red-run-evidence/`（只读，not distributed）; (c) the six `.specify` runtime mirrors named in `plan.md` § Mirror Obligations（该小节位于 § Project Structure 内）; (d) the spec-tree paths `.specify/specs/116-red-run-evidence/notes/`、`.specify/specs/116-red-run-evidence/test-evidence/`（其下全部证据文件）、`coverage-baseline.txt`、`baseline-failed.txt`，以及本目录的 `tasks.md`（implement 翻转任务 sigil，DoD-1）与 implement 新建的 `verification.md`（T006 写入 red-run 块与 SC 状态）; no new `scripts/` file, no engine action, no store/scanner/scheduler root; record the change list in `test-evidence/change-set.txt`（FR-008）. [green: contracts/additivity-distribution.contract.md#C-25]
- [ ] T024 [blockedBy: T023] Prove zero NEW failure names and carrier field parity — capture the current failed-name list with `--names-out` into `test-evidence/current-failed.txt` over the six named guards; `comm -13 .specify/specs/116-red-run-evidence/baseline-failed.txt .specify/specs/116-red-run-evidence/test-evidence/current-failed.txt` must be empty（基线 owner：`/speckit.implement` `**Test runs**`；并确认该基线覆盖六个守卫）；assert `grep -oE '^smoke_(command|exit_code|evidence_path)=' templates/verification-log-template.md | sort | uniq -c` shows each key exactly 1（键行级计数——仅适用于三字段；`smoke_exit_code` MUST be 0 规则句与 owner exactly-one 语句由 guard 以语句在场断言，无行/键行计量单位，见 T009/T016 腿）; record in `test-evidence/additivity-regression.txt`（FR-008, SC-004）. [green: contracts/additivity-distribution.contract.md#C-26]
- [ ] T025 [blockedBy: T024] Execute all six quickstart scenarios exactly as written in `.specify/specs/116-red-run-evidence/quickstart.md`（S-1/S-2 re-run；S-3…S-6 against the landed artifacts）and record command, output, exit status and teardown per scenario in `notes/quickstart-run.md`（SC-005, SC-006）。
- [ ] T026 [blockedBy: T025] Close the verification input — capture the feature smoke（full guard module through the single entry, exit 0）to `test-evidence/smoke.txt`; check（不重写）that `.specify/specs/116-red-run-evidence/verification.md` carries the feature's own labeled red-run block written at the T006 capture time（label + STR-001…STR-005 与 T006 捕获一致, names sorted/de-duplicated with count equality, evidence path `test-evidence/red-first-guard-run.txt` exists non-empty）plus the smoke record；若块或取值不一致按 FR-003 判失败并回溯到捕获点，MUST NOT 以事后补写修复；assemble `test-evidence/verification-input.md` with SC-001…SC-006 status/command/evidence pointers（SC-001/SC-002 on the final path carry `pass`）and `deferred_tasks=`; run the GATE-5 commands as written in this file § Completion Gate against `verification.md` and record the output in `test-evidence/gate5-self-check.txt`（FR-006, SC-006）。

**Checkpoint**: 加法性与分发证据齐备；quickstart 有实录；本特性自身的红跑记录通过 GATE-5 自检；验收输入可直接派生 `verification.md` 的 SC 状态。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始。
- **Foundational (Phase 2)**: 依赖 Setup（T001 夹具树）——阻塞全部用户故事。
- **User Stories (Phase 3–5)**: 依赖 Foundational 的红跑捕获（T006）；US1 与 US2 为 P1，US3 为 P2。
- **Polish (Phase 6)**: 依赖全部用户故事完成（T019 之后收口）。

### User Story Dependencies

- **US1（P1）**: 依赖 Foundational；产出 owner 唯一 schema 与变异演练证据。
- **US2（P1）**: 依赖 Foundational 与 US1 的 owner（指针目标必须存在）；产出载体块、GATE-5、三处（carrier/gate/two skills）接线与夹具判定。
- **US3（P2）**: 依赖 Foundational 与 US1 的 owner；产出 review 审计指针。
- **Polish**: 依赖全部故事的实现与验证行；每条收口检查读取最终树。

### Within Each User Story

- 测试已由 Foundational 先行编写并转红（T005/T006）；故事内先实现、后验证。
- 同一文件（owner、carrier、模板、技能）按行序串行；镜像行紧随其源编辑。
- 每个故事的验证行是 `[green:]` 认领点；测试编写行不认领。
- fixture-matrix 腿是 A-04 之外的已知形态：它是测试本地分类器的自测，自首跑即为绿，不构成 red-first 声称；其余生产面新增腿均为新行为契约测试，严格红先。

### Parallel Opportunities

- Setup 的 T002 与 T003 写目标不同，可并行（T004 与 T002 共用 `notes/pre-change-measurements.md` sink，故串行排在 T002 之后）。
- US2 的 T011/T012/T013/T014 写目标逐一不同，可并行；T015 收口镜像。
- 其余行共享同一文件或同一 `[green:]` 认领点，按行序串行。

---

## Parallel Example: User Story 2

```bash
# Launch the four US2 implementation rows together (distinct write targets):
Task: "Add the labeled red_run_* block form to templates/verification-log-template.md"
Task: "Add the conditional GATE-5 row to templates/tasks-template.md § Completion Gate"
Task: "Edit skills/internal/create-tasks/SKILL.md (emission duty + landing point)"
Task: "Edit skills/internal/implement-feature/SKILL.md (red-observation capture duty)"
```

---

## Implementation Strategy

### MVP First

**MVP scope**: 两个 P1 故事（US1 + US2）。US1 单独只是定义、无人生产也无人核验；US2 单独没有可解析的 owner 指针可指——二者共同构成一次可用增量（定义 + 捕获 + 门禁）。US3 是审计面（P2），Polish 是加法性与分发收口。

1. Complete Phase 1: Setup（夹具树、证据骨架、改前读数、覆盖基线核读）。
2. Complete Phase 2: Foundational（结构守卫 + 红跑捕获）。
3. Complete US1 + US2，各自通过检查点。
4. **STOP and VALIDATE**: 按 SC-001 与 SC-002 的独立测试标准验证 MVP。
5. 交付 US3 → Polish。

### Incremental Delivery

1. Setup + Foundational → 守卫与红跑证据就绪。
2. US1 → 唯一 owner schema + 变异演练。
3. US2 → 四个生产面接线 + GATE-5 夹具判定。
4. US3 → 审计面指针。
5. Polish → 加法性、分发一致、quickstart 实录与 dogfooding 自检。

### Parallel Team Strategy

单执行体（本线执行序列见 § Concurrency reading）。若后续拆并行：US2 的四行可按上表 `[P]` 分组；owner、各证据 sink 与镜像 fan-out 永不由两个执行体同时写。

---

## Notes

- **`[green:]` 分区**：26 条全部由验证/收口行认领（T009 八条、T016 九条、T019 一条、T020 三条、T021 两条、T022/T023/T024 各一条），测试编写行不带 `[green:]`；`validate-tasks.py` 的四项 green 检查应零 ERROR；已知 1 条 `green-cross-phase` WARN（red-run-record 契约的 C-08/C-09 属 US2 声称面、按交付顺序晚于 C-10 认领），逐条裁定记录在 `test-evidence/tasks-validator.txt`。
- **测量陷阱**：条款计数单位是行首 `- **C-NN**` 定义行（`grep -c 'C-'` 会误计正文引用，实测 24/21/23）；FR/SC 计数单位是行首定义行（naive `FR-`/`SC-` 命中 32/13）；owner 重复定义扫描按 FR-009 计量单位计——行首 `red_run_<field>=` 键行与 `## Red-run record — ` 标签行，排除 owner/镜像/载体（散文提及与 naive `red_run` 5 处均不计）。
- **变异演练恢复纪律**（T010）：精确反向替换复原，断言恢复字面量计数为 1 且该文件 `git diff` 为空，再重跑取证；MUST NOT 以 `cp` 退出码充当复原证明。
- **门禁绑定引文**（T003/T006）：`notes/red-first-evidence.md` 中绑定门禁的槽位必须逐字引用 GATE-5 行（id + 名称 + 检查命令），不得只写 id。
- **计划外观察（已披露）**：`features.md` 行 116 与详情文件的 plan dated 条目仍以 RR/CS/AD 记条款方案；见 § Feature Integration Review，本阶段不回溯改写。
- **PLAN-EDIT**: 无。本文件未改动任何 plan-owned 路径。