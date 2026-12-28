# Specification-Driven Development (SDD) Process Review Report: 140-legacy-cleanup-boundaries（Legacy Cleanup Boundaries / 遗留清理边界补齐）

REVIEW_BASE=7db93c5ac47363cfe678ca68d304f549d6929c8c
REVIEW_HEAD=ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的确定性产出；评审区间 `REVIEW_BASE=7db93c5ac47363cfe678ca68d304f549d6929c8c`（checkpoint 06 / implement 前）→ `REVIEW_HEAD=ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263`（implement pkg1..pkg6 + U4 记录），67 changed files（+22341 / -145）。
>
> **评审主体**: 四段与 ARC 的检测/核验委派给独立于 requirements→clarify→plan→tasks→checklist→analyze→implement 各阶段执行体的 fresh-context 只读评审席（`SDD Review Executor` 席因 `Model 'auto' is unavailable` 未启动，改用 `general-purpose` fresh-context 只读席成功执行）；本报告由 `/speckit.review` 评审执行者（review 阶段独立 fork 进程）汇总并落盘。P0 若有，须经独立 P0 验证席复核；本次无新 P0 finding。
>
> **本评审结论：PASS（通过）。** 四段判决分列：过程段 `pass`（P0 0 / P1 2 / P2 4）；制品段 `pass`（11/11 覆盖；P0 0 / P1 2 / P2 7）；实现段 `pass`（P0 0 / P1 0 / P2 2；定向 22 模块新失败 0；smoke rc 0；outside 0）；代码段 `not-evaluated` gate=`allow`（receipt 67/15/52/0；blocking 0 / important 1 已回应 / suggestion 3 / nitpick 3 / question 1 / praise 3；非结论披露且不阻断）。ARC 迁移前 `accept` / `agree`（`claimed=Implemented`，`final_path` pass 7 / blocked 0 / deferred 0 / partial 0 / fail 0 / unknown 0 / total 7）→ 四条件全真 → 两载体 `Implemented → Ready for Review` executed（`Total Features` 134 不变）→ 迁移后 ARC `accept` / `agree`（`claimed=Ready for Review`）。两套严重度家族不折算、不映射。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 140 |
| Requirement Key | `140-legacy-cleanup-boundaries` |
| Requirement Name | Legacy Cleanup Boundaries（遗留清理边界补齐） |
| Related Feature | Feature 140 Legacy Cleanup Boundaries（遗留清理边界补齐） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains ae99fc9da` 为空；分支无 upstream，未 push。以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `140-legacy-cleanup-boundaries` |
| Commit SHA | `ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263`（short `ae99fc9da`，REVIEW_HEAD；REVIEW_BASE `7db93c5ac47363cfe678ca68d304f549d6929c8c` / short `7db93c5ac`） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/140-legacy-cleanup-boundaries` |
| Review Date | 2026-12-25 |
| Reviewer (Agent) | Qoder SDD review executor（review 阶段独立 fork 进程；四段/ARC 检测委派 fresh-context 只读评审席） |
| Environment | Linux x86_64（5.10.134-15.2.al8.x86_64）；bash；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）；spec-kit 版本 0.0.22 |
| spec-kit Source Snapshot | 本仓 @ `ae99fc9da`（未推送） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 413 | `.specify/specs/140-legacy-cleanup-boundaries/requirements.md` | 24 FR / 10 SC（final 7 / supporting 3）/ 6 user stories / Clarifications 5 Q/A / RS-001…RS-004 / EP-001…EP-006；`**Input**` 100 chars / 202 bytes / SHA-256 `94348a69…f1aaf` 逐字；§ 清理边界模型为闭集唯一声明 owner |
| plan.md | 434 | `.specify/specs/140-legacy-cleanup-boundaries/plan.md` | 26 行 Constitution Check 全 Pass / Decision Tensions T-001…T-006 / EAS 18 成员 / Fact Impact Sweep F-1…F-12（3 unique paths / 8 fact classes）/ Mirror Obligations / SC Acceptance Coverage |
| research.md | 167 | `.specify/specs/140-legacy-cleanup-boundaries/research.md` | M-01…M-16 实测 + R-01…R-12 裁决 |
| data-model.md | 229 | `.specify/specs/140-legacy-cleanup-boundaries/data-model.md` | 12 实体 E-01…E-12 / 16 不变量 I-01…I-16 / 20 校验规则 V-01…V-20 |
| contracts/ ×3 | 21 / 22 / 17 | `.specify/specs/140-legacy-cleanup-boundaries/contracts/` | 36 条款：`legacy-candidate-boundaries` C-01…C-13 / `legacy-disposal-and-prune` C-14…C-27 / `legacy-guards-and-sync` C-28…C-36 |
| quickstart.md | 146 | `.specify/specs/140-legacy-cleanup-boundaries/quickstart.md` | S-1…S-10 验证场景（route (a)/(b) 逐例前提与契约钉） |
| feature-ref.md | 134 | `.specify/specs/140-legacy-cleanup-boundaries/feature-ref.md` | 绑定/交付落点/镜像/FR→条款 24 行/SC→证据 10 行/overlap 28 行裁决/scope closure |
| tasks.md | 335 | `.specify/specs/140-legacy-cleanup-boundaries/tasks.md` | 56 任务行全 `[X]`（0 open / 0 deferred）/ Tests Mode ON / Plan-Derived Coverage 21 行 / GATE-1…GATE-7 / DoD-1…DoD-12；`**DoD Status**: pending`（见制品段 A7） |
| verification.md | 136 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | SC-001…SC-010 状态行与证据 / smoke 记录 / 三块 red-run 记录 / RS-001+RS-003 joint acceptance / GATE-1…GATE-7 读数 / 收口后包含性读数；缺模板基线/证据记录/声明分支追溯段（见制品段 A1…A3） |
| checklists/ ×2 | 44 / 107 | `.specify/specs/140-legacy-cleanup-boundaries/checklists/` | `requirements.md`（历史验证稿）+ dated `requirements-quality-2026-12-25.md`（60 CHK CHK001…CHK060，traceable 60/60） |
| checkpoints | 7 files | `.specify/specs/140-legacy-cleanup-boundaries/checkpoints/` | 01-requirements … 07-implement |
| analyze-reports | 7 rounds | `.specify/specs/140-legacy-cleanup-boundaries/analyze-reports/` | round-01..07 各四件（digest / findings / report / round）；最终 round-07 ledger 93 行 = 33 fixed / 59 open / 1 rejected，open C/H=0；最终 checker 记录 status=ok（见制品段 A9 的 REVIEW_HEAD 复跑 stale） |
| notes/ | 39 / 141 / 24 | `.specify/specs/140-legacy-cleanup-boundaries/notes/` | pre-change-measurements（T001 E2 baseline 291 failed / 12019 passed / 4 skipped）/ quickstart-run（S-1…S-10）/ red-first-evidence（三块红跑） |
| test-evidence | 111 files | `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/` | 阶段证据：closure-verdict(+rerun)/implement-gates/scope-closure/dated-readonly/containment-claims/mutation-drill/pinned-test-set/four-kinds-nonregression/idempotence/failure-semantics/manifest-lifecycle/obsolete-kinds/user-zero-touch/us1…us5 guard 等 + `stage-evidence-index.md`（CLOSURE_READING_* 身份行） |
| baseline-failed.txt | 291 | `.specify/specs/140-legacy-cleanup-boundaries/baseline-failed.txt` | implement T001 E2 冻结失败名基线（sha256 `2c9800a1…3ee00`） |
| src/specify_cli/__init__.py | 7173（+482/-71） | `src/specify_cli/__init__.py` | `OBSOLETE-ASSET-REGISTRY` 常量组 / 三类新候选谓词与优先级 / 祖先安全谓词 / 全局 D 集 prune / ignore 摘要族与指令别名字节门控 / 同源决策与 manifest 生命周期 / init summary 线程化 |
| new guard ×2 | 1597 / 522 | `tests/contract/test_legacy_cleanup_boundaries_contract.py` · `tests/contract/test_legacy_cleanup_single_source_guard_contract.py` | 12 行为守卫节点 + 3 单源守卫节点（含临时副本变异演练）；无 skip/xfail |
| re-pinned contract | 794（+117/-14） | `tests/contract/test_legacy_asset_cleanup_contract.py` | 重钉既有 legacy 契约测试（kind 7 / reason 5 / prune 断言 / 非真实前缀反例）；11 节点 |
| test fixture | 734（+338） | `tests/fixtures/ai_tools_support.py` | 新夹具 helper 与历史摘要/名册常量（受保护常量字节不变，删除行 0） |
| migrate doc | 114（+16） | `docs/reference/commands/migrate.md` | Legacy cleanup boundaries 节：七 kind、prune 边界、`legacy-preserved` notes、138 FR-005 取代边界；既有 faces 保留 |
| Lifecycle carriers | — | `.specify/features.md`（140 行）· `.specify/features/140-legacy-cleanup-boundaries.md`（88 行） | 评审起点一致 `Implemented`（`Total Features` 134；138/139/114 Ready for Review）；PASS 后同趟 `Implemented → Ready for Review` |
| Review outputs | — | `.specify/specs/140-legacy-cleanup-boundaries/review.md` · `code-review.md` · `test-evidence/review-*` · `review.jsonl` | 本报告 + 代码段记录（receipt 逐文件裁决与 gate 判决）+ ARC/定向测试/镜像/接口/范围证据 |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | requirements | `d721c8f1b`（规格+证据）+ `9a04577d8`（Wrap-up records）；checkpoint 01（`8e67f49cf`）；24 FR / 10 SC；Input 100/202/sha `94348a69…`；validate-requirements 0/0；flow-class execution / - / declaration；pre-analyze pass；decomposition proceed；overlap clear | 否 |
| 2 | clarify | `b1c7dca96` + `74621f3a1`；checkpoint 02（`c7704120d`）；`## Clarifications` 5 条 Q/A（symlink 词法/目录 symlink 不下降、manifest 优先与五值 reason、prune 输入 S/深度降序/失败停止、ignore 族不跨族/别名字节门控/skills 保留、单源 owner 与通道复用）；Input 仍逐字 100/202/sha | 否 |
| 3 | plan | `2b81f3339` + `70da88256`；checkpoint 03（`d1f2aab7e`）；plan / research / data-model / 3 contracts C-01…C-36 / quickstart / feature-ref；两载体 Draft→Planned；同作者审计 A/B 双 fresh-context 只读子代理（24 行全部修复）；overlap 28 条逐条裁决（feature-ref §7）；validate-decision-tensions 6 records 0/0；sync-mirrors rc0 | 否（设计内审计回环，已披露） |
| 4 | tasks | `b549be420`；checkpoint 04（`167003a9a`）；56 任务（Setup 5 / Foundational 5 / US1 6 / US2 6 / US3 7 / US4 10 / US5 7 / US6 4 / Polish 6）；Tests Mode ON；36 条款 `[green:]` 认领（13/14/9，零重复、行序递增）；coverage-baseline 787 行冻结（base-sha `d1f2aab7efc6`）；PLAN-EDIT none | 否 |
| 5 | checklist | `0dff626ee`；checkpoint 05（`f99c59a3e`）；`checklists/requirements-quality-2026-12-25.md` 60 CHK / 8 组 / traceable 1.0 / 24-24 FR / 10-10 SC；历史 `checklists/requirements.md` 未动 | 否 |
| 6 | analyze round-01…07 + 7 repairs | `d167f945a` … `db6ce3555`（round 报告/ledger）、`f694cd411` / `4c9563d4a` / `ba9fe75f7` / `08b7f200f` / `2526159ec` / `f695ea880` / `945dc8421`（7 次 repair）→ finalize `27b6d3f1b` + U4 `7db93c5ac`（checkpoint 06）；7 轮 ledger 24→35→53→58→71→82→93 行；round-07 33 fixed / 59 open MEDIUM·LOW / 1 rejected，open C/H=0；checker round-01..07 记录 status=ok | 是 — 过程偏差 F1（plan-owned 语义改动全标 declared minor，无 committed audit 读数）、F2（round-02/digest.json 被后续轮原地重锚，违 retention）、F3（tasks 中 repair 轮次字面量停在 r1/r2）、F5（checkpoint 06 digest counts 转写错位） |
| 7 | implement pkg1（T001–T010） | `a2deb17c4` / `0a857f5ec` / `86887be8c`；E2 baseline `--full`（唯一一次）：291 failed / 12019 passed / 4 skipped，rc1（`baseline-failed.txt` sha `2c9800a1…`）；`tests/fixtures/ai_tools_support.py` + 新守卫两文件 + 重钉 legacy 契约 + 红跑三块（T007 11 failed / T008 3 / T009 7，均 exit 1，raw capture 28849 / 7654 / 13315 bytes） | 否（预算单槽位遵守） |
| 8 | implement pkg2（T011–T022） | `31ff86c6b` / `db999a7b5`；`src/specify_cli/__init__.py`：`OBSOLETE-ASSET-REGISTRY` 常量组（kind 7 / reason 5 / roster 28 / layouts 3 / ignore 2×2 / alias 4 / product roots 3）、三类新候选与优先级、祖先安全谓词；US1/US2 守卫证据 | 否 |
| 9 | implement pkg3（T023–T029） | `bae3c4484` / `6da25b196`；共享 `_prune_legacy_empty_ancestors`（全局 D 深度降序、每目录一次、rmdir 失败跳过）、prune 排除与用户内容零触碰；US3 守卫证据 | 否 |
| 10 | implement pkg4（T030–T039） | `874de6121` / `1e86ed31e`；同源决策/并集去重/dry-run 零写入/archive-first/幂等/保留项上报；既有回归批 7 文件 94 passed exit 0；四类既有 kind 非回归；138 FR-005 取代边界；用户内容零触碰 | 否 |
| 11 | implement pkg5（T040–T050） | `8e01bb3f2` / `ad9417964`；`docs/reference/commands/migrate.md` +16 行；单源守卫 3/3 + 临时副本变异演练（red→green，源文件 sha 不变）；containment claims / pinned-test-set / dated-readonly / test-obligation / non-goals 证据 | 否 |
| 12 | implement pkg6 T051–T055 | `cadd7316b`；quickstart S-1…S-10（S-10 teardown residual 0）；verification.md SC-001…SC-010 全 pass + smoke 记录；GATE-1…GATE-6 读数（定向 26 passed / 回归 94 passed；mirrors/regen rc0；56/56 closed；red-run 完整；gitignore classify denied 0） | 否（GATE-1 locale caveat 记为 F4） |
| 13 | 收口硬门与 close-out | 候选树 C `38eb8139a`（56 `[X]`、两载体 Planned、clean tree）→ `closure-verdict.json`：exit 0、verdict=accept、claimed_status=Planned、reasons=[]、waived=[]、final_path pass 7/7 total 7、tasks closed 56 open 0、completion_conditions 全 true → 单一 close-out commit `40e2b54ee`（first parent == CLOSURE_READING_COMMIT `38eb8139a`；两载体同趟 `Planned → Implemented`；Total Features 134）→ 收口后独立复跑 `closure-verdict-rerun.json`：accept / Implemented → `5ae80ce73` 追加收口后包含性读数（outside 0）→ checkpoint 07 `ae99fc9da` | 否（fail-closed 链完整） |
| 14 | review（本次） | REVIEW_BASE `7db93c5ac` → REVIEW_HEAD `ae99fc9da`（67 changed files，+22341 / -145）；四段检测与 ARC 委派 fresh-context 只读席（首次 `SDD Review Executor` 席 `Model 'auto' is unavailable`，改 `general-purpose` fresh-context 席）；定向 22 模块 `--workers 4` → 6 failed / 296 passed / 1 skipped，6 名全 ∈ 基线 291 名，`comm -13` = 0 新失败；新守卫 15 passed；smoke 复跑 12 passed rc0；代码段 non-interactive 路径（base→triage=run→start→note→receipt→report→capture）；ARC 迁移前 accept/agree（final_path 7/7）→ 四条件全真 → 两载体 `Implemented → Ready for Review` executed → 迁移后 ARC accept/agree（claimed=Ready for Review） | 否（披露：fresh-context 席首次派发失败后重试成功） |

