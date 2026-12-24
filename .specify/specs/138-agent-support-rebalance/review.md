# SDD 评审报告：138-agent-support-rebalance（Agent Support Rebalance / 代理支持集再平衡）

REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f
REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 的四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的产出。评审区间 `REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f`（commit `db0372394`，U4 analyze records — checkpoint 06 / implement 前）→ `REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e`（commit `8fa0823bd`，implement integrate），493 changed files（101 A / 195 D / 197 M）。`REVIEW_HEAD` 之后的 `1eed00b0a`（U4 implement records — 115 readings、`HARD_GATE_END_SHA` 重写为 close-out commit B、checkpoint 07）为 driver 记录，位于区间之外，仅核对不计入实现 delta。
>
> **本评审结论：blocked（阻断）。** 四段判决保持分列（不合并、不折算）：过程段 `pass`（P0 0 / P1 6 / P2 5）；制品段 `pass`（期望集 373/373 required-present，195/195 声明删除成员确认缺席；P0 0；0 独立发现）；实现段 `pass`（P0 0；定向 22 模块 4 failed / 197 passed 全 ∈ 冻结基线 286，`comm -13` 新失败 0；smoke 复跑 59 passed rc 0）；代码段 **`blocked`**（gate `deny` · `blocking-unresolved`；receipt 493 changed / 151 judged / 342 generated skipped / 0 gap；blocking 1 / important 2 / suggestion 1 / nitpick 0 / question 0 / praise 2；独立只读验证器 confirm blocking）。ARC 迁移前 `accept` / `agree`（`claimed=Implemented`，`final_path` pass 7 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 7）。`Implemented → Ready for Review` 迁移判定：**refused**——条件 (c) 失败（当前 `code-review.md` 含 1 条 `blocking` 条目），记录阻断字面 `blocking-unresolved`，两载体保持 `Implemented`（不翻转、不降级）；本次运行按无人值守处置 halt-and-report，不呈现为 completed review。两 `important` 条目已逐条回应（见 §2.1）。四段与 ARC 的检测/核验由不带实现作者上下文的 fresh-context 只读子代理执行；本会话仅作编排与记录落盘。（首次以 `SDD Review Executor` 派发的 5 个只读子代理因 `Model 'auto' is unavailable` 在启动时失败、零写入；按 137 先例改用 `general-purpose` 只读子代理重派同一批 5 项有界任务，见 `test-evidence/review-dispatch-fallback.txt`。）

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 138 |
| Requirement Key | `138-agent-support-rebalance` |
| Requirement Name | Agent Support Rebalance（代理支持集再平衡） |
| Related Feature | Feature 138 Agent Support Rebalance（代理支持集再平衡） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 8fa0823bd` 为空；分支无 upstream（`git rev-parse --abbrev-ref @{u}` 报 `no upstream configured`），未 push。以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `138-agent-support-rebalance` |
| Commit SHA | `8fa0823bd7fce9ac8c087cff47d00a51c581429e`（short `8fa0823bd`，REVIEW_HEAD；运行开始 HEAD 为 `1eed00b0a`，其后 1 个 driver 记录提交在区间外） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance` |
| Review Date | 2026-12-24 |
| Reviewer (Agent) | Qoder SDD review orchestrator（编排会话 + fresh-context 只读子代理分段评审；独立于 requirements→clarify→plan→tasks→checklist→analyze→implement 各阶段执行体） |
| Environment | Linux x86_64（5.10.134-15.2.al8.x86_64）；bash 4.4.20；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `8fa0823bd`（REVIEW_HEAD；未推送；worktree `.specify/source.json` 观测 `commit=5d79f883c865e408ddadea83eae3303ebbe8ae4e` stamped `20261124T122737Z`） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 386 | `.specify/specs/138-agent-support-rebalance/requirements.md` | 22 FR / 11 SC（final 7 = SC-001…SC-007 / supporting 4 = SC-008…SC-011）/ 12 Shared Strings / A-01…A-20 / RS-001…RS-004 / EP-001…EP-006 / CL-01…CL-05 / Flow Class execution；`**Input**` 310 chars / 440 bytes / SHA-256 `e7a4aa7e…` |
| plan.md | 799 | `.specify/specs/138-agent-support-rebalance/plan.md` | Constitution Check / Decision Tensions T-001…T-005 / Project Structure / EAS 403 成员 / Mirror Obligations / Fact Impact Sweep F-1…F-12 / Execution Premises / Inherited Blockers / SC Acceptance Coverage |
| research.md | 249 | `.specify/specs/138-agent-support-rebalance/research.md` | Phase 0 实测 M-01…M-16 + 裁决 R-01…R-22 |
| data-model.md | 229 | `.specify/specs/138-agent-support-rebalance/data-model.md` | 实体 E-01…E-12 / 不变量 I-01…I-16 / 校验规则 V-01…V-20 |
| contracts/ ×3 | 61/67/57 | `.specify/specs/138-agent-support-rebalance/contracts/` | 48 条款：support-set-and-profiles C-01…C-14 / command-and-render C-15…C-30 / rejection-cleanup-and-closeout C-31…C-48 |
| quickstart.md | 296 | `.specify/specs/138-agent-support-rebalance/quickstart.md` | S-1…S-10 可执行验证场景（含 S-2…S-7/S-9 实测、S-8 plan 门、S-10 teardown） |
| feature-ref.md | 240 | `.specify/specs/138-agent-support-rebalance/feature-ref.md` | 绑定 / 交付根 / 镜像映射 / FR→条款 22/22 / SC→证据 11/11 / 测试影响面 / overlap 裁决 / scope closure |
| tasks.md | 836 | `.specify/specs/138-agent-support-rebalance/tasks.md` | 68 任务行全 `[x]`（T001–T068；0 open / 0 deferred）/ Tests Mode ON / 48 条款 `[green:]` 认领 / Plan-Derived Coverage 493 行 / DoD / GATE-1…GATE-6 |
| verification.md | 170 | `.specify/specs/138-agent-support-rebalance/verification.md` | SC-001…SC-011 全 `pass`（final 7/7）/ smoke 唯一三键 / 红跑双块（55 + 100 failed）/ GATE-1…GATE-6 全 PASS / HARD_GATE 两行（base `9c5b6398…`、end `419b2db1b…`（U4 重写）） |
| checklists | 2 files | `.specify/specs/138-agent-support-rebalance/checklists/` | `requirements.md`（44 行，既有）+ dated `requirements-quality-2026-12-24.md`（50 CHK，traceable 50/50） |
| checkpoints | 7 files | `.specify/specs/138-agent-support-rebalance/checkpoints/` | `01-requirements` … `07-implement` |
| notes | 3 files | `.specify/specs/138-agent-support-rebalance/notes/` | `pre-change-measurements.md` / `red-first-evidence.md` / `quickstart-run.md` |
| analyze bundle | — | `.specify/specs/138-agent-support-rebalance/analyze-reports/round-01..03/` | R1→R3 收敛 30→46→59 findings（3→4→5 HIGH）；12 confirmed HIGH fixed digest match；47 open MEDIUM/LOW；open C/H=0 |
| test-evidence | — | `.specify/specs/138-agent-support-rebalance/test-evidence/` | 基线/红跑/守卫/变异/范围闭合/镜像/快速开始/分析/closure 载荷/E3 jsonl/本评审 `review-*` 证据 |
| Lifecycle carriers | — | `.specify/features.md`（138 行）· `.specify/features/138-agent-support-rebalance.md`（65 行） | 迁移前一致 `Implemented`（`Total Features` 132）；待本评审判定 `Implemented → Ready for Review` |
| Review outputs | — | `.specify/specs/138-agent-support-rebalance/review.md` · `code-review.md` · `test-evidence/review-*` | 本报告 + 代码段记录 + 评审证据 |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | U0 入口 / preflight / SDD routing / U0.5 注册与 check-spine | 状态脊 § U0、§ Dispatch Preflight、§ U0.5；`sdd-route verdict=sdd`；Observer=disabled（具名声明） | 已披露：状态脊 preflight 记录 `source.json = 9c5b6398f… / 20261224T024741Z`，而 worktree `.specify/source.json` 实读 `5d79f883c… / 20261124T122737Z`（F9）；registry 条目无 `worktree_path`（F4 根因） |
| 2 | requirements | `4ce308124` + `caf6cd51c`；checkpoint 01 `13f5dcf1c`；`test-evidence/scaffold.txt`、`verbatim-check.txt`（310/440/`e7a4aa7e…`） | 已披露：attribution watcher 误判 `DEAD pid=branch-mismatch`→切 legacy 单目标模式；脚手架在 branch-free sandbox 取固定编号 138（F6）；status 脊：96 |
| 3 | clarify | `f4df78a98`；checkpoint 02 `4fc43ced1`；5 条 CL 裁决写回 | 否（validator 报 387 行而 `wc -l` 为 386，行数口径 +1 记 F10） |
| 4 | plan | `59a22016d` + `e5afdc407`；checkpoint 03 `0bf315d90`；EAS 397；2 个 fresh-context 只读审计子代理（`plan-audit.md`） | 已披露：watch w04 在 `--deadline-epoch` + 默认 grace + `--window 420` 下超 420s 不返回 → 校准 `--deadline-grace 0`（F3） |
| 5 | tasks | `6350bf160`；checkpoint 04 `49ae2203e`；68 任务 / Tests Mode ON / 48 条款 / coverage-baseline 787 行；`PLAN-EDIT: none` | 否 |
| 6 | checklist | `ed743dc42`；checkpoint 05 `15b1e30f3`；dated 50 CHK、traceable 50/50 | 否 |
| 7 | analyze round-01 → repair-r1 | `d3d41cf72`（30 findings / 3 HIGH / 3 confirm）→ `7536a3b2a` 关闭 I-05/I-06/I-09（5 plan-owned 文件 PLAN-EDIT minor） | 否 |
| 8 | analyze round-02 → repair-r2 | `fcb367021`（46 findings / 4 new HIGH / 4 confirm）→ `c4445f365` 关闭 I-16/I-25/I-26/C-07；E4 event 1（`c4445f365`） | 状态脊时间戳倒置（U2 05:02Z 早于 round-01 落盘 05:08Z；F8） |
| 9 | analyze round-03 → repair-r3 → finalize | `44fbb9d69` 关闭 I-04/I-27/I-28/I-29/C-10；E4 event 2；`a3b5c55b2` 持久化 59 findings（12 fixed digest match / 47 open M/L / open C/H=0）；`33611999b`；checkpoint 06 `db0372394` | 已披露：record-03 首次 ANOMALY（a2-01 折入 I-04，a1-06→新 I-27）→驱动裁定；2 次 validator 相对路径启动失败后用绝对路径重试（F7）；状态脊时间戳倒置（F8）；checkpoint 06 hash 占位「见 commit」（F11）；47 open M/L 无消费载体（F5） |
| 10 | implement WP plan（6 包） | 状态脊 § Implement WP Plan；`requested=24 / effective=1 / effective_reason=write-conflict`（诚实串行披露）；两槽位测试预算 | 否 |
| 11 | implement pkg1–pkg6 + 每包 verifier | commits `b163af394`…`419b2db1b`（见 log）；checkpoint 07 `1eed00b0a`；E2 baseline seq1（286 failed / 11981 passed / 4 skipped，sha `5fcf23e9…`）；红跑 55 / 100 failed；verifier 11/11、16/16、14/14、16/16、14/14、15/15 | pkg3 披露不可满足 guard 断言→pkg4 T049 修复；pkg4 PLAN-EDIT minor（EAS 398→403，snapshot `a366a9b9…`）；pkg5 首验 FAIL（2 new failures，旧 `INSTRUCTIONS_HASHES`）→repair-1 `124f768d2` 重钉→pkg5-r2 pass；`implement.jsonl` 无 `verifier-dispatch` 行（F1）；状态脊时间戳倒置（pkg4 U3/U4 07:53Z vs pkg5 U2 07:33Z，F8） |
| 12 | 收口硬门：候选树 C → close-out B → integrate | C=`dc739dd32`（closure-verdict.json accept/Planned/7/7，`stage-evidence-index.md` `CLOSURE_READING_COMMIT=C`）→ B=`419b2db1b`（`B^==C`，两载体 Planned→Implemented）→ `8fa0823bd`（closure-verdict-rerun.json accept/Implemented/7/7，HARD_GATE base/end 写入，E3 `implement.jsonl` seq2，Wrap-up 齐） | 否（记录式硬门按规执行；integrate 时 HARD_GATE_END_SHA=C，待 U4 重写为 B） |
| 13 | U4 implement records（区间外） | `1eed00b0a`：HARD_GATE_END_SHA C→B；`driver-u4-implement-115.json` 六项；`u4-rerun.json` accept/Implemented/7/7；115 守卫 `test_closure_hard_gate.py` 14 passed / 2 failed（均 ∈ 基线 286，new 0）；checkpoint 07；`REVIEW_BASE=db0372394` / `REVIEW_HEAD=8fa0823bd` 固定 | 否（driver 记录，评审 range 外，仅核对） |
| 14 | review stage（本次） | 5 个 `SDD Review Executor` 派发失败 `Model 'auto' is unavailable`（0 写入）→ `general-purpose` ×5 只读子代理重派（`test-evidence/review-dispatch-fallback.txt`）；四段 + ARC；定向 22 模块 new 0；smoke 59 passed rc 0 | 已披露：host agent-type 派发失败（F2）；P0 独立验证空满足 |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 6 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 5 | Quality-of-life. Compounding gains across many specs. |

