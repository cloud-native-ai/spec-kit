# SDD 评审报告：134-skill-delegation（Skill Delegation — 技能委派）— round 2（复评）

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=484e046de2581325aae035efd179e8950abf9da6`；`REVIEW_HEAD=1ae12a83a3a260aabbc596b9f0e19ed4621e877b`。本报告的全部比对按该区间执行；区间覆盖 implement 收口、round-1 评审提交（`f49eac497`）与 review-repair-r1/r2/r3 修复提交（`ba6e3f53e`、`d233e899e`、`cd6ce80e7`、`79aad2539`、`1ae12a83a`）。
>
> **本报告为 round 2 复评，supersedes round 1 报告（提交 `f49eac497`，结论 blocked）**；round 1 原文保留于 git 历史（`git show f49eac497:.specify/specs/134-skill-delegation/review.md`），本轮按 brief 就地覆盖 `review.md` 与 `code-review.md`。round 1 评审区间为 `484e046de..712c831ca`；本轮区间扩展为 `484e046de..1ae12a83a`。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 requirements→implement→repair 各阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。
>
> **本评审结论：PASS（通过）。** round 1 的全部 P0/P1/P2 发现与代码段 blocking/important/suggestion 均已闭合并经本轮复测：制品段 pass（79/79；A1–A5 闭合）、实现段 pass（I1–I3 闭合，定向 50 模块 `comm -13` = 0）、过程段 pass（P0 0 / P1 1 / P2 6，均为框架侧改进项）、代码段 `not-evaluated` gate=allow（非结论披露、不阻断；blocking 0 / important 0 / suggestion 1 / praise 7）。ARC `accept`/`agree`（final_path pass 6/6）；`Implemented → Ready for Review` 迁移四条件全真，**executed**（两载体同趟翻转）；迁移后 ARC 复跑 `claimed=Ready for Review` → `agree`。详见 §2.1–§2.4。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 134 / `134-skill-delegation` |
| Requirement Name | Skill Delegation（技能委派） |
| Related Feature | Feature 134 Skill Delegation（技能委派）（独立 Feature，clarify Q-01 resolved） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 1ae12a83a` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `134-skill-delegation` |
| Commit SHA | `1ae12a83a3a260aabbc596b9f0e19ed4621e877b`（short `1ae12a83a`，REVIEW_HEAD；本轮评审运行时 HEAD 固定于此） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation` |
| Review Date | 2026-12-21 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement→repair 各阶段执行体） |
| Environment | Linux x86_64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `1ae12a83a`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 464 | `.specify/specs/134-skill-delegation/requirements.md` | 34 FR / 10 SC（final 6 / supporting 4）/ 15 Shared Strings / 16 A / 6 RS / 6 EP / 11 Clarifications；Q-02 `resolved`；SC-010 ② 含 `declared existing-guard updates` 类；`**Input**` 逐字 278 chars |
| plan.md | 585 | `.specify/specs/134-skill-delegation/plan.md` | 26 行 Constitution Check（25 Pass + 1 Partial XIV）/ Decision Tensions T-001…T-003 / EAS 69 / Mirror Obligations 11 行 / FIS F-1…F-18（F-17/F-18 为 review-repair-r1 补入）/ EP-001…EP-006 / SC coverage 10 |
| research.md | 154 | `.specify/specs/134-skill-delegation/research.md` | M-01…M-10 实测 + R-01…R-12 裁决 |
| data-model.md | 215 | `.specify/specs/134-skill-delegation/data-model.md` | E-01…E-13 / I-01…I-14 / V-01…V-20 |
| contracts/ ×4 | 112 | `.specify/specs/134-skill-delegation/contracts/` | 60 条款 C-01…C-60（12 + 12 + 21 + 15），`md-bold-closed`；C-56 已披露两守卫声明式 allowance；C-47 条件文本与 landed 声明对齐 |
| quickstart.md | 100 | `.specify/specs/134-skill-delegation/quickstart.md` | S-1 已执行基线 + S-2…S-11 计划场景（Premises + route (b)） |
| feature-ref.md | 139 | `.specify/specs/134-skill-delegation/feature-ref.md` | 交付根 23 / 镜像映射 / FR→条款 34 / SC→证据 10 / overlap 180 条裁决 |
| tasks.md | 518 | `.specify/specs/134-skill-delegation/tasks.md` | 91 任务行（全 `[x]`；0 open / 0 deferred）/ 10 相位 / Tests Mode ON / GATE-1…GATE-6 / DoD Status satisfied（dated r3）/ 头部 Status 为 dated 历史记录 |
| verification.md | 119 | `.specify/specs/134-skill-delegation/verification.md` | 红跑五键块 / SC-001…SC-010（SC-008 按 r3 真实全量读数重写）/ 三键 smoke / GATE-1…GATE-6 / joint acceptance / HARD_GATE 两行 / Scope readings（r3 refresh） |
| checklists/ ×2 | 146 | `.specify/specs/134-skill-delegation/checklists/` | requirements.md（42）+ requirements-quality-2026-12-21.md（104；40 CHK / 12 类高风险面） |
| checkpoints/ 01–07 | 320 | `.specify/specs/134-skill-delegation/checkpoints/` | 7 份阶段 checkpoint（direction verdict 全 `on-track`） |
| notes/ ×3 | 305 | `.specify/specs/134-skill-delegation/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| test-evidence/ | — | `.specify/specs/134-skill-delegation/test-evidence/` | 阶段证据（guard/red-first/mutation/scope-closure/closure-verdict/analyze）+ repair 证据（r1/r2/r3 全量读数、失败名单、修复报告）+ round 1 证据（`review-*`）+ 本轮证据（`review-r2-*`、`review-arc-postmigration.json`、`review-r2.jsonl`） |
| review-repair-r1.md | 273 | `.specify/specs/134-skill-delegation/test-evidence/review-repair-r1.md` | repair r1/r2/r3 修复记录（发现闭合表、三次全量读数与异常处置、case-rule 夹具、镜像/扫描/门读数） |
| shared/definitions/skill-delegation-definitions.md | 342 | `shared/definitions/skill-delegation-definitions.md` | 概念唯一 owner 页（+ `.specify/shared/` 镜像逐字节一致）；写域句不含 SECOND_DECLARATION_TOKENS |
| shared/declarations/facts/skill-delegation.yaml | 111 | `shared/declarations/facts/skill-delegation.yaml` | 唯一最小声明事实（5 statement keys） |
| scripts/python/skill-delegation-check.py | 782 | `scripts/python/skill-delegation-check.py` | 只读确定性检查器（`--action check`，0/1/2，零写盘；case-insensitive 多候选返回 failure） |
| 守卫模块 ×4 | 2234 | `tests/contract/test_skill_delegation_owner_contract.py`（699）· `tests/contract/test_skill_delegation_validator_contract.py`（753）· `tests/contract/test_skill_delegation_surfaces_contract.py`（441）· `tests/integration/test_skill_delegation_postprocessing.py`（341） | 4 新守卫模块（31 pinned functions；surfaces 条件已收紧为精确声明文本） |
| 重钉 + 声明式 allowance 守卫 ×8 | — | `tests/contract/{test_sdd_loop_driver_skill,test_non_regression_070,test_sdd_project_setup_skill,test_sdd_house_keeping_skill,test_declaration_facts,test_structure_review_declarations}.py`；`tests/contract/test_driver_gate_batch_containment.py`（119 dated 134 条目）；`tests/contract/test_structure_review_owner.py`（`DECLARED_INTEGRATION_OWNER_UPDATES` 单行 A-08 allowance） | 6 重钉 + 2 声明式 allowance 更新（`declared existing-guard updates` 类，仅两路径） |
| 生命周期载体 ×2 | — | `.specify/features.md`（163 行）· `.specify/features/134-skill-delegation.md`（123 行） | 两载体状态一致 `Ready for Review`（本轮迁移 executed；`Total Features` 127 不变） |
| 评审产物 | — | `.specify/specs/134-skill-delegation/review.md` · `code-review.md` · `test-evidence/review-r2-*` | 本报告 + 代码段记录（receipt 156/142/14/0；gate allow；segment verdict not-evaluated） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（34 FR / 10 SC / 15 STR after clarify / 16 A / 6 RS / 6 EP；`**Input**` 278 chars 逐字） | commits `5159733f6` / `07671eb8d`；checkpoint 01；`test-evidence/{verbatim-check,requirements-validator,flow-class-lookup,measurements-2026-12-21}.txt` | 是（设计内）：`create-new-requirements.sh` 未运行（固定身份）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A；11 条裁决；Shared Strings 10→15） | commits `31179914f` / `39cf600d9`；checkpoint 02；`test-evidence/{clarify-gates,clarify-binding-rescan,clarify-cross-skill-audit}.txt` | 否（披露：observer-w1 非阻塞，终态收束归 U6） |
| 3 | plan 落盘（26 Constitution Check / 3 Decision Tensions / EAS 69 / Mirror Obligations 11 行 / FIS / 4 契约 60 条款；两载体 Draft → Planned） | commits `896b3f05d` / `442e00050`；checkpoint 03；`test-evidence/{plan-gates,plan-audit,fact-impact-sweep,overlap-plan}.json/txt` | 否（披露：PLAN CONSTRAINT 于 U4 登记） |
| 4 | tasks 落盘（91 任务行 / 10 相位 / Tests Mode ON / 60 条款 `[green:]` 认领 / coverage-baseline 787 行） | commits `f664c9102` / `f087757dc`；checkpoint 04；`test-evidence/{tasks-gates,coverage-accounting}.txt` | 否 |
| 5 | checklist（40 CHK / 12 类高风险面 / 40/40 追溯） | commits `af86ad034` / `0c70382a8`；checkpoint 05；`test-evidence/{checklist-gates,checklist-selfcheck,checklist-spec-readings}.txt` | 否；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子 → usage exit 2（F1） |
| 6 | analyze R1：3 只读 worker → C0 / H7 / M21 / L17；7 验证器 confirm 7；repair-r1 关闭 7/7 确认 HIGH（`9be09ff18`） | `test-evidence/analyze/{a1,a2,a3}-findings.md`；verdict JSON ×7；`test-evidence/{repair-r1.md,repair-r1-gates.txt,repair-r1-plan-edits.txt}` | 是（设计内回环）：7 条 PLAN-EDIT 全 minor（audit declared） |
| 7 | analyze R2 全量复跑 + integrate：新增 C0 / H0 / M0 / L2；门 PASS；merged-report 328 行 | `test-evidence/analyze/{r2-a1,r2-a2,r2-a3}-findings.md`、`merged-report.md`；checkpoint 06（`484e046de`）；`analyze.jsonl` | 否 |
| 8 | implement pkg1：E2 全量基线一次性冻结（rc 1 / passed 11721 / failed 286，sha256 `7811f724…`）+ 4 新守卫模块 31 pinned functions + 红跑（rc 1 / 31 failed 全 missing-subject） | commits `6168a02d9` / `67807007d` / `f2588fdcf`；`baseline-failed.txt`；`test-evidence/{e2-baseline-run,red-first-2026-12-21,baseline-failed-implement,guard-suite}.txt` | 否；前提漂移读数披露（captured `484e046de` vs task-row premise `5e2d87eb3`） |
| 9 | implement pkg2–pkg4：owner 页 / US2 形态矩阵 / US3 输入输出 / US5 递归反嵌套（`subagent-definitions.md` additive + `run-agent` 同句） | commits `0dcc76bf5`、`d9df01eba`、`39d9fe6d2`、`c40bd795b`、`acfa8bfda`、`3195f8d93`、`6ea67ee32`；`test-evidence/{us1,us2,us3,us5}-guards.txt`、`anti-nesting-diff.txt` | 否；每包 fresh-context verifier pass |
| 10 | implement pkg5：checker / fact / contract 登记 / framework-map / 模板/接入面指针；pkg5-fix1/fix2 → 复验 pass | commits `fa3f57dd0`…`644f7ae8f`；`test-evidence/{pkg5-fix1.md,pkg5-fix2.md,us4-guards.txt,integration-surfaces.txt}` | 是（设计内回环）：独立 verifier 抓出 3 项缺陷 → fix2 → 复验 pass |
| 11 | implement pkg6–pkg9：8 技能声明回填（11 边）；接入面 + 镜像同步；后处理归属；落点审计 / 6 钉值重钉 / 变异演练两项 / 基线比较 | commits `bf0bf2da2`…`12c53dd65`；`test-evidence/{eight-skill-backfill,backfill-zero-findings,us4-mirrors,mirror-proof,client-neutrality,landing-closure,pinned-tests,mutation-drills,scope-closure}.txt` | 否；相关 10 文件套件 115 passed / 2 failed（均基线名，comm -13 空） |
| 12 | implement pkg10 + close-out：verification SC 收口、smoke 三键、GATE-1…6 PASS；候选树 C → `closure-verdict.json` accept（claimed Planned）→ close-out B `41302eddf`（两载体 Implemented；`B^==C`） | commits `9463ab038`、`41302eddf`；`test-evidence/{smoke-2026-12-21,scope-closure,closure-verdict.json,stage-evidence-index.md,us7-lifecycle}.txt/md` | 否；披露 SC-010 supporting `partial`（3 条 driver/framework 路径；132/133 先例） |
| 13 | implement integrate + U4：`closure-verdict-rerun.json` accept（claimed Implemented）；U4 detached 复跑 `u4-rerun.json` accept；`HARD_GATE_END_SHA` 重写为 B；checkpoint 07 | commits `712c831ca`、`7b0ebad3c`、`68c2316f4`；`test-evidence/{closure-verdict-rerun.json,u4-rerun.json,u4-guard-reading.txt,implement.jsonl}` | 否 |
| 14 | review round 1（`f49eac497`）：REVIEW_BASE `484e046de` → REVIEW_HEAD `712c831ca`；定向 125 模块 90 failed / 2612 passed / 1 skipped + 1 serial passed，`comm -13` = 3 条新失败；代码段 gate=deny（blocking 3 / important 1 / suggestion 2 / praise 4）；四段：过程 pass / 制品 blocked（A1 P0；A2 P1；A3–A5 P2）/ 实现 blocked（I1–I3 P0）/ 代码 blocked；ARC agree；迁移 refused（`blocking-unresolved`） | `git show f49eac497:.specify/specs/134-skill-delegation/review.md`；`test-evidence/{review-selection,review-targeted,review-targeted-failed-names,review-new-failures,review-smoke-run,review-mirrors}.txt`、`review-arc.json`、`review.jsonl` | 否；blocked 判定触发 review-repair 回环 |
| 15 | review-repair-r1（`ba6e3f53e` + 全量证据 `d233e899e`）：I1/I2/I3 修复（119 dated `DECLARED_GUARD_UPDATES` 条目；131 `DECLARED_INTEGRATION_OWNER_UPDATES` 单行 A-08 允许；owner 页 `单写者` 词面规避）；checker case-rule 多候选 failure；`create-new-skill.sh` 注释；surfaces 条件精确化 + C-47 对齐；plan FIS F-17/F-18、C-56、requirements SC-010 ② 与 Q-02、tasks 头部、feature 详情 A3；r1 全量 rc 1 / 11755 passed / 286 failed，`comm -13` new 1：`test_c406_zero_new_mechanism_structural_checks`（owner 页 `confirmation gate` 词面使 scanner 计 31 vs pinned 30）→ ANOMALY 停下；驱动裁定纠正类 → r2 | commits `ba6e3f53e`、`d233e899e`；`test-evidence/{review-repair-r1.md,review-repair-r1-plan-edits.txt,review-repair-r1-full.txt,review-repair-full-failed.txt,review-repair-new-failures.txt,fact-impact-sweep.txt,implement.jsonl}` | 是（设计内回环）：r1 全量异常如实入账为 out-of-slot-exception（implement.jsonl seq 4） |
| 16 | review-repair-r2（`cd6ce80e7` + 全量证据 `79aad2539`）：owner 页词面改为 `Confirmation-gate policy` / `Confirmation-gate discipline unchanged.`（+镜像；scanner 30 / violations 0）；目标回归 `test_c406` + 两守卫 + 四新守卫 2 failed（基线名）/ 41 passed；r2 全量 rc 1 / 11755 passed / 286 failed，`comm -13` new 1：`test_c43_two_renders_over_one_registry_are_byte_identical`（与特性无关墙钟跨秒偶发；`status-digest.py` 与该测试相对 feature base 零改动；单跑模块 29 passed rc 0）→ ANOMALY 停下；驱动裁定纠正类 → r3 | commits `cd6ce80e7`、`79aad2539`；`test-evidence/{review-repair-r2-full.txt,review-repair-full-failed-r2.txt,review-repair-new-failures-r2.txt,review-repair-r2-targeted.txt}`；implement.jsonl seq 5 | 是（设计内回环）；异常如实入账（seq 5） |
| 17 | review-repair-r3（`1ae12a83a`）：r3 全量 clean 读数 rc 1 / 283 failed, 11740 passed, 4 skipped + serial 2 failed, 16 passed → passed 11756 / failed 285 names（全 ∈ 冻结基线 286；`test_containment_claims_are_decidable` 已转绿），`comm -13` 空；SC-008 按真实读数重写为 pass；SC-010/scope-closure 重算（241 = 69+126+41+2+3；allowed-delta-outside 3）；DoD Status satisfied；implement.jsonl seq 4/5/6（out-of-slot-exception）；case-rule 夹具与 status-digest 单跑证据；repair 报告 | commit `1ae12a83a`；`test-evidence/{review-repair-r3-full.txt,review-repair-full-failed-r3.txt,review-repair-new-failures-r3.txt,review-repair-r3-case-rule-fixture.txt,review-repair-r3-status-digest-unit.txt,scope-closure.txt,review-repair-r1.md}` | 是（设计内回环）；ANOMALY 披露主仓脏文件外部 working-sha 漂移（未提交/未还原，HEAD blob 一致）；plan-owned 编辑已声明 (`review-repair-r1-plan-edits.txt`, audit `classification=declared`) |
| 18 | review round 2（本次）：REVIEW_BASE `484e046de` → REVIEW_HEAD `1ae12a83a`；代码段 explicit → triage=run（156 changed / 14 code paths）→ start → 8 notes → receipt（changed 156 / judged 142 / skipped 14 `generated` / gap 0；lines +12543/-115）→ gate allow（blocking 0 / important 0 / suggestion 1 / praise 7；segment verdict `not-evaluated`）→ capture skipped hat=framework；定向 50 模块（literal 47 + 3 range-changed）→ 40 failed / 650 passed + 1 serial passed，`comm -13` = 0（`review-r2-targeted-failed-names.txt`）；smoke 复跑 12 passed rc 0；mirror `--check` rc 0 + 22 cmp rc 0；ARC 迁移前 accept / agree（claimed Implemented，final_path 6/6）→ 四条件全真 → 两载体 `Implemented → Ready for Review` executed → 迁移后 ARC accept / agree（claimed Ready for Review）；四段：过程 pass / 制品 pass / 实现 pass / 代码 not-evaluated gate=allow | 本文件；`code-review.md`；`test-evidence/{review-r2-selection,review-r2-targeted,review-r2-targeted-failed-names,review-r2-smoke-run,review-r2-mirrors,review-r2-plan-audit,review-r2-case-rule-fixture,review-r2-code-start,review-r2-receipt-output,review-r2-report-output,review-r2-report-json,review-r2-capture-output,review-r2-wrapup}.txt`、`review-r2-arc.json`、`review-arc-postmigration.json`、`review-r2.jsonl` | 否（写面按 brief：`review.md` + `code-review.md` + `test-evidence/` 新增证据 + Wrap-up 记录 + 两载体迁移；archive 副本按 brief 未保留） |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 6 | Quality-of-life. Compounding gains across many specs. |

