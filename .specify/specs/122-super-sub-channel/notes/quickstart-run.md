# T050 — quickstart 四个场景的真实运行记录

**Date (UTC)**: 2026-12-09
**Task**: T050（Polish；DoD-7 的 quickstart 运行记录；`quickstart.md` 为只读消费面）
**读数形态**: 只记录**实际执行过的命令与真实输出**；未具备执行形态或本线按设计不执行的条目如实记录为「未执行」并给出原因（不伪造读数）。原始捕获全部在 `test-evidence/`。

## 场景 1 — 一次派发走的是哪条通道、为什么

**可执行部分（真实执行）**：

```
$ command -v qodercli
/home/agent/.local/bin/qodercli

$ qodercli --version
1.1.108
```

- 完整捕获：`test-evidence/t050-quickstart-cli-readings.txt`。
- 通道维度的真实读数由场景 2 的探测记录承载（`test-evidence/qs-probe-qodercli-1.json`）：该记录给出 `matched_protocol=acp`、`carrier_shape=stdio-protocol`、`capability_reading=unsupported`、`capability_reason=transport-conflicts-completion-path`；按 owner 页通道节的选择规则（`auto` + `unsupported`）派生 `channel=stdio`、`channel_reason=capability-unsupported`——这正是 quickstart 场景 1 预测表的回填值，**实测与预测一致**。
- **未执行条目与原因**：本特性线（122）没有产生过一条真实派发记录——本线是框架特性线，协议通道按 plan 裁决不实现，真实派发面只在宿主运行其它线时产生。五字段派发记录形态的落位由契约测试的夹具记录承载：`tests/contract/test_channel_selection.py::test_channel_fields_land_on_existing_records` 与八格矩阵逐格记录（场景 3 的真实运行），MUST NOT 伪造一条真实派发记录。

## 场景 2 — 派发前的能力探测：确定性、零副作用

**真实执行**（同一 CLI 连续探测 3 次）：

```
$ git status --porcelain > before.txt
$ for i in 1 2 3; do python3 scripts/python/channel-probe.py --cli qodercli > qs-probe-$i.json; echo "probe$i rc=$?"; done
probe1 rc=0
probe2 rc=0
probe3 rc=0
$ sha256sum qs-probe-*.json
23574a85290aa71acaf8a1f3371943082828575c7aeb2d99b6c4a986002d2766  qs-probe-1.json
23574a85290aa71acaf8a1f3371943082828575c7aeb2d99b6c4a986002d2766  qs-probe-2.json
23574a85290aa71acaf8a1f3371943082828575c7aeb2d99b6c4a986002d2766  qs-probe-3.json
$ git status --porcelain > after.txt
$ diff before.txt after.txt && echo TREE_DELTA=empty
TREE_DELTA=empty
```

- 三次 stdout 逐字节相同（同一 sha256）、退出码均为 0；探测前后工作树读数逐行相同（delta 为空）。
- 探测不启动任何进程、不绑定端口（契约复证：`tests/contract/test_channel_probe.py::test_zero_side_effect_and_no_process` / `::test_no_cache_no_registry`，见场景 2 的目标测试全绿读数 `test-evidence/t054-capability-probe-green.txt`）。
- 证据：`test-evidence/qs-probe-qodercli-{1,2,3}.json`、`test-evidence/t050-quickstart-git-{before,after}.txt`。

## 场景 3 — 协议优先，回退是可判定的降级（八格矩阵）

**真实执行**（矩阵的契约实现经唯一入口运行）：

```
$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_selection.py tests/contract/test_carrier_and_settlement.py --names-out …/t050-quickstart-matrix-settle.names.txt
27 passed in 6.88s   （rc=0；failed-name 列表 0 entries）
```

- 其中 `tests/contract/test_channel_selection.py` 的 13 个测试函数包含 C-038 的八格矩阵逐格断言（`test_selection_matrix_exhaustive`）、零静默回退（`test_no_silent_fallback`）、逆样本转红（测试内种子）与「支持但载体形态不可采纳」维两格的理由规则。
- 完整捕获：`test-evidence/t050-quickstart-matrix-settle.txt` + `.names.txt`。
- **未执行条目**：真实 `protocol` 通道的派发（本线按 plan 裁决不实现协议通道；矩阵中的 `protocol` 格是选择规则层的夹具输入，不是真实协议派发）。

## 场景 4 — 两条通道下同一套判定与结算

**真实执行**：

```
$ python3 .specify/scripts/python/role-edge-check.py --help
usage: role-edge-check.py [-h] [--version] [--action {report,query,settle}] …
动作集 = {report, query, settle}；help_rc=0
```

- 完整捕获：`test-evidence/t050-quickstart-cli-readings.txt`。
- 同一夹具在 **stdio 通道**执行结算的读数与所需正证据类型逐值一致、引擎动作集 / 退出码 / 违例种类零新增：由 `tests/contract/test_carrier_and_settlement.py` 的 14 个测试函数承载（上面 27 passed 读数含该模块），且 pkg4 的结算读数与零改动基线见 `notes/two-channel-settlement.md`、`notes/zero-change-diff.md`；FR-015 七成员读数见 `notes/judgement-discipline-diff.md`。
- **未执行条目**：跨通道逐值比对（协议通道在本线不实现；按 SC-005 的明文，MUST NOT 以夹具替身冒充真实协议通道）。

## 消费行

- **DoD-7** 的 quickstart 运行记录 = 本文件；四个场景的可执行部分全部真实执行，未执行部分逐条给出原因。
- SC-002 / SC-003 / SC-004 / SC-005 / SC-012 的读数与证据指针由 T052 的 SC 矩阵认领；本文件不重复声明。
