# Feature Detail: SDD Loop Efficiency（SDD 循环效率）

**Feature ID**: 136
**Name**: SDD Loop Efficiency（SDD 循环效率）
**Description**: 降低 SDD 驱动与子代理工具往返开销、消除驱动会话上下文过载与监听阻塞，并降低定向守卫测试的进程启动开销：阶段提示词骨架的工具批处理与阅读最小化纪律（stage-prompts 第②段唯一 owner + 确定性守卫）、driver 上下文预算与阈值前受控交接/重入护栏（复用状态脊/loop-state/reentry，保持 HR4/HR5/HR9）、写包并行准入与纯证据/文档小包合并的 verifier 成本收敛（worktree-per-write-line + wp-gate 确定性校验 + C-074 如实报告 + 每包独立校验不破）、定向测试调用约定（efficiency-model §2 唯一 owner，`--workers 4` / `--serial`，全量槽位维持默认并行，不改 086/098 契约）；不新增第二套机制/存储/注册表/运行时/依赖，不放宽质量门或哨兵语义。
**Status**: Draft
**Created**: 2026-12-22
**Last Updated**: 2026-12-22（requirements 落盘：FR-001…FR-023 / SC-001…SC-008 / Shared Strings 7 条 / A-01…A-13 / RS-001…RS-007 / EP-001…EP-008；validator status ok 0 error / 0 warning；flow-class lookup execution / - / source=declaration；pre-analyze --stage requirements decision=pass（0 error / 0 advisory，feature detail 建立后复核）；E3 not-run-docs-only stage_base=`a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`；Total Features 127 → 128）