P0 = 0（四段与 ARC 均未提出 P0；独立 P0 验证波空满足）。P1 = 过程段 6（F1 verifier-dispatch 行缺失、F2 `model: auto` 派发失败、F3 watch 窗口被 deadline+grace 拉长、F4 无 `worktree_path` 误判 DEAD、F5 47 条 analyze open M/L 无消费载体、F6 脚手架固定编号推导/切分支）；P2 = 过程段 5（F7 相对 prompt 路径、F8 状态脊时间戳倒置、F9 source.json preflight 误记、F10 行数口径 +1、F11 checkpoint 06 hash 占位）。制品段 0、实现段 0。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），不进入本表（见 §2.1 与 `code-review.md`）。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 6 |
| Workflow | 2 |
| Documentation | 3 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `db03723945320b464095f87d82b246b4b2451c6f` | `git-delta-review.sh base --spec .specify/specs/138-agent-support-rebalance --since db0372394 --head 8fa0823bd --json`（`base_source=explicit`；`test-evidence/review-base.txt`） |
| Head commit | `8fa0823bd7fce9ac8c087cff47d00a51c581429e` | 运行开始固定的 `REVIEW_HEAD` |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `493` / `151` / `342` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`test-evidence/review-receipt-output.txt`；不重算）；342 个机器生成/记录/表面文件以法定理由 `generated` 跳过（不计覆盖信用），其余 151 个实质代码/测试/文档/脚本/模板/shared/skills/规格文件判读 |
| Segment verdict | `blocked` | 回执：`blocking_entries=1`、`gap_files=0`、`skipped_files=342` → `verdict=blocked`（跳过不计信用；存在 blocking 条目即段裁决 blocked） |
| Gate verdict | `deny` · `blocking-unresolved` | `report --summary --file .specify/specs/138-agent-support-rebalance/code-review.md` 退出码 `1`：blocking 1 / important 2 / suggestion 1 / nitpick 0 / question 0 / praise 2；`gate=deny`（`test-evidence/review-report-output.txt` / `review-report-json.txt`） |
| Reason, when one applies | 迁移拒绝——失败条件 (c)：当前 `code-review.md` 含 1 条 `blocking` 条目（manifest 驱动的 legacy 清理/迁移路径遍历，`src/specify_cli/__init__.py:2367`；独立 fresh-context 只读验证器 confirm）；阻断字面 `blocking-unresolved`；两载体保持 `Implemented`；2 条 `important` 已在下文逐条回应；`triage=run`（493 changed files，code paths 在位）；`capture: skipped hat=framework basis=root owns framework source directories`（`test-evidence/review-capture-output.txt`） | 回执逐文件裁决；`report` / `triage` / `capture` 输出；`review-{receipt-output,report-output,report-json,capture-output}.txt` |
| Uncommitted scope | 回执时点 20 个未提交路径（评审自身产物：`review.md`、`code-review.md` 与 `test-evidence/review-*` 评审输出；其后写出的 receipt/report/capture/wrapup 记录、`review.jsonl` 与 Wrap-up 记录同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=20`；同句在 `code-review.md` |
| Record | `.specify/specs/138-agent-support-rebalance/code-review.md` | 非交互路径（base / triage=run / start / 6 notes / receipt / report / capture） |
| Archive | `none`（首次运行） | `test-evidence/review-code-start.txt` |

代码段发现正文在 `code-review.md`：`blocking` 1 条（`src/specify_cli/__init__.py:2367` manifest 驱动的 legacy 清理/迁移路径遍历：原始 manifest key 仅做字符串前缀检查，`..` 段导致 `unlink()` / `_migrate_archive_target` 越出工作区/归档根）；`important` 2 条（`src/specify_cli/__init__.py:1847` DSH `short-description`-only 模板被拒；`scripts/python/surface-interface-check.py:77` 漏枚举 `.dsh/skills` bundle 且 marker 在第 6 行）；`suggestion` 1 条（`scripts/bash/generate-instructions.sh:148` `tools-utils.py` 存在性守卫的追踪性）；`praise` 2 条（4 新守卫/变异演练与无 skip 重钉；legacy 决策纯函数与同源设计）。

**阻断项（`blocking-unresolved`，1 条）**：`code-review.md` `[BLOCKING] src/specify_cli/__init__.py (Line 2367)` —— 新 manifest 驱动 legacy 清理/迁移路径存在路径遍历：`_is_legacy_rendered_agent_path`（l.2309）只做字符串前缀判断，manifest 原始键被直接拼入 `project_path / rel`（l.2367；亦见 `_prune_stale_legacy_render_manifest` l.2484、`cleanup_obsolete_framework_assets` l.2527），`.claude/agents/../../../../outside` 通过前缀与哈希门（manifest 自带记录摘要）后被 `unlink()` 删除工作区外文件；同一原始路径进入 MigrateItem 并经 `_migrate_archive_target`（l.4813-4819）原样拼接 `Path(rel).parts`，归档目的可越出 `.specify/archive/migrate/<run_id>`。独立 fresh-context 只读验证器 `confirm`（可达路径：`init` refresh → `copy_local_templates` → `cleanup_obsolete_framework_assets`；`migrate --apply` → `_migrate_archive_object`；无任何 `.`/`..`/绝对路径拒绝或 containment 检查）。修法：在读取/枚举/归档前规范化并校验 manifest key 与 decision path，拒绝绝对路径与 `..` 段并断言解析后路径位于工作区/归档根内。

**`important` 逐条回应（2 条，canonical state machine § `important` 不阻断但须逐条回应）**：

1. `src/specify_cli/__init__.py:1847`（DSH `description` 选择先要求 `description` 再取 `short-description`）—— **同意**（理由：FR-008/SC-004/CL-01 定义 bundle `description` 唯一来源为模板 `short-description`、缺失回退 `description`、两者皆缺才失败；现有 33 个模板同时携带两键故当前渲染不触发，但仅带 `short-description` 的合法模板会被错误拒绝）。建议修复：`frontmatter_description = _frontmatter_scalar(fm, "short-description") or _frontmatter_scalar(fm, "description")`，仅两者皆空时 raise，并补一个 short-description-only 夹具。
2. `scripts/python/surface-interface-check.py:77`（DSH 命令副本 bundle 未纳入客户端安装面枚举）—— **同意**（理由：`TOOL_COPY_DIRS` 仅含三个平文件目录，拷贝循环只 glob `speckit.*`，`.dsh/skills/speckit-<stem>/SKILL.md` 永不枚举；`_copy_token` 只读前 5 行而 DSH marker 在必填三字段 frontmatter 之后的第 6 行；`seal-utils.py` `FACTORY_DOC_ROOTS` 已含 `.dsh/skills` 而本脚本未收敛）。建议修复：枚举嵌套 bundle 并在 DSH frontmatter 之后定位 marker（分类 frontmatter 本身仍按 FR-008 不写入 SKILL.md）。

`suggestion` 1 条（`generate-instructions.sh:148`）与 `praise` 2 条不阻断且无需回应；本评审为只读评审，不修改代码，阻断项与 important 建议由后续有界修复处置后重跑评审。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 373 required-present 成员 = EAS 403 中 required-present 208 成员（`test-evidence/eas-snapshot-2839deb8e.txt`，`member_count=403`、`list_sha256=a366a9b9…`，10 standard-spec + 301 feature-delivery + 90 pinned-test + 2 lifecycle；其中 195 个 declared-deletion 成员按 plan.md § Expected Artifact Set 与 tasks.md 覆盖行声明为删除、确认按设计缺席）∪ 165 个 tracked 非 EAS 规格闭包叶片文件（`requirements.md`、`baseline-failed.txt`、`coverage-baseline.txt`、`checklists/` 2、`notes/` 3、`checkpoints/` 7、`analyze-reports/` 12、`test-evidence/` 138）；评审自身未提交产物（`review.md`、`code-review.md`、`review-*`）不计入期望集 | `plan.md` § Project Structure / § Expected Artifact Set；`test-evidence/eas-snapshot-2839deb8e.txt`；review-feature-quality § Segment A |
| Coverage line | `373 / 373` required-present — missing: none（另 195 / 195 declared-deletion 成员确认缺席） | fresh-context 只读制品段子代理独立复核 |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读：完备性 373/373 所需成员存在非空、195/195 声明删除成员缺席；内部一致性 22 FR / 11 SC（final 7 = SC-001…SC-007 + supporting 4 = SC-008…SC-011，`**Path**` 标记逐条核对）/ 48 条款 C-01…C-48 连续（14/16/18）/ 68 任务 T001…T068 全 `[x]` 且 48 唯一 `[green:]` 认领 / 493 行连续 Plan-Derived Coverage / 50 CHK traceable 50/50 / EAS 403 冻结 / 两载体 `Implemented` 与 `**Total Features**: 132`（132 数据行）一致；可追溯性 FR→任务、任务→SC/证据、SC→证据路径全部解析（SC 状态行 11/11 `pass`、证据路径存在非空）；依赖与前提 EP-001…EP-006 + Inherited Blockers 4 行（`not-applicable`，逐条带 carrier/evidence）具名；验收诚实：每 `pass` 有测量、两红跑块五键完整（55 / 100 failed，names 计数一致）、smoke 唯一三键（59 passed, exit 0）、`**Input**` 复算 310 chars / 440 bytes / SHA-256 `e7a4aa7e…` 一致、GATE-1…GATE-6 与 T067 复验 PASS；47 条 analyze open MEDIUM/LOW 均带 recorded deferred 处置且不否定任何 `pass` 或 MUST |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| none | — | — | — | 0 条本段独立开放发现（47 条 analyze round-03 open M/L 已按 recorded disposition 记为 deferred 非阻断，不重复计为缺陷） |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `db03723945320b464095f87d82b246b4b2451c6f` | `git-delta-review.sh base --spec .specify/specs/138-agent-support-rebalance --since db0372394 --head 8fa0823bd --json`（`base_source=explicit`；`test-evidence/review-base.txt`） |
| Head commit | `8fa0823bd7fce9ac8c087cff47d00a51c581429e` | 运行开始固定的 `REVIEW_HEAD` |
| Base source | `explicit` | `base` 子命令输出 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_agent_support_set_contract.py tests/contract/test_deepseek_harness_contract.py tests/contract/test_qoder_family_render_contract.py tests/contract/test_legacy_asset_cleanup_contract.py --workers 4` | `verification.md:125` 逐字 |
| Smoke exit code | `0`（本评审复跑 59 passed in 6.92s；记录证据 59 passed, `smoke_exit_code=0`） | `test-evidence/review-smoke.txt`（+ `review-smoke.rc`）；`test-evidence/smoke-2026-12-24.txt`（存在非空，2850 B） |
| Smoke evidence path | `.specify/specs/138-agent-support-rebalance/test-evidence/smoke-2026-12-24.txt` | `verification.md:127` 唯一三键 |
| Scope and regression verdict | **范围 pass / 回归 pass**：493 changed files 全落在 EAS 403 成员 / 规格子树证据 / 生命周期两载体 / 阶段 wrap-up 记录；scope closure `outside=0`（`closure-containment.txt` `RESULT=PASS`，`changed_total=563`；T067 重算 583 paths：eas-member 403 / spec-subtree-evidence 155 / wrapup-record 25；本评审复算口径一致）；plan-owned 仅 `plan.md` EAS +5 行（PLAN-EDIT minor declared；snapshot 398→403 复算 `a366a9b9…`）；历史档案 diff 0；镜像 `sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0（`review-mirrors.txt`）。**正确性**：68/68 任务 `[x]`、0 open/deferred；48 条款 C-01…C-48 逐条在 delta hunk 与 4 新守卫/85 文件守卫集中有对应断言（六键 owner/派生表/profile/detection；init 写入前拒绝 exit 1 零写与消息元素；render-agents BadParameter exit 2 零写与合法 render 值；helper KeyError 前置校验；DSH `.dsh/skills/speckit-<stem>/SKILL.md` 三字段 frontmatter、description 来源、正文固定输入说明、`$ARGUMENTS` 原样、arg_format None、无 `.dsh/commands`/`.dshignore`/skills symlink、annotated 拒绝、幂等、coverage 100%；Qoder 共享 `.qoder/agents` 共同字段、`maxTurns`/`color` unmapped 排序去重与 distinct 键名、共享 manifest 单条、qodercli/qoder-ide 逐字节一致与交替幂等、`render-agents --ai qoder` 拒绝、`.qoder/` 检测三键；遗留物四类枚举、闭集 reason、排序、同源决策、archive-first migrate、幂等、候选域外零触碰、既有 obsolete 语义保留；别名/sanitize/research 闭集；docs 六行矩阵/差异表/来源表；dogfooding 移除与保留；镜像/命令副本零漂移）；闭包硬门 C=`dc739dd32`→B=`419b2db1b`（`B^==C`），closure-verdict.json accept/Planned/final_path 7/7、closure-verdict-rerun.json accept/Implemented/7/7，HARD_GATE base `9c5b6398…` / end `419b2db1b…`（U4 重写）。**回归**：定向 22 模块 `--workers 4` → rc 1，4 failed / 197 passed；4 失败名全 ∈ 冻结基线 286（`baseline-failed.txt` sha256 `5fcf23e9…`），`LC_ALL=C comm -13` → **0 新失败**（`review-new-failures.txt` 0 B）；smoke 复跑 59 passed rc 0；公开面变化（init/render-agents/验证/清单）同趟更新调用方与测试；基线失败记为继承而非引入 | `test-evidence/review-{base,triage,targeted,targeted-failed,new-failures,smoke,mirrors}.txt`；`verification.md`；`test-evidence/closure-containment.txt`；`test-evidence/pkg6-gates.txt`；`git diff --name-status db0372394..8fa0823bd` |
| Segment verdict | `pass` | 正确性/范围/回归三判读成立；0 条本段独立开放发现（fresh-context 只读实现段子代理独立判读，无 finding；`plan.md` EAS +5 行 PLAN-EDIT minor 已声明；`generate-instructions.sh` 的 `tools-utils.py` 存在性守卫位于已声明 T041 路径上、为 C-09 夹具兼容所需，非范围漂移） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| none | — | — | — | 0 条本段独立开放发现 |

`final_path` 记录（抄录，不重算）：pass 7 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 7（来源：`test-evidence/closure-verdict-rerun.json`，claimed_status=`Implemented`，verdict=`accept`；`closure-verdict.json` 同 final_path 而 claimed_status=`Planned`）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `closure-acceptance-check.py --spec-dir .specify/specs/138-agent-support-rebalance --json --json-out test-evidence/review-arc.json`（退出 0）；两载体（`.specify/features.md` 138 行与 `.specify/features/138-agent-support-rebalance.md` `**Status**`）一致 |
| `final_path` record, copied verbatim (7/7) | pass 7 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 7 | `test-evidence/review-arc.json` / `review-arc-output.txt`（检查器原样输出，不重算） |
| Comparison verdict | `agree`（`verdict=accept` vs claim `Implemented`；`F-ACCEPTANCE` 未触发） | 检查器判定与 claimed status 比较 |
| Failed condition, on refusal | none（ARC 自身不拒绝；`Implemented → Ready for Review` 的拒绝来自代码段条件 (c)，见 §2.1；ARC 仍 `accept`/`agree`） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 68 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（`exit_code=0`，evidence 存在）；`flow_class=execution`。`final` 路径 7 条 = SC-001…SC-007（全 `pass`）；SC-008…SC-011 为 supporting（全 `pass`，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无未决 deferred 任务行（68 `[x]` / 0 open / 0 deferred；无 `[~]` 待 waive；`waived=[]`）**成立**；(b) 评审证据已产出（`review.md` + `code-review.md` + `test-evidence/review-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目 —— **不成立**（含 1 条 `blocking` 条目：`src/specify_cli/__init__.py:2367` manifest 驱动 legacy 清理/迁移路径遍历，独立只读验证器 confirm，`gate=deny`）；(d) 无 `final` 路径判据处于 blocked/deferred/fail（SC-001…SC-007 = 7/7 `pass`，`waived=[]`）**成立**。三真一假 → 迁移 **refused**，命名失败条件：**当前代码段记录含 1 条 `blocking` 条目**；报告代码子节与本结论记录阻断字面 **`blocking-unresolved`**；两载体保持 `Implemented`（不降级、不翻转）；按无人值守处置 halt-and-report，本次运行不呈现为 completed review；阻断项列于 §2.1，处置建议：有界修复路径规范化/containment 与两条 `important` 后重跑评审（records 轮转按 owner 规则归档）。

