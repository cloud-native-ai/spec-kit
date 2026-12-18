# Close-out Receipt — 131-pre-action-structure-review / requirements

- **Run**: `r20261218T024027Z-131a` · stage `requirements`（写面 = spec 制品 + 特性注册 + 阶段证据 + wrap-up 记账 + 本收据；`journal.md` 归观察者，本 run 未写）
- **Receipt written at**: `20261218T025148Z`
- **Artifacts produced**: `.specify/specs/131-pre-action-structure-review/requirements.md`（25 FR / 10 SC / 17 assumptions / 10 RS / 6 EP / 4 shared strings；Input 逐字承载 brief §1.1 两段原文）、`checklists/requirements.md`、阶段证据（`test-evidence/flow-class-lookup-before.txt` / `flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `verbatim-check.txt` / `measurements-2026-12-18.txt` / `requirements.jsonl`）、`.specify/features/131-pre-action-structure-review.md`、`.specify/features.md`（131 行，Total 123 → 124）— 已由 artifact commit `ec82931d7` 提交。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261218T025137Z-run-determination-speckit-requirements-r20261218t024027z-131.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261218T025138203418Z-4de3a36b.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261218T025145Z-speckit-requirements.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261218T025148Z-r20261218T024027Z-131a-131-pre-action-structure-review-requirements.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. `create-new-requirements.sh` 未运行：本线分支 `131-pre-action-structure-review` 已由驱动预建并按固定身份 131 / slug `pre-action-structure-review` 手工 scaffold spec 目录与模板 `requirements.md`；脚本按「spec 目录 ∪ 分支名」推导最高号 +1 会得出新号并 `git checkout -b` 切换分支——与固定身份冲突。已按已记录意图就地填写，并在 feedback 记录（与 123/124/125/129 线同类摩擦的再次观测）。
2. run-determination 未获得 session/token/elapsed 源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`；未虚构数值。
3. 只读缺陷/容忍度探针在受制裁临时根 `<worktree>/.specify/.tmp/probe-131/` 运行后已清理（不提交）；读数记录于 `test-evidence/measurements-2026-12-18.txt`。
4. 词汇表提案未写入 `.specify/glossary.md`：本阶段写线（owned_paths）不含共享规范登记册；「Pre-Action Structure Review」术语的 wrap-up 提案留给拥有该登记册写线的阶段处理（未静默丢弃，在此具名披露）。
5. pre-analyze 在 requirements 阶段报 15 条 missing-path advisory，均为本特性尚未落盘的交付路径（owner 定义、声明 fact、其 `.specify/` 镜像、引擎镜像）；属预期，decision=pass（0 error）。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261218T025148Z-r20261218T024027Z-131a-131-pre-action-structure-review-requirements.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `131-pre-action-structure-review` 的合并归驱动 U6；本阶段只推进 requirements |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（五条，均具名） |
| failure | none |
