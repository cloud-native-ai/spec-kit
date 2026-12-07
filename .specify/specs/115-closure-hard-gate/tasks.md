# Tasks: Closure Hard Gate（闭合硬门）

**Requirement ID**: 115
**Requirement Key**: `115-closure-hard-gate`
**Related Feature**: 115 Closure Hard Gate（闭合硬门） — `.specify/features.md` 行 115；本阶段维持 `Planned`，不推进生命周期（翻转归 implement 按 `shared/workflow/acceptance-hardening.md` § Feature Status 执行）
**Input**: Design documents from `.specify/specs/115-closure-hard-gate/`
**Prerequisites**: plan.md（Technical Context / Project Structure / Mirror Obligations / EP-001…EP-008 / Inherited Blockers）、requirements.md（6 FR / 6 SC / A-01…A-07 / 2 条 clarify 裁决 / STR-001…STR-004）、research.md（M-01…M-22 / D-1…D-8）、data-model.md（E-1…E-7 / I-1…I-12）、contracts/ ×2（C-101…C-112 与 C-201…C-208，共 20 条款）、quickstart.md（S-1…S-6 + teardown）、feature-ref.md

**Tests Mode**: ON（Constitution Principle IV "Test-First & Contract-Driven Implementation" — "Write or update tests BEFORE implementing new behavior (Red-Green-Refactor)" 且 "Critical flows MUST have automated regression coverage"；FR-005 自身要求契约测试红先绿后并经 `scripts/bash/run-tests.sh` 唯一入口运行。守卫形态 = 单一契约测试模块 `tests/contract/test_closure_hard_gate.py` 的五个组（plan D-4：不为同一模块拆子模块）；五组测试全部在 Foundational 阶段先于任何源编辑落盘，红腿先于实现留存（C-206），各用户故事阶段承担把本故事组转绿的验证行——此即本特性的测试分区声明。）

**Organization**: 按用户故事组织——US1（执行侧记录：没有记录就没有闭合，P1）、US2（U4 双读数独立校验，P1）、US3（单一所有者与零判定变更，P2）。US1 与 US2 同为 P1，二者合起来才是完整机制（只记录不独立读取 = 半个机制），故 MVP = US1 + US2。

## Definition of Done (DoD)

- DoD-1: 全部任务行为 `[X]`；若出现 `[~]`，其理由逐条记录在 `verification.md` 的 `deferred_tasks=`。
- DoD-2: 交付面齐备——owner 小节 `### The record-based hard gate at implement close-out`（`shared/workflow/acceptance-hardening.md` § Feature Status，四 `Blocked` 转换表之后、`### Never regress` 之前）、驱动 `**阶段增补读数（115）**` 段（`skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification，114 段之后）、`templates/commands/implement.md` 与 `skills/internal/implement-feature/SKILL.md` 各一行指针、守卫模块 `tests/contract/test_closure_hard_gate.py`。
- DoD-3: 硬门义务的定义只在 owner 小节出现一次；固定文件名 `closure-verdict.json` 在扫描域（`shared/`、`skills/`、`templates/`）恰出现于 owner 小节与驱动段两处；两条指针行可解析、不含第二定义段、理由集、阈值、退出码取值或固定文件名。
- DoD-4: 守卫模块 16 支测试经唯一入口全绿；红腿（命令、真实输出、退出码、逐测红因）记录在 `notes/red-first-evidence.md`，且红腿先于任何源编辑运行。
- DoD-5: 判定引擎与哨兵声明逐字节等于 C-201 的 SHA-256 钉值；owner 四条件与四转换文本原样；SC-003 模块集失败名相对 implement 起点冻结基线零新增，既有失败名与两类成因在 `verification.md` 具名披露。
- DoD-6: 声明扇出包含性守卫绿——实现阶段前哨读数（T022/T023）与驱动 U4 的收口后判定读数（§ 收口后读数（驱动 U4，非任务行））双绿；集合之内的六类结构不变量（C-205：副本内容相等、驱动参考字面量、新增测试名集合、状态载体单元格、spec 目录 implement 切片含 `tasks.md` 标记变化、阶段记账形态）全绿；三处 `.specify/` 镜像与四个 per-tool 副本相对基线零新增漂移；集合之外（含判定引擎脚本、哨兵声明与任何既有测试/夹具）零变更。
- DoD-7: SC-001…SC-006 在 `verification.md` 逐条记录状态与证据指针；`final` 路径判据记 `pass` 并带 smoke 记录（`smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=` 存在且非空）；本特性自身收尾按新门执行——`verification.md` 记录的 `test-evidence/closure-verdict.json` 载荷 `verdict: accept` 先于两载体翻转与 `IMPLEMENT-DONE`。

**DoD Status**: pending

## Completion Gate

- GATE-1: 任务文件结构合法 — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/115-closure-hard-gate/tasks.md` exit 0（0 error；WARN 逐条裁定并记录在 `test-evidence/tasks-validator.txt`）。
- GATE-2: 跨产物一致 — check: `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/115-closure-hard-gate --stage tasks --repo .` 输出 `decision=pass` 且 errors=0（advisory 逐条裁定，记录在 `test-evidence/tasks-pre-analyze.txt`）。
- GATE-3: 条款与 FR 覆盖 — check: `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/115-closure-hard-gate` exit 0：20 条款各恰认领一次（两份契约的 `[green:]` 认领全部可解析），FR 6/6，无未覆盖项，且打印反空真的认领计数。
- GATE-4: `final` 路径成功判据 + smoke 记录 — check: `verification.md` 中 `**Path**` 为 `final` 的 SC-001 与 SC-002 全部 `pass`，且 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`（存在且非空）齐备（条件集 owner：`shared/workflow/acceptance-hardening.md` § Gates；本行只给检查，不复制阈值）。
- GATE-5: 守卫模块全绿 — check: `bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py` exit 0（见 § Environment Prerequisites），16 支测试全过。
- GATE-6: 镜像与副本收敛 — check: `python3 scripts/python/sync-mirrors.py --check` 与 `python3 scripts/python/regen-command-copies.py --check` 均 exit 0，且相对 `notes/pre-change-measurements.md` 记录的基线零新增漂移成员。
- GATE-7: 无未完成任务 — check: `grep -cE '^- \[[ >]\]' .specify/specs/115-closure-hard-gate/tasks.md` 返回 0。

## Environment Prerequisites

- CPython: **available** — probe: `python3 --version` → `Python 3.11.11`；`/usr/local/bin/python3 --version` → `Python 3.11.11` @ 2026-11-30；affected: 全部引擎行与测试行。
- pytest（经唯一测试入口 `scripts/bash/run-tests.sh`）: **default ladder unavailable / pinned interpreter available** — probe: `bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，rc **1**；`SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_workspace_guard.py --collect-only -q` → `4 tests collected in 0.13s`，rc **0** @ 2026-11-30；plan 期同一解释器实测 `pytest 8.4.2`（`test-evidence/plan-baseline-closure-run.txt` 头部）；affected: 全部测试执行行（T006、T009、T013、T017、T018、T019、T022、T023）。
- bash / git: **available** — probe: `bash --version` → `GNU bash, version 4.4.20(1)-release`；`git --version` → `git version 2.43.5` @ 2026-11-30；affected: 镜像 / 副本 / 证据行。
- 容器运行时 / 镜像仓库 / 活集群 / 外网: **none** — 本特性全部动作是本地文本读写、`git`、CPython 与既有 CLI，无构建、无拉取、无网络、无守护进程 @ 2026-11-30；affected: none。

