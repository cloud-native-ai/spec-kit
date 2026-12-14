# SDD 评审报告（四段 + ARC）— round 2（修复后复评）：125-gitignore-discipline（Gitignore Discipline（忽略纪律））

> **评审区间（REVIEW INTERVAL，round 2 — 声明式区间推进）**：`REVIEW_BASE=64960108e4fd9e35a1355c09f876ede94b752223`（short `64960108e`，不变）；`REVIEW_HEAD=64928b60d10e4e4b45bbdd042b9bedc6bd32b48d`（short `64928b60d`，修复轮头）。**声明式区间推进**：round 1 的 `REVIEW_HEAD=1ad36eefca613559b1e85676bff2dd3a24cad911`（short `1ad36eefc`）被修复提交 `64928b60d` 的超集 delta 取代——不是静默漂移。修复重检子区间 = `6625187c4e0629a21ba7522f6c69c8b17bc9fbf7..64928b60d10e4e4b45bbdd042b9bedc6bd32b48d`（review close-out 提交之后、修复提交本身；6 files，+151/-17）。区间内外的记录/评审提交 `8b374a1e5` / `af453eb53` / `9dc60e144` / `6625187c4` 按既有外推口径记录（实现 U4 记录、评审 round 1 产物、round 1 wrap-up 收尾记录——记录提交，非实现增量）。
>
> 本报告按 `/speckit.review` 固定顺序成文：过程段 → 制品段 → 实现段 → 代码段 → Acceptance Reality Check（ARC，非第五段）。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。代码段记录另落 `.specify/specs/125-gitignore-discipline/code-review.md`（round 2）；round 1 记录已归档于 `code-review-20261214T163751Z.md`。

## Round 1 superseded verdict（历史块，已取代）

| 字段 | 值 |
|---|---|
| Round 1 date | 2026-12-14 |
| Round 1 interval | `REVIEW_BASE=64960108e`；`REVIEW_HEAD=1ad36eefc` |
| Round 1 verdict | 过程 `pass`（P1×1 F3、P2×1 F6）/ 制品 `pass`（P1×1 F2、P2×2 F4 / F5；覆盖率 43/43）/ 实现 `blocked`（P0×1 F1）/ 代码段 `blocked`（blocking 1 / important 1 / suggestion 2 / praise 4；receipt 47 / 23 / 24 / 0；gate `deny`）/ ARC `accept`（final 3/3，claimed `Implemented` → `agree`）；迁移 `Implemented → Ready for Review` **refused**（named refusal literal `blocking-unresolved`） |
| Round 1 findings | **P0 1 · P1 2 · P2 3**（F1…F6：F1 122 守卫回归；F2 C-19/owner §2(c) 措辞互斥；F3 FIS/GATE-1 闭环守卫盲区；F4 SC-009 partial；F5 FR-014 `--no-index` 措辞滞后；F6 review 派发写面枚举冲突） |
| Superseded by | 修复提交 `64928b60d`（review 回环 1：F1 具名 dated allowance；F2 C-19 + owner 页 §2(c) + 镜像；F3 GATE-1 补 `tests/contract/test_channel_engineering.py`）与本次 round-2 复评 |
| 被取代声明 | round 1 的 verdict、区间头与发现状态由本 round-2 报告取代；其代码段意见全文保留在归档 `code-review-20261214T163751Z.md`。本文件为当前有效评审记录。 |

## 裁决摘要（Overall verdict，round 2）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（增量；无新增发现；F3 在本线已关闭） |
| 制品段 | `pass`（增量；F2 已关闭；F4 / F5 维持开放 P2；覆盖率 43 / 43，missing: none） |
| 实现段 | `pass`（F1 已独立复验关闭；范围 pass / 回归 pass：241 文件定向集 `comm -13 = 0`，FIXED 1 / NEW 0） |
| 代码段 | `pass`（round-2 record：blocking 0 / important 0 / suggestion 2（carried，非阻断）/ praise 2；receipt changed 71 / judged 25 / skipped 46 / gap 0；gate `allow`） |
| ARC | checker `verdict=accept`；`final_path` pass 3 / total 3；claimed `Implemented` → comparison **`agree`**（迁移后复核仍 `accept` / `agree`，claimed `Ready for Review`） |
| 迁移判定 | **`Implemented → Ready for Review` executed**（四条件全真；两载体同提交更新；上一等级验证留痕见 §2.5） |
| 发现计数（round 2） | **新增 0**；round 1 关闭 3（F1 / F2 / F3），维持开放 3（F4 / F5 / F6，均 P2） |

