# Feature Detail: Documentation Pattern Discipline（文档模式化与索引纪律）

**Feature ID**: 124
**Name**: Documentation Pattern Discipline（文档模式化与索引纪律）
**Description**: 为文档空间确立两条可判定纪律：R1 文档只写抽象设计模式、具体信息（枚举/计数/阈值/字面量/版本/清单/schema）由代码或机器工件自记录、文档只按路径/锚点指针引用（owner 文档、带日期记录、测试钉值三类豁免，主体集 = `docs/` 文档空间与 docs 命令/两技能产出）；R2 文档开头声明 Readers/Purpose、每份文档可被根入口或所属区域 `index.md` 到达（无孤儿）、链接路径可解析且断链在 `/speckit.docs` reconcile 中检出、单一机器可读索引裁决为 docs 根索引层并由 reconcile 维护。规范正文唯一落位 `docs/concepts/documentation-model.md`，命令/技能按指针引用；至少一个既有 pytest 守卫覆盖 R2 可机械面；不新增 linter 服务/常驻进程，不收敛既有语料（冻结基线）。
**Status**: Planned
**Created**: 2026-12-11
**Last Updated**: 2026-12-11（tasks 落盘：tasks.md 34 任务行 / 9 相位（Setup 3 / Foundational 2 / US1 4 / US2 2 / US3 2 / US4 2 / US5 4 / US6 8 / Polish 7）；Tests Mode ON；绿点 31/31；三门读数见 `test-evidence/tasks-gates.txt`）

## Overview

Standalone Feature registered at the requirements stage of line `124-docs-pattern-discipline` (2026-12-11, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `124-docs-pattern-discipline`). Motivation: the documentation space has structural and lifecycle governance (create-docs baseline and reconcile loop, notes lifecycle, diagram obligation 087, link repair, audit) but lacks two content/navigation disciplines the user commissioned: documents must carry abstract design patterns rather than second copies of owner-recorded concrete facts, and documents must be navigable — readers declared, every document indexed, links resolvable, one machine-readable index for agents.

This feature establishes the two rules as decidable requirements with mechanical guard directions: the normative text lands exactly once in `docs/concepts/documentation-model.md` (or its declared child owner); `/speckit.docs` and create-docs / improve-docs reference it by pointer and gain the index-maintenance / verification duties; at least one existing-style pytest contract test under `tests/contract/` guards R2's mechanical parts (link resolvability / index coverage / Readers+Purpose declaration), with R1's mechanical carrier adjudicated at plan.

## Latest Review

Requirements 阶段（2026-12-11，无人值守自裁决）：

- **R1 判别规则**：两问可复算——owner 问（唯一 owner 是否可指认）+ 漂移问（owner 变化时文本是否过时）；两问皆「是」= 具体事实，只可指针引用或带 `Source:`（[[STR-001]]）指针的派生投影；无法指认 owner → 不得入文（FR-004）。
- **R1 四例边界**：owner 文档 / 带日期记录 / 测试钉值三类豁免 + 主体集 = `docs/` 文档空间与 docs 命令、两技能产出；封闭四项，MUST NOT 增删（FR-007…FR-011）。
- **R2 索引单一 owner 裁决**：docs 根索引层（根入口 `README.md` 导航 + 各区域 `index.md`）为唯一全量机器可读索引；Documentation Map 保留为环境级关键文档指针表，不做第二份全量索引（FR-015、A-04）。
- **R2 声明形态**：复用既有 reader 面基线（`**Readers**:` / `**Reading scenario**:`），Purpose 由 Reading scenario 或等价扩展承载（FR-012、A-06）。
- **既有语料处置**：冻结基线 + 相对判据（零新增）；本线不收敛语料，收敛由后续 `/speckit.docs` 运行执行（FR-023、A-08）。

门读数：`validate-requirements` status ok（0 error / 0 warning；380 行 / 33 definition rows / 1 shared string，doc-order pass）；`flow-class-check --action lookup` → `flow_class=execution`、`flow_type=-`、`source=declaration`；`pre-analyze-check --stage requirements` decision=pass（0 error / 11 预期 missing-path advisory）。

Clarify 阶段（2026-12-11，无人值守自裁，无提问；Mode A）：

