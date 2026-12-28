# SDD 评审报告：123-commission-fidelity（Commission Fidelity（委托保真））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=d987b1e6ea20ad42017b76669d52bbefc7adf345`（short `d987b1e6e`）；`REVIEW_HEAD=9ba4480393f5e399cfc5f582adaf7e6e6cdfb5b9`（short `9ba448039`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致（checkpoint 07 声明）。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 123 / `123-commission-fidelity` |
| Requirement Name | Commission Fidelity（委托保真） |
| Related Feature | Feature 123 Commission Fidelity（委托保真） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 9ba448039` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 9ba448039:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `123-commission-fidelity` |
| Commit SHA | `9ba4480393f5e399cfc5f582adaf7e6e6cdfb5b9`（short `9ba448039`）；评审运行时 HEAD 为 `d38c84e89`（checkpoint 07；其后 `3d2ed7080` / `752a9d0b0` / `d38c84e89` 三笔均为 U4 阶段记账，比对仍固定在声明的 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/123-commission-fidelity` |
| Review Date | 2026-12-10 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC） |
| Environment | Linux x64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `9ba448039`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 343 | `.specify/specs/123-commission-fidelity/requirements.md` | 28 FR / 10 SC / 10 assumptions / 4 RS / 6 EP；待落位原则草案 + 度量口径 + clarifications |
| plan.md | 323 | `.specify/specs/123-commission-fidelity/plan.md` | Constitution Check 24 行 / 3 Decision Tensions / Expected Artifact Set 17 成员 / Mirror Obligations / Fact Impact Sweep |
| research.md | 120 | `.specify/specs/123-commission-fidelity/research.md` | Q1–Q8 / M-01…M-12 / C-D1…C-D4 |
| data-model.md | 134 | `.specify/specs/123-commission-fidelity/data-model.md` | E-1…E-6 / I-01…I-12 / V-01…V-17（纯投影） |
| quickstart.md | 137 | `.specify/specs/123-commission-fidelity/quickstart.md` | 线后落位入参与期望 S-1…S-3 |
| contracts/ ×5 | 197 | `.specify/specs/123-commission-fidelity/contracts/` | C-01…C-28，与 FR-001…FR-028 1:1 |
| feature-ref.md | 87 | `.specify/specs/123-commission-fidelity/feature-ref.md` | 共享交付根 1 条 + FR→条款 28 行 + SC→证据 10 行 |
| tasks.md | 236 | `.specify/specs/123-commission-fidelity/tasks.md` | 32 任务 / 8 相位 / DoD / 5 门 / 绿点 28 条款 |
| verification.md | 189 | `.specify/specs/123-commission-fidelity/verification.md` | 红跑记录 / smoke 三字段 / 范围读数 / SC 矩阵 / 交接披露 / 硬门界 |
| checklists/ ×2 | 118 | `.specify/specs/123-commission-fidelity/checklists/` | requirements 阶段清单 + 39 项 requirements-quality 清单 |
| owner 文档 | 117 | `shared/definitions/commission-fidelity-definitions.md` | 五节完整纪律（唯一运行时 owner） |
| owner 镜像 | 117 | `.specify/shared/definitions/commission-fidelity-definitions.md` | 同步引擎生成的逐字节镜像 |
| 守卫模块 | 748 | `tests/contract/test_commission_fidelity.py` | 18 个结构契约函数（六类断言） |
| 代码段记录 | — | `.specify/specs/123-commission-fidelity/code-review.md` | 本评审代码段（回执 changed 33 / judged 20 / skipped 13 / gap 0；gate=allow；段裁决 not-evaluated） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（28 FR / 10 SC；Feature 123 登记 Draft）+ close-out 记账 | commits `6aec9a25d` / `d21a6ac72`；checkpoint 01 | 是：`create-new-requirements.sh` 会按「spec 目录 ∪ 分支名」推导 124 并 `checkout -b`，与驱动预建分支 123 冲突 → 手工建 spec 目录、从模板落 requirements.md（F1）；features.md 表头 Total 117→118 与数据行同趟编辑 |
| 2 | clarify（Mode A；5 问 5 答；reuse-first 复扫保留绑定 123） | commit `bdbf8eaa7`；checkpoint 02 | 否 |
| 3 | plan 落盘（5 契约 28 条款 / 3 Decision Tensions / Expected Artifact Set 17 成员）；EP-004…006 实测转 verified；同作者审计两作用域 5 发现全关闭 | commit `03d67a9ad`；`test-evidence/plan-audit.md`；checkpoint 03 | 部分：`overlap-check` 判 `overlap`（1 条：新文件嵌套于 089 的目录级声明面），驱动侧裁定「无活竞争写者」（与 122 同型）；`validate-decision-tensions` 首跑 1 HIGH（T-001 expected_sacrifice 绑定 2 个 SC）就地修复 |
| 4 | tasks 落盘（32 行 / 8 相位 / 28/28 绿点）；首跑门红就地修复（validate-tasks 2 WARN、pre-analyze 1 error） | commit `689994df9`；`test-evidence/tasks-gates.txt`；checkpoint 04 | 是（设计内）：PLAN-EDIT minor（`contracts/principle-and-owner.contract.md` C-02 traceability 函数名改正；见 F3） |
| 5 | checklist（39 项 / 8 维度 / 100% traced） | commit `55c995d4e`；checkpoint 05 | 否；清单已把 SC-007 的 ⑧ 悬空引用登记为 CHK036（见 F4/A1） |
| 6 | analyze 三轮：R1（a1 0C/0H、a2 0C/0H、a3 0C/3H）→ 修复 `6dbaa2290` → R2（3H+5M+3L resolved；新增 1H）→ 修复 `3bc59e034` → R3（0C/0H；新增 1M+1L） | `test-evidence/analyze/merged-report.md`；`wp/*.verdict.json`；checkpoint 06 | 是（设计内回环）；门判据 = 新增 C/H = 0 且前轮 C/H unresolved = 0 → pass；a1/a2 的 26 条 M/L 按 standing advisory 未处置（F4） |
| 7 | implement pkg1：E2 全量基线冻结（`--full --names-out`，10973 passed / 242 failed）+ 守卫 18 函数 + 红跑 15/18（全部结构缺失） | commits `4a41b770f` / `9c9639b3f`；`test-evidence/e2-baseline-run.txt`、`red-first-2026-12-10.txt` | 否；红跑 3 项通过 = 纯数据谓词 + 两项 requirements 侧草案检查 |
| 8 | implement pkg2/pk3：US1–US4 内容与守卫逐节转绿、镜像生成；pkg3：全模块 18 passed、边界审计、范围/单一 owner/命名/相对判据读数、quickstart S-1 复跑、交接披露 | commits `276ba7529` / `9515e096e` / `c397cdffa` / `07fbbd921` / `bebd99a0a` / `04dbd495b`；`test-evidence/pkg2-closeout.txt`、`pkg3-closeout.txt` | 否 |
| 9 | implement 收尾（单提交）：closure 载荷 accept（final_path 5/5）+ 读数身份行 + 两载体 `Planned → Implemented` | commit `9ba448039`；`test-evidence/closure-verdict.json`、`stage-evidence-index.md` | 否（按 115 记录式硬门） |
| 10 | 驱动 U4：`HARD_GATE_END_SHA` 重写为收尾提交；`base..end` 复跑硬门守卫 15 passed / 1 failed（唯一失败 `test_u4_additive_readings_present` 在冻结 242 名基线内——master 既有失败，具名归因）；closure 复跑 accept | commits `3d2ed7080` / `752a9d0b0` / `d38c84e89`；`test-evidence/u4-rerun.json`；checkpoint 07 | 是（读数归因）：既有失败基线内，不判为本线引入 |
| 11 | review（本次）：定向/冒烟复跑 18 passed rc 0、`comm -13` 零新增名；镜像全量 `--check` rc 0、owner 对 `cmp` rc 0；ARC 复跑 accept | `test-evidence/review-targeted.txt`、`review-targeted.names.txt`、`review-mirrors.txt`、`review-arc.json` | — |

