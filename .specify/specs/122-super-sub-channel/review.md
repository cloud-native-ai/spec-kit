# SDD 评审报告：122-super-sub-channel（Super↔Sub Communication Channel · 协议优先 + stdio 回退）

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=15beae857cb39f5b7f7ef4695e74940afee4b475`；`REVIEW_HEAD=2d30f1b415ae53a8f8a361e4cacf73d3dce53c51`（implement 区间；本报告全部比对按该区间执行，与 checkpoint 07 的声明一致）。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文；严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`，代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 122 / `122-super-sub-channel` |
| Requirement Name | Super↔Sub Communication Channel（协议优先 + stdio 回退） |
| Related Feature | Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退） |
| Repository | `spec-kit`（本仓自应用；框架特性线） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git`（gitee）与 `git@github.com:cloud-native-ai/spec-kit.git`（github），均为 SSH remote，无法渲染 `blob/` HTTPS 链接 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 2d30f1b41` 为空（该提交未推送）。本报告用仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `122-super-sub-channel` |
| Commit SHA | `2d30f1b415ae53a8f8a361e4cacf73d3dce53c51`（short `2d30f1b41`）；评审运行时 HEAD 为 `8c7f18468`（checkpoint 07），比对仍固定在声明的 REVIEW_HEAD |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/122-super-sub-channel` |
| Review Date | 2026-12-09 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC） |
| Environment | Linux x64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `2d30f1b41`（评审时未推送） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 416 | `.specify/specs/122-super-sub-channel/requirements.md` | 35 FR / 13 SC / 24 验收场景 / 10 RS / 7 EP |
| plan.md | 466 | `.specify/specs/122-super-sub-channel/plan.md` | 设计、Constitution Check、4 条 Decision Tensions、预期制品集、镜像义务 |
| research.md | 641 | `.specify/specs/122-super-sub-channel/research.md` | A2A/ACP 事实、可表示性缺口、qodercli 实测、7 条调研问题 |
| data-model.md | 111 | `.specify/specs/122-super-sub-channel/data-model.md` | E-1…E-4 记录形态与关系不变量 |
| quickstart.md | 146 | `.specify/specs/122-super-sub-channel/quickstart.md` | 四个可判定场景 |
| contracts/ ×6 | 395 | `.specify/specs/122-super-sub-channel/contracts/` | 82 条款 C-001…C-082 |
| feature-ref.md | 128 | `.specify/specs/122-super-sub-channel/feature-ref.md` | 共享交付根与 FR→条款映射 |
| tasks.md | 472 | `.specify/specs/122-super-sub-channel/tasks.md` | 62 任务行（61 `[X]` + 1 `[~]`）、Tests Mode ON、82 绿点 |
| verification.md | 643 | `.specify/specs/122-super-sub-channel/verification.md` | 7 个红跑块、SC 矩阵、DoD、smoke、证据记录、记录式硬门界 |
| checkpoints/ 01–07 | 406 | `.specify/specs/122-super-sub-channel/checkpoints/` | 七阶段断点（五部分结构） |
| test-evidence/ + notes/ | — | `.specify/specs/122-super-sub-channel/test-evidence/`、`notes/` | 红/绿读数、closure 载荷、改前测量、各专项读数笔记 |
| code-review.md | — | `.specify/specs/122-super-sub-channel/code-review.md` | 代码段记录（回执 110/19/91/0，gate=allow，段裁决 `not-evaluated`） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence | Deviation from prescribed flow? |
|---|--------------|----------|---------------------------------|
| 1 | requirements（31 FR / 13 SC）+ 修复补齐强制节 | commits `d0a5cc745`、`069c191e5`；`test-evidence/requirements-repair1-gates.txt` | 是：自跑 validator 绿而 `pre-analyze-check` exit 2（缺两节）→ 一次修复派发 |
| 2 | clarify（Mode A；保留新建 Feature 122） | commit `86ba8fb54`；checkpoint 02 `76d69619a` | 否（clarify 正常） |
| 3 | plan + 6 契约（79→82 条款） | commit `5876a488e`；checkpoint 03 | 部分：overlap-check 判 `overlap`（64 处），驱动侧人工裁决为「无活写者」 |
| 4 | analyze 第 1 轮（4 worker）→ 门红（C1 + H31）→ 上游修复 + E4 重定基线 | `test-evidence/analyze/merged-report.md`；commits `670e51165` 等 | 是：回环修复路径（设计内） |
| 5 | analyze 第 2 轮（C0/H15）→ 修复 + 第二次重定基线 | `merged-report-r2.md`；commit `863ad2a3c` | 是：同上 |
| 6 | analyze 第 3 轮（C0/H3）→ 修复 → 第 4 轮（C0/H0）；checkpoint 06 | `merged-report-r4.md`；commit `15beae857` | 收敛轨迹 32→15→3→0 |
| 7 | tasks（62 行；Tests Mode ON；82 绿点收口在 Polish） | commit `fd391a7e9`；checkpoint 04 | 是：绿点不能按故事分散（`green-cross-phase`），统一收口 |
| 8 | checklist + analyze 后修复 → 阶段链完成 | checkpoint 05；`ba8b400e2` / `221529246` / `2cbba42df` / `4d6177909` / `cf4147b0b` | 否 |
| 9 | implement pkg1–pkg6（串行写-独）；pkg3 fail→retry→pass；A-11 驱动裁定 | commits `1dfb4bcc8` … `5cf72e4ae`；checkpoint 07 | 是：pkg3 一次重试；A-11 裁定替代执行 |
| 10 | implement 收尾：closure 载荷 + 身份行 + 两载体 Planned→Implemented（单提交） | commit `2d30f1b41`；`test-evidence/closure-verdict.json`、`stage-evidence-index.md` | 否（按 115 规则） |
| 11 | 驱动 U4：END 行重写 + 引擎复跑 + 硬门守卫 | commits `10d08477c`、`5c7ea557d`；`u4-rerun.json`、`u4-hard-gate-reading.json` | 是：守卫 15/16，唯一失败为基线既有（见 F4） |
| 12 | review（本次）：四段 + ARC；定向集复跑 79/79；硬门复跑 15/1（同基线） | `test-evidence/review-*.{txt,json,jsonl}`；`review-closure-reading.json` | — |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | 阻断 spec-kit 的正确使用或造成静默腐化；须在下一份 spec 前修复 |
| P1 | 9 | 跨 spec 反复出现的摩擦；当前每个 spec 编写者都在付这笔成本 |
| P2 | 6 | 生活质量问题；在多个 spec 上累积收益 |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 7 |
| Workflow | 3 |
| Documentation | 5 |

**P0 校验状态**：No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `15beae857cb39f5b7f7ef4695e74940afee4b475` | 显式 `--since`（驱动声明的 REVIEW_BASE） |
| Head commit | `2d30f1b415ae53a8f8a361e4cacf73d3dce53c51` | 运行开始固定的 HEAD（REVIEW_HEAD） |
| Base source | `explicit` | `git-delta-review.sh base --since 15beae857 --head 2d30f1b41` |
| Renderer mode | `renderer: text` | 记录头标记（agent 非交互调用，无 TTY） |
| Changed / judged / skipped / gap files | 110 / 19 / 91 / 0 | 回执块逐字段抄录，未重算 |
| Segment verdict | `not-evaluated` | 91 个跳过分（77 non-code-file + 8 generated + 6 size-guard）不计覆盖信用（C-37）；0 blocking |
| Gate verdict | `allow` | `report --summary --file ...` 退出 0（0 blocking / 0 important） |
| Reason, when one applies | 6 个大型测试模块按 size-guard 聚焦未逐行读（各 507–1462 行），85 个 spec/证据/镜像文件按 non-code-file（77）或 generated（8）跳过；跳过合法但不构成覆盖信用（C-37），故段裁决为 `not-evaluated` 而非 `pass` | 回执 `file.NNN.reason` |
| Uncommitted scope | 评审运行时工作树含 8 个未提交文件（本阶段证据 `review-targeted.*`、`review-hard-gate.*`、`review-smoke.json`、`review-closure-reading.json`、`review.jsonl`、`code-review.md` 等）；披露、不据此下结论 | 回执 `uncommitted_scope=8` |
| Record | `.specify/specs/122-super-sub-channel/code-review.md` | 非交互五步路径产出（base/triage/start/note/receipt；capture 按框架帽 `skipped hat=framework`） |
| Archive | `none` | 首次运行 |

代码段结论：**没有 blocking / important 级缺陷**；2 条 suggestion（写入端仅文本钉住；sidecar 缺失时静默丢弃通道字段）、1 条 praise（探测脚本的只读性与零副作用行为测试）。字段级明细在记录内，本槽位不重述。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 32 members: 13 规格阶段成员（requirements / plan / research / data-model / quickstart / 6 contracts / feature-ref / verification）+ 9 feature-delivery（owner 页 ×2、channel-probe.py、run-agent SKILL.md、dispatch-preflight.md、dispatch.sh、stage-runner.sh、dispatch-recipes.md、design.md）+ 8 pinned-test（6 contract + 1 integration + fixtures/channel/）+ 2 lifecycle（features.md、features/122 详情）— 即 `plan.md` § Expected Artifact Set（与 § Project Structure 的并集） | 推导规则 owner：`shared/workflow/acceptance-hardening.md` § Review Composition；成员表：`plan.md:155-190` |
| Coverage line | 32 / 32 | 逐成员 `test -e`（本评审独立复验） |
| Missing members | none | — |
| Segment verdict | `pass` | 期望集 32/32 在位；无 P0；下列 P1/P2 findings |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/122-super-sub-channel/verification.md` | n/a（缺陷是两条读数的**缺位**，见 A1） | 缺位本身没有行；证据行号给在 plan 的强制句与 verification 的既有读数上 | A1：plan 两处 Decision Tension 明确要求实现阶段在 verification.md 记录的两项传感器读数缺失 |
| P1 | `.specify/specs/122-super-sub-channel/verification.md` | 508 | 有行号 | A2：DoD-5 的状态字面量 `pending` 不在封闭六值状态集内 |
| P2 | `.specify/specs/122-super-sub-channel/verification.md` | 270（与 469 对照） | 有行号 | A3：T033 声明 SC-008 按 `not-applicable` 记录，而 SC 矩阵写 `SC-008_status=pass`，且 `not-applicable` 同样不在封闭集内 |

