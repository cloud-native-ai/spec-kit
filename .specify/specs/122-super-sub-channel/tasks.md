# Tasks: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Requirement ID**: 122 (from branch `122-super-sub-channel`)
**Requirement Key**: `122-super-sub-channel`
**Related Feature**: Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退） (from `.specify/features.md`，状态 Planned)
**Input**: Design documents from `.specify/specs/122-super-sub-channel/` — `plan.md`、`requirements.md`、`research.md`、`data-model.md`、`contracts/` ×6（79 条款）、`quickstart.md`、`feature-ref.md`；`checkpoints/03-plan.md`（阶段断点）
**Prerequisites**: plan.md (required), requirements.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md, feature-ref.md

**Tests Mode**: ON — Constitution Principle IV "Test-First & Contract-Driven Implementation"（确定性 grep `grep -nE 'MUST|MANDATORY|NON-NEGOTIABLE|Test-First|TDD|Contract-Driven' .specify/constitution.md` 命中 `### IV. Test-First & Contract-Driven Implementation` 与 `Implementation MUST follow rigorous quality standards`）。本特性含可执行代码（新增只读脚本 `scripts/python/channel-probe.py`，以及两个既有 runner 的附加字段写入），Principle VII 的 `Template-only features: features with no executable runtime code judge Test-First as Partial (justified)` 门**不适用**；故测试按红先行 MANDATORY 发出，另按既有契约测试的同批不破义务（owner 页既有守卫、判定引擎、五族前置检查表）逐项复验。

**Tests**: 六个契约测试模块与一个集成测试模块全部红先行——被断言的通道节、探测脚本与附加字段在当前树均不存在。逆样本（种植第二份定义正文、单条标记夹具、理由缺失记录、把附加字段写进三个必备字段之一）随测试同批发出，证明守卫在对象被破坏时转红。测试运行唯一入口 `scripts/bash/run-tests.sh`（C-066）。

**Organization**: 任务按用户故事分组，故事内顺序为 测试（红）→ 红跑留证 → 实现 → 镜像同步 → 验证。US1 交付通道节（唯一 owner），US2/US3/US4 的实现按指针消费该节，故 US2 起各阶段对 US1 的 owner 页行显式 `blockedBy`。契约绿点不在各故事内分散认领——`contracts/` 的 79 条条款跨 US1…US5 的六个测试文件，任何按故事分散的认领都会在同一契约内产生条款序倒退；因此绿点统一收口在 Phase 7 的六条契约收口行（每契约一行，条款序单调），各故事的验证行只跑测试并留证、不带 `[green:]`。无 Phase 2 Foundational：唯一跨故事阻断前置是 US1 的通道节，它本身是 US1 的交付物，另立 Foundational 会造出第二个 owner。

## Definition of Done (DoD)

- DoD-1: Every task row is `[X]` (or `[~]` with a recorded deferral reason); zero `[ ]` / `[>]` rows remain.
- DoD-2: plan.md § Expected Artifact Set 的全部成员在其规范路径在位，并在 `verification.md` 逐条给出证据。
- DoD-3: 79 条契约条款各被恰一条 `[green:]` 行认领一次，且每条被认领的检查通过。
- DoD-4: 新建的六个契约测试模块与一个集成测试模块经唯一入口 `scripts/bash/run-tests.sh` 全绿。
- DoD-5: 名字级测试比较显示相对 T001 冻结的失败名单零新增失败；既有失败不计数、基线不放宽不改写。
- DoD-6: 本特性触碰的镜像对字节一致，`sync-mirrors.py --check` 相对 T002 基线零 NEW drift。
- DoD-7: `verification.md` 列出 SC-001…SC-013 逐条 status 与证据路径；quickstart 四个场景的真实运行记录在 `notes/quickstart-run.md`。
- DoD-8: 零改动对象（owner 页 § Carrier Evidence 与 § Termination、`scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py`、instructions 模板与其运行时副本）的 `git diff` 为空；确认门扫描在五个被触及声明文件上的命中数相对 T001 基线不增。

**DoD Status**: pending

## Completion Gate

- GATE-1: Zero NEW test failures by name — check: 经唯一入口 `scripts/bash/run-tests.sh --names-out <输出路径>` 采集当前失败名单后，与 T001 冻结的失败名单做 `comm -13` 比较，输出为空（比较形态、捕获标志与基线路径 owner：`.specify/skills/internal/implement-feature/SKILL.md` § Test runs；本文件不具名第二路径）。
- GATE-2: Touched mirrors byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW DIFF 行，且 plan.md § Mirror Obligations 表所列每一对源/镜像逐一 `diff -q` exit 0。
- GATE-3: No open/claimed rows — check: `grep -cE '^- \[[ >]\]' .specify/specs/122-super-sub-channel/tasks.md` 返回 0（`[~]` 行如有，列于 `verification.md` 的 `deferred_tasks=`）。
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `verification.md`, every criterion whose `**Path**` marker reads `final` has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present. A `final`-path criterion in `blocked` / `deferred` / `fail` fails this gate unless an explicit user waiver names that criterion. Condition set owner: `shared/workflow/acceptance-hardening.md` § Gates — this row carries the check, not a second schema.
- GATE-5: Red-run record complete and valid — check: over the feature's `verification.md`：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' verification.md`；(C) `grep -cE '^red_run_failing_count=' verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' verification.md` equals `grep -cE '^red_run_command=.+' verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.
- GATE-6: Structural validity — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/122-super-sub-channel/tasks.md` exit 0；`python3 .specify/scripts/python/account-clause-coverage.py .specify/specs/122-super-sub-channel` exit 0（条款通道零 uncovered 超出冻结基线）。
- GATE-7: Zero-change objects unchanged — check: `git diff -- shared/definitions/superagent-definitions.md scripts/python/role-edge-check.py tests/contract/test_role_edge_engine.py scripts/python/execution-config.py templates/instructions-template.md .specify/instructions.md` 输出为空（owner 页整文件 diff 因新增通道节而**非空**——§ Carrier Evidence 与 § Termination 两段的零改动由 T001 落盘的段落字节读数逐项比对，本门不代替该比对）。
- GATE-8: Deliverable surface present — check: 对 plan.md § Expected Artifact Set 的每一成员 `test -e`，缺一即门失败。
- GATE-9: Confirmation-gate scan adds no hits — check: `python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对五个被触及声明文件的逐文件命中数相对 T001 落盘基线不增。
- GATE-10: Probe is deterministic and side-effect free — check: 同一目标 CLI 连续三次探测的输出与退出码逐字节相同，且探测前后 `git status --porcelain` 读数不变。

## Plan-Derived Coverage

