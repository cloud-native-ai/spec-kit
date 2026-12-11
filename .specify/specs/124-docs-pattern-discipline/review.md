# SDD 评审报告（Round 2 — 修复后复评）：124-docs-pattern-discipline（Documentation Pattern Discipline（文档模式化与索引纪律））

> **评审区间（REVIEW INTERVAL，round 2）**：`REVIEW_BASE=2d84fbbc07990641d5aeab5673eb1cb84e4c7137`（short `2d84fbbc0`，不变）；`REVIEW_HEAD=e645442d910a7306c406171e3c70354ba1f4117c`（short `e645442d9`，修复轮头）。**声明式区间推进**：round 1 的 `REVIEW_HEAD=f02be7fa594900d1f68aec7faa553221470b0c25`（short `f02be7fa5`）被修复提交 `0260767f0` / `2b613f983` / `e645442d9` 的超集取代——新 head 是旧 head 的后代，比对区间以本文头部两值为准，**不是静默漂移**。round 1 的评审报告与代码段记录随历史提交 `a5553809f` 保留；round 1 的 `code-review.md` 已按组合轮转规则归档为 `code-review-20261211T092910Z.md`。**修复重检子区间**：`c8f6e4ebf..e645442d9`（= 上述三笔修复提交；round-1 close-out `c8f6e4ebf` 为其父）。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文，是**增量复评**：以 round 1 报告为基线，只重判受修复影响的面与回归轴。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族，两族不折算、不互相映射。
>
> **独立性声明**：本报告的全部承重读数（三守卫模块失败名、359 文件定向集失败名、docs 模板字节、ARC、smoke）均由本轮**独立实测**，不引用修复轮的自报读数；修复轮的 `test-evidence/review-repair-r1-*` 仅作上下文，不作证据。本轮证据均以 `review2-*` 前缀落盘。

## Round 1 superseded verdict（历史块）

