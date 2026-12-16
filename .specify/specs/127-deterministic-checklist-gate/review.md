# SDD 评审报告（四段 + ARC，round 2 修复后复评）— 127-deterministic-checklist-gate（Deterministic Checklist Gate（确定性 checklist 校验门））

**评审区间（REVIEW INTERVAL，round 2）**：`REVIEW_BASE=a5627d6b7`（full `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe`，checkpoint 06 末提交，**不变**）；`REVIEW_HEAD=6871f2aee`（full `6871f2aeea406f5247db42e9b2b478aadbdefb95`，review-repair-r1 修复提交）。**声明式区间推进**：round 1 的 `REVIEW_HEAD=629de9e2b` 被修复提交 `6871f2aee` 超集取代（非静默漂移）。修复重检子区间：`3711d616e..6871f2aee`（review round 1 close-out 提交之后、修复提交本身：7 文件，+1324/-24）。区间内外的记录/评审提交（`a27f54b51` U4 implement 记录、`803927e45` checkpoint 07、`7306db128` review round 1 评审产物、`3711d616e` review wrap-up）按既有外推口径记录，不属被评审修复 delta 对象。

```
REVIEW_BASE=a5627d6b7
REVIEW_HEAD=6871f2aee
```

> 本报告按 `/speckit.review` 固定顺序成文：过程段 → 制品段 → 实现段 → 代码段 → Acceptance Reality Check（ARC，非第五段）。`P0`/`P1`/`P2` 家族归 `.specify/skills/internal/review-sdd-process/SKILL.md`；代码段沿用 `code-review` 自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。代码段记录另落 `.specify/specs/127-deterministic-checklist-gate/code-review.md`（round 2；archive=`code-review-20261216T120648Z.md`）。

## Round 1 superseded verdict（历史块）

- **日期**: 2026-12-16（round 1 评审提交 `7306db128` + wrap-up `3711d616e`）
- **区间**: `REVIEW_BASE=a5627d6b7` .. `REVIEW_HEAD=629de9e2b`
- **verdict**: **blocked / `blocking-unresolved`** — 过程段 `pass` / 制品段 `blocked`（P1 F3）/ 实现段 `blocked`（P0 F4）/ 代码段 `blocked`（blocking 1 → gate deny，退出 1）/ ARC checker `accept` + claimed `Implemented` → `agree` / 迁移 `Implemented → Ready for Review` **refused**（条件 (c) 失败：code-review 1 条 blocking）
- **发现**: **P0 1 · P1 2 · P2 1** — F4（P0，Workflow：`--feature` 编译扇出改写 7 stage 模板与 `docs.md` 字节，两个字节钉守卫模块未同趟重测 → 9 条冻结基线外失败名）；F1（P1，Workflow：GATE-1 / related-suite 手挑 10 模块清单与 FIS 漏字节钉守卫）；F3（P1，Documentation：`verification.md` SC-007 `pass` 论断超出 10 模块证据面）；F2（P2，Workflow：review targeted-set `stage_base=REVIEW_HEAD` 使选择与评审 delta 解耦）
- **被取代声明**: 本 round-1 verdict 已被下方 round-2 复评取代。round-1 的 code-review 记录已归档为 `code-review-20261216T120648Z.md`；round-1 的 E3 stage-status 行原样保留于 `test-evidence/review-r1.jsonl`。round-1 发现 F1–F4 的关闭复验见 §3。

## 裁决摘要（Overall verdict，round 2）

| 项 | 读数 |
|---|---|
| 过程段 | `pass`（增量复评：round 1 F1 关闭、F2 以采纳关闭；无新增发现） |
| 制品段 | `pass`（F3 关闭：SC-007 改写为 12 模块 wider related suite 实测读数；覆盖率 301/301，missing: none；无新增发现） |
| 实现段 | `pass`（P0 F4 关闭：独立实测 9 个原红名全 PASSED；聚焦 169 passed / 3 failed 全 ∈ 基线；wider 584 passed / 10 failed、`comm -13` 空；定向集 637 模块 11036 passed / 283 failed 全 ∈ 基线、`comm -13` = 0；无新增发现） |
| 代码段 | gate **`allow`**（`report --summary --file code-review.md` → 退出 0，blocking 0 / important 0 / suggestion 1 / praise 1；receipt changed 343 / judged 26 / skipped 317 / gap 0；segment verdict `not-evaluated` — skipped 317 > 0 不计覆盖信用、gap 0、无 blocking → 非结论不阻断；archive=`code-review-20261216T120648Z.md`） |
| ARC | checker `verdict=accept`；`final_path` pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4；claimed `Implemented`（迁移前读数）→ **`agree`**；迁移后复跑 claimed `Ready for Review` → `agree`（`test-evidence/review2-arc-postmigration.json`） |
| 迁移判定 | **`Implemented → Ready for Review` executed** — 四条件合取全真（见 §2.5）；两载体同趟翻转 |
| 发现计数（round 2） | **P0 0 · P1 0 · P2 0** — **round 1 发现维持，无新增**（F4 / F3 / F1 closed、F2 closed-by-adoption） |
| P0 独立验证 | round 2 无新增 P0；round 1 P0 F4 的关闭判据由本评审独立实测（独立重算字节钉、独立复跑 9 红名/12 模块 wider suite/637 模块定向集），未引用修复轮自报 |
| 并发读数 | requested=24 / effective=1 / effective_reason=single-unit |

**结论**：修复提交 `6871f2aee` 按 round-1 的修复路径关闭了全部三条阻断项——7 条 `BASELINE_SHA256` 与 `docs` 的 `UNCHANGED_SHA256` 同趟重测（断言体逐字节未变，独立重算与 live 模板完全匹配）、`tasks.md` GATE-1 / T041 / T038 / DoD-4 与 Fact Impact Sweep 9/9 自洽（12 模块清单）、`verification.md` SC-007 改写为 12 模块 wider suite 实测读数；`plan.md` F7 触碰经 `audit-plan-changes` 核实为 declared minor（`undeclared=false`）。本评审按 F2 修复建议将 targeted-set-v1 的 `stage_base` 锚定 `REVIEW_BASE`（`a5627d6b7`），定向集 637 模块实跑 283 failed 全 ∈ 冻结基线 285 名、`comm -13` = 0（round 1 的 9 个新失败名全部消失）；代码段 round 2 `blocking_entries=0`、`gate=allow`；ARC `accept`（final 4/4）；四条件合取全真 → `Implemented → Ready for Review` 已在本次提交内执行。

## 0. Portable Project Context（自包含快照）

