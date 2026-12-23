# Close-out Receipt — 127-deterministic-checklist-gate / requirements

- **Run**: `r20261216T075306Z-127a` · stage `requirements`（写面 = spec 制品 + 特性注册 + 阶段证据 + wrap-up 记账 + 本收据）
- **Unit**: `/speckit.requirements`（command；框架侧执行）· framework hat
- **Receipt written at**: `20261216T080828Z`（first and only write）
- **Artifacts produced**: `.specify/specs/127-deterministic-checklist-gate/requirements.md`（28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；Input 五段原文逐字）、`checklists/requirements.md`、阶段证据（`test-evidence/flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `measurements-2026-12-16.txt` / `verbatim-check.txt` / `requirements.jsonl`）、`.specify/features/127-deterministic-checklist-gate.md`、`.specify/features.md`（127 行，Total 120 → 121）— 已由 `4f3d4bfd0` 提交（artifact commit）。
- **Records commit**: 本提交（一次运行恰一个 records commit；下表每条记录同乘该提交）。

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261216T080812Z-run-determination-speckit-requirements-r20261216t075306z-127.md` | committed (new) | `.specify/scripts/python/run-determination.py` (`--action history`) — schema owner `.specify/shared/workflow/feedback-step.md` § Run Determination |
| Exec Quant | `.specify/exec-quant/records/20261216T080817130454Z-5e5f1faa.json` | committed (new) | `.specify/scripts/python/exec-quant.py` (`--action list-records` / `score`) |
| Feedback | `.specify/feedback/20261216T080817Z-speckit-requirements.md` | committed (new) | `.specify/scripts/python/feedback-utils.py` (`--action status` / `list` / `dispose`) — store rules owner `.specify/shared/workflow/feedback-step.md` |
| This receipt | `.specify/retention/closeout/20261216T080828Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-requirements.md` | committed | `.specify/scripts/python/record-retention.py` |

## Deviations

1. `create-new-requirements.sh` 未运行：本线分支 `127-deterministic-checklist-gate` 与 spec 目录由驱动预建/预 scaffold（固定身份纪律），脚本按「spec 目录 ∪ 分支名」推导最高号 +1 会另推编号并切分支——按已记录意图就地填写模板 scaffold 的 `requirements.md`；已记入 feedback（与 123/124/125 同类摩擦的再次观测）。
2. run-determination 未获得 session-file/token/elapsed/names 等源参数（驱动派发载荷未携带），四量按引擎读数记 `not_evaluated`（`trigger_feedback: false`），未虚构数值。
3. `exec-quant.py --action collect` 第一次误用 `--json`（该引擎只接受 `--format json`，未知选项以 rc 2 拒绝）；随即以 `--format json` 正确重跑并产出记录——无副作用，仅一次无效调用。
4. 文档型阶段（`not-run-docs-only`）：本阶段只改 spec/registry/feature-detail/证据文档，未触碰可执行或测试路径，未运行测试套件。

## Report

| Field | Content |
|-------|---------|
| receipt | `.specify/retention/closeout/20261216T080828Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-requirements.md`（本文件） |
| records commit | 本提交 |
| merge | `not-run` — 线分支 `127-deterministic-checklist-gate` 的合并归驱动 U6；本阶段只推进 requirements |
| push targets | skipped — 派发指令：不授权 push |
| deviations | 见上节（四条，均具名） |
| failure | none — 引擎调用全部按预期收束（validate-requirements rc 0；flow-class lookup rc 0；pre-analyze rc 0；run-determination rc 0；exec-quant rc 0（重跑）；feedback-utils rc 0） |

## Wrap-up evaluations

- **Run Determination**: `complexity: complex`、`qualification: qualified`；四轴 `token_consumption / elapsed / artifact_correctness / satisfaction = not_evaluated`（源不可用 / 无声明检查 / 待下一回合），未虚构；`trigger_feedback: false`；记录 id `20261216T080812Z-run-determination-speckit-requirements-r20261216t075306z-127`。
- **Exec Quant**: `recorded /speckit.requirements run=r20261216T075306Z-127a resolution=explicit` → `.specify/exec-quant/records/20261216T080817130454Z-5e5f1faa.json`。
- **Feedback Record**: id `20261216T080817Z-speckit-requirements`（feature `127-deterministic-checklist-gate` / feature_id `127`）；`count_since_submission: 862`、`threshold: 10`、`should_prompt: true` — 阈值提示待主代理/用户侧处置，不自动外传。
- **Token Reflection**: 无可信 token 计数（not_evaluated）；可避免开销观察：一次 `exec-quant --json` 误用导致 rc 2 重跑（已于 deviations 第 3 条披露）。
