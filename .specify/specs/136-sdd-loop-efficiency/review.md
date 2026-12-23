# SDD 评审报告：136-sdd-loop-efficiency（SDD 循环效率）— round 2（复评）

REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d
REVIEW_HEAD=b2b83237ad915ca645b1784fc8168a0a18da4364

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 的四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的确定性产出；评审区间 `REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` → `REVIEW_HEAD=b2b83237ad915ca645b1784fc8168a0a18da4364`（175 changed files）。`REVIEW_HEAD` 之后的 `e13de2c4c`（archive T047 writeback record，driver 记录）在区间之外，仅核对不计入实现 delta。
>
> **本报告为 round 2 复评，supersedes round 1 报告（提交 `09ce81102`，结论 blocked）**；round 1 原文保留于 git 历史（`git show 09ce81102a56b8ac507d6ba4b41b4318bb538bd2:.specify/specs/136-sdd-loop-efficiency/review.md`），本轮按 brief 就地覆盖 `review.md` 与 `code-review.md`（round 1 原文不再另存副本）。round 1 评审区间为 `03dd0f99f..216987e95`；本轮区间扩展为 `03dd0f99f..b2b83237a`。round 1 的阻断项（制品段 P0 A1 / 实现段 P0 I1 / 代码段 1 blocking）与 important 1、P2 A2–A6 已由 `review-repair-r1`（`c292b0424` + close-out `b2b83237a`）逐项处理后经本轮独立复核闭合。
>
> **本评审结论：PASS（通过）。** 四段判决保持分列：过程段 `pass`（P0 0 / P1 1 / P2 5；F1–F5 沿续为框架改进项，新增 F6 为修复回环的真实过程摩擦）；制品段 `pass`（60/60 覆盖，P0 0；round-1 A1–A6 全部 closed）；实现段 `pass`（P0 0；round-1 I1 closed，定向集 `comm -13` = 0 新增失败，smoke 10 passed rc 0）；代码段 `not-evaluated` gate=`allow`（`not-evaluated` 非结论按 owner 规则披露且不阻断；0 blocking / 0 important / 2 suggestion / 7 praise；round-1 blocking 与 important closed）。ARC 迁移前 `accept` / `agree`（`claimed=Implemented`，`final_path` pass 5 / blocked 0 / deferred 0 / partial 0 / fail 0 / unknown 0 / total 5）；`Implemented → Ready for Review` 迁移四条件全真，**executed**（两载体同趟翻转）；迁移后 ARC `accept` / `agree`（`claimed=Ready for Review`）。两套严重度家族不折算、不映射。本评审由独立于 requirements→clarify→plan→tasks→checklist→analyze→implement→review-repair-r1 各阶段执行体的新会话（fork 进程）运行，同作者检测门不触发。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 136 |
| Requirement Key | `136-sdd-loop-efficiency` |
| Requirement Name | SDD Loop Efficiency（SDD 循环效率） |
| Related Feature | Feature 136 SDD Loop Efficiency（SDD 循环效率） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains b2b83237a` 为空；分支无 upstream（`git rev-parse --abbrev-ref @{u}` 报 `no upstream configured`），未 push。以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `136-sdd-loop-efficiency` |
| Commit SHA | `b2b83237ad915ca645b1784fc8168a0a18da4364`（short `b2b83237a`，REVIEW_HEAD；运行开始 HEAD 为 `e13de2c4c`，其后 1 个 driver 记录提交在区间外） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/136-sdd-loop-efficiency` |
| Review Date | 2026-12-23 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement→review-repair-r1 各阶段执行体） |
| Environment | Linux x86_64（5.10.134-15.2.al8.x86_64）；bash；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `b2b83237a`（未推送） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 369 | `.specify/specs/136-sdd-loop-efficiency/requirements.md` | 23 FR / 8 SC（final 5 / supporting 3）/ 13 Shared Strings / 13 A / 7 RS / 8 EP / 2 OQ resolved / 9 Clarifications；`**Input**` 283 chars / 453 bytes / SHA-256 `f7c47ced…2ade` 逐字（本轮未改） |
| plan.md | 573 | `.specify/specs/136-sdd-loop-efficiency/plan.md` | 26 行 Constitution Check 全 Pass / Decision Tensions T-001…T-003 / EAS standard 50 成员 / Mirror Obligations / FIS F-1…F-25（affected 3）/ 12 项 Inheritance 处置（本轮未改） |
| research.md | 209 | `.specify/specs/136-sdd-loop-efficiency/research.md` | M-01…M-15 实测 + R-01…R-13 裁决 |
| data-model.md | 190 | `.specify/specs/136-sdd-loop-efficiency/data-model.md` | 12 实体 / 14 不变量 / 16 校验规则 |
| contracts/ ×4 | 51/49/38/44 | `.specify/specs/136-sdd-loop-efficiency/contracts/` | 46 条款：PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10（plan-owned，本轮零触碰） |
| quickstart.md | 166 | `.specify/specs/136-sdd-loop-efficiency/quickstart.md` | S-1…S-10 可执行验证场景 |
| feature-ref.md | 120 | `.specify/specs/136-sdd-loop-efficiency/feature-ref.md` | 交付根 / 镜像映射 / FR→条款 23/23 / SC→证据 8/8 |
| tasks.md | 448 | `.specify/specs/136-sdd-loop-efficiency/tasks.md` | 47 任务行全 `[x]`（0 open / 0 deferred）/ Tests Mode ON / Clause Coverage 46 行 / Plan-Derived Coverage 50 / GATE-1…GATE-6 / DoD-1…DoD-9；头部 Status `Implemented`、`**DoD Status**: green (2026-12-23 review-repair-r1)`；47 任务行未动 |
| verification.md | 189 | `.specify/specs/136-sdd-loop-efficiency/verification.md` | SC-001…SC-008 状态行与证据哈希绑定（8/8 本轮复算一致）/ 5 个 red-run 块 / smoke record / 变异演练 / GATE-1…GATE-6（review-repair-r1 刷新 GATE-1 与 GATE-3）/ `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` 未变 |
| checklists | 2 files | `.specify/specs/136-sdd-loop-efficiency/checklists/` | `requirements.md` + dated `requirements-quality-2026-12-23.md`（40 条 CHK001…CHK040；EAS 47 为冻结时点历史快照） |
| checkpoints | 7 files | `.specify/specs/136-sdd-loop-efficiency/checkpoints/` | 01-requirements … 07-implement |
| analyze bundle | — | `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/` | R1（C0/H3/M13/L10）→ 3 verifier → repair-r1 → R2（C0/H0/M15/L9，24 deferred）→ merged-report |
| test-evidence | — | `.specify/specs/136-sdd-loop-efficiency/test-evidence/` | 红跑/守卫/变异/范围闭合/镜像/中性/调用读数/分析/复核；round-1 评审证据 + review-repair-r1 复测证据（`review-repair-r1-targeted*.txt` 等）+ 本轮 `review-r2-*` |
| Lifecycle carriers | — | `.specify/features.md`（136 行）· `.specify/features/136-sdd-loop-efficiency.md` | 迁移前一致 `Implemented`；本轮 `Implemented → Ready for Review` executed（`Total Features` 128 不变） |
| Review outputs | — | `.specify/specs/136-sdd-loop-efficiency/review.md` · `code-review.md` · `test-evidence/review-r2-*` | 本报告 + 代码段记录（receipt 175/107/68/0；gate allow；segment not-evaluated；0 blocking） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1–9 | requirements → clarify → plan → tasks → checklist → analyze → implement（PKG-0、Wave 1/2/4、wp07/wp08、9 包 + 9/9 verifier、记录式硬门 close-out） | round 1 报告（`git show 09ce81102:...review.md` §1 行 1–9）逐行给出 commits/证据；本轮复核关键读数未变（47/47 `[x]`、closure-verdict.json accept/Planned、`HARD_GATE_END_SHA=216987e95…`、8/8 证据哈希） | 否（round 1 已记录的设计内披露；未改状态脊） |
| 10 | REVIEW_HEAD(round1) 之后 driver 记录：`b1c159d56` U4 reading / `fa285cf42` archive U4 115 bundle / `3fb8f02df` checkpoint 07 | `git log --oneline 216987e95..09ce81102^`（3 commits）；`test-evidence/{u4-rerun.json,driver-u4-implement-115.json,u4-guard-reading.txt}`、`checkpoints/07-implement.md` | 否（预期 driver 记录） |
| 11 | review round 1（`09ce81102`，区间 `03dd0f99f..216987e95`，130 changed）：四段 过程 pass / 制品 blocked（P0 A1）/ 实现 blocked（P0 I1）/ 代码 blocked（gate deny，1 blocking / 1 important / 2 suggestion / 4 praise）；定向 95 模块 `comm -13` = 1 NEW failure（`test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`）；ARC accept/agree；迁移 refused | round 1 报告/代码段记录（git 历史 `git show 09ce81102:...`）；`test-evidence/review-{selection,selected-paths,guard-suite,failed,new-failures,smoke,arc-premigration}.txt/json` | 否（blocked 后按 brief 发起 review-repair-r1） |
| 12 | review-repair-r1：`c292b0424` 修 `state-awareness.md:212`（阈值/边界交接 → 上下文预算/边界交接，镜像同步）、`decomposition-model.md` §12/070 `wp-gate.md` WG-19 补 `write_isolation` 包级优先与双端点 worktree 规则、`verification.md` 补 95 模块复测读数（含 `test_declaration_facts.py`，passed 1762 / failed 61 全 ∈ 基线 289，`comm -13` 0）、GATE-1/GATE-3 刷新、SC-001 基线披露、`tasks.md` 头 Status/DoD Status、两载体跟踪行与 EAS 注记；close-out `b2b83237a` 写 exec-quant/feedback/closeout receipt；REVIEW_HEAD 之后 `e13de2c4c` 归档 T047 writeback（driver，区间外） | `git show c292b0424 --stat`（19 files incl. close-out 3）；`test-evidence/review-repair-r1-targeted{.txt,-failed.txt,.rc}`、`review-repair-new-failures-r1.txt`（0 B）、`review-repair-r1-guards.txt`（269 passed rc 0）；`.specify/retention/closeout/20261222T183330Z-…-review-repair-r1.md`（含 clean-tree scratch 披露） | 是（设计内回环）：repair 触碰源文本后须重测并同步镜像；首次定向复测因自指 clean-tree 守卫红而做临时 scratch 提交、干净树重测后 `git reset --soft HEAD~1` 撤回（已披露，无历史改写） |
| 13 | review round 2（本次）：区间 `03dd0f99f..b2b83237a`（175 changed files）；代码段 explicit → triage=run（9 code paths）→ start（in-place 覆盖，瞬态轮转副本逐字节等于 round-1 已删除）→ 9 notes → receipt（changed 175 / judged 107 / skipped 68 `generated` / gap 0；lines +6322/-64）→ report gate=allow（blocking 0 / important 0 / suggestion 2 / praise 7；segment verdict `not-evaluated`）→ capture skipped hat=framework；定向 15 模块 `--workers 4` → rc 1，9 failed / 511 passed（9 名全 ∈ 基线 289，`comm -13` = 0）；I1 单测复跑 rc 0（1 passed）；smoke 复跑 10 passed rc 0（字节同 `smoke-evidence.txt`）；`sync-mirrors.py --check` rc 0；ARC 迁移前 accept / agree（claimed `Implemented`，final_path 5/5）→ 四条件全真 → 两载体 `Implemented → Ready for Review` executed → 迁移后 ARC accept / agree（claimed `Ready for Review`）；四段 过程 pass / 制品 pass / 实现 pass / 代码 not-evaluated gate=allow | 本文件；`code-review.md`；`test-evidence/review-r2-{base,triage,code-start,receipt-output,report-output,report-json,capture-output,i1-single,targeted,targeted-failed,targeted.rc,new-failures,smoke,mirrors,arc.json,arc-output}.txt/json`；`review.jsonl`（E3 行恰 1 条）；`review-arc-postmigration.json` | 否（写面按 brief：`review.md`/`code-review.md`/`test-evidence/review-r2-*`/E3 行/两载体迁移/Wrap-up 记录；未改代码、测试、plan-owned 制品、`journal.md`） |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 5 | Quality-of-life. Compounding gains across many specs. |

