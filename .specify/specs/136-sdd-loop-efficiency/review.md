# Specification-Driven Development (SDD) Process Review Report: SDD Loop Efficiency（SDD 循环效率）

REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d
REVIEW_HEAD=216987e95b044164a96f2046f41b4060578d09dc

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 的四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的确定性会话产出；评审区间 `REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` → `REVIEW_HEAD=216987e95b044164a96f2046f41b4060578d09dc`。`REVIEW_HEAD` 之后的 3 个提交（`b1c159d56` U4 reading / `fa285cf42` U4 evidence archive / `3fb8f02df` checkpoint 07）为 driver 记录提交，仅核对不计入实现 delta。
>
> **本评审结论：blocked（不通过）。** 制品段 1 条 P0（A1）、实现段 1 条 P0（I1）、代码段 1 条 `blocking` → gate=deny，`blocking-unresolved`；`Implemented → Ready for Review` 迁移 **refused**，两载体保持 `Implemented`，未写迁移后 ARC。根因：评审定向集对照冻结基线（289 名）发现 **1 条新增失败** `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`，由本特性新增行 `skills/external/sdd-loop-driver/references/state-awareness.md:212`（CB-10 句含「阈值」并与 `CB-10` 中的 10 同现）触发既有 C-82 阈值单一文件守卫；implement 的 GATE-1 24 模块手工套件未包含该模块，故未发现。详见 §2.2、§2.3、§2.1 与 §3。
>
> 四段判决保持分列：过程段 `pass`（P0 0 / P1 1 / P2 4）；制品段 `blocked`（P0 1 / P2 5）；实现段 `blocked`（P0 1）；代码段 `blocked`（gate deny，1 blocking / 1 important / 2 suggestion / 4 praise）。两套严重度家族不折算、不映射。本评审由独立于 requirements→clarify→plan→tasks→checklist→analyze→implement 各阶段执行体的新会话（fork 进程）运行，同作者检测门不触发。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 136 |
| Requirement Key | `136-sdd-loop-efficiency` |
| Requirement Name | SDD Loop Efficiency（SDD 循环效率） |
| Related Feature | Feature 136 SDD Loop Efficiency（SDD 循环效率） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：`git branch -r --contains 216987e95` 为空；分支无 upstream（`git rev-parse --abbrev-ref @{u}` 报 `no upstream configured`），未 push。以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `136-sdd-loop-efficiency` |
| Commit SHA | `216987e95b044164a96f2046f41b4060578d09dc`（short `216987e95`，REVIEW_HEAD；运行 start 时 HEAD 为 `3fb8f02df`，后 3 个 driver 记录提交不在区间内） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/136-sdd-loop-efficiency` |
| Review Date | 2026-12-23 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x86_64（5.10.134-15.2.al8.x86_64）；bash；`/usr/bin/python3` 3.11.11 + pytest 8.4.2；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `216987e95`（未推送） |

### Artifact Inventory

| Artifact | Lines | Path (repo-relative) | One-line Summary |
|----------|------:|----------------------|-------------------|
| requirements.md | 369 | `.specify/specs/136-sdd-loop-efficiency/requirements.md` | 23 FR / 8 SC（final 5 / supporting 3）/ 13 Shared Strings / 13 A / 7 RS / 8 EP / 2 OQ resolved / 9 Clarifications；`**Input**` 283 chars / 453 bytes / SHA-256 `f7c47ced…2ade` 逐字 |
| plan.md | 573 | `.specify/specs/136-sdd-loop-efficiency/plan.md` | 26 行 Constitution Check 全 Pass / Decision Tensions T-001…T-003 / EAS standard 50 成员 / Mirror Obligations / FIS F-1…F-25（affected 3）/ 12 项 Inheritance 处置 |
| research.md | 209 | `.specify/specs/136-sdd-loop-efficiency/research.md` | M-01…M-15 实测 + R-01…R-13 裁决（含 R-13 域前缀契约取舍） |
| data-model.md | 190 | `.specify/specs/136-sdd-loop-efficiency/data-model.md` | 12 实体 / 14 不变量 / 16 校验规则 |
| contracts/ ×4 | 51/49/38/44 | `.specify/specs/136-sdd-loop-efficiency/contracts/` | 46 条款：PD-01…PD-09 / CB-01…CB-14 / PA-01…PA-13 / TI-01…TI-10（域前缀 `md-none`，plan R-13/PA13 已披露；register `REC-080-03` open） |
| quickstart.md | 166 | `.specify/specs/136-sdd-loop-efficiency/quickstart.md` | S-1…S-10 可执行验证场景 |
| feature-ref.md | 120 | `.specify/specs/136-sdd-loop-efficiency/feature-ref.md` | 交付根 / 镜像映射 / FR→条款 23/23 / SC→证据 8/8 |
| tasks.md | 448 | `.specify/specs/136-sdd-loop-efficiency/tasks.md` | 47 任务行全 `[x]`（0 open / 0 deferred）/ Tests Mode ON / Clause Coverage 46 行 / Plan-Derived Coverage 50 / GATE-1…GATE-6 / DoD-1…DoD-9 |
| verification.md | 187 | `.specify/specs/136-sdd-loop-efficiency/verification.md` | SC-001…SC-008 状态行与证据哈希绑定（8/8 哈希复核一致）/ 5 个 red-run 块 / smoke record / 变异演练 / GATE-1…GATE-6 / `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA` |
| checklists | 2 files | `.specify/specs/136-sdd-loop-efficiency/checklists/` | `requirements.md` + dated `requirements-quality-2026-12-23.md`（40 条 CHK001…CHK040） |
| checkpoints | 7 files | `.specify/specs/136-sdd-loop-efficiency/checkpoints/` | 01-requirements … 07-implement，含五问方向审计与 5b published-state check |
| analyze bundle | — | `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/` | R1（C0/H3/M13/L10）→ 3 verifier 3/3 confirm → repair-r1 → R2（C0/H0/M15/L9，24 residue deferred）→ merged-report |
| test-evidence | — | `.specify/specs/136-sdd-loop-efficiency/test-evidence/` | 红跑/守卫/变异/范围闭合/镜像/中性/调用读数/分析/复核证据及本评审 `review-*` 证据 |
| Lifecycle carriers | — | `.specify/features.md`（136 行）· `.specify/features/136-sdd-loop-efficiency.md` | 两载体状态一致 `Implemented`（本评审 blocked，迁移 refused，保持不变） |
| Review outputs | — | `.specify/specs/136-sdd-loop-efficiency/review.md` · `code-review.md` · `test-evidence/review-*` | 本报告 + 代码段记录（receipt 130/104/26/0；gate deny；verdict blocked） |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements 落盘（23 FR / 8 SC / 7→13 STR after clarify / 13 A / 7 RS / 8 EP；固定身份手工 scaffold；`**Input**` 283 chars 逐字） | commits `5c86e78c4` / `0e52aba51`；checkpoint 01；`test-evidence/{verbatim-check,requirements-validator,flow-class-lookup,measurements-2026-12-22}.txt`；validator 0/0 | 是（设计内）：`create-new-requirements.sh` 未运行（固定身份预建）；E3 `not-run-docs-only` |
| 2 | clarify（Mode A 无人值守；9 条追加裁决；Shared Strings 7→13；`reentry-required` 键集与 `spine_next_action`；WG-19 / `serial-unjustified`；§2.9 owner；Q-01/Q-02 resolved） | commits `6d979ad19` / `47b098e93`；checkpoint 02；`test-evidence/{clarify-gates,clarify-binding-rescan,clarify-owner-facts}.txt` | 否 |
| 3 | plan 落盘（26 Constitution Check 全 Pass / T-001…T-003 / EAS standard 47→50 after repair / Mirror Obligations / FIS F-1…F-25 affected 3 / EP-001…EP-008 / Inherited Blockers 19 行逐条 disposition；4 契约 46 条款 / data-model / quickstart / feature-ref；两载体 Draft → Planned；两席同作者只读审计） | commits `5095ee81f` / `62bb73248` / `6f839cd11`；checkpoint 03；`test-evidence/{plan-gates,plan-audit,plan-measurements,plan-sweep}.txt` | 否（披露：契约域前缀 `md-none` 与 register `REC-080-03`；PLAN CONSTRAINT 于 U4 登记） |
| 4 | tasks 落盘（47 任务行 / 8 相位 / Tests Mode ON / Clause Coverage 46 行 / Plan-Derived Coverage 50 / coverage-baseline 冻结）；`goal-utils handoff-decision` 47>10 → handoff：建 Anchor/Team/`handoff.md` + 引擎 `handoff_ref` | commits `e7bdadb7a` / `b8b2d995d`；handoff `88ed7b904`；checkpoint 04；`tasks.jsonl`；`handoff-territory-check.txt` | 否（披露：派发提示「US1…US4 = 四方向」与 requirements 六故事不符，按 requirements 纠正；handoff-governance 产物纳入 EAS 于 repair-r1） |
| 5 | checklist（40 CHK / 7 类高风险面 / FR 23/23 + SC 8/8 / 46 条款引用；`validate-checklist` exit 0 status ok 40 items 40/40 traceable；既有 `checklists/requirements.md` 原样） | commits `8b28e78d5` / `1aaba9437`；checkpoint 05；`test-evidence/{checklist-gates,checklist-spec-readings,checklist-selfcheck}.txt` | 否（工具覆盖读数：`pre-analyze --stage checklist` 无算子） |
| 6 | analyze R1：3 并发只读 worker（a1/a2/a3）→ C0 / H3 / M13 / L10（26 条）→ 3 fresh-context 验证器 confirm 3 / downgrade 0 / reject 0 → repair-r1 关闭 3/3 确认 HIGH（`1e7768891`：两处 SHA-256 宿主入 requirements、SC-008 allowed-delta 封闭五类、EAS 47→50 补 handoff-governance、handoff Task Reference 拆分）→ E4 rebaseline `cb47a6af0` → `1e7768891` → R2 全量复跑（3 并发）C0 / H0 / M15 / L9，24 条全部 deferred，gate PASS | `test-evidence/analyze/{a1,a2,a3,r2-a1,r2-a2,r2-a3}-findings.md`、`merged-report.md`、3 `.verdict.json`；`repair-r1.md`、`repair-r1-gates.txt`、`repair-r1-plan-edits.txt`（11 条 PLAN-EDIT 全 minor）；checkpoint 06（`03dd0f99f`） | 是（设计内回环）：repair-r1 触碰 3/3 声明域 → R2 全量复跑强制 |
| 7 | implement PKG-0（wp01）：E2 唯一全量 baseline 槽位（rc 1 / passed 11752 / failed 289 / skipped 4；`baseline-failed.txt` 289 名 sha256 `173115be…7c3d`）+ 条款覆盖/闭集/verbatim/前提漂移读数 | commits `7e30d4cf5` / `da6bd854c` / `a1a69de2f` / `506ebf533` / `dc1de57f7`；`test-evidence/{baseline-slot,e2-baseline-run,closed-set-baseline,coverage-accounting}.txt`；`implement.jsonl` seq=1 | 否（前提漂移：captured `03dd0f99f` vs task premise `a7fce6aa`，实现源零差异） |
| 8 | implement Wave 1（wp02 US1 + wp03 US2，child worktrees 并行，实测 effective=2，2 verifier 全 pass）与 Wave 2（wp04 US3 + wp06 US5 并行 effective=2 + verifier 流水重叠，2 verifier pass）；wp05 US4 依赖边串行（`dependency-edge`）；wp07 US6 镜像/中性/守卫套件；wp08 Polish + wp09 close-out（共 9 包 + 9/9 独立 verifier pass）；GATE-1 24 模块 569 passed / 13 failed 全 ∈ baseline；4 方向变异演练红后字节复原 | `test-evidence/wp-wave-readings.md`、`wp-gate-{plan,preflight}-implement.json`、`us{1..5}-*.txt`、`mutation-drills.md`、`scope-closure.txt`（211 路径 VIOLATION 0，另披露 2 条 driver-observer 机制路径）、`us6-{mirrors,neutrality-scope}.txt`、`guard-suite-current*.txt` | 否（披露：wp05 `dependency-edge`、wp07 `write-conflict`/共享镜像串行 effective=1；candidate C 首落时 `T047` 未闭合，115 报 `no_open_rows=False`，driver `git reset --keep` 回退重落干净 C=`75133ccd3` / close-out B=`216987e95`） |
| 9 | implement close-out：候选树 C（两载体 Planned、tasks 47/47、`closure-verdict.json` accept）→ close-out B（两载体 `Implemented`、`Total Features` 128 不变）；115 U4 六项读数：B 树独立复跑 `u4-rerun.json` accept/Implemented、`HARD_GATE_END_SHA` 重写为 B、`test_closure_hard_gate.py` 14 passed / 2 failed 均 ∈ 289 基线；checkpoint 07 U4 PASS | commits `75133ccd3` / `216987e95`；`closure-verdict.json`、`u4-rerun.json`、`driver-u4-implement-115.json`、`stage-evidence-index.md`、`verification.md`、checkpoint 07 | 否（披露：首候选 C 因 `no_open_rows` 重落；`HARD_GATE_END_SHA` 由 U4 后写提交链更新） |
| 10 | REVIEW_HEAD 之后 driver 记录（不计入 delta）：U4 reading `b1c159d56`（重写 `HARD_GATE_END_SHA`、归档 u4-rerun 与 E3 行）、evidence archive `fa285cf42`、checkpoint 07 `3fb8f02df` | `git log --oneline 216987e95..3fb8f02df`（3 commits） | 否（预期 driver 记录） |
| 11 | review（本次）：区间 03dd0f99f..216987e95（130 changed files）；代码段 non-interactive 链（base explicit → triage=run → start → 8 notes → receipt 130/104/26/0 → gate deny → capture skipped hat=framework）；定向集 95 模块（`--workers 4`）→ rc 1，63 failed / 1760 passed，`comm -13` = **1 NEW failure**；smoke 复跑 10 passed rc 0；ARC accept / agree；四段 过程 pass / 制品 blocked（P0 A1）/ 实现 blocked（P0 I1）/ 代码 blocked（gate deny）；迁移 **refused** | 本文件；`code-review.md`；`test-evidence/review-{selection,selected-paths,guard-suite,failed,new-failures,smoke,receipt-output,report-output,report-json,capture-output,arc-premigration}.txt/json`；`review.jsonl` | 否（写面按 brief 枚举 `review.md`/`code-review.md`/`test-evidence/review-*`/Wrap-up 记录；因 blocked 未执行两载体迁移） |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 2 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 1 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 9 | Quality-of-life. Compounding gains across many specs. |

P0 = 制品段 1（A1）+ 实现段 1（I1）；P1 = 过程段 1（F1）；P2 = 过程段 4（F2–F5）+ 制品段 5（A2–A6）。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 1 / important 1 / suggestion 2 / nitpick 0 / question 0 / praise 4），不进入本表。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 2 |
| Workflow | 3 |
| Documentation | 7 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` | `git-delta-review.sh base --spec .specify/specs/136-sdd-loop-efficiency --since 03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d --head 216987e95b044164a96f2046f41b4060578d09dc`（`base_source=explicit`） |
| Head commit | `216987e95b044164a96f2046f41b4060578d09dc` | 派发表述的 `REVIEW_HEAD`（运行开始固定） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `130` / `104` / `26` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`review-receipt-output.txt`；不重算） |
| Segment verdict | `blocked` | 回执：`blocking_entries=1`、`gap_files=0`、`skipped_files=26`（>0 本会 `not-evaluated`，但 blocking 优先）；`verdict=blocked` |
| Gate verdict | `blocking-unresolved` | `report --summary --file .specify/specs/136-sdd-loop-efficiency/code-review.md`：blocking 1 / important 1 / suggestion 2 / nitpick 0 / question 0 / praise 4；`gate=deny`，退出 1 |
| Reason, when one applies | 1 条 `blocking`：`skills/external/sdd-loop-driver/references/state-awareness.md:212` 新增 CB-10 句含「阈值」并与 `CB-10` 中的 10 同现，触发既有 `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`（C-82，阈值 10 只归 `shared/declarations/facts/goal-team-handoff-threshold.yaml`）；镜像 `.specify/skills/sdd-loop-driver/references/state-awareness.md:212` 同文。26 个跳过均为机器生成的冻结名单/原始捕获（`baseline-failed.txt`、`coverage-baseline.txt`、`e2-baseline-*`、`us*-{red-run,mutation,guard}.txt`、`guard-suite*.txt`、`smoke-evidence.txt`、`driver-u4-gates-*.txt`、`workspace-*.json`、`closure-verdict.json`，法定理由 `generated`）；其余 104 个文件逐文件判读；`triage=run`（130 changed files，12 条 code path）；`capture: skipped hat=framework basis=root owns framework source directories` | 回执逐文件裁决；`triage` 输出；`capture` 输出（`review-capture-output.txt`）；`review-report-output.txt` / `review-report-json.txt` |
| Uncommitted scope | 回执时点 10 个未提交路径（评审自身产物 `test-evidence/review-*` 若干 + 未跟踪 observer `journal.md` + driver 写回 `writeback/T047.yaml`；代码段记录与后续 `review.md`/`review.jsonl`/`review-arc-premigration.json` 同属本次评审产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=10`；同句在 `code-review.md` |
| Record | `.specify/specs/136-sdd-loop-efficiency/code-review.md` | 非交互路径（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | 首轮记录，无轮转 |

代码段发现正文在 `code-review.md`：1 条 `blocking`（上述 I1 的代码面记录）、1 条 `important`（`wp-gate.py:1202` `_effective_write_isolation` 的包级覆盖 plan 级语义由代码与 `test_wg19_package_level_worktree_overrides_plan` 钉住，但 owner 文本 `decomposition-model.md` §12/§13 与 070 `wp-gate.md` WG-19 仅写 "effective `write_isolation`"，未写明包级优先与两端口均为 worktree 的判定；analyze residue a3-F007）、2 条 `suggestion`（WG-19 对 3+ 候选包按对重复产出同文案 finding 可聚合；`test_pd04_adjacent_surfaces_do_not_restate_the_five_categories` 对全部 `agents/` 与 `shared/workflow/` 使用宽中文 regex，未来无关文档措辞可能误红）、4 条 `praise`（真实 `loop-state.py` 子进程夹具 + 字节复原证明；WG-19 从 `serial-reason.yaml` 读取闭集零内嵌码字面量且 fact 缺失 fail-closed exit 2；test-only 合并模型正反/路径穿越/符号链接/越界/成环/fail-closed E6 verdict 夹具；新守卫模块零 skip/xfail、零硬编码绝对路径且 `REPO_ROOT` 由 `__file__` 派生）。

`important` 逐条回应（本条记录为回应，非修改代码）：① `skills/external/sdd-loop-driver/scripts/wp-gate.py:1202` 的 `write_isolation` 粒度文档缺口——**同意**，行为正确且已被测试钉住，判为文档跟进项（在 `decomposition-model.md` §13 与 070 `wp-gate.md` WG-19 明写 package 覆盖 plan、候选对两端均为 `worktree` 才免 reason）；非阻断。`suggestion` / `praise` 不阻断、无需回应。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 60 成员 = plan EAS standard 50 具名成员（11 standard-spec-stage + 24 feature-delivery [13 源/文档 + 11 镜像] + 10 pinned-test + 2 lifecycle-target + 3 handoff-governance）+ `requirements.md` + 2 份 checklist（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-23.md`）+ 7 份 checkpoint（`01-requirements`…`07-implement`） | `plan.md` § Expected Artifact Set（standard，50 成员）+ § Project Structure + 阶段规则 |
| Coverage line | `60 / 60` — missing: none | 逐成员存在性实读复算（EAS 50/50 + 10 阶段产物均在磁盘且非空） |
| Missing members | none | — |
| Segment verdict | `blocked` | 五维判读中「验收诚实」不成立：A1 P0（SC-007/GATE-1 pass 声明与评审实测的新增失败相悖）；A2–A6 P2 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P0 | `.specify/specs/136-sdd-loop-efficiency/verification.md` | 133 / 160 | none | A1: SC-007 pass / GATE-1 zero-new-failure reading is selection-biased (24-module hand-picked suite omits `tests/contract/test_declaration_facts.py`) and contradicted by the review targeted run's 1 new failure (`review-new-failures.txt`) |
| P2 | `.specify/features/136-sdd-loop-efficiency.md` / `.specify/features.md` | 8/92 / 6/144 | none | A2: implement close-out did not update detail Status Tracking (only 4 rows through checklist), detail Last Updated/Latest Review, or the 136 row Last Updated cell (only file header has the implement note) |
| P2 | `.specify/features.md` / `.specify/features/136-sdd-loop-efficiency.md` / `.specify/specs/136-sdd-loop-efficiency/checklists/requirements-quality-2026-12-23.md` | 6,144 / 91 / 7 | none | A3: EAS member count still reads 47 in features.md header/136 row and detail plan tracking row (50 elsewhere); known deferred analyze residue a1-R2-F001 |
| P2 | `.specify/specs/136-sdd-loop-efficiency/requirements.md` | 295 (and 202) | none | A4: SC-001/FR-004 require `test_c11_self_containment_no_runtime_framework_reads` stay green, but the test is a pre-existing baseline failure (`baseline-failed.txt:173`); verification SC-001 pass does not note the inherited baseline reading |
| P2 | `.specify/specs/136-sdd-loop-efficiency/tasks.md` | 6, 29 | none | A5: tasks header still records Related Feature Status `Planned` and `**DoD Status**: pending` after close-out (47/47 `[x]`, carriers `Implemented`) |
| P2 | `.specify/specs/136-sdd-loop-efficiency/verification.md` | 162, 167 | none | A6: GATE-3 reading and Completion Gate verdict keep the draft-boundary state (41/47 `[x]`, 6 pending) with no close-out refresh to 47/47 |