**结论**：修复轮关闭了 round 1 的 P0（122 闭环守卫回归）与两条 P1（规则措辞互斥、GATE-1 守卫清单盲区）。独立复验确认：目标守卫 `test_instructions_pointer_section_untouched` 转绿，两模块复跑 `6 failed / 35 passed` 且全部失败名 ∈ 冻结 281 名基线（`comm -13 = 0`）；241 文件定向集洁净复跑 `166 failed / 5028 passed / 3 skipped`，`comm -13 baseline-failed.txt = 0`，round 1 的 1 个新失败名消失（FIXED 1 / NEW 0）。代码段 round 2 无 blocking / important（gate `allow`）；ARC `accept`（final 3/3）；四条件合取成立 → 执行 `Implemented → Ready for Review`。P2（F4–F6）维持开放并逐条表态，不在本轮实现。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 125 / `125-gitignore-discipline` |
| Requirement Name | Gitignore Discipline（忽略纪律） |
| Related Feature | Feature 125 Gitignore Discipline（忽略纪律） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（`git branch -r --contains 64928b60d` 为空；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 64928b60d:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `125-gitignore-discipline` |
| Commit SHA | `64928b60d10e4e4b45bbdd042b9bedc6bd32b48d`（short `64928b60d` = REVIEW_HEAD，修复轮头）；评审运行时 HEAD = `64928b60d`（worktree 起点 clean；本评审产物未提交） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/125-gitignore-discipline` |
| Review Date | 2026-12-15 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC，round 2 增量复评） |
| Environment | Linux x64 5.10.134；CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `64928b60d`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | `.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/prompt-review-round2.md`（external — 驱动运行时目录，不在 worktree 内；本报告以会话内派发文本为准） |
| Run id | `r20261214T125243Z-125a`（沿状态脊） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 367 | `.specify/specs/125-gitignore-discipline/requirements.md` | 23 FR / 10 SC / 14 A / 10 RS / 6 EP；Clarifications 11 行 Q；**Input 182 chars 逐字** |
| plan.md | 475 | `.specify/specs/125-gitignore-discipline/plan.md` | Constitution Check 25 行；T-001…T-003；EAS 33 成员；FIS affected 4 files / 6 entries；EP 全 verified |
| research.md | 216 | `.specify/specs/125-gitignore-discipline/research.md` | Q1–Q8 + M-01…M-11 + C-D1…C-D6 |
| data-model.md | 164 | `.specify/specs/125-gitignore-discipline/data-model.md` | E-1…E-11 / I-01…I-10 / V-01…V-12 |
| quickstart.md | 74 | `.specify/specs/125-gitignore-discipline/quickstart.md` | S-1…S-4（S-2/S-4 按例声明前提） |
| contracts/ ×5 | 125（27/27/25/18/28） | `.specify/specs/125-gitignore-discipline/contracts/` | 5 份 24 条款 C-01…C-24；C-19 已对齐 FR-006 三具名创建路径（round 2 修复） |
| feature-ref.md | 102 | `.specify/specs/125-gitignore-discipline/feature-ref.md` | 交付根 6 行 + 镜像映射 7 行 + FR→条款 23 行 + SC→证据 10 行 + 跨特性边界 5 行 |
| tasks.md | 322 | `.specify/specs/125-gitignore-discipline/tasks.md` | 30 任务行全 `[X]`（0 `[ ]` / 0 `[>]` / 0 `[~]`）；9 相位；Tests Mode ON；绿点 24/24；GATE-1 含 `tests/contract/test_channel_engineering.py`（round 2 修复） |
| verification.md | 390 | `.specify/specs/125-gitignore-discipline/verification.md` | 红跑五键块；Review dimensions；smoke 三键；SC-001…SC-010 行（SC-009 partial，supporting）；GATE-1…5 读数；HARD_GATE 两行 |
| review.md | 本文件 | `.specify/specs/125-gitignore-discipline/review.md` | round-2 报告（四段 + ARC + 迁移判定 + Round 1 superseded verdict 历史块） |
| code-review.md | 325 | `.specify/specs/125-gitignore-discipline/code-review.md` | round-2 代码段记录：blocking 0 / important 0 / suggestion 2 / praise 2；receipt changed 71 / judged 25 / skipped 46 / gap 0；verdict `pass` |
| code-review-20261214T163751Z.md | 259 | `.specify/specs/125-gitignore-discipline/code-review-20261214T163751Z.md` | round-1 代码段记录归档（blocking 1 / important 1 / suggestion 2 / praise 4；receipt 47/23/24/0） |
| review-repair-r1.md | 108 | `.specify/specs/125-gitignore-discipline/test-evidence/review-repair-r1.md` | 修复轮证据（F1 / F2 / F3 修复与读数；F4–F6 deferred） |
| checklists/ ×2 | 40 / 98 | `.specify/specs/125-gitignore-discipline/checklists/` | requirements.md（40 条）+ requirements-quality-2026-12-14.md（40 CHK / 11 类高风险面） |
| checkpoints/ 01–07 | 37/36/35/35/36/36/36 | `.specify/specs/125-gitignore-discipline/checkpoints/` | 7 份阶段 checkpoint（schema 齐备，direction audit `on-track`） |
| test-evidence/ | — | `.specify/specs/125-gitignore-discipline/test-evidence/` | 阶段证据 + round 1 `review-*` 证据（7 件）+ round 2 `review2-*` 证据（含首跑 invalidated 记录）+ `review.jsonl`（round 2 E3 行）+ `review-r1.jsonl`（round 1 原行） |
| notes/ ×3 | 99/82/52 | `.specify/specs/125-gitignore-discipline/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| Owner page | 155 | `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`） | 规则正文唯一 owner 页（9 个 `##` 节，封闭五项例外表，授权记录四字段）；§2(c) 已对齐 FR-006（round 2 修复） |
| Gate script | 514 | `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`） | 只读确定性门控：`check-ignore` / `classify`，退出 0/1/2 |
| Guard module | 1153 | `tests/contract/test_gitignore_discipline.py` | 26 个测试函数：FR-013(a)–(e) + 例外/边界 + 接口面 + 结构断言 |
| Guard allowance | — | `tests/contract/test_channel_engineering.py`（929–972 行，round 2 修复） | 122 C-063 守卫的 2026-12-15 具名 dated allowance（仅放行 `## Gitignore Discipline (忽略纪律)` 节；除节外仍与 122 基线逐字节一致） |
| Framework diffs | — | `templates/constitution-template.md`（+28）· `.specify/constitution.md`（52 行 diff）· `templates/instructions-template.md`（+9）· `.specify/instructions.md`（+9）· `shared/workflow/artifact-commit-step.md`（+2）· `skills/internal/manage-constitution/SKILL.md`（+10）+ 6 个 `.specify/` 镜像 | 双落地、指针接线、MUST-include 第 18 条、镜像 byte-identical |
| Pinned tests ×4 | — | `tests/contract/test_constitution_double_landing.py` / `test_fast_fail_discipline.py` / `test_pinning_distribution.py` / `test_script_interface_contract.py` | 同趟重钉（25/26/18/watchlist 12；1.23.0、43/44、26/25、12；42/43→43/44 + mutation；14→18） |
| Lifecycle carriers | — | `.specify/features/125-gitignore-discipline.md`、`.specify/features.md`（125 行） | 两载体 `Implemented → Ready for Review`（本次 round 2 迁移执行；表头与数据行同趟） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements（U2→U4 pass） | 提交 `9d22d75d3` / `7821bb644` / `a9bee0384`；checkpoint 01；`requirements.md` 23 FR / 10 SC；`verbatim-check.txt` 182 chars 逐字；validator 0/0 | 手工建 spec（简报固定身份，避免脚本推导 126）——已在 checkpoint 01 具名 |
| 2 | clarify（U4 pass） | 提交 `bebf48221` / `4e3fa2c04`；checkpoint 02；Clarifications 5→11 追加（FR-002/005/008/010/011/013/014/015 回写）；A-10 复扫保留绑定 125 | 无 |
| 3 | plan（U4 pass） | 提交 `9f1e77d8a` / `3642c579c`；checkpoint 03；plan/research/data-model/quickstart/5 contracts(24 条款)/feature-ref；`plan_constraint=active`（activated 13:32:03Z） | plan 对 requirements FR-005 做一处记号级澄清（已披露，非语义） |
| 4 | tasks（U4 pass） | 提交 `5adf8fd4a` / `aed0c256c`；checkpoint 04；30 行 / 9 相位 / 绿点 24/24；`coverage-baseline.txt` 787 行 / 785 名 | 无 |
| 5 | checklist（U4 pass） | 提交 `65bff3c91` / `7e3d5bfac`；checkpoint 05；`requirements-quality-2026-12-14.md` 40 CHK | 无 |
| 6 | analyze R1–R3 + repair-r1/r2 + integrate | a1/a2/a3 波 + 验证器；确认 C/H 10 条全闭合；`test-evidence/analyze/merged-report.md` 457 行；checkpoint 06 `64960108e` | 驱动侧补跑 analyze Wrap-up 记账（已知事实 ③） |
| 7 | implement pkg1–pkg3 + 集成器 + U4 | 提交 `e722c5e77` … `6e25183f8`；`1ad36eefc` 收尾；E2 baseline 11053 passed / 281 failed（`baseline-failed.txt` 281 名）；30/30 `[X]`；两载体 `Implemented`；GATE-1 10 模块 300 passed / 9 failed（全在基线内） | 两载体 `Implemented` 先于 closure 读数翻转（同 124 先例，具名偏差）；**GATE-1 清单当时不含 `test_channel_engineering.py`（后果见 F1 / F3）** |
| 8 | implement U4 records（range 外） | 提交 `8b374a1e5`（`HARD_GATE_END_SHA` 重写 + `u4-rerun.json` accept）/ `af453eb53`（`u4-guard-run.txt`：14 passed / 2 failed 均 baseline；test-budget audit；checkpoint 07） | driver 补跑 implement Wrap-up（已知事实 ③） |
| 9 | review round 1 | 提交 `9dc60e144`（评审产物）+ `6625187c4`（wrap-up records + receipt）；`review.md` 394 行；`code-review.md` 259 行（blocking 1 → gate deny）；定向 241 文件 `comm -13 = 1`（F1）；ARC accept / agree；迁移 refused（`blocking-unresolved`）；P0 1 / P1 2 / P2 3 | 派发写面只列 `review.md` + `test-evidence/`，与组合双记录规则冲突（F6；当轮按组合规则写 `code-review.md` 并披露） |
| 10 | **review-repair-r1（回环 1）** | 提交 `64928b60d`（6 files，+151/-17）：`tests/contract/test_channel_engineering.py` 具名 dated allowance（2026-12-15 / Feature 125）；`contracts/owner-page-rules.contract.md` C-19；`shared/guidelines/gitignore-discipline.md` §2(c) + `.specify/` 镜像；`tasks.md` GATE-1 补 `tests/contract/test_channel_engineering.py`；`test-evidence/review-repair-r1.md` | 写面不含 requirements / verification / 两载体 / 实现代码；F4–F6 与 2 条 code-review suggestions deferred（具名于修复报告） |
| 11 | **review round 2（本次）**：四段增量复评 + ARC + 独立复验 | `review2-*` 证据；`review.jsonl`（E3 round 2）；`code-review.md` round 2（round 1 归档 `code-review-20261214T163751Z.md`）；两载体迁移 `Ready for Review` | 首趟 241 定向集复跑与评审自身写盘并发，触发 `test_non_disposable_contract.py::test_t089_a_full_run_is_byte_identical_on_git_status` 的工作树快照抖动（保留为 `review2-targeted-first-invalidated.txt`）；随后洁净重跑为正式读数（§2.3）。本 round 派发写面已列入 `code-review*.md`（F6 的运行侧缓解；源 `stage-prompts.md` 未改） |