| Field | Value |
|-------|-------|
| Requirement ID / Key | 127 / `127-deterministic-checklist-gate` |
| Requirement Name | Deterministic Checklist Gate（确定性 checklist 校验门） |
| Related Feature | Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门） |
| Repository | `spec-kit`（本仓自应用；框架特性线，worktree 承载） |
| Repository URL | `git@gitee.com:cloud-native-ai/spec-kit.git` / `git@github.com:cloud-native-ai/spec-kit.git` / `git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git`（均 SSH）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不含本线提交 |
| Reachability of COMMIT_SHA | **UNRESOLVABLE**：本线提交未推送（`git branch -r --contains 6871f2aee` 为空；SSH-only remote 亦无法渲染 `blob/` 链接）。本报告以仓库相对路径 + `git show <sha>:<path>` 复原；绝对路径以本 worktree 为根 |
| Branch | `127-deterministic-checklist-gate` |
| Commit SHA | `6871f2aeea406f5247db42e9b2b478aadbdefb95`（short `6871f2aee` = REVIEW_HEAD）；评审运行时 HEAD = 同值（阶段起始树 clean；本阶段评审产物在本次提交内落账） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate` |
| Review Date | 2026-12-16 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；round 2 增量复评） |
| Environment | Linux x64 5.10.134；CPython 3.11.11 + pytest 8.4.2 + xdist 3.8.0；git 2.43.5；唯一测试入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`） |
| spec-kit Source Snapshot | 本仓 @ `6871f2aee`（未推送）；`pyproject.toml` version `0.0.22` |
| Dispatch brief | `.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/prompt-review-r2.md`（external — 驱动运行时目录，不在 worktree 内） |
| Run id | `r20261216T075306Z-127a`（沿状态脊） |
| Concurrency | requested=24 / effective=1 / effective_reason=single-unit |
| EVIDENCE_DIR | `.specify/specs/127-deterministic-checklist-gate/test-evidence` |

### Artifact Inventory（round 2 复核面）

| Artifact | Lines | Path (repo-relative) | One-line summary |
|----------|------:|----------------------|------------------|
| requirements.md | 401 | `.specify/specs/127-deterministic-checklist-gate/requirements.md` | 28 FR / 9 SC；review 区间 0 触碰（0 commits） |
| plan.md | 725 | `.specify/specs/127-deterministic-checklist-gate/plan.md` | F7 补字节钉命中面，FIS affected 9/9（declared minor，audit 核实） |
| research.md / data-model.md / quickstart.md / feature-ref.md | 198 / 156 / 78 / 113 | `.specify/specs/127-deterministic-checklist-gate/` | 未改（round 1 已审） |
| contracts/ ×5 | 84 | `.specify/specs/127-deterministic-checklist-gate/contracts/` | 42 条款未改 |
| tasks.md | 396 | `.specify/specs/127-deterministic-checklist-gate/tasks.md` | GATE-1 / T038 / T041 / DoD-4 更新为 12 模块；FIS 9/9；48 `[X]` / 42 绿点 |
| verification.md | 189 | `.specify/specs/127-deterministic-checklist-gate/verification.md` | SC-007 改写为 12 模块 wider suite 读数 + GATE-1 r1 读数块 |
| review-repair-r1.md / -gates.txt / -guard-run.txt | 60 / 887 / 323 | `.specify/specs/127-deterministic-checklist-gate/test-evidence/` | 修复轮记录与证据（不引用其自报作为关闭判据） |
| code-review.md | 1398 | `.specify/specs/127-deterministic-checklist-gate/code-review.md` | round 2 代码段记录：blocking 0 / suggestion 1 / praise 1；receipt 343/26/317/0；gate allow |
| code-review-20261216T120648Z.md | 1286 | `.specify/specs/127-deterministic-checklist-gate/code-review-20261216T120648Z.md` | 归档 round-1 代码段记录（blocking 1） |
| review.md | 本文件 | `.specify/specs/127-deterministic-checklist-gate/review.md` | 本报告（四段增量 + ARC + 迁移 executed + Round 1 superseded 历史块） |
| test-evidence/review2-* | — | `.specify/specs/127-deterministic-checklist-gate/test-evidence/` | round-2 证据（selection / targeted / f4 / wider / smoke / pin-remeasure / gates / arc / artifact / f1-f3 / code-review-steps） |
| review.jsonl / review-r1.jsonl | 1 / 1 | `.specify/specs/127-deterministic-checklist-gate/test-evidence/` | round-2 E3 行（status=ran；637 选中，comm -13=0）/ round-1 E3 行原样保留 |
| tests/contract/test_stage_class_wiring.py | — | `tests/contract/test_stage_class_wiring.py` | 7 条 `BASELINE_SHA256` + `docs` `UNCHANGED_SHA256` 同趟重测（断言体未变） |
| tests/contract/test_humanize_command_surface.py | — | `tests/contract/test_humanize_command_surface.py` | 未改（其 `test_wc13_stage_class_pin_remeasured` 复断言随钉值重测转绿） |
| Lifecycle carriers | — | `.specify/features/127-deterministic-checklist-gate.md`、`.specify/features.md` 127 行 | 两载体实现评价已同趟翻转 `Implemented → Ready for Review` |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit / file / excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------|---------------------------------|
| 1 | requirements（U2→U4 pass） | 提交 `4f3d4bfd0` / `8c1ac6d1e`；checkpoint 01；28 FR / 9 SC；validator 0/0；`flow_class=execution` | 手工建 spec 目录（简报固定身份）；已披露 |
| 2 | clarify（U4 pass） | 提交 `4748c5692` / `b8779bb53`；checkpoint 02；Clarifications Q 6→11 append-only；A-12 复扫保留绑定 127 | 无 |
| 3 | plan（U4 pass） | 提交 `9be935a54` / `69eae44a4`；checkpoint 03；plan/research/data-model/quickstart/5 contracts(42 条款)/feature-ref；`plan_constraint=active`；pre-analyze plan pass | plan 自跑 `overlap-check` 报 95 条历史共享根（已裁决记录）——已披露 |
| 4 | tasks（U4 pass） | 提交 `d7de991cb` / `74c81386d`；checkpoint 04；48 行 / 10 相位；coverage-accounting 42/42；coverage-baseline 785 名 | 无 |
| 5 | checklist（U4 pass） | 提交 `b29078b3e` / `2a90dcac7`；checkpoint 05；40 CHK；`doc-consistency-check --faces reader` pass | `pre-analyze-check --stage checklist` 无该阶段算子（usage exit 2）— 如实记录 |
| 6 | analyze 8 轮 + repair-r1..r7 + integrate | 修复提交 `c019f41e3` … `5bccc7b67`；merged-report 门 PASS（C/H 23 条全闭合；开放 M/L 36 条有意延后）；checkpoint 06 `a5627d6b7` | 8 轮回环、6 次 rebaseline（approved_baseline_commit=`6a652f9fa`）；plan-owned 触碰均 `PLAN-EDIT minor` 且 `audit-plan-changes` `undeclared=false` |
| 7 | implement pkg1–pkg4 + verifier + integrate + U4 | 提交 `035b75ce7` … `edcfc39c0` + integrate `629de9e2b` + U4 记录 `a27f54b51`；E2 baseline 槽位恰一次（11092 passed / 285 failed → `baseline-failed.txt` 285 名）；4 包 verifier 全 pass；48/48 `[X]`；两载体 `Implemented`；`closure-verdict.json` accept（final 4/4）；U4 在 `edcfc39c0` 复跑 accept；`HARD_GATE_END_SHA` 重写 | 驱动补跑 analyze/implement Wrap-up；pkg4 T048 按证据补勾 T001–T036；pkg1 verifier 只读窥视 129 线 tmp verdict（已披露）——已知事实，非缺陷 |
| 8 | checkpoint 07 + REVIEW 区间登记 | 提交 `803927e45`（checkpoint 07） | range 外推记录提交（非评审对象） |
| 9 | review round 1 | 提交 `7306db128`（round-1 `review.md` + `code-review.md` + `review-*` 证据 + `review.jsonl`）+ `3711d616e`（round-1 wrap-up）；verdict **blocked / `blocking-unresolved`**；P0 F4 / P1 F1·F3 / P2 F2 | 组合评审另落 `code-review.md`（与 125 先例一致）；round-1 定向集 `stage_base=629de9e2b` 与 delta 解耦（F2，已由本轮采纳关闭） |
| 10 | review-repair-r1 | 提交 `6871f2aee`（7 文件，+1324/-24）：`tests/contract/test_stage_class_wiring.py` 字节钉同趟重测（7 `BASELINE_SHA256` + `docs` `UNCHANGED_SHA256`，断言体未变）、`tasks.md`（GATE-1/T038/T041/DoD-4 12 模块 + FIS 9/9）、`plan.md`（F7，PLAN-EDIT minor）、`verification.md`（SC-007 改写 + GATE-1 读数块）、`test-evidence/review-repair-r1*` ×3；`requirements.md` 零改动；两载体保持 Implemented | PLAN-EDIT minor 已申报并经 `audit-plan-changes` 核实（`undeclared=false`，`classification=declared`） |
| 11 | repair U4 gate（驱动核验） | 状态脊 U4：wider 12 模块 584 passed / 10 failed（`comm -13` 空）；`validate-tasks` 0/0；`validate-requirements` 0/0；`pre-analyze --stage tasks` pass；`audit-plan-changes --base 629de9e2b --head 6871f2aee` declared minor | 无 |
| 12 | review round 2（本次） | 本报告 + round-2 `code-review.md`（archive=`code-review-20261216T120648Z.md`）+ `test-evidence/review2-*` + `review.jsonl`（E3 行，`status=ran`）+ `review-r1.jsonl`；定向集 637 模块（`stage_base=REVIEW_BASE`）：parallel 281 failed / 11020 passed / 4 skipped + serial 2 failed / 16 passed = 283 failed / 11036 passed / 4 skipped（rc 1），`comm -13 baseline(285) = 0`；F4 聚焦 169 passed / 3 failed、9 红名全 PASSED；wider 584 passed / 10 failed；smoke 77 passed rc 0；ARC `accept` / `agree`（final 4/4）；四条件全真 → 迁移 **executed** | 尝试 1 定向运行与评审侧写盘/`script-interface` 临时沙箱并发导致 2 条瞬时失败名（`test_t089…`、`test_seal_boundaries…`）——两者隔离复跑 2 passed，并在静止树干净重跑中消失（已披露于 `review2-targeted-run-attempt1-contaminated.txt` 与 §3 已知事实 ⑦） |