- **索引 owner 去重路径**：维持 docs 根索引层；Map 只留环境级关键文档行、刷新归 `/speckit.instructions`、角色句落位 documentation-model R2 节、计数 = 1，不新建 `docs/index.md`（FR-015）。
- **`Source:` 文法**：单行、字面量标记 + 恰一个反引号仓库根相对路径（可选 `#anchor`）、多 owner 多行、表格列不允许；路径解析由 R1 守卫判红，锚点不宣称机械保证（FR-005、Edge Cases）。
- **存量处置口径**：记账不修复——冻结基线文件即具名记账载体，不建 TODO 工件；收敛归后续 `/speckit.docs`（FR-023）。
- **守卫切分**：pytest 承接五个可机械面（链接/孤儿零新增/声明/Source 指针/owner 地标），评审维度承接锚点与语义判断（FR-006、FR-020）。
- **owner 页落位纪律**：增量节 + 既存节字节级不变 + 仓库路径/节锚点引用；owner 页受边界①豁免但新增节须指针化，存量重复记基线观察（FR-017）。
- **A-09 复扫**：保留绑定 124（115–123 无重叠主题）。

Clarify 门读数：`validate-requirements` status ok（389 行 / 33 definition rows，doc-order pass）；`pre-analyze-check --stage requirements` decision=pass（0 error / 15 预期 advisory）；追加后 Clarifications Q 行 6 → 12（append-only）；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/124-docs-pattern-discipline/requirements.md` — 23 FR / 10 SC / 12 assumptions / 9 runtime-stack rows / 6 execution premises; Flow Class `execution`; the delegation original preserved verbatim in `**Input**` and the R1/R2 rule texts carried verbatim in § 规则正文.
2. R1 requirements: pattern-vs-fact discrimination rule (two questions), closed reference forms (pointer-only; `Source:` marker as [[STR-001]]), four boundary entries (three exemptions + subject set), and at least one named mechanical guard direction (FR-003…FR-011, FR-020).
3. R2 requirements: Readers/Purpose declaration aligned with the existing reader-face baseline; index reachability with no orphans and same-change indexing; path-resolvable links with reconcile detection; single-owner machine-readable index adjudicated to the docs root index layer; index maintenance and consistency check owned by the reconcile (FR-012…FR-016).
4. Placement and wiring: R1/R2 normative text lands once in `docs/concepts/documentation-model.md`; docs command and the two skills reference it by pointer and only gain incremental duties — existing flows are not rewritten (FR-017, FR-018).
5. Two-hats delivery: command copies via `regen-command-copies.py`, skill mirrors via `sync-mirrors.py` (FR-019); range is closed to the declared allowed set (FR-022, SC-008).
6. Guard and honesty: at least one pytest guard for R2's mechanical parts via `run-tests.sh`; three red counterexamples required (copied enumeration / orphan / broken link); existing-corpus gaps frozen as baseline rather than declared green (FR-020, FR-021, FR-023, SC-003, SC-010).

## Planned Delivery

Plan 已运行（2026-12-11，`.specify/specs/124-docs-pattern-discipline/plan.md`）：交付面收敛为——`docs/concepts/documentation-model.md`（R1/R2 增量节 + Readers/Purpose 两行，既有节字节级不变）、`templates/commands/docs.md`（Outline 内 `###` 指针子节 + 索引维护/检查义务，副本经 `regen-command-copies.py` 扇出）、`skills/external/create-docs/SKILL.md`（baseline 非编号索引义务 + Reconcile Loop R2/R6 增量）、`skills/external/improve-docs/SKILL.md`（证据/验证段指针与声明检查，镜像经 `sync-mirrors.py`）、`tests/contract/test_docs_pattern_discipline.py`（五面机械守卫，新建）、`tests/contract/test_expression_compatibility.py`（既有 improve-docs 允许条目的日期化修订句，断言零变更）。Expected Artifact Set = standard；零新脚本、零新目录。

## Implementation Notes

- **不落宪法改动**：本线只引用宪法 X / XIV / XV / XVII / XVIII / XIX，不做规则正文复述（§ 既有约束）。
- **既有流程不重写**：create-docs / improve-docs 只增补指针与 reconcile 义务（FR-018）。
- **零新增机制**：不新增 linter 服务 / 常驻进程 / 评分器 / 流程步骤；守卫 = 既有 pytest（FR-020）。
- **相对判据**：既有语料 R2 缺口、镜像与测试失败名一律冻结基线，名称/集合级比较，不以全绿作判据（FR-023）。
- **自指**：本线交付文档自身遵守 R1/R2；本规格作为设计来源不回写（A-12）。

## Future Evolution Suggestions