P0 = 0（round 1 的 2 条 P0：A1 / I1 已闭合并经本轮独立复核）；P1 = 过程段 1（F1，连 134 F5 复发）；P2 = 过程段 5（F2–F6，其中 F6 为本轮新增）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 0 / important 0 / suggestion 2 / nitpick 0 / question 0 / praise 7），不进入本表。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 2 |
| Workflow | 4 |
| Documentation | 0 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` | `git-delta-review.sh base --spec .specify/specs/136-sdd-loop-efficiency --since 03dd0f99f… --head b2b83237a…`（`base_source=explicit`；`review-r2-base.txt`） |
| Head commit | `b2b83237ad915ca645b1784fc8168a0a18da4364` | 派发表述的 `REVIEW_HEAD`（运行开始固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `175` / `107` / `68` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`review-r2-receipt-output.txt`；不重算） |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`、`gap_files=0`、`skipped_files=68`（>0 → `not-evaluated`；skips 不计覆盖信用，gap 0；无 blocking → 非结论、已披露且不阻断） |
| Gate verdict | `allow` | `report --summary --file .specify/specs/136-sdd-loop-efficiency/code-review.md`：blocking 0 / important 0 / suggestion 2 / nitpick 0 / question 0 / praise 7；`gate=allow`，退出 0（`review-r2-report-output.txt` / `review-r2-report-json.txt`） |
| Reason, when one applies | `not-evaluated`：68 个机器生成的原始捕获/冻结名单/机器记录以法定理由 `generated` 跳过（`.specify/exec-quant/records/*` 5、`.specify/feedback/*` 5、`.specify/retention/closeout/*` 2、`.specify/session/*` 4、`baseline-failed.txt` 1、`coverage-baseline.txt` 1、`closure-verdict.json` 1、`driver-u4-implement-115.json` 1、`u4-rerun.json` 1、`wp-gate-*-implement.json` 2、`review-arc-premigration.json` 1、`review-*.rc` 3、`review-{capture,receipt,report}-*` 4、`review-guard-suite.*` 1、`review-{failed,new-failures,smoke,selected-paths,selection,gitignore-gate}.txt` 6、`review-repair-*` 5、`guard-suite*.txt` 6、`e2-baseline-*` 2、`smoke-evidence.txt` 1、`u4-guard-reading.txt` 1、`us*-guard.txt` 5、`us*-mutation.txt` 4、`us*-red-run.txt` 5、`review.jsonl` 1；按首个匹配计入，合计 68）；其余 107 个实质文档、证据与代码文件逐文件判读；`triage=run`（175 changed files，9 条 code path，`review-r2-triage.txt`）；`capture: skipped hat=framework basis=root owns framework source directories`（`review-r2-capture-output.txt`）；round-1 blocking 与 important 已闭合，2 条 suggestion 沿续，7 条 praise（含 3 条 round-2 闭合 praise） | 回执逐文件裁决；`triage` 输出；`capture` 输出；`review-r2-receipt-output.txt` |
| Uncommitted scope | 回执时点 12 个未提交路径（评审自身产物：`journal.md` + `test-evidence/review-r2-{arc-output.txt,arc.json,base.txt,code-start.txt,i1-single.txt,new-failures.txt,receipt-output.txt,targeted-failed.txt,targeted.rc,targeted.txt,triage.txt}`；其后写出的 `review-r2-{smoke,mirrors}.txt`、`review-r2-{report-output,report-json,capture-output}.txt`、`review-r2-selection.txt`、`review.jsonl` 更新、`review.md`、`code-review.md`、`review-arc-postmigration.json` 与 Wrap-up 记录同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=12`；同句在 `code-review.md` |
| Record | `.specify/specs/136-sdd-loop-efficiency/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` — 按 round-2 brief 就地覆盖；round 1 记录 `09ce81102` 保留于 git 历史（`start` 的瞬态轮转副本 `code-review-20261222T183603Z.md` 与 `git show 09ce81102:.specify/specs/136-sdd-loop-efficiency/code-review.md` 逐字节一致，sha256 `9989b307bcaa91b73b6fa160a9c9b5a23b4ec9e794e519808eeb0ba165c2b485`，已删除、未提交） | `review-r2-code-start.txt`；`git show 09ce81102` |

**Round 1 代码段发现闭合（本轮复核）**：1 条 `blocking` 闭合——`skills/external/sdd-loop-driver/references/state-awareness.md:212` 的 CB-10 句改为「上下文预算/边界交接」，阈值上下文词不再与 `CB-10` 的独立数字 10 同现；镜像 `.specify/skills/sdd-loop-driver/references/state-awareness.md` 逐字节一致，`sync-mirrors.py --check` rc 0（`review-r2-mirrors.txt`）；本评审独立运行 `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file` → rc 0（1 passed，`review-r2-i1-single.txt`）；本轮定向 15 模块对照冻结基线 `comm -13` = 0 新失败。1 条 `important` 闭合——`skills/external/sdd-loop-driver/references/decomposition-model.md:153` 与 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md:25` 的 WG-19 均补写「有效 `write_isolation` 按包解析：包级优先于 plan 级、缺省回落 plan 级；候选写包对仅当两端点有效值均为 `worktree` 才视为 worktree 并行（含 `shared-tree` 默认回落为非 worktree）」；与 `wp-gate.py` 的 `_effective_write_isolation` 及 `test_wg19_package_level_worktree_overrides_plan` 一致，代码无需改动也未被本轮改动。2 条 `suggestion` 沿续（WG-19 3+ 候选对 finding 聚合；PD-04 相邻面中文 regex 收窄），4 条 round-1 `praise` 沿续；本轮新增 3 条闭合 `praise`（blocking/important 闭合与 verification A1/A4/A6 刷新），共 7 praise。详见 `code-review.md`。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 60 成员 = plan EAS standard 50 具名成员（11 standard-spec-stage + 24 feature-delivery [13 源/文档 + 11 镜像] + 10 pinned-test + 2 lifecycle-target + 3 handoff-governance）+ `requirements.md` + 2 份 checklist（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-23.md`）+ 7 份 checkpoint（`01-requirements`…`07-implement`） | `plan.md` § Expected Artifact Set（standard，50 成员；本评审逐行复算 50 行：11/24/10/2/3，50/50 路径存在）+ § Project Structure + 阶段规则 |
| Coverage line | `60 / 60` — missing: none | 逐成员存在性（本评审实读复算；EAS 50/50 + 10 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读全部成立；round-1 A1–A6 全部闭合（见下） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| none | — | — | — | 0 条开放发现（round 1 的 A1 P0、A2–A6 P2 全部闭合；闭合读数见下） |

**Round 1 制品段发现闭合（逐项复核）**：

- **A1（SC-007/GATE-1 验收诚实，P0）— 闭合**：`verification.md:133` SC-007_value 追加 review-repair-r1 复测披露，`:161` 新增 GATE-1 重测读数（95 模块选集，显式含 `tests/contract/test_declaration_facts.py` 与 `tests/contract/test_sdd_loop_driver_wp_model.py`；rc 1；parallel `61 failed, 1761 passed` + declared-serial `1 passed`；aggregate passed=1762 / failed=61；61 名全 ∈ 冻结基线 289；`LC_ALL=C comm -13` = 0 行，`review-repair-new-failures-r1.txt` 0 bytes）；原 24 模块读数保留为 dated record 并标注其遗漏。本评审独立复算 `baseline-failed.txt`(289) vs `review-repair-r1-targeted-failed.txt`(61) 名称级差集 = **0**；并独立实跑定向 15 模块（含 `test_declaration_facts.py` + 四新守卫 + wp_gate/WP/并发/closure/neutrality 相关模块）→ rc 1、9 failed / 511 passed、9 名全 ∈ 基线、`comm -13` = **0**（`review-r2-targeted*.txt`、`review-r2-new-failures.txt` 0 B）；I1 单测 rc 0。
- **A2（载体跟踪行，P2）— 闭合**：`.specify/features/136-sdd-loop-efficiency.md` `## Status Tracking` 已补 tasks / analyze / implement 三行（7 行齐）、`Last Updated` 行 8 追加 implement close-out + review round 1 blocked + review-repair-r1 落账、`## Latest Review` 追加「Implement 与 review round 1 / review-repair-r1」条目；`.specify/features.md` 文件头与 136 行 Last Updated 同趟更新（表头/行同步），两载体迁移前一致 `Implemented`、`Total Features` 128 = 128 数据行。
- **A3（EAS 47 vs 50 歧义，P2）— 闭合（带 dated 快照披露）**：`.specify/features.md` 文件头与 136 行已写「EAS 标准 50 成员（含 3 handoff-governance）」；detail plan 跟踪行已注记「EAS standard 47 成员（…后于 analyze repair-r1 增至 50 成员，含 3 handoff-governance）」；detail `Planned Delivery` 为 50。`checklists/requirements-quality-2026-12-23.md:7` 仍写 47 成员——该文件是 checklist 阶段冻结的 dated 人工快照，属历史记录，本轮/brief 禁止修改 checklist 制品，故不改写；其与现行 50 成员的关系由两载体注记覆盖（非 live 矛盾，披露不算开放发现）。
- **A4（SC-001 / 基线红守卫披露，P2）— 闭合**：`verification.md:110` SC-001_note 已加 A4 baseline disclosure（2026-12-23, review-repair-r1）：`test_c11_self_containment_no_runtime_framework_reads` 是冻结基线既有失败（`baseline-failed.txt:173`，name-level 保留、非本特性引入）；实质约束由新增 `test_pd03_pointer_line_keeps_c11_self_containment_adjacency` 守卫，`test_c7` / `test_c10_*` / `test_c18` 保持绿。
- **A5（tasks 头部 Status / DoD Status，P2）— 闭合**：`tasks.md:6` Related Feature 改为 Status `Implemented`（含 plan 历史记录与 review 后迁移 `Ready for Review` 说明），`:29` `**DoD Status**: green (2026-12-23 review-repair-r1)`（模板闭集 `pending | green | green-with-void` 内，带 dated 注记）；47 任务行未动（本评审复算 47 `[x]` / 0 open `[ ]`/`[>]` / 0 deferred `[~]`）。
- **A6（GATE-3 收口读数，P2）— 闭合**：`verification.md:164` 新增 GATE-3 close-out state 读数（47/47 `[x]`、0 open、0 deferred，Verdict PASS），`:163` 原 41/47 读数保留并标为 draft-boundary dated record；`:169` Completion Gate verdict 刷新。
- **代码 important 文档缺口 — 闭合**：`decomposition-model.md:153`（源）与镜像字节一致（`sync-mirrors.py --check` rc 0），`.specify/specs/070-subagent-task-teams/contracts/wp-gate.md:25` WG-19 同写入 `write_isolation` 包级优先、缺省回落 plan 级、候选对两端均为 `worktree` 才并行；`tests/contract/test_sdd_loop_driver_wp_gate.py`/`tests/unit/test_wp_gate.py` 在本轮定向集中绿/基线内无新失败。
- **披露（非发现）**：plan-owned `contracts/context-budget.contract.md:30` 的 CB-10 条款仍保留 plan 阶段的措辞「阈值/边界交接」；该路径不在 C-82 守卫扫描面（`items` 见 `tests/contract/test_declaration_facts.py:340-346` 仅扫 `scripts/python/goal-utils.py`、`skills/external/sdd-loop-driver`、`templates/commands`），且语义（置 `reentry-required`、不得置 `stalled`）与 owner 的「上下文预算/边界交接」等价；PLAN CONSTRAINT 下本轮不改 plan-owned 契约，仅记录供后续契约修订对齐。