**过程段结论：pass（不阻断）。** 阶段链 requirements → clarify → plan → tasks → checklist → analyze → implement → review 完整；各阶段门（validate-requirements / pre-analyze / decomposition / validate-tasks / account-clause-coverage / validate-decision-tensions / analyze C-H 门）均通过；analyze 三轮收敛轨迹与门读数在 `merged-report.md` 中逐轮可复算。**A-11 类裁定先例核查**：121 A-11（零新增运行面机制、守卫落既有 `tests/` 层）——本线零新脚本（`scripts/`、`src/` 在评审区间 0 命中）、守卫是 `tests/contract/` 的 pytest 模块，**未被违反**；121 A-10 / 115 `stage-accounting` 类（框架级簿记不构成特性交付）——本线对 23 个允许集外的阶段记账记录如实记 `partial` 并披露，**未以静默放宽集合的方式违反**（见 F2）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | 阻断 spec-kit 的正确使用或造成静默腐化；须在下一份 spec 前修复 |
| P1 | 2 | 跨 spec 反复出现的摩擦；当前每个 spec 编写者都在付这笔成本 |
| P2 | 5 | 生活质量问题；在多个 spec 上累积收益 |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 1 |
| Automation / Scripts | 1 |
| Workflow | 3 |
| Documentation | 2 |

