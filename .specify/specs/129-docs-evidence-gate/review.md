# SDD 评审报告：129-docs-evidence-gate（Docs Evidence Gate（文档证据门禁））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=ad7785b3d7415c0151057b8d2281424996248c27`（short `ad7785b3d`）；`REVIEW_HEAD=55800a7c2248a2c710829ea0065e87e9069f266b`（short `55800a7c2`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致（checkpoint 07 / 状态脊 § U4 implement）。其后的 `98f9acce5`（U4 `HARD_GATE_END_SHA` 重写）/ `573b6616c`（U4 读数）/ `7a7a99811`（checkpoint 07）为 range 外推记录提交，比对固定于 REVIEW_HEAD。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 implement 阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 129 / `129-docs-evidence-gate` |
| Requirement Name | Docs Evidence Gate（文档证据门禁） |
| Related Feature | Feature 129 Docs Evidence Gate（文档证据门禁） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 55800a7c2` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 55800a7c2:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `129-docs-evidence-gate` |
| Commit SHA | `55800a7c2248a2c710829ea0065e87e9069f266b`（short `55800a7c2`）；评审运行时 HEAD 为 `7a7a99811`（checkpoint 07；其后仅 U4/记录提交，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate` |
| Review Date | 2026-12-16 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `55800a7c2`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 351 | `.specify/specs/129-docs-evidence-gate/requirements.md` | 20 FR / 10 SC（final 5 / supporting 5）/ 16 A / 8 RS / 6 EP / 7 澄清 Q；`**Input**` 逐字承载两条 backlog 原文 |
| plan.md | 419 | `.specify/specs/129-docs-evidence-gate/plan.md` | 26 行 Constitution Check / 3 Decision Tensions / Expected Artifact Set 22 成员 / Mirror Obligations / Fact Impact Sweep affected 0 |
| research.md | 157 | `.specify/specs/129-docs-evidence-gate/research.md` | Q1–Q9 / M-01…M-08 实测与设计输入 |
| data-model.md | 150 | `.specify/specs/129-docs-evidence-gate/data-model.md` | E-1…E-11 / I-01…I-10 / V-01…V-14 |
| quickstart.md | 83 | `.specify/specs/129-docs-evidence-gate/quickstart.md` | S-1…S-4 场景与期望读数 |
| contracts/ ×4 | 138 | `.specify/specs/129-docs-evidence-gate/contracts/` | 28 条款 C-01…C-28（evidence-face 8 / validate-baseline 8 / expression-gates-wiring 6 / dual-identity-and-guards 6），各恰一次 |
| feature-ref.md | 96 | `.specify/specs/129-docs-evidence-gate/feature-ref.md` | 5 共享交付根 / 镜像映射 / FR→条款 20 行 / SC→证据 10 行 / 跨特性边界 5 行 |
| tasks.md | 335 | `.specify/specs/129-docs-evidence-gate/tasks.md` | 35 任务行（全 `[X]`）/ 9 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 28 条款 |
| verification.md | 144 | `.specify/specs/129-docs-evidence-gate/verification.md` | 红跑记录（23 failed 五键块）/ SC-001…SC-010 读数 / smoke 三键 / Scope readings / Completion Gate GATE-1…5 / HARD_GATE_BASE·END 两行 |
| checklists/ ×2 | 144 | `.specify/specs/129-docs-evidence-gate/checklists/` | requirements.md（43）+ requirements-quality-2026-12-16.md（101；40 CHK / 12 类） |
| checkpoints/ 01–07 | — | `.specify/specs/129-docs-evidence-gate/checkpoints/` | 7 份阶段 checkpoint（schema 齐备，direction audit 全 `on-track`） |
| test-evidence/ | — | `.specify/specs/129-docs-evidence-gate/test-evidence/` | 阶段证据（guard/red-first/mirror/osot/cli/gate-then-commit/scope/closure/实现读数）+ analyze findings 6 份 + merged-report + E3 行（requirements/clarify/plan/tasks/checklist/analyze/implement/review） |
| notes/ ×3 | — | `.specify/specs/129-docs-evidence-gate/notes/` | pre-change-measurements / quickstart-run / red-first-evidence |
| 框架源 ×4 | — | `scripts/python/doc-consistency-check.py`（1993）· `skills/external/create-docs/scripts/docs-utils.py`（1207）· `shared/workflow/expression-gates.md`（193）· `skills/external/create-docs/references/engine-invocations.md`（81） | evidence 面三处修正 / validate 基线与 update-baseline / 四条规则句与算子接线 / § Validate 基线成文 |
| 镜像 ×4 | — | `.specify/scripts/python/doc-consistency-check.py` · `.specify/skills/create-docs/scripts/docs-utils.py` · `.specify/shared/workflow/expression-gates.md` · `.specify/skills/create-docs/references/engine-invocations.md` | 由 `sync-mirrors.py --write` 生成，与源逐字节一致 |
| 守卫模块 | 1471 | `tests/contract/test_docs_evidence_gate.py` | 39 测试函数（C-25(a)-(h) 八类 + structure invariants），红先 23 failed → 39 passed |
| 生命周期载体 ×2 | — | `.specify/features/129-docs-evidence-gate.md`（110）· `.specify/features.md`（129 行） | 两载体状态一致 `Implemented` |
| 评审产物 | — | `.specify/specs/129-docs-evidence-gate/review.md` · `code-review.md` | 本报告 + 代码段记录（receipt 46/34/12/0；gate allow） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（20 FR / 10 SC / 16 A / 8 RS / 6 EP；Feature 129 登记 Draft）；`**Input**` 逐字承载 backlog 374/391 | commits `1a4f85e7b` / `a63e355a3`；checkpoint 01；`test-evidence/verbatim-check.txt`（355 chars；374 PASS 161 / 391 PASS 193） | 是（设计内）：`create-new-requirements.sh` 未运行（分支已由驱动预建，按固定身份手工 scaffold spec dir，同 123/125 先例）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守自裁；7 问 7 答写入 Clarifications；reuse-first 复扫维持绑定 129） | commit `5fc0c7a4a` / `c1a137dbe`；checkpoint 02；`test-evidence/{clarify-facts,clarify-gates,clarify.jsonl}` | 否（披露：7 焦点 → 7 行 Q，记录 skill 5-question cap 张力） |
| 3 | plan attempt 1 环境 FAILED（模型服务 400）→ 按 U5 重试 `plan-r2` → 落盘（plan/research/data-model/contracts 4 份 28 条款/quickstart/feature-ref） | commits `d1c545bd7` / `08c3f52c5`；checkpoint 03；`test-evidence/{plan-gates,plan-audit,plan.jsonl}` | 是（环境重试，U5 留痕，已知事实④）；loop-state snapshot `INCOMPLETE`（`plan-r2` label 渲染差异，F3） |
| 4 | tasks 落盘（35 任务行 / 9 相位；Tests Mode ON；绿点 28/28 条款；coverage-baseline.txt 787 行冻结） | commits `57d3d193d` / `31a3989e2`；checkpoint 04；`test-evidence/{tasks-gates,coverage-accounting,tasks.jsonl}` | 否（披露：close-out 同趟 settle 既有 122 线 2026-12-09 pending session 记录——run-determination 引擎按 unit_id 结算的确定性行为，框架观察） |
| 5 | checklist（40 CHK / 12 类高风险面 / 40/40 追溯锚；既有 `checklists/requirements.md` 未改） | commits `2cae39a38` / `d00b35915`；checkpoint 05；`test-evidence/{checklist-gates,checklist-spec-readings,checklist-selfcheck,checklist.jsonl}` | 否；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子 → usage exit 2（F4） |
| 6 | analyze R1 检测波：3 只读 worker（a1/a2/a3）→ C0 / H5 / M19 / L11 = 35 条；验证波 5 fresh-context 验证器（上游 504/INCOMPLETE 4 次环境重试，U5 留痕）→ confirm 3（a1-F003 / a2-F001 / a3-F001）/ downgrade 2（a1-F001 / a1-F002 → MEDIUM）/ reject 0 → 门未过 → repair-r1 | `test-evidence/analyze/{a1,a2,a3}-findings.md`；commit `62ea611af`（repair-r1：3 确认 HIGH 联合修复）；`942980d34`（plan-change audit）；PLAN-EDIT 5 条全 minor（`repair-r1-plan-audit.json` undeclared=false） | 是（设计内回环）：repair-r1 触碰 5 条 plan-owned 制品均按 PLAN-EDIT minor 申报；requirements 经 rebaseline `d1c545bd7 → 62ea611af`（FR/SC 20/10 集合不变） |
| 7 | analyze R2 全量重跑（3/3 读域被 repair-r1 触碰）：新增 C0 / H0 / M2 / L3；R1 确认 HIGH 3 条全 fixed；终态开放 36 条（22 M / 14 L）全部 `deferred` 转 implement | `test-evidence/analyze/{r2-a1,r2-a2,r2-a3}-findings.md`；`merged-report.md`（门判定 **PASS**）；commit `64d931028`；checkpoint 06（`ad7785b3d`）；`analyze.jsonl` E3 `not-run-docs-only` | 否；loop-state snapshot `INCOMPLETE`（`analyze-integrate` label 渲染差异，F3） |
| 8 | implement pkg1：E2 全量基线一次性冻结（rc 1 / 11092 passed / 285 failed，names 285）+ 守卫模块 39 用例 + 红跑（exit 1 / 23 failed / 16 passed；全部 missing-subject） | commits `49ed04f2b` / `b35919290`；`baseline-failed.txt`（sha256 d7399d05…）；`red-first-2026-12-16.txt`；verifier pass（checks=10） | 否；E3 红跑行 disclosed（intentional red-first） |
| 9 | implement pkg2：US1+US2+US3（散文视图 / untracked HEAD 基线 / pointer-only 判据 + 两条 owner 规则句与第三条指针提交句） | commits `7f4d3917e` / `a143b1f05` / `39cb0aae4` / `ee716923b`；定向 76 passed rc 0；verifier pass（checks=15） | 否 |
| 10 | implement pkg3：US4+US5（validate 基线存储/分类/update-baseline + expression-gates 两条规则句与算子行接线/结构面句） | commits `e21e5a6ac` / `db3d31edf` / `b122de37f`；定向 154 selected / 145 passed / 9 failed（全在 baseline，comm -13 0）；verifier pass（checks=17） | 否 |
| 11 | implement pkg4：US6+Polish（四镜像 `--write` + `--check` rc 0 + 4 对 cmp 0；guard 39/39 绿；既有 13 模块 298 passed / 18 failed 全 ∈ baseline；GATE-1…GATE-5 全 PASS；两载体 T031 翻转 `Implemented`） | commits `6bdacf373` / `523289f88` / `6fb04ae6f`；verifier pass（checks=15） | 是（具名偏差，同 124/125 先例）：两载体 `Implemented` 于 `6bdacf373` 先于收尾 closure 读数翻转 |
| 12 | implement 收尾 + U4：closure 载荷 `verdict=accept`（final_path 5/5）+ 身份行 `CLOSURE_READING_COMMIT=6fb04ae6f` + 记录式硬门两行；U4 复跑 `u4-rerun.json` accept；`HARD_GATE_END_SHA` 重写为 `55800a7c2`（`98f9acce5`）；包含性守卫 14 passed / 2 failed（2 失败在 baseline 285 内，comm -13 0） | commits `55800a7c2` / `98f9acce5` / `573b6616c`；`closure-verdict.json`；`stage-evidence-index.md`；`u4-implement-readings.md`；`u4-guard-run.txt`；checkpoint 07（`7a7a99811`） | 否；已知事实①（2 名失败为 master 既有）⑥（END 重写为 115 要求）；`HARD_GATE_BASE_SHA` 取 feature base `3152eaa21`（具名偏差，同 125） |
| 13 | review（本次）：代码段 base/head explicit → triage=run → start → 5 note → receipt（changed 46 / judged 34 / skipped 12 / gap 0）→ gate allow → capture skipped hat=framework；定向 14 模块 337 passed / 18 failed（全 ∈ baseline 285，comm -13=0）；smoke 39/39 rc 0；mirror `--check` rc 0 + 4 cmp 0；ARC 复跑 accept | 本文件；`code-review.md`；`test-evidence/{review-selection.txt,review-targeted.txt,review-targeted-failed-names.txt,review-new-failures.txt,review-smoke-run.txt,review-mirrors.txt,review-arc.json,review.jsonl}` | 写面冲突：派发 brief 只列 `review.md` + `test-evidence/`，组合要求 `code-review.md`（F2 复发；按组合写并披露） |

