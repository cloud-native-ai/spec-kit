# Data Model — 133-loop-state-recovery（状态脊校验、两类形态与恢复程序）

**Spec**: `.specify/specs/133-loop-state-recovery/requirements.md`
**Date**: 2026-12-18
**Scope note**: 本文件是 plan 阶段逻辑模型（实体、字段、取值域、状态转移、不变量与校验规则），不重定义 065 契约的语义（owner：`.specify/specs/065-loop-interruption-recovery/contracts/` 的 LS/RC/SP/SN/NR）；与 133 requirements 冲突处以 requirements 为准。代码落点为 `skills/external/sdd-loop-driver/scripts/loop-state.py` 单文件。

## 1. 实体（E-01…E-12）

### E-01 State Spine Machine Segment（状态脊机读段）

| Field | Type | Notes |
|-------|------|-------|
| fence | pair of markers | `<!-- loop-state:begin -->` … `<!-- loop-state:end -->`，恰一对（校验器口径） |
| body | text | 每行 `key: value`；空行与 `#` 注释忽略；键唯一且以 `spine_` 开头 |
| `spine_schema` | literal | 必须 `v1` |
| `spine_state` | enum | `running` / `retrying` / `stalled` / `reentry-required` / `done` |
| `spine_stage` | enum? | 八个已知阶段之一（`STAGE_ARTIFACTS` 键集） |
| `spine_attempt` | int ≥ 0 | `retrying` 时须为正数 |
| `spine_stage_started_at` / `spine_stage_deadline_epoch` | positive int epoch | 若在 |
| `spine_last_verdict` | enum? | `RUNNING/DONE/INCOMPLETE/ANOMALY/FAILED/DEAD/TIMEOUT/NO_SIGNAL` |
| `spine_evidence` | csv list | 至少一个非空指针；存在性不要求 |
| `spine_branch` / `spine_stage_base_commit` | string? | 身份校验输入（仅 `--repo` 可读时校验） |
| `spine_salvage` | literal? | `accepted` 或 `none`/缺席；`accepted` 须伴 `spine_salvage_evidence` + `spine_salvage_at` |
| `spine_salvage_evidence` / `spine_salvage_at` | string? | 未声称 salvage 时必须缺席 |
| `spine_recovery_*` / `spine_handoff_path` | fields | 见 E-06 / E-10 |
| unknown `spine_*` keys | any | 保留并被读取方忽略（不产生违规） |

- **读取适配**：快照读取器将 fence 内键去 `spine_` 前缀映射到既有字段集；无前缀旧键保留回退；同名字段前缀优先（C-16）。校验器用独立严格解析器（不复用宽松读取）。
- **写入约定**：`recover` 只写 `spine_` 前缀键；保留 fence 外散文逐字节；缺 fence 时追加含 `spine_schema: v1` 的机读段；置 `retrying`/`stalled` 时若既有 `spine_last_verdict=DONE` 则移除该冲突行（C-38）。

### E-02 Violation（校验违规）

| Field | Type | Notes |
|-------|------|-------|
| `code` | enum(23) | 封闭表（C-12）：`machine-segment-missing` / `malformed-fence` / `malformed-line` / `duplicate-key` / `bare-state-key` / `non-spine-key` / `empty-value` / `schema-unsupported` / `state-missing` / `invalid-state` / `invalid-stage` / `invalid-integer` / `negative-attempt` / `invalid-epoch` / `invalid-verdict` / `invalid-evidence` / `missing-required-field` / `invalid-attempt` / `incomplete-salvage` / `unexpected-salvage-fields` / `verdict-state-conflict` / `branch-mismatch` / `base-commit-mismatch` |
| `field` | string \| null | 违规字段名（如 `spine_attempt`）或 `null`（`malformed-line`） |
| `detail` | string | 用户可读事实描述 |

### E-03 Check-Spine Envelope（校验信封）

