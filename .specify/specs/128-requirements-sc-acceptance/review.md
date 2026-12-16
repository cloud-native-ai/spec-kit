# SDD 评审报告（四段 + ARC）— round 2（修复后复评）：128-requirements-sc-acceptance（Requirements SC Acceptance（需求模板与 SC 验收门））

> **评审区间（REVIEW INTERVAL，round 2 — 声明式区间推进）**：`REVIEW_BASE=fe42d3166f78b200eacf8036fc195ba8566817b8`（short `fe42d3166`，不变）；`REVIEW_HEAD=6dba1bc73bac982f349678cd14b484878067d320`（short `6dba1bc73`，修复轮头）。**声明式区间推进**：round 1 的 `REVIEW_HEAD=db1e4ecbdea4caa8091ae28126308365f3f0605f`（short `db1e4ecbd`）被修复提交 `f173a0bf1` + 记录提交 `6dba1bc73` 的超集 delta 取代——不是静默漂移。修复重检子区间 = `4ffa160ab..6dba1bc73`（review round 1 收尾之后、修复与记录提交：15 files，+9741/−30；其中 10 个非证据文件 + 5 个修复证据文件）。区间内外的记录/评审提交 `1e7499bdb` / `b4a21f116` / `6c5b78b9e` / `c977ae828` / `4ffa160ab` 按既有外推口径记录（实现 U4 记录、评审 round 1 产物、round 1 wrap-up 收尾记录、措辞修正——记录提交，非实现增量）。定向测试选择 `targeted-set-v1` 的 `stage_base=6dba1bc73`。
>
> 本报告按 `/speckit.review` 的固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。代码段记录另落 `.specify/specs/128-requirements-sc-acceptance/code-review.md`（round 2）；round 1 记录已归档于 `code-review-20261216T112919Z.md`。

## Round 1 superseded verdict（历史块，已取代）

| 字段 | 值 |
|---|---|
| Round 1 date | 2026-12-16 |
| Round 1 interval | `REVIEW_BASE=fe42d3166`；`REVIEW_HEAD=db1e4ecbd`；定向 245 文件（`stage_base=db1e4ecbd`） |
| Round 1 verdict | 过程 `pass`（P1×1 F5、P2×1 F7）/ 制品 `pass`（P1×2 F3 / F4、P2×1 F6；覆盖率 85/85）/ 实现 `blocked`（P0×2 F1 / F2；定向 173 failed / 5085 passed / 3 skipped，6 个基线外新失败名）/ 代码段 `blocked`（blocking 2 / important 1 / suggestion 2 / praise 2；receipt 98 / 69 / 29 / 0；gate `deny`）/ ARC `accept`（final 3/3，claimed `Implemented` → `agree`）；迁移 `Implemented → Ready for Review` **refused**（named refusal literal `blocking-unresolved`） |
| Round 1 findings | **P0 2 · P1 3 · P2 2**（F1…F7：F1 4 个既有 clause-form 单测回归；F2 2 个 isomorphism 守卫回归；F3 checklist `SC-999` 使三阶段 pre-analyze fail + SC-003 失真；F4 SC-005 零新增失败仅手挑 17 文件套件背书；F5 GATE-1 手挑清单而非 targeted-set-v1 机械派生；F6 SC-007 计数/清单漂移 2 路径；F7 completion gate 缺终态 pre-analyze 读数 + dangling-id 散文误报） |
| Superseded by | 修复提交 `f173a0bf1`（review 回环 1：F1–F7 + 两条 code-review suggestion 修复）与记录提交 `6dba1bc73`，以及本次 round-2 复评 |
| 被取代声明 | round 1 的 verdict、区间头与发现状态由本 round-2 报告取代；其代码段意见全文保留在归档 `code-review-20261216T112919Z.md`。本文件为当前有效评审记录。 |

## 裁决摘要（Overall verdict，round 2）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（增量；无新增发现；F5 本线关闭；framework-level 反馈候选维持开放） |
| 制品段 | `pass`（增量；F3 / F4 关闭复验；F6 具名测点关闭 + 残余表态；F7 verification 级关闭 + 工具摩擦表态；覆盖率 85 / 85，missing: none） |
| 实现段 | `pass`（F1 / F2 独立复验关闭；固定模块 40 passed / 0 failed，rc 0；53 文件定向集 39 failed / 748 passed，`comm -13` = 0，FIXED 6 / NEW 0；smoke 59 passed rc 0） |
| 代码段 | `not-evaluated`（round-2 record：blocking 0 / important 0 / suggestion 0 / praise 4；receipt changed 124 / judged 70 / skipped 54 / gap 0；receipt 输出 `verdict=not-evaluated`——51 `generated` + 3 `non-code-file` 合法跳过，跳过不计覆盖信用，非拒绝；`report --summary --file code-review.md` `gate=allow`，退出 0） |
| ARC | checker `verdict=accept`；`final_path` pass 3 / total 3；claimed `Implemented` → comparison **`agree`**（迁移后复核仍 `accept` / `agree`，claimed `Ready for Review`） |
| 迁移判定 | **`Implemented → Ready for Review` executed**（四条件全真；两载体同提交更新；上一等级验证留痕见 §2.5） |
| 发现计数（round 2） | **新增 0**；round 1 关闭 5（F1 / F2 / F3 / F4 / F5 本线）；P2 F6 / F7 逐条表态（残余 / 工具摩擦接受，不在本轮实现） |