**过程段结论：pass（增量；无新增发现）。** round-1 的两条过程缺陷均关闭：**F1 关闭**（GATE-1 / T041 / T038 / DoD-4 已纳 12 模块清单，FIS affected 9/9 并在 `plan.md`/`tasks.md` 自洽）；**F2 关闭（以采纳方式）**——本轮驱动的 `TEST BUDGET` 将 targeted-set-v1 的 `stage_base` 锚定为 `REVIEW_BASE`（`a5627d6b7`），637 路径选择锚定评审 delta 且与 round-1 240 路径选择实现逐字节校准一致（同一程序在同锚点复现 round-1 选择）；阶段链完整、委托原文零改动、无 push、无越界写面、PLAN-EDIT 预期无（`review.md`/`code-review*.md`/`review*.jsonl`/`test-evidence/review2-*` + 迁移成立时的两载体 + Wrap-up 记账）。

## 2. Findings Summary

round 2 新增发现：**P0 0 · P1 0 · P2 0**（**round 1 发现维持，无新增**；round 1 的 F1–F4 均已按下方状态关闭）。

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 0 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 0 | Quality-of-life. Compounding gains across many specs. |

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 0 |
| Workflow | 0（round 1 F1/F2/F4 已关闭） |
| Documentation | 0（round 1 F3 已关闭） |

**Round 1 findings closure（本轮逐条表态）**

| Finding | Round-1 severity | Round-2 status | Closure evidence |
|---------|-----------------:|----------------|------------------|
| F4 — 字节钉守卫未同趟重测（9 条基线外失败名） | P0 | **closed** | 独立重算 7 stage + docs + humanize 全匹配 live；断言体逐字节未变；F4 聚焦 169 passed / 3 failed、9 原红名全 PASSED；wider 584/10、定向集 283 failed 全 ∈ 基线、`comm -13 = 0`（§3 F4） |
| F1 — GATE-1 / FIS 漏字节钉守卫（手挑清单） | P1 | **closed**（本线；框架级建议仍开放） | `tasks.md` GATE-1 / T041 = 12 模块；T038 / DoD-4 更新；`plan.md`/`tasks.md` FIS affected 9/9；`audit-plan-changes` declared minor `undeclared=false`；`validate-tasks` PASS 0/0（§3 F1） |
| F3 — SC-007 `pass` 论断超出证据面 | P1 | **closed** | `verification.md` SC-007 改写为 12 模块 wider suite 读数（584 passed / 10 failed、`comm -13` 空）；本评审独立复跑读数逐项一致（§3 F3） |
| F2 — review 定向集 `stage_base=REVIEW_HEAD` 与 delta 解耦 | P2 | **closed-by-adoption** | 本轮 `stage_base=a5627d6b7`（REVIEW_BASE）；637 路径选择覆盖 delta；选择元数据与 sha256 入 `review2-selection-meta.txt`/`review2-selection.txt`（§3 F2） |

