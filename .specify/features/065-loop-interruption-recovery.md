# Feature Detail: SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）

**Feature ID**: 065
**Name**: SDD 循环中断感知与状态恢复
**Description**: Deliver read-only loop snapshots, probes, and recovery recommendations; recover, check-spine, heartbeat-stalled, lifecycle validation, salvage, and apply locks delivered under feature 133 (065b/065c).
**Status**: Ready for Review
**Created**: 2026-10-21
**Last Updated**: 2026-12-18

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 065（SDD 循环中断感知与状态恢复）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 065（SDD 循环中断感知与状态恢复）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

实测事故（xuanji-doc 线 015）暴露的不是单阶段执行能力不足，而是驱动侧缺少统一的状态感知与恢复程序：plan 阶段派发后未在同一回合启动 watcher，Mac 休眠导致会话挂起；qodercli 以 `exit=1` 退出且无哨兵，plan 全套产物齐全但未提交；循环静默停摆约 13 小时，状态脊未落 `stalled` / `reentry-required`，恢复只能人工逐一检查 pid/status/log/heartbeat/产物与 git 提交。

本 Feature 在 Feature 058 的 U0–U6、每线状态脊、阶段哨兵与 watcher 判定之上增加四层增量：A 只读状态聚合入口（`loop-state.py snapshot`）；B 八类中断形态检测与驱动者生命周期校验（`check-spine`）；C 按判定执行 `resume / retry / stop` 的恢复程序；D watchbeat 驱动者存在标记与同线恢复锁。它不改变 watcher 判定、不改各 `/speckit.*` 命令内部流程、不引入常驻服务或新运行时依赖。

## Latest Review

Review 阶段（2026-12-18，四段评审 + ARC；spec `133-loop-state-recovery` 承接本 Feature 剩余切片 065b/065c）：

- **评审区间**：`REVIEW_BASE=b0e6ef62c`；`REVIEW_HEAD=5e4794317`（与 implement 记录一致）。
- **四段结论**：过程段 pass / 制品段 pass / 实现段 pass / 代码段 `not-evaluated`（gate allow：blocking 0 / important 0 / suggestion 2 / nitpick 1 / praise 4）；ARC `verdict=accept`，`agree`，final_path pass 7/7。
- **发现**：P0 0 / P1 0 / P2 7（详见 `review.md` § Findings）。
- **迁移判定**：`Implemented → Ready for Review` 四条件全真，由驱动在 review 记录后执行（两载体同趟更新）。

2026-12-18 `/speckit.implement`（spec `133-loop-state-recovery`，剩余切片 065b/065c 演化规格）完成实现阶段（候选树记录）：`tasks.md` 52/52 任务闭合（Setup 3 / Foundational 2 / US1 4 / US2 8 / US3 9 / US4 6 / US5 6 / US6 11 / Polish 3）；四个新守卫模块（unit 17 / check-spine contract 8 / recovery contract 11 / integration 18 = 54 tests）与既有 `test_loop_state_contract.py`（28 tests）经唯一入口 `scripts/bash/run-tests.sh` 全绿；`loop-state.py --self-test` 64 passed / 0 failed（含 check-spine 通过/23 违规夹具与 recover 六条关键路径）；三项变异演练（`unwatched` 检测、`retry` 隔离移动、salvage 门）各转红至少一条具名测试并 sha256 复原；失败名基线差 `comm -13` 为空（11 条剩余失败均为冻结基线既有条目）；`check-spine` 只读校验器、`heartbeat-stalled`/`lifecycle-spine-violation` 两类形态与动作阶梯、`recover` 六动作（dry-run 默认 / `--apply` / salvage 门 / 隔离 / 上送件 / 同线锁 / 幂等）交付；`SKILL.md` / `references/state-awareness.md` / `docs/reference/skills/sdd-loop-driver.md` / `references/stage-prompts.md` 最小指针与镜像零漂移；T041 单点更新 `test_not_implemented_action_refusal_envelope` 已披露；范围闭合 violation 0（literal delta：framework stage-accounting / driver slot / authorized-repair fixture 类另行披露）；证据 `test-evidence/{guard-suite.txt,us6-compat-guards.txt,us6-065a-regression.txt,script-interface.txt,us6-docs-mirror.txt,guard-suite.txt,mutation-drills.txt,self-test.txt,us6-compat.txt,baseline-diff.txt,scope-closure.txt}` 与 `verification.md`（SC-001…SC-010）。候选树保持 `Planned`；close-out 依驱动裁定（fast-fail adjudication 2026-12-18）由 Pre-Status-Flip Gate 翻至 `Implemented`（closure-acceptance-check verdict=accept、claimed_status=Planned、final_path pass=7/7；payload `test-evidence/closure-verdict.json`，读数身份 `test-evidence/stage-evidence-index.md`）。