**结论**：修复轮关闭了 round 1 的两条 P0 与三条 P1。独立复验确认：固定模块经唯一入口实跑 `40 passed / 0 failed`（rc 0，失败名清单 0 条），round 1 的 6 个红名全部转绿；53 文件 `targeted-set-v1` 定向集（`stage_base=6dba1bc73`）复跑 `39 failed / 748 passed`（rc 1），39 个失败名逐个 ∈ 冻结基线 285，`LC_ALL=C comm -13` 为空（**FIXED 6 / NEW 0**）。制品修补核验：`checklists/requirements.md:44` 已无未定义 `SC-NNN` 字面，`pre-analyze-check` 三阶段全 `decision=pass`（errors=0）；`verification.md` SC-003 / SC-005 / GATE-1 读数与终态树一致并载机械派生 selected-set 读数；`tasks.md` GATE-1 已改为 `targeted-set-v1` 机械派生并记录 `selection_basis`（`validate-tasks.py` PASS，45 行 / Tests Mode ON 不变）；`plan.md` FIS F10 归类对齐（`test_pre_analyze_clause_form.py` affected；`test_isomorphism_map.py` 扫描面）；`validate-requirements.py` 0 error。代码段 round 2 无 blocking / important（gate `allow`）；ARC `accept`（final 3/3）；四条件合取成立 → 执行 `Implemented → Ready for Review`。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 128 / `128-requirements-sc-acceptance` |
| Requirement Name | Requirements SC Acceptance（需求模板与 SC 验收门） |
| Related Feature | Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（`git branch -r --contains 6dba1bc73` 为空；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 6dba1bc73:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `128-requirements-sc-acceptance` |
| Commit SHA | `6dba1bc73bac982f349678cd14b484878067d320`（short `6dba1bc73` = REVIEW_HEAD，修复轮头）；评审运行时 HEAD = `6dba1bc73`（worktree 起点 clean；本评审产物未提交） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/128-requirements-sc-acceptance` |
| Review Date | 2026-12-16 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC，round 2 增量复评；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x64（5.10.134）；`/usr/bin/python3` 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `6dba1bc73`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | stage-runner 派发载荷（stream-json；external——驱动运行时目录，不在 worktree 内；本报告以会话内派发文本为准） |
| Run id | `r20261216T075252Z-128a`（沿状态脊） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 365 | `.specify/specs/128-requirements-sc-acceptance/requirements.md` | 22 FR / 10 SC（final 3 / supporting 7）/ 14 A / 8 RS / 8 EP / 11 澄清 Q；`**Input**` 逐字承载 60/211/306 chars |
| plan.md | 484 | `.specify/specs/128-requirements-sc-acceptance/plan.md` | 26 行 Constitution Check / 4 Decision Tensions / EAS 77 成员 / FIS F10 归 affected 6 files + 扫描面 / EP 8 行 / 自身覆盖表 10/10 SC |
| research.md | 37 | `.specify/specs/128-requirements-sc-acceptance/research.md` | M-1…M-12 实测 / D-1…D-8 决策 / R-1…R-3 风险 |
| data-model.md | 132 | `.specify/specs/128-requirements-sc-acceptance/data-model.md` | E-1…E-10 / V-1…V-5 / I-1…I-9 |
| contracts/ ×4 | 33 / 33 / 33 / 27 | `.specify/specs/128-requirements-sc-acceptance/contracts/` | 34 条款 C-101…C-109 / C-201…C-206 / C-301…C-309 / C-401…C-410 |
| quickstart.md | 107 | `.specify/specs/128-requirements-sc-acceptance/quickstart.md` | Scenario 0 已执行 + Scenario 1–5 前提清单 + teardown |
| feature-ref.md | 51 | `.specify/specs/128-requirements-sc-acceptance/feature-ref.md` | FR→条款 22 行 / SC→证据 10 行 / 0 未映射 |
| tasks.md | 392 | `.specify/specs/128-requirements-sc-acceptance/tasks.md` | 45 任务行（全 `[X]`）/ 9 相位 / Tests Mode ON / GATE-1 改为 `targeted-set-v1` 机械派生 + `selection_basis` |
| verification.md | 477 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | 红跑五键块（42 names）/ SC-001…SC-010 行 / smoke 三键 / Scope readings（192 路径，具名测点 db1e4ecbd）/ GATE-1 机械派生复跑读数 / 终态 pre-analyze 读数 / HARD_GATE 两行 |
| checklists/requirements.md | 48 | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` | requirements 质量清单；:44 `unknown-sc` 注记已改为不写未定义 SC 字面 |
| checklists/requirements-quality-2026-12-16.md | 101 | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md` | 40 CHK / 11 组高风险面 |
| checkpoints/ 01–07 | — | `.specify/specs/128-requirements-sc-acceptance/checkpoints/` | 7 份阶段 checkpoint（schema 齐备） |
| test-evidence/ | — | `.specify/specs/128-requirements-sc-acceptance/test-evidence/` | 阶段证据 + `analyze/merged-report.md` + round 1 `review-*` 证据 + 修复 round `review-repair-*` 证据 + round 2 `review2-*` 证据 + `review.jsonl`（round 2 E3 行）+ `review-r1.jsonl`（round 1 原行） |
| 框架源 ×11 | — | `templates/requirements-template.md`、`templates/plan-template.md`、`shared/guidelines/requirements-guidelines.md`、`shared/workflow/acceptance-hardening.md`、`shared/workflow/expression-gates.md`（F2 措辞已改）、`shared/declarations/facts/driver-gate-roster.yaml`、`skills/internal/create-requirements/SKILL.md`、`skills/internal/create-plan/SKILL.md`、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`、`scripts/python/validate-requirements.py`、`docs/reference/commands/requirements.md` | 三节契约 / 例外 owner / 覆盖语义 / 门禁实现 / 校验器第七标签 / 接线；镜像 10 对 + docs 无镜像 |
| 守卫与 fixture | — | `tests/contract/test_requirements_sections_contract.py`（430）· `test_tech_agnostic_exception_contract.py`（334）· `test_sc_acceptance_gate_contract.py`（597）· `test_requirements_sc_scope_contract.py`（425）· `tests/unit/test_pre_analyze_clause_form.py`（F1 fixture 兼容）· 4 受钉测试重钉 · 26 新 fixture + 7 既有 fixture | 4 新契约模块 59 用例；`_class_scoped` 收紧与 C-404 fresh-init 断言加强（round-1 suggestions） |
| 生命周期载体 ×2 | — | `.specify/features/128-requirements-sc-acceptance.md`、`.specify/features.md`（128 行） | 两载体 `Implemented → Ready for Review`（本次 round 2 迁移执行；表头与数据行同趟） |
| 评审产物 | — | `.specify/specs/128-requirements-sc-acceptance/review.md` · `code-review.md` · `code-review-20261216T112919Z.md` | 本报告 + round-2 代码段记录（receipt 124 / 70 / 54 / 0；blocking 0 → gate `allow`）+ round-1 代码段记录归档（receipt 98 / 69 / 29 / 0；blocking 2 → gate `deny`） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1–6 | requirements → clarify → plan → tasks → checklist → analyze（R1–R4 / 3 repair / 7 确认 HIGH 全闭合 / integrate；checkpoints 01–06） | 提交 `1ea8eff48`…`8b39bcf5e`；`test-evidence/{requirements,clarify,plan,tasks,checklist,analyze}.jsonl`；checkpoint 06 = `fe42d3166`（REVIEW_BASE） | 与 round 1 §1 同（手工 scaffold spec 固定身份 128；checklist attempt1 504 重试；analyze 驱动侧补跑 Wrap-up——已披露） |
| 7–9 | implement pkg1–pkg7 + integrate + U4（E2 基线 11092 passed / 285 failed 冻结；红跑 42 missing-subject；45/45 `[X]`；两载体 `Implemented` 于 `935b9d983` 提前翻转，具名偏差） | 提交 `ff8d8eafb`…`b4a21f116`；`baseline-failed.txt`（sha256 `d7399d05…0cfbfc`）；`test-evidence/{e2-baseline-run,red-first-2026-12-16,smoke-2026-12-16,closure-verdict}.txt/json`；checkpoint 07 | 与 round 1 §1 同（两载体提前翻转具名偏差；GATE-1 当时为手挑 17 文件清单——已由 round 1 F5 登记并由修复轮改机械派生） |
| 10 | review round 1（blocked） | 提交 `6c5b78b9e`（评审产物）+ `c977ae828`（wrap-up records + receipt）+ `4ffa160ab`（时间线措辞修正）；`test-evidence/review-*`；`review.jsonl`（E3 round 1）；`code-review.md`（blocking 2 → gate deny）；ARC accept / agree；迁移 refused（`blocking-unresolved`）；P0 2 / P1 3 / P2 2 | 派发写面只列 `review.md` + `test-evidence/`（当轮按组合规则写 `code-review.md` 并披露） |
| 11 | **review-repair-r1（回环 1）**：修 P0 F1/F2 + P1 F3/F4/F5（+ P2 F6/F7）+ 2 条 suggestion | 提交 `f173a0bf1`（15 files 中的 10 个非证据：`tests/unit/test_pre_analyze_clause_form.py` 6 行 fixture；`shared/workflow/expression-gates.md` + 镜像；`tests/contract/test_sc_acceptance_gate_contract.py` C-304 断言同步；`checklists/requirements.md:44`；`tasks.md:31` GATE-1 机械派生；`plan.md` FIS F10；`verification.md` SC-003/SC-005/SC-007/GATE-1/终态 pre-analyze 读数；`tests/contract/test_tech_agnostic_exception_contract.py` + `test_requirements_sc_scope_contract.py` suggestions）+ 提交 `6dba1bc73`（`test-evidence/review-repair-{r1.md,gates.txt,selection.txt,targeted.txt,targeted.names.txt}`） | PLAN-EDIT ×1 minor（plan.md FIS F10 归类，已申报）；framework-level F5 建议未越界修改（具名反馈候选）；C-304 断言同步属就地纠正已披露（owner 路径 + 覆盖语义章节措辞，在契约边界内） |
| 12 | **review round 2（本次）**：四段增量复评 + ARC + 独立复验 | `review2-*` 证据（fixed-modules / selection / targeted / new-failures / gates / guard-strength / smoke-run / arc / arc-post-migration / code-review-steps）；`review.jsonl`（round-2 E3 行）+ `review-r1.jsonl`；`code-review.md` round 2（round 1 归档 `code-review-20261216T112919Z.md`）；两载体迁移 `Ready for Review` | 写面 = `review.md` / `code-review*.md` / `review.jsonl` / `review-r1.jsonl` / `test-evidence/review2-*` + 迁移成立时的两载体 + Wrap-up 记账与 receipt；未改需求/计划/契约/代码/测试/宪法；PLAN-EDIT 无；未 push |

