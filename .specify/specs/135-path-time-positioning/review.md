# SDD 评审报告：135-path-time-positioning（Path-Time Positioning — 文件路径的时空定位）— round 2（复评）

> **评审区间（REVIEW INTERVAL，round 2）**：`REVIEW_BASE=ad0130a15034d2949841f56586e26082babadc83`（short `ad0130a15`）；`REVIEW_HEAD=a0c022f417e1bd03269173c3a126e5a65d2684bd`（short `a0c022f41`）。本报告的全部比对按该区间执行；区间覆盖 implement 收口与后续 U4 记录（至 `9aafbeed2`）、round 1 评审提交 `d7b6fb104`（评审区间 `ad0130a15..51c8012a`，结论 blocked），以及 review-repair-r1 的三个修复提交：`3f67b33a1`（5 个新回归测试 + 先红证据）、`d7bf8bde1`（引擎修复 + `.specify/` 镜像）、`a0c022f41`（stray 证据迁移 + `verification.md` / scope / 修复报告）。round 2 的 `review.md` 与 `code-review.md` 已按轮转规则先归档：round 1 报告副本存于 `.specify/specs/135-path-time-positioning/test-evidence/review-round1-archive.md`，round 1 代码段记录由 `git-delta-review.sh start` 轮转为 `.specify/specs/135-path-time-positioning/code-review-20261222T162539Z.md`；两份 round 1 原文另有 git 提交 `d7b6fb104` 永久可复原。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。四段检测/评审与独立修复行为复算由 4 个独立 fresh-context 只读子代理执行（过程、制品、实现+修复复验、代码），主评审执行体仅汇总落盘与运行确定性检查；本评审会话独立于 requirements→clarify→plan→tasks→checklist→analyze→implement→review-repair-r1 各阶段执行体（同作者检测门不触发）。
>
> **本评审结论：PASS（通过）。** 过程段 pass（P0 0 / P1 3 / P2 7，均为框架侧改进建议，不阻断本特性）；制品段 pass（期望集 87/87，无缺失成员；A1–A5 五条文本级 P2——A1–A4 round 1 仍在 + A5 新，非阻断）；实现段 pass（round 1 的 I1 P0 / I2 P1 / I3 P2 均经独立复算确认闭合；新增 1 条 P2 一致性观察；定向 set 新增失败 0（一次已知墙钟 flake 单跑 29 passed，重跑读数见 §2.3））；代码段 `not-evaluated` gate=`allow`（`blocking` 0 / `important` 1 / `suggestion` 2 / `question` 1 / `praise` 1；1 条 `important` 已逐条回应；回执跳过 19 个机器生成原件，跳过不计覆盖信用，非结论披露不阻断；见代码段记录）。ARC `accept`/`agree`（`final_path` pass 6/6，claimed `Implemented`）；`Implemented → Ready for Review` 四条件全真，迁移 executed（两载体同趟翻转）；迁移后 ARC 复跑 `claimed=Ready for Review` → `verdict=accept`/`agree`。详见 §2.1–§2.4 与 §3。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 135 / `135-path-time-positioning` |
| Requirement Name | Path-Time Positioning（文件路径的时空定位） |
| Related Feature | Feature 135 Path-Time Positioning（文件路径的时空定位）（独立 Feature；clarify Q-03 resolved，绑定保留） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains a0c022f417e1bd03269173c3a126e5a65d2684bd` 为空（提交未推送；SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `135-path-time-positioning` |
| Commit SHA | `a0c022f417e1bd03269173c3a126e5a65d2684bd`（short `a0c022f41`，REVIEW_HEAD；round 2 评审运行时 HEAD 即此，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/135-path-time-positioning` |
| Review Date | 2026-12-23 |
| Reviewer (Agent) | Qoder SDD review executor（round 2 组合执行四段 + ARC；四段检测/评审与独立修复复验由独立 fresh-context 只读子代理执行；独立于 requirements→implement→review-repair-r1 各阶段执行体） |
| Environment | Linux x86_64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `a0c022f41`（未推送）；`pyproject.toml` version `0.0.22` |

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
| tasks.md | 473 | `.specify/specs/135-path-time-positioning/tasks.md` | 90 任务行 T001–T090 全 `[x]`（0 open / 0 deferred）/ 9 相位 / Tests Mode ON / 62/62 条款 `[green:]` 认领 / Plan-Derived Coverage 80 行 / GATE-1…GATE-6；`**DoD Status**: pending` 文本残留（A1，P2） |
| verification.md | 141 | `.specify/specs/135-path-time-positioning/verification.md` | SC-001…SC-010（final SC-001…SC-006 全 `pass`；supporting SC-007…SC-009 `pass`、SC-010 `partial` + 完整五字段阶梯）/ smoke 三键 / Completion Gate GATE-1…GATE-6 / joint acceptance / HARD_GATE 两行 / Scope readings；`post_change_commit=ad3febdf5…` 已填实、SC-010 按 review-repair-r1 刷新（feature-authored violations 0；literal outside 3 driver/framework） |
| checklists/ ×2 | 146 | `.specify/specs/135-path-time-positioning/checklists/` | requirements.md（42）+ requirements-quality-2026-12-22.md（104；40 CHK / 12 类高风险面 / 40/40 追溯） |
| checkpoints/ 01–07 | 293 | `.specify/specs/135-path-time-positioning/checkpoints/` | 7 份阶段 checkpoint（direction audit 全 `on-track`） |
| notes/ ×3 | — | `.specify/specs/135-path-time-positioning/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| test-evidence/ | — | `.specify/specs/135-path-time-positioning/test-evidence/` | 阶段证据（guard/red-first/mutation/scope-closure/closure-verdict/analyze/implement.jsonl/u4-*）+ repair 证据（`review-repair-r1.md` / `-red.txt` / `-verify.txt` / `scope-closure-r1.txt` / `closure-post-repair-r1.json`）+ round 1 证据（`review-*`）+ round 1 报告归档 `review-round1-archive.md` + 本轮证据（`review-r2-*`、`review.jsonl`、`review-r2-arc*.json`） |
| shared/definitions/path-time-positioning-definitions.md | 209 | `shared/definitions/path-time-positioning-definitions.md` | 概念唯一 owner 页 11 章（+ `.specify/shared/` 镜像逐字节一致） |
| shared/declarations/facts/path-time-positioning.yaml | 56 | `shared/declarations/facts/path-time-positioning.yaml` | 唯一最小声明事实（7 statement 键；`contract.yaml` 121→122 append-only 登记；+ 镜像） |
| scripts/python/path-time-positioning.py | 1421 | `scripts/python/path-time-positioning.py` | 只读确定性引擎（`parse`/`format`/`resolve`/`check`；11 结果类别；退出码 0/1/2；零写盘离线；review-repair-r1 修复子目录 `--repo`/超长行号/代理码点与控件/tag 链/裸 `@`；+ `.specify/` 镜像逐字节一致） |
| 守卫模块 ×6 | 4800 | `tests/contract/test_path_time_positioning_{owner,grammar,engine,declarations,wiring}.py`、`tests/integration/test_path_time_positioning_init.py` | 6 新守卫模块 60 test functions（8+12+24+4+9+3）；engine 模块含 5 个 review-repair-r1 回归测试（子目录 `--repo`、5000 位 `#line`、代理码点/控件、malformed tag body、裸 `@`） |
| 重钉既有守卫 ×4 | — | `tests/contract/{test_declaration_facts,test_structure_review_declarations,test_skill_delegation_surfaces_contract,test_stage_class_wiring}.py` | C-59 同趟精确重钉（95 passed；断言未削弱） |
| 接线与镜像面 | — | `shared/definitions/framework-map.md`（+3 行）；3 shared workflows；3 command templates + 12 per-tool 副本；10 skills SKILL.md（+ `.specify/` 镜像） | 16 文件指针-only 接线；无新增 H2 / 无 Wrap-up 改动；agent 模板排除（C-54）；`sync-mirrors --check` rc 0、`regen-command-copies --check` rc 0 |
| 生命周期载体 ×2 | — | `.specify/features.md`（135 行）· `.specify/features/135-path-time-positioning.md` | 评审起点两载体一致 `Implemented`；本报告 PASS 后迁移 `Implemented → Ready for Review`（同趟）；`Total Features` 128 不变 |
| 评审产物 | — | `.specify/specs/135-path-time-positioning/review.md` · `code-review.md` · `code-review-20261222T162539Z.md` · `test-evidence/review-r2-*` · `test-evidence/review-round1-archive.md` | 本报告 + 本轮代码段记录（含轮转归档）+ 评审证据 |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file) | Deviation from prescribed flow? |
|---|--------------|--------------------------|---------------------------------|
| 1 | Line-setup observer instance | `024d3f71d`（2 个 observer 实例文件） | 否（disclosed driver/framework 产物，位于 SC-010 允许集之外） |
| 2 | requirements 落盘（430 行；validator ok；pre-analyze 0 error / 5 advisory） | `a2889d903` / close-out `23761e9ef`；checkpoint 01（`b598bbfe5`）；`test-evidence/{requirements-validator,pre-analyze,verbatim-check,measurements-2026-12-22}.txt` | 是（设计内）：`create-new-requirements.sh` 未运行（固定身份，同 131/132/134）；E3 `not-run-docs-only`；已披露 |
| 3 | clarify（Mode A，9 条裁决；461 行；`**Input**` 未改；无状态迁移） | `076a2b786` / `26afddc96`；checkpoint 02（`54083aa02`）；`test-evidence/{clarify-gates,clarify-binding-rescan,clarify-taxonomy-scan}.txt` | 是（披露）：无人值守批量 9 条超过交互式 5 问上限（沿用 134 先例）；observer-w1 非阻断；journal 未跟踪未触碰 |
| 4 | plan（`Draft → Planned` 两载体同趟；534 行；4 契约 62 条款；EAS 74） | `366986a26` / `7c821b40d` / `1e70322ec`；checkpoint 03（`fac9960e4`）；`test-evidence/{plan-gates,plan-audit,fact-impact-sweep,overlap-plan.json,eas-snapshot-366986a26.txt}` | 是（披露）：overlap-check decision=overlap（203）已按 §7.4 归属裁决；同作者审计 29 发现 / 28 修复；PLAN CONSTRAINT 于 U4 登记 |
| 5 | tasks attempt 1（90 任务；产物门 PASS） | `f5f5b9a7e`；`test-evidence/{tasks-gates,coverage-accounting,plan-derived-coverage}.txt` | **是（缺陷，已闭环）**：attempt 1 U4 判 INCOMPLETE — Wrap-up 记账缺失且未返回 `WRAPUP-DEFERRED`；根因为驱动派发提示词漏写 Wrap-up 行（F1，仍为框架 P1 改进项） |
| 6 | tasks retry attempt 2（仅补 Wrap-up 记录，不改 artifacts）+ checkpoint 04 | `aaf7998d5`；checkpoint 04（`9c55d1b94`）；`test-evidence/tasks.jsonl` | 是（有界重试 per U5 伪完成规则）；retry 后 U4 PASS |
| 7 | checklist（40 CHK / 104 行；validate-checklist ok 0/0） | `014956b5b` / `1184a8e32`；checkpoint 05（`2db73e55f`）；`test-evidence/checklist-gates.txt` | 是（工具覆盖读数）：`pre-analyze-check.py --stage checklist` exit 2 — 无 checklist 域（F4，仍为框架 P2 改进项） |
| 8 | analyze R1（C0/H7/M15/L7；7 verifier：6 confirm / 1 downgrade）+ repair-r1（6/6 confirmed HIGH 关闭；5 份 PLAN-EDIT 全 minor，`undeclared=false`；SC-010 增 glossary 类） | `ffc1b5f42` / `0a553e14b` / `af365be68`；`test-evidence/{analyze/a*-findings.md,repair-r1.md,repair-r1-plan-edits.txt,repair-r1-gates.txt}` | 是（设计内回环）：repair-r1 触碰 5 条 plan-owned 路径，全部 `PLAN-EDIT minor`；E4 rebaseline `ffc1b5f42` 已记录 |
| 9 | analyze R2 全量复跑（10 new：C0/H1/M6/L3；`a2-R2-F001` downgraded→MEDIUM；R2 new confirmed C/H=0；31 M/L deferred；门 PASS）+ 归并 + checkpoint 06 | `38aed4256` / `ad0130a15`；`test-evidence/analyze/merged-report.md`（363 行）；`test-evidence/analyze.jsonl`（8 verifier-dispatch + 1 E3） | 否（deferred M/L 已具名记录） |
| 10 | implement PKG-1：6 新守卫模块（55 red tests）、E2 全量基线 286 failed / 11755 passed（`baseline-failed.txt`，sha256 `7811f724…`）、`pkg1-fix1` 修正 43-hex 基线笔误 | `606662886` / `f97bb1c80` / `2869b2135`；`test-evidence/{e2-baseline-run,red-first-2026-12-22,baseline-failed-implement}.txt` | 是（有界 fix）：3 文件 malformed 43-hex，经 `pkg1-fix1` 修正 |
| 11 | implement PKG-2 US1/US2（owner 文档根基、事实登记、章节）+ `pkg2-fix1`（修两个守卫误报断言；requirements `loop-state.py` residue 披露不就地修） | `d8da57c9f` / `28286c497` / `4ab21941b` / `3a690eace`；`test-evidence/{pkg2-fix1.md,pkg2-fix1.txt,us1-*,us2-*}` | 是（有界 fix）；上游 residue 按 fast-fail 披露 |
| 12 | implement PKG-3 引擎/文法 + `pkg3-fix1`（4 个 fixture 缺陷；两证据文件误落 repo-root `test-evidence/`） | `ffdd34a94` / `3e9723045` / `d167718f9`；`test-evidence/{pkg3-engine-and-mirrors.txt}` | 是（有界 fix）：2 条 feature-authored 路径位于 SC-010 允许集外（disclosed partial；F3；review-repair-r1 已迁入 spec 子树） |
| 13 | implement PKG-4 US3 硬化/证据 | `2b378bb13` / `3093fd107` / `4e49781de`；`test-evidence/{us3-guards,us3-no-state,script-interface-check}.txt` | 否 |
| 14 | implement PKG-5 US4/US5 owner 章节/证据 | `7a3281b1e` / `d68a92e14` / `91c37634a`；`test-evidence/{us4-guards,us5-*}.txt` | 否 |
| 15 | implement PKG-6 framework-map + shared workflow + command templates/copies | `827cda51c` / `1133ee930` / `5fcbd63f6`；`test-evidence/{us6-framework-map,us6-shared-workflow-wiring,us6-command-copies}.txt` | 否 |
| 16 | implement PKG-7 10 skill 指针 + agent 面读数 | `aa8a9f1a7` / `35968433f`；`test-evidence/{us6-skill-wiring,us6-agent-face-reading}.txt` | 否 |
| 17 | implement PKG-8 carrier/mirror/owner 证据、4 重钉、2 变异演练 | `85c617be3` / `a66c086b3` / `5cf67cb92`；`test-evidence/{us6-guards-all,us6-pinned-repins,mutation-drill-owner,mutation-drill-fact,us6-mirrors-distribution}.txt` | 否 |
| 18 | implement PKG-9 quickstart/pins/zero-second-mechanism/smoke + `pkg9-fix1`（S-8 overlap rc 与 raw clause_extract rc 行修正） | `8613ebb3c` / `87c7df3c1` / `814a63fe8` / `f63d722db`；`notes/quickstart-run.md`；`test-evidence/{quickstart-run-raw.txt,smoke-2026-12-22.txt,pkg9-fix1.md}` | 是（有界 fix）：手抄读数漂移，经 `pkg9-fix1` 修正（F8） |
| 19 | implement PKG-10 T087–T090：docs-sync 评估、glossary 词条、scope closure、GATE-1…6、verification SC 收口 + close-out B（`Planned → Implemented`、`B^==C`、payload/identity） | `d0ce062ad`（C）/ `ad3febdf5`（B）；`test-evidence/{docs-sync-eval,glossary-proposal,scope-closure,gate1-run,closure-verdict.json,stage-evidence-index.md,us7-lifecycle.txt}` | 是（披露）：SC-010 supporting `partial`（当时 literal allowed-delta-outside 5 = 2 feature-authored + 3 driver/framework），five-field ladder；主仓脏文件 working-sha 外部漂移披露 |
| 20 | implement-integrate + U4：`closure-verdict-rerun.json` accept（claimed Implemented）；HARD_GATE 两行；U4 重写 END=B（`646dc1a8a`）并复跑 `u4-rerun.json` accept；`u4-guard-reading.txt` 14 passed / 2 failed（均在 286 冻结基线；new=0；但 rootdir 为主仓且 115 守卫不读 135 行 — F2/F5）；checkpoint 07 | `51c8012a0` / `646dc1a8a` / `9aafbeed2`；`test-evidence/{closure-verdict-rerun.json,u4-rerun.json,u4-guard-reading.txt,u4-guard-failed-names.txt,workspace-implement.json}` | 是（披露）：U4 guard 从主仓 root 执行；115 守卫硬编码 115 spec（F2/F5，框架 P1/P2） |
| 21 | review round 1（提交 `d7b6fb104`）：区间 `ad0130a15..51c8012a`；定向 85 模块 2019 passed / 64 failed 全 ∈ 286 基线；代码段 gate=deny（blocking 1 / important 3）；四段：过程 pass / 制品 pass / 实现 blocked（I1 P0 + I2 P1 + I3 P2）/ 代码 blocked；ARC accept/agree；迁移 refused（`blocking-unresolved`），两载体保持 `Implemented` | `git show d7b6fb104:.specify/specs/135-path-time-positioning/review.md`；归档 `test-evidence/review-round1-archive.md`；`code-review.md` 轮转归档 `code-review-20261222T162539Z.md` | 否（blocked 判定触发 review-repair-r1 回环） |
| 22 | review-repair-r1：①先红 `3f67b33a1`（+5 回归测试，红跑 5 failed / 55 passed，`review-repair-r1-red.txt`）；②修复 `d7bf8bde1`（引擎 + 镜像 52+/52- 行：`_open_repo` 根校验、`_resolve_anchor` 行号字符串比较、`_anchor_value_has_control` + 输出 backslashreplace、`_tag_chain_missing_object` OID 校验 + `_git_run` stdin/timeout、裸 `@` 拒绝）；③`a0c022f41`（`git mv` 迁 2 stray `pkg3-fix1.*` 入 spec 子树 R100；`verification.md` `post_change_commit` 填实 + SC-010/scope 刷新；`scope-closure-r1.txt`、`closure-post-repair-r1.json`、`review-repair-r1.md`；绿跑 6 守卫 60 passed、GATE-1 24 模块 698 passed / 2 failed 均基线、`comm -13` 空；镜像 rc 0） | `3f67b33a1` / `d7bf8bde1` / `a0c022f41`；`test-evidence/{review-repair-r1.md,review-repair-r1-red.txt,review-repair-r1-verify.txt,scope-closure-r1.txt,closure-post-repair-r1.json}` | 是（有界修复回环）：修复仅触碰引擎/镜像/测试/证据与 `verification.md` 可变读数；零触碰 requirements/plan-owned/tasks/两载体；无 push |
| 23 | review round 2（本次）：区间 `ad0130a15..a0c022f41`；代码段 explicit → triage=run（170 changed / 12 code paths）→ start（轮转 round 1 记录）→ notes → receipt（170 changed / 151 judged / 19 skipped `generated` / gap 0）→ report（gate=allow，blocking 0 / important 1 已逐条回应）→ capture（skipped hat=framework）；定向 66 模块（targeted-set-v1，stage_base=a0c022f41：literal 65 + 1 个 range-changed test module）首跑 41 failed / 940 passed（其中 40 ∈ 286 基线；1 条已知无关墙钟 flake `test_c43…`，单跑 29 passed rc 0）→ 重跑读数见 §2.3；smoke 24 passed rc 0；镜像 `--check` rc 0 + `cmp` rc 0；ARC 迁移前 accept/agree（6/6，claimed Implemented）→ 四条件全真 → 两载体 `Implemented → Ready for Review` executed → 迁移后 ARC accept/agree（claimed Ready for Review）；四段：过程 pass / 制品 pass / 实现 pass / 代码 not-evaluated gate=allow | 本文件；`code-review.md`；`test-evidence/review-r2-*`；`review-r2-arc.json` / `review-r2-arc-postmigration.json`；`review.jsonl` | 否；写面按 brief：`review.md` + `code-review.md`（含轮转归档）+ `test-evidence/` 新增评审证据与 round 1 归档 + Wrap-up 记账 + 两载体迁移；无 push；无既有脏文件越界 |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 3 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 13 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 1 |
| Command Prompt | 1 |
| Automation / Scripts | 5 |
| Workflow | 4 |
| Documentation | 5 |

