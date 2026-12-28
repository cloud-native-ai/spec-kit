# SDD 评审报告：133-loop-state-recovery（Loop-State Recovery — 补齐 Feature 065 的 065b/065c 剩余切片）

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=b0e6ef62c67e61d775d1756afffbdf95fa690029`（short `b0e6ef62c`）；`REVIEW_HEAD=5e479431764f6454a893906bb1143e9e79e21f02`（short `5e4794317`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD`（状态脊 § U4 — implement；checkpoint 07）一致。其后的 `f1b64ad74`（U4 `HARD_GATE_END_SHA` 重写为 close-out 提交）与 `fd545c885`（U4 implement records：closure rerun / guard readings / wrap-up / checkpoint 07 / workspace signature）为 range 外推记录提交，比对固定于 REVIEW_HEAD。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 requirements→implement 各阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 133 / `133-loop-state-recovery` |
| Requirement Name | Loop-State Recovery（循环状态恢复 — 补齐 Feature 065 的 065b/065c 剩余切片） |
| Related Feature | Feature 065 SDD 循环中断感知与状态恢复（Loop Interruption Awareness & Recovery）（绑定演化规格，无 Feature 133 行/详情） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains HEAD` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `133-loop-state-recovery` |
| Commit SHA | `5e479431764f6454a893906bb1143e9e79e21f02`（short `5e4794317`，REVIEW_HEAD）；评审运行时 HEAD 为 `fd545c885f4d8ec5f3cecd258edc3944adada5ee`（其后仅 U4/记录提交，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/133-loop-state-recovery` |
| Review Date | 2026-12-18 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `5e4794317`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 404 | `.specify/specs/133-loop-state-recovery/requirements.md` | 20 FR / 10 SC（final 7 / supporting 3）/ 16 A / 7 RS / 6 EP / clarify 5 Q + addendum；`**Input**` 逐字承载两条委托原文 |
| plan.md | 437 | `.specify/specs/133-loop-state-recovery/plan.md` | 26 行 Constitution Check / 2 Decision Tensions / EAS 27 成员 / Mirror Obligations / Fact Impact Sweep F-1…F-14 / Execution Premises / Inherited Blockers |
| research.md | 173 | `.specify/specs/133-loop-state-recovery/research.md` | M-01…M-10 实测 + R-01…R-16 裁决 |
| data-model.md | 227 | `.specify/specs/133-loop-state-recovery/data-model.md` | E-01…E-12 / I-01…I-13 / V-01…V-20 / 旗标与动作矩阵 |
| quickstart.md | 179 | `.specify/specs/133-loop-state-recovery/quickstart.md` | S-1 已执行基线 + S-2…S-10 计划场景（Premises + route (b)） |
| contracts/ ×4 | 149 | `.specify/specs/133-loop-state-recovery/contracts/` | 70 条款 C-01…C-70（check-spine 16 / recovery-program 32 / interruption-forms 9 / compatibility-and-tests 13），各恰一次 |
| feature-ref.md | 106 | `.specify/specs/133-loop-state-recovery/feature-ref.md` | 绑定 / 切片边界 / 10 交付根 / 镜像映射 / FR→条款 20 行 / SC→证据 10 行 / 跨特性边界 4 行 |
| tasks.md | 399 | `.specify/specs/133-loop-state-recovery/tasks.md` | 52 任务行（全 `[X]`）/ 9 相位 / Tests Mode ON / GATE-1…GATE-6 / `[green:]` 70 条款；DoD-8 void-annotated、`**DoD Status**: green-with-void` |
| verification.md | 220 | `.specify/specs/133-loop-state-recovery/verification.md` | 7 个红跑五键块 / SC-001…SC-010（final pass 7/7；SC-010 partial 五字段阶梯）/ smoke 三键 / GATE-1…6 读数 / joint acceptance / Status-flip ruling / HARD_GATE 两行 |
| checklists/ ×2 | 146 | `.specify/specs/133-loop-state-recovery/checklists/` | requirements.md（45）+ requirements-quality-2026-12-18.md（101；40 CHK / 12 类高风险面） |
| checkpoints/ 01–07 | 328 | `.specify/specs/133-loop-state-recovery/checkpoints/` | 7 份阶段 checkpoint（direction audit 全 `on-track`） |
| test-evidence/ | — | `.specify/specs/133-loop-state-recovery/test-evidence/` | 阶段证据（guard/red-first/mutation/self-test/baseline-diff/scope-closure/closure-verdict + 副本 + us1–us6 + analyze findings 7 份 + merged-report）+ E3 行（requirements/clarify/plan/tasks/checklist/analyze/implement/review） |
| notes/ ×3 | 486 | `.specify/specs/133-loop-state-recovery/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| 框架源 ×4 | — | `skills/external/sdd-loop-driver/scripts/loop-state.py`（5276）· `references/state-awareness.md`（212）· `SKILL.md`（292）· `references/stage-prompts.md`（494） | 065b check-spine/两类形态 + 065c recover 单文件扩展 / owner reference / Hard Requirements / 最小指针 |
| 镜像 ×4 | — | `.specify/skills/sdd-loop-driver/` 同名 4 文件 | 由 `sync-mirrors.py --write` 生成，与源逐字节一致（35 files byte-identical） |
| docs 页 | 146 | `docs/reference/skills/sdd-loop-driver.md` | 状态感知章节更新：check-spine / recover 实际能力与调用形态 |
| 守卫模块 ×6 | 6791 | `tests/unit/test_loop_state_spine_recovery.py`（1222）· `tests/contract/test_loop_state_check_spine_contract.py`（424）· `tests/contract/test_loop_state_recovery_contract.py`（1031）· `tests/integration/test_loop_state_recovery_matrix.py`（1686）· `tests/contract/test_loop_state_contract.py`（807）· `tests/unit/test_loop_state_engine.py`（1621） | 4 新模块（54 tests）+ 既有 contract 单点重钉（T041）+ 既有 engine 两处夹具对齐（+2 行） |
| 生命周期载体 ×2 | — | `.specify/features/065-loop-interruption-recovery.md`（123）· `.specify/features.md`（159） | 两载体状态一致 `Implemented`（close-out `b021a6919` 翻转） |
| 评审产物 | — | `.specify/specs/133-loop-state-recovery/review.md` · `code-review.md` | 本报告 + 代码段记录（receipt 50/47/3/0；gate allow） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（20 FR / 10 SC / 16 A / 7 RS / 6 EP；手工 scaffold 固定身份；候选绑定 065 记录不预设） | commits `395846dcb` / `c52f83b37`；checkpoint 01；`test-evidence/verbatim-check.txt`（63 + 119 chars 双 PASS）；`requirements-validator.txt` 0/0 | 是（设计内）：`create-new-requirements.sh` 未运行（branch/spec 已预建，固定身份，同 123/125 先例）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守自裁；5 Q→A 写回 Clarifications；reuse-first 复扫裁定绑定 Feature 065，不新建 133 行/详情） | commits `094164776` / `b75d808b0`；checkpoint 02；`test-evidence/{clarify-facts,clarify-gates,clarify.jsonl}`；`overlap-check` clear | 否（披露：observer-w1 检出派发 prompt meta 旁路缺失，驱动按「写 prompt + 写 meta → reserve → dispatch」即时纠正并留痕） |
| 3 | plan 落盘（26 行 Constitution Check / 2 Decision Tensions / EAS 27 成员 / Mirror Obligations / Fact Impact Sweep F-1…F-14；research M-01…M-10 + R-01…R-16；data-model 12/13/20；4 契约 70 条款；quickstart；feature-ref） | commits `2aecb274f` / `f91003518`；checkpoint 03；`test-evidence/{plan-gates,plan-audit,research-measurements,plan.jsonl}`；pre-analyze plan pass（0 errors / 81 expected advisories） | 否（披露：plan 未运行 `/speckit.plan` setup 脚本，固定身份；PLAN CONSTRAINT 于 U4 登记） |
| 4 | tasks 落盘（52 任务行 / 9 相位；Tests Mode ON；70/70 条款 `[green:]`；`coverage-baseline.txt` 787 行冻结） | commits `39b1b71da` / `120ec5efc`；checkpoint 04；`test-evidence/{tasks-gates,coverage-accounting,tasks.jsonl}`；PLAN-EDIT `quickstart.md` +1/-1（minor，`audit-plan-changes` undeclared=false） | 否（1 条 declared minor PLAN-EDIT） |
| 5 | checklist（40 CHK / 12 类高风险面 / 100% 追溯锚；既有 `checklists/requirements.md` 未改） | commits `d96322873` / `09bbdf9ae`；checkpoint 05；`test-evidence/{checklist-gates,checklist-spec-readings,checklist-selfcheck,checklist.jsonl}` | 否；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子 → usage exit 2（F3） |
| 6 | analyze R1 检测波：3 只读 worker（a1/a2/a3）→ C2 / H8 / M23 / L14（47 条）；10 个 fresh-context 验证器（一 finding 一验证器）→ confirm 10 / downgrade 0 / reject 0 → 门未过 → repair-r1 | `test-evidence/analyze/{a1,a2,a3}-findings.md`；verdict JSON ×10；commit `1bfd5b04a`（repair-r1：10 files，10 条确认 C/H 全闭合） | 是（设计内回环）：repair-r1 触碰 5 条 plan-owned 路径，均 `PLAN-EDIT minor`（`audit-plan-changes` `undeclared=false`）；requirements rebaseline `2aecb274f` → `1bfd5b04a`（20 FR / 10 SC 集合不变） |
| 7 | analyze R2 全量重跑（3/3 读域被 repair-r1 触碰）：新增 C0 / H0 / M25 / L19；R1 确认 C/H 10 条全闭合（unresolved 0 / partial 0）；门判定 **PASS** → integrate；开放 M/L 44 条（25M/19L）转 implement 关注 | `test-evidence/analyze/r2-a{1,2,3}-findings.md`；`merged-report.md`（452 行）；checkpoint 06（`b0e6ef62c`）；`analyze.jsonl` E3 `not-run-docs-only` | 否；loop-state snapshot `UNKNOWN`（多包阶段无 stage 级四件套，按 128 先例如实记录，F1） |
| 8 | implement pkg1：E2 全量基线一次性冻结（rc 1 / passed 11277 / failed 285，names 285, sha256 `d7399d05…`）+ 共享层 + US1 两类形态 + US2 红测；pkg1 首验 pass（15/15） | commits `a167c4266` → `e080ced26` → `2479bab26`；repair-r1 `6f7df7bb7`（fixture-only +2 行 `write_watchbeat`，断言零改动）；`baseline-failed.txt`；`notes/red-first-evidence.md`；4 红跑块 | 是（具名偏差）：C-51/C-52 落地使两条既有 065a 测试夹具转红 → 驱动 fast-fail 裁定 fixture-only 对齐（`implement-repair-r1`）；E2 基线 referent 与 task-row premise 差异披露（captured `b0e6ef62c` vs premise `2aecb274f`，无语义漂移） |
| 9 | implement pkg2（US2 check-spine + US3 recover）→ 首验 fail（`PKG2-F001` P1：`--salvage` 重分类后未重查 attempt-known，`--apply` 抛 TypeError 且脊留 pending）→ repair-r2（重查 attempt-known + `recovery_attempt_text()` + 回归测试）→ 复验 pass（21/21） | commits `b456c6cc2` / `394482201` / `eab904524` / `07e0cb30a`（self-test 夹具对齐）；repair-r2 `b0b491050`；`test-evidence/{us2-check-spine,us3-recover,implement-repair-r2}.txt/md` | 是（设计内回环）：独立验证发现真实缺陷 → 修复 + 回归测试；`07e0cb30a` 为 pkg2 自披露 fixture-only |
| 10 | implement pkg3（US4 锁/幂等/失败可见/stale-unisolated + US5 文档/镜像 pin）→ 首验 pass（16/16）；`sync-mirrors.py --write --only skills/external/sdd-loop-driver` → `--check` 35 files byte-identical | commits `5baa9066a` / `8c40f02bc` / `d83c94089` / `eaf7b1358`；`test-evidence/{us4-locks,us5-docs,us6-docs-mirror}.txt` | 否 |
| 11 | implement pkg4（US6 结构守卫 + T041 单点重钉 + self-test recover 用例 + 3 项变异演练 + baseline diff + scope closure + Polish：quickstart run / SC closure / smoke / GATE-1…6 / closure accept / close-out 翻转）→ 首验 fail（`PKG4-F001` P1：DoD-8 前提句翻后未 void 标注）→ repair-r3（DoD-8 行内 void 注释 + `green-with-void` + verification 点名）→ 复验 pass（16/16） | commits `ca08f78d8` / `9496ba619` / `125d92162` / `ecd8c5ef1` / `2940e3738` / `b021a6919`（close-out：closure-verdict.json + 身份行 + 两载体 `Planned → Implemented`）/ `ccc83f80b` / `25313c4ee`；`test-evidence/{mutation-drills,self-test,baseline-diff,scope-closure,implement-repair-r3}.txt/md` | 是（具名偏差）：T051 字面 6 模块 smoke 遇 2 条冻结基线既有失败 → 按 090 先例 `--deselect` 取 exit 0 并同文件披露；T039 结构守卫 authoring 即绿（未伪造 red-run block）；closure 序列两次输入/记录修复后 accept（`stage-evidence-index.md` Notes 披露） |
| 12 | implement-integrate + U4：`closure-verdict-rerun.json` 独立复跑 accept（close-out 树 `b021a6919`，claimed_status Implemented）；HARD_GATE 两行（BASE=3ee961a17 / END=2940e3738 候选树）；U4 重写 END 为 `b021a6919`（`f1b64ad74`）；U4 读数 `u4-rerun.json` accept、`u4-guard-reading.txt` 14 passed / 2 failed（均 baseline 285 内） | commits `5e4794317` / `f1b64ad74` / `fd545c885`；`test-evidence/{closure-verdict,closure-verdict-rerun,u4-rerun}.json`；`stage-evidence-index.md`；checkpoint 07 | 否；已知事实核对：① `test_closure_hard_gate.py` 两失败 `test_u4_additive_readings_present` / `test_in_set_structural_invariants` 均在 `baseline-failed.txt:28-29` 内（非本线回归）；② `git rev-parse b021a6919^` == `CLOSURE_READING_COMMIT` `2940e3738` ✓ |
| 13 | review（本次）：代码段 base/head explicit → triage=run（8 条 code path）→ start → 7 notes → receipt（changed 50 / judged 47 / skipped 3 / gap 0）→ gate allow（blocking 0 / important 0 / suggestion 2 / nitpick 1 / question 0 / praise 4）→ capture skipped hat=framework；定向 12 模块 261 passed / 15 failed（全 ∈ baseline 285，`comm -13` = 0）+ 1 serial passed；smoke 复跑 105 passed + 1 serial rc 0；mirror `--check` rc 0 + 4 `cmp` rc 0；ARC 复跑 accept agree | 本文件；`code-review.md`；`test-evidence/{review-selection.txt,review-targeted.txt,review-targeted-failed-names.txt,review-new-failures.txt,review-smoke-run.txt,review-mirrors.txt,review-arc.json,review.jsonl}` | 否；写面按派发 brief 枚举含 `review.md` + `code-review.md`（triage=run）+ `test-evidence/review-*` + Wrap-up 记账（129 F2 的写面冲突在本线 brief 已修正，未复发） |

**过程段结论：pass（不阻断）。** 阶段链 requirements → clarify → plan → tasks → checklist → analyze（R1 检测波 + 10 验证器 + repair-r1 + R2 全量重跑 + 归并）→ implement（4 包串行 + 逐包独立 verifier + repair r1/r2/r3 + integrate + U4）完整，checkpoint 01–07 齐备且 direction audit 全 `on-track`；各阶段确定性门（validate-requirements / pre-analyze / decomposition / validate-tasks / account-clause-coverage / validate-decision-tensions / validate-checklist / analyze C-H 门）均通过。**Commission Fidelity**：本评审独立复算 `**Input**` 载荷（2 条字段行）：两条原文逐字符子串命中（`quote_1` 63 chars / `quote_2` 119 chars，含中文标点与路径原样）；`git diff 2aecb274f..HEAD -- requirements.md` 无任何 `**Input` 行变更（plan 以来未改）。**裁定先例核查**：① 115 记录式硬门——payload `closure-verdict.json` verdict=accept / `final_path` 7/7 pass、身份行 `CLOSURE_READING_COMMIT=2940e3738` == `b021a6919^`、close-out 树复跑 `u4-rerun.json` accept、记录式硬门两行齐备且 END 已重写为 `b021a6919`、包含性守卫读数在 baseline 内——逐项齐备，未被违反；② T049/DoD-8 字面「stays Planned」与框架冲突——驱动 fast-fail 裁定按 Pre-Status-Flip Gate 在 close-out 翻转两载体，T049 行内加注、DoD-8 行内 void 注释 + `**DoD Status**: green-with-void`、`verification.md` § Status-flip ruling 点名（`implement-repair-r3` `25313c4ee`）——处置与 076 先例一致，未被违反；③ repair-r1 的 plan-owned 触碰 5 路径均 `PLAN-EDIT minor` 且 `audit-plan-changes` `undeclared=false`；④ 无 push、无 Feature 133 行/详情、无既有 spec 目录改写。**已知事实核对**：① 两 `test_closure_hard_gate.py` 失败在 `baseline-failed.txt:28-29`；② 两载体 `Implemented` 于 `b021a6919` 同趟翻转；③ repair fixture 对齐（`6f7df7bb7` +2 行、`07e0cb30a`）断言零改动；④ analyze 2 轮 + 1 次 rebaseline + 44 条开放 M/L 有意延后；⑤ pkg2/pkg4 修复链（fail → repair-r2/r3 → pass）与 T051 smoke deselect 披露；⑥ Feature 065 绑定维持，`.specify/features.md` 065 行 Description 已更新为 "delivered under feature 133 (065b/065c)"（无 `remain Planned` 措辞残留；该短语只出现在 clarify 的 dated 历史记录内，属历史记录不算残留）；⑦ `audit-plan-changes` basename 路径陷阱已按 spec 相对路径复核。**同作者检测门未触发**（制品由先序阶段子代理会话产出，本评审为独立会话）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 0 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 7 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 1 |
| Command Prompt | 1 |
| Automation / Scripts | 3 |
| Workflow | 1 |
| Documentation | 1 |

**P0 校验状态**：No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

（计数口径：§3 的过程段发现 F1–F6（P2 ×6）+ §2.2 制品段发现 A1（P2 ×1）；§2.3 实现段无发现。）

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `b0e6ef62c67e61d775d1756afffbdf95fa690029` | `git-delta-review.sh base --spec .specify/specs/133-loop-state-recovery --since b0e6ef62c --head 5e4794317 --json`（`base_source=explicit`） |
| Head commit | `5e479431764f6454a893906bb1143e9e79e21f02` | 派发声明的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `50` / `47` / `3` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated` | 回执：3 个机器生成的原始捕获/冻结名单以法定理由 `generated` 跳过，跳过不计覆盖信用；无 blocking/important |
| Gate verdict | `allow` | `report --summary --file .specify/specs/133-loop-state-recovery/code-review.md`：blocking 0 / important 0 / suggestion 2 / nitpick 1 / question 0 / praise 4；退出 0 |
| Reason, when one applies | 跳过文件全部为机器生成的冻结名单/原始捕获（`.specify/specs/133-loop-state-recovery/baseline-failed.txt`、`coverage-baseline.txt`、`test-evidence/e2-baseline-run.txt`）；其余 47 个实质文档、证据与代码文件逐文件判读；`triage=run`（basis：8 个 code path）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；capture 输出行 |
| Uncommitted scope | 回执时点 7 个未提交路径（评审自身产物：`test-evidence/review-{selection,targeted,targeted-failed-names,new-failures,smoke-run,mirrors}.{txt}` + `review-arc.json`；其后写出的 `review.jsonl` / `review.md` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=7`；同句在 `code-review.md` |
| Record | `.specify/specs/133-loop-state-recovery/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：2 条 `suggestion`（docs 页小节标题仍写 `状态感知快照（065a-state-awareness）`；新 unit 模块 `pytestmark = pytest.mark.unit` 使用未注册 marker 产生 192 条警告）、1 条 `nitpick`（`unique_handoff_path()` 的 `candidates` 局部列表死代码）、4 条 `praise`（严格解析器与宽松快照读取器独立；只改 fence 内并逐字节保留散文的原子写；PKG2-F001 重查 attempt + `recovery_attempt_text()`；锁协议 holder/break-lock/action-changed）。`important` 为 0，无逐条回应义务。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 37 成员 = plan EAS 27 具名成员（10 件规格制品 + 4 框架源 + 4 镜像 + docs 页 + 4 新守卫模块 + `test_loop_state_contract.py` + 2 生命周期载体）+ standard-spec-stage 成员 `requirements.md` + 后段阶段产物 9（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-18.md`、`checkpoints/01-requirements.md`…`07-implement.md`） | `plan.md` § Expected Artifact Set（standard，27 成员，lifecycle target present）+ § Project Structure + 阶段规则 |
| Coverage line | `37 / 37` — missing: none | 逐成员存在性（本评审实读复算） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/133-loop-state-recovery/tasks.md` | 6（同型残留 70） | — | 头部 `**Related Feature**: … — Status \`Planned\`` 与 Plan-Derived Coverage 第 26 行注记「（状态保持 Planned）」在 close-out 翻转（两载体 `Implemented`）后未加注：只有 T049 行与 DoD-8 带 Pre-Status-Flip ruling 注释；读者据 tasks.md 头会读到与两载体冲突的状态声明。修复：按 T049 行内同款裁定注记补齐这两处（或删去「Status `Planned`」字样） |

