# Tasks: Loop-State Recovery（循环状态恢复 — 补齐 Feature 065 的 065b/065c 剩余切片）

**Requirement ID**: 133
**Requirement Key**: `133-loop-state-recovery`
**Branch**: `133-loop-state-recovery`
**Related Feature**: Feature 065 SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）— Status `Planned`；绑定裁定（2026-12-18 clarify）：本规格作为 Feature 065 剩余切片 065b/065c 演化规格，不新建 Feature 133 行/详情
**Input**: Design documents from `.specify/specs/133-loop-state-recovery/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 70 clauses C-01…C-70), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `2aecb274f`（Expected Artifact Set standard 27 成员；Mirror Obligations 4 source rows + 1 no-mirror row；Fact Impact Sweep affected 1 个测试函数 / 5 行）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` § Core Principles IV：Write or update tests BEFORE implementing new behavior；Pure functions/utilities MUST have unit tests；Critical flows MUST have automated regression coverage；Integration/contract tests MUST cover cross-service communication and external APIs）要求先写或先更新测试再实现；本特性交付可执行引擎行为与结构守卫，不属 template-only 豁免；新增 unit/contract×2/integration 四模块经唯一入口 `scripts/bash/run-tests.sh` 运行并先红后绿，红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录，红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US1…US6 对应 requirements.md 六条用户故事，P1 → P2）；每条故事先 Tests（先红）→ Implementation → Verification。共享状态脊层落 Foundational；双语 owner 文档与镜像在 US5；既有钉值更新、变异演练、失败名基线与范围收口在 US6 / Polish。

## Definition of Done (DoD)

- DoD-1: 所有任务行 `[X]`（无 `[ ]` / `[>]`；如有 `[~]`，理由记录在 `.specify/specs/133-loop-state-recovery/verification.md` 的 `deferred_tasks=`）
- DoD-2: `skills/external/sdd-loop-driver/scripts/loop-state.py` 实现 065b（`heartbeat-stalled` / `lifecycle-spine-violation`、`check-spine` 只读校验器、快照读取适配）与 065c（`recover` 默认 dry-run / `--apply` 落盘、封闭动作集与结果封闭集、salvage 门、隔离、上送件、恢复记录、同线锁、幂等）；信封 `schema_version=1` 仅追加字段；退出码阶梯 0/1/2 不与 watcher 10–16 混用
- DoD-3: 4 份契约的 70 条款（C-01…C-70）逐条由任务行 `[green:]` 认领且互不重复；`account-clause-coverage.py` 报 claimed clauses 70、FR 20/20、uncovered-beyond-baseline 0
- DoD-4: 4 个新增测试模块（`tests/unit/test_loop_state_spine_recovery.py`、`tests/contract/test_loop_state_check_spine_contract.py`、`tests/contract/test_loop_state_recovery_contract.py`、`tests/integration/test_loop_state_recovery_matrix.py`）经唯一入口 `scripts/bash/run-tests.sh` 先红后绿并最终全绿；既有 `tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope` 单点更新为已实现行为断言并披露，其它既有断言零削弱；三项变异演练各转红至少一条具名测试；全量套件相对冻结基线零新增失败
- DoD-5: 框架源 `skills/external/sdd-loop-driver/` 四处编辑（`scripts/loop-state.py`、`references/state-awareness.md`、`SKILL.md`、`references/stage-prompts.md` 最小指针）经 `scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` 投影，`--check --only skills/external/sdd-loop-driver` 零漂移且四对 `cmp` 字节一致；`docs/reference/skills/sdd-loop-driver.md` 同步更新；`references/watch-model.md`、`watch-target.sh`、`line-registry.py` 零改动
- DoD-6: 文档取值与代码一致：`references/state-awareness.md` 成文两类形态、`check-spine` 规则与违规码指针、恢复动作/锁/隔离/上送件/恢复记录字段与生命周期/watchbeat，保留 §Derived Mapping 与 §Stage Artifact Map 原样，且客户端中性（shipped roots 不出现 `Feature NNN` 或框架 spec 路径形态）
- DoD-7: `.specify/specs/133-loop-state-recovery/verification.md` 以 `SC-001`…`SC-010` 逐条记录状态/命令/输出/证据（final-path SC-001…SC-007 为 `pass`）并含三键 smoke 记录、五项红跑记录块与 mutation drill 记录；范围闭合审计 violation 0
- DoD-8: Feature 065 状态仍为 `Planned`（终态推进归 implement/review/seal）；`.specify/features/065-loop-interruption-recovery.md` 与 `.specify/features.md` 065 行同步；无 Feature 133 行/详情；不 push、不自动 kill/merge/删除证据/worktree

**DoD Status**: pending

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py tests/unit/test_loop_state_engine.py --names-out <current>` and `LC_ALL=C comm -13 <baseline> <current>` is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each of the four touched source/mirror pairs (`skills/external/sdd-loop-driver/scripts/loop-state.py`, `skills/external/sdd-loop-driver/references/state-awareness.md`, `skills/external/sdd-loop-driver/SKILL.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`)
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/133-loop-state-recovery/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/133-loop-state-recovery/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005 / SC-006 / SC-007) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/133-loop-state-recovery/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/133-loop-state-recovery/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/133-loop-state-recovery/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/133-loop-state-recovery/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/133-loop-state-recovery/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/133-loop-state-recovery/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/133-loop-state-recovery/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/133-loop-state-recovery/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/133-loop-state-recovery/verification.md`; then RUN→READ: confirm the names/count agreement (or the `none reported:` sentinel with its basis) and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（F-1…F-5，同一钉值测试函数 5 行）+ `### Expected Artifact Set` 的 27 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/133-loop-state-recovery/plan.md` | verify | T001, T052 | plan 阶段已落盘（`2aecb274f`）；基线/约束消费 |
| 2 | expected-artifact | `.specify/specs/133-loop-state-recovery/research.md` | verify | T001 | M-01…M-10 / R-01…R-16 设计输入 |
| 3 | expected-artifact | `.specify/specs/133-loop-state-recovery/data-model.md` | verify | T001, T004, T010 | E-01…E-12 / I-01…I-13 / V-01…V-20 驱动夹具与断言 |
| 4 | expected-artifact | `.specify/specs/133-loop-state-recovery/quickstart.md` | verify | T050, T051 | S-2…S-10 场景实录 |
| 5 | expected-artifact | `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md` | verify | T010, T011, T012, T013, T014, T015, T016, T017 | C-01…C-16 绿点分区 |
| 6 | expected-artifact | `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md` | verify | T018, T019, T020, T021, T022, T023, T024, T025, T026, T028, T029, T030, T031 | C-17…C-48 绿点分区 |
| 7 | expected-artifact | `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md` | verify | T006, T007, T008, T034, T035, T038, T039 | C-49…C-57 绿点分区 |
| 8 | expected-artifact | `.specify/specs/133-loop-state-recovery/contracts/compatibility-and-tests.contract.md` | verify | T039, T040, T041, T042, T043, T044, T045, T046, T047, T048, T049 | C-58…C-70 绿点分区 |
| 9 | expected-artifact | `.specify/specs/133-loop-state-recovery/feature-ref.md` | verify | T001, T049 | 绑定 / FR→条款 / SC→证据 / 镜像映射 |
| 10 | expected-artifact | `.specify/specs/133-loop-state-recovery/tasks.md` | produce | T052 | 本任务清单；GATE-3 开放行闭合检查 |
| 11 | expected-artifact | `.specify/specs/133-loop-state-recovery/verification.md` | produce | T045, T051, T052 | 红跑记录、mutation drill、SC 状态、smoke 记录、门读数 |
| 12 | expected-artifact | `skills/external/sdd-loop-driver/scripts/loop-state.py` | update | T005, T007, T008, T012, T013, T014, T015, T016, T020, T021, T022, T023, T024, T025, T028, T029, T030, T031 | 框架源：065b/065c 单文件扩展 |
| 13 | expected-artifact | `.specify/skills/sdd-loop-driver/scripts/loop-state.py` | update | T037, T043 | 镜像（`sync-mirrors.py --write` 生成） |
| 14 | expected-artifact | `skills/external/sdd-loop-driver/references/state-awareness.md` | update | T035 | 框架源：owner reference |
| 15 | expected-artifact | `.specify/skills/sdd-loop-driver/references/state-awareness.md` | update | T037, T043 | 镜像 |
| 16 | expected-artifact | `skills/external/sdd-loop-driver/SKILL.md` | update | T034 | 框架源：Hard Requirements + References |
| 17 | expected-artifact | `.specify/skills/sdd-loop-driver/SKILL.md` | update | T037, T043 | 镜像 |
| 18 | expected-artifact | `skills/external/sdd-loop-driver/references/stage-prompts.md` | update | T036 | 框架源：最小指针增补 |
| 19 | expected-artifact | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | update | T037, T043 | 镜像 |
| 20 | expected-artifact | `docs/reference/skills/sdd-loop-driver.md` | update | T036 | 文档页（无镜像） |
| 21 | expected-artifact | `tests/unit/test_loop_state_spine_recovery.py` | produce | T004, T006, T010, T027 | 新 unit 守卫（校验矩阵/形态/阶梯/纯逻辑） |
| 22 | expected-artifact | `tests/contract/test_loop_state_check_spine_contract.py` | produce | T011 | 新 contract 守卫（check-spine CLI/信封/退出码/身份/out） |
| 23 | expected-artifact | `tests/contract/test_loop_state_recovery_contract.py` | produce | T018, T033, T039 | 新 contract 守卫（recover 信封/旗标/零写/help/文档与镜像 pin） |
| 24 | expected-artifact | `tests/integration/test_loop_state_recovery_matrix.py` | produce | T019, T027 | 新 integration 守卫（resume/retry/stop/watch/锁/并发/幂等/回归） |
| 25 | expected-artifact | `tests/contract/test_loop_state_contract.py` | update | T041 | 仅 C-61 钉值更新并披露 |
| 26 | expected-artifact | `.specify/features/065-loop-interruption-recovery.md` | update | T049 | Feature 065 详情实现记录（状态保持 Planned） |
| 27 | expected-artifact | `.specify/features.md` | update | T049 | 索引 065 行 Last Updated 与 header |
| 28 | affected-pinned-test | `tests/contract/test_loop_state_contract.py:152`（`not-implemented-in-065a` expected re-pin, F-1） | execute re-pin | T041 | 拒绝期望替换为已实现行为断言（C-61） |
| 29 | affected-pinned-test | `tests/contract/test_loop_state_contract.py:141`（`065b` owner parametrization, F-2） | execute re-pin | T041 | 删除 refusal 参数化（C-61） |
| 30 | affected-pinned-test | `tests/contract/test_loop_state_contract.py:141`（`065c` owner parametrization, F-3） | execute re-pin | T041 | 删除 refusal 参数化（C-61） |
| 31 | affected-pinned-test | `tests/contract/test_loop_state_contract.py:138,141`（`check-spine` refusal wording/param, F-4） | execute re-pin | T041 | 注释与参数化改为已实现行为（C-61） |
| 32 | affected-pinned-test | `tests/contract/test_loop_state_contract.py:138,146,155`（`refusal` wording/exit/message, F-5） | execute re-pin | T041 | 退出码与信封断言改为已实现行为（C-61） |

- **Fact Impact Sweep**: F-6…F-14 为零命中或 coincidental（无重新钉值）；唯一 affected 是 `tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope`（F-1…F-5，同一函数 5 行），由 T041 单点更新并披露。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行（含文件路径），任务 ID 顺序执行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用 `[blockedBy: T001,T002]` 形态的标签（括号形态归模板 § Format）；故事标签 `[USn]` 仅出现于用户故事阶段行（Setup / Foundational / Polish 为零）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest 唯一入口 + 本地 git CLI + 本地 watcher），故无 Environment Prerequisites 节。读法与写面：框架源 `skills/external/sdd-loop-driver/` 是唯一编辑面；`.specify/skills/sdd-loop-driver/` 是生成镜像（禁止手改）；规格产物与证据在 `.specify/specs/133-loop-state-recovery/`。

## Premise Verification (generation-time measurements, 2026-12-18)

```text
$ wc -l skills/external/sdd-loop-driver/scripts/loop-state.py skills/external/sdd-loop-driver/references/state-awareness.md skills/external/sdd-loop-driver/SKILL.md skills/external/sdd-loop-driver/references/stage-prompts.md docs/reference/skills/sdd-loop-driver.md
  3262 skills/external/sdd-loop-driver/scripts/loop-state.py
   171 skills/external/sdd-loop-driver/references/state-awareness.md
   291 skills/external/sdd-loop-driver/SKILL.md
   491 skills/external/sdd-loop-driver/references/stage-prompts.md
   145 docs/reference/skills/sdd-loop-driver.md
  4360 total