**P0 校验状态**：No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `d987b1e6ea20ad42017b76669d52bbefc7adf345` | `git-delta-review.sh base --since d987b1e6e --head 9ba448039 --json` |
| Head commit | `9ba4480393f5e399cfc5f582adaf7e6e6cdfb5b9` | 派发声明的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `33` / `20` / `13` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated` | 回执：13 个原始捕获以法定理由 `generated` 跳过，跳过不计覆盖信用（C-37）；无 blocking/important |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 1 / praise 2；退出 0 |
| Reason, when one applies | 跳过文件全部为机器生成的原始捕获（e2 基线原始输出、green/red 原始运行、分故事运行日志、冻结名单、覆盖记账）；所有实质文档与代码逐文件判读 | 回执逐文件裁决 |
| Uncommitted scope | 评审运行时工作树含 6 个未提交路径（本阶段证据 `review-*.{txt,json,names.txt}`）；按要求披露、不据此下结论 | 回执 `uncommitted_scope=6` |
| Record | `.specify/specs/123-commission-fidelity/code-review.md` | 非交互五步路径（base/triage/start/note/receipt/report/capture；capture 按框架帽 `skipped hat=framework`） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：1 条 `suggestion`（C-06 锚 ③(c) 的 `\b[IVXLCDM]{1,8}\b` 词元边界在 CJK 邻接下的逃逸，属契约锚级改进）、2 条 `praise`（反向样本灵敏度；零写仓库树边界）。`important` 及以下不阻断迁移；`important` 为 0，无逐条回应义务。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | `.specify/specs/123-commission-fidelity/{requirements.md,plan.md,tasks.md,data-model.md,quickstart.md,research.md,feature-ref.md,verification.md}`, `contracts/`（5 文件）, `shared/definitions/commission-fidelity-definitions.md`, `.specify/shared/definitions/commission-fidelity-definitions.md`, `tests/contract/test_commission_fidelity.py`, `.specify/features/123-commission-fidelity.md`, `.specify/features.md` | `plan.md` § Expected Artifact Set（standard，17 成员，lifecycle target present） |
| Coverage line | `17 / 17` — missing: none | 逐成员存在性（磁盘实读） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/123-commission-fidelity/requirements.md` | 307 | — | SC-007 的结构不变量括注写作「⑧与④逐字节一致」，而允许差异集只枚举 ①–⑥，`:298` 的度量口径写的是「⑤与④逐字节一致」——⑧ 是无定义成员的悬空引用（analyze a1-F001 已检出为 MEDIUM/advisory，CHK036 同步登记；本评审新确认其随制品出线） |
| P2 | `.specify/specs/123-commission-fidelity/plan.md` | 127, 187 | — | 两处仍写 `V-01…V-16`，而 `data-model.md:134` 已有 `V-17`、本文件 `:315` 记 17 条 validation rules——plan-audit B1「data-model.md 增 V-17、plan 三处同步」的关闭声明未完全落盘（与 F3 同根） |

