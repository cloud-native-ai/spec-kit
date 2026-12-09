# Contract: 派发前能力探测（capability-probe）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-008, FR-009, FR-010, FR-011, FR-012, FR-021, FR-023, FR-027
**载体**: `scripts/python/channel-probe.py`（新增只读功能性脚本）；`skills/internal/run-agent/references/dispatch-preflight.md`（派发前宿主面，附加段）

本契约规定派发前能力探测的确定性、零副作用、具名失败读法与其宿主面。它不规定通道选择的判定规则（归 `channel-owner.contract.md` C-005 / C-006），也不拥有协议标记集与载体形态表（归 `channel-owner.contract.md` C-009 的两张表）。

## 条款

- **C-020** (派发前): 父方 MUST 在**派发之前**确定子代理是否支持协议通道；探测 MUST NOT 发生在派发之后，也 MUST NOT 以「先失败再回退」替代。 (FR-008)

- **C-021** (确定性): 对同一子代理 CLI 与同一探测输入重复探测，MUST 每次**探测脚本的 stdout 输出与退出码**逐字节相同（比较对象是探测输出，不是调用方写入的探测记录——后者含 `probed_at`，按构造不可逐字节相同）。探测 MUST NOT 依赖时间、随机数、环境变量抖动、网络或任何跨运行状态。**时间上界不是判定输入**：C-027 的时间上界是资源保护常量，SC-003 的证据 MUST 记录三次运行均未触发该分支；触发 `surface-timeout` 的运行 MUST 按 fast-fail 纪律具名上报为环境异常，MUST NOT 重跑至绿。 (FR-008)

- **C-022** (零副作用): 探测 MUST 零副作用——MUST NOT 写工作树、MUST NOT 启动**任何**进程（常驻或一次性）、MUST NOT 绑定或占用端口、MUST NOT 打开任何监听套接字、MUST NOT 作为服务端接受连接、MUST NOT 启动任何协议端点进程、MUST NOT 与目标 CLI 建立任何会话、MUST NOT 改变子代理或宿主状态。上述禁令是 `requirements.md` FR-008「探测零副作用」封闭成员集在探测动作上的义务展开，按指针引用、MUST NOT 读作第二份成员集，也 MUST NOT 内联其成员计数；逐成员判据归 `requirements.md` SC-003。探测动作本身 MUST NOT 写盘；探测记录（`data-model.md` E-4）由调用方在派发前写入既有派发日志目录。 (FR-008, FR-011, FR-021)

- **C-023** (无缓存无 registry): 探测 MUST NOT 引入跨运行的能力缓存、能力 registry、守护进程或端口占用；每次派发前的读数 MUST 来自当次探测。 (FR-011)

- **C-024** (探测阶梯封闭): 探测 MUST 按固定顺序走封闭阶梯。**阶梯为四阶（①…④），其中第 ④ 阶内含三个具名子分支，合计六个具名结果**——本条是该计数的唯一 owner，其它制品 MUST 按「四阶 + ④ 的三个子分支」引用，MUST NOT 改写为其它阶数。① 目标 CLI 名在 PATH 不可解析 → `unsupported` / `cli-not-found`；② 可执行文件读取失败 → `undetermined` / `surface-unreadable`；③ 扫描超出声明的时间上界 → `undetermined` / `surface-timeout`；④ 协议标记集匹配（`channel-owner.contract.md` C-009 表一）——④a 零个匹配 → `unsupported` / `no-protocol-surface-declared`；④b 一个匹配 → 按 C-009 **表二**（载体形态判定表）取读数与理由；④c 一个匹配但该协议在表二中无行 → `undetermined` / `envelope-unverifiable`。阶梯 MUST NOT 有未命名分支。 (FR-009)

- **C-025** (扫描形态): 探测 MUST 对**解析到的可执行文件**做一次确定性静态标记扫描：按 C-009 的合取标记集逐条匹配文件字节。扫描 MUST NOT 执行目标 CLI、MUST NOT 启动其任何子命令、MUST NOT 触发模型轮次或工具调用、MUST NOT 写入目标项目。 (FR-008, FR-011)

- **C-026** (标记集合取): 每个协议标记集 MUST 是**合取**的——集内每一条标记都命中才算该协议面存在。单条标记命中 MUST NOT 单独构成协议面读数（合取是为压低假阳性；本机实测显示通用枚举名会在无关二进制中命中）。 (FR-009, FR-011)

- **C-027** (超时与失败具名): 扫描 MUST 有界（时间上界为探测脚本的一个声明常量，属资源保护而非判定输入），超时与读取失败 MUST 产生两种不同的具名理由（`surface-timeout` / `surface-unreadable`），两者读数均为 `undetermined`。 (FR-009, FR-010)

- **C-028** (保守回退): 读数 `undetermined` MUST 按保守回退处理：选中 `stdio` 通道并记录理由；MUST NOT 阻塞派发，MUST NOT 猜测为 `supported`。 (FR-010)

