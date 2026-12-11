# SDD 评审报告：124-docs-pattern-discipline（Documentation Pattern Discipline（文档模式化与索引纪律））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=2d84fbbc07990641d5aeab5673eb1cb84e4c7137`（short `2d84fbbc0`）；`REVIEW_HEAD=f02be7fa594900d1f68aec7faa553221470b0c25`（short `f02be7fa5`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致（checkpoint 07 声明）。评审运行时 HEAD 为 `95ce6c8fb`；其后三笔 `4036c9215` / `76457c3eb` / `95ce6c8fb` 均为 U4 阶段记账（END 行重写、closure 复跑读数、checkpoint 07），按派发口径由 range 末端外推记录，比对仍固定于声明的 REVIEW_HEAD。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 124 / `124-docs-pattern-discipline` |
| Requirement Name | Documentation Pattern Discipline（文档模式化与索引纪律） |
| Related Feature | Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains f02be7fa5` 为空（提交未推送；SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show f02be7fa5:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `124-docs-pattern-discipline` |
| Commit SHA | `f02be7fa594900d1f68aec7faa553221470b0c25`（short `f02be7fa5`）；评审运行时 HEAD 为 `95ce6c8fb`（三笔 U4 记账提交，见区间块） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/124-docs-pattern-discipline` |
| Review Date | 2026-12-11 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；P0 发现由 fresh-context 只读验证器独立复核） |
| Environment | Linux x64 5.10.134；`.venv` CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `f02be7fa5`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 389 | `.specify/specs/124-docs-pattern-discipline/requirements.md` | 23 FR / 10 SC / 12 A / 9 RS / 6 EP；逐字委托原文 + R1/R2 正文；SC-008 = supporting `partial`（带五字段 ladder） |
| plan.md | 351 | `.specify/specs/124-docs-pattern-discipline/plan.md` | Constitution Check 25 行（IV Partial justified）/ T-001…T-004 / EAS 27 成员 / Fact Impact Sweep 8 事实（F8 affected）/ Mirror Obligations / Inherited Blockers 10 行 |
| research.md | 102 | `.specify/specs/124-docs-pattern-discipline/research.md` | Q1–Q8 / M-01…M-14 / C-D1…C-D6；M-04 为「直达」口径历史记录（与 FR-013 闭包不同面，已具名） |
| data-model.md | 121 | `.specify/specs/124-docs-pattern-discipline/data-model.md` | E-1…E-9 / I-01…I-08 / V-01…V-12（纯设计投影，不构成第二 owner） |
| contracts/ ×5 | 42/23/32/37/30 | `.specify/specs/124-docs-pattern-discipline/contracts/` | 31 条款体：C-01…C-23 + C-05.1…3 + C-22.1…5；输入逐字 / R1 / R2 / 接线与范围 / 守卫 |
| quickstart.md | 64 | `.specify/specs/124-docs-pattern-discipline/quickstart.md` | S-1 判定示例；S-2 / S-4 按例免责（前提声明）；S-3 实测 |
| feature-ref.md | 91 | `.specify/specs/124-docs-pattern-discipline/feature-ref.md` | 共享交付根 5 条 / 镜像映射 / FR→条款 23 行 / SC→证据 10 行 |
| tasks.md | 261 | `.specify/specs/124-docs-pattern-discipline/tasks.md` | 34 任务行 / 9 相位 / Tests Mode ON / GATE-1…5 / 绿点 31/31 |
| verification.md | 425 | `.specify/specs/124-docs-pattern-discipline/verification.md` | 基线 / 红跑五键 / smoke 三字段 / SC 十行 / GATE-1…5 读数 / 记录式硬门身份行 |
| checklists/ ×2 + checkpoints/ ×7 | 39/95/8×5+9+11 | `.specify/specs/124-docs-pattern-discipline/{checklists,checkpoints}/` | requirements 清单 + 40 项质量清单；checkpoint 01–07 |
| analyze merged report | 193 | `.specify/specs/124-docs-pattern-discipline/test-evidence/analyze/merged-report.md` | 5 轮 55 finding；C/H 17（16 闭合 + 1 由驱动独立降级）；开放 M/L 清单转 implement |
| Frozen corpus baseline | 188 | `.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md` | `[orphans]` 75 / `[no-declaration]` 94 / `[broken-links]` 0；编辑前采集 |
| Failure-name baseline | 243 | `.specify/specs/124-docs-pattern-discipline/baseline-failed.txt` | implement 入口全量失败名（rc=1，sha256 在台账） |
| Owner page | 136 | `docs/concepts/documentation-model.md` | R1/R2 增量节 + 顶部两行声明；既有六节零删除零修改（66 insertions / 0 deletions vs BASELINE） |
| Command template | 98 | `templates/commands/docs.md` | `## Outline` 内新增 `###` 指针子节（5 行插入）；六章序列不变 |
| Skill sources ×2 | — | `skills/external/create-docs/SKILL.md`、`skills/external/improve-docs/SKILL.md` | 非编号索引义务 + Reconcile Loop R2/R6 增量；R1/R2 指针与声明检查 |
| Skill mirrors ×2 | — | `.specify/skills/{create-docs,improve-docs}/SKILL.md` | 同步引擎生成，与源逐字节一致 |
| Per-tool copies ×4 | — | `.claude/commands/speckit.docs.md` 等 | 再生成器产出 |
| Guard module | 549 | `tests/contract/test_docs_pattern_discipline.py` | 五面 7 个测试函数（face1–5 + 两只地标）；引擎进程内复用 |
| Pinned-test edit | +4/−1 | `tests/contract/test_expression_compatibility.py` | PA7：仅理由串追加日期化修订句；断言/markers 零变更 |
| Lifecycle carriers | — | `.specify/features/124-docs-pattern-discipline.md`、`.specify/features.md` | 两载体 `Implemented`（128 行表的 124 行） |
| Code segment record | 220 | `.specify/specs/124-docs-pattern-discipline/code-review.md` | 本评审代码段（回执 changed 40 / judged 25 / skipped 15 / gap 0；blocking 3 → gate deny） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（23 FR / 10 SC；Feature 124 登记）+ close-out 记账 | commits `ccf62e0c6` / `f63fce67d`；checkpoint 01 | 是：`create-new-requirements.sh` 会按「spec 目录 ∪ 分支名」推导 125 并 `checkout -b`，与驱动预建分支 124 冲突 → 手工建 spec 目录、从模板落 requirements.md（与 123 F1 同型；状态脊 U1 已披露） |
| 2 | clarify（Mode A；6 问 6 答；A-09 复扫保留绑定 124） | commit `de15fcd59`；checkpoint 02 | 否 |
| 3 | plan 落盘（5 契约 31 条款体 / 4 Decision Tensions / EAS 27 成员）；同作者审计两作用域 | commit `f5fafa6f8`；`test-evidence/plan-audit.md`；checkpoint 03 | 部分：pre-analyze 首跑 4 error（research.md 以 `C-3/C-7/C-8` 引用被读作契约 dangling-id）就地修复；overlap-check 首跑 69 项含幻影路径，去反引号后 36 项按如实记录、驱动裁定（历史声明、无活写者） |
| 4 | tasks 落盘（34 行 / 9 相位 / 绿点 31/31）；coverage 基线冻结 | commit `38b3f87fe`；`test-evidence/tasks-gates.txt`；checkpoint 04 | 部分：Format 段 `[blockedBy: TNNN]` 占位被读作 non-concrete token（advisory），改为无占位符表述；任务行结构未变 |
| 5 | checklist（40 项 / 10 分类 / 追溯 40/40） | commit `0b44f8060`；checkpoint 05 | 部分：自检首跑把头部 CHK 引用计入重复 id，改为仅按条目行计数后重采；`pre-analyze-check` 无 checklist 算子（exit 2，按 118 先例记工具覆盖读数） |
| 6 | analyze 五轮：R1 12H → 修复 `fe1908097` → R2（2 deferred + 2H）→ 修复 `e2e200a55` → R3（1 partially + 1H）→ 修复 `2728505ec` → R4（1H）→ 修复 `02b9aa497` → R5 **0 新 C/H**；integrator 初判 FAIL（1 条未验证 HIGH 候选 `r2-a1-F001`）→ 驱动派 fresh-context 验证器裁定 **downgrade→MEDIUM** → 门复判 **PASS** | `test-evidence/analyze/merged-report.md`；checkpoint 06（`2d84fbbc0`） | 是（设计内回环）。合并报告自身记录异常：R3–R5 的 C/H 无独立 verdict 文件（仅 R1 三包 + r2-verify 共 4 份）；r5-a2 座位缺失；`r2-a1-F001` 连续 5 轮站立 OPEN 后由驱动裁定。开放 M/L 6 项转入 implement 关注 |
| 7 | implement pkg1：E2 全量基线冻结（rc=1，10967 passed / 243 failed，names sha256 在台账）+ 五面守卫模块 + 红跑（4 失败名，全部结构缺失） | commits `55fbd8509` / `ff90c7e0e`；`test-evidence/baseline-run.txt`、`red-first-2026-12-11.txt`；`b69729019` 记 T001 前提失效 | 是（预算内）：派发树未发现入口预冻结槽位文件，按 checkpoint 06 于 pkg1 首次编辑前补采一次全量（E2 slot 恰一次）；T001 任务行已注记 |
| 8 | implement pkg1 US1/US2：owner 页声明 + R1 判别/指针文法 + B1–B4 边界 | commits `8c50d679a` / `dbbe3798b` / `ddf061410` | 否 |
| 9 | implement pkg2 US3/US4/US5：R2 声明与索引、链接规则、单一索引裁决句、命令/技能接线、两顶帽子扇出 | commits `58156e338` / `2c0521d20` / `2fb8d6c8b` / `d2c8f1fe0` / `5bb26817c` / `e7ae00b8e` | 否 |
| 10 | implement pkg3 US6 + Polish：五面全绿、PA7 日期化修订、范围/相对判据读数、SC 十行、GATE-1…5 | commits `2d2c618da` / `aa1058bcf` / `f2b2eaaeb` | 部分：T020 任务行字面「模块 rc 0」与实测 rc=1（5 个基线内失败名）不符——驱动按 FR-023 / C-21 名称级判据（`comm -13` 空）裁定为纠正类；字面残留不复改（状态脊已披露） |
| 11 | implement 收尾（单提交）：closure accept 载荷（3/3）+ 读数身份行 + 记录式硬门两行；两载体 `Planned → Implemented` | commit `f02be7fa5`；`test-evidence/closure-verdict.json`、`stage-evidence-index.md` | 是（具名偏差）：pkg3 已在 `aa1058bcf` 先翻转两载体（首次 accept 时 claimed `Planned`，翻转后复跑同载荷接受）——与 123 的「先 accept 后翻转、收尾单提交落态」形状不同，读数身份行已披露 |
| 12 | 驱动 U4：`HARD_GATE_END_SHA` 重写为收尾提交；`base..end` 复跑硬门 15 passed / 1 failed（`test_u4_additive_readings_present` 在冻结 243 名基线第 22 名——master 既有失败，具名归因）；closure 复跑 accept | commits `4036c9215` / `76457c3eb` / `95ce6c8fb`；`test-evidence/u4-guard-run.txt`、`u4-rerun.json`；checkpoint 07 | 是（读数归因）：既有失败基线内，不判为本线引入 |
| 13 | review（本次）：smoke 复跑 7 passed rc 0；targeted-set-v1（stage_base=f02be7fa5，359 文件）→ 167 失败名，`comm -13` 得 **3 个基线外新名**；ARC 复跑 accept | `test-evidence/review-*.txt/json/jsonl`；本报告 | —（本阶段） |

