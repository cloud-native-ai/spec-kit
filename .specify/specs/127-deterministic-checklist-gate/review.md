# SDD 评审报告（四段 + ARC）— 127-deterministic-checklist-gate（Deterministic Checklist Gate（确定性 checklist 校验门））

**评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=a5627d6b7`（full `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe`，checkpoint 06 末提交）；`REVIEW_HEAD=629de9e2b`（full `629de9e2b1284be7f33e938f50ece3fed5338c49`，implement-integrate 收尾提交）。其后 `a27f54b51`（U4 记录：HARD_GATE_END 重写 + wrap-up）与 `803927e45`（checkpoint 07）为 range 外推记录提交，不在评审对象内。

```
REVIEW_BASE=a5627d6b7
REVIEW_HEAD=629de9e2b
```

> 本报告按 `/speckit.review` 固定顺序成文：过程段 → 制品段 → 实现段 → 代码段 → Acceptance Reality Check（ARC，非第五段）。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。代码段记录另落 `.specify/specs/127-deterministic-checklist-gate/code-review.md`（首次运行；archive=`none`）。

## 裁决摘要（Overall verdict）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（P1×1 F1、P2×1 F2；阶段链完整、委托逐字、裁定先例未被违反） |
| 制品段 | `blocked`（P1×1 F3：SC-007 `pass` 论断超出其证据面；覆盖率 301 / 301，missing: none） |
| 实现段 | `blocked`（P0×1 F4：delta 引入 9 条冻结基线外失败名；范围 pass） |
| 代码段 | `blocked`（record：blocking 1 / important 0 / suggestion 1 / praise 2；receipt changed 311 / judged 24 / skipped 287 / gap 0；`report --summary --file` → `gate=deny` 退出 1） |
| ARC | checker `verdict=accept`；`final_path` pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4；claimed `Implemented` → comparison **`agree`** |
| 迁移判定 | **`Implemented → Ready for Review` refused** — 四条件条件 (c) 失败（当前 `code-review.md` 含 1 条 `blocking`）；named refusal literal **`blocking-unresolved`**；两载体保持 `Implemented`；无用户豁免（未推断） |
| 发现计数 | **P0 1 · P1 2 · P2 1**（F1 过程 P1 / F2 过程 P2 / F3 制品 P1 / F4 实现 P0） |
| P0 独立验证 | F4 经 fresh-context 只读验证子代理 **confirm（P0）**；其纠正一处事实（`humanize.md` 本区间字节未变，详见 §3 F4） |

**结论**：特性交付面本身高度完成——确定性引擎（1351 行，只读、零写盘、标准库）、三条机械 lint、模板/方法指引收敛、`create-checklist` 接线、`--feature` 全量传播（87 编译单元 / 108 副本 / 60 镜像）、相邻修复、48/48 任务、SC 9/9 状态行、ARC `accept`（final 4/4）、所有只读确定性门通过。**但本 delta 的编译面 `--feature` 扇出改写了 27 个命令模板的字节（含 7 个 stage 模板与 `docs.md`），而两个钉住这些字节的既有契约守卫模块（`tests/contract/test_stage_class_wiring.py`、`tests/contract/test_humanize_command_surface.py`）未在同趟重测**：评审阶段定向集实跑得到 **9 条冻结 285 名基线之外的新失败名**（`comm -13` = 9）。代码段据此记录 1 条 `blocking` → 合入门禁 `deny` → `Implemented → Ready for Review` 被拒并记 `blocking-unresolved`，状态保持 `Implemented`。修复路径明确且机械：按测试自述的合法编辑路径重测 7 条 `BASELINE_SHA256` 与 `docs.md` 的 `UNCHANGED_SHA256` 钉值（断言强度不变），并把两模块纳入 related-suite / GATE-1 清单，然后复评。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 127 / `127-deterministic-checklist-gate` |
| Requirement Name | Deterministic Checklist Gate（确定性 checklist 校验门） |
| Related Feature | Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（`git branch -r --contains 629de9e2b` 为空；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `127-deterministic-checklist-gate` |
| Commit SHA | `629de9e2b1284be7f33e938f50ece3fed5338c49`（short `629de9e2b` = REVIEW_HEAD）；评审运行时 HEAD = `803927e4590cb7f9be245b71fd35f66d5da99486`（`a27f54b51` + `803927e45` 为 range 外推记录提交）；worktree 起点 clean |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate` |
| Review Date | 2026-12-16 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；P0 由独立只读验证子代理确认） |
| Environment | Linux x64 5.10.134；CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `629de9e2b`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/prompt-review.md`（external — 驱动运行时目录，不在 worktree 内） |
| Run id | `r20261216T075306Z-127a`（沿状态脊） |
| EVIDENCE_DIR | `.specify/specs/127-deterministic-checklist-gate/test-evidence` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 401 | `.specify/specs/127-deterministic-checklist-gate/requirements.md` | 28 FR / 9 SC / 15 A / 13 RS / 8 EP；Clarifications 11 行 Q；`**Input**` 五段逐字；STR-001…006 |
| plan.md | 723 | `.specify/specs/127-deterministic-checklist-gate/plan.md` | Decision Tensions T-001…T-003；EAS 292 成员；Mirror Obligations 7 源行；Fact Impact Sweep 13 facts / affected 7 files；EP 全 verified |
| research.md | 198 | `.specify/specs/127-deterministic-checklist-gate/research.md` | Q1–Q8 + M-01…M-20 + C-D1…C-D6 |
| data-model.md | 156 | `.specify/specs/127-deterministic-checklist-gate/data-model.md` | E-1…E-15 / I-01…I-12 / V-01…V-15 |
| quickstart.md | 78 | `.specify/specs/127-deterministic-checklist-gate/quickstart.md` | S-1…S-4（S-2/S-4 按例声明前提） |
| contracts/ ×5 | 84（19/17/15/16/17） | `.specify/specs/127-deterministic-checklist-gate/contracts/` | 5 份 42 条款 C-01…C-42（engine-interface / check-rules / lint-rules / template-methodology-wiring / adjacent-distribution-guard） |
| feature-ref.md | 113 | `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` | 交付根 10 行 + 镜像映射 + FR→条款 28 行 + SC→证据 9 行 + 跨特性边界 6 行 |
| tasks.md | 394 | `.specify/specs/127-deterministic-checklist-gate/tasks.md` | 48 任务行全 `[X]`（0 `[ ]` / 0 `[>]` / 0 `[~]`）；10 相位；Tests Mode ON；42/42 条款 `[green:]` |
| verification.md | 175 | `.specify/specs/127-deterministic-checklist-gate/verification.md` | Red-run 五键块；smoke 三键；SC-001…SC-009 行（8 pass + SC-009 partial supporting 五字段 ladder）；Completion Gate GATE-1…5；HARD_GATE 两行 |
| checklists/ ×2 | 46 / 102 | `.specify/specs/127-deterministic-checklist-gate/checklists/` | `requirements.md`（17 项）+ `requirements-quality-2026-12-16.md`（40 CHK / 12 类高风险面 / 100% 追溯锚） |
| checkpoints/ 01–07 | 53/54/49/41/48/51/55 | `.specify/specs/127-deterministic-checklist-gate/checkpoints/` | 7 份阶段 checkpoint（U4 pass、direction audit on-track、observations 具名） |
| journal.md | 32 | `.specify/specs/127-deterministic-checklist-gate/journal.md` | observer 记录（review 阶段未写） |
| test-evidence/ | — | `.specify/specs/127-deterministic-checklist-gate/test-evidence/` | 阶段证据 + analyze 8 轮 findings/verdict 摘录 + 评审阶段 `review-*` 证据 + `review.jsonl`（E3 行） |
| engine | 1351 | `scripts/python/validate-checklist.py`（镜像 `.specify/scripts/python/validate-checklist.py`，strict） | 只读确定性校验器：5 结构检查 + `--lint` 三规则；闭合常量单一拥有；退出 0/1/2 |
| run-determination.py diff | +1 | `scripts/python/run-determination.py`（镜像同上） | `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（C-33） |
| template | 46 | `templates/checklist-template.md`（镜像 `.specify/templates/`） | 头部 meta 新增 `**Readers**:` / `**Reading scenario**:` 两行 |
| methodology | 230 | `shared/guidelines/checklist-methodology.md`（镜像 `.specify/shared/guidelines/`） | soft-cap 收敛 + 五项结构/三条 lint 规则叙述与红/绿示例（owner 页） |
| skills wired ×2 | — | `skills/internal/create-checklist/SKILL.md`、`skills/internal/sanitize-materials/SKILL.md`（+镜像） | 校验器调用 + verdict 证据 + 阈值指针化；unknown-residue 修复入口 `/speckit.sanitize --lane layout` |
| driver pointer | — | `skills/external/sdd-loop-driver/references/stage-prompts.md`（+镜像） | § Deterministic Gates 增 checklist U4 一行指针 |
| src / docs | — | `src/specify_cli/__init__.py`（+6/-4）、`docs/reference/commands/migrate.md`（1 行） | 两处 `unknown-residue` 拒绝理由与 docs 行同指 `/speckit.sanitize --lane layout`（纯文本） |
| guard tests ×3 | 1042 / 616 / 504 | `tests/unit/test_validate_checklist.py`、`tests/contract/test_checklist_validator.py`、`tests/contract/test_checklist_gate.py` | 77 测试用例（红/绿 fixture、接口/schema/退出码、模板/方法指引/接线/分发守卫） |
| pinned tests ×7 | — | `tests/contract/test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`test_expression_compatibility.py`、`tests/integration/test_store_layout_migration_us1_us2.py`、`test_store_layout_migration_us3_us6.py` | 同趟更新（新增 5 行为断言 + 2 注释尺寸刷新），断言不削弱 |
| code-review.md | 1290 | `.specify/specs/127-deterministic-checklist-gate/code-review.md` | 代码段记录：blocking 1 / suggestion 1 / praise 2；receipt changed 311 / judged 24 / skipped 287 / gap 0；verdict `blocked` |
| review.md | 本文件 | `.specify/specs/127-deterministic-checklist-gate/review.md` | 本报告（四段 + ARC + 迁移拒绝判定 + 发现 F1…F4） |
| Lifecycle carriers | — | `.specify/features/127-deterministic-checklist-gate.md`、`.specify/features.md` 127 行 | 两载体 `Implemented`（本次评审未翻转：拒绝） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements（U2→U4 pass） | 提交 `4f3d4bfd0` / `8c1ac6d1e`；checkpoint 01；28 FR / 9 SC；`verbatim-check.txt` 五段逐字（60/101/222/161/220 chars）；validator 0/0；`flow_class=execution` | 手工建 spec 目录（简报固定身份，避免另推编号）；已披露 |
| 2 | clarify（U4 pass） | 提交 `4748c5692` / `b8779bb53`；checkpoint 02；Clarifications Q 6→11 append-only；A-12 复扫保留绑定 127 | 无 |
| 3 | plan（U4 pass） | 提交 `9be935a54` / `69eae44a4`；checkpoint 03；plan/research/data-model/quickstart/5 contracts(42 条款)/feature-ref；`plan_constraint=active`；pre-analyze plan pass（47 advisory 预期 missing-path） | plan 自跑 `overlap-check` 报 95 条历史 spec 共享根 same/nested-path（无冲突写意图，已裁决记录；clarify U4 官方门 clear）——已披露 |
| 4 | tasks（U4 pass） | 提交 `d7de991cb` / `74c81386d`；checkpoint 04；48 行 / 10 相位；`coverage-accounting` claimed 42/42；`coverage-baseline.txt` 787 行（785 名）；`audit-plan-changes` touched=[] | 无 |
| 5 | checklist（U4 pass） | 提交 `b29078b3e` / `2a90dcac7`；checkpoint 05；`requirements-quality-2026-12-16.md` 40 CHK（手工补 `**Readers**`/`**Reading scenario**` 两行——模板缺口在本阶段实测复现）；`doc-consistency-check --faces reader` pass | `pre-analyze-check --stage checklist` 无该阶段算子（usage exit 2）——如实记为工具覆盖读数 |
| 6 | analyze 8 轮 + repair-r1..r7 + integrate | 修复提交 `c019f41e3` / `f6aeea58c` / `5db624b36` / `cc42c6ccf` / `6eb93f4bb` / `6a652f9fa` / `5bccc7b67`；`test-evidence/analyze/merged-report.md`（门 **PASS**：R8 新增确认 C/H=0；前轮 23 条确认 C/H 已闭合 23 / 未闭合 0 / 部分 0；验证波 sent 23 / confirm 23 / downgrade 0 / reject 0；开放 M/L 36 条=18M/18L 有意延后）；checkpoint 06 `a5627d6b7` | 8 轮回环（已知事实 ④）；6 次 rebaseline（approved_baseline_commit=`6a652f9fa`）；repair 对 plan-owned 触碰均 `PLAN-EDIT minor` 申报且 `audit-plan-changes` `undeclared=false`；r3-a1 计数笔误已按纠正类修正并披露 |
| 7 | implement pkg1–pkg4 + 逐包 verifier + integrate + U4 | 提交 `035b75ce7` … `57cd29b15` / `8977d0946` / `0b4b20ca3` / `840f4cc74` / `edcfc39c0` + integrate `629de9e2b` + U4 记录 `a27f54b51`；E2 baseline 槽位恰一次（11092 passed / 285 failed → `baseline-failed.txt` 285 名）；4 包 verifier 全 pass（7/7、15/15、16/16、13/13）；48/48 `[X]`；两载体 `Implemented`；`closure-verdict.json` accept（final 4/4）；U4 在 `edcfc39c0` 确切树复跑 accept（`u4-rerun.json`）；`HARD_GATE_END_SHA` 重写为 `edcfc39c0`；`test_closure_hard_gate.py` 14 passed / 2 failed（两失败名均在 E2 baseline 285 名内） | 驱动侧补跑 analyze/implement Wrap-up 记账；pkg4 T048 按证据补勾 T001–T036 行（48/48，literal zero-open=0）；pkg1 verifier 只读窥视 129 线 tmp verdict（隔离项只读、未改动、已披露）——已知事实 ③，均非缺陷；**同趟钉值更新清单漏两个字节钉守卫模块（F1 / F4）** |
| 8 | checkpoint 07 + REVIEW 区间登记 | 提交 `803927e45`（checkpoint 07，含 workspace-implement.json）；状态脊 `REVIEW_BASE=a5627d6b7；REVIEW_HEAD=629de9e2b` 与 implement 记录一致 | range 外推记录提交（非评审对象） |
| 9 | review（本次） | 本报告 + `code-review.md` + `test-evidence/review-*` + `review.jsonl`（E3 `status=ran`）；定向集 240 文件：176 failed / 5006 passed / 3 skipped（rc 1），`comm -13 baseline-failed.txt = 9`（F4）；smoke 复跑 77 passed（rc 0）；ARC `accept` / `agree`；迁移 **refused**（`blocking-unresolved`） | 派发写面为 `review.md` + `test-evidence/` + Wrap-up；组合评审按固定规则另落 `code-review.md`（与 125 先例一致，本次派发已列入评审产物/记账） |

**过程段结论：pass（P1×1 F1、P2×1 F2）。** 阶段链 requirements → clarify → plan → tasks → checklist → analyze → implement 完整且各 U4 pass；checkpoint 01–07 齐备；委托原文五段逐字（`verbatim-check-tasks.txt` ALL_VERBATIM True；requirements 自 requirements commit 起未改，FR 28 / SC 9 不变）；裁定先例（A-02/A-03/A-04/A-05/A-06/A-07/A-08）均被后续阶段遵守；`**Input**` 零改动；无 push；无越界写面。已知事实 ①–⑥ 经复核均被如实记录并处置，不作为缺陷。过程层的缺陷是 **F1**（同趟钉值清单 / GATE-1 手挑清单漏字节钉守卫，致使 9 条基线外失败逃过 implement 收口）与 **F2**（review 阶段 targeted-set-v1 锚定 REVIEW_HEAD 致选择与评审 delta 解耦）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 1 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 2 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 1 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 0 |
| Workflow | 3（F1 / F2 / F4） |
| Documentation | 1（F3） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` | `git-delta-review.sh base --since a5627d6b7 --head 629de9e2b --json`（explicit；与 REVIEW_BASE 一致） |
| Head commit | `629de9e2b1284be7f33e938f50ece3fed5338c49` | `REVIEW_HEAD`（explicit） |
| Base source | `explicit` | `base` / `triage` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `311` / `24` / `287` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（selectors 见 `test-evidence/review-code-review-skip-selectors.txt`） |
| Segment verdict | `blocked` | `receipt` 输出（`blocking_entries=1`、`gap_files=0`）；`report --summary --file code-review.md` 退出 1 |
| Gate verdict | `blocking-unresolved` | `report --summary --file code-review.md`：blocking 1 / important 0 / suggestion 1 / nitpick 0 / question 0 / praise 2；`gate=deny`（退出 1） |
| Reason, when one applies | `blocking-unresolved` — failed condition (c): the current `code-review.md` contains 1 `blocking` entry | `templates/feature-details-template.md` § Canonical Status State Machine § The `Implemented → Ready for Review` gate |
| Uncommitted scope | `> **未提交范围（未评审）**: 8 个未提交路径未计入本次评审对象（.specify/specs/127-deterministic-checklist-gate/test-evidence/review-arc.json, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-arc.stderr.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-skip-selectors.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-steps.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-gates.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-selection.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-smoke-2026-12-16.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review-targeted-run.txt）；本回执不对该范围给出任何结论。`（= 本阶段评审证据；回执时刻未提交，提交后成为评审证据） | `code-review.md` 披露句 |
| Record | `.specify/specs/127-deterministic-checklist-gate/code-review.md` | 非交互五步路径（base → start → note ×4 → receipt → report；capture 按框架帽 `skipped hat=framework`；steps 全文见 `test-evidence/review-code-review-steps.txt`） |
| Archive | `none` | `start` 输出（首次运行） |

