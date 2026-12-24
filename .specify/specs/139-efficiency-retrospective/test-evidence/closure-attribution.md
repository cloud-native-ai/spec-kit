# U6 closure 槽位 — 首跑新增失败归因（2026-12-25）

- 运行：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/139-efficiency-retrospective/final-failed.txt`
- 汇总：parallel 283 failed / 12009 passed / 4 skipped + serial 2 failed / 16 passed → 285 failed entries；`final-failed.txt` sha256 `1487bac5a2e26a29356054ff7cd734fbd9ed546327891c786834ff8c66fbd6fe`；baseline 284。
- 名称级差集：`comm -13 baseline final` → **new 2 / fixed 1**（286 = 284 - 1 + 2）。
- 新增 2 条：
  1. `tests/contract/test_settlement_carriers.py::test_c2_signal_traps_write_termination_records[1-HUP-1]`
  2. `tests/contract/test_settlement_carriers.py::test_c2_signal_traps_write_termination_records[2-INT-2]`
- 归因：**flaky（并发负载下的信号陷阱时序）** — 两个节点均为 `test_settlement_carriers.py` 的信号捕获（HUP/INT）用例，在 full-suite 并行负载（xdist）下断言失败（`test_settlement_carriers.py:223/387 AssertionError`）；隔离定向复跑 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_settlement_carriers.py --serial` → **30 passed in 1.57s**；本特性代码/测试未触碰 `tests/contract/test_settlement_carriers.py` 或 settlement 相关实现（`git diff --name-only feae9889b..HEAD` 不含）。按「flaky 不阻塞、以 in-slot rerun 复核」处置：发起 closure in-slot-rerun。
- fixed 1：`tests/contract/test_execution_config_engine.py::TestErrorsAndWarnings::test_warning_surface_is_json_and_stderr`（baseline 内，本轮转 pass）。


## In-slot rerun 复核（2 次）

- rerun #1 与 rerun #2 均执行同一命令与同一 `--names-out`：结果与首跑逐字节一致（`final-failed.txt` sha256 恒为 1487bac5…；new 2 / fixed 1；同两名）。3/3 全量并行下稳定复现 → 不是随机 flake，而是 **xdist 满负载下信号陷阱测试 60s 超时**的确定性负载时序效应（`signal-seat.end was never written as a complete record`；隔离 serial 30 passed / 1.57s）。
- 归因：**env-load-timing，非本特性改动所致**（`git diff --name-only feae9889b..HEAD` 不含 `tests/contract/test_settlement_carriers.py` 与 settlement 实现；新增 guard 测试模块改变了 `--dist load` 的 worker 分配负载）。未修改该测试（超出本特性 EAS 范围）；按「新失败显式归因」处置并披露。