**五维读数**：**完备性** 37/37（EAS 27 成员、`requirements.md`、2 份 checklist、7 份 checkpoint 均在磁盘且非空）；**内部一致性**——FR→条款 20/20（`feature-ref.md`）、条款 C-01…C-70 各恰定义一次（16+32+9+13=70，且 tasks.md 的 70 个 `[green:]` 认领逐条对应、无重复；Format 段的 `[green: contracts/<file>#<C-NN>]` 只是模板示例）、SC→证据 10/10（`verification.md` 逐条 `_note` 指针指向的 `test-evidence/` 文件全部在位非空）、两载体状态一致（`Implemented`）、OSOT 定义点计数 = 1（规则/字段封闭集 owner 为 `references/state-awareness.md`；`SKILL.md`/`stage-prompts.md`/docs 页只按指针引用，未复述表）；1 条 P2 文本级残留（A1，非阻断）。**可追溯性**——20 FR 全部至少一条任务行引用（最小 FR-020=2、FR-001=3）；52 任务行全 `[X]`（open 0、deferred 0）；10 SC 均有状态行与证据指针；SC-001…SC-007（final）全 `pass`。**依赖与前提**——EP-001…EP-006 在 plan 表全部 `verified`/`unverified` 已如实记录（EP-003 由 implement 实测收口）；Inherited Blockers 按 plan 表处置（058 的 9 条抽取行全 `not-applicable`，065 无抽取行）；RS-004/RS-005/RS-007 joint acceptance 读数在 `verification.md` § Joint acceptance。**验收诚实**——7 个红跑五键块完整（exit 1、failing_count 与 names 条数 4/3/5/8/10/4/3 一致、evidence 路径存在非空）；smoke 三键恰一组（本评审复跑 105 passed + 1 serial rc 0，与记录一致）；SC-010 `partial` 走 supporting 路径并带完整五字段阶梯（`blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`）；无 P0 级验收不诚实。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `b0e6ef62c67e61d775d1756afffbdf95fa690029` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `5e479431764f6454a893906bb1143e9e79e21f02` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_loop_state_spine_recovery.py tests/contract/test_loop_state_check_spine_contract.py tests/contract/test_loop_state_recovery_contract.py tests/integration/test_loop_state_recovery_matrix.py tests/contract/test_loop_state_contract.py tests/contract/test_sdd_loop_driver_skill.py --deselect tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads --deselect tests/contract/test_sdd_loop_driver_skill.py::test_the_goal_team_section_uses_the_binding_model` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（105 passed + 1 declared-serial passed） | 本评审复跑：`test-evidence/review-smoke-run.txt`（rc 0） |
| Smoke evidence path | `.specify/specs/133-loop-state-recovery/test-evidence/smoke-2026-12-18.txt`（存在且非空；65 行，含字面 T051 6 模块命令 rc=1 的披露与 deselect 形态读数） | `verification.md` § Smoke test record；本评审复跑证据另有 `review-smoke-run.txt` |
| Scope and regression verdict | 范围：本区间 50 文件 = 4 框架源 + 4 镜像 + docs 页 + 4 新守卫模块 + 2 既有测试修改（T041 单点重钉 + 2 行夹具）+ 2 生命周期载体 + 规格制品/证据/记录类；零新增脚本/服务/第二数据文件/常驻进程；`schema_version=1` 仅追加；镜像 `--check` rc 0（35 files byte-identical）+ 4 对 `cmp` rc 0。回归：定向 12 模块 277 tests → 261 passed / 15 failed + 1 serial passed，15 失败名全在 `baseline-failed.txt` 285 名内（`comm -13` 0 行，`review-new-failures.txt` 空）；feature smoke 105 + 1 serial rc 0；既有 065a 六类形态/派生映射零回归（`test_065a_snapshot_regression_control` 与 `test_loop_state_engine.py` 既有断言保持）。已披露：SC-010 字面包含性差 29 路径（driver slot 1 + authorized repair fixture 1 + framework stage-accounting 27；supporting 路径 partial，五字段阶梯齐备）；T051 字面 smoke 2 条冻结基线失败按 090 先例 deselect | `review-targeted.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`、`review-smoke-run.txt`、`review-mirrors.txt`、`git diff --name-only b0e6ef62c..5e4794317` |
| Segment verdict | `pass` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | 无实现段发现：delta 逐项对应 requirements/tasks；check-spine 校验器（23 码封闭表、信封、退出码、身份校验、`--out` 边界）、两类新形态与动作阶梯插入（watch 之后、DONE/verify 之前）、recover 六动作（dry-run 默认 / `--apply` / 六旗标 / salvage 重分类 / retry 隔离 / stop 上送件 / 同轴锁 / 幂等 / stale-unisolated）、文档/镜像双身份与守卫均在 delta 中可指认；SC-001…SC-007（final）读数与证据相符；回归零新增失败名；红先/绿后证据为本 delta 产出 |

**三判读**：**正确性**——FR-002…FR-005 的 `check-spine`/两类形态/阶梯由 unit 矩阵与 contract 守卫逐条钉住并绿（含 23 码封闭表契约测试与身份校验 temp git repo 测试）；FR-007…FR-015 的 recover 语义由 contract + integration 矩阵（resume 提交范围/拒绝、salvage 先写脊后提交、retry 隔离/部分失败、stop 四要素、锁竞争/break-lock/action-changed、两线并发、原子写、pending→applied/failed、int 幂等）钉住；FR-016 的既有语义由 065a 回归对照与 T041 单点重钉守住；FR-017 的文档与镜像由 doc pin + `sync-mirrors --check` 钉住；FR-018 的红先/变异/基线由 7 红跑块、3 项变异演练、`comm -13` 空读数与本评审复跑支撑。**范围**——50 文件均落 EAS 成员 ∪ 规格子树证据/生命周期载体 ∪（range 外）驱动记录；无新机制/服务/依赖；`skills/external/sdd-loop-driver/scripts/loop-state.py` 及其镜像为唯一可执行面变更；PLAN-EDIT 全程 0 触碰（`audit-plan-changes` touched=[] classification=none）。**回归**——定向 12 模块与 smoke 复跑按名字级基线对照零新增失败；镜像全量 `--check` rc 0；`--self-test` 64 passed / 0 failed（记录）；三项变异演练各转红并 sha256 复原（记录）；既有断言零削弱（仅 T041 批准的单点更新 + 2 行夹具补丁，均披露）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（`.specify/features/065-loop-interruption-recovery.md` `**Status**` 与 `.specify/features.md` 065 行一致） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **7** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **7** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/133-loop-state-recovery --repo . --feature-detail .specify/features/065-loop-interruption-recovery.md --json --json-out .specify/specs/133-loop-state-recovery/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 52 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`。`final` 路径 7 条 = SC-001…SC-007（全 `pass`）；SC-008/SC-009 为 supporting `pass`、SC-010 为 supporting `partial`（带五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 open/deferred 任务行（52 `[X]` / 0 open / 0 deferred）；(b) 评审两记录已产出（本文件 + `code-review.md` + 阶段证据）；(c) 当前 `code-review.md` 无 `blocking` 条目（0，gate allow）；(d) 无 `final` 路径判据处于 blocked/deferred/fail/partial（7/7 pass，无需 waive）——**全部成立**。按无人值守 disposition（owner：`templates/feature-details-template.md` § The `Implemented → Ready for Review` gate）本运行**停在迁移之前**、如实报告；`blocking-unresolved` 不适用；两载体状态保持 `Implemented`（本阶段派发写面为 `review.md` + `code-review.md` + `test-evidence/` + Wrap-up 记账，不含 registry 翻转，同 129 先例；`## Latest Review` 追加同样在写面之外）。

