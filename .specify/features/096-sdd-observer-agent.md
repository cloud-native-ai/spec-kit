# Feature Detail: SDD Observer Agent（sdd-observer 专用观察者与线级 journal）

**Feature ID**: 096
**Name**: SDD 专用观察者与线级观察记录（sdd-observer）
**Description**: 每条 driver 驱动的 SDD 线获得一个只观察、不参与的第三方观察者；它以封闭结构把既有载体事实追加写入该 spec 目录的 `journal.md`，只记事件与证据指针，不评价、不建议、不推断；观察者掉线不阻塞开发线。
**Status**: Ready for Review
**Created**: 2026-11-10
**Last Updated**: 2026-11-11

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 096（SDD 专用观察者与线级观察记录（sdd-observer））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 096（SDD 专用观察者与线级观察记录（sdd-observer））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

本特性新增 `sdd-observer` 角色及其专用实例机制：观察者在线已登记且状态脊已建立之后、首个阶段 U2 派发之前启动，以有界执行窗口运行并允许在阶段边界从同一实例重启，随线终态收束。它不注册写线、不占工作树、不进集成队列；其写面恰为 journal 与自身执行运行产物。

客观性由构造保证：条目是状态脊、runner 正证据四件套、checkpoint、git 历史与执行记录的确定性投影；字段集与事件类封闭；每条条目携带可解析证据指针；唯一确定性引擎（`scripts/python/journal-utils.py`）负责追加与校验。与状态脊 / 汇报义务 / artifact triplet / `/speckit.status` 的边界全部复用既有载体，不新造观测面。

## Latest Review

2026-11-11 `/speckit.review` round 3（base `b3da3a26d` → head `15fd648c5`；四段 + ARC；上一轮记录归档 `review-20261110T161639Z.md` / `code-review-20261110T161257Z.md`）：round-2 的 P0 修复锚点复核通过——F7（`Planned → Implemented`，checker-first 顺序，pre/post 载荷见 `test-evidence/review-repair-r2-closure-acceptance.txt`）、F2（状态脊回填，loop-state `stage: review` 与末条 Stage Record 标题一致；round-3 analyze 记录缺口照实留白）。process **blocked**（P0 1 / P1 2 / P2 1：F1 框架级排序与强制缺口经独立校验器 confirm；F3 baseline 缺失；F4 plan 门缺口；F6 render 无过滤；F2/F7 线级已关闭）；artifact **pass**（10/10 齐备；AF-3…AF-7 复核已修复）；implementation **pass**（smoke 77 + 1 passed、exit 0，证据 `test-evidence/review-r3-smoke.txt`）；code **not-evaluated**（C-37 跳过规则；`gate=allow`，0 blocking / 0 important / 1 praise）。ARC：`closure-acceptance-check.py` → `verdict: accept`、`final_path` pass 4 / total 4，comparison `agree`（证据 `test-evidence/review-r3-arc.txt`）。`Implemented → Ready for Review` **allowed**（四条件全满足：0 deferred、评审证据已产出、代码记录零 blocking、final 4/4 pass）→ 本轮按状态机将 `Ready for Review` 写回两载体。记录：`.specify/specs/096-sdd-observer-agent/review.md`、`.specify/specs/096-sdd-observer-agent/code-review.md`。

## Key Changes

1. 新增 Agent Template `agents/sdd-observer.agent.md`（`observer` 角色面、只读边界、客观性禁令、内部 subagent 串行约束）。
2. 新增声明事实 `shared/declarations/facts/journal-format.yaml`（头部/条目键、16 个事件类、留存类别、指针语法；不触碰 `contract.yaml`）。
3. 新增确定性引擎 `scripts/python/journal-utils.py`（`append` 投影 + `check` 校验 + 文件自身 flock 单写者；脚本接口契约合规）。
4. 驱动技能新增 `## SDD Observer` 节与 `references/observer-lifecycle.md`（启动点、入口开关 `observer: on|off`、状态脊观察者记录节、重启与收束、非阻塞披露）。
5. 三个新契约测试模块与 `tests/fixtures/sdd-observer/` 夹具；两处既有枚举 pin 的有意更新（SKILL H2 集、fast-fail preset 集 17 → 18）。

## Implementation Notes

