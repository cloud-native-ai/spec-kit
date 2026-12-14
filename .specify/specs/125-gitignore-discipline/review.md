# SDD 评审报告（四段 + ARC）：125-gitignore-discipline（Gitignore Discipline（忽略纪律））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=64960108e4fd9e35a1355c09f876ede94b752223`（short `64960108e`）；`REVIEW_HEAD=1ad36eefca613559b1e85676bff2dd3a24cad911`（short `1ad36eefc`）。两值与 checkpoint 07 / implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致。其后的 `8b374a1e5`（U4 `HARD_GATE_END_SHA` 重写 + closure 复跑）与 `af453eb53`（U4 records + test-budget audit + implement wrap-up 补跑 + checkpoint 07）为 **range 外推记录提交**；评审运行时 HEAD = `af453eb53`，diff 比对固定于 `REVIEW_HEAD`（`1ad36eefc`）。
>
> 本报告按 `/speckit.review` 固定顺序成文：过程段 → 制品段 → 实现段 → 代码段 → Acceptance Reality Check（ARC，非第五段）。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。代码段记录另落 `.specify/specs/125-gitignore-discipline/code-review.md`。

## 裁决摘要（Overall verdict）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（改进发现：P1×1 = F3、P2×1 = F6） |
| 制品段 | `pass`（发现：P1×1 = F2、P2×2 = F4 / F5；覆盖率 43 / 43，missing: none） |
| 实现段 | `blocked`（发现：P0×1 = F1、P1×1 = F2 同源实现侧；回归失败） |
| 代码段 | `blocked`（blocking 1 / important 1 / suggestion 2 / praise 4；gate `deny`；receipt changed 47 / judged 23 / skipped 24 / gap 0） |
| ARC | checker `verdict=accept`；`final_path` pass 3 / total 3；claimed `Implemented` → comparison **`agree`**（无 F-ACCEPTANCE） |
| `Implemented → Ready for Review` | **refused**——条件 (c) 失败（当前 `code-review.md` 含 1 条 `blocking`）；named refusal literal **`blocking-unresolved`**；两载体状态保持 `Implemented` 未写 |
| 发现计数 | **P0 1 · P1 2 · P2 3**（6 条：F1…F6） |

