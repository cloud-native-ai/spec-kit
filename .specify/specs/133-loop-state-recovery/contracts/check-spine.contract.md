# Contract: `check-spine` 只读状态脊校验器（C-01…C-16）

**Scope**: Feature 065 剩余切片 065b 的 `check-spine` 动作：状态脊机读段语义校验、身份校验、退出码与信封、`--out` 边界、违规码封闭表，以及快照读取适配。
**Owner note**: 机读段字段与逐状态规则语义来源为 `.specify/specs/065-loop-interruption-recovery/contracts/spine-and-watchbeat.md`（SP 契约）；本契约把它落为 `loop-state.py` 的可判定行为与 ah 089 词表对齐。展示文档的 owner reference 是 `skills/external/sdd-loop-driver/references/state-awareness.md`。CLI 公共面（三动作、路径解析、退出码阶梯、只读边界）继续由既有 CLI 契约持有，本契约只补充 `check-spine` 的新增/差异约束。

## 1. 入口、输入与只读边界

- **C-01**: `loop-state.py --action check-spine` 的必需输入为可读状态脊（由显式 `--spine` 或按 `--line-id` 的 Registry 条目解析，优先级沿用既有路径解析契约）；`--line-id` 缺失或状态脊路径缺失/不可读时 MUST 以退出码 `2` 拒绝并点名输入，MUST NOT 输出猜测性的 `pass`。`check-spine` 全程只读：MUST NOT 写状态脊、修复/迁移文件、改 mtime、调用 git 写操作、发信号、加锁或写四件套；唯一写路径是显式 `--out`。(FR-002, FR-003)
- **C-02**: 唯一写路径 `--out <file>` MUST 复用快照的 realpath 边界：目标与父目录先解析再与解析后的 `state_dir` / `repo` 比较，落在任一保护目录内 MUST 以退出码 `2` 拒绝且不留任何文件；合法目标走同目录临时文件 + 原子替换，写入内容与 stdout 信封逐字节相同；stdout 始终输出信封。(FR-003)

## 2. 机读段解析规则

- **C-03**: 机读段由恰一对 `<!-- loop-state:begin -->` / `<!-- loop-state:end -->` 界定。begin/end 标记计数不为 `1` 时只有一条违规 `machine-segment-missing`（`field=spine_schema`）；恰好各一个但 end 出现在 begin 之前时产出 `malformed-fence`（`field=spine_schema`，不得抛异常）。缺 fence 的 legacy 脊在 `check-spine` 据此以退出码 `1` 拒绝；`snapshot` 仍按 `schema=legacy` 降级求值，两者都不得改写文件。(FR-002, FR-003)
- **C-04**: fence 内逐行解析：空行与 `#` 开头注释行忽略；其余行 MUST 匹配 `key: value`（允许首尾空白），不匹配 → `malformed-line`（`field=null`）。键 MUST 唯一（重复出现 → `duplicate-key`，`field=<key>`，只记一次）；裸键 `state` → `bare-state-key`（`field=state`）；非 `spine_` 前缀键 → `non-spine-key`（`field=<key>`）；空值 → `empty-value`（`field=<key>`）；未知 `spine_*` 键保留并被读取方忽略，不产生违规。(FR-002)
- **C-05**: `spine_schema` MUST 为 `v1`，否则 `schema-unsupported`（`field=spine_schema`）。`spine_state` 必填（缺 → `state-missing`，`field=spine_state`）且取自封闭集 `running / retrying / stalled / reentry-required / done`（否则 `invalid-state`）；`spine_stage` 若在 MUST 属于八个已知阶段（`invalid-stage`，阶段名册取引擎 `STAGE_ARTIFACTS` 的声明显式值）。(FR-002)
- **C-06**: 字段类型与取值：`spine_attempt` 若非在 MUST 为非负整数（非整数 → `invalid-integer`，负数 → `negative-attempt`）；`spine_stage_started_at` 与 `spine_stage_deadline_epoch` 若在 MUST 为正整数 epoch（否则 `invalid-epoch`）；`spine_last_verdict` 若在 MUST 属于 watcher 判定集 `RUNNING/DONE/INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL`（否则 `invalid-verdict`）；`spine_evidence` 若在 MUST 为逗号分隔且至少一个非空指针（存在空项 → `invalid-evidence`）。(FR-002)
- **C-07**: 逐状态必填字段（缺任一 → `missing-required-field`，`field=spine_<field>`）：`running` 需 `spine_pid_path` / `spine_status_path` / `spine_log_path` / `spine_heartbeat_path` / `spine_stage_deadline_epoch`；`retrying` 需 `spine_retry_reason` 且 `spine_attempt` 为正数（存在但 ≤0 → `invalid-attempt`）；`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`；`reentry-required` 需 `spine_stage` / `spine_attempt` / `spine_last_verdict` / `spine_evidence`；`done` 需 `spine_stage` / `spine_attempt` / `spine_last_verdict`。(FR-002)
- **C-08**: salvage 一致性：`spine_salvage=accepted` 时 MUST 同时有非空 `spine_salvage_evidence` 与 `spine_salvage_at`（否则 `incomplete-salvage`，`field=spine_salvage`）；`spine_salvage` 缺席或为 `none` 时 `spine_salvage_evidence` 与 `spine_salvage_at` MUST 缺席（存在任一 → `unexpected-salvage-fields`，`field=spine_salvage`）；其它非 `accepted` 值按未声明处理且不新增词表外违规码。(FR-002, FR-009)
- **C-09**: 状态/判定一致性（违反 → `verdict-state-conflict`，`field=spine_last_verdict`）：`done` ⇒ `spine_last_verdict=DONE`（缺判定的缺失由 C-07 负责）；`retrying`/`stalled` 若带判定 MUST NOT 为 `DONE`；`running` 只接受缺席或 `RUNNING`；`reentry-required` 接受任意已记录判定。(FR-002)

