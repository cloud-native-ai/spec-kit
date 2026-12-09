# Data Model — 122-super-sub-channel

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Date**: 2026-12-09
**Input**: `.specify/specs/122-super-sub-channel/requirements.md`（35 FR / 13 SC）

本文件定义本特性引入的**记录形态**。它不重定义任何既有 owner 的语义：下行角色字段块、上行回传要素、消息类封闭集、结算值域与载体证据封闭表仍归 `shared/definitions/superagent-definitions.md`，本文件按路径引用它们，**既不复制其行集，也不复述其成员名或成员计数**（FR-006）。

**唯一 owner 声明**：通道概念、封闭通道分类、通道选择规则、能力读数与失败读法、载体形态描述符集的**语义 owner** 是 `shared/definitions/superagent-definitions.md` 的 `## Communication Channel (通信通道)` 一节。本文件只给记录形态与字段，不复述语义判据；两者不一致时以 owner 页为准。

---

## E-1 — Channel（通信通道 / Communication Channel）

super↔sub 之间承载下行载荷与上行回传的通道形态。**本实体是分类成员，不是新存储**。

| 字段 | 类型 | 封闭域 | 说明 |
|------|------|--------|------|
| `channel` | string | `protocol` / `stdio` | 通道身份；封闭二值，新增成员 MUST 走 owner 页修订（FR-001、FR-002） |

- 分类成员集、成员语义与新增成员的修订义务归 owner 页；本文件不枚举第二份。
- 术语规范形为「通信通道（Communication Channel）」，MUST NOT 与词汇表既有词「反馈通道（Feedback Channel）」（特性 068）混同（FR-025；`.specify/glossary.md` 在本线只读，登记为待办）。
- **管辖范围**：通道只管辖**结构化回传与消息分类的载体**。完成判定路径（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）与通道无关，在两条通道下 MUST 同样在场且零改动；会移除或替换该路径的协议形态 MUST NOT 被采用（FR-015）。

## E-2 — CapabilityReading（能力读数）

派发**之前**对子代理是否支持协议通道的确定性判定结果。

| 字段 | 类型 | 封闭域 | 说明 |
|------|------|--------|------|
| `capability_reading` | string | `supported` / `unsupported` / `undetermined` | 读数；封闭三值（FR-009） |
| `capability_reason` | string | 见下表 `reason` 列 | 具名失败/成功读法；封闭**八**值（FR-009；取值域 owner 为 owner 页通道节，本文件只投影） |
| `capability_probe_ref` | path | — | 指向该次探测记录（E-4）的仓库相对路径；非空且必须可解析（FR-014、SC-002） |

**读数与理由的封闭对应**（判据 owner 为 owner 页；本表是记录形态的取值域投影）：

| `capability_reason` | `capability_reading` | 触发条件 |
|---------------------|---------------------|----------|
| `cli-not-found` | `unsupported` | 目标 CLI 名在 PATH 上不可解析 |
| `no-protocol-surface-declared` | `unsupported` | 目标可执行文件中没有任何协议面描述符的合取标记集命中 |
| `transport-conflicts-completion-path` | `unsupported` | 命中的协议面以子进程标准流为载体（会移除或替换完成判定路径） |
| `envelope-requires-port` | `unsupported` | 命中的协议面需要绑定端口 |
| `admissible-carrier-declared` | `supported` | 命中的协议面以随派发起止的本地套接字 / fd 对为载体 |
| `envelope-unverifiable` | `undetermined` | 命中的协议面在载体形态判定表中无行，包络无法判定 |
| `surface-unreadable` / `surface-timeout` | `undetermined` | 可执行文件读取失败 / 扫描超出声明的时间上界 |

- 「不支持」与「无法判定」是**两种具名读法**，MUST NOT 以静默默认值代替（FR-009）。
- `undetermined` MUST 按**保守回退**处理：回退到 `stdio` 通道并记录理由，MUST NOT 阻塞派发，MUST NOT 猜测为 `supported`（FR-010）。
- **`supported` 读数的可采纳性前提**（FR-032）：`supported` 只在命中的协议面**不移除、不替换完成判定路径**、且其载体形态不落入 `requirements.md` FR-021 的「零新增机制」封闭成员集时才成立；表二的 `supported` 行因此只对应可采纳载体形态。任何不满足该前提的「支持」来源（既有 owner 声明的能力事实、子代理自述、CLI 名称、提示词措辞）MUST NOT 构成协议优先的前提——它不进入 E-3 的选择规则，通道落 `stdio` 并按 FR-014 留下具名理由与能力读数指针（`contracts/channel-owner.contract.md` C-080）。
- 读数 MUST 只来自确定性探测。既有 owner 声明的能力事实（如 `scripts/python/execution-config.py` 的 `CAPABILITY_MATRIX`）只能作为探测输入或候选面，MUST NOT 单独构成 `supported` 读数；与之不一致时以探测读数为准并具名记录（FR-011、A-03）。
- 子代理自述、CLI 名称、执行体类型、模型、工具清单与提示词措辞都不构成依据（FR-003）。

## E-3 — ChannelSelection（通道选择记录）