2026-12-18 `/speckit.checklist`（spec `133-loop-state-recovery`，剩余切片 065b/065c 演化规格）完成 checklist 阶段：新增 dated 需求质量清单 `checklists/requirements-quality-2026-12-18.md`（40 条 CHK001…CHK040 / 12 类高风险面 / 40/40 追溯锚 / FR 20/20 + SC 10/10 覆盖）；既有 `checklists/requirements.md` 原样保留。确定性门：`validate-requirements.py` status ok（0 error / 0 warning；403 lines / 30 definition rows / 8 shared strings）；`validate-checklist.py` status ok（exit 0，五项结构检查全 pass，40 items，traceable 40/40）；`doc-consistency-check.py --faces reader` reader=pass（companion reader,duplicate pass）；`pre-analyze-check --stage checklist` 无该阶段算子（usage error exit 2，记为工具覆盖读数）。证据 `test-evidence/{checklist-gates.txt,checklist-spec-readings.txt,checklist-selfcheck.txt,checklist-validator-requirements-quality-2026-12-18.json,checklist.jsonl}`（E3 `status=not-run-docs-only`，stage_base=`2cf933464`）。plan-owned 制品零触碰；Feature 065 状态保持 `Planned`（不新建 Feature 133 行/详情）。

2026-12-18 `/speckit.tasks`（spec `133-loop-state-recovery`，剩余切片 065b/065c 演化规格）完成 tasks 阶段：`tasks.md` 落盘 52 条任务（Setup 3 / Foundational 2 / US1 4 / US2 8 / US3 9 / US4 6 / US5 6 / US6 11 / Polish 3；Tests Mode ON — 宪法 Principle IV，四个新增测试模块先红后绿；`[green:]` 70 条认领覆盖 4 份契约 C-01…C-70 各一次且升序）；`coverage-baseline.txt` 冻结 787 行（2 header + 785 names，base-sha `7959d7d996c5`）；确定性门：`validate-tasks.py` PASS 0 error / 0 warning（52 任务行，FR ≤ 120 / 任务行 ≤ 160）、`decomposition-check.py --mode tasks` decision=proceed（fr=20 task=52）、`pre-analyze-check.py --stage tasks` decision=pass（errors=0，120 预期 advisory：64 external-clause + 56 missing-path）、`account-clause-coverage.py` status ok（claimed clauses 70、FR 20/20、uncovered-beyond-baseline 0）；证据 `test-evidence/{tasks-gates.txt,coverage-accounting.txt,tasks.jsonl}`（E3 `status=not-run-docs-only`，stage_base=`7959d7d99`）。plan-owned `quickstart.md` 仅做一处 minor 措辞小修（计数读数顺序，避免 count-claim 误读，已按 PLAN-EDIT 声明）。Feature 065 状态保持 `Planned`（不新建 Feature 133 行/详情）；交付/验收记录仍由本详情承接。