### 2.1 Code Segment（裁决与指针）

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` | `git-delta-review.sh base --since a5627d6b7 --head 6871f2aee --json`（explicit；与 REVIEW_BASE 一致） |
| Head commit | `6871f2aeea406f5247db42e9b2b478aadbdefb95` | `REVIEW_HEAD`（explicit） |
| Base source | `explicit` | `base` / `triage` 输出 |
| Renderer mode | `renderer: text` | 记录头标记（非交互 agent 调用 → 文本模式） |
| Changed / judged / skipped / gap files | `343` / `26` / `317` / `0` | `code-review.md` `<!-- coverage-receipt -->` 块逐字段抄录（85 个 skip 选择器见 `test-evidence/review2-code-review-skip-selectors.txt`） |
| Segment verdict | `not-evaluated` | receipt 输出 `verdict=not-evaluated`（`blocking_entries=0`、`gap_files=0`、`skipped_files=317` > 0 — skips 不计覆盖信用）；非结论按命令模板 § Status Transition 披露、不阻断 |
| Gate verdict | `allow` | `report --summary --file code-review.md`：blocking 0 / important 0 / suggestion 1 / nitpick 0 / question 0 / praise 1；`blocking_entries=0`、`gate=allow`（退出 0） |
| Reason, when one applies | `not-evaluated`：skipped_files=317 > 0（跳过不计覆盖信用）；gap_files=0；无 blocking 条目；`report --summary --file` 退出 0 | `code-review.md` receipt 块 + `report` 输出 |
| Uncommitted scope | `> **未提交范围（未评审）**: 16 个未提交路径未计入本次评审对象（.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.json, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.stderr.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-clause-coverage.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-skip-selectors.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-steps.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f1-f3-check.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f4-guard-run.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f4-new-failures.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-gates.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-pin-remeasure.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-selection.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-smoke-2026-12-16.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-targeted-run.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-failed-names.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-new-failures.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-related-suite.txt）；本回执不对该范围给出任何结论。`（= 本阶段评审证据；回执时刻未提交，提交后成为评审证据） | `code-review.md` 披露句 |
| Record | `.specify/specs/127-deterministic-checklist-gate/code-review.md` | 非交互五步路径（base → triage → start → note ×2 → receipt → report → capture；capture 按框架帽 `skipped hat=framework`；steps 全文见 `test-evidence/review2-code-review-steps.txt`） |
| Archive | `.specify/specs/127-deterministic-checklist-gate/code-review-20261216T120648Z.md` | `start` 输出（round-1 记录轮转归档；1286 行，blocking 1 留档） |

代码段意见正文在 `code-review.md`（本报告不复述其正文）：**suggestion 1**（`tests/contract/test_checklist_gate.py:445`，round 1 延续：fresh-init 守卫仅断言 `st_size > 0`，非阻断）、**praise 1**（`tests/contract/test_stage_class_wiring.py:183`：字节钉同趟重测按文件自述合法路径、断言体未变、文档注释在位）。skip 317 件 = 108 per-tool 命令副本 + 61 技能镜像 + 15 其他编译/镜像 + 28 test-evidence + 2 baseline 名单 + 本轮新增记录类（`.specify/exec-quant/records`, `.specify/feedback`, `.specify/retention/closeout`, `.specify/session`, `checkpoints/*`, `review.md`, `code-review.md`；reason 全为法定 `generated` 或 `non-code-file`）；跳过不计覆盖信用；gap 0。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 301 成员 = plan EAS 292 成员（13 standard-spec-stage + 267 feature-delivery + 10 pinned-test + 2 lifecycle-target）+ stage-rule dated 成员 9（`checklists/requirements.md`、`checklists/requirements-quality-2026-12-16.md`、`checkpoints/01…07-implement.md` ×7） | plan `### Expected Artifact Set` + `## Project Structure` + 本切片阶段规则；round 1 机械复算 292 唯一 + 9；本轮区间 0 删除 |
| Coverage line | `301 / 301` — missing: none | 逐成员存在性（EAS 292/292、后段 9/9 在位；区间内 0 deletions）；另核验 FR 28/28、SC 9/9、条款 42/42、任务 48/48、绿点 42/42 |
| Missing members | none | — |
| Segment verdict | `pass`（F3 关闭；无新增发现） | 见下 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| — | — | — | — | round 2 无新增制品段发现；round 1 F3 关闭（`verification.md:59` SC-007 已改写为 12 模块 wider suite 实测读数，本评审独立复跑一致） |

**五维读数（增量）**：**完备性** 301/301（EAS 292 + dated 9 全部在位；repair 仅增 3 个 `test-evidence/review-repair-r1*` 记录文件，属证据落点类；区间 0 deletions）。**内部一致性** `validate-requirements.py` 0 error / 0 warning（402 行 / 37 定义行 / 6 shared strings）；`validate-tasks.py` PASS 0/0（48 任务行 / 42 任务行绿点）；`validate-decision-tensions.py` 0/0（3 records）；`pre-analyze-check --stage requirements|plan|tasks` 均 `decision=pass errors=0 advisories=7`（advisory 全为预期 missing-path/外部 brief 路径）；`decomposition-check --mode tasks` proceed（28 FR / 48 tasks ≤ 120/160）；`account-clause-coverage` claimed 42 / FR 28/28 / beyond baseline 0（0 error / 1 warning 既有 `clause-unparsable`）；`doc-consistency-check --faces reader` reader=pass 0 findings；`audit-plan-changes --base 629de9e2b --head 6871f2aee` → `touched_paths=[plan.md]`, `declaration_lines=1`, `undeclared=false`, `classification=declared`（+6/-4）；`compile-embeds --check` 87 units zero drift、`regen-command-copies --check` rc 0、`sync-mirrors --check` rc 0（六对 byte-identical，141 scripts 文件）；`script-interface-check --files` violations=0；两载体同趟 `Ready for Review` 一致。**可追溯性** 28 FR 全部有任务行承载、条款 42/42 `[green:]` 认领、48 任务全闭合、9 SC 均有状态行；SC-007 的 `pass` 与证据面现已一致（F3 关闭）。**依赖与前提** EP 全部 verified（round 1 复核）；`requirements.md` 区间 0 commits（`**Input**` 五段零 diff）；无新增前提假设。**验收诚实** 红跑五键块与 smoke 记录未被触碰（round 1 已验）；SC-009 `partial` supporting（五字段 ladder）为预期；SC-007 的 `status=pass` / `value` / `note` / `evidence` 与 `review2-wider-related-suite.txt` 独立读数一致（584 passed / 10 failed、`comm -13` 空）；smoke 本评审复跑 77 passed rc 0；ARC final 4/4 pass。无 P0 级「无测量即判过」。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` | 同 §2.1（`explicit`） |
| Head commit | `6871f2aeea406f5247db42e9b2b478aadbdefb95` | `REVIEW_HEAD` |
| Base source | `explicit` | `base` 输出与派发声明一致 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py` | `verification.md:22` 逐字；本评审复跑同命令 |
| Smoke exit code | `0`（复跑 77 passed, 196 warnings in 7.65s） | `test-evidence/review2-smoke-2026-12-16.txt`；原记录 `smoke-2026-12-16.txt` 一致 |
| Smoke evidence path | `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-smoke-2026-12-16.txt`（存在且非空；原 `smoke-2026-12-16.txt` 亦存在非空） | 本评审复跑捕获 + `verification.md:24` |
| Scope and regression verdict | **范围：pass；回归：pass**——修复 delta 7 文件（`tests/contract/test_stage_class_wiring.py` +28/-（钉值 7 + docs 1 + 注释；断言体逐字节未变）、`tasks.md`、`plan.md`（declared minor）、`verification.md`、3 个 `test-evidence/review-repair-r1*`）；零代码行为改动、`requirements.md` 零改动；区间 343 文件 = round-1 311 + 记录/修复 32。**回归**：F4 独立复验全绿（见下）；定向集 637 模块：parallel 281 failed / 11020 passed / 4 skipped + serial 2 failed / 16 passed = **283 failed / 11036 passed / 4 skipped**（rc 1，189s），失败名逐个 ∈ 冻结 285 名基线（`comm -13 = 0`）；F4 聚焦两模块 3 failed / 169 passed（3 名全 ∈ 基线）、9 个原红名全 PASSED（`comm -13 = 0`）；wider related suite 12 模块 584 passed / 10 failed（全 ∈ 基线，`comm -13 = 0`） | `test-evidence/review2-targeted-run.txt`、`review2-targeted-failed-names.txt`、`review2-new-failures.txt`（0 行）、`review2-selection.txt` / `review2-selection-meta.txt`、`review2-f4-guard-run.txt`、`review2-pin-remeasure.txt`、`review2-wider-related-suite.txt`、`review.jsonl`（E3 行）+ `review2-gates.txt` |
| Segment verdict | `pass`（P0 F4 关闭；无新增发现） | 见下 |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| — | — | — | — | round 2 无新增实现段发现；round 1 P0 F4 关闭（字节钉重测独立实测匹配、9 红名转绿、`comm -13 = 0`） |

**P0 F4 关闭判据的独立复验（不引用修复轮自报）**：

1. **聚焦两模块实跑**（`tests/contract/test_stage_class_wiring.py` + `tests/contract/test_humanize_command_surface.py`，`-v`）：`================= 3 failed, 169 passed, 384 warnings in 6.71s ==================`；round-1 的 9 个红名全部 `PASSED`（`test_stripping_the_card_restores_the_baseline_bytes[requirements|clarify|plan|tasks|checklist|analyze|implement]` 7 条 + `test_clarify_is_inside_and_the_other_entry_points_are_untouched` 1 条 + `test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured` 1 条）；3 条失败名（`test_c06_registry_rows_resolve`、`test_wc10_feature_062_status_held`、`test_wc11_feature_row_name_description`）均在冻结基线 285 名内；`comm -13 = 0`（`review2-f4-guard-run.txt`）。
2. **字节钉独立重算**：导入模块自身 `strip_wiring` / `_sha256_text` 对 live `templates/commands/<stem>.md` 重算——7 条 `BASELINE_SHA256` 与 `docs` 的 `UNCHANGED_SHA256`、`humanize` 的 `UNCHANGED_SHA256` 全部 `match=True`；`humanize.md` 跨评审区间逐字节相同（sha `0b15f436…`）；对比 `git show 629de9e2b:` 旧钉值 7 条 stage + `docs` 均更新、`humanize` 未变；修复 diff 28 行变更中「非注释非钉值 hex」行数 = **0**；两处 pin 测试函数体 old vs new `byte-identical`（`pin-test bodies identical old vs new: True`，`assertion statement lines old==new: True`）；`OVERALL_PIN_AND_ASSERTION_CHECK: PASS`（`review2-pin-remeasure.txt`）。
3. **wider related suite 12 模块**：`================ 10 failed, 584 passed, 576 warnings in 12.93s =================`；10 失败名全 ∈ 冻结基线；`comm -13 = 0`（`review2-wider-related-suite.txt`）。
4. **定向集 targeted-set-v1（`stage_base=REVIEW_BASE` `a5627d6b7`）**：固定程序选中 637/656 候选模块（sha256 `5b4f2c247f0e07b8053bac83acab12d54e33fdaa0b8469d2b89b84c300026ba5`；同一实现用 round-1 锚点 `629de9e2b`/`803927e45` 复现 240 路径选择、与 `review-selection.txt` 逐字节一致）；静止树干净运行：`=== 281 failed, 11020 passed, 4 skipped, 1922 warnings in 135.93s (0:02:15) ====` + `========= 2 failed, 16 passed, 11312 deselected, 10 warnings in 27.43s =========` → 283 failed / 11036 passed / 4 skipped，rc 1；`LC_ALL=C comm -13 baseline-failed.txt(285) review2-targeted-failed-names.txt(283)` = **空**（new_failures 0；2 条基线名现已通过，属基线内）；round-1 的 9 个新失败名在失败名单中计数 0（`review2-targeted-run.txt`、`review2-new-failures.txt` 0 行）。**尝试 1 污染披露**：首次后台运行与评审侧写盘（`code-review.md` 轮转/`review2-*` 证据）及 `script-interface-check.py` 临时沙箱并发，出现 2 条瞬时失败名（`test_non_disposable_contract.py::test_t089_a_full_run_is_byte_identical_on_git_status` 的 git-status 快照捕获到并发写入；`test_seal_boundaries.py::test_there_is_one_live_spec_tree_and_one_archive` 的 `rglob` 撞上被删除的 `.specify/.tmp/script-interface-*/tree` 沙箱）；两者在静止树隔离复跑 **2 passed**，干净重跑中消失；attempt-1 完整捕获保留于 `review2-targeted-run-attempt1-contaminated.txt`。
5. **范围**：修复提交 7 文件仅测试钉值/注释、规格记账/验证记录与修复证据；`audit-plan-changes` 核实 `plan.md` 为 declared minor（`undeclared=false`）；无新服务/新机制；`requirements.md` 0 commits。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（checker 运行时刻的读数：`.specify/features.md` 127 行与 `.specify/features/127-deterministic-checklist-gate.md` `**Status**: Implemented` 一致）；迁移在本评审四条件判定之后执行，迁移后两载体读 `Ready for Review`（复跑 checker：`claimed_status=Ready for Review`，`verdict=accept`） | `closure-acceptance-check.py` 读数 `claimed_status`（`review2-arc.json` / `review2-arc-postmigration.json`） |
| `final_path` record, copied verbatim (7/7) | pass 4 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 4 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/127-deterministic-checklist-gate --repo . --json-out .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.json`（本次复跑 rc 0），逐字抄录，未重算 |
| Comparison verdict | `agree`（checker `verdict=accept` 与 claim `Implemented` 一致；迁移后复跑 claim `Ready for Review` 仍 `accept` / `agree`） | checker 输出与 claim 比对（无 `F-ACCEPTANCE`） |
| Failed condition, on refusal | none | ARC 未拒绝（`reasons=[]`、`waived=[]`；`completion_conditions` 四项全真：`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`） |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`tasks` 48 closed / 0 deferred / 0 in_progress / 0 open；`smoke` records 1 / exit_code `0` / evidence_exists true；`flow_class=execution`。ARC 的 `accept` 只覆盖 `final`-path 四行（SC-001…SC-004），不替代实现段的回归结论（no-substitution）；本轮实现段回归结论亦为 `pass`，两者一致。