**过程段结论：pass（不阻断），但暴露一条高风险后果链（见实现段 I1）。** 阶段链 requirements → clarify → plan → tasks → checklist → analyze → implement → review 完整；各阶段门均通过（validate-requirements / pre-analyze / decomposition / validate-tasks / account-clause-coverage / validate-decision-tensions / analyze C-H 门）。**裁定先例核查**：① `test_closure_hard_gate.py::test_u4_additive_readings_present` 为 master 既有失败（基线第 22 名），本线未引入；② T020 字面「rc 0」按名称级判据裁定，字面不改；③ 069a 既有红 `test_c5_wiring_surface_is_closed` 的 offender 列表 2→3，失败名不变且在基线内，FR-023 禁修复存量；④ `docs/index.md` 刻意不建（plan T-002 / R2 裁决）；⑤ 宪法零改动、run-agent / stage-prompts / create-* 内部零触碰、零新增脚本——范围设计，均未被违反。**但**：③ 的同一接线（improve-docs → `doc-consistency-check.py`）还触发了一个**不在既有红之列**的守卫（见 I1），该后果未被 implement 的包级定向集覆盖。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 1 | 阻断 spec-kit 的正确使用或造成静默腐化；须在下一份 spec 前修复 |
| P1 | 1 | 跨 spec 反复出现的摩擦；当前每个 spec 编写者都在付这笔成本 |
| P2 | 3 | 生活质量问题；在多个 spec 上累积收益 |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 1 |
| Automation / Scripts | 0 |
| Workflow | 3 |
| Documentation | 1 |