**A1（P1）— plan 强制的两项传感器读数未落 verification.md**

- **Severity**: P1
- **Location**: `.specify/specs/122-super-sub-channel/plan.md:104`、`:115`（义务）；`.specify/specs/122-super-sub-channel/verification.md`（缺位）
- **Evidence**（逐字）：
  ```
  plan.md:104  **该牺牲的传感器**：`revision_trigger` 定义的悬空指针计数——本线没有为它单列 SC，实现阶段 MUST 在 `verification.md` 记录「`capability_probe_ref` 悬空计数」（本线不新增 SC，SC 集合由 requirements 拥有）。
  plan.md:115  ……其传感器与重开条件由 `revision_trigger` 定义，实现阶段 MUST 在 `verification.md` 记录派发记录缺失通道字段的计数。
  ```
- **Why**: 两条 MUST 是本特性两个承重决策（T-003 指针跨文件解析、T-004 不加 instructions 常驻节）的唯一可观测传感器；缺位使这两个决策在验收记录里没有读数，重开条件无法被触发。
- **Proposed fix**: 在 `verification.md` 增加两行读数（悬空 `capability_probe_ref` 计数；派发记录缺失通道字段计数），各自给出命令、范围与读数（即使为 0 或「本线无真实派发记录」也须具名）；随后在 fix 提交里同步 SC 矩阵不变。