**五维读数**：**完备性** 60/60（EAS 50 成员全部在盘且非空；requirements、2 checked、7 checkpoints 齐全；无占位符残留）。**内部一致性**——46 条款定义行 9+14+13+10=46 各一次，`tasks.md` `## Clause Coverage` 46 行逐条映射 owning task；FR 23/23、SC 8/8 各有条款/证据映射（`feature-ref.md` §3/§4）；SC-001…SC-008 证据哈希 8/8 与磁盘文件一致；两载体同读 `Implemented` 且 `Total Features` 128 = 128 数据行；A2/A3 仍有两载体计数/跟踪行漂移（A2/A3 P2，A3 已在 analyze R2 记为 a1-R2-F001 deferred）。**可追溯性**——23 FR 全部被任务行引用；47 任务行全 `[x]`；8 SC 均有状态行与证据；analyze 已知残留 a3-F009（Clause Coverage PD-09/CB-14 owning task 记为 T039 但实际断言面分散）为 deferred M。**依赖与前提**——plan EP-001…EP-008（verified 6 / unverified 2，EP-007/EP-008 由 implement E2 baseline 与代表性子集读数补齐）、Inherited Blockers 19 抽取行逐条 `not-applicable`；RS-001…RS-007 均有 joint acceptance 读数；handoff-governance 3 成员已回填 EAS。**验收诚实**——red-run 5 块完整（7/11/21/1/19 失败名与计数一致、证据路径存在非空）；smoke 三键恰一组且本评审复跑 10 passed rc 0；SC-001…SC-005（final）全 `pass` 且证据哈希复核一致；**SC-007（supporting）`pass` 声明被评审定向集的新增失败证伪 → A1 P0**。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d` | `git-delta-review.sh base`（与 REVIEW_BASE 一致，`explicit`） |
| Head commit | `216987e95b044164a96f2046f41b4060578d09dc` | 运行开始固定（与 REVIEW_HEAD 一致） |
| Base source | `explicit` | `git-delta-review.sh base` |
| Smoke command | `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` | `verification.md` § Smoke test record（逐字） |
| Smoke exit code | `0`（10 passed in 0.08s） | 本评审复跑：`test-evidence/review-smoke.txt`（rc 0；与 `smoke-evidence.txt` sha256 同为 `2bcc8961…a9c6`） |
| Smoke evidence path | `.specify/specs/136-sdd-loop-efficiency/test-evidence/smoke-evidence.txt`（存在且非空，294 bytes） | `verification.md` § Smoke test record；本评审复跑证据另有 `review-smoke.txt` |
| Scope and regression verdict | **范围 pass / 回归 blocked**：区间 130 文件 = EAS 34（13 源/文档 + 11 镜像 + 4 新守卫 + 6 既有测试）+ 规格子树 94 + lifecyle 载体 2 = 130（允许集外 0）；无新技能/命令/依赖；`scripts/bash/run-tests.sh`、086/098 契约、templates/commands、glossary 零 diff；镜像 `sync-mirrors.py --check` 在 implement 证据 rc 0 + 11 对 cmp；无 push、无 135 产物、主仓 `.specify/trigger/index.json` 未触。**回归**：定向集 95 模块 rc=1（63 failed / 1760 passed；62 失败名 ∈ 冻结基线 289，`comm -13` = **1 NEW failure**：`tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`），由 `state-awareness.md:212` 新增行触发；单测复跑稳定失败；违反 FR-021/SC-007 无新增失败边界 | `test-evidence/review-selection.txt`、`review-guard-suite.txt`、`review-failed.txt`、`review-new-failures.txt`、`review-smoke.txt`；`scope-closure.txt`；`final-surface-check.txt`；`git diff --name-only 03dd0f99f..216987e95` |
| Segment verdict | `blocked` | 正确性大部分成立、范围干净、回归失败（I1 P0）；见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P0 | `skills/external/sdd-loop-driver/references/state-awareness.md` | 212 | none | I1: new CB-10 sentence pairs 阈值 with standalone number 10 (from `CB-10`), tripping `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file` — a NEW failure vs the frozen 289-name baseline; mirror `.specify/skills/sdd-loop-driver/references/state-awareness.md:212` carries the same text |

**三判读**：**正确性** — 四方向功能实现与契约文本一致（我独立复核了 `wp-gate.py` WG-19 的候选对判定/闭集读取/fail-closed exit 2、`state-awareness.md` 交接键集与真实 `loop-state.py` 夹具、`efficiency-model.md` §2.9 与五调用面投影、`stage-prompts.md` 第②段五类条款与 G5/c11 邻接），47/47 任务闭合、9/9 包 verifier pass、115 六项 U4 读数一致（closure accept on C、u4-rerun accept on B、`HARD_GATE_END_SHA`=B、两载体 Implemented）；**但新增行引入 1 条回归失败 → 正确性判定不成立**。**范围** — 130/130 变更路径全部落在 EAS/规格子树/lifecycle 允许集内，无越界产物；镜像/受保护面零 diff；无新技能/命令/依赖。**回归** — 定向集 95 模块：1 条新失败（I1），`comm -13` 非空；smoke 复跑 pass。全量 closure 槽位未跑（归 driver）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented` | `.specify/features/136-sdd-loop-efficiency.md` `**Status**`（迁移 refused，保持 `Implemented`） |
| `final_path` record, copied verbatim (7/7) | pass 5 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 5 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --repo . --json-out .specify/specs/136-sdd-loop-efficiency/test-evidence/review-arc-premigration.json` → `verdict=accept`、`reasons=[]`、`waived=[]`、`completion_conditions` 四项全 true；本评审抄录不重算 |
| Comparison verdict | `agree` | 检查器 `accept` 与载体声称 `Implemented` 一致（ARC 为确定性检查，不判决评审发现；过渡拒绝由评审条件判定） |
| Failed condition, on refusal | `none`（ARC 无拒绝条件；状态迁移拒绝依据见 § Run Record：代码段记录含 1 条 `blocking` 且四段未全 pass） | — |
| Fixed item, on refusal | none | — |

## Run Record — targeted tests, status transition, records

- **Review interval**: `REVIEW_BASE=03dd0f99fdeb5e0691feda71ba0da51e3eed9b5d`；`REVIEW_HEAD=216987e95b044164a96f2046f41b4060578d09dc`（driver U4 核对与此一致）。
- **定向测试（targeted-set-v1，stage_base=a7fce6aaf444f694ac2db22a59942d4a67d8eb2b，95 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review-selection.txt`；`rc=1`；parallel `63 failed, 1759 passed in 159.93s` + declared-serial `1 passed, 1823 deselected in 18.64s` → aggregate `passed=1760`、`failed=63`；失败名 `review-failed.txt`（63）；冻结基线 `baseline-failed.txt`（289 名，sha256 `173115be…7c3d`）；`LC_ALL=C comm -13` → **1 行**（`review-new-failures.txt`）：`tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`。未跑全量（closure 槽位归 driver）。
- **Smoke**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py -q` → rc 0，`10 passed in 0.08s`（`review-smoke.txt`）。
- **ARC**：迁移前 `closure-acceptance-check.py --json-out test-evidence/review-arc-premigration.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=5 / total=5`、comparison `agree`。
- **状态迁移**：**refused**。条件未满足：代码段记录 `code-review.md` 含 1 条 `blocking`（`blocking-unresolved`），且制品段 A1 / 实现段 I1 两条 P0 未解决（四段未全 pass）；两载体保持 `Implemented`，未写 `review-arc-postmigration.json`。精确修复位置：`skills/external/sdd-loop-driver/references/state-awareness.md:212`（CB-10 句改写使「阈值」不与独立数字 10 同现，同步镜像）→ 重跑 `test_declaration_facts.py` 与相关定向集 → 更新 `verification.md` SC-007/GATE-1 读数为包含该模块的真实读数 → 必要时更新 A2–A6 载体跟踪行，然后复审。
- **E3 证据**：`test-evidence/review.jsonl` 含且仅含 1 条 `row_type=stage-status`、`stage=review` 行（`status=ran`，`rc=1`，`passed=1760`，`failed=63`，`new_failures` 1 项，`selected_paths` 95 项）。
- **P0 独立验证**：2 条 P0 各派 1 个 fresh-context 只读验证器（fork `qodercli -p --tools Read Grep Glob --no-session-persistence`，单次墙钟上限 12 分钟；仅接收单条 finding 的 id/claim/severity/location/evidence，未见诊断推理或兄弟发现）：A1 → `confirm`（`test-evidence/review-p0-validation-A1.txt`，rc 0）；I1 → `confirm`（`test-evidence/review-p0-validation-I1.txt`，rc 0）。无降级/拒绝；P0 保持 P0。
- **PLAN-EDIT: none**；requirements/plan/contracts/tasks/代码/测试/镜像/glossary 零修改；`journal.md` 未暂存；无 push；主仓脏文件未触。

## 3. Findings (Problems & Improvement Targets)

### F1 — Close-out regression suite is hand-picked and misses a shipped-text consumer guard (recurrence of 134 review F5)

- **Severity**: P1
- **Category**: Automation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/verification.md:160`；`.specify/specs/136-sdd-loop-efficiency/test-evidence/final-surface-check.txt` § GATE-1 读数
- **Evidence** (verbatim quote):

  ```
  - **GATE-1** — related guard suite zero NEW failures vs recorded baseline: command `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 --names-out .specify/specs/136-sdd-loop-efficiency/test-evidence/guard-suite-current-failed.txt <24 guard/contract modules, same path set as test-evidence/guard-suite.txt>` → rc 1 (existing frozen-baseline failures only); parallel pass `13 failed, 568 passed, 8 warnings in 49.72s` ... Verdict: **PASS** (0 new failures).
  ```

  and `tests/contract/test_declaration_facts.py:340-346`:

  ```
  THRESHOLD_SCAN_SURFACES = (
      "scripts/python/goal-utils.py",       # the engine that could hold a constant
      "skills/external/sdd-loop-driver",    # driver sentences
      "templates/commands",                 # command templates
  )
  THRESHOLD_SCAN_SUFFIXES = (".py", ".md", ".sh", ".yaml", ".yml", ".json")
  THRESHOLD_CONTEXT = re.compile(r"threshold|阈值|task[_-]?count|任务数", re.IGNORECASE)
  ```

