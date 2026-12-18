# Contract: 两类新中断形态、动作阶梯插入与驱动者生命周期（C-49…C-57）

**Scope**: Feature 065 剩余切片 065b 的快照侧增量：`heartbeat-stalled` 与 `lifecycle-spine-violation` 的确定性检测、I1–I8 固定序、动作阶梯插入、驱动者生命周期与 watchbeat 写入义务、OSOT 归属。
**Owner note**: 八类词表、形态判据（SN-28…SN-35）与生命周期规则（SP-29…SP-31）的语义来源为 `.specify/specs/065-loop-interruption-recovery/contracts/snapshot-and-interruptions.md` 与 `spine-and-watchbeat.md`；watcher 判定/阈值 owner 仍是 `references/watch-model.md` 与 `scripts/watch-target.sh`。本契约把 133 requirements FR-004/FR-005/FR-006/FR-019 与 clarify Q-03 的裁决落成可判定条款。

## 1. 词表、顺序与两类检测

- **C-49**: 中断形态封闭词表保持八类：`unwatched`、`dead-no-exit-record`、`deadline-overrun-live`、`heartbeat-stalled`、`artifacts-without-completion`、`stale-signal`、`lifecycle-spine-violation`、`remote-unreachable`。`FORMS_065A` 六类词表保留；新增 `FORMS_065B = ["heartbeat-stalled", "lifecycle-spine-violation"]`，两类形态由本特性检测并产出（`detector="065b"`）。`interruptions[]` 按 I1–I8 固定序全部列出（同源形态合并为一条并列出全部证据指针）：`unwatched` → `dead-no-exit-record` → `deadline-overrun-live` → `heartbeat-stalled` → `artifacts-without-completion` → `stale-signal` → `lifecycle-spine-violation` → `remote-unreachable`；不以一条形态掩盖另一条。(FR-004, FR-005, SC-002)
- **C-50**: `heartbeat-stalled`（I4，警告型）：非 stale 的 `pid` 信号存在 且 非 stale 的 heartbeat `fresh is False`（即阈值已知且心跳年龄超过解析后的 `heartbeat_max_age`）且无退出记录（无 `status` 退出码）时产出该形态；证据指针含 `pid` 与 `heartbeat`、detail 为一句事实描述（心脏停跳且阶段仍按原判定保持）。阈值解析沿用快照阈值链（显式 `--heartbeat-max-age` → `watch-target.sh --help` 的 `Defaults:` → unknown）；阈值未知（`fresh=null`）时不触发。产出该形态 MUST NOT 改变 `loop_state`（保持 `RUNNING` 或原派生值），MUST NOT 判 `STALLED` 或 `TIMEOUT`，MUST NOT 改写 065a 动作阶梯（存活进程的心脏停跳仍可落 `watch`）。逆样本：心跳新鲜、无 pid 记录、有退出记录时均不触发。(FR-004, SC-002)
- **C-51**: `lifecycle-spine-violation`（I7）：当且仅当 `spine_state == "running"` 且无任何存活证据（`pid_alive is not True` 且 `heartbeat_fresh is not True` 且 `watchbeat_fresh is not True`）且（无终态证据（无退出记录且无末行哨兵）**或** `spine_last_verdict` 存在且不等于 `RUNNING`（与 running 矛盾））时产出；证据指针含 spine 路径、watchbeat 与 pid 信号指针；detail 建议写 `stalled` 或 `reentry-required`，不得伪造完成或 `DONE`。任一存活证据存在时（pid 存活、心跳新鲜或 watchbeat 新鲜）不报该形态（排除条件优先）。与 ah 089 有意差异：不额外排除 `pid_dead`（死进程且无终态证据同样构成生命周期违规）。(FR-005, SC-002)

## 2. 多形态裁决与动作阶梯

- **C-52**: 动作裁决一次消费完整形态集合（`forms` 集合，不按一条形态孤立裁决）。阶梯在既有 065a 规则上插入两点：`stale-unisolated` 行在证据缺口/远端判定之后、watch 行之前（见 recover 契约 C-47）；`lifecycle-spine-violation` → `stop`（`reason=lifecycle-spine-violation`）插入在 `watch` 判定行之后、DONE/`verify` 行之前——因此存活证据（含 `RUNNING`/`unwatched`/`deadline-overrun-live`/活进程 `TIMEOUT`）走 `watch` 时不被它覆盖；`heartbeat-stalled` 不新增/不改写阶梯行。既有 065a 动作候选规则对其它状态与产物保持不变；`attempts` 上限规则（既有 C-47 语义）仍在候选动作之后统一应用。(FR-005, SC-002)