**过程段结论：pass（不阻断）。** 阶段链 requirements → clarify → plan（attempt1 环境 FAILED → plan-r2）→ tasks → checklist → analyze（R1 检测 + 5 验证器 + repair-r1 + R2 全量重跑 + 归并）→ implement（4 包串行 + 各自独立 verifier + 收尾 + U4）完整，checkpoint 01–07 齐备且 direction audit 全 `on-track`；各阶段确定性门（validate-requirements / pre-analyze / decomposition / validate-tasks / account-clause-coverage / analyze C-H 门）均通过。**Commission Fidelity**：本评审独立复算 `**Input**` 载荷（355 chars）逐字包含两条 backlog 原文——374（161 chars）PASS、391（193 chars）PASS，反引号 `证据：` 与三条反引号路径原样保留（宪法 XXV 未被违反）。**裁定先例核查**：121 A-11（零新增运行面机制、守卫落既有 `tests/` 层）——评审区间内 `scripts/` / `src/` 新增脚本 0，守卫是 `tests/contract/` pytest 模块，未被违反；115 记录式硬门（载荷 accept + 身份行 + 收尾树复跑 + 包含性守卫 + END 重写）——逐项齐备，未被违反；124/125 两载体先翻转先例（`6bdacf373`）——具名披露，未被违反；analyze repair-r1 的 plan-owned 触碰——5 条 PLAN-EDIT 全 minor 且 `audit-plan-changes` `undeclared=false`，未被违反。**已知事实核对**：① U4 包含性守卫 2 名失败（`test_u4_additive_readings_present` / `test_in_set_structural_invariants`）均在 `baseline-failed.txt` 285 名内，非本线回归；② 两载体 `Implemented` 先于收尾；③ repair-r1 PLAN-EDIT minor；④ 验证波 4 次环境重试与 plan attempt 1 环境 FAILED 已 U5 留痕；⑤ 开放 36 条 M/L `deferred` 非阻断；⑥ END 重写为 115 要求；⑦ loop-state label 渲染差异为框架观察（F3）。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 2 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 4 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 1 |
| Automation / Scripts | 3 |
| Workflow | 2 |
| Documentation | 0 |