## Run Record — targeted tests, ARC, migration, records

- **Review interval**: `REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f`（commit `db0372394`，checkpoint 06 / implement 前）；`REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e`（commit `8fa0823bd`，implement integrate）；493 changed files（101 A / 195 D / 197 M）。其后 `1eed00b0a`（U4 implement records — 115 readings、`HARD_GATE_END_SHA` 重写为 close-out commit B、checkpoint 07）为 driver 记录（range 外）。
- **定向测试（`targeted-set-v1`，stage_base=8fa0823bd7fce9ac8c087cff47d00a51c581429e，22 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review-selection.txt`（`review-selected-paths.txt` 22 项）；`rc=1`；`4 failed, 197 passed in 7.25s`；失败名 `review-targeted-failed.txt`（4）；冻结基线 `baseline-failed.txt`（286 名，sha256 `5fcf23e9…`）；4 名逐条 `grep -Fx` ∈ 基线，`LC_ALL=C sort -u` 后 `comm -13` → **0 行**（`review-new-failures.txt` 0 B）；未跑全量（closure 槽位归 driver U6）。
- **Smoke 复跑**：4 新守卫 `--workers 4` → 59 passed in 6.92s，rc 0（`review-smoke.txt` / `review-smoke.rc`），与 `verification.md:125-127` 三键一致（`smoke_exit_code=0`，`smoke-2026-12-24.txt` 存在非空）。
- **Mirrors**：`python3 .specify/scripts/python/sync-mirrors.py --check` rc 0；`python3 scripts/python/regen-command-copies.py --check` rc 0（`review-mirrors.txt`）。
- **ARC**：迁移前 `review-arc.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=7 / total=7`、comparison `agree`；迁移未执行（`gate=deny` / `blocking-unresolved`），未产生 post-migration ARC；两载体保持 `Implemented`。
- **代码段**：base（explicit）/ triage=run / start（archive=`none`）/ 6 notes / receipt（493 changed / 151 judged / 342 skipped `generated` / 0 gap；lines +5316/-1709；`blocking_entries=1`；`verdict=blocked`）/ report（`gate=deny`，退出 1）/ capture（`skipped hat=framework`）。
- **状态迁移**：**refused**（`blocking-unresolved`，条件 (c)）；两载体 `Implemented` 未动；未翻转。
- **E3 证据**：`test-evidence/review.jsonl` 保留全文件恰 1 条 `row_type=stage-status`、`stage=review` 行（`status=ran`、`rc=1`、`passed=197`、`failed=4`、`new_failures=[]`、`selected_paths` 22 项、`selection_basis` targeted-set-v1 stage_base=8fa0823bd）。
- **PLAN-EDIT: none**；requirements/plan/contracts/tasks 任务行/代码/测试/镜像/glossary/journal.md 零修改；无 push；主仓脏文件未触；两载体保持 `Implemented`。

## 3. Findings (Process segment — problems & improvement targets)

> 过程段评审独立判读（fresh-context 只读子代理）：P0 0 / P1 6 / P2 5。制品段与实现段均 0 条独立开放发现（见 §2.2 / §2.3）；代码段意见见 `code-review.md`。

### F1 — implement.jsonl lacks verifier-dispatch rows for the seven package-verifier dispatches

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/138-agent-support-rebalance/test-evidence/implement.jsonl:1-3`（3 行：baseline / stage-status / u4-implement-115；`grep -c verifier-dispatch` = 0）；rule owner `.specify/skills/sdd-loop-driver/references/stage-prompts.md:104`；状态脊 § Implement WP Plan；`.specify/specs/138-agent-support-rebalance/checkpoints/07-implement.md:6`
- **Evidence** (verbatim quote):

  ```
  每次派发的读数在该阶段证据记录文件 `test-evidence/<stage>.jsonl` 中追加一行 `row_type: verifier-dispatch`，携带请求的墙钟上限、墙钟起点、实际经过时间、自上次 verdict 起的事件数、结果（`verdict` / `dead`）、原因（`wall-clock` / `no-progress` / `na`）
  ```

  and checkpoint 07:6 — `6 包 fresh-context verifier 全 pass（pkg1 11/11、pkg2 16/16、pkg3 14/14、pkg4 16/16、pkg5 复验 14/14 … pkg6 15/15）`; enumerated unrecorded dispatches (7): pkg1, pkg2, pkg3, pkg4, pkg5 attempt-1 (FAIL), pkg5-r2 (re-verify), pkg6. Contrast: `analyze.jsonl` has 13 rows (12 `verifier-dispatch` + 1 stage-status); feature 135's `implement.jsonl` has 12 `verifier-dispatch` rows.