## 3. 驱动者生命周期与 watchbeat 写入义务（文档可判定规则）

- **C-53**: 驱动者生命周期规则 MUST 写入 `skills/external/sdd-loop-driver/SKILL.md` 的 Hard Requirements 并指向 `references/state-awareness.md`（指针而非复制表）：(a) U2 派发与首个 U3 监听窗口 MUST 在同一驱动回合内启动，只派发不监听属生命周期违规；(b) 驱动者确须结束会话前 MUST 把状态脊写为 `stalled` 或 `reentry-required`（含当前阶段、已试次数、最近判定与证据指针）并显式上报，静默退出不是合法输出（既有 Hard Requirement 5 的强化落点）；(c) 驱动者在每个 U3 窗口开始写 watchbeat 标记（`event=watch-window`）、窗口返回刷新（`event=watch-return`），该标记只证驱动者存在，不参与完成/存活判定；(d) `check-spine` 在每次 U2 派发前与写 `stalled` 前运行，非零结果阻断该动作并把校验结果记录到状态脊（记录形式为 spine 散文或未知 `spine_*` 字段，不新增被校验器要求的必填键）。(FR-006, SC-008)
- **C-54**: watchbeat 写入契约：路径 `<state-dir>/watchbeat-<line>-<stage>`；单行空格信封字段 `run=<run_id>`、`stage=<stage>`、`window=<整数秒>`、`at=<整数 epoch>`、`event ∈ watch-window|watch-return`；写入 MUST 原子覆盖（临时文件 + 替换或单行短写）；驱动者写 `event=watch-window`（窗口开始）与 `event=watch-return`（窗口返回），`recover watch --apply` 只刷新 `event=watch-return`。watchbeat 永不参与 `loop_state`、`DONE`、存活判定、attempt 计数或任何 watcher 判定；`references/watch-model.md` 保持 watch 判定唯一 owner 且 MUST NOT 写入恢复规则或改动语义。(FR-006, FR-012, FR-019)

## 4. OSOT 归属与兼容边界

- **C-55**: 唯一 owner reference：`skills/external/sdd-loop-driver/references/state-awareness.md` 是引擎行为与规则表（两类形态检测表、`check-spine` 校验规则与违规码指针、恢复动作/锁/隔离/上送件/恢复记录字段、watchbeat 写读契约）的唯一人类可读 owner；驱动者生命周期规则按 FR-006 直接写入 `SKILL.md` Hard Requirements（C-53）并指向该 owner reference 的细则章节（指针只对表与细则，不复述表）；`references/stage-prompts.md` 与 `docs/reference/skills/sdd-loop-driver.md` 只按路径/章节引用，不复述判定表、阈值或完整码表。derived `loop_state` 映射表 owner 仍是 065a 切片的 `requirements.md` FR-004（本契约与 reference 只镜像）；watcher 判定与阈值 owner 仍是 `watch-target.sh` / `references/watch-model.md`；`retry_limit` 与阶段超时缺省 owner 仍是 `references/stage-prompts.md` § Stall Handling。(FR-019, SC-008)
- **C-56**: 文档取值与代码一致：`state-awareness.md` 中的两类形态判据、动作阶梯插入点、违规码表、恢复动作/结果封闭集、锁路径与 holder 字段、隔离目录与上送件命名、恢复记录字段 MUST 与 `loop-state.py` 行为逐项一致并由契约测试钉住；文档编辑不得引入客户端非中性形态（不在 shipped roots 出现 `Feature 065` 或具体框架 spec 路径），并保留 §Derived Mapping 与 §Stage Artifact Map 两张既有被钉表格原样。(FR-017, FR-019, SC-008)
- **C-57**: 形态与信封兼容边界：新形态条目复用既有 `interruptions[]` 条目形状（`form`/`detail`/`evidence`/`detector`），`detector` 取 `065a`（既有六类）或 `065b`（新两类）；`thresholds` 仅追加 `window` 字段（来源 watcher `--help`，不内置常量）；既有六类形态的 `form`/`detail`/`evidence` 语义、`loop_state` 派生映射、Stage Artifact Map 与 `schema_version=1` 既有字段语义保持不变（零回归）；八类词表保持封闭。(FR-016, FR-004, SC-002, SC-009)