| Field | Value |
|-------|-------|
| 日期 | 2026-12-11 |
| Round 1 区间 | `REVIEW_BASE=2d84fbbc0` / `REVIEW_HEAD=f02be7fa5` |
| Round 1 判定 | **P0 1 / P1 1 / P2 3**。P0 = I1：固定选择程序 359 文件定向集出现 3 个基线外新失败名（`test_clarify_is_inside_and_the_other_entry_points_are_untouched` / `test_a6_wiring_set_is_closed` / `test_two_hats_framework_source`）；P1 = A1（plan Fact Impact Sweep 对字节 pin 与封闭接线集合两类守卫无命中面）；P2 = F1（analyze 具名延后无下游承接）/ F2（review 派发写面二义）/ A2（两生命周期载体滞后措辞）。代码段 `blocking 3` → gate `deny`；迁移判定 **refused**，具名拒绝字面 **`blocking-unresolved`** |
| 被取代声明 | 本报告取代 round 1 的迁移判定与区间头。round 1 的 P0 经修复轮 REC_W1 修复并被本轮独立复验关闭；P1/P2 发现按 §2.2 与 §3 逐条维持（开放）。round 1 报告全文保留于提交 `a5553809f` |

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 124 / `124-docs-pattern-discipline` |
| Requirement Name | Documentation Pattern Discipline（文档模式化与索引纪律） |
| Related Feature | Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show e645442d9:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `124-docs-pattern-discipline` |
| Commit SHA | `e645442d910a7306c406171e3c70354ba1f4117c`（short `e645442d9`，即 REVIEW_HEAD）；评审运行时 HEAD 同值（工作树干净）；本评审的制品在评审提交中落盘 |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/124-docs-pattern-discipline` |
| Review Date | 2026-12-11 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；本轮为修复后复评） |
| Environment | Linux x64 5.10.134；`.venv` CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `e645442d9`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory（round 2 视角）

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 397 | `.specify/specs/124-docs-pattern-discipline/requirements.md` | 23 FR / 10 SC / 12 A / 9 RS / 6 EP；允许差异集 ⑩ 扩展为 5 条具名 `tests/contract/` 路径（修复轮 R1） |
| plan.md | 354 | `.specify/specs/124-docs-pattern-discipline/plan.md` | EAS 30 成员（27 + 3 pinned-test 具名扩展）；Fact Impact Sweep 8 事实（F7 结论已证伪，见 §2.2 P1） |
| research.md / data-model.md / quickstart.md / feature-ref.md | 102 / 121 / 64 / 91 | `.specify/specs/124-docs-pattern-discipline/` | Q1–Q8 + M/C 记录；E/I/V 设计投影；S-1…S-4；共享交付根与 FR→条款 / SC→证据指针 |
| contracts/ ×5 | 42/23/32/37/30 | `.specify/specs/124-docs-pattern-discipline/contracts/` | 31 条款体（C-01…C-23 含子条款） |
| tasks.md | 261 | `.specify/specs/124-docs-pattern-discipline/tasks.md` | 34 任务行全 `[X]`；0 `[>]`；0 `[~]`（唯一 `[ ]` 命中为 Format 示例字面） |
| verification.md | 434 | `.specify/specs/124-docs-pattern-discipline/verification.md` | SC 十行；度量口径修正为 359 定向集（修复轮 R1）；GATE-1…5 读数 |
| review.md | 本文件 | `.specify/specs/124-docs-pattern-discipline/review.md` | Round 2 报告（含 Round 1 历史块） |
| code-review.md | 100 | `.specify/specs/124-docs-pattern-discipline/code-review.md` | Round 2 代码段：receipt changed 10 / judged 6 / skipped 4 / gap 0；blocking 0 → gate allow |
| code-review archive | 220 | `.specify/specs/124-docs-pattern-discipline/code-review-20261211T092910Z.md` | Round 1 代码段归档（blocking 3 → deny） |
| Guard module | 549 | `tests/contract/test_docs_pattern_discipline.py` | 五面 7 函数守卫（本线新建；未受修复轮影响） |
| Repaired guards ×3 | — | `tests/contract/test_stage_class_wiring.py`、`test_expression_gate_wiring.py`、`test_channel_engineering.py` | 修复轮 R1 三处守卫对齐（重钉 / 日期化豁免 / 回退识别） |
| Round-2 evidence | — | `.specify/specs/124-docs-pattern-discipline/test-evidence/review2-{guard-run,compare,targeted.names,targeted,smoke-run}.txt`、`review2-arc.json`、`review2-arc-post-flip.json` | 本轮独立复跑的完整读数 |
| Repaired artifacts | — | `docs/concepts/documentation-model.md`、`templates/commands/docs.md`、`skills/external/{create-docs,improve-docs}/SKILL.md` + 镜像 / 副本 | 与 round 1 相同（修复轮未触碰） |
| Lifecycle carriers | 92 | `.specify/features/124-docs-pattern-discipline.md`、`.specify/features.md`（124 行） | 两载体 `Ready for Review`（本轮迁移后，二者一致） |

## 1. Process Execution Timeline（round-2 增量重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1–6 | requirements → clarify → plan → tasks → checklist → analyze（5 轮收敛，0 新 C/H） | 提交 `ccf62e0c6`…`2d84fbbc0`；checkpoint 01–06；`test-evidence/analyze/merged-report.md` | 与 round 1 §1 相同（手工建 spec 目录 / 计划修复 4 error / advisory 处置 / analyze 回环均在案）；本轮未重判 |
| 7–12 | implement pkg1–pkg3 + 收尾 + 驱动 U4 | 提交 `55fbd8509`…`f02be7fa5`、`4036c9215` / `76457c3eb` / `95ce6c8fb`；`closure-verdict.json`；checkpoint 07 | 与 round 1 §1 相同（E2 全量基线补采 / T020 字面 rc 裁定 / 两载体提前翻转均如实披露） |
| 13 | **review round 1**：四段 + ARC；359 定向集 3 个基线外新名；代码段 blocking 3 → gate deny；迁移 refused（`blocking-unresolved`） | 提交 `a5553809f`（review.md 252 行 + code-review.md 220 行 + 证据 8 件） | —（按组合规则运行；写面二义见 P2 F2） |
| 14 | review close-out：wrap-up 三步记账 + receipt | 提交 `c8f6e4ebf`（run-determination / exec-quant / feedback / retention receipt） | — |
| 15 | **修复轮 R1（REC_W1，P0 范围）**：① `0260767f0` 先扩授权面（允许差异集 ⑩ 两条→五条；plan EAS 三项具名扩展，理由唯一撰写点在 requirements，plan 按指针引用）；② `2b613f983` 再改三守卫（stage-class 重钉 `35d5c61d…` / expression-gate 日期化豁免 / channel-engineering 回退识别 external-skills 镜像对）；③ `e645442d9` 复跑并落证据，同时把 verification.md 的失败名度量口径修正为 359 定向集（SC-010_value/evidence + relative-criteria 行） | 提交 `0260767f0` / `2b613f983` / `e645442d9`；10 文件（requirements/plan/verification + 3 tests + 4 evidence）；**次序与 REC_W1 处方一致** | 否（修复轮严格限定 P0；P1/P2 未动；多出的 verification.md 校正属于 I1 的验收诚实性半边，见 §2.3） |
| 16 | **review round 2（本次）**：独立复验 REC_W1 关闭判据 + ARC 复跑 + 增量四段复评 + 迁移判定 | 本文件；`test-evidence/review2-*` | —（本阶段） |

**过程段结论：pass（不阻断）。** 修复轮按授权面 → 守卫 → 证据的处方次序执行，未越过 REC_W1 的具名目标；无新增流程缺陷。round 1 的 F1/F2 维持开放（§3）。

## 2. Findings Summary

| Severity | Count (open) | Definition |
|----------|------:|------------|
| P0 | 0（1 已关闭） | round 1 的 I1（三个基线外新红名）经修复轮修复并由本轮独立复验关闭（§2.3） |
| P1 | 1 | 跨 spec 反复出现的摩擦；当前每个 spec 编写者都在付这笔成本（A1，维持） |
| P2 | 3 | 生活质量问题；在多个 spec 上累积收益（F1 / F2 / A2，维持） |

| Category | Count (open) |
|----------|------:|
| Template | 0 |
| Command Prompt | 1（F2） |
| Automation / Scripts | 0 |
| Workflow | 2（A1 / F1；已关闭的 I1 同属 Workflow） |
| Documentation | 1（A2） |

**P0 校验状态**：round 2 **零新增 P0**。round 1 的 P0（I1）本轮以**独立实测**复验关闭（三守卫模块与 359 定向集均为本轮亲跑；不引用修复轮自报）。代码段本轮 0 blocking —— 迁移条件 (c) 满足。

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `c8f6e4ebf3c023b07a26031c44f19aefe9013324`（修复重检子区间；round 1 记录已归档，覆盖 `2d84fbbc0..f02be7fa5`） | `git-delta-review.sh start --since c8f6e4ebf --head e645442d9` |
| Head commit | `e645442d910a7306c406171e3c70354ba1f4117c` | REVIEW_HEAD（运行开始即固定） |
| Base source | `explicit` | `start` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `10` / `6` / `4` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated`（非结论、非拒绝：4 个 changed 文件是 `generated` 理由跳过的机器生成运行记录；跳过不计覆盖信用。blocking = 0） | `receipt` 输出 `verdict=not-evaluated` |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 1 / praise 3；退出 0 |
| Reason, when one applies | 见 Segment verdict 同格（not-evaluated 的理由）；gate 无拒绝 | 同上 |
| Uncommitted scope | 回执披露当时 6 个未提交路径（`review2-arc.json`、`review2-{compare,guard-run,smoke-run,targeted.names,targeted}.txt`），不据此下结论；本报告与载体编辑在其后同提交落盘 | 记录内披露句 |
| Record | `.specify/specs/124-docs-pattern-discipline/code-review.md` | 非交互五步路径（base/start/note/receipt/report/capture；capture 按框架帽 `skipped hat=framework`） |
| Archive | `.specify/specs/124-docs-pattern-discipline/code-review-20261211T092910Z.md` | `start` 轮转产出 |