**P0 校验状态**：P0 发现 I1（三测试绿转红）已经由一个 fresh-context 只读验证器独立复核——`confirm`（对四项核验 A–D 逐一取证：三名字在基线缺席、三测试当前实跑均失败且失败文本逐字相符、字节 pin/ token 计数/镜像提交归属三项归因成立）。(validated: independent read-only subagent)。

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2d84fbbc07990641d5aeab5673eb1cb84e4c7137` | `git-delta-review.sh base --since 2d84fbbc0 --head f02be7fa5 --json` |
| Head commit | `f02be7fa594900d1f68aec7faa553221470b0c25` | 派发声明的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `40` / `25` / `15` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `blocked` | 回执：3 条 `blocking`（合入门禁 `gate=deny`）；跳过 15 件全部为机器生成的捕获/派生副本（法定理由 `generated`），跳过不计覆盖信用 |
| Gate verdict | `blocking-unresolved` | `report --summary --file code-review.md`：blocking 3 / important 1 / suggestion 1 / praise 2；退出 1（「存在 3 条 [blocking] — 必须解决后方可合入」） |
| Reason, when one applies | 本 delta 使三项在冻结基线中为绿的契约测试转红（详见实现段 I1 与 `code-review.md` 三条 blocking）——合入会留下新红，须先修复或经用户裁定 | 回执 + 实现段读数 |
| Uncommitted scope | 评审运行时工作树含本阶段证据（`review-arc.json` / `review-selection.txt` / `review-targeted.txt` / `review-targeted.names.txt` / `review-baseline-compare.txt` / `review-mirrors.txt` / `review-smoke-run.txt` / `review.jsonl`）；按要求披露、不据此下结论 | 回执 `uncommitted_scope` |
| Record | `.specify/specs/124-docs-pattern-discipline/code-review.md` | 非交互五步路径（base/triage/start/note/receipt/report/capture；capture 按框架帽 `skipped hat=framework`） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：3 条 `blocking`（三个新红守卫，均带文件+行号与修复方向）、1 条 `important`（`_path_shaped` 谓词未封闭，analyze `r2-a1-F002` 遗留 MEDIUM；已在本记录内给出处置回答——需修订 C-05.1/FR-005(b) 的谓词定义，修订前披露）、1 条 `suggestion`（`test_r1_subject_set_excludes_owner_documents_and_records` 只断言常量，名实不符）、2 条 `praise`（face-4 反例灵敏度与 red-first 互证；引擎进程内复用与零写仓库树）。`important` 不阻断，但已逐条回答。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 37 成员 = plan EAS 27（spec 11 件 + `docs-pattern-baseline.md` + `verification.md` + 共享交付面 14 件）+ standard-spec-stage 后段成员 10（`tasks.md`、`checklists/` ×2、`checkpoints/` ×7） | plan `### Expected Artifact Set`（standard，27 成员）+ 本切片阶段规则；逐成员见 `verification.md` § Scope readings 的 EAS 分类 |
| Coverage line | `37 / 37` — missing: none | 逐成员存在性（磁盘实读，2026-12-11） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P1 | `.specify/specs/124-docs-pattern-discipline/plan.md` | 276–283 | — | Fact Impact Sweep 的 F7 结论「本线编辑保留全部结构性质，无断言需要重钉」被证伪：`templates/commands/docs.md` 被 `tests/contract/test_stage_class_wiring.py` 的 `UNCHANGED_SHA256["docs"]` 字节钉住（基线字节 = 钉值 `33a07d30…`），`skills/external/improve-docs/SKILL.md` 的 `doc-consistency-check.py` 越出 `tests/contract/test_expression_gate_wiring.py` 的 W1…W4 封闭接线面；两类守卫（字节 pin / 封闭集合）不在 FIS 的命中类之内。后果：三个绿测试转红，而允许差异集 ⑩ 只含两条测试路径，所需再钉/扩集无法在本线授权面内落地（详见 I1） |
| P2 | `.specify/features/124-docs-pattern-discipline.md`；`.specify/features.md` | 5 / 14 / 23；133 | — | 两载体仍载 requirements 期措辞——「至少一个既有 pytest 守卫覆盖 R2 可机械面」（实际为五面守卫终裁）、「R1's mechanical carrier adjudicated at plan」（已终裁为定向契约测试）、「Purpose 由 Reading scenario 或等价扩展承载」（FR-012 已删除「等价扩展」通道）。analyze `a1-F012` 的具名延后（「T032 在 implement 期刷新」）未被 T032 的声明范围覆盖，随制品出线（过程侧根因见 §3 F1） |