### 2.5 Status Transition（`Implemented → Ready for Review`，判一次）

四条件合取（判据 owner：`templates/feature-details-template.md` § Canonical Status State Machine）：

| 条件 | 读数 | 结果 |
|------|------|------|
| (a) 无 `[~]` 延期任务（或已豁免） | 48 `[X]` / 0 `[~]` / 0 `[>]` / 0 `[ ]`（`open_or_gt_any=0`、`deferred_tilde=0`）；ARC `tasks.deferred=0`、`no_open_rows=true` | ✅ |
| (b) 评审证据已产出 | 本文件（round-2 `review.md`，含 Round 1 superseded 历史块）+ round-2 `code-review.md`（archive=`code-review-20261216T120648Z.md`）+ `test-evidence/review2-*` + `review.jsonl`（E3 行：`row_type=stage-status`、`status=ran`、`new_failures=[]`）+ `review-r1.jsonl` | ✅ |
| (c) 当前 `code-review.md` 无 `blocking` 条目 | `report --summary --file code-review.md`：`blocking_entries=0`、`gate=allow`（退出 0）；1 条 suggestion、1 条 praise，无 blocking/important | ✅ |
| (d) 无 `final` 路径判据处于 blocked / deferred / fail | `final_path` pass 4 / blocked 0 / deferred 0 / fail 0 / partial 0 / unknown 0（`review2-arc.json` 及迁移后复跑）；无需 waive | ✅ |

