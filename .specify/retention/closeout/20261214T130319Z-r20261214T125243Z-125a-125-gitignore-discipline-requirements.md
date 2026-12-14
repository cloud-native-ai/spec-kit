# Close-out Receipt — 125-gitignore-discipline / requirements

- **Run**: `r20261214T125243Z-125a` · stage `requirements`（写面 = spec 制品 + 特性注册 + 阶段证据 + wrap-up 记账 + 本收据；`journal.md` 归观察者，本 run 未写）
- **Receipt written at**: `20261214T130319Z`
- **Artifacts produced**: `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / 14 assumptions / 10 RS / 6 EP；Input 逐字）、`checklists/requirements.md`、阶段证据（`test-evidence/flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `measurements-2026-12-14.txt` / `verbatim-check.txt` / `requirements.jsonl`）、`.specify/features/125-gitignore-discipline.md`、`.specify/features.md`（125 行，Total 119 → 120）— 已由 `9d22d75d3` 提交（artifact commit）。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261214T130300Z-run-determination-speckit-requirements-r20261214t125243z-125.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261214T130303073409Z-4204a5e5.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261214T130306Z-speckit-requirements.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261214T130319Z-r20261214T125243Z-125a-125-gitignore-discipline-requirements.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. `create-new-requirements.sh` 未运行：本线分支 `125-gitignore-discipline` 已由驱动预建，脚本按「spec 目录 ∪ 分支名」推导最高号 +1 会得出 126 并 `git checkout -b` 切换分支——与固定身份冲突。按已记录意图就地纠正：手工建 spec 目录并从模板落 requirements.md（等价于脚本的模板拷贝步骤，仅跳过号推导与建分支）；已记入 feedback（与 123/124 线同类摩擦的再次观测）。
2. run-determination 未获得 session/token/elapsed 源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`；未虚构数值。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261214T130319Z-r20261214T125243Z-125a-125-gitignore-discipline-requirements.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `125-gitignore-discipline` 的合并归驱动 U6；本阶段只推进 requirements |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（两条，均具名） |
| failure | none |