**五维读数**：**完备性** 60/60（EAS 50 成员逐行存在且非空；`requirements.md`、2 份 checklist、7 份 checkpoint 齐全；无占位符残留）。**内部一致性**——46 条款定义行 9+14+13+10=46 各一次，`tasks.md` `## Clause Coverage` 46 行逐条映射 owning task；FR 23/23、SC 8/8 各有条款/证据映射（`feature-ref.md` §3/§4）；SC-001…SC-008 证据哈希 8/8 本轮复算一致；两载体迁移前一致 `Implemented`、迁移后同为 `Ready for Review`，`Total Features` 128 = 128 数据行；A2/A3 漂移已消除（checklist 47 为 dated 快照并披露）。**可追溯性**——23 FR 全部被任务行引用；47 任务行全 `[x]`；8 SC 均有状态行与证据；analyze 已知残留 a3-F009 等 24 条 deferred 属过程记录、不影响本轮关闭判定。**依赖与前提**——plan EP-001…EP-008（verified 6 / unverified 2，由 implement E2 baseline 与代表性子集读数补齐）、Inherited Blockers 19 抽取行逐条 `not-applicable`；RS-001…RS-007 均有 joint acceptance 读数；handoff-governance 3 成员已回填 EAS。**验收诚实**——red-run 5 块完整（7/11/21/1/19 失败名与计数一致、证据路径存在非空）；smoke 三键恰一组且本评审复跑 10 passed rc 0（与 `smoke-evidence.txt` 字节一致 sha256 `2bcc8961…a9c6`）；SC-001…SC-005（final）全 `pass`；SC-007（supporting）`pass` 现有真实 95 模块读数支撑且本评审定向复测 `comm -13` = 0；round-1 A1 证伪已撤销。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` | `git-delta-review.sh base`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `b2b83237ad915ca645b1784fc8168a0a18da4364` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（10 passed in 0.08s） | 本评审复跑：`test-evidence/review-r2-smoke.txt`（rc 0；与 `smoke-evidence.txt` 字节一致 sha256 `2bcc896133bc259d3145549f82c0b21ea7b49c76b7d5f650b1f377c7d57ca9c6`） |
| Smoke evidence path | `.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt`（存在且非空，294 bytes） | `verification.md` § Smoke test record；本评审复跑证据另有 `review-r2-smoke.txt` |
| Scope and regression verdict | **范围 pass / 回归 pass**：区间 175 文件 = round-1 130 + 45（round-1 评审/记录产物、driver 记录、review-repair-r1 修复与 close-out）；repair 增量 `09ce81102..b2b83237a` 19 文件全部在修复授权面内（源/镜像 `state-awareness.md`+`decomposition-model.md`、070 WG-19 契约、`verification.md`、`tasks.md` 仅头部两行、两载体、7 个 repair 证据、3 个 close-out 记录），`requirements.md` 与 136 plan-owned 制品（plan/research/data-model/quickstart/feature-ref/contracts）零触碰（`git diff --name-only 09ce81102..b2b83237a` 复核）；无新技能/命令/依赖；`scripts/bash/run-tests.sh`、086/098 契约、`templates/commands/` 零 diff；镜像 `sync-mirrors.py --check` rc 0；无 push。**回归**：定向 15 模块（`--workers 4`）rc=1——parallel `9 failed, 510 passed in 3.09s` + declared-serial `1 passed, 519 deselected in 16.72s`，aggregate passed=511 / failed=9；9 个失败名全部 ∈ 冻结基线 289（`LC_ALL=C comm -13` = **0 new failures**，`review-r2-new-failures.txt` 0 bytes）；repair 95 模块失败名单独立复算 61 名、新失败 0；I1 单测 rc 0（1 passed）；smoke 10 passed rc 0；`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` 未变（`a7fce6aa…` / `216987e95…`）；`closure-verdict.json` 仍 `accept` / `claimed_status=Planned` / final_path pass 5/5；两载体迁移前一致 `Implemented` | `test-evidence/review-r2-{targeted,targeted-failed,targeted.rc,new-failures,i1-single,smoke,mirrors}.txt`；`review-repair-r1-targeted*.txt`；`verification.md`；`git diff --name-only 03dd0f99f..b2b83237a` |
| Segment verdict | `pass` | 正确性/范围/回归三判读均成立；I1 闭合（见下） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| none | — | — | — | 0 条开放发现（round 1 的 I1 P0 已闭合；闭合读数见下） |

**Round 1 实现段发现闭合（逐项复核）**：

- **I1（CB-10 行触发 C-82 新增失败，P0）— 闭合**：`skills/external/sdd-loop-driver/references/state-awareness.md:212` 现为「上下文预算/边界交接 MUST 置 `spine_state: reentry-required`…」，不含「阈值」；镜像 `.specify/skills/sdd-loop-driver/references/state-awareness.md:212` 逐字节一致（`diff` 空、`sync-mirrors.py --check` rc 0）；本评审独立运行 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file -q` → rc 0（`1 passed, 2 warnings in 0.22s`，`review-r2-i1-single.txt`）；本轮定向 15 模块的失败名与冻结基线 289 名称级差集为空（`review-r2-new-failures.txt` 0 bytes）；round 1 的 1 条新增失败不再出现。