- **Why it's a problem**: rule 119 is a MUST; skipping every per-package verifier row means fallback/death rates cannot be recomputed from the stage ledger, and the "6 package verifiers pass" claim rests only on ephemeral driver-tmp verdict files outside the spec tree (no verdict artifact under `test-evidence/`).
- **Proposed fix**: driver must append one `verifier-dispatch` row per verifier fork (including repair re-dispatches) to `implement.jsonl` and persist/copy verdict JSONs under `test-evidence/`; add a U4/checkpoint assertion that `implement.jsonl` includes `verifier-dispatch` rows when verifier forks ran.

### F2 — Rendered agent definitions ship `model: auto`, which host dispatch rejects at launch

- **Severity**: P1
- **Category**: Automation
- **Location**: `.qoder/agents/sdd-review-executor.agent.md:4`（`model: auto`）；`.specify/agents/templates/sdd-review-executor.agent.md:7`；`src/specify_cli/__init__.py:447`（`"model-tier": {"emit": "model"}`）；`.specify/specs/138-agent-support-rebalance/test-evidence/review-dispatch-fallback.txt`
- **Evidence** (verbatim quote):

  ```
  # agent_type=SDD Review Executor failed with: Model 'auto' is unavailable. (0 writes; 5/5 failed at launch)
  # Fallback per 137 precedent (F6): re-dispatched the same 5 bounded read-only assignments as agent_type=general-purpose
  ```

  with rendered `.qoder/agents/sdd-review-executor.agent.md:4` — `model: auto`; 20/20 `.specify/agents/templates/*.agent.md` carry `model-tier: auto`; 39/39 `.qoder/agents/*.agent.md` carry `model: auto`.