**五维读数**：完备性 37/37；内部一致性——FR→条款 23/23（`feature-ref.md` 23 行）、绿点 31/31 条款各认领一次、SC→证据 10/10（`verification.md` 十条具名指针）、两载体状态一致（均 `Implemented`）；可追溯性——34 任务行全 `[X]`，每 FR 至少一条任务与一个 SC/证据面；依赖与前提——EP-001…EP-006 全部 `verified`，Inherited Blockers 10 行逐条 `not-applicable` 并具名；验收诚实——SC-001…SC-003（final）读数与证据相符，SC-008 `partial` 带五字段 ladder（`blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`），smoke 三字段恰一组、红跑五键齐备（4 名 = 计数）。**一处验收诚实性缺口**：SC-010 的「测试失败名 comm -13 均为空」只在守卫模块与 `test_expression_compatibility.py` 上测量（`relative-criteria.txt` §2a/2b），在固定选择程序的 359 文件定向集上不成立（3 个新名）——该缺口计入 I1。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `2d84fbbc07990641d5aeab5673eb1cb84e4c7137` | `git-delta-review.sh base`（与 REVIEW_BASE 一致） |
| Head commit | `f02be7fa594900d1f68aec7faa553221470b0c25` | 运行开始固定 |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py` | `verification.md` § Smoke record（逐字）；本评审复跑 |
| Smoke exit code | `0`（7 passed） | 本评审复跑：`test-evidence/review-smoke-run.txt` |
| Smoke evidence path | `.specify/specs/124-docs-pattern-discipline/test-evidence/review-smoke-run.txt`（存在且非空） | 同上 |
| Scope and regression verdict | 范围：40 文件；authoring/证据面逐文件归类 ⊆ EAS ∪ 证据落点类，`constitution` / 范围外命令技能 / `scripts/` / `src/` 本区间 0 命中，⑧ owner 页 66 insertions / 0 deletions，⑥⑦ 镜像 `cmp` rc 0；允许集外的 20 个框架阶段记账记录按 `DECLARED_ACCOUNTING_ROOTS` 如实记 `partial` 带 ladder（SC-008 supporting）。**回归：FAIL**——固定选择程序的 359 文件定向集相对冻结 243 名基线出现 3 个新失败名（见下） | `test-evidence/review-baseline-compare.txt`、`review-targeted.names.txt`、`review-mirrors.txt`、`git diff --name-only 2d84fbbc0..f02be7fa5` |
| Segment verdict | `blocked` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `tests/contract/test_stage_class_wiring.py`；`tests/contract/test_expression_gate_wiring.py`；`tests/contract/test_channel_engineering.py`；`templates/commands/docs.md`；`skills/external/improve-docs/SKILL.md`；`.specify/skills/{create-docs,improve-docs}/SKILL.md` | 230–233 / 487；63–67 / 336–375；770–801；62；93；69/59 | — | **I1 — 三个基线外新失败名**：(1) `test_clarify_is_inside_and_the_other_entry_points_are_untouched`——`templates/commands/docs.md` sha256 `35d5c61d…` ≠ 钉值 `33a07d30…`（钉值 = `git show 2d84fbbc0:` 该文件的字节）；(2) `test_a6_wiring_set_is_closed`——`skills/external/improve-docs/SKILL.md` 新增 `doc-consistency-check.py` token（基线 0 次，现 1 次），越出 W1…W4 封闭接线面；(3) `test_two_hats_framework_source`——`.specify/skills/{create-docs,improve-docs}/SKILL.md` 镜像改动无法被 122 的 plan map 或 `.specify/`-strip 回退识别（`skills/<x>/SKILL.md` 不存在，真源是 `skills/external/<x>/SKILL.md`），镜像对自 122 基线至本线 implement 入口零改动，`5bb26817c`（T019 扇出）后转红。三名字均不在 `baseline-failed.txt`（243 名）与 `baseline-run.txt`；本线验收声称的「失败名零新增」只在两模块上测量，未覆盖固定选择程序的定向集——验收诚实性因此不成立。独立验证器 `confirm` |

**三判读**：正确性——FR-001…FR-023 的交付物在 delta 中逐项可指认（R1/R2 正文、五面守卫、接线、PA7 修订、冻结基线），smoke 三字段齐备且本评审复跑通过；范围——零新脚本、宪法零改动、镜像与副本只经既有生成器产出；**回归——不通过**：上述 3 个新失败名即本 delta 引入的回归（其中两个源于合法编辑未获再钉/扩集授权，一个源于 122 守卫的回退启发式不识别 external-skills 镜像对）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（registry 行与 feature detail 一致） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **3** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **3** | `scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/124-docs-pattern-discipline --repo . --feature-detail .specify/features/124-docs-pattern-discipline.md --feature-registry .specify/features.md --json-out .specify/specs/124-docs-pattern-discipline/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 34 closed / 0 deferred / 0 open；`waived=[]`。`final` 路径 3 条 = SC-001…SC-003（全部 `pass`）；SC-004…SC-010 为 supporting（其中 SC-008 `partial`，带测量阶梯与 unblock，不进入 final 路径）。**ARC 的 `agree` 是对 final-path 三行的确定性复制，不是对实现段的替代结论**——I1 的三个新红名不在 ARC 的桶内，且 ARC 不得被读作回归的豁免（no-substitution）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 `[~]` 延期任务（34 `[X]` / 0 `[~]`）✅；(b) 评审证据已产出（本文件 + `code-review.md` + 阶段证据）✅；(c) 当前 `code-review.md` 无 `blocking` 条目 ❌（3 条）；(d) 无 `final` 路径判据处于 `blocked`/`deferred`/`fail`（0，无需 waive）✅。条件 (c) 失败，按无人值守 disposition **停在迁移之前**，具名拒绝字面 **`blocking-unresolved`**；两载体状态保持 `Implemented`（本阶段写面不含 registry 翻转；feature detail 的 `## Latest Review` 载体亦不在本次派发授权写面内——见 §3 F2）。本次运行**不呈现为完成的评审**：四段分析完成、评审结论为拒绝迁移。