**三判读**：**正确性** — 四方向功能实现与契约文本一致（`wp-gate.py` WG-19 候选对判定/闭集读取/fail-closed exit 2、`state-awareness.md` 交接键集与真实 `loop-state.py` 夹具、`efficiency-model.md` §2.9 与五调用面投影、`stage-prompts.md` 第②段五类条款与 G5/c11 邻接），47/47 任务闭合、9/9 包 verifier pass、115 六项 U4 读数一致（closure accept on C、u4-rerun accept on B、`HARD_GATE_END_SHA`=B、两载体迁移前 Implemented）；repair 修复了唯一新失败并补齐文档/读数。**范围** — 175 文件全部落在 EAS/规格子树/lifecycle 允许集与阶段 wrap-up/评审产物内；repair 增量 19 文件不触碰 requirements/plan-owned 制品与任务行；无越界产物；镜像/受保护面零 diff；无新技能/命令/依赖。**回归** — 定向 15 模块 9 failed / 511 passed，`comm -13` 空；repair 95 模块复测 61 失败名全 ∈ 基线；I1 单测与 smoke 均 rc 0；全量 closure 槽位未在本评审重跑（归 driver）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Ready for Review`（迁移后；迁移前读数为 `Implemented`，两载体当时一致） | `closure-acceptance-check.py` 读数（`review-r2-arc.json` / `review-arc-postmigration.json`） |
| `final_path` record, copied verbatim (7/7) | pass **5** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **5** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --repo . --feature-detail .specify/features/136-sdd-loop-efficiency.md --feature-registry .specify/features.md --json-out .specify/specs/136-sdd-loop-efficiency/test-evidence/review-r2-arc.json`（迁移前）与 `--json-out .specify/specs/136-sdd-loop-efficiency/test-evidence/review-arc-postmigration.json`（迁移后），两次均退出 0，record 相同 |
| Comparison verdict | `agree`（迁移前：`accept` vs `Implemented`；迁移后：`accept` vs `Ready for Review`） | 检查器 `verdict=accept` 与 claim 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none（ARC 自身不拒绝；迁移条件四真） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：两次读数 `completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 47 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`；`claimed_status` 迁移前 `Implemented`、迁移后 `Ready for Review`。`final` 路径 5 条 = SC-001…SC-005（全 `pass`）；SC-006…SC-008 为 supporting（全 `pass`，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无 open/deferred 任务行（47 `[x]` / 0 open / 0 deferred；无 `[~]`）**成立**；(b) 评审两记录与阶段证据已产出（本文件 + `code-review.md` + `test-evidence/review-r2-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目（blocking 0，`gate=allow`；`not-evaluated` 非结论按 owner 规则披露且不阻断）**成立**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（5/5 `pass`，无需 waive）**成立**。四条件全真且 ARC `accept`/`agree` → 按 brief **迁移 executed**：同趟把两载体 `Implemented → Ready for Review` 翻转（`.specify/features.md` 136 行 + `.specify/features/136-sdd-loop-efficiency.md`，`Total Features` 保持 128），并复跑 ARC 得 `review-arc-postmigration.json`（`claimed=Ready for Review` → `agree`）。round 1 阻断项（A1 / I1 / 1 blocking）均已闭合，无残留阻断。

## Run Record — targeted tests, status transition, records

- **Review interval**: `REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d`；`REVIEW_HEAD=b2b83237ad915ca645b1784fc8168a0a18da4364`（driver U4 核对与此一致）。`REVIEW_HEAD` 之后 `e13de2c4c` 为 driver 记录（range 外推）。
- **定向测试（round 2，`targeted-set-v1`，stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b，15 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review-r2-selection.txt`；`rc=1`；parallel `9 failed, 510 passed, 8 warnings in 3.09s` + declared-serial `1 passed, 519 deselected, 2 warnings in 16.72s` → aggregate `passed=511`、`failed=9`；失败名 `review-r2-targeted-failed.txt`（9，sha256 `30da116593318d3e10801d316c42c7d7f66f591a938d1a3b15376f017ab5f787`）；冻结基线 `baseline-failed.txt`（289 名，sha256 `173115be…7c3d`）；`LC_ALL=C comm -13` → **0 行**（`review-r2-new-failures.txt`，0 bytes）；I1 单测 `review-r2-i1-single.txt` rc 0；未跑全量（closure 槽位归 driver）。
- **Smoke**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` → rc 0，`10 passed in 0.08s`（`review-r2-smoke.txt`，与 `smoke-evidence.txt` 字节一致）。
- **Mirrors**：`python3 scripts/python/sync-mirrors.py --check` → rc 0（`review-r2-mirrors.txt`）。
- **ARC**：迁移前 `review-r2-arc.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=5 / total=5`、comparison `agree`；迁移后 `review-arc-postmigration.json` → `verdict=accept`、`claimed_status=Ready for Review`、`final_path pass=5 / total=5`、comparison `agree`。
- **状态迁移**：**executed**。四条件全真（见 §2.4）；两载体同趟 `Implemented → Ready for Review`，`Total Features` 128 不变。
- **E3 证据**：`test-evidence/review.jsonl` 保留全文件恰 1 条 `row_type=stage-status`、`stage=review` 行（本轮替换，`status=ran`，`rc=1`，`passed=511`，`failed=9`，`new_failures=[]`，`selected_paths` 15 项）。
- **PLAN-EDIT: none**；requirements/plan/contracts/tasks 任务行/代码/测试/镜像/glossary 零修改（repair 的授权改动已由 `c292b0424` 落盘，本轮只读复核）；`journal.md` 未暂存；无 push；主仓脏文件未触。

## 3. Findings (Process segment — problems & improvement targets)

> Round 2 过程段复评：round 1 的 F1–F5 逐条再裁定（均为框架侧开放改进项；本特性侧已由 review-repair-r1 补齐读数，但流程模板/选择器问题仍在，故按 owner 判据保留原级别：F1 P1，F2–F5 P2）；新增 F6 来自修复回环的真实过程摩擦（P2）。过程段 P0 = 0（无 P0 验证义务）。

### F1 — Close-out regression suite is hand-picked and misses a shipped-text consumer guard (recurrence of 134 review F5)

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/verification.md:160`（implement-period 24-module GATE-1 dated record，现已标注遗漏）；`.specify/specs/136-sdd-loop-efficiency/test-evidence/final-surface-check.txt` § GATE-1 读数
- **Evidence** (verbatim quote):

  ```
  - **GATE-1 (implement-period 24-module reading, dated record — later found by review round 1 to omit tests/contract/test_declaration_facts.py)** — related guard suite zero NEW failures vs recorded baseline: command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 --names-out .specify/specs/136-sdd-loop-efficiency/test-evidence/guard-suite-current-failed.txt <24 guard/contract modules, same path set as test-evidence/guard-suite.txt>` → rc 1 (existing frozen-baseline failures only); ...
  ```

  与 `tests/contract/test_declaration_facts.py:340-346`:

  ```
  THRESHOLD_SCAN_SURFACES = (
      "scripts/python/goal-utils.py",       # the engine that could hold a constant
      "skills/external/sdd-loop-driver",    # driver sentences
      "templates/commands",                 # command templates
  )
  THRESHOLD_SCAN_SUFFIXES = (".py", ".md", ".sh", ".yaml", ".yml", ".json")
  THRESHOLD_CONTEXT = re.compile(r"threshold|阈值|task[_-]?count|任务数", re.IGNORECASE)
  ```

- **Why it's a problem**: the 24-module GATE-1 suite was chosen by hand from the feature's own guards and omits `tests/contract/test_declaration_facts.py`, a shipped-text consumer guard that scans `skills/external/sdd-loop-driver`. The new `state-awareness.md` CB-10 line broke it; the new failure escaped implement and was found only by review's targeted set (95 modules; `review-new-failures.txt`). Same failure mode as 134 review F5, recorded P1 there and recurring here — every spec writer pays the toll. Repair added the missing module to the re-measurement selection but no rule derives the close-out selection from edited paths.
- **Proposed fix**: derive the implement close-out regression selection from edited paths (for each changed shipped path/token, `grep -lF` over `tests/`) and add a path-reference leg to Fact Impact Sweep; make the re-measurement selection rule (not manual 95-module copy) part of the close-out contract.

### F2 — `targeted-set-v1` module-stem leg degenerates on document/evidence paths

- **Severity**: P2
- **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`；`.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md:13`
- **Evidence** (verbatim quote):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

