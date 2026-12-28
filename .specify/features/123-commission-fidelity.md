# Feature Detail: Commission Fidelity（委托保真）

**Feature ID**: 123
**Name**: Commission Fidelity（委托保真）
**Description**: 把「原文即准」从零散习惯推广为一条待落位原则（Principle XXV 草案入规格、不直接改宪法）加一份完整纪律 owner 文档（规范载体、保真台账字段封闭集、要件四类与删除判别程序、回译程序、适用面映射），并以定向契约测试锁住 owner 文档形态与指针一致性；映射只声明不接线，不新增 linter / 评分器 / 登记系统 / 流程步骤，宪法落位由线后干净上下文子代理执行 `/speckit.constitution`。
**Status**: Ready for Review
**Created**: 2026-12-10
**Last Updated**: 2026-12-10（implement 完成：`closure-acceptance-check` accept，`Planned → Implemented`）；2026-12-28（remediation: review PASS，REC_W4 文本修复，状态 `Implemented → Ready for Review`）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 123（Commission Fidelity（委托保真））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 123（Commission Fidelity（委托保真））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Standalone Feature registered at the requirements stage of line `123-commission-fidelity` (2026-12-10, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `123-commission-fidelity`). Motivation: every flow restates the user's commission before acting — a thinking summary, a task brief, a dispatch payload, a cross-language translation — yet no fidelity obligation exists on that chain. The user's real `/speckit.docs` case is the measured failure: a commission's range quantifier (「多种」 terraform design patterns), quality constraint (「精准」), audience (「供其他项目参考借鉴」) and entry point (「可以先从 remote_state 入手」) were narrowed or dropped across two hops, and none of the losses had a detectable carrier, because the original was never preserved as a canonical artifact.

This feature delivers the principle as a **pending-landing draft** (into the spec, never into the constitution within this line), the full discipline as a new owner document under `shared/definitions/`, a declared (not wired) applicability mapping over the repo's existing restatement surfaces, and a targeted structural contract test. The constitution landing (final numbering, version adjudication, template sync) is performed afterwards by a clean-context subagent running `/speckit.constitution` with this line's artifacts as input.

## Latest Review

Review（2026-12-10）四段 + ARC 全部通过（P0 0 / P1 2 / P2 5；code gate allow；ARC agree final_path 5/5）；2026-12-28 remediation 修复 REC_W4 两处文本并执行两载体 `Implemented → Ready for Review`。

Clarify 复核（2026-12-10，无人值守自裁决，5 问 5 答）：
1. **映射边界**：「欠台账」标注是映射时刻的现状读数，不构成待办 / 改动指令 / 义务施加；判定 = SC-007 变更集交集为空 + SC-005 映射行可解析（A-03 复核；缺口存续到后续接线特性）。
2. **台账载体**：session 条目与 task brief 只是承载位置，台账随载体共存、保留与回收随载体既有生命周期；不新建存储 / 索引 / 第二状态面；载体不是字段语义 owner（FR-009 补句）。
3. **边界可判定**：XV（评审不复述枚举）/ XXII（变更集无锚点 / 检查点新增）/ XIV（SC-006 与 FR-019 计数 = 1）/ IX（SC-007 允许集 + FR-024）逐边界补「判定方式」，不新增断言类。
4. **落位交接契约**：入参 = 草案逐字文本 + owner 文档路径 + A-08 编号 / 版本裁决权；落位后 Sync Impact Report 记载来源；owner 按名称引用原则、不引用编号（落位后无需回写）；本规格不回写；XXV 非编号预留（FR-028 补契约）。
5. **绑定复扫**：reuse-first 门复扫保留绑定 `123`——相邻候选（`038` / `053` / `062` / `073` / `074` / `120`）与既有候选均不以「委托转述保真」为范围。

门读数：`validate-requirements` status ok（0 error / 0 warning；344 行 / 38 definition rows，doc-order pass）；`pre-analyze-check --stage requirements` decision=pass（0 error / 23 预期 missing-path advisory）。