**过程段结论（round 2）：`pass`（增量，不阻断）。** 修复提交 `f173a0bf1` 严格落在修复轮写面内：既有 fixture 兼容（F1）、owner 表指针措辞（F2，源 + 镜像）、契约断言边界内同步（C-304）、checklist 注记去未定义字面（F3）、GATE-1 机械派生（F5）、FIS F10 归类（F4）、verification 读数刷新（F3/F4/F6/F7）；无需求/契约语义改动（`requirements.md` 与 34 条款 0 触碰）、无断言削弱、无越界代码；`sync-mirrors.py --check` rc 0；`pre-analyze-check` 三阶段 pass；`validate-requirements` 0 error；`validate-tasks` PASS（45 行 / Tests Mode ON 不变）。round-1 发现状态维持，**无新增发现**；F5 的 framework-level 建议（templates/tasks-template.md / implement-feature 技能）与 F7 的 `dangling-id` 散文扫描工具摩擦维持为具名反馈候选（§5），不在本线实现。

## 2. Findings Summary

| Severity | Round-2 new | Carried open (round 1) | Closed in round 2 | Definition |
|----------|------:|------:|------:|------------|
| P0 | 0 | 0 | 2（F1 / F2） | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 0 | 0 | 3（F3 / F4 / F5 本线；F5 的 framework-level 建议留作具名反馈候选） | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 0 | 0 | 2（F6 具名测点复验；F7 verification 级；残余与工具摩擦逐条表态见 §3） | Quality-of-life. Compounding gains across many specs. |

| Category | Round-2 new | Closed in round 2 |
|----------|------:|------:|
| Template | 0 | 0 |
| Command Prompt | 0 | 0 |
| Automation / Scripts | 0 | 1（F1） |
| Workflow | 0 | 2（F5、F7） |
| Documentation | 0 | 4（F2、F3、F4、F6） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `fe42d3166f78b200eacf8036fc195ba8566817b8` | `git-delta-review.sh base --spec .specify/specs/128-requirements-sc-acceptance --since fe42d3166 --head 6dba1bc73`（explicit） |
| Head commit | `6dba1bc73bac982f349678cd14b484878067d320` | `REVIEW_HEAD`（round 2 声明式推进） |
| Base source | `explicit` | `base` / `triage` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `124` / `70` / `54` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（changed 124 vs round 1 的 98：新增 round-1 评审/收尾记录、修复提交与修复证据） |
| Segment verdict | `not-evaluated`（非结论、非拒绝：54 个 changed 文件为合法跳过——51 `generated` + 3 `non-code-file`；跳过不计覆盖信用。blocking = 0） | `receipt` 输出 `verdict=not-evaluated` |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 0 / praise 4；`gate=allow`，退出 0 |
| Reason, when one applies | 见 Segment verdict 同格（`not-evaluated` 的理由）；gate 无拒绝 | 同上 |
| Uncommitted scope | 记录内披露原文：`> **未提交范围（未评审）**: 9 个未提交路径未计入本次评审对象（.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc.json, …review2-targeted.txt）；本回执不对该范围给出任何结论。`（9 件 = receipt 时刻的 `review2-*` 证据；记录与归档自身按流程排除；提交后这些路径成为评审证据） | `code-review.md` 披露句 |
| Record | `.specify/specs/128-requirements-sc-acceptance/code-review.md` | 非交互五步路径（base → triage → start → note ×4 → receipt → report；capture 按框架帽 `skipped hat=framework`） |
| Archive | `.specify/specs/128-requirements-sc-acceptance/code-review-20261216T112919Z.md` | `start` 输出（round 1 record 轮转归档） |