- **Why it's a problem**: generic document stems (`plan`, `verification`, `tasks`, `skills`) match most test modules; a literal application on this stage's changed paths selected 625/631 candidate modules (same friction as 134 review F2). The selector only becomes usable after an ad-hoc suffix restriction; round 2 still had to hand-pick a 15-module focused set.
- **Proposed fix**: in TB-05 / §2.3, restrict the module-stem leg to executable suffixes (`.py`/`.sh`) or require the full repo-relative path for non-code paths; keep the literal output deterministic.

### F3 — Plan EAS omitted 094 handoff-governance artifacts and carried 47/50 count drift; caught only at analyze R1 HIGH

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/a1-findings.md:33`；`.specify/specs/136-sdd-loop-efficiency/plan.md:248-250`
- **Evidence** (verbatim quote):

  ```
  - **evidence**: SC-008 enumerates the spec-subtree class only under `.specify/specs/136-sdd-loop-efficiency/` (`test-evidence/`, `checklists/`, `checkpoints/`, `notes/`, `journal.md`, `verification.md`, `requirements.md`) plus generic "阶段 wrap-up 记录类"; quality checklist line 75 (CHK040) names `.specify/anchoring/…/anchor.md`, `.specify/teams/…/team.md`, `handoff.md`, `handoff-territory-check.txt` and line 88 records them as 0 hits in plan EAS.
  ```

- **Why it's a problem**: the plan-stage EAS (47) and its two-scope self-audit did not enumerate the 094 handoff artifacts created at tasks-stage (anchor/team/handoff + writeback), nor the closed prefix set of stage wrap-up records; only analyze R1 raised it as HIGH (a1-F002), forcing repair-r1 to re-baseline plan/tasks/features carriers (EAS 47→50) and leaving stale 47 counts in carrier/checklist snapshots (A3, now annotated on live carriers).
- **Proposed fix**: plan-stage EAS/SC-008 audit should include the known tasks-stage handoff artifacts (anchor/team/handoff/writeback) and the closed wrap-up record prefixes, or reference the 094 handoff contract so the allowed-delta set is mechanically derivable at plan time.

### F4 — Implement close-out candidate tree landed twice (T047 still open in first candidate C)

- **Severity**: P2
- **Category**: Workflow
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/136-sdd-loop-efficiency.md:368`（external — state spine 位于 worktree 外，不在本仓可提交面）
- **Evidence** (verbatim quote):

  ```
  首次 wp09 落 C 时 `T047` 仍为 `[ ]`，115 U4 在 B 树上独立复跑发现 `status-claims-implemented-but-blocked`（`completion_conditions.no_open_rows=False`）→ driver 用 `git reset --keep` 无损回退到 pre-C `2678bfb98`（保留全部包 part commits 与工作树未跟踪文件，未 push 未改任何远端历史），使 `tasks.md` 47/47 `[x]` 在候选树 C 即闭合，重落干净 C=`75133ccd38022c7a3cd56b88d5843ee373b23e13`...
  ```