## 3. Findings（Process segment — problems & improvement targets）

### F1 — analyze 的具名延后项没有下游承接闭环

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/124-docs-pattern-discipline/test-evidence/analyze/merged-report.md` §4（a1-F012 行）；`.specify/specs/124-docs-pattern-discipline/tasks.md:194`（T032 行）
- **Evidence** (verbatim quotes):

  ```
  | a1-F012 | MEDIUM | 具名延后 / open | 特性注册表行与详情页仍写「≥1 个既有 pytest 守卫 / R1 载体制裁归 plan」，滞后于五面守卫终裁；T032 在 implement 期刷新。 |
  - [X] T032 [blockedBy: T029,T030] 更新 registry 载体：`.specify/features/124-docs-pattern-discipline.md`（Status Tracking 增 implement 行、Key Changes、Last Updated）与 `.specify/features.md` 124 行（实现读数 + Last Updated；状态按 implement 完成度读数，不在本行预先翻转）
  ```

- **Why it's a problem**: 延后项把处置指派给 T032，但 T032 的声明范围只有 Status Tracking / Key Changes / Last Updated——不含被点名滞后的 Description / Overview / Latest Review 行；implement 收口时无人回读该延后项的原始诉求，于是 stale 措辞（与 FR-006 / FR-012 终裁相抵）随 `Implemented` 制品出线（制品侧实例见 §2.2 的 P2 行）。这与 123 评审的 F4（M/L 豁免使真实缺陷随制品出线）同型，连续第二个特性线复发。
- **Proposed fix**: analyze 的每条具名延后必须同时给出**承接载体**与**可核对的处置验证**（如「T032 须在其 Key Changes 中回写 a1-F012 的三行替换」）；下游阶段收口时按延后清单逐条复读并记录处置（fixed / carried / waived），缺项即收口未完成。

### F2 — review 派发的写面枚举与组合的双记录/双载体规则不一致（123 F5 复发）

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发约定；本次运行 brief 为其载体，标记 `external — run dispatch brief`）；组合 owner `shared/workflow/acceptance-hardening.md` § Review Composition；`templates/commands/review.md` § Output and placement

- **Evidence** (verbatim quotes):

  本次派发 brief：

  ```
  只提交 `review.md` 与阶段证据（含 review.jsonl E3 行）；不 push；只推进当前阶段
  只读纪律：… 唯一写面 `review.md` + `test-evidence/` 内新增证据
  ```

  组合 owner（`shared/workflow/acceptance-hardening.md` § Review Composition § Records and rotation）：

  ```
  A composed run writes two records: `review.md` (the four segments plus ARC) and `code-review.md` (the code segment).
  ```

  且 `templates/commands/review.md` § Output and placement 要求结论落在「报告代码小节 + feature detail 的 `## Latest Review` 入口」两个可核验载体。