**过程段结论（round 2）：pass（增量，不阻断）。** 修复提交 `64928b60d` 严格落在修复轮写面内（guard allowance + C-19/owner 页措辞 + 镜像 + GATE-1 行 + 修复证据；无需求/计划语义改动，无代码/测试削弱）；本 round 重新独立复验 F1/F2/F3 全部关闭。round-1 发现状态维持，**无新增发现**；F6 的源（`stage-prompts.md`）仍未改，维持开放 P2。

## 2. Findings Summary

| Severity | Round-2 new | Carried open (round 1) | Closed in round 2 | Definition |
|----------|------:|------:|------:|------------|
| P0 | 0 | 0 | 1（F1） | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 0 | 0 | 2（F2 / F3） | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 0 | 3（F4 / F5 / F6） | 0 | Quality-of-life. Compounding gains across many specs. |

| Category | Round-2 new | Carried open |
|----------|------:|------:|
| Template | 0 | 0 |
| Command Prompt | 0 | 1（F6） |
| Automation / Scripts | 0 | 0 |
| Workflow | 0 | 0 |
| Documentation | 0 | 2（F4 / F5） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `64960108e4fd9e35a1355c09f876ede94b752223` | `git-delta-review.sh base --spec .specify/specs/125-gitignore-discipline --since 64960108e --head 64928b60d`（explicit） |
| Head commit | `64928b60d10e4e4b45bbdd042b9bedc6bd32b48d` | `REVIEW_HEAD`（round 2 声明式推进） |
| Base source | `explicit` | `base` / `triage` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `71` / `25` / `46` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（changed 71 vs round 1 的 47：新增 round-1 评审/收尾记录与修复产物） |
| Segment verdict | `pass` | `receipt` 输出（blocking_entries=0）；`report --summary --file code-review.md` 退出 0 |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 2 / praise 2；`gate=allow`（退出 0） |
| Reason, when one applies | none | — |
| Uncommitted scope | 记录内披露原文：`> **未提交范围（未评审）**: 16 个未提交路径未计入本次评审对象（.specify/specs/125-gitignore-discipline/test-evidence/review2-arc.json, …review2-validators.txt）；本回执不对该范围给出任何结论。`（16 件 = 本 round 评审的 `review2-*` 证据；记录与归档自身按流程排除；提交后这些路径成为评审证据） | `code-review.md:123` 披露句 |
| Record | `.specify/specs/125-gitignore-discipline/code-review.md` | 非交互五步路径（base → start → note ×4 → receipt → report；capture 按框架帽 `skipped hat=framework`） |
| Archive | `.specify/specs/125-gitignore-discipline/code-review-20261214T163751Z.md` | `start` 输出（round 1 record 轮转归档） |