- **语料收敛**：收尾后运行一次 `/speckit.docs` 全量 reconcile，按分层确认把 91 份正式文档的 Readers/Purpose 声明与缺失区域 `index.md` 收敛到 R2 基线。
- **锚点完整性**：若后续把标题锚点纳入机械检查，扩展 `docs-utils.py` 的链接检查或守卫模块（plan/implement 期裁定，A-07）。
- **R1 检查器深化**：在 duplicate 面与契约测试之外，如出现高价值漂移案例，再评估更深的 owner 复制检出（不引入常驻服务）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/124-docs-pattern-discipline.md
- Requirements: .specify/specs/124-docs-pattern-discipline/requirements.md
- Quality Checklist: .specify/specs/124-docs-pattern-discipline/checklists/requirements.md
- Evidence: .specify/specs/124-docs-pattern-discipline/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / pre-analyze.txt / measurements-2026-12-11.txt / verbatim-check.txt / requirements.jsonl / clarify-facts.txt / clarify-gates.txt / clarify.jsonl）
- Plan: .specify/specs/124-docs-pattern-discipline/plan.md
- Plan Artifacts: research.md / data-model.md / contracts/（5 份）/ quickstart.md / feature-ref.md
- Evidence (plan): .specify/specs/124-docs-pattern-discipline/test-evidence/（research-measurements.txt / plan-gates.txt / plan-audit.md）
- Tasks: .specify/specs/124-docs-pattern-discipline/tasks.md
- Evidence (tasks): .specify/specs/124-docs-pattern-discipline/test-evidence/（tasks-gates.txt / coverage-accounting.txt / tasks.jsonl）；coverage-baseline.txt
- Owner page (to extend in implementation): `docs/concepts/documentation-model.md`
- Guards (to create in implementation): `tests/contract/test_docs_pattern_discipline.py`（缺省路径，A-07）

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-11 | requirements | Draft | 23 FR / 10 SC / 12 assumptions / 9 RS rows / 6 EPs；validator `status ok` 0 error / 0 warning（380 行 / 33 definition rows / 1 shared string）；flow-class lookup `execution` / `-` / `source=declaration`；pre-analyze `--stage requirements` pass（0 error / 11 预期 advisory）；E3 `not-run-docs-only`；Feature 124 行 + 本详情文件已注册；绑定待 clarify 复扫（A-09） |
| 2026-12-11 | clarify | Draft | Mode A 无人值守自裁（6 条 Clarifications 行追加，Q 6→12）：索引 owner 去重路径 / `Source:` 文法 / 存量记账口径 / 守卫切分 / owner 页落位纪律；A-09 复扫保留绑定；回写 FR-005/006/015/017/020/023 + Edge Cases + A-04/05/07/08/09；validator `status ok`（389 行 / 33 definition rows，doc-order pass）；pre-analyze `--stage requirements` pass（0 error / 15 预期 advisory）；E3 `not-run-docs-only`（`test-evidence/clarify.jsonl`） |
| 2026-12-11 | plan | Planned | 五份契约（23 主条款 + 8 子条款，clauses=31 与门读数一致）；Expected Artifact Set standard（4 modify 共享根 + 1 新建守卫 + 2 镜像 + 4 副本 + 2 pinned-test + 2 lifecycle）；Mirror Obligations 基线 rc 0；Fact Impact Sweep 1 affected（PA7 日期化修订）/ 8 coincidental；pre-analyze --stage plan pass（0 error / 35 预期 advisory）；overlap / decision-tensions 读数见 test-evidence/plan-gates.txt；E3 not-run-docs-only |
| 2026-12-11 | tasks | Planned | tasks.md 34 任务行 / 9 相位（Setup 3 / Foundational 2 / US1 4 / US2 2 / US3 2 / US4 2 / US5 4 / US6 8 / Polish 7）；Tests Mode ON（宪法 IV + VII template-only 条款；守卫 = 五面结构契约模块，T005 先红）；绿点 31/31 条款各认领一次（coverage 预检 claimed 31 / FR 23/23 / uncovered-beyond-baseline 0）；命令模板含再生成副本任务（T019）与技能镜像任务（T019 / T028 复核）；validate-tasks PASS 0 error / 0 warning；decomposition proceed（fr=23 / task rows=34）；pre-analyze --stage tasks pass（0 error / 38 预期 missing-path advisory，clauses=31）；冻结 spec 内 coverage-baseline.txt（787 行 / 785 名）；E3 not-run-docs-only；状态维持 Planned（implement 未开始） |
