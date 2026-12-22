# Tasks: SDD Loop Efficiency（SDD 循环效率）

**Requirement ID**: 136
**Requirement Key**: `136-sdd-loop-efficiency`
**Branch**: `136-sdd-loop-efficiency`
**Related Feature**: Feature 136 SDD Loop Efficiency（SDD 循环效率）— Status `Implemented`（implement close-out 已落账；历史记录：plan 阶段 `Draft → Planned` 已落账、`Implemented` 由 `/speckit.implement` 按 Pre-Status-Flip Gate 在 close-out 翻转；review 通过后将迁移 `Ready for Review`）
**Input**: Design documents from `.specify/specs/136-sdd-loop-efficiency/`
**Prerequisites**: plan.md (required), requirements.md (required; 23 FR / 8 SC / 13 Shared Strings / A-01…A-13 / RS-001…RS-007 / EP-001…EP-008 / Clarifications Session 2026-12-22), research.md (M-01…M-15 / R-01…R-13), data-model.md (E-1…E-12 / I-01…I-14 / V-01…V-16), contracts/ (4 files, 46 clauses PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10), quickstart.md (S-1…S-10), feature-ref.md, checklists/requirements.md
**Basis**: plan commit `5095ee81f`（plan checkpoint `6f839cd11`；Expected Artifact Set standard 50 members；Mirror Obligations 4 rows；Fact Impact Sweep F-1…F-25 中 affected 3 = F-1 两处 stage-prompts SHA-256 宿主 + F-22 `_write_pair(overlap=False)` 夹具）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` § Core Principles IV：Write or update tests BEFORE implementing new behavior；Pure functions/utilities MUST have unit tests；Critical flows MUST have automated regression coverage；Integration/contract tests MUST cover cross-service communication and external APIs）与 Principle VII「Specification-Plan-Task-Implementation Workflow」（Workflow Gates NON-NEGOTIABLE）共同要求先写或先更新测试再实现；本特性交付可执行门禁改动（`wp-gate.py` WG-19）与四个方向的结构守卫/提示词契约测试，不属 template-only 豁免；四个新守卫模块与既有测试增量经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`；单测/单文件 `--serial`，一般定向小集 `--workers 4`，全量槽位 `--full --names-out` 缺省并行）先红后绿，红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录，红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US1…US6 沿用 `requirements.md` 的六条用户故事编号与优先序：US1 方向 1 阶段提示词纪律、US2 方向 2 驱动上下文预算、US3 方向 3 写包并行准入与 WG-19、US4 方向 3 纯证据/文档小包合并、US5 方向 4 定向测试调用约定、US6 跨方向单一 owner/镜像/保真/范围收口）。doc-feature 形态：author-section → mirror-parity（US6 的 `scripts/python/sync-mirrors.py --write` 扇出 + `--check`/`cmp`）→ guard-verify（经唯一入口 `scripts/bash/run-tests.sh`）→ refresh-verify（Polish 复采；implement 内仅 T004 一次全量 baseline，closure 全量槽位由驱动/integrator 负责）。

## Definition of Done (DoD)

- DoD-1: 所有任务行 `[X]`（无 `[ ]` / `[>]`）；如有 `[~]`，该任务行 MUST 带行内标记 `<!-- deferred: reason -->`（宪法 VII；`reason` 非空）且理由同时记录在 `.specify/specs/136-sdd-loop-efficiency/verification.md` 的 `deferred_tasks=`；可复算检查：`grep -cE '^- \[~\]' .specify/specs/136-sdd-loop-efficiency/tasks.md` 等于 `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/136-sdd-loop-efficiency/tasks.md`
- DoD-2: 方向 1（PD-01…PD-09）：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段代码围栏块携带五类纪律行与 `.specify/shared/guidelines/token-efficiency.md` 来源指针（不复制阈值表、不破坏 G5 五行/c10 骨架/c11 自包含邻接/两槽位行钉住）；相邻 surface 仅指针；新守卫 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 逐类断言且变异转红后恢复；两处 stage-prompts SHA-256 以新内容新哈希同趟重钉
- DoD-3: 方向 2（CB-01…CB-14）：`skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约新增详细子节（禁 raw/log/整份 evidence 回读、摘要来源与小文件阈值指针、80% 单点字面量与压缩触发、客户端中性边界强制交接、状态脊机读 fence 交接键含 `spine_next_action`、写 `reentry-required` 前 `check-spine`、复用既有重入通道、置 `reentry-required` 非 `stalled`、晚到 watcher `--once`+snapshot 重导）；`SKILL.md` Hard Requirements 第 17 条运行期指针；新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py` 以真实 `loop-state.py --action check-spine` 夹具 pass/fail 且变异转红；既有 loop-state/watcher/HR5/两表/中性钉住保持绿
- DoD-4: 方向 3（PA-01…PA-13）：`skills/external/sdd-loop-driver/scripts/wp-gate.py` 新增 WG-19（`serial-unjustified`，blocking reject，exit 1；从 `shared/declarations/facts/serial-reason.yaml` stdlib 读取闭集，fact 不可读且候选触发 exit 2）；`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` 标题/条款扩至 WG-01…WG-19；`decomposition-model.md` §12/§13/§15 定义并行准入、封闭合并判据与每包独立 verifier 语义保持；四个既有 WP/并发测试文件增量夹具与用例、新守卫 `tests/contract/test_sdd_loop_driver_package_merge.py` 全绿且 WG-19 变异转红；既有 WG-01…WG-18/`pattern=parallel`/SD/VI/C-069…C-074 断言不削弱
- DoD-5: 方向 4（TI-01…TI-10）：`skills/external/sdd-loop-driver/references/efficiency-model.md` §2 新增 `§2.9 定向测试调用约定` 唯一 owner；五个调用面（`stage-prompts.md` 第②段与 Test Budget Blocks、`implement-feature/SKILL.md`、`create-tasks/SKILL.md`、两个 implement agent 模板）携带 operative tokens 或 §2.9 指针且无裸解释器测试命令；新守卫 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` 全绿且变异转红；代表性子集默认 vs 显式调用读数落盘；`scripts/bash/run-tests.sh`、086/098 契约与 4 个钉住测试零改动且全绿
- DoD-6: 双身份与边界：11 个 `.specify/` 镜像由 `scripts/python/sync-mirrors.py --write` 生成（不手改）、`--check` 零漂移且 11 对 `cmp` 字节一致；`docs/reference/skills/sdd-loop-driver.md` 仅在既有 H2 内更新摘要/指针；`templates/commands/` 与 per-tool 命令副本、`.specify/glossary.md`、`.specify/specs/136-sdd-loop-efficiency/requirements.md` 与全部 plan-owned 制品零改动；客户端中性零违规且不新增 `KNOWN_DEBT`；无新增技能/命令/第二存储/调度器/队列/daemon/运行时/依赖
- DoD-7: 46 条款（PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10）在 `## Clause Coverage` 非 checkbox 核对表逐条映射到 owning task 且每条恰一次；`python3 .specify/scripts/python/validate-tasks.py .specify/specs/136-sdd-loop-efficiency/tasks.md` 零 error；`account-clause-coverage.py` 的实跑读数与 FR 23/23 记录在 `.specify/specs/136-sdd-loop-efficiency/test-evidence/coverage-accounting.txt`（四份契约的条款形式为 plan R-13/PA13 已披露的 `md-none`/0-extractable，故不声明 `[green:]` 绿点、不伪造第二条解析器）
- DoD-8: `.specify/specs/136-sdd-loop-efficiency/verification.md` 以 `SC-001`…`SC-008` 逐条记录状态/值/备注与 `**Path**`（final-path SC-001…SC-005 为 `pass`），含三键 smoke 记录（`smoke_command=`、`smoke_exit_code=0`、`smoke_evidence_path=`）、每项 red-first 的完整 `## Red-run record — ` 块（五键各恰一次）、方向 1/2/4 与 WG-19 变异演练记录、RS-001…RS-007 joint acceptance 读数、Completion Gate GATE-1…GATE-6 实跑读数、`deferred_tasks=` 与 `## Recorded bounds（记录式硬门；115 规则）`
- DoD-9: 记录式硬门收尾：候选树 C 两载体仍为 `Planned` 时 `closure-acceptance-check.py` 得 `verdict=accept`（exit 0）并写 `test-evidence/closure-verdict.json`；`test-evidence/stage-evidence-index.md` 含 `CLOSURE_READING_COMMIT`/`CLOSURE_READING_TREE_STATE`/`CLOSURE_READING_AT` 三身份行；同一 implement close-out 提交内两载体 `.specify/features/136-sdd-loop-efficiency.md` 与 `.specify/features.md` 136 行/文件级 Last Updated 同步翻为 `Implemented`（`Total Features` 128 不变）；未 push；未触碰 135 线产物、主仓既有脏文件与 `journal.md`（不暂存）

**DoD Status**: green (2026-12-23 review-repair-r1) — 47/47 任务行 `[x]`；四方向交付与镜像、记录式硬门、0 新增失败已复测满足 DoD-1…DoD-9

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <related guard suite paths> --names-out <current>` and `LC_ALL=C comm -13 .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt <current>` is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs; two-slot budget owner: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 — closure full-suite slot belongs to the driver/integrator, not to a second implement run)
- GATE-2: Every mirror obligation from plan.md verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 baseline and `cmp` exits 0 for all 11 touched source↔mirror pairs (7 under `.specify/skills/sdd-loop-driver/`, 2 under `.specify/skills/internal/`, 2 under `.specify/agents/templates/`)
- GATE-3: No `[ ]` or `[>]` task rows remain, and every `[~]` deferred row carries the inline marker `<!-- deferred: reason -->` — check: `grep -cE '^- \[[ >]\]' .specify/specs/136-sdd-loop-efficiency/tasks.md` returns 0, and `grep -cE '^- \[~\]' .specify/specs/136-sdd-loop-efficiency/tasks.md` equals `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/136-sdd-loop-efficiency/tasks.md`
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/136-sdd-loop-efficiency/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/136-sdd-loop-efficiency/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/136-sdd-loop-efficiency/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/136-sdd-loop-efficiency/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/136-sdd-loop-efficiency/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/136-sdd-loop-efficiency/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/136-sdd-loop-efficiency/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/136-sdd-loop-efficiency/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/136-sdd-loop-efficiency/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/136-sdd-loop-efficiency/verification.md`; then RUN→READ: confirm the names/count agreement (or the `none reported:` sentinel with its basis) and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary
- GATE-6: Gitignore Discipline two checkpoints recorded — check: the T001 pre-write reading and the T041/T046 scope-closure records contain a `python3 .specify/scripts/python/gitignore-gate.py check-ignore` verdict for each first-written scratch/runtime path (or intended-deliverable classification for `notes/`/`test-evidence/`) and a `python3 .specify/scripts/python/gitignore-gate.py classify` reading for every staging/commit candidate set (denied candidates not staged); condition-set owner: `.specify/shared/guidelines/gitignore-discipline.md`