| Field | Type | Value |
|-------|------|-------|
| `schema_version` | int | `1` |
| `action` | literal | `"check-spine"` |
| `applied` | bool | `false` |
| `result` | enum | `pass` \| `failed` |
| `steps` | array | `[]` |
| `reason` | enum | `valid` \| `spine-invalid` |
| `violations` | array of E-02 | 规则顺序 C-03→C-10 |
| `spine_path` | string | 解析后的路径 |

### E-04 Interruption Finding（中断条目）

| Field | Type | Notes |
|-------|------|-------|
| `form` | enum(8) | 固定 I1–I8 序：`unwatched`, `dead-no-exit-record`, `deadline-overrun-live`, `heartbeat-stalled`, `artifacts-without-completion`, `stale-signal`, `lifecycle-spine-violation`, `remote-unreachable` |
| `detail` | string | 一句事实描述 |
| `evidence` | array ≥ 1 | `{signal, path}` 指针 |
| `detector` | literal | `065a`（既有六类）或 `065b`（`heartbeat-stalled` / `lifecycle-spine-violation`） |

- 新增两类检测谓词见 C-50 / C-51；多形态全部列出、一次按完整集合裁决（C-52）。

### E-05 Recovery Decision（恢复裁决）

| Field | Type | Notes |
|-------|------|-------|
| `action` | enum | `none` / `watch` / `verify` / `resume` / `retry` / `stop`（恰好一个） |
| `reason` | enum | C-48 词表 |
| `preconditions` | array of string | 裁决前提 |
| `blocked_by` | array of string | 未采用更高优先级的阻塞原因 |

阶梯顺序（实现落读，规则 owner 为 065 RC 契约 + 本特性插入行）：① `not-dispatched`⇒`none`；② `remote-unreachable`⇒`stop`；③ `UNKNOWN`(非未派发)⇒`stop(evidence-gap)`；④ `stale-unisolated`（`stale_signals` 非空且 state dir 不可隔离）⇒`stop`；⑤ `unwatched`/`deadline-overrun-live`/`RUNNING`/活进程 `TIMEOUT`⇒`watch`；⑥ `lifecycle-spine-violation`⇒`stop(lifecycle-spine-violation)`；⑦ `DONE` 的 `verify` 分支；⑧ `STALLED`/`REENTRY_REQUIRED`⇒`stop(stalled-handoff)`；⑨ `resume`（产物齐备 ∧ 末行非 `ANOMALY:` ∧（末行哨兵 ∨ 完整 salvage 记录））；`resume` 仅当 attempt 已知才成立——attempt 未知且其余上述前提成立时动作降级为 `retry(attempt-unknown)`（C-48）；⑩ 产物齐备无哨兵无完整 salvage⇒`retry(salvage-not-recorded)`；⑪ 伪完成⇒`retry(false-completion)`；⑫ 其余终态⇒`retry(terminal-retry)`；⑬ 兜底⇒`stop(evidence-gap)`；最后统一应用 attempts 上限（`resume`/`retry`/`stop`⇒`stop(attempts-exhausted)`）。

### E-06 Recovery Record（恢复记录，状态脊字段）

| Field | Type | Value domain |
|-------|------|--------------|
| `spine_recovery_action` | enum | `resume` \| `retry` \| `stop` |
| `spine_recovery_result` | enum | `pending` \| `applied` \| `failed` |
| `spine_recovery_at` | string | ISO-8601 UTC |
| `spine_recovery_run_id` | string | 真实 `run_id`（非占位） |
| `spine_recovery_attempt` | numeric string | 当前 attempt 的十进制数值字符串（`resume` 仅在 attempt 已知时成立并产生提交，attempt 未知时不产生 `resume` 提交；写入 MUST 为数值字符串，缺失 attempt 的 `retry` 按 `0`；不写空串或字面量 `unknown`） |
| `spine_recovery_reason` | string | C-48 词表 |
| `spine_recovery_failed_step` | string? | 仅失败时；写作 C-42 的失败步骤标识 |
| `spine_handoff_path` | string? | 仅 stop；上送件路径 |

