# Feature Detail: Gitignore Discipline（忽略纪律）

**Feature ID**: 125
**Name**: Gitignore Discipline（忽略纪律）
**Description**: 在 constitution 与 instructions 中增加一个完整流程，让 Spec Kit 框架充分尊重项目 `.gitignore` 及其 pattern：项目 ignore 规则是版本控制排除的权威载体；除封闭例外外，agent 不得创建、遗留、暂存或提交未被 `.gitignore` 覆盖且非意图交付物的文件；流程覆盖创建前分类 → 落盘前忽略校验 → 暂存/提交前门控 → 清理与例外；规则正文落唯一 owner 页，宪法与 instructions 只承载原则/流程摘要与指针；以确定性守卫使约束可判定，并经框架源模板/镜像/init 分发给下游；不改既有 owner 正文、不新增服务。
**Status**: Draft
**Created**: 2026-12-14
**Last Updated**: 2026-12-14（requirements 阶段读数：23 条 FR / 10 条 SC / 14 assumptions / 10 RS / 6 EP；validator ok 0 error / 0 warning；pre-analyze pass；E3 not-run-docs-only）

## Overview

Standalone Feature registered at the requirements stage of line `125-gitignore-discipline` (2026-12-14, per the dispatch brief's fixed identity). Motivation: agents generate temporary files not covered by the project `.gitignore`, and those files get committed to git accidentally. The user commissioned a complete flow in constitution and instructions so the framework fully respects the project's `.gitignore` and its patterns, eliminating the failure at the rule level.

The feature establishes the principle (project ignore rules are the authoritative carrier of the project's will about version-control exclusion; framework and agents must respect them), the complete instructions flow (before creating → before writing → before staging/commit → cleanup and exceptions), a single owner page for the rule body (OSOT; constitution/instructions hold principle/summary plus pointers only), deterministic guard direction (candidate-path three-state judgment with `git check-ignore` as the single oracle and red/green counterexamples), a closed exception set, and framework-source distribution (template/mirror/init/instructions refresh) under the self-hosting two-hats discipline.

## Latest Review

Requirements 阶段（2026-12-14，无人值守自裁决）：

- **委托原文逐字承载**：`**Input**` 逐字保留派发简报 §1 原文（含 `@.gitignore` 原样），Commission Fidelity 遵守（FR-001）。
- **宪法形态（默认）**：新增一条独立原则（与 XVII Directory Governance 并列互补），只承载原则 + 指针；双落地契约与守卫计数同趟更新（FR-002…FR-004、FR-020、A-03）。
- **完整流程四阶段**：创建前分类 → 落盘前忽略校验（`git check-ignore` 单一 oracle）→ 暂存/提交前门控（三态判定 + `git add -f` 例外）→ 清理与例外（FR-005…FR-009、A-04）。
- **OSOT owner 落点（默认）**：新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）；既有 owner 页保留 scope 并指针互引；定义点计数 = 1（FR-010、FR-011、A-02）。
- **机械守卫**：候选路径三态判定 + 红/绿反例；判决由程序给出，经唯一入口 `scripts/bash/run-tests.sh` 运行（FR-013、FR-014、A-05）。
- **例外封闭集**：原子写临时文件 / 库或 OS 临时目录 / 带日期记录 / 显式 `git add -f` 授权 / 仓外路径（FR-015、A-07、A-08）。
- **双落地与分发**：框架源（templates / shared owner page / `.specify/.gitignore` template）经既有镜像、init 与 instructions 刷新到达下游与 live 副本（FR-019、FR-020）。

门读数：`validate-requirements` status ok（0 error / 0 warning；357 行 / 33 definition rows / 2 shared strings，doc-order pass）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 10 预期 missing-path advisory）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/125-gitignore-discipline/requirements.md` — 23 FR / 10 SC / 14 assumptions / 10 RS rows / 6 EPs; Flow Class `execution`; the delegation original preserved verbatim in `**Input**`.
2. Constitution rule: a principle that project `.gitignore` and its patterns are the authoritative carrier of project will for version-control exclusion; hard prohibition on creating/leaving/staging/committing unignored non-deliverable files outside the closed exceptions; two verification points; pointer to the single owner page (FR-002…FR-004).
3. Instructions complete flow: four stages (create-time classification, pre-write ignore check, pre-staging/pre-commit gate, cleanup & exceptions) with pointer wiring to artifact-commit-step, confirmation-gates, temp-directory-discipline, directory-governance, owner page and phase commands (FR-005…FR-009).
4. OSOT boundaries: one owner page for the rule body; existing owner pages retain their scopes; only pointer-additive cross-links and guard pin updates (FR-010…FR-012).
5. Deterministic guard direction: candidate-path three-state judgment (`git check-ignore` as the single oracle), red/green counterexamples, a deterministic staging check reachable by commit-producing flows, closed exception set, tracked/non-git degradation (FR-013…FR-017).
6. Distribution & self-hosting: framework-source templates/shared page ride existing mirrors, `specify init` and instructions refresh; double-landing contract and guard pins updated in the same change; zero new mechanisms (FR-018…FR-023).

## Implementation Notes

- **规则正文单一定义点**：宪法与 instructions 只放摘要 + 指针；不复述 owner 页细则或既有 owner 的规则表（FR-010、FR-011）。
- **统一忽略语义**：以 `git check-ignore` 为唯一 oracle，不实现自定义 pattern 匹配器（A-06）。
- **不改既有流程与正文**：既有 owner 页只做指针加法；`confirmation-gates.md` 判据与 `scan-temp-usage.py` 规则不变（FR-011、FR-012、FR-021）。
- **两顶帽子**：规则落框架源（templates / shared / init 路径），镜像由 `sync-mirrors.py` 生成，不手改 `.specify/` 镜像（FR-019）。
- **例外封闭**：五项为例外下限且封闭，增补须修订 owner 页（FR-015、A-07）。
- **本阶段为文档型阶段**：不跑测试；后续阶段经唯一入口 `scripts/bash/run-tests.sh` 采集守卫证据。

## Future Evolution Suggestions

- 若后续出现更多 git 宿主或非 git 项目形态，可评估在 owner 页补充显式降级细则，而不改变默认硬约束。
- 若仓内出现高频「宽 pattern 误伤记录」案例，可评估在 owner 页扩展例外条件的判定示例。
- 若既有 `git-utils` 保存命令需要与门控衔接，可按指针加法补注，不在本线重写其正文。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/125-gitignore-discipline.md
- Requirements: .specify/specs/125-gitignore-discipline/requirements.md
- Quality Checklist: .specify/specs/125-gitignore-discipline/checklists/requirements.md
- Evidence: .specify/specs/125-gitignore-discipline/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / measurements-2026-12-14.txt / verbatim-check.txt / requirements.jsonl）
- Owner page (to create in implementation, default): `shared/guidelines/gitignore-discipline.md`
- Guard (to create in implementation, default): `tests/contract/test_gitignore_discipline.py`

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-14 | requirements | Draft | 23 FR / 10 SC / 14 assumptions / 10 RS rows / 6 EPs；validator `status ok` 0 error / 0 warning（357 行 / 33 definition rows / 2 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 10 预期 advisory）；E3 `not-run-docs-only`（stage_base=aaccec31d）；Feature 125 行 + 本详情文件已注册；绑定待 clarify 复扫（A-10） |