**P0 校验状态**：No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad7785b3d7415c0151057b8d2281424996248c27` | `git-delta-review.sh base --spec .specify/specs/129-docs-evidence-gate --since ad7785b3d --head 55800a7c2 --json`（`base_source=explicit`） |
| Head commit | `55800a7c2248a2c710829ea0065e87e9069f266b` | 派发声明的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `46` / `34` / `12` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated` | 回执：12 个机器生成的原始捕获/冻结名单文件以法定理由 `generated` 跳过，跳过不计覆盖信用；无 blocking/important |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 2 / praise 3；退出 0 |
| Reason, when one applies | 跳过文件全部为机器生成的原始捕获/名单（`baseline-failed.txt`、`coverage-baseline.txt`、`implement-baseline-2026-12-16.txt`、`red-first-2026-12-16.txt`、`pkg2/pkg3-stage-status.txt`、`pkg4-gate1.txt`、`guard-collection.txt`、4 个 `*-failed-names.txt`）；其余 34 个实质文档、证据与代码文件逐文件判读；`triage=run`（basis：5 个代码路径） | 回执逐文件裁决；`capture: skipped hat=framework basis=root owns framework source directories`（框架帽不采集） |
| Uncommitted scope | 4 个未提交路径于 receipt 时点（评审自身产物：`code-review.md`、`review-targeted.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`；其后新增的 `review-*.txt/json/md/jsonl` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=4` |
| Record | `.specify/specs/129-docs-evidence-gate/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：2 条 `suggestion`（`evidence_baseline` 每提交多进程 git 调用的成本；`_assert_no_success_json` 的宽松断言）、3 条 `praise`（散文视图等长掩码保偏移；`plan_baseline_update` 确定性顺序与 note 保留；39 用例守卫与红先证据）。`important` 及以下不阻断迁移；`important` 为 0，无逐条回应义务。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 32 成员 = plan EAS 22 具名成员（10 件规格制品 + 4 框架源 + 4 镜像 + 守卫模块 + 2 生命周期载体）+ standard-spec-stage 成员 `requirements.md` + 后段阶段产物 9（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-16.md`、`checkpoints/01-requirements.md`…`07-implement.md`） | `plan.md` § Expected Artifact Set（standard，22 成员，lifecycle target present）+ § Project Structure + 阶段规则 |
| Coverage line | `32 / 32` — missing: none | 逐成员存在性（本评审实读复算） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/features/129-docs-evidence-gate.md` | 54, 109 | — | 两处写「35 任务行 / 8 相位（Setup / Foundational / US1–US6 / Polish）」，而 `tasks.md` 有 9 个 `## Phase` 标题（Phase 1–9）且枚举自身即 1+1+6+1=9——analyze `a1-F013` MEDIUM 残留在两载体之一（deferred 转 implement 未修） |
| P2 | `.specify/specs/129-docs-evidence-gate/verification.md` | 61 | — | `SC-009_value` 写 `**Input** payload (376 chars)`，与 `test-evidence/verbatim-check.txt:5` 的 `input_payload_chars: 355` 及实际载荷长度 355 字符不符（`verbatim-check-implement.txt:7` 同记 376）；不影响 PASS 结论（子串检查为真），但读数字段不准确 |
| P2 | `.specify/specs/129-docs-evidence-gate/tasks.md` | 169 | — | T011 行末 `承载 FR-004、FR-005、FR-012、FR-014` 漏 C-17 声明的 `FR-002`（analyze `r2-a3-F002` MEDIUM 残留）；另有 `:51` Plan-Derived Coverage row 11 owning tasks 写 `T001, T034` 而 GATE-3 检查由 T035 执行（`r2-a3-F003` LOW 残留） |
| P2 | `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md` | 15 | — | C-04 同日句仍写「此时提交前（基线 = `HEAD` 日期）与提交后（基线 = 该提交 `%cs` = 同一日期）」，对 tracked 内容改动分支固定了 `HEAD` 日期，与 C-03「该文件最近一次内容提交 `%cs`」在 HEAD 因其它文件前进时不等价（analyze `r2-a3-F001` MEDIUM 残留） |