**判定：`Implemented → Ready for Review` executed。** 四条件合取全真，无拒绝字面（no refusal literal）。两载体在本次提交内同趟翻转：`.specify/features.md` 127 行（Status `Ready for Review`，表头 **Last Updated** 与数据行同趟编辑）+ `.specify/features/127-deterministic-checklist-gate.md`（`**Status**: Ready for Review` + Status Tracking 新行 + Last Updated 追加）。**上一等级验证留痕**（截至迁移前）：implement U4 判定 PASS、`closure-verdict.json` `verdict=accept`（候选树 `840f4cc74` + U4 在 `edcfc39c0` 确切树复跑 accept）、smoke 记录 `exit_code=0`（本轮复跑 77 passed）、48/48 任务行 `[X]`、4 包 verifier 7/7 · 15/15 · 16/16 · 13/13、ARC final 4/4 pass、`HARD_GATE_END_SHA=edcfc39c0`——均保留于本记录、`verification.md` 与既有评审/实现证据中，供后续阶段追溯。

## 3. Findings（Problems & Improvement Targets）

**round 2：round 1 发现维持，无新增。** 无新增 P0/P1/P2 发现；round 1 的 F1–F4 关闭复验如下（原 finding 的完整问题描述与证据见被取代的 round-1 报告记录与 `code-review-20261216T120648Z.md`）。

### F4 — delta 引入 9 条冻结基线外失败名：命令模板字节被编译扇出改写而字节钉未同趟重测（round 1 P0）— **closed**

- **Round-2 status**: closed（独立实测复验，不引用修复轮自报）
- **Location**: `tests/contract/test_stage_class_wiring.py:183`（`BASELINE_SHA256`，7 行）、`:246`（`UNCHANGED_SHA256`）；`tests/contract/test_humanize_command_surface.py:1849`（`test_wc13_stage_class_pin_remeasured` 复断言）
- **Closure evidence**（verbatim quotes）：

  ```
  ================= 3 failed, 169 passed, 384 warnings in 6.71s ==================
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[requirements]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[clarify]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[plan]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[tasks]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[checklist]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[analyze]
  PASSED tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[implement]
  PASSED tests/contract/test_stage_class_wiring.py::test_clarify_is_inside_and_the_other_entry_points_are_untouched
  PASSED tests/contract/test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured
  ```

  ```
  requirements: live=290a8f6131cca61a6f98597a12be77be8c97a09c6f6e5de2c0e57ee84b3fa855 pin=290a8f61… match=True
  docs: live=1a7ff9bd338a5d37ae2f227518f229b7c99d035faf1b5ec541e3445b3fea3d57 pin=1a7ff9bd… match=True
  humanize: live=0b15f4364eb1319f7daf48a3a2bd86a95e12f8c3b940475537a1f2cbb9d76cc1 pin=0b15f436… match=True
  diff added/removed lines: 28 | non-comment non-pin-hex lines: 0
  pin-test bodies identical old vs new: True
  assertion statement lines old==new: True
  OVERALL_PIN_AND_ASSERTION_CHECK: PASS
  ```

  ```
  === 281 failed, 11020 passed, 4 skipped, 1922 warnings in 135.93s (0:02:15) ====
  ========= 2 failed, 16 passed, 11312 deselected, 10 warnings in 27.43s =========
  # failed_name_count: 283
  # comm_lines: 0
  ```

- **Why closed**: 7 条 `BASELINE_SHA256` + `docs` 的 `UNCHANGED_SHA256` 已按该文件自述的合法编辑路径重测且断言体逐字节未变；`humanize.md` 跨区间未变且钉值成立；原 9 条红名全部转绿；不引用修复轮自报的独立重算/复跑读数与 `verification.md` SC-007 声明一致；定向集（阶段锚定 REVIEW_BASE）`comm -13 = 0`。
- **Residual**: 无；`tests/contract/test_checklist_gate.py:445` 的 `st_size > 0` 建议（非阻断）仍为 code-review suggestion，归 §5.3。

### F1 — 同趟钉值清单与 Completion Gate 手挑模块清单漏字节钉守卫（round 1 P1）— **closed（本线）**

- **Round-2 status**: closed（本线制品与记账已修正）；框架级改进建议仍开放（§5.1 / §5.3）
- **Location**: `.specify/specs/127-deterministic-checklist-gate/tasks.md:29`（GATE-1）；`:278`（T041）；`:543`（plan F7）；`:547`（FIS Reading）
- **Closure evidence**（verbatim quotes）：

  ```
  GATE-1 module count: 12
    ... tests/contract/test_stage_class_wiring.py
    ... tests/contract/test_humanize_command_surface.py
  T041 line mentions 12 modules: True
  T041 names both modules: True
  F7 pattern includes BASELINE_SHA256|UNCHANGED_SHA256: True
  .specify/specs/127-deterministic-checklist-gate/plan.md: **Reading**: hits — `affected: 9 test files / 9 fact entries`（… `test_stage_class_wiring.py`、`test_humanize_command_surface.py` …）
  ```

  ```
  "touched_paths": [
    ".specify/specs/127-deterministic-checklist-gate/plan.md"
  ],
  "declaration_lines": [
    "PLAN-EDIT: .specify/specs/127-deterministic-checklist-gate/plan.md — Fact Impact Sweep F7 pattern 增加 BASELINE_SHA256|UNCHANGED_SHA256 字节钉命中面、补记两个 affected 模块并把 Reading 更新为 9 test files / 9 fact entries（review-repair-r1）；分类=minor"
  ],
  "undeclared": false,
  "undeclared_paths": [],
  "classification": "declared",
  ```

- **Why closed**: GATE-1 与 T041 的模块清单已扩为 12 模块并点名两个字节钉守卫；T038 / DoD-4 同步；FIS affected 记账在 `plan.md` 与 `tasks.md` 自洽为 9 test files / 9 fact entries 且两个模块落表为 `execute re-pin`（T038, T041）；`validate-tasks.py` PASS 0/0、48 任务 / 42 任务行绿点不变；`plan.md` 触碰经 `audit-plan-changes` 核实为 declared minor（`undeclared=false`）。
- **Residual**: 框架级建议（FIS 命中面、GATE-1 机械派生）仍 open，见 §5。

### F3 — SC-007 `pass` 论断超出其证据面（验收诚实）（round 1 P1）— **closed**