代码段 round-2 意见正文在 `code-review.md`：**praise 2**（round-1 blocking F1 的具名 allowance 关闭质量；round-1 important F2 的措辞对齐 + 镜像一致）；**suggestion 2**（round 1 遗留、非阻断：`tests/contract/test_gitignore_discipline.py:1129` OSOT 计点恒真；`scripts/python/gitignore-gate.py:385` 非对象 JSON Lines 边界）；**blocking 0 / important 0**。skip 46 件 = 40 generated（`test-evidence/*` 31 件 + `exec-quant/records/*` 2 + `feedback/*` 2 + `session/*` 2 + `retention/closeout/*` 1 + `baseline-failed.txt` 1 + `coverage-baseline.txt` 1）+ 6 non-code-file（`notes/*` 3 + `checkpoints/*` 1 + `review.md` 1 + `code-review.md` 1）；跳过不计覆盖信用；gap 0。round 1 的 blocking 1 与 important 1 由修复提交关闭，round 2 记录不再含 blocking（迁移条件 (c) 满足）；round 1 归档记录不计入当前门禁输入。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 43 成员 = plan EAS 33 具名成员（12 件规格制品 + 21 件共享交付/镜像/守卫/注册表）+ standard-spec-stage 后段成员 10（`tasks.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-14.md`、`checkpoints/01…07-implement.md`） | plan `### Expected Artifact Set`（standard，33 成员）+ 本切片阶段规则 |
| Coverage line | `43 / 43` — missing: none | 逐成员存在性（本 round 实读复算：EAS 33/33、后段 10/10 全部在位）；另核验 FR 23/23、条款 24/24、绿点 24/24 |
| Missing members | none | — |
| Segment verdict | `pass`（增量；无新增发现；F2 已关闭，F4 / F5 维持开放 P2） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| — | — | — | — | round 2 无新增发现；round 1 的 P1 F2 已关闭（C-19 / owner 页 §2(c) 对齐 FR-006；§3 表），P2 F4 / F5 维持开放（§3 P2 表态） |

**五维读数（round 2 增量）**：**完备性** 43/43（本 round 实读复算）；**内部一致性**——C-19（`contracts/owner-page-rules.contract.md:17`）与 owner 页 §2(c)（`shared/guidelines/gitignore-discipline.md:34-39`）已与 `requirements.md:208` FR-006 的三具名创建路径逐项对齐（无「显式授权」类创建出口残留；`git add -f` 明示为暂存覆盖授权），owner 页源/镜像逐字节一致（`cmp` rc 0）；FR→条款 23/23、条款→任务 24/24、SC→证据 10/10、两载体状态一致（迁移前均 `Implemented`、迁移后均 `Ready for Review`）。遗留 F4（SC-009 字面 `partial`）与 F5（FR-014 clarify 措辞）维持开放、不新增。**可追溯性**——23 FR 全部至少一条任务行引用；30 任务行全 `[X]`；10 SC 均有状态行与证据指针；`SC-001/002/003`（final）pass。**依赖与前提**——EP-001…EP-006 全部 `verified`；Inherited Blockers 3 行维持。**验收诚实**——红跑五键块有效；smoke 三键有效且本 round 复跑 26 passed；SC-009 `partial` 带完整五字段 ladder（supporting 路径，不阻断迁移）；无 P0 级验收不诚实。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `64960108e4fd9e35a1355c09f876ede94b752223` | 同 §2.1（`git-delta-review.sh base`，explicit） |
| Head commit | `64928b60d10e4e4b45bbdd042b9bedc6bd32b48d` | `REVIEW_HEAD`（round 2） |
| Base source | `explicit` | 派发声明与 `base` 输出一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py` | `verification.md:69`（T029 记录）逐字；本评审复跑同命令 |
| Smoke exit code | `0`（复跑 26 passed in 6.61s） | `test-evidence/review2-smoke-run.txt`；原记录 `smoke-2026-12-14.txt`（26 passed）一致 |
| Smoke evidence path | `.specify/specs/125-gitignore-discipline/test-evidence/review2-smoke-run.txt`（存在且非空；原 `smoke-2026-12-14.txt` 亦存在非空） | 本评审复跑捕获 + `verification.md:71` |
| Scope and regression verdict | **范围：pass**——修复子区间 6 文件全部落在 guard allowance / C-19 措辞 / owner 页 + 镜像 / tasks GATE-1 一行 / 修复证据；无越界代码、无需求或计划语义改动。**回归：pass**——① 两模块独立复跑（唯一入口）：`6 failed, 35 passed`（rc 1），目标守卫 `test_instructions_pointer_section_untouched` **转绿**，其余 6 个失败名逐个 ∈ 冻结 281 名基线（`comm -13 = 0`）；② 241 文件定向集洁净复跑：parallel `164 failed / 5013 passed / 3 skipped` + serial `2 failed / 15 passed` = **166 failed / 5028 passed / 3 skipped**（rc 1），`comm -13 baseline-failed.txt = 0`，相对 round 1 仅少 1 个新名（`test_instructions_pointer_section_untouched` 消失；**FIXED 1 / NEW 0**）。 | `test-evidence/review2-f1-run.txt`、`review2-f1-names.txt`、`review2-f1-new-failures.txt`（空）、`review2-targeted.txt`、`review2-targeted.names.txt`（166 名）、`review2-new-failures.txt`（空）、`review2-selection.txt`、`review.jsonl`（round-2 E3 行）+ `review-r1.jsonl`（round-1 原行） |
| Segment verdict | `pass`（round 1 的 `blocked` / F1 已独立复验关闭） | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | round 2 无新增发现；round 1 的 P0 F1 已独立复验关闭（§3 表） |

**三判读（round 2）**：正确性——目标守卫转绿且断言强度经变异演练确认（removing none / live section edit / template section drift / duplicate section → 仍判红；`review2-guard-strength.txt`）；F2 规则措辞三面一致、镜像 byte-identical；F3 GATE-1 模块已补齐。范围——修复子区间仅在声明写面内，`git diff --stat 6625187c4..64928b60d` = 6 files，+151/-17。回归——两模块 `comm -13 = 0`；241 定向集 `comm -13 = 0`（FIXED 1 / NEW 0）。**读数披露**：首趟 241 定向集复跑在评审自身并发写盘期间执行，`tests/contract/test_non_disposable_contract.py::test_t089_a_full_run_is_byte_identical_on_git_status` 因 `git status --porcelain` 前后快照被本评审的 `review2-*` / `code-review.md` 写入移动而失败（失败 diff 逐条列出这些路径）；该首跑记录保留为 `review2-targeted-first-invalidated.{txt,names.txt}` 与 `review2-new-failures-first-invalidated.txt`，**不作正式读数**；在不再写工作树的条件下洁净重跑得到上述正式读数（`test_t089` 通过）。这是评审并发事务副作用，非实现回归。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（ARC 运行于迁移翻转之前；两载体一致：`.specify/features.md` 125 行与 `.specify/features/125-gitignore-discipline.md` `**Status**: Implemented`） | `closure-acceptance-check.py` 读数 `claimed_status` |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/125-gitignore-discipline --repo . --json-out .specify/specs/125-gitignore-discipline/test-evidence/review2-arc.json`（本次复跑 rc 0），逐字抄录，未重算 |
| Comparison verdict | `agree` | checker `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 30 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true。迁移翻转后复核（`review2-arc-post-migration.json`）：checker 仍 `verdict=accept`、`final_path` 同值、claimed 读取为 `Ready for Review` → comparison `agree`。ARC 的 `accept` 只覆盖 `final`-path 三行（SC-001/002/003），不替代实现段的回归结论（no-substitution）；round 2 的迁移依据四条件合取（§2.5），不是 ARC 单独裁决。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次，round 2）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 30 `[X]` / 0 `[~]` / 0 `[>]` / 0 `[ ]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + round-2 `code-review.md` + 归档 `code-review-20261214T163751Z.md` + `test-evidence/review2-*` + `review.jsonl`（round-2 E3 行）+ `review-r1.jsonl` | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | `report --summary --file code-review.md`：`blocking_entries=0`、`gate=allow`（退出 0）；当前记录即 round-2 版本；归档记录不计入 | ✅ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 3 / blocked 0 / deferred 0 / fail 0（`review2-arc.json`）；无需 waive | ✅ |