代码段意见正文在 `code-review.md`（本报告不复述其正文）：**blocking 1**（`tests/contract/test_stage_class_wiring.py:176`，详见 §3 F4）、**suggestion 1**（`tests/contract/test_checklist_gate.py:445` fresh-init 守卫仅断言 `st_size > 0`）、**praise 2**（引擎与模板/方法指引守卫质量）。skip 287 件 = 108 per-tool 命令副本 + 61 技能镜像 + 15 其他编译/镜像（26 编译命令模板 + 40 内部技能 + 18 外部技能由 compile-embeds 重写 Run Determination 行；2 script 镜像 + 2 template/shared 镜像）+ 28 test-evidence + 2 baseline 名单（reason 全为法定 `generated`）；跳过不计覆盖信用；gap 0。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 301 成员 = plan EAS 292 成员（13 standard-spec-stage + 267 feature-delivery + 10 pinned-test + 2 lifecycle-target）+ stage-rule dated 成员 9（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-16.md`、`checkpoints/01…07-implement.md` ×7） | plan `### Expected Artifact Set` + `## Project Structure` + 本切片阶段规则；机械复算（292 唯一 + 9，缺 0） |
| Coverage line | `301 / 301` — missing: none | 逐成员存在性（本评审实读复算：EAS 292/292、后段 9/9 全部在位）；另核验 FR 28/28、SC 9/9、条款 42/42、任务 48/48、绿点 42/42 |
| Missing members | none | — |
| Segment verdict | `blocked`（P1×1 F3：验收诚实——`verification.md:58-61` 的 SC-007 `pass` 论断超出其证据面） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/127-deterministic-checklist-gate/verification.md` | 59 | — | SC-007 `pass` 值声称“既有守卫与机制不回退 / related guard suite comm -13 空”，但该证据面只含 10 个手挑模块，遗漏两个字节钉守卫模块；评审定向集实测 9 条基线外失败名（F3） |

**五维读数**：**完备性** 301/301（EAS 292 成员与 stage-rule 9 成员全部在位；spec 制品/contracts/data-model/quickstart/feature-ref/research/tasks/verification/checklists/checkpoints/test-evidence 齐备，各带模板要求的节）。**内部一致性** `validate-requirements.py` 0 error / 0 warning（402 行 / 37 定义行 / 6 shared strings）；`validate-tasks.py` PASS 0/0；`validate-decision-tensions.py` 0/0（3 records）；`pre-analyze-check --stage requirements|plan|tasks` 均 `decision=pass errors=0 advisories=7`（advisory 全为预期 missing-path/外部 brief 路径）；`account-clause-coverage` claimed 42 / FR 28/28 / uncovered beyond baseline 0（1 条既有 `clause-unparsable` warning，0 error）；`doc-consistency-check --faces reader` checklist `reader=pass` 0 findings；两载体 `Implemented` 一致；`tasks.md` 48/48 `[X]`（0 open）；`verification.md` SC 9/9 状态行（SC-001…008 `pass`；SC-009 `partial` supporting 五字段 ladder 齐备）；`audit-plan-changes`（spec 相对路径）`touched_paths=[]` `undeclared=false`；`compile-embeds --check` 87 units zero drift、`regen-command-copies --check` rc 0、`sync-mirrors --check` rc 0（六对 byte-identical，141 scripts 文件）；`script-interface-check --files` candidates=3 applicable=3 violations=0。**可追溯性** 28 FR 全部在 `tasks.md` 有行级承载（条款 42/42 `[green:]` 认领）；48 任务行全部闭合；9 SC 均有状态行与证据指针；SC-001…SC-004（final）读数 `pass`。**依赖与前提** EP-001…EP-008 全部 `verified`；Inherited Blockers 1 行 `not-applicable`（0 待处置行读数）；RS-007…RS-012 joint acceptance 6 行齐备。**验收诚实** 红跑五键块有效（88 failed = 81 新红 + 7 基线既有，label 与 capture 同集合）；smoke 三键有效且本评审复跑 77 passed；SC-009 `partial` 为 supporting 路径的预期诚实读数（五字段完整）；**但 SC-007 `pass` 论断被评审实测证伪（F3）**——`SC-007_value` 的 “existing guards do not regress / related guard suite … comm -13 empty” 仅对 10 模块子集成立，特性范围内有 9 条基线外守卫失败（见 §2.3）。未发现 P0 级“无测量即判过”情形（SC-007 有测量，但证据范围不足以支撑其字样）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` | 同 §2.1（`explicit`） |
| Head commit | `629de9e2b1284be7f33e938f50ece3fed5338c49` | `REVIEW_HEAD` |
| Base source | `explicit` | `base` 输出与派发声明一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py` | `verification.md:22` 逐字；本评审复跑同命令 |
| Smoke exit code | `0`（复跑 77 passed, 196 warnings in 7.70s） | `test-evidence/review-smoke-2026-12-16.txt`；原记录 `smoke-2026-12-16.txt` 一致 |
| Smoke evidence path | `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-smoke-2026-12-16.txt`（存在且非空；原 `smoke-2026-12-16.txt` 亦存在非空） | 本评审复跑捕获 + `verification.md:24` |
| Scope and regression verdict | **范围：pass**——变更 311 文件 = 交付源/模板/方法指引/技能/驱动指针/src/docs/3 新测试 + 7 受钉测试 + 87 编译单元 + 108 副本 + 60 技能镜像 + 2 script 镜像 + 2 template/shared 镜像 + 2 lifecycle 载体 + 2 baseline 名单 + 28 test-evidence + tasks/verification；与 EAS（292）+ 证据落点类一致（`out-of-scope-preservation.txt`：既有校验器/`pre-analyze-check`/init 分发语义未改，`src` 仅 6+/4- 两处拒绝理由文本；无新服务/新机制）。**回归：blocked**——评审阶段 targeted-set-v1 运行（stage_base=629de9e2b，240 文件）：**176 failed / 5006 passed / 3 skipped**（rc 1；parallel 174 failed/4991 passed/3 skipped + serial 2 failed/15 passed），`LC_ALL=C comm -13 <baseline-failed.txt(285)> <review-targeted-failed-names.txt(176)>` = **9 条基线外新失败名**（`test-evidence/review-new-failures.txt`）：`test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[requirements|clarify|plan|tasks|checklist|analyze|implement]`（7）、`test_stage_class_wiring.py::test_clarify_is_inside_and_the_other_entry_points_are_untouched`（1）、`test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured`（1）。复跑 3 个相关模块的 9 个失败由独立验证子代理复现（9 failed, 0 passed）。其余 167 条失败名逐个 ∈ 冻结 285 名基线（含已知事实 ① `test_closure_hard_gate.py` 两失败）。 | `test-evidence/review-targeted-run.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`、`review-selection.txt`、`review.jsonl`（E3 行）+ `review-gates.txt` |
| Segment verdict | `blocked`（P0×1 F4） | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `tests/contract/test_stage_class_wiring.py` | 176 | — | 编译面 `--feature` 扇出改写 7 个 stage 模板与 `docs.md` 字节，但该字节钉守卫（及 `test_humanize_command_surface.py:1849` 复断言）未同趟重测 → 9 条基线外失败名（F4） |

**三判读**：**正确性**——引擎/模板/方法指引/接线/相邻修复按 requirements 与 42 条款交付，新守卫 77 passed（含红先 88 failed 捕获与 81 条新红归因）、smoke 复跑 0、ARC final 4/4；但 delta 的编译面传播附带了一次未重钉的字节引脚回归（F4），"the acceptance evidence it claims is the evidence this delta produced" 在 SC-007 处不成立。**范围**——变更集相对 feature base 3152eaa21 的 415 路径经 `scope-closure.txt` 三分类（EAS 292 + 证据落点类 96 + 框架记账 27，violations 0）；评审区间 311 文件逐类核对无越界（`out-of-scope-preservation.txt`；7 受钉测试断言增强不削弱；2 仅注释尺寸刷新）。**回归**——**blocked**：9 条基线外失败名见上；根因与修复见 §3 F4。命中与冻结基线的 167 条失败名均属基线既有（含 `test_closure_hard_gate.py::test_u4_additive_readings_present` / `test_in_set_structural_invariants`，已知事实 ①）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（两载体一致：`.specify/features.md` 127 行与 `.specify/features/127-deterministic-checklist-gate.md` `**Status**: Implemented`） | `closure-acceptance-check.py` 读数 `claimed_status` |
| `final_path` record, copied verbatim (7/7) | pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/127-deterministic-checklist-gate --repo . --json`（本次复跑 rc 0；输出 `test-evidence/review-arc.json`），逐字抄录，未重算 |
| Comparison verdict | `agree` | checker `verdict=accept` 与 claim `Implemented` 一致（无 `F-ACCEPTANCE`） |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 48 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true；`flow_class=execution`。ARC 的 `accept` 只覆盖 `final`-path 四行（SC-001…SC-004），不替代实现段的回归结论（no-substitution）：**ARC `accept` / `agree` 与代码段 `blocked` 并存是设计结果**——ARC 数的是 final-path 判据状态行，实现段判的是 delta 对既有守卫的回归。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 48 `[X]` / 0 `[~]` / 0 `[>]` / 0 `[ ]`；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件 + `code-review.md` + `test-evidence/review-*` + `review.jsonl`（E3 行：`row_type=stage-status`、`status=ran`） | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | `report --summary --file code-review.md`：`blocking_entries=1`、`gate=deny`（退出 1）；1 条 blocking 位于 `tests/contract/test_stage_class_wiring.py:176` | ❌ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 4 / blocked 0 / deferred 0 / fail 0 / partial 0 / unknown 0（`review-arc.json`）；无需 waive | ✅ |

