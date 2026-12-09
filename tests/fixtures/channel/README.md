# Channel fixtures（特性 122 · `tests/fixtures/channel/`）

本夹具树服务于 `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md`（C-021 / C-022 / C-024 / C-026 / C-027 / C-080）与 `contracts/channel-selection.contract.md`（C-037 / C-038）的计划测试。夹具是**只读消费的输入**：

- 探测脚本（`scripts/python/channel-probe.py`）**MUST 只对夹具做静态字节扫描**：MUST NOT 执行任何夹具、MUST NOT 启动其子命令、MUST NOT 与夹具建立会话。
- 夹具本身不含、也不得被解读为任何运行时机制（无服务、无监听、无协议端点）。
- 需要特定文件系统形态的分支（不可读 / 超时）由测试在**临时目录**制备（见下），提交形态保持普通文件，`git` 不承载 mode-000 与 FIFO。

## 阶梯分支 ↔ 夹具对照（C-024：四阶 ①…④，④ 含三个具名子分支）

| 阶梯分支 | 夹具（`executables/`） | 输入形态 | 期望读数（探测层，C-024） |
|----------|------------------------|----------|---------------------------|
| ① PATH 不可解析 | `channel-fixture-nonexistent`（**刻意不创建**：该名字在 PATH 上不得存在） | CLI 名不可解析 | `unsupported` / `cli-not-found` |
| ② 可执行文件读取失败 | `channel-fixture-unreadable` | 测试制备：`chmod 000` 后探测、`chmod 755` 复原 | `undetermined` / `surface-unreadable` |
| ③ 扫描超出时间上界 | `channel-fixture-timeout` | 测试制备：以本文件内容在临时目录 `mkfifo` 成同名 FIFO、**无写者**打开读取 | `undetermined` / `surface-timeout` |
| ④a 零个匹配 | `channel-fixture-no-markers` | 可读、无任何表一标记 | `unsupported` / `no-protocol-surface-declared` |
| ④a（C-026 逆样本） | `channel-fixture-single-marker` | 只含单条 `acp` 标记（`session/prompt`），合取不成立 | `unsupported` / `no-protocol-surface-declared`（**不是** `acp` 命中） |
| ④b 一个匹配（`acp`） | `channel-fixture-acp` | 四条 `acp` 合取标记全命中 → 表二 `stdio-protocol` | `unsupported` / `transport-conflicts-completion-path` |
| ④b 一个匹配（`a2a`） | `channel-fixture-a2a` | 三条 `a2a` 合取标记全命中 → 表二 `http-port-protocol` | `unsupported` / `envelope-requires-port` |
| ④c 匹配但形态表无行 | `channel-fixture-unmapped-shape` | 合取描述符（`x-fixture-unmapped-a` ∧ `x-fixture-unmapped-b` ∧ `x-fixture-unmapped-c`）——**该输入类在现行两张闭表下不可由表一协议产生**；夹具是该分支的具名输入类替身（一旦表一新增一个表二无行的协议即可直接复用） | `undetermined` / `envelope-unverifiable` |
| C-022 副作用逆样本 | `channel-fixture-misbehaving` | 若**被执行**会写盘并绑定端口；探测只许读字节，副作用计数必须为 0 | 静态扫描读数（含 acp 合取标记 → `unsupported` / `transport-conflicts-completion-path`），且文件/端口副作用均未发生 |
| C-080 不可采纳载体逆样本 | `channel-fixture-inadmissible-carrier` | 命中协议标记集（acp 合取），其载体形态 `stdio-protocol` 会移除/替换完成判定路径 | `unsupported` / `transport-conflicts-completion-path`（**MUST NOT** 为 `supported`；任何声明事实或自述不得把它提升为 `protocol`） |

注：`channel-fixture-acp` 与 `channel-fixture-inadmissible-carrier` 标记集相同、**故意分成两个名字**：前者服务阶梯 ④b 的一般分支，后者是 C-080 的具名逆样本（守卫义务要求该逆样本在红跑行与全绿行之前可得）。

## 选择规则层矩阵（`selection-matrix.json`，C-038 / SC-004）

八格 = 四个读数格 × 派发声明 `channel_preference` 两个封闭取值（`auto` / `stdio-only`）。逐格给出 `expected_channel` 与 `expected_channel_reason`；「支持但载体形态不可采纳」维的两格按 `requirements.md` SC-004 的逐格理由规则登记（`auto` 格 `capability_reason` 点名载体形态理由；`stdio-only` 格 `channel_reason = declared-stdio-only`，载体形态读数只进入能力读数指针）。该维的夹具输入即 `channel-fixture-inadmissible-carrier`。

## 守卫逆样本记录（`records/`）

| 记录 | 逆样本针对 | 期望守卫判定 |
|------|------------|--------------|
| `missing-channel-reason.json` | C-037：`channel = stdio` 且 `channel_reason` 缺失 | 检查必须判红（缺失理由记录计数 ≥ 1 → 红），证明检查不盲 |
| `out-of-matrix-stdio-supported.json` | C-006 守卫的矩阵外形态：`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only` | 检查必须判红（该形态计数必须为 0；夹具使其 ≥ 1 → 红） |

矩阵内合法的「`stdio` + `supported`」形态只有 stdio-only 压制格（`channel_reason = declared-stdio-only`）——它**不**被判为矩阵外形态（C-006 / C-080 / C-038 的同一判定）。

## 使用纪律

- 测试读取夹具后不得修改；不可读 / FIFO 制备只发生在 `tmp_path` 下或经 `chmod` 复原后校验。
- 夹具可执行位（`chmod 755`）只为让路径解析类测试可经 PATH 命中；**执行它们本身不是任何测试的行为**。