- **Round-2 status**: closed
- **Location**: `.specify/specs/127-deterministic-checklist-gate/verification.md:58-61`（`SC-007_status` / `SC-007_value` / `SC-007_note` / `SC-007_evidence`）
- **Closure evidence**（verbatim quotes）：

  ```
  SC-007_status=pass
  SC-007_value=new guards green (77 passed); wider related guard suite after review-repair-r1: 12 modules (original 10 + tests/contract/test_stage_class_wiring.py + tests/contract/test_humanize_command_surface.py) 584 passed / 10 failed all within frozen baseline-failed.txt (285 entries), comm -13 empty (zero new failure names); byte pins re-measured same trip with no weakened assertions (...); ... existing validators untouched
  SC-007_evidence=test-evidence/us7-new-guards.txt; test-evidence/us7-repin.txt; test-evidence/us7-related-suite.txt; test-evidence/review-repair-r1-guard-run.txt; test-evidence/out-of-scope-preservation.txt
  ```

  ```
  ================ 10 failed, 584 passed, 576 warnings in 12.93s =================
  # failed_name_count: 10
  # comm_lines: 0
  ```

- **Why closed**: `SC-007_value` / `SC-007_evidence` 已改写为 12 模块 wider related suite 读数并纳入 `review-repair-r1-guard-run.txt`；本评审独立复跑同 12 模块得到逐项一致的 584 passed / 10 failed（全在冻结基线 285 名内）、`comm -13` 空，`SC-007_status=pass` 与证据面一致。
- **Residual**: 无（SC-007 为 supporting path；SC-009 partial supporting 为预期，未变）。

### F2 — review 阶段 targeted-set-v1 锚定 `stage_base=REVIEW_HEAD`，选择与评审 delta 解耦（round 1 P2）— **closed-by-adoption**

- **Round-2 status**: closed（以采纳关闭 — 本轮驱动将 `stage_base` 锚定为 `REVIEW_BASE`）
- **Location**: 本线派发指令 `TEST BUDGET` 块；证据 `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-selection-meta.txt`
- **Closure evidence**（verbatim quote）：

  ```
  stage_base: a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe (REVIEW_BASE; F2 fix: anchor selection to the review delta)
  head: 6871f2aeea406f5247db42e9b2b478aadbdefb95 (REVIEW_HEAD, declared interval advance)
  changed_paths_count: 343
  selected_paths_count: 637
  selected_paths_sha256: 5b4f2c247f0e07b8053bac83acab12d54e33fdaa0b8469d2b89b84c300026ba5
  calibration: same implementation reproduces round-1 selection exactly (stage_base=629de9e2b, head=803927e45 -> 240 paths, byte-identical to review-selection.txt sha256 da2a03bc…)
  ```

- **Why closed**: 本轮 `stage_base=a5627d6b7`（REVIEW_BASE），changed_paths 覆盖整个评审 delta（343 路径），固定程序选出 637/656 候选并包含本特性三个新测试模块与两个字节钉守卫模块；同一实现可完美复现 round-1 的 240 路径选择；选择元数据、sha256 与充分性均已记录。框架源码（`skills/external/sdd-loop-driver/references/stage-prompts.md` / `efficiency-model.md`）的锚点建议仍为 open（§5.2），但本线的派发已采纳修复并完成验证。

### 已知事实（非缺陷，已复核）

- **① 基线既有失败**：冻结 `baseline-failed.txt` 285 名（implement E2 全量槽位）是唯一基线；本轮 283 failed 名全部 ∈ 基线（`comm -13 = 0`）；`tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present` 与 `::test_in_set_structural_invariants` 仍在基线内；2 条基线名本轮通过（`test_clause_coverage.py::test_c10_openapi_clauses_are_method_keys_and_the_total_matches_the_census`、`test_context_management_readonly.py::test_containment_claims_are_decidable`），不构成回归。
- **② 闭合硬门**：两载体于 `edcfc39c0` 翻转 `Implemented`；候选树 `840f4cc74` 上 `closure-verdict.json` accept；U4 在 `edcfc39c0` 确切树复跑 accept（`u4-rerun.json`）；`HARD_GATE_END_SHA=edcfc39c0`；本评审 ARC 复跑 accept（final 4/4）。
- **③ 记账与披露**：驱动侧补跑 analyze / implement Wrap-up 记账；pkg4 T048 按证据补勾 T001–T036；pkg1 verifier 只读窥视 129 线 tmp verdict（隔离项只读、未改动、已披露）。
- **④ analyze 回环**：8 轮（23 条确认 C/H 全闭合、0 downgrade / 0 reject）；6 次 rebaseline（`approved_baseline_commit=6a652f9fa`）；plan-owned 触碰均 `PLAN-EDIT minor` 且 `audit-plan-changes` 核实。
- **⑤ 延后与 partial**：analyze 开放 M/L 36 条有意延后；`SC-009_status=partial`（supporting，五字段 ladder 完整）为预期。
- **⑥ audit-plan-changes**：basename pathspec 会把 `templates/commands/{plan,research}.md` 误判为 plan-owned（round 1 用 spec 相对路径复核）；本轮修复触碰仅为 spec 内 `plan.md`。
- **⑦ 定向集尝试 1 污染**：首次后台定向运行与评审侧写盘及 `script-interface-check.py` 沙箱并发，出现 2 条瞬时失败名（`test_t089_a_full_run_is_byte_identical_on_git_status`、`test_there_is_one_live_spec_tree_and_one_archive`）；隔离复跑 2 passed，静止树干净重跑 `comm -13 = 0`；完整捕获保留于 `review2-targeted-run-attempt1-contaminated.txt`（非 delta 回归）。

## 4. What Worked — Preserve (Brief)

- **字节钉重测的合法编辑路径**：`test_stage_class_wiring.py` 自述「strip 卡片恢复基线字节」的断言形状不变，只移动钉值并留 2026-12-16 / Feature 127 注释；断言体逐字节未变可机械核对。
- **wider related suite 证据面**：把字节钉守卫纳入 GATE-1 / related-suite（12 模块）后，SC-007 的读数与证据面一致，且可独立复跑逐项对齐。
- **F2 的锚点采纳**：`targeted-set-v1` 以 `REVIEW_BASE` 为 `stage_base` 后，选择覆盖整个评审 delta（637/656），且同一实现能逐字节复现 round-1 的 240 路径选择（校准可验证）。
- **修复提交的局部性**：7 文件仅测试钉值/注释、tasks/plan/verification 记账与 3 条修复证据；零代码行为改动；plan-owned 触碰以 PLAN-EDIT minor 申报并经 `audit-plan-changes` 核实。
- **静止树测量纪律**：并发写盘会污染 git-status 快照类与沙箱遍历类测试；保留 attempt-1 捕获、隔离复跑与干净重跑三份证据，比隐藏重跑更可审计。

## 5. spec-kit / SDD Improvement Recommendations

（round-1 框架级建议维持开放；本线缺陷已关闭，仅保留框架可回灌项。）

### 5.1 Template Improvements

- **FIS 增加字节钉/历史基线守卫命中面** — Target: `templates/plan-template.md`（§ Fact Impact Sweep）与 `skills/internal/create-plan/SKILL.md`（FIS 方法段）。Change: 扫描 `tests/` 中以 SHA-256/整文件字节钉住 `templates/`、`commands/`、`skills/` 路径的断言（如 `BASELINE_SHA256` / `UNCHANGED_SHA256` / `git show <base>:<path>`），命中即 affected，必须在 EAS 与允许差异集内落再钉或改写编辑形态。Source: F1 / F4。Expected impact: 编译面/模板机械扇出不再静默打红既有字节钉守卫。Status: open（framework 级）。