**已知过程披露（非新缺陷，复核属实）**：
- 基线既有失败 291 名冻结于 `baseline-failed.txt`；implement 仅 T001 执行一次 `--full`，其余为定向测试与 quickstart 实测；无第二 `--full`。
- implement 六包串行（pkg1..pkg6；`write-conflict`；requested=24 / effective=1）；每包 commit + 证据齐；plan-owned 制品相对 `945dc8421` 在 implement 中零改动。
- implement 阶段无独立 `implement.jsonl`；E3 与门证据落在 `implement-gates.txt` / `verification.md` / `stage-evidence-index.md` 等（按 tasks T048 口径），checkpoint 07 已披露。
- 主仓 `.specify/trigger/index.json` 存在一条时间戳漂移（非本特性功能改动，U6 前恢复，不计入 review 缺陷）。
- analyze 7 轮收敛（round-01..07）、7 次 repair、round-07 ledger 93 行 = 33 fixed / 59 open / 1 rejected、open C/H=0；每轮 C/H 经 fresh-context 只读验证器确认（含 1 reject a2-01、1 downgrade a3-01、2 次 folded confirmed HIGH）。
- 既有设计裁决（复核实现一致，不重提为缺陷）：kind 闭集 7、reason 闭集 5、28-slug 名册来源 `.specify/agents/templates/*.agent.md` 全历史、`.claudeignore`/`.copilotignore` 各两版退役摘要（摘要族不跨族）、四条指令别名普通文件字节门控、skills 非 symlink 保留、目录 symlink 优先不下探且其前缀 manifest 条目零处置（stale 清理跳过）、祖先路径段必须真实目录、空目录全局去重祖先集合 D 深度降序每目录评估一次且 `rmdir` 失败仅跳过该目录、幂等与保留非法键时 migrate apply outcome blocked exit3、单一决策函数/init+migrate 同源/archive-first、用户内容与 `.qoder/`/`.dsh/` 零触碰。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 4 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 13 | Quality-of-life. Compounding gains across many specs. |