**结论**：实现体量完整、绝大多数读数诚实且可复算（43/43 期望制品在位、26/26 守卫绿、宪法双落地钉值同趟、镜像与分发自托管闭合），但本线引入 **1 个基线外新失败名**（122 契约守卫 `test_channel_engineering.py::test_instructions_pointer_section_untouched`，因 live `.specify/instructions.md` 新增章节而转红），且规则正文存在 1 处与 FR-006 互斥的遗留措辞（owner 页 §2(c) / C-19）。按无人值守 disposition：评审停止于迁移之前并如实报告拒绝，不翻转两载体。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 125 / `125-gitignore-discipline` |
| Requirement Name | Gitignore Discipline（忽略纪律） |
| Related Feature | Feature 125 Gitignore Discipline（忽略纪律） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（`git branch -r --contains 1ad36eefc` 为空；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 1ad36eefc:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `125-gitignore-discipline` |
| Commit SHA | `1ad36eefca613559b1e85676bff2dd3a24cad911`（short `1ad36eefc` = REVIEW_HEAD）；评审运行时 HEAD = `af453eb53314abe0dab4b834b9783adfc852020e`（range 外推记录提交） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/125-gitignore-discipline` |
| Review Date | 2026-12-14 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC） |
| Environment | Linux x64 5.10.134；CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `1ad36eefc`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | `.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/prompt-review.md`（external — 驱动运行时目录，不在 worktree 内） |
| Run id | `r20261214T125243Z-125a`（沿状态脊） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 367 | `.specify/specs/125-gitignore-discipline/requirements.md` | 23 FR / 10 SC / 14 A / 10 RS / 6 EP；Clarifications 11 行 Q；**Input 182 chars 逐字** |
| plan.md | 475 | `.specify/specs/125-gitignore-discipline/plan.md` | Constitution Check 25 行；T-001…T-003；EAS 33 成员；FIS affected 4 files / 6 entries；EP 全 verified；Inherited Blockers 3 行 |
| research.md | 216 | `.specify/specs/125-gitignore-discipline/research.md` | Q1–Q8 + M-01…M-11 + C-D1…C-D6 |
| data-model.md | 164 | `.specify/specs/125-gitignore-discipline/data-model.md` | E-1…E-11 / I-01…I-10 / V-01…V-12 |
| quickstart.md | 74 | `.specify/specs/125-gitignore-discipline/quickstart.md` | S-1…S-4（S-2/S-4 按例声明前提） |
| contracts/ ×5 | 125（27/27/25/18/28） | `.specify/specs/125-gitignore-discipline/contracts/` | 5 份 24 条款 C-01…C-24 |
| feature-ref.md | 102 | `.specify/specs/125-gitignore-discipline/feature-ref.md` | 交付根 6 行 + 镜像映射 7 行 + FR→条款 23 行 + SC→证据 10 行 + 跨特性边界 5 行 |
| tasks.md | 322 | `.specify/specs/125-gitignore-discipline/tasks.md` | 30 任务行全 `[X]`（0 `[ ]` / 0 `[>]` / 0 `[~]`）；9 相位；Tests Mode ON；绿点 24/24；GATE-1…5 |
| verification.md | 390 | `.specify/specs/125-gitignore-discipline/verification.md` | 红跑五键块；Review dimensions；smoke 三键；SC-001…SC-010 行（SC-009 partial 带五字段 ladder）；GATE-1…5 读数；HARD_GATE 两行 |
| review.md | 本文件 | `.specify/specs/125-gitignore-discipline/review.md` | 本报告（四段 + ARC + 迁移判定） |
| code-review.md | 259 | `.specify/specs/125-gitignore-discipline/code-review.md` | 代码段记录：blocking 1 / important 1 / suggestion 2 / praise 4；receipt changed 47 / judged 23 / skipped 24 / gap 0；verdict `blocked` |
| checklists/ ×2 | 40 / 98 | `.specify/specs/125-gitignore-discipline/checklists/` | requirements.md（40 条）+ requirements-quality-2026-12-14.md（40 CHK / 11 类高风险面） |
| checkpoints/ 01–07 | 37/36/35/35/36/36/36 | `.specify/specs/125-gitignore-discipline/checkpoints/` | 7 份阶段 checkpoint（schema 齐备，direction audit `on-track`） |
| test-evidence/ | — | `.specify/specs/125-gitignore-discipline/test-evidence/` | 阶段证据（`analyze/merged-report.md` 457 行等）+ 本评审新增 `review-*` 证据 7 件与 `review.jsonl` E3 行 |
| notes/ ×3 | 99/82/52 | `.specify/specs/125-gitignore-discipline/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| Owner page | 154 | `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`） | 规则正文唯一 owner 页（9 个 `##` 节，封闭五项例外表，授权记录四字段） |
| Gate script | 514 | `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`） | 只读确定性门控：`check-ignore` / `classify`，退出 0/1/2 |
| Guard module | 1153 | `tests/contract/test_gitignore_discipline.py` | 26 个测试函数：FR-013(a)–(e) + 例外/边界 + 接口面 + 结构断言 |
| Framework diffs | — | `templates/constitution-template.md`（+28）· `.specify/constitution.md`（52 行 diff）· `templates/instructions-template.md`（+9）· `.specify/instructions.md`（+9）· `shared/workflow/artifact-commit-step.md`（+2）· `skills/internal/manage-constitution/SKILL.md`（+10）+ 6 个 `.specify/` 镜像 | 双落地、指针接线、MUST-include 第 18 条、镜像 byte-identical |
| Pinned tests ×4 | — | `tests/contract/test_constitution_double_landing.py` / `test_fast_fail_discipline.py` / `test_pinning_distribution.py` / `test_script_interface_contract.py` | 同趟重钉（25/26/18/watchlist 12；1.23.0、43/44、26/25、12；42/43→43/44 + mutation；14→18） |
| Lifecycle carriers | — | `.specify/features/125-gitignore-discipline.md`、`.specify/features.md`（125 行） | 两载体 `Implemented`（一致；本次评审未改） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements（U2→U4 pass） | 提交 `9d22d75d3` / `7821bb644` / `a9bee0384`；checkpoint 01；`requirements.md` 23 FR / 10 SC；`verbatim-check.txt` 182 chars 逐字；validator 0/0 | 手工建 spec（简报固定身份，避免脚本推导 126）——已在 checkpoint 01 具名 |
| 2 | clarify（U4 pass） | 提交 `bebf48221` / `4e3fa2c04`；checkpoint 02；Clarifications 5→11 追加（FR-002/005/008/010/011/013/014/015 回写）；A-10 复扫保留绑定 125 | 无 |
| 3 | plan（U4 pass） | 提交 `9f1e77d8a` / `3642c579c`；checkpoint 03；plan/research/data-model/quickstart/5 contracts(24 条款)/feature-ref；`plan_constraint=active`（activated 13:32:03Z） | plan 对 requirements FR-005 做一处记号级澄清（已披露，非语义） |
| 4 | tasks（U4 pass） | 提交 `5adf8fd4a` / `aed0c256c`；checkpoint 04；30 行 / 9 相位 / 绿点 24/24；`coverage-baseline.txt` 787 行 / 785 名 | 无 |
| 5 | checklist（U4 pass） | 提交 `65bff3c91` / `7e3d5bfac`；checkpoint 05；`requirements-quality-2026-12-14.md` 40 CHK；`pre-analyze-check` 无 checklist 算子（工具覆盖读数，非制品失败） | 无 |
| 6 | analyze R1（3 只读 worker + 8 验证器） | a1/a2/a3 findings（56 条：C0/H8/M33/L15）；验证 confirm 6 / downgrade 1 / reject 1；门未过 → 回环 1 | 无 |
| 7 | repair-r1 | 提交 `763cdc3f9`；requirements/contracts/tasks 修复 6 确认 H；PLAN-EDIT minor ×2（2 contracts）；requirements rebaseline 至 `763cdc3f9` | PLAN-EDIT minor 均已申报并经 driver 核实（已知事实 ④） |
| 8 | analyze R2（3 worker + 5 验证器）→ repair-r2 | R2 新增 C0/H5；确认 4 / reject 1；`7b9d62e72` 修复 4 确认 H；PLAN-EDIT minor ×4（plan/data-model/research/feature-ref）；门复跑全 pass | 同上（已知事实 ④） |
| 9 | analyze R3（3 worker + 1 验证器）→ integrate | R3 新增 H1 被 reject（watchlist 实为 11）；**新增确认 C/H = 0 且前轮确认 C/H 10 条全闭合 → PASS**；`6a0c789f5` records；checkpoint 06 `64960108e` | 驱动侧补跑 analyze Wrap-up 记账（驱动构造缺陷，已披露——已知事实 ③） |
| 10 | implement pkg1（T001–T010） | 提交 `e722c5e77` / `138540356` / `46434d912` / `141df338a` / `2a29384e0`；E2 baseline 全量恰一次：**11053 passed / 281 failed**（`baseline-failed.txt` 281 名）；红跑 T005 26 failed（全部 `artifact missing`） | 无 |
| 11 | implement pkg2（T011–T017） | 提交 `66c2db13d` / `29a477927` / `06432cad6` / `4c4d3c383`；US3 21 passed / US4 2 / US5 8；verifier 首跑 INCOMPLETE → 重试 pass | 无 |
| 12 | implement pkg3（T018–T030） | 提交 `0ff36846b` / `6e25183f8`；30/30 `[X]`；镜子 `--check` rc 0；fresh init pass；两载体 `Implemented`；closure-acceptance `accept`；GATE-1 10 模块 300 passed / 9 failed（全在 281 名内，`comm -13` 空） | 两载体 `Implemented` 于 `6e25183f8` 先于 closure 读数翻转（同 124 pkg3 先例，具名偏差——已知事实 ②）；**GATE-1 的 10 模块清单不含 `test_channel_engineering.py`（后果见 F1）** |
| 13 | implement-integrate（收尾） | 提交 `1ad36eefc`：`closure-verdict.json`（accept, final 3/3）+ `stage-evidence-index.md`（`CLOSURE_READING_COMMIT=6e25183f8`）+ `HARD_GATE_BASE_SHA=aaccec31d` / `HARD_GATE_END_SHA=6e25183f8`（候选树） | 集成器纠正类披露：BASE 取 feature base `aaccec31d`（非 `9d22d75d3^`）——已在 checkpoint 07 具名 |
| 14 | implement U4（range 外） | 提交 `8b374a1e5`：`HARD_GATE_END_SHA` 重写为 `1ad36eefc` + `u4-rerun.json`（accept）；`af453eb53`：`u4-guard-run.txt`（14 passed / 2 failed 均为 baseline 既有名）、test-budget audit（review 待位）、driver 补跑 implement Wrap-up、checkpoint 07 | driver 补跑 implement Wrap-up（已知事实 ③）；U4 两失败为 baseline 既有（已知事实 ①） |
| 15 | **review（本次）**：四段 + ARC；定向 241 文件复跑 | `review.jsonl`（E3 `status=ran`）；`review-targeted.txt`（165 failed/5012 passed/3 skipped + 2 failed/15 passed）；`comm -13 baseline-failed.txt = 1`（**F1**）；`code-review.md`（blocking 1 → gate deny）；`review-arc.json`（accept / agree） | 派发写面只列 `review.md` + `test-evidence/`，与组合双记录规则冲突（**F6**，本报告按组合规则写 `code-review.md` 并披露；不写 feature detail `## Latest Review`、不改两载体） |