## Key Changes

1. Requirements artifact landed: `.specify/specs/123-commission-fidelity/requirements.md` — 28 FR / 10 SC / 10 assumptions / 4 runtime-stack rows / 6 execution premises; Flow Class `execution`; the delegation original preserved verbatim in `**Input**`.
2. Principle XXV「Commission Fidelity（委托保真）」carried as a pending-landing draft with six obligation bullets and Rationale; `.specify/constitution.md` explicitly untouched (FR-003).
3. New owner document specified: `shared/definitions/commission-fidelity-definitions.md` (framework source, mirrored to `.specify/shared/definitions/` via `sync-mirrors.py`) owning the canonical-artifact rule, the fidelity-ledger field closed set, the four load-bearing classes with the deletion discriminator, the four-step back-translation procedure, and the applicability mapping.
4. Mapping adjudicated as **declaration, not wiring**: six named contact points (run-agent dispatch payload; stage-prompts skeleton and brief; create-plan / create-tasks / create-requirements restatement surfaces; review records) are marked owes / does-not-owe by path, and none of those files may change in this line (A-03, FR-018).
5. Targeted structural contract test specified at `tests/contract/test_commission_fidelity.py` covering owner-document sections and closed sets, ledger value-domain completeness (including negative cases), one `changes` example plus one `unchanged` counterexample per class, the four back-translation steps, mapping coverage of the declared contact-point set, and principle-to-owner pointer consistency.
6. Clarify 复核（2026-12-10）：映射行语义（现状读数、非改动指令）、台账与 session/brief 载体的从属关系、四条宪法边界的判定方式句、`/speckit.constitution` 交接契约（入参 / 回指 / 不回写 / 非编号预留）与绑定复扫结论均写回 requirements.md。
7. Plan 落盘（2026-12-10）：`plan.md`（Constitution Check 24 行，IV `Partial (justified)`；Decision Tensions T-001 映射只声明不接线 / T-002 原则不落位宪法 / T-003 结构测试是唯一机械守卫；Expected Artifact Set standard 17 成员；Fact Impact Sweep 9 类零 `affected`）、`research.md`（Q1–Q8 / M-01…M-12 / C-D1…C-D4）、`data-model.md`（E-1…E-6 / I-01…I-12 / V-01…V-17）、`quickstart.md`（落位入参与期望 S-1…S-3）、`feature-ref.md`（共享交付根 1 条）与 5 份契约（C-01…C-28，与 FR-001…FR-028 一一对应）；EP-004…EP-006 全部实测转 `verified`。
8. Tasks 落盘（2026-12-10）：`tasks.md` 32 任务 / 8 相位（Setup 2 / Foundational 2〔守卫 18 函数 + 红跑〕/ US1 7 / US2 7 / US3 3 / US4 1 / US5 2 / Polish 8）；Tests Mode ON（宪法 IV + VII 模板类条款）；28/28 条款绿点各认领一次（coverage 预检 claimed 28 / FR 28/28 / uncovered-beyond-baseline 0）；`coverage-baseline.txt` 已冻结；PLAN-EDIT minor（`principle-and-owner.contract.md` C-02 traceability 改用 18 函数名册名）；三门读数见 `test-evidence/tasks-gates.txt`；维持 `Planned`。
9. Implement 交付（2026-12-10，pkg1–pkg3）：owner 文档 `shared/definitions/commission-fidelity-definitions.md` 五节成文（12944 B / 117 行），镜像 `.specify/shared/definitions/commission-fidelity-definitions.md` 经同步引擎生成、逐字节一致（139 files，相对编辑前基线零新增漂移）；守卫模块 `tests/contract/test_commission_fidelity.py`（18 函数）先红（15/18 结构缺失，`test-evidence/red-first-2026-12-10.txt`）后绿（唯一入口 18 passed，`test-evidence/green-run.txt`），失败名相对冻结基线零新增；「不是 linter」边界审计成文（`test-evidence/guard-boundary-audit.txt`：只判文档结构与封闭集、零写仓库树、无运行时检测/网络）；范围读数 ⊆ 允许差异集 ①–⑥、`.specify/constitution.md` 与六个接触点文件零改动；SC-006 与 FR-019 的规范性定义正文计数 = 1（例外集逐项归类）；`verification.md` 成文（SC 矩阵、smoke 三字段、红跑记录、范围读数与落位交接披露）；`tasks.md` T023–T032 sigil 收口。

