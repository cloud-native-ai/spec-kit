# SDD 评审报告：135-path-time-positioning（Path-Time Positioning — 文件路径的时空定位）

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=ad0130a15034d2949841f56586e26082babadc83`（short `ad0130a15`）；`REVIEW_HEAD=51c8012a01cc2472b0c993755b6e6eb9abe01a2a`（short `51c8012a0`）。本报告与 `test-evidence/review.jsonl` 的全部比对固定于该区间；其后 `646dc1a8ad8beea18af244222a10cf7a6744a28b`（U4 重写 `HARD_GATE_END_SHA` 为 close-out 提交）与 `9aafbeed2594ccd73ac020c5f1a3cf078ab2d1c9`（U4 implement records：closure rerun / guard readings / checkpoint 07 / workspace signature）为 range 外推 driver 记录提交，不改变比对对象。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。各段检测/评审由独立 fresh-context 只读子代理执行、主评审执行体汇总落盘；本评审会话独立于 requirements→clarify→plan→tasks→checklist→analyze→implement 各阶段执行体（制品早于本会话，同作者检测门不触发）。
>
> **本评审结论：blocked（不通过）。** 过程段 pass（P0 0 / P1 3 / P2 6）；制品段 pass（期望集 87/87，无缺失成员；A1–A4 四条 P2）；实现段 **blocked**（I1 P0 / I2 P1 / I3 P2）；代码段 **blocked** gate=deny（`blocking` 1 / `important` 3 / `suggestion` 6 / `nitpick` 2 / `question` 1 / `praise` 3）。ARC `accept`/`agree`（`final_path` pass 6/6，claimed `Implemented`）。`Implemented → Ready for Review` 四条件不成立（当前 `code-review.md` 含 1 条 `blocking`），迁移 **refused**（记 `blocking-unresolved`），两载体保持 `Implemented`；不产出迁移后 ARC。阻断项与解除路径见 §2.1/§2.3/§2.4；修复后需重新评审。详见 §2.1–§2.4 与 §3。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 135 / `135-path-time-positioning` |
| Requirement Name | Path-Time Positioning（文件路径的时空定位） |
| Related Feature | Feature 135 Path-Time Positioning（文件路径的时空定位）（独立 Feature；clarify Q-03 resolved，绑定保留） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 51c8012a01cc2472b0c993755b6e6eb9abe01a2a` 为空（提交未推送；SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `135-path-time-positioning` |
| Commit SHA | `51c8012a01cc2472b0c993755b6e6eb9abe01a2a`（short `51c8012a0`，REVIEW_HEAD）；评审运行时 HEAD 为 `9aafbeed2594ccd73ac020c5f1a3cf078ab2d1c9`（其后仅 U4 driver 记录提交，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/135-path-time-positioning` |
| Review Date | 2026-12-22 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；四段与 ARC 的检测/核验由独立 fresh-context 只读子代理执行；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x86_64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `51c8012a0`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 461 | `.specify/specs/135-path-time-positioning/requirements.md` | 23 FR / 10 SC（final 6 / supporting 4）/ 6 Shared Strings / 17 A / 8 RS / 6 EP / 9 Clarifications；13 行相邻边界表 + 14 行采用分类表；`**Input**` 逐字 114 chars / 306 bytes / SHA-256 `ee0372b2…a22d` |
| plan.md | 534 | `.specify/specs/135-path-time-positioning/plan.md` | 26 行 Constitution Check（25 Pass + 1 Partial XIV → Complexity Tracking + T-002）/ Decision Tensions T-001…T-004 / EAS 74 成员 / Mirror Obligations 10 行 / Fact Impact Sweep F-1…F-11（affected 4 节点）/ EP-001…EP-006 / SC Acceptance Coverage 10 行 |
| research.md | 56 | `.specify/specs/135-path-time-positioning/research.md` | M-01…M-16 实测 + R-01…R-12 裁决 |
| data-model.md | 125 | `.specify/specs/135-path-time-positioning/data-model.md` | E-01…E-12 / I-01…I-17 / V-01…V-28 |
| contracts/ ×4 | 235 | `.specify/specs/135-path-time-positioning/contracts/` | 62 条款 C-01…C-62（positioning-semantics 14 / grammar-and-anchors 19 / engine-interface 15 / declaration-and-wiring 14），`md-bold-closed`，连续无缺 |
| quickstart.md | 213 | `.specify/specs/135-path-time-positioning/quickstart.md` | S-1 基线 + S-2…S-9 可执行场景（逐例前提、route (b) 钉住与 teardown） |
| feature-ref.md | 123 | `.specify/specs/135-path-time-positioning/feature-ref.md` | 21 共享交付根 / 10 镜像映射行 / FR→条款 23 行 / SC→证据 10 行 / overlap 203 条归属裁决 |
| tasks.md | 473 | `.specify/specs/135-path-time-positioning/tasks.md` | 90 任务行 T001–T090 全 `[x]`（0 open / 0 deferred）/ 9 相位 / Tests Mode ON / 62/62 条款 `[green:]` 认领（67 处含 5 处模板修饰）/ Plan-Derived Coverage 80 行 / GATE-1…GATE-6 |
| verification.md | 141 | `.specify/specs/135-path-time-positioning/verification.md` | SC-001…SC-010（final SC-001…SC-006 全 `pass`；supporting SC-007…SC-009 `pass`、SC-010 `partial` + 完整五字段阶梯）/ smoke 三键 / Completion Gate GATE-1…GATE-6 / joint acceptance / HARD_GATE 两行 / Scope readings |
| checklists/ ×2 | 146 | `.specify/specs/135-path-time-positioning/checklists/` | requirements.md（42）+ requirements-quality-2026-12-22.md（104；40 CHK / 12 类高风险面 / 40/40 追溯） |
| checkpoints/ 01–07 | 293 | `.specify/specs/135-path-time-positioning/checkpoints/` | 7 份阶段 checkpoint（direction audit 全 `on-track`） |
| notes/ ×3 | — | `.specify/specs/135-path-time-positioning/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| test-evidence/ | — | `.specify/specs/135-path-time-positioning/test-evidence/` | 阶段证据（guard/red-first/mutation/scope-closure/closure-verdict/analyze/implement.jsonl/u4-*）与本轮评审证据（`review-*`） |
| shared/definitions/path-time-positioning-definitions.md | 209 | `shared/definitions/path-time-positioning-definitions.md` | 概念唯一 owner 页 11 章（+ `.specify/shared/` 镜像逐字节一致） |
| shared/declarations/facts/path-time-positioning.yaml | 56 | `shared/declarations/facts/path-time-positioning.yaml` | 唯一最小声明事实（7 statement 键；`contract.yaml` 121→122 append-only 登记；+ 镜像） |
| scripts/python/path-time-positioning.py | 1385 | `scripts/python/path-time-positioning.py` | 只读确定性引擎（`parse`/`format`/`resolve`/`check`；11 结果类别；退出码 0/1/2；零写盘离线；+ 镜像） |
| 守卫模块 ×6 | 4554 | `tests/contract/test_path_time_positioning_{owner,grammar,engine,declarations,wiring}.py`、`tests/integration/test_path_time_positioning_init.py` | 6 新守卫模块 55 test functions（8+12+19+4+9+3）覆盖 owner/grammar/engine/declarations/wiring/init |
| 重钉既有守卫 ×4 | — | `tests/contract/{test_declaration_facts,test_structure_review_declarations,test_skill_delegation_surfaces_contract,test_stage_class_wiring}.py` | C-59 同趟精确重钉（95 passed；断言未削弱） |
| 接线与镜像面 | — | `shared/definitions/framework-map.md`（+3 行）；3 shared workflows；3 command templates + 12 per-tool 副本；10 skills SKILL.md（+ `.specify/` 镜像） | 16 文件指针-only 接线；无新增 H2 / 无 Wrap-up 改动；agent 模板排除（C-54） |
| 生命周期载体 ×2 | — | `.specify/features.md`（135 行）· `.specify/features/135-path-time-positioning.md` | 评审起点两载体一致 `Implemented`；本轮 verdict blocked、迁移 refused，两载体保持 `Implemented` 未触碰；`Total Features` 128 不变 |
| 评审产物 | — | `.specify/specs/135-path-time-positioning/review.md` · `code-review.md` · `test-evidence/review-*` | 本报告 + 代码段记录 + 评审证据（selection/targeted/smoke/mirrors/ARC/E3） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file) | Deviation from prescribed flow? |
|---|--------------|--------------------------|---------------------------------|
| 1 | Line-setup observer instance | `024d3f71d`（2 个 observer 实例文件） | 否（disclosed driver/framework 产物，位于 SC-010 允许集之外） |
| 2 | requirements 落盘（430 行；validator ok；pre-analyze 0 error / 5 advisory） | `a2889d903` / close-out `23761e9ef`；checkpoint 01（`b598bbfe5`）；`test-evidence/{requirements-validator,pre-analyze,verbatim-check,measurements-2026-12-22}.txt` | 是（设计内）：`create-new-requirements.sh` 未运行（固定身份，同 131/132/134）；E3 `not-run-docs-only`；已披露 |
| 3 | clarify（Mode A，9 条裁决；461 行；`**Input**` 未改；无状态迁移） | `076a2b786` / `26afddc96`；checkpoint 02（`54083aa02`）；`test-evidence/{clarify-gates,clarify-binding-rescan,clarify-taxonomy-scan}.txt` | 是（披露）：无人值守批量 9 条超过交互式 5 问上限（沿用 134 先例）；observer-w1 非阻断；journal 未跟踪未触碰 |
| 4 | plan（`Draft → Planned` 两载体同趟；534 行；4 契约 62 条款；EAS 74） | `366986a26` / `7c821b40d` / `1e70322ec`；checkpoint 03（`fac9960e4`）；`test-evidence/{plan-gates,plan-audit,fact-impact-sweep,overlap-plan.json,eas-snapshot-366986a26.txt}` | 是（披露）：overlap-check decision=overlap（203）已按 §7.4 归属裁决；同作者审计 29 发现 / 28 修复；PLAN CONSTRAINT 于 U4 登记 |
| 5 | tasks attempt 1（90 任务；产物门 PASS） | `f5f5b9a7e`；`test-evidence/{tasks-gates,coverage-accounting,plan-derived-coverage}.txt` | **是（缺陷）**：attempt 1 U4 判 INCOMPLETE — Wrap-up 记账缺失且未返回 `WRAPUP-DEFERRED`；根因为驱动派发提示词漏写 Wrap-up 行（F1） |
| 6 | tasks retry attempt 2（仅补 Wrap-up 记录，不改 artifacts）+ checkpoint 04 | `aaf7998d5`；checkpoint 04（`9c55d1b94`）；`test-evidence/tasks.jsonl` | 是（有界重试 per U5 伪完成规则）；retry 后 U4 PASS |
| 7 | checklist（40 CHK / 104 行；validate-checklist ok 0/0） | `014956b5b` / `1184a8e32`；checkpoint 05（`2db73e55f`）；`test-evidence/checklist-gates.txt` | 是（工具覆盖读数）：`pre-analyze-check.py --stage checklist` exit 2 — 无 checklist 域（F4） |
| 8 | analyze R1（C0/H7/M15/L7；7 verifier：6 confirm / 1 downgrade）+ repair-r1（6/6 confirmed HIGH 关闭；5 份 PLAN-EDIT 全 minor，`undeclared=false`；SC-010 增 glossary 类） | `ffc1b5f42` / `0a553e14b` / `af365be68`；`test-evidence/{analyze/a*-findings.md,repair-r1.md,repair-r1-plan-edits.txt,repair-r1-gates.txt}` | 是（设计内回环）：repair-r1 触碰 5 条 plan-owned 路径，全部 `PLAN-EDIT minor`；E4 rebaseline `ffc1b5f42` 已记录 |
| 9 | analyze R2 全量复跑（10 new：C0/H1/M6/L3；`a2-R2-F001` downgraded→MEDIUM；R2 new confirmed C/H=0；31 M/L deferred；门 PASS）+ 归并 + checkpoint 06 | `38aed4256` / `ad0130a15`；`test-evidence/analyze/merged-report.md`（363 行）；`test-evidence/analyze.jsonl`（8 verifier-dispatch + 1 E3） | 否（deferred M/L 已具名记录） |
| 10 | implement PKG-1：6 新守卫模块（55 red tests）、E2 全量基线 286 failed / 11755 passed（`baseline-failed.txt`，sha256 `7811f724…`）、`pkg1-fix1` 修正 43-hex 基线笔误 | `606662886` / `f97bb1c80` / `2869b2135`；`test-evidence/{e2-baseline-run,red-first-2026-12-22,baseline-failed-implement}.txt` | 是（有界 fix）：3 文件 malformed 43-hex，经 `pkg1-fix1` 修正 |
| 11 | implement PKG-2 US1/US2（owner 文档根基、事实登记、章节）+ `pkg2-fix1`（修两个守卫误报断言；requirements `loop-state.py` residue 披露不就地修） | `d8da57c9f` / `28286c497` / `4ab21941b` / `3a690eace`；`test-evidence/{pkg2-fix1.md,pkg2-fix1.txt,us1-*,us2-*}` | 是（有界 fix）；上游 residue 按 fast-fail 披露 |
| 12 | implement PKG-3 引擎/文法 + `pkg3-fix1`（4 个 fixture 缺陷；两证据文件误落 repo-root `test-evidence/`） | `ffdd34a94` / `3e9723045` / `d167718f9`；`test-evidence/{pkg3-engine-and-mirrors.txt}`；repo-root `test-evidence/pkg3-fix1.{md,txt}` | 是（有界 fix）：2 条 feature-authored 路径位于 SC-010 允许集外（disclosed partial；F3） |
| 13 | implement PKG-4 US3 硬化/证据 | `2b378bb13` / `3093fd107` / `4e49781de`；`test-evidence/{us3-guards,us3-no-state,script-interface-check}.txt` | 否 |
| 14 | implement PKG-5 US4/US5 owner 章节/证据 | `7a3281b1e` / `d68a92e14` / `91c37634a`；`test-evidence/{us4-guards,us5-*}.txt` | 否 |
| 15 | implement PKG-6 framework-map + shared workflow + command templates/copies | `827cda51c` / `1133ee930` / `5fcbd63f6`；`test-evidence/{us6-framework-map,us6-shared-workflow-wiring,us6-command-copies}.txt` | 否 |
| 16 | implement PKG-7 10 skill 指针 + agent 面读数 | `aa8a9f1a7` / `35968433f`；`test-evidence/{us6-skill-wiring,us6-agent-face-reading}.txt` | 否 |
| 17 | implement PKG-8 carrier/mirror/owner 证据、4 重钉、2 变异演练 | `85c617be3` / `a66c086b3` / `5cf67cb92`；`test-evidence/{us6-guards-all,us6-pinned-repins,mutation-drill-owner,mutation-drill-fact,us6-mirrors-distribution}.txt` | 否 |
| 18 | implement PKG-9 quickstart/pins/zero-second-mechanism/smoke + `pkg9-fix1`（S-8 overlap rc 与 raw clause_extract rc 行修正） | `8613ebb3c` / `87c7df3c1` / `814a63fe8` / `f63d722db`；`notes/quickstart-run.md`；`test-evidence/{quickstart-run-raw.txt,smoke-2026-12-22.txt,pkg9-fix1.md}` | 是（有界 fix）：手抄读数漂移，经 `pkg9-fix1` 修正（F8） |
| 19 | implement PKG-10 T087–T090：docs-sync 评估、glossary 词条、scope closure、GATE-1…6、verification SC 收口 + close-out B（`Planned → Implemented`、`B^==C`、payload/identity） | `d0ce062ad`（C）/ `ad3febdf5`（B）；`test-evidence/{docs-sync-eval,glossary-proposal,scope-closure,gate1-run,closure-verdict.json,stage-evidence-index.md,us7-lifecycle.txt}` | 是（披露）：SC-010 supporting `partial`（literal allowed-delta-outside 5 = 2 feature-authored + 3 driver/framework），five-field ladder；主仓脏文件 working-sha 外部漂移披露 |
| 20 | implement-integrate + U4：`closure-verdict-rerun.json` accept（claimed Implemented）；HARD_GATE 两行；U4 重写 END=B（`646dc1a8a`）并复跑 `u4-rerun.json` accept；`u4-guard-reading.txt` 14 passed / 2 failed（均在 286 冻结基线；new=0；但 rootdir 为主仓且 115 守卫不读 135 行 — F2/F5）；checkpoint 07 | `51c8012a0` / `646dc1a8a` / `9aafbeed2`；`test-evidence/{closure-verdict-rerun.json,u4-rerun.json,u4-guard-reading.txt,u4-guard-failed-names.txt,workspace-implement.json}` | 是（披露）：U4 guard 从主仓 root 执行；115 守卫硬编码 115 spec（F2/F5） |
| 21 | review（本次）：代码段 base/triage=run（127 changed / 12 code paths）/start/16 notes/receipt（127 changed / 117 judged / 10 skipped `generated` / 0 gap；blocking 1）/report（gate=deny，退出 1）/capture（skipped hat=framework）；定向 85 模块（targeted-set-v1，stage_base=51c8012a，2019 passed / 64 failed 全 ∈ 286 基线，`comm -13` 空）；smoke 19 passed rc 0；镜像 `--check` rc 0 + 18 cmp rc 0；ARC 迁移前 accept/agree（6/6）；四段结论：过程 pass / 制品 pass / 实现 **blocked**（I1 P0 + I2 P1 + I3 P2）/ 代码 **blocked**（gate deny，`blocking` 1）→ 四条件 (c) 不成立 → 迁移 **refused**（`blocking-unresolved`），两载体保持 `Implemented`，迁移后 ARC 不适用 | 本文件；`code-review.md`；`test-evidence/review-{selection,targeted,targeted-failed-names,new-failures,smoke-run,mirrors,code-base-triage,code-start,receipt-output,report-output,report-json,capture-output,code-notes,jsonl}.txt`；`review-arc.json` | 否；写面按 brief：`review.md` + `code-review.md` + `test-evidence/` 新增证据 + Wrap-up 记账；因 blocked 未执行两载体迁移（两载体未触碰）；无 push；无既有文件越界 |