**过程段结论：pass（不阻断）。** 完整链（requirements → clarify → plan → tasks → checklist → analyze 3 轮 + 2 修复 + 验证波 → implement 3 包 + 集成器 + U4）按序落地，checkpoint 01–07 齐备，委托原文 182 chars 逐字一致（本评审独立逐字符复算：`equal=True, diffs=0, @.gitignore preserved`），analyze 验证波 confirm/downgrade/reject 先例被正确沿用。过程改进发现 2 条（F3 P1：FIS 对闭环守卫的盲区复现，124 遗留；F6 P2：写面枚举与组合规则冲突复现，124 遗留）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 1 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec.（F1：1 个基线外新失败名 → 迁移拒绝） |
| P1 | 2 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll.（F2 规则正文矛盾；F3 FIS 闭环守卫盲区复现） |
| P2 | 3 | Quality-of-life. Compounding gains across many specs.（F4 / F5 / F6） |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 1（F6） |
| Automation / Scripts | 0 |
| Workflow | 2（F1 / F3） |
| Documentation | 3（F2 / F4 / F5） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `64960108e4fd9e35a1355c09f876ede94b752223` | `git-delta-review.sh base --spec ... --since 64960108e --head 1ad36eefc`（explicit） |
| Head commit | `1ad36eefca613559b1e85676bff2dd3a24cad911` | `REVIEW_HEAD`（运行开始固定） |
| Base source | `explicit` | `base` / `start` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `47` / `23` / `24` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `blocked` | `receipt` 输出 `verdict=blocked`（blocking_entries=1） |
| Gate verdict | `blocking-unresolved` | `report --summary --file code-review.md`：blocking 1 / important 1 / suggestion 2 / praise 4；`gate=deny`（退出 1）；迁移拒绝字面 = `blocking-unresolved` |
| Reason, when one applies | none | — |
| Uncommitted scope | `> **未提交范围（未评审）**: 6 个未提交路径未计入本次评审对象（.specify/specs/125-gitignore-discipline/test-evidence/review-arc.json, …review-new-failures.txt, …review-selection.txt, …review-smoke-run.txt, …review-targeted.names.txt, …review-targeted.txt）；本回执不对该范围给出任何结论。`（记录内披露原文；提交后这些路径成为评审证据） | `code-review.md` 披露句 |
| Record | `.specify/specs/125-gitignore-discipline/code-review.md` | 非交互五步路径（base → start → note ×8 → receipt → report → capture；capture 按框架帽 `skipped hat=framework`） |
| Archive | `none` | `start` 输出（首次记录，无轮转） |