$ for f in tests/unit/test_loop_state_engine.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py; do printf '%s %s lines %s def_test\n' $f $(wc -l < $f) $(grep -c '^def test_' $f); done
tests/unit/test_loop_state_engine.py 1619 lines 58 def_test
tests/contract/test_loop_state_contract.py 751 lines 21 def_test
tests/contract/test_sdd_loop_driver_skill.py 660 lines 26 def_test
$ for f in tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py; do test -e "$f" && echo "exists $f" || echo "absent $f"; done
absent tests/unit/test_loop_state_spine_recovery.py
absent tests/contract/test_loop_state_check_spine_contract.py
absent tests/contract/test_loop_state_recovery_contract.py
absent tests/integration/test_loop_state_recovery_matrix.py
$ grep -cE '^- \*\*C-[0-9]+\*\*:' .specify/specs/133-loop-state-recovery/contracts/*.md
.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md:16
.specify/specs/133-loop-state-recovery/contracts/compatibility-and-tests.contract.md:13
.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:9
.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:32
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/133-loop-state-recovery/requirements.md
20
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/133-loop-state-recovery/requirements.md
10
$ python3 --version && git --version
Python 3.11.11
git version 2.43.5
$ python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver
scope --only: skills/external/sdd-loop-driver
ok    skills/external/ == .specify/skills/ (35 files, byte-identical)
rc=0
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:133-loop-state-recovery
unit_id: spec:133-loop-state-recovery
flow_class: execution
flow_type: -
source: declaration
rc=0
$ grep -n 'def test_not_implemented_action_refusal_envelope' tests/contract/test_loop_state_contract.py
142:def test_not_implemented_action_refusal_envelope(action, owner, tmp_path):
$ ls .specify/specs/133-loop-state-recovery/
checklists checkpoints contracts data-model.md feature-ref.md journal.md plan.md quickstart.md requirements.md research.md test-evidence
```

**Measured premises & traps**：
- 契约条款合计 70 = 16 + 32 + 9 + 13（定义行 `^- **C-NN**:`）；naive 变体 `grep -ohE 'C-[0-9]{2}' contracts/*.md | wc -l` 会落入散文引用（plan-gates 实测口径以 `clause_extract.py` 为准，70 条连续 C-01…C-70）。
- 任务行数 52（红线 ≤160；FR=20 ≤120）；naive 变体 `grep -oE 'T[0-9]{3}' | wc -l` 会落入 `blockedBy` 引用与正文提及，不作为分母。
- 既有测试计数为 `^def test_` 定义数（58 / 21 / 26）；参数化展开后的 case 数更多，故不以 case 数为分母。
- 四个新测试模块在当前树均 `absent`（implement 交付面，pre-analyze 的 missing-path advisory 属预期）；镜像基线 `35 files, byte-identical`（判据是「相对该基线无新增漂移」）。
- 当前 `test_loop_state_contract.py` 为 751 行 / 21 个 `def test_`，钉值测试在第 142 行（参数化覆盖 `recover`/`check-spine` 两个 action），与 plan Fact Impact Sweep 的 F-1…F-5 行号一致。

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 冻结改前测量与条款覆盖基线，确认委托原文；三行写目标互不相交。

- [ ] T001 [P] Capture pre-change measurements into `.specify/specs/133-loop-state-recovery/notes/pre-change-measurements.md` (create the `notes/` directory in the same trip): record date + command + real output for `wc -l` over `skills/external/sdd-loop-driver/scripts/loop-state.py`, `skills/external/sdd-loop-driver/references/state-awareness.md`, `skills/external/sdd-loop-driver/SKILL.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`, `docs/reference/skills/sdd-loop-driver.md` (3262 / 171 / 291 / 491 / 145); `def test_` counts for `tests/unit/test_loop_state_engine.py`, `tests/contract/test_loop_state_contract.py`, `tests/contract/test_sdd_loop_driver_skill.py` (58 / 21 / 26); absence of the four new test modules; `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` baseline (35 files byte-identical, rc 0); `python3 --version` / `git --version` (3.11.11 / 2.43.5); `git status --short`; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer only) — 承载 FR-016、FR-018
- [ ] T002 [P] Freeze clause coverage baseline `.specify/specs/133-loop-state-recovery/coverage-baseline.txt`: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/133-loop-state-recovery --freeze > .specify/specs/133-loop-state-recovery/coverage-baseline.txt` (read-only engine; corpus excludes this spec; verify header starts with `# coverage-baseline:` and names `excluding 133-loop-state-recovery`); then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/133-loop-state-recovery` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/133-loop-state-recovery/test-evidence/coverage-accounting.txt` (expected at claim time: claimed clauses 70, FR 20/20, uncovered beyond baseline 0) — 承载 FR-018
- [ ] T003 [P] Re-verify the commission Input verbatim against the dispatch brief §1.1: compare the two original strings (`和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.` and the follow-up selection sentence) as character-level substrings against `.specify/specs/133-loop-state-recovery/requirements.md` `**Input**` and record the comparison in `.specify/specs/133-loop-state-recovery/test-evidence/verbatim-check-implement.txt`; requirements.md stays read-only unless the comparison fails (then repair only the `**Input**` quote in place) — 承载 FR-001

**Checkpoint**: 改前测量、覆盖基线与委托逐字检查已落盘。

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 交付全部用户故事共同依赖的状态脊共享层——严格解析核心、前缀读取适配、`thresholds.window` 透出与 fence 保留的原子写入助手。先红后绿。

**⚠️ CRITICAL**: 本阶段 T004 的红跑必须先于 T005 的任何引擎编辑；共享层完成前用户故事测试不得转绿。

- [ ] T004 Red-first author the shared spine-layer tests in `tests/unit/test_loop_state_spine_recovery.py` (+ pytest `pytestmark = pytest.mark.unit`, deterministic `tmp_path` fixtures): prefixed `spine_*` keys stripped into snapshot fields with unprefixed legacy fallback and prefix priority (C-16); legacy spine (no fence) still evaluates with `schema=legacy`; `thresholds.window` exposed from watcher `--help` Defaults (no second constant); strict parser rejects malformed line / duplicate key / empty value / bare `state:` / non-`spine_` key; atomic fence-preserving write helper keeps prose byte-identical (temp file + fsync + `os.replace`), appends `spine_schema: v1` fenced segment when fence missing, preserves unknown `spine_*` keys; run via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py` and record the red run (command + output + exit) in `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-002、FR-013、FR-016
- [ ] T005 [blockedBy: T004] Implement the shared state-spine layer in `skills/external/sdd-loop-driver/scripts/loop-state.py` (Python ≥3.8 stdlib only): strict machine-segment parser core returning ordered violations; snapshot `read_spine` prefix-strip adapter (prefix wins, unprefixed fallback, legacy tolerated without failure); `resolve_thresholds()` appends `window` from `watcher_defaults_from_help()`; atomic fence-preserving writer helper (same-dir temp + flush + fsync + `os.replace`, prose byte preservation, append fenced segment with `spine_schema: v1` when missing, preserve unknown `spine_*` keys, strip conflicting `spine_last_verdict: DONE` when setting `retrying`/`stalled`); no change to existing snapshot field semantics — 承载 FR-002、FR-013、FR-016

**Checkpoint**: 共享状态脊层经 T004 红跑 → T005 实现 → 单测绿；US1 可开始。

---

## Phase 3: User Story 1 - 剩余两类中断形态被确定性识别并接入动作裁决 (Priority: P1) 🎯 MVP

**Goal**: 快照能识别 `heartbeat-stalled`（警告型，保持 `RUNNING`，不改写动作阶梯）与 `lifecycle-spine-violation`（证据缺口，落 `stop`）；`interruptions[]` 按 I1–I8 固定序全部列出；动作阶梯在 `watch` 之后、DONE/`verify` 之前插入 lifecycle 行。

**Independent Test**: 以夹具分别构造「pid 存在 + 心跳过期 + 无退出记录」与「`spine_state=running` + 无存活进程/新鲜心跳/新鲜 watchbeat + 无终态证据」，运行 `snapshot` 断言 `interruptions[]`（含 `detector=065b`）、`loop_state` 与 `recovery_action`；逆样本（心跳新鲜 / 无 pid / 有退出记录；任一存活证据）不触发；既有六类形态对照回归。

### Tests for User Story 1 (MANDATORY) ⚠️

- [ ] T006 [US1] [blockedBy: T005] Red-first extend `tests/unit/test_loop_state_spine_recovery.py` with the three named tests: `test_heartbeat_stalled_warning_and_inverse_samples` (pid present + heartbeat `fresh is False` + no exit record → `heartbeat-stalled` with pid/heartbeat evidence, `loop_state` stays `RUNNING`, never `STALLED`/`TIMEOUT`; inverse samples: fresh heartbeat / no pid / exit record; unknown threshold `fresh=null` does not fire), `test_lifecycle_spine_violation_and_exclusions` (`spine_state=running` + no live pid/fresh heartbeat/fresh watchbeat + (no terminal evidence or recorded `spine_last_verdict != RUNNING`) → violation suggesting `stalled`/`reentry-required`; any live evidence excludes; `pid_dead` is NOT excluded), `test_interruption_order_i1_i8_and_ladder_insertion` (I1–I8 fixed order with all matching forms listed; lifecycle `stop` inserted after `watch` row / before DONE-`verify`; live-process heartbeat-stalled still `watch`; `FORMS_065B` vocabulary; multi-form full-set adjudication); run via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py` and record red run in `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-004、FR-005
- [ ] T007 [US1] [blockedBy: T006] Implement the closed eight-form vocabulary mechanics and `heartbeat-stalled` detector (I4, warning type) in `skills/external/sdd-loop-driver/scripts/loop-state.py`: keep `FORMS_065A`, add `FORMS_065B = ["heartbeat-stalled", "lifecycle-spine-violation"]` emitted with `detector="065b"`; order `interruptions[]` by I1–I8 (`unwatched` → `dead-no-exit-record` → `deadline-overrun-live` → `heartbeat-stalled` → `artifacts-without-completion` → `stale-signal` → `lifecycle-spine-violation` → `remote-unreachable`); heartbeat predicate = non-stale pid signal present + non-stale heartbeat `fresh is False` + no exit record; evidence pid + heartbeat; must NOT change `loop_state` (stays RUNNING) and must NOT rewrite the 065a action ladder — 承载 FR-004 [green: contracts/interruption-forms.contract.md#C-49] [green: contracts/interruption-forms.contract.md#C-50]
- [ ] T008 [US1] [blockedBy: T007] Implement the `lifecycle-spine-violation` detector (I7) and the action-ladder insertion in `skills/external/sdd-loop-driver/scripts/loop-state.py`: predicate = `spine_state == "running"` and no live evidence (`pid_alive is not True` and `heartbeat_fresh is not True` and `watchbeat_fresh is not True`) and (no terminal evidence (no exit record and no last-line sentinel) or recorded `spine_last_verdict` present and != `RUNNING`); evidence spine/watchbeat/pid pointers; detail suggests `stalled` or `reentry-required`, never fabricates completion/`DONE`; do not exclude `pid_dead`; insert `lifecycle-spine-violation ⇒ stop (reason=lifecycle-spine-violation)` after the `watch` ladder row and before the DONE/`verify` rows; consume full form set once (`heartbeat-stalled` adds no ladder row; existing 065a candidate rules unchanged) — 承载 FR-005 [green: contracts/interruption-forms.contract.md#C-51] [green: contracts/interruption-forms.contract.md#C-52]

### Implementation for User Story 1

- [ ] T009 [US1] [blockedBy: T008] Verify US1 via the unique test entry: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py` and confirm the three named tests are green (positive/inverse samples, exclusions, I1–I8 order, ladder insertion, live-process `heartbeat-stalled` still `watch`) plus the T004 shared-layer tests remain green; record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us1-interruptions.txt` — 承载 FR-004、FR-005

**Checkpoint**: US1 可独立验收——两类形态被确定性识别且动作裁决符合固定阶梯，065a 六类形态行为不变。

---

## Phase 4: User Story 2 - 状态脊机读段与生命周期规则可被 `check-spine` 确定性校验 (Priority: P1) 🎯 MVP

**Goal**: `loop-state.py --action check-spine` 以严格解析器校验状态脊 fenced 机读段（fence 恰一对、唯一 `spine_` 前缀键、`spine_schema: v1`、封闭状态与逐状态必填、salvage 一致性、状态/判定一致性、`--repo` 可读时的分支/基线身份），输出 `schema_version=1` 信封与 23 码封闭违规表，退出码 0/1/2，全程只读（唯一写路径 `--out` 受 realpath 边界约束）。

**Independent Test**: 构造合法状态脊与逐条违规矩阵（缺 fence、schema 非 v1、重复键、裸 `state:`、非 `spine_` 键、空值、非法枚举、逐状态缺字段、salvage 不一致、状态/判定矛盾、身份不符、不可读输入），分别运行 `--action check-spine` 断言退出码、`result` 与 `violations[]`（`code`/`field`/`detail`）；验证 `--out` 落在 state dir/repo 内 exit 2 且不留文件、legacy 脊在 check-spine 被拒而在 snapshot 降级求值。

### Tests for User Story 2 (MANDATORY) ⚠️

- [ ] T010 [US2] [blockedBy: T005] Red-first extend `tests/unit/test_loop_state_spine_recovery.py` with the check-spine validation matrix: legal `spine_schema: v1` segment passes with zero violations; one fixture per violation class with distinguishable `code` / `field` / `detail` — missing fence (`machine-segment-missing`), malformed fence order (`malformed-fence`, no crash), unknown schema (`schema-unsupported`), `malformed-line`, `duplicate-key`, `bare-state-key`, `non-spine-key`, `empty-value`, `state-missing` / `invalid-state` / `invalid-stage`, `invalid-integer` / `negative-attempt` / `invalid-epoch` / `invalid-verdict` / `invalid-evidence`, per-state `missing-required-field`, `retrying` `invalid-attempt`, `incomplete-salvage` / `unexpected-salvage-fields`, `verdict-state-conflict`, and unknown `spine_*` keys retained without violations; violation ordering C-03→C-10; record red run in `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-002、FR-003
- [ ] T011 [US2] [blockedBy: T010] Red-first author `tests/contract/test_loop_state_check_spine_contract.py` (`pytestmark = pytest.mark.contract`): CLI boundary and exit ladder 0/1/2 (pass / violation / unreadable required input exit 2 without guessed pass envelope); envelope `schema_version=1` fields (`action="check-spine"`, `applied=false`, `result=pass|failed`, `steps=[]`, `reason=valid|spine-invalid`, `violations[]` each exactly `code`/`field`/`detail`, `spine_path`); closed 23-code table names verbatim (each code pinned once); `--out` realpath boundary (state dir / repo inside → exit 2 and no file left; legal target atomic and byte-identical to stdout); identity checks in a temp git repo (`branch-mismatch`, `base-commit-mismatch` for unresolvable/non-ancestor base; skipped when `--repo` absent/unreadable); read-only mtime/content audit; legacy spine split (check-spine rejects with `machine-segment-missing` exit 1 while snapshot degrades `schema=legacy`; neither rewrites); record red run into `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-002、FR-003

### Implementation for User Story 2

- [ ] T012 [US2] [blockedBy: T011] Implement the `check-spine` CLI entry, required-input resolution, read-only boundary and `--out` realpath protection in `skills/external/sdd-loop-driver/scripts/loop-state.py`: required input = readable spine (explicit `--spine` or Registry entry by `--line-id`, existing resolution priority); missing/unreadable input exits 2 naming the input; read-only everywhere (no spine write/fix/migrate, no mtime change, no git write, no signal, no lock, no four-piece write); the only write path is explicit `--out` resolved via realpath against resolved `state_dir`/`repo` (inside either → exit 2, no file left; legal target = same-dir temp + atomic replace, content byte-identical to stdout; stdout always prints envelope) — 承载 FR-003 [green: contracts/check-spine.contract.md#C-01] [green: contracts/check-spine.contract.md#C-02]
- [ ] T013 [US2] [blockedBy: T012] Implement the strict machine-segment parser and validation rules C-03…C-09 in `skills/external/sdd-loop-driver/scripts/loop-state.py` (independent strict parser, not the lenient snapshot reader): fence counting (`begin`/`end` count != 1 → single `machine-segment-missing` field `spine_schema`; end before begin → `malformed-fence` without exception); line rules (blank/`#` ignored; non `key: value` → `malformed-line` field null; duplicate key → once; bare `state` → `bare-state-key`; non-`spine_` → `non-spine-key`; empty value → `empty-value`); `spine_schema` must be `v1` else `schema-unsupported`; `spine_state` required closed set (`state-missing`/`invalid-state`); `spine_stage` in the eight known stages (`invalid-stage`); type rules (`spine_attempt` non-negative int, epoch positive int, `spine_last_verdict` in watcher verdict set, `spine_evidence` csv list with at least one non-empty pointer); per-state required fields incl. `retrying` attempt > 0 (`invalid-attempt`); salvage consistency (`incomplete-salvage`, `unexpected-salvage-fields`); verdict/state consistency (`verdict-state-conflict`); preserve unknown `spine_*` keys, no violation — 承载 FR-002 [green: contracts/check-spine.contract.md#C-03] [green: contracts/check-spine.contract.md#C-04] [green: contracts/check-spine.contract.md#C-05] [green: contracts/check-spine.contract.md#C-06] [green: contracts/check-spine.contract.md#C-07] [green: contracts/check-spine.contract.md#C-08] [green: contracts/check-spine.contract.md#C-09]
- [ ] T014 [US2] [blockedBy: T013] Implement the identity checks (`spine_branch` / `spine_stage_base_commit`) in `skills/external/sdd-loop-driver/scripts/loop-state.py`: only when `--repo` resolves to an existing readable directory and the key is present; `spine_branch` vs `git rev-parse --abbrev-ref HEAD` mismatch/empty/failed → `branch-mismatch` field `spine_branch`; `spine_stage_base_commit` via `git rev-parse --verify <ref>^{commit}` and `git merge-base --is-ancestor <ref> HEAD` failures → `base-commit-mismatch` field `spine_stage_base_commit`; git failures must not crash — 承载 FR-003 [green: contracts/check-spine.contract.md#C-10]
- [ ] T015 [US2] [blockedBy: T014] Implement the `check-spine` envelope, closed 23-code violation table, rule-order output and exit ladder in `skills/external/sdd-loop-driver/scripts/loop-state.py`: `schema_version=1`, `action="check-spine"`, `applied=false`, `result=pass|failed`, `steps=[]`, `reason=valid|spine-invalid`, `violations[]` (exactly `code`/`field`/`detail`, ordered C-03→C-10), `spine_path`; violations==[] → exit 0; any violation → exit 1; unreadable required input/usage → exit 2 without guessed pass envelope; must not reuse watcher 10–16 codes; self-test must cover at least one pass fixture and per-code violation fixtures and `check-spine` leaves the old refusal path; `--self-test` output line shape and summary line stay unchanged; add `do_check_spine` into the action dispatch — 承载 FR-003 [green: contracts/check-spine.contract.md#C-11] [green: contracts/check-spine.contract.md#C-12] [green: contracts/check-spine.contract.md#C-13] [green: contracts/check-spine.contract.md#C-14]
- [ ] T016 [US2] [blockedBy: T015] Update `--self-test` in `skills/external/sdd-loop-driver/scripts/loop-state.py` for `check-spine`: remove `check-spine` from `REFUSAL_OWNER` refusal loop/test expectations while keeping `REFUSAL_OWNER` as an empty-mapping compatibility seam if needed; add a check-spine pass fixture and one fixture per violation code (23 distinguishable assertions); keep `ok <name>` / `FAIL <name> — <detail>` / final `SELF-TEST: N passed, M failed` and exit-code semantics — 承载 FR-018 [green: contracts/check-spine.contract.md#C-15]
- [ ] T017 [US2] [blockedBy: T016] Verify the snapshot reading adaptation and legacy split: run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_check_spine_contract.py`, see `tests/unit/test_loop_state_spine_recovery.py` and confirm prefix-strip + unprefixed fallback + prefix priority, `thresholds.window` appended from watcher `--help`, legacy snapshot degrade vs check-spine reject, and read-only/`--out`/identity contract tests are green; record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us2-check-spine.txt` — 承载 FR-002、FR-003、FR-016 [green: contracts/check-spine.contract.md#C-16]

**Checkpoint**: US2 可独立验收——合法/违规状态脊矩阵、身份校验、退出码与 `--out` 边界全部可判定，且快照读取适配不破坏 065a 行为。

---

## Phase 5: User Story 3 - `recover` 恢复程序按封闭动作集执行，默认 dry-run、`--apply` 才落盘 (Priority: P1)

**Goal**: `loop-state.py --action recover` 复用快照裁决（`none/watch/verify/resume/retry/stop` 恰好一个），输出 `schema_version=1` 信封与结果封闭集 `dry-run|applied|already-applied|locked|refused|failed`；默认 dry-run 零写零锁；`--apply` 才落盘；六旗标 `--apply`/`--salvage`/`--evidence`/`--window`/`--lock-wait`/`--break-lock` 合法性矩阵 exit 2；`resume` 只按显式路径提交阶段归属文件（implement 例外改写 `retry`）；salvage 显式门先写 `spine_salvage*` 再提交；`retry` 原子隔离旧载体（不删除、部分失败可见）；`stop` 先写 `stalled` 脊再生成唯一上送件（`process_action=none`、不杀进程）；`watch` 只刷新 watchbeat；`verify`/`none` 零写。

**Independent Test**: 对「产物齐备仅缺提交」「产物齐备无哨兵（salvage 前/后）」「旧 status/pid 污染」「达到重试上限/终态停线」「活进程 TIMEOUT」「watch/verify/none」夹具分别运行 dry-run 与 `--apply`，核对动作、提交路径集合、隔离目录、计数、上送件与幂等重跑结果；并断言旗标误用 exit 2、无 run 身份拒绝、信封字段与 `result` 封闭集。

### Tests for User Story 3 (MANDATORY) ⚠️

- [ ] T018 [US3] [blockedBy: T005] Red-first author `tests/contract/test_loop_state_recovery_contract.py` (`pytestmark = pytest.mark.contract`): recover envelope fields (`schema_version=1`, `operation="recover"`, `action`, `applied`, `result` closed set, `steps[]`, `reason`, `detail{}`, `requires_salvage`, `requires_explicit_decision`, `decision{}`, `line_id`, `run_id`, `stage`, `spine_path`, `state_dir`, `moved[]`, `remaining[]`) and exit ladder 0/1/2; flags legality matrix exit 2 (`--apply`/`--salvage`/`--evidence`/`--window`/`--lock-wait`/`--break-lock` on `snapshot`/`check-spine`, `--lock-wait` negative/non-numeric, `--window` non-positive, `--salvage` without `--evidence`, `--evidence` without `--salvage`, `--break-lock` without `--apply`, `--window` on non-watch action); dry-run zero write / zero commit / zero move / zero lock with same `action`/`reason`/`steps[]`; no-run-identity (`missing`/empty/`run-unknown`) refused exit 1 for both dry-run and `--apply`; `verify`/`none` `--apply` → `already-applied`, `applied=false`, zero write; `watch` refresh / fresh same run+stage `already-applied` / unknown window `refused(window-unknown)` exit 1; record red run into `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-007、FR-012
- [ ] T019 [US3] [blockedBy: T018] Red-first author `tests/integration/test_loop_state_recovery_matrix.py` part 1 (temp git repo + state-dir fixtures, explicit `-c user.email`/`-c user.name`): `resume` explicit-path commit set / refusals (out-of-scope, absolute, `..`, unmerged entries, conflicts, no partial commit) / no-change no empty commit / implement uncommitted code rewrites to `retry(implement-code-uncommitted)`; salvage gate (`retry(salvage-not-recorded)` without valid salvage; `--salvage --evidence` locatable → `resume(salvage-accepted)` writes spine before commit; non-locatable refused exit 1; `ANOMALY:` last line excluded exit 2); `retry` isolation dir `<attempt>-<run-id>-<epoch>` (next suffix, zero deletion, missing carrier ok, pending write, all-move-success increments attempt + `spine_state: retrying`, partial failure `failed` exit 1 + `moved[]`/`remaining[]` no increment, repeat `already-applied`); `stop` handoff four elements + `derived=true` + intermediates + 2–3 dispositions + watcher snapshot fields + `process_action=none`, no signal/zero delete/zero worktree removal, `requires_explicit_decision` for live TIMEOUT & stale-unisolated, repeat `already-applied` or rebuild missing handoff; `watch`/`verify`/`none` zero-write matrix; missing/unknown evidence stays missing/unknown; record red run — 承载 FR-008、FR-009、FR-010、FR-011、FR-012

### Implementation for User Story 3

- [ ] T020 [US3] [blockedBy: T019] Implement the `recover` CLI surface, flag applicability, envelope and shared evaluation in `skills/external/sdd-loop-driver/scripts/loop-state.py`: add the six flags to parser, `_SIG_DECLARED` and `--help` (sorted like existing form; undeclared options incl. after `--` non-zero); recover-only flag legality (exit 2 on misuse per C-17) with negatives; evaluate via same-script `--action snapshot` subprocess (same interpreter, forwarding path/threshold flags) parsed as single JSON envelope, failure exit 2; output envelope fields per C-19; `result` closed set and mutual exclusion per C-23; exit ladder 0/1/2; default dry-run zero write/zero lock and identical `steps[]`; reject missing/empty/`run-unknown` run identity for dry-run and `--apply` (`refused` reason `no-run-identity` exit 1, never write placeholder); `do_recover` wired into action dispatch — 承载 FR-007 [green: contracts/recovery-program.contract.md#C-17] [green: contracts/recovery-program.contract.md#C-18] [green: contracts/recovery-program.contract.md#C-19] [green: contracts/recovery-program.contract.md#C-20] [green: contracts/recovery-program.contract.md#C-21] [green: contracts/recovery-program.contract.md#C-22] [green: contracts/recovery-program.contract.md#C-23]
- [ ] T021 [US3] [blockedBy: T020] Implement the zero-write actions `none` / `verify` / `watch` in `skills/external/sdd-loop-driver/scripts/loop-state.py`: `none` only for `reason=not-dispatched`, no write/lock/commit/move, `--apply` → `already-applied` applied=false exit 0; `verify` zero write/lock/commit even with `--apply`, `result=already-applied` applied=false exit 0, `steps[]` states `loop_state=DONE` is a completion candidate and hands control back to U4; `watch --apply` only refreshes `<state-dir>/watchbeat-<line>-<stage>` as single-line `run=<run_id> stage=<stage> window=<int> at=<epoch> event=watch-return` (atomic replace, no spine write/record/attempt/commit), fresh same run+stage marker → `already-applied`, window = explicit `--window` → snapshot `thresholds.window` (no built-in constant), both absent → `refused` reason `window-unknown` exit 1, dry-run reports plan only — 承载 FR-012 [green: contracts/recovery-program.contract.md#C-24] [green: contracts/recovery-program.contract.md#C-25] [green: contracts/recovery-program.contract.md#C-26]
- [ ] T022 [US3] [blockedBy: T021] Implement `resume` commit scope, refusal atomicity and implement special case in `skills/external/sdd-loop-driver/scripts/loop-state.py`: candidates from snapshot `uncommitted_artifacts` (relative to `spec_dir`), each verified inside the stage Stage Artifact Map (`artifacts[]` ∪ `owned_paths[]`; directory artifacts expand to their git-reported uncommitted existing files); reject absolute / `..` / out-of-stage / unmerged entries (`git ls-files -u` non-empty) / unresolved conflicts / unresolved repo or spec_dir → whole action `refused` exit 1 with zero partial commit (all pre-checks before any add/commit); commit via `git add -- <explicit repo-relative paths>` then `git commit -m "docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)" -- <same paths>` (attempt missing = literal `unknown`); no uncommitted stage files and no conflict → no empty commit, only recovery record + hand back to U4; `stage=implement`: read-only `git status --porcelain -- <IMPLEMENT_CODE_PATHSPEC>` non-empty → rewrite action to `retry` reason `implement-code-uncommitted` detail.rewritten_from=resume (code/test paths never auto-committed) — 承载 FR-008 [green: contracts/recovery-program.contract.md#C-27] [green: contracts/recovery-program.contract.md#C-28] [green: contracts/recovery-program.contract.md#C-29]
- [ ] T023 [US3] [blockedBy: T022] Implement the salvage gate and `resume` idempotency in `skills/external/sdd-loop-driver/scripts/loop-state.py`: artifacts complete without last-line sentinel and without a complete recorded salvage (spine has `spine_salvage: accepted` + non-empty `spine_salvage_evidence` + non-empty `spine_salvage_at`) → action `retry` reason `salvage-not-recorded`, `requires_salvage=true`; `--salvage --evidence <ref>...` legal only when decision is `resume`, or `retry` with reason `salvage-not-recorded` and last non-empty log line NOT `ANOMALY:` (reclassify to `resume` reason `salvage-accepted`, `requires_salvage=false`); other actions (incl. `ANOMALY:` last line) with `--salvage` → exit 2; evidence locatable per absolute or relative `spec_dir`/`repo` (at least one locatable passes; all refs written into `spine_salvage_evidence` csv; none → `refused` reason `salvage-evidence-not-locatable` exit 1 on dry-run and `--apply`); `--apply` writes `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` (ISO-8601 UTC) in the first pending write before commit; same-run applied `resume` repeat → `already-applied` applied=false exit 0 without second commit/spine write/lock — 承载 FR-009 [green: contracts/recovery-program.contract.md#C-30] [green: contracts/recovery-program.contract.md#C-31]
- [ ] T024 [US3] [blockedBy: T023] Implement `retry` isolation in `skills/external/sdd-loop-driver/scripts/loop-state.py`: carriers = `status` / `pid` / `heartbeat` / `hook-event-<stage>.json` / `watchbeat` (never log/spec artifacts/worktree); isolation dir `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/` (`attempt` = current before increment, missing = 0; `epoch` = UTC seconds; name conflict → `-1`, `-2`… unique suffix, never overwrite); per-file `os.replace` atomic move; missing carrier not an error; unattributed legacy carriers isolated as suspicious (`legacy-stale`); deletion count always 0; `--apply` first writes recovery record `pending` (no increment, no `retrying`), then moves; only when all planned moves succeed write `spine_state: retrying`, `spine_attempt: <attempt+1>`, `spine_retry_reason`, `spine_evidence` and backfill `applied`; any move failure → `result=failed` exit 1, `moved[]`/`remaining[]`, `spine_recovery_failed_step`, no increment (moved files not rolled back/deleted); never self-dispatches; repeat after applied same run → `already-applied` exit 0 without second isolation/increment — 承载 FR-010 [green: contracts/recovery-program.contract.md#C-32] [green: contracts/recovery-program.contract.md#C-33]
- [ ] T025 [US3] [blockedBy: T024] Implement `stop` in `skills/external/sdd-loop-driver/scripts/loop-state.py`: `--apply` first writes spine `spine_state: stalled` + `spine_stall_reason` + `spine_evidence` + `spine_stage` + recovery record `pending`, then generates one handoff `handoff-<line>-<epoch>.md` in `<state-dir>` (name conflict → unique suffix, one per event, never overwrite) containing four elements (what was found / why it is heavy with deterministic cause class `derived=true` / locatable intermediates (spine, four-piece pointers, watchbeat, artifacts, commits) / 2–3 optional dispositions) and watcher snapshot fields (`verdict`/`pid`/`heartbeat`/`rc`/`reason`/`grace_expired`, unavailable = `null`) plus `process_action=none`; then backfill `spine_recovery_result=applied` and `spine_handoff_path`; `stop` is success exit 0, handoff/spine write failure → `failed` exit 1; never send signals, delete evidence/logs, remove worktree or push; `requires_explicit_decision` true iff `action=stop` and (`loop_state=TIMEOUT` and `pid_alive is True`, or `reason=stale-unisolated`); `grace_expired` computed from spine deadline + parsed `deadline_grace` + now else `null`; repeat stop: spine already `stalled` + applied + handoff file exists → `already-applied` exit 0, handoff missing → rebuild and return `applied` — 承载 FR-011 [green: contracts/recovery-program.contract.md#C-34] [green: contracts/recovery-program.contract.md#C-35]
- [ ] T026 [US3] [blockedBy: T025] Verify US3 via the unique test entry: run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_recovery_contract.py`, see `tests/integration/test_loop_state_recovery_matrix.py` and confirm envelope/flags/dry-run/zero-write/resume/salvage/retry/stop/watch readings are green (the lock/concurrency rows added by US4 remain red until T029); verify the `requires_salvage` matrix (`true` only for `retry` + `salvage-not-recorded` + no complete salvage record, `false` after reclassification and on other actions); record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us3-recover.txt` — 承载 FR-007、FR-008、FR-009、FR-010、FR-011、FR-012、FR-014 [green: contracts/recovery-program.contract.md#C-36]

**Checkpoint**: US3 可独立验收——六动作裁决、dry-run 零写、salvage 门、隔离、上送件与幂等重跑均有夹具读数。

---

## Phase 6: User Story 4 - 同线恢复有独立原子锁，先写后动且幂等可重入 (Priority: P1)

**Goal**: 需要写入的 `--apply` 取同线原子锁 `<state-dir>/recover-<line>.lock`（`O_CREAT|O_EXCL` + holder JSON），有界等待后 `locked` exit 1；stale lock 不自动清理，仅 `--break-lock` 移入 `attempts/lock-<epoch>-<line>/`；持锁重估动作漂移 `refused(action-changed)`；两线并发互不干扰；状态脊写入原子且 fence 外散文逐字节保留；恢复记录先写 `pending` 再动、完成回填 `applied`、失败留 `failed` 与失败步骤；幂等可重入。

**Independent Test**: 构造锁持有/竞争/陈旧锁/`--break-lock`/评估后动作漂移（`action-changed`）/两线并发/重复执行夹具，断言 `result` 取值、退出码、文件系统与状态脊读数；校验 `spine_recovery_*` 字段齐全且通过 `check-spine`；校验散文逐字节保留。

### Tests for User Story 4 (MANDATORY) ⚠️

- [ ] T027 [US4] [blockedBy: T026] Red-first extend the guards: add pure-helper unit tests in `tests/unit/test_loop_state_spine_recovery.py` (isolation dir naming next free suffix, lock holder JSON keys, release-only-own-lock, prose byte preservation) and integration tests in `tests/integration/test_loop_state_recovery_matrix.py` (lock contention → `locked` exit 1 + `detail.holder`; stale lock not auto-cleared; `--break-lock` moves lock into `<state-dir>/attempts/lock-<epoch>-<line>/` and never unlinks; `action-changed` refusal with no side effects; two-line concurrent `recover --apply` isolation with no shared aggregate; atomic write no-half-write/prose diff; `pending → applied/failed` record; failed record visible; recover `--out` realpath boundary; repeat-execution idempotency); run via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` and record red run in `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-013、FR-014、FR-015

### Implementation for User Story 4

- [ ] T028 [US4] [blockedBy: T027] Implement the recovery record spine keys and atomic spine write in `skills/external/sdd-loop-driver/scripts/loop-state.py`: write only `spine_` prefixed keys — `spine_recovery_action` (`resume`/`retry`/`stop`), `spine_recovery_result` (`pending`/`applied`/`failed`), `spine_recovery_at` (ISO-8601 UTC), `spine_recovery_run_id`, `spine_recovery_attempt`, `spine_recovery_reason`, optional `spine_recovery_failed_step` and `spine_handoff_path`; never bare `state:`; `watch`/`verify`/`none` write no recovery record; for `resume`/`retry`/`stop` `--apply` first write `pending` then execute side effects then backfill `applied` on success or `failed` + failed step on failure; `resume --salvage` first write also writes `spine_salvage: accepted`/`spine_salvage_evidence`/`spine_salvage_at` before commit; `stop` first write also includes stalled state fields; write path = same-dir temp + flush + fsync + `os.replace`; prose outside fence byte-identical; missing fence appends fenced segment with `spine_schema: v1`; unknown `spine_*` preserved; setting `retrying`/`stalled` removes conflicting `spine_last_verdict: DONE` line; result passes `check-spine` — 承载 FR-013 [green: contracts/recovery-program.contract.md#C-37] [green: contracts/recovery-program.contract.md#C-38]
- [ ] T029 [US4] [blockedBy: T028] Implement the same-line recovery lock, post-lock re-evaluation and multi-line isolation in `skills/external/sdd-loop-driver/scripts/loop-state.py`: every writing `--apply` (`watch`/`resume`/`retry`/`stop`) acquires `<state-dir>/recover-<line>.lock` with `O_CREAT|O_EXCL` (0644) and JSON holder `pid`/`start`/`run_id`/`at`/`action`/`stage`; on contention poll bounded `--lock-wait` (default 2.0s) then `result=locked` exit 1 with `detail.holder` (raw holder JSON; unreadable → `{"path":..,"unreadable":true}`); `locked` strictly distinct from `already-applied`; stale lock never auto-cleared; explicit `--break-lock` (with `--apply`) moves old lock via `os.replace` into `<state-dir>/attempts/lock-<epoch>-<line>/` (unique dir) then retries, never unlink; re-evaluate snapshot after lock and if `recovery_action` changed → `refused` reason `action-changed` exit 1 `detail.current_action` no side effects, release own lock; release only own lock (pid/start/run_id match, else keep); dry-run never locks; `verify`/`none` short-circuit before lock; input refusals (no run identity, unlocatable salvage evidence, window unknown) never lock; per-call only own line_id paths/lock, no manifest/batch/shared aggregate (two-line concurrency safe) — 承载 FR-015 [green: contracts/recovery-program.contract.md#C-39] [green: contracts/recovery-program.contract.md#C-40] [green: contracts/recovery-program.contract.md#C-41]
- [ ] T030 [US4] [blockedBy: T029] Implement failure visibility, no-fabrication, idempotent re-entry, recover `--out` and `steps[]` semantics in `skills/external/sdd-loop-driver/scripts/loop-state.py`: any failure step (stage/commit, partial move, spine write, handoff write) → `result=failed` exit 1 `applied=false` `detail.failed_step`; backfill `spine_recovery_result=failed` + `spine_recovery_failed_step` when spine writable; `retry` also reports `moved[]`/`remaining[]`; failure never masked by `already-applied` and never auto-retried; missing stays `missing`, unknown stays `unknown`, undecidable branches go `stop` with reason (never guess `resume`); idempotency = `spine_recovery_result=applied` + same action + same run_id (`stop` also requires handoff file exists); `pending`/`failed` does not short-circuit re-entry; idempotency short-circuit only on `--apply`; recover `--out` reuses realpath boundary (inside state dir/repo → exit 2, no file left; legal target atomic, identical to stdout); `steps[]` semantics: deterministic ordered plan strings per action (`none` = `[]`; `verify` = hand back to U4 zero-write step; `watch` = refresh watchbeat step; `resume` = optional salvage record + explicit-path commit + recovery record steps; `retry` = isolate carriers + write `retrying`/increment attempt steps; `stop` = write stalled spine + write handoff + record recovery decision steps) with dry-run and `--apply` emitting the same plan and `detail` carrying execution data — 承载 FR-014 [green: contracts/recovery-program.contract.md#C-42] [green: contracts/recovery-program.contract.md#C-43] [green: contracts/recovery-program.contract.md#C-44] [green: contracts/recovery-program.contract.md#C-45] [green: contracts/recovery-program.contract.md#C-46] — 承载 FR-014
- [ ] T031 [US4] [blockedBy: T030] Implement the `stale-unisolated` ladder row and the closed reason vocabulary in `skills/external/sdd-loop-driver/scripts/loop-state.py`: insert before the watch row (after evidence-gap / remote-unreachable): `stale_signals` non-empty and state dir unresolved / non-existent / not writable → `stop` reason `stale-unisolated`, preconditions state unisolatable reason, `requires_explicit_decision=true`; writable state dir keeps stale signals isolatable (065a behavior unchanged); snapshot `reason` vocabulary closed (existing list + new `stale-unisolated` / `lifecycle-spine-violation`; recover result reasons `no-run-identity` / `window-unknown` / `action-changed` / `salvage-evidence-not-locatable` / `implement-code-uncommitted` / `missing-context`); no out-of-vocabulary reason emitted — 承载 FR-007、FR-015、FR-016 [green: contracts/recovery-program.contract.md#C-47] [green: contracts/recovery-program.contract.md#C-48]
- [ ] T032 [US4] [blockedBy: T031] Verify US4 via the unique test entry: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/integration/test_loop_state_recovery_matrix.py` and confirm lock contention/`--break-lock`/`action-changed`/two-line concurrency/atomic write/prose diff/failed-record/idempotency tests are green; verify written spines pass `check-spine`; record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us4-locks.txt` — 承载 FR-013、FR-014、FR-015

**Checkpoint**: US4 可独立验收——锁、陈旧锁隔离、动作漂移拒绝、先写后动、失败可见与幂等重入全部有夹具读数。

---

## Phase 7: User Story 5 - 驱动者生命周期规则、owner reference 与文档接线可定位 (Priority: P2)

**Goal**: `SKILL.md` Hard Requirements 写入四条驱动者生命周期规则与 `check-spine` 调用点、`recover` 默认 dry-run/`--apply` 纪律；`references/state-awareness.md` 成文两类形态、`check-spine` 规则与违规码指针、恢复动作/锁/隔离/上送件/恢复记录字段与 watchbeat 写读契约；`docs/reference/skills/sdd-loop-driver.md` 更新为实际能力；`stage-prompts.md` 仅最小指针；框架源经 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 投影并 `--check` 零漂移。

**Independent Test**: 检查 `SKILL.md` Hard Requirements、`references/state-awareness.md` 与 `docs/reference/skills/sdd-loop-driver.md` 的章节/规则句可定位且指向正确 owner；运行 `sync-mirrors.py --write --only skills/external/sdd-loop-driver` 与 `--check --only skills/external/sdd-loop-driver` 断言零漂移、四对 `cmp` 字节一致。

### Tests for User Story 5 (MANDATORY) ⚠️

- [ ] T033 [US5] [blockedBy: T032] Red-first extend `tests/contract/test_loop_state_recovery_contract.py` with doc/owner-reference/mirror pins: `SKILL.md` Hard Requirements carry lifecycle rules (a) U2 dispatch + first U3 listen in the same driver turn, (b) before ending a session write spine `stalled` or `reentry-required` with stage/attempt/last verdict/evidence and report explicitly, (c) watchbeat write obligation `event=watch-window`/`watch-return` proves driver presence only, (d) `check-spine` before each U2 dispatch and before writing `stalled` (non-zero blocks and is recorded), plus `recover` default dry-run/`--apply` discipline, and point to `references/state-awareness.md`; `references/state-awareness.md` sections for the two new forms, `check-spine` rules pointer, recovery actions/closed sets/lock/isolation/handoff/recovery record fields, lifecycle & watchbeat, entry table without refusal rows, no "065b 保留/065c 承接" notes; `docs/reference/skills/sdd-loop-driver.md` no structured-refusal wording + owner reference pointer; `references/watch-model.md` contains no recovery rules; `state-awareness.md` client-neutral (no `Feature NNN` / framework spec path forms) and §Derived Mapping + §Stage Artifact Map preserved verbatim; mirror parity via `sync-mirrors.py --check --only skills/external/sdd-loop-driver`; record red run into `.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md` — 承载 FR-006、FR-017、FR-019

### Implementation for User Story 5

- [ ] T034 [US5] [blockedBy: T033] Update `skills/external/sdd-loop-driver/SKILL.md`: Hard Requirements gain the four driver lifecycle rules — (a) U2 dispatch and the first U3 watch window MUST start in the same driver turn (dispatch without listening is a lifecycle violation); (b) before deliberately ending a session the driver MUST write the state spine `stalled` or `reentry-required` (stage, attempts, last verdict, evidence pointers) and report it explicitly (silent exit is not a legal output); (c) the driver writes the watchbeat marker at each U3 window start (`event=watch-window`) and on window return (`event=watch-return`), which proves driver presence only and never decides completion/liveness; (d) `check-spine` runs before every U2 dispatch and before writing `stalled`, non-zero blocks the action and is recorded in the spine — plus `recover` default dry-run / explicit `--apply` discipline; update the References row for `references/state-awareness.md` (eight-form detection and recovery owner) with pointers only (no table restatement) — 承载 FR-006、FR-017 [green: contracts/interruption-forms.contract.md#C-53]
- [ ] T035 [US5] [blockedBy: T034] Update the owner reference `skills/external/sdd-loop-driver/references/state-awareness.md`: update the entry table (remove the structured-refusal row; show `check-spine` / `recover` invocation forms), remove the two "保留不检测" rows and the "stale-unisolated / salvage 归 065c" deferral notes; add the two new form detection predicates, the `check-spine` rule summary with a pointer to the 23-code violation table, the recovery action / result closed sets, lock path and holder fields, isolation directory and handoff naming, recovery record fields (`spine_recovery_*`), and the lifecycle + watchbeat write/read contract; keep `## Derived Mapping` and `## Stage Artifact Map` tables byte-identical; use client-neutral wording (no `Feature NNN` or framework spec path forms) — 承载 FR-006、FR-017、FR-019 [green: contracts/interruption-forms.contract.md#C-54] [green: contracts/interruption-forms.contract.md#C-55]
- [ ] T036 [US5] [blockedBy: T035] Update `docs/reference/skills/sdd-loop-driver.md` (state-awareness section: `check-spine` / `recover` are real capabilities and invocation forms, no "结构化拒绝" wording, pointer to the owner reference, watcher/Registry relationships unchanged) and add the minimal pointer additions in `skills/external/sdd-loop-driver/references/stage-prompts.md` (U2 pre-dispatch and Stall Handling point to `references/state-awareness.md` and the `check-spine` invocation point + watchbeat write obligation; keep `retry_limit` and stage timeout defaults ownership untouched) — 承载 FR-006、FR-017
- [ ] T037 [US5] [blockedBy: T036] Mirror the edited framework sources: run `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver`; verify `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` returns zero NEW drift against the T001 baseline (35 files byte-identical) and `cmp` exits 0 for the four touched pairs (`skills/external/sdd-loop-driver/scripts/loop-state.py`, `skills/external/sdd-loop-driver/references/state-awareness.md`, `skills/external/sdd-loop-driver/SKILL.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`); never hand-edit the `.specify/skills/sdd-loop-driver/` mirrors — 承载 FR-017
- [ ] T038 [US5] [blockedBy: T037] Verify US5 doc pins via the unique test entry: run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_recovery_contract.py` and confirm the doc/owner-reference/mirror pin tests from T033 are green with document values matching code (`state-awareness.md` predicates/sets/lock/isolation/handoff/record fields mirror `loop-state.py`); record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us5-docs.txt` — 承载 FR-006、FR-017、FR-019 [green: contracts/interruption-forms.contract.md#C-56]

**Checkpoint**: US5 可独立验收——生命周期规则、owner reference 与 docs 页可定位且取值与代码一致，镜像零漂移。

---

## Phase 8: User Story 6 - 既有 065a 语义、watcher/Registry 与范围边界不回归 (Priority: P2)

**Goal**: 既有 065a 快照/探针/派生映射、watcher 判定、四件套与 Registry 兼容、阶段命令流程与确认门零回归；新增能力仅以增量层出现；钉值测试单点更新并披露；Script Interface Contract 成立；测试矩阵、三项变异演练与唯一入口基线差可复算；委托保真与范围闭合。

**Independent Test**: 运行既有 loop-state 单测/契约测试、`watch-target.sh --self-test`、驱动技能契约测试与镜像检查；执行变异演练并记录红跑；对照 `**Input**` 逐字符比对；审计变更集与依赖清单。

### Tests for User Story 6 (MANDATORY) ⚠️

- [ ] T039 [US6] [blockedBy: T038] Extend `tests/contract/test_loop_state_recovery_contract.py` with US6 structural guards: form/envelope compatibility boundary (interruption entries carry `form`/`detail`/`evidence`/`detector` with `065a`|`065b`; `thresholds` only adds `window`; eight-form closed vocabulary; 065a six forms unchanged) and Script Interface Contract assertions (`--help` lists the six new flags, three actions, exit ladder semantics, watcher 10–16 as data, dry-run default, and no refusal-envelope claims; `--version` single-line `<script-name> <framework-version>` exit 0; undeclared options incl. after `--` non-zero without touching actions; `_SIG_DECLARED` sorted vocabulary covers six new flags); record readings in `.specify/specs/133-loop-state-recovery/test-evidence/us6-compat-guards.txt` — 承载 FR-016、FR-018 [green: contracts/interruption-forms.contract.md#C-57]
- [ ] T040 [US6] [blockedBy: T039] Verify 065a zero regression, untouched owner surfaces and zero new mechanism/dependency: run via the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/unit/test_loop_state_engine.py`, see `tests/contract/test_sdd_loop_driver_skill.py`; run `bash skills/external/sdd-loop-driver/scripts/watch-target.sh --self-test` and confirm its summary shows `0 failed`; audit `git diff --stat` over `skills/external/sdd-loop-driver/scripts/watch-target.sh`, `skills/external/sdd-loop-driver/scripts/line-registry.py`, `skills/external/sdd-loop-driver/references/watch-model.md` (zero changes); confirm no second state-awareness/recovery engine, no daemon/service/storage/new runtime dependency (stdlib + git CLI only) and no auto push/merge/kill/delete; record command + output + rc in `.specify/specs/133-loop-state-recovery/test-evidence/us6-065a-regression.txt` — 承载 FR-016、FR-020 [green: contracts/compatibility-and-tests.contract.md#C-58] [green: contracts/compatibility-and-tests.contract.md#C-59] [green: contracts/compatibility-and-tests.contract.md#C-60]

### Implementation for User Story 6

- [ ] T041 [US6] [blockedBy: T040] Update the single pinned test `tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope` per C-61: keep the function name for replacement traceability; replace the refusal expectations with implemented-behavior assertions — `--action check-spine` no longer returns a refusal envelope (legal spine → `result=pass` exit 0; invalid spine → `result=failed` exit 1), `--action recover` no longer returns a refusal envelope (dry-run → legal `result` in the closed set and `reason != "not-implemented-in-065a"`); drop the `("recover","065c")`/`("check-spine","065b")` parametrization and refusal comment; update the refusal-section comment above that test; leave every other assertion in the module unchanged; disclose this single permitted update in the implementation commit and the final summary — 承载 FR-016、FR-018 [green: contracts/compatibility-and-tests.contract.md#C-61]
- [ ] T042 [US6] [blockedBy: T041] Verify the Script Interface Contract end-to-end: run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_recovery_contract.py`, see `tests/contract/test_loop_state_contract.py` and confirm `-h`/`--help` zero side effects, `--version` single-line identity, undeclared options (including after `--`) non-zero, `_SIG_DECLARED` includes `--apply`/`--break-lock`/`--evidence`/`--lock-wait`/`--salvage`/`--window` in sorted order, `--help` no longer claims recover/check-spine refusal; record output in `.specify/specs/133-loop-state-recovery/test-evidence/script-interface.txt` — 承载 FR-007、FR-018 [green: contracts/compatibility-and-tests.contract.md#C-62]
- [ ] T043 [US6] [blockedBy: T042] Verify docs landing pins and dual-identity mirrors: re-run `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` if any source changed since T037, then `python3 scripts/python/sync-mirrors.py --check --only skills/external/sdd-loop-driver` (zero new drift) and `cmp` each of the four source/mirror pairs byte-identical; run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_recovery_contract.py`, see `tests/contract/test_sdd_loop_driver_skill.py` and confirm doc pins (SKILL/state-awareness/docs page/stage-prompts minimal pointer, watch-model unchanged) are green; record commands + output in `.specify/specs/133-loop-state-recovery/test-evidence/us6-docs-mirror.txt` — 承载 FR-017、FR-019 [green: contracts/compatibility-and-tests.contract.md#C-63] [green: contracts/compatibility-and-tests.contract.md#C-64]
- [ ] T044 [US6] [blockedBy: T043] Complete the test matrix and run the four new guard modules via the unique entry: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/unit/test_loop_state_spine_recovery.py`, see `tests/contract/test_loop_state_check_spine_contract.py`, see `tests/contract/test_loop_state_recovery_contract.py`, see `tests/integration/test_loop_state_recovery_matrix.py`; confirm every named test in C-65 exists and is green (fill any uncovered matrix cell before closing); record full output and pass/fail counts in `.specify/specs/133-loop-state-recovery/test-evidence/guard-suite.txt` — 承载 FR-018 [green: contracts/compatibility-and-tests.contract.md#C-65]
- [ ] T045 [US6] [blockedBy: T044] Execute and record the three mutation drills in `verification.md` § Mutation drills + `.specify/specs/133-loop-state-recovery/test-evidence/mutation-drills.txt`: one at a time remove (i) the no-watcher detection (`unwatched`), (ii) old-signal isolation (`retry` moves), (iii) the salvage gate (no recorded salvage must not `resume`) from `skills/external/sdd-loop-driver/scripts/loop-state.py` (backup + restore + sha256 verify each time), run the named test via `scripts/bash/run-tests.sh`, and record that at least one named test turns red (a green-only run is a failed drill); confirm every new check has inverse samples; confirm `watch-target.sh --self-test` and 065a snapshot/Registry compatibility tests stay green — 承载 FR-018 [green: contracts/compatibility-and-tests.contract.md#C-66]
- [ ] T046 [US6] [blockedBy: T045] Verify `--self-test` coverage and output contract in `skills/external/sdd-loop-driver/scripts/loop-state.py`: run `python3 skills/external/sdd-loop-driver/scripts/loop-state.py --self-test`; confirm check-spine pass/violation cases and recover key-path cases (dry-run zero write, salvage gate, lock contention/`--break-lock`, retry isolation, stop handoff, watch refresh) run without real process/network; confirm `ok <name>` / `FAIL <name> — <detail>` / final `SELF-TEST: N passed, M failed` and all-pass exit 0; confirm the `REFUSAL_OWNER` refusal loop is gone; record output in `.specify/specs/133-loop-state-recovery/test-evidence/self-test.txt` — 承载 FR-018、FR-003 [green: contracts/compatibility-and-tests.contract.md#C-67]
- [ ] T047 [US6] [blockedBy: T046] Verify compatibility fixtures and no-side-effect constraints: run via the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_contract.py`, see `tests/unit/test_loop_state_spine_recovery.py`, see `tests/integration/test_loop_state_recovery_matrix.py`; confirm tests use `tmp_path` state dirs and temp git repos, cover legacy unprefixed and full `spine_` prefixed spines, keep `--out` boundary and probe mutex contract tests green, are deterministic/no-network and write no caller-repo state, and add no env vars or global singletons; record output in `.specify/specs/133-loop-state-recovery/test-evidence/us6-compat.txt` — 承载 FR-016、FR-018 [green: contracts/compatibility-and-tests.contract.md#C-68]
- [ ] T048 [US6] [blockedBy: T047] Verify the unique test entry and failure-name baseline delta: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --names-out <current>` in the default parallel form over see `tests/unit/test_loop_state_spine_recovery.py`, see `tests/contract/test_loop_state_check_spine_contract.py`, see `tests/contract/test_loop_state_recovery_contract.py`, see `tests/integration/test_loop_state_recovery_matrix.py`, see `tests/contract/test_loop_state_contract.py`, see `tests/contract/test_sdd_loop_driver_skill.py`, see `tests/unit/test_loop_state_engine.py`; compare failure names against the implement-entry frozen baseline with `LC_ALL=C comm -13 <baseline> <current>` (must be empty); record command + readings in `.specify/specs/133-loop-state-recovery/test-evidence/baseline-diff.txt` — 承载 FR-018 [green: contracts/compatibility-and-tests.contract.md#C-69]
- [ ] T049 [US6] [blockedBy: T048] Scope closure audit and lifecycle-carrier sync: compute the change set from feature base `3ee961a171565325fbab611b25f612746aa9c0ed` (`git diff --name-only` union untracked) and classify every path as Expected Artifact Set member / spec-subtree evidence class / violation (violation count 0); assert no second state-awareness/recovery mechanism, no daemon/external dependency/new command, no auto push/merge/kill/delete/worktree-removal, `schema_version=1` additive-only, no existing spec/Feature history rewrite; update `.specify/features/065-loop-interruption-recovery.md` (implementation record; status stays `Planned`) and the 065 row + header of `.specify/features.md` (no Feature 133 row); write `.specify/specs/133-loop-state-recovery/test-evidence/scope-closure.txt` and `verification.md` § Scope readings — 承载 FR-001、FR-016、FR-020 [green: contracts/compatibility-and-tests.contract.md#C-70]

**Checkpoint**: US6 可独立验收——既有语义零回归、钉值单点更新已披露、三项变异演练可复现、唯一入口基线差为空、范围闭合无违规。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: 快速开始实录、SC 证据收口与 Completion Gate 终态复验。本阶段不携带故事标签。

- [ ] T050 [blockedBy: T049] Quickstart run: execute the applicable scenarios of `.specify/specs/133-loop-state-recovery/quickstart.md` — S-2 check-spine pass/fail/exit-2, S-3 two new forms via snapshot fixtures, S-4 recover dry-run zero write, S-5 resume + salvage gate, S-6 retry isolation, S-7 stop handoff, S-8 watch refresh + verify/none, S-9 lock contention/`--break-lock`, S-10 mirror + help grep — through the guard module node-ids and the guard-suite commands; write real command output, exit codes and teardown into `.specify/specs/133-loop-state-recovery/notes/quickstart-run.md` — 承载 FR-004、FR-008、FR-013、FR-018
- [ ] T051 [blockedBy: T050] Close `.specify/specs/133-loop-state-recovery/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owned by `.specify/templates/verification-log-template.md`; final-path criteria SC-001…SC-007 must read `status=pass`; supporting SC-008…SC-010 per measured readings) with named evidence pointers, the mutation-drill records, and the red-run record blocks required by GATE-5 (five keys per `## Red-run record — ` block); execute the feature smoke command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py`, capture raw output and exit status into `.specify/specs/133-loop-state-recovery/test-evidence/smoke-2026-12-18.txt`, write exactly one three-key smoke record (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`) per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary — 承载 FR-001、FR-013、FR-018
- [ ] T052 [blockedBy: T051] Completion Gate final re-validation: run the GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/133-loop-state-recovery/verification.md` § Completion Gate readings; stop and name any failing gate (never substitute all-checked task rows for gate readings); confirm all task rows are `[X]` or explicitly `[~]` with recorded reason — 承载 FR-018

**Checkpoint**: 全部 SC 已取证、smoke 与红跑记录完备、Completion Gate 五项复验通过。

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（T001/T002/T003 写目标互不相交，可并行）。
- **Foundational (Phase 2)**: T004 → T005；T004 的红跑先于任何引擎编辑，T005 完成前用户故事测试不得转绿。
- **US1 (Phase 3)**: 依赖 Foundational（T005）；T006 红 → T007 → T008 → T009。
- **US2 (Phase 4)**: 依赖 Foundational（T005）；T010 → T011（两测试模块）→ T012 → T013 → T014 → T015 → T016 → T017；可与 US1 并行开始（写不同测试文件、同引擎文件按序）。
- **US3 (Phase 5)**: 依赖 Foundational（T005）与 US2 的 `check-spine` 实现（T015 之后写入的状态脊需通过校验）；T018 → T019 → T020 → T021 → T022 → T023 → T024 → T025 → T026。
- **US4 (Phase 6)**: 依赖 US3（T026）；T027 红 → T028 → T029 → T030 → T031 → T032。
- **US5 (Phase 7)**: 依赖 US4 终态（T032）；T033 红 → T034 → T035 → T036 → T037 镜像 → T038。
- **US6 (Phase 8)**: 依赖 US5 镜像终态（T038）；T039 → T040 → T041 → T042 → T043 → T044 → T045 → T046 → T047 → T048 → T049。
- **Polish (Phase 9)**: 依赖 US6（T049）；T050 → T051 → T052。

### User Story Dependencies

- **US1 (P1)**: 依赖共享状态脊层（T005）；独立测试为 `tests/unit/test_loop_state_spine_recovery.py` 的三条命名测试与 quickstart S-3。
- **US2 (P1)**: 依赖共享状态脊层（T005）；独立测试为 `tests/contract/test_loop_state_check_spine_contract.py` 与 unit 校验矩阵。状态脊写入（US4）需通过其校验，故 US3/US4 消费它。
- **US3 (P1)**: 依赖共享快照求值（既有）与 `check-spine`（US2）；独立测试为 `tests/contract/test_loop_state_recovery_contract.py` 与 `tests/integration/test_loop_state_recovery_matrix.py` part 1。
- **US4 (P1)**: 依赖 US3 全部动作实现与恢复记录骨架；独立测试为新增锁/并发/原子写/幂等用例。
- **US5 (P2)**: 依赖引擎行为冻结（US1–US4）后写 owner 文档并再生成镜像。
- **US6 (P2)**: 依赖 US5 镜像与文档 pin；独立测试为既有模块回归、镜相对账、三项变异演练与范围闭合审计。

### Within Each User Story

- 测试 MUST 先写并确认红（或在 migration/regression 例外下带 `[blockedBy:]` 放在实现之后），再实现；同一测试模块的多行按 `blockedBy` 串行执行，不标 `[P]`。
- 同文件 `skills/external/sdd-loop-driver/scripts/loop-state.py` 的实现行按阶段内顺序执行；实现行不互相标 `[P]`。
- 验证行依赖其实现行的全部 `[blockedBy:]`；README/owner 文档行在引擎行为冻结之后执行。

### Parallel Opportunities

- T001 / T002 / T003（Setup）写不同文件，可并行。
- 其余并行面有限：所有引擎实现落在单文件 `loop-state.py`，测试模块按故事串行创建；不强行标 `[P]`。
- 跨故事利用：US1 与 US2 的测试编写各自写不同测试文件，可在 Foundational 完成后由不同执行者并行推进（引擎实现仍按行序）。

---

## Parallel Example: Setup

```bash
# Setup: 三条基线互不覆盖
Task: "T001 捕获改前测量到 notes/pre-change-measurements.md"
Task: "T002 冻结 coverage-baseline.txt 并写 coverage-accounting.txt"
Task: "T003 重新核对委托原文并写 verbatim-check-implement.txt"
```

---

## Implementation Strategy

### MVP First

**MVP scope rule**: 本特性四条 P1 故事（US1–US4）共同构成可独立交付的最小增量为 065b+065c 的完整能力（形态检测 + 校验器 + 恢复程序 + 锁/幂等）；先完成 Phase 1–2，再依次完成 US1 → US2 → US3 → US4 并在 US4 checkpoint 独立验收；US5/US6 收口文档、镜像与守卫。

1. 完成 Phase 1（Setup）与 Phase 2（Foundational，含 T004 红跑）。
2. 完成 US1 → US2 → US3 → US4（P1 最小增量），每故事按 checkpoint 独立验收。
3. 完成 US5（文档与镜像）与 US6（回归、钉值披露、变异演练、范围闭合）。
4. Polish → quickstart 实录、SC 证据、Completion Gate 复验。

### Incremental Delivery

1. Setup + Foundational → 共享状态脊层与基线可测。
2. US1 → 两类新形态与动作阶梯可用。
3. US2 → `check-spine` 只读校验器可用。
4. US3 → `recover` 六动作与 dry-run/`--apply` 可用。
5. US4 → 锁、并发隔离、原子写与幂等收口。
6. US5 + US6 → 文档/镜像/回归/范围闭合并披露钉值更新。

---

## Notes

- `[P]` 仅表示可并行；带 `blockedBy` 的行必须在被列任务全部 `[X]` 后开始。
- Tests Mode ON：所有新行为测试经唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）运行；红跑记录写 `notes/red-first-evidence.md` 并在 `verification.md` 以 GATE-5 格式成块。
- 既有钉值测试 `tests/contract/test_loop_state_contract.py::test_not_implemented_action_refusal_envelope` 只允许按 C-61 单点更新为新行为并披露；其它既有断言零削弱。
- 65b/065c 的能力扩展全部落在既有 `skills/external/sdd-loop-driver/scripts/loop-state.py` 单文件与既有 owner 文档；不新增第二套机制/引擎/存储/服务/依赖。
- `.specify/skills/sdd-loop-driver/` 镜像由 `scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver` 生成，禁止手改；`references/watch-model.md` 不写恢复规则。
- `test-evidence/` 是驱动侧证据通道；`notes/`、`verification.md`、`coverage-baseline.txt` 是本特性证据落点。
- 不 push、不自动 kill/merge/删除证据/worktree；隔离只移动、清理只显式。
- 文档型阶段（tasks）测试预算 `status=not-run-docs-only`（六项缩减字段，`test-evidence/tasks.jsonl`）；pytest 与变异演练留待 implement。
- `pre-analyze-check --stage tasks` 的 `missing-path` advisory 在实现前属预期（新增测试模块与实现前文件）；`error` 必须为 0。
