# SDD 评审报告：131-pre-action-structure-review（Pre-Action Structure Review（行动前结构审视））

> **评审区间（REVIEW INTERVAL）**：`REVIEW_BASE=c2e22442c1e101251231015d59c2580d1536c52e`（short `c2e22442c`）；`REVIEW_HEAD=385ea7a2af361e34600997aeb4e119e4f42e6964`（short `385ea7a2a`）。本报告的全部比对按该区间执行；与 implement 记录携带的 `REVIEW_BASE`/`REVIEW_HEAD` 一致（checkpoint 07 / `test-evidence/u4-implement-readings.txt` / 状态脊 § U4 implement）。其后的 `efedfc40c`（implement U4 记录：`HARD_GATE_END_SHA` 重写 + wrap-up 记录）与 `0443848d9`（checkpoint 07 + workspace signature）为 range 外推记录提交，比对固定于 REVIEW_HEAD。
>
> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 implement 阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 131 / `131-pre-action-structure-review` |
| Requirement Name | Pre-Action Structure Review（行动前结构审视） |
| Related Feature | Feature 131 Pre-Action Structure Review（行动前结构审视） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 385ea7a2a` 为空（提交未推送，SSH-only remote 也无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show 385ea7a2a:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `131-pre-action-structure-review` |
| Commit SHA | `385ea7a2af361e34600997aeb4e119e4f42e6964`（short `385ea7a2a`）；评审运行时 HEAD 为 `0443848d9`（checkpoint 07；其后仅 U4/checkpoint 记录提交，比对固定于 REVIEW_HEAD） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/131-pre-action-structure-review` |
| Review Date | 2026-12-18 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x64；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `385ea7a2a`（未推送）；`pyproject.toml` version `0.0.22` |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 424 | `.specify/specs/131-pre-action-structure-review/requirements.md` | 25 FR / 10 SC（final 7 / supporting 3）/ 17 A / 10 RS / 6 EP / 9 条 Clarification Q→A + § Clarified Declared Value Domains；`**Input**` 逐字承载两段原文（63 + 119 chars） |
| plan.md | 424 | `.specify/specs/131-pre-action-structure-review/plan.md` | 26 行 Constitution Check / Decision Tensions T-001…T-003 / Expected Artifact Set 77 成员 / Mirror Obligations / Fact Impact Sweep affected 1 |
| research.md | 95 | `.specify/specs/131-pre-action-structure-review/research.md` | Q1–Q8 / M-01…M-12 实测与设计输入 |
| data-model.md | 158 | `.specify/specs/131-pre-action-structure-review/data-model.md` | E-1…E-11 / I-01…I-13 / V-01…V-16 + state transition |
| quickstart.md | 119 | `.specify/specs/131-pre-action-structure-review/quickstart.md` | S-1…S-4 / 示例 E-1…E-9（逐例前提 + 钉住测试） |
| contracts/ ×4 | 128 | `.specify/specs/131-pre-action-structure-review/contracts/` | 24 条款 C-01…C-24（owner-and-declarations 7 / engine-and-cli 6 / reading-and-degree 7 / scenarios-and-guards 4），各恰一次 |
| feature-ref.md | 104 | `.specify/specs/131-pre-action-structure-review/feature-ref.md` | 9 交付根 / FR→条款 25 行 / SC→证据 10 行 / 镜像映射 / 跨特性边界 / 099 对照 |
| tasks.md | 434 | `.specify/specs/131-pre-action-structure-review/tasks.md` | 38 任务行（全 `[X]`）/ 9 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 24 条款 / Plan-Derived Coverage 79 行 |
| verification.md | 121 | `.specify/specs/131-pre-action-structure-review/verification.md` | 红跑五键块（76 failed）/ SC-001…SC-010 pass / RS-001…RS-003 joint acceptance / smoke 三键 / Completion Gate GATE-1…5 / HARD_GATE 两行 |
| checklists/ ×2 | 148 | `.specify/specs/131-pre-action-structure-review/checklists/` | requirements.md（44）+ requirements-quality-2026-12-18.md（104；40 CHK / 12 类） |
| checkpoints/ 01–07 | 312 | `.specify/specs/131-pre-action-structure-review/checkpoints/` | 7 份阶段 checkpoint（schema 齐备，direction audit 全 `on-track`） |
| test-evidence/ | — | `.specify/specs/131-pre-action-structure-review/test-evidence/` | 阶段证据（guard/red-first/mirror/scope/closure/quickstart/affected-suite/smoke/u4）+ analyze findings 4 份 + merged-report + E3 行（requirements…review） |
| 框架源 ×4 | 1158 | `shared/definitions/pre-action-structure-review-definitions.md`（132）· `shared/declarations/facts/pre-action-structure-review.yaml`（91）· `shared/declarations/contract.yaml`（111，+1 行）· `scripts/python/structure-review-check.py`（824） | 概念含义 owner / 机器读值域 owner / 追加注册行 / 只读确定性判定引擎 |
| 镜像 ×4 | 1158 | `.specify/shared/definitions/pre-action-structure-review-definitions.md` · `.specify/shared/declarations/facts/pre-action-structure-review.yaml` · `.specify/shared/declarations/contract.yaml` · `.specify/scripts/python/structure-review-check.py` | 由 `sync-mirrors.py --write` 生成，与源逐字节一致 |
| 守卫模块 ×5 | 2330 | `tests/contract/test_structure_review_{owner,declarations,judgement,readonly,scenarios}.py` | 81 测试函数（10+10+39+6+16… 合计 81）；红先 76 missing-subject → smoke 81 passed |
| 夹具树 ×48 | — | `tests/fixtures/structure-review/{records,mutations,scenarios}/**` | records 17 / mutations 5 / scenarios 26（11 案 + 2 额外腿） |
| 受钉既有测试 | 508 | `tests/contract/test_declaration_facts.py` | 仅加性 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 并入精确键集断言，既有断言零削弱 |
| 生命周期载体 ×2 | — | `.specify/features/131-pre-action-structure-review.md`（92）· `.specify/features.md`（131 行） | 两载体状态一致 `Implemented`（本评审通过后本趟迁移为 `Ready for Review`） |
| 评审产物 | — | `.specify/specs/131-pre-action-structure-review/review.md` · `code-review.md` | 本报告 + 代码段记录（receipt 99/84/15/0；gate allow） |