- **Why it's a problem**: the 24-module GATE-1 suite was chosen by hand from the feature's own guards and omits `tests/contract/test_declaration_facts.py`, a shipped-text consumer guard that scans `skills/external/sdd-loop-driver`. The new `state-awareness.md` CB-10 line broke it; the new failure escaped implement and was found only by review's targeted set (95 modules; `review-new-failures.txt`). Same failure mode as 134 review F5, recorded P1 there and recurring here.
- **Proposed fix**: derive the implement close-out regression selection from edited paths (for each changed shipped path/token, `grep -lF` over `tests/`) and add a path-reference leg to Fact Impact Sweep; add `tests/contract/test_declaration_facts.py` to the related guard suite for this line.

### F2 — `targeted-set-v1` module-stem leg degenerates on document/evidence paths

- **Severity**: P2
- **Category**: Automation
- **Location**: `skills/external/sdd-loop-driver/references/efficiency-model.md:111`；`.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md:13`
- **Evidence** (verbatim quote):

  ```
  - **(a) 改动路径覆盖**：候选 = `find <test_roots> -type f -name 'test_*.py' | LC_ALL=C sort`；对每个不在 `test_roots` 下的 `changed_path`，选中内容包含该仓库相对路径或其模块 stem（basename 去扩展名）的候选文件（`grep -lF` 固定字符串）。
  ```