*Every affected pinned test and every expected-artifact-set member maps to at least one owning task row. This map consumes exactly the plan's two declarations — it introduces no third enumeration.*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/122-super-sub-channel/plan.md` | produce | T052 | plan 阶段已产出；本行由交付面在位核验认领 |
| 2 | expected-artifact | `.specify/specs/122-super-sub-channel/research.md` | produce | T052 | 同上 |
| 3 | expected-artifact | `.specify/specs/122-super-sub-channel/data-model.md` | produce | T052 | 同上 |
| 4 | expected-artifact | `.specify/specs/122-super-sub-channel/quickstart.md` | produce | T052 | 同上；真实运行记录另落 T050 |
| 5 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md` | produce | T052 | 同上；绿点由 T053 认领 |
| 6 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md` | produce | T052 | 同上；绿点由 T054 认领 |
| 7 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/channel-selection.contract.md` | produce | T052 | 同上；绿点由 T055 认领 |
| 8 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/carrier-and-settlement.contract.md` | produce | T052 | 同上；绿点由 T056 认领 |
| 9 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/engineering-discipline.contract.md` | produce | T052 | 同上；绿点由 T057 认领 |
| 10 | expected-artifact | `.specify/specs/122-super-sub-channel/contracts/research.contract.md` | produce | T052 | 同上；绿点由 T058 认领 |
| 11 | expected-artifact | `.specify/specs/122-super-sub-channel/feature-ref.md` | produce | T052 | 同上 |
| 12 | expected-artifact | `.specify/specs/122-super-sub-channel/requirements.md` | update | T052 | 本特性不改 FR/SC 语义；本行只核验其未被改写 |
| 13 | expected-artifact | `shared/definitions/superagent-definitions.md` | update | T008 | 新增通道节 + preamble 一句 + Terminology Boundaries 一行 |
| 14 | expected-artifact | `shared/definitions/subagent-definitions.md` | update | T009 | 恰一条指向通道节的指针行 |
| 15 | expected-artifact | `scripts/python/channel-probe.py` | produce | T014 | 唯一新建源文件 |
| 16 | expected-artifact | `skills/internal/run-agent/SKILL.md` | update | T016, T021 | T016 落探测调用与探测记录写入；T021 落通道选择与具名回退记录 |
| 17 | expected-artifact | `skills/internal/run-agent/references/dispatch-preflight.md` | update | T015 | 附加探测段；既有五族表零改动 |
| 18 | expected-artifact | `skills/internal/create-team/scripts/dispatch.sh` | update | T022 | 通道附加字段写入既有 attempt 记录 |
| 19 | expected-artifact | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | update | T023 | 通道附加字段写入既有阶段 sidecar / attempt 记录 |
| 20 | expected-artifact | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | update | T024 | 探测与通道记录的命令配方（按指针） |
| 21 | expected-artifact | `docs/reference/agents/design.md` | update | T047 | 追加按指针的说明段；不新建页面 |
| 22 | expected-artifact | `tests/contract/test_communication_channel.py` | produce | T006 | owner 页通道节与指针面 |
| 23 | expected-artifact | `tests/contract/test_channel_probe.py` | produce | T012 | 探测确定性、零副作用、阶梯与脚本接口 |
| 24 | expected-artifact | `tests/contract/test_channel_selection.py` | produce | T019 | 六格夹具矩阵与零静默回退 |
| 25 | expected-artifact | `tests/contract/test_carrier_and_settlement.py` | produce | T027 | 载体表 / 结算 / 引擎零改动 |
| 26 | expected-artifact | `tests/contract/test_channel_engineering.py` | produce | T034 | 零新增机制、镜像、目录、命名、并发写者 |
| 27 | expected-artifact | `tests/contract/test_research_artifact.py` | produce | T036 | research.md 的结构与三元组 |
| 28 | expected-artifact | `tests/integration/test_channel_fresh_init.py` | produce | T035 | 新建项目经 `specify init` 获得通道节 |
| 29 | expected-artifact | `tests/fixtures/channel/` | produce | T005 | 夹具可执行文件（各载体形态与各失败读法）与六格矩阵数据 |
| 30 | expected-artifact | `.specify/features/122-super-sub-channel.md` | update | T049 | 状态保持 `Planned`；`Implemented` 迁移归 `/speckit.implement` |
| 31 | expected-artifact | `.specify/features.md` | update | T049 | 索引行状态与 Last Updated |

- **Sources**: exactly the plan's `## Fact Impact Sweep` affected entries and the plan's `### Expected Artifact Set` members. 本 plan 的 `## Fact Impact Sweep` 读数为 `no affected hits`（十条事实类的全部命中均分类为 `coincidental`，零条 `affected`），因此本表**无** `affected-pinned-test` 行；行源只有 `### Expected Artifact Set` 的成员。
- **Actions**: `produce` the artifact, `update` it, or `execute re-pin` for an affected pinned test.
- Every affected entry and every member MUST be claimed by at least one row whose owning task performs that action.

## Environment Prerequisites