代码段意见正文在 `code-review.md`（本轮 1 条 `suggestion`：expression-gate 的 A6 采用整文件豁免，未来同文件新增引擎 token 不再判红——不阻断，作为守卫演进可选形态；3 条 `praise`：重钉沿用 stale-pin 体例、回退识别保持字节相等判据、先授权后重钉的次序与单一理由撰写点）。round 1 的 `important`（`_path_shaped` 谓词未封闭）按轮独立记账规则不进入本轮记录，其处置仍是「待修订 C-05.1/FR-005(b) 的谓词定义（线外）」——维持披露、不阻断。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 40 成员 = plan EAS 30（spec 13 件 + 共享交付面 15 件〔含 5 pinned-test〕+ lifecycle 2 件）+ standard-spec-stage 后段成员 10（`tasks.md`、`checklists/` ×2、`checkpoints/` ×7） | plan `### Expected Artifact Set`（standard，30 成员）+ 本切片阶段规则 |
| Coverage line | `40 / 40` — missing: none | 逐成员存在性（磁盘实读，2026-12-11） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1（维持，开放） | `.specify/specs/124-docs-pattern-discipline/plan.md` | 279–285（F7 节） | — | **A1 — Fact Impact Sweep 盲区（REC_T1，线外）**：F7 结论「本线编辑保留全部这些性质，无断言需要重钉」被本线 delta 证伪——`templates/commands/docs.md` 受 `test_stage_class_wiring.py` 的 `UNCHANGED_SHA256["docs"]` 字节钉住，`skills/external/improve-docs/SKILL.md` 的新 token 越出 `test_expression_gate_wiring.py` 的 W1…W4 封闭接线面；两类守卫不在 FIS 的命中类内。修复轮已在线内消除后果（授权面扩展 + 再钉/豁免/识别对齐），但 FIS 方法本身未改——框架侧 REC_T1 维持开放，plan F7 作为阶段记录不再回写（其后的 EAS 三行扩展为更新事实，见 plan.md:200–202） |
| P2（维持，开放） | `.specify/features/124-docs-pattern-discipline.md`；`.specify/features.md` | 5 / 14 / 23；133 | — | **A2 — 两载体滞后措辞（REC_D1，线外）**：Description / Overview / Latest Review 仍载 requirements 期措辞——「至少一个既有 pytest 守卫覆盖 R2 可机械面」「R1's mechanical carrier adjudicated at plan」「Purpose 由 Reading scenario 或等价扩展承载」；本轮迁移只按派发授权写 Status 与 Status Tracking 新行，`## Latest Review` 与上述段落不在授权写面（与 round 1 同型披露）。修复建议见 §5.4 |