P0 = 0；P1 = 过程段 2（F1–F2）+ 制品段 2（A1–A2）；P2 = 过程段 4（F3–F6）+ 制品段 7（A3–A9）+ 实现段 2（I1–I2）。四段发现保持分列、不折算、不合并；代码段另用其自己的六级家族（见 `code-review.md` 与 §2.1），不进入本表。

| Category | Count |
|----------|------:|
| Template | 1 |
| Command Prompt | 0 |
| Automation / Scripts | 3 |
| Workflow | 1 |
| Documentation | 1 |

（分类计数只统计过程段 F1–F6：Template 1（F6）、Automation / Scripts 3（F2、F3、F4）、Workflow 1（F1）、Documentation 1（F5）。）

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `7db93c5ac47363cfe678ca68d304f549d6929c8c` | `git-delta-review.sh base --spec .specify/specs/140-legacy-cleanup-boundaries --since 7db93c5ac… --head ae99fc9da…`（`review-base.txt`） |
| Head commit | `ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263` | 派发 `REVIEW_HEAD`（运行开始固定） |
| Base source | `explicit` | `base` 子命令输出（`review-base.txt`） |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `67` / `15` / `52` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`review-receipt-output.txt`；不重算） |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`、`gap_files=0`、`skipped_files=52`（>0 → `not-evaluated`；skips 不计覆盖信用，gap 0；无 blocking → 非结论、已披露且不阻断） |
| Gate verdict | `allow` | `report --summary --file .specify/specs/140-legacy-cleanup-boundaries/code-review.md`：blocking 0 / important 1 / suggestion 3 / nitpick 3 / question 1 / praise 3；`gate=allow`，退出 0（`review-report-output.txt` / `review-report-json.txt`） |
| Reason, when one applies | `not-evaluated`：52 个机器生成的原始捕获/冻结名单/机器记录以法定理由 `generated` 跳过（`.specify/exec-quant/records/*` 1、`.specify/feedback/*` 1、`.specify/retention/closeout/*` 1、`.specify/session/*` 1、`baseline-failed.txt` 1、`test-evidence/*.txt` 45、`test-evidence/*.json` 2）；其余 15 个实质文档、证据、记录与代码文件逐文件判读；`triage=run`（67 changed files，5 code paths，`review-triage.txt`）；`capture: skipped hat=framework basis=root owns framework source directories (templates/skills/shared/scripts/src/specify_cli); owner=.specify/shared/definitions/dogfooding-definitions.md § 2.1; triage=run`（`review-capture-output.txt`）；1 条 `important` 已在 `code-review.md` § Important — responses 逐条回应（非阻断） | 回执逐文件裁决；`review-triage.txt`；`review-capture-output.txt`；`review-receipt-output.txt` |
| Uncommitted scope | > **未提交范围（未评审）**: 24 个未提交路径未计入本次评审对象（.specify/specs/140-legacy-cleanup-boundaries/review.md, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-analyze-recheck.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-arc-output.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-arc-premigration.json, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-base.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-changed-paths.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-closure-chain.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-code-start.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-mirror-delta.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-mirrors.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-new-failures.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-new-guard.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-receipt-output.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-scope-check.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-script-interface.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-selected-paths.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-selection.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-smoke.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-stage-gates.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted-failed.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted.rc, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-triage.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review.jsonl）；本回执不对该范围给出任何结论。回执之后写出的评审产物（`review-report-output.txt`、`review-report-json.txt`、`review-capture-output.txt`、`review-arc-postmigration.json`、`review-arc-postmigration-output.txt`、本报告、Wrap-up 记录与 close-out receipt）同属本次评审产物，位于 base..head 之外，已披露、不据此下结论 | 回执 `uncommitted_scope=24`；同一句在 `code-review.md` |
| Record | `.specify/specs/140-legacy-cleanup-boundaries/code-review.md` | 非交互路径（base/triage/start/note×11/receipt/report/capture） |
| Archive | `none` | 首次记录（`review-code-start.txt`：`archive=none`） |

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 11 members = standard spec-stage set ∪ `plan.md` § Expected Artifact Set `standard-spec-stage` 10（`requirements.md`, `plan.md`, `tasks.md`, `verification.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `contracts/legacy-candidate-boundaries.contract.md`, `contracts/legacy-disposal-and-prune.contract.md`, `contracts/legacy-guards-and-sync.contract.md`） | `plan.md` § Project Structure / § Expected Artifact Set（`standard-spec-stage` 10 成员；`contracts/` 展开 3 文件 + stage-rule `requirements.md`）；支持性产物（requirements、2 checklist、analyze-reports、checkpoints、test-evidence、notes）另作一致性核对 |
| Coverage line | `11 / 11` — missing: none | 全部 11 成员存在；支持性产物 111 test-evidence / 7 analyze rounds / 7 checkpoints / 3 notes 存在且非空 |
| Missing members | none | — |
| Segment verdict | `pass` | 五维（完整性 / 内部一致 / 追溯 / 依赖与前提归属 / 验收诚实）核心成立；P0 0 / P1 2 / P2 7（模板段缺失与指针/转写缺陷为跟进修复项，不阻断） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 10 | n/a — anchor line for a whole-section omission（section absent; insertion point before `## Success Criteria`） | `# -- Declared-branch traceability reading` 槽位（`declared_branch_counts=`、`declared_branch_untraceable=`、`declared_branch_inventory=`）缺失；`implement-feature` Step 8 要求该读数落入 `verification.md`，且零新分支 MUST 原地读作 `declared=0 traced=0 untraceable=0`，绝不缺槽；`tasks.md` § Completion Gate 也缺该声明分支项。修法：在 `verification.md` 补三槽位并在 `tasks.md` § Completion Gate 增该项。 |
| P1 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 10 | n/a — anchor line for a whole-section omission（first `SC-001_status=pass` is line 15） | 模板 `# -- Evidence records` 段（`sample_id` / `evidence_path` / `evidence_sha256` / `verdict`）缺失，而文件有 10 条 `SC-NNN_status=pass`（lines 15, 22, 29, 36, 43, 50, 57, 64, 71, 78）；模板与 063 FR-021/C-26/C-28 规定「没有证据行的 `pass` MUST 被视为 unverified」，`gate-implement-evidence-binding` 无行可绑。修法：为每个 `pass` 声明补四键证据行（仓库相对归档路径 + 字节 SHA-256）并记录绑定门读数。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 7 | none | 第 7 行仅有散文 `**Baseline**:` 行，缺 implement Step 0 / 模板的 `# -- Baseline` 槽位（`baseline_commit=`、`baseline_date=`、`baseline_branch=`、`baseline_tree_clean=`）；implement-start HEAD `7db93c5ac` 只见于 `notes/pre-change-measurements.md`。修法：补基线块（`baseline_commit=7db93c5ac…`、date、branch、clean）。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 24, 59 | none | `SC-002_note` / `SC-007_note` 把 `test-evidence/single-source-guard-check.txt` 列为「单源守卫 3/3 pass」证据，但该文件记录的是红跑（`1 failed, 2 passed`、`# exit_code: 1`，pkg2 12:03:29Z）；现行绿读数在 `us5-guard-check.txt`（26 passed exit 0）与 `mutation-drill.txt`（3 passed exit_code=0），`us4-guard-check.txt` 已如实披露早先失败。修法：改指绿读数或将旧文件显式标为 dated pre-fix 读数。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 79 | none | `SC-010_value` 引用 `analyze-repair-r4-roster-source-recheck.txt` 时缺 `test-evidence/` 前缀，该相对路径在规格根不存在（实际文件在 `test-evidence/`；`SC-010_note` 第 80 行拼写正确）。修法：补齐前缀。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 124 | none | GATE-7 引 `claimed_status=Implemented`（`claimed_status_source=.specify/features.md`），但 `closure-verdict-rerun.json` 的该字段是 worktree 绝对路径 `…/140-legacy-cleanup-boundaries/.specify/features.md`，非逐字。修法：逐字引用载荷或写作 `<worktree>/.specify/features.md`。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/tasks.md` | 32 | none | `**DoD Status**: pending` 在 DoD-1…DoD-12 与 GATE-1…GATE-7 全部满足后已陈旧（tasks 模板在全部 DoD 满足时翻 `green`）。修法：更新该行（纯记账，不影响收口/RFR）。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | 124, 136 | none | GATE-7 与 Recorded bounds 写 `git rev-parse HEAD^` = `38eb8139a…`；在 REVIEW_HEAD `HEAD^` 是 `5ae80ce73`，可复现命令应写 `git rev-parse 40e2b54ee^`（其值等于 `38eb8139a…` 仍成立）。修法：改写命令字面。 |
| P2 | `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/analyze-report-check.txt` | 13 | none | 记录 `all_rounds_ok: yes` 为 analyze finalize（`27b6d3f1b`）时的 dated 读数；在 REVIEW_HEAD 复跑 `analyze-report-check.py --round 02..07` 均 fail（`fixed-not-closed` stale：C-06、I-14、I-15），因 implement 把 digest locus 所在 `tasks.md:97/197/226` 从 `[ ]` 改为 `[X]`（`review-analyze-recheck.txt`）；记录本身对 analyze 树属实，但不再于 REVIEW_HEAD 复现。修法：将 checker 输出标注为 finalize dated 读数并说明可变 checkbox 行会致 digest stale，或 digest 归一化 checkbox 状态。 |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `7db93c5ac47363cfe678ca68d304f549d6929c8c` | `git-delta-review.sh base --spec .specify/specs/140-legacy-cleanup-boundaries --since 7db93c5ac… --head ae99fc9da…`（`review-base.txt`） |
| Head commit | `ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263` | 派发 `REVIEW_HEAD`（运行开始固定） |
| Base source | `explicit` | `base` 子命令输出（`review-base.txt`） |
| Smoke command | `PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py --serial` | `verification.md` § Smoke record（逐字） |
| Smoke exit code | `0`（记录值 `smoke_exit_code=0`；评审独立复跑 `review-smoke.txt`：exit 0、`12 passed in 27.30s`） | `review-smoke.txt`；`verification.md:84-86` |
| Smoke evidence path | `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/smoke-run.txt`（存在，1221 bytes，非空） | `test -s`；`review-smoke.txt` |
| Scope and regression verdict | scope **pass**：delta 67 路径全部落入声明类别（spec 子树 55 + 两载体 2 + 6 EAS 交付成员 + 4 implement run_id wrap-up 记录）；`outside 0`；以 base `4867a11a5` 复算 200 路径全部在允许差异集内（`review-scope-check.txt`）；历史 dated 路径 diff 0（138 requirements 0、非 140 spec 0、archive/history/knowledge 0）；镜像 6 pairs + 6 projections rc 0 且 delta 零镜像文件；plan-owned 制品相对 `945dc8421` 零改动；`40e2b54ee^ == 38eb8139a == CLOSURE_READING_COMMIT`，payload 未被覆写，rerun accept/Implemented，两载体 Implemented，`Total Features` 134（138/139/114 Ready for Review）。regression **pass**：定向 22 模块 `--workers 4` rc1 → 6 failed / 296 passed / 1 skipped（`review-targeted.txt`）；6 名全 ∈ 冻结基线 291 名，`LC_ALL=C comm -13`（双侧排序）0 新失败（`review-new-failures.txt` 0 bytes）；新守卫两文件 15 passed；smoke 12 passed；未跑 `--full`。correctness **pass**：36 条款逐条可追溯，34/36 完全符合；2 处窄边界/竞态 P2（I1/I2）见下表；SC-001…SC-010 全 pass；`final_path` 引用见 §2.4。 | `review-base.txt`/`review-triage.txt`/`review-scope-check.txt`/`review-targeted*.txt`/`review-new-failures.txt`/`review-new-guard.txt`/`review-smoke.txt`；`verification.md`；`stage-evidence-index.md`；`review-closure-chain.txt` |
| Segment verdict | `pass` | 三判断（correctness / scope / regression）成立；P0 0 / P1 0 / P2 2 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P2 | `src/specify_cli/__init__.py` | 2900 | none | `_prune_legacy_empty_ancestors` 建 D 时应用 `_ancestors_are_real_dirs`（line 2894），但评估循环（lines 2900–2908）在 `lstat`/`rmdir` 前未再次应用；C-17/FR-013 要求「D 生成与评估 MUST 应用」全局祖先路径安全谓词（data-model E-07 伪代码在循环内检查）。竞态缺口：D 生成后插入的祖先 symlink 会被 `lstat`/`rmdir` 穿越。修法：评估循环先 `if not _ancestors_are_real_dirs(project_path, rel): continue`。 |
| P2 | `src/specify_cli/__init__.py` | 2843 | none | `_prune_stale_legacy_render_manifest` 的非法 manifest 键分支（lines 2843–2859）未检查 `_under_dir_symlink_prefix(lexical_rel)`；同轮 unlink 目录 symlink 候选前缀后，其下词法目标已不存在的非法键（如 `.claude//agents/missing.md`）会被删除，而 C-27/FR-015/V-16 要求目录 symlink 前缀下 manifest 条目零处置（无论链接保留或已 unlink 致前缀不存在/非真实目录）。修法：非法键分支先保留归一化目标落在 `dir_prefixes` 下的条目，再应用 C-27(b) 既有路径规则。 |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Ready for Review`（迁移后；迁移前 `Implemented`，两载体一致） | `closure-acceptance-check.py` 读数（`review-arc-premigration.json` / `review-arc-postmigration.json`） |
| `final_path` record, copied verbatim (7/7) | pass **7** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **7** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo . --feature-detail .specify/features/140-legacy-cleanup-boundaries.md --json`（迁移前/后两读数；均 exit 0，final_path 记录相同） |
| Comparison verdict | `agree`（迁移前：`accept` vs `Implemented`；迁移后：`accept` vs `Ready for Review`） | 检查器 `verdict=accept` 与 claim 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`reasons=[]`、`waived=[]`、`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 56 closed / 0 deferred / 0 in_progress / 0 open；`smoke` 记录 1 条（command / exit_code `"0"` / evidence_exists true）；`flow_class=execution`。`final` 路径 7 条 = SC-001…SC-007（全 `pass`）；SC-008…SC-010 为 supporting（全 `pass`，不进入 final 路径）。ARC/DoD 核验席复核 SC-001…SC-010 全部 67 处证据路径存在且非空、red-run 三块与 raw capture 一致、GATE-1…GATE-7 有证据支撑；另报 2 个非阻断 P2 卫生项已并入制品段（A7 `tasks.md:32` DoD Status pending；A8 `verification.md:124/136` `HEAD^` 字面）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无 `[ ]`/`[>]` 任务行（56 `[X]` / 0 open；无 `[~]`）**成立**；(b) 评审两记录与证据在盘（本文件 + `code-review.md` + `test-evidence/review-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目（0 blocking，`gate=allow`）**成立**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（7/7 `pass`，无 waive）**成立**。四条件全真且 ARC `accept`/`agree` → 按 brief **迁移 executed**：同趟翻转两载体 `Implemented → Ready for Review`（`.specify/features.md` 140 行 + `.specify/features/140-legacy-cleanup-boundaries.md`，`Total Features` 保持 134），迁移后复跑 ARC 写入 `test-evidence/review-arc-postmigration.json`（`claimed=Ready for Review` → `agree`）。

## 3. Findings (Process segment — problems & improvement targets)

> 问题优先：以下仅列过程/工具链摩擦与改进目标；判断对象为产出本特性的 SDD 过程，不是特性业务内容或代码。P0 = 0；无 P0 验证义务。

### F1 — Plan-constraint “minor” 分类吸收了语义契约改动，且无可核验的 committed audit 读数

- **Severity**: P1
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:196-197`（镜像 `.specify/skills/sdd-loop-driver/references/efficiency-model.md:196-197`；佐证 `.specify/specs/140-legacy-cleanup-boundaries/checkpoints/06-analyze.md:6`）
- **Evidence** (verbatim quote):

  ```
  - **小修**：错别字/措辞、断链/引用修复、格式、行级一致性；不改变范围、架构方向、数据模型语义、契约语义、FR/SC 内容或任务分解范围。
  - **实质改动**：改变上述任一项、引入新能力/安全面，或多处小修累积后按**最终 diff** 改变语义。分类 MUST 按最终累计差异判定，MUST NOT 按单次编辑的措辞规避。
  ```
  Repair commits touched normative contract/FR semantics: `08b7f200f`（`FR-012 prune MAY/MUST → MUST`、名册来源、C-04 词法统一）与 `945dc8421`（10 files changed incl `contracts/`、`requirements.md`、`plan.md`、`data-model.md`、`tasks.md`；FR-003 carve-out、reason 表排除、幂等 blocked 语义）；状态脊每轮记「PLAN-EDIT 全 declared minor（6–8 个 plan-owned）」，但特性树内无 `audit-plan-changes.py` 输出或 `PLAN-EDIT:` 声明文件（`git ls-tree -r HEAD` 无命中）。

- **Why it's a problem**: §3.5 要求语义/实质性 plan-owned 改动走完整 plan 重审或四要素上送；repair 轮实际改了规范性条款语义却被自标 `minor`，且无 committed audit 读数使分类不可复核，等于该护栏可被重复「minor」绕过。
- **Proposed fix**: 在 `efficiency-model.md` §3.2 加入机器可判定的 non-minor 规则（触及 `contracts/*.md` 条款行、FR/SC 定义、MUST/MUST NOT、exit-code/status 语义任一即 substantive），由 `audit-plan-changes.py` 输出该分类，并要求在 U4 前把 audit 输出与声明行提交到 `test-evidence/`。

### F2 — Repair 重锚原地改写了不可变的 prior-round digest

- **Severity**: P1
- **Category**: Automation
- **Location**: `shared/definitions/analyze-report-definitions.md:49`（镜像 `.specify/shared/definitions/analyze-report-definitions.md:49`；`:135`；佐证 `.specify/specs/140-legacy-cleanup-boundaries/analyze-reports/round-02/digest.json`）
- **Evidence** (verbatim quote):

  ```
  - **保留（retention）**: 既有 `round-NN/` 目录 MUST NOT 被覆盖、修改或删除；无自动清理上限；每轮记录永久（permanent）按路径/轮次可检索。
  ```
  Commit `188c242cf`（subject 尾 `+ re-anchor round-02 digests`）改写 `round-02/digest.json`（`12 +-`，6 insertions/6 deletions），重写 `I-12`/`I-13`/`I-15` 的 `after_text` 与 `sha256`（`1f4e83d5…`→`1838ba62…`、`a82c7949…`→`75f1fe41…`、`0873f77c…`→`6b21cf31…`）；`checkpoints/06-analyze.md:11` 仅记 `I-12/I-15`（漏 `I-13`）。

- **Why it's a problem**: 已提交 round 目录被标为永久不可变；后续轮原地编辑 `round-02/digest.json` 摧毁原始闭合证据，与 §1/§11/§12 的「重锚应作为当前轮 `supplied` 新条目 + 更新 `digest_authority`」路径相悖。
- **Proposed fix**: 在 `analyze-report-check.py` 强制已持久化 round 目录不可变（记录/复核 manifest 哈希），重锚只走当前轮 `supplied` 条目；提供 repair-time helper 对既有 `round-NN/` 写入直接拒绝。

### F3 — Repair 轮次字面量写入 tasks 后过期并一路 open

- **Severity**: P2
- **Category**: Automation
- **Location**: `.specify/specs/140-legacy-cleanup-boundaries/tasks.md:98-99`；`.specify/specs/140-legacy-cleanup-boundaries/analyze-reports/round-07/findings.jsonl`（I-38）
- **Evidence** (verbatim quote):

  ```
  tasks.md:98: ... any prior analyze repair edits (r1/r2) are committed before T001 ...
  tasks.md:99: ... analyze repair-r1/r2 plan-owned edits are committed before T001 with PLAN-EDIT declarations ...
  ```
  Round-07 I-38（MEDIUM, open carried）记 repair-r3 `ba9fe75f7` 同样在 T001 前改动 plan-owned 文件，该指引遗漏 r3；`test-evidence/tasks-measurements.txt:33` 另写 `repair-r1/r2/r7`（仍漏 r3–r6）。

- **Why it's a problem**: 每轮 repair 都改写 `tasks.md`，但轮次字面量不重算；analyze 自己检出该 drift 却带 open 收口，留下过期任务指引。
- **Proposed fix**: 将轮次字面量改为轮次无关措辞（「all prior analyze repair edits committed before T001」）或由 repair manifest 生成；加检查拒绝 tasks/measurements 中出现 `repair-rN` / `r1/r2` 枚举。

### F4 — 失败名基线比较依赖 locale，需要手工 caveat 与双比较

- **Severity**: P2
- **Category**: Automation
- **Location**: `.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-gates.txt:23`；`.specify/specs/140-legacy-cleanup-boundaries/verification.md:118`
- **Evidence** (verbatim quote):

  ```
  Note: `LC_ALL=C comm -13` on the raw baseline prints a sort-order warning (baseline is sorted under the default locale: `sort -c` rc 0; `LC_ALL=C sort -c` rc 1); since the final lists are empty and sorted-both comparison (`comm -13 <(LC_ALL=C sort baseline) <(LC_ALL=C sort final)`) also yields 0 lines, NEW failures = 0.
  ```
  复测：`LC_ALL=C sort -c baseline-failed.txt` rc 1；默认 `sort -c` rc 0。

- **Why it's a problem**: `comm -13` 只在产出基线的 sort locale 下有效；GATE-1 依赖调用者 locale，需附披露与双比较；换 locale 或非空清单时 NEW-failure 检测可能误判。
- **Proposed fix**: 让 `run-tests.sh --names-out` 以 `LC_ALL=C sort -u` 输出失败名，并在 GATE-1 指引中统一先对两侧做 `LC_ALL=C sort` 再 `comm`。

### F5 — Checkpoint 06 的 digest counts 与 checker 输出矛盾

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/140-legacy-cleanup-boundaries/checkpoints/06-analyze.md:7`；`.specify/specs/140-legacy-cleanup-boundaries/test-evidence/analyze-report-check.txt:5-11`
- **Evidence** (verbatim quote):

  ```
  digest fix counts 6/12/15/21/25/33/33 均 match
  ```
  Checker 实际：round-01 `digest_verdicts={}`；round-02 `match: 6`；round-03 `12`；round-04 `15`；round-05 `21`；round-06 `25`；round-07 `match: 33` —— 精确序列为 `0/6/12/15/21/25/33`。

- **Why it's a problem**: 手工转写产生错位/重复序列，与证据文件矛盾；checkpoint 读数是过程证据，应机械派生。
- **Proposed fix**: 由 checker JSON 生成 checkpoint 门读数行（或逐字复制并带 round 标签），并抽查与 `analyze-report-check.txt` 一致。

### F6 — Checkpoint 模板对未绑定 goal/team 的线强制输出 14 行空样板

- **Severity**: P2
- **Category**: Template
- **Location**: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md:208-231`（镜像 `.specify/skills/sdd-loop-driver/references/checkpoint-protocol.md`）；例证 `.specify/specs/140-legacy-cleanup-boundaries/checkpoints/07-implement.md:14-17`
- **Evidence** (verbatim quote, repeated in all 7 checkpoints):

  ```
  | n/a — 本线未绑定 goal（goal_slug=-） | not_evaluated | 状态脊 § U0 Entry Declaration |
  - evidence: n/a — 未绑定 team；proposal none；ratification not-ratified；applied no
  ```

- **Why it's a problem**: 五段必填形态强制 7 个 checkpoint 共 14 行占位，增加噪声与漂移面（如 `proposal none` 拼写不一）。
- **Proposed fix**: §2/§3 改为按 `goal_slug`/team 绑定条件输出；未绑定时只显式写一行 `unbound (goal_slug=-)` / `unbound (no team)`，去掉占位表/字段。

## 4. What Worked — Preserve (Brief)

- **Fail-closed close-out chain preserved**: candidate tree C `38eb8139a`（两载体 Planned）→ `closure-verdict.json` accept/Planned/final_path 7/7 → 单一 close-out commit `40e2b54ee`（first parent == CLOSURE_READING_COMMIT，两载体 Implemented）→ 收口后独立 rerun accept/Implemented → 包含性读数 outside 0；身份链与 payload 可复算。
- **Read-only independent analysis**: analyze 7 轮（3 域互斥 worker + 每条 C/H fresh-context 验证器）收敛到 open C/H=0；1 reject、1 downgrade、2 次 folded confirmed HIGH 均如实 기록；checker round-01..07 在 finalize 时 all ok。
- **Test discipline held**: 单次 implement `--full` baseline 291/12019/4 冻结；红跑三块 raw capture 完整；新守卫 12 + 3 节点含临时副本变异演练（源文件 sha 不变）；重钉最小（C-31）；C-31 断言不删除/不放宽；定向 22 模块与回归批（26/94 passed）新失败 0。
- **Single-source guard + literal ownership**: kind 7 / reason 5 / roster 28 / 布局 3 / 摘要 2×2 / alias 4 / product roots 3 全部收口于 `OBSOLETE-ASSET-REGISTRY`；旧 `_OBSOLETE_CLAUDEIGNORE_SHA256` 已移除；guard 变异 drill 可转红。
- **Scope containment**: base 复算 200 路径全在允许差异集；历史 dated 0 改动；138 requirements diff 0；镜像 parity rc0；plan-owned 相对 `945dc8421` 实施期零改动。
- **Disclosed deviations were honest and bounded**: analyze 已知偏差、fresh-context 席首次派发失败后重试、implement 无 implement.jsonl 按 T048 口径落证、主仓 trigger 时间戳漂移均如实披露。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC_T1 — Optionalize unbound Goal/Team checkpoint sections** — Target: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md` § Minimal shape（lines 208–231；mirror `.specify/skills/sdd-loop-driver/references/checkpoint-protocol.md`）。Change: render §2/§3 conditionally on `goal_slug`/team binding; unbound lines emit one explicit line, no placeholder table/fields. Source: F6. Expected impact: remove 14 placeholder lines per 7 checkpoints and the drift surface.

### 5.2 Command Prompt Improvements

（无 — 本特性无 Command Prompt 类过程 finding。）

### 5.3 Automation / Script Improvements

- **REC_A1 — Enforce semantic non-minor plan edits and persist the audit** — Target: `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py`（mirror `.specify/skills/sdd-loop-driver/scripts/audit-plan-changes.py`）+ `skills/external/sdd-loop-driver/references/efficiency-model.md` §3.2–§3.5。Change: add machine-checkable non-minor rules (clause/FR/SC/MUST/exit-status hunks) and require committed audit/declaration outputs under `test-evidence/` before U4. Source: F1. Expected impact: repair rounds cannot self-declare semantic contract edits as minor without a re-review/escalation record.
- **REC_A2 — Enforce round-directory immutability with current-round re-anchor** — Target: `.specify/scripts/python/analyze-report-check.py`（source `scripts/python/analyze-report-check.py`）+ `shared/definitions/analyze-report-definitions.md` §1/§10/§11/§12. Change: verify persisted round-dir integrity, forbid in-place edits, re-anchor only via current-round `supplied` entries; repair helper refuses writes to existing `round-NN/`. Source: F2. Expected impact: round closure evidence stays immutable and re-anchor becomes auditable provenance.
- **REC_A3 — Make repair-round references round-independent** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` repair lane / `skills/internal/analyze-artifacts/SKILL.md`。Change: remove hardcoded repair-round literals from tasks/evidence guidance; add a guard rejecting `repair-rN`/`r1/r2` enumerations. Source: F3. Expected impact: tasks stay valid across repair rounds.
- **REC_A4 — Locale-stable failed-name lists** — Target: `scripts/bash/run-tests.sh`（`--names-out`；mirror `.specify/scripts/bash/run-tests.sh`）+ `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.8。Change: sort with `LC_ALL=C sort -u` and normalize both inputs before `comm`. Source: F4. Expected impact: GATE-1 NEW-failure detection becomes locale-independent.

### 5.4 Workflow Improvements

（无独立工作流改进；F1 的 workflow 侧随 REC_A1 落地。）

### 5.5 Documentation Improvements

- **REC_D1 — Generate checkpoint readings from machine output** — Target: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md`（minimal shape / generator instructions）。Change: derive digest counts and gate readings from checker JSON instead of hand transcription; include round labels. Source: F5. Expected impact: checkpoint readings cannot contradict recorded evidence.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC_A1: semantic non-minor plan edits + committed audit | `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py`; `skills/external/sdd-loop-driver/references/efficiency-model.md` §3.2–§3.5 | F1 |
| P1 | REC_A2: round-directory immutability + current-round re-anchor | `.specify/scripts/python/analyze-report-check.py`; `shared/definitions/analyze-report-definitions.md` | F2 |
| P2 | REC_A3: round-independent repair references | `skills/external/sdd-loop-driver/references/stage-prompts.md`; `skills/internal/analyze-artifacts/SKILL.md` | F3 |
| P2 | REC_A4: locale-stable failed-name lists | `scripts/bash/run-tests.sh`; `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.8 | F4 |
| P2 | REC_D1: machine-generated checkpoint readings | `skills/external/sdd-loop-driver/references/checkpoint-protocol.md` | F5 |
| P2 | REC_T1: optional unbound Goal/Team checkpoint sections | `skills/external/sdd-loop-driver/references/checkpoint-protocol.md` | F6 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: "No P0 findings raised; the P0 independent-validation pass is vacuously satisfied."

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

## Run Record — targeted tests, status transition, records

- **Review interval**: `REVIEW_BASE=7db93c5ac47363cfe678ca68d304f549d6929c8c`；`REVIEW_HEAD=ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263`（67 changed paths，+22341 / -145）；`review-changed-paths.txt`。
- **fresh-context 委派**：五席（过程 / 制品 / 实现 / 代码 / ARC）均不带实现作者上下文、只读；首次以 `SDD Review Executor` 派发因 `Model 'auto' is unavailable` 未启动，改以 `general-purpose` fresh-context 只读席重试成功（同 139 先例）；未发现 P0；P0 验证席空集满足。
- **定向测试（`targeted-set-v1`，stage_base=ae99fc9da…，22 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review-selection.txt`；`rc=1`；`6 failed, 296 passed, 1 skipped in 33.28s`；失败名 `review-targeted-failed.txt`（6）全部 ∈ 冻结基线 `baseline-failed.txt`（291 名，sha256 `2c9800a1…3ee00`）；`LC_ALL=C comm -13`（双侧 `LC_ALL=C sort -u`）→ **0 行**（`review-new-failures.txt`，0 bytes）。未跑 `--full`。
- **新守卫单跑**：`SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py tests/contract/test_legacy_cleanup_single_source_guard_contract.py --serial` → rc 0，`15 passed in 31.93s`（`review-new-guard.txt`）。
- **Smoke 复跑**：`PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py --serial` → rc 0，`12 passed in 27.30s`（`review-smoke.txt`）；`verification.md` smoke 记录 command/exit_code 0/evidence path 与之一致（`smoke-run.txt` 1221 bytes）。
- **镜像 / 接口 / 范围**：`sync-mirrors.py --check` rc 0（6 pairs + 6 projections ok）；`regen-command-copies.py --check` rc 0；review range 内镜像面 delta 0（`review-mirrors.txt` / `review-scope-check.txt`）；无新增功能脚本，`scripts/` delta 0（`review-script-interface.txt`）；base 复算 200 路径全部落入允许差异集、outside 0、历史 dated diff 0、plan-owned vs `945dc8421` 0、`40e2b54ee^ == 38eb8139a == CLOSURE_READING_COMMIT`（`review-scope-check.txt` / `review-closure-chain.txt`）。
- **ARC**：迁移前 `review-arc-premigration.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=7 / total=7`、`agree`；迁移后 `review-arc-postmigration.json` → `verdict=accept`、`claimed_status=Ready for Review`、`final_path pass=7 / total=7`、`agree`。
- **状态迁移**：**executed**（四条件全真，见 §2.4）；两载体同趟 `Implemented → Ready for Review`，`Total Features` 134 不变。
- **E3 证据**：`test-evidence/review.jsonl` 恰 1 条 `row_type=stage-status`、`stage=review` 行（`status=ran`、`rc=1`、`passed=296`、`failed=6`、`new_failures=[]`、`selected_paths` 22 项）。
- **PLAN-EDIT: none**；requirements/plan/contracts/tasks 任务行/代码/测试/镜像/glossary 零修改；未暂存 `journal.md`；无 push；主仓脏文件仅 `.specify/trigger/index.json` 既有漂移（未触）；状态脊只读引用未写。
- **披露**：review 产物（review.md、code-review.md、`test-evidence/review-*`、`review.jsonl`、Wrap-up records 与 close-out receipt）均位于 `base..head` 之外，属本次评审产物；`review-arc-postmigration.json`、`review-arc-postmigration-output.txt`、`review-report-*.txt`、`review-capture-output.txt` 在回执之后写出，已在 §2.1 披露；不据此对 delta 下结论。

## Post-review remediation disclosure (2026-12-28)

`REVIEW_HEAD` in this report is `ae99fc9da`. After that head, closure-repair commit `4336af271` adjusted the store-layout test allowlist; on 2026-12-28 the `verification.md` Baseline / Evidence-records / Declared-branch sections were added and `tasks.md` `**DoD Status**` was flipped to `green`. The four-segment review verdict and statistics remain the reviewed-head snapshot. On 2026-12-28 the two P2 containment findings were implemented in `src/specify_cli/__init__.py` (re-check ancestors before prune; preserve manifest entries under dir-symlink prefixes).