## Format

`- [ ] TNNN [P?] [USn?] description with repo-relative file path`，每条任务单行（含文件路径），任务 ID 按执行顺序；显式依赖使用 blockedBy 标签（括号形态归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；四份契约的条款形式为 plan R-13/PA13 已披露的 `md-none`（`validate-tasks.py` 对 `[green:]` 判 `green-dangling`），故条款覆盖由 `## Clause Coverage` 核对表承载而非 `[green:]` 绿点标签；故事标签 `[USn]` 只出现在用户故事阶段行（Setup / Foundational / Polish 阶段为零），且沿用 `requirements.md` 六条用户故事的权威编号（US1=方向 1、US2=方向 2、US3=方向 3 并行准入/WG-19、US4=方向 3 纯证据/文档小包合并、US5=方向 4 定向测试调用约定、US6=横切保真/范围收口）；四个新守卫模块分别归 US1 / US2 / US4（`package_merge`）/ US5（`test_invocation_convention`），WG-19 与 §13 用例归 US3。所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest 唯一入口 `scripts/bash/run-tests.sh` + 本地 git CLI），故无 Environment Prerequisites 节。

**双身份与镜像纪律**：框架源在 `skills/`、`agents/`、`shared/`、`scripts/`、`docs/`；`.specify/` 下为运行时投影，只由 `scripts/python/sync-mirrors.py --write` 生成（禁止手改镜像）；`templates/commands/` 与 per-tool 命令副本零改动，不运行 `scripts/python/regen-command-copies.py`。读面：`requirements.md` / `plan.md` / `research.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md` 只读消费（PLAN CONSTRAINT：plan-owned 制品零触碰；`PLAN-EDIT:` 仅在不得已的 minor 修正时声明）。

**测试唯一入口与预算**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <路径/参数>`（单测/单文件选择 `--serial`，一般定向小集 `--workers 4`，全量槽位 `--full --names-out <spec-dir>/baseline-failed.txt`）；implement 起点仅 T004 一次全量 baseline；中间阶段只用 `targeted-set-v1` 定向集；closure 全量槽位归驱动/integrator；本阶段为文档型阶段，E3 `stage-status` 行记 `status=not-run-docs-only`（`test-evidence/tasks.jsonl`）。

**Gitignore Discipline（宪法 XXVI；owner：`.specify/shared/guidelines/gitignore-discipline.md`）两检查点**：① 首次写入仓库内 scratch/运行期路径前运行 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>`，`ignored` 才可写；`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/`（`notes/`、`test-evidence/` 属意图交付物/dated record，按其类目放行）；② 每次 staging/commit 前运行 `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>` 门控候选路径，被拒候选 MUST NOT 暂存或提交。

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（F-1 两处宿主 + F-22 一处夹具）与 `### Expected Artifact Set` 的 50 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/plan.md` | verify | T003, T046 | plan 阶段已落盘（`5095ee81f` / `6f839cd11`）；plan-owned 零 diff 基线 |
| 2 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/research.md` | verify | T001, T005 | M-01…M-15 / R-01…R-13 设计输入；生成时重测 |
| 3 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/data-model.md` | verify | T006, T012, T026, T030 | E-1…E-12 / I-01…I-14 / V-01…V-16 驱动夹具与断言 |
| 4 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/contracts/prompt-discipline.contract.md` | verify | T006, T008, T009, T010, T011 | PD-01…PD-09 绿点分区 |
| 5 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` | verify | T012, T015, T016, T017 | CB-01…CB-14 绿点分区 |
| 6 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` | verify | T018, T019, T022, T023, T024, T025, T028, T029, T037, T039 | PA-01…PA-13 绿点分区 |
| 7 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/contracts/test-invocation-convention.contract.md` | verify | T030, T032, T033, T034, T035, T036, T039 | TI-01…TI-10 绿点分区 |
| 8 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/quickstart.md` | verify | T042 | S-1…S-10 场景实跑与 teardown 记录 |
| 9 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/feature-ref.md` | verify | T001, T041 | 交付根 / 镜像映射 / FR→条款 / SC→证据 |
| 10 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/tasks.md` | update | T047 | 任务行状态闭合并由 close-out 提交收口；GATE-3 开放行检查 |
| 11 | expected-artifact | `.specify/specs/136-sdd-loop-efficiency/verification.md` | produce | T044, T045, T046, T047 | SC 状态、smoke 记录、red-run 块、变异演练、门读数、记录式硬门 |
| 12 | expected-artifact | `skills/external/sdd-loop-driver/SKILL.md` | update | T014, T037 | 方向 2 HR17 运行期指针；US6 仅摘要/指针补全 |
| 13 | expected-artifact | `skills/external/sdd-loop-driver/references/stage-prompts.md` | update | T008 | 方向 1 第②段五类纪律 + 方向 4 投影 |
| 14 | expected-artifact | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | update | T009, T022 | 方向 1 指针 + 方向 3 owner 指针（不回写闭集） |
| 15 | expected-artifact | `skills/external/sdd-loop-driver/references/decomposition-model.md` | update | T009, T022, T028 | 方向 1 指针；§12/§13/§15 并行准入 + 合并判据 |
| 16 | expected-artifact | `skills/external/sdd-loop-driver/references/state-awareness.md` | update | T015 | 方向 2 详细 owner 子节 |
| 17 | expected-artifact | `skills/external/sdd-loop-driver/references/efficiency-model.md` | update | T032 | 方向 4 唯一 owner §2.9 |
| 18 | expected-artifact | `skills/external/sdd-loop-driver/scripts/wp-gate.py` | update | T021 | 方向 3 WG-19（`serial-unjustified`） |
| 19 | expected-artifact | `skills/internal/implement-feature/SKILL.md` | update | T033 | 方向 4 调用面投影（Test runs 段） |
| 20 | expected-artifact | `skills/internal/create-tasks/SKILL.md` | update | T033 | 方向 4 调用面投影（测试任务指引） |
| 21 | expected-artifact | `agents/sdd-implement-coordinator.agent.md` | update | T033 | 方向 4 调用面投影（Workflow 测试行） |
| 22 | expected-artifact | `agents/sdd-implement-executor.agent.md` | update | T033 | 方向 4 调用面投影（Workflow 测试行） |
| 23 | expected-artifact | `docs/reference/skills/sdd-loop-driver.md` | update | T037 | 既有 H2 内摘要/指针（H2 集合不变） |
| 24 | expected-artifact | `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` | update | T023 | 标题 WG-01…WG-19 + WG-19 条款 |
| 25 | expected-artifact | `.specify/skills/sdd-loop-driver/SKILL.md` | update | T038 | 镜像（`sync-mirrors.py --write` 生成） |
| 26 | expected-artifact | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | update | T038 | 镜像（同上） |
| 27 | expected-artifact | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | update | T038 | 镜像（同上） |
| 28 | expected-artifact | `.specify/skills/sdd-loop-driver/references/decomposition-model.md` | update | T038 | 镜像（同上） |
| 29 | expected-artifact | `.specify/skills/sdd-loop-driver/references/state-awareness.md` | update | T038 | 镜像（同上） |
| 30 | expected-artifact | `.specify/skills/sdd-loop-driver/references/efficiency-model.md` | update | T038 | 镜像（同上） |
| 31 | expected-artifact | `.specify/skills/sdd-loop-driver/scripts/wp-gate.py` | update | T038 | 镜像（同上） |
| 32 | expected-artifact | `.specify/skills/internal/implement-feature/SKILL.md` | update | T038 | 镜像（同上） |
| 33 | expected-artifact | `.specify/skills/internal/create-tasks/SKILL.md` | update | T038 | 镜像（同上） |
| 34 | expected-artifact | `.specify/agents/templates/sdd-implement-coordinator.agent.md` | update | T038 | 镜像（pair `agents → .specify/agents/templates`） |
| 35 | expected-artifact | `.specify/agents/templates/sdd-implement-executor.agent.md` | update | T038 | 镜像（同上） |
| 36 | expected-artifact | `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` | produce | T006 | 新方向 1 守卫（方向 1 绿点） |
| 37 | expected-artifact | `tests/contract/test_sdd_loop_driver_context_budget.py` | produce | T012 | 新方向 2 守卫（真实 `check-spine` 夹具） |
| 38 | expected-artifact | `tests/contract/test_sdd_loop_driver_package_merge.py` | produce | T026 | 新方向 3 合并判据 test-only 模型守卫 |
| 39 | expected-artifact | `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` | produce | T030 | 新方向 4 drift 守卫 |
| 40 | expected-artifact | `tests/unit/test_wp_gate.py` | update | T018 | F-22 夹具补 `write_isolation: "worktree"` + WG-19 正反/变异用例 |
| 41 | expected-artifact | `tests/contract/test_sdd_loop_driver_wp_gate.py` | update | T019 | WG-19 契约面用例（既有 WG-01…WG-18 保留） |
| 42 | expected-artifact | `tests/contract/test_sdd_loop_driver_wp_coordination.py` | update | T019 | §13/§15 投影与 WG-19 契约面（既有 SD/VI/FN 保留） |
| 43 | expected-artifact | `tests/contract/test_concurrency_high_order.py` | update | T019 | §13 并行准入/串行理由 + C-074 真实形态断言（既有断言保留） |
| 44 | expected-artifact | `tests/integration/test_skill_delegation_postprocessing.py` | update | T008 | stage-prompts SHA-256 新值重钉（断言结构不变） |
| 45 | expected-artifact | `tests/contract/test_skill_delegation_owner_contract.py` | update | T008 | stage-prompts SHA-256 第二宿主新值重钉 |
| 46 | expected-artifact | `.specify/features/136-sdd-loop-efficiency.md` | update | T047 | 详情：close-out 记录与 `Planned → Implemented` |
| 47 | expected-artifact | `.specify/features.md` | update | T047 | 136 行 Status/Last Updated + 文件级 Last Updated（Total 128 不变） |
| 48 | affected-pinned-test | `tests/contract/test_skill_delegation_owner_contract.py::test_existing_owner_docs_untouched_and_no_second_definition`（F-1 `READ_ONLY_OWNER_HASHES` line 44） | execute re-pin | T008 | 新内容新哈希重钉，断言结构不变 |
| 49 | affected-pinned-test | `tests/integration/test_skill_delegation_postprocessing.py::test_feature_flags_and_readonly_deferred_pointer`（F-1 `READ_ONLY_HASHES` line 36） | execute re-pin | T008 | 同一 SHA-256 第二处宿主同趟重钉 |
| 50 | affected-pinned-test | `tests/unit/test_wp_gate.py::_write_pair(overlap=False)`（F-22 line 589; calls lines 665,677,715,830,842） | execute re-pin | T018 | 夹具补 `write_isolation: "worktree"`，`test_preflight_admits_a_covered_plan` admit 断言强度保持 |