**五维读数（round 2 复核）**：完备性 40/40；内部一致性——FR→条款 23/23、绿点 31/31、SC→证据 10/10（SC-010 evidence 已含 359 定向集读数）、两载体状态一致（均 `Ready for Review`）；可追溯性——34 任务行全 `[X]`；依赖与前提——EP-001…EP-006 `verified`、Inherited Blockers 10 行 `not-applicable`；验收诚实——SC-001…SC-003（final）与证据相符，SC-008 `partial` 带五字段 ladder，SC-010 的失败名判据自本轮起在固定程序 359 文件定向集上**成立**（round 2 独立复跑 `comm -13 = 0`，§2.3）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2d84fbbc07990641d5aeab5673eb1cb84e4c7137` | REVIEW_BASE（区间不变量）；修复增量按子区间 `c8f6e4ebf..e645442d9` 重判 |
| Head commit | `e645442d910a7306c406171e3c70354ba1f4117c` | REVIEW_HEAD |
| Base source | `explicit` | 派发声明 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py` | 本轮复跑（逐字） |
| Smoke exit code | `0`（7 passed） | `test-evidence/review2-smoke-run.txt` |
| Smoke evidence path | `.specify/specs/124-docs-pattern-discipline/test-evidence/review2-smoke-run.txt`（存在且非空） | 同上 |
| Scope and regression verdict | **范围：pass**——修复 delta 10 文件全部 ⊆ 允许差异集 ① 与 ⑩（3 个测试由 ⑩ 的五条具名路径覆盖；requirements/plan/verification/证据 ⊆ ①）；无框架源、脚本、宪法改动。**回归：pass**——359 文件固定选择定向集（selection sha256 `87d7a527…`，复用 round-1 选择口径）本轮复跑 164 个失败名，**FIXED 3 / NEW 0**，`comm -13 = 0`；三守卫模块复跑 7 failed（全部 ∈ 243 名冻结基线）/ 95 passed，`comm -13 = 0`；round-1 三红名经 node-id 复跑 **3 passed** | `test-evidence/review2-targeted.names.txt`、`review2-compare.txt`、`review2-guard-run.txt`、`review2-targeted.txt` |
| Segment verdict | `pass` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | **无**。round 1 的 P0（I1）经本轮独立复验关闭：三红名转绿、359 定向集 `comm -13` 为空、无替补新名（167 − 3 = 164）；修复 delta 的守卫改动实质逐项核验通过（重钉值 = 当前 `templates/commands/docs.md` 实测 sha256 `35d5c61db794435cb8864f533b5ad5ea64d8b90bffc3b61061bc7af15143cf38`；expression-gate 豁免注释日期化且 `ENGINE_TOKENS` / `WIRED_TEMPLATE_NAMES` 未扩；`_mirror_violations` 回退保持「候选源存在 + 逐字节相等」，函数签名 / 测试名 / 断言消息不变；允许差异集 ⑩ 与 plan EAS 互相指针、理由唯一撰写点不重复） |