**判定：`Implemented → Ready for Review` refused。** 失败条件 = **(c) 当前代码段记录含 1 条 `blocking` 条目**。Named refusal literal = **`blocking-unresolved`**（记录于本文件 §2.1 与结论）。两载体保持 `Implemented`（未翻转、未降级）。无用户豁免：未推断、不需要。修复重入由驱动按 review-repair 流程派发（修复内容见 §3 F4 与 §5）。

## 3. Findings（Problems & Improvement Targets）

### F1 — 同趟钉值清单与 Completion Gate 手挑模块清单漏字节钉守卫：9 条基线外失败逃过 implement 收口（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:29`（GATE-1）；`.specify/specs/127-deterministic-checklist-gate/plan.md:605`（F7）；`.specify/specs/127-deterministic-checklist-gate/plan.md:546`（FIS Reading）；`tests/contract/test_stage_class_wiring.py:94`
- **Evidence** (verbatim quote):

  ```
  - GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_feedback_step_reference_form.py tests/contract/test_docs_step_injection.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py --names-out <file>` and the `comm -13` name-level diff ... is empty
  ```

  ```
  ### F7 — count: 编译面字节上限与陈旧尺寸注释
  - **pattern**: `'MAX_SECTION_BYTES|2135|1777'` ... （不含任何 SHA-256 字节钉守卫模式）
  ```

  ```
  **Reading**: hits — `affected: 7 test files / 7 fact entries`（`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`test_expression_compatibility.py`、`test_store_layout_migration_us1_us2.py`、`test_store_layout_migration_us3_us6.py` ...）
  ```

  ```
  # A legitimate later edit to one of these templates re-measures its row; the guard
  # is "stripping the wiring card restores THIS baseline", not "the file never moves".
  ```