**A2（P1）— DoD-5 使用了封闭六值集之外的 `pending`**

- **Severity**: P1
- **Location**: `.specify/specs/122-super-sub-channel/verification.md:508`
- **Evidence**（逐字）：
  ```
  | DoD-5 | pending（驱动 closure 槽位） | 全量名字级零新增失败比较归驱动 closure block（review 后、合并前）：`final_failed.txt` vs `baseline-failed.txt` 的 `comm -13`；本包禁止第二次全量 |
  ```
- **Why**: 状态值域 owner（`shared/workflow/acceptance-hardening.md` § Verification Vocabulary）把集合封闭为 `pass`/`fail`/`partial`/`blocked`/`deferred`/`unknown`，并规定 DoD 行不得收窄（更不得扩宽）值域；`pending` 是第七个值。正确取值应为 `deferred`（supporting 路径允许）并携带推迟理由。
- **Proposed fix**: 把 DoD-5 状态改为 `deferred` 并保留现有理由句；若需要在模板层预防，在 `templates/verification-log-template.md` 的 DoD 段加一行（按指针引用 owner 值域）。

**A3（P2）— SC-008 的 `not-applicable` 声明与 SC 矩阵 `pass` 不一致**

- **Severity**: P2
- **Location**: `.specify/specs/122-super-sub-channel/verification.md:270`（T033）、`:469`（SC 矩阵）
- **Evidence**（逐字）：
  ```
  :270  ……前件不成立，故该条按 `not-applicable` 记录。
  :469  SC-008_status=pass
  ```