**五维读数**：**完备性** 32/32（EAS 22/22、`requirements.md`、2 份 checklist、7 份 checkpoint 均在磁盘且非空）；**内部一致性**——FR→条款 20/20（`feature-ref.md`）、条款 C-01…C-28 各恰定义一次（4 份契约：8+8+6+6=28，守卫 `test_structure_invariants_from_contracts` 钉住）、SC→证据 10/10（`verification.md` 逐条带 `_note` 指针且文件在位）、两载体状态一致（`Implemented`）、OSOT 定义点计数 = 1（四条规则句只在 `shared/workflow/expression-gates.md`；validate 存储形态/旗标只在 docs-utils 侧）；存在 4 条 P2 文本/计数级不一致（见上表，均非阻断）。**可追溯性**——20 FR 全部至少一条任务行引用（T011 缺 FR-002 见上表）；35 任务行全 `[X]`（open 0）；绿点 28 真条款认领 + 1 语法占位；10 SC 均有状态行与证据指针；SC-001…SC-005（final）全 `pass`。**依赖与前提**——EP-001…EP-006 在 plan 阶段全部 `verified`；Inherited Blockers 按 plan 表处置；RS-001…RS-008 有 joint acceptance 读数（RS-004…RS-007 见 `verification.md`）。**验收诚实**——红跑五键块完整（exit 1 / 23 failed，名数一致，evidence 路径存在非空）；smoke 三键恰一组且本评审复跑 39 passed rc 0；SC-010 `partial` 走 supporting 路径并带完整五字段阶梯（`blocked_at` / `reduced_measurement` / `reduced_measurement_run=yes` / `why_reduced_insufficient` / `unblock`）；无 P0 级验收不诚实。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `ad7785b3d7415c0151057b8d2281424996248c27` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `55800a7c2248a2c710829ea0065e87e9069f266b` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py` | `verification.md` § Smoke record（逐字） |
| Smoke exit code | `0`（39 passed） | 本评审复跑：`test-evidence/review-smoke-run.txt` |
| Smoke evidence path | `.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt`（存在且非空；21 行，39 passed rc 0） | `verification.md` § Smoke record（本评审复跑证据另有 `review-smoke-run.txt`） |
| Scope and regression verdict | 范围：本区间 46 文件 = 4 框架源 + 4 镜像 + 守卫模块 + 2 生命周期载体 + 规格制品/证据/记录类；零新增脚本/服务/第二数据文件；既有测试零修改（新增文件仅守卫模块）；镜像 `--check` rc 0 + 4 对 `cmp` rc 0。回归：定向 14 模块（GATE-1 同型）355 测试 → 337 passed / 18 failed，18 失败名全在 `baseline-failed.txt` 285 名内（`comm -13` 0 行，`review-new-failures.txt` 空）；feature smoke 39/39 rc 0。已披露：SC-010 字面包含性差 37 路径（框架/流程类，支持路径 partial，见 F1） | `review-targeted.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`、`review-smoke-run.txt`、`review-mirrors.txt`、`git diff --name-only ad7785b3d..55800a7c2` |
| Segment verdict | `pass` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | 无实现段发现：delta 逐项对应 requirements/tasks；三处 evidence 面修正、validate 基线与 update-baseline、四条规则句与算子接线、镜像双身份与守卫均在 delta 中可指认；SC-001…SC-005（final）读数与证据相符；回归零新增失败名；红先/绿后证据为本 delta 产出 |

**三判读**：**正确性**——FR-002/003/004/005/006/007 的 evidence 面行为由守卫 a/b/c 类逐项钉住并绿；FR-008…FR-011 的 validate 基线分类/生命周期/退出码/CLI 由 d/f 类钉住；FR-012…FR-014 的 owner 四条规则句与算子接线由 g 类与 `test_expression_gates_doc.py` 钉住；FR-016/FR-018 的镜像与双形态由 h 类与 `sync-mirrors --check` 钉住；声称的验收证据（smoke / red-first / mirror / cli / osot / gate-then-commit）均为本 delta 产出且本评审抽凭。**范围**——无未被任务行要求的机制（FR-019 边界：无新服务/新命令/第二分类数据文件/自动提交/网络依赖；`docs/` 与既有 spec 目录零触碰）；46 文件均落 EAS 成员∪规格子树证据类；SC-010 字面包含差 37 路径属框架阶段记账/driver 槽位/spec-tree workflow 制品，已披露（其准则问题归 F1）。**回归**——14 模块定向集与 smoke 复跑按名字级基线对照零新增失败；镜像全量 `--check` rc 0；`test_docs_evidence_gate.py` 39/39 保持绿；既有断言零削弱。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（registry 129 行与 feature detail 一致） | `closure-acceptance-check.py` 读数 |
| `final_path` record, copied verbatim (7/7) | pass **5** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **5** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/129-docs-evidence-gate --repo . --json-out .specify/specs/129-docs-evidence-gate/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 35 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐）；`flow_class=execution`。`final` 路径 5 条 = SC-001…SC-005（全 `pass`）；SC-006…SC-010 为 supporting（SC-010 `partial` 带五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 open/deferred 任务行（35 `[X]` / 0 open）；(b) 评审两记录已产出（本文件 + `code-review.md` + 阶段证据）；(c) 当前 `code-review.md` 无 `blocking` 条目（0，gate allow）；(d) 无 `final` 路径判据处于 blocked/deferred/fail/partial（5/5 pass，无需 waive）——**全部成立**。按无人值守 disposition（owner：`templates/feature-details-template.md` § The `Implemented → Ready for Review` gate）本运行**停在迁移之前**、如实报告；`blocking-unresolved` 不适用；两载体状态保持 `Implemented`（本阶段派发写面为 `review.md` + `test-evidence/` + wrap-up 记账，不含 registry 翻转，同 123 先例）。

## 3. Findings（Process segment — problems & improvement targets）

### F1 — 闭环包含性声明（SC-010）在驱动线上必然与强制框架阶段记账路径相撞（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: `.specify/specs/129-docs-evidence-gate/verification.md:64-71`；`.specify/specs/129-docs-evidence-gate/requirements.md:220`（SC-010）；准则 owner `shared/guidelines/closed-set-claims.md`（absolute: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/129-docs-evidence-gate/shared/guidelines/closed-set-claims.md`）
- **Evidence** (verbatim quote):

  ```
  SC-010_status=partial
  SC-010_blocked_at=2026-12-16 (non-environment; literal allowed set = 22 EAS named U named spec-subtree evidence class (test-evidence/, notes/, coverage-baseline.txt) does not explicitly include framework stage-accounting records, the driver slot baseline-failed.txt, or spec-subtree workflow artifacts (requirements.md/checklists/checkpoints))
  SC-010_why_reduced_insufficient=reduced reading covers only this line authored product and evidence changes; the literal change_set minus allowed_set = 37 paths (27 framework stage-accounting records, 9 spec-tree workflow artifacts, 1 driver slot file) written by existing stage/accounting machinery and carried by driver commits, so literal containment emptiness does not hold for them and the reduced reading cannot substitute
  ```