- 计划产物：`plan.md`（22 项宪法全 Pass；5 条 decision-tension；8 条 Execution Premise 全 `verified`；Dependency set: none）+ `research.md`(R-01…R-14) + `data-model.md`(10 实体 / 20 规则) + 5 契约（58 条款）+ `quickstart.md`(8 场景) + 本 `feature-ref.md`（19 交付行、FR/SC 映射、重叠裁定）。
- 观察输入唯一来源是磁盘载体与仓库事实；驱动会话上下文与阶段提示词正文被规则排除。
- 状态脊观察者记录节由 driver 追加写入；observer 自身不写状态脊（FR-016）。
- journal 为单文件追加（用户指令优先于「记录类数据一文一件」缺省，clarify A5），并发安全由「同线至多一个活 writer + flock」承担。
- **implement（2026-11-10，4 个工作包）**: wp01 journal 引擎（`journal-utils.py` append/check/flock、`journal-format.yaml` 声明事实、fixture 构建器）、wp02 observer 模板与 fast-fail preset pin（17 → 18）、wp03 driver 生命周期（`## SDD Observer` 节 + `references/observer-lifecycle.md` + stage-prompts 单行指针 + H2/mirror pins）、wp04 边界守卫与发布证据（模板侧与 driver/digest 侧边界断言、mirrors + 四份 render、全量套件归因）。47/47 任务行关闭。
- **测试证据**: `test-evidence/us2-objectivity.txt`、`objectivity-red-legs.txt`、`pointer-drills.txt`、`gap-drill.txt`（SC-002/004/007）；`sc003-non-blocking.txt`（SC-003）；`us4-boundaries.txt`、`digest-boundary.txt`（SC-006）；`us5-isolation.txt`、`dual-line-isolation.txt`（SC-005）；`us1-journal-coverage.txt`、`sc001-mutations.txt`（SC-001）；`full-suite.txt` + `full-suite-names.txt`（全量套件与基线逐名归因）；`render-verify.txt`（mirror/render 面）；红先记录 `notes/red-first-evidence-wp01..wp03.md`。
- **门禁读数**: GATE-6 脚本接口（help/version/bogus）绿；GATE-8 载荷边界未触碰（4 条 carrier 对 implement-entry base `c9b86e7fa` 的 `git diff --name-only` 为空）；GATE-9 条款覆盖 `status: ok`；`status-digest.py` observer/journal token 0、字段集基线差为空。`verification.md` 与状态翻转按 Pre-Status-Flip Gate 归 closure 阶段（GATE-4）。
- Feature Integration review（T044）: 任务拆解未暴露新 Feature、未使既有 Feature 失效；FEATURE.md 计数无新增（仍 90 行），本行仅刷新实现指针。

## Related Files

- `agents/sdd-observer.agent.md`（新；mirror `.specify/agents/templates/sdd-observer.agent.md` 字节相同）
- `shared/declarations/facts/journal-format.yaml`（新；mirror 同名）
- `scripts/python/journal-utils.py`（新；mirror 同名；help/version/未知选项合规）
- `skills/external/sdd-loop-driver/SKILL.md`（新增 § SDD Observer；mirror 同名）
- `skills/external/sdd-loop-driver/references/observer-lifecycle.md`（新；mirror 同名）
- `skills/external/sdd-loop-driver/references/stage-prompts.md`（一行指针）
- `tests/contract/test_sdd_observer_agent.py`、`test_sdd_observer_lifecycle.py`、`test_journal_engine.py`（新）
- `tests/contract/test_fast_fail_discipline.py`（preset 17 → 18、bounded 19 → 20）、`test_sdd_loop_driver_skill.py`（H2/mirror pins）、`test_non_regression_070.py`（两处 H2 追加 pin）
- `tests/fixtures/sdd-observer/`（新：line/tamper/dual-line/failure 构建器）
- `docs/reference/skills/sdd-loop-driver.md`（追加观察者生命周期一节）
- 四份 per-tool render：`.qoder/agents/sdd-observer.agent.md`、`.claude/agents/sdd-observer.md`、`.github/agents/sdd-observer.agent.md`、`.opencode/agents/sdd-observer.md`
- `tests/contract/test_sdd_observer_lifecycle.py` 的边界行与 `.specify/specs/096-sdd-observer-agent/test-evidence/`（证据集）

## Status Criteria

- [X] SC-001…SC-007 在 `verification.md` 各有状态行；final 路径判据全部 pass（review-repair r1 落盘；checker `accept`：`test-evidence/review-repair-r1-closure-acceptance.txt`、`test-evidence/review-repair-r2-closure-acceptance.txt`）
- [X] `journal-format.yaml` 通过声明层校验，引擎读点可定位（`test-evidence/journal-format-harness.txt`；`harness-triple-check --action verify` 无 NEW finding）
- [X] 非阻塞、客观性与缺口三类反例测试全部转红（`test-evidence/sc003-non-blocking.txt`、`objectivity-red-legs.txt`、`pointer-drills.txt`、`gap-drill.txt`）
- [X] `/speckit.status` 摘要字段集零新增（`test-evidence/digest-boundary.txt`：delta EMPTY）
- [X] 镜像与 per-tool 副本无新漂移（`test-evidence/render-verify.txt`：`sync-mirrors --check` exit 0；四副本存在且携带 fast-fail 子句）