## 3. Findings（Process segment — problems & improvement targets）

### F1 — 多包阶段（analyze / implement）的 `loop-state` 快照恒读 `loop_state=UNKNOWN`（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/133-loop-state-recovery/checkpoints/06-analyze.md:8`（同型 Observation `:47`）；状态脊 § U4 — analyze / § U4 — implement；引擎 `skills/external/sdd-loop-driver/scripts/loop-state.py`（absolute: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/133-loop-state-recovery/skills/external/sdd-loop-driver/scripts/loop-state.py`）
- **Evidence** (verbatim quote):

  ```
  - loop-state snapshot 披露：`loop_state=UNKNOWN`（多包阶段无 stage 级四件套 `status-...-analyze`；按 128 先例如实记为工具读数，非阻断；产物面核验已独立完成）
  ```

- **Why it's a problem**: a decomposed stage (analyze wave, implement packages) has no stage-level four-piece suite, so the feature's own new snapshot engine reads `UNKNOWN` at both stage U4s and the completion sensor silently degrades to a manual product check (documented as non-blocking, same as 128) — the state-awareness mechanism the feature delivers cannot vouch for its own line's decomposed stages.
- **Proposed fix**: `skills/external/sdd-loop-driver/scripts/loop-state.py`: for multi-package stages, evaluate the package-level evidence (or emit an explicit `verdict_source=multi-package-not-applicable` instead of `UNKNOWN`), and pin it in `references/state-awareness.md` § 派生映射的指针侧。