- **Why it's a problem**: the closed-set containment claim demands literal emptiness of `change_set − allowed_set`, but every driver-dispatched line carries mandatory framework stage-accounting records (session/feedback/exec-quant/retention/observer), the driver-slot failure-name baseline and spec-tree workflow artifacts outside the plan-declared allowed set — so the criterion resolves to `partial` on the supporting path with a five-field ladder and an `unblock` that needs an owner ruling (same disclosed form as 123 SC-007 / 125 SC-009). The criterion is structurally unsatisfiable as written, so each line spends a full adjudication cycle on it.
- **Proposed fix**: `shared/guidelines/closed-set-claims.md` (owner) to declare a standard closed **stage-accounting** class (framework accounting records / driver slot files / spec-tree workflow artifacts) that a containment claim may name by reference, and mirror the exclusion sentence into `templates/requirements-template.md` SC guidance.

### F2 — review 派发写面枚举与组合的双记录规则不一致（P1；124 F2 复发，第 4 次）

- **Severity**: P1
- **Category**: Command Prompt
- **Location**: review 派发 brief（运行时 prompt `prompt-review.md` 第②段；external — 临时载荷）；组合 owner `templates/commands/review.md` § Output and placement（`.qoder/commands/speckit.review.md:117`）；先例 `.specify/specs/124-docs-pattern-discipline/review.md:184`（F2）、`.specify/specs/125-gitignore-discipline/review.md:294`（F6）
- **Evidence** (verbatim quotes):

  ```
  唯一写面 = `review.md` + `test-evidence/` 内新增证据 + Wrap-up 记账三步
  ```

  ```
  **Two artifacts.** The process report stays at `REQUIREMENTS_DIR/review.md`, with the structure owned by `.specify/templates/review-template.md`; the code segment record is the separate file `REQUIREMENTS_DIR/code-review.md`.
  ```