## 1. Process Execution Timeline（事实重建）

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（25 FR / 10 SC / 17 A / 10 RS / 6 EP；Feature 131 登记 Draft）；`**Input**` 逐字承载委托两段原文（63 + 119 chars） | commits `ec82931d7` / `9e5867198`；checkpoint 01；`test-evidence/verbatim-check.txt`（两原文逐字节命中）；`requirements.jsonl` | 是（设计内）：`create-new-requirements.sh` 未运行（branch/spec 已由驱动预建，按固定身份手工 scaffold spec dir，同 123/125/127/129 先例）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守自裁；9 条 Q→A 写入 Clarifications + § Clarified Declared Value Domains；reuse-first 复扫维持绑定 131） | commit `692f15bce` / `71b05acf8`；checkpoint 02；`test-evidence/{clarify-gates.txt,clarify.jsonl}`；requirements.md 425 行 | 否（`**Input**` 行逐字节未变） |
| 3 | plan 落盘（plan / research / data-model / 4 契约 24 条款 / quickstart / feature-ref；Decision Tensions T-001…T-003；EAS 77；Fact Impact Sweep affected 1；两载体 Draft → Planned） | commits `e72ff3f9b` / `e132bc47b`；checkpoint 03；`test-evidence/{plan-gates.txt,plan-audit.md,plan.jsonl}` | 否；同作者审计委派 fresh-context（`plan-audit.md`） |
| 4 | tasks 落盘（38 任务行 / 9 相位；Tests Mode ON；绿点 24/24 条款；EAS 77 全归任务；`coverage-baseline.txt` 冻结 787 行） | commits `e50bc3ff8` / `83c8c9b05`；checkpoint 04；`test-evidence/{tasks-gates.txt,coverage-accounting.txt,tasks.jsonl}` | 否；audit-plan-changes `touched_paths=[]` |
| 5 | checklist（40 CHK / 12 类高风险面 / 40/40 追溯锚；既有 `checklists/requirements.md` 未改） | commits `8f3215e26` / `543c83e6a`；checkpoint 05；`test-evidence/{checklist-gates.txt,checklist-selfcheck.txt,checklist.jsonl}` | 否；工具覆盖读数：`pre-analyze-check --stage checklist` 无该阶段算子 → usage exit 2（F2） |
| 6 | analyze R1 检测波：3 只读 worker（a1/a2/a3）→ C0 / H2 / M22 / L17 = 41 条；验证波 2 fresh-context 验证器 → confirm 1（a1-F002）/ reject 1（a1-F001）/ downgrade 0 → repair-r1 `d35ab18fd` 修复 a1-F002（requirements.md 4 行 L317/L331/L351/L364） | `test-evidence/analyze/{a1,a2,a3}-findings.md`；`repair-r1.md`；`repair-r1-gates.txt`（validate-requirements 0/0；三阶段 pre-analyze pass；audit-plan-changes touched=[]） | 是（设计内回环）：requirements 经 repair-r1 4 行替换（25 FR / 10 SC 与语义不变）后登记 E4 rebaseline（prev=e72ff3f9b → new=d35ab18fd；**补记晚于时点，见 F5**） |
| 7 | analyze R2 增量复检（touched-loci + one-hop neighbors；a2/a3 域具名复用哈希 `b0291a6c…` / `4de6101d…`）：新发现 0 条；前轮确认 HIGH 1 条 fixed；终态开放 39 条（22 M / 17 L）全部 `deferred` 转 implement；门判定 **PASS** | `test-evidence/analyze/r2-a1-findings.md`；`merged-report.md` § 2；commit `e2442ccd6`；checkpoint 06（`c2e22442c`）；`analyze.jsonl` E3 `not-run-docs-only` | 否；发布包/输入两条纠正类笔误（36→39；reused-domains 逐文件 sha 补齐）已记入 merged-report §15 |
| 8 | implement pkg1：E2 全量基线一次性冻结（rc 1 / 11277 passed / 285 failed，names 285，sha256 `f30cc04f…`）+ pre-change measurements / verbatim re-check + 5 守卫模块 81 用例 + 48 夹具 + 红跑（exit 1 / 76 failed / 5 passed，全部 missing-subject：61 engine / 8 owner / 5 fact / 1 POST_131 / 1 registration） | commits `b191f4ab8` / `2bb5dceb8` / `d45c159ca`；`baseline-failed.txt`；`red-first-2026-12-18.txt`；`red-first-evidence.md`；verifier pass（checks=14） | 否；E2 baseline 槽位恰一次（selection_basis=full-suite，本评审未消耗任何全量槽位） |
| 9 | implement pkg2：US1+US2（owner 定义 / fact 条目 / 注册行 / `POST_131_FACT_KEYS` 加性扩展 + 引擎核心 / 块-类 / 图与 digest） | commits `0251a29f5` / `18c8972a1` / `e8139ad23` / `047750500`；定向 US1 15 passed、US2 7 passed；verifier pass（checks=11） | 否；披露：T017 `-k schema` 选入单元 schema 测试、T018 同文件先落盘（包内纠正） |
| 10 | implement pkg3：US3+US4+US5（粒度界 / 拒绝行 / ceiling / 顶层 units / supersession / 事实校验 fail-closed） | commits `b9dc523ff` / `251075af1` / `d52c7cee6` / `488204b70`；T021/T022 绿；T024 judgement+readonly 36 passed / 1 failed（镜像腿）+ 场景名册 14 passed；verifier pass（checks=11） | 是（合法瞬时，披露）：T024 镜像腿失败因镜像未生成（T025 在 pkg4，blockedBy T023）；执行者如实记录未伪绿，pkg4 T025 生成 + T028/T033/T034 转绿 |
| 11 | implement pkg4：US6+Polish（四镜像 `--write` + `--check` rc 0 + 4 对 cmp 0；边界/MIEB/指令层；翻转腿 + 变异演练 10 passed；quickstart 实跑；受影响套件 223 passed / 1 skipped / 1 failed（基线内）、`comm -13`=0；SC 收口 + smoke 81 passed exit 0 + Completion Gate；候选树 A2=`0d9a1284f` 补 RS-001..003 行后 closure 读数 `accept`；收尾提交 B=`0086de25b` 同批落 payload + identity + 两载体 `Planned → Implemented`） | commits `6cf783112` / `5ea3541fe` / `e48992a7e` / `461427873` / `0d9a1284f` / `0086de25b`；verifier pass（checks=19）；`closure-verdict.json`（accept，claimed Planned，final 7/7）；`stage-evidence-index.md`（CLOSURE_READING_COMMIT=`0d9a1284f` == `0086de25b^`） | 是（记录式硬门首读 `461427873` 返回 block：缺 `RS-NNN_joint_acceptance=` 行；补 3 行后 A2=`0d9a1284f` 复读 accept、旧 payload 替换、读数与翻转间无提交 — 已披露）；pkg4 另披露 readonly 守卫 `_snapshot_tree` 排除 `.specify/.tmp/`（同既有先例）与 quickstart E-6 fixture 实测 `decision=fail`/`effective-mismatch` 如实记录未改 plan-owned quickstart.md |
| 12 | implement integrate + U4：`385ea7a2a` 加 `closure-verdict-rerun.json`（claimed Implemented，accept）与 HARD_GATE 两行（END=`0d9a1284f`）；U4 在确切树 B（`0086de25b`）独立复跑 closure → `u4-rerun.json` accept；U4 重写 `HARD_GATE_END_SHA=0086de25b`（`efedfc40c`）；`test_closure_hard_gate.py` 14 passed / 2 failed（两失败名均 ∈ E2 baseline 285，comm -13=0）；tasks 38/38 `[X]`；两载体 `Implemented`；wrap-up 记账补跑；checkpoint 07（`0443848d9`） | `u4-implement-readings.txt`；`u4-guard-run.txt`；`u4-rerun.json`；checkpoint 07；`verification.md:119-120` | 否；已知事实①（2 名失败为 master 既有、非本线回归）；END 重写为 115 要求 |
| 13 | review（本次）：代码段 base/head explicit → triage=run（99 changed files）→ start → 8 note → receipt（changed 99 / judged 84 / skipped 15 `generated` / gap 0）→ gate allow（blocking 0 / important 2 / suggestion 2 / question 1 / praise 3）→ capture skipped hat=framework；定向 114 模块 2532 passed / 84 failed（rc 1；84/84 ∈ baseline 285，`comm -13`=0）；smoke 81 passed rc 0；mirror `--check` rc 0 + 4 cmp 0；ARC accept / agree（final_path 7/7）；四条件全真 → 两载体 `Implemented → Ready for Review` 迁移 executed；迁移后 ARC 复跑 claimed Ready for Review → agree | 本文件；`code-review.md`；`test-evidence/{review-selection.txt,review-selection-literal.txt,review-targeted.txt,review-targeted.names.txt,review-new-failures.txt,review-smoke-run.txt,review-mirrors.txt,review-arc.json,review-arc-postmigration.json,review-code-review-steps.txt,review.jsonl}` | 否（派发 brief 的 owned_paths 已含 `code-review.md` 与两载体迁移）；定向集选择：literal selector 对 docs/evidence-only delta 退化（见 F1），按兄弟线先例采用 literal 110 + 4 个相关守卫（记于 `review-selection.txt` 与 E3 `selection_basis`） |