- **Why it's a problem**: Fact Impact Sweep 的 13 条模式只覆盖计数/字面/尺寸注释，未命中「以 `git show <baseline>` / SHA-256 钉住 `templates/commands/*` 字节」的闭环守卫；tasks GATE-1 又用手挑 10 模块清单替代 `targeted-set-v1` 机械派生（implement 的 E3 行 seq 3–5 亦以 task-scoped 子集记 `targeted-set-v1`）。于是本特性对 27 个命令模板做 `--feature` 机械扇出后，两个字节钉守卫模块（`test_stage_class_wiring.py` / `test_humanize_command_surface.py`）未列入同趟更新与 related suite，9 条基线外失败在 implement 收口无人看见，直到 review 定向集才暴露。与 125 线 F3（FIS/GATE-1 对闭环守卫盲区）同型复发 → P1。
- **Proposed fix**: 本线：将 `tests/contract/test_stage_class_wiring.py` 与 `tests/contract/test_humanize_command_surface.py` 纳入 tasks GATE-1 / related-suite 清单，并按 F4 重测钉值（不削弱断言）。框架侧（可回灌）：`templates/plan-template.md` § Fact Impact Sweep 与 `skills/internal/create-plan/SKILL.md` 增加「历史基线整文件/哈希钉守卫」命中面；`templates/tasks-template.md` § Completion Gate GATE-1 与 `skills/internal/implement-feature/SKILL.md` 要求测试集由 `targeted-set-v1` 机械派生或显式注明与改动面覆盖关系。