### F2 — implement 分包派发提示词不携带 `/speckit.implement` Wrap-up 记账步骤，驱动 U4 只能补跑（P2）

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `.specify/specs/133-loop-state-recovery/checkpoints/07-implement.md:45`；`.specify/retention/closeout/20261218T055225Z-r20261218T024000Z-133a-133-loop-state-recovery-implement.md` § Deviations 1；owner `skills/external/sdd-loop-driver/references/stage-prompts.md`（Stage Prompt Skeleton 第②段）
- **Evidence** (verbatim quote):

  ```
  - statement: 驱动派发的 implement 分包提示词未携带 `/speckit.implement` Wrap-up 记账步骤，驱动 U4 需补跑 Run Determination / Exec Quant / Feedback Record / receipt（同 125、127 先例）
  ```

- **Why it's a problem**: every decomposed implement line pays the same toll — the driver must back-run the command's Wrap-up steps after U4, so the wrap-up records are driver-authored rather than stage-authored and the dispatch skeleton gives no cue that sub-package dispatches delegate accounting; this is the third occurrence (125, 127, 133).
- **Proposed fix**: `skills/external/sdd-loop-driver/references/stage-prompts.md` Stage Prompt Skeleton §②: either carry the three Wrap-up commands into sub-package prompts or state explicitly "decomposed stages: the driver back-runs `/speckit.<stage>` Wrap-up at U4" so the obligation is unambiguous.