- 生命周期：`absent → pending → applied`（成功）或 `absent → pending → failed`（失败）；重入时 `pending`/`failed` 不短路，重新走 `pending → applied/failed`；`applied` + 同 action + 同 run 为幂等命中（C-44）。

### E-07 Recover Envelope（恢复信封）

至少包含字段与类型：`schema_version=1`、`operation="recover"`、`action`（E-05 值域）、`applied`（bool）、`result`（`dry-run|applied|already-applied|locked|refused|failed`）、`steps[]`、`reason`、`detail{}`、`requires_salvage`（bool）、`requires_explicit_decision`（bool）、`decision{}`（快照 `recovery_decision`）、`line_id`、`run_id`、`stage`、`spine_path`、`state_dir`、`moved[]`、`remaining[]`。

`detail` 常见键（按发生现状出现）：`holder`、`isolation`、`moved`、`commit_paths`、`handoff`、`failed_step`、`prior_execution`、`rewritten_from`、`current_action`、`marker`、`reason`。

### E-08 Isolation Directory（隔离目录）

| 项 | 规则 |
|----|------|
| 路径 | `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/` |
| `<attempt>` | 递增前当前 attempt（缺失按 `0`） |
| `<run-id>` | 真实 `run_id`（占位身份已被 C-22 拒绝） |
| `<epoch>` | 隔离时刻 UTC epoch 秒 |
| 冲突 | 追加 `-1`、`-2`… 唯一后缀；既有目录绝不覆盖 |
| 载体 | `status` / `pid` / `heartbeat` / `hook-event-<stage>.json` / `watchbeat`；log 不移 |
| 移动 | 逐文件 `os.replace`（原子）；缺失载体不是错误；删除数恒 0 |

### E-09 Recovery Lock（恢复锁）

| 项 | 规则 |
|----|------|
| 路径 | `<state-dir>/recover-<line>.lock` |
| 创建 | `O_CREAT|O_EXCL`（0644） |
| holder JSON | `pid` / `start` / `run_id` / `at` / `action` / `stage` |
| 等待 | 有界 `--lock-wait` 秒（缺省 `2.0`，非负）；超时 `result=locked` exit 1 + `detail.holder` |
| 陈旧锁 | 不自动清理；仅 `--break-lock`（随 `--apply`）移入 `<state-dir>/attempts/lock-<epoch>-<line>/`（唯一目录）后重取，绝不 unlink 旧锁 |
| 释放 | 仅释放自身持锁（比对 `pid`/`start`/`run_id`）；不匹配/不可读则保留 |
| 排除 | dry-run 从不加锁；`verify`/`none` 的 `--apply` 不加锁；输入拒绝前不加锁 |

### E-10 Stop Handoff（停线上送件）

| 项 | 规则 |
|----|------|
| 命名 | `handoff-<line>-<epoch>.md`（state dir 内；冲突唯一后缀；每事件一份永不覆盖） |
| 指针 | 路径写入 `spine_handoff_path` |
| 四要素 | 发现了什么 / 为何吃重（确定性根因类，`derived=true`）/ 中间产物逐项可定位（spine、四件套指针、watchbeat、artifacts、commits）/ 2–3 个可选处置 |
| watcher 快照字段 | `verdict` / `pid` / `heartbeat` / `rc` / `reason` / `grace_expired`（不可得写 `null`） |
| 动作声明 | `process_action=none`（绝不发信号、不删证据、不移除 worktree、不 push） |

### E-11 Watchbeat Marker（驱动者监听标记，既有）

| 项 | 规则 |
|----|------|
| 路径 | `<state-dir>/watchbeat-<line>-<stage>` |
| 信封 | 单行 `run=<run_id> stage=<stage> window=<int> at=<epoch> event=watch-window|watch-return` |
| 写入者 | 驱动者窗口开始写 `event=watch-window`、窗口返回刷新 `event=watch-return`；`recover watch --apply` 只刷新 `event=watch-return` |
| 新鲜度 | `now - at <= window + deadline_grace`（两者已知）；否则 `fresh=null` |
| 语义边界 | 只证驱动者存在；不参与 `loop_state`、`DONE`、存活判定、attempt 或任何 watcher 判定 |

