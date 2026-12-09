# Tasks: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Requirement ID**: 122 (from branch `122-super-sub-channel`)
**Requirement Key**: `122-super-sub-channel`
**Related Feature**: Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退） (from `.specify/features.md`，状态 Planned)
**Input**: Design documents from `.specify/specs/122-super-sub-channel/` — `plan.md`、`requirements.md`（35 FR / 13 SC）、`research.md`、`data-model.md`、`contracts/` ×6（82 条款：C-001…C-082）、`quickstart.md`、`feature-ref.md`；`checkpoints/03-plan.md`（阶段断点）
**Prerequisites**: plan.md (required), requirements.md (required for user stories), research.md, data-model.md, contracts/, quickstart.md, feature-ref.md

**Tests Mode**: ON — Constitution Principle IV "Test-First & Contract-Driven Implementation"（确定性 grep `grep -nE 'MUST|MANDATORY|NON-NEGOTIABLE|Test-First|TDD|Contract-Driven' .specify/constitution.md` 命中 `### IV. Test-First & Contract-Driven Implementation` 与 `Implementation MUST follow rigorous quality standards`）。本特性含可执行代码（新增只读脚本 `scripts/python/channel-probe.py`，以及两个既有 runner 的附加字段写入），Principle VII 的 `Template-only features: features with no executable runtime code judge Test-First as Partial (justified)` 门**不适用**；故测试按红先行 MANDATORY 发出，另按既有契约测试的同批不破义务（owner 页既有守卫、判定引擎、五族前置检查表）逐项复验。

**Tests**: 六个契约测试模块与一个集成测试模块全部红先行——被断言的通道节、探测脚本与附加字段在当前树均不存在。逆样本（种植第二份定义正文、单条标记夹具、理由缺失记录、把附加字段写进三个必备字段之一）随测试同批发出，证明守卫在对象被破坏时转红。测试运行唯一入口 `scripts/bash/run-tests.sh`（C-066）。

**Organization**: 任务按用户故事分组，故事内顺序为 测试（红）→ 红跑留证 → 实现 → 镜像同步 → 验证。US1 交付通道节（唯一 owner），US2/US3/US4 的实现按指针消费该节，故 US2 起各阶段对 US1 的 owner 页行显式 `blockedBy`。契约绿点不在各故事内分散认领——`contracts/` 的 82 条条款跨 US1…US5 的六个测试文件，任何按故事分散的认领都会在同一契约内产生条款序倒退；因此绿点统一收口在 Phase 7 的六条契约收口行（每契约一行，条款序单调），各故事的验证行只跑测试并留证、不带 `[green:]`。无 Phase 2 Foundational：唯一跨故事阻断前置是 US1 的通道节，它本身是 US1 的交付物，另立 Foundational 会造出第二个 owner。

## Definition of Done (DoD)

- DoD-1: Every task row is `[X]` (or `[~]` with a recorded deferral reason); zero `[ ]` / `[>]` rows remain.
- DoD-2: plan.md § Expected Artifact Set 的全部成员（32 项）在其规范路径在位，并在 `.specify/specs/122-super-sub-channel/verification.md` 逐条给出证据。
- DoD-3: 82 条契约条款（C-001…C-082）各被恰一条 `[green:]` 行认领一次，且每条被认领的检查通过。
- DoD-4: 新建的六个契约测试模块与一个集成测试模块经唯一入口 `scripts/bash/run-tests.sh` 全绿。
- DoD-5: 名字级测试比较显示相对 T001 冻结的失败名单零新增失败；既有失败不计数、基线不放宽不改写。
- DoD-6: 本特性触碰的镜像对字节一致，`sync-mirrors.py --check` 相对 T002 基线零 NEW drift。
- DoD-7: `.specify/specs/122-super-sub-channel/verification.md` 列出 SC-001…SC-013 逐条 status 与证据路径；quickstart 四个场景的真实运行记录在 `notes/quickstart-run.md`。
- DoD-8: 零改动对象分两类比较单位——① 文件级对象（`scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py`、`templates/instructions-template.md`、`.specify/instructions.md`）在 `BASELINE..HEAD` 区间的 `git diff` 为空；② owner 页 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination 两段按**成员级**规范化正文比对，差异为空（MUST NOT 以整文件 diff 代替——该文件因新增通道节而整文件 diff 非空）；`BASELINE` 的取法按 `requirements.md` § Success Criteria 的度量口径；确认门扫描在五个被触及声明文件上的命中数相对 T001 基线不增。

**DoD Status**: pending

## Completion Gate