**过程段结论：pass（不阻断）。** 阶段链 requirements → clarify → plan → tasks → checklist → analyze（R1 3 worker + 2 验证器 + repair-r1 + R2 增量复检 + 归并）→ implement（4 包串行 + 逐包独立 verifier 14/11/11/19 + integrate + U4）完整，checkpoint 01–07 齐备且 direction audit 全 `on-track`；各阶段确定性门（validate-requirements / pre-analyze / decomposition / validate-tasks / account-clause-coverage / analyze C-H 门）均通过。**Commission Fidelity**：本评审独立复算 `**Input**` 行（line 10）载荷——两段原文（63 chars / 95 bytes 与 119 chars / 175 bytes）逐字符字节子串命中（`verbatim-check.txt`、`verbatim-check-implement.txt` 均为 PASS，`**Input**` 行 223 chars / 325 bytes），宪法 XXV 未被违反。**裁定先例核查**：121 A-11（零新增运行面机制、守卫落既有 `tests/` 层）——评审区间内新增运行面仅本特性交付的只读引擎 `scripts/python/structure-review-check.py`，守卫是 `tests/contract/` pytest 模块，未被违反；115 记录式硬门（候选树 accept 载荷 + 身份行 + 收尾提交同批翻转 + 确切树复跑 + 包含性守卫 + END 重写）——逐项齐备，未被违反；PLAN CONSTRAINT（plan-owned 制品零触碰）——`audit-plan-changes` 以 spec 相对路径复核 `touched_paths=[]`、`undeclared=false`，E4 rebaseline 事件已登记（prev=e72ff3f9b → new=d35ab18fd），未被违反；analyze repair-r1 仅触碰 requirements.md 4 行且已披露，未被违反。**已知事实核对**：① U4 包含性守卫 2 名失败（`test_u4_additive_readings_present` / `test_in_set_structural_invariants`）均在 `baseline-failed.txt` 285 名内，非本线回归；② 候选树 `0d9a1284f` 读数 `claimed_status=Planned` 为预期差异，U4 在 `0086de25b` 确切树复跑 accept（claimed Implemented），`HARD_GATE_END_SHA` 已重写为 `0086de25b`；③ pkg3 镜像腿瞬时失败、pkg4 三项披露、驱动侧补跑 wrap-up 均如实记录；④ analyze 开放 M/L 39 条 `deferred` 非阻断；⑤ requirements 4 行经 repair-r1 修改并登记 E4；⑥ qodercli 1.1.114 `dfmodel` 不可用改用默认 `DeepSeek-Flash` 为 CLI 观测非缺陷；⑦ audit-plan-changes basename 误判已用 spec 相对路径复核（见 F3）；⑧ tasks 38/38 `[X]`、SC-001…SC-010 均 pass、plan-owned 制品零触碰。

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 0 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 5 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 3 |
| Workflow | 2 |
| Documentation | 0 |