- **Why it's a problem**: 代码段 `triage=run`（本 delta 含两个 `.py` 路径）时组合要求写 `code-review.md`，而派发 brief 只授权 `review.md` 加证据；结论的 feature-detail 载体也在授权写面之外。执行者必须每次自行裁定哪个要求让位——本次（与 122/123 同型）选择写 `code-review.md`、跳过 feature-detail 载体，并在本报告披露；错误取舍任一侧都构成方法违规或写面越界。123 的 REC_C1 已提出该问题，框架侧至今未修，属复发。
- **Proposed fix**: 在 review 派发块把写面写成「`review.md` + `code-review.md`（`triage=run` 时）+ 阶段证据」，并明确 feature detail 的 `## Latest Review` 入口由哪个阶段落账（review 或 seal），不给执行者留二义。

## 4. What Worked — Preserve (Brief)

- 115 记录式硬门在 implement 收尾的完整载荷 + 读数身份行 + 单提交翻转（`closure-verdict.json` + `f02be7fa5`）；驱动 U4 的 END 行重写与 `base..end` 复跑闭环成立。
- 红先行的真实性：4 个失败名全部为结构缺失（R1/R2 节与声明缺席、face-4 拒绝空转），不是导入/正则/夹具错误；五面绿点逐面认领。
- **review 定向集这次兑现了它的职责**：固定选择程序（359 文件）在两模块之外抓出 3 个绿转红守卫，证明「review 只跑定向集」不是形式主义。
- 相对判据纪律：镜像以失败对集合差、测试以名字级 `comm -13`，冻结基线 sha256 在账；SC-008 的 `partial` 带完整五字段 ladder，不冒充 `pass`。
- Owner 页 containment 可判定：`git diff 4b7de3a5b..f02be7fa5` = 66 insertions / 0 deletions，既有六节零删除零修改；两对镜像 `cmp` rc 0、`regen --check` rc 0。
- 五面守卫的引擎复用与零写仓库树：`run_engine_in_process` 复用既有 validate / reader 面，全部夹具写 `tmp_path`。
- Decision Tensions T-001…T-004 带反命题、判别证据、预期牺牲与重开条件；本轮逐条核对未被违背。
- 零新增脚本、宪法零改动、范围外命令/技能内部零触碰——`execution` 类线的范围纪律成立。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **REC_T1 — Fact Impact Sweep 增加两类守卫命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep；absolute supplement: `/storage/project/cloud-native-ai/spec-kit/templates/plan-template.md`）与 `skills/internal/create-plan/SKILL.md` 的 FIS 方法段。Change: 在 token/wording 扫描之外，强制扫描两类既有守卫面——(i) 测试中的**字节 pin**（`UNCHANGED_SHA256` 一类映射）对被编辑文件的命中；(ii) 测试中的**封闭接线/允许集合**（W1…W4、allowlist、closed-set 常量）对新增 token 的命中。命中即 affected，必须在 EAS 与允许差异集内落再钉/扩集，或改写编辑形态。Source: A1 / I1. Expected impact: 合法编辑不再把字节 pin 与封闭集合守卫静默变红，特性线不再因授权面缺口停在评审阶段。

