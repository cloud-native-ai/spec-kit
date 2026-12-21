# SDD 评审报告：134-skill-delegation（Skill Delegation — 技能委派）

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=484e046de2581325aae035efd179e8950abf9da6`（short `484e046de`）；`REVIEW_HEAD=712c831ca451be495c4399b77ce168193be08df6`（short `712c831ca`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD`（状态脊 § U4 — implement；checkpoint 07）一致。其后的 `7b0ebad3c`（U4 `HARD_GATE_END_SHA` 重写为 close-out 提交）与 `68c2316f4`（U4 implement records：closure rerun / guard readings / checkpoint 07 / workspace signature）为 range 外推记录提交，比对固定于 REVIEW_HEAD。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 requirements→implement 各阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。
>
> **本评审结论：blocked（不通过）。** 制品段与实现段各存在 P0 发现；代码段 gate=deny（3 条 `blocking`，`blocking-unresolved`）；`Implemented → Ready for Review` 迁移 **refused**，两载体保持 `Implemented`。根因是评审定向集对照冻结基线发现 **3 条新增失败**（`comm -13` 非空），使 FR-033 / SC-008 的「全量套件零新增失败」声明不成立。详见 §2.2、§2.3、§3。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 134 / `134-skill-delegation` |
| Requirement Name | Skill Delegation（技能委派） |
| Related Feature | Feature 134 Skill Delegation（技能委派）（独立 Feature，clarify Q-01 resolved） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 712c831ca` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `134-skill-delegation` |
| Commit SHA | `712c831ca451be495c4399b77ce168193be08df6`（short `712c831ca`，REVIEW_HEAD）；评审运行时 HEAD 为 `68c2316f45606a89ae5f787b7f4722e7de485287`（其前 `7b0ebad3c` 与 `68c2316f4` 仅 U4 记录，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation` |
| Review Date | 2026-12-21 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x86_64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `712c831ca`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 464 | `.specify/specs/134-skill-delegation/requirements.md` | 34 FR / 10 SC（final 6 / supporting 4）/ 15 Shared Strings / 16 A / 6 RS / 6 EP / 11 Clarifications；`**Input**` 逐字 278 chars |
| plan.md | 566 | `.specify/specs/134-skill-delegation/plan.md` | 26 行 Constitution Check（25 Pass + 1 Partial XIV）/ Decision Tensions T-001…T-003 / EAS 69 / Mirror Obligations / FIS F-1…F-16 / EP-001…EP-006 / SC coverage 10 |
| research.md | 154 | `.specify/specs/134-skill-delegation/research.md` | M-01…M-10 实测 + R-01…R-12 裁决 |
| data-model.md | 215 | `.specify/specs/134-skill-delegation/data-model.md` | E-01…E-13 / I-01…I-14 / V-01…V-20 |
| contracts/ ×4 | 112 | `.specify/specs/134-skill-delegation/contracts/` | 60 条款 C-01…C-60（12 + 12 + 21 + 15），`md-bold-closed` |
| quickstart.md | 100 | `.specify/specs/134-skill-delegation/quickstart.md` | S-1 已执行基线 + S-2…S-11 计划场景（Premises + route (b)） |
| feature-ref.md | 139 | `.specify/specs/134-skill-delegation/feature-ref.md` | 交付根 23 / 镜像映射 / FR→条款 34 / SC→证据 10 / overlap 180 条裁决 |
| tasks.md | 518 | `.specify/specs/134-skill-delegation/tasks.md` | 91 任务行（全 `[x]`）/ 10 相位 / Tests Mode ON / GATE-1…6 / 60 条款 `[green:]` 认领 |
| verification.md | 119 | `.specify/specs/134-skill-delegation/verification.md` | 红跑五键块 / SC-001…SC-010 / 三键 smoke / GATE-1…6 / joint acceptance / HARD_GATE 两行 |
| checklists/ ×2 | 146 | `.specify/specs/134-skill-delegation/checklists/` | requirements.md（42）+ requirements-quality-2026-12-21.md（104；40 CHK / 12 类高风险面） |
| checkpoints/ 01–07 | 320 | `.specify/specs/134-skill-delegation/checkpoints/` | 7 份阶段 checkpoint（direction verdict 全 `on-track`） |
| notes/ ×3 | 305 | `.specify/specs/134-skill-delegation/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| test-evidence/ | — | `.specify/specs/134-skill-delegation/test-evidence/` | 阶段证据（guard/red-first/mutation/scope-closure/closure-verdict/analyze findings + merged-report 328 行）+ 本次评审证据（review-*） |
| shared/definitions/skill-delegation-definitions.md | 342 | `shared/definitions/skill-delegation-definitions.md` | 概念唯一 owner 页（+ `.specify/shared/` 镜像逐字节一致） |
| shared/declarations/facts/skill-delegation.yaml | 111 | `shared/declarations/facts/skill-delegation.yaml` | 唯一最小声明事实（5 statement keys） |
| scripts/python/skill-delegation-check.py | 780 | `scripts/python/skill-delegation-check.py` | 只读确定性检查器（`--action check`，0/1/2，零写盘） |
| 框架源/接入面编辑面 | — | `shared/definitions/{subagent-definitions,framework-map}.md` · `shared/declarations/contract.yaml` · `templates/{skills-template,skills}.md` · `scripts/bash/create-new-skill.sh` · `docs/reference/skills/specification.md` · 13 个 `skills/**` 文件 | 最小指针/append-only/8 技能声明回填；镜像由 `sync-mirrors.py` 生成 |
| 守卫模块 ×4 | 2234 | `tests/contract/test_skill_delegation_owner_contract.py`（699）· `tests/contract/test_skill_delegation_validator_contract.py`（753）· `tests/contract/test_skill_delegation_surfaces_contract.py`（441）· `tests/integration/test_skill_delegation_postprocessing.py`（341） | 4 新守卫模块（31 pinned functions） |
| 重钉守卫 ×6 | — | `tests/contract/{test_sdd_loop_driver_skill,test_non_regression_070,test_sdd_project_setup_skill,test_sdd_house_keeping_skill,test_declaration_facts,test_structure_review_declarations}.py` | 6 个既有钉值测试同趟重钉（仅加性） |
| 生命周期载体 ×2 | — | `.specify/features.md`（127 行）· `.specify/features/134-skill-delegation.md`（111） | 两载体状态一致 `Implemented`（本评审 blocked，迁移 refused，保持 `Implemented`） |
| 评审产物 | — | `.specify/specs/134-skill-delegation/review.md` · `code-review.md` · `test-evidence/review-*` | 本报告 + 代码段记录（receipt 108/105/3/0；gate deny；verdict blocked） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（34 FR / 10 SC / 15 STR after clarify / 16 A / 6 RS / 6 EP；固定身份手工 scaffold；`**Input**` 278 chars 逐字） | commits `5159733f6` / `07671eb8d`；checkpoint 01；`test-evidence/{verbatim-check,requirements-validator,flow-class-lookup,measurements-2026-12-21}.txt`；validator 0/0 | 是（设计内）：`create-new-requirements.sh` 未运行（branch/spec 预建，固定身份）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守；11 条裁决；Q-01/Q-03/Q-04 resolved，Q-02 留 plan；Shared Strings 10→15） | commits `31179914f` / `39cf600d9`；checkpoint 02；`test-evidence/{clarify-gates,clarify-binding-rescan,clarify-cross-skill-audit}.txt`；overlap clear | 否（披露：observer-w1 非阻塞，journal 35 行，终态收束归 U6） |
| 3 | plan 落盘（26 Constitution Check / 3 Decision Tensions / EAS 69 / Mirror Obligations / FIS F-1…F-16 / EP / Inherited Blockers；research / data-model / 4 契约 60 条款 / quickstart / feature-ref；两载体 Draft → Planned；同作者审计两席） | commits `896b3f05d` / `442e00050`；checkpoint 03；`test-evidence/{plan-gates,plan-audit,fact-impact-sweep,overlap-plan}.json/txt`；pre-analyze plan pass（0 error / 103 advisory） | 否（披露：固定身份未跑 plan setup 脚本；PLAN CONSTRAINT 于 U4 登记） |
| 4 | tasks 落盘（91 任务行 / 10 相位 / Tests Mode ON / 60 条款 `[green:]` 认领 / Plan-Derived Coverage 76 行 / coverage-baseline 787 行冻结） | commits `f664c9102` / `f087757dc`；checkpoint 04；`test-evidence/{tasks-gates,coverage-accounting}.txt`；validate-tasks PASS；account-clause-coverage ok | 否；Plan-Derived Coverage 76 = 69 EAS + 7 FIS hit entries（六个既有测试文件） |
| 5 | checklist（40 CHK / 12 类高风险面 / 40/40 追溯；既有 `checklists/requirements.md` 未改） | commits `af86ad034` / `0c70382a8`；checkpoint 05；`test-evidence/{checklist-gates,checklist-selfcheck,checklist-spec-readings}.txt` | 否；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子 → usage exit 2（F1） |
| 6 | analyze R1：3 只读 worker（a1/a2/a3）→ C0 / H7 / M21 / L17（45 条）；7 个 fresh-context 验证器 → confirm 7 / downgrade 0 / reject 0 → 门未过 → repair-r1 关闭 7/7 确认 HIGH（`9be09ff18`；另闭合 2 条 M）；E4 rebaseline `896b3f05d` → `9be09ff18` | `test-evidence/analyze/{a1,a2,a3}-findings.md`；verdict JSON ×7；`test-evidence/{repair-r1.md,repair-r1-gates.txt,repair-r1-plan-edits.txt}`；7 条 PLAN-EDIT 全 minor（audit declared） | 是（设计内回环）：repair-r1 触碰 3/3 声明域 → R2 全量复跑强制 |
| 7 | analyze R2 全量复跑（3 域）+ integrate：新增 C0 / H0 / M0 / L2；R1 7 条 confirmed HIGH carried 全 fixed；门 PASS；开放 M/L 38 条（residue 36 + R2 新 LOW 2）deferred 转 implement/review；merged-report 328 行 | `test-evidence/analyze/{r2-a1,r2-a2,r2-a3}-findings.md`、`merged-report.md`；checkpoint 06（`484e046de`）；`analyze.jsonl`（7 verifier rows + E3 docs-only） | 否；同作者检测门未触发后续 |
| 8 | implement pkg1：E2 全量基线一次性冻结（rc 1 / passed 11721 / failed 286，sha256 `7811f724…`）+ 4 新守卫模块 31 pinned functions + 红跑（rc 1 / 31 failed 全 missing-subject；无 import/fixture error）+ 4 证据 | commits `6168a02d9` / `67807007d` / `f2588fdcf`；`baseline-failed.txt`；`test-evidence/{e2-baseline-run,red-first-2026-12-21,baseline-failed-implement,guard-suite}.txt`；`notes/{red-first-evidence,pre-change-measurements}.md` | 否；前提漂移读数披露（captured `484e046de` vs task-row premise `5e2d87eb3`，无语义漂移） |
| 9 | implement pkg2–pkg4：owner 页 / US2 形态矩阵 / US3 输入输出 / US5 递归反嵌套（`subagent-definitions.md` additive + `run-agent` 同句） | commits `0dcc76bf5`、`d9df01eba`、`39d9fe6d2`、`c40bd795b`、`acfa8bfda`、`3195f8d93`、`6ea67ee32`；`test-evidence/{us1,us2,us3,us5}-guards.txt`、`anti-nesting-diff.txt` | 否；每包 fresh-context verifier pass |
| 10 | implement pkg5：checker / fact / contract 登记 / 框架-map / 模板/接入面指针 + 8 技能回填预置；首验 fail（pkg5-fix1 两夹具修复；pkg5-fix2 framework-map 行形状 + 降级标签）→ `verify-implement-pkg5-r2` pass（21/21）；披露 `create-new-skill.sh` `to_workspace_relative` 越界回退绝对路径 | commits `fa3f57dd0`、`a8c1cca27`、`c3625cd81`、`616967755`、`b1171dd70`、`e585f2096`、`644f7ae8f`；`test-evidence/{pkg5-fix1.md,pkg5-fix2.md,us4-guards.txt,integration-surfaces.txt}` | 是（设计内回环）：独立 verifier 抓出 3 项缺陷 → fix2 → 复验 pass |
| 11 | implement pkg6–pkg9：8 技能声明回填（11 边）；接入面 + 全量镜像同步（`--check` 零漂移）；后处理归属（引擎零改动）；落点审计 / 6 钉值重钉 / 变异演练两项 / 基线比较 | commits `bf0bf2da2`、`6d81ee2f5`、`46043b843`、`103d0eccd`、`75ccd8620`、`1053d4723`、`9d81e456d`、`5118b611c`、`16db5b20e`、`7c3981c9b`、`12c53dd65`；`test-evidence/{eight-skill-backfill,backfill-zero-findings,us4-mirrors,mirror-proof,client-neutrality,landing-closure,pinned-tests,guard-suite,mutation-drills,scope-closure}.txt` | 否；相关 10 文件套件 115 passed / 2 failed（均基线名，comm -13 空）；shipped guard 20 模块同读数 |
| 12 | implement pkg10 + close-out：verification.md SC 收口、smoke 三键、GATE-1…6 PASS、范围闭合、verbatim、非目标、quickstart S-2…S-11；候选树 C `9463ab0387…`（两载体 Planned）→ `closure-verdict.json` accept（final_path 6/6 pass；claimed Planned）→ close-out B `41302eddf2…`（payload + identity + 两载体 Implemented；`B^==C`） | commits `9463ab038`、`41302eddf`；`test-evidence/{smoke-2026-12-21,scope-closure,closure-verdict.json,stage-evidence-index.md,us7-lifecycle}.txt/md`；`notes/quickstart-run.md` | 否；披露 SC-010 supporting `partial`（字面 allowed-delta-outside=3 driver/framework 路径；132/133 先例；feature-authored violation 0）+ 主仓脏文件外部漂移 |
| 13 | implement integrate + U4：`closure-verdict-rerun.json` accept（claimed Implemented）；U4 detached 复跑 `u4-rerun.json` accept；`HARD_GATE_END_SHA` 重写为 B（`7b0ebad3c`）；U4 守卫读数 14 passed / 2 failed（均基线）；checkpoint 07 + workspace signature | commits `712c831ca`、`7b0ebad3c`、`68c2316f4`；`test-evidence/{closure-verdict-rerun.json,u4-rerun.json,u4-guard-reading.txt,implement.jsonl}`；wrap-up 记录 4 件 | 否；已知事实①核对：2 失败名在 `baseline-failed.txt:29-30` 内 |
| 14 | review（本次）：REVIEW_BASE `484e046de` → REVIEW_HEAD `712c831ca`；代码段 base/head explicit → triage=run（108 changed / 14 code paths）→ start → 10 notes → receipt（changed 108 / judged 105 / skipped 3 `generated` / gap 0）→ gate deny（blocking 3 / important 1 / suggestion 2 / nitpick 0 / question 0 / praise 4）→ capture skipped hat=framework；定向集 125 模块（literal 123 + 2 range changed test modules）→ 90 failed / 2612 passed / 1 skipped + 1 serial passed，`comm -13` = **3 条新失败**（`review-new-failures.txt`）；smoke 复跑 12 passed rc 0；mirror `--check` rc 0 + 22 cmp rc 0；ARC accept / agree（final_path 6/6）；四段结论：过程 pass / 制品 **blocked**（P0 ×1）/ 实现 **blocked**（P0 ×3）/ 代码 **blocked**（gate deny）→ 迁移 **refused**（`blocking-unresolved`），两载体保持 `Implemented` | 本文件；`code-review.md`；`test-evidence/{review-selection.txt,review-targeted.txt,review-targeted-failed-names.txt,review-new-failures.txt,review-smoke-run.txt,review-mirrors.txt,review-arc.json,review-receipt-output.txt,review.jsonl}` | 否（写面按 brief 枚举 `review.md` + `code-review.md` + `test-evidence/` + Wrap-up；因 blocked 未执行两载体迁移；定向集选择披露见 F3） |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 4 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 2 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 7 | Quality-of-life. Compounding gains across many specs. |

P0 = 制品段 1（A1）+ 实现段 3（I1–I3）；P1 = 过程段 1（F5）+ 制品段 1（A2）；P2 = 过程段 4（F1–F4）+ 制品段 3（A3–A5）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 3 / important 1 / suggestion 2 / nitpick 0 / question 0 / praise 4），不进入本表。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 5 |
| Workflow | 4 |
| Documentation | 4 |

（分类口径：Automation / Scripts = F1、F2、I1、I2、I3；Workflow = F3、F4、F5、A2；Documentation = A1、A3、A4、A5。）

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `484e046de2581325aae035efd179e8950abf9da6` | `git-delta-review.sh base --spec .specify/specs/134-skill-delegation --since 484e046de --head 712c831ca --json`（`base_source=explicit`） |
| Head commit | `712c831ca451be495c4399b77ce168193be08df6` | 派发表述的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `108` / `105` / `3` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `blocked` | 回执：`blocking_entries=3` → `verdict=blocked`；3 个机器生成的冻结名单/原始捕获以法定理由 `generated` 跳过，跳过不计覆盖信用；其余 105 个实质文档、证据与代码文件逐文件判读 |
| Gate verdict | `blocking-unresolved` | `report --summary --file .specify/specs/134-skill-delegation/code-review.md`：blocking 3 / important 1 / suggestion 2 / nitpick 0 / question 0 / praise 4；`gate=deny`，退出 1 |
| Reason, when one applies | 3 条 `blocking`：① `tests/contract/test_sdd_loop_driver_skill.py:56` 重钉击穿 Feature 119 containment 守卫；② `shared/definitions/subagent-definitions.md:197` additive 句击穿 Feature 131 byte-identity 守卫；③ `shared/definitions/skill-delegation-definitions.md:253` 的 `single-writer` 字面量击穿 Feature 131 shared-tree 二次声明扫描。三者在评审定向运行中均为**新增失败**（`review-new-failures.txt`），不在 286 名冻结基线内。3 个跳过文件全部为机器生成的冻结名单/原始捕获（`.specify/specs/134-skill-delegation/baseline-failed.txt`、`coverage-baseline.txt`、`test-evidence/e2-baseline-run.txt`）；`triage=run`（basis：108 changed files，14 条 code path）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`triage` 输出；`capture` 输出；`review-targeted.txt` |
| Uncommitted scope | 回执时点 7 个未提交路径（评审自身产物：`test-evidence/review-{arc.json,mirrors.txt,new-failures.txt,selection.txt,smoke-run.txt,targeted-failed-names.txt,targeted.txt}`；其后写出的 `review.jsonl` / `review.md` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=7`；同句在 `code-review.md` |
| Record | `.specify/specs/134-skill-delegation/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：3 条 `blocking`（上述 I1–I3 的代码面记录）、1 条 `important`（checker `_resolve_name_reference` 对同层大小写多候选返回首个而非按 skill-reference owner Case rule 判 failure；已用临时夹具复现）、2 条 `suggestion`（`create-new-skill.sh` 越界回退绝对路径缺注释/命名；surfaces 守卫条件正则过宽且与 C-47「精确声明」文本有细小出入）、4 条 `praise`（fact-only 读取 + AST 泄漏守卫 + 零写盘/确定性测试；A-08 additive 反嵌套修订；隔离 store 驱动既有引擎的逐单元记账守卫；七类 finding 红夹具与 (a)–(g) 排除夹具）。

`important` 逐条回应（本条记录为回应，非修改代码）：① `scripts/python/skill-delegation-check.py:366` 的 Case rule 偏差——**同意**，判为真实（但边缘）的归一化语义偏差，非当前仓库数据路径触发，列为后续修复项（`len(matches) > 1` 时返回 failure）。`suggestion` / `praise` 不阻断、无需回应。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 79 成员 = plan EAS 69 具名成员（11 standard-spec-stage + 46 feature-delivery + 10 pinned-test + 2 lifecycle-target）+ `requirements.md` + 2 份 checklist（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-21.md`）+ 7 份 checkpoint（`01-requirements`…`07-implement`） | `plan.md` § Expected Artifact Set（standard，69 成员；快照 `test-evidence/eas-snapshot-896b3f05d.txt`，`list_sha256 269f456e…dcb0` 本评审复算一致）+ § Project Structure + 阶段规则 |
| Coverage line | `79 / 79` — missing: none | 逐成员存在性（本评审实读复算；EAS 69/69 + 10 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `blocked` | 见下（A1 为 P0：验收诚实） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P0 | `.specify/specs/134-skill-delegation/verification.md` | 58（同段 57–59） | — | **A1 — 验收诚实**：`SC-008_status=pass` 且 `SC-008_value` 声称「全量套件相对冻结失败名基线 `comm -13` 为空」，但 `SC-008_note` 自认「full suite not re-run beyond frozen E2 baseline」，比较只在 10 文件相关套件与 shipped guard 20 模块上做过；本评审定向运行实测命名级 `comm -13` = **3 条新失败**（`review-new-failures.txt`：`test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline`、`test_structure_review_owner.py::test_integration_owners_and_concurrency_engine_are_byte_identical_to_baseline_at_both_trees`、`test_structure_review_owner.py::test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets`），状态声明与计数不符。修复：在完整/确定性套件上重新测量 SC-008 并把状态改为与读数相符的值（fail/partial + 3 名失败与修复指针），在 `comm -13` 归零前不得保持 `pass` |
| P1 | `.specify/specs/134-skill-delegation/plan.md` | 288（同节 F-5…F-16） | — | **A2 — 可追溯性 / 前提覆盖**：Fact Impact Sweep 的 `affected` 只列 6 个测试文件（F-7 四个 H2 钉值 + F-8/F-9 两个 contract.yaml 文件），漏掉按**文件路径/共享树字面量**钉住编辑面的两个既有守卫模块 `tests/contract/test_driver_gate_batch_containment.py`（`GUARD_SUITES` 钉 `test_sdd_loop_driver_skill.py` 逐字节）与 `tests/contract/test_structure_review_owner.py`（`INTEGRATION_OWNERS` 钉 `subagent-definitions.md` 逐字节；`SECOND_DECLARATION_TOKENS` 扫 shared/ 的 `single-writer`）；EAS pinned-test 成员与 C-56 也未含二者，导致 3 条新失败未被计划/任务预见。修复：把两个既有守卫纳入 Fact Impact Sweep affected 与 EAS/C-56（含其声明式更新或词面规避），并在 implement 变更集收口前重算 `comm -13` |
| P2 | `.specify/features/134-skill-delegation.md` | 46 | — | **A3 — 内部一致性**：设计 bundle 叙述写「`plan.md`（26 条 Constitution Check 全 Pass」与「Mirror Obligations 10 行」，而 `plan.md:76,90` 记 25 Pass + 1 Partial（XIV，Decision Tension T-002 / Complexity Tracking），`plan.md:268–280` 的 Mirror Obligations 表为 11 行（10 镜像行 + 1 no-mirror 行）；读者据详情文件会读到一个不存在的全绿计划门。修复：按 `plan.md` 实际读数改写两句（「25 Pass + 1 Partial (XIV, T-002)」「11 行（10 镜像 + 1 no-mirror）」） |
| P2 | `.specify/specs/134-skill-delegation/tasks.md` | 6（同行 30） | — | **A4 — 内部一致性**：头部仍写 `**Related Feature**: … — Status \`Planned\`（plan 阶段 Draft → Planned；tasks 阶段不改状态）` 且 `**DoD Status**: pending`，而 implement 已扣完 91 任务并同趟翻两载体 `Implemented`；且本评审新发现的 3 条失败使 DoD-7/DoD-9 的「comm -13 为空 / SC-001…SC-010 pass」不能读作已满足。修复：给 Status 行加 dated 历史限定或删除旧状态字样，并在回归关闭前如实保留/更新 DoD Status（含 void/未满足标注明细） |
| P2 | `.specify/specs/134-skill-delegation/requirements.md` | 425 | — | **A5 — 内部一致性 / 可追溯性**：Q-02 的 `**Disposition**` 仍为 `deferred — owner: /speckit.plan`，而 plan 已裁定 Q-02（新单用途只读检查器 + `--action check/--repo/--format` 0/1/2 + 最小声明事实；C-36/C-37/C-40）且 feature 详情与 checklist 已记 resolved；需求侧读者会读到一个早已关闭的待决项（analyze a1-F006 M 延后未闭合）。修复：将 Q-02 disposition 标为 `resolved` 并指针指向 plan 裁定/C-36…C-40（保留 clarify 时的历史措辞为 dated 记录） |

**五维读数**：**完备性** 79/79（EAS 69 成员全部存在且非空，`list_sha256` 复算一致；`requirements.md`、2 份 checklist、7 份 checkpoint 全部在位且非空；无未展开占位符残留）。**内部一致性**——FR→条款 34/34（`feature-ref.md` §4）、条款 C-01…C-60 各恰定义一次（`clause_extract` 12+12+21+15 = 60，`md-bold-closed`，且 tasks 的 60 个 `[green:]` 认领逐条对应、无重复；模板示例 `[green: contracts/<file>#<C-NN>]` 除外）、SC→证据 10/10（`verification.md` 的 `test-evidence/` 引用 10 条全部解析到存在文件）、两载体一致 `Implemented`、`Total Features` 127 且 134 数据行在位、OSOT 定义点计数 = 1（概念只在 `shared/definitions/skill-delegation-definitions.md`；机器读闭值只在 `shared/declarations/facts/skill-delegation.yaml` 5 statement keys；STR-001…STR-015 只在 requirements § Shared Strings 定义；检查器经 `declaration_reader` 读 fact 且 AST 守卫无内嵌字面量；引擎常量集 `ROLE_KEYWORDS` 仅角色关键字非事实值）；存在 A3/A4/A5 三条文本级不一致；A1（验收诚实 P0）与 A2（前提覆盖 P1）另列。**可追溯性**——34 FR 全部至少一条任务行引用，91 任务行全 `[x]`（open 0、deferred 0），10 SC 均有状态行与证据；A2 指出 sweep → EAS → tasks 链条漏两个既有钉值消费者的前提；A5 指出 Q-02 的 disposition 未回写。**依赖与前提**——plan 的 EP-001…EP-006 与 Inherited Blockers（10 条抽取行逐条 `not-applicable` + 零行读数）在位；RS-001…RS-006 有 `verification.md` joint acceptance 读数（RS-001…RS-003 pass、RS-004…RS-006 由 owner 指针/读数承载）；implement.jsonl 前提漂移（captured `484e046de` vs task-row premise `5e2d87eb3`）如实记录且 T001 重测。**验收诚实**——红跑五键块完整（label 含四守卫模块；exit 1；failing_count=31 与 31 个失败名一致；evidence 路径存在非空；无 import/syntax/fixture error）；smoke 三键恰一组且本评审复跑 12 passed rc 0；SC-001…SC-006（final）全 `pass` 且各有测量；SC-007/SC-009 `pass`；SC-010 supporting `partial` 带完整五字段阶梯（`blocked_at`/`reduced_measurement`/`reduced_measurement_run=yes`/`why_reduced_insufficient`/`unblock`）；**SC-008 的 `pass` 声明与实测 3 条新失败矛盾 → A1（P0）**。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `484e046de2581325aae035efd179e8950abf9da6` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `712c831ca451be495c4399b77ce168193be08df6` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（12 passed in 6.70s） | 本评审复跑：`test-evidence/review-smoke-run.txt`（rc 0） |
| Smoke evidence path | `.specify/specs/134-skill-delegation/test-evidence/smoke-2026-12-21.txt`（存在且非空，12 passed / exit 0） | `verification.md` § Smoke test record；本评审复跑证据另有 `review-smoke-run.txt` |
| Scope and regression verdict | **范围 pass / 回归 FAIL**：区间 108 文件 = EAS 60 + 规格子树 44 + wrap-up 记录 4（无允许集外路径；无新技能 61/61；无新命令 33/33；依赖清单未改；131 owner 未改；镜像 `sync-mirrors --check` rc 0 + 22 对 `cmp` rc 0）。回归：定向集 125 模块 90 failed / 2612 passed / 1 skipped + 1 serial passed（rc 1）；87 个失败名 ∈ 冻结基线 286 名，**3 个失败名为新增**（`review-new-failures.txt`，`comm -13` 3 行）→ FR-033「全量套件相对冻结失败名基线零新增失败」与 SC-008 均被违背 | `test-evidence/review-selection.txt`、`review-targeted.txt`、`review-targeted-failed-names.txt`（90 名）、`review-new-failures.txt`（3 名）、`review-smoke-run.txt`、`review-mirrors.txt`、`git diff --name-only 484e046de..712c831ca` |
| Segment verdict | `blocked` | 见下（I1–I3 为 P0 回归） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `tests/contract/test_sdd_loop_driver_skill.py` | 56（+`PINNED_H2_SECTIONS` 的 `"Delegation Declaration"` 行 59） | — | **I1 — 回归（新增失败）**：为 C-56 重钉该守卫文件后，Feature 119 的 containment 守卫 `tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline` 失败：`guard suite modified versus 1d6a6a8e9: tests/contract/test_sdd_loop_driver_skill.py`（`DECLARED_GUARD_UPDATES` 无 134 条目；133 先例为两条被改守卫加了 dated 声明）。该失败不在 286 名冻结基线内。修复：在同趟改动中为该重钉加入 dated `DECLARED_GUARD_UPDATES` 条目（引用 C-56 / 提交 `16db5b20e`），或撤销该编辑 |
| P0 | `shared/definitions/subagent-definitions.md` | 197（A-08 allowance 句） | — | **I2 — 回归（新增失败）**：A-08 允许的 additive 句使 Feature 131 守卫 `tests/contract/test_structure_review_owner.py::test_integration_owners_and_concurrency_engine_are_byte_identical_to_baseline_at_both_trees` 失败：`integration owner changed against the implement-entry baseline: shared/definitions/subagent-definitions.md (C-04)`；该失败不在冻结基线内。修复：更新该既有守卫对 `subagent-definitions.md` 的声明式基线/允许句（与 C-56 同形并记入 plan/tasks/sweep），或改由跨特性裁定收口 |
| P0 | `shared/definitions/skill-delegation-definitions.md` | 253 | — | **I3 — 回归（新增失败）**：写域段使用字面量 `single-writer`，命中 Feature 131 的 `SECOND_DECLARATION_TOKENS`（在 shared/ 全树扫描 131 owner/fact 之外的二次声明），使 `tests/contract/test_structure_review_owner.py::test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets` 失败：`second declaration ...: ['shared/definitions/skill-delegation-definitions.md: single-writer']`；该失败不在冻结基线内。修复：改写该句避免字面量（指向既有写域/串行化 owner，不复述 131 域词），并同步 `.specify/` 镜像 |

**三判读**：**正确性**——FR-002…FR-032 的语义、形态、输入/输出、递归、声明面、检查器 CLI/退出码/零写盘/七类 finding、后处理归属与接线面在 delta 中均可指认并被 31/31 新守卫与 6 重钉守卫绿住；红先捕获 31 failed 全 missing-subject；smoke 12 passed rc 0；但 FR-033 的「全量套件零新增失败」被 3 条新失败违背，且 SC-008 的 `pass` 声明因此不成立（A1）。**范围**——108 文件全部落 EAS ∪ 规格子树 ∪ 阶段 wrap-up 记录类（60 + 44 + 4）；无新机制/服务/命令/依赖；`create-new-skill.sh` 越界回退绝对路径为 C-46 临时目录守卫所需且已在 implement 披露；镜像 22 对逐字节一致。**回归**——定向 125 模块 90 failed / 2612 passed / 1 skipped + 1 serial passed，`comm -13` 恰 3 条新失败（I1–I3）；其余 87 条失败名全在 `baseline-failed.txt` 286 名内（含 `test_closure_hard_gate.py` 2 名、`test_sdd_loop_driver_skill.py` 2 名、`test_skill_reference_consumers.py` 1 名）；全量套件未跑（测试预算：closure 槽位归驱动），但已测得的 3 条新失败足以判定 FR-033 未满足。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（`.specify/features/134-skill-delegation.md` `**Status**` 与 `.specify/features.md` 134 行一致） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **6** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **6** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/134-skill-delegation --repo . --json-out .specify/specs/134-skill-delegation/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none（ARC 自身不拒绝） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 91 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`。`final` 路径 6 条 = SC-001…SC-006（全 `pass`）；SC-007/SC-008/SC-009 为 supporting `pass`、SC-010 为 supporting `partial`（带五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 open/deferred 任务行（91 `[x]` / 0 open / 0 deferred；无 `[~]`）**成立**；(b) 评审两记录与阶段证据已产出（本文件 + `code-review.md` + `test-evidence/review-*`）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目——**不成立（blocking 3，`gate=deny`）**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（6/6 `pass`，无需 waive）**成立**。条件 (c) 失败且四段结论不全为 PASS（制品段 blocked / 实现段 blocked / 代码段 blocked）→ 按无人值守 disposition 与派发 brief，**迁移 refused**，记 `blocking-unresolved`；两载体保持 `Implemented`（不翻转、不降级、不写 `## Latest Review` 条目，feature 详情/索引未触碰）；迁移后 ARC 不适用（`review-arc-postmigration.json` 不产出）。阻断项：(1) 3 条新增失败（I1–I3）及其对应的 3 条代码段 `blocking`；(2) 制品段 P0 A1（SC-008 状态与计数不符）；(3) 制品段 P1 A2（Fact Impact Sweep / EAS 漏钉住守卫）。解除路径：修复/更新三条守卫冲突与 owner 词面 → 重跑 GATE-1 与覆盖这两个守卫的定向集使 `comm -13` 归零 → 重测 SC-008/DoD 并刷新 verification/plan/tasks 叙述 → 重新评审。

## 3. Findings（Process segment — problems & improvement targets）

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

- **Why it's a problem**: the checklist stage is part of the fixed chain, yet the deterministic pre-analyze gate has no checklist domain, so every line records a usage exit 2 as "tool coverage" and U4 must accept a usage error as non-failure (same reading on 124/125/129/131/133) — one of six stages has no deterministic gate.
- **Proposed fix**: add a `checklist` stage domain to `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` (checklist artifact presence + structure/readings), or declare the missing domain explicitly as not-applicable in `references/stage-prompts.md` and the U4 checklist.

### F2 — 无人值守派发不向 `run-determination.py` 注入源参数，四轴恒 `not_evaluated`（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/session/20261221T103742Z-run-determination-speckit-implement-r20261221t070615z-134a.md:9`（同型覆盖本线各阶段记录）；引擎 `.specify/scripts/python/run-determination.py`；派发骨架 `skills/external/sdd-loop-driver/references/stage-prompts.md` 与 `skills/external/sdd-loop-driver/scripts/stage-runner.sh`
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.implement run=r20261221T070615z-134a token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: every wrap-up record on this line records all four axes `not_evaluated` because the dispatch payload carries no session/token/elapsed/declared-check source args (same as 129 F6 / 132 / 133); the improve-flow sensor receives no signal from any stage, so Run Determination degenerates to a placeholder on driver lines.
- **Proposed fix**: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` wrap-up skeleton: pass the stream-json session file / event rows and elapsed ms into `run-determination.py --session-file/--session-rows/--elapsed-ms/--declared-check` (or have the runner write them into the stage evidence for the wrap-up call).

### F3 — `targeted-set-v1` 的模块 stem 腿对 docs/evidence 变更集退化（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`（TB-05 owner `contracts/test-budget.md`）；本线读数 `.specify/specs/134-skill-delegation/test-evidence/review-selection.txt:16-22`
- **Evidence** (verbatim quotes):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

  ```
  - rule (a) changed-path coverage: 94 files — the post-review-head change set is docs/evidence only and its module stems (verification, code-review, u4-rerun, ...) are generic words matching a broad slice of the corpus; the literal stem leg degenerates for evidence/documentation paths (same observation as 123/129/133)
  - literal union: 123 files
  The review range 484e046de..712c831ca edits 10 test modules; 8 of them are already in the literal union and the remaining 2 (tests/contract/test_sdd_house_keeping_skill.py, tests/contract/test_sdd_project_setup_skill.py) are appended so every changed test module is covered by the run.
  ```

- **Why it's a problem**: with `stage_base=712c831ca` the changed set is six docs/evidence paths whose stems `verification` and `code-review` alone pull 94 of the 123 selected files, while the remaining two changed test modules of the judged range `484e046de..712c831ca` fall outside the literal output and had to be appended by hand; the fixed selector is not a faithful reading of a docs-carrying review stage and every review must re-justify the deviation (123 → 129/131 → 133 → 134).
- **Proposed fix**: restrict the module-stem leg to executable/code suffixes (`.py`, `.sh`, ...) or exclude `.md`/evidence paths from it in the TB-05 owner contract and its carrier tests; keep the full-path substring leg for documentation cross-references.

### F4 — analyze 读域切分把 `plan.md` 与 feature 详情分开，跨域不一致在 R1/R2 结构性不可见（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/134-skill-delegation/checkpoints/03-plan.md:8`；`.specify/specs/134-skill-delegation/test-evidence/analyze/merged-report.md:305`（R1 读域声明，R2 同域）；`.specify/specs/134-skill-delegation/test-evidence/analyze/merged-report.md:235`（计划面读数）
- **Evidence** (verbatim quotes):

  ```
  - anomaly: 未发现异常（细小叙述不一致已记录：plan.md 25 Pass + 1 Partial (XIV) vs feature 详情“全 Pass”，留 analyze/review 审视）
  ```

  ```
  - **R1 域（三个文件级互斥读域）**: a1 = `requirements.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-21.md`、`.specify/features.md`（134 行）、`.specify/features/134-skill-delegation.md`；a2 = `plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`；a3 = `contracts/`、`tasks.md`、`coverage-baseline.txt`、`.specify/constitution.md`。首轮全量检测，无复用域。
  ```

- **Why it's a problem**: plan U3 explicitly deferred the plan-vs-feature-detail discrepancy to analyze/review, but the analyze wave's file-disjoint read domains put `plan.md` in a2 and the feature detail in a1; neither worker could compare them, both rounds reported no issue, and the mismatch surfaced only at review (A3). Two full analyze rounds therefore did not clear a known cross-artifact discrepancy.
- **Proposed fix**: in `skills/internal/analyze-artifacts` (or the driver's analyze wave rules), add a cross-domain reconciliation step for lifecycle carriers vs plan artifacts (registry row + feature detail checked against `plan.md` counts/status) or place them in the same read domain; carry forward open notes from the previous stage's checkpoint as mandatory checks.

### F5 — implement 收口的「零新增失败」读数是选择偏差的：定向/GATE-1 套件与 token-only sweep 漏掉按路径钉值的守卫（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/134-skill-delegation/plan.md:288`（Fact Impact Sweep `affected` 仅 6 文件）；`.specify/specs/134-skill-delegation/verification.md:58-59`（SC-008 比较面）；`tests/contract/test_driver_gate_batch_containment.py:70-82`（`GUARD_SUITES` 包含 `tests/contract/test_sdd_loop_driver_skill.py`）；`tests/contract/test_structure_review_owner.py:49-68,124-142`（`INTEGRATION_OWNERS` 含 `subagent-definitions.md`；`SECOND_DECLARATION_TOKENS` 含 `single-writer`）；本评审读数 `.specify/specs/134-skill-delegation/test-evidence/review-new-failures.txt`
- **Evidence** (verbatim quotes):

  ```
  **Reading**: hits — `affected` 仅 6 个测试文件（F-7 四个 H2 钉值文件，F-8/F-9 两个 contract.yaml 键集/尾行文件）；其余命中为 `coincidental` 或零命中。`F-1…F-4` 显式零命中。
  ```

  ```
  SC-008_note=supporting path: full suite not re-run beyond frozen E2 baseline (targeted-set test budget); baseline comparison is name-level via comm -13 on the related guard suite and the shipped guard set; evidence ...
  ```

  ```
  GUARD_SUITES = (
      "tests/contract/test_sdd_loop_driver_skill.py",
      ...
  ```
  ```
  INTEGRATION_OWNERS = (
      "shared/definitions/subagent-definitions.md",
      ...
  ```
  ```
  SECOND_DECLARATION_TOKENS = (
      ...
      "single-writer",
      ...
  ```

  Review targeted run `comm -13` (3 new failures):
  ```
  tests/contract/test_driver_gate_batch_containment.py::test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline
  tests/contract/test_structure_review_owner.py::test_integration_owners_and_concurrency_engine_are_byte_identical_to_baseline_at_both_trees
  tests/contract/test_structure_review_owner.py::test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets
  ```

- **Why it's a problem**: the implement close-out's green regression reading compared only the 10-module GATE-1 suite and the 20-module shipped-guard set (both chosen by the feature author), while the Fact Impact Sweep searched wording tokens rather than "which existing tests pin this edited file/token". Two existing guards that pin the edited surfaces by path or shared-tree token (`test_driver_gate_batch_containment.py`, `test_structure_review_owner.py`) were never run or updated; three new failures therefore escaped close-out, SC-008 was recorded `pass`, and the slice entered review with a false zero-new-failure claim (cost: blocked review + rework).
- **Proposed fix**: make the implement close-out regression selection derived, not hand-picked: for every edited path add a deterministic search across `tests/` for file-path references and shared-tree literal pins, union those modules into the GATE-1 suite, and record the sweep output; extend the Fact Impact Sweep template/guidance to require a path-reference pass in addition to token searches.

## 4. What Worked — Preserve (Brief)

- 两阶段 analyze 回环（R1 检测 + 7 个 fresh-context 验证器 + repair-r1 → R2 全量复跑 + 确定性归并）把 7 条确认 HIGH 在 implement 前全部闭合（R2 new C/H=0），且 PLAN-EDIT minor 申报 + `audit-plan-changes` 可复算。
- 四个新守卫模块（31 个 pinned functions）红先捕获完整（31 failed 全 missing-subject，无 import/fixture 噪声），两次变异演练各转红后逐字节复原，`comm -13` 名字级基线读法本身可复算。
- 检查器把所有闭集值域只从 `declaration_reader.load_fact` 读取，配合 AST 字面量泄漏扫描、零写盘快照与字节一致输出断言；`owner-unavailable` / `declaration-absent` 降级标签清晰。
- 逐包 fresh-context 独立 verifier 抓住 pkg5 的三项真实缺陷（framework-map 行形状、降级标签）并驱动 fix1/fix2 闭合后重验 pass；A-08 反嵌套修订保持原三禁逐字并同步 `run-agent`。
- 记录式硬门（115）在 close-out 一次判清：payload `closure-verdict.json` accept / 身份 `CLOSURE_READING_COMMIT == B^` / 收口树复跑 `u4-rerun.json` accept / HARD_GATE 两行就位且 END 已重写为 B。
- SC-010 supporting `partial` 以五字段阶梯 + 范围闭合五要件如实披露 3 条 driver/framework 路径（同 132/133 先例），未伪装为字面空差。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **SC 状态必须由所声明的测量面产生** — Target: `templates/verification-log-template.md` 与 owner `shared/workflow/acceptance-hardening.md` § Verification Vocabulary。Change: 增加判定句：criterion 的值句若声称「全量套件/全部 X」，其 note 必须给出同一测量面的命令与输出；缩小比较面（如改为「相关守卫集」）时必须同步改写值句，否则该 `pass` 无效。Source: A1。Expected impact: 不再出现「值句称全量、note 承认只跑子集」的 `pass`（134 SC-008）。

### 5.3 Automation / Script Improvements

- **pre-analyze 补 checklist 阶段域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage` choices）。Change: 增加 `checklist` 域（清单产物存在性与结构/读数）或把缺失域显式记为 not-applicable。Source: F1。Expected impact: 六阶段之一不再只有 usage exit 2 的工具覆盖读数。
- **run-determination 源参数由 stage-runner 注入** — Target: `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` 的 wrap-up 调用骨架。Change: 把 stream-json 会话文件、事件行数与 elapsed ms 传入 `run-determination.py`（`--session-file/--session-rows/--elapsed-ms/--declared-check`）。Source: F2。Expected impact: 四轴不再恒 `not_evaluated`，improve-flow 传感器有信号。

### 5.4 Workflow Improvements

- **收口回归集由改动路径派生，Fact Impact Sweep 加路径引用遍** — Target: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs、`templates/plan-template.md` § Fact Impact Sweep guidance、`skills/internal/create-plan/SKILL.md`。Change: 对每个被编辑路径在 `tests/` 做固定字符串路径引用搜索并把命中的守卫模块并入 GATE-1 相关套件；sweep 记录同时给出 token 遍与路径遍结果。Source: F5、A2。Expected impact: 按路径/共享树字面量钉值的既有守卫不再漏跑（134 的 3 条新失败可在 close-out 前被抓到）。
- **targeted-set-v1 stem 腿限定可执行后缀** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md:112` 与 TB-05 owner `contracts/test-budget.md`。Change: 模块 stem 匹配仅对可执行/代码后缀启用（`.py` / `.sh` / …），`.md` 与证据路径只走全路径子串腿。Source: F3。Expected impact: 含文档/证据的评审阶段不再被 `verification`/`code-review` 等通用 stem 拉入上百无关模块。
- **analyze 读域补跨域对账** — Target: `skills/internal/analyze-artifacts/SKILL.md`（以及驱动 analyze 波派发骨架）。Change: 在归并步或读域声明里增加 lifecycle 载体（注册表行 + feature 详情）对 `plan.md` 读数/状态的跨域对账项，或把它们放入同一读域；上一阶段 checkpoint 明示「留 analyze/review 审视」的事项列为必查。Source: F4。Expected impact: 跨制品叙述矛盾不再对两轮 analyze 结构性不可见。

### 5.5 Documentation Improvements

- **修正 feature 详情 / tasks / requirements 三处残留叙述（follow-up 编辑；review 只读未改）** — Target: `.specify/features/134-skill-delegation.md:46`、`.specify/specs/134-skill-delegation/tasks.md:6,30`、`.specify/specs/134-skill-delegation/requirements.md:425`。Change: 分别按 A3/A4/A5 改写（Constitution Check 25 Pass + 1 Partial (XIV)、Mirror Obligations 11 行；Status/DoD Status 加 dated 限定或更新；Q-02 disposition 标 resolved 并指 plan 裁定）。Source: A3、A4、A5。Expected impact: 生命周期载体与 plan/plan 裁定不再自相矛盾。
- **修复三条新增失败与代码段 important（follow-up 变更；本次只读）** — Target: `tests/contract/test_sdd_loop_driver_skill.py` 对应 Feature 119 containment 声明表、`shared/definitions/subagent-definitions.md` 对应 Feature 131 守卫边界、`shared/definitions/skill-delegation-definitions.md:253` 词面 + 镜像、`scripts/python/skill-delegation-check.py:366` 归一化多候选。Change: 按 I1–I3 与代码段 `code-review.md` 的 3 blocking / 1 important 处置，然后重跑定向集确认 `comm -13` 为空。Source: I1、I2、I3、`code-review.md`。Expected impact: 回归归零、FR-033/SC-008 可诚实回到 pass。
- **重测并更新 SC-008 与 verification 读数** — Target: `.specify/specs/134-skill-delegation/verification.md:57-59`。Change: 在修复后按实际测量面重写 SC-008 值句与 note（或将状态改为 fail/partial 直至归零）。Source: A1。Expected impact: 验收记录与计数一致。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | 修复/声明三条守卫冲突（119 containment 声明、131 integration-owner 基线、131 shared-tree 词面）并重算 `comm -13` 归零 | `tests/contract/test_sdd_loop_driver_skill.py` / `shared/definitions/subagent-definitions.md` / `shared/definitions/skill-delegation-definitions.md` | I1、I2、I3（代码段 blocking ×3） |
| P0 | SC-008 状态与读数按真实测量面重写（不得在 `comm -13` 非空前保持 pass） | `.specify/specs/134-skill-delegation/verification.md:57-59` | A1 |
| P1 | 收口回归集按改动路径派生 + Fact Impact Sweep 加路径引用遍 | `skills/internal/implement-feature/SKILL.md`、`templates/plan-template.md`、`create-plan` | F5、A2 |
| P2 | 修正 feature 详情 / tasks / requirements 三处残留叙述 | `.specify/features/134-skill-delegation.md:46`、`tasks.md:6,30`、`requirements.md:425` | A3、A4、A5 |
| P2 | targeted-set-v1 stem 腿限定可执行后缀 | `skills/external/sdd-loop-driver/references/efficiency-model.md:112`、`contracts/test-budget.md` | F3 |
| P2 | analyze 读域补跨域对账 | `skills/internal/analyze-artifacts/SKILL.md` + analyze 波派发骨架 | F4 |
| P2 | pre-analyze 补 checklist 阶段域；run-determination 源参数注入 | `pre-analyze-check.py`；`stage-runner.sh` + `references/stage-prompts.md` | F1、F2 |
| P2 | 代码段 1 important + 2 suggestion 后续修（归一化多候选；脚手架回退注释；surfaces 条件正则） | `scripts/python/skill-delegation-check.py:366`、`scripts/bash/create-new-skill.sh:127`、`tests/contract/test_skill_delegation_surfaces_contract.py:30` | `code-review.md` |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125/129/131/132/133 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. （所有路径均以本报告 §0 记录的 worktree 根为基准；未推送提交以 `git show <sha>:<path>` 复原。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **no process-segment P0 findings were raised**, so the process-segment P0 independent-validation pass is vacuously satisfied; the report's four P0 findings (A1, I1–I3) belong to the artifact and implementation segments and are deterministic, reproducible readings rather than model judgement (A1: `review-new-failures.txt` vs `verification.md:58`; I1–I3: raw failure tracebacks in `review-targeted.txt`, failed-name diff in `review-new-failures.txt`, source lines cited above), each independently recomputed by this review run and, for I1–I3, independently cross-recorded as code-segment `blocking` entries.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