（上表按 §3 过程段 finding F1–F5 计数：Automation 3 = F2/F3/F4；Workflow 2 = F1/F5；另 §2.2 制品段有 3 条 P2 文本级发现，记录在制品段表内、不重复计入 §3 汇总。）

**P0 校验状态**：No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `c2e22442c1e101251231015d59c2580d1536c52e` | `git-delta-review.sh base --spec .specify/specs/131-pre-action-structure-review --since c2e22442c --head 385ea7a2a --json`（`base_source=explicit`） |
| Head commit | `385ea7a2af361e34600997aeb4e119e4f42e6964` | 派发声明的 `REVIEW_HEAD`（运行开始即固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `99` / `84` / `15` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（不重算） |
| Segment verdict | `not-evaluated` | 回执：15 个机器生成的原始捕获/冻结名单文件以法定理由 `generated` 跳过，跳过不计覆盖信用；无 blocking/important 阻断 |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 2 / suggestion 2 / nitpick 0 / question 1 / praise 3；退出 0 |
| Reason, when one applies | 跳过文件全部为机器生成的原始 pytest 捕获/名单（`baseline-failed.txt`、`e2-baseline-run.txt`、`red-first-2026-12-18.txt`、`affected-suite-run*.txt`、`coverage-accounting-implement.txt`、`foundational-collect-only.txt`、`us1…us5-guard-run.txt`、`pkg2-support-guard-run.txt`、`affected-suite-failed*.names.txt`）；其余 84 个实质文档、证据、代码与 48 夹具逐文件判读；`triage=run`（basis：code path in the committed delta——引擎/镜像/6 个测试模块）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`review-code-review-steps.txt` |
| Uncommitted scope | 8 个未提交路径于 receipt 时点（评审自身证据：`review-arc.json`、`review-mirrors.txt`、`review-new-failures.txt`、`review-selection-literal.txt`、`review-selection.txt`、`review-smoke-run.txt`、`review-targeted.names.txt`、`review-targeted.txt`；其后新增的 `review-*.json/md/jsonl` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=8`；披露行在 `code-review.md` |
| Record | `.specify/specs/131-pre-action-structure-review/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：2 条 `important`、2 条 `suggestion`、1 条 `question`、3 条 `praise`、0 条 `blocking`。