## Planned Delivery

Plan 已完成（2026-12-10）。交付集与镜像义务见 `.specify/specs/123-commission-fidelity/plan.md` § `### Expected Artifact Set`（17 成员：11 项 standard-spec-stage、2 项 feature-delivery〔owner 文档 + 镜像〕、1 项 pinned-test〔`tests/contract/test_commission_fidelity.py`〕、2 项 lifecycle-target、1 项 requirements 只读修改票）与 § `### Mirror Obligations`（shared 对，无新增漂移判据）；事实影响扫描见同文件 § `## Fact Impact Sweep`（9 类事实、零 `affected`）。A-09 的契约测试路径裁定沿用缺省单一路径；EP-004 / EP-005 / EP-006 均已在本阶段实测转 `verified`（证据 `test-evidence/plan-measurements.txt`）。

## Implementation Notes

- **不落位宪法**：本线 MUST NOT 修改 `.specify/constitution.md`；原则以「待落位原则草案」形态留在规格，落位由线后 `/speckit.constitution` 执行（FR-003、FR-028）。
- **映射只声明不接线**：`skills/internal/run-agent/`、`skills/external/sdd-loop-driver/references/stage-prompts.md`、`skills/internal/create-plan|create-tasks|create-requirements/`、`templates/commands/review.md` 与 `skills/internal/review-feature-quality/` 在本线零改动（FR-018）。
- **One Source of Truth 层级**：运行时 owner = owner 文档；规格与原则草案 = 设计来源（dated design source）；测试字面量 = 测试钉值；其余位置按路径引用（A-04、FR-025）。
- **两顶帽子**：owner 文档落框架源 `shared/definitions/`，经 `scripts/python/sync-mirrors.py` 同步到 `.specify/shared/definitions/`；MUST NOT 只手写副本（FR-004）。
- **零新增机制**：不新增 linter / 评分器 / 登记系统 / 流程步骤 / 功能性脚本 / 新目录；执行形态 = 评审 + 定向契约测试（FR-024，Principle IX）。
- **相对判据**：镜像以「相对编辑前无新增漂移」、测试以「失败名相对冻结基线零新增」计，不以「全绿」作判据（FR-027）。

## Future Evolution Suggestions