### F2 — review 阶段 targeted-set-v1 锚定 `stage_base=REVIEW_HEAD`，选择与评审 delta 解耦（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md:208-215`（中间阶段与 review block）；本线派发指令 `TEST BUDGET` 块（external）；证据 `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-selection.txt`
- **Evidence** (verbatim quote):

  ```
  TEST BUDGET: run only the targeted set selected by targeted-set-v1 with
  stage_base=<stage-base>; record command, selection_basis, selected_paths[],
  sufficiency, rc, passed/failed, new_failures[] and baseline in an E3
  stage-status row (EVIDENCE_DIR).
  ```

  本线实际 `stage_base=629de9e2b`（= REVIEW_HEAD）：`git diff 629de9e2b..HEAD` 只含 12 个 range 外推记录/证据路径；固定程序仍凭 (a) 记录文件名 stem（`implement`、`verification`…）子串命中 + (b) 交付面字符串（`skills/external/sdd-loop-driver`、`deterministic-checklist-gate`）选出 240 文件；**240 文件中不含本特性自己的三个新测试模块（`tests/unit/test_validate_checklist.py`、`tests/contract/test_checklist_validator.py`、`tests/contract/test_checklist_gate.py`），也不含 7 个受钉更新模块中的 4 个**。
- **Why it's a problem**: review 的定向集本应覆盖被评审 delta 的测试面，但锚点取在 REVIEW_HEAD 时 changed_paths 仅含收尾记录，选中集靠宽泛字符串偶然命中；评审对特性自身新模块的覆盖只能依赖 smoke 复跑与 implement 读数（smoke 覆盖 3 个新模块，未覆盖 `test_compile_propagation_order.py` 与两个 store-layout 模块）。读数的可复现性成立，但选择程序的「充分性」不可由算法保证。
- **Proposed fix**: 驱动 review block 的 `stage_base` 改取 `REVIEW_BASE`（或把评审区间 `REVIEW_BASE..REVIEW_HEAD` 的 changed_paths 显式并入 changed_paths 输入），使固定程序的选择锚定被评审 delta；治理位置 `skills/external/sdd-loop-driver/references/stage-prompts.md` 中间阶段与 review block 与 `references/efficiency-model.md` §2.3。