- `important` 逐条回应（本条记录为回应，非修改代码）：① `scripts/python/structure-review-check.py:666` 在 `graph_problems` 非空时压掉 `digest-mismatch`，与 C-12「`recorded != recomputed` → finding `digest-mismatch`」及 C-10「多条 finding 可并存」字面不符——**同意**，判为真实契约偏差，非本迁移阻断（`decision=fail` 退出码与 `match=false` 不变，且现有夹具无组合用例），列为后续修复项；② `tests/contract/test_structure_review_declarations.py:344` 只钉住 9 个 C-08 协议常量（`POS_*`、块/unit/行字段名、`FINDING_*` 等未钉）——**同意**，列为后续修复项（补钉或收窄 C-08 允许常量清单）。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 85 成员 = `plan.md` § Expected Artifact Set 77 成员（standard-spec-stage 13 + feature-delivery 61 + pinned-test 1 + lifecycle-target 2）+ 后段阶段产物 8（`checklists/requirements-quality-2026-12-18.md` + `checkpoints/01-requirements.md`…`07-implement.md`） | `plan.md` § Expected Artifact Set（standard，77 成员，lifecycle target present）+ § Project Structure + 阶段规则 |
| Coverage line | `85 / 85` — missing: none | 逐成员存在性（本评审机械复算：EAS 77 路径全在位，另 8 阶段产物在位） |
| Missing members | none | — |
| Segment verdict | `pass` | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/131-pre-action-structure-review/verification.md` | 115 | — | 仍保留「`HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` are left for the implement-integrate (driver U4) step and are intentionally not written here.」，但其下 `## Recorded bounds`（119–120 行）已写入两行；属于 integrate/U4 重写 END_SHA 后未同步删除的陈旧注记（文本级自相矛盾，不影响读数） |
| P2 | `.specify/specs/131-pre-action-structure-review/requirements.md` | 5 | — | 头部 `**Status**: Draft` 与两载体 `Implemented`（原 analyze residue a1-F018 的同类漂移）不一致；需求文本状态行未随 `Planned → Implemented` 刷新 |
| P2 | `.specify/features/131-pre-action-structure-review.md` | 29 | — | 「四形态映射既有词表六码」实列 5 码（`write-conflict` / `dependency-edge` / `single-unit` / `host-no-parallel` / `mechanism-not-yet-landed`），词表第六码 `budget-reserve` 被 FR-016 明确排除为结构形态（analyze residue a1-F016 残留） |

**五维读数**：**完备性** 85/85（EAS 77/77 与 8 个阶段产物均在磁盘且非空，无未展开占位符）；**内部一致性**——FR→条款 25/25（`feature-ref.md`）、条款 C-01…C-24 各恰定义一次（4 份契约 7+6+7+4=24，`[green:]` 24/24 各认领一次）、SC→证据 10/10（`verification.md` 逐条带 `_evidence` 指针且路径全部存在）、两载体状态一致（`Implemented`，本评审后迁移 `Ready for Review`）、OSOT 定义点计数 = 1（概念含义只在 owner 文档；机器读值域只在 facts 条目，非 spec `shared/` 树零第二声明；引擎仅携 C-08 允许常量并经 AST 守卫扫描无域字面量；STR-001…STR-004 只在 requirements § Shared Strings 定义并在契约/任务/夹具以 `[[STR-NNN]]` 或声明引用）；存在 3 条 P2 文本级不一致（见上表，均非阻断）。**可追溯性**——25 FR 全部至少一条任务行引用（FR Coverage 25 行）；38 任务行全 `[X]`（open 0）；`[green:]` 24/24 认领；10 SC 均有状态行与证据指针（`SC-001…SC-007 final` 全 `pass`）；`tasks.md` Plan-Derived Coverage 79 行（77 EAS + 1 affected-pinned-test + 证据落点类）。**依赖与前提**——`plan.md` Execution Premises EP-001…EP-006（plan 阶段 5 verified / 1 unverified=EP-005，implement 后 EP-005 由 `baseline-failed.txt` 实测冻结兑现）；Inherited Blockers 7 行 + 零行读数全部 `not-applicable`；RS-001…RS-010 有 joint acceptance 读数（RS-001…RS-003 `verification.md:78-80` 为 `pass`，RS-004…RS-010 由既有 owner 字节一致/探针/镜像/守卫读数承载）。**验收诚实**——红跑五键块完整（exit 1 / 76 failed，名数一致，evidence 路径存在非空，全部 missing-subject）；smoke 三键恰一组且本评审复跑 81 passed rc 0；SC-001…SC-010 每条 `pass` 均有本次实现 delta 产出的测量证据（guard 运行/镜像 cmp/quickstart/affected-suite/verbatim/clause accounting）；无 P0 级验收不诚实。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `c2e22442c1e101251231015d59c2580d1536c52e` | `git-delta-review.sh base --json`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `385ea7a2af361e34600997aeb4e119e4f42e6964` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base --json` |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_structure_review_owner.py tests/contract/test_structure_review_declarations.py tests/contract/test_structure_review_judgement.py tests/contract/test_structure_review_readonly.py tests/contract/test_structure_review_scenarios.py -q` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（81 passed） | 本评审复跑：`test-evidence/review-smoke-run.txt`（81 passed，exit 0） |
| Smoke evidence path | `.specify/specs/131-pre-action-structure-review/test-evidence/smoke-2026-12-18.txt`（存在且非空；22 行，81 passed exit 0） | `verification.md` § Smoke test record（本评审复跑证据另有 `review-smoke-run.txt`） |
| Scope and regression verdict | **范围**：本区间 99 文件 = 4 框架源 + 4 镜像 + 5 守卫模块 + 48 夹具 + 1 受钉既有测试（仅加性 `POST_131_FACT_KEYS` 并入并集，既有断言零削弱）+ 规格制品/证据/记录类；零新增服务/第二存储/命令面；镜像 `--check` rc 0 + 4 对 `cmp` 0；集成 owner 两树相对实现入口基线逐字节一致；常驻指令层零改动（H2 live 44 / template 43，budget 43008）；MIEB 除负向断言守卫外零引用。**回归**：定向 114 模块（`review-selection.txt`）= 2532 passed / 84 failed / 2 skipped（rc 1），84/84 失败名 ∈ `baseline-failed.txt` 285 名（`LC_ALL=C comm -13` = 0 行，`review-new-failures.txt` 空）；feature smoke 81 passed rc 0；115 硬门载荷 `accept` + identity 一致（`CLOSURE_READING_COMMIT=0d9a1284f` == `0086de25b^`；`u4-rerun.json` accept；`HARD_GATE_BASE_SHA=3ee961a17` / `HARD_GATE_END_SHA=0086de25b`；两载体 `Implemented`） | `review-targeted.txt`、`review-targeted.names.txt`、`review-new-failures.txt`、`review-smoke-run.txt`、`review-mirrors.txt`、`git diff --name-only c2e22442c..385ea7a2a`、`closure-verdict.json` / `u4-rerun.json` |
| Segment verdict | `pass` | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | 无实现段发现：delta 逐项对应 requirements/tasks；范围闭合（违规 0）、集成边界与镜像双身份零漂移、回归零新增失败名、115 硬门读数一致，均在本 delta 中可指认 |