**判定：`Implemented → Ready for Review` executed**（四条件全真；在本次评审提交内同趟更新两载体）：`.specify/features.md` 125 行 Status → `Ready for Review`（表头 `**Last Updated**` 与数据行同趟）；`.specify/features/125-gitignore-discipline.md` `**Status**` → `Ready for Review` + `## Status Tracking` 追加 review round-2 行（+ Last Updated 与 `## Latest Review` 记录）。无 refusal literal（不适用）。用户豁免：未推断、不需要。

**上一等级验证留痕（Planned → Implemented 四条件，round 2 复核仍全真）**：① `tasks.md` 0 open rows（30 closed）；② `verification.md` 10 条 `SC-NNN_status=` 行（9 pass + 1 supporting `partial`）；③ `final`-path 判据 SC-001 / SC-002 / SC-003 全 `pass`；④ smoke 记录 `exit_code=0` 且证据非空（本 round 复跑 26 passed）。ARC `verdict=accept`、`final_path` pass 3 / total 3（迁移前 `claimed Implemented` → `agree`；迁移后 `claimed Ready for Review` → `agree`）。

## 3. Findings（Round 1 状态 + Round 2 增量）

> round-2 增量复评以上轮为基线，只重判受影响面与回归轴；**round 1 发现维持，无新增**（F1 / F2 / F3 经独立复验关闭；F4 / F5 / F6 维持开放，均 P2）。代码段意见另见 `code-review.md`（round 2）与归档 `code-review-20261214T163751Z.md`（round 1）。

| ID | Severity | Round-1 摘要 | Round-2 状态 | 复核证据 |
|----|----------|--------------|--------------|----------|
| F1 | P0 | 122 C-063 契约守卫被本 delta 打红（1 个基线外新失败名 `test_channel_engineering.py::test_instructions_pointer_section_untouched`） | **Closed（独立复验）** | 两模块实跑 6 failed / 35 passed，目标守卫转绿，`comm -13 = 0`；241 定向集洁净复跑 166 failed 全 ∈ 基线，`comm -13 = 0`，FIXED 1 / NEW 0；变异演练 6/6 仍判红；allowance 具名 dated（2026-12-15 / Feature 125）、仅放行 `## Gitignore Discipline (忽略纪律)` 节 |
| F2 | P1 | FR-006 ③ 与 C-19 / owner 页 §2(c) 的「显式授权」创建出口互斥 | **Closed** | C-19（契约 17 行）与 owner 页 §2(c)（34–39 行）已对齐 FR-006 三具名路径 + MUST NOT 第四出口；`git add -f` 仅暂存覆盖授权；「显式授权」创建措辞两处归零；镜像 `cmp` rc 0、`sync-mirrors --check` rc 0 |
| F3 | P1 | FIS / GATE-1 对闭环守卫的盲区复现（GATE-1 10 模块清单未含 122 守卫） | **Closed（本线）** | `tasks.md` GATE-1 已含 `tests/contract/test_channel_engineering.py` 并附具名注记；`validate-tasks.py` PASS 0/0；30 任务行 / 0 open / 24 绿点不变。framework 级 FIS 模板改进建议维持开放（§5，处理者：框架维护者） |
| F4 | P2 | SC-009 字面允许差异集未闭合（35 路径在外），`verification.md` 记 `partial`（五字段 ladder 完整） | **开放（deferred）** | 见下 P2 表态 |
| F5 | P2 | FR-014 clarify 措辞滞后（仍写 `git check-ignore --stdin -z`，未同步 `--no-index`） | **开放（deferred）** | 见下 P2 表态 |
| F6 | P2 | review 派发写面枚举与组合双记录规则冲突（124 F2 复发） | **开放（deferred）** | 见下 P2 表态 |

