# Contract: Driver 上下文预算、阈值交接与防延迟交付护栏（context-budget）

**Feature**: 136-sdd-loop-efficiency → Feature 136 SDD Loop Efficiency（SDD 循环效率）
**FR 覆盖**: FR-005, FR-006, FR-007, FR-008
**详细 owner**: `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约（新增子节）；`skills/external/sdd-loop-driver/SKILL.md` Hard Requirements 运行期指针（新增第 17 条；HR4/HR5/HR9 原文逐字保留）。
**守卫落点**: `tests/contract/test_sdd_loop_driver_context_budget.py`（新模块，含真实 `loop-state.py --action check-spine` 夹具）。

本契约规定 driver 自身上下文预算纪律、客户端中性阈值触发、状态脊交接字段集、重入与晚到 watcher 结果重导，以及守卫/既有钉住边界。不规定状态感知引擎的其他动作（owner 仍为 065/133 契约与 `loop-state.py`）。

## 条款

- **CB-01** (detailed owner and runtime pointer): driver 上下文预算纪律的详细规则 MUST 定义在 `skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约（新增子节，不新增 H2、不改两张被逐行钉住的表）；`skills/external/sdd-loop-driver/SKILL.md` MUST 在 `## Hard Requirements` 追加一条运行期指针/要点（编号 17），复述仅为指针与要点，不复述详细规则表；HR4、HR5、HR9 原文句 MUST 逐字保留。(FR-005, FR-007)

- **CB-02** (forbidden whole-file reads): driver MUST NOT 把 `raw-*.jsonl`、大 `log-*.log` 或整份 evidence 原文读入自身会话上下文；例外仅限当前编辑目标，或按 `.specify/shared/guidelines/token-efficiency.md` § 升级阶梯记录理由的升级，或低于该 owner 的小文件阈值（数值只由该 owner 定义，本文与 owner 文档不复写数字）。(FR-005)

- **CB-03** (summary-only sources and ceiling pointer): driver 消费 watcher 状态、verdict、evidence 或日志时 MUST 只消费脚本摘要、verdict 计数/失败名、`git diff --stat` 或 `loop-state.py --action snapshot` 的字段投影；每个 driver 工具输出的摘要规模 MUST 不超过 `.specify/shared/guidelines/token-efficiency.md` § 小文件阈值（只以指针引用，不复制阈值表），超限读取仅按 CB-02 例外处理。(FR-005)

- **CB-04** (context recovery via projection): driver MUST 在窗口返回/阶段边界用脚本摘要或 `loop-state.py --action snapshot` 投影恢复状态上下文，MUST NOT 重读整份日志或 raw 流来“恢复现场”；`snapshot` 只读语义保持不变。(FR-005, FR-007)

- **CB-05** (threshold trigger, single owner value): driver 在观测到上下文使用达到配置窗口的 **80%** 或宿主触发一次压缩事件时（二者先到为准）MUST 在继续下一阶段/下一监听窗口之前执行 CB-07 的交接。`80%` 数值与触发语义 MUST 单点定义在 `state-awareness.md` § 驱动者生命周期与 watchbeat 写入契约（新子节）；其他文件（含 `SKILL.md` 指针与守卫）只引用该 owner 并在 guard 中钉住 `80%` 字面量；调优 MUST 只改该 owner 并同步 guard。(FR-006)

- **CB-06** (client-neutral trigger and boundary cadence): 触发规则 MUST 客户端中性：不要求任何客户端专有字段（例如未在仓内定义的 `context_usage_ratio` 类字段）；当宿主可观测上下文比例或压缩事件时按 CB-05 触发；当宿主不暴露此类读数或信号时，driver MUST 在每个阶段/包边界检查点强制执行同一交接投影（CB-07），并在收到压缩事件时立即执行。MUST NOT 要求客户端 API 扩展或凭猜测声明未达阈值。(FR-006)

- **CB-07** (handoff written to existing spine machine fence): 交接 MUST 写入既有状态脊机读 fence（`<!-- loop-state:begin -->` … `<!-- loop-state:end -->`）。交接记录 MUST 携带键集：`spine_schema: v1`、`spine_state: reentry-required`（[[STR-003]]）、`spine_stage`（八个已知阶段之一）、`spine_attempt`（非负整数）、`spine_last_verdict`（watcher 判定集 `RUNNING/DONE/INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL` 内任一）、`spine_evidence`（至少一个非空指针的逗号分隔列表）与 `spine_next_action`（[[STR-011]]，driver 必填）；其中 `check-spine` 的逐状态必填集合恰为前六键（不含 `spine_next_action`），`spine_next_action` 作为未知 `spine_*` 键被保留且不报违规；`next_action` MUST 写作 `spine_next_action`；非 `spine_` 前缀键触发 `non-spine-key`，空值触发 `empty-value`；MUST NOT 新建第二状态存储、第二台账或守护进程。(FR-006)

- **CB-08** (check-spine before writing reentry-required): 写 `reentry-required` 交接前 MUST 运行 `loop-state.py --action check-spine`（扩展既有调用点：在既有“每次 U2 派发前 / 写 `stalled` 前”之外增加“写 `reentry-required` 前”）；非零结果 MUST 阻断该交接动作并把校验结果记录到状态脊（以脊散文或未知 `spine_*` 字段记录，不新增被校验器要求的必填键）。既有 `check-spine` 退出码 0/1/2 与 `result=pass|failed` 语义不变。(FR-006)