代码段意见正文在 `code-review.md`：**blocking 1**（`.specify/instructions.md:120`，F1 回归）、**important 1**（`shared/guidelines/gitignore-discipline.md:38`，F2 规则措辞）、**suggestion 2**（`tests/contract/test_gitignore_discipline.py:1129` OSOT 计点恒真；`scripts/python/gitignore-gate.py:385` 非对象 JSON Lines 边界）、**praise 4**（门控契约逐条对齐；守卫覆盖与红跑真实性；宪法双落地同趟钉值；check-ignore 输入/退出码封闭）。skip 24 件 = 18 个 `test-evidence/*`（generated）+ 3 个 `notes/*`（non-code-file）+ `baseline-failed.txt`（generated）+ `coverage-baseline.txt`（generated），跳过不计覆盖信用；gap 0。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 43 成员 = plan EAS 33 具名成员（12 件规格制品 + 21 件共享交付/镜像/守卫/注册表）+ standard-spec-stage 后段成员 10（`tasks.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-14.md`、`checkpoints/01…07-implement.md`） | plan `### Expected Artifact Set`（standard，33 成员）+ 本切片阶段规则 |
| Coverage line | `43 / 43` — missing: none | 逐成员存在性（2026-12-14 实读）；另独立核验 FR 23/23、条款 24/24、绿点 24/24、SC 证据指针存在 |
| Missing members | none | — |
| Segment verdict | `pass`（发现 P1×1、P2×2；无 P0） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md` | 17 | — | **F2 — C-19 遗留「或取得显式授权」创建出口**：FR-006 ③（`requirements.md:208`）已改为「依 FR-015 的封闭例外规则修订 owner 页增补例外」且判据写明「未覆盖且非意图交付物的路径无『显式授权』类创建出口」，C-19 仍写「…或取得显式授权」，owner 页 §2(c) 照抄为「取得第 6 节第 (4) 项的显式授权」（§6(4) 实为 `git add -f` 暂存豁免）。修复：C-19 与 owner 页 §2(c) 对齐 FR-006 ③ 并重生成镜像。 |
| P2 | `.specify/specs/125-gitignore-discipline/verification.md` | 115 | — | **F4 — SC-009 记为 `partial`（五字段 ladder 完整）**：字面允许差异集（33 EAS ∪ C-23 落点类）之外仍有 35 路径（9 后段流程制品 + 1 driver slot `baseline-failed.txt` + 25 框架阶段记账）；诚实读数、非 pass；owner 需修订 allowed-set 定义或取得 waive 后字面复算（`SC-009_unblock`）。 |
| P2 | `.specify/specs/125-gitignore-discipline/requirements.md` | 222 | — | **F5 — FR-014 clarify 措辞滞后**：仍写 `git check-ignore --stdin -z`（同 `:364`），而 C-09 / C-11 / C-20(b) 与实现统一为 `git check-ignore --no-index --stdin -z`；requirements 全文 0 次 `--no-index`。行为已由契约细化，需求措辞未同步。 |

**五维读数**：**完备性** 43/43；**内部一致性**——FR→条款 23/23（`feature-ref.md` 映射逐行可解析）、条款→任务绿点 24/24 各恰一次、SC→证据 10/10（`SC-NNN_evidence` 指针文件全部存在）、两载体状态一致（均 `Implemented`）；发现 1 处措辞矛盾（F2）与 1 处需求措辞滞后（F5）。**可追溯性**——23 FR 全部至少一条任务行引用；30 任务行全 `[X]`；10 SC 均有状态行与证据指针；`SC-001/002/003`（final）pass。**依赖与前提**——EP-001…EP-006 全部 `verified`；Inherited Blockers 3 行（2 `not-applicable` + 1 零行读数哨兵行）；Decision Tensions T-001…T-003 带 discriminating_evidence 与 revision_trigger。**验收诚实**——红跑五键块有效（26 names == count，证据文件非空）；smoke 三键唯一且证据存在非空；SC-009 `partial` 带完整五字段 ladder（非法行触发条件不成立）；无 P0 级验收不诚实。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `64960108e4fd9e35a1355c09f876ede94b752223` | 同 §2.1（`git-delta-review.sh base`，explicit） |
| Head commit | `1ad36eefca613559b1e85676bff2dd3a24cad911` | `REVIEW_HEAD` |
| Base source | `explicit` | 派发声明与 `base` 输出一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py` | `verification.md:69`（T029 记录）逐字；本评审复跑同命令 |
| Smoke exit code | `0`（复跑 26 passed in 6.61s） | `test-evidence/review-smoke-run.txt`；原记录 `smoke-2026-12-14.txt`（26 passed）一致 |
| Smoke evidence path | `.specify/specs/125-gitignore-discipline/test-evidence/review-smoke-run.txt`（存在且非空；原 `smoke-2026-12-14.txt` 亦存在非空） | 本评审复跑捕获 + `verification.md:71` |
| Scope and regression verdict | **范围：pass**——47 文件 delta 全部落在 EAS/证据落点/后段流程制品/注册表，无新增机制/服务/第二分类数据文件；既有 owner 页仅 `artifact-commit-step.md` 一行指针（`git diff --stat` 核实）；4 受钉文件重钉精确且断言未削弱。**回归：fail**——定向集 241 文件复跑产生 **1 个基线外新失败名** `tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched`（F1）；其余 166 个失败名全部 ∈ 冻结 281 名基线（`comm -13 = 1`）；2 个基线失败名已转绿（`test_c26_generator_skill_carries_the_mandate_entry` 等）。 | `test-evidence/review-targeted.txt`、`review-targeted.names.txt`、`review-new-failures.txt`、`review-selection.txt`、`review-jsonl` |
| Segment verdict | `blocked` | F1（P0） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `.specify/instructions.md` | 120 | — | **F1 — 122 契约守卫被本 delta 打红（基线外新失败）**：新增顶层章节 `## Gitignore Discipline (忽略纪律)` 使 `tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched` 失败（`AssertionError: the instructions pointer surface changed: ['.specify/instructions.md']`）。该守卫以 122 起点 `1b1174e5f` 为基线 diff 两份 instructions，只允许模板且显式封闭 live；模块不在 GATE-1 的 10 模块清单与 SC-007/FR-023 枚举内，故未被 implement 自托管收口捕获。修复需为 122 闭环守卫落具名 allowance/re-pin（同 124 REC_W1 先例）或调整落地路径，并复跑定向集。 |
| P1 | `shared/guidelines/gitignore-discipline.md` | 38 | — | **F2（实现侧同源）— owner 页 §2(c) 仍以「取得第 6 节第 (4) 项的显式授权」作为未覆盖 scratch 的第三条创建路径**，与 FR-006 ③ 及判据互斥；镜像 `.specify/shared/guidelines/gitignore-discipline.md:38` 同步携带（byte-identical）。 |