**三判读**：**正确性**——FR-003 的声明 fact 八键值域、FR-008/FR-009 的分类与类-形态约束、FR-010 的八字段图与三良构不变量、FR-012…FR-015 的粒度界与拒绝行、FR-016 的四形态映射、FR-017/FR-018 的读区块/降级、FR-019/FR-020 的 CLI/退出码/只读确定性均由守卫逐项钉住并经本评审 smoke 复跑（81 passed）；T011 红跑 76 failed / 5 passed 全 missing-subject（无 import/regex/fixture 错误），红先绿后可判定；声称的验收证据（red-first / guard 运行 / mirror / flip+mutation / quickstart / affected-suite / smoke / scope-closure / clause accounting）均为本 delta 产出且本评审抽凭。**范围**——99 文件 ⊆ EAS 77 ∪ 规格子树证据类（T030 终态分类：93 路径 = 65 EAS + 28 证据落点类，violations 0；本区间 99 文件含同一集合内的 48 夹具与 6 测试模块）；既有测试唯一修改为 `tests/contract/test_declaration_facts.py` 的 5 行常量+1 行并集（加性）；无新增机制/服务/第二存储。**回归**——114 模块定向集与 smoke 复跑按名字级基线对照零新增失败；镜像 `--check` rc 0；集成 owner 字节一致；`test_structure_review_*` 5 模块 81/81 绿；`test_declaration_facts.py` 等既有钉值保持绿。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（registry 131 行与 feature detail 一致；迁移前读数） | `closure-acceptance-check.py` 读数（`review-arc.json`） |
| `final_path` record, copied verbatim (7/7) | pass **7** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **7** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/131-pre-action-structure-review --repo . --json-out .specify/specs/131-pre-action-structure-review/test-evidence/review-arc.json`（本评审复跑，退出 0） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 38 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐，exit_code=0，evidence_exists=true）；`flow_class=execution`。`final` 路径 7 条 = SC-001…SC-007（全 `pass`）；SC-008…SC-010 为 supporting（全 `pass`，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 open/deferred 任务行（38 `[X]` / 0 open）；(b) 评审两记录已产出（本文件 + `code-review.md` + 阶段证据）；(c) 当前 `code-review.md` 无 `blocking` 条目（0，gate allow）；(d) 无 `final` 路径判据处于 blocked/deferred/fail/partial（7/7 pass，无需 waiver）——**全部成立**。按派发指令与 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本运行在结果提交内**执行**两载体 `Implemented → Ready for Review` 迁移（`.specify/features.md` 仅 131 行 Status 与 Last Updated；`.specify/features/131-pre-action-structure-review.md` Status / Last Updated / Review 阶段条目 / Status Tracking 行；`**Total Features**` 保持 124），并复跑 ARC：`claimed=Ready for Review → verdict=accept → agree`（`test-evidence/review-arc-postmigration.json`）。

## 3. Findings（Process segment — problems & improvement targets）

### F1 — `targeted-set-v1` 的模块 stem 腿对 docs/evidence-only 阶段 delta 退化且会漏掉本特性新守卫（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:112`；owner `contracts/test-budget.md` TB-05；本线读数 `test-evidence/review-selection-literal.txt`
- **Evidence** (verbatim quote):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

- **Why it's a problem**: review 阶段自身 delta（stage_base=385ea7a2a 之后）只有 10 个 docs/evidence 路径（U4 记录 + checkpoint 07），fixed selector 的 literal 产物却是 110 个模块（rule-(a) 72 + rule-(b) 52，含大量无关框架测试），**并且漏掉本线自己的 `tests/contract/test_structure_review_readonly.py`**（该模块不含特性短名/交付面字面量）；评审只能像 128/129 一样手工补 4 个相关守卫并在 E3 `selection_basis` 里解释偏离（本线采 literal 110 + 4 = 114 模块）。
- **Proposed fix**: TB-05 / `efficiency-model.md` §2.3 把 rule-(a) 的模块 stem 腿限定为可执行后缀（`.py`/`.sh`），`.md` 与证据路径只走全路径子串腿；rule-(b) 增补「本 spec 目录下 test-evidence 证据所引测试路径」或特性新守卫目录扫描（`tests/contract/test_<slug>*` 前缀），使 docs-only 的 review 阶段有确定的、不依赖先例的最小集。