- GATE-1: Zero NEW test failures by name — check: 经唯一入口 `scripts/bash/run-tests.sh --names-out <输出路径>` 采集当前失败名单后，与 T001 冻结的失败名单做 `comm -13` 比较，输出为空（比较形态、捕获标志与基线路径 owner：`.specify/skills/internal/implement-feature/SKILL.md` § Test runs；本文件不具名第二路径）。
- GATE-2: Touched mirrors byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW DIFF 行，且 plan.md § Mirror Obligations 表所列每一对源/镜像逐一 `diff -q` exit 0。
- GATE-3: No open/claimed rows — check: `grep -cE '^- \[[ >]\]' .specify/specs/122-super-sub-channel/tasks.md` 返回 0（`[~]` 行如有，列于 `.specify/specs/122-super-sub-channel/verification.md` 的 `deferred_tasks=`）。
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/122-super-sub-channel/verification.md`, every criterion whose `**Path**` marker reads `final` has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present. A `final`-path criterion in `blocked` / `deferred` / `fail` fails this gate unless an explicit user waiver names that criterion. Condition set owner: `shared/workflow/acceptance-hardening.md` § Gates — this row carries the check, not a second schema.
- GATE-5: Red-run record complete and valid — check: over `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的**唯一承载文件**；各红跑行 T007 / T013 / T020 / T028 / T037 直接把块写入该文件，MUST NOT 另建第二份同 schema 记录）：(A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/122-super-sub-channel/verification.md` exits 0；(B) `grep -cE '^red_run_exit_code=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(C) `grep -cE '^red_run_failing_count=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/122-super-sub-channel/verification.md`；(D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/122-super-sub-channel/verification.md` value resolves to an existing, non-empty file (`test -s`)；(E) `grep -cE '^red_run_command=' .specify/specs/122-super-sub-channel/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/122-super-sub-channel/verification.md`；then RUN→READ：确认名字与计数一致、每条 red-first 声明引用的标签存在且覆盖同一测试集。Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary — this row carries the check, not a second schema.
- GATE-6: Structural validity — check: `python3 .specify/scripts/python/validate-tasks.py .specify/specs/122-super-sub-channel/tasks.md` exit 0；`python3 .specify/scripts/python/account-clause-coverage.py .specify/specs/122-super-sub-channel` exit 0（条款通道零 uncovered 超出冻结基线）。
- GATE-7: Zero-change objects unchanged — check: ① 文件级对象：`git diff BASELINE..HEAD -- scripts/python/role-edge-check.py tests/contract/test_role_edge_engine.py scripts/python/execution-config.py templates/instructions-template.md .specify/instructions.md` 输出为空；② owner 页 `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination 两段按 T001 落盘的**段落字节读数**逐项比对，差异为空（成员级比较；该文件整文件 diff 因新增通道节而**非空**，MUST NOT 用整文件 diff 代替该比对）；`BASELINE` 的取法按 `requirements.md` § Success Criteria 的度量口径，MUST NOT 用裸 `git diff`（工作树 vs 暂存区 vs 某提交）。
- GATE-8: Deliverable surface present — check: 对 plan.md § Expected Artifact Set 的每一成员 `test -e`，缺一即门失败。
- GATE-9: Confirmation-gate scan adds no hits — check: `python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对五个被触及声明文件的逐文件命中数相对 T001 落盘基线不增。
- GATE-10: Probe is deterministic and side-effect free — check: 对**真实 CLI `qodercli` 与夹具各连续探测 ≥3 次**（对象范围与 T018 一致），每次**探测脚本的 stdout 输出与退出码**逐字节相同（比较对象是探测输出，不是调用方写入的探测记录——后者含 `probed_at`），探测前后两次 `git status --porcelain` 读数逐行相同（delta 为空；MUST NOT 要求该读数本身为空），且证据记录三次运行均未触发 `surface-timeout` 分支（触发时按 fast-fail 纪律具名上报为环境异常，MUST NOT 重跑至绿）。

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
| 12a | expected-artifact | `.specify/specs/122-super-sub-channel/verification.md` | produce | T052 | implement 阶段产出；red-run record 块由 T007 / T013 / T020 / T028 / T037 直接写入该文件，T052 成文时 MUST NOT 覆写这些块 |
| 13 | expected-artifact | `shared/definitions/superagent-definitions.md` | update | T008 | 新增通道节 + preamble 一句 + Terminology Boundaries 一行 |
| 14 | expected-artifact | `shared/definitions/subagent-definitions.md` | update | T009 | 恰一条指向通道节的指针行 |
| 15 | expected-artifact | `scripts/python/channel-probe.py` | produce | T014 | 唯一新建源文件 |
| 16 | expected-artifact | `skills/internal/run-agent/SKILL.md` | update | T016, T021 | T016 落探测调用与探测记录写入；T021 落通道选择、具名回退记录、FR-034 冲突行与 FR-035 重试语义；同次编辑 MUST 把该文件 § Role-edge downlink 载荷块中逐字列出的下行角色字段标识符改为按路径引用 owner 页（analyze `A-11`） |
| 17 | expected-artifact | `skills/internal/run-agent/references/dispatch-preflight.md` | update | T015 | 附加探测段；既有五族表零改动 |
| 18 | expected-artifact | `skills/internal/create-team/scripts/dispatch.sh` | update | T022 | 通道附加字段写入既有 attempt 记录；既有 `carrier` 字面量 `c2-subprocess` 本线不改，但通道节 MUST 写明 `carrier`（C1–C6 派生词表）与 `carrier_shape`（通道载体形态键集）正交（analyze `A-12`；该声明由 T008 落在 owner 页） |
| 19 | expected-artifact | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | update | T023 | 通道附加字段写入既有阶段 sidecar / attempt 记录 |
| 20 | expected-artifact | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | update | T024 | 探测与通道记录的命令配方（按指针） |
| 21 | expected-artifact | `docs/reference/agents/design.md` | update | T047 | 追加按指针的说明段；不新建页面 |
| 22 | expected-artifact | `tests/contract/test_communication_channel.py` | produce | T006 | owner 页通道节与指针面 |
| 23 | expected-artifact | `tests/contract/test_channel_probe.py` | produce | T012 | 探测确定性、零副作用、阶梯与脚本接口 |
| 24 | expected-artifact | `tests/contract/test_channel_selection.py` | produce | T019 | C-038 的完整夹具矩阵与零静默回退 |
| 25 | expected-artifact | `tests/contract/test_carrier_and_settlement.py` | produce | T027 | 载体表 / 结算 / 引擎零改动 |
| 26 | expected-artifact | `tests/contract/test_channel_engineering.py` | produce | T034 | 零新增机制、镜像、目录、命名、并发写者 |
| 27 | expected-artifact | `tests/contract/test_research_artifact.py` | produce | T036 | research.md 的结构与三元组 |
| 28 | expected-artifact | `tests/integration/test_channel_fresh_init.py` | produce | T035 | 新建项目经 `specify init` 获得通道节 |
| 29 | expected-artifact | `tests/fixtures/channel/` | produce | T005 | 夹具可执行文件（各载体形态与各失败读法）与 C-038 夹具矩阵数据 |
| 30 | expected-artifact | `.specify/features/122-super-sub-channel.md` | update | T049 | 状态保持 `Planned`；`Implemented` 迁移归 `/speckit.implement` |
| 31 | expected-artifact | `.specify/features.md` | update | T049 | 索引行状态与 Last Updated |

- **Sources**: exactly the plan's `## Fact Impact Sweep` affected entries and the plan's `### Expected Artifact Set` members（32 项，含 `verification.md`）. 本 plan 的 `## Fact Impact Sweep` 读数为 `no affected hits`（十一条事实类的全部命中均分类为 `coincidental`，零条 `affected`），因此本表**无** `affected-pinned-test` 行；行源只有 `### Expected Artifact Set` 的成员。
- **Actions**: `produce` the artifact, `update` it, or `execute re-pin` for an affected pinned test.
- Every affected entry and every member MUST be claimed by at least one row whose owning task performs that action.

## Environment Prerequisites

- pytest 解释器（`scripts/bash/run-tests.sh` 的 `resolve_python` 解析对象）: **partial** — probe: `bash scripts/bash/run-tests.sh --collect-only -q` @ 2026-12-09 → `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`；同一时点 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_role_edge_engine.py --collect-only -q` → 收集成功、`rc=0`（`/usr/bin/python3` 携带 pytest 8.4.2）；affected: **T059（解决行）**、T001(g) 与全部测试类行（T007、T013、T020、T028、T037、T051）与 GATE-1。实现阶段 MUST 先由 T059 解决解释器解析（置 `SPECKIT_PYTHON`，或让仓库 `.venv` 具备 pytest），MUST NOT 以跳过测试、缩小选择或宣布 flaky 代替。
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
- `- [~]` — **Deferred**. Reasons must be recorded in `.specify/specs/122-super-sub-channel/verification.md` under `deferred_tasks=`.

## Path Conventions

- Framework source（编辑面，两顶帽子 FR-026/C-061）: `shared/`、`skills/`、`scripts/`、`tests/`。
- Runtime mirrors（生成面，不手改）: `.specify/shared/`、`.specify/scripts/`、`.specify/skills/`（`scripts/python/sync-mirrors.py`）。
- Feature evidence: `.specify/specs/122-super-sub-channel/`（`notes/`、`verification.md`（规范位置 `.specify/specs/122-super-sub-channel/verification.md`；red-run record 块的唯一承载文件）、`coverage-baseline.txt`、`test-evidence/`）。
- 零改动消费面（只读，MUST NOT 编辑）: `scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py`、`templates/instructions-template.md`、`.specify/instructions.md`、`templates/commands/`（`.specify/templates/commands/` 已 RETIRED，本特性不触及任何命令模板，故 `regen-command-copies.py` 无 per-tool 扇出义务）。

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 在任何制品写入之前解决测试唯一入口的解释器前提，并冻结每一处「改前 vs 改后」前提的改前侧读数，建好运行期证据的落点。

- [ ] T059 解决 pytest 解释器解析（本文件 § Environment Prerequisites 记为 `partial` 的前提；承载 analyze `E-17`）：置 `SPECKIT_PYTHON` 或让仓库 `.venv` 具备 pytest，使 `scripts/bash/run-tests.sh` 的 `resolve_python` 解析成功；命令、日期与真实输出（含 `bash scripts/bash/run-tests.sh --collect-only -q` 的 `rc` 与解析到的解释器路径）落 `.specify/specs/122-super-sub-channel/test-evidence/interpreter-resolution.txt`；验证方式：该命令 `rc=0` 且不再出现 `no interpreter with pytest found`。MUST NOT 以跳过测试、缩小选择或宣布 flaky 代替；T001(g) 的失败名单冻结与 GATE-1 均依赖本行。

- [ ] T001 [blockedBy: T059] 建 `.specify/specs/122-super-sub-channel/notes/` 目录并冻结改前侧读数到 `notes/pre-change-measurements.md`（命令、日期、真实输出逐项粘贴）：(a) `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 与 § Termination 两段的字节读数（抽出段落 `sha256sum` + `git hash-object`；这两段是 DoD-8 与 GATE-7 的成员级比较基线，承载 FR-015 / FR-016 的零改动判据）；(b) `scripts/python/role-edge-check.py`、`tests/contract/test_role_edge_engine.py`、`scripts/python/execution-config.py` 三个文件的 `sha256sum`；(c) `python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md` 五个文件的逐文件命中数（GATE-9 的基线，承载 FR-026 / FR-028）；(d) `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 的阻断门读数与 `tests/contract/test_clause_coverage.py` 中 `GATE_TOTAL` 的既有漂移读数（该断言在本 commit 已经红，与本特性无关，判据因此写成「命中数不增」而非「总数等于某值」）；(e) `ls templates/commands` 在位与 `ls .specify/templates/commands` 不在位的读数；(f) `git status --porcelain` 读数；(g) 失败测试基线名单的捕获（FR-031；其路径、捕获标志与名字级比较形态归 `.specify/skills/internal/implement-feature/SKILL.md` § Test runs 所有，本行按该 owner 执行且 MUST NOT 具名第二路径）。

- [ ] T002 [P] [blockedBy: T001] 冻结镜像漂移基线：`python3 scripts/python/sync-mirrors.py --check` 的完整输出落 `notes/baseline-mirror-check.txt`（判据写成「本次触及的镜像对无**新增**漂移」，既有漂移 MUST 在编辑前实测并记录，MUST NOT 写成无法通过的绝对绿；该基线是 GATE-2 与 DoD-6 的比较对象，承载 FR-026）。

- [ ] T003 [P] 冻结条款覆盖基线：`python3 scripts/python/account-clause-coverage.py .specify/specs/122-super-sub-channel --freeze > .specify/specs/122-super-sub-channel/coverage-baseline.txt`（引擎缺省路径即该文件；首次全树核算时冻结，非首次全绿；该文件是 GATE-6 与 DoD-3 的冻结基线）。

- [ ] T005 [P] 创建夹具树 `tests/fixtures/channel/`：按 `contracts/capability-probe.contract.md` C-024 阶梯与 C-026/C-022 守卫义务各造一个夹具可执行文件（PATH 不可解析名 / 可读但零标记 / 单条标记逆样本 / 合取命中 `acp` / 合取命中 `a2a` / 合取命中但形态表无行 / 不可读 / 触发时间上界 / 被扫描时写盘或绑定端口的副作用逆样本），并按 `contracts/channel-selection.contract.md` C-038 造完整夹具矩阵数据（「支持但载体形态不可采纳」维两格的逐格期望通道与 `channel_reason` 按 `requirements.md`（只读）SC-004 的逐格理由规则登记；该维的夹具输入即本行同时产出的 C-080 逆样本）与一条故意缺失 `channel_reason` 的逆样本记录；本行同时产出 **C-080 的载体形态不可采纳逆样本**（命中协议标记集但其载体形态会移除或替换完成判定路径的夹具可执行文件）与 **C-006 守卫的矩阵外形态逆样本记录**（`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`），两者 MUST 在红跑行与全绿行之前可得（analyze `r3-wp03-F001` / `r3-wp03-F002`）；夹具 MUST 只读消费，MUST NOT 被探测脚本执行。

**Checkpoint**: 解释器前提已解决；改前读数、镜像基线、覆盖基线与夹具树就位；此后每一条「与改前一致」的前提都有带日期的基线可比。

---

## Phase 2: User Story 1 - 通道是什么、这次走哪条、为什么（可判定）(Priority: P1) 🎯 MVP

**Goal**: 通道概念、封闭二值分类、选择规则、读数与理由域、两张封闭表在唯一 owner 页落地；`subagent-definitions.md` 增加恰一条指针行；通道身份与理由作为附加字段的形态被钉住。

**Independent Test**: 取一条本特性引入后产生的派发记录，断言通道身份与选择理由字段非空且指向可解析的能力读数；再对通道分类做全仓定义性正文计数，断言恰有 1 处 owner、其余位置均为路径引用（`requirements.md` US1 Independent Test、SC-001、SC-002）。

### Tests for User Story 1 (MANDATORY) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] 新建 `tests/contract/test_communication_channel.py`：钉 owner 页 `## Communication Channel (通信通道)` 一节的封闭二值分类（`protocol` / `stdio`）与新增成员的修订义务（C-002）、管辖范围边界句——通道只管辖结构化回传与消息分类的载体，完成判定路径与通道无关（C-003）、会移除或替换完成判定路径的形态 MUST NOT 被采用的具名句（C-004）、选择规则唯一 owner 与机械可判定句（C-005）、通道身份与理由作为附加字段落在既有载体记录且不构成下行七字段之外的第八个角色字段（C-011）、不复制下行七字段/上行五要素/四类消息/结算七值/载体证据封闭表的按路径引用形态（C-012）、术语规范形与 `## Terminology Boundaries` 指回行（C-017）、`shared/definitions/subagent-definitions.md`（只读）恰一条指针行且 `shared/definitions/framework-map.md`（只读）未被改动（C-018）、owner 页既有守卫不破与框架源/运行时镜像逐字节相同（C-019）；并含 C-001 的定义性正文计数恰为 1 的断言与其种植逆样本——扫描范围按 C-001 声明的框架源树（`shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`src/`、`docs/`）与其 `.specify/` 镜像子树，`.specify/specs/**` 显式排除；逆样本在该扫描范围内的任一非 owner 文件种植一份成员枚举 → 红、C-044 的「不建第二状态面/第二 registry/第二存储根/通道专用日志根」断言（该函数 `test_additive_fields_only` 被 C-011 与 C-044 两条分属不同契约的条款同时指定为唯一计划测试（analyze `A-03`），本行 MUST 为两条条款各写一组独立断言，使任一条款被单独破坏时该测试转红）。当前树先红。

### Red-run for User Story 1

- [ ] T007 [US1] [blockedBy: T005,T006,T059] 运行 `tests/contract/test_communication_channel.py` 确认按预期红（失败原因为制品缺失而非断言写错），把命令、真实红输出与退出码以 `## Red-run record — tests/contract/test_communication_channel.py` 块写入 `.specify/specs/122-super-sub-channel/verification.md`；该记录 MUST 逐字引用 GATE-5 的门行（id + 名称 + 检查命令），MUST NOT 只写裸门 id。

### Implementation for User Story 1

- [ ] T008 [US1] [blockedBy: T007] 在 `shared/definitions/superagent-definitions.md` 就地新增 `## Communication Channel (通信通道)` 一节（FR-001、FR-002、FR-003、FR-004、FR-015、FR-021 的唯一规范性定义正文）：封闭通道分类与新增成员修订义务、管辖范围边界、不可采用形态的具名回退、通道选择判定规则与其封闭投影表（`channel_preference` × 读数 → 通道身份 + `channel_reason` 封闭四值）、能力读数封闭三值与保守回退、八个具名理由的封闭取值域、协议面描述符集与载体形态判定两张封闭表（含 `local-socket-protocol` 保留形态；表二的 `supported` 行只对应**可采纳**载体形态，FR-032 / C-080——会移除或替换完成判定路径、或落入 FR-021 零新增机制封闭成员集的形态 MUST NOT 出现 `supported` 行）、读数来源唯一性、通道身份为附加字段且不构成第八个角色字段、按路径引用既有节、零第二机制和解声明、探测的输入/判定/失败读法 owner 与其可执行形态与派发前宿主面的指针、术语规范形「通信通道（Communication Channel）」且不与「反馈通道（Feedback Channel）」混同；本节 MUST 写明 `carrier`（owner 页 § Carrier Evidence 的 C1–C6 派生词表）与 `carrier_shape`（通道载体形态键集）**正交**、值域不交、同一条记录上可并存且 MUST NOT 互相覆盖（analyze `A-12`）；若同一次变更被两词表（`requirements.md` FR-021 与 § Zero Second Mechanism 的成员名）给出相反判定，本节 MUST 具名记录该差异（C-055 ③；analyze `r3-wp03-F004`）；同次编辑在 preamble 增加一句指向本节，并在 `## Terminology Boundaries` 表增加一行指回本节；本节 MUST NOT 携带 owner 页既有契约测试禁止的字面量集合，MUST NOT 复制九项 `role-transition` item-id slug，MUST NOT 引入 `## What a Subagent Is` 标题。

- [ ] T009 [US1] [blockedBy: T008] 在 `shared/definitions/subagent-definitions.md` 增加**恰一条**指向通道节的指针行（FR-002、FR-026）；`shared/definitions/framework-map.md` MUST NOT 被本特性改动。

- [ ] T010 [US1] [blockedBy: T008,T009] 框架源 → 运行时镜像同步（两顶帽子 FR-026）：`python3 scripts/python/sync-mirrors.py --write --only shared`；随后 `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `shared/definitions/superagent-definitions.md` 与 `.specify/shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md` 与 `.specify/shared/definitions/subagent-definitions.md` 两对 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 1

- [ ] T011 [US1] [blockedBy: T010] 运行 `tests/contract/test_communication_channel.py` 全绿，并对通道分类的规范性定义正文做计数读数——扫描范围按 `contracts/channel-owner.contract.md` C-001 的声明：框架源树（`shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`src/`、`docs/`）与其 `.specify/` 镜像子树，`.specify/specs/**` 显式排除（本线契约与计划写的是「owner 页 MUST 拥有什么」的要求，不是定义性正文）；断言计数为 1 且其余出现位置均为路径引用（SC-001）；同时确认种植逆样本转红；读数落 `verification.md`。

**Checkpoint**: 通道概念、分类与选择规则在唯一 owner 页可判；本故事可独立验证，不依赖 US2…US5。

---

## Phase 3: User Story 2 - 派发前的能力探测（确定性、零副作用）(Priority: P1)

**Goal**: 父方在派发之前即可得到确定性的能力读数；探测对解析到的可执行文件做零进程、零端口、零写入的静态标记扫描；每一种探测结果都有具名读法；读数经探测记录一文一件落既有派发日志目录。

**Independent Test**: 对同一 CLI 与同一输入连续探测 ≥3 次，断言输出逐字节相同、退出码相同、探测前后工作树无新增或改动；对「不支持」与「无法判定」两种失败各造一个夹具，断言二者读法不同且都被具名记录（`requirements.md` US2 Independent Test、SC-003）。

### Tests for User Story 2 (MANDATORY) ⚠️

- [ ] T012 [P] [US2] 新建 `tests/contract/test_channel_probe.py`：钉两张封闭表在 owner 页的在位与形态（`contracts/channel-owner.contract.md` C-009）、声明事实不单独构成读数（C-010）、探测宿主面三项指针（C-016）、派发前而非派发后且不以「先失败再回退」替代（C-020）、同一 CLI 与同一输入三次**探测脚本的 stdout 输出与退出码**逐字节相同（比较对象是探测输出，不是调用方写入的探测记录；C-021）、零副作用全项——不写工作树、不启动任何进程、不绑定端口、不打开监听套接字、不作为服务端接受连接、不启动协议端点、不建立会话、不改变子代理或宿主状态、探测动作本身不写盘（C-022）、无跨运行缓存/registry/守护进程/端口占用（C-023）、封闭阶梯为**四阶（①…④）且第 ④ 阶内含三个具名子分支、合计六个具名结果**，无未命名分支（C-024；阶数与子分支计数归 C-024 所有，本行按指针引用，MUST NOT 另立枚举）、扫描形态是对解析到的可执行文件的字节标记匹配而非执行（C-025）、标记集合取且单条命中不构成协议面读数（C-026）、超时与读取失败是两种不同具名理由且读数均为 `undetermined`（C-027）、`CAPABILITY_MATRIX` 零改动且不被当作读数来源（C-029）、探测读数与声明事实不一致时以探测为准并具名记录（C-030）、探测落在既有派发前置检查之外的独立附加段（不是五族表的第五族或表内成员项）且五族表判定零改动（C-031）、探测段不改变五族表的族编号/族名/行数且既有逐族字面量断言继续通过（C-032）、`-h`/`--help`/`--version` 零副作用应答且未声明选项非零被拒（C-033）、读数以机器可解析形态输出且退出码只区分探测完成与参数/环境错误（C-034）、`supported` 读数 MUST 同时满足载体形态可采纳条件且不可采纳时按 C-080 降级为具名 `unsupported` 理由（C-080；其计划测试函数 `tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier` 的断言由**本行**写作，载体形态不可采纳逆样本夹具由 T005 在红跑行之前产出——analyze `r3-wp03-F002`）；该文件的 `test_probe_host_surface` 被 C-016 与 C-031 两条条款同时指定为唯一计划测试（analyze `A-03` / `A-08`），本行 MUST 为两条条款各写一组独立断言。当前树先红。

### Red-run for User Story 2

- [ ] T013 [US2] [blockedBy: T005,T012,T059] 运行 `tests/contract/test_channel_probe.py` 确认按预期红（失败原因为探测脚本缺失），把命令、真实红输出与退出码以 `## Red-run record — tests/contract/test_channel_probe.py` 块写入 `.specify/specs/122-super-sub-channel/verification.md`（块语法与五字段集归 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，本行不复述其 schema）；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 2

- [ ] T014 [US2] [blockedBy: T013] 新建只读功能性脚本 `scripts/python/channel-probe.py`（FR-008、FR-009、FR-010、FR-011、FR-023）：按 `contracts/channel-owner.contract.md` C-009 表一的合取标记集逐条匹配解析到的可执行文件字节，按 C-009 **表二**（载体形态判定表）取读数与理由；按 `contracts/capability-probe.contract.md` C-024 的封闭阶梯（四阶 + 第 ④ 阶的三个具名子分支）逐阶实现，每一阶的读数与理由按指针取自 C-024 与 C-009 的两张表，本行 MUST NOT 复制该枚举（analyze `A-07`）；`supported` 读数 MUST 同时满足 C-080 的载体形态可采纳条件（FR-032）；扫描时间上界是该脚本的一个声明常量；输出为机器可解析形态且含读数、理由与命中的协议标识；退出码只区分「探测完成」与「参数/环境错误」，MUST NOT 用退出码承载读数；`-h`/`--help`/`--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒；MUST NOT 执行目标 CLI、MUST NOT 启动其任何子命令、MUST NOT 触发模型轮次或工具调用、MUST NOT 写入目标项目、MUST NOT 提供任何「忽略副作用」的开关。

- [ ] T015 [P] [US2] [blockedBy: T014] 在 `skills/internal/run-agent/references/dispatch-preflight.md` 追加一个**独立附加段**承载探测的派发前宿主面（FR-012）：既有五族前置检查表按 `contracts/capability-probe.contract.md` C-031 声明的「零改动」成员集（该成员集归 C-031 所有，本行按指针引用，MUST NOT 另立成员集）MUST 零改动，既有派发前自检的判定 MUST 零改动；探测段的结论 MUST 遵守该文件既有的记录面（每项 ≤3 行摘要写入调用方状态脊 / 派发凭证的前置检查段）。

- [ ] T016 [P] [US2] [blockedBy: T014] 在 `skills/internal/run-agent/SKILL.md` 派发面增加「派发前调用探测 → 由**调用方**把探测记录写成既有派发日志目录下的逐件文件 `<label>.channel-probe.json` → attempt 记录只带一个指向它的 `capability_probe_ref` 指针」段（FR-012、FR-022）；判据一律按指针抵达 owner 页与探测契约，本段 MUST NOT 复制标记集、形态表或读数域。

- [ ] T017 [US2] [blockedBy: T015,T016] 镜像同步（pair scripts strict + pair skills/internal）：`python3 scripts/python/sync-mirrors.py --write --only scripts --only skills/internal`；随后 `--check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `scripts/python/channel-probe.py`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md` 三对源/镜像 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 2

- [ ] T018 [US2] [blockedBy: T017] 运行 `tests/contract/test_channel_probe.py` 全绿；并对真实 CLI `qodercli` 与夹具各连续探测 ≥3 次，断言**探测脚本的 stdout 输出与退出码**逐字节相同（比较对象不是调用方写入的探测记录）、探测前后两次 `git status --porcelain` 读数逐行相同（delta 为空；MUST NOT 要求该读数本身为空）、探测不启动任何进程且不绑定端口（SC-003）；证据 MUST 记录三次运行均未触发 `surface-timeout` 分支（触发时按 fast-fail 纪律具名上报为环境异常，MUST NOT 重跑至绿）；三次读数、命令与两次工作树读数落 `.specify/specs/122-super-sub-channel/verification.md`。

- [ ] T060 [US2] [blockedBy: T008,T014,T017] FR-032 的承载与验证（`supported` 读数 MUST 同时满足载体形态可采纳条件；契约条款 `contracts/channel-owner.contract.md` C-080）：产出路径——`tests/fixtures/channel/` 的 C-080 逆样本夹具由 T005 在红跑行之前产出（analyze `r3-wp03-F002`）、`tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier` 的断言由 T012 写作；本行核对 T008 落地的 owner 页通道节表二只给**可采纳**载体形态 `supported`、T014 落地的探测脚本按 C-080 判定可采纳性（不满足时 MUST 就地补齐并同步镜像对：`python3 scripts/python/sync-mirrors.py --write --only shared --only scripts` 后 `--check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift）；验证方式——经唯一入口运行 `tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier`（该函数的断言由 T012 写作）全绿，且该逆样本的读数是 `unsupported` + 具名载体形态理由（不是 `supported`），且任何声明事实 / 子代理自述 / CLI 名称 / 提示词措辞都不把该读数提升为 `protocol`；读数落 `.specify/specs/122-super-sub-channel/verification.md`（SC-004）。

**Checkpoint**: 派发前探测可判且零副作用；本故事在 US1 的通道节之上独立可验证。

---

## Phase 4: User Story 3 - 协议优先，回退是可判定的降级（不是静默失败）(Priority: P1)

**Goal**: 读数 `supported` 且派发声明 `auto` 时选中协议通道，其余每一格落到 stdio 并带非空理由；每一次回退留下通道身份、具名理由与能力读数指针；通道选择与回退不削弱既有派发注入、反嵌套与许可链纪律。

**Independent Test**: 造能力夹具矩阵（支持 / 不支持 / 无法判定 × 派发声明），逐格断言选中的通道与记录的理由字段一致且非空；再断言不存在「通道为 stdio 且理由字段缺失」的记录（`requirements.md` US3 Independent Test、SC-004）。

### Tests for User Story 3 (MANDATORY) ⚠️

- [ ] T019 [P] [US3] 新建 `tests/contract/test_channel_selection.py`：钉选择规则封闭表在 owner 页的完整投影与 `channel_reason` 封闭四值（C-006）、读数封闭三值与 `undetermined` 的保守回退（C-007）、每一种探测结果的具名读法与八个理由的封闭取值域（C-008）、`undetermined` 保守回退且不阻塞派发（C-028）、`supported`（且载体形态可采纳）+ `auto` MUST 选中协议通道（C-035）、回退记录含通道身份/具名理由/能力读数指针且不表现为失败（C-036）、「通道为 stdio 且 `channel_reason` 缺失或为空」的记录计数为 0 且夹具含一条故意缺失理由的逆样本使检查转红（C-037）、完整夹具矩阵逐格可判定且通道与记录的 `channel_reason` 一致非空，「支持但载体形态不可采纳」维两格的逐格理由取值按 `requirements.md`（只读）SC-004 的逐格理由规则核对（C-038）、C-006 守卫的两种形态各得同一判定——矩阵内 `channel_reason = declared-stdio-only` 的合法「`stdio` + `supported`」记录 MUST NOT 判红、矩阵外「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」的落盘记录计数为 0 且其逆样本（夹具记录由 T005 产出）使检查转红（analyze `r3-wp03-F001`）、探测读数 `supported` 但派发时协议面不可用时具名披露且不静默改判（C-039）、并发义务/报告义务/快速失败注入/重锚定锚点在两条通道下同样物理在场（C-042）、反嵌套与许可链纪律不变且协议通道不成为绕过派发前自检的路径（C-043）、父方与子方通道身份记录不一致时产出具名冲突行且不静默择一（C-081 / FR-034）、重试以新 label 为新尝试且旧尝试记录保留、旧尝试读数不作当前结果（C-082 / FR-035）；该文件的 `test_selection_matrix_exhaustive` 被 C-006 与 C-038 两条条款同时指定为唯一计划测试（analyze `A-03`），本行 MUST 为两条条款各写一组独立断言。当前树先红。

### Red-run for User Story 3

- [ ] T020 [US3] [blockedBy: T005,T019,T059] 运行 `tests/contract/test_channel_selection.py` 确认按预期红（失败原因为派发面与附加字段缺失），把命令、真实红输出与退出码以 `## Red-run record — tests/contract/test_channel_selection.py` 块写入 `.specify/specs/122-super-sub-channel/verification.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 3

- [ ] T021 [P] [US3] [blockedBy: T020] 在 `skills/internal/run-agent/SKILL.md` 派发面落地通道选择与具名回退记录（FR-013、FR-014、FR-018、FR-019）：按 owner 页指针取得判定规则（不复制判据），记录通道身份、选择理由、派发声明 `channel_preference`（封闭二值 `auto` / `stdio-only`，缺省 `auto`，设定者为发起派发的父方；FR-003）、读数与理由、探测记录指针；同次编辑落 FR-034 的冲突处理段（父子通道身份不一致 → 具名冲突行，点名冲突字段与两侧记录路径，MUST NOT 静默择一）与 FR-035 的重试语义段（重试 MUST 以新 label 为新尝试，旧尝试的 attempt 记录与探测记录 MUST 保留，旧尝试的通道读数 MUST NOT 被当作当前结果）；并把本文件 § Role-edge downlink 载荷块中逐字列出的下行角色字段标识符改为按路径引用 owner 页 § The super↔sub Protocol（analyze `A-11`；该块的字段集与顺序归 owner 页所有）；既有派发注入（并发义务、报告义务、快速失败注入、重锚定锚点摘要）与反嵌套/许可链纪律 MUST 原样保留，协议通道 MUST NOT 成为绕过派发前自检的路径。

- [ ] T022 [P] [US3] [blockedBy: T020] 在 `skills/internal/create-team/scripts/dispatch.sh` 把通道附加字段写入既有 `<label>.attempt` 记录（FR-004、FR-014、FR-022）：`attempt_id` / `parent_identity` / `started_at` 三个必备字段的集合、顺序与取值零改动，既有记录格式零改动且仍可读（判据按 FR-004 的裁决：变更前产生的记录被 `scripts/python/role-edge-check.py` 解析出与变更前相同的字段集与值）；重试 MUST 以新 label 写新 attempt 记录，旧尝试记录 MUST 保留（FR-035）；不新建第二存储根或通道专用日志根。

- [ ] T023 [P] [US3] [blockedBy: T020] 在 `skills/external/sdd-loop-driver/scripts/stage-runner.sh` 把通道附加字段写入既有阶段 sidecar / attempt 记录（FR-004、FR-022）：完成哨兵字面量、「最后非空行」判定、watcher 判定与退出码、阶段 deadline、卡死处置 MUST 零改动（成员集归 `requirements.md`（只读）FR-015 所有，本行按指针引用）；重试 MUST 以新 label 写新 attempt / sidecar 记录，旧尝试记录 MUST 保留（FR-035）；不新建第二 runner、不替换或分叉既有 runner。

- [ ] T024 [P] [US3] [blockedBy: T020] 在 `skills/external/sdd-loop-driver/references/dispatch-recipes.md` 增加探测调用与通道记录的命令配方（按指针抵达 owner 页与探测契约，不复制标记集、形态表或读数域）。

- [ ] T025 [US3] [blockedBy: T021,T022,T023,T024] 镜像同步（pair skills/internal + pair skills/external）：`python3 scripts/python/sync-mirrors.py --write --only skills/internal --only skills/external`；随后 `--check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 `skills/internal/run-agent/SKILL.md`、`skills/internal/create-team/scripts/dispatch.sh`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md` 四对源/镜像 `diff -q` exit 0；读数落 `notes/two-hats-and-governance.md`。

### Verification for User Story 3

- [ ] T026 [US3] [blockedBy: T025] 运行 `tests/contract/test_channel_selection.py` 全绿，并把 C-038 夹具矩阵的逐格通道与 `channel_reason` 读数表、以及「通道为 stdio 且理由缺失」记录的计数读数（期望 0）落 `.specify/specs/122-super-sub-channel/verification.md`（SC-004）；载体形态不可采纳的读数落在 C-038 矩阵的「支持但载体形态不可采纳」维，按 `channel_preference` 分两格：`auto` 格按 C-080 降级（通道 = `stdio`、`capability_reason` 点名载体形态理由、落盘读数降级为 `unsupported`）；`stdio-only` 格按 FR-003 第 1 步（通道 = `stdio`、`channel_reason` = `declared-stdio-only`，载体形态读数只进入能力读数指针）；两格 MUST NOT 构成矩阵之外的第九格（FR-032 / C-080；逐格理由规则按 `requirements.md`（只读）SC-004 指针引用；夹具与逆样本由 T005 产出、读数由 T060 承载）。

- [ ] T061 [US3] [blockedBy: T019,T020,T021,T025] FR-034 的承载与验证（父方与子方通道身份记录不一致 MUST 产出具名冲突行；契约条款 `contracts/channel-selection.contract.md` C-081）：产出路径——`tests/contract/test_channel_selection.py::test_channel_identity_conflict_is_named` 的断言（由 T019 写作）与 T021 落地的派发面冲突处理段；验证方式——经唯一入口运行该测试全绿，且逆样本（造一对通道身份不一致的父子记录，在静默择一的实现下）转红，且冲突行点名冲突字段与两侧记录路径、不以任一侧读数改写另一侧记录；读数落 `.specify/specs/122-super-sub-channel/verification.md`（SC-002）。

- [ ] T062 [US3] [blockedBy: T019,T020,T021,T022,T023,T025] FR-035 的承载与验证（重试 MUST 以新 label 为新尝试，旧尝试证据保留、旧读数不作当前结果；契约条款 `contracts/channel-selection.contract.md` C-082）：产出路径——`tests/contract/test_channel_selection.py::test_retry_uses_new_label_and_keeps_old_evidence` 的断言（由 T019 写作）与 T021 / T022 / T023 落地的重试语义；验证方式——经唯一入口运行该测试全绿，且读数证明旧尝试的 attempt 记录与探测记录仍在位、旧尝试的通道读数未被当作当前结果；读数落 `.specify/specs/122-super-sub-channel/verification.md`（SC-002）。

**Checkpoint**: 协议优先与具名回退可判，零静默回退；本故事独立可验证。

---

## Phase 5: User Story 4 - 两条通道下同一套协议语义与载体证据 (Priority: P2)

**Goal**: 通道维度不触碰既有载体证据与结算语义；判定引擎零改动；通道附加字段被引擎忽略；同一夹具在 **stdio 通道**执行一次结算的读数与变更前逐值一致；既有记录与 legacy 记录不被改写。本线协议通道不实现，跨通道逐值比对属承载协议通道的后续特性。

**Independent Test**: 同一夹具在 **stdio 通道**跑一次结算，断言得到的结算值与所需正证据类型与变更前逐值一致；再断言判定引擎的动作集、退出码与违例种类集合零新增（`requirements.md` US4 Independent Test、SC-005、SC-008、SC-009）。本线 MUST NOT 以夹具替身冒充真实协议通道来满足跨通道比对。

### Tests for User Story 4 (MANDATORY) ⚠️

- [ ] T027 [P] [US4] 新建 `tests/contract/test_carrier_and_settlement.py`：钉本特性不引入新回传载体故 § Carrier Evidence 与 § Termination 零改动且判定引擎与其契约测试零改动（C-013）、条件修订义务保留而本特性不作该修订（C-014）、零第二机制和解声明在位（C-015）、中途失效不得把断连推断为取消且按既有结算契约从既有证据判定（C-040 / FR-033）、任一条通道上的完成判定依据与结算值域及每值正证据要求与变更前同一套（C-041）、无新载体（C-045）、载体证据封闭表行集/ID/证据列/形态 owner 列不变（C-046）、结算七值与每值正证据与结算时刻规则与反应与版本与 legacy 规则与结算违例三 kind 不变（C-047）、判定引擎动作集与退出码与违例种类集合零新增且其契约测试零改动（C-048）、同一 attempt 记录加/不加通道附加字段两次跑引擎的结算读数逐值一致且逆样本（把附加字段写进三个必备字段之一）转红（C-049）、全仓无第二份载体表或第二份结算副本（C-050）、上行回传要素与消息类封闭集的定义源唯一性——变更集内第二份定义性正文文件计数为 0（C-051；判据与 `requirements.md`（只读）SC-005 的度量一致；「未分类进度不得上行」「显式异常行不得被绕过」属协议侧**条件义务**，本线协议通道不实现故不执行，MUST NOT 以夹具替身验证）、同一夹具在 **stdio 通道**执行一次结算的结算值与所需正证据类型与变更前逐值一致且跨通道比对不执行（C-052）、既有记录与 legacy 记录不被改写且仍可读且无通道字段的 legacy 记录不得被据此推断通道（C-053）、既有 runner 与既有线继续可读可判（C-054）、迁移兼容（C-068：C-053 的既有记录/legacy 半边与 C-054 的既有 runner 半边 MUST 各有独立断言组——记录/legacy 半边的断言组写在 `tests/contract/test_carrier_and_settlement.py::test_legacy_records_untouched`（C-068 的计划测试函数）；runner 半边的独立断言组 MUST 写在同一模块的 runner 侧测试函数 `::test_existing_runners_still_judge`（C-054 的计划测试）内，两条条款各一组、任一条款被单独破坏时对应断言组转红，MUST NOT 以 C-053 的测试函数代替 runner 半边的证据（analyze `A-05` / `F-47`））；该文件的 `test_no_new_carrier_and_engine_untouched` 被 C-013 与 C-045、`test_legacy_records_untouched` 被 C-053 与 C-068 同时指定为唯一计划测试（analyze `A-03` / `A-06`），本行 MUST 为每条条款各写一组独立断言。当前树先红。

### Red-run for User Story 4

- [ ] T028 [US4] [blockedBy: T005,T027,T059] 运行 `tests/contract/test_carrier_and_settlement.py` 确认按预期红，把命令、真实红输出与退出码以 `## Red-run record — tests/contract/test_carrier_and_settlement.py` 块写入 `.specify/specs/122-super-sub-channel/verification.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 4

- [ ] T029 [P] [US4] [blockedBy: T028] 零改动比对读数落 `notes/zero-change-diff.md`：把 T001 落盘的 § Carrier Evidence 与 § Termination 段落字节读数、`scripts/python/role-edge-check.py`（只读）、`tests/contract/test_role_edge_engine.py`（只读）与 `scripts/python/execution-config.py`（只读）的 `sha256sum` 在变更集落位后逐项复算并 diff，断言全部为空（FR-005、FR-016、FR-020；成员级比较，MUST NOT 以 owner 页整文件 diff 代替）。

- [ ] T030 [P] [US4] [blockedBy: T028,T022,T023] 附加字段被引擎忽略读数落 `notes/additive-fields-engine.md`：同一 attempt 记录在加入通道附加字段前后各跑一次 `python3 scripts/python/role-edge-check.py`（只读）`--action settle`，断言结算值与所需正证据类型逐值一致；并跑逆样本（把附加字段写进 `attempt_id` / `parent_identity` / `started_at` 之一）确认断言转红。

- [ ] T031 [P] [US4] [blockedBy: T028] stdio 通道单侧结算读数落 `notes/two-channel-settlement.md`：同一夹具在 **stdio 通道**执行一次结算，断言结算值与所需正证据类型与变更前逐值一致、上行回传要素与消息类封闭集的第二份定义性正文文件计数为 0（定义源唯一性，判据按 SC-005 的度量口径）；「未分类进度不得上行」「显式异常行不得被绕过」属协议侧条件义务、本线不执行；**跨通道逐值比对在本线不执行**（本线协议通道不实现），MUST NOT 以夹具替身冒充真实协议通道来满足它，并 MUST 在该文件内把「未执行 + 理由（属承载协议通道的后续特性）」如实记录。

- [ ] T032 [P] [US4] [blockedBy: T028] 迁移与兼容读数落 `notes/legacy-and-runner.md`：变更集内标记为 modify 的既有记录文件与 legacy 记录文件在 `BASELINE..HEAD` 区间的 `git diff` 为空（`BASELINE` 取法按 `requirements.md`（只读）§ Success Criteria 的度量口径，MUST NOT 用裸 `git diff`）且仍可读、无通道字段的 legacy 记录不被据此推断通道；既有 runner（`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/external/sdd-loop-driver/scripts/run-stage.sh`、`skills/internal/create-team/scripts/dispatch.sh`）与既有线的一次完成判定读数在变更前后一致。

### Verification for User Story 4

- [ ] T033 [US4] [blockedBy: T029,T030,T031,T032] 运行 `tests/contract/test_carrier_and_settlement.py` 全绿，并把判定引擎 `python3 scripts/python/role-edge-check.py --help` 的动作集、退出码与违例种类读数（零新增）与 **stdio 通道单侧**结算读数落 `.specify/specs/122-super-sub-channel/verification.md`（SC-005、SC-008、SC-009）；SC-008 的前件（本线引入新回传载体）不成立，按 `not-applicable` 记录并给出按 repo scan 的载体表 / 结算副本计数读数（期望 0）。

- [ ] T063 [US4] [blockedBy: T027,T028,T029,T033] FR-033 的承载与验证（协议通道运行中途失效 MUST NOT 被推断为取消，完成判定与结算 MUST 按既有结算契约从既有证据判定；契约条款 `contracts/channel-selection.contract.md` C-040）：产出路径——`tests/contract/test_carrier_and_settlement.py::test_disconnect_is_not_cancellation` 的断言（由 T027 写作）与 T029 落盘的引擎零改动读数；验证方式——经唯一入口运行该测试全绿，且读数证明断连不被推断为取消、通道维度未引入第二套判定（引擎动作集 / 退出码 / 违例种类零新增）；读数落 `.specify/specs/122-super-sub-channel/verification.md`（SC-005）。

**Checkpoint**: 换通道不换语义；载体证据、结算与判定引擎零改动可判；跨通道比对在本线不执行并已如实记录。

---

## Phase 6: User Story 5 - 既有纪律零改动，迁移与兼容可判 (Priority: P2)

**Goal**: 零新增机制、脚本接口契约、目录治理、命名有据、两顶帽子、镜像一致、不新增 instructions 常驻节、既有判定纪律零改动、确认门扫描零新增命中、并发写者不同路径、迁移兼容与不承诺全宿主适配，全部可判。

**Independent Test**: 对哨兵字面量、watcher 判定表与退出码集合、阶段 deadline、确认门做变更前后读数比对，断言 diff 为空；对既有记录文件做 `git diff`，断言为空（`requirements.md` US5 Independent Test、SC-006、SC-007、SC-010、SC-011、SC-013）。

### Tests for User Story 5 (MANDATORY) ⚠️

- [ ] T034 [P] [US5] 新建 `tests/contract/test_channel_engineering.py`：钉变更集结构审计按 `requirements.md`（只读）FR-021 的「零新增机制」封闭成员集逐成员计数全为 0 且种植逆样本（带监听循环的脚本）转红（C-055；成员集归 FR-021 所有，本行按指针引用，MUST NOT 另立成员集、MUST NOT 内联其成员计数）、交付形态落在提示词/脚本/配方/文档之内（C-056）、探测记录一文一件且派生索引即读即建（C-057）、逐脚本接口三项读数（C-058）、无新运行时目录与无新顶层目录（C-059）、命名有据且协议名按官方写法 A2A / ACP 且通道成员标识与读数三值与理由集不得另起别名（C-060）、两顶帽子——改动落框架源而非只改运行时副本（C-061）、镜像一致性判据为「本次触及的镜像对无新增漂移」（C-062）、instructions 指针节与其模板零改动（C-063）、按 `requirements.md`（只读）FR-015 的「既有判定纪律」封闭成员集逐成员零改动（C-064；成员集归 FR-015 所有，本行按指针引用，MUST NOT 另立成员集、MUST NOT 内联其成员计数；比较单位是成员级规范化正文，MUST NOT 以整文件 diff 代替）、不改阶段链且不新建第二 runner（C-065）、测试优先且唯一入口为 `scripts/bash/run-tests.sh`（C-066）、不承诺为所有宿主 agent CLI 适配协议通道（C-067）、模拟两个写者断言落在不同路径（C-069）、确认门扫描在五个被触及声明文件上的命中数不高于基线（C-070）。当前树先红。

- [ ] T035 [P] [US5] 新建 `tests/integration/test_channel_fresh_init.py`：断言一个新建项目经 `specify init` 后获得通道节与指针行，且运行时副本与框架源在通道节上逐字节相同。当前树先红。

- [ ] T036 [P] [US5] 新建 `tests/contract/test_research_artifact.py`：钉 `research.md`（只读）的七条调研问题逐条对应（C-071）、每条外部事实带 URL/发布或更新日期/访问日期三元组且无法取得日期时显式写「来源未标注日期」（C-072）、A2A 与 ACP 各自的传输层/消息模型/能力发现 agent card/任务生命周期/流式与取消/鉴权/与 MCP 的关系/成熟度与治理状态八个维度（C-073）、可表示性与缺口小节在场且按路径引用既有表而不复制（C-074）、每个缺口给出扩展/映射为既有消息类/判为不可表示而不采用之一的处置读法且不可表示者说明落在哪一条约束（C-075）、来源冲突如实记录两侧原文与各自 URL（C-076）、`qodercli` 的协议面事实读数与可复算的探测方法（C-077）、其它宿主 CLI 只做事实记录且逆样本「将为 X 适配协议通道」句式转红（C-078）、形态边界说明与不满足者按具名回退处理（C-079）。当前树先红。

### Red-run for User Story 5

- [ ] T037 [US5] [blockedBy: T034,T035,T036,T059] 运行 `tests/contract/test_channel_engineering.py`、`tests/integration/test_channel_fresh_init.py`、`tests/contract/test_research_artifact.py` 确认按预期红，把命令、真实红输出与退出码以三个 `## Red-run record — <测试文件>` 块写入 `.specify/specs/122-super-sub-channel/verification.md`；该记录 MUST 逐字引用 GATE-5 的门行。

### Implementation for User Story 5

- [ ] T038 [P] [US5] [blockedBy: T037,T010,T017,T025,T033] 变更集结构审计读数落 `notes/zero-new-machinery-audit.md`（FR-021、FR-028）：对变更集文件清单按 `requirements.md`（只读）FR-021 的「零新增机制」封闭成员集逐成员计数（成员集归 FR-021 所有，本行按指针引用，MUST NOT 另立成员集、MUST NOT 内联其成员计数；计数单位为文件），断言全部为 0；并跑种植逆样本（一个带监听循环的脚本）确认断言转红；并产出 C-055 ③ 的逐成员对照表——把 FR-021 的每个成员映射到 owner 页 § Zero Second Mechanism 词表中语义最近的条目（或「无对应」），映射表落同一笔记文件；若同一次变更被两词表给出相反判定，核对 owner 页通道节的具名差异记录在位（analyze `r3-wp03-F004`）。本行审计覆盖截至本阶段的变更集；全量变更集落位后的复算在 T057 收口。

- [ ] T039 [P] [US5] [blockedBy: T037] 逐脚本接口三项读数落 `notes/script-interface-readings.md`（FR-023）：对本变更集内新增或修改的每个功能性脚本（含 `scripts/python/channel-probe.py` 与两个既有 shell runner）逐项记录 `--help` 退出码 0 且无写入、`--version` 退出码 0 且无写入、未声明选项以非零退出被拒（SC-011）。

- [ ] T040 [P] [US5] [blockedBy: T037] 确认门扫描零新增命中读数落 `notes/confirmation-gate-scan.md`（FR-026、FR-028）：`python3 .specify/scripts/python/scan-confirmation-gates.py --root . --json` 对五个被触及声明文件的逐文件命中数相对 T001 落盘基线逐项不增；同时把 `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` 的阻断门读数与 `tests/contract/test_clause_coverage.py` 中 `GATE_TOTAL` 的既有漂移作为**既有事实**记录在案——本特性的判据是「命中数不增」，MUST NOT 写成「总数等于某值」（后者在本 commit 不可通过）。

- [ ] T041 [P] [US5] [blockedBy: T037] 既有判定纪律零改动读数落 `notes/judgement-discipline-diff.md`（FR-015、FR-028）：按 `requirements.md`（只读）FR-015 的「既有判定纪律」封闭成员集逐成员做 `BASELINE` 与 `HEAD` 之间的规范化正文读数比对（成员级比较，MUST NOT 以整文件 diff 代替；成员集归 FR-015 所有，本行按指针引用、MUST NOT 内联其成员计数），断言差异为空（SC-006）；`BASELINE` 取法按 `requirements.md`（只读）§ Success Criteria 的度量口径。

- [ ] T042 [P] [US5] [blockedBy: T037] 两顶帽子、目录治理与命名读数落 `notes/two-hats-and-governance.md`（FR-024、FR-025、FR-026）：变更集内每个 `.specify/` 运行时副本文件的改动逐个归入且仅归入 ①（同一变更集内存在对应框架源文件的改动）或 ②（该副本文件在 `HEAD` 上与对应框架源文件逐字节一致，即由既有同步命令从已提交的框架源生成），无第三类（SC-010）；无新运行时目录与新顶层目录；协议名按官方写法 A2A / ACP，通道成员标识、读数三值与理由集未另起别名。

- [ ] T043 [P] [US5] [blockedBy: T037] 并发写者验证读数落 `notes/two-writers-distinct-paths.md`（FR-022）：模拟两个写者各自对不同 label 探测一次，断言两者写出的路径集合不相交；派生索引即读即建，MUST NOT 引入两个并发写者会写同一路径的共享可变状态。

- [ ] T044 [P] [US5] [blockedBy: T037] 不新增 instructions 常驻节读数落 `notes/instructions-untouched.md`（FR-026、FR-028）：`templates/instructions-template.md` 与 `.specify/instructions.md` 在 `BASELINE..HEAD` 区间的 `git diff` 为空（`BASELINE` 取法按 `requirements.md`（只读）§ Success Criteria 的度量口径，MUST NOT 用裸 `git diff`）；`tests/contract/test_instructions_budget_superagent_section.py` 的既有断言全部继续通过。

- [ ] T045 [P] [US5] [blockedBy: T037] 不承诺全宿主适配读数落 `notes/no-adaptation-promise.md`（FR-029）：`research.md`（只读）中不存在「将为 X 适配协议通道」这类承诺句式；未适配的宿主 CLI 保持 stdio 通道，其能力事实只做记录。

### Verification for User Story 5

- [ ] T046 [US5] [blockedBy: T038,T039,T040,T041,T042,T043,T044,T045] 运行 `tests/contract/test_channel_engineering.py`、`tests/integration/test_channel_fresh_init.py`、`tests/contract/test_research_artifact.py` 全绿，并把结构审计计数、镜像一致性读数、逐脚本接口读数与调研问题逐条对照落 `.specify/specs/122-super-sub-channel/verification.md`（SC-007、SC-010、SC-011、SC-013）。

**Checkpoint**: 既有纪律零改动可判；两顶帽子、目录治理、命名与迁移兼容均有实测读数。

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: 文档与特性登记收口、全量镜像收口、唯一入口全量测试读数、交付面核验、`verification.md` 成文，以及六条契约绿点收口行。

- [ ] T047 [P] [blockedBy: T008] 在 `docs/reference/agents/design.md` 追加通道维度的用户面说明段：按指针指向 `shared/definitions/superagent-definitions.md` 的通道节，说明「这次走哪条通道、为什么、证据在哪」；MUST NOT 新建 docs 页面、MUST NOT 新增导航项、MUST NOT 在此复制通道分类成员集或读数域；`docs/` 不随框架分发，本行不产生镜像对。

- [ ] T048 [blockedBy: T046,T047] 全量镜像收口：`python3 scripts/python/sync-mirrors.py --write --only shared --only scripts --only skills/internal --only skills/external`；随后 `python3 scripts/python/sync-mirrors.py --check` 相对 `notes/baseline-mirror-check.txt` 零 NEW drift，且 plan.md § Mirror Obligations 表所列每一对源/镜像逐一 `diff -q` exit 0（`docs/`、`tests/`、`test-evidence/` 无镜像义务）；读数落 `notes/two-hats-and-governance.md`；本行是 GATE-2 与 DoD-6 的全量收口（承载 FR-026）。

- [ ] T049 [P] [blockedBy: T046] 特性登记复核（按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules）：`.specify/features/122-super-sub-channel.md` 的 Overview / Key Changes / Implementation Notes / Related Files 与 plan+tasks 事实同步，`.specify/features.md` 索引行状态与 Last Updated 同步；状态保持 `Planned`——`Implemented` 迁移归 `/speckit.implement`，本阶段 MUST NOT 提前翻转。

- [ ] T050 [blockedBy: T046,T047] 真实运行 `quickstart.md` 的四个场景（含 teardown），把命令与真实输出落 `notes/quickstart-run.md`；本阶段为文档型阶段，`quickstart.md` 中标注「实现后形态」的条目在本行之后才具备可执行形态，未具备的条目 MUST 如实记录为未执行并给出原因，MUST NOT 伪造读数。

- [ ] T051 [blockedBy: T048,T059] 全量测试唯一入口读数：经 `scripts/bash/run-tests.sh --names-out <输出路径>` 采集当前失败名单，与 T001 冻结的失败名单做 `comm -13` 名字级比较，断言零新增失败；红/绿读数与运行命令记录落 `.specify/specs/122-super-sub-channel/verification.md`（SC-012）。MUST NOT 以缩小选择、跳过、宣布 flaky 或重试至绿换取更快；环境判据一律指向本文件 § Environment Prerequisites，不在此复述。

- [ ] T052 [blockedBy: T046,T048,T051] 交付面在位核验与 `verification.md` 成文：对 plan.md § Expected Artifact Set 的每一成员逐一 `test -e`，缺一即失败；写出 SC-001…SC-013 逐条 status 与证据指针、DoD 状态、`deferred_tasks=`，并确认 T007 / T013 / T020 / T028 / T037 已写入的 red-run record 块（每个红先行测试文件一个块，五字段齐备，schema 按 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 指针）**原样保留、MUST NOT 被本行覆写或改写**；本行是 `.specify/specs/122-super-sub-channel/verification.md` 这一制品集成员的产出任务；并确认 `requirements.md` 的 FR/SC 语义未被本特性改写。

- [ ] T053 [blockedBy: T046,T051] 契约绿点收口 · channel-owner：运行 `tests/contract/test_communication_channel.py`（只读）、`tests/contract/test_channel_probe.py`（只读）、`tests/contract/test_channel_selection.py`（只读）、`tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-001…C-019 与 C-080 的断言全绿（`test_channel_probe.py::test_supported_requires_admissible_carrier` 承载 C-080），并逐条核对守卫义务——定义性正文计数为 1（扫描范围按 C-001 声明，`.specify/specs/**` 显式排除）、C-038 矩阵逆样本转红（含「`auto` + 支持但载体形态不可采纳」格的期望通道改为 `protocol` 时转红）、C-006 守卫的矩阵外形态逆样本转红（「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」的落盘记录 → 红；矩阵内 `declared-stdio-only` 的合法「`stdio` + `supported`」记录不判红——analyze `r3-wp03-F001`）、C-080 的载体形态不可采纳逆样本读数为 `unsupported` + 具名载体形态理由、§ Carrier Evidence 与 § Termination 段落字节 diff 为空、owner 页既有守卫不破且框架源与运行时镜像逐字节相同；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-001…C-019 与 C-080。 [green: contracts/channel-owner.contract.md#C-001] [green: contracts/channel-owner.contract.md#C-002] [green: contracts/channel-owner.contract.md#C-003] [green: contracts/channel-owner.contract.md#C-004] [green: contracts/channel-owner.contract.md#C-005] [green: contracts/channel-owner.contract.md#C-006] [green: contracts/channel-owner.contract.md#C-007] [green: contracts/channel-owner.contract.md#C-008] [green: contracts/channel-owner.contract.md#C-009] [green: contracts/channel-owner.contract.md#C-010] [green: contracts/channel-owner.contract.md#C-011] [green: contracts/channel-owner.contract.md#C-012] [green: contracts/channel-owner.contract.md#C-013] [green: contracts/channel-owner.contract.md#C-014] [green: contracts/channel-owner.contract.md#C-015] [green: contracts/channel-owner.contract.md#C-016] [green: contracts/channel-owner.contract.md#C-017] [green: contracts/channel-owner.contract.md#C-018] [green: contracts/channel-owner.contract.md#C-019] [green: contracts/channel-owner.contract.md#C-080]

- [ ] T054 [blockedBy: T046,T051] 契约绿点收口 · capability-probe：运行 `tests/contract/test_channel_probe.py`（只读）与 `tests/contract/test_channel_selection.py`（只读）中承载 C-020…C-034 的断言全绿，并逐条核对守卫义务——三次探测逐字节相同、探测前后工作树读数不变、单条标记逆样本读为 `no-protocol-surface-declared`、副作用逆样本以 `undetermined`/`surface-unreadable` 收场、`scripts/python/execution-config.py` 字节 diff 为空、五族表段落与既有逐族字面量断言零改动；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-020…C-034。 [green: contracts/capability-probe.contract.md#C-020] [green: contracts/capability-probe.contract.md#C-021] [green: contracts/capability-probe.contract.md#C-022] [green: contracts/capability-probe.contract.md#C-023] [green: contracts/capability-probe.contract.md#C-024] [green: contracts/capability-probe.contract.md#C-025] [green: contracts/capability-probe.contract.md#C-026] [green: contracts/capability-probe.contract.md#C-027] [green: contracts/capability-probe.contract.md#C-028] [green: contracts/capability-probe.contract.md#C-029] [green: contracts/capability-probe.contract.md#C-030] [green: contracts/capability-probe.contract.md#C-031] [green: contracts/capability-probe.contract.md#C-032] [green: contracts/capability-probe.contract.md#C-033] [green: contracts/capability-probe.contract.md#C-034]

- [ ] T055 [blockedBy: T046,T051] 契约绿点收口 · channel-selection：运行 `tests/contract/test_channel_selection.py`（只读）与 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-035…C-044 与 C-081…C-082 的断言全绿（`test_channel_selection.py::test_channel_identity_conflict_is_named` 承载 C-081、`::test_retry_uses_new_label_and_keeps_old_evidence` 承载 C-082），并逐条核对守卫义务——C-038 的完整夹具矩阵逐格通道与 `channel_reason` 一致（「支持但载体形态不可采纳」维两格的逐格理由取值按 `requirements.md`（只读）SC-004 核对）、逆样本（把 `auto` + `undetermined` 格与「`auto` + 支持但载体形态不可采纳」格的期望通道分别改成 `protocol`）转红、「stdio 且理由缺失」计数为 0、同一夹具在 stdio 通道的结算读数与变更前逐值一致、两条通道下派发载荷的既有注入字面量同样在场、通道身份冲突产出具名冲突行且逆样本（静默择一）转红、重试以新 label 为新尝试且旧尝试证据保留；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-035…C-044 与 C-081…C-082。 [green: contracts/channel-selection.contract.md#C-035] [green: contracts/channel-selection.contract.md#C-036] [green: contracts/channel-selection.contract.md#C-037] [green: contracts/channel-selection.contract.md#C-038] [green: contracts/channel-selection.contract.md#C-039] [green: contracts/channel-selection.contract.md#C-040] [green: contracts/channel-selection.contract.md#C-041] [green: contracts/channel-selection.contract.md#C-042] [green: contracts/channel-selection.contract.md#C-043] [green: contracts/channel-selection.contract.md#C-044] [green: contracts/channel-selection.contract.md#C-081] [green: contracts/channel-selection.contract.md#C-082]

- [ ] T056 [blockedBy: T046,T051] 契约绿点收口 · carrier-and-settlement：运行 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-045…C-054 的断言全绿，并逐条核对守卫义务——三个零改动对象的字节 diff 为空且基线在实现前采集、附加字段加/不加的引擎结算读数逐值一致且逆样本转红、载体表与结算值表的定义性正文除 owner 页外计数为 0、既有记录文件 `git diff` 为空、既有 runner 一次完成判定读数变更前后一致；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-045…C-054。 [green: contracts/carrier-and-settlement.contract.md#C-045] [green: contracts/carrier-and-settlement.contract.md#C-046] [green: contracts/carrier-and-settlement.contract.md#C-047] [green: contracts/carrier-and-settlement.contract.md#C-048] [green: contracts/carrier-and-settlement.contract.md#C-049] [green: contracts/carrier-and-settlement.contract.md#C-050] [green: contracts/carrier-and-settlement.contract.md#C-051] [green: contracts/carrier-and-settlement.contract.md#C-052] [green: contracts/carrier-and-settlement.contract.md#C-053] [green: contracts/carrier-and-settlement.contract.md#C-054]

- [ ] T057 [blockedBy: T046,T048,T051] 契约绿点收口 · engineering-discipline：运行 `tests/contract/test_channel_engineering.py`（只读）与 `tests/contract/test_carrier_and_settlement.py`（只读）中承载 C-055…C-070 的断言全绿，并在**全量变更集**落位后复算结构审计按 `requirements.md`（只读）FR-021 的「零新增机制」封闭成员集逐成员计数全为 0 与种植逆样本转红（成员集归 FR-021 所有，本行按指针引用、MUST NOT 内联其成员计数）、复算 C-055 ③ 的逐成员对照表（映射到 owner 页词表或「无对应」）与两词表相反判定时的 owner 页具名差异记录（analyze `r3-wp03-F004`）、逐脚本接口三项读数、镜像一致性读数（判据为无新增漂移）、instructions 预算契约测试继续通过、红/绿读数经 `scripts/bash/run-tests.sh` 采集并落 `test-evidence/`、五个被触及声明文件的确认门扫描命中数不增；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-055…C-070。 [green: contracts/engineering-discipline.contract.md#C-055] [green: contracts/engineering-discipline.contract.md#C-056] [green: contracts/engineering-discipline.contract.md#C-057] [green: contracts/engineering-discipline.contract.md#C-058] [green: contracts/engineering-discipline.contract.md#C-059] [green: contracts/engineering-discipline.contract.md#C-060] [green: contracts/engineering-discipline.contract.md#C-061] [green: contracts/engineering-discipline.contract.md#C-062] [green: contracts/engineering-discipline.contract.md#C-063] [green: contracts/engineering-discipline.contract.md#C-064] [green: contracts/engineering-discipline.contract.md#C-065] [green: contracts/engineering-discipline.contract.md#C-066] [green: contracts/engineering-discipline.contract.md#C-067] [green: contracts/engineering-discipline.contract.md#C-068] [green: contracts/engineering-discipline.contract.md#C-069] [green: contracts/engineering-discipline.contract.md#C-070]

- [ ] T058 [blockedBy: T046,T051] 契约绿点收口 · research：运行 `tests/contract/test_research_artifact.py`（只读）中承载 C-071…C-079 的断言全绿，并逐条核对守卫义务——三元组齐备性为结构检查且不判断事实真伪、`research.md` 不出现下行七字段/上行五要素/四类消息/结算七值或载体证据表的定义性正文、探测方法与 `contracts/capability-probe.contract.md` 的阶梯一致（不一致时以 owner 页与探测契约为准）、承诺句式逆样本转红；读数落 `.specify/specs/122-super-sub-channel/verification.md`；认领 C-071…C-079。 [green: contracts/research.contract.md#C-071] [green: contracts/research.contract.md#C-072] [green: contracts/research.contract.md#C-073] [green: contracts/research.contract.md#C-074] [green: contracts/research.contract.md#C-075] [green: contracts/research.contract.md#C-076] [green: contracts/research.contract.md#C-077] [green: contracts/research.contract.md#C-078] [green: contracts/research.contract.md#C-079]

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: T059（pytest 解释器解析）无依赖、可立即开始，且 MUST 先于 T001（其 (g) 失败名单冻结与 GATE-1 依赖该入口）；T001 必须先于 T002（`notes/` 目录与改前基线）；T003 与 T005 的写目标不在 `notes/` 内，故无 T001 依赖。
- **User Story 1 (Phase 2)**: 依赖 Setup 完成；交付通道节——US2…US5 的实现按指针消费该节。
- **User Story 2 (Phase 3)**: 依赖 US1 的通道节（两张封闭表）；phase 顺序已保证，另在实现行显式 `blockedBy`。
- **User Story 3 (Phase 4)**: 依赖 US1 的通道节（选择规则封闭表）与 US2 的探测宿主面。
- **User Story 4 (Phase 5)**: 依赖 US3 的附加字段写入（`blockedBy: T022,T023`）与 Setup 的改前基线；本线协议通道不实现，跨通道逐值比对不执行。
- **User Story 5 (Phase 6)**: 依赖 US1…US4 的实现落位（读数审计以变更集为对象）；该依赖由 T038 的 `blockedBy` 边显式承载（T010 / T017 / T025 / T033 分别为 US1 / US2 / US3 的实现收口行与 US4 的验证收口行；其祖先集经机械闭包复算覆盖全部变更集成员行——Setup 的夹具产出 T005、US1 的测试作者行 T006、变更集实现行 T008 / T009 / T014 / T015 / T016 / T021 / T022 / T023 / T024 与测试作者行 T012 / T019 / T027 / T034 / T035 / T036；T060 / T061 / T062 / T063 为验证行，只写 `verification.md` 读数、不产出变更集成员，与 T047（Polish）同样不计入该集合——analyze `r3-wp03-F005`），并经 T046 传递至 T053…T058 绿点收口行。
- **Polish (Phase 7)**: 依赖全部用户故事完成；契约绿点收口行依赖全量镜像收口与唯一入口全量测试读数；T047 显式 `blockedBy: T008`（其内容按指针指向通道节）。

### User Story Dependencies

- **User Story 1 (P1)**: Setup 之后可开始；不依赖其它故事。
- **User Story 2 (P1)**: 依赖 US1 的通道节；不依赖 US3…US5。
- **User Story 3 (P1)**: 依赖 US1 的通道节与 US2 的探测宿主面；不依赖 US4/US5。
- **User Story 4 (P2)**: 依赖 US3 的附加字段写入；不依赖 US5。
- **User Story 5 (P2)**: 依赖 US1…US4 的变更集。

### Within Each User Story

- 测试 MUST 先写并在当前树为红；红输出 MUST 以 `## Red-run record — <测试文件>` 块写入 `.specify/specs/122-super-sub-channel/verification.md`（该文件是 red-run record 的唯一承载文件）
- 红跑之后才写实现
- 实现之后做镜像同步（两顶帽子）
- 镜像同步之后才做该故事的验证读数
- 故事在自身 Checkpoint 处可独立验证

### Parallel Opportunities

- Setup 的 T002、T003、T005 可并行（不同写目标）；T059 与 T001 是本阶段的前置链，不标 `[P]`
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

- 标记 `[P]`：tasks = different files, no dependencies
- 标记 `[Story]`：label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group — 本文件内所有「零改动 / diff 为空」判据一律以 `requirements.md` § Success Criteria 度量口径的 `BASELINE..HEAD` 区间为比较对象，故提交节奏不影响这些判据（MUST NOT 用裸 `git diff`）
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- **Deferral discipline**: prefer `[~]` over leaving a task `[ ]` "for now" — `[~]` is a deliberate handoff with a recorded reason, while `[ ]` blocks completion and signals unfinished work.
- **共享计划测试函数的独立可验证性**（analyze `A-03` / `A-05` / `A-06`）：`test_communication_channel.py::test_additive_fields_only`（C-011 + C-044）、`test_channel_selection.py::test_selection_matrix_exhaustive`（C-006 + C-038）、`test_channel_probe.py::test_probe_host_surface`（C-016 + C-031）、`test_carrier_and_settlement.py::test_no_new_carrier_and_engine_untouched`（C-013 + C-045）与 `::test_legacy_records_untouched`（C-053 + C-068）各被两条分属不同契约的条款同时指定为唯一计划测试；测试作者行 MUST 为每条条款写一组独立断言（任一条款被单独破坏时该测试转红），契约绿点收口行 MUST 分别核对两条条款的断言组，MUST NOT 以「同一函数绿」代替两条条款各自的证据。条款→计划测试函数的分配本身归契约侧（`contracts/` 的可追溯性表），本阶段不改该分配。另有 `test_carrier_and_settlement.py::test_existing_runners_still_judge`（C-054 的计划测试）为 C-068 的 runner 半边承载独立断言组——C-068 的计划测试函数仍是 `::test_legacy_records_untouched`；同一「每条条款一组独立断言」纪律适用（analyze `F-47`）。
- **绿点收口理由**：82 条条款（C-001…C-082）跨六个测试文件，任何按故事分散的 `[green:]` 认领都会在同一契约内产生条款序倒退（`green-cross-phase`）；故绿点统一落在 Phase 7 的六条契约收口行，每契约一行、条款序单调、每条款恰一次。各故事的验证行只跑测试并留证，不带 `[green:]`。

## 任务修复裁定记录

*本节记录本次上游修复（run `r20261209T035636Z-122a`，tasks 阶段写域：`tasks.md`）对 `test-evidence/analyze/merged-report.md` 归属 tasks / contracts 的条目的逐条处置。ID 采用报告 §16 的新 ID；**与本线契约条款命名空间冲突的两位数字 analyze ID 一律只记其原 ID（`wp0N-FNNN`）**，与 `requirements.md` § Clarifications / `plan.md` § 重审裁定记录 的同一约定一致——`pre-analyze-check.py` 的 `dangling-id` 检查按三数字条款形态解析条款引用，两位数字的 analyze ID 会被误读为未定义条款，故本节不出现该形态。*

### 1. 误判判定

**本次逐条核对后没有判定任何 analyze 条目为误判。** 每条要么在本文件就地修复，要么落在 `contracts/` / 框架源等本阶段写域之外并在下表具名登记理由。

### 2. §3 wp03 的 CRITICAL / HIGH（5 条，全部就地修复）

| ID | 原 ID | 处置 |
|----|-------|------|
| `F-22` | `wp03-F001` | **已修**：T012 的「封闭阶梯五阶」与 T014 的「实现 C-024 的封闭五阶梯」改为「四阶（①…④）+ 第 ④ 阶的三个具名子分支、合计六个具名结果」，并声明阶数与子分支计数归 C-024 所有、本行按指针引用；T014 的六条 `读数/理由` 内联枚举同时删除（`A-07`） |
| `F-23` | `wp03-F002` | **已修**：GATE-7 拆成两类比较单位——文件级对象用 `git diff BASELINE..HEAD -- <五个文件>`，owner 页 § Carrier Evidence 与 § Termination 用 T001 落盘的段落字节读数逐项比对（成员级），与 DoD-8 同单位 |
| `B-16` | `wp03-F003` | **已修**：T006 与 T011 的扫描范围改为按 `contracts/channel-owner.contract.md` C-001 的声明（框架源树 + `.specify/` 镜像子树，`.specify/specs/**` 显式排除），逆样本按同一范围执行；契约侧已由 plan 重审修复 |
| `F-24` | `wp03-F004` | **已修（tasks 侧）**：T014 的第 ④ 阶指针改为 `contracts/channel-owner.contract.md` C-009 **表二**（载体形态判定表），不再指向 C-010；契约侧错指已由 plan 重审修复 |
| `A-02` | `wp03-F005` | **已修（tasks 侧）**：T034 / T038 / T057 不再复述 7 成员集，改为按指针引用 `requirements.md`（只读）FR-021 的「零新增机制」封闭成员集（8 项）；契约侧（C-055 / C-015 / C-044 收敛到单一 owner）已由 plan 重审修复 |

### 3. §3 wp03 的 MEDIUM / LOW（16 条）

| ID | 原 ID | 处置 |
|----|-------|------|
| `A-03` | `wp03-F006` | **tasks 侧收敛**：五对共享计划测试函数在 T006 / T012 / T019 / T027 逐行要求「每条条款各写一组独立断言」，并在 `## Notes` 记录该纪律与绿点收口行的核对义务；条款→测试函数的分配本身归契约侧，本阶段不改 |
| `F-25` / `E-16` | `wp03-F007` / `wp03-F008` | **契约写域，不改**：六份契约的 `**FR 覆盖**` 头行与条款体实引集合的一致性已在 plan 重审（`e14962e04`）修复；`tasks.md` 不携带该头行的第二份副本，故无 tasks 侧动作 |
| `F-26` | `wp03-F009` | **已修**：T002 增 `[blockedBy: T001]`（其产出落在 T001 创建的 `notes/` 内），T003 / T005 的写目标不在 `notes/` 内故保持无依赖；`### Phase Dependencies` 的 Setup 行同步改写 |
| `A-04` | `wp03-F010` | **已修**：删除 T004（`notes/red-first-evidence.md` 骨架），红跑行 T007 / T013 / T020 / T028 / T037 改为把 `## Red-run record — <测试文件>` 块直接写入 `.specify/specs/122-super-sub-channel/verification.md`，该文件成为 red-run record 的唯一承载文件；T052 改为「原样保留、MUST NOT 覆写」 |
| `wp03-F011` | `wp03-F011` | **已修**：DoD-8 / GATE-7 / T032 / T041 / T044 的裸 `git diff` 全部改为 `BASELINE..HEAD` 区间（取法按 `requirements.md`（只读）§ Success Criteria 的度量口径），并在 `## Notes` 记录提交节奏不影响这些判据 |
| `E-17` | `wp03-F012` | **已修**：新增 T059 认领 pytest 解释器解析（产出 `test-evidence/interpreter-resolution.txt`），T001 与全部红跑行、T051 增 `[blockedBy: T059]`，`§ Environment Prerequisites` 的 `affected` 同步 |
| `A-05` | `wp03-F013` | **tasks 侧收敛**：T027 要求 C-068 的既有记录/legacy 半边与既有 runner 半边各有独立断言组；条款重述本身归契约侧，不改 |
| `A-06` | `wp03-F014` | **tasks 侧收敛**：C-013 与 C-045…C-048 共用 `test_no_new_carrier_and_engine_untouched`，按 `A-03` 的独立断言纪律处理；契约侧重述不改 |
| `A-07` | `wp03-F015` | **已修**：T014 的六条 `读数/理由` 内联枚举删除，改为按指针取自 C-024 与 C-009 的两张表 |
| `A-08` | `wp03-F016` | **已修（tasks 侧）**：T015 不再复述五族表「零改动」成员集，改为按指针引用 `contracts/capability-probe.contract.md` C-031（该条是成员集的唯一 owner）；C-016 与 C-031 共用测试函数按 `A-03` 处理 |
| `F-27` | `wp03-F017` | **已修**：`## Notes` 中两行不再以 `- [` 开头（改为 `- 标记 `[P]`：` / `- 标记 `[Story]`：`），全文件以 `- [` 开头的行只剩任务行 |
| `B-17` | `wp03-F018` | **已修**：T019 与 T026 的 C-038 断言具名为 `channel_reason`；契约侧已由 plan 重审具名 |
| `F-28` | `wp03-F019` | **已修**：GATE-4 / GATE-5 / DoD-2 / DoD-7 / T018 / T026 / T033 / T046 / T051 / T052 与 § Task State Sigil、§ Path Conventions 统一使用规范路径 `.specify/specs/122-super-sub-channel/verification.md` |
| `wp03-F020` | `wp03-F020` | **已修**：GATE-10 的对象范围与 T018 一致（真实 CLI `qodercli` 与夹具各连续探测 ≥3 次），并补 SC-003 的比较对象（探测脚本 stdout 与退出码）、delta 判据与「三次运行均未触发 `surface-timeout`」的证据义务 |
| `F-29` | `wp03-F021` | **已修**：T047 增 `[blockedBy: T008]`（其内容按指针指向 T008 产出的通道节） |

### 4. 新基线与 plan 重审落在 tasks 写域的条目

| 来源 | 处置 |
|------|------|
| FR-032…FR-035 的任务承载 | 新增 T060（FR-032 / C-080）、T061（FR-034 / C-081）、T062（FR-035 / C-082）、T063（FR-033 / C-040），各行写明产出路径与验证方式；T008 / T014 / T019 / T021 / T022 / T023 / T027 同步补对应义务 |
| 契约条款 79 → 82 | C-080 归 `contracts/channel-owner.contract.md`（T053 认领）、C-081 / C-082 归 `contracts/channel-selection.contract.md`（T055 认领）；DoD-3、§ Organization、§ Notes 的条款计数同步为 82；条款序在各自契约内保持单调（`green-cross-phase` 判据未破坏） |
| 可追溯性表（条款 → 计划测试模块） | plan 重审只新增 C-080 / C-081 / C-082 三行并补 FR 列，未改任何既有条款的计划测试模块；T053 / T055 的收口行已点名三个新测试函数 |
| `E-12`（制品集补 `verification.md`） | `## Plan-Derived Coverage` 新增第 12a 行（`produce` / owning task T052），表成员数与 plan 的 `### Expected Artifact Set`（32 项）一致 |
| `A-11`（`wp04-F007`） | T021 增「把 `skills/internal/run-agent/SKILL.md` § Role-edge downlink 载荷块中逐字列出的下行角色字段标识符改为按路径引用 owner 页」，Plan-Derived Coverage 第 16 行备注同步 |
| `A-12`（`wp04-F019`） | T008 增「通道节 MUST 写明 `carrier` 与 `carrier_shape` 正交、值域不交、可并存、MUST NOT 互相覆盖」，Plan-Derived Coverage 第 18 行备注同步 |
| `E-01`（`wp01-F002`） | T027 / T031 / T033 与 Phase 5 的 Goal / Independent Test / Checkpoint 改为 **stdio 通道单侧**结算判据，明文禁止以夹具替身冒充真实协议通道，并把「跨通道比对未执行 + 理由」如实记录 |
| `B-03` / `wp01-F026` / `wp02-F002` / `F-10`（SC-003 族；原 ID 记法见本节抬头） | T012 / T018 / GATE-10 具名比较对象为「探测脚本的 stdout 输出与退出码」（不是调用方写入的探测记录）、工作树读数取 delta、并要求记录三次运行均未触发 `surface-timeout` 分支 |
| `wp01-F008`（度量口径） | DoD-8 / GATE-7 / T032 / T041 / T044 采用 `BASELINE..HEAD` 与成员级比较单位 |
| `B-06`（`wp01-F021`，探测零副作用封闭成员集） | 契约 C-022 与 `requirements.md` FR-008 拥有该成员集；T012 的断言枚举按 C-022 的条款体逐项写出，未另立第二份元素集 |

### 5. §10 Unmapped Tasks 的处置

| 任务行 | 处置 |
|--------|------|
| `T001` | **已映射**：行内具名 `DoD-8`、`GATE-7`、`GATE-9`、`FR-015` / `FR-016` / `FR-026` / `FR-028` / `FR-031`——它冻结的正是这些门与 FR 的改前基线 |
| `T002` | **已映射**：行内具名 `GATE-2`、`DoD-6`、`FR-026` |
| `T003` | **已映射**：行内具名 `GATE-6`、`DoD-3` |
| `T004` | **删除**：其产物 `notes/red-first-evidence.md` 是 red-run record 的第二承载文件（analyze `A-04`），与 GATE-5 只扫描 `verification.md` 的判据构成两份可各自漂移的同 schema 记录；红跑行改为直接写 `verification.md` 后该行无剩余义务。删除不重编号其余任务 |
| `T048` | **已映射**：行内具名 `GATE-2`、`DoD-6`、`FR-026` |

### 6. 越出本阶段写域的条目（具名登记，不代改）

| ID | 理由 |
|----|------|
| `F-25` / `E-16` / `A-05` / `A-06` 的契约侧重述与头行 | `contracts/` 六份契约不在本阶段写域；plan 重审已处置其中可收敛的部分（`F-25` / `E-16` 已修；`A-05` / `A-06` 的整段重述去重需同步改契约与绿点认领），本阶段只在 tasks 侧建立独立可验证性纪律 |
| `A-03` 的条款→计划测试函数分配 | 分配归契约的可追溯性表；改动会使 tasks 侧认领失配，故只做 tasks 侧收敛 |
| 合并报告 §14 异常 1（H pass residual = 4 条 CHK） | `checklists/` 属 checklist 阶段写域；归并者已判定代填 `covered-by` 会误读问题本身，本阶段不代填 |
| 合并报告 §14 异常 2（宪法类别与严重级口径） | 口径归属由编排者裁定，不改变本阶段任何修复动作 |
| 合并报告 §14 异常 3（`blockedBy` 边数 55 vs 79） | 两条读数来自 analyze 波对 `tasks.md` 的机械复算；本阶段只保证 `blockedBy` 全部可解析、无自环、无环、无前向引用（`validate-tasks.py` 0 error / 0 warning），不裁定哪一口径权威 |

### 7. tests mode

**维持 ON**（本文件 `**Tests Mode**: ON`）。新基线（FR 35 / SC 13）未改变该判定：本特性仍含可执行代码（新增只读脚本 `scripts/python/channel-probe.py` 与两个既有 runner 的附加字段写入），Principle VII 的 `Template-only features` 门仍不适用；FR-032…FR-035 全部落在可执行断言面上（C-080 / C-081 / C-082 各有计划测试函数）。

### 8. 第 2 轮 analyze 回环处置（`merged-report-r2` + plan 重审 2）

*输入：`test-evidence/analyze/merged-report-r2.md`（§3 wp03 的三条 HIGH）；新基线 `requirements.md` @ `863ad2a3c`（FR-035 / SC-013）与 plan 重审 2 @ `4d6177909`（82 条款内容修订、编号不变）。*

| ID | 原 ID | 处置 |
|----|-------|------|
| `E-31` | `r2-wp03-F002` | **已修**：T012 增 C-080 的断言条目，并把计划测试函数 `test_channel_probe.py::test_supported_requires_admissible_carrier` 的写作显式认领为该行；T060 只以「（该函数的断言由 T012 写作）」引用同一函数，不构成第二个作者；C-080 的 `[green:]` 认领仍归 T053，绿点收口结构未动 |
| `F-46` | `r2-wp03-F003` | **已修**：T038 的 `[blockedBy:]` 增 T010 / T017 / T025 / T033（US1 / US2 / US3 的实现收口行与 US4 的验证收口行），使 T038 的祖先集覆盖 T009 / T014 / T015 / T016 / T021 / T022 / T023 / T024 与三个测试作者行 T012 / T019 / T027，并经 T046 传递至 T053…T058 收口行；`validate-tasks.py` 复算 0 error / 0 warning（依赖图无环、无前向引用） |
| `F-47` | `r2-wp03-F004` | **已修**：T027 的 C-068 条目点名 runner 半边断言组的落点（同一模块的 `::test_existing_runners_still_judge`，C-054 的计划测试），记录/legacy 半边保留为 C-068 的计划测试 `::test_legacy_records_untouched`，并保留「MUST NOT 以 C-053 的测试函数代替 runner 半边证据」；契约侧未改 |
| plan 重审 2 对齐 | `4d6177909` | C-006 / C-038 的夹具矩阵由六格修订为八格（新增「支持但载体形态不可采纳」读数格）：T005 / T019 / T026 / T053 / T055 与 Plan-Derived Coverage 第 24 / 29 行按 C-038 的完整矩阵改写；C-051 的落地判据改为定义源唯一性：T027 / T031 同步；条款编号、`[green:]` 认领与计划测试模块映射复算不变（可追溯性表仅 C-006 / C-038 的 FR 列增 FR-032） |

### 9. 第 3 轮 analyze 回环处置（`r3-wp03-findings` + requirements @ `cf4147b0b` 对齐）

*输入：`test-evidence/analyze/r3-wp03-findings.md`（1 HIGH + 3 MEDIUM + 1 LOW）与 requirements 第 3 轮修复后的 SC-004 / SC-005 判据句；本轮同时触碰 `contracts/` 与本文件（契约侧的 `PLAN-EDIT` 声明见回传）。*

| ID | 处置 |
|----|------|
| `r3-wp03-F001` | **已修（contracts + tasks）**：`capability_reading = supported` 的禁止谓词补足 `channel_reason` 作用域——C-080 末句、C-006 守卫、C-080 逆样本守卫与 C-038 条款/守卫统一为「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」判红、`channel_reason = declared-stdio-only` 的 stdio-only 压制格不判红；T005 产出该矩阵外形态逆样本记录，T019 写断言，T053 守卫核对清单补该逆样本 |
| `r3-wp03-F002` | **已修**：C-080 逆样本夹具的产出从 T060 移入 T005（Setup，红跑行与全绿行之前可得）；T060 改为纯验证行，`blockedBy` 由 T008,T013,T014,T017 调整为 T008,T014,T017；T012 的夹具指针改指 T005；T013 / T018 经 T005 前驱取得夹具 |
| `r3-wp03-F003` | **已修**：删除 C-022 的成员计数硬编码与 T034 / T038 / T057、T041 的成员集计数硬编码，全部改纯指针引用并明写 MUST NOT 内联成员计数 |
| `r3-wp03-F004` | **已修**：C-055 ③ 补证据面（逐成员对照表入结构审计读数、相反判定的差异记录落 owner 页通道节）；T008 补差异记录义务、T038 / T057 补逐成员对照表与差异记录复算 |
| `r3-wp03-F005` | **已修**：§ Phase Dependencies 的 US5 覆盖声明改为机械闭包可复算的真实集合（T005 / T006 / T008 / T009 / T014 / T015 / T016 / T021 / T022 / T023 / T024 / T012 / T019 / T027 / T034 / T035 / T036 入 T038 祖先集；T060 至 T063 为验证行不计入） |
| requirements `cf4147b0b` 对齐 | **已修（contracts + tasks）**：C-038 与 T005 / T019 / T026 / T055 按 SC-004 的「支持但载体形态不可采纳」维两格理由规则（`auto` 格点名载体形态理由、`stdio-only` 格 = `declared-stdio-only`）改写；C-051 / C-052 与 T027 / T031 按 SC-005 的定义源唯一性判据核对无改动 |