### F3 — `pre-analyze-check.py` 无 `checklist` 阶段域，checklist 阶段没有确定性门（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/133-loop-state-recovery/checkpoints/05-checklist.md:7`；引擎 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage {requirements,plan,tasks}`）
- **Evidence** (verbatim quote):

  ```
  - 门（驱动复跑）: `validate-checklist.py --json` exit 0 / status=ok（40 items, traceable 40/40, 0/0）；`doc-consistency-check --faces reader` reader=pass 0 findings；`validate-requirements.py` 0/0；`pre-analyze-check --stage checklist` exit 2 usage（无该阶段算子，工具覆盖读数）；`audit-plan-changes` touched=[] classification=none
  ```

- **Why it's a problem**: the checklist stage is part of the fixed chain, yet the deterministic pre-analyze gate has no checklist domain, so each line records a usage exit 2 as "tool coverage" and U4 must accept a usage error as non-failure (same reading on 124/125/129) — one of six stages has no deterministic gate.
- **Proposed fix**: add a `checklist` stage domain to `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` (checklist artifact presence + structure/readings), or declare the missing domain explicitly as not-applicable in `references/stage-prompts.md` and the U4 checklist.

### F4 — `targeted-set-v1` 的模块 stem 腿对含文档/证据的变更集退化（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`（TB-05 owner `contracts/test-budget.md`）；本线读数 `test-evidence/review-selection.txt`
- **Evidence** (verbatim quotes):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

  ```
  - rule (a) changed-path coverage: 459 files — the change set includes docs/evidence paths whose module stems (verification, plan, requirements, tasks, notes, guard-suite, ...) are generic words matching a broad slice of the corpus; the literal stem leg degenerates for evidence/documentation paths (same observation as 123/129)
  ```