**五维读数**：完备性 17/17；内部一致性——FR→C 28/28（feature-ref 28 行 + 五契约可追溯性表）、任务绿点 28/28（`[green:]` 恰 28 个真条款认领 + 1 个 Format 语法占位）、SC→证据 10/10（verification 十条 `Evidence records` 的 sha256 本评审逐条重算全部 MATCH）、状态一致（registry 行与详情文件均 `Implemented`）；可追溯性——每 FR 有任务行与证据面，绿点覆盖 28 条款；依赖与前提——Inherited Blockers 15 行逐条处置、EP-001…EP-006 全部 `verified`；验收诚实——SC-001…SC-005（final）与 SC-006…SC-010（supporting）读数与证据相符，SC-007 的 `partial` 带完整五字段测量阶梯（`blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`），smoke 记录三字段恰一组、红跑块五键齐备且 15 名 = 计数。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `d987b1e6ea20ad42017b76669d52bbefc7adf345` | `git-delta-review.sh base`（与 REVIEW_BASE 一致） |
| Head commit | `9ba4480393f5e399cfc5f582adaf7e6e6cdfb5b9` | 运行开始固定 |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_commission_fidelity.py` | `verification.md` § Smoke record（逐字） |
| Smoke exit code | `0`（18 passed） | 本评审复跑：`test-evidence/review-targeted.txt` |
| Smoke evidence path | `.specify/specs/123-commission-fidelity/test-evidence/review-targeted.txt`（存在且非空） | 同上 |
| Scope and regression verdict | 范围：本区间 33 文件；authoring 变更落允许差异集 ①–⑥（spec 子树 / 两 registry 载体 / owner 源 + 镜像 / pinned test）；`.specify/constitution.md`、七个映射点名路径、`scripts/`、`src/`、`templates/`、`docs/`、`agents/` 在本区间 **0 命中**；允许集外的 23 个框架阶段记账记录由 T027 逐文件归类（见 F2 的准则问题）。回归：定向运行零新增失败名（冻结 242 名基线，`comm -13` 重排口径空输出）；全量镜像 `--check` rc 0（七对全 ok），owner 对 `cmp` rc 0 | `review-baseline-compare.txt`、`review-mirrors.txt`、`git diff --name-only d987b1e6e..9ba448039` |
| Segment verdict | `pass` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | 无实现段发现：delta 逐项对得上 requirements/tasks；宪法零改动与镜像两顶帽子成立；红先/绿后读数与本 delta 产生的证据一致 |

**三判读**：正确性——FR-001…FR-028 的交付物在 delta 中逐项可指认（原则草案文本在 requirements、五节纪律在 owner 文档、映射在 § 5、六类断言在守卫模块），声称的验收证据（green-run / T027 / T028 / T025 / relative-criteria / red-first）均为本 delta 产出且 sha256 逐条复核 MATCH；范围——无任何未被任务行要求的实现面（无新脚本、无新机制、无接触点改动）；回归——镜像与测试均以名字级/失败对相对判据复测量，smoke 复跑通过。允许集外的 23 个阶段记账路径属框架 wrap-up 强制写面，不是本特性的实现越界（其准则侧问题归 F2）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（registry 行与 feature detail 一致） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **5** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **5** | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/123-commission-fidelity --json-out .specify/specs/123-commission-fidelity/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`no_open_rows` / `status_row_per_criterion` / `every_final_path_pass` / `smoke_record_pass`）；`tasks` 32 closed / 0 deferred / 0 open；`waived=[]`。`final` 路径的 5 条 = SC-001…SC-005（全部 `pass`）；SC-006…SC-010 为 supporting（其中 SC-007 `partial`，带测量阶梯与 unblock，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 `[~]` 延期任务（32 `[X]` / 0 `[~]`）；(b) 评审证据已产出（本文件 + `code-review.md` + 阶段证据）；(c) 当前 `code-review.md` 无 `blocking` 条目（0）；(d) 无 `final` 路径判据处于 `blocked`/`deferred`/`fail`（0，无需 waive）——**全部成立**。按无人值守 disposition（owner：`templates/feature-details-template.md` § The `Implemented → Ready for Review` gate 第 6 条）本运行**停在迁移之前**、如实报告；`blocking-unresolved` 不适用；两载体状态保持 `Implemented`（本阶段写面不含 registry 翻转，与 122 同型）。

## 3. Findings（Process segment — problems & improvement targets）

### F1 — requirements 创建脚本的号推导会与驱动预建分支冲突

- **Severity**: P1
- **Category**: Automation
- **Location**: `scripts/bash/create-new-requirements.sh`（absolute: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/123-commission-fidelity/scripts/bash/create-new-requirements.sh`）
- **Evidence** (verbatim quotes):

  ```
  # Derive the next feature number. Number sources (each keeps its number
  # reserved — missing any of them can reuse a number):
  #   1. top-level spec dirs under .specify/specs/
  #   2. archived spec dirs under .specify/specs/.archive/ (archived specs keep
  #      their numbers; a globally-max archived number would otherwise collide)
  #   3. git branch names in the exact top-level <NNN>-<slug> form.
  ```

  状态脊 U1 偏差 #1（`/storage/project/cloud-native-ai/spec-kit/.specify/state/123-commission-fidelity.md`）：

  ```
  `create-new-requirements.sh` 取「spec 目录 ∪ 分支名」最高号 +1；本线分支 `123-commission-fidelity` 已由驱动预建，直接运行会推导 124 并 `checkout -b` 切换分支——与「编号固定 123、不切换分支」冲突。
  ```