- **Why it's a problem**: generic document stems (`plan`, `verification`, `tasks`, `skills`) match most test modules; a literal application on this stage's 233 changed paths selected 625/631 candidate modules (same friction as 134 review F2). The selector only becomes usable after an ad-hoc suffix restriction.
- **Proposed fix**: in TB-05 / §2.3, restrict the module-stem leg to executable suffixes (`.py`/`.sh`) or require the full repo-relative path for non-code paths; keep the literal output deterministic.

### F3 — Plan EAS omitted 094 handoff-governance artifacts and carried 47/50 count drift; caught only at analyze R1 HIGH

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/a1-findings.md:33`；`.specify/specs/136-sdd-loop-efficiency/plan.md:248-250`
- **Evidence** (verbatim quote):

  ```
  - **evidence**: SC-008 enumerates the spec-subtree class only under `.specify/specs/136-sdd-loop-efficiency/` ... plus generic "阶段 wrap-up 记录类"; quality checklist line 75 (CHK040) names `.specify/anchoring/…/anchor.md`, `.specify/teams/…/team.md`, `handoff.md`, `handoff-territory-check.txt` and line 88 records them as 0 hits in plan EAS. These paths are outside the enumerated spec subtree, leaving their allowed-set membership undecidable for two reviewers.
  ```

- **Why it's a problem**: the plan-stage EAS (47) and its two-scope self-audit did not enumerate the 094 handoff artifacts created at tasks-stage (anchor/team/handoff + writeback), nor the closed prefix set of stage wrap-up records; only analyze R1 raised it as HIGH (a1-F002), forcing repair-r1 to re-baseline plan/tasks/features carriers (EAS 47→50) and leaving stale 47 counts (A3).
- **Proposed fix**: plan-stage EAS/SC-008 audit should include the known tasks-stage handoff artifacts (anchor/team/handoff/writeback) and the closed wrap-up record prefixes, or reference the 094 handoff contract so the allowed-delta set is mechanically derivable at plan time.

### F4 — Implement close-out candidate tree landed twice (T047 still open in first candidate C)

- **Severity**: P2
- **Category**: Workflow
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/136-sdd-loop-efficiency.md` § U3/U4 — implement（external；worktree 外状态脊）
- **Evidence** (verbatim quote):

  ```
  首次 wp09 落 C 时 `T047` 仍为 `[ ]`，115 U4 在 B 树上独立复跑发现 `status-claims-implemented-but-blocked`（`completion_conditions.no_open_rows=False`）→ driver 用 `git reset --keep` 无损回退到 pre-C `2678bfb98`（保留全部包 part commits 与工作树未跟踪文件，未 push 未改任何远端历史），使 `tasks.md` 47/47 `[x]` 在候选树 C 即闭合，重落干净 C=`75133cccd...`
  ```