**三判读**：正确性——门控脚本行为、守卫用例、宪法/instructions 双落地、钉值与分发读数均在本次独立复跑/复核中成立（26/26 守卫绿；`sync-mirrors --check` 在 implement 证据 rc 0；路由/内容一致），但规则正文遗留 1 处互斥措辞（F2）；范围——delta 无越界工作、无未声明改动；回归——**1 个基线外新失败名**（F1）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（两载体一致：`.specify/features.md` 125 行与 `.specify/features/125-gitignore-discipline.md` `**Status**: Implemented`） | `closure-acceptance-check.py` 读数 `claimed_status` |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/125-gitignore-discipline --repo . --json`（本次复跑 rc 0；`test-evidence/review-arc.json`），逐字抄录，未重算 |
| Comparison verdict | `agree` | checker `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 30 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true。**注意**：ARC 的 `accept` 只覆盖 `final`-path 三行（SC-001/002/003），不替代实现段的回归结论（no-substitution）；迁移拒绝来自代码段 `blocking` 条件（见 §2.5），不是 ARC 的拒绝。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine，按指针抵达）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 30 `[X]` / 0 `[~]` / 0 `[>]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + `code-review.md` + `test-evidence/review-{selection,targeted,targeted.names,new-failures,smoke-run,arc}.txt/json` + `review.jsonl`（写面冲突见 F6） | ✅（附披露） |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | **FAIL**——`blocking_entries=1`（`.specify/instructions.md:120` F1）；`report --summary --file code-review.md` → `gate=deny`（退出 1） | ❌ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 3 / 其余桶全 0；无需 waive | ✅ |

**判定：`Implemented → Ready for Review` refused——named refusal literal `blocking-unresolved`（条件 (c) 失败：当前 `code-review.md` 含 1 条 `blocking`）。** 按无人值守 disposition：halt-and-report，不翻转两载体状态（`.specify/features.md` 与 `.specify/features/125-gitignore-discipline.md` 保持 `Implemented`；本阶段写面不含载体文件，未写 `## Latest Review` 入口）。用户在会话中的显式豁免可解除该拒绝；本报告不推断豁免。

## 3. Findings（Problems & Improvement Targets）

> 每条含逐字引文与具体修复目标。范围为 SDD 过程/制品/实现质量；代码段意见另见 `code-review.md`。

### F1 — 122 契约守卫被本 delta 打红：1 个基线外新失败名（P0）

- **Severity**: P0
- **Category**: Workflow
- **Location**: `.specify/instructions.md:120`（新增 `## Gitignore Discipline (忽略纪律)`）；守卫 `tests/contract/test_channel_engineering.py:929-948`；任务口径 `.specify/specs/125-gitignore-discipline/tasks.md:29`（GATE-1）
- **Evidence** (verbatim quotes):

  ```
      allowed = {INSTRUCTIONS_TEMPLATE_REL}
      offenders = [
          path for path in diff.stdout.split()
          if path not in allowed or path == INSTRUCTIONS_LIVE_REL
      ]
      assert not offenders, (
          f"the instructions pointer surface changed: {offenders}"
      )
  ```

  ```
  AssertionError: the instructions pointer surface changed: ['.specify/instructions.md']
  ```

  ```
  $ LC_ALL=C comm -13 <(LC_ALL=C sort .specify/specs/125-gitignore-discipline/baseline-failed.txt) <(LC_ALL=C sort /tmp/review125-names.txt)
  tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched
  ```

- **Why it's a problem**: FR-005 / SC-001 要求 live `.specify/instructions.md` 携带新章节，但既有 122 契约守卫（C-063）以 122 起点 `1b1174e5f` 为基线比较两份 instructions，只放行模板并显式封闭 live（`or path == INSTRUCTIONS_LIVE_REL` 恒命中 offender）。本 delta 使既有守卫转红且该失败不在冻结 281 名基线内——正是 124 I1 同型回归（`comm -13` 非空）。实现期 GATE-1 的 10 模块清单与 SC-007/FR-023 的 5 模块枚举均未包含该模块，故自托管收口报 `comm -13 = 0` 而漏检。
- **Proposed fix**: 按 124 REC_W1 先例，在 requirements/plan 的允许差异集与 EAS 中具名扩展 `tests/contract/test_channel_engineering.py`（为 `.specify/instructions.md` 的合法新增章节落具名 allowance/re-pin，仅放行 125 章节，保持既有断言性质不变），或改用不触该封闭面的落地路径；随后复跑 `targeted-set-v1` 定向集确认 `comm -13 = 0` 并把新读数回写 `verification.md` / 收口证据。

### F2 — FR-006 ③ 与 C-19 / owner 页 §2(c) 的「显式授权」创建出口互斥（P1）