- **Why it's a problem**: this line's review stage literal reading selects 459/665 candidate test files (rule (b) 44, rule (c) 6, rule_b-only extra 0) because the change set carries docs/evidence paths whose stems are generic words; the fixed selector therefore cannot be applied literally on any review stage with a docs-carrying delta, and every review must re-adopt a sibling precedent and justify the deviation in its E3 `selection_basis` (123 → 129 → 133).
- **Proposed fix**: restrict the module-stem leg to executable/code suffixes (`.py`, `.sh`, ...) or exclude `.md`/evidence paths from it in the TB-05 owner contract and its carrier tests; keep the full-path substring leg for documentation cross-references.

### F5 — DoD/任务行的「stays `Planned`」措辞与 Pre-Status-Flip Gate 冲突，迫使一次裁定 + 一次修复轮回（P2）

- **Severity**: P2
- **Category**: Template
- **Location**: `.specify/specs/133-loop-state-recovery/tasks.md:26`（DoD-8）与 `:301`（T049）；`test-evidence/implement-repair-r3.md` § 1；状态脊 § 驱动 fast-fail 裁定 — Feature 065 状态翻转（implement 收口）
- **Evidence** (verbatim quotes):

  ```
  - DoD-8: Feature 065 状态仍为 `Planned`（终态推进归 implement/review/seal）；`.specify/features/065-loop-interruption-recovery.md` 与 `.specify/features.md` 065 行同步；无 Feature 133 行/详情；不 push、不自动 kill/merge/删除证据/worktree
  ```

  ```
  实测为假：close-out 提交 `b021a6919` 已按 Pre-Status-Flip Gate 将 `.specify/features.md` 065 行与 `.specify/features/065-loop-interruption-recovery.md` 翻为 `Implemented`
  ```