- **Why it's a problem**: every rendered Qoder subagent ships `model: auto`; the host rejects that model identifier at launch, so the shipped SDD Review Executor (and any similarly rendered team agent dispatched in-host) cannot start and callers must drop the template and re-dispatch as `general-purpose`, losing the template's role/tools/skills. Second occurrence across specs (137 F6).
- **Proposed fix**: emit no `model` for `"auto"` (or map to a concrete default) in Qoder mappings; guard rendered `.qoder/agents/*.agent.md` against `^model: auto`; document the legal values in the Qoder agent metadata reference.

### F3 — Watch window is silently stretched to `deadline + grace` whenever `DEADLINE_GRACE > 0`

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/skills/sdd-loop-driver/scripts/watch-target.sh:811-818`（also `:112` usage, `:294` default）；`.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:136-137`；`.specify/skills/sdd-loop-driver/references/watch-model.md:28,72-73`；状态脊 § 监听校准（`:121-124`）
- **Evidence** (verbatim quote):

  ```
  if [ "$ONCE" -eq 0 ] && [ "$DEADLINE_EPOCH" -gt 0 ] && [ "$DEADLINE_GRACE" -gt 0 ]; then grace_end=$((DEADLINE_EPOCH + DEADLINE_GRACE)) … [ "$window_end" -lt "$grace_end" ] && window_end=$grace_end
  ```

  and Recipe 3 (`dispatch-recipes.md:136-137`) — `--deadline-epoch <stage_deadline_epoch> --window 200 --interval 3 --deadline-grace 120 --iter <run_id>-w<NN>`; spine:122 — `plan p01（w04，--deadline-epoch + 默认 --deadline-grace 120 + --window 420）超过 420s 不返回；源码 watch-target.sh 在 DEADLINE_GRACE > 0 时把 window_end 扩展到 deadline+grace`.
- **Why it's a problem**: with a future absolute deadline, a bounded `--window` silently becomes a block until the stage deadline + grace; the framework's own Recipe 3 triggers it, stalling the plan dispatch (w04) and forcing an undocumented `--deadline-grace 0` workaround. Second spec affected (136, 138).
- **Proposed fix**: extend `window_end` past the requested window only when the deadline (or deadline + grace) actually falls inside that window; reconcile self-test 7d (`watch-target.sh:1073-1079`) and document the flag interaction in usage + `watch-model.md`.

### F4 — Registered branch without `worktree_path` is falsely reported `DEAD pid=branch-mismatch`

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/skills/sdd-loop-driver/scripts/watch-target.sh:613-617,712-714`；`.specify/skills/sdd-loop-driver/scripts/line-registry.py:633-634,640`；`.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:266-269`；状态脊 `:95-96`；`checkpoints/01-requirements.md:11`
- **Evidence** (verbatim quote):

  ```
  if [ -z "$REG_WORKTREE" ] || [ ! -d "$REG_WORKTREE" ]; then # A registered branch that cannot be verified is not a trusted identity. pid_alive=0; pid_state="branch-mismatch"
  ```

  and spine:96 — `p01（attribution 模式…）：verdict=DEAD pid=branch-mismatch（误判；registry 条目无 worktree_path，进程实际存活正常推进）→ 按 136/134 先例切 legacy 单目标模式`.