- **Why it's a problem**: with `triage=run` the composition obliges `REQUIREMENTS_DIR/code-review.md` (plus two verifiable carriers), while the dispatch brief's write surface enumerates only `review.md` + `test-evidence/` + wrap-up; every review line has to re-adjudicate the conflict, write the extra record and disclose a deviation (123 F5 / 124 F2 / 125 F6 — now the fourth occurrence, each costing the same toll).
- **Proposed fix**: `skills/external/sdd-loop-driver/references/stage-prompts.md` review dispatch block: enumerate the write surface as `review.md` + `code-review.md`（`triage=run`）+ `test-evidence/review-*` + wrap-up records, and name which stage lands the feature-detail `## Latest Review` entry and the registry flip.

### F3 — loop-state snapshot 对 `-rN` 重试与 integrator label 恒读 INCOMPLETE（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/129-docs-evidence-gate/checkpoints/03-plan.md:8`、`06-analyze.md:8`、`07-implement.md:8`；引擎 `skills/external/sdd-loop-driver/scripts/loop-state.py`
- **Evidence** (verbatim quote):

  ```
  - loop-state snapshot: `.specify/specs/129-docs-evidence-gate/test-evidence/loop-state-implement.json` → `loop_state=INCOMPLETE`（`exit-zero-incomplete`，`implement-integrate` label 渲染差异，同 plan-r2/analyze 形态；阶段 U4 判 PASS）
  ```