计数口径：§3 过程段 F1–F11（P1×3 = F1/F2/F3；P2×7 = F4/F5/F6/F7/F8/F10/F11；F9 已闭环不计）+ §2.2 制品段 A1–A5（P2×5）+ §2.3 实现段 I4（P2×1；round 1 的 I1–I3 已闭合不计）。四段发现保持分列，不折算、不合并。分类口径：Template=F7；Command Prompt=F1；Automation / Scripts=F2、F4、F8、F10、I4；Workflow=F3、F5、F11、A1；Documentation=F6、A2、A3、A4、A5。代码段另用其自己的六级家族（blocking 0 / important 1 / suggestion 2 / nitpick 0 / question 1 / praise 1），不进入本表，也不与 P0/P1/P2 折算。

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad0130a15034d2949841f56586e26082babadc83` | `git-delta-review.sh base --spec .specify/specs/135-path-time-positioning --since ad0130a15034d2949841f56586e26082babadc83 --head a0c022f417e1bd03269173c3a126e5a65d2684bd --json`（`base_source=explicit`） |
| Head commit | `a0c022f417e1bd03269173c3a126e5a65d2684bd` | 派发表述的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `170` / `151` / `19` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算）；19 个机器生成的冻结名单/原始捕获以法定理由 `generated` 跳过（不计覆盖信用），其余 151 个实质文档、证据、代码与测试文件判读 |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`，但 `skipped_files=19` → 跳过不计覆盖信用（C-37），段裁决 `verdict=not-evaluated`（非结论披露，不阻断迁移） |
| Gate verdict | `allow` | `report --summary --file .specify/specs/135-path-time-positioning/code-review.md`：blocking 0 / important 1 / suggestion 2 / nitpick 0 / question 1 / praise 1；`gate=allow`，退出 0；1 条 `important` 已在下方逐条回应 |
| Reason, when one applies | `not-evaluated` 原因：19 个机器生成原件跳过（`generated`）、gap 0、无 `blocking` 条目；`triage=run`（basis：170 changed files，12 code paths）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`triage` / `capture` 输出；`test-evidence/review-r2-{base-triage,receipt-output,report-output,capture-output}.txt` |
| Uncommitted scope | 回执时点 19 个未提交路径（评审自身产物：`review.md`、`journal.md`、`test-evidence/review-round1-archive.md`、`test-evidence/review-r2-{arc.json,base-triage.txt,code-notes.txt,code-start.txt,mirrors.txt,new-failures.txt,new-failures-rerun.txt,selection-list.txt,selection.txt,smoke-run.txt,status-digest-rerun.txt,targeted.txt,targeted-failed-names.txt,targeted-rerun.txt,targeted-rerun-failed-names.txt,targeted-firstrun-new-failures.txt}`；其后写出的 `review-r2-{receipt-output,report-output,report-json,capture-output,wrapup}.txt`、`review.jsonl`、`review-r2-arc-postmigration.json` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=19`；同句在 `code-review.md` |
| Record | `.specify/specs/135-path-time-positioning/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `.specify/specs/135-path-time-positioning/code-review-20261222T162539Z.md` | `review-r2-code-start.txt`：`start` 轮转 round 1 记录；round 1 评审报告副本另存 `test-evidence/review-round1-archive.md` |