P1 = 过程段 1（F5：框架侧实现收口回归集派生 / Fact Impact Sweep 路径遍指引仍缺；本特性侧已由 F-17/F-18 闭合）。P2 = 过程段 6（F1–F4 延续开放；F6 scanner 词面计数耦合；F7 墙钟跨秒偶发）。制品段无开放发现（A1–A5 全部闭合）；实现段无开放发现（I1–I3 全部闭合）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 0 / important 0 / suggestion 1 / nitpick 0 / question 0 / praise 7），不进入本表。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 3 |
| Workflow | 4 |
| Documentation | 0 |

（分类口径：Automation / Scripts = F1、F2、F6；Workflow = F3、F4、F5、F7。）

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `484e046de2581325aae035efd179e8950abf9da6` | `git-delta-review.sh base --spec .specify/specs/134-skill-delegation --since 484e046de2581325aae035efd179e8950abf9da6 --head 1ae12a83a3a260aabbc596b9f0e19ed4621e877b --json`（`base_source=explicit`） |
| Head commit | `1ae12a83a3a260aabbc596b9f0e19ed4621e877b` | 派发表述的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `156` / `142` / `14` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`、`gap_files=0`、`skipped_files=14` > 0（跳过不计覆盖信用，C-37）；非结论按命令模板 § Status Transition 披露、不阻断 |
| Gate verdict | `allow` | `report --summary --file .specify/specs/134-skill-delegation/code-review.md`：blocking 0 / important 0 / suggestion 1 / nitpick 0 / question 0 / praise 7；`gate=allow`，退出 0 |
| Reason, when one applies | `not-evaluated`：14 个机器生成的冻结名单/原始捕获以法定理由 `generated` 跳过（`baseline-failed.txt`、`coverage-baseline.txt`、`e2-baseline-run.txt`、`review-repair-{r1,r2,r3}-full.txt`、`review-repair-full-failed{,-r2,-r3}.txt`、`review-repair-new-failures-r3.txt`、`review-repair-r2-targeted.txt`、`review-repair-r3-status-digest-unit.txt`、`review-targeted.txt`、`review-targeted-failed-names.txt`）；其余 142 个实质文档、证据与代码文件逐文件判读；`triage=run`（basis：156 changed files，14 条 code path）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`triage` 输出；`capture` 输出；`review-r2-receipt-output.txt` |
| Uncommitted scope | 回执时点 9 个未提交路径（评审自身产物：`test-evidence/review-r2-{case-rule-fixture,code-start,mirrors,plan-audit,receipt-output,selection,smoke-run,targeted-failed-names,targeted}.txt`；其后写出的 `review-r2-{report-output,report-json,capture-output,wrapup}.txt`、`review-r2.jsonl`、`review-r2-arc.json`、`review-arc-postmigration.json` 与 `review.md` / `code-review.md` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=9`；同句在 `code-review.md` |
| Record | `.specify/specs/134-skill-delegation/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` — 按 round-2 brief 就地覆盖；round 1 记录 `f49eac497` 保留于 git 历史（`start` 的瞬态轮转副本 `code-review-20261221T111810Z.md` 与 `git show f49eac497:.specify/specs/134-skill-delegation/code-review.md` 逐字节一致，已删除、未提交） | `review-r2-code-start.txt`；`git show f49eac497` |