- **C-029** (声明事实不是读数): 既有 owner 声明的能力事实（`scripts/python/execution-config.py` 的 `CAPABILITY_MATRIX` 等）MUST NOT 被探测脚本当作读数来源；`CAPABILITY_MATRIX` 在本特性中 **MUST NOT 被修改**（其字段集、schema、解析规则与量化记录归特性 061）。 (FR-011)

- **C-030** (不一致具名记录): 当探测读数与既有 owner 声明的能力事实不一致时，MUST 以探测读数为准，并在探测记录中具名记录该不一致（点名声明事实的路径与两侧读数）。MUST NOT 静默择一。 (FR-011)

- **C-031** (宿主面附加段): 探测 MUST 落在 `skills/internal/run-agent/references/dispatch-preflight.md` 的一个**独立附加段**（该文件自述是 preflight 的唯一权威落点），作为**派发前置检查之外的独立判定**——探测不是五族前置检查表的第五族或表内成员项。该文件「检查先于派发：任一项不通过，MUST NOT 进入派发」的通则以五族表项为范围、本特性零改动它；探测的 `unsupported` / `undetermined` 读数是**通道选择的输入**——按 `channel-owner.contract.md` C-006 / C-028 落 `stdio` 通道并具名回退，不停线派发，也不改变任一族的既有失败处置；探测入口不可用按 FR-009 记「无法判定」并同样保守回退。既有五族前置检查表 MUST 零改动——**本条是该「零改动」成员集的唯一 owner**：{行集、族编号、族名、判定、失败处置链}；既有派发前自检的判定 MUST 零改动。**记录面**：该文件规定检查结论以「每项 ≤3 行摘要」写入调用方的状态脊 / 派发凭证的前置检查段，探测段 MUST 遵守同一记录面；完整探测记录另落既有派发日志目录的逐件文件（`data-model.md` E-4）——两者是同一读数的两种粒度，MUST NOT 被读作两个记录面。 (FR-012)

- **C-032** (探测段不重编号): 探测段 MUST NOT 改变 C-031 声明的既有五族表「零改动」成员集中的任一项；既有契约测试对该表的逐族字面量断言 MUST 继续通过。 (FR-012, FR-027)

- **C-033** (脚本接口契约): `scripts/python/channel-probe.py` MUST 满足脚本接口契约——`-h` / `--help` / `--version` 零副作用应答（退出码 0 且无写入），未声明选项以非零退出被拒。规则归 `shared/definitions/script-interface-definitions.md`，本契约不复述其标签集。 (FR-023)

- **C-034** (读数输出形态): 探测脚本 MUST 以机器可解析形态输出读数、理由与命中的协议标识（封闭域取值），并 MUST 以退出码区分「探测完成」与「参数/环境错误」；MUST NOT 用退出码承载读数本身。 (FR-009, FR-023)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-020 | FR-008 | `test_channel_probe.py::test_probe_runs_before_dispatch` |
| C-021 | FR-008 | `::test_three_runs_byte_identical` |
| C-022 | FR-008, FR-011 | `::test_zero_side_effect_and_no_process` |
| C-023 | FR-011 | `::test_no_cache_no_registry` |
| C-024 | FR-009 | `::test_ladder_closed_and_named` |
| C-025 | FR-008, FR-011 | `::test_scan_is_static_read_only` |
| C-026 | FR-009, FR-011 | `::test_marker_sets_are_conjunctive` |
| C-027 | FR-009, FR-010 | `::test_timeout_and_unreadable_are_distinct` |
| C-028 | FR-010 | `test_channel_selection.py::test_undetermined_is_conservative_fallback` |
| C-029 | FR-011 | `test_channel_probe.py::test_capability_matrix_untouched` |
| C-030 | FR-011 | `::test_declared_fact_mismatch_is_named` |
| C-031 | FR-012 | `::test_probe_host_surface` |
| C-032 | FR-012, FR-027 | `::test_five_family_table_unchanged` |
| C-033 | FR-023 | `::test_script_interface_contract` |
| C-034 | FR-009, FR-023 | `::test_output_shape_and_exit_codes` |

## 守卫义务

- C-021 / C-022 的判据是**实测**：同一 CLI 连续三次探测的输出与退出码逐字节相同，且探测前后工作树读数不变。计划阶段已对本机 `qodercli` 1.1.108 实测该性质（读数见 `research.md` § 本机实测）；实现阶段 MUST 对夹具与真实 CLI 各复算一次。
- C-022 的逆样本：夹具可执行文件在被扫描时若写出文件或绑定端口，探测必须以 `undetermined` / `surface-unreadable` 收场而不是把副作用吞掉——探测脚本 MUST NOT 提供任何「忽略副作用」的开关。
- C-026 的逆样本：造一个只含单条标记的夹具可执行文件，断言探测读数为 `no-protocol-surface-declared` 而不是 `acp` 命中。
- C-029 的零改动以 `scripts/python/execution-config.py` 的字节 diff 为空为判据。
- C-031 / C-032 的零改动以 `skills/internal/run-agent/references/dispatch-preflight.md` 既有五族表段落与 `tests/contract/test_agent_dispatch_mechanism.py::test_c17_dispatch_preflight_reference_file` 的字节 diff / 断言通过为判据。