- **Why it's a problem**: the task-generation phrasing "Feature 065 状态仍为 `Planned`（终态推进归 implement/review/seal）" self-contradicts (the same sentence hands the transition to implement) and collides with `feature-integration.md` § Status State Machine (`/speckit.implement` owns `Planned → Implemented`); resolving it consumed a driver fast-fail adjudication, an in-place T049 annotation, and `implement-repair-r3` (`25313c4ee`; DoD-8 void annotation + `green-with-void`), plus a residual un-annotated header (A1).
- **Proposed fix**: task-authoring guidance (`templates/tasks-template.md` DoD guidance / `create-tasks` skill) should forbid "status stays `Planned`" assertions for implement-owned transitions and instead state "status transitions at close-out per Pre-Status-Flip Gate (item 7 void rules apply to stale premises)".

### F6 — 无人值守派发不向 `run-determination.py` 注入源参数，四轴恒 `not_evaluated`（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/session/20261218T055117Z-run-determination-speckit-implement-r20261218t024000z-133a.md`（summary 行；同型覆盖本线各阶段记录）；引擎 `.specify/scripts/python/run-determination.py`；派发骨架 `skills/external/sdd-loop-driver/references/stage-prompts.md`
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.implement run=r20261218T024000Z-133a token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: every wrap-up record on this line records all four axes `not_evaluated` because the dispatch payload carries no session/token/elapsed/declared-check source args (same as 129 F6 / 132); the improve-flow sensor receives no signal from any stage, so Run Determination degenerates to a placeholder on driver lines.
- **Proposed fix**: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` wrap-up skeleton: pass the stream-json session file / event rows and elapsed ms into `run-determination.py --session-file/--session-rows/--elapsed-ms/--declared-check` (or have the runner write them into the stage evidence for the wrap-up call).

## 4. What Worked — Preserve (Brief)

- 两阶段 analyze 回环（R1 检测 + 10 个 fresh-context 验证器 + repair-r1 → R2 全量重跑 + 确定性归并）令 10 条确认 C/H 在 implement 之前全部闭合（unresolved 0 / partial 0），且 PLAN-EDIT minor 申报 + `audit-plan-changes` 可复算。
- 逐包 independent verifier（pkg1–pkg4 各一 fresh-context）两次抓住真实 P1 缺陷（PKG2-F001 recover TypeError/pending 残留；PKG4-F001 DoD-8 void 缺位）并驱动 repair-r2/r3 带回归测试闭合，验证者与执行者分离有效。
- 守卫先行 + 红先五键块：7 个 `## Red-run record — ` 块（4/3/5/8/10/4/3 失败名与计数一致）+ 三项变异演练（每项转红具名测试、sha256 复原）+ `--self-test` 64/0；`comm -13` 名字级基线对照在每个阶段均可复算。
- 严格校验器与宽松快照读取器独立（legacy 脊在 check-spine 拒绝而在 snapshot 降级）+ 只改 fence 内、散文逐字节保留的原子写 + pending→applied/failed 且 pending/failed 不短路重入：契约测试直接钉住这些不变量。
- 记录式硬门（115）载荷 + 身份行 + close-out 树复跑 + 收口后包含性守卫四件套在 U4 一次判清；END 重写只有一行（`f1b64ad74`）且可审计。
- 本线派发 brief 的写面已含 `code-review.md`（条件于评审方法），129 F2 的写面冲突未再复发。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **禁止 implement 归属的 DoD/任务行写「stays Planned」** — Target: `templates/tasks-template.md`（DoD 指导段）与 `skills/internal/create-tasks/SKILL.md`（任务成文规则）。Change: 明确禁止对 `/speckit.implement` 归属的状态迁移写「状态仍为 `Planned`」；改为「close-out 依 Pre-Status-Flip Gate 迁移（陈旧前提按 item 7 void 标注）」。Source: F5。Expected impact: 不再为字面冲突付一次 fast-fail 裁定 + 一次修复轮（133 PKG4-F001）。

