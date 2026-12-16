# Feature Detail: Deterministic Checklist Gate（确定性 checklist 校验门）

**Feature ID**: 127
**Name**: Deterministic Checklist Gate（确定性 checklist 校验门）
**Description**: 为 checklist 阶段补齐确定性校验门与机械 lint：在 `scripts/python/` 新增只读确定性 checklist 校验器（CHK 编号连续性、可追溯、禁起首、`file:line` 解析）与三条机械 lint（FR/SC scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用）；修正 checklist 模板缺 Readers/Reading scenario（G-checklist-reader 首跑必败）与 soft cap 40 和 FR/delivery/task 规模区间的冲突；接入 create-checklist 工作流并对 checklist 阶段确定性算子与 `pre-analyze --stage` 划界；相邻修复 create-checklist Wrap-up 缺 `--feature` 与 sanitize unknown-residue 修复入口指向 `/speckit.sanitize --lane layout`；按双身份镜像/副本/编译面机制同步并配定向守卫。
**Status**: Draft
**Created**: 2026-12-16
**Last Updated**: 2026-12-16（requirements 落盘：28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；validator status ok 0/0；flow-class lookup execution/-/declaration；pre-analyze --stage requirements pass；E3 not-run-docs-only；127 行注册与表头同趟编辑）

**Readers**: spec-kit 框架维护者、参与 SDD 工作流的代理与下游项目的 checklist 使用者——需要核对 Feature 127（Deterministic Checklist Gate（确定性 checklist 校验门））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。
**Reading scenario**: 当需要核对 Feature 127（Deterministic Checklist Gate（确定性 checklist 校验门））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `127-deterministic-checklist-gate` (2026-12-16, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `deterministic-checklist-gate` with ID 127). Motivation: 2026-12-16 feedback 消化的四条 backlog（行 377 / 381 / 389 / 372）指出 checklist 阶段缺确定性校验器、模板缺读者声明导致 `G-checklist-reader` 首跑必败、soft cap 40 与 FR/delivery/task 规模区间冲突、缺三条机械 lint（scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用），以及两处相邻点（create-checklist Wrap-up 缺 `--feature`；sanitize migrate unknown-residue 修复入口未指 `/speckit.sanitize --lane layout`）。

The feature establishes: a read-only deterministic checklist validator engine in `scripts/python/` (candidate `scripts/python/validate-checklist.py`, sibling of `validate-requirements.py` / `validate-tasks.py`) covering CHK numbering continuity, traceability, forbidden leading forms and `file:line` resolution; sibling mechanical lint for the three named families; template/methodology convergence (Readers/Reading scenario lines; soft cap 40 vs delivery/task ranges in one owner); workflow wiring into `create-checklist` with an explicit checklist-stage operator boundary (default: pre-analyze `--stage` roster unchanged); mechanism-side fixes for `--feature` in compiled Wrap-up lines and the sanitize unknown-residue repair entry; and framework-source-first mirror/distribution with targeted guards.

## Latest Review

Requirements 阶段（2026-12-16，无人值守自行裁决并记录）：

- **委托原文逐字承载**：`**Input**` 五段引文（§1.1 授权行 + §1.2 四条 backlog 原文块）逐字保留原语言与标点，回译比对记录于 `test-evidence/verbatim-check.txt`（FR-001、SC-008）。
- **校验器契约**：`scripts/python/validate-checklist.py`（候选路径）只读确定性引擎；接口含位置参数、`--requirements`、`--repo`、`--json`、`-h/--help`、`--version` 与未知选项拒绝；退出码 0/1/2；四类检查 `chk-contiguous` / `traceability` / `forbidden-leading` / `file:line`（FR-003…FR-009）。
- **机械 lint**：三条 lint（`scope-predicate-drift`、`modal-verb-consistency`、`credential-channel-cross-reference`）落 `scripts/python/` 同族引擎/模块，规则与闭合词汇由 checklist-methodology 单一定义点拥有（FR-010…FR-014）。
- **模板与方法指引缺口**：模板补 `**Readers**:` / `**Reading scenario**:`（前 40 非空行、非空值、可过 G-checklist-reader 首跑）；soft cap 40 与 FR/delivery/task 区间冲突在唯一 owner 收敛为可判定规则；模板不含 spec 本地占位（FR-015…FR-017、A-05、A-06）。
- **工作流接线与划界**：create-checklist 生成后调用校验器并处置 verdict；checklist 阶段确定性算子默认**划界**（`pre-analyze --stage` 保持 requirements/plan/tasks，读数由校验器提供；如需纳入须记录决策与证据）；create-checklist Wrap-up 在机制侧补 `--feature` 并重编译（FR-018…FR-020、A-04、A-07）。
- **相邻修复**：sanitize-materials 的 layout/migration 指引点名 `/speckit.sanitize --lane layout` 为 `unknown-residue` 修复入口（FR-021）。
- **双身份与守卫**：框架源先行、镜像/命令副本/编译面按既有机制同步、fresh init 分发验证、定向守卫测试与既有钉值同趟更新（FR-022…FR-025）。