一次派发的通道身份与选择理由。**作为附加字段落在既有载体记录中**；MUST NOT 新建第二状态面、第二 registry 或第二存储根，既有记录格式零改动且仍可读（FR-004、FR-022）。

| 字段 | 类型 | 封闭域 | 说明 |
|------|------|--------|------|
| `channel` | string | `protocol` / `stdio` | 选中的通道身份（E-1） |
| `channel_reason` | string | `declared-stdio-only` / `capability-supported` / `capability-unsupported` / `capability-undetermined-conservative` | 选择理由；封闭四值（FR-003、FR-014） |
| `channel_preference` | string | `auto` / `stdio-only` | 派发声明侧的输入；缺省 `auto` |
| `capability_reading` | string | 同 E-2 | 本次选择所依据的读数 |
| `capability_reason` | string | 同 E-2 | 本次选择所依据的具名读法 |
| `capability_probe_ref` | path | — | 指向 E-4 的指针 |

**落点（既有载体，零新增存储根）**：通道附加字段就地追加在该载体**已有的** attempt / sidecar 记录上。**载体 ID、其证据形态与形态 owner 的封闭表归 `shared/definitions/superagent-definitions.md` § Carrier Evidence，本文件按路径引用，不复制该表的行集**（FR-006、FR-020）；实现侧按该表的载体 ID 就地追加字段，不新建任何记录种类。

- 落点清单（按 owner 页 § Carrier Evidence 的载体 ID 逐个对应）：驱动阶段派发（fork）、外部 CLI 子进程、团队座位、原生宿主子代理四类载体的既有记录各自就地追加。本变更集的写入方恰为三处——`skills/external/sdd-loop-driver/scripts/stage-runner.sh`（C1 的 sidecar / attempt）、`skills/internal/create-team/scripts/dispatch.sh`（C2 的 `<label>.attempt`）与 `skills/internal/run-agent/SKILL.md`（C4 原生 attempt 的写入指令）；团队座位（C3）按 owner 页 C3 行与 `create-team/SKILL.md` § Report 的既有规则，经 C1/C2 派发时复用同 label 的既有起点证据（不重复写入）——通道字段由 C1/C2 的写入方落在该同 label 记录上。独立 `c3-team-seat` 起点记录形态归 `create-team/SKILL.md` § Report，该文件不在本变更集的交付面内（`plan.md` § Expected Artifact Set 与 `feature-ref.md` 的九项交付根），本变更集不为该形态声明第四写入方。
- **判定引擎零改动**：`scripts/python/role-edge-check.py` 读取 attempt 载荷时只要求 `attempt_id` / `parent_identity` / `started_at`，其余字段按 `payload.get(...)` 取用；新增附加字段被引擎忽略，因此不触发引擎改动，也不触发其契约测试改动。本特性**不引入新的回传载体**，故 FR-005 的 owner 页修订条件不成立（见 `plan.md` § Decision Tensions）。
- **通道字段 MUST NOT 进入派发载荷的下行角色字段块**：该块的字段集与顺序归 owner 页 § The super↔sub Protocol；通道字段落在记录面，因此不构成该节禁止的「第八个角色字段」，也 MUST NOT 改名或覆盖该块已有的 `return_channel`（`research.md` § Q3.d 第 1 组）。
- **legacy 记录**：没有通道字段的既有记录仍可读，按既有 legacy 规则处理，MUST NOT 改写，也 MUST NOT 据此推断通道（FR-027、Edge Cases）。
- **重试**（FR-035、`contracts/channel-selection.contract.md` C-082）：一次重试是新 label 即新尝试；旧尝试的 attempt 记录与探测记录 MUST 保留，旧尝试的通道读数 MUST NOT 被当作当前结果。
- **记录冲突**（FR-034、`contracts/channel-selection.contract.md` C-081）：父方与子方对通道身份的记录不一致时，MUST 按既有冲突处理产出具名冲突行（点名冲突字段与两侧路径），MUST NOT 静默择一。
- **并发写者**：两个并发写者各自产生的通道记录落在不同 label 的不同路径；派生索引即读即建（FR-022）。

## E-4 — ProbeRecord（探测记录）

一次探测的完整可复算记录。**一文一件**：每次探测一个文件，落在既有派发日志目录（判定引擎的 `--logs-dir` 根）下，文件名 `<label>.channel-probe.json`；MUST NOT 引入共享可变聚合流（FR-022、FR-024）。