2026-12-18 `/speckit.plan`（spec `133-loop-state-recovery`，剩余切片 065b/065c 演化规格）完成 plan 阶段：设计 bundle 落盘——`plan.md`、`research.md`（M-01…M-10 实测 + R-01…R-16 裁决）、`data-model.md`（12 实体 / 13 不变量 / 20 校验规则）、4 份契约共 70 条款（`check-spine` C-01…C-16、`recovery-program` C-17…C-48、`interruption-forms` C-49…C-57、`compatibility-and-tests` C-58…C-70）、`quickstart.md`（S-1 已执行基线 + S-2…S-10 计划）、`feature-ref.md`（FR 20/20、SC 10/10 映射）。确定性门：`pre-analyze-check --stage plan` pass（0 errors / 81 expected advisories；fr=20 sc=10 clauses=70 files=11）；`validate-decision-tensions.py` status ok（0/0，2 records）；`validate-requirements.py` 0/0；`clause_extract.py` 四文件均 `md-bold-closed` 且 C-01…C-70 连续；`sync-mirrors.py --check --only skills/external/sdd-loop-driver` ok（35 files byte-identical）。同作者审计 A/B（fresh-context 只读）发现已全部处置并复跑门（`test-evidence/plan-audit.md`）。Feature 065 状态保持 `Planned`（已为 Planned，本阶段无状态迁移；不新建 Feature 133 行/详情）；绑定与交付/验收记录仍由本详情承接。E3 测试预算 `test-evidence/plan.jsonl`（`status=not-run-docs-only`，stage_base=`6cb3dfad0`）。

2026-12-18 `/speckit.clarify`（Mode A，无人值守；spec `133-loop-state-recovery`）完成绑定：`133-loop-state-recovery` 作为本 Feature 的剩余切片（065b/065c）演化规格绑定，不新建 Feature 133 行/详情（reuse-first：本 Feature 的 umbrella 规格与 5 份契约已拥有该范围，且本详情记录 `recover` / `check-spine` / `heartbeat-stalled` / `lifecycle-spine-violation` / `salvage` / `apply locks` remain Planned；先例 `121-stateful-skills`→013 与 `065a-state-awareness`→065）。绑定同步落账：本文件 Related Specifications 与 `.specify/features.md` 065 行 Last Updated；Feature 状态保持 `Planned`（clarify 不迁移；终态由索引行 Status 列承接，后续 plan / tasks / implement / review / seal 推进）。该规格追加 5 条裁决（绑定、check-spine 信封与违规码词表、两类中断形态与动作阶梯插入点、recover 旗标与零写语义、resume/retry/stop/锁/钉值测试/文档边界）；`validate-requirements.py` 0 error / 0 warning（403 lines / 30 definition rows / 8 shared strings）；`pre-analyze-check --stage requirements` pass（0 error / 0 advisory）；`overlap-check.py` clear。

2026-11-22 implementation audit: only `snapshot`, `--probe`, and `--self-test` are delivered. The snapshot aggregates state evidence and returns recovery suggestions while detecting six of the eight declared interruption classes. `recover` and `check-spine` still return structured refusals; heartbeat-stalled and lifecycle-spine-violation are not clearly emitted, and recovery apply, salvage, and the apply lock remain unimplemented. `Planned` is therefore retained.

2026-10-21 `/speckit.requirements` 创建规格：52 FR / 10 SC / 5 user stories / 10 key entities / 5 shared strings；`validate-requirements.py` 0 error / 0 warning；质量清单 16/16；源简报逐字归档为 dated record。

2026-10-21 `/speckit.clarify`（Mode A，无人值守）完成：5 项裁决（Feature 新建绑定；三动作 CLI；derived `loop_state` 映射与阈值 owner；salvage 显式记录；统一 JSON/退出码/并发锁/机读段契约）已写回 requirements；validator 仍 0/0；`pre-analyze-check --stage requirements` pass（唯一 advisory 为本文件缺失，已由本次落盘关闭）；`overlap-check.py` 返回 `clear`（当前特性尚未声明共享交付面，note 见脚本输出）。**Plan 入口前置门实测**：`decomposition-check.py --mode plan` 返回 `split-required`（52 FR > 30，exit 1），plan 派发被阻断，须先写拆分记录并确认 `proposed_slices[]`；切片建议与实测证据见 `notes/decomposition-gate.md`。

