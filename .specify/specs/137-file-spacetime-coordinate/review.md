# SDD 评审报告：137-file-spacetime-coordinate（File Space-Time Coordinate / 文件时空坐标）

REVIEW_BASE=a77f75af715d15cf975406c1b31e38d78b9da4ea
REVIEW_HEAD=d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 的四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的产出；评审区间 `REVIEW_BASE=a77f75af715d15cf975406c1b31e38d78b9da4ea`（analyze records）→ `REVIEW_HEAD=d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b`（implement integrate）（79 changed files）。`REVIEW_HEAD` 之后的 `8466dd4b5`（U4 重写 HARD_GATE_END_SHA）与 `086e0e057`（U4 implement records — checkpoint 07）为 driver 记录，位于区间之外，仅核对不计入实现 delta。
>
> 四段判决保持分列（不合并、不折算）：过程段 `pass`（P0 0 / P1 3 / P2 3）；制品段 `pass`（28/28 覆盖；P0 0；1 条 P1 记录级发现 A1）；实现段 `pass`（P0 0；定向集新失败 0）；代码段 `not-evaluated`（code gate `allow`，0 blocking / 0 important；全量意见在 `code-review.md`）。ARC 迁移前 `accept` / `agree`（`claimed=Implemented`，`final_path` pass 5 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 5）；四条件全真 → `Implemented → Ready for Review` 迁移 executed（两载体同趟翻转，`Total Features` 130 不变）→ 迁移后 ARC `accept` / `agree`（`claimed=Ready for Review`）。四段与 ARC 的检测/核验由不带实现作者上下文的 fresh-context 只读子代理执行；本会话仅作编排与记录落盘。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 137 |
| Requirement Key | `137-file-spacetime-coordinate` |
| Requirement Name | File Space-Time Coordinate（文件时空坐标） |
| Related Feature | Feature 137 File Space-Time Coordinate（文件时空坐标） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains d058849da` 为空；分支无 upstream（`git rev-parse --abbrev-ref @{u}` 报 `no upstream configured`），未 push。以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `137-file-spacetime-coordinate` |
| Commit SHA | `d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b`（short `d058849da`，REVIEW_HEAD；运行开始 HEAD 为 `086e0e057`，其后 2 个 driver 记录提交在区间外） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/137-file-spacetime-coordinate` |
| Review Date | 2026-12-23 |
| Reviewer (Agent) | Qoder SDD review executor（编排会话 + fresh-context 只读子代理分段评审；独立于 requirements→clarify→plan→tasks→checklist→analyze→implement 各阶段执行体） |
| Environment | Linux x86_64（5.10.134-15.2.al8.x86_64）；bash；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `d058849da`（未推送） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 406 | `.specify/specs/137-file-spacetime-coordinate/requirements.md` | 22 FR / 10 SC（final 5 / supporting 5）/ 8 Shared Strings / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007 / Flow Class execution；`**Input**` 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898` |
| plan.md | 480 | `.specify/specs/137-file-spacetime-coordinate/plan.md` | Constitution Check / Decision Tensions T-001…T-005 / Project Structure / EAS standard 27 成员 / Mirror Obligations / Fact Impact Sweep F-1…F-12 / Execution Premises / Inherited Blockers / Success Criteria Acceptance Coverage |
| research.md | 95 | `.specify/specs/137-file-spacetime-coordinate/research.md` | Phase 0 实测 M-01…M-16 + 裁决 R-01…R-12 |
| data-model.md | 191 | `.specify/specs/137-file-spacetime-coordinate/data-model.md` | 实体 E-01…E-10 / 不变量 I-01…I-13 / 校验规则 V-01…V-20 |
| contracts/ ×3 | 63/60/78 | `.specify/specs/137-file-spacetime-coordinate/contracts/` | 52 条款：coordinate-grammar C-01…C-16 / engine-interface C-17…C-37 / declaration-and-wiring C-38…C-52 |
| quickstart.md | 271 | `.specify/specs/137-file-spacetime-coordinate/quickstart.md` | S-1…S-9 可执行验证场景 |
| feature-ref.md | 114 | `.specify/specs/137-file-spacetime-coordinate/feature-ref.md` | 交付根 / 镜像映射 / FR→条款 22/22 / SC→证据 10/10 / overlap 35 项逐条裁决（§7） |
| tasks.md | 421 | `.specify/specs/137-file-spacetime-coordinate/tasks.md` | 61 任务行全 `[x]`（T001–T061；0 open / 0 deferred）/ Tests Mode ON / Clause Coverage 52 行 / Plan-Derived Coverage / GATE-1…GATE-6 / DoD |
| verification.md | 120 | `.specify/specs/137-file-spacetime-coordinate/verification.md` | SC-001…SC-010 全 `pass` / 红跑块（48 failed, 5 keys）/ smoke record（唯一三键）/ RS-001…RS-003 joint acceptance / Completion Gate GATE-1…GATE-6 全 PASS / HARD_GATE 两行（base `a7fce6aa…`、end `a181287a1…`） |
| checklists | 2 files | `.specify/specs/137-file-spacetime-coordinate/checklists/` | `requirements.md`（既有）+ dated `requirements-quality-2026-12-23.md`（42 CHK） |
| checkpoints | 7 files | `.specify/specs/137-file-spacetime-coordinate/checkpoints/` | 01-requirements … 07-implement |
| notes | 3 files | `.specify/specs/137-file-spacetime-coordinate/notes/` | `pre-change-measurements.md` / `red-first-evidence.md` / `quickstart-run.md` |
| analyze bundle | — | `.specify/specs/137-file-spacetime-coordinate/test-evidence/analyze/` | R1–R5 检测/验证/修复记录 + `merged-report.md`（gate PASS；18 confirmed HIGH closed；residue 83 M/L deferred） |
| test-evidence | — | `.specify/specs/137-file-spacetime-coordinate/test-evidence/` | 基线/红跑/守卫/变异/范围闭合/镜像/快速开始/分析/closure 载荷/本评审 `review-*` 证据 |
| Lifecycle carriers | — | `.specify/features.md`（137 行）· `.specify/features/137-file-spacetime-coordinate.md` | 迁移前一致 `Implemented`（`Total Features` 130）；待本评审判定 `Implemented → Ready for Review` |
| Review outputs | — | `.specify/specs/137-file-spacetime-coordinate/review.md` · `code-review.md` · `test-evidence/review-*` | 本报告 + 代码段记录 + 评审证据 |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements：Feature 137 注册 Draft，Total Features 129→130；`**Input**` 逐字 195/423/`08479d9b…` | commits `28a5d39cb` + `83c4938b1`；`checkpoints/01-requirements.md`；`test-evidence/verbatim-check.txt`（`byte_identical: True`） | 已在阶段内披露：brief Total 前提 128→129 过期，base 实测 129 后校正 130（A-18）；scaffold 因既有分支 137 推导 138，按固定身份在沙箱视图执行并清理（`scaffold.txt`） |
| 2 | clarify：Mode A 10 条裁决写回 requirements（last-@、零转义、9 类结果、去 content_identity、旧格式硬拒等） | commit `12c6937b8`；`checkpoints/02-clarify.md`；`test-evidence/clarify-gates.txt` | 否；2 处就地纠正已披露（Edge Cases 12→13、`<40bit>`→`<40hex>`） |
| 3 | plan：设计 bundle + 3 契约 52 条款 C-01…C-52 连续；两载体 Draft→Planned | commit `55e6514e0`；`checkpoints/03-plan.md`；`test-evidence/plan-audit.md`（两互不相交只读审计域，15 findings 修复） | 已披露：首次 `SDD Review Executor` 派发因 `Model 'auto' is unavailable` 失败无写入，降级 `general-purpose` 只读完成（记 F6） |
| 4 | tasks：tasks.md 60 任务 + 52 条款认领 + coverage-baseline 787 行 | commit `84bdbe46d`；`checkpoints/04-tasks.md`；`test-evidence/pre-analyze-tasks.txt`（`"tasks": 60`） | 已披露就地纠正：3 声明消费者守卫实测无需重钉（T052 verify-no-change） |
| 5 | checklist：dated 42 CHK；validate-checklist status=ok | commit `ab4f4d9a7`；`checkpoints/05-checklist.md` | 否；pre-analyze 无 checklist 算子记为工具覆盖（非阻断） |
| 6 | analyze：R1–R5 收敛（18 confirmed HIGH 全闭合；83 M/L residue deferred） | commits `c37ec947a` / `e10a1cd01` / `adb5afccc` / `53c726b74` / records `a77f75af7`；`checkpoints/06-analyze.md`；`analyze/merged-report.md`（gate PASS）；`analyze.jsonl`（5 verifier-dispatch，全 `result=verdict`，无回退） | 是（晚修回环）：4 个 repair 提交改写冻结的 requirements/plan/contracts/tasks；repair-r1 将任务 60→61，至 R5 才被 `r5-a3-F003` 检出（记 F4/F5） |
| 7 | implement pkg1–pkg5 + 每包 fresh-context verifier（17/12/21/19/16 全 pass）；6 守卫 60/60；smoke 24 passed rc 0 | commits `3856defc3`…`33fe33cce`；`checkpoints/07-implement.md`；`smoke-2026-12-23.txt` | 已披露：pkg3 script-interface-check 探针事故（误建 138 分支/spec）清理核实（记 F3）；prompt final_path 6/6 误写按 requirements 纠正 5/5；主仓 088 tasks.md 脏文件未触碰 |
| 8 | 收口硬门：候选树 C 33fe33cce（Planned）→ closure accept final_path 5/5 → close-out B a181287a1（B^==C，两载体 Implemented） | `stage-evidence-index.md`（`CLOSURE_READING_COMMIT=33fe33cce…`，working tree clean）；`closure-verdict.json`（accept/Planned）；`close-out-receipt.txt`（`final_path={"pass": 5, "total": 5}`） | 否（按记录式硬门执行） |
| 9 | implement integrate：独立复跑 closure accept（Implemented）；HARD_GATE 两行写入（base `a7fce6aa…` / end `a181287a1…`） | `d058849da`（REVIEW_HEAD）；`verification.md:118-119`；`closure-verdict-rerun.json`（accept/Implemented） | 否；REVIEW_HEAD 之后 `8466dd4b5`（U4 重写 HARD_GATE_END_SHA 为 B）与 `086e0e057`（U4 records + checkpoint 07 + 115 守卫读数）为 driver 记录，区间外 |
| 10 | 基线 / 门读数：baseline 287 names；GATE-1 24 模块 2 failed/630 passed；115 守卫 14 passed/2 failed | `baseline-failed.txt`（sha256 `ad651acc…`）；`gate1-run.txt`；`gate1-failed-names-current.txt`；`u4-guard-reading.txt` | 否；全部 2/2 失败名 ∈ 冻结基线（名称级 `comm -13` new 0）；属框架级既有基线条件 |
| 11 | 范围闭合 / 委托保真：182 路径归类，OUTSIDE 0，feature-authored violations 0；SC-009/SC-010 pass；两载体 Implemented，Total 130 | `verification.md` § Scope readings；`test-evidence/scope-closure.txt`；`test-evidence/eas-snapshot-a7e29a69f.txt`（27/27） | 否 |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 4 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 3 | Quality-of-life. Compounding gains across many specs. |

P0 = 0（四段与 ARC 均未提出 P0；独立 P0 验证波空过）。P1 = 过程段 3（F1 残留无消费载体、F2 脚手架身份推导、F3 探针执行风险）+ 制品段 1（A1 `HARD_GATE_BASE_SHA` 记录与 T060/SC-009 矛盾）；P2 = 过程段 3（F4 任务重编号漂移、F5 analyze 晚修回环、F6 审计派发模型降级）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），不进入本表（见 §2.1 与 `code-review.md`）。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 3 |
| Workflow | 3 |
| Documentation | 1 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a77f75af715d15cf975406c1b31e38d78b9da4ea` | `git-delta-review.sh base --spec .specify/specs/137-file-spacetime-coordinate --since a77f75af7… --head d058849da… --json`（`base_source=explicit`；`test-evidence/review-base.txt`） |
| Head commit | `d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b` | 运行开始固定的 `REVIEW_HEAD` |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `79` / `23` / `56` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`test-evidence/review-receipt-output.txt`；不重算） |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`、`gap_files=0`、`skipped_files=56`（>0 → `not-evaluated`；跳过不计覆盖信用，gap 0；无 blocking → 非结论披露且不阻断） |
| Gate verdict | `allow` | `report --summary --file .specify/specs/137-file-spacetime-coordinate/code-review.md` 退出 0、`gate=allow`（无 blocking；意见全文见 `code-review.md`；`review-report-output.txt` / `review-report-json.txt`） |
| Reason, when one applies | `not-evaluated`：56 个机器生成/捕获记录以法定理由 `generated` 跳过（`.specify/exec-quant/records/*` 1、`.specify/feedback/*` 1、`.specify/retention/closeout/*` 1、`.specify/session/*` 1、`baseline-failed.txt` 1、`coverage-baseline.txt` 1、`.specify/specs/137-file-spacetime-coordinate/test-evidence/*` 50；按首个匹配合计 56）；其余 23 个实质代码/测试/文档/证据文件逐文件判读（含 engine 与 6 守卫全文）；`triage=run`（79 changed files，代码路径 8 条）；`capture: skipped hat=framework basis=root owns framework source directories`（`review-capture-output.txt`） | 回执逐文件裁决；`triage` 输出；`capture` 输出；`review-receipt-output.txt` |
| Uncommitted scope | 回执时点 19 个未提交路径（评审自身产物：`review.md`、`test-evidence/review-{arc-output.txt,arc.json,base.txt,code-notes.txt,code-start.txt,guards-serial.txt,guards.rc,guards.txt,mirrors.txt,new-failures.txt,receipt-output.txt,selected-paths.txt,selection.txt,smoke.txt,targeted-failed.txt,targeted.rc,targeted.txt,triage.txt}`；其后写出的 `code-review.md`、`review-report-*`、`review-capture-output.txt`、`review-arc-postmigration*`、`review.jsonl`、两载体迁移与 Wrap-up 记录同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=19`；同句在 `code-review.md` |
| Record | `.specify/specs/137-file-spacetime-coordinate/code-review.md` | 非交互路径（base/triage=run/start/12 notes/receipt/report/capture） |
| Archive | `none`（首次运行） | `test-evidence/review-code-start.txt` |

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 28 成员 = 标准 spec 阶段闭包 7（`requirements.md`, `plan.md`, `tasks.md`, `contracts/`, `data-model.md`, `quickstart.md`, `verification.md`）∪ `plan.md` § Expected Artifact Set 27 成员（10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target；EAS 快照 `list_sha256=a7e29a69…` 复算一致）；`requirements.md` 是闭包中唯一不在 EAS 表的成员，并集 28；`plan.md` § Project Structure 具名目录 `checklists/`（2 文件）与 `test-evidence/`（已填充） | `plan.md` § Project Structure / § Expected Artifact Set；`test-evidence/eas-snapshot-a7e29a69f.txt`；review-feature-quality § Segment A |
| Coverage line | `28 / 28` — missing: none | 逐成员存在且非空（本评审独立复核） |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读：完备性 28/28；内部一致性 1 条 P1（A1，见下表）；可追溯性 FR 22/22→任务行、52 条款全被 `[green:]` 认领、61 任务行全 `[x]`、SC-001…SC-010 证据路径全部存在非空；依赖与前提 EP-001…EP-007 + Inherited Blockers 14 行均具名（同一 base-SHA 缺陷见 A1）；验收诚实 SC 全 `pass` 有测量、红跑五键完整（48 failed，证据 48 failed/12 passed）、smoke 唯一三键、`**Input**` 复算 195/423/`08479d9b…` 一致 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/137-file-spacetime-coordinate/verification.md` | 118（并见 120；指令来源 `tasks.md:301` T060） | —（line present） | `HARD_GATE_BASE_SHA=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` 与 120 行「`base` 取本线 feature base `a7fce6aa…`」把 Feature 135 钉住的 `FEATURE_BASE`（`tests/contract/test_path_time_positioning_wiring.py:31`）写成本线 feature base；本线 feature base 是 `2e4bfa60a04c8c64d2bbb38207c09878f55535fb`（requirements SC-009 ②、`verification.md:110`、`scope-closure.txt`、`tasks.md` DoD-9/T055/T060 明确要求写 `HARD_GATE_BASE_SHA=2e4bfa60…`），现记录使记录式硬门窗口覆盖 135/136。修法：将 § Recorded bounds L118 改写为 `HARD_GATE_BASE_SHA=2e4bfa60a04c8c64d2bbb38207c09878f55535fb` 并修正 L120 的 base 表述，保留 `HARD_GATE_END_SHA=a181287a1…`（= `CLOSURE_READING_COMMIT^`）。 |

（非发现说明：`notes/` 3 文件与 `checkpoints/` 7 文件存在但不在 plan § Project Structure 或 EAS 的具名声明中，属 spec 子树证据类，不构成缺失或越界。）

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a77f75af715d15cf975406c1b31e38d78b9da4ea` | `git-delta-review.sh base --spec .specify/specs/137-file-spacetime-coordinate --since a77f75af7… --head d058849da… --json`（`base_source=explicit`；`test-evidence/review-base.txt`） |
| Head commit | `d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b` | 运行开始固定的 `REVIEW_HEAD` |
| Base source | `explicit` | `base` 子命令输出 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_path_time_positioning_engine.py` | `verification.md:86` 逐字 |
| Smoke exit code | `0`（本评审复跑 24 passed in 6.47s；记录证据 24 passed in 6.50s, exit_code 0） | `test-evidence/review-smoke.txt`；`test-evidence/smoke-2026-12-23.txt`（存在且非空，20 行） |
| Smoke evidence path | `.specify/specs/137-file-spacetime-coordinate/test-evidence/smoke-2026-12-23.txt` | § Smoke test record（三键各恰一次） |
| Scope and regression verdict | **范围 pass / 回归 pass**：79 文件全落在 spec 子树/EAS 27 成员/生命周期两载体/glossary/镜像源/6 守卫/阶段 wrap-up 记录；OUTSIDE allowed-delta 0，feature-authored violations 0；无第二协议/owner/fact/引擎/存储/依赖/命令/技能；requirements/plan/contracts/data-model/quickstart/research 在区间内零 diff；135/136 树与载体零 diff。**回归**：GATE-1 24 模块 2 failed/630 passed，2 名全 ∈ `baseline-failed.txt`（287 名，sha256 `ad651acc…`；名称级 `comm -13` = 0）；本评审定向 17 模块 8 failed/322 passed，8 名全 ∈ 基线，`comm -13` = 0（`review-targeted*`）；smoke 复跑 rc 0；GATE-2 镜像 `sync-mirrors.py --check` rc 0、4/4 cmp；GATE-3 61 `[x]` / 0 open；GATE-5 红跑五键与 48 failed 一致；闭包 C→B `B^==C`，closure 两读数 `accept` final_path 5/5 | `test-evidence/review-{base,triage,targeted,targeted-failed,new-failures,smoke,mirrors}.txt`；`verification.md`；`git diff --name-status a77f75af7..d058849da` |
| Segment verdict | `pass` | 正确性/范围/回归三判读成立；与制品段 A1 同一 `verification.md:118` 记录缺陷已在制品段计列，不重复计数 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| none | — | — | — | 0 条本段独立开放发现（`verification.md:118/120` 的 base-SHA 矛盾见 §2.2 A1，属制品一致性记录缺陷） |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Ready for Review`（迁移后；迁移前两载体一致读数 `Implemented`） | `closure-acceptance-check.py --json-out test-evidence/review-arc.json`（迁移前）与 `review-arc-postmigration.json`（迁移后） |
| `final_path` record, copied verbatim (7/7) | pass **5** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **5** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/137-file-spacetime-coordinate --json`（退出 0）；迁移前 `review-arc.json`、迁移后 `review-arc-postmigration.json`，两次记录相同 |
| Comparison verdict | `agree`（迁移前：`accept` vs `Implemented`；迁移后：`accept` vs `Ready for Review`） | 检查器 `verdict=accept` 与 claim 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none（ARC 自身不拒绝；迁移条件四真） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：两次读数 `completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 61 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`。`final` 路径 5 条 = SC-001…SC-005（全 `pass`）；SC-006…SC-010 为 supporting（全 `pass`，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无未决 deferred 任务行（61 `[x]` / 0 open / 0 deferred；无 `[~]` 需 waive）**成立**；(b) 评审证据已产出（`review.md` + `code-review.md` + `test-evidence/review-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目（0 blocking，`gate=allow`；segment `not-evaluated` 非结论按 owner 规则披露且不阻断；0 important 无需逐条回应）**成立**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（SC-001…SC-005 = 5/5 `pass`，`waived=[]`，无需 waive）**成立**。四条件全真且 ARC `accept`/`agree` → **迁移 executed**：同趟把两载体 `Implemented → Ready for Review` 翻转（`.specify/features.md` 137 行 + `.specify/features/137-file-spacetime-coordinate.md`，`Total Features` 130 不变），并复跑 ARC 得 `review-arc-postmigration.json`（`claimed=Ready for Review` → `verdict=accept` / `agree`）。本评审开放发现均为 P1/P2（P0 0），不触发拒绝条件；制品段 A1 P1（`verification.md:118/120` base-SHA 记录）作为评审发现记录，不阻塞迁移。

## Run Record — targeted tests, status transition, records

- **Review interval**: `REVIEW_BASE=a77f75af715d15cf975406c1b31e38d78b9da4ea`（analyze records）；`REVIEW_HEAD=d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b`（implement integrate）。其后 `8466dd4b5`（U4 重写 `HARD_GATE_END_SHA`）与 `086e0e057`（U4 implement records — checkpoint 07 + 115 守卫读数）为 driver 记录（range 外）。
- **定向测试（`targeted-set-v1`，stage_base=`d058849da48a3b8295f3b5fcc5f3f792f1fa5f7b`，17 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review-selection.txt`（`review-selected-paths.txt` 17 项）；`rc=1`；`8 failed, 322 passed in 20.94s`；失败名 `review-targeted-failed.txt`（8，sha256 `1521e087…`）；冻结基线 `baseline-failed.txt`（287 名，sha256 `ad651accefe41951133a0b0a5ba92c1166f472e7dccbbcc47e2bb9aae81f93c1`）；`LC_ALL=C sort -u` 后 `comm -13` → **0 行**（`review-new-failures.txt`，0 bytes）；8 名逐条 `grep -Fx` ∈ 基线。补充读数：6 守卫 `--workers 4` 60 passed rc 0（`review-guards.txt`，15.98s）与 `--serial` 60 passed rc 0（`review-guards-serial.txt`，43.11s）；`test_declaration_facts.py` 10 passed；registry/pin-audit 4 模块 216 passed；`test_registry_completeness.py` 迁移后 3 passed；smoke 复跑 24 passed rc 0（`review-smoke.txt`）；未跑全量（closure 槽位归 driver）。
- **Smoke triple**：command `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_path_time_positioning_engine.py`；exit code `0`；evidence path `.specify/specs/137-file-spacetime-coordinate/test-evidence/smoke-2026-12-23.txt`（存在非空，24 passed, exit_code 0）。
- **Mirrors**：`python3 scripts/python/sync-mirrors.py --check` → rc 0（`review-mirrors.txt`）；engine/owner/fact 源与 `.specify/` 镜像 sha256/`cmp` 一致。
- **ARC**：迁移前 `review-arc.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=5 / total=5`、comparison `agree`；迁移后 `review-arc-postmigration.json` → `verdict=accept`、`claimed_status=Ready for Review`、`final_path pass=5 / total=5`、comparison `agree`。
- **状态迁移**：**executed**。两载体同趟 `Implemented → Ready for Review`，`Total Features` 130 不变；135/136 行未动。
- **E3 证据**：`test-evidence/review.jsonl` 保留全文件恰 1 条 `row_type=stage-status`、`stage=review` 行（`status=ran`、`rc=1`、`passed=322`、`failed=8`、`new_failures=[]`、`selected_paths` 17 项、`selection_basis` targeted-set-v1 stage_base=d058849da）。
- **PLAN-EDIT: none**；requirements/plan/contracts/tasks 任务行/代码/测试/镜像/glossary/journal.md 零修改；无 push；主仓脏文件未触。

## 3. Findings (Process segment — problems & improvement targets)

> 过程段评审独立判读（P0 0 / P1 3 / P2 3）；制品段 A1（`verification.md:118/120`）见 §2.2。代码段意见见 `code-review.md`。

### F1 — Analyze M/L residue (83 items) deferred with no consumption carrier

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/137-file-spacetime-coordinate/test-evidence/analyze/merged-report.md:99-101`（在 `test-evidence/implement.jsonl`、`tasks.md`、`notes/` 中无承接）
- **Evidence** (verbatim quote):

  ```
  **全部 `disposition = deferred`**（理由：analyze 门仅统计 CRITICAL/HIGH；R5 新增经确认 C/H = 0 且 18 条 confirmed HIGH 全闭合，M/L 不阻断门，转 implement 关注）
  ```

- **Why it's a problem**: "转 implement 关注" assigns 83 open findings (44 MEDIUM / 39 LOW) to implement, but no task row, jsonl row, verification row, or review checklist references them. The signal exists only inside the analyze report and can silently evaporate between analyze and delivery.
- **Proposed fix**: add a deterministic residue carry-over record to analyze output and a mandatory consumption slot (e.g., a tasks-phase "deferred residue triage" task or verification.md subsection) in `.specify/skills/internal/analyze-artifacts/SKILL.md` / `references/validation-and-report.md` and `templates/commands/tasks.md`.

### F2 — Requirements scaffold derives wrong number from existing branch and attempts branch switch despite fixed identity

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/scripts/bash/create-new-requirements.sh:357-392,525-529`；证据 `.specify/specs/137-file-spacetime-coordinate/test-evidence/scaffold.txt:1-2`
- **Evidence** (verbatim quote):

  ```
  # live worktree check: branch 137-file-spacetime-coordinate exists, so the script branch-scan rule would derive HIGHEST=137 -> NEXT=138 and would attempt git checkout -b 138-file-spacetime-coordinate; per brief fixed identity (137 / file-spacetime-coordinate) and no-branch-switch constraint, the script was executed in a branch-free sandbox view with identical spec-numbering maximum (dummy specs/136), which resolves exactly to 137.
  ```

- **Why it's a problem**: the script has no explicit identity/number or `--no-branch-switch` flag (`usage="[--json] [--short-name <name>] [--force] <feature_description>"`), so every fixed-identity run requires fabricating a branch-free sandbox; without the workaround it would create a spurious 138 branch/spec.
- **Proposed fix**: add `--number <NNN>` (or `--branch-name`) and `--no-branch-switch` flags to `.specify/scripts/bash/create-new-requirements.sh` so a declared fixed identity is passed explicitly and the scan is bypassed.

### F3 — Full-repo probe mode executes arbitrary candidate scripts; probe incident recorded only as a checkpoint one-liner

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/scripts/python/script-interface-check.py`；证据 `.specify/specs/137-file-spacetime-coordinate/test-evidence/script-interface-check.txt`（Note paragraph）与 `.specify/specs/137-file-spacetime-coordinate/checkpoints/07-implement.md:11`
- **Evidence** (verbatim quote):

  ```
  Note: the unscoped full-repository invocation probes every candidate including
  `scripts/bash/run-tests.sh`, which launches the whole test suite inside the probe
  sandbox and exhausts the 900s probe budget (203 unrelated candidates reported
  `probe-budget-exhausted`/pre-existing findings;
  ```

  and

  ```
  - anomaly: pkg3 探针事故已清理核实（无138残留/worktree clean/trigger恢复）；
  ```

- **Why it's a problem**: the checker's default invocation runs candidate scripts (including ones that mutate git state/launch full suites); in this session it created a 138 branch/spec and exhausted the 900s budget, forcing manual scoping to `--files`. Cleanup is asserted only in one checkpoint line; no dedicated incident evidence artifact records what was created/removed or how "trigger恢复" was verified, so a future reader cannot audit the incident.
- **Proposed fix**: harden the probe harness in `.specify/scripts/python/script-interface-check.py` (exclude known-side-effect candidates or run probes in a copy that drops/redirects VCS and blocks long-running subprocesses; default to non-executing mode with explicit opt-in) and require an incident evidence file (paths created, cleanup commands, post-check) when a probe mutates tree state.

### F4 — Analyze repair-r1 renumbered tasks 60→61; stage counts in carriers and checkpoint 04 drifted until R5

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/137-file-spacetime-coordinate/test-evidence/analyze/r5-a3-findings.md:40-49`；`.specify/specs/137-file-spacetime-coordinate/checkpoints/04-tasks.md:6`
- **Evidence** (verbatim quote):

  ```
  该漂移源于 repair-r1（commit `c37ec947a`）在 tasks.md 插入 T001 baseline 槽位并把 T061 close-out B 加入，全部任务重编号 60→61；两生命周期载体未随修复追加记录。
  ```

  and checkpoint 04 still reads `tasks.md（60 任务，依赖有序，Tests Mode ON，...`.

- **Why it's a problem**: a repair loop midway through analyze changed the frozen task roster (new T001 baseline slot and T061 close-out), leaving both lifecycle carriers, `pre-analyze-tasks.txt` (`"tasks": 60 ... "files": 11`), and `checkpoints/04-tasks.md` with stale counts; found only in R5 as a MEDIUM and still stale in checkpoint 04.
- **Proposed fix**: in the analyze repair procedure (`.specify/skills/internal/analyze-artifacts/references/validation-and-report.md`), require recount-and-record of frozen stage counts into the lifecycle carriers whenever a repair adds/removes task rows, and add a count-consistency gate comparing `tasks.md` row count to `decomposition`/`pre-analyze` summaries.

### F5 — Five analyze rounds and four repair commits rewrote frozen artifacts; contract-level ambiguity surfaced late

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/137-file-spacetime-coordinate/test-evidence/analyze/merged-report.md:11-18, 84-87`
- **Evidence** (verbatim quote):

  ```
  | **合计** | 15 个 worker 包 | **0** | **19** | **60** | **48** | **127** | **19 / 18 / 1 / 0** | 4 份修复提交：**18/18 confirmed HIGH 闭合**（+ 4 个额外 MEDIUM/sibling） | **83 条 open M/L（44 MEDIUM / 39 LOW），全部 `deferred`** |
  ```

- **Why it's a problem**: core contract semantics (fact-validation layering, text-vs-structured input shape, hash action split) passed clarify, plan, checklist and tasks freeze and were only pinned down by analyze rounds R2–R4, costing 15 worker packs, 5 verification dispatches and 4 repair commits over already-frozen artifacts.
- **Proposed fix**: strengthen pre-tasks precision checking in `templates/commands/plan.md` / `templates/commands/checklist.md` with cross-clause contradiction probes (action × input-shape × validation-layer × hash semantics) so shape/layer decisions are adjudicated before tasks freeze.

### F6 — Subagent dispatch failed on `Model 'auto' is unavailable` during plan same-author audit

- **Severity**: P2
- **Category**: Automation
- **Location**: `.specify/specs/137-file-spacetime-coordinate/test-evidence/plan-audit.md:7`
- **Evidence** (verbatim quote):

  ```
  First dispatch (`SDD Review Executor`) failed with model error `Model 'auto' is unavailable` (tool-side, no artifacts written); re-dispatched with `general-purpose` read-only (same prompts, disjoint scopes).
  ```

- **Why it's a problem**: the framework's audit/verifier dispatch path can name a model identifier the host cannot resolve, producing a dead dispatch and manual downgrade (same class as the driver's verifier dead-dispatch readings, but not covered at plan audit).
- **Proposed fix**: add an explicit model-resolution fallback in `.specify/shared/workflow/objective-analysis-gate.md` and the SDD Review Executor agent definition (resolve host default model instead of literal `auto`, record the downgrade reading), matching the verifier-dispatch reading discipline.

## 4. What Worked — Preserve (Brief)

- Commission fidelity：`**Input**` 逐字校验（195 / 423 / SHA-256 `08479d9b…`）贯穿每阶段并在 SC-009 独立复算一致；`**Input**` 未被任何 repair 触碰。
- Fresh-context 独立性：plan 同作者审计两互不相交只读域、analyze 5 波验证器（19 sent / 18 confirm / 1 downgrade / 0 reject，无判死回退）、implement 5 包独立 verifier（17/12/21/19/16 全 pass）均留证据。
- 两载体生命周期 + 记录式硬门：候选树 C 干净读数（Planned + closure accept 5/5）→ close-out 单提交 B 同趟翻转两载体（`B^==C`）→ 树 B 独立复跑 accept（Implemented）→ U4 重写 END 并复跑 115 守卫（14 passed/2 failed，均基线）。
- 证据先行：verifier-dispatch jsonl 行、GATE 读数、287 名基线 + 名称级 `comm -13`、变异演练逐字节复原（engine sha256 `86f6d857…`）、测试预算两槽位（仅 T001 `--full`）。
- 异常就地披露而非静默吸收：brief 计数陈旧校正、脚手架身份、探针事故清理、主仓脏文件排除、prompt 6/6→5/5 校正。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **Analyze residue consumption slot + task-count consistency check** — Target: `templates/commands/tasks.md` / `templates/commands/analyze.md`. Change: require a tasks-stage deferred-analyze-residue triage row and a count-consistency check (tasks row count vs decomposition/pre-analyze summaries). Source: F1, F4. Expected impact: deferred M/L findings stay visible and frozen counts cannot drift silently.

### 5.2 Command Prompt Improvements

- **Pre-tasks cross-clause contradiction matrix** — Target: `templates/commands/plan.md` / `templates/commands/checklist.md`. Change: add contradiction probes across contract clauses (action × input shape × validation layer × hash semantics) before tasks freeze. Source: F5. Expected impact: fewer late analyze repair loops over frozen artifacts.

### 5.3 Automation / Script Improvements

- **Requirements scaffold explicit identity** — Target: `.specify/scripts/bash/create-new-requirements.sh`（source mirror: `scripts/bash/create-new-requirements.sh`）. Change: add `--number`/`--branch-name` and `--no-branch-switch` flags to pass a brief-declared fixed identity and bypass branch-scan/branch-switch. Source: F2. Expected impact: no fabricated branch-free sandbox and no spurious next-number branch.
- **Script-interface probe side-effect guard** — Target: `.specify/scripts/python/script-interface-check.py`（source mirror: `scripts/python/script-interface-check.py`）. Change: default to non-executing/scoped probing (exclude or sandbox candidates with VCS/long-running side effects; explicit opt-in) and require an incident evidence file on tree mutation. Source: F3. Expected impact: no probe-created branches/specs or budget exhaustion.
- **Model-resolution fallback for audit/verifier dispatches** — Target: `.specify/shared/workflow/objective-analysis-gate.md` + SDD Review Executor agent definition (`agents/sdd-review-executor.agent.md`). Change: resolve host default model instead of literal `auto` and record the downgrade reading. Source: F6. Expected impact: no dead dispatch and manual downgrade.

### 5.4 Workflow Improvements

- **Analyze repair count-sync + residue carry-over** — Target: `.specify/skills/internal/analyze-artifacts/SKILL.md` / `references/validation-and-report.md`. Change: require recompute-and-record of frozen stage counts when a repair edits frozen task rows, and emit a carry-over record for deferred M/L. Source: F1, F4. Expected impact: carriers/checkpoints stay consistent without R5 discovery.

### 5.5 Documentation Improvements

- **Recorded-bounds base consistency** — Target: `.specify/specs/137-file-spacetime-coordinate/verification.md`（feature artifact，非框架模板）. Change: rewrite § Recorded bounds L118/L120 base from `a7fce6aa…` to this line's feature base `2e4bfa60…` per T060/SC-009, keeping `HARD_GATE_END_SHA=a181287a1…`. Source: §2.2 A1. Expected impact: the recorded hard-gate window matches this line's delta (no 135/136 spillover).

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | Residue carry-over slot + consumption | analyze-artifacts skill / `templates/commands/tasks.md` | F1 |
| P1 | Scaffold explicit identity/no-branch-switch flags | `.specify/scripts/bash/create-new-requirements.sh` | F2 |
| P1 | Probe harness side-effect guard + incident evidence | `.specify/scripts/python/script-interface-check.py` | F3 |
| P1 | Correct recorded `HARD_GATE_BASE_SHA` to line feature base `2e4bfa60…` | `.specify/specs/137-file-spacetime-coordinate/verification.md` (feature artifact) | A1 (§2.2) |
| P2 | Task-count consistency after analyze repair | analyze-artifacts repair procedure + tasks command | F4 |
| P2 | Pre-tasks cross-clause contradiction probes | `templates/commands/plan.md` / `checklist.md` | F5 |
| P2 | Model-resolution fallback for audit/verifier dispatch | `objective-analysis-gate.md` / SDD Review Executor | F6 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 136 具名建议标题先例，无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file. （§2.2 A1 带行号与原文值。）
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.**

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