- **Why it's a problem**: T047 closes the task rows and the candidate-tree reading must see zero open rows; landing the close-out commit before closing T047 in the same tree caused an extra close-out cycle and an extra U4 reading. No data lost (reset --keep) and disclosed, but it is recurring close-out ordering friction.
- **Proposed fix**: make T047's task-row closure and candidate-tree C the same tree state before the closure reading (close rows first, then commit C, then read); add a pre-commit `grep -cE '^- \[[ >]\]'` guard to the close-out check.

### F5 — Source edits precede mirror sync, leaving a known red window for mirror-parity guards

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/136-sdd-loop-efficiency/test-evidence/analyze/r2-a3-findings.md:96`
- **Evidence** (verbatim quote):

  ```
  - statement: PD-06 要求既有钉住（含 `test_c18_mirror_pair_no_drift`）保持绿，但 T008 改 `stage-prompts.md` 后直到 T038 才同步镜像，T010/T016/...
  ```

- **Why it's a problem**: PD-06 requires pinned tests (incl. mirror parity) stay green, yet the package that edits source (PKG-A T008) precedes the serial mirror sync (PKG-F T038), so intermediate commits are mirror-inconsistent; analyze recorded it as deferred M (a3-F010).
- **Proposed fix**: sync the affected mirror inside the same package/task that edits a source file (or make mirror sync part of each write package's verification) so parity holds at every commit; if a deliberate window is kept, declare it in the contract as a temporary state.

### A1 — SC-007 / GATE-1 zero-new-failure pass claim is contradicted by the review targeted run (1 NEW failure)

- **Severity**: P0
- **Category**: Documentation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/verification.md:133`（SC-007_value）与 `:160`（GATE-1）
- **Evidence** (verbatim quote):

  ```
  SC-007_value=Boundaries and non-regression: ... GATE-1 24-module guard suite 569 passed/13 failed, all 13 names in baseline, LC_ALL=C comm -13 = 0 new failures; no push ...
  ```

  ```
  - **GATE-1** — related guard suite zero NEW failures vs recorded baseline: command ... `<24 guard/contract modules, same path set as test-evidence/guard-suite.txt>` → rc 1 (existing frozen-baseline failures only) ... Verdict: **PASS** (0 new failures).
  ```

  Review targeted evidence: `test-evidence/review-new-failures.txt` contains `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file`; `review-failed.txt` 63 names vs `baseline-failed.txt` 289 names (`comm -13` = 1 line).