### 5.2 Command Prompt Improvements

- **REC_C1 — review 派发写面去二义（123 REC_C1 复发）** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块）。Change: 写面枚举报 `review.md` + `code-review.md`（triage=run）+ 阶段证据，并指名 `## Latest Review` 入口的落账阶段。Source: F2. Expected impact: 每次 review 不再重新裁定写面冲突。

### 5.3 Workflow Improvements

- **REC_W1 — 本线三项回归的修复与授权面修订（follow-up 编辑）** — Target: `.specify/specs/124-docs-pattern-discipline/requirements.md` § 允许差异集 ⑩ 与 plan EAS（两处具名扩展）；`tests/contract/test_stage_class_wiring.py`（`UNCHANGED_SHA256["docs"]` 重钉为 `35d5c61d…`）；`tests/contract/test_expression_gate_wiring.py`（把 improve-docs 的声明检查纳入 W1…W4 或列入豁免并说明）；`tests/contract/test_channel_engineering.py`（`_mirror_violations` 的回退分支识别 `.specify/skills/<x>/…` ↔ `skills/external/<x>/…` 镜像对，或让 122 的 mirror map 覆盖该对）。Change: 先修订允许差异集（否则再钉越界），再重钉/扩集，最后以 `run-tests.sh` 复跑三模块与 359 文件定向集至 `comm -13` 为空。Source: I1 / A1. Expected impact: 评审门从 `blocking-unresolved` 回到可迁移状态，且同类缺口由 REC_T1 从源头拦截。
- **REC_W2 — analyze 延后项附下游处置验证** — Target: `skills/internal/analyze-artifacts/references/validation-and-report.md`（报告骨架）与 `skills/internal/implement-feature/SKILL.md`（收口复读义务）。Change: 每条具名延后给出承接载体 + 可核对处置；下游收口逐条回读并记录 fixed / carried / waived。Source: F1. Expected impact: 已检出的真实缺陷不再随 `Implemented` 制品出线。