- **Sources**: exactly the plan's `## Fact Impact Sweep` affected entries (F-1 ×2 hosts, F-22 ×1 fixture) and the plan's `### Expected Artifact Set` 50 members. No row names an entry the plan does not carry.
- **Actions**: `produce` / `update` / `execute re-pin` (and `verify` only for standard-spec-stage members produced by an earlier stage or consumed at baseline/closure).
- **Fact Impact Sweep**: F-2…F-21 and F-23…F-25 are coincidental or zero-hit (no re-pin); the 3 affected hits are owned by T008 and T018.

## Clause Coverage

*Non-checkbox coverage ledger: each of the 46 contract clauses is mapped to exactly one owning task row (the row whose edit/verification turns it green). Because the four contract files use the domain-prefix `md-none` form disclosed in plan R-13/PA13, `validate-tasks.py` rejects `[green:]` claims as `green-dangling`; this table carries the partition instead of green tags.*

| Contract | Clause | Owning task | Contract | Clause | Owning task | Contract | Clause | Owning task |
|----------|--------|-------------|----------|--------|-------------|----------|--------|-------------|
| prompt-discipline | PD-01 | T008 | context-budget | CB-01 | T015 | parallel-admission-and-merge | PA-01 | T022 |
| prompt-discipline | PD-02 | T008 | context-budget | CB-02 | T015 | parallel-admission-and-merge | PA-02 | T022 |
| prompt-discipline | PD-03 | T008 | context-budget | CB-03 | T015 | parallel-admission-and-merge | PA-03 | T022 |
| prompt-discipline | PD-04 | T009 | context-budget | CB-04 | T015 | parallel-admission-and-merge | PA-04 | T022 |
| prompt-discipline | PD-05 | T010 | context-budget | CB-05 | T015 | parallel-admission-and-merge | PA-05 | T023 |
| prompt-discipline | PD-06 | T010 | context-budget | CB-06 | T015 | parallel-admission-and-merge | PA-06 | T024 |
| prompt-discipline | PD-07 | T011 | context-budget | CB-07 | T015 | parallel-admission-and-merge | PA-07 | T025 |
| prompt-discipline | PD-08 | T039 | context-budget | CB-08 | T015 | parallel-admission-and-merge | PA-08 | T028 |
| prompt-discipline | PD-09 | T039 | context-budget | CB-09 | T015 | parallel-admission-and-merge | PA-09 | T028 |
| test-invocation-convention | TI-01 | T032 | context-budget | CB-10 | T015 | parallel-admission-and-merge | PA-10 | T029 |
| test-invocation-convention | TI-02 | T032 | context-budget | CB-11 | T015 | parallel-admission-and-merge | PA-11 | T037 |
| test-invocation-convention | TI-03 | T032 | context-budget | CB-12 | T016 | parallel-admission-and-merge | PA-12 | T039 |
| test-invocation-convention | TI-04 | T033 | context-budget | CB-13 | T017 | parallel-admission-and-merge | PA-13 | T039 |
| test-invocation-convention | TI-05 | T034 | context-budget | CB-14 | T039 | — | — | — |
| test-invocation-convention | TI-06 | T034 | — | — | — | — | — | — |
| test-invocation-convention | TI-07 | T034 | — | — | — | — | — | — |
| test-invocation-convention | TI-08 | T035 | — | — | — | — | — | — |
| test-invocation-convention | TI-09 | T036 | — | — | — | — | — | — |
| test-invocation-convention | TI-10 | T039 | — | — | — | — | — | — |

- **Clause total**: 46 = PD 9 + CB 14 + PA 13 + TI 10; each clause appears once; owning task IDs are all defined in the phases above.
- **FR lane**: 23/23 FRs are cited on task rows (`FR-001`…`FR-023`); `account-clause-coverage.py` reads the actual FR-lane result at T002 and records it in `test-evidence/coverage-accounting.txt`.

## Premise Verification (generation-time measurements, 2026-12-23)

```text
$ wc -l skills/external/sdd-loop-driver/references/stage-prompts.md skills/external/sdd-loop-driver/references/state-awareness.md skills/external/sdd-loop-driver/references/efficiency-model.md skills/external/sdd-loop-driver/references/dispatch-recipes.md skills/external/sdd-loop-driver/references/decomposition-model.md skills/external/sdd-loop-driver/SKILL.md skills/internal/implement-feature/SKILL.md skills/internal/create-tasks/SKILL.md agents/sdd-implement-coordinator.agent.md agents/sdd-implement-executor.agent.md docs/reference/skills/sdd-loop-driver.md skills/external/sdd-loop-driver/scripts/wp-gate.py .specify/specs/070-subagent-task-teams/contracts/wp-gate.md
   494 skills/external/sdd-loop-driver/references/stage-prompts.md
   212 skills/external/sdd-loop-driver/references/state-awareness.md
   411 skills/external/sdd-loop-driver/references/efficiency-model.md
   423 skills/external/sdd-loop-driver/references/dispatch-recipes.md
   369 skills/external/sdd-loop-driver/references/decomposition-model.md
   297 skills/external/sdd-loop-driver/SKILL.md
   490 skills/internal/implement-feature/SKILL.md
   472 skills/internal/create-tasks/SKILL.md
    54 agents/sdd-implement-coordinator.agent.md
    53 agents/sdd-implement-executor.agent.md
   146 docs/reference/skills/sdd-loop-driver.md
  2092 skills/external/sdd-loop-driver/scripts/wp-gate.py
    24 .specify/specs/070-subagent-task-teams/contracts/wp-gate.md
  5537 total
$ for f in tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_skill_delegation_owner_contract.py; do printf '%s %s lines %s def_test\n' $f $(wc -l < $f) $(grep -c '^def test_' $f); done
tests/unit/test_wp_gate.py 1393 lines 67 def_test
tests/contract/test_sdd_loop_driver_wp_gate.py 348 lines 11 def_test
tests/contract/test_sdd_loop_driver_wp_coordination.py 1724 lines 51 def_test
tests/contract/test_concurrency_high_order.py 286 lines 9 def_test
tests/integration/test_skill_delegation_postprocessing.py 341 lines 4 def_test
tests/contract/test_skill_delegation_owner_contract.py 699 lines 11 def_test
$ for f in tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py tests/contract/test_sdd_loop_driver_context_budget.py tests/contract/test_sdd_loop_driver_package_merge.py tests/contract/test_sdd_loop_driver_test_invocation_convention.py; do test -e $f && echo exists $f || echo absent $f; done
absent tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py
absent tests/contract/test_sdd_loop_driver_context_budget.py
absent tests/contract/test_sdd_loop_driver_package_merge.py
absent tests/contract/test_sdd_loop_driver_test_invocation_convention.py
$ grep -cE '^- \*\*(PD|CB|PA|TI)-[0-9]{2}\*\*' .specify/specs/136-sdd-loop-efficiency/contracts/*.md
.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md:14
.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md:13
.specify/specs/136-sdd-loop-efficiency/contracts/prompt-discipline.contract.md:9
.specify/specs/136-sdd-loop-efficiency/contracts/test-invocation-convention.contract.md:10
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/136-sdd-loop-efficiency/requirements.md; grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/136-sdd-loop-efficiency/requirements.md
23
8
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (145 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (150 files, byte-identical)
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:136-sdd-loop-efficiency
unit_id: spec:136-sdd-loop-efficiency
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
$ python3 --version; git --version
Python 3.11.11
git version 2.43.5
$ git status --short
?? .specify/specs/136-sdd-loop-efficiency/journal.md
$ git diff --stat 6f839cd11 -- .specify/specs/136-sdd-loop-efficiency/plan.md .specify/specs/136-sdd-loop-efficiency/research.md .specify/specs/136-sdd-loop-efficiency/data-model.md .specify/specs/136-sdd-loop-efficiency/contracts .specify/specs/136-sdd-loop-efficiency/quickstart.md .specify/specs/136-sdd-loop-efficiency/feature-ref.md
(empty output, rc 0)
```

**Measured premises & traps**:
- 契约条款合计 46 = 14 + 13 + 9 + 10（定义行 `^- \*\*(PD|CB|PA|TI)-NN\*\*`）；naive 变体 `grep -oE '(PD|CB|PA|TI)-[0-9]{2}' contracts/*.md | wc -l` 会重复计入散文交叉引用，不作为分母；条款覆盖由 `## Clause Coverage` 核对表逐条映射；因 4 份契约形式为 plan R-13/PA13 已披露的 `md-none`，`validate-tasks.py` 对 `[green:]` 判 `green-dangling`，故本清单不使用该标签。
- `requirements.md` 用户故事为 6 条（US1…US6）；本清单沿用 requirements 权威编号与优先序（US1/US2/US3/US5 为 P1；US4/US6 为 P2），不压缩为四方向编号。原始派发提示的「US1…US4 对应四个方向」与 requirements 六故事不符，按 requirements 纠正并在此披露。
- 既有测试计数为 `^def test_` 定义数（67 / 11 / 51 / 9 / 4 / 11）；参数化展开后的 case 数更多，故不以 case 数为分母。
- 四个新测试模块在当前树均 `absent`（implement 交付面；`pre-analyze-check` 的 `missing-path` advisory 属预期）；镜像基线 `sync-mirrors.py --check` rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 files byte-identical）。
- plan-owned 制品相对 plan checkpoint `6f839cd11` 的 `git diff --stat` 为空（零触碰）；`git status --short` 仅有未跟踪 observer `journal.md`（非本阶段产物，不读取/不暂存）。
- `stage-prompts.md` 当前 494 行、`wp-gate.py` 2092 行、`state-awareness.md` 212 行；任务行中引用的行号锚点以生成时实测为准，实现时按内容锚点定位（行号仅作参考）。

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 冻结改前测量与条款覆盖基线，确认委托逐字与 plan-owned 零漂移，并在 implement 起点执行唯一一次全量 baseline 槽位（E2）；四行写目标互不相交。