- **Why it's a problem**: the snapshot engine renders `sentinel_literal(label)` (`PLAN-R2-DONE` / `ANALYZE-INTEGRATE-DONE` / `IMPLEMENT-INTEGRATE-DONE`) while the dispatch uses the canonical stage sentinel (`PLAN-DONE` / `ANALYZE-DONE` / `IMPLEMENT-DONE`); the stage passes U4 but its loop-state snapshot records a false `INCOMPLETE` — three times on this single line (plan-r2, analyze-integrate, implement-integrate), so the snapshot readout cannot be trusted across retry/integration labels.
- **Proposed fix**: `skills/external/sdd-loop-driver/scripts/loop-state.py`: derive the expected sentinel from a canonical per-stage map (or strip `-rN` retry suffixes and `-integrate` label suffixes) before `sentinel_literal()`; add a unit test in `tests/unit/test_loop_state_engine.py`.

### F4 — `pre-analyze-check.py` 无 checklist 阶段域（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/129-docs-evidence-gate/test-evidence/checklist-gates.txt:26,30`；引擎 `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage {requirements,plan,tasks}`）
- **Evidence** (verbatim quote):

  ```
  pre-analyze-check.py: error: argument --stage: invalid choice: 'checklist' (choose from 'requirements', 'plan', 'tasks')
  ```

- **Why it's a problem**: the checklist stage is in the fixed stage chain, yet the deterministic pre-analyze engine has no `checklist` domain, so each line records a tool-coverage miss (usage exit 2) and U4 must accept a usage error as non-failure (checkpoint 05; same reading on 124/125) — one of six stages has no deterministic gate.
- **Proposed fix**: add a `checklist` stage domain to `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` (checklist artifact presence + structure/readings) or declare the missing domain explicitly as not-applicable in `references/stage-prompts.md` and the U4 checklist.

### F5 — `targeted-set-v1` 的模块 stem 腿对证据类改动路径退化（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`；TB-05 owner `contracts/test-budget.md`
- **Evidence** (verbatim quote):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

- **Why it's a problem**: for a docs/evidence-only stage delta the module-stem leg matches generic words (`verification`, `implement`, evidence file stems) across a broad slice of the corpus — this line's literal reading selects 231 rule-(a) + 42 rule-(b) files out of 654 candidates (123 documented 244); the fixed selector therefore cannot be applied literally on any review stage, and each review must re-adopt a sibling precedent and explain the deviation in its E3 `selection_basis`.
- **Proposed fix**: restrict the stem leg to executable/code suffixes (`.py`, `.sh`, ...) or exclude `.md`/evidence paths from it in the TB-05 owner contract and its carrier tests; keep the full-path substring leg for documentation cross-references.

### F6 — 无人值守派发不携带 run-determination 源参数，四轴恒 `not_evaluated`（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/session/20261216T090558Z-run-determination-speckit-analyze-r20261216t075246z-129a.md:9`（同型记录覆盖 requirements…implement 每阶段）；引擎 `.specify/scripts/python/run-determination.py`；派发 `skills/external/sdd-loop-driver/references/stage-prompts.md`
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.analyze run=r20261216T075246Z-129a token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: every wrap-up record on this line (requirements → analyze) records all four axes `not_evaluated` because the dispatch payload carries no session/token/elapsed/declared-check source args; the improve-flow sensor receives no signal from any stage, so the Run Determination mechanism degenerates to a placeholder on driver lines.
- **Proposed fix**: `skills/external/sdd-loop-driver/references/stage-prompts.md` (dispatch skeleton) to pass the stage-runner stream-json session file / event counts and elapsed ms to `run-determination.py --session-file/--session-rows/--tool/--elapsed-ms`, or have `stage-runner.sh` emit them into the stage evidence for the stage's wrap-up call.

## 4. What Worked — Preserve (Brief)

