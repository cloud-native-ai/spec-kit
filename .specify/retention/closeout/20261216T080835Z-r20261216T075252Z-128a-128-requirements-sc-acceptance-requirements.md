# Close-out Receipt — 128-requirements-sc-acceptance / requirements

- **Run**: `r20261216T075252Z-128a` · stage `requirements`（写面 = spec 制品 + 特性注册 + 阶段证据 + wrap-up 记账 + 本收据；observer journal 归观察者，本 run 未写）
- **Receipt written at**: `20261216T080835Z`
- **Artifacts produced**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`（22 FR / 10 SC / 3 STR / 14 assumptions / 8 RS / 8 EP；Input 与两条 backlog 原文逐字）、`checklists/requirements.md`、阶段证据（`test-evidence/flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `measurements-2026-12-16.txt` / `verbatim-check.txt` / `requirements.jsonl`）、`.specify/features/128-requirements-sc-acceptance.md`、`.specify/features.md`（128 行，Total 120 → 121）— 已由 `1ea8eff48` 提交（artifact commit）。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261216T080826Z-run-determination-speckit-requirements-r20261216t075252z-128.md` | committed (new) | `.specify/scripts/python/run-determination.py` |
| Exec Quant | `.specify/exec-quant/records/20261216T080831295410Z-e07dba02.json` | committed (new) | `.specify/scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261216T080831Z-speckit-requirements.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` |
| This receipt | `.specify/retention/closeout/20261216T080835Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-requirements.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. `create-new-requirements.sh` 未运行：本线分支 `128-requirements-sc-acceptance` 已由驱动预建，脚本按「spec 目录 ∪ 分支名」推导最高号 +1 会推出他号并 `git checkout -b` 切换分支——与固定身份冲突。按已记录意图就地纠正：手工建 spec 目录并从 `.specify/templates/requirements-template.md` 落 `requirements.md`（等价于脚本的模板拷贝步骤，仅跳过号推导与建分支）；已记入 feedback（与 123/124/125 线同类摩擦的再次观测）。
2. run-determination 未获得 session/token/elapsed 源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`（`token=not_evaluated` / `elapsed=not_evaluated` / `artifact_correctness=not_evaluated` / `satisfaction=not_evaluated`）；未虚构数值。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261216T080835Z-r20261216T075252Z-128a-128-requirements-sc-acceptance-requirements.md` |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `128-requirements-sc-acceptance` 的合并归驱动 U6；本阶段只推进 requirements |
| push targets | skipped — 派发指令：不 push |
| deviations | 见上节（两条，均具名） |
| failure | none |