代码段 round-2 意见正文在 `code-review.md`：**praise 4**（round-1 blocking F1 关闭质量；round-1 blocking F2 关闭质量 + C-304 边界内同步；round-1 suggestion 1 的 `_class_scoped` 收紧；round-1 suggestion 2 的 C-404 fresh-init 断言加强）；**blocking 0 / important 0 / suggestion 0 / nitpick 0 / question 0**。skip 54 件 = 51 `generated`（`test-evidence/*` 47 件 + `exec-quant/records/*` 1 + `feedback/*` 1 + `session/*` 1 + `retention/closeout/*` 1）+ 3 `non-code-file`（`checkpoints/07-implement.md`、`review.md`、`code-review.md`）；跳过不计覆盖信用；gap 0。round 1 的 blocking 2 与 important 1 已由修复提交关闭，round 2 记录不再含 blocking（迁移条件 (c) 满足）；round 1 归档记录不计入当前门禁输入。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 85 成员 = plan EAS 77 具名成员（standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2）+ 后段阶段制品 8（`checklists/requirements-quality-2026-12-16.md` + `checkpoints/01…07-*.md`） | plan `### Expected Artifact Set` + 本切片阶段规则（standard spec stage：requirements/plan/tasks/contracts/data-model/quickstart/verification + research/feature-ref 并入） |
| Coverage line | `85 / 85` — missing: none | 本轮逐成员存在性复算：EAS 77/77 在位（`verification.md` § EAS named members 逐路径存在）、后段 8/8 在位；FR 22/22、条款 34/34、SC 10/10 有映射 |
| Missing members | none | — |
| Segment verdict | `pass`（增量；无新增发现；F3 / F4 关闭复验；F6 / F7 逐条表态见 §3） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| — | — | — | — | round 2 无新增发现；round 1 的 P1 F3 / F4 已关闭（复验：§3 表）；P2 F6 / F7 逐条表态（§3 P2 表态） |

**五维读数（round 2）**：**完备性** 85/85（EAS 77 + 后段 8 全在位）；**内部一致性**——FR→条款 22/22、条款→任务 34/34、SC→证据 10/10、两载体状态一致（迁移前均 `Implemented`，迁移后均 `Ready for Review`）、镜像零漂移（`sync-mirrors.py --check` rc 0，六对 + 投影 byte-identical；`expression-gates.md` 源/镜像 `cmp` rc 0）、`pre-analyze-check --stage requirements|plan|tasks` 全 `decision=pass errors=0`（round 1 的 F3 三阶段红已清）；**可追溯性**——22 FR 全部有任务行承载；45 任务行全 `[X]`（0 `[ ]` / 0 `[>`] / 0 `[~]`）；10 SC 均有状态行与证据指针；SC-001/002/003（final）pass；红跑五键块有效；smoke 三键有效；**依赖与前提**——EP-001…EP-008 全 `verified`；Inherited Blockers 16 行全处置；Runtime Stack 8 行与 Joint acceptance 行齐备；**验收诚实**——SC-003 / SC-005 终态读数与终态树一致；SC-005 读数由 `targeted-set-v1` 机械派生 439 文件集背书（206 failed all ∈ 基线 285，`comm -13` 空）；SC-007 `partial`（supporting）带完整五字段 ladder，读数具名量测点 `db1e4ecbd`（残余披露见 §3 P2 表态）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `fe42d3166f78b200eacf8036fc195ba8566817b8` | 同 §2.1（`git-delta-review.sh base`，explicit） |
| Head commit | `6dba1bc73bac982f349678cd14b484878067d320` | `REVIEW_HEAD`（round 2 声明性推进） |
| Base source | `explicit` | 派发声明与 `base` 输出一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py -q` | `verification.md:18` 逐字；本评审复跑同命令 |
| Smoke exit code | `0`（复跑 59 passed in 7.96s） | `test-evidence/review2-smoke-run.txt`；原记录 `smoke-2026-12-16.txt`（59 passed，exit 0）一致 |
| Smoke evidence path | `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-smoke-run.txt`（存在且非空；原 `smoke-2026-12-16.txt` 亦存在非空） | 本评审复跑捕获 + `verification.md:20` |
| Scope and regression verdict | **范围：pass**——修复子区间 `4ffa160ab..6dba1bc73` 15 文件全部落在修复写面（10 个非证据：F1 fixture、F2 expression-gates 源+镜像、C-304 断言同步、两条 suggestion 测试文件、checklist 注记、tasks GATE-1、plan FIS F10、verification 读数；5 个修复证据）；无越界代码、无需求/契约语义改动。**回归：pass**——① 固定两模块经唯一入口独立复跑：`40 passed`（rc 0；失败名清单 0 条），round 1 的 6 个红名全部转绿；② 53 文件 `targeted-set-v1` 定向集（`stage_base=6dba1bc73`）复跑：parallel `39 failed / 747 passed` + serial `1 passed / 787 deselected` = **39 failed / 748 passed**（rc 1），39 个失败名逐个 ∈ 冻结基线 285，`comm -13 = 0`，round 1 的 6 个新名全部消失（**FIXED 6 / NEW 0**）。 | `test-evidence/review2-fixed-modules.txt`、`review2-fixed-modules.names.txt`（0 条）、`review2-targeted.txt`、`review2-targeted.names.txt`（39 名）、`review2-new-failures.txt`（空）、`review2-selection.txt`（53 路径，sha256 `e564dfd8…`）、`review2-gates.txt`、`review2-guard-strength.txt`、`review.jsonl`（round-2 E3 行）+ `review-r1.jsonl`（round-1 原行） |
| Segment verdict | `pass`（round 1 的 `blocked` / P0 F1、F2 已独立复验关闭） | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | round 2 无新增发现；round 1 的 P0 F1（clause-form 单测回归）与 P0 F2（isomorphism 守卫回归）已独立复验关闭（§3 表） |

**三判读（round 2）**：**正确性**——F1 修复保留 4 条 `returncode == 0` 断言逐字不变（`db1e4ecbd` 与 `6dba1bc73` 两树断言行去行号 diff 为空），仅追加有效覆盖行（`## Success Criteria Acceptance Coverage` + `SC-001` 有序 Given/When/Then 行 + 非空证据单元）；F2 修复把 `G-plan-fact` 指针改写为「`shared/workflow/acceptance-hardening.md` 的覆盖语义章节（标题与锚由 owner 持有，不复写）」并保留 roster 指针，操作算子单元格无 `coverage` token 且无 owner 标题字面，镜像 `cmp` rc 0、`sync-mirrors --check` rc 0，isomorphism 守卫 27 用例转绿；C-304 断言（`acceptance-hardening.md` + `覆盖语义` + `driver-gate-roster.yaml`）仍在契约要求边界内（owner 指针 + roster 指针，不复制检查名清单）。**范围**——修复子区间 15 文件（+9741/−30），全部在声明写面内。**回归**——FAIL 已清：固定模块 40 passed；53 文件定向集 `comm -13 = 0`（FIXED 6 / NEW 0）；smoke 59 passed rc 0。**读数披露**：`GATE-1` 的 439 文件历史读数（`review-repair-*`，206 failed all ∈ 基线，`comm -13` 空）保留于 `verification.md` 与修复报告；本轮 53 文件定向集由 `targeted-set-v1` 以 `stage_base=6dba1bc73` + 规则 (b)（特性短名 + 交付面）机械派生（changed_paths = 0 diff + 2 untracked review2 证据，规则 (a) 命中 0；候选 657）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（ARC 运行于迁移翻转之前；两载体一致：`.specify/features.md` 128 行与 `.specify/features/128-requirements-sc-acceptance.md` `**Status**: Implemented`） | `closure-acceptance-check.py` 读数 `claimed_status` |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --repo . --json-out .specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc.json`（本次复跑 rc 0），逐字抄录，未重算 |
| Comparison verdict | `agree` | checker `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 45 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true。迁移翻转后复核（`review2-arc-post-migration.json`）：checker 仍 `verdict=accept`、`final_path` 同值、claimed 读取为 `Ready for Review` → comparison `agree`。ARC 的 `accept` 只覆盖 3 条 `final`-path 判据（SC-001/002/003）与其四项条件，**不替代**实现段的回归结论（no-substitution）；round 2 的迁移依据四条件合取（§2.5），不是 ARC 单独裁决。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次，round 2）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 45 `[X]` / 0 `[~]` / 0 `[>]` / 0 `[ ]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + round-2 `code-review.md` + 归档 `code-review-20261216T112919Z.md` + `test-evidence/review2-*` + `review.jsonl`（round-2 E3 行）+ `review-r1.jsonl` | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | `report --summary --file code-review.md`：`blocking_entries=0`、`gate=allow`（退出 0）；当前记录即 round-2 版本；归档记录不计入 | ✅ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 3 / blocked 0 / deferred 0 / fail 0（`review2-arc.json`）；无需 waive | ✅ |