- **Why it's a problem**: 驱动派发的每条特性线都先建同号分支；标准 requirements 命令随后把该分支号计为已占用并推导 N+1，再 `checkout -b`——无人值守线因此必须绕过官方创建脚本手工建 spec 目录，每次都要付一遍「模板拷贝 + 跳过号推导与建分支」的手工成本，且绕过本身需要额外披露。
- **Proposed fix**: `create-new-requirements.sh` 增加「当前分支已是 `<NNN>-<slug>` 且其特征目录不存在/正是目标」时采用该号并不切分支的判定，或提供 `--feature-number NNN --no-branch-switch` 显式旗标；同批在 `skills/internal/create-requirements/SKILL.md` 的连接步骤里说明该判定。

### F2 — 变更集闭合判据与框架阶段记账记录的必然冲突

- **Severity**: P1
- **Category**: Workflow
- **Location**: `shared/guidelines/closed-set-claims.md`（度量口径的准则面）与 `.specify/specs/123-commission-fidelity/requirements.md:298`（本线实例）
- **Evidence** (verbatim quotes):

  ```
  `BASELINE..HEAD` 新增且不在①–⑥内的路径计数 MUST 为 0。
  ```

  `verification.md` T027 段：

  ```
  允许集外 23 文件的逐文件归类：全部为**框架阶段记账记录**——`.specify/exec-quant/records/` 5、`.specify/feedback/` 5、`.specify/retention/closeout/` 4、`.specify/session/` 9
  ```

  框架先例（`tests/contract/test_closure_hard_gate.py` 的 `DECLARED_ACCOUNTING_ROOTS`，C-204/C-205；同型裁定见 121 A-10「框架级簿记」与 122 T046）把这类路径归为 `stage-accounting`。
- **Why it's a problem**: 驱动承载的每条线在阶段收口时都被既有 wrap-up 机制写入 session / feedback / exec-quant / retention 记录，这些路径必然进入该线变更集；写成字面「⊆ 允许集」的 SC 因此对任何驱动线都不成立，作者要么手工补一段排除语（各自发明），要么如实报 `partial`。本线选了诚实的后者，但同一笔成本每条线都会再付一次，且不同线的口径会漂移。
- **Proposed fix**: 在 `shared/guidelines/closed-set-claims.md` 定义可引用的标准 `stage-accounting` 排除句（owner 指向 115 的类），并让 `templates/requirements-template.md` 的 SC 区示范按指针引用；特性规格不再各自手写排除成员。