- **CB-09** (reentry reuses existing channel, preserves running work): 交接后续跑 MUST 复用既有 `loop-state.py` 的 snapshot / check-spine / recover 与 `reentry-required` 重入通道；MUST 保留运行中子进程身份（不 kill、不丢 runner 身份、不删证据）；MUST NOT 重派已完成阶段；MUST NOT 新建第二状态存储、第二台账或守护进程；既有 `snapshot` 只读、`recover` 默认 dry-run（`--apply` 才落盘）语义保持不变。(FR-006, FR-007)

- **CB-10** (reentry-required, not stalled): 阈值/边界交接 MUST 置 `spine_state: reentry-required`，不得置 `stalled`（`stalled` 仍需要 `spine_stall_reason` 且与 `DONE` 判定冲突，只用于停线上送）；`reentry-required` 下 `spine_last_verdict` 接受任意已记录判定，不得额外强制 `RUNNING` 冲突规则（既有 `check-spine` 的 `verdict-state-conflict` 判定只适用于 `done`/`retrying`/`stalled`/`running`，不适用于 `reentry-required`）。(FR-006)

- **CB-11** (late or detached watcher result re-derivation): 当 watcher tool_result 晚于窗口/期限交付或被宿主移入后台时，driver MUST 用 `watch-target.sh --once` 与 `loop-state.py --action snapshot` 重新导出权威状态并按既有 U4/U5 规则路由：不把晚到的 `DONE`/`FAILED`/`ANOMALY` 误判为超时，也不因窗口到期伪判完成；收到 `TIMEOUT` 后先跑一次 `--once` 最终快照，`pid=alive` 且 `heartbeat=fresh` 时不得仅凭 TIMEOUT 停线或杀进程。HR4（状态脊先写后动）、HR5（U2 派发与首个 U3 监听同回合、结束会话前写 `stalled`/`reentry-required` 并显式上报）、HR9（监听命令携带字面量递增 `--iter`）原文与 watcher 判定状态机/退出码 10–16 MUST 保持不变。(FR-007)

- **CB-12** (guard module asserts clauses and real check-spine fixture): 新 contract 模块 `tests/contract/test_sdd_loop_driver_context_budget.py` MUST 断言 `state-awareness.md` 生命周期节与 `SKILL.md` Hard Requirements 含 CB-02…CB-11 的关键条款；并用夹具验证：(a) 完整交接键（CB-07 交接键；其中 `check-spine` 必填六键 + `spine_next_action` 合法未知键）经真实 `skills/external/sdd-loop-driver/scripts/loop-state.py --action check-spine --line-id <line> --spine <fixture>` 得 rc 0、`result=pass`、`reason=valid`、`violations=[]`；(b) 缺任一 `check-spine` 必填键（schema/state/stage/attempt/last_verdict/evidence）、非 `spine_` 键或空值使该真实调用得 rc 1、`result=failed` 且含对应违规码；(c) `snapshot` 只读与 `recover` 默认 dry-run 语义不被破坏（dry-run 零写）；(d) 续跑夹具不重派已完成阶段（从状态脊/既有记录读取而非会话记忆）。(FR-006, FR-008)

- **CB-13** (guard mutation sensitivity): 移除或篡改 `state-awareness.md`/`SKILL.md` 中 CB-02…CB-11 任一关键条款（例如 80% 触发句、必填键列表中的一项、禁回读句、check-spine 调用点）的变异 MUST 使 `tests/contract/test_sdd_loop_driver_context_budget.py` 至少一条具名测试转红；恢复后转绿；实现阶段 MUST 记录红跑与恢复证据。(FR-008)

- **CB-14** (client neutrality and existing pins preserved): `state-awareness.md` 新文本 MUST 保持既有客户端中性钉住：不含 `Feature \d{3}` 与 `.specify/specs/`，且不修改被逐行钉住的 `Derived Mapping` / `Stage Artifact Map` 两表；既有 `tests/contract/test_loop_state_recovery_contract.py`（含 HR5 逐字原词 `每次 U2 派发前` / ``写 `stalled` 前``）、`tests/contract/test_loop_state_contract.py` 与 watcher 守卫 MUST 保持绿且不得削弱；不得新增或改名 `check-spine` 违规码（23 码封闭表保持不变）。(FR-008, FR-020)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| CB-01 / CB-02 / CB-03 | FR-005 | owner/指针文本断言 + 禁回读/摘要/投影条款断言 |
| CB-04 | FR-005, FR-007 | 投影恢复与晚到结果重导断言 |
| CB-05 / CB-06 / CB-07 / CB-08 | FR-006 | 80% 单点字面量与触发语义断言 + 交接键夹具 + check-spine 真实调用 |
| CB-09 | FR-006, FR-007 | 重入通道复用与子进程身份保持 |
| CB-10 | FR-006 | `reentry-required`（非 `stalled`）与判定冲突规则 |
| CB-11 | FR-007 | 晚到 watcher 路由断言与守卫 |
| CB-12 / CB-13 | FR-006, FR-008（CB-12：两者；CB-13：FR-008） | 真实 `check-spine` 正反夹具 + 变异红跑 |
| CB-14 | FR-008, FR-020 | 既有 loop-state 守卫与客户端中性/两张表保持 |