- **Why it's a problem**: a root line registered with `--branch` but without `--worktree-path` (allowed by `register` and Recipe 6) is declared DEAD even while its process is alive, forcing the driver to abandon attribution/registry mode (losing PID identity checks). Precedent 134/136/138.
- **Proposed fix**: in `watch-target`, treat missing/empty `worktree_path` as unverified (fall back to `project_dir`/`repo_root`) rather than `branch-mismatch`, or reject `--branch` without `--worktree-path` at register; update Recipe 6 and add a self-test.

### F5 — 47 open analyze MEDIUM/LOW findings have no disposition carrier

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/138-agent-support-rebalance/analyze-reports/round-03/findings.jsonl`（47 open rows）；`checkpoints/06-analyze.md:6`；`analyze-reports/round-03/report.md:82`
- **Evidence** (verbatim quote):

  ```
  59 findings：… 47 open 全 MEDIUM/LOW，**open C/H=0**
  ```

  and report:82 — `all remain status: carried, disposition: open.` Enumerated open IDs (30 MEDIUM / 17 LOW): A-01 A-02 A-03 A-04 A-05 A-06 C-01 C-02 C-03 C-04 C-05 C-06 C-08 C-09 C-11 C-12 D-01 D-02 F-01 F-02 I-01 I-02 I-03 I-07 I-08 I-10 I-11 I-12 I-13 I-14 I-15 I-17 I-18 I-19 I-20 I-21 I-22 I-23 I-24 I-30 I-31 I-32 U-01 U-02 U-03 U-04 U-05. Carrier check: none of these appears in tasks.md / verification.md / notes/ / `.specify/todo/` / 138 feedback files; no reason/owner/trigger recorded.
- **Why it's a problem**: the analyze gate passes on "open C/H = 0", leaving a large non-blocking residue with no disposition carrier; future readers cannot distinguish deliberate acceptance from forgotten work, and real defects in the residue (e.g., I-17 Commission Fidelity FR pointers, I-18 arithmetic mismatch, U-04 unspecified matrix source column) survive through closure untouched.
- **Proposed fix**: extend the analyze gate (`analyze-artifacts` skill + `analyze-report-check.py`) so every open MEDIUM/LOW carries an explicit disposition (deferred with reason/owner/trigger, accepted-risk with rationale, or a follow-up task/TODO) and surface that residue in review/verification.

### F6 — Requirements scaffold derives number+1 from the existing branch and attempts `git checkout -b`

- **Severity**: P1
- **Category**: Automation
- **Location**: `scripts/bash/create-new-requirements.sh:357-391,523-529`（mirror `.specify/scripts/bash/create-new-requirements.sh`）；`.specify/specs/138-agent-support-rebalance/test-evidence/scaffold.txt:2`
- **Evidence** (verbatim quote):

  ```
  live worktree check: branch 138-agent-support-rebalance exists; the script branch-scan rule would derive HIGHEST=138 -> NEXT=139 and would attempt git checkout -b 139-agent-support-rebalance; per brief fixed identity (138 / agent-support-rebalance) and no-branch-switch constraint, the script was executed in a branch-free sandbox view with specs max 137 (dummy specs/137-dummy), which resolves exactly to 138.
  ```

- **Why it's a problem**: the sdd-loop-driver creates the numbered worktree branch before requirements; the scaffold script then derives number+1 and tries to switch branches, forcing every loop feature to run the scaffolder in a fake branch-free sandbox and copy the file (documented stage deviation; same workaround in 137).
- **Proposed fix**: if the current branch already matches `^([0-9]+)-`, adopt that number/slug and skip `checkout -b`; or add `--number` / `--no-branch` flags; keep sandbox bypass out of the normal path.

### F7 — stage-runner.sh reads a relative prompt path after `cd "$PROJECT_DIR"`

- **Severity**: P2
- **Category**: Automation
- **Location**: `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh:193,309-312,381,394,438`；状态脊 `:182`
- **Evidence** (verbatim quote):

  ```
  驱动侧异常披露：两次 validator 批次因相对 prompt 路径致 exit 1（绝对路径重试成功）；stale status 误判已移入 attempts/；均非子代理缺陷
  ```

- **Why it's a problem**: when the driver passes a prompt path relative to its own cwd (outside `PROJECT_DIR`), the runner changes into `PROJECT_DIR` before opening the prompt and fails at CLI launch; this burned two validator batches in analyze and the disclosure has no evidence artifact beyond spine prose.
- **Proposed fix**: absolutize `PROMPT_FILE` (same rule as `_reg_prompt`) before `cd "$PROJECT_DIR"` and validate readability at startup; add relative-path dispatch to the runner checks/tests.

### F8 — State spine event timestamps invert git commit chronology

- **Severity**: P2
- **Category**: Documentation
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md:173,177,244,248`
- **Evidence** (verbatim quote):

  ```
  ## U2 — analyze round-02（3 并发只读 worker）— 2026-12-24T05:02Z
  ```

  vs line 170 commit `d3d41cf72` (05:08:15Z) and repair-r1 `7536a3b2a` (05:13:21Z); line 177 `05:30Z` vs repair-r2 `c4445f365` (05:36:07Z); line 244 `07:53Z` vs line 248 `07:33Z` and pkg5 commits `8f9d1bceb`..`4aba74453` (07:49:44Z–07:50:25Z; pkg4 last commit 07:32:45Z).
