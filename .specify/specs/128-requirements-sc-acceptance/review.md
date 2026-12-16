# SDD 评审报告：128-requirements-sc-acceptance（Requirements SC Acceptance（需求模板与 SC 验收门））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=fe42d3166f78b200eacf8036fc195ba8566817b8`（short `fe42d3166`）；`REVIEW_HEAD=db1e4ecbdea4caa8091ae28126308365f3f0605f`（short `db1e4ecbd`）。本报告的全部比对按该区间执行，与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致（状态脊 § U4 implement / checkpoint 07）。其后的 `1e7499bdb`（U4 `HARD_GATE_END_SHA` 重写）/ `b4a21f116`（U4 读数与 checkpoint 07）为 range 外推记录提交，比对固定于 `REVIEW_HEAD`。定向测试选择 `targeted-set-v1` 的 `stage_base=db1e4ecbd`。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 requirements→implement 各阶段执行体的评审会话运行（实现制品早于本会话，非同一作者，同作者检测门不触发）。代码段记录另落 `.specify/specs/128-requirements-sc-acceptance/code-review.md`。

## 裁决摘要（Overall verdict）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（P0 0 / P1 1（F5）/ P2 1（F7）） |
| 制品段 | `pass`（P0 0 / P1 2（F3、F4）/ P2 1（F6）；覆盖率 85 / 85，missing: none） |
| 实现段 | **`blocked`**（P0 2（F1、F2）/ P1 1（F3）；定向 245 文件 `173 failed / 5085 passed / 3 skipped`，173 名中 167 名 ∈ 冻结基线 285，**6 个基线外新失败名**） |
| 代码段 | **`blocked`**（blocking 2 / important 1 / suggestion 2 / praise 2；receipt changed 98 / judged 69 / skipped 29 / gap 0；gate `deny`） |
| ARC | checker `verdict=accept`；`final_path` pass 3 / total 3；claimed `Implemented` → comparison **`agree`** |
| 迁移判定 | **refused**（named refusal literal `blocking-unresolved`：当前 `code-review.md` 含 2 条 `blocking` 且实现段有 2 条未处置 P0（F1、F2）；状态保持 `Implemented`，两载体未改写） |
| 发现计数 | **P0 2 · P1 3 · P2 2**（F1…F7，见 §3；P0 F1/F2 已由独立只读验证代理 `confirm`，见 §7） |