- 两阶段式 analyze 回环（R1 检测 + 独立验证波 + repair-r1 → R2 全量重跑 + 确定性归并）令 3 条确认 HIGH 在 implement 之前全部闭合，且 PLAN-EDIT minor 申报 + `audit-plan-changes` 复核实为可复算。
- 守卫先行 + 红先全量证据：T004/T005 在改任何引擎之前跑出 23 个 missing-subject 失败并写成五键红跑块，实现后 39/39 绿；守卫不依赖网络、只用 `tmp_path` + `git init`。
- 记录式硬门（115）的载荷 + 身份行 + 收尾树复跑 + 收口后包含性守卫四件套在 U4 一次判清；END 重写只改一行且可审计。
- 等长掩码散文视图（`prose_view`）保偏移、字段从原始行解析；`plan_baseline_update` 的确定性顺序 + note 保留 + 幂等；两者都有直接行为断言钉住。
- targeted-set-v1 的 E3 行 + names-out + `comm -13` 名字级基线对照在本线每个阶段都留下可复算读数；review 段据此在 8 秒内完成 14 模块回归复测。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

（无 Template 类建议；F1 的模板侧杠杆归入 5.4。）

### 5.2 Command Prompt Improvements

- **review 派发写面去二义（含 `code-review.md` 与载体落账）** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（review 派发块）。Change: 写面枚举 `review.md` + `code-review.md`（`triage=run`）+ `test-evidence/review-*` + wrap-up 记账，并指名 `## Latest Review` 与 registry 翻转的落账阶段。Source: F2。Expected impact: 每次评审不再裁定写面冲突（124 F2 / 125 F6 复发闭合）。

### 5.3 Automation / Script Improvements

- **loop-state 哨兵渲染感知重试/integrator label** — Target: `skills/external/sdd-loop-driver/scripts/loop-state.py`（+ `tests/unit/test_loop_state_engine.py`）。Change: 以按阶段规范哨兵映射（或剥离 `-rN` / `-integrate` 后缀）替代裸 `sentinel_literal(label)`。Source: F3。Expected impact: 重试与集成阶段不再产出假 `INCOMPLETE` 快照。
- **pre-analyze 补 checklist 阶段域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`。Change: 增加 `--stage checklist` 域（清单产物存在性与结构读数）或把缺失域显式记为 not-applicable。Source: F4。Expected impact: 六阶段之一不再只有工具覆盖 miss。
- **run-determination 源参数由 stage-runner 注入** — Target: `scripts/bash/run-tests.sh` 无关；`skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` 的 wrap-up 调用骨架。Change: 把 stream-json 会话文件、事件行数与 elapsed ms 传入 `run-determination.py` 的 `--session-file/--session-rows/--elapsed-ms`。Source: F6。Expected impact: 四轴不再恒 `not_evaluated`，improve-flow 传感器有信号。

### 5.4 Workflow Improvements

- **标准 stage-accounting 排除类** — Target: `shared/guidelines/closed-set-claims.md`（+ `templates/requirements-template.md` SC 区示范）。Change: 由准则 owner 定义按指针引用的 `stage-accounting` 闭合类（框架记账记录 / driver 槽位名单 / spec-tree 流程制品），特性规格禁止各自手写成员枚举。Source: F1。Expected impact: 变更集闭合判据在驱动线上字面可成立，不再系统性 `partial`（123 SC-007 / 125 SC-009 / 129 SC-010 复发闭合）。
- **targeted-set-v1 stem 腿限定可执行后缀** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md:112` 与 TB-05 owner `contracts/test-budget.md`。Change: 模块 stem 匹配仅对可执行/代码后缀启用（`.py` / `.sh` / …），`.md` 与证据路径只走全路径子串腿。Source: F5。Expected impact: 文档型阶段 delta 不再退化为数百文件的选择集，评审不必逐线重引先例。

### 5.5 Documentation Improvements

（无 Documentation 类建议。）

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | 标准 stage-accounting 排除类 | `shared/guidelines/closed-set-claims.md` + `templates/requirements-template.md` | F1 |
| P1 | review 派发写面去二义 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F2 |
| P2 | loop-state 哨兵渲染感知重试/integrator label | `skills/external/sdd-loop-driver/scripts/loop-state.py` | F3 |
| P2 | pre-analyze 补 checklist 阶段域 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | F4 |
| P2 | targeted-set-v1 stem 腿限定可执行后缀 | `skills/external/sdd-loop-driver/references/efficiency-model.md` + `contracts/test-budget.md` | F5 |
| P2 | run-determination 源参数由 stage-runner 注入 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` + `references/stage-prompts.md` | F6 |
| P2 | 本规格的四处文本收尾（follow-up 编辑） | `.specify/features/129-docs-evidence-gate.md:54,109`（8→9 相位）；`verification.md:61`（376→355 chars）；`tasks.md:169`（补 FR-002）；`contracts/evidence-face.contract.md:15`（tracked 分支去 HEAD 括注） | §2.2 四条 P2 finding |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