- **Why it's a problem**: T047 closes the task rows and the candidate-tree reading must see zero open rows; landing the close-out commit before closing T047 in the same tree caused an extra close-out cycle and an extra U4 reading. No data lost (reset --keep) and disclosed, but it is recurring close-out ordering friction.
- **Proposed fix**: make T047's task-row closure and candidate-tree C the same tree state before the closure reading (close rows first, then commit C, then read); add a pre-commit `grep -cE '^- \[[ >]\]'` guard to the close-out check.

### F5 — Source edits precede mirror sync, leaving a known red window for mirror-parity guards

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/r2-a3-findings.md:96`
- **Evidence** (verbatim quote):

  ```
  - statement: PD-06 要求既有钉住（含 `test_c18_mirror_pair_no_drift`）保持绿，但 T008 改 `stage-prompts.md` 后直到 T038 才同步镜像，T010/T016/T034 仍不跑 c18，红窗口依旧。
  ```

- **Why it's a problem**: PD-06 requires pinned tests (incl. mirror parity) stay green, yet the package that edits source (PKG-A T008) precedes the serial mirror sync (PKG-F T038), so intermediate commits are mirror-inconsistent; analyze recorded it as deferred M (a3-F010).
- **Proposed fix**: sync the affected mirror inside the same package/task that edits a source file (or make mirror sync part of each write package's verification) so parity holds at every commit; if a deliberate window is kept, declare it in the contract as a temporary state.

### F6 — Clean-tree self-referential guard breaks pre-commit targeted re-measurement (scratch commit + second 160s run)

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/retention/closeout/20261222T183330Z-r20261222T154500Z-136a-136-sdd-loop-efficiency-review-repair-r1.md:22`；`tests/contract/test_driver_gate_batch_containment.py::test_b_the_working_tree_is_clean_under_the_six_source_roots`；`skills/external/sdd-loop-driver/references/efficiency-model.md:112`（TB-05）
- **Evidence** (verbatim quote):

  ```
  4. **clean-tree 测量披露**：首次定向复测在未提交工作树上运行时，自指守卫 `tests/contract/test_driver_gate_batch_containment.py::test_b_the_working_tree_is_clean_under_the_six_source_roots`（检查六个源根无未提交改动）因本次未提交的 `skills/` 源改动而红，造成 1 条非基线失败；为取得干净树读数，先对两处 `skills/external/...` 源改动做一次临时 scratch 提交、在干净源树上重测（即第 3 条读数）、随后 `git reset --soft HEAD~1` 撤销临时提交并保留改动，最终历史仅含 artifact commit `c292b0424` 与本 records commit（无额外提交、无历史改写、无 push）。
  ```