**Round 1 代码段发现闭合（本轮复核）**：3 条 `blocking`（I1–I3）全部闭合——① 119 `DECLARED_GUARD_UPDATES` 增加 dated Feature 134 T074 / C-56 条目（`tests/contract/test_driver_gate_batch_containment.py:84-88`），`test_a` 绿，其余 4 个非声明 guard suite 仍逐字节等于 `1d6a6a8e9`、两个 133 声明条目未动；② 131 `DECLARED_INTEGRATION_OWNER_UPDATES` 仅允许 `shared/definitions/subagent-definitions.md`（源+镜像）追加恰一行前缀 `Bounded allowance (A-08):`，原三禁逐字保留、其余 8 个 integration owner 与 concurrency engine 逐字节等于 `c2e22442c`，模块绿；③ owner 页写域句不再含 20 个 `SECOND_DECLARATION_TOKENS` 任一字面量（5 个 touched shared 文件 0 命中），镜像 `cmp` rc 0+`sync-mirrors --check` rc 0，模块绿。1 条 `important`（checker `_resolve_name_reference` 同层大小写多候选）闭合——`len(matches) > 1` 返回 failure；本轮独立夹具复现 `verdict=fail` / exit 1 / `unresolvable-delegation-target`（`review-r2-case-rule-fixture.txt`）。2 条 `suggestion` 闭合——`create-new-skill.sh:119` 注释、surfaces `EXPECTED_DECLARATIONS` 条件收紧为精确锚定并与 C-47 对齐。本轮新发现：`suggestion` ×1（`_assert_declared_integration_update` 未钉声明行的所在小节/位置；可选加固）+ `praise` ×7（见 `code-review.md`）。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 79 成员 = plan EAS 69 具名成员（11 standard-spec-stage + 46 feature-delivery + 10 pinned-test + 2 lifecycle-target）+ `requirements.md` + 2 份 checklist（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-21.md`）+ 7 份 checkpoint（`01-requirements`…`07-implement`） | `plan.md` § Expected Artifact Set（standard，69 成员；快照 `test-evidence/eas-snapshot-896b3f05d.txt`，`list_sha256 269f456e…dcb0` 本评审复算一致）+ § Project Structure + 阶段规则 |
| Coverage line | `79 / 79` — missing: none | 逐成员存在性（本评审实读复算；EAS 69/69 + 10 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读全部成立；A1–A5 全部闭合（见下） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| none | — | — | — | 0 条开放发现（round 1 的 A1 P0、A2 P1、A3–A5 P2 全部闭合；闭合读数见下） |

**Round 1 制品段发现闭合（逐项复核）**：

- **A1（SC-008 验收诚实，P0）— 闭合**：`verification.md` SC-008 已按三次真实全量读数重写为 `pass`；r3 读数 rc=1 / passed=11756（primary 11740 + serial 16）/ failed=285 names（primary 283 + serial 2）；本评审独立复算：`LC_ALL=C sort` + `comm -13 baseline-failed.txt(286) review-repair-full-failed-r3.txt(285)` = **0 行**，`comm -23` = 1 行（`tests/contract/test_context_management_readonly.py::test_containment_claims_are_decidable` 已转绿）；证据 `review-repair-r3-full.txt`（1,127,110 B，摘要行 `=== 283 failed, 11740 passed, 4 skipped ... ===` + serial `2 failed, 16 passed`）与 `review-repair-new-failures-r3.txt`（0 B = 0 新失败）在位；失败名单 sha256 `9e5403e9…9868`；r1/r2 异常（`test_c406` 词面、`test_c43` 墙钟跨秒偶发）在 SC-008 值句与 note 中如实披露并留证；`implement.jsonl` seq 4/5/6 为三次 out-of-slot-exception 行（各含 purpose/trigger/exception_reason/command/rc/passed/failed/evidence_ptr）；冻结基线 sha256 `7811f724…3336` 与 286 行复算一致。
- **A2（可追溯性 / 前提覆盖，P1）— 闭合**：`plan.md` § Fact Impact Sweep 新增 F-17（`tests/contract/test_driver_gate_batch_containment.py:58` 路径钉值）与 F-18（`tests/contract/test_structure_review_owner.py:50` + `SECOND_DECLARATION_TOKENS`），Reading 改为 affected 8 个测试文件（token 遍 6 + 路径/共享树钉值 2；EAS 成员不变）；`contracts/postprocessing-and-delivery.contract.md` C-56 披露两个既有守卫的声明式 allowance 更新（dated/提交指针；断言不削弱）；`requirements.md` SC-010 ② 允许差异集新增 `declared existing-guard updates`（仅两路径）；`scope-closure.txt` 与 SC-010 五字段梯已按当前树重算；`test-evidence/fact-impact-sweep.txt` 含 F-17/F-18 原始命中。
- **A3（feature 详情内部一致性，P2）— 闭合**：`.specify/features/134-skill-delegation.md` 写 `plan.md`（25 Pass + 1 Partial (XIV, T-002 / Complexity Tracking)）与 Mirror Obligations 11 行（10 镜像 + 1 no-mirror）；本轮迁移后 Latest Review / Status Tracking 补齐 review round 2 条目。
- **A4（tasks 头部与 DoD，P2）— 闭合**：`tasks.md` 头部 Status 改为 dated 历史记录（注明 implement close-out 已迁两载体、当前状态以载体为准）；`**DoD Status**: satisfied (2026-12-21 review-repair-r3)` 含 dated 注记与证据指针；91 任务行未动。
- **A5（requirements Q-02，P2）— 闭合**：`requirements.md:425` Q-02 `**Disposition**` 为 `resolved`，指向 plan 裁定（新只读检查器 + 最小声明事实 + C-36…C-40），保留 clarify `deferred` 措辞为 dated 历史。

**五维读数**：**完备性** 79/79（EAS 69 成员全部存在且非空，`list_sha256` 复算 `269f456ec8fcc188b615e6a347cdb34673d8984649502a8fef2bed62dfa6dcb0` 一致；`requirements.md`、2 份 checklist、7 份 checkpoint 全部在位且非空；无未展开占位符残留）。**内部一致性**——FR→条款 34/34、条款 C-01…C-60 各恰定义一次（12+12+21+15 = 60，`md-bold-closed`；tasks 60 个 `[green:]` 认领无重复）、SC→证据 10/10（`verification.md` 全部证据引用解析到存在文件）、两载体一致 `Ready for Review`、`Total Features` 127 且 134 数据行在位、EAS 快照未漂移、Q-02/SC-010/tasks 头/feature 详情读数一致、OSOT 定义点计数 = 1（概念只在 `shared/definitions/skill-delegation-definitions.md`；机器读闭值只在 `shared/declarations/facts/skill-delegation.yaml` 5 statement keys；STR-001…STR-015 只在 requirements § Shared Strings 定义；checker 经 `declaration_reader` 读 fact 且 AST 守卫无内嵌字面量）；A3/A4/A5 不一致已消除；A1/A2 闭合。**可追溯性**——34 FR 全部至少一条任务行引用，91 任务行全 `[x]`（0 open / 0 deferred），10 SC 均有状态行与证据；FIS → EAS → tasks 链条补入 F-17/F-18；Q-02 已回写。**依赖与前提**——plan EP-001…EP-006 与 Inherited Blockers（10 条抽取行逐条 `not-applicable` + 零行读数）在位；RS-001…RS-006 有 `verification.md` joint acceptance 读数；implement.jsonl 前提漂移如实记录且 T001 重测；三次全量异常以 transport 行如实入账。**验收诚实**——红跑五键块完整（exit 1；failing_count=31 与 31 个失败名一致；证据路径存在非空；无 import/syntax/fixture error）；smoke 三键恰一组且本评审复跑 12 passed rc 0；SC-001…SC-006（final）全 `pass` 且各有测量；SC-007/SC-009 `pass`；SC-008 `pass` 有真实全量读数与失败名单差集为证；SC-010 supporting `partial` 带完整五字段阶梯（`blocked_at`/`reduced_measurement`/`reduced_measurement_run=yes`/`why_reduced_insufficient`/`unblock`），本轮当前树复算：变更集 270 = EAS 69 + 规格子树证据 142（126 + 本轮 16）+ 阶段 wrap-up 记录 54（41 + 本轮 13）+ declared existing-guard updates 2 + disclosed driver/framework 3；literal allowed-delta-outside = 3（未变，均 driver/framework 产物）；feature-authored violation 0；禁止项扫描 0；131 owner 逐字节未改；无 push；既有脏文件未提交/未还原。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `484e046de2581325aae035efd179e8950abf9da6` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `1ae12a83a3a260aabbc596b9f0e19ed4621e877b` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（12 passed in 7.12s） | 本评审复跑：`test-evidence/review-r2-smoke-run.txt`（rc 0） |
| Smoke evidence path | `.specify/specs/134-skill-delegation/test-evidence/smoke-2026-12-21.txt`（存在且非空，12 passed / exit 0） | `verification.md` § Smoke test record；本评审复跑证据另有 `review-r2-smoke-run.txt` |
| Scope and regression verdict | **范围 pass / 回归 pass**：区间 156 文件 = EAS 58（规格子树外）+ 规格子树 79（EAS standard 制品 + `baseline-failed.txt` + `review.md`/`code-review.md` + evidence/checkpoints/notes 等）+ 阶段 wrap-up 记录 17 + declared existing-guard updates 2（无允许集外 feature-authored 路径；range 内无新增 driver/framework 产物；无新技能 61/61；无新命令 33/33；依赖清单未改；131 owner 逐字节未改；镜像 `sync-mirrors --check` rc 0 + 22 对 `cmp` rc 0；scanner violations 0）。回归：定向集 50 模块——parallel 40 failed / 650 passed + declared-serial 1 passed（rc 1）；40 个失败名全部 ∈ 冻结基线 286（`LC_ALL=C comm -13` = 0 行，`review-r2-targeted-failed-names.txt`），round 1 的 3 条新失败（I1/I2/I3）均不再出现；r3 全量读数 285 failed 全 ∈ 基线（`comm -13` 空）；smoke 12 passed rc 0 | `test-evidence/review-r2-selection.txt`、`review-r2-targeted.txt`、`review-r2-targeted-failed-names.txt`、`review-r2-smoke-run.txt`、`review-r2-mirrors.txt`、`git diff --name-only 484e046de..1ae12a83a`；r3 全量读数见 `review-repair-r3-full.txt` |
| Segment verdict | `pass` | 正确性/范围/回归三判读均成立；I1–I3 闭合（见下） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| none | — | — | — | 0 条开放发现（round 1 的 I1–I3 P0 全部闭合；闭合读数见下） |

**Round 1 实现段发现闭合（逐项复核）**：

- **I1（119 containment，P0）— 闭合**：`tests/contract/test_driver_gate_batch_containment.py` 的 `DECLARED_GUARD_UPDATES` 含 dated 条目 `2026-12-21 Feature 134 T074 / C-56 (FR-033): re-pin PINNED_H2_SECTIONS adds "Delegation Declaration" before "Wrap-up"; assertions unchanged; disclosed in 16db5b20e and review-repair-r1`；`test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline` 通过（定向运行不在失败名单）；本评审独立核对 7 个 guard suite 对 `1d6a6a8e9`：4 个逐字节相等，2 个为 133 既有声明条目（untouched），1 个为 134 新声明条目。同模块仅 `test_b` / `test_c` 失败——两者是冻结基线既有名（`baseline-failed.txt:86-87`）。
- **I2（131 integration-owner，P0）— 闭合**：`tests/contract/test_structure_review_owner.py` 含 `DECLARED_INTEGRATION_OWNER_UPDATES`（仅 `shared/definitions/subagent-definitions.md`，附 dated 说明）与 `_assert_declared_integration_update`（原基线行按序为子序列、恰 1 行非空前缀 `Bounded allowance (A-08):`、至多 1 空白行、source/mirror 逐字节相等、未用键断言）；本评审独立核对其余 8 个 integration owner 与 `scripts/python/concurrency-check.py`（源+镜像共 20 路径）逐字节等于 `c2e22442c`，仅 `subagent-definitions.md`（源+镜像）变化；模块在定向运行中全绿。
- **I3（131 shared-tree token，P0）— 闭合**：`shared/definitions/skill-delegation-definitions.md:253` 写域段已无 `single-writer` 字面量（用 `单写者` 等价表述并指向 `subagent-definitions.md` § Dispatch-Time Governance Obligation）；本评审独立扫描 5 个 touched shared 文件与 20 个 `SECOND_DECLARATION_TOKENS`：0 命中；镜像 `cmp` rc 0；`test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets` 通过；`findings` 侧 `scan-confirmation-gates` 词面规避后 count=30 / violations 0（`test_c406` 于 r3 全量转绿）。

**三判读**：**正确性**——FR-002…FR-032 的语义、形态、输入/输出、递归、声明面、检查器 CLI/退出码/零写盘/七类 finding（含 case-insensitive 多候选 failure）、后处理归属与接线面在 delta 中均可指认并被 31/31 新守卫与重钉/声明式守卫绿住；红先捕获 31 failed 全 missing-subject；smoke 12 passed rc 0；FR-033 的「全量套件零新增失败」由 r3 全量读数（`comm -13` 空）与定向 50 模块复测共同支撑。**范围**——156 文件 = EAS 58（规格子树外）+ 规格子树 79 + 阶段 wrap-up 记录 17 + declared existing-guard updates 2；无新机制/服务/命令/依赖；镜像 22 对逐字节一致；scope closure 当前树重算 violation 0。**回归**——定向 50 模块 40 failed / 650 passed + 1 serial passed（rc 1），`comm -13` 恰 0 条新失败；40 个失败名全 ∈ `baseline-failed.txt` 286 名内（含 `test_driver_gate_batch_containment.py` 2 名、`test_sdd_loop_driver_skill.py` 2 名等）；r3 全量 285 failed 全 ∈ 基线且 `comm -13` 空；全量套件未在本评审重跑（closure 槽位归驱动；三次 out-of-slot-exception r1/r2/r3 读数由 review-repair 记录于 `implement.jsonl` seq 4/5/6，本轮读取并复核其证据与差集）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Ready for Review`（迁移后；迁移前读数为 `Implemented`，两载体当时一致） | `closure-acceptance-check.py` 读数（`review-r2-arc.json` / `review-arc-postmigration.json`） |
| `final_path` record, copied verbatim (7/7) | pass **6** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **6** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/134-skill-delegation --repo . --json-out .specify/specs/134-skill-delegation/test-evidence/review-r2-arc.json`（迁移前）与 `--json-out .specify/specs/134-skill-delegation/test-evidence/review-arc-postmigration.json`（迁移后），两次均退出 0，record 相同 |
| Comparison verdict | `agree`（迁移前：`accept` vs `Implemented`；迁移后：`accept` vs `Ready for Review`） | 检查器 `verdict=accept` 与 claim 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none（ARC 自身不拒绝；迁移条件四真） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：两次读数 `completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 91 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`；`claimed_status` 迁移前 `Implemented`、迁移后 `Ready for Review`。`final` 路径 6 条 = SC-001…SC-006（全 `pass`）；SC-007/SC-008/SC-009 为 supporting `pass`、SC-010 为 supporting `partial`（带五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无 open/deferred 任务行（91 `[x]` / 0 open / 0 deferred；无 `[~]`）**成立**；(b) 评审两记录与阶段证据已产出（本文件 + `code-review.md` + `test-evidence/review-r2-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目（blocking 0，`gate=allow`；`not-evaluated` 非结论按 owner 规则披露且不阻断）**成立**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（6/6 `pass`，无需 waive）**成立**。四条件全真且 ARC `accept`/`agree` → 按 brief **迁移 executed**：同趟把两载体 `Implemented → Ready for Review` 翻转为 `Ready for Review`（`.specify/features.md` 134 行 + `.specify/features/134-skill-delegation.md`，`Total Features` 保持 127），并复跑 ARC 得 `review-arc-postmigration.json`（`claimed=Ready for Review` → `agree`）。迁移前阻断项（round 1 的 3 条新失败 / A1 / A2）均已闭合，无残留阻断。