- **Severity**: P1
- **Category**: Documentation
- **Location**: `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md:17`（C-19）；`shared/guidelines/gitignore-discipline.md:34-38`（§2(c)）；对照 `.specify/specs/125-gitignore-discipline/requirements.md:208`（FR-006）
- **Evidence** (verbatim quotes):

  ```
  未被覆盖时 MUST NOT 创建，仅允许以下三条具名创建路径且 MUST NOT 存在第四出口：① 改选已忽略的受制裁落点；② 先在正确 owner 处落忽略规则（框架自有路径经 `templates/gitignore-specify-template` 与 `.specify/.gitignore`，项目路径进项目 `.gitignore`，见 FR-007）；③ 依 FR-015 的封闭例外规则修订 owner 页增补例外。**可复算判据**：按三态判定（意图交付物 / 已忽略 scratch / 未忽略且未声明）对路径分类；未覆盖且非意图交付物的路径无「显式授权」类创建出口，场景见 US2 与 SC-003。
  ```

  ```
  归类为临时物时路径 MUST 在创建前已被适用 `.gitignore` 覆盖，未覆盖 MUST NOT 创建并改选已忽略的受制裁根、先在正确 owner 落忽略规则（框架自有 `.specify/` 运行期规则同趟落 `templates/gitignore-specify-template` 与已安装副本；项目路径进项目 `.gitignore`）或取得显式授权。
  ```

  ```
  - 临时/scratch/运行期产物 MUST 在创建前已被适用 `.gitignore` 覆盖；未覆盖时 MUST NOT 创建，并
    三选一：(a) 改选已忽略的受制裁根（见 `shared/guidelines/temp-directory-discipline.md`）；
    (b) 先在正确 owner 落忽略规则——框架自有 `.specify/` 运行期规则同趟落
    `templates/gitignore-specify-template` 与已安装副本，项目路径落项目 `.gitignore`；
    (c) 取得第 6 节第 (4) 项的显式授权。
  ```

- **Why it's a problem**: analyze a1-F005 已将 requirements 的「或取得显式授权」第三条创建出口判为 HIGH 并修复为「依 FR-015 修订 owner 页增补例外」，同时判据明言不存在「显式授权」类创建出口；但 plan-owned 契约 C-19 未同趟同步，implement 新写的 owner 页 §2(c) 又照抄该旧措辞，且 §6(4) 的授权记录实为 `git add -f` 暂存的覆写例外而非未覆盖路径的创建许可。读者按规则正文（唯一 owner 页）行动时获得与 FR-006/FR-003 互斥的创建出口，削弱本特性「规则源头杜绝」的核心承诺。
- **Proposed fix**: 修订 C-19（owner-page-rules.contract.md:17）与 owner 页 §2(c) 对齐 FR-006 ③（例如「(c) 依 FR-015 的封闭例外规则修订本 owner 页增补例外」），同步 owner 页镜像 `.specify/shared/guidelines/gitignore-discipline.md` 并复跑守卫结构断言。