2026-10-21 `/speckit.plan`（切片 `065a-state-awareness`）完成：产出 `plan.md`、`research.md`（13 条裁决）、`data-model.md`（13 个实体）、4 份契约（60 条：CLI 18 / 信封 14 / 中断与动作 17 / 产物映射 11）、`quickstart.md`（3 项基线检查 + 7 个 planned 场景）与 `feature-ref.md`。`pre-analyze-check.py --stage plan` = `pass`（errors=0，advisories=19 均为尚未创建的交付物路径）；Constitution Check 16/16 Pass（两次 fresh-context 只读评审后修正了状态/值分层、watcher 归属三态、产物映射 owner 对、动作优先级引用等缺陷）。本切片只读实现 `snapshot` / `--probe` / `--self-test` 与共享信封/退出码；`recover`、`check-spine`、并发锁及 `heartbeat-stalled` / `lifecycle-spine-violation` 判定留在 065b/065c。Feature 状态 Draft→Planned；与切片 requirements「不得改写注册状态」一句的差异已在 `plan.md` §Disclosed Deviations 显式披露。

2026-10-21 `/speckit.clarify`（切片 A，Mode A override，无人值守）完成：切片 A `066-loop-state-awareness-a` 绑定到本 Feature（Draft），不新建 Feature ID/行；5 项裁决——verdict 优先级（watcher/probe 逐字优先于 Registry-spine-missing 的 UNKNOWN+stop）、未派发谓词与启动宽限期锚点、快照有效阈值/重试/attempt/哨兵/probe schema/watchbeat 路径/salvage 输入契约、输出字段闭域与 stale 归属动作、Feature 绑定——已写回切片 requirements 与 `Snapshot Field Contract`；切片 validator 0/0、pre-analyze pass、decomposition-check `proceed`（25 FR ≤ 30）。切片规格见 `.specify/archive/specs/066-loop-state-awareness-a/requirements.md`。

2026-10-21 `/speckit.plan`（切片 `066-loop-state-awareness-a`）完成：产出 `plan.md`、`research.md`（20 条裁决）、`data-model.md`（12 个实体 / 61 条验证规则）、4 份契约（92 条：CLI 20 / 快照 schema 30 / 感知规则 30 / 兼容与测试 12）、`quickstart.md`（8 个自包含场景 + 已执行的 plan-time 基线）与 `feature-ref.md`。`pre-analyze-check.py --stage plan` = `pass`（errors=0，37 条 advisory：预期的新增实现路径缺失 + 既有外部 clause 提示）；Constitution Check 16/16 Pass（两次 fresh-context 只读评审核验并修正了 `--no-sentinel` D4/D5、`legacy-stale`、stale-run 守卫、watchbeat 写入义务、`recover` 信封、Feature 状态声明与 065a/066 双切片身份）。本切片只读实现 `snapshot` / `--probe` / `--self-test` 与共享信封/退出码；八类中断形态（含 `heartbeat-stalled` 与 `lifecycle-spine-violation`）作为注释形态纳入 FR-009，`recover`、`check-spine` 执行与恢复锁留在后续切片。066 是当前上游简报指定的切片 A 执行基座，已跟踪的 065a 计划保留为历史；Feature 状态保持 Planned（无状态回退）。