### 5.2 Command Prompt Improvements

- **review 派发块 `stage_base` 锚定被评审区间** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（中间阶段与 review block）与 `references/efficiency-model.md` §2.3。Change: 将 review 的 `targeted-set-v1` 输入 `stage_base` 固化取 `REVIEW_BASE`（或把 `REVIEW_BASE..REVIEW_HEAD` 的 changed_paths 显式并入），使固定选择程序锚定被评审 delta。Source: F2。Expected impact: review 定向集真正覆盖被评审 delta 的测试面。Status: open（framework 级；本线派发已采纳并验证，637 路径选择覆盖 delta）。

### 5.3 Automation / Script Improvements

- **GATE-1 测试集机械派生** — Target: `templates/tasks-template.md`（§ Completion Gate GATE-1）与 `skills/internal/implement-feature/SKILL.md`。Change: GATE-1 / related-suite 不得只列手挑模块；要求由 `targeted-set-v1` 机械派生或显式说明与改动文件的覆盖关系（含受钉更新模块的字节钉守卫）。Source: F1。Expected impact: implement 阶段即暴露本类回归，减少 review 拒绝轮。Status: open（framework 级）。
- **`test_checklist_gate` 分发断言加强（非阻断）** — Target: `tests/contract/test_checklist_gate.py:445`。Change: 将 fresh-init 分发校验器断言从 `st_size > 0` 提升为与 `scripts/python/validate-checklist.py` 的字节相等（T039 证据已测 `sha_distributed == sha_validator_source`）。Source: code-review suggestion（round 1 延续至 round 2 代码段记录）。Expected impact: 分发陈旧副本被守卫直接拦住。Status: open（本线非阻断建议）。

### 5.4 Workflow Improvements

- **SC-007 / GATE-1 证据面与措辞对齐** — Target: 本线 `.specify/specs/127-deterministic-checklist-gate/verification.md:59-61`、`tasks.md:29`。Change: F4 修复后纳入两字节钉模块复跑，以实测读数改写 SC-007 值/证据；`tasks.md` GATE-1/T041 列 12 模块。Source: F3 / F1。Expected impact: 验收诚实读数与实测一致。Status: **closed（本线已落地）**。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P0 | （本线无剩余 P0：F4 已关闭并经独立复验） | — | — |
| P1 | FIS 增加字节钉/历史基线守卫命中面；GATE-1 测试集由 `targeted-set-v1` 机械派生（framework 级） | `templates/plan-template.md`；`templates/tasks-template.md`；`skills/internal/*` | F1 / F4 |
| P2 | review 定向集 `stage_base` 锚定 `REVIEW_BASE` 或将区间 changed_paths 并入（framework 级；本线已采纳） | `stage-prompts.md`（review block）；`efficiency-model.md` §2.3 | F2 |
| P2 | fresh-init 分发断言提升为字节相等（非阻断） | `tests/contract/test_checklist_gate.py:445` | code-review suggestion 1 |

## 7. Self-Containment Check

- [x] Every recommendation target above is repo-relative (primary), with an absolute path only as a parenthetical supplement; the dispatch brief is marked `external` with its reason. (No `REC-…` durable ids coined this run.)
- [x] Every finding F1–F4 in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file.
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No new P0 findings were raised in round 2; the P0 independent-validation pass is vacuously satisfied. Round 1's P0 F4 was confirmed by an independent fresh-context read-only validation subagent in round 1 and is now independently re-verified closed by direct measurement in this round (pin recompute, 9 red names green, targeted-set `comm -13 = 0`).**

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

---

## 评审产物与证据索引（round 2）

| Path | Content |
|------|---------|
| `.specify/specs/127-deterministic-checklist-gate/review.md` | 本报告（round 2 四段增量 + ARC + 迁移 executed + Round 1 superseded 历史块） |
| `.specify/specs/127-deterministic-checklist-gate/code-review.md` | 代码段 round-2 记录（blocking 0 / suggestion 1 / praise 1；receipt changed 343 / judged 26 / skipped 317 / gap 0；gate allow） |
| `.specify/specs/127-deterministic-checklist-gate/code-review-20261216T120648Z.md` | 归档 round-1 代码段记录（blocking 1；1286 行） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review.jsonl` | round-2 E3 `stage-status` 行（`status=ran`；stage_base=a5627d6b7；637 selected；11036 passed / 283 failed / 4 skipped；`new_failures[]` 空） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review-r1.jsonl` | round-1 E3 `stage-status` 行原样保留 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-selection.txt` | targeted-set-v1 选择（637 路径，sha256 `5b4f2c24…`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-selection-meta.txt` | 选择元数据（stage_base=REVIEW_BASE、changed_paths 343、校准与充分性） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-targeted-run.txt` | 定向集干净运行完整捕获（parallel 281 failed / 11020 passed / 4 skipped + serial 2 failed / 16 passed；rc 1；189s；`comm -13 = 0`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-targeted-run-attempt1-contaminated.txt` | 尝试 1 受污染捕获（披露；2 瞬时失败名） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-targeted-failed-names.txt` | 定向集失败名 283 条（干净运行） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-new-failures.txt` | 基线外新失败 0 行（空） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f4-guard-run.txt` | F4 聚焦两模块捕获（169 passed / 3 failed；9 原红名 PASSED；`comm -13 = 0`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-pin-remeasure.txt` | 字节钉独立重算 + 断言强度核对（`OVERALL_PIN_AND_ASSERTION_CHECK: PASS`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-related-suite.txt` | 12 模块 wider related suite 捕获（584 passed / 10 failed；`comm -13 = 0`） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-smoke-2026-12-16.txt` | smoke 复跑完整捕获（77 passed，rc 0，7.65s） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.json` | ARC 检查器原样输出（accept / final 4/4 / claimed Implemented） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc-postmigration.json` | 迁移后 ARC 复跑输出（accept / claimed Ready for Review） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-gates.txt` | 只读确定性门读数（validate-requirements / validate-tasks / decision-tensions / pre-analyze ×3 / decomposition / clause-coverage / doc-consistency reader / compile-embeds / regen / sync-mirrors / script-interface / audit-plan-changes / SC-007 行） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f1-f3-check.txt` | F1/F3 关闭核对（GATE-1 12 模块、T041、FIS 9/9、F7、requirements 0 commits、0 deletions、SC-007 行） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-artifact-check.txt` | 制品计数与区间无删除核对 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-steps.txt` | 代码段非交互路径 base / triage / start / note ×2 / receipt / report / capture 读数与归档名 |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-skip-selectors.txt` | receipt 的 85 个 skip 选择器（317 文件） |
| `.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-clause-coverage.txt` | `account-clause-coverage` 完整输出（claimed 42 / FR 28/28） |
| `.specify/retention/closeout/`（本阶段收据） | Wrap-up 记账三步（Run Determination / Exec Quant / Feedback）+ close-out receipt |