### F3 — Fact Impact Sweep / GATE-1 对「闭环守卫」的盲区复现（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/125-gitignore-discipline/plan.md:250-253`（Fact Impact Sweep Scope）；`.specify/specs/125-gitignore-discipline/tasks.md:29`（GATE-1 固定 10 模块清单）；`tests/contract/test_channel_engineering.py:929-948`
- **Evidence** (verbatim quotes):

  ```
  **Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的
  token、计数与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
  ```

  ```
  - GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py tests/contract/test_constitution_double_landing.py tests/contract/test_fast_fail_discipline.py tests/contract/test_pinning_distribution.py tests/contract/test_script_interface_contract.py tests/contract/test_temp_directory_discipline.py tests/contract/test_directory_governance.py tests/contract/test_root_gitignore_anchoring.py tests/contract/test_specify_gitignore_template.py tests/integration/test_specify_gitignore_install.py` and the `comm -13` name-level diff against the implement-entry frozen baseline is empty (baseline path/flag/comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
  ```

- **Why it's a problem**: FIS 的 11 条扫描（F-1…F-11）只以新 token/计数/措辞为命中类，找不到「以历史基线 diff 整文件、封闭某些路径」的守卫（122 的 C-063 正是此类，且它由被编辑文件的内容变化触发而非 token 命中）；GATE-1 又用手挑的 10 模块清单替代 `targeted-set-v1` 的机械派生，于是同一盲区在 124（P1 A1 / REC_T1，仍 open）之后再次让合法编辑打红既有守卫并逃过 implement 自托管收口。属于跨 spec 反复支付的摩擦（124→125 复发）。
- **Proposed fix**: 在 `templates/plan-template.md` § Fact Impact Sweep 与 `skills/internal/create-plan/SKILL.md` 的 FIS 方法中增加「闭环守卫命中面」：扫描 `tests/` 中 `_baseline_commit` / `diff ... base..HEAD` / 封闭路径白名单等以历史基线比较被编辑文件的断言，并要求 GATE-1 的测试集由 `targeted-set-v1` 机械派生（改动文件命中的守卫模块全覆盖）而非手挑清单；命中即须在 EAS/允许差异集内落再钉或说明不触碰。

### F4 — SC-009 字面允许差异集未闭合：35 条框架路径在外，记 `partial`（P2）

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/125-gitignore-discipline/verification.md:115-123`（SC-009 行与五字段 ladder）
- **Evidence** (verbatim quotes):

  ```
  SC-009_status=partial
  SC-009_value=change set 130 = EAS declared 33 + EAS standard-spec-stage later-stage 9 + evidence sink 63 (C-23 path-family 62 + driver slot baseline-failed.txt 1) + framework stage-accounting 25 (declared accounting roots 23 + observer instance registration 2); violations 0; forbidden surfaces unchanged; structural invariants hold; literal change_set - (33 named U C-23 sink path-family) = 35 paths
  ```

  ```
  SC-009_unblock=owner revises requirements/plan/contract allowed-set definition to explicitly include or exclude framework stage-accounting / driver-instance / later-stage workflow artifacts (cf. 123 T027 / 124 SC-008 precedent) or a user ruling waives them; then recompute under the literal reading
  ```

- **Why it's a problem**: SC-009（supporting）的字面包含性断言「变更集 ⊆ 33 具名 EAS ∪ C-23 证据落点类」被 35 条路径证伪（9 后段流程制品 + 1 driver 槽位 `baseline-failed.txt` + 25 框架阶段记账/observer 注册）。实现诚实记录了 `partial` 与完整 ladder、未冒充 pass，但允许集定义漏掉三类既有机制产物，与 124 SC-008 `partial` 同型复发，需 owner 修订要求/plan/契约的允许集或在字面口径下取得豁免后才能闭合。
- **Proposed fix**: 在 requirements SC-009 与 plan/contract C-23 的允许集定义中显式纳入（或排除并说明）standard-spec-stage 后段制品、driver 槽位名单文件与框架阶段记账类（wrap-up/observer 记录），随后按字面口径复算 SC-009 并把状态行更新。

### F5 — FR-014 clarify 措辞滞后：仍写 `git check-ignore --stdin -z`，未随契约统一 `--no-index`（P2）

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/125-gitignore-discipline/requirements.md:222`（FR-014 clarify 裁决）与 `:364`（Clarifications Q3）
- **Evidence** (verbatim quotes):

  ```
  接口形态：两个动作——(1) `check-ignore`（写入前校验）：经 `git check-ignore --stdin -z`（尊重全部 ignore 层与否定模式；NUL 分隔安全传递含空格/非 ASCII 路径）输出封闭三值 `ignored` / `not-ignored` / `non-git`，分别退出 0 / 1 / 非 0 显式降级（不得伪造通过）
  ```

  ```
  动作 MUST 以单次 [[STR-001]]（`git -C <repo> check-ignore --no-index --stdin -z`，NUL 分隔；`--no-index` 使已跟踪/已暂存路径同样按 `.gitignore` 规则报告命中）查询全部路径并解析 NUL 输出集合，逐路径输出封闭三值 `ignored` / `not-ignored` / `non-git`
  ```

- **Why it's a problem**: analyze repair-r1 把 C-09 / C-11 / C-20(b) 的候选忽略查询统一为 `--no-index --stdin -z`（并以判据确认已暂存/已跟踪被忽略候选须判 `ignored`，C-20(b) fixture 依赖之），实现与契约一致（`scripts/python/gitignore-gate.py:252` 传 `--no-index`）；但 requirements 全文 0 次 `--no-index`，FR-014 的 clarify 裁决与 Clarifications 行仍写默认查询形态。对写入前校验（未跟踪新路径）行为等价，但可读性与「需求-实现-契约」逐字一致性上留下滞后措辞。
- **Proposed fix**: 在 requirements FR-014 clarify 裁决与 Clarifications Q3 中把查询原语改写为 `git check-ignore --no-index --stdin -z`（并注明与 C-09/C-11 同语义），不改行为与范围。

### F6 — review 派发写面枚举与组合双记录规则冲突（P2，124 F2 / REC_C1 复发）

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: 派发提示词 `.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/prompt-review.md`（external — 驱动运行时目录）；组合 owner `.specify/shared/workflow/acceptance-hardening.md` § Review Composition § Records and rotation
- **Evidence** (verbatim quotes):

  ```
  - owned_paths：评审产物 `review.md` + `test-evidence/` 内新增评审证据；只读其余全部；forbidden_paths：他线 worktree/状态脊/运行时产物、仓库既有脏文件
  ```

  ```
  - 评审纪律（只读）：不修改 requirements/plan/contracts/tasks/代码/宪法/instructions；唯一写面 = `review.md` + `test-evidence/` 内新增证据 + Wrap-up 记账三步；不建 worktree / 不切分支；不写 `journal.md`。
  ```

  ```
  A composed run writes two records: `review.md` (the four segments plus ARC) and `code-review.md` (the code segment).
  ```

- **Why it's a problem**: 代码段 triage=`run`（47 变更文件含 7 条代码路径），组合规则与 `templates/commands/review.md` § Output and placement 要求写 `code-review.md` 并以其 `blocking` 判迁移条件 (c)；派发提示词的写面枚举却只列 `review.md` + `test-evidence/`。执行者只能自行裁定：本评审选择写 `code-review.md`（否则代码段无回执、迁移条件 (c) 无载体）并在本报告披露，同时不写 feature detail 的 `## Latest Review`（亦不在写面）。与 124 F2 同型复发。
- **Proposed fix**: 在 `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块）把写面写成「`review.md` + `code-review.md`（`triage=run` 时）+ 阶段证据」，并明确 `## Latest Review` 入口由 review 还是 seal 阶段落账。

## 4. What Worked — Preserve (Brief)

- **红先真实性**：T005 在 `e722c5e77`（任何内容编辑前）捕获 26 failed，全部是 `artifact missing` 断言，无 import/regex/fixture 错误；`verification.md` 五键块（count 26 == names 26，证据文件非空）有效。
- **契约与实现逐条对齐**：`gitignore-gate.py` 的 `check-ignore`/`classify` 与 C-08…C-13 逐条对照均成立（`--no-index --stdin -z` 单查询、四值判序、授权四字段与 `user:`/`record:` 两形态、重复 path 全无效、non-git 显式降级不假绿、单行紧凑 JSON、零写盘、GIT_OPTIONAL_LOCKS=0）。
- **双落地同趟钉值**：live XXVI / template XXV `Gitignore Discipline (忽略纪律)` + 1.23.0 + Sync Impact Report；`TEMPLATE_COUNT 25 / LIVE_COUNT 26 / COMMAND_COUNT 18 / watchlist 12` 与 fast-fail `1.23.0 / TPL 43 / LIVE 44 / 26 / 25 / 12`、pinning-distribution 42/43→43/44、`test_c26` 14→18 全部精确落位。
- **OSOT 与既有 owner 边界**：owner 页 9 个 `##` 标题在 4 个投影面与 4 个既有 owner 页 0 命中；既有 owner 页仅 `artifact-commit-step.md` 加一行指针（纯加法，既有步骤短语保持）；镜像 6 对 byte-identical、`sync-mirrors --check` rc 0、fresh `specify init` 收到原则/章节/owner 页/`.specify/.gitignore`。
- **诚实 partial**：SC-009 未冒充 pass，五字段 ladder 完整且给出 unblock 条件；analyze 验证波 reject 3 条如实保留于附录（watchlist 实测 11）。
- **评审证据自足**：`review-selection.txt` 记录固定程序全部输入/输出与 sha256；`review-targeted.names.txt` 与 `review-new-failures.txt` 支持 `comm -13 = 1` 逐名复算；`review-arc.json` 为检查器原样输出。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **FIS 增加闭环守卫命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`）与 `skills/internal/create-plan/SKILL.md` 的 FIS 方法段。Change: 扫描 `tests/` 中以 `_baseline_commit` / `diff … base..HEAD` / 封闭路径白名单比较历史基线与被编辑文件的断言，命中即 affected，必须在 EAS 与允许差异集内落再钉 / 扩集或改写编辑形态。Source: F3 / F1. Expected impact: 合法编辑不再静默打红既有闭环守卫，特性线不在 review 阶段才发现回归（124 REC_T1 复发 closure）。

### 5.2 Command Prompt Improvements

- **review 派发写面去二义** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/sdd-loop-driver/references/stage-prompts.md`）。Change: 写面枚举 `review.md` + `code-review.md`（`triage=run`）+ 阶段证据，并指名 `## Latest Review` 入口的落账阶段。Source: F6. Expected impact: 每次评审不必再自行裁定写面冲突（124 F2 复发 closure）。

### 5.3 Automation / Script Improvements

- **未覆盖路径创建出口的唯一措辞** — Target: `contracts/owner-page-rules.contract.md` C-19（spec 本地）与 `shared/guidelines/gitignore-discipline.md` §2(c)；如需在守卫层防复发，可在 `tests/contract/test_gitignore_discipline.py` 的结构断言中检查 owner 页 §2 不含「取得…显式授权」类创建措辞。Source: F2. Expected impact: 规则正文与 FR-006 逐字一致，读者不再看到互斥的创建出口。

### 5.4 Workflow Improvements

- **收口测试集由 targeted-set-v1 机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`（自托管收口段）。Change: GATE-1 不得只列手挑模块清单；测试集必须由 `targeted-set-v1` 从改动路径机械派生（或明确说明覆盖所有改动文件的守卫模块），并把 `comm -13` 读数直接作为门判据。Source: F3 / F1. Expected impact: implement 阶段即发现 122 C-063 这类闭环守卫回归，减少 review 拒绝轮。
- **允许差异集纳入框架记账类** — Target: `.specify/specs/125-gitignore-discipline/requirements.md` SC-009 / plan `## Constraints` / `contracts/guard-and-wiring.contract.md` C-23（spec 本地；模式可回灌 `templates/plan-template.md`）。Change: 显式纳入或排除 standard-spec-stage 后段制品、driver 槽位名单文件与框架阶段记账类（wrap-up / observer 记录），使字面包含性断言可满足。Source: F4. Expected impact: 不再以 `partial` supporting 状态出线，scope 声明可复算闭合。

### 5.5 Documentation Improvements

- **FR-014 clarify 同步 `--no-index`** — Target: `.specify/specs/125-gitignore-discipline/requirements.md`（FR-014 clarify 裁决与 Clarifications Q3）。Change: 查询原语改写为 `git check-ignore --no-index --stdin -z` 并注明与 C-09/C-11 同语义。Source: F5. Expected impact: 需求/契约/实现三面逐字一致。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | 修复 122 C-063 闭环守卫回归（具名 allowance/re-pin 或改落地路径）并复跑定向集 | `tests/contract/test_channel_engineering.py`；spec 允许差异集 / EAS | F1 |
| P1 | 对齐 C-19 与 owner 页 §2(c) 到 FR-006 ③ | `contracts/owner-page-rules.contract.md`；`shared/guidelines/gitignore-discipline.md` | F2 |
| P1 | FIS 增加闭环守卫命中面；GATE-1 测试集由 targeted-set-v1 派生 | `templates/plan-template.md`；`templates/tasks-template.md`；`skills/internal/*` | F3 / F1 |
| P2 | SC-009 允许差异集纳入/排除框架记账类后字面复算 | spec requirements / plan / C-23 | F4 |
| P2 | FR-014 clarify 同步 `--no-index` 措辞 | `requirements.md` | F5 |
| P2 | review 派发写面枚举补 `code-review.md` 与 Latest Review 归属 | `stage-prompts.md`（review 派发块） | F6 |

## 7. Self-Containment Check

- [x] Every recommendation target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief (`prompt-review.md`) is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F6 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: F1 (P0) is an empirical deterministic reading re-run by this review itself (`comm -13 = 1` from the targeted-set-v1 run and a direct green-to-red re-run of the single guard test), not a model judgement; no independent-validation wave applies to empirical self-run readings (the P0 independent-validation pass is satisfied by the directly reproduced command output; F1 is not a process-diagnosis claim).

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引

| Path | Content |
|------|---------|
| `.specify/specs/125-gitignore-discipline/review.md` | 本报告 |
| `.specify/specs/125-gitignore-discipline/code-review.md` | 代码段记录（8 条意见；coverage receipt；blocking 1 → gate deny） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-selection.txt` | targeted-set-v1 选择输入/输出（changed 10 → selected 241；sha256 `559c21c0…`） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-targeted.txt` | 定向集完整运行输出（parallel 165 failed/5012 passed/3 skipped；serial 2 failed/15 passed；rc 1） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-targeted.names.txt` | 失败名清单 167 条 |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-new-failures.txt` | `comm -13` 基线外新失败 1 条（F1） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-smoke-run.txt` | smoke 命令复跑（26 passed，rc 0） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-arc.json` | ARC 检查器原样输出（accept / final 3/3 / claimed Implemented） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review.jsonl` | E3 `stage-status` 行（`status=ran`；stage_base=1ad36eefc；new_failures 1） |