## 3. Findings（Process segment — problems & improvement targets）

> Round 2 过程段复评：round 1 的 F1–F5 逐条再裁定（均仍为框架侧开放项，本特性侧可闭合者已由 review-repair 闭合）；新增 F6、F7 两条来自修复回环的真实过程摩擦。过程段 P0 = 0（无 P0 验证义务）。

### F1 — `pre-analyze-check.py` 无 `checklist` 阶段域，checklist 阶段没有确定性门（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/134-skill-delegation/test-evidence/checklist-gates.txt:71-79`；`.specify/specs/134-skill-delegation/checkpoints/05-checklist.md:14`；引擎 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage {requirements,plan,tasks}`）
- **Evidence** (verbatim quote):

  ```
  ## 3. pre-analyze-check stage domain (tool-coverage reading; not an artifact failure)
  $ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage checklist
  usage: pre-analyze-check.py [-h] --spec-dir SPEC_DIR
                              [--stage {requirements,plan,tasks}] [--repo REPO]
                              [--strict] [--waive CHECK:REL_PATH:LINE]
                              [--triple-structure] [--json-out JSON_OUT]
  pre-analyze-check.py: error: argument --stage: invalid choice: 'checklist' (choose from 'requirements', 'plan', 'tasks')
  exit=2
  ```