- pytest 解释器（`scripts/bash/run-tests.sh` 的 `resolve_python` 解析对象）: **partial** — probe: `bash scripts/bash/run-tests.sh --collect-only -q` @ 2026-12-09 → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`；同一时点 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_role_edge_engine.py --collect-only -q` → 收集成功、`rc=0`（`/usr/bin/python3` 携带 pytest 8.4.2）；affected: 全部测试类行（T007、T013、T020、T028、T037、T051）与 GATE-1。实现阶段 MUST 先解决解释器解析（置 `SPECKIT_PYTHON`，或让仓库 `.venv` 具备 pytest），MUST NOT 以跳过测试、缩小选择或宣布 flaky 代替。
- 子代理 CLI `qodercli`（真实 CLI 探测读数的对象）: **available** — probe: `command -v qodercli` → `/home/agent/.local/bin/qodercli`；`qodercli --version` → `1.1.108` @ 2026-12-09；affected: T018（真实 CLI 的三次确定性探测读数）、T053。
- 外部环境依赖（容器运行时 / 镜像仓库 / 实集群 / 网络）: **none** — probe: 变更集全部检查为本地 pytest 与仓库内只读脚本，无容器、网络调用或常驻服务需求（生成期判定 2026-12-09）；affected: none。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- **[blockedBy: T001,T002]** (optional): explicit dependency tag — this task MUST NOT start until every listed task is `[X]`. Machine-checkable alternative to prose like "depends on T012"; prefer it whenever a dependency exists. Tasks without the tag follow phase order only.
- **[green: <contract>#<clause>]** (optional, repeatable): green-point attribution tag — this row is the one that turns that contract clause green. A row may declare zero or more; a row declaring none keeps exactly the plain form above, so the tag is purely additive. The contract path resolves relative to this tasks.md's own directory first and the repository root second. Keep the tag on the task row: the one-line-per-task rule is owned by `.specify/skills/internal/create-tasks/SKILL.md` § "One line per task (mechanical-validation contract)" and is machine-enforced, so a tag folded onto a continuation line is a format error. `scripts/python/validate-tasks.py` parses the tag and reports: a contract path or clause id that does not resolve → `green-dangling` (**ERROR**); claims on one contract whose clause order runs backwards against the row order → `green-cross-phase` (WARN, an earlier row cannot leave that contract green at its own phase); one clause claimed by two rows → `green-clause-collision` (WARN); one test path claimed green at two different points by two rows → `green-path-divergence` (WARN). Partition a contract's clauses across the rows that own them so each clause is claimed exactly once, and never silence a WARN by deleting the tag — that removes the evidence of the conflict without removing the conflict.
- Include exact file paths in descriptions
- **Verification tasks**: Add explicit manual QA/verification tasks when they are separate from automated tests

### Task State Sigil (REQUIRED)

- `- [ ]` — **Open**. Task has not been completed. A run is NOT complete while any `[ ]` remains.
- `- [>]` — **Claimed / in progress**. Used only in multi-agent runs. Single-agent runs may skip this state.
- `- [X]` — **Closed**. Task has been fully executed and verified.
- `- [~]` — **Deferred**. Reasons must be recorded in `verification.md` under `deferred_tasks=`.

## Path Conventions

- Framework source（编辑面，两顶帽子 FR-026/C-061）: `shared/`、`skills/`、`scripts/`、`tests/`。
- Runtime mirrors（生成面，不手改）: `.specify/shared/`、`.specify/scripts/`、`.specify/skills/`（`scripts/python/sync-mirrors.py`）。
- Feature evidence: `.specify/specs/122-super-sub-channel/`（`notes/`、`verification.md`、`coverage-baseline.txt`、`test-evidence/`）。
- 零改动消费面（只读，MUST NOT 编辑）: `scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py`、`templates/instructions-template.md`、`.specify/instructions.md`、`templates/commands/`（`.specify/templates/commands/` 已 RETIRED，本特性不触及任何命令模板，故 `regen-command-copies.py` 无 per-tool 扇出义务）。

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 在任何制品写入之前冻结每一处「改前 vs 改后」前提的改前侧读数，并建好运行期证据的落点。

- [ ] T001 建 `.specify/specs/122-super-sub-channel/notes/` 目录并冻结改前侧读数到 `notes/pre-change-measurements.md`（命令、日期、真实输出逐项粘贴）：(a) `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination 两段的字节读数（抽出段落 `sha256sum` + `git hash-object`）；(b) `scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py` 三个文件的 `sha256sum`；(c) `python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md` 五个文件的逐文件命中数；(d) `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 的阻断门读数与 `tests/contract/test_clause_coverage.py` 中 `GATE_TOTAL` 的既有漂移读数（该断言在本 commit 已经红，与本特性无关，判据因此写成「命中数不增」而非「总数等于某值」）；(e) `ls templates/commands` 在位与 `ls .specify/templates/commands` 不在位的读数；(f) `git status --porcelain` 读数；(g) 失败测试基线名单的捕获——其路径、捕获标志与名字级比较形态归 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs 所有，本行按该 owner 执行且 MUST NOT 具名第二路径。

- [ ] T002 [P] 冻结镜像漂移基线：`python3 scripts/python/sync-mirrors.py --check` 的完整输出落 `notes/baseline-mirror-check.txt`（判据写成「本次触及的镜像对无**新增**漂移」，既有漂移 MUST 在编辑前实测并记录，MUST NOT 写成无法通过的绝对绿）。

- [ ] T003 [P] 冻结条款覆盖基线：`python3 scripts/python/account-clause-coverage.py .specify/specs/122-super-sub-channel --freeze > .specify/specs/122-super-sub-channel/coverage-baseline.txt`（引擎缺省路径即该文件；首次全树核算时冻结，非首次全绿）。

- [ ] T004 [P] 建 `notes/red-first-evidence.md` 骨架：本阶段只建文件与段标题，红输出由各故事的红跑行落盘；块语法、字段集与有效性规则归 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，本行不复述其 schema。

- [ ] T005 [P] 创建夹具树 `tests/fixtures/channel/`：按 `contracts/capability-probe.contract.md` C-024 阶梯与 C-026/C-022 守卫义务各造一个夹具可执行文件（PATH 不可解析名 / 可读但零标记 / 单条标记逆样本 / 合取命中 `acp` / 合取命中 `a2a` / 合取命中但形态表无行 / 不可读 / 触发时间上界 / 被扫描时写盘或绑定端口的副作用逆样本），并按 `contracts/channel-selection.contract.md` C-038 造六格（3 读数 × 2 派发声明）矩阵数据与一条故意缺失 `channel_reason` 的逆样本记录；夹具 MUST 只读消费，MUST NOT 被探测脚本执行。

**Checkpoint**: 改前读数、镜像基线、覆盖基线、红证据落点与夹具树就位；此后每一条「与改前一致」的前提都有带日期的基线可比。

---

## Phase 2: User Story 1 - 通道是什么、这次走哪条、为什么（可判定）(Priority: P1) 🎯 MVP

**Goal**: 通道概念、封闭二值分类、选择规则、读数与理由域、两张封闭表在唯一 owner 页落地；`subagent-definitions.md` 增加恰一条指针行；通道身份与理由作为附加字段的形态被钉住。

**Independent Test**: 取一条本特性引入后产生的派发记录，断言通道身份与选择理由字段非空且指向可解析的能力读数；再对通道分类做全仓定义性正文计数，断言恰有 1 处 owner、其余位置均为路径引用（`requirements.md` US1 Independent Test、SC-001、SC-002）。

### Tests for User Story 1 (MANDATORY) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] 新建 `tests/contract/test_communication_channel.py`：钉 owner 页 `## Communication Channel (通信通道)` 一节的封闭二值分类（`protocol` / `stdio`）与新增成员的修订义务（C-002）、管辖范围边界句——通道只管辖结构化回传与消息分类的载体，完成判定路径与通道无关（C-003）、会移除或替换完成判定路径的形态 MUST NOT 被采用的具名句（C-004）、选择规则唯一 owner 与机械可判定句（C-005）、通道身份与理由作为附加字段落在既有载体记录且不构成下行七字段之外的第八个角色字段（C-011）、不复制下行七字段/上行五要素/四类消息/结算七值/载体证据封闭表的按路径引用形态（C-012）、术语规范形与 `## Terminology Boundaries` 指回行（C-017）、`shared/definitions/subagent-definitions.md`（只读）恰一条指针行且 `shared/definitions/framework-map.md`（只读）未被改动（C-018）、owner 页既有守卫不破与框架源/运行时镜像逐字节相同（C-019）；并含 C-001 的全仓定义性正文计数恰为 1 的断言与其种植逆样本（在任一非 owner 文件种植一份成员枚举 → 红）、C-044 的「不建第二状态面/第二 registry/第二存储根/通道专用日志根」断言。当前树先红。

### Red-run for User Story 1

- [ ] T007 [US1] [blockedBy: T005,T006] 运行 `tests/contract/test_communication_channel.py` 确认按预期红（失败原因为制品缺失而非断言写错），把命令、真实红输出与退出码落 `notes/red-first-evidence.md`；该记录 MUST 逐字引用 GATE-5 的门行（id + 名称 + 检查命令），MUST NOT 只写裸门 id。

### Implementation for User Story 1

- [ ] T008 [US1] [blockedBy: T007] 在 `shared/definitions/superagent-definitions.md` 就地新增 `## Communication Channel (通信通道)` 一节（FR-001、FR-002、FR-003、FR-004、FR-015、FR-021 的唯一规范性定义正文）：封闭通道分类与新增成员修订义务、管辖范围边界、不可采用形态的具名回退、通道选择判定规则与其封闭投影表（`channel_preference` × 读数 → 通道身份 + `channel_reason` 封闭四值）、能力读数封闭三值与保守回退、八个具名理由的封闭取值域、协议面描述符集与载体形态判定两张封闭表（含 `local-socket-protocol` 保留形态）、读数来源唯一性、通道身份为附加字段且不构成第八个角色字段、按路径引用既有节、零第二机制和解声明、探测的输入/判定/失败读法 owner 与其可执行形态与派发前宿主面的指针、术语规范形「通信通道（Communication Channel）」且不与「反馈通道（Feedback Channel）」混同；同次编辑在 preamble 增加一句指向本节，并在 `## Terminology Boundaries` 表增加一行指回本节；本节 MUST NOT 携带 owner 页既有契约测试禁止的字面量集合，MUST NOT 复制九项 `role-transition` item-id slug，MUST NOT 引入 `## What a Subagent Is` 标题。

- [ ] T009 [US1] [blockedBy: T008] 在 `shared/definitions/subagent-definitions.md` 增加**恰一条**指向通道节的指针行（FR-002、FR-026）；`shared/definitions/framework-map.md` MUST NOT 被本特性改动。

- [ ] T010 [US1] [blockedBy: T008,T009] 框架源 → 运行时镜像同步（两顶帽子 FR-026）：`python3 scripts/python/sync-mirrors.py --write --only shared`；随后 `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `shared/definitions/superagent-definitions.md` 与 `.specify/shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md` 与 `.specify/shared/definitions/subagent-definitions.md` 两对 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 1

- [ ] T011 [US1] [blockedBy: T010] 运行 `tests/contract/test_communication_channel.py` 全绿，并对通道分类的规范性定义正文做全仓计数读数（扫描 `shared/`、`skills/`、`scripts/`、`templates/`、`docs/` 与 `.specify/` 运行时副本），断言计数为 1 且其余出现位置均为路径引用（SC-001）；同时确认种植逆样本转红；读数落 `verification.md`。

**Checkpoint**: 通道概念、分类与选择规则在唯一 owner 页可判；本故事可独立验证，不依赖 US2…US5。

---

## Phase 3: User Story 2 - 派发前的能力探测（确定性、零副作用）(Priority: P1)

**Goal**: 父方在派发之前即可得到确定性的能力读数；探测对解析到的可执行文件做零进程、零端口、零写入的静态标记扫描；每一种探测结果都有具名读法；读数经探测记录一文一件落既有派发日志目录。

**Independent Test**: 对同一 CLI 与同一输入连续探测 ≥3 次，断言输出逐字节相同、退出码相同、探测前后工作树无新增或改动；对「不支持」与「无法判定」两种失败各造一个夹具，断言二者读法不同且都被具名记录（`requirements.md` US2 Independent Test、SC-003）。

### Tests for User Story 2 (MANDATORY) ⚠️

- [ ] T012 [P] [US2] 新建 `tests/contract/test_channel_probe.py`：钉两张封闭表在 owner 页的在位与形态（`contracts/channel-owner.contract.md` C-009）、声明事实不单独构成读数（C-010）、探测宿主面三项指针（C-016）、派发前而非派发后且不以「先失败再回退」替代（C-020）、同一 CLI 与同一输入三次输出与退出码逐字节相同（C-021）、零副作用全项——不写工作树、不启动任何进程、不绑定端口、不打开监听套接字、不作为服务端接受连接、不启动协议端点、不建立会话、不改变子代理或宿主状态、探测动作本身不写盘（C-022）、无跨运行缓存/registry/守护进程/端口占用（C-023）、封闭阶梯五阶各有具名结果且无未命名分支（C-024）、扫描形态是对解析到的可执行文件的字节标记匹配而非执行（C-025）、标记集合取且单条命中不构成协议面读数（C-026）、超时与读取失败是两种不同具名理由且读数均为 `undetermined`（C-027）、`CAPABILITY_MATRIX` 零改动且不被当作读数来源（C-029）、探测读数与声明事实不一致时以探测为准并具名记录（C-030）、探测是既有派发前置检查的附加项且五族表判定零改动（C-031）、探测段不改变五族表的族编号/族名/行数且既有逐族字面量断言继续通过（C-032）、`-h`/`--help`/`--version` 零副作用应答且未声明选项非零被拒（C-033）、读数以机器可解析形态输出且退出码只区分探测完成与参数/环境错误（C-034）。当前树先红。

### Red-run for User Story 2

- [ ] T013 [US2] [blockedBy: T005,T012] 运行 `tests/contract/test_channel_probe.py` 确认按预期红（失败原因为探测脚本缺失），把命令、真实红输出与退出码落 `notes/red-first-evidence.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 2

- [ ] T014 [US2] [blockedBy: T013] 新建只读功能性脚本 `scripts/python/channel-probe.py`（FR-008、FR-009、FR-010、FR-011、FR-023）：按 `contracts/channel-owner.contract.md` C-009 表一的合取标记集逐条匹配解析到的可执行文件字节，按表二的载体形态取读数与理由；实现 C-024 的封闭五阶梯（PATH 不可解析 → `unsupported`/`cli-not-found`；读取失败 → `undetermined`/`surface-unreadable`；扫描超出声明的时间上界 → `undetermined`/`surface-timeout`；零个标记集合取 → `unsupported`/`no-protocol-surface-declared`；一个集合取 → 查形态表；一个集合取但形态表无行 → `undetermined`/`envelope-unverifiable`）；扫描时间上界是该脚本的一个声明常量；输出为机器可解析形态且含读数、理由与命中的协议标识；退出码只区分「探测完成」与「参数/环境错误」，MUST NOT 用退出码承载读数；`-h`/`--help`/`--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒；MUST NOT 执行目标 CLI、MUST NOT 启动其任何子命令、MUST NOT 触发模型轮次或工具调用、MUST NOT 写入目标项目、MUST NOT 提供任何「忽略副作用」的开关。

- [ ] T015 [P] [US2] [blockedBy: T014] 在 `skills/internal/run-agent/references/dispatch-preflight.md` 追加一个**独立附加段**承载探测的派发前宿主面（FR-012）：既有五族前置检查表的行集、族编号、族名、判定与失败处置链 MUST 零改动，既有派发前自检的判定 MUST 零改动。

- [ ] T016 [P] [US2] [blockedBy: T014] 在 `skills/internal/run-agent/SKILL.md` 派发面增加「派发前调用探测 → 由**调用方**把探测记录写成既有派发日志目录下的逐件文件 `<label>.channel-probe.json` → attempt 记录只带一个指向它的 `capability_probe_ref` 指针」段（FR-012、FR-022）；判据一律按指针抵达 owner 页与探测契约，本段 MUST NOT 复制标记集、形态表或读数域。

- [ ] T017 [US2] [blockedBy: T015,T016] 镜像同步（pair scripts strict + pair skills/internal）：`python3 scripts/python/sync-mirrors.py --write --only scripts --only skills/internal`；随后 `--check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `scripts/python/channel-probe.py`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md` 三对源/镜像 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 2

- [ ] T018 [US2] [blockedBy: T017] 运行 `tests/contract/test_channel_probe.py` 全绿；并对真实 CLI `qodercli` 与夹具各连续探测 ≥3 次，断言输出与退出码逐字节相同、探测前后 `git status --porcelain` 读数不变、探测不启动任何进程且不绑定端口（SC-003）；三次读数、命令与工作树读数落 `verification.md`。

**Checkpoint**: 派发前探测可判且零副作用；本故事在 US1 的通道节之上独立可验证。

---

## Phase 4: User Story 3 - 协议优先，回退是可判定的降级（不是静默失败）(Priority: P1)

**Goal**: 读数 `supported` 且派发声明 `auto` 时选中协议通道，其余每一格落到 stdio 并带非空理由；每一次回退留下通道身份、具名理由与能力读数指针；通道选择与回退不削弱既有派发注入、反嵌套与许可链纪律。

**Independent Test**: 造能力夹具矩阵（支持 / 不支持 / 无法判定 × 派发声明），逐格断言选中的通道与记录的理由字段一致且非空；再断言不存在「通道为 stdio 且理由字段缺失」的记录（`requirements.md` US3 Independent Test、SC-004）。

### Tests for User Story 3 (MANDATORY) ⚠️

- [ ] T019 [P] [US3] 新建 `tests/contract/test_channel_selection.py`：钉选择规则封闭表在 owner 页的完整投影与 `channel_reason` 封闭四值（C-006）、读数封闭三值与 `undetermined` 的保守回退（C-007）、每一种探测结果的具名读法与八个理由的封闭取值域（C-008）、`undetermined` 保守回退且不阻塞派发（C-028）、`supported` + `auto` MUST 选中协议通道（C-035）、回退记录含通道身份/具名理由/能力读数指针且不表现为失败（C-036）、「通道为 stdio 且 `channel_reason` 缺失或为空」的记录计数为 0 且夹具含一条故意缺失理由的逆样本使检查转红（C-037）、六格夹具矩阵逐格可判定且通道与理由一致非空（C-038）、探测读数 `supported` 但派发时协议面不可用时具名披露且不静默改判（C-039）、并发义务/报告义务/快速失败注入/重锚定锚点在两条通道下同样物理在场（C-042）、反嵌套与许可链纪律不变且协议通道不成为绕过派发前自检的路径（C-043）。当前树先红。

### Red-run for User Story 3

- [ ] T020 [US3] [blockedBy: T005,T019] 运行 `tests/contract/test_channel_selection.py` 确认按预期红（失败原因为派发面与附加字段缺失），把命令、真实红输出与退出码落 `notes/red-first-evidence.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 3

- [ ] T021 [P] [US3] [blockedBy: T020] 在 `skills/internal/run-agent/SKILL.md` 派发面落地通道选择与具名回退记录（FR-013、FR-014、FR-018、FR-019）：按 owner 页指针取得判定规则（不复制判据），记录通道身份、选择理由、派发声明、读数与理由、探测记录指针；既有派发注入（并发义务、报告义务、快速失败注入、重锚定锚点摘要）与反嵌套/许可链纪律 MUST 原样保留，协议通道 MUST NOT 成为绕过派发前自检的路径。

- [ ] T022 [P] [US3] [blockedBy: T020] 在 `skills/internal/create-team/scripts/dispatch.sh` 把通道附加字段写入既有 `<label>.attempt` 记录（FR-004、FR-014、FR-022）：`attempt_id` / `parent_identity` / `started_at` 三个必备字段的集合、顺序与取值零改动，既有记录格式零改动且仍可读；不新建第二存储根或通道专用日志根。

- [ ] T023 [P] [US3] [blockedBy: T020] 在 `skills/external/sdd-loop-driver/scripts/stage-runner.sh` 把通道附加字段写入既有阶段 sidecar / attempt 记录（FR-004、FR-022）：完成哨兵字面量、「最后非空行」判定、watcher 判定与退出码、阶段 deadline、卡死处置 MUST 零改动；不新建第二 runner、不替换或分叉既有 runner。

- [ ] T024 [P] [US3] [blockedBy: T020] 在 `skills/external/sdd-loop-driver/references/dispatch-recipes.md` 增加探测调用与通道记录的命令配方（按指针抵达 owner 页与探测契约，不复制标记集、形态表或读数域）。

- [ ] T025 [US3] [blockedBy: T021,T022,T023,T024] 镜像同步（pair skills/internal + pair skills/external）：`python3 scripts/python/sync-mirrors.py --write --only skills/internal --only skills/external`；随后 `--check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `skills/internal/run-agent/SKILL.md`、`skills/internal/create-team/scripts/dispatch.sh`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md` 四对源/镜像 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 3

- [ ] T026 [US3] [blockedBy: T025] 运行 `tests/contract/test_channel_selection.py` 全绿，并把六格夹具矩阵的逐格通道与理由读数表、以及「通道为 stdio 且理由缺失」记录的计数读数（期望 0）落 `verification.md`（SC-004）。

**Checkpoint**: 协议优先与具名回退可判，零静默回退；本故事独立可验证。

---

## Phase 5: User Story 4 - 两条通道下同一套协议语义与载体证据 (Priority: P2)

**Goal**: 通道维度不触碰既有载体证据与结算语义；判定引擎零改动；通道附加字段被引擎忽略；两条通道下结算读数逐值一致；既有记录与 legacy 记录不被改写。

**Independent Test**: 同一夹具在两条通道下各跑一次结算，断言得到的结算值与所需正证据类型逐值一致；再断言判定引擎的动作集、退出码与违例种类集合零新增（`requirements.md` US4 Independent Test、SC-005、SC-008、SC-009）。

### Tests for User Story 4 (MANDATORY) ⚠️

- [ ] T027 [P] [US4] 新建 `tests/contract/test_carrier_and_settlement.py`：钉本特性不引入新回传载体故 § Carrier Evidence 与 § Termination 零改动且判定引擎与其契约测试零改动（C-013）、条件修订义务保留而本特性不作该修订（C-014）、零第二机制和解声明在位（C-015）、中途失效不得把断连推断为取消且按既有结算契约从既有证据判定（C-040）、任一条通道上的完成判定依据与结算值域及每值正证据要求与变更前同一套（C-041）、无新载体（C-045）、载体证据封闭表行集/ID/证据列/形态 owner 列不变（C-046）、结算七值与每值正证据与结算时刻规则与反应与版本与 legacy 规则与结算违例三 kind 不变（C-047）、判定引擎动作集与退出码与违例种类集合零新增且其契约测试零改动（C-048）、同一 attempt 记录加/不加通道附加字段两次跑引擎的结算读数逐值一致且逆样本（把附加字段写进三个必备字段之一）转红（C-049）、全仓无第二份载体表或第二份结算副本（C-050）、上行五要素与四类消息在两条通道下语义相同且未分类进度不得上行且显式异常行不得被绕过（C-051）、同一夹具在两条通道下结算值与所需正证据类型逐值一致（C-052）、既有记录与 legacy 记录不被改写且仍可读且无通道字段的 legacy 记录不得被据此推断通道（C-053）、既有 runner 与既有线继续可读可判（C-054）、迁移兼容（C-068）。当前树先红。

### Red-run for User Story 4

- [ ] T028 [US4] [blockedBy: T005,T027] 运行 `tests/contract/test_carrier_and_settlement.py` 确认按预期红，把命令、真实红输出与退出码落 `notes/red-first-evidence.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 4

- [ ] T029 [P] [US4] [blockedBy: T028] 零改动比对读数落 `notes/zero-change-diff.md`：把 T001 落盘的 § Carrier Evidence 与 § Termination 段落字节读数、`scripts/python/role-edge-check.py`（只读）与 `tests/contract/test_role_edge_engine.py`（只读）的 `sha256sum` 在变更集落位后逐项复算并 diff，断言全部为空（FR-005、FR-016、FR-020）。

- [ ] T030 [P] [US4] [blockedBy: T028,T022,T023] 附加字段被引擎忽略读数落 `notes/additive-fields-engine.md`：同一 attempt 记录在加入通道附加字段前后各跑一次 `python3 scripts/python/role-edge-check.py`（只读）`--action settle`，断言结算值与所需正证据类型逐值一致；并跑逆样本（把附加字段写进 `attempt_id` / `parent_identity` / `started_at` 之一）确认断言转红。

- [ ] T031 [P] [US4] [blockedBy: T028] 两条通道各一次结算的逐值一致读数落 `notes/two-channel-settlement.md`：协议通道格以**夹具载体**提供，MUST NOT 引入真实协议实现；断言结算值与所需正证据类型逐值一致、上行五要素与四类消息语义相同、未分类进度不得上行、显式异常行不得被绕过。

- [ ] T032 [P] [US4] [blockedBy: T028] 迁移与兼容读数落 `notes/legacy-and-runner.md`：既有记录与 legacy 记录的 `git diff` 为空且仍可读、无通道字段的 legacy 记录不被据此推断通道；既有 runner（`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/external/sdd-loop-driver/scripts/run-stage.sh`、`skills/internal/create-team/scripts/dispatch.sh`）与既有线的一次完成判定读数在变更前后一致。

### Verification for User Story 4

- [ ] T033 [US4] [blockedBy: T029,T030,T031,T032] 运行 `tests/contract/test_carrier_and_settlement.py` 全绿，并把判定引擎 `python3 scripts/python/role-edge-check.py --help` 的动作集、退出码与违例种类读数（零新增）与两条通道的结算读数落 `verification.md`（SC-005、SC-008、SC-009）。

**Checkpoint**: 换通道不换语义；载体证据、结算与判定引擎零改动可判。

---

## Phase 6: User Story 5 - 既有纪律零改动，迁移与兼容可判 (Priority: P2)

**Goal**: 零新增机制、脚本接口契约、目录治理、命名有据、两顶帽子、镜像一致、不新增 instructions 常驻节、既有判定纪律零改动、确认门扫描零新增命中、并发写者不同路径、迁移兼容与不承诺全宿主适配，全部可判。

**Independent Test**: 对哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、确认门做变更前后读数比对，断言 diff 为空；对既有记录文件做 `git diff`，断言为空（`requirements.md` US5 Independent Test、SC-006、SC-007、SC-010、SC-011、SC-013）。

### Tests for User Story 5 (MANDATORY) ⚠️

- [ ] T034 [P] [US5] 新建 `tests/contract/test_channel_engineering.py`：钉变更集结构审计的成员集计数全为 0 且种植逆样本（带监听循环的脚本）转红（C-055）、交付形态落在提示词/脚本/配方/文档之内（C-056）、探测记录一文一件且派生索引即读即建（C-057）、逐脚本接口三项读数（C-058）、无新运行时目录与无新顶层目录（C-059）、命名有据且协议名按官方写法 A2A / ACP 且通道成员标识与读数三值与理由集不得另起别名（C-060）、两顶帽子——改动落框架源而非只改运行时副本（C-061）、镜像一致性判据为「本次触及的镜像对无新增漂移」（C-062）、instructions 指针节与其模板零改动（C-063）、哨兵字面量与「最后非空行」判定与 watcher 判定与退出码与阶段 deadline 与卡死处置与确认门零改动（C-064）、不改阶段链且不新建第二 runner（C-065）、测试优先且唯一入口为 `scripts/bash/run-tests.sh`（C-066）、不承诺为所有宿主 agent CLI 适配协议通道（C-067）、模拟两个写者断言落在不同路径（C-069）、确认门扫描在五个被触及声明文件上的命中数不高于基线（C-070）。当前树先红。

- [ ] T035 [P] [US5] 新建 `tests/integration/test_channel_fresh_init.py`：断言一个新建项目经 `specify init` 后获得通道节与指针行，且运行时副本与框架源在通道节上逐字节相同。当前树先红。

- [ ] T036 [P] [US5] 新建 `tests/contract/test_research_artifact.py`：钉 `research.md`（只读）的七条调研问题逐条对应（C-071）、每条外部事实带 URL/发布或更新日期/访问日期三元组且无法取得日期时显式写「来源未标注日期」（C-072）、A2A 与 ACP 各自的传输层/消息模型/能力发现 agent card/任务生命周期/流式与取消/鉴权/与 MCP 的关系/成熟度与治理状态八个维度（C-073）、可表示性与缺口小节在场且按路径引用既有表而不复制（C-074）、每个缺口给出扩展/映射为既有消息类/判为不可表示而不采用之一的处置读法且不可表示者说明落在哪一条约束（C-075）、来源冲突如实记录两侧原文与各自 URL（C-076）、`qodercli` 的协议面事实读数与可复算的探测方法（C-077）、其它宿主 CLI 只做事实记录且逆样本「将为 X 适配协议通道」句式转红（C-078）、形态边界说明与不满足者按具名回退处理（C-079）。当前树先红。

### Red-run for User Story 5

- [ ] T037 [US5] [blockedBy: T034,T035,T036] 运行 `tests/contract/test_channel_engineering.py`、`tests/integration/test_channel_fresh_init.py`、`tests/contract/test_research_artifact.py` 确认按预期红，把命令、真实红输出与退出码落 `notes/red-first-evidence.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 5

- [ ] T038 [P] [US5] [blockedBy: T037] 变更集结构审计读数落 `notes/zero-new-machinery-audit.md`（FR-021、FR-028）：对变更集文件清单逐项计数常驻服务 / 守护进程 / 调度器 / 第二 registry / 第二状态面 / 集成队列 / 第二 ownership，断言全部为 0；并跑种植逆样本（一个带监听循环的脚本）确认断言转红。本行审计覆盖截至本阶段的变更集；全量变更集落位后的复算在 T057 收口。

- [ ] T039 [P] [US5] [blockedBy: T037] 逐脚本接口三项读数落 `notes/script-interface-readings.md`（FR-023）：对本变更集内新增或修改的每个功能性脚本（含 `scripts/python/channel-probe.py` 与两个既有 shell runner）逐项记录 `--help` 退出码 0 且无写入、`--version` 退出码 0 且无写入、未声明选项以非零退出被拒（SC-011）。

- [ ] T040 [P] [US5] [blockedBy: T037] 确认门扫描零新增命中读数落 `notes/confirmation-gate-scan.md`（FR-026、FR-028）：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对五个被触及声明文件的逐文件命中数相对 T001 落盘基线逐项不增；同时把 `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 的阻断门读数与 `tests/contract/test_clause_coverage.py` 中 `GATE_TOTAL` 的既有漂移作为**既有事实**记录在案——本特性的判据是「命中数不增」，MUST NOT 写成「总数等于某值」（后者在本 commit 不可通过）。

- [ ] T041 [P] [US5] [blockedBy: T037] 既有判定纪律零改动读数落 `notes/judgement-discipline-diff.md`（FR-015、FR-028）：对哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、卡死处置、确认门逐项做变更前后读数比对，断言 diff 为空（SC-006）。

- [ ] T042 [P] [US5] [blockedBy: T037] 两顶帽子、目录治理与命名读数落 `notes/two-hats-and-governance.md`（FR-024、FR-025、FR-026）：变更集内 `.specify/` 运行时副本的每一处改动均有对应框架源改动或由既有同步命令产生；无新运行时目录与新顶层目录；协议名按官方写法 A2A / ACP，通道成员标识、读数三值与理由集未另起别名。

- [ ] T043 [P] [US5] [blockedBy: T037] 并发写者验证读数落 `notes/two-writers-distinct-paths.md`（FR-022）：模拟两个写者各自对不同 label 探测一次，断言两者写出的路径集合不相交；派生索引即读即建，MUST NOT 引入两个并发写者会写同一路径的共享可变状态。

- [ ] T044 [P] [US5] [blockedBy: T037] 不新增 instructions 常驻节读数落 `notes/instructions-untouched.md`（FR-026、FR-028）：`templates/instructions-template.md` 与 `.specify/instructions.md` 的 `git diff` 为空；`tests/contract/test_instructions_budget_superagent_section.py` 的既有断言全部继续通过。

- [ ] T045 [P] [US5] [blockedBy: T037] 不承诺全宿主适配读数落 `notes/no-adaptation-promise.md`（FR-029）：`research.md`（只读）中不存在「将为 X 适配协议通道」这类承诺句式；未适配的宿主 CLI 保持 stdio 通道，其能力事实只做记录。

### Verification for User Story 5

- [ ] T046 [US5] [blockedBy: T038,T039,T040,T041,T042,T043,T044,T045] 运行 `tests/contract/test_channel_engineering.py`、`tests/integration/test_channel_fresh_init.py`、`tests/contract/test_research_artifact.py` 全绿，并把结构审计计数、镜像一致性读数、逐脚本接口读数与调研问题逐条对照落 `verification.md`（SC-007、SC-010、SC-011、SC-013）。

**Checkpoint**: 既有纪律零改动可判；两顶帽子、目录治理、命名与迁移兼容均有实测读数。

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: 文档与特性登记收口、全量镜像收口、唯一入口全量测试读数、交付面核验、`verification.md` 成文，以及六条契约绿点收口行。

- [ ] T047 [P] 在 `docs/reference/agents/design.md` 追加通道维度的用户面说明段：按指针指向 `shared/definitions/superagent-definitions.md` 的通道节，说明「这次走哪条通道、为什么、证据在哪」；MUST NOT 新建 docs 页面、MUST NOT 新增导航项、MUST NOT 在此复制通道分类成员集或读数域；`docs/` 不随框架分发，本行不产生镜像对。

- [ ] T048 [blockedBy: T046,T047] 全量镜像收口：`python3 scripts/python/sync-mirrors.py --write --only shared --only scripts --only skills/internal --only skills/external`；随后 `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 plan.md § Mirror Obligations 表所列每一对源/镜像逐一 `diff -q` exit 0（`docs/`、`tests/`、`test-evidence/` 无镜像义务）；读数落 `notes/two-hats-and-governance.md`。

- [ ] T049 [P] [blockedBy: T046] 特性登记复核（按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules）：`.specify/features/122-super-sub-channel.md` 的 Overview / Key Changes / Implementation Notes / Related Files 与 plan+tasks 事实同步，`.specify/features.md` 索引行状态与 Last Updated 同步；状态保持 `Planned`——`Implemented` 迁移归 `/speckit.implement`，本阶段 MUST NOT 提前翻转。

- [ ] T050 [blockedBy: T046,T047] 真实运行 `quickstart.md` 的四个场景（含 teardown），把命令与真实输出落 `notes/quickstart-run.md`；本阶段为文档型阶段，`quickstart.md` 中标注「实现后形态」的条目在本行之后才具备可执行形态，未具备的条目 MUST 如实记录为未执行并给出原因，MUST NOT 伪造读数。

- [ ] T051 [blockedBy: T048] 全量测试唯一入口读数：经 `scripts/bash/run-tests.sh --names-out <输出路径>` 采集当前失败名单，与 T001 冻结的失败名单做 `comm -13` 名字级比较，断言零新增失败；红/绿读数与运行命令记录落 `verification.md`（SC-012）。MUST NOT 以缩小选择、跳过、宣布 flaky 或重试至绿换取更快；环境判据一律指向本文件 § Environment Prerequisites，不在此复述。

- [ ] T052 [blockedBy: T046,T048,T051] 交付面在位核验与 `verification.md` 成文：对 plan.md § Expected Artifact Set 的每一成员逐一 `test -e`，缺一即失败；写出 SC-001…SC-013 逐条 status 与证据指针、DoD 状态、`deferred_tasks=`、按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 指针的 red-run record 块（每个红先行测试文件一个块，五字段齐备），并确认 `requirements.md` 的 FR/SC 语义未被本特性改写。

- [ ] T053 [blockedBy: T046,T051] 契约绿点收口 · channel-owner：运行 `tests/contract/test_communication_channel.py`（只读）、`tests/contract/test_channel_probe.py`（只读）、`tests/contract/test_channel_selection.py`（只读）、`tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-001…C-019 的断言全绿，并逐条核对守卫义务——定义性正文全仓计数为 1、六格矩阵逆样本转红、§ Carrier Evidence 与 § Termination 段落字节 diff 为空、owner 页既有守卫不破且框架源与运行时镜像逐字节相同；读数落 `verification.md`；认领 C-001…C-019。 [green: contracts/channel-owner.contract.md#C-001] [green: contracts/channel-owner.contract.md#C-002] [green: contracts/channel-owner.contract.md#C-003] [green: contracts/channel-owner.contract.md#C-004] [green: contracts/channel-owner.contract.md#C-005] [green: contracts/channel-owner.contract.md#C-006] [green: contracts/channel-owner.contract.md#C-007] [green: contracts/channel-owner.contract.md#C-008] [green: contracts/channel-owner.contract.md#C-009] [green: contracts/channel-owner.contract.md#C-010] [green: contracts/channel-owner.contract.md#C-011] [green: contracts/channel-owner.contract.md#C-012] [green: contracts/channel-owner.contract.md#C-013] [green: contracts/channel-owner.contract.md#C-014] [green: contracts/channel-owner.contract.md#C-015] [green: contracts/channel-owner.contract.md#C-016] [green: contracts/channel-owner.contract.md#C-017] [green: contracts/channel-owner.contract.md#C-018] [green: contracts/channel-owner.contract.md#C-019]

- [ ] T054 [blockedBy: T046,T051] 契约绿点收口 · capability-probe：运行 `tests/contract/test_channel_probe.py`（只读）与 `tests/contract/test_channel_selection.py`（只读）中承载 C-020…C-034 的断言全绿，并逐条核对守卫义务——三次探测逐字节相同、探测前后工作树读数不变、单条标记逆样本读为 `no-protocol-surface-declared`、副作用逆样本以 `undetermined`/`surface-unreadable` 收场、`scripts/python/execution-config.py` 字节 diff 为空、五族表段落与既有逐族字面量断言零改动；读数落 `verification.md`；认领 C-020…C-034。 [green: contracts/capability-probe.contract.md#C-020] [green: contracts/capability-probe.contract.md#C-021] [green: contracts/capability-probe.contract.md#C-022] [green: contracts/capability-probe.contract.md#C-023] [green: contracts/capability-probe.contract.md#C-024] [green: contracts/capability-probe.contract.md#C-025] [green: contracts/capability-probe.contract.md#C-026] [green: contracts/capability-probe.contract.md#C-027] [green: contracts/capability-probe.contract.md#C-028] [green: contracts/capability-probe.contract.md#C-029] [green: contracts/capability-probe.contract.md#C-030] [green: contracts/capability-probe.contract.md#C-031] [green: contracts/capability-probe.contract.md#C-032] [green: contracts/capability-probe.contract.md#C-033] [green: contracts/capability-probe.contract.md#C-034]

- [ ] T055 [blockedBy: T046,T051] 契约绿点收口 · channel-selection：运行 `tests/contract/test_channel_selection.py`（只读）与 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-035…C-044 的断言全绿，并逐条核对守卫义务——六格矩阵逐格通道与理由一致、逆样本（把 `auto` + `undetermined` 格的期望通道改成 `protocol`）转红、「stdio 且理由缺失」计数为 0、同一夹具两条通道结算读数逐值一致、两条通道下派发载荷的既有注入字面量同样在场；读数落 `verification.md`；认领 C-035…C-044。 [green: contracts/channel-selection.contract.md#C-035] [green: contracts/channel-selection.contract.md#C-036] [green: contracts/channel-selection.contract.md#C-037] [green: contracts/channel-selection.contract.md#C-038] [green: contracts/channel-selection.contract.md#C-039] [green: contracts/channel-selection.contract.md#C-040] [green: contracts/channel-selection.contract.md#C-041] [green: contracts/channel-selection.contract.md#C-042] [green: contracts/channel-selection.contract.md#C-043] [green: contracts/channel-selection.contract.md#C-044]

- [ ] T056 [blockedBy: T046,T051] 契约绿点收口 · carrier-and-settlement：运行 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-045…C-054 的断言全绿，并逐条核对守卫义务——三个零改动对象的字节 diff 为空且基线在实现前采集、附加字段加/不加的引擎结算读数逐值一致且逆样本转红、载体表与结算值表的定义性正文除 owner 页外计数为 0、既有记录文件 `git diff` 为空、既有 runner 一次完成判定读数变更前后一致；读数落 `verification.md`；认领 C-045…C-054。 [green: contracts/carrier-and-settlement.contract.md#C-045] [green: contracts/carrier-and-settlement.contract.md#C-046] [green: contracts/carrier-and-settlement.contract.md#C-047] [green: contracts/carrier-and-settlement.contract.md#C-048] [green: contracts/carrier-and-settlement.contract.md#C-049] [green: contracts/carrier-and-settlement.contract.md#C-050] [green: contracts/carrier-and-settlement.contract.md#C-051] [green: contracts/carrier-and-settlement.contract.md#C-052] [green: contracts/carrier-and-settlement.contract.md#C-053] [green: contracts/carrier-and-settlement.contract.md#C-054]

- [ ] T057 [blockedBy: T046,T048,T051] 契约绿点收口 · engineering-discipline：运行 `tests/contract/test_channel_engineering.py`（只读）与 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-055…C-070 的断言全绿，并在**全量变更集**落位后复算结构审计成员集计数全为 0 与种植逆样本转红、逐脚本接口三项读数、镜像一致性读数（判据为无新增漂移）、instructions 预算契约测试继续通过、红/绿读数经 `scripts/bash/run-tests.sh` 采集并落 `test-evidence/`、五个被触及声明文件的确认门扫描命中数不增；读数落 `verification.md`；认领 C-055…C-070。 [green: contracts/engineering-discipline.contract.md#C-055] [green: contracts/engineering-discipline.contract.md#C-056] [green: contracts/engineering-discipline.contract.md#C-057] [green: contracts/engineering-discipline.contract.md#C-058] [green: contracts/engineering-discipline.contract.md#C-059] [green: contracts/engineering-discipline.contract.md#C-060] [green: contracts/engineering-discipline.contract.md#C-061] [green: contracts/engineering-discipline.contract.md#C-062] [green: contracts/engineering-discipline.contract.md#C-063] [green: contracts/engineering-discipline.contract.md#C-064] [green: contracts/engineering-discipline.contract.md#C-065] [green: contracts/engineering-discipline.contract.md#C-066] [green: contracts/engineering-discipline.contract.md#C-067] [green: contracts/engineering-discipline.contract.md#C-068] [green: contracts/engineering-discipline.contract.md#C-069] [green: contracts/engineering-discipline.contract.md#C-070]

- [ ] T058 [blockedBy: T046,T051] 契约绿点收口 · research：运行 `tests/contract/test_research_artifact.py`（只读）中承载 C-071…C-079 的断言全绿，并逐条核对守卫义务——三元组齐备性为结构检查且不判断事实真伪、`research.md` 不出现下行七字段/上行五要素/四类消息/结算七值或载体证据表的定义性正文、探测方法与 `contracts/capability-probe.contract.md` 的阶梯一致（不一致时以 owner 页与探测契约为准）、承诺句式逆样本转红；读数落 `verification.md`；认领 C-071…C-079。 [green: contracts/research.contract.md#C-071] [green: contracts/research.contract.md#C-072] [green: contracts/research.contract.md#C-073] [green: contracts/research.contract.md#C-074] [green: contracts/research.contract.md#C-075] [green: contracts/research.contract.md#C-076] [green: contracts/research.contract.md#C-077] [green: contracts/research.contract.md#C-078] [green: contracts/research.contract.md#C-079]

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始；T001 必须先于本阶段其余行（`notes/` 目录与改前基线）。
- **User Story 1 (Phase 2)**: 依赖 Setup 完成；交付通道节——US2…US5 的实现按指针消费该节。
- **User Story 2 (Phase 3)**: 依赖 US1 的通道节（两张封闭表）；phase 顺序已保证，另在实现行显式 `blockedBy`。
- **User Story 3 (Phase 4)**: 依赖 US1 的通道节（选择规则封闭表）与 US2 的探测宿主面。
- **User Story 4 (Phase 5)**: 依赖 US3 的附加字段写入（`blockedBy: T022,T023`）与 Setup 的改前基线。
- **User Story 5 (Phase 6)**: 依赖 US1…US4 的实现落位（读数审计以变更集为对象）。
- **Polish (Phase 7)**: 依赖全部用户故事完成；契约绿点收口行依赖全量镜像收口与唯一入口全量测试读数。

### User Story Dependencies

- **User Story 1 (P1)**: Setup 之后可开始；不依赖其它故事。
- **User Story 2 (P1)**: 依赖 US1 的通道节；不依赖 US3…US5。
- **User Story 3 (P1)**: 依赖 US1 的通道节与 US2 的探测宿主面；不依赖 US4/US5。
- **User Story 4 (P2)**: 依赖 US3 的附加字段写入；不依赖 US5。
- **User Story 5 (P2)**: 依赖 US1…US4 的变更集。

### Within Each User Story

- 测试 MUST 先写并在当前树为红；红输出 MUST 落 `notes/red-first-evidence.md`
- 红跑之后才写实现
- 实现之后做镜像同步（两顶帽子）
- 镜像同步之后才做该故事的验证读数
- 故事在自身 Checkpoint 处可独立验证

### Parallel Opportunities

- Setup 的 T002…T005 可并行（不同写目标）
- 各故事内的测试作者行可与同故事其它测试作者行并行（不同测试文件）
- 各故事内的实现行在红跑之后可并行（不同源文件）
- 不同用户故事在 US1 的通道节落位后理论上可并行，但本线的读数审计（US4/US5）以完整变更集为对象，故按故事顺序推进更安全

---

## Parallel Example: User Story 5

```bash
# 三个测试作者行并行（三个互不重叠的测试文件）：
Task: "新建 tests/contract/test_channel_engineering.py"
Task: "新建 tests/integration/test_channel_fresh_init.py"
Task: "新建 tests/contract/test_research_artifact.py"
```

---

## Implementation Strategy

### MVP First

**MVP scope rule**: the MVP is the smallest set of **same-priority** user stories whose checkpoints are each independently testable. 本线有三条 P1 故事（US1/US2/US3），且它们共同构成一个独立有价值的增量——通道分类（US1）若无探测（US2）与选择/回退（US3）则只是一段无消费面的定义，探测若无选择规则则只是一次无后果的读数；因此 **MVP = US1 + US2 + US3**。

1. Complete Phase 1: Setup
2. Complete Phase 2: User Story 1（通道节落地）
3. Complete Phase 3: User Story 2（派发前探测）
4. Complete Phase 4: User Story 3（协议优先 + 具名回退）
5. **STOP and VALIDATE**: 按三条故事各自的 Checkpoint 独立验证
6. 再进入 P2 的 US4 / US5 与 Polish

### Incremental Delivery

1. Setup → 基线就位
2. US1 → 通道节与指针面可判
3. US2 → 派发前探测可判且零副作用
4. US3 → 协议优先与具名回退可判（MVP 达成）
5. US4 → 换通道不换语义可判
6. US5 → 既有纪律零改动可判
7. Polish → 文档、登记、全量测试与契约绿点收口

### Parallel Team Strategy

本线为单包路径（`stage max_parallel: 1`）。若并行化：US1 完成前不得开始 US2/US3；US1 完成后 US2 与 US3 的测试作者行可并行，但 US3 的实现行依赖 US2 的探测宿主面。

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- **Deferral discipline**: prefer `[~]` over leaving a task `[ ]` "for now" — `[~]` is a deliberate handoff with a recorded reason, while `[ ]` blocks completion and signals unfinished work.
- **绿点收口理由**：79 条条款跨六个测试文件，任何按故事分散的 `[green:]` 认领都会在同一契约内产生条款序倒退（`green-cross-phase`）；故绿点统一落在 Phase 7 的六条契约收口行，每契约一行、条款序单调、每条款恰一次。各故事的验证行只跑测试并留证，不带 `[green:]`。