### F3 — 同作者审计的「已修」声明与落盘不同步

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/123-commission-fidelity/test-evidence/plan-audit.md:20`
- **Evidence** (verbatim quotes):

  ```
  | B1 | B | MEDIUM | `contracts/principle-and-owner.contract.md` C-02 | traceability 指名 `test_principle_draft_pending_landing`，不在 C-21 的 17 函数分布内，FR-002 无守卫 | **已修**：改为具名 18 号函数 …；分布表增行；plan 的「17 个测试函数」三处与 C-21 同步为 18；`data-model.md` 增 V-17 |
  ```

  状态脊 tasks 阶段：

  ```
  PLAN-EDIT minor：`contracts/principle-and-owner.contract.md` C-02 traceability 仍指 `test_principle_draft_pending_landing`（plan-audit B1 声称已修但文件未落）
  ```

- **Why it's a problem**: 审计把「已修」写进记录时没有对落盘文件做一次复核；契约文件的名义修复实际晚了一个阶段才发生，而同一关闭声明里的「plan 三处同步 V-17」至今仍有两处未落（见 A2）。审计记录的闭合断言因此不是可复算事实，而是意图声明。
- **Proposed fix**: 在 `skills/internal/create-plan/SKILL.md` 的审计关闭程序（PA4 形态）加一条硬义务：每个 `已修` 行必须附一条可复算的 `grep` 读数（锚字符串 + 文件 + 命中数），关闭动作与读数同批落盘。

### F4 — analyze 门的 M/L 豁免使已检出的真实缺陷随制品出线

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/internal/analyze-artifacts/references/validation-and-report.md`（门判据「CRITICAL/HIGH 发现为零或已处置」）
- **Evidence** (verbatim quotes):

  `test-evidence/analyze/merged-report.md`：

  ```
  开放项：仅 a3 轮 3 的 1 MEDIUM（`r3-a3-F001`）+ 1 LOW（`r3-a3-F002`）——两条均为被修 loci 上检出的带建议残余（非回归）
  ```

  同报告 a1-F001 行：

  ```
  SC-007 括注的结构不变量写作「⑧与④逐字节一致」，而允许差异集只枚举 ①–⑥——⑧ 是无定义成员的悬空引用（全文仅 `:307` 一处 ⑧）。域内 CHK036 命中。 | `unresolved` · advisory
  ```

- **Why it's a problem**: a1 的 MEDIUM 指名的不是文风意见，而是一处规范性判据里的悬空引用；门判据只看 C/H，于是它作为 standing advisory 一路留到评审才再次被点名（本报告 A1）。「检出但无人处置」与「未检出」对读者没有区别，还额外消耗了检出成本。
- **Proposed fix**: analyze 报告模板增加一行 `M 级处置清单`：每条 M 发现必须给出 `fixed / deferred-with-reason / waived` 之一；未处置的 M 在下一步 stage（tasks / implement 入口）以显式 carry-over 行携带，而不是留在报告里等 review 重新发现。

### F5 — review 派发的写面枚举与组合的双记录/双载体规则不一致

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发约定；本次运行 brief 为其载体，标记 `external — run dispatch brief`）
- **Evidence** (verbatim quotes):

  本次派发 brief：

  ```
  唯一写面 review.md + 证据
  ```

  组合 owner（`shared/workflow/acceptance-hardening.md` § Review Composition § Records and rotation）：

  ```
  A composed run writes two records: `review.md` (the four segments plus ARC) and `code-review.md` (the code segment).
  ```

  且 `templates/commands/review.md` § Output and placement 要求段结论落在「报告代码小节 + feature detail 的 `## Latest Review` 入口」两个可核验载体。
- **Why it's a problem**: 代码段 triage=`run` 时组合要求写 `code-review.md`、结论还要求落 feature detail 载体；而派发 brief 只授权一个文件加证据。执行者必须自行裁定哪个要求让位——让错一侧要么方法违规（无记录），要么写面越界。122 与本线都选择写 `code-review.md` 而跳过 feature detail 载体，说明这条歧义每次 review 都会被重新裁一遍。
- **Proposed fix**: 在 review 派发块（`stage-prompts.md` 的 review 约定）把写面写成「`review.md` + `code-review.md`（triage=run 时）+ 阶段证据」，并明确 feature detail 的 `## Latest Review` 入口由哪个阶段落（review 或 seal），不给执行者留二义。

## 4. What Worked — Preserve (Brief)