2026-10-21 `/speckit.tasks`（切片 `065a-state-awareness`）完成：`tasks.md` 落盘 30 条任务（Setup 2 / Foundational 2 / US1 15 / US2 6 / Polish 5）；`validate-tasks.py` 0 error / 0 warning；`decomposition-check.py --mode tasks` 返回 `proceed`（25 FR / 30 tasks）；4 份契约的 60 条条款已改为规范 `C-N` 形态并由任务行完整认领，`account-clause-coverage.py` 报 claimed clauses 60、FR 25/25。Feature 状态保持 `Planned`。**当前活动执行基线**：用户 2026-10-21 决定「拆三片，先 065a」；`065a-state-awareness` 是当前活动执行基线，`065b-interruption-lifecycle` / `065c-recovery` 依次排队；`066-loop-state-awareness-a` 记录为并行早期切分尝试（其历史条目保留，不删除，不以其替代 065a 的当前基线地位）。

2026-10-22 **065a slice implementation-complete with test waiver**（implement 段收口记录）：`065a-state-awareness` 任务 30/30 `[X]`、`[~]`/deferred = 0；确定性门（GATE-1/2/4/5/6/7 与条款认领 claimed 60、FR 25/25）实跑通过，**GATE-3 `waived/void`** —— 用户 2026-10-22 显式豁免测试（原文在 `verification.md` § Test waiver），DoD-4 未声称达成。26 个用例 **not re-run**：last observed 26 failed before T015–T018 implementation (commit 35aa0192); not re-run after T015–T018; current red/green is not evaluated；SC-006 与 T027 NEW 失败数记 not-evaluated（不是 0）。**状态保持 `Planned`**：065a 只是 active slice，065b（watchbeat 写入 / heartbeat-stalled / lifecycle-spine-violation）与 065c（`recover` / salvage 落盘 / 物理隔离）依次排队，本记录不是状态转换，不写 Implemented。证据 owner：`.specify/specs/065a-state-awareness/verification.md`（T028/T030）；评审结论 `PASS WITH WAIVER`、0 P0，见 `.specify/specs/065a-state-awareness/review.md`。

## Key Changes

1. Delivered: `loop-state.py snapshot`, `--probe`, and `--self-test` aggregate state-spine, runner, watchbeat, artifact, git, and watcher evidence into a read-only recovery recommendation.
2. Delivered: the snapshot detects six declared interruption classes; this is not evidence that all eight classes or recovery actions work.
3. Remaining: implement `recover` and `check-spine` instead of their current structured refusals.
4. Remaining: emit and test `heartbeat-stalled` and `lifecycle-spine-violation`, then implement apply, salvage, and the same-line recovery lock.
5. Remaining: close the 065b/065c slices and re-evaluate the parent Feature status with fresh final-path evidence.

## Implementation Notes

- 不改变 `watch-target.sh` 的判定状态机、信号优先级、退出码与 `--self-test`；watch 域判定唯一 owner 仍是 058 的 `watch-model.md` 与脚本。
- 不改变 064 的 Registry / lease / reservation / ownership 语义；只读消费 Registry，机读段禁用裸 `state:` 键以避免改变 `line-registry.py` 对首个 `state[:=]` 行的既有读取。
- 不改变 063 的 fast lane / 两槽位测试预算 / plan 只小修 / stream-json 规则；只引用其 plan-owned 产物集合与阶段基线提交。
- 不改变各 `/speckit.*` 命令内部流程、三段骨架、哨兵字面量、确认门与 fast-fail 纪律。
- 默认 dry-run、幂等、隔离而非删除、先写后动；不自动 push/merge/kill、不删除日志/信号/worktree。
- 框架源为 `skills/external/sdd-loop-driver/`；`.specify/skills/sdd-loop-driver/` 为生成镜像，必须经 `sync-mirrors.py` 再生成并通过一致性检查。
- `recover` 的退出码统一为 0（求值/应用成功）/1（拒绝、校验失败、并发锁）/2（参数或输入错误）；不得复用 watcher 的 10–16 判定退出码。

## Future Evolution Suggestions