### F3 — SC-007 `pass` 论断超出其证据面（验收诚实）（P1）

- **Severity**: P1
- **Category**: Documentation
- **Location**: `.specify/specs/127-deterministic-checklist-gate/verification.md:59`（`SC-007_value`）；对照 `verification.md:58`（`SC-007_status=pass`）、`.specify/specs/127-deterministic-checklist-gate/requirements.md:353`（SC-007 定义）、`tasks.md:29`（GATE-1 10 模块清单）
- **Evidence** (verbatim quote):

  ```
  SC-007_status=pass
  SC-007_value=new guards green (77 passed); related guard suite 415 passed / 7 failed all within frozen baseline-failed.txt (285 entries), comm -13 empty (zero new failure names); seven affected pinned tests re-pinned same trip with no weakened assertions (5 T005-authored assertions green; 2 comment-only size refreshes); script-interface-check violations=0 for scripts/python/validate-checklist.py, its mirror and run-determination.py; existing validators untouched
  ```

  ```
  - **SC-007**: 既有守卫与机制不回退：新增守卫（引擎测试 + `tests/contract/test_checklist_gate.py`）断言……
  ```

  评审实测（`test-evidence/review-new-failures.txt`，9 行）：

  ```
  tests/contract/test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured
  tests/contract/test_stage_class_wiring.py::test_clarify_is_inside_and_the_other_entry_points_are_untouched
  tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[analyze]
  ... [checklist] [clarify] [implement] [plan] [requirements] [tasks]
  ```
- **Why it's a problem**: SC-007 的标题句（「既有守卫与机制不回退」）与 `SC-007_value` 的 “zero new failure names” 只在 10 个手挑模块的 related suite 内成立；特性 delta 实际打红了两个既有守卫模块（9 个测试实例），因此该 `pass` 行与证据范围不一致——读者会把「相关套件 comm -13 为空」读成「既有守卫未回退」，与实测相反。supporting 路径，不阻断迁移，但属于验收诚实缺陷。
- **Proposed fix**: 修复 F4 后复跑更宽的 related suite（纳入 `test_stage_class_wiring.py`、`test_humanize_command_surface.py`），以实测读数改写 `verification.md:59-61`（或改为 `partial` + 五字段 ladder 说明覆盖缺口）；并在 `verification.md` 的 `SC-007_evidence` 中补入这两个模块名。

### F4 — delta 引入 9 条冻结基线外失败名：命令模板字节被编译扇出改写而字节钉未同趟重测（P0）

- **Severity**: P0（独立只读验证子代理 confirm，P0；其纠正了 `humanize.md` 一处事实，见下）
- **Category**: Workflow
- **Location**: `tests/contract/test_stage_class_wiring.py:176`（`BASELINE_SHA256`，钉住 7 个 stage 模板的 strip 后字节；断言 `:539`）、`:234`（`UNCHANGED_SHA256`，钉住 `docs.md`；断言 `:491`）；`tests/contract/test_humanize_command_surface.py:1849`（`test_wc13_stage_class_pin_remeasured` 在 `STAGE_STEMS` 循环内复断言同一 `BASELINE_SHA256`）；变更源 `scripts/python/run-determination.py:112`（`--feature` 入 manifest）+ `templates/commands/*.md`（27 编译面）
- **Evidence** (verbatim quote):

  ```
  AssertionError: requirements: stripping the wiring card must restore c1cd4600 byte for byte (C-007); the execution-class behaviour difference this feature is allowed to introduce is exactly zero
  assert '290a8f6131cca61a6f98597a12be77be8c97a09c6f6e5de2c0e57ee84b3fa855' == '2cb26c3e714f56b7e6af40beab720d12d47736cc5ed78b25da6e66a2648f2f75'
  ```

  ```
  AssertionError: templates/commands/docs.md is a non-wiring entry point whose bytes are pinned; a mismatch means either an unregistered edit or a stale pin (see UNCHANGED_SHA256)
  assert '1a7ff9bd338a5d37ae2f227518f229b7c99d035faf1b5ec541e3445b3fea3d57' == '35d5c61db794435cb8864f533b5ad5ea64d8b90bffc3b61061bc7af15143cf38'
  ```

  ```
  assert hashlib.sha256(stripped.encode("utf-8")).hexdigest() == module.BASELINE_SHA256[stem], (
      f"{stem}: stripping the wiring card no longer restores the frozen baseline (WC-13)"
  )
  ```