### F1 — 122 契约守卫被本 delta 打红：1 个基线外新失败名（P0）— Round 2: Closed

- **Severity**: P0（round 1）→ Closed（round 2）
- **Category**: Workflow
- **Location**: `.specify/instructions.md:120`（新增 `## Gitignore Discipline (忽略纪律)`）；守卫 `tests/contract/test_channel_engineering.py:929-972`（修复后）；任务口径 `.specify/specs/125-gitignore-discipline/tasks.md:29`（GATE-1）
- **Round-1 evidence** (verbatim, retained):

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
- **Round-2 verification evidence** (independent re-run by this review):
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --names-out .specify/specs/125-gitignore-discipline/test-evidence/review2-f1-names.txt tests/contract/test_channel_engineering.py tests/contract/test_gitignore_discipline.py` → `6 failed, 35 passed in 46.21s`（rc 1）；失败名 6 条全部 ∈ 冻结 281 名基线（`comm -13 = 0`）；`test_instructions_pointer_section_untouched` 不在失败名单（转绿）。
  - 241 文件定向集洁净复跑（`--names-out review2-targeted.names.txt`）：parallel `164 failed / 5013 passed / 3 skipped` + serial `2 failed / 15 passed` = `166 failed / 5028 passed / 3 skipped`（rc 1）；`comm -13 baseline-failed.txt = 0`；与 round 1 名单差仅 `test_channel_engineering.py::test_instructions_pointer_section_untouched` 消失（FIXED 1 / NEW 0）。
  - 修复 diff 实质抽查（`git diff 6625187c4..64928b60d -- tests/contract/test_channel_engineering.py` 仅该函数 1 处 hunk）：`allowed` 扩为 `{INSTRUCTIONS_TEMPLATE_REL, INSTRUCTIONS_LIVE_REL}`；注释与断言具名 dated 2026-12-15 / Feature 125 与章节 `## Gitignore Discipline (忽略纪律)`；live 仅放行该节——节计数恰为 1、剥离该节后与 122 基线 `1b1174e5f:.specify/instructions.md` 逐字节相等、模板同名节与 live 同文；预算模块断言（`test_instructions_budget_superagent_section.py`）原样执行。变异演练（`review2-guard-strength.txt`）：节外 live 改动、节重复（文件中段/末尾）、live 节文本漂移、模板节文本漂移、节被删除 → **全部仍判红（6/6）**。既有断言强度未被削弱。
- **Why it was a problem**: FR-005 / SC-001 要求 live `.specify/instructions.md` 携带新章节，但既有 122 契约守卫（C-063）以 122 起点 `1b1174e5f` 为基线比较两份 instructions，只放行模板并显式封闭 live。本 delta 使既有守卫转红且该失败不在冻结 281 名基线内，而 GATE-1 的 10 模块清单与 SC-007/FR-023 的 5 模块枚举均未包含该模块，故自托管收口漏检。
- **Round-2 outcome**: Closed——具名 dated allowance 仅放行 125 新章节且保持其余断言强度；定向集与两模块复跑读数干净（`comm -13 = 0`）。

### F2 — FR-006 ③ 与 C-19 / owner 页 §2(c) 的「显式授权」创建出口互斥（P1）— Round 2: Closed

- **Severity**: P1（round 1）→ Closed（round 2）
- **Category**: Documentation
- **Location**: `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md:17`（C-19）；`shared/guidelines/gitignore-discipline.md:34-39`（§2(c)）；对照 `.specify/specs/125-gitignore-discipline/requirements.md:208`（FR-006）
- **Round-1 evidence** (verbatim, retained):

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
- **Round-2 verification evidence** (verbatim current text):
  - C-19（`contracts/owner-page-rules.contract.md:17`）：

    ```
    归类为临时物时路径 MUST 在创建前已被适用 `.gitignore` 覆盖，未覆盖 MUST NOT 创建，仅允许以下三条具名创建路径且 MUST NOT 存在第四出口：① 改选已忽略的受制裁根；② 先在正确 owner 落忽略规则（框架自有 `.specify/` 运行期规则同趟落 `templates/gitignore-specify-template` 与已安装副本；项目路径进项目 `.gitignore`，见 FR-007）；③ 依 FR-015 的封闭例外规则修订 owner 页增补例外；`git add -f` 仅属暂存覆盖授权（C-15 第 (4) 项），不是创建授权。
    ```

  - owner 页 §2(c)（`shared/guidelines/gitignore-discipline.md:34-39`）：

    ```
    临时/scratch/运行期产物 MUST 在创建前已被适用 `.gitignore` 覆盖；未覆盖时 MUST NOT 创建，仅
    允许以下三条具名创建路径且 MUST NOT 存在第四出口：(a) 改选已忽略的受制裁根（见
    `shared/guidelines/temp-directory-discipline.md`）；(b) 先在正确 owner 落忽略规则——框架自有
    `.specify/` 运行期规则同趟落 `templates/gitignore-specify-template` 与已安装副本，项目路径落
    项目 `.gitignore`；(c) 依第 6 节的封闭例外规则修订本 owner 页增补例外。`git add -f` 授权
    （第 6 节第 (4) 项）仅属暂存覆盖授权，不是创建授权。
    ```

  - 两文件与 `requirements.md:208` FR-006 的封闭三具名创建路径 + 「MUST NOT 存在第四出口」逐项一致；「显式授权」创建措辞在两处 0 命中；镜像 `.specify/shared/guidelines/gitignore-discipline.md` 与源逐字节一致（`cmp` rc 0；`sync-mirrors.py --check` rc 0）；smoke 复跑 `tests/contract/test_gitignore_discipline.py` 26 passed（含 owner 页镜像逐字节与结构断言）。