- 按 decomposition gate 的切片建议拆分后，逐切片推进完整 SDD 链，并在每个切片收口时复核本 Feature 的跨切片边界。
- 将 derived `loop_state` 映射与 watcher 同名判定的一致性纳入契约测试，防止两套词表漂移。
- 评估把恢复记录接入既有 feedback/probe 机制，形成跨线的中断模式统计，但不得新增常驻采集服务。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/065-loop-interruption-recovery.md
- Specification: .specify/specs/065-loop-interruption-recovery/requirements.md
- Slice 065a Specification: .specify/specs/065a-state-awareness/requirements.md
- Slice 065a Plan: .specify/specs/065a-state-awareness/plan.md
- Quality Checklist: .specify/specs/065-loop-interruption-recovery/checklists/requirements.md
- Dated Requirements-Quality Checklist (133): .specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md
- Source Brief Snapshot: .specify/specs/065-loop-interruption-recovery/notes/source-requirement.md
- Decomposition Gate Record: .specify/specs/065-loop-interruption-recovery/notes/decomposition-gate.md

## Status Tracking

- **Draft**: requirements.md 已通过 validator（0 error / 0 warning）与质量清单 16/16；Related Feature 已新建并绑定（2026-10-21 clarify）。Plan 入口前置 decomposition gate 返回 `split-required`（52 FR > 30），待拆分记录确认后才可派发 plan。切片 A（066）requirements 已于 2026-10-21 clarify 并绑定；Feature 状态由同日 065a plan 推进为 Planned，066 clarify 本身不改变状态。
- **Planned**: plan.md、data-model.md、contracts/、quickstart.md 就绪，Constitution Check 无未辩护 Fail。**2026-10-21 达成（切片 065a-state-awareness）**：设计件落盘，`pre-analyze-check --stage plan` pass（errors=0），Constitution Check 16/16。**同日切片 066-loop-state-awareness-a plan 也落盘**，pre-analyze pass（errors=0），Constitution Check 16/16；066 为当日早先记录的切片 A 执行基座。**2026-10-21 tasks 阶段记录**：065a `tasks.md` 完成（30 tasks、`validate-tasks.py` 0 error/0 warning、`decomposition-check.py --mode tasks` decision=proceed）；据用户当日「拆三片，先 065a」决定，065a 为当前活动执行基线，065b/065c 依次排队；066 记录为并行早期切分尝试（历史保留，不删除）。状态保持 Planned。
- **2026-10-22 066 archived**: 066-loop-state-awareness-a 明确标记为 historical/不再推进（`notes/historical.md` + requirements/plan/feature-ref 顶部 banner）；其 analyze gate（2 CRITICAL + 8 HIGH）不再作为阻塞项，active 分析仅对 065a-state-awareness 运行。
- **Implemented**: tasks.md 全闭合 + verification.md 覆盖全部 SC。
- **Ready for Review**: 延期任务已解决或显式豁免，评审证据产出。
- **Completed**: 人工终验。

### Canonical Status State Machine (single source of truth)

见 `templates/feature-details-template.md` § Canonical Status State Machine——本文件不复制其转换表。

## Related Specifications/Requirements

- Specification: .specify/specs/065-loop-interruption-recovery/requirements.md
  Quality Checklist: .specify/specs/065-loop-interruption-recovery/checklists/requirements.md
- Slice 065a Specification: .specify/specs/065a-state-awareness/requirements.md
  Quality Checklist: .specify/specs/065a-state-awareness/checklists/requirements.md
  Plan: .specify/specs/065a-state-awareness/plan.md
  Tasks: .specify/specs/065a-state-awareness/tasks.md（2026-10-21 tasks 阶段；当前活动执行基线）
  Bind: 2026-10-21 `/speckit.plan`（共享 Feature 065；切片目录独立）