- **Why it's a problem**: the state spine is the single audit record, yet four event times invert narrative order and git chronology; for pkg4/pkg5 the recorded times cannot exclude that pkg5 writing overlapped pkg4 verification under the declared serial execution.
- **Proposed fix**: derive spine timestamps from machine clock/git commit times when appending; enforce non-decreasing event times with a check; correct these four entries.

### F9 — Preflight misrecords `.specify/source.json` snapshot provenance

- **Severity**: P2
- **Category**: Documentation
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md:81` vs `.specify/source.json:1-5`
- **Evidence** (verbatim quote):

  ```
  ⑤ 框架可用性：`.specify/` 在位，`.specify/constitution.md` 在位，`source.json` = framework spec-kit @ `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`（stamped 20261224T024741Z）—— ok
  ```

  actual worktree `.specify/source.json` (unchanged since base `9c5b6398f`): `{"framework": "spec-kit", "commit": "5d79f883c865e408ddadea83eae3303ebbe8ae4e", "stamped_at": "20261124T122737Z"}`.
- **Why it's a problem**: preflight provenance is misrecorded (the on-disk stamp is a month older than the feature base); the spine's "ok" cannot be trusted for snapshot provenance.
- **Proposed fix**: have preflight read and echo `.specify/source.json` verbatim; refresh/verify the stamp at line start or record its stale state explicitly.

### F10 — `validate-requirements.py` line count is +1 vs `wc -l` (`split("\n")`)

- **Severity**: P2
- **Category**: Automation
- **Location**: `.specify/scripts/python/validate-requirements.py:518`；`checkpoints/01-requirements.md:6`；`checkpoints/02-clarify.md:7`；状态脊 `:102-103,116-117`
- **Evidence** (verbatim quote):

  ```
  scanned = {"lines": len(text.split("\n")), ...}
  ```

  validator output `scanned: 385 lines` vs `wc -l` of the committed file = 384; `scanned: 387 lines` vs 386 actual.
- **Why it's a problem**: every copied line count in checkpoints/spine is +1 vs `wc -l`/`splitlines`, so reviewers and future cross-checks see a spurious discrepancy.
- **Proposed fix**: use `len(text.splitlines())` in `validate-requirements.py` (mirror copies too) and re-record counts or note the convention.

### F11 — Checkpoint 06 hash left as placeholder in the state spine

- **Severity**: P2
- **Category**: Documentation
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md:188`
- **Evidence** (verbatim quote):

  ```
  U4 判定：**PASS**；checkpoint 06（见 commit）；下一步 implement
  ```

  actual commit is `db0372394` ("U4 analyze records — checkpoint 06").
- **Why it's a problem**: the spine leaves a placeholder instead of the checkpoint commit hash, breaking the otherwise unbroken hash-per-checkpoint record (other checkpoints cite hashes at lines 105/119/138/152/165/270).
- **Proposed fix**: replace "（见 commit）" with `db0372394` and keep the convention.

## 4. What Worked — Preserve (Brief)

- 全阶段链按序执行、7 个 checkpoint 齐备（`13f5dcf1c`、`4fc43ced1`、`0bf315d90`、`49ae2203e`、`15b1e30f3`、`db0372394`、`1eed00b0a`），关键声明与制品核对一致：68/68 任务 `[x]`、两载体 `Implemented` 与 `Total Features` 132 = 132 行、`B^==C`、Input 逐字 310/440/`e7a4aa7e…`。
- Analyze 收敛纪律：3 轮 fresh-context worker + 12 个独立验证器（12 sent / 12 confirm），12 confirmed HIGH 全部以 digest match 关闭；record-03 遇到与已 fixed 重叠时如实停下并交驱动裁定（a2-01 折入 I-04、a1-06→I-27）；E3 `analyze.jsonl` 携带 12 条 `verifier-dispatch` 行、fallback 0。
- 修环与披露：pkg5 首验抓到真实 2 new failures（旧 `INSTRUCTIONS_HASHES`）→ repair-1 修复→复验 pass；pkg3 披露不可满足 guard 断言→pkg4 T049 修复；pkg4 PLAN-EDIT minor 声明并重算 snapshot（403 / `a366a9b9…`）与计数同步。
- 收口硬门与 U4/115 次序正确：候选树 C 上 closure `accept`/Planned/7/7 → close-out B `B^==C` 两载体同趟翻转 → 树 B 独立复跑 `accept`/Implemented/7/7 → U4 重写 `HARD_GATE_END_SHA=B` 并复跑 115 守卫（14 passed / 2 failed 均 ∈ 基线 286、new 0），六项落 `driver-u4-implement-115.json`。
- 范围闭合与预算：`outside=0`（563/583 路径全归类）、唯一 `--full` baseline 槽位（286 names、sha `5fcf23e9…`）只消耗一次、镜像/命令副本 `--check` rc 0。
- 子代理失败透明披露：5 个 `SDD Review Executor` 派发失败零写入→ `general-purpose` 只读重派，写入 `review-dispatch-fallback.txt`，未夹带实现作者上下文。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **Concrete default model for host-dispatched agents** — Target: `.specify/agents/templates/*.agent.md`（20 files，`model-tier: auto`；source: `agents/` template layer）. Change: pick a concrete default or `none` for host-dispatched agents so rendered `.qoder/agents/*.agent.md` no longer emits `model: auto`. Source: F2. Expected impact: fresh-context executor dispatches launch instead of failing at startup.