- **Why it's a problem**: 为使 `create-checklist` Wrap-up 携带 `--feature <FEATURE>`（FR-020），本 delta 经 `probe-utils.py --action compile-embeds` 把该占位渲染进全部 27 个命令模板的 `## Wrap-up` Run Determination 行——7 个 stage 模板（含 `checklist.md` 的 authored 段之外的编译行）与 `docs.md` 的字节因此改变。`test_stage_class_wiring.py` 用 SHA-256 钉住「剥离 077 wiring card 后的 stage 模板字节」（`BASELINE_SHA256` 7 行）与 `docs.md` 全文字节（`UNCHANGED_SHA256`），`test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured` 复断言同一组钉值。本特性 T038 同趟更新了 7 个受钉测试，但未把这两个模块纳入；T041 related suite 与 GATE-1 同为手挑 10 模块，也排除它们。评审定向集实测（`review-targeted-run.txt`，240 文件）得到 **176 failed / 5006 passed / 3 skipped**（rc 1），相对冻结 285 名基线 `comm -13` 得 **9 条新失败名**；独立验证子代理在当前树复跑三处测试复现 9 failed / 0 passed。**事实纠正**（验证子代理指出、本评审复核）：`templates/commands/humanize.md` 在本区间字节未变（不在 27 个编译命令模板之列），其 `UNCHANGED_SHA256` 钉仍成立；`test_wc13_stage_class_pin_remeasured` 的失败发生在 `STAGE_STEMS` 循环的第一个参数（`requirements` 的 `BASELINE_SHA256` 断言，`:1849`），不是 humanize 钉断言。修复属测试自述的合法编辑路径：重测 7 条 `BASELINE_SHA256` 与 `docs.md` 的 `UNCHANGED_SHA256`（断言强度不变），不需改动引擎或行为。
- **Independent validation**: fresh-context 只读验证子代理（未获诊断推理/兄弟发现）返回 `verdict: confirm`、`severity_proposed: P0`；核对项：`comm -13` 9 名与基线 grep=0；`review-targeted-run.txt` 176 FAILED 行且 tracebacks 均为 hash-pin 断言；重算 `git show <rev>:templates/commands/...` 的 pin 在 `a5627d6b7` 匹配、在 `629de9e2b`/HEAD 不匹配；`humanize.md` 字节跨区间一致；三处测试当前树复现 9 failed。
- **Proposed fix**: 在 review-repair 轮同趟重测 `tests/contract/test_stage_class_wiring.py` 的 `BASELINE_SHA256`（7 行）与 `UNCHANGED_SHA256["docs"]`（记录 2026-12-16 / Feature 127 复测理由注释，沿用该文件既有 re-measure 先例），保持 strip/sha 断言不变；将两模块纳入 tasks GATE-1 / related-suite 清单；重跑定向集确认 `comm -13 = 0` 后复评。

### 已知事实（非缺陷，已复核）

- **① 基线既有失败**：`tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present` 与 `::test_in_set_structural_invariants` 均在冻结 285 名基线内（U4 记录 14 passed / 2 failed 并具名归因）；本评审定向集未新增这两名，非本线回归。
- **② 闭合硬门**：两载体于 `edcfc39c0` 翻转 `Implemented`；候选树 `840f4cc74`（= `CLOSURE_READING_COMMIT`，= `edcfc39c0^`）上 `closure-verdict.json` accept（`claimed_status=Planned` 为候选树读数，预期）；U4 在 `edcfc39c0` 确切树复跑 accept（`claimed_status=Implemented`，`u4-rerun.json`）；`HARD_GATE_END_SHA` 已由 U4 重写为 `edcfc39c0`；`test_closure_hard_gate.py` 两失败在基线内。
- **③ 记账与披露**：驱动侧补跑 analyze / implement Wrap-up 记账；pkg4 T048 收口登记时按证据补勾 T001–T036 行（48/48，literal zero-open=0）；pkg1 verifier 曾只读窥视 129 线 tmp verdict 以对照 E6 字段形态（隔离项只读、未改动、已披露）。
- **④ analyze 回环**：8 轮（23 条确认 C/H 全闭合、0 downgrade / 0 reject）；requirements 经 repair-r1..r6 修订并 6 次 rebaseline（`approved_baseline_commit=6a652f9fa`）；repair 对 plan-owned 制品触碰均以 `PLAN-EDIT minor` 申报并经 `audit-plan-changes` 核实（`undeclared=false`）。
- **⑤ 延后与 partial**：analyze 开放 M/L 36 条（18M/18L）有意延后；`SC-009_status=partial`（supporting，五字段 ladder 完整）为预期。
- **⑥ audit-plan-changes**：basename pathspec 会把 `templates/commands/{plan,research}.md` 误判为 plan-owned；已用 spec 相对路径复核 `touched_paths=[]`。

## 4. What Worked — Preserve (Brief)

- **只读确定性引擎与守卫设计**：`scripts/python/validate-checklist.py` 单模块承载 5 结构检查 + 3 lint，闭合常量单一拥有、零写盘、确定性输出；`--json` 顶层 schema 与退出码 0/1/2 契约完整；77 个守卫测试覆盖红/绿 fixture、接口、分布与变异探针。
- **红跑真实性**：T006 红跑在实现落盘前一次捕获（88 failed / 28 passed，rc 1），81 条新红全为 missing-subject/缺失标记断言，7 条为基线既有；五键 Red-run 记录与 capture 同名同集合（88 名单一致、sorted/dedup）。
- **同趟钉值更新不削弱**：7 个受钉测试只加法（新增行为断言/authorized allowance）或注释尺寸刷新，`MAX_SECTION_BYTES = 2500` 与 `< 2500` 预算、§5 recheck 字面量、`unknown-residue` 既有断言全部保留。
- **镜像与分发纪律**：先改框架源，再按 `compile-embeds → regen-command-copies → sync-mirrors --write` 固定顺序同步；三条 `--check` 零漂移（87 单元 / 108 副本 / 60 镜像）、7 对 `cmp` rc 0、fresh `specify init` fixture 收到更新后的模板/方法指引/引擎。
- **闭合硬门与身份行**：`closure-verdict.json` payload + `CLOSURE_READING_COMMIT` 身份行 + 单提交翻转 + U4 独立复跑 accept + `HARD_GATE_END_SHA` 重写，链条完整可复算。
- **委托保真与范围闭合**：`**Input**` 五段逐字（60/101/222/161/220 chars）；`scope-closure.txt` 三分类 415 路径、violations 0；`scan-confirmation-gates` total 30 / violations 0；无新服务/新机制。
- **analyze 全量重读与确认波**：8 轮共 328 条原始 finding，23 条 C/H 全经独立验证确认并由 7 次 repair 点名闭合；验证波 23/23 confirm，0 downgrade/reject。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **FIS 增加字节钉/历史基线守卫命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep）与 `skills/internal/create-plan/SKILL.md`（FIS 方法段）。Change: 扫描 `tests/` 中以 SHA-256/整文件字节钉住 `templates/`、`commands/`、`skills/` 路径的断言（如 `BASELINE_SHA256` / `UNCHANGED_SHA256` / `git show <base>:<path>`），命中即 affected，必须在 EAS 与允许差异集内落再钉或改写编辑形态。Source: F1 / F4。Expected impact: 编译面/模板机械扇出不再静默打红既有字节钉守卫。Status: open（framework 级）。

