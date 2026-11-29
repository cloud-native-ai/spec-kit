# Contract: attribution-envelope（归属信封）

**Feature**: 114 | **Spec**: `../requirements.md`
**性质**: 结构契约。`stage-runner.sh` 的 pid/status/heartbeat 行与 watcher 归属判定的兼容性。

- **AE-01**: 当调用方提供 run id（显式 `--run-id` 或环境变量）时，`stage-runner.sh` MUST 在 pid、status、heartbeat 三类行的行尾写入 `run=<id>`（与既有 `line=/stage=/event=` 并列）。
- **AE-02**: run id 未提供时 MUST 保持旧格式（无 `run=`），MUST NOT 写空值字段。
- **AE-03**: watcher 的归属判定与终止状态机 MUST 不变；`line+run` 齐备时判 `own`，缺 `run=` 时按既有 `unattributed/legacy` 路径处理。
- **AE-04**: 契约测试 MUST 覆盖两种形态：带 `run=` → watcher `attribution=own`；旧格式 → 既有判定不变（红绿可复现）。
- **AE-05**: 信封 MUST NOT 新增第四类字段；仍为 `line/run/stage/event` 四键（run 可缺省）。
- **AE-06**: 宿主窗口兜底（DP-12）是读数与监听形态，MUST NOT 进入信封。

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| AE-01/AE-02/AE-04 | FR-009 | `test_attribution_envelope_run_field` |
| AE-03/AE-05/AE-06 | FR-009, FR-010, FR-011 | `test_envelope_backward_compat_no_verdict_change` |