- **Why it's a problem**: the checklist stage is part of the fixed chain, yet the deterministic pre-analyze gate has no checklist domain (still true in round 2: the same command exits 2), so U4 must accept a usage error as "tool coverage" — one of six stages has no deterministic gate.
- **Proposed fix**: add a `checklist` stage domain to `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` (checklist artifact presence + structure/readings), or declare the missing domain explicitly as not-applicable in `references/stage-prompts.md` and the U4 checklist.

### F2 — 无人值守派发不向 `run-determination.py` 注入源参数，四轴恒 `not_evaluated`（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/session/20261221T112137Z-run-determination-speckit-review-r20261221t112200z-134b.md:9`（round 2 记录；同型覆盖本线各阶段记录）；引擎 `.specify/scripts/python/run-determination.py`；派发骨架 `skills/external/sdd-loop-driver/references/stage-prompts.md` 与 `skills/external/sdd-loop-driver/scripts/stage-runner.sh`
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.review run=r20261221T112200Z-134b token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: every wrap-up record on this line records all four axes `not_evaluated` because the dispatch payload carries no session/token/elapsed/declared-check source args (same as 129 F6 / 132 / 133; reproduced in round-2 wrap-up records), so the improve-flow sensor receives no signal from any stage.
- **Proposed fix**: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` wrap-up skeleton: pass the stream-json session file / event rows and elapsed ms into `run-determination.py --session-file/--session-rows/--elapsed-ms/--declared-check` (or have the runner write them into the stage evidence for the wrap-up call).

### F3 — `targeted-set-v1` 的模块 stem 腿对 docs/evidence 变更集退化（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`（TB-05 owner `contracts/test-budget.md`）；round-1 读数 `.specify/specs/134-skill-delegation/test-evidence/review-selection.txt:16-19`；本轮读数 `test-evidence/review-r2-selection.txt:7-19`
- **Evidence** (verbatim quotes):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串匹配，不做模糊匹配）。
  ```

  ```
  - rule (a) changed-path coverage: 94 files — the post-review-head change set is docs/evidence only and its module stems (verification, code-review, u4-rerun, ...) are generic words matching a broad slice of the corpus; the literal stem leg degenerates for evidence/documentation paths (same observation as 123/129/133)
  - literal union: 123 files
  ```

  ```
  # round-2 capture (clean tree at stage_base): literal union 47 files; the 3 range-changed test modules
  # tests/contract/test_sdd_house_keeping_skill.py, tests/contract/test_sdd_project_setup_skill.py,
  # tests/contract/test_structure_review_owner.py are not in the literal union and are appended by hand.
  ```

- **Why it's a problem**: the fixed selector's module-stem leg is unstable across stage states — with a docs/evidence changed set it pulls ~94 unrelated files by generic stems (`verification`, `code-review`); with a clean tree it emits only rule (b) and misses changed test modules of the judged range that must be appended by hand (both round 1 and round 2 had to disclose a manual augmentation).
- **Proposed fix**: in TB-05 / `efficiency-model.md` §2.3, restrict the module-stem leg to executable/code suffixes (`.py`, `.sh`, ...) or drop documentation/evidence paths from it; keep the full-path substring leg for documentation cross-references; add a rule that changed test modules in the judged review range are appended deterministically rather than by hand.

### F4 — analyze 读域切分把 `plan.md` 与 feature 详情分开，跨域不一致在 R1/R2 结构性不可见（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/134-skill-delegation/checkpoints/03-plan.md:8`；`.specify/specs/134-skill-delegation/test-evidence/analyze/merged-report.md:305`（R1 读域声明，R2 同域）
- **Evidence** (verbatim quotes):

  ```
  - anomaly: 未发现异常（细小叙述不一致已记录：plan.md 25 Pass + 1 Partial (XIV) vs feature 详情“全 Pass”，留 analyze/review 审视）
  ```

  ```
  - **R1 域（三个文件级互斥读域）**: a1 = `requirements.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-21.md`、`.specify/features.md`（134 行）、`.specify/features/134-skill-delegation.md`；a2 = `plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`；a3 = `contracts/`、`tasks.md`、`coverage-baseline.txt`、`.specify/constitution.md`。首轮全量检测，无复用域。
  ```