| 字段 | 类型 | 说明 |
|------|------|------|
| `probe_record_version` | int | 探测记录形态版本；本版为 `1`。**命名依据**：既有 `scripts/python/exec-quant.py` 已有同名函数 `probe_version()`（`tests/contract/test_exec_quant_channel_boundary.py` 钉住其语义），本字段是**记录字段**而非该函数，故取不冲突的名字 |
| `label` | string | 该次派发的 label（与 attempt 记录同名） |
| `cli` | string | 被探测的目标 CLI 名（拓扑声明解析后的值） |
| `cli_resolved_path` | string 或 null | 解析到的可执行路径；不可解析时为 `null` |
| `scan_mode` | string | 固定为 `static-marker-scan`（本版唯一扫描形态） |
| `target_sha256` | string 或 null | 被扫描可执行文件的 SHA-256；读取失败时为 `null` |
| `matched_protocol` | string 或 null | 命中的协议标识；无命中时为 `null`。**投影声明**：取值域是 owner 页通道节 C-009 表一的**协议标识键集**，本文件只投影该键集，不拥有它 |
| `marker_hits` | array | 命中的标记逐条列出（使读数可复算） |
| `carrier_shape` | string 或 null | 匹配到的载体形态描述符；无匹配时为 `null`。**投影声明**：取值域是 owner 页通道节 C-009 表二的**载体形态键集**，本文件只投影该键集，不拥有它；它与既有 attempt 记录的 `carrier` 字段（owner 页 § Carrier Evidence 的 C1–C6 派生词表）**正交**，两值域不交，同一条记录上可并存，MUST NOT 互相覆盖 |
| `capability_reading` | string | 同 E-2 |
| `capability_reason` | string | 同 E-2 |
| `probed_at` | string | UTC 时间戳。**产出方 = 调用方**（与整条记录同由调用方写入）；它**不在探测脚本的输出内**，因此不参与 SC-003 的「探测输出与退出码逐字节相同」判据 |

- **SC-003 的比较对象**（消除「输出」未指名）：判据比较的是**探测脚本的 stdout 输出与退出码**（三次逐字节相同），不是本记录文件——本记录由调用方写入且含 `probed_at`，按构造不可逐字节相同。
- **`surface-timeout` 分支与 SC-003 的关系**：扫描时间上界是探测脚本的声明常量，属**资源保护**而非判定输入；SC-003 的证据 MUST 记录三次运行均未触发该分支。若某次运行触发 `surface-timeout`，该次采集按 fast-fail 纪律具名上报为环境异常，MUST NOT 重跑至绿（`shared/guidelines/test-execution-efficiency.md`）。
- 探测本身 **MUST 零副作用**：不写工作树、不启动任何进程（常驻或一次性）、不绑定端口、不打开监听套接字、不作为服务端接受连接、不启动任何协议端点进程、不与目标 CLI 建立任何会话、不改变子代理或宿主状态（FR-008、FR-011）。上述禁令是 `requirements.md` FR-008「探测零副作用」封闭成员集（5 项）在探测动作上的义务展开，按指针引用、MUST NOT 读作第二份成员集；逐成员判据归 `requirements.md` SC-003。探测记录由**调用方**在派发前写入既有派发日志目录；探测动作本身不写盘。
- 探测 MUST NOT 引入跨运行的能力缓存、能力 registry、守护进程或端口占用（FR-011）。
- 探测的输入、判定与失败读法的 owner 是 owner 页的通道节（`contracts/channel-owner.contract.md` C-009 的两张封闭表）；其**可执行形态**是 `scripts/python/channel-probe.py`（只读；满足脚本接口契约，FR-023）。
- **同名消歧**：`channel`（本线记录字段，值域 `protocol` / `stdio`）与 `scripts/python/validate-decision-tensions.py` JSON 报告的 `channel` 键（值域 `{"value_domain": …, "high": …}`）artifact 不同、值域不同，MUST NOT 混同（`research.md` § Q3.d 第 3 组）。

---

## 关系与不变量

1. 一次派发 → 一条 `ChannelSelection`（E-3）→ 引用一条 `ProbeRecord`（E-4）→ 取值域受 E-1 / E-2 约束。
2. `channel = protocol` **当且仅当** `channel_preference = auto`、`capability_reading = supported` 且载体形态可采纳（FR-032 / `contracts/channel-owner.contract.md` C-080）；其余每一格（`stdio-only` 的四格，以及 `auto` 下「支持但载体形态不可采纳」「不支持」「无法判定」三格）都落到 `stdio` 并带非空 `channel_reason`（零静默回退，FR-014、SC-004）。「支持但载体形态不可采纳」格以选择规则层的夹具输入承载——探测层按 C-080 已把该情形降级为 `unsupported` / `undetermined`，因此真实记录不出现「读数 `supported` 而通道 `stdio`」；该格的期望通道为 `stdio` 且 `capability_reason` 点名载体形态理由。
3. `capability_reading = undetermined` 永远不产生 `protocol`，且不阻塞派发（FR-010）。
4. 通道身份 MUST NOT 影响完成判定路径、结算值域、每值正证据、反应与违例种类（FR-015、FR-016、FR-017）；协议通道中途失效 MUST NOT 被推断为取消，判定仍按既有结算契约从既有证据推导（FR-033）。
5. 父方与子方对通道身份的记录不一致 MUST 产出具名冲突行（FR-034）；重试以新 label 为新尝试，旧尝试读数 MUST NOT 当作当前结果（FR-035）。
6. 本模型**不新增**任何 `shared/definitions/superagent-definitions.md` § Zero Second Mechanism 所禁止的成员（该节的成员名与边界按路径引用，本文件不复述）；E-3 与 E-4 都是既有载体记录上的附加字段 / 既有日志目录下的逐件文件（FR-021）。