- **Why it's a problem**: the repair-stage targeted re-measurement (95 modules, ~160 s) is a pre-commit reading by design, yet the selection includes a self-referential clean-tree guard that turns red on the very uncommitted source edits the measurement is validating. The runner then reports a spurious non-baseline failure, forcing a temporary scratch commit + second 160 s run to obtain a clean-tree reading (and the disclosure still had to explain the reset). Any repair touching the six source roots pays this cost, and without the workaround the reading could be misread as a new failure.
- **Proposed fix**: state the clean-tree precondition in TB-05 / the review-repair procedure and make the precondition satisfiable without a scratch commit — e.g. run the targeted selection against a clean temp worktree/index snapshot, or declare the self-referential clean-tree guard as an excluded serial/pre-commit case while measuring uncommitted repair trees (measuring it after the artifact commit). Keep the exclusion declared in the selection record so the reading stays honest.

## 4. What Worked — Preserve (Brief)

- Round 1 的 blocking 根因被最小词面修复（保留 CB-10 标签与全部语义/守卫 needle），镜像同趟同步并 rc 0，独立单测复跑 rc 0；round-1 blocking 不再在 `code-review.md` 出现。
- 修复未削弱选择面：95 模块重测显式纳入 `tests/contract/test_declaration_facts.py` 并公开承认原 24 模块 GATE-1 的选择偏差（原读数保留为 dated record）；`comm -13` 独立复算为 0。
- WG-19 `write_isolation` 覆盖语义同步写入两个 owner（`decomposition-model.md:153` 与 070 `wp-gate.md:25`），源/镜像字节一致，测试无需改动。
- 载体一致性一次补齐：detail Status Tracking 7 行 + Last Updated + Latest Review，features.md 表头/136 行同趟；EAS 50 注记与 dated checklist 47 快照的边界清楚；SC-001 对基线红守卫的披露诚实。
- 修复回环对临时 scratch 提交与 `git reset --soft` 如实披露，无历史改写/no push；`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA`、closure-verdict、8/8 证据哈希复核均未漂移。
- 四段 + ARC 仍按固定顺序独立判读；代码段 `not-evaluated` 非结论按 owner 规则披露于两载体且不阻断，迁移四条件与迁移后 ARC 复跑均留证。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **Close-out regression selection template leg** — Target: `templates/commands/implement.md` / `skills/internal/implement-feature/SKILL.md` § Test runs. Change: require the implement close-out regression set to be derived from edited paths (grep each changed shipped path/token across `tests/`) and explicitly include shipped-text consumer guards such as `tests/contract/test_declaration_facts.py`; make the review-repair re-measurement selection follow the same derived rule. Source: F1. Expected impact: new text-induced guard failures are caught before review.