- **Why it's a problem**: plan U3 explicitly deferred the plan-vs-feature-detail discrepancy to analyze/review, but the analyze wave's file-disjoint read domains put `plan.md` in a2 and the feature detail in a1; neither worker could compare them, both rounds reported no issue, and the mismatch surfaced only at review (A3 in round 1).
- **Proposed fix**: in `skills/internal/analyze-artifacts` (or the driver's analyze wave rules), add a cross-domain reconciliation step for lifecycle carriers vs plan artifacts (registry row + feature detail checked against `plan.md` counts/status) or place them in the same read domain; carry forward open notes from the previous stage's checkpoint as mandatory checks.

### F5 — implement 收口的「零新增失败」读数是选择偏差的：定向/GATE-1 套件与 token-only sweep 漏掉按路径钉值的守卫（P1；本特性侧已闭合，框架指引仍开放）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/134-skill-delegation/plan.md:288`（round 1 曾仅列 6 文件，repair 后增补 F-17/F-18 为 8 文件）；`skills/internal/implement-feature/SKILL.md:201-225`（Test runs 段：只规定唯一入口与 `comm -13` 形式，未要求回归集由改动路径派生）；`templates/plan-template.md:194-200`（Fact Impact Sweep 指引只按 token 搜索）；round-1 读数 `test-evidence/review-new-failures.txt`
- **Evidence** (verbatim quotes):

  ```
  **Reading**: hits — `affected` 8 个测试文件：token 遍 6 个（F-7 四个 H2 钉值文件，F-8/F-9 两个 contract.yaml 键集/尾行文件）+ 2026-12-21 review-repair-r1 按缺陷发现补入的 2 个按路径/共享树字面量钉值的既有守卫（F-17 `tests/contract/test_driver_gate_batch_containment.py`、F-18 `tests/contract/test_structure_review_owner.py`）；其余命中为 `coincidental` 或零命中。
  ```

  ```
  **Test runs — the runner is the only entry**: every test execution in this skill MUST go through
  `.specify/scripts/bash/run-tests.sh` ... **Baseline captures names, not just counts**: record the
  baseline with `--names-out <spec-dir>/baseline-failed.txt` and re-run regression the same way, so
  zero-new-failures is proven by `comm -13 baseline current` instead of count archaeology.
  ```

  ```
  tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline
  tests/contract/test_structure_review_owner.py::test_integration_owners_and_concurrency_engine_are_byte_identical_to_baseline_at_both_trees
  tests/contract/test_structure_review_owner.py::test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets
  ```

- **Why it's a problem**: the implement close-out's regression suite was hand-picked (10-module GATE-1 + 20-module shipped guard set) while the Fact Impact Sweep searched wording tokens rather than "which existing tests pin this edited file/token"; two existing guards that pin the edited surfaces by path or shared-tree token were never run, three new failures escaped close-out, and SC-008 was recorded `pass` (round 1 blocked review + repair loop). The feature-side traceability is now closed (F-17/F-18 + C-56 + SC-010 declared class), but the framework guidance that would have prevented it is still missing.
- **Proposed fix**: make the implement close-out regression selection derived, not hand-picked: for every edited path add a deterministic search across `tests/` for file-path references and shared-tree literal pins, union those modules into the GATE-1 suite, and record the sweep output; extend the Fact Impact Sweep template/guidance (`templates/plan-template.md` / `skills/internal/create-plan/SKILL.md`) to require a path-reference pass in addition to token searches.

### F6 — 全局 scanner 计数被 owner 页普通散文命中：词面写作直接击穿无关特性钉值（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `scripts/python/scan-confirmation-gates.py`（计数模式）；`tests/contract/test_requirements_sc_scope_contract.py:342`（钉 `blocking confirmation gates: 30`）；round-1 repair 证据 `.specify/specs/134-skill-delegation/test-evidence/review-repair-r1-full.txt:6754-6755` 与 `review-repair-r1.md:45-47`
- **Evidence** (verbatim quotes):

  ```
  >       assert "blocking confirmation gates: 30" in scan.stdout, scan.stdout
  E       AssertionError: blocking confirmation gates: 31
  ```

  ```
  - Failure output (`review-repair-r1-full.txt`): `AssertionError: blocking confirmation gates: 31` (destructive 23, governance_kept 7, reversible 1) vs pinned `blocking confirmation gates: 30` (`tests/contract/test_requirements_sc_scope_contract.py:342`).
  ```

- **Why it's a problem**: a normal owner-page boundary table row naming `Confirmation gates` (and one later boundary sentence) raised the scanner's blocking count from 30 to 31, failing an unrelated feature's pinned count and forcing a repair stage plus a full out-of-slot suite rerun just to reword prose; documentation prose is coupled to a global textual count with no distinction between gate definitions and mentions.
- **Proposed fix**: in `scripts/python/scan-confirmation-gates.py`, count only gate definitions (or scope the scan to the gate owner page's definition surface) so documentation mentions do not change the count; alternatively pin `violations == 0` instead of a raw mention total in `tests/contract/test_requirements_sc_scope_contract.py`. The round-2 owner page already uses the neutralized wording (`Confirmation-gate policy` / `Confirmation-gate discipline unchanged.`, scanner 30, violations 0).

### F7 — 无关单元测试的墙钟跨秒偶发使「全量零新增失败」声明暴露于外部抖动（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `tests/unit/test_status_digest_unit.py::test_c43_two_renders_over_one_registry_are_byte_identical`；`scripts/python/status-digest.py`；round-2 repair 证据 `.specify/specs/134-skill-delegation/test-evidence/review-repair-r2-full.txt:8273-8280`、`review-repair-r3-status-digest-unit.txt`
- **Evidence** (verbatim quotes):

  ```
  E         {'all_entries': [{'age': '1089h02m', 'age_seconds': 3920526, ...}, ...]} !=
            {'all_entries': [{'age': '1089h02m', 'age_seconds': 3920527, ...}, ...]}
  ```

  ```
  r2 anomaly — `test_c43_two_renders_over_one_registry_are_byte_identical` (unrelated wall-clock flake; r3 clean)
  - Failure output (`review-repair-r2-full.txt`): two consecutive status-digest renders over the same fixture registry differ only by one second in `age_seconds` (`3920526` vs `3920527`); ...
  - Relatedness: `scripts/python/status-digest.py` and `tests/unit/test_status_digest_unit.py` are zero-diff vs feature base ...
  - Evidence: single-module rerun `... tests/unit/test_status_digest_unit.py` -> `29 passed in 6.30s`, rc 0 ...
  ```

- **Why it's a problem**: SC-008's claim is a full-suite zero-new-failure reading against a frozen name baseline; a wall-clock boundary flake in an untouched unit test turned r2's full-suite reading into a "new failure", forcing ANOMALY stop, an extra repair stage and a third out-of-slot full-suite run (each ~110 s) for a feature that never touched `status-digest.py` — the same flake would hit any future feature line claiming SC-008.
- **Proposed fix**: make `tests/unit/test_status_digest_unit.py` deterministic by injecting/freezing `now` (or add an injectable clock to `scripts/python/status-digest.py` and pass it in the test) so two renders can never straddle a second boundary; do not reclassify the failure as flaky.

## 4. What Worked — Preserve (Brief)

- Round 1 的 blocked 发现全部被 review-repair-r1/r2/r3 逐项关闭，且每轮全量读数与异常（`test_c406` 词面、`test_c43` 墙钟偶发）如实入账为 out-of-slot-exception（`implement.jsonl` seq 4/5/6），未静默重试或掩盖。
- 声明式 allowance 更新保持断言强度：119 `DECLARED_GUARD_UPDATES` 条目 dated 且带 clause/commit 指针与非平凡效果检查；131 `DECLARED_INTEGRATION_OWNER_UPDATES` 仅允许单行前缀增量并强制镜像一致；其余 guard suite 与 integration owner 仍逐字节锁死。
- SC-008 从「值句声称全量、note 承认未跑」改为三次真实全量读数（r3 clean：`comm -13` 空、285/286 失败名、一条基线转绿），且证据文件、sha256 与失败名单差集可独立复算。
- 范围闭合与 SC-010 五字段梯按当前树重算（241 → 本轮 270；allowed-delta-outside 恒 3 且均 driver/framework 产物；feature-authored violation 0；supporting `partial` 如实保留），未伪装字面空差。
- 检查器归一化 case-rule 修复有独立夹具复现（`Alpha`/`alpha` + `ALPHA` → verdict=fail exit 1），且 zero-write/determinism 与 fact-only 读取守卫仍绿。
- 四段 + ARC 组合在 round 2 仍按固定顺序独立判读；代码段 `not-evaluated` 非结论按 owner 规则披露于两载体且不阻断，迁移四条件与迁移后 ARC 复跑均留证。

## 5. spec-kit / SDD Improvement Recommendations

### 5.3 Automation / Script Improvements

- **pre-analyze 补 checklist 阶段域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage` choices）。Change: 增加 `checklist` 域（清单产物存在性与结构/读数）或把缺失域显式记为 not-applicable。Source: F1。Expected impact: 六阶段之一不再只有 usage exit 2 的工具覆盖读数。
- **run-determination 源参数由 stage-runner 注入** — Target: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` 的 wrap-up 调用骨架。Change: 把 stream-json 会话文件、事件行数与 elapsed ms 传入 `run-determination.py`（`--session-file/--session-rows/--elapsed-ms/--declared-check`）。Source: F2。Expected impact: 四轴不再恒 `not_evaluated`，improve-flow 传感器有信号。
- **confirmation-gate scanner 计数与文档散文解耦** — Target: `scripts/python/scan-confirmation-gates.py` + `tests/contract/test_requirements_sc_scope_contract.py:342`。Change: 只计 gate 定义（或将扫描面限定在 gate owner 的定义段），钉 `violations == 0` 而非原始提及总数。Source: F6。Expected impact: owner 页正常写作不再击穿无关特性的钉值计数、不触发额外修复与全量重跑。

### 5.4 Workflow Improvements

- **收口回归集由改动路径派生，Fact Impact Sweep 加路径引用遍** — Target: `skills/internal/implement-feature/SKILL.md` § Test runs、`templates/plan-template.md` § Fact Impact Sweep guidance、`skills/internal/create-plan/SKILL.md`。Change: 对每个被编辑路径在 `tests/` 做固定字符串路径引用搜索并把命中的守卫模块并入 GATE-1 相关套件；sweep 记录同时给出 token 遍与路径遍结果。Source: F5。Expected impact: 按路径/共享树字面量钉值的既有守卫不再漏跑（134 的 3 条新失败可在 close-out 前被抓到）。
- **targeted-set-v1 stem 腿限定可执行后缀 + 评审区间改动测试模块确定性追加** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md:112` 与 TB-05 owner `contracts/test-budget.md`。Change: 模块 stem 匹配仅对可执行/代码后缀启用（`.py` / `.sh` / …），`.md` 与证据路径只走全路径子串腿；把「评审区间改动测试模块追加」写成规则而非手工披露。Source: F3。Expected impact: 含文档/证据的评审阶段不再被 `verification`/`code-review` 等通用 stem 拉入上百无关模块，也不依赖手工追加。
- **analyze 读域补跨域对账** — Target: `skills/internal/analyze-artifacts/SKILL.md`（以及驱动 analyze 波派发骨架）。Change: 在归并步或读域声明里增加 lifecycle 载体（注册表行 + feature 详情）对 `plan.md` 读数/状态的跨域对账项，或把它们放入同一读域；上一阶段 checkpoint 明示「留 analyze/review 审视」的事项列为必查。Source: F4。Expected impact: 跨制品叙述矛盾不再对两轮 analyze 结构性不可见。
- **status-digest 墙钟边界测试确定化** — Target: `tests/unit/test_status_digest_unit.py` / `scripts/python/status-digest.py`。Change: 注入或冻结 `now`（给 `status-digest.py` 加可注入时钟并在测试传入），使连续两次渲染不跨秒。Source: F7。Expected impact: 全量零新增失败读数不再被无关测试的墙钟偶发打断（不浪费槽外全量重跑与修复阶段）。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | 收口回归集按改动路径派生 + Fact Impact Sweep 加路径引用遍 | `skills/internal/implement-feature/SKILL.md`、`templates/plan-template.md`、`create-plan` | F5（本特性侧已由 F-17/F-18 闭合） |
| P2 | targeted-set-v1 stem 腿限定可执行后缀 + 区间改动测试模块确定性追加 | `skills/external/sdd-loop-driver/references/efficiency-model.md:112`、`contracts/test-budget.md` | F3 |
| P2 | analyze 读域补跨域对账 | `skills/internal/analyze-artifacts/SKILL.md` + analyze 波派发骨架 | F4 |
| P2 | confirmation-gate scanner 计数与文档散文解耦（或改钉 violations） | `scripts/python/scan-confirmation-gates.py`、`tests/contract/test_requirements_sc_scope_contract.py:342` | F6 |
| P2 | status-digest 墙钟边界测试确定化（注入/freezing now） | `tests/unit/test_status_digest_unit.py`、`scripts/python/status-digest.py` | F7 |
| P2 | pre-analyze 补 checklist 阶段域；run-determination 源参数注入 | `pre-analyze-check.py`；`stage-runner.sh` + `references/stage-prompts.md` | F1、F2 |
| — | 代码段 1 suggestion（可选）：声明式 allowance 行钉所在小节/位置 | `tests/contract/test_structure_review_owner.py:340`、`tests/contract/test_driver_gate_batch_containment.py:84` | `code-review.md`（非阻断） |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125/129/131/132/133 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. （所有路径均以本报告 §0 记录的 worktree 根为基准；未推送提交以 `git show <sha>:<path>` 复原；round 1 原文已注明 `f49eac497` 可复原。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **no process-segment P0 findings were raised; the P0 independent-validation pass is vacuously satisfied.** The artifact and implementation segments raised zero open findings as well (round 1's A1/A2/I1–I3 were closed and re-verified by deterministic readings quoted in §2.2/§2.3; the code segment has its own six-level family and no blocking/important entries).

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