门读数：`validate-requirements` status ok（0 error / 0 warning；391 行 / 37 definition rows / 5 shared strings）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 0 advisory）；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/127-deterministic-checklist-gate/requirements.md` — 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs; Flow Class `execution`; commission originals preserved verbatim in `**Input**`.
2. Deterministic checklist validator direction: read-only `scripts/python/` engine, house interface contract (`-h/--help`/`--version`/unknown option/exit 0/1/2/`--json`), four check labels with red/green fixtures and tests (FR-003…FR-009).
3. Mechanical lint direction: scope-predicate-drift, modal-verb-consistency, credential-channel-cross-reference with closed vocabularies and red/green fixtures owned by checklist-methodology (FR-010…FR-014).
4. Template & methodology gaps: Readers/Reading scenario lines pass `G-checklist-reader` first run; soft cap 40 vs FR/delivery/task ranges converged in one owner; template stays neutral (FR-015…FR-017).
5. Workflow wiring & boundary: create-checklist invokes validator and records verdict; checklist-stage deterministic operator boundary recorded (default: `pre-analyze --stage` unchanged); create-checklist Wrap-up gains `--feature` via manifest/recompile (FR-018…FR-020).
6. Adjacent fixes: sanitize-materials names `/speckit.sanitize --lane layout` as the `unknown-residue` repair entry (FR-021).
7. Dual identity & distribution: framework-source-first, mirror/copy/compile sync, fresh init fixture distribution, targeted guards without weakening existing pins (FR-022…FR-025).

## Implementation Notes

- 本阶段为 requirements 阶段：只落规格、检查清单、特性注册与 dated 证据；未改任何框架源/镜像或测试。
- 固定身份 127 / `deterministic-checklist-gate` 沿用派发简报 §0；未运行 `create-new-requirements.sh`（spec 目录由驱动 scaffold，就地填写）。
- requirements 阶段默认裁决（A-01…A-15）待 clarify 复扫与 plan 细化；`pre-analyze --stage` 划界与 soft cap 规则方向可在 clarify/plan 依实证修订并留证。
- 测试预算：文档型阶段，E3 stage-status 记 `not-run-docs-only`（stage_base=`3152eaa216f281b881e5df14ca68180fac3e142c`）。

## Future Evolution Suggestions

- 若后续 checklist 阶段需要更强门禁，可在 clarify/plan 依实证评估把 checklist 纳入 `pre-analyze-check.py --stage` 或表达式算子表，并同步声明层与受钉测试。
- 若 lint 词表在多个项目出现误报模式，可经 feedback 机制积累样本后在方法指引 owner 修订闭合词汇，而非在引擎内加项目特例。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/127-deterministic-checklist-gate.md
- Requirements: .specify/specs/127-deterministic-checklist-gate/requirements.md
- Quality Checklist: .specify/specs/127-deterministic-checklist-gate/checklists/requirements.md
- Evidence: .specify/specs/127-deterministic-checklist-gate/test-evidence/（measurements-2026-12-16.txt / flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / verbatim-check.txt / requirements.jsonl）
- Candidate framework sources (to touch in implementation): `scripts/python/validate-checklist.py`（新引擎 + 镜像）、lint 载体（`scripts/python/`）、`templates/checklist-template.md`（+ 镜像）、`shared/guidelines/checklist-methodology.md`（+ 镜像）、`skills/internal/create-checklist/SKILL.md`（+ 镜像）、`skills/internal/sanitize-materials/SKILL.md`（+ 镜像）、`scripts/python/run-determination.py` 与 `scripts/python/probe-utils.py` 相关生成面（若采用 manifest/重编译修复）、定向测试守卫

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-16 | requirements | Draft | 28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；validator `status ok` 0 error / 0 warning（391 行 / 37 definition rows / 5 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 0 advisory）；E3 `not-run-docs-only`（stage_base=3152eaa216f281b881e5df14ca68180fac3e142c）；Feature 127 行 + 本详情文件已注册；绑定待 clarify 复扫（A-12） |