- [x] T001 [P] Create `.specify/specs/136-sdd-loop-efficiency/notes/` (record `python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/136-sdd-loop-efficiency/notes/pre-change-measurements.md`; `notes/` is an intended dated-record deliverable so `not-ignored` is expected; any scratch path MUST be `ignored` or use `.specify/.tmp/`) and capture pre-change measurements in `.specify/specs/136-sdd-loop-efficiency/notes/pre-change-measurements.md`: `wc -l` for `skills/external/sdd-loop-driver/references/stage-prompts.md` (494), `state-awareness.md` (212), `efficiency-model.md` (411), `dispatch-recipes.md` (423), `decomposition-model.md` (369), `skills/external/sdd-loop-driver/SKILL.md` (297), `skills/internal/implement-feature/SKILL.md` (490), `skills/internal/create-tasks/SKILL.md` (472), `agents/sdd-implement-coordinator.agent.md` (54), `agents/sdd-implement-executor.agent.md` (53), `docs/reference/skills/sdd-loop-driver.md` (146), `skills/external/sdd-loop-driver/scripts/wp-gate.py` (2092), `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` (24); `def test_` counts for the six existing test files (67/11/51/9/4/11); absence of the four new guard modules; `python3 scripts/python/sync-mirrors.py --check` rc 0 baseline; `python3 --version` / `git --version` (3.11.11 / 2.43.5); `git status --short`; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer only) — 承载 FR-021
- [x] T002 [P] Re-capture/freeze the clause coverage baseline `.specify/specs/136-sdd-loop-efficiency/coverage-baseline.txt` at implement start (tasks-stage baseline committed; re-freeze timing owner: `.specify/skills/internal/create-tasks/SKILL.md` § Runtime-evidence landing points): run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/136-sdd-loop-efficiency --freeze > .specify/specs/136-sdd-loop-efficiency/coverage-baseline.txt`; then run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/136-sdd-loop-efficiency` and record the actual claimed-clause / FR-lane / uncovered-beyond-baseline readings (plus the manual `## Clause Coverage` map total 46 from tasks.md; if the clause extractor reports `md-none`/0-extractable for the domain-prefix contracts as disclosed in plan R-13/PA13, record that verbatim and do not fabricate a second parser) into `.specify/specs/136-sdd-loop-efficiency/test-evidence/coverage-accounting.txt` — 承载 FR-019, FR-021
- [x] T003 [P] Verify plan-owned artifacts are byte-identical to plan checkpoint `6f839cd11` (`git diff --stat 6f839cd11 -- .specify/specs/136-sdd-loop-efficiency/plan.md .specify/specs/136-sdd-loop-efficiency/research.md .specify/specs/136-sdd-loop-efficiency/data-model.md .specify/specs/136-sdd-loop-efficiency/contracts .specify/specs/136-sdd-loop-efficiency/quickstart.md .specify/specs/136-sdd-loop-efficiency/feature-ref.md` output empty) and re-verify the commission `**Input**` window of `.specify/specs/136-sdd-loop-efficiency/requirements.md` (between `User description: "` prefix and closing quote: 283 chars / 453 UTF-8 bytes / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`), recording the comparison in `.specify/specs/136-sdd-loop-efficiency/test-evidence/verbatim-check-implement.txt`; requirements.md stays read-only — 承载 FR-001
- [x] T004 [P] Execute the implement-start full-suite baseline slot (E2; the only full run in implement, closure slot belongs to the driver/integrator): run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt`; record command, exit code, passed/failed counts, failed-names path and the E2 baseline row in the state spine at STATE_SPINE_PATH, plus the one premise-drift reading (captured referent SHA vs task-row premise SHA) in `.specify/specs/136-sdd-loop-efficiency/test-evidence/baseline-slot.txt` — 承载 FR-021

**Checkpoint**: 改前测量、覆盖基线、委托逐字、plan-owned 零漂移与唯一全量 baseline（E2）已落盘。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 在任何 owner 编辑前只读冻结四个方向共同消费的闭集事实与 runner 参数现实，作为后续条款的引用基线。

- [x] T005 Verify and record the read-only closed-set fact baseline in `.specify/specs/136-sdd-loop-efficiency/test-evidence/closed-set-baseline.txt`: `shared/declarations/facts/serial-reason.yaml` declares exactly the 6 closed codes (`dependency-edge`, `write-conflict`, `host-no-parallel`, `budget-reserve`, `single-unit`, `mechanism-not-yet-landed`); `shared/declarations/facts/concurrency-slot-and-reserve.yaml` (`slot_cap_default`, `verifier_reserve`) and `shared/declarations/facts/effective-concurrency.yaml` (`requested`, `effective`, `effective_reason`, `not_evaluated`) carry no new values; `.specify/shared/guidelines/token-efficiency.md` exists with Small-File Threshold / Summary-First / Escalation Ladder owners; `scripts/bash/run-tests.sh` supports `--workers <N|auto>`, `--serial`, `--full`, `--names-out` with its four pinned test files present; no edits — 承载 FR-017, FR-019

**Checkpoint**: 闭集事实与 runner 参数现实已实测冻结，用户故事可开始。

---

## Phase 3: User Story 1 - 阶段子代理默认遵守工具批处理与阅读最小化，且有确定性守卫 (Priority: P1) 🎯 MVP

**Goal**: `stage-prompts.md` 第②段代码围栏块成为方向 1 唯一运行时 owner（五类纪律 + `token-efficiency.md` 来源指针），相邻 surface 仅指针，守卫可红跑、既有钉住保持绿、两处 stage-prompts SHA-256 同趟重钉；同趟携带方向 4 的第②段/预算块投影以避免跨故事 SHA 破损窗口。

**Independent Test**: 新守卫 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 逐类断言并做变异红跑；既有 G5/三段骨架/自包含/两槽位行钉住与两处哈希宿主转绿；相邻 surface 无第二定义点。

- [x] T006 [US1] Author the direction-1 deterministic guard `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py`: extract the fenced block under `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段 and assert each of the five PD-02 categories with a category-naming failure message (no `sed`/`cat`/`grep`/`echo` fragment per-file reads, prefer `Read`/`Grep`/`Glob` or one-script batch extraction, merge same-batch read-only checks into one call, read needed line ranges/clauses not whole-file reposts, one gate run after batched writes), assert the `.specify/shared/guidelines/token-efficiency.md` Summary-First/Escalation Ladder source pointer with no copied threshold numbers, assert adjacent surfaces (`skills/external/sdd-loop-driver/references/dispatch-recipes.md`, `skills/external/sdd-loop-driver/references/decomposition-model.md`, role templates under `agents/`, shared workflow guidance) contain no second definition of the five categories, assert client-neutral banned patterns have zero hits; do not rely on a whole-block hash as the only criterion — 承载 FR-002, FR-003, FR-004
- [x] T007 [US1] [blockedBy: T006] Red-run the new direction-1 guard before editing `skills/external/sdd-loop-driver/references/stage-prompts.md`: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` (expect rc 1 with named missing-category/source-pointer tests), capture command/rc/failing names/assertion summary in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-red-run.txt` — 承载 FR-004, FR-021
- [x] T008 [P] [US1] [blockedBy: T007] Edit `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段 fenced block: add the five PD-02 discipline lines and the `.specify/shared/guidelines/token-efficiency.md` Summary-First/Escalation Ladder source pointer (no threshold-value copy; keep c11-safe adjacency and the five G5 lines verbatim); in the same task add the direction-4 projection in the 第②段 test-discipline line and `## Test Budget Blocks` (operative tokens `--workers 4` / `--serial` / `§2.9` pointer; new lines must not contain `baseline-failed.txt` or `final-failed.txt`); then re-pin the two stage-prompts content SHA-256 literals in `tests/integration/test_skill_delegation_postprocessing.py` (`READ_ONLY_HASHES`) and `tests/contract/test_skill_delegation_owner_contract.py` (`READ_ONLY_OWNER_HASHES`) with the new content hash (assertion structure unchanged); run via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_sdd_loop_driver_skill.py::test_c7_g5_discipline_lines_inlined tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_all_sections_present tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_sections_replace_placeholders tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads tests/contract/test_suite_tier_contract.py::test_the_two_slot_commands_request_the_full_tier` to green and record output in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-hash-repin.txt` — 承载 FR-002, FR-003, FR-004, FR-016, FR-021
- [x] T009 [US1] [blockedBy: T007] Add pointer-only lines (no five-category rule restatement) to the direction-1 adjacent surfaces: `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 阶段子代理预算与分段 (preserve pinned literals and the `WG-09 not in section`/`≤8`/`exceeds 8` absence asserted by `tests/contract/test_dispatch_recipes_tdd_segment.py`) and `skills/external/sdd-loop-driver/references/decomposition-model.md` task-decomposition prompt surface, each 指向 `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段; no edits to other role templates — 承载 FR-003, FR-004
- [x] T010 [US1] [blockedBy: T008,T009] Verify direction 1: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py tests/contract/test_sdd_loop_driver_skill.py::test_c7_g5_discipline_lines_inlined tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_all_sections_present tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_sections_replace_placeholders tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads tests/contract/test_suite_tier_contract.py::test_the_two_slot_commands_request_the_full_tier tests/integration/test_skill_delegation_postprocessing.py tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_dispatch_recipes_tdd_segment.py tests/contract/test_expression_compatibility.py tests/contract/test_non_regression_070.py` and record output in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-guard.txt` (mirror parity `test_c18` is verified after the serial mirror sync in T038; no manual mirror edits) — 承载 FR-002, FR-003, FR-004, FR-021
- [x] T011 [US1] [blockedBy: T010] Direction-1 mutation drill (PD-07): capture the sha256 of `skills/external/sdd-loop-driver/references/stage-prompts.md`, temporarily remove one of the five discipline lines from 第②段, run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` expecting rc 1 with a named missing-category test, then restore the exact captured content (verify sha256 identical and mutation-only diff empty) and re-run to green; record command/rc/failing test names/assertion summary/restore proof in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-mutation.txt` — 承载 FR-004, FR-021

**Checkpoint**: US1 独立可测——方向 1 守卫、既有钉住与两处哈希宿主绿色，变异红后再恢复。

---

## Phase 4: User Story 2 - Driver 会话上下文有预算与阈值前受控交接，watcher 结果不会因上下文膨胀而延迟阻塞 (Priority: P1) 🎯 MVP

**Goal**: `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约成为方向 2 详细 owner，`SKILL.md` Hard Requirements 第 17 条只做运行期指针；真实 `loop-state.py --action check-spine` 夹具验证交接记录，watcher 晚到结果经 `--once`/snapshot 重导，HR4/HR5/HR9 与既有两表/中性钉住保持。

**Independent Test**: 新守卫 `tests/contract/test_sdd_loop_driver_context_budget.py` 的条款断言与真实 check-spine 正反夹具；既有 loop-state/recovery/watcher/expression/070 测试转绿；变异删除 80% 触发句或必填键后转红再恢复。

- [x] T012 [US2] Author direction-2 deterministic guard `tests/contract/test_sdd_loop_driver_context_budget.py`: assert `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约 and `skills/external/sdd-loop-driver/SKILL.md` Hard Requirements carry the CB-02…CB-11 key clauses (forbidden raw/log/evidence reads; summary/verdict/`git diff --stat`/`loop-state.py --action snapshot` sources with pointer to `token-efficiency.md` and no copied threshold numbers; `80%` single-owner literal and client-neutral trigger/boundary cadence; handoff keys `spine_schema: v1`/`spine_state: reentry-required`/`spine_stage`/`spine_attempt`/`spine_last_verdict`/`spine_evidence`/`spine_next_action`; `check-spine` call point before writing `reentry-required`; reentry reuse; `reentry-required` not `stalled`; late watcher `watch-target.sh --once` + snapshot re-derivation); build fixtures calling real `skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine --line-id <line> --spine <fixture>` for pass (rc 0, `result=pass`, `reason=valid`, `violations=[]`) and failure (rc 1 with `missing-required-field`/`non-spine-key`/`empty-value`), verify `next_action` → `non-spine-key` and `spine_next_action` → pass, `reentry-required` + `DONE` passes, `snapshot` read-only and `recover` default dry-run zero writes, resume fixture does not re-dispatch a completed stage; assert client-neutral `Feature \d{3}`/`.specify/specs/` zero hits, the two pinned tables untouched, and no `context_usage_ratio` — 承载 FR-005, FR-006, FR-007, FR-008
- [x] T013 [US2] [blockedBy: T012] Red-run direction-2 guard before editing `state-awareness.md`/`SKILL.md`: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q` (expect rc 1 with named clause/fixture tests), capture command/rc/failing names/assertion summary in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-red-run.txt` — 承载 FR-008, FR-021
- [x] T014 [US2] [blockedBy: T013] Edit `skills/external/sdd-loop-driver/SKILL.md` `## Hard Requirements` to append item 17 runtime pointer/summary (no detailed rule table; keep HR4/HR5/HR9 original sentences verbatim; no new H2; preserve expression compatibility markers), 指向 `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约 — 承载 FR-005, FR-006, FR-007
- [x] T015 [P] [US2] [blockedBy: T013] Edit `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约: add the detailed context-budget subsection (CB-02…CB-11: forbidden `raw-*.jsonl`/large `log-*.log`/whole-evidence reads; summary-only sources and `.specify/shared/guidelines/token-efficiency.md` small-file/Summary-First/Escalation pointer with no numeric threshold copy; projection recovery via `loop-state.py --action snapshot`; `80%` single-owner threshold plus host compaction event whichever first; client-neutral trigger with stage/package-boundary forced handoff and no `context_usage_ratio`; handoff keys `spine_schema: v1`, `spine_state: reentry-required`, `spine_stage`, `spine_attempt`, `spine_last_verdict`, `spine_evidence`, `spine_next_action`; `check-spine` call point extended with “写 `reentry-required` 前”; reuse existing snapshot/check-spine/recover and reentry channel preserving child process identity; not `stalled`; late/detached watcher `--once` + snapshot re-derivation; preserve the two pinned tables and HR5 wording; client-neutral) — 承载 FR-005, FR-006, FR-007, FR-008
- [x] T016 [US2] [blockedBy: T014,T015] Verify direction 2: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_sdd_loop_driver_context_budget.py tests/contract/test_loop_state_recovery_contract.py tests/contract/test_loop_state_contract.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_sdd_loop_driver_watch_iteration.py tests/contract/test_expression_compatibility.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_loop_driver_skill.py::test_c7_g5_discipline_lines_inlined tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_all_sections_present tests/contract/test_sdd_loop_driver_skill.py::test_c10_stage_prompts_sections_replace_placeholders tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads`, recording output and the real check-spine fixture reading in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-guard.txt` — 承载 FR-008, FR-021
- [x] T017 [US2] [blockedBy: T016] Direction-2 mutation drill (CB-13): capture the sha256 of `skills/external/sdd-loop-driver/references/state-awareness.md`, remove the 80% trigger sentence (or one required handoff key/check-spine call point), run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_context_budget.py -q` expecting rc 1 with a named test, restore the exact captured content (sha256 identical, mutation-only diff empty) and re-run to green; record command/rc/failing test names/assertion summary/restore proof in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-mutation.txt` — 承载 FR-008, FR-021

**Checkpoint**: US2 独立可测——方向 2 守卫与真实状态脊夹具绿色，既有 loop-state/watcher/HR5/两表钉住保持，变异红后再恢复。

---

## Phase 5: User Story 3 - 互不重叠写包在依赖就绪时按 worktree 隔离并行调度，串行须具名理由并如实报告形态 (Priority: P1) 🎯 MVP

**Goal**: `decomposition-model.md` §13 定义可判定的并行准入判据；`wp-gate.py` 新增 WG-19（`serial-unjustified`，从 `shared/declarations/facts/serial-reason.yaml` 读取闭集，fail-closed exit 2）；070 `wp-gate.md` 契约扩至 WG-01…WG-19；四个既有 WP/并发测试文件增量正反夹具与 C-074 真实形态断言。

**Independent Test**: 共享树无有效理由的两独立不相交写包计划被 WG-19 以 `serial-unjustified` 拒绝（rc 1），`write_isolation: worktree` 或闭集理由+非空证据被接受（rc 0），fact 缺失 exit 2；既有 WG-01…WG-18/`pattern=parallel`/SD/VI/C-069…C-074 断言保持；WG-19 变异转红后恢复。

- [x] T018 [P] [US3] Update `tests/unit/test_wp_gate.py`: add `write_isolation: "worktree"` to `_write_pair(overlap=False)` (F-22; keeps `test_preflight_admits_a_covered_plan` admit assertion strength) and add WG-19 positive/negative/mutation cases (shared-tree without reason rejects `serial-unjustified` rc 1, closed-set reason + non-empty evidence accepts rc 0, `write_isolation=worktree` accepts rc 0, out-of-set code rejects, empty evidence rejects, missing fact fixture exits 2) — 承载 FR-010, FR-014, FR-021
- [x] T019 [P] [US3] Extend `tests/contract/test_sdd_loop_driver_wp_gate.py`, `tests/contract/test_sdd_loop_driver_wp_coordination.py`, and `tests/contract/test_concurrency_high_order.py`: add WG-19 contract cases (including preflight reporting WG-19 and `pattern=parallel` with write package still rejected by WG-11), §13 parallel-admission/closed-set serial-reason/evidence/triple-reading projections and C-074 truthful-shape assertions, preserving all existing WG/SD/VI/FN/high-order assertions — 承载 FR-010, FR-011, FR-014, FR-021
- [x] T020 [US3] [blockedBy: T018,T019] Red-run the WG-19 tests before editing `skills/external/sdd-loop-driver/scripts/wp-gate.py`: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py -q` (expect rc 1 with named WG-19 failures while fixture-updated admit cases pass), capture command/rc/failing names/assertion summary in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-red-run.txt` — 承载 FR-010, FR-021
- [x] T021 [US3] [blockedBy: T020] Implement WG-19 in `skills/external/sdd-loop-driver/scripts/wp-gate.py`: add a stdlib-only plan check inside `_plan_findings` (shared by `--check plan` and `--check preflight` via plan checks) for `decision=decomposed` with ≥2 DAG-independent `kind=write` packages whose `owned_paths` are file-disjoint; read closed reason codes from `shared/declarations/facts/serial-reason.yaml` via `--repo` with a minimal parser (no embedded second code literals), fail-closed exit 2 `decomposition-unavailable` when a candidate triggers and the fact is unreadable/empty; emit `serial-unjustified` with stable detail naming candidate package pair/missing field when effective `write_isolation` is not `write_isolation=worktree` and `serial_reason_code`/`serial_reason_evidence` are missing/invalid/empty; accept legal worktree or closed-set reason plans; preserve WG-01…WG-18, `pattern=parallel` WG-11 semantics, CLI/help/exit codes 0/1/2, zero dispatch and zero spine/plan writes — 承载 FR-009, FR-010, FR-014
- [x] T022 [P] [US3] [blockedBy: T009,T020] Edit `skills/external/sdd-loop-driver/references/decomposition-model.md` §12 (add WG-19 pointer), §13 (define the parallel admission predicate: ≥2 ready write packages with ledger `verdict=pass` + evidence pointers, file-disjoint `owned_paths`, legal fork/subprocess carrier, budget after `verifier_reserve` → MUST choose `write_isolation=worktree` via `worktree-per-write-line`; `shared-tree`/`write-alone` serial only in closed cases with closed-set `serial_reason_code` + evidence + `requested`/`effective`/`effective_reason` truthful C-074 reporting; reference `serial-reason.yaml`/slot/reserve/effective-concurrency fact owners without copying values) and §15 (keep per-package independent verifier semantics), and add the direction-3 owner pointer in `skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 阶段子代理预算与分段 without copying closed sets — 承载 FR-009, FR-011, FR-014, FR-019
- [x] T023 [P] [US3] [blockedBy: T020] Update `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` title to `WG-01…WG-19` and append the WG-19 clause (parallel admission blocking reject, finding code `serial-unjustified`, closed-set membership read from `shared/declarations/facts/serial-reason.yaml`, exit 1 reject/exit 2 input error, WG-01…WG-18 unchanged) — 承载 FR-010, FR-014
- [x] T024 [US3] [blockedBy: T021,T022,T023] Verify direction 3 parallel admission/WG-19: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/unit/test_wp_gate.py tests/contract/test_sdd_loop_driver_wp_gate.py tests/contract/test_sdd_loop_driver_wp_coordination.py tests/contract/test_concurrency_high_order.py tests/contract/test_sdd_loop_driver_wp_model.py tests/contract/test_non_regression_070.py` and record output in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-guard.txt` — 承载 FR-010, FR-011, FR-014, FR-021
- [x] T025 [US3] [blockedBy: T024] WG-19 mutation drill: temporarily delete/reverse the WG-19 check in `skills/external/sdd-loop-driver/scripts/wp-gate.py`, run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/unit/test_wp_gate.py -q` expecting rc 1 with a named WG-19 test, restore the exact content (sha256 identical, mutation-only diff empty) and re-run to green; record command/rc/failing test names/assertion summary/restore proof in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-mutation.txt` — 承载 FR-010, FR-021

**Checkpoint**: US3 独立可测——WG-19 正反夹具、§13 准入投影与既有 WG/SD/VI/并发钉住绿色，变异红后再恢复。

---

## Phase 6: User Story 4 - 纯证据/文档型小包按封闭判据合并，verifier 次数收敛但每包独立校验原则不破 (Priority: P2)

**Goal**: `decomposition-model.md` §13 定义纯证据/文档小包的封闭合并判据与闭白名单，`§15` 保持每包恰一独立 verifier 与 E6 verdict；新守卫以自包含 test-only 确定性模型验证合并/不合并/verdict 失败与 §13/§15 文本。

**Independent Test**: `tests/contract/test_sdd_loop_driver_package_merge.py` 的合并夹具（3 包→1 包、输出枚举、`owned_paths` 并集、verifier 数严格缩小、每包 1 E6 verdict）与白名单外/越界/成环/verdict 失败夹具；既有 VI/SD 测试保持绿。

- [x] T026 [US4] Author `tests/contract/test_sdd_loop_driver_package_merge.py` with a self-contained test-only deterministic `merge_packages()` model (no new runtime script): verify 3 pure evidence/doc packages merge into 1 bounded package with `required_outputs`/`outputs` enumerating all original outputs, `owned_paths` union, `depends_on` union with internal edges removed, verifier dispatch count strictly smaller than original and exactly one fresh-context verifier + E6 verdict covering all criteria/`evidence_refs` per result package; verify no-merge fixtures for any `src/`/`tests/`/`templates/`/`agents/`/`skills/`/`scripts/`/`shared/` write path or `.specify/{shared,skills,agents,scripts,templates}/` write path, WG-09 bounded overflow (`tasks` >8 / `clauses` >40) or `max_turns` outside 1..500 or dependency cycle; verify missing/unreadable/malformed/ambiguous verdict → fail and dependent stays blocked; assert `skills/external/sdd-loop-driver/references/decomposition-model.md` §13/§15 text carries the whitelist, bounded, acyclic, output-enumeration and one-verifier rules — 承载 FR-012, FR-013, FR-019
- [x] T027 [US4] [blockedBy: T026] Red-run the merge guard before editing `skills/external/sdd-loop-driver/references/decomposition-model.md`: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_package_merge.py -q` (expect rc 1 on §13/§15 rule assertions), capture command/rc/failing names/assertion summary in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-red-run.txt` — 承载 FR-012, FR-013, FR-021
- [x] T028 [US4] [blockedBy: T022,T027] Edit `skills/external/sdd-loop-driver/references/decomposition-model.md` §13 (define the pure evidence/doc small-package merge closed whitelist and admissibility: `kind=write`, all normalized `owned_paths` under `.specify/specs/<feature-spec-dir>/` or `docs/` and none under `src/`/`tests/`/`templates/`/`agents/`/`skills/`/`scripts/`/`shared/` or `.specify/{shared,skills,agents,scripts,templates}/`; ≥2 packages; merged `bounded_by` within WG-09 limits (`tasks` ≤8, `clauses` ≤40) and `max_turns` 1..500; acyclic; `required_outputs`/`outputs` enumerate all original outputs, `owned_paths`/`depends_on` union with internal edges removed; otherwise no-merge; driver prompt logic only, no new runtime engine) and §15 (a merged package still gets exactly one isolated fresh-context verifier writing an E6 verdict covering all criteria/outputs; missing/malformed/ambiguous verdict fails; no second verdict location or batch verifier) — 承载 FR-012, FR-013, FR-019
- [x] T029 [US4] [blockedBy: T028] Verify direction 3 merge: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_sdd_loop_driver_package_merge.py tests/contract/test_sdd_loop_driver_wp_coordination.py` and record output in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-guard.txt` — 承载 FR-012, FR-013, FR-021

**Checkpoint**: US4 独立可测——合并/不合并夹具与 §13/§15 文本断言绿色，既有 VI/SD 断言不削弱。

---

## Phase 7: User Story 5 - 定向守卫测试的调用约定统一指向单一 owner，小集显式 `--workers 4` / `--serial` 且全量槽位保持默认并行 (Priority: P1) 🎯 MVP

**Goal**: `efficiency-model.md` §2 新增 `§2.9 定向测试调用约定` 唯一 owner；五个调用面只携带 operative tokens 或 §2.9 指针；drift 守卫与代表性子集读数/变异演练落地；runner 与 086/098 契约/钉住测试零改动。US5 消费 US1 T008 已落在 `stage-prompts.md` 的投影，不再触碰 `stage-prompts.md`。

**Independent Test**: 新守卫 `tests/contract/test_sdd_loop_driver_test_invocation_convention.py` 逐面断言且移除 token/指针即红；086/098 契约与 4 个钉住测试零改动全绿；固定代表性子集默认 vs 显式调用结果集/退出码一致且 worker 数受控。

- [x] T030 [US5] Author direction-4 drift guard `tests/contract/test_sdd_loop_driver_test_invocation_convention.py`: assert `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 contains `§2.9 定向测试调用约定` with operative tokens `--workers 4`, `--serial`, `run-tests.sh --full --names-out`, `SPECKIT_PYTHON`, `--workers <N|auto>` and mapping semantics (single node/file → runner `--serial`; general targeted small set → `--workers 4`; full slots → default parallel without explicit worker flag; no new runner parameters); assert all five caller surfaces (`skills/external/sdd-loop-driver/references/stage-prompts.md` 第②段 + `## Test Budget Blocks`, `skills/internal/implement-feature/SKILL.md` Test runs, `skills/internal/create-tasks/SKILL.md` Tests Are Constitution-Driven/test guidance, `agents/sdd-implement-coordinator.agent.md`, `agents/sdd-implement-executor.agent.md`) carry operative tokens or an explicit §2.9 pointer and no bare interpreter test command; any drift/missing turns a named test red — 承载 FR-015, FR-016, FR-018
- [x] T031 [US5] [blockedBy: T030] Red-run the direction-4 guard before edits: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q` (expect rc 1 on missing §2.9/caller tokens), capture command/rc/failing names/assertion summary in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-red-run.txt` — 承载 FR-018, FR-021
- [x] T032 [P] [US5] [blockedBy: T031] Edit `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 to add `§2.9 定向测试调用约定` as the unique owner: single test node/single test file → `SPECKIT_PYTHON` runner with `--serial`; general targeted small set → `--workers 4`; full slots (implement baseline and review closure) → `run-tests.sh --full --names-out` default parallel without explicit worker flag; runner reality `--workers <N|auto>` default `auto` resolves to `-n <effective> --dist load`, `--serial`, `--full`, `--names-out`, exit codes 0/1/2, no new parameter/config; forbid running the full suite under a targeted name or downgrading full slots — 承载 FR-015, FR-017
- [x] T033 [US5] [blockedBy: T031] Project the convention into the caller surfaces without copying the full mapping: edit `skills/internal/implement-feature/SKILL.md` Test runs section, `skills/internal/create-tasks/SKILL.md` Tests Are Constitution-Driven/test-task guidance, `agents/sdd-implement-coordinator.agent.md` and `agents/sdd-implement-executor.agent.md` Workflow test lines to carry `--workers 4` / `--serial` operative tokens or an explicit §2.9 pointer 指向 `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.9; no bare interpreter commands, no new H2, no new skill/command; do not edit `skills/external/sdd-loop-driver/references/stage-prompts.md` (already projected in T008) — 承载 FR-016, FR-019
- [x] T034 [US5] [blockedBy: T032,T033] Verify direction 4: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_sdd_loop_driver_test_invocation_convention.py tests/contract/test_test_entry_guard.py tests/contract/test_sdd_loop_driver_efficiency.py tests/contract/test_run_tests_runner_contract.py tests/contract/test_suite_tier_contract.py tests/contract/test_parallel_consistency_contract.py tests/contract/test_expression_compatibility.py tests/contract/test_non_regression_070.py`; verify zero diff vs feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` for `scripts/bash/run-tests.sh`, `.specify/specs/086-efficient-test-execution/contracts/runner-contract-086.contract.md`, `.specify/specs/098-suite-speed-optimizations/contracts/tier-selection.contract.md`, `.specify/specs/098-suite-speed-optimizations/contracts/parallel-consistency.contract.md`, and the 4 pinned tests; record outputs in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-guard.txt` — 承载 FR-016, FR-017, FR-021
- [x] T035 [P] [US5] [blockedBy: T032,T033] Record representative subset readings via the only runner entry in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-invocation-readings.txt`: default vs `--workers 4` on `tests/contract/test_reanchoring_contract.py` + `tests/contract/test_sdd_workflow_removed.py` (2 files 8 nodes) and default vs `--serial` on `tests/contract/test_reanchoring_contract.py::test_owner_document_carries_both_concepts_and_the_tiers`; each record carries command, result set, exit code, runner mode worker count (≤4 or serial 1) and elapsed comparison; no absolute time threshold — 承载 FR-018
- [x] T036 [US5] [blockedBy: T034] Direction-4 mutation drill (TI-09): remove `--workers 4` or a `§2.9` pointer from `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.9 or one caller surface, run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_test_invocation_convention.py -q` expecting rc 1 with a named test, restore the exact content (sha256 identical, mutation-only diff empty) and re-run to green; record command/rc/failing test names/assertion summary/restore proof in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-mutation.txt` — 承载 FR-018, FR-021

**Checkpoint**: US5 独立可测——owner/调用面 drift 守卫、086/098 契约与钉住测试、代表性子集读数与变异演练全部绿色。

---

## Phase 8: User Story 6 - 四方向 owner 单一、复用-first、镜像一致、委托保真与范围闭合 (Priority: P2)

**Goal**: 完成方向 3 摘要接线与 docs 指针（不复制规则正文、H2 集合不变），由 `sync-mirrors.py --write` 生成 11 个镜像并 `--check` 零漂移，证明客户端中性/闭集未扩张/无新机制，完成委托逐字与 feature-base 变更集包含性审计。

**Independent Test**: `sync-mirrors.py --check` rc 0 与 11 对 `cmp`；`test_shipped_surface_client_neutrality.py` 零违规且无新 `KNOWN_DEBT`；scope-closure 分类 violation 0、`**Input**` 逐字与无 push/135 隔离确认。

- [x] T037 [US6] [blockedBy: T014,T022,T028,T032,T033] Owner wiring and docs summary pointers: update `docs/reference/skills/sdd-loop-driver.md` only inside existing H2 sections (no new H2; summary/pointers to direction 1/2/3/4 owners; no rule-body copy) and add the direction-3 parallel-admission/merge summary pointer inside existing sections of `skills/external/sdd-loop-driver/SKILL.md` (no new H2; preserve HRs and expression markers; reference 093 fact files read-only) — 承载 FR-014, FR-019, FR-023
- [x] T038 [US6] [blockedBy: T008,T009,T014,T015,T021,T022,T028,T032,T033,T037] Generate mirrors and prove zero drift: run `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver`, `python3 scripts/python/sync-mirrors.py --write --only skills/internal/implement-feature`, `python3 scripts/python/sync-mirrors.py --write --only skills/internal/create-tasks`, and `python3 scripts/python/sync-mirrors.py --write --only agents`; then `python3 scripts/python/sync-mirrors.py --check` (rc 0) and `cmp` each of the 11 touched source↔mirror pairs; confirm `templates/commands/` and per-tool command copies have zero change and `scripts/python/regen-command-copies.py` was not run; record in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us6-mirrors.txt` — 承载 FR-020
- [x] T039 [US6] [blockedBy: T038] Client-neutrality and scope/boundary verification: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_shipped_surface_client_neutrality.py tests/contract/test_non_regression_070.py tests/contract/test_sdd_loop_driver_efficiency.py`; scan shipped roots plus `scripts/` framework source for `BANNED_PATTERNS` (`\b(?:req|requirement)\s+\d{3}\b`, `\bFeature\s+\d{3}\b`, `\.specify/specs/\d{3}-`, `\.specify/features/\d{3}`) and absolute workspace paths/line ID with zero hits; confirm `state-awareness.md` has zero `Feature \d{3}`/`.specify/specs/`, no new `KNOWN_DEBT`, no new skill/command/second store/registry/scheduler/queue/daemon/dependency, 093 facts and closed sets unchanged, `.specify/glossary.md` unchanged, `templates/commands/` and per-tool command copies unchanged, docs H2 set unchanged; record in `.specify/specs/136-sdd-loop-efficiency/test-evidence/us6-neutrality-scope.txt` — 承载 FR-019, FR-020, FR-022, FR-023
- [x] T040 [US6] [blockedBy: T039] Run the combined related guard suite after the serial mirror sync (four new guard modules, modified existing WP/concurrency/hash-host tests, skill/tier/loop-state/recovery/watch/expression/070/efficiency/neutrality/runner pinned tests) via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 <related guard suite paths>` and record output in `.specify/specs/136-sdd-loop-efficiency/test-evidence/guard-suite.txt`; do not run a full suite here (two-slot budget: T004 baseline, closure slot owned by driver/integrator) — 承载 FR-021
- [x] T041 [US6] [blockedBy: T039,T040] Commission fidelity and scope-closure audit: compute the change set from feature base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` (`git diff --name-only a7fce6aaf444f694ac2db22a59942d4a67d8eb2b..HEAD` union `git ls-files --others --exclude-standard`) and classify every path as EAS member / `.specify/specs/136-sdd-loop-efficiency/` evidence class / phase wrap-up record class / violation (violation count 0); verify `**Input**` verbatim (283 chars / 453 bytes / SHA-256 `f7c47ced…2ade`) against `.specify/specs/136-sdd-loop-efficiency/test-evidence/verbatim-check.txt`; run `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>` for staging candidates and record verdicts; confirm no push, no 135-line artifacts, no main-repo dirty files; write `.specify/specs/136-sdd-loop-efficiency/test-evidence/scope-closure.txt` — 承载 FR-001, FR-020, FR-022

**Checkpoint**: US6 独立可测——镜像零漂移、客户端中性零违规、范围闭合 violation 0、相关守卫套件绿色。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: 实跑 quickstart 场景、汇总红跑/变异证据、写完整 `verification.md`、执行最终 Completion Gate 与保护面检查，按记录式硬门在候选树 C 读数后一次 close-out 提交翻转两载体为 `Implemented`。

- [x] T042 [P] [blockedBy: T041] Rehearse the post-implement scenarios of `quickstart.md` (S-1…S-10) through `scripts/bash/run-tests.sh` (`--serial` for single-file guard runs, `--workers 4` for targeted multi-file sets; never bare pytest; no full-suite run here — the closure slot belongs to the driver/integrator), record real outputs and teardown in `.specify/specs/136-sdd-loop-efficiency/notes/quickstart-run.md`, and clean only scratch this task created under `.specify/.tmp/` — 承载 FR-018, FR-021
- [x] T043 [P] [blockedBy: T041] Consolidate red-first evidence into `.specify/specs/136-sdd-loop-efficiency/notes/red-first-evidence.md` using the Verification Vocabulary block grammar (`## Red-run record — <label>` with `red_run_command=`, `red_run_exit_code=`, `red_run_failing_count=`, `red_run_failing_names=`, `red_run_evidence_path=` each exactly once per block) from `test-evidence/us1-red-run.txt`, `test-evidence/us2-red-run.txt`, `test-evidence/us3-red-run.txt`, `test-evidence/us4-red-run.txt`, and `test-evidence/us5-red-run.txt`; consolidate the direction 1/2/4 and WG-19 mutation drill records into `.specify/specs/136-sdd-loop-efficiency/test-evidence/mutation-drills.md` with command/rc/failing test name/sha256 restore proof — 承载 FR-004, FR-008, FR-010, FR-018, FR-021
- [x] T044 [Polish] [blockedBy: T042,T043] Write `.specify/specs/136-sdd-loop-efficiency/verification.md`: SC-001…SC-008 rows with `SC-NNN_status=`/`SC-NNN_value=`/`SC-NNN_note=` and `**Path**: final` for SC-001…SC-005, `supporting` for SC-006…SC-008 (final-path all `pass`; supporting honest readings with the five ladder fields for any non-pass), `deferred_tasks=`, the three-key smoke record (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=` existing and non-empty), one `## Red-run record — ` block per red-first test set (five keys exactly once each), mutation drill records, RS-001…RS-007 joint acceptance rows (`RS-NNN_joint_acceptance=` with evidence pointers; RS-001…RS-004 in-scope and RS-005…RS-007 signed-contract), Completion Gate readings GATE-1…GATE-6, and `## Recorded bounds（记录式硬门；115 规则）` carrying `HARD_GATE_BASE_SHA=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` and `HARD_GATE_END_SHA=<candidate close-out tree commit>` (set in T047) — 承载 FR-021, FR-022
- [x] T045 [Polish] [blockedBy: T044] Final Completion Gate re-validation on the current tree: run GATE-1 related guard suite with `--names-out` and `LC_ALL=C comm -13 .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt <current>` empty; GATE-2 `python3 scripts/python/sync-mirrors.py --check` rc 0 plus `cmp` of all 11 touched pairs; GATE-3 task-row state grep (0 open); GATE-4 final-path SC pass and smoke record in `verification.md`; GATE-5 red-run awk/grep record validation; GATE-6 gitignore check-ignore/classify readings; record every command/output/verdict in `.specify/specs/136-sdd-loop-efficiency/verification.md` § Completion Gate readings — 承载 FR-021, FR-022
- [x] T046 [Polish] [blockedBy: T045] Final protected-surface and gitignore check: confirm `git diff --stat 6f839cd11 -- .specify/specs/136-sdd-loop-efficiency/plan.md .specify/specs/136-sdd-loop-efficiency/research.md .specify/specs/136-sdd-loop-efficiency/data-model.md .specify/specs/136-sdd-loop-efficiency/contracts .specify/specs/136-sdd-loop-efficiency/quickstart.md .specify/specs/136-sdd-loop-efficiency/feature-ref.md` is empty, `.specify/specs/136-sdd-loop-efficiency/requirements.md` unchanged, `templates/commands/` and per-tool command copies unchanged, `.specify/glossary.md` unchanged, no 135-line artifacts, no main-repo dirty files (especially `.specify/trigger/index.json`), `journal.md` not staged, and no push; run `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>` for the candidate set and record in `.specify/specs/136-sdd-loop-efficiency/test-evidence/final-surface-check.txt` — 承载 FR-020, FR-022
- [x] T047 [Polish] [blockedBy: T046] Record-based hard gate close-out: with all task rows `[X]` and every implement product final, commit the candidate close-out tree C (`git status --porcelain` empty) while both carriers still read `Planned`; run `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --repo . --feature-detail .specify/features/136-sdd-loop-efficiency.md --json-out .specify/specs/136-sdd-loop-efficiency/test-evidence/closure-verdict.json` (require exit 0, `verdict=accept`, `claimed_status=Planned`, all final-path criteria pass); write `.specify/specs/136-sdd-loop-efficiency/test-evidence/stage-evidence-index.md` with stage rows plus identity rows `CLOSURE_READING_COMMIT=<C sha>`, `CLOSURE_READING_TREE_STATE=candidate-close-out-tree`, `CLOSURE_READING_AT=<ISO-8601 Z>`; set `HARD_GATE_END_SHA=<C sha>` in `verification.md`; in the single implement close-out commit (including payload and identity rows) flip both `.specify/features/136-sdd-loop-efficiency.md` and `.specify/features.md` 136 row/header `Planned → Implemented` (`Total Features` 128 unchanged) and record the closure reading; driver U4 later rewrites `HARD_GATE_END_SHA` to the close-out commit and reruns `tests/contract/test_closure_hard_gate.py` on `base..end` — 承载 FR-021, FR-022

**Checkpoint**: 全部任务闭合、verification.md 完整、记录式硬门 `verdict=accept` 且两载体同步为 `Implemented`。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1, T001–T004)**: no dependencies; four rows write disjoint paths and may run in parallel; T004 is the only implement-start full-suite baseline slot (E2).
- **Foundational (Phase 2, T005)**: runs after Setup; read-only closed-set/runner fact baseline blocks all user-story edits.
- **User Stories (Phase 3–8)**: all depend on Setup + Foundational.
  - US1 (T006–T011, P1) starts first; US2 (T012–T017, P1) is file-disjoint from US1 and may run in parallel with it.
  - US3 (T018–T025, P1) edits `decomposition-model.md`/`dispatch-recipes.md` after US1 T009, so it depends on T009; its other files are disjoint from US2.
  - US4 (T026–T029, P2) edits `decomposition-model.md` §13/§15 after US3 T022, so it depends on T022; it is otherwise disjoint from US2/US5.
  - US5 (T030–T036, P1) depends on US1 T008 for the stage-prompts projection it guards; its owned files are disjoint from US2/US3/US4.
  - US6 (T037–T041, P2) is the serial cross-cutting integration after US1–US5 source edits (T037 docs/SKILL pointers → T038 mirror sync → T039 neutrality/scope → T040 related guard suite → T041 fidelity/scope-closure audit).
- **Polish (Phase 9, T042–T047)**: depends on all stories; T042–T043 parallel (disjoint evidence files), then T044 → T045 → T046 → T047 sequential; T047 is the single close-out commit flipping both lifecycle carriers.

### User Story Dependencies

- **US1 (P1)**: independent after Foundational; lands both direction-1 rules and the direction-4 stage-prompts projection (same task as SHA-256 re-pin) so no story ends with a broken hash window.
- **US2 (P1)**: independent after Foundational; shares only read-only references with other stories; edits `SKILL.md` before US6's summary-pointer task T037.
- **US3 (P1)**: depends on US1's pointer edits (`decomposition-model.md`, `dispatch-recipes.md`) and on T009; otherwise independent.
- **US4 (P2)**: depends on US3's `decomposition-model.md` §12/§13/§15 edit (T022); merge guard itself is a self-contained test-only model.
- **US5 (P1)**: depends on US1 T008's `stage-prompts.md` projection; never edits `stage-prompts.md` again; otherwise independent.
- **US6 (P2)**: depends on all four direction stories; serial mirror and scope closure.

### Within Each User Story

- Tests MUST be authored/updated and FAIL before the corresponding implementation edit (red-run record in the task's `test-evidence/usN-red-run.txt`); then implementation, then green verification, then mutation drill where required (US1 PD-07, US2 CB-13, US3 WG-19, US5 TI-09).
- Verify each story's red→green transition before moving on; mirror parity is verified only after the serial mirror sync T038 (no story edits `.specify/` mirrors).

### Parallel Opportunities

- Phase 1: T001, T002, T003, T004 are `[P]` (disjoint write targets).
- US1: T008 then T009 run in order after T007 (T009 points at the file T008 edits).
- US2: T014 then T015 run in order after T013 (T014 points at the file T015 edits).
- US3: T018 and T019 are `[P]`; T022 and T023 are `[P]` after T020/T009 (different files; T022 owns the shared decomposition/dispatch pointers).
- US5: T032 then T033 run in order after T031 (T033 points at the file T032 edits); T035 is `[P]` after implementation.
- Polish: T042 and T043 are `[P]` (different evidence files).
- Cross-package parallel set after Setup + Foundational: PKG-A (US1) + PKG-B (US2); after PKG-A: PKG-C (US3) and PKG-E (US5) (PKG-B continues if still running); after PKG-C: PKG-D (US4) may run alongside PKG-B/PKG-E. PKG-F onwards are serial.

---

## Write-Package Partition (advisory; driver implement may follow)

*All package owned paths are file-disjoint for any pair marked parallelizable (`write_isolation=worktree`, existing Recipe 7 / worktree-per-write-line). Each package stays within the bounded ceiling of 16 work items (not a count claim). Evidence sinks are package-specific so parallel packages never append to one shared file; T043/T044 consolidate them later.*

| Package | T range | owned_paths | Depends on | Parallel / isolation |
|---------|---------|-------------|------------|----------------------|
| PKG-0 Setup+Foundational | T001–T005 | `.specify/specs/136-sdd-loop-efficiency/notes/pre-change-measurements.md`, `.specify/specs/136-sdd-loop-efficiency/coverage-baseline.txt`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/coverage-accounting.txt`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/verbatim-check-implement.txt`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/baseline-slot.txt`, `.specify/specs/136-sdd-loop-efficiency/baseline-failed.txt`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/closed-set-baseline.txt` | — | serial barrier before stories (T001–T004 may run as one worktree package; T005 after them) |
| PKG-A US1 | T006–T011 | `skills/external/sdd-loop-driver/references/stage-prompts.md`, `skills/external/sdd-loop-driver/references/dispatch-recipes.md`, `skills/external/sdd-loop-driver/references/decomposition-model.md`, `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py`, `tests/integration/test_skill_delegation_postprocessing.py`, `tests/contract/test_skill_delegation_owner_contract.py`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us1-red-run.txt`, `us1-hash-repin.txt`, `us1-guard.txt`, `us1-mutation.txt` | PKG-0 | parallel with PKG-B (`write_isolation=worktree`); predecessor of PKG-C and PKG-E |
| PKG-B US2 | T012–T017 | `skills/external/sdd-loop-driver/references/state-awareness.md`, `skills/external/sdd-loop-driver/SKILL.md`, `tests/contract/test_sdd_loop_driver_context_budget.py`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us2-red-run.txt`, `us2-guard.txt`, `us2-mutation.txt` | PKG-0 | parallel with PKG-A, and with PKG-C/PKG-E/PKG-D afterwards until done (`write_isolation=worktree`) |
| PKG-C US3 | T018–T025 | `skills/external/sdd-loop-driver/scripts/wp-gate.py`, `skills/external/sdd-loop-driver/references/decomposition-model.md`, `skills/external/sdd-loop-driver/references/dispatch-recipes.md`, `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`, `tests/unit/test_wp_gate.py`, `tests/contract/test_sdd_loop_driver_wp_gate.py`, `tests/contract/test_sdd_loop_driver_wp_coordination.py`, `tests/contract/test_concurrency_high_order.py`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us3-red-run.txt`, `us3-guard.txt`, `us3-mutation.txt` | PKG-A (shared `decomposition-model.md`/`dispatch-recipes.md` via T009) | parallel with PKG-B and PKG-E after PKG-A (`write_isolation=worktree`); predecessor of PKG-D |
| PKG-D US4 | T026–T029 | `tests/contract/test_sdd_loop_driver_package_merge.py`, `skills/external/sdd-loop-driver/references/decomposition-model.md`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us4-red-run.txt`, `us4-guard.txt` | PKG-C (`decomposition-model.md` T022) | parallel with PKG-B/PKG-E after PKG-C (`write_isolation=worktree`) |
| PKG-E US5 | T030–T036 | `skills/external/sdd-loop-driver/references/efficiency-model.md`, `skills/internal/implement-feature/SKILL.md`, `skills/internal/create-tasks/SKILL.md`, `agents/sdd-implement-coordinator.agent.md`, `agents/sdd-implement-executor.agent.md`, `tests/contract/test_sdd_loop_driver_test_invocation_convention.py`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us5-red-run.txt`, `us5-guard.txt`, `us5-invocation-readings.txt`, `us5-mutation.txt` | PKG-A (T008 `stage-prompts.md` projection) | parallel with PKG-B/PKG-C/PKG-D (`write_isolation=worktree`) |
| PKG-F US6 | T037–T041 | `docs/reference/skills/sdd-loop-driver.md`, `skills/external/sdd-loop-driver/SKILL.md`, `.specify/skills/sdd-loop-driver/` mirrors (7 files), `.specify/skills/internal/implement-feature/SKILL.md`, `.specify/skills/internal/create-tasks/SKILL.md`, `.specify/agents/templates/sdd-implement-coordinator.agent.md`, `.specify/agents/templates/sdd-implement-executor.agent.md`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/us6-mirrors.txt`, `us6-neutrality-scope.txt`, `guard-suite.txt`, `scope-closure.txt` | PKG-A, PKG-B, PKG-C, PKG-D, PKG-E | serial (shared `sync-mirrors.py` step and `SKILL.md` overlap with PKG-B) |
| PKG-G Polish | T042–T046 | `.specify/specs/136-sdd-loop-efficiency/notes/quickstart-run.md`, `.specify/specs/136-sdd-loop-efficiency/notes/red-first-evidence.md`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/mutation-drills.md`, `.specify/specs/136-sdd-loop-efficiency/verification.md`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/final-surface-check.txt` | PKG-F | serial (verification; T042–T043 may run as one worktree pair) |
| PKG-H Close-out | T047 | `.specify/features/136-sdd-loop-efficiency.md`, `.specify/features.md`, `.specify/specs/136-sdd-loop-efficiency/verification.md`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/closure-verdict.json`, `.specify/specs/136-sdd-loop-efficiency/test-evidence/stage-evidence-index.md` | PKG-G | serial only (lifecycle flip and closure reading identity in one commit) |

- **Shared-file serial chains (never parallel)**: `decomposition-model.md` T009 → T022 → T028; `dispatch-recipes.md` T009 → T022; `SKILL.md` T014 → T037; `stage-prompts.md` T008 only (read-only by US5 guard); `verification.md` T044 → T045 → T046 → T047; `.specify/features.md` / `.specify/features/136-sdd-loop-efficiency.md` T047 only; `sync-mirrors.py --write` T038 only after all source edits.
- **Parallel markers**: PKG-A ↔ PKG-B; PKG-B ↔ PKG-C after PKG-A; PKG-B/PKG-E/PKG-C pairwise disjoint; PKG-D after PKG-C may parallel with PKG-B/PKG-E. Each parallel package uses `write_isolation=worktree`; integration through the existing queue, then PKG-F serial.

---

## Implementation Strategy

### MVP First

**MVP scope rule**: multiple P1 user stories (US1, US2, US3, US5) each have an independently testable checkpoint and are the MVP scope; US5 consumes US1's T008 stage-prompts projection, while US4 (P2 merge) and US6 (P2 fidelity/scope closure) follow. Deliver in this order:

1. Complete PKG-0 (Setup + Foundational): baseline measurements, coverage baseline, commission verbatim, E2 full baseline, closed-set fact baseline.
2. Complete PKG-A and PKG-B (US1 + US2; file-disjoint, may run in parallel) — direction 1 prompt discipline + direction 2 context budget.
3. Complete PKG-C (US3) and PKG-E (US5) after PKG-A (disjoint, may run in parallel) — direction 3 parallel admission/WG-19 + direction 4 invocation convention; then PKG-D (US4) after PKG-C — merge rules/guard.
4. Complete PKG-F (US6) serially: docs/SKILL pointers, `sync-mirrors.py --write` + `--check`, neutrality/scope guards, combined related guard suite, fidelity/scope-closure audit.
5. Complete PKG-G (Polish) and PKG-H (close-out): quickstart rehearsal, red-run/mutation evidence consolidation, `verification.md`, final GATE-1…GATE-6 readings, protected-surface check, then candidate tree C reading (`closure-acceptance-check.py` → `verdict=accept`) and the single close-out commit flipping both carriers to `Implemented`.

### Incremental Delivery

- Each user story phase ends with an independent checkpoint (guard green + red/mutation evidence where required); do not start a downstream serial chain until the shared-file predecessor is `[X]`.
- The only full-suite runs are the implement-start baseline (T004) and the post-review closure slot owned by the driver/integrator; intermediate verification uses `targeted-set-v1` with the convention from `efficiency-model.md` §2.9 (not yet available until T032; earlier stages follow `--serial` for single-file/`--workers 4` for targeted sets as stated in each row).

---

## Notes

- [P] tasks = different files, no dependencies; [USn] labels map only to the six `requirements.md` stories; every row is single-line with a repo-relative path.
- **Label correction disclosure**: the dispatch prompt's compressed “US1…US4 = four directions” conflicts with `requirements.md` (six user stories: US1 direction 1, US2 direction 2, US3 direction 3/WG-19, US4 direction 3 merge, US5 direction 4, US6 fidelity/scope closure). This tasks.md follows the authoritative requirements numbering and maps the four new guard modules to US1 (`stage_prompt_discipline`), US2 (`context_budget`), US4 (`package_merge`), and US5 (`test_invocation_convention`); WG-19/§13 tests live in US3.
- **Stage-prompts single-window edit**: T008 edits direction-1 discipline lines and the direction-4 projection in one task and re-pins both SHA-256 hosts in the same task; US5 only adds §2.9/other caller surfaces without touching `stage-prompts.md`.
- **Plan constraint**: plan-owned artifacts (`plan.md`, `data-model.md`, `contracts/`, `quickstart.md`, `research.md`, `feature-ref.md`) are read-only in this phase (zero touch; `PLAN-EDIT:` only if a minor fix becomes unavoidable); `requirements.md` stays read-only.
- **Worktree hygiene**: do not touch 135-line worktree/state spine/journal/tmp, other lines' worktrees, or main-repo dirty files (especially `.specify/trigger/index.json`); `journal.md` is an untracked observer file and MUST NOT be staged/committed; never push.
- **Test budget**: baseline slot T004 only (`--full --names-out`), intermediate targeted sets only, closure slot belongs to the driver/integrator; all test commands go through `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/bin/python3` (no bare pytest), `--serial` for single-test/single-file and `--workers 4` for general targeted sets.
- **Mirror generation**: `scripts/python/sync-mirrors.py --write` is the only writer for `.specify/` mirrors (T038); never hand-edit mirrors; `templates/commands/` and per-tool copies are untouched and `regen-command-copies.py` is not run.
- **Environment**: no external environment dependency (local repo, CPython ≥3.8 stdlib, existing runner, local git CLI); no Environment Prerequisites section.