代码段发现正文在 `code-review.md`：`blocking` 0 条；`important` 1 条（`scripts/python/path-time-positioning.py:626` `_parsed_from_structured` 未调用 `_anchor_value_has_control`，结构化 `resolve` 接受含控制字符的锚点值——独立复现：blob 含 `# a<TAB>b` 时，同一 `{"kind":"heading","value":"a\tb"}` 载荷给 `format` 返回 `invalid-locator` / `invalid canonical anchor` exit 1，给 `resolve --structured` 返回 `resolved` exit 0；NUL/换行值落到 `anchor-unresolvable`）；`suggestion` 2 条（`_write_stdout` 无 `.buffer` 回退分支 `decode("ascii")` 对合法非 ASCII 文本抛 `UnicodeDecodeError`；`_check_path_safety` 先判尾斜杠后排空段，与 C-18 固定顺序相反，`a//` 报 `trailing slash` 而非 `empty path segment`）；`question` 1 条（heading 用 `splitlines()` 而 line/symbol 按 LF 计数，`\r` 分隔的 blob 下 `#heading=CRHead` 的 `line` 与 `#line` 不一致，待确认是否沿用 pin-audit 文本行约定并加文档/测试）；`praise` 1 条（5 个新回归测试使用真实 Git 夹具与精确类别/消息/退出断言；`_open_repo` 根校验、字符串行号比较、小写 hex tag 目标校验为扎实修复）。