**结论**：三个核心交付面（requirements 模板三节与 `assumptions-required`、technology-agnostic 类作用域例外、SC→acceptance scenario 计划门）本身落盘并有 4 个契约守卫模块 59 用例背书，ARC 亦 `accept`（final 3/3）。但评审定向集 `targeted-set-v1` 在 245 个文件上测出 **6 个冻结基线外的新失败名**：新 blocking 检查 `sc-acceptance-coverage` 打破 4 个既有 `tests/unit/test_pre_analyze_clause_form.py` 用例（F1，P0），`expression-gates.md` 的 `G-plan-fact` 行新增指针文本中的 `coverage` token 打破 2 个 `tests/contract/test_isomorphism_map.py` 守卫用例（F2，P0）。implement 的 GATE-1 手挑 17 文件清单与 smoke（仅 4 个新模块）均未覆盖这两处调用面/守卫；因此代码段 gate `deny`、实现段 `blocked`、迁移被拒。另有两处 spec 制品诚实性问题：T040 在 checklist 备注里引入未定义 `SC-999`（使该规格自身三阶段 `pre-analyze-check` 均 `decision=fail`）而 `verification.md` SC-003 仍写 `decision=pass`（F3，P1）；SC-005 "零新增失败" 读数仅覆盖 17 文件手挑集，与忠实相关集 6 个新失败不符（F4，P1）。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 128 / `128-requirements-sc-acceptance` |
| Requirement Name | Requirements SC Acceptance（需求模板与 SC 验收门） |
| Related Feature | Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains HEAD` 为空（本线未 push；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show db1e4ecbd:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `128-requirements-sc-acceptance` |
| Commit SHA | `db1e4ecbdea4caa8091ae28126308365f3f0605f`（short `db1e4ecbd` = REVIEW_HEAD）；评审运行时 HEAD 为 `b4a21f116a09a9c0c7254706fa6fab5969b14397`（其后仅 U4/记录提交；比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/128-requirements-sc-acceptance` |
| Review Date | 2026-12-16 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x64（5.10.134）；`/usr/bin/python3` 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `db1e4ecbd`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | `.specify/.tmp/sdd-loop/tmp/128-requirements-sc-acceptance/prompt-...-review.md`（external — 驱动运行时目录，不在 worktree 内；本报告以会话内派发文本为准） |
| Run id | `r20261216T075252Z-128a`（沿状态脊） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 365 | `.specify/specs/128-requirements-sc-acceptance/requirements.md` | 22 FR / 10 SC（final 3 / supporting 7）/ 14 A / 8 RS / 8 EP / 11 澄清 Q；`**Input**` 逐字承载 60/211/306 chars |
| plan.md | 482 | `.specify/specs/128-requirements-sc-acceptance/plan.md` | 26 行 Constitution Check / 4 Decision Tensions / EAS 77 成员 / Mirror Obligations / FIS F1–F10 / EP 8 行 / Inherited Blockers 16 行 / 自身覆盖表 10/10 SC |
| research.md | 37 | `.specify/specs/128-requirements-sc-acceptance/research.md` | M-1…M-12 实测 / D-1…D-8 决策 / R-1…R-3 风险 |
| data-model.md | 132 | `.specify/specs/128-requirements-sc-acceptance/data-model.md` | E-1…E-10 / V-1…V-5 / I-1…I-9 |
| contracts/ ×4 | 33 / 33 / 33 / 27 | `.specify/specs/128-requirements-sc-acceptance/contracts/` | 34 条款 C-101…C-109 / C-201…C-206 / C-301…C-309 / C-401…C-410 |
| quickstart.md | 107 | `.specify/specs/128-requirements-sc-acceptance/quickstart.md` | Scenario 0 已执行 + Scenario 1–5 前提清单 + teardown |
| feature-ref.md | 51 | `.specify/specs/128-requirements-sc-acceptance/feature-ref.md` | FR→条款 22 行 / SC→证据 10 行 / 0 未映射 |
| tasks.md | 392 | `.specify/specs/128-requirements-sc-acceptance/tasks.md` | 45 任务行（全 `[X]`）/ 9 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 34/34 |
| verification.md | 429 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | 红跑五键块（42 names）/ SC-001…SC-010 行 / smoke 三键 / Scope readings（190 路径清单）/ Completion Gate 读数 / HARD_GATE 两行 |
| checklists/requirements.md | 48 | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` | requirements 质量清单；§ Notes 含 T040 追加的门禁读数（line 44 含 `SC-999`，见 F3） |
| checklists/requirements-quality-2026-12-16.md | 101 | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md` | 40 CHK / 11 组高风险面 |
| checkpoints/ 01–07 | 48/46/46/46/46/46/49 | `.specify/specs/128-requirements-sc-acceptance/checkpoints/` | 7 份阶段 checkpoint（schema 齐备，direction audit 全 `on-track`） |
| test-evidence/ | — | `.specify/specs/128-requirements-sc-acceptance/test-evidence/` | 阶段证据 + `analyze/merged-report.md`（385 行）+ 12 份 findings + 7 verdict + 本轮 `review-*` 证据 + E3 `review.jsonl` |
| 框架源 ×11 | — | `templates/requirements-template.md`、`templates/plan-template.md`、`shared/guidelines/requirements-guidelines.md`、`shared/workflow/acceptance-hardening.md`、`shared/workflow/expression-gates.md`、`shared/declarations/facts/driver-gate-roster.yaml`、`skills/internal/create-requirements/SKILL.md`、`skills/internal/create-plan/SKILL.md`、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`、`scripts/python/validate-requirements.py`、`docs/reference/commands/requirements.md` | 三节契约 / 例外 owner / 覆盖语义 / 门禁实现 / 校验器第七标签 / 接线；镜像 10 对 + docs 无镜像 |
| 守卫与 fixture | — | `tests/contract/test_requirements_sections_contract.py`（430）· `test_tech_agnostic_exception_contract.py`（334）· `test_sc_acceptance_gate_contract.py`（597）· `test_requirements_sc_scope_contract.py`（425）· 4 受钉测试重钉 · 26 新 fixture + 7 既有 fixture | 4 新契约模块 59 用例；26 新 fixture；4 受钉测试同趟重钉 |
| 生命周期载体 ×2 | — | `.specify/features/128-requirements-sc-acceptance.md`、`.specify/features.md`（128 行） | 两载体状态一致 `Implemented` |
| 评审产物 | — | `.specify/specs/128-requirements-sc-acceptance/review.md` · `code-review.md` | 本报告 + 代码段记录（receipt 98/69/29/0；blocking 2 → gate `deny`） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（22 FR / 10 SC / 14 A / 8 RS / 8 EP；Feature 128 登记 Draft）；`**Input**` 逐字承载 60/211/306 chars | commits `1ea8eff48` / `df8f0d64d`；checkpoint 01；`test-evidence/{requirements-validator,verbatim-check,flow-class-lookup,pre-analyze,requirements.jsonl}` | 是（设计内）：按固定身份手工 scaffold spec 目录（未运行 `create-new-requirements.sh`，避免号推导与切分支；同 123/124/125 先例）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守自裁；5 项裁决写入 Clarifications Q 6→11；reuse-first 复扫保留绑定 128） | commits `29f8b266c` / `edec9ee7c`；checkpoint 02；`test-evidence/{clarify-facts,clarify-gates,clarify.jsonl}` | 否 |
| 3 | plan 落盘（plan / research / data-model / 4 契约 34 条款 / quickstart / feature-ref；26/26 宪法检查；EAS 77；自身覆盖表 10/10） | commits `6b04258ce` / `66b733380`；checkpoint 03；`test-evidence/{plan-baseline,plan-gates,plan-audit,plan-sweep-readings,plan.jsonl}`；同作者审计两名 fresh-context 子代理 9 findings 全部就地修复 | 否（`plan_constraint=active` 登记于 `plan` U4：`activated_at=2026-12-16T08:35:36Z`，`plan_commit=6b04258ce`） |
| 4 | tasks 落盘（45 任务行 / 9 相位；Tests Mode ON；34/34 条款各认领一次；`coverage-baseline.txt` 785 名冻结） | commits `bb1c93e9e` / `88f6d6189`；checkpoint 04；`test-evidence/{tasks-gates,coverage-accounting,tasks.jsonl}` | 否（证据落点路由披露：`test-evidence/` 与 spec 根 `coverage-baseline.txt`） |
| 5 | checklist（40 CHK / 11 组高风险面 / 40/40 追溯锚） | commits `99615d289` / `d05f7b8f6`；checkpoint 05；`test-evidence/{checklist-gates,checklist-selfcheck,checklist-spec-readings,checklist-stage-2026-12-16.md,checklist.jsonl}` | attempt 1 因瞬态 API 504 FAILED → 按 U5 U5 重试 attempt 2 DONE（已披露）；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子（usage exit 2） |
| 6 | analyze 4 轮 + 3 修复 + 3 验证波 + integrate：R1/R2/R3 各确认 HIGH（a1-F001..003、a3-F001/002、r2-a1-F001、r3-a1-F001），7/7 验证 `confirm`；3 次 repair 全部闭合；R4 新增 C/H=0；终态开放 M/L 44（28 M / 16 L）deferred | commits `5f37b766b`、`bb8678642`、`314bcf713`、`e35d7e71f`、`41b17c1ef`、`8b39bcf5e`；checkpoint 06（`fe42d3166`）；`test-evidence/analyze/merged-report.md`、`verifier-dispatch.jsonl`（7 行） | 是（设计内回环）：3 次 repair 对 plan-owned 制品共 6/2/2 次 PLAN-EDIT 全按 minor 申报（`audit-plan-changes.py undeclared=false`）；requirements rebaseline 3 次（`6b04258ce → 5f37b766b → e35d7e71f → 41b17c1ef`）；驱动侧补跑 analyze Wrap-up 记账（已知事实 ③，已披露） |
| 7 | implement pkg1：E2 全量基线一次性冻结（rc 1，11092 passed / 285 failed，names 285，sha256 `d7399d05…`）+ 4 契约模块/26 fixtures + 红跑（rc 1，42 failed / 17 passed，全 missing-subject） | commits `ff8d8eafb` / `2f21d5e85` / `3e77c825c`；`baseline-failed.txt`；`test-evidence/{e2-baseline-run,red-first-2026-12-16,red-first-evidence,implement.jsonl}`；verifier pass | 否（红先真实；E2 基线唯一槽位） |
| 8 | implement pkg2–pkg4：三节契约 + `assumptions-required`（pkg2）；类作用域例外 + 消费面改写（pkg3）；SC 覆盖门禁 + plan 模板节 + roster + 既有 fixture 兼容（pkg4） | commits `01c9a6816`/`cc399c6c9`、`90fce0073`/`1b0999011`、`03ac4b969`/`7e68f4c77`；`test-evidence/us{1,2,3}-guard-run.txt`；pkg2–pkg4 verifier 全 pass | **pkg4 的 delta 引入 F1（新 blocking 检查打破 4 个既有 clause-form 单测）与 F2（`G-plan-fact` 行新增 `coverage` token 打破 2 个 isomorphism 守卫）；pkg4 的 8 模块相关套件（`us3-guard-run.txt`）未覆盖这两个既有模块** |
| 9 | implement pkg5–pkg6：相邻点/OSOT/存量语料/镜像分发/重钉/零新机制（pkg5）；写作合规/范围闭合/Closed-Set Claims/plan 边界（pkg6） | commits `9e1685719`、`9f303aa4a`；`test-evidence/{us4-*,us5-*,us6-*,scope-closure,zero-new-mechanism,...}`；pkg5/pkg6 verifier pass | pkg6 PLAN-EDIT minor ×3：`plan.md:252` / `data-model.md` E-9 / `tasks.md` row 78 补 spec 根 `baseline-failed.txt` 枚举（已知事实 ⑦）；SC-007 literal 缺口 33 条具名记 `partial`（已知事实 ⑤） |
| 10 | implement pkg7：quickstart 演练 / checklist Notes 刷新 / 镜像终采 / 受影响 17 文件套件 / `verification.md` 逐 SC 行 + smoke + Scope readings / Completion Gate 读数 / 两载体 `Implemented` | commit `935b9d983`；`test-evidence/{quickstart-run,mirror-refresh-verify,affected-suite-run,affected-suite-failed.names,smoke-2026-12-16}.txt`；`verification.md` GATE-1: `10 failed, 340 passed` | **T040 在 `checklists/requirements.md:44` 写入 `SC-999` 引用（F3），此时 `pre-analyze-check` 未再复跑；GATE-1 手挑 17 文件清单未含 pkg4 打红的 2 个既有模块（F4/F5）；两载体 `Implemented` 于 `935b9d983` 翻转（已知事实 ②，同 124/125 具名偏差）** |
| 11 | implement 收尾 + U4：closure 载荷 `accept` + 身份行 + 硬门两行（`db1e4ecbd`）；`HARD_GATE_END_SHA` 重写为收尾提交（`1e7499bdb`）；checkpoint 07（`b4a21f116`）；closure 守卫复跑 14 passed / 2 failed（两失败 ∈ 基线 285，已知事实 ①） | commits `db1e4ecbd`、`1e7499bdb`、`b4a21f116`；`test-evidence/{closure-verdict.json,stage-evidence-index.md,u4-rerun.json,u4-guard-run.txt,test-budget-audit-implement.txt,workspace-implement.json}` | 否（记录式硬门六要素齐备；两失败为基线内既有失败） |
| 12 | **review（本次）**：独立只读四段 + ARC；`targeted-set-v1` 245 文件（`stage_base=db1e4ecbd`）复跑；P0 独立验证波 2 sent / 2 confirm | 本文件；`code-review.md`（blocking 2 → gate `deny`）；`test-evidence/{review-selection,review-targeted,review-targeted.names,review-new-failures,review-arc.json,review-code-review-steps,review-p0-validation,review.jsonl}` | 否（评审写面：`review.md` + `code-review.md` + `test-evidence/` 新增证据 + Wrap-up 记账；未触载体/制品/代码；`PLAN-EDIT` 无） |

**过程段结论：`pass`（P0 0 / P1 1 F5 / P2 1 F7）。** 阶段链（requirements → clarify → plan → tasks → checklist → analyze 4 轮/3 修复/3 验证波 → implement 7 包 + 每包独立 verifier + 收尾/U4）完整，checkpoint 01–07 齐备，direction audit 全 `on-track`；委托原文 60/211/306 chars 逐字（本轮独立复算 `auth in req`, `b390 in req`, `b385 in req` 全 True）；裁定先例（plan constraint rebaseline 3 次、PLAN-EDIT minor 全申报 `undeclared=false`、两载体先翻转具名偏差、analyze 驱动补账）均按既例执行，未被违反。过程缺陷在于 implement 收口测试集用手挑 GATE-1 清单而非 `targeted-set-v1` 机械派生（F5，P1，125 F3 类复发），以及 completion gate 缺终态 `pre-analyze-check` 读数（F7，P2）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 2 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 3 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 2 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 1（F1） |
| Workflow | 2（F5、F7） |
| Documentation | 4（F2、F3、F4、F6） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `fe42d3166f78b200eacf8036fc195ba8566817b8` | `git-delta-review.sh base --spec .specify/specs/128-requirements-sc-acceptance --since fe42d3166 --head db1e4ecbd`（explicit） |
| Head commit | `db1e4ecbdea4caa8091ae28126308365f3f0605f` | `REVIEW_HEAD`（run-start HEAD `b4a21f116`；其后为 range 外推记录提交） |
| Base source | `explicit` | `base` / `triage` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `98` / `69` / `29` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（skipped 29 = 28 个 `test-evidence/*` 证据捕获 + `baseline-failed.txt`，原因 `generated`） |
| Segment verdict | `blocked` | `receipt` 输出（blocking_entries=2）；`report --summary --file code-review.md` 退出 1，`gate=deny` |
| Gate verdict | `blocking-unresolved` | `report --summary --file code-review.md`：`blocking 2 / important 1 / suggestion 2 / praise 2`；存在 2 条 `[blocking]` → 合入门禁拒绝 |
| Reason, when one applies | none | — |
| Uncommitted scope | 记录内披露原文：`> **未提交范围（未评审）**: 7 个未提交路径未计入本次评审对象（.specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.json, …review-selection.txt, …review-targeted.names.txt, …review-targeted.txt）；本回执不对该范围给出任何结论。`（7 件 = 本 round 评审证据；记录与归档自身按流程排除；提交后这些路径成为评审证据） | `code-review.md:171` 披露句 |
| Record | `.specify/specs/128-requirements-sc-acceptance/code-review.md` | 非交互五步路径（base → triage → start → note ×7 → receipt → report；capture 按框架帽 `skipped hat=framework`） |
| Archive | `none` | `start` 输出（首次评审记录，无轮转） |

代码段意见正文在 `code-review.md`：**blocking 2**（F1 clause-form 单测回归；F2 isomorphism 守卫回归）；**important 1**（`checklists/requirements.md:44` 的 `SC-999` dangling 引用；已作答：同意，seal 前须修）；**suggestion 2**（`_class_scoped` 行级启发式过宽；fresh-init 分发断言仅形状）；**praise 2**（`valid_scenario_cell` 可判定谓词 + 9 对矩阵；`assumptions-required` 声明行作用域 + 三重登记同趟）。**important item answered**：agreed — F3 的 `SC-999` 应为一行改写并复跑门禁，非阻断条目但须在 seal 前完成。skip 29 件（28 证据捕获 + 1 冻结基线）记 `generated`，不计覆盖信用；gap 0。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 85 成员 = plan EAS 77 具名成员（standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2）+ 后段阶段制品 8（`checklists/requirements-quality-2026-12-16.md` + `checkpoints/01…07-implement.md`） | plan `### Expected Artifact Set` + 本切片阶段规则（standard spec stage：requirements/plan/tasks/contracts/data-model/quickstart/verification + plan § Project Structure 的 research/feature-ref 并入） |
| Coverage line | `85 / 85` — missing: none | 本轮逐成员存在性复算：EAS 77/77 在位、后段 8/8 在位；FR 22/22、条款 34/34、SC 10/10 有映射 |
| Missing members | none | — |
| Segment verdict | `pass`（P0 0 / P1 2（F3、F4）/ P2 1（F6）） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | 35 | none | F3 — SC-003_value 断言 `本 spec --stage plan decision=pass`，但 REVIEW_HEAD 树上 `pre-analyze-check.py --stage plan/requirements/tasks` 均 `decision=fail`（`checklists/requirements.md:44` 的 `SC-999` dangling-id） |
| P1 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | 45 | none | F4 — SC-005_value 的「零新增失败」仅由手挑 17 文件套件背书；忠实相关集（targeted-set-v1 245 文件）有 6 个基线外新失败名；plan.md:401 F10 把 `test_pre_analyze_clause_form.py` 误归类为 coincidental |
| P2 | `.specify/specs/128-requirements-sc-acceptance/verification.md` | 55 | none | F6 — SC-007 声称变更集 190 路径/证据落点 80，但 REVIEW_HEAD 实际 192 路径（`db1e4ecbd` 新增 2 个 evidence-sink 文件 `closure-verdict.json` / `stage-evidence-index.md` 未列入清单）；违规仍 0、out-of-union 缺口仍 33 |

**五维读数**：**完备性** 85/85；**内部一致性**——FR→条款 22/22、条款→任务 34/34、SC→证据 10/10、两载体状态一致（均 `Implemented`）、镜像零漂移（`sync-mirrors.py --check` rc 0，六对 + 投影 byte-identical；10 对触碰 source/mirror 逐字节一致）；遗留不一致为 F3/F4/F6。**可追溯性**——22 FR 全部有任务行承载；45 任务行全 `[X]`（0 `[ ]` / 0 `[>]`）；10 SC 均有状态行与证据指针；SC-001/002/003（final）pass；红跑五键块有效（42 names，sorted/de-duplicated，与 `red_run_failing_count=42` 一致）；smoke 三键有效。**依赖与前提**——EP-001…EP-008 全 `verified`；Inherited Blockers 16 行全处置（`not-applicable` + 证据行号）；Runtime Stack 8 行（5 signed-contract / 3 in-scope）与 Joint acceptance 行齐备。**验收诚实**——SC-007 `partial`（supporting）带完整五字段 ladder；但 F3/F4 的两条 `pass` 读数在 REVIEW_HEAD 树上不能复现（见 §3）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `fe42d3166f78b200eacf8036fc195ba8566817b8` | 同 §2.1（`git-delta-review.sh base`，explicit） |
| Head commit | `db1e4ecbdea4caa8091ae28126308365f3f0605f` | `REVIEW_HEAD` |
| Base source | `explicit` | 派发声明与 `base` 输出一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_requirements_sc_scope_contract.py -q` | `verification.md:18` 逐字 |
| Smoke exit code | `0`（记录读数 59 passed；`smoke-2026-12-16.txt` 存在非空；该 4 模块同在本轮 245 定向集内且 0 失败） | `verification.md:19`；`test-evidence/smoke-2026-12-16.txt` |
| Smoke evidence path | `.specify/specs/128-requirements-sc-acceptance/test-evidence/smoke-2026-12-16.txt` | 存在且非空（59 passed，exit 0） |
| Scope and regression verdict | **范围：pass**——98 个变更路径全部属 EAS 77 ∪ 证据落点类（2 个 close-out evidence-sink 文件属 `test-evidence/` 族）∪ 无越界代码；**回归：FAIL（blocked）**——`targeted-set-v1` 245 文件复跑 `173 failed / 5085 passed / 3 skipped`（rc 1），167 名 ∈ 冻结基线 285，**6 个新失败名**：`test_pre_analyze_clause_form.py` ×4（F1）、`test_isomorphism_map.py` ×2（F2）；4 个新契约模块 0 失败（59 passed） | `test-evidence/review-targeted.txt`、`review-targeted.names.txt`（173 名）、`review-new-failures.txt`（6 名）、`review-selection.txt`（245 路径，sha256 `a51e71b9…`）、`review.jsonl` |
| Segment verdict | `blocked`（P0 2（F1、F2）/ P1 1（F3）） | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | 1571 | none | F1 — `if args.stage == "plan":` 新增 blocking `sc-acceptance-coverage`，打破 4 个既有 `tests/unit/test_pre_analyze_clause_form.py` 用例（最小 plan fixture 定义 SC-001 无覆盖链接）；4 名均不在冻结基线 285 |
| P0 | `shared/workflow/expression-gates.md` | 48 | none | F2 — `G-plan-fact` 行新增指针文本含 `Success Criteria Acceptance Coverage` 的 `coverage` token，命中 `test_isomorphism_map.py:84` CODE_OPERATORS，2 个守卫用例失败（2 名均不在基线） |
| P1 | `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` | 44 | none | F3 — T040 备注写入 `SC-999`（未定义），`pre-analyze-check.py` 在规格目录随之 `decision=fail`（errors=1）；文件在 REVIEW_HEAD 内提交（`935b9d983`） |

**三判读**：**正确性**——三个交付面本身落地（模板三节 + 第七标签、类作用域例外 owner + 消费面、SC 覆盖门禁 + 模板节 + roster），4 个新契约模块 59 passed、红先记录 42 missing-subject；但新门禁与 owner 表措辞未同步既有调用面/守卫，导致既有行为回归（F1/F2）。**范围**——`git diff --name-only fe42d3166..db1e4ecbd` = 98 路径，全部落在 EAS ∪ 证据落点类；相邻四点 owner 段落零改动。**回归**——FAIL：6 个基线外新失败（见上）；`test_closure_hard_gate.py` 两失败（`test_u4_additive_readings_present` / `test_in_set_structural_invariants`）在基线 285 内（已知事实 ①，非本线回归）；`test_expression_gate_wiring.py` 2 失败与 `test_neutrality_budget.py` 2 失败亦在基线内。**读数披露**：implement GATE-1（17 文件）与 smoke（4 模块）均未含 `tests/unit/test_pre_analyze_clause_form.py` 与 `tests/contract/test_isomorphism_map.py`；本轮 245 文件 `targeted-set-v1` 选择由 `changed_paths`（7 个 stage_base 之后路径）的 stem 规则与特性短名/交付面规则机械派生，覆盖全部相关调用面与守卫。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（两载体一致：`.specify/features.md` 128 行与 `.specify/features/128-requirements-sc-acceptance.md` `**Status**: Implemented`） | `closure-acceptance-check.py` 读数 `claimed_status` |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --repo . --json-out .specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.json`（本次复跑 rc 0），逐字抄录，未重算 |
| Comparison verdict | `agree` | checker `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 45 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true。ARC 的 `accept` 只覆盖 3 条 `final`-path 判据（SC-001/002/003）与其四项条件，**不替代**实现段的回归结论（no-substitution）：6 个基线外新失败（F1/F2）与 F3 的 spec 自身门禁失败不在 ARC 的读取面内。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 45 `[X]` / 0 `[~]` / 0 `[>]` / 0 `[ ]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + `code-review.md` + `test-evidence/review-*` + `review.jsonl`（E3 行） | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | `report --summary --file code-review.md`：`blocking_entries=2`、`gate=deny`（退出 1） | ❌ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 3 / blocked 0 / deferred 0 / fail 0（`review-arc.json`） | ✅ |

**判定：refused**（named refusal literal **`blocking-unresolved`**）。失败条件具名：当前 code-segment record 含 2 条 `blocking`（F1/F2 回归）；实现段同时有 2 条未处置 P0（F1、F2）。状态按拒绝语义保持 `Implemented`（拒绝不是降级）。无用户豁免存在（不适用）。两载体未在本次改写：本阶段写面仅含 `review.md` / `code-review.md` / `test-evidence/` 新增评审证据 + Wrap-up 记账，不含生命周期载体（`features.md` / feature detail）；驱动据本回传继续处置。

## 3. Findings

### F1 — 新 blocking 检查 `sc-acceptance-coverage` 打破 4 个既有 clause-form 单测（P0，validated: confirm）

- **Severity**: P0（implementation 段；独立只读验证 `confirm`）
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:1571`（`if args.stage == "plan":` 新增调用）；`tests/unit/test_pre_analyze_clause_form.py:44-82`（`_spec()` fixture）、`:98 / :197 / :211 / :228`（`returncode == 0` 断言）；`baseline-failed.txt`
- **Evidence** (verbatim):

  ```
  tests/unit/test_pre_analyze_clause_form.py (fixture _spec):
      (spec / "requirements.md").write_text(
          "# Requirements\n\n- **FR-001**: first\n- **FR-002**: second\n"
          "- **SC-001**: criterion\n" ...
      (spec / "plan.md").write_text(
          "# Plan\n\nCovers FR-001 and FR-002 against SC-001.\n" ...

  Re-run (review):
    $ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_pre_analyze_clause_form.py -q
    4 failed, 9 passed
    AssertionError: {"stage": "plan", "decision": "fail", "findings": [..., {"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 1, "message": "SC-001 has no acceptance-scenario coverage link"}], "summary": {"errors": 1, ...}}
  ```
- **Why it's a problem**: 该 delta 在既有 `--stage plan` 入口加入 blocking 检查，但最小 plan fixture 只定义 `SC-001` 且无任何覆盖链接，四个断言 `returncode == 0` 的既有测试随之转红。四个失败名（`test_deficient_contracts_each_get_one_finding_with_the_five_keys`、`test_missing_path_strict_escalation_is_unchanged`、`test_strict_keeps_the_advisory_non_blocking`、`test_waiver_clears_the_finding_and_counts`）均不在 implement 起点冻结基线 `baseline-failed.txt`（285 名）中；这是既有行为回归，且 C-308 只补了 6 个 plan fixture 与内联 wired fixture，未覆盖该单测调用面。`plan.md:401`（F10）把 `tests/unit/test_pre_analyze_clause_form.py:29` 误标为 `tasks-stage unit fixtures; no assertion changes`（实际该模块多处 `_run(spec, "plan")`）。
- **Proposed fix**: 在同趟更新 `tests/unit/test_pre_analyze_clause_form.py` 的 `_spec()` fixture（为其 `plan.md` 增补有效 `## Success Criteria Acceptance Coverage` 行或为 requirements 增加 Acceptance Scenarios 的 `SC-001` 引用）使最小 fixture 满足新 blocking 检查；同步把 `plan.md` FIS F10 的归类改正（`test_pre_analyze_clause_form.py` 为 affected）。修后经唯一入口复跑该模块并确认 13 passed。

### F2 — `G-plan-fact` 行新增的 `coverage` token 打破 2 个 isomorphism 守卫（P0，validated: confirm）

- **Severity**: P0（implementation 段；独立只读验证 `confirm`）
- **Category**: Documentation
- **Location**: `shared/workflow/expression-gates.md:48`（`G-plan-fact` 操作算子单元格）；`tests/contract/test_isomorphism_map.py:84`（`CODE_OPERATORS` 含 `"coverage"`）、`:617-625`、`:653-657`；`baseline-failed.txt`
- **Evidence** (verbatim):

  ```
  shared/workflow/expression-gates.md:48 (delta 新增片段):
    | plan | `G-plan-fact` | `pre-analyze-check.py --stage plan`（…；SC→acceptance scenario 覆盖判定语义 owner：`shared/workflow/acceptance-hardening.md` § Success Criteria Acceptance Coverage，检查名登记：`shared/declarations/facts/driver-gate-roster.yaml`） | fact-consistency | blocking |

  Failure:
    AssertionError: code-type operators transplanted into the gate owner (C-11): [('plan', 'coverage', ...)]
    the real tree must exit 0; findings=[{'kind': 'code-operator-in-expression-gates', 'stage': 'plan', 'message': "执行算子 carries the code-type operator 'coverage': ..."}]
    # 2 failed, 25 passed (tests/contract/test_isomorphism_map.py)
  ```
- **Why it's a problem**: `test_isomorphism_map.py` 的 C-11 守卫以子串小写匹配扫描 gate-owner 表的操作算子列，`CODE_OPERATORS` 含 `coverage`；delta 在 `G-plan-fact` 行加入 `Success Criteria Acceptance Coverage` 标题字面，导致 `test_gate_operator_column_carries_no_code_type_operator` 与 `test_engine_reports_eight_stages_six_gates_and_zero_findings`（"the real tree must exit 0"）同时转红。两名均不在冻结基线 285 中；该编辑由 pkg4（`03ac4b969`）引入，pkg4 的 8 模块相关套件与 pkg7 的 GATE-1 均未覆盖该守卫模块。
- **Proposed fix**: 改写 `expression-gates.md:48` 的指针措辞，保留对语义 owner 与 roster 的指针但不出现 `coverage` 代码类算子 token（例如引用 `shared/workflow/acceptance-hardening.md` 的章节路径/锚而不复写其标题字面，或用语义化措辞承接），随后复跑 `tests/contract/test_isomorphism_map.py` 确认 27 passed。

### F3 — T040 checklist 备注引入 `SC-999` 致使规格自身三阶段门禁 `decision=fail`，SC-003 读数失真（P1）

- **Severity**: P1（artifact 段；implementation 段以 diff 行登记）
- **Category**: Documentation
- **Location**: `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md:44`；`.specify/specs/128-requirements-sc-acceptance/verification.md:35`
- **Evidence** (verbatim):

  ```
  checklists/requirements.md:44:
    门禁 fixture 矩阵（9 对，`pre-analyze-check.py --stage plan`）：`covered-source-a` / `covered-source-b` pass；`no-sc` pass（0 未覆盖）；`missing-sc` 点名 SC-002；`unknown-sc` 点名 SC-999；`empty-scenario` / `empty-evidence` 点名 SC-002；`duplicate-invalid` 点名 SC-001；`prose-only` 点名 SC-001。

  verification.md:35 (SC-003_value 末句):
    …；本 spec --stage plan decision=pass

  Re-run (review):
    $ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage plan --repo .
    pre-analyze-check: stage=plan decision=fail errors=1 advisories=0 waived=0
    {"stage": "plan", "decision": "fail", "findings": [{"check": "dangling-id", "severity": "error", "path": "checklists/requirements.md", "line": 44, "message": "references SC-999 which is not defined"}], ...}
    # --stage requirements / --stage tasks 同样 decision=fail errors=1
  ```
- **Why it's a problem**: `pre-analyze-check.py` 的 `dangling-id` 对规格目录内全部 markdown 行做 `SC-\d{3}` 引用扫描；checklist 备注引用 fixture 示例 id `SC-999` 被当作未定义 SC 引用，使最终树上三阶段确定性门禁全红。该备注是 pkg7 T040 在最后一次 `pre-analyze` 读数（`quickstart-run.md` 10:51:53Z `decision=pass`）之后追加的（`935b9d983`），T044 Completion Gate 只复跑 GATE-1…GATE-5，未复跑 `pre-analyze-check`，因此失真读数进入 `verification.md` 与 checklist。
- **Proposed fix**: 将 `checklists/requirements.md:44` 的 `SC-999` 字面改写为不含未定义 `SC-NNN` 字面的表述（例如「unknown-sc 点名该 fixture 的未定义 SC id」）；复跑 `pre-analyze-check.py --stage plan/requirements/tasks --repo .` 确认 `decision=pass`；刷新 `verification.md:35` 的 SC-003 读数为终态树读数。

### F4 — SC-005 "零新增失败" 由手挑 17 文件套件背书，与忠实相关集读数不符（P1）

- **Severity**: P1（artifact 段）
- **Category**: Documentation
- **Location**: `.specify/specs/128-requirements-sc-acceptance/verification.md:45`（SC-005_value）、`:332-345`（GATE-1 读数）；`.specify/specs/128-requirements-sc-acceptance/plan.md:401`（F10 归类）；`.specify/specs/128-requirements-sc-acceptance/tasks.md:31`（GATE-1 17 文件清单）
- **Evidence** (verbatim):

  ```
  verification.md:45:
    SC-005_value=镜像零新增漂移：…；受影响 17 文件套件 10 failed / 340 passed，全 10 失败名均在冻结基线 285 名内（comm -13 空，零新增失败）

  verification.md GATE-1 reading:
    $ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <GATE-1 17 files> -q --names-out .specify/.tmp/pkg7/gate1-names.txt
    10 failed, 340 passed, 384 warnings in 7.74s   exit_code=1 (pytest; 10 failed)
    → PASS (zero NEW failures)

  plan.md:401 (F10 hits):
    coincidental … `tests/unit/test_pre_analyze_clause_form.py:29`, … — reason: comments / CLI-surface and roster references / tasks-stage unit fixtures; no assertion changes

  Review targeted-set-v1 (245 files, stage_base=db1e4ecbd):
    171 failed, 5070 passed, 3 skipped (parallel) + 2 failed, 15 passed (serial) → 173 names; 167 in baseline; 6 NEW
  ```
- **Why it's a problem**: SC-005 判据对象是「定向相关套件相对冻结基线零新增失败」，而 `verification.md` 的 `pass` 只由手挑 17 文件清单支撑；忠实相关集（`targeted-set-v1` 245 文件）读出 6 个基线外新失败名（F1/F2）。FIS F10 把 `test_pre_analyze_clause_form.py` 判为「tasks-stage unit fixtures; no assertion changes」，事实是该模块多处运行 `--stage plan`；`test_isomorphism_map.py` 根本不在 F10 命中中。验收读数与证据范围不一致，读者据制品判定零回归会得出错误结论。
- **Proposed fix**: 修复 F1/F2 后，用 `targeted-set-v1` 机械派生的相关集（不以手挑清单）重跑名称级比较并把新读数写回 `verification.md` SC-005 / GATE-1 段；在 `plan.md` FIS F10 把该模块改为 affected 并补 `test_isomorphism_map.py` 的扫描面（gate-owner 表代码类算子守卫）。

### F5 — GATE-1 手挑模块清单而非 `targeted-set-v1` 机械派生，回归逃过 implement 收口（P1）

- **Severity**: P1（process 段；125 F3 类复发）
- **Category**: Workflow
- **Location**: `.specify/specs/128-requirements-sc-acceptance/tasks.md:31`（GATE-1 17 文件清单）；`.specify/specs/128-requirements-sc-acceptance/test-evidence/affected-suite-run.txt`；`plan.md:401`（FIS 只扫 token）
- **Evidence** (verbatim):

  ```
  tasks.md:31 GATE-1 check list (17 files):
    tests/contract/test_requirements_sections_contract.py … tests/integration/test_expression_line_pilot.py -q
    # 未含 tests/unit/test_pre_analyze_clause_form.py 与 tests/contract/test_isomorphism_map.py

  plan.md:401 F10:
    coincidental `… test_pre_analyze_clause_form.py:29, …` — reason: comments / CLI-surface and roster references / tasks-stage unit fixtures; no assertion changes
  ```
- **Why it's a problem**: implement 收口用一份手挑 17 文件清单（T042 GATE-1）与 smoke 4 模块验证「零新增失败」，没有用固定选择程序 `targeted-set-v1` 从改动路径机械派生相关测试集；FIS 也只按 token 命中扫 `tests/`，不找「调用 `--stage plan` 的既有测试」与「读取 gate-owner 表的守卫」。结果 pkg4 引入的 6 个新失败一路通过 pkg4/pkg7 verifier 与 T044 五道 GATE，直到 review 的 245 文件定向集才暴露。这是 125 round 1 F3 的同一类问题复发（当时建议「GATE-1 测试集由 targeted-set-v1 机械派生」仍开放）。
- **Proposed fix**: 框架级：`templates/tasks-template.md` § Completion Gate GATE-1 与 `skills/internal/implement-feature/SKILL.md` 自托管收口段要求测试集由 `targeted-set-v1`（或等价固定选择程序）从改动路径机械派生并记录 selection_basis；`templates/plan-template.md` § Fact Impact Sweep / `skills/internal/create-plan/SKILL.md` 的扫描面增加「按阶段入口调用点与 owner 表消费守卫」的 fact 类。spec 本地先按 F4 修复读数。

### F6 — SC-007 变更集计数与清单相对 REVIEW_HEAD 漂移 2 路径（P2）

- **Severity**: P2（artifact 段）
- **Category**: Documentation
- **Location**: `.specify/specs/128-requirements-sc-acceptance/verification.md:55`（SC-007_value）、`:87-100`（§ Scope readings）
- **Evidence** (verbatim):

  ```
  verification.md:55:
    SC-007_value=变更集（相对 feature base 3152eaa21）= 190 路径 = EAS 77 具名 + 证据落点类 80（75 pkg6 + 5 pkg7 evidence）+ 具名 out-of-union 33 …；字面 change_set − (EAS 77 ∪ sink 80) = 33 路径

  verification.md:87-90:
    Change set = `git diff --name-only 3152eaa21..HEAD` ∪ untracked (`git status --porcelain`) at the
    T043 close-out tree = **190 paths** (coverage audit baseline …, T036/T037 185 paths + 5 pkg7 evidence-sink files)

  Review recomputation at REVIEW_HEAD db1e4ecbd:
    git diff --name-only 3152eaa21..db1e4ecbd → 192 paths
    actual − listed = 2: test-evidence/closure-verdict.json, test-evidence/stage-evidence-index.md
  ```
- **Why it's a problem**: SC-007 的变更集计数与清单是在 T043 树（`935b9d983`）量得 190 路径；`db1e4ecbd` 收尾提交又新增 2 个 evidence-sink 文件（`closure-verdict.json`、`stage-evidence-index.md`），未进入 § Scope readings 清单，实际 REVIEW_HEAD 为 192 路径。二者均属证据落点类，违规仍 0、out-of-union 缺口仍 33，故为计数/清单层面的一致性问题（P2）。
- **Proposed fix**: 在 `verification.md` SC-007_value 与 § Scope readings 更新为 REVIEW_HEAD 读数（192 = EAS 77 + 证据落点 82 + out-of-union 33）并把 2 个 close-out evidence-sink 路径补入清单，或具名标注该清单量测时点为 `935b9d983`。

### F7 — completion gate 缺终态 `pre-analyze-check` 读数；`dangling-id` 扫描 checklist 散文触发未定义 id 误报（P2）

- **Severity**: P2（process 段）
- **Category**: Workflow
- **Location**: `.specify/specs/128-requirements-sc-acceptance/verification.md:327-345`（T044 Completion Gate 仅 GATE-1…5）；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:494-519`（`check_references` 对规格目录内全部 markdown 原文行扫描 `SC_REF`）
- **Evidence** (verbatim):

  ```
  verification.md:327-330:
    ## Completion Gate readings (T044, 2026-12-16)
    All five gate check commands from `tasks.md` § Completion Gate were re-run on the close-out tree …

  pre-analyze-check.py check_references:
    for number, line in live_lines(read_file(path)):
        ...
        for match in SC_REF.finditer(line):
            key = "SC-" + match.group(1)
            if key not in sc:
                add(findings, declared_check("dangling-id"), "error", rel, number,
                    "references %s which is not defined" % key)
  ```
- **Why it's a problem**: T040 在最后一次 `pre-analyze` 读数之后追加 checklist 备注；T044 只复跑 GATE-1…GATE-5，没有终态 `pre-analyze-check` 读数，因而规格目录内散文式 fixture 示例 id（`SC-999`）把三阶段门禁打红未被发现。`dangling-id` 对 prose/code span 一视同仁，引用示例 id 的说明文字会被判为悬空引用，属可复现的工具摩擦。
- **Proposed fix**: （a）在 Completion Gate（`skills/internal/implement-feature/SKILL.md` / `templates/tasks-template.md`）增加终态 `pre-analyze-check.py --stage plan --repo .` 读数；（b）让 `dangling-id` 跳过 inline-code / fenced code 内的 id 或 checklist notes 段，或在 owner 文档声明规格目录散文不得书写未定义 `SC-NNN` 字面。

## 4. What Worked — Preserve (Brief)

- **委托保真逐字**：`**Input**` 60 / 211 / 306 chars 与派发简报 §1 逐字符一致（本轮独立复算三项全 True）。
- **单一 owner 与指针纪律**：三节契约 + 例外 → `requirements-guidelines.md`；覆盖语义 → `acceptance-hardening.md`；算子/调用点 → `expression-gates.md`；检查名 → `driver-gate-roster.yaml`；定义点计数 = 1（C-403 守卫断言）；模板只承载骨架与指针。
- **镜像与分发**：`sync-mirrors.py --check` 六对 + 六投影 `byte-identical`（rc 0，复跑一致）；10 对触碰 source/mirror 逐字节一致；fresh `specify init` fixture 收到两份更新模板（`distribution-check.txt`）。
- **红先真实**：`red-first-2026-12-16.txt` rc 1 / 42 failed / 17 passed，全部 missing-subject 断言失败；`verification.md` 五键块与 GATE-5 复验一致。
- **可判定谓词 + 矩阵**：`valid_scenario_cell` 的 `US<n> 场景 <m>` / Given-When-Then 有序整词谓词与 9 对 gate fixture 矩阵（含 duplicate-invalid、prose-only、no-sc）逐类点名 SC id；类中立。
- **声明行作用域**：`assumptions-required` 复用 `path-marker` 的声明谓词（legacy 豁免），`LABELS` / docstring / `REQUIREMENTS_CHECKS` pin 同趟更新；49/49 声明类语料零回退。
- **零新机制**：无新源文件/新命令/新分类数据；`scan-confirmation-gates.py` 30 blocking / 0 violations 与基线一致。
- **诚实 partial**：SC-007 33 条 out-of-union 路径逐条具名并带完整五字段 ladder + unblock，不静默重分类。
- **基线纪律与定向集价值**：E2 全量基线一次冻结（285 名 sha256 `d7399d05…`）；`targeted-set-v1` 245 文件机械派生在 review 阶段精确暴露出被手挑清单漏掉的 6 个新失败。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Automation / Scripts

- **更新既有 plan 阶段单测 fixture 与 `G-plan-fact` 行措辞** — Target: `tests/unit/test_pre_analyze_clause_form.py`（`_spec()` fixture）与 `shared/workflow/expression-gates.md:48`（absolute supplement: `/storage/project/cloud-native-ai/spec-kit/tests/unit/test_pre_analyze_clause_form.py`、`/storage/project/cloud-native-ai/spec-kit/shared/workflow/expression-gates.md`）。Change: 为 `_spec()` 的最小 plan 补有效覆盖链接；改写 `G-plan-fact` 指针文本避免 `coverage` 代码类算子 token。Source: F1 / F2。Expected impact: 6 个基线外新失败清零，合入门禁回到 `allow`。
- **`dangling-id` 不把散文中的示例 id 当引用** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`check_references` 约 494-519 行）。Change: 对 `SC_REF` 扫描跳过 inline-code / fenced 代码内的 token 或明确豁免 checklist notes 段，或在规则中声明规格目录散文禁写未定义 `SC-NNN` 字面。Source: F3 / F7。Expected impact: 说明性备注不再把规格目录三阶段门禁打红。

### 5.2 Workflow

- **GATE-1 测试集由 `targeted-set-v1` 机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`（自托管收口段）。Change: GATE-1 不得只手挑模块清单；测试集须由固定选择程序从改动路径机械派生并记录 selection_basis，`comm -13` 为空作为硬判据。Source: F5 / F4。Expected impact: 既有调用面/守卫回归在 implement 收口即暴露（125 F3 复发闭环）。
- **Fact Impact Sweep 增加「阶段入口调用点与 owner 表消费守卫」命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep）与 `skills/internal/create-plan/SKILL.md`。Change: 扫描调用 `--stage <stage>` 的既有测试与读取被改 owner 表的守卫（如 isomorphism map），命中即 affected 并在 EAS/兼容清单落位。Source: F4 / F1 / F2。Expected impact: FIS 不再把 plan 阶段调用模块误判为 coincidental。
- **Completion Gate 增补终态 `pre-analyze-check` 读数** — Target: `skills/internal/implement-feature/SKILL.md` / `templates/tasks-template.md` § Completion Gate。Change: 终态树复跑 `pre-analyze-check.py --stage plan --repo .` 并把 `decision/errors` 写入 `verification.md`。Source: F3 / F7。Expected impact: 收口后对规格目录的散文编辑不会静默打红门禁。

### 5.3 Documentation

- **刷新 `verification.md` 的 SC-003 / SC-005 / SC-007 读数与清单** — Target: `.specify/specs/128-requirements-sc-acceptance/verification.md`（:35 / :45 / :55 / :87-100）与 `checklists/requirements.md:44`，以及 `plan.md:401` FIS F10 归类。Change: 按 F1–F4 / F6 的修复改写过时读数与清单，并在修复后重跑 `pre-analyze` 与机械派生相关集。Source: F3 / F4 / F6。Expected impact: 验收记录在终态树可复算，消除状态声明与证据范围的错位。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | 补既有 clause-form 单测 fixture 覆盖链接；改写 `G-plan-fact` 行的 `coverage` token | `tests/unit/test_pre_analyze_clause_form.py`；`shared/workflow/expression-gates.md:48` | F1 / F2 |
| P1 | GATE-1 由 `targeted-set-v1` 机械派生；FIS 纳入阶段入口调用点与 owner 表守卫 | `templates/tasks-template.md`；`skills/internal/implement-feature/SKILL.md`；`templates/plan-template.md`；`skills/internal/create-plan/SKILL.md` | F5 / F4 |
| P1 | 改写 `SC-999` 备注并刷新 SC-003 / SC-005 终态读数与 F10 归类 | `checklists/requirements.md:44`；`verification.md`；`plan.md:401` | F3 / F4 |
| P2 | `dangling-id` 跳过散文示例 id；Completion Gate 加终态 `pre-analyze-check` 读数 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`；`skills/internal/implement-feature/SKILL.md` | F7 |
| P2 | 刷新 SC-007 计数/清单为 REVIEW_HEAD 读数（192 = 77 + 82 + 33） | `verification.md` | F6 |

## 7. Self-Containment Check

- [x] Every target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F7 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **P0 findings F1 and F2 were raised in this review and independently validated by fresh-context read-only validation subagents disjoint from the detecting session; both returned `confirm` (severity P0 stands; 2 sent / 2 confirm / 0 downgrade / 0 reject; evidence: `test-evidence/review-p0-validation.txt`).**

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引

| Path | Content |
|------|---------|
| `.specify/specs/128-requirements-sc-acceptance/review.md` | 本报告（四段 + ARC + 迁移判定） |
| `.specify/specs/128-requirements-sc-acceptance/code-review.md` | 代码段记录（blocking 2 / important 1 / suggestion 2 / praise 2；receipt changed 98 / judged 69 / skipped 29 / gap 0；gate `deny`） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review.jsonl` | E3 `stage-status` 行（`status=ran`；`stage_base=db1e4ecbd`；245 路径；173 failed / 5085 passed；6 新失败名） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-selection.txt` | targeted-set-v1 选择记录（245 路径，sha256 `a51e71b9…`；changed_paths 7） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.txt` | 245 文件定向集完整输出（parallel 171 failed / 5070 passed / 3 skipped + serial 2 failed / 15 passed；rc 1） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-targeted.names.txt` | 失败名清单 173 条 |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-new-failures.txt` | 基线外新失败 6 条（F1 ×4 + F2 ×2） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-arc.json` / `review-arc.stdout.txt` | ARC 检查器原样输出（accept / final 3/3 / claimed Implemented） |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-code-review-steps.txt` | 代码段非交互路径 base / triage / start / note ×7 / receipt / report 输出 |
| `.specify/specs/128-requirements-sc-acceptance/test-evidence/review-p0-validation.txt` | P0 发现独立验证记录（F1/F2 各 `confirm`） |