- **Why it was a problem**: requirements 已把第三条创建出口改为「依 FR-015 修订 owner 页增补例外」且判据明言不存在「显式授权」类创建出口，但 C-19 未同步，owner 页 §2(c) 又照抄旧措辞；§6(4) 实为 `git add -f` 暂存豁免而非创建许可。
- **Round-2 outcome**: Closed——三面（FR-006 / C-19 / owner 页 §2(c)）逐字对齐；镜像 byte-identical。

### F3 — Fact Impact Sweep / GATE-1 对「闭环守卫」的盲区复现（P1）— Round 2: Closed（本线）

- **Severity**: P1（round 1）→ Closed（本线，round 2）
- **Category**: Workflow
- **Location**: `.specify/specs/125-gitignore-discipline/plan.md:250-253`（Fact Impact Sweep Scope）；`.specify/specs/125-gitignore-discipline/tasks.md:29`（GATE-1）；`tests/contract/test_channel_engineering.py:929-972`
- **Round-1 evidence** (verbatim, retained):

  ```
  **Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的
  token、计数与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
  ```
- **Round-2 verification evidence**: `tasks.md:29` GATE-1 的 `run-tests.sh` 模块清单已补入 `tests/contract/test_channel_engineering.py` 并具名注记「the module list includes the 122 instructions closure guard `tests/contract/test_channel_engineering.py`, added in review-repair-r1」；`validate-tasks.py` → `PASS … 0 error(s), 0 warning(s)`（rc 0）；30 任务行全 `[X]`、0 open、任务行绿点 24 个不变。本线盲区（GATE-1 手挑清单漏 122 守卫）已在该行闭合；round 1 建议的框架级 FIS 模板/技能改进（`templates/plan-template.md` / `skills/internal/create-plan/SKILL.md`）不在本线写面，保留为 §5 推荐项。
- **Why it was a problem**: FIS 的 11 条扫描只以新 token/计数/措辞为命中类，找不到「以历史基线 diff 整文件、封闭某些路径」的守卫；GATE-1 又用手挑清单替代 `targeted-set-v1` 机械派生，于是同一盲区在 124 之后再次让合法编辑打红既有守卫并逃过 implement 自托管收口。
- **Round-2 outcome**: Closed（本线）——GATE-1 模块清单已补齐且校验通过；框架级 FIS 改进建议维持开放（§5）。

### P2 表态（F4 / F5 / F6，逐条）

- **F4 — SC-009 字面允许差异集未闭合（35 条框架路径在外，记 `partial`）：维持「开放（deferred）」**。`verification.md:115` 仍记 `SC-009_status=partial`（五字段 ladder 完整、`SC-009_unblock` 给出修订/豁免路径）；这是 supporting 路径的诚实读数（非 `final`-path），不阻断 `Implemented → Ready for Review`。闭合需修订 requirements SC-009 / plan / C-23 的允许集定义（或在字面口径下取得用户豁免），均在本轮写面之外；本轮不实现、不改判 SC 状态。无新增证据推翻 round-1 读数。
- **F5 — FR-014 clarify 措辞滞后（`git check-ignore --stdin -z` 未同步 `--no-index`）：维持「开放（deferred）」**。行为/契约/实现已统一为 `--no-index`（C-09 / C-11 / C-20(b) 与 `scripts/python/gitignore-gate.py:252`）；遗留仅是 requirements FR-014 clarify 裁决与 Clarifications Q3 的措辞同步，需改 `requirements.md`（在本轮写面之外，且 Clarifications 为 append-only）。本轮不实现。
- **F6 — review 派发写面枚举与组合双记录规则冲突：维持「开放（deferred）」**。源目标 `skills/external/sdd-loop-driver/references/stage-prompts.md` 的 review 派发写面仍是通用占位，未在本线修复；本轮派发提示词写面已明确列入 `review.md / code-review*.md / review.jsonl / review-r1.jsonl / test-evidence/review2-* + 两载体 + Wrap-up`，属运行侧缓解，不等于源修复。本轮不实现。

### Round-2 new findings

**无新增发现**（round 1 发现维持：F1/F2/F3 关闭、F4/F5/F6 开放；无新的 P0/P1/P2）。首趟定向集复跑的 `test_t089` 失败经复核为评审自身并发写盘导致的快照抖动（输出 diff 逐条列出本评审 `review2-*` 与 `code-review.md` 写入；洁净重跑通过），不是实现回归、不立发现，已作为读数披露（§2.3）。

## 4. What Worked — Preserve (Brief)

- **具名 dated allowance 的修复质量**：122 闭环守卫以 2026-12-15 / Feature 125 具名放行且只放行 `## Gitignore Discipline (忽略纪律)` 一节；剥离该节回到 122 基线逐字节相等 + 模板/ live 节同文 + 节计数恰 1，变异演练 6/6 仍判红——允许「合法加法」而不开「任意改动」口子。
- **三面措辞对齐与镜像纪律**：FR-006 / C-19 / owner 页 §2(c) 同步为三具名创建路径 + MUST NOT 第四出口；镜像由 `sync-mirrors.py --write` 生成、`--check` rc 0、`cmp` rc 0。
- **GATE-1 补模块**：`tests/contract/test_channel_engineering.py` 进入 GATE-1 清单并具名注记；30 行 / 24 绿点 / validator PASS 不回归。
- **定向集复跑可复算**：241 文件集合 sha256（`559c21c0…`）复用，`comm -13` 与名字级差异直接给出 FIXED 1 / NEW 0；首跑抖动证据保留为 `*-first-invalidated.*` 并说明原因，不计入正式读数。
- **迁移条件四真**：tasks 0 open、评审证据在盘、当前 code-review 无 blocking（gate allow）、final_path 3/3 pass；ARC 迁移前后均 accept / agree。
- **原有保留项维持**：红先真实性、契约与门控逐条对齐、双落地同趟钉值、OSOT 边界、SC-009 诚实 partial、评审证据自足（round 1 §4 仍成立）。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **FIS 增加闭环守卫命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`）与 `skills/internal/create-plan/SKILL.md` 的 FIS 方法段。Change: 扫描 `tests/` 中以 `_baseline_commit` / `diff … base..HEAD` / 封闭路径白名单比较历史基线与被编辑文件的断言，命中即 affected，必须在 EAS 与允许差异集内落再钉 / 扩集或改写编辑形态。Source: F3 / F1。Expected impact: 合法编辑不再静默打红既有闭环守卫（124 REC_T1 复发 closure）。Status: open（framework 级，本线已以 GATE-1 补模块窄闭合）。

### 5.2 Command Prompt Improvements

- **review 派发写面去二义** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/.specify/skills/sdd-loop-driver/references/stage-prompts.md`）。Change: 写面枚举 `review.md` + `code-review.md`（`triage=run`）+ 阶段证据，并指名 `## Latest Review` 入口的落账阶段。Source: F6。Expected impact: 每次评审不必再自行裁定写面冲突（124 F2 复发 closure）。Status: open（本 round 派发文本已人工列入 `code-review*.md`，属运行侧缓解）。