### 5.4 Documentation Improvements

- **REC_D1 — 刷新 124 两载体的终裁措辞** — Target: `.specify/features/124-docs-pattern-discipline.md`（Description / Overview / Latest Review 三处）与 `.specify/features.md`（124 行描述）。Change: 把「至少一个既有 pytest 守卫」「R1's mechanical carrier adjudicated at plan」「或等价扩展」替换为终裁表述（五面守卫 / 定向契约测试 / 无等价扩展通道），并同步 analyze `a1-F012` 的关闭读数。Source: A2. Expected impact: 注册表与详情页不再与规范正文相抵。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | REC_W1 修复三项回归 + 授权面修订 | `.specify/specs/124-docs-pattern-discipline/`（允许集 ⑩ / EAS）；三个 `tests/contract/` 守卫 | I1 / A1 |
| P1 | REC_T1 Fact Impact Sweep 增加字节 pin 与封闭集合命中面 | `templates/plan-template.md`；`skills/internal/create-plan/SKILL.md` | A1 / I1 |
| P2 | REC_W2 analyze 延后项附下游处置验证 | analyze 报告骨架；implement 收口义务 | F1 |
| P2 | REC_C1 review 派发写面去二义 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F2 |
| P2 | REC_D1 刷新两载体终裁措辞 | `.specify/features/124-docs-pattern-discipline.md`；`.specify/features.md` | A2 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: 1 P0 (I1) confirmed by an independent fresh-context read-only validator (verdict `confirm`, four verification items A–D evidenced). This is not the zero-P0 vacuous wording because a P0 was raised.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
