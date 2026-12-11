# Close-out Receipt — 124-docs-pattern-discipline / requirements

- **Run**: `r20261211T040000Z-124a` · stage `requirements`（写面 = spec 制品 + 特性注册 + 阶段证据 + wrap-up 记账 + 本收据；`journal.md` 归观察者，本 run 未写）
- **Receipt written at**: `20261211T063051Z`
- **Artifacts produced**: `.specify/specs/124-docs-pattern-discipline/requirements.md`（23 FR / 10 SC / 12 assumptions / 9 RS / 6 EP；Input 与 R1/R2 正文逐字）、`checklists/requirements.md`、阶段证据（`test-evidence/flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `measurements-2026-12-11.txt` / `verbatim-check.txt` / `requirements.jsonl`）、`.specify/features/124-docs-pattern-discipline.md`、`.specify/features.md`（124 行，Total 118 → 119）— 已由 `ccf62e0c6` 提交（artifact commit）。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261211T063023Z-run-determination-speckit-requirements-r20261211t040000z-124.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261211T063023751613Z-f866799e.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261211T063035Z-speckit-requirements.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261211T063051Z-r20261211T040000Z-124a-124-docs-pattern-discipline-requirements.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. `create-new-requirements.sh` 未运行：本线分支 `124-docs-pattern-discipline` 已由驱动预建，脚本按「spec 目录 ∪ 分支名」推导最高号 +1 会得出 125 并 `checkout -b` 切换分支——与固定身份冲突。按已记录意图就地纠正：手工建 spec 目录并从模板落 requirements.md（等价于脚本的模板拷贝步骤，仅跳过号推导与建分支）；已记入 feedback（与 123 线同类摩擦的第二次观测）。
2. run-determination 未获得 session/token/elapsed 源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`；未虚构数值。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261211T063051Z-r20261211T040000Z-124a-124-docs-pattern-discipline-requirements.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `124-docs-pattern-discipline` 的合并归驱动 U6；本阶段只推进 requirements |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（两条，均具名） |
| failure | none |