**判定：`Implemented → Ready for Review` executed**（四条件全真；在本次评审提交内同趟更新两载体）：`.specify/features.md` 128 行 Status → `Ready for Review`（表头 `**Last Updated**` 与数据行同趟）；`.specify/features/128-requirements-sc-acceptance.md` `**Status**` → `Ready for Review` + `## Status Tracking` 追加 review round-2 行（+ Last Updated 与 Overview 的 Review 阶段记录）。无 refusal literal（不适用）。用户豁免：未推断、不需要。

**上一等级验证留痕（`Planned → Implemented` 四条件，round 2 复核仍全真）**：① `tasks.md` 0 open rows（45 closed）；② `verification.md` 10 条 `SC-NNN_status=` 行（9 pass + 1 supporting `partial`）；③ `final`-path 判据 SC-001 / SC-002 / SC-003 全 `pass`；④ smoke 记录 `exit_code=0` 且证据非空（本 round 复跑 59 passed）。ARC `verdict=accept`、`final_path` pass 3 / total 3（迁移前 `claimed Implemented` → `agree`；迁移后 `claimed Ready for Review` → `agree`）。

## 3. Findings（Round 1 状态 + Round 2 增量）

> round-2 增量复评以上轮为基线，只重判受影响面与回归轴；**round 1 发现维持，无新增**（F1 / F2 / F3 / F4 / F5 本线经独立复验关闭；F6 / F7 逐条表态，均 P2）。代码段意见另见 `code-review.md`（round 2）与归档 `code-review-20261216T112919Z.md`（round 1）。

| ID | Severity | Round-1 摘要 | Round-2 状态 | 复核证据 |
|----|----------|--------------|--------------|----------|
| F1 | P0 | 新 blocking `sc-acceptance-coverage` 打破 4 个既有 `test_pre_analyze_clause_form.py` 用例 | **Closed（独立复验）** | `_spec()` fixture 追加有效 `## Success Criteria Acceptance Coverage` 行（`SC-001` 有序 Given/When/Then + 非空证据）；4 条 `returncode == 0` 断言去行号 diff 为空（未削弱）；固定模块实跑 40 passed / 0 failed rc 0；53 文件定向集 39 failed 全 ∈ 基线 285（`comm -13 = 0`，FIXED 6 / NEW 0） |
| F2 | P0 | `G-plan-fact` 行 `coverage` token 打破 2 个 `test_isomorphism_map.py` 守卫用例 | **Closed（独立复验）** | `expression-gates.md:48` 操作算子单元格无 `coverage` / owner 标题字面，保留 owner 指针（`acceptance-hardening.md`）与 roster 指针（`driver-gate-roster.yaml`）；镜像 `cmp` rc 0、`sync-mirrors --check` rc 0；isomorphism 27 用例转绿（固定模块 40 passed 含 13+27）；C-304 断言（`acceptance-hardening.md` + `覆盖语义` + `driver-gate-roster.yaml`）在契约边界内 |
| F3 | P1 | `checklists/requirements.md:44` 写未定义 `SC-999`，三阶段 pre-analyze fail，SC-003 失真 | **Closed** | `checklists/requirements.md:44` 改为「`unknown-sc` 点名该 fixture 的未定义 SC id」（无未定义 `SC-NNN` 字面）；独立复跑 `pre-analyze-check --stage requirements\|plan\|tasks --repo .` 全 `decision=pass errors=0 advisories=0 waived=0`（fr=22 / sc=10 / tasks=45 / clauses=34 / files=13）；`verification.md:34-36` SC-003 刷新为终态树读数 |
| F4 | P1 | SC-005 零新增失败仅手挑 17 文件套件背书，与忠实相关集 6 新失败不符 | **Closed** | `verification.md:44-46` SC-005 与 `:352-374` GATE-1 re-reading 改为 `targeted-set-v1` 机械派生 439 文件读数（206 failed all ∈ 基线 285，`comm -13` 空；sha256 `c91d7879…`）；`plan.md:400-405` FIS F10 将 `tests/unit/test_pre_analyze_clause_form.py` 归 affected 并记录 `test_isomorphism_map.py` gate-owner 守卫扫描面；本轮独立复跑复核（53 文件定向集 + 固定模块）一致 |
| F5 | P1 | GATE-1 手挑模块清单而非 `targeted-set-v1` 机械派生（125 F3 类复发） | **Closed（本线）** | `tasks.md:31` GATE-1 改为由改动路径机械派生（记录 `stage_base` / `changed_paths` / `selection_basis` / selected paths，`comm -13` 空为硬判据）；`validate-tasks.py` PASS 0/0；45 任务行 / Tests Mode ON 不变。framework-level 模板/技能建议维持开放为具名反馈候选（§5） |
| F6 | P2 | SC-007 计数/清单相对 REVIEW_HEAD 漂移 2 路径（190 vs 192） | **Closed（具名测点复验）+ 残余表态见下** | `verification.md:55` SC-007_value 与 § Scope readings 更新为 192 = 77 + 82 + 33 且具名量测点 `REVIEW_HEAD db1e4ecbd`（2 close-out evidence-sink 路径入清单）；round-2 独立复算 `git diff --name-only 3152eaa21..db1e4ecbd` = 192 ✓；推进后 head 残余见 P2 表态 |
| F7 | P2 | completion gate 缺终态 pre-analyze 读数；`dangling-id` 扫散文示例 id 误报 | **Accepted（verification 级关闭；工具摩擦开放为反馈候选）** | `verification.md:433+` 新增终态树 pre-analyze 三阶段读数（`decision=pass errors=0`，独立复跑一致）；根因（`dangling-id` 对散文/示例 id 的扫描）未改，具名记反馈候选，见 P2 表态 |