- **Why**: 同一文件对同一条 SC 给出两个读法；`not-applicable` 不在封闭六值集内，而最终矩阵取 `pass`（前件不成立时的空真读法）——真正的缺陷是 T033 的措辞残留。
- **Proposed fix**: 把 T033 的措辞改为「前件不成立；按 `pass` 记录（空真），并以副本计数 = 0 为读数」，与 SC 矩阵一致。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `15beae857cb39f5b7f7ef4695e74940afee4b475` | 显式（REVIEW_BASE） |
| Head commit | `2d30f1b415ae53a8f8a361e4cacf73d3dce53c51` | 运行开始固定（REVIEW_HEAD） |
| Base source | `explicit` | `git-delta-review.sh base` 报告 |
| Smoke command | `python3 scripts/python/channel-probe.py --cli qodercli` | `verification.md` § Smoke record |
| Smoke exit code | 0 | 本评审独立复跑（`test-evidence/review-smoke.json`，rc=0，读数 `unsupported` / `transport-conflicts-completion-path` / `carrier_shape=stdio-protocol`） |
| Smoke evidence path | `.specify/specs/122-super-sub-channel/test-evidence/smoke-channel-probe.json` | 存在且非空（`smoke-channel-probe-compare.txt` 为同日三次逐字节比较） |
| Scope and regression verdict | **通过**：delta 的 110 个文件全部可归入预期制品集成员或任务要求的证据/读数文件（无范围外产物）；7 个测试模块复跑 79/79、失败名单 0 条；硬门守卫复跑 15 passed / 1 failed，唯一失败在冻结基线内；8 对镜像 `diff -q` 全 0、`sync-mirrors.py --check` rc=0；T051 `[~]` 的理由成立（全量槽位属驱动 closure，implement 内禁止第二次全量） | 本评审实测 + 回执 |
| Segment verdict | `pass`（含 P1×1 / P2×1 findings） | 结论只对本段问题作答 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P1 | `.specify/specs/122-super-sub-channel/verification.md` | 445–447、182；`notes/quickstart-run.md:21` | 有行号 | I1：SC-002（final path）以夹具派生记录代替「任取一条本特性引入后产生的派发记录」，真实派发面上通道承载记录数为 0 |
| P2 | `.specify/specs/122-super-sub-channel/verification.md` | 466（与最终树对照） | 有行号 | I2：SC-007 结构审计的分母是审计时点的 190 文件，判定树最终为 197 文件，7 个审计后文件未进审计分母 |

**I1（P1）— SC-002 的测量对象与判据文字不符（夹具记录代替真实派发记录）**