- 115 记录式硬门在 implement 收尾的完整载荷 + 读数身份行 + 单提交翻转（`closure-verdict.json` + `stage-commit 9ba448039`），驱动 U4 的复跑与 END 行重写闭环。
- 结构守卫的「反向样本腿」写法：每个 parser 附带变异→红→复原→绿的灵敏度证明，纯数据谓词配 13 负例 + 1 正例。
- 红先行取证的真实性：15/18 失败全部为结构缺失（owner 文档缺席），3 项通过恰为纯数据谓词与 requirements 侧草案检查。
- 相对判据纪律：镜像以失败对集合差、测试以名字级 `comm -13`，冻结基线 sha256 在账。
- Decision Tensions 三条（映射只声明不接线 / 原则不落位 / 结构测试是唯一机械守卫）带反命题、判别证据、预期牺牲与重开条件，本次评审逐条核对未被违背。
- 交接契约四项在 `verification.md` 逐项可定位；owner 文档按名称引用原则、不引编号，守卫可机械复算。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

（无 Template 类建议；F2 的模板侧杠杆归入 5.4 的准则文件。）

### 5.2 Command Prompt Improvements

- **REC_C1 — review 派发写面去二义** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发约定）。Change: 写面枚举报 `review.md` + `code-review.md`（triage=run）+ 阶段证据，并指名 `## Latest Review` 入口的落账阶段。Source: F5. Expected impact: 每次 review 不再重新裁定写面冲突。

### 5.3 Automation / Script Improvements

- **REC_A1 — requirements 创建的号/分支判定** — Target: `scripts/bash/create-new-requirements.sh`。Change: 当前分支已是 `<NNN>-<slug>` 且目标 spec 目录未占时采用该号且不切分支（或显式 `--feature-number/--no-branch-switch`），并在 `skills/internal/create-requirements/SKILL.md` 说明。Source: F1. Expected impact: 无人值守线不再手工绕过官方创建脚本。

### 5.4 Workflow Improvements

- **REC_W1 — stage-accounting 的标准排除句** — Target: `shared/guidelines/closed-set-claims.md`（+ `templates/requirements-template.md` 的 SC 区示范）。Change: 定义按指针引用的 `stage-accounting` 排除形态，引用 115 的类；特性规格禁止各自手写成员枚举。Source: F2. Expected impact: 变更集闭合判据在驱动线上字面可成立，不再系统性 `partial`。
- **REC_W2 — 审计关闭附可复算读数** — Target: `skills/internal/create-plan/SKILL.md`（PA4/审计关闭程序）。Change: 每个 `已修` 行必须附锚字符串 + 文件 + 命中数的 `grep` 读数，与关闭动作同批落盘。Source: F3. Expected impact: 「声称已修」与「落盘已修」对齐，下游阶段不再替上一阶段补账。
- **REC_W3 — analyze 的 M 级处置清单** — Target: analyze 报告模板与门判据载体（`skills/internal/analyze-artifacts/references/validation-and-report.md` 所指的报告骨架）。Change: 每条 M 发现必须落 `fixed / deferred-with-reason / waived`，未处置项在下游阶段显式 carry-over。Source: F4. Expected impact: 已检出的真实缺陷不再随制品静默出线。
- **REC_W4 — 本规格的两处文本修复（follow-up 编辑）** — Target: `.specify/specs/123-commission-fidelity/requirements.md:307` 与 `plan.md:127,187`。Change: ⑧→⑤；`V-01…V-16`→`V-01…V-17`。Source: A1/A2. Expected impact: 规范性判据无悬空引用，plan 内部计数一致。

### 5.5 Documentation Improvements

（无 Documentation 类建议。）

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC_A1 requirements 创建的号/分支判定 | `scripts/bash/create-new-requirements.sh` | F1 |
| P1 | REC_W1 stage-accounting 的标准排除句 | `shared/guidelines/closed-set-claims.md` | F2 |
| P2 | REC_W2 审计关闭附可复算读数 | `skills/internal/create-plan/SKILL.md` | F3 |
| P2 | REC_W3 analyze 的 M 级处置清单 | analyze 报告模板 / `validation-and-report.md` | F4 |
| P2 | REC_C1 review 派发写面去二义 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F5 |
| P2 | REC_W4 本规格两处文本修复 | `.specify/specs/123-commission-fidelity/{requirements.md,plan.md}` | A1/A2 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason（F5 的派发 brief 标记 external）。
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

## Post-review remediation note (2026-12-28)

REC_W4 was applied (requirements SC-007 ⑧→⑤; plan V-01…V-16→V-01…V-17) and both status carriers were migrated `Implemented → Ready for Review`. The review-time "stays Implemented" paragraph above is retained as dated history.