- **Why it's a problem**: the criterion is reported `pass` without the measurement that supports it — the 24-module suite excludes `tests/contract/test_declaration_facts.py`, while a wider review selection finds a new failure; "保留边界与不回归" is falsified (acceptance honesty → P0 by construction). This is the artifact-side face of I1.
- **Proposed fix**: after I1 is repaired, re-run a regression selection that includes `tests/contract/test_declaration_facts.py` (and the closure full suite), and update `verification.md` SC-007/GATE-1 with the real reading (`comm -13` empty against the frozen 289-name baseline); note the selection-basis widening.

### A2 — Lifecycle carrier tracking rows weren't updated for implement close-out

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/features/136-sdd-loop-efficiency.md:8,92`；`.specify/features.md:6,144`
- **Evidence** (verbatim quote):

  ```
  # detail:92 (Status Tracking last row)
  | 2026-12-23 | checklist | Planned | 新增 dated `checklists/requirements-quality-2026-12-23.md` ... 状态保持 Planned、Total Features 128 不变；既有 `checklists/requirements.md` 原样保留 |
  ```

  ```
  # features.md:6 header tail
  ...；2026-12-23（136 implement 落账：四方向机制/守卫/镜像落地，记录式硬门 accept，T001–T047 闭合，两载体 Planned → Implemented）
  ```

  (136 row at `:144` has Status `Implemented` but its Last Updated cell ends with the checklist note; detail Last Updated at line 8 and `## Latest Review` also lack the implement entry; detail Status Tracking has no tasks/analyze/implement rows.)