- **Severity**: P1
- **Location**: `.specify/specs/122-super-sub-channel/verification.md:445-447`（SC-002 pass 行）、`:182`（T026 持久面读数）、`.specify/specs/122-super-sub-channel/notes/quickstart-run.md:21`（披露）
- **Evidence**（逐字）：
  ```
  requirements.md:322  **SC-002**: 通道选择可判定：任取一条本特性引入后产生的派发记录，通道身份与选择理由字段非空、可解析……
  verification.md:446  SC-002_value=通道身份/选择理由/能力读数指针三字段在夹具记录上非空可解析；……
  verification.md:182  既有派发日志目录 `.specify/agents/execution/logs/*.attempt`：通道承载记录数 = 0，其中 stdio 且理由缺失 count = 0（期望 0）
  notes/quickstart-run.md:21  本特性线（122）没有产生过一条真实派发记录……
  ```
- **Why**: 判据指名「本特性引入后产生的派发记录」，而 final path 的 pass 读数取自夹具派生记录；持久派发面本身零条通道记录，因此该判据的指名对象在本树下不存在。测量在另一个对象上是真实的、且在 notes 中被披露，但 SC 行的 `pass` 读法超出了判据文字的支持范围——这正是「测量对象被替换」型验收不诚实，而不是「没有测量」。写入端（`dispatch.sh` / `stage-runner.sh`）已经具备产出真实记录的能力，一次临时目录内的真实写入即可消解该缺口，无需等协议通道。
- **Proposed fix**: 用已提交的两个写入端在临时目录产生一条真实的 attempt/sidecar 记录（设置 `DISPATCH_CHANNEL*` 前缀），把该记录路径作为 SC-002 的第一证据；若决定不改判据而以夹具为准，则须在 SC 行明文写「判据文字的『派发记录』按夹具派生记录读」并把该读法回写到 `requirements.md`（那是一次需求变更，归后续阶段而非 review）。

**I2（P2）— SC-007 结构审计分母与最终判定树不一致**

- **Severity**: P2
- **Location**: `.specify/specs/122-super-sub-channel/verification.md:466`
- **Evidence**（逐字）：
  ```
  SC-007_value=全量变更集 190 文件，审计范围 18 文件；FR-021 的 8 个成员逐成员引入文件计数全为 0；……
  ```
- **Why**: 按 requirements 的度量口径，变更集 = `BASELINE..HEAD` 的并集；最终判定树（REVIEW_HEAD）的变更集为 **197** 文件（本评审实测 `git diff --name-only 1b1174e5f..2d30f1b41 | wc -l` = 197），审计时点为 190。7 个审计后新增文件全部是 docs/evidence（收尾提交的 5 个 + 两处证据），**没有**框架源、镜像或注册表路径，因此机制风险为零；缺陷是封闭声明（「变更集内逐成员引入计数 = 0」）的分母是过期读数。
- **Proposed fix**: 在 `verification.md` 用测试模块既有的 `_mechanism_counts` 在最终树上复算一次并更新分母（或至少在行内写明「审计覆盖树 = `<sha>`；其后新增文件均属 docs/evidence 类」）。

### 2.4 Acceptance Reality Check（ARC）

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `.specify/features.md` 122 行与 `.specify/features/122-super-sub-channel.md`（两载体一致） |
| `final_path` record, copied verbatim (7/7) | pass **7** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **7** | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/122-super-sub-channel --json`（本评审复跑，退出 0；载荷存 `test-evidence/review-closure-reading.json`） |
| Comparison verdict | `agree` | checker `verdict=accept` 与声明 `Implemented` 相符；`pass` 桶非零，`F-ACCEPTANCE` 不触发 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读：`completion_conditions` 四项全真（`no_open_rows` / `status_row_per_criterion` / `every_final_path_pass` / `smoke_record_pass`）；`tasks` 61 closed / 1 deferred / 0 open；`waived=[]`。ARC 为确定性程序的原样抄录，本报告不重算任何桶。

**总体 verdict：pass**（四段均得结论：过程 pass、制品 pass、实现 pass、代码 not-evaluated + gate allow；ARC agree；P0 = 0）。

## 3. Findings — 过程段（Problems & Improvement Targets）

### F1 — requirements 自跑 validator 绿而确定性门判 input error，强制节集合无交叉检查

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `scripts/python/validate-requirements.py`（六项检查）与 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（强制节集合）
- **Evidence**（逐字）：
  ```
  requirements-validator.txt: status: ok
                              [id-contiguous] pass (0)   （六项检查全 pass，0 error / 0 warning）
  state spine § STAGE RESULT — requirements: U4 判定：未完成（门失败）——pre-analyze-check.py --stage requirements --repo <worktree> 退出码 2：input error: requirements.md carries no § Runtime Stack & Dependency Ownership
  ```
- **Why**: 阶段子代理自报 green 并给哨兵，门在 U4 才暴露缺口，每次都要多花一次修复派发（本线 repair1 即此成本）。
- **Proposed fix**: 在 `scripts/python/validate-requirements.py` 增加强制节存在性检查（或让 requirements 命令在出口前调用 `pre-analyze-check.py`），把缺口左移到阶段内。

### F2 — overlap-check 缺「历史 vs 活写者」维度，plan 阶段结构性恒红

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/scripts/overlap-check.py`
- **Evidence**（逐字，来自 `test-evidence/plan-overlap.json`）：
  ```
  {"decision": "overlap", "current_spec": "122-super-sub-channel", "checked_specs": ["122-super-sub-channel", "001-unify-command-handoffs", ...], ...}
  ```
  驱动裁决记录：`全部 64 处重叠的对象都是已终态/历史交付面或目录级 nested（非同路径）；本线是这些路径当前唯一的活写者`（state spine § overlap_adjudication）。
- **Why**: 在成熟框架里，任何触及共享 owner 页的特性都会与数十个历史特性「重叠」；脚本的比较面无法表达「历史 vs 活」，CLARIFY 时点结构性为空、PLAN 时点结构性恒红，门失去判别力，只能靠驱动人工裁决。
- **Proposed fix**: 给 `overlap-check.py` 增加活写者过滤（读 line registry 的 `write_line`/`owned_paths`，worktree 不存在的线判历史）或分两层输出（historical / live）。

### F3 — Wrap-up 引擎跨线结算 run-determination 记录

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `scripts/python/run-determination.py`
- **Evidence**（逐字，state spine）：
  ```
  已知偏差: ① clarify wrap-up 引擎结算了**另一条线**的 run-determination 记录（121a 的 `settled_at` / `reason`），已随 d8021a663 具名提交
  跨线结算（与 clarify / plan 同型的框架行为）: run-determination 在本阶段再次结算了**另一条线**的记录 `r20261202T111000Z-120a`（`not_evaluated`）
  ```
  ```
  本评审执行 determine 时同样发生：settled previous run 115-closure-hard-gate-review-r2-20261207T133000Z: accepted
  ```
- **Why**: 一个线的 wrap-up 触碰另一条线的记录，违反并发开发安全的「单一所有者状态」边界，且已在三条不同阶段（121a / 120a）与本评审的 review determine（115）重复出现——同一缺陷至少四次复现。
- **Proposed fix**: `run-determination.py --action determine` 的扫描范围加入 run-id / line 过滤，禁止结算非本 run 的记录。

### F4 — 115 收尾硬门守卫在 master 上自带一条红测，条文无「既有失败」豁免口

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `tests/contract/test_closure_hard_gate.py`、`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（114）/（115）
- **Evidence**（逐字）：
  ```
  u4-hard-gate-reading.json: "result": "15 passed, 1 failed", "failed_test": "...test_u4_additive_readings_present", "pre_existing_in_baseline": true
  baseline-failed.txt:17  tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present
  失败断言：AssertionError: nothing may sit between the 114 paragraph and the 115 paragraph; found '**阶段增补读数（114）**：…（完整块见 `test-evidence/review-hard-gate.txt`）'
  ```
  本评审独立复跑：`15 passed, 1 failed`，失败项同一。
- **Why**: 任何特性的 implement U4 都会遇到「守卫非绿」，而 115 条文没有既有失败的豁免口——驱动只能做具名归因后放行，门从「确定性判据」退化为「解释性判据」。
- **Proposed fix**: 在 master 修复 114/115 段落相邻性（或把该断言改为允许 119 段落插入）；在此之前，给 115 条文补一个与 baseline-failed 对账的具名豁免分支。

### F5 — US4/US5 的 red-first 只能在 BASELINE 临时检出里重演

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/122-super-sub-channel/verification.md` § T028 / § T037
- **Evidence**（逐字）：
  ```
  为使 red-first 判据可如实复现，同一测试模块在 **BASELINE 的临时检出**（`git worktree add --detach … 1b1174e5f` + 拷入该模块）中运行
  ```
- **Why**: 任务图把 US4/US5 的测试作者行排在 US1–US3 的产品行之后，红跑在作者时点不可能发生；只能靠一次 worktree 检出把测试搬回改前树重演。红先证据因此是「事后重建」而非「当时观测」，且多出一次整树检出的重仪式成本。
- **Proposed fix**: 在切包/任务生成规则（`skills/internal/create-tasks/SKILL.md` 或 `skills/external/sdd-loop-driver/references/decomposition-model.md`）明确：同一交付面的「测试作者 → 红跑 → 实现」必须同包相邻，跨故事引用未落地制品时把测试作者行提前到首个产品行之前。

### F6 — 唯一测试入口在本 worktree 解析不到 pytest，靠每阶段人工置 `SPECKIT_PYTHON`

- **Severity**: P1
- **Category**: Automation / Scripts
- **Location**: `scripts/bash/run-tests.sh`（`resolve_python`）；`.specify/specs/122-super-sub-channel/tasks.md:86`
- **Evidence**（逐字）：
  ```
  error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)
  ```
- **Why**: 每个阶段都必须显式携带 `SPECKIT_PYTHON=/usr/bin/python3`，忘带即无法采集任何红/绿读数（tasks 阶段已专门记录为前提）；这是入口工程问题，不是使用者问题。
- **Proposed fix**: `resolve_python` 的候选序加入 `/usr/bin/python3`（或读一个项目级解释器声明），并在候选失败时把尝试列表和每个候选的失败原因打印出来。

### F7 — 带归属参数的 watcher 对「仓内 worktree」判假阳性 DEAD

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/scripts/watch-target.sh`、`scripts/line-registry.py`
- **Evidence**（逐字，state spine）：
  ```
  ① 带 `--line-id/--run-id/--registry` → `verdict=DEAD pid=branch-mismatch`（**假阳性**：registry 条目带 `branch=122-super-sub-channel` 但 `worktree_path` 为空——worktree 位于仓内 `.specify/.tmp/`，而 line-registry 要求 worktree_path 在 repo_root/project_dir 之外……）
  ```
- **Why**: HR11 规定 worktree 落仓内 `.specify/.tmp/`，与 registry 的「worktree_path 必须在 repo 外」约束互斥，归属模式在本仓不可用，只能回退 legacy 单目标监听。
- **Proposed fix**: registry 与 watcher 对仓内 worktree 统一口径（允许 `repo_root/.specify/.tmp` 前缀，或把 worktree_path 记为相对路径）。

### F8 — 观察者窗口哨兵未定义，w1/w4 以 exit=0 sentinel=0 收场

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `scripts/python/journal-utils.py` 与 observer 派发配方
- **Evidence**（逐字，state spine）：
  ```
  观察者 w1: 退出记录 exit=0 sentinel=0（末行非 OBSERVER-DONE），但 journal 22 行已写入、显式异常行齐备
  ```
- **Why**: 窗口已结算而哨兵缺失，只能靠人工读 journal 判「窗口是否完成」，观察记录的可复核性下降。
- **Proposed fix**: 在 observer 派发模板里固定结束哨兵与 journal 收尾行，或让 `journal-utils.py` 在 append 成功后写一条可判定的窗口关闭行。

### F9 — analyze 回环成本高（四轮 / 大量有界执行）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/internal/analyze-artifacts/SKILL.md`（回环规则）
- **Evidence**（逐字，state spine）：`本轮两轮共 20 次有界执行`；收敛轨迹 32→15→3→0。
- **Why**: 回环本身是正确的治理，但每轮全量并发波的成本与收敛速度不成比例；第三、四轮只剩个位数 finding 仍按全波派发。
- **Proposed fix**: 第二轮起允许「按 touched-loci 的增量复检 + 最小 integrator」成为默认形态（本线第三、四轮已自发采用）。

### F10 — 绿点被迫统一收口在 Polish，故事级验证行无绿点

- **Severity**: P2
- **Category**: Workflow
- **Location**: `scripts/python/validate-tasks.py`（`green-cross-phase` 判据）与 `skills/internal/create-tasks/SKILL.md`
- **Evidence**（逐字，`tasks.md`）：`绿点统一收口在 Phase 7 的六条契约收口行（每契约一行、条款序单调），各故事的验证行只跑测试并留证、不带 [green:]`
- **Why**: 条款跨测试文件分布时，按故事分散认领必然触发同契约条款序倒退；创建任务的技能没有写明这一形态，使用者只能现场发明收口结构。
- **Proposed fix**: 在 `skills/internal/create-tasks/SKILL.md` 增加「条款跨测试文件 → 绿点收口在收口阶段」的既有形态说明。

## 4. What Worked — Preserve（简述）

- **只读探测的行为化验证**：探测脚本零进程/零写入/有界读取，测试真起子进程并用「若被执行就写盘、绑端口」的逆样本 + strace 审计证明零副作用（`test_channel_probe.py::test_zero_side_effect_and_no_process`）。
- **收尾硬门的单提交形态**：payload + 读数身份 + 两载体翻转 + 身份行在同一提交（`2d30f1b41`，第一父 = `5cf72e4ae` = `CLOSURE_READING_COMMIT`），随后 U4 换树复跑并记录 `u4-rerun.json`。
- **两顶帽子实证**：8 对镜像 `diff -q` 全 0、`sync-mirrors.py --check rc=0`、集成测试真实跑 `specify init` 并验证新项目获得通道节与指针行。
- **红跑记录的机械门**：7 个 `## Red-run record —` 块过 GATE-5 的 awk 扫描；拒绝计数为 0 的名字级比较（`comm -13` 空输出）。
- **A-11 裁定路径**：analyze finding 与更早特性的钉住契约冲突时，子代理停在 partial 并回抛，驱动裁定而非执行——跨特性契约冲突的正确处置形态。

## 5. spec-kit / SDD Improvement Recommendations

### 5.3 Automation / Script Improvements

- **REC_A1 — mandatory-section check joins the requirements validator** — Target: `scripts/python/validate-requirements.py`（补充：`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`）。Change: 把 `§ Runtime Stack & Dependency Ownership` / `§ Execution Premises` / `§ Inherited Blockers` 的存在性检查并入 validator（或阶段出口调用 pre-analyze）。Source: F1。Expected impact: 消除「阶段自绿、门红」的一次修复派发。
- **REC_A2 — overlap-check learns the live-writer dimension** — Target: `skills/external/sdd-loop-driver/scripts/overlap-check.py`。Change: 加活写者过滤或 historical/live 双层输出。Source: F2。Expected impact: 门在 plan 恢复判别力，驱动不再人工裁决 64 处重叠。
- **REC_A3 — run-determination settles only its own run** — Target: `scripts/python/run-determination.py`。Change: 按 run-id / line 过滤结算范围。Source: F3。Expected impact: 消除跨线记录污染。
- **REC_A4 — close the 114/115 adjacency failure on master, or admit a named exemption** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（§ 阶段增补读数（114）/（115））+ `tests/contract/test_closure_hard_gate.py`。Change: 修复段落相邻性断言或给 115 条文补 baseline 对账豁免。Source: F4。Expected impact: 收尾硬门守卫恢复全绿/可解释。
- **REC_A5 — resolve the interpreter without per-stage env** — Target: `scripts/bash/run-tests.sh`。Change: `resolve_python` 候选序加入 `/usr/bin/python3` 或在失败时打印逐候选原因。Source: F6。Expected impact: 任何阶段忘带环境变量也能采集读数。
- **REC_A6 — watcher accepts in-repo worktrees** — Target: `skills/external/sdd-loop-driver/scripts/watch-target.sh` + `scripts/line-registry.py`。Change: 统一 worktree_path 口径（允许 `<repo>/.specify/.tmp/…`）。Source: F7。Expected impact: 归属模式可用，假阳性消失。

### 5.4 Workflow Improvements

- **REC_W1 — test-author rows adjacent to their products** — Target: `skills/internal/create-tasks/SKILL.md` / `skills/external/sdd-loop-driver/references/decomposition-model.md`。Change: 同一交付面的测试作者→红跑→实现必须同包相邻；跨故事引用时把测试作者提前。Source: F5。Expected impact: red-first 恢复为「当时观测」，不再需要 BASELINE worktree 重演。
- **REC_W2 — define the observer window sentinel** — Target: observer 派发模板 + `scripts/python/journal-utils.py`。Change: 固定结束哨兵/窗口关闭行。Source: F8。Expected impact: 观察窗口可机械结算。
- **REC_W3 — incremental analyze from round 2** — Target: `skills/internal/analyze-artifacts/SKILL.md`。Change: 默认增量复检形态。Source: F9。Expected impact: 回环成本随 finding 减少而下降。
- **REC_W4 — document the pooled green-point shape** — Target: `skills/internal/create-tasks/SKILL.md`。Change: 写明「条款跨测试文件 → 绿点收口在收口阶段」。Source: F10。Expected impact: 任务作者不再现场发明收口结构。

### 5.5 Documentation Improvements

- **REC_D1 — record the two decision-tension sensors** — Target: `.specify/specs/122-super-sub-channel/verification.md`（本线修复动作）。Change: 补悬空指针计数与缺失通道字段计数两行读数。Source: A1。Expected impact: T-003 / T-004 的重开条件可触发。
- **REC_D2 — DoD rows stay inside the closed six-value set** — Target: `templates/verification-log-template.md` 的 DoD 段（按指针引用 owner 值域）；本线把 `pending` 改为 `deferred`。Source: A2。Expected impact: 状态字面量不再越域。
- **REC_D3 — one reading per SC row** — Target: `.specify/specs/122-super-sub-channel/verification.md`（T033 措辞）。Change: `not-applicable` 残留改为与 SC 矩阵一致的读法。Source: A3。Expected impact: 同文件同 SC 单一读法。
- **REC_D4 — SC-002 evidence: one real writer record** — Target: `.specify/specs/122-super-sub-channel/verification.md`（SC-002 证据）+ `tests/`（一个行为测试）。Change: 用两个写入端在临时目录产出一条真实记录并绑定为第一证据。Source: I1。Expected impact: 判据文字的指名对象真实存在。
- **REC_D5 — re-run the structure audit at the judged tree** — Target: `.specify/specs/122-super-sub-channel/verification.md`（SC-007 行）。Change: 用 `_mechanism_counts` 在最终树复算并更新分母/覆盖树身份。Source: I2。Expected impact: 封闭声明分母不过期。

### 5.1 Template Improvements / 5.2 Command Prompt Improvements

（本评审未提出该两个子系统的独立建议；对应素材已被 5.3 / 5.5 覆盖——D2 的模板面改动归 Documentation 目标。）

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | — | — | — |
| P1 | REC_A1 mandatory-section check | `scripts/python/validate-requirements.py` | F1 |
| P1 | REC_A2 live-writer dimension | `skills/external/sdd-loop-driver/scripts/overlap-check.py` | F2 |
| P1 | REC_A3 run-scoped settlement | `scripts/python/run-determination.py` | F3 |
| P1 | REC_A4 114/115 adjacency | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F4 |
| P1 | REC_W1 test-author adjacency | `skills/internal/create-tasks/SKILL.md` | F5 |
| P1 | REC_A5 interpreter resolution | `scripts/bash/run-tests.sh` | F6 |
| P1 | REC_D1 decision-tension sensors | `.specify/specs/122-super-sub-channel/verification.md` | A1 |
| P1 | REC_D2 DoD value domain | `templates/verification-log-template.md` + 本线记录 | A2 |
| P1 | REC_D4 SC-002 real record | `.specify/specs/122-super-sub-channel/verification.md` + `tests/` | I1 |
| P2 | REC_A6 watcher in-repo worktree | `skills/external/sdd-loop-driver/scripts/watch-target.sh` | F7 |
| P2 | REC_W2 observer sentinel | observer 模板 + `scripts/python/journal-utils.py` | F8 |
| P2 | REC_W3 incremental analyze | `skills/internal/analyze-artifacts/SKILL.md` | F9 |
| P2 | REC_W4 pooled green points | `skills/internal/create-tasks/SKILL.md` | F10 |
| P2 | REC_D3 SC-008 wording | `.specify/specs/122-super-sub-channel/verification.md` | A3 |
| P2 | REC_D5 audit denominator | `.specify/specs/122-super-sub-channel/verification.md` | I2 |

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

## Post-review remediation note (2026-12-28)

T051 was closed in the closure slot (commit `00a98c55b`); `verification.md` DoD-1/DoD-5 and `deferred_tasks=` were reconciled, and both status carriers were migrated `Implemented → Ready for Review`. The review-time ARC/tasks snapshot (61 closed / 1 deferred) above is retained as dated history.