### F1 — 新 blocking 检查 `sc-acceptance-coverage` 打破 4 个既有 clause-form 单测（P0）— Round 2: Closed

- **Severity**: P0（round 1）→ Closed（round 2，独立复验）
- **Category**: Automation / Scripts
- **Location**: `tests/unit/test_pre_analyze_clause_form.py:67-71`（fixture）；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:1571`（原 delta）
- **Evidence** (verbatim):

  ```
  tests/unit/test_pre_analyze_clause_form.py:68-71 (round-2 tree):
      "\n## Success Criteria Acceptance Coverage\n\n"
      "| SC | Acceptance scenario | Verification path / evidence |\n"
      "|----|---------------------|-----------------------------|\n"
      "| SC-001 | Given a fixture input, When the gate runs, Then one finding is recorded. | fixture-local |\n"

  Re-run (round 2, unique entry):
    $ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/contract/test_isomorphism_map.py -q --names-out ...review2-fixed-modules.names.txt
    40 passed, 384 warnings in 7.71s
    # failed-name list written: ... (0 entries) passes=1    exit_code=0

  Targeted-set-v1 (stage_base=6dba1bc73, 53 files):
    39 failed, 747 passed (parallel) + 1 passed, 787 deselected (serial) = 39 failed / 748 passed
    LC_ALL=C comm -13 baseline-failed.txt review2-targeted.names.txt → empty (0 NEW)
  ```
- **Why it's a problem**: round 1 报告该新 blocking 检查使 4 个既有 `_spec()` 最小 plan fixture 断言失败（4 个失败名均不在冻结基线 285）。修复在同趟为 fixture 的 `plan.md` 追加有效覆盖行，未改动 4 条 `returncode == 0` 断言（两树断言行去行号 diff 为空；断言计数 4 不变）；旧 spec 未被重写（C-309）。
- **Proposed fix (round 1)**: applied（见上）；round-2 独立复验通过：固定模块 40 passed、失败名清单 0 条；53 文件定向集 39 失败名全 ∈ 基线；6 个 round-1 新名全部消失（FIXED 6 / NEW 0）。

### F2 — `G-plan-fact` 行新增的 `coverage` token 打破 2 个 isomorphism 守卫（P0）— Round 2: Closed

- **Severity**: P0（round 1）→ Closed（round 2，独立复验）
- **Category**: Documentation
- **Location**: `shared/workflow/expression-gates.md:48`（+ 镜像 `.specify/shared/workflow/expression-gates.md`）；`tests/contract/test_isomorphism_map.py:84`（`CODE_OPERATORS`）
- **Evidence** (verbatim):

  ```
  shared/workflow/expression-gates.md:48 (round-2 tree):
    | plan | `G-plan-fact` | `pre-analyze-check.py --stage plan`（…；SC→acceptance scenario 覆盖判定语义 owner：`shared/workflow/acceptance-hardening.md` 的覆盖语义章节（标题与锚由 owner 持有，不复写），检查名登记：`shared/declarations/facts/driver-gate-roster.yaml`） | fact-consistency | blocking |

  Cell checks (review2-guard-strength.txt):
    operator_cell_contains_coverage_token=False      operator_cell_contains_owner_title_literal=False
    owner_pointer=True  semantics_section_wording=True  roster_pointer=True  check_name_not_copied=True
    cmp shared/workflow/expression-gates.md .specify/shared/workflow/expression-gates.md → cmp_exit=0
    sync-mirrors.py --check → exit=0
  ```
- **Why it's a problem**: round 1 报告该行新增的 owner 标题字面含 `coverage`，命中 `CODE_OPERATORS`，使 2 个 guard 用例转红。修复改写指针措辞并同步镜像，`coverage` token 与标题字面均消失而 owner/roster 两个指针保留；C-304 契约要求的「指针指向覆盖语义 owner 与检查名 roster，且 MUST NOT 复制检查名清单」仍被断言（`test_sc_acceptance_gate_contract.py:459,462`）；isomorphism 守卫 27 用例全绿。
- **Proposed fix (round 1)**: applied（见上）；round-2 独立复验通过。

### F3 — T040 checklist 备注引入 `SC-999` 致使规格自身三阶段门禁 `decision=fail`，SC-003 读数失真（P1）— Round 2: Closed

- **Severity**: P1（round 1）→ Closed（round 2）
- **Category**: Documentation
- **Location**: `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md:44`；`verification.md:34-36`
- **Evidence** (verbatim):

  ```
  checklists/requirements.md:44 (round-2 tree):
    门禁 fixture 矩阵（9 对，`pre-analyze-check.py --stage plan`）：…；`unknown-sc` 点名该 fixture 的未定义 SC id；…

  Re-run (round 2):
    $ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage requirements --repo .
    pre-analyze-check: stage=requirements decision=pass errors=0 advisories=0 waived=0
    $ … --stage plan --repo .    → pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
    $ … --stage tasks --repo .   → pre-analyze-check: stage=tasks decision=pass errors=0 advisories=0 waived=0
    # summary fr=22 sc=10 tasks=45 clauses=34 files=13
  ```
- **Why it's a problem**: round 1 报告未定义 `SC-999` 字面被 `dangling-id` 判为悬空引用，使规格自身三阶段门禁全红，而 verification SC-003 仍声称 pass。修复改写注记（不再含未定义 `SC-NNN` 字面）并把 SC-003 刷新为终态树读数；本轮独立复跑三阶段全 `pass`、0 error。
- **Proposed fix (round 1)**: applied；round-2 独立复验通过。

### F4 — SC-005 "零新增失败" 由手挑 17 文件套件背书，与忠实相关集读数不符（P1）— Round 2: Closed

- **Severity**: P1（round 1）→ Closed（round 2）
- **Category**: Documentation
- **Location**: `.specify/specs/128-requirements-sc-acceptance/verification.md:44-46`、`:352-374`；`plan.md:400-405`
- **Evidence** (verbatim):

  ```
  verification.md:45 (round-2 tree):
    SC-005_value=…；review-repair-r1 后按 targeted-set-v1（stage_base=db1e4ecbd；changed_paths 31；selected 439 文件，sha256 c91d7879…）机械派生相关集复跑：204+2 failed / 8865+15 passed / 4 skipped，206 个失败名全部在冻结基线 285 名内（LC_ALL=C comm -13 空，零新增失败；review 的 6 个基线外新失败名全部清零）；T044 手挑 17 文件历史读数保留于 GATE-1 段

  plan.md:400-405 (F10): affected `tests/unit/test_pre_analyze_clause_form.py:29` …；affected `tests/contract/test_isomorphism_map.py` (guard-consumption surface) …；Affected entries: 6 test files …
  ```
- **Why it's a problem**: round 1 报告 SC-005 的 pass 只由手挑 17 文件清单支撑，忠实相关集（245 文件）读出 6 个基线外新失败；FIS F10 误判 `test_pre_analyze_clause_form.py` 为 coincidental。修复后 SC-005 / GATE-1 改载机械派生 439 文件读数（206 failed all ∈ 基线 285，`comm -13` 空），F10 改为 affected 6 files + `test_isomorphism_map.py` 扫描面；本轮独立复算 439 文件复跑读数与 evidence 一致（`review-repair-targeted.names.txt` 206 条，`comm -13` 0），且 round-2 53 文件复跑再证 `comm -13 = 0`。
- **Proposed fix (round 1)**: applied；round-2 独立复验通过。

### F5 — GATE-1 手挑模块清单而非 `targeted-set-v1` 机械派生（P1）— Round 2: Closed（本线）

- **Severity**: P1（round 1）→ Closed（round 2，本线）
- **Category**: Workflow
- **Location**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:31`
- **Evidence** (verbatim):

  ```
  tasks.md:31 (round-2 tree):
    - GATE-1: … — check: derive the related test set mechanically from the changed paths with `targeted-set-v1` (or an equivalent fixed selection program; algorithm owner: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3), record `stage_base`, `changed_paths`, `selection_basis`, and the selected paths, run the selected set via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <selected paths> -q --names-out <names-file>`, and require the `comm -13` name-level diff against the implement-entry frozen baseline to be empty …
  ```
- **Why it's a problem**: round 1 报告 implement 收口以手挑 17 文件清单背书「零新增失败」，6 个新失败逃过收口（125 F3 类复发）。修复把 GATE-1 改为机械派生并记录 `selection_basis`；`validate-tasks.py` PASS 0/0，45 任务行 / Tests Mode ON 不变；framework-level 模板/技能建议（`templates/tasks-template.md`、`skills/internal/implement-feature/SKILL.md`、`templates/plan-template.md`、`skills/internal/create-plan/SKILL.md`）维持为具名反馈候选（§5），不在本特性 EAS 内。
- **Proposed fix (round 1)**: applied（spec-local）；framework-level remainder 维持开放（具名反馈候选）。

### P2 表态（F6 / F7，逐条）

- **F6 — SC-007 变更集读数：关闭于具名测点；残余表态 = 接受（dated-measurement 语义），开放记录，不在本轮实现（写面外）。**
  - 复验：`verification.md:55` 明示「相对 feature base 3152eaa21，REVIEW_HEAD db1e4ecbd 量测」= 192 路径 = EAS 77 + 证据落点 82 + out-of-union 33；独立复算 `git diff --name-only --diff-filter=ACMR 3152eaa21..db1e4ecbd` = **192** ✓；2 个 close-out evidence-sink 路径已列入 82 路径清单 ✓。
  - 残余（随 round-2 区间推进显影）：`git diff --name-only --diff-filter=ACMR 3152eaa21..6dba1bc73` = **218** 路径（+26：18 个 `test-evidence/*` 评审/修复/U4 证据 + 2 个评审记录 `review.md`/`code-review.md` + 1 个 checkpoint + 4 个 framework stage-accounting 记录 + 1 个被修复的既有守卫测试 `tests/unit/test_pre_analyze_clause_form.py`）。其中 `tests/unit/test_pre_analyze_clause_form.py` 不在 EAS 77 ∪ sink 82 字面允许集内（它是合法的 C-308 类 fixture 兼容 affected 测试，已在 `plan.md` F10 记 affected），因此「violations 0」只在具名测点 `db1e4ecbd` 字面成立。
  - 表态：**接受**其「具名量测点的 dated measurement」语义（不是虚假陈述），**残余保持开放具名**：后续刷新 `verification.md` SC-007 读数或把修复触碰的既有测试纳入允许集即可闭合；本轮不实现（`verification.md` 在评审写面外）。
- **F7 — completion gate 终态 pre-analyze 读数与 `dangling-id` 散文误报：verification 级已关闭；工具摩擦 = 接受为框架反馈候选（开放），不在本轮实现（写面外）。**
  - 复验：`verification.md:433+` 已含终态树三阶段 `pre-analyze-check` 读数，本轮独立复跑同读数（三阶段 `decision=pass errors=0 advisories=0 waived=0`）。
  - 表态：根因（`dangling-id` 对规格目录散文/示例 id 的 `SC-REF` 扫描）未被改动——它是框架工具摩擦，按 round 1 F7 / 修复报告列为具名 feedback candidate（`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` `check_references`）；**接受**其现状并保持开放，不从本线实现。

### Round-2 new findings

**无（0）**。四段与 ARC 的增量复评只重判受影响面与回归轴，未发现新增 P0/P1/P2；上述 F6 残余与 F7 工具摩擦为 round 1 发现的表态延续，不是新发现。

## 4. What Worked — Preserve (Brief)

- **修复落点精准且最小**：F1 只补 fixture 数据行不改断言；F2 只改一个单元格措辞并同步镜像；C-304 断言同步留在契约边界（owner 路径 + 覆盖语义措辞 + roster 指针），不削弱判据。
- **机械派生闭合逃逸口**：GATE-1 从手挑清单改为 `targeted-set-v1` 机械派生并记录 `stage_base` / `changed_paths` / `selection_basis`；round-2 复跑 53 文件定向集再次 `comm -13 = 0`。
- **固定模块 + 定向集双证**：固定两模块（40 passed）证明 6 个红名转绿；独立定向集证明无其他回归。
- **真读数刷新**：SC-003 / SC-005 / SC-007 / GATE-1 / 终态 pre-analyze 读数都从终态树复算而来，并具名量测点（db1e4ecbd）或读数来源（439 文件 sha256）。
- **单一 owner 与指针纪律维持**：覆盖语义 owner 段落（`acceptance-hardening.md` § Success Criteria Acceptance Coverage）未改；`expression-gates.md` 只留指针；检查名只在 roster 定义。
- **镜像与门禁不动摇**：`sync-mirrors.py --check` rc 0；`pre-analyze-check` 三阶段 pass；`validate-requirements` 0/0；`validate-tasks` PASS。

## 5. spec-kit / SDD Improvement Recommendations

（以下四条来自 review-repair round 1 的具名 framework feedback candidates，仍不在本特性 EAS 内、未在本线实现；`REC-*` 编号未在本轮新造。）

### 5.1 Template Improvements

- **GATE-1 测试集由 `targeted-set-v1` 机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`（自托管收口段；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/tasks-template.md`）。Change: 要求测试集由固定选择程序从改动路径机械派生并记录 `selection_basis`，`comm -13` 为空作硬判据。Source: F5 / F4。Expected impact: 既有调用面/守卫回归在 implement 收口即暴露。
- **Fact Impact Sweep 增加「阶段入口调用点与 owner 表消费守卫」命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep）与 `skills/internal/create-plan/SKILL.md`。Change: 扫描调用 `--stage <stage>` 的既有测试与读取被改 owner 表的守卫（如 isomorphism map），命中即 affected。Source: F4 / F1 / F2。Expected impact: FIS 不再误判 plan 阶段调用模块。
- **Completion Gate 增补终态 `pre-analyze-check` 读数** — Target: `skills/internal/implement-feature/SKILL.md` / `templates/tasks-template.md` § Completion Gate。Change: 终态树复跑 `pre-analyze-check.py --stage plan --repo .` 并把 `decision/errors` 写入 `verification.md`。Source: F3 / F7。Expected impact: 收口后散文编辑不会静默打红门禁。

### 5.3 Automation / Script Improvements

- **`dangling-id` 不把散文中的示例 id 当引用** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`check_references`，约 495-523 行）。Change: 对 `SC_REF` 扫描跳过 inline-code/fenced 代码内 token 或明确豁免 checklist notes 段，或声明规格目录散文不得书写未定义 `SC-NNN` 字面。Source: F3 / F7。Expected impact: 说明性备注不再把规格目录三阶段门禁打红。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | 无（round 2 无新增 P0；round 1 P0 F1/F2 已关闭） | — | — |
| P1 | GATE-1 由 `targeted-set-v1` 机械派生；FIS 纳入阶段入口调用点与 owner 表守卫（framework-level 反馈候选） | `templates/tasks-template.md`；`skills/internal/implement-feature/SKILL.md`；`templates/plan-template.md`；`skills/internal/create-plan/SKILL.md` | F5 / F4 |
| P2 | `dangling-id` 跳过散文示例 id；Completion Gate 加终态 `pre-analyze-check` 读数（framework-level 反馈候选） | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`；`skills/internal/implement-feature/SKILL.md` | F7 |
| P2 | SC-007 具名测点残余：后续刷新 `verification.md` 到新 head 或把修复触碰的既有测试纳入允许集 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | F6（残余） |

## 7. Self-Containment Check

- [x] Every target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F7 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: round 1's P0 findings F1 and F2 were independently validated by fresh-context read-only validation subagents disjoint from the detecting session (both `confirm`; 2 sent / 2 confirm; evidence `test-evidence/review-p0-validation.txt`); round 2 adds no new P0 and closes F1/F2 by independent re-measurement (fixed modules 40 passed; targeted 53-file set `comm -13 = 0`, FIXED 6 / NEW 0).

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引

| Path | Content |
|------|---------|
| `.specify/specs/128-requirements-sc-acceptance/review.md` | 本报告（round 2：四段 + ARC + 迁移判定 + Round 1 superseded verdict 历史块） |
| `.specify/specs/128-requirements-sc-acceptance/code-review.md` | round-2 代码段记录（blocking 0 / important 0 / suggestion 0 / praise 4；receipt changed 124 / judged 70 / skipped 54 / gap 0；receipt 输出 verdict=not-evaluated；gate `allow`） |
| `.specify/specs/128-requirements-sc-acceptance/code-review-20261216T112919Z.md` | round-1 代码段记录归档（blocking 2 / important 1 / suggestion 2 / praise 2；receipt 98/69/29/0；gate `deny`） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-r1.jsonl` | round 1 E3 `stage-status` 行原样保留 |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review.jsonl` | round 2 E3 `stage-status` 行（`stage_base=6dba1bc73`；53 路径；39 failed / 748 passed；0 新失败名） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-fixed-modules.txt` / `.names.txt` | F1/F2 固定两模块复跑（40 passed；失败名 0 条；rc 0） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-selection.txt` | `targeted-set-v1` 选择记录（53 路径，sha256 `e564dfd8…`；changed_paths 2） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-targeted.txt` / `.names.txt` | 53 文件定向集完整输出（39 failed / 748 passed；39 名）；失败名清单 39 条 |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-new-failures.txt` | 基线外新失败 0 条（空） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-gates.txt` | 确定性门读数（validate-requirements / validate-tasks / pre-analyze 三阶段 / sync-mirrors / cmp / baseline / comm -13 / smoke / selection） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-guard-strength.txt` | 守卫改动实质抽查（F1 断言不变、F2 cell token/指针检查、镜像、C-304 边界） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-smoke-run.txt` | smoke 复跑（59 passed，exit 0） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc.json` / `.stdout.txt` | ARC 检查器原样输出（accept / final 3/3 / claimed Implemented） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-arc-post-migration.json` / `.stdout.txt` | 迁移后 ARC 复核（accept / claimed Ready for Review / agree） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review2-code-review-steps.txt` | 代码段非交互路径 base / triage / start（归档 `code-review-20261216T112919Z.md`）/ note ×4 / receipt / report / capture 读数 |