### F2 — `pre-analyze-check.py` 无 checklist 阶段域（P2；129 F4 复发）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/specs/131-pre-action-structure-review/test-evidence/checklist-gates.txt:51-52`；引擎 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（`--stage {requirements,plan,tasks}`）
- **Evidence** (verbatim quote):

  ```
  pre-analyze-check.py: error: argument --stage: invalid choice: 'checklist' (choose from 'requirements', 'plan', 'tasks')
  exit=2 — the stage domain is {requirements,plan,tasks}; no checklist operator exists (same reading as the 124 / 125 / 127 / 128 / 129 precedent). Recorded as tool coverage, not a gate failure.
  ```

- **Why it's a problem**: checklist 是固定阶段链中的一环，但确定性 pre-analyze 引擎没有该阶段域，每条线都记录一次工具覆盖 miss（usage exit 2）且 U4 只能把 usage error 当非失败接受——六个阶段之一没有确定性前置门。
- **Proposed fix**: 为 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 增加 `--stage checklist` 域（新 dated checklist 存在性/结构读数），或在 `references/stage-prompts.md` 与 U4 清单里把缺失域显式记为 not-applicable 并去掉 `python -m` 于 usage 错误的噪音。

### F3 — `audit-plan-changes.py` 对 basename `plan.md` / `research.md` 的 plan-owned 匹配会误伤同名路径（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py:57-64`（`pathspecs` 对无斜杠名称生成 `:(glob)**/%s`）；同文件 `:104-107`（`covered()` 以 `basename in line` 匹配声明）
- **Evidence** (verbatim quote):

  ```
  def pathspecs(owned):
      specs = []
      for name in owned:
          name = name.rstrip("/")
          if "/" in name:
              specs.append(name)
          else:
              specs.append(":(glob)**/%s" % name)
              specs.append(":(glob)**/%s/**" % name)
      return specs
  ```

- **Why it's a problem**: 传 basename 形态的 plan-owned（`plan.md` / `research.md`）时，`:(glob)**/plan.md` 会匹配 `templates/commands/plan.md`、`templates/commands/research.md` 等框架同名文件；本线以 basename 调用时被误判有 plan-owned 触碰，改用 spec 相对路径复核才得 `touched_paths=[]`（`/tmp` 复核读数：`touched_paths=[]`、`uncommitted_paths=[]`、`undeclared=false`、`classification=none`）。每条 plan_constraint 线都可能重复遇到同一误报。
- **Proposed fix**: `audit-plan-changes.py` 要求或规范化 plan-owned 为 spec 相对路径（无斜杠名称拒绝或解析为 `<spec-dir>/<name>`），并为该情形加单测；同时把 `covered()` 的 basename 模糊匹配收紧为路径边界匹配。

### F4 — 无人值守派发不携带 run-determination 源参数，四轴恒 `not_evaluated`（P2；129 F6 复发）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: `.specify/session/20261218T044419Z-run-determination-speckit-implement-r20261218t024027z-131a.md:9`（同型记录覆盖 requirements…implement 每阶段）；引擎 `.specify/scripts/python/run-determination.py`；派发 `skills/external/sdd-loop-driver/references/stage-prompts.md`
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.implement run=r20261218T024027Z-131a token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: 本线每个阶段（requirements → implement）的 wrap-up run-determination 记录四轴全为 `not_evaluated`，因为派发载荷未携带 session/token/elapsed/declared-check 源参数；improve-flow 传感器从本线拿不到任何信号，Run Determination 机制在驱动线上退化为占位。
- **Proposed fix**: `references/stage-prompts.md`（派发骨架）把 stage-runner stream-json 会话文件/事件行数与 elapsed ms 传给 `run-determination.py --session-file/--session-rows/--tool/--elapsed-ms`，或让 `stage-runner.sh` 把这些值写入阶段证据供 wrap-up 调用。

### F5 — E4 plan-rebaseline 事件登记晚于时点一个阶段（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: external — 运行时状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/131-pre-action-structure-review.md:565`（§ PLAN REBASELINE §3.6，非仓库内路径，故不具 repo-relative 形式）
- **Evidence** (verbatim quote):

  ```
  - 驱动披露（纠正类，事后补记）：该事件本应在 repair-r1 U4 即记入 E4，驱动当时遗漏、在 review 派发前补登；期间 implement 的 `audit-plan-changes` 以 touched_paths=[] 证实 plan-owned 制品零变更，且 implement 提示词沿用的 PLAN CONSTRAINT 块按 e72ff3f9b 锚点判定亦无 plan 触碰，实质无下游影响；自 review 起使用最新锚点 d35ab18fd
  ```

- **Why it's a problem**: repair-r1 改了 requirements.md 4 行（SC-010 基线定义）后，E4 rebaseline 事件应在 repair-r1 U4 当趟登记；实际遗漏到 review 派发前才补记，期间 implement 以过期锚点 `e72ff3f9b` 运行 PLAN CONSTRAINT 判定（本例因 plan-owned 零触碰未造成后果，但若中间有 plan 触碰，约束判定会以旧锚点为基线）。
- **Proposed fix**: `skills/external/sdd-loop-driver/references/stage-prompts.md` 的 repair-r1 U4 清单增加「触碰 FR/SC/requirements 文本即登记 E4 rebaseline（prev/新 baseline + 语义差异摘要）」的必填读数，并由 U4 机械复读 `git diff --name-only <prev>..HEAD -- <req>` 触发。

## 4. What Worked — Preserve (Brief)