### 5.3 Automation / Script Improvements

- **（可选防复发守卫）owner 页 §2 不含「显式授权」类创建措辞** — Target: `tests/contract/test_gitignore_discipline.py` 结构断言。Change: 检查 owner 页 §2 不含 `取得…显式授权` 类创建措辞。Source: F2。Expected impact: F2 类措辞回归被机械拦住。Status: open（本轮未实现；F2 已由措辞对齐关闭）。

### 5.4 Workflow Improvements

- **收口测试集由 targeted-set-v1 机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`（自托管收口段）。Change: GATE-1 不得只列手挑模块清单；测试集必须由 `targeted-set-v1` 从改动路径机械派生（或明确说明覆盖所有改动文件的守卫模块），并把 `comm -13` 读数直接作为门判据。Source: F3 / F1。Expected impact: implement 阶段即发现 122 C-063 这类闭环守卫回归，减少 review 拒绝轮。Status: open。
- **允许差异集纳入框架记账类** — Target: `.specify/specs/125-gitignore-discipline/requirements.md` SC-009 / plan `## Constraints` / `contracts/guard-and-wiring.contract.md` C-23（spec 本地；模式可回灌 `templates/plan-template.md`）。Change: 显式纳入或排除 standard-spec-stage 后段制品、driver 槽位名单文件与框架阶段记账类（wrap-up / observer 记录），使字面包含性断言可满足。Source: F4。Expected impact: 不再以 `partial` supporting 状态出线，scope 声明可复算闭合。Status: open。

### 5.5 Documentation Improvements

- **FR-014 clarify 同步 `--no-index`** — Target: `.specify/specs/125-gitignore-discipline/requirements.md`（FR-014 clarify 裁决与 Clarifications Q3）。Change: 查询原语改写为 `git check-ignore --no-index --stdin -z` 并注明与 C-09/C-11 同语义。Source: F5。Expected impact: 需求/契约/实现三面逐字一致。Status: open。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | —（round 2 无开放 P0；F1 已关闭） | — | — |
| P1 | FIS 增加闭环守卫命中面；GATE-1 测试集由 targeted-set-v1 派生（framework 级；本线 GATE-1 已补模块） | `templates/plan-template.md`；`templates/tasks-template.md`；`skills/internal/*` | F3 / F1 |
| P2 | SC-009 允许差异集纳入/排除框架记账类后字面复算 | spec requirements / plan / C-23 | F4 |
| P2 | FR-014 clarify 同步 `--no-index` 措辞 | `requirements.md` | F5 |
| P2 | review 派发写面枚举补 `code-review.md` 与 Latest Review 归属 | `stage-prompts.md`（review 派发块） | F6 |

## 7. Self-Containment Check

- [x] Every recommendation target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F6 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings raised in round 2; the P0 independent-validation pass is vacuously satisfied.** (Round-1 P0 F1 closure was independently re-verified in this round by direct deterministic re-runs and mutation drills — not a model judgement.)

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引

| Path | Content |
|------|---------|
| `.specify/specs/125-gitignore-discipline/review.md` | 本报告（round 2；含 Round 1 superseded verdict 历史块） |
| `.specify/specs/125-gitignore-discipline/code-review.md` | 代码段 round-2 记录（praise 2 / suggestion 2 / blocking 0；receipt changed 71 / judged 25 / skipped 46 / gap 0；gate allow） |
| `.specify/specs/125-gitignore-discipline/code-review-20261214T163751Z.md` | round-1 代码段记录归档（blocking 1 / important 1 / suggestion 2 / praise 4） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review-r1.jsonl` | round-1 E3 `stage-status` 行原内容（转存保存） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review.jsonl` | round-2 E3 `stage-status` 行（`status=ran`；stage_base=64928b60d；166 failed / 5028 passed；new_failures 空） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-f1-run.txt` | 两模块独立复跑完整输出（6 failed / 35 passed；rc 1；目标守卫转绿） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-f1-names.txt` | 两模块失败名 6 条（全 ∈ 冻结基线） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-f1-new-failures.txt` | 两模块 `comm -13` 基线外新失败（空） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-selection.txt` | round-2 选择记录（复用 241 文件集，sha256 `559c21c0…`；stage_base=64928b60d） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-targeted.txt` | 241 文件定向集洁净复跑完整输出（parallel 164 failed / 5013 passed / 3 skipped；serial 2 failed / 15 passed；rc 1） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-targeted.names.txt` | 失败名清单 166 条 |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-new-failures.txt` | `comm -13` 基线外新失败（空；FIXED 1 / NEW 0） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-targeted-first-invalidated.txt` / `.names.txt` / `review2-new-failures-first-invalidated.txt` | 首趟定向集输出（评审并发写盘致 `test_t089` 快照抖动；不作正式读数） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-smoke-run.txt` | smoke 复跑（26 passed；rc 0） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-guard-strength.txt` | 守卫 allowance 实质抽查与 6 项变异演练（全判红） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-validators.txt` | sync-mirrors / cmp / validate-requirements / validate-tasks / 行与绿点计数 / pre-analyze 读数 |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-arc.json` / `review2-arc.stdout.txt` | ARC 检查器原样输出（accept / final 3/3 / claimed Implemented） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-arc-post-migration.json` | 迁移翻转后 ARC 复核（accept / agree，claimed Ready for Review） |
| `.specify/specs/125-gitignore-discipline/test-evidence/review2-code-review-steps.txt` | 代码段非交互路径 base / triage / start（归档 `code-review-20261214T163751Z.md`）/ note ×4 / receipt / report 读数 |