- Remainder-Slices Evolution Specification: .specify/specs/133-loop-state-recovery/requirements.md
  Quality Checklist: .specify/specs/133-loop-state-recovery/checklists/requirements.md
  Checklist (dated): .specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md（2026-12-18 `/speckit.checklist`；40 条 CHK / 12 类高风险面 / FR 20/20 + SC 10/10 追溯；门读数见 test-evidence/checklist-gates.txt）
  Bind: 2026-12-18 `/speckit.clarify` Mode A（无人值守；reuse-first 门复扫）——绑定本 Feature（`Planned`）作为其剩余切片（065b/065c）演化规格，不新建 Feature 133 行/详情；理由：本 Feature 的 umbrella 规格与 5 份契约已拥有该范围、本详情记录剩余能力 remain Planned；先例 121→013 与 065a→065。Feature 065 的终态由本 Feature 索引行 Status 列承接（clarify 保持 `Planned`），交付/验收记录由本详情承接。
  Plan: .specify/specs/133-loop-state-recovery/plan.md（2026-12-18 `/speckit.plan`；Phase 0/1 设计 bundle：research.md / data-model.md / contracts/×4 / quickstart.md / feature-ref.md）
  Tasks: .specify/specs/133-loop-state-recovery/tasks.md（2026-12-18 `/speckit.tasks`；52 任务、70 条款绿点认领、coverage-baseline.txt 冻结；门读数见 test-evidence/tasks-gates.txt）
  Gates: test-evidence/plan-gates.txt（pre-analyze plan pass 0 errors / 81 expected advisories；decision-tensions ok 2 records；validate-requirements 0/0；mirror check ok）；test-evidence/plan-audit.md；test-evidence/tasks-gates.txt（validate-tasks 0/0；decomposition proceed fr=20 task=52；pre-analyze tasks pass 0 errors / 120 expected advisories；account-clause-coverage ok claimed 70 FR 20/20）；test-evidence/checklist-gates.txt（validate-requirements 0/0；validate-checklist status ok 5 checks pass 40 items traceable 40/40；doc-consistency reader pass；pre-analyze checklist 无算子记为工具覆盖）
- Historical Slice (archived 2026-10-22): .specify/archive/specs/066-loop-state-awareness-a/requirements.md
  Quality Checklist: .specify/archive/specs/066-loop-state-awareness-a/checklists/requirements.md
  Parent FR Mapping: .specify/archive/specs/066-loop-state-awareness-a/notes/parent-fr-mapping.md
  Plan: .specify/archive/specs/066-loop-state-awareness-a/plan.md
  Bind: 2026-10-21 `/speckit.clarify`（共享 Feature 065）；2026-10-22 **archived** — 065a 为 active 执行基线，066 不再实施/分析（见 `notes/historical.md`）
- Cross-reference: Feature 058 无人值守 SDD 循环驱动机制——U0–U6、状态脊、哨兵、U4/U5 与 watcher 判定仍由 058 拥有；065 只增加观测、恢复与生命周期校验。
- Cross-reference: Feature 064 Subagent 并发归属、CLI 能力档案与生命周期解耦——Line Registry / lease / reservation / ownership 仍由 064 拥有；065 只读 Registry 作为证据来源。
- Cross-reference: Feature 063 SDD 循环效率优化——fast lane / 两槽位测试预算 / plan 只小修 / stream-json 仍由 063 拥有；065 只消费 plan-owned 产物集合与阶段基线提交。

**Bind（2026-10-21，`/speckit.clarify` Mode A）**：新建 Feature 065 并绑定本规格为 Draft。核验依据：入口声明 065；065 在 058 的循环机制之上增加独立的状态感知/中断检测/恢复引擎与测试矩阵，属于新增能力域；绑定先例 063（绑定 058 的演化特性）与 064（在 058 之上新建）并存，065 取 064 的新建形态。058 的 Related Specifications 同步增加反向交叉引用。

- 2026-11-09 consolidation: spec dir(s) archived to `.specify/archive/specs/` — 066-loop-state-awareness-a (see `.specify/archive/specs/CONSOLIDATION-LEDGER.md`).