- 两阶段式 analyze 回环（R1 3 只读 worker + 独立验证波 + repair-r1 → R2 增量复检 + 确定性归并）唯一确认 HIGH（SC-010 失败名基线定义）在 implement 前闭合，R2 新增 0 条，且 a2/a3 域以具名哈希复用具可复核。
- 守卫先行 + 红先全量证据：5 守卫模块 81 用例在实现前跑出 76 个 missing-subject 失败（61 engine / 8 owner / 5 fact / 1 POST_131 / 1 registration，无 import/regex/fixture 错误）并写成五键红跑块，实现后 smoke 81/81 绿。
- 记录式硬门（115）的载荷 accept + 读数身份行（`CLOSURE_READING_COMMIT` == 收尾提交 `^`）+ 收尾提交同批两载体翻转 + 确切树 U4 复跑 accept + 包含性守卫 14 passed / 2 baseline-known failed + END 重写四件套一次判清。
- 声明值路径由变异副本与单值 diff 守卫钉住（五变异副本各恰改一 leaf；margin-half → exit 1，越域 → exit 2，ceiling-two 改变上限决策，slot fact 变异不改变结构 ceiling），翻转腿复用同一 `assert_judgement` helper 断言 `AssertionError`。
- 集成边界守卫用固定 `git cat-file blob c2e22442c:…` 基线（不看移动 HEAD），镜像由 `sync-mirrors.py --write/--check` 双次零漂移 + 四对 `cmp` 0；常驻指令层 H2/budget 钉值原位。
- targeted-set-v1 的 E3 行 + names-out + `comm -13` 名字级基线对照在本线每个阶段留下可复算读数；本评审定向 114 模块 75.8s 完成、smoke 8.1s。

## 5. spec-kit / SDD Improvement Recommendations

### 5.2 Command Prompt Improvements

- **派发骨架携带 run-determination 源参数** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（+ `stage-runner.sh`）。Change: 把 stream-json 会话文件、事件行数与 elapsed ms 传入 `run-determination.py` 的 `--session-file/--session-rows/--elapsed-ms`。Source: F4。Expected impact: 四轴不再恒 `not_evaluated`，improve-flow 传感器有信号。
- **repair-r1 U4 必填 E4 rebaseline 读数** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（repair-r1 U4 清单）。Change: 触碰 requirements 文本即机械复读 `git diff --name-only` 并登记 E4 rebaseline。Source: F5。Expected impact: PLAN CONSTRAINT 锚点不再滞后一个阶段。

### 5.3 Automation / Script Improvements

- **`audit-plan-changes.py` 规范化 plan-owned 路径** — Target: `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py`（`pathspecs` / `covered`）。Change: 拒绝或解析无斜杠名称到 `<spec-dir>/<name>`，并收紧 basename 模糊匹配；补单测。Source: F3。Expected impact: basename 调用不再误伤 `templates/commands/{plan,research}.md`。
- **`pre-analyze-check.py` 补 checklist 阶段域** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`。Change: 增加 `--stage checklist` 域或显式 not-applicable 声明。Source: F2。Expected impact: 六阶段之一不再只有工具覆盖 miss。

### 5.4 Workflow Improvements

- **`targeted-set-v1` stem 腿限定可执行后缀并覆盖特性新守卫** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md:112` 与 TB-05 owner `contracts/test-budget.md`。Change: rule-(a) stem 腿只对 `.py`/`.sh` 启用；rule-(b) 增补 `tests/contract/test_<slug>*` 前缀或 spec 证据引用的测试路径。Source: F1。Expected impact: docs/evidence-only 阶段（review 自身）不再退化为上百无关模块且不遗漏本线守卫。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P2 | `targeted-set-v1` stem 腿限定可执行后缀并覆盖特性新守卫 | `skills/external/sdd-loop-driver/references/efficiency-model.md` + `contracts/test-budget.md` | F1 |
| P2 | pre-analyze 补 checklist 阶段域 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | F2 |
| P2 | `audit-plan-changes.py` 规范化 plan-owned 路径 | `skills/external/sdd-loop-driver/scripts/audit-plan-changes.py` | F3 |
| P2 | 派发骨架携带 run-determination 源参数 | `skills/external/sdd-loop-driver/references/stage-prompts.md` + `stage-runner.sh` | F4 |
| P2 | repair-r1 U4 必填 E4 rebaseline 读数 | `skills/external/sdd-loop-driver/references/stage-prompts.md` | F5 |
| P2 | 代码段 2 条 important 的后续修复（`digest-mismatch` 抑制；C-08 常量全量钉住） | `scripts/python/structure-review-check.py:666`（+ `.specify/` 镜像）；`tests/contract/test_structure_review_declarations.py:344` | §2.1 important ①② |
| P2 | 本规格的 3 处文本收尾（follow-up 编辑） | `verification.md:115`（陈旧 HARD_GATE 注记）；`requirements.md:5`（Status Draft）；`.specify/features/131-pre-action-structure-review.md:29`（六码/5 码） | §2.2 三条 P2 finding |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125/129 先例的具名建议标题，故无 register 登记义务；F5 的 location 为 external 运行时状态脊并已注明理由。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: No P0 findings raised; the P0 independent-validation pass is vacuously satisfied.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

## Post-review remediation (2026-12-28)

- The `digest-mismatch` suppression bug was fixed in `scripts/python/structure-review-check.py` (+ mirror); the graph test now expects both `graph-well-formedness` and `digest-mismatch`.
- `tests/contract/test_structure_review_declarations.py` now pins the full C-08 protocol/position constant set.
- `tests/contract/test_structure_review_owner.py` records the declared single-row removal from `flow-class-definitions.md` caused by the draw-diagram migration (`9676c0893`).