- **Why it's a problem**: header and row were not edited together and the detail carrier's tracking record still reads as pre-implement; the status claim `Implemented` is supported by closure evidence, but the carriers' audit trail is incomplete.
- **Proposed fix**: during the next repair, append the implement (and tasks/analyze) stage rows / Last Updated / Latest Review entries to the detail and the 136 row Last Updated cell, in the same trip as the review note.

### A3 — EAS member count 47 vs 50 remains in two carriers (known deferred analyze a1-R2-F001)

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/features.md:6,144`；`.specify/features/136-sdd-loop-efficiency.md:91`；`.specify/specs/136-sdd-loop-efficiency/checklists/requirements-quality-2026-12-23.md:7`
- **Evidence** (verbatim quote):

  ```
  # features.md:144 (136 row, Last Updated cell)
  ... EAS standard 47 成员（11 standard-spec-stage + 24 feature-delivery [13 源/文档 + 11 镜像] + 10 pinned-test + 2 lifecycle-target） ...
  ```

  vs `plan.md` EAS (50) and detail `:47` "EAS（standard，50 成员）：... + 3 handoff-governance".
- **Why it's a problem**: repair-r1 updated plan.md EAS 47→50 and three detail lines, but not features.md header/row, the detail's plan tracking row, or the checklist snapshot; analyze R2 recorded `a1-R2-F001` (M) deferred and it remains live.
- **Proposed fix**: update the counts to 50 in features.md header/136 row and detail tracking, or annotate them as pre-repair dated snapshots pointing at the current EAS.

### A4 — SC-001 / FR-004 require a baseline-red guard to stay green

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:295`（SC-001）、`:202`（FR-004）；`.specify/specs/136-sdd-loop-efficiency/baseline-failed.txt:173`
- **Evidence** (verbatim quote):

  ```
  - **SC-001**: 方向 1 可判定：... 既有 G5 纪律行（`test_c7`）、三段骨架章节（`test_c10_*`）、自包含（`test_c11`）、镜像 parity（`test_c18`）、`test_suite_tier_contract.py` 全量行钉住 ... 保持绿
  ```

  ```
  baseline-failed.txt:173: tests/contract/test_sdd_loop_driver_skill.py::test_c11_self_containment_no_runtime_framework_reads
  ```
- **Why it's a problem**: `test_c11_self_containment_no_runtime_framework_reads` is a pre-existing baseline failure (master), so an unqualified "保持绿" cannot be satisfied; verification SC-001 pass doesn't note the inherited baseline reading. The substantive constraint (no new failure; adjacency preserved) is covered by the new `test_pd03_pointer_line_keeps_c11_self_containment_adjacency`.
- **Proposed fix**: annotate SC-001/FR-004 with the inherited baseline note (name-level no-new-failure; new adjacency guard test covers the constraint), or adjust the wording in the next authorized requirements edit.