### 5.2 Command Prompt Improvements

- **review 派发块 `stage_base` 锚定被评审区间** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（中间阶段与 review block）与 `references/efficiency-model.md` §2.3。Change: review 的 `targeted-set-v1` 输入 `stage_base` 取 `REVIEW_BASE`（或把 `REVIEW_BASE..REVIEW_HEAD` 的 changed_paths 显式并入），使固定选择程序锚定被评审 delta，而不是 REVIEW_HEAD 之后的记录提交。Source: F2。Expected impact: review 定向集真正覆盖被评审 delta 的测试面。Status: open。

### 5.3 Automation / Script Improvements

- **GATE-1 测试集机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`。Change: GATE-1 / related-suite 不得只列手挑模块；要求由 `targeted-set-v1` 机械派生或显式说明与改动文件的覆盖关系（含受钉更新模块的字节钉守卫）。Source: F1。Expected impact: implement 阶段即暴露本类回归，减少 review 拒绝轮。Status: open。
- **`test_checklist_gate` 分发断言加强（非阻断）** — Target: `tests/contract/test_checklist_gate.py:445`。Change: 将 fresh-init 分发校验器断言从 `st_size > 0` 提升为与 `scripts/python/validate-checklist.py` 的字节相等（T039 证据已测 `sha_distributed == sha_validator_source`）。Source: code-review suggestion 1。Expected impact: 分发陈旧副本被守卫直接拦住。Status: open。

### 5.4 Workflow Improvements

- **SC-007 / GATE-1 证据面与措辞对齐** — Target: 本线 `.specify/specs/127-deterministic-checklist-gate/verification.md:59-61`、`tasks.md:29`（spec 本地）。Change: F4 修复后纳入两字节钉模块复跑，以实测读数改写 SC-007 值/证据。Source: F3。Expected impact: 验收诚实读数与实测一致。Status: open（随 review-repair 关闭）。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | 重测 `BASELINE_SHA256`（7 行）与 `UNCHANGED_SHA256["docs"]` 钉值（断言不削弱）并把两模块纳入 GATE-1 / related-suite，复跑 `comm -13 = 0` | `tests/contract/test_stage_class_wiring.py`；`tests/contract/test_humanize_command_surface.py`；`tasks.md` GATE-1 | F4 / F1 |
| P1 | FIS 增加字节钉/历史基线守卫命中面；GATE-1 测试集由 `targeted-set-v1` 机械派生（framework 级） | `templates/plan-template.md`；`templates/tasks-template.md`；`skills/internal/*` | F1 |
| P1 | 修复后改写 SC-007 值/证据以匹配更宽 related suite 实测 | `verification.md:59-61` | F3 |
| P2 | review 定向集 `stage_base` 锚定 `REVIEW_BASE` 或将区间 changed_paths 并入 | `stage-prompts.md`（review block）；`efficiency-model.md` §2.3 | F2 |
| P2 | fresh-init 分发断言提升为字节相等（非阻断） | `tests/contract/test_checklist_gate.py:445` | code-review suggestion 1 |

## 7. Self-Containment Check

- [x] Every recommendation target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F4 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **F4 (P0) was confirmed P0 by an independent fresh-context read-only validation subagent** (separate from the diagnosis pass; it received only the finding and its evidence snapshot, and corrected one factual detail — `humanize.md` unchanged). No other P0 findings were raised.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引

| Path | Content |
|------|---------|
| `.specify/specs/127-deterministic-checklist-gate/review.md` | 本报告（四段 + ARC + 迁移拒绝判定 + 发现 F1…F4 + 已知事实） |
| `.specify/specs/127-deterministic-checklist-gate/code-review.md` | 代码段记录（blocking 1 / suggestion 1 / praise 2；receipt changed 311 / judged 24 / skipped 287 / gap 0；verdict `blocked`；gate `deny`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review.jsonl` | E3 `stage-status` 行（`status=ran`；stage_base=629de9e2b；176 failed / 5006 passed / 3 skipped；`new_failures[]` 9 条） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-selection.txt` | targeted-set-v1 选择（240 路径，sha256 `da2a03bc…`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-targeted-run.txt` | 定向集完整捕获（命令 + 完整输出 + rc + 耗时） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-targeted-failed-names.txt` | 失败名清单 176 条 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-new-failures.txt` | `comm -13` 基线外新失败 9 条 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-smoke-2026-12-16.txt` | smoke 复跑完整捕获（77 passed, rc 0, 7.70s） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-arc.json` | ARC 检查器原样输出（accept / final 4/4 / claimed Implemented） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-gates.txt` | 只读确定性门读数（validate-requirements / validate-tasks / decision-tensions / pre-analyze ×3 / clause-coverage / doc-consistency reader / script-interface / compile-embeds --check / regen-command-copies --check / sync-mirrors --check / audit-plan-changes） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-steps.txt` | 代码段非交互路径 base / triage / start / note ×4 / receipt / report / capture 读数与修正注记 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-skip-selectors.txt` | receipt 的 78 个 skip 选择器（287 文件，`generated`） |
| `.specify/retention/closeout/`（本阶段收据） | Wrap-up 记账三步（Run Determination / Exec Quant / Feedback）+ close-out receipt |