### E-12 Resume Commit Scope（提交范围与阶段归属）

| 项 | 规则 |
|----|------|
| 候选来源 | 快照 `uncommitted_artifacts`（相对 `spec_dir`） |
| 归属验证 | 必须属于该阶段 Stage Artifact Map（`artifacts[]` ∪ `owned_paths[]`）；目录 artifact 展开为其下 git 报告的未提交现有文件 |
| 拒绝面 | 非阶段路径/绝对路径/`..`/越出 spec → `refused(path-out-of-stage)`；未合并条目（`git ls-files -u` 非空）或冲突 → `refused(unmerged-entries)`；repo/spec_dir 未解析 → `refused(missing-context)`；整次无部分提交；`resume` 前提成立但 attempt 未知 → 降级 `retry(attempt-unknown)`（不产生提交） |
| 提交 | `git add -- <explicit repo-relative paths>` + `git commit -m "docs(<spec-key>): resume <stage> after interruption (run=<run_id> attempt=<n>)" -- <same paths>`（`<n>` 为数值 attempt；`resume` 仅以已知 attempt 产生提交，缺失 attempt 时降级 `retry(attempt-unknown)` 不提交） |
| 空变更 | 无未提交阶段产物且无冲突 → 不建空提交，仅写恢复记录 |
| implement | 代码/测试路径永不自动提交；`git status --porcelain -- <IMPLEMENT_CODE_PATHSPEC>` 非空 → 动作改写 `retry(implement-code-uncommitted)` |

## 2. CLI 旗标与动作矩阵

### 2.1 旗标适用性

| Flag | snapshot | check-spine | recover | 约束 |
|------|----------|-------------|---------|------|
| `--apply` | exit 2 | exit 2 | 合法 | 缺省 dry-run |
| `--salvage` | exit 2 | exit 2 | 仅 `resume`（含重分类合法路径） | 须带 ≥1 `--evidence`；非合法动作 exit 2 |
| `--evidence <ref>` | exit 2 | exit 2 | 仅随 `--salvage` | 可重复；至少一个可定位否则 `refused` exit 1 |
| `--window <int>` | exit 2 | exit 2 | 仅 `watch` | 正整数；缺省取快照 `thresholds.window`；未知 `refused(window-unknown)` |
| `--lock-wait <float>` | exit 2 | exit 2 | 合法（非负） | 缺省 `2.0`；无 `--apply` 仅接受不生效 |
| `--break-lock` | exit 2 | exit 2 | 仅随 `--apply` | 移锁入 `attempts/lock-<epoch>-<line>/` |

### 2.2 动作 × `--apply` × `result` × 退出码

| action | dry-run（无 `--apply`） | `--apply` |
|--------|--------------------------|-----------|
| `none` | `dry-run`, applied=false, exit 0 | `already-applied`, applied=false, exit 0（零写零锁） |
| `verify` | `dry-run`, applied=false, exit 0 | `already-applied`, applied=false, exit 0（零写零锁） |
| `watch` | `dry-run`, applied=false, exit 0（计划刷新；窗口未知→`refused(window-unknown)` exit 1 零写） | 写入→`applied` applied=true exit 0；同 run/stage 新鲜→`already-applied` applied=false exit 0；窗口未知→`refused(window-unknown)` exit 1 零写 |
| `resume` | `dry-run`, applied=false, exit 0 | 提交/写脊→`applied` applied=true exit 0；同 run 已应用→`already-applied` exit 0；拒绝→`refused` exit 1；失败→`failed` exit 1 |
| `retry` | `dry-run`, applied=false, exit 0 | 隔离+写→`applied` applied=true exit 0；同 run 已应用→`already-applied` exit 0；部分失败→`failed` exit 1（moved/remaining） |
| `stop` | `dry-run`, applied=false, exit 0 | 写脊+上送件→`applied` applied=true exit 0；已 stalled+上送件在→`already-applied` exit 0；上送件缺失→重建 `applied`；失败→`failed` exit 1 |