**`important` 逐条回应（1 条，canonical state machine § `important` 不阻断但须逐条回应）**：`scripts/python/path-time-positioning.py:626` 结构化 `resolve` 控制字符锚点 —— **同意**（理由：独立复现成立；`_parse_locator` 与 `_format_structured` 已拒绝控制字符锚点，`_parsed_from_structured` 遗漏，导致同一锚点在不同动作下语义不一致；NUL/换行/surrogate 走 `anchor-unresolvable` 尚属安全失败，但可匹配的 TAB 控件值会 `resolved`）。建议修复：在 `_parsed_from_structured` 构造 anchor 前调用 `_anchor_value_has_control(value)` 并抛 `LocatorFailure("invalid-locator", MSG_INVALID_CANONICAL_ANCHOR)`，同时把 `tests/contract/test_path_time_positioning_engine.py:2036-2045` 的 `in RESULT_CATEGORIES` / `!= "resolved"` 对冲断言收紧为精确类别并补匹配 TAB/NUL/换行夹具。本轮为只读复评，不修改代码；该条不构成 `blocking`，迁移条件按 canonical state machine 成立（见 §2.4）；建议在下一有界修复/合入前处理。`suggestion` / `question` / `praise` 不阻断且无需回应。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 87 成员 = plan EAS 74 具名成员（11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target；快照 `test-evidence/eas-snapshot-366986a26.txt`，`list_sha256 758415ad484580784f364f83856a526a263cdfdff403cccbafcb9fc0c50837b9` 复算一致）+ `requirements.md` + 2 份 checklist + 7 份 checkpoint（`01-requirements`…`07-implement`）+ 3 份 notes（`pre-change-measurements` / `quickstart-run` / `red-first-evidence`） | `plan.md` § Expected Artifact Set（standard，74 成员）+ § Project Structure + 阶段规则（owner: `shared/workflow/acceptance-hardening.md` § Review Composition） |
| Coverage line | `87 / 87` — missing: none | 逐成员存在性（fresh-context 制品评审实读复算；EAS 74/74 + 13 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `pass` | 五维判读成立；5 条 P2 文本级发现（A1–A5，均非阻断） |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/135-path-time-positioning/tasks.md` | 30 | none | A1：`**DoD Status**: pending` 在 90/90 任务行全 `[x]`、DoD-1…DoD-10 均有证据后未更新；应改为 `green`（或带行内 void 注记）；同形先例 132 `tasks.md:25` 同为 `pending` 且状态 `Ready for Review`，非阻断 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 86（亦见 96、281、299） | none | A2：既有 owner 指针写错路径 `scripts/python/loop-state.py`（不存在；真身为 `skills/external/sdd-loop-driver/scripts/loop-state.py`）；上游 residue（round-1 F6），本轮 PLAN CONSTRAINT 下只读不修，非阻断 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 399（亦见 412；`plan.md:90,516,534`；`feature-ref.md:102`；`contracts/declaration-and-wiring.contract.md:35`（C-62）；`data-model.md:71`；`checklists/requirements.md:18`；`.specify/features/135-path-time-positioning.md:80`） | none | A3：证据指针 `test-evidence/eas-snapshot-<sha>.txt` 的 `<sha>` 未绑定，实际快照为 `eas-snapshot-366986a26.txt`；下次编辑时绑定字面，非阻断 |
| P2 | `.specify/specs/135-path-time-positioning/requirements.md` | 254（亦见 220） | none | A4：FR-012 括号「工作目录或仓库根」与 Edge Cases:220「不是工作树根 → `not-a-git-repo`」措辞张力仍在；应统一要求工作树根，非阻断 |
| P2 | `.specify/specs/135-path-time-positioning/checkpoints/07-implement.md` | 6 | none | A5：称事实 `path-time-positioning.yaml` 有 "11 statement keys"；实际 statement 键 = 7（`plan.md:107` / DoD-3 / feature detail `:50` 一致），"11" 疑与 `result_categories` 数混淆；下次触碰时更正，非阻断 |

**五维读数**：**完备性** 87/87（EAS 74 成员、`requirements.md`、2 份 checklist、7 份 checkpoint、3 份 notes 全部在位非空；模板章节齐备）。**内部一致性**——23 FR / 10 SC / 6 Shared Strings / 17 Assumptions / 62 条款（14+19+15+14）/ 90 任务 / 13 行边界表 / 14 行采用表 / 80 行 Plan-Derived Coverage 一致；OSOT 单 owner（`shared/definitions/path-time-positioning-definitions.md` 11 章）+ 单 fact（7 statement 键）+ 单 engine；`[[STR-` 指针不复述闭集；镜像 18/18 逐字节一致、12 per-tool 副本指针齐备；两载体起点一致 `Implemented`、`Total Features` 128；例外为 A1–A5。**可追溯性**——FR-001…FR-023 全部到达 ≥1 任务行（3–24 次）；每个任务行带证据/SC 锚（89/90 直接引 SC，T001 引 `notes/pre-change-measurements.md`）；SC-001…SC-010 状态行齐备且 `_note` 证据路径解析存在非空；62 条款各恰认领一次（无重复/遗漏）；Plan-Derived Coverage 80 行覆盖 74/74 EAS + 6 affected hits。**依赖与前提**——plan EP-001…EP-006（5 verified / EP-005 unverified 如实）与 requirements RS-001…RS-008 在位；Inherited Blockers 16 行（含零行读数）；借用的规则按 owner/fact/engine 指针抵达。**验收诚实**——SC-001…SC-006 `pass`（final）、SC-007…SC-009 `pass`、SC-010 supporting `partial` 且五字段 ladder 完整（`SC-010_blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`）；smoke 三键恰一组（exit 0，证据 1327 bytes，19 passed）；红跑五键块合法（exit 1、failing_count 55 = 55 条唯一失败名、证据存在非空 68716 bytes）；GATE-1…GATE-6 读数齐备且 PASS；`post_change_commit=ad3febdf58f5b4b7598772542a8af7d33cbc341c`、`HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 与 `stage-evidence-index.md`（`CLOSURE_READING_COMMIT=d0ce062ad`，`B^ == C`）、closure payload accept 6/6 一致；scope 读数刷新为 263 / outside 3 / feature-authored 0。**round 1 A1–A4 状态**：四条均在且未变（review-repair-r1 零触碰 requirements/tasks/plan-owned）；**阻断判定：否**——全部为 P2 文本级（132/133/134 先例），无 P0/P1，不阻断 `Implemented → Ready for Review`。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad0130a15034d2949841f56586e26082babadc83` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `a0c022f417e1bd03269173c3a126e5a65d2684bd` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_path_time_positioning_engine.py` | `verification.md:106`（逐字） |
| Smoke exit code | `0`（本评审复跑 24 passed rc 0） | `verification.md:107`；`test-evidence/review-r2-smoke-run.txt` |
| Smoke evidence path | `.specify/specs/135-path-time-positioning/test-evidence/smoke-2026-12-22.txt`（存在非空，1327 bytes，19 passed / exit 0；round 2 复跑 24 passed 含 5 个新回归测试） | `verification.md:108`；本评审独立核对 |
| Scope and regression verdict | **范围 pass / 回归 pass**（fresh-context 实现评审 + 独立修复复验）：提交变更集（feature base `a7fce6aaa`..HEAD）263 路径 = EAS 74 + 规格子树证据 144 + 阶段 wrap-up 41 + glossary 1 + OUTSIDE 字面允许集 3（全部 driver/framework：2 个 observer 实例文件 + `baseline-failed.txt`）；feature-authored violations 0；`pkg3-fix1.{md,txt}` 已 `git mv`（R100）入 spec 子树 `test-evidence/`（sha256 `3b38f30d…` / `247ade1a…` 与历史一致），仓库根 `test-evidence/` 3 个历史文件未动、无 `pkg3-fix1.*`；无越界框架机制改动；镜像 `sync-mirrors --check` rc 0 + 引擎 `cmp` rc 0 + `regen-command-copies --check` rc 0。回归：6 守卫模块 60 passed rc 0；4 重钉仅精确钉值变化（C-59，未削弱断言）；smoke 24 passed rc 0；定向 66 模块（targeted-set-v1，stage_base=a0c022f41，literal 65 + 1 个 range-changed 模块）首跑 41 failed / 940 passed（40 在 286 冻结基线 + 1 条与特性无关墙钟 flake `tests/unit/test_status_digest_unit.py::test_c43_two_renders_over_one_registry_are_byte_identical`——`status-digest.py` 与该测试相对 feature base 零改动，单跑 29 passed rc 0，`review-r2-status-digest-rerun.txt`），重跑 40 failed / 941 passed，40/40 ∈ 基线，`LC_ALL=C comm -13` 空 → `new_failures=[]`（`review-r2-targeted-rerun.txt` / `review-r2-targeted-rerun-failed-names.txt` / `review-r2-new-failures.txt`）；首跑 flake 证据保留于 `review-r2-targeted.txt` / `review-r2-targeted-failed-names.txt` / `review-r2-targeted-firstrun-new-failures.txt`。未跑全量（closure 槽位归驱动）。 | `test-evidence/{review-r2-selection,review-r2-selection-list,review-r2-targeted,review-r2-targeted-failed-names,review-r2-targeted-firstrun-new-failures,review-r2-targeted-rerun,review-r2-targeted-rerun-failed-names,review-r2-new-failures,review-r2-status-digest-rerun,review-r2-smoke-run,review-r2-mirrors}.txt`；`git diff --name-status ad0130a15..a0c022f41` |
| Segment verdict | `pass` | 正确性、范围与回归三判读成立；round 1 I1/I2/I3 经独立复算闭合；无 P0/P1 发现；1 条 P2 一致性观察（同 §2.1 important 答复） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P2 | `scripts/python/path-time-positioning.py` | 626（`_parsed_from_structured`） | none | I4（与代码段 `important` 同源）：结构化 `resolve` 未拒绝控制字符锚点值（`format`/`parse` 已拒绝）；`resolve --structured` 控制锚点要么 `anchor-unresolvable`（NUL/换行/surrogate）要么可匹配 TAB 时 `resolved` exit 0；清洁退出、无 internal error；记录为一致性缺口，非阻断；修复建议与逐条回应见 §2.1 |

**round 1 I1/I2/I3 独立复算（fresh-context 实现评审，自建临时 Git 夹具复现，不采信修复者自述）**：① **I1（子目录 `--repo`）PASS**：`--repo <repo>/src` 对根相对 `HEAD:scripts/python/...` 与子目录相对 `HEAD:python/...` 两种 locator 均 rc 2 / `not-a-git-repo` / `repository path is not a git repository`、无 `results`（`check` 同）；`--repo <root>`、`<root>/`、`.`（cwd=root）、相对/`..`、symlink root、嵌套独立 worktree 根、bare 仓库均按契约正常；`ctx.path` 统一为工作树根（嵌套 worktree 工作区观察随 worktree 根变化）；`requirements.md:220` 与 C-46 符合。② **I2（5000 位 `#line`）PASS**：`parse` rc 0 保留值、`format` rc 0 规范定位符、`parse(format(x)) == x`、`resolve` rc 1 `anchor-unresolvable` / `line number out of range`；混合 3 条 `check` 输出全部 3 项 `[resolved, anchor-unresolvable, resolved]`、summary total=3 resolved=2 failed=1、聚合 exit 1、无 `internal error`；行边界 3-line `3` ok / `4` 越界、10-line `10` ok / `11` 越界、前导零 `09` → `anchor-unresolvable`；C-22/C-27 符合。③ **I3（代理码点/控件）PASS（附 §2.1 important 残余）**：`--structured` path 含 `\ud800`（`json.dumps(..., ensure_ascii=True)`）→ `unsafe-path` / `control character in path` exit 1；NUL → `NUL character in path`；`format --structured` heading `\u0000`/`\n`/`\r`/`\x7f`/`\ud800` → `invalid-locator` / `invalid canonical anchor` exit 1；`parse` 换行 heading 同；文本 `%00`/`%2f`/孤立 `%` → `invalid-locator` / `malformed escape sequence` exit 1（C-17 封闭转义不变；C-18 路径错误先于锚点错误；无 `UnicodeEncodeError` traceback 或 `internal error`）；残余：结构化 `resolve` 的 `_parsed_from_structured` 未走控制字符校验（§2.1 important 已答）。④ **tag 链/`_git_run` PASS**：`_tag_chain_missing_object` 要求 `len(target)==ctx.full_len` 且小写 hex；`git hash-object --literally -t tag -w --stdin` 构造 `object --help` / `object deadbeef` 原始 tag → `revision-unresolvable` / `annotated tag does not peel to a commit` exit 1，无 traceback/internal error/usage 输出；有效 annotated tag 正常剥离；`_git_run` `stdin=DEVNULL`、`shell=False`、`timeout=60`、`TimeoutExpired`/`OSError` → `EnvironmentResult("unreadable", MSG_UNREADABLE)`（C-33/C-46/C-47）。⑤ **`@` PASS**：`parse`/`resolve` `@:src/app.py` → `invalid-locator` / `unsupported temporal expression` exit 1；`HEAD`、完整提交、`HEAD~1`/`@{...}`/区间拒绝语义与 path 内字面 `@` 均正常。⑥ **stray / SC-010 PASS**：`git ls-files test-evidence` 仅 3 个历史文件、无 `pkg3-fix1.*`；两份迁移文件位于 spec 子树且 sha256 匹配；当前树重算（含未提交 round-2 评审产物）EAS 74/74、spec-subtree 证据 152、stage wrap-up 41、glossary 1、OUTSIDE 3（2 observer 实例 + `baseline-failed.txt`）、feature-authored violations 0（r1 快照 263 的可复算基线；+8 为 round-2 评审产物落入 spec-subtree 证据类，OUTSIDE 集不变）；`verification.md` SC-010 `partial` 五字段 ladder 完整、`post_change_commit`/`HARD_GATE_END_SHA = ad3febdf5…`、`HARD_GATE_BASE_SHA = a7fce6aa…`、`B^ == C = d0ce062ad`、`closure-post-repair-r1.json` accept 6/6。

**三判读**：**正确性**——62 条款核对；修复涉及的 C-17 转义、C-18 路径检查顺序（结果类别与退出码不变；消息顺序差异见代码段 suggestion）、C-19 时间变体、C-22/C-27 行锚与往返、C-33 只读 git flags、C-36 schema 键序、C-37 模板、C-39 退出码优先级、C-45 解析顺序、C-46 仓库发现、C-47 fail-closed 均符合；唯一残余为 §2.1 important（结构化 `resolve` 控制锚点一致性，P2/important，非阻断）。**范围**——263 路径分类如上；无第二机制/依赖/新命令/新技能（`pyproject.toml` 未改）；feature-authored violations 0；`git diff ad0130a15..a0c022f41 -- test-evidence` 空（迁移发生在被审区间之前，位于 feature base..REVIEW_BASE 之间）。**回归**——6 守卫 60 passed；定向 66 模块重跑 40 failed 全 ∈ 286 冻结基线、`comm -13` 空；smoke 24 passed rc 0；镜像/副本 rc 0；未跑全量。

**`final_path` record（逐字引用，不重算）**：`test-evidence/closure-post-repair-r1.json`（claimed_status `Implemented`）与 `test-evidence/review-r2-arc.json` 均为 `final_path = {pass: 6, blocked: 0, deferred: 0, partial: 0, fail: 0, unknown: 0, total: 6}`，`verdict=accept`，`reasons=[]`，`waived=[]`。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（迁移前；两载体一致） | `closure-acceptance-check.py` 读数（`review-r2-arc.json`）；`.specify/features.md` 135 行 / `.specify/features/135-path-time-positioning.md` |
| `final_path` record, copied verbatim (7/7) | pass **6** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **6** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/135-path-time-positioning --repo . --json-out .specify/specs/135-path-time-positioning/test-evidence/review-r2-arc.json`（退出 0） |
| Comparison verdict | `agree`（`accept` vs `Implemented`） | 检查器 `verdict=accept` 与 claim 一致（ARC 只裁决计数；不裁决四段内容发现） |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 90 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`；`claimed_status=Implemented`。`final` 路径 6 条 = SC-001…SC-006（全 `pass`）；SC-007/SC-008/SC-009 为 supporting `pass`、SC-010 为 supporting `partial`（带完整五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) 无 deferred/open 任务行（90 `[x]` / 0 open / 0 deferred / 无 `[~]`）**成立**；(b) 评审两记录与阶段证据已产出（本文件 + `code-review.md` + `test-evidence/review-r2-*` + 归档件）**成立**；(c) 当前 `code-review.md` 无 `blocking` 条目（`blocking_entries=0`，`gate=allow`；1 条 `important` 已逐条回应，按 canonical state machine § `important` 不阻断）**成立**；(d) 无 `final` 路径判据处于 blocked/deferred/fail（6/6 `pass`，无需 waive）**成立**。四条件全真 → **迁移 executed**：两载体在同一提交内 `Implemented → Ready for Review`；`Total Features` 128 不变、其他行不动；迁移后复跑 ARC：`claimed_status=Ready for Review`，引擎 `verdict=accept`（此引擎对 `Ready for Review` 返回 `accept`，`final_path` 6/6 pass），比较结论 `agree`，逐字记录于 `test-evidence/review-r2-arc-postmigration.json`。迁移后复跑确认：两载体 `Ready for Review`；`review.md` 结论与 `code-review.md` 一致。

## 3. Findings (Process segment — problems & improvement targets)

> 过程段判据是阶段链完整性与门执行。以下 10 条（3×P1 + 7×P2）全部为**框架级过程/工具改进建议**，不阻断本特性实现（本线阶段链完整、各确定性门已通过或如实记为工具覆盖；F3/F9 已在本线内闭环或处置）。无 P0 过程发现。

### F1 — 默认阶段提示词骨架漏写 Wrap-up 记账，tasks attempt 1 被判 INCOMPLETE（P1）

- **Severity**: P1 · **Category**: Command Prompt
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md`（默认派发骨架）；证据 `.specify/specs/135-path-time-positioning/checkpoints/04-tasks.md:8`
- **Evidence** (verbatim):

  ```
  - anomaly: 首次 attempt 1 U4 判 INCOMPLETE（Wrap-up 记账缺失且未返回 WRAPUP-DEFERRED；根因为驱动派发提示词漏写 Wrap-up 行——驱动构造缺陷）；按 U5 伪完成重试 attempt 2，仅补 Run Determination / Exec Quant / Feedback / receipt 并提交 records commit `aaf7998d5`
  ```

- **Why it's a problem**: 默认派发骨架不含 Wrap-up 记账行，每个首次经历该骨架的阶段都要靠 U4 判 INCOMPLETE 后重试才补齐，产生额外 records commit 与阶段往返。
- **Proposed fix**: 在默认阶段派发骨架中加入 Run Determination / Exec Quant / Feedback Record（+ `WRAPUP-DEFERRED` 条款）强制块，并在派发前构造阶段加断言测试，使漏写 Wrap-up 在派发前即失败。

### F2 — 115 收口后守卫硬编码 Feature 115 的 spec，135 的 HARD_GATE 行无守卫读取（P1）

- **Severity**: P1 · **Category**: Automation
- **Location**: `tests/contract/test_closure_hard_gate.py:23`；对照 `.specify/specs/135-path-time-positioning/verification.md:139-140`
- **Evidence** (verbatim):

  ```
  SPEC = ROOT / ".specify" / "specs" / "115-closure-hard-gate"
  ```

- **Why it's a problem**: 守卫只读 115 的 spec，135 写入的 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 无守卫读取；「守卫非绿即判未完成」与基线失败容忍政策之间也形成措辞矛盾。135 的记录式硬门由 payload accept、`B^ == C`、`closure-verdict-rerun.json` / `u4-rerun.json` 与 ARC 独立支撑，故为框架 P1 而非特性阻断。
- **Proposed fix**: 参数化被判定 spec 目录（默认 115，驱动传入当前 `<spec-dir>`），读数头记录被判定 `base..end` 与 rootdir，并把守卫结论与基线失败政策对齐。

### F3 — repo-root `test-evidence/` 路径简写把 2 条 feature-authored 文件写出 SC-010 允许集（P1，本线已闭环；框架防复发缺口仍在）

- **Severity**: P1 · **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md` 第①段 / `skills/internal/implement-feature/SKILL.md`；证据 `.specify/specs/135-path-time-positioning/test-evidence/scope-closure-r1.txt:60,64`、提交 `a0c022f41`
- **Evidence** (verbatim):

  ```
  OUTSIDE literal SC-010 ② allowed set: 3 (all driver/framework artifacts; feature-authored violations 0)
  ```

- **Why it's a problem**: 较早实现把 `pkg3-fix1.md` / `pkg3-fix1.txt` 写到仓库根 `test-evidence/`（与仓库历史目录同名冲突），形成 2 条 feature-authored 越界路径；review-repair-r1 已用 `git mv`（R100，内容哈希不变）迁入 spec 子树并刷新 SC-010 读数（feature-authored violations 0），但没有守卫阻止后续阶段再写 repo-root `test-evidence/`。SC-010 仍为 supporting `partial`（3 条 driver/framework 产物在字面允许集外，五字段 ladder 完整）。
- **Proposed fix**: 在阶段提示词与 implement skill 中要求证据路径一律写成 `$EVIDENCE_DIR/...` 或 spec-dir 相对路径，并在证据门拒绝新建 repo-root `test-evidence/` 文件。

### F4 — `pre-analyze-check.py` 无 `checklist` 阶段域，checklist 阶段每轮记录 usage exit 2（P2）

- **Severity**: P2 · **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:99-103`；证据 `.specify/specs/135-path-time-positioning/test-evidence/checklist-gates.txt`
- **Evidence** (verbatim):

  ```
  STAGES = {
      "requirements": ("requirements.md",),
      "plan": ("requirements.md", "plan.md"),
      "tasks": ("requirements.md", "plan.md", "tasks.md"),
  }
  ```

- **Why it's a problem**: checklist 阶段没有确定性预检域，每轮以 usage exit 2 记为「工具覆盖」，失去一个确定性门。
- **Proposed fix**: 在 `STAGES` 增加 `checklist` 域（或删除对 checklist 阶段的探测并在文档声明不适用）。

### F5 — U4 硬门守卫读数从主仓执行，rootdir 非本线 worktree（P2）

- **Severity**: P2 · **Category**: Workflow
- **Location**: `.specify/specs/135-path-time-positioning/test-evidence/u4-guard-reading.txt:5`；对照 `646dc1a8a` / `9aafbeed2`
- **Evidence** (verbatim):

  ```
  rootdir: /storage/project/cloud-native-ai/spec-kit
  ```

- **Why it's a problem**: U4 守卫从主仓目录执行，产出文件写入主仓工作区；树敏感的守卫可能读取错误树，且读数归属不清（与 F2 叠加）。
- **Proposed fix**: 在阶段提示词的 U4 段把 cwd 钉到本线 worktree，并在读数头记录 cwd/rootdir 与被判定 SHA，拒绝 foreign rootdir。

### F6 — 驱动参考表与 requirements 的 `scripts/python/loop-state.py` 路径笔误（P2）

- **Severity**: P2 · **Category**: Documentation
- **Location**: `.specify/specs/135-path-time-positioning/requirements.md:86,96,281,299`；上游 `skills/external/sdd-loop-driver/references/stage-prompts.md`
- **Evidence** (verbatim):

  ```
  状态脊 `stage_base_commit` / `spine_stage_base_commit` | 否（记录级时间字段） | 阶段基线提交 ID，可作上下文绑定 | `skills/external/sdd-loop-driver/references/state-awareness.md`；`scripts/python/loop-state.py`
  ```

- **Why it's a problem**: `scripts/python/loop-state.py` 不存在；真身为 `skills/external/sdd-loop-driver/scripts/loop-state.py`（mirror `.specify/skills/sdd-loop-driver/scripts/loop-state.py`）。上游笔误被 requirements 继承 4 处（已有 owner 指针篇亦误引一处，见 §2.2 A2 的 4 行）；PLAN CONSTRAINT 下本轮只读不修。
- **Proposed fix**: 修正驱动参考表路径并对齐下游规格；加路径可解析守卫。

### F7 — Commission Fidelity「台账」为自由散文而非 §2 封闭字段台账，且含无原文锚的条目（P2）

- **Severity**: P2 · **Category**: Template
- **Location**: `.specify/specs/135-path-time-positioning/requirements.md:47-52`；`shared/definitions/commission-fidelity-definitions.md:17-38,114`
- **Evidence** (verbatim):

  ```
  **委托保真台账（Commission Fidelity, 宪法 XXV）**：
  - **范围量词**「整个框架中」→ ...
  - **受众与受益** → 框架维护者、代理、下游项目读者均能按同一 owner 页与确定性引擎获得可复现的定位语义（Overview、FR-002）。
  ```

- **Why it's a problem**: 名为「台账」但无 owner §2 的 `source_span` / `kind` / `target_span` 封闭字段，且「受众与受益」在 114-char 委托原文中无对应 span；模板引导不足使特性级产物不可机械判定。
- **Proposed fix**: 在 `templates/requirements-template.md` / `create-requirements` 中澄清该段为解释性注记或给出 owner §2 字段脚手架，禁止无锚条目。

### F8 — 手抄证据值与机器真值漂移（P2，已由有界 fix 修复；无确定性门防复发）

- **Severity**: P2 · **Category**: Automation
- **Location**: `.specify/specs/135-path-time-positioning/test-evidence/pkg1-fix1.md:3-10`；`test-evidence/pkg9-fix1.md:6-12`
- **Evidence** (verbatim):

  ```
  Bounded correction: replace the malformed 43-hex baseline commit string
  `ad0130a15034d2949841f56586e26082b82babadc83` with the actual implement-start commit
  `ad0130a15034d2949841f56586e26082babadc83` (40-hex; recomputable via `git rev-parse ad0130a15`).
  ```

- **Why it's a problem**: `baseline_commit` 曾写成 43-hex（`pkg1-fix1` 修复），`notes/quickstart-run.md` S-8 曾写 `rc=0` 而 raw capture 为 `rc=1`（`pkg9-fix1` 修复）；这类手抄漂移只在 verifier 阶段被发现，缺确定性校验门。
- **Proposed fix**: 在收口/证据门校验记录中的 SHA 形状与可解析性、自动填 `baseline_commit`，比对 notes `rc=` 与 raw capture。

### F10 — 收口模板占位（`declared_branch_counts` / `post_change_package`）留存到评审（P2，新）

- **Severity**: P2 · **Category**: Automation
- **Location**: `.specify/specs/135-path-time-positioning/verification.md:84`（亦见 `:33`）；`templates/verification-log-template.md:201`
- **Evidence** (verbatim):

  ```
  declared_branch_counts=not-evaluated (implement stage in progress; re-derived at Completion Gate T090)
  ```

  ```
  post_change_package=pkg1 (T001–T011: Setup + Foundational tests/red-run/baseline)
  ```

- **Why it's a problem**: F9 的姊妹占位在收口后仍留存：`declared_branch_counts` 承诺在 T090 重算却仍为 `not-evaluated`；`post_change_commit` 已由 review-repair-r1 填实为 close-out B `ad3febdf5…`，但 `post_change_package` 仍是 pkg1 文本，字段语义不一致。模板允许具名原因占位，但无门强制兑现的重算。
- **Proposed fix**: 收口门要求 `declared_branch_counts` 为数值且 `post_change_package` 与收口一致，或把这两个字段声明为可选。

### F11 — `review.md` 轮转归档落点/命名与 owner 规则不符（P2，新）

- **Severity**: P2 · **Category**: Workflow
- **Location**: `.specify/shared/workflow/acceptance-hardening.md:785-791`（Records and rotation）；本轮归档 `.specify/specs/135-path-time-positioning/test-evidence/review-round1-archive.md`
- **Evidence** (verbatim):

  ```
  When a record already exists, the run archives it **inside the same directory** as
  `<record>-<slice>.md` — the slice id of the run, e.g. `review-081c.md` — and then writes the new record. The
  timestamped `<record>-<YYYYMMDDTHHMMSSZ>.md` (UTC, second resolution) form is the fallback when no slice id
  exists
  ```

- **Why it's a problem**: `code-review.md` 由 `start` 按规则轮转为 `code-review-20261222T162539Z.md`（同目录、时间戳形）；`review.md` 由派发 brief 指导复制到 `test-evidence/review-round1-archive.md`，与 owner 的「同目录 `<record>-<slice>.md`」规则不符（内容可由 git `d7b6fb104` 复原，本轮已另存归档并提交）。
- **Proposed fix**: 在 `/speckit.review` 的组合路径给 `review.md` 同形轮转（同目录 `review-<slice>.md` 或 timestamped 形），并把归档路径写进报告的 Archive 字段；本轮按 brief 保留 `test-evidence/review-round1-archive.md` 作为读者可追溯副本。

**已闭合项**：F9（`post_change_commit` 占位）已在本线由 review-repair-r1 关闭（`verification.md:31` = `ad3febdf58f5b4b7598772542a8af7d33cbc341c`），不再计入本轮计数；F3 的 feature-authored 面已由 R100 迁移关闭。

## 4. What Worked — Preserve (Brief)

- 先红后绿的回环纪律被完整保留：5 个新回归测试与原始红跑捕获先提交（`3f67b33a1`，5 failed / 55 passed），随后引擎修复 + 镜像同步（`d7bf8bde1`），再以 6 守卫 60 passed / 24 模块 698 passed（2 条基线失败）/ `comm -13` 空收口（`review-repair-r1-verify.txt`）。
- round 1 的阻断/重要项在同一有界回环内逐条闭环：子目录 `--repo` 拒绝并统一 `ctx.path` 为工作树根、5000 位 `#line` 字符串比较、代理/控件字符校验、tag body 目标小写 hex 校验 + `_git_run` `stdin=DEVNULL`/timeout、裸 `@` 拒绝；修复 diff 仅触碰引擎 + 镜像 + 5 个回归测试 + 证据。
- stray 证据迁移为纯 `R100` 重命名（内容 sha256 不变），历史读数保留、新读数 `scope-closure-r1.txt` 可复算（263 = 74+144+41+1+3；feature-authored violations 0）；`post_change_commit` 填实且与 close-out B、`B^ == C`、HARD_GATE 两行一致。
- 冻结 EAS 快照（74 成员 / `list_sha256 758415ad…`）与 dirty-file 基线稳定了范围判定；Commission Fidelity `**Input**` 114 chars / 306 bytes / SHA-256 `ee0372b2…a22d` 全程未改（本轮复算一致）。
- 独立评审机制有效：fresh-context 代码评审查出结构化 `resolve` 的控制字符锚点一致性残余（important），fresh-context 实现评审用自建 Git 夹具复算六项修复；四段保持各自词汇不折算。
- 确定性收尾齐全：`sync-mirrors --check` rc 0、`regen-command-copies --check` rc 0、引擎 `cmp` rc 0；ARC 迁移前后均 `accept`/`agree`（`final_path` 6/6）；两载体同趟迁移且 `Total Features 128` 不变。

## 5. spec-kit / SDD Improvement Recommendations

> 本报告不新造 `REC-…` 标识符（避免与既有 register 行冲突；建议按 F-ID 引用）。

### 5.1 Template Improvements

- **委托保真段模板引导** — Target: `templates/requirements-template.md`、`skills/internal/create-requirements/SKILL.md`。Change: 澄清委托保真段无字段台账义务或给出 `commission-fidelity-definitions.md` §2 封闭字段脚手架（含 `source_span` 锚），禁止无原文锚条目。Source: F7。Expected impact: 特性级台账可机械判定。
- **收口占位字段归属** — Target: `templates/verification-log-template.md`（如需 `scripts/python/closure-acceptance-check.py` 校验）。Change: 要求收口替换 `post_change_commit` / 重算 `declared_branch_counts` / 统一 `post_change_package`，或删除可选字段。Source: F8、F10。Expected impact: 收口后不再残留占位语义。

### 5.2 Command Prompt Improvements

- **默认阶段骨架含 Wrap-up 记账** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②/③段。Change: 骨架加入 Run Determination / Exec Quant / Feedback Record + `WRAPUP-DEFERRED` 条款与派发前断言。Source: F1。Expected impact: 消灭 attempt 1 漏账与重试。
- **修正驱动参考表路径** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md:130`、`state-awareness.md`。Change: `scripts/python/loop-state.py` → `skills/external/sdd-loop-driver/scripts/loop-state.py`；同步下游残留（§2.2 A2）。Source: F6、A2。Expected impact: 路径可解析。

### 5.3 Automation / Script Improvements

- **参数化 115 收口后守卫** — Target: `tests/contract/test_closure_hard_gate.py` + `stage-prompts.md` 阶段增补读数段。Change: spec 目录参数化并记录被判定 `base..end`；对齐基线失败政策。Source: F2。Expected impact: 每个特性收口后守卫真实判定其 HARD_GATE 行。
- **补 `checklist` 预检域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`STAGES`）。Change: 增加 `checklist` 域或明确停止探测。Source: F4。Expected impact: checklist 获得确定性门。
- **证据 SHA/rc/占位确定性校验** — Target: `scripts/python/closure-acceptance-check.py`、`scripts/python/evidence-utils.py`。Change: 校验 SHA 形状/存在性、自动填 baseline、比对 notes `rc=` 与 raw capture、拒绝 repo-root `test-evidence/` 新文件。Source: F8、F10、F3。Expected impact: 手抄漂移与路径越界在收口前转红。

### 5.4 Workflow Improvements

- **证据路径一律 `$EVIDENCE_DIR/...`** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md` 第①段、`skills/internal/implement-feature/SKILL.md`。Change: 规定证据/修复记录只写 spec-dir 相对路径并禁止 repo-root `test-evidence/`。Source: F3。Expected impact: SC-010 字面包含性不再被简写击穿。
- **U4 守卫钉本线 workdir** — Target: `stage-prompts.md` U4 段。Change: cwd 钉 `<workdir>` 并记录 rootdir/judged SHA。Source: F5。Expected impact: 读数来自本线树。
- **`review.md` 轮转同形规则** — Target: `templates/commands/review.md` / `shared/workflow/acceptance-hardening.md` § Records and rotation。Change: 组合路径对 `review.md` 执行同目录 `<record>-<slice>.md`（或 timestamped）轮转并报告归档路径。Source: F11。Expected impact: 两记录轮转同形、可预期。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | 默认骨架含 Wrap-up 记账 + 派发前检查 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F1 |
| P1 | 参数化 115 收口后守卫并对齐基线政策 | `tests/contract/test_closure_hard_gate.py`、`stage-prompts.md` | F2 |
| P1 | 证据路径 `$EVIDENCE_DIR` 纪律 + 禁写 repo-root `test-evidence/` | `stage-prompts.md`、`skills/internal/implement-feature/SKILL.md`、证据门 | F3 |
| P2 | 补 `checklist` 预检域 | `scripts/pre-analyze-check.py` | F4 |
| P2 | U4 守卫钉本线 workdir | `stage-prompts.md` U4 段 | F5 |
| P2 | 修正 `loop-state.py` 路径并同步 requirements 4 处 | `stage-prompts.md`、`state-awareness.md`、`requirements.md` | F6、A2 |
| P2 | 委托保真段模板引导 + 收口占位字段归属 | `templates/requirements-template.md`、`templates/verification-log-template.md` | F7、F10 |
| P2 | 证据 SHA/rc 确定性校验 | `closure-acceptance-check.py`、`evidence-utils.py` | F8、F10、F3 |
| P2 | `review.md` 轮转同形规则 | `templates/commands/review.md`、`acceptance-hardening.md` | F11 |
| —（制品 P2 文本） | 下次可写时刷新 `tasks.md:30` DoD Status、绑定 `<sha>`、统一 FR-012 措辞、更正 `checkpoints/07-implement.md:6` 计数 | `.specify/specs/135-path-time-positioning/` | A1–A5 |
| —（代码 important 已答） | 有界修复 `_parsed_from_structured` 控制字符锚点校验并收紧测试（不阻断本次迁移） | `scripts/python/path-time-positioning.py`、`tests/contract/test_path_time_positioning_engine.py` | 代码段 important / I4 |

## 7. Self-Containment Check

- [x] Every recommendation target is repo-relative (primary), with an absolute path only as a parenthetical supplement; no `REC-…` identifier is coined this round (findings are cross-referenced by F-ID; round-1's REC-style labels are superseded and not registered).
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.（所有路径以 §0 的 worktree 根为基准；未推送提交可用 `git show <sha>:<path>` 复原；round 1 报告归档 `test-evidence/review-round1-archive.md`。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.**（process / artifact / implementation 三段均 0 P0；代码段为独立六级家族，无 blocking。）

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