### 5.3 Automation / Script Improvements

- **targeted-set-v1 stem leg** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3 (implementation carrier) and `.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md` TB-05 (algorithm owner). Change: restrict the module-stem matching leg to executable suffixes (`.py`/`.sh`) or require the full repo-relative path for non-code documents. Source: F2. Expected impact: deterministic, small selections; no 625-module blow-up.
- **Clean-tree precondition in targeted measurement** — Target: `efficiency-model.md` §2.3 / `contracts/test-budget.md` TB-05 and the review-repair procedure. Change: document the clean-source-roots precondition and provide a no-scratch-commit route (temp worktree/index snapshot, or a declared pre-commit exclusion for the self-referential clean-tree guard with a post-commit recheck). Source: F6. Expected impact: repair re-measurement stops producing a spurious non-baseline failure and second 160 s run.

### 5.4 Workflow Improvements

- **Plan EAS / SC-008 handoff fold-in** — Target: `templates/plan-template.md` / plan audit checks. Change: plan-stage EAS and SC-008 allowed-delta audit should enumerate the 094 handoff-governance artifacts and closed wrap-up prefixes. Source: F3. Expected impact: no repair-r1 rebaseline for EAS omissions.
- **Close-out tree ordering** — Target: `skills/internal/implement-feature/SKILL.md` close-out step / T047 pattern. Change: close task rows before committing the candidate tree C; add a pre-commit zero-open-row guard. Source: F4. Expected impact: one close-out cycle, no reset --keep re-landing.
- **Per-package mirror sync** — Target: `engine`/implement-feature guidance for mirror parity. Change: sync the touched mirror in the same package/task as the source edit (or declare the red window explicitly). Source: F5. Expected impact: mirror-parity guard stays green at every commit.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | Derive close-out regression set from edited paths; add path-reference FIS leg; reuse for repair re-measurement | `skills/internal/implement-feature/SKILL.md` § Test runs / `templates/commands/implement.md` | F1 |
| P2 | Restrict targeted-set-v1 stem leg to executable suffixes | `efficiency-model.md` §2.3 / TB-05 | F2 |
| P2 | Document clean-tree precondition; no-scratch-commit re-measurement route | `efficiency-model.md` §2.3 / TB-05 + repair procedure | F6 |
| P2 | Fold handoff-governance artifacts into plan EAS/SC-008 | plan template / audit | F3 |
| P2 | Close task rows before candidate-tree C; add pre-commit open-row guard | implement-feature close-out | F4 |
| P2 | Sync mirror with source edit per package | implement-feature guidance | F5 |
| — | Carried code-segment suggestions (non-blocking): aggregate WG-19 pair findings for 3+ packages; narrow PD-04 adjacent-surface regexes | `wp-gate.py:1265` / `test_sdd_loop_driver_stage_prompt_discipline.py:255` | `code-review.md` |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 134 round-2 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. （round 1 原文已注明可用 `git show 09ce81102:...` 复原；外部状态脊路径带 `external` 标注。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings were raised in round 2; the P0 independent-validation pass is vacuously satisfied.** Round 1's two P0 findings (A1, I1) were closed and re-verified by deterministic readings quoted in §2.2 and §2.3 (independent test reruns, `comm -13` = 0, and re-measured verification evidence). The code segment uses its own six-level family and now has 0 blocking / 0 important entries.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