### 5.2 Command Prompt Improvements

- **分包派发提示词携带（或明示委派）Wrap-up 记账** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（Stage Prompt Skeleton 第②段）。Change: 把 `/speckit.<stage>` 的 Run Determination / Exec Quant / Feedback Record 三步带进分包提示词，或在骨架里明说「分解阶段由驱动在 U4 补跑」。Source: F2。Expected impact: 不再出现驱动 U4 事后补记（125/127/133 第三次）。

### 5.3 Automation / Script Improvements

- **多包阶段的 loop-state 快照读数** — Target: `skills/external/sdd-loop-driver/scripts/loop-state.py`（stage snapshot 前置）。Change: 多包阶段按包级证据求值，或显式返回 `verdict_source=multi-package-not-applicable` 而非 `UNKNOWN`。Source: F1。Expected impact: 分解阶段 U4 的完成传感器不再恒为 UNKNOWN。
- **pre-analyze 补 checklist 阶段域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage` choices）。Change: 增加 `checklist` 域（清单产物存在性与结构/读数）或把缺失域显式记为 not-applicable。Source: F3。Expected impact: 六阶段之一不再只有工具覆盖 miss。
- **run-determination 源参数由 stage-runner 注入** — Target: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` 的 wrap-up 调用骨架。Change: 把 stream-json 会话文件、事件行数与 elapsed ms 传入 `run-determination.py`（`--session-file/--session-rows/--elapsed-ms/--declared-check`）。Source: F6。Expected impact: 四轴不再恒 `not_evaluated`，improve-flow 传感器有信号。

### 5.4 Workflow Improvements

- **targeted-set-v1 stem 腿限定可执行后缀** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md:112` 与 TB-05 owner `contracts/test-budget.md`。Change: 模块 stem 匹配仅对可执行/代码后缀启用（`.py` / `.sh` / …），`.md` 与证据路径只走全路径子串腿。Source: F4。Expected impact: 含文档/证据的评审阶段不再退化为数百文件的选择集，评审不必逐线重引先例。

### 5.5 Documentation Improvements

- **补齐 tasks.md 两处翻转前状态措辞注记** — Target: `.specify/specs/133-loop-state-recovery/tasks.md:6` 与 `:70`（follow-up 编辑，review 只读故不改）。Change: 与 T049 行同款 Pre-Status-Flip ruling 注记，或删去「Status `Planned`」/「（状态保持 Planned）」。Source: A1（§2.2）。Expected impact: tasks.md 头部不再与两载体 `Implemented` 冲突。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P2 | 禁止 implement 归属 DoD/任务行写「stays Planned」 | `templates/tasks-template.md` + `skills/internal/create-tasks/SKILL.md` | F5 |
| P2 | 分包派发提示词携带（或明示委派）Wrap-up 记账 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F2 |
| P2 | 多包阶段的 loop-state 快照读数 | `skills/external/sdd-loop-driver/scripts/loop-state.py` | F1 |
| P2 | pre-analyze 补 checklist 阶段域 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | F3 |
| P2 | run-determination 源参数由 stage-runner 注入 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` | F6 |
| P2 | targeted-set-v1 stem 腿限定可执行后缀 | `skills/external/sdd-loop-driver/references/efficiency-model.md` + `contracts/test-budget.md` | F4 |
| P2 | 本规格 tasks.md 两处翻转前状态措辞注记（follow-up 编辑） | `.specify/specs/133-loop-state-recovery/tasks.md:6,70` | A1（§2.2） |
| P2 | 代码段两条 suggestion + 一条 nitpick（docs 页小节标题、未注册 `unit` marker、`unique_handoff_path` 死代码） | `docs/reference/skills/sdd-loop-driver.md:65`、`tests/unit/test_loop_state_spine_recovery.py:31`、`skills/external/sdd-loop-driver/scripts/loop-state.py:4364` | `code-review.md` |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125/129 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

## Post-review remediation note (2026-12-28)

The status-migration paragraph above is the review-time record. Commit `aecc54e07` subsequently executed the `Implemented → Ready for Review` transition on both carriers (`.specify/features.md` 065 row and `.specify/features/065-loop-interruption-recovery.md`). `tasks.md` now names the Related Feature status as `Ready for Review` (plan-stage historical value `Planned`).