- **接线特性**：在 owner 文档的映射声明之上，让 run-agent 派发载荷与 stage-prompts brief 实际内嵌原文块并执行回译校验（本线只声明，不接线）。
- **宪法落位**：线后干净上下文子代理执行 `/speckit.constitution`，以本规格 + owner 文档为输入，裁决最终编号与 `x.y.z.ddd` 版本，并同步宪法模板与 `manage-constitution` 的 MUST-include 清单。
- **词汇表登记**：`Commission Fidelity（委托保真）` / `Fidelity ledger（保真台账）` / `Load-bearing classes（要件四类）` 可经词汇表渐进登记动作申请为正式术语（`.specify/glossary.md` 在本线只读）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/123-commission-fidelity.md
- Requirements: .specify/specs/123-commission-fidelity/requirements.md
- Quality Checklist: .specify/specs/123-commission-fidelity/checklists/requirements.md
- Evidence: .specify/specs/123-commission-fidelity/test-evidence/（flow-class-lookup.txt / requirements-validator.txt / measurements-2026-12-10.txt / requirements.jsonl）
- Owner document (to create in implementation): `shared/definitions/commission-fidelity-definitions.md` + `.specify/shared/definitions/commission-fidelity-definitions.md`
- Contract test (to create in implementation): `tests/contract/test_commission_fidelity.py`

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-10 | requirements | Draft | 28 FR / 10 SC / 10 assumptions / 4 RS rows / 6 EPs；validator `status ok` 0 error / 0 warning（334 行 / 38 definition rows / 0 shared strings）；flow-class lookup `execution` / `-` / `source=declaration`；E3 `not-run-docs-only`；Feature 123 行 + 本详情文件已注册；绑定待 clarify 复扫（A-06） |
| 2026-12-10 | clarify | Draft（当时读数） | 5 问 5 答入 FR-009 / FR-028 / §边界 / A-03；reuse-first 复扫保留绑定 123；validator `status ok` 0 error / 0 warning（344 行 / 38 definition rows，doc-order pass）；pre-analyze --stage requirements `pass`（0 error / 23 预期 advisory）；E3 `not-run-docs-only`；证据 `test-evidence/clarify-gates.txt` / `clarify.jsonl` |
| 2026-12-10 | plan | Planned | plan 产物集落盘（plan / research / data-model / quickstart / feature-ref / 5 contracts 28 条款）；Constitution Check 24 行（IV Partial justified）；三门：pre-analyze `pass`（0 error / 56 advisory）、overlap `decision=overlap`（089 nested-path 目录级声明，如实记录）、decision-tensions 0 error；E3 `not-run-docs-only`；证据 `test-evidence/plan-gates.txt` / `plan-measurements.txt` / `plan.jsonl` |
| 2026-12-10 | tasks | Planned | `tasks.md` 32 任务 / 8 相位；Tests Mode ON（宪法 IV + VII 模板类条款；守卫 = 18 函数结构契约模块，Foundational 先红后绿）；28/28 条款绿点各认领一次（coverage claimed 28 / FR 28/28 / uncovered-beyond-baseline 0）；`coverage-baseline.txt` 冻结；validate-tasks PASS 0/0、decomposition proceed（28/32）、pre-analyze `pass`（0 error / 66 预期 advisory）；PLAN-EDIT minor（C-02 traceability 函数名）；E3 `not-run-docs-only`；证据 `test-evidence/tasks-gates.txt` / `tasks.jsonl` / `coverage-accounting.txt` |
| 2026-12-10 | implement（收口包 pkg3 / T026 登记复核） | Planned | 实现读数登记：owner 文档 12944 B 五节 + 镜像 139 files 逐字节一致（零新增漂移）；守卫 18/18 经唯一入口全绿、失败名相对冻结基线零新增、红跑 15/18 为结构缺失先行；边界审计（C-23 四类）成文；范围读数 ⊆ ①–⑥、宪法与六个接触点文件零改动；SC-006 / FR-019 计数 = 1；范围与交接披露见 `verification.md`。状态保持 `Planned`——`Implemented` 迁移归 implement 收尾提交 |
| 2026-12-10 | implement（收口包 pkg3 收尾提交） | Implemented | `closure-acceptance-check.py` 对候选收尾树复跑 `verdict=accept`（`final_path` 5/5 pass、四项完成条件全真、`waived` 空集）；payload `test-evidence/closure-verdict.json` + 读数身份行 `test-evidence/stage-evidence-index.md`（`CLOSURE_READING_COMMIT=04dbd495b39e85f78fe9cdc33ec40cd138deca2a`）与本翻转同批落账；32 任务行收口（全 `[X]`，无 `[~]`）；18/18 守卫绿；镜像零新增漂移；SC-007 记 `partial`（框架阶段记账口径偏差，已披露 ladder，不阻断 supporting 路径的闭合）；quickstart S-1 复跑记录在 `notes/quickstart-run.md` |
| 2026-12-28 | review / remediation | Ready for Review | REC_W4 文本修复（requirements SC-007 ⑤ 引用、plan V-01…V-17）；两载体 `Implemented → Ready for Review` |