**过程段结论：pass（不阻断）。** 阶段链 requirements → clarify → plan → tasks（含 attempt 1 INCOMPLETE → bounded retry）→ checklist → analyze（R1 检测 + 7 verifier + repair-r1 + R2 全量复跑 + 归并）→ implement（10 包串行 + 4 次有界 fix + 12 次 fresh-context verifier + integrate + U4）→ review 完整；checkpoint 01–07 齐备且 direction audit 全 `on-track`；各阶段确定性门均通过或如实记为工具覆盖。**Commission Fidelity**：`requirements.md:18` payload 逐字复算 **114 chars / UTF-8 306 bytes / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`**，在 `a2889d903`、`076a2b786`、`ffc1b5f42`、`51c8012a0`、`9aafbeed2` 逐字一致；`verbatim-check.txt` / `verbatim-check-tasks.txt` PASS（但 prose 台账形态见 F7）。**裁定先例核查**：① 115 记录式硬门——payload `closure-verdict.json` accept（claimed Planned）、identity `CLOSURE_READING_COMMIT=d0ce062ad` == `B^`、`closure-verdict-rerun.json` / `u4-rerun.json` accept（claimed Implemented）、`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` 两行齐备且 B^==C——逐项齐备；但 `test_closure_hard_gate.py` 硬编码 115 spec 致 135 行无守卫读取（F2，框架 P1 披露，不阻断本特性验收）；② tasks retry 仅补 Wrap-up 记录、未改产物（F1 根因：驱动骨架缺默认 Wrap-up 行）；③ repair-r1 plan-owned 编辑全 `PLAN-EDIT minor` 且审计 declared；④ SC-010 supporting partial 带五字段 ladder 与 132/133/134 先例一致；⑤ 无 push、既有脏文件 `.specify/trigger/index.json` 未提交未还原；⑥ pkg2 披露的 requirements `loop-state.py` residue 未就地修改（F6）。**同作者检测门未触发**（制品早于本评审会话，四段检测/评审由独立 fresh-context 只读子代理执行）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 1 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 4 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 11 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 1 |
| Command Prompt | 1 |
| Automation / Scripts | 7 |
| Workflow | 3 |
| Documentation | 4 |

计数口径：§3 过程段 F1–F9（P1×3、P2×6）+ §2.2 制品段 A1–A4（P2×4）+ §2.3 实现段 I1–I3（P0×1、P1×1、P2×1）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 1 / important 3 / suggestion 6 / nitpick 2 / question 1 / praise 3），不进入本表。分类口径：Template=F7；Command Prompt=F1；Automation / Scripts=F2、F4、F8、F9、I1、I2、I3；Workflow=F3、F5、A1；Documentation=F6、A2、A3、A4。

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad0130a15034d2949841f56586e26082babadc83` | `git-delta-review.sh base --spec .specify/specs/135-path-time-positioning --since ad0130a15034d2949841f56586e26082babadc83 --head 51c8012a01cc2472b0c993755b6e6eb9abe01a2a --json`（`base_source=explicit`） |
| Head commit | `51c8012a01cc2472b0c993755b6e6eb9abe01a2a` | 派发表述的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `127` / `117` / `10` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `blocked` | 回执：`blocking_entries=1` → `verdict=blocked`；10 个机器生成的冻结名单/原始捕获以法定理由 `generated` 跳过（不计覆盖信用）；其余 117 个实质文档、证据与代码文件逐文件判读 |
| Gate verdict | `blocking-unresolved` | `report --summary --file .specify/specs/135-path-time-positioning/code-review.md`：blocking 1 / important 3 / suggestion 6 / nitpick 2 / question 1 / praise 3；`gate=deny`，退出 1 |
| Reason, when one applies | 1 条 `blocking`：`scripts/python/path-time-positioning.py:918`（连同 `:747-805`、`:1033-1035`）——`--repo` 接受工作树子目录并借 Git 祖先发现，`ls-tree` 相对子目录前缀解析路径，违反仓库根相对路径语义与「不是工作树根 → `not-a-git-repo`」（C-15/C-18/C-33/C-46；requirements Edge Cases:220）。3 条 `important` 逐条回应见下。`triage=run`（basis：127 changed files，12 code paths）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`triage` 输出；`capture` 输出；`test-evidence/review-{receipt-output,report-output,report-json,capture-output}.txt` |
| Uncommitted scope | 回执时点 14 个未提交路径（评审自身产物：`review.md`、`code-review.md`、`test-evidence/review-{arc.json,code-base-triage.txt,code-start.txt,mirrors.txt,new-failures.txt,selection-list.txt,selection.txt,smoke-run.txt,targeted.txt,targeted-failed-names.txt,jsonl}`、`test-evidence/review-code-notes.txt`；其后写出的 `review-{receipt-output,report-output,report-json,capture-output,wrapup}.txt` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=14`；同句在 `code-review.md` |
| Record | `.specify/specs/135-path-time-positioning/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` — 首轮记录，无轮转 | `review-code-start.txt` |

代码段发现正文在 `code-review.md`：1 条 `blocking`（子目录 `--repo` 导致根相对路径解析错误/接受祖先发现；已独立复现：`--repo scripts` 下 `HEAD:python/path-time-positioning.py` 返回 `resolved` 并给出 `scripts/python/...` 的 blob，而 `HEAD:scripts/python/path-time-positioning.py` 返回 `path-absent`；`workspace_observation:"absent"` 亦自相矛盾）；3 条 `important`（超长 `#line` 触发 Python 3.11 int 位数限制 → `internal error` exit 2 并使 `check` 批次中断；annotated tag body 的 `object <target>` 未经完整小写 hex 校验即作 `git cat-file` argv 复用、缺 `--end-of-options`/`stdin=DEVNULL`；孤代理字符/控制字符路径与含 NUL/换行锚点值导致 `internal error` 或产生不可往返的 format 输出）；6 条 `suggestion`（`os.stat` EACCES 归类、`_git_env` 残留 `GIT_TRACE*`/config/发现旗标、无 blob 大小上限/超时与匹配早停、owner 守卫断言同义反复、缺少上述缺陷回归夹具、repo-root 两份多余证据文件）；2 条 `nitpick`（未用常量与空行、fact 不可读诊断可能泄漏绝对路径）；1 条 `question`（裸 `@` 作为 ref 别名是否应拒）；3 条 `praise`（精确 `ls-tree -z` 树匹配、只读/变异/接线守卫强度、镜像与副本校验）。