### 5.2 Command Prompt Improvements

- **Watch flags recipe matches bounded-window semantics** — Target: `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:136-137`（Recipe 3）. Change: stop pairing a far-future `--deadline-epoch` with default `--deadline-grace 120` unless the deadline falls inside the window, and document the interaction. Source: F3. Expected impact: bounded windows return RUNNING on schedule without an undocumented `--deadline-grace 0`.
- **Register recipe requires worktree_path with branch** — Target: `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:266-269`（Recipe 6）. Change: move `--worktree-path` out of the optional group when `--branch` is used (or document unverified fallback). Source: F4. Expected impact: attribution watchers stop falsely declaring live lines DEAD.
- **Enforce verifier-dispatch rows in implement stage** — Target: `.specify/skills/sdd-loop-driver/references/stage-prompts.md:104`（rule 119）. Change: add an explicit reminder/enforcement that implement package verifier forks append `row_type: verifier-dispatch` rows to `implement.jsonl` and persist verdict JSONs under `test-evidence/`. Source: F1. Expected impact: per-package verifier readings become recomputable from the stage ledger.

### 5.3 Automation / Script Improvements

- **Stop emitting `model: auto` in Qoder agent renders** — Target: `src/specify_cli/__init__.py:447`（`model-tier` → `model` mapping）+ `.qoder/agents/*.agent.md` + a guard test. Change: emit no `model` for `"auto"` (or map to a legal concrete default), add a rendered-output guard against `^model: auto`, and document legal values in the Qoder metadata reference. Source: F2. Expected impact: rendered SDD team agents can be dispatched in-host.
- **Fix watch-target window extension** — Target: `.specify/skills/sdd-loop-driver/scripts/watch-target.sh:811-818`（and `:112` usage）. Change: extend `window_end` only when the deadline (or deadline + grace) actually falls inside the requested window; reconcile self-test 7d (`:1073-1079`). Source: F3. Expected impact: bounded windows stay bounded with any future deadline.
- **Treat missing `worktree_path` as unverified, not branch-mismatch** — Target: `.specify/skills/sdd-loop-driver/scripts/watch-target.sh:613-617,712-714` + `.specify/skills/sdd-loop-driver/scripts/line-registry.py:633-640`. Change: fall back to `project_dir`/`repo_root` for the branch check or reject register without `worktree_path`; add a self-test. Source: F4. Expected impact: no false DEAD for valid registered lines.
- **Scaffold adopts the current numbered branch** — Target: `scripts/bash/create-new-requirements.sh:357-391,523-529`（mirror `.specify/scripts/bash/create-new-requirements.sh`）. Change: when the current branch matches `^([0-9]+)-`, adopt that number/slug and skip `checkout -b`; or add `--number` / `--no-branch`. Source: F6. Expected impact: loop features stop needing a fake branch-free sandbox.
- **Absolutize stage-runner prompt path before cd** — Target: `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh:193,309-312,381,394,438`. Change: resolve `PROMPT_FILE` to absolute at startup and validate readability before `cd "$PROJECT_DIR"`. Source: F7. Expected impact: relative prompt paths no longer kill validation batches.
- **Line count convention in validate-requirements** — Target: `.specify/scripts/python/validate-requirements.py:518`. Change: use `len(text.splitlines())` and note the convention (mirror copies too). Source: F10. Expected impact: checkpoint line counts match `wc -l`.

### 5.4 Workflow Improvements

- **Disposition carrier for analyze open MEDIUM/LOW residue** — Target: `.specify/skills/internal/analyze-artifacts/` + `.specify/scripts/python/analyze-report-check.py`. Change: require each open MEDIUM/LOW to carry a disposition (`deferred` with reason/owner/trigger, `accepted-risk` with rationale, or follow-up task/TODO) and surface the residue in review/verification. Source: F5. Expected impact: residue is distinguishable from forgotten work and carried into later stages.
- **Spine append discipline (verifier rows + monotonic timestamps)** — Target: driver U4/spine append path (`.specify/skills/sdd-loop-driver/`). Change: enforce verifier-dispatch rows for verifier forks and machine-clock monotonic event times. Source: F1, F8. Expected impact: the state spine becomes an auditable, monotonic ledger.

### 5.5 Documentation Improvements

- **Correct state spine records** — Target: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md`（lines 81, 173/177/244/248, 188 — feature line state, not a spec-kit template）. Change: fix the four inverted timestamps, echo `.specify/source.json` verbatim in preflight, replace the checkpoint-06 placeholder with `db0372394`. Source: F8, F9, F11. Expected impact: the line record is chronologically consistent and provenance-true.
- **Document watch window/deadline interaction** — Target: `.specify/skills/sdd-loop-driver/references/watch-model.md:28,72-73` + `watch-target.sh:112` usage. Change: state when the deadline/grace extension applies and how `--deadline-grace 0` behaves. Source: F3. Expected impact: operators can predict window returns.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | Concrete default model for host-dispatched agents | `.specify/agents/templates/*.agent.md` / `src/specify_cli/__init__.py` render mapping | F2 |
| P1 | Fix watch-target window extension to deadline+grace | `.specify/skills/sdd-loop-driver/scripts/watch-target.sh` | F3 |
| P1 | Treat missing `worktree_path` as unverified | `watch-target.sh` / `line-registry.py` | F4 |
| P1 | Disposition carrier for analyze open MEDIUM/LOW residue | analyze-artifacts skill / `analyze-report-check.py` | F5 |
| P1 | Scaffold adopts current numbered branch | `scripts/bash/create-new-requirements.sh` | F6 |
| P1 | Implement verifier-dispatch rows in stage ledger | `stage-prompts.md` / driver U4 append path | F1 |
| P2 | Absolutize stage-runner prompt path | `stage-runner.sh` | F7 |
| P2 | Monotonic spine timestamps + correct records | `.specify/state/138-agent-support-rebalance.md` | F8, F9, F11 |
| P2 | Line count convention | `scripts/python/validate-requirements.py` | F10 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 136/137 具名建议标题先例，无 register 登记义务；状态脊路径与 `.specify/source.json` 为仓库相对/绝对双写。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.**

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