**三判读（round 2）**：正确性——修复轮三笔提交的每项改动都与其声明一一对应，且都在本轮被独立读数复核；范围——只动 REC_W1 具名目标 + 其验收校正；回归——零新增失败名。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（ARC 复跑时的两载体一致读值；迁移后复跑读 `Ready for Review`，见下） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/124-docs-pattern-discipline --repo . --feature-detail .specify/features/124-docs-pattern-discipline.md --feature-registry .specify/features.md --json-out .specify/specs/124-docs-pattern-discipline/test-evidence/review2-arc.json`（本轮复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 34 closed / 0 deferred / 0 open；`waived=[]`。**迁移后复核**：两载体翻转为 `Ready for Review` 后复跑 ARC（`test-evidence/review2-arc-post-flip.json`）仍为 `verdict=accept`、`claimed_status=Ready for Review`、`final_path` 3/3——ARC 的 `agree` 是对 final-path 三行的确定性复制，不替代实现段回归结论（no-substitution）。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine，按指针抵达）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 34 `[X]` / 0 `[~]` / 0 `[>]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + `code-review.md` + `test-evidence/review2-*` + round-1 归档 | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | 本轮记录 `blocking_entries=0`；gate `allow`（退出 0） | ✅ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 3 / 其余桶全 0；无需 waive | ✅ |

**四条件全真 → `Implemented → Ready for Review`：transition executed**。两载体同趟落账：`.specify/features.md` 124 行（状态列 + 日期化注记）、`.specify/features/124-docs-pattern-discipline.md`（`**Status**` + Status Tracking 新行）。迁移后 ARC 复跑 `accept`（见 §2.4）。`## Latest Review` 入口未写——不在本次派发授权写面（与 round 1 同型披露；A2 / REC_D1）。

## 3. Findings（Process segment — round 2 维持项）

> Round 2 未发现新的过程/工作流缺陷。以下两条为 round 1 发现，按上轮为基线**维持开放**；本轮不实现（框架侧范围外），逐条表态。引文为原文逐字。

### F1 — analyze 的具名延后项没有下游承接闭环（维持：开放）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/124-docs-pattern-discipline/test-evidence/analyze/merged-report.md` §4（a1-F012 行）；`.specify/specs/124-docs-pattern-discipline/tasks.md:194`（T032 行）
- **Evidence** (verbatim quotes):

  ```
  | a1-F012 | MEDIUM | 具名延后 / open | 特性注册表行与详情页仍写「≥1 个既有 pytest 守卫 / R1 载体制裁归 plan」，滞后于五面守卫终裁；T032 在 implement 期刷新。 |
  - [X] T032 [blockedBy: T029,T030] 更新 registry 载体：`.specify/features/124-docs-pattern-discipline.md`（Status Tracking 增 implement 行、Key Changes、Last Updated）与 `.specify/features.md` 124 行（实现读数 + Last Updated；状态按 implement 完成度读数，不在本行预先翻转）
  ```