`important` 逐条回应（本条记录为回应，非修改代码）：① `scripts/python/path-time-positioning.py:972` 超长行号——**同意**，已复现（5000 位 `#line` → `internal error` exit 2；含有效条目与非法的 `check` 批次整体退出 2）；判为真实缺陷，需在 review-repair 修复为逐条 `anchor-unresolvable`（exit 1）。② `scripts/python/path-time-positioning.py:831` tag 链目标未校验——**同意**，tag body 属仓库可控不可信内容，`object <target>` 应校验为完整小写 hex OID 并加 `--end-of-options` / 关闭 stdin，非法即按不可剥离/不可解析处理。③ `scripts/python/path-time-positioning.py:922`（`:1079`、`:420-441`、`:529-543`）代理码点/控制字符——**同意**，已复现 surrogate 路径 `internal error` exit 2 与含 NUL heading 被 `format` 接受；需在路径/锚点校验拒绝代理码点与控制字符或逐条捕获 `UnicodeError`。`question`（裸 `@`）交由 owner 澄清；`suggestion`/`nitpick`/`praise` 不阻断、无需回应。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 87 成员 = plan EAS 74 具名成员（11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target；快照 `test-evidence/eas-snapshot-366986a26.txt`，`list_sha256 758415ad484580784f364f83856a526a263cdfdff403cccbafcb9fc0c50837b9` 复算一致）+ `requirements.md` + 2 份 checklist + 7 份 checkpoint（`01-requirements`…`07-implement`）+ 3 份 notes（`pre-change-measurements` / `quickstart-run` / `red-first-evidence`） | `plan.md` § Expected Artifact Set（standard，74 成员）+ § Project Structure + 阶段规则（owner: `shared/workflow/acceptance-hardening.md` § Review Composition） |
| Coverage line | `87 / 87` — missing: none | 逐成员存在性（本评审实读复算；EAS 74/74 + 13 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读成立；4 条 P2 文本级发现（非阻断） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/135-path-time-positioning/tasks.md` | 30 | none | `**DoD Status**: pending` 在 90/90 任务行全 `[x]`、DoD-1…DoD-10 均有证据（`verification.md` SC-001…SC-010 / GATE-1…GATE-6 / 两载体 `Implemented`）后未更新；应改为 `green`（或带行内 void 注记的 `green-with-void`）并按 `templates/tasks-template.md` § Definition of Done 复核 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 86（亦见 96、281、299） | none | 既有 owner 指针写错路径 `scripts/python/loop-state.py`（不存在；真身为 `skills/external/sdd-loop-driver/scripts/loop-state.py`），误导 § 现状锚点 / § 既有约束 / 边界表 / 采用表；属上游 residue（`checkpoints/07-implement.md:11` 已披露），应修正 4 处 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 399（亦见 412） | none | 证据指针 `test-evidence/eas-snapshot-<sha>.txt` 的 `<sha>` 未绑定，而实际已提交快照为 `test-evidence/eas-snapshot-366986a26.txt`（同形残留见 `plan.md:90,516,534`、`feature-ref.md:102`、`.specify/features/135-path-time-positioning.md:80`）；应绑定字面 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 254（亦见 220） | none | FR-012 括号「工作目录或仓库根」与 Edge Cases:220「不是工作树根 → `not-a-git-repo`」存在措辞张力（独立 P0 验证子代理回报）；应统一要求工作树根，或明确子目录被接受时路径仍必须按仓库根相对解析 |

**五维读数**：**完备性** 87/87（EAS 74 成员、`requirements.md`、2 份 checklist、7 份 checkpoint、3 份 notes 全部在位非空；模板章节齐备：`requirements.md` RS/EP 段、`plan.md` Exec Premises/Inherited Blockers/Complexity Tracking/Phase 0/1/SC Coverage、`tasks.md` DoD/GATE/Plan-Derived Coverage 80 行、`verification.md` baseline/smoke/red-run/SC/Gate、4 契约 62 条款、data-model 12E/17I/28V、research M-01…M-16 + R-01…R-12、quickstart S-1…S-9）。**内部一致性**——23 FR / 10 SC（final 6 / supporting 4，`**Path**` 行 390–399）/ 6 Shared Strings / 17 Assumptions / 13 行相邻边界表 / 14 行采用表 / 62 条款（14+19+15+14 连续无缺）/ 90 任务一致；OSOT 单 owner（`shared/definitions/path-time-positioning-definitions.md` 11 章）+ 单 fact（`shared/declarations/facts/path-time-positioning.yaml` 7 statement 键）+ 单 engine（`scripts/python/path-time-positioning.py`）；`[[STR-` 指针引用不复述闭集；两载体一致（`.specify/features.md:144` 与详情 `:6` 均 `Implemented`、`Total Features` 128）；例外为上述 4 条 P2。**可追溯性**——FR-001…FR-023 全部到达 ≥1 任务行（命中 3–24 次）；每个任务行带证据/路径锚（89/90 直接引 SC，T001 引 `notes/pre-change-measurements.md`）；SC-001…SC-010 均有状态行且 `_note` 证据路径全部解析存在非空；`[green:` 67 处 = 62 条唯一条款认领 C-01…C-62 各恰一次（无重复、无遗漏）+ 3 处裸 `[green:]` + 2 处模板占位 `[green: contracts/<file>#<C-NN>]`；Plan-Derived Coverage 80 行覆盖 74/74 EAS + 6 affected hits。**依赖与前提**——plan EP-001…EP-006（5 verified / EP-005 unverified 如实记录，无 falsified）与 requirements RS-001…RS-008（Premises 列指向 EP id）在位；Inherited Blockers 15 抽取行 + 零行读数齐备；借用的规则按 owner/fact/engine 指针抵达不复制闭集。**验收诚实**——SC-001…SC-006 `pass`、SC-007…SC-009 `pass`、SC-010 supporting `partial` 且五字段 ladder 完整（`SC-010_blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`）；smoke 三键恰一组（exit 0，证据存在 1327 bytes，19 passed）；红跑五键块合法（exit 1、failing_count 55 = 55 条排序去重失败名、证据存在非空 68716 bytes）；GATE-1…GATE-6 读数齐备（GATE-1 693 passed / 2 failed 均 ∈ 57-entry baseline，`comm -13` 空；GATE-2 rc 0；GATE-3 0 open / 90 `[x]`；GATE-4 final pass + smoke；GATE-5 红块合法；GATE-6 gitignore 两 checkpoint）；`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` 两行与 `stage-evidence-index.md`（`CLOSURE_READING_COMMIT=d0ce062ad`）、`closure-verdict.json` / `closure-verdict-rerun.json` / `u4-rerun.json`（accept，6/6）一致。

**专项评估**：① SC-010 supporting `partial`（字面 allowed-delta-outside = 5：2 条 feature-authored `test-evidence/pkg3-fix1.*` + 3 条 driver/framework 产物 observer instance ×2 与 spec-root `baseline-failed.txt`）——按 acceptance-hardening § Feature Status 条件 3 只要求 `final` 路径判据 `pass`；SC-010 为 supporting 且五字段 ladder 合法完整，closure checker `final_path 6/6 pass / accept`，与 132/133/134 先例一致 → 判 **非阻断**（2 条 feature-authored stray 记录为 §2.3 scope 披露）；② `scripts/python/loop-state.py` residue（requirements 4 处）——上游披露 residue，无范围/语义影响，判 P2（A2）；③ repair-r1 的 5 份 plan-owned 编辑（`plan.md`、`data-model.md`、`contracts/grammar-and-anchors.contract.md`、`contracts/engine-interface.contract.md`、`research.md`）——均 `PLAN-EDIT` 声明 `分类=minor`，`audit-plan-changes` `classification=declared`/`undeclared=false`，无 FR/SC/条款/EAS 变更；④ analyze 31 条开放 M/L 均 `deferred`，无阻断项（`a3-F010` 的 mutation-drill 记录与 `a2-F004` 的两项演练在 implement 已实际落地）；⑤ `checklists/requirements-quality-2026-12-22.md` 40 CHK001–CHK040 / 12 节 / 40/40 可追溯（validate-checklist status ok）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad0130a15034d2949841f56586e26082babadc83` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `51c8012a01cc2472b0c993755b6e6eb9abe01a2a` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_engine.py` | `verification.md:106`（逐字） |
| Smoke exit code | `0`（本评审复跑 19 passed rc 0） | `verification.md:107`；`test-evidence/review-smoke-run.txt` |
| Smoke evidence path | `.specify/specs/135-path-time-positioning/test-evidence/smoke-2026-12-22.txt`（存在非空，1327 bytes，19 passed / exit 0） | `verification.md:108`；本评审独立核对 |
| Scope and regression verdict | **范围 pass / 回归 pass；正确性带阻断发现**：区间 127 文件 = 3 新产品源（owner/fact/engine）+ 18 接线源（contract.yaml/framework-map/3 workflows/3 templates/10 skills）+ 30 镜像/副本（18 `.specify/` 镜像 + 12 per-tool 副本）+ 10 测试（6 新守卫 + 4 重钉）+ 2 生命周期载体 + 57 规格子树文件（`tasks.md`/`verification.md`/`baseline-failed.txt`/`coverage-baseline.txt`/3 notes/50 evidence）+ 4 stage wrap-up 记录 + 1 glossary 行 + 2 条披露的 repo-root 特征归属 stray 文件（SC-010 supporting partial，非阻断）；零第二机制/依赖/新命令/新技能（`pyproject.toml` 未改；commands 33 / skills 704 不变；`sync-mirrors --check` rc 0、`regen-command-copies --check` rc 0、18 cmp rc 0）；回归：GATE-1 24 模块 693 passed / 2 failed 均 ∈ 冻结基线且 `comm -13` 空；新守卫 55/55；smoke 19/19；U4 守卫 14 passed / 2 failed（new=0）；本评审 targeted-set-v1 85 模块 2019 passed / 64 failed 全 ∈ 286 基线（`comm -13` 空）。正确性：62 条款逐条核对中 C-15/C-18/C-22/C-27/C-33/C-36/C-46/C-47 受下方 I1–I3 影响，其余条款、owner 11 章、fact、接线、重钉与生命周期（`B^==C`、`CLOSURE_READING_*`、HARD_GATE 两行、90/90 `[x]`）符合 | `test-evidence/{review-selection.txt,review-targeted.txt,review-targeted-failed-names.txt,review-new-failures.txt,review-smoke-run.txt,review-mirrors.txt,us6-guards-all.txt,us6-pinned-repins.txt,gate1-run.txt,u4-guard-reading.txt}`；`git diff --name-only ad0130a1..51c8012a` |
| Segment verdict | `blocked` | 正确性判读存在下方 I1–I3（其中 I1 P0 经独立验证 confirm）；范围与回归判读成立 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `scripts/python/path-time-positioning.py` | 747（`_open_repo`；联动 917-941 `_lookup_path` / 1033-1055 `_observe_workspace`） | none | I1：`--repo` 指向工作树子目录时经 Git 祖先发现被接受，`ls-tree` 相对子目录前缀解析路径、`ls-files` 从真实工作树根执行，违反 `requirements.md:220`「不是工作树根 → `not-a-git-repo`」与 C-15/C-18/C-33/C-46；已复现（`--repo scripts` 下 `HEAD:python/path-time-positioning.py` → resolved 错配 blob，`HEAD:scripts/python/path-time-positioning.py` → path-absent）。修复：拒绝非根 `--repo`（校验 `--show-prefix` 为空/根路径等于工作树根）或以解析出的 top-level 作 `-C` 且始终按根相对路径报告；补子目录 `--repo` 回归夹具 |
| P1 | `scripts/python/path-time-positioning.py` | 972（`LINE_NUMBER_RE` 于 76） | none | I2：`int(value)` 对超长 `#line` 在 Python 3.11 抛 `ValueError`（4300 位限制；项目声明 `>=3.8`），逃逸逐条处理成 `internal error` exit 2 并中断含有效项的 `check` 批次；违反 C-22（行号越界 → `anchor-unresolvable` exit 1）与 C-47 fail-closed；已复现。修复：转换前限定位数/与行数比较（或捕获 `ValueError`）并逐条判 `anchor-unresolvable` |
| P2 | `scripts/python/path-time-positioning.py` | 922（亦见 1079、420-441、529-543） | none | I3：路径/锚点校验未拒绝孤代理码点与控制/NUL/换行字符：`path.encode('utf-8')`/`text.encode('utf-8')` 抛 `UnicodeEncodeError` → `internal error` exit 2；`format` 接受含 NUL 的 heading 值并输出不可往返定位符（破坏单行文本输出）；已复现。修复：在路径/锚点校验拒绝代理码点与控制字符（或映射到文档类别）、逐条捕获 `UnicodeError`；补夹具 |

**三判读**：**正确性**——62 条款逐条核对；除 I1–I3 触及的 C-15/C-18/C-22/C-27/C-33/C-36/C-46/C-47 外，其余条款在 delta 中可指认并由守卫/证据支撑（动作封闭、11 结果类别、退出码 0/1/2 及 `2>1>0`、空 `check` exit 2 空 stdout、批量索引/重复项、双跑确定性、只读零写离线与 `sys.dont_write_bytecode`、事实启动校验 exit 2、`-h/--help/--version` 零副作用与未声明选项拒绝、`%25`/`%23` 闭集与 `%2F` 拒绝、三类锚点、内容标识独立组件、工作区观察四值、嵌套 worktree/bare/shallow、重命名不跟随、大小写/Unicode 精确、owner 11 章、fact 7 statement 键、16 源接线 + 12 副本 + 10 技能指针、镜像逐字节、4 重钉精确不削弱）。**范围**——127 文件分类如上；无第二存储/注册表/运行时/依赖/命令/技能；2 条 repo-root stray 文件已按 SC-010 supporting `partial` 披露（非阻断）。**回归**——本评审 targeted-set-v1 85 模块（`--workers 4`）：2019 passed / 64 failed / 1 skipped，64 失败名 64/64 ∈ 286 冻结基线（`LC_ALL=C comm -13` 空，`review-new-failures.txt` 空），6 个新守卫模块 55 tests 全绿（无新失败名）；smoke 复跑 19 passed rc 0；镜像 `--check` rc 0 + 18 对 `cmp` rc 0；`regen-command-copies --check` rc 0；未跑全量（closure 槽位归驱动）。

**`final_path` record（逐字引用，不重算）**：`test-evidence/closure-verdict.json`（claimed_status `Planned`）、`closure-verdict-rerun.json` 与 `u4-rerun.json`（claimed_status `Implemented`）三份均为 `final_path = {pass: 6, blocked: 0, deferred: 0, partial: 0, fail: 0, unknown: 0, total: 6}`，`verdict=accept`，`reasons=[]`，`waived=[]`。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（评审起点；因迁移 refused 未改变；两载体一致） | `closure-acceptance-check.py` 读数（`review-arc.json`）；`.specify/features.md` 135 行 / `.specify/features/135-path-time-positioning.md` |
| `final_path` record, copied verbatim (7/7) | pass **6** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **6** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/135-path-time-positioning --repo . --json-out .specify/specs/135-path-time-positioning/test-evidence/review-arc.json`（退出 0） |
| Comparison verdict | `agree`（`accept` vs `Implemented`） | 检查器 `verdict=accept` 与 claim 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none（ARC 自身不拒绝） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 90 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`；`claimed_status=Implemented`。`final` 路径 6 条 = SC-001…SC-006（全 `pass`）；SC-007/SC-008/SC-009 为 supporting `pass`、SC-010 为 supporting `partial`（带完整五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无 open/deferred 任务行（90 `[x]` / 0 open / 0 deferred；无 `[~]`）**成立**；(b) 评审两记录与阶段证据已产出（本文件 + `code-review.md` + `test-evidence/review-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目——**不成立（blocking 1，`gate=deny`）**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（6/6 `pass`，无需 waive）**成立**。条件 (c) 失败（且实现段 blocked）→ 按无人值守 disposition 与派发 brief，**迁移 refused**，记 `blocking-unresolved`；两载体保持 `Implemented`（不翻转、不降级、不写 `## Latest Review`，feature 详情/索引未触碰）；迁移后 ARC 不适用（`review-arc-postmigration.json` 不产出）。

**阻断项与解除路径**：(1) 代码段 `blocking` 1 条 / 实现段 P0 I1——子目录 `--repo` 根相对路径解析缺陷（`scripts/python/path-time-positioning.py:747-805/917-941`）：修复为拒绝非工作树根 `--repo`（`not-a-git-repo` exit 2）或用 top-level 根执行全部只读 Git 查询且输出保持根相对路径，并补守卫测试；(2) 代码段 `important` 3 条 / 实现段 I2（P1）、I3（P2）——超长 `#line` 逐条 `anchor-unresolvable`、tag body 目标 OID 校验与参数终止、代理码点/控制字符校验与逐条 `UnicodeError` 处理；(3) review-repair 同趟建议处理代码段 6 条 suggestion/2 条 nitpick 与制品段 A1–A4（`tasks.md:30` DoD Status `pending`、requirements `loop-state.py` 路径、`<sha>` 占位绑定、FR-012 与 Edge Cases:220 仓库根措辞统一）并刷新受影响证据；(4) 重跑定向/守卫与 GATE 证据后重新评审（`Implemented → Ready for Review` 重新判定）。过程段 P1 F1–F3 为框架侧改进项，不阻断本特性本身，但需按 §5 处置。

## 3. Findings（Process segment — problems & improvement targets）

> 过程段 P0 = 0（无 P0 验证义务）；下列发现仅评判产出具特性的 SDD 过程/工具质量，不评判特性业务内容、制品内容正确性（制品段 §2.2）或代码（代码段 §2.1 / `code-review.md`）。

### F1 — 默认阶段提示词骨架漏写 Wrap-up 记账，tasks attempt 1 被判 INCOMPLETE（P1）

- **Severity**: P1
- **Category**: Command Prompt
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md:35-47,63-70`；`.specify/specs/135-path-time-positioning/checkpoints/04-tasks.md:8`
- **Evidence** (verbatim quotes):

  ```
  ### 第②段：执行要求（默认纪律，每次派发原样携带）
  ```
  ```
  - **Wrap-up 记账必需**：Run Determination / Exec Quant / Feedback Record 三步是**获准的唯一写面**（只写 session / feedback 记账），MUST 照常执行；unit-id 用本阶段命令身份（`/speckit.<stage>`），执行体按技能身份记账（`skill:<name>`）时 U4 同样接受。
  ```
  ```
  - anomaly: 首次 attempt 1 U4 判 INCOMPLETE（Wrap-up 记账缺失且未返回 WRAPUP-DEFERRED；根因为驱动派发提示词漏写 Wrap-up 行——驱动构造缺陷）；按 U5 伪完成重试 attempt 2，仅补 Run Determination / Exec Quant / Feedback / receipt 并提交 records commit `aaf7998d5`；任务产物与 plan-owned 制品未改；retry 后 U4 PASS
  ```

- **Why it's a problem**: 第②段默认骨架只列执行纪律，不含 Wrap-up 记账要求；Wrap-up 仅出现在「只读阶段变体」段落（:65-70）与 U4 核验（:94）。驱动为 tasks attempt 1 派发时因此漏写 Wrap-up 行，阶段完成全部产物与门后 U4 才发现 INCOMPLETE，被迫追加一次 bounded retry 提交（`aaf7998d5`，仅补记录）。
- **Proposed fix**: 在 `skills/external/sdd-loop-driver/references/stage-prompts.md` 第②段默认骨架加入必带 Wrap-up 记账段（含 `WRAPUP-DEFERRED` 兜底），并在驱动 prompt 构造处加一条派发前断言/测试：每个派发载荷必须含该段。

### F2 — 115(6) 收口后守卫硬编码 Feature 115 的 spec，135 的 HARD_GATE 行无守卫读取（P1）

- **Severity**: P1
- **Category**: Automation
- **Location**: `tests/contract/test_closure_hard_gate.py:23,605-652,877-940`；`skills/external/sdd-loop-driver/references/stage-prompts.md:99`；`.specify/specs/135-path-time-positioning/verification.md:139-140`；`.specify/specs/135-path-time-positioning/test-evidence/u4-guard-reading.txt`
- **Evidence** (verbatim quotes):

  ```
  SPEC = ROOT / ".specify" / "specs" / "115-closure-hard-gate"
  ```
  ```
  再运行 `tests/contract/test_closure_hard_gate.py`，由守卫读取 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 判定 `base..end`，并把读数（判定条目数、派生集合规模、逐类结构不变量）落入 `EVIDENCE_DIR`；END 行缺失、不可重写或守卫非绿即判未完成；判定范围恰为 `base..end`，`end` 之后的任何提交不受本门约束。
  ```
  ```
  rootdir: /storage/project/cloud-native-ai/spec-kit
  ```
  （`u4-guard-reading.txt:5`；14 passed / 2 failed，2 失败名 `test_u4_additive_readings_present` / `test_in_set_structural_invariants` 在 `baseline-failed.txt:29-30` 内）

- **Why it's a problem**: 守卫的 `SPEC` 常量固定为 115 的 spec，模块读取的是 115 的 `verification.md`/`notes`（`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` 来自 115 而非 135）；全仓无其他测试/脚本读取 135 的 HARD_GATE 行。因此 115(6) 要求的「收口后在 base..end 上复跑闭包硬门守卫」对 115 之后的每个特性都是空转（135 的两行 `a7fce6aa…`/`ad3febdf5…` 未被守卫判定），且「守卫非绿即判未完成」规则与接受 2 条基线红失败并存形成措辞矛盾。135 的记录式硬门本身由 payload accept、`B^==C`、`closure-verdict-rerun.json`/`u4-rerun.json` 与 ARC 独立支撑，故按 P1 记录对象为框架守卫缺陷而非特性阻断。
- **Proposed fix**: 将 `test_closure_hard_gate.py` 的被判定 spec 目录参数化（环境变量/CLI；默认 115；驱动传入当前 `<spec-dir>`），读数头记录被判定 `base..end`；同步修订 `stage-prompts.md:99` 的 115(6) 守卫调用契约，并把「守卫非绿即判未完成」与基线失败容忍政策对齐（处理或豁免两条既有基线红项）。

### F3 — repo-root `test-evidence/` 名称冲突导致 2 条 feature-authored 路径越出 SC-010 允许集（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `test-evidence/pkg3-fix1.md:1`、`test-evidence/pkg3-fix1.txt:1`（仓库根，commit `d167718f9`）；`.specify/specs/135-path-time-positioning/test-evidence/scope-closure.txt:64-92`
- **Evidence** (verbatim quotes):

  ```
  | `test-evidence/pkg3-fix1.md` | feature-authored stray fix evidence (repo-root `test-evidence/`, outside the spec-subtree evidence class; not an EAS member) | commit `d167718f9` fix(135-path-time-positioning): pkg3-fix1 — repair new guard test fixtures |
  ```
  ```
  they are recorded as a feature-authored violation of the SC-010 ② literal containment leg
  (not feature-authorized allowed delta). They were left in place (relocating/deleting another package's
  committed evidence is outside this package's write surface and requires an owner ruling).
  ```

- **Why it's a problem**: 仓库根已有 3 个 tracked 的旧 `test-evidence/` 文件，`EVIDENCE_DIR` 的约定是 `<spec-dir>/test-evidence`（`stage-prompts.md:20`），但 pkg3-fix1 用简写路径把两份证据写到了 repo-root `test-evidence/`；没有守卫拒绝在 repo-root 落证据，导致 2 条 feature-authored 路径落在 SC-010 封闭允许集之外、迫使 SC-010 记 supporting `partial` 并永久留作违规披露。
- **Proposed fix**: 在 `skills/external/sdd-loop-driver/references/stage-prompts.md` 第①段（`EVIDENCE_DIR`）与 `skills/internal/implement-feature/SKILL.md` 要求证据/修复记录路径一律用 `$EVIDENCE_DIR/...` 或 spec-dir 相对路径；在证据门（`scripts/python/evidence-utils.py` / `closure-acceptance-check.py`）加拒绝 repo-root 新文件的检查；由 owner 裁定把这两份已提交文件迁移/加入允许集。

### F4 — `pre-analyze-check.py` 无 `checklist` 阶段域，checklist 阶段每轮以 usage exit 2 记为工具覆盖（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:99-103`；`.specify/specs/135-path-time-positioning/test-evidence/checklist-gates.txt:72-79`
- **Evidence** (verbatim quotes):

  ```
  STAGES = {
      "requirements": ("requirements.md",),
      "plan": ("requirements.md", "plan.md"),
      "tasks": ("requirements.md", "plan.md", "tasks.md"),
  }
  ```
  ```
  pre-analyze-check.py: error: argument --stage: invalid choice: 'checklist' (choose from 'requirements', 'plan', 'tasks')
  exit=2
  ```

- **Why it's a problem**: checklist 是固定阶段链的一环，但确定性 pre-analyze 门没有 checklist 域；每轮 checklist 阶段都运行一条必败命令并把 usage error 记录成「工具覆盖」（133/134/135 同例），该阶段因此没有确定性门。
- **Proposed fix**: 在 `STAGES` 增加 `checklist` 域（输入 `requirements.md` + checklist 文件并复用 `validate-checklist.py` 的判定），或在 `skills/internal/create-checklist/SKILL.md` / `stage-prompts.md` 明确声明无此域并停止探测调用。

### F5 — U4 硬门守卫读数从主仓执行，rootdir 非本线 worktree（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/135-path-time-positioning/test-evidence/u4-guard-reading.txt:5`；对照 `.specify/specs/134-skill-delegation/test-evidence/u4-guard-reading.txt:5`
- **Evidence** (verbatim quote):

  ```
  rootdir: /storage/project/cloud-native-ai/spec-kit
  ```

- **Why it's a problem**: 135 的 U4 守卫读数显示 pytest rootdir 为主仓（master @ `a7fce6aa`），而非本线 worktree；虽然 115 守卫对本树不敏感，该读数并非来自收尾树 B 的独立证据，若换成树相关的守卫会静默读错树（与 F2 叠加）。
- **Proposed fix**: 在 `skills/external/sdd-loop-driver/references/stage-prompts.md` 将 U4 守卫命令的 cwd 钉为本线 `<workdir>`，在读数头记录 cwd/rootdir 与被判定 SHA，并拒绝 rootdir 不是本线 worktree 的读数。

### F6 — 驱动参考表与 requirements 的 `loop-state.py` 路径错误（P2）

- **Severity**: P2
- **Category**: Documentation
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md:130`；`.specify/specs/135-path-time-positioning/requirements.md:86,96,281,299`
- **Evidence** (verbatim quotes):

  ```
  | 每次 U2 派发前 | `scripts/loop-state.py --action check-spine --line-id <line> --spine <spine>` | 非零阻断该派发并把校验结果记录到状态脊；规则/违规码指针与 watchbeat 写入义务见 `references/state-awareness.md` |
  ```
  ```
  、`scripts/python/loop-state.py` 写/读状态脊 `stage_base_commit` 字段。
  ```

- **Why it's a problem**: 真身路径是 `skills/external/sdd-loop-driver/scripts/loop-state.py`；既无 `scripts/loop-state.py` 也无 `scripts/python/loop-state.py`。驱动参考表里的错路径向下游规格播撒 residue（135 命中 4 处，pkg2 按 fast-fail 披露未就地改）。
- **Proposed fix**: 修正 `stage-prompts.md:130` 为 `<skill-dir>/scripts/loop-state.py`；由 owner 批准对 requirements 4 处做一致性修订；为驱动参考表中的命令路径加路径可解析守卫。

### F7 — Commission Fidelity「台账」为自由散文而非 §2 封闭字段台账，且含无原文锚的条目（P2）

- **Severity**: P2
- **Category**: Template
- **Location**: `.specify/specs/135-path-time-positioning/requirements.md:47-52`；`shared/definitions/commission-fidelity-definitions.md:17-38,114`；`.specify/templates/requirements-template.md`
- **Evidence** (verbatim quotes):

  ```
  **委托保真台账（Commission Fidelity, 宪法 XXV）**：

  - **范围量词**「整个框架中」→ 以框架面分类表与 MUST/MAY/MUST NOT 义务覆盖（FR-013、FR-014），不限于某一个命令或单个脚本。
  ```
  ```
  - **受众与受益** → 框架维护者、代理、下游项目读者均能按同一 owner 页与确定性引擎获得可复现的定位语义（Overview、FR-002）。
  ```
  owner §2 字段定义：
  ```
  | `source_span` | 定位原文片段：原文块内的行号区间或稳定锚点，指认该条目对应的原文位置 | 恒必填 |
  | `kind` | 该片段在转述中的处置种类（原样承载 / 术语归一 / 丢弃），取值域见下 | 恒必填 |
  | `target_span` | 该片段在转述侧的落点；`kind = dropped` 时承载台账内的具名缺口位 | 恒必填 |
  ```
  ```
  | create-requirements | `skills/internal/create-requirements/SKILL.md` | 不欠 | 其产物 requirements.md 的 Input 字段逐字保留委托原文，规范锚已在位，转述仍有可寻原文。 |
  ```

- **Why it's a problem**: requirements 以「委托保真台账」为名写的 4 条自由散文没有 `source_span`/`kind`/`target_span`/`disposition`/`reason` 字段，无法满足 owner §2 的完整性谓词；其中「受众与受益」在 114 字符原文中无对应 source span（原文无受众子句）。owner §5 明确 create-requirements 属「不欠台账」，但模板没有给出引导，`tests/contract/test_commission_fidelity.py` 也只校验 123 的 owner spec，无法阻止该漂移。
- **Proposed fix**: 二选一并落到模板/技能：在 `templates/requirements-template.md` 与 `skills/internal/create-requirements/SKILL.md` 明确 requirements 的委托保真段是解释性注记（不称台账、不造无锚条目），或按 §2 封闭字段表按 `source_span` 顺序重写并删除无锚条目；扩展 `tests/contract/test_commission_fidelity.py` 到特性级台账标签。

### F8 — 手抄证据值与机器真值漂移（43-hex SHA 笔误；quickstart rc 不一致）（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/135-path-time-positioning/test-evidence/pkg1-fix1.md:3-10`（更正 `verification.md:12`、`notes/pre-change-measurements.md:4`、`notes/red-first-evidence.md:4`）；`.specify/specs/135-path-time-positioning/test-evidence/pkg9-fix1.md:6-12`（更正 `notes/quickstart-run.md`、`test-evidence/quickstart-run-raw.txt`）
- **Evidence** (verbatim quotes):

  ```
  Bounded correction: replace the malformed 43-hex baseline commit string
  `ad0130a15034d2949841f56586e26082b82babadc83` with the actual implement-start commit
  `ad0130a15034d2949841f56586e26082babadc83` (40-hex; recomputable via `git rev-parse ad0130a15`).
  ```
  ```
  `notes/quickstart-run.md` S-8 block instead wrote `rc=0` and its closing `Readings:` claimed "all five S-8 gate commands recomputed green".
  ```

- **Why it's a problem**: 记录的基线 SHA 与 rc 值由手工抄写，与 `git rev-parse` / 原始捕获不符；两处都直到 fresh-context verifier 才发现，消耗了 `pkg1-fix1` 与 `pkg9-fix1` 两次 bounded fix；当前无确定性检查验证记录的 SHA 形状/存在性或 notes 与 raw capture 的 rc 一致性。
- **Proposed fix**: 在 implement 证据门（`closure-acceptance-check.py` 或既有证据门）加入确定性校验：记录的 commit SHA 必须为 40/64 位小写 hex 且 `git rev-parse --verify` 通过（`baseline_commit` 由 `git rev-parse HEAD` 自动填入）；比对 notes 中的 `rc=` 行与 raw capture。

### F9 — `post_change_commit` 占位 `pending` 留存至收口且无门校验（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/135-path-time-positioning/verification.md:31,33`；`.specify/templates/verification-log-template.md:116`
- **Evidence** (verbatim quotes):

  ```
  post_change_commit=pending (implement stage in progress; PKG-1 does not close the feature)
  post_change_package=pkg1 (T001–T011: Setup + Foundational tests/red-run/baseline)
  ```

- **Why it's a problem**: 模板第 116 行以占位形态声明 `post_change_commit` 字段，但没有任何门在收口时校验它；PKG-1 的 `pending` 占位一路穿过 PKG-10、integrate、U4 进入评审。读者会看到与两载体 `Implemented` 冲突的「implement stage in progress」语句。
- **Proposed fix**: 明确该字段是否为必填：若必填则在 implement 收口替换为 close-out SHA 并纳入 T090/Completion Gate/closure checker；若不必要则从 `templates/verification-log-template.md` 删除（133/134 均未填该字段）。

## 4. What Worked — Preserve (Brief)

- tasks attempt 1 U4 的 Wrap-up 记账核验确实抓住了漏账（F1），bounded retry 仅补记录、未触碰任务产物与 plan-owned 制品。
- 有界修复纪律（`pkg1-fix1`/`pkg2-fix1`/`pkg3-fix1`/`pkg9-fix1`）与 12 次逐包 fresh-context verifier 在集成前抓住了 fixture 与记录缺陷；全部修复最小且可复验。
- analyze 两轮闭环：独立验证器如实降级（`a3-F003`→LOW、`a2-R2-F001`→MEDIUM），R1 6/6 confirmed HIGH 全部在 repair-r1 关闭且 5 条 `PLAN-EDIT` 全部 declared minor（`undeclared=false`）；R2 新增经确认 C/H=0，门 PASS，31 条 M/L 具名 deferred。
- 如实披露纪律：SC-010 supporting `partial` 带五字段测量梯；repo-root stray 文件与主仓脏文件 `.specify/trigger/index.json`（working-sha 外部漂移）均披露、未提交/未还原；无 push（remote config rc 1、远端同名 refs 0）。
- 委托保真机械证据可复算（114 chars / 306 bytes / SHA-256 `ee0372b2…a22d`）并在 requirements/clarify/analyze/implement 各点复验；`**Input**` 全程未改。
- 冻结 EAS 快照（74 成员 / `list_sha256 758415ad…`）与 dirty-file 基线稳定了范围判定；glossary 类由 SC-010 公式（repair-r1）纳入而非改写快照。
- 阶段收尾记录（Run Determination / Exec Quant / Feedback / retention receipt）按阶段与 retry 产齐；checkpoint 01–07 全部 `on-track` 并带披露。
- 代码段与实现段守卫对 11 类结果、只读/确定性、变异演练、镜像与精确重钉覆盖很强；本轮 fresh-context 代码评审仍抓到未覆盖的子目录 `--repo`、超长行号、tag body 目标与代理码点缺陷，证明独立评审有效。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC-T1 委托保真台账模板引导或澄清「不欠」** — Target: `templates/requirements-template.md`、`skills/internal/create-requirements/SKILL.md`。Change: 明确 create-requirements 的委托保真段无字段台账义务（标为解释性注记）或给出 owner §2 封闭字段表脚手架并按 `source_span` 排序、禁止无锚条目。Source: F7。Expected impact: 特性级「台账」不再以不可机械判定的散文形态出现。
- **REC-T2 收口 `post_change_commit` 字段归属** — Target: `templates/verification-log-template.md`（及 `scripts/python/closure-acceptance-check.py` 如需校验）。Change: 要求收口替换为 close-out SHA 并纳入 GATE，或从模板删除该字段。Source: F9。Expected impact: 模板占位不再一路留到评审。

### 5.2 Command Prompt Improvements

- **REC-C1 默认阶段骨架加入 Wrap-up 记账** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段 / § 第③段。Change: 在默认派发骨架加入 Run Determination / Exec Quant / Feedback Record + `WRAPUP-DEFERRED` 条款，并加派发前 prompt 构造断言/测试。Source: F1。Expected impact: tasks attempt 1 式漏账与 retry 不再发生。
- **REC-C2 修正 `loop-state.py` 路径并把 U4 守卫钉到本线 workdir** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md:130` 及 U4 守卫命令段。Change: 改为 `<skill-dir>/scripts/loop-state.py`；U4 守卫 cwd 钉本线 `<workdir>` 并记录 rootdir/judged SHA。Source: F6、F5。Expected impact: 下游规格不再继承错路径；U4 读数来自本线树。

### 5.3 Automation / Script Improvements

- **REC-A1 参数化 115 收口后守卫并对齐基线政策** — Target: `tests/contract/test_closure_hard_gate.py` + `skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)。Change: 守卫的 spec 目录参数化（默认 115，驱动传入当前 `<spec-dir>`），读数头记录被判定 `base..end`；将「守卫非绿即判未完成」与基线失败容忍政策对齐。Source: F2。Expected impact: 收口后守卫对每个特性真实判定其 HARD_GATE 行，不再空转/措辞矛盾。
- **REC-A2 补 `checklist` 预检域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`STAGES`）。Change: 增加 `checklist` 域或明确记录无此域并停止调用。Source: F4。Expected impact: checklist 阶段获得确定性门，不再每轮记录 usage exit 2。
- **REC-A3 证据 SHA / rc / 占位确定性校验** — Target: `scripts/python/closure-acceptance-check.py`（或既有 implement 证据门）与 `scripts/python/evidence-utils.py`。Change: 校验记录的 commit SHA 形状/存在性，自动填 `baseline_commit`，比对 notes `rc=` 与 raw capture，并拒绝新的 repo-root `test-evidence/` 文件。Source: F8、F9、F3。Expected impact: 手抄漂移与证据路径碰撞在收口前被程序抓住。
- **REC-A4 扩展委托保真守卫到特性级台账** — Target: `tests/contract/test_commission_fidelity.py`。Change: 若特性使用「委托保真台账」标签，则按 owner §2 字段封闭集与完整性谓词校验；否则判为标签误用。Source: F7。Expected impact: 不可判定的「台账」在守卫处转红。

### 5.4 Workflow Improvements

- **REC-W1 证据路径一律 `$EVIDENCE_DIR/...` 并禁写 repo-root `test-evidence/`** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` 第①段、`skills/internal/implement-feature/SKILL.md`。Change: 要求所有证据/修复记录使用 `$EVIDENCE_DIR/...` 或 spec-dir 相对路径；prohibit new files under repo-root `test-evidence/`；定义两份已提交 stray 文件的处置。Source: F3。Expected impact: SC-010 字面包含性不再被路径简写击穿。
- **REC-W2 收口后硬门调用契约写入 owner** — Target: `shared/workflow/acceptance-hardening.md` § The record-based hard gate at implement close-out。Change: 声明每特性守卫的 profile 调用契约（被判定 spec 目录、cwd=本线 worktree、基线失败政策），与 `stage-prompts.md` 同步。Source: F2、F5。Expected impact: 收口后包含性读数有唯一可执行口径。
- **REC-W3 派发构造阶段自检 Wrap-up 条款** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` § U3/U4（并可在 `stage-runner.sh` 实现检查）。Change: 在派发前断言每个阶段提示词包含 Wrap-up/`WRAPUP-DEFERRED` 条款。Source: F1。Expected impact: 漏写 Wrap-up 在派发前即失败，而不是阶段完成后判 INCOMPLETE。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | REC-A1 参数化 115 收口后守卫并对齐基线政策 | `tests/contract/test_closure_hard_gate.py`、`skills/external/sdd-loop-driver/references/stage-prompts.md` | F2 |
| P1 | REC-W1 证据路径 `$EVIDENCE_DIR` 纪律 + 禁写 repo-root `test-evidence/` | `skills/external/sdd-loop-driver/references/stage-prompts.md`、`skills/internal/implement-feature/SKILL.md`、`scripts/python/evidence-utils.py` | F3 |
| P1 | REC-C1 默认阶段骨架含 Wrap-up 记账 + 派发前检查 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F1 |
| P2 | REC-A2 `pre-analyze-check` 补 checklist 域或停止探测 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | F4 |
| P2 | REC-C2 修正 `loop-state.py` 路径并钉 U4 守卫 workdir | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F5、F6 |
| P2 | REC-A3 证据 SHA / rc / 模板占位确定性校验 | `scripts/python/closure-acceptance-check.py`、`scripts/python/evidence-utils.py` | F8、F9、F3 |
| P2 | REC-T1/T2 委托保真台账引导 + `post_change_commit` 字段归属 | `templates/requirements-template.md`、`templates/verification-log-template.md` | F7、F9 |
| P2 | REC-A4 扩展委托保真守卫到特性级台账 | `tests/contract/test_commission_fidelity.py` | F7 |
| P2 | REC-W2/W3 收口硬门调用契约 + 派发构造自检 | `shared/workflow/acceptance-hardening.md`、`skills/external/sdd-loop-driver/references/stage-prompts.md` | F2、F5、F1 |
| —（code blocking / important） | review-repair：修复子目录 `--repo` 根相对路径缺陷与 3 条 `important`，补回归夹具后重新评审 | `scripts/python/path-time-positioning.py`（+ 镜像）、`tests/contract/test_path_time_positioning_engine.py` | `code-review.md`（blocking ×1 / important ×3）；此处 I1–I3 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.（本报告未新造 `REC-…` 标识符之外的 register 条目；建议标题具名，沿用 133/134 先例。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.（所有路径以 §0 的 worktree 根为基准；未推送提交可用 `git show <sha>:<path>` 复原。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **1 P0 finding was raised (implementation I1, `scripts/python/path-time-positioning.py:747-805 / 917-941` subdirectory `--repo` root-relative path resolution); it was independently confirmed by a fresh-context read-only validation subagent (`verdict=confirm`, quoted evidence reproduced) after receiving only the finding, and reproduced by the main review executor. The process segment raised zero P0 findings, so its own P0 validation pass is vacuously satisfied.** The validator also reported one requirement-wording tension recorded as artifact P2 A4; it does not change the P0 verdict.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