**Readers**: spec-kit 维护者、SDD 驱动代理与测试运行器维护者——需要核对 Feature 136（SDD 循环效率）的问题范围、需求契约、阶段状态与交付面的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定。
**Reading scenario**: 当需要核对 Feature 136 的当前状态与阶段证据、四个效率方向的关键变更、需求摘要或相关文件路径时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `136-sdd-loop-efficiency` (2026-12-22, per the commission's fixed identity 136 / slug `sdd-loop-efficiency`).

Motivation: Feature 135's live run exposed three compounding efficiency costs — fragmented per-file tool reads and round trips, driver session context inflation to ~925k of 1M accompanied by ~56 minutes of delayed watcher tool_result delivery, write packages serialized in `shared-tree` (effective=1) despite non-overlapping write potential, and full `-n auto` worker spawn overhead on every targeted guard invocation. This feature lands minimal, guarded increments on four existing owner surfaces (stage prompt skeleton, driver state-awareness/lifecycle, decomposition scheduling/verification, test-budget invocation convention) without adding any second store, registry, scheduler, daemon, runtime or dependency.

## Latest Review

Requirements 阶段（2026-12-22，无人值守自裁决）：

- **方向 1（工具批处理与阅读最小化）**：唯一运行时 owner = `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段；新增禁止 `sed`/`cat`/`grep`/`echo` 碎片读取、优先 `Read`/`Grep`/`Glob` 或单次脚本批量提取、合并同批只读检查、按需行段读取、批量落笔后一次跑门五类条款；相邻 surface 仅指针/受守卫投影；确定性守卫 + 变异红跑（FR-002…FR-004、SC-001）。
- **方向 2（Driver 上下文预算与防延迟交付）**：详细 owner = `references/state-awareness.md` + `SKILL.md` 运行期指针；禁止回读大 raw/整份 evidence、摘要不超过既有小文件阈值、只消费脚本摘要/`loop-state.py snapshot` 投影；80% 配置窗口或宿主压缩事件先到即写状态脊交接并置 `reentry-required`，复用既有重入/恢复通道；保持 HR4/HR5/HR9 与 watcher 判定/退出码（FR-005…FR-008、SC-002）。
- **方向 3（写包并行准入与 verifier 成本收敛）**：`decomposition-model.md` §13/§15 定义就绪 + `owned_paths` 不相交 + 合法进程承载 + 预算允许 ⇒ `write_isolation=worktree` 并发，`shared-tree` 串行须闭集理由码+证据+读数三元组；`wp-gate.py` 增量 WG 校验；纯证据/文档小包按封闭判据合并，合并后每包仍恰一 fresh-context verifier 写 E6 verdict；C-074 如实报告（FR-009…FR-014、SC-003、SC-004）。
- **方向 4（定向测试调用开销）**：`efficiency-model.md` §2 为调用约定唯一 owner；单测/极小选择 `--serial`，定向小集 `--workers 4`，全量槽位 `run-tests.sh --full --names-out` 默认并行；调用面投影受 drift 守卫；不改 `scripts/bash/run-tests.sh` 默认行为与 086/098 契约（FR-015…FR-018、SC-005）。
- **横切**：单一 owner / 复用-first / 不建第二机制 / 镜像零漂移 / 既有钉住测试同步不削弱 / 委托原文逐字 / 范围闭合 / 不 push（FR-001、FR-019…FR-023、SC-006…SC-008）。

门读数：`validate-requirements.py` status ok（0 error / 0 warning；349 行 / 31 definition rows / 7 shared strings；七项检查全 pass）；`flow-class-check.py --action lookup --unit-id "spec:136-sdd-loop-efficiency"` → `flow_class=execution`、`flow_type=-`、`source=declaration`（rc 0）；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error / 0 advisory，feature detail 建立后复核；fr=23 sc=8）；E3 行 `status=not-run-docs-only`（stage_base=`a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`）。

证据：`test-evidence/{flow-class-lookup-before.txt, flow-class-lookup.txt, requirements-validator.txt, pre-analyze.txt, requirements.jsonl, verbatim-check.txt, measurements-2026-12-22.txt, candidate-binding.txt}`。

## Key Changes

1. Requirements artifact landed: `.specify/specs/136-sdd-loop-efficiency/requirements.md` — FR-001…FR-023 / SC-001…SC-008 / Shared Strings / Assumptions / Runtime Stack / Execution Premises; Flow Class `execution`; commission original preserved verbatim in `**Input**`.
2. Direction 1: tool-batching & read-minimization discipline owned by `stage-prompts.md` § 第②段, with deterministic guard, pinned-test updates and mutation drill (FR-002…FR-004).
3. Direction 2: driver context budget discipline and pre-threshold handoff via existing state spine / `reentry-required` / reentry path, watcher late-delivery re-derivation via `--once`/snapshot, HR4/HR5/HR9 preserved (FR-005…FR-008).
4. Direction 3: write-package parallel admission (`write_isolation=worktree` default for ready disjoint write packages), deterministic `wp-gate.py` validation, truthful C-074 reporting (FR-009…FR-011, FR-014).
5. Direction 3: closed merge rule for small pure-evidence/doc write packages with one independent E6 verifier per resulting package; VI/SD semantics unchanged (FR-012, FR-013).
6. Direction 4: single invocation-convention owner in `efficiency-model.md` §2; call-site surfaces carry `--workers 4` / `--serial` / full-slot default projections under drift guard; runner behavior and 086/098 contracts untouched (FR-015…FR-018).
7. Cross-cutting: one-source-of-truth/reuse-first/no second mechanism, mirror zero drift, pinned tests updated without weakening, commission fidelity and scope closure (FR-001, FR-019…FR-023).

## Planned Delivery

- **Expected artifact set**: pending `/speckit.plan` (`.specify/specs/136-sdd-loop-efficiency/plan.md` § `### Expected Artifact Set`)
- **Fact impact sweep**: pending `/speckit.plan` (`.specify/specs/136-sdd-loop-efficiency/plan.md` § `## Fact Impact Sweep`)

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/136-sdd-loop-efficiency.md
- Requirements: .specify/specs/136-sdd-loop-efficiency/requirements.md
- Quality Checklist: .specify/specs/136-sdd-loop-efficiency/checklists/requirements.md
- Evidence: .specify/specs/136-sdd-loop-efficiency/test-evidence/（flow-class-lookup-before.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / requirements.jsonl / verbatim-check.txt / measurements-2026-12-22.txt / candidate-binding.txt）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-22 | requirements | Draft | FR-001…FR-023 / SC-001…SC-008 / Shared Strings 7 / A-01…A-13 / RS-001…RS-007 / EP-001…EP-008；`validate-requirements.py` status ok（0 error / 0 warning；349 行 / 31 definition rows / 7 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；`pre-analyze-check.py --stage requirements --repo .` decision=pass（0 error / 0 advisory after detail）；E3 `status=not-run-docs-only`（stage_base=`a7fce6aaf444f694ac2db22a59942d4a67d8eb2b`）；Total Features 127 → 128；`create-new-requirements.sh` 未运行（固定身份手工 scaffold） |