### A5 — tasks.md header still records Status Planned / DoD Status pending after close-out

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/tasks.md:6,29`
- **Evidence** (verbatim quote):

  ```
  **Related Feature**: Feature 136 SDD Loop Efficiency（SDD 循环效率）— Status `Planned`（plan 阶段 `Draft → Planned` 已落账；`Implemented` 由 `/speckit.implement` 按 Pre-Status-Flip Gate 在 close-out 翻转）
  ```

  ```
  **DoD Status**: pending
  ```
- **Why it's a problem**: stale after close-out (47/47 `[x]`, carriers `Implemented`); the same stale tasks header was recorded as P2 A4 in 134 review.
- **Proposed fix**: mark the header status as a dated historical record or update it to `Implemented` with the close-out date; set `**DoD Status**` to satisfied with a dated note.

### A6 — verification.md GATE-3 / Completion Gate keeps the draft-boundary 41/47 reading

- **Severity**: P2
- **Category**: Documentation
- **Location**: `.specify/specs/136-sdd-loop-efficiency/verification.md:162,167`
- **Evidence** (verbatim quote):

  ```
  - **GATE-3** — task-row state reading: `grep -c '^- \[x\] T' tasks.md` = **41**; remaining open rows = **6** (`T042`–`T047`, ...), by contract this wp08 draft proxy MUST NOT edit `tasks.md`: the driver/spec side marks T042–T046 `[x]` after the independent verifier and T047 closes the stage.
  ```

  ```
  Completion Gate verdict: GATE-1 PASS; GATE-2 PASS; GATE-3 recorded (41/47 rows `[x]`, 6 driver-closure rows pending after verifier); GATE-4 PASS (precheck accept); GATE-5 PASS; GATE-6 PASS.
  ```
- **Why it's a problem**: final tree has 47/47 `[x]`; the close-out commit updated only `HARD_GATE_END_SHA`. A reader of the final verification file sees a draft-boundary reading without a close-out refresh (dated record, but the Completion Gate verdict line is presented as final).
- **Proposed fix**: append a dated close-out GATE-3 reading (47/47) or label the block/verdict explicitly as the draft-boundary reading taken before T047.

### I1 — Added CB-10 line introduces a NEW failure against the frozen baseline

- **Severity**: P0
- **Category**: Documentation
- **Location**: `skills/external/sdd-loop-driver/references/state-awareness.md:212`（镜像 `.specify/skills/sdd-loop-driver/references/state-awareness.md:212` 同文）
- **Evidence** (verbatim quote):

  ```
  - **置 `reentry-required` 而非 `stalled`（CB-10）**：阈值/边界交接 MUST 置 `spine_state: reentry-required`，不得置 `stalled`（`stalled` 仍需 `spine_stall_reason` 且与 `DONE` 判定冲突，只用于停线上送）；`reentry-required` 下 `spine_last_verdict` 接受任意已记录判定，不得额外强制 RUNNING 冲突规则——既有 `check-spine` 的 `verdict-state-conflict` 判定只适用于 `done`/`retrying`/`stalled`/`running`，不适用于 `reentry-required`。
  ```

  ```
  E       AssertionError: the declared threshold 10 MUST stay a one-file edit (C-82); it is restated in a threshold sentence outside shared/declarations/facts/goal-team-handoff-threshold.yaml:
  E         skills/external/sdd-loop-driver/references/state-awareness.md:212: - **置 `reentry-required` 而非 `stalled`（CB-10）**：阈值/边界交接 ...
  tests/contract/test_declaration_facts.py:364: AssertionError
  ```
- **Why it's a problem**: `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file` scans `skills/external/sdd-loop-driver` for lines matching `threshold|阈值|task[_-]?count|任务数` AND a standalone `10`; `阈值/边界` plus the `10` inside `CB-10` trips it. The failure is absent from the frozen 289-name baseline and reproduces deterministically (runner `--serial` single-test rc=1 in this review), violating FR-021/SC-007 no-new-failure and creating a red contract guard in the committed delta.
- **Proposed fix**: reword the line so no threshold-context token co-occurs with standalone `10` (e.g. replace `阈值/边界交接` with `窗口/边界交接` while keeping the CB-10 clause id and all semantics; note `CB-10` itself still contains `10`, so the threshold-context word must go), regenerate the mirror with `python3 scripts/python/sync-mirrors.py --write --only skills/external/sdd-loop-driver`, re-run `tests/contract/test_declaration_facts.py::test_the_threshold_literal_exists_only_in_its_fact_file` plus the related targeted set, then update `verification.md` (A1) and re-review.

## 4. What Worked — Preserve (Brief)

- Direction 1 guard extracts the 第②段 fenced block and asserts each of the five categories with category-naming failures; mutation remove-clause restored byte-identically.
- Direction 2 guard drives the real `loop-state.py --action check-spine/snapshot/recover` against `tmp_path` fixtures (pass/fail/read-only/dry-run) instead of string-only assertions; `state-awareness.md` 80% single-owner literal is pinned.
- WG-19 fails closed: reads the 6-code closed set from `shared/declarations/facts/serial-reason.yaml` with no embedded code literals; missing/empty fact → exit 2 `decomposition-unavailable`; preflight reuses plan checks; WG-11 `pattern=parallel` semantics untouched.
- Package-merge guard is a self-contained test-only model with whitelist/traversal/symlink/overflow/cycle/fail-closed verdict fixtures; no runtime engine added.
- Real worktree parallelism was practiced and truthfully reported: Wave 1/2 measured `effective=2`, wp05 `dependency-edge` named serial reason, C-074 waves recorded; scope closure classified 211 paths with VIOLATION 0 and disclosed the 2 driver-observer paths.
- Commission verbatim verified multiple times (283 chars / 453 bytes / SHA-256 `f7c47ced…2ade`); 115 record-based hard-gate identity rows and B^==C invariant complete.

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **Close-out regression selection template leg** — Target: `templates/commands/implement.md` / `.specify/skills/internal/implement-feature/SKILL.md` § Test runs. Change: require the implement close-out regression set to be derived from edited paths (grep each changed shipped path/token across `tests/`) and explicitly include shipped-text consumer guards such as `tests/contract/test_declaration_facts.py`. Source: F1, A1. Expected impact: new text-induced guard failures are caught before review.

### 5.2 Command Prompt Improvements

- **No recommendation** — no command-prompt gap surfaced in this run beyond F1's selection rule.

### 5.3 Automation / Script Improvements

- **targeted-set-v1 stem leg** — Target: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.3 (implementation carrier) and `.specify/specs/075-sdd-loop-efficiency/contracts/test-budget.md` TB-05 (algorithm owner). Change: restrict the module-stem matching leg to executable suffixes (`.py`/`.sh`) or require the full repo-relative path for non-code documents. Source: F2. Expected impact: deterministic, small selections; no 625-module blow-up.

### 5.4 Workflow Improvements

- **Plan EAS / SC-008 handoff fold-in** — Target: `templates/plan-template.md` / plan audit checks. Change: plan-stage EAS and SC-008 allowed-delta audit should enumerate the 094 handoff-governance artifacts and closed wrap-up prefixes. Source: F3. Expected impact: no repair-r1 rebaseline for EAS omissions.
- **Close-out tree ordering** — Target: `.specify/skills/internal/implement-feature/SKILL.md` close-out step / T047 pattern. Change: close task rows before committing the candidate tree C; add a pre-commit zero-open-row guard. Source: F4. Expected impact: one close-out cycle, no reset --keep re-landing.
- **Per-package mirror sync** — Target: `engine`/implement-feature guidance for mirror parity. Change: sync the touched mirror in the same package/task as the source edit (or declare the red window explicitly). Source: F5. Expected impact: mirror-parity guard stays green at every commit.

### 5.5 Documentation Improvements

- **Carrier tracking rows / counts / header freshness** — Target: `.specify/features.md` 136 row + header, `.specify/features/136-sdd-loop-efficiency.md` Status Tracking/Last Updated/Latest Review, `tasks.md` header/DoD Status, `verification.md` GATE-3. Change: close-out step updates all carrier tracking rows and counts (EAS 50) in the same commit; annotate baseline-red guard wording (A4); label draft-boundary readings. Source: A2, A3, A4, A5, A6. Expected impact: carriers read true at final status.
- **WG-19 effective `write_isolation` precedence** — Target: `skills/external/sdd-loop-driver/references/decomposition-model.md` §13 / `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` WG-19. Change: state package-over-plan precedence and the both-endpoints-worktree rule (as implemented in `_effective_write_isolation`). Source: code-review important (a3-F007). Expected impact: doc matches gate behaviour.
- **CB-10 wording vs C-82 guard** — Target: `skills/external/sdd-loop-driver/references/state-awareness.md:212` (and its mirror). Change: remove the threshold-context word from the CB-10 sentence (keep semantics). Source: I1. Expected impact: clears the new failure.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | Reword CB-10 line to avoid threshold-word + 10 collision; sync mirror; re-run test_declaration_facts | `skills/external/sdd-loop-driver/references/state-awareness.md:212` + `.specify/skills/.../state-awareness.md` | I1 |
| P0 | Re-measure SC-007/GATE-1 with a selection that includes `test_declaration_facts.py` and update the pass reading | `.specify/specs/136-sdd-loop-efficiency/verification.md:133,160` | A1 |
| P1 | Derive implement close-out regression set from edited paths; add path-reference FIS leg | `skills/internal/implement-feature/SKILL.md` § Test runs | F1 |
| P2 | Restrict targeted-set-v1 stem leg to executable suffixes | `efficiency-model.md` §2.3 / TB-05 | F2 |
| P2 | Fold handoff-governance artifacts into plan EAS/SC-008 | plan template / audit | F3 |
| P2 | Close task rows before candidate-tree C; add pre-commit open-row guard | implement-feature close-out | F4 |
| P2 | Sync mirror with source edit per package | implement-feature guidance | F5 |
| P2 | Update carrier tracking rows/counts/headers and GATE-3 close-out reading | `.specify/features.md`, feature detail, `tasks.md`, `verification.md` | A2, A3, A4, A5, A6 |
| P2 | Document WG-19 effective write_isolation precedence | `decomposition-model.md` §13 / 070 `wp-gate.md` | code-review important |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason.
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: 2 P0 findings were each validated by an independent fresh-context read-only validator (fork `qodercli -p`, tools Read/Grep/Glob, one finding per validator): A1 validated `confirm` (`test-evidence/review-p0-validation-A1.txt`), I1 validated `confirm` (`test-evidence/review-p0-validation-I1.txt`); no P0 was rejected or downgraded.

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
