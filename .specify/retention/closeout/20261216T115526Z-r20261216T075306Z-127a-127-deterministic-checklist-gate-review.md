# Close-out Receipt — 127-deterministic-checklist-gate / review

- **Run**: `r20261216T075306Z-127a` · stage `review`（只读四段评审 + ARC；写面 = spec 评审制品〔`review.md` + `code-review.md` + `test-evidence/review-*` + `review.jsonl`〕+ wrap-up 记账 + 本收据；未改 requirements/plan/contracts/tasks/代码/宪法/instructions；未写 `journal.md`）
- **Unit**: `/speckit.review`（command；框架侧执行）· framework hat
- **Receipt written at**: `20261216T115526Z`
- **Review interval**: `REVIEW_BASE=a5627d6b7`（full `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe`）；`REVIEW_HEAD=629de9e2b`（full `629de9e2b1284be7f33e938f50ece3fed5338c49`）——与 implement 记录携带值一致；其后 `a27f54b51` / `803927e45` 为 range 外推记录提交
- **Artifacts produced**: `.specify/specs/127-deterministic-checklist-gate/review.md`（四段 + ARC + 迁移拒绝判定 + F1…F4）；`.specify/specs/127-deterministic-checklist-gate/code-review.md`（1290 行；receipt changed 311 / judged 24 / skipped 287 / gap 0；blocking 1 → gate `deny`；verdict `blocked`）；阶段证据（`test-evidence/review.jsonl` / `review-selection.txt` / `review-targeted-run.txt` / `review-targeted-failed-names.txt` / `review-new-failures.txt` / `review-smoke-2026-12-16.txt` / `review-arc.json` / `review-arc.stderr.txt` / `review-gates.txt` / `review-code-review-steps.txt` / `review-code-review-skip-selectors.txt`）；`review.jsonl`（E3 行，`status=ran`，stage_base=629de9e2b，176 failed / 5006 passed / 3 skipped，`new_failures[]` 9 条）
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261216T115517Z-run-determination-speckit-review-r20261216t075306z-127a.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261216T115523808172Z-328ac231.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261216T115523Z-speckit-review.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261216T115526Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-review.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. **迁移 refused（非缺陷，判定结果）**：`Implemented → Ready for Review` 四条件中 (c) 失败——当前 `code-review.md` 含 1 条 `blocking`（`tests/contract/test_stage_class_wiring.py:176`）；按无人值守 disposition 记 named refusal literal `blocking-unresolved` 于 `review.md` §2.1 与本收据；两载体保持 `Implemented`（未翻转、未降级、未推断豁免）；无用户豁免。
2. **组合双记录**：本次派发产物清单写 `review.md` + `test-evidence/`；按 `/speckit.review` 组合规则（templates/commands/review.md § Output and placement）triage=`run` 时另落 `code-review.md`（首次运行，archive=`none`；非交互五步 base→start→note×4→receipt→report，capture 按框架帽 `skipped hat=framework`）。与 125 线同一先例。
3. **四单元普查**：派发指令指定 unit-id `/speckit.review`，本单代理阶段按该命令单元以 run id `r20261216T075306Z-127a` 记录 Wrap-up 三步；`skill:review-sdd-process` / `skill:review-feature-quality` / `skill:code-review` 三个技能单元未单独落记录（与 125 线前序阶段单 unit 记账同型，披露）。
4. **run-determination 四轴**：未获 session / token / elapsed 源参数且未声明检查源（`artifact_correctness = no_declared_checks`），四轴按引擎读数 `not_evaluated`，未虚构数值；`trigger_feedback=false`。阈值提示按组合规则**未浮现**：feedback `should_prompt=true`（count_since_submission=869 / threshold=10）但同 run routing bit `trigger_feedback=false`（`.specify/shared/workflow/feedback-step.md` § Run Determination 两布尔组合规则），如实披露。
5. **测试预算读数**：只跑定向集（targeted-set-v1，stage_base=629de9e2b，240 文件，sha256 `da2a03bc2bc98a641f5306376b0ddcd993b5799a1c27624212580365317b6279`）：parallel 174 failed / 4991 passed / 3 skipped + serial 2 failed / 15 passed（合计 176 failed / 5006 passed / 3 skipped，rc 1，118s）；名字级比较 `LC_ALL=C comm -13 baseline-failed.txt(285) = 9` 条新失败名（F4）。另按实现段 smoke 三元组义务复跑 smoke 命令（77 passed，rc 0，9s）并捕获 `review-smoke-2026-12-16.txt`；未跑全量（closure 槽位归驱动 review 后执行）。
6. **P0 独立验证与事实纠正**：F4 经 fresh-context 只读验证子代理 confirm（P0）；其指出旧表述称 `humanize.md` 字节也变，复核为**未变**（`templates/commands/humanize.md` 不在 27 个编译命令模板之列；`test_wc13` 失败在其 `STAGE_STEMS` 循环的 `requirements` 钉断言 `:1849`）；`code-review.md` 中 blocking 意见文本已更正并留痕于 `test-evidence/review-code-review-steps.txt` 的 Correction note（receipt 块与 heading 计数未动：blocking_entries=1、gate=deny）。
7. **定向集选择与原 delta 解耦**：stage_base=629de9e2b（=REVIEW_HEAD）使 changed_paths 仅含 12 个记录文件；240 文件选中集不含本特性 3 个新测试模块与 4 个受钉模块（smoke 复跑与 implement 读数覆盖）——已记为 `review.md` F2（P2）与 `review.jsonl` sufficiency。
8. **Docs Sync Eval**：无需记录（只读评审，只增评审产物/证据/记账，不改文档空间或 owner 正文）。Token 反思：固定程序选择、程序化计数、单次定向运行 + 单次 smoke，未发现可避免的额外消耗，feedback points 未追加 `token-efficiency` 条目。
9. **已知事实 ①–⑥**（基线既有失败、closure 硬门身份链、记账补跑/补勾/只读窥视披露、analyze 8 轮回环与 rebaseline、开放 M/L 36 条与 SC-009 partial、audit-plan-changes basename 误报）经复核如实入报告，不作为缺陷。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261216T115526Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-review.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `127-deterministic-checklist-gate` 的合并归驱动 U6；且派发指令不 push |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（九条，均具名） |
| failure | none（评审四段均完成并成文；迁移按判据 refused，见 deviations 1） |