## 3. 身份校验（ah 089 安全增量，对齐 FR-003）

- **C-10**: 仅当解析出的 `--repo` 存在且为可读目录、且机读段携带对应键时执行身份校验；`--repo` 缺席或不可读时不执行身份校验（不猜 cwd）。机读段带 `spine_branch` 时与 `git rev-parse --abbrev-ref HEAD` 比较：不同、或 git 查询失败/空输出 → `branch-mismatch`（`field=spine_branch`）。机读段带 `spine_stage_base_commit` 时：`git rev-parse --verify <ref>^{commit}` 非 0（不可解析）或 `git merge-base --is-ancestor <ref> HEAD` 非 0（非 HEAD 祖先）→ `base-commit-mismatch`（`field=spine_stage_base_commit`）。git 调用失败不得崩溃，按对应违规落账。(FR-003, SC-001)

## 4. 信封、违规表与退出码

- **C-11**: 输出信封 MUST 复用 `schema_version=1` 形状并至少含：`schema_version`（`1`）、`action`（`"check-spine"`）、`applied`（`false`）、`result`（`pass` | `failed`）、`steps`（`[]`）、`reason`（`valid` | `spine-invalid`）、`violations`（数组）、`spine_path`（解析后的路径字符串）。每条 violation MUST 具有且仅需 `code` / `field` / `detail` 三键；`detail` 为用户可读事实描述；违规按 C-03→C-10 的规则顺序输出，同一规则内按片段出现顺序。(FR-003)
- **C-12**: `violations[].code` 为封闭 23 码表，拼写逐字固定（沿用 ah 089 词表，不改名）：`machine-segment-missing`, `malformed-fence`, `malformed-line`, `duplicate-key`, `bare-state-key`, `non-spine-key`, `empty-value`, `schema-unsupported`, `state-missing`, `invalid-state`, `invalid-stage`, `invalid-integer`, `negative-attempt`, `invalid-epoch`, `invalid-verdict`, `invalid-evidence`, `missing-required-field`, `invalid-attempt`, `incomplete-salvage`, `unexpected-salvage-fields`, `verdict-state-conflict`, `branch-mismatch`, `base-commit-mismatch`。每类违规独立可区分（C-03…C-10 各给出触发条件）；MUST NOT 新增或改名而不改本契约。(FR-003, SC-001)
- **C-13**: 验证通过（`violations == []`）→ `result=pass`、`reason=valid`、exit `0`；存在任一违规 → `result=failed`、`reason=spine-invalid`、exit `1`；必需输入不可读/用法错误 → exit `2` 且 stdout 不输出猜测性通过信封（诊断走 stderr）。该退出码阶梯不得复用 watcher 的 `10–16` 判定码。(FR-003, SC-001)
- **C-14**: `check-spine` 不改变任何文件 mtime、不修改 git 状态、不触发 watcher 调用、不写锁/隔离目录/上送件；对不可读缺失状态脊（无 `--spine` 且 Registry 无 `spine_path`）按 C-01 以 exit `2` 拒绝并点名输入。(FR-003)
- **C-15**: `--self-test` MUST 覆盖 `check-spine` 的至少一组通过夹具与逐类违规夹具（每码至少一条可区分断言），并把 `check-spine` 从旧拒绝路径中移除；输出行形态与末行 summary 约定保持不变（既有输出契约）。(FR-003, FR-018)
- **C-16**: 快照读取适配（为消费 `check-spine` 规范段与 `recover` 写入段而必需）：fence 内键在映射到快照 `spine.fields` 时先剥离 `spine_` 前缀，且保留无前缀旧键回退；同名字段同时存在时前缀优先；`snapshot` 不运行校验器、不因不合规段失败，legacy 脊（无 fence）仍按 `schema=legacy` 降级求值；除既有字段外的变化只允许追加（`thresholds.window`）。既有快照输出字段语义与 derived 映射不变。(FR-002, FR-016)