**A13 boundary**（owner: `shared/workflow/acceptance-hardening.md` § Gates — 本注为指针，不是第二规则）：本节只记录**任务生成期**的探测裁定；planning 期的承重前提归 `plan.md` § Execution Premises，来自依赖特性的记录归 `plan.md` § Inherited Blockers。同一事实写入其中两处即是缺陷。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可与同阶段其它 `[P]` 行并行（写目标逐行不同、无未完成依赖）。
- **[Story]**: 用户故事标签（`[US1]`…`[US3]`），只出现在用户故事阶段的任务行；Setup / Foundational / Polish 阶段零 `[US` 标记。
- **[blockedBy: T001,T002]**: 显式依赖标签；被列任务全 `[X]` 前不得开始本行。仅阶段顺序关系时不写。
- **[green: <contract>#<clause>]**: 绿点认领——本行是把该条款首次转绿的验证行；契约路径相对本文件目录解析。20 条分区见 § Clause Coverage & Green Partition，每条恰一行认领。
- 每行必须单行完成（含文件路径与全部标签），不得换行续写。

### Task State Sigil (REQUIRED)

- `- [ ]` — Open；`- [>]` — Claimed（多代理运行用）；`- [X]` — Closed；`- [~]` — Deferred（理由记录在 `verification.md` 的 `deferred_tasks=`）。

## Path Conventions

- **框架源（编辑面）**: `shared/workflow/`、`skills/external/sdd-loop-driver/references/`、`skills/internal/implement-feature/`、`templates/commands/`、`tests/contract/`。
- **生成面（MUST NOT 手改）**: `.specify/shared/**`、`.specify/skills/**`（`sync-mirrors.py` 投影）；四个 per-tool 命令副本 `.claude/commands/speckit.implement.md`、`.github/prompts/speckit.implement.prompt.md`、`.qoder/commands/speckit.implement.md`、`.opencode/command/speckit.implement.md`（`regen-command-copies.py` 生成）；`.specify/templates/commands/` 已退役，无镜像。
- **证据落点（本特性）**: `notes/` 下的 `red-first-evidence.md`、`quickstart-run.md`、`pre-change-measurements.md`；spec 根下的 `coverage-baseline.txt`；`test-evidence/` 下的 `suite-baseline-names.txt`、`suite-comparison.txt`、`mirror-parity.txt`、`fanout-guard-run.txt`、`guard-full-run.txt`、`stage-evidence-index.md`、`smoke-closure-verdict.json`、`smoke-closure-verdict-block.json`、`closure-verdict.json`、`tasks-validator.txt`、`tasks-pre-analyze.txt`；临时载荷目录 `.specify/.tmp/implement-115-quickstart/`（已忽略，teardown 清除）。
- **只读面（零修改）**: `scripts/python/closure-acceptance-check.py`、`shared/declarations/facts/driver-completion-sentinels.yaml`、`tests/fixtures/acceptance-hardening/**`、全部既有测试文件、requirements / plan / research / data-model / contracts / quickstart / feature-ref（plan-owned）。
- **共享写入面（串行）**: `notes/red-first-evidence.md`、`test-evidence/mirror-parity.txt`、`verification.md`——同一文件永不由两行并行写。

## Requirement Coverage Map

| FR | Rows | FR | Rows | FR | Rows |
|----|------|----|------|----|------|
| FR-001 | T007, T009, T010, T024 | FR-003 | T011, T012, T013 | FR-005 | T005, T006, T009, T013, T017, T018, T019, T022, T023 |
| FR-002 | T007, T008, T009 | FR-004 | T014, T015, T016, T017 | FR-006 | T018, T019, T022, T023 |

| SC | Rows |
|----|------|
| SC-001 | T009, T010, T024 |
| SC-002 | T011, T013 |
| SC-003 | T004, T018, T019, T020 |
| SC-004 | T017 |
| SC-005 | T020, T021, T022 |
| SC-006 | T005, T006, T023 |

**声明支持行**（无直接 FR/SC 锚，按证据支撑登记）：T001（证据落点）、T002（实现前测量）、T003（覆盖基线冻结，支撑 GATE-3）。

## Clause Coverage & Green Partition

20 条机器可判定条款逐条恰认领一次；测试编写行（T005）只认领其字节钉（C-201）。认领行序与条款序号在两份契约内单调，唯两处按交付时序逆序（见行内说明）：C-206（红先，必须早于一切实现）与 C-203/C-202（单一定义与基线比较，只能在编辑后判定）——契约按主题分组、序号不表交付时序，故保留真实绿点位置。

| Contract | Clause | Pinning test / reading | Green point |
|----------|--------|------------------------|-------------|
| `contracts/hard-gate-obligations.contract.md` | C-101 | `test_owner_subsection_present_with_four_elements` | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-102 | `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition` | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-103 | `test_execution_side_obligations_present` | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-104 | `test_block_forbids_flip_and_signal_clause` | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-105 | `test_execution_side_obligations_present`（exit-2 要素） | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-106 | `test_execution_side_obligations_present`（确切树要素） | T009 |
| `contracts/hard-gate-obligations.contract.md` | C-107 | `test_u4_additive_readings_present` | T013 |
| `contracts/hard-gate-obligations.contract.md` | C-108 | `test_u4_failure_modes_named` | T013 |
| `contracts/hard-gate-obligations.contract.md` | C-109 | `test_pointer_lines_reach_owner_anchor` | T017 |
| `contracts/hard-gate-obligations.contract.md` | C-110 | `test_fixed_name_site_census`, `test_payload_fixed_name_at_declared_sites` | T017 |
| `contracts/hard-gate-obligations.contract.md` | C-111 | `test_zero_change_boundary_names` | T018 |
| `contracts/hard-gate-obligations.contract.md` | C-112 | `test_waiver_reproduction_clause`（全模块复跑 attest） | T023 |
| `contracts/stability-boundary.contract.md` | C-201 | `test_engine_and_sentinel_byte_identity`（SHA-256 钉字面量） | T005 |
| `contracts/stability-boundary.contract.md` | C-202 | SC-003 模块集名称级比较读数（T019 入证据与 `verification.md`） | T019 |
| `contracts/stability-boundary.contract.md` | C-203 | `test_single_definition_scan` | T017 |
| `contracts/stability-boundary.contract.md` | C-204 | `test_declared_fanout_containment` | T022（前哨读数）+ 驱动 U4（收口后判定读数） |
| `contracts/stability-boundary.contract.md` | C-205 | `test_in_set_structural_invariants` | T022（前哨读数）+ 驱动 U4（收口后判定读数） |
| `contracts/stability-boundary.contract.md` | C-206 | 红腿记录 `notes/red-first-evidence.md` | T006 |
| `contracts/stability-boundary.contract.md` | C-207 | 全模块复跑（判定全部为确定性程序） | T023 |
| `contracts/stability-boundary.contract.md` | C-208 | 全模块复跑（既有夹具零修改） | T023 |

## Measured Premises（生成期复测 2026-11-30，HEAD 864d86603）

| Premise | Re-derivation command | Real output |
|---------|-----------------------|-------------|
| 需求条目计数（FR / SC） | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' .specify/specs/115-closure-hard-gate/requirements.md`；同法 `SC-` | **6 / 6** |
| 契约条款数（逐文件） | `grep -cE '^\*\*C-[0-9]+' .specify/specs/115-closure-hard-gate/contracts/*.md` | hard-gate-obligations **12** / stability-boundary **8**；合计 **20**。**陷阱形**：`grep -c 'C-'` 把正文引用一并计入（实测 **17 / 18**），计量单位是行首 `**C-NNN**` 条款定义行 |
| 引擎与哨兵字节钉 | `sha256sum scripts/python/closure-acceptance-check.py shared/declarations/facts/driver-completion-sentinels.yaml` | `ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc` / `892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7`（与 C-201 钉值一致） |
| 固定文件名扫描域现状 | `grep -rn "closure-verdict.json" shared/ skills/ templates/ \| wc -l` | **0**（实现后 MUST 为 **2**：owner 小节 + 驱动段） |
| 镜像 / 副本基线 | `python3 scripts/python/sync-mirrors.py --check`；`python3 scripts/python/regen-command-copies.py --check` | 镜像 rc **0**（`ok shared/ == .specify/shared/ (134 files, byte-identical)`，全部对逐字节一致）；副本 rc **0**（`OK: all per-tool command copies match the source templates.`） |
| 基准提交存在 | `git rev-parse 6a8757bea6fc619dc914fc9fcb9267b554b23198` | `6a8757bea6fc619dc914fc9fcb9267b554b23198` |
| 复用夹具存在 | `ls tests/fixtures/acceptance-hardening/positive tests/fixtures/acceptance-hardening/smoke-mutation` | 两目录均在 |
| 生成期变更区间 | `git diff --name-only 6a8757bea6fc619dc914fc9fcb9267b554b23198..HEAD \| wc -l` | **30** 个 tracked 路径：28 个落在显式成员类内 + `.specify/exec-quant/records/` 2 个（属声明驱动的阶段记账类，见 § Surfaced Anomalies 第 1 条的关闭记录） |
| 测试入口与解释器 | 见 § Environment Prerequisites | default ladder rc **1**（无 pytest 解释器）；pinned `SPECKIT_PYTHON=/usr/local/bin/python3` rc **0** |

## Surfaced Anomalies（fast-fail 披露）

1. **声明扇出的阶段记账类枚举不全（tasks 期披露；analyze 修复轮已关闭）**：C-204 / `data-model.md` E-7 的阶段记账类原枚举五个目录（`session`、`feedback`、`retention`、`state`、`knowledge`），漏掉强制 Wrap-up 还写的 `.specify/exec-quant/records/`（生成期实测：base..HEAD 区间内 2 个该类文件，见 § Measured Premises 末行）。该类在合同中被标注为「104 先例的 process-evidence 类」，且 `research.md` D-6 明确沿用 104 守卫形态——其豁免集从 `shared/declarations/facts/runtime-store-layout.yaml` 读取（`exec-quant` 是已声明 store）——故唯一与已记录意图一致的读法是「类 = 声明驱动的 process-evidence 类，五个名字是部分投影」。**关闭形态（analyze 修复轮）**：C-204 的记账类改为声明驱动（`runtime-store-layout.yaml` 的 store 根集 + `.specify/state/`，派生成员含 `.specify/exec-quant/records/`，不逐字枚举），C-205 增加声明集与机械推导集的等式守卫，SC-005 改为引用 plan 声明类别；T022 按声明驱动类实现并记录派生等式读数。
2. **EP-007 前置被证伪（plan 期已披露，本阶段承襲）**：closure 判定面既有 **16** 个失败名（7 个 stale audit-fixture registry 路径 + 9 个 host-dependent loop-state start-token 夹具），RS-001 的「既有契约测试现存且通过（实测）」在本机不成立。判据取 SC-003 自带的冻结基线 + 名称级比较（EP-007 fallback）；T004 在 implement 起点重冻基线，T019 做名称级比较，T020 在 `verification.md` 具名披露。修复既有漂移超出 FR-006 / SC-005 范围。
3. 除上述两条外，未发现证伪任何已记录前提的异常。

## Feature Integration Review

- **Review performed at generation (2026-11-30)**: `.specify/features.md` 行 115 为 `Planned`（plan 阶段推进）；任务分解未暴露新 Feature，也未使任何既有 Feature 失效；`Total Features` 不变。本阶段不推进生命周期；`.specify/features/115-closure-hard-gate.md` 的 Latest Review 在收尾追加 tasks 条目。
- **Glossary**: 无新词——硬门、载荷、U4 读数等术语由既有 owner（`shared/workflow/acceptance-hardening.md` § Feature Status / § Closure Verdict）与规格自身拥有。

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 建立证据落点并冻结实现前的可执行读数。

- [X] T001 Create the runtime-evidence landing directory `.specify/specs/115-closure-hard-gate/notes/` with the three note files `notes/red-first-evidence.md`, `notes/quickstart-run.md` and `notes/pre-change-measurements.md`, each carrying its scope header and the capture rule (command, real output, exit status and ISO date per row); the failing-test baseline name list is not duplicated here — its path, capture flag and comparison form are owned by `skills/internal/implement-feature/SKILL.md` § **Test runs**.
- [X] T002 [P] [blockedBy: T001] Capture the pre-change measurements in `notes/pre-change-measurements.md`: engine and sentinel SHA-256 values from `sha256sum` over `scripts/python/closure-acceptance-check.py` and `shared/declarations/facts/driver-completion-sentinels.yaml`; the mirror `--check` and per-tool copies `--check` baseline readings; the fixed-name census over `shared/`, `skills/` and `templates/` (0 sites before this feature); the verbatim four-conditions block and four-transitions table from the owner page; the FR / SC / clause counts with their re-derivation commands; the `6a8757bea6fc619dc914fc9fcb9267b554b23198` base-commit existence check; and the `HARD_GATE_IMPLEMENT_ENTRY_SHA=<40-hex>` row (`git rev-parse HEAD` at implement entry — the referent of C-205's spec-directory implement-slice invariant).
- [X] T003 [P] [blockedBy: T001] Freeze the clause/FR coverage baseline: `python3 scripts/python/account-clause-coverage.py --spec-dir .specify/specs/115-closure-hard-gate --freeze > .specify/specs/115-closure-hard-gate/coverage-baseline.txt` (the engine never writes; the freeze document excludes this spec so its own items stay claimable), then record the command and capture date in the file's header comment.
- [X] T004 [P] [blockedBy: T001] Capture the SC-003 module-set failed-name baseline at implement entry into the C-202-declared path `test-evidence/suite-baseline-names.txt`, using the capture and comparison forms owned by `skills/internal/implement-feature/SKILL.md` § **Test runs** (not restated here); the module set is C-202's six-module set (including `test_acceptance_schema_ownership.py`), as run in the command recorded at the head of `test-evidence/plan-baseline-closure-run.txt`; the plan-stage reference reading (16 failed / 138 passed) lives in that transcript.

**Checkpoint**: 三个笔记文件、覆盖基线与 SC-003 基线在实现前冻结；此后任何读数变化都相对它们判定。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 守卫模块先于一切实现落盘并跑出红腿（C-206）。

**CRITICAL**: 本阶段完成前，任何用户故事不得开始。

- [ ] T005 [blockedBy: T002,T003] Author the red-first guard module `tests/contract/test_closure_hard_gate.py` — 16 tests in five groups: owner (`test_owner_subsection_present_with_four_elements`, `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition`), execution-side (`test_execution_side_obligations_present`, `test_payload_fixed_name_at_declared_sites`, `test_block_forbids_flip_and_signal_clause`), driver U4 (`test_u4_additive_readings_present`, `test_u4_failure_modes_named`, `test_waiver_reproduction_clause`), single-definition + pointers (`test_pointer_lines_reach_owner_anchor`, `test_fixed_name_site_census`, `test_single_definition_scan`), boundary (`test_engine_and_sentinel_byte_identity` pinning the C-201 SHA-256 literals `ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc` and `892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7`, `test_zero_change_boundary_names`, `test_declared_fanout_containment` reading both `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` rows from `verification.md` with a loud failure when either is absent and judging only the bounded range `base..end` (asserting nothing about any commit after `end`), `test_in_set_structural_invariants` asserting all six declared classes' invariants — copy parity, driver-reference literals (`四条件同时成立` present / `三条件同时成立` absent), the new-test name set equal name-by-name to the two contracts' traceability tables, status-carrier cells, the spec-directory slice incl. `tasks.md` sigil-only changes, stage-accounting shapes) — every content test fails on its missing subject (never a collection/import error), scans run over `shared/`, `skills/`, `templates/` and print hit paths with counts, never a bare boolean (C-203), and only the existing acceptance fixtures are used (C-208); confirm `test_engine_and_sentinel_byte_identity` is green on the unchanged tree [green: contracts/stability-boundary.contract.md#C-201]
- [ ] T006 [blockedBy: T005] Run the red leg through the single test entry (see § Environment Prerequisites) against `tests/contract/test_closure_hard_gate.py` and record in `notes/red-first-evidence.md`, per failing test, the command, real output, exit status and red cause (owner subsection / driver paragraph / pointer lines / `verification.md` SHA rows absent); the existing-behavior guards (`test_engine_and_sentinel_byte_identity`, `test_owner_four_conditions_and_transitions_untouched`) are expected green from authoring and are recorded as such [green: contracts/stability-boundary.contract.md#C-206]

**Checkpoint**: 守卫模块存在、红腿已留存；任何源编辑必须在其后发生。

---

## Phase 3: User Story 1 - 没有记录就没有闭合：执行侧对确切树运行判定并落载荷 (Priority: P1)

**Goal**: owner 页携带记录式硬门的执行侧义务（C-101 / C-102 四要素），镜像同步，并以守卫组与三态夹具读数 attest。

**Independent Test**: `tests/contract/test_closure_hard_gate.py` 的 owner 组与 execution-side 组除 `test_payload_fixed_name_at_declared_sites`（固定名双落点断言，属 C-110、绿点 T017——其第二落点由 US2 的 T011 提供）外全绿；S-1…S-3 读数（accept 载荷在场 / block 不闭合且载荷带理由 / 退出码 2 无载荷且旧载荷不被读作本次读数）记录在 `notes/quickstart-run.md`。

### Implementation for User Story 1

- [ ] T007 [US1] Author the `### The record-based hard gate at implement close-out` subsection in `shared/workflow/acceptance-hardening.md` § Feature Status, inserted after the four `Blocked` transitions table and before `### Never regress`; prose bullets only (no table); carrying the four elements of C-101 — the judgement runs on the exact tree being closed before the flip and the completion signal; the complete payload goes through the engine-declared `--json-out` to the fixed file `closure-verdict.json` in the stage evidence directory the dispatching skeleton declares (`EVIDENCE_DIR`); a `block` verdict forbids writing `Implemented` on either carrier and forbids the completion signal; exit code 2 is an input defect, repaired and re-run, never read as `accept` — plus the non-claim sentence (reading/evidence obligation, not a fifth condition, second verdict, new status value or second counter); the four conditions and four transitions text stays byte-identical (C-101, C-102).
- [ ] T008 [US1] [blockedBy: T007] Sync and verify the owner-page mirror pair: `python3 scripts/python/sync-mirrors.py` (write mode) then `--check`; `cmp` `shared/workflow/acceptance-hardening.md` with `.specify/shared/workflow/acceptance-hardening.md`; append both readings to `test-evidence/mirror-parity.txt` and confirm no NEW drift against `notes/pre-change-measurements.md` (Mirror Obligations row 1).
- [ ] T009 [US1] [blockedBy: T007,T008] Run the owner and execution-side guard tests through the single test entry (see § Environment Prerequisites) — `test_owner_subsection_present_with_four_elements`, `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition`, `test_execution_side_obligations_present`, `test_block_forbids_flip_and_signal_clause` — against `tests/contract/test_closure_hard_gate.py` and record the green readings in `notes/red-first-evidence.md` [green: contracts/hard-gate-obligations.contract.md#C-101] [green: contracts/hard-gate-obligations.contract.md#C-102] [green: contracts/hard-gate-obligations.contract.md#C-103] [green: contracts/hard-gate-obligations.contract.md#C-104] [green: contracts/hard-gate-obligations.contract.md#C-105] [green: contracts/hard-gate-obligations.contract.md#C-106]
- [ ] T010 [P] [US1] [blockedBy: T007] Execute quickstart S-1…S-3 — the accept fixture `tests/fixtures/acceptance-hardening/positive` and the block fixture `tests/fixtures/acceptance-hardening/smoke-mutation` through `python3 scripts/python/closure-acceptance-check.py` with `--json-out` payloads kept at `test-evidence/smoke-closure-verdict.json` (accept) and `test-evidence/smoke-closure-verdict-block.json` (block), plus an empty spec directory under the sanctioned `.specify/.tmp/implement-115-quickstart/` for the exit-2 input-defect reading — record the verbatim transcripts (exit 0 / exit 1 with the emitted reason / exit 2 writing no payload and leaving any pre-existing fixed file unread) and the teardown in `notes/quickstart-run.md` (SC-001's accept/block source readings; S-3 is recorded as the C-105 input-defect evidence, not an SC-001 fixture class — the no-record class is pinned by T009's C-104 clause guard; S-4 and S-6 are pinned by the guard tests).

**Checkpoint**: owner 页义务 + 执行侧守卫全绿；三态夹具读数在场。

---

## Phase 4: User Story 2 - U4 用记录与复跑两个读数校验确切树 (Priority: P1)

**Goal**: 驱动 § Independent Verification 携带 implement 的 U4 增补读数（五要素 + owner 指针），镜像同步并 attest。

**Independent Test**: `tests/contract/test_closure_hard_gate.py` 的 driver U4 组全绿；四类失败形态（缺失 / 非 `accept` / 复跑 `block` / verdict 不一致）在驱动段文本中各有具名判定，`accept` 夹具放行且 U4 读数留痕（S-4 的 pin）。

### Implementation for User Story 2

- [ ] T011 [US2] [blockedBy: T007] Author the `**阶段增补读数（115）**` paragraph in `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification, immediately after the `**阶段增补读数（114）**` paragraph, carrying the five procedural elements of C-107 — read the recorded payload (missing / empty / unparsable ⇒ incomplete and named); payload verdict non-`accept` ⇒ incomplete naming reasons and pointer; independent re-run of the same engine on the implement close-out commit's exact tree, reproducing the recorded waiver set when `waived` is non-empty (C-112); verdict-only comparison (`claimed_status` `Planned` vs `Implemented` is expected); record the U4 reading (command, exit code, verdict, payload pointer) per the existing stage-status convention — and a path + section anchor pointer to the owner subsection, with no second definition (C-107, C-108).
- [ ] T012 [US2] [blockedBy: T011] Sync and verify the driver-reference mirror pair: `python3 scripts/python/sync-mirrors.py` (write mode) then `--check`; `cmp` `skills/external/sdd-loop-driver/references/stage-prompts.md` with `.specify/skills/sdd-loop-driver/references/stage-prompts.md`; append the readings to `test-evidence/mirror-parity.txt` and confirm no NEW drift (Mirror Obligations row 2).
- [ ] T013 [US2] [blockedBy: T011,T012] Run the driver U4 guard tests through the single test entry (see § Environment Prerequisites) — `test_u4_additive_readings_present`, `test_u4_failure_modes_named`, `test_waiver_reproduction_clause` — against `tests/contract/test_closure_hard_gate.py` and record the green readings in `notes/red-first-evidence.md` [green: contracts/hard-gate-obligations.contract.md#C-107] [green: contracts/hard-gate-obligations.contract.md#C-108]

**Checkpoint**: U4 增补读数段落地并全绿；US1 + US2 共同构成 MVP。

---

## Phase 5: User Story 3 - 单一所有者与零判定变更：既有 closure 判定不被改写 (Priority: P2)

**Goal**: 两个消费面各加一行指针；单一定义、固定名字普查、字节不变与零变更边界由守卫 attest。

**Independent Test**: `test_pointer_lines_reach_owner_anchor`、`test_fixed_name_site_census`、`test_single_definition_scan`、`test_zero_change_boundary_names` 全绿；扫描输出命中路径与计数。

### Implementation for User Story 3

- [ ] T014 [P] [US3] [blockedBy: T007] Add exactly one pointer line to `templates/commands/implement.md` § Feature Integration naming the owner `shared/workflow/acceptance-hardening.md` § Feature Status § `The record-based hard gate at implement close-out` — no condition table, no reason set, no threshold, no exit-code value, and not the fixed payload file name (C-109, C-110).
- [ ] T015 [P] [US3] [blockedBy: T007] Add exactly one pointer line to `skills/internal/implement-feature/SKILL.md` in the Step 9 closure paragraph naming the owner `shared/workflow/acceptance-hardening.md` § Feature Status § `The record-based hard gate at implement close-out` — same no-restatement and no-fixed-name constraints (C-109, C-110).
- [ ] T016 [US3] [blockedBy: T014,T015] Regenerate the per-tool command copies in place with `python3 scripts/python/regen-command-copies.py` and verify with `--check`; confirm each of the four copies carries the pointer line — `.claude/commands/speckit.implement.md`, `.github/prompts/speckit.implement.prompt.md`, `.qoder/commands/speckit.implement.md`, `.opencode/command/speckit.implement.md`; sync the `skills/internal/implement-feature/SKILL.md` mirror with `python3 scripts/python/sync-mirrors.py` and `cmp` `.specify/skills/internal/implement-feature/SKILL.md` against its source; append the readings to `test-evidence/mirror-parity.txt` and confirm no NEW drift.
- [ ] T017 [US3] [blockedBy: T011,T016] Run the pointer, fixed-name and single-definition guard tests through the single test entry (see § Environment Prerequisites) — `test_pointer_lines_reach_owner_anchor`, `test_fixed_name_site_census`, `test_payload_fixed_name_at_declared_sites`（固定名双落点断言，须待 T011 驱动段在场）, `test_single_definition_scan` — against `tests/contract/test_closure_hard_gate.py` and record the hit-path counts and green readings in `notes/red-first-evidence.md` [green: contracts/hard-gate-obligations.contract.md#C-109] [green: contracts/hard-gate-obligations.contract.md#C-110] [green: contracts/stability-boundary.contract.md#C-203]
- [ ] T018 [US3] [blockedBy: T017] Run the zero-change guard tests through the single test entry (see § Environment Prerequisites) — `test_engine_and_sentinel_byte_identity`, `test_owner_four_conditions_and_transitions_untouched`, `test_zero_change_boundary_names` — against `tests/contract/test_closure_hard_gate.py` and record the readings in `notes/red-first-evidence.md` [green: contracts/hard-gate-obligations.contract.md#C-111]

**Checkpoint**: 单一定义扫描与指针可解析全绿；判定面字节不变。

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: 基线比较、verification 产物、扇出包含性与本特性自身的收尾读数。

- [ ] T019 [blockedBy: T018] Run the SC-003 module set through the single test entry (see § Environment Prerequisites) — the six modules named in the command recorded at the head of `test-evidence/plan-baseline-closure-run.txt` — with the name capture and name-level comparison forms owned by `skills/internal/implement-feature/SKILL.md` § **Test runs**, compared against `test-evidence/suite-baseline-names.txt`; record the reading, the pre-existing failed names and both cause classes in `test-evidence/suite-comparison.txt` [green: contracts/stability-boundary.contract.md#C-202]
- [ ] T020 [blockedBy: T019] Write `.specify/specs/115-closure-hard-gate/verification.md`: `SC-001`…`SC-006` status rows with evidence pointers (vocabulary owned by `.specify/templates/verification-log-template.md`; pointers to `notes/quickstart-run.md`, `notes/red-first-evidence.md`, `test-evidence/suite-comparison.txt`); the smoke record (`smoke_command=` the S-1 accept invocation from `notes/quickstart-run.md`, `smoke_exit_code=0`, `smoke_evidence_path=test-evidence/smoke-closure-verdict.json`); the frozen-baseline disclosure (path, pre-existing failed names, both cause classes — EP-007 fallback); `HARD_GATE_BASE_SHA=6a8757bea6fc619dc914fc9fcb9267b554b23198`（本特性 clarify 收尾提交）; and the `EVIDENCE_DIR` pointer.
- [ ] T021 [blockedBy: T020] Record the **pre-close-out** `HARD_GATE_END_SHA`: after the final implementation commit lands (all content edits and `verification.md` committed), read `git rev-parse HEAD` and write the 40-hex value into the `HARD_GATE_END_SHA=` row of `.specify/specs/115-closure-hard-gate/verification.md`, then commit that single record line — this value is the **pre-flight reading's** end only; the driver U4 rewrites the same row to the implement close-out commit before the authoritative reading (C-204 / C-107 element (6)), and each record commit falls outside the range its own reading judges. The authoritative bound is therefore captured **after** close-out, and the judged range is exactly the closed interval `base..end` — no range beyond `end` exists (T022/T023 read the pre-close-out value as a pre-flight self-check; T024 lands the close-out commit that becomes the authoritative `end`).
- [ ] T022 [blockedBy: T021] Run the **pre-flight** declared fan-out containment guard and the in-set structural invariants through the single test entry (see § Environment Prerequisites) — the stage-accounting class is the declaration-driven class of C-204/C-205 (store roots read from `shared/declarations/facts/runtime-store-layout.yaml`, read-only, plus `.specify/state/`), so mandatory wrap-up records including `.specify/exec-quant/records/` are members; the spec-directory implement-slice invariant reads `HARD_GATE_IMPLEMENT_ENTRY_SHA` from `notes/pre-change-measurements.md` (loud failure when absent) and admits `tasks.md` sigil-only changes — and record in `test-evidence/fanout-guard-run.txt` the `end` value this reading used, the judged entry count, the derived set sizes (mirrors / copies / accounting), the declaration-equals-derivation readings, the six in-set invariant readings (copy content parity, driver-reference literals, new-test name set, status-carrier cells, spec-directory slice incl. `tasks.md`, stage-accounting shapes), and the green reading; this pre-flight reading is a self-check before the flip and is **not** SC-005's judged range, which the driver U4 reads after the close-out commit (C-107 element (6)) [green: contracts/stability-boundary.contract.md#C-204] [green: contracts/stability-boundary.contract.md#C-205]
- [ ] T023 [blockedBy: T022] Run the full guard module — all 16 tests — through the single test entry (see § Environment Prerequisites) against `tests/contract/test_closure_hard_gate.py` and record the transcript in `test-evidence/guard-full-run.txt`; the two range tests read the pre-close-out `end` in this in-stage run, and the authoritative full reading over the close-out range is the driver U4's (C-107 element (6)) [green: contracts/hard-gate-obligations.contract.md#C-112] [green: contracts/stability-boundary.contract.md#C-207] [green: contracts/stability-boundary.contract.md#C-208]
- [ ] T024 [blockedBy: T023] Dogfood the new gate at this feature's own close-out: with a clean working tree (`git status --porcelain` empty) run `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/115-closure-hard-gate --json-out .specify/specs/115-closure-hard-gate/test-evidence/closure-verdict.json` on the exact tree being closed; proceed to the carrier flip and `IMPLEMENT-DONE` only on `verdict: accept`; on `block`, return an `ANOMALY:` line naming the payload pointer and the emitted reasons, write `Implemented` on neither carrier and emit no sentinel; name the payload path and verdict in the stage return (FR-001). Record the closure-use reading row (verdict, payload pointer, exit code) and its reading identity rows (`CLOSURE_READING_COMMIT` = `git rev-parse HEAD` at the reading — the tree measured, i.e. the first parent of the close-out commit; `CLOSURE_READING_TREE_STATE=candidate-close-out-tree`; `CLOSURE_READING_AT` ISO-8601 UTC — written only when the payload was actually written) in `test-evidence/stage-evidence-index.md` (A-03 path); earlier block conclusions, if any, stay there too. The payload, the identity rows and the flip MUST land in the single close-out commit, with no commit between the reading and the flip (C-105 / C-106); nothing in this stage runs after that commit — the post-close-out readings belong to the driver U4 (§ 收口后读数（驱动 U4，非任务行）).

---

### 收口后读数（驱动 U4，非任务行）

本节**不是任务行**：`Planned → Implemented` 的条件 1（owner：`shared/workflow/acceptance-hardening.md` § Feature Status）与 Pre-Status-Flip Gate 第 2 项要求翻转时 `tasks.md` 零开放行，故翻转之后不存在可执行的任务行；收尾提交之后的读数因此归驱动 U4（C-107 要素 (6)）：

1. U4 先把 `verification.md` 的 `HARD_GATE_END_SHA` 行由 T021 写入的收尾前值重写为被校验收尾提交本身，并提交该记录行；
2. U4 运行 `tests/contract/test_closure_hard_gate.py`，守卫读取 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 判定 `base..end`——该范围包含两载体翻转、载荷、读数身份行与 T022/T023 的两份转录；判定范围恰为该闭区间，`end` 之后无第二判定范围（尾段断言已按用户裁定 2026-12-07 整体移除）；
3. U4 读数（判定条目数、派生集合规模、逐类结构不变量）落入 `EVIDENCE_DIR`；END 行缺失、不可重写或守卫非绿即判未完成（C-108）。

T022/T023 的实现阶段读数是**前哨读数**（`end` 取收尾前值），只作翻转前自检，不构成 SC-005 的判定范围。本包含性判定是一次性、有界的：`end` 之后的任何提交（END 重记录提交、U4 读数转录、Wrap-up 记账，以及此后任何特性或仓库变更）不受本门约束，守卫 MUST NOT 因它们变红。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始。
- **Foundational (Phase 2)**: 依赖 Setup —— BLOCKS 全部用户故事（守卫模块必须先于实现落盘并跑红）。
- **User Stories (Phase 3+)**: 均依赖 Foundational。
  - US1 与 US2 同为 P1：US2 的指针目标（owner 小节）由 US1 的 T007 提供，故 US2 在 US1 之后执行。
  - US3（P2）在 US2 之后：其普查读数为「固定文件名恰两处」，需要驱动段（T011）在场。
- **Polish (Phase 6)**: 依赖全部故事完成。

### User Story Dependencies

- **User Story 1 (P1)**: Foundational 之后即可开始；无跨故事依赖。
- **User Story 2 (P1)**: 依赖 US1 的 T007（owner 锚点）。
- **User Story 3 (P2)**: 依赖 US1 的 T007 与 US2 的 T011/T012（指针目标与普查第二落点）。

### Within Each User Story

- 测试先行：T005/T006 的守卫模块与红腿先于一切源编辑。
- 作者编辑 → 镜像同步 → 守卫组转绿，按行内 `[blockedBy:]` 拓扑执行。
- US1 的 T009 与 T010 可并行（不同写目标）。

### Parallel Opportunities

- Setup：T002、T003、T004 三行并行（写目标不同）。
- US1：T009 与 T010 可并行。
- US3：T014 与 T015 可并行（两个不同消费面）。
- 共享写入面（`notes/red-first-evidence.md`、`test-evidence/mirror-parity.txt`、`verification.md`）永不由两行并行写。

---

## Parallel Example: Setup 与 US3 指针面

```bash
# Setup wave (after T001):
Task: "T002 capture pre-change measurements in notes/pre-change-measurements.md"
Task: "T003 freeze coverage baseline at coverage-baseline.txt"
Task: "T004 capture SC-003 failed-name baseline at test-evidence/suite-baseline-names.txt"

# US3 pointer wave (after T007):
Task: "T014 one pointer line in templates/commands/implement.md"
Task: "T015 one pointer line in skills/internal/implement-feature/SKILL.md"
```

---

## Implementation Strategy

### MVP First

**MVP scope rule**: 同优先级用户故事中能各自独立验证的最小集合。本特性 US1 与 US2 同为 P1，且只记录不独立读取是半个机制（US2 的 U4 读数正是记录的消费者），故 **MVP = US1 + US2**（T005…T013）。

1. 完成 Phase 1 Setup 与 Phase 2 Foundational（红腿先行）。
2. 完成 US1 + US2 的 MVP 集合。
3. **STOP and VALIDATE**: 按 § Environment Prerequisites 的入口运行 owner / execution-side / U4 三组守卫；核对 S-1…S-3 三态读数。
4. 再完成 US3 与 Polish。

### Incremental Delivery

1. Setup + Foundational → 证据落点与红腿就绪。
2. US1 → 执行侧硬门定义与守卫组 → 独立验证。
3. US2 → U4 双读数 → 独立验证（MVP 完成）。
4. US3 → 指针面与零变更守卫。
5. Polish → 基线比较、verification、扇出包含性、本特性自身收尾读数。

---

## Notes

- `[P]` 行 = 不同文件、无相互依赖；共享证据汇（`notes/red-first-evidence.md` 等）上的写入按 `[blockedBy:]` 串行。
- `[Story]` 标签映射任务到用户故事；Setup / Foundational / Polish 行不带故事标签。
- 本特性零脚本改动：判定引擎、哨兵声明、既有测试与夹具全部只读（FR-006 / C-201 / C-208）。
- 每完成一个任务或逻辑组后提交；只提交本特性产物，不 push。
- 测试执行唯一入口 `scripts/bash/run-tests.sh`（解释器解析见 § Environment Prerequisites）。