公共拒绝（dry-run 与 `--apply` 同）：无真实 run 身份 → `refused(no-run-identity)` exit 1；salvage 证据全不可定位 → `refused(salvage-evidence-not-locatable)` exit 1；窗口未知（`--window` 与快照 `thresholds.window` 两者皆缺）→ `refused(window-unknown)` exit 1；`--apply` 阶段 `state_dir`/`stage`/`repo`/`spec_dir` 未解析（变更动作需要）→ `refused(missing-context)` exit 1；锁竞争超时 → `locked` exit 1；持锁重估动作变化 → `refused(action-changed)` exit 1。

## 3. 状态转移

```text
spine_state:   running ──retry──▶ retrying
               (any non-stalled) ──stop──▶ stalled
               stalled/reentry-required ──resume/verify/none/watch──▶ 不变
recovery:      absent ──pending write──▶ pending ──success──▶ applied
                                                  └──failure──▶ failed
               pending/failed ──reentry──▶ pending ──▶ applied | failed
               applied(same action+run) ──repeat --apply──▶ already-applied（无新写，stop 缺上送件除外→重建）
lock:          absent ──O_CREAT|O_EXCL──▶ held ──own release──▶ absent
               held(stale by other) ──--break-lock──▶ held(actor) + attempts/lock-<epoch>-<line>/
```

## 4. Invariants（I-01…I-13）

- **I-01**: `check-spine` 与 `snapshot` 永不改写状态脊；`recover` 只写文档化表面（状态脊机读段、attempts/、lock、handoff、watchbeat、`--out`、resume 的本地 git 提交）。
- **I-02**: fence 外散文逐字节保留；状态脊写入为临时文件 + fsync + `os.replace`（无半写可见）。
- **I-03**: 机读段键唯一且 `spine_` 前缀；无裸 `state:` 键写入或接受。
- **I-04**: `schema_version=1` 兼容仅追加字段；既有字段语义/类型不变。
- **I-05**: dry-run 零写/零提交/零移动/零加锁/零计数变化；`verify`/`none` 带 `--apply` 仍零写；`verify` 不加锁。
- **I-06**: 需要写入的 `--apply` 先取同线锁再重估再应用；动作漂移即 `refused(action-changed)` 无副作用；只释放自身锁。
- **I-07**: `resume`/`retry`/`stop` 先写 `spine_recovery_result=pending` 再执行副作用，完成后回填 `applied`，失败留 `failed` + 失败步骤。
- **I-08**: 隔离只移动不删除；隔离目录与 lock-break 目录唯一不覆盖；attempt 仅在全部移动成功后递增；部分失败不回滚也不删除已移动文件，报告 `moved[]`/`remaining[]` 且不递增。
- **I-09**: `resume` 只提交阶段归属显式路径、拒绝任何越界/未合并/冲突且不部分提交；不建空提交；implement 代码/测试永不自动提交。
- **I-10**: `stop` 不发信号、不删证据/日志、不移除 worktree、不 push；上送件唯一且 `process_action=none`。
- **I-11**: 两线独立：只写含自身 line id 的路径；无 manifest/批量判定/共享可变聚合。
- **I-12**: watchbeat 只证驱动者存在，不参与完成/存活/判定/attempt。
- **I-13**: 幂等：已应用状态（同 action + 同 run 的 applied 记录；watch 的新鲜同 run/stage 标记）返回 `already-applied` 且无第二次副作用；`locked` 与 `already-applied` 互斥。

## 5. Validation Rules（V-01…V-20）