- **Why it's a problem**: 延后项把处置指派给 T032，而 T032 的声明范围不含被点名滞后的 Description / Overview / Latest Review 行；制品侧后果即 §2.2 的 A2，连续第二个特性线同型复发。
- **Disposition（round 2）**: **开放（接受，不实现）**。框架侧 REC_W2 未落地（不在本线范围）；本线只维持披露。
- **Proposed fix**: analyze 的每条具名延后必须给出承接载体与可核对处置；下游收口按延后清单逐条复读并记录 fixed / carried / waived，缺项即收口未完成。

### F2 — review 派发的写面枚举与组合的双记录/双载体规则不一致（维持：开放）

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发约定；`external — run dispatch brief`）；组合 owner `shared/workflow/acceptance-hardening.md` § Review Composition；`templates/commands/review.md` § Output and placement
- **Evidence** (verbatim quotes):

  Round 1 派发 brief：

  ```
  只提交 `review.md` 与阶段证据（含 review.jsonl E3 行）；不 push；只推进当前阶段
  只读纪律：… 唯一写面 `review.md` + `test-evidence/` 内新增证据
  ```

  组合 owner（`shared/workflow/acceptance-hardening.md` § Review Composition § Records and rotation）：

  ```
  A composed run writes two records: `review.md` (the four segments plus ARC) and `code-review.md` (the code segment).
  ```

  且 `templates/commands/review.md` § Output and placement 要求结论落在「报告代码小节 + feature detail 的 `## Latest Review` 入口」。

- **Why it's a problem**: 代码段 `triage=run` 时组合要求写 `code-review.md`，结论还要求落 feature detail 的 `## Latest Review`；派发 brief 的写面枚举与之不一致，执行者只能自行裁定取舍。
- **Disposition（round 2）**: **开放（接受，不实现）**。本轮派发 brief 已显式枚举 `code-review.md`（较 round 1 有改善），但 `## Latest Review` 仍不在授权写面——本轮继续按 brief 边界不写并披露；REC_C1 框架侧未落地。
- **Proposed fix**: 在 review 派发块把写面写成「`review.md` + `code-review.md`（`triage=run` 时）+ 阶段证据」，并明确 `## Latest Review` 入口由哪个阶段落账（review 或 seal）。

## 4. What Worked — Preserve (Brief)

- **REC_W1 的修复次序与克制**：先授权面（⑩ 五条具名路径 + EAS 三行指针）→ 再守卫对齐 → 最后复跑落证据；三处守卫改动都只对齐「授权面 / 识别面」，不改变任何守卫要断言的性质（重钉值 = 实测字节；回退识别仍以逐字节相等为唯一判据；豁免注释日期化）。
- **round 1 定向集职责再次兑现**：本轮 359 文件复跑的 164 名与基线逐名对照 `comm -13 = 0`，FIXED 3 / NEW 0 —— 修复没有以新失败名替补旧失败名。
- **单一理由撰写点**：允许差异集 ⑩ 的扩展理由只写一次，plan EAS 三行按指针引用——one-source-of-truth 纪律在修复轮得以实践。
- **验收诚实性校正**：SC-010 的失败名判据从「两模块读数」修正为「固定程序 359 定向集」，并在本轮被独立复跑证实（round-1 指出的验收诚实性缺口关闭）。
- **ARC 与两载体**：migration 前后两次 ARC 均 `accept`，final_path 3/3；`Ready for Review` 翻转后 checker 仍接受（`Ready for Review` 属 Implemented-family claim）。
- 与 round 1 相同的保留项：五面守卫的引擎复用与零写仓库树；记录式硬门载荷；相对判据（集合差 / 名称级）；零新脚本、宪法零改动。

## 5. spec-kit / SDD Improvement Recommendations（round 2 状态）

> 状态标记：`closed` = 已由本线修复并复验；`open` = 维持开放（框架侧，本线不实现）。

### 5.1 Template Improvements