- **V-01**: fence 计数 ≠1 → `machine-segment-missing`；end 先于 begin → `malformed-fence`（不崩溃）(C-03)。
- **V-02**: fence 行非 `key: value` → `malformed-line`；重复键 → `duplicate-key`；裸 `state` → `bare-state-key`；非 `spine_` → `non-spine-key`；空值 → `empty-value` (C-04)。
- **V-03**: `spine_schema != v1` → `schema-unsupported`；`spine_state` 缺失/越界 → `state-missing`/`invalid-state`；`spine_stage` 越界 → `invalid-stage` (C-05)。
- **V-04**: `spine_attempt` 非整数/负数 → `invalid-integer`/`negative-attempt`；epoch 非正整数 → `invalid-epoch`；`spine_last_verdict` 越界 → `invalid-verdict`；`spine_evidence` 空项 → `invalid-evidence` (C-06)。
- **V-05**: 逐状态缺必填字段 → `missing-required-field`；`retrying` 的 attempt ≤0 → `invalid-attempt` (C-07)。
- **V-06**: `salvage=accepted` 缺 evidence/at → `incomplete-salvage`；未声称 salvage 却有残留字段 → `unexpected-salvage-fields` (C-08)。
- **V-07**: 状态/判定矛盾 → `verdict-state-conflict` (C-09)。
- **V-08**: `spine_branch` 不符或不可解析 → `branch-mismatch`；`spine_stage_base_commit` 不可解析或非 HEAD 祖先 → `base-commit-mismatch` (C-10)。
- **V-09**: check-spine 合法→exit 0/pass/valid/violations=[]；违规→exit 1/failed/spine-invalid；输入不可读→exit 2 无猜测通过 (C-11, C-13)。
- **V-10**: `--out` 落在 state dir 或 repo 内 → exit 2 且不留文件；合法目标原子写且与 stdout 相同 (C-02, C-45)。
- **V-11**: recover 无 `--apply` → 零写零锁 + 同 `steps[]` (C-21)。
- **V-12**: recover 无真实 run 身份（缺失/空/`run-unknown`）→ dry-run 与 apply 均 `refused(no-run-identity)` exit 1 零写 (C-22)。
- **V-13**: `--salvage` 非法动作或 `ANOMALY:` 末行 → exit 2；证据全不可定位 → `refused` exit 1；合法重分类 → `resume(salvage-accepted)` 且先写 `spine_salvage*` 再提交 (C-30)。
- **V-14**: `resume` 越界/绝对/`..` → `refused(path-out-of-stage)`；未合并/冲突 → `refused(unmerged-entries)`；repo/spec_dir 未解析 → `refused(missing-context)`；整次无部分提交；attempt 未知（其余前提成立）→ 降级 `retry(attempt-unknown)`；无未提交产物 → 无空提交；重复同 run → `already-applied` (C-27, C-28, C-31)。
- **V-15**: implement 未提交代码/测试路径 → 改写 `retry(implement-code-uncommitted)`；不自动提交代码 (C-29)。
- **V-16**: `retry` 隔离只移动、唯一目录、删除数 0；部分失败 `failed` + `moved[]`/`remaining[]` 不递增；重复 → `already-applied` (C-32, C-33)。
- **V-17**: `stop` 上送件四要素 + watcher 字段 + `process_action=none`；不杀进程不删证据；重复已应用/重建缺失上送件 (C-34, C-35)。
- **V-18**: `watch --apply` 只写 watchbeat（`event=watch-return`）；新鲜同 run/stage → `already-applied`；窗口未知 → dry-run 与 `--apply` 均 `refused(window-unknown)` 零写；`verify`/`none` 零写 (C-24, C-25, C-26)。
- **V-19**: 锁竞争超时 → `locked` exit 1 + holder；stale 锁不自动清理；`--break-lock` 移入 attempts 后重取不 unlink；持锁重估漂移 → `refused(action-changed)` (C-39, C-40)。
- **V-20**: 心跳停跳阈值未知不触发；`lifecycle-spine-violation` 在任一存活证据存在时不报；合法脊通过、两类形态与阶梯插入断言成立 (C-50, C-51, C-52)。