- **REC_T1 — Fact Impact Sweep 增加两类守卫命中面**（**open**） — Target: `templates/plan-template.md`（§ Fact Impact Sweep；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`）与 `skills/internal/create-plan/SKILL.md` 的 FIS 方法段。Change: 在 token/wording 扫描之外，强制扫描两类既有守卫面——(i) 测试中的**字节 pin**（`UNCHANGED_SHA256` 一类映射）对被编辑文件的命中；(ii) 测试中的**封闭接线 / 允许集合**（W1…W4、allowlist、closed-set 常量）对新增 token 的命中。命中即 affected，必须在 EAS 与允许差异集内落再钉 / 扩集，或改写编辑形态。Source: A1 / I1. Expected impact: 合法编辑不再把字节 pin 与封闭集合守卫静默变红，特性线不再因授权面缺口停在评审阶段。**Round 2 状态：open —— 本线以修复轮消除后果，方法未改。**

### 5.2 Command Prompt Improvements

- **REC_C1 — review 派发写面去二义（123 REC_C1 复发）**（**open**） — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块）。Change: 写面枚举报 `review.md` + `code-review.md`（triage=run）+ 阶段证据，并指名 `## Latest Review` 入口的落账阶段。Source: F2. Expected impact: 每次 review 不再重新裁定写面冲突。**Round 2 状态：open —— 本轮 brief 已列 `code-review.md`，Latest Review 归属仍未定。**

### 5.3 Workflow Improvements

- **REC_W1 — 本线三项回归的修复与授权面修订**（**closed**） — Target: `.specify/specs/124-docs-pattern-discipline/requirements.md` ⑩ / plan EAS；`tests/contract/{test_stage_class_wiring,test_expression_gate_wiring,test_channel_engineering}.py`。Change（已落地）: `0260767f0` 授权面 → `2b613f983` 守卫对齐 → `e645442d9` 复跑与度量口径修正。Source: I1 / A1. Expected impact: 评审门回到可迁移状态。**Round 2 状态：closed —— 由本轮独立复跑复验（FIXED 3 / NEW 0）。**
- **REC_W2 — analyze 延后项附下游处置验证**（**open**） — Target: `skills/internal/analyze-artifacts/references/validation-and-report.md`（报告骨架）与 `skills/internal/implement-feature/SKILL.md`（收口复读义务）。Change: 每条具名延后给出承接载体 + 可核对处置；下游收口逐条回读并记录 fixed / carried / waived。Source: F1. Expected impact: 已检出的真实缺陷不再随 `Implemented` 制品出线。**Round 2 状态：open。**

### 5.4 Documentation Improvements

- **REC_D1 — 刷新 124 两载体的终裁措辞**（**open**） — Target: `.specify/features/124-docs-pattern-discipline.md`（Description / Overview / Latest Review 三处）与 `.specify/features.md`（124 行描述）。Change: 把「至少一个既有 pytest 守卫」「R1's mechanical carrier adjudicated at plan」「或等价扩展」替换为终裁表述（五面守卫 / 定向契约测试 / 无等价扩展通道），并同步 analyze `a1-F012` 的关闭读数。Source: A2. Expected impact: 注册表与详情页不再与规范正文相抵。**Round 2 状态：open —— 本轮只按授权写 Status 与 Status Tracking 新行，载体的叙述段落未动。**

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) | Round 2 status |
|----------|----------------|--------------------------|-------------------|----------------|
| P0 | REC_W1 修复三项回归 + 授权面修订 | `.specify/specs/124-docs-pattern-discipline/`（⑩ / EAS）；三个 `tests/contract/` 守卫 | I1 / A1 | **closed** |
| P1 | REC_T1 Fact Impact Sweep 增加字节 pin 与封闭集合命中面 | `templates/plan-template.md`；`skills/internal/create-plan/SKILL.md` | A1 / I1 | open |
| P2 | REC_W2 analyze 延后项附下游处置验证 | analyze 报告骨架；implement 收口义务 | F1 | open |
| P2 | REC_C1 review 派发写面去二义 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F2 | open |
| P2 | REC_D1 刷新两载体终裁措辞 | `.specify/features/124-docs-pattern-discipline.md`；`.specify/features.md` | A2 | open |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. (Round 1 的报告正文作为历史提交 `a5553809f` 的事实被具名引用，但本报告不以它作为任何判定的前提。)
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: round 2 raises **zero new P0**; the round-1 P0 (I1) was re-verified as closed by this run's own empirical re-runs (not by the repair round's self-report). This is not the vacuous zero-P0 wording because a P0 exists in the round-1 history and its closure is evidenced.